"use client";

import { motion } from "framer-motion";
import Container from "@/app/components/ui/Container";
import { socials, email } from "@/app/data/socials";
import { slideUp, staggerContainer, staggerItem } from "@/app/lib/animations";

export default function Contact() {
  return (
    <section id="contact" className="py-20 md:py-32">
      <Container>
        <motion.div
          variants={slideUp}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-100px" }}
          className="flex flex-col items-center text-center"
        >
          {/* Overline */}
          <span className="mb-4 text-xs font-medium uppercase tracking-widest text-accent">
            Get in Touch
          </span>

          {/* Large CTA */}
          <h2 className="text-4xl font-semibold tracking-tight md:text-6xl lg:text-7xl">
            Let&apos;s build
            <br />
            <span className="text-gradient">something great</span>
          </h2>

          <p className="mt-6 max-w-md text-lg text-gray-1">
            Have a project in mind, an opportunity, or just want to say hi?
            I&apos;d love to hear from you.
          </p>

          {/* Email link */}
          <motion.a
            href={`mailto:${email}`}
            className="mt-10 inline-flex items-center gap-3 rounded-full border border-gray-3 bg-surface px-8 py-4 text-lg font-medium transition-all duration-300 hover:border-accent hover:text-accent"
            whileHover={{ scale: 1.03 }}
            whileTap={{ scale: 0.97 }}
          >
            <svg
              className="h-5 w-5"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
              strokeWidth={1.5}
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                d="M21.75 6.75v10.5a2.25 2.25 0 01-2.25 2.25h-15a2.25 2.25 0 01-2.25-2.25V6.75m19.5 0A2.25 2.25 0 0019.5 4.5h-15a2.25 2.25 0 00-2.25 2.25m19.5 0v.243a2.25 2.25 0 01-1.07 1.916l-7.5 4.615a2.25 2.25 0 01-2.36 0L3.32 8.91a2.25 2.25 0 01-1.07-1.916V6.75"
              />
            </svg>
            {email}
          </motion.a>

          {/* Social links */}
          <motion.div
            variants={staggerContainer}
            initial="hidden"
            whileInView="visible"
            viewport={{ once: true }}
            className="mt-12 flex items-center gap-8"
          >
            {socials.map((social) => (
              <motion.a
                key={social.name}
                href={social.url}
                target="_blank"
                rel="noopener noreferrer"
                variants={staggerItem}
                className="line-hover text-sm text-gray-1 transition-colors hover:text-accent"
              >
                {social.name}
              </motion.a>
            ))}
          </motion.div>
        </motion.div>
      </Container>
    </section>
  );
}
