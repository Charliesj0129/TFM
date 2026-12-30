// 旁白只讀作者準備好的音檔。無聲時不建 Audio，不下載音檔，也不請外部服務朗讀。
function narrator(button, notice) {
  let enabled = false, current, player, finished = true, timeout;
  const update = () => {
    button.setAttribute('aria-pressed', String(enabled));
    button.textContent = enabled ? '旁白開' : '旁白關';
  };
  function reset() {
    clearTimeout(timeout);
    current = null;
    finished = true;
    if (player) {
      player.onended = player.onerror = null;
      player.pause();
      player.removeAttribute('src');
      player.load();
      player = null;
    }
  }
  function failed(audio) {
    if (player !== audio) return;
    enabled = false;
    reset();
    update();
    notice.textContent = '旁白無法播放，已切回無聲。';
  }
  function start(clip, rate) {
    const audio = player = new Audio();
    const bundle = document.getElementById('voiceFiles');
    if (bundle) {
      bundle.clips ??= JSON.parse(bundle.textContent);
      audio.src = 'data:audio/mpeg;base64,' + bundle.clips[clip];
    } else {
      audio.src = 'voice/' + clip + '.mp3';
    }
    audio.onended = () => {
      if (player === audio) {
        clearTimeout(timeout);
        finished = true;
      }
    };
    audio.onerror = () => failed(audio);
    finished = false;
    resume(rate);
  }
  function resume(rate) {
    const audio = player;
    if (!audio || finished) return;
    if (rate) audio.playbackRate = rate;
    clearTimeout(timeout);
    timeout = setTimeout(() => failed(audio), 90000);
    audio.play().catch(error => {
      if (error.name !== 'AbortError') failed(audio);
    });
  }
  button.onclick = () => {
    enabled = !enabled;
    reset();
    notice.textContent = '';
    update();
  };
  update();
  return {
    reset, resume,
    pause() { clearTimeout(timeout); player?.pause(); },
    advance(c, t, next, rate) {
      // 交卷後仍有一小段畫面停在題目。此時才開聲音不能重播已經答過的題目。
      if (!enabled || !c || t>=c.until) return next;
      if (c !== current) {
        reset();
        current = c;
        if (c.meta?.clip) start(c.meta.clip, rate);
      }
      if (player && player.playbackRate !== rate) player.playbackRate = rate;
      // 只延長當下這一格。後續圖、答案、提問不能超前。靜默時間照原時間軸保留。
      if (finished) return next;
      // 即使作者要零留白，也只有 onended 之後才能越過下一句的邊界。
      const boundary = c.until - Math.max(.001,c.meta.breath);
      return Math.min(next, Math.max(t, boundary));
    }
  };
}
