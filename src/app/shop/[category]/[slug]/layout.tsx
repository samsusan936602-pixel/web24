import { Metadata } from "next";
import { products } from "@/lib/data";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ category: string; slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const product = products.find((p) => p.slug === slug);

  if (!product) {
    return {
      title: "Product Not Found — EdgeCraft",
    };
  }

  return {
    title: `${product.name} — EdgeCraft`,
    description: product.shortDescription,
    keywords: product.tags,
    alternates: {
      canonical: `https://jamcrestllc.com/shop/${product.category}/${product.slug}`,
    },
    openGraph: {
      title: product.name,
      description: product.shortDescription,
      url: `https://jamcrestllc.com/shop/${product.category}/${product.slug}`,
      images: product.images.map((img) => ({
        url: img.startsWith("/") ? `https://jamcrestllc.com${img}` : img,
        alt: product.name,
      })),
      type: "website",
    },
  };
}

export default function ProductLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return children;
}
