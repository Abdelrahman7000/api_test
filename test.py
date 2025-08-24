import requests
import json

# --- Step 1: Get the access token ---
# URL of your API's token endpoint
token_url = "http://127.0.0.1:8000/token"

# The credentials you are using to get the token
# Replace these with your actual username and password
credentials = {
    "username": "abdo",
    "password": "prettypassword" 
}

# The data needs to be form-encoded for this endpoint
response = requests.post(token_url, data=credentials)

# Check if the request was successful
if response.status_code == 200:
    token_info = response.json()
    access_token = token_info.get("access_token")
    print("Successfully obtained access token.")
else:
    print(f"Failed to get token. Status code: {response.status_code}")
    print("Response:", response.json())
    exit()

# --- Step 2: Use the token to call the protected endpoint ---
# URL of the licenses endpoint
licenses_url = "http://127.0.0.1:8000/license_details/"

# The token must be sent in the 'Authorization' header
headers = {
    "Authorization": f"Bearer {access_token}",
    "accept": "application/json"
}

# You can also pass query parameters like license_number
params = {
    "license_number": "143071" # Replace with an actual license number or remove for all
}

# Make the GET request to the licenses endpoint
response = requests.get(licenses_url, headers=headers, params=params)

# Check the final response
if response.status_code == 200:
    licenses_data = response.json()
    print("Successfully retrieved licenses.")
    print(json.dumps(licenses_data, indent=2))
else:
    print(f"Failed to retrieve licenses. Status code: {response.status_code}")
    print("Response:", response.json())