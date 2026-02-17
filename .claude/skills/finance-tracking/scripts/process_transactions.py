#!/usr/bin/env python3
"""
Process bank transactions from CSV and categorize them.
Usage: python process_transactions.py /path/to/transactions.csv /path/to/vault
"""

import argparse
import csv
import json
from pathlib import Path
from datetime import datetime
from typing import Optional


# Category definitions with keywords and patterns
CATEGORIES = {
    'Software/SaaS': {
        'keywords': ['subscription', 'monthly', 'annual', 'pro', 'premium', 'enterprise'],
        'vendors': ['notion', 'slack', 'github', 'adobe', 'zoom', 'dropbox', 'atlassian',
                    'figma', 'canva', 'openai', 'anthropic', 'vercel', 'netlify'],
        'domains': ['.com', '.io', '.app', '.so'],
        'budget': 500
    },
    'Marketing': {
        'keywords': ['ads', 'advertising', 'campaign', 'boost', 'promotion', 'sponsor'],
        'vendors': ['facebook', 'google ads', 'linkedin', 'twitter', 'meta', 'tiktok'],
        'budget': 1000
    },
    'Office Supplies': {
        'keywords': ['office', 'supplies', 'paper', 'ink', 'equipment', 'furniture'],
        'vendors': ['amazon', 'staples', 'office depot', 'ikea', 'walmart'],
        'budget': 200
    },
    'Utilities': {
        'keywords': ['electric', 'gas', 'water', 'internet', 'phone', 'mobile', 'utility'],
        'vendors': ['at&t', 'verizon', 'comcast', 'spectrum', 'tmobile'],
        'budget': 300
    },
    'Travel': {
        'keywords': ['airline', 'flight', 'hotel', 'uber', 'lyft', 'airbnb', 'rental car'],
        'vendors': ['delta', 'united', 'american', 'southwest', 'marriott', 'hilton'],
        'budget': 500
    },
    'Professional Services': {
        'keywords': ['consulting', 'legal', 'accounting', 'advisory', 'lawyer', 'cpa'],
        'vendors': [],
        'budget': None  # Variable
    }
}

# Known subscription patterns for recurring detection
SUBSCRIPTION_PATTERNS = {
    'notion.so': 'Notion',
    'slack.com': 'Slack',
    'github.com': 'GitHub',
    'adobe.com': 'Adobe',
    'zoom.us': 'Zoom',
    'dropbox.com': 'Dropbox',
    'spotify.com': 'Spotify',
    'netflix.com': 'Netflix',
    'openai.com': 'OpenAI',
    'anthropic.com': 'Anthropic'
}


def extract_vendor(description: str) -> str:
    """Extract clean vendor name from transaction description."""
    # Common patterns to remove
    prefixes = ['PAYMENT TO ', 'PURCHASE ', 'DEBIT ', 'ACH ', 'POS ', 'RECURRING ']
    suffixes = [' RECURRING', ' PAYMENT', ' PURCHASE', ' DEBIT']

    cleaned = description.upper()

    for prefix in prefixes:
        if cleaned.startswith(prefix):
            cleaned = cleaned[len(prefix):]

    for suffix in suffixes:
        if cleaned.endswith(suffix):
            cleaned = cleaned[:-len(suffix)]

    # Take first meaningful word
    words = cleaned.split()
    if words:
        return words[0].title()

    return 'Unknown'


def is_subscription(description: str) -> tuple[bool, Optional[str]]:
    """Check if transaction is a known subscription."""
    desc_lower = description.lower()

    for pattern, name in SUBSCRIPTION_PATTERNS.items():
        if pattern in desc_lower:
            return True, name

    # Check for recurring keywords
    recurring_keywords = ['monthly', 'subscription', 'recurring', 'annual']
    if any(kw in desc_lower for kw in recurring_keywords):
        return True, None

    return False, None


def categorize_transaction(description: str, amount: float) -> dict:
    """Categorize a transaction based on description and amount."""
    desc_lower = description.lower()

    # Check each category
    for category, rules in CATEGORIES.items():
        # Check vendors first (highest confidence)
        for vendor in rules.get('vendors', []):
            if vendor in desc_lower:
                return {
                    'category': category,
                    'vendor': vendor.title(),
                    'confidence': 'high',
                    'requires_review': False
                }

        # Check keywords
        for keyword in rules.get('keywords', []):
            if keyword in desc_lower:
                return {
                    'category': category,
                    'vendor': extract_vendor(description),
                    'confidence': 'medium',
                    'requires_review': False
                }

    # Unknown category - flag for review
    return {
        'category': 'Uncategorized',
        'vendor': extract_vendor(description),
        'confidence': 'low',
        'requires_review': True
    }


