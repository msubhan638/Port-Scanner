import socket
import threading
import time

print("="*40)
print("     PORT SCANNER TOOL")
print("="*40)

target = input("Enter target IP: ")

# Validate IP
try:
    socket.gethostbyname(target)
except:
    print("Invalid IP ❌")
    exit()

start_port = int(input("Start port: "))
end_port = int(input("End port: "))

print(f"\nScanning {target} from {start_port} to {end_port}...\n")

start_time = time.time()

# Clear previous results
open("results.txt", "w").close()

lock = threading.Lock()

def scan(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown"

            output = f"Port {port} is OPEN ({service})"
            print(output)

            with lock:
                with open("results.txt", "a") as file:
                    file.write(output + "\n")

        s.close()
    except:
        pass

threads = []

for port in range(start_port, end_port + 1):
    t = threading.Thread(target=scan, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end_time = time.time()

print("\nScanning completed ✅")
print(f"Time taken: {end_time - start_time:.2f} seconds")