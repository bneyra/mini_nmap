import argparse
import json
import csv
import socket
import time
from concurrent.futures import ThreadPoolExecutor

def scan_port(target, port, timeout=1):
    result = {"target": target, "port": port, "state": "closed", "rtt": None, "banner": ""}

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        start = time.time()
        connection = sock.connect_ex((target, port))
        end = time.time()

        result["rtt"] = round(end - start, 6)

        if connection == 0:
            result["state"] = "open"

            try:
                sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
                banner = sock.recv(1024).decode(errors="ignore")
                result["banner"] = banner.strip()
            except:
                pass

        sock.close()
        return result

    except:
        return result


def parse_ports(port_arg):
    ports = set()

    if "-" in port_arg:  
        start, end = port_arg.split("-")
        return list(range(int(start), int(end) + 1))

    if "," in port_arg:  
        return [int(p) for p in port_arg.split(",")]

    return [int(port_arg)]


def save_csv(results, filename="scan_results.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["target", "port", "state", "rtt", "banner"])
        writer.writeheader()
        writer.writerows(results)


def save_json(results, filename="scan_results.json"):
    with open(filename, "w") as file:
        json.dump(results, file, indent=4)


def main():
    parser = argparse.ArgumentParser(description="Mini Nmap PRO")
    parser.add_argument("target", help="IP o dominio objetivo")
    parser.add_argument("-p", "--ports", required=True, help="Puertos (80,443,8080 o 20-200)")
    parser.add_argument("-t", "--threads", type=int, default=50, help="Número de hilos (default 50)")

    args = parser.parse_args()

    target = args.target
    ports = parse_ports(args.ports)

    print(f"\n⏳ Escanenando {target} ...")
    print(f"Puertos: {len(ports)} | Threads: {args.threads}")
    print("-" * 50)

    results = []

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = [executor.submit(scan_port, target, port) for port in ports]
        for future in futures:
            result = future.result()
            if result["state"] == "open":
                print(f"[OPEN] {result['port']} | RTT: {result['rtt']}s | Banner: {result['banner'][:30]}")
            results.append(result)

    print("\nGuardando archivos...")
    save_csv(results)
    save_json(results)

    print("✔ Listo: scan_results.csv y scan_results.json\n")


if __name__ == "__main__":
    main()
