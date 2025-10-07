#!/usr/bin/env python3
"""
Main launcher for the Educational Certificate Blockchain System.
This script allows users to choose between console and GUI interfaces.
"""

import sys
import os

def clear_screen():
    """Clear the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_banner():
    """Display the application banner."""
    print("=" * 70)
    print("    🎓 EDUCATIONAL CERTIFICATE BLOCKCHAIN SYSTEM 🎓")
    print("=" * 70)
    print()
    print("A secure blockchain implementation for storing and verifying")
    print("student academic certificates with tamper-proof technology.")
    print()

def display_menu():
    """Display the interface selection menu."""
    print("📋 INTERFACE SELECTION:")
    print("1. 🖥️  Console Interface (Terminal-based)")
    print("2. 🖼️  Graphical User Interface (GUI)")
    print("3. ❌ Exit")
    print("-" * 40)

def launch_console():
    """Launch the console interface."""
    try:
        print("🚀 Starting Console Interface...")
        print("Loading blockchain system...")
        
        from console_app import BlockchainConsole
        console = BlockchainConsole()
        console.run()
        
    except ImportError as e:
        print(f"❌ Error importing console application: {e}")
        print("Make sure 'console_app.py' exists in the same directory.")
    except Exception as e:
        print(f"❌ Error running console application: {e}")

def launch_gui():
    """Launch the GUI interface."""
    try:
        print("🚀 Starting Graphical Interface...")
        print("Loading GUI components...")
        
        import tkinter as tk
        from gui_app import BlockchainGUI
        
        root = tk.Tk()
        app = BlockchainGUI(root)
        
        # Center the window on screen
        root.update_idletasks()
        width = root.winfo_width()
        height = root.winfo_height()
        x = (root.winfo_screenwidth() // 2) - (width // 2)
        y = (root.winfo_screenheight() // 2) - (height // 2)
        root.geometry(f"{width}x{height}+{x}+{y}")
        
        root.mainloop()
        
    except ImportError as e:
        print(f"❌ Error importing GUI components: {e}")
        if "tkinter" in str(e).lower():
            print("Tkinter is not available on your system.")
            print("Please install Python with Tkinter support or use the console interface.")
        else:
            print("Make sure 'gui_app.py' exists in the same directory.")
    except Exception as e:
        print(f"❌ Error running GUI application: {e}")

def main():
    """Main application entry point."""
    while True:
        try:
            clear_screen()
            display_banner()
            display_menu()
            
            choice = input("👉 Enter your choice (1-3): ").strip()
            
            if choice == '1':
                clear_screen()
                launch_console()
                break
                
            elif choice == '2':
                clear_screen()
                launch_gui()
                break
                
            elif choice == '3':
                print("\n👋 Thank you for using the Educational Certificate Blockchain System!")
                break
                
            else:
                print("\n❌ Invalid choice! Please select 1, 2, or 3.")
                input("\n⏸️  Press Enter to continue...")
                
        except KeyboardInterrupt:
            print("\n\n👋 Exiting application...")
            break
        except EOFError:
            print("\n\n👋 Exiting application...")
            break
        except Exception as e:
            print(f"\n❌ An unexpected error occurred: {e}")
            input("\n⏸️  Press Enter to continue...")

if __name__ == "__main__":
    main()
