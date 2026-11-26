# Pagination and Rate Limits

## Description
This project demonstrates offset pagination, cursor pagination using FastAPI, GitHub API rate limits, and handling rate limits using Python.

## Requirements
- Python
- Requests
- FastAPI
- Uvicorn

## Installation

Install the required packages:

```bash
python -m pip install requests fastapi uvicorn
```

## 1. Offset Pagination
- Fetches posts from JSONPlaceholder API.
- Retrieves 20 posts per page.
- Continues until an empty page is returned.
- Prints the total number of posts (100).

## 2. Cursor Pagination
- Creates a mock API using FastAPI.
- Returns two items per request.
- Uses `next_cursor` to fetch the next set of items.
- Collects all five items using a while loop.

Start the FastAPI server:

```bash
python -m uvicorn pagination_rate_limits:app --reload
```

Run the cursor pagination function from a second terminal.

## 3. GitHub Rate Limits
Calls the GitHub rate limit API:

```text
https://api.github.com/rate_limit
```

Prints the `X-RateLimit-Remaining` response header.

## 4. Safe GET Function
The `safe_get(url)` function:
- Checks the remaining API requests.
- Reads the reset time when the limit reaches zero.
- Waits until the reset time.
- Retries the API request.

## 5. Cursor Pagination vs Offset Pagination
1. Cursor pagination is better when working with large amounts of data.
2. It works well when new records are frequently added or deleted.
3. It is more efficient than offset pagination for fetching data from large datasets.

## Technologies Used
- Python
- Requests
- FastAPI
- Uvicorn

## Author
Python Practice Project