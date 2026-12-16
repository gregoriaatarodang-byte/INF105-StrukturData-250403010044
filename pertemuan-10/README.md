# PRAKTIKUM 10 – BINARY SEARCH TREE DAN AVL ROTATION

## 1. Identitas Mahasiswa

- **Nama:** Maria Ina Gregoria Atarodang
- **NIM:** 250403010044
- **Kelas:** (B) STRUKTUR DATA

## 2. Tujuan Praktikum

1. Memahami implementasi Binary Search Tree (BST).
2. Menerapkan operasi insert, search, dan delete.
3. Memahami perbedaan Balanced BST dan Skewed BST.
4. Memahami simulasi rotasi AVL.
5. Melakukan pengujian program menggunakan unittest.

## 3. Hasil Implementasi Program

Program berhasil dijalankan menggunakan perintah:

```bash
python praktikum_10.py
```

Hasil program menunjukkan bahwa:

- Inorder Traversal menghasilkan data secara berurutan dari kecil ke besar.
- Operasi pencarian berhasil menemukan angka 40 dan tidak menemukan angka 99.
- Operasi penghapusan berhasil menguji tiga kasus, yaitu node tanpa anak, satu anak, dan dua anak.
- BST Balanced memiliki tinggi 2, sedangkan BST Skewed memiliki tinggi 6.
- Simulasi rotasi AVL berhasil dijalankan.

### Screenshot Hasil Program

![Hasil Program](hasil_program.png)

## 4. Hasil Pengujian Unit Testing

Pengujian dilakukan menggunakan perintah:

```bash
python -m unittest test_praktikum_10.py
```

Hasil pengujian menunjukkan bahwa seluruh lima pengujian berhasil dijalankan dengan status **OK**.

Lima pengujian tersebut meliputi:

1. Pengujian insert dan inorder traversal.
2. Pengujian search.
3. Pengujian delete untuk tiga kasus.
4. Pengujian tinggi Balanced dan Skewed BST.
5. Pengujian rotasi AVL.

### Screenshot Hasil Unit Testing

![Hasil Unit Testing](hasil_unittest.png)

## 5. Jawaban Pertanyaan Analisis

### 1. Mengapa proses inorder traversal pada Binary Search Tree menghasilkan data secara berurutan?

Hal ini disebabkan oleh aturan penyimpanan data pada BST. Setiap nilai yang lebih kecil ditempatkan pada bagian kiri node, sedangkan nilai yang lebih besar berada di bagian kanan. Ketika traversal dilakukan dengan urutan Left, Root, dan Right, seluruh data akan ditampilkan mulai dari nilai terkecil hingga terbesar.

### 2. Apa yang dimaksud dengan inorder predecessor dan bagaimana penggunaannya ketika menghapus sebuah node?

Inorder predecessor adalah node yang memiliki nilai paling besar di dalam subtree kiri. Node ini dapat digunakan sebagai pengganti ketika sebuah node dihapus, khususnya jika node tersebut mempunyai dua anak. Alternatif lainnya adalah inorder successor, yaitu node dengan nilai terkecil pada subtree kanan. Penggantian tersebut menjaga aturan perbandingan nilai pada BST agar tetap terpenuhi.

### 3. Apa alasan Red-Black Tree lebih banyak digunakan pada std::map C++ dan TreeMap Java dibandingkan AVL Tree?

Red-Black Tree dipilih karena mampu mempertahankan keseimbangan pohon dengan biaya penyesuaian yang relatif efisien. Struktur ini cocok untuk operasi penambahan, penghapusan, dan pencarian data yang dilakukan berulang kali. Sementara itu, AVL Tree menjaga keseimbangan lebih ketat sehingga pencarian dapat lebih cepat pada kondisi tertentu, tetapi proses perubahan struktur pohon dapat membutuhkan lebih banyak rotasi.

## 6. Kesimpulan

Berdasarkan praktikum yang telah dilakukan, Binary Search Tree dapat digunakan untuk mengelola data secara terurut melalui operasi insert, search, dan delete. Bentuk pohon memengaruhi kinerja pencarian, terutama ketika pohon menjadi tidak seimbang. Simulasi rotasi AVL menunjukkan cara memperbaiki keseimbangan pohon. Seluruh lima pengujian unit testing berhasil dijalankan dengan status OK.
