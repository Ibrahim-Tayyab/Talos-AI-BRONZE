# Approval Workflow Examples

## Example 1: Creating a Payment Approval Request

**Scenario:** Finance auditor detects an invoice that needs payment.

**Create file:** `/Pending_Approval/PAYMENT_vendor_abc_2026-01-07.md`

```markdown
---
type: approval_request
action: payment
amount: 850.00
currency: USD
recipient: Vendor ABC Inc.
account: ****1234
reference: Invoice #INV-2026-0042
category: Software/SaaS
is_recurring: false
created: 2026-01-07T10:30:00Z
expires: 2026-01-08T10:30:00Z
status: pending
priority: medium
requestor: finance-auditor
risk_level: low
reversible: false
---

## Payment Summary
Pay $850.00 to Vendor ABC Inc. for Invoice #INV-2026-0042

## Invoice Details
- **Vendor**: Vendor ABC Inc.
- **Amount**: $850.00 USD
- **Invoice Date**: 2026-01-01
- **Due Date**: 2026-01-15
- **Description**: Annual software license renewal

## Verification Checklist
- [x] Invoice received and verified
- [x] Amount matches contract terms
- [x] Vendor in approved vendor list
- [x] Within budget allocation

## Risk Assessment
- **Reversible**: No (bank transfer)
- **Impact**: Low - routine expense
- **Sensitive Data**: No

## Instructions
- **To Approve**: Move this file to `/Approved/`
- **To Reject**: Move this file to `/Rejected/`
- **To Edit**: Modify details above, then approve
```

## Example 2: Email Approval Request

**Scenario:** Email handler wants to send response to new client.

**Create file:** `/Pending_Approval/EMAIL_new_client_response.md`

```markdown
---
type: approval_request
action: email_send
to: newclient@example.com
subject: Re: Project Inquiry
in_reply_to: msg_xyz789
created: 2026-01-07T14:00:00Z
expires: 2026-01-08T14:00:00Z
status: pending
priority: high
requestor: email-handler
risk_level: medium
reversible: false
---

## Email Summary
Reply to new client inquiry about project services.

## Draft Email

**To**: newclient@example.com
**Subject**: Re: Project Inquiry

---

Dear Sarah,

Thank you for reaching out regarding our project services.

I would be happy to discuss your requirements in more detail. Based on your
initial description, I believe we can help with:

1. Initial consultation and requirements gathering
2. Project scoping and timeline estimation
3. Proposal development

Would you be available for a 30-minute call this week? I have availability on:
- Wednesday, Jan 8th: 2:00 PM - 4:00 PM
- Thursday, Jan 9th: 10:00 AM - 12:00 PM

Please let me know what works best for you.

Best regards,
[Your Name]

---

## Why Approval Required
- **New Contact**: First communication with this recipient
- **Business Impact**: Potential new client relationship

## Instructions
- **To Approve**: Move to `/Approved/`
- **To Edit**: Modify email content, then approve
- **To Reject**: Move to `/Rejected/`
```

## Example 3: Processing Approved Items

```python
# approval_processor.py
from pathlib import Path
from datetime import datetime
import yaml
import json

class ApprovalProcessor:
    def __init__(self, vault_path: str):
        self.vault = Path(vault_path)
        self.approved = self.vault / 'Approved'
        self.done = self.vault / 'Done'
        self.logs = self.vault / 'Logs'

    def process_approved(self):
        """Process all files in the Approved folder."""
        for file in self.approved.glob('*.md'):
            try:
                result = self.execute_action(file)
                self.log_result(file, result)
                self.archive(file, result)
            except Exception as e:
                self.log_error(file, e)

    def execute_action(self, file: Path) -> dict:
        """Execute the approved action."""
        content = file.read_text()

        # Parse frontmatter
        parts = content.split('---')
        if len(parts) >= 3:
            frontmatter = yaml.safe_load(parts[1])
        else:
            raise ValueError("Invalid file format")

        action = frontmatter.get('action')

        if action == 'email_send':
            return self.execute_email(frontmatter, content)
        elif action == 'payment':
            return self.execute_payment(frontmatter)
        elif action == 'social_post':
            return self.execute_social_post(frontmatter, content)
        elif action == 'message_send':
            return self.execute_message(frontmatter, content)
        else:
            raise ValueError(f"Unknown action: {action}")

    def execute_email(self, frontmatter: dict, content: str) -> dict:
        """Execute email send via MCP server."""
        # Extract email body from content
        # Call email MCP server
        # This is a placeholder - actual implementation uses MCP
        return {
            'status': 'success',
            'message_id': 'sent_abc123',
            'timestamp': datetime.now().isoformat()
        }

    def log_result(self, file: Path, result: dict):
        """Log the execution result."""
        log_file = self.logs / f"{datetime.now().strftime('%Y-%m-%d')}.json"

        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'file': file.name,
            'result': result
        }

        # Append to log
        existing = []
        if log_file.exists():
            existing = json.loads(log_file.read_text())
        existing.append(log_entry)
        log_file.write_text(json.dumps(existing, indent=2))

    def archive(self, file: Path, result: dict):
        """Move completed file to Done folder."""
        # Add completion metadata
        content = file.read_text()
        completion_note = f"\n\n---\n## Execution Result\n- Status: {result['status']}\n- Timestamp: {result['timestamp']}\n"
        file.write_text(content + completion_note)

        # Move to Done
        dest = self.done / file.name
        file.rename(dest)
```

## Example 4: Checking for Expired Requests

```python
# check_expired.py
from pathlib import Path
from datetime import datetime
import yaml

def check_expired(vault_path: str):
    """Move expired requests to Expired folder."""
    pending = Path(vault_path) / 'Pending_Approval'
    expired = Path(vault_path) / 'Expired'
    expired.mkdir(exist_ok=True)

    now = datetime.now()

    for file in pending.glob('*.md'):
        content = file.read_text()
        parts = content.split('---')

        if len(parts) >= 3:
            frontmatter = yaml.safe_load(parts[1])
            expires = frontmatter.get('expires')

            if expires:
                expires_dt = datetime.fromisoformat(expires.replace('Z', '+00:00'))
                if now > expires_dt.replace(tzinfo=None):
                    # Move to expired
                    dest = expired / file.name
                    file.rename(dest)
                    print(f"Expired: {file.name}")
```

## Example 5: Dashboard Integration

```markdown
# Dashboard.md - Approval Queue Section

## Pending Approvals

| Priority | Type | Description | Created | Expires |
|----------|------|-------------|---------|---------|
| 🔴 Critical | Payment | Vendor ABC $850 | 10:30 | 12 hours |
| 🟡 High | Email | New client response | 14:00 | 24 hours |
| 🟢 Medium | Social | LinkedIn post | 09:00 | 48 hours |

**Action Required**: 3 items pending approval

[View All Pending →](/Pending_Approval/)
```
