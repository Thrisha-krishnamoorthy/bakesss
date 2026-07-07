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
-- Table structure for table `orders`
--

DROP TABLE IF EXISTS `orders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `orders` (
  `order_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `order_status` enum('pending','order confirmation','baked','shipped','delivered') NOT NULL DEFAULT 'pending',
  `total_price` decimal(10,2) NOT NULL,
  `delivery_type` enum('pickup','delivery') NOT NULL,
  `delivery_address` text,
  `payment_status` enum('not paid','advance paid','full paid') NOT NULL DEFAULT 'not paid',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `payment_method` enum('cod','advance') NOT NULL DEFAULT 'cod',
  `advance_payment` decimal(10,2) DEFAULT '0.00',
  `map_link` varchar(255) DEFAULT NULL,
  `sizes` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`order_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=71 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `orders`
--

LOCK TABLES `orders` WRITE;
/*!40000 ALTER TABLE `orders` DISABLE KEYS */;
INSERT INTO `orders` VALUES (4,1,'baked',15.99,'delivery','123 Main St, City, Country','advance paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(5,1,'pending',31.98,'delivery','123 Main St, City, Country','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(6,1,'pending',41.98,'pickup','123 Main Street','advance paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(10,4,'delivered',2100.00,'delivery','123 Street, City','full paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(11,4,'shipped',3000.00,'delivery','123 Street, City','advance paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(12,4,'shipped',41.98,'delivery','no.23, pudukottai, Tamil Nadu 622001','advance paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(13,4,'shipped',29.95,'delivery','no.269, pudukkottai, tamilnadu 622003','advance paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(14,4,'shipped',1155.00,'delivery','269, pudukkottai, TN 622001','advance paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(15,4,'shipped',127.92,'delivery','269, pudukkottai, TN 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(16,4,'shipped',55.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(17,4,'shipped',165.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(18,4,'shipped',11.98,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(19,4,'shipped',10.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(20,4,'shipped',12.99,'delivery','no.23, pudukottai, Tamil Nadu 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(21,7,'order confirmation',67.00,'delivery','no.269 new diamond, pudukottai, Tamil Nadu 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(22,4,'order confirmation',25.99,'delivery','no.23, pudukottai, Tamil Nadu 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(23,4,'order confirmation',5.99,'delivery','no.23, pudukottai, Tamil Nadu 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(24,8,'order confirmation',15.00,'delivery','no.269 new diamond, pudukottai, Tamil Nadu 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(25,4,'order confirmation',15.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(26,4,'order confirmation',10.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(27,4,'order confirmation',15.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(28,4,'order confirmation',60.00,'delivery','no.23, pudukottai, Tamil Nadu 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(29,8,'order confirmation',15.00,'delivery','no.23, pudukottai, Tamil Nadu 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(30,4,'order confirmation',15.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-03-30 10:15:04','cod',0.00,NULL,NULL),(31,10,'order confirmation',5.99,'delivery','','not paid','2025-03-30 14:29:06','cod',0.00,NULL,NULL),(32,10,'order confirmation',15.00,'delivery','','not paid','2025-03-30 14:46:37','cod',0.00,NULL,NULL),(33,4,'order confirmation',15.00,'delivery','','not paid','2025-03-30 14:57:26','cod',0.00,NULL,NULL),(34,4,'order confirmation',31.13,'delivery','','not paid','2025-03-30 15:55:11','cod',0.00,NULL,NULL),(35,4,'baked',15.99,'delivery','','advance paid','2025-03-31 05:10:20','cod',0.00,NULL,NULL),(36,7,'order confirmation',15.00,'delivery','','not paid','2025-03-31 05:46:39','cod',0.00,NULL,NULL),(37,11,'pending',134.84,'delivery','Anna Chattiram, Pudukkottai, Tamil Nadu 622003','not paid','2025-03-31 11:11:47','cod',0.00,NULL,NULL),(38,11,'pending',1008.13,'delivery','Anna Chattiram, Pudukkottai, Tamil Nadu 622003','advance paid','2025-03-31 11:16:13','advance',504.07,NULL,NULL),(39,11,'delivered',1000.00,'delivery','Anna Chattiram, Pudukkottai, Tamil Nadu 622003','advance paid','2025-03-31 11:29:06','advance',500.00,NULL,NULL),(40,11,'pending',1000.00,'delivery','Anna Chattiram, Pudukkottai, Tamil Nadu 622003','not paid','2025-03-31 11:42:13','advance',500.00,NULL,NULL),(41,11,'pending',1000.00,'delivery','Anna Chattiram, Pudukkottai, Tamil Nadu 622003','not paid','2025-03-31 11:52:45','advance',500.00,NULL,NULL),(42,11,'pending',1000.00,'delivery','new diamond nagar, Pudukkottai, Tamil Nadu 622003','not paid','2025-03-31 11:53:59','advance',500.00,NULL,NULL),(43,11,'delivered',1092.97,'delivery','Anna Chattiram, Pudukkottai, Tamil Nadu 622003','full paid','2025-03-31 16:25:05','advance',546.49,NULL,NULL),(44,4,'order confirmation',45.00,'delivery','Anna Chattiram, Pudukkottai, Tamil Nadu 622003','advance paid','2025-03-31 17:09:38','cod',0.00,NULL,NULL),(45,4,'pending',60.00,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','not paid','2025-04-05 14:53:35','cod',0.00,NULL,NULL),(46,4,'pending',10.00,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','not paid','2025-04-05 16:01:07','cod',0.00,NULL,NULL),(47,4,'pending',5.99,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','not paid','2025-04-05 16:18:13','cod',0.00,'',NULL),(48,4,'pending',5.99,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','not paid','2025-04-05 16:22:44','cod',0.00,'https://www.google.com/maps?q=10.358528099529165,78.8171769017787',NULL),(49,4,'pending',517.97,'delivery','new diamond nagar ,Kosalakkudi, Pudukkottai, Tamil Nadu 622003','advance paid','2025-04-07 11:14:16','cod',0.00,'https://www.google.com/maps?q=10.358541826706775,78.81710503596652',NULL),(50,4,'pending',2000.00,'pickup','','not paid','2025-04-07 11:25:45','advance',1000.00,'',NULL),(51,4,'shipped',150.00,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','advance paid','2025-04-07 11:47:42','cod',0.00,'https://www.google.com/maps?q=10.358779,78.817291',NULL),(52,4,'delivered',1005.99,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','full paid','2025-04-09 12:09:19','advance',503.00,'https://www.google.com/maps?q=10.3586855,78.81711549999999',NULL),(53,4,'pending',1000.00,'pickup','','not paid','2025-04-09 12:39:17','advance',500.00,'',NULL),(54,4,'shipped',1000.00,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','full paid','2025-04-09 12:47:33','advance',500.00,'https://www.google.com/maps?q=10.358470020993495,78.81715504760496',NULL),(55,4,'pending',1000.00,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','not paid','2025-04-17 13:42:57','advance',500.00,'https://www.google.com/maps?q=10.358602102370888,78.81723494412792',NULL),(56,4,'shipped',1000.00,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','advance paid','2025-04-17 14:14:56','advance',500.00,'https://www.google.com/maps?q=10.358779,78.81729099999998',NULL),(57,4,'order confirmation',10.00,'delivery','Kosalakkudi, Pudukkottai, Tamil Nadu 622003','not paid','2025-05-02 09:44:34','cod',0.00,'https://www.google.com/maps?q=10.358779,78.817291',NULL),(58,4,'pending',20000.00,'delivery','bharath nagar,jj3483u4bhjbjjusubw, jueujdnf, jbubddbdfjen 622001','not paid','2025-10-14 15:34:29','advance',10000.00,'https://www.google.com/maps?q=0,0',NULL),(59,4,'pending',18000.00,'pickup','','not paid','2025-10-15 09:47:37','advance',9000.00,'',NULL),(60,4,'pending',5000.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-10-15 10:30:22','advance',2500.00,'',NULL),(61,4,'pending',5000.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-10-15 10:31:23','advance',2500.00,'',NULL),(65,4,'pending',6000.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-10-17 10:40:56','advance',3000.00,'',NULL),(66,4,'pending',10000.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-10-17 10:52:21','advance',5000.00,'','14*18'),(67,4,'pending',4999.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-10-17 12:28:02','advance',2499.50,'','8*10'),(68,4,'pending',4999.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-10-17 12:30:20','advance',2499.50,'','8*10'),(69,4,'pending',14997.00,'delivery','no.23 bharath nagar,pudukkottai, pudukkottai, TN 622001','not paid','2025-10-17 13:13:42','advance',7498.50,'','8*10,8*10'),(70,4,'pending',13998.00,'pickup','','not paid','2026-05-12 11:38:03','advance',6999.00,'','15*12,8*10');
/*!40000 ALTER TABLE `orders` ENABLE KEYS */;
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
