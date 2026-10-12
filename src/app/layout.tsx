import type { Metadata } from "next";
import { Playfair_Display, Inter, Cormorant_Garamond } from "next/font/google";
import "./globals.css";
import { CartProvider } from "@/lib/context/CartContext";
import { AuthProvider } from "@/lib/context/AuthContext";
import Header from "@/components/layout/Header";
import Footer from "@/components/layout/Footer";
import CartDrawer from "@/components/cart/CartDrawer";
import CookieConsent from "@/components/layout/CookieConsent";

const playfair = Playfair_Display({
  variable: "--font-playfair",
  subsets: ["latin"],
  display: "swap",
});

const inter = Inter({
  variable: "--font-inter",
  subsets: ["latin"],
  display: "swap",
});

const cormorant = Cormorant_Garamond({
  variable: "--font-cormorant",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  display: "swap",
});

export const metadata: Metadata = {
  metadataBase: new URL("https://jamcrestllc.com"),
  title: "EdgeCraft — Preserve What You Carry | Premium EDC & Knife Maintenance",
  description:
    "Premium maintenance, storage & organization gear for knife and EDC enthusiasts. Care for the tools you carry with EdgeCraft.",
  keywords: [
    "EDC maintenance",
    "knife care kit",
    "EDC organizer",
    "knife storage",
    "leather roll",
    "collector display",
    "tool maintenance",
  ],
  openGraph: {
    title: "EdgeCraft — Preserve What You Carry",
    description:
      "Premium Maintenance, Storage & Organization Gear For Knife And EDC Enthusiasts",
    type: "website",
    siteName: "EdgeCraft",
    url: "https://jamcrestllc.com",
    images: [
      {
        url: "/images/hero-bg.jpg",
        width: 1200,
        height: 630,
        alt: "EdgeCraft — Premium EDC & Knife Maintenance",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "EdgeCraft — Preserve What You Carry",
    description:
      "Premium Maintenance, Storage & Organization Gear For Knife And EDC Enthusiasts",
    images: ["/images/hero-bg.jpg"],
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      "max-image-preview": "large",
      "max-snippet": -1,
    },
  },
  alternates: {
    canonical: "https://jamcrestllc.com",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${playfair.variable} ${inter.variable} ${cormorant.variable} h-full antialiased`}
    >
      <body className="min-h-full flex flex-col bg-matte-black text-cream">
        <AuthProvider>
          <CartProvider>
            <Header />
            <CartDrawer />
            <main className="flex-1">{children}</main>
            <Footer />
            <CookieConsent />
          </CartProvider>
        </AuthProvider>
      </body>
    </html>
  );
}
