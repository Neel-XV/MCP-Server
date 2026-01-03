from main import fetch_page
import re

if __name__ == "__main__":
    url = "https://datatalks.club/"
    print(f"Fetching content for: {url}...")
    try:
        content = fetch_page.fn(url)
        # Using regex to find "data" case-insensitively
        matches = re.findall(r"data", content, re.IGNORECASE)
        count = len(matches)
        print(f"The word 'data' appears {count} times on {url}")
    except Exception as e:
        print(f"An error occurred: {e}")
