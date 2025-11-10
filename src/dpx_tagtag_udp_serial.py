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
    Displays the ASCII art splash screen with program description.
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
    time.sleep(2)  # Brief pause for effect

def get_network_interfaces():
    """
    Lists available network interfaces using platform-specific commands.
    Windows: PowerShell, macOS: ifconfig, others: fallback.
    Returns a list of interface names.
    """
    import subprocess
    import sys
    try:
        if sys.platform == "win32":
            # Windows: Use PowerShell
            result = subprocess.run(
                ["powershell.exe", "-Command", "Get-NetAdapter | Select-Object -ExpandProperty Name"],
                capture_output=True, text=True, check=True
            )
            interfaces = [line.strip() for line in result.stdout.splitlines() if line.strip()]
        elif sys.platform == "darwin":
            # macOS: Use ifconfig to list interfaces
            result = subprocess.run(
                ["ifconfig", "-l"],
                capture_output=True, text=True, check=True
            )
            interfaces = result.stdout.strip().split()
        else:
            # Fallback for other OS
            interfaces = ["localhost"]
        return interfaces if interfaces else ["localhost"]
    except Exception as e:
        print(f"Error listing network interfaces: {e}. Falling back to basic.")
        return ["localhost"]

def select_interface(interfaces):
    """
    Prompts user to select a network interface from the list.
    Returns the selected interface name.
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
    Gets the IPv4 address for the selected network interface.
    Windows: PowerShell, macOS: ifconfig, others: fallback to '' (all interfaces).
    Returns IP string or ''.
    """
    import subprocess
    import sys
    import ipaddress
    try:
        if sys.platform == "win32":
            # Windows: Get IP for interface
            result = subprocess.run(
                ["powershell.exe", "-Command", f"Get-NetIPAddress -InterfaceAlias '{interface_name}' | Where-Object {{$_.AddressFamily -eq 'IPv4'}} | Select-Object -ExpandProperty IPAddress | Select-Object -First 1"],
                capture_output=True, text=True, check=True
            )
            ip = result.stdout.strip()
        elif sys.platform == "darwin":
            # macOS: Get IP for interface
            result = subprocess.run(
                ["ifconfig", interface_name, "inet"],
                capture_output=True, text=True, check=True
            )
            # Parse output like "inet 192.168.1.1 netmask..."
            lines = result.stdout.splitlines()
            ip = ""
            for line in lines:
                if line.strip().startswith("inet "):
                    ip = line.split()[1]
                    break
        else:
            ip = ""
        # Validate IP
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
    Prompts user for UDP port number (default 8976).
    Returns validated port (1024-65535).
    """
    while True:
        try:
            port_input = input("Enter UDP port (1024-65535, default 8976): "),
            if not port_input:
                return 8976
            port = int(port_input)
            if 1024 <= port <= 65535:
                return port
        except (ValueError, TypeError):
            pass
        print("Invalid port. Must be 1024-65535 or empty for default.")

def get_serial_interfaces():
    """
    Lists available serial ports using pyserial, plus 'None' option.
    Returns a list of port names including 'None'.
    """
    ports = [port.device for port in serial.tools.list_ports.comports()]
    ports.append("None (echo only)")
    return ports

def select_serial(ports):
    """
    Prompts user to select a serial interface from the list, including 'None'.
    Returns the selected port name or None.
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
    Prompts user for watchword (default 'rubberchicken').
    Returns the watchword string.
    """
    watchword = input("Enter watchword (default 'rubberchicken'): ").strip()
    return watchword if watchword else "rubberchicken"

def blink_alert():
    """
    Triggers a one-time blinky alert: flashes red text in console for 5 seconds.
    Uses ANSI escape codes for cross-platform compatibility.
    """
    print("\033[91m\033[5mWATCHWORD DETECTED! ALERT!\033[0m")  # Red blinking
    time.sleep(5)
    print("\033[0m")  # Reset

def udp_listener(sock, serial_conn, watchword):
    """
    Thread function: Listens for UDP packets, processes, sends to serial.
    Strips null, adds CRLF, checks for watchword.
    """
    global running
    alerted = False  # One-time alert flag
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
                if watchword in message and not alerted:
                    threading.Thread(target=blink_alert).start()
                    alerted = True
        except Exception as e:
            print(f"UDP error: {e}")
            break

def spacebar_monitor():
    """
    Thread function: Monitors spacebar to toggle running state.
    Uses msvcrt for Windows compatibility.
    """
    global running
    import msvcrt
    print("Operation starts running. Press SPACE to stop/start listening, 'c' to clear screen, 'q' to quit (when stopped).")
    while True:
        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key == b' ':  # Spacebar
                running = not running
                status = "started" if running else "stopped"
                print(f"Operation {status}.")
                if running:
                    print("Now listening for UDP packets...")
            elif key == b'c':  # Clear screen
                clear_screen()
            elif key == b'q' and not running:
                print("Exiting...")
                sys.exit(0)

def main():
    """
    Main function: Orchestrates splash, prompts, and operation loop.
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
