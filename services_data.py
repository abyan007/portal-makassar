# services_data.py

CATEGORIES = [
    "Kependudukan & Catatan Sipil",
    "Kesehatan",
    "Pendidikan",
    "Perizinan & Usaha",
    "Transportasi & Infrastruktur",
    "Sosial & Pengaduan Warga",
]

SERVICES = [
    # 1. Kependudukan & Catatan Sipil (3 layanan)
    {
        "id": 1,
        "name": "Penerbitan e-KTP & Kartu Keluarga",
        "category": "Kependudukan & Catatan Sipil",
        "agency": "Dinas Kependudukan dan Pencatatan Sipil",
        "description": "Pengurusan perekaman KTP elektronik baru, pembaruan data, dan penerbitan Kartu Keluarga.",
    },
    {
        "id": 2,
        "name": "Pencatatan Akta Kelahiran & Kematian",
        "category": "Kependudukan & Catatan Sipil",
        "agency": "Dinas Kependudukan dan Pencatatan Sipil",
        "description": "Layanan penerbitan akta kelahiran anak dan akta pencatatan kematian warga Kota Makassar.",
    },
    {
        "id": 3,
        "name": "Surat Keterangan Pindah Datang (SKPWNI)",
        "category": "Kependudukan & Catatan Sipil",
        "agency": "Dinas Kependudukan dan Pencatatan Sipil",
        "description": "Administrasi perpindahan domisili warga masuk maupun keluar wilayah Kota Makassar.",
    },

    # 2. Kesehatan (3 layanan)
    {
        "id": 4,
        "name": "Layanan Home Care Dottoro'ta",
        "category": "Kesehatan",
        "agency": "Dinas Kesehatan Kota Makassar",
        "description": "Layanan kunjungan tim medis ke rumah warga untuk pemeriksaan dan penanganan kesehatan dasar.",
    },
    {
        "id": 5,
        "name": "Layanan Gawat Darurat PSC 119",
        "category": "Kesehatan",
        "agency": "Dinas Kesehatan Kota Makassar",
        "description": "Respons cepat ambulans dan pertolongan pertama kegawatdaruratan medis 24 jam.",
    },
    {
        "id": 6,
        "name": "Pendaftaran Antrean Puskesmas",
        "category": "Kesehatan",
        "agency": "Dinas Kesehatan Kota Makassar",
        "description": "Reservasi jadwal pemeriksaan rawat jalan di seluruh Puskesmas se-Kota Makassar.",
    },

    # 3. Pendidikan (3 layanan)
    {
        "id": 7,
        "name": "PPDB Online SD & SMP Negeri",
        "category": "Pendidikan",
        "agency": "Dinas Pendidikan Kota Makassar",
        "description": "Pendaftaran peserta didik baru jalur zonasi, afirmasi, perpindahan tugas, dan prestasi.",
    },
    {
        "id": 8,
        "name": "Beasiswa Pendidikan Pemerintah Kota",
        "category": "Pendidikan",
        "agency": "Dinas Pendidikan Kota Makassar",
        "description": "Program bantuan biaya pendidikan bagi pelajar dan mahasiswa berprestasi asal Makassar.",
    },
    {
        "id": 9,
        "name": "Legalisir Ijazah & Surat Keterangan Sekolah",
        "category": "Pendidikan",
        "agency": "Dinas Pendidikan Kota Makassar",
        "description": "Pengesahan dokumen kelulusan jenjang pendidikan dasar dan menengah.",
    },

    # 4. Perizinan & Usaha (4 layanan)
    {
        "id": 10,
        "name": "Penerbitan Nomor Induk Berusaha (NIB)",
        "category": "Perizinan & Usaha",
        "agency": "DPMPTSP Kota Makassar",
        "description": "Pendaftaran legalitas usaha terintegrasi OSS untuk pelaku usaha mikro, kecil, dan menengah.",
    },
    {
        "id": 11,
        "name": "Persetujuan Bangunan Gedung (PBG)",
        "category": "Perizinan & Usaha",
        "agency": "DPMPTSP Kota Makassar",
        "description": "Perizinan pembangunan, renovasi, dan perubahan fungsi bangunan gedung di wilayah kota.",
    },
    {
        "id": 12,
        "name": "Pembinaan & Fasilitasi UMKM",
        "category": "Perizinan & Usaha",
        "agency": "Dinas Koperasi dan UKM",
        "description": "Pendaftaran pelatihan kewirausahaan, kurasi produk lokal, dan fasilitasi akses permodalan.",
    },
    {
        "id": 13,
        "name": "Informasi & Pembayaran PBB-P2",
        "category": "Perizinan & Usaha",
        "agency": "Badan Pendapatan Daerah (Bapenda)",
        "description": "Pengecekan tagihan dan cetak salinan SPPT Pajak Bumi dan Bangunan Perkotaan.",
    },

    # 5. Transportasi & Infrastruktur (3 layanan)
    {
        "id": 14,
        "name": "Informasi Trayek Angkutan Kota",
        "category": "Transportasi & Infrastruktur",
        "agency": "Dinas Perhubungan Kota Makassar",
        "description": "Panduan rute transportasi umum kota dan layanan angkutan terintegrasi.",
    },
    {
        "id": 15,
        "name": "Perbaikan Jalan & Drainase Lingkungan",
        "category": "Transportasi & Infrastruktur",
        "agency": "Dinas Pekerjaan Umum (PU)",
        "description": "Pelaporan dan penjadwalan pemeliharaan jalan rusak serta normalisasi saluran drainase.",
    },
    {
        "id": 16,
        "name": "Pemeliharaan Penerangan Jalan Umum (PJU)",
        "category": "Transportasi & Infrastruktur",
        "agency": "Dinas Perhubungan Kota Makassar",
        "description": "Layanan perbaikan lampu jalan padam dan pemasangan titik penerangan baru.",
    },

    # 6. Sosial & Pengaduan Warga (3 layanan)
    {
        "id": 17,
        "name": "Kanal Pengaduan Warga Makassar",
        "category": "Sosial & Pengaduan Warga",
        "agency": "Dinas Komunikasi dan Informatika",
        "description": "Penyampaian aspirasi, keluhan layanan publik, dan pelaporan kejadian darurat kota.",
    },
    {
        "id": 18,
        "name": "Pendaftaran & Verifikasi Bantuan Sosial (DTKS)",
        "category": "Sosial & Pengaduan Warga",
        "agency": "Dinas Sosial Kota Makassar",
        "description": "Pengusulan dan pemutakhiran data warga penerima bantuan sosial pemerintah.",
    },
    {
        "id": 19,
        "name": "Layanan Konsultasi & Bantuan Hukum Warga",
        "category": "Sosial & Pengaduan Warga",
        "agency": "Bagian Hukum Setda Kota Makassar",
        "description": "Pendampingan dan konsultasi hukum gratis bagi masyarakat kurang mampu.",
    },
]