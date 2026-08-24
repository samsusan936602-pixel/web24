"use client";

import { motion } from "framer-motion";
import { useCart } from "@/lib/context/CartContext";
import { formatPrice } from "@/lib/utils";
import Link from "next/link";
import Image from "next/image";
import { FiMinus, FiPlus, FiTrash2, FiArrowRight, FiShoppingBag } from "react-icons/fi";

export default function CartPage() {
  const { items, removeItem, updateQuantity, subtotal, clearCart } = useCart();
  const shipping = subtotal >= 75 ? 0 : 8.99;
  const tax = subtotal * 0.07;
  const total = subtotal + shipping + tax;

  if (items.length === 0) {
    return (
      <div className="pt-32 pb-20 min-h-screen flex items-center">
        <div className="container-max section-padding text-center">
          <FiShoppingBag className="text-steel mx-auto mb-6" size={64} />
          <h1 className="font-display text-3xl text-cream mb-4">Your Cart is Empty</h1>
          <p className="text-text-secondary mb-8">Discover premium maintenance and organization gear.</p>
          <Link href="/shop" className="btn-primary metal-shine">Start Shopping</Link>
        </div>
      </div>
    );
  }

  return (
    <div className="pt-24 pb-20">
      <div className="section-padding py-8">
        <div className="container-max">
          <h1 className="font-display text-3xl md:text-4xl text-cream mb-8">Shopping Cart</h1>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            {/* Items */}
            <div className="lg:col-span-2 space-y-4">
              {items.map((item, i) => (
                <motion.div
                  key={item.productId}
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.3, delay: i * 0.05 }}
                  className="flex gap-4 bg-charcoal p-4 rounded-lg"
                >
                  <div className="w-24 h-24 bg-matte-black rounded-md overflow-hidden flex-shrink-0 relative">
                    <Image src={item.image} alt={item.name} fill className="object-cover" sizes="96px" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <Link href={item.category === "bundles" ? "/bundles" : `/shop/${item.category}/${item.slug}`}>
                      <h3 className="text-cream font-medium hover:text-brass transition-colors">{item.name}</h3>
                    </Link>
                    {item.variantSelections?.map((v) => (
                      <p key={v.name} className="text-text-muted text-xs">{v.name}: {v.option}</p>
                    ))}
                    <p className="text-brass text-sm mt-1">{formatPrice(item.price)}</p>
                    <div className="flex items-center gap-3 mt-2">
                      <div className="flex items-center border border-[#3A3A3A] rounded-sm">
                        <button
                          onClick={() => updateQuantity(item.productId, item.quantity - 1)}
                          className="px-2 py-1 text-cream hover:text-brass transition-colors"
                        >
                          <FiMinus size={14} />
                        </button>
                        <span className="px-3 text-cream text-sm">{item.quantity}</span>
                        <button
                          onClick={() => updateQuantity(item.productId, item.quantity + 1)}
                          className="px-2 py-1 text-cream hover:text-brass transition-colors"
                        >
                          <FiPlus size={14} />
                        </button>
                      </div>
                      <button
                        onClick={() => removeItem(item.productId)}
                        className="text-steel hover:text-error transition-colors"
                      >
                        <FiTrash2 size={16} />
                      </button>
                    </div>
                  </div>
                  <div className="text-right">
                    <p className="text-cream font-semibold">{formatPrice(item.price * item.quantity)}</p>
                  </div>
                </motion.div>
              ))}

              <button
                onClick={clearCart}
                className="text-text-muted hover:text-error text-sm transition-colors"
              >
                Clear Cart
              </button>
            </div>

            {/* Summary */}
            <div className="lg:col-span-1">
              <div className="bg-charcoal rounded-lg p-6 sticky top-24">
                <h2 className="font-display text-xl text-cream mb-4">Order Summary</h2>
                <div className="space-y-3 text-sm">
                  <div className="flex justify-between">
                    <span className="text-text-secondary">Subtotal</span>
                    <span className="text-cream">{formatPrice(subtotal)}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-text-secondary">Shipping</span>
                    <span className="text-cream">
                      {shipping === 0 ? "FREE" : formatPrice(shipping)}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-text-secondary">Tax (7%)</span>
                    <span className="text-cream">{formatPrice(tax)}</span>
                  </div>
                  <div className="border-t border-[#3A3A3A] pt-3 flex justify-between">
                    <span className="text-cream font-semibold">Total</span>
                    <span className="text-cream font-semibold text-lg">{formatPrice(total)}</span>
                  </div>
                </div>
                {subtotal < 75 && (
                  <p className="text-brass text-xs mt-3 text-center">
                    Add {formatPrice(75 - subtotal)} more for FREE shipping!
                  </p>
                )}
                <Link href="/checkout" className="btn-primary metal-shine w-full mt-6">
                  Proceed to Checkout <FiArrowRight className="ml-2" />
                </Link>
                <Link href="/shop" className="text-center block mt-3 text-text-secondary hover:text-brass text-sm transition-colors">
                  Continue Shopping
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
