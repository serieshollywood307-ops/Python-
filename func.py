socket={
    400:"successfull",
    401:"forbidon error",
    501:"ok"
   }
def work(data):
   a=int(input("Enter the number 400,401,501:- "))
   bob=data.get(a)
   return bob
result=work(socket)
print(result)
