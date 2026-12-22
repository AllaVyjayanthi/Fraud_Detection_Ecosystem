import socket
import subprocess
import sys
import os

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

def main():
    ip = get_local_ip()
    print("=" * 65)
    print("  HOW TO SHARE YOUR PROJECT WITH A FRIEND")
    print("=" * 65)
    print(f"\n[1] IF YOUR FRIEND IS ON THE SAME WI-FI / MOBILE HOTSPOT:")
    print(f"    Send them these direct links to open on their phone or laptop:")
    print(f"    - Portal Home:    http://{ip}:8000")
    print(f"    - Fake News App:  http://{ip}:5000")
    print(f"    - Credit Fraud:   http://{ip}:8501")
    print("\n" + "-" * 65)
    print(f"[2] IF YOUR FRIEND IS AT THEIR OWN HOME (ANYWHERE IN THE WORLD):")
    print(f"    You can create an instant public HTTPS link using LocalTunnel:")
    print(f"    Run this command in a new terminal:")
    print(f"      npx localtunnel --port 8000")
    print(f"    Or for the Streamlit app:")
    print(f"      npx localtunnel --port 8501")
    print("=" * 65 + "\n")

if __name__ == "__main__":
    main()
