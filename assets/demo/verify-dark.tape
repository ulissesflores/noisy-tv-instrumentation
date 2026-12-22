# Records the integrity check and the full replication. Run from the repository root: vhs assets/demo/verify-dark.tape
Output assets/demo/verify-dark.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 600
Set Padding 20
Set Theme "GitHub Dark"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 make_provenance.py --verify" Sleep 500ms Enter
Sleep 2s
Type "python3 run_all.py 2>&1 | grep -E '^(\[[23]/3\]|[0-9]+ passed|OK)'" Sleep 500ms Enter
Sleep 9s
