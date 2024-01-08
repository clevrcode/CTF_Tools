# Requires module 'requests'
# see https://pypi.org/project/requests/
# pip install requests

import requests

url = "http://www.celtic.local/"
page = requests.get(url)
print("------------------------------------")
print(page.request)
print("------------------------------------")
print(page.cookies)
print("------------------------------------")
print(page.headers)
print("------------------------------------")
print(page.content)
print("------------------------------------")
