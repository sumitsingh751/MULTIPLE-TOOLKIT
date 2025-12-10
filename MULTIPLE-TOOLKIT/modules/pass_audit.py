import re
import os
from typing import List, Dict, Any

COMMON_PASSWORDS = {
    "password","123456","123456789","qwerty","abc123","letmein","admin","12345"
}

class PasswordAuditor:
    def __init__(self, common_passwords=None):
        if common_passwords is None:
            common_passwords = COMMON_PASSWORDS
        self.common_passwords = set(common_passwords)

    def score_password(self, pwd: str) -> Dict[str, Any]:
        ln = len(pwd)
        has_lower = bool(re.search(r"[a-z]", pwd))
        has_upper = bool(re.search(r"[A-Z]", pwd))
        has_digit = bool(re.search(r"\d", pwd))
        has_special = bool(re.search(r"[^\w\s]", pwd))

        charspace = 0
        if has_lower: charspace += 26
        if has_upper: charspace += 26
        if has_digit: charspace += 10
        if has_special: charspace += 32
        import math
        entropy_bits = int(ln * (charspace.bit_length())) if charspace > 0 else 0

        in_common = pwd.lower() in self.common_passwords

        if in_common or ln < 6:
            verdict = "very weak"
        elif ln < 8 or not (has_lower and (has_upper or has_digit or has_special)):
            verdict = "weak"
        elif ln < 12:
            verdict = "moderate"
        else:
            verdict = "strong"

        return {
            "password": pwd,
            "length": ln,
            "has_lower": has_lower,
            "has_upper": has_upper,
            "has_digit": has_digit,
            "has_special": has_special,
            "entropy_bits_est": entropy_bits,
            "in_common_passwords": in_common,
            "verdict": verdict
        }

    def audit_file(self, path: str) -> List[Dict[str, Any]]:
        if not os.path.exists(path):
            raise FileNotFoundError(path)
        results = []
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                pwd = line.strip()
                if not pwd:
                    continue
                results.append(self.score_password(pwd))
        return results

def pretty_print(results):
    for r in results:
        pwd = r['password']
        v = r['verdict']
        print(f"Pwd: '{pwd[:30]}' (len={r['length']}) -> {v}, entropy~{r['entropy_bits_est']} bits, common={r['in_common_passwords']}")
