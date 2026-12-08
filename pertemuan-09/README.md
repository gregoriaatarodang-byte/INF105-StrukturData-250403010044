# LAPORAN PRAKTIKUM 09

## Konstruksi Binary Tree Kustom dan Algoritma Traversal (DFS & BFS)

### 1. Identitas Mahasiswa

- **Nama:** Gregoria Atarodang
- **NIM:** 250403010044
- **Kelas:** B
- **Program Studi:** Teknik Informatika
- **Universitas:** Universitas PGRI Kanjuruhan Malang

### 2. Deskripsi Praktikum

Praktikum ini membahas implementasi struktur data Binary Tree menggunakan Python. Materi yang dipelajari meliputi pembuatan Binary Tree, perhitungan properti struktural, algoritma traversal Depth First Search (DFS), Breadth First Search (BFS), rekonstruksi pohon, serta penerapan traversal untuk menghitung ukuran total direktori.

### 3. Hasil Praktikum

**Struktur Binary Tree**

```text
        A
       / \
      B   C
     / \   \
    D   E   F
```

**Properti Struktural**

- Tinggi pohon: 2
- Jumlah node: 6
- Jumlah leaf: 3

**Hasil Traversal DFS**

- Preorder: A, B, D, E, C, F
- Inorder: D, B, E, A, C, F
- Postorder: D, E, B, F, C, A

**Hasil Traversal BFS**

- Level Order: A, B, C, D, E, F

**Hasil Rekonstruksi Pohon**

- Postorder hasil rekonstruksi: D, E, B, F, C, A

**Studi Kasus Ukuran Direktori**

- Skripsi.pdf: 2400 KB
- Laporan.docx: 600 KB
- Video_Demo.mp4: 15000 KB
- Total ukuran direktori: 18000 KB

### 4. Pertanyaan Analisis

**Analisis 1: Termasuk jenis apakah Binary Tree yang telah dibuat?**

Pohon tersebut bukan Full Binary Tree karena terdapat node C yang hanya memiliki satu anak. Pohon ini juga bukan Complete Binary Tree karena terdapat posisi anak kiri yang kosong sebelum anak kanan pada node C. Selain itu, pohon bukan Perfect Binary Tree karena tidak semua node internal memiliki dua anak dan seluruh leaf tidak berada pada tingkat yang sama. Pohon ini juga bukan Skewed Binary Tree karena memiliki percabangan ke kiri dan kanan.

**Analisis 2: Mengapa Postorder cocok digunakan untuk menghitung ukuran total direktori?**

Postorder cocok digunakan karena proses dilakukan mulai dari node anak terlebih dahulu, kemudian menuju node induk. Dalam kasus direktori, ukuran seluruh file dan subdirektori dihitung terlebih dahulu sebelum dijumlahkan ke direktori induknya. Dengan demikian, hasil perhitungan ukuran total menjadi lebih tepat.

**Analisis 3: Apakah Preorder dan Postorder saja selalu cukup untuk membangun kembali Binary Tree secara unik?**

Tidak. Preorder dan Postorder saja tidak selalu cukup untuk membangun Binary Tree secara unik, terutama jika terdapat node yang hanya memiliki satu anak. Sebagai contoh, sebuah node B dapat menjadi anak kiri atau anak kanan dari A, tetapi urutan Preorder dan Postorder-nya tetap sama. Oleh karena itu, traversal Inorder diperlukan untuk membantu menentukan posisi anak, dengan asumsi setiap node memiliki nilai yang unik.

### 5. Dokumentasi Praktikum

**Hasil Program**

![Hasil Program](hasil_program.png)

**Hasil Unit Testing**

![Hasil Unit Testing](hasil_unittest.png)

### 6. Kesimpulan

Berdasarkan praktikum yang telah dilakukan, Binary Tree dapat diimplementasikan menggunakan Python dengan berbagai algoritma traversal, yaitu Preorder, Inorder, Postorder, dan Level Order. Struktur data Linked Queue digunakan untuk mendukung proses BFS. Selain itu, Binary Tree dapat diterapkan dalam pengelolaan struktur direktori dan perhitungan ukuran file secara rekursif.
