"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import Container from "@/app/components/ui/Container";
import SectionHeading from "@/app/components/ui/SectionHeading";
import { projects } from "@/app/data/projects";
import { staggerContainer, staggerItem } from "@/app/lib/animations";

export default function Projects() {
  return (
    <section id="projects" className="py-20 md:py-32">
      <Container>
        <SectionHeading
          title="Selected Work"
          subtitle="Projects I've built and contributed to"
        />

        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-50px" }}
          className="flex flex-col gap-0"
        >
          {projects.map((project, index) => (
            <motion.div key={project.slug} variants={staggerItem}>
              <Link href={`/projects/${project.slug}`}>
                <motion.article
                  className="group relative border-b border-gray-3/30 py-8 md:py-12"
                  whileHover="hover"
                >
                  <div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
                    {/* Left: Number + Title */}
                    <div className="flex items-baseline gap-6">
                      <span className="font-mono text-sm text-gray-2">
                        {String(index + 1).padStart(2, "0")}
                      </span>
                      <div>
                        <h3 className="text-2xl font-semibold tracking-tight transition-colors group-hover:text-accent md:text-3xl">
                          {project.title}
                        </h3>
                        <p className="mt-1 text-sm text-gray-2">
                          {project.tagline}
                        </p>
                      </div>
                    </div>

                    {/* Right: Tech + Year */}
                    <div className="flex items-center gap-6 md:text-right">
                      <div className="hidden flex-wrap gap-2 md:flex">
                        {project.tech.slice(0, 3).map((t) => (
                          <span
                            key={t}
                            className="rounded-full border border-gray-3/50 px-3 py-1 text-xs text-gray-1"
                          >
                            {t}
                          </span>
                        ))}
                      </div>
                      <span className="font-mono text-sm text-gray-2">
                        {project.year}
                      </span>
                      <motion.span
                        className="text-gray-2 transition-colors group-hover:text-accent"
                        variants={{
                          hover: { x: 4 },
                        }}
                        transition={{ duration: 0.2 }}
                      >
                        →
                      </motion.span>
                    </div>
                  </div>

                  {/* Hover background accent */}
                  <motion.div
                    className="absolute inset-0 -z-10 rounded-lg bg-surface"
                    initial={{ opacity: 0 }}
                    variants={{
                      hover: { opacity: 1 },
                    }}
                    transition={{ duration: 0.3 }}
                  />
                </motion.article>
              </Link>
            </motion.div>
          ))}
        </motion.div>
      </Container>
    </section>
  );
}
