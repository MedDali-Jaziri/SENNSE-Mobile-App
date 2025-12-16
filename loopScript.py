# import requests

# # Define the URL and the payload
# url = "http://localhost:8080/api/v1/8sz6b0bianly1v87cz3k/telemetry"
# headers = {"Content-Type": "application/json"}
# data = {"temperature": 90}

# # Loop to send the POST request 10 times
# for i in range(10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000):
#     response = requests.post(url, headers=headers, json=data)
    
#     # Print the response details
#     print(f"Request {i+1}:")
#     print("Status Code:", response.status_code)
#     print("Response Text:", response.text)
#     print("-" * 20)


# import datetime

# # Unix timestamp in milliseconds
# timestamp_ms = 1721223629835

# # Convert to seconds by dividing by 1000
# timestamp_s = timestamp_ms / 1000

# # Convert to datetime
# dt = datetime.datetime.utcfromtimestamp(timestamp_s)

# print(dt)  # Output: 2024-07-24 08:41:34.878000


import requests
import json

# ThingsBoard instance details
thingsboard_url = "http://localhost:8080"
device_id = "7fbb9e80-483a-11ef-af38-7b7b1b478dd6"
access_token = "eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJ0ZW5hbnRAdGhpbmdzYm9hcmQub3JnIiwidXNlcklkIjoiMjlmOWU5YzAtZTc3OC0xMWVlLWEzMzktMTNkNjhjYTc3MWI5Iiwic2NvcGVzIjpbIlRFTkFOVF9BRE1JTiJdLCJzZXNzaW9uSWQiOiI3M2IyMTVlZi02ZWZiLTQzMzktYWFkYy03MjBmYjc4MDYzNTUiLCJpc3MiOiJ0aGluZ3Nib2FyZC5pbyIsImlhdCI6MTcyMzIxMTEwNiwiZXhwIjoxNzIzMjIwMTA2LCJlbmFibGVkIjp0cnVlLCJpc1B1YmxpYyI6ZmFsc2UsInRlbmFudElkIjoiMjliNDdjNTAtZTc3OC0xMWVlLWEzMzktMTNkNjhjYTc3MWI5IiwiY3VzdG9tZXJJZCI6IjEzODE0MDAwLTFkZDItMTFiMi04MDgwLTgwODA4MDgwODA4MCJ9.VB3vOP5QcwlwdA-NXcgpwekldLrtEwNCVlwV1e9ASwXWaLNgPCCmnu4DbdDVAA1JFEKgRvjo3SPHvNqRmA1cMw"

# Headers for authentication
headers = {
    "Content-Type": "application/json",
    "X-Authorization": "Bearer " + access_token
}

# Time range for telemetry data (e.g., last 30 days)
start_ts = 1721174400000  # Replace with actual start timestamp in milliseconds
end_ts = 1723043848787    # Replace with actual end timestamp in milliseconds
limit = 1296000

# Fetch telemetry data for the old key (temperature)
old_key = "Temperature"
fetch_url = f"{thingsboard_url}/api/plugins/telemetry/DEVICE/{device_id}/values/timeseries"
params = {
    "keys": old_key,
    "startTs": start_ts,
    "endTs": end_ts,
    "limit": limit
}

response = requests.get(fetch_url, headers=headers, params=params)
if response.status_code == 200:
    telemetry_data = response.json().get(old_key, [])
else:
    print("Failed to fetch telemetry data:", response.content)
    telemetry_data = []

# Write telemetry data to the new key (temperature_Node1)
new_key = "TempC_ESP32_003"
# post_url = f"{thingsboard_url}/api/v1/fclnh8xmdew26ur3wl7q/telemetry"
post_url = f"{thingsboard_url}/api/plugins/telemetry/DEVICE/{device_id}/timeseries/ANY"

for data_point in telemetry_data:
    timestamp = data_point["ts"]
    value = data_point["value"]
    
    # Prepare payload for new key
    payload = json.dumps({
        "ts": timestamp,
        "values": {
            new_key: value
        }
    })
    
    # Post data to ThingsBoard
    response = requests.post(post_url, headers=headers, data=payload)
    if response.status_code != 200:
        print(f"Failed to write telemetry data at {timestamp}: {response.content}")

print("Telemetry data copied successfully.")
