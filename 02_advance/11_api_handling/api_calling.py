import requests

def fetch_random_user():
    url = "https://api.freeapi.app/api/v1/public/randomusers"

    querystring = {"page":"1","limit":"10"}

    headers = {"accept": "application/json"}

    response=requests.get(url,headers=headers,params=querystring)
    data=response.json()


    if data["success"] and "data" in data :
        user_data=data['data']['data']
        for user in user_data:
            print(f"{user['name']['first']} {user['name']['last']}")


fetch_random_user()


