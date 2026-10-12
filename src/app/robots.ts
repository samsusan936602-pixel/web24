import { MetadataRoute } from "next";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: "*",
      allow: "/",
      disallow: ["/cart", "/checkout", "/account", "/login", "/register"],
    },
    sitemap: "https://jamcrestllc.com/sitemap.xml",
  };
}
