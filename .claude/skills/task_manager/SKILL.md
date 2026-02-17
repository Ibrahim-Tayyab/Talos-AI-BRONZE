---
name: Task Manager
description: Manage task workflows and file organization in the vault
version: 1.0
---

# Task Manager Skill

This skill manages the overall workflow of items through the AI Employee system.

## Purpose

Orchestrate the movement of items through the workflow stages: Inbox → Needs_Action → Processing → Done.

## Workflow States

### 1. Inbox
- Raw, unprocessed items
- Awaiting initial triage
- No metadata yet

### 2. Needs_Action
- Items triaged and ready for processing
- Metadata created
- Awaiting AI/human action

### 3. Pending_Approval
- Sensitive actions requiring human approval
- Financial transactions >$100
- New contact communications
- Critical system changes

### 4. Approved
- Human-approved items ready for execution
- Processor monitors this folder
- Executes approved actions

### 5. Done
- Completed items with audit trail
- Completion records generated
- Searchable archive

## Task Types

### File Drops
- Documents, images, PDFs
- Automatic OCR for text extraction
- Categorization by file type
- Metadata tagging

### Emails
- Incoming messages from Gmail
- Categorized by topic
- Prioritized by urgency
- Response drafts generated

### System Tasks
- Scheduled maintenance
- Log cleanup
- Dashboard updates
- Backup verification

## Actions

### Move Tasks
```
move(task_id, from_folder, to_folder)
```
Moves task between workflow stages with audit logging.

### Update Dashboard
```
update_dashboard(activity_message)
```
Adds activity to Dashboard.md with timestamp.

### Create Approval Request
```
create_approval(task, reason, threshold)
```
Routes sensitive tasks to Pending_Approval folder.

### Archive Completed
```
archive(task, completion_record)
```
Moves completed task to Done with full audit trail.

## Dashboard Integration

Updates the following Dashboard sections:
- **Pending Actions**: Count of items in Needs_Action
- **Awaiting Approval**: Count in Pending_Approval
- **Completed Today**: Count processed in last 24 hours
- **Recent Activity**: Latest 10 actions

## Safety Rules

**Never Auto-Execute:**
- Payments over threshold (default: $100)
- Emails to new/unknown contacts
- File deletions
- System configuration changes
- Data exports

**Always Require Approval:**
- First-time actions with new entities
- Actions flagged by Company_Handbook rules
- Items marked high-risk by categorization

## Example Workflow

**File Drop Scenario:**
1. User drops `invoice_jan2026.pdf` in Inbox
2. File Watcher detects → Creates metadata in Needs_Action
3. Task Manager reads metadata
4. Extracts text: "Invoice $1,500"
5. Category: Financial, Priority: High
6. Amount >$100 → Routes to Pending_Approval
7. Human approves → Moves to Approved
8. Processor executes: Logs payment, updates accounting
9. Completion record → Moves to Done
10. Dashboard updated

## Integration with Other Skills

- **Email Processor**: For email-type tasks
- **File Processor**: For document handling
- **Calendar Manager**: For scheduling tasks
- **Financial Tracker**: For payment/invoice tasks

## Logging

All task movements logged in `/Logs/task_manager.log`:
- Timestamp of action
- Task ID and type
- Source and destination folders
- Action taken
- Processor/approver

---

*This skill is the backbone of the AI Employee, ensuring smooth workflow progression and proper human oversight.*
