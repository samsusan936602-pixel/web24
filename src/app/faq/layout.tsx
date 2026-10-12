import { Metadata } from "next";

export const metadata: Metadata = {
  title: "FAQ — EdgeCraft",
  description:
    "Frequently asked questions about orders, shipping, returns, warranty, and product care for EdgeCraft.",
  alternates: {
    canonical: "https://jamcrestllc.com/faq",
  },
  openGraph: {
    title: "FAQ — EdgeCraft",
    description:
      "Frequently asked questions about orders, shipping, returns, warranty, and product care.",
    url: "https://jamcrestllc.com/faq",
    type: "website",
  },
};

export default function FaqLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return children;
}
