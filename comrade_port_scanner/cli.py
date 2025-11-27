import socket
import argparse
import pyfiglet
from colorama import Fore, Style


def main():
    parser = argparse.ArgumentParser(description="Simple CLI port scanner")
    parser.add_argument("-i", "--ip", required=True, help="Target IP address")
    parser.add_argument("-s", "--start", type=int, required=True, help="Start port")
    parser.add_argument("-e", "--end", type=int, required=True, help="End port")

    args = parser.parse_args()



    ip = args.ip
    start_port = args.start
    end_port = args.end

    hi = pyfiglet.figlet_format("COMRADE_PORT__SCANNER__",font="slant")
    print(Fore.WHITE + hi + Style.RESET_ALL)
    print(Fore.RED + "*" * 50 + Style.RESET_ALL)




    print(Fore.WHITE+f"Scanning ports {start_port} to {end_port} on {ip}..."+Style.RESET_ALL)
    print(Fore.RED + "*" * 50 + Style.RESET_ALL)
    for port in range(start_port, end_port + 1):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(5)
                result = s.connect_ex((ip, port))
                if result == 0:
                    print(Fore.WHITE+f"Port {port} is OPEN"+Style.RESET_ALL)
                else:
                    print(Fore.RED+f"Port {port} is CLOSED"+Style.RESET_ALL)
        except Exception as e:
            print(Fore.BLUE+f"Error scanning port {port}: {e}"+Style.RESET_ALL)

if __name__ == "__main__":
    main()            




