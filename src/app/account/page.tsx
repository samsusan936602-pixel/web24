"use client";

import { motion } from "framer-motion";
import { useAuth } from "@/lib/context/AuthContext";
import Link from "next/link";
import { FiPackage, FiLogOut, FiUser } from "react-icons/fi";

export default function AccountPage() {
  const { user, logout } = useAuth();

  if (!user) {
    return (
      <div className="pt-32 pb-20 text-center">
        <h1 className="font-display text-3xl text-cream mb-4">Please Sign In</h1>
        <Link href="/login" className="btn-primary">Sign In</Link>
      </div>
    );
  }

  return (
    <div className="pt-24 pb-20">
      <div className="section-padding py-8">
        <div className="container-max">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <h1 className="font-display text-3xl text-cream mb-2">
              Welcome, {user.firstName}
            </h1>
            <p className="text-text-secondary mb-8">{user.email}</p>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="card p-6">
                <FiUser className="text-brass mb-4" size={28} />
                <h3 className="text-cream font-semibold mb-2">Profile</h3>
                <p className="text-text-secondary text-sm mb-4">Manage your account information</p>
                <p className="text-cream text-sm">{user.firstName} {user.lastName}</p>
              </div>

              <div className="card p-6">
                <FiPackage className="text-brass mb-4" size={28} />
                <h3 className="text-cream font-semibold mb-2">Orders</h3>
                <p className="text-text-secondary text-sm mb-4">View your order history</p>
                <p className="text-text-muted text-sm">No orders yet</p>
              </div>

              <div className="card p-6">
                <button
                  onClick={logout}
                  className="text-left w-full"
                >
                  <FiLogOut className="text-brass mb-4" size={28} />
                  <h3 className="text-cream font-semibold mb-2">Sign Out</h3>
                  <p className="text-text-secondary text-sm">Sign out of your account</p>
                </button>
              </div>
            </div>
          </motion.div>
        </div>
      </div>
    </div>
  );
}
