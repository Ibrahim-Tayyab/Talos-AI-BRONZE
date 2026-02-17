# Email Processing Reference

## Gmail API Integration

### Authentication Setup

1. Create Google Cloud Project
2. Enable Gmail API
3. Create OAuth 2.0 credentials
4. Download credentials.json
5. Store path in environment variable

```bash
export GMAIL_CREDENTIALS="/path/to/credentials.json"
export GMAIL_TOKEN="/path/to/token.json"
```

### API Scopes Required

```python
SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.modify'
]
```

## Email Parsing Functions

### parse_email_file(path) -> dict
Parses a markdown email file and returns structured data.

**Returns:**
```python
{
    'from': str,
    'to': str,
    'subject': str,
    'received': datetime,
    'message_id': str,
    'thread_id': str,
    'priority': str,
    'body': str,
    'attachments': list
}
```

### extract_headers(raw_message) -> dict
Extracts headers from Gmail API message object.

### decode_body(payload) -> str
Decodes email body from base64.

## Email Composition

### Draft Structure
```yaml
---
type: email_draft
action: send
to: recipient@example.com
cc: [optional]
bcc: [optional]
subject: Subject Line
in_reply_to: [original message_id for replies]
thread_id: [for threading]
status: pending_approval
---

[Email body in plain text or markdown]
```

### Attachment Handling
```yaml
attachments:
  - path: /path/to/file.pdf
    filename: custom_name.pdf
  - path: /path/to/image.png
```

## Response Categories

### Auto-Reply Eligible
- Known contact + routine inquiry
- Thread continuation
- Acknowledgment requests

### Approval Required
- New recipients
- Financial content
- Sensitive information
- Bulk/mass emails

### Escalation Required
- Complaints
- Legal mentions
- Security concerns

## Email Templates

### Template Variables
| Variable | Description |
|----------|-------------|
| `{name}` | Recipient name |
| `{subject}` | Original subject |
| `{date}` | Current date |
| `{signature}` | Configured signature |
| `{company}` | Company name |

### Standard Templates

**Acknowledgment:**
```
Thank you for your email. I have received your message regarding {subject}
and will respond within 24 hours.
```

**Out of Office:**
```
Thank you for your email. I am currently out of the office and will
return on {return_date}. For urgent matters, please contact {alternate}.
```

**Meeting Request:**
```
Thank you for reaching out. I would be happy to schedule a meeting.
Please let me know your availability for the following times:
{available_slots}
```

## Error Handling

### Common Errors
| Error | Cause | Resolution |
|-------|-------|------------|
| 401 Unauthorized | Token expired | Re-authenticate |
| 403 Forbidden | Insufficient scopes | Update OAuth consent |
| 429 Rate Limited | Too many requests | Implement backoff |
| 500 Server Error | Gmail API issue | Retry with backoff |

### Retry Configuration
```python
MAX_RETRIES = 3
BASE_DELAY = 1  # seconds
MAX_DELAY = 60  # seconds
```

## Logging Format

```json
{
    "timestamp": "2026-01-07T10:30:00Z",
    "action": "email_send",
    "to": "recipient@example.com",
    "subject": "Subject Line",
    "message_id": "abc123",
    "status": "success",
    "approval": "human_approved"
}
```
