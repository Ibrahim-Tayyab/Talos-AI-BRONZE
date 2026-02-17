# Approval Workflow Reference

## Folder Structure

```
/Pending_Approval/
├── EMAIL_*.md         # Email send requests
├── PAYMENT_*.md       # Payment requests
├── SOCIAL_*.md        # Social media posts
├── MESSAGE_*.md       # WhatsApp/chat messages
└── ACTION_*.md        # Generic actions

/Approved/
└── [Files moved from Pending_Approval]

/Rejected/
└── [Files moved from Pending_Approval]

/Expired/
└── [Timed-out requests]

/Done/
└── [Completed actions]
```

## Request Types

### EMAIL Request
```yaml
---
type: approval_request
action: email_send
to: recipient@example.com
cc: [optional]
subject: Subject Line
in_reply_to: [message_id if reply]
attachments: [list of paths]
status: pending
expires: [24 hours from created]
---
```

### PAYMENT Request
```yaml
---
type: approval_request
action: payment
amount: 500.00
currency: USD
recipient: Vendor Name
account: [last 4 digits or identifier]
reference: Invoice #12345
category: [expense category]
is_recurring: false
status: pending
expires: [24 hours from created]
---
```

### SOCIAL Post Request
```yaml
---
type: approval_request
action: social_post
platform: [linkedin|twitter|facebook|instagram]
content: [post text]
hashtags: [list]
scheduled_time: [ISO timestamp or "immediate"]
media: [optional paths]
status: pending
expires: [48 hours from created]
---
```

### MESSAGE Request
```yaml
---
type: approval_request
action: message_send
platform: whatsapp
recipient: Contact Name
message: [message text]
is_business: true
status: pending
expires: [4 hours from created]
---
```

## Expiration Rules

| Action Type | Default Expiration | Extension Allowed |
|-------------|-------------------|-------------------|
| Payment | 24 hours | No |
| Email (urgent) | 4 hours | No |
| Email (normal) | 24 hours | Yes, +24h |
| Social post | 48 hours | Yes, +48h |
| WhatsApp | 4 hours | No |

## Priority Escalation

```
priority: critical  →  Notify immediately
priority: high      →  Notify within 1 hour
priority: medium    →  Include in daily digest
priority: low       →  No notification
```

## Notification Channels

- Dashboard.md alert badge
- Email notification (if configured)
- Push notification (if mobile app connected)
- Desktop notification (if enabled)

## Audit Logging

Every approval action is logged:

```json
{
  "timestamp": "2026-01-07T10:30:00Z",
  "request_id": "PAYMENT_vendor_2026-01-07",
  "action": "payment",
  "decision": "approved",
  "decided_by": "human",
  "decision_time": "2026-01-07T11:45:00Z",
  "execution_status": "success",
  "execution_time": "2026-01-07T11:46:00Z"
}
```

## Security Considerations

### Never Auto-Approve
- New recipients/payees
- Amounts over threshold
- Actions with irreversible consequences
- Operations involving credentials

### Always Log
- Decision timestamp
- Who approved (human vs system)
- Execution result
- Any modifications made

### Expiration Handling
- Expired requests move to /Expired/
- Generate report of expired high-priority items
- Never auto-approve after expiration

## Integration Points

### With Agents
- inbox-processor creates requests
- approval-processor executes approved items
- orchestrator monitors queue status

### With MCP Servers
- email-mcp executes email sends
- browser-mcp executes payments
- social-mcp executes posts

### With Dashboard
- Real-time approval queue count
- Alert for critical pending items
- Summary of recent decisions
