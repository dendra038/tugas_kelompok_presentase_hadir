"""Rekap Presensi Mahasiswa.

Fitur: hitung persentase kehadiran, tampilkan daftar mahasiswa di bawah 75%,
baca data dari berkas teks, dan simpan rekap ke berkas teks.

Berkas masukan boleh berisi baris 'Nama;JumlahHadir' (contoh: Budi Santoso;12)
atau tabel rekap hasil simpan program ini. Penyimpanan selalu menambah di akhir
berkas, sehingga isi lama tidak dihapus.
"""

from berkas import muat_dari_berkas, simpan_rekap
from rekap import BATAS_KEHADIRAN, buat_rekap, cari_di_bawah_batas, format_tabel


# ---------------------------------------------------------------------------
# FUNGSI 1: validasi masukan angka
# ---------------------------------------------------------------------------
def baca_bilangan_bulat(pesan, minimum, maksimum):
    """Meminta bilangan bulat dari pengguna sampai masukan valid.

    Kontrak:
        Prasyarat : minimum <= maksimum (keduanya int).
        Pascasyarat: mengembalikan int n dengan minimum <= n <= maksimum.
                     Tidak pernah melempar error karena masukan pengguna.
    """
    while True:
        teks = input(pesan).strip()
        try:
            nilai = int(teks)
        except ValueError:
            print("  [!] Masukan harus berupa bilangan bulat.")
            continue
        if nilai < minimum or nilai > maksimum:
            print(f"  [!] Nilai harus antara {minimum} dan {maksimum}.")
            continue
        return nilai


# ---------------------------------------------------------------------------
# FUNGSI 8: input manual
# ---------------------------------------------------------------------------
def input_manual(data_hadir, total_pertemuan):
    """Menambah data presensi lewat papan ketik; nama kosong = selesai.

    Kontrak:
        Prasyarat : data_hadir adalah dict; total_pertemuan > 0.
        Pascasyarat: data_hadir diperbarui di tempat (nama yang sama ditimpa).
                     Mengembalikan jumlah mahasiswa yang ditambah/diubah.
    """
    jumlah = 0
    print("Ketik nama mahasiswa (kosongkan lalu Enter untuk selesai).")
    while True:
        nama = input("  Nama   : ").strip()
        if nama == "":
            break
        if ";" in nama:
            print("  [!] Nama tidak boleh memuat tanda ';'.")
            continue
        hadir = baca_bilangan_bulat(f"  Hadir (0-{total_pertemuan}): ", 0, total_pertemuan)
        if nama in data_hadir:
            print(f"  (data '{nama}' diperbarui)")
        data_hadir[nama] = hadir
        jumlah += 1
    return jumlah


# ---------------------------------------------------------------------------
# PROGRAM UTAMA
# ---------------------------------------------------------------------------
def main():
    """Menjalankan menu interaktif program rekap presensi."""
    print("=== REKAP PRESENSI MAHASISWA ===")
    total = baca_bilangan_bulat("Total pertemuan satu semester (1-60): ", 1, 60)
    data_hadir = {}  # dictionary: nama -> jumlah hadir

    while True:
        print("\nMENU")
        print(" 1. Input data manual")
        print(" 2. Muat data dari berkas")
        print(" 3. Tampilkan rekap kehadiran")
        print(" 4. Tampilkan yang di bawah 75%")
        print(" 5. Simpan rekap ke berkas")
        print(" 0. Keluar")
        pilihan = baca_bilangan_bulat("Pilih menu: ", 0, 5)

        if pilihan == 0:
            print("Terima kasih.")
            break
        elif pilihan == 1:
            n = input_manual(data_hadir, total)
            print(f"{n} data dicatat. Total tersimpan: {len(data_hadir)} mahasiswa.")
        elif pilihan == 2:
            nama_berkas = input("Nama berkas (mis. presensi.txt): ").strip()
            baru, masalah = muat_dari_berkas(nama_berkas, total)
            data_hadir.update(baru)
            print(f"{len(baru)} data berhasil dimuat.")
            for pesan in masalah:
                print("  [!]", pesan)
        elif pilihan == 3:
            print(f"\nREKAP KEHADIRAN (total pertemuan: {total})")
            print(format_tabel(buat_rekap(data_hadir, total), total))
        elif pilihan == 4:
            kurang = cari_di_bawah_batas(buat_rekap(data_hadir, total))
            print(f"\nDI BAWAH {BATAS_KEHADIRAN:.0f}% KEHADIRAN ({len(kurang)} orang)")
            print(format_tabel(kurang, total))
        elif pilihan == 5:
            nama_berkas = input("Simpan ke berkas (default rekap_presensi.txt): ").strip()
            if nama_berkas == "":
                nama_berkas = "rekap_presensi.txt"
            if simpan_rekap(buat_rekap(data_hadir, total), total, nama_berkas):
                print(f"Rekap tersimpan di '{nama_berkas}'.")
            else:
                print("[!] Gagal menyimpan berkas. Periksa nama/lokasi berkas.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")
