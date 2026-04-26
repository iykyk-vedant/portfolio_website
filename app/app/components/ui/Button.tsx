"use client";

import Link from "next/link";
import { motion } from "framer-motion";

type ButtonProps = {
  children: React.ReactNode;
  href?: string;
  variant?: "primary" | "secondary";
  external?: boolean;
  onClick?: () => void;
  className?: string;
};

export default function Button({
  children,
  href,
  variant = "primary",
  external = false,
  onClick,
  className = "",
}: ButtonProps) {
  const baseClasses =
    "inline-flex items-center gap-2 rounded-full px-6 py-3 text-sm font-medium transition-all duration-300 cursor-pointer";

  const variants = {
    primary:
      "bg-foreground text-background hover:bg-accent hover:text-foreground",
    secondary:
      "border border-gray-3 text-foreground hover:border-accent hover:text-accent",
  };

  const classes = `${baseClasses} ${variants[variant]} ${className}`;

  const content = (
    <motion.span
      className={classes}
      whileHover={{ scale: 1.03 }}
      whileTap={{ scale: 0.97 }}
    >
      {children}
    </motion.span>
  );

  if (href && external) {
    return (
      <a href={href} target="_blank" rel="noopener noreferrer">
        {content}
      </a>
    );
  }

  if (href) {
    return <Link href={href}>{content}</Link>;
  }

  return <button onClick={onClick}>{content}</button>;
}
