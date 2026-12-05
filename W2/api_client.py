import requests
host = "api.github.com"
path = "/users/octocat"
url = "https://" + host + path
try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    user_data = response.json()
    print(user_data)

    print("Please check the below information")
    print(f"[SUCCESS] Login: {user_data['login']} | Name: {user_data['name']} | Location: {user_data['location']} | Followers: {user_data['followers']} | Company: {user_data['company']}")
    print("Thank you")

except requests.exceptions.HTTPError as err:
    print(f"[API ERROR] {err}")

except requests.exceptions.RequestException as err:
    print(f"[NETWORK ERROR] {err}")

