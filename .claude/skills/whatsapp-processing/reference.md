# WhatsApp Processing Reference

## Keyword Detection

### Urgent Keywords
```python
URGENT_KEYWORDS = ['urgent', 'asap', 'emergency', 'immediately', 'critical', 'now', 'help']
```

### Business Keywords
```python
BUSINESS_KEYWORDS = ['invoice', 'payment', 'quote', 'pricing', 'project', 'contract', 'proposal']
```

### Scheduling Keywords
```python
SCHEDULING_KEYWORDS = ['meeting', 'call', 'available', 'schedule', 'time', 'calendar']
```

## Message Schema

```yaml
---
type: whatsapp
from: string           # Contact name or number
phone: string          # Phone number if available
received: datetime     # ISO 8601 timestamp
priority: string       # critical, high, medium, low
keywords: list         # Detected keywords
conversation_id: string # Thread identifier
status: string         # pending, responded, archived
---
```

## Response Draft Schema

```yaml
---
type: whatsapp_draft
to: string             # Recipient
conversation_id: string # Thread reference
status: pending_approval
urgency: string        # high, medium, low
created: datetime
---

[Message content]
```

## Priority Matrix

| Keywords | Time of Day | Priority |
|----------|-------------|----------|
| Urgent + Business | Any | Critical |
| Urgent | Business hours | High |
| Urgent | After hours | High (but note delay) |
| Business | Business hours | High |
| Business | After hours | Medium |
| Scheduling | Any | Medium |
| General | Any | Low |

## Response Templates

### Greeting Response
```
Hi! Thanks for reaching out. How can I help you today?
```

### Business Hours Notice
```
Thanks for your message! I'm currently away but will respond within [X] hours during business hours (9 AM - 6 PM).
```

### Acknowledgment (Urgent)
```
Received your urgent message. Looking into this now and will get back to you shortly.
```

### Meeting Request
```
Thanks for reaching out! I'd be happy to schedule a call. Here are my available times:

[Available slots]

Let me know what works best for you.
```

### Quote Request Acknowledgment
```
Thank you for your interest! I'll prepare a quote and send it over within [timeframe].

In the meantime, could you share:
1. [Specific requirement 1]
2. [Specific requirement 2]
```

## Escalation Triggers

| Trigger | Action |
|---------|--------|
| Angry customer | Immediate human handoff |
| Legal mention | Escalate + log |
| Payment dispute | Finance + human review |
| Unknown request | Clarification first |
| Repeated contact | Priority boost |

## Safety Rules

- Never share sensitive business data
- Never confirm financial details via WhatsApp
- Never make commitments without approval
- Always verify identity for sensitive requests
- Log all conversations for audit

## Integration Points

- Works with email-handler for cross-channel
- Uses approval-workflow for sensitive messages
- Updates Dashboard.md with message stats
- Logs all interactions
