import React from "react";
import { AbsoluteFill, Img, staticFile, useVideoConfig } from "remotion";

// Immagine fissa (carosello o storia) con lo stesso testo "nativo" di NativeReel.
export type SlideProps = { src: string; text: string; y: number; pos: string; dim: number };

export const NativeSlide: React.FC<SlideProps> = ({ src, text, y, pos, dim }) => {
  const { height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: pos, filter: `brightness(${1 - dim})` }} />
      <div
        style={{
          position: "absolute", top: height * y, left: 0, right: 0, padding: "0 90px", textAlign: "center",
          fontFamily: '"Helvetica Neue", Helvetica, Arial, sans-serif', fontWeight: 700, fontSize: 64, lineHeight: 1.18,
          color: "#fff", whiteSpace: "pre-line", WebkitTextStroke: "6px rgba(0,0,0,0.9)", paintOrder: "stroke fill",
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};
