-- MySQL dump 10.13  Distrib 8.0.41, for Win64 (x86_64)
--
-- Host: localhost    Database: bakes_db
-- ------------------------------------------------------
-- Server version	8.0.41

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `phone` varchar(15) NOT NULL,
  `address` text,
  `role` enum('user','admin') NOT NULL DEFAULT 'user',
  `password_hash` varchar(255) NOT NULL,
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `email` (`email`),
  UNIQUE KEY `unique_phone` (`phone`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'John Doe','john.doe@example.com','1234567890','123 Main St, City, Country','user','hashed_password'),(4,'Thrisha k','thrishuthrisha@gmail.com','08838233012','no.269,new diamond nagar','user','$2b$12$bvRpwzOW.tJFK.OXt/GFVuktkFTGJmLixrIRIUYPCyMs/EpRo8nNa'),(6,'thrisha k','thrishuthrisha2@gmail.com','8838233012','no.23','user','$2b$12$1hR1i0MxrRhOMqTLu.8/7uZLXX4y604Squq8bzmOr4I1edQ.BeYFe'),(7,'krishnamoorthy','krishnamoorthy@gmail.com','9444224996','no.269 new diamond nagar','user','$2b$12$x5sGU21abZnNR8BYVMpdAOhRhffzV37Xg7BikYw8DhwhE9y5mBdZ2'),(8,'jyothi k','jyothikrishna@gmail.com','+919025526458','no.269 new diamond nagar','user','$2b$12$FWmwxPCRu5JlGiEtKt8L.u46rXM/Pbyz9hwPIeR84JG/0.nYqSjmG'),(9,'Thrisha k','thrishuthrisha7@gmail.com','+918838233011','bharath nagar,jj3483u4bhjbjjusubw','user','$2b$12$WasiiCN8HxeioFgO2EtLB.tOlKtUenG4d/mHCvr3nm64JhIaG74k.'),(10,'Thrisha k','thrishuthrisha9@gmail.com','+918838233012','bharath nagar,jj3483u4bhjbjjusubw','user','$2b$12$RUpb9idteuoRx9xHjrUMA.Djx011TKxBUvNN4ueyY6MHLE/yVUJvy'),(11,'Thrisha k','thrishuthrisha8@gmail.com','+918838233013','bharath nagar,jj3483u4bhjbjjusubw','user','$2b$12$ug98Tj//kb5Oya9sbAnyk.vwhhgJTzWjmv91AwknMjj0kP1EiQXIu');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-05-13 12:35:48
