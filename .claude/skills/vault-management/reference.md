# Vault Management Reference

## Folder Specifications

### Inbox/
- **Purpose**: Raw incoming items before triage
- **Retention**: 24 hours max
- **Auto-cleanup**: Move to Needs_Action or archive

### Needs_Action/
- **Purpose**: Triaged items requiring processing
- **Retention**: Until processed
- **Priority Levels**: critical, high, medium, low

### Plans/
- **Purpose**: Multi-step task plans
- **Status Values**: draft, pending_approval, in_progress, blocked, completed
- **Required Fields**: created, status, objective, steps

### Pending_Approval/
- **Purpose**: Human-in-the-loop approval queue
- **Expiration**: 24-48 hours (configurable)
- **Required Fields**: type, action, expires, status

### Approved/
- **Purpose**: Items cleared for execution
- **Processing**: Monitored by approval-processor
- **Retention**: Until execution complete

### Rejected/
- **Purpose**: Denied action requests
- **Retention**: 30 days for audit
- **Required**: rejection reason

### Done/
- **Purpose**: Completed items archive
- **Retention**: 90 days, then compress
- **Subfolders**: By month (YYYY-MM/)

## Frontmatter Schemas

### Standard Item
```yaml
---
type: string          # email, whatsapp, file, finance, task
created: datetime     # ISO 8601 format
status: string        # pending, in_progress, completed, archived
priority: string      # critical, high, medium, low
tags: list           # optional categorization
---
```

### Approval Request
```yaml
---
type: approval_request
action: string        # email_send, payment, social_post, etc.
created: datetime
expires: datetime
status: string        # pending, approved, rejected, expired
priority: string
requestor: string     # agent that created request
risk_level: string    # low, medium, high
reversible: boolean
---
```

### Financial Record
```yaml
---
type: transaction
date: date            # YYYY-MM-DD
amount: number        # positive=income, negative=expense
category: string      # predefined categories
vendor: string
is_recurring: boolean
requires_review: boolean
---
```

## Dashboard.md Structure

```markdown
# AI Employee Dashboard

**Last Updated**: [timestamp]

## Quick Stats
- 📥 Inbox: [count] items
- ⏳ Pending Action: [count] items
- ✅ Pending Approval: [count] items
- 💰 MTD Revenue: $[amount]

## Recent Activity
| Time | Action | Status |
|------|--------|--------|
| [time] | [action] | [status] |

## Alerts
- [Any critical items requiring attention]

## System Status
- Watchers: [running/stopped]
- Last sync: [timestamp]
```

## Company_Handbook.md Structure

```markdown
# Company Handbook

## Communication Rules
- Response tone guidelines
- Auto-reply thresholds
- Escalation triggers

## Financial Rules
- Approval thresholds
- Budget limits by category
- Subscription policies

## Security Policies
- Data handling rules
- Credential management
- Audit requirements

## Contact Classifications
- Known contacts list
- VIP contacts
- Blocked contacts
```

## API Functions

### create_vault_file(path, content, frontmatter)
Creates a new file with proper formatting.

### move_file(source, destination)
Moves file and updates any references.

### update_frontmatter(path, updates)
Updates specific frontmatter fields.

### archive_completed(days_old)
Moves completed items older than specified days to archive.

### get_folder_stats(folder)
Returns count and summary of items in folder.

### search_vault(query, folder=None)
Searches vault content with optional folder filter.
