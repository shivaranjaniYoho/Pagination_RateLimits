import requests

url = "https://jsonplaceholder.typicode.com/posts"

page = 1
limit = 20
all_posts = []

while True:
    response = requests.get(
        url,
        params={"_page": page, "_limit": limit}
    )

    posts = response.json()

    if not posts:
        break

    all_posts.extend(posts)

    print(f"Page {page}: {len(posts)} posts")

    page += 1

print("Total posts:", len(all_posts))

from fastapi import FastAPI

app = FastAPI()

items = [
    {"id": 1, "name": "Apple"},
    {"id": 2, "name": "Banana"},
    {"id": 3, "name": "Orange"},
    {"id": 4, "name": "Mango"},
    {"id": 5, "name": "Grapes"}
]


@app.get("/items")
def get_items(next_cursor: int = 0):

    limit = 2

    data = items[next_cursor:next_cursor + limit]

    if next_cursor + limit < len(items):
        next_cursor_value = next_cursor + limit
    else:
        next_cursor_value = None

    return {
        "items": data,
        "next_cursor": next_cursor_value
    }

from fastapi import FastAPI

app = FastAPI()

items = [
    {"id": 1, "name": "Apple"},
    {"id": 2, "name": "Banana"},
    {"id": 3, "name": "Orange"},
    {"id": 4, "name": "Mango"},
    {"id": 5, "name": "Grapes"}
]


@app.get("/items")
def get_items(next_cursor: int = 0):

    limit = 2

    data = items[next_cursor:next_cursor + limit]

    if next_cursor + limit < len(items):
        next_cursor_value = next_cursor + limit
    else:
        next_cursor_value = None

    return {
        "items": data,
        "next_cursor": next_cursor_value
    }

def collect_all_items():

    url = "http://127.0.0.1:8000/items"

    cursor = 0
    all_items = []

    while cursor is not None:

        response = requests.get(
            url,
            params={"next_cursor": cursor}
        )

        data = response.json()

        all_items.extend(data["items"])

        cursor = data["next_cursor"]

    print("All cursor items:", all_items)
    print("Total items:", len(all_items))

    
url = "https://api.github.com/rate_limit"

response = requests.get(url)

remaining = response.headers.get("X-RateLimit-Remaining")

print("GitHub remaining requests:", remaining)

import time


def safe_get(url):

    while True:

        response = requests.get(url)

        remaining = int(
            response.headers.get("X-RateLimit-Remaining", 1)
        )

        if remaining == 0:

            reset_time = int(
                response.headers.get("X-RateLimit-Reset")
            )

            wait_time = max(0, reset_time - time.time())

            print("Rate limit reached. Waiting...")

            time.sleep(wait_time + 1)

            continue

        return response


# Testing safe_get()

response = safe_get("https://api.github.com/rate_limit")

print("Status:", response.status_code)

print(
    "Remaining requests:",
    response.headers.get("X-RateLimit-Remaining")
)

