
import ipaddress

print("=" * 45)
print("          MINI SOC LOG ANALYZER v2.0")
print("=" * 45)

print("[+] Starting authentication log analysis...")

try:
    with open("sample_logs.txt", "r") as file:
        logs = file.readlines()

    total_events = 0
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

        try:
            ipaddress.ip_address(ip)
        except ValueError:
            print(f"[WARNING] Invalid IP address: {ip}")
            invalid_logs += 1
            continue

        if status not in ["LOGIN_SUCCESS", "LOGIN_FAILED"]:
            print(f"[WARNING] Unknown event: {status}")
            invalid_logs += 1
            continue

        total_events += 1

        if status == "LOGIN_SUCCESS":
            successful_logins += 1

        elif status == "LOGIN_FAILED":
            failed_logins += 1
            ip_failures[ip] = ip_failures.get(ip, 0) + 1

    failure_rate = (
        (failed_logins / total_events) * 100
        if total_events else 0
    )

    print("\n========== SECURITY REPORT ==========")
    print(f"Total Valid Events: {total_events}")
    print(f"Successful Logins: {successful_logins}")
    print(f"Failed Logins: {failed_logins}")
    print(f"Failed Login Rate: {failure_rate:.2f}%")
    print(f"Invalid Entries: {invalid_logs}")

    print("\n========== THREAT DETECTION ==========")

    threshold = 3
    suspicious_found = False

    for ip, failures in ip_failures.items():
        if failures >= threshold:
            print(
                f"[ALERT] Suspicious Activity Detected!"
                f"\n        Source IP: {ip}"
                f"\n        Failed Attempts: {failures}"
            )
            suspicious_found = True

    if not suspicious_found:
        print("[+] No suspicious IPs detected.")

    print("=" * 45)

except FileNotFoundError:
    print("[-] Error: sample_logs.txt not found!")
