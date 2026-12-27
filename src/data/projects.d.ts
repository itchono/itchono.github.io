export interface ProjectMedia {
  kind?: 'image' | 'video';
  src: string;
  alt: string;
  caption?: string;
}

export interface ProjectDocument {
  src: string;
  description?: string;
}

export interface Project {
  name: string;
  title?: string;
  summary?: string;
  url?: string;
  language?: string | null;
  media?: ProjectMedia[];
  demoComponent?: string;
  document?: ProjectDocument;
  category?: 'coursework' | 'academic' | 'professional';
  featured?: boolean;
  order?: number;
}
