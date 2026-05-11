# import requests
# response = requests.get('https://jsonplaceholder.typicode.com/comments')
# data = response.json()
# print(data)

import requests
response = requests.get('https://api.openweathermap.org/data/2.5/weather?q=London&appid=fab9cb68d6923280db6349ea104bb071')
data = response.json()
print(data)