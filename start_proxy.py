import subprocess
import sys

host = input("PC local IP: ")
login = input("Username:password: ")

try:
    subprocess.run([
        sys.executable, "-m", "proxy",
        "--hostname", host,
        "--port", "8899",
        "--basic-auth", login,
    ])
except KeyboardInterrupt:
    print("Proxy stopped.")