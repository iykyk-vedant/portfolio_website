"use client";

import { motion } from "framer-motion";
import Container from "@/app/components/ui/Container";
import SectionHeading from "@/app/components/ui/SectionHeading";
import { skills } from "@/app/data/skills";
import { staggerContainer, staggerItem, slideUp } from "@/app/lib/animations";

export default function About() {
  return (
    <section id="about" className="py-20 md:py-32">
      <Container>
        <SectionHeading title="About" subtitle="Background & capabilities" />

        <div className="grid gap-16 md:grid-cols-2 md:gap-20">
          {/* Bio */}
          <motion.div
            variants={slideUp}
            initial="hidden"
            whileInView="visible"
            viewport={{ once: true, margin: "-100px" }}
            className="flex flex-col gap-6"
          >
            <p className="text-lg leading-relaxed text-gray-1 md:text-xl">
              I&apos;m a 2nd-year IT student at{" "}
              <span className="text-foreground">
                Vivekanand Education Society Institute of Technology
              </span>
              , Mumbai, with hands-on experience building and deploying
              production-level applications.
            </p>
            <p className="text-lg leading-relaxed text-gray-1 md:text-xl">
              Currently working as a{" "}
              <span className="text-accent">Full Stack Developer Intern</span>{" "}
              at Electrolyte Solutions, where I built NexScan — an AI-powered
              system that digitizes handwritten repair forms.
            </p>
            <p className="text-lg leading-relaxed text-gray-1 md:text-xl">
              I focus on clean architecture, real-world problem solving, and
              shipping code that actually works in production.
            </p>

            {/* Highlights */}
            <div className="mt-4 flex flex-col gap-3">
              <div className="flex items-center gap-3">
                <div className="h-1.5 w-1.5 rounded-full bg-accent" />
                <span className="text-sm text-gray-1">
                  140+ commits on production projects
                </span>
              </div>
              <div className="flex items-center gap-3">
                <div className="h-1.5 w-1.5 rounded-full bg-accent" />
                <span className="text-sm text-gray-1">
                  Open source contributor (Vercel CLI)
                </span>
              </div>
              <div className="flex items-center gap-3">
                <div className="h-1.5 w-1.5 rounded-full bg-accent" />
                <span className="text-sm text-gray-1">
                  SIH 2025 internal round cleared
                </span>
              </div>
              <div className="flex items-center gap-3">
                <div className="h-1.5 w-1.5 rounded-full bg-accent" />
                <span className="text-sm text-gray-1">CGPA: 8.82</span>
              </div>
            </div>
          </motion.div>

          {/* Skills */}
          <motion.div
            variants={staggerContainer}
            initial="hidden"
            whileInView="visible"
            viewport={{ once: true, margin: "-100px" }}
            className="flex flex-col gap-8"
          >
            {skills.map((category) => (
              <motion.div key={category.category} variants={staggerItem}>
                <h3 className="mb-3 text-xs font-medium uppercase tracking-widest text-gray-2">
                  {category.category}
                </h3>
                <div className="flex flex-wrap gap-2">
                  {category.items.map((skill) => (
                    <span
                      key={skill}
                      className="rounded-full border border-gray-3/50 bg-surface px-4 py-2 text-sm text-gray-1 transition-all duration-300 hover:border-accent/50 hover:text-foreground"
                    >
                      {skill}
                    </span>
                  ))}
                </div>
              </motion.div>
            ))}
          </motion.div>
        </div>
      </Container>
    </section>
  );
}
