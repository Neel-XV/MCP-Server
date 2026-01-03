import os
import requests
import zipfile
import minsearch

def download_file(url, filename):
    if os.path.exists(filename):
        print(f"{filename} already exists, skipping download.")
        return
    print(f"Downloading {url}...")
    response = requests.get(url)
    response.raise_for_status()
    with open(filename, 'wb') as f:
        f.write(response.content)
    print("Download complete.")

def load_documents(zip_filename):
    documents = []
    with zipfile.ZipFile(zip_filename, 'r') as zf:
        for file_info in zf.infolist():
            if file_info.filename.endswith(('.md', '.mdx')):
                # Remove the first part of the path
                parts = file_info.filename.split('/', 1)
                if len(parts) > 1:
                    clean_filename = parts[1]
                else:
                    clean_filename = parts[0]
                
                if not clean_filename: # Skip empty filenames (e.g. if root dir matched)
                    continue

                with zf.open(file_info) as f:
                    content = f.read().decode('utf-8', errors='ignore')
                    documents.append({
                        "content": content,
                        "filename": clean_filename
                    })
    return documents

def get_index(docs):
    index = minsearch.Index(
        text_fields=['content'],
        keyword_fields=['filename']
    )
    index.fit(docs)
    return index

def search(query, index):
    return index.search(query, num_results=5)

if __name__ == "__main__":
    url = "https://github.com/jlowin/fastmcp/archive/refs/heads/main.zip"
    zip_filename = "fastmcp-main.zip"
    
    download_file(url, zip_filename)
    docs = load_documents(zip_filename)
    
    print(f"Loaded {len(docs)} documents.")
    
    index = get_index(docs)
    
    query = "demo"
    print(f"\nSearching for: '{query}'")
    results = search(query, index)
    
    for i, res in enumerate(results):
        print(f"\nResult {i+1}: {res['filename']}")
        print(f"Snippet: {res['content'][:100]}...")
