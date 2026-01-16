import React, { useState, useEffect } from "react";
import sound from '../audio/audio.mp3';
import "../css/ProjectSearch.css";

/**
 * Player component that plays audio, based on a given url.
 * currently hard-coded to play 1 audio file
 */ 
const useAudio = () => {
  const [audio] = useState(new Audio(sound));
  const [playing, setPlaying] = useState(false);
  const [, setMuted] = useState(true)

  const toggle = () => setPlaying(!playing);

  useEffect(() => {
      if (playing) {
        const playPromise = audio.play();
        if (playPromise !== undefined) {
          playPromise.then(() => setMuted(false)).catch(err => {
            console.info(err);
          });
        }
      } else {
        audio.pause();
      }
    },
    [playing]
  );
  useEffect(() => {
    audio.addEventListener('ended', () => setPlaying(false));
    return () => {
      audio.removeEventListener('ended', () => setPlaying(false));
    };
  }, []);

  return [playing, toggle];
};


const Player = ({ url }) => {
  const [playing, toggle] = useAudio(url);
  return (
    <div>
      <button className="aud-btn" onClick={toggle}>{playing ? "" : ""}</button>
    </div>
  );
};

export default Player;