import threading
import time

rekening_A = threading.Lock()
rekening_B = threading.Lock()

def transfer_dengan_ordering(dari, ke, jumlah):
    """Transfer dengan urutan lock konsisten"""
    
    # KUNCI: Semua thread HARUS mengambil Lock A dulu, baru Lock B
    print(f"Transfer {dari}->{ke}: Mengunci A dulu...")
    with rekening_A:
        print(f"Transfer {dari}->{ke}: A terkunci!")
        time.sleep(0.3)

        print(f"Transfer {dari}->{ke}: Mengunci B...")
        with rekening_B:
            print(f"Transfer {dari}->{ke}: Berhasil! Rp{jumlah}\n")

# Jalankan thread
t1 = threading.Thread(target=transfer_dengan_ordering, args=("A", "B", 100))
t2 = threading.Thread(target=transfer_dengan_ordering, args=("B", "A", 50))

t1.start()
t2.start()

t1.join()
t2.join()

print("SUKSES! Tidak ada deadlock karena urutan lock sama")
