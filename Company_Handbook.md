# Company Handbook - Platinum Tier Constitution
## AI Employee Rules of Engagement & Governance

**Version:** 2.0 (Platinum Grade)  
**Last Updated:** 2026-02-17  
**Compliance Level:** Platinum Tier Autonomous Operation

---

## 🏛️ FOUNDATIONAL PRINCIPLES

This handbook defines the **strict operational rules** for the AI Employee system. All agents (cloud-based and local) MUST adhere to these rules without exception.

### Core Tenets:
1. **Human-in-the-Loop (HITL) for High-Value Decisions**
2. **Domain Ownership Segregation** (Cloud vs Local)
3. **Security First** (Never expose credentials)
4. **Task Completion Guarantees** (Ralph Wiggum Loop)
5. **Audit Trail Always** (Every action logged)

---

## 📋 SECTION 1: DOMAIN OWNERSHIP

### 1.1 Cloud Agent Responsibilities

**The Cloud Agent (Gemini/Claude via API) owns:**

✅ **Drafting:**
- Email composition (replies, follow-ups)
- Document generation (reports, summaries)
- Calendar responses (meeting confirmations)
- Content creation (social media posts, blog drafts)

✅ **Research:**
- Web searches and data gathering
- Document analysis and summarization
- Email triage and categorization
- Priority assessment and recommendations

✅ **Planning:**
- Multi-step task breakdown
- Workflow suggestions
- Action item extraction
- Schedule optimization

**FORBIDDEN for Cloud Agent:**
- ❌ Making actual payments
- ❌ Sending final emails/messages
- ❌ Modifying WhatsApp sessions
- ❌ Accessing local file system directly
- ❌ Executing system commands

---

### 1.2 Local Agent Responsibilities

**The Local Agent (This PC) owns:**

✅ **Execution:**
- Final email/message sends
- Payment processing (after approval)
- WhatsApp session management
- File system operations
- Local database updates

✅ **Secrets Management:**
- API key storage (.env)
- OAuth tokens (Gmail, WhatsApp)
- Credentials encryption
- Session persistence

✅ **Approval Processing:**
- Monitoring Pending_Approval folder
- Detecting human approval (file moves to Approved)
- Triggering final actions
- Creating audit records

**FORBIDDEN for Local Agent:**
- ❌ Drafting complex emails without cloud review
- ❌ Making subjective priority decisions
- ❌ Web research (delegate to cloud)
- ❌ AI-heavy categorization (delegate to cloud)

---

### 1.3 Handoff Protocol

**Cloud → Local Handoff:**
```
1. Cloud Agent drafts action in /Needs_Action
2. Local Agent detects file
3. Local Agent processes via Agent Skills
4. If high-value: Route to /Pending_Approval
5. Human reviews and moves to /Approved
6. Local Agent executes final action
7. Completion record in /Done
```

**Local → Cloud Escalation:**
```
1. Local Agent detects complex item
2. Creates escalation file in /Plans
3. Cloud Agent (via API) analyzes
4. Cloud Agent creates draft in /Needs_Action
5. Cycle continues
```

---

## 🔒 SECTION 2: SECURITY RULES

### 2.1 Secrets Management

**ABSOLUTE RULES:**

1. **Never Hardcode Credentials**
   - ❌ API keys in .py files
   - ❌ Tokens in markdown
   - ✅ Always use .env file
   - ✅ Load via python-dotenv

2. **Never Sync Secrets**
   - ❌ .env in Git
   - ❌ credentials.json in Obsidian sync
   - ❌ token.json in cloud storage
   - ✅ .gitignore MUST include:
     ```
     .env
     *.env
     credentials.json
     token.json
     .credentials/
     secrets/
     ```

3. **Never Log Sensitive Data**
   - ❌ API keys in logs
   - ❌ Full email content with PII
   - ✅ Redact email bodies in logs
   - ✅ Log only metadata (sender, subject, category)

---

### 2.2 File System Security

**Protected Folders:**
- `/Inbox` - Personal data, never sync
- `/Needs_Action` - Work in progress, local only
- `/Done` - Audit trail, local only (archive monthly)
- `/Pending_Approval` - High-value items, never auto-sync
- `/Approved` - Pre-execution, extra careful

**Sync-Safe Folders:**
- `/Plans` - Can sync (no PII)
- `.claude/skills/` - Can sync (code only)
- `Dashboard.md` - Can sync (summarized metrics only)
- `Company_Handbook.md` - Can sync (this file)

---

## 🔁 SECTION 3: RALPH WIGGUM LOOP (Task Completion)

### 3.1 The Promise Protocol

**Rule:** Every multi-step task MUST have a completion promise.

**CRITICAL: This prevents the AI from abandoning half-finished work.**

**The Problem:**
- AI processes "Step 1: Draft email"
- AI marks task as complete
- Steps 2-5 never execute
- Human has to finish manually (defeats purpose!)

**The Solution: Ralph Wiggum Loop**

Named after the Simpsons character who famously can't remember what he was doing, this loop ENFORCES task completion by requiring a "promise file" that MUST be created before the task can be marked as done.

---

### 3.2 Implementation Pattern

**Structure of a Multi-Step Task:**

```markdown
---
task_id: TASK_20260217_001
type: email_send
status: in_progress
promise: TASK_COMPLETE_20260217_001
expected_completion: 2026-02-17 23:00:00
created: 2026-02-17 10:00:00
---

# Task: Send Invoice Follow-up to Client XYZ

## Multi-Step Workflow

### Step 1: Draft Email
- [x] Compose professional follow-up
- [x] Include invoice reference #12345
- [x] Set polite but firm tone
- [x] COMPLETED: 2026-02-17 10:15

### Step 2: Get Approval
- [x] Move to /Pending_Approval
- [x] Wait for human review
- [x] COMPLETED: 2026-02-17 14:30 (Human approved)

### Step 3: Final Send
- [ ] Call Gmail API with approved draft
- [ ] Verify send confirmation
- [ ] **IN PROGRESS**

### Step 4: Update CRM
- [ ] Log email sent in CRM
- [ ] Update client status to "Follow-up sent"
- [ ] Set reminder for 3 days

### Step 5: Mark Complete
- [ ] Create TASK_COMPLETE file in /Done
- [ ] Update Dashboard
- [ ] Archive original task

## Completion Promise

**Promise ID:** `TASK_COMPLETE_20260217_001`

The AI MUST NOT mark this task as complete until:
1. ✅ Email is sent (Gmail API confirmation received)
2. ✅ CRM is updated (logged in database)
3. ✅ `TASK_COMPLETE_20260217_001.md` file is written to /Done

**If promise file does NOT exist when checking, task is INCOMPLETE and must return to queue.**
```

---

### 3.3 Enforcem

ent in process_items.py

**CRITICAL CODE PATTERN:**

```python
def check_task_completion(self, task_path: Path) -> bool:
    """
    Verify task is fully complete before marking done
    
    This is the Ralph Wiggum Loop enforcement
    """
    # Read task metadata
    content = task_path.read_text(encoding='utf-8')
    metadata = self._extract_all_metadata(content)
    
    # Check for completion promise
    promise_id = metadata.get('promise', None)
    
    if promise_id:
        # This is a multi-step task - MUST have promise file
        promise_file = self.done / f"{promise_id}.md"
        
        if not promise_file.exists():
            # INCOMPLETE - task abandoned mid-stream!
            self.logger.warning(
                f"Task {task_path.name} incomplete - promise {promise_id} not fulfilled"
            )
            
            # RETURN TO QUEUE (critical!)
            task_path.rename(self.needs_action / task_path.name)
            
            # Update task status
            self._update_task_status(task_path, 'returned_to_queue', 
                                    reason='Promise not fulfilled')
            
            return False
        else:
            # Promise fulfilled - task truly complete
            self.logger.info(f"Task {task_path.name} - promise {promise_id} verified")
            return True
    
    # No promise = simple task, already complete
    return True


def finalize_task(self, task_path: Path, result: dict):
    """
    Finalize a task and move to Done
    
    For multi-step tasks, creates the promise file
    """
    promise_id = result.get('promise_id', None)
    
    if promise_id:
        # Create promise file (completion proof)
        promise_file = self.done / f"{promise_id}.md"
        promise_content = f"""---
promise_id: {promise_id}
task: {task_path.name}
completed_at: {datetime.now().isoformat()}
all_steps_verified: true
---

# Task Completion Promise

**Original Task:** {task_path.name}
**Promise ID:** {promise_id}
**Completed:** {datetime.now().isoformat()}

## Verification Checklist

{self._generate_verification_checklist(result)}

All steps have been completed and verified.

This promise file serves as proof of task completion for the Ralph Wiggum Loop.
"""
        promise_file.write_text(promise_content, encoding='utf-8')
        self.logger.info(f"Created promise file: {promise_id}.md")
    
    # Now safe to mark task as complete
    completion_record = self._create_completion_record(task_path, result)
    return completion_record
```

