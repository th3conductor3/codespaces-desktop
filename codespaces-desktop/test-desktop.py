#!/usr/bin/env python3
"""
Test script to verify desktop functionality
Run this in the Codespaces terminal after desktop loads
"""

import subprocess
import time

def test_desktop():
    print("🖥️ Testing desktop functionality...")
    
    # Test if X server is running
    try:
        result = subprocess.run(['xdpyinfo'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ X server is running")
        else:
            print("❌ X server not found")
    except FileNotFoundError:
        print("❌ xdpyinfo not installed")
    
    # Test desktop apps
    apps_to_test = ['firefox', 'libreoffice', 'gimp', 'gedit']
    
    for app in apps_to_test:
        try:
            result = subprocess.run(['which', app], capture_output=True)
            if result.returncode == 0:
                print(f"✅ {app} installed")
            else:
                print(f"❌ {app} not found")
        except:
            print(f"❌ Error checking {app}")
    
    print("\n🌐 Access desktop at: http://localhost:6080")
    print("🔑 VNC password: desktop")

if __name__ == "__main__":
    test_desktop()
