import subprocess
import time

def run_main():
    topic = "AI Revolution in 2026"
    project_name = "AI_2026_Auto"
    
    # Use Popen to interact with the script
    process = subprocess.Popen(
        ['python', 'main.py'],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding='utf-8',
        bufsize=1
    )
    
    # Wait for the first prompt
    print("Feeding topic...")
    process.stdin.write(f"{topic}\n")
    process.stdin.flush()
    
    # Wait for the project name prompt
    # In a real scenario we'd read until we see the prompt, but here we can time it or read line by line
    while True:
        line = process.stdout.readline()
        if not line: break
        print(line, end="")
        if "Enter CapCut project name" in line:
            print(f"Feeding project name: {project_name}")
            process.stdin.write(f"{project_name}\n")
            process.stdin.flush()
        if "All assets and CapCut project are ready" in line:
            break
            
    process.wait()
    print("\nAutomation wrapper finished.")

if __name__ == "__main__":
    run_main()
