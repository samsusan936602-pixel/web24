"use client";

import { useState, useMemo } from "react";
import { useParams } from "next/navigation";
import { motion } from "framer-motion";
import { products, categories } from "@/lib/data";
import ProductCard from "@/components/product/ProductCard";
import Link from "next/link";
import { FiChevronRight } from "react-icons/fi";

export default function CategoryPage() {
  const params = useParams();
  const categorySlug = params.category as string;
  const [sortBy, setSortBy] = useState("featured");

  const category = categories.find((c) => c.slug === categorySlug);

  const categoryProducts = useMemo(() => {
    let result = products.filter((p) => p.category === categorySlug);
    switch (sortBy) {
      case "price-low":
        result.sort((a, b) => a.price - b.price);
        break;
      case "price-high":
        result.sort((a, b) => b.price - a.price);
        break;
      case "rating":
        result.sort((a, b) => b.rating - a.rating);
        break;
      case "name":
        result.sort((a, b) => a.name.localeCompare(b.name));
        break;
    }
    return result;
  }, [categorySlug, sortBy]);

  if (!category) {
    return (
      <div className="pt-32 pb-20 text-center">
        <h1 className="font-display text-3xl text-cream mb-4">Category Not Found</h1>
        <Link href="/shop" className="btn-primary">Back to Shop</Link>
      </div>
    );
  }

  return (
    <div className="pt-24 pb-20">
      {/* Breadcrumb */}
      <div className="section-padding pt-8">
        <div className="container-max flex items-center gap-2 text-sm text-text-muted">
          <Link href="/" className="hover:text-brass transition-colors">Home</Link>
          <FiChevronRight size={14} />
          <Link href="/shop" className="hover:text-brass transition-colors">Shop</Link>
          <FiChevronRight size={14} />
          <span className="text-cream">{category.name}</span>
        </div>
      </div>

      {/* Header */}
      <div className="section-padding py-12 mt-4 bg-charcoal">
        <div className="container-max">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <span className="text-brass text-sm uppercase tracking-[0.3em]">{category.name}</span>
            <h1 className="font-display text-4xl md:text-5xl text-cream mt-3">{category.name}</h1>
            <p className="text-text-secondary mt-2 max-w-2xl">{category.description}</p>
          </motion.div>
        </div>
      </div>

      {/* Products */}
      <div className="container-max section-padding mt-8">
        <div className="flex items-center justify-between mb-6 flex-wrap gap-4">
          <p className="text-text-secondary text-sm">
            {categoryProducts.length} {categoryProducts.length === 1 ? "product" : "products"}
          </p>
          <select
            value={sortBy}
            onChange={(e) => setSortBy(e.target.value)}
            className="input-field text-sm py-2 w-auto"
          >
            <option value="featured">Featured</option>
            <option value="price-low">Price: Low to High</option>
            <option value="price-high">Price: High to Low</option>
            <option value="rating">Top Rated</option>
            <option value="name">Name: A to Z</option>
          </select>
        </div>

        {categoryProducts.length > 0 ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {categoryProducts.map((product, i) => (
              <motion.div
                key={product.id}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.4, delay: i * 0.05 }}
              >
                <ProductCard product={product} />
              </motion.div>
            ))}
          </div>
        ) : (
          <div className="text-center py-20">
            <p className="text-text-secondary text-lg">Products coming soon to this category.</p>
            <Link href="/shop" className="btn-secondary mt-4">Browse All Products</Link>
          </div>
        )}
      </div>
    </div>
  );
}
