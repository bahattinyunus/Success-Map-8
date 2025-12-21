import os
import sys
import subprocess
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    banner = r"""
    ███████╗███████╗███╗   ██╗██╗████████╗██╗  ██╗
    ╚══███╔╝██╔════╝████╗  ██║██║╚══██╔══╝██║  ██║
      ███╔╝ █████╗  ██╔██╗ ██║██║   ██║   ███████║
     ███╔╝  ██╔══╝  ██║╚██╗██║██║   ██║   ██╔══██║
    ███████╗███████╗██║ ╚████║██║   ██║   ██║  ██║
    ╚══════╝╚══════╝╚═╝  ╚═══╝╚═╝   ╚═╝   ╚═╝  ╚═╝
    SUCCESS-MAP-8: STRATEGIC COMMAND CENTER v1.0
    """
    print(banner)

def run_script(script_name):
    script_path = os.path.join('scripts', script_name)
    if os.path.exists(script_path):
        subprocess.run([sys.executable, script_path])
    else:
        print(f"❌ Hata: {script_name} bulunamadı!")
        time.sleep(2)

def main_menu():
    while True:
        clear_screen()
        print_banner()
        print("-" * 50)
        print("  [1] LGS Tracker         - Çalışma Kaydı Tut")
        print("  [2] Pomodoro Timer     - Odaklanma Seansı Başlat")
        print("  [3] Career Pathfinder  - Kariyer Rotanı Çiz")
        print("  [4] Executive Summary  - Stratejik Analiz Al")
        print("  [5] Weekly Reporter    - Haftalık Rapor Üret")
        print("  [6] Success Agent      - AI Strateji Asistanı (NEW)")
        print("  [7] Dashbord Gen       - Görsel Panel Üret")
        print("  [0] Çıkış")
        print("-" * 50)
        
        choice = input("\nSeçiminiz: ")
        
        if choice == '1': run_script('lgs_tracker.py')
        elif choice == '2': run_script('pomodoro.py')
        elif choice == '3': run_script('career_pathfinder.py')
        elif choice == '4': run_script('executive_summary.py')
        elif choice == '5': run_script('weekly_reporter.py')
        elif choice == '6': run_script('success_agent.py')
        elif choice == '7': run_script('dashboard_generator.py')
        elif choice == '0': break
        else:
            print("❌ Geçersiz seçim!")
            time.sleep(1)

if __name__ == "__main__":
    main_menu()
