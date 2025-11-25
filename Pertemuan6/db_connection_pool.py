import threading
import time
import random

# Maksimal 3 koneksi database bersamaan
db_pool = threading.Semaphore(3)

def akses_database(user):
    print(f"{user} menunggu koneksi database...")

    # Coba ambil slot koneksi
    with db_pool:
        print(f"{user} mendapatkan koneksi database!")
        waktu_query = random.randint(1, 2)
        time.sleep(waktu_query)
        print(f"{user} selesai query dalam {waktu_query} detik!")

# Daftar user
users = ["User1", "User2", "User3", "User4", "User5", "User6"]

threads = []

# Jalankan 6 user
for u in users:
    t = threading.Thread(target=akses_database, args=(u,))
    threads.append(t)
    t.start()

# Tunggu semua selesai
for t in threads:
    t.join()

print("\nSemua user selesai menggunakan database!")
