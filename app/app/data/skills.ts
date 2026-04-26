export type SkillCategory = {
  category: string;
  items: string[];
};

export const skills: SkillCategory[] = [
  {
    category: "Languages",
    items: ["JavaScript", "TypeScript", "Java", "SQL"],
  },
  {
    category: "Frameworks",
    items: ["Next.js", "React", "Tailwind CSS"],
  },
  {
    category: "AI & APIs",
    items: ["Google Gemini AI", "Genkit", "REST APIs"],
  },
  {
    category: "Databases",
    items: ["PostgreSQL", "MySQL"],
  },
  {
    category: "DevOps & Tools",
    items: ["Git", "GitHub", "Nginx", "Vercel", "Render", "mkcert"],
  },
  {
    category: "Networking",
    items: ["DNS", "Reverse Proxy", "SSL/TLS", "LAN Deployment"],
  },
];
