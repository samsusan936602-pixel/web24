"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import Image from "next/image";

export default function BrandStory() {
  return (
    <section className="py-24 section-padding">
      <div className="container-max">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
          {/* Image */}
          <motion.div
            initial={{ opacity: 0, x: -40 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.8 }}
            className="relative"
          >
            <div className="aspect-[4/5] overflow-hidden rounded-lg relative">
              <Image
                src="/images/brand-story.jpg"
                alt="Craftsman workbench"
                fill
                className="object-cover"
                sizes="(max-width: 1024px) 100vw, 50vw"
              />
            </div>
            <div className="absolute -bottom-6 -right-6 bg-charcoal border border-brass p-6 rounded-lg max-w-xs hidden md:block">
              <p className="text-brass font-display text-3xl">100%</p>
              <p className="text-text-secondary text-sm">Crafted for collectors who appreciate quality tools</p>
            </div>
          </motion.div>

          {/* Content */}
          <motion.div
            initial={{ opacity: 0, x: 40 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.8 }}
          >
            <span className="text-brass text-sm uppercase tracking-[0.3em]">Our Story</span>
            <h2 className="font-display text-3xl md:text-5xl text-cream mt-4 mb-6 leading-tight">
              Built For People Who Appreciate Quality Tools
            </h2>
            <p className="text-text-secondary leading-relaxed mb-4">
              EdgeCraft was born from a simple belief: the tools you carry every day deserve the same
              care and attention as the collection you curate. We don't sell tools — we help you
              preserve, organize, and showcase them.
            </p>
            <p className="text-text-secondary leading-relaxed mb-8">
              From handcrafted leather storage rolls to precision maintenance kits, every product is
              designed with the collector in mind. Premium materials. Considered design. Lasting quality.
            </p>
            <div className="grid grid-cols-3 gap-6 mb-8">
              <div>
                <p className="font-display text-2xl text-brass">Premium</p>
                <p className="text-text-muted text-xs">Materials</p>
              </div>
              <div>
                <p className="font-display text-2xl text-brass">Handcrafted</p>
                <p className="text-text-muted text-xs">Quality</p>
              </div>
              <div>
                <p className="font-display text-2xl text-brass">Collector</p>
                <p className="text-text-muted text-xs">Focused</p>
              </div>
            </div>
            <Link href="/about" className="btn-secondary">
              Learn More About Us
            </Link>
          </motion.div>
        </div>
      </div>
    </section>
  );
}
