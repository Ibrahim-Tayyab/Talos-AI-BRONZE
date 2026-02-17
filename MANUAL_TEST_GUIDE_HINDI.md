# 🧪 BRONZE TIER - MANUAL TEST GUIDE (Hindi)

**Main Folder:** `e:\hackton 0\New folder\AI_Employee_Vault`  
**Test Time:** 15-20 minutes  
**Goal:** Har requirement ko manually verify karo

---

## ✅ REQUIREMENT 1: Folder Structure Check (2 min)

**Kya karna hai:**
File Explorer mein jao: `e:\hackton 0\New folder\AI_Employee_Vault`

**Ye 7 folders dikhne chahiye:**
- [ ] ✓ `Inbox`
- [ ] ✓ `Needs_Action`
- [ ] ✓ `Done`
- [ ] ✓ `Plans`
- [ ] ✓ `Logs`
- [ ] ✓ `Pending_Approval`
- [ ] ✓ `Approved`

**Result:** Agar sab dikhe to ✅ PASS

---

## ✅ REQUIREMENT 2: Essential Files Check (1 min)

**Ye files honi chahiye root mein:**
- [ ] ✓ `Dashboard.md`
- [ ] ✓ `Company_Handbook.md`
- [ ] ✓ `README.md`
- [ ] ✓ `.gitignore`
- [ ] ✓ `.env`

**Test:**
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault"
dir Dashboard.md
dir Company_Handbook.md
dir README.md
dir .gitignore
dir .env
```

**Result:** Sab files mile to ✅ PASS

---

## ✅ REQUIREMENT 3: Python Environment Check (1 min)

**Test:**
```powershell
python --version
```

**Expected:** `Python 3.13.x` ya higher

**Result:** Version 3.13+ hai to ✅ PASS

---

## ✅ REQUIREMENT 4: Dependencies Check (2 min)

**Test:**
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"
pip list | findstr watchdog
pip list | findstr rich
pip list | findstr google-api-python-client
```

**Expected:** Sab libraries dikhe

**Result:** Sab installed hai to ✅ PASS

---

## ✅ REQUIREMENT 5: Watcher Scripts Check (1 min)

**scripts/ folder mein ye files honi chahiye:**
- [ ] ✓ `base_watcher.py`
- [ ] ✓ `gmail_watcher.py`
- [ ] ✓ `filesystem_watcher.py`
- [ ] ✓ `orchestrator.py`
- [ ] ✓ `process_items.py`
- [ ] ✓ `pyproject.toml`

**Test:**
```powershell
cd scripts
dir *.py
```

**Result:** 5 Python files dikhe to ✅ PASS

---

## ✅ REQUIREMENT 6: File Watcher Test (5 min) ⭐ IMPORTANT

**Step-by-step:**

### Step 1: Watcher Start Karo
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"
python filesystem_watcher.py
```

**Dikhega:** `FileWatcher monitoring: ...\Inbox`

### Step 2: File Drop Karo
- New File Explorer window kholo
- Jao: `e:\hackton 0\New folder\AI_Employee_Vault\Inbox`
- Koi bhi file drop karo (text file, image, kuch bhi)
- Example: `test.txt` naam se ek file banao

### Step 3: Verify
- Terminal mein dekho: `Detected new file: test.txt` dikha?
- Jao: `e:\hackton 0\New folder\AI_Employee_Vault\Needs_Action`
- Ek `.md` file bani hai? (Example: `FILE_test.md`)

**Result:**
- [ ] Terminal mein "Detected new file" dikha
- [ ] Needs_Action mein .md file bani

Dono ✓ hai to ✅ PASS

### Step 4: Watcher Stop
- Terminal mein `Ctrl+C` press karo

---

## ✅ REQUIREMENT 7: AI Processor Test (3 min) ⭐ IMPORTANT

**Test karo ki processing kaam karti hai:**

### Step 1: Processor Run
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"
python process_items.py
```

**Dikhega:**
```
Processing items from /Needs_Action...
Found 1 item(s) to process
Processing: FILE_test.md
Completed: FILE_test.md
Processed 1 item(s)
```

### Step 2: Verify
- Jao: `e:\hackton 0\New folder\AI_Employee_Vault\Done`
- `FILE_test.md` file wahan move ho gaya?
- `COMPLETED_FILE_test.md` naam se completion record bana?

**Result:**
- [ ] Processor ne item process kiya
- [ ] File Done/ mein move ho gayi
- [ ] Completion record bana

