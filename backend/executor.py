import subprocess
import tempfile
import os

def run_code(language, code, user_input):
    with tempfile.TemporaryDirectory() as tmpdir:

        files = {
            "python": "main.py",
            "c": "main.c",
            "cpp": "main.cpp",
            "java": "Main.java"
        }

        file_path = os.path.join(tmpdir, files[language])

        with open(file_path, "w") as f:
            f.write(code)

        try:
            if language == "python":
                run = subprocess.run(
                    ["python3", "main.py"],
                    input=user_input,
                    cwd=tmpdir,
                    capture_output=True,
                    text=True,
                    timeout=5
                )

            elif language == "c":
                compile = subprocess.run(
                    ["gcc", "main.c", "-o", "main"],
                    cwd=tmpdir,
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                if compile.stderr:
                    return "", compile.stderr

                run = subprocess.run(
                    ["./main"],
                    input=user_input,
                    cwd=tmpdir,
                    capture_output=True,
                    text=True,
                    timeout=5
                )

            elif language == "cpp":
                compile = subprocess.run(
                    ["g++", "main.cpp", "-o", "main"],
                    cwd=tmpdir,
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                if compile.stderr:
                    return "", compile.stderr

                run = subprocess.run(
                    ["./main"],
                    input=user_input,
                    cwd=tmpdir,
                    capture_output=True,
                    text=True,
                    timeout=5
                )

            elif language == "java":
                compile = subprocess.run(
                    ["javac", "Main.java"],
                    cwd=tmpdir,
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                if compile.stderr:
                    return "", compile.stderr

                run = subprocess.run(
                    ["java", "Main"],
                    input=user_input,
                    cwd=tmpdir,
                    capture_output=True,
                    text=True,
                    timeout=5
                )

            return run.stdout, run.stderr

        except subprocess.TimeoutExpired:
            return "", "Error: Execution timed out (possible infinite loop)"
