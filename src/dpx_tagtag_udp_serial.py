# ================================================================================
# PYTHON SCRIPT - UDP to Serial Bridge Tool
# ================================================================================
#
# This project includes AI-generated code assistance provided by GitHub Copilot.
# 
# GitHub Copilot is an AI programming assistant that helps developers write code
# more efficiently by providing suggestions and completing code patterns.
#
# Ground Rules for AI Assistance:
# - No modifications to working code without explicit request
# - Comprehensive commenting of all code and preservation of existing comments (remove comments that become false/obsolete)
# - Small, incremental changes to maintain code stability
# - Verification before implementation of any suggestions
# - Stay focused on the current task - do not jump ahead or suggest next steps
# - Answer only what is asked - do not anticipate or propose additional work
# - ALL user prompts and AI solutions must be documented verbatim in the change log comments
#   - Format: User prompt as single line, followed by itemized solution with → bullet
#
# The AI assistant will follow these directives to ensure code quality,
# maintainability, and collaborative development practices.
#
# ================================================================================
# PROJECT: DPX_TAGTAG_UDP_SERIAL
# ================================================================================
#
# File: dpx_tagtag_udp_serial.py
# Author: AI-assisted development with GitHub Copilot
# Purpose: Lightweight UDP-to-serial bridge with watchword alerts. Receives UDP packets,
#          strips null terminators, appends CRLF, sends to serial. Triggers blink on watchword.
# Dependencies: Python standard library + pyserial (for serial comm)
# Platform: Cross-platform (Windows/OSX), minimal libs for portability
#
# CHANGE LOG:
# 
# User prompt: i want to write a simple python program. please use the copilot-instrucitons as a base for operations. the program needs to be lightweigh and use minimal libs - it needs to be easily portable to osx and run easily on windows. here is what the program does 1) program inits with dope splash page, decription of what the thing does and why 2) prompt user to select from a list of network interfaces, 2b) prompt user for port # to operate on 2c) prompt user to select from a list of serial interfaces. 2d) prompt user for watchword default is rubberchicken 3) user will start stop operation with spacebar 4) Program will Rx incoming UDP from defined port on defined interface. 5) program will send that UDP data out the user defined interface terminating each packet with cl+lf 6) watchword triggers a blinky screen that should attract attention i want you to digest this, then, give me feedback and outline a plan. i want to discuss how we mve forward before you do anything once i say 'rubbberchicken' we can proceed
# → Provided feedback on requirements, outlined plan, discussed before proceeding.
# → Confirmed clarifications: ASCII banner, null-terminated UDP (strip null + CRLF), watchword in data, spacebar ongoing, 'q' exit when stopped, raw string to serial, validate on Windows.
# → Started implementation with full file creation, following header format and commenting standards.
#
# User prompt: ok bot good work so far. we still havent worked on the serial side. i need to go write some code for that for the recieving serial device but yeah good work. oh lso is there a section that says how we install the thing? like the dependencie... can we automate that somehow?
# → Confirmed README.md already has installation section with prerequisites and steps.
# → Created requirements.txt with pyserial>=3.5 for automated dependency installation.
# → Updated README.md Installation section to use 'pip install -r requirements.txt' instead of manual pip install pyserial.
#
# ================================================================================

import socket
import serial
import serial.tools.list_ports
import threading
import time
import sys
import os

# Global flag for operation state (start/stop with spacebar)
running = True

def clear_screen():
    """
    Clears the console screen.
    Cross-platform: Windows 'cls', others 'clear'.
    """
    os.system('cls' if os.name == 'nt' else 'clear')

def display_splash():
    """
    Displays a colorful ASCII art splash screen to introduce the program.
    This is shown at startup to give the user a visual welcome.
    """
    splash = """
    ██████╗ ██████╗ ██╗  ██╗    ████████╗ █████╗  ██████╗ ████████╗ █████╗  ██████╗
    ██╔══██╗██╔══██╗╚██╗██╔╝    ╚══██╔══╝██╔══██╗██╔════╝ ╚══██╔══╝██╔══██╗██╔════╝
    ██║  ██║██████╔╝ ╚███╔╝        ██║   ███████║██║  ███╗   ██║   ███████║██║  ███╗
    ██║  ██║██╔═══╝  ██╔██╗        ██║   ██╔══██║██║   ██║   ██║   ██╔══██║██║   ██║
    ██████╔╝██║     ██╔╝ ██╗       ██║   ██║  ██║╚██████╔╝   ██║   ██║  ██║╚██████╔╝
    ╚═════╝ ╚═╝     ╚═╝  ╚═╝       ╚═╝   ╚═╝  ╚═╝ ╚═════╝    ╚═╝   ╚═╝  ╚═╝ ╚═════╝

    UDP-to-Serial Bridge Tool
    =========================
    Forwards null-terminated UDP strings to serial devices with watchword alerts.
    Lightweight, portable tool for networking/serial debugging on Windows/OSX.
    """
    print(splash)
    time.sleep(2)  # Pause for 2 seconds so the user can read the splash

def get_network_interfaces():
    """
    Retrieves a list of available network interfaces (like Wi-Fi or Ethernet).
    Uses system commands to get the list, adapting for Windows or macOS.
    Returns a list of interface names for the user to choose from.
    """
    import subprocess
    import sys
    try:
        if sys.platform == "win32":
            # On Windows, run PowerShell command to list network adapters
            result = subprocess.run(
                ["powershell.exe", "-Command", "Get-NetAdapter | Select-Object -ExpandProperty Name"],
                capture_output=True, text=True, check=True
            )
            interfaces = [line.strip() for line in result.stdout.splitlines() if line.strip()]
        elif sys.platform == "darwin":
            # On macOS, use ifconfig command to list interfaces
            result = subprocess.run(
                ["ifconfig", "-l"],
                capture_output=True, text=True, check=True
            )
            interfaces = result.stdout.strip().split()
        else:
            # For other systems, use a default
            interfaces = ["localhost"]
        return interfaces if interfaces else ["localhost"]
    except Exception as e:
        print(f"Error listing network interfaces: {e}. Falling back to basic.")
        return ["localhost"]

def select_interface(interfaces):
    """
    Shows the user a numbered list of network interfaces and lets them pick one.
    Keeps asking until they enter a valid number.
    Returns the name of the chosen interface.
    """
    print("\nAvailable Network Interfaces:")
    for i, iface in enumerate(interfaces, 1):
        print(f"{i}. {iface}")
    while True:
        try:
            choice = int(input("Select interface (number): "))
            if 1 <= choice <= len(interfaces):
                return interfaces[choice - 1]
        except ValueError:
            pass
        print("Invalid choice. Try again.")

def get_ip_for_interface(interface_name):
    """
    Finds the IP address assigned to the chosen network interface.
    This IP is used for binding the UDP socket.
    If no valid IP, returns empty string to bind to all interfaces.
    """
    import subprocess
    import sys
    import ipaddress
    try:
        if sys.platform == "win32":
            # On Windows, use PowerShell to get the IP address of the interface
            result = subprocess.run(
                ["powershell.exe", "-Command", f"Get-NetIPAddress -InterfaceAlias '{interface_name}' | Where-Object {{$_.AddressFamily -eq 'IPv4'}} | Select-Object -ExpandProperty IPAddress | Select-Object -First 1"],
                capture_output=True, text=True, check=True
            )
            ip = result.stdout.strip()
        elif sys.platform == "darwin":
            # On macOS, use ifconfig to find the IP
            result = subprocess.run(
                ["ifconfig", interface_name, "inet"],
                capture_output=True, text=True, check=True
            )
            # Parse the output to extract the IP address
            lines = result.stdout.splitlines()
            ip = ""
            for line in lines:
                if line.strip().startswith("inet "):
                    ip = line.split()[1]
                    break
        else:
            ip = ""
        # Check if the IP is a valid IPv4 address
        if ip:
            try:
                addr = ipaddress.ip_address(ip)
                if addr.version == 4:
                    return ip
            except ValueError:
                pass
        return ""
    except Exception as e:
        print(f"Error getting IP for {interface_name}: {e}. Using all interfaces.")
        return ""

def get_port():
    """
    Asks the user for the UDP port number to listen on.
    Ports must be between 1024 and 65535 (above 1023 to avoid system ports).
    Defaults to 8976 if the user just presses Enter.
    """
    port_input = input("Enter UDP port (default 8976): ").strip()
    if port_input and port_input.isdigit():
        port = int(port_input)
        if 1024 <= port <= 65535:
            return port
    return 8976

def get_serial_interfaces():
    """
    Gets a list of available serial ports (like COM1 on Windows or /dev/ttyUSB0 on Linux).
    Uses the pyserial library to detect connected devices.
    Adds "None" option for testing without serial output.
    """
    ports = [port.device for port in serial.tools.list_ports.comports()]
    ports.append("None (echo only)")
    return ports

def select_serial(ports):
    """
    Displays the list of serial ports and lets the user choose one.
    If "None" is chosen, returns None (no serial output).
    Keeps asking until a valid choice is made.
    """
    print("\nAvailable Serial Interfaces:")
    for i, port in enumerate(ports, 1):
        print(f"{i}. {port}")
    while True:
        try:
            choice = int(input("Select serial interface (number): "))
            if 1 <= choice <= len(ports):
                selected = ports[choice - 1]
                return None if selected == "None (echo only)" else selected
        except ValueError:
            pass
        print("Invalid choice. Try again.")

