import subprocess
import tempfile
import os
import uuid
import time
import threading

_ON_VERCEL = os.environ.get('VERCEL', '') == '1' or os.environ.get('VERCEL_ENV', '') != ''

def execute_code(code, language='batch'):
    if not code or not code.strip():
        return {'output': 'No code provided.', 'error': True}

    if _ON_VERCEL:
        return {
            'output': f'[Code Lab runs locally]\n\nTo execute code, run the app on your local machine.\n\nSubmitted code ({language}):\n---\n{code}\n---',
            'error': False,
            'simulated': True
        }

    if language == 'batch':
        return execute_batch(code)
    elif language == 'shell':
        return execute_shell(code)
    elif language == 'python':
        return execute_python(code)
    else:
        return {'output': f'Unsupported language: {language}', 'error': True}


def execute_batch(code):
    temp_dir = tempfile.mkdtemp(prefix='batch_sandbox_')
    temp_file = os.path.join(temp_dir, f'script_{uuid.uuid4().hex[:8]}.bat')

    sanitized = sanitize_batch(code)

    try:
        with open(temp_file, 'w', encoding='utf-8') as f:
            f.write('@echo off\n')
            f.write(sanitized)
            f.write('\nexit /b 0\n')

        result = subprocess.run(
            ['cmd.exe', '/c', temp_file],
            capture_output=True,
            text=True,
            timeout=10,
            cwd=temp_dir
        )

        output = result.stdout if result.stdout else ''
        if result.stderr:
            output += '\n[STDERR]\n' + result.stderr
        if result.returncode != 0:
            output += f'\n[EXIT CODE: {result.returncode}]'

        return {
            'output': output if output else '(No output)',
            'error': result.returncode != 0,
            'exit_code': result.returncode
        }

    except subprocess.TimeoutExpired:
        return {'output': '[TIMEOUT] Script execution exceeded 10 seconds.', 'error': True}
    except Exception as e:
        return {'output': f'[ERROR] {str(e)}', 'error': True}
    finally:
        def cleanup():
            try:
                import shutil
                shutil.rmtree(temp_dir, ignore_errors=True)
            except:
                pass
        threading.Timer(5.0, cleanup).start()


def execute_shell(code):
    temp_dir = tempfile.mkdtemp(prefix='shell_sandbox_')
    temp_file = os.path.join(temp_dir, f'script_{uuid.uuid4().hex[:8]}.sh')

    try:
        with open(temp_file, 'w', encoding='utf-8') as f:
            f.write('#!/bin/bash\n')
            f.write(code)
            f.write('\nexit 0\n')
        os.chmod(temp_file, 0o755)

        result = subprocess.run(
            ['bash', temp_file],
            capture_output=True,
            text=True,
            timeout=10,
            cwd=temp_dir
        )

        output = result.stdout if result.stdout else ''
        if result.stderr:
            output += '\n[STDERR]\n' + result.stderr
        if result.returncode != 0:
            output += f'\n[EXIT CODE: {result.returncode}]'

        return {
            'output': output if output else '(No output)',
            'error': result.returncode != 0,
            'exit_code': result.returncode
        }

    except subprocess.TimeoutExpired:
        return {'output': '[TIMEOUT] Script execution exceeded 10 seconds.', 'error': True}
    except FileNotFoundError:
        return {'output': '[ERROR] Bash not available on this system. Use Python or Batch.', 'error': True}
    except Exception as e:
        return {'output': f'[ERROR] {str(e)}', 'error': True}
    finally:
        def cleanup():
            try:
                import shutil
                shutil.rmtree(temp_dir, ignore_errors=True)
            except:
                pass
        threading.Timer(5.0, cleanup).start()


def execute_python(code):
    temp_dir = tempfile.mkdtemp(prefix='python_sandbox_')
    temp_file = os.path.join(temp_dir, f'script_{uuid.uuid4().hex[:8]}.py')

    dangerous = ['import os', 'import subprocess', 'import sys', 'import shutil',
                 '__import__', 'eval(', 'exec(', 'open(', 'open (', 'file(',
                 'from os', 'from subprocess']

    for d in dangerous:
        if d in code:
            return {'output': f'[BLOCKED] Code contains dangerous pattern: "{d}"', 'error': True}

    try:
        with open(temp_file, 'w', encoding='utf-8') as f:
            f.write(code)

        result = subprocess.run(
            ['python', temp_file],
            capture_output=True,
            text=True,
            timeout=10,
            cwd=temp_dir
        )

        output = result.stdout if result.stdout else ''
        if result.stderr:
            output += '\n[STDERR]\n' + result.stderr
        if result.returncode != 0:
            output += f'\n[EXIT CODE: {result.returncode}]'

        return {
            'output': output if output else '(No output)',
            'error': result.returncode != 0,
            'exit_code': result.returncode
        }

    except subprocess.TimeoutExpired:
        return {'output': '[TIMEOUT] Script execution exceeded 10 seconds.', 'error': True}
    except Exception as e:
        return {'output': f'[ERROR] {str(e)}', 'error': True}
    finally:
        def cleanup():
            try:
                import shutil
                shutil.rmtree(temp_dir, ignore_errors=True)
            except:
                pass
        threading.Timer(5.0, cleanup).start()


def sanitize_batch(code):
    blocked = ['format', 'del /f', 'rmdir /s /q', 'rd /s /q',
               'shutdown', 'reg delete', 'net user', 'diskpart',
               'attrib -r -s -h', 'cacls', 'icacls', 'takeown',
               'bcdedit', 'bootrec', 'sfc', 'chkdsk', 'defrag',
               'wmic', 'powercfg', 'netsh']
    lines = code.split('\n')
    sanitized = []
    for line in lines:
        lower = line.strip().lower()
        if any(b in lower for b in blocked):
            sanitized.append(f'REM Blocked: {line.strip()}')
        else:
            sanitized.append(line)
    return '\n'.join(sanitized)
