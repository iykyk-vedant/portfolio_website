"use client";

import { motion } from "framer-motion";
import { slideUp } from "@/app/lib/animations";

type SectionHeadingProps = {
  title: string;
  subtitle?: string;
  align?: "left" | "center";
};

export default function SectionHeading({
  title,
  subtitle,
  align = "left",
}: SectionHeadingProps) {
  return (
    <motion.div
      variants={slideUp}
      initial="hidden"
      whileInView="visible"
      viewport={{ once: true, margin: "-100px" }}
      className={`mb-16 md:mb-20 ${align === "center" ? "text-center" : ""}`}
    >
      <h2 className="text-4xl font-semibold tracking-tight md:text-6xl">
        {title}
      </h2>
      {subtitle && (
        <p className="mt-4 text-lg text-gray-1 md:text-xl">{subtitle}</p>
      )}
      <motion.div
        className="mt-6 h-px bg-gray-3"
        initial={{ scaleX: 0, originX: 0 }}
        whileInView={{ scaleX: 1 }}
        viewport={{ once: true }}
        transition={{ duration: 0.8, ease: [0.25, 0.46, 0.45, 0.94], delay: 0.3 }}
      />
    </motion.div>
  );
}
