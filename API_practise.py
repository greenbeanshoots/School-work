import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# CREATE (POST)
new_post = {"title": "Test", "body": "Hello API", "userId": 1}
r = requests.post(f"{BASE_URL}/posts", json=new_post)
print("POST:", r.status_code, r.json())

# READ (GET)
r = requests.get(f"{BASE_URL}/posts/1")
print("GET:", r.status_code, r.json())

# UPDATE (PUT)
updated = {"id": 1, "title": "Updated", "body": "Updated body", "userId": 1}
r = requests.put(f"{BASE_URL}/posts/1", json=updated)
print("PUT:", r.status_code, r.json())

# DELETE
r = requests.delete(f"{BASE_URL}/posts/1")
print("DELETE:", r.status_code)
# LIST (GET)
r = requests.get(f"{BASE_URL}/posts")
print("LIST:", r.status_code, len(r.json()), "posts found")