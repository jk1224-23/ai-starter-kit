#!/bin/bash
# Run this from ~/projects/ai-starter-kit on your local machine

echo "========================================="
echo " PUSHING ai-starter-kit to GitHub"
echo "========================================="

cd ~/projects/ai-starter-kit

# Stage the latest changes
git add GITHUB_PROFILE_README.md LINK_VERIFICATION.md

# Commit
git commit -m "Fix: correct ai-reference-architecture link + add link verification report"

# Push to GitHub
git push origin main

echo ""
echo "========================================="
echo " ✅ DONE — ai-starter-kit is on GitHub"
echo "========================================="
echo ""
echo "Verify at: https://github.com/jk1224-23/ai-starter-kit"
