import requests

user=input("Enter your Github Username:- ")
url=requests.get(f"https://api.github.com/users/{user}")
if url.status_code==200:
  data=url.json()
  print("--- GITHUB USER PROFILE ---")
  print("Username:", data['login'])
  print("Name:", data['name'])
  print("Location:", data['location'])
  print("Public Repositories:", data['public_repos'])
  print("Followers:", data['followers'])
else:
  print("User data not found")
