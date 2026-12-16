import sys
import requests
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("url", help="url to probe")
parser.add_argument("-s", "--symbol", default="", const="'",nargs="?", help="Single quote to add")
args = parser.parse_args()

url = args.url
probe_url = url + args.symbol

try:
    base = requests.get(url, timeout=5)
    probe = requests.get(probe_url, timeout=5)
except requests.RequestException as e:
    print(f"[!] Request failed: {e}")
    sys.exit(1)

print(f"[*] Baseline : status={base.status_code}, length={len(base.text)}")
print(f"[*] Probe ({args.symbol}): status={probe.status_code}, length={len(probe.text)}")

if probe.status_code == 500 or base.status_code != probe.status_code:
    print("[+] Potential SQLi: HTTP status changed!")
elif len(base.text) != len(probe.text):
    print("[+] Potential SQLi: response length changed!")
else:
    print("[-] No obvious anomaly detected.")