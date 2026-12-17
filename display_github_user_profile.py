import requests

response=requests.get("https://api.github.com/users/octocat")
data=response.json()

print("--- GITHUB USER PROFILE ---")
print("Username:", data['login'])
print("Name:", data['name'])
print("Location:", data['location'])
print("Public Repositories:", data['public_repos'])
print("Followers:", data['followers'])
