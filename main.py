import argparse
from core.config_loader import load_config


def main():
    parser = argparse.ArgumentParser(
        prog="autokit",
        description="Python Automation Toolkit — file organizer, watcher, system monitor, report generator"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # ── organize command ──────────────────────────────
    subparsers.add_parser(
        "organize",
        help="Organize files in Downloads folder by extension"
    )

    # ── watch command ─────────────────────────────────
    subparsers.add_parser(
        "watch",
        help="Watch Downloads folder and auto-organize new files"
    )

    # ── monitor command ───────────────────────────────
    monitor_parser = subparsers.add_parser(
        "monitor",
        help="Monitor CPU, RAM, disk usage and log to CSV"
    )
    monitor_parser.add_argument(
        "--interval",
        type=int,
        default=10,
        help="Polling interval in seconds (default: 10)"
    )

    # ── report command ────────────────────────────────
    subparsers.add_parser(
        "report",
        help="Generate Excel report from system monitor CSV"
    )

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return

    config = load_config()

    # ── route to correct tool ─────────────────────────
    if args.command == "organize":
        from tools.file_organizer import FileOrganizer
        FileOrganizer(config).run()

    elif args.command == "watch":
        from tools.file_watcher import FileWatcher
        FileWatcher(config).run()

    elif args.command == "monitor":
        config["system_monitor"]["interval"] = args.interval
        from tools.system_monitor import SystemMonitor
        SystemMonitor(config).run()

    elif args.command == "report":
        from tools.report_generator import ReportGenerator
        ReportGenerator(config).run()


if __name__ == "__main__":
    main()