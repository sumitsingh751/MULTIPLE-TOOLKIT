# Pentest Toolkit

Safe, simulated penetration testing toolkit for learning.

Modules:
- portscan_sim: simulated port scanner (no network activity)
- pass_audit: password strength auditor (reads local file)

Usage examples:
- Simulated port scan:
  python3 cli.py portscan_sim --hosts 127.0.0.1 --ports 22,80,443 --report

- Password audit:
  python3 cli.py pass_audit --file passwords.txt --report
