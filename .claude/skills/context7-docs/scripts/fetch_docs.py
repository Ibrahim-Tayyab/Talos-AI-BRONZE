#!/usr/bin/env python3
"""
Fetch and cache documentation from Context7 for Personal AI Employee technologies.
Usage: python fetch_docs.py --vault /path/to/vault [--library playwright] [--topic "browser automation"]
"""

import argparse
import json
import subprocess
from pathlib import Path
from datetime import datetime, timedelta
from typing import Optional


# Technology stack for Personal AI Employee
TECH_STACK = {
    # Core
    'python': {
        'library_id': '/python/cpython',
        'topics': ['asyncio', 'pathlib', 'subprocess', 'json', 'logging'],
        'description': 'Python standard library'
    },
    'anthropic': {
        'library_id': '/anthropics/anthropic-sdk-python',
        'topics': ['messages', 'streaming', 'tool_use', 'error_handling'],
        'description': 'Claude API SDK'
    },
    'claude-code': {
        'library_id': '/anthropics/claude-code',
        'topics': ['agents', 'skills', 'hooks', 'mcp', 'settings'],
        'description': 'Claude Code CLI'
    },

    # Automation
    'playwright': {
        'library_id': '/microsoft/playwright-python',
        'topics': ['browser', 'page', 'selectors', 'persistent_context', 'waiting'],
        'description': 'Browser automation'
    },
    'watchdog': {
        'library_id': '/gorakhargosh/watchdog',
        'topics': ['observer', 'events', 'handlers', 'patterns'],
        'description': 'Filesystem monitoring'
    },

    # Google APIs
    'gmail': {
        'library_id': '/googleapis/google-api-python-client',
        'topics': ['gmail_api', 'messages', 'labels', 'threads', 'attachments'],
        'description': 'Gmail API client'
    },
    'google-auth': {
        'library_id': '/googleapis/google-auth-library-python',
        'topics': ['oauth2', 'credentials', 'flow', 'refresh'],
        'description': 'Google OAuth'
    },

    # Data
    'pyyaml': {
        'library_id': '/yaml/pyyaml',
        'topics': ['safe_load', 'dump', 'frontmatter'],
        'description': 'YAML parsing'
    },
    'requests': {
        'library_id': '/psf/requests',
        'topics': ['sessions', 'authentication', 'json', 'error_handling'],
        'description': 'HTTP client'
    },

    # MCP
    'mcp-sdk': {
        'library_id': '/modelcontextprotocol/python-sdk',
        'topics': ['server', 'tools', 'resources', 'handlers'],
        'description': 'MCP server development'
    },
    'fastmcp': {
        'library_id': '/jlowin/fastmcp',
        'topics': ['quick_start', 'decorators', 'tools'],
        'description': 'Quick MCP servers'
    },

    # Process Management
    'pm2': {
        'library_id': '/unitech/pm2',
        'topics': ['ecosystem', 'startup', 'logs', 'monitoring', 'cluster'],
        'description': 'Process manager'
    },

    # Social Media
    'tweepy': {
        'library_id': '/tweepy/tweepy',
        'topics': ['client', 'tweets', 'streaming', 'authentication'],
        'description': 'Twitter API'
    },

    # Accounting
    'xero': {
        'library_id': '/xeroapi/xero-python',
        'topics': ['invoices', 'contacts', 'accounts', 'authentication'],
        'description': 'Xero accounting API'
    }
}


class Context7Client:
    """Client for interacting with Context7 MCP or API."""

    def __init__(self, vault_path: str):
        self.vault = Path(vault_path)
        self.docs_dir = self.vault / 'Docs'
        self.docs_dir.mkdir(exist_ok=True)
        self.index_file = self.docs_dir / '_index.json'
        self.cache_ttl = timedelta(days=7)

    def _load_index(self) -> dict:
        """Load documentation index."""
        if self.index_file.exists():
            try:
                return json.loads(self.index_file.read_text())
            except json.JSONDecodeError:
                return {}
        return {}

    def _save_index(self, index: dict):
        """Save documentation index."""
        self.index_file.write_text(json.dumps(index, indent=2))

    def is_cached(self, library_id: str, topic: str) -> bool:
        """Check if documentation is cached and fresh."""
        index = self._load_index()
        key = f"{library_id}:{topic}"

        if key not in index:
            return False

        entry = index[key]
        fetched = datetime.fromisoformat(entry['fetched'])

        return datetime.now() - fetched < self.cache_ttl

    def get_cached(self, library_id: str, topic: str) -> Optional[str]:
        """Get cached documentation."""
        index = self._load_index()
        key = f"{library_id}:{topic}"

        if key in index:
            doc_file = self.docs_dir / index[key]['file']
            if doc_file.exists():
                return doc_file.read_text()

        return None

    def cache_doc(self, library_id: str, topic: str, content: str, metadata: dict = None):
        """Cache fetched documentation."""
        # Create library directory
        lib_name = library_id.strip('/').replace('/', '_')
        lib_dir = self.docs_dir / lib_name
        lib_dir.mkdir(exist_ok=True)

        # Create safe filename
        safe_topic = ''.join(c if c.isalnum() or c in '-_' else '_' for c in topic)[:50]
        doc_file = lib_dir / f"{safe_topic}.md"

        # Build document
        now = datetime.now()
        doc_content = f"""---
library_id: {library_id}
topic: {topic}
fetched: {now.isoformat()}
expires: {(now + self.cache_ttl).isoformat()}
source: context7
"""
        if metadata:
            for key, value in metadata.items():
                doc_content += f"{key}: {value}\n"

        doc_content += f"""---

# {topic.title().replace('_', ' ')}

**Library**: `{library_id}`
**Fetched**: {now.strftime('%Y-%m-%d %H:%M')}

---

{content}
"""

        doc_file.write_text(doc_content)

        # Update index
        index = self._load_index()
        index[f"{library_id}:{topic}"] = {
            'file': str(doc_file.relative_to(self.docs_dir)),
            'fetched': now.isoformat(),
            'topic': topic
        }
        self._save_index(index)

        return doc_file

    def list_cached(self) -> list:
        """List all cached documentation."""
        index = self._load_index()
        cached = []

        for key, entry in index.items():
            library_id, topic = key.split(':', 1)
            fetched = datetime.fromisoformat(entry['fetched'])
            is_fresh = datetime.now() - fetched < self.cache_ttl

            cached.append({
                'library_id': library_id,
                'topic': topic,
                'file': entry['file'],
                'fetched': entry['fetched'],
                'fresh': is_fresh
            })

        return cached


