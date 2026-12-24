// Velocidade do vídeo
const bgVideo = document.getElementById('bg-video');
if (bgVideo) {
  bgVideo.playbackRate = 0.65;
}

// Parallax 2.5D com o movimento do mouse
const bgLayer = document.getElementById('bg-layer');
document.addEventListener('mousemove', (e) => {
  const x = (e.clientX / window.innerWidth - 0.5) * -22;
  const y = (e.clientY / window.innerHeight - 0.5) * -14;
  if (bgLayer) {
    bgLayer.style.transform = `translate3d(${x}px, ${y}px, 0)`;
  }
});

// Sistema de Brasas / Faíscas em Canvas
const canvas = document.getElementById('embers-canvas');
const ctx = canvas.getContext('2d');
let embers = [];

function resize() {
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
}
window.addEventListener('resize', resize);
resize();

class Ember {
  constructor() {
    this.reset();
  }
  reset() {
    this.x = canvas.width * (0.38 + Math.random() * 0.24);
    this.y = canvas.height * (0.55 + Math.random() * 0.15);
    this.size = Math.random() * 2.6 + 0.8;
    this.speedY = -(Math.random() * 1.4 + 0.5);
    this.speedX = (Math.random() - 0.5) * 0.8;
    this.alpha = Math.random() * 0.8 + 0.2;
    this.decay = Math.random() * 0.005 + 0.003;
  }
  update() {
    this.x += this.speedX + Math.sin(this.y * 0.02) * 0.3;
    this.y += this.speedY;
    this.alpha -= this.decay;
    if (this.alpha <= 0 || this.y < 0) this.reset();
  }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.max(this.alpha, 0);
    ctx.fillStyle = '#ff9d2e';
    ctx.shadowBlur = 10;
    ctx.shadowColor = '#ff5500';
    ctx.beginPath();
    ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }
}

for (let i = 0; i < 60; i++) {
  embers.push(new Ember());
}

function animate() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  embers.forEach((ember) => {
    ember.update();
    ember.draw();
  });
  requestAnimationFrame(animate);
}
animate();

// Navegação Point & Click (Subtelas mantendo o áudio contínuo)
const subscreen = document.getElementById('subscreen');
const subscreenImg = document.getElementById('subscreen-img');
const backBtn = document.getElementById('back-btn');

document.querySelectorAll('.hotspot').forEach((spot) => {
  spot.addEventListener('click', () => {
    const targetBg = spot.dataset.bg;
    if (targetBg) {
      subscreenImg.src = targetBg;
      subscreen.classList.add('active');
    }
  });
});

if (backBtn) {
  backBtn.addEventListener('click', () => {
    subscreen.classList.remove('active');
  });
}

// Sistema de Áudio Ambiente
let audioCtx = null;
const audioBtn = document.getElementById('audio-toggle');
let isMuted = audioBtn ? audioBtn.dataset.somAtivo !== 'true' : true;
const hammerSrc = audioBtn ? audioBtn.dataset.hammerSrc : '';
const quenchingSrc = audioBtn ? audioBtn.dataset.quenchingSrc : '';
const somUrl = audioBtn ? audioBtn.dataset.somUrl : '';
const csrfToken = audioBtn ? audioBtn.dataset.csrfToken : '';

function createNoiseBuffer(ctx, seconds = 2) {
  const bufferSize = ctx.sampleRate * seconds;
  const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
  const data = buffer.getChannelData(0);
  for (let i = 0; i < bufferSize; i++) {
    data[i] = Math.random() * 2 - 1;
  }
  return buffer;
}

function startFireSound(ctx, masterGain) {
  const noise = ctx.createBufferSource();
  noise.buffer = createNoiseBuffer(ctx, 3);
  noise.loop = true;

  const filter = ctx.createBiquadFilter();
  filter.type = 'lowpass';
  filter.frequency.value = 380;

  const fireGain = ctx.createGain();
  fireGain.gain.value = 0.25;

  noise.connect(filter);
  filter.connect(fireGain);
  fireGain.connect(masterGain);
  noise.start();
}

function playHammerBurst() {
  if (isMuted) return;
  const count = Math.floor(Math.random() * 5) + 1;
  for (let i = 0; i < count; i++) {
    setTimeout(() => {
      if (isMuted) return;
      const sfx = new Audio(hammerSrc);
      sfx.volume = 0.7;
      sfx.play().catch(() => {});
    }, i * 750);
  }
}

function playQuenching() {
  if (isMuted) return;
  const sfx = new Audio(quenchingSrc);
  sfx.volume = 0.65;
  sfx.play().catch(() => {});
}

function initAudioEngine() {
  if (!audioCtx) {
    audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    const masterGain = audioCtx.createGain();
    masterGain.gain.value = 0.8;
    masterGain.connect(audioCtx.destination);

    startFireSound(audioCtx, masterGain);
    setInterval(playHammerBurst, 15000);
    setInterval(playQuenching, 30000);
  }
}

function salvarPreferenciaSom(ativo) {
  if (!somUrl) return;
  fetch(somUrl, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': csrfToken,
    },
    body: JSON.stringify({ ativo }),
  }).catch(() => {});
}

function atualizarEstadoAudio() {
  if (!audioBtn) return;
  if (isMuted) {
    if (audioCtx) audioCtx.suspend();
    audioBtn.textContent = '🔇';
  } else {
    initAudioEngine();
    audioCtx.resume().catch(() => {});
    audioBtn.textContent = '🔊';
  }
}

function toggleAudio() {
  isMuted = !isMuted;
  atualizarEstadoAudio();
  salvarPreferenciaSom(!isMuted);
}

if (audioBtn) {
  if (!isMuted) {
    atualizarEstadoAudio();
    const desbloquearAutoplay = () => {
      if (!isMuted && audioCtx && audioCtx.state === 'suspended') {
        audioCtx.resume().catch(() => {});
      }
    };
    document.addEventListener('pointerdown', desbloquearAutoplay, { once: true });
    document.addEventListener('keydown', desbloquearAutoplay, { once: true });
  }

  audioBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    toggleAudio();
  });
}
