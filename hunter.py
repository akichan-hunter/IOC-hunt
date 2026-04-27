import argparse
import os
import re
from datetime import datetime


def extract_iocs(reports_folder):
    pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
    all_ips = []

    for name in os.listdir(reports_folder):
        path = os.path.join(reports_folder, name)

        if name.endswith(".txt"):
            with open(path, "r") as f:
                text = f.read()
                ips = re.findall(pattern, text)
                all_ips.extend(ips)

    return list(set(all_ips))


def match_iocs(iocs, log_file):
    matches = []

    with open(log_file, "r") as f:
        for line in f:
            for ip in iocs:
                if ip in line:
                    matches.append(line.strip())

    return matches


def save_results(matches, output_file):
    with open(output_file, "w") as out:
        for m in matches:
            out.write(m + "\n")


def log_error(e):
    with open("error.log", "a") as log:
        now = datetime.now().strftime("[%Y-%m-%d %H:%M]")
        log.write(f"{now} ERROR: {e}\n")


def main():
    parser = argparse.ArgumentParser(description="Simple IOC Hunting Tool")
    parser.add_argument("reports_folder", help="Folder containing report files")
    parser.add_argument("log_file", help="Log file to analyze")
    parser.add_argument("output_file", help="File to save matches")

    args = parser.parse_args()

    try:
        iocs = extract_iocs(args.reports_folder)
        matches = match_iocs(iocs, args.log_file)
        save_results(matches, args.output_file)

        print("Hunting completed.")
        print(f"Found {len(matches)} matches.")

    except Exception as e:
        print("Error occurred.")
        log_error(e)


if __name__ == "__main__":
    main()
