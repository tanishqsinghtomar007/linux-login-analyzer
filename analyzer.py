"""
Linux Login Analyzer

Parses Linux authentication logs and reports:
- Failed login attempts
- Suspicious IPs
- Targeted usernames
"""
from parser import parse_log
from report import generate_report
FILE_PATH = "auth.log"
def main():
    try:
        fail_cnt, ip_attempts, user_attempts = parse_log(FILE_PATH)
        generate_report(fail_cnt, ip_attempts, user_attempts)
    except FileNotFoundError:
        print(f"Error: Could not find '{FILE_PATH}'.")
        print("Make sure the log file exists in the project directory.")
        
if __name__ == "__main__":
    main()
