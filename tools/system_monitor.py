import csv
import time
import threading
import psutil
from datetime import datetime
from pathlib import Path
from core.base_tool import BaseTool


class SystemMonitor(BaseTool):
    """
    Monitors CPU, RAM, and disk usage every N seconds.
    Writes stats to CSV. Alerts if thresholds are crossed.
    Runs in a background thread — silent while you work.
    """

    def __init__(self, config: dict):
        super().__init__(config)
        cfg                  = self.config["system_monitor"]
        self.interval        = cfg["interval"]
        self.cpu_threshold   = cfg["cpu_threshold"]
        self.ram_threshold   = cfg["ram_threshold"]
        self.output_csv      = cfg["output_csv"]
        self._stop_event     = threading.Event()

    def run(self):
        """Starts monitoring in background thread."""
        self.log_info(f"System monitor started — logging every {self.interval}s")
        self.log_info(f"Saving stats to: {self.output_csv}")
        self.log_info("Press Ctrl+C to stop...")

        # ensure output folder exists
        Path(self.output_csv).parent.mkdir(parents=True, exist_ok=True)

        # write CSV header if file doesn't exist
        if not Path(self.output_csv).exists():
            self._write_header()

        # start monitoring loop
        thread = threading.Thread(target=self._monitor_loop, daemon=True)
        thread.start()

        try:
            while not self._stop_event.is_set():
                time.sleep(1)
        except KeyboardInterrupt:
            self._stop_event.set()
            self.log_info("Monitor stopped.")

    def _monitor_loop(self):
        """Runs in background — collects stats every N seconds."""
        while not self._stop_event.is_set():
            stats = self._collect_stats()
            self._write_to_csv(stats)
            self._check_alerts(stats)
            time.sleep(self.interval)

    def _collect_stats(self) -> dict:
        """Reads CPU, RAM, disk from psutil. Returns as dict."""
        return {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cpu_percent":  psutil.cpu_percent(interval=1),
            "ram_percent":  psutil.virtual_memory().percent,
            "disk_percent": psutil.disk_usage("/").percent,
            "ram_used_gb":  round(psutil.virtual_memory().used / (1024**3), 2),
            "ram_total_gb": round(psutil.virtual_memory().total / (1024**3), 2),
        }

    def _write_header(self):
        """Writes CSV column headers."""
        with open(self.output_csv, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=[
                "timestamp", "cpu_percent", "ram_percent",
                "disk_percent", "ram_used_gb", "ram_total_gb"
            ])
            writer.writeheader()

    def _write_to_csv(self, stats: dict):
        """Appends one row to CSV file."""
        with open(self.output_csv, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=stats.keys())
            writer.writerow(stats)
        self.log_info(
            f"CPU: {stats['cpu_percent']}% | "
            f"RAM: {stats['ram_percent']}% | "
            f"Disk: {stats['disk_percent']}%"
        )

    def _check_alerts(self, stats: dict):
        """Fires warning if CPU or RAM crosses threshold."""
        if stats["cpu_percent"] > self.cpu_threshold:
            self.log_warning(f"CPU ALERT: {stats['cpu_percent']}% > {self.cpu_threshold}%")
        if stats["ram_percent"] > self.ram_threshold:
            self.log_warning(f"RAM ALERT: {stats['ram_percent']}% > {self.ram_threshold}%")


if __name__ == "__main__":
    from core.config_loader import load_config

    config = load_config()
    monitor = SystemMonitor(config)
    monitor.run()