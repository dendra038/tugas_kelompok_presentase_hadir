"""Baca dan tulis berkas teks presensi."""

import re

from rekap import BATAS_KEHADIRAN, cari_di_bawah_batas, format_tabel


# ---------------------------------------------------------------------------
# FUNGSI 6: baca berkas
# ---------------------------------------------------------------------------
def muat_dari_berkas(nama_berkas, total_pertemuan):
    """Membaca data presensi dari baris 'Nama;Hadir' atau tabel hasil simpan.

    Kontrak:
        Prasyarat : nama_berkas str; total_pertemuan > 0.
        Pascasyarat: mengembalikan tuple (data, masalah).
                     data    : dict nama -> hadir untuk baris yang valid.
                     masalah : list str berisi alasan baris yang dilewati.
                     Baris tabel rekap yang lebih bawah (lebih baru) menimpa
                     data lama dengan nama yang sama.
                     Berkas tidak ada/tidak terbaca -> data kosong dan 1 pesan masalah.
                     Tidak pernah melempar error.
    """
    data, masalah = {}, []
    try:
        with open(nama_berkas, "r", encoding="utf-8") as f:
            for no, baris in enumerate(f, start=1):
                baris = baris.strip()
                if not baris:
                    continue  # lewati baris kosong

                # judul dan garis tabel rekap bukan data
                if baris.startswith(("REKAP PRESENSI", "MAHASISWA DI BAWAH",
                                     "No  ", "---", "(tidak ada data)")):
                    continue

                # baris tabel, contoh: "1   Budi Santoso    12/14    85.7%"
                cocok = re.match(r"\d+\s+(.+?)\s+(\d+)/\d+\s+[\d.]+%$", baris)
                if cocok:
                    nama, hadir = cocok.group(1), int(cocok.group(2))
                    if hadir > total_pertemuan:
                        masalah.append(f"Baris {no}: hadir {hadir} di luar 0..{total_pertemuan}")
                    else:
                        data[nama] = hadir  # data terbaru yang dipakai
                    continue

                bagian = baris.split(";")
                if len(bagian) != 2 or not bagian[0].strip():
                    masalah.append(f"Baris {no}: format salah -> '{baris}'")
                    continue
                nama, teks_hadir = bagian[0].strip(), bagian[1].strip()
                try:
                    hadir = int(teks_hadir)
                except ValueError:
                    masalah.append(f"Baris {no}: jumlah hadir bukan bilangan bulat")
                    continue
                if hadir < 0 or hadir > total_pertemuan:
                    masalah.append(f"Baris {no}: hadir {hadir} di luar 0..{total_pertemuan}")
                    continue
                if nama in data:
                    masalah.append(f"Baris {no}: nama '{nama}' duplikat, dilewati")
                    continue
                data[nama] = hadir
    except FileNotFoundError:
        masalah.append(f"Berkas '{nama_berkas}' tidak ditemukan.")
    except (OSError, UnicodeDecodeError):
        masalah.append(f"Berkas '{nama_berkas}' tidak dapat dibaca.")
    return data, masalah


# ---------------------------------------------------------------------------
# FUNGSI 7: tulis berkas
# ---------------------------------------------------------------------------
def simpan_rekap(rekap, total_pertemuan, nama_berkas):
    """Menambahkan rekap dan daftar di bawah 75% ke akhir berkas teks.

    Kontrak:
        Prasyarat : rekap adalah list of dict hasil buat_rekap().
        Pascasyarat: mengembalikan True jika berkas berhasil ditulis,
                     False jika gagal (mis. folder tidak ada). Tidak melempar error.
    """
    kurang = cari_di_bawah_batas(rekap)
    try:
        with open(nama_berkas, "a", encoding="utf-8") as f:
            f.write("\n")  # pemisah dari isi sebelumnya
            f.write(f"REKAP PRESENSI MAHASISWA (total pertemuan: {total_pertemuan})\n")
            f.write(format_tabel(rekap, total_pertemuan) + "\n\n")
            f.write(f"MAHASISWA DI BAWAH {BATAS_KEHADIRAN:.0f}% KEHADIRAN "
                    f"({len(kurang)} orang)\n")
            f.write(format_tabel(kurang, total_pertemuan) + "\n")
        return True
    except OSError:
        return False
