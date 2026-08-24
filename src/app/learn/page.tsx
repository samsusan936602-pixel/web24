"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import Image from "next/image";
import { FiArrowRight } from "react-icons/fi";

const articles = [
  {
    slug: "knife-maintenance-guide",
    title: "The Complete Knife Maintenance Guide",
    excerpt: "Learn how to properly maintain your collection with our comprehensive guide covering cleaning, oiling, storage, and more.",
    category: "Maintenance",
    readTime: "8 min read",
    image: "/images/blog/blog-1.jpg",
  },
  {
    slug: "how-to-start-edc-collection",
    title: "How To Start An EDC Collection",
    excerpt: "New to everyday carry? This beginner's guide covers the essentials of building a thoughtful EDC collection.",
    category: "Beginner",
    readTime: "6 min read",
    image: "/images/blog/blog-2.jpg",
  },
  {
    slug: "organize-your-tools",
    title: "How To Organize Your Tools",
    excerpt: "Discover the best organization strategies for your collection, from drawer systems to leather rolls.",
    category: "Organization",
    readTime: "5 min read",
    image: "/images/blog/blog-3.jpg",
  },
  {
    slug: "best-storage-solutions",
    title: "Best Storage Solutions For Collectors",
    excerpt: "A detailed comparison of storage options including leather rolls, drawer inserts, and display cases.",
    category: "Advanced",
    readTime: "7 min read",
    image: "/images/blog/blog-4.jpg",
  },
  {
    slug: "premium-edc-setup",
    title: "Creating A Premium EDC Setup",
    excerpt: "Elevate your everyday carry with a thoughtfully curated setup. Here's how to build one that lasts.",
    category: "Advanced",
    readTime: "10 min read",
    image: "/images/blog/blog-5.jpg",
  },
  {
    slug: "protect-your-collection",
    title: "How To Protect Your Collection",
    excerpt: "Essential tips for protecting your investment through proper maintenance, storage, and display.",
    category: "Maintenance",
    readTime: "6 min read",
    image: "/images/blog/blog-6.jpg",
  },
];

export default function LearnPage() {
  return (
    <div className="pt-24 pb-20">
      <div className="section-padding py-12 bg-charcoal">
        <div className="container-max">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <span className="text-brass text-sm uppercase tracking-[0.3em]">Learn</span>
            <h1 className="font-display text-4xl md:text-5xl text-cream mt-3">Guides & Articles</h1>
            <p className="text-text-secondary mt-2 max-w-2xl">
              Expert insights on maintenance, organization, and collecting.
            </p>
          </motion.div>
        </div>
      </div>

      <div className="container-max section-padding mt-12">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {articles.map((article, i) => (
            <motion.div
              key={article.slug}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: i * 0.1 }}
            >
              <Link href={`/learn/${article.slug}`} className="card group block h-full">
                <div className="aspect-[16/10] overflow-hidden bg-matte-black relative">
                  <Image
                    src={article.image}
                    alt={article.title}
                    fill
                    className="object-cover transition-transform duration-700 group-hover:scale-105"
                    sizes="(max-width: 768px) 100vw, 50vw"
                  />
                </div>
                <div className="p-6">
                  <div className="flex items-center gap-3 mb-3">
                    <span className="text-brass text-xs uppercase tracking-wider">{article.category}</span>
                    <span className="text-text-muted text-xs">•</span>
                    <span className="text-text-muted text-xs">{article.readTime}</span>
                  </div>
                  <h3 className="font-display text-xl text-cream mb-3 group-hover:text-brass transition-colors">
                    {article.title}
                  </h3>
                  <p className="text-text-secondary text-sm leading-relaxed mb-4">{article.excerpt}</p>
                  <span className="text-brass text-sm flex items-center gap-1">
                    Read More <FiArrowRight />
                  </span>
                </div>
              </Link>
            </motion.div>
          ))}
        </div>
      </div>
    </div>
  );
}
