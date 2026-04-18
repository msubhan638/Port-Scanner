import socket
import threading
import tkinter as tk
from tkinter import ttk, messagebox

# Author: Muhammad Subhan Khawar

def scan_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            output_box.insert(tk.END, f"Port {port} is OPEN\n", "open")
            with open("results.txt", "a") as f:
                f.write(f"Port {port} is OPEN\n")

        s.close()
    except:
        pass


def start_scan():
    target = ip_entry.get()
    start_port = int(start_entry.get())
    end_port = int(end_entry.get())

    output_box.delete(1.0, tk.END)
    progress['value'] = 0

    # clear old results file
    open("results.txt", "w").close()

    total_ports = end_port - start_port + 1

    output_box.insert(tk.END, "Scanning started...\n\n")

    def run():
        count = 0

        for port in range(start_port, end_port + 1):
            t = threading.Thread(target=scan_port, args=(target, port))
            t.start()

            count += 1
            progress['value'] = (count / total_ports) * 100
            root.update_idletasks()

        output_box.insert(tk.END, "\nScanning completed!\n")
        messagebox.showinfo("Done", "Scanning Completed!")

    threading.Thread(target=run).start()


def main():
    global root, ip_entry, start_entry, end_entry, output_box, progress

    root = tk.Tk()
    root.title("Advanced Port Scanner (GUI)")
    root.geometry("650x550")
    root.configure(bg="#1e1e2f")

    # Title
    tk.Label(root, text="Advanced Port Scanner",
             font=("Arial", 18, "bold"),
             fg="white", bg="#1e1e2f").pack(pady=10)

    frame = tk.Frame(root, bg="#1e1e2f")
    frame.pack()

    tk.Label(frame, text="IP:", fg="white", bg="#1e1e2f").grid(row=0, column=0, padx=5, pady=5)
    ip_entry = tk.Entry(frame)
    ip_entry.grid(row=0, column=1)

    tk.Label(frame, text="Start Port:", fg="white", bg="#1e1e2f").grid(row=1, column=0, padx=5, pady=5)
    start_entry = tk.Entry(frame)
    start_entry.grid(row=1, column=1)

    tk.Label(frame, text="End Port:", fg="white", bg="#1e1e2f").grid(row=2, column=0, padx=5, pady=5)
    end_entry = tk.Entry(frame)
    end_entry.grid(row=2, column=1)

    tk.Button(root, text="Start Scan",
              command=start_scan,
              bg="#00adb5", fg="white",
              font=("Arial", 10, "bold")).pack(pady=10)

    # Progress Bar
    progress = ttk.Progressbar(root, length=500)
    progress.pack(pady=10)

    # Output box
    output_box = tk.Text(root, height=18)
    output_box.pack(pady=10)

    # Color config
    output_box.tag_config("open", foreground="green")

    root.mainloop()


if __name__ == "__main__":
    main()