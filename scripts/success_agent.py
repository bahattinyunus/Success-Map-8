import json
import os
import random
import time

def load_data():
    if os.path.exists('study_data.json'):
        with open('study_data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def analyze_performance():
    data = load_data()
    if not data:
        return "Henüz veri girişi yapılmamış. Yolculuğa başlamak için ilk çalışma seansını kaydetmelisin."

    total_q = 0
    total_m = 0
    for sessions in data.values():
        for s in sessions:
            total_q += s.get('questions', 0)
            total_m += s.get('duration', 0)
    
    efficiency = total_q / (total_m / 60) if total_m > 0 else 0
    
    if efficiency > 60: return "Yüksek verimlilik bölgesindesin. Bilişsel kapasiten zirvede. Şimdi 'Derin Odaklanma' (Deep Work) seanslarını artırabilirsin."
    elif efficiency > 30: return "Sürdürülebilir bir tempodasın. Nöroplastisiteyi artırmak için konuları 'Feynman Tekniği' ile tekrar etmeni öneririm."
    else: return "Odaklanma kalitende dalgalanmalar var. 'Mental Sağlık' rehberindeki nefes egzersizlerini dene ve Pomodoro süresini 25 dakikaya sabitle."

def success_agent():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("🤖 SUCCESS AGENT v1.0: AI STRATEJİ ASİSTANI")
    print("-" * 50)
    print("\n[ANALİZ EDİLİYOR...]")
    time.sleep(1.5)
    
    insight = analyze_performance()
    
    quotes = [
        "Başarı, her gün tekrarlanan küçük disiplinlerin toplamıdır.",
        "Zihin, sınırlarını zorladığın sürece genişler.",
        "En büyük rakibin, dünkü kendindir."
    ]
    
    print(f"\n💡 AI INSIGHT: {insight}")
    print(f"\n🔥 MOTİVASYON: {random.choice(quotes)}")
    print("\n" + "-" * 50)
    input("\nKomuta merkezine dönmek için ENTER'a basın...")

if __name__ == "__main__":
    success_agent()