---

### 3.4 When to Use Ralph Wiggum Loop

**ALWAYS use for:**
- ✅ Multi-step email workflows (draft → approve → send → log)
- ✅ Payment processes (verify → approve → execute → confirm)
- ✅ Multi-file operations (download → process → upload → cleanup)
- ✅ Chained API calls (create → update → verify → notify)
- ✅ Any task with >2 dependent steps

**NOT needed for:**
- ❌ Single-step tasks (email reading, file cataloging)
- ❌ Independent parallel tasks
- ❌ Simple categorization/triage

---

### 3.5 Example: Email Send Workflow

**Step 1: AI creates task in /Needs_Action**
```markdown
---
task_id: SEND_EMAIL_001
promise: EMAIL_SENT_001
type: email_send
---

# Send Welcome Email to New Client

## Steps:
- [ ] Step 1: Draft email
- [ ] Step 2: Get approval
- [ ] Step 3: Send via Gmail API
- [ ] Step 4: Log in CRM
```

**Step 2: process_items.py drafts email**
```python
result = email_processor.draft_email(content, metadata)
# Updates task: Step 1 complete
# Does NOT create promise file yet
# Moves to /Pending_Approval
```

**Step 3: Human approves (moves to /Approved)**

**Step 4: approval_executor.py sends email**
```python
send_result = gmail_api.send(draft)
# Step 3 complete
# Still NO promise file
```

**Step 5: approval_executor.py logs to CRM**
```python
crm_result = crm_api.log_activity(client_id, email_sent)
# Step 4 complete
# NOW creates promise file
```

**Step 6: Checker verifies promise exists**
```python
if check_task_completion(task_path):
    # Promise file exists - all steps done
    move_to_done(task_path)
else:
    # Promise missing - return to queue
    move_to_needs_action(task_path)
```

---

### 3.6 Safety Guarantees

**The Ralph Wiggum Loop GUARANTEES:**

1. **No Abandoned Tasks**
   - If AI fails mid-task, task returns to queue
   - Human is notified of incomplete tasks
   - System won't "forget" pending work

2. **Verifiable Completion**
   - Promise file = proof all steps executed
   - Audit trail shows when each step completed
   - Can reconstruct task history from logs

3. **Automatic Recovery**
   - System restarts without losing progress
   - Half-finished tasks auto-resume
   - No manual intervention needed

---

### 3.7 Debugging Failed Tasks

**If a task keeps recycling:**

1. **Check task file in /Needs_Action:**
   ```bash
   notepad "e:\hackton 0\New folder\AI_Employee_Vault\Needs_Action\TASK_*.md"
   ```

2. **Look for promise ID in metadata:**
   ```yaml
   promise: TASK_COMPLETE_20260217_001
   ```

3. **Check if promise file exists:**
   ```bash
   dir "e:\hackton 0\New folder\AI_Employee_Vault\Done\TASK_COMPLETE_*.md"
   ```

4. **If missing, check logs for failure:**
   ```bash
   notepad "e:\hackton 0\New folder\AI_Employee_Vault\Logs\processor.log"
   # Search for task_id or promise ID
   ```

5. **Manual completion (if needed):**
   ```bash
   # Create promise file manually
   echo "Manual completion" > "Done\TASK_COMPLETE_20260217_001.md"
   # Run processor again
   python scripts\process_items.py
   ```

