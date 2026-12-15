import sys
import requests

if len(sys.argv) < 2:
    print("Usage: python3 sqli_probe.py <URL>")
    sys.exit(1)

url = sys.argv[1]
probe_url = url + "'"

try:
    base = requests.get(url, timeout=5)
    probe = requests.get(probe_url, timeout=5)
except requests.RequestException as e:
    print(f"[!] Request failed: {e}")
    sys.exit(1)

print(f"[*] Baseline : status={base.status_code}, length={len(base.text)}")
print(f"[*] Probe ('): status={probe.status_code}, length={len(probe.text)}")

if probe.status_code == 500 or base.status_code != probe.status_code:
    print("[+] Potential SQLi: HTTP status changed!")
elif len(base.text) != len(probe.text):
    print("[+] Potential SQLi: response length changed!")
else:
    print("[-] No obvious anomaly detected.")