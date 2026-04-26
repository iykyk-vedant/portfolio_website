"use client";

import { motion } from "framer-motion";
import Container from "@/app/components/ui/Container";
import Button from "@/app/components/ui/Button";
import { letterContainer, letterItem, fadeIn } from "@/app/lib/animations";

const firstName = "Vedant";
const lastName = "Gharat";

export default function Hero() {
  return (
    <section className="relative flex min-h-screen items-center overflow-hidden pt-20">
      {/* Subtle gradient orb */}
      <div className="pointer-events-none absolute left-1/2 top-1/3 h-[600px] w-[600px] -translate-x-1/2 -translate-y-1/2 rounded-full bg-accent/5 blur-[120px]" />

      <Container className="relative">
        <div className="flex flex-col gap-8">
          {/* Name */}
          <div className="overflow-hidden">
            <motion.h1
              variants={letterContainer}
              initial="hidden"
              animate="visible"
              className="text-6xl font-bold leading-[0.9] tracking-tighter md:text-8xl lg:text-9xl"
            >
              <span className="block">
                {firstName.split("").map((char, i) => (
                  <motion.span
                    key={`first-${i}`}
                    variants={letterItem}
                    className="inline-block"
                  >
                    {char}
                  </motion.span>
                ))}
              </span>
              <span className="block text-gradient mt-2">
                {lastName.split("").map((char, i) => (
                  <motion.span
                    key={`last-${i}`}
                    variants={letterItem}
                    className="inline-block"
                  >
                    {char}
                  </motion.span>
                ))}
              </span>
            </motion.h1>
          </div>

          {/* Tagline */}
          <motion.div
            variants={fadeIn}
            initial="hidden"
            animate="visible"
            transition={{ delay: 0.6 }}
            className="max-w-lg"
          >
            <p className="text-lg text-gray-1 leading-relaxed md:text-xl">
              Full Stack Developer building production-level applications
              with AI integration, clean architecture, and obsessive
              attention to detail.
            </p>
          </motion.div>

          {/* CTA */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.9, duration: 0.6 }}
            className="flex items-center gap-4"
          >
            <Button href="#projects">View Work</Button>
            <Button href="#contact" variant="secondary">
              Get in Touch
            </Button>
          </motion.div>

          {/* Scroll indicator */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 1.5 }}
            className="absolute bottom-12 left-6 hidden md:block md:left-16"
          >
            <motion.div
              animate={{ y: [0, 8, 0] }}
              transition={{ repeat: Infinity, duration: 2, ease: "easeInOut" }}
              className="flex flex-col items-center gap-2"
            >
              <span className="text-xs tracking-widest text-gray-2 uppercase">
                Scroll
              </span>
              <div className="h-8 w-px bg-gray-3" />
            </motion.div>
          </motion.div>
        </div>
      </Container>
    </section>
  );
}
