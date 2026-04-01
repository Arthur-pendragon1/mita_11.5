import datetime
import re
import logging

# Optional imports with fallbacks
try:
    import wikipedia
    wikipedia.set_lang("id")
    WIKI_AVAILABLE = True
except ImportError:
    WIKI_AVAILABLE = False

from mita_guard import (
    get_system_status, get_network_status, check_auth_failures,
    block_ip, get_security_summary, get_detailed_security_report, guard_loop
)

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Global untuk interval patroli
patrol_interval = 60  # default 60 detik


def search_internet(query):
    if not WIKI_AVAILABLE:
        return "Pencarian internet tidak tersedia: wikipedia library tidak terinstall."

    try:
        result = wikipedia.summary(query, sentences=2)
        return result
    except Exception as e:
        logging.warning(f"Wikipedia search failed: {e}")
        return f"Maaf, pencarian '{query}' gagal. Coba kata kunci lain."


def process(text):
    if not text:
        return "Maaf, saya tidak mendengar apa-apa."

    text = text.lower().strip()

    # Salam dan waktu
    if any(word in text for word in ["halo", "hai", "hi", "selamat pagi", "selamat siang"]):
        return "Halo! Ada yang bisa saya bantu?"

    if "jam berapa" in text or "waktu" in text:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"Sekarang jam {now}"

    # Info tentang diri
    if "siapa kamu" in text or "siapa yang membuatmu" in text:
        return "Saya MITA, AI asisten yang dibuat oleh Rifqi. Saya bisa membantu dengan informasi, keamanan server, dan percakapan."

    # Fitur
    if any(word in text for word in ["fitur", "apa saja", "bisa apa", "kemampuan"]):
        return (
            "Saya bisa:\n"
            "1. Menjawab salam dan waktu\n"
            "2. Memberi info dari Wikipedia\n"
            "3. Menggerakkan UI animasi\n"
            "4. Membaca teks dengan suara\n"
            "5. Memantau keamanan server\n"
            "6. Blokir IP jika diperlukan\n"
            "Tanyakan saja!"
        )

    # Bantuan
    if any(word in text for word in ["bantuan", "tolong", "help"]):
        return (
            "Gunakan kata kunci jelas seperti:\n"
            "- 'jam berapa' untuk waktu\n"
            "- 'cari [topik]' untuk info Wikipedia\n"
            "- 'patroli server' untuk cek keamanan\n"
            "- 'blokir ip 1.2.3.4' untuk blokir IP\n"
            "- 'fitur' untuk daftar kemampuan"
        )

    # Keamanan server
    if any(word in text for word in ["patroli", "keamanan", "server"]):
        if any(word in text for word in ["detail", "apa yang membuat", "kenapa", "mengapa"]):
            return get_detailed_security_report()
        elif "setiap" in text:
            match = re.search(r"setiap\s+(\d+)\s+menit", text)
            if match:
                global patrol_interval
                patrol_interval = int(match.group(1)) * 60
                logging.info(f"Patrol interval set to {patrol_interval} seconds")
                return f"Patroli diatur setiap {match.group(1)} menit. Mulai patroli sekarang."
            else:
                return "Format tidak jelas. Gunakan: 'patroli setiap X menit'"
        else:
            return get_security_summary()

    # Blokir IP
    if "blokir ip" in text:
        match = re.search(r"blokir ip\s+([0-9]{1,3}(?:\.[0-9]{1,3}){3})", text)
        if match:
            result = block_ip(match.group(1))
            logging.info(f"Block IP attempt: {result}")
            return result
        return "Format IP tidak valid. Gunakan: 'blokir ip 192.168.1.1'"

    # Pencarian internet
    if text.startswith("cari "):
        query = text[5:].strip()
        if query:
            return search_internet(query)
        return "Apa yang ingin dicari? Gunakan: 'cari [topik]'"

    # Fallback
    return (
        "Maaf, saya belum paham. Coba tanyakan dengan kata kunci seperti 'fitur', 'bantuan', "
        "atau 'cari [sesuatu]'. Saya bisa membantu dengan informasi dan keamanan server!"
    )