def process_csv(csv_path: str, vault_path: str, dry_run: bool = False):
    """
    Process a bank CSV file and create transaction records.

    Args:
        csv_path: Path to the CSV file
        vault_path: Path to the Obsidian vault
        dry_run: If True, print output without creating files
    """
    vault = Path(vault_path)
    transactions_dir = vault / 'Accounting' / 'transactions'

    if not dry_run:
        transactions_dir.mkdir(parents=True, exist_ok=True)

    # Track stats
    stats = {
        'processed': 0,
        'income': 0,
        'expenses': 0,
        'by_category': {},
        'subscriptions': [],
        'needs_review': []
    }

    with open(csv_path, 'r') as f:
        # Try to detect CSV format
        sample = f.read(1024)
        f.seek(0)

        # Detect delimiter
        delimiter = ','
        if '\t' in sample:
            delimiter = '\t'
        elif ';' in sample:
            delimiter = ';'

        reader = csv.DictReader(f, delimiter=delimiter)

        # Normalize column names
        fieldnames = {fn.lower().strip(): fn for fn in reader.fieldnames}

        # Find date, description, amount columns
        date_col = fieldnames.get('date') or fieldnames.get('transaction date')
        desc_col = fieldnames.get('description') or fieldnames.get('memo') or fieldnames.get('payee')
        amount_col = fieldnames.get('amount') or fieldnames.get('value')

        if not all([date_col, desc_col, amount_col]):
            print("Error: Could not identify required columns (date, description, amount)")
            print(f"Available columns: {list(fieldnames.values())}")
            return

        for row in reader:
            try:
                date_str = row[date_col]
                description = row[desc_col]
                amount = float(row[amount_col].replace(',', '').replace('$', ''))
            except (ValueError, KeyError) as e:
                print(f"Warning: Skipping row - {e}")
                continue

            # Parse date
            for fmt in ['%Y-%m-%d', '%m/%d/%Y', '%d/%m/%Y', '%m-%d-%Y']:
                try:
                    date = datetime.strptime(date_str, fmt)
                    break
                except ValueError:
                    continue
            else:
                print(f"Warning: Could not parse date: {date_str}")
                continue

            # Categorize
            cat_result = categorize_transaction(description, amount)

            # Check if subscription
            is_sub, sub_name = is_subscription(description)

            # Create transaction record
            transaction = {
                'type': 'transaction',
                'date': date.strftime('%Y-%m-%d'),
                'amount': amount,
                'category': cat_result['category'],
                'vendor': sub_name or cat_result['vendor'],
                'description': description,
                'is_recurring': is_sub,
                'requires_review': cat_result['requires_review']
            }

            # Update stats
            stats['processed'] += 1
            if amount > 0:
                stats['income'] += amount
            else:
                stats['expenses'] += abs(amount)

            cat = cat_result['category']
            stats['by_category'][cat] = stats['by_category'].get(cat, 0) + abs(amount)

            if is_sub:
                stats['subscriptions'].append(transaction)

            if cat_result['requires_review']:
                stats['needs_review'].append(transaction)

            # Create file content
            content = f"""---
type: transaction
date: {transaction['date']}
amount: {transaction['amount']}
category: {transaction['category']}
vendor: {transaction['vendor']}
description: {transaction['description']}
is_recurring: {str(transaction['is_recurring']).lower()}
requires_review: {str(transaction['requires_review']).lower()}
---

{description}
"""

            # Write file
            filename = f"{transaction['date']}_{transaction['vendor'].lower().replace(' ', '_')}.md"
            filepath = transactions_dir / filename

            if dry_run:
                print(f"Would create: {filename}")
                print(f"  Category: {transaction['category']}")
                print(f"  Amount: ${abs(transaction['amount']):.2f}")
            else:
                filepath.write_text(content)
                print(f"Created: {filename}")

    # Print summary
    print("\n" + "=" * 50)
    print("PROCESSING SUMMARY")
    print("=" * 50)
    print(f"Total transactions: {stats['processed']}")
    print(f"Total income: ${stats['income']:.2f}")
    print(f"Total expenses: ${stats['expenses']:.2f}")
    print(f"Net: ${stats['income'] - stats['expenses']:.2f}")

    print("\nBy Category:")
    for cat, amount in sorted(stats['by_category'].items(), key=lambda x: -x[1]):
        print(f"  {cat}: ${amount:.2f}")

    if stats['subscriptions']:
        print(f"\nSubscriptions detected: {len(stats['subscriptions'])}")
        for sub in stats['subscriptions']:
            print(f"  - {sub['vendor']}: ${abs(sub['amount']):.2f}")

    if stats['needs_review']:
        print(f"\n⚠️  Needs review: {len(stats['needs_review'])}")
        for item in stats['needs_review'][:5]:
            print(f"  - {item['description'][:40]}: ${abs(item['amount']):.2f}")

    if dry_run:
        print("\n(Dry run - no files were created)")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process bank transactions')
    parser.add_argument('csv_path', help='Path to the bank CSV file')
    parser.add_argument('vault_path', help='Path to the Obsidian vault')
    parser.add_argument('--dry-run', action='store_true',
                        help='Show what would be done without creating files')

    args = parser.parse_args()
    process_csv(args.csv_path, args.vault_path, args.dry_run)
