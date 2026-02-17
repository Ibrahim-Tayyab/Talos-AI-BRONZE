"""
Interactive System Walkthrough - AI Employee
Guides you through the complete workflow step-by-step
Run this to understand how approval detection and execution works
"""

import os
import sys
import time
from pathlib import Path
from datetime import datetime

# Add colorama for Windows colored output (fallback to plain if not available)
try:
    from colorama import init, Fore, Style
    init(autoreset=True)
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False
    # Fallback no-op
    class Fore:
        GREEN = CYAN = YELLOW = RED = MAGENTA = ""
    class Style:
        BRIGHT = RESET_ALL = ""


def print_header(text):
    """Print section header"""
    print("\n" + "=" * 70)
    if HAS_COLOR:
        print(f"{Fore.CYAN}{Style.BRIGHT}{text}{Style.RESET_ALL}")
    else:
        print(text)
    print("=" * 70)


def print_success(text):
    """Print success message"""
    if HAS_COLOR:
        print(f"{Fore.GREEN}✓ {text}{Style.RESET_ALL}")
    else:
        print(f"[OK] {text}")


def print_info(text):
    """Print info message"""
    if HAS_COLOR:
        print(f"{Fore.CYAN}→ {text}{Style.RESET_ALL}")
    else:
        print(f">> {text}")


def print_warning(text):
    """Print warning message"""
    if HAS_COLOR:
        print(f"{Fore.YELLOW}! {text}{Style.RESET_ALL}")
    else:
        print(f"[!] {text}")


def print_error(text):
    """Print error message"""
    if HAS_COLOR:
        print(f"{Fore.RED}✗ {text}{Style.RESET_ALL}")
    else:
        print(f"[ERROR] {text}")


def wait_for_enter(message="Press Enter to continue..."):
    """Wait for user to press Enter"""
    if HAS_COLOR:
        input(f"\n{Fore.MAGENTA}{message}{Style.RESET_ALL}")
    else:
        input(f"\n{message}")


