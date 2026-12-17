def format_url(domain):
    full_url = "https://" + domain + "/login"
    return full_url

site1 = format_url("google.com")
site2 = format_url("target-website.com")
site3 = format_url("192.168.1.1")

print(site1)
print(site2)
print(site3)

