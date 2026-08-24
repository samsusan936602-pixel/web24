"use client";

import { motion, AnimatePresence } from "framer-motion";
import { FiX, FiPlus, FiMinus, FiTrash2, FiArrowRight, FiShoppingBag } from "react-icons/fi";
import { useCart } from "@/lib/context/CartContext";
import { formatPrice } from "@/lib/utils";
import Link from "next/link";
import Image from "next/image";

export default function CartDrawer() {
  const { items, isOpen, closeCart, removeItem, updateQuantity, subtotal, totalItems } = useCart();

  return (
    <AnimatePresence>
      {isOpen && (
        <>
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 bg-black/60 z-[60]"
            onClick={closeCart}
          />
          <motion.div
            initial={{ x: "100%" }}
            animate={{ x: 0 }}
            exit={{ x: "100%" }}
            transition={{ type: "tween", duration: 0.3 }}
            className="fixed top-0 right-0 bottom-0 w-96 max-w-[90vw] bg-charcoal z-[70] flex flex-col"
          >
            {/* Header */}
            <div className="flex items-center justify-between p-6 border-b border-[#3A3A3A]">
              <h2 className="font-display text-xl text-cream">
                Cart ({totalItems})
              </h2>
              <button onClick={closeCart} className="text-cream hover:text-brass transition-colors">
                <FiX size={24} />
              </button>
            </div>

            {/* Items */}
            <div className="flex-1 overflow-y-auto p-6">
              {items.length === 0 ? (
                <div className="flex flex-col items-center justify-center h-full text-center">
                  <FiShoppingBag className="text-steel mb-4" size={48} />
                  <p className="text-text-secondary mb-4">Your cart is empty</p>
                  <button onClick={closeCart} className="btn-primary">
                    Continue Shopping
                  </button>
                </div>
              ) : (
                <div className="space-y-4">
                  {items.map((item) => (
                    <div key={item.productId} className="flex gap-4 bg-matte-black p-4 rounded-lg">
                      <div className="w-20 h-20 bg-charcoal rounded-md flex-shrink-0 overflow-hidden relative">
                        {item.image && (
                          <Image src={item.image} alt={item.name} fill className="object-cover" sizes="80px" />
                        )}
                      </div>
                      <div className="flex-1 min-w-0">
                        <h3 className="text-cream text-sm font-medium truncate">{item.name}</h3>
                        <p className="text-brass text-sm">{formatPrice(item.price)}</p>
                        <div className="flex items-center gap-2 mt-2">
                          <button
                            onClick={() => updateQuantity(item.productId, item.quantity - 1)}
                            className="text-steel hover:text-cream transition-colors"
                          >
                            <FiMinus size={14} />
                          </button>
                          <span className="text-cream text-sm w-8 text-center">{item.quantity}</span>
                          <button
                            onClick={() => updateQuantity(item.productId, item.quantity + 1)}
                            className="text-steel hover:text-cream transition-colors"
                          >
                            <FiPlus size={14} />
                          </button>
                          <button
                            onClick={() => removeItem(item.productId)}
                            className="ml-auto text-steel hover:text-error transition-colors"
                          >
                            <FiTrash2 size={16} />
                          </button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>

            {/* Footer */}
            {items.length > 0 && (
              <div className="p-6 border-t border-[#3A3A3A]">
                <div className="flex justify-between mb-4">
                  <span className="text-text-secondary">Subtotal</span>
                  <span className="text-cream font-semibold">{formatPrice(subtotal)}</span>
                </div>
                <Link href="/checkout" onClick={closeCart} className="btn-primary w-full metal-shine">
                  Checkout <FiArrowRight className="ml-2" />
                </Link>
                <Link href="/cart" onClick={closeCart} className="text-center block mt-3 text-text-secondary hover:text-brass text-sm transition-colors">
                  View Full Cart
                </Link>
              </div>
            )}
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}


