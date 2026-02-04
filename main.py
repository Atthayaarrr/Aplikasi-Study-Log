catatan = []
favorit = []

def tambah_catatan():
    print("\nTambah Catatan Belajar")
    mapel = input("Masukkan mata pelajaran: ").strip()
    topik = input("Masukkan topik: ").strip()
    while True:
        durasi_input = input("Masukkan durasi belajar (menit): ").strip()
        if not durasi_input:
            print("Durasi tidak boleh kosong. Silakan masukkan angka (menit).")
            continue
        try:
            durasi = int(durasi_input)
            if durasi <= 0:
                print("Durasi harus lebih dari 0.")
                continue
            break
        except ValueError:
            print("Masukkan angka valid untuk durasi (contoh: 30)")

    # Simpan sebagai dictionary agar mudah dipahami pemula
    entry = {
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi
    }
    catatan.append(entry)
    print("Catatan berhasil ditambahkan!\n")

def lihat_catatan():
    if not catatan:
        print("\nBelum ada catatan belajar.")
        return
    # Tentukan lebar kolom berdasarkan data saat ini (agar rapi)
    mapel_header = "Mata Pelajaran"
    topik_header = "Topik"
    durasi_header = "Durasi"
    fav_header = "Fav"

    mapel_w = max(len(mapel_header), *(len(c.get('mapel', '')) for c in catatan))
    topik_w = max(len(topik_header), *(len(c.get('topik', '')) for c in catatan))
    durasi_w = max(len(durasi_header), *(len(str(c.get('durasi', ''))) for c in catatan))
    no_w = len(str(len(catatan)))
    fav_w = len(fav_header)

    print("\nDaftar Catatan Belajar:")
    header = f"{'No':<{no_w}}  {fav_header:<{fav_w}}  {mapel_header:<{mapel_w}}  {topik_header:<{topik_w}}  {durasi_header:>{durasi_w}}"
    print(header)
    print('-' * len(header))

    for i, c in enumerate(catatan, start=1):
        m = c.get('mapel') or '-'
        t = c.get('topik') or '-'
        d = c.get('durasi')
        is_fav = '*' if m in favorit else ''
        print(f"{i:<{no_w}}  {is_fav:<{fav_w}}  {m:<{mapel_w}}  {t:<{topik_w}}  {d:>{durasi_w}} menit")

def tambah_favorit():
    print("\nTambah Mapel Favorit")
    nama = input("Masukkan nama mata pelajaran: ").strip()
    if not nama:
        print("Nama mapel tidak boleh kosong.")
        return
    if nama in favorit:
        print("Mapel sudah ada di favorit.")
        return
    favorit.append(nama)
    print(f"\n'{nama}' ditambahkan ke favorit.")

def hapus_favorit():
    if not favorit:
        print("\nBelum ada mapel favorit.")
        return
    print("\nDaftar Mapel Favorit:")
    for i, m in enumerate(favorit, start=1):
        print(f"{i}. {m}")
    idx = input("Masukkan nomor mapel yang ingin dihapus (atau kosong untuk batal): ").strip()
    if not idx:
        print("Batal.")
        return
    try:
        k = int(idx)
        if 1 <= k <= len(favorit):
            removed = favorit.pop(k-1)
            print(f"'{removed}' telah dihapus dari favorit.")
        else:
            print("Nomor tidak valid.")
    except ValueError:
        print("Masukkan nomor yang valid.")

def lihat_favorit():
    if not favorit:
        print("\nBelum ada mapel favorit.")
        return
    print("\nMapel Favorit:")
    for i, m in enumerate(favorit, start=1):
        print(f"{i}. {m}")

def total_waktu():
    if not catatan:
        print("\nTotal waktu: 0 menit")
        return

    total = sum(c.get('durasi', 0) for c in catatan)
    jam = total // 60
    menit = total % 60
    if jam > 0:
        print(f"\nTotal waktu belajar: {jam} jam {menit} menit ({total} menit)")
    else:
        print(f"\nTotal waktu belajar: {menit} menit")

def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Keluar")
    print("5. mapel favorit")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        print("Terima kasih, terus semangat belajar!")
    elif pilihan == "5":
        print("\n=== Menu Favorit ===")
        print("a. Lihat mapel favorit")
        print("b. Tambah mapel favorit")
        print("c. Hapus mapel favorit")
        sub_pilihan = input("Pilih menu favorit: ").strip().lower()
        if sub_pilihan == "a":
            lihat_favorit()
        elif sub_pilihan == "b":
            tambah_favorit()
        elif sub_pilihan == "c":
            hapus_favorit()
        else:
            print("Pilihan favorit tidak valid")
    elif pilihan == "4":
        break
    else:
        print("Pilihan tidak valid")