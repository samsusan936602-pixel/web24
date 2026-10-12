"use client";

import { motion } from "framer-motion";
import Link from "next/link";

export default function ReturnsPage() {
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
            <h1 className="font-display text-4xl md:text-5xl text-cream mt-3">Return & Exchange Policy</h1>
            <p className="text-text-secondary mt-2">Last updated: January 2025</p>
          </motion.div>
        </div>
      </div>

      <div className="container-max section-padding mt-8 max-w-3xl">
        <div className="prose prose-invert max-w-none space-y-6 text-text-secondary leading-relaxed">
          <section>
            <h2 className="font-display text-2xl text-cream mb-3">7-Day Return Window</h2>
            <p>
              EdgeCraft accepts returns and exchanges within <strong className="text-cream">7 days</strong> of delivery.
              Items must be unused, in their original packaging, and in the same condition as received.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Eligible Items</h2>
            <ul className="space-y-2 list-disc list-inside">
              <li>Unused items in original packaging</li>
              <li>Items with manufacturing defects</li>
              <li>Items damaged during shipping</li>
              <li>Incorrect items received</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Non-Returnable Items</h2>
            <ul className="space-y-2 list-disc list-inside">
              <li>Used or worn items</li>
              <li>Items missing original packaging</li>
              <li>Custom or personalized orders</li>
              <li>Gift cards</li>
              <li>Final sale items (clearly marked at purchase)</li>
              <li>Bundles purchased at a discount (individual items within a bundle cannot be returned separately)</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Restocking Fee</h2>
            <p>
              A <strong className="text-cream">10% restocking fee</strong> may apply to returns of 5 or more items
              in a single order, or to items returned without their original retail packaging. The restocking fee
              is deducted from your refund amount. Returns due to manufacturing defects, shipping damage, or our
              error are exempt from restocking fees.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Return Shipping Costs</h2>
            <ul className="space-y-2 list-disc list-inside">
              <li><strong className="text-cream">Our error (wrong/defective item):</strong> EdgeCraft covers return shipping</li>
              <li><strong className="text-cream">Buyer's remorse / changed mind:</strong> Customer is responsible for return shipping</li>
              <li><strong className="text-cream">International returns:</strong> Customer is responsible for return shipping and any customs fees</li>
            </ul>
            <p className="mt-3">
              We recommend using a trackable shipping method for returns. EdgeCraft is not responsible for
              packages lost in transit during return shipping.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">How to Initiate a Return</h2>
            <ol className="space-y-2 list-decimal list-inside">
              <li>Email <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a> with your order number</li>
              <li>Receive a Return Authorization Number (RAN) within 1-2 business days</li>
              <li>Package items securely with the RAN clearly marked on the outside</li>
              <li>Ship to the return address provided with your Return Authorization Number.</li>
            </ol>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Refund Processing</h2>
            <p>
              Refunds are processed within <strong className="text-cream">3-5 business days</strong> of receiving the
              returned item. Refunds are issued to the original payment method. Shipping charges are non-refundable
              unless the return is due to our error.
            </p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li>Credit/debit card refunds: 3-5 business days (may take up to 10 days depending on your bank)</li>
              <li>PayPal refunds: 1-3 business days</li>
              <li>Apple Pay refunds: 3-5 business days (via the card linked to Apple Pay)</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Exchanges</h2>
            <p>
              To exchange an item, follow the return process and place a new order for the desired item.
              This ensures faster processing and availability. Exchange items are subject to the same 7-day
              return window from the original delivery date.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Damaged or Defective Items</h2>
            <p>
              If you receive a damaged or defective item, contact us within <strong className="text-cream">48 hours</strong>
              of delivery with photos of the item and packaging. We will arrange a replacement or full refund at
              no cost to you, including return shipping.
            </p>
            <p className="mt-3">
              For manufacturing defects discovered after 48 hours but within 30 days, please refer to our
              <Link href="/policies/warranty" className="text-brass hover:text-cream transition-colors"> Warranty Policy</Link>.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Order Cancellations</h2>
            <p>
              Orders can be cancelled free of charge if requested before shipping (within 1 business day of
              placing the order). Once an order has shipped, it cannot be cancelled and must go through the
              standard return process.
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
