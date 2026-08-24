"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import Image from "next/image";
import { FiStar, FiArrowRight } from "react-icons/fi";
import { products } from "@/lib/data";
import { formatPrice, getStarRating } from "@/lib/utils";
import { useCart } from "@/lib/context/CartContext";

export default function BestSellers() {
  const bestSellers = products.filter((p) => p.isBestSeller).slice(0, 5);
  const { addItem } = useCart();

  return (
    <section className="py-24 section-padding bg-charcoal">
      <div className="container-max">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
          className="flex items-end justify-between mb-12 flex-wrap gap-4"
        >
          <div>
            <span className="text-brass text-sm uppercase tracking-[0.3em]">Top Rated</span>
            <h2 className="font-display text-3xl md:text-5xl text-cream mt-4">Best Sellers</h2>
          </div>
          <Link
            href="/shop"
            className="text-text-secondary hover:text-brass transition-colors flex items-center gap-2 text-sm"
          >
            View All Products <FiArrowRight />
          </Link>
        </motion.div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-6">
          {bestSellers.map((product, i) => {
            const { full, half, empty } = getStarRating(product.rating);
            return (
              <motion.div
                key={product.id}
                initial={{ opacity: 0, y: 40 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.5, delay: i * 0.1 }}
                className="card group"
              >
                <Link href={`/shop/${product.category}/${product.slug}`} className="block">
                  <div className="aspect-square overflow-hidden bg-matte-black relative">
                    <Image
                      src={product.images[0]}
                      alt={product.name}
                      fill
                      className="object-cover transition-transform duration-700 group-hover:scale-105"
                      sizes="(max-width: 640px) 100vw, (max-width: 1024px) 33vw, 20vw"
                    />
                  </div>
                </Link>
                <div className="p-4">
                  <div className="flex items-center gap-1 mb-2">
                    {[...Array(full)].map((_, i) => (
                      <FiStar key={`f${i}`} className="text-brass fill-brass" size={12} />
                    ))}
                    {half && <FiStar className="text-brass" size={12} />}
                    {[...Array(empty)].map((_, i) => (
                      <FiStar key={`e${i}`} className="text-steel" size={12} />
                    ))}
                    <span className="text-text-muted text-xs ml-1">({product.reviewCount})</span>
                  </div>
                  <Link href={`/shop/${product.category}/${product.slug}`}>
                    <h3 className="text-cream text-sm font-medium mb-1 truncate hover:text-brass transition-colors">
                      {product.name}
                    </h3>
                  </Link>
                  <p className="text-text-secondary text-xs mb-3 line-clamp-2">{product.shortDescription}</p>
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <span className="text-cream font-semibold">{formatPrice(product.price)}</span>
                      {product.compareAtPrice && (
                        <span className="text-steel text-xs line-through">{formatPrice(product.compareAtPrice)}</span>
                      )}
                    </div>
                    <button
                      onClick={() =>
                        addItem({
                          productId: product.id,
                          quantity: 1,
                          price: product.price,
                          name: product.name,
                          image: product.images[0],
                          slug: product.slug,
                          category: product.category,
                        })
                      }
                      className="text-brass hover:text-cream transition-colors text-xs font-medium"
                    >
                      Add +
                    </button>
                  </div>
                </div>
              </motion.div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
