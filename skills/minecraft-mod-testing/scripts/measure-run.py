"""Run a direct Windows test process and record peak memory and its outcome."""

import argparse
import ctypes
import json
from pathlib import Path
import subprocess
import sys
import time
from ctypes import wintypes


class ProcessMemoryCounters(ctypes.Structure):
    _fields_ = [
        ("cb", wintypes.DWORD),
        ("page_fault_count", wintypes.DWORD),
        ("peak_working_set", ctypes.c_size_t),
        ("working_set", ctypes.c_size_t),
        ("peak_paged_pool", ctypes.c_size_t),
        ("paged_pool", ctypes.c_size_t),
        ("peak_nonpaged_pool", ctypes.c_size_t),
        ("nonpaged_pool", ctypes.c_size_t),
        ("commit", ctypes.c_size_t),
        ("peak_commit", ctypes.c_size_t),
        ("private_usage", ctypes.c_size_t),
    ]


def watch_process(process, timeout):
    kernel = ctypes.WinDLL("kernel32")
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    query = ctypes.WinDLL("psapi").GetProcessMemoryInfo
    query.argtypes = [wintypes.HANDLE, ctypes.POINTER(ProcessMemoryCounters), wintypes.DWORD]
    query.restype = wintypes.BOOL

    process_query_limited_information = 0x1000
    handle = kernel.OpenProcess(process_query_limited_information, False, process.pid)
    counters = ProcessMemoryCounters()
    counters.cb = ctypes.sizeof(counters)
    peak_working_set = peak_commit = None
    deadline = time.monotonic() + timeout
    timed_out = False

    try:
        while True:
            if handle and query(handle, ctypes.byref(counters), counters.cb):
                peak_working_set = max(peak_working_set or 0, counters.peak_working_set)
                peak_commit = max(peak_commit or 0, counters.peak_commit)

            if process.poll() is not None:
                break
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                timed_out = True
                process.kill()
                break
            time.sleep(min(0.2, remaining))
    finally:
        if handle:
            kernel.CloseHandle(handle)

    return peak_working_set, peak_commit, timed_out


def mib(byte_count):
    return None if byte_count is None else round(byte_count / (1024 * 1024), 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cwd", required=True, type=Path, help="test process working directory")
    parser.add_argument("--output", required=True, type=Path, help="new directory for log and JSON")
    parser.add_argument("--timeout", required=True, type=int, help="maximum seconds for this process")
    parser.add_argument("--require-marker", help="case-sensitive text expected in the captured log")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="direct executable and its arguments after --")
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if sys.platform != "win32":
        parser.error("this runner uses Windows process memory counters")
    if args.timeout <= 0 or not command or args.require_marker == "":
        parser.error("supply a positive timeout, a command, and a nonempty marker if requested")
    if not args.cwd.is_dir():
        parser.error("--cwd must be an existing directory")
    try:
        args.output.mkdir(parents=True, exist_ok=False)
    except OSError as error:
        parser.error(f"could not create --output: {error}")

    log_path = args.output / "client.log"
    start = time.monotonic()
    with log_path.open("wb") as log:
        try:
            process = subprocess.Popen(command, cwd=args.cwd, stdin=subprocess.DEVNULL,
                                       stdout=log, stderr=subprocess.STDOUT)
        except OSError as error:
            log.write(f"Could not launch: {error}\n".encode("utf-8"))
            (args.output / "result.json").write_text('{"status": "launch_failed"}\n', encoding="utf-8")
            return 1

        try:
            peak_working_set, peak_commit, timed_out = watch_process(process, args.timeout)
        finally:
            if process.poll() is None:
                process.kill()
            exit_code = process.wait()

    duration = round(time.monotonic() - start, 2)
    marker_found = None
    if args.require_marker is not None:
        with log_path.open("rb") as log:
            marker = args.require_marker.encode("utf-8")
            marker_found = any(marker in line for line in log)

    if timed_out:
        status, result_code = "timeout", 124
    elif exit_code:
        status, result_code = "process_failed", 1
    elif marker_found is False:
        status, result_code = "marker_missing", 1
    else:
        status, result_code = ("passed" if marker_found else "completed"), 0

    result = {
        "status": status,
        "pid": process.pid,
        "exit_code": exit_code,
        "timed_out": timed_out,
        "marker_found": marker_found,
        "duration_seconds": duration,
        "peak_working_set_mib": mib(peak_working_set),
        "peak_private_commit_mib": mib(peak_commit),
    }
    report = json.dumps(result, indent=2)
    (args.output / "result.json").write_text(report + "\n", encoding="utf-8")
    print(report)
    return result_code


if __name__ == "__main__":
    sys.exit(main())
