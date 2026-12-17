import requests
 
print(requests.get("https://api.github.com/users/octocat").json())

