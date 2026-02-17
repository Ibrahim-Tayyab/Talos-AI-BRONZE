# 🚀 SETUP KAISE KAREIN - Step-by-Step Hindi Guide

Yeh guide **Bronze Tier** complete karne ke liye hai. **Har step detail mein explained hai** - kuch bhi miss nahi hoga!

---

## ✅ Step 1: Prerequisites Check (15 minutes)

### 1.1 Python Check Karein
```powershell
# Open PowerShell aur type karein:
python --version

# Output: Python 3.13.x ya higher hona chahiye
# Agar nahi hai to: https://www.python.org/downloads/
```

### 1.2 Node.js Check Karein
```powershell
node --version

# Output: v24.x.x ya higher hona chahiye  
# Agar nahi hai to: https://nodejs.org/
```

### 1.3 Obsidian Install Karein
- Download: https://obsidian.md/download
- Install karein
- Ek baar open karein (vault setup ke liye)

### 1.4 UV Install Karein
```powershell
pip install uv

# Verify:
uv --version
```

---

## 🔑 Step 2: FREE Gemini API Setup (10 minutes)

### 2.1 API Key Lena
1. Browser mein jao: https://aistudio.google.com/apikey
2. Google account se sign in karein
3. "Create API Key" button pe click karein
4. Key copy karein (ye important hai - sambhal ke rakhna!)

### 2.2 .env File Banana
```powershell
# Project folder mein jao:
cd "e:\hackton 0\New folder\AI_Employee_Vault"

# .env.example ko copy karein to .env:
copy .env.example .env

# Ab .env file edit karein:
notepad .env
```

### 2.3 .env File Mein API Key Dalna
File mein ye line edit karein:
```
GEMINI_API_KEY=your_gemini_api_key_here
```
Yahan `your_gemini_api_key_here` ki jagah apni API key paste karein.

**Save karein aur close karein!**

---

## 📧 Step 3: Gmail API Setup (20-30 minutes)

### 3.1 Google Cloud Console
1. Browser mein jao: https://console.cloud.google.com/
2. "New Project" click karein
3. Project name: `AI-Employee`
4. "Create" button pe click

### 3.2 Gmail API Enable Karein
1. Left sidebar mein "APIs & Services" > "Library"
2. Search box mein type: `Gmail API`
3. "Gmail API" pe click
4. "Enable" button press karein

### 3.3 Credentials Banana
1. "APIs & Services" > "Credentials"
2. "Create Credentials" > "OAuth client ID"
3. Pehli baar hai to "Configure consent screen" karoge:
   - User Type: **External**
   - App name: `AI Employee`
   - User support email: apna email
   - Developer email: apna email
   - "Save and Continue"
   - Scopes: skip karo, next pe jao
   - Test users: apna email add karo
   - "Save and Continue"

4. Ab OAuth Client ID banana:
   - Application type: **Desktop app**
   - Name: `AI Employee Desktop`
   - "Create" click karein

5. **DOWNLOAD JSON** button pe click
6. Downloaded file ka naam `credentials.json` rakhein
7. Is file ko yahan move karein:
   ```
   e:\hackton 0\New folder\AI_Employee_Vault\scripts\credentials.json
   ```

---

## 📦 Step 4: Python Dependencies Install (5 minutes)

```powershell
# Scripts folder mein jao:
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"

# UV ke saath dependencies install:
uv sync

# Ye sab libraries install hongi:
# - google-auth-oauthlib (Gmail ke liye)
# - google-api-python-client (Gmail ke liye)
# - watchdog (File monitoring ke liye)
# - python-dotenv (Environment variables ke liye)
```

---

## 🧪 Step 5: Testing (30 minutes)

### 5.1 Gmail Watcher Test
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"
python gmail_watcher.py
```

**Pehli baar run karne pe:**
- Browser window khulega
- Google login karein
- "Allow" pe click karein (AI Employee ko access dene ke liye)
- Terminal mein "Gmail API authenticated successfully" dikhega

**Test karne ke liye:**
1. Apne Gmail mein jao
2. Khud ko ek email bhejo
3. Email ko "Important" mark karo (star icon)
4. 2 minutes wait karo
5. Check karo: `e:\hackton 0\New folder\AI_Employee_Vault\Needs_Action`
6. Wahan ek email ka .md file bana hoga!

### 5.2 File Watcher Test
**Naya PowerShell window kholein:**
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"
python filesystem_watcher.py
```

