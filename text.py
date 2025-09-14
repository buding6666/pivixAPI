import requests
import json



url = "http://127.0.0.1:8010/signup"
data = {
    "password" :"123456155",
    "username":"uuwuu"           
}

heards = {
    "Content-Type":"application/x-www-form-urlencoded"
}


response = requests.post(url, data=data, headers=heards)
print(response)
if response.status_code  == 200:
    print(response.json())