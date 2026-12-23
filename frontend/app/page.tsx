
"use client";

import { useState } from "react";
import {
  Sparkles,
  Gamepad2,
  Image,
  Video,
  Music,
  BookOpen,
  WandSparkles,
  Menu,
  Send
} from "lucide-react";

export default function Home() {
  const [prompt, setPrompt] = useState("");
  const [category, setCategory] = useState("game");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState("");

  const categories = [
    { id: "game", label: "Jeux vidéo", icon: Gamepad2 },
    { id: "image", label: "Images", icon: Image },
    { id: "video", label: "Vidéos", icon: Video },
    { id: "audio", label: "Musique", icon: Music },
    { id: "anime", label: "Animés", icon: Sparkles },
    { id: "manga", label: "Mangas", icon: BookOpen }
  ];

  async function generate() {
    if (!prompt.trim()) return;

    setLoading(true);
    setResult("");

    try {
      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000"}/generate`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            prompt,
            category,
            platform: "android",
            quality: "high"
          })
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Erreur de génération");
      }

      setResult(JSON.stringify(data, null, 2));
    } catch (error) {
      setResult(
        error instanceof Error
          ? error.message
          : "Impossible de contacter le serveur."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen">
      <header className="topbar">
        <div className="brand">
          <Sparkles />
          <span>GODFORGE <b>AI</b></span>
        </div>
        <span className="ultimate">ULTIMATE</span>
        <button className="menu-button" aria-label="Menu">
          <Menu />
        </button>
      </header>

      <section className="hero">
        <div className="hero-label">
          <Sparkles size={16} /> ARTIFICIAL INTELLIGENCE STUDIO
        </div>

        <h1>
          DONNE VIE À
          <br />
          <span>TON IMAGINATION</span>
        </h1>

        <p>
          Une seule intelligence artificielle pour créer tes univers,
          tes jeux vidéo, tes vidéos, tes images et tes histoires.
        </p>

        <div className="generator">
          <div className="generator-title">
            <WandSparkles />
            <span>TON ESPACE DE CRÉATION</span>
          </div>

          <div className="categories">
            {categories.map((item) => {
              const Icon = item.icon;

              return (
                <button
                  key={item.id}
                  className={
                    category === item.id
                      ? "category active"
                      : "category"
                  }
                  onClick={() => setCategory(item.id)}
                >
                  <Icon size={19} />
                  {item.label}
                </button>
              );
            })}
          </div>

          <textarea
            value={prompt}
            onChange={(event) => setPrompt(event.target.value)}
            placeholder="Décris ce que tu souhaites créer..."
            rows={5}
          />

          <button
            className="generate-button"
            onClick={generate}
            disabled={loading || !prompt.trim()}
          >
            {loading ? "Préparation..." : "LANCER LA CRÉATION"}
            <Send size={18} />
          </button>

          {result && (
            <pre className="result">
              {result}
            </pre>
          )}
        </div>
      </section>

      <footer>
        GODFORGE AI ULTIMATE — CREATE WITHOUT LIMITS
      </footer>
    </main>
  );
}
