import { Composition } from 'remotion';
import { ShortsComposition } from './ShortsComposition';

export const Root = () => {
  return (
    <Composition
      id="ShortsComposition"
      component={ShortsComposition}
      durationInFrames={450} // 15 seconds default @ 30fps
      fps={30}
      width={1080}
      height={1920}
      defaultProps={{
        title: "Mastering Two Pointers in DSA",
        captions: [
          { word: "Mastering", start: 0, end: 1 },
          { word: "Two", start: 1, end: 1.5 },
          { word: "Pointers", start: 1.5, end: 2.2 },
          { word: "in", start: 2.2, end: 2.5 },
          { word: "DSA", start: 2.5, end: 3.5 },
        ]
      }}
    />
  );
};
