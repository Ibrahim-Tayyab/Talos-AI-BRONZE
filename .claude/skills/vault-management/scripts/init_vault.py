#!/usr/bin/env python3
"""
Initialize the AI Employee Obsidian vault structure.
Usage: python init_vault.py /path/to/vault
"""

import argparse
from pathlib import Path
from datetime import datetime


def create_dashboard(path: Path):
    """Create the Dashboard.md file."""
    content = f"""# AI Employee Dashboard

**Last Updated**: {datetime.now().isoformat()}

## Quick Stats
- 📥 Inbox: 0 items
- ⏳ Pending Action: 0 items
- ✅ Pending Approval: 0 items
- 💰 MTD Revenue: $0

## Recent Activity
| Time | Action | Status |
|------|--------|--------|
| - | System initialized | ✅ Complete |

## Alerts
- None

## System Status
- Watchers: 🔴 Not started
- Last sync: {datetime.now().isoformat()}
"""
    path.write_text(content)
    print(f"Created: {path}")


def create_handbook(path: Path):
    """Create the Company_Handbook.md file."""
    content = """# Company Handbook

## Communication Rules

### Email Guidelines
- Respond to known contacts within 24 hours
- Always be professional and courteous
- Never auto-send to new contacts without approval

### WhatsApp Guidelines
- Keep messages concise
- Respond during business hours (9 AM - 6 PM)
- Urgent keywords trigger immediate notification

## Financial Rules

### Approval Thresholds
| Action | Auto-Approve | Require Approval |
|--------|--------------|------------------|
| Payment to known vendor | < $50 | >= $50 |
| Payment to new vendor | Never | Always |
| Subscription renewal | Existing only | New subscriptions |

### Budget Limits (Monthly)
- Software/SaaS: $500
- Marketing: $1000
- Office Supplies: $200

## Security Policies

### Data Handling
- Never share sensitive data via unencrypted channels
- Log all external communications
- Encrypt financial information at rest

### Credential Management
- Store credentials in environment variables
- Rotate API keys monthly
- Never commit secrets to version control

## Contact Classifications

### Known Contacts
- Add contacts here as you work with them

### VIP Contacts
- Contacts requiring priority handling

### Blocked Contacts
- Spam or unwanted contacts
"""
    path.write_text(content)
    print(f"Created: {path}")


def create_business_goals(path: Path):
    """Create the Business_Goals.md file."""
    content = f"""# Business Goals

**Last Updated**: {datetime.now().strftime('%Y-%m-%d')}
**Review Frequency**: Weekly

## Current Quarter Objectives

### Revenue Target
- Monthly goal: $10,000
- Current MTD: $0

### Key Metrics to Track
| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| Client response time | < 24 hours | > 48 hours |
| Invoice payment rate | > 90% | < 80% |
| Software costs | < $500/month | > $600/month |

### Active Projects
1. [Add your projects here]

### Subscription Audit Rules
Flag for review if:
- No login in 30 days
- Cost increased > 20%
- Duplicate functionality with another tool
"""
    path.write_text(content)
    print(f"Created: {path}")


def init_vault(vault_path: str):
    """Initialize the complete vault structure."""
    base = Path(vault_path)

    # Create folder structure
    folders = [
        'Inbox',
        'Needs_Action',
        'Plans',
        'Pending_Approval',
        'Approved',
        'Rejected',
        'Done',
        'Accounting',
        'Briefings',
        'Logs',
        'Contacts',
        'Templates'
    ]

    print(f"Initializing vault at: {base}")

    for folder in folders:
        folder_path = base / folder
        folder_path.mkdir(parents=True, exist_ok=True)
        print(f"Created folder: {folder}")

    # Create default files
    create_dashboard(base / 'Dashboard.md')
    create_handbook(base / 'Company_Handbook.md')
    create_business_goals(base / 'Business_Goals.md')

    # Create accounting files
    (base / 'Accounting' / 'Current_Month.md').write_text(
        f"# Transactions - {datetime.now().strftime('%B %Y')}\n\n| Date | Description | Amount | Category |\n|------|-------------|--------|----------|\n"
    )
    (base / 'Accounting' / 'Budget_Status.md').write_text(
        "# Budget Status\n\n| Category | Budget | Spent | Remaining |\n|----------|--------|-------|----------|\n"
    )
    (base / 'Accounting' / 'Subscriptions.md').write_text(
        "# Active Subscriptions\n\n| Service | Cost | Billing | Last Used |\n|---------|------|---------|----------|\n"
    )

    print("\n✅ Vault initialization complete!")
    print(f"   Location: {base.absolute()}")
    print("\nNext steps:")
    print("1. Open this folder in Obsidian")
    print("2. Configure your watchers to point to this vault")
    print("3. Update Company_Handbook.md with your rules")
    print("4. Set your goals in Business_Goals.md")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Initialize AI Employee vault')
    parser.add_argument('vault_path', help='Path to create/initialize the vault')
    args = parser.parse_args()

    init_vault(args.vault_path)
