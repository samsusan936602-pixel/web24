"use client";

import { motion } from "framer-motion";
import Link from "next/link";

export default function ShippingPage() {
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
            <h1 className="font-display text-4xl md:text-5xl text-cream mt-3">Shipping Policy</h1>
            <p className="text-text-secondary mt-2">Last updated: January 2025</p>
          </motion.div>
        </div>
      </div>

      <div className="container-max section-padding mt-8 max-w-3xl">
        <div className="space-y-6 text-text-secondary leading-relaxed">
          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Processing Time</h2>
            <p>
              Orders are processed within 1-2 business days (Monday-Friday, excluding holidays).
              You will receive a confirmation email with tracking information once your order ships.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Domestic Shipping (United States)</h2>
            <div className="overflow-x-auto">
              <table className="w-full text-left border border-[#3A3A3A] rounded-lg overflow-hidden">
                <thead className="bg-matte-black">
                  <tr>
                    <th className="px-4 py-3 text-cream font-semibold text-sm">Shipping Method</th>
                    <th className="px-4 py-3 text-cream font-semibold text-sm">Estimated Delivery</th>
                    <th className="px-4 py-3 text-cream font-semibold text-sm">Cost</th>
                  </tr>
                </thead>
                <tbody>
                  <tr className="border-t border-[#3A3A3A]">
                    <td className="px-4 py-3 text-sm">Standard Shipping</td>
                    <td className="px-4 py-3 text-sm">5-7 business days</td>
                    <td className="px-4 py-3 text-sm">$8.99 (FREE over $75)</td>
                  </tr>
                  <tr className="border-t border-[#3A3A3A]">
                    <td className="px-4 py-3 text-sm">Expedited Shipping</td>
                    <td className="px-4 py-3 text-sm">3-4 business days</td>
                    <td className="px-4 py-3 text-sm">$14.99</td>
                  </tr>
                  <tr className="border-t border-[#3A3A3A]">
                    <td className="px-4 py-3 text-sm">Express Shipping</td>
                    <td className="px-4 py-3 text-sm">1-2 business days</td>
                    <td className="px-4 py-3 text-sm">$24.99</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">International Shipping</h2>
            <p>
              We currently ship to select international destinations. International shipping costs are
              calculated at checkout based on destination and package weight. Customers are responsible
              for any customs duties, taxes, or fees imposed by the destination country.
            </p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li>Canada: 7-14 business days — Calculated at checkout</li>
              <li>United Kingdom: 10-21 business days — Calculated at checkout</li>
              <li>Australia: 14-28 business days — Calculated at checkout</li>
              <li>EU Countries: 10-21 business days — Calculated at checkout</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Free Shipping</h2>
            <p>
              Enjoy <strong className="text-cream">free Standard Shipping</strong> on all domestic orders over
              $75. Free shipping is automatically applied at checkout — no promo code needed. Orders under $75
              are charged a flat $8.99 for Standard Shipping.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">APO/FPO/DPO Shipping</h2>
            <p>
              We proudly ship to APO, FPO, and DPO addresses for U.S. military personnel and their families.
              APO/FPO/DPO orders ship via Standard Shipping at domestic rates. Delivery times may vary
              (typically 7-21 business days) depending on the destination.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Order Tracking</h2>
            <p>
              Once your order ships, you will receive an email with a tracking number. You can track your
              package through the carrier's website. Please allow 24-48 hours for tracking information to update.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Backorders & Pre-Orders</h2>
            <p>
              If an item is on backorder, you will be notified by email with an estimated restock date. You may
              choose to wait, cancel for a full refund, or select an alternative product. Pre-order items are
              charged at the time of purchase and ship as soon as they become available.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Order Combination & Split Shipments</h2>
            <p>
              If you place multiple orders within 2 hours, we will attempt to combine them into one shipment.
              However, orders containing items from different warehouses or pre-order items may be split into
              separate shipments at no additional cost. You will receive tracking for each shipment.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Shipping Restrictions</h2>
            <p>
              We ship to physical addresses within the United States and select international destinations.
              We do not ship to P.O. Boxes for express shipping. Some remote areas may require additional
              shipping time and surcharges.
            </p>
            <p className="mt-3">
              We do not ship to regions subject to U.S. trade embargoes or sanctions. International customers
              are responsible for complying with local import regulations.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Holiday Shipping</h2>
            <p>
              During peak holiday seasons (November-December), processing times may extend to 2-3 business days.
              We recommend placing orders by December 15th for Christmas delivery within the U.S. Express
              shipping is strongly recommended for time-sensitive holiday orders.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Lost or Damaged Packages</h2>
            <p>
              If your package is lost or arrives damaged, contact us within <strong className="text-cream">48 hours</strong>
              of the expected delivery date with your order number and photos (for damaged items). We will file
              a claim with the carrier and arrange a replacement or refund. Do not discard the original packaging
              until the claim is resolved.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Address Accuracy</h2>
            <p>
              Please ensure your shipping address is correct at checkout. EdgeCraft is not responsible for
              packages delivered to incorrect addresses provided by the customer. If a package is returned to
              us due to an incorrect address, additional shipping charges will apply for re-shipment.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Package Refusal</h2>
            <p>
              If you refuse a package at delivery, it will be returned to us. Once received, we will process a
              refund for the product cost minus original shipping charges and a 10% restocking fee. If the
              package is damaged in transit due to refusal, additional deductions may apply.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Contact</h2>
            <p>
              Email: <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a><br />
              Phone: (203) 529-5265<br />
              Hours: Mon-Fri, 9 AM - 5 PM MT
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
