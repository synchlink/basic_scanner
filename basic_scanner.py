#!/usr/bin/python3
import socket
from concurrent.futures import ThreadPoolExecutor
from itertools import repeat

#
# Author: synchr0niz3d
# Description: This program was created to learn more about Python, sockets, threading, etc.
# Date: March 31st, 2026
#

#Initializing global variables
banner = "=" * 10
command = ""
commands = banner + "\nSH = Set Host\nPS = Port Scan\nRS = Range Scan\nGH = Get Hostname\nC = Commands (This Menu)\nX = Exit\n" + banner 
info_banner = banner + "\nWelcome to simple Python Scanner.\nThis is going to be some basic commands on how to run this script.\n" 
host = 0
port = 0
start_port = 0
end_port = 0
scan_type = ""

#Going to implement this later probably
#ports = {
#        "80": "GET / HTTP/1.1\r\n\r\n"
#        }

def portscan(host, port, scan_type):
    sys_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sys_socket.settimeout(1)
    port_check = sys_socket.connect_ex((host, int(port)))
    if port_check == 0:
        try:
            service = sys_socket.recv(1024)
            print(f">>>PORT {port} OPEN - SERVICE {service}")
        except:
            print(f">>>PORT {port} OPEN")
# Checks to see if its a range scan so it doesn't spam port closed.
    elif port_check != 0 and scan_type == "rs":
        pass

    else:
        print(f">>>PORT {port} CLOSED.")
    sys_socket.close()
   
#Running banner initially
print(info_banner)
print(commands)

#Creating an interface that will allow the program to run continuously until the user is done
try:
    while True:
        try:
            command = input("Enter Command: ").lower()
            if command == "sh":
                host = input("IP/Host: ")
            
            # Logic for port scan
            elif command == "ps":
                scan_type = "ps"
                port = input("Port: ")
                if host == 0 or int(port) == 0:
                    print("Please set the host with SH.")
                elif host != 0 and int(port) > 0:
                    host = socket.gethostbyname(host)
                    try:
                        host = socket.gethostbyname(host)
                        portscan(host, port)
                    except ValueError:
                        print("Please go back and set a real host and port.")
                    except socket.gaierror:
                        print("Please provide a valid hostname or IP")
            
            # Logic for range scan    
            elif command == "rs":
                scan_type = "rs"
                start_port = input("First Port: ")
                end_port = input("End Port: ")
                if host == 0 or int(start_port) == 0 or int(end_port) == 0:
                    print("Please set the host with SH.")
                
                elif host != 0 and int(start_port) != 0 and int(end_port) != 0:
                    host = socket.gethostbyname(host)
                    port_range = range(int(start_port), int(end_port) + 1)
                    try:
                        with ThreadPoolExecutor(max_workers=100) as executor:
                            executor.map(portscan, repeat(host), port_range, repeat(scan_type))
                    except ValueError:
                        print("Please make sure you are setting a real host, and port # range.")
                    except socket.gaierror:
                        print("Please provide a valid hostname or IP.")
            
            # Logic for getting hostname
            elif command == "gh":
                try:
                    print(f"Domain is {socket.gethostbyaddr(host)}")
                except TypeError:
                    print("Please provide a real IP for reverse lookup.")

            # Logic for repeating commands
            elif command == "c":
                print(commands)

            elif command == "x" or command == "exit":
                break

            else:
                print(f"Please use a real command.\n{commands}")

        except ValueError:
            print("Please use one of the previously listed commands.\n")
            print(commands)

except KeyboardInterrupt:
    print("\nExiting Scanner...")

