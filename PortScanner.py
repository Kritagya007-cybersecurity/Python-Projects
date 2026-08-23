import sys
import socket
from datetime import datetime #Define the target host and port range 5

if len(sys.argv) == 2:
    target = socket.gethostbyname(sys.argv[1]) #Translate hostname to IPV4
else:
    print("Invalid amount of arguments.")
    print("Syntax: python3 port_scanner.py <ip>")

#Add a preety banner 
print("-" * 50) 
print("Scanning Target: " + target) 
print("Scanning started at: " + str(datetime.now()))
print("-" * 50)

try:
    for port in range(50, 85): #Scan ports from 50 to 85
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #Create a socket object
        socket.setdefaulttimeout(1) #Set default timeout for socket operations
        result = s.connect_ex((target, port)) #connect to the target host and port
        if result == 0: #If the connection was successful
            print("Port {} is open".format(port)) #Print that the port is open
            s.close() #Close the socket

except KeyboardInterrupt: #Handle keyboard interrupt
    print("\nExiting Program.")
    sys.exit()

except socket.gaierror: #Handle address-related errors
    print("\nHostname could not be resolved.")
    sys.exit()

except socket.error: #Handle socket errors
    print("\nServer not responding.")
    sys.exit()