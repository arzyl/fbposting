import { Composition } from "remotion";
import { VerseVideo } from "./VerseVideo";

const title = 'Genesis 1:1-3'

const sampleText = `Nang pasimula ay nilikha ng Diyos ang langit at ang lupa;
ang lupa ay walang hugis o anyo. Dilim ang bumabalot sa kalaliman at kumikilos ang Espiritu ng Diyos[b] sa ibabaw ng tubig.
Sinabi ng Diyos: “Magkaroon ng liwanag!” At nagkaroon nga.`;


const images = ["images/img1.jpg", "images/img2.jpg"];

const randomImage = images[Math.floor(Math.random() * images.length)];
const musicList = ["music/song1.mp3", "music/song2.mp3"];

const randomMusic =
    musicList[Math.floor(Math.random() * musicList.length)];

export const RemotionRoot = () => {
    return (
        <>
            <Composition
                id="VerseVideo"
                component={VerseVideo}
                durationInFrames={950}
                fps={30}
                width={1280}
                height={720}
                defaultProps={{
                    input: "Author | Verse",
                    background: randomImage,
                    music: randomMusic,
                }}
            />
        </>
    );
};