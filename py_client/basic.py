import requests

res = requests.get(
    "http://localhost:8000/api/",
    params={'abc':'API'},
    json = {'query':'Hello India'}
)

print(res.status_code)
print(res.json())
