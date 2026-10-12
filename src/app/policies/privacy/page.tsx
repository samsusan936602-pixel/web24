"use client";

import { motion } from "framer-motion";
import Link from "next/link";

export default function PrivacyPage() {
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
            <h1 className="font-display text-4xl md:text-5xl text-cream mt-3">Privacy Policy</h1>
            <p className="text-text-secondary mt-2">Last updated: January 2025</p>
          </motion.div>
        </div>
      </div>

      <div className="container-max section-padding mt-8 max-w-3xl">
        <div className="space-y-6 text-text-secondary leading-relaxed">
          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Introduction</h2>
            <p>
              JAM CREST LLC, operating the EdgeCraft website ("we," "our," or "us"), is a Colorado-based company committed to protecting your privacy.
              This Privacy Policy explains how we collect, use, disclose, and safeguard your information in
              accordance with the Colorado Privacy Act (CPA) and the California Consumer Privacy Act (CCPA).
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Information We Collect</h2>
            <h3 className="text-cream font-semibold mb-2">Personal Information</h3>
            <ul className="space-y-2 list-disc list-inside mb-4">
              <li>Name, email address, phone number</li>
              <li>Shipping and billing address</li>
              <li>Payment information (processed securely via third-party payment processors)</li>
              <li>Order history and preferences</li>
              <li>Account credentials (encrypted)</li>
            </ul>
            <h3 className="text-cream font-semibold mb-2">Automatically Collected Information</h3>
            <ul className="space-y-2 list-disc list-inside">
              <li>IP address and browser type</li>
              <li>Device information and operating system</li>
              <li>Pages visited and time spent on our site</li>
              <li>Referring website and search terms</li>
              <li>Cookie and tracking technology data</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">How We Use Your Information</h2>
            <ul className="space-y-2 list-disc list-inside">
              <li>Process and fulfill orders</li>
              <li>Communicate about your orders and account</li>
              <li>Provide customer support</li>
              <li>Send marketing emails (with opt-in consent)</li>
              <li>Improve our products and services</li>
              <li>Detect and prevent fraud</li>
              <li>Comply with legal obligations</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Cookie Policy</h2>
            <p>
              We use cookies and similar tracking technologies to enhance your browsing experience. Cookies are
              small data files stored on your device. You can control cookies through your browser settings.
              Types of cookies we use:
            </p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li><strong className="text-cream">Essential cookies:</strong> Required for site functionality</li>
              <li><strong className="text-cream">Analytics cookies:</strong> Help us understand site usage</li>
              <li><strong className="text-cream">Marketing cookies:</strong> Used to deliver relevant ads</li>
              <li><strong className="text-cream">Preference cookies:</strong> Remember your settings</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Your Rights Under CPA and CCPA</h2>
            <p>As a Colorado or California resident, you have the right to:</p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li><strong className="text-cream">Access:</strong> Request a copy of your personal information</li>
              <li><strong className="text-cream">Delete:</strong> Request deletion of your personal information</li>
              <li><strong className="text-cream">Opt-out:</strong> Opt-out of the sale or sharing of your information</li>
              <li><strong className="text-cream">Correct:</strong> Request correction of inaccurate information</li>
              <li><strong className="text-cream">Limit:</strong> Limit the use of sensitive personal information</li>
              <li><strong className="text-cream">Non-discrimination:</strong> Equal service regardless of rights exercised</li>
            </ul>
            <p className="mt-3">
              To exercise these rights, contact us at <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a>.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Data Retention</h2>
            <p>
              We retain personal information only as long as necessary to fulfill the purposes outlined in this
              policy, comply with legal obligations, resolve disputes, and enforce our agreements:
            </p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li><strong className="text-cream">Account data:</strong> Retained while your account is active; deleted within 30 days of account closure request</li>
              <li><strong className="text-cream">Order data:</strong> Retained for 7 years for tax and legal compliance</li>
              <li><strong className="text-cream">Marketing data:</strong> Retained until you unsubscribe or request deletion</li>
              <li><strong className="text-cream">Support communications:</strong> Retained for 2 years after last interaction</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Information Sharing</h2>
            <p>
              We do not sell your personal information. We may share information with:
            </p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li>Service providers (payment processors, shipping carriers, email providers) — bound by confidentiality obligations</li>
              <li>Legal authorities when required by law or to protect our rights</li>
              <li>Business partners with your explicit consent</li>
            </ul>
            <p className="mt-3">
              We do <strong className="text-cream">not</strong> share your information for cross-context behavioral
              advertising without your opt-in consent.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Data Security</h2>
            <p>
              We implement industry-standard security measures including SSL encryption, secure payment
              processing, and regular security audits. However, no method of transmission over the internet
              is 100% secure.
            </p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li>All payment data is processed by PCI-DSS compliant third-party processors</li>
              <li>Account passwords are hashed using bcrypt</li>
              <li>Access to personal data is restricted to authorized personnel only</li>
            </ul>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Your Privacy Rights — How to Exercise Them</h2>
            <p>To exercise any of your rights under CPA or CCPA:</p>
            <ul className="space-y-2 list-disc list-inside mt-3">
              <li>Email <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a> with your request</li>
              <li>Include your name, email, and order number (if applicable)</li>
              <li>We will verify your identity before processing requests</li>
              <li>We respond to all verifiable requests within <strong className="text-cream">45 days</strong> (as required by CPA/CCPA)</li>
            </ul>
            <p className="mt-3">
              You may also submit an opt-out request for the sale or sharing of your personal information by
              clicking the "Do Not Sell or Share My Personal Information" link in our website footer or by
              emailing us. We honor <strong className="text-cream">Global Privacy Control (GPC)</strong> signals.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Third-Party Links</h2>
            <p>
              Our Site may contain links to third-party websites (e.g., social media, payment processors).
              We are not responsible for the privacy practices of these third parties. We encourage you to
              review their privacy policies before providing any personal information.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">International Users (GDPR)</h2>
            <p>
              If you are accessing our Site from the European Economic Area (EEA), the United Kingdom, or
              Switzerland, you have additional rights under the General Data Protection Regulation (GDPR),
              including the right to data portability and the right to object to processing. Our legal basis
              for processing your data includes consent, contract performance, and legitimate interests.
              To exercise GDPR rights, contact us at <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a>.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Children's Privacy</h2>
            <p>
              Our services are not directed to individuals under 18. We do not knowingly collect personal
              information from children under 18. If you believe we have collected information from a child
              under 18, please contact us immediately for deletion.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Policy Updates</h2>
            <p>
              We may update this Privacy Policy from time to time. Material changes will be communicated via
              email or a prominent notice on our Site. Your continued use of the Site after changes constitutes
              acceptance of the updated policy.
            </p>
          </section>

          <section>
            <h2 className="font-display text-2xl text-cream mb-3">Contact</h2>
            <p>
              JAM CREST LLC (EdgeCraft)<br />
              6400 S Fiddlers Green Cir Ste 1900<br />
              Greenwood Village, CO 80111, USA<br />
              Email: <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a><br />
              Phone: (203) 529-5265<br />
              Data Protection Officer: <a href="mailto:support@jamcrestllc.com" className="text-brass hover:text-cream transition-colors">support@jamcrestllc.com</a>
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
