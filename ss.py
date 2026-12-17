import requests
occ=input("Enter the website name:- ")
r=requests.get(occ)
print(r.status_code)
