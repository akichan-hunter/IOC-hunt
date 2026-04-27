# IOC Hunter

A simple threat hunting tool that extracts IOCs from reports and matches them against logs.

## Usage

python hunter.py <reports_folder> <log_file> <output_file>

Example:
python hunter.py reports access.log matches.txt

## Example Output

Login from 192.168.1.1
Failed from 10.0.0.5
