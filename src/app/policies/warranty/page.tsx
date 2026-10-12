"use client";

import { motion } from "framer-motion";
import Link from "next/link";

export default function WarrantyPage() {
  return (
    <div className="pt-24 pb-20">
      <div className="section-padding py-12 bg-charcoal">
        <div className="container-max">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <span className="text-brass text-sm uppercase tracking-[0.3em]">Policy</span>
            <h1 className="font-display text-4xl md:text-5xl text-cream mt-3">Warranty Policy</h1>
            <p className="text-text-secondary mt-2">Last updated: January 2025</p>
          </motion.div>
        </div>
      </div>

      <div className="container-max section-padding mt-8 max-w-3xl">
        <div className="space-y-6 text-text-secondary leading-relaxed">
          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Limited Warranty Overview</h2>
            <p>
              EdgeCraft stands behind the quality of our products. We offer a <strong className="text-cream">1-year
              limited warranty</strong> against manufacturing defects on all EdgeCraft-branded products, starting
              from the date of delivery. This warranty covers materials and workmanship under normal use.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">What This Warranty Covers</h2>
            <ul className="space-y-2 list-disc list-inside">
              <li>Manufacturing defects in materials (e.g., leather tearing at seams, hardware breakage)</li>
              <li>Structural failures under normal use conditions</li>
              <li>Defective stitching, rivets, or fasteners</li>
              <li>Finish defects (e.g., plating peeling, anodizing chipping) not caused by wear</li>
              <li>Rust or corrosion on metal components within 90 days of delivery (excluding normal patina)</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">What This Warranty Does Not Cover</h2>
            <ul className="space-y-2 list-disc list-inside">
              <li>Damage from misuse, abuse, or improper maintenance</li>
              <li>Normal wear and tear (e.g., leather scuffing, patina development)</li>
              <li>Damage from unauthorized modifications or repairs</li>
              <li>Cosmetic scratches, dents, or dings from daily use</li>
              <li>Damage from exposure to extreme conditions (heat, chemicals, salt water)</li>
              <li>Products purchased from unauthorized resellers or third-party marketplaces</li>
              <li>Consequential or incidental damages</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">How to File a Warranty Claim</h2>
            <ol className="space-y-2 list-decimal list-inside">
              <li>Email <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a> with subject line "Warranty Claim — [Order #]"</li>
              <li>Include your order number, product name, and description of the defect</li>
              <li>Attach clear photos showing the defect and the product overall</li>
              <li>Receive a response within 2-3 business days with claim status and instructions</li>
              <li>If approved, ship the product to us (return shipping covered by EdgeCraft for approved claims)</li>
            </ol>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Warranty Remedies</h2>
            <p>
              For approved warranty claims, EdgeCraft will, at our discretion:
            </p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li><strong className="text-cream">Repair</strong> the defective product at no cost</li>
              <li><strong className="text-cream">Replace</strong> the product with the same or equivalent model</li>
              <li><strong className="text-cream">Refund</strong> the original purchase price if repair or replacement is not possible</li>
            </ul>
            <p className="mt-3">
              Replacement products carry the remaining warranty from the original purchase date or 90 days from
              the replacement date, whichever is longer.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Extended Warranty for Premium Items</h2>
            <p>
              Products in our premium collection (indicated at purchase) include a <strong className="text-cream">2-year
              extended warranty</strong> covering the same terms above. Premium collection items are eligible for
              one free leather conditioning treatment within the first year (customer pays shipping only).
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Care & Maintenance Requirement</h2>
            <p>
              This warranty assumes proper care and maintenance of your products. Following our
              <Link href="/learn/knife-maintenance-guide" className="text-brass hover:text-cream transition-colors"> maintenance guide</Link>
              and product-specific care instructions ensures warranty validity. Evidence of neglect or improper
              maintenance may void warranty coverage.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Third-Party Products</h2>
            <p>
              Products from third-party brands sold on our Site are covered by their respective manufacturer
              warranties. EdgeCraft will assist in facilitating warranty claims for third-party products but is
              not the warranty provider.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Contact</h2>
            <p>
              Email: <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a><br />
              Phone: (203) 529-5265<br />
              Hours: Mon-Fri, 9 AM - 5 PM MT<br />
              JAM CREST LLC, 6400 S Fiddlers Green Cir Ste 1900, Greenwood Village, CO 80111, USA
            </p>
          </section>
        </div>

        <div className="mt-12 pt-8 border-t border-[#3A3A3A]">
          <Link href="/shop" className="btn-secondary">Continue Shopping</Link>
        </div>
      </div>
    </div>
  );
}
