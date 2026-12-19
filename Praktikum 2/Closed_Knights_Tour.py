# CLOSED KNIGHT'S TOUR - 8x8
# Menggunakan Warnsdorff's Rule dengan Backtracking dan Pruning.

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


def is_adjacent(square_a, square_b):
    """Checks whether two squares are connected by a single legal knight move."""
    delta = (abs(square_a[0] - square_b[0]), abs(square_a[1] - square_b[1]))
    return delta in ((1, 2), (2, 1))


def can_close_tour(current_pos, visited, start_pos):
    if len(visited) == UKURAN * UKURAN:
        return True

    start_row, start_col = start_pos
    has_start_exit = any(
        di_dalam_papan(start_row + d_row, start_col + d_col)
        and (
            (start_row + d_row, start_col + d_col) not in visited
            or (start_row + d_row, start_col + d_col) == current_pos
        )
        for d_row, d_col in GERAK_KUDA
    )
    if not has_start_exit:
        return False

    for row in range(UKURAN):
        for col in range(UKURAN):
            if (row, col) in visited:
                continue
            degree = sum(
                1 for d_row, d_col in GERAK_KUDA
                if di_dalam_papan(row + d_row, col + d_col)
                and (
                    (row + d_row, col + d_col) not in visited
                    or (row + d_row, col + d_col) in (current_pos, start_pos)
                )
            )
            if degree < 2 and not (degree == 1 and len(visited) == UKURAN * UKURAN - 1):
                return False

    return True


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
            jumlah_lanjutan = 0

            for db, dk in GERAK_KUDA:
                nb = b + db
                nk = k + dk
                if di_dalam_papan(nb, nk) and (nb, nk) not in dikunjungi:
                    jumlah_lanjutan += 1

            kandidat.append((jumlah_lanjutan, b, k))

    kandidat.sort()
    return kandidat


def cari_tur(posisi, dikunjungi, rute, posisi_awal):
    """
    Pencarian DFS dengan backtracking dan pruning.
    Berhasil jika seluruh 64 kotak sudah dikunjungi DAN kotak terakhir
    adjacent dengan posisi_awal.
    """
    if len(rute) == UKURAN * UKURAN:
        return is_adjacent(posisi, posisi_awal)

    kandidat = daftar_kandidat(posisi, dikunjungi)

    for _, baris, kolom in kandidat:
        langkah = (baris, kolom)

        dikunjungi.add(langkah)
        rute.append(langkah)

        if can_close_tour(langkah, dikunjungi, posisi_awal):
            if cari_tur(langkah, dikunjungi, rute, posisi_awal):
                return True

        rute.pop()
        dikunjungi.remove(langkah)

    return False


def tampilkan_hasil(rute):
    """Menampilkan papan hasil Closed Knight's Tour berukuran 8x8."""
    papan = [[0 for _ in range(UKURAN)] for _ in range(UKURAN)]

    for nomor, (baris, kolom) in enumerate(rute, start=1):
        papan[baris][kolom] = nomor

    print("\nPapan hasil Closed Knight's Tour (angka = urutan kunjungan):")
    garis = "   +" + "----+" * UKURAN
    print("    " + "".join(f"{kolom + 1:^5}" for kolom in range(UKURAN)))
    print(garis)

    for i, baris in enumerate(papan):
        print(f"{i + 1:2} |" + "".join(f" {nilai:2} |" for nilai in baris))
        print(garis)


def validasi_rute(rute):
    """
    Memastikan 64 kotak unik, setiap perpindahan adalah langkah kuda,
    dan kotak terakhir adjacent dengan kotak awal.
    """
    if len(rute) != UKURAN * UKURAN or len(set(rute)) != UKURAN * UKURAN:
        return False

    for i in range(len(rute) - 1):
        if not is_adjacent(rute[i], rute[i + 1]):
            return False

    return is_adjacent(rute[-1], rute[0])


def main():
    posisi_awal = (BARIS_AWAL, KOLOM_AWAL)

    if not di_dalam_papan(*posisi_awal):
        print("Posisi awal berada di luar papan.")
        return

    rute = [posisi_awal]
    dikunjungi = {posisi_awal}

    if cari_tur(posisi_awal, dikunjungi, rute, posisi_awal):
        print("SOLUSI DITEMUKAN!")
        print(f"Jumlah kotak yang dikunjungi: {len(rute)} dari 64")
        print(f"Posisi awal: ({BARIS_AWAL + 1}, {KOLOM_AWAL + 1})")
        print(f"Posisi akhir: ({rute[-1][0] + 1}, {rute[-1][1] + 1})")
        print(f"Kotak akhir bertetangga dengan awal: {'YA' if is_adjacent(rute[-1], rute[0]) else 'TIDAK'}")
        print(f"Validasi rute: {'BERHASIL' if validasi_rute(rute) else 'GAGAL'}")
        tampilkan_hasil(rute)
    else:
        print("Tidak ditemukan rute tertutup dari posisi awal tersebut.")


if __name__ == "__main__":
    main()