**Test karne ke liye:**
1. Inbox folder open karein: `e:\hackton 0\New folder\AI_Employee_Vault\Inbox`
2. Koi bhi file drop karein (text file, image, kuch bhi)
3. Terminal mein "Detected new file" dikhega
4. Check karo: `Needs_Action` folder
5. File ka metadata .md file ban gaya hoga!

### 5.3 Orchestrator Test
**Third PowerShell window kholein:**
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault\scripts"
python orchestrator.py
```

Ye Dashboard ko update karega har minute.

---

## 🎯 Step 6: Obsidian Setup (5 minutes)

1. Obsidian open karein
2. "Open folder as vault" click
3. Select karein: `e:\hackton 0\New folder\AI_Employee_Vault`
4. `Dashboard.md` file open karein
5. Ab aap real-time updates dekhoge!

---

## 🚀 Step 7: Sab Ek Saath Chalana

Ab testing complete hai to sab ek saath start karna easy hai!

**Simple tarika:**
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault"
.\start_watchers.bat
```

Ye script automatically 3 windows kholega:
- Gmail Watcher
- File Watcher
- Orchestrator

**Stop karne ke liye:** Har window mein `Ctrl+C` press karein

---

## ✅ Step 8: Bronze Tier Completion Checklist

**Abhi tak complete:**
- [x] Vault structure created
- [x] Dashboard.md & Company_Handbook.md
- [x] Gmail Watcher working
- [x] File System Watcher working
- [x] Orchestrator running
- [x] Obsidian vault setup

**Abhi karna baaki:**
- [ ] Claude Code + Gemini integration
- [ ] Agent Skills create
- [ ] End-to-end testing
- [ ] Demo video record
- [ ] GitHub repository
- [ ] Submission form fill

---

## 🎥 Step 9: Demo Video Banana (30 minutes)

**Video mein ye dikhaana:**
1. Obsidian Dashboard
2. Gmail watcher ko ek test email detect karte hue
3. File drop ko detect karte hue
4. Dashboard updates
5. Needs_Action folder mein files

**Recording ke liye:**
- Windows Game Bar use karo: `Win + G`
- Ya OBS Studio download karo (free)

**Video length:** 5-10 minutes

---

## 📤 Step 10: Submission (20 minutes)

### 10.1 GitHub Repository
```powershell
cd "e:\hackton 0\New folder\AI_Employee_Vault"

git init
git add .
git commit -m "Bronze Tier: Personal AI Employee - Complete"

# GitHub pe new repository banao
# Then:
git remote add origin <your-repo-url>
git push -u origin main
```

### 10.2 Form Fill Karein
- Form link: https://forms.gle/JR9T1SJq5rmQyGkGA
- Demo video YouTube pe upload karein (Unlisted)
- GitHub repository link provide karein
- Tier: **Bronze**

---

## 🆘 Common Problems & Solutions

### Problem 1: Gmail API Error
**Solution:**
```powershell
# token.json delete karke re-authenticate:
del scripts\token.json
python scripts\gmail_watcher.py
```

### Problem 2: File Watcher Nahi Chal Raha
**Solution:**
```powershell
# Watchdog re-install:
pip install --upgrade watchdog
```

### Problem 3: .env File Nahi Load Ho Raha
**Solution:**
- File naam exactly `.env` hai ya `.env.txt`?
- Path galat to nahi?
- API key mein space to nahi?

---

## 📞 Help Chahiye?

**Wednesday Zoom Meeting:** Every Wednesday 10 PM  
Link: https://us06web.zoom.us/j/87188707642

**YouTube Channel:** https://www.youtube.com/@panaversity

---

## 🎉 CONGRATULATIONS!

Agar aap yahan tak pohoch gaye ho, to **Bronze Tier COMPLETE**! 🏆

Next steps:
- Silver Tier ke liye WhatsApp integration
- Gold Tier ke liye Odoo accounting
- Platinum Tier ke liye Cloud deployment

**ALL THE BEST! 🚀**
