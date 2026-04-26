import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";
import Navbar from "@/app/components/layout/Navbar";
import Footer from "@/app/components/layout/Footer";
import SmoothScroll from "@/app/components/layout/SmoothScroll";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "Vedant Gharat — Full Stack Developer",
  description:
    "Portfolio of Vedant Gharat — Full Stack Developer building production-level applications with AI integration, clean architecture, and attention to detail.",
  keywords: [
    "Vedant Gharat",
    "Full Stack Developer",
    "Portfolio",
    "Next.js",
    "React",
    "TypeScript",
    "AI",
  ],
  authors: [{ name: "Vedant Gharat" }],
  openGraph: {
    title: "Vedant Gharat — Full Stack Developer",
    description:
      "Full Stack Developer building production-level applications with AI integration and clean architecture.",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${geistSans.variable} ${geistMono.variable} antialiased`}
    >
      <body className="min-h-screen">
        <SmoothScroll>
          <Navbar />
          <main className="flex-1">{children}</main>
          <Footer />
          <div className="noise-overlay" />
        </SmoothScroll>
      </body>
    </html>
  );
}
