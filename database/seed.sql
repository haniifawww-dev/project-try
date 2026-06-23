-- Seed data untuk database aplikasi manajemen sekolah

INSERT INTO users (username, password, full_name, role, email)
VALUES
  ('admin', 'admin123', 'Administrator Sekolah', 'admin', 'admin@sekolah.id'),
  ('operator', 'operator123', 'Operator Sekolah', 'operator', 'operator@sekolah.id');

INSERT INTO teachers (nik, full_name, email, subject, phone)
VALUES
  ('198704152019031001', 'Ibu Sri Hartati', 'sri.hartati@sekolah.id', 'Matematika', '081234567890'),
  ('198905102019031002', 'Bapak Rudi Hartono', 'rudi.hartono@sekolah.id', 'Bahasa Indonesia', '081298765432');

INSERT INTO parents (full_name, relation, phone, email, address)
VALUES
  ('Siti Aminah', 'Ibu', '081322334455', 'siti.aminah@mail.com', 'Jl. Merdeka No. 12'),
  ('Andi Susilo', 'Ayah', '081398765432', 'andi.susilo@mail.com', 'Jl. Kemerdekaan No. 4');

INSERT INTO classes (name, grade, homeroom_teacher_id)
VALUES
  ('X IPA 1', 10, 1),
  ('XI IPS 2', 11, 2);

INSERT INTO students (nisn, full_name, birth_date, gender, class_id, parent_id, address, phone, status)
VALUES
  ('0123456789', 'Aulia Rahma', '2008-06-18', 'P', 1, 1, 'Jl. Melati No. 8', '081233344455', 'active'),
  ('9876543210', 'Budi Pratama', '2007-02-12', 'L', 2, 2, 'Jl. Kenanga No. 3', '081244455566', 'active');

INSERT INTO documents (student_id, type, status, notes)
VALUES
  (1, 'Formulir Pendaftaran', 'complete', 'Lengkap dan terverifikasi'),
  (1, 'Rapor Terakhir', 'pending', 'Menunggu scan ulang'),
  (2, 'Formulir Pendaftaran', 'complete', 'Sudah diverifikasi'),
  (2, 'Surat Keterangan Sehat', 'missing', 'Perlu dilengkapi');

INSERT INTO announcements (title, content, published_by, is_active)
VALUES
  ('Pengumpulan Raport', 'Pengumpulan raport semester genap akan ditutup tanggal 30 Juni 2026.', 1, 1),
  ('Jadwal Ujian', 'Jadwal ujian tengah semester akan diumumkan pada minggu depan.', 1, 1);

INSERT INTO checklist_items (name, description, status, progress, note)
VALUES
  ('Data siswa lengkap', 'Verifikasi kelengkapan data siswa.', 'Selesai', 89, '312/350 terverifikasi'),
  ('Data orang tua', 'Lengkapi informasi orang tua dan kontak.', 'Dalam Proses', 76, '24 data belum terisi'),
  ('Riwayat kesehatan', 'Rekam medis dan catatan kesehatan siswa.', 'Belum Lengkap', 54, '17 siswa perlu update'),
  ('Foto dan dokumen', 'Upload foto dan dokumen penting siswa.', 'Selesai', 100, '100% upload berhasil'),
  ('Ijazah dan rapor', 'Dokumen nilai untuk arsip.', 'Dalam Proses', 68, '30 file masih ditinjau');
