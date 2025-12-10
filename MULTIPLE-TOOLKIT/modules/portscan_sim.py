import time
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)

class PortScannerSim:
    def __init__(self, seed_salt: str = "edu-salt"):
        self.salt = seed_salt

    def _simulate_result(self, host: str, port: int) -> str:
        key = f"{host}:{port}:{self.salt}"
        h = 0
        for c in key:
            h = (h * 31 + ord(c)) & 0xFFFFFFFF
        r = h % 100
        if r < 12:
            return "filtered"
        elif r < 40:
            return "open"
        else:
            return "closed"

    def scan(self, hosts: List[str], ports: List[int], delay: float = 0.01) -> Dict[str, Dict[int, str]]:
        logger.info("Simulated scanning %d hosts x %d ports", len(hosts), len(ports))
        results = {}
        for host in hosts:
            results[host] = {}
            for port in ports:
                state = self._simulate_result(host, port)
                results[host][port] = state
                logger.debug("Simulated %s:%d => %s", host, port, state)
                time.sleep(delay)
        logger.info("Simulated scan complete")
        return results

def pretty_print(results: Dict[str, Dict[int, str]]):
    for host, data in results.items():
        print(f"\nHost: {host}")
        open_ports = [p for p,s in data.items() if s == "open"]
        if open_ports:
            print("  Open ports:", ", ".join(map(str, sorted(open_ports))))
        else:
            print("  No open ports (simulation)")
