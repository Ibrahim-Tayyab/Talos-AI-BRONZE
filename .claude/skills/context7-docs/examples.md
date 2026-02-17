# Context7 Documentation Examples

## Example 1: Getting Playwright Documentation

**Scenario:** Need to implement WhatsApp Web automation

**Step 1: Resolve Library ID**
```
User: I need documentation for Playwright Python to automate WhatsApp Web

Claude uses: resolve-library-id
Arguments: { "libraryName": "playwright python" }

Result: { "libraryId": "/microsoft/playwright-python" }
```

**Step 2: Fetch Specific Documentation**
```
Claude uses: get-library-docs
Arguments: {
  "libraryId": "/microsoft/playwright-python",
  "topic": "persistent browser context authentication",
  "tokens": 8000
}
```

**Result:** Up-to-date documentation on:
- `launch_persistent_context()` method
- User data directory handling
- Session persistence
- Cookie management

## Example 2: Gmail API Authentication

**Scenario:** Setting up Gmail OAuth for email watcher

```
User: How do I authenticate with Gmail API using OAuth2?

Claude uses: get-library-docs
Arguments: {
  "libraryId": "/googleapis/google-auth-library-python",
  "topic": "OAuth2 installed app flow credentials",
  "tokens": 6000
}
```

**Key Documentation Returned:**
```python
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def get_credentials():
    flow = InstalledAppFlow.from_client_secrets_file(
        'credentials.json', SCOPES
    )
    creds = flow.run_local_server(port=0)
    return creds
```

## Example 3: MCP Server Development

**Scenario:** Creating a custom MCP server for the AI Employee

```
User: How do I create an MCP server with custom tools?

Claude uses: resolve-library-id
Arguments: { "libraryName": "mcp python sdk" }

Result: { "libraryId": "/modelcontextprotocol/python-sdk" }

Claude uses: get-library-docs
Arguments: {
  "libraryId": "/modelcontextprotocol/python-sdk",
  "topic": "server setup tool handlers",
  "tokens": 10000
}
```

**Documentation Returns:**
```python
from mcp.server import Server
from mcp.types import Tool, TextContent

server = Server("my-server")

@server.tool()
async def my_tool(arg1: str, arg2: int) -> str:
    """Tool description here."""
    return f"Result: {arg1}, {arg2}"

if __name__ == "__main__":
    server.run()
```

## Example 4: Watchdog File Monitoring

**Scenario:** Implementing filesystem watcher for drop folder

```
User: Show me how to use watchdog to monitor a folder for new files

Claude uses: get-library-docs
Arguments: {
  "libraryId": "/gorakhargosh/watchdog",
  "topic": "observer file system events handler",
  "tokens": 5000
}
```

**Documentation Returns:**
```python
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class MyHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            print(f"New file: {event.src_path}")

observer = Observer()
observer.schedule(MyHandler(), "/path/to/watch", recursive=False)
observer.start()
```

## Example 5: Anthropic Claude SDK

**Scenario:** Using Claude API for message processing

```
User: How do I use the Anthropic SDK to send messages to Claude?

Claude uses: get-library-docs
Arguments: {
  "libraryId": "/anthropics/anthropic-sdk-python",
  "topic": "messages api streaming tool use",
  "tokens": 8000
}
```

**Documentation Returns:**
```python
import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello, Claude!"}
    ]
)

print(message.content[0].text)
```

## Example 6: Caching Documentation Locally

**Script to cache frequently used docs:**

```python
# cache_docs.py
from pathlib import Path
from datetime import datetime
import json

class DocsCache:
    def __init__(self, vault_path: str):
        self.docs_dir = Path(vault_path) / 'Docs'
        self.docs_dir.mkdir(exist_ok=True)
        self.index_file = self.docs_dir / '_index.json'
        self.index = self._load_index()

    def _load_index(self) -> dict:
        if self.index_file.exists():
            return json.loads(self.index_file.read_text())
        return {}

    def _save_index(self):
        self.index_file.write_text(json.dumps(self.index, indent=2))

    def cache_doc(self, library_id: str, topic: str, content: str):
        """Cache documentation content."""
        # Create library directory
        lib_name = library_id.split('/')[-1]
        lib_dir = self.docs_dir / lib_name
        lib_dir.mkdir(exist_ok=True)

        # Create doc file
        safe_topic = topic.replace(' ', '_').replace('/', '_')[:50]
        doc_file = lib_dir / f"{safe_topic}.md"

        doc_content = f"""---
library_id: {library_id}
topic: {topic}
fetched: {datetime.now().isoformat()}
---

# {topic.title()}

{content}
"""
        doc_file.write_text(doc_content)

        # Update index
        key = f"{library_id}:{topic}"
        self.index[key] = {
            'file': str(doc_file.relative_to(self.docs_dir)),
            'fetched': datetime.now().isoformat()
        }
        self._save_index()

        return doc_file

    def get_cached(self, library_id: str, topic: str) -> str | None:
        """Get cached documentation if available."""
        key = f"{library_id}:{topic}"
        if key in self.index:
            doc_file = self.docs_dir / self.index[key]['file']
            if doc_file.exists():
                return doc_file.read_text()
        return None
```

## Example 7: Common Documentation Queries

### For Email Integration
```
get-library-docs:
  libraryId: "/googleapis/google-api-python-client"
  topic: "gmail api messages list send attachments"
```

### For Browser Automation
```
get-library-docs:
  libraryId: "/microsoft/playwright-python"
  topic: "page click fill wait_for_selector screenshot"
```

### For YAML Processing
```
get-library-docs:
  libraryId: "/yaml/pyyaml"
  topic: "safe_load dump frontmatter"
```

### For Environment Variables
```
get-library-docs:
  libraryId: "/theskumar/python-dotenv"
  topic: "load_dotenv find_dotenv override"
```

### For Async Programming
```
get-library-docs:
  libraryId: "/python/cpython"
  topic: "asyncio gather create_task await"
```

## Example 8: Integration with AI Employee

When building features, query documentation first:

```markdown
## Feature: Gmail Watcher

### Step 1: Get Current Gmail API Docs
- Query: gmail api python client messages list
- Library: /googleapis/google-api-python-client

### Step 2: Get Auth Docs
- Query: google oauth2 installed app flow
- Library: /googleapis/google-auth-library-python

### Step 3: Implement with Up-to-date Patterns
[Use returned documentation patterns]
```

This ensures all implementations use current API patterns and avoid deprecated methods.
