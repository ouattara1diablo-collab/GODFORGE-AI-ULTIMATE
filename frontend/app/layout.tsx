
import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "GODFORGE AI ULTIMATE",
  description: "La plateforme ultime de création par intelligence artificielle."
};

export default function RootLayout({
  children
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="fr">
      <body>{children}</body>
    </html>
  );
}