Teeno ✓ hai to ✅ PASS

---

## ✅ REQUIREMENT 8: Dashboard Check (2 min)

**Test:**
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault"
notepad Dashboard.md
```

**Dashboard mein ye sections hone chahiye:**
- [ ] ✓ "System Status" section
- [ ] ✓ "Today's Activity" section
- [ ] ✓ "Recent Items" section

**Result:** Sab sections hai to ✅ PASS

---

## ✅ REQUIREMENT 9: Company Handbook Check (1 min)

**Test:**
```powershell
notepad Company_Handbook.md
```

**Check karo:**
- [ ] Professional tone rule likha hai?
- [ ] Approval threshold mention hai?
- [ ] Safety rules hai?

**Result:** Rules present hai to ✅ PASS

---

## ✅ REQUIREMENT 10: Security Check (2 min)

### Test 1: .env file
```powershell
notepad .env
```
- [ ] GEMINI_API_KEY present hai?
- [ ] Koi key hardcoded nahi hai code mein?

### Test 2: .gitignore
```powershell
notepad .gitignore
```
- [ ] `.env` entry hai?
- [ ] `token.json` entry hai?
- [ ] `credentials.json` entry hai?

**Result:** Sab secure hai to ✅ PASS

---

## ✅ REQUIREMENT 11: Agent Skills Check (1 min)

**Test:**
```powershell
cd .claude\skills
dir
```

**Ye 2 folders hone chahiye:**
- [ ] ✓ `email_processor` (with SKILL.md)
- [ ] ✓ `task_manager` (with SKILL.md)

**Verify:**
```powershell
dir email_processor\SKILL.md
dir task_manager\SKILL.md
```

**Result:** Dono skill files hai to ✅ PASS

---

## 🎯 COMPLETE WORKFLOW TEST (5 min) - FINAL CHECK

**Ye FULL test hai - start to finish:**

### Step 1: Clear Previous Tests
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault"
del Inbox\*.* /Q
del Needs_Action\*.* /Q
```

### Step 2: Start Watcher
```powershell
cd scripts
python filesystem_watcher.py
```
(Naya PowerShell window kholo)

### Step 3: Drop Test File
- Inbox mein ek file drop karo: `bronze_test.txt`
- Content: "This is my Bronze Tier test"

### Step 4: Wait & Check
- 5 seconds wait karo
- Needs_Action folder check karo
- `.md` file bani?

### Step 5: Process
(Original PowerShell window mein watcher ko `Ctrl+C` se band karo)
```powershell
python process_items.py
```

### Step 6: Verify Complete
- [ ] Done/ folder mein file hai?
- [ ] Completion record bana?
- [ ] Dashboard update hua? (notepad Dashboard.md)

**Result:** Pura workflow kaam kiya to ✅ PASS

---

## 📊 FINAL CHECKLIST - Bronze Tier Requirements

| # | Requirement | Status |
|---|-------------|--------|
| 1 | Python 3.13+ | ☐ |
| 2 | watchdog library | ☐ |
| 3 | rich library | ☐ |
| 4 | Folder structure (7 folders) | ☐ |
| 5 | Dashboard.md | ☐ |
| 6 | Company_Handbook.md | ☐ |
| 7 | filesystem_watcher.py | ☐ |
| 8 | Metadata .md creation | ☐ |
| 9 | process_items.py | ☐ |
| 10 | Move to Done/ | ☐ |
| 11 | Agent Skills (2) | ☐ |
| 12 | .env file (no hardcoded keys) | ☐ |
| 13 | .gitignore | ☐ |
| 14 | Automated test script | ☐ |
| 15 | Complete workflow | ☐ |

**Print ye page aur manually tick karte jao!**

---

## 🚀 AGAR SAB PASS HO GAYA

**Congratulations!** Bronze Tier complete!

**Next Steps:**
1. Demo video banao (workflow dikhaao)
2. GitHub pe push karo
3. Form submit karo: https://forms.gle/JR9T1SJq5rmQyGkGA

---

## 🆘 AGAR KOI TEST FAIL HO

**Immediately bataao:**
1. Konsa test fail hua?
2. Kya error aaya?
3. Main fix kar doonga!

---

## 💡 QUICK TIPS

**Sabse important tests:**
- ✅ File Watcher (Requirement 6)
- ✅ AI Processor (Requirement 7)
- ✅ Complete Workflow (Final Check)

**Ye 3 pass ho gaye to project working hai!**

---

**Test karo aur bataao kya result aaya! All the best! 🎉**
