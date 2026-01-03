import os
import zipfile
import requests
import minsearch
from fastmcp import FastMCP

mcp = FastMCP("Demo 🚀")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def fetch_page(url: str) -> str:
    """
    Fetch the content of a web page as markdown using Jina Reader.
    
    Args:
        url: The URL of the page to fetch.
    """
    jina_url = f"https://r.jina.ai/{url}"
    print(f"Fetching: {jina_url}")
    response = requests.get(jina_url)
    response.raise_for_status()
    return response.text

# --- Documentation Search Logic ---
DOCS_URL = "https://github.com/jlowin/fastmcp/archive/refs/heads/main.zip"
ZIP_FILENAME = "fastmcp-main.zip"
_index = None

def get_initialized_index():
    """Download and index documents on demand."""
    global _index
    if _index is not None:
        return _index

    if not os.path.exists(ZIP_FILENAME):
        response = requests.get(DOCS_URL)
        response.raise_for_status()
        with open(ZIP_FILENAME, 'wb') as f:
            f.write(response.content)

    documents = []
    with zipfile.ZipFile(ZIP_FILENAME, 'r') as zf:
        for info in zf.infolist():
            if info.filename.endswith(('.md', '.mdx')):
                clean_name = info.filename.split('/', 1)[-1]
                if not clean_name: continue
                with zf.open(info) as f:
                    content = f.read().decode('utf-8', errors='ignore')
                    documents.append({"content": content, "filename": clean_name})

    _index = minsearch.Index(text_fields=['content'], keyword_fields=['filename'])
    _index.fit(documents)
    return _index

@mcp.tool()
def search_docs(query: str) -> list[dict]:
    """
    Search FastMCP documentation for the given query.
    
    Args:
        query: The search query.
    """
    print(f"Searching docs for: {query}")
    index = get_initialized_index()
    return index.search(query, num_results=5)
# --- End of Search Logic ---

if __name__ == "__main__":
    mcp.run()