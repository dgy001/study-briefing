PRACTICE SAMPLE - synthetic lesson record, not a personal class history.
26 October 2026, Practice Computing: Local and remote Git history.
Git detects saved changes in tracked files BEFORE staging: git status can show a tracked file as modified before git add. It is false that Git sees nothing until staging.
Saving changes the working tree. git add copies the selected file content into the index. Later edits stay unstaged until selected again. It does not move the file.
git commit records the staged snapshot locally. A local commit is not a push. git push updates a remote branch, and a fresh git ls-remote can verify that the remote branch points to the same commit as local HEAD.
Review the staged diff and ignore credentials, private inputs, generated outputs and logs before committing.
