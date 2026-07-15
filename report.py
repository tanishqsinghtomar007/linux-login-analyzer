from constants import SUSPICIOUS_THRESHOLD
def generate_report(fail_cnt, ip_attempts, user_attempts):
    print("===================== REPORT =====================")
    print("Failed logins : ",fail_cnt)
    print("Suspicious IP :")
    found_suspicious = False
    sorted_ip = sorted(ip_attempts.items(), key=lambda item: item[1], reverse=True)
    for ip, count in sorted_ip:
        if count >= SUSPICIOUS_THRESHOLD:
            print(f"{ip} -> {count}")
            found_suspicious = True
    if not found_suspicious:
        print("None Detected")
    print()
    print("IP Attempts")
    
    for ip, count in sorted_ip:
        print(f"{ip} -> {count}")
    print()
    print("Targeted Users")
    sorted_user = sorted(user_attempts.items(), key=lambda item: item[1], reverse=True)
    for user, count in sorted_user:
        print(f"{user} -> {count}")

