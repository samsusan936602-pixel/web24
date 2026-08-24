"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import Image from "next/image";
import { FiCheck } from "react-icons/fi";
import { formatPrice } from "@/lib/utils";
import { useCart } from "@/lib/context/CartContext";

const bundles = [
  {
    id: "bundle-starter",
    name: "Starter Care Bundle",
    description: "Everything you need to start maintaining your collection",
    price: 99,
    compareAtPrice: 139,
    includes: ["Detail Cleaning Kit", "EDC Organizer Pouch", "Microfiber Cloth Set"],
    image: "/images/bundle-starter.jpg",
  },
  {
    id: "bundle-premium",
    name: "Premium Collector Bundle",
    description: "The ultimate care and organization solution",
    price: 249,
    compareAtPrice: 329,
    includes: ["Premium Maintenance Kit", "Leather Storage Roll", "Collector Display Stand", "Cleaning Kit"],
    image: "/images/bundle-premium.jpg",
    featured: true,
  },
  {
    id: "bundle-travel",
    name: "Travel Maintenance Bundle",
    description: "Compact maintenance kit for the EDC enthusiast on the go",
    price: 79,
    compareAtPrice: 109,
    includes: ["Travel Cleaning Kit", "Compact Organizer", "Oil Applicator"],
    image: "/images/bundle-travel.jpg",
  },
];

export default function BundlesPage() {
  const { addItem } = useCart();

  return (
    <div className="pt-24 pb-20">
      <div className="section-padding py-12 bg-charcoal">
        <div className="container-max text-center">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <span className="text-brass text-sm uppercase tracking-[0.3em]">Gift Sets</span>
            <h1 className="font-display text-4xl md:text-5xl text-cream mt-3">Curated Bundles</h1>
            <p className="text-text-secondary mt-2 max-w-2xl mx-auto">
              Save more with our thoughtfully curated gift sets. Perfect for yourself or the collector in your life.
            </p>
          </motion.div>
        </div>
      </div>

      <div className="container-max section-padding mt-12">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {bundles.map((bundle, i) => (
            <motion.div
              key={bundle.id}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: i * 0.1 }}
              className={`card ${bundle.featured ? "border-brass ring-1 ring-brass/30" : ""}`}
            >
              {bundle.featured && (
                <div className="bg-brass text-matte-black text-xs font-bold uppercase tracking-wider text-center py-2">
                  Best Value
                </div>
              )}
              <div className="aspect-[4/3] overflow-hidden bg-matte-black relative">
                <Image src={bundle.image} alt={bundle.name} fill className="object-cover" sizes="(max-width: 768px) 100vw, 33vw" />
              </div>
              <div className="p-6">
                <h3 className="font-display text-xl text-cream mb-2">{bundle.name}</h3>
                <p className="text-text-secondary text-sm mb-4">{bundle.description}</p>
                <div className="flex items-center gap-3 mb-6">
                  <span className="font-display text-2xl text-cream">{formatPrice(bundle.price)}</span>
                  <span className="text-steel text-sm line-through">{formatPrice(bundle.compareAtPrice)}</span>
                  <span className="text-brass text-sm font-medium">
                    Save {Math.round((1 - bundle.price / bundle.compareAtPrice) * 100)}%
                  </span>
                </div>
                <ul className="space-y-2 mb-6">
                  {bundle.includes.map((item, j) => (
                    <li key={j} className="flex items-start gap-2 text-text-secondary text-sm">
                      <FiCheck className="text-brass mt-0.5 flex-shrink-0" size={16} />
                      {item}
                    </li>
                  ))}
                </ul>
                <button
                  onClick={() =>
                    addItem({
                      productId: bundle.id,
                      quantity: 1,
                      price: bundle.price,
                      name: bundle.name,
                      image: bundle.image,
                      slug: bundle.id,
                      category: "bundles",
                    })
                  }
                  className="btn-primary metal-shine w-full"
                >
                  Add Bundle to Cart
                </button>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </div>
  );
}
