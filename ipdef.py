def create_target(ip,port):
   return "Scanning " + ip + " on port "+ port
ip=input("Enter your Ip:- ")
port=input("Enter your port:- ")
bar= create_target(ip,port)
print(bar)
