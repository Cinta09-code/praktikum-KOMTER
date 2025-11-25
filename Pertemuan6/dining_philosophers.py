import threading
import time
import random

# Ada 5 garpu (lock)
forks = [threading.Lock() for _ in range(5)]

# Jumlah makan setiap filsuf
MEALS = 3

def philosopher(id):
    left = id
    right = (id + 1) % 5

    # Terapkan lock ordering (ambil garpu nomor kecil dulu)
    first = min(left, right)
    second = max(left, right)

    for meal_count in range(MEALS):
        print(f"Filsuf {id} sedang berpikir...")
        time.sleep(random.uniform(0.5, 1.5))

        print(f"Filsuf {id} mencoba mengambil garpu {first}...")
        with forks[first]:
            print(f"Filsuf {id} memegang garpu {first}")

            print(f"Filsuf {id} mencoba mengambil garpu {second}...")
            with forks[second]:
                print(f"Filsuf {id} memegang garpu {second}")
                print(f"Filsuf {id} sedang makan ({meal_count+1}/{MEALS})...")
                time.sleep(random.uniform(0.5, 1.5))
                print(f"Filsuf {id} selesai makan dan meletakkan garpu\n")

# Buat 5 thread untuk 5 filsuf
threads = []
for i in range(5):
    t = threading.Thread(target=philosopher, args=(i,))
    threads.append(t)
    t.start()

# Tunggu semua thread selesai
for t in threads:
    t.join()

print("Semua filsuf selesai makan.")