def fetch_with_context7_mcp(library_id: str, topic: str, tokens: int = 10000) -> Optional[str]:
    """
    Fetch documentation using Context7 MCP server.

    Note: This requires Context7 MCP to be configured and accessible.
    In practice, Claude Code will use this via MCP tool calls.
    """
    # This is a placeholder - actual implementation would use MCP
    # When running in Claude Code, use the get-library-docs tool directly

    print(f"To fetch {library_id} docs on '{topic}', use Context7 MCP:")
    print(f"  Tool: get-library-docs")
    print(f"  Arguments:")
    print(f"    libraryId: {library_id}")
    print(f"    topic: {topic}")
    print(f"    tokens: {tokens}")

    return None


def generate_docs_index(vault_path: str):
    """Generate a markdown index of all cached documentation."""
    client = Context7Client(vault_path)
    cached = client.list_cached()

    if not cached:
        print("No cached documentation found.")
        return

    # Group by library
    by_library = {}
    for doc in cached:
        lib = doc['library_id']
        if lib not in by_library:
            by_library[lib] = []
        by_library[lib].append(doc)

    # Generate index
    content = f"""# Documentation Index

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M')}
**Total Documents**: {len(cached)}

---

"""

    for library_id in sorted(by_library.keys()):
        docs = by_library[library_id]
        lib_name = library_id.strip('/').split('/')[-1]

        content += f"## {lib_name}\n"
        content += f"Library: `{library_id}`\n\n"

        content += "| Topic | Status | Fetched |\n"
        content += "|-------|--------|--------|\n"

        for doc in docs:
            status = "🟢 Fresh" if doc['fresh'] else "🟡 Stale"
            fetched = datetime.fromisoformat(doc['fetched']).strftime('%Y-%m-%d')
            content += f"| [{doc['topic']}]({doc['file']}) | {status} | {fetched} |\n"

        content += "\n"

    index_file = client.docs_dir / 'INDEX.md'
    index_file.write_text(content)
    print(f"Generated index at: {index_file}")


def show_tech_stack():
    """Display the supported technology stack."""
    print("\n📚 Personal AI Employee - Technology Stack\n")
    print(f"{'Technology':<15} {'Library ID':<45} {'Description'}")
    print("-" * 90)

    for name, info in TECH_STACK.items():
        print(f"{name:<15} {info['library_id']:<45} {info['description']}")

    print("\n💡 To fetch docs, use Context7 MCP tools in Claude Code:")
    print("   1. resolve-library-id - Find library ID")
    print("   2. get-library-docs - Fetch documentation")


def main():
    parser = argparse.ArgumentParser(description='Context7 Documentation Manager')
    parser.add_argument('--vault', help='Path to Obsidian vault')
    parser.add_argument('--list', action='store_true', help='List cached documentation')
    parser.add_argument('--index', action='store_true', help='Generate documentation index')
    parser.add_argument('--stack', action='store_true', help='Show supported tech stack')
    parser.add_argument('--library', help='Library to fetch docs for')
    parser.add_argument('--topic', help='Specific topic to fetch')

    args = parser.parse_args()

    if args.stack:
        show_tech_stack()
        return

    if not args.vault:
        print("Error: --vault is required for documentation operations")
        return

    client = Context7Client(args.vault)

    if args.list:
        cached = client.list_cached()
        if not cached:
            print("No cached documentation.")
            return

        print(f"\n📄 Cached Documentation ({len(cached)} docs)\n")
        for doc in cached:
            status = "🟢" if doc['fresh'] else "🟡"
            print(f"{status} {doc['library_id']} - {doc['topic']}")
            print(f"   File: {doc['file']}")

    elif args.index:
        generate_docs_index(args.vault)

    elif args.library:
        # Look up library in tech stack
        if args.library in TECH_STACK:
            info = TECH_STACK[args.library]
            library_id = info['library_id']
            topics = [args.topic] if args.topic else info['topics']

            print(f"\n📖 Fetching {args.library} documentation...")
            print(f"   Library ID: {library_id}")
            print(f"   Topics: {', '.join(topics)}")

            for topic in topics:
                if client.is_cached(library_id, topic):
                    print(f"   ✓ {topic} (cached)")
                else:
                    print(f"   → {topic} (needs fetch via Context7 MCP)")
                    fetch_with_context7_mcp(library_id, topic)
        else:
            print(f"Unknown library: {args.library}")
            print("Use --stack to see supported technologies")

    else:
        parser.print_help()


if __name__ == '__main__':
    main()
