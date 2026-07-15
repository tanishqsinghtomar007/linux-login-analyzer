from constants import FAILED_PASSWORD, IP_INDEX, USER_INDEX
def parse_log(file_path):
    """
    Parse a Linux authentication log file and return P_INDEX
    failed login statistics grouped by IP and username.
    """
    ip_attempts = {}
    user_attempts = {}
    fail_cnt = 0
    with open(file_path, 'r') as file:
        for line in file:
            if FAILED_PASSWORD in line:
                words = line.split()
                ip = words[IP_INDEX]
                user = words[USER_INDEX]
                fail_cnt += 1
                ip_attempts[ip] = ip_attempts.get(ip, 0) + 1
                user_attempts[user] = user_attempts.get(user, 0) + 1
    return fail_cnt, ip_attempts, user_attempts
