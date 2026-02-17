#!/usr/bin/env python3
"""
Check for expired approval requests and move them to Expired folder.
Usage: python check_expired.py /path/to/vault
"""

import argparse
from pathlib import Path
from datetime import datetime
import yaml
import json


def parse_frontmatter(content: str) -> dict:
    """Extract YAML frontmatter from markdown content."""
    parts = content.split('---')
    if len(parts) >= 3:
        try:
            return yaml.safe_load(parts[1])
        except yaml.YAMLError:
            return {}
    return {}


def check_expired(vault_path: str, dry_run: bool = False):
    """
    Check for expired approval requests.

    Args:
        vault_path: Path to the Obsidian vault
        dry_run: If True, only report without moving files
    """
    vault = Path(vault_path)
    pending = vault / 'Pending_Approval'
    expired_folder = vault / 'Expired'
    logs = vault / 'Logs'

    if not pending.exists():
        print(f"Pending_Approval folder not found at {pending}")
        return

    # Create folders if needed
    if not dry_run:
        expired_folder.mkdir(exist_ok=True)
        logs.mkdir(exist_ok=True)

    now = datetime.now()
    expired_items = []
    expiring_soon = []

    for file in pending.glob('*.md'):
        content = file.read_text()
        frontmatter = parse_frontmatter(content)

        expires = frontmatter.get('expires')
        if not expires:
            continue

        try:
            # Handle different datetime formats
            if expires.endswith('Z'):
                expires_dt = datetime.fromisoformat(expires.replace('Z', '+00:00'))
                expires_dt = expires_dt.replace(tzinfo=None)
            else:
                expires_dt = datetime.fromisoformat(expires)
        except ValueError:
            print(f"Warning: Invalid date format in {file.name}: {expires}")
            continue

        time_left = expires_dt - now

        if time_left.total_seconds() < 0:
            # Expired
            expired_items.append({
                'file': file,
                'frontmatter': frontmatter,
                'expired_at': expires_dt
            })
        elif time_left.total_seconds() < 3600:  # Less than 1 hour
            expiring_soon.append({
                'file': file,
                'frontmatter': frontmatter,
                'expires_at': expires_dt,
                'minutes_left': int(time_left.total_seconds() / 60)
            })

    # Process expired items
    if expired_items:
        print(f"\n⏰ EXPIRED REQUESTS ({len(expired_items)}):")
        for item in expired_items:
            file = item['file']
            fm = item['frontmatter']
            print(f"  - {file.name}")
            print(f"    Action: {fm.get('action', 'unknown')}")
            print(f"    Priority: {fm.get('priority', 'unknown')}")
            print(f"    Expired: {item['expired_at']}")

            if not dry_run:
                # Add expiration note to file
                content = file.read_text()
                note = f"\n\n---\n## EXPIRED\nThis request expired on {item['expired_at'].isoformat()}\nNo action was taken.\n"
                file.write_text(content + note)

                # Move to expired folder
                dest = expired_folder / file.name
                file.rename(dest)
                print(f"    → Moved to /Expired/")

    # Report expiring soon
    if expiring_soon:
        print(f"\n⚠️  EXPIRING SOON ({len(expiring_soon)}):")
        for item in expiring_soon:
            file = item['file']
            fm = item['frontmatter']
            print(f"  - {file.name}")
            print(f"    Action: {fm.get('action', 'unknown')}")
            print(f"    Priority: {fm.get('priority', 'unknown')}")
            print(f"    Minutes left: {item['minutes_left']}")

    # Log results
    if not dry_run and (expired_items or expiring_soon):
        log_file = logs / f"{now.strftime('%Y-%m-%d')}.json"
        log_entry = {
            'timestamp': now.isoformat(),
            'type': 'expiration_check',
            'expired_count': len(expired_items),
            'expiring_soon_count': len(expiring_soon),
            'expired_files': [i['file'].name for i in expired_items],
            'expiring_soon_files': [i['file'].name for i in expiring_soon]
        }

        existing = []
        if log_file.exists():
            try:
                existing = json.loads(log_file.read_text())
            except json.JSONDecodeError:
                existing = []
        existing.append(log_entry)
        log_file.write_text(json.dumps(existing, indent=2))

    # Summary
    print(f"\n📊 Summary:")
    print(f"   Expired: {len(expired_items)}")
    print(f"   Expiring soon: {len(expiring_soon)}")
    print(f"   Still valid: {len(list(pending.glob('*.md'))) - len(expired_items)}")

    if dry_run:
        print("\n(Dry run - no files were moved)")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Check for expired approval requests')
    parser.add_argument('vault_path', help='Path to the Obsidian vault')
    parser.add_argument('--dry-run', action='store_true',
                        help='Report only, do not move files')

    args = parser.parse_args()
    check_expired(args.vault_path, args.dry_run)
