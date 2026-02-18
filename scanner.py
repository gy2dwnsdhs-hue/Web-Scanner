import requests
from bs4 import BeautifulSoup
from payloads import SQL_PAYLOADS, XSS_PAYLOADS

def scan_sql(url):
    print("\n[+] Testing SQL Injection...")

    for payload in SQL_PAYLOADS:
        test_url = url + payload
        response = requests.get(test_url)

        errors = ["sql", "mysql", "syntax", "error"]

        for error in errors:
            if error.lower() in response.text.lower():
                print(f"[!] Possible SQL Injection vulnerability with payload: {payload}")
                return

    print("[-] No SQLi detected")


def scan_xss(url):
    print("\n[+] Testing XSS...")

    for payload in XSS_PAYLOADS:
        test_url = url + payload
        response = requests.get(test_url)

        if payload in response.text:
            print(f"[!] Possible XSS vulnerability with payload: {payload}")
            return

    print("[-] No XSS detected")


if __name__ == "__main__":
    target = input("Enter target URL (example: http://testphp.vulnweb.com/listproducts.php?cat=): ")

    scan_sql(target)
    scan_xss(target)
