import re
from pathlib import Path
from collections import Counter

log_path = Path("sample_log.txt")
failed_login_pattern = re.compile(r"Failed login attempt for user '([^']+)' from (\S+)")
unauth_access_pattern = re.compile(r"Unauthorized access to '(.*?)'")
malware_pattern = re.compile(r"Malware signature detected in file '(.*?)'")
disk_warning_pattern = re.compile(r"Disk usage at (\d+)%")

def parse_log_file(path):
	alerts = []
	failed_logins = Counter()

	with path.open("r",encoding ="utf-8") as f:
		for line in f:
			if match := failed_login_pattern.search(line):
				user, ip = [g.strip() for g in match.groups()]
				failed_logins[ip] += 1
				if failed_logins[ip] >= 3:
					alerts.append(f"🚨 Possible brute-force attack from {ip} (user: {user})")

			if match := unauth_access_pattern.search(line):
				file = match.group(1)
				alerts.append(f"⚠️  Unauthorized access attempt on {file}")

			if match := malware_pattern.search(line):
				file = match.group(1)
				alerts.append(f"🛑 Malware detected in uploaded file: {file}")

			if match := disk_warning_pattern.search(line):
				usage = int(match.group(1))
				if usage > 90:
					alerts.append(f"💾 High disk usage warning: {usage}%")
	return alerts

def main():
	alerts = parse_log_file(log_path)
	if alerts:
		print("\nSECURITY ALERTS: ")
		for a in alerts:
			print (a)
	else:
		print("No issues")
	
if __name__ == "__main__":
	main()