"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import Link from "next/link";
import { FiChevronDown } from "react-icons/fi";

const faqCategories = [
  {
    title: "Orders & Shipping",
    items: [
      {
        q: "How long does it take to process my order?",
        a: "Orders are processed within 1-2 business days (Monday-Friday, excluding holidays). You will receive a confirmation email with tracking information once your order ships.",
      },
      {
        q: "Do you offer free shipping?",
        a: "Yes, we offer free Standard Shipping on all U.S. orders over $75. Orders under $75 are charged a flat $8.99. Free shipping is automatically applied at checkout.",
      },
      {
        q: "Do you ship internationally?",
        a: "Yes, we ship to Canada, the United Kingdom, Australia, and EU countries. International shipping costs are calculated at checkout based on destination and weight. Customers are responsible for any customs duties or taxes.",
      },
      {
        q: "Can I track my order?",
        a: "Absolutely. Once your order ships, you will receive an email with a tracking number. You can track your package through the carrier's website. Please allow 24-48 hours for tracking to update.",
      },
      {
        q: "Can I cancel or modify my order?",
        a: "Orders can be cancelled free of charge before they ship (within 1 business day of placing the order). To cancel, email support@jamcrestllc.com immediately. Once an order has shipped, it must go through the standard return process.",
      },
    ],
  },
  {
    title: "Returns & Exchanges",
    items: [
      {
        q: "What is your return policy?",
        a: "We accept returns and exchanges within 7 days of delivery. Items must be unused, in their original packaging, and in the same condition as received. See our full Return Policy for details.",
      },
      {
        q: "Who pays for return shipping?",
        a: "If the return is due to our error (wrong item, defect, damage), we cover return shipping. For buyer's remorse or changed mind, the customer is responsible for return shipping.",
      },
      {
        q: "How long does a refund take?",
        a: "Refunds are processed within 3-5 business days of receiving the returned item. Credit card refunds may take up to 10 days depending on your bank. PayPal refunds typically process within 1-3 business days.",
      },
      {
        q: "Can I exchange an item?",
        a: "Yes. To exchange, follow the return process and place a new order for the desired item. This ensures faster processing and availability. Exchanges are subject to the same 7-day window from original delivery.",
      },
    ],
  },
  {
    title: "Product Care & Maintenance",
    items: [
      {
        q: "How do I maintain my leather storage roll?",
        a: "Wipe with a dry microfiber cloth regularly. Apply leather conditioner every 3-6 months to prevent drying and cracking. Avoid prolonged exposure to moisture and direct sunlight. Store in a dry, temperature-controlled environment.",
      },
      {
        q: "How often should I oil my maintenance tools?",
        a: "For items used weekly, apply a thin layer of oil every 2-4 weeks. For collection or display items, oil every 2-3 months. Use a quality oil applicator and apply sparingly — a little goes a long way. See our maintenance guide for detailed instructions.",
      },
      {
        q: "What humidity level is best for storing my collection?",
        a: "Maintain humidity between 30-50% to prevent corrosion on metal surfaces and damage to leather or wood. Use silica gel packets in closed storage containers and consider a dehumidifier for larger storage areas.",
      },
      {
        q: "How do I clean my display case?",
        a: "Use a soft microfiber cloth for acrylic cases — avoid paper towels which can scratch. For wooden displays, use a dry cloth and occasional furniture wax. Never use harsh chemicals or abrasive cleaners on any display surface.",
      },
    ],
  },
  {
    title: "Warranty & Product Quality",
    items: [
      {
        q: "What is your warranty policy?",
        a: "All EdgeCraft-branded products come with a 1-year limited warranty against manufacturing defects. Premium collection items include a 2-year extended warranty. See our full Warranty Policy for coverage details and claim instructions.",
      },
      {
        q: "My product arrived damaged. What should I do?",
        a: "Contact us within 48 hours of delivery at support@jamcrestllc.com with your order number and photos of the damage. We will arrange a replacement or full refund at no cost to you, including return shipping.",
      },
      {
        q: "Are your products covered if they wear out from normal use?",
        a: "Our warranty covers manufacturing defects, not normal wear and tear. Leather scuffing, patina development, and cosmetic scratches from daily use are not covered. However, proper maintenance significantly extends product lifespan.",
      },
    ],
  },
  {
    title: "Account & Payment",
    items: [
      {
        q: "What payment methods do you accept?",
        a: "We accept Visa, Mastercard, American Express, PayPal, and Apple Pay. All payments are processed securely through PCI-DSS compliant third-party payment processors. We never store your credit card information.",
      },
      {
        q: "Do I need an account to place an order?",
        a: "No, you can check out as a guest. However, creating an account lets you track orders, save your address for faster checkout, view order history, and receive exclusive offers.",
      },
      {
        q: "Is my personal information secure?",
        a: "Yes. We use SSL encryption, secure payment processing, and bcrypt password hashing. We do not sell your personal information. See our Privacy Policy for full details on how we protect your data.",
      },
      {
        q: "Do you offer discounts or promotions?",
        a: "Yes! Sign up for our newsletter to receive 10% off your first order and be notified of exclusive promotions. We also offer seasonal sales and bundle discounts on our Gift Sets page.",
      },
    ],
  },
];

function FAQItem({ q, a }: { q: string; a: string }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="border-b border-[#3A3A3A]">
      <button
        onClick={() => setOpen(!open)}
        className="w-full flex items-center justify-between py-5 text-left group"
      >
        <span className="text-cream text-sm md:text-base pr-4 group-hover:text-brass transition-colors">{q}</span>
        <FiChevronDown
          size={20}
          className={`text-steel flex-shrink-0 transition-transform duration-300 ${open ? "rotate-180" : ""}`}
        />
      </button>
      {open && (
        <motion.div
          initial={{ height: 0, opacity: 0 }}
          animate={{ height: "auto", opacity: 1 }}
          transition={{ duration: 0.3 }}
          className="overflow-hidden"
        >
          <p className="text-text-secondary text-sm leading-relaxed pb-5">{a}</p>
        </motion.div>
      )}
    </div>
  );
}

export default function FAQPage() {
  return (
    <div className="pt-24 pb-20">
      <div className="section-padding py-12 bg-charcoal">
        <div className="container-max">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <span className="text-brass text-sm uppercase tracking-[0.3em]">Support</span>
            <h1 className="font-display text-4xl md:text-5xl text-cream mt-3">Frequently Asked Questions</h1>
            <p className="text-text-secondary mt-2 max-w-2xl">
              Quick answers to common questions about orders, shipping, returns, and product care.
            </p>
          </motion.div>
        </div>
      </div>

      <div className="container-max section-padding mt-8 max-w-3xl">
        {faqCategories.map((category, ci) => (
          <motion.div
            key={category.title}
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: ci * 0.1 }}
            className="mb-12"
          >
            <h2 className="font-display text-2xl text-cream mb-2">{category.title}</h2>
            <div className="border-t border-[#3A3A3A]">
              {category.items.map((item, i) => (
                <FAQItem key={i} q={item.q} a={item.a} />
              ))}
            </div>
          </motion.div>
        ))}

        <div className="bg-charcoal rounded-lg p-8 text-center mt-8">
          <h3 className="font-display text-xl text-cream mb-2">Still have questions?</h3>
          <p className="text-text-secondary text-sm mb-4">
            Our support team is here to help.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <a href="mailto:support@jamcrestllc.com" className="btn-primary">Email Support</a>
            <Link href="/shop" className="btn-secondary">Continue Shopping</Link>
          </div>
        </div>
      </div>
    </div>
  );
}
