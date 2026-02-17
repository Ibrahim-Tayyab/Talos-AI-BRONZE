# WhatsApp Processing Examples

## Example 1: Incoming Business Message

**Input file:** `/Needs_Action/WHATSAPP_john_smith_2026-01-07.md`

```markdown
---
type: whatsapp
from: John Smith
phone: +1-555-0123
received: 2026-01-07T10:30:00Z
priority: high
keywords: [invoice, payment]
conversation_id: conv_abc123
status: pending
---

## Message Content
Hey, can you send me the invoice for January? I need to process the payment by end of week.

## Detected Keywords
- invoice
- payment

## Suggested Actions
- [ ] Generate invoice
- [ ] Send via email (preferred for documents)
- [ ] Confirm receipt via WhatsApp
```

## Example 2: Response Draft

**Output file:** `/Pending_Approval/WHATSAPP_REPLY_john_smith.md`

```markdown
---
type: whatsapp_draft
to: John Smith (+1-555-0123)
conversation_id: conv_abc123
status: pending_approval
urgency: high
created: 2026-01-07T10:45:00Z
requestor: whatsapp-handler
---

Hi John!

Thanks for the reminder. I'm preparing the January invoice now and will email it to you within the hour.

Just to confirm - should I send it to john.smith@company.com?

---

**Why Approval Required**: Business communication, financial topic

**Instructions**:
- **To Approve**: Move to `/Approved/`
- **To Edit**: Modify message above
- **To Reject**: Move to `/Rejected/`
```

## Example 3: Urgent Message Handling

**Input:** Urgent message from client

```markdown
---
type: whatsapp
from: Sarah Johnson
received: 2026-01-07T14:22:00Z
priority: critical
keywords: [urgent, help, payment]
status: pending
---

## Message Content
URGENT! The payment didn't go through and the deadline is today! Can you help??

## Analysis
- Multiple urgent indicators
- Payment issue (financial)
- Time-sensitive

## Recommended Response
1. Acknowledge immediately
2. Escalate to human
3. Investigate payment issue
```

**Response Draft:**

```markdown
---
type: whatsapp_draft
to: Sarah Johnson
status: pending_approval
urgency: critical
---

Hi Sarah,

I see your message about the payment issue - I'm looking into this right now.

Can you confirm:
1. Which invoice/payment are we discussing?
2. What error message did you receive?

I'll prioritize this and get back to you within the next 30 minutes.
```

## Example 4: After-Hours Message

```markdown
---
type: whatsapp
from: New Contact
received: 2026-01-07T22:15:00Z  # After business hours
priority: medium
keywords: [quote, project]
status: pending
---

## Message Content
Hi, I found your company online and I'm interested in getting a quote for a web development project. Can we discuss?

## Context
- New contact (first message)
- After business hours (10:15 PM)
- Business inquiry

## Suggested Response
Auto-acknowledge with business hours notice, queue for morning follow-up.
```

**Auto-Response (if enabled):**

```markdown
Hi! Thanks for reaching out about your project.

I'm currently away from my desk, but I'd love to discuss your requirements. I'll get back to you first thing tomorrow morning (9 AM EST).

In the meantime, feel free to share any details about your project - timeline, budget range, specific features you're looking for.

Looking forward to connecting!
```

## Example 5: Conversation Thread Management

```python
# whatsapp_conversation.py
from pathlib import Path
from datetime import datetime

class ConversationManager:
    def __init__(self, vault_path: str):
        self.vault = Path(vault_path)
        self.conversations_dir = self.vault / 'Conversations'
        self.conversations_dir.mkdir(exist_ok=True)

    def get_conversation_history(self, contact: str, limit: int = 10) -> list:
        """Get recent messages from a conversation."""
        messages = []
        done_dir = self.vault / 'Done'

        # Search for messages from this contact
        for file in done_dir.glob(f'WHATSAPP_{contact.replace(" ", "_")}*.md'):
            content = file.read_text()
            messages.append({
                'file': file.name,
                'content': content
            })

        return sorted(messages, key=lambda x: x['file'])[-limit:]

    def add_context_to_response(self, draft: str, contact: str) -> str:
        """Add conversation context to response draft."""
        history = self.get_conversation_history(contact)

        if history:
            context = "\n## Previous Interactions\n"
            for msg in history[-3:]:  # Last 3 messages
                context += f"- {msg['file']}\n"

            # Insert before Instructions section
            if '## Instructions' in draft:
                draft = draft.replace(
                    '## Instructions',
                    f'{context}\n## Instructions'
                )

        return draft
```

## Example 6: Message Classification

```python
# classify_whatsapp.py

URGENCY_KEYWORDS = {
    'critical': ['urgent', 'emergency', 'asap', 'immediately', 'critical'],
    'high': ['important', 'soon', 'today', 'deadline'],
    'medium': ['when possible', 'this week'],
    'low': ['no rush', 'whenever', 'fyi']
}

TOPIC_KEYWORDS = {
    'finance': ['invoice', 'payment', 'money', 'cost', 'price', 'quote'],
    'scheduling': ['meeting', 'call', 'available', 'schedule', 'time'],
    'support': ['help', 'issue', 'problem', 'broken', 'error'],
    'sales': ['interested', 'inquiry', 'quote', 'proposal', 'demo']
}

def classify_message(text: str) -> dict:
    """Classify a WhatsApp message."""
    text_lower = text.lower()

    # Determine urgency
    urgency = 'low'
    for level, keywords in URGENCY_KEYWORDS.items():
        if any(kw in text_lower for kw in keywords):
            urgency = level
            break

    # Determine topic
    topics = []
    for topic, keywords in TOPIC_KEYWORDS.items():
        if any(kw in text_lower for kw in keywords):
            topics.append(topic)

    # Determine if auto-response eligible
    auto_response = (
        urgency == 'low' and
        not topics and
        len(text) < 50  # Short message, likely greeting
    )

    return {
        'urgency': urgency,
        'topics': topics or ['general'],
        'auto_response_eligible': auto_response,
        'requires_approval': urgency in ['critical', 'high'] or 'finance' in topics
    }
```
