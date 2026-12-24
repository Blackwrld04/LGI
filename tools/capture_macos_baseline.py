import argparse
import datetime
import json
import pathlib
import platform
import subprocess
import time


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def capture(samples, interval):
    hardware = json.loads(run("system_profiler", "SPHardwareDataType", "SPDisplaysDataType", "-json"))
    overview = hardware["SPHardwareDataType"][0]
    allowed = {"Dock", "WindowServer", "ControlCenter", "SystemUIServer"}
    observations = []
    for index in range(samples):
        processes = []
        for line in run("ps", "-axo", "pcpu=,rss=,comm=").splitlines():
            parts = line.split(None, 2)
            if len(parts) != 3:
                continue
            cpu, rss, command = parts
            name = pathlib.Path(command).name
            if name in allowed:
                processes.append({"name": name, "ps_cpu_percent": float(cpu), "rss_kib": int(rss)})
        observations.append({"at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "processes": processes})
        if index + 1 < samples:
            time.sleep(interval)
    return {
        "schema_version": 1,
        "evidence_class": "measured_uncontrolled_session",
        "os": {"product": run("sw_vers", "-productName"), "version": run("sw_vers", "-productVersion"), "build": run("sw_vers", "-buildVersion")},
        "hardware": {key: overview.get(key) for key in ("machine_model", "chip_type", "physical_memory", "number_processors")},
        "graphics": [{"model": item.get("sppci_model"), "displays": [{key: display.get(key) for key in ("spdisplays_display_type", "spdisplays_main", "spdisplays_online")} for display in item.get("spdisplays_ndrvs", [])]} for item in hardware.get("SPDisplaysDataType", [])],
        "sample_interval_seconds": interval,
        "limitations": ["Foreground work and other applications were not controlled.", "ps CPU values are operating-system process statistics, not isolated effect costs or interval GPU measurements.", "RSS is resident process memory and cannot be summed as unique physical memory or equated with GPU allocation.", "No GPU utilization, energy, animation timing, actual refresh rate or input-to-photon latency was measured.", "CPU processor layout is preserved as system_profiler text; it is not a GPU core count."],
        "observations": observations,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=pathlib.Path)
    parser.add_argument("--samples", type=int, default=10)
    parser.add_argument("--interval", type=float, default=1.0)
    args = parser.parse_args()
    if platform.system() != "Darwin":
        parser.error("This collector requires macOS")
    if not 1 <= args.samples <= 300 or not 0.1 <= args.interval <= 60:
        parser.error("Use 1–300 samples and a 0.1–60 second interval")
    data = capture(args.samples, args.interval)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main()
