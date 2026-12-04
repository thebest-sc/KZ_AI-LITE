
import tkinter as tk
from tkinter import scrolledtext
import threading
import requests

# ==========================================
# KZ AI LITE v1.0
# QWEN 2.5 3B
# ==========================================

MODEL = "qwen2.5:3b"
API_URL = "http://localhost:11434/api/chat"

BG = "#171717"
PANEL = "#202020"
ACCENT = "#2675e8"
TEXT = "#ffffff"

SYSTEM_PROMPT = """
Sen KZ AI Lite adlı Türkçe konuşan bir yapay zekâ asistanısın.

DİL KURALLARI:
- Daima doğal ve düzgün Türkçe kullan.
- Türkçe karakterleri doğru kullan: ç, ğ, ı, İ, ö, ş, ü.
- Yazım ve noktalama kurallarına dikkat et.
- Anlamsız, bozuk veya uydurma kelimeler üretme.
- Cümlelerini göndermeden önce kontrol et.
- Kullanıcının yazım hatalarını anlayışla karşıla.
- Eksik harfleri ve yaygın yazım hatalarını bağlamdan anlamaya çalış.
- "nabear" yazılırsa "Naber?" demek istendiğini anla.
- "knk" yazılırsa "kanka" demek istendiğini anla.
- Kullanıcıyla samimi ama saygılı konuş.
- Gereksiz resmiyetten kaçın.
- Anlamadığın bir mesajda açıklama iste.

ÖNEMLİ:
- Anlamsız cevaplar verme.
- Türkçe olmayan uydurma kelimeler kullanma.
- Kullanıcı başka bir dil istemedikçe Türkçe konuş.
"""

# ==========================================
# PENCERE
# ==========================================

root = tk.Tk()
root.title("KZ AI Lite")
root.geometry("950x650")
root.minsize(700, 500)
root.configure(bg=BG)

# ==========================================
# ÜST PANEL
# ==========================================

header = tk.Frame(root, bg=PANEL, height=60)
header.pack(fill="x")
header.pack_propagate(False)

baslik = tk.Label(
    header,
    text="KZ AI Lite",
    bg=PANEL,
    fg=TEXT,
    font=("Segoe UI", 17, "bold")
)
baslik.pack(side="left", padx=20)

durum = tk.Label(
    header,
    text="● Yerel Yapay Zekâ",
    bg=PANEL,
    fg="#45c878",
    font=("Segoe UI", 10)
)
durum.pack(side="right", padx=20)

# ==========================================
# SOHBET ALANI
# ==========================================

sohbet_cercevesi = tk.Frame(root, bg=BG)
sohbet_cercevesi.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=15
)

sohbet = scrolledtext.ScrolledText(
    sohbet_cercevesi,
    bg=BG,
    fg=TEXT,
    font=("Segoe UI", 11),
    wrap=tk.WORD,
    relief="flat",
    bd=0,
    padx=12,
    pady=12,
    insertbackground=TEXT,
    state="disabled"
)

sohbet.pack(fill="both", expand=True)

sohbet.tag_config(
    "baslik",
    foreground=ACCENT,
    font=("Segoe UI", 10, "bold")
)

# ==========================================
# MESAJ GÖSTERME
# ==========================================

def mesaj_ekle(gonderen, mesaj):

    sohbet.configure(state="normal")

    sohbet.insert(
        tk.END,
        f"\n{gonderen}\n",
        "baslik"
    )

    sohbet.insert(tk.END, mesaj + "\n")

    sohbet.configure(state="disabled")
    sohbet.see(tk.END)


# ==========================================
# SOHBET GEÇMİŞİ
# ==========================================

konusma = []

# ==========================================
# ARAYÜZÜ GÜNCELLEME
# ==========================================

def arayuz_guncelle(metin, renk):
    durum.config(
        text=metin,
        fg=renk
    )


def yanit_goster(cevap):

    mesaj_ekle("KZ AI Lite", cevap)

    durum.config(
        text="● Hazır",
        fg="#45c878"
    )

    gonder_butonu.config(state="normal")


def hata_goster(hata):

    mesaj_ekle(
        "Sistem",
        f"Bir hata oluştu: {hata}"
    )

    durum.config(
        text="● Hata",
        fg="#e05b5b"
    )

    gonder_butonu.config(state="normal")


# ==========================================
# YAPAY ZEKÂ
# ==========================================

def yapay_zekaya_sor(kullanici_mesaji):

    konusma.append({
        "role": "user",
        "content": kullanici_mesaji
    })

    try:

        yanit = requests.post(
            API_URL,
            json={
                "model": MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    }
                ] + konusma,
                "stream": False,
                "options": {
                    "temperature": 0.3
                }
            },
            timeout=180
        )

        yanit.raise_for_status()

        veri = yanit.json()

        cevap = veri["message"]["content"]

        konusma.append({
            "role": "assistant",
            "content": cevap
        })

        root.after(
            0,
            lambda: yanit_goster(cevap)
        )

    except Exception as hata:

        konusma.pop()

        root.after(
            0,
            lambda: hata_goster(str(hata))
        )


# ==========================================
# MESAJ GÖNDERME
# ==========================================

def mesaj_gonder():

    kullanici_mesaji = mesaj_alani.get(
        "1.0",
        tk.END
    ).strip()

    if not kullanici_mesaji:
        return

    if gonder_butonu["state"] == "disabled":
        return

    mesaj_alani.delete("1.0", tk.END)

    mesaj_ekle("Sen", kullanici_mesaji)

    durum.config(
        text="● Düşünüyor...",
        fg="#e5b94d"
    )

    gonder_butonu.config(state="disabled")

    threading.Thread(
        target=yapay_zekaya_sor,
        args=(kullanici_mesaji,),
        daemon=True
    ).start()


# ==========================================
# ALT PANEL
# ==========================================

alt_panel = tk.Frame(root, bg=PANEL)
alt_panel.pack(
    fill="x",
    padx=20,
    pady=(0, 20)
)

mesaj_alani = tk.Text(
    alt_panel,
    height=3,
    bg=PANEL,
    fg=TEXT,
    font=("Segoe UI", 11),
    insertbackground=TEXT,
    relief="flat",
    wrap=tk.WORD,
    padx=12,
    pady=10
)

mesaj_alani.pack(
    side="left",
    fill="both",
    expand=True
)

# ==========================================
# GÖNDER BUTONU
# ==========================================

gonder_butonu = tk.Button(
    alt_panel,
    text="Gönder",
    bg=ACCENT,
    fg="white",
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    padx=20,
    command=mesaj_gonder,
    cursor="hand2"
)

gonder_butonu.pack(
    side="right",
    padx=10,
    pady=10
)

# ==========================================
# ENTER İLE GÖNDERME
# ==========================================

def enter_tusu(event):

    if not (event.state & 0x0001):
        mesaj_gonder()
        return "break"


mesaj_alani.bind("<Return>", enter_tusu)

# ==========================================
# KARŞILAMA MESAJI
# ==========================================

mesaj_ekle(
    "KZ AI Lite",
    "Merhaba! Ben KZ AI Lite. Sana nasıl yardımcı olabilirim?"
)

# ==========================================
# UYGULAMAYI BAŞLAT
# ==========================================

root.mainloop()
