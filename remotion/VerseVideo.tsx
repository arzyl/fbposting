import React from "react";
import {AbsoluteFill, useCurrentFrame, Img, staticFile} from "remotion";
import {Html5Audio} from "remotion";

type Props = {
  input: string,
  background: string;
  music: string;
};

export const VerseVideo: React.FC<Props> = ({
  input,
  background,
  music,
}) => {
  const frame = useCurrentFrame();
  const [title, text] = input.split("|");
  const speed = 2.5;

  // ✍️ TOTAL CHARACTER PROGRESS
  const totalChars = Math.floor(frame / speed);

  // 🎯 SPLIT BETWEEN TITLE AND BODY
  const titleLength = title.length;

  let visibleTitle = "";
  let visibleText = "";

  if (totalChars <= titleLength) {
    // Typing TITLE first
    visibleTitle = title.slice(0, totalChars);
    visibleText = "";
  } else {
    // Then start typing BODY
    visibleTitle = title;
    const textChars = totalChars - titleLength;
    visibleText = text.slice(0, textChars);
  }

  return (
    <AbsoluteFill durationInFrames={750}>
      {/* 🖼️ Background */}
      <Img
        src={staticFile(background)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
        }}
      />
      {/* 🌑 Overlay */}
      <AbsoluteFill
        style={{
          backgroundColor: "rgba(0,0,0,0.5)",
        }}
      />
      {/* 🔊 Audio */}
      <Html5Audio src={staticFile(music)} />
      {/* ✍️ TEXT */}
      <AbsoluteFill
        style={{
          justifyContent: "center",
          alignItems: "center",
          padding: 40,
        }}
      >
        <div
          style={{
            color: "white",
            textAlign: "center",
            maxWidth: "80%",
          }}
        >
          {/* 📌 TITLE */}
          <div
            style={{
              fontSize: 48,
              fontWeight: "700",
              marginBottom: 20,
              color: "yellow",
              textShadow: `
                0px 2px 4px rgba(0,0,0,0.8),
                0px 8px 20px rgba(0,0,0,0.6)
              `,
            }}
          >
            {visibleTitle}
          </div>

          {/* 📖 BODY (NOW WITH TYPEWRITER) */}
          <div
            style={{
              fontSize: 50,
              fontWeight: "700",
              lineHeight: 1.3,
              textShadow: `
                0px 2px 4px rgba(0,0,0,0.8),
                0px 8px 20px rgba(0,0,0,0.6)
              `,
            }}
          >
            {visibleText}
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};