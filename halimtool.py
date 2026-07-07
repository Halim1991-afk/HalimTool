#!/usr/bin/env python3
"""
Halimtool - أداة تعليمية لمسح المنافذ
"""
import sys
import socket
import subprocess
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse

# ========== الألوان ==========
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
BOLD = '\033[1m'
RESET = '\033[0m'

# ========== قاعدة بيانات الخدمات ==========
SERVICES = {
    20: "FTP-data", 21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 111: "RPC", 135: "MSRPC",
    139: "NetBIOS", 143: "IMAP", 443: "HTTPS", 445: "SMB",
    993: "IMAPS", 995: "POP3S", 1723: "PPTP", 3306: "MySQL",
    3389: "RDP", 5432: "PostgreSQL", 5900: "VNC", 8080: "HTTP-Alt"
}

# ========== الشعار ==========
def print_banner():
    text = "Halimtool v3.0"
    print(BOLD, end="")
    for i, char in enumerate(text):
        if i % 2 == 0:
            print(GREEN + char, end="")
        else:
            print(RED + char, end="")
    print(RESET)
    print(BLUE + "=" * 50 + RESET)
    print(YELLOW + "   ماسح منافذ احترافي - للاستخدام التعليمي فقط" + RESET)
    print(BLUE + "=" * 50 + RESET)

# ========== فحص Ping ==========
def check_host(ip, skip_ping):
    if skip_ping:
        return True
    try:
        result = subprocess.run(['ping', '-c', '1', '-W', '1', ip], capture_output=True, timeout=2)
        if result.returncode == 0:
            print(f"{GREEN}[✓] الجهاز يستجيب للـ Ping{RESET}")
            return True
        else:
            print(f"{YELLOW}[!] الجهاز لا يستجيب. متابعة؟ (y/N): {RESET}", end="")
            return input().lower() == 'y'
    except:
        return True

# ========== دالة المسح ==========
def scan_port(target_ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.3)
        result = s.connect_ex((target_ip, port))
        s.close()
        if result == 0:
            return (port, SERVICES.get(port, "غير معروف"))
    except:
        pass
    return None

# ========== المدخل الرئيسي ==========
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Halimtool - أداة مسح منافذ تعليمية")
    parser.add_argument("target", help="الهدف (IP أو Domain)")
    parser.add_argument("-p", help="نطاق المنافذ، مثال: 20-100 أو 443", default="1-1024")
    parser.add_argument("-t", type=int, default=100, help="عدد الخيوط (الافتراضي: 100)")
    parser.add_argument("--skip-ping", action="store_true", help="تجاوز فحص Ping")
    args = parser.parse_args()

    print_banner()

    # تحليل نطاق المنافذ
    if '-' in args.p:
        start_port, end_port = map(int, args.p.split('-'))
    else:
        start_port = end_port = int(args.p)

    # تحويل الهدف إلى IP
    try:
        target_ip = socket.gethostbyname(args.target)
    except:
        print(f"{RED}[!] اسم المضيف غير صالح.{RESET}")
        sys.exit(1)

    print(f"\n{GREEN}[+] الهدف:{RESET} {args.target} ({target_ip})")
    
    if not check_host(target_ip, args.skip_ping):
        print(f"{RED}[!] تم الإلغاء.{RESET}")
        sys.exit(1)

    print(f"{GREEN}[+] النطاق:{RESET} {start_port}-{end_port}")
    print(f"{GREEN}[+] الخيوط:{RESET} {args.t}")
    print(f"{GREEN}[+] البدء:{RESET} {datetime.now()}\n")

    open_ports = []

    with ThreadPoolExecutor(max_workers=args.t) as executor:
        futures = {executor.submit(scan_port, target_ip, port): port for port in range(start_port, end_port+1)}
        for future in as_completed(futures):
            result = future.result()
            if result:
                port, service = result
                print(f"{GREEN}[+] منفذ {port} مفتوح{RESET} → {YELLOW}{service}{RESET}")
                open_ports.append(result)

    # حفظ التقرير
    filename = f"scan_{args.target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, 'w') as f:
        f.write(f"Halimtool Report\nTarget: {args.target}\nPorts: {start_port}-{end_port}\n")
        f.write(f"Time: {datetime.now()}\n{'-'*40}\n")
        for port, service in open_ports:
            f.write(f"Port {port} Open → {service}\n")
        f.write(f"{'-'*40}\nTotal: {len(open_ports)}\n")

    print("\n" + BLUE + "-"*50 + RESET)
    print(f"{GREEN}[✓] اكتمل. المفتوحة: {BOLD}{len(open_ports)}{RESET}")
    print(f"{GREEN}[✓] التقرير: {YELLOW}{filename}{RESET}")
    print(BLUE + "="*50 + RESET)