def main():
    """Run interactive walkthrough"""
    
    # Get vault path
    vault_path = Path(r'e:\hackton 0\New folder\AI_Employee_Vault')
    
    if not vault_path.exists():
        print_error(f"Vault not found at: {vault_path}")
        print_info("Please update the vault_path variable in this script")
        sys.exit(1)
    
    # Define key folders
    inbox = vault_path / 'Inbox'
    needs_action = vault_path / 'Needs_Action'
    pending_approval = vault_path / 'Pending_Approval'
    approved = vault_path / 'Approved'
    done = vault_path / 'Done'
    dashboard = vault_path / 'Dashboard.md'
    
    # ========================================
    # INTRO
    # ========================================
    print_header("🤖 AI EMPLOYEE - INTERACTIVE WALKTHROUGH")
    print("""
Welcome! This walkthrough will guide you through the COMPLETE workflow
of your Personal AI Employee system.

You'll learn EXACTLY:
1. How the system detects files
2. How AI processes them
3. How YOU approve high-value items
4. How to trigger final actions

Let's get started!
    """)
    wait_for_enter()
    
    # ========================================
    # SECTION 1: ARCHITECTURE
    # ========================================
    print_header("📐 SECTION 1: ARCHITECTURE OVERVIEW")
    print("""
The AI Employee has 3 main layers:

1. PERCEPTION LAYER (Watchdog)
   - Monitors /Inbox folder 24/7
   - Detects new file drops
   - Creates metadata .md files in /Needs_Action

2. REASONING LAYER (Agent Skills)
   - email_processor.py - Email triage & categorization
   - task_manager.py - File handling & workflow
   - Decides: Auto-approve vs. Needs human review

3. ACTION LAYER (Execution)
   - Routes items to /Done or /Pending_Approval
   - You review items in /Pending_Approval
   - You MANUALLY move to /Approved to approve
   - Final executor runs approved actions

Visual Flow:
    """)
    
    print("""
    /Inbox → [Watcher] → /Needs_Action → [AI Skills] → Decision:
                                                           |
                                              ┌────────────┴────────────┐
                                              ↓                         ↓
                                           /Done                 /Pending_Approval
                                        (Complete)                  (Human Review)
                                                                        ↓
                                                                 Human Approves
                                                                 (Move to /Approved)
                                                                        ↓
                                                                  /Approved
                                                                        ↓
                                                              [Executor Runs]
                                                                        ↓
                                                                     /Done
    """)
    wait_for_enter()
    
    # ========================================
    # SECTION 2: FILE DROP SIMULATION
    # ========================================
    print_header("📂 SECTION 2: FILE DROP SIMULATION")
    print_info("Let's simulate dropping a file into /Inbox")
    
    # Create test file
    test_file = inbox / 'WALKTHROUGH_test_document.txt'
    test_content = f"""Test Document for Walkthrough
Created: {datetime.now().isoformat()}

This is a test file to demonstrate the complete workflow.
"""
    
    print_info(f"Creating test file: {test_file.name}")
    test_file.write_text(test_content, encoding='utf-8')
    print_success(f"File created in {inbox}")
    
    wait_for_enter("Press Enter to see what the watcher would do...")
    
    # ========================================
    # SECTION 3: WATCHER DETECTION
    # ========================================
    print_header("👁️ SECTION 3: WATCHER DETECTION")
    print_info("The filesystem_watcher.py would detect this file and create metadata")
    print("")
    print("Simulating watcher action...")
    time.sleep(1)
    
    # Simulate metadata creation
    metadata_file = needs_action / 'FILE_WALKTHROUGH_test_document.md'
    metadata_content = f"""---
type: file_drop
original_name: WALKTHROUGH_test_document.txt
file_type: Text
extension: .txt
size_bytes: {len(test_content)}
size_human: {len(test_content)} B
detected: {datetime.now().isoformat()}
status: pending
---

## File Information

**Filename:** WALKTHROUGH_test_document.txt  
**Type:** Text  
**Size:** {len(test_content)} B  
**Location:** `{test_file}`

---

## Suggested Actions

- [ ] Review file contents
- [ ] Extract text/data if applicable
- [ ] Categorize and organize
- [ ] Process according to file type
- [ ] Move to Done when complete

## Processing Notes

*AI Employee detected this file drop. Determine appropriate action based on file type and content.*
"""
    
    metadata_file.write_text(metadata_content, encoding='utf-8')
    print_success(f"Metadata created: {metadata_file.name}")
    print_info(f"Location: {needs_action / metadata_file.name}")
    
    wait_for_enter("Press Enter to proceed to AI processing...")
    
    # ========================================
    # SECTION 4: AI PROCESSING
    # ========================================
    print_header("🧠 SECTION 4: AI PROCESSING (Agent Skills)")
    print_info("Now process_items.py would run and delegate to Agent Skills")
    print("")
    print("Simulating AI reasoning...")
    time.sleep(1)
    
    print_info("Task Manager Skill activated:")
    print("  - Analyzing file type: Text")
    print("  - Categorizing: Document")
    print("  - Checking special handling: No")
    print("  - Needs approval: No (low-value item)")
    print("")
    print_success("Decision: AUTO-APPROVE → Move to /Done")
    
    # Move to done
    done_file = done / metadata_file.name
    metadata_file.rename(done_file)
    
    # Create completion record
    completion_file = done / f'COMPLETED_{metadata_file.stem}.md'
    completion_content = f"""---
original_file: {metadata_file.name}
processed_at: {datetime.now().isoformat()}
processor: Agent Skills v1.0
skill_used: task_manager
---

# Processing Record

**Original Item:** {metadata_file.name}  
**Processed:** {datetime.now().isoformat()}  
**Type:** file_drop  
**Action Taken:** File catalogued and organized

## Details

- **Filename:** WALKTHROUGH_test_document.txt
- **File_Type:** Text
- **Size:** {len(test_content)} B
- **Category:** Document
- **Needs_Special_Handling:** False

---

*Automatically processed by AI Employee using Agent Skills*
"""
    completion_file.write_text(completion_content, encoding='utf-8')
    
    print_success(f"File moved to: {done / done_file.name}")
    print_success(f"Completion record created: {completion_file.name}")
    
    wait_for_enter("That was an auto-approved item. What about high-value items?")
    
    # ========================================
    # SECTION 5: HIGH-VALUE ITEM
    # ========================================
    print_header("💰 SECTION 5: HIGH-VALUE ITEM (Requires Approval)")
    print_info("Let's simulate a high-priority financial email")
    
    # Create email metadata
    email_file = needs_action / 'EMAIL_WALKTHROUGH_invoice_payment.md'
    email_content = f"""---
subject: Urgent Payment Required - Invoice #12345
from: vendor@company.com
to: you@company.com
date: {datetime.now().isoformat()}
type: email
status: pending
---

# Invoice Payment Request

Dear Customer,

This is an urgent payment request for invoice #12345 totaling $5,500.

Please approve this payment immediately as the due date is approaching.

Best regards,
Vendor Finance Team
"""
    
    email_file.write_text(email_content, encoding='utf-8')
    print_success(f"Created: {email_file.name}")
    print_info(f"Location: {needs_action / email_file.name}")
    
    wait_for_enter("Press Enter to see how the Email Processor Skill handles this...")
    
    # ========================================
    # SECTION 6: EMAIL SKILL PROCESSING
    # ========================================
    print_header("📧 SECTION 6: EMAIL PROCESSOR SKILL")
    print_info("Email Processor Skill analyzes the email...")
    print("")
    time.sleep(1)
    
    print_info("Analysis:")
    print("  - Keywords detected: 'invoice', 'payment', '$5,500'")
    print("  - Category: FINANCIAL")
    print("  - Priority: HIGH (contains 'urgent', amount >$500)")
    print("  - Amount: $5,500 (exceeds $500 threshold)")
    print("")
    print_warning("Decision: NEEDS APPROVAL → Move to /Pending_Approval")
    
    # Move to pending approval
    pending_file = pending_approval / email_file.name
    email_file.rename(pending_file)
    
    print_success(f"File moved to: {pending_approval / pending_file.name}")
    print_warning("⚠️ This item is now waiting for YOUR approval!")
    
    wait_for_enter()
    
    # ========================================
    # SECTION 7: HUMAN APPROVAL PROCESS
    # ========================================
    print_header("👤 SECTION 7: HOW TO APPROVE Items")
    print("""
CRITICAL: The system detects your approval by MONITORING FILE LOCATIONS.

Here's the EXACT process:

STEP 1: Review the Item
   - Open File Explorer
   - Navigate to: /Pending_Approval
   - Open the .md file (example: EMAIL_WALKTHROUGH_invoice_payment.md)
   - Read the AI's analysis
   - Decide: Approve or Reject

STEP 2a: If You APPROVE
   - Drag the file from /Pending_Approval
   - Drop it into /Approved folder
   - That's it! Just move the file.

STEP 2b: If You REJECT
   - Delete the file
   - OR move it to /Done with a rejection note

STEP 3: Trigger Final Action
   - Run: python scripts/approval_executor.py
   - This script will:
     * Scan /Approved folder
     * Execute each approved action
     * Move to /Done with completion record

IMPORTANT NOTES:
- Bronze Tier: You manually move files (this is what you'll do for demo)
- Platinum Tier: approval_watcher.py will auto-detect moves
- 

The file location IS your approval signal!
    """)
    
    print_info(f"\nCurrent pending item: {pending_file.name}")
    print_info(f"Location: {pending_approval / pending_file.name}")
    
    wait_for_enter("Let's simulate YOU approving this item...")
    
    # ========================================
    # SECTION 8: APPROVAL SIMULATION
    # ========================================
    print_header("✅ SECTION 8: APPROVAL SIMULATION")
    print_info("Simulating: Human moves file to /Approved")
    
    # Move to approved
    approved_file = approved / pending_file.name
    if pending_file.exists():
        pending_file.rename(approved_file)
        print_success(f"File moved to /Approved: {approved_file.name}")
    else:
        print_warning(f"File not found (already moved?): {pending_file.name}")
    
    wait_for_enter("Now let's see what the executor would do...")
    
    # ========================================
    # SECTION 9: FINAL EXECUTION
    # ========================================
    print_header("🚀 SECTION 9: FINAL EXECUTION")
    print_info("Running approval_executor.py (simulated)...")
    print("")
    time.sleep(1)
    
    print_info("Executor detected file in /Approved:")
    print(f"  - {approved_file.name}")
    print("")
    print_info("Executing final action:")
    print("  - Type: Email Payment")
    print("  - Action: Send payment confirmation email")
    print("  - API: Gmail API (would be called here)")
    print("  - Status: SUCCESS (simulated)")
    print("")
    
    # Create final completion record
    final_completion = done / f'COMPLETED_{approved_file.stem}.md'
    final_content = f"""---
original_file: {approved_file.name}
processed_at: {datetime.now().isoformat()}
approved_at: {datetime.now().isoformat()}
executor: approval_executor.py
action_type: email_send
status: completed
---

# Final Action Record

**Original Item:** {approved_file.name}  
**Approved By:** Human (manual move to /Approved)  
**Executed:** {datetime.now().isoformat()}  
**Action:** Payment confirmation email sent

## Execution Details

- **Type:** Financial Email
- **Recipient:** vendor@company.com
- **Subject:** Re: Urgent Payment Required - Invoice #12345
- **Amount:** $5,500
- **Status:** COMPLETED
- **Confirmation:** Email sent via Gmail API

## Compliance

- ✓ Human approval obtained
- ✓ Financial threshold respected
- ✓ Audit trail complete
- ✓ Dashboard updated

---

*Final action executed by AI Employee approval_executor.py*
"""
    final_completion.write_text(final_content, encoding='utf-8')
    
    # Move approved file to done
    if approved_file.exists():
        final_done = done / approved_file.name
        approved_file.rename(final_done)
    
    print_success("Final action executed!")
    print_success(f"Completion record: {final_completion.name}")
    print_success(f"Original file moved to /Done")
    
    wait_for_enter()
    
    # ========================================
    # SECTION 10: DASHBOARD
    # ========================================
    print_header("📊 SECTION 10: DASHBOARD UPDATE")
    print_info("Checking Dashboard.md...")
    
    if dashboard.exists():
        print_success(f"Dashboard found: {dashboard}")
        print_info("\nOpen Dashboard.md to see:")
        print("  - System status")
        print("  - Recent activity log")
        print("  - Pending items count")
        print("  - Error notifications (if any)")
    else:
        print_warning(f"Dashboard not found: {dashboard}")
    
    wait_for_enter()
    
    # ========================================
    # SECTION 11: SUMMARY
    # ========================================
    print_header("📝 SECTION 11: WORKFLOW SUMMARY")
    print("""
COMPLETE WORKFLOW (With Your Actions):

1. DROP FILE
   → You: Drag file into /Inbox
   → System: Watcher creates metadata in /Needs_Action

2. AI PROCESSING
   → System: Agent Skills analyze item
   → Decision: Auto-approve OR Needs approval

3a. AUTO-APPROVED PATH
    → System: Move to /Done immediately
    → Create completion record
    → Update Dashboard
    → WORKFLOW COMPLETE

3b. APPROVAL REQUIRED PATH
    → System: Move to /Pending_Approval
    → You: Review item in /Pending_Approval
    → Decision:

4. YOUR APPROVAL ACTION
   → Approve: Drag file to /Approved
   → Reject: Delete or move to /Done with note

5. FINAL EXECUTION
   → You: Run `python scripts/approval_executor.py`
   → System: Execute approved action
   → System: Move to /Done with final record
   → WORKFLOW COMPLETE

KEY COMMANDS:
-----------
Start Watchers:
   .\\start_watchers.bat

Process Items:
   cd scripts
   python process_items.py

Execute Approvals:
   cd scripts
   python approval_executor.py  (Platinum Tier)

Check Dashboard:
   notepad Dashboard.md
    """)
    
    wait_for_enter()
    
    # ========================================
    # SECTION 12: FILES CREATED
    # ========================================
    print_header("📁 SECTION 12: FILES CREATED DURING WALKTHROUGH")
    print_info("This walkthrough created the following files:")
    print("")
    
    created_files = [
        inbox / 'WALKTHROUGH_test_document.txt',
        done / 'FILE_WALKTHROUGH_test_document.md',
        done / 'COMPLETED_FILE_WALKTHROUGH_test_document.md',
        done / 'EMAIL_WALKTHROUGH_invoice_payment.md',
        done / 'COMPLETED_EMAIL_WALKTHROUGH_invoice_payment.md',
    ]
    
    for file in created_files:
        if file.exists():
            print_success(f"{file.relative_to(vault_path)}")
        else:
            print_warning(f"{file.relative_to(vault_path)} (not found)")
    
    print("")
    print_info("You can review these files to see the complete audit trail")
    
    wait_for_enter()
    
    # ========================================
    # FINAL
    # ========================================
    print_header("🎉 WALKTHROUGH COMPLETE!")
    print("""
You now understand EXACTLY how the AI Employee works!

RECAP OF YOUR ROLE:
------------------
1. Drop files in /Inbox (or receive important emails)
2. Review items in /Pending_Approval
3. Approve by moving to /Approved
4. Run approval_executor.py to execute

NEXT STEPS:
----------
1. Try it yourself with a real file!
2. Run the watchers: .\\start_watchers.bat
3. Drop a file and watch it flow through
4. Check Dashboard.md for updates
5. Read Company_Handbook.md for rules

PLATINUM TIER (Future):
---------------------
- approval_watcher.py will auto-detect your approvals
- No need to manually run executor
- Ralph Wiggum loop for multi-step tasks
- MCP integrations for external APIs

Good luck with your AI Employee! 🚀
    """)
    
    print_info("\nFor questions, check README.md or Company_Handbook.md")
    print_success("\nWalkthrough script completed successfully!")
    print("")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nWalkthrough interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print_error(f"Error during walkthrough: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
