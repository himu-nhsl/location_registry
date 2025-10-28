-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Oct 28, 2025 at 08:34 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `hospital_registry`
--

-- --------------------------------------------------------

--
-- Table structure for table `locations`
--

CREATE TABLE `locations` (
  `id` int(11) NOT NULL,
  `code` varchar(50) NOT NULL,
  `status` enum('active','inactive','suspended') NOT NULL DEFAULT 'active',
  `operational_status` enum('operational','closed','temporary-closed','under-construction') NOT NULL DEFAULT 'operational',
  `name` varchar(200) NOT NULL,
  `other_name` varchar(200) DEFAULT NULL,
  `description` text DEFAULT NULL,
  `mode` enum('instance','kind') NOT NULL DEFAULT 'instance',
  `type` enum('hospital','clinic','pharmacy','laboratory','imaging-center','emergency-room','inpatient-ward','outpatient-department','surgical-unit','maternity-ward','pediatric-ward','icu') NOT NULL,
  `telecom` varchar(200) DEFAULT NULL,
  `part_of` int(11) DEFAULT NULL,
  `department` enum('administration','emergency','surgery','pediatrics','maternity','cardiology','neurology','oncology','orthopedics','radiology','laboratory','pharmacy','outpatient','inpatient') DEFAULT NULL,
  `contact_person` varchar(100) DEFAULT NULL,
  `contact_person_telecom` varchar(100) DEFAULT NULL,
  `how_to_find` text DEFAULT NULL,
  `use_for` text DEFAULT NULL,
  `is_deleted` tinyint(1) DEFAULT 0,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `last_updated` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `updated_by` varchar(100) DEFAULT 'system'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `locations`
--

INSERT INTO `locations` (`id`, `code`, `status`, `operational_status`, `name`, `other_name`, `description`, `mode`, `type`, `telecom`, `part_of`, `department`, `contact_person`, `contact_person_telecom`, `how_to_find`, `use_for`, `is_deleted`, `created_at`, `last_updated`, `updated_by`) VALUES
(1, 'HOSP-MAIN', 'active', 'operational', 'Main General Hospital', 'City General Hospital', 'Primary healthcare facility serving the metropolitan area', 'instance', 'hospital', '+1-555-0101, info@mainhospital.org', NULL, 'administration', 'Dr. James Wilson', '+1-555-0102', 'Located downtown near Central Park, accessible via Main Street exit from highway', 'Emergency services, surgeries, inpatient care, specialist consultations', 0, '2025-10-27 17:31:39', '2025-10-27 17:31:39', '1'),
(2, 'CLIN-NORTH', 'active', 'operational', 'Northside Community Clinic', 'Northside Medical Center', 'Community health clinic serving northern districts', 'instance', 'clinic', '+1-555-0201, north@hospital.org', NULL, 'outpatient', 'Nurse Maria Garcia', '+1-555-0202', 'Northside Shopping Plaza, 2nd floor, next to pharmacy', 'Primary care, vaccinations, health screenings, minor procedures', 0, '2025-10-27 17:31:39', '2025-10-27 17:31:39', '1'),
(3, 'PHARM-MAIN', 'active', 'operational', 'Main Hospital Pharmacy', 'Central Pharmacy', '24/7 pharmacy serving hospital patients and community', 'instance', 'pharmacy', '+1-555-0301, pharmacy@hospital.org', NULL, 'pharmacy', 'Pharmacist Robert Chen', '+1-555-0302', 'Ground floor, main hospital building, near emergency entrance', 'Prescription fulfillment, over-the-counter medications, medical supplies', 0, '2025-10-27 17:31:39', '2025-10-27 17:31:39', '1'),
(7, 'AEDGUH', 'active', 'operational', 'Ward 01', '', '', 'instance', 'hospital', '8763', 1, 'administration', '', '', '', '', 0, '2025-10-27 22:06:56', '2025-10-27 22:06:56', 'system'),
(8, 'AEDGUK', 'active', 'operational', 'Ward 02', '', '', 'instance', 'hospital', '8763', 1, 'administration', '', '', '', '', 0, '2025-10-27 22:07:44', '2025-10-27 22:07:44', 'system'),
(9, 'HYTRIO', 'active', 'operational', 'ICU', '', '', 'instance', 'icu', '', NULL, 'surgery', '', '', '', '', 1, '2025-10-27 22:09:31', '2025-10-28 01:09:11', 'system'),
(10, 'HYTRIP', 'active', 'operational', 'ICU', '', '', 'instance', 'icu', '', NULL, 'surgery', '', '', '', '', 1, '2025-10-27 22:09:51', '2025-10-28 01:13:12', 'system'),
(11, 'HYTRIY', 'active', 'operational', 'ICU', '', '', 'instance', 'icu', '', NULL, 'surgery', '', '', '', '', 0, '2025-10-27 22:13:28', '2025-10-27 22:13:28', 'system'),
(12, 'HYTRIN', 'active', 'operational', 'ICU 6', 'surgical ICU ', 'Surgical ICU for patients from ward 2,23', 'instance', 'icu', '6872', NULL, 'surgery', '', '', 'in the 7th floor of OPD', 'Storage', 0, '2025-10-27 22:16:16', '2025-10-27 22:18:52', 'system'),
(13, 'JGHEUE', 'active', 'operational', 'Clinic 2', 'surgical clinic', 'test', 'instance', 'clinic', '', 1, 'oncology', '', '', '', '', 0, '2025-10-28 00:09:45', '2025-10-28 00:25:37', '1');

-- --------------------------------------------------------

--
-- Table structure for table `location_history`
--

CREATE TABLE `location_history` (
  `id` int(11) NOT NULL,
  `location_id` int(11) NOT NULL,
  `action` enum('created','updated','deleted') NOT NULL,
  `changes` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`changes`)),
  `changed_by` varchar(100) DEFAULT 'System',
  `changed_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `snapshot` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`snapshot`))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `location_history`
--

INSERT INTO `location_history` (`id`, `location_id`, `action`, `changes`, `changed_by`, `changed_at`, `snapshot`) VALUES
(1, 1, 'created', '{\"action\": \"Location created\"}', '1', '2025-10-27 17:31:39', NULL),
(2, 2, 'created', '{\"action\": \"Location created\"}', '1', '2025-10-27 17:31:39', NULL),
(3, 3, 'created', '{\"action\": \"Location created\"}', '1', '2025-10-27 17:31:39', NULL),
(9, 12, 'created', '{\"action\": \"Location created\"}', 'system', '2025-10-27 22:16:16', '{\"id\": 12, \"code\": \"HYTRIN\", \"status\": \"active\", \"operational_status\": \"operational\", \"name\": \"ICU\", \"other_name\": \"\", \"description\": \"\", \"mode\": \"instance\", \"type\": \"icu\", \"telecom\": \"\", \"part_of\": null, \"department\": \"surgery\", \"contact_person\": \"\", \"contact_person_telecom\": \"\", \"how_to_find\": \"\", \"use_for\": \"\", \"is_deleted\": false, \"created_at\": \"2025-10-28T03:46:16\", \"last_updated\": \"2025-10-28T03:46:16\", \"updated_by\": \"system\", \"parent_name\": null}'),
(10, 12, 'updated', 'null', 'system', '2025-10-27 22:17:21', '{\"id\": 12, \"code\": \"HYTRIN\", \"status\": \"active\", \"operational_status\": \"operational\", \"name\": \"ICU\", \"other_name\": \"\", \"description\": \"\", \"mode\": \"instance\", \"type\": \"icu\", \"telecom\": \"\", \"part_of\": null, \"department\": \"surgery\", \"contact_person\": \"\", \"contact_person_telecom\": \"\", \"how_to_find\": \"in the 7th floor of OPD\", \"use_for\": \"Storage\", \"is_deleted\": false, \"created_at\": \"2025-10-28T03:46:16\", \"last_updated\": \"2025-10-28T03:46:16\", \"updated_by\": \"system\", \"parent_name\": null}'),
(11, 12, 'updated', 'null', 'system', '2025-10-27 22:18:52', '{\"id\": 12, \"code\": \"HYTRIN\", \"status\": \"active\", \"operational_status\": \"operational\", \"name\": \"ICU 6\", \"other_name\": \"surgical ICU \", \"description\": \"Surgical ICU for patients from ward 2,23\", \"mode\": \"instance\", \"type\": \"icu\", \"telecom\": \"6872\", \"part_of\": null, \"department\": \"surgery\", \"contact_person\": \"\", \"contact_person_telecom\": \"\", \"how_to_find\": \"in the 7th floor of OPD\", \"use_for\": \"Storage\", \"is_deleted\": false, \"created_at\": \"2025-10-28T03:46:16\", \"last_updated\": \"2025-10-28T03:47:21\", \"updated_by\": \"system\", \"parent_name\": null}'),
(12, 13, 'created', '{\"action\": \"Location created\"}', '1', '2025-10-28 00:09:45', '{\"id\": 13, \"code\": \"JGHEUE\", \"status\": \"active\", \"operational_status\": \"operational\", \"name\": \"Clinic 2\", \"other_name\": \"Medical clinic\", \"description\": \"test\", \"mode\": \"instance\", \"type\": \"clinic\", \"telecom\": \"\", \"part_of\": 1, \"department\": \"oncology\", \"contact_person\": \"\", \"contact_person_telecom\": \"\", \"how_to_find\": \"\", \"use_for\": \"\", \"is_deleted\": false, \"created_at\": \"2025-10-28T05:39:45\", \"last_updated\": \"2025-10-28T05:39:45\", \"updated_by\": \"1\", \"parent_name\": \"Main General Hospital\"}'),
(13, 13, 'updated', 'null', 'system', '2025-10-28 00:25:37', '{\"id\": 13, \"code\": \"JGHEUE\", \"status\": \"active\", \"operational_status\": \"operational\", \"name\": \"Clinic 2\", \"other_name\": \"surgical clinic\", \"description\": \"test\", \"mode\": \"instance\", \"type\": \"clinic\", \"telecom\": \"\", \"part_of\": 1, \"department\": \"oncology\", \"contact_person\": \"\", \"contact_person_telecom\": \"\", \"how_to_find\": \"\", \"use_for\": \"\", \"is_deleted\": false, \"created_at\": \"2025-10-28T05:39:45\", \"last_updated\": \"2025-10-28T05:39:45\", \"updated_by\": \"1\", \"parent_name\": \"Main General Hospital\"}'),
(14, 9, 'deleted', '{\"action\": \"Location soft deleted\"}', '1', '2025-10-28 01:09:11', '{\"id\": 9, \"code\": \"HYTRIO\", \"status\": \"active\", \"operational_status\": \"operational\", \"name\": \"ICU\", \"other_name\": \"\", \"description\": \"\", \"mode\": \"instance\", \"type\": \"icu\", \"telecom\": \"\", \"part_of\": null, \"department\": \"surgery\", \"contact_person\": \"\", \"contact_person_telecom\": \"\", \"how_to_find\": \"\", \"use_for\": \"\", \"is_deleted\": false, \"created_at\": \"2025-10-28T03:39:31\", \"last_updated\": \"2025-10-28T03:39:31\", \"updated_by\": \"system\", \"parent_name\": null}'),
(15, 10, 'deleted', '{\"action\": \"Location soft deleted\"}', '1', '2025-10-28 01:13:12', '{\"id\": 10, \"code\": \"HYTRIP\", \"status\": \"active\", \"operational_status\": \"operational\", \"name\": \"ICU\", \"other_name\": \"\", \"description\": \"\", \"mode\": \"instance\", \"type\": \"icu\", \"telecom\": \"\", \"part_of\": null, \"department\": \"surgery\", \"contact_person\": \"\", \"contact_person_telecom\": \"\", \"how_to_find\": \"\", \"use_for\": \"\", \"is_deleted\": false, \"created_at\": \"2025-10-28T03:39:51\", \"last_updated\": \"2025-10-28T03:39:51\", \"updated_by\": \"system\", \"parent_name\": null}');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(80) NOT NULL,
  `email` varchar(120) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `role` enum('admin','group1','group2','group3') NOT NULL DEFAULT 'group3',
  `is_active` tinyint(1) DEFAULT 1,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `last_login` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `email`, `password_hash`, `first_name`, `last_name`, `role`, `is_active`, `created_at`, `updated_at`, `last_login`) VALUES
(1, 'admin', 'admin@hospital.org', '$2b$12$LQv3c1yqBWVHxkd0L6kZrOa7Tf5cWkCJQY9QYbX3rWz1cJtK9nY7a', 'System', 'Administrator', 'admin', 1, '2025-10-27 17:31:39', '2025-10-27 17:31:39', NULL),
(2, 'manager1', 'manager1@hospital.org', '$2b$12$LQv3c1yqBWVHxkd0L6kZrOa7Tf5cWkCJQY9QYbX3rWz1cJtK9nY7a', 'John', 'Manager', 'group2', 1, '2025-10-27 17:31:39', '2025-10-27 17:31:39', NULL),
(3, 'viewer1', 'viewer1@hospital.org', '$2b$12$LQv3c1yqBWVHxkd0L6kZrOa7Tf5cWkCJQY9QYbX3rWz1cJtK9nY7a', 'Sarah', 'Viewer', 'group3', 1, '2025-10-27 17:31:39', '2025-10-27 17:31:39', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `user_history`
--

CREATE TABLE `user_history` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `action` enum('created','updated','deactivated') NOT NULL,
  `changes` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`changes`)),
  `changed_by` int(11) NOT NULL,
  `changed_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `locations`
