print("================================")
print("       MINI SOC LOG ANALYZER")
print("================================")

print("[+] Starting authentication log analysis...")

try:
    with open("sample_logs.txt", "r") as file:
        logs = file.readlines()

    total_logs = 0
    successful_logins = 0
    failed_logins = 0
    invalid_logs = 0

    ip_failures = {}

    for log in logs:
        parts = log.strip().split()

        if len(parts) != 2:
            print(f"[WARNING] Invalid entry: {log.strip()}")
            invalid_logs += 1
            continue

        ip, status = parts

        if status not in ["LOGIN_SUCCESS", "LOGIN_FAILED"]:
            print(f"[WARNING] Invalid event: {log.strip()}")
            invalid_logs += 1
            continue

        total_logs += 1

        if status == "LOGIN_SUCCESS":
            successful_logins += 1

        elif status == "LOGIN_FAILED":
            failed_logins += 1
            ip_failures[ip] = ip_failures.get(ip, 0) + 1

    print("\n========== SECURITY REPORT ==========")
    print(f"Total Events: {total_logs}")
    print(f"Successful Logins: {successful_logins}")
    print(f"Failed Logins: {failed_logins}")
    print(f"Invalid Entries: {invalid_logs}")

    print("\n========== SUSPICIOUS IPs ==========")

    threshold = 3
    suspicious_found = False

    for ip, failures in ip_failures.items():
        if failures >= threshold:
            print(f"[ALERT] {ip} - {failures} failed attempts")
            suspicious_found = True

    if not suspicious_found:
        print("No suspicious IPs detected.")

    print("=====================================")

except FileNotFoundError:
    print("[-] Error: sample_logs.txt not found!")
