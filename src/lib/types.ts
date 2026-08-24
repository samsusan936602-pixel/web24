export interface Product {
  id: string;
  slug: string;
  name: string;
  category: ProductCategory;
  subcategory?: string;
  price: number;
  compareAtPrice?: number;
  description: string;
  shortDescription: string;
  features: string[];
  specifications: { label: string; value: string }[];
  variants?: {
    name: string;
    options: { label: string; priceModifier?: number; image?: string }[];
  }[];
  images: string[];
  rating: number;
  reviewCount: number;
  inStock: boolean;
  isBestSeller?: boolean;
  isNew?: boolean;
  tags: string[];
}

export type ProductCategory =
  | "maintenance-kits"
  | "sharpening-tools"
  | "storage-organization"
  | "display-collection"
  | "cleaning-tools"
  | "edc-lifestyle";

export interface Category {
  slug: ProductCategory;
  name: string;
  description: string;
  image: string;
  icon: string;
  productCount: number;
}

export interface CartItem {
  productId: string;
  quantity: number;
  variantSelections?: { name: string; option: string }[];
  price: number;
  name: string;
  image: string;
  slug: string;
  category: string;
}

export interface User {
  id: string;
  email: string;
  firstName: string;
  lastName: string;
  createdAt: string;
}

export interface ShippingAddress {
  firstName: string;
  lastName: string;
  address1: string;
  address2?: string;
  city: string;
  state: string;
  zip: string;
  country: string;
  phone?: string;
}

export interface Order {
  id: string;
  items: CartItem[];
  subtotal: number;
  shipping: number;
  tax: number;
  total: number;
  status: "pending" | "processing" | "shipped" | "delivered";
  shippingAddress: ShippingAddress;
  createdAt: string;
}
