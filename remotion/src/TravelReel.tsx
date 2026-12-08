import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  OffthreadVideo,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { TransitionSeries, linearTiming, type TransitionPresentation } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import type { ReelProps, Scene } from "./schema";
import { theme } from "./theme";

const TRANSITION_FRAMES = 8;

// ---------- Testo animato semplice ----------
const PopText: React.FC<{
  text: string;
  size?: number;
  delay?: number;
  weight?: number;
}> = ({ text, size = 84, delay = 0, weight = 800 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { damping: 14, stiffness: 140 } });
  const y = interpolate(s, [0, 1], [40, 0]);
  return (
    <div
      style={{
        fontFamily: theme.fontFamily,
        fontWeight: weight,
        fontSize: size,
        lineHeight: 1.1,
        color: theme.text,
        textAlign: "center",
        textShadow: theme.shadow,
        opacity: s,
        transform: `translateY(${y}px)`,
        padding: `0 ${theme.safe.side}px`,
      }}
    >
      {text}
    </div>
  );
};

// ---------- Singola scena con Ken Burns ----------
const SceneView: React.FC<{ scene: Scene; index: number; total: number; accent: string }> = ({
  scene,
  index,
  accent,
}) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const progress = frame / durationInFrames;
  // Direzione alternata dello zoom per dare varietà
  const scale = index % 2 === 0 ? 1.05 + progress * 0.1 : 1.15 - progress * 0.1;
  const media = scene.type === "video" ? (
    <OffthreadVideo
      src={staticFile(scene.src)}
      style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${scale})` }}
      muted
    />
  ) : (
    <Img
      src={staticFile(scene.src)}
      style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${scale})` }}
    />
  );

  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {media}
      {/* Gradiente per leggibilità del testo */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(to top, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 40%, rgba(0,0,0,0) 75%, rgba(0,0,0,0.25) 100%)",
        }}
      />
      {scene.location ? (
        <div style={{ position: "absolute", top: theme.safe.top + 24, width: "100%", display: "flex", justifyContent: "center" }}>
          <div
            style={{
              background: accent,
              color: "#fff",
              fontFamily: theme.fontFamily,
              fontWeight: 700,
              fontSize: 42,
              padding: "12px 34px",
              borderRadius: 999,
              letterSpacing: 1,
            }}
          >
            {scene.location}
          </div>
        </div>
      ) : null}
      {scene.caption ? (
        <div
          style={{
            position: "absolute",
            bottom: theme.safe.bottom + 40,
            width: "100%",
          }}
        >
          <PopText text={scene.caption} delay={6} />
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// ---------- Barra di percorso tra località (multi-regione) ----------
const RouteBar: React.FC<{ locations: string[]; accent: string; currentIndex: number }> = ({
  locations,
  accent,
  currentIndex,
}) => {
  if (locations.length < 2) return null;
  return (
    <div
      style={{
        position: "absolute",
        top: theme.safe.top - 70,
        width: "100%",
        display: "flex",
        justifyContent: "center",
        gap: 10,
      }}
    >
      {locations.map((_, i) => (
        <div
          key={i}
          style={{
            width: 70,
            height: 8,
            borderRadius: 4,
            background: i <= currentIndex ? accent : "rgba(255,255,255,0.35)",
          }}
        />
      ))}
    </div>
  );
};

const transitionFor = (i: number): TransitionPresentation<any> => {
  const kinds: TransitionPresentation<any>[] = [
    fade(),
    slide({ direction: "from-right" }),
    wipe({ direction: "from-left" }),
  ];
  return kinds[i % kinds.length];
};

export const TravelReel: React.FC<ReelProps> = ({ hook, scenes, outro, accent, showRoute, audio }) => {
  const { fps } = useVideoConfig();
  const frame = useCurrentFrame();
  const sceneFrames = scenes.map((s) => Math.round(s.seconds * fps));
  const hookFrames = Math.round(2 * fps);
  const outroFrames = outro ? Math.round(2.5 * fps) : 0;

  const locations = scenes.map((s) => s.location).filter(Boolean) as string[];
  // Indice della scena corrente (stima senza considerare le sovrapposizioni delle transizioni)
  let acc = hookFrames;
  let currentIndex = -1;
  for (let i = 0; i < sceneFrames.length; i++) {
    if (frame >= acc) currentIndex = i;
    acc += sceneFrames[i] - TRANSITION_FRAMES;
  }
  const locIndex = Math.max(
    0,
    locations.indexOf(scenes[Math.max(0, currentIndex)]?.location ?? ""),
  );

  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <TransitionSeries>
        {scenes.map((scene, i) => (
          <React.Fragment key={i}>
            <TransitionSeries.Sequence durationInFrames={sceneFrames[i] + (i === 0 ? 0 : 0)}>
              <SceneView scene={scene} index={i} total={scenes.length} accent={accent} />
            </TransitionSeries.Sequence>
            {i < scenes.length - 1 ? (
              <TransitionSeries.Transition
                presentation={transitionFor(i)}
                timing={linearTiming({ durationInFrames: TRANSITION_FRAMES })}
              />
            ) : null}
          </React.Fragment>
        ))}
      </TransitionSeries>

      {/* Hook sopra la prima scena nei primi 2 secondi */}
      {frame < hookFrames ? (
        <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
          <PopText text={hook} size={96} />
        </AbsoluteFill>
      ) : null}

      {showRoute ? <RouteBar locations={locations} accent={accent} currentIndex={locIndex} /> : null}

      {outro ? <Outro text={outro} accent={accent} totalFrames={sceneFrames.reduce((a, b) => a + b, 0) - TRANSITION_FRAMES * (scenes.length - 1)} outroFrames={outroFrames} /> : null}

      {audio ? <Audio src={staticFile(audio)} /> : null}
    </AbsoluteFill>
  );
};

const Outro: React.FC<{ text: string; accent: string; totalFrames: number; outroFrames: number }> = ({
  text,
  accent,
  totalFrames,
  outroFrames,
}) => {
  const frame = useCurrentFrame();
  const start = totalFrames - outroFrames;
  if (frame < start) return null;
  const local = frame - start;
  const bg = interpolate(local, [0, 10], [0, 0.45], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill
      style={{
        backgroundColor: `rgba(0,0,0,${bg})`,
        justifyContent: "flex-end",
        alignItems: "center",
        paddingBottom: theme.safe.bottom + 80,
      }}
    >
      <PopText text={text} size={78} />
      <div style={{ marginTop: 22, height: 6, width: 160, borderRadius: 3, background: accent }} />
    </AbsoluteFill>
  );
};

// Durata totale utile a Root.tsx per calculateMetadata
export const totalDuration = (props: ReelProps, fps: number) => {
  const scenes = props.scenes.reduce((a, s) => a + Math.round(s.seconds * fps), 0);
  return scenes - TRANSITION_FRAMES * (props.scenes.length - 1);
};
