# Email Processing Examples

## Example 1: Processing an Incoming Email

**Input file:** `/Needs_Action/EMAIL_abc123.md`

```markdown
---
type: email
from: john.smith@client.com
to: me@mycompany.com
subject: Request for January Invoice
received: 2026-01-07T09:15:00Z
message_id: msg_abc123
thread_id: thread_xyz
priority: high
status: pending
---

## Email Content
Hi,

Could you please send me the invoice for January? I need it for our accounting records.

Thanks,
John

## Suggested Actions
- [ ] Reply to sender
- [ ] Generate invoice
- [ ] Send invoice as attachment
```

**Processing Steps:**
1. Read and parse email file
2. Identify as invoice request from known client
3. Check if invoice exists or needs generation
4. Draft response with invoice attached
5. Create approval request (involves financial document)

## Example 2: Drafting a Response

**Output file:** `/Pending_Approval/EMAIL_REPLY_abc123.md`

```markdown
---
type: email_draft
action: reply
to: john.smith@client.com
subject: Re: Request for January Invoice
in_reply_to: msg_abc123
thread_id: thread_xyz
status: pending_approval
created: 2026-01-07T09:30:00Z
---

Dear John,

Thank you for your email. Please find attached the invoice for January 2026.

Invoice Details:
- Invoice #: INV-2026-001
- Amount: $1,500.00
- Due Date: January 31, 2026

Payment can be made via bank transfer or credit card. Please let me know if you have any questions.

Best regards,
[Your Name]

---
**Attachments:**
- /Accounting/Invoices/INV-2026-001.pdf

**To Approve:** Move to /Approved/
**To Edit:** Modify content above
**To Reject:** Move to /Rejected/
```

## Example 3: Gmail Watcher Implementation

```python
# gmail_watcher.py
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from datetime import datetime
from pathlib import Path
import base64

class GmailWatcher:
    def __init__(self, vault_path: str, credentials_path: str):
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.creds = Credentials.from_authorized_user_file(credentials_path)
        self.service = build('gmail', 'v1', credentials=self.creds)
        self.processed_ids = set()

    def check_for_new_emails(self):
        """Check for unread important emails."""
        results = self.service.users().messages().list(
            userId='me',
            q='is:unread is:important'
        ).execute()

        messages = results.get('messages', [])
        new_messages = [m for m in messages if m['id'] not in self.processed_ids]

        for msg in new_messages:
            self.process_email(msg['id'])

    def process_email(self, message_id: str):
        """Process a single email and create action file."""
        msg = self.service.users().messages().get(
            userId='me',
            id=message_id,
            format='full'
        ).execute()

        headers = {h['name']: h['value'] for h in msg['payload']['headers']}

        # Determine priority
        priority = 'high' if 'IMPORTANT' in msg.get('labelIds', []) else 'medium'

        content = f"""---
type: email
from: {headers.get('From', 'Unknown')}
to: {headers.get('To', 'Unknown')}
subject: {headers.get('Subject', 'No Subject')}
received: {datetime.now().isoformat()}
message_id: {message_id}
thread_id: {msg.get('threadId', '')}
priority: {priority}
status: pending
---

## Email Content
{self.get_body(msg)}

## Suggested Actions
- [ ] Reply to sender
- [ ] Forward to relevant party
- [ ] Archive after processing
"""

        filepath = self.needs_action / f'EMAIL_{message_id}.md'
        filepath.write_text(content)
        self.processed_ids.add(message_id)

        print(f"Processed: {headers.get('Subject', 'No Subject')}")

    def get_body(self, msg):
        """Extract email body from message."""
        if 'parts' in msg['payload']:
            for part in msg['payload']['parts']:
                if part['mimeType'] == 'text/plain':
                    return base64.urlsafe_b64decode(
                        part['body']['data']
                    ).decode('utf-8')
        elif 'body' in msg['payload'] and 'data' in msg['payload']['body']:
            return base64.urlsafe_b64decode(
                msg['payload']['body']['data']
            ).decode('utf-8')
        return msg.get('snippet', '')
```

## Example 4: Sending Approved Email

```python
# send_email.py
from googleapiclient.discovery import build
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import base64

def send_email(service, draft_data: dict):
    """Send an approved email draft."""

    message = MIMEMultipart()
    message['to'] = draft_data['to']
    message['subject'] = draft_data['subject']

    if draft_data.get('in_reply_to'):
        message['In-Reply-To'] = draft_data['in_reply_to']
        message['References'] = draft_data['in_reply_to']

    # Add body
    message.attach(MIMEText(draft_data['body'], 'plain'))

    # Add attachments
    for attachment in draft_data.get('attachments', []):
        with open(attachment['path'], 'rb') as f:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header(
                'Content-Disposition',
                f'attachment; filename={attachment.get("filename", attachment["path"].split("/")[-1])}'
            )
            message.attach(part)

    # Encode and send
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()

    result = service.users().messages().send(
        userId='me',
        body={'raw': raw, 'threadId': draft_data.get('thread_id')}
    ).execute()

    return result
```

## Example 5: Email Classification

```python
# classify_email.py

URGENT_KEYWORDS = ['urgent', 'asap', 'emergency', 'immediately', 'critical']
BUSINESS_KEYWORDS = ['invoice', 'payment', 'quote', 'proposal', 'contract']
SPAM_PATTERNS = ['unsubscribe', 'click here', 'limited time', 'act now']

def classify_email(email_data: dict) -> dict:
    """Classify email by type and priority."""
    subject = email_data['subject'].lower()
    body = email_data['body'].lower()
    content = f"{subject} {body}"

    classification = {
        'is_urgent': any(kw in content for kw in URGENT_KEYWORDS),
        'is_business': any(kw in content for kw in BUSINESS_KEYWORDS),
        'is_spam': any(pat in content for pat in SPAM_PATTERNS),
        'category': 'general',
        'priority': 'medium',
        'auto_approve': False
    }

    # Determine category
    if classification['is_spam']:
        classification['category'] = 'spam'
        classification['priority'] = 'low'
    elif classification['is_urgent']:
        classification['category'] = 'urgent'
        classification['priority'] = 'critical'
    elif classification['is_business']:
        classification['category'] = 'business'
        classification['priority'] = 'high'

    return classification
```
