import sys
import argparse
import urllib.request
import os

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REFERENCES_DIR = os.path.join(SCRIPT_DIR, "..", "references")

def find_local_man_page(command):
    """
    Finds the manual file for the given command under references/.
    Uses an optimized direct structural probe first, falling back to 
    recursive walk only if the structural probe fails.
    """
    command_lower = command.lower()
    
    if not os.path.exists(REFERENCES_DIR):
        return None

    # 1. OPTIMIZED DIRECT PROBE
    # Standard sections under references/linux.die.net/man/
    sections = ["1", "2", "3", "4", "5", "6", "7", "8"]
    extensions = ["md", "txt", ""]
    
    for sec in sections:
        # Generate targeted structural directories
        man_sec_dir = os.path.join(REFERENCES_DIR, "linux.die.net", "man", sec)
        if not os.path.exists(man_sec_dir):
            continue
            
        # Probe common structural variations directly (O(1) lookups)
        # e.g., references/linux.die.net/man/1/tar.md
        # or    references/linux.die.net/man/5/ssh_config.5.md
        probes = [
            command_lower,
            f"{command_lower}.{sec}",
        ]
        for ext in extensions:
            if ext:
                probes.append(f"{command_lower}.{ext}")
                probes.append(f"{command_lower}.{sec}.{ext}")
                
        for probe_name in probes:
            target_path = os.path.join(man_sec_dir, probe_name)
            if os.path.exists(target_path):
                return target_path

    # 2. FALLBACK RECURSIVE SEARCH (for non-standard layouts)
    target_names = {command_lower}
    for sec in sections:
        target_names.add(f"{command_lower}.md")
        target_names.add(f"{command_lower}.txt")
        target_names.add(f"{command_lower}.{sec}.md")
        target_names.add(f"{command_lower}.{sec}.txt")
        
    for root, dirs, files in os.walk(REFERENCES_DIR):
        for file in files:
            if file.lower() in target_names:
                return os.path.join(root, file)
                
    return None

def fetch_tier1_tldr(command):
    """Tier 1: Fetch a lightweight cheat sheet/TLDR guide from cheat.sh"""
    url = f"https://cheat.sh/{command}?T"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.read().decode('utf-8')
    except Exception as e:
        return f"Warning: Failed to fetch online TLDR for '{command}' via cheat.sh. Error: {str(e)}"

def fetch_tier2_full(command):
    """Tier 2: Read the authoritative full-text manual from local references/ directory"""
    file_path = find_local_man_page(command)
    if file_path:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            return f"Error reading full manual file '{file_path}': {str(e)}"
    
    return (
        f"Error: Authoritative full manual for '{command}' not found in references/ directory.\n"
        f"Please ensure the man pages are copied to references/linux.die.net/ and try again."
    )

def main():
    parser = argparse.ArgumentParser(description="3-Tier Linux Manual Helper for Antigravity Agent")
    parser.add_argument("command", help="Linux command to query (e.g. 'tar', 'rsync')")
    parser.add_argument("--tier", choices=["1", "2"], required=True,
                        help="Tier 1: Lightweight TLDR (cheat.sh) | Tier 2: Authoritative Local Man Page (references/)")
    
    args = parser.parse_args()
    cmd = args.command.strip().lower()
    
    if args.tier == "1":
        print(fetch_tier1_tldr(cmd))
    else:
        print(fetch_tier2_full(cmd))

if __name__ == "__main__":
    main()
