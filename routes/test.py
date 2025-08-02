import requests

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJ1c2VybmFtZSI6IkFzd2luMjEwOTIwMDIiLCJyb2xlIjoiYWRtaW4iLCJleHAiOjE3NTQxMzExNTR9.IqoB0QOuIFt3FyUVo4TNU4Wl1szh1r7msB09tGV1YWY"

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get("http://localhost:5000/profile", headers=headers)
print(response.json())
