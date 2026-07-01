import { defineCollection, z } from "astro:content";

const gin = defineCollection({
  type: "content",
  schema: z.object({
    name: z.string(),
    price: z.number(),
    sku: z.string(),
    stock: z.number(),
    abv: z.number(),
    botaniche: z.array(z.string()),
    image: z.string(),
    imageAlt: z.string(),
    edition: z.string().default("N°__/050"),
    short: z.string(),
  }),
});

export const collections = { gin };
