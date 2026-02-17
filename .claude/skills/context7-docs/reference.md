# Context7 Documentation Reference

## Context7 MCP Server Setup

### Installation

Add to your Claude Code MCP configuration (`~/.claude/settings.json`):

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@anthropic/context7-mcp"]
    }
  }
}
```

Or using Docker:
```json
{
  "mcpServers": {
    "context7": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "context7/mcp-server"]
    }
  }
}
```

## Available MCP Tools

### 1. resolve-library-id
Resolves a general library name to the exact Context7 library ID.

**Parameters:**
- `libraryName` (string, required): Library name to search for

**Example:**
```json
{
  "tool": "resolve-library-id",
  "arguments": {
    "libraryName": "playwright python"
  }
}
```

**Returns:**
```json
{
  "libraryId": "/microsoft/playwright-python",
  "description": "Playwright for Python - browser automation"
}
```

### 2. get-library-docs
Fetches documentation for a specific library.

**Parameters:**
- `libraryId` (string, required): Context7 library ID (e.g., "/microsoft/playwright-python")
- `topic` (string, optional): Specific topic to focus on
- `tokens` (number, optional): Max tokens for response (default: 10000)

**Example:**
```json
{
  "tool": "get-library-docs",
  "arguments": {
    "libraryId": "/microsoft/playwright-python",
    "topic": "page navigation and selectors",
    "tokens": 5000
  }
}
```

## Library ID Reference

### Python Core
| Library | Context7 ID | Topics |
|---------|-------------|--------|
| Python | `/python/cpython` | stdlib, asyncio, pathlib |
| Type Hints | `/python/typing` | annotations, generics |
| Dataclasses | `/python/cpython` | dataclasses module |

### Web Automation
| Library | Context7 ID | Topics |
|---------|-------------|--------|
| Playwright | `/microsoft/playwright-python` | browser, page, selectors |
| Selenium | `/seleniumhq/selenium` | webdriver, elements |
| BeautifulSoup | `/beautiful-soup-4/beautifulsoup4` | parsing, navigation |

### API Clients
| Library | Context7 ID | Topics |
|---------|-------------|--------|
| Google API | `/googleapis/google-api-python-client` | discovery, resources |
| Google Auth | `/googleapis/google-auth-library-python` | OAuth2, credentials |
| Requests | `/psf/requests` | sessions, auth, responses |
| HTTPX | `/encode/httpx` | async HTTP, HTTP/2 |

### Data Processing
| Library | Context7 ID | Topics |
|---------|-------------|--------|
| PyYAML | `/yaml/pyyaml` | loading, dumping, safe_load |
| Pandas | `/pandas-dev/pandas` | DataFrame, Series, IO |
| JSON | `/python/cpython` | json module |

### File System
| Library | Context7 ID | Topics |
|---------|-------------|--------|
| Watchdog | `/gorakhargosh/watchdog` | observers, events |
| Pathlib | `/python/cpython` | Path, operations |

### Process Management
| Library | Context7 ID | Topics |
|---------|-------------|--------|
| PM2 | `/unitech/pm2` | ecosystem, commands |
| Supervisor | `/supervisor/supervisor` | config, programs |
| Subprocess | `/python/cpython` | Popen, run, pipes |

### AI & Claude
| Library | Context7 ID | Topics |
|---------|-------------|--------|
| Anthropic SDK | `/anthropics/anthropic-sdk-python` | messages, streaming |
| Claude Code | `/anthropics/claude-code` | agents, skills, hooks |
| MCP SDK | `/modelcontextprotocol/python-sdk` | servers, tools, resources |

### Social Media
| Library | Context7 ID | Topics |
|---------|-------------|--------|
| Tweepy | `/tweepy/tweepy` | Twitter API, streaming |
| Instagrapi | `/subzeroid/instagrapi` | Instagram automation |

### Accounting
| Library | Context7 ID | Topics |
|---------|-------------|--------|
| Xero SDK | `/xeroapi/xero-python` | invoices, contacts |

## Common Documentation Queries

### For Gmail Integration
```
Library: /googleapis/google-api-python-client
Topics: gmail api, messages, labels, threads
```

### For WhatsApp Automation
```
Library: /microsoft/playwright-python
Topics: browser context, persistent storage, selectors, waiting
```

### For MCP Server Development
```
Library: /modelcontextprotocol/python-sdk
Topics: tool definition, server setup, handlers
```

### For Process Management
```
Library: /unitech/pm2
Topics: ecosystem config, startup, logs, monitoring
```

## Caching Strategy

### Cache Structure
```
/Vault/Docs/
├── _index.md                    # Index of cached docs
├── python/
│   ├── asyncio.md
│   └── pathlib.md
├── playwright/
│   ├── browser.md
│   ├── selectors.md
│   └── page.md
├── gmail-api/
│   ├── authentication.md
│   └── messages.md
└── mcp/
    ├── server-setup.md
    └── tools.md
```

### Cache Metadata
```yaml
---
library_id: /microsoft/playwright-python
topic: selectors
fetched: 2026-01-07T10:30:00Z
tokens: 5000
expires: 2026-01-14T10:30:00Z
---
```

### Cache Policy
- Default TTL: 7 days
- Force refresh: Add `--force` flag
- Auto-refresh: When library version changes
