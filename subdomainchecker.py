import requests
import threading
from concurrent.futures import ThreadPoolExecutor
import socket
import time
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
try:
    BeforeDomain = input("Please enter a domain in the format website.com : ")
except KeyboardInterrupt:
    print('''

----------------------------------------------------
[!] User requested an interrupt. Exiting...
----------------------------------------------------

''')
    time.sleep(2)
    raise SystemExit(1)

domain = ''
try:
    socket.gethostbyname(BeforeDomain)
    print('This is a valid domain, checking...')
    time.sleep(5)
    domain = BeforeDomain
except socket.gaierror:
    print("This is not a valid domain! Please try again.")
    raise SystemExit(1)


with open(os.path.join(BASE_DIR, 'subdomain.txt')) as file:
    subdomains = file.read().splitlines()

discovered_subdomains = []

Lock = threading.Lock()

def check_subdomains(subdomain):
    url = f'http://{subdomain}.{domain}'
    try:
        requests.get(url, timeout=3)
    except requests.Timeout:
        print("[!] Timed out:", url)
    except requests.RequestException:
        pass
    else:
        print("[+] Discovered subdomain:", url)
        with Lock:
            discovered_subdomains.append(url)

with ThreadPoolExecutor(max_workers=30) as pool:
    pool.map(check_subdomains, subdomains)

print('''

----------------------------------------------------

Saving on a file called discovered_subdomains.txt...
----------------------------------------------------

''')
time.sleep(5)
with open(os.path.join(BASE_DIR, "discovered_subdomains.txt"), 'w') as f:
    for subdomain in discovered_subdomains:
        print(subdomain, file=f)
