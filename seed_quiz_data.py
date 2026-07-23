QUIZZES = [
    {
        "lesson_id": "lesson_1",
        "order": 1,
        "questions": [
            {"id": 1, "question": "What command opens a URL in batch?", "options": ["START", "OPEN", "RUN", "EXEC"], "correct": 0, "points": 2},
            {"id": 2, "question": "Which parameter opens incognito mode?", "options": ["-incognito", "-private", "-secret", "-hidden"], "correct": 0, "points": 2},
            {"id": 3, "question": "Can batch open multiple URLs?", "options": ["Yes, with & separator", "No, only one", "Yes, on new lines", "Yes, with &&"], "correct": 0, "points": 2},
            {"id": 4, "question": "What if URL has spaces?", "options": ["Enclose in quotes", "Remove spaces", "Use %%20", "Can't handle"], "correct": 0, "points": 2},
            {"id": 5, "question": "START \"\" \"url\" — empty quotes are for?", "options": ["Window title", "Window size", "URL encoding", "No purpose"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_2",
        "order": 2,
        "questions": [
            {"id": 1, "question": "Which flag opens Chrome in incognito?", "options": ["-incognito", "--incognito", "/incognito", "-private"], "correct": 1, "points": 2},
            {"id": 2, "question": "Which flag opens Firefox in private mode?", "options": ["-private", "-private-window", "--private", "/private"], "correct": 1, "points": 2},
            {"id": 3, "question": "Which flag opens Edge in InPrivate mode?", "options": ["-inprivate", "--inprivate", "-private", "-secret"], "correct": 1, "points": 2},
            {"id": 4, "question": "Can open URL normally AND incognito in same script?", "options": ["Yes, call START twice", "No, one mode only", "Only via registry hack", "Needs external tool"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does START \"\" http://example.com do?", "options": ["Opens in default browser", "Opens in notepad", "Downloads the page", "Shows an error"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_3",
        "order": 3,
        "questions": [
            {"id": 1, "question": "Which command starts an application in batch?", "options": ["START", "OPEN", "LAUNCH", "EXEC"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does START notepad.exe do?", "options": ["Opens Notepad", "Installs Notepad", "Deletes Notepad", "Prints a file"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to pass arguments to the started app?", "options": ["After the executable name", "Before START command", "In curly braces", "Use /args switch"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does START /WAIT do?", "options": ["Waits for app to close", "Waits before starting", "Waits for network", "Does nothing"], "correct": 0, "points": 2},
            {"id": 5, "question": "Can START launch a PowerShell script?", "options": ["Yes", "No", "Only if renamed", "Only .exe files"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_4",
        "order": 4,
        "questions": [
            {"id": 1, "question": "Which command opens a file with its default program?", "options": ["START filename", "OPEN filename", "VIEW filename", "LAUNCH filename"], "correct": 0, "points": 2},
            {"id": 2, "question": "What happens with START report.pdf?", "options": ["Opens in default PDF viewer", "Converts to text", "Prints the file", "Shows error"], "correct": 0, "points": 2},
            {"id": 3, "question": "Can START open a folder in File Explorer?", "options": ["Yes, START . opens current", "No", "Only files work", "Use EXPLORER only"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to open file maximized?", "options": ["START /MAX filename", "START /FULL filename", "START /MAXIMIZE filename", "Not possible"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does START \"\" \"C:\\My File.txt\" do?", "options": ["Opens file with spaces in name", "Creates new file", "Deletes the file", "Shows syntax error"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_5",
        "order": 5,
        "questions": [
            {"id": 1, "question": "Which command moves a file in batch?", "options": ["MOVE", "CUT", "MV", "TRANSFER"], "correct": 0, "points": 2},
            {"id": 2, "question": "What is the syntax to move file.txt to folder\\?", "options": ["MOVE file.txt folder\\", "COPY file.txt folder\\", "MV file.txt folder\\", "CUT file.txt folder\\"], "correct": 0, "points": 2},
            {"id": 3, "question": "Can MOVE rename a file?", "options": ["Yes, MOVE old.txt new.txt", "No, use RENAME", "Only on same drive", "Only with /R switch"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does MOVE /Y do?", "options": ["Suppress overwrite prompt", "Confirm each move", "Move read-only files", "Verbose output"], "correct": 0, "points": 2},
            {"id": 5, "question": "What happens moving file to non-existent folder?", "options": ["Error, folder not found", "Creates folder automatically", "Moves but changes nothing", "Creates empty file"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_6",
        "order": 6,
        "questions": [
            {"id": 1, "question": "How to open Notepad++ from command line?", "options": ["START notepad++", "START notepad++.exe", "OPEN notepad++", "RUN notepad++"], "correct": 1, "points": 2},
            {"id": 2, "question": "How to open a file in Notepad++ immediately?", "options": ["notepad++.exe file.txt", "START file.txt /npp", "npp file.txt", "OPEN file.txt notepad++"], "correct": 0, "points": 2},
            {"id": 3, "question": "Which Notepad++ switch opens new instance?", "options": ["-multiInst", "-new", "-separate", "/multi"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does the -n switch do in Notepad++?", "options": ["Jump to specific line", "Create new file", "No backup", "Notepad mode"], "correct": 0, "points": 2},
            {"id": 5, "question": "Can batch open all .txt files in folder in Notepad++ at once?", "options": ["Yes, *.txt as argument", "No, one at a time", "Only with plugin", "Max 5 files"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_7",
        "order": 7,
        "questions": [
            {"id": 1, "question": "Which command reads user input into a variable?", "options": ["SET /P", "INPUT", "READ", "GET"], "correct": 0, "points": 2},
            {"id": 2, "question": "How to prompt 'Enter name' and store in var?", "options": ["SET /P name=Enter name:", "INPUT name=Enter name:", "READ name 'Enter name:'", "SET name=INPUT"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to display variable value?", "options": ["ECHO %name%", "ECHO $name", "PRINT name", "ECHO name"], "correct": 0, "points": 2},
            {"id": 4, "question": "If user presses Enter with no input, variable is?", "options": ["Unchanged from before", "Set to empty", "Set to 0", "Undefined"], "correct": 0, "points": 2},
            {"id": 5, "question": "Can SET /P read multi-word input?", "options": ["Yes, entire line stored", "No, only first word", "Only with quotes", "Max 8 chars"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_8",
        "order": 8,
        "questions": [
            {"id": 1, "question": "To ask Yes/No in batch, you typically use?", "options": ["SET /P with CHOICE", "INPUT /YN", "ASK command", "PROMPT /YESNO"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does CHOICE /C YN do?", "options": ["Accepts Y or N input", "Prints Y or N", "Sets variable YN", "Compares two files"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to check if user pressed Y after CHOICE?", "options": ["IF ERRORLEVEL 1", "IF %CHOICE%==Y", "IF USER==Y", "IF INPUT==Y"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does CHOICE /M \"Continue?\" do?", "options": ["Shows prompt text", "Makes choice mandatory", "Multiple selection", "Mutes output"], "correct": 0, "points": 2},
            {"id": 5, "question": "Default timeout in CHOICE without /T is?", "options": ["No timeout, waits forever", "10 seconds", "30 seconds", "60 seconds"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_9",
        "order": 9,
        "questions": [
            {"id": 1, "question": "Which command creates a directory?", "options": ["MKDIR", "CREATE DIR", "MAKEDIR", "NEWDIR"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does MKDIR A\\B\\C do?", "options": ["Creates nested folders", "Creates file named A\\B\\C", "Shows error", "Creates only A"], "correct": 0, "points": 2},
            {"id": 3, "question": "What is the short form of MKDIR?", "options": ["MD", "MK", "DIR", "CRDIR"], "correct": 0, "points": 2},
            {"id": 4, "question": "Does MKDIR overwrite existing folder?", "options": ["No, warns already exists", "Yes, silently", "Prompts to overwrite", "Deletes first"], "correct": 0, "points": 2},
            {"id": 5, "question": "How to create folder with spaces in name?", "options": ["MKDIR \"My Folder\"", "MKDIR My_Folder", "MKDIR My%20Folder", "MKDIR My+Foler"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_10",
        "order": 10,
        "questions": [
            {"id": 1, "question": "Which loop iterates files in a folder?", "options": ["FOR %%f IN (*.*)", "LOOP %%f (*.*)", "FOREACH %%f (*.*)", "WHILE %%f (*.*)"], "correct": 0, "points": 2},
            {"id": 2, "question": "Inside a FOR loop, how to reference the file?", "options": ["%%f", "%f", "%%f%", "$f"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does FOR %%f IN (*.txt) DO match?", "options": ["All .txt files", "All files named *.txt", "All files with no ext", "All folders"], "correct": 0, "points": 2},
            {"id": 4, "question": "In a .bat file, FOR loop variable needs?", "options": ["Double %% (%%f)", "Single % (%f)", "No percent needed", "$$ prefix"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does FOR %%f IN (file1 file2) DO ECHO %%f print?", "options": ["file1 file2", "file1", "file1file2", "Error"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_11",
        "order": 11,
        "questions": [
            {"id": 1, "question": "Can batch write loop output to a CSV file?", "options": ["Yes, redirect >> file.csv", "No, batch can't write CSV", "Only with Excel installed", "CSV needs special lib"], "correct": 0, "points": 2},
            {"id": 2, "question": "Which operator appends output to a file?", "options": [">>", ">", "|", "<"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does > do vs >>?", "options": ["> overwrites, >> appends", "> appends, >> overwrites", "Same thing", "> creates, >> deletes"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to write headers in CSV output?", "options": ["ECHO col1,col2 > file.csv", "CSV command", "START --csv", "WRITE headers"], "correct": 0, "points": 2},
            {"id": 5, "question": "What separates values in a CSV file?", "options": ["Comma", "Tab", "Space", "Semicolon"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_12",
        "order": 12,
        "questions": [
            {"id": 1, "question": "Which command changes console text color?", "options": ["COLOR", "TEXT", "SET COLOR", "PALETTE"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does COLOR 0A do?", "options": ["Black bg, light green text", "White bg, black text", "Red bg, yellow text", "Blue bg, white text"], "correct": 0, "points": 2},
            {"id": 3, "question": "Which command clears the screen?", "options": ["CLS", "CLEAR", "CLEAN", "ERASE"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to set window title in batch?", "options": ["TITLE MyScript", "SET TITLE=MyScript", "WINDOW MyScript", "LABEL MyScript"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does the MODE command do?", "options": ["Change console size", "Change font style", "Set window color", "Run as admin"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_13",
        "order": 13,
        "questions": [
            {"id": 1, "question": "What does FINDSTR do in batch?", "options": ["Search text in files", "Find files by name", "Replace text", "Delete files"], "correct": 0, "points": 2},
            {"id": 2, "question": "How to search for 'error' in log.txt?", "options": ["FINDSTR error log.txt", "FIND error log.txt", "SEARCH error log.txt", "GREP error log.txt"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does FINDSTR /I do?", "options": ["Case-insensitive search", "Invert match", "Include subfolders", "List line numbers"], "correct": 0, "points": 2},
            {"id": 4, "question": "Which switch searches all *.txt recursively?", "options": ["/S", "/R", "/T", "/A"], "correct": 0, "points": 2},
            {"id": 5, "question": "Can FINDSTR search for multiple patterns?", "options": ["Yes, separate patterns", "No, one at a time", "Only with /M flag", "Max 2 patterns"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_14",
        "order": 14,
        "questions": [
            {"id": 1, "question": "Which command kills a process?", "options": ["TASKKILL", "KILL", "STOP", "END"], "correct": 0, "points": 2},
            {"id": 2, "question": "How to kill notepad.exe by name?", "options": ["TASKKILL /IM notepad.exe", "TASKKILL /PID notepad.exe", "KILL notepad.exe", "STOP notepad.exe"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does /F do in TASKKILL?", "options": ["Force terminate", "Filter by name", "Find process", "Full output"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to kill process by PID 1234?", "options": ["TASKKILL /PID 1234", "TASKKILL /IM 1234", "KILL 1234", "PIDKILL 1234"], "correct": 0, "points": 2},
            {"id": 5, "question": "Can TASKKILL kill multiple processes at once?", "options": ["Yes, space-separated", "No, one at a time", "Only with wildcard", "Max 5 processes"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_15",
        "order": 15,
        "questions": [
            {"id": 1, "question": "Which command pauses execution for N seconds?", "options": ["TIMEOUT /T N", "SLEEP N", "WAIT N", "PAUSE N"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does TIMEOUT /T 10 /NOBREAK do?", "options": ["Wait 10s, no key skip", "Wait 10s, cancel on key", "Repeat 10 times", "10ms delay"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to kill a process after 30 seconds in batch?", "options": ["START app & TIMEOUT /T 30 & TASKKILL", "KILL app /DELAY 30", "SCHEDULE /AFTER 30", "TASKKILL /WAIT 30"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does PAUSE command do?", "options": ["Wait for key press", "Wait N seconds", "Print 'Press any key'", "Both A and C"], "correct": 3, "points": 2},
            {"id": 5, "question": "Can TIMEOUT suppress the seconds countdown?", "options": ["Yes, with >NUL", "No, always visible", "Only in Windows 10", "With /SILENT switch"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_16",
        "order": 16,
        "questions": [
            {"id": 1, "question": "How to create an array element in batch?", "options": ["SET arr[0]=val", "ARRAY arr[0]=val", "DIM arr[0]=val", "arr[0]=val"], "correct": 0, "points": 2},
            {"id": 2, "question": "How to access array element arr[1]?", "options": ["%arr[1]%", "arr[1]", "$arr[1]", "%%arr[1]"], "correct": 0, "points": 2},
            {"id": 3, "question": "Batch arrays are simulated using?", "options": ["Numbered variables", "Real array type", "JSON objects", "List structure"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to loop through a batch array?", "options": ["FOR with counter & !arr[%%i]!", "FOREACH arr", "WHILE loop", "DO UNTIL"], "correct": 0, "points": 2},
            {"id": 5, "question": "Why use ! in array access inside loops?", "options": ["Delayed expansion needed", "Escape character", "String delimiter", "Arithmetic operator"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_17",
        "order": 17,
        "questions": [
            {"id": 1, "question": "Which variable gives current date in batch?", "options": ["%DATE%", "%TIME%", "%TODAY%", "%NOW%"], "correct": 0, "points": 2},
            {"id": 2, "question": "Which variable gives current time in batch?", "options": ["%TIME%", "%CLOCK%", "%NOW%", "%TIMER%"], "correct": 0, "points": 2},
            {"id": 3, "question": "What is the default format of %DATE%?", "options": ["Depends on system locale", "YYYY-MM-DD", "DD/MM/YYYY", "MM/DD/YYYY"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to extract day from %DATE%?", "options": ["Substring %DATE:~0,2%", "CUT %DATE%", "DAY %DATE%", "GETDAY %DATE%"], "correct": 0, "points": 2},
            {"id": 5, "question": "What command fetches date in ISO format?", "options": ["WMIC OS GET LocalDateTime", "DATE /ISO", "FORMAT DATE ISO", "GETDATE /STANDARD"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_18",
        "order": 18,
        "questions": [
            {"id": 1, "question": "Which technique reformats date in batch?", "options": ["Substring operations", "DATEFORMAT command", "SET DFMT", "FORMAT /DATE"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does %DATE:~10,4% extract?", "options": ["Year (from position 10, 4 chars)", "Month", "Day", "Day of week"], "correct": 0, "points": 2},
            {"id": 3, "question": "Can you change %DATE% format globally?", "options": ["Change system locale", "No, read-only", "With SET DATE=", "With DATE /T"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to get YYYYMMDD format in batch?", "options": ["Concatenate substrings", "WMIC Alias", "DATE /F YYYYMMDD", "SET YEAR=%DATE:~10,4%"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does %DATE% return with /T switch?", "options": ["Just date, no prompt", "Time only", "Full timestamp", "Nothing different"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_19",
        "order": 19,
        "questions": [
            {"id": 1, "question": "How to get numeric month from %DATE%?", "options": ["Substring extraction", "MONTH command", "DATE /M", "GETMONTH"], "correct": 0, "points": 2},
            {"id": 2, "question": "To get month name (Jan, Feb...) one can use?", "options": ["Array lookup by month number", "DATE /MONTHNAME", "MONTHNAME variable", "FINDSTR month list"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does FOR /F parse WMIC output help with?", "options": ["Extract full date parts", "Create folders", "Delete files", "Rename files"], "correct": 0, "points": 2},
            {"id": 4, "question": "WMIC OS GET LocalDateTime gives format?", "options": ["YYYYMMDDHHMMSS.MS", "DD-MM-YYYY", "MM/DD/YYYY", "YYYY-DD-MM"], "correct": 0, "points": 2},
            {"id": 5, "question": "Which part of LocalDateTime is month?", "options": ["Characters 4-6", "Characters 0-3", "Characters 6-8", "Characters 8-10"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_20",
        "order": 20,
        "questions": [
            {"id": 1, "question": "What is a trailing whitespace?", "options": ["Spaces at end of line", "Spaces at line start", "Tab characters", "Empty lines"], "correct": 0, "points": 2},
            {"id": 2, "question": "Which FOR option splits lines to remove trailing spaces?", "options": ["FOR /F with delims", "FOR /D", "FOR /R", "FOR /L"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does SET var=%var: =% do?", "options": ["Remove all spaces in var", "Add spaces", "Trim leading only", "Count spaces"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to strip trailing spaces from file lines?", "options": ["FOR /F parses with default delims", "TRIM command", "STRIP tool", "CUT /TRAILING"], "correct": 0, "points": 2},
            {"id": 5, "question": "FOR /F tokens=* handles what?", "options": ["Skips leading delimiters", "Returns all tokens", "First token only", "Last token only"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_21",
        "order": 21,
        "questions": [
            {"id": 1, "question": "How to create a filename with current date?", "options": ["SET fname=log_%DATE:~10,4%%DATE:~4,2%%DATE:~7,2%.txt", "CREATE log_%DATE%.txt", "NEW log_%DATE%.txt", "FILE log_%DATE%.txt"], "correct": 0, "points": 2},
            {"id": 2, "question": "Why avoid slashes in date-based filenames?", "options": ["Slashes act as folder paths", "Slashes are invalid", "Looks ugly", "Slower processing"], "correct": 0, "points": 2},
            {"id": 3, "question": "Safe characters to separate parts in filename?", "options": ["Hyphen or underscore", "Slash", "Colon", "Asterisk"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to include time (no colons) in filename?", "options": ["Replace colons with hyphens", "Use %TIME:~0,2%%TIME:~3,2%", "Cannot use time", "Use /T switch"], "correct": 1, "points": 2},
            {"id": 5, "question": "What does ECHO %DATE:/=-% do?", "options": ["Replace / with - in date", "Remove date", "Add hyphens", "Format as date"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_22",
        "order": 22,
        "questions": [
            {"id": 1, "question": "How to call another batch file from current?", "options": ["CALL script.bat", "RUN script.bat", "EXEC script.bat", "GOTO script.bat"], "correct": 0, "points": 2},
            {"id": 2, "question": "What happens with just script.bat (no CALL)?", "options": ["Control transfers, no return", "Returns after finish", "Opens in new window", "Shows error"], "correct": 0, "points": 2},
            {"id": 3, "question": "Can CALL pass arguments to another batch?", "options": ["Yes, after filename", "No, use environment", "Only via file", "Max 1 arg"], "correct": 0, "points": 2},
            {"id": 4, "question": "How does called script access passed arguments?", "options": ["%1, %2, etc.", "ARGV array", "$1, $2", "%%args%%"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does CALL :label do?", "options": ["Call internal subroutine", "Call external file", "Jump to label", "Show help"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_23",
        "order": 23,
        "questions": [
            {"id": 1, "question": "Which command deletes files in batch?", "options": ["DEL", "REMOVE", "DELETE", "RM"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does DEL *.txt do?", "options": ["Deletes all .txt files", "Deletes one .txt file", "Deletes folders", "Creates .txt files"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to delete read-only files?", "options": ["DEL /F", "DEL /R", "DEL /A", "DEL /RO"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does DEL /Q do?", "options": ["Quiet mode, no confirm", "Query before each", "Quick deletion", "Delete qualified files"], "correct": 0, "points": 2},
            {"id": 5, "question": "How to confirm deletion of all files?", "options": ["DEL /P prompts each", "DEL /C confirms", "DEL /Y confirms", "DEL /ALL deletes all"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_24",
        "order": 24,
        "questions": [
            {"id": 1, "question": "Which command shows OS version info?", "options": ["VER", "OS", "VERSION", "SYSTEM"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does SYSTEMINFO show?", "options": ["Full system details", "Only OS name", "Only RAM info", "Network config"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to get computer name in batch?", "options": ["%COMPUTERNAME%", "%PCNAME%", "%HOSTNAME%", "%NAME%"], "correct": 0, "points": 2},
            {"id": 4, "question": "Which variable holds Windows folder path?", "options": ["%WINDIR%", "%SYSTEM%", "%OS%", "%WIN%"], "correct": 0, "points": 2},
            {"id": 5, "question": "How to get number of processors?", "options": ["WMIC CPU Get NumberOfCores", "SYSTEMINFO /CPU", "VER /CPU", "TASKLIST /CPU"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_25",
        "order": 25,
        "questions": [
            {"id": 1, "question": "Which loop prints even numbers from 2 to 10?", "options": ["FOR /L %%i IN (2,2,10)", "FOR %%i (2,4,6,8,10)", "FOR even (2 TO 10)", "WHILE %%i < 11"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does /L in FOR /L stand for?", "options": ["Loop with step/increment", "List files", "Large files", "Logical check"], "correct": 0, "points": 2},
            {"id": 3, "question": "FOR /L syntax: FOR /L %%v IN (start, step, end)", "options": ["True", "False, order is start,end,step", "False, order is step,start,end", "False, no step param"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to check if number %%i is even inside loop?", "options": ["IF %%i %% 2 == 0 (batch syntax)", "IF %%i MOD 2 = 0", "IF EVEN(%%i)", "CHECK %%i /2"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does SET /A do in batch?", "options": ["Arithmetic evaluation", "Set environment", "Assign string", "Set array"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_26",
        "order": 26,
        "questions": [
            {"id": 1, "question": "Which command adds numbers in batch?", "options": ["SET /A sum=a+b", "ADD a b", "SUM a b", "CALC a+b"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does SET /A result=5+3 do?", "options": ["Stores 8 in result", "Stores 5+3 string", "Shows error", "Creates file named 8"], "correct": 0, "points": 2},
            {"id": 3, "question": "Can SET /A handle floating point?", "options": ["No, integers only", "Yes, any number", "Only with /F switch", "Via rounding"], "correct": 0, "points": 2},
            {"id": 4, "question": "What operator does exponent in SET /A?", "options": ["^", "**", "EXP", "^^"], "correct": 3, "points": 2},
            {"id": 5, "question": "SET /A supports which bitwise operator?", "options": ["& (AND)", "||", "??", "::"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_27",
        "order": 27,
        "questions": [
            {"id": 1, "question": "Which command keeps cmd open after script ends?", "options": ["PAUSE", "STOP", "HOLD", "FREEZE"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does adding PAUSE at end do?", "options": ["Shows 'Press any key...'", "Closes immediately", "Restarts script", "Clears screen"], "correct": 0, "points": 2},
            {"id": 3, "question": "Alternative to PAUSE for keeping window open?", "options": ["TIMEOUT /T -1", "CMD /K script.bat", "ECHO press key > CON", "All of the above"], "correct": 3, "points": 2},
            {"id": 4, "question": "What does CMD /K do when launching a batch?", "options": ["Keeps window open after", "Kills the process", "Runs as admin", "Opens new window"], "correct": 0, "points": 2},
            {"id": 5, "question": "CMD /C vs CMD /K — difference?", "options": ["/C closes after, /K stays", "/C stays, /K closes", "No difference", "/C runs hidden"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_28",
        "order": 28,
        "questions": [
            {"id": 1, "question": "How to increment a counter in batch loop?", "options": ["SET /A count+=1", "count++", "INCREMENT count", "ADD count 1"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does SET /A count=count+1 also written as?", "options": ["SET /A count+=1", "SET /A count+1", "SET count++", "SET /A ++count"], "correct": 0, "points": 2},
            {"id": 3, "question": "Why use SETLOCAL EnableDelayedExpansion for counters?", "options": ["To read updated var inside loop", "To speed up script", "To avoid errors", "Not needed"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to reference counter variable inside loop?", "options": ["Use !counter! not %counter%", "Use %%counter%%", "Use $counter", "Use {counter}"], "correct": 0, "points": 2},
            {"id": 5, "question": "What happens counting without delayed expansion?", "options": ["Always prints 0 (initial)", "Works normally", "Syntax error", "Random value"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_29",
        "order": 29,
        "questions": [
            {"id": 1, "question": "What does %ERRORLEVEL% store?", "options": ["Exit code of last command", "Error message text", "Line number of error", "Script name"], "correct": 0, "points": 2},
            {"id": 2, "question": "What ERRORLEVEL means success (0)?", "options": ["Command succeeded", "Command failed", "File not found", "Permission denied"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to check if ERRORLEVEL is 1?", "options": ["IF ERRORLEVEL 1", "IF %ERRORLEVEL%==1", "Both work", "Neither"], "correct": 2, "points": 2},
            {"id": 4, "question": "Difference between IF ERRORLEVEL 1 and IF %ERRORLEVEL%==1?", "options": ["IF ERRORLEVEL 1 means >=1", "Same thing", "First is newer", "First is deprecated"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does EXIT /B 5 do?", "options": ["Exit script with code 5", "Exit and reboot", "Exit and open file", "Exit batch mode"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_30",
        "order": 30,
        "questions": [
            {"id": 1, "question": "Which command adds a single-line comment in batch?", "options": ["REM", "//", "#", "<!--"], "correct": 0, "points": 2},
            {"id": 2, "question": "Alternative to REM for comments?", "options": ["Double-colon ::", "Single colon :", "Hash #", "Asterisk *"], "correct": 0, "points": 2},
            {"id": 3, "question": "Can :: cause issues in batch?", "options": ["Yes, inside loops/parentheses", "No, always safe", "Only in Windows 7", "Only with echo on"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to comment multiple lines in batch?", "options": ["Use GOTO :comment block", "Use /* */", "Use triple REM", "Use <!-- -->"], "correct": 0, "points": 2},
            {"id": 5, "question": "Does @ECHO OFF suppress REM output?", "options": ["Yes, with @ before REM", "No, REM always shows", "Only in loops", "Use ECHO OFF only"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_31",
        "order": 31,
        "questions": [
            {"id": 1, "question": "How to copy backup of each .doc file with timestamp?", "options": ["FOR %f IN (*.doc) DO COPY %f %f_%DATE%.bak", "BACKUP *.doc", "SAVEAS *.doc backup", "ARCHIVE *.doc"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does XCOPY /E /I do?", "options": ["Copy with subdirs, create dest", "Copy only files", "Move instead of copy", "Delete originals"], "correct": 0, "points": 2},
            {"id": 3, "question": "Which command copies folder structure without files?", "options": ["ROBOCOPY /E /CREATE", "XCOPY /T", "COPYDIR", "MKDIR /STRUCTURE"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to append backup date to filename?", "options": ["Concatenate with %DATE% variable", "Use RENAME", "Use DATE command", "Cannot"], "correct": 0, "points": 2},
            {"id": 5, "question": "What is the best practice for backup script?", "options": ["Check source exists first", "Copy without checks", "Always overwrite", "Use TIMEOUT"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_32",
        "order": 32,
        "questions": [
            {"id": 1, "question": "Which FOR switch loops through subfolders?", "options": ["FOR /R", "FOR /D", "FOR /S", "FOR /L"], "correct": 0, "points": 2},
            {"id": 2, "question": "FOR /R recurses into subfolders. What does /D do?", "options": ["Matches directory names", "Deletes files", "Date filter", "Double output"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to backup all .pdf files recursively?", "options": ["FOR /R %%f IN (*.pdf) DO COPY", "FOR /D %%f (*.pdf) DO COPY", "FOR %%f (*.pdf /R) DO COPY", "BACKUP /R *.pdf"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does ROBOCOPY source dest *.* /S do?", "options": ["Copy all files recursive", "Copy only top level", "Move all files", "Delete duplicates"], "correct": 0, "points": 2},
            {"id": 5, "question": "How to preserve folder structure in backup?", "options": ["Use XCOPY /E or ROBOCOPY /S", "Manual mkdir for each", "Copy to flat folder", "Use COMPRESS"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_33",
        "order": 33,
        "questions": [
            {"id": 1, "question": "How to check if a folder exists in batch?", "options": ["IF EXIST folder\\", "IF EXIST folder", "IF FOLDER folder", "IF ISDIR folder"], "correct": 0, "points": 2},
            {"id": 2, "question": "Trailing backslash in IF EXIST folder\\ is?", "options": ["Ensures it checks folder, not file", "Optional, same result", "Causes syntax error", "Only for network paths"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does FOR /D %%f IN (*) DO iterate?", "options": ["All folder names only", "All files only", "Both folders and files", "Hidden items only"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to check folder exists and create if not?", "options": ["IF NOT EXIST folder\\ MKDIR folder", "MKDIR /IF folder", "EXIST folder MKDIR", "CREATE folder"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does IF NOT EXIST path mean?", "options": ["True if path does NOT exist", "True if path exists", "Syntax error", "Negation disabled"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_34",
        "order": 34,
        "questions": [
            {"id": 1, "question": "What is the FOR /L syntax in batch?", "options": ["FOR /L %%v IN (start,step,end)", "FOR /L %%v (start,end,step)", "FOR /L %%v = start TO end", "FOR /L %%v STEP start end"], "correct": 0, "points": 2},
            {"id": 2, "question": "FOR /L %%i IN (1,1,5) iterates how many times?", "options": ["5 times (1,2,3,4,5)", "4 times (1,2,3,4)", "6 times (0-5)", "Infinite"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does FOR /L %%i IN (5,-1,1) DO produce?", "options": ["5,4,3,2,1 (counting down)", "1,2,3,4,5", "5,4,3,2,1,0", "Syntax error"], "correct": 0, "points": 2},
            {"id": 4, "question": "Can step be 0 in FOR /L?", "options": ["Yes, infinite loop", "No, causes error", "Yes, runs once", "Yes, equals no step"], "correct": 0, "points": 2},
            {"id": 5, "question": "FOR /L is ideal for what?", "options": ["Counting and index loops", "File iteration", "Folder recursion", "Text parsing"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_35",
        "order": 35,
        "questions": [
            {"id": 1, "question": "What does SETLOCAL EnableDelayedExpansion do?", "options": ["Allows !var! runtime expansion", "Speeds up execution", "Enables Unicode", "Enables file access"], "correct": 0, "points": 2},
            {"id": 2, "question": "Why use !var! instead of %var% in loops?", "options": ["%var% expands once, !var! each iteration", "No difference", "!var! is faster", "!var! is safer"], "correct": 0, "points": 2},
            {"id": 3, "question": "Where must EnableDelayedExpansion be placed?", "options": ["At start after @echo off", "After each loop", "At end of script", "Before each variable"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does SETLOCAL alone (no options) do?", "options": ["Makes vars local to script", "Enables delays", "Clears all vars", "Shows help"], "correct": 0, "points": 2},
            {"id": 5, "question": "ENDLOCAL paired with SETLOCAL does what?", "options": ["Reverts env changes", "Ends the script", "Clears all errors", "Stops loops"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_36",
        "order": 36,
        "questions": [
            {"id": 1, "question": "What are the first two numbers of Fibonacci sequence?", "options": ["0, 1", "1, 1", "0, 0", "1, 2"], "correct": 0, "points": 2},
            {"id": 2, "question": "How to compute next Fibonacci term in batch?", "options": ["SET /A next=a+b", "ADD a b to c", "SUM a AND b", "fib a+b"], "correct": 0, "points": 2},
            {"id": 3, "question": "Which loop is best to generate N Fibonacci terms?", "options": ["FOR /L counter loop", "FOR /R recursive", "FOR /D directory", "WHILE loop"], "correct": 0, "points": 2},
            {"id": 4, "question": "Delayed expansion needed for Fibonacci in batch?", "options": ["Yes, to update vars inside loop", "No, never", "Only for display", "Only for input"], "correct": 0, "points": 2},
            {"id": 5, "question": "How many terms of Fibonacci fit in 32-bit batch integer?", "options": ["Up to ~46th term", "Up to 10th term", "Up to 100th term", "Unlimited"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_37",
        "order": 37,
        "questions": [
            {"id": 1, "question": "How to loop through array elements in batch?", "options": ["FOR /L with index to array length", "FOREACH arr", "FOR /A array", "FOR /R array"], "correct": 0, "points": 2},
            {"id": 2, "question": "How to get array length in batch?", "options": ["Count set elements by convention", "LEN(array)", "SIZE(array)", "DIM array"], "correct": 0, "points": 2},
            {"id": 3, "question": "To access array element in loop use?", "options": ["!arr[%%i]!", "%arr[%%i]%", "arr[%%i]", "%%arr[%%i]%%"], "correct": 0, "points": 2},
            {"id": 4, "question": "What convention tracks array length?", "options": ["SET arr.len=N or arr[0] counts elements", "AUTO-LENGTH var", "SIZE command", "No convention needed"], "correct": 0, "points": 2},
            {"id": 5, "question": "Can array elements have spaces in values?", "options": ["Yes, values can have spaces", "No, spaces break array", "Only with quotes", "Max 1 word"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_38",
        "order": 38,
        "questions": [
            {"id": 1, "question": "How to check array length in batch?", "options": ["Loop count or sentinel element", "LEN command", "SIZE function", "DIM operation"], "correct": 0, "points": 2},
            {"id": 2, "question": "Common sentinel to mark array end?", "options": ["Empty string or -1 value", "NULL marker", "EOF marker", "STOP word"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to count non-empty array elements?", "options": ["FOR /L check each IF DEFINED", "COUNT command", "LENGTH property", "SIZE operator"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does IF DEFINED arr[%%i] check?", "options": ["If array element exists", "If variable is defined", "Both A and B", "Syntax check"], "correct": 2, "points": 2},
            {"id": 5, "question": "Max array size practically in batch?", "options": ["Limited by env space (~32KB)", "Unlimited", "256 elements", "1000 elements"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_39",
        "order": 39,
        "questions": [
            {"id": 1, "question": "How to copy a file with spaces in name?", "options": ["COPY \"file name.txt\" dest\\", "COPY file name.txt dest\\", "COPY file~1.txt dest\\", "COPY file-name.txt dest\\"], "correct": 0, "points": 2},
            {"id": 2, "question": "What happens quoting only part of filename?", "options": ["Error or unexpected behavior", "Works normally", "Only copies first word", "Creates new file"], "correct": 0, "points": 2},
            {"id": 3, "question": "FOR variable referencing spaced file needs?", "options": ["%%~f (quoted expansion)", "%%f in quotes", "%%f alone works", "Use %%$f"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does %%~s do in FOR loop?", "options": ["Short 8.3 filename", "Size in bytes", "Subfolder path", "Space-trimmed"], "correct": 0, "points": 2},
            {"id": 5, "question": "Best practice: FOR %%f IN (*.txt) DO COPY \"%%f\" dest\\", "options": ["Quotes around %%f needed for spaces", "No quotes needed", "Use double %%%%f", "Use single quotes"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_40",
        "order": 40,
        "questions": [
            {"id": 1, "question": "What does FOR /F tokens=1,3 delims=, do?", "options": ["Returns 1st and 3rd field, comma separated", "Returns tokens 1 through 3", "Returns 1st token 3 times", "Returns only token 3"], "correct": 0, "points": 2},
            {"id": 2, "question": "Default delimiters in FOR /F are?", "options": ["Space and tab", "Comma and space", "Tab only", "None, whole line"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does tokens=* mean in FOR /F?", "options": ["Return entire line as one token", "Return all tokens", "Return first token", "Return last token"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to skip first 2 lines with FOR /F?", "options": ["FOR /F skip=2", "FOR /F ignore=2", "FOR /F lines=2-", "FOR /F start=3"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does delims= (empty) do in FOR /F?", "options": ["No delimiters, whole line is one token", "Uses defaults", "Causes syntax error", "Splits each character"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_41",
        "order": 41,
        "questions": [
            {"id": 1, "question": "Which command copies files in batch?", "options": ["COPY", "MOVE", "TRANSFER", "DUPLICATE"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does COPY *.txt dest\\ do?", "options": ["Copy all .txt to dest", "Copy one .txt to dest", "Move all .txt to dest", "Rename .txt files"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to combine multiple files into one with COPY?", "options": ["COPY file1+file2 combined", "COPY file1 file2 combined", "MERGE file1+file2", "JOIN file1 file2"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does XCOPY /S do that COPY cannot?", "options": ["Copy subdirectories", "Copy binary files", "Copy single file", "Copy hidden files"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does ROBOCOPY /MIR do?", "options": ["Mirror entire directory tree", "Copy only modified", "Move files", "Rename files"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_42",
        "order": 42,
        "questions": [
            {"id": 1, "question": "Which command finds text in files?", "options": ["FIND", "SEARCH", "QUERY", "SCAN"], "correct": 0, "points": 2},
            {"id": 2, "question": "FIND \"error\" *.log searches what?", "options": ["All .log files for 'error'", "*.log file for 'error'", "Error files named *.log", "None of the above"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does FIND /N do?", "options": ["Prefix lines with line numbers", "Count matches", "Ignore case", "No output"], "correct": 0, "points": 2},
            {"id": 4, "question": "FIND /C \"error\" file.txt returns?", "options": ["Count of matching lines", "Content of matching lines", "Checked status", "Create file"], "correct": 0, "points": 2},
            {"id": 5, "question": "How to search recursively with FINDSTR?", "options": ["FINDSTR /S pattern *.txt", "FIND /R pattern *.txt", "FINDSTR /R pattern *.txt", "SEARCH /S pattern *.txt"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_43",
        "order": 43,
        "questions": [
            {"id": 1, "question": "Which command tests network connectivity?", "options": ["PING", "CHECK", "NETTEST", "CONNECT"], "correct": 0, "points": 2},
            {"id": 2, "question": "What does PING -n 1 do?", "options": ["Send only 1 ping packet", "Ping network 1 hop", "Ping by name only", "No name resolution"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to check if website is reachable in batch?", "options": ["PING website & IF %ERRORLEVEL%==0", "OPEN website", "CHECK website", "TEST website"], "correct": 0, "points": 2},
            {"id": 4, "question": "What does PING -t do?", "options": ["Ping continuously until stopped", "Ping with timeout", "Ping to trace route", "Ping with timestamp"], "correct": 0, "points": 2},
            {"id": 5, "question": "What is an alternative to PING for web checks?", "options": ["CURL or PowerShell Test-Connection", "OPEN command", "TELNET", "NSLOOKUP"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_44",
        "order": 44,
        "questions": [
            {"id": 1, "question": "How does UiPath run a batch file?", "options": ["Start Process activity", "Run Batch activity", "Execute CMD activity", "Shell activity"], "correct": 0, "points": 2},
            {"id": 2, "question": "What argument passes batch filename in UiPath?", "options": ["FileName or Arguments", "BatchPath", "ScriptName", "ExePath"], "correct": 0, "points": 2},
            {"id": 3, "question": "UiPath can capture batch script output via?", "options": ["Standard output stream", "File read after", "Variable capture", "All of the above"], "correct": 3, "points": 2},
            {"id": 4, "question": "What file extension should batch scripts have in UiPath?", "options": [".bat or .cmd", ".exe", ".ps1", ".vbs"], "correct": 0, "points": 2},
            {"id": 5, "question": "Can UiPath pass dynamic variables to batch?", "options": ["Yes, via Arguments property", "No, static only", "Only via temp files", "Only environment vars"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_45",
        "order": 45,
        "questions": [
            {"id": 1, "question": "Which command shows IP configuration?", "options": ["IPCONFIG", "IPADDR", "NET IP", "GETIP"], "correct": 0, "points": 2},
            {"id": 2, "question": "How to extract IPv4 address using batch?", "options": ["FOR /F parse ipconfig output", "IPCONFIG /IP", "GETIP command", "FINDSTR IP"], "correct": 0, "points": 2},
            {"id": 3, "question": "What does ipconfig | findstr IPv4 do?", "options": ["Filters IPv4 line from ipconfig", "Shows all IPs", "Shows MAC address", "Shows DNS"], "correct": 0, "points": 2},
            {"id": 4, "question": "Which command gets external/public IP?", "options": ["nslookup myip.opendns.com", "IPCONFIG /EXTERNAL", "PUBLICIP command", "NETSH IP"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does NSLOOKUP command do?", "options": ["DNS lookup for domain", "Shows IP config", "Tests ping", "Traces route"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
    {
        "lesson_id": "lesson_46",
        "order": 46,
        "questions": [
            {"id": 1, "question": "How to print a greeting message in batch?", "options": ["ECHO Happy New Year!", "PRINT Happy New Year!", "SAY Happy New Year!", "OUTPUT Happy New Year!"], "correct": 0, "points": 2},
            {"id": 2, "question": "What year variable could you derive from %DATE%?", "options": ["%DATE:~10,4%", "%DATE:~0,4%", "%YEAR%", "%DATE:/=/%"], "correct": 0, "points": 2},
            {"id": 3, "question": "How to display a color-themed greeting?", "options": ["COLOR command before ECHO", "TEXT command", "STYLE command", "Not possible"], "correct": 0, "points": 2},
            {"id": 4, "question": "How to detect if current year is a leap year in batch?", "options": ["Check divisibility with SET /A", "LEAP command", "DATE /LEAP", "Not possible"], "correct": 0, "points": 2},
            {"id": 5, "question": "What does creating a festive batch file teach overall?", "options": ["Applies all learned concepts", "Only ECHO needed", "Only DATE needed", "Only COLOR needed"], "correct": 0, "points": 2},
        ],
        "total_points": 10,
        "pass_percentage": 70
    },
]
