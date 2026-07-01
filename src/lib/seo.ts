import { site } from "@/data/site";

export interface SeoProps {
  title?: string;
  description?: string;
  ogImage?: string;
  noindex?: boolean;
}

export function buildSeo({
  title,
  description,
  ogImage,
  noindex = false,
}: SeoProps = {}) {
  const fullTitle = title
    ? `${title} — ${site.name}`
    : `${site.name} · ${site.tagline}`;

  return {
    title: fullTitle,
    description: description ?? site.description,
    ogImage: ogImage ?? `${site.url}/og-default.jpg`,
    noindex,
  };
}
