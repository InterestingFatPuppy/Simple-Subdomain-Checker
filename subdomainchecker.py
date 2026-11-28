import requests
import threading
from concurrent.futures import ThreadPoolExecutor

domain = input("Please enter a domain in the format XYZ.com, etc. : ")

with open('subdomain.txt') as file:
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

with open("discoverd_subdomains.txt", 'w') as f:
    for subdomain in discovered_subdomains:
        print(subdomain, file=f)
