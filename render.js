const prompts = require("prompts");
const {execSync} = require("child_process");
const fs = require("fs");

(async () => {
  const response = await prompts([
    {
      type: "text",
      name: "title",
      message: "Enter title:",
    },
    {
      type: "text",
      name: "text",
      message: "Enter verse:",
    },
  ]);

  // ✅ Save to JSON file (SAFE for Remotion)
  const props = {
    input: `${response.title}|${response.text}`,
  };

  fs.writeFileSync("props.json", JSON.stringify(props));

  console.log("\nRendering video...\n");

  execSync(
    `npx remotion render remotion/index.ts VerseVideo ../../OutputVideo/video.mp4 --props=props.json`,
    {stdio: "inherit"}
  );
})();