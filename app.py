
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Royal Wedding Invitation",
    page_icon="🌹",
    layout="wide"
)

html_code = r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    background:
        radial-gradient(ellipse at center, #651322 0%, #300610 65%, #160207 100%);
    color: #f8e6bd;
    font-family: Georgia, serif;
    overflow-x: hidden;
}

.scene {
    min-height: 1000px;
    padding: 55px 15px;
    text-align: center;
    position: relative;
    overflow: hidden;
}

h1 {
    color: #e8c477;
    font-size: 34px;
    letter-spacing: 4px;
    text-shadow: 0 0 15px #d6a94c;
}

.subtitle {
    color: #e9cfa0;
    letter-spacing: 3px;
    font-size: 12px;
    margin-bottom: 55px;
}

/* Floating golden particles */
.particle {
    position: absolute;
    width: 4px;
    height: 4px;
    background: #f8d77d;
    border-radius: 50%;
    box-shadow: 0 0 9px 3px #d9a83d;
    pointer-events: none;
    animation: floatUp linear infinite;
    opacity: 0;
}

@keyframes floatUp {
    0% { transform: translateY(30px) scale(.4); opacity: 0; }
    20% { opacity: .9; }
    80% { opacity: .7; }
    100% { transform: translateY(-850px) scale(1.2); opacity: 0; }
}

/* Envelope */
.envelope-area {
    perspective: 1000px;
    margin: 25px auto 0;
    width: min(340px, 90vw);
    height: 220px;
    position: relative;
    cursor: pointer;
}

.envelope {
    position: absolute;
    inset: 0;
    background: linear-gradient(145deg, #9b263b, #5b0c20);
    border: 2px solid #d9b45f;
    border-radius: 5px;
    box-shadow: 0 15px 45px #100006aa;
    overflow: visible;
}

.envelope-front {
    position: absolute;
    inset: 0;
    background: linear-gradient(145deg, #8a1d32, #4c0919);
    clip-path: polygon(0 0, 50% 65%, 100% 0, 100% 100%, 0 100%);
    z-index: 3;
}

.flap {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 120px;
    background: linear-gradient(145deg, #b13b4d, #76152b);
    clip-path: polygon(0 0, 100% 0, 50% 100%);
    transform-origin: top center;
    transition: transform 1.5s ease-in-out;
    z-index: 5;
}

.seal {
    position: absolute;
    z-index: 7;
    top: 87px;
    left: 50%;
    transform: translateX(-50%);
    width: 53px;
    height: 53px;
    border-radius: 50%;
    background: radial-gradient(circle, #f5d58a, #a87525);
    color: #671024;
    border: 3px double #ffe6a8;
    display: grid;
    place-items: center;
    font-size: 23px;
    box-shadow: 0 0 18px #e8bd60aa;
    transition: opacity .5s;
}

.envelope.open .flap {
    transform: rotateX(180deg);
}

.envelope.open .seal {
    opacity: 0;
}

.envelope.open {
    animation: envelopeFade 1.4s forwards;
    animation-delay: 1.1s;
}

@keyframes envelopeFade {
    to { opacity: .12; transform: translateY(30px) scale(.94); }
}

.tap {
    margin-top: 25px;
    color: #f3d28a;
    letter-spacing: 2px;
    font-size: 12px;
    animation: glow 2s infinite alternate;
}

@keyframes glow {
    from { opacity: .55; }
    to { opacity: 1; text-shadow: 0 0 12px #f4cf75; }
}

/* Invitation card */
.invitation {
    position: relative;
    z-index: 10;
    width: min(570px, 94vw);
    margin: -20px auto 0;
    padding: 38px 25px;
    background:
        radial-gradient(circle at 50% 20%, #fff8e8, #f0dfbd 80%);
    color: #651326;
    border: 7px double #b58a3e;
    outline: 2px solid #e4c477;
    outline-offset: 5px;
    box-shadow: 0 20px 70px #090003aa;
    opacity: 0;
    transform: translateY(170px) scale(.82);
    transition: all 2.2s cubic-bezier(.2,.8,.2,1);
    pointer-events: none;
}

.invitation.show {
    opacity: 1;
    transform: translateY(0) scale(1);
    pointer-events: auto;
}

.rose {
    font-size: 39px;
    line-height: 1;
    color: #8e1831;
    text-shadow: 1px 2px 2px #c59a56;
}

.gold-line {
    height: 1px;
    width: 75%;
    margin: 18px auto;
    background: linear-gradient(to right, transparent, #a77a2d, transparent);
}

.invitation h2 {
    font-size: 35px;
    font-weight: normal;
    margin: 12px 0;
    color: #74152b;
}

.invitation h3 {
    font-size: 25px;
    font-weight: normal;
    margin: 12px 0;
}

.invitation p {
    font-size: 15px;
    line-height: 1.8;
}

.names {
    font-size: 29px !important;
    color: #8b2036;
    font-style: italic;
}

.details {
    margin-top: 25px;
    padding: 15px;
    border-top: 1px solid #c5a15e;
    border-bottom: 1px solid #c5a15e;
    line-height: 2;
    font-size: 14px;
}

.music-button {
    margin-top: 35px;
    background: transparent;
    color: #f5d58b;
    border: 1px solid #d8b56a;
    padding: 11px 22px;
    border-radius: 25px;
    font-family: Georgia, serif;
    cursor: pointer;
    letter-spacing: 1px;
}

.music-button:hover {
    background: #8b2638;
}

.footer {
    margin-top: 30px;
    color: #d8b66e;
    font-size: 12px;
    letter-spacing: 2px;
}

@media (max-width: 480px) {
    h1 { font-size: 25px; }
    .invitation { padding: 30px 15px; }
    .invitation h2 { font-size: 29px; }
}
</style>
</head>

<body>
<div class="scene" id="scene">

    <h1>THE WEDDING INVITATION</h1>
    <div class="subtitle">A CELEBRATION OF LOVE & FOREVER</div>

    <div class="envelope-area" id="envelopeArea" onclick="openEnvelope()">
        <div class="envelope" id="envelope">
            <div class="flap"></div>
            <div class="envelope-front"></div>
            <div class="seal">A</div>
        </div>
    </div>

    <div class="tap" id="tapText">✦ CLICK THE GOLDEN SEAL TO OPEN ✦</div>

    <div class="invitation" id="invitation">
        <div class="rose">❀ 🌹 ❀</div>
        <div class="gold-line"></div>

        <p>WITH THE BLESSINGS OF OUR FAMILIES</p>
        <p>WE REQUEST THE HONOUR OF YOUR PRESENCE</p>

        <h2>Wedding Ceremony</h2>
        <div class="rose">❦</div>

        <p class="names">Ayesha</p>
        <h3>&</h3>
        <p class="names">Ahmed</p>

        <div class="gold-line"></div>

        <p>JOIN US AS WE BEGIN OUR BEAUTIFUL JOURNEY TOGETHER</p>

        <div class="details">
            <strong>15 FEBRUARY 2027</strong><br>
            Royal Palace<br>
            Your presence will make our day special
        </div>

        <div class="rose" style="margin-top:25px;">🌹 ❀ 🌹</div>
        <p>WITH LOVE AND WARM REGARDS</p>
    </div>

    <button class="music-button" id="musicButton" onclick="toggleMusic()">
        ♫ PLAY BACKGROUND MELODY
    </button>

    <div class="footer">A MOMENT TO REMEMBER FOREVER</div>
</div>

<script>
/* Create floating golden particles */
const scene = document.getElementById("scene");

for (let i = 0; i < 45; i++) {
    const p = document.createElement("span");
    p.className = "particle";
    p.style.left = Math.random() * 100 + "%";
    p.style.top = (40 + Math.random() * 70) + "%";
    p.style.animationDuration = (5 + Math.random() * 9) + "s";
    p.style.animationDelay = (Math.random() * 8) + "s";
    scene.appendChild(p);
}

/* Envelope opening */
let opened = false;

function openEnvelope() {
    if (opened) return;
    opened = true;

    document.getElementById("envelope").classList.add("open");
    document.getElementById("tapText").style.opacity = "0";

    setTimeout(() => {
        document.getElementById("invitation").classList.add("show");
    }, 1500);

    startMusic();
}

/* Original gentle chime melody using browser audio */
let audioContext = null;
let melodyTimer = null;
let noteIndex = 0;
let musicOn = false;

const notes = [
    523.25, 659.25, 783.99, 659.25,
    587.33, 698.46, 880.00, 698.46,
    523.25, 659.25, 783.99, 1046.50
];

function playNote(freq) {
    if (!audioContext || !musicOn) return;

    const oscillator = audioContext.createOscillator();
    const gain = audioContext.createGain();

    oscillator.type = "sine";
    oscillator.frequency.value = freq;

    gain.gain.setValueAtTime(0.0001, audioContext.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.055, audioContext.currentTime + 0.12);
    gain.gain.exponentialRampToValueAtTime(0.0001, audioContext.currentTime + 1.3);

    oscillator.connect(gain);
    gain.connect(audioContext.destination);

    oscillator.start();
    oscillator.stop(audioContext.currentTime + 1.35);
}

function startMusic() {
    if (musicOn) return;

    audioContext = audioContext || new (window.AudioContext || window.webkitAudioContext)();
    audioContext.resume();

    musicOn = true;
    playNote(notes[noteIndex]);

    melodyTimer = setInterval(() => {
        if (!musicOn) return;
        noteIndex = (noteIndex + 1) % notes.length;
        playNote(notes[noteIndex]);
    }, 650);

    document.getElementById("musicButton").innerText = "♫ PAUSE BACKGROUND MELODY";
}

function stopMusic() {
    musicOn = false;
    if (melodyTimer) clearInterval(melodyTimer);
    melodyTimer = null;
    document.getElementById("musicButton").innerText = "♫ PLAY BACKGROUND MELODY";
}

function toggleMusic() {
    if (musicOn) {
        stopMusic();
    } else {
        startMusic();
    }
}
</script>
</body>
</html>
"""

components.html(html_code, height=1100, scrolling=True)
