@echo off
cd /d "d:\ECAT Project\ecat-portal"
echo === Git Status ===
git status

echo.
echo === Adding all files ===
git add -A

echo.
echo === Committing changes ===
git commit -m "UI: responsive layout and footer fixes (mobile)"

echo.
echo === Checking current branch ===
git rev-parse --abbrev-ref HEAD

echo.
echo === Removing old origin if present ===
git remote remove origin 2>nul || echo "No existing origin."

echo.
echo === Adding new GitHub origin ===
git remote add origin https://github.com/mishkatenoor/ECAT-Portal.git

echo.
echo === Pushing to GitHub ===
git push -u origin HEAD

echo.
echo === Complete ===
