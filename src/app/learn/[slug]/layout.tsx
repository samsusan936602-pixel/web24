import { Metadata } from "next";

const articleMeta: Record<string, { title: string; description: string }> = {
  "knife-maintenance-guide": {
    title: "The Complete Knife Maintenance Guide — EdgeCraft",
    description: "Learn how to properly maintain your collection with our comprehensive guide covering cleaning, oiling, storage, and more.",
  },
  "how-to-start-edc-collection": {
    title: "How To Start An EDC Collection — EdgeCraft",
    description: "New to everyday carry? This beginner's guide covers the essentials of building a thoughtful EDC collection.",
  },
  "organize-your-tools": {
    title: "How To Organize Your Tools — EdgeCraft",
    description: "Discover the best organization strategies for your collection, from drawer systems to leather rolls.",
  },
  "best-storage-solutions": {
    title: "Best Storage Solutions For Collectors — EdgeCraft",
    description: "A detailed comparison of storage options including leather rolls, drawer inserts, and display cases.",
  },
  "premium-edc-setup": {
    title: "Creating A Premium EDC Setup — EdgeCraft",
    description: "Elevate your everyday carry with a thoughtfully curated setup. Here's how to build one that lasts.",
  },
  "protect-your-collection": {
    title: "How To Protect Your Collection — EdgeCraft",
    description: "Essential tips for protecting your investment through proper maintenance, storage, and display.",
  },
};

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const article = articleMeta[slug];

  if (!article) {
    return { title: "Article Not Found — EdgeCraft" };
  }

  return {
    title: article.title,
    description: article.description,
    alternates: {
      canonical: `https://jamcrestllc.com/learn/${slug}`,
    },
    openGraph: {
      title: article.title,
      description: article.description,
      url: `https://jamcrestllc.com/learn/${slug}`,
      type: "article",
    },
  };
}

export default function LearnArticleLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return children;
}
