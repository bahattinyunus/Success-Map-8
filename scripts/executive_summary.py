import json
import os
from datetime import datetime, timedelta

def load_data():
    if os.path.exists('study_data.json'):
        with open('study_data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def calculate_stats(data):
    total_questions = 0
    total_minutes = 0
    subject_stats = {}
    
    for date, sessions in data.items():
        for session in sessions:
            q = session.get('questions', 0)
            d = session.get('duration', 0)
            sub = session.get('subject', 'Bilinmeyen')
            
            total_questions += q
            total_minutes += d
            
            if sub not in subject_stats:
                subject_stats[sub] = {'q': 0, 'd': 0}
            subject_stats[sub]['q'] += q
            subject_stats[sub]['d'] += d
            
    return total_questions, total_minutes, subject_stats

def generate_report():
    data = load_data()
    if not data:
        print("\n📭 Analiz edilecek veri bulunamadı. Önce çalışma kaydı yapın!")
        return

    total_q, total_m, sub_stats = calculate_stats(data)
    
    os.system('cls' if os.name == 'nt' else 'clear')
    print("="*60)
    print("📊 SUCCESS-MAP-8: STRATEJİK YÖNETİCİ ÖZETİ")
    print("="*60)
    
    print(f"\n📈 GENEL PERFORMANS")
    print(f"  - Toplam Çözülen Soru  : {total_q}")
    print(f"  - Toplam Çalışma Süresi: {total_m // 60} saat {total_m % 60} dakika")
    print(f"  - Kayıtlı Gün Sayısı   : {len(data)}")
    
    print(f"\n📚 DERS BAZLI DAĞILIM")
    print(f"  {'Ders':<15} | {'Soru':<6} | {'Süre (dk)':<10}")
    print("-" * 40)
    for sub, stats in sorted(sub_stats.items(), key=lambda x: x[1]['q'], reverse=True):
        print(f"  {sub:<15} | {stats['q']:<6} | {stats['d']:<10}")
    
    print("\n" + "="*60)
    print("🎯 STRATEJİK TAVSİYE:")
    if total_q > 0:
        efficiency = total_q / (total_m / 60) if total_m > 0 else 0
        if efficiency > 50:
            print("  Hızın gayet iyi! Şimdi odak noktanı 'Zorluk Seviyesi'ne kaydır.")
        else:
            print("  Süreye oranla soru sayın düşük. Pomodoro tekniği ile odaklanmanı artır.")
    
    print("="*60)
    input("\nAna menüye dönmek için ENTER'a basın...")

if __name__ == "__main__":
    generate_report()
