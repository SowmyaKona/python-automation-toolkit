import csv
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
from core.base_tool import BaseTool


class ReportGenerator(BaseTool):
    """
    Reads system_stats.csv and generates a formatted Excel report.
    Calculates averages, peaks, and total readings.
    """

    def __init__(self, config: dict):
        super().__init__(config)
        cfg             = self.config["report_generator"]
        self.input_csv  = cfg["input_csv"]
        self.output_dir = cfg["output_dir"]

    def run(self):
        self.log_info(f"Reading data from: {self.input_csv}")

        data = self._read_csv()
        if not data:
            self.log_error("No data found in CSV. Run system monitor first.")
            return

        summary = self._compute_stats(data)
        output_path = self._write_excel(data, summary)
        self.log_info(f"Report saved to: {output_path}")

    def _read_csv(self) -> list:
        """Reads CSV and returns list of dicts."""
        if not Path(self.input_csv).exists():
            self.log_error(f"CSV not found: {self.input_csv}")
            return []

        with open(self.input_csv, "r") as f:
            reader = csv.DictReader(f)
            return [
                {
                    "timestamp":    row["timestamp"],
                    "cpu_percent":  float(row["cpu_percent"]),
                    "ram_percent":  float(row["ram_percent"]),
                    "disk_percent": float(row["disk_percent"]),
                    "ram_used_gb":  float(row["ram_used_gb"]),
                    "ram_total_gb": float(row["ram_total_gb"]),
                }
                for row in reader
            ]

    def _compute_stats(self, data: list) -> dict:
        """Computes averages and peaks from raw data."""
        cpu  = [r["cpu_percent"]  for r in data]
        ram  = [r["ram_percent"]  for r in data]
        disk = [r["disk_percent"] for r in data]

        return {
            "total_readings": len(data),
            "avg_cpu":        round(sum(cpu)  / len(cpu),  1),
            "avg_ram":        round(sum(ram)  / len(ram),  1),
            "avg_disk":       round(sum(disk) / len(disk), 1),
            "peak_cpu":       round(max(cpu),  1),
            "peak_ram":       round(max(ram),  1),
            "peak_disk":      round(max(disk), 1),
            "min_cpu":        round(min(cpu),  1),
            "min_ram":        round(min(ram),  1),
        }

    def _write_excel(self, data: list, summary: dict) -> str:
        """Creates formatted Excel file with summary + raw data."""
        Path(self.output_dir).mkdir(exist_ok=True)
        output_path = f"{self.output_dir}/system_report.xlsx"

        wb = openpyxl.Workbook()

        # ── Sheet 1: Summary ──────────────────────────────
        ws1 = wb.active
        ws1.title = "Summary"

        # title
        ws1["A1"] = "System Monitor Report"
        ws1["A1"].font = Font(bold=True, size=16)
        ws1.merge_cells("A1:C1")

        # headers
        headers = ["Metric", "Value", "Unit"]
        for col, h in enumerate(headers, 1):
            cell = ws1.cell(row=3, column=col, value=h)
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="2F4F4F")
            cell.alignment = Alignment(horizontal="center")

        # data rows
        rows = [
            ("Total Readings",  summary["total_readings"], "readings"),
            ("Average CPU",     summary["avg_cpu"],        "%"),
            ("Average RAM",     summary["avg_ram"],        "%"),
            ("Average Disk",    summary["avg_disk"],       "%"),
            ("Peak CPU",        summary["peak_cpu"],       "%"),
            ("Peak RAM",        summary["peak_ram"],       "%"),
            ("Peak Disk",       summary["peak_disk"],      "%"),
            ("Min CPU",         summary["min_cpu"],        "%"),
            ("Min RAM",         summary["min_ram"],        "%"),
        ]

        for i, (metric, value, unit) in enumerate(rows, 4):
            ws1.cell(row=i, column=1, value=metric)
            ws1.cell(row=i, column=2, value=value)
            ws1.cell(row=i, column=3, value=unit)

        # column widths
        ws1.column_dimensions["A"].width = 20
        ws1.column_dimensions["B"].width = 15
        ws1.column_dimensions["C"].width = 10

        # ── Sheet 2: Raw Data ─────────────────────────────
        ws2 = wb.create_sheet("Raw Data")

        raw_headers = ["Timestamp", "CPU %", "RAM %", "Disk %", "RAM Used GB", "RAM Total GB"]
        for col, h in enumerate(raw_headers, 1):
            cell = ws2.cell(row=1, column=col, value=h)
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="2F4F4F")
            cell.alignment = Alignment(horizontal="center")

        for i, row in enumerate(data, 2):
            ws2.cell(row=i, column=1, value=row["timestamp"])
            ws2.cell(row=i, column=2, value=row["cpu_percent"])
            ws2.cell(row=i, column=3, value=row["ram_percent"])
            ws2.cell(row=i, column=4, value=row["disk_percent"])
            ws2.cell(row=i, column=5, value=row["ram_used_gb"])
            ws2.cell(row=i, column=6, value=row["ram_total_gb"])

        for col in ["A", "B", "C", "D", "E", "F"]:
            ws2.column_dimensions[col].width = 18

        wb.save(output_path)
        return output_path


if __name__ == "__main__":
    from core.config_loader import load_config

    config = load_config()
    generator = ReportGenerator(config)
    generator.run()