export interface ProjectMedia {
  kind?: 'image' | 'video';
  src: string;
  alt: string;
  caption?: string;
}

export interface Project {
  name: string;
  title?: string;
  description?: string | null;
  summary?: string;
  url: string;
  language?: string | null;
  media?: ProjectMedia[];
  demoComponent?: string;
  featured?: boolean;
  order?: number;
}
