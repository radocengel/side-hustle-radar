import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { Providers } from "./providers";

const inter = Inter({ subsets: ["latin", "latin-ext"] });

export const metadata: Metadata = {
  title: "Side Hustle Radar | Nájdi najlepší vedľajší príjem na Slovensku",
  description:
    "Data-driven platforma pre objavovanie najziskovejších príležitostí pre vedľajší príjem vo vašom regióne. Opportunity Score, Profit kalkulačka, Grant matcher.",
  keywords: [
    "vedľajší príjem",
    "side hustle",
    "živnosť",
    "podnikanie",
    "Slovensko",
    "granty",
    "príspevky",
  ],
  authors: [{ name: "Side Hustle Radar" }],
  openGraph: {
    title: "Side Hustle Radar",
    description: "Nájdi najlepší vedľajší príjem na Slovensku",
    type: "website",
    locale: "sk_SK",
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="sk">
      <body className={inter.className}>
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
