// Sound rows: 1 square button that plays and pauses its <audio>.
// Playing: pause icon, label "Pause", elapsed time where the length was.
// No waveform, no progress bar, nothing moves.
document.querySelectorAll(".sound").forEach((row) => {
  const audio = row.querySelector("audio");
  const button = row.querySelector(".play");
  const time = row.querySelector(".sound-time");
  if (!audio || !button || !time) return;

  const length = time.textContent;
  const iconPlay = button.querySelector(".ic-play");
  const iconPause = button.querySelector(".ic-pause");

  const clock = (s) => {
    s = Math.floor(s);
    return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
  };

  const show = (playing) => {
    button.setAttribute("aria-label", playing ? "Pause" : "Play");
    // SVG elements have no .hidden property, so set the attribute
    iconPlay.toggleAttribute("hidden", playing);
    iconPause.toggleAttribute("hidden", !playing);
  };

  button.addEventListener("click", () => {
    if (audio.paused) {
      audio.play().catch(() => show(false));
    } else {
      audio.pause();
    }
  });

  audio.addEventListener("play", () => {
    show(true);
    time.textContent = clock(audio.currentTime);
  });
  audio.addEventListener("pause", () => show(false));
  audio.addEventListener("timeupdate", () => {
    if (audio.currentTime > 0) time.textContent = clock(audio.currentTime);
  });
  audio.addEventListener("ended", () => {
    show(false);
    audio.currentTime = 0;
    time.textContent = length;
  });
});
