import requests
import time

def garis():
    print("═" * 45)

def loading(teks):
    print(teks, end="")
    for _ in range(3):
        time.sleep(0.4)
        print(".", end="")
    print("\n")

print("👋 Assalamu’alaikum!")
print("🤖 Selamat datang di Aplikasi Jadwal Sholat")
garis()

kota = input("🏙️  Masukkan nama kota kamu: ")
print(f"📍 Kota terpilih: {kota}")
garis()

print("📅 Pilih jadwal yang ingin ditampilkan:")
print("1️⃣  Hari ini")
print("2️⃣  Besok")

pilih = input("👉 Masukkan pilihan (1/2): ")
garis()

if pilih == "1":
    url = "https://api.aladhan.com/v1/timingsByCity"
    loading("⏳ Mengambil jadwal sholat hari ini")
elif pilih == "2":
    url = "https://api.aladhan.com/v1/timingsByCity/next"
    loading("⏳ Mengambil jadwal sholat besok")
else:
    print("❌ Pilihan tidak valid!")
    print("🙏 Silakan jalankan ulang program.")
    exit()

params = {  
    "city": kota,
    "country": "Indonesia",
    "method": 20
}

try:
    response = requests.get(url, params=params)
    data = response.json()

    timings = data["data"]["timings"]
    hijri = data["data"]["date"]["hijri"]["date"]

    print("✅ Data berhasil diambil!")
    garis()
    print("🕌 JADWAL SHOLAT")
    garis()
    print(f"📍 Kota        : {kota}")
    print(f"🗓️  Tgl Hijriah : {hijri}")
    print("-" * 45)
    print(f"🌄 Subuh      : {timings['Fajr']}")
    print(f"☀️  Dzuhur    : {timings['Dhuhr']}")
    print(f"🌤️  Ashar     : {timings['Asr']}")
    print(f"🌇 Maghrib   : {timings['Maghrib']}")
    print(f"🌙 Isya      : {timings['Isha']}")
    garis()
    print("🤲 Jangan lupa sholat tepat waktu ya!")
    print("✨ Terima kasih sudah menggunakan aplikasi ini")

except:
    print("❌ Yahh, terjadi kesalahan 😢")
    print("🔎 Pastikan nama kota benar & ada koneksi internet")
