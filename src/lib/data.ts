import { Category, Product } from "./types";
import scrapedProducts from "./scraped_products.json";

export const products: Product[] = scrapedProducts as Product[];

const countByCategory = (slug: string) =>
  products.filter((p) => p.category === slug).length;

export const categories: Category[] = [
  {
    slug: "maintenance-kits",
    name: "Maintenance Kits",
    description: "Premium care kits for keeping your tools in pristine condition",
    image: "/images/categories/maintenance-kits.jpg",
    icon: "maintenance",
    productCount: countByCategory("maintenance-kits"),
  },
  {
    slug: "sharpening-tools",
    name: "Sharpening Tools",
    description: "Precision sharpening accessories for the discerning enthusiast",
    image: "/images/categories/sharpening-tools.jpg",
    icon: "sharpening",
    productCount: countByCategory("sharpening-tools"),
  },
  {
    slug: "storage-organization",
    name: "Storage & Organization",
    description: "Organize and protect your collection with premium storage solutions",
    image: "/images/categories/storage-organization.jpg",
    icon: "storage",
    productCount: countByCategory("storage-organization"),
  },
  {
    slug: "display-collection",
    name: "Display Collection",
    description: "Showcase your collection with elegant display solutions",
    image: "/images/categories/display-collection.jpg",
    icon: "display",
    productCount: countByCategory("display-collection"),
  },
  {
    slug: "cleaning-tools",
    name: "Cleaning Tools",
    description: "Keep your gear clean with specialized cleaning accessories",
    image: "/images/categories/cleaning-tools.jpg",
    icon: "cleaning",
    productCount: countByCategory("cleaning-tools"),
  },
  {
    slug: "edc-lifestyle",
    name: "EDC Lifestyle",
    description: "Everyday carry organization and lifestyle accessories",
    image: "/images/categories/edc-lifestyle.jpg",
    icon: "edc",
    productCount: countByCategory("edc-lifestyle"),
  },
];
