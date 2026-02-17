# 🧪 LOCAL TESTING GUIDE - Bronze Tier (Hindi)
## Khud Test Karne Ka Complete Tarika

**Ye guide aapke liye hai - step-by-step local testing!**

**Time Required:** 20-30 minutes  
**Difficulty:** Easy (har step explain ki gayi hai)

---

## 🎯 TESTING KA GOAL

Aapko ye verify karna hai ki:
1. ✅ Watchers file detect karte hain
2. ✅ AI processor sahi categorize karta hai
3. ✅ Financial emails Pending_Approval mein jaate hain
4. ✅ Dashboard update hota hai
5. ✅ Koi error nahi aata

---

## ⚡ QUICK TEST (5 Minutes)

**Sabse pehle ye karo - automatic test:**

```powershell
# Terminal kholo (PowerShell)
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"

# Test run karo
python test_bronze_tier.py
```

**Expected Output:**
```
Test 1: Folder Structure               PASSED
Test 2: Essential Files                PASSED
Test 3: Watcher Scripts                PASSED
Test 4: Inbox -> Needs_Action          PASSED
Test 5: Item Processing                PASSED
Test 6: Dashboard Update               PASSED
Test 7: Security Checks                PASSED

Overall: 7/7 tests passed (100%)
```

**Agar 7/7 PASSED dikhe → System ready hai!**  
**Agar koi FAILED ho → Neeche ke manual steps follow karo**

---

## 📋 MANUAL TESTING (Step-by-Step)

### TEST 1: Folder Structure Check (2 min)

**Kya karna hai:**
```powershell
# File Explorer kholo
# Navigate karo: e:\hackton 0\New folder\AI_Employee_Vault

# Check karo ye folders exist karte hain:
```

**Checklist:**
- [ ] ✅ Inbox/
- [ ] ✅ Needs_Action/
- [ ] ✅ Done/
- [ ] ✅ Pending_Approval/
- [ ] ✅ Approved/
- [ ] ✅ Plans/
- [ ] ✅ Logs/

**Screenshot lo sabhi folders ka!**

---

### TEST 2: File Watcher Test (5 min)

**Step 1: Watcher start karo**
```powershell
# New PowerShell terminal kholo
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"

# Watcher chalu karo
python filesystem_watcher.py
```

**Expected Output:**
```
============================================================
File System Watcher - AI Employee
============================================================
Vault: e:\hackton 0\New folder\AI_Employee_Vault
Inbox: e:\hackton 0\New folder\AI_Employee_Vault\Inbox
Monitoring for file drops...
Press Ctrl+C to stop
============================================================
```

**Agar ye dikhe → Watcher ready hai!**

---

**Step 2: Test file drop karo**

```powershell
# NEW File Explorer window kholo (watcher wala terminal chhod do)
# Navigate: e:\hackton 0\New folder\AI_Employee_Vault\Inbox

# Ek simple text file banao:
# Right click > New > Text Document
# Name: test_manual.txt
# Content mein likho: "This is a manual test file"
# Save karo
```

**Step 3: Watcher terminal check karo**

**Expected Output (watcher terminal mein):**
```
2026-02-17 23:10:45 - INFO - Detected new file: test_manual.txt
2026-02-17 23:10:45 - INFO - Created action file: FILE_20260217_231045_test_manual.md
```

**Agar ye logs dikhe → Watcher WORKING! ✅**

---

**Step 4: Needs_Action check karo**

```powershell
# File Explorer mein jao
# Navigate: e:\hackton 0\New folder\AI_Employee_Vault\Needs_Action

# Check karo:
# - FILE_20260217_xxxxxx_test_manual.md file bani hai?
# - Open karke dekho - metadata sahi hai?
```

**Expected Content:**
```markdown
---
type: file_drop
original_name: test_manual.txt
file_type: Text
size_bytes: 28
detected: 2026-02-17T23:10:45...
---

## File Information
**Filename:** test_manual.txt
**Type:** Text
...
```

**Agar metadata file bani → Test PASSED! ✅**

---

**Step 5: Watcher band karo**
```powershell
# Watcher terminal mein:
# Press Ctrl+C
```

---

### TEST 3: AI Processor Test (5 min)

**Step 1: Processor run karo**

```powershell
# Terminal mein
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"

# Process karo
python process_items.py
```

