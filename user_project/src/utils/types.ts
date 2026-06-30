export interface SizeOption {
  size: string;
  price: number;
}

export interface Product {
  id: string; // Will map to product_id in database
  name: string;
  price: number;
  description: string;
  longDescription?: string;
  image: string; // Base64 data URL or fallback image URL
  category: string;
  featured?: boolean;
  ingredients?: string[];
  allergens?: string[];
  inStock: boolean; // Will map to status in database
  quantity: number; // Added to match the quantity column in database
  sizeOptions?: SizeOption[]; // Optional size options with prices
}

export interface CartItem {
  product: Product;
  quantity: number;
  selectedSize?: string; // Selected size for products with size options
  selectedPrice?: number; // Price for the selected size
}

export interface Order {
  id: string;
  status: "order confirmation" | "Painting Ready" | "shipped" | "delivered";
  items: CartItem[];
  customer: Customer;
  total: number;
  date: string;
  deliveryMethod: "delivery" | "pickup";
  deliveryAddress?: string;
  paymentStatus?: "not paid" | "advance paid" | "full paid";
}

export interface Customer {
  id?: number; // Will map to user_id in database
  name: string;
  email: string;
  phone: string;
  address?: {
    street: string;
    city: string;
    state: string;
    postalCode: string;
    lat?: number;
    lng?: number;
  };
}

export interface User {
  id: number; // user_id in database
  name: string;
  email: string;
  phone: string;
  address?: string;
  role: 'user' | 'admin';
}

export interface Admin {
  id: number; // admin_id in database
  name: string;
  email: string;
}

export interface AuthUser {
  user_id: number;
  name: string;
  email: string;
  phone: string;
  role: 'user' | 'admin';
  address?: string;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegistrationData {
  name: string;
  email: string;
  phone: string;
  password: string;
  address?: string;
}
