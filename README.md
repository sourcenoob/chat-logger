# Only library that I used is discord.py-self
So for colors I didnt used colorama, I used ansi colors.
If you on unix OS ansi color support is by default, but if you on windows run this command:
```bat
reg add HKCU\Console /v VirtualTerminalLevel /t REG_DWORD /d 1 /f
```

Btw if you want to use still discord.py or pycord, just created venv:
```bat
python -m venv self
cd "File Location where you created venv"/self/scripts
activate
pip install discord.py-self
```

Thats all, if you setup all correctly script should look like this:
<img width="1912" height="303" alt="image" src="https://github.com/user-attachments/assets/f950c830-2495-4fe7-84ac-f1c49d5f84e2" />
