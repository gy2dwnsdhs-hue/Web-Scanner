# SQL Injection payloads
SQL_PAYLOADS = [
    "' OR '1'='1",
    "' OR 1=1 --",
    "\" OR \"1\"=\"1"
]

# XSS payloads
XSS_PAYLOADS = [
    "<script>alert('XSS')</script>",
    "\"><script>alert(1)</script>"
]