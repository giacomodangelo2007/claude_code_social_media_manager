import { z } from "zod";

export const sceneSchema = z.object({
  // Percorso relativo a remotion/public/ (es. "venezia_alba.mp4")
  src: z.string(),
  type: z.enum(["video", "image"]),
  // Testo semplice e breve (3-7 parole)
  caption: z.string().optional(),
  // Nome del luogo: appare come location tag (es. "Venice")
  location: z.string().optional(),
  seconds: z.number().min(1).max(8),
});

export const reelSchema = z.object({
  hook: z.string(),
  scenes: z.array(sceneSchema).min(1),
  outro: z.string().optional(),
  accent: z.string().default("#C8693A"),
  // Mostra la linea di tragitto tra le località (viaggi multi-regione)
  showRoute: z.boolean().default(true),
  // Traccia audio opzionale in public/ (solo se ha licenza commerciale)
  audio: z.string().optional(),
});

export type Scene = z.infer<typeof sceneSchema>;
export type ReelProps = z.infer<typeof reelSchema>;

// ---------- NativeReel (stile nativo, vedi assets/stile_nativo.md) ----------
export const nativeClipSchema = z.object({
  src: z.string(), // in remotion/public/
  start: z.number().min(0).default(0), // secondo di partenza nella clip sorgente
  seconds: z.number().min(0.8).max(3.6),
  volume: z.number().min(0).max(1).default(0.9), // audio originale della clip (ambiente reale)
});
export const nativeTextSchema = z.object({
  text: z.string(),
  from: z.number().min(0),
  to: z.number(),
  y: z.number().min(0.2).max(0.6).default(0.34), // frazione dell'altezza
});
export const nativeSchema = z.object({
  clips: z.array(nativeClipSchema).min(5),
  texts: z.array(nativeTextSchema).max(2).default([]),
  grain: z.number().min(0).max(0.1).default(0.04),
  // Musica con licenza commerciale incorporata (anteprima/versione base). La si può sostituire in app.
  music: z.object({ src: z.string(), start: z.number().min(0).default(0), volume: z.number().min(0).max(1).default(0.8) }).optional(),
});
export type NativeProps = z.infer<typeof nativeSchema>;
