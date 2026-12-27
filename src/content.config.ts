import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const teaching = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/teaching' }),
  schema: z.object({
    title: z.string(),
    order: z.number(),
    term: z.string().optional(),
    syllabus: z.string().optional(),
  }),
});

export const collections = { teaching };
