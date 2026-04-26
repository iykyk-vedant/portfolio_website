export type Project = {
  title: string;
  slug: string;
  tagline: string;
  description: string;
  tech: string[];
  github?: string;
  live?: string;
  year: string;
  role: string;
  highlights: string[];
};

export const projects: Project[] = [
  {
    title: "NexScan",
    slug: "nexscan",
    tagline: "AI-powered handwritten form digitizer",
    description:
      "A production-level web application that digitizes handwritten repair forms using Google Gemini 2.5 Flash. Features a 3-tab workflow system for Tag Entry, Consumption, and Dispatch with real-time synchronization across connected clients.",
    tech: [
      "Next.js",
      "TypeScript",
      "Google Gemini AI",
      "PostgreSQL",
      "Tailwind CSS",
    ],
    github: "https://github.com/vedantgharat",
    year: "2025",
    role: "Full Stack Developer",
    highlights: [
      "Built AI-powered OCR pipeline using Google Gemini 2.5 Flash",
      "Designed 3-tab workflow: Tag Entry, Consumption, Dispatch",
      "Implemented BOM validation to prevent incorrect spare part usage",
      "Developed PCB serial number logic with backward compatibility",
      "Managed PostgreSQL schema with 5 interconnected tables",
      "Deployed over LAN using Nginx reverse proxy + Technitium DNS",
      "Configured HTTPS locally using mkcert SSL certificates",
    ],
  },
  {
    title: "Wastec Group Website",
    slug: "wastec-group",
    tagline: "Production company website",
    description:
      "Contributed to a production-level company website, building frontend components and improving UI responsiveness. Collaborated with team using Git version control for seamless integration.",
    tech: ["React", "JavaScript", "CSS", "Git"],
    github: "https://github.com/vedantgharat",
    year: "2025",
    role: "Frontend Developer",
    highlights: [
      "Built reusable frontend components",
      "Improved UI responsiveness across devices",
      "Collaborated using Git version control",
    ],
  },
  {
    title: "Vercel CLI — Open Source",
    slug: "vercel-cli",
    tagline: "Contributing to Vercel's CLI toolchain",
    description:
      "Identified and proposed a fix for Go build failures with vendored dependencies in the Vercel CLI. Implemented detection for vendor/modules.txt and collaborated with maintainers to resolve a long-standing issue.",
    tech: ["TypeScript", "Node.js", "Go", "CLI"],
    github: "https://github.com/vercel/vercel/pull/15837",
    year: "2025",
    role: "Open Source Contributor",
    highlights: [
      "Identified root cause of Go build failures with vendored dependencies",
      "Implemented detection for vendor/modules.txt",
      "Collaborated with Vercel maintainers (PR #15837)",
      "Contribution influenced final production implementation",
    ],
  },
];