def get_watchword():
    """
    Asks the user for a "watchword" – a special word in the UDP data that triggers an alert.
    Defaults to "rubberchicken" if nothing is entered.
    """
    watchword = input("Enter watchword (default 'rubberchicken'): ").strip()
    return watchword if watchword else "rubberchicken"

def blink_alert():
    """
    Shows a flashing red alert on the screen when the watchword is detected.
    Uses special text codes to make it blink for 5 seconds.
    """
    print("\033[91m\033[5mWATCHWORD DETECTED! ALERT!\033[0m")  # Red blinking text
    time.sleep(5)  # Wait 5 seconds
    print("\033[0m")  # Reset text color

def udp_listener(sock, serial_conn, watchword):
    """
    Runs in a separate thread to listen for incoming UDP packets.
    For each packet received:
    - Decodes the bytes to a string (ignoring errors)
    - Strips any trailing null characters (\x00)
    - Adds a carriage return and newline (\r\n) at the end
    - If serial is connected, sends the message to the serial port
    - Otherwise, just prints it to the console (echo mode)
    - Checks if the watchword is in the message; if yes, starts a blinking alert in another thread
    Keeps running until the global 'running' flag is False.
    """
    global running
    print("UDP listener thread started.")
    while running:
        try:
            print("Waiting for UDP packet...")
            sys.stdout.flush()
            data, addr = sock.recvfrom(1024)  # Receive UDP
            print(f"Received: {repr(data)} from {addr}")
            sys.stdout.flush()
            if data:
                # Decode, strip null, add CRLF
                message = data.decode('utf-8', errors='ignore').rstrip('\x00') + '\r\n'
                if serial_conn:
                    serial_conn.write(message.encode('utf-8'))  # Send to serial
                    print(f"Forwarded: {repr(message)}")
                else:
                    print(f"Echo only: {repr(message)}")
                if watchword in message:
                    threading.Thread(target=blink_alert).start()
        except Exception as e:
            print(f"UDP error: {e}")
            break

def spacebar_monitor():
    """
    Runs in a separate thread to watch for keyboard presses.
    SPACE: toggles listening on/off
    'c': clears the screen
    'q': quits the program
    Uses msvcrt for Windows keyboard detection.
    """
    global running
    import msvcrt
    print("Operation starts running. Press SPACE to stop/start listening, 'c' to clear screen, 'q' to quit (when stopped).")
    while True:
        if msvcrt.kbhit():  # Check if a key was pressed
            key = msvcrt.getch()  # Get the key
            if key == b' ':  # Spacebar pressed
                running = not running
                status = "started" if running else "stopped"
                print(f"Operation {status}.")
                if running:
                    print("Now listening for UDP packets...")
            elif key == b'c':  # 'c' pressed
                clear_screen()  # Clear the console
            elif key == b'q':  # 'q' pressed
                running = False
                print("Exiting...")
                import os
                os._exit(0)  # Force quit all threads

def main():
    """
    The main entry point of the program.
    Clears the screen, shows the splash, prompts the user for all settings (interface, IP, port, serial, watchword),
    sets up the UDP socket and serial connection if needed,
    starts the UDP listener and keyboard monitor threads,
    and waits for the UDP thread to finish before cleaning up.
    """
    clear_screen()
    display_splash()
    
    # Prompts
    interfaces = get_network_interfaces()
    net_iface = select_interface(interfaces)
    ip = get_ip_for_interface(net_iface)
    print(f"Selected interface: {net_iface} (IP: {ip or 'all interfaces'})")
    port = get_port()
    serial_ports = get_serial_interfaces()
    serial_port = select_serial(serial_ports)
    watchword = get_watchword()
    
    # Setup UDP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Allow reuse of address
    try:
        sock.bind(('', port))
        print(f"UDP socket bound to all interfaces:{port}. Listening for packets...")
    except OSError as e:
        print(f"Failed to bind to port {port}: {e}. Try a different port.")
        sys.exit(1)
    
    # Setup serial if selected
    serial_conn = None
    if serial_port:
        try:
            serial_conn = serial.Serial(serial_port, 9600, timeout=1)  # Default baud
        except Exception as e:
            print(f"Serial error: {e}")
            sys.exit(1)
    
    # Start threads
    udp_thread = threading.Thread(target=udp_listener, args=(sock, serial_conn, watchword))
    input_thread = threading.Thread(target=spacebar_monitor)
    udp_thread.start()
    input_thread.start()
    print("Threads started.")
    
    # Keep main alive
    udp_thread.join()
    if serial_conn:
        serial_conn.close()
    sock.close()

if __name__ == "__main__":
    main()
