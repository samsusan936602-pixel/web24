"use client";

import { motion } from "framer-motion";
import Link from "next/link";

export default function AboutPage() {
  return (
    <div className="pt-24 pb-20">
      {/* Hero */}
      <div className="relative h-[50vh] flex items-center justify-center overflow-hidden">
        <div className="absolute inset-0 bg-cover bg-center" style={{ backgroundImage: "url('/images/about-hero.jpg')" }} />
        <div className="absolute inset-0 bg-matte-black/70" />
        <div className="relative z-10 text-center section-padding">
          <motion.h1
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="font-display text-4xl md:text-6xl text-cream"
          >
            Our Story
          </motion.h1>
        </div>
      </div>

      {/* Content */}
      <div className="container-max section-padding py-20">
        <div className="max-w-3xl mx-auto">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.6 }}
          >
            <span className="text-brass text-sm uppercase tracking-[0.3em]">EdgeCraft</span>
            <h2 className="font-display text-3xl md:text-4xl text-cream mt-4 mb-6">
              Preserve What You Carry
            </h2>
            <p className="text-text-secondary leading-relaxed mb-6">
              EdgeCraft was founded on a simple principle: the tools you carry every day deserve the same
              level of care and attention as the collection you curate. We are not a knife store. We are
              a premium maintenance and organization brand built for collectors, EDC enthusiasts, and
              anyone who appreciates quality tools.
            </p>
            <p className="text-text-secondary leading-relaxed mb-6">
              Our journey began when we noticed a gap in the market. While there were countless places
              to buy tools, there were very few dedicated to helping enthusiasts maintain, organize, and
              showcase their collections. We set out to fill that gap with products that combine premium
              materials, thoughtful design, and lasting quality.
            </p>
            <p className="text-text-secondary leading-relaxed mb-12">
              From handcrafted leather storage rolls to precision maintenance kits, every EdgeCraft product
              is designed with the collector in mind. We source only the finest materials — full-grain leather,
              American walnut, brushed brass — and partner with skilled craftspeople to bring our designs to life.
            </p>
          </motion.div>

          {/* Values */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12">
            {[
              { title: "Quality First", desc: "Premium materials and craftsmanship in every product." },
              { title: "Collector Focused", desc: "Designed by enthusiasts, for enthusiasts." },
              { title: "Lasting Value", desc: "Products that age beautifully and last for years." },
            ].map((value, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.5, delay: i * 0.1 }}
                className="bg-charcoal p-6 rounded-lg"
              >
                <h3 className="font-display text-xl text-brass mb-2">{value.title}</h3>
                <p className="text-text-secondary text-sm">{value.desc}</p>
              </motion.div>
            ))}
          </div>

          <section className="border-t border-[#3A3A3A] pt-8 text-text-secondary leading-relaxed">
            <h2 className="font-display text-2xl text-cream mb-4">Company Information</h2>
            <p className="mb-4">EdgeCraft is operated by JAM CREST LLC, registered on August 14, 2026.</p>
            <address className="not-italic">
              JAM CREST LLC<br />
              6400 S Fiddlers Green Cir Ste 1900<br />
              Greenwood Village, CO 80111, USA<br />
              Arapahoe County<br />
              Email: <a href="mailto:support@jamcrestllc.com" className="text-brass">support@jamcrestllc.com</a><br />
              Phone: <a href="tel:+12035295265" className="text-brass">(203) 529-5265</a>
            </address>
          </section>

          {/* CTA */}
          <div className="text-center py-12">
            <h2 className="font-display text-2xl text-cream mb-4">Ready to Care for Your Collection?</h2>
            <Link href="/shop" className="btn-primary metal-shine">Explore Products</Link>
          </div>
        </div>
      </div>
    </div>
  );
}
