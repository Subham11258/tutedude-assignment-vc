# 🧾 Flask To-Do Application — Git & GitHub Workflow

## 📚 Overview

This project demonstrates a **complete Git workflow** combined with a simple **Flask To-Do web application**.  
It covers key version-control operations such as branching, merging, resetting, and rebasing — all while developing both frontend and backend features.

---

## 🚀 Project Structure

- **Frontend (master_1 branch)**  
  A To-Do page with a form to submit items.

- **Backend (master_2 branch)**  
  A Flask route `/submittodoitem` that saves To-Do items into MongoDB.

- **Enhancements**  
  Additional form fields were added in sequential commits and later rebased/merged following Git best practices.

---

## 🧩 Step 1 — Repository Setup

### 1. Create a GitHub Repository

Created a new repository on GitHub and cloned it via SSH:
```bash
git clone git@github.com:<username>/<repo-name>.git
```

### 2. (Optional) Generate and Add SSH Key
If not already set up:
```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
cat ~/.ssh/id_ed25519.pub
```
Then added the key to GitHub under:  
**Settings → SSH and GPG keys → New SSH key**

---

## 🌿 Step 2 — Creating and Merging a Personal Branch

Created a branch using my username:
```bash
git checkout -b Tutedude
```

Added Flask project files:
```bash
git add .
git commit -m "Add initial Flask To-Do project"
git push -u origin Tutedude
```

Merged it into the main branch:
```bash
git checkout main
git merge Tutedude
git push origin main
```

---

## 🌱 Step 3 — Creating and Merging `<your_name>_new` Branch

Created a new branch for updates:
```bash
git checkout -b subham-new
```

Updated the JSON file used in the `/api` route, then committed:
```bash
git add data.json
git commit -m "Update JSON content for API route"
git push origin subham-new
```

Merged to main:
```bash
git checkout main
git merge subham-new
```

If merge conflicts occurred:
```bash
# Open conflicting files and accept changes from subham-new
git add .
git commit -m "Resolve merge conflicts by accepting subham-new changes"
git push origin main
```

---

## 🧱 Step 4 — Feature Branches for Frontend & Backend

Created two feature branches from `main`:
```bash
git checkout -b master_1
git checkout -b master_2
```

### 🖥️ In `master_1` (Frontend)

Added a To-Do page (`templates/todo.html`) with:
- Item Name  
- Item Description  

Committed and pushed:
```bash
git add templates/todo.html
git commit -m "Add To-Do frontend page with form"
git push -u origin master_1
```

---

### ⚙️ In `master_2` (Backend)

Created a backend API route `/submittodoitem` in `app.py`:
```python
@app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    data = request.get_json()
    item_name = data.get('itemName')
    item_description = data.get('itemDescription')
    collection.insert_one({"itemName": item_name, "itemDescription": item_description})
    return jsonify({"message": "To-Do item added successfully!"}), 201
```

Committed and pushed:
```bash
git add app.py
git commit -m "Add /submittodoitem backend route with MongoDB integration"
git push -u origin master_2
```

---

### 🔀 Merged Both Branches into Main

```bash
git checkout main
git merge master_1
git merge master_2
git push origin main
```

---

## 🧩 Step 5 — Enhancing the To-Do Form in `master_1`

Checked out the branch:
```bash
git checkout master_1
```

Added fields **one by one**, committing after each addition.

| Commit | Change | Command |
|--------|---------|----------|
| 1️⃣ | Added `Item ID` | `git commit -m "Add Item ID field"` |
| 2️⃣ | Added `Item UUID` | `git commit -m "Add Item UUID field"` |
| 3️⃣ | Added `Item Hash` | `git commit -m "Add Item Hash field"` |

Then pushed:
```bash
git push origin master_1
```

---

## 🧱 Step 6 — Merge `master_1` into `main`

```bash
git checkout main
git merge master_1
git push origin main
```

Now `main` contains all 3 new fields.

---

## 🔁 Step 7 — Git Reset and Commit Deletion

Viewed history:
```bash
git log --oneline
```

Soft reset to the **commit with only Item ID**:
```bash
git reset --soft <commit-hash>
```

Recommitted that state:
```bash
git commit -m "Recommit To-Do form with only Item ID field"
git push origin main --force
```

This kept changes staged but rewound history to the first commit.

---

## 🔀 Step 8 — Rebasing `master_1` with Updated Main

Rebased without squashing commits:
```bash
git checkout master_1
git rebase main
```

If conflicts occurred:
```bash
git add <file>
git rebase --continue
```

This preserved the three original commits and integrated `main`’s updated state.

---

## 🧠 Explanation of Key Git Commands

| Command | Purpose |
|----------|----------|
| `git clone <url>` | Copy a remote repository to your local system. |
| `git checkout -b <branch>` | Create and switch to a new branch. |
| `git add .` | Stage all modified files for the next commit. |
| `git commit -m "message"` | Record staged changes as a commit. |
| `git push` | Upload commits to the remote repository. |
| `git merge <branch>` | Merge another branch’s history into the current branch. |
| `git reset --soft <commit>` | Undo commits but keep changes staged. |
| `git rebase main` | Reapply current branch commits on top of another branch. |
| `git log --oneline` | View commit history compactly. |
| `git status` | Show the current branch and staged/unstaged files. |

---

## 🧾 Final State Summary

| Branch | Description |
|--------|--------------|
| **main** | Contains Flask app and form with only Item ID field |
| **master_1** | Contains To-Do form with Item ID, Item UUID, and Item Hash |
| **master_2** | Backend route `/submittodoitem` with MongoDB |
| **Tutedude** | Original feature branch with initial project setup |
| **subham-new** | Updated JSON content for API route |

---

## 🧠 Learnings & Takeaways

- Practiced **feature isolation** using branches.  
- Learned to **merge** and **rebase** without losing history.  
- Used `git reset --soft` to roll back while keeping staged changes.  
- Simulated a **real-world collaborative Git workflow** with multiple merges and rebases.  
- Built a **Flask + MongoDB** To-Do app to connect Git operations with real functionality.

---

### ✅ Commands Recap (Cheat Sheet)

```bash
git clone <ssh-url>
git checkout -b <branch>
git add .
git commit -m "<message>"
git push -u origin <branch>
git checkout main
git merge <branch>
git log --oneline
git reset --soft <commit>
git rebase main
git push origin main --force
```
