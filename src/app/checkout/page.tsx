"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { useCart } from "@/lib/context/CartContext";
import { formatPrice } from "@/lib/utils";
import Link from "next/link";
import Image from "next/image";
import { FiCheck, FiChevronRight } from "react-icons/fi";
import PaymentMarks from "@/components/payment/PaymentMarks";

const steps = ["Shipping", "Payment", "Review"];

export default function CheckoutPage() {
  const { items, subtotal, clearCart } = useCart();
  const [currentStep, setCurrentStep] = useState(0);
  const [orderComplete, setOrderComplete] = useState(false);
  const [shippingInfo, setShippingInfo] = useState({
    firstName: "", lastName: "", address1: "", address2: "",
    city: "", state: "", zip: "", country: "United States", phone: "",
  });
  const [promoCode, setPromoCode] = useState("");
  const [promoApplied, setPromoApplied] = useState(false);
  const [promoError, setPromoError] = useState("");

  const promoDiscount = promoApplied ? subtotal * 0.1 : 0;
  const shipping = subtotal >= 75 ? 0 : 8.99;
  const tax = (subtotal - promoDiscount) * 0.07;
  const total = subtotal - promoDiscount + shipping + tax;

  const handleApplyPromo = () => {
    setPromoError("");
    const code = promoCode.trim().toUpperCase();
    if (code === "EDGE10") {
      setPromoApplied(true);
    } else {
      setPromoError("Invalid promo code.");
      setPromoApplied(false);
    }
  };

  if (items.length === 0 && !orderComplete) {
    return (
      <div className="pt-32 pb-20 text-center">
        <h1 className="font-display text-3xl text-cream mb-4">Your Cart is Empty</h1>
        <Link href="/shop" className="btn-primary">Start Shopping</Link>
      </div>
    );
  }

  if (orderComplete) {
    return (
      <div className="pt-32 pb-20 min-h-screen flex items-center">
        <div className="container-max section-padding text-center max-w-md mx-auto">
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ type: "spring", duration: 0.6 }}
            className="w-20 h-20 bg-success rounded-full flex items-center justify-center mx-auto mb-6"
          >
            <FiCheck className="text-cream" size={40} />
          </motion.div>
          <h1 className="font-display text-3xl text-cream mb-4">Order Confirmed!</h1>
          <p className="text-text-secondary mb-2">Thank you for your purchase.</p>
          <p className="text-brass text-sm mb-8">Order #EC-{Date.now().toString().slice(-8)}</p>
          <p className="text-text-secondary text-sm mb-8">
            A confirmation email has been sent to your email address. Your order will be processed within 1-2 business days.
          </p>
          <Link href="/shop" className="btn-primary metal-shine">Continue Shopping</Link>
        </div>
      </div>
    );
  }

  const handleNext = () => {
    if (currentStep === 0) {
      if (!shippingInfo.firstName || !shippingInfo.lastName || !shippingInfo.address1 || !shippingInfo.city || !shippingInfo.state || !shippingInfo.zip) {
        return;
      }
    }
    if (currentStep < 2) {
      setCurrentStep(currentStep + 1);
    } else {
      clearCart();
      setOrderComplete(true);
    }
  };

  const handlePrev = () => {
    if (currentStep > 0) setCurrentStep(currentStep - 1);
  };

  return (
    <div className="pt-24 pb-20">
      <div className="section-padding py-8">
        <div className="container-max">
          <h1 className="font-display text-3xl text-cream mb-8">Checkout</h1>

          {/* Steps */}
          <div className="flex items-center justify-center mb-12">
            {steps.map((step, i) => (
              <div key={step} className="flex items-center">
                <div className={`flex items-center gap-2 ${i <= currentStep ? "text-brass" : "text-steel"}`}>
                  <div className={`w-8 h-8 rounded-full flex items-center justify-center border-2 ${
                    i <= currentStep ? "border-brass bg-brass/10" : "border-steel"
                  }`}>
                    {i < currentStep ? <FiCheck size={14} /> : i + 1}
                  </div>
                  <span className="text-sm hidden sm:block">{step}</span>
                </div>
                {i < steps.length - 1 && (
                  <div className={`w-12 h-px mx-2 ${i < currentStep ? "bg-brass" : "bg-steel"}`} />
                )}
              </div>
            ))}
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <div className="lg:col-span-2">
              <AnimatePresence mode="wait">
                <motion.div
                  key={currentStep}
                  initial={{ opacity: 0, x: 20 }}
                  animate={{ opacity: 1, x: 0 }}
                  exit={{ opacity: 0, x: -20 }}
                  transition={{ duration: 0.3 }}
                >
                  {currentStep === 0 && (
                    <div className="bg-charcoal rounded-lg p-6">
                      <h2 className="font-display text-xl text-cream mb-6">Shipping Address</h2>
                      <div className="grid grid-cols-2 gap-4">
                        <div>
                          <label className="block text-text-secondary text-sm mb-2">First Name</label>
                          <input
                            type="text"
                            value={shippingInfo.firstName}
                            onChange={(e) => setShippingInfo({ ...shippingInfo, firstName: e.target.value })}
                            required
                            className={`input-field ${!shippingInfo.firstName && currentStep === 0 ? "border-error" : ""}`}
                          />
                        </div>
                        <div>
                          <label className="block text-text-secondary text-sm mb-2">Last Name</label>
                          <input
                            type="text"
                            value={shippingInfo.lastName}
                            onChange={(e) => setShippingInfo({ ...shippingInfo, lastName: e.target.value })}
                            required
                            className={`input-field ${!shippingInfo.lastName && currentStep === 0 ? "border-error" : ""}`}
                          />
                        </div>
                        <div className="col-span-2">
                          <label className="block text-text-secondary text-sm mb-2">Address</label>
                          <input
                            type="text"
                            value={shippingInfo.address1}
                            onChange={(e) => setShippingInfo({ ...shippingInfo, address1: e.target.value })}
                            required
                            className={`input-field ${!shippingInfo.address1 && currentStep === 0 ? "border-error" : ""}`}
                            placeholder="123 Main St"
                          />
                        </div>
                        <div className="col-span-2">
                          <label className="block text-text-secondary text-sm mb-2">Apartment, suite, etc. (optional)</label>
                          <input
                            type="text"
                            value={shippingInfo.address2}
                            onChange={(e) => setShippingInfo({ ...shippingInfo, address2: e.target.value })}
                            className="input-field"
                          />
                        </div>
                        <div>
                          <label className="block text-text-secondary text-sm mb-2">City</label>
                          <input
                            type="text"
                            value={shippingInfo.city}
                            onChange={(e) => setShippingInfo({ ...shippingInfo, city: e.target.value })}
                            required
                            className={`input-field ${!shippingInfo.city && currentStep === 0 ? "border-error" : ""}`}
                          />
                        </div>
                        <div>
                          <label className="block text-text-secondary text-sm mb-2">State</label>
                          <input
                            type="text"
                            value={shippingInfo.state}
                            onChange={(e) => setShippingInfo({ ...shippingInfo, state: e.target.value })}
                            required
                            className={`input-field ${!shippingInfo.state && currentStep === 0 ? "border-error" : ""}`}
                          />
                        </div>
                        <div>
                          <label className="block text-text-secondary text-sm mb-2">ZIP Code</label>
                          <input
                            type="text"
                            value={shippingInfo.zip}
                            onChange={(e) => setShippingInfo({ ...shippingInfo, zip: e.target.value })}
                            required
                            className={`input-field ${!shippingInfo.zip && currentStep === 0 ? "border-error" : ""}`}
                          />
                        </div>
                        <div>
                          <label className="block text-text-secondary text-sm mb-2">Phone</label>
                          <input
                            type="tel"
                            value={shippingInfo.phone}
                            onChange={(e) => setShippingInfo({ ...shippingInfo, phone: e.target.value })}
                            className="input-field"
                          />
                        </div>
                      </div>
                      <p className="text-text-muted text-xs mt-4">Fields marked with red border are required.</p>
                    </div>
                  )}

                  {currentStep === 1 && (
                    <div className="bg-charcoal rounded-lg p-6">
                      <h2 className="font-display text-xl text-cream mb-6">Payment Method</h2>

                      {/* Promo Code */}
                      <div className="mb-6">
                        <label className="block text-text-secondary text-sm mb-2">Promo Code</label>
                        <div className="flex gap-3">
                          <input
                            type="text"
                            value={promoCode}
                            onChange={(e) => { setPromoCode(e.target.value); setPromoApplied(false); setPromoError(""); }}
                            placeholder="Enter code (try EDGE10)"
                            className="input-field flex-1"
                            disabled={promoApplied}
                          />
                          <button
                            onClick={handleApplyPromo}
                            disabled={promoApplied}
                            className="btn-secondary whitespace-nowrap"
                          >
                            {promoApplied ? "Applied" : "Apply"}
                          </button>
                        </div>
                        {promoError && <p className="text-error text-xs mt-1">{promoError}</p>}
                        {promoApplied && <p className="text-success text-xs mt-1">10% discount applied!</p>}
                      </div>

                      <div className="mb-6">
                        <span className="mb-2 block text-text-secondary text-sm">We accept:</span>
                        <PaymentMarks />
                      </div>
                      <div className="space-y-4">
                        <div>
                          <label className="block text-text-secondary text-sm mb-2">Card Number</label>
                          <input type="text" placeholder="1234 5678 9012 3456" className="input-field" />
                        </div>
                        <div className="grid grid-cols-3 gap-4">
                          <div>
                            <label className="block text-text-secondary text-sm mb-2">Expiry</label>
                            <input type="text" placeholder="MM/YY" className="input-field" />
                          </div>
                          <div>
                            <label className="block text-text-secondary text-sm mb-2">CVC</label>
                            <input type="text" placeholder="123" className="input-field" />
                          </div>
                          <div>
                            <label className="block text-text-secondary text-sm mb-2">ZIP</label>
                            <input type="text" placeholder="12345" className="input-field" />
                          </div>
                        </div>
                      </div>
                      <div className="mt-6 bg-matte-black p-4 rounded-sm flex items-center gap-3">
                        <FiCheck className="text-success" size={20} />
                        <p className="text-text-secondary text-sm">
                          Your payment information is encrypted and secure. We never store your card details.
                        </p>
                      </div>
                    </div>
                  )}

                  {currentStep === 2 && (
                    <div className="bg-charcoal rounded-lg p-6">
                      <h2 className="font-display text-xl text-cream mb-6">Review Your Order</h2>
                      <div className="space-y-3 mb-6">
                        {items.map((item) => (
                          <div key={item.productId} className="flex gap-4 pb-3 border-b border-[#3A3A3A]">
                            <div className="w-16 h-16 bg-matte-black rounded overflow-hidden relative">
                              <Image src={item.image} alt={item.name} fill className="object-cover" sizes="64px" />
                            </div>
                            <div className="flex-1">
                              <h3 className="text-cream text-sm">{item.name}</h3>
                              <p className="text-text-muted text-xs">Qty: {item.quantity}</p>
                            </div>
                            <span className="text-cream text-sm">{formatPrice(item.price * item.quantity)}</span>
                          </div>
                        ))}
                      </div>
                      <div className="bg-matte-black p-4 rounded-sm">
                        <h3 className="text-cream text-sm font-semibold mb-2">Shipping To:</h3>
                        <p className="text-text-secondary text-sm">
                          {shippingInfo.firstName} {shippingInfo.lastName}<br />
                          {shippingInfo.address1}<br />
                          {shippingInfo.address2 && <>{shippingInfo.address2}<br /></>}
                          {shippingInfo.city}, {shippingInfo.state} {shippingInfo.zip}<br />
                          {shippingInfo.country}
                        </p>
                      </div>
                    </div>
                  )}
                </motion.div>
              </AnimatePresence>

              <div className="flex gap-4 mt-6">
                {currentStep > 0 && (
                  <button onClick={handlePrev} className="btn-secondary">
                    Back
                  </button>
                )}
                <button onClick={handleNext} className="btn-primary metal-shine flex-1">
                  {currentStep === 0 ? "Continue to Payment" : currentStep === 1 ? "Continue to Review" : "Place Order"}
                  {currentStep < 2 && <FiChevronRight className="ml-2" />}
                </button>
              </div>
            </div>

            {/* Summary */}
            <div className="lg:col-span-1">
              <div className="bg-charcoal rounded-lg p-6 sticky top-24">
                <h2 className="font-display text-lg text-cream mb-4">Order Summary</h2>
                <div className="space-y-2 text-sm">
                  <div className="flex justify-between">
                    <span className="text-text-secondary">Subtotal ({items.length} items)</span>
                    <span className="text-cream">{formatPrice(subtotal)}</span>
                  </div>
                  {promoApplied && (
                    <div className="flex justify-between text-success">
                      <span>Promo Discount (10%)</span>
                      <span>-{formatPrice(promoDiscount)}</span>
                    </div>
                  )}
                  <div className="flex justify-between">
                    <span className="text-text-secondary">Shipping</span>
                    <span className="text-cream">{shipping === 0 ? "FREE" : formatPrice(shipping)}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-text-secondary">Tax</span>
                    <span className="text-cream">{formatPrice(tax)}</span>
                  </div>
                  <div className="border-t border-[#3A3A3A] pt-2 flex justify-between">
                    <span className="text-cream font-semibold">Total</span>
                    <span className="text-cream font-semibold">{formatPrice(total)}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
