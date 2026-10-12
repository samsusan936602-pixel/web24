"use client";

import { useState } from "react";
import { useParams } from "next/navigation";
import { motion } from "framer-motion";
import Image from "next/image";
import { products } from "@/lib/data";
import { formatPrice, getStarRating } from "@/lib/utils";
import { useCart } from "@/lib/context/CartContext";
import ProductCard from "@/components/product/ProductCard";
import Link from "next/link";
import { FiChevronRight, FiStar, FiMinus, FiPlus, FiCheck, FiTruck, FiShield, FiRefreshCw } from "react-icons/fi";

export default function ProductDetailPage() {
  const params = useParams();
  const { addItem } = useCart();
  const [quantity, setQuantity] = useState(1);
  const [selectedImage, setSelectedImage] = useState(0);
  const [selectedVariants, setSelectedVariants] = useState<Record<string, string>>({});
  const [added, setAdded] = useState(false);

  const product = products.find((p) => p.slug === params.slug);

  if (!product) {
    return (
      <div className="pt-32 pb-20 text-center">
        <h1 className="font-display text-3xl text-cream mb-4">Product Not Found</h1>
        <Link href="/shop" className="btn-primary">Back to Shop</Link>
      </div>
    );
  }

  const { full, half, empty } = getStarRating(product.rating);
  const finalPrice = product.price + Object.entries(selectedVariants).reduce((sum, [vName, vOption]) => {
    const variant = product.variants?.find((v) => v.name === vName);
    const option = variant?.options.find((o) => o.label === vOption);
    return sum + (option?.priceModifier || 0);
  }, 0);

  // Determine which image to show: variant image if available, else default
  const activeImage = (() => {
    for (const [vName, vOption] of Object.entries(selectedVariants)) {
      const variant = product.variants?.find((v) => v.name === vName);
      const option = variant?.options.find((o) => o.label === vOption);
      if (option?.image) return option.image;
    }
    return product.images[selectedImage] || product.images[0];
  })();

  const handleVariantChange = (variantName: string, optionLabel: string) => {
    setSelectedVariants((prev) => ({ ...prev, [variantName]: optionLabel }));
    // Reset to first image when variant changes
    setSelectedImage(0);
  };

  const handleAddToCart = () => {
    addItem({
      productId: product.id,
      quantity,
      price: finalPrice,
      name: product.name,
      image: product.images[0],
      slug: product.slug,
      category: product.category,
      variantSelections: Object.entries(selectedVariants).map(([name, option]) => ({ name, option })),
    });
    setAdded(true);
    setTimeout(() => setAdded(false), 2000);
  };

  // Related products: same category, exclude current, limit 4
  const relatedProducts = products
    .filter((p) => p.category === product.category && p.id !== product.id)
    .slice(0, 4);

  return (
    <div className="pt-24 pb-20">
      {/* Breadcrumb */}
      <div className="section-padding pt-8">
        <div className="container-max flex items-center gap-2 text-sm text-text-muted flex-wrap">
          <Link href="/" className="hover:text-brass transition-colors">Home</Link>
          <FiChevronRight size={14} />
          <Link href="/shop" className="hover:text-brass transition-colors">Shop</Link>
          <FiChevronRight size={14} />
          <Link href={`/shop/${product.category}`} className="hover:text-brass transition-colors capitalize">
            {product.category.replace(/-/g, " ")}
          </Link>
          <FiChevronRight size={14} />
          <span className="text-cream">{product.name}</span>
        </div>
      </div>

      <div className="container-max section-padding mt-8">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
          {/* Image Gallery */}
          <motion.div
            initial={{ opacity: 0, x: -30 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6 }}
          >
            <div className="aspect-square overflow-hidden rounded-lg bg-charcoal mb-4 relative">
              <Image
                src={activeImage}
                alt={product.name}
                fill
                className="object-cover"
                sizes="(max-width: 1024px) 100vw, 50vw"
                priority
              />
            </div>
            {product.images.length > 1 && (
              <div className="grid grid-cols-3 gap-4">
                {product.images.map((img, i) => (
                  <button
                    key={i}
                    onClick={() => setSelectedImage(i)}
                    className={`aspect-square overflow-hidden rounded-md border-2 transition-all relative ${
                      selectedImage === i ? "border-brass" : "border-transparent opacity-60 hover:opacity-100"
                    }`}
                  >
                    <Image src={img} alt={`${product.name} ${i + 1}`} fill className="object-cover" sizes="120px" />
                  </button>
                ))}
              </div>
            )}
          </motion.div>

          {/* Product Info */}
          <motion.div
            initial={{ opacity: 0, x: 30 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6 }}
          >
            <h1 className="font-display text-3xl md:text-4xl text-cream mb-3">{product.name}</h1>

            {/* Rating */}
            <div className="flex items-center gap-2 mb-4">
              <div className="flex items-center gap-1">
                {[...Array(full)].map((_, i) => (
                  <FiStar key={`f${i}`} className="text-brass fill-brass" size={16} />
                ))}
                {half && <FiStar className="text-brass" size={16} />}
                {[...Array(empty)].map((_, i) => (
                  <FiStar key={`e${i}`} className="text-steel" size={16} />
                ))}
              </div>
              <span className="text-text-secondary text-sm">
                {product.rating} ({product.reviewCount} reviews)
              </span>
            </div>

            {/* Price */}
            <div className="flex items-center gap-3 mb-6">
              <span className="font-display text-3xl text-cream">{formatPrice(finalPrice)}</span>
              {product.compareAtPrice && (
                <span className="text-steel text-lg line-through">{formatPrice(product.compareAtPrice)}</span>
              )}
            </div>

            <p className="text-text-secondary leading-relaxed mb-6">{product.description}</p>

            {/* Variants */}
            {product.variants?.map((variant) => (
              <div key={variant.name} className="mb-6">
                <h3 className="text-cream font-semibold text-sm uppercase tracking-wider mb-3">
                  {variant.name}
                </h3>
                <div className="flex flex-wrap gap-2">
                  {variant.options.map((option) => (
                    <button
                      key={option.label}
                      onClick={() => handleVariantChange(variant.name, option.label)}
                      className={`px-4 py-2 text-sm rounded-sm border transition-all ${
                        selectedVariants[variant.name] === option.label
                          ? "border-brass text-brass bg-brass/10"
                          : "border-[#3A3A3A] text-text-secondary hover:border-steel"
                      }`}
                    >
                      {option.label}
                      {option.priceModifier ? ` (+${formatPrice(option.priceModifier)})` : ""}
                    </button>
                  ))}
                </div>
              </div>
            ))}

            {/* Quantity & Add to Cart */}
            <div className="flex items-center gap-4 mb-8">
              <div className="flex items-center border border-[#3A3A3A] rounded-sm">
                <button
                  onClick={() => setQuantity(Math.max(1, quantity - 1))}
                  className="px-3 py-3 text-cream hover:text-brass transition-colors"
                >
                  <FiMinus size={16} />
                </button>
                <span className="px-4 text-cream">{quantity}</span>
                <button
                  onClick={() => setQuantity(quantity + 1)}
                  className="px-3 py-3 text-cream hover:text-brass transition-colors"
                >
                  <FiPlus size={16} />
                </button>
              </div>
              <button
                onClick={handleAddToCart}
                className="btn-primary metal-shine flex-1 py-3"
                disabled={added}
              >
                {added ? (
                  <><FiCheck className="mr-2" /> Added to Cart</>
                ) : (
                  "Add to Cart"
                )}
              </button>
            </div>

            {/* Trust Badges */}
            <div className="grid grid-cols-3 gap-4 py-6 border-y border-[#3A3A3A]">
              <div className="text-center">
                <FiTruck className="text-brass mx-auto mb-2" size={24} />
                <p className="text-text-secondary text-xs">Free Shipping<br />Over $75</p>
              </div>
              <div className="text-center">
                <FiRefreshCw className="text-brass mx-auto mb-2" size={24} />
                <p className="text-text-secondary text-xs">7-Day<br />Return Policy</p>
              </div>
              <div className="text-center">
                <FiShield className="text-brass mx-auto mb-2" size={24} />
                <p className="text-text-secondary text-xs">Secure<br />Checkout</p>
              </div>
            </div>

            {/* Features */}
            <div className="mt-6">
              <h3 className="text-cream font-semibold text-sm uppercase tracking-wider mb-3">Key Features</h3>
              <ul className="space-y-2">
                {product.features.map((feature, i) => (
                  <li key={i} className="flex items-start gap-2 text-text-secondary text-sm">
                    <FiCheck className="text-brass mt-0.5 flex-shrink-0" size={16} />
                    {feature}
                  </li>
                ))}
              </ul>
            </div>
          </motion.div>
        </div>

        {/* Specifications */}
        <div className="mt-16">
          <h2 className="font-display text-2xl text-cream mb-6">Specifications</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {product.specifications.map((spec, i) => (
              <div key={i} className="flex justify-between border-b border-[#3A3A3A] py-3">
                <span className="text-text-secondary">{spec.label}</span>
                <span className="text-cream">{spec.value}</span>
              </div>
            ))}
          </div>
        </div>

        {/* JSON-LD Product Schema */}
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify({
              "@context": "https://schema.org",
              "@type": "Product",
              name: product.name,
              description: product.shortDescription,
              image: product.images.map((img) => {
                if (img.startsWith("/")) return `https://jamcrestllc.com${img}`;
                return img;
              }),
              sku: product.id,
              brand: { "@type": "Brand", name: "EdgeCraft" },
              aggregateRating: {
                "@type": "AggregateRating",
                ratingValue: product.rating,
                reviewCount: product.reviewCount,
              },
              offers: {
                "@type": "Offer",
                price: finalPrice,
                priceCurrency: "USD",
                availability: product.inStock
                  ? "https://schema.org/InStock"
                  : "https://schema.org/OutOfStock",
              },
            }),
          }}
        />
      </div>

      {/* Related Products */}
      {relatedProducts.length > 0 && (
        <div className="mt-20 section-padding">
          <div className="container-max">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5 }}
            >
              <h2 className="font-display text-2xl md:text-3xl text-cream mb-8">You May Also Like</h2>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
                {relatedProducts.map((rp, i) => (
                  <motion.div
                    key={rp.id}
                    initial={{ opacity: 0, y: 20 }}
                    whileInView={{ opacity: 1, y: 0 }}
                    viewport={{ once: true }}
                    transition={{ duration: 0.4, delay: i * 0.1 }}
                  >
                    <ProductCard product={rp} />
                  </motion.div>
                ))}
              </div>
            </motion.div>
          </div>
        </div>
      )}
    </div>
  );
}