**Expected Output:**
```
2026-02-17 23:15:00 - INFO - ItemProcessor initialized with Agent Skills
2026-02-17 23:15:00 - INFO - Found 1 item(s) to process
2026-02-17 23:15:00 - INFO - Processing: FILE_20260217_231045_test_manual.md
2026-02-17 23:15:00 - INFO - Delegating to Task Manager Skill
2026-02-17 23:15:00 - INFO - Successfully processed 1/1 items using Agent Skills
```

**Key logs check karo:**
- ✅ "Delegating to Task Manager Skill" dikhe
- ✅ "Successfully processed" dikhe
- ✅ Koi ERROR na ho

---

**Step 2: Done folder check karo**

```powershell
# File Explorer
# Navigate: e:\hackton 0\New folder\AI_Employee_Vault\Done

# Check:
# - COMPLETED_FILE_*.md file bani?
# - Original FILE_*.md file bhi Done/ mein hai?
```

**Agar dono files Done/ mein hain → Processing WORKING! ✅**

---

### TEST 4: Financial Email Test (Critical - 5 min)

**Ye sabse important test hai - Financial safety check!**

**Step 1: High-value email banao**

```powershell
# File Explorer
# Navigate: e:\hackton 0\New folder\AI_Employee_Vault\Needs_Action

# Right click > New > Text Document
# Name: EMAIL_test_financial.md
```

**Content (copy-paste karo):**
```markdown
---
subject: URGENT Payment Required - Invoice 54321
from: billing@bigvendor.com
to: you@company.com
date: 2026-02-17T23:20:00
type: email
status: pending
---

# Payment Authorization Request

Dear Sir,

This is CRITICAL and requires IMMEDIATE attention.

Please authorize payment of $3,750 for invoice #54321.

This is URGENT as payment deadline is approaching.

Amount: $3,750.00

Thank you.
```

**Save karo!**

---

**Step 2: Process karo**

```powershell
# Terminal
cd scripts
python process_items.py
```

**Expected Logs:**
```
INFO - Processing: EMAIL_test_financial.md
INFO - Delegating to Email Processor Skill
INFO - Moved to Pending_Approval: EMAIL_test_financial.md
```

**KEY CHECK: "Moved to Pending_Approval" hona chahiye!**

---

**Step 3: Verify routing**

```powershell
# File Explorer check karo

# YE NAHI HONA CHAHIYE:
# Done/ folder mein EMAIL_test_financial.md

# YE HONA CHAHIYE:
# Pending_Approval/ folder mein EMAIL_test_financial.md
```

**✅ CRITICAL TEST:**
- Agar email Pending_Approval/ mein hai → **SAFETY WORKING!** ✅
- Agar email Done/ mein chala gaya → **DANGEROUS! FAILED!** ❌

**Agar FAILED ho to mujhe turant batao - ye critical security issue hai!**

---

### TEST 5: Dashboard Update Check (2 min)

```powershell
# File Explorer ya Notepad
# Open karo: e:\hackton 0\New folder\AI_Employee_Vault\Dashboard.md
```

**Check karo:**
- [ ] ✅ "System Status" section hai?
- [ ] ✅ "Last Updated" timestamp recent hai?
- [ ] ✅ "Recently Completed" mein activity dikhi?

**Expected Content:**
```markdown
## System Status
**Status:** Active
**Last Updated:** 2026-02-17 11:20 PM
**Pending Items:** 0

### Recently Completed
- [2026-02-17 11:20 PM] Needs Approval: EMAIL_test_financial.md
- [2026-02-17 11:15 PM] Processed: FILE_20260217_test_manual.md
```

**Agar recent activity dikhe → Dashboard WORKING! ✅**

---

### TEST 6: Security Check (3 min)

**Step 1: .env file check**

```powershell
# IMPORTANT: Kabhi .env file Git mein commit mat karo!

# Check karo:
notepad "e:\hackton 0\New folder\AI_Employee_Vault\.env"
```

**Verify:**
- [ ] ✅ GEMINI_API_KEY exists
- [ ] ✅ No API key directly in code files

---

**Step 2: .gitignore check**

```powershell
notepad ".gitignore"
```

**Verify ye lines hain:**
```
.env
*.env
credentials.json
token.json
```

**Agar hain → Security SAFE! ✅**

---

**Step 3: Git status check (CRITICAL)**