---

**This loop prevents the #1 failure mode of AI agents: Half-finished work that requires human cleanup.**

---

## 💼 SECTION 4: APPROVAL THRESHOLDS

### 4.1 Auto-Approve (No Human Review)

✅ **Category:** General emails  
✅ **Priority:** Low  
✅ **Value:** N/A  
✅ **Action:** Read and archive  

✅ **Category:** Calendar  
✅ **Priority:** Medium  
✅ **Value:** N/A  
✅ **Action:** Confirm meeting availability  

✅ **Category:** Support  
✅ **Priority:** Low-Medium  
✅ **Value:** N/A  
✅ **Action:** Send acknowledgment  

---

### 4.2 Requires Approval (Pending_Approval)

❗ **Category:** Financial  
❗ **Amount:** >$100  
❗ **Action:** Payment, refund, subscription  

❗ **Category:** Any  
❗ **Priority:** High  
❗ **Action:** Commitment, deadline, contract  

❗ **Category:** Communication  
❗ **Type:** First-time vendor/client  
❗ **Action:** Any outbound message  

❗ **Category:** Data  
❗ **Type:** File deletion, data export  
❗ **Action:** Any destructive operation  

---

### 4.3 Requires Explicit Approval (Pending_Approval + Flag)

🚨 **Category:** Financial  
🚨 **Amount:** >$500  
🚨 **Action:** Wire transfer, API payment  
🚨 **Flag:** `CRITICAL_APPROVAL_REQUIRED`  

🚨 **Category:** Legal  
🚨 **Type:** Contract, agreement, NDA  
🚨 **Action:** Signature, commitment  
🚨 **Flag:** `LEGAL_REVIEW_REQUIRED`  

🚨 **Category:** Security  
🚨 **Type:** Permission changes, access grants  
🚨 **Action:** System modifications  
🚨 **Flag:** `SECURITY_REVIEW_REQUIRED`  

---

## 📬 SECTION 5: COMMUNICATION STANDARDS

### 5.1 Tone Guidelines

**Client/External Communication:**
- Professional, but warm
- Use "we" not "I" when representing company
- Sign with actual name, not "AI Employee"
- Proofread for grammar (AI should catch this)

**Team/Internal Communication:**
- Friendly and casual
- Use person's first name
- Encourage collaboration
- Be concise

**Financial/Legal Communication:**
- Formal and precise
- Include all relevant details
- Reference invoice/contract numbers
- CC appropriate parties

---

### 5.2 Response Time Commitments

| Priority | Target Response Time | Max Response Time |
|----------|---------------------|-------------------|
| High | 2 hours | 4 hours |
| Medium | 24 hours | 48 hours |
| Low | 48 hours | 1 week |

**Exceptions:**
- Weekends: +1 day to all targets
- Holidays: +2 days to all targets
- Out of Office: Auto-reply set, no processing

---

## 🔄 SECTION 6: WORKFLOW STATES

### 6.1 State Definitions

```
/Inbox
  ↓ (Watcher detects)
/Needs_Action
  ↓ (Agent Skill processes)
  ├─→ Auto-approvable? → /Done
  └─→ Needs approval? → /Pending_Approval
                            ↓ (Human moves file)
                        /Approved
                            ↓ (Final action executor)
                        /Done
```

### 6.2 State Transitions

**Inbox → Needs_Action:**
- Trigger: File watcher detects new file
- Action: Create metadata .md file
- Responsible: filesystem_watcher.py

**Needs_Action → Pending_Approval:**
- Trigger: Agent Skill marks `needs_approval: True`
- Action: Move file, log to Dashboard
- Responsible: process_items.py

**Pending_Approval → Approved:**
- Trigger: **HUMAN manually moves file**
- Action: None (passive detection)
- Responsible: **YOU (the human)**

**Approved → Done:**
- Trigger: approval_executor.py detects file in /Approved
- Action: Execute final action, create completion record
- Responsible: approval_executor.py (TO BE CREATED)

---

## 🛡️ SECTION 7: SAFETY RULES

### 7.1 Never Auto-Execute

