import React from "react";
import { Composition, registerRoot } from "remotion";
import { NativeSlide } from "./NativeSlide";

const defaults = { src: "placeholder.jpg", text: "Text", y: 0.2, pos: "50% 50%", dim: 0 };

const Root: React.FC = () => (
  <>
    <Composition id="Slide" component={NativeSlide} defaultProps={defaults} width={1080} height={1350} fps={30} durationInFrames={1} />
    <Composition id="Story" component={NativeSlide} defaultProps={defaults} width={1080} height={1920} fps={30} durationInFrames={1} />
  </>
);

registerRoot(Root);
