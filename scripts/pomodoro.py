import time
import sys
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def countdown(minutes, label):
    seconds = minutes * 60
    while seconds > 0:
        clear_screen()
        mins, secs = divmod(seconds, 60)
        timer = f'{mins:02d}:{secs:02d}'
        print("="*40)
        print(f"🎯 SUCCESS-MAP-8 POMODORO: {label}")
        print("="*40)
        print(f"\n      ⏱️  Kalan Süre: {timer}\n")
        print("="*40)
        time.sleep(1)
        seconds -= 1

def start_pomodoro():
    try:
        work_time = 25
        break_time = 5
        
        while True:
            clear_screen()
            print("🚀 Success-Map-8 Pomodoro Başlıyor!")
            print("1. Klasik (25dk Çalışma + 5dk Mola)")
            print("2. Derin Odak (50dk Çalışma + 10dk Mola)")
            print("3. Özel Ayar")
            print("4. Çıkış")
            
            choice = input("\nSeçiminiz: ")
            
            if choice == '1':
                w, b = 25, 5
            elif choice == '2':
                w, b = 50, 10
            elif choice == '3':
                w = int(input("Çalışma süresi (dk): "))
                b = int(input("Mola süresi (dk): "))
            elif choice == '4':
                break
            else:
                continue
                
            input("\nBaşlamak için ENTER'a basın...")
            countdown(w, "ÇALIŞMA ZAMANI 🔥")
            print("\n🔔 SÜRE DOLDU! Mola vakti.")
            time.sleep(2)
            
            countdown(b, "MOLA ZAMANI ☕")
            print("\n🔔 MOLA BİTTİ! Devam etmek için ENTER'a basın.")
            input()
            
    except KeyboardInterrupt:
        print("\n\n👋 Pomodoro durduruldu. Başarılar!")

if __name__ == "__main__":
    start_pomodoro()
