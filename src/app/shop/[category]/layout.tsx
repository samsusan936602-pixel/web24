import { Metadata } from "next";
import { categories } from "@/lib/data";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ category: string }>;
}): Promise<Metadata> {
  const { category: categorySlug } = await params;
  const category = categories.find((c) => c.slug === categorySlug);

  if (!category) {
    return {
      title: "Category Not Found — EdgeCraft",
    };
  }

  return {
    title: `${category.name} — EdgeCraft`,
    description: category.description,
    alternates: {
      canonical: `https://jamcrestllc.com/shop/${category.slug}`,
    },
    openGraph: {
      title: `${category.name} — EdgeCraft`,
      description: category.description,
      url: `https://jamcrestllc.com/shop/${category.slug}`,
      type: "website",
    },
  };
}

export default function CategoryLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return children;
}
