import sys
from argparse import ArgumentParser
from kaspersky_automator.api import KasperskyAutomator


def main() -> None:
    parser = ArgumentParser(description="A CLI tool to automate Kaspersky Total Security.")
    sub_parser = parser.add_subparsers(dest="command", help="Available commands")

    # -------- scan command --------
    scan_parser = sub_parser.add_parser("scan", help="Run different types of virus scans",
                                        description="Run and manage different types of virus scans, such as basic, full, vulnerability, or selective scans.")
    # -------- scan sub-commands --------
    scan_sub = scan_parser.add_subparsers(dest="scan_type")
    scan_sub.add_parser("basic", help="Quickly scan critical areas",
                        description="Perform a fast scan of the most vulnerable areas of the system, including memory, startup items, and system folders.")
    scan_sub.add_parser("full", help="Scan the entire system",
                        description="Perform a full system scan including all drives, files, and archives. This may take longer depending on system size.")
    scan_sub.add_parser("vulnerability", help="Check for system vulnerabilities",
                        description="Scan the system for vulnerabilities such as missing updates, weak settings, or insecure applications.")
    selective_parser = scan_sub.add_parser("selective", help="Scan a specific file or folder",
                                            description="Perform a custom scan by specifying the absolute path of a file or folder.")
    selective_parser.add_argument("-p", "--path", required=True,
                                    help="Absolute path of the file or folder for a selective scan.")

    # -------- update command --------
    sub_parser.add_parser("update", help="Run database update",
                            description="Download and install the latest virus definitions from Kaspersky servers.")

    # -------- stop command --------
    sub_parser.add_parser("stop", help="Stop a running scan", description="Immediately stop any active scan process.")

    # -------- status command --------
    status_parser = sub_parser.add_parser("status", help="Check the current status of scans or updates.",
                                            description="Displays detailed information about the current status of running tasks.")
    # -------- status sub-command --------
    status_sub = status_parser.add_subparsers(dest="status_command")
    status_sub.add_parser("scan", help="Show current scan status",
                            description="Display detailed information about the progress and results of the current or last scan.")
    status_sub.add_parser("update", help="Show update status",
                            description="Display information about the current or last database update.")

    args = parser.parse_args()
    automator = KasperskyAutomator()
    try:
        print("Initializing and connecting to Kaspersky...")
        start_kaspersky = automator.start()
        if start_kaspersky:
            print("Connection successful.")
    except Exception as e:
        print(f"\nFATAL ERROR: Could not initialize the automator: {e}")
        sys.exit(1)

    try:
        match args.command:
            case "scan":
                scan_type = args.scan_type
                # absolute path for selective scan
                abs_path = args.path if scan_type == "selective" else None
                print(f"Attempting to start '{scan_type}' scan...")
                perform_scan = automator.run_scan(scan_type=scan_type, target_path=abs_path)
                if perform_scan:
                    if type == "selective":
                        print(f"\nPerforming {scan_type} scan on {abs_path}.")
                    else:
                        print(f"\nPerforming {scan_type} scan.")
                else:
                    print(f"\nFailure: Could not start '{scan_type}' scan.")
            case "update":
                print("Attempting to start database update...")
                perform_update = automator.update_database()
                if perform_update:
                    print("\nUpdate finished.")
                else:
                    print("\nFailure: Could not start database update.")
            case "stop":
                terminate_scan_status = automator.stop_scan()
                is_stopped = terminate_scan_status["is_stopped"]
                scan_type = terminate_scan_status["scan_type"]
                if is_stopped and isinstance(scan_type, str):
                    print("Terminating the scan...")
                    print(f"\n{scan_type.capitalize()} scan Terminated!")
                else:
                    print("\nNo running scan was found to stop.")
            case "status":
                fetch_status = None
                print("Fetching the status...")
                if args.status_command == "scan":
                    fetch_status = automator.fetch_scan_status()
                elif args.status_command == "update":
                    fetch_status = automator.fetch_update_status()
                else:
                    print("\nUnkown parameter. wrtie scan or update.")
                print(f"\nCurrent Status: {fetch_status}")
            case _:
                print("Unknown command.")

    except Exception as e:
        print(f"\nAn unexpected error occurred during operation: {e}")

if __name__ == "__main__":
    main()