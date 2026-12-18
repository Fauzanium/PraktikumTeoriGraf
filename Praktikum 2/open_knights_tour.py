# OPEN KNIGHT'S TOUR - 8x8
# Menggunakan Warnsdorff's Rule dengan Backtracking.

UKURAN = 8

# Delapan kemungkinan gerakan kuda: (perubahan baris, perubahan kolom)
GERAK_KUDA = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1)
]

# Posisi awal kuda (indeks dimulai dari 0).
# (0, 0) berarti baris pertama, kolom pertama.
BARIS_AWAL = 0
KOLOM_AWAL = 0


def di_dalam_papan(baris, kolom):
    """Memeriksa apakah posisi masih berada di papan 8x8."""
    return 0 <= baris < UKURAN and 0 <= kolom < UKURAN


def daftar_kandidat(posisi, dikunjungi):
    """
    Menghasilkan langkah yang belum dikunjungi.
    Kandidat diurutkan berdasarkan jumlah langkah lanjutan paling sedikit
    (Warnsdorff's Rule).
    """
    baris, kolom = posisi
    kandidat = []

    for delta_baris, delta_kolom in GERAK_KUDA:
        b = baris + delta_baris
        k = kolom + delta_kolom

        if di_dalam_papan(b, k) and (b, k) not in dikunjungi:
            # Hitung berapa kotak berikutnya yang masih bisa dituju dari
            # kandidat ini, tanpa melewati kotak yang sudah dikunjungi.
            jumlah_lanjutan = 0

            for db, dk in GERAK_KUDA:
                nb = b + db
                nk = k + dk
                if di_dalam_papan(nb, nk) and (nb, nk) not in dikunjungi:
                    jumlah_lanjutan += 1

            kandidat.append((jumlah_lanjutan, b, k))

    # Prioritaskan kotak dengan pilihan langkah lanjutan paling sedikit.
    kandidat.sort()
    return kandidat


def cari_tur(posisi, dikunjungi, rute):
    """
    Pencarian DFS dengan backtracking.
    Berhasil jika seluruh 64 kotak sudah masuk ke dalam rute.
    """
    if len(rute) == UKURAN * UKURAN:
        return True

    kandidat = daftar_kandidat(posisi, dikunjungi)

    for _, baris, kolom in kandidat:
        langkah = (baris, kolom)

        # Coba mengunjungi kotak kandidat.
        dikunjungi.add(langkah)
        rute.append(langkah)

        if cari_tur(langkah, dikunjungi, rute):
            return True

        # Jika jalan buntu, batalkan langkah dan coba kandidat lain.
        rute.pop()
        dikunjungi.remove(langkah)

    return False


def tampilkan_hasil(rute):
    """Menampilkan nomor urutan kunjungan pada papan 8x8."""
    papan = [[0 for _ in range(UKURAN)] for _ in range(UKURAN)]

    for nomor, (baris, kolom) in enumerate(rute, start=1):
        papan[baris][kolom] = nomor

    print("\nPapan hasil Open Knight's Tour (angka = urutan kunjungan):")
    print("     " + " ".join(f"{kolom + 1:2}" for kolom in range(UKURAN)))

    for i, baris in enumerate(papan):
        print(f"{i + 1:2} | " + " ".join(f"{nilai:2}" for nilai in baris))

    print("\nUrutan koordinat (baris, kolom), indeks 1 sampai 8:")
    for nomor, (baris, kolom) in enumerate(rute, start=1):
        print(f"{nomor:2}. ({baris + 1}, {kolom + 1})")


def validasi_rute(rute):
    """Memastikan 64 kotak unik dan setiap perpindahan adalah langkah kuda."""
    if len(rute) != UKURAN * UKURAN or len(set(rute)) != UKURAN * UKURAN:
        return False

    for i in range(len(rute) - 1):
        b1, k1 = rute[i]
        b2, k2 = rute[i + 1]
        selisih = (abs(b2 - b1), abs(k2 - k1))

        if selisih not in ((1, 2), (2, 1)):
            return False

    # Open tour tidak mensyaratkan langkah terakhir kembali ke awal.
    return True


def main():
    posisi_awal = (BARIS_AWAL, KOLOM_AWAL)

    if not di_dalam_papan(*posisi_awal):
        print("Posisi awal berada di luar papan.")
        return

    rute = [posisi_awal]
    dikunjungi = {posisi_awal}

    if cari_tur(posisi_awal, dikunjungi, rute):
        print("SOLUSI DITEMUKAN!")
        print(f"Jumlah kotak yang dikunjungi: {len(rute)} dari 64")
        print(f"Posisi awal: ({BARIS_AWAL + 1}, {KOLOM_AWAL + 1})")
        print(f"Posisi akhir: ({rute[-1][0] + 1}, {rute[-1][1] + 1})")
        print(f"Validasi rute: {'BERHASIL' if validasi_rute(rute) else 'GAGAL'}")
        tampilkan_hasil(rute)
    else:
        print("Tidak ditemukan rute dari posisi awal tersebut.")


if __name__ == "__main__":
    main()
