"use client";

import { useParams } from "next/navigation";
import { motion } from "framer-motion";
import Link from "next/link";
import Container from "@/app/components/ui/Container";
import Button from "@/app/components/ui/Button";
import { projects } from "@/app/data/projects";
import {
  fadeIn,
  slideUp,
  staggerContainer,
  staggerItem,
} from "@/app/lib/animations";

export default function ProjectPage() {
  const params = useParams();
  const slug = params.slug as string;
  const project = projects.find((p) => p.slug === slug);

  if (!project) {
    return (
      <div className="flex min-h-screen items-center justify-center pt-20">
        <Container>
          <h1 className="text-4xl font-bold">Project not found</h1>
          <Link href="/" className="mt-4 inline-block text-accent">
            ← Back home
          </Link>
        </Container>
      </div>
    );
  }

  return (
    <div className="pt-28 pb-20 md:pt-36 md:pb-32">
      <Container>
        {/* Back link */}
        <motion.div
          variants={fadeIn}
          initial="hidden"
          animate="visible"
          className="mb-12"
        >
          <Link
            href="/#projects"
            className="inline-flex items-center gap-2 text-sm text-gray-2 transition-colors hover:text-accent"
          >
            <span>←</span>
            <span>Back to projects</span>
          </Link>
        </motion.div>

        {/* Header */}
        <motion.div
          variants={slideUp}
          initial="hidden"
          animate="visible"
          className="mb-16"
        >
          <div className="mb-4 flex items-center gap-4">
            <span className="rounded-full border border-gray-3/50 px-3 py-1 text-xs text-gray-2">
              {project.year}
            </span>
            <span className="text-xs text-gray-2">{project.role}</span>
          </div>
          <h1 className="text-5xl font-bold tracking-tight md:text-7xl">
            {project.title}
          </h1>
          <p className="mt-2 text-xl text-accent">{project.tagline}</p>
        </motion.div>

        {/* Content grid */}
        <div className="grid gap-16 md:grid-cols-3">
          {/* Main content */}
          <motion.div
            variants={slideUp}
            initial="hidden"
            animate="visible"
            transition={{ delay: 0.2 }}
            className="md:col-span-2"
          >
            <h2 className="mb-4 text-xs font-medium uppercase tracking-widest text-gray-2">
              Overview
            </h2>
            <p className="text-lg leading-relaxed text-gray-1">
              {project.description}
            </p>

            {/* Highlights */}
            <motion.div
              variants={staggerContainer}
              initial="hidden"
              animate="visible"
              className="mt-12"
            >
              <h2 className="mb-6 text-xs font-medium uppercase tracking-widest text-gray-2">
                Key Highlights
              </h2>
              <ul className="flex flex-col gap-4">
                {project.highlights.map((highlight, i) => (
                  <motion.li
                    key={i}
                    variants={staggerItem}
                    className="flex items-start gap-3"
                  >
                    <div className="mt-2 h-1.5 w-1.5 flex-shrink-0 rounded-full bg-accent" />
                    <span className="text-gray-1">{highlight}</span>
                  </motion.li>
                ))}
              </ul>
            </motion.div>
          </motion.div>

          {/* Sidebar */}
          <motion.aside
            variants={slideUp}
            initial="hidden"
            animate="visible"
            transition={{ delay: 0.4 }}
            className="flex flex-col gap-8"
          >
            {/* Tech Stack */}
            <div>
              <h3 className="mb-4 text-xs font-medium uppercase tracking-widest text-gray-2">
                Tech Stack
              </h3>
              <div className="flex flex-wrap gap-2">
                {project.tech.map((t) => (
                  <span
                    key={t}
                    className="rounded-full border border-gray-3/50 bg-surface px-4 py-2 text-sm text-gray-1"
                  >
                    {t}
                  </span>
                ))}
              </div>
            </div>

            {/* Links */}
            <div className="flex flex-col gap-3">
              {project.github && (
                <Button href={project.github} external variant="secondary">
                  View on GitHub ↗
                </Button>
              )}
              {project.live && (
                <Button href={project.live} external>
                  Live Demo ↗
                </Button>
              )}
            </div>
          </motion.aside>
        </div>

        {/* Divider */}
        <motion.div
          className="my-20 h-px bg-gray-3/30"
          initial={{ scaleX: 0, originX: 0 }}
          animate={{ scaleX: 1 }}
          transition={{ duration: 0.8, delay: 0.6 }}
        />

        {/* Next project */}
        {(() => {
          const currentIndex = projects.findIndex((p) => p.slug === slug);
          const nextProject =
            projects[(currentIndex + 1) % projects.length];
          return (
            <motion.div
              variants={fadeIn}
              initial="hidden"
              animate="visible"
              transition={{ delay: 0.8 }}
              className="text-center"
            >
              <span className="text-xs font-medium uppercase tracking-widest text-gray-2">
                Next Project
              </span>
              <Link href={`/projects/${nextProject.slug}`}>
                <h3 className="mt-2 text-3xl font-semibold tracking-tight transition-colors hover:text-accent md:text-5xl">
                  {nextProject.title}
                </h3>
              </Link>
            </motion.div>
          );
        })()}
      </Container>
    </div>
  );
}
