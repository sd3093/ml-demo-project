# Screencast Demo Guide: Creating a Feature Branch and Managing Artifacts

## Pre-Recording Setup

### 1. GitHub Remote Setup (do this before recording)

```bash
# Create a new repo on GitHub:
# 1. Go to https://github.com/new
# 2. Name it: ml-demo-project
# 3. Keep it PUBLIC (easier for demo) or Private
# 4. Do NOT initialize with README (we already have one)
# 5. Click "Create repository"

# Then connect your local repo:
cd /path/to/ml-demo-project
git remote add origin https://github.com/YOUR_USERNAME/ml-demo-project.git
git push -u origin main
```

### 2. VS Code Setup

Open the project in VS Code:
```bash
code /path/to/ml-demo-project
```

**Recommended VS Code extensions for the demo:**
- GitLens (optional but makes Git history prettier)
- Python (for syntax highlighting in .py files)
- Jupyter (for notebook preview)

**VS Code settings for clean recording:**
- Hide minimap: `View > Show Minimap` (toggle off)
- Increase font size: `Cmd/Ctrl + =` (a few times)
- Use integrated terminal: `Ctrl + `` (backtick)
- Consider "Zen Mode": `Cmd/Ctrl + K Z`

---

## Recording Script (Step-by-Step Commands)

### Part 1: Create and Switch to Feature Branch

**In VS Code integrated terminal:**

```bash
# Show current branch
git branch

# Create and switch to feature branch
git checkout -b feature/churn-model

# Verify you're on the new branch
git branch
```

**What to show on screen:**
- The bottom-left of VS Code shows the current branch
- After checkout, it should change from `main` to `feature/churn-model`

---

### Part 2: Stage ML Notebooks and Artifacts

```bash
# Check current status (files are untracked)
git status

# Stage files one by one (as shown in script)
git add notebooks/churn_model.ipynb
git add data_prep/preprocessing.py
git add configs/churn_config.yaml

# Also add the __init__.py
git add data_prep/__init__.py

# Verify staged files
git status
```

**What to show on screen:**
- Open the Source Control panel (Ctrl+Shift+G) to show staged changes visually
- Click on a file to show the diff view

---

### Part 3: Write Clear Commit Messages

```bash
# Commit the notebook
git commit -m "Add churn model notebook with baseline experiment"

# Commit preprocessing (you can also do all in one, but script shows separate)
git commit -m "Add preprocessing module for data cleaning"

# Commit config
git commit -m "Add churn model config with hyperparameters"
```

**Alternative: Single commit (simpler for demo)**
```bash
git commit -m "Add churn model notebook, preprocessing, and config"
```

**What to show on screen:**
- Run `git log --oneline` to show the commit history

---

### Part 4: Push to Remote

```bash
# Push branch to GitHub
git push -u origin feature/churn-model
```

**What to show on screen:**
- The terminal output showing successful push
- VS Code may show a "Branch published" notification

---

### Part 5: Open Merge Request on GitHub

**Switch to browser and show:**

1. Go to your repo: `https://github.com/YOUR_USERNAME/ml-demo-project`
2. You'll see a banner: "feature/churn-model had recent pushes" with "Compare & pull request" button
3. Click it
4. Fill in:
   - **Title:** "Add baseline churn prediction model"
   - **Description:**
     ```
     ## Summary
     This PR introduces the baseline churn prediction model.
     
     ## Changes
     - Added Jupyter notebook with Random Forest baseline
     - Created preprocessing module for data cleaning
     - Added configuration file for hyperparameters
     
     ## Testing
     - Notebook runs end-to-end
     - Preprocessing handles missing values correctly
     ```
5. Click "Create pull request"

---

## Post-Recording Cleanup

```bash
# Delete the GitHub repo:
# Go to repo Settings > Danger Zone > Delete this repository

# Or keep it as a portfolio piece!
```

---

## Demo File Locations

Your demo project is set up at:
```
/home/claude/ml-demo-project/
├── .git/
├── .gitignore
├── README.md
├── configs/
│   └── churn_config.yaml
├── data/                    (empty, for gitignore demo)
├── data_prep/
│   ├── __init__.py
│   └── preprocessing.py
└── notebooks/
    └── churn_model.ipynb
```

---

## Tips for Recording

1. **Pause briefly** after each command so viewers can read
2. **Narrate what you're doing** as you type
3. **Show the VS Code Git panel** (Ctrl+Shift+G) alongside terminal commands
4. **Zoom in** on important parts (branch name in status bar, etc.)
5. **Practice once** before recording to get timing right

---

## Quick Reset (if you need to re-record)

```bash
# Delete feature branch and start over
git checkout main
git branch -D feature/churn-model
git push origin --delete feature/churn-model  # if already pushed

# Now the files are still there but uncommitted on the feature branch
# You can re-run the demo from Part 1
```
