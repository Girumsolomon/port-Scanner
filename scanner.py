#!/bin/python
import sys
import socket
from datetime import datetime

#define our target
if len(sys.argv) == 2:
	target = socket.gethostbyname(sys.argv[1])  #translate hostname to IPv4
else:
	print("Invalid amount of arguments")
	print("syntax: pyhone3 scanner.py <ip>")
	
print("=" * 50)	
print("Scanner target " + target)
print("Time started : " +str(datetime.now()))
print("=" * 50)

try: 
	for port in range(1,65535):
		s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		socket.setdefaulttimeout(1)
		result = s.connect_ex((target,port))
		#print("Checking port {}".format(port))
		if result ==0:
			print("port {} is open".format(port))
		s.close()
		
except keyboardInterrupt:
	print("\nExiting program")
	sys.exit()
	
except socketgaierror:
	print("HOST NAME COULD'T BE RESOLVED")
	sys.exit()
	
except socket.error:
	print("Couldn't connect server")
	sys.exit()
