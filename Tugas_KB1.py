import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
 
import numpy as np
from tabulate import tabulate
 
mahasiswa = {
    "Alice":   [85, 90, 78, 92, 88],
    "Bob":     [70, 65, 80, 75, 60],
    "Charlie": [95, 98, 100, 92, 97],
    "Diana":   [55, 60, 58, 62, 50],
    "Evan":    [40, 45, 38, 50, 42],
}
 
mata_kuliah = [
    "Kecerdasan Buatan",
    "Struktur Data",
    "Basis Data",
    "Jaringan Komputer",
    "Pemrograman Web",
]
 
rentang_nilai = (
    (90, 100, "A"),
    (80,  89, "B"),
    (70,  79, "C"),
    (60,  69, "D"),
    ( 0,  59, "E"),
)
 
mahasiswa_lulus = set()
 
 
def tentukan_grade(nilai: float) -> str:
    for batas_bawah, batas_atas, grade in rentang_nilai:
        if batas_bawah <= nilai <= batas_atas:
            return grade
    return "?"
 
 
def status_kelulusan(rata_rata: float) -> str:
    if rata_rata >= 90:
        return "Lulus dengan Pujian"
    elif rata_rata >= 70:
        return "Lulus"
    elif rata_rata >= 60:
        return "Lulus Bersyarat"
    else:
        return "Tidak Lulus"
 
 
def main():
    print("=" * 70)
    print("       SISTEM MANAJEMEN NILAI MAHASISWA")
    print("=" * 70)
 
    tabel_data = []
    rekap = []
 
    for nama, nilai_list in mahasiswa.items():
        arr   = np.array(nilai_list)
        rata2 = float(np.mean(arr))
        grade  = tentukan_grade(rata2)
        status = status_kelulusan(rata2)
 
        if "Tidak Lulus" not in status:
            mahasiswa_lulus.add(nama)
 
        tabel_data.append([nama] + nilai_list + [f"{rata2:.1f}", grade, status])
        rekap.append(rata2)
 
    headers = ["Nama"] + [mk[:10] for mk in mata_kuliah] + ["Rata2", "Grade", "Status"]
    print("\n" + tabulate(tabel_data, headers=headers, tablefmt="rounded_outline"))
 
    semua_rata2 = np.array(rekap)
 
    print("\n" + "=" * 70)
    print("  RINGKASAN KELAS")
    print("=" * 70)
    print(f"  Jumlah mahasiswa      : {len(mahasiswa)}")
    print(f"  Rata-rata kelas       : {float(np.mean(semua_rata2)):.2f}")
    print(f"  Standar deviasi kelas : {float(np.std(semua_rata2)):.2f} ")
    print(f"  Nilai tertinggi       : {float(np.max(semua_rata2)):.1f}")
    print(f"  Nilai terendah        : {float(np.min(semua_rata2)):.1f}")
    print(f"  Mahasiswa lulus       : {len(mahasiswa_lulus)} orang -> {sorted(mahasiswa_lulus)}")
 
    print("\n" + "=" * 70)
    print("  DISTRIBUSI GRADE")
    print("=" * 70)
 
    distribusi = {}
    for nama, nilai_list in mahasiswa.items():
        arr   = np.array(nilai_list)
        rata2 = float(np.mean(arr))
        g     = tentukan_grade(rata2)
        if g not in distribusi:
            distribusi[g] = 0
        distribusi[g] += 1
 
    dist_data = [[f"Grade {g}", f"{jml} mahasiswa"] for g, jml in sorted(distribusi.items())]
    print(tabulate(dist_data, tablefmt="plain"))
 
    print("\n" + "=" * 70)
    print("  Laporan selesai. Terima kasih!")
    print("=" * 70)
 
 
if __name__ == "__main__":
    main()
 