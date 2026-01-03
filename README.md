# FastMCP MCP Server Project 🚀

A Model Context Protocol (MCP) server built with `FastMCP` that provides tools for web scraping and documentation searching.

## Features

- **`fetch_page`**: Fetches any web page and converts it to Markdown using the Jina Reader API.
- **`search_docs`**: A local search engine for the FastMCP documentation using `minsearch`.
- **`add`**: A simple utility tool to add two numbers.

## Prerequisites

- [uv](https://github.com/astral-sh/uv) installed on your system.
- Python 3.10 or higher.

## Installation

1. Clone the repository and navigate to the project directory.
2. The dependencies are managed by `uv`. You can install them by running:
   ```powershell
   uv sync
   ```

## Usage

### Running the MCP Server
To start the server using the Standard I/O (stdio) transport:
```powershell
uv run main.py
```

### Testing with MCP Inspector

You can use the official MCP Inspector to test the tools in a web interface:

```powershell
npx @modelcontextprotocol/inspector uv run main.py
```

## Project Structure

- `main.py`: The core MCP server implementation.
- `search.py`: Development script for testing `minsearch` indexing.
- `test.py`: Validation script for the `fetch_page` tool.
- `count_data.py`: Example application using the `fetch_page` tool to count word occurrences.
- `fastmcp-main.zip`: Local cache of the FastMCP documentation.
