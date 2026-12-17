"""Logika rekap presensi: hitung, susun, filter, dan format tabel."""

BATAS_KEHADIRAN = 75.0  # persen; mahasiswa dengan nilai < batas dianggap kurang


# ---------------------------------------------------------------------------
# FUNGSI 2: hitung persentase
# ---------------------------------------------------------------------------
def hitung_persentase(hadir, total_pertemuan):
    """Menghitung persentase kehadiran satu mahasiswa.

    Kontrak:
        Prasyarat : total_pertemuan > 0 dan 0 <= hadir <= total_pertemuan.
        Pascasyarat: mengembalikan float pada rentang 0.0 sampai 100.0.
    """
    return hadir * 100 / total_pertemuan


# ---------------------------------------------------------------------------
# FUNGSI 3: susun rekap
# ---------------------------------------------------------------------------
def buat_rekap(data_hadir, total_pertemuan):
    """Mengubah dictionary {nama: jumlah_hadir} menjadi list rekap.

    Kontrak:
        Prasyarat : data_hadir adalah dict nama(str) -> hadir(int);
                    total_pertemuan > 0; setiap hadir berada di 0..total_pertemuan.
        Pascasyarat: mengembalikan list of dict berisi kunci 'nama', 'hadir',
                     'persen', terurut menurut nama. Data kosong -> list kosong.
    """
    rekap = []
    for nama in sorted(data_hadir, key=str.lower):
        hadir = data_hadir[nama]
        rekap.append({
            "nama": nama,
            "hadir": hadir,
            "persen": hitung_persentase(hadir, total_pertemuan),
        })
    return rekap


# ---------------------------------------------------------------------------
# FUNGSI 4: filter di bawah batas
# ---------------------------------------------------------------------------
def cari_di_bawah_batas(rekap, batas=BATAS_KEHADIRAN):
    """Memilih mahasiswa yang persentase kehadirannya di bawah batas.

    Kontrak:
        Prasyarat : rekap adalah list of dict hasil buat_rekap().
        Pascasyarat: mengembalikan list baru; elemen dengan persen < batas
                     (tepat 75% TIDAK termasuk). Rekap kosong -> list kosong.
    """
    return [m for m in rekap if m["persen"] < batas]


# ---------------------------------------------------------------------------
# FUNGSI 5: tampilkan tabel
# ---------------------------------------------------------------------------
def format_tabel(rekap, total_pertemuan):
    """Menyusun tabel rekap sebagai string.

    Kontrak:
        Prasyarat : rekap adalah list of dict hasil buat_rekap().
        Pascasyarat: mengembalikan str (tidak mencetak apa pun).
                     Rekap kosong -> str berisi pesan 'tidak ada data'.
    """
    if not rekap:
        return "  (tidak ada data)"
    lebar = max(len(m["nama"]) for m in rekap)
    lebar = max(lebar, 4)
    baris = [f"  {'No':<4}{'Nama':<{lebar}}  {'Hadir':>9}  {'Persen':>7}",
             "  " + "-" * (4 + lebar + 2 + 9 + 2 + 7)]
    for i, m in enumerate(rekap, start=1):
        hadir = f"{m['hadir']}/{total_pertemuan}"
        baris.append(f"  {i:<4}{m['nama']:<{lebar}}  {hadir:>9}  {m['persen']:>6.1f}%")
    return "\n".join(baris)
