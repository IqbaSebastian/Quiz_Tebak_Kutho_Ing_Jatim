import os
import random
import textwrap
import webbrowser
import difflib

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def header():
    print(CYAN + "=" * 60)
    print("📍 QUIZ TEBAK KUTHA ING JATIM 📍".center(60))
    print("=" * 60 + RESET)

total_score = 0

town_random = {
    'surabaya': [
        'KUTHA KUWI DIJULUKI KUTHA PAHLAWAN.',
        'DUWE JEMBATAN SING NYAMBUNG KARO PULO MADURA.',
        'DUWE BANDAR UDARA INTERNASIONAL JUANDA.',
        'DINA DHEDENE KUTHA KUWI TANGGAL 31 MEI.',
        'WATES WILAYAH SISIH KIDUL YAIKU KABUPATEN SIDOARJO.',
        'CACAHE WARGA KUTHA KUWI 2,88 YUTA JIWA.',
        'DUWE 31 KECAMATAN.',
        'Surabaya iku ibukuthane Provinsi Jawa Timur sing misuwur dadi Kutha Pahlawan amarga kedadeyan 10 November 1945. Jeneng kutha iki asale saka legenda iwak Sura lan baya. Surabaya uga duwe Jembatan Suramadu, Kebon Binatang Surabaya, lan misuwur karo panganan rawon lan lontong balap.',
        'https://id.wikipedia.org/wiki/Surabaya'
    ],

    'probolinggo': [
        'PANGGONANE SUKU TENGGER.',
        'KUTHA GEDHE KAPING PAPAT ING JAWA TIMUR.',
        'DIKENAL MINANGKA GAPURA TUMUJU GUNUNG BROMO.',
        'DIJULUKI MINANGKA KUTHA MANGGA.',
        'DUWE SALAH SIJI PELABUHAN GEDHE ING JAWA TIMUR.',
        'SALAH SIJI PANGANAN SING MISUWUR YAIKU KEPITING OLOK.',
        'ANA PATUNG KUDA CIPTA WILAHA.',
        'Kutha pesisir sing dadi lawang mlebu utama tumuju Gunung Bromo. Misuwur karo Mangga Manalagi lan Anggur, lan uga minangka perpaduan antarane kutha pelabuhan, tetanen, lan wisata gunung.',
        'https://id.wikipedia.org/wiki/Kota_Probolinggo'
    ],

    'pasuruan': [
        'KUTHA KELAIRANE ERNEST DOUWES DEKKER.',
        'DUWE TRADISI YAIKU TRADISI MANTEN SAPI.',
        'DIKENAL MINANGKA KUTHA SANTRI.',
        'PUSAT DADAGANGAN WIWIT JAMAN KOLONIAL NGANTI SAIKI.',
        'DUWE PERGURUAN SILAT KUNTU MANCILAN SING WIS DEDIRIKAKE WIWIT JAMAN KOLONIAL.',
        'KUTHA IKI DEDIRIKAKE TANGGAL 8 FEBRUARI 1686.',
        'PUSAT INDUSTRI GULA WIWIT JAMAN KONGSI VOC.',
        'Kutha pesisir sing duwe sajarah dawa lan dadi bandar dagang wiwit jaman kerajaan, kanthi warisan budaya sing kuwat lan industri pangolahan sing terus maju.',
        'https://id.wikipedia.org/wiki/Kota_Pasuruan'
    ],

    'mojokerto': [
        'DUWE KESENIAN YAIKU LUDRUK.',
        'DADI PANGGONAN TUMBUHE IR SOEKARNO.',
        'KUTHA PALING CILIK ING PULO JAWA.',
        'DADI PUSATE KERAJAAN MAJAPAHIT.',
        'MISUWUR KARO CEMILAN KHASNE YAIKU ONDE-ONDE.',
        'WATES WILAYAH SISIH LOR YAIKU KALI BRANTAS.',
        'SALAH SIJI PANGANAN KHASNE YAIKU SAMBEL WADER.',
        'Mojokerto nduwe sesambungan erat karo pusat Kerajaan Majapahit lan saiki berkembang dadi kutha industri sepatu lan tekstil.',
        'https://id.wikipedia.org/wiki/Kota_Mojokerto'
    ],

    'batu': [
        'SALAH SIJI KULINER KHASNE YAIKU PECEL KAWI.',
        'SALAH SIJI KUTHA SING PALING ADHEM ING INDONESIA.',
        'DUWE DESTINASI WISATA SING MISUWUR KAYA JATIM PARK 1, 2, 3.',
        'DIJULUKI MINANGKA SWISS CILIK ING PULO JAWA.',
        'ANA CANDHI SIJI-WAE YAIKU CANDHI SONGGORITI.',
        'KUTHA IKI DIPLENGKAPI TELUNG GUNUNG GEDHE (PANDERMAN, ARJUNO, WELIRANG).',
        'MISUWUR KARO PRODUK APEL.',
        'Batu dikenal minangka kutha wisata pegunungan sing udharane seger, pusat apel, lan dadi papane Jatim Park, Museum Angkut, uga macem-macem wisata alam liyane.',
        'https://id.wikipedia.org/wiki/Kota_Batu'
    ],
    'malang': [
        'DUWE KESENIAN YAIKU TARI TOPENG.',
        'DIJULUKI MINANGKA KUTHA APEL.',
        'DIJULUKI MINANGKA KUTHA PENDHIDIKAN.',
        'DUWE BASA KHAS MASYARAKAT YAIKU BASA WALIKAN.',
        'DUWE 5 KECAMATAN.',
        'DIJULUKI KUTHA BUNGA.',
        'KUTHA KUWI MAPAN ING DATARAN DHUWUR.',
        'Malang dikenal minangka "Parijs van Oost-Java" amarga udharane sing seger lan kaendahan alame. Kutha iki dadi pusat pendhidhikan gedhe ing Jawa Timur lan dadi lawang mlebu wisata tumuju Bromo lan Kutha Batu.',
        'https://id.wikipedia.org/wiki/Kota_Malang'
    ],
    'madiun': [
    'PRODUK UNGGULAN KUTHA KUWI YAIKU BREM.',
    'PANGANAN KHAS SING MISUWUR YAIKU PECEL.',
    'KUTHA KUWI DIJULUKI KUTHA PENDEKAR.',
    'DADI PUSAT INDUSTRI KRETA API.',
    'DINA DHEDENE KUTHA KUWI TANGGAL 20 JUNI.',
    'DUWE KESENIAN ARANE DONGKREK.',
    'JENENG ASLI KUTHA KUWI YAIKU PURBAYA.',
    'Kutha iki dikenal nganggo julukan "Kutha Gadis" lan dadi sentra kuliner Nasi Pecel Madiun sing misuwur ing saindenging Nusantara. Kutha iki nduwe sajarah wigati (Peristiwa 1948) lan nduweni peran minangka pusat industri manufaktur lan perkeretaapian ing sisih kulon Jawa Timur.',
    'https://id.wikipedia.org/wiki/Kota_Madiun'
    ],
    'kediri': [
    'DUWE NAMUNG 3 KECAMATAN.',
    'ANA PUSAT PELATIHAN BASA INGGRIS (KAMPUNG INGGRIS).',
    'DUWE PABRIK ROKOK PALING GEDHE ING INDONESIA.',
    'DUWE PONDHOK PESANTREN PALING TUWA ING INDONESIA.',
    'MAPAN ING DAERAH SING DILIWATI KALI BRANTAS.',
    'CACAHE PENDHUK KUTHA KUWI 289.418 JIWA.',
    'DIJULUKI KUTHA TAHU.',
    'Kediri dikenal minangka pusat Kerajaan Kediri sing legendaris ing jaman mbiyen. Saiki Kediri dadi salah siji pusat ekonomi penting ing Jawa Timur. Kutha iki misuwur amarga dadi produsen rokok kretek raksasa lan sentra kuliner Tahu Kuning (Tahu Takwa). Kediri, sing mapan ing pinggiran Kali Brantas, dadi perpaduan antarane sajarah kuna lan kekuwatan industri modern.',
    'https://id.wikipedia.org/wiki/Kota_Kediri'
    ],
    'blitar': [
    'KUTHA KUWI DIJULUKI KUTHA PROKLAMATOR.',
    'DUWE NAMUNG 3 KECAMATAN.',
    'SALAH SIJI DAERAH PANGHASIL COKLAT PALING GEDHE ING JAWA TIMUR.',
    'DINA DHEDENE KUTHA KUWI TANGGAL 1 APRIL.',
    'KUTHA SING DADI PANGGONAN PAMAKAMANE PRESIDEN RI KAPISAN.',
    'CACAHE PENDHUK KUTHA KUWI 160.539 JIWA.',
    'DIJULUKI KUTHA KOI.',
    'Blitar dikenal minangka Kutha Proklamator, amarga ing kutha iki dimakamke Ir. Soekarno, Proklamator lan Presiden pisanan Republik Indonesia. Kutha iki uga dadi saksi bisu Pemberontakan PETA nglawan Jepang. Mapan ing sikile Gunung Kelud, Blitar dadi tujuan penting kanggo napak tilas sajarah nasionalisme Indonesia.',
    'https://id.wikipedia.org/wiki/Kota_Blitar'
    ]
}
def clear_input(input):
    input = input.lower()
    remove_words = ["kota", "kutha", "kabupaten"]
    for word in remove_words:
        input = input.replace(word, "")
    return input.strip()

def typo(answer, key):
    return difflib.SequenceMatcher(None, answer, key).ratio() >= 0.8

def start():
    town_choice = random.choice(list(town_random.keys()))
    data = town_random[town_choice]
    clue = data[:7] 
    funfact = data[7]
    url = data[8]
    chance = 3
    score = 0
    print(GREEN + f"\nTEBAK JENENG KUTHA! KOWE DUWE {chance} KESEMPATAN.\n" + RESET)
    while chance > 0:
        clue_random = random.choice(clue)
        print(YELLOW + "CLUE ➜ " + clue_random + RESET)
        answer = input("LEBOKNHO WANGSULANMU : ").lower()
        answer = clear_input(answer)
        if answer == town_choice or typo(answer, town_choice):
            print(GREEN + "\n🎉 SELAMAT! WANGSULANMU BENER! 🎉\n" + RESET)
            print(f"✨ Funfact ngenani {town_choice.upper()} ✨\n")
            print(textwrap.fill(funfact, width=60))
            print(f"\n🔗 Info lengkap: {BLUE}{url}{RESET}")
            while True:
                open_site = input("\nKepengin mbukak URL kuwi? (Y/N): ").lower()
                match open_site:
                    case "y":
                        print("Mbukak browser...")
                        webbrowser.open(url)
                        break
                    case "n":
                        pass
                        break
                    case _:
                        print(RED + "Prentah ora valid!\n" + RESET)
            score += 20
            return score
        else:
            chance -= 1
            print(RED + f"❌ SALAH! KESEMPATAN SING ISIH KARI: {chance}\n" + RESET)
    print(RED + f"\n😢 KESEMPATAN WIS ENTEK! WANGSULANE YAIKU: {town_choice.upper()}\n" + RESET)
    return score - 10

header()
user = input(" SAPA JENENGMU : ")
print(f"\nHalo, {user}! Sugeng rawuh ing Kuis 'Tebak Kutha Ing Jatim'!")

while True:
    print(f"⭐ Skor panjenengan saiki. : {total_score}\n")
    while True:
        choice = input("Apa panjenengan kepengin main? (Y/N): ").lower()
        if choice in ("y", "n"):
            break
        print(RED + "Prentah ora valid!\n" + RESET)
    match choice:
        case "y":
            total_score += start()
        case "n":
            print(GREEN + f"\nTotal skor panjenengan : {total_score}" + RESET)
            print("MATUR NUWUN")

            while True:
                feedback_input = input("Apa panjenengan kepengin menehi feedback kanggo game iki? (Y/N)").lower()                
                if feedback_input in ("y", "n"):
                    break

                print(RED + "Prentah ora valid!\n" + RESET)
            if feedback_input == "y":
                feedback = input("\nWenehana feedback kanggo game iki : ")
            else:
                print("Matur nuwun wis main game iki.")
                feedback = " "
            break

with open("DATA_USER.txt", "a") as file:
    file.write(f"Nama Pemain       : {user}\n")
    file.write(f"Score Pemain      : {total_score}\n")
    file.write(f"Feedback Pemain   : {feedback}\n")
    file.write("-" * 40 + "\n")