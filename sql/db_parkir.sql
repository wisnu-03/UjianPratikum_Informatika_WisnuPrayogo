-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Waktu pembuatan: 26 Des 2025 pada 12.05
-- Versi server: 10.4.32-MariaDB
-- Versi PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_parkir`
--

-- --------------------------------------------------------

--
-- Struktur dari tabel `kategori_kendaraan`
--

CREATE TABLE `kategori_kendaraan` (
  `id_kategori` int(11) NOT NULL,
  `nama_kategori` varchar(50) NOT NULL,
  `keterangan` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `kategori_kendaraan`
--

INSERT INTO `kategori_kendaraan` (`id_kategori`, `nama_kategori`, `keterangan`) VALUES
(16, 'Motor', 'Kendaraan roda dua'),
(17, 'Mobil', 'Kendaraan roda empat'),
(18, 'becak', 'kendaraan roda tiga');

-- --------------------------------------------------------

--
-- Struktur dari tabel `parkir`
--

CREATE TABLE `parkir` (
  `id_parkir` int(11) NOT NULL,
  `plat_nomor` varchar(15) NOT NULL,
  `id_kategori` int(11) NOT NULL,
  `waktu_masuk` datetime NOT NULL,
  `waktu_keluar` datetime DEFAULT NULL,
  `biaya` int(11) DEFAULT NULL,
  `id_petugas` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `parkir`
--

INSERT INTO `parkir` (`id_parkir`, `plat_nomor`, `id_kategori`, `waktu_masuk`, `waktu_keluar`, `biaya`, `id_petugas`) VALUES
(17, 'C 4356 CH', 16, '2025-12-25 18:54:21', '2025-12-25 19:13:41', 5000, 2),
(19, 'A 4356 HC', 17, '2025-12-25 19:33:20', '2025-12-25 19:36:46', 3000, 2),
(20, 'X 6785 BH', 17, '2025-12-25 19:52:29', '2025-12-25 22:13:20', 9000, 2),
(21, 'B 1234 ABC', 16, '2025-12-25 20:08:24', '2025-12-25 21:49:49', 6000, 3),
(22, 'H 4653 EW', 17, '2025-12-25 20:09:41', '2025-12-25 21:49:42', 6000, 3),
(23, 'D 3241 YH', 16, '2025-12-25 20:09:59', NULL, NULL, 3),
(24, 'J 6749 HG', 16, '2025-12-25 20:10:16', NULL, NULL, 3),
(26, 'SD 3267 HK', 18, '2025-12-25 22:14:57', NULL, NULL, 1),
(27, 'C 8792 KL', 17, '2025-12-26 18:03:38', NULL, NULL, 3),
(28, 'V 8671 HJ', 16, '2025-12-26 18:03:59', NULL, NULL, 3);

-- --------------------------------------------------------

--
-- Struktur dari tabel `users`
--

CREATE TABLE `users` (
  `id_user` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` enum('admin','petugas') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `users`
--

INSERT INTO `users` (`id_user`, `username`, `password`, `role`) VALUES
(1, 'admin', 'scrypt:32768:8:1$2xG2H5xZqDiPdfzR$840bd85a3f8ad784b88ba5205262dd53fa26e6f7f6446eb9965ffc87ce521df983996bf1c78ff614fdfbf2b16aaefefa9bd279eb91a3dba0e21ebf87eeb53e8f', 'admin'),
(2, 'cecep', 'scrypt:32768:8:1$zM2q4pnI4u9XbyJK$4b4f6ca3799dc41f0d915444e076728f73b6b5a431b56849b1c659d87e0422753faf3c538459a667f312769b22038cb33b73c429ed61b1ccb4c864f5a36a17af', 'petugas'),
(3, 'wisnu', 'scrypt:32768:8:1$gNy1RZrklIXBzyj2$6cf01b6e3ffd45ecca3ee9587d47e1be372d33d852bbcb068f3231567763c078b0873b292ab97503d53ea93d690d657d87c18e02ab1541d0e2b27b049e2b8385', 'petugas');

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `kategori_kendaraan`
--
ALTER TABLE `kategori_kendaraan`
  ADD PRIMARY KEY (`id_kategori`);

--
-- Indeks untuk tabel `parkir`
--
ALTER TABLE `parkir`
  ADD PRIMARY KEY (`id_parkir`),
  ADD KEY `id_kategori` (`id_kategori`),
  ADD KEY `id_petugas` (`id_petugas`);

--
-- Indeks untuk tabel `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id_user`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT untuk tabel yang dibuang
--

--
-- AUTO_INCREMENT untuk tabel `kategori_kendaraan`
--
ALTER TABLE `kategori_kendaraan`
  MODIFY `id_kategori` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT untuk tabel `parkir`
--
ALTER TABLE `parkir`
  MODIFY `id_parkir` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=29;

--
-- AUTO_INCREMENT untuk tabel `users`
--
ALTER TABLE `users`
  MODIFY `id_user` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `parkir`
--
ALTER TABLE `parkir`
  ADD CONSTRAINT `parkir_ibfk_1` FOREIGN KEY (`id_kategori`) REFERENCES `kategori_kendaraan` (`id_kategori`),
  ADD CONSTRAINT `parkir_ibfk_2` FOREIGN KEY (`id_petugas`) REFERENCES `users` (`id_user`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
