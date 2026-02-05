Tugas Analisis 1
Fungsi constructor (__init__) pada class Hero
Constructor digunakan untuk menginisialisasi atribut awal objek (name, hp, attack_power) saat objek dibuat agar setiap hero memiliki data yang jelas sejak awal.

Tugas Analisis 2
Mengapa parameter lawan berupa objek, bukan string?
Karena objek memiliki atribut dan method. Dengan objek lawan, hero dapat mengakses lawan.name, lawan.hp, dan memanggil lawan.diserang(). Jika hanya string, interaksi tidak dapat dilakukan.

Tugas Analisis 3
Manfaat inheritance (Hero → Mage)
Inheritance memungkinkan Mage mewarisi semua atribut dan method Hero tanpa menulis ulang kode, sehingga program lebih efisien dan mudah dikembangkan.

Tugas Analisis 4
Peran super().__init__() pada Mage
super() digunakan untuk memanggil constructor class induk agar atribut name, hp, dan attack_power tetap dimiliki oleh Mage.

Tugas Analisis 5
Mengapa method info() di-override pada Mage?
Karena Mage memiliki atribut tambahan (mana). Override memungkinkan informasi Mage ditampilkan lebih lengkap. Ini merupakan contoh polymorphism.

Tugas Analisis 6
Mengapa skill_fireball() membutuhkan parameter lawan?
Karena skill ditujukan untuk menyerang objek lain. Dengan parameter lawan, Mage dapat mengurangi HP lawan dan menerapkan logika game berbasis OOP.