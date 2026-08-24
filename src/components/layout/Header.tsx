"use client";

import Link from "next/link";
import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import { motion, AnimatePresence } from "framer-motion";
import { FiMenu, FiX, FiShoppingBag, FiSearch, FiUser } from "react-icons/fi";
import { useCart } from "@/lib/context/CartContext";
import { useAuth } from "@/lib/context/AuthContext";

const navLinks = [
  { href: "/shop", label: "Shop" },
  { href: "/shop/maintenance-kits", label: "Maintenance" },
  { href: "/shop/sharpening-tools", label: "Sharpening" },
  { href: "/shop/storage-organization", label: "Storage" },
  { href: "/shop/display-collection", label: "Display" },
  { href: "/shop/cleaning-tools", label: "Cleaning" },
  { href: "/shop/edc-lifestyle", label: "EDC" },
  { href: "/bundles", label: "Gift Sets" },
  { href: "/learn", label: "Learn" },
  { href: "/about", label: "About" },
];

export default function Header() {
  const [scrolled, setScrolled] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState("");
  const { totalItems, openCart } = useCart();
  const { user } = useAuth();
  const router = useRouter();

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 20);
    window.addEventListener("scroll", onScroll);
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      router.push(`/shop?q=${encodeURIComponent(searchQuery.trim())}`);
      setSearchOpen(false);
      setSearchQuery("");
    }
  };

  return (
    <>
      <header
        className={`fixed top-0 left-0 right-0 z-50 transition-all duration-500 ${
          scrolled
            ? "bg-matte-black/95 backdrop-blur-md border-b border-[#3A3A3A] py-3"
            : "bg-transparent py-5"
        }`}
      >
        <div className="container-max section-padding flex items-center justify-between">
          {/* Logo */}
          <Link href="/" className="flex items-center gap-2 group">
            <span className="font-brand text-2xl md:text-3xl font-bold text-cream tracking-wide group-hover:text-brass transition-colors duration-300">
              EdgeCraft
            </span>
          </Link>

          {/* Desktop Nav */}
          <nav className="hidden lg:flex items-center gap-6">
            {navLinks.map((link) => (
              <Link
                key={link.href}
                href={link.href}
                className="text-sm text-text-secondary hover:text-cream transition-colors duration-200 relative group"
              >
                {link.label}
                <span className="absolute -bottom-1 left-0 w-0 h-px bg-brass transition-all duration-300 group-hover:w-full" />
              </Link>
            ))}
          </nav>

          {/* Right Icons */}
          <div className="flex items-center gap-4">
            <button
              onClick={() => setSearchOpen(!searchOpen)}
              className="text-cream hover:text-brass transition-colors duration-200"
              aria-label="Search"
            >
              <FiSearch size={20} />
            </button>

            <Link
              href={user ? "/account" : "/login"}
              className="text-cream hover:text-brass transition-colors duration-200"
              aria-label="Account"
            >
              <FiUser size={20} />
            </Link>

            <button
              onClick={openCart}
              className="relative text-cream hover:text-brass transition-colors duration-200"
              aria-label="Cart"
            >
              <FiShoppingBag size={20} />
              {totalItems > 0 && (
                <span className="absolute -top-2 -right-2 bg-brass text-matte-black text-xs font-bold rounded-full w-5 h-5 flex items-center justify-center">
                  {totalItems}
                </span>
              )}
            </button>

            <button
              onClick={() => setMobileOpen(true)}
              className="lg:hidden text-cream"
              aria-label="Menu"
            >
              <FiMenu size={24} />
            </button>
          </div>
        </div>

        {/* Search Bar */}
        <AnimatePresence>
          {searchOpen && (
            <motion.div
              initial={{ height: 0, opacity: 0 }}
              animate={{ height: "auto", opacity: 1 }}
              exit={{ height: 0, opacity: 0 }}
              className="overflow-hidden border-t border-[#3A3A3A]"
            >
              <div className="container-max section-padding py-4">
                <form onSubmit={handleSearch} className="relative">
                  <input
                    type="text"
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    placeholder="Search for maintenance, storage, display..."
                    className="input-field pr-10"
                    autoFocus
                  />
                  <button type="submit" className="absolute right-3 top-1/2 -translate-y-1/2 text-steel hover:text-brass transition-colors">
                    <FiSearch size={18} />
                  </button>
                </form>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </header>

      {/* Mobile Menu */}
      <AnimatePresence>
        {mobileOpen && (
          <>
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="fixed inset-0 bg-black/60 z-50 lg:hidden"
              onClick={() => setMobileOpen(false)}
            />
            <motion.div
              initial={{ x: "100%" }}
              animate={{ x: 0 }}
              exit={{ x: "100%" }}
              transition={{ type: "tween", duration: 0.3 }}
              className="fixed top-0 right-0 bottom-0 w-80 max-w-[85vw] bg-charcoal z-50 lg:hidden overflow-y-auto"
            >
              <div className="flex items-center justify-between p-6 border-b border-[#3A3A3A]">
                <span className="font-brand text-xl font-bold text-cream">Menu</span>
                <button onClick={() => setMobileOpen(false)} className="text-cream">
                  <FiX size={24} />
                </button>
              </div>
              <nav className="flex flex-col p-6 gap-4">
                {navLinks.map((link) => (
                  <Link
                    key={link.href}
                    href={link.href}
                    onClick={() => setMobileOpen(false)}
                    className="text-cream hover:text-brass transition-colors text-lg"
                  >
                    {link.label}
                  </Link>
                ))}
              </nav>
            </motion.div>
          </>
        )}
      </AnimatePresence>
    </>
  );
}
