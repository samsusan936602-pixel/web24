"use client";

import Link from "next/link";
import PaymentMarks from "@/components/payment/PaymentMarks";
const footerLinks = {
  shop: [
    { href: "/shop/maintenance-kits", label: "Maintenance Kits" },
    { href: "/shop/sharpening-tools", label: "Sharpening Tools" },
    { href: "/shop/storage-organization", label: "Storage & Organization" },
    { href: "/shop/display-collection", label: "Display Collection" },
    { href: "/shop/cleaning-tools", label: "Cleaning Tools" },
    { href: "/shop/edc-lifestyle", label: "EDC Lifestyle" },
  ],
  company: [
    { href: "/about", label: "About Us" },
    { href: "/learn", label: "Learn" },
    { href: "/bundles", label: "Gift Sets" },
    { href: "/faq", label: "FAQ" },
  ],
  support: [
    { href: "/policies/returns", label: "Return Policy" },
    { href: "/policies/shipping", label: "Shipping Policy" },
    { href: "/policies/warranty", label: "Warranty Policy" },
    { href: "/policies/privacy", label: "Privacy Policy" },
    { href: "/policies/terms", label: "Terms of Service" },
  ],
};

const legalLinks = [
  { href: "/policies/privacy", label: "Do Not Sell My Personal Information" },
  { href: "/policies/privacy", label: "Cookie Settings" },
  { href: "/policies/terms", label: "Terms of Service" },
  { href: "/policies/privacy", label: "Privacy Policy" },
];

export default function Footer() {
  return (
    <footer className="bg-charcoal border-t border-[#3A3A3A] mt-20">
      <div className="container-max section-padding py-16">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-8">
          {/* Brand */}
          <div className="lg:col-span-2">
            <h3 className="font-brand text-2xl font-bold text-cream mb-3">EdgeCraft</h3>
            <p className="text-text-secondary text-sm leading-relaxed mb-4">
              Premium maintenance, storage & organization gear for knife and EDC enthusiasts. Preserve what you carry.
            </p>
            <address className="not-italic text-text-secondary text-sm leading-relaxed">
              <strong className="text-cream">JAM CREST LLC</strong><br />
              6400 S Fiddlers Green Cir Ste 1900<br />
              Greenwood Village, CO 80111, USA<br />
              <a href="mailto:support@jamcrestllc.com" className="hover:text-brass break-words">support@jamcrestllc.com</a><br />
              <a href="tel:+12035295265" className="hover:text-brass">(203) 529-5265</a>
            </address>
          </div>

          {/* Shop */}
          <div>
            <h4 className="text-cream font-semibold mb-4 text-sm uppercase tracking-wider">Shop</h4>
            <ul className="space-y-2">
              {footerLinks.shop.map((link) => (
                <li key={link.href}>
                  <Link href={link.href} className="text-text-secondary text-sm hover:text-brass transition-colors">
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Company */}
          <div>
            <h4 className="text-cream font-semibold mb-4 text-sm uppercase tracking-wider">Company</h4>
            <ul className="space-y-2">
              {footerLinks.company.map((link) => (
                <li key={link.href}>
                  <Link href={link.href} className="text-text-secondary text-sm hover:text-brass transition-colors">
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Support */}
          <div>
            <h4 className="text-cream font-semibold mb-4 text-sm uppercase tracking-wider">Support</h4>
            <ul className="space-y-2">
              {footerLinks.support.map((link) => (
                <li key={link.href}>
                  <Link href={link.href} className="text-text-secondary text-sm hover:text-brass transition-colors">
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* Payment Icons */}
        <div className="mt-12 pt-8 border-t border-[#3A3A3A] flex flex-col md:flex-row items-center justify-between gap-4">
          <div className="flex flex-col gap-2">
            <p className="text-text-muted text-xs">
              © {new Date().getFullYear()} JAM CREST LLC. All rights reserved. EdgeCraft is operated by JAM CREST LLC.
            </p>
            <div className="flex flex-wrap gap-x-4 gap-y-1">
              {legalLinks.map((link) => (
                <Link key={link.label} href={link.href} className="text-text-muted text-xs hover:text-brass transition-colors">
                  {link.label}
                </Link>
              ))}
            </div>
          </div>
          <PaymentMarks showLabel />
        </div>
      </div>
    </footer>
  );
}
