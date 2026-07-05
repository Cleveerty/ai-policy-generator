#!/bin/bash
# Push AI Policy Generator to GitHub
# Copy and paste these commands in your terminal

# Replace YOUR_USERNAME with your actual GitHub username

# Step 1: Navigate to project directory
cd "c:\Users\taish\OneDrive\Desktop\new\ai-policy-generator"

# Step 2: Add GitHub remote (choose one)

# OPTION A: HTTPS (recommended for most users)
git remote add origin https://github.com/YOUR_USERNAME/ai-policy-generator.git

# OPTION B: SSH (if you have SSH set up)
# git remote add origin git@github.com:YOUR_USERNAME/ai-policy-generator.git

# Step 3: Verify remote was added
git remote -v

# Step 4: Rename master branch to main (optional but recommended)
git branch -m master main

# Step 5: Push to GitHub
git push -u origin main

# Step 6: Verify push was successful
git log --oneline
git remote show origin

# Optional: Create and push a version tag
# git tag v1.0.0
# git push origin v1.0.0

# Optional: View current branch
# git branch -a

# Optional: Check status
# git status
