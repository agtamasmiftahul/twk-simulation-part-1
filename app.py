import streamlit as st

# Konfigurasi Halaman
st.set_page_config(page_title="Tes Pengetahuan Umum (Mudah)", page_icon="🇮🇩", layout="centered")

st.title("🇮🇩 Simulasi Tes Pengetahuan Umum (Tingkat Mudah)")
st.write("Fokus pada Wawasan Kebangsaan (Pancasila, UUD 1945, Tata Negara), Isu Terkini, dan Kebijakan Dasar Pemerintah sesuai dengan kisi-kisi rekrutmen.")

# Data 100 Soal Pengetahuan Umum Mudah (Format: Pertanyaan|OpsiA|OpsiB|OpsiC|OpsiD|OpsiE|IndexJawabanBenar)
raw_data = """1. Dasar negara Republik Indonesia adalah...|Pancasila|UUD 1945|Bhinneka Tunggal Ika|Ketetapan MPR|Peraturan Pemerintah|0
2. Lambang negara Indonesia adalah...|Pohon Beringin|Garuda Pancasila|Bendera Merah Putih|Harimau Sumatera|Bunga Melati|1
3. Semboyan negara Indonesia "Bhinneka Tunggal Ika" memiliki arti...|Bersatu kita teguh|Berbeda-beda tetapi tetap satu jua|Keadilan sosial bagi semua|Satu nusa satu bangsa|Pantang menyerah|1
4. Sila pertama Pancasila dilambangkan dengan...|Rantai|Pohon Beringin|Bintang|Kepala Banteng|Padi dan Kapas|2
5. Lambang Rantai Emas pada perisai Garuda Pancasila merupakan simbol dari sila ke-...|Satu|Dua|Tiga|Empat|Lima|1
6. Bunyi sila ketiga Pancasila adalah...|Ketuhanan Yang Maha Esa|Kemanusiaan yang adil dan beradab|Persatuan Indonesia|Kerakyatan yang dipimpin oleh hikmat kebijaksanaan|Keadilan sosial bagi seluruh rakyat|2
7. Kemerdekaan Republik Indonesia diproklamasikan pada tanggal...|1 Juni 1945|17 Agustus 1945|18 Agustus 1945|20 Mei 1908|28 Oktober 1928|1
8. Bapak Proklamator Indonesia adalah...|Soeharto dan B.J. Habibie|Jenderal Sudirman dan Bung Tomo|Ir. Soekarno dan Drs. Moh. Hatta|Ki Hajar Dewantara dan Douwes Dekker|Sutan Syahrir dan Tan Malaka|2
9. Lagu kebangsaan Indonesia Raya diciptakan oleh...|Ismail Marzuki|C. Simanjuntak|W.R. Supratman|Ibu Sud|Kusbini|2
10. Konstitusi atau hukum dasar tertinggi di Indonesia adalah...|Pancasila|UUD 1945|Peraturan Daerah|Keputusan Presiden|Undang-Undang|1
11. Hari Lahir Pancasila diperingati setiap tanggal...|1 Juni|17 Agustus|1 Oktober|10 November|2 Mei|0
12. Sumpah Pemuda diikrarkan pada tanggal...|17 Agustus 1945|20 Mei 1908|28 Oktober 1928|10 November 1945|21 April 1904|2
13. Lembaga negara yang bertugas membuat undang-undang (legislatif) adalah...|Presiden|Mahkamah Agung|DPR (Dewan Perwakilan Rakyat)|KPK|Polri|2
14. Pemilihan Umum (Pemilu) di Indonesia dilaksanakan setiap...|3 tahun sekali|4 tahun sekali|5 tahun sekali|6 tahun sekali|10 tahun sekali|2
15. Pemimpin sebuah provinsi disebut...|Bupati|Wali Kota|Gubernur|Camat|Kepala Desa|2
16. Pemimpin wilayah kabupaten disebut...|Gubernur|Bupati|Wali Kota|Camat|Lurah|1
17. Kepala Desa dipilih langsung oleh...|Gubernur|Bupati|Camat|Masyarakat Desa setempat|Presiden|3
18. Lembaga yang bertugas menyelenggarakan Pemilihan Umum di Indonesia adalah...|KPK|BPK|KPU (Komisi Pemilihan Umum)|MK (Mahkamah Konstitusi)|MA (Mahkamah Agung)|2
19. Tugas utama Mahkamah Konstitusi (MK) antara lain adalah...|Menangkap koruptor|Menjaga keamanan negara|Menguji undang-undang terhadap UUD 1945|Mencetak uang rupiah|Mengatur lalu lintas|2
20. Ibu kota negara Indonesia (berdasarkan UU IKN yang baru) berlokasi di pulau...|Jawa|Sumatera|Sulawesi|Kalimantan|Papua|3
21. Nama ibu kota baru negara Indonesia yang sedang dibangun adalah...|Batavia|Nusantara|Tarumanegara|Kutai|Sriwijaya|1
22. Presiden Republik Indonesia saat ini dibantu oleh menteri-menteri yang tergabung dalam...|Dewan Perwakilan|Kabinet Pemerintahan|Mahkamah Agung|Badan Pemeriksa|Komisi Yudisial|1
23. Bendera negara Indonesia dikibarkan pertama kali saat proklamasi, bendera tersebut dijahit oleh...|R.A. Kartini|Cut Nyak Dien|Ibu Fatmawati|Dewi Sartika|Megawati|2
24. Sistem pemerintahan yang dianut oleh negara Indonesia adalah...|Monarki|Parlementer|Kerajaan|Presidensial|Oligarki|3
25. Lembaga yang bertugas memberantas tindak pidana korupsi di Indonesia adalah...|BNN|KPK|BNPT|BMKG|BPS|1
26. Sila kelima Pancasila dilambangkan dengan...|Bintang|Rantai|Pohon Beringin|Kepala Banteng|Padi dan Kapas|4
27. Dasar penyelenggaraan negara Indonesia tertuang dalam pembukaan UUD 1945 alinea ke-...|Satu|Dua|Tiga|Empat|Lima|3
28. Siapakah presiden ketiga Republik Indonesia?|Soekarno|Soeharto|B.J. Habibie|Abdurrahman Wahid|Megawati Soekarnoputri|2
29. Di Indonesia, kekuasaan eksekutif dipegang oleh...|DPR dan MPR|Presiden dan Wakil Presiden|Mahkamah Agung|KPK|Gubernur BI|1
30. Hari Pendidikan Nasional diperingati setiap tanggal...|2 Mei|20 Mei|1 Juni|17 Agustus|10 November|0
31. Bahasa persatuan bangsa Indonesia adalah...|Bahasa Jawa|Bahasa Melayu|Bahasa Sanskerta|Bahasa Indonesia|Bahasa Inggris|3
32. Pahlawan nasional yang dikenal dengan julukan "Bapak Pendidikan Nasional" adalah...|Jenderal Sudirman|Ki Hajar Dewantara|Pangeran Diponegoro|Kapitan Pattimura|Sisingamangaraja XII|1
33. Lembaga yang berwenang memeriksa pengelolaan dan tanggung jawab keuangan negara adalah...|KPK|KPU|BPK (Badan Pemeriksa Keuangan)|DPR|Bank Indonesia|2
34. Dokuritsu Junbi Cosakai adalah sebutan bahasa Jepang untuk lembaga...|PPKI|BPUPKI|KNIP|DPR|MPR|1
35. Ketetapan bahwa bentuk Negara Indonesia adalah Kesatuan (NKRI) tertuang dalam UUD 1945 Pasal...|Pasal 1 ayat 1|Pasal 2|Pasal 3|Pasal 4|Pasal 5|0
36. Isu global terkait peningkatan suhu rata-rata atmosfer, laut, dan daratan bumi dikenal dengan istilah...|Pemanasan Global|Revolusi Industri|Globalisasi|Urbanisasi|Inflasi|0
37. Pandemi virus yang melanda seluruh dunia pada akhir tahun 2019 hingga beberapa tahun setelahnya adalah...|Flu Burung|SARS|COVID-19|Ebola|Zika|2
38. Organisasi kesehatan dunia di bawah naungan PBB disebut...|UNESCO|WHO|UNICEF|IMF|WTO|1
39. Upaya pemerintah untuk mengubah layanan konvensional menjadi layanan berbasis teknologi internet disebut...|Urbanisasi|Mekanisasi|Transformasi Digital|Reboisasi|Globalisasi|2
40. Sistem pembayaran kode QR standar yang diawasi oleh Bank Indonesia untuk memudahkan transaksi digital disebut...|NFC|ATM|EDC|QRIS|Pinjol|3
41. Kereta Cepat pertama di Indonesia yang menghubungkan Jakarta-Bandung diberi nama...|Argo Bromo|Whoosh|Commuter Line|LRT|MRT|1
42. Kebijakan untuk mengurangi emisi gas buang kendaraan saat ini didorong dengan transisi ke...|Kendaraan Bertenaga Kuda|Kendaraan Bertenaga Uap|Kendaraan Listrik (EV)|Kendaraan Bertenaga Surya Manual|Kendaraan Diesel Klasik|2
43. Kondisi gagal tumbuh pada anak balita akibat kekurangan gizi kronis yang sedang gencar ditangani pemerintah disebut...|Obesitas|Stunting|Anemia|Rabun Jauh|Demam Berdarah|1
44. Keadaan di mana jumlah penduduk usia produktif lebih besar dibandingkan usia non-produktif disebut...|Defisit Penduduk|Bonus Demografi|Ledakan Penduduk|Krisis Populasi|Transisi Mortalitas|1
45. Kegiatan ekonomi yang dilakukan secara online melalui platform internet dikenal dengan istilah...|E-learning|E-commerce|E-government|E-mail|E-sports|1
46. Kebijakan pemerintah menghentikan ekspor bahan mentah (seperti nikel) dan mengolahnya di dalam negeri disebut...|Importasi|Privatisasi|Hilirisasi Industri|Nasionalisasi|Monopoli|2
47. Pertemuan forum kerja sama ekonomi internasional yang beranggotakan negara-negara dengan perekonomian besar, dimana Indonesia pernah menjadi presidensi pada 2022 adalah...|ASEAN|G20|OPEC|APEC|NATO|1
48. Organisasi negara-negara di kawasan Asia Tenggara disebut...|PBB|Uni Eropa|ASEAN|NATO|OPEC|2
49. Salah satu bentuk kejahatan siber berupa penipuan untuk mencuri data pribadi (password, PIN) melalui link palsu disebut...|Phishing|Bullying|Hacking biasa|Spamming|Browsing|0
50. Platform media sosial sering digunakan untuk menyebarkan berita bohong atau menyesatkan yang dikenal dengan sebutan...|Fakta|Opini|Hoaks|Artikel|Jurnal|2
51. Pinjaman dana melalui aplikasi digital yang seringkali beroperasi tanpa izin resmi dan merugikan masyarakat dikenal sebagai...|Kredit Usaha Rakyat (KUR)|Pinjaman Online (Pinjol) Ilegal|KPR|Kartu Kredit|Pegadaian Resmi|1
52. Fenomena bekerja dari rumah yang populer sejak masa pandemi disebut...|WFO|WFH (Work From Home)|Freelance|Lembur|Cuti|1
53. Istilah AI yang kini banyak digunakan di berbagai sektor teknologi kepanjangannya adalah...|Automated Internet|Artificial Intelligence (Kecerdasan Buatan)|Advanced Interface|Analog Information|Active Integration|1
54. Mata uang kripto yang paling terkenal dan pertama kali dibuat adalah...|Rupiah Digital|Bitcoin|Saham|Obligasi|Emas|1
55. Kemampuan individu untuk memahami dan menggunakan teknologi informasi dengan bijak dan aman disebut...|Literasi Finansial|Literasi Digital|Literasi Hukum|Literasi Budaya|Literasi Sains|1
56. Bantuan sosial yang ditransfer tunai oleh pemerintah kepada masyarakat kurang mampu disebut...|Raskin|BLT (Bantuan Langsung Tunai)|BPJS|KUR|KPR|1
57. Program pemerintah untuk menjamin biaya kesehatan seluruh rakyat Indonesia dikelola oleh...|Bank Indonesia|BPJS Kesehatan|Kementerian Pendidikan|Kementerian Pertanian|Polri|1
58. Badan usaha yang seluruh atau sebagian besar modalnya dimiliki oleh Desa disebut...|BUMN|BUMD|BUMDes|PT|CV|2
59. Dana yang ditransfer dari APBN khusus untuk membiayai pembangunan dan pemberdayaan masyarakat desa disebut...|Dana Kelurahan|Dana BOS|Dana Desa|Dana Darurat|Dana Pensiun|2
60. Program pemberian modal usaha dengan suku bunga rendah dari pemerintah untuk UMKM disebut...|BLT|KUR (Kredit Usaha Rakyat)|KPR|Deposito|Reksadana|1
61. Program bantuan beras bersubsidi bagi masyarakat berpendapatan rendah sebelumnya dikenal dengan nama Raskin, kini bertransformasi menjadi bantuan sembako atau...|BLT|BPNT (Bantuan Pangan Non Tunai)|BPJS|KIP|KIS|1
62. Kartu yang diberikan pemerintah kepada anak usia sekolah dari keluarga kurang mampu agar tetap bisa bersekolah adalah...|KTP|SIM|KIP (Kartu Indonesia Pintar)|NPWP|Paspor|2
63. UU Nomor 6 Tahun 2014 adalah undang-undang yang mengatur tentang...|Pajak|Korupsi|Desa|Lalu Lintas|Hak Cipta|2
64. Musyawarah yang diadakan di desa untuk merencanakan pembangunan desa disebut...|Sidang Paripurna|Musrenbang (Musyawarah Perencanaan Pembangunan)|Rapat Umum Pemegang Saham|Pemilu|Pilkada|1
65. Lembaga yang melaksanakan fungsi pemerintahan di tingkat desa adalah...|BPD dan Kepala Desa|Presiden dan Menteri|Gubernur dan DPRD|Hakim dan Jaksa|Polisi dan Tentara|0
66. Lembaga di desa yang berfungsi menetapkan peraturan desa bersama Kepala Desa serta menampung aspirasi masyarakat adalah...|KPK|BPD (Badan Permusyawaratan Desa)|BUMDes|KUD|PKK|1
67. Rencana Pembangunan Jangka Menengah Desa (RPJMDes) disusun untuk jangka waktu...|1 tahun|3 tahun|5 tahun|6 tahun|10 tahun|3
68. Anggaran Pendapatan dan Belanja Desa disingkat menjadi...|APBN|APBD|APBDes|RAPB|RKP|2
69. Program pemberdayaan perempuan di tingkat desa/kelurahan untuk kesejahteraan keluarga umumnya dikoordinir melalui...|Karang Taruna|Siskamling|PKK (Pemberdayaan Kesejahteraan Keluarga)|Posyandu|Linmas|2
70. Pos pelayanan terpadu di desa yang melayani kesehatan ibu dan balita disebut...|Puskesmas|Rumah Sakit|Klinik|Posyandu|Apotek|3
71. Organisasi kepemudaan di tingkat desa/kelurahan yang mewadahi kegiatan pemuda disebut...|Pramuka|PMI|Karang Taruna|BEM|OSIS|2
72. Sistem Keamanan Keliling yang dilakukan warga desa secara gotong royong disebut...|Patroli Polisi|Siskamling|Razia|Tilang|Garda|1
73. Bukti identitas kependudukan elektronik bagi warga negara Indonesia disebut...|SIM|Paspor|e-KTP|NPWP|Kartu Keluarga|2
74. Nomor pokok yang digunakan oleh wajib pajak sebagai identitas dalam administrasi perpajakan adalah...|NIB|NPWP|NIK|NIM|NIP|1
75. Nomor Induk Berusaha (NIB) yang menjadi identitas pelaku usaha diterbitkan melalui sistem terintegrasi yang disebut...|e-KTP|OSS (Online Single Submission)|BPJS|PeduliLindungi|Mobile JKN|1
76. Pajak yang dipungut atas tanah dan bangunan yang dimiliki warga disebut...|Pajak Penghasilan (PPh)|Pajak Pertambahan Nilai (PPN)|Pajak Bumi dan Bangunan (PBB)|Pajak Kendaraan Bermotor|Pajak Impor|2
77. Program pemerintah untuk mempercepat pendaftaran tanah dan memberikan sertifikat tanah kepada masyarakat adalah...|KUR|PTSL (Pendaftaran Tanah Sistematis Lengkap)|BLT|PKH|BPNT|1
78. Bantuan tunai bersyarat yang diberikan kepada Keluarga Penerima Manfaat (KPM) miskin, ibu hamil, dan anak sekolah disebut...|KPR|KUR|PKH (Program Keluarga Harapan)|BPJS|NIB|2
79. Program pelatihan dari pemerintah untuk meningkatkan kompetensi kerja pencari kerja atau pekerja yang terkena PHK adalah...|Kartu Indonesia Sehat|Kartu Prakerja|Kartu Pelajar|Kartu Mahasiswa|Kartu Identitas Anak|1
80. Kebijakan pemerintah yang mewajibkan anak Indonesia menempuh pendidikan dasar dari SD hingga SMP dikenal dengan...|Wajib Militer|Wajib Pajak|Wajib Belajar 9 Tahun|Wajib Lapor|Wajib Hadir|2
81. Konsep jalur pelayaran kapal barang rutin untuk menekan disparitas harga antar wilayah Barat dan Timur Indonesia disebut...|Tol Darat|Tol Udara|Tol Laut|Jembatan Selat|Kapal Feri|2
82. Koperasi yang wilayah kerjanya berada di lingkungan pedesaan dan beranggotakan masyarakat desa disebut...|Koperasi Pegawai Negeri|Koperasi Sekolah|Koperasi Unit Desa (KUD)|Koperasi Simpan Pinjam Perkotaan|Koperasi Militer|2
83. Sektor yang menyumbang lapangan kerja terbesar di wilayah pedesaan Indonesia umumnya adalah...|Industri Otomotif|Pertanian dan Perkebunan|Pertambangan Minyak|Penerbangan|Perbankan|1
84. Mata uang resmi negara Indonesia adalah...|Dolar|Ringgit|Rupiah|Euro|Yen|2
85. Lagu kebangsaan Indonesia Raya selalu dinyanyikan pada saat...|Ulang Tahun Teman|Upacara Bendera|Pertandingan Antar Kampung|Belanja di Pasar|Menonton Bioskop|1
86. Ibukota provinsi Jawa Timur adalah...|Semarang|Bandung|Surabaya|Yogyakarta|Serang|2
87. Kabupaten Sumenep terletak di pulau...|Jawa|Sumatera|Bali|Madura|Kalimantan|3
88. Gunung tertinggi di pulau Jawa adalah...|Gunung Rinjani|Gunung Kerinci|Gunung Semeru|Gunung Bromo|Gunung Merapi|2
89. Indonesia merupakan negara kepulauan yang diapit oleh dua samudra, yaitu...|Hindia dan Atlantik|Pasifik dan Atlantik|Hindia dan Pasifik|Arktik dan Hindia|Arktik dan Pasifik|2
90. Negara tetangga yang berbatasan darat langsung dengan pulau Kalimantan adalah...|Singapura|Australia|Filipina|Malaysia|Thailand|3
91. Candi bercorak Buddha terbesar di dunia yang terletak di Jawa Tengah adalah...|Candi Prambanan|Candi Borobudur|Candi Mendut|Candi Sewu|Candi Muara Takus|1
92. Sumber daya alam berupa minyak bumi, gas, dan batu bara tergolong dalam sumber daya alam...|Yang dapat diperbarui|Yang tidak dapat diperbarui|Hayati|Nabati|Hewani|1
93. Bank Sentral Republik Indonesia yang bertugas menjaga kestabilan nilai rupiah adalah...|Bank Mandiri|Bank BRI|Bank Indonesia (BI)|Bank BNI|Bank BCA|2
94. Salah satu hak warga negara sesuai UUD 1945 adalah mendapatkan...|Bebas pajak|Pendidikan|Hukuman|Senjata api|Gelar kebangsawanan|1
95. Polisi Republik Indonesia (Polri) bertugas dalam bidang...|Pertahanan negara dari serangan luar|Pembuatan undang-undang|Keamanan dan ketertiban masyarakat|Mencetak uang|Menghakimi terdakwa|2
96. Tentara Nasional Indonesia (TNI) memiliki fungsi utama sebagai...|Pengatur lalu lintas|Alat pertahanan negara|Penyidik korupsi|Pemungut pajak|Penyusun APBN|1
97. Gotong royong merupakan salah satu budaya bangsa Indonesia yang mencerminkan penerapan sila ke-...|Satu|Dua|Tiga|Empat|Lima|2
98. Kegiatan warga desa membersihkan selokan, jalan, dan fasilitas umum secara bersama-sama tanpa dibayar disebut...|Kerja paksa|Kerja bakti|Piket kelas|Lembur|Magang|1
99. Bantuan dari pemerintah desa untuk warga miskin agar rumahnya layak huni sering disebut program...|Bedah Rumah|Gusur Rumah|Jual Rumah|Sewa Rumah|Pindah Rumah|0
100. Padi dan kapas pada lambang Garuda Pancasila melambangkan...|Persatuan|Kekuatan|Keadilan sosial (Kebutuhan sandang dan pangan)|Ketuhanan|Kerakyatan|2"""

# Parsing logika soal
questions = []
for line in raw_data.strip().split("\n"):
    parts = line.split("|")
    if len(parts) == 7:
        questions.append({
            "q": parts[0],
            "opts": parts[1:6],
            "ans_idx": int(parts[6])
        })

# Membuat Form Kuis
with st.form("quiz_pengetahuan_umum_mudah"):
    user_answers = []
    
    for i, item in enumerate(questions):
        # Pembagian Kategori Soal
        if i == 0:
            st.subheader("Bagian 1: Wawasan Kebangsaan (Soal 1-35)")
            st.caption("Pancasila, UUD 1945, sejarah dasar, dan tata negara.")
        elif i == 35:
            st.markdown("---")
            st.subheader("Bagian 2: Isu Terkini Nasional & Global (Soal 36-55)")
            st.caption("Peristiwa penting, lingkungan, teknologi dasar, dan kesehatan global.")
        elif i == 55:
            st.markdown("---")
            st.subheader("Bagian 3: Kebijakan Pemerintah & Wawasan Pedesaan (Soal 56-100)")
            st.caption("Program strategis negara, bansos, tata kelola desa, dan geografi dasar Indonesia.")
            
        options_with_labels = [f"{chr(65+j)}. {opt}" for j, opt in enumerate(item["opts"])]
        
        ans = st.radio(item["q"], options_with_labels, index=None, key=f"pu_mudah_{i}")
        user_answers.append(ans)
        st.write("") 

    st.markdown("---")
    submitted = st.form_submit_button("Kumpulkan Jawaban & Cek Skor")

# Logika Penilaian
if submitted:
    score = 0
    salah = []
    
    for i, item in enumerate(questions):
        correct_option_label = f"{chr(65+item['ans_idx'])}. {item['opts'][item['ans_idx']]}"
        
        if user_answers[i] == correct_option_label:
            score += 1
        else:
            salah.append({
                "no": i + 1,
                "kategori": "Wawasan Kebangsaan" if i < 35 else ("Isu Terkini" if i < 55 else "Kebijakan & Desa"),
                "jawaban_user": user_answers[i] if user_answers[i] else "Tidak diisi",
                "jawaban_benar": correct_option_label
            })
            
    # Tampilkan Hasil
    st.success(f"🇮🇩 Skor Tes Pengetahuan Umum Kamu: {score} / 100")
    
    if score < 100:
        with st.expander("Lihat Soal yang Dijawab Salah & Kunci Jawabannya"):
            for err in salah:
                st.write(f"**Soal {err['no']}** ({err['kategori']})")
                st.write(f"❌ Jawabanmu: {err['jawaban_user']}")
                st.write(f"✅ Seharusnya: {err['jawaban_benar']}")
                st.write("---")
