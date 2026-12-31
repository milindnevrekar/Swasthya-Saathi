import { useEffect, useState } from "react";

const languages = [
  ["मराठी", "mr"], ["हिन्दी", "hi"], ["English", "en"], ["ગુજરાતી", "gu"],
  ["தமிழ்", "ta"], ["తెలుగు", "te"], ["বাংলা", "bn"], ["ಕನ್ನಡ", "kn"],
] as const;

type Health = { status: string; database: string };

export default function App() {
  const [health, setHealth] = useState<Health | null>(null);
  const [healthError, setHealthError] = useState(false);

  useEffect(() => {
    const base = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";
    fetch(`${base}/health`)
      .then((r) => {
        if (!r.ok) throw new Error("API unavailable");
        return r.json() as Promise<Health>;
      })
      .then(setHealth)
      .catch(() => setHealthError(true));
  }, []);

  return (
    <main className="shell">
      <header className="nav">
        <a className="brand" href="/" aria-label="Swasthya Saathi home">
          <span className="mark" aria-hidden="true">✚</span> Swasthya Saathi
        </a>
        <span className="preview">Foundation preview</span>
      </header>

      <section className="hero">
        <p className="eyebrow">PUBLIC HEALTH INFORMATION, MADE CLEARER</p>
        <h1>Understand information.<br /><em>Prepare with confidence.</em></h1>
        <p className="intro">
          A multilingual starting point for exploring approved health-scheme
          information and organising the next steps.
        </p>
        <div className="safety" role="status">
          <strong>Official scheme information is not loaded yet.</strong>
          <span>
            We will show scheme guidance only after organiser-approved sources
            have been added and checked. This preview does not determine eligibility.
          </span>
        </div>
      </section>

      <section className="languages">
        <div>
          <p className="eyebrow">MADE TO BE ACCESSIBLE</p>
          <h2>Choose your language</h2>
          <p className="sub">Initial language options planned for the project.</p>
        </div>
        <div className="language-grid">
          {languages.map(([name, code]) => (
            <button key={code} type="button" disabled className="language">
              <span>{name}</span><small>Coming soon</small>
            </button>
          ))}
        </div>
      </section>

      <section className="system">
        <div>
          <p className="eyebrow">DEVELOPMENT STATUS</p>
          <h2>System status</h2>
        </div>
        <div className="status-line">
          <span>API</span>
          <strong>{health ? "Connected" : healthError ? "Unavailable" : "Checking…"}</strong>
        </div>
        <div className="status-line">
          <span>Database</span>
          <strong>{health?.database ?? "Not verified"}</strong>
        </div>
      </section>

      <footer>
        <strong>Swasthya Saathi</strong>
        <span>Informational support only · Not a government service</span>
      </footer>
    </main>
  );
}