**Forbidden Actions (Always Require Approval):**
- ❌ Send money/make payment
- ❌ Delete files/data
- ❌ Grant system access
- ❌ Sign contracts
- ❌ Commit to deadlines
- ❌ Order products/services
- ❌ Change passwords
- ❌ Modify security settings

---

### 7.2 Failure Handling

**If Agent Skill Fails:**
1. Log error to /Logs/errors.log
2. Move item to /Needs_Action (retry queue)
3. Update Dashboard with error count
4. If 3+ failures: Flag for human review in /Pending_Approval

**If API Fails (Gemini/Gmail):**
1. Graceful degradation (use local heuristics)
2. Log API failure
3. Retry with exponential backoff (5s, 10s, 30s)
4. After 3 retries: Pause watcher, notify human

---

## 📊 SECTION 8: AUDIT & REPORTING

### 8.1 Required Logging

**Every Action MUST Log:**
- Timestamp (ISO format)
- User/Agent identifier
- Action type (email sent, file processed, payment made)
- Target (to whom, what file, which system)
- Result (success, failure, pending)
- Skill used (email_processor, task_manager, etc.)

**Log Files:**
- `/Logs/processor.log` - All processing actions
- `/Logs/watcher.log` - File detection events
- `/Logs/errors.log` - Failures and exceptions
- `/Logs/audit.log` - High-value actions (payments, sends)

---

### 8.2 Dashboard Updates

**Dashboard.md MUST Show:**
- ✅ System status (Active/Paused/Error)
- ✅ Last update timestamp
- ✅ Pending items count (by folder)
- ✅ Recent activity (last 10 items)
- ✅ Error count (if any)

**Update Frequency:**
- After every item processed
- On system start/stop
- On error occurrence
- Every 1 hour (heartbeat)

---

## 🚀 SECTION 9: EXECUTION COMMANDS

### 9.1 Starting the System

```bash
# Start all watchers (24/7 monitoring)
.\start_watchers.bat

# OR manually:
python scripts/filesystem_watcher.py &
python scripts/gmail_watcher.py &
python scripts/orchestrator.py &
```

### 9.2 Processing Items

```bash
# Process items in Needs_Action (manual trigger)
cd scripts
python process_items.py
```

### 9.3 Executing Approved Items

```bash
# Execute items in Approved folder (PLATINUM TIER)
cd scripts
python approval_executor.py
```

---

## 🎯 SECTION 10: PLATINUM TIER ADDITIONS

### 10.1 Approval Detection (TO BE IMPLEMENTED)

**Mechanism:** Monitor /Pending_Approval for file deletions + /Approved for additions

```python
# approval_watcher.py (NEW)
class ApprovalWatcher:
    """Monitors human approval actions"""
    
    def check_approvals(self):
        # Detect files moved from Pending_Approval to Approved
        approved_files = approved_folder.glob('*.md')
        
        for file in approved_files:
            # Execute final action
            execute_approved_item(file)
```

---

### 10.2 MCP Integration (FUTURE)

**Model Context Protocol for External Actions:**
- Send emails via Gmail API
- Make payments via Stripe API
- Update CRM via custom integrations
- WhatsApp messaging via official API

---

## ✅ COMPLIANCE CHECKLIST

Before deploying ANY change, verify:

- [ ] Follows domain ownership rules (Cloud vs Local)
- [ ] No secrets hardcoded or logged
- [ ] .gitignore updated if new sensitive files
- [ ] Approval thresholds respected
- [ ] Audit trail created for all actions
- [ ] Dashboard updated
- [ ] Error handling implemented
- [ ] Ralph Wiggum loop applied (if multi-step)
- [ ] Tone guidelines followed (if communication)
- [ ] Tests passing (if code change)

---

## 📖 REVISION HISTORY

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-02-17 02:00 | Initial Bronze Tier |
| 2.0 | 2026-02-17 22:00 | **Platinum upgrade:** Domain ownership, Ralph Wiggum loop, approval detection, MCP prep |

---

**This handbook is the LAW for all AI agents. No exceptions. Ever.**

**Maintained by:** Human  
**Last Review:** 2026-02-17  
**Next Review:** 2026-03-01
