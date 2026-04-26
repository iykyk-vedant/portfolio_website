"use client";

import { motion } from "framer-motion";
import Container from "@/app/components/ui/Container";
import { socials } from "@/app/data/socials";
import { fadeIn } from "@/app/lib/animations";

export default function Footer() {
  const year = new Date().getFullYear();

  return (
    <motion.footer
      variants={fadeIn}
      initial="hidden"
      whileInView="visible"
      viewport={{ once: true }}
      className="border-t border-gray-3/30 py-12"
    >
      <Container>
        <div className="flex flex-col items-center justify-between gap-6 md:flex-row">
          <p className="text-sm text-gray-2">
            © {year} Vedant Gharat. Built with passion.
          </p>
          <div className="flex items-center gap-6">
            {socials.map((social) => (
              <a
                key={social.name}
                href={social.url}
                target="_blank"
                rel="noopener noreferrer"
                className="line-hover text-sm text-gray-1 transition-colors hover:text-accent"
              >
                {social.name}
              </a>
            ))}
          </div>
        </div>
      </Container>
    </motion.footer>
  );
}