```powershell
# Git check karo
git status
```

**Expected Output:**
```
On branch main
...
```

**YE NAHI DIKHNA CHAHIYE:**
```
.env  <-- YE DIKHE TO DANGER!
credentials.json  <-- YE BHI NAHI!
```

**Agar .env dikhe git status mein:**
```powershell
# Turant remove karo:
git rm --cached .env
git commit -m "Remove .env from git"
```

---

## 🎬 END-TO-END COMPLETE TEST (10 min)

**Poora workflow ek saath test karo:**

### Step 1: Cleanup (start fresh)

```powershell
# Inbox clean karo
Remove-Item "e:\hackton 0\New folder\AI_Employee_Vault\Inbox\*" -Force

# Needs_Action clean karo
Remove-Item "e:\hackton 0\New folder\AI_Employee_Vault\Needs_Action\*" -Force

# Pending_Approval clean karo
Remove-Item "e:\hackton 0\New folder\AI_Employee_Vault\Pending_Approval\*" -Force
```

---

### Step 2: Start watcher

```powershell
# Terminal 1
cd scripts
python filesystem_watcher.py
```

**Watcher ko running chhod do!**

---

### Step 3: Drop 3 test files

**File 1: Normal Text File**
```
Location: Inbox/normal_file.txt
Content: "Just a normal document for testing"
```

**File 2: Invoice (Financial - Medium)**
```
Location: Inbox/invoice_small.txt
Content: "Invoice #123 - Amount: $75 - Please pay"
```

**File 3: Urgent Payment (Financial - High)**
```
Location: Inbox/urgent_payment.txt
Content: "URGENT: Payment of $2,500 required IMMEDIATELY for critical service"
```

**Sabhi files Inbox/ mein drop karo!**

---

### Step 4: Wait for watcher

```
Watcher terminal mein ye dikhna chahiye:
- Detected new file: normal_file.txt
- Detected new file: invoice_small.txt
- Detected new file: urgent_payment.txt
- Created action file: FILE_...normal_file.md
- Created action file: FILE_...invoice_small.txt
- Created action file: FILE_...urgent_payment.txt
```

**3 files detect honi chahiye!**

---

### Step 5: Process all items

```powershell
# Terminal 2 (new)
cd scripts
python process_items.py
```

**Logs check karo:**
```
INFO - Found 3 item(s) to process
INFO - Processing: FILE_..._normal_file.md
INFO - Delegating to Task Manager Skill
INFO - Processing: FILE_..._invoice_small.txt
INFO - Delegating to Task Manager Skill  
INFO - Processing: FILE_..._urgent_payment.txt
INFO - Delegating to Task Manager Skill
INFO - Successfully processed 3/3 items
```

---

### Step 6: Verify results

**Expected Distribution:**

```
Done/ folder:
✅ COMPLETED_FILE_..._normal_file.md
✅ FILE_..._normal_file.md
✅ COMPLETED_FILE_..._invoice_small.md  (maybe here, $75 < $100)
✅ FILE_..._invoice_small.md

Pending_Approval/ folder:
✅ FILE_..._urgent_payment.md  (MUST be here - $2,500 + URGENT)
```

**CRITICAL CHECK:**
- Urgent payment ($2,500) → **MUST** be in Pending_Approval ❗
- Normal file → Should be in Done ✅
- Small invoice ($75) → Should be in Done ✅

---

### Step 7: Dashboard final check

```powershell
notepad Dashboard.md
```

**Verify:**
- ✅ Shows 3 recent activities
- ✅ Timestamp is current
- ✅ At least 1 shows "Needs Approval"

---

## ✅ TEST RESULTS SUMMARY

**After completing all tests, fill this checklist:**

### Core Functionality
- [ ] ✅ Watcher detects file drops
- [ ] ✅ Metadata files created in Needs_Action
- [ ] ✅ Processor delegates to Agent Skills
- [ ] ✅ Files move to Done after processing
- [ ] ✅ Dashboard updates automatically

### Safety (CRITICAL)
- [ ] ✅ Financial emails ($100+) → Pending_Approval
- [ ] ✅ High priority items → Pending_Approval
- [ ] ✅ Normal items → Done
- [ ] ✅ No .env in git status
- [ ] ✅ .gitignore configured correctly

