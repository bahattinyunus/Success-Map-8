import random
import time
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    banner = r"""
    ██╗     ██████╗ ███████╗    ███████╗██╗███╗   ███╗
    ██║    ██╔════╝ ██╔════╝    ██╔════╝██║████╗ ████║
    ██║    ██║  ███╗███████╗    ███████╗██║██╔████╔██║
    ██║    ██║   ██║╚════██║    ╚════██║██║██║╚██╔╝██║
    ███████╗╚██████╔╝███████║    ███████║██║██║ ╚═╝ ██║
    ╚══════╝ ╚═════╝ ╚══════╝    ╚══════╝╚═╝╚═╝     ╚═╝
    LGS SIMULATOR v1.0: "THE BRAIN CHALLENGE"
    """
    print(banner)

SCENARIOS = [
    {
        "subject": "Matematik (EBOB-EKOK)",
        "scenario": "Bir limandaki iki gemiden biri 12 günde, diğeri 18 günde bir sefere çıkmaktadır.",
        "question": "Bu iki gemi aynı anda sefere çıktıktan en az kaç gün sonra tekrar birlikte sefere çıkarlar?",
        "answer": "36"
    },
    {
        "subject": "Fen Bilimleri (Basınç)",
        "scenario": "Bir dalgıç denizin derinliklerine indikçe üzerindeki sıvı basıncının arttığını hissediyor.",
        "question": "Sıvı basıncı hangi iki değişkene bağlıdır?",
        "answer": "Yoğunluk ve Derinlik"
    },
    {
        "subject": "Türkçe (Sözel Mantık)",
        "scenario": "Ali, Burak, Cem ve Deniz bir yarışta ilk 4 sırayı paylaşmışlardır. Burak Deniz'in önünde, Ali ise Cem'in hemen arkasındadır.",
        "question": "Cem yarışı 1. bitirdiyse, Burak kaçıncı bitirmiştir?",
        "answer": "3"
    }
]

def run_sim():
    clear_screen()
    print_banner()
    print("\n[YENİ NESİL SENARYO YÜKLENİYOR...]")
    time.sleep(1)
    
    challenge = random.choice(SCENARIOS)
    
    print(f"\n📚 DERS: {challenge['subject']}")
    print(f"🎬 SENARYO: {challenge['scenario']}")
    print(f"❓ SORU: {challenge['question']}")
    print("-" * 50)
    
    input("\nÇözmek için düşünün... Cevabı görmek için ENTER'a basın.")
    print(f"\n✅ DOĞRU CEVAP: {challenge['answer']}")
    print("\n" + "-" * 50)
    
    input("\nMenüye dönmek için ENTER'a basın...")

if __name__ == "__main__":
    run_sim()