--
ALTER TABLE `locations`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `code` (`code`),
  ADD KEY `part_of` (`part_of`),
  ADD KEY `updated_by` (`updated_by`),
  ADD KEY `idx_locations_code` (`code`),
  ADD KEY `idx_locations_status` (`status`),
  ADD KEY `idx_locations_type` (`type`),
  ADD KEY `idx_locations_is_deleted` (`is_deleted`);

--
-- Indexes for table `location_history`
--
ALTER TABLE `location_history`
  ADD PRIMARY KEY (`id`),
  ADD KEY `location_id` (`location_id`),
  ADD KEY `changed_by` (`changed_by`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`),
  ADD KEY `idx_users_username` (`username`),
  ADD KEY `idx_users_email` (`email`),
  ADD KEY `idx_users_role` (`role`);

--
-- Indexes for table `user_history`
--
ALTER TABLE `user_history`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `changed_by` (`changed_by`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `locations`
--
ALTER TABLE `locations`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- AUTO_INCREMENT for table `location_history`
--
ALTER TABLE `location_history`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `user_history`
--
ALTER TABLE `user_history`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `locations`
--
ALTER TABLE `locations`
  ADD CONSTRAINT `locations_ibfk_1` FOREIGN KEY (`part_of`) REFERENCES `locations` (`id`);

--
-- Constraints for table `location_history`
--
ALTER TABLE `location_history`
  ADD CONSTRAINT `location_history_ibfk_1` FOREIGN KEY (`location_id`) REFERENCES `locations` (`id`);

--
-- Constraints for table `user_history`
--
ALTER TABLE `user_history`
  ADD CONSTRAINT `user_history_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `user_history_ibfk_2` FOREIGN KEY (`changed_by`) REFERENCES `users` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
