from datetime import datetime

EXAM_SETS = [
    {
        'set_number': 1,
        'title': 'Paper Set 1 — Basics & Getting Started',
        'description': 'Covers videos 1-6: Opening URLs, apps, files, Notepad++ setup',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 1,
                'type': 'written',
                'marks': 20,
                'question': 'Write a complete batch script that opens Google Chrome and navigates to "https://www.google.com" in normal mode. Then explain what each line of your script does.',
                'topics': ['Open URL', 'start command', 'basic batch']
            },
            {
                'question_number': 2,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that opens a URL in incognito/private mode. Explain the difference between the command for normal mode vs incognito mode and why the --incognito flag is needed.',
                'topics': ['incognito mode', 'Chrome flags']
            },
            {
                'question_number': 3,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that opens Notepad.exe and simultaneously opens a file named "notes.txt" located at C:\\Users\\Documents\\. Explain how the "start" command works differently from just calling the executable directly.',
                'topics': ['start command', 'open application', 'open file']
            },
            {
                'question_number': 4,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that opens an image file named "photo.jpg" located in the current directory using the default image viewer. What happens if the file does not exist? How would you handle that error using IF EXIST?',
                'topics': ['open file', 'error handling', 'IF EXIST']
            },
            {
                'question_number': 5,
                'marks': 20,
                'type': 'written',
                'question': 'Explain step-by-step how to set up Notepad++ for batch script development. List at least 3 features of Notepad++ that help with writing batch scripts (syntax highlighting, auto-completion, macros, etc.) and how each helps.',
                'topics': ['Notepad++', 'IDE setup', 'batch development']
            }
        ],
        'created_at': datetime.utcnow()
    },
    {
        'set_number': 2,
        'title': 'Paper Set 2 — Variables & User Input',
        'description': 'Covers videos 7-9: User input, variables, Yes/No prompts, arithmetic',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 6,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that asks the user for their name using the SET /P command, stores it in a variable, and then displays a greeting message like "Hello, [name]! Welcome to Batch Scripting." Explain the /P switch.',
                'topics': ['SET /P', 'user input', 'variables']
            },
            {
                'question_number': 7,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that asks the user a Yes/No question: "Are you ready to learn batch scripting? (Y/N)". If the user enters Y, display "Great! Let\'s start". If N, display "Okay, come back when you\'re ready". If neither, display "Invalid input". Use the IF /I command for case-insensitive comparison.',
                'topics': ['Yes/No input', 'IF /I', 'conditional logic']
            },
            {
                'question_number': 8,
                'marks': 20,
                'type': 'written',
                'question': 'Explain the difference between %variable% and !variable! in batch scripting. When would you need to use SetLocal EnableDelayedExpansion? Write a code example that demonstrates the problem that occurs without it inside a loop.',
                'topics': ['variables', 'delayed expansion', 'SetLocal']
            },
            {
                'question_number': 9,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that asks the user for two numbers, adds them using SET /A arithmetic, and displays the result. Explain how batch handles arithmetic operations and what limitations exist (no floating point, 32-bit integer limit, etc.).',
                'topics': ['SET /A', 'arithmetic', 'math operations']
            },
            {
                'question_number': 10,
                'marks': 20,
                'type': 'written',
                'question': 'What is the difference between %0, %1, %2, %* in batch scripting? Write a batch script that accepts a filename as a command-line argument and displays "Processing file: [filename]". Explain how the SHIFT command works with parameters and why it\'s useful.',
                'topics': ['command line args', 'SHIFT', '%0 %1 %2 %*']
            }
        ],
        'created_at': datetime.utcnow()
    },
    {
        'set_number': 3,
        'title': 'Paper Set 3 — File & Directory Operations',
        'description': 'Covers videos 9-13: mkdir, move, copy, FindStr, renaming, loops',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 11,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that creates the following directory structure using the MKDIR command:\n    Projects\\BatchScripts\\Basics\n    Projects\\BatchScripts\\Advanced\n    Projects\\Documents\nThen display what was created using the TREE command if available, or DIR otherwise.',
                'topics': ['MKDIR', 'directory structure', 'TREE command']
            },
            {
                'question_number': 12,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that moves all .txt files from the current directory into a folder named "TextFiles". If the folder doesn\'t exist, create it first. Explain the MOVE command and its limitations with wildcards.',
                'topics': ['MOVE', 'file operations', 'wildcards']
            },
            {
                'question_number': 13,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that copies all .jpg files from C:\\Photos to D:\\Backup\\Photos, but only files modified in the last 7 days. Use the XCOPY or ROBOCOPY command with appropriate switches. Explain what each switch (/D, /E, /S, etc.) does.',
                'topics': ['XCOPY', 'ROBOCOPY', 'file backup', 'switches']
            },
            {
                'question_number': 14,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that uses the FINDSTR command to search for the word "ERROR" inside all .log files in the current directory. Display only the lines that contain "ERROR" along with the filename. Explain the /N and /I and /M switches of FINDSTR.',
                'topics': ['FINDSTR', 'search files', 'log parsing']
            },
            {
                'question_number': 15,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that loops through all files in the current directory that have a .csv extension and renames them by appending the current date to the filename (format: filename_YYYYMMDD.csv). Use a FOR loop and string manipulation (%date:~10,4%).',
                'topics': ['FOR loop', 'rename files', 'date manipulation', 'string extraction']
            }
        ],
        'created_at': datetime.utcnow()
    },
    {
        'set_number': 4,
        'title': 'Paper Set 4 — Loops (FOR, FOR /D, FOR /L, FOR /F, FOR /R)',
        'description': 'Covers videos 10-11, 21-22, 29: All FOR loop variants, tokens, delims',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 16,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script using a FOR /D loop that lists all subdirectories inside C:\\Users, displaying only the folder name (not full path). Explain what /D does differently from a normal FOR loop and when you would use each.',
                'topics': ['FOR /D', 'directory loop', 'subdirectories']
            },
            {
                'question_number': 17,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script using FOR /L that prints numbers from 1 to 100, but only prints numbers divisible by 5. Explain the complete syntax of FOR /L: FOR /L %%var IN (start, step, end) and what each parameter means.',
                'topics': ['FOR /L', 'numeric loop', 'modulo arithmetic']
            },
            {
                'question_number': 18,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script using FOR /F with tokens and delims that reads a CSV file named "data.csv" with the format:\n    Name,Age,City\n    Rakesh,28,Mumbai\n    Priya,25,Delhi\nand displays only the Name and City columns (skip the header row). Explain what "tokens=1,3 delims=," does.',
                'topics': ['FOR /F', 'tokens', 'delims', 'CSV parsing']
            },
            {
                'question_number': 19,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that uses a FOR /R loop to recursively find all files named "config.ini" starting from C:\\Apps and display their full paths. Explain the difference between FOR and FOR /R and the use of %%f vs %%i as variables.',
                'topics': ['FOR /R', 'recursive search', 'file find']
            },
            {
                'question_number': 20,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that loops through all .txt files in the current directory and for each file, counts the number of lines it contains using FIND /C /V "". Display the filename and line count for each file. Explain what FIND /C and /V "" do.',
                'topics': ['FIND', 'line count', 'FOR loop with commands']
            }
        ],
        'created_at': datetime.utcnow()
    },
    {
        'set_number': 5,
        'title': 'Paper Set 5 — Arrays & Delayed Expansion',
        'description': 'Covers videos 16, 24-27, 37-38: Arrays, delayed expansion, Fibonacci',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 21,
                'marks': 20,
                'type': 'written',
                'question': 'How do you simulate arrays in batch scripting? Write a batch script that creates an array of 5 fruits: "Apple", "Banana", "Cherry", "Date", "Elderberry" and displays each fruit on a separate line using a loop. Explain the naming convention for array indices.',
                'topics': ['arrays', 'loops', 'indexing']
            },
            {
                'question_number': 22,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that loops through an array of numbers (1 to 10) and inside the loop, calculates the square of each number using SET /A. Explain why SetLocal EnableDelayedExpansion is necessary for this to work inside the loop.',
                'topics': ['delayed expansion', 'arithmetic in loops', 'arrays']
            },
            {
                'question_number': 23,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that finds the length of an array (how many elements it contains). The array is:\n    set subjects[0]=Maths\n    set subjects[1]=Science\n    set subjects[2]=English\nYour script should output: "Array length: 3"',
                'topics': ['array length', 'counter loop', 'IF defined']
            },
            {
                'question_number': 24,
                'marks': 20,
                'type': 'written',
                'question': 'Explain in detail what happens if you run this code WITHOUT SetLocal EnableDelayedExpansion:\n    set count=0\n    for %%i in (10 20 30) do (\n        set count=%%i\n        echo %count%\n    )\nWhat will it actually print and why? Then write the corrected version that works as intended.',
                'topics': ['variable expansion', 'loop scope', 'debugging']
            },
            {
                'question_number': 25,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that creates a 2D array simulation (3 rows x 3 columns) storing multiplication table values for numbers 1-3. Use nested FOR loops to fill and display the array in a grid format. Explain the row*col+col indexing pattern.',
                'topics': ['2D array', 'nested loops', 'multiplication table']
            }
        ],
        'created_at': datetime.utcnow()
    },
    {
        'set_number': 6,
        'title': 'Paper Set 6 — Process Management & System Commands',
        'description': 'Covers videos 14-15, 31, 44: Taskkill, timeout, ping, ERRORLEVEL',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 26,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that kills all instances of notepad.exe running on the system. First check if any notepad processes exist using TASKLIST, and only kill if found. Use TASKKILL command. Explain the /F and /IM switches in detail.',
                'topics': ['TASKKILL', 'TASKLIST', 'process management']
            },
            {
                'question_number': 27,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that starts a program (e.g., calculator.exe) and automatically kills it after 30 seconds. Use the TIMEOUT or PING command for the delay. Explain the difference between TIMEOUT /T and using PING -n for delays.',
                'topics': ['TIMEOUT', 'PING delay', 'process life cycle']
            },
            {
                'question_number': 28,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that continuously pings google.com 4 times and based on the response:\n- If all 4 successful: display "Internet: Connected"\n- If any fail: display "Internet: Unstable"\n- If all fail: display "Internet: Disconnected"\nUse ERRORLEVEL to check the result of PING after each attempt.',
                'topics': ['PING', 'ERRORLEVEL', 'network check', 'internet status']
            },
            {
                'question_number': 29,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that does the following:\n1. Check if a process named "chrome.exe" is running using TASKLIST\n2. If yes, ask the user "Chrome is running. Kill it? (Y/N)"\n3. If Y, kill Chrome and display "Chrome terminated"\n4. If N, display "Chrome left running"\nUse FIND with TASKLIST to check for the process.',
                'topics': ['TASKLIST', 'FIND', 'process check', 'conditional kill']
            },
            {
                'question_number': 30,
                'marks': 20,
                'type': 'written',
                'question': 'Explain the concept of ERRORLEVEL in batch scripting. Write a batch script that runs three different commands (DIR, FIND, PING) and after each one, checks ERRORLEVEL and displays:\n- "Success" if ERRORLEVEL is 0\n- "Warning" if ERRORLEVEL is 1\n- "Error" if ERRORLEVEL is 2 or higher\nUse IF ERRORLEVEL syntax.',
                'topics': ['ERRORLEVEL', 'return codes', 'command status']
            }
        ],
        'created_at': datetime.utcnow()
    },
    {
        'set_number': 7,
        'title': 'Paper Set 7 — Date, Time & Text Processing',
        'description': 'Covers videos 17-20, 45: Date/time, month name, whitespace, IPCONFIG',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 31,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that fetches the current system date and time using %DATE% and %TIME% variables. Display the output in format:\n    "Today\'s date: DD/MM/YYYY"\n    "Current time: HH:MM:SS"\nExplain what shortcuts like %date:~10,4% mean using the ~start,length syntax.',
                'topics': ['date', 'time', 'string extraction', 'formatting']
            },
            {
                'question_number': 32,
                'marks': 20,
                'type': 'written',
                'question': 'The default date format in Windows is typically "Day DD/MM/YYYY". Write a batch script that extracts and rearranges the date components to output:\n    "Year: YYYY"\n    "Month: MM"\n    "Day: DD"\nThen combine them to create a filename: backup_YYYYMMDD.zip using string concatenation.',
                'topics': ['date parsing', 'string manipulation', 'filename generation']
            },
            {
                'question_number': 33,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that extracts the month name from a date. For example, if %DATE% returns "Mon 21/06/2026", the script should output "June". Use IF statements to map the month number (01-12) to month name (January-December).',
                'topics': ['month name', 'IF mapping', 'date parsing']
            },
            {
                'question_number': 34,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that removes trailing whitespace from each line in a text file named "input.txt" and saves the cleaned result to "output.txt". Explain why trailing whitespace is a common problem in log files and how batch handles (or doesn\'t handle) whitespace.',
                'topics': ['whitespace trim', 'text processing', 'FOR /F']
            },
            {
                'question_number': 35,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that gets the IP address of the current machine using the IPCONFIG command, parses the output using FINDSTR to extract only the IPv4 address, and displays it. Explain the FOR /F loop with "skip=..." and "tokens=..." to parse the IPCONFIG output.',
                'topics': ['IPCONFIG', 'FINDSTR', 'IP address parsing', 'network config']
            }
        ],
        'created_at': datetime.utcnow()
    },
    {
        'set_number': 8,
        'title': 'Paper Set 8 — Advanced Tokens, Delims & Search',
        'description': 'Covers videos 29-30, 40, 42: Tokens/Delims, Fibonacci, folder exists, FINDSTR advanced',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 36,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script using FOR /F that reads a file called "employees.txt" with content:\n    John,Manager,50000\n    Sarah,Developer,40000\n    Mike,Designer,35000\nUse "tokens=1,3 delims=," to extract and display only the name and salary. Explain each part of the FOR /F syntax in detail.',
                'topics': ['FOR /F tokens', 'delims', 'file parsing']
            },
            {
                'question_number': 37,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that prints the Fibonacci series up to the 10th term (0, 1, 1, 2, 3, 5, 8, 13, 21, 34). Use SET /A for arithmetic and a FOR /L loop. Explain how batch handles large numbers in arithmetic and the 32-bit signed integer limit.',
                'topics': ['Fibonacci', 'arithmetic loop', 'SET /A']
            },
            {
                'question_number': 38,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that checks if a folder named "Backup" exists in C:\\. If it exists, display "Backup folder found at C:\\Backup". If not, create it and display "Backup folder created". Explain IF EXIST with directories and the /I switch for IF comparisons.',
                'topics': ['IF EXIST', 'folder check', 'conditional creation']
            },
            {
                'question_number': 39,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that copies a file named "my notes.txt" (the filename has spaces) from the current directory to a folder named "My Documents". Explain the critical importance of quoting filenames with spaces and what happens if you forget the quotes. Show correct and incorrect syntax.',
                'topics': ['spaces in filenames', 'quoting', 'COPY command']
            },
            {
                'question_number': 40,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script using FINDSTR that searches for two different patterns in a log file: "ERROR" and "WARNING". Display matching lines with a prefix:\n    [ERROR] line content\n    [WARNING] line content\nExplain the differences between FINDSTR and FIND commands (regex support, multiple patterns, /R switch).',
                'topics': ['FINDSTR', 'multiple patterns', 'FIND vs FINDSTR', 'regex']
            }
        ],
        'created_at': datetime.utcnow()
    },
    {
        'set_number': 9,
        'title': 'Paper Set 9 — Excel, Cool Tricks & Automation',
        'description': 'Covers videos 11-12, 32, 41-43: Excel writing, cool tricks, menu systems, audit logs',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 41,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that loops through all .txt files in a folder and writes their filenames and sizes into a CSV file named "filelist.csv" in format:\n    filename,size_bytes\n    file1.txt,1024\n    file2.txt,2048\nUse %~z in FOR loop to get file size. Explain how %~ modifiers work (%~f, %~d, %~p, %~n, %~x, %~z, %~a, %~t).',
                'topics': ['CSV output', '%~z file size', 'FOR modifiers', 'file attributes']
            },
            {
                'question_number': 42,
                'marks': 20,
                'type': 'written',
                'question': 'Write 3 different "cool trick" batch scripts:\na) A script that makes the command prompt title scroll with changing text using TITLE\nb) A script that changes console colors randomly using COLOR\nc) A script that creates a text-based digital clock that refreshes every second using CLS and a loop\nExplain what each command does.',
                'topics': ['TITLE', 'COLOR', 'CLS', 'cool tricks', 'loops']
            },
            {
                'question_number': 43,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that creates a simple text-based menu system:\n    ===== MENU =====\n    1. Run Notepad\n    2. Open Calculator\n    3. Show Date\n    4. Exit\n    Enter your choice:\nUse the CHOICE command to accept single-key input and IF ERRORLEVEL to handle each option. Explain how CHOICE differs from SET /P for input.',
                'topics': ['CHOICE', 'menu system', 'IF ERRORLEVEL', 'user interface']
            },
            {
                'question_number': 44,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that logs all user activity to a log file named "audit.log". Each entry should include:\n    [YYYY-MM-DD HH:MM:SS] User ran: [command name]\nAlso add a feature to display the last 10 log entries. Use ECHO and redirection (>>) for logging and TYPE for display.',
                'topics': ['logging', 'redirection', 'date formatting', 'audit trail']
            },
            {
                'question_number': 45,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that creates a batch file generator. The script should:\na) Ask the user for a script name\nb) Ask what the script should do (open URL, open app, create folder)\nc) Generate a .bat file with the appropriate commands using ECHO and redirection (>)\nd) Display "Script generated: [name].bat"\nThis tests understanding of ECHO, redirection, and dynamic file generation.',
                'topics': ['file generation', 'ECHO', 'redirection >', 'dynamic scripts']
            }
        ],
        'created_at': datetime.utcnow()
    },
    {
        'set_number': 10,
        'title': 'Paper Set 10 — Integration & Real-World Scenarios',
        'description': 'Covers videos 44-46: UiPath integration, backup, file monitoring, Task Scheduler, system health',
        'time_limit': 60,
        'pass_percentage': 70,
        'questions': [
            {
                'question_number': 46,
                'marks': 20,
                'type': 'written',
                'question': 'Explain how batch scripts can be integrated with UiPath or other RPA tools for automation. Write a batch script that UiPath could call to prepare a data file before processing:\n- Create a folder named "UiPath_Data"\n- Copy the latest CSV from C:\\Exports to it\n- Rename the file with timestamp prefix\n- Output "Ready for UiPath processing"',
                'topics': ['UiPath', 'RPA integration', 'file prep', 'automation pipeline']
            },
            {
                'question_number': 47,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that automatically backs up all .docx files from the Documents folder to D:\\Backup, but only files modified today. Add features to:\n- Create a dated subfolder (Backup_YYYYMMDD)\n- Log all copied files to backup_log.txt\n- Display total files backed up and total size\nUse ROBOCOPY or XCOPY with appropriate switches.',
                'topics': ['backup script', 'dated folders', 'ROBOCOPY', 'logging']
            },
            {
                'question_number': 48,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script that monitors a folder for new files and processes them automatically. The script should:\na) Loop continuously using :label and GOTO\nb) Check for new .csv files every 5 seconds using TIMEOUT\nc) If a new file is found, move it to a "Processing" folder\nd) Simulate processing (echo "Processing [file]...")\ne) Move processed file to "Completed" folder\nExplain the infinite loop pattern and how to break out of it.',
                'topics': ['file monitoring', 'infinite loop', 'GOTO', 'TIMEOUT']
            },
            {
                'question_number': 49,
                'marks': 20,
                'type': 'written',
                'question': 'Write a batch script designed to be scheduled via Windows Task Scheduler daily at 9 AM. The script should:\na) Check internet connectivity (ping 8.8.8.8)\nb) If connected, download a file from a URL using bitsadmin or curl\nd) If disconnected, log "No internet connection" and retry every 30 minutes up to 3 times\ne) Send a desktop notification on completion using the MSG command\nExplain how you would set this up in Task Scheduler.',
                'topics': ['Task Scheduler', 'bitsadmin', 'retry logic', 'notification']
            },
            {
                'question_number': 50,
                'marks': 20,
                'type': 'written',
                'question': 'FINAL COMPREHENSIVE QUESTION: Design a complete "System Health Checker" batch script that should:\na) Check available disk space on C: drive (use dir or wmic)\nb) Check if Windows Defender is running (sc query)\nc) Check if system uptime is more than 24 hours (net statistics workstation)\nd) Check network connectivity (ping)\ne) Generate a summary report file named "health_report.txt"\nf) If any check fails, display WARNING with details\nIf all pass, display "SYSTEM HEALTHY"\nBe thorough and explain each section of your script.',
                'topics': ['system health', 'disk space', 'service check', 'uptime', 'reporting']
            }
        ],
        'created_at': datetime.utcnow()
    }
]
