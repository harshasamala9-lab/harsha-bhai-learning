"""
Seed 46 Batch Script lessons with real YouTube video IDs from Automate With Rakesh playlist.
Run: python seed_data.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app import app, mongo
from datetime import datetime
from models import Course, Lesson

BATCH_LESSONS = [
    {"order": 1, "title": "Batch Command to Open URL | Your First Batch Scripting", "module": "module_1", "module_title": "Getting Started", "module_order": 1,
     "youtube_id": "W4LIoLgVdbA", "youtube_url": "https://www.youtube.com/watch?v=W4LIoLgVdbA",
     "duration_sec": 1242, "duration": "20:42",
     "description": "A batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scripting language is a programming language that is created to interpret and ex"},
    {"order": 2, "title": "Batch Command to Open URL Incognito or in Private Mode", "module": "module_1", "module_title": "Getting Started", "module_order": 1,
     "youtube_id": "8EIbxsZJvPc", "youtube_url": "https://www.youtube.com/watch?v=8EIbxsZJvPc",
     "duration_sec": 426, "duration": "7:06",
     "description": "A batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scripting language is a programming language that is created to interpret and ex"},
    {"order": 3, "title": "Batch Script to Open Application", "module": "module_1", "module_title": "Getting Started", "module_order": 1,
     "youtube_id": "YPgULdqcf3o", "youtube_url": "https://www.youtube.com/watch?v=YPgULdqcf3o",
     "duration_sec": 306, "duration": "5:06",
     "description": "Learn Batch Script to Open Application or to run application.\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scripting languag"},
    {"order": 4, "title": "Batch Script to Open File", "module": "module_1", "module_title": "Getting Started", "module_order": 1,
     "youtube_id": "BXrtTtoBJYA", "youtube_url": "https://www.youtube.com/watch?v=BXrtTtoBJYA",
     "duration_sec": 502, "duration": "8:22",
     "description": "Learn the Batch Script or Batch Command to Open File.\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scripting language is a p"},
    {"order": 5, "title": "Batch Script to Move File", "module": "module_1", "module_title": "Getting Started", "module_order": 1,
     "youtube_id": "Rz-BkTPT_5Y", "youtube_url": "https://www.youtube.com/watch?v=Rz-BkTPT_5Y",
     "duration_sec": 397, "duration": "6:37",
     "description": "Learn the Batch Script  or Batch Command to Move File from One Folder to Other Folder.\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine t"},
    {"order": 6, "title": "Notepad++ for Windows 10", "module": "module_1", "module_title": "Getting Started", "module_order": 1,
     "youtube_id": "6OxQ_pWiglI", "youtube_url": "https://www.youtube.com/watch?v=6OxQ_pWiglI",
     "duration_sec": 184, "duration": "3:04",
     "description": "Learn to download and install Notepad++ for windows 10\n\nImportant Links:\n\ud83d\udd25 Visit Channel    : https://www.youtube.com/c/AutomatewithRakesh\n\ud83d\udd25 To Subscribe    : https://bit.ly/3J6b48k\n\ud83d\udd25 Python Videos  :"},
    {"order": 7, "title": "Batch Script For User Input in Variable", "module": "module_2", "module_title": "Variables & User Input", "module_order": 2,
     "youtube_id": "vowlGmA1u8U", "youtube_url": "https://www.youtube.com/watch?v=vowlGmA1u8U",
     "duration_sec": 385, "duration": "6:25",
     "description": "Learn tp design batch script or batch file to automate user input or to get user input in a variable.\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps aut"},
    {"order": 8, "title": "Batch Script For User Input Yes or No", "module": "module_2", "module_title": "Variables & User Input", "module_order": 2,
     "youtube_id": "4TT5MhurtgM", "youtube_url": "https://www.youtube.com/watch?v=4TT5MhurtgM",
     "duration_sec": 869, "duration": "14:29",
     "description": "Learn to design a batch script for User Input with Yes or No options to choose from.\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tas"},
    {"order": 9, "title": "Batch Script with mkdir", "module": "module_2", "module_title": "Variables & User Input", "module_order": 2,
     "youtube_id": "j1qtrJ9-yFE", "youtube_url": "https://www.youtube.com/watch?v=j1qtrJ9-yFE",
     "duration_sec": 484, "duration": "8:04",
     "description": "Learn to design a batch script for mkdir. The mkdir to create folder!\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scripting"},
    {"order": 10, "title": "Batch File to Loop Through Files", "module": "module_3", "module_title": "File Operations & Loops", "module_order": 3,
     "youtube_id": "rbl9dL3LpEQ", "youtube_url": "https://www.youtube.com/watch?v=rbl9dL3LpEQ",
     "duration_sec": 503, "duration": "8:23",
     "description": "Learn to design batch file to loop through files. This batch command will loop through files in a given folder and shows you the files names.\n\nA batch file is a script file that stores commands to be "},
    {"order": 11, "title": "Batch File Loop Through Files and Write to Excel", "module": "module_3", "module_title": "File Operations & Loops", "module_order": 3,
     "youtube_id": "b5fvHDQ8I4Y", "youtube_url": "https://www.youtube.com/watch?v=b5fvHDQ8I4Y",
     "duration_sec": 180, "duration": "3:00",
     "description": "Learn to design a Batch File Loop Through Files and Write to Excel. Check this interesting example.\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps autom"},
    {"order": 12, "title": "Command Prompt Batch Script Cool Tricks", "module": "module_3", "module_title": "File Operations & Loops", "module_order": 3,
     "youtube_id": "vqJh-ev24ww", "youtube_url": "https://www.youtube.com/watch?v=vqJh-ev24ww",
     "duration_sec": 432, "duration": "7:12",
     "description": "Learn the Command Prompt Batch Script Cool Tricks quickly from this video.\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scrip"},
    {"order": 13, "title": "Batch Script Command FindStr", "module": "module_3", "module_title": "File Operations & Loops", "module_order": 3,
     "youtube_id": "gNbuia_VAv0", "youtube_url": "https://www.youtube.com/watch?v=gNbuia_VAv0",
     "duration_sec": 339, "duration": "5:39",
     "description": "Batch Script Command FindStr to find a data from computer files. As per the input provided it searches for all files to check if the string is available or not!\n\nA batch file is a script file that sto"},
    {"order": 14, "title": "Batch Script to Kill Process", "module": "module_3", "module_title": "File Operations & Loops", "module_order": 3,
     "youtube_id": "GT8pU6XqAPI", "youtube_url": "https://www.youtube.com/watch?v=GT8pU6XqAPI",
     "duration_sec": 503, "duration": "8:23",
     "description": "Learn to create a batch script that kill process.\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scripting language is a progr"},
    {"order": 15, "title": "Batch Script to Kill Process After Time", "module": "module_3", "module_title": "File Operations & Loops", "module_order": 3,
     "youtube_id": "we69loAE2Fo", "youtube_url": "https://www.youtube.com/watch?v=we69loAE2Fo",
     "duration_sec": 371, "duration": "6:11",
     "description": "Learn to design the batch script which will kill process after some time. We will learn around the timeout command and some of it's important parameters!\n\nA batch file is a script file that stores com"},
    {"order": 16, "title": "Batch Script Arrays | Batch Script Tutorial", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "FU-3mH0rfmg", "youtube_url": "https://www.youtube.com/watch?v=FU-3mH0rfmg",
     "duration_sec": 487, "duration": "8:07",
     "description": "In this batch script tutorial we will learn the batch script arrays designing. We will see using the batch script arrays how to implement a user story.\n\nA batch file is a script file that stores comma"},
    {"order": 17, "title": "How to Fetch the Date and Time using Batch Script", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "0AuVpG8qZE4", "youtube_url": "https://www.youtube.com/watch?v=0AuVpG8qZE4",
     "duration_sec": 262, "duration": "4:22",
     "description": "Learn to fetch date and time using batch script!\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scripting language is a progra"},
    {"order": 18, "title": "How to Change the Date Format in Batch File", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "4twhEwoEUW0", "youtube_url": "https://www.youtube.com/watch?v=4twhEwoEUW0",
     "duration_sec": 823, "duration": "13:43",
     "description": "Batch File Date Format Change is one of the important area we have to learn. Utilize this video for change date format in batch script.\n\nA batch file is a script file that stores commands to be execut"},
    {"order": 19, "title": "How to Get Month Name from Date in Batch file", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "cD-7rwdnlew", "youtube_url": "https://www.youtube.com/watch?v=cD-7rwdnlew",
     "duration_sec": 283, "duration": "4:43",
     "description": "How to Get Month Name from Date in Batch file! In this Batch Script tutorial we will use simple tricks to get the month name from the date!\n \nA batch file is a script file that stores commands to be e"},
    {"order": 20, "title": "Batch Remove Trailing Whitespace in a Text", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "uonxkKqhXWM", "youtube_url": "https://www.youtube.com/watch?v=uonxkKqhXWM",
     "duration_sec": 257, "duration": "4:17",
     "description": "Learn to remove whitespace in a text using batch script. A word could contain leading spaces we will learn how to script and trim the white space!\n\nA batch file is a script file that stores commands t"},
    {"order": 21, "title": "How to Create Filename with Date Time in Windows Batch Script", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "1GUCJKmJuAo", "youtube_url": "https://www.youtube.com/watch?v=1GUCJKmJuAo",
     "duration_sec": 565, "duration": "9:25",
     "description": "We learn to create file with date and time in batch script. Wewill learn few batch script commands to  which will help us to create file name with date and time.\n\nA batch file is a script file that st"},
    {"order": 22, "title": "How to Call Batch File from a Batch File", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "TNpcxnEtrws", "youtube_url": "https://www.youtube.com/watch?v=TNpcxnEtrws",
     "duration_sec": 464, "duration": "7:44",
     "description": "In this video learn to call batch file or invoke batch file from a batch file.\nWe are going to see  call command along with parameters usage with example.\n\nA batch file is a script file that stores co"},
    {"order": 23, "title": "Batch Script to Delete Files in a Folder", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "WJclVGet6WU", "youtube_url": "https://www.youtube.com/watch?v=WJclVGet6WU",
     "duration_sec": 758, "duration": "12:38",
     "description": "Learn the batch script to delete files from a folder. In this batch script we will learn parameters of del command to delete file or files from a specific folder!\n\nA batch file is a script file that s"},
    {"order": 24, "title": "Batch File to Collect System Information", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "z_N1Sek16mE", "youtube_url": "https://www.youtube.com/watch?v=z_N1Sek16mE",
     "duration_sec": 468, "duration": "7:48",
     "description": "In this video you will learn to create system information such as computer name, os name, total memory size etc in batch script.\n\nA batch file is a script file that stores commands to be executed in a"},
    {"order": 25, "title": "Batch Script to Print Even Numbers", "module": "module_4", "module_title": "Arrays & Advanced Concepts", "module_order": 4,
     "youtube_id": "Y5qz_Hz3lEU", "youtube_url": "https://www.youtube.com/watch?v=Y5qz_Hz3lEU",
     "duration_sec": 303, "duration": "5:03",
     "description": "In this batch script tutorial we will learn how to print the even or odd numbers from a range using batch commands.\n\nA batch file is a script file that stores commands to be executed in a serial order"},
    {"order": 26, "title": "How to Sum or Add Numbers using Batch Script", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "h42T6KeHYaI", "youtube_url": "https://www.youtube.com/watch?v=h42T6KeHYaI",
     "duration_sec": 214, "duration": "3:34",
     "description": "In this video you will learn how to sum or add numbers using batch script. Sum of two numbers in batch script with syntax.\n\nA batch file is a script file that stores commands to be executed in a seria"},
    {"order": 27, "title": "Keep Command Prompt Open After Batch", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "zZRDGJn4Q3U", "youtube_url": "https://www.youtube.com/watch?v=zZRDGJn4Q3U",
     "duration_sec": 191, "duration": "3:11",
     "description": "I\u2019m sure everyone who has worked with the Windows command line has had the problem of wanting to keep the command line open after the batch file finishes executing. By default, when a batch file finis"},
    {"order": 28, "title": "Windows Batch File Counter Increment", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "MosWCWHDNFY", "youtube_url": "https://www.youtube.com/watch?v=MosWCWHDNFY",
     "duration_sec": 377, "duration": "6:17",
     "description": "In this video you will learn how to increment counter in batch script. We will see batch file increment thevariable by 1. Check this batch script tutoria\n\nA batch file is a script file that stores com"},
    {"order": 29, "title": "Errorlevel in Batch Script", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "A33KeXg8OcY", "youtube_url": "https://www.youtube.com/watch?v=A33KeXg8OcY",
     "duration_sec": 609, "duration": "10:09",
     "description": "In this video you will learn what is errorlevel in batch script, how to check for errorlevel command in batch script with examples.\n\nA batch file is a script file that stores commands to be executed i"},
    {"order": 30, "title": "Batch Script Comment Line | Comment Out Multiple Lines", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "YJ8V70FfwYQ", "youtube_url": "https://www.youtube.com/watch?v=YJ8V70FfwYQ",
     "duration_sec": 252, "duration": "4:12",
     "description": "In this video you will learn how to Comment Line in Batch Script. If you would like to comment out multiple lines or comment block, this video will help you.\n\nA batch file is a script file that stores"},
    {"order": 31, "title": "How to Backup Files Using For Loop in Batch File", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "hXpv8ghORdc", "youtube_url": "https://www.youtube.com/watch?v=hXpv8ghORdc",
     "duration_sec": 449, "duration": "7:29",
     "description": "In this video we will learn how to take batch file backup. For the batch file backup we are going to use a for loop. Let's watch this video for detailed understanding.\n\nA batch file is a script file t"},
    {"order": 32, "title": "How to Backup Files in Folder and Sub Folder Using For Loop", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "a07dKCK_x7Y", "youtube_url": "https://www.youtube.com/watch?v=a07dKCK_x7Y",
     "duration_sec": 500, "duration": "8:20",
     "description": "In this video we will learn how to work on batch file for backup. For the batch file backup we are going to use a for loop. Let's watch this video for detailed understanding. This script can take back"},
    {"order": 33, "title": "Batch Script If Folder Exists | For /D Switch", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "6VBlzOxWy8w", "youtube_url": "https://www.youtube.com/watch?v=6VBlzOxWy8w",
     "duration_sec": 244, "duration": "4:04",
     "description": "In this video we will learn to check using Bactch Script if the Folder Exists in Directory. To find folder names we will use for Loop /D switch along with /R Switch.\n\nA batch file is a script file tha"},
    {"order": 34, "title": "Introduction to For /L Switch in Batch Script", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "RWRZwBWaxvA", "youtube_url": "https://www.youtube.com/watch?v=RWRZwBWaxvA",
     "duration_sec": 319, "duration": "5:19",
     "description": "Learn how the For /L Switch works in batch script. With simple and easy examples lets understand how the For loop with /L switch works.\n\nA batch file is a script file that stores commands to be execut"},
    {"order": 35, "title": "Setlocal Enabledelayedexpansion Explained", "module": "module_5", "module_title": "Advanced Batch Techniques", "module_order": 5,
     "youtube_id": "7Zb3salCmpc", "youtube_url": "https://www.youtube.com/watch?v=7Zb3salCmpc",
     "duration_sec": 344, "duration": "5:44",
     "description": "In this video we will cover what is setlocal enabledelayedexpansion and how to use this in batch script. Check this batch script tutorial for clear understanding.\n\nA batch file is a script file that s"},
    {"order": 36, "title": "How to Print Fibonacci Series in Batch Script", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "agGe1CqAifg", "youtube_url": "https://www.youtube.com/watch?v=agGe1CqAifg",
     "duration_sec": 469, "duration": "7:49",
     "description": "Watch this video to print Fibonacci Series in Batch Script. To print fibonacci series I will teach a simple logics to get the output in windows command prompt.\n\nA batch file is a script file that stor"},
    {"order": 37, "title": "Batch Script Loop Through Array", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "w_5yIlWl9J8", "youtube_url": "https://www.youtube.com/watch?v=w_5yIlWl9J8",
     "duration_sec": 437, "duration": "7:17",
     "description": "In this video we will learn how to define array in batch script and how to loop through an array in batch script.\n\nA batch file is a script file that stores commands to be executed in a serial order. "},
    {"order": 38, "title": "How do you check the length of an array", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "EN9SMopERZo", "youtube_url": "https://www.youtube.com/watch?v=EN9SMopERZo",
     "duration_sec": 366, "duration": "6:06",
     "description": "In this video we are going to learn how to check length of an array. We will define an array and understand its scope in this batch script video and create a logic to find the length of the array.\n\nA "},
    {"order": 39, "title": "Batch Script to Copy File Name with a Space", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "57k05T7XdQE", "youtube_url": "https://www.youtube.com/watch?v=57k05T7XdQE",
     "duration_sec": 588, "duration": "9:48",
     "description": "Learn the Batch Script or Batch Command to copy file name with space in it's name.\n\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine task"},
    {"order": 40, "title": "Windows Batch Script Tokens Delims", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "W0NPXhMLgNQ", "youtube_url": "https://www.youtube.com/watch?v=W0NPXhMLgNQ",
     "duration_sec": 517, "duration": "8:37",
     "description": "If you are looking for examples of tokens and delims in batch file, this video will asist you. We will see how to use for /f tokens=* delims= and get detailed understanding of for /f in batch file.\n\nA"},
    {"order": 41, "title": "Batch command for copying files", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "U8ahxSRUnDs", "youtube_url": "https://www.youtube.com/watch?v=U8ahxSRUnDs",
     "duration_sec": 436, "duration": "7:16",
     "description": "In this video we will learn in  batch script to copy specific files from one folder to another. You will see batch file for copying files from one location to another with simple examples.\n\nA batch fi"},
    {"order": 42, "title": "Batch File Find | Find Text in Multiple Files", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "Wk7RGNmuiSU", "youtube_url": "https://www.youtube.com/watch?v=Wk7RGNmuiSU",
     "duration_sec": 736, "duration": "12:16",
     "description": "IN this video we learn about Batch File Find command, we will see how to use find command in batch script and how the batch find can be used to find text in multiple files.\n\nA batch file is a script f"},
    {"order": 43, "title": "Reduce Time in Routine Web Checks Pings", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "xAsBWrumN9U", "youtube_url": "https://www.youtube.com/watch?v=xAsBWrumN9U",
     "duration_sec": 661, "duration": "11:01",
     "description": "In this video create a batch file to ping ip address and log results, batch file if ping successful then will register the output to a text file. \n\nA batch file is a script file that stores commands t"},
    {"order": 44, "title": "Running Batch Script in UiPath", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "e4fSVrR_9kM", "youtube_url": "https://www.youtube.com/watch?v=e4fSVrR_9kM",
     "duration_sec": 413, "duration": "6:53",
     "description": "In this video learn how to Run Batch Script in UiPath.\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scripting language is a "},
    {"order": 45, "title": "Batch Script to Get IP Address", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "xTrsKUy5jSk", "youtube_url": "https://www.youtube.com/watch?v=xTrsKUy5jSk",
     "duration_sec": 180, "duration": "3:00",
     "description": "Learn the Batch Script to Get IP Address with examples.\n\nA batch file is a script file that stores commands to be executed in a serial order. It helps automate routine tasks! A scripting language is a"},
    {"order": 46, "title": "Batch File Happy New Year Printing", "module": "module_6", "module_title": "Real-World Automation", "module_order": 6,
     "youtube_id": "gViwIkvnkQo", "youtube_url": "https://www.youtube.com/watch?v=gViwIkvnkQo",
     "duration_sec": 38, "duration": "0:38",
     "description": "Wish you all Happy New Year 2023! Check this batch script developed which prints Happy new Year and draws!\n\nA batch file is a script file that stores commands to be executed in a serial order. It help"},
]



SHELL_LESSONS = [
    {"order": 1, "title": "Introduction to Shell Scripting", "module": "module_1", "module_title": "Shell Basics", "module_order": 1,
     "youtube_url": "", "duration": "10:00", "description": "What is shell scripting? Setting up Linux/WSL environment."},
    {"order": 2, "title": "Your First Shell Script", "module": "module_1", "module_title": "Shell Basics", "module_order": 1,
     "youtube_url": "", "duration": "8:00", "description": "Hello World, shebang, permissions, and execution."},
    {"order": 3, "title": "Variables in Shell", "module": "module_1", "module_title": "Shell Basics", "module_order": 1,
     "youtube_url": "", "duration": "12:00", "description": "Variables, quoting, environment variables."},
    {"order": 4, "title": "User Input and Arguments", "module": "module_2", "module_title": "Input & Control Flow", "module_order": 2,
     "youtube_url": "", "duration": "10:00", "description": "Reading input, command line arguments ($1, $2, $@)."},
    {"order": 5, "title": "If/Else and Conditionals", "module": "module_2", "module_title": "Input & Control Flow", "module_order": 2,
     "youtube_url": "", "duration": "15:00", "description": "if/elif/else, test command, string and number comparisons."},
    {"order": 6, "title": "Loops in Shell", "module": "module_2", "module_title": "Input & Control Flow", "module_order": 2,
     "youtube_url": "", "duration": "15:00", "description": "for, while, until loops with practical examples."},
    {"order": 7, "title": "Functions in Shell", "module": "module_3", "module_title": "Functions & Scripting", "module_order": 3,
     "youtube_url": "", "duration": "12:00", "description": "Defining functions, return values, local variables."},
    {"order": 8, "title": "Arrays in Shell", "module": "module_3", "module_title": "Functions & Scripting", "module_order": 3,
     "youtube_url": "", "duration": "10:00", "description": "Indexed and associative arrays in bash."},
    {"order": 9, "title": "File Operations", "module": "module_4", "module_title": "File & Text Processing", "module_order": 4,
     "youtube_url": "", "duration": "14:00", "description": "Reading/writing files, file tests, permissions."},
    {"order": 10, "title": "Text Processing with Sed & Awk", "module": "module_4", "module_title": "File & Text Processing", "module_order": 4,
     "youtube_url": "", "duration": "20:00", "description": "Stream editing with sed, text processing with awk."},
    {"order": 11, "title": "Grep and Pattern Matching", "module": "module_4", "module_title": "File & Text Processing", "module_order": 4,
     "youtube_url": "", "duration": "12:00", "description": "Regular expressions, grep, egrep for pattern matching."},
    {"order": 12, "title": "Process Management", "module": "module_5", "module_title": "System Administration", "module_order": 5,
     "youtube_url": "", "duration": "10:00", "description": "Background jobs, kill, ps, process monitoring."},
    {"order": 13, "title": "Cron Jobs and Scheduling", "module": "module_5", "module_title": "System Administration", "module_order": 5,
     "youtube_url": "", "duration": "8:00", "description": "Schedule scripts with cron and at commands."},
    {"order": 14, "title": "Networking Scripts", "module": "module_5", "module_title": "System Administration", "module_order": 5,
     "youtube_url": "", "duration": "12:00", "description": "curl, wget, ssh automation, network checks."},
    {"order": 15, "title": "Final Shell Project", "module": "module_6", "module_title": "Projects", "module_order": 6,
     "youtube_url": "", "duration": "15:00", "description": "Build a complete system monitoring tool."},
]


PYTHON_LESSONS = []  # Will be added when admin defines content

def seed_data():
    with app.app_context():
        print("Seeding database...")

        batch_course = Course.get_by_slug(mongo, 'batch-scripting')
        shell_course = Course.get_by_slug(mongo, 'shell-scripting')
        python_course = Course.get_by_slug(mongo, 'python-programming')

        if batch_course:
            batch_id = str(batch_course['_id'])
            mongo.db.lessons.delete_many({'course_id': batch_id})
            for lesson in BATCH_LESSONS:
                lesson['course_id'] = batch_id
                lesson['course_slug'] = 'batch-scripting'
                lesson['created_at'] = datetime.utcnow()
                mongo.db.lessons.insert_one(lesson)
            mongo.db.courses.update_one({'_id': batch_course['_id']}, {'$set': {'total_lessons': len(BATCH_LESSONS)}})
            print(f"  [OK] Batch Scripting: {len(BATCH_LESSONS)} lessons")

        if shell_course:
            shell_id = str(shell_course['_id'])
            mongo.db.lessons.delete_many({'course_id': shell_id})
            for lesson in SHELL_LESSONS:
                lesson['course_id'] = shell_id
                lesson['course_slug'] = 'shell-scripting'
                lesson['created_at'] = datetime.utcnow()
                mongo.db.lessons.insert_one(lesson)
            mongo.db.courses.update_one({'_id': shell_course['_id']}, {'$set': {'total_lessons': len(SHELL_LESSONS)}})
            print(f"  [OK] Shell Scripting: {len(SHELL_LESSONS)} lessons")

        if python_course:
            mongo.db.lessons.delete_many({'course_id': str(python_course['_id'])})
            mongo.db.courses.update_one({'_id': python_course['_id']}, {'$set': {'total_lessons': 0}})
            print(f"  [OK] Python: waiting for admin to define content")

        print("\n[OK] Database seeded successfully!")
        print(f"  Batch: {len(BATCH_LESSONS)} lessons")
        print(f"  Shell: {len(SHELL_LESSONS)} lessons")

if __name__ == '__main__':
    seed_data()
