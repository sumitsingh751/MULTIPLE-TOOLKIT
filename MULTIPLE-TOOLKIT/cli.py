import argparse
import logging
import sys
from core import ToolkitCore

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")

def build_parser():
    p = argparse.ArgumentParser(prog="pentool", description="Educational Pentest Toolkit (safe, simulated)")
    sub = p.add_subparsers(dest="module", required=True, help="module to run")

    ps = sub.add_parser("portscan_sim", help="Simulated port scanner (no network activity)")
    ps.add_argument("--hosts", "-H", required=True, help="Comma-separated hosts e.g. 127.0.0.1,localhost")
    ps.add_argument("--ports", "-p", required=True, help="Comma-separated ports or ranges e.g. 22,80,8000-8005")
    ps.add_argument("--delay", type=float, default=0.01, help="Delay between simulated checks (seconds)")
    ps.add_argument("--report", action="store_true", help="Save JSON report")

    pa = sub.add_parser("pass_audit", help="Audit password strength from local file")
    pa.add_argument("--file", "-f", required=True, help="Path to a file with one password per line")
    pa.add_argument("--report", action="store_true", help="Save JSON report")

    return p

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    core = ToolkitCore()

    try:
        args_dict = vars(args)
        module = args_dict.pop("module")
        core.run(module, args_dict)
    except Exception as e:
        logging.exception("Error running toolkit")
        print("Error:", e)
        sys.exit(1)

if __name__ == "__main__":
    main()
