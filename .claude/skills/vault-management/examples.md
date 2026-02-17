# Vault Management Examples

## Example 1: Creating a New Task File

```markdown
# Create file: /Needs_Action/EMAIL_client_inquiry_2026-01-07.md

---
type: email
created: 2026-01-07T10:30:00Z
status: pending
priority: high
from: client@example.com
subject: Project Quote Request
---

## Email Content
Hi, I'd like to request a quote for the upcoming project...

## Suggested Actions
- [ ] Review request details
- [ ] Prepare quote document
- [ ] Send response
```

## Example 2: Creating an Approval Request

```markdown
# Create file: /Pending_Approval/PAYMENT_vendor_invoice_2026-01-07.md

---
type: approval_request
action: payment
amount: 500.00
recipient: Vendor ABC
reason: Invoice #12345 - Monthly service
created: 2026-01-07T10:30:00Z
expires: 2026-01-08T10:30:00Z
status: pending
priority: medium
requestor: finance-auditor
risk_level: low
reversible: false
---

## Payment Details
- **Amount**: $500.00
- **To**: Vendor ABC (Bank: XXXX1234)
- **Reference**: Invoice #12345
- **Due Date**: 2026-01-10

## Verification
- [x] Invoice received and verified
- [x] Amount matches contract
- [x] Vendor in approved list

## Instructions
- To **Approve**: Move this file to `/Approved/`
- To **Reject**: Move this file to `/Rejected/`
```

## Example 3: Updating Dashboard.md

```markdown
# AI Employee Dashboard

**Last Updated**: 2026-01-07T14:30:00Z

## Quick Stats
- 📥 Inbox: 3 items
- ⏳ Pending Action: 5 items
- ✅ Pending Approval: 2 items
- 💰 MTD Revenue: $4,500

## Recent Activity
| Time | Action | Status |
|------|--------|--------|
| 14:25 | Email sent to Client A | ✅ Complete |
| 14:00 | Invoice generated #1234 | ✅ Complete |
| 13:30 | WhatsApp from John | ⏳ Pending |

## Alerts
- ⚠️ Payment approval pending > 12 hours
- ⚠️ 2 urgent emails unprocessed

## System Status
- Watchers: 🟢 Running
- Last sync: 2026-01-07T14:30:00Z
```

## Example 4: Moving File Through Workflow

```bash
# Initial state: File in Needs_Action
/Needs_Action/EMAIL_quote_request.md

# After creating plan
# Move to: /Plans/PLAN_quote_client_a.md

# After plan completion, need approval
# Move to: /Pending_Approval/EMAIL_quote_response.md

# After human approval (moves file)
# File appears in: /Approved/EMAIL_quote_response.md

# After execution complete
# Archive to: /Done/2026-01/EMAIL_quote_response.md
```

## Example 5: Initializing Vault Structure

```python
# Using scripts/init_vault.py

from pathlib import Path

def init_vault(vault_path: str):
    """Initialize the AI Employee vault structure."""
    base = Path(vault_path)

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

    for folder in folders:
        (base / folder).mkdir(parents=True, exist_ok=True)

    # Create default files
    create_dashboard(base / 'Dashboard.md')
    create_handbook(base / 'Company_Handbook.md')
    create_goals(base / 'Business_Goals.md')

    print(f"Vault initialized at {vault_path}")
```

## Example 6: Archiving Completed Items

```python
# Using scripts/cleanup.py

from datetime import datetime, timedelta
from pathlib import Path
import shutil

def archive_completed(vault_path: str, days_old: int = 7):
    """Move completed items to monthly archive."""
    done_folder = Path(vault_path) / 'Done'

    for item in done_folder.glob('*.md'):
        # Check file age
        mtime = datetime.fromtimestamp(item.stat().st_mtime)
        if datetime.now() - mtime > timedelta(days=days_old):
            # Create monthly archive folder
            archive_folder = done_folder / mtime.strftime('%Y-%m')
            archive_folder.mkdir(exist_ok=True)

            # Move file
            shutil.move(str(item), str(archive_folder / item.name))
            print(f"Archived: {item.name}")
```
