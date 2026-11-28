# dev.to MCP Server
 
A small [FastMCP](https://gofastmcp.com) server that lets AI clients (Cline, Claude Desktop, etc.) manage articles on [dev.to](https://dev.to).
 
## Tools
 
| Tool | Description |
|------|-------------|
| `health` | Check that the server is running |
| `list_my_articles` | List all your articles (published and drafts) |
| `get_article` | Get a published article by its numeric ID |
| `post_article` | Create a new article (draft by default) |
| `update_article` | Update an existing article by ID |
 
> `get_article` only works for published articles. To read a draft, find it in the `list_my_articles` result.
 
## Setup
 
1. Clone the repo and install dependencies:
```bash
pip install fastmcp requests python-dotenv
```
 
2. Generate an API key at dev.to → Settings → Extensions.
3. Create a `.env` file in the project root:
```
API_KEY=your_devto_api_key
```
 
4. Run the server:
```bash
python server.py
```
 
## Testing
 
Use the MCP Inspector:
 
```bash
npx @modelcontextprotocol/inspector
```
 
Connect to the server, open the **Tools** tab, and run `health` first. Then try `post_article` with just a `title` and `content`. It saves as a draft by default, so nothing goes public.
 
## Project structure
 
```
server.py   # MCP tool definitions
dev_to.py   # dev.to API calls and response handling
.env        # API key (not committed)
```
 
## Notes
 
- `published` defaults to `False` on both `post_article` and `update_article`. Pass `True` to publish.
- `tags` is a comma-separated string (max 4 tags).
 
