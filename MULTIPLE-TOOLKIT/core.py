import logging
from modules.portscan_sim import PortScannerSim, pretty_print as ps_pretty
from modules.pass_audit import PasswordAuditor, pretty_print as pa_pretty
from modules.reporting import write_json_report

logger = logging.getLogger(__name__)

class ToolkitCore:
    def __init__(self):
        self.modules = {
            "portscan_sim": self.run_portscan_sim,
            "pass_audit": self.run_pass_audit
        }
        self.ps = PortScannerSim()
        self.pa = PasswordAuditor()

    def list_modules(self):
        return list(self.modules.keys())

    def run(self, module_name: str, args: dict):
        if module_name not in self.modules:
            raise ValueError("Unknown module: " + module_name)
        return self.modules[module_name](args)

    def run_portscan_sim(self, args):
        hosts = [h.strip() for h in args.get("hosts","").split(",") if h.strip()]
        ports_raw = args.get("ports","")
        ports = []
        for part in ports_raw.split(","):
            part = part.strip()
            if not part:
                continue
            if "-" in part:
                a,b = part.split("-",1)
                ports.extend(range(int(a), int(b)+1))
            else:
                ports.append(int(part))
        ports = sorted(set(ports))
        results = self.ps.scan(hosts, ports, delay=float(args.get("delay",0.01)))
        ps_pretty(results)
        if args.get("report"):
            fname = write_json_report("portscan_sim", {"hosts": hosts, "ports": ports, "results": results})
            print("Report saved to", fname)
        return results

    def run_pass_audit(self, args):
        path = args.get("file")
        if not path:
            raise ValueError("Missing --file for pass_audit")
        results = self.pa.audit_file(path)
        pa_pretty(results)
        if args.get("report"):
            fname = write_json_report("pass_audit", {"source_file": path, "results": results})
            print("Report saved to", fname)
        return results
