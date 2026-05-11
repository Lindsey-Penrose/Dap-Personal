import requests
import json

# Send a GET request to the API
response = requests.get('https://jsonplaceholder.typicode.com/posts/1')

# Parse the JSON response
data = json.loads(response.text)

# Print the title of the post
print(data['title'])