import psutil
import time
import os

# --- Colors Definitions ---
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"

SPEED_LIMIT = 10.0 # KB/s

def get_network_usage():
    n1 = psutil.net_io_counters()
    time.sleep(1)
    n2 = psutil.net_io_counters()
    dl = (n2.bytes_recv - n1.bytes_recv) / 1024
    up = (n2.bytes_sent - n1.bytes_sent) / 1024
    return dl, up

os.system('clear')

# --- Colorful Header ---
print(f"{BLUE}{BOLD}==========================================")
print(f"      NETWORK PERFORMANCE MONITOR      ")
print(f"=========================================={RESET}")
print(f"{CYAN}Status: {GREEN}Logging to 'network_log.txt'{RESET}")
print(f"{CYAN}Alert Limit: {YELLOW}{SPEED_LIMIT} KB/s{RESET}\n")

try:
    with open("network_log.txt", "a") as log_file:
        log_file.write(f"\n--- Session: {time.ctime()} ---\n")
        
        while True:
            dl, up = get_network_usage()
            
            # Default color for speed
            color_code = GREEN
            alert_msg = ""
            
            # Alert Logic with Red Color
            if dl < SPEED_LIMIT and dl > 0.1:
                color_code = RED
                alert_msg = f" {BOLD}[!! LOW SPEED ALERT !!]{RESET}"
            
            # Display formatting
            # Download green, Upload yellow, Alert red
            output = (f"{CYAN}↓ DL:{RESET} {color_code}{dl:7.2f} KB/s{RESET} | "
                      f"{CYAN}↑ UP:{RESET} {YELLOW}{up:7.2f} KB/s{RESET}"
                      f"{alert_msg}")
            
            print(output, end="\r", flush=True)
            
            # Logging (Bina colors ke file mein save karein)
            log_file.write(f"{time.strftime('%H:%M:%S')} - DL: {dl:.2f} | UP: {up:.2f}\n")
            log_file.flush()

except KeyboardInterrupt:
    print(f"\n\n{RED}{BOLD}Monitor Stopped.{RESET} {GREEN}Data saved to logs.{RESET}")
