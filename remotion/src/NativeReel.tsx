import React from "react";
import { AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, staticFile, useVideoConfig } from "remotion";
import type { NativeProps } from "./schema";

// Stile "nativo": tagli netti, testo statico bianco con contorno sottile, nessun effetto.
// Vedi assets/stile_nativo.md. Nessuna animazione, nessuna transizione, nessun overlay grafico.
const FONT = '"Helvetica Neue", Helvetica, Arial, sans-serif';

const Grain: React.FC<{ amount: number }> = ({ amount }) => (
  <AbsoluteFill
    style={{
      opacity: amount,
      mixBlendMode: "overlay",
      backgroundImage:
        "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2'/></filter><rect width='200' height='200' filter='url(%23n)'/></svg>\")",
    }}
  />
);

export const nativeDuration = (props: NativeProps, fps: number) =>
  props.clips.reduce((a, c) => a + Math.round(c.seconds * fps), 0);

export const NativeReel: React.FC<NativeProps> = ({ clips, texts, grain, music }) => {
  const { fps, height, durationInFrames } = useVideoConfig();
  let acc = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {clips.map((c, i) => {
        const from = acc;
        const dur = Math.round(c.seconds * fps);
        acc += dur;
        return (
          <Sequence key={i} from={from} durationInFrames={dur}>
            <OffthreadVideo
              src={staticFile(c.src)}
              startFrom={Math.round(c.start * fps)}
              volume={c.volume}
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>
        );
      })}
      {grain > 0 ? <Grain amount={grain} /> : null}
      {music ? (
        <Audio
          src={staticFile(music.src)}
          startFrom={Math.round(music.start * fps)}
          volume={(f) => music.volume * interpolate(f, [durationInFrames - 24, durationInFrames - 1], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}
        />
      ) : null}
      {texts.map((t, i) => (
        <Sequence key={i} from={Math.round(t.from * fps)} durationInFrames={Math.max(1, Math.round((t.to - t.from) * fps))}>
          <div
            style={{
              position: "absolute",
              top: height * t.y,
              left: 0,
              right: 0,
              padding: "0 90px",
              textAlign: "center",
              fontFamily: FONT,
              fontWeight: 700,
              fontSize: 64,
              lineHeight: 1.18,
              color: "#fff",
              whiteSpace: "pre-line",
              WebkitTextStroke: "6px rgba(0,0,0,0.9)",
              paintOrder: "stroke fill",
            }}
          >
            {t.text}
          </div>
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
