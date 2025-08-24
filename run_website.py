#!/usr/bin/env python3
"""
Simple startup script for Drug Risk Prediction System
This script starts both backend API and frontend services properly
"""
import subprocess
import time
import sys
import os
import signal
from pathlib import Path

def start_backend():
    """Start the backend API service"""
    print("🚀 Starting Backend API on port 5001...")
    backend_path = Path(__file__).parent / "backend" / "api" / "app.py"
    
    if not backend_path.exists():
        print(f"❌ Backend file not found: {backend_path}")
        return None
    
    try:
        # Start backend
        if os.name == 'nt':  # Windows
            process = subprocess.Popen([
                sys.executable, str(backend_path)
            ], creationflags=subprocess.CREATE_NEW_CONSOLE)
        else:  # Unix/Linux/Mac
            process = subprocess.Popen([
                sys.executable, str(backend_path)
            ])
        
        print(f"✅ Backend started with PID: {process.pid}")
        return process
    except Exception as e:
        print(f"❌ Failed to start backend: {e}")
        return None

def start_frontend():
    """Start the frontend service"""
    print("🌐 Starting Frontend on port 5000...")
    frontend_path = Path(__file__).parent / "app.py"
    
    if not frontend_path.exists():
        print(f"❌ Frontend file not found: {frontend_path}")
        return None
    
    try:
        # Start frontend
        if os.name == 'nt':  # Windows
            process = subprocess.Popen([
                sys.executable, str(frontend_path)
            ], creationflags=subprocess.CREATE_NEW_CONSOLE)
        else:  # Unix/Linux/Mac
            process = subprocess.Popen([
                sys.executable, str(frontend_path)
            ])
        
        print(f"✅ Frontend started with PID: {process.pid}")
        return process
    except Exception as e:
        print(f"❌ Failed to start frontend: {e}")
        return None

def cleanup_processes(*processes):
    """Clean up processes on exit"""
    print("\n🛑 Shutting down services...")
    for process in processes:
        if process and process.poll() is None:
            try:
                process.terminate()
                time.sleep(2)
                if process.poll() is None:
                    process.kill()
            except:
                pass
    print("✅ All services stopped")

def main():
    """Main startup function"""
    print("🏥 Drug Risk Prediction System")
    print("=" * 50)
    
    # Start backend first
    backend_process = start_backend()
    if not backend_process:
        print("❌ Cannot start without backend")
        return 1
    
    # Wait for backend to start
    print("⏳ Waiting for backend to initialize...")
    time.sleep(3)
    
    # Start frontend
    frontend_process = start_frontend()
    if not frontend_process:
        print("❌ Failed to start frontend")
        cleanup_processes(backend_process)
        return 1
    
    print("\n🎉 Services started successfully!")
    print("=" * 50)
    print("🌐 Open your browser and visit:")
    print("   📊 Main App: http://localhost:5000")
    print("   🏥 Backend API: http://localhost:5001")
    print("   📋 Health Check: http://localhost:5000/health")
    print("=" * 50)
    print("💡 Keep this window open")
    print("🛑 Press Ctrl+C to stop all services")
    print("=" * 50)
    
    # Setup signal handlers for graceful shutdown
    def signal_handler(sig, frame):
        cleanup_processes(backend_process, frontend_process)
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    try:
        # Keep running and monitor processes
        while True:
            time.sleep(5)
            
            # Check if processes are still running
            if backend_process.poll() is not None:
                print("❌ Backend process has stopped unexpectedly")
                break
                
            if frontend_process.poll() is not None:
                print("❌ Frontend process has stopped unexpectedly")
                break
                
    except KeyboardInterrupt:
        pass
    finally:
        cleanup_processes(backend_process, frontend_process)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
