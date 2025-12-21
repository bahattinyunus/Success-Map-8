import json
import datetime
import os
import random

QUOTES = [
    "Gelecek, bugünden hazırlananlara aittir. - Malcolm X",
    "Başarı, her gün tekrarlanan küçük çabaların toplamıdır. - Robert Collier",
    "Zorluklar, başarının değerini artıran süslerdir. - Moliere",
    "Engelleri aşmak için önce onları basamak yapmayı öğrenmelisiniz.",
    "Büyük işler, bir anda değil; bir dizi küçük işin bir araya gelmesiyle başlar. - Vincent Van Gogh",
    "Yarınki başarının anahtarı, bugünkü azmindir."
]

def load_data():
    if os.path.exists('study_data.json'):
        with open('study_data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_data(data):
    with open('study_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def log_session():
    subject = input("Ders (Matematik, Fen, Türkçe vb.): ")
    questions = int(input("Çözülen Soru Sayısı: "))
    duration = int(input("Çalışma Süresi (Dakika): "))
    
    today = datetime.date.today().isoformat()
    data = load_data()
    
    if today not in data:
        data[today] = []
        
    data[today].append({
        "subject": subject,
        "questions": questions,
        "duration": duration,
        "timestamp": datetime.datetime.now().strftime("%H:%M")
    })
    
    save_data(data)
    print(f"\n✅ {subject} dersi için {questions} soru ve {duration} dakika kaydedildi!")

def show_summary():
    data = load_data()
    today = datetime.date.today().isoformat()
    
    if today not in data:
        print("\n📭 Bugün henüz bir kayıt yok. Hadi çalışmaya başla!")
        return
        
    print(f"\n--- 📊 Özet ({today}) ---")
    total_q = 0
    total_d = 0
    for session in data[today]:
        print(f"  [ {session['timestamp']} ] {session['subject'].upper():<12} | {session['questions']:>3} Soru | {session['duration']:>3} dk")
        total_q += session['questions']
        total_d += session['duration']
        
    print("-" * 45)
    print(f"🔥 TOPLAM: {total_q} Soru | {total_d} Dakika")
    print("-" * 45)
    print(f"\n💡 Günün Sözü: {random.choice(QUOTES)}")

if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=" * 45)
    print("🚀 SUCCESS-MAP-8: LGS TAKİP VE ANALİZ")
    print("=" * 45)
    print("1. Yeni Oturum Kaydet")
    print("2. Günlük Özeti Gör")
    print("3. Çıkış")
    choice = input("\nSeçiminiz: ")
    
    if choice == '1':
        log_session()
    elif choice == '2':
        show_summary()
    elif choice == '3':
        print("Başarılar dileriz!")
    else:
        print("Geçersiz seçim.")
