"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import { FiTool, FiZap, FiPackage, FiEye, FiDroplet, FiBriefcase } from "react-icons/fi";

const categoryEntries = [
  {
    href: "/shop/maintenance-kits",
    title: "Maintenance",
    description: "Premium care kits & maintenance solutions",
    icon: FiTool,
    image: "/images/cat-maintenance.jpg",
  },
  {
    href: "/shop/sharpening-tools",
    title: "Sharpening",
    description: "Precision sharpening accessories & guides",
    icon: FiZap,
    image: "/images/cat-sharpening.jpg",
  },
  {
    href: "/shop/storage-organization",
    title: "Storage",
    description: "Leather rolls, organizers & drawer systems",
    icon: FiPackage,
    image: "/images/cat-storage.jpg",
  },
  {
    href: "/shop/display-collection",
    title: "Display",
    description: "Elegant display stands & collector cases",
    icon: FiEye,
    image: "/images/cat-display.jpg",
  },
  {
    href: "/shop/cleaning-tools",
    title: "Cleaning",
    description: "Specialized cleaning tools & accessories",
    icon: FiDroplet,
    image: "/images/cat-cleaning.jpg",
  },
  {
    href: "/shop/edc-lifestyle",
    title: "EDC Lifestyle",
    description: "Everyday carry organization & accessories",
    icon: FiBriefcase,
    image: "/images/cat-edc.jpg",
  },
];

export default function CategoryGrid() {
  return (
    <section className="py-24 section-padding">
      <div className="container-max">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
          className="text-center mb-16"
        >
          <span className="text-brass text-sm uppercase tracking-[0.3em]">Explore</span>
          <h2 className="font-display text-3xl md:text-5xl text-cream mt-4">
            Find What You Need
          </h2>
        </motion.div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {categoryEntries.map((cat, i) => {
            const Icon = cat.icon;
            return (
              <motion.div
                key={cat.href}
                initial={{ opacity: 0, y: 40 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.5, delay: i * 0.1 }}
              >
                <Link href={cat.href} className="group block relative overflow-hidden rounded-lg h-80">
                  <div
                    className="absolute inset-0 bg-cover bg-center transition-transform duration-700 group-hover:scale-110"
                    style={{ backgroundImage: `url('${cat.image}')` }}
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-matte-black via-matte-black/50 to-transparent" />
                  <div className="absolute inset-0 flex flex-col justify-end p-6">
                    <Icon className="text-brass mb-3" size={28} />
                    <h3 className="font-display text-2xl text-cream mb-2">{cat.title}</h3>
                    <p className="text-text-secondary text-sm mb-3">{cat.description}</p>
                    <span className="text-brass text-sm flex items-center gap-2 opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                      Shop Now →
                    </span>
                  </div>
                </Link>
              </motion.div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
