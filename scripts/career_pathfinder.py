import os
import random

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_recommendation(score):
    if score['tech'] > score['human'] and score['tech'] > score['art']:
        return "🚀 Yapay Zeka Uzmanı / Yazılım Mimarı", "Teknolojiye olan ilgin seni geleceğin en kritik rollerine taşıyabilir."
    elif score['human'] > score['tech'] and score['human'] > score['art']:
        return "🤝 Stratejik Lider / Psikolog", "İnsanlarla olan bağın ve empati yeteneğin, AI çağında paha biçilemez bir değer."
    elif score['art'] > score['tech'] and score['art'] > score['human']:
        return "🎨 Dijital Tasarımcı / Storyteller", "Yaratıcılığın, AI araçlarıyla birleştiğinde büyüleyici sonuçlar yaratabilir."
    else:
        return "🧩 Multidisipliner Girişimci", "Çok yönlü yapın sayesinde farklı alanları birleştirerek yeni iş modelleri kurabilirsin."

def start_survey():
    score = {'tech': 0, 'human': 0, 'art': 0}
    
    questions = [
        ("Karmaşık bir problemi çözmeyi mi, yoksa birine yardım etmeyi mi tercih edersin?", 'tech', 'human'),
        ("Yeni bir gadget/yazılım keşfetmek mi, yoksa bir hikaye anlatmak mı seni daha çok heyecanlandırır?", 'tech', 'art'),
        ("Gelecekte makinelerle mi çalışmak istersin, yoksa toplumu yönlendirmek mi?", 'tech', 'human'),
        ("Görsel bir içerik üretmek mi, yoksa veri analizi yapmak mı sana daha uygun?", 'art', 'tech'),
        ("Ekip lideri olmak mı, yoksa bağımsız bir içerik üreticisi (solopreneur) olmak mı?", 'human', 'art')
    ]
    
    clear_screen()
    print("="*50)
    print("🗺  SUCCESS-MAP-8: KARİYER YOL BULUCU")
    print("="*50)
    print("\nBu mini test, yeteneklerine göre bir rota çizer.\n")
    
    for q, opt1, opt2 in questions:
        print(f"\n❓ {q}")
        print(f"1. {opt1.upper()} Odaklı Seçenek")
        print(f"2. {opt2.upper()} Odaklı Seçenek")
        ans = input("\nSeçiminiz (1/2): ")
        if ans == '1':
            score[opt1] += 1
        else:
            score[opt2] += 1
            
    clear_screen()
    path, desc = get_recommendation(score)
    
    print("="*50)
    print("🎯 ANALİZ SONUCU: SİZİN ROTANIZ")
    print("="*50)
    print(f"\n✨ Önerilen Yol: {path}")
    print(f"\n💡 Neden?: {desc}")
    print("\n" + "="*50)
    print("\n[Unutma: Bu sadece bir öneridir, kaderin senin elinde!]")
    input("\nÇıkmak için ENTER'a basın...")

if __name__ == "__main__":
    start_survey()
