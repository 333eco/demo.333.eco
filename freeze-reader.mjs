// Freezes what the reader's drawings (reader_boards.py, MA A858) show: real paper text from the published index, rendered by the corpus
// repo's own Markdown renderer, the live site's words, and the live stylesheet. Run once, 2026-12-24; a drawing is a dated record.
import { readFileSync, writeFileSync } from "node:fs";
import { mdToHtml } from "../corpus.333.eco/scripts/md-to-html.mjs";
import { WORDS } from "../corpus.333.eco/worker/site/words.mjs";
const index = JSON.parse(readFileSync("../corpus.333.eco/worker/public/corpus.json", "utf8")), get = (s) => index.documents.find((d) => d.slug === s);
const SHELF = { "defensive-publications": "research", essays: "essays", positions: "positions", "white-papers": "white-papers", letters: "letters", program: "program", about: "essays" };
// Each piece is cut by its own headings: [slug, first heading, heading it stops before].
const CUTS = {
  essay: ["how-to-change-the-world", null, "## 2 ·"], loop: ["how-to-change-the-world", "## 7 ·", "## 8 ·"], end: ["how-to-change-the-world", "## 9 ·", null],
  research: ["the-called-draw", null, "## Prior-Art"], wide: ["the-called-draw", "### 3.2 ·", "## 4 ·"], byline: ["the-founder", "## Read further", null], letter: ["first-letter-to-miss-aquarius", null, "## What I am"],
};
const cut = (text, from, to) => { const a = from ? text.indexOf("\n" + from) : 0, b = to ? text.indexOf("\n" + to, a + 1) : text.length; if (a < 0 || b < 0) throw new Error(`no such heading: ${from} / ${to}`); return text.slice(a, b).trim(); };
const meta = (d) => ({ slug: d.slug, shelf: SHELF[d.genre], title: d.title, subtitle: d.subtitle, authors: d.authors, date: d.date, status: d.status, licence: d.licence.id, sha256: d.provenance.sha256, doi: d.provenance.doi,
  home: (d.provenance.canonical_url.startsWith("http") ? "" : "https://") + d.provenance.canonical_url, heads: [...d.text.matchAll(/^(#{2,3}) (.+)$/gm)].map((m) => [m[1].length, m[2].replace(/[*_`]/g, "")]) });
const papers = {}, html = {};
for (const [k, [slug, from, to]] of Object.entries(CUTS)) { const d = get(slug); papers[slug] = meta(d); html[k] = { slug, html: mdToHtml(cut(d.text, from, to)) }; }
writeFileSync("reader-text.json", JSON.stringify({ index: index.package_version, papers, html, words: { en: WORDS.en, km: WORDS.km } }, null, 1));
writeFileSync("reader-live.css", readFileSync("../corpus.333.eco/worker/site/library.css", "utf8").replaceAll("url(/fonts/", "url(fonts/"));
for (const [k, v] of Object.entries(html)) console.log(k, v.html.length, "widest line", Math.max(0, ...(v.html.match(/<pre>[\s\S]*?<\/pre>/g) ?? []).flatMap((p) => p.split("\n").map((l) => l.length))), "tables", (v.html.match(/<table/g) ?? []).length);
