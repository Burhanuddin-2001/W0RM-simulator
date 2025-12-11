import psutil
import os
import time

# --- CONFIGURATION ---
DEFAULT_TARGET = "proof_of_concept.py"

def clear_screen():
    """
    Clears the terminal screen for a fresh UI look.
    Works on Windows ('cls') and Linux/Mac ('clear').
    """
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """
    Prints an immersive ASCII art banner.
    """
    banner = r"""
    ##########################################################
    #                                                        #
    #   _  __ ___  _     _      ____  _       _  _____  _    #
    #  | |/ /|_ _|| |   | |    / ___|| |     | ||_   _|| |   #
    #  | ' /  | | | |   | |    \___ \| |  _  | |  | |  | |   #
    #  | . \  | | | |___| |___  ___) | | | | | |  | |  |_|   #
    #  |_|\_\|___||_____|_____||____/| |/ \/ | |  |_|  (_)   #
    #                                                        #
    #             PROCESS TERMINATION UTILITY                #
    #             Cybervidyapeeth Sandbox Lab                #
    #                                                        #
    ##########################################################
    """
    print(banner)
    print("\n[*] System Process Manager Initialized...")
    time.sleep(1) # Add a small delay for dramatic effect

def get_user_target():
    """
    Presents the user with options to select the target.
    """
    print(f"\n[?] Default Target Identified: '{DEFAULT_TARGET}'")
    print("[?] Options:")
    print("    [ENTER] : Execute Kill Switch on Default Target")
    print("    [I]     : Input a custom filename")
    
    choice = input("\n[>] Select an option: ").strip().lower()

    if choice == 'i':
        custom_name = input("[>] Enter the exact filename (e.g., script.py): ").strip()
        if custom_name:
            return custom_name
        else:
            print("[!] Invalid input. Reverting to default.")
            return DEFAULT_TARGET
    else:
        return DEFAULT_TARGET

def kill_program(target_name):
    """
    Searches for and terminates processes running the specific target script.
    """
    print(f"\n[*] Scanning active processes for: {target_name}...")
    time.sleep(1) # Simulated scanning delay
    
    found_count = 0

    # Iterate over all running processes
    for process in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            cmdline = process.info['cmdline']
            
            if cmdline:
                cmdline_str = " ".join(cmdline)

                # Check for target, ensure it's python, and ignore self
                if (target_name in cmdline_str) and ("python" in process.info['name'].lower()):
                    
                    if "kill_switch" in cmdline_str:
                        continue

                    print(f"\n[!] TARGET ACQUIRED -> PID: {process.info['pid']}")
                    print(f"    Command: {cmdline_str}")
                    
                    # Confirm before killing (Optional safety, but good for drama)
                    # process.terminate()
                    
                    print("    Terminating...", end="")
                    process.terminate()
                    process.wait(timeout=3)
                    print(" [SUCCESS]")
                    
                    found_count += 1
                    
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass

    print("-" * 50)
    if found_count == 0:
        print(f"[-] No active instances of '{target_name}' were found.")
    else:
        print(f"[+] MISSION COMPLETE. Total targets terminated: {found_count}")
    print("-" * 50)
    
    # Keep window open so user can read the log
    input("\nPress [ENTER] to exit system...")

if __name__ == "__main__":
    clear_screen()
    print_banner()
    
    target = get_user_target()
    
    kill_program(target)