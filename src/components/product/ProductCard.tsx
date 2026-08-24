"use client";

import Link from "next/link";
import Image from "next/image";
import { FiStar, FiPlus } from "react-icons/fi";
import { Product } from "@/lib/types";
import { formatPrice, getStarRating } from "@/lib/utils";
import { useCart } from "@/lib/context/CartContext";

export default function ProductCard({ product }: { product: Product }) {
  const { addItem } = useCart();
  const { full, half, empty } = getStarRating(product.rating);

  return (
    <div className="card group h-full flex flex-col">
      <Link href={`/shop/${product.category}/${product.slug}`} className="block">
        <div className="aspect-square overflow-hidden bg-matte-black relative">
          <Image
            src={product.images[0]}
            alt={product.name}
            fill
            className="object-cover transition-transform duration-700 group-hover:scale-105"
            sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw"
          />
          {product.compareAtPrice && (
            <span className="absolute top-3 left-3 bg-brass text-matte-black text-xs font-bold px-2 py-1 rounded">
              SALE
            </span>
          )}
          {product.isNew && (
            <span className="absolute top-3 right-3 bg-leather text-cream text-xs font-bold px-2 py-1 rounded">
              NEW
            </span>
          )}
        </div>
      </Link>
      <div className="p-4 flex flex-col flex-1">
        <div className="flex items-center gap-1 mb-2 min-h-[18px]">
          {[...Array(full)].map((_, i) => (
            <FiStar key={`f${i}`} className="text-brass fill-brass" size={12} />
          ))}
          {half && <FiStar className="text-brass" size={12} />}
          {[...Array(empty)].map((_, i) => (
            <FiStar key={`e${i}`} className="text-steel" size={12} />
          ))}
          <span className="text-text-muted text-xs ml-1">({product.reviewCount})</span>
        </div>
        <Link href={`/shop/${product.category}/${product.slug}`}>
          <h3 className="text-cream text-sm font-medium mb-1 truncate hover:text-brass transition-colors">
            {product.name}
          </h3>
        </Link>
        <p className="text-text-secondary text-xs mb-3 line-clamp-2 min-h-[2.5rem]">{product.shortDescription}</p>
        <div className="flex items-center justify-between mt-auto">
          <div className="flex items-center gap-2">
            <span className="text-cream font-semibold">{formatPrice(product.price)}</span>
            {product.compareAtPrice && (
              <span className="text-steel text-xs line-through">{formatPrice(product.compareAtPrice)}</span>
            )}
          </div>
          <button
            onClick={() =>
              addItem({
                productId: product.id,
                quantity: 1,
                price: product.price,
                name: product.name,
                image: product.images[0],
                slug: product.slug,
                category: product.category,
              })
            }
            className="bg-leather/20 hover:bg-leather text-brass hover:text-cream transition-all duration-300 w-8 h-8 rounded-full flex items-center justify-center"
            aria-label="Add to cart"
          >
            <FiPlus size={16} />
          </button>
        </div>
      </div>
    </div>
  );
}
