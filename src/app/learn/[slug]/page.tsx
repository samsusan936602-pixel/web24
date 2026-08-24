"use client";

import { useParams } from "next/navigation";
import { motion } from "framer-motion";
import Link from "next/link";
import { FiChevronRight } from "react-icons/fi";

const articleContent: Record<string, { title: string; body: string[] }> = {
  "knife-maintenance-guide": {
    title: "The Complete Knife Maintenance Guide",
    body: [
      "Proper maintenance is the key to preserving your collection. Whether you have a few everyday carry pieces or an extensive collection, establishing a regular maintenance routine will keep your tools in pristine condition for years to come.",
      "Start with regular cleaning. Use a soft microfiber cloth to wipe down surfaces after handling. For deeper cleaning, use specialized brushes to remove debris from crevices and pivot points. Avoid harsh chemicals that can damage finishes.",
      "Next, apply a thin layer of oil to metal surfaces to prevent corrosion. Use a quality oil applicator and apply sparingly — a little goes a long way. Focus on pivot points, blades, and any exposed metal surfaces.",
      "Proper storage is equally important. Store your collection in a dry environment with controlled humidity. Use leather rolls or drawer organizers to prevent items from contacting each other, which can cause scratches and damage.",
      "Finally, establish a maintenance schedule. For everyday carry items, a weekly quick-clean is ideal. For collection pieces, a monthly deep-clean and inspection will keep everything in top condition.",
    ],
  },
  "how-to-start-edc-collection": {
    title: "How To Start An EDC Collection",
    body: [
      "Starting an EDC collection is an exciting journey. The key is to begin with purpose and build thoughtfully over time.",
      "First, identify your needs. What do you carry every day? What tools do you rely on? Understanding your daily requirements will help you make informed decisions.",
      "Start with quality over quantity. A few well-made items will serve you better than many cheap ones. Look for products that combine functionality with durability.",
      "Organization is crucial from the start. Invest in a good organizer pouch or storage system early on. This will help you keep track of your collection and prevent loss or damage.",
      "Finally, connect with the community. Join forums, attend shows, and learn from other enthusiasts. The EDC community is welcoming and full of knowledge.",
    ],
  },
  "organize-your-tools": {
    title: "How To Organize Your Tools",
    body: [
      "An organized collection is a well-maintained collection. When your tools have designated spaces, you're more likely to keep them clean, protected, and accessible.",
      "Start by assessing your collection. Take inventory of what you have, what you use daily, and what's primarily for display. This will help you determine the right storage solutions for your needs.",
      "Drawer organization systems are excellent for everyday carry items. Foam inserts keep each piece separated and protected, while divider systems let you customize the layout as your collection grows.",
      "Leather rolls are ideal for transport and storage. They provide individual slots that prevent contact damage, and they roll up compactly for travel. Look for full-grain leather options with brass hardware for lasting quality.",
      "For display pieces, consider wall-mounted systems or display stands. These keep your collection visible and accessible while protecting it from dust and environmental factors.",
      "Remember to organize by frequency of use. Daily carry items should be easily accessible, while display pieces can be stored in more permanent locations. Label your storage containers for quick identification.",
    ],
  },
  "best-storage-solutions": {
    title: "Best Storage Solutions For Collectors",
    body: [
      "Choosing the right storage solution can make the difference between a preserved collection and a damaged one. Here's a detailed comparison of the most popular options.",
      "Leather storage rolls are the gold standard for portable storage. Full-grain leather provides natural moisture resistance, individual slots prevent contact damage, and brass hardware ensures longevity. Prices range from $79 to $199 depending on size and material quality.",
      "Drawer organization systems offer maximum customization. Foam inserts can be cut to fit specific items, while adjustable dividers adapt as your collection changes. Look for systems with felt-lined trays for added protection.",
      "Display cabinets and stands are ideal for showcase pieces. Wooden displays crafted from walnut or cherry provide a warm, premium presentation. Acrylic cases offer modern aesthetics with UV protection for valuable items.",
      "For travel, compact organizer pouches with elastic loops and multiple compartments keep your gear secure on the go. Look for options with MOLLE-compatible backing for versatile attachment.",
      "Consider climate control in your storage area. Humidity above 60% can cause corrosion on metal surfaces, while extreme dryness can damage leather and wood. A dehumidifier or silica gel packets in storage containers can help maintain optimal conditions.",
      "Invest in quality storage from the start. Premium solutions may cost more upfront, but they protect your collection's value and extend its lifespan significantly.",
    ],
  },
  "premium-edc-setup": {
    title: "Creating A Premium EDC Setup",
    body: [
      "A premium EDC setup is more than just a collection of tools — it's a curated system that balances functionality, aesthetics, and quality. Here's how to build one that lasts.",
      "Start with the essentials: a reliable everyday carry item, a maintenance kit, and an organizer. These three components form the foundation of any serious EDC setup. Choose products with premium materials like full-grain leather, brass hardware, and durable fabrics.",
      "Maintenance should be built into your setup, not an afterthought. A compact care kit with oil applicator, microfiber cloth, and small brush takes minimal space but keeps your gear in top condition. Schedule a weekly quick-clean as part of your routine.",
      "Organization is what separates a premium setup from a cluttered one. A leather roll or organizer pouch keeps everything in its place, prevents damage from items contacting each other, and makes it easy to grab what you need.",
      "Consider the aesthetic cohesion of your setup. Matching materials and finishes — like tan leather with brass hardware — creates a unified look that reflects attention to detail. This is where EdgeCraft's curated bundles excel.",
      "Invest in display solutions for your off-duty gear. A walnut display stand or wall-mounted system turns your collection into a conversation piece while keeping it protected and accessible.",
      "Finally, remember that a premium setup evolves over time. Start with quality basics and add thoughtfully as your needs change. The goal is not to accumulate but to curate — every item should earn its place in your setup.",
    ],
  },
  "protect-your-collection": {
    title: "How To Protect Your Collection",
    body: [
      "Your collection represents a significant investment of time and money. Protecting it ensures that value is preserved and each piece remains in pristine condition for years to come.",
      "Environmental control is your first line of defense. Store your collection in a dry environment with humidity between 30-50%. Avoid basements and attics where temperature and humidity fluctuate dramatically. Use silica gel packets in closed storage containers.",
      "Physical protection starts with proper storage. Individual slots in leather rolls or foam inserts in drawers prevent items from contacting each other. This is critical — even gentle contact between metal surfaces can cause scratches over time.",
      "Regular maintenance prevents long-term damage. Apply a thin layer of oil to metal surfaces every few weeks to prevent corrosion. Use microfiber cloths for cleaning — paper towels and rough fabrics can scratch polished surfaces.",
      "For displayed items, UV protection is essential. Prolonged sun exposure can fade handles, degrade leather, and damage wooden displays. Position display cases away from direct sunlight or use UV-filtering acrylic.",
      "Insurance is often overlooked but crucial for valuable collections. Document each item with photos and keep records of purchase prices. Consider a rider on your homeowners insurance or a specialized collection insurance policy.",
      "Finally, handle your collection with care. Always wash your hands before handling, use cotton gloves for particularly valuable pieces, and never force mechanisms or pivot points. If something feels wrong, consult a professional rather than risking damage.",
    ],
  },
};

export default function ArticlePage() {
  const params = useParams();
  const slug = params.slug as string;
  const article = articleContent[slug];

  if (!article) {
    return (
      <div className="pt-32 pb-20 text-center">
        <h1 className="font-display text-3xl text-cream mb-4">Article Not Found</h1>
        <Link href="/learn" className="btn-primary">Back to Learn</Link>
      </div>
    );
  }

  return (
    <div className="pt-24 pb-20">
      <div className="section-padding pt-8">
        <div className="container-max flex items-center gap-2 text-sm text-text-muted">
          <Link href="/" className="hover:text-brass transition-colors">Home</Link>
          <FiChevronRight size={14} />
          <Link href="/learn" className="hover:text-brass transition-colors">Learn</Link>
          <FiChevronRight size={14} />
          <span className="text-cream">{article.title}</span>
        </div>
      </div>

      <div className="container-max section-padding mt-8 max-w-3xl">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
        >
          <h1 className="font-display text-3xl md:text-5xl text-cream mb-6">{article.title}</h1>
          <div className="max-w-none">
            {article.body.map((para, i) => (
              <p key={i} className="text-text-secondary leading-relaxed mb-6">{para}</p>
            ))}
          </div>
        </motion.div>
      </div>
    </div>
  );
}
