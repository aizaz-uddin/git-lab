# 1.4
'''
4: git config --global core.editor "notepad" sets notepad as the default text
editor for git to use in the future

'''

#2.3
#67bfc54 (HEAD -> master) Add goodbye function
#e0d8ce7 Add greeting function

# + means a line was added
# - means a line was removed

# Git uses hashes instead of simple numbers because they uniquely identify commits based on their content


#3.3

# On branch master
# nothing to commit, working tree clean

#Changes not staged for commit:
#  modified: greet.py  (removed the file from the staging area)

# git restore to a file unchanged does nothing, gives no error and does no changes to the file

#Deleting bad code and committing removes the code but leaves the bad commit in history and can cause conflicts for teammates, while git revert safely undoes the bad commit with a new commit and keeps the history clear.

#4.3

#origin  https://github.com/aizaz-uddin/lab2-practice.git (fetch)
#origin  https://github.com/aizaz-uddin/lab2-practice.git (push)
# it is the default name of the remote repository

# hello.py | 1 +
#1 file changed, 1 insertion(+)
# git pull update my local repository with commits that were made on github

#1 Version Control – GitHub tracks every change with commits, so you can see the history, revert mistakes, and compare versions.

#2 Collaboration – Multiple teammates can work on the same project simultaneously, merge changes, and resolve conflicts safely.

#3 Central Repository – The code is stored in one place online, so everyone always has access to the latest version without manually sending files back and forth.

#a gotignore file tells git which files or patterns to ignore.

#5.3

#A merge conflict occurs when two branches have incompatible changes to the
#same location in a file, and Git cannot merge them automatically.
