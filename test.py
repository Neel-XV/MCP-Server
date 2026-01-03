from main import fetch_page

if __name__ == "__main__":
    url = "https://github.com/alexeygrigorev/minsearch"
    print(f"Using the 'fetch_page' tool from main.py...")
    print(f"Fetching content for: {url}...")
    
    try:
        # fetch_page is a FunctionTool (due to the @mcp.tool decorator), accessing the underlying function via .fn
        content = fetch_page.fn(url)
        
        print("Content fetched successfully!")
        print("-" * 20)
        print(f"Total characters returned: {len(content)}")
        print("-" * 20)
        
        # Verify the content
        if len(content) > 0:
            print("Snippet from response:")
            print(content[:300] + "...")
        else:
            print("Response was empty.")
            
    except Exception as e:
        print(f"An error occurred: {e}")
