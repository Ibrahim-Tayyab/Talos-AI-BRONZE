---
name: Email Processor
description: Process emails from Needs_Action folder and create appropriate responses
version: 1.0
---

# Email Processor Skill

This skill processes emails detected by the Gmail Watcher and placed in the `/Needs_Action` folder.

## Purpose

Automatically triage and categorize incoming emails, extract key information, and suggest appropriate actions.

## How It Works

1. **Read Email Files**: Scans `/Needs_Action` for email markdown files
2. **Extract Information**: Parses sender, subject, content, and metadata
3. **Categorize**: Determines email category (Financial, Calendar, General, etc.)
4. **Prioritize**: Assigns priority based on keywords and context
5. **Suggest Actions**: Recommends next steps (Reply, Forward, Archive, etc.)
6. **Create Record**: Generates completion record in `/Done`

## Categories

- **Financial**: Invoices, payments, bills, receipts
- **Calendar**: Meetings, appointments, scheduling
- **Support**: Customer questions, help requests
- **General**: Everything else

## Priority Levels

- **High**: Contains "urgent", "asap", "important", financial matters >$500
- **Medium**: Standard business communication
- **Low**: Newsletters, updates, FYI emails

## Actions

### For High Priority Emails
1. Immediately flag in Dashboard
2. Create draft response
3. Notify for approval if action needed

### For Medium Priority
1. Categorize and log
2. Schedule for review within 24 hours

### For Low Priority
1. Archive with category tags
2. Weekly batch review

## Example Usage

When an email arrives in `/Needs_Action/EMAIL_20261217_Invoice_Payment.md`:

1. Skill reads the file
2. Detects "invoice" keyword → Category: Financial
3. Detects "urgent" → Priority: High
4. Extracts amount if present
5. Creates action plan: Review invoice, approve payment
6. Moves to `/Done` with completion record

## Integration Points

- **Company_Handbook.md**: Follows tone and approval rules
- **Dashboard.md**: Updates with email counts and priorities
- **Pending_Approval**: Routes high-value actions for human review

## Output Format

Processed emails create a completion record with:
- Original email metadata
- Assigned category and priority
- Suggested actions
- Timestamp of processing
- Links to related items (if any)

---

*This skill enables the AI Employee to handle email triage autonomously while respecting human-in-the-loop approval for sensitive matters.*