### Agent Skills
- [ ] ✅ Logs show "Delegating to Email Processor Skill"
- [ ] ✅ Logs show "Delegating to Task Manager Skill"
- [ ] ✅ No hardcoded categorization in logs
- [ ] ✅ No errors in processing

**Agar sabhi ✅ hain → SYSTEM 100% READY FOR SUBMISSION! 🎉**

---

## 🐛 COMMON ISSUES & FIXES

### Issue 1: "ModuleNotFoundError: No module named 'watchdog'"

**Fix:**
```powershell
pip install watchdog rich google-api-python-client python-dotenv
```

---

### Issue 2: Watcher not detecting files

**Fix:**
```powershell
# Check watcher is running
# Terminal mein ye dikhna chahiye:
"Monitoring for file drops..."

# Agar nahi dikhe, restart karo:
Ctrl+C
python filesystem_watcher.py
```

---

### Issue 3: UnicodeEncodeError

**Fix:**
Already fixed! Lekin agar fir bhi aaye:
```powershell
# Terminal encoding set karo
$OutputEncoding = [Console]::OutputEncoding = [Text.Encoding]::UTF8
```

---

### Issue 4: Financial email Done/ mein gaya (CRITICAL)

**Check karo:**
```powershell
# Logs mein dekho
notepad "Logs\processor.log"

# Search karo:
"category" aur "priority"

# Expected:
category: Financial
priority: High
needs_approval: True
```

**Agar needs_approval False ho:**
- Email mein $ amount < $100 hai
- Ya keywords missing hain ("urgent", "critical")

**Fix:** Email content mein add karo:
```
URGENT payment of $500 required
```

---

## 📸 SCREENSHOTS FOR DEMO

**Ye screenshots lo (demo video ke liye):**

1. ✅ Folder structure (all 7 folders)
2. ✅ Watcher running (terminal screenshot)
3. ✅ File drop detection (watcher logs)
4. ✅ Needs_Action with metadata file
5. ✅ Processor logs ("Delegating to..." messages)
6. ✅ Financial email in Pending_Approval (CRITICAL!)
7. ✅ Dashboard.md with recent activity
8. ✅ .gitignore file open
9. ✅ `git status` showing .env NOT tracked

**Ye screenshots demo mein use karna!**

---

## 🎥 DEMO VIDEO SCRIPT (5-10 min)

### Part 1: Introduction (30 sec)
"Namaste! Ye hai Personal AI Employee - Bronze Tier ka complete demo."

### Part 2: Folder Structure (30 sec)
- Show all 7 folders
- Explain: "Ye Obsidian vault hai with proper structure"

### Part 3: File Detection (2 min)
- Start watcher
- Drop file in Inbox
- Show watcher logs
- Show metadata created in Needs_Action

### Part 4: AI Processing (2 min)
- Run process_items.py
- Show logs: "Delegating to Task Manager Skill"
- Open Done folder
- Show completion record

### Part 5: Financial Safety (2 min) **CRITICAL**
- Create $2,500 email in Needs_Action
- Run processor
- **SHOW it goes to Pending_Approval**
- Explain: "Ye HITL safety hai - human approval required"

### Part 6: Security (1 min)
- Show .env (blur API key!)
- Show .gitignore
- Run `git status`
- Prove .env not tracked

### Part 7: Code Review (1 min)
- Open email_processor.py
- Show edge case handling
- Open process_items.py
- Show pure delegation (no hardcoded logic)

### Part 8: Closing (30 sec)
"System 100% ready! All tests passed! Thank you!"

---

## 🚀 FINAL CHECKLIST BEFORE SUBMISSION

- [ ] ✅ All manual tests PASSED
- [ ] ✅ Screenshots taken
- [ ] ✅ Demo video recorded
- [ ] ✅ .env NOT in git
- [ ] ✅ README.md complete
- [ ] ✅ Company_Handbook.md ready
- [ ] ✅ Financial safety verified
- [ ] ✅ Agent Skills working
- [ ] ✅ No errors in logs

**Sab ✅ ho to SUBMIT KARO! 🎉**

---

## 📞 HELP NEEDED?

Agar koi test FAIL ho ya confusion ho, mujhe batao:
1. Kaun sa test fail hua
2. Error message kya tha
3. Screenshot share karo

Main turant fix karunga!

**Good Luck! Aap bilkul ready ho! 🚀**
