# Failed Login Detection and Investigation

## 1. Investigation Objective

The objective of this investigation is to analyse SSH authentication logs to identify suspicious login activities, detect repeated failed login attempts, and determine whether the activity may indicate a brute-force attack.

## 2. Log Analysis Findings

- Total failed login attempts: 7
- Most frequent source IP address: 203.0.113.25
- Most frequently targeted username: admin
- Successful login detected: Yes
- Suspicious activity: Multiple failed login attempts from the same external IP address.

## 3. Incident Analysis

The investigation identified seven failed SSH login attempts. Most of these attempts originated from the IP address 203.0.113.25, which repeatedly targeted the admin account.

This pattern may indicate a brute-force attack, where an attacker repeatedly attempts to guess login credentials to gain unauthorised access.

A successful login was also detected from 192.168.1.20 using the student account. However, based on the available logs, there is no clear evidence that this successful login is related to the suspicious failed attempts.

Further investigation is recommended to determine whether the failed login attempts were malicious.

## 4. Security Recommendations

1. Monitor repeated failed login attempts from the same IP address.
2. Implement account lockout policies to reduce repeated password attempts.
3. Enable multi-factor authentication (MFA) for SSH access where possible.
4. Use strong passwords and disable direct root login.
5. Investigate suspicious IP addresses and review related authentication logs.

## 5. Investigation Conclusion

The investigation identified repeated failed SSH login attempts originating from IP address 203.0.113.25. The activity targeted the admin and root accounts, with six failed attempts recorded.

No successful login was identified from this IP address in the available logs.

The activity is classified as suspicious and may indicate a brute-force attempt. However, there is insufficient evidence to confirm a successful attack.

Further monitoring and investigation are recommended.