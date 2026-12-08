import React from "react";
import { Composition } from "remotion";
import { TravelReel, totalDuration } from "./TravelReel";
import { NativeReel, nativeDuration } from "./NativeReel";
import { reelSchema, nativeSchema, type ReelProps, type NativeProps } from "./schema";
import { VIDEO } from "./theme";

// Esempio di props per l'anteprima nello Studio: sostituire con i media reali in public/
const defaultProps: ReelProps = {
  hook: "Dreaming of Italy?",
  scenes: [
    { src: "placeholder.jpg", type: "image", location: "Venice", caption: "Sunrise, no crowds", seconds: 3 },
    { src: "placeholder.jpg", type: "image", location: "Tuscany", caption: "Slow mornings", seconds: 3 },
    { src: "placeholder.jpg", type: "image", location: "Amalfi", caption: "Sea, lemons, sun", seconds: 3 },
  ],
  outro: "Tell us your dream.",
  accent: "#C8693A",
  showRoute: true,
};

const nativeDefault: NativeProps = {
  clips: [1, 2, 3, 4, 5].map((i) => ({ src: "placeholder.jpg", start: 0, seconds: 1.2 + i * 0.3 })),
  texts: [],
  grain: 0.04,
};

export const RemotionRoot: React.FC = () => (
  <>
  <Composition
    id="TravelReel"
    component={TravelReel}
    schema={reelSchema}
    defaultProps={defaultProps}
    width={VIDEO.width}
    height={VIDEO.height}
    fps={VIDEO.fps}
    durationInFrames={totalDuration(defaultProps, VIDEO.fps)}
    calculateMetadata={({ props }: { props: ReelProps }) => ({
      durationInFrames: totalDuration(props, VIDEO.fps),
    })}
  />
  <Composition
    id="NativeReel"
    component={NativeReel}
    schema={nativeSchema}
    defaultProps={nativeDefault}
    width={VIDEO.width}
    height={VIDEO.height}
    fps={VIDEO.fps}
    durationInFrames={nativeDuration(nativeDefault, VIDEO.fps)}
    calculateMetadata={({ props }: { props: NativeProps }) => ({
      durationInFrames: nativeDuration(props, VIDEO.fps),
    })}
  />
  </>
);
