
# LAPORAN PRAKTIKUM 11
## STRUKTUR DATA - GRAPH

### Identitas Mahasiswa
- Nama: (Isi nama lengkap)
- NIM: (Isi NIM)
- Kelas: (Isi kelas)
- Mata Kuliah: Struktur Data

---

## Tugas 1: Graph Matrix

Pada tugas ini dibuat Graph menggunakan Adjacency Matrix dengan 5 vertex dan beberapa edge.

Graph undirected memiliki matriks simetris karena setiap hubungan antarvertex berlaku dua arah. Sedangkan graph directed tidak harus simetris karena hubungan memiliki arah tertentu.

## Tugas 2: Graph List, BFS, dan DFS

Pada tugas ini dibuat Graph menggunakan Adjacency List dengan kota Malang, Surabaya, Blitar, Gresik, Mojokerto, dan Kediri.

BFS melakukan penelusuran secara melebar dengan menggunakan Queue, sedangkan DFS melakukan penelusuran secara mendalam menggunakan rekursi.

Vertex ditandai sebagai visited ketika dimasukkan ke Queue agar vertex yang sama tidak dimasukkan berulang kali.

## Tugas 3: Deteksi Siklus dan Jalur Terpendek

Graph memiliki siklus karena terdapat jalur yang menghubungkan kembali ke vertex awal.

Metode BFS dapat menemukan jalur terpendek berdasarkan jumlah edge pada graph tidak berbobot. DFS tidak menjamin menemukan jalur terpendek karena menelusuri satu jalur sedalam mungkin terlebih dahulu.

## Tugas 4: Pengujian Program

Pengujian dilakukan menggunakan unittest untuk memastikan fungsi GraphMatrix dan GraphList berjalan dengan benar.

Perintah pengujian:

```bash
python -m unittest test_praktikum_11.py
```

### Dokumentasi
Tambahkan screenshot:
1. Hasil program praktikum_11.py.
2. Hasil pengujian unittest.
