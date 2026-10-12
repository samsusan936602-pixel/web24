"use client";

import { motion } from "framer-motion";
import Link from "next/link";

export default function TermsPage() {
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
            <h1 className="font-display text-4xl md:text-5xl text-cream mt-3">Terms of Service</h1>
            <p className="text-text-secondary mt-2">Last updated: January 2025</p>
          </motion.div>
        </div>
      </div>

      <div className="container-max section-padding mt-8 max-w-3xl">
        <div className="space-y-6 text-text-secondary leading-relaxed">
          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Agreement to Terms</h2>
            <p>
              By accessing and using jamcrestllc.com ("the Site"), you agree to be bound by these Terms of Service
              ("Terms"). If you do not agree to these Terms, please do not use the Site.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">About EdgeCraft</h2>
            <p>
              EdgeCraft is operated by JAM CREST LLC and is a premium maintenance, storage, and organization brand for knife collectors and EDC
              enthusiasts. We sell hobby accessories, tool maintenance supplies, and collector organization
              products. We do not sell weapons, tactical gear, or self-defense items.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Account Registration</h2>
            <p>
              To access certain features, you must create an account. You agree to:
            </p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li>Provide accurate, current, and complete information</li>
              <li>Maintain the security and confidentiality of your password</li>
              <li>Notify us immediately of any unauthorized use of your account</li>
              <li>Accept responsibility for all activities under your account</li>
            </ul>
            <p className="mt-3">
              We reserve the right to suspend or terminate accounts that violate these Terms.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Use of the Site</h2>
            <p>You agree to:</p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li>Use the Site only for lawful purposes</li>
              <li>Provide accurate and complete information</li>
              <li>Maintain the security of your account credentials</li>
              <li>Not attempt to disrupt or compromise site security</li>
              <li>Not use automated systems (bots, scrapers) to extract data without permission</li>
              <li>Not resell products in violation of our policies</li>
              <li>Not impersonate another person or entity</li>
              <li>Not upload or transmit viruses, malware, or harmful code</li>
              <li>Not use the Site for fraudulent or deceptive purposes</li>
              <li>Not interfere with other users' access to the Site</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Product Information</h2>
            <p>
              We strive to display accurate product information, including descriptions, images, and pricing.
              However, we do not warrant that product information is always accurate, complete, or current.
              Colors and finishes may vary from on-screen representations. Product images are for illustration
              purposes and may not reflect exact size or scale.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Pricing and Payment</h2>
            <p>
              All prices are listed in US Dollars (USD). We reserve the right to change prices without notice.
              Payment is processed securely through third-party payment processors. We accept Visa, Mastercard,
              American Express, PayPal, and Apple Pay.
            </p>
            <p className="mt-3">
              Prices displayed at checkout are final and include all applicable taxes. If a pricing error occurs,
              we reserve the right to cancel your order and issue a full refund.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Order Acceptance and Cancellation</h2>
            <p>
              All orders are subject to acceptance and availability. We reserve the right to refuse or cancel
              any order at any time, including after confirmation, with a full refund. Orders can be cancelled
              by the customer before shipping (within 1 business day of placing the order).
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Shipping</h2>
            <p>
              Orders are processed within 1-2 business days. Shipping times vary by location. For detailed
              shipping information, please review our <Link href="/policies/shipping" className="text-brass hover:text-cream transition-colors">Shipping Policy</Link>.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Returns & Warranty</h2>
            <p>
              Returns and exchanges are accepted within 7 days of delivery. For full details, please review our
              <Link href="/policies/returns" className="text-brass hover:text-cream transition-colors"> Return Policy</Link>.
              For product warranty information, see our
              <Link href="/policies/warranty" className="text-brass hover:text-cream transition-colors"> Warranty Policy</Link>.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Intellectual Property</h2>
            <p>
              All content on the Site, including text, graphics, logos, images, and software, is the property of
              EdgeCraft or its licensors and is protected by United States and international copyright laws.
              Unauthorized use, reproduction, or distribution is prohibited.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">User Reviews and Content</h2>
            <p>
              If you submit product reviews or other content, you grant EdgeCraft a non-exclusive, royalty-free
              license to use, reproduce, and display that content. You warrant that your content is original,
              does not violate third-party rights, and is not defamatory or unlawful. We reserve the right to
              remove any content at our discretion.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Limitation of Liability</h2>
            <p>
              EdgeCraft shall not be liable for any indirect, incidental, special, or consequential damages
              arising from your use of the Site or products. Our total liability shall not exceed the amount
              you paid for the product(s) in question.
            </p>
            <p className="mt-3">
              We are not liable for: (a) data loss or business interruption; (b) third-party service failures;
              (c) unauthorized access to your account; (d) damage from your misuse of products.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Disclaimer of Warranties</h2>
            <p>
              The Site and products are provided "as is" and "as available" without warranties of any kind,
              either express or implied. We do not guarantee that the Site will be error-free, uninterrupted,
              or virus-free. Product warranties are limited to those stated in our
              <Link href="/policies/warranty" className="text-brass hover:text-cream transition-colors"> Warranty Policy</Link>.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Dispute Resolution & Arbitration</h2>
            <p>
              Any dispute arising from these Terms or your use of the Site shall first be attempted to be
              resolved through informal negotiation. If unresolved within 30 days, the dispute shall be
              submitted to <strong className="text-cream">binding arbitration</strong> in Denver, Colorado,
              under the rules of the American Arbitration Association. You waive your right to participate
              in a class action lawsuit or class-wide arbitration.
            </p>
            <p className="mt-3">
              Small claims court actions may be brought in Denver County, Colorado, provided the matter
              qualifies. You agree that the statute of limitations for any claim shall be governed by
              Colorado law.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Force Majeure</h2>
            <p>
              EdgeCraft shall not be liable for delays or failures in performance due to circumstances beyond
              our reasonable control, including natural disasters, pandemics, war, terrorism, labor disputes,
              supply chain disruptions, government actions, or internet/telecommunications failures.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Indemnification</h2>
            <p>
              You agree to indemnify and hold harmless EdgeCraft and its officers, directors, employees, and
              agents from any claims, damages, liabilities, costs, or expenses (including reasonable attorneys'
              fees) arising from your use of the Site, your violation of these Terms, or your infringement of
              any third-party rights.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Governing Law</h2>
            <p>
              These Terms are governed by the laws of the State of Colorado, United States of America. Any
              disputes shall be resolved in the state or federal courts located in Denver, Colorado, subject
              to the arbitration provision above.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Severability</h2>
            <p>
              If any provision of these Terms is found to be unenforceable or invalid, the remaining provisions
              shall continue in full force and effect.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Changes to Terms</h2>
            <p>
              We reserve the right to update these Terms at any time. Changes are effective immediately upon
              posting to the Site. Continued use of the Site constitutes acceptance of the updated Terms.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Contact</h2>
            <p>
              JAM CREST LLC (EdgeCraft)<br />
              6400 S Fiddlers Green Cir Ste 1900<br />
              Greenwood Village, CO 80111, USA<br />
              Email: <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a><br />
              Phone: (203) 529-5265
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
