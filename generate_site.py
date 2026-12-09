import json
import os

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_BASE_DIR, 'ateky_workbook_data.json'), 'r', encoding='utf-8') as f:
    wb_data = json.load(f)

data_json = json.dumps(wb_data, ensure_ascii=False)

html_template = r'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="icon" type="image/png" href="data:image/png;base64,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">
  <title>Ateky Internet — Gente e Gestão • Indicadores Gerais &amp; Réguas 2026</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://unpkg.com/lucide@latest"></script>
  <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.3/dist/confetti.browser.min.js"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: { sans: ['"Plus Jakarta Sans"', 'sans-serif'] },
          colors: {
            brand: { 50: '#f0f9ff', 100: '#e0f2fe', 200: '#bae6fd', 500: '#0ea5e9', 600: '#0284c7', 700: '#0369a1' }
          }
        }
      }
    }
  </script>
  <style>
    body {
      background-color: #F8FAFC;
      background-image:
        radial-gradient(at 10% 10%, rgba(2, 132, 199, 0.05) 0px, transparent 40%),
        radial-gradient(at 90% 20%, rgba(99, 102, 241, 0.04) 0px, transparent 40%),
        radial-gradient(at 50% 90%, rgba(16, 185, 129, 0.04) 0px, transparent 40%);
      background-attachment: fixed;
    }
    .app-card {
      background: #FFFFFF;
      border: 1px solid #E2E8F0;
      box-shadow: 0 1px 3px rgba(0,0,0,0.02), 0 4px 12px -2px rgba(15,23,42,0.04);
      transition: all 0.22s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .app-card:hover {
      border-color: #BAE6FD;
      transform: translateY(-2px);
      box-shadow: 0 12px 24px -6px rgba(2, 132, 199, 0.08), 0 4px 8px -2px rgba(15, 23, 42, 0.03);
    }
    @keyframes pulseGlow {
      0%, 100% { box-shadow: 0 0 25px rgba(234, 179, 8, 0.35); transform: scale(1); }
      50% { box-shadow: 0 0 45px rgba(234, 179, 8, 0.7); transform: scale(1.015); }
    }
    .winner-glow { animation: pulseGlow 2.4s infinite ease-in-out; }
    @keyframes mascotFloat {
      0%, 100% { transform: translateY(0px) rotate(0deg); }
      50% { transform: translateY(-10px) rotate(-1.2deg); }
    }
    @keyframes mascotShadow {
      0%, 100% { transform: scale(1); opacity: 0.55; }
      50% { transform: scale(0.84); opacity: 0.28; }
    }
    .mascot-float {
      animation: mascotFloat 3.6s ease-in-out infinite;
      filter: drop-shadow(0 10px 16px rgba(15, 23, 42, 0.12));
    }
    .mascot-ground-shadow {
      animation: mascotShadow 3.6s ease-in-out infinite;
    }
    .no-scrollbar::-webkit-scrollbar { display: none; }
    .no-scrollbar { -ms-overflow-style: none; scrollbar-width: none; }
    html, body, * {
      scrollbar-width: none;
      -ms-overflow-style: none;
    }
    html::-webkit-scrollbar, body::-webkit-scrollbar, *::-webkit-scrollbar {
      display: none;
      width: 0;
      height: 0;
    }
    @keyframes mascotFloat {
      0%, 100% { transform: translateY(0px) rotate(0deg); }
      50% { transform: translateY(-10px) rotate(-1.2deg); }
    }
    @keyframes mascotShadow {
      0%, 100% { transform: scale(1); opacity: 0.55; }
      50% { transform: scale(0.84); opacity: 0.28; }
    }
    .mascot-float {
      animation: mascotFloat 3.6s ease-in-out infinite;
      filter: drop-shadow(0 10px 16px rgba(15, 23, 42, 0.12));
    }
    .mascot-ground-shadow {
      animation: mascotShadow 3.6s ease-in-out infinite;
    }
    .no-scrollbar::-webkit-scrollbar { display: none; }
    .no-scrollbar { -ms-overflow-style: none; scrollbar-width: none; }
    html, body, * {
      scrollbar-width: none;
      -ms-overflow-style: none;
    }
    html::-webkit-scrollbar, body::-webkit-scrollbar, *::-webkit-scrollbar {
      display: none;
      width: 0;
      height: 0;
    }
    #netflixProfileScreen {
      background-color: #000000;
      position: fixed;
      inset: 0;
      overflow-y: auto;
      overflow-x: hidden;
    }
    .fluid-wave-bg {
      position: absolute;
      inset: 0;
      pointer-events: none;
      overflow: hidden;
      z-index: 0;
    }
    .fluid-wave-layer-center {
      position: absolute;
      top: 18%;
      left: -20%;
      width: 145%;
      height: 65%;
      background:
        radial-gradient(ellipse 65% 42% at 28% 52%, rgba(147, 51, 234, 0.72) 0%, rgba(126, 34, 206, 0.36) 42%, transparent 72%),
        radial-gradient(ellipse 70% 45% at 72% 48%, rgba(168, 85, 247, 0.65) 0%, rgba(107, 33, 168, 0.30) 45%, transparent 75%);
      opacity: 0.75;
      filter: blur(42px);
      mix-blend-mode: screen;
      animation: fluidWaveFlowCenter 14s ease-in-out infinite alternate;
    }
    .fluid-wave-layer-glow {
      position: absolute;
      top: 10%;
      left: -15%;
      width: 140%;
      height: 75%;
      background: radial-gradient(ellipse 80% 45% at 50% 50%, rgba(139, 92, 246, 0.45) 0%, rgba(88, 28, 135, 0.25) 50%, transparent 78%);
      opacity: 0.6;
      filter: blur(60px);
      mix-blend-mode: screen;
      animation: fluidWaveFlowGlow 19s ease-in-out infinite alternate;
    }
    .fluid-wave-layer-bottom {
      position: absolute;
      bottom: -8%;
      right: -15%;
      width: 135%;
      height: 55%;
      background: radial-gradient(ellipse 65% 40% at 60% 60%, rgba(126, 34, 206, 0.52) 0%, rgba(76, 29, 149, 0.22) 52%, transparent 75%);
      opacity: 0.55;
      filter: blur(48px);
      mix-blend-mode: screen;
      animation: fluidWaveFlowBottom 17s ease-in-out infinite alternate;
    }
    @keyframes fluidWaveFlowCenter {
      0%   { transform: translateX(-4%) translateY(0) scaleY(1); opacity: 0.62; }
      50%  { transform: translateX(5%) translateY(-14px) scaleY(1.08); opacity: 0.80; }
      100% { transform: translateX(-4%) translateY(0) scaleY(1); opacity: 0.62; }
    }
    @keyframes fluidWaveFlowGlow {
      0%   { transform: translateX(3%) translateY(-10px) scale(1); opacity: 0.45; }
      50%  { transform: translateX(-4%) translateY(15px) scale(1.05); opacity: 0.62; }
      100% { transform: translateX(3%) translateY(-10px) scale(1); opacity: 0.45; }
    }
    @keyframes fluidWaveFlowBottom {
      0%   { transform: translateX(2%) translateY(0); opacity: 0.35; }
      50%  { transform: translateX(-4%) translateY(-12px); opacity: 0.52; }
      100% { transform: translateX(2%) translateY(0); opacity: 0.35; }
    }
    @keyframes subtleFloat1 { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-5px); } }
    @keyframes subtleFloat2 { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-6px); } }
    @keyframes subtleFloat3 { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-4px); } }
    @keyframes subtleFloat4 { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-6px); } }
    .float-avatar-1 { animation: subtleFloat1 4.5s ease-in-out infinite; }
    .float-avatar-2 { animation: subtleFloat2 5.1s ease-in-out infinite 0.7s; }
    .float-avatar-3 { animation: subtleFloat3 4.7s ease-in-out infinite 1.4s; }
    .float-avatar-4 { animation: subtleFloat4 5.3s ease-in-out infinite 2.1s; }
    .disney-circle {
      position: relative;
      border-radius: 9999px;
      overflow: hidden;
      border: 1.5px solid rgba(255, 255, 255, 0.14);
      box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.9);
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .disney-circle::before {
      content: '';
      position: absolute;
      top: -60%;
      left: -130%;
      width: 70%;
      height: 220%;
      background: linear-gradient(115deg, transparent 0%, rgba(255,255,255,0.03) 20%, rgba(255,255,255,0.45) 50%, rgba(255,255,255,0.1) 70%, transparent 100%);
      transform: rotate(25deg);
      transition: transform 0.75s cubic-bezier(0.16, 1, 0.3, 1);
      pointer-events: none;
      z-index: 10;
    }
    .group:hover .disney-circle::before { transform: rotate(25deg) translate(280%, -20%); }
    .group:hover .disney-circle {
      transform: scale(1.06);
      border-color: rgba(255, 255, 255, 0.92);
      box-shadow: 0 15px 30px -5px rgba(0, 0, 0, 0.95), 0 0 14px rgba(255, 255, 255, 0.25);
    }
    .group:hover .edit-pencil-btn { opacity: 1 !important; }
    .sector-tab-scroll::-webkit-scrollbar { height: 6px; }
    .sector-tab-scroll::-webkit-scrollbar-track { background: #f1f5f9; border-radius: 999px; }
    .sector-tab-scroll::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 999px; }
    .grid-input {
      width: 88px;
      text-align: right;
      padding: 4px 6px;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      background: #fff;
    }
    .grid-input:focus {
      outline: none;
      border-color: #0284c7;
      box-shadow: 0 0 0 2px rgba(2, 132, 199, 0.15);
    }
    #cinemaIntroOverlay {
      position: fixed;
      inset: 0;
      z-index: 100020;
      background: #000;
      overflow: hidden;
      transform: translateY(100%);
      opacity: 0;
      transition: transform 0.62s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.3s ease;
      will-change: transform, opacity;
    }
    #cinemaIntroOverlay.cinema-slid-in {
      transform: translateY(0) !important;
      opacity: 1 !important;
    }
    #cinemaVideo {
      width: 100vw !important;
      height: 100vh !important;
      object-fit: cover !important;
      object-position: center !important;
      display: block !important;
    }
    .cinema-video-iris-close {
      animation: cinemaIrisClosing 0.75s cubic-bezier(0.77, 0, 0.175, 1) forwards;
    }
    @keyframes cinemaIrisClosing {
      0% { clip-path: circle(120% at 50% 55%); filter: brightness(1) contrast(1); }
      35% { filter: brightness(1.25) contrast(1.1) drop-shadow(0 0 30px rgba(251, 191, 36, 0.6)); }
      75% { clip-path: circle(16% at 50% 55%); filter: brightness(1.2) contrast(1.2) blur(1px); }
      100% { clip-path: circle(0% at 50% 55%); filter: brightness(0) blur(4px); }
    }
    #cinemaPanelLeft, #cinemaPanelRight {
      will-change: transform;
      transition: transform 0.65s cubic-bezier(0.77, 0, 0.175, 1);
    }
  </style>
</head>
<body class="text-slate-800 antialiased">

  <!-- CINEMA EXPERIENCE INTRO: FULLSCREEN & SLIDE-IN -->
  <div id="cinemaIntroOverlay" class="hidden fixed inset-0 z-[100020] bg-black overflow-hidden select-none">
    <video id="cinemaVideo" src="avatar.mp4" playsinline preload="auto" class="w-full h-full object-cover fixed inset-0 z-10"></video>
    <div class="absolute inset-0 pointer-events-none z-20 bg-gradient-to-t from-black/50 via-transparent to-black/30"></div>
    <div class="absolute top-5 left-6 z-30 flex items-center gap-2.5 opacity-85 pointer-events-none px-3.5 py-1.5 rounded-full bg-black/50 border border-white/10 backdrop-blur-md">
      <div class="w-2 h-2 rounded-full bg-amber-400 animate-ping"></div>
      <span class="text-[11px] sm:text-xs font-mono tracking-widest uppercase text-amber-300 font-bold">Ateky • Gente e Gestão</span>
    </div>
    <button type="button" onclick="skipCinemaIntro(event)" class="absolute bottom-6 right-6 sm:bottom-8 sm:right-8 z-30 px-4 py-2.5 rounded-xl bg-black/60 hover:bg-black/90 border border-white/25 hover:border-amber-400 text-white font-semibold text-xs sm:text-sm backdrop-blur-md transition-all duration-200 flex items-center gap-2.5 shadow-2xl hover:scale-105 active:scale-95 cursor-pointer">
      <span>Pular Intro</span>
      <kbd class="text-[10px] px-1.5 py-0.5 rounded bg-white/15 text-amber-300 font-mono border border-white/20">Esc</kbd>
      <svg class="w-4 h-4 text-amber-400" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><polygon points="5 4 15 12 5 20 5 4"></polygon><line x1="19" y1="5" x2="19" y2="19"></line></svg>
    </button>
  </div>

  <!-- TRANSIÇÃO: CORTINAS FECHANDO NO MEIO PARA REVELAR O DASHBOARD -->
  <div id="cinemaCenterTransition" class="hidden pointer-events-none fixed inset-0 z-[100030] overflow-hidden select-none">
    <div id="cinemaPanelLeft" class="absolute top-0 bottom-0 left-0 w-1/2 bg-slate-950 border-r-2 border-amber-400/90 shadow-[0_0_50px_rgba(251,191,36,0.8)]" style="transform: translateX(-100%);">
      <div class="absolute inset-0 bg-gradient-to-r from-slate-950 via-slate-900 to-amber-950/40"></div>
    </div>
    <div id="cinemaPanelRight" class="absolute top-0 bottom-0 right-0 w-1/2 bg-slate-950 border-l-2 border-amber-400/90 shadow-[0_0_50px_rgba(251,191,36,0.8)]" style="transform: translateX(100%);">
      <div class="absolute inset-0 bg-gradient-to-l from-slate-950 via-slate-900 to-amber-950/40"></div>
    </div>
    <div id="cinemaCenterSeam" class="absolute inset-0 flex items-center justify-center pointer-events-none opacity-0 transition-opacity duration-300">
      <div class="flex flex-col items-center gap-2.5">
        <div class="w-16 h-16 rounded-2xl bg-gradient-to-br from-amber-400 via-amber-500 to-amber-700 p-0.5 shadow-[0_0_50px_rgba(251,191,36,0.9)] flex items-center justify-center animate-pulse">
          <div class="w-full h-full bg-slate-950 rounded-[14px] flex items-center justify-center">
            <span class="text-amber-400 font-black text-2xl tracking-tight">GG</span>
          </div>
        </div>
        <span class="text-xs font-mono font-bold tracking-widest uppercase text-amber-300 drop-shadow">ATEKY DASHBOARD</span>
      </div>
    </div>
  </div>

  <!-- ============================================================== -->
  <!-- TELA INICIAL: DISNEY+ STYLE (PURO BLACK & ONDAS ROXAS)         -->
  <!-- ============================================================== -->
  <div id="netflixProfileScreen" class="fixed inset-0 z-[9999] flex flex-col justify-between overflow-y-auto bg-black text-white select-none transition-all duration-500">
    <div class="fluid-wave-bg">
      <div class="fluid-wave-layer-glow"></div>
      <div class="fluid-wave-layer-center"></div>
      <div class="fluid-wave-layer-bottom"></div>
    </div>

    <main class="w-full max-w-6xl mx-auto px-4 sm:px-8 py-10 my-auto flex flex-col items-center justify-center z-10 relative">
      <div id="netflixProfilesView" class="w-full flex flex-col items-center">
        <div class="text-center mb-10 sm:mb-12">
          <h1 class="text-3xl sm:text-4xl md:text-5xl font-black text-white tracking-tight">
            Quem está acessando?
          </h1>
        </div>

        <div id="disneyProfilesRow" class="flex flex-wrap items-start justify-center gap-6 sm:gap-8 md:gap-10 w-full"></div>
      </div>

      <!-- VIEW 2: INLINE PASSWORD CARD (IGUAL AO VÍDEO 00:04) -->
      <div id="netflixAuthView" class="hidden w-full max-w-sm mx-auto mt-10 bg-[#0e1525]/95 border border-white/10 rounded-2xl px-7 pb-7 pt-4 backdrop-blur-xl shadow-2xl text-center relative">
        <div id="authCardAvatar" class="w-20 h-20 rounded-full mx-auto -mt-14 overflow-hidden border-2 border-white/30 flex items-center justify-center text-2xl font-black text-white shadow-xl bg-slate-900"></div>
        <h3 id="authModalName" class="text-xl font-extrabold text-white mt-3"></h3>
        <p id="authModalRole" class="text-xs text-slate-400 mt-0.5"></p>
        <form id="netflixAuthForm" onsubmit="handleNetflixAuthSubmit(event)" class="mt-6 space-y-3 text-left">
          <label class="block text-[10px] font-bold uppercase tracking-widest text-slate-400">Senha de Acesso</label>
          <div class="relative">
            <input id="netflixAuthPassword" type="password" class="w-full bg-black/70 border border-white/20 rounded-xl px-4 py-2.5 text-sm text-white focus:outline-none focus:border-purple-400" placeholder="Digite a senha...">
            <button type="button" onclick="togglePasswordVisibility('netflixAuthPassword')" class="absolute right-3 top-2.5 text-slate-400 hover:text-white"><i data-lucide="eye" class="w-4 h-4"></i></button>
          </div>
          <p id="authErrorText" class="hidden text-xs text-rose-400 font-semibold"></p>
          <button type="submit" class="w-full py-2.5 rounded-xl bg-white hover:bg-slate-100 text-slate-950 font-extrabold text-sm shadow-lg transition">Entrar no Portal</button>
          <div class="flex items-center justify-between pt-1">
            <button type="button" onclick="closeAuthModal()" class="text-xs text-slate-400 hover:text-white transition">← Escolher outro perfil</button>
            <button type="button" onclick="toggleResetPasswordView(true)" class="text-xs text-sky-400 hover:text-sky-300 font-semibold transition">Redefinir senha</button>
          </div>
        </form>
        <form id="netflixResetForm" onsubmit="handleResetPasswordSubmit(event)" class="hidden mt-6 space-y-3 text-left">
          <div class="text-xs font-bold text-sky-300 mb-1">Redefinir Senha de Acesso</div>
          <div>
            <label class="block text-[10px] font-bold uppercase tracking-widest text-slate-400 mb-1">Senha Atual ou Senha Master</label>
            <input id="resetAuthMasterOrOld" type="password" class="w-full bg-black/70 border border-white/20 rounded-xl px-3.5 py-2 text-sm text-white focus:outline-none focus:border-sky-400" placeholder="Senha atual ou Master...">
          </div>
          <div>
            <label class="block text-[10px] font-bold uppercase tracking-widest text-slate-400 mb-1">Nova Senha</label>
            <input id="resetAuthNewPass" type="password" class="w-full bg-black/70 border border-white/20 rounded-xl px-3.5 py-2 text-sm text-white focus:outline-none focus:border-sky-400" placeholder="Mínimo 4 caracteres...">
          </div>
          <div>
            <label class="block text-[10px] font-bold uppercase tracking-widest text-slate-400 mb-1">Confirmar Nova Senha</label>
            <input id="resetAuthConfirmPass" type="password" class="w-full bg-black/70 border border-white/20 rounded-xl px-3.5 py-2 text-sm text-white focus:outline-none focus:border-sky-400" placeholder="Repita a nova senha...">
          </div>
          <p id="resetErrorText" class="hidden text-xs text-rose-400 font-semibold"></p>
          <button type="submit" class="w-full py-2.5 rounded-xl bg-sky-500 hover:bg-sky-400 text-slate-950 font-extrabold text-sm shadow-lg transition">Salvar Nova Senha</button>
          <div class="flex items-center justify-center pt-1">
            <button type="button" onclick="toggleResetPasswordView(false)" class="text-xs text-slate-400 hover:text-white transition">← Voltar para login</button>
          </div>
        </form>
      </div>
    </main>
  </div>

  <!-- ============================================================== -->
    <!-- MODAL AUTENTICAÇÃO DE PERFIL                                    -->
  <!-- ============================================================== -->
  <div id="netflixAuthModal" class="hidden fixed inset-0 z-[10000] bg-black/80 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-slate-900 border border-slate-700 rounded-2xl max-w-md w-full p-6 text-white shadow-2xl">
      <div class="flex items-center gap-4 mb-5">
        <div id="authModalAvatar" class="w-16 h-16 rounded-2xl flex items-center justify-center text-2xl font-black bg-sky-600 text-white shrink-0 overflow-hidden"></div>
        <div>
          <span id="authModalBadge" class="inline-block px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider bg-amber-500/20 text-amber-300 mb-1"></span>
          <h3 id="authModalName" class="text-xl font-extrabold"></h3>
          <p id="authModalRole" class="text-xs text-slate-400"></p>
        </div>
      </div>
      <form onsubmit="handleNetflixAuthSubmit(event)" class="space-y-4">
        <div>
          <label class="block text-xs font-semibold text-slate-300 mb-1">Senha de Acesso</label>
          <div class="relative">
            <input id="netflixAuthPassword" type="password" class="w-full bg-slate-800 border border-slate-600 rounded-xl px-4 py-2.5 text-sm text-white focus:outline-none focus:border-sky-400" placeholder="Digite sua senha...">
            <button type="button" onclick="togglePasswordVisibility('netflixAuthPassword')" class="absolute right-3 top-2.5 text-slate-400 hover:text-white">
              <i data-lucide="eye" class="w-4 h-4"></i>
            </button>
          </div>
                    <p id="authErrorText" class="hidden text-xs text-rose-400 font-semibold mt-1"></p>
        </div>
        <div class="flex items-center justify-between gap-2 pt-2">
          <button type="button" onclick="closeAuthModal()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold">Voltar</button>
          <div class="flex gap-2">
                        <button type="submit" class="px-5 py-2 rounded-xl bg-sky-600 hover:bg-sky-500 text-xs font-bold shadow-lg shadow-sky-600/30">Entrar no Painel</button>
          </div>
        </div>
      </form>
    </div>
  </div>

  <!-- ============================================================== -->
  <!-- APLICAÇÃO PRINCIPAL (DASHBOARD GENTE E GESTÃO)                  -->
  <!-- ============================================================== -->
  <div id="mainApp" class="hidden min-h-screen flex flex-col">

    <!-- TOP NAVBAR (CLEAN WHITE LAYOUT) -->
    <header class="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-slate-200/80">
      <div class="max-w-[1440px] mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-3">
        <!-- Left: Monogram Logo A + Main Nav Tabs -->
        <div class="flex items-center gap-2 min-w-0">
          <div class="flex items-center shrink-0 mr-1" title="Ateky • Gente e Gestão">
            <img src="data:image/png;base64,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" alt="Ateky" class="w-8 h-8 rounded-xl object-contain shrink-0 drop-shadow-sm">
          </div>
          <nav class="flex items-center gap-1 flex-wrap sm:flex-nowrap">
            <button onclick="switchMainTab('dashboard')" id="mtab-dashboard" class="mtab px-2.5 py-1.5 rounded-xl text-[11px] font-bold transition whitespace-nowrap flex items-center gap-1">
              <i data-lucide="layout-dashboard" class="w-3.5 h-3.5"></i> Dashboard
            </button>
            <button onclick="switchMainTab('reguas')" id="mtab-reguas" class="mtab px-2.5 py-1.5 rounded-xl text-[11px] font-bold transition whitespace-nowrap flex items-center gap-1">
              <i data-lucide="sliders" class="w-3.5 h-3.5"></i> Réguas
            </button>
            <button onclick="switchMainTab('historico')" id="mtab-historico" class="mtab px-2.5 py-1.5 rounded-xl text-[11px] font-bold transition whitespace-nowrap flex items-center gap-1">
              <i data-lucide="award" class="w-3.5 h-3.5"></i> Histórico
            </button>
            <button onclick="switchMainTab('grade')" id="mtab-grade" class="mtab px-2.5 py-1.5 rounded-xl text-[11px] font-bold transition whitespace-nowrap flex items-center gap-1">
              <i data-lucide="table" class="w-3.5 h-3.5"></i> Grade
            </button>
            <button onclick="switchMainTab('links')" id="mtab-links" class="mtab px-2.5 py-1.5 rounded-xl text-[11px] font-bold transition whitespace-nowrap flex items-center gap-1">
              <i data-lucide="link" class="w-3.5 h-3.5"></i> Links &amp; Atas
            </button>
          </nav>
        </div>

        <!-- Right: Action Pills & Profile -->
        <div class="flex items-center gap-1.5 shrink-0">
          <button id="spotifyNavBtn" onclick="toggleSpotifyWidget()" class="hidden sm:flex px-2 py-1.5 rounded-xl bg-[#1DB954]/10 hover:bg-[#1DB954]/20 border border-[#1DB954]/30 text-[#15803d] text-[11px] font-bold items-center gap-1 transition" title="Player Spotify">
            <svg class="w-3.5 h-3.5 fill-[#1DB954] shrink-0" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0C5.4 0 0 5.4 0 12s5.4 12 12 12 12-5.4 12-12S18.66 0 12 0zm5.521 17.34c-.24.359-.66.48-1.021.24-2.82-1.74-6.36-2.101-10.561-1.141-.418.122-.779-.179-.899-.539-.12-.421.18-.78.54-.9 4.56-1.021 8.52-.6 11.64 1.32.42.18.479.659.301 1.02zm1.44-3.3c-.301.42-.841.6-1.262.3-3.239-1.98-8.159-2.58-11.939-1.38-.479.12-1.02-.12-1.14-.6-.12-.48.12-1.021.6-1.141C9.6 9.9 15 10.561 18.72 12.84c.361.181.54.78.241 1.2zm.12-3.36C15.24 8.4 8.82 8.16 5.16 9.301c-.6.179-1.2-.181-1.38-.721-.18-.601.18-1.2.72-1.381 4.26-1.26 11.28-1.02 15.721 1.621.539.3.719 1.02.419 1.56-.299.421-1.02.599-1.559.3z"/></svg>
            <span class="hidden 2xl:inline">Spotify</span>
          </button>
          <button id="supabaseStatusBtn" onclick="openSupabaseModal()" class="hidden sm:flex px-2 py-1.5 rounded-xl bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 text-emerald-700 text-[11px] font-bold items-center gap-1 transition whitespace-nowrap" title="Sincronização Supabase">
            <i data-lucide="cloud" class="w-3.5 h-3.5 shrink-0"></i> <span id="supabaseStatusLabel" class="hidden lg:inline">Nuvem</span>
          </button>
          <button onclick="openMathModal()" class="hidden md:flex px-2 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-[11px] font-bold items-center gap-1 transition whitespace-nowrap">
            <i data-lucide="calculator" class="w-3.5 h-3.5 text-sky-600 shrink-0"></i> Fórmulas
          </button>
          <button onclick="openVersionModal()" class="hidden sm:flex px-2 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-[11px] font-bold items-center gap-1 transition whitespace-nowrap" title="Versões & Histórico">
            <i data-lucide="history" class="w-3.5 h-3.5 text-indigo-600 shrink-0"></i> <span class="hidden xl:inline">Versões</span>
          </button>
          <button onclick="openPresentationModal()" class="px-3 py-1.5 rounded-xl bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white text-[11px] font-bold shadow-md shadow-purple-500/20 flex items-center gap-1 transition whitespace-nowrap">
            <i data-lucide="play" class="w-3.5 h-3.5 fill-current shrink-0"></i> Apresentar
          </button>

          <div class="relative pl-2 border-l border-slate-200 flex items-center gap-2 cursor-pointer" onclick="toggleProfileMenu()">
            <div id="headerAvatar" class="w-8 h-8 rounded-full bg-sky-600 text-white font-bold flex items-center justify-center text-xs shadow-sm overflow-hidden"></div>
            <div class="hidden lg:block text-left">
              <div id="headerUserName" class="text-xs font-extrabold text-slate-900 leading-tight"></div>
              <div id="headerUserBadge" class="text-[10px] font-semibold text-sky-600 leading-tight"></div>
            </div>
            <i data-lucide="chevron-down" class="w-3.5 h-3.5 text-slate-400"></i>
          </div>
        </div>
      </div>

      <!-- Dropdown do Perfil -->
      <div id="profileDropdown" class="hidden absolute right-4 top-16 w-64 bg-white border border-slate-200 rounded-2xl shadow-xl p-2 z-50">
        <div class="px-3 py-2 border-b border-slate-100 mb-1">
          <div id="dropUserName" class="text-xs font-extrabold text-slate-900"></div>
          <div id="dropUserRole" class="text-[11px] text-slate-500"></div>
        </div>
        <button onclick="openEditProfileModal()" class="w-full text-left px-3 py-2 rounded-xl hover:bg-slate-50 text-xs font-semibold flex items-center gap-2 text-slate-700">
          <i data-lucide="user-cog" class="w-4 h-4 text-sky-600"></i> Editar Perfil &amp; Senha
        </button>
        <button onclick="openSupabaseModal()" class="w-full text-left px-3 py-2 rounded-xl hover:bg-slate-50 text-xs font-semibold flex items-center gap-2 text-slate-700">
          <i data-lucide="cloud" class="w-4 h-4 text-emerald-600"></i> Conectar Supabase (Nuvem)
        </button>
        <button onclick="exportFullBackupJSON()" class="w-full text-left px-3 py-2 rounded-xl hover:bg-slate-50 text-xs font-semibold flex items-center gap-2 text-slate-700">
          <i data-lucide="download" class="w-4 h-4 text-emerald-600"></i> Exportar Backup JSON
        </button>
        <button onclick="switchProfileScreen()" class="w-full text-left px-3 py-2 rounded-xl hover:bg-rose-50 text-xs font-semibold flex items-center gap-2 text-rose-600">
          <i data-lucide="log-out" class="w-4 h-4"></i> Trocar Perfil
        </button>
      </div>
    </header>

    <!-- CONTEÚDO PRINCIPAL -->
    <main class="max-w-[1440px] w-full mx-auto px-4 sm:px-6 py-6 flex-1 space-y-6">

      <!-- ============================================================ -->
      <!-- ABA 1: DASHBOARD & SETORES (ORGANIZADO IGUAL À PLANILHA)     -->
      <!-- ============================================================ -->
      <section id="view-dashboard" class="space-y-5">

        <!-- HERO BANNER COM AVATAR ATEKY (LAYOUT LIMPO EXECUTIVO) -->
        <div class="relative overflow-hidden rounded-3xl border border-slate-200/80 bg-gradient-to-r from-white via-white to-sky-50/70 px-6 py-6 md:px-10 md:py-7 shadow-sm">
          <div class="flex flex-col md:flex-row items-center justify-between gap-6">
            <div class="space-y-3 max-w-2xl z-10">
              <div class="flex flex-wrap items-center gap-2 text-[11px] font-bold text-slate-500">
                <span>Ateky</span>
                <i data-lucide="chevron-right" class="w-3 h-3"></i>
                <span>Apuração Mensal</span>
                <i data-lucide="chevron-right" class="w-3 h-3"></i>
                <span>Gestão de Metas</span>
                <span class="px-2.5 py-0.5 rounded-full bg-sky-50 border border-sky-200 text-sky-800 inline-flex items-center gap-1"><i data-lucide="briefcase" class="w-3 h-3 text-sky-600"></i> Setor Dono: Gente e Gestão</span>
                <span class="px-2.5 py-0.5 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-700 inline-flex items-center gap-1"><i data-lucide="check-circle-2" class="w-3 h-3"></i> Ativo (Q1–Q4)</span>
              </div>
              <h1 class="text-3xl sm:text-4xl font-black tracking-tight text-slate-900 leading-tight">
                Gestão de Metas<br><span class="bg-gradient-to-r from-sky-600 via-indigo-600 to-purple-600 bg-clip-text text-transparent">Indicadores Gerais Ateky</span>
              </h1>
              <div class="flex flex-wrap items-center gap-2 pt-0.5 text-[11px] font-semibold">
                <span class="px-2.5 py-1 rounded-lg bg-indigo-50/80 border border-indigo-200 text-indigo-700 inline-flex items-center gap-1.5"><i data-lucide="calculator" class="w-3.5 h-3.5"></i> Cálculo Automático • 4 Trimestres</span>
                <span class="px-2.5 py-1 rounded-lg bg-emerald-50/80 border border-emerald-200 text-emerald-700 inline-flex items-center gap-1.5"><i data-lucide="layout-grid" class="w-3.5 h-3.5"></i> 9 Setores Integrados</span>
                <span id="lastModifiedBanner" class="px-2.5 py-1 rounded-lg bg-slate-50 border border-slate-200 text-slate-600 inline-flex items-center gap-1.5"><i data-lucide="clock" class="w-3.5 h-3.5 text-slate-500"></i> <span>Base original da planilha</span></span>
              </div>
              <div class="pt-2 border-t border-slate-100 text-[11px] font-medium text-slate-400 flex items-center gap-1.5">
                <span class="w-1.5 h-1.5 rounded-full bg-slate-400 inline-block"></span>
                <span>Painel Consolidado Ateky 2026</span>
              </div>
            </div>
            <div class="shrink-0 z-10 flex flex-col items-center">
              <img src="data:image/png;base64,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" alt="Mascote Ateky" class="w-56 sm:w-64 md:w-72 h-auto object-contain mascot-float">
              <div class="mascot-ground-shadow w-40 sm:w-48 h-3.5 rounded-full bg-slate-900/15 blur-md -mt-2"></div>
            </div>
          </div>
        </div>

        <!-- BARRA DE CONTROLES ESTILO PÍLULA -->
        <div class="bg-white border border-slate-200 rounded-2xl p-3.5 shadow-sm space-y-3">
          <div class="text-xs font-extrabold text-slate-900">Setores Ateky 2026</div>
          <div class="flex flex-wrap items-center justify-between gap-2.5">
            <div class="flex flex-wrap items-center gap-2">
              <div class="flex items-center gap-1.5 bg-slate-50 px-3 py-1.5 rounded-xl border border-slate-200">
                <i data-lucide="calendar" class="w-3.5 h-3.5 text-slate-500"></i>
                <select id="quarterFilterSelect" onchange="switchQuarter(this.value)" class="bg-transparent text-xs font-extrabold text-slate-800 focus:outline-none cursor-pointer">
                  <option value="T1">1º TRI (Jan–Mar)</option>
                  <option value="T2">2º TRI (Abr–Jun)</option>
                  <option value="T3">3º TRI (Jul–Set)</option>
                  <option value="T4">4º TRI (Out–Dez)</option>
                </select>
              </div>
              <div class="flex items-center gap-1.5 bg-slate-50 px-3 py-1.5 rounded-xl border border-slate-200">
                <i data-lucide="clock" class="w-3.5 h-3.5 text-slate-500"></i>
                <span class="text-xs font-semibold text-slate-500">Ciclo:</span>
                <select id="monthFilterSelect" onchange="switchMonthFilter(this.value)" class="bg-transparent text-xs font-extrabold text-slate-900 focus:outline-none cursor-pointer">
                  <option value="JAN">Janeiro (JAN)</option>
                </select>
              </div>
            </div>
            <div class="flex flex-wrap items-center gap-2">
              <button onclick="openLaunchMonthModal()" id="btnQuickLaunchMonth" class="px-3.5 py-2 rounded-xl bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white text-xs font-bold shadow-sm flex items-center gap-1.5 transition">
                <i data-lucide="plus-circle" class="w-3.5 h-3.5"></i> Lançar Mês
              </button>
              <button onclick="saveClosedCycle()" id="btnSaveCycle" class="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold flex items-center gap-1.5 shadow-sm transition" title="Fechar e guardar este ciclo mensal no gráfico anual">
                <i data-lucide="bookmark-check" class="w-3.5 h-3.5"></i> Guardar Ciclo
              </button>
              <button onclick="switchMainTab('reguas')" class="px-3.5 py-2 rounded-xl bg-white hover:bg-slate-50 border border-slate-200 text-xs font-bold text-slate-700 flex items-center gap-1.5 transition">
                <i data-lucide="pencil" class="w-3.5 h-3.5 text-slate-500"></i> Editar Réguas
              </button>
              <button onclick="switchMainTab('grade')" class="px-3.5 py-2 rounded-xl bg-white hover:bg-slate-50 border border-slate-200 text-xs font-bold text-slate-700 flex items-center gap-1.5 transition">
                <i data-lucide="table" class="w-3.5 h-3.5 text-slate-500"></i> Abastecer em Grade
              </button>
              <button onclick="exportAuditCSV()" class="px-3.5 py-2 rounded-xl bg-slate-900 hover:bg-slate-800 text-white text-xs font-bold flex items-center gap-1.5 transition">
                <i data-lucide="download" class="w-3.5 h-3.5"></i> Exportar Conferência
              </button>
            </div>
          </div>
        </div>

        <!-- 2 CARDS DE KPI EXECUTIVOS -->
        <div id="executiveKpiRow" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>

        <!-- BENTO GRID DOS SETORES (PAINÉIS EM BLOCOS - MODO SCROLL) -->
        <div class="space-y-2.5">
          <div class="flex flex-wrap items-center justify-between gap-2 px-1">
            <div class="flex items-center gap-2">
              <span class="text-xs font-extrabold text-slate-800">Setores Ateky 2026 • Painéis em Blocos</span>
              <span class="px-2 py-0.5 rounded-full bg-slate-100 border border-slate-200 text-[10px] font-bold text-slate-600">9 Setores</span>
            </div>
            <span id="activeQuarterBadge" class="text-[11px] font-bold text-indigo-700 bg-indigo-50 px-2.5 py-0.5 rounded-full border border-indigo-100"></span>
          </div>
          <div id="sectorTabsBar" class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-2.5"></div>
        </div>

        <!-- PAINEL DO SETOR SELECIONADO OU VISÃO GERAL -->
        <div id="sectorDetailContainer" class="space-y-5"></div>

      </section>

      <!-- ============================================================ -->
      <!-- ABA 2: RÉGUAS DE CÁLCULO (4 TRIMESTRES - POR SETOR)          -->
      <!-- ============================================================ -->
      <section id="view-reguas" class="hidden space-y-6">
        <div class="bg-white border border-slate-200 rounded-2xl p-6 shadow-sm">
          <div class="flex flex-wrap items-center justify-between gap-4 pb-5 border-b border-slate-100">
            <div>
              <h2 class="text-xl font-extrabold text-slate-900 flex items-center gap-2">
                <i data-lucide="sliders" class="w-5 h-5 text-sky-600"></i> Réguas Oficiais de Cálculo • 4 Trimestres (2026)
              </h2>
              <p class="text-xs text-slate-500 mt-1">
                Configure as réguas exatas de pontuação (Ouro = 200 pts, Prata = 100 pts, Bronze = 50 pts) para cada setor em cada trimestre.
              </p>
            </div>
            <div class="flex flex-wrap items-center gap-2">
              <select id="ruleSectorSelect" onchange="renderRulesEditor()" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs font-bold text-slate-800"></select>
              <button onclick="resetSectorRulesDefault()" id="btnResetRules" class="px-3 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-xs font-bold text-slate-700">Restaurar Padrão Planilha</button>
              <button onclick="saveSectorRules()" id="btnSaveRules" class="px-4 py-2 rounded-xl bg-sky-600 hover:bg-sky-700 text-white text-xs font-bold shadow-sm">Salvar Régua do Trimestre</button>
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-1 gap-4 my-5 bg-slate-50 p-4 rounded-xl border border-slate-200 max-w-sm">
            <div>
              <label class="block text-[11px] font-bold text-slate-500 uppercase">Pontos por Meta Estabelecida Atingida</label>
              <input id="ruleTier2Pts" type="number" class="mt-1 w-full bg-white border border-slate-200 rounded-lg px-3 py-1.5 text-sm font-bold" value="100">
            </div>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse">
              <thead>
                <tr class="border-b border-slate-200 text-[11px] font-extrabold uppercase text-slate-500">
                  <th class="py-3 px-3">Indicador Estratégico</th>
                  <th class="py-3 px-3">Bom Para</th>
                  <th class="py-3 px-3">Meta Estabelecida</th>
                  <th class="py-3 px-3">Fórmula Aplicada</th>
                  <th class="py-3 px-3 text-right">Ação</th>
                </tr>
              </thead>
              <tbody id="rulesEditorTbody" class="divide-y divide-slate-100 text-xs"></tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- ============================================================ -->
      <!-- ABA 3: HISTÓRICO DE DESTAQUES & COMPARATIVO TRIMESTRAL       -->
      <!-- ============================================================ -->
      <section id="view-historico" class="hidden space-y-6">
        <div class="bg-white border border-slate-200 rounded-2xl p-6 shadow-sm">
          <div class="flex flex-wrap items-center justify-between gap-4 pb-4 border-b border-slate-100">
            <div>
              <h2 class="text-xl font-extrabold text-slate-900 flex items-center gap-2">
                <i data-lucide="award" class="w-5 h-5 text-amber-500"></i> Histórico de Destaques • Setores &amp; Líderes 2026
              </h2>
              <p class="text-xs text-slate-500 mt-1">Pódio oficial de desempenho por trimestre, evolução de T1 a T4 e destaques da Ateky Internet.</p>
            </div>
            <div class="flex gap-2">
              <button onclick="exportHighlightsCSV()" class="px-3.5 py-2 rounded-xl bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 text-xs font-bold flex items-center gap-1.5">
                <i data-lucide="file-spreadsheet" class="w-4 h-4"></i> Exportar Ranking CSV
              </button>
            </div>
          </div>

          <!-- Pódio do Trimestre -->
          <div id="highlightsPodium" class="grid grid-cols-1 md:grid-cols-3 gap-4 my-6"></div>

          <!-- Ciclos Mensais Guardados & Gráfico Anual (JAN a DEZ) -->
          <div class="bg-gradient-to-br from-slate-900 to-indigo-950 text-white rounded-2xl p-5 mb-6 shadow-md space-y-4">
            <div class="flex flex-wrap items-center justify-between gap-3">
              <div>
                <h3 class="text-sm font-extrabold flex items-center gap-2">
                  <i data-lucide="bar-chart-3" class="w-4 h-4 text-sky-400"></i> Ciclos Mensais Guardados no Ano (JAN – DEZ 2026)
                  <span class="px-2 py-0.5 rounded-full bg-white/10 text-[10px] font-bold text-slate-300">2026</span>
                </h3>
                <p class="text-[11px] text-slate-300 mt-0.5">Acompanhe a evolução anual consolidada da Ateky e de seus setores em gráfico.</p>
              </div>
              <div class="flex flex-wrap items-center gap-2">
                <select id="annualChartSectorSelect" onchange="renderAnnualCyclesChart()" class="bg-white/10 border border-white/20 rounded-xl px-3 py-1.5 text-xs font-bold text-white">
                  <option value="ALL" class="text-slate-900">Média Geral Ateky (Todos Setores)</option>
                </select>
                <button onclick="saveClosedCycle()" class="px-3 py-1.5 rounded-xl bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold flex items-center gap-1">
                  <i data-lucide="bookmark-check" class="w-3.5 h-3.5"></i> Guardar Ciclo Atual
                </button>
                <button onclick="saveAllPopulatedCycles()" class="px-3 py-1.5 rounded-xl bg-sky-500 hover:bg-sky-600 text-white text-xs font-bold flex items-center gap-1">
                  <i data-lucide="layers" class="w-3.5 h-3.5"></i> Guardar Ciclos da Planilha
                </button>
              </div>
            </div>
            <div class="relative flex gap-3 pt-2">
              <div class="hidden sm:flex flex-col justify-between text-[10px] font-semibold text-slate-400 pb-6 select-none w-8 text-right shrink-0">
                <span>140%</span><span>120%</span><span>100%</span><span>80%</span><span>0%</span>
              </div>
              <div class="relative flex-1">
                <div class="pointer-events-none absolute inset-x-0 top-1 bottom-6 flex flex-col justify-between">
                  <div class="border-b border-white/5 w-full"></div>
                  <div class="border-b border-white/5 w-full"></div>
                  <div class="border-b border-white/10 w-full"></div>
                  <div class="border-b border-white/5 w-full"></div>
                  <div class="border-b border-white/10 w-full"></div>
                </div>
                <div id="annualCyclesChart" class="relative z-10 grid grid-cols-6 sm:grid-cols-12 gap-2 items-end h-44"></div>
              </div>
            </div>
            <div class="flex flex-wrap items-center justify-between gap-2 pt-2.5 border-t border-white/10 text-[10px]">
              <div id="closedCyclesBadges" class="flex flex-wrap gap-1.5"></div>
              <div id="annualCyclesSummary" class="text-slate-300 font-semibold whitespace-nowrap"></div>
            </div>
          </div>

          <!-- Gráfico Visual Comparativo (Tabela Ranking Executiva) -->
          <div class="bg-white border border-slate-200 rounded-2xl p-5 mb-6 shadow-sm">
            <div class="flex flex-wrap items-center justify-between gap-3 mb-4">
              <div>
                <h3 class="text-sm font-extrabold text-slate-900">Desempenho Comparativo entre Setores</h3>
                <div class="flex flex-wrap items-center gap-2 mt-1 text-[11px] text-slate-500 font-medium">
                  <span>% Atingimento Médio &bull; <span id="histChartQLabel"></span></span>
                  <span class="px-2 py-0.5 rounded-full bg-slate-100 border border-slate-200 text-[10px] font-bold text-slate-600 inline-flex items-center gap-1"><i data-lucide="layers" class="w-3 h-3"></i> 9 Setores &bull; Ordenado por % Atingimento</span>
                </div>
              </div>
              <div id="histTopPerfBadge" class="px-3 py-1.5 rounded-xl bg-amber-50/80 border border-amber-200 text-xs font-bold text-slate-800 inline-flex items-center gap-1.5">
                <i data-lucide="trophy" class="w-3.5 h-3.5 text-amber-600"></i> Top Performance: <span id="histTopPerfLabel" class="font-black"></span>
              </div>
            </div>
            <div class="border border-slate-200 rounded-xl overflow-hidden overflow-x-auto">
              <table class="w-full text-left border-collapse">
                <thead>
                  <tr class="border-b border-slate-200 text-[10px] font-extrabold uppercase tracking-wider text-slate-500 bg-slate-50">
                    <th class="py-2.5 px-3 w-72">Rank / Setor &amp; Líder</th>
                    <th class="py-2.5 px-3">Progresso (% Atingimento)</th>
                    <th class="py-2.5 px-3 text-right w-32">% Atingimento</th>
                    <th class="py-2.5 px-3 text-right w-28">Pontuação</th>
                  </tr>
                </thead>
                <tbody id="highlightsChartBars" class="divide-y divide-slate-100 text-xs bg-white"></tbody>
              </table>
            </div>
          </div>

          <!-- Tabela Comparativa dos 4 Trimestres -->
          <div>
            <h3 class="text-sm font-extrabold text-slate-800 mb-3">Média de Cada Setor por Trimestre (1º TRI • 2º TRI • 3º TRI • 4º TRI — Média dos 3 Ciclos Mensais)</h3>
            <div class="overflow-x-auto">
              <table class="w-full text-left border-collapse">
                <thead>
                  <tr class="border-b border-slate-200 text-[11px] font-extrabold uppercase text-slate-500 bg-slate-50">
                    <th class="py-3 px-3">Setor / Aba</th>
                    <th class="py-3 px-3">Líder Responsável</th>
                    <th class="py-3 px-3 text-center">1º TRI</th>
                    <th class="py-3 px-3 text-center">2º TRI</th>
                    <th class="py-3 px-3 text-center">3º TRI</th>
                    <th class="py-3 px-3 text-center">4º TRI</th>
                    <th class="py-3 px-3 text-center">Média Anual</th>
                    <th class="py-3 px-3 text-right">Pontos (<span id="histPtsQLabel"></span>)</th>
                  </tr>
                </thead>
                <tbody id="highlightsComparisonTbody" class="divide-y divide-slate-100 text-xs"></tbody>
              </table>
            </div>
          </div>
        </div>

        <!-- CARD: ATAS DE REUNIÃO (FOTO OU PDF) -->
        <div class="bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div>
              <h3 class="text-base font-extrabold text-slate-900 flex items-center gap-2">
                <i data-lucide="file-text" class="w-4 h-4 text-indigo-600"></i> Atas de Reunião (Foto ou PDF)
              </h3>
              <p class="text-xs text-slate-500 mt-0.5">Anexe atas em PDF ou foto das reuniões de acompanhamento dos setores.</p>
            </div>
          </div>

          <form onsubmit="addNewMeetingAta(event)" id="addAtaForm" class="bg-indigo-50/60 border border-indigo-200 rounded-xl p-4 space-y-3">
            <div class="text-[11px] font-bold uppercase text-indigo-700">Anexar Nova Ata do Computador (Foto ou PDF)</div>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
              <input id="ataTitleInput" type="text" required placeholder="Título da Ata (ex: Ata Coordenação)" class="bg-white border border-slate-200 rounded-lg px-3 py-2 text-xs font-semibold focus:outline-none focus:border-indigo-500">
              <input id="ataSectorInput" type="text" placeholder="Setor / Pauta (opcional)" class="bg-white border border-slate-200 rounded-lg px-3 py-2 text-xs font-semibold focus:outline-none focus:border-indigo-500">
              <input id="ataDateInput" type="date" required class="bg-white border border-slate-200 rounded-lg px-3 py-2 text-xs font-semibold focus:outline-none focus:border-indigo-500">
            </div>
            <div class="flex flex-wrap items-center justify-between gap-3 pt-1">
              <div class="flex items-center gap-2.5">
                <input id="ataFileInput" type="file" accept="image/*,.pdf,application/pdf" class="hidden" onchange="updateAtaFileLabel(this)">
                <button type="button" onclick="document.getElementById('ataFileInput').click()" class="px-4 py-2 rounded-lg bg-white hover:bg-slate-50 border border-indigo-300 text-indigo-700 text-xs font-bold flex items-center gap-1.5 shadow-sm cursor-pointer">
                  <i data-lucide="folder-open" class="w-4 h-4"></i> Selecionar Foto ou PDF do Computador
                </button>
                <span id="ataSelectedFileName" class="text-xs font-semibold text-slate-500">Nenhum arquivo selecionado</span>
              </div>
              <button type="submit" class="px-4 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold flex items-center gap-1.5 shadow-sm">
                <i data-lucide="upload" class="w-3.5 h-3.5"></i> Salvar Ata
              </button>
            </div>
          </form>

          <div id="atasListContainer" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3"></div>
        </div>
      </section>

      <!-- ============================================================ -->
      <!-- ABA 4: ABASTECER EM GRADE (EDIÇÃO EM LOTE + COLAR PLANILHA)  -->
      <!-- ============================================================ -->
      <section id="view-grade" class="hidden space-y-6">
        <div class="bg-white border border-slate-200 rounded-2xl p-6 shadow-sm">
          <div class="flex flex-wrap items-center justify-between gap-4 pb-4 border-b border-slate-100">
            <div>
              <h2 class="text-xl font-extrabold text-slate-900 flex items-center gap-2">
                <i data-lucide="table" class="w-5 h-5 text-sky-600"></i> Abastecer em Grade • Edição Rápida estilo Planilha
              </h2>
              <p class="text-xs text-slate-500 mt-1">Edite Planejado e Realizado diretamente na grade ou cole dados do Excel/Google Sheets para atualizar o trimestre em lote.</p>
            </div>
            <div class="flex flex-wrap items-center gap-2">
              <select id="gradeSectorSelect" onchange="renderGridEditor()" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs font-bold"></select>
              <select id="gradeTierFilter" onchange="renderGridEditor()" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs font-bold">
                <option value="estrategico">Somente Estratégicos</option>
                <option value="all">Todos os Indicadores</option>
              </select>
              <button onclick="openPasteModal()" class="px-3.5 py-2 rounded-xl bg-indigo-50 hover:bg-indigo-100 text-indigo-700 border border-indigo-200 text-xs font-bold flex items-center gap-1.5">
                <i data-lucide="clipboard-paste" class="w-4 h-4"></i> Colar Planilha (TSV/CSV)
              </button>
              <button onclick="saveGridChanges()" id="btnSaveGrid" class="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold shadow-sm flex items-center gap-1.5">
                <i data-lucide="save" class="w-4 h-4"></i> Salvar Grade
              </button>
            </div>
          </div>

          <div class="overflow-x-auto mt-4">
            <table class="w-full text-left border-collapse">
              <thead id="gradeThead"></thead>
              <tbody id="gradeTbody" class="divide-y divide-slate-100 text-xs"></tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- ============================================================ -->
      <!-- ABA 5: LINKS REUNIÃO & CONFERÊNCIA                           -->
      <!-- ============================================================ -->
      <section id="view-links" class="hidden space-y-6">
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div class="bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-4">
            <div class="flex items-center justify-between">
              <h3 class="text-base font-extrabold text-slate-900 flex items-center gap-2">
                <i data-lucide="link" class="w-4 h-4 text-sky-600"></i> Links de Reunião &amp; Fontes da Planilha
              </h3>
            </div>
            <form onsubmit="addNewMeetingLink(event)" id="addLinkForm" class="bg-sky-50/70 border border-sky-200 rounded-xl p-3.5 space-y-2.5">
              <div class="text-[11px] font-bold uppercase text-slate-500">Adicionar Link de Reunião</div>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
                <input id="newLinkLabel" type="text" required placeholder="Nome / Reunião (ex: Reunião Semanal CS)" class="bg-white border border-slate-200 rounded-lg px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-sky-500">
                <input id="newLinkUrl" type="url" required placeholder="https://..." class="bg-white border border-slate-200 rounded-lg px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-sky-500">
              </div>
              <div class="flex justify-end">
                <button type="submit" class="px-3.5 py-1.5 rounded-lg bg-sky-600 hover:bg-sky-700 text-white text-xs font-bold flex items-center gap-1">
                  <i data-lucide="plus" class="w-3.5 h-3.5"></i> Adicionar Link
                </button>
              </div>
            </form>
            <div id="linksListContainer" class="space-y-2"></div>
          </div>
          <div class="space-y-6">
            <div class="bg-white border border-slate-200 rounded-2xl p-6 shadow-sm">
              <h3 class="text-base font-extrabold text-slate-900 mb-3 flex items-center gap-2">
                <i data-lucide="file-check" class="w-4 h-4 text-emerald-600"></i> Conferência &amp; Auditoria Matemática
              </h3>
              <p class="text-xs text-slate-500 mb-4">Exporte o relatório auditado de qualquer setor com fórmulas normalizadas, valores planejados/realizados e pontuação exata da régua.</p>
              <div class="flex flex-wrap gap-2">
                <button onclick="exportAuditCSV()" class="px-4 py-2.5 rounded-xl bg-sky-600 hover:bg-sky-700 text-white text-xs font-bold flex items-center gap-1.5">
                  <i data-lucide="download" class="w-4 h-4"></i> Baixar Auditoria Completa (CSV)
                </button>
                <button onclick="document.getElementById('newLinkLabel').focus();" class="px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold flex items-center gap-1.5">
                  <i data-lucide="plus-circle" class="w-4 h-4"></i> Novo Link de Reunião
                </button>
                <button onclick="exportFullBackupJSON()" class="px-4 py-2.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold flex items-center gap-1.5">
                  <i data-lucide="database" class="w-4 h-4"></i> Backup Completo (JSON)
                </button>
              </div>
            </div>

            <!-- CARD: ATAS DE REUNIÃO (FOTO OU PDF) -->
            <div class="bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-4">
              <div>
                <h3 class="text-base font-extrabold text-slate-900 flex items-center gap-2">
                  <i data-lucide="file-text" class="w-4 h-4 text-indigo-600"></i> Atas de Reunião (Foto ou PDF)
                </h3>
                <p class="text-xs text-slate-500 mt-0.5">Pegue do computador fotos ou arquivos PDF das atas de reunião dos setores.</p>
              </div>

              <form onsubmit="addNewMeetingAta(event)" id="addAtaForm" class="bg-indigo-50/70 border border-indigo-200 rounded-xl p-4 space-y-3">
                <div class="text-[11px] font-bold uppercase text-indigo-700">Anexar Nova Ata do Computador (Foto ou PDF)</div>
                <div class="grid grid-cols-1 sm:grid-cols-3 gap-2">
                  <input id="ataTitleInput" type="text" required placeholder="Título da Ata (ex: Ata Coordenação)" class="bg-white border border-slate-200 rounded-lg px-3 py-2 text-xs font-semibold focus:outline-none focus:border-indigo-500">
                  <input id="ataSectorInput" type="text" placeholder="Setor / Pauta (opcional)" class="bg-white border border-slate-200 rounded-lg px-3 py-2 text-xs font-semibold focus:outline-none focus:border-indigo-500">
                  <input id="ataDateInput" type="date" required class="bg-white border border-slate-200 rounded-lg px-3 py-2 text-xs font-semibold focus:outline-none focus:border-indigo-500">
                </div>
                <div class="flex flex-wrap items-center justify-between gap-2 pt-1">
                  <div class="flex items-center gap-2 min-w-0">
                    <input id="ataFileInput" type="file" accept="image/*,.pdf,application/pdf" class="hidden" onchange="updateAtaFileLabel(this)">
                    <button type="button" onclick="document.getElementById('ataFileInput').click()" class="px-3.5 py-2 rounded-lg bg-white hover:bg-slate-50 border border-indigo-300 text-indigo-700 text-xs font-bold flex items-center gap-1.5 shadow-sm cursor-pointer shrink-0">
                      <i data-lucide="folder-open" class="w-4 h-4"></i> Selecionar Foto ou PDF
                    </button>
                    <span id="ataSelectedFileName" class="text-xs font-semibold text-slate-500 truncate">Nenhum arquivo</span>
                  </div>
                  <button type="submit" class="px-4 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold flex items-center gap-1.5 shadow-sm shrink-0">
                    <i data-lucide="upload" class="w-3.5 h-3.5"></i> Salvar Ata
                  </button>
                </div>
              </form>

              <div id="atasListContainer" class="grid grid-cols-1 sm:grid-cols-2 gap-3"></div>
            </div>
          </div>
        </div>
      </section>

    </main>
  </div>

  <!-- ============================================================== -->
  <!-- MODAL: LANÇAR MÊS (ABASTECER MÊS DO SETOR)                     -->
  <!-- ============================================================== -->
  <div id="launchMonthModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-4xl w-full max-h-[90vh] flex flex-col shadow-2xl overflow-hidden">
      <div class="px-6 py-4 border-b border-slate-200 flex items-center justify-between bg-slate-50">
        <div>
          <h3 class="text-lg font-extrabold text-slate-900 flex items-center gap-2">
            <i data-lucide="calendar-plus" class="w-5 h-5 text-sky-600"></i> Lançar Mês • Abastecer Indicadores do Setor
          </h3>
          <p class="text-xs text-slate-500">Selecione o setor e o mês para lançar Planejado e Realizado com prévia matemática em tempo real.</p>
        </div>
        <button onclick="closeLaunchMonthModal()" class="p-1.5 rounded-lg hover:bg-slate-200 text-slate-500"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <div class="p-4 border-b border-slate-100 flex flex-wrap items-center gap-3 bg-white">
        <div>
          <label class="block text-[10px] font-bold uppercase text-slate-400">Setor</label>
          <select id="lmSectorSelect" onchange="renderLaunchMonthRows()" class="mt-0.5 bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs font-bold"></select>
        </div>
        <div>
          <label class="block text-[10px] font-bold uppercase text-slate-400">Mês de Lançamento</label>
          <select id="lmMonthSelect" onchange="renderLaunchMonthRows()" class="mt-0.5 bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs font-bold"></select>
        </div>
        <div class="ml-auto text-right">
          <div class="text-[10px] font-bold uppercase text-slate-400">Prévia do Mês</div>
          <div id="lmLiveSummary" class="text-sm font-extrabold text-sky-700">--</div>
        </div>
      </div>
      <div class="p-4 overflow-y-auto flex-1">
        <table class="w-full text-left border-collapse">
          <thead>
            <tr class="border-b border-slate-200 text-[11px] font-extrabold uppercase text-slate-500">
              <th class="py-2 px-2">Indicador Estratégico</th>
              <th class="py-2 px-2 text-center">Bom Para</th>
              <th class="py-2 px-2 text-right">Planejado</th>
              <th class="py-2 px-2 text-right">Realizado</th>
              <th class="py-2 px-2 text-right">% Atingimento</th>
              <th class="py-2 px-2 text-center">Status</th>
            </tr>
          </thead>
          <tbody id="lmRowsTbody" class="divide-y divide-slate-100 text-xs"></tbody>
        </table>
      </div>
      <div class="px-6 py-4 border-t border-slate-200 bg-slate-50 flex justify-end gap-2">
        <button onclick="closeLaunchMonthModal()" class="px-4 py-2 rounded-xl bg-slate-200 hover:bg-slate-300 text-xs font-bold text-slate-700">Cancelar</button>
        <button onclick="saveLaunchMonth()" class="px-5 py-2 rounded-xl bg-sky-600 hover:bg-sky-700 text-white text-xs font-bold shadow-sm">Salvar Lançamento do Mês</button>
      </div>
    </div>
  </div>

  <!-- ============================================================== -->
  <!-- MODAL: MOTOR MATEMÁTICO / FÓRMULAS EXATAS                      -->
  <!-- ============================================================== -->
  <div id="mathModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-2xl w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <h3 class="text-lg font-extrabold text-slate-900 flex items-center gap-2">
          <i data-lucide="calculator" class="w-5 h-5 text-sky-600"></i> Motor Matemático Sem Erros — Ateky 2026
        </h3>
        <button onclick="document.getElementById('mathModal').classList.add('hidden')" class="p-1 rounded-lg hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <div class="space-y-3 text-xs text-slate-600 leading-relaxed">
        <div class="p-3.5 rounded-xl bg-emerald-50 border border-emerald-200">
          <div class="font-extrabold text-emerald-900 mb-1">1. Indicadores "Bom Para (+)" — Quanto MAIOR, melhor</div>
          <p>Exemplos: Novas Vendas, NPS, Taxa de Retenção, Resolutividade, Nota Google, Ticket Médio.</p>
          <p class="mt-1 font-mono bg-white px-2 py-1 rounded border border-emerald-200 text-emerald-800">% Atingimento = (Realizado ÷ Planejado) × 100% &nbsp;|&nbsp; Entregue se Realizado ≥ Planejado</p>
        </div>
        <div class="p-3.5 rounded-xl bg-sky-50 border border-sky-200">
          <div class="font-extrabold text-sky-900 mb-1">2. Indicadores "Bom Para (-)" — Quanto MENOR, melhor</div>
          <p>Exemplos: % Churn, Inadimplência, SLA, TME/TMA/TMI, Não Conformidade, Turnover, Reincidência.</p>
          <p class="mt-1 font-mono bg-white px-2 py-1 rounded border border-sky-200 text-sky-800">% Atingimento = (Planejado ÷ Realizado) × 100% &nbsp;|&nbsp; Entregue se Realizado ≤ Planejado</p>
        </div>
        <div class="p-3.5 rounded-xl bg-amber-50 border border-amber-200">
          <div class="font-extrabold text-amber-900 mb-1">3. Réguas dos 4 Trimestres (Ouro 200 • Prata 100 • Bronze 50)</div>
          <p>Cada setor possui uma régua independente para <strong>1º TRI, 2º TRI, 3º TRI e 4º TRI</strong>. A meta Prata (N2) corresponde ao Planejado oficial da planilha; Ouro (N3) premia superação e Bronze (N1) reconhece entrega mínima.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- ============================================================== -->
  <!-- MODAL: COLAR PLANILHA (TSV/CSV)                                -->
  <!-- ============================================================== -->
  <div id="pasteModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-2xl w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <h3 class="text-lg font-extrabold text-slate-900">Importar / Colar Dados da Planilha</h3>
        <button onclick="document.getElementById('pasteModal').classList.add('hidden')" class="p-1 rounded-lg hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <p class="text-xs text-slate-500">Cole linhas copiadas do Excel/Google Sheets no formato: <code class="bg-slate-100 px-1.5 py-0.5 rounded">Nome do Indicador [TAB] Planejado M1 [TAB] Realizado M1 [TAB] Planejado M2 [TAB] Realizado M2 [TAB] Planejado M3 [TAB] Realizado M3</code></p>
      <textarea id="pasteTextarea" rows="8" class="w-full border border-slate-300 rounded-xl p-3 text-xs font-mono focus:outline-none focus:border-sky-500" placeholder="Cole aqui os dados copiados da planilha..."></textarea>
      <div class="flex justify-end gap-2">
        <button onclick="document.getElementById('pasteModal').classList.add('hidden')" class="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold">Cancelar</button>
        <button onclick="applyPastedSpreadsheet()" class="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold">Aplicar na Grade</button>
      </div>
    </div>
  </div>

  <!-- ============================================================== -->
  <!-- ============================================================== -->
  <!-- MODAL SELETOR DE APRESENTAÇÃO (LAYOUT REFERÊNCIA)              -->
  <!-- ============================================================== -->
  <div id="presentationSelectorModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-2xl w-full max-h-[88vh] flex flex-col shadow-2xl overflow-hidden">
      <div class="px-6 py-5 border-b border-slate-100 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-full bg-amber-50 border border-amber-200 text-amber-500 flex items-center justify-center shrink-0">
            <i data-lucide="play" class="w-4 h-4 fill-current ml-0.5"></i>
          </div>
          <div>
            <h3 class="text-base font-extrabold text-slate-900">Apresentar Trimestre &bull; Escolha o Setor ou Visão</h3>
            <p class="text-xs text-slate-500">Apresentações focadas nos indicadores <strong>ESTRATÉGICOS</strong> de cada setor e Pódio Geral.</p>
          </div>
        </div>
        <button onclick="document.getElementById('presentationSelectorModal').classList.add('hidden')" class="p-1.5 rounded-lg hover:bg-slate-100 text-slate-400 hover:text-slate-700"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <div id="presSelectorCardsList" class="p-5 overflow-y-auto space-y-3.5 bg-slate-50/40"></div>
    </div>
  </div>

  <!-- MODAL: APRESENTAÇÃO OFICIAL (POR SETOR — FOCO ESTRATÉGICOS)    -->
  <!-- ============================================================== -->
  <div id="presentationModal" class="hidden fixed inset-0 z-50 bg-slate-100 text-slate-900 flex flex-col overflow-y-auto">
    <div class="bg-white border-b border-slate-200 shadow-sm sticky top-0 z-20 px-5 md:px-8 py-4">
      <div class="max-w-7xl w-full mx-auto flex flex-wrap items-center justify-between gap-3">
        <div class="flex items-center gap-3">
          <img src="data:image/png;base64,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" alt="Ateky" class="h-5 w-auto object-contain opacity-90">
          <div>
            <div class="text-[11px] font-extrabold uppercase tracking-widest text-sky-700">Apresentação Oficial • <span id="presQLabel"></span></div>
            <h2 id="presMainTitle" class="text-xl md:text-2xl font-black tracking-tight text-slate-900">Painel Mensal de Resultados</h2>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <select id="presTargetSelect" onchange="renderPresentationContent()" class="bg-white border border-slate-300 rounded-xl px-3 py-2 text-xs font-bold text-slate-800 shadow-sm"></select>
          <select id="presMonthSelect" onchange="changePresMonth()" class="bg-white border border-slate-300 rounded-xl px-3 py-2 text-xs font-bold text-slate-800 shadow-sm">
            <option value="JAN">Janeiro (JAN)</option>
            <option value="FEV">Fevereiro (FEV)</option>
            <option value="MAR">Março (MAR)</option>
            <option value="ABR">Abril (ABR)</option>
            <option value="MAI">Maio (MAI)</option>
            <option value="JUN">Junho (JUN)</option>
            <option value="JUL">Julho (JUL)</option>
            <option value="AGO">Agosto (AGO)</option>
            <option value="SET">Setembro (SET)</option>
            <option value="OUT">Outubro (OUT)</option>
            <option value="NOV">Novembro (NOV)</option>
            <option value="DEZ">Dezembro (DEZ)</option>
          </select>
          <button onclick="chooseAnotherSectorFromPresentation()" class="px-3.5 py-2 rounded-xl bg-sky-50 hover:bg-sky-100 text-sky-700 border border-sky-200 text-xs font-bold flex items-center gap-1.5 shadow-sm">
            <i data-lucide="layout-grid" class="w-3.5 h-3.5"></i> Escolher Outros Setores
          </button>
          <button onclick="backToDashboardFromPresentation()" class="px-3.5 py-2 rounded-xl bg-slate-900 hover:bg-slate-800 text-white text-xs font-bold flex items-center gap-1.5 shadow-sm">
            <i data-lucide="arrow-left" class="w-3.5 h-3.5"></i> Voltar ao Dashboard
          </button>
        </div>
      </div>
    </div>
    <div id="presBodyContent" class="max-w-7xl w-full mx-auto p-5 md:p-8 space-y-6 flex-1"></div>
  </div>

  <!-- ============================================================== -->
  <!-- MODAL: VERSÕES & SNAPSHOTS                                     -->
  <!-- ============================================================== -->
  <div id="versionModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-xl w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <h3 class="text-lg font-extrabold text-slate-900">Histórico de Versões &amp; Restauração</h3>
        <button onclick="document.getElementById('versionModal').classList.add('hidden')" class="p-1 rounded-lg hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <div class="flex gap-2">
        <button onclick="createSnapshot('Manual')" class="px-3.5 py-2 rounded-xl bg-sky-600 text-white text-xs font-bold">Criar Ponto de Restauração</button>
        <button onclick="resetAllToWorkbook()" class="px-3.5 py-2 rounded-xl bg-rose-50 text-rose-700 border border-rose-200 text-xs font-bold">Recarregar Planilha Original</button>
      </div>
      <div class="border-t border-slate-100 pt-3">
        <div class="text-xs font-extrabold uppercase tracking-wider text-slate-500 mb-2 flex items-center gap-1.5">
          <i data-lucide="activity" class="w-3.5 h-3.5 text-sky-600"></i> Histórico de Alterações (Quem mexeu por último)
        </div>
        <div id="activityLogList" class="space-y-1.5 max-h-48 overflow-y-auto mb-4"></div>
      </div>
      <div class="border-t border-slate-100 pt-3">
        <div class="text-xs font-extrabold uppercase tracking-wider text-slate-500 mb-2">Pontos de Restauração</div>
        <div id="snapshotsList" class="space-y-2 max-h-40 overflow-y-auto"></div>
      </div>
    </div>
  </div>

  <!-- ============================================================== -->
  <!-- MODAL: EDITAR PERFIL & SENHA                                   -->
  <!-- ============================================================== -->
  <div id="editProfileModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-md w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <h3 class="text-lg font-extrabold text-slate-900">Editar Perfil de Acesso</h3>
        <button onclick="document.getElementById('editProfileModal').classList.add('hidden')" class="p-1 rounded-lg hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <div class="space-y-3 text-xs">
        <div class="flex items-center gap-4 p-3 rounded-xl bg-slate-50 border border-slate-200">
          <div id="epPhotoPreview" class="w-16 h-16 rounded-full bg-slate-800 text-white font-black text-lg flex items-center justify-center overflow-hidden shrink-0 border-2 border-white shadow"></div>
          <div class="flex flex-col gap-1.5">
            <span class="font-bold text-slate-700">Foto do Perfil</span>
            <div class="flex flex-wrap gap-2">
              <button type="button" onclick="uploadEditProfilePhoto()" class="px-3 py-1.5 rounded-lg bg-sky-600 hover:bg-sky-700 text-white font-bold text-[11px] transition">Escolher Foto</button>
              <button type="button" onclick="removeEditProfilePhoto()" class="px-3 py-1.5 rounded-lg bg-slate-200 hover:bg-slate-300 text-slate-700 font-bold text-[11px] transition">Remover</button>
            </div>
          </div>
        </div>
        <div>
          <label class="block font-bold text-slate-600 mb-1">Nome</label>
          <input id="epName" type="text" class="w-full border border-slate-300 rounded-xl px-3 py-2 font-semibold">
        </div>
        <div>
          <label class="block font-bold text-slate-600 mb-1">Cargo / Descrição</label>
          <input id="epRole" type="text" class="w-full border border-slate-300 rounded-xl px-3 py-2 font-semibold">
        </div>
        <div>
          <label class="block font-bold text-slate-600 mb-1">Redefinir / Nova Senha</label>
          <div class="relative">
            <input id="epPass" type="password" class="w-full border border-slate-300 rounded-xl px-3 py-2 pr-9 font-semibold">
            <button type="button" onclick="togglePasswordVisibility('epPass')" class="absolute right-2.5 top-2 text-slate-400 hover:text-slate-700"><i data-lucide="eye" class="w-4 h-4"></i></button>
          </div>
        </div>
      </div>
      <div class="flex justify-end gap-2 pt-2">
        <button onclick="document.getElementById('editProfileModal').classList.add('hidden')" class="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold">Cancelar</button>
        <button onclick="saveProfileEdit()" class="px-4 py-2 rounded-xl bg-sky-600 text-white text-xs font-bold">Salvar</button>
      </div>
    </div>
  </div>

  <!-- ============================================================== -->
  <!-- MODAL: CONECTAR SUPABASE (NUVEM)                               -->
  <!-- ============================================================== -->
  <div id="supabaseModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-lg w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <div class="flex items-center gap-2">
          <span class="w-8 h-8 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center"><i data-lucide="cloud" class="w-4 h-4"></i></span>
          <div>
            <h3 class="text-base font-extrabold text-slate-900">Banco de Dados Supabase</h3>
            <p class="text-[11px] text-slate-500">Salva métricas, réguas, fotos de perfil, senhas e atas na nuvem</p>
          </div>
        </div>
        <button onclick="document.getElementById('supabaseModal').classList.add('hidden')" class="p-1 rounded-lg hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <div class="space-y-3 text-xs">
        <div>
          <label class="block font-bold text-slate-600 mb-1">URL do Projeto Supabase</label>
          <input id="sbUrlInput" type="text" readonly class="w-full bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 font-mono text-[11px] text-slate-700" value="https://ethhcvgqhsvzzmvpnati.supabase.co">
        </div>
        <div>
          <label class="block font-bold text-slate-600 mb-1">Chave Pública (`anon public` em Project Settings → API)</label>
          <input id="sbKeyInput" type="password" class="w-full border border-slate-300 rounded-xl px-3 py-2 font-mono text-[11px]" placeholder="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...">
        </div>
        <div class="bg-slate-900 text-slate-100 rounded-xl p-3 space-y-2">
          <div class="flex items-center justify-between">
            <span class="text-[10px] font-bold uppercase tracking-wider text-emerald-300">1. SQL para rodar 1 vez no SQL Editor do Supabase</span>
            <button type="button" onclick="copySupabaseSQL()" class="px-2 py-1 rounded bg-slate-700 hover:bg-slate-600 text-[10px] font-bold">Copiar SQL</button>
          </div>
          <pre id="sbSqlCode" class="text-[10px] font-mono text-slate-200 overflow-x-auto whitespace-pre-wrap">create table if not exists public.app_state (
  id text primary key,
  payload jsonb not null,
  updated_at timestamptz default now()
);
alter table public.app_state enable row level security;
create policy "Allow all app_state" on public.app_state
  for all using (true) with check (true);</pre>
        </div>
        <p id="sbStatusMsg" class="text-[11px] font-semibold text-slate-500"></p>
      </div>
      <div class="flex justify-end gap-2 pt-2">
        <button onclick="document.getElementById('supabaseModal').classList.add('hidden')" class="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold">Fechar</button>
        <button onclick="saveSupabaseConfig()" class="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold">Salvar &amp; Sincronizar</button>
      </div>
    </div>
  </div>

  <!-- MODAL: VISUALIZAR ATA (FOTO OU PDF) -->
  <div id="ataPreviewModal" class="hidden fixed inset-0 z-50 bg-slate-900/75 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-4xl w-full max-h-[90vh] flex flex-col shadow-2xl overflow-hidden">
      <div class="px-5 py-3.5 border-b border-slate-200 flex items-center justify-between bg-slate-50">
        <div>
          <h3 id="ataPreviewTitle" class="text-sm font-extrabold text-slate-900"></h3>
          <p id="ataPreviewMeta" class="text-[11px] text-slate-500"></p>
        </div>
        <button onclick="document.getElementById('ataPreviewModal').classList.add('hidden')" class="p-1.5 rounded-lg hover:bg-slate-200 text-slate-500"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <div id="ataPreviewBody" class="p-4 overflow-auto flex-1 flex items-center justify-center bg-slate-100 min-h-[400px]"></div>
    </div>
  </div>

  <!-- TOAST -->
  <div id="toastBox" class="hidden fixed bottom-5 right-5 z-[10001] bg-slate-900 text-white px-4 py-3 rounded-xl shadow-xl text-xs font-bold flex items-center gap-2">
    <i data-lucide="check-circle" class="w-4 h-4 text-emerald-400"></i>
    <span id="toastText"></span>
  </div>

  <script>
    // =========================================================================
    // 1. DADOS OFICIAIS EXTRAÍDOS DA PLANILHA ATEKY INTERNET 2026
    // =========================================================================
    const WORKBOOK_DATA = __WORKBOOK_JSON__;

    const QUARTERS = {
      T1: { id: 'T1', label: '1º Trimestre (Jan–Mar)', short: '1º TRI', months: ['JAN', 'FEV', 'MAR'] },
      T2: { id: 'T2', label: '2º Trimestre (Abr–Jun)', short: '2º TRI', months: ['ABR', 'MAI', 'JUN'] },
      T3: { id: 'T3', label: '3º Trimestre (Jul–Set)', short: '3º TRI', months: ['JUL', 'AGO', 'SET'] },
      T4: { id: 'T4', label: '4º Trimestre (Out–Dez)', short: '4º TRI', months: ['OUT', 'NOV', 'DEZ'] }
    };

    const DEFAULT_PROFILES = {
      master_diego: {
        id: 'master_diego', name: 'Diego', badge: 'Master • Gente e Gestão',
        role: 'Master Administrativo • Setor Dono do Site (Gente e Gestão)',
        isMaster: true, sectorScope: 'all', password: 'ateky2026', initials: 'DG', color: 'from-sky-500 to-indigo-600'
      },
      master_leonan: {
        id: 'master_leonan', name: 'Leonan', badge: 'Master • Gente e Gestão',
        role: 'Master Administrativo • Setor Dono do Site (Gente e Gestão)',
        isMaster: true, sectorScope: 'all', password: 'ateky2026', initials: 'LN', color: 'from-amber-500 to-orange-600'
      },
      lider_adm: {
        id: 'lider_adm', name: 'Raniere', badge: 'Coordenador • Administrativo',
        role: 'Coordenador • 2. Administrativo',
        isMaster: false, sectorScope: 'adm', password: 'ateky2026', initials: 'RN', color: 'from-emerald-500 to-teal-600'
      },
      lider_cx: {
        id: 'lider_cx', name: 'Mateus Pilon', badge: 'Coordenador • Customer Experience',
        role: 'Coordenador • 3. Customer Experience (CX)',
        isMaster: false, sectorScope: 'cx', password: 'ateky2026', initials: 'MP', color: 'from-pink-500 to-rose-600'
      },
      lider_cs: {
        id: 'lider_cs', name: 'Fernando Mateus', badge: 'Coordenador • Centro de Soluções',
        role: 'Coordenador • 4. Centro de Soluções (CS)',
        isMaster: false, sectorScope: 'cs', password: 'ateky2026', initials: 'FM', color: 'from-cyan-500 to-blue-600'
      },
      lider_operacional: {
        id: 'lider_operacional', name: 'Andrei', badge: 'Coordenador • Operacional',
        role: 'Coordenador • 5. Operacional',
        isMaster: false, sectorScope: 'operacional', password: 'ateky2026', initials: 'AN', color: 'from-violet-500 to-purple-600'
      },
      lider_inovacao: {
        id: 'lider_inovacao', name: 'Adriano', badge: 'Coordenador • Inovação',
        role: 'Coordenador • 6. Inovação (NOC / Infra / Projetos)',
        isMaster: false, sectorScope: 'inovacao', password: 'ateky2026', initials: 'AD', color: 'from-indigo-500 to-blue-700'
      },
      lider_pr: {
        id: 'lider_pr', name: 'Valdir', badge: 'Coordenador • Regional PR',
        role: 'Coordenador • 8. Regional PR',
        isMaster: false, sectorScope: 'pr', password: 'ateky2026', initials: 'VL', color: 'from-lime-600 to-emerald-700'
      },
      lider_comercial: {
        id: 'lider_comercial', name: 'Marcela', badge: 'Coordenador • Comercial',
        role: 'Coordenador • 9. Comercial',
        isMaster: false, sectorScope: 'comercial', password: 'ateky2026', initials: 'MC', color: 'from-orange-500 to-red-600'
      },
      viewer: {
        id: 'viewer', name: 'Visualizador', badge: 'Somente Leitura',
        role: 'Acesso Executivo Somente Leitura',
        isMaster: false, isReadonly: true, sectorScope: 'all', password: 'ateky2026', initials: 'VS', color: 'from-slate-500 to-slate-700'
      }
    };

    const STORAGE_KEY = 'ateky_indicadores_2026_v2';

    function buildDefaultRulesFromWorkbook(sectors) {
      const rules = {};
      sectors.forEach(sec => {
        rules[sec.id] = {};
        Object.keys(QUARTERS).forEach(qId => {
          const qMonths = QUARTERS[qId].months;
          const stratInds = sec.indicators.filter(i => i.tier === 'estrategico');
          const metrics = stratInds.map((ind, idx) => {
            const rawPlans = qMonths.map(m => ind.months[m]?.p).filter(v => typeof v === 'number' && !isNaN(v));
            const plans = rawPlans.map(v => ind.isPct ? toPctScale(v) : v);
            const basePlan = plans.length ? plans.reduce((a, b) => a + b, 0) / plans.length : (ind.isPct ? 80 : 100);
            const roundVal = (val) => {
              if (ind.isPct) return Number(val.toFixed(2));
              if (Math.abs(val) < 10) return Number(val.toFixed(2));
              return Number(val.toFixed(1));
            };
            const n2 = roundVal(basePlan);
            const n3 = n2;
            const n1 = n2;
            return {
              key: `m_${ind.row}_${idx}`,
              name: ind.name,
              bomPara: ind.bomPara,
              isPct: ind.isPct,
              n3, n2, n1
            };
          });
          rules[sec.id][qId] = {
            tier1Pts: 100,
            tier2Pts: 100,
            tier3Pts: 100,
            metrics
          };
        });
      });
      return rules;
    }

    function migrateLoadedState(parsed) {
      if (!(parsed && parsed.sectors && parsed.rules)) return null;
      const genteSec = parsed.sectors.find(s => s.id === 'gente');
      const wbGente = WORKBOOK_DATA.sectors.find(s => s.id === 'gente');
      if (genteSec) {
        const acompNames = new Set();
        genteSec.indicators.forEach(ind => {
          if (ind.group === 'ESTRATÉGICOS') {
            ind.tier = 'acompanhamento';
            acompNames.add(ind.name);
          }
          if (ind.row === 27) {
            ind.isPct = true;
          }
          if (wbGente && (ind.row === 18 || ind.row === 48 || ind.row === 49)) {
            const wbInd = wbGente.indicators.find(w => w.row === ind.row);
            if (wbInd && wbInd.months && ind.months) {
              Object.keys(wbInd.months).forEach(m => {
                const wbC = wbInd.months[m];
                const curC = ind.months[m];
                if (wbC && curC && wbC.r !== null) {
                  if (ind.row === 18 && curC.r === null) curC.r = wbC.r;
                  if ((ind.row === 48 || ind.row === 49) && curC.r !== null && Math.abs(curC.r) > 2 && Math.abs(curC.r) < 15) curC.r = wbC.r;
                }
              });
            }
          }
        });
        if (parsed.rules.gente) {
          Object.keys(parsed.rules.gente).forEach(qId => {
            const cfg = parsed.rules.gente[qId];
            if (cfg && Array.isArray(cfg.metrics)) {
              cfg.metrics = cfg.metrics.filter(m => !acompNames.has(m.name));
            }
          });
        }
      }
      const admSec = parsed.sectors.find(s => s.id === 'adm');
      if (admSec) {
        const admTaticoNames = new Set();
        admSec.indicators.forEach(ind => {
          if (ind.row >= 24 && ind.tier === 'estrategico') {
            ind.tier = 'tatico';
            admTaticoNames.add(ind.name);
          }
        });
        if (parsed.rules.adm && admTaticoNames.size) {
          Object.keys(parsed.rules.adm).forEach(qId => {
            const cfg = parsed.rules.adm[qId];
            if (cfg && Array.isArray(cfg.metrics)) {
              cfg.metrics = cfg.metrics.filter(m => !admTaticoNames.has(m.name));
            }
          });
        }
      }
      const demoteAndFix = (secId, demoteRows, pctFixes) => {
        const sec = parsed.sectors.find(s => s.id === secId);
        if (!sec) return;
        const demoted = new Set();
        sec.indicators.forEach(ind => {
          if (demoteRows.includes(ind.row) && ind.tier === 'estrategico') {
            ind.tier = 'tatico';
            demoted.add(ind.name);
          }
          if (pctFixes[ind.row] !== undefined) ind.isPct = pctFixes[ind.row];
        });
        if (parsed.rules[secId] && demoted.size) {
          Object.keys(parsed.rules[secId]).forEach(qId => {
            const cfg = parsed.rules[secId][qId];
            if (cfg && Array.isArray(cfg.metrics)) {
              cfg.metrics = cfg.metrics.filter(m => !demoted.has(m.name));
            }
          });
        }
      };
      demoteAndFix('operacional', [], { 9: true });
      demoteAndFix('inovacao', [11, 15, 16, 19], { 12: false });
      demoteAndFix('mkt', [12], {});
      demoteAndFix('pr', [14], { 12: false });
      const legacyDefaultPasses = new Set(['adm2026', 'cx2026', 'cs2026', 'op2026', 'in2026', 'pr2026', 'cm2026', 'ver2026']);
      const mergedProfiles = {};
      Object.keys(DEFAULT_PROFILES).forEach(pid => {
        const oldP = (parsed.profiles && parsed.profiles[pid]) || {};
        const keepPass = oldP.password && !legacyDefaultPasses.has(oldP.password) ? oldP.password : DEFAULT_PROFILES[pid].password;
        mergedProfiles[pid] = {
          ...DEFAULT_PROFILES[pid],
          photo: oldP.photo || DEFAULT_PROFILES[pid].photo,
          password: keepPass
        };
      });
      parsed.profiles = mergedProfiles;
      return parsed;
    }

    function loadState() {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        try {
          const migrated = migrateLoadedState(JSON.parse(raw));
          if (migrated) return migrated;
        } catch (e) {}
      }
      return {
        sectors: JSON.parse(JSON.stringify(WORKBOOK_DATA.sectors)),
        strategicQuarters: JSON.parse(JSON.stringify(WORKBOOK_DATA.strategicQuarters)),
        links: JSON.parse(JSON.stringify(WORKBOOK_DATA.links)),
        rules: buildDefaultRulesFromWorkbook(WORKBOOK_DATA.sectors),
        profiles: JSON.parse(JSON.stringify(DEFAULT_PROFILES)),
        snapshots: [],
        activityLog: [],
        atas: [],
        closedCycles: {}
      };
    }

    let STATE = loadState();
    let CURRENT_USER = null;
    let PENDING_AUTH_ID = null;
    let ACTIVE_QUARTER = 'T1';
    let ACTIVE_MONTH = 'JAN'; // Ciclo mensal padrão ('JAN'..'DEZ' ou 'ALL')
    let ACTIVE_MAIN_TAB = 'dashboard';
    let ACTIVE_SECTOR_TAB = 'overview'; // 'overview' or sector.id
    let ACTIVE_TIER_FILTER = 'all';
    let SEARCH_QUERY = '';

    function logActivity(action, detail) {
      if (!STATE.activityLog) STATE.activityLog = [];
      const user = CURRENT_USER || { name: 'Sistema', badge: 'Auto' };
      STATE.activityLog.unshift({
        id: Date.now(),
        userName: user.name,
        userBadge: user.badge,
        action,
        detail: detail || '',
        timestamp: new Date().toLocaleString('pt-BR')
      });
      STATE.activityLog = STATE.activityLog.slice(0, 50);
      saveState();
      renderLastModifiedBanner();
    }

    function renderLastModifiedBanner() {
      const el = document.getElementById('lastModifiedBanner');
      if (!el) return;
      const log = (STATE.activityLog && STATE.activityLog[0]) || null;
      if (!log) {
        el.innerHTML = '<i data-lucide="clock" class="w-3 h-3 text-slate-400"></i> <span>Base original da planilha (sem edições locais)</span>';
      } else {
        el.innerHTML = `<i data-lucide="clock" class="w-3 h-3 text-sky-600"></i> <span>Última alteração: <strong class="text-slate-700">${log.userName}</strong> (${log.userBadge}) • ${log.timestamp} — ${log.action}${log.detail ? ' (' + log.detail + ')' : ''}</span>`;
      }
      lucide.createIcons();
    }

    const SUPABASE_URL = 'https://ethhcvgqhsvzzmvpnati.supabase.co';
    const DEFAULT_SUPABASE_KEY = 'sb_publishable_TWT2dRm8IHucyBMZtFHtog_m8IBydFx';
    const SUPABASE_KEY_STORAGE = 'ateky_supabase_anon_key';
    let SUPABASE_ANON_KEY = localStorage.getItem(SUPABASE_KEY_STORAGE) || DEFAULT_SUPABASE_KEY;
    let SUPABASE_SYNC_TIMER = null;

    function supabaseHeaders(extra = {}) {
      const h = { 'apikey': SUPABASE_ANON_KEY, ...extra };
      if (SUPABASE_ANON_KEY.startsWith('eyJ')) h['Authorization'] = `Bearer ${SUPABASE_ANON_KEY}`;
      return h;
    }

    function updateSupabaseBadge(text, ok = true) {
      const lbl = document.getElementById('supabaseStatusLabel');
      const btn = document.getElementById('supabaseStatusBtn');
      if (lbl) lbl.textContent = text;
      if (btn) {
        btn.className = ok
          ? 'hidden sm:flex px-2 py-1.5 rounded-xl bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 text-emerald-700 text-[11px] font-bold items-center gap-1 transition whitespace-nowrap'
          : 'hidden sm:flex px-2 py-1.5 rounded-xl bg-amber-50 hover:bg-amber-100 border border-amber-200 text-amber-700 text-[11px] font-bold items-center gap-1 transition whitespace-nowrap';
      }
    }

    async function syncToSupabase(immediate = false) {
      if (!SUPABASE_ANON_KEY) {
        updateSupabaseBadge('Conectar Nuvem', false);
        return false;
      }
      updateSupabaseBadge('Salvando...', true);
      try {
        const res = await fetch(`${SUPABASE_URL}/rest/v1/app_state?on_conflict=id`, {
          method: 'POST',
          headers: supabaseHeaders({
            'Content-Type': 'application/json',
            'Prefer': 'resolution=merge-duplicates,return=minimal'
          }),
          body: JSON.stringify({
            id: 'main',
            payload: STATE,
            updated_at: new Date().toISOString()
          })
        });
        if (!res.ok) throw new Error('HTTP ' + res.status);
        updateSupabaseBadge('Nuvem OK', true);
        if (immediate) showToast('Dados e fotos salvos no Supabase!');
        return true;
      } catch (e) {
        updateSupabaseBadge('Erro Nuvem', false);
        if (immediate) showToast('Erro ao salvar no Supabase: verifique a tabela e a chave.');
        return false;
      }
    }

    async function loadFromSupabase() {
      if (!SUPABASE_ANON_KEY) {
        updateSupabaseBadge('Conectar Nuvem', false);
        return;
      }
      try {
        const res = await fetch(`${SUPABASE_URL}/rest/v1/app_state?id=eq.main&select=payload`, {
          headers: supabaseHeaders()
        });
        if (!res.ok) throw new Error('HTTP ' + res.status);
        const rows = await res.json();
        if (Array.isArray(rows) && rows.length && rows[0].payload) {
          const remote = migrateLoadedState(rows[0].payload);
          if (remote) {
            STATE = remote;
            localStorage.setItem(STORAGE_KEY, JSON.stringify(STATE));
            renderProfileSelectionScreen();
            if (CURRENT_USER) {
              CURRENT_USER = STATE.profiles[CURRENT_USER.id] || CURRENT_USER;
              refreshLoggedHeaderProfile(CURRENT_USER);
              renderCurrentTab();
            }
          }
        }
        updateSupabaseBadge('Nuvem OK', true);
      } catch (e) {
        updateSupabaseBadge('Erro Nuvem', false);
      }
    }

    function openSupabaseModal() {
      const dd = document.getElementById('profileDropdown');
      if (dd) dd.classList.add('hidden');
      document.getElementById('sbKeyInput').value = SUPABASE_ANON_KEY;
      document.getElementById('sbStatusMsg').textContent = SUPABASE_ANON_KEY
        ? 'Chave configurada neste navegador. Clique em Salvar & Sincronizar para enviar/atualizar os dados.'
        : 'Cole a chave anon public do seu projeto Supabase e execute o SQL acima 1 vez.';
      document.getElementById('supabaseModal').classList.remove('hidden');
      lucide.createIcons();
    }

    function copySupabaseSQL() {
      const sql = document.getElementById('sbSqlCode').textContent;
      if (navigator.clipboard) navigator.clipboard.writeText(sql);
      showToast('SQL copiado!');
    }

    async function saveSupabaseConfig() {
      const k = document.getElementById('sbKeyInput').value.trim();
      if (!k) {
        showToast('Cole a chave anon public do Supabase.');
        return;
      }
      SUPABASE_ANON_KEY = k;
      localStorage.setItem(SUPABASE_KEY_STORAGE, k);
      const ok = await syncToSupabase(true);
      if (ok) {
        document.getElementById('supabaseModal').classList.add('hidden');
      }
    }

    function saveState() {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(STATE));
      if (SUPABASE_ANON_KEY) {
        clearTimeout(SUPABASE_SYNC_TIMER);
        SUPABASE_SYNC_TIMER = setTimeout(() => syncToSupabase(false), 500);
      }
    }

    function showToast(msg) {
      const box = document.getElementById('toastBox');
      document.getElementById('toastText').textContent = msg;
      box.classList.remove('hidden');
      setTimeout(() => box.classList.add('hidden'), 3200);
    }

    // =========================================================================
    // 2. MOTOR MATEMÁTICO EXATO (FÓRMULAS & RÉGUAS DOS 4 TRIMESTRES)
    // =========================================================================
    function toPctScale(v) {
      if (v === null || v === undefined || isNaN(v)) return null;
      return Math.abs(v) <= 2 ? v * 100 : v;
    }

    function calcIndicatorMonth(ind, mName) {
      const cell = ind.months[mName];
      if (!cell || cell.p === null || cell.p === undefined || cell.r === null || cell.r === undefined) {
        return { hasData: false, pct: null, atingida: null };
      }
      let p = Number(cell.p);
      let r = Number(cell.r);
      if (isNaN(p) || isNaN(r)) return { hasData: false, pct: null, atingida: null };
      if (ind.isPct) {
        p = toPctScale(p);
        r = toPctScale(r);
      }

      let pct = 0;
      let atingida = false;
      if (ind.bomPara === '+') {
        pct = p === 0 ? (r > 0 ? 100 : 0) : (r / p) * 100;
        atingida = r >= p;
      } else {
        // Menor é melhor (-)
        if (r === 0 && p === 0) { pct = 100; atingida = true; }
        else if (r === 0 && p > 0) { pct = 150; atingida = true; }
        else { pct = (p / r) * 100; atingida = r <= p; }
      }
      return { hasData: true, p, r, pct, atingida };
    }

    function calcIndicatorQuarter(ind, qId, useActiveFilter = false) {
      const months = (useActiveFilter && ACTIVE_MONTH !== 'ALL') ? [ACTIVE_MONTH] : QUARTERS[qId].months;
      const results = months.map(m => calcIndicatorMonth(ind, m)).filter(x => x.hasData);
      if (!results.length) return { hasData: false, avgPct: null, avgReal: null, avgPlan: null, atingidas: 0, total: 0 };
      const avgPct = results.reduce((a, b) => a + b.pct, 0) / results.length;
      const avgReal = results.reduce((a, b) => a + b.r, 0) / results.length;
      const avgPlan = results.reduce((a, b) => a + b.p, 0) / results.length;
      const atingidas = results.filter(x => x.atingida).length;
      return { hasData: true, avgPct, avgReal, avgPlan, atingidas, total: results.length };
    }

    function calcRulePointsForValue(val, ruleMetric, ruleCfg) {
      if (val === null || val === undefined || isNaN(val)) return { pts: 0, tier: 'none' };
      const vNorm = ruleMetric.isPct ? toPctScale(Number(val)) : Number(val);
      const n2 = Number(ruleMetric.n2);
      const ptsMeta = Number(ruleCfg.tier2Pts) || 100;
      if (ruleMetric.bomPara === '+') {
        if (vNorm >= n2) return { pts: ptsMeta, tier: 'prata' };
        return { pts: 0, tier: 'none' };
      } else {
        if (vNorm <= n2) return { pts: ptsMeta, tier: 'prata' };
        return { pts: 0, tier: 'none' };
      }
    }

    function calcSectorQuarterSummary(sec, qId, useActiveFilter = false) {
      const stratInds = sec.indicators.filter(i => i.tier === 'estrategico');
      const ruleCfg = STATE.rules[sec.id]?.[qId] || { tier1Pts: 100, tier2Pts: 100, tier3Pts: 100, metrics: [] };
      let pctSum = 0, pctCount = 0, deliveredCount = 0, evalCount = 0;
      let totalPts = 0, maxPts = 0;

      stratInds.forEach(ind => {
        const qRes = calcIndicatorQuarter(ind, qId, useActiveFilter);
        if (qRes.hasData) {
          pctSum += Math.min(qRes.avgPct, 200);
          pctCount++;
          evalCount++;
          if (qRes.avgPct >= 100) deliveredCount++;

          const rm = ruleCfg.metrics.find(m => m.name === ind.name);
          if (rm) {
            maxPts += (Number(ruleCfg.tier2Pts) || 100);
            totalPts += calcRulePointsForValue(qRes.avgReal, rm, ruleCfg).pts;
          }
        }
      });

      const avgPct = pctCount ? pctSum / pctCount : 0;
      const deliveryRate = evalCount ? (deliveredCount / evalCount) * 100 : 0;
      return {
        sectorId: sec.id,
        name: sec.name,
        code: sec.code,
        leader: sec.leader,
        owner: !!sec.owner,
        avgPct,
        deliveryRate,
        deliveredCount,
        evalCount,
        totalPts,
        maxPts
      };
    }

    function formatVal(val, isPct) {
      if (val === null || val === undefined || isNaN(val)) return '—';
      if (isPct) {
        const pctNum = val <= 2 ? val * 100 : val;
        return pctNum.toFixed(2).replace('.', ',') + '%';
      }
      if (Number.isInteger(val)) return val.toLocaleString('pt-BR');
      return val.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }

    // =========================================================================
    // 3. TELA DE PERFIS (DISNEY+ / NETFLIX STYLE) & AUTENTICAÇÃO
    // =========================================================================
    function renderProfileSelectionScreen() {
      const row = document.getElementById('disneyProfilesRow');
      const profs = Object.values(STATE.profiles);
      row.innerHTML = profs.map((p, idx) => {
        const floatCls = `float-avatar-${(idx % 4) + 1}`;
        const avatarInner = p.photo
          ? `<img src="${p.photo}" alt="${p.name}" class="w-full h-full object-cover">`
          : `<div class="w-full h-full bg-gradient-to-br ${p.color} flex items-center justify-center text-2xl sm:text-3xl font-black text-white">${p.initials}</div>`;
        const isViewer = !!p.isReadonly;
        const clickFn = isViewer ? `quickEnterViewer()` : `openProfileAuth('${p.id}')`;
        const subLabel = isViewer ? 'EQUIPE' : (p.isMaster ? 'Master • Gente e Gestão' : p.badge);
        return `
          <div class="group flex flex-col items-center cursor-pointer ${floatCls} w-28 sm:w-32" onclick="${clickFn}">
            <div class="relative">
              <div class="disney-circle w-24 h-24 sm:w-28 sm:h-28 md:w-32 md:h-32 bg-slate-900">
                ${avatarInner}
              </div>
            </div>
            <span class="text-slate-300 group-hover:text-white font-medium text-sm sm:text-base transition-colors mt-3 text-center leading-tight">
              ${p.name}
            </span>
            <span class="text-[11px] text-slate-400 font-normal block text-center mt-0.5 leading-tight">
              ${subLabel}
            </span>
            ${isViewer ? `<span class="mt-1.5 inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-semibold bg-amber-950/80 text-amber-300 border border-amber-500/40">Somente leitura</span>` : ''}
          </div>
        `;
      }).join('');
      lucide.createIcons();
    }

    function openProfilePhotoEdit(profileId) {
      const p = STATE.profiles[profileId];
      if (!p) return;
      const inp = document.createElement('input');
      inp.type = 'file';
      inp.accept = 'image/*';
      inp.onchange = (ev) => {
        const file = ev.target.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = (e) => {
          const img = new Image();
          img.onload = () => {
            const canvas = document.createElement('canvas');
            const size = 256;
            canvas.width = size; canvas.height = size;
            const ctx = canvas.getContext('2d');
            const minSide = Math.min(img.width, img.height);
            const sx = (img.width - minSide) / 2;
            const sy = (img.height - minSide) / 2;
            ctx.drawImage(img, sx, sy, minSide, minSide, 0, 0, size, size);
            p.photo = canvas.toDataURL('image/jpeg', 0.85);
            saveState();
            renderProfileSelectionScreen();
            showToast(`Foto de ${p.name} atualizada!`);
          };
          img.src = e.target.result;
        };
        reader.readAsDataURL(file);
      };
      inp.click();
    }

        var pendingCinemaProfile = null;
    var cinemaClosingTriggered = false;

    function openProfileAuth(profileId) {
      PENDING_AUTH_ID = profileId;
      const p = STATE.profiles[profileId];
      const av = document.getElementById('authCardAvatar');
      if (p.photo) {
        av.innerHTML = `<img src="${p.photo}" alt="${p.name}" class="w-full h-full object-cover">`;
      } else {
        av.innerHTML = `<div class="w-full h-full bg-gradient-to-br ${p.color} flex items-center justify-center">${p.initials}</div>`;
      }
      document.getElementById('authModalName').textContent = p.name;
      document.getElementById('authModalRole').textContent = p.role;
      document.getElementById('netflixAuthPassword').value = '';
      document.getElementById('authErrorText').classList.add('hidden');
      toggleResetPasswordView(false);
      document.getElementById('netflixProfilesView').classList.add('hidden');
      document.getElementById('netflixAuthView').classList.remove('hidden');
      setTimeout(() => document.getElementById('netflixAuthPassword').focus(), 80);
      lucide.createIcons();
    }

    function toggleResetPasswordView(showReset) {
      const authForm = document.getElementById('netflixAuthForm');
      const resetForm = document.getElementById('netflixResetForm');
      const err = document.getElementById('resetErrorText');
      if (err) err.classList.add('hidden');
      if (showReset) {
        if (authForm) authForm.classList.add('hidden');
        if (resetForm) resetForm.classList.remove('hidden');
        document.getElementById('resetAuthMasterOrOld').value = '';
        document.getElementById('resetAuthNewPass').value = '';
        document.getElementById('resetAuthConfirmPass').value = '';
        setTimeout(() => document.getElementById('resetAuthMasterOrOld').focus(), 60);
      } else {
        if (resetForm) resetForm.classList.add('hidden');
        if (authForm) authForm.classList.remove('hidden');
      }
    }

    function handleResetPasswordSubmit(e) {
      e.preventDefault();
      const p = STATE.profiles[PENDING_AUTH_ID];
      if (!p) return;
      const authCode = document.getElementById('resetAuthMasterOrOld').value.trim();
      const newPass = document.getElementById('resetAuthNewPass').value.trim();
      const confPass = document.getElementById('resetAuthConfirmPass').value.trim();
      const err = document.getElementById('resetErrorText');
      const validMasters = [
        p.password,
        STATE.profiles.master_diego?.password,
        STATE.profiles.master_leonan?.password,
        'ateky2026'
      ].filter(Boolean);
      if (!validMasters.includes(authCode)) {
        err.textContent = 'Senha atual ou Senha Master inválida.';
        err.classList.remove('hidden');
        return;
      }
      if (newPass.length < 4) {
        err.textContent = 'A nova senha deve ter pelo menos 4 caracteres.';
        err.classList.remove('hidden');
        return;
      }
      if (newPass !== confPass) {
        err.textContent = 'As senhas digitadas não conferem.';
        err.classList.remove('hidden');
        return;
      }
      p.password = newPass;
      saveState();
      toggleResetPasswordView(false);
      document.getElementById('netflixAuthPassword').value = newPass;
      showToast(`Senha de ${p.name} redefinida com sucesso!`);
    }

    function closeAuthModal() {
      document.getElementById('netflixAuthView').classList.add('hidden');
      document.getElementById('netflixProfilesView').classList.remove('hidden');
    }

    function fillDemoPassword() {
      if (!PENDING_AUTH_ID) return;
      document.getElementById('netflixAuthPassword').value = STATE.profiles[PENDING_AUTH_ID].password;
    }

    function togglePasswordVisibility(inputId) {
      const el = document.getElementById(inputId);
      el.type = el.type === 'password' ? 'text' : 'password';
    }

    function handleNetflixAuthSubmit(e) {
      e.preventDefault();
      const p = STATE.profiles[PENDING_AUTH_ID];
      const typed = document.getElementById('netflixAuthPassword').value.trim();
      if (typed !== p.password) {
        const err = document.getElementById('authErrorText');
        err.textContent = 'Senha incorreta. Tente novamente.';
        err.classList.remove('hidden');
        return;
      }
      playCinemaIntro(p);
    }

    function quickEnterViewer() {
      playCinemaIntro(STATE.profiles.viewer);
    }

    function playCinemaIntro(profile) {
      pendingCinemaProfile = profile;
      cinemaClosingTriggered = false;
      const overlay = document.getElementById('cinemaIntroOverlay');
      const video = document.getElementById('cinemaVideo');
      const trans = document.getElementById('cinemaCenterTransition');
      const pLeft = document.getElementById('cinemaPanelLeft');
      const pRight = document.getElementById('cinemaPanelRight');
      const seam = document.getElementById('cinemaCenterSeam');

      if (trans) trans.classList.add('hidden');
      if (pLeft) pLeft.style.transform = 'translateX(-100%)';
      if (pRight) pRight.style.transform = 'translateX(100%)';
      if (seam) seam.style.opacity = '0';

      if (video) {
        video.classList.remove('cinema-video-iris-close');
        video.currentTime = 0;
        video.muted = false;
        const pPlay = video.play();
        if (pPlay && pPlay.catch) {
          pPlay.catch(() => {
            video.muted = true;
            video.play().catch(() => {
              // Fallback: se o vídeo não existir na pasta, faz direto o efeito cortina
              triggerCinemaClosingFilter();
            });
          });
        }
        video.ontimeupdate = () => {
          if (video.currentTime >= 5.1 && !cinemaClosingTriggered) triggerCinemaClosingFilter();
        };
        video.onended = () => {
          if (!cinemaClosingTriggered) triggerCinemaClosingFilter();
        };
        video.onerror = () => {
          if (!cinemaClosingTriggered) triggerCinemaClosingFilter();
        };
      }

      overlay.classList.remove('hidden');
      overlay.classList.remove('cinema-slid-in');
      void overlay.offsetHeight;
      requestAnimationFrame(() => overlay.classList.add('cinema-slid-in'));
    }

    function triggerCinemaClosingFilter() {
      if (cinemaClosingTriggered) return;
      cinemaClosingTriggered = true;
      const video = document.getElementById('cinemaVideo');
      const overlay = document.getElementById('cinemaIntroOverlay');
      const trans = document.getElementById('cinemaCenterTransition');
      const pLeft = document.getElementById('cinemaPanelLeft');
      const pRight = document.getElementById('cinemaPanelRight');
      const seam = document.getElementById('cinemaCenterSeam');

      if (video) video.classList.add('cinema-video-iris-close');
      if (trans && pLeft && pRight) {
        trans.classList.remove('hidden');
        requestAnimationFrame(() => {
          pLeft.style.transform = 'translateX(0)';
          pRight.style.transform = 'translateX(0)';
        });
        if (seam) setTimeout(() => { seam.style.opacity = '1'; }, 320);
      }

      setTimeout(() => {
        if (video) {
          video.pause();
          video.ontimeupdate = null;
          video.onended = null;
        }
        if (overlay) {
          overlay.classList.add('hidden');
          overlay.classList.remove('cinema-slid-in');
        }
        if (pendingCinemaProfile) {
          const prof = pendingCinemaProfile;
          pendingCinemaProfile = null;
          enterAppAs(prof);
        }
        setTimeout(() => {
          if (seam) seam.style.opacity = '0';
          if (pLeft) pLeft.style.transform = 'translateX(-100%)';
          if (pRight) pRight.style.transform = 'translateX(100%)';
          setTimeout(() => {
            if (trans) trans.classList.add('hidden');
            if (video) video.classList.remove('cinema-video-iris-close');
          }, 700);
        }, 180);
      }, 650);
    }

    function skipCinemaIntro(e) {
      if (e) { e.stopPropagation(); e.preventDefault(); }
      triggerCinemaClosingFilter();
    }

    document.addEventListener('keydown', (e) => {
      const overlay = document.getElementById('cinemaIntroOverlay');
      if (overlay && !overlay.classList.contains('hidden')) {
        if (e.key === 'Escape' || e.key === ' ' || e.key === 'Enter') {
          e.preventDefault();
          skipCinemaIntro();
        }
      }
    });

    const SESSION_STORAGE_KEY = 'ateky_session_v1';

    function saveSessionState() {
      if (!CURRENT_USER) return;
      localStorage.setItem(SESSION_STORAGE_KEY, JSON.stringify({
        userId: CURRENT_USER.id,
        quarter: ACTIVE_QUARTER,
        month: ACTIVE_MONTH,
        mainTab: ACTIVE_MAIN_TAB,
        sectorTab: ACTIVE_SECTOR_TAB
      }));
    }

    function enterAppAs(profile, isRestore = false) {
      CURRENT_USER = profile;
      document.getElementById('netflixAuthView').classList.add('hidden');
      document.getElementById('netflixProfilesView').classList.remove('hidden');
      document.getElementById('netflixProfileScreen').classList.add('hidden');
      document.getElementById('mainApp').classList.remove('hidden');

      if (!isRestore) {
        if (!profile.isMaster && !profile.isReadonly && profile.sectorScope !== 'all') {
          ACTIVE_SECTOR_TAB = profile.sectorScope;
        } else {
          ACTIVE_SECTOR_TAB = 'overview';
        }
      }

      document.getElementById('headerAvatar').className = `w-9 h-9 rounded-xl bg-gradient-to-br ${profile.color} text-white font-bold flex items-center justify-center text-sm shadow-sm overflow-hidden`;
      if (profile.photo) {
        document.getElementById('headerAvatar').innerHTML = `<img src="${profile.photo}" alt="${profile.name}" class="w-full h-full object-cover">`;
      } else {
        document.getElementById('headerAvatar').textContent = profile.initials;
      }
      document.getElementById('headerUserName').textContent = profile.name;
      document.getElementById('headerUserBadge').textContent = profile.badge;
      document.getElementById('dropUserName').textContent = profile.name;
      document.getElementById('dropUserRole').textContent = profile.role;
      const hp = document.getElementById('heroProfilePillText');
      if (hp) hp.textContent = `Perfil: ${profile.name} (${profile.badge})`;

      const isRo = !!profile.isReadonly;
      document.getElementById('btnQuickLaunchMonth').classList.toggle('hidden', isRo);

      populateSelects();
      renderLastModifiedBanner();
      switchQuarter(ACTIVE_QUARTER);
      switchMainTab(ACTIVE_MAIN_TAB || 'dashboard');
      saveSessionState();
      lucide.createIcons();
    }

    function switchProfileScreen() {
      CURRENT_USER = null;
      localStorage.removeItem(SESSION_STORAGE_KEY);
      document.getElementById('profileDropdown').classList.add('hidden');
      document.getElementById('mainApp').classList.add('hidden');
      document.getElementById('netflixProfileScreen').classList.remove('hidden');
      renderProfileSelectionScreen();
    }

    function toggleProfileMenu() {
      document.getElementById('profileDropdown').classList.toggle('hidden');
    }

    // =========================================================================
    // 4. NAVEGAÇÃO DE TRIMESTRES & ABAS PRINCIPAIS
    // =========================================================================
    const MONTH_FULL_NAMES = {
      JAN: 'Janeiro', FEV: 'Fevereiro', MAR: 'Março', ABR: 'Abril', MAI: 'Maio', JUN: 'Junho',
      JUL: 'Julho', AGO: 'Agosto', SET: 'Setembro', OUT: 'Outubro', NOV: 'Novembro', DEZ: 'Dezembro'
    };

    function getActivePeriodMonths() {
      if (ACTIVE_MONTH !== 'ALL') return [ACTIVE_MONTH];
      return QUARTERS[ACTIVE_QUARTER].months;
    }

    function getActivePeriodLabel() {
      if (ACTIVE_MONTH !== 'ALL') return `${MONTH_FULL_NAMES[ACTIVE_MONTH] || ACTIVE_MONTH} (${QUARTERS[ACTIVE_QUARTER].short})`;
      return QUARTERS[ACTIVE_QUARTER].label;
    }

    function populateMonthFilterSelect() {
      const sel = document.getElementById('monthFilterSelect');
      if (!sel) return;
      const qMonths = getActivePeriodMonths();
      const allMonths = ['JAN','FEV','MAR','ABR','MAI','JUN','JUL','AGO','SET','OUT','NOV','DEZ'];
      let opts = `<option value="ALL">Trimestre Completo (${qMonths.join('–')})</option>`;
      opts += `<optgroup label="Meses do ${QUARTERS[ACTIVE_QUARTER].short}">`;
      opts += qMonths.map(m => `<option value="${m}">${MONTH_FULL_NAMES[m]} (${m})</option>`).join('');
      opts += `</optgroup><optgroup label="Todos os Meses (2026)">`;
      opts += allMonths.filter(m => !qMonths.includes(m)).map(m => `<option value="${m}">${MONTH_FULL_NAMES[m]} (${m})</option>`).join('');
      opts += `</optgroup>`;
      sel.innerHTML = opts;
      sel.value = ACTIVE_MONTH;
    }

    function switchMonthFilter(mVal) {
      ACTIVE_MONTH = mVal || 'ALL';
      if (ACTIVE_MONTH !== 'ALL') {
        const foundQ = Object.keys(QUARTERS).find(q => QUARTERS[q].months.includes(ACTIVE_MONTH));
        if (foundQ && foundQ !== ACTIVE_QUARTER) {
          ACTIVE_QUARTER = foundQ;
          updateQuarterButtonsUI();
          populateMonthFilterSelect();
        }
      }
      document.getElementById('activeQuarterBadge').textContent = `Período Ativo: ${getActivePeriodLabel()}`;
      renderCurrentTab();
      saveSessionState();
    }

    function updateQuarterButtonsUI() {
      const qSel = document.getElementById('quarterFilterSelect');
      if (qSel) qSel.value = ACTIVE_QUARTER;
    }

    function switchQuarter(qId) {
      ACTIVE_QUARTER = qId;
      if (ACTIVE_MONTH !== 'ALL' && !QUARTERS[qId].months.includes(ACTIVE_MONTH)) {
        ACTIVE_MONTH = 'ALL';
      }
      updateQuarterButtonsUI();
      populateMonthFilterSelect();
      document.getElementById('activeQuarterBadge').textContent = `Período Ativo: ${getActivePeriodLabel()}`;
      renderCurrentTab();
      saveSessionState();
    }

    function switchMainTab(tabId) {
      ACTIVE_MAIN_TAB = tabId;
      ['dashboard', 'reguas', 'historico', 'grade', 'links'].forEach(t => {
        document.getElementById(`view-${t}`).classList.toggle('hidden', t !== tabId);
        const btn = document.getElementById(`mtab-${t}`);
        if (t === tabId) {
          btn.className = 'mtab px-2.5 py-1.5 rounded-xl text-[11px] font-extrabold bg-gradient-to-r from-slate-200 via-slate-100 to-sky-100 text-slate-900 border border-slate-300/90 shadow-sm transition whitespace-nowrap flex items-center gap-1';
        } else {
          btn.className = 'mtab px-2.5 py-1.5 rounded-xl text-[11px] font-bold text-slate-600 border border-transparent hover:bg-slate-100 hover:text-slate-900 transition whitespace-nowrap flex items-center gap-1';
        }
      });
      renderCurrentTab();
      saveSessionState();
    }

    function renderCurrentTab() {
      if (ACTIVE_MAIN_TAB === 'dashboard') renderDashboardView();
      else if (ACTIVE_MAIN_TAB === 'reguas') renderRulesEditor();
      else if (ACTIVE_MAIN_TAB === 'historico') renderHighlightsView();
      else if (ACTIVE_MAIN_TAB === 'grade') renderGridEditor();
      else if (ACTIVE_MAIN_TAB === 'links') renderLinksView();
      lucide.createIcons();
    }

    function populateSelects() {
      const secOpts = STATE.sectors.map(s => `<option value="${s.id}">${s.code}. ${s.name} (${s.leader})</option>`).join('');
      document.getElementById('ruleSectorSelect').innerHTML = secOpts;
      document.getElementById('gradeSectorSelect').innerHTML = secOpts;
      document.getElementById('lmSectorSelect').innerHTML = secOpts;
      if (CURRENT_USER && !CURRENT_USER.isMaster && CURRENT_USER.sectorScope !== 'all') {
        document.getElementById('ruleSectorSelect').value = CURRENT_USER.sectorScope;
        document.getElementById('gradeSectorSelect').value = CURRENT_USER.sectorScope;
        document.getElementById('lmSectorSelect').value = CURRENT_USER.sectorScope;
      }
      const allMonths = ['JAN','FEV','MAR','ABR','MAI','JUN','JUL','AGO','SET','OUT','NOV','DEZ'];
      document.getElementById('lmMonthSelect').innerHTML = allMonths.map(m => `<option value="${m}">${m} / 2026</option>`).join('');
      const annSel = document.getElementById('annualChartSectorSelect');
      if (annSel) {
        annSel.innerHTML = `<option value="ALL" class="text-slate-900">Média Geral Ateky (Todos Setores)</option>` +
          STATE.sectors.map(s => `<option value="${s.id}" class="text-slate-900">${s.code}. ${s.name}</option>`).join('');
      }
    }

    // =========================================================================
    // 5. DASHBOARD & ABAS POR SETOR (IGUAL À PLANILHA)
    // =========================================================================
    function renderDashboardView() {
      const summaries = STATE.sectors.map(s => calcSectorQuarterSummary(s, ACTIVE_QUARTER, true));
      const ranked = [...summaries].sort((a, b) => b.avgPct - a.avgPct);
      const topSector = ranked[0];
      const overallPct = summaries.reduce((a, b) => a + b.avgPct, 0) / summaries.length;
      const totalDelivered = summaries.reduce((a, b) => a + b.deliveredCount, 0);
      const totalEval = summaries.reduce((a, b) => a + b.evalCount, 0);

      // Metas estratégicas do trimestre
      const qStrat = STATE.strategicQuarters[ACTIVE_QUARTER] || [];
      const findStratVal = (kw) => {
        const item = qStrat.find(x => x.name.toUpperCase().includes(kw));
        if (!item) return null;
        const vals = Object.values(item.values).filter(v => v !== null);
        return vals.length ? vals[vals.length - 1] : null;
      };
      const clientesAtivos = findStratVal('CLIENTES ATIVOS');
      const novasVendas = findStratVal('NOVAS VENDAS');

      const deltaPct = overallPct - 100;
      const deltaTxt = (deltaPct >= 0 ? '+' : '') + deltaPct.toFixed(1) + '%';
      const topPtsFmt = topSector ? Number(topSector.totalPts).toLocaleString('pt-BR') : '0';
      const topBarPct = topSector ? Math.min(topSector.avgPct, 100) : 0;

      document.getElementById('executiveKpiRow').innerHTML = `
        <div class="app-card rounded-2xl p-5 bg-white">
          <div class="flex items-start justify-between">
            <div>
              <div class="text-xs font-extrabold text-slate-800">Média Trimestral</div>
              <div class="text-[11px] text-slate-400 font-medium">Desempenho Geral do Período</div>
            </div>
            <span class="w-8 h-8 rounded-xl bg-sky-50 border border-sky-100 text-sky-600 flex items-center justify-center"><i data-lucide="trending-up" class="w-4 h-4"></i></span>
          </div>
          <div class="mt-3 flex items-center gap-3">
            <div class="flex items-baseline gap-1.5">
              <span class="text-3xl font-black text-slate-900">${overallPct.toFixed(1)}%</span>
              <span class="text-xs font-semibold text-slate-400">geral</span>
            </div>
            <svg class="w-16 h-5 text-slate-400" viewBox="0 0 64 20" fill="none">
              <path d="M2 16 Q16 14 28 11 T58 6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
              <circle cx="58" cy="6" r="2.5" fill="currentColor"/>
            </svg>
          </div>
          <div class="mt-3 inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full ${overallPct >= 100 ? 'bg-emerald-50 text-emerald-700 border border-emerald-200' : 'bg-amber-50 text-amber-700 border border-amber-200'} text-[11px] font-bold">
            <i data-lucide="${overallPct >= 100 ? 'check' : 'clock'}" class="w-3 h-3"></i> ${overallPct >= 100 ? `Acima da Meta (${deltaTxt})` : `Em Acompanhamento (${deltaTxt})`}
          </div>
        </div>

        <div class="app-card rounded-2xl p-5 bg-white">
          <div class="flex items-start justify-between">
            <div>
              <div class="text-xs font-extrabold text-slate-800">Setor Destaque (${QUARTERS[ACTIVE_QUARTER].short})</div>
              <div class="text-[11px] text-slate-400 font-medium">Melhor Performance do Trimestre</div>
            </div>
            <span class="w-8 h-8 rounded-xl bg-amber-50 border border-amber-100 text-amber-600 flex items-center justify-center"><i data-lucide="trophy" class="w-4 h-4"></i></span>
          </div>
          <div class="mt-3 flex items-center gap-2">
            <span class="text-lg font-black text-slate-900 truncate">${topSector ? topSector.code + '. ' + topSector.name : '—'}</span>
            <span class="w-5 h-5 rounded-full bg-amber-100 text-amber-600 flex items-center justify-center shrink-0"><i data-lucide="award" class="w-3 h-3"></i></span>
          </div>
          <div class="mt-1.5 flex items-center gap-3">
            <span class="text-xs font-extrabold text-amber-700 shrink-0">${topSector ? topSector.avgPct.toFixed(1) + '% • ' + topPtsFmt + ' pts' : ''}</span>
            <div class="w-24 h-1.5 rounded-full bg-slate-100 overflow-hidden"><div class="h-full rounded-full bg-amber-400" style="width:${topBarPct}%"></div></div>
          </div>
          <div class="mt-2.5 text-[11px] text-slate-500 font-medium">Líder: ${topSector ? topSector.leader : '—'}</div>
        </div>
      `;

      // Bento Grid Compacto dos Setores (Painéis em Blocos)
      const tabsBar = document.getElementById('sectorTabsBar');
      const overviewActive = ACTIVE_SECTOR_TAB === 'overview';
      let tabsHtml = `
        <button onclick="selectSectorTab('overview', true)" class="text-left px-3 py-2 rounded-xl transition flex flex-col justify-between gap-1.5 border ${overviewActive ? 'bg-slate-900 text-white border-slate-900 shadow-md ring-2 ring-sky-400/50' : 'bg-white text-slate-800 border-slate-200 hover:border-sky-300 hover:shadow-sm'}">
          <div class="flex items-center justify-between gap-2 w-full">
            <div class="flex items-center gap-1.5 min-w-0">
              <span class="w-5 h-5 rounded-md ${overviewActive ? 'bg-sky-500/20 text-sky-300' : 'bg-sky-50 text-sky-600'} flex items-center justify-center shrink-0"><i data-lucide="globe" class="w-3 h-3"></i></span>
              <span class="text-[11px] font-black truncate">Metas Estratégicas</span>
            </div>
            <span class="text-[11px] font-black shrink-0 ${overviewActive ? 'text-sky-300' : 'text-sky-700'}">${overallPct.toFixed(1)}%</span>
          </div>
          <div class="w-full h-1 rounded-full overflow-hidden ${overviewActive ? 'bg-white/15' : 'bg-slate-100'}">
            <div class="h-full rounded-full ${overallPct >= 100 ? 'bg-sky-400' : 'bg-sky-500'}" style="width: ${Math.min(overallPct, 100)}%"></div>
          </div>
        </button>
      `;
      STATE.sectors.forEach(sec => {
        const isAct = ACTIVE_SECTOR_TAB === sec.id;
        const sum = summaries.find(x => x.sectorId === sec.id) || { avgPct: 0 };
        const pct = sum.avgPct || 0;
        const barColor = pct >= 100 ? 'bg-emerald-500' : pct >= 80 ? 'bg-amber-400' : 'bg-rose-500';
        const pctColor = isAct ? (pct >= 100 ? 'text-emerald-300' : pct >= 80 ? 'text-sky-300' : 'text-rose-300') : (pct >= 100 ? 'text-emerald-600' : pct >= 80 ? 'text-sky-600' : 'text-rose-600');
        tabsHtml += `
          <button onclick="selectSectorTab('${sec.id}', true)" class="text-left px-3 py-2 rounded-xl transition flex flex-col justify-between gap-1.5 border ${isAct ? 'bg-slate-900 text-white border-slate-900 shadow-md ring-2 ring-sky-400/50' : 'bg-white text-slate-800 border-slate-200 hover:border-sky-300 hover:shadow-sm'}">
            <div class="flex items-center justify-between gap-1.5 w-full">
              <div class="flex items-center gap-1 min-w-0">
                <span class="text-[11px] font-black truncate">${sec.code}. ${sec.name}</span>
                ${sec.owner ? '<span class="px-1.5 py-0.5 rounded bg-amber-400 text-slate-950 text-[8px] font-black shrink-0">DONO</span>' : ''}
              </div>
              <span class="text-[11px] font-black shrink-0 ${pctColor}">${pct.toFixed(1)}%</span>
            </div>
            <div class="w-full h-1 rounded-full overflow-hidden ${isAct ? 'bg-white/15' : 'bg-slate-100'}">
              <div class="h-full rounded-full ${barColor}" style="width: ${Math.min(pct, 100)}%"></div>
            </div>
          </button>
        `;
      });
      tabsBar.innerHTML = tabsHtml;

      const container = document.getElementById('sectorDetailContainer');
      if (ACTIVE_SECTOR_TAB === 'overview') {
        renderOverviewSection(container, summaries, qStrat);
      } else {
        const sec = STATE.sectors.find(s => s.id === ACTIVE_SECTOR_TAB);
        if (sec) renderSingleSectorSection(container, sec);
      }
    }

    function selectSectorTab(tabId, shouldScroll = false) {
      ACTIVE_SECTOR_TAB = tabId;
      saveSessionState();
      renderDashboardView();
      lucide.createIcons();
      if (shouldScroll) {
        const el = document.getElementById('sectorDetailContainer');
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }

    function renderOverviewSection(container, summaries, qStrat) {
      const qMonths = getActivePeriodMonths();
      container.innerHTML = `
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div class="lg:col-span-2 bg-white border border-slate-200 rounded-2xl p-5 shadow-sm">
            <div class="flex items-center justify-between mb-4">
              <h3 class="text-base font-extrabold text-slate-900">Metas Estratégicas Ateky — ${QUARTERS[ACTIVE_QUARTER].label}</h3>
              <span class="text-[11px] font-bold text-slate-400">Aba Oficial: Metas estratégicas ${QUARTERS[ACTIVE_QUARTER].short}</span>
            </div>
            <div class="overflow-x-auto">
              <table class="w-full text-left border-collapse">
                <thead>
                  <tr class="border-b border-slate-200 text-[11px] font-extrabold uppercase text-slate-500 bg-slate-50">
                    <th class="py-2.5 px-3">Indicador Estratégico</th>
                    ${qMonths.map(m => `<th class="py-2.5 px-3 text-right">${m}</th>`).join('')}
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-xs">
                  ${qStrat.map(item => {
                    const isPct = item.name.includes('%') || item.name.toUpperCase().includes('TAXA') || item.name.toUpperCase().includes('CHURN');
                    return `
                      <tr class="hover:bg-slate-50">
                        <td class="py-2 px-3 font-semibold text-slate-800">${item.name}</td>
                        ${qMonths.map(m => `<td class="py-2 px-3 text-right font-mono font-semibold text-slate-700">${formatVal(item.values[m], isPct)}</td>`).join('')}
                      </tr>
                    `;
                  }).join('')}
                </tbody>
              </table>
            </div>
          </div>

          <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm">
            <h3 class="text-base font-extrabold text-slate-900 mb-4">Resumo dos 9 Setores (${QUARTERS[ACTIVE_QUARTER].short})</h3>
            <div class="space-y-3">
              ${summaries.map(s => `
                <div onclick="selectSectorTab('${s.sectorId}')" class="p-3 rounded-xl border border-slate-200 hover:border-sky-300 hover:bg-sky-50/40 cursor-pointer transition">
                  <div class="flex items-center justify-between">
                    <span class="text-xs font-extrabold text-slate-900">${s.code}. ${s.name}</span>
                    <span class="text-xs font-black ${s.avgPct >= 100 ? 'text-emerald-600' : s.avgPct >= 80 ? 'text-sky-600' : 'text-rose-600'}">${s.avgPct.toFixed(1)}%</span>
                  </div>
                  <div class="flex items-center justify-between text-[11px] text-slate-500 mt-1">
                    <span>Líder: ${s.leader}</span>
                    <span class="font-bold text-amber-700">${s.totalPts} / ${s.maxPts} pts</span>
                  </div>
                  <div class="w-full h-1.5 bg-slate-100 rounded-full overflow-hidden mt-2">
                    <div class="h-full rounded-full ${s.avgPct >= 100 ? 'bg-emerald-500' : s.avgPct >= 80 ? 'bg-sky-500' : 'bg-rose-500'}" style="width: ${Math.min(s.avgPct, 100)}%"></div>
                  </div>
                </div>
              `).join('')}
            </div>
          </div>
        </div>
      `;
    }

    function renderSingleSectorSection(container, sec) {
      const qMonths = getActivePeriodMonths();
      const sum = calcSectorQuarterSummary(sec, ACTIVE_QUARTER, true);
      const sumTri = calcSectorQuarterSummary(sec, ACTIVE_QUARTER, false);
      const ruleCfg = STATE.rules[sec.id]?.[ACTIVE_QUARTER] || { tier1Pts: 200, tier2Pts: 100, tier3Pts: 50, metrics: [] };

      let filtered = sec.indicators.filter(i => {
        if (ACTIVE_TIER_FILTER !== 'all' && i.tier !== ACTIVE_TIER_FILTER) return false;
        if (SEARCH_QUERY && !i.name.toLowerCase().includes(SEARCH_QUERY.toLowerCase())) return false;
        return true;
      });

      container.innerHTML = `
        <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-4 pb-4 border-b border-slate-100">
            <div>
              <div class="flex items-center gap-2">
                <h2 class="text-xl font-black text-slate-900">${sec.code}. ${sec.name}</h2>
                ${sec.owner ? '<span class="px-2.5 py-0.5 rounded-full bg-amber-100 text-amber-800 text-[10px] font-black">SETOR DONO DO SITE</span>' : ''}
              </div>
              <p class="text-xs text-slate-500 mt-0.5">Líder Responsável: <strong class="text-slate-800">${sec.leader}</strong> &bull; Planilha: <code class="bg-slate-100 px-1.5 py-0.5 rounded">${sec.sheet}</code></p>
            </div>
            <div class="flex flex-wrap items-center gap-3">
              <div class="px-3.5 py-2 rounded-xl bg-sky-50 border border-sky-200 text-center">
                <div class="text-[10px] font-bold uppercase text-sky-600">Ciclo (${ACTIVE_MONTH !== 'ALL' ? ACTIVE_MONTH : QUARTERS[ACTIVE_QUARTER].short})</div>
                <div class="text-lg font-black text-sky-900">${sum.avgPct.toFixed(1)}%</div>
              </div>
              <div class="px-3.5 py-2 rounded-xl bg-indigo-50 border border-indigo-200 text-center">
                <div class="text-[10px] font-bold uppercase text-indigo-600">Média ${QUARTERS[ACTIVE_QUARTER].short} (3 meses)</div>
                <div class="text-lg font-black text-indigo-900">${sumTri.avgPct.toFixed(1)}%</div>
              </div>
              <div class="px-3.5 py-2 rounded-xl bg-emerald-50 border border-emerald-200 text-center">
                <div class="text-[10px] font-bold uppercase text-emerald-600">Metas Entregues</div>
                <div class="text-lg font-black text-emerald-900">${sum.deliveredCount} / ${sum.evalCount}</div>
              </div>
              <div class="px-3.5 py-2 rounded-xl bg-amber-50 border border-amber-200 text-center">
                <div class="text-[10px] font-bold uppercase text-amber-600">Pontuação Régua (${QUARTERS[ACTIVE_QUARTER].short})</div>
                <div class="text-lg font-black text-amber-900">${sum.totalPts} <span class="text-xs font-semibold opacity-70">/ ${sum.maxPts} pts</span></div>
              </div>
            </div>
          </div>

          <!-- Filtros -->
          <div class="flex flex-wrap items-center justify-between gap-3">
            <div class="flex items-center gap-1.5">
              <button onclick="setTierFilter('all')" class="px-3 py-1.5 rounded-xl text-xs font-bold ${ACTIVE_TIER_FILTER==='all'?'bg-slate-900 text-white':'bg-slate-100 text-slate-600'}">Todos (${sec.indicators.length})</button>
              <button onclick="setTierFilter('estrategico')" class="px-3 py-1.5 rounded-xl text-xs font-bold ${ACTIVE_TIER_FILTER==='estrategico'?'bg-sky-600 text-white':'bg-slate-100 text-slate-600'}">Estratégicos</button>
              <button onclick="setTierFilter('tatico')" class="px-3 py-1.5 rounded-xl text-xs font-bold ${ACTIVE_TIER_FILTER==='tatico'?'bg-indigo-600 text-white':'bg-slate-100 text-slate-600'}">Táticos</button>
              ${sec.indicators.some(i => i.tier === 'acompanhamento') ? `<button onclick="setTierFilter('acompanhamento')" class="px-3 py-1.5 rounded-xl text-xs font-bold ${ACTIVE_TIER_FILTER==='acompanhamento'?'bg-amber-600 text-white':'bg-slate-100 text-slate-600'}">Acompanhamento</button>` : ''}
            </div>
            <div class="flex items-center gap-2">
              <input type="text" value="${SEARCH_QUERY}" oninput="setSearchQuery(this.value)" placeholder="Buscar indicador..." class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold w-56 focus:outline-none focus:border-sky-500">
              <button onclick="openPresentationModal('${sec.id}')" class="px-3 py-1.5 rounded-xl bg-amber-50 hover:bg-amber-100 text-amber-800 border border-amber-200 text-xs font-bold flex items-center gap-1"><i data-lucide="presentation" class="w-3.5 h-3.5"></i> Apresentar Setor (Estratégicos)</button>
              <button onclick="openLaunchMonthForSector('${sec.id}')" class="px-3 py-1.5 rounded-xl bg-sky-50 hover:bg-sky-100 text-sky-700 border border-sky-200 text-xs font-bold">+ Lançar Mês</button>
            </div>
          </div>

          <!-- Tabela do Setor -->
          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse">
              <thead>
                <tr class="border-b border-slate-200 text-[10px] font-extrabold uppercase text-slate-500 bg-slate-50">
                  <th class="py-2.5 px-3">Indicador</th>
                  <th class="py-2.5 px-2 text-center">Nível</th>
                  <th class="py-2.5 px-2 text-center">Situação Atual</th>
                  <th class="py-2.5 px-2 text-center">Bom</th>
                  ${qMonths.map(m => `<th class="py-2.5 px-2 text-center border-l border-slate-200">${m} (Plan / Real / %)</th>`).join('')}
                  <th class="py-2.5 px-3 text-right border-l border-slate-200">Média ${ACTIVE_MONTH !== 'ALL' ? ACTIVE_MONTH : QUARTERS[ACTIVE_QUARTER].short}</th>
                  <th class="py-2.5 px-3 text-center">Régua Pts</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-xs">
                ${(() => {
                  let lastGrp = null;
                  return filtered.map(ind => {
                    let grpHeader = '';
                    if (ind.group !== lastGrp) {
                      lastGrp = ind.group;
                      const isStratGrp = ind.tier === 'estrategico';
                      const isAcompGrp = ind.tier === 'acompanhamento';
                      grpHeader = `
                        <tr class="${isStratGrp ? 'bg-sky-50/90 border-y border-sky-200' : isAcompGrp ? 'bg-amber-50/80 border-y border-amber-200' : 'bg-slate-100/90 border-y border-slate-200'}">
                          <td colspan="9" class="py-2 px-3">
                            <div class="flex items-center justify-between">
                              <span class="text-[11px] font-black uppercase tracking-wider ${isStratGrp ? 'text-sky-800' : isAcompGrp ? 'text-amber-800' : 'text-slate-700'}">${isAcompGrp ? 'Acompanhamento Geral' : ind.group}</span>
                              <span class="text-[10px] font-bold ${isStratGrp ? 'text-sky-600' : isAcompGrp ? 'text-amber-700' : 'text-slate-500'}">${isStratGrp ? 'Bloco Estratégico' : isAcompGrp ? 'Somente Acompanhamento' : 'Bloco Tático'}</span>
                            </div>
                          </td>
                        </tr>
                      `;
                    }
                  const qRes = calcIndicatorQuarter(ind, ACTIVE_QUARTER, true);
                  const rm = ruleCfg.metrics.find(m => m.name === ind.name);
                  const rp = (qRes.hasData && rm) ? calcRulePointsForValue(qRes.avgReal, rm, ruleCfg) : { pts: 0, tier: 'none' };
                  const tierBadge = rp.tier === 'ouro' ? 'bg-amber-100 text-amber-800 border-amber-300' : rp.tier === 'prata' ? 'bg-slate-200 text-slate-800 border-slate-300' : rp.tier === 'bronze' ? 'bg-orange-100 text-orange-800 border-orange-200' : 'bg-slate-50 text-slate-400 border-slate-200';

                  const rowHtml = `
                    <tr class="hover:bg-slate-50/80">
                      <td class="py-2.5 px-3 font-semibold text-slate-800 max-w-xs">
                        <div>${ind.name}</div>
                        <div class="text-[10px] text-slate-400">${ind.group}</div>
                      </td>
                      <td class="py-2.5 px-2 text-center">
                        <span class="px-2 py-0.5 rounded-full text-[10px] font-bold ${ind.tier==='estrategico'?'bg-sky-100 text-sky-700':ind.tier==='acompanhamento'?'bg-amber-100 text-amber-700':'bg-slate-100 text-slate-600'}">${ind.tier==='estrategico'?'Estratégico':ind.tier==='acompanhamento'?'Acompanhamento':'Tático'}</span>
                      </td>
                      <td class="py-2.5 px-2 text-center font-mono font-bold text-slate-700 bg-amber-50/40">${ind.situacaoAtual !== null && ind.situacaoAtual !== undefined ? formatVal(ind.situacaoAtual, ind.isPct) : (ind.situacaoRaw || '—')}</td>
                      <td class="py-2.5 px-2 text-center font-black ${ind.bomPara==='+'?'text-emerald-600':'text-indigo-600'}">${ind.bomPara}</td>
                      ${qMonths.map(m => {
                        const mr = calcIndicatorMonth(ind, m);
                        if (!mr.hasData) {
                          const rawCell = ind.months[m];
                          if (rawCell && (rawCell.p !== null || rawCell.r !== null)) {
                            return `<td class="py-2 px-2 text-center border-l border-slate-100 text-[11px] text-slate-500">P: ${formatVal(rawCell.p, ind.isPct)}<br>R: ${formatVal(rawCell.r, ind.isPct)}</td>`;
                          }
                          return `<td class="py-2 px-2 text-center border-l border-slate-100 text-slate-300">—</td>`;
                        }
                        return `
                          <td class="py-2 px-2 text-center border-l border-slate-100 text-[11px]">
                            <div class="text-slate-500">P: ${formatVal(mr.p, ind.isPct)}</div>
                            <div class="font-bold text-slate-900">R: ${formatVal(mr.r, ind.isPct)}</div>
                            <div class="font-extrabold ${mr.atingida ? 'text-emerald-600' : 'text-rose-600'}">${mr.pct.toFixed(1)}%</div>
                          </td>
                        `;
                      }).join('')}
                      <td class="py-2.5 px-3 text-right border-l border-slate-100">
                        ${qRes.hasData ? `<span class="font-black ${qRes.avgPct>=100?'text-emerald-600':'text-rose-600'}">${qRes.avgPct.toFixed(1)}%</span>` : '<span class="text-slate-300">—</span>'}
                      </td>
                      <td class="py-2.5 px-3 text-center">
                        ${ind.tier === 'estrategico' && qRes.hasData ? `<span class="px-2 py-0.5 rounded-full border text-[10px] font-extrabold ${tierBadge}">${rp.pts} pts</span>` : '<span class="text-slate-300">—</span>'}
                      </td>
                    </tr>
                  `;
                  return grpHeader + rowHtml;
                  }).join('');
                })()}
              </tbody>
            </table>
          </div>
        </div>
      `;
    }

    function setTierFilter(t) { ACTIVE_TIER_FILTER = t; renderDashboardView(); lucide.createIcons(); }
    function setSearchQuery(q) { SEARCH_QUERY = q; renderDashboardView(); lucide.createIcons(); }

    // =========================================================================
    // 6. EDITOR DE RÉGUAS DOS 4 TRIMESTRES
    // =========================================================================
    function renderRulesEditor() {
      const secId = document.getElementById('ruleSectorSelect').value || STATE.sectors[0].id;
      const ruleCfg = STATE.rules[secId][ACTIVE_QUARTER];
      document.getElementById('ruleTier2Pts').value = ruleCfg.tier2Pts || 100;

      const isRo = CURRENT_USER?.isReadonly;
      document.getElementById('btnSaveRules').classList.toggle('hidden', !!isRo);
      document.getElementById('btnResetRules').classList.toggle('hidden', !!isRo);

      document.getElementById('rulesEditorTbody').innerHTML = ruleCfg.metrics.map((m, idx) => `
        <tr class="hover:bg-slate-50">
          <td class="py-2.5 px-3 font-bold text-slate-800">
            ${m.name}
            ${m.isPct ? '<span class="ml-1.5 px-1.5 py-0.5 rounded bg-sky-100 text-sky-700 text-[10px] font-black">MODO %</span>' : ''}
          </td>
          <td class="py-2.5 px-3">
            <select id="rm-bom-${idx}" class="border border-slate-200 rounded-lg px-2 py-1 font-bold" ${isRo?'disabled':''}>
              <option value="+" ${m.bomPara==='+'?'selected':''}>+ (Maior melhor)</option>
              <option value="-" ${m.bomPara==='-'?'selected':''}>- (Menor melhor)</option>
            </select>
          </td>
          <td class="py-2.5 px-3"><div class="inline-flex items-center gap-1"><input id="rm-n2-${idx}" type="number" step="any" value="${m.n2}" class="grid-input border-sky-300 bg-sky-50/40" ${isRo?'disabled':''}>${m.isPct?'<span class="font-bold text-slate-500">%</span>':''}</div></td>
          <td class="py-2.5 px-3 font-mono text-[11px] text-slate-500">${m.bomPara==='+' ? 'Real ÷ Plan' : 'Plan ÷ Real'}</td>
          <td class="py-2.5 px-3 text-right">
            ${!isRo ? `<button onclick="removeRuleMetric('${secId}', ${idx})" class="text-rose-500 hover:text-rose-700 font-bold">Remover</button>` : '—'}
          </td>
        </tr>
      `).join('');
    }

    function saveSectorRules() {
      const secId = document.getElementById('ruleSectorSelect').value;
      const ruleCfg = STATE.rules[secId][ACTIVE_QUARTER];
      const ptsVal = Number(document.getElementById('ruleTier2Pts').value) || 100;
      ruleCfg.tier1Pts = ptsVal;
      ruleCfg.tier2Pts = ptsVal;
      ruleCfg.tier3Pts = ptsVal;
      ruleCfg.metrics.forEach((m, idx) => {
        m.bomPara = document.getElementById(`rm-bom-${idx}`).value;
        const metaVal = Number(document.getElementById(`rm-n2-${idx}`).value);
        m.n2 = metaVal;
        m.n3 = metaVal;
        m.n1 = metaVal;
      });
      saveState();
      logActivity('Editou Régua', `${secId.toUpperCase()} • ${QUARTERS[ACTIVE_QUARTER].short}`);
      showToast(`Régua do ${QUARTERS[ACTIVE_QUARTER].short} salva com sucesso!`);
    }

    function removeRuleMetric(secId, idx) {
      STATE.rules[secId][ACTIVE_QUARTER].metrics.splice(idx, 1);
      saveState();
      renderRulesEditor();
    }

    function resetSectorRulesDefault() {
      const secId = document.getElementById('ruleSectorSelect').value;
      const fresh = buildDefaultRulesFromWorkbook(STATE.sectors);
      STATE.rules[secId][ACTIVE_QUARTER] = fresh[secId][ACTIVE_QUARTER];
      saveState();
      renderRulesEditor();
      logActivity('Restaurou Régua Padrão', `${secId.toUpperCase()} • ${QUARTERS[ACTIVE_QUARTER].short}`);
      showToast('Régua restaurada para os parâmetros originais da planilha.');
    }

    // =========================================================================
    // 7. HISTÓRICO DE DESTAQUES & COMPARATIVO DOS 4 TRIMESTRES
    // =========================================================================
    function getQuarterForMonth(m) {
      return Object.keys(QUARTERS).find(q => QUARTERS[q].months.includes(m)) || 'T1';
    }

    function computeCycleSnapshot(m) {
      const qId = getQuarterForMonth(m);
      const prevM = ACTIVE_MONTH;
      ACTIVE_MONTH = m;
      const sectorStats = STATE.sectors.map(sec => calcSectorQuarterSummary(sec, qId, true));
      ACTIVE_MONTH = prevM;
      const valid = sectorStats.filter(s => s.evalCount > 0);
      const avgPct = valid.length ? valid.reduce((a, b) => a + b.avgPct, 0) / valid.length : 0;
      const top = [...sectorStats].sort((a, b) => b.avgPct - a.avgPct)[0];
      return {
        month: m,
        quarter: qId,
        savedAt: new Date().toLocaleString('pt-BR'),
        savedBy: CURRENT_USER?.name || 'Sistema',
        avgPct,
        topSectorName: top ? `${top.code}. ${top.name}` : '—',
        topSectorPct: top ? top.avgPct : 0,
        sectors: sectorStats.map(s => ({ id: s.sectorId, name: s.name, code: s.code, avgPct: s.avgPct, totalPts: s.totalPts, maxPts: s.maxPts, evalCount: s.evalCount }))
      };
    }

    function saveClosedCycle(targetMonth) {
      if (CURRENT_USER?.isReadonly) return showToast('Perfil Visualizador não pode guardar ciclos.');
      const m = targetMonth || (ACTIVE_MONTH !== 'ALL' ? ACTIVE_MONTH : QUARTERS[ACTIVE_QUARTER].months[0]);
      if (!STATE.closedCycles) STATE.closedCycles = {};
      STATE.closedCycles[m] = computeCycleSnapshot(m);
      saveState();
      logActivity('Guardou Ciclo Mensal', `${MONTH_FULL_NAMES[m] || m}/2026`);
      if (ACTIVE_MAIN_TAB === 'historico') renderAnnualCyclesChart();
      showToast(`Ciclo ${MONTH_FULL_NAMES[m] || m} fechado e guardado no gráfico anual!`);
    }

    function saveAllPopulatedCycles() {
      if (CURRENT_USER?.isReadonly) return showToast('Perfil Visualizador não pode guardar ciclos.');
      if (!STATE.closedCycles) STATE.closedCycles = {};
      const allMonths = ['JAN','FEV','MAR','ABR','MAI','JUN','JUL','AGO','SET','OUT','NOV','DEZ'];
      let savedCount = 0;
      allMonths.forEach(m => {
        const snap = computeCycleSnapshot(m);
        if (snap.sectors.some(s => s.evalCount > 0)) {
          STATE.closedCycles[m] = snap;
          savedCount++;
        }
      });
      saveState();
      logActivity('Guardou Ciclos da Planilha', `${savedCount} ciclos mensais`);
      renderAnnualCyclesChart();
      showToast(`${savedCount} ciclos mensais da planilha guardados nos gráficos anuais!`);
    }

    function renderAnnualCyclesChart() {
      const chart = document.getElementById('annualCyclesChart');
      const badges = document.getElementById('closedCyclesBadges');
      if (!chart || !badges) return;
      const allMonths = ['JAN','FEV','MAR','ABR','MAI','JUN','JUL','AGO','SET','OUT','NOV','DEZ'];
      const secFilter = document.getElementById('annualChartSectorSelect')?.value || 'ALL';
      const closed = STATE.closedCycles || {};

      const monthVals = [];
      chart.innerHTML = allMonths.map(m => {
        const snap = closed[m] || computeCycleSnapshot(m);
        const hasAny = snap && (snap.sectors || []).some(s => s.evalCount > 0);
        let val = null;
        if (hasAny) {
          if (secFilter === 'ALL') val = snap.avgPct;
          else {
            const st = (snap.sectors || []).find(s => s.id === secFilter);
            val = (st && st.evalCount > 0) ? st.avgPct : null;
          }
        }
        if (val !== null) monthVals.push({ m, val });
        const hPx = val !== null ? Math.max(14, Math.round((Math.min(val, 140) / 140) * 136)) : 4;
        const isActive = ACTIVE_MONTH === m;
        const barColor = val === null
          ? 'bg-white/10'
          : isActive
            ? 'bg-gradient-to-t from-emerald-500/80 to-amber-400 border border-amber-300 shadow-[0_0_16px_rgba(251,191,36,0.35)]'
            : val >= 100 ? 'bg-emerald-500' : val >= 80 ? 'bg-sky-500' : 'bg-rose-500';
        const isSaved = !!closed[m];
        return `
          <div onclick="switchMonthFilter('${m}')" class="cursor-pointer flex flex-col items-center justify-end h-full group" title="${MONTH_FULL_NAMES[m]}: ${val !== null ? val.toFixed(1) + '% (' + (isSaved ? 'Guardado' : 'Ao vivo') + ')' : 'Sem dados'}">
            <div class="text-[11px] font-extrabold mb-1 ${isActive && val !== null ? 'text-amber-300' : val !== null ? 'text-white' : 'text-slate-500'}">${val !== null ? val.toFixed(0)+'%' : '—'}</div>
            <div class="w-full max-w-[38px] rounded-t-lg transition-all duration-300 ${barColor} group-hover:opacity-90" style="height: ${hPx}px"></div>
            <div class="text-[10px] font-bold mt-1.5 ${isActive ? 'text-amber-300' : 'text-slate-300'}">${m}</div>
          </div>
        `;
      }).join('');

      badges.innerHTML = allMonths.map(m => {
        const entry = monthVals.find(x => x.m === m);
        const isActive = ACTIVE_MONTH === m;
        if (entry) {
          const dotCls = isActive ? 'bg-amber-400' : 'bg-emerald-400';
          const pillCls = isActive
            ? 'bg-amber-500/15 text-amber-300 border-amber-400/40 font-bold'
            : 'bg-white/5 text-slate-200 border-white/10 font-semibold';
          return `<span onclick="switchMonthFilter('${m}')" class="cursor-pointer px-2 py-0.5 rounded-full border inline-flex items-center gap-1 ${pillCls}"><span class="w-1.5 h-1.5 rounded-full ${dotCls}"></span>${m}: ${entry.val.toFixed(0)}%</span>`;
        }
        return `<span class="px-2 py-0.5 rounded-full bg-white/5 text-slate-500 border border-white/10">${m}: —</span>`;
      }).join('');

      const sumEl = document.getElementById('annualCyclesSummary');
      if (sumEl) {
        if (monthVals.length) {
          const avgAll = monthVals.reduce((a, b) => a + b.val, 0) / monthVals.length;
          const peak = [...monthVals].sort((a, b) => b.val - a.val)[0];
          sumEl.innerHTML = `Média Anual: <strong class="text-white">${avgAll.toFixed(1)}%</strong> &nbsp;|&nbsp; Pico: <strong class="text-emerald-300">${peak.val.toFixed(0)}% (${peak.m})</strong>`;
        } else {
          sumEl.textContent = '';
        }
      }
    }

    function renderHighlightsView() {
      renderAnnualCyclesChart();
      document.getElementById('histChartQLabel').textContent = getActivePeriodLabel();
      document.getElementById('histPtsQLabel').textContent = QUARTERS[ACTIVE_QUARTER].short;

      const summaries = STATE.sectors.map(s => calcSectorQuarterSummary(s, ACTIVE_QUARTER, true)).sort((a, b) => b.avgPct - a.avgPct);
      const top3 = summaries.slice(0, 3);
      const medals = ['1º Lugar • Destaque Ouro', '2º Lugar • Destaque Prata', '3º Lugar • Destaque Bronze'];
      const medalColors = ['from-amber-400 to-yellow-500 text-amber-950 winner-glow', 'from-slate-300 to-slate-400 text-slate-900', 'from-orange-300 to-amber-500 text-orange-950'];

      const trophyIcons = ['data:image/png;base64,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', 'data:image/png;base64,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', 'data:image/png;base64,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'];
      document.getElementById('highlightsPodium').innerHTML = top3.map((s, i) => `
        <div class="rounded-xl px-3.5 py-2.5 bg-gradient-to-br ${medalColors[i]} shadow-md flex items-center gap-3">
          <img src="${trophyIcons[i]}" alt="${medals[i]}" class="w-11 h-11 object-contain drop-shadow-md shrink-0">
          <div class="min-w-0 flex-1 flex flex-col justify-between gap-1">
            <div class="flex items-center justify-between gap-2">
              <span class="text-[10px] font-black uppercase tracking-wider opacity-80 truncate">${medals[i]}</span>
              <span class="text-[11px] font-black shrink-0">${s.avgPct.toFixed(1)}% &bull; ${s.totalPts} pts</span>
            </div>
            <div class="flex items-baseline justify-between gap-2">
              <div class="text-sm font-black truncate">${s.name}</div>
              <div class="text-[10px] font-bold opacity-80 shrink-0">${s.leader}</div>
            </div>
          </div>
        </div>
      `).join('');

      const topLabelEl = document.getElementById('histTopPerfLabel');
      if (topLabelEl) topLabelEl.textContent = top3[0] ? top3[0].name : '—';
      const maxPct = Math.max(100, ...(summaries.map(x => x.avgPct || 0)));
      document.getElementById('highlightsChartBars').innerHTML = summaries.map((s, idx) => {
        const rank = idx + 1;
        const rankBadge = rank === 1
          ? '<span class="w-6 h-6 rounded-full bg-amber-100 border border-amber-300 text-amber-800 text-[10px] font-black inline-flex items-center justify-center shrink-0">#1</span>'
          : rank === 2
            ? '<span class="w-6 h-6 rounded-full bg-slate-200 border border-slate-300 text-slate-700 text-[10px] font-black inline-flex items-center justify-center shrink-0">#2</span>'
            : rank === 3
              ? '<span class="w-6 h-6 rounded-full bg-orange-100 border border-orange-300 text-orange-800 text-[10px] font-black inline-flex items-center justify-center shrink-0">#3</span>'
              : `<span class="w-6 text-center text-[11px] font-bold text-slate-400 shrink-0">#${rank}</span>`;
        const barW = Math.min(100, Math.max(4, ((s.avgPct || 0) / maxPct) * 96));
        const barColor = s.avgPct >= 100 ? 'bg-emerald-500' : s.avgPct >= 80 ? 'bg-sky-500' : 'bg-rose-500';
        const ptsFmt = Number(s.totalPts || 0).toLocaleString('pt-BR');
        return `
          <tr class="hover:bg-slate-50/80 transition">
            <td class="py-2.5 px-3">
              <div class="flex items-center gap-2.5">
                ${rankBadge}
                <div class="min-w-0">
                  <div class="font-extrabold text-slate-900 text-xs truncate">${s.code}. ${s.name}</div>
                  <div class="text-[10px] text-slate-500 truncate">${s.leader}</div>
                </div>
              </div>
            </td>
            <td class="py-2.5 px-3">
              <div class="w-full h-3 bg-slate-100 rounded-full overflow-hidden">
                <div class="h-full rounded-full transition-all duration-500 ${barColor}" style="width:${barW.toFixed(1)}%"></div>
              </div>
            </td>
            <td class="py-2.5 px-3 text-right">
              <div class="font-black text-slate-900 text-xs">${s.avgPct.toFixed(1)}%</div>
              ${rank === 1 && s.avgPct >= 100 ? '<span class="inline-block mt-0.5 px-1.5 py-0.2 rounded bg-emerald-50 text-emerald-700 border border-emerald-200 text-[9px] font-bold">✓ Meta Superada</span>' : ''}
            </td>
            <td class="py-2.5 px-3 text-right">
              <span class="px-2.5 py-1 rounded-full bg-slate-100 border border-slate-200 text-[11px] font-extrabold text-slate-700 whitespace-nowrap">${ptsFmt} pts</span>
            </td>
          </tr>
        `;
      }).join('');

      document.getElementById('highlightsComparisonTbody').innerHTML = STATE.sectors.map(sec => {
        const t1 = calcSectorQuarterSummary(sec, 'T1');
        const t2 = calcSectorQuarterSummary(sec, 'T2');
        const t3 = calcSectorQuarterSummary(sec, 'T3');
        const t4 = calcSectorQuarterSummary(sec, 'T4');
        const activeSum = calcSectorQuarterSummary(sec, ACTIVE_QUARTER);
        const valid = [t1, t2, t3, t4].filter(x => x.evalCount > 0);
        const annual = valid.length ? valid.reduce((a, b) => a + b.avgPct, 0) / valid.length : 0;
        const badge = (v) => v.evalCount ? `<span class="font-bold ${v.avgPct>=100?'text-emerald-600':v.avgPct>=80?'text-sky-600':'text-rose-600'}">${v.avgPct.toFixed(1)}%</span>` : '<span class="text-slate-300">—</span>';
        return `
          <tr class="hover:bg-slate-50">
            <td class="py-2.5 px-3 font-extrabold text-slate-900">${sec.code}. ${sec.name}</td>
            <td class="py-2.5 px-3 text-slate-600 font-semibold">${sec.leader}</td>
            <td class="py-2.5 px-3 text-center">${badge(t1)}</td>
            <td class="py-2.5 px-3 text-center">${badge(t2)}</td>
            <td class="py-2.5 px-3 text-center">${badge(t3)}</td>
            <td class="py-2.5 px-3 text-center">${badge(t4)}</td>
            <td class="py-2.5 px-3 text-center font-black text-slate-900">${annual.toFixed(1)}%</td>
            <td class="py-2.5 px-3 text-right font-black text-amber-700">${activeSum.totalPts} pts</td>
          </tr>
        `;
      }).join('');
    }

    // =========================================================================
    // 8. ABASTECER EM GRADE (EDIÇÃO EM LOTE + COLAR)
    // =========================================================================
    function renderGridEditor() {
      const secId = document.getElementById('gradeSectorSelect').value || STATE.sectors[0].id;
      const tierF = document.getElementById('gradeTierFilter').value;
      const sec = STATE.sectors.find(s => s.id === secId);
      const qMonths = getActivePeriodMonths();
      const inds = sec.indicators.filter(i => tierF === 'all' || i.tier === tierF);

      document.getElementById('gradeThead').innerHTML = `
        <tr class="border-b border-slate-200 text-[10px] font-extrabold uppercase text-slate-500 bg-slate-50">
          <th class="py-2.5 px-3">Indicador (${sec.name})</th>
          <th class="py-2.5 px-2 text-center">Situação Atual</th>
                  <th class="py-2.5 px-2 text-center">Bom</th>
          ${qMonths.map(m => `<th class="py-2.5 px-2 text-center border-l border-slate-200">${m} Plan</th><th class="py-2.5 px-2 text-center">${m} Real</th>`).join('')}
        </tr>
      `;
      document.getElementById('gradeTbody').innerHTML = inds.map(ind => `
        <tr class="hover:bg-slate-50">
          <td class="py-2 px-3 font-semibold text-slate-800 max-w-xs">${ind.name}</td>
          <td class="py-2 px-2 text-center font-black ${ind.bomPara==='+'?'text-emerald-600':'text-indigo-600'}">${ind.bomPara}</td>
          ${qMonths.map(m => {
            const c = ind.months[m] || {};
            return `
              <td class="py-1.5 px-1.5 text-center border-l border-slate-100">
                <input type="number" step="any" data-row="${ind.row}" data-m="${m}" data-field="p" value="${c.p ?? ''}" class="grid-input">
              </td>
              <td class="py-1.5 px-1.5 text-center">
                <input type="number" step="any" data-row="${ind.row}" data-m="${m}" data-field="r" value="${c.r ?? ''}" class="grid-input bg-sky-50/40">
              </td>
            `;
          }).join('')}
        </tr>
      `).join('');
    }

    function saveGridChanges() {
      if (CURRENT_USER?.isReadonly) return showToast('Perfil Visualizador não pode editar.');
      const secId = document.getElementById('gradeSectorSelect').value;
      const sec = STATE.sectors.find(s => s.id === secId);
      document.querySelectorAll('#gradeTbody input.grid-input').forEach(inp => {
        const rNum = Number(inp.dataset.row);
        const m = inp.dataset.m;
        const field = inp.dataset.field;
        const ind = sec.indicators.find(i => i.row === rNum);
        if (!ind) return;
        if (!ind.months[m]) ind.months[m] = { p: null, r: null };
        ind.months[m][field] = inp.value === '' ? null : Number(inp.value);
      });
      createSnapshot(`Grade ${sec.name} (${QUARTERS[ACTIVE_QUARTER].short})`);
      saveState();
      logActivity('Abasteceu em Grade', `${sec.name} • ${QUARTERS[ACTIVE_QUARTER].short}`);
      showToast('Grade salva e cálculos atualizados!');
    }

    function openPasteModal() { document.getElementById('pasteModal').classList.remove('hidden'); }

    function applyPastedSpreadsheet() {
      const txt = document.getElementById('pasteTextarea').value.trim();
      if (!txt) return;
      const secId = document.getElementById('gradeSectorSelect').value;
      const sec = STATE.sectors.find(s => s.id === secId);
      const qMonths = getActivePeriodMonths();
      let count = 0;
      txt.split(/\r?\n/).forEach(line => {
        const cols = line.split(/\t|;/);
        const name = (cols[0] || '').trim().toLowerCase();
        const ind = sec.indicators.find(i => i.name.toLowerCase().includes(name) && name.length > 2);
        if (!ind) return;
        qMonths.forEach((m, idx) => {
          const pv = parseFloat(String(cols[1 + idx * 2] || '').replace(',', '.'));
          const rv = parseFloat(String(cols[2 + idx * 2] || '').replace(',', '.'));
          if (!ind.months[m]) ind.months[m] = { p: null, r: null };
          if (!isNaN(pv)) ind.months[m].p = pv;
          if (!isNaN(rv)) ind.months[m].r = rv;
        });
        count++;
      });
      saveState();
      renderGridEditor();
      document.getElementById('pasteModal').classList.add('hidden');
      logActivity('Importou Planilha na Grade', `${sec.name} (${count} itens)`);
      showToast(`${count} indicadores atualizados via colagem!`);
    }

    // =========================================================================
    // 9. LANÇAR MÊS (MODAL DEDICADO COM PRÉVIA AO VIVO)
    // =========================================================================
    function openLaunchMonthModal() {
      document.getElementById('launchMonthModal').classList.remove('hidden');
      renderLaunchMonthRows();
      lucide.createIcons();
    }
    function openLaunchMonthForSector(secId) {
      document.getElementById('lmSectorSelect').value = secId;
      openLaunchMonthModal();
    }
    function closeLaunchMonthModal() { document.getElementById('launchMonthModal').classList.add('hidden'); }

    function renderLaunchMonthRows() {
      const secId = document.getElementById('lmSectorSelect').value;
      const m = document.getElementById('lmMonthSelect').value;
      const sec = STATE.sectors.find(s => s.id === secId);
      const strat = sec.indicators.filter(i => i.tier === 'estrategico');
      document.getElementById('lmRowsTbody').innerHTML = strat.map(ind => {
        const c = ind.months[m] || {};
        return `
          <tr>
            <td class="py-2 px-2 font-semibold text-slate-800">${ind.name}</td>
            <td class="py-2 px-2 text-center font-black ${ind.bomPara==='+'?'text-emerald-600':'text-indigo-600'}">${ind.bomPara}</td>
            <td class="py-1.5 px-2 text-right"><input type="number" step="any" data-row="${ind.row}" data-f="p" value="${c.p ?? ''}" oninput="updateLaunchMonthLive()" class="grid-input"></td>
            <td class="py-1.5 px-2 text-right"><input type="number" step="any" data-row="${ind.row}" data-f="r" value="${c.r ?? ''}" oninput="updateLaunchMonthLive()" class="grid-input bg-sky-50/40"></td>
            <td id="lm-pct-${ind.row}" class="py-2 px-2 text-right font-extrabold">—</td>
            <td id="lm-st-${ind.row}" class="py-2 px-2 text-center">—</td>
          </tr>
        `;
      }).join('');
      updateLaunchMonthLive();
    }

    function updateLaunchMonthLive() {
      const secId = document.getElementById('lmSectorSelect').value;
      const sec = STATE.sectors.find(s => s.id === secId);
      let delivered = 0, total = 0;
      sec.indicators.filter(i => i.tier === 'estrategico').forEach(ind => {
        const pEl = document.querySelector(`#lmRowsTbody input[data-row="${ind.row}"][data-f="p"]`);
        const rEl = document.querySelector(`#lmRowsTbody input[data-row="${ind.row}"][data-f="r"]`);
        if (!pEl || !rEl) return;
        const p = parseFloat(pEl.value), r = parseFloat(rEl.value);
        const pctEl = document.getElementById(`lm-pct-${ind.row}`);
        const stEl = document.getElementById(`lm-st-${ind.row}`);
        if (isNaN(p) || isNaN(r)) {
          pctEl.textContent = '—'; stEl.textContent = '—'; return;
        }
        const pct = ind.bomPara === '+' ? (p === 0 ? 100 : (r/p)*100) : (r === 0 ? 150 : (p/r)*100);
        const ok = ind.bomPara === '+' ? r >= p : r <= p;
        total++; if (ok) delivered++;
        pctEl.textContent = pct.toFixed(1) + '%';
        pctEl.className = `py-2 px-2 text-right font-extrabold ${ok?'text-emerald-600':'text-rose-600'}`;
        stEl.innerHTML = ok ? '<span class="px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-700 text-[10px] font-bold">Entregue</span>' : '<span class="px-2 py-0.5 rounded-full bg-rose-100 text-rose-700 text-[10px] font-bold">Abaixo</span>';
      });
      document.getElementById('lmLiveSummary').textContent = total ? `${delivered} de ${total} metas entregues (${((delivered/total)*100).toFixed(1)}%)` : 'Aguardando valores';
    }

    function saveLaunchMonth() {
      const secId = document.getElementById('lmSectorSelect').value;
      const m = document.getElementById('lmMonthSelect').value;
      const sec = STATE.sectors.find(s => s.id === secId);
      sec.indicators.filter(i => i.tier === 'estrategico').forEach(ind => {
        const pEl = document.querySelector(`#lmRowsTbody input[data-row="${ind.row}"][data-f="p"]`);
        const rEl = document.querySelector(`#lmRowsTbody input[data-row="${ind.row}"][data-f="r"]`);
        if (!pEl || !rEl) return;
        if (!ind.months[m]) ind.months[m] = { p: null, r: null };
        ind.months[m].p = pEl.value === '' ? null : Number(pEl.value);
        ind.months[m].r = rEl.value === '' ? null : Number(rEl.value);
      });
      saveState();
      closeLaunchMonthModal();
      renderCurrentTab();
      logActivity('Lançou Mês', `${sec.name} • ${m}/2026`);
      showToast(`Lançamento de ${m} salvo para ${sec.name}!`);
    }

    // =========================================================================
    // 10. LINKS, CONFERÊNCIA, APRESENTAÇÃO & VERSÕES
    // =========================================================================
    function renderLinksView() {
      const isRo = !!CURRENT_USER?.isReadonly;
      const form = document.getElementById('addLinkForm');
      if (form) form.classList.toggle('hidden', isRo);
      document.getElementById('linksListContainer').innerHTML = STATE.links.map((l, idx) => {
        const isUrl = l.url.startsWith('http');
        return `
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-3">
            <div class="min-w-0">
              <div class="text-xs font-bold text-slate-800 truncate">${l.label}</div>
              <div class="text-[11px] text-slate-500 truncate">${l.url}</div>
            </div>
            <div class="flex items-center gap-1.5 shrink-0">
              ${isUrl ? `<a href="${l.url}" target="_blank" class="px-3 py-1.5 rounded-lg bg-sky-600 hover:bg-sky-700 text-white text-[11px] font-bold">Abrir</a>` : ''}
              ${!isRo ? `<button onclick="removeMeetingLink(${idx})" title="Remover link" class="p-1.5 rounded-lg hover:bg-rose-100 text-slate-400 hover:text-rose-600 transition"><i data-lucide="trash-2" class="w-3.5 h-3.5"></i></button>` : ''}
            </div>
          </div>
        `;
      }).join('');
      renderAtasList();
      lucide.createIcons();
    }

    function renderAtasList() {
      const isRo = !!CURRENT_USER?.isReadonly;
      const form = document.getElementById('addAtaForm');
      if (form) form.classList.toggle('hidden', isRo);
      const container = document.getElementById('atasListContainer');
      if (!container) return;
      const atas = STATE.atas || [];
      if (!atas.length) {
        container.innerHTML = '<div class="col-span-full text-xs text-slate-400 py-4 text-center border border-dashed border-slate-200 rounded-xl">Nenhuma ata anexada ainda.</div>';
        return;
      }
      container.innerHTML = atas.map((a, idx) => {
        const isPdf = a.fileType && a.fileType.includes('pdf');
        return `
          <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 flex flex-col justify-between gap-3">
            <div class="flex items-start gap-2.5">
              <div class="w-9 h-9 rounded-lg ${isPdf ? 'bg-rose-100 text-rose-600' : 'bg-sky-100 text-sky-600'} flex items-center justify-center shrink-0">
                <i data-lucide="${isPdf ? 'file-text' : 'image'}" class="w-4 h-4"></i>
              </div>
              <div class="min-w-0">
                <div class="text-xs font-extrabold text-slate-900 truncate">${a.title}</div>
                <div class="text-[11px] text-slate-500 truncate">${a.sector || 'Geral'} &bull; ${a.date}</div>
                <div class="text-[10px] text-slate-400 mt-0.5">Por: ${a.author}</div>
              </div>
            </div>
            <div class="flex items-center justify-between gap-2 pt-2 border-t border-slate-200/70">
              <button onclick="viewMeetingAta(${idx})" class="px-2.5 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-700 text-white text-[11px] font-bold flex items-center gap-1">
                <i data-lucide="eye" class="w-3 h-3"></i> Visualizar
              </button>
              <div class="flex items-center gap-1">
                <a href="${a.dataUrl}" download="${a.fileName || 'ata'}" class="px-2.5 py-1 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 text-slate-700 text-[11px] font-bold">Baixar</a>
                ${!isRo ? `<button onclick="removeMeetingAta(${idx})" title="Remover ata" class="p-1.5 rounded-lg hover:bg-rose-100 text-slate-400 hover:text-rose-600 transition"><i data-lucide="trash-2" class="w-3.5 h-3.5"></i></button>` : ''}
              </div>
            </div>
          </div>
        `;
      }).join('');
      lucide.createIcons();
    }

    function updateAtaFileLabel(inp) {
      const lbl = document.getElementById('ataSelectedFileName');
      if (lbl) lbl.textContent = inp.files[0] ? inp.files[0].name : 'Nenhum arquivo selecionado';
    }

    function compressAtaImageIfNeeded(file, dataUrl, cb) {
      if (!file.type.startsWith('image/')) return cb(dataUrl);
      const img = new Image();
      img.onload = () => {
        const maxDim = 1600;
        let w = img.width, h = img.height;
        if (w > maxDim || h > maxDim) {
          const ratio = Math.min(maxDim / w, maxDim / h);
          w = Math.round(w * ratio);
          h = Math.round(h * ratio);
        }
        const canvas = document.createElement('canvas');
        canvas.width = w; canvas.height = h;
        canvas.getContext('2d').drawImage(img, 0, 0, w, h);
        cb(canvas.toDataURL('image/jpeg', 0.82));
      };
      img.onerror = () => cb(dataUrl);
      img.src = dataUrl;
    }

    function addNewMeetingAta(e) {
      e.preventDefault();
      if (CURRENT_USER?.isReadonly) return;
      const title = document.getElementById('ataTitleInput').value.trim();
      const sector = document.getElementById('ataSectorInput').value.trim();
      const date = document.getElementById('ataDateInput').value;
      const fileInp = document.getElementById('ataFileInput');
      const file = fileInp.files[0];
      if (!title) return showToast('Informe o título da ata.');
      if (!file) return showToast('Clique em "Selecionar Foto ou PDF do Computador" para escolher o arquivo.');

      const reader = new FileReader();
      reader.onload = (ev) => {
        compressAtaImageIfNeeded(file, ev.target.result, (finalDataUrl) => {
          if (!STATE.atas) STATE.atas = [];
          const newAta = {
            id: Date.now(),
            title,
            sector: sector || 'Geral Ateky',
            date,
            fileName: file.name,
            fileType: file.type,
            dataUrl: finalDataUrl,
            author: CURRENT_USER?.name || 'Usuário'
          };
          STATE.atas.unshift(newAta);
          try {
            saveState();
          } catch (err) {
            // Se exceder localStorage (ex: PDF grande), mantém na sessão e avisa
            showToast('Ata carregada na sessão (PDF grande acima de 4MB não persiste após fechar a aba).');
          }
          logActivity('Anexou Ata de Reunião', title);
          document.getElementById('ataTitleInput').value = '';
          document.getElementById('ataSectorInput').value = '';
          fileInp.value = '';
          updateAtaFileLabel(fileInp);
          renderAtasList();
          showToast('Ata anexada com sucesso!');
        });
      };
      reader.readAsDataURL(file);
    }

    function viewMeetingAta(idx) {
      const a = (STATE.atas || [])[idx];
      if (!a) return;
      document.getElementById('ataPreviewTitle').textContent = a.title;
      document.getElementById('ataPreviewMeta').textContent = `${a.sector} • ${a.date} • Anexado por ${a.author}`;
      const body = document.getElementById('ataPreviewBody');
      if (a.fileType && a.fileType.includes('pdf')) {
        body.innerHTML = `<iframe src="${a.dataUrl}" class="w-full h-[70vh] rounded-xl border border-slate-200 bg-white"></iframe>`;
      } else {
        body.innerHTML = `<img src="${a.dataUrl}" alt="${a.title}" class="max-w-full max-h-[70vh] rounded-xl shadow-md">`;
      }
      document.getElementById('ataPreviewModal').classList.remove('hidden');
      lucide.createIcons();
    }

    function removeMeetingAta(idx) {
      if (CURRENT_USER?.isReadonly) return;
      const removed = STATE.atas.splice(idx, 1)[0];
      saveState();
      logActivity('Removeu Ata de Reunião', removed?.title || '');
      renderAtasList();
      showToast('Ata removida.');
    }

    function addNewMeetingLink(e) {
      e.preventDefault();
      if (CURRENT_USER?.isReadonly) return;
      const label = document.getElementById('newLinkLabel').value.trim();
      const url = document.getElementById('newLinkUrl').value.trim();
      if (!label || !url) return;
      STATE.links.unshift({ label, url });
      saveState();
      document.getElementById('newLinkLabel').value = '';
      document.getElementById('newLinkUrl').value = '';
      renderLinksView();
      logActivity('Adicionou Link de Reunião', label);
      showToast('Link de reunião adicionado!');
    }

    function removeMeetingLink(idx) {
      if (CURRENT_USER?.isReadonly) return;
      STATE.links.splice(idx, 1);
      saveState();
      renderLinksView();
      logActivity('Removeu Link de Reunião', '');
      showToast('Link removido.');
    }

    function openMathModal() { document.getElementById('mathModal').classList.remove('hidden'); lucide.createIcons(); }

    function openPresentationModal(targetId) {
      if (targetId) {
        startPresentationFor(targetId);
        return;
      }
      const list = document.getElementById('presSelectorCardsList');
      const cardColors = [
        { box: 'bg-sky-600', pill: 'bg-sky-100 text-sky-700', btn: 'bg-sky-600 hover:bg-sky-700', border: 'border-slate-200' },
        { box: 'bg-indigo-800', pill: 'bg-indigo-100 text-indigo-700', btn: 'bg-indigo-800 hover:bg-indigo-900', border: 'border-indigo-100' },
        { box: 'bg-purple-600', pill: 'bg-purple-100 text-purple-700', btn: 'bg-purple-600 hover:bg-purple-700', border: 'border-purple-100' },
        { box: 'bg-emerald-600', pill: 'bg-emerald-100 text-emerald-700', btn: 'bg-emerald-600 hover:bg-emerald-700', border: 'border-emerald-100' },
        { box: 'bg-cyan-600', pill: 'bg-cyan-100 text-cyan-700', btn: 'bg-cyan-600 hover:bg-cyan-700', border: 'border-cyan-100' },
        { box: 'bg-violet-600', pill: 'bg-violet-100 text-violet-700', btn: 'bg-violet-600 hover:bg-violet-700', border: 'border-violet-100' },
        { box: 'bg-fuchsia-600', pill: 'bg-fuchsia-100 text-fuchsia-700', btn: 'bg-fuchsia-600 hover:bg-fuchsia-700', border: 'border-fuchsia-100' },
        { box: 'bg-teal-600', pill: 'bg-teal-100 text-teal-700', btn: 'bg-teal-600 hover:bg-teal-700', border: 'border-teal-100' },
        { box: 'bg-orange-600', pill: 'bg-orange-100 text-orange-700', btn: 'bg-orange-600 hover:bg-orange-700', border: 'border-orange-100' }
      ];
      const abbrs = { gente: 'GG', adm: 'ADM', cx: 'CX', cs: 'CS', operacional: 'OP', inovacao: 'IN', mkt: 'MKT', pr: 'PR', comercial: 'CM' };

      let html = `
        <div class="bg-white rounded-2xl border border-slate-200 p-4 space-y-3 shadow-sm">
          <div class="flex items-start gap-3.5">
            <div class="w-12 h-12 rounded-2xl bg-sky-600 text-white font-black text-sm flex items-center justify-center shrink-0">GERAL</div>
            <div>
              <span class="inline-block px-2 py-0.5 rounded-full bg-sky-100 text-sky-700 text-[10px] font-extrabold uppercase tracking-wider">APRESENTAÇÃO GERAL</span>
              <h4 class="text-sm font-extrabold text-slate-900 mt-1">Pódio Geral &bull; Todos os 9 Setores Ateky</h4>
              <p class="text-xs text-slate-500">Ranking geral de atingimento e pontuação contemplando todas as áreas da empresa (${QUARTERS[ACTIVE_QUARTER].short}).</p>
            </div>
          </div>
          <button onclick="startPresentationFor('podium')" class="w-full py-2.5 rounded-xl bg-sky-600 hover:bg-sky-700 text-white text-xs font-extrabold flex items-center justify-center gap-2 transition shadow-sm">
            <i data-lucide="play" class="w-3.5 h-3.5 fill-current"></i> Iniciar Apresentação Geral &rarr;
          </button>
        </div>
      `;

      html += STATE.sectors.map((s, idx) => {
        const c = cardColors[idx % cardColors.length];
        const stratCount = s.indicators.filter(i => i.tier === 'estrategico').length;
        return `
          <div class="bg-white rounded-2xl border ${c.border} p-4 space-y-3 shadow-sm">
            <div class="flex items-start gap-3.5">
              <div class="w-12 h-12 rounded-2xl ${c.box} text-white font-black text-sm flex items-center justify-center shrink-0">${abbrs[s.id] || s.code}</div>
              <div>
                <span class="inline-block px-2 py-0.5 rounded-full ${c.pill} text-[10px] font-extrabold uppercase tracking-wider">ESTRATÉGICOS DO SETOR</span>
                <h4 class="text-sm font-extrabold text-slate-900 mt-1">${s.code}. ${s.name}</h4>
                <p class="text-xs text-slate-500">Líder: ${s.leader} &bull; ${stratCount} indicadores estratégicos em destaque.</p>
              </div>
            </div>
            <button onclick="startPresentationFor('${s.id}')" class="w-full py-2.5 rounded-xl ${c.btn} text-white text-xs font-extrabold flex items-center justify-center gap-2 transition shadow-sm">
              <i data-lucide="play" class="w-3.5 h-3.5 fill-current"></i> Iniciar Apresentação ${s.name} &rarr;
            </button>
          </div>
        `;
      }).join('');

      list.innerHTML = html;
      document.getElementById('presentationSelectorModal').classList.remove('hidden');
      lucide.createIcons();
    }

    function startPresentationFor(targetId) {
      document.getElementById('presentationSelectorModal').classList.add('hidden');
      const sel = document.getElementById('presTargetSelect');
      sel.innerHTML = STATE.sectors.map(s => `<option value="${s.id}">Setor ${s.code}. ${s.name} (Estratégicos)</option>`).join('') +
        `<option value="podium">Pódio Geral dos 9 Setores</option>`;
      if (targetId && STATE.sectors.some(s => s.id === targetId)) {
        sel.value = targetId;
      } else if (ACTIVE_SECTOR_TAB && ACTIVE_SECTOR_TAB !== 'overview') {
        sel.value = ACTIVE_SECTOR_TAB;
      } else {
        sel.value = STATE.sectors[0].id;
      }
      const initialMonth = (ACTIVE_MONTH && ACTIVE_MONTH !== 'ALL') ? ACTIVE_MONTH : QUARTERS[ACTIVE_QUARTER].months[0];
      document.getElementById('presMonthSelect').value = initialMonth;
      document.getElementById('presentationModal').classList.remove('hidden');
      renderPresentationContent();
      if (typeof confetti === 'function') confetti({ particleCount: 70, spread: 70, origin: { y: 0.6 } });
    }

    function changePresMonth() {
      const m = document.getElementById('presMonthSelect').value;
      const q = getQuarterForMonth(m);
      if (q !== ACTIVE_QUARTER) {
        ACTIVE_QUARTER = q;
      }
      ACTIVE_MONTH = m;
      if (typeof renderDashboardView === 'function') renderDashboardView();
      renderPresentationContent();
    }

    function polarToCartesian(cx, cy, r, angleDeg) {
      const rad = (angleDeg - 90) * Math.PI / 180;
      return { x: cx + r * Math.cos(rad), y: cy + r * Math.sin(rad) };
    }

    function describeArc(cx, cy, r, startAngle, endAngle) {
      const start = polarToCartesian(cx, cy, r, endAngle);
      const end = polarToCartesian(cx, cy, r, startAngle);
      const largeArc = endAngle - startAngle <= 180 ? '0' : '1';
      return `M ${start.x.toFixed(2)} ${start.y.toFixed(2)} A ${r} ${r} 0 ${largeArc} 0 ${end.x.toFixed(2)} ${end.y.toFixed(2)}`;
    }

    function buildGaugeSvg(pct, hasData, ok, metaLabel) {
      // 240° sweep: -120° (0%) to +120° (140%), with Meta (100%) at +51.4°
      const maxScale = 140;
      const startA = -120;
      const endA = 120;
      const clamped = hasData ? Math.max(0, Math.min(pct, maxScale)) : 0;
      const valAngle = startA + (clamped / maxScale) * (endA - startA);
      const metaAngle = startA + (100 / maxScale) * (endA - startA);
      const cx = 100, cy = 74, r = 52;

      const trackPath = describeArc(cx, cy, r, startA, endA);
      const fillColor = !hasData ? '#cbd5e1' : ok ? '#16a34a' : '#dc2626';
      const valPath = (hasData && clamped > 0.5) ? describeArc(cx, cy, r, startA, valAngle) : '';

      const metaOuter = polarToCartesian(cx, cy, r + 9, metaAngle);
      const metaInner = polarToCartesian(cx, cy, r - 9, metaAngle);
      const needleTip = polarToCartesian(cx, cy, r + 4, valAngle);
      const needleBaseL = polarToCartesian(cx, cy, 4, valAngle - 90);
      const needleBaseR = polarToCartesian(cx, cy, 4, valAngle + 90);

      return `
        <svg viewBox="0 0 200 120" class="w-full max-w-[210px] mx-auto block overflow-visible">
          <path d="${trackPath}" fill="none" stroke="#e2e8f0" stroke-width="18" stroke-linecap="butt" />
          ${valPath ? `<path d="${valPath}" fill="none" stroke="${fillColor}" stroke-width="18" stroke-linecap="butt" />` : ''}
          <line x1="${metaInner.x.toFixed(1)}" y1="${metaInner.y.toFixed(1)}" x2="${metaOuter.x.toFixed(1)}" y2="${metaOuter.y.toFixed(1)}" stroke="#0f172a" stroke-width="2" stroke-dasharray="2,1" />
          <text x="${(metaOuter.x + 4).toFixed(1)}" y="${(metaOuter.y - 2).toFixed(1)}" font-size="8" font-weight="800" fill="#334155">Meta: ${metaLabel}</text>
          ${hasData ? `
            <polygon points="${needleTip.x.toFixed(1)},${needleTip.y.toFixed(1)} ${needleBaseL.x.toFixed(1)},${needleBaseL.y.toFixed(1)} ${needleBaseR.x.toFixed(1)},${needleBaseR.y.toFixed(1)}" fill="#0f172a" />
            <circle cx="${cx}" cy="${cy}" r="5" fill="#0f172a" />
          ` : ''}
          <text x="36" y="112" font-size="8.5" font-weight="700" fill="#64748b" text-anchor="middle">0%</text>
          <text x="164" y="112" font-size="8.5" font-weight="700" fill="#64748b" text-anchor="middle">140%</text>
        </svg>
      `;
    }

    function buildMonthlySparklineSvg(ind, selectedMonth) {
      const allMonths = ['JAN','FEV','MAR','ABR','MAI','JUN','JUL','AGO','SET','OUT','NOV','DEZ'];
      const pts = allMonths.map(mn => {
        const res = calcIndicatorMonth(ind, mn);
        return res.hasData ? { m: mn, pct: res.pct, r: res.r, atingida: res.atingida } : null;
      }).filter(Boolean);

      if (!pts.length) {
        return `<div class="h-20 flex items-center justify-center text-[11px] text-slate-400 bg-slate-50 rounded-lg border border-dashed border-slate-200">Sem histórico mensal lançado</div>`;
      }

      const w = 280, h = 76, padL = 26, padR = 12, padT = 10, padB = 18;
      const plotW = w - padL - padR;
      const plotH = h - padT - padB;
      const vals = pts.map(p => p.pct).concat([100]);
      const minV = Math.max(0, Math.floor(Math.min(...vals) * 0.85));
      const maxV = Math.max(110, Math.ceil(Math.max(...vals) * 1.08));
      const span = Math.max(10, maxV - minV);

      const getX = (i) => pts.length === 1 ? padL + plotW / 2 : padL + (i / (pts.length - 1)) * plotW;
      const getY = (v) => padT + plotH - ((v - minV) / span) * plotH;

      const metaY = getY(100);
      const coords = pts.map((p, i) => ({ ...p, x: getX(i), y: getY(p.pct) }));
      const linePath = coords.map((c, i) => `${i === 0 ? 'M' : 'L'} ${c.x.toFixed(1)} ${c.y.toFixed(1)}`).join(' ');
      const areaPath = coords.length > 1
        ? `${linePath} L ${coords[coords.length - 1].x.toFixed(1)} ${(padT + plotH).toFixed(1)} L ${coords[0].x.toFixed(1)} ${(padT + plotH).toFixed(1)} Z`
        : '';

      return `
        <svg viewBox="0 0 ${w} ${h}" class="w-full h-20 block">
          <line x1="${padL}" y1="${padT}" x2="${padL}" y2="${padT + plotH}" stroke="#cbd5e1" stroke-width="1" />
          <line x1="${padL}" y1="${padT + plotH}" x2="${w - padR}" y2="${padT + plotH}" stroke="#cbd5e1" stroke-width="1" />
          <line x1="${padL}" y1="${metaY.toFixed(1)}" x2="${w - padR}" y2="${metaY.toFixed(1)}" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3,2" />
          <text x="${padL - 3}" y="${(metaY + 3).toFixed(1)}" font-size="7.5" font-weight="700" fill="#64748b" text-anchor="end">100%</text>
          ${areaPath ? `<path d="${areaPath}" fill="rgba(37, 99, 235, 0.14)" />` : ''}
          ${coords.length > 1 ? `<path d="${linePath}" fill="none" stroke="#2563eb" stroke-width="2" stroke-linejoin="round" />` : ''}
          ${coords.map(c => {
            const isSel = c.m === selectedMonth;
            return `
              <circle cx="${c.x.toFixed(1)}" cy="${c.y.toFixed(1)}" r="${isSel ? 4.2 : 2.5}" fill="${isSel ? (c.atingida ? '#16a34a' : '#dc2626') : '#2563eb'}" stroke="#ffffff" stroke-width="1.2" />
              <text x="${c.x.toFixed(1)}" y="${h - 4}" font-size="7.5" font-weight="${isSel ? '900' : '600'}" fill="${isSel ? '#0f172a' : '#64748b'}" text-anchor="middle">${c.m}</text>
            `;
          }).join('')}
        </svg>
      `;
    }

    function renderPresentationContent() {
      const target = document.getElementById('presTargetSelect').value;
      const m = document.getElementById('presMonthSelect').value || 'JAN';
      const qId = getQuarterForMonth(m);
      document.getElementById('presQLabel').textContent = `Ciclo Mensal • ${MONTH_FULL_NAMES[m] || m} (${m})`;
      const body = document.getElementById('presBodyContent');

      const prevMonth = ACTIVE_MONTH;
      ACTIVE_MONTH = m;

      if (target === 'podium') {
        document.getElementById('presMainTitle').textContent = `Pódio Geral & Ranking dos Setores • ${MONTH_FULL_NAMES[m] || m}`;
        const ranked = STATE.sectors.map(s => calcSectorQuarterSummary(s, qId, true)).sort((a, b) => b.avgPct - a.avgPct);
        ACTIVE_MONTH = prevMonth;
        body.innerHTML = `
          <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
            ${ranked.slice(0, 3).map((s, idx) => `
              <div onclick="document.getElementById('presTargetSelect').value='${s.sectorId}';renderPresentationContent();" class="cursor-pointer p-6 rounded-2xl border shadow-sm ${idx===0?'bg-gradient-to-br from-amber-50 to-yellow-100 border-amber-300':'bg-white border-slate-200 hover:border-sky-300'} transition">
                <div class="text-xs font-black uppercase tracking-widest mb-2 ${idx===0?'text-amber-700':'text-sky-700'}">${idx+1}º Lugar • Clique para ver painel</div>
                <div class="text-2xl font-black text-slate-900">${s.code}. ${s.name}</div>
                <div class="text-xs text-slate-500 mt-1">Líder: ${s.leader}</div>
                <div class="text-4xl font-black mt-4 ${s.avgPct>=100?'text-emerald-600':'text-slate-900'}">${s.avgPct.toFixed(1)}%</div>
                <div class="text-xs font-bold text-slate-600 mt-1">${s.totalPts} / ${s.maxPts} pontos na régua • ${s.deliveredCount}/${s.evalCount} entregues</div>
              </div>
            `).join('')}
          </div>
          <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-3">
            <div class="text-xs font-extrabold uppercase tracking-wider text-slate-500">Comparativo Visual dos 9 Setores (${m})</div>
            <div class="space-y-2.5">
              ${ranked.map(s => {
                const wPct = Math.max(4, Math.min(100, (s.avgPct / 130) * 100));
                const ok = s.avgPct >= 100;
                return `
                  <div onclick="document.getElementById('presTargetSelect').value='${s.sectorId}';renderPresentationContent();" class="cursor-pointer grid grid-cols-12 items-center gap-3 hover:bg-slate-50 p-1.5 rounded-lg transition">
                    <div class="col-span-4 md:col-span-3 text-xs font-bold text-slate-800 truncate">${s.code}. ${s.name}</div>
                    <div class="col-span-6 md:col-span-7 bg-slate-100 rounded-full h-4 overflow-hidden relative">
                      <div class="h-full rounded-full ${ok?'bg-emerald-500':'bg-sky-600'}" style="width:${wPct.toFixed(1)}%"></div>
                    </div>
                    <div class="col-span-2 text-right text-xs font-black ${ok?'text-emerald-600':'text-slate-700'}">${s.avgPct.toFixed(1)}%</div>
                  </div>
                `;
              }).join('')}
            </div>
          </div>
        `;
        lucide.createIcons();
        return;
      }

      const sec = STATE.sectors.find(s => s.id === target) || STATE.sectors[0];
      const sum = calcSectorQuarterSummary(sec, qId, true);
      ACTIVE_MONTH = prevMonth;
      const ruleCfg = STATE.rules[sec.id]?.[qId] || { tier1Pts: 100, tier2Pts: 100, tier3Pts: 100, metrics: [] };
      const stratInds = sec.indicators.filter(i => i.tier === 'estrategico');
      document.getElementById('presMainTitle').textContent = `${sec.code}. ${sec.name} — Painel Mensal de Resultados (${MONTH_FULL_NAMES[m] || m})`;

      const groups = [];
      const groupMap = {};
      stratInds.forEach(ind => {
        const gName = ind.group || 'ESTRATÉGICOS';
        if (!groupMap[gName]) { groupMap[gName] = []; groups.push(gName); }
        groupMap[gName].push(ind);
      });

      body.innerHTML = `
        <!-- Faixa Executiva de Resumo -->
        <div class="grid grid-cols-2 md:grid-cols-5 gap-3">
          <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
            <div class="text-[10px] uppercase font-bold text-slate-400">Setor / Líder</div>
            <div class="text-sm font-black text-slate-900 mt-0.5">${sec.code}. ${sec.name}</div>
            <div class="text-xs text-sky-700 font-semibold">${sec.leader}</div>
          </div>
          <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
            <div class="text-[10px] uppercase font-bold text-slate-400">Ciclo Apresentado</div>
            <div class="text-lg font-black text-slate-900 mt-0.5">${MONTH_FULL_NAMES[m] || m}</div>
            <div class="text-[11px] text-slate-500 font-semibold">Mês ${m} / 2026</div>
          </div>
          <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
            <div class="text-[10px] uppercase font-bold text-slate-400">Metas Entregues</div>
            <div class="text-lg font-black text-emerald-600 mt-0.5">${sum.deliveredCount} / ${sum.evalCount}</div>
            <div class="text-[11px] text-slate-500 font-semibold">${sum.deliveryRate.toFixed(1)}% de aderência</div>
          </div>
          <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
            <div class="text-[10px] uppercase font-bold text-slate-400">Atingimento Médio</div>
            <div class="text-lg font-black ${sum.avgPct>=100?'text-emerald-600':'text-sky-700'} mt-0.5">${sum.avgPct.toFixed(1)}%</div>
            <div class="text-[11px] text-slate-500 font-semibold">${sum.avgPct>=100?'Acima da Meta':'Em Evolução'}</div>
          </div>
          <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
            <div class="text-[10px] uppercase font-bold text-slate-400">Pontuação na Régua</div>
            <div class="text-lg font-black text-amber-600 mt-0.5">${sum.totalPts} <span class="text-xs font-semibold text-slate-400">/ ${sum.maxPts} pts</span></div>
            <div class="text-[11px] text-slate-500 font-semibold">Indicadores Estratégicos</div>
          </div>
        </div>

        <!-- Grade de Cards Visuais estilo Painel BI -->
        ${groups.map(gName => `
          <div class="space-y-3">
            <div class="flex items-center justify-between border-b border-slate-200 pb-2">
              <div class="flex items-center gap-2">
                <span class="px-2.5 py-1 rounded-lg bg-slate-900 text-white text-xs font-black uppercase tracking-wider">${gName}</span>
                <span class="text-xs font-semibold text-slate-500">${groupMap[gName].length} indicadores estratégicos</span>
              </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              ${groupMap[gName].map(ind => {
                const mr = calcIndicatorMonth(ind, m);
                const rm = ruleCfg.metrics.find(rmItem => rmItem.name === ind.name);
                const rp = (mr.hasData && rm) ? calcRulePointsForValue(mr.r, rm, ruleCfg) : { pts: 0, tier: 'none' };
                const ok = mr.hasData && mr.atingida;
                const sitTxt = ind.situacaoAtual !== null && ind.situacaoAtual !== undefined ? formatVal(ind.situacaoAtual, ind.isPct) : (ind.situacaoRaw || '—');
                const metaLabel = mr.hasData ? formatVal(mr.p, ind.isPct) : '—';
                const realLabel = mr.hasData ? formatVal(mr.r, ind.isPct) : sitTxt;
                return `
                  <div class="bg-white border border-slate-200 rounded-xl shadow-sm overflow-hidden flex flex-col justify-between">
                    <div class="bg-gradient-to-b from-slate-100 to-slate-50 border-b border-slate-200 px-3.5 py-2 flex items-center justify-between gap-2">
                      <div class="text-xs font-extrabold text-slate-800 truncate" title="${ind.name}">${ind.name}</div>
                      <span class="px-2 py-0.5 rounded-full text-[10px] font-black shrink-0 ${ind.bomPara==='+'?'bg-emerald-100 text-emerald-700':'bg-indigo-100 text-indigo-700'}">${ind.bomPara === '+' ? '↑ Maior' : '↓ Menor'}</span>
                    </div>
                    <div class="p-3.5 space-y-2 flex-1 flex flex-col justify-between">
                      <div>
                        ${buildGaugeSvg(mr.hasData ? mr.pct : 0, mr.hasData, ok, metaLabel)}
                        <div class="text-center -mt-1">
                          <div class="text-lg font-black text-slate-900">Real: ${realLabel}</div>
                          <div class="mt-0.5 inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-extrabold ${!mr.hasData?'bg-slate-100 text-slate-500':ok?'bg-emerald-100 text-emerald-700':'bg-rose-100 text-rose-700'}">
                            ${mr.hasData ? `${mr.pct.toFixed(1)}% • ${ok ? 'Meta Atingida' : 'Abaixo da Meta'}` : 'Sem lançamento no mês'}
                          </div>
                        </div>
                      </div>
                      <div class="pt-1">
                        ${buildMonthlySparklineSvg(ind, m)}
                      </div>
                      <div class="flex items-center justify-between text-[11px] pt-2 border-t border-slate-100 text-slate-500">
                        <span>Meta (${m}): <strong class="text-slate-800">${metaLabel}</strong></span>
                        <span class="font-extrabold text-amber-700">${rp.pts} pts</span>
                      </div>
                    </div>
                  </div>
                `;
              }).join('')}
            </div>
          </div>
        `).join('')}
      `;
      lucide.createIcons();
    }
    function closePresentationModal() { document.getElementById('presentationModal').classList.add('hidden'); }
    function chooseAnotherSectorFromPresentation() {
      closePresentationModal();
      openPresentationModal();
    }
    function backToDashboardFromPresentation() {
      closePresentationModal();
      switchMainTab('dashboard');
    }

    function createSnapshot(label) {
      STATE.snapshots.unshift({ id: Date.now(), date: new Date().toLocaleString('pt-BR'), label, data: JSON.stringify(STATE.sectors) });
      STATE.snapshots = STATE.snapshots.slice(0, 15);
      saveState();
      renderSnapshotsList();
    }

    function openVersionModal() {
      renderActivityLogList();
      renderSnapshotsList();
      document.getElementById('versionModal').classList.remove('hidden');
      lucide.createIcons();
    }

    function renderActivityLogList() {
      const list = STATE.activityLog || [];
      const el = document.getElementById('activityLogList');
      if (!el) return;
      el.innerHTML = list.length ? list.map((item, idx) => `
        <div class="p-2.5 rounded-xl ${idx===0 ? 'bg-sky-50 border border-sky-200' : 'bg-slate-50 border border-slate-200'} flex items-center justify-between gap-2 text-xs">
          <div class="min-w-0">
            <div class="font-bold text-slate-800 flex items-center gap-1.5">
              <span>${item.userName}</span>
              <span class="px-1.5 py-0.5 rounded bg-white border border-slate-200 text-[10px] font-semibold text-slate-600">${item.userBadge}</span>
              ${idx===0 ? '<span class="px-1.5 py-0.5 rounded bg-sky-600 text-white text-[9px] font-black uppercase">Último</span>' : ''}
            </div>
            <div class="text-[11px] text-slate-600 mt-0.5">${item.action}${item.detail ? ' — ' + item.detail : ''}</div>
          </div>
          <div class="text-[10px] font-mono text-slate-500 shrink-0">${item.timestamp}</div>
        </div>
      `).join('') : '<p class="text-xs text-slate-400">Nenhuma alteração registrada ainda.</p>';
    }

    function renderSnapshotsList() {
      document.getElementById('snapshotsList').innerHTML = STATE.snapshots.length ? STATE.snapshots.map(s => `
        <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between text-xs">
          <div>
            <div class="font-bold text-slate-800">${s.label}</div>
            <div class="text-[11px] text-slate-500">${s.date}</div>
          </div>
          <button onclick="restoreSnapshot(${s.id})" class="px-3 py-1 rounded-lg bg-sky-600 text-white font-bold">Restaurar</button>
        </div>
      `).join('') : '<p class="text-xs text-slate-400">Nenhum ponto de restauração criado ainda.</p>';
    }

    function restoreSnapshot(id) {
      const snap = STATE.snapshots.find(s => s.id === id);
      if (!snap) return;
      STATE.sectors = JSON.parse(snap.data);
      saveState();
      document.getElementById('versionModal').classList.add('hidden');
      renderCurrentTab();
      logActivity('Restaurou Versão', snap.label);
      showToast('Versão restaurada!');
    }

    function resetAllToWorkbook() {
      localStorage.removeItem(STORAGE_KEY);
      STATE = loadState();
      document.getElementById('versionModal').classList.add('hidden');
      renderCurrentTab();
      showToast('Dados originais da planilha recarregados!');
    }

    function updateEditProfilePhotoPreview(p) {
      const prev = document.getElementById('epPhotoPreview');
      if (!prev || !p) return;
      if (p.photo) {
        prev.innerHTML = `<img src="${p.photo}" alt="${p.name}" class="w-full h-full object-cover">`;
      } else {
        prev.innerHTML = `<div class="w-full h-full bg-gradient-to-br ${p.color} flex items-center justify-center">${p.initials}</div>`;
      }
    }

    function refreshLoggedHeaderProfile(p) {
      const av = document.getElementById('headerAvatar');
      if (av) {
        av.className = `w-9 h-9 rounded-xl bg-gradient-to-br ${p.color} text-white font-bold flex items-center justify-center text-sm shadow-sm overflow-hidden`;
        if (p.photo) {
          av.innerHTML = `<img src="${p.photo}" alt="${p.name}" class="w-full h-full object-cover">`;
        } else {
          av.textContent = p.initials;
        }
      }
      const hn = document.getElementById('headerUserName');
      if (hn) hn.textContent = p.name;
      const dn = document.getElementById('dropUserName');
      if (dn) dn.textContent = p.name;
      const dr = document.getElementById('dropUserRole');
      if (dr) dr.textContent = p.role;
      const hp = document.getElementById('heroProfilePillText');
      if (hp) hp.textContent = `Perfil: ${p.name} (${p.badge})`;
    }

    function uploadEditProfilePhoto() {
      if (!CURRENT_USER) return;
      const p = STATE.profiles[CURRENT_USER.id];
      if (!p) return;
      const inp = document.createElement('input');
      inp.type = 'file';
      inp.accept = 'image/*';
      inp.onchange = (ev) => {
        const file = ev.target.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = (e) => {
          const img = new Image();
          img.onload = () => {
            const canvas = document.createElement('canvas');
            const size = 256;
            canvas.width = size; canvas.height = size;
            const ctx = canvas.getContext('2d');
            const minSide = Math.min(img.width, img.height);
            const sx = (img.width - minSide) / 2;
            const sy = (img.height - minSide) / 2;
            ctx.drawImage(img, sx, sy, minSide, minSide, 0, 0, size, size);
            p.photo = canvas.toDataURL('image/jpeg', 0.85);
            CURRENT_USER = p;
            saveState();
            updateEditProfilePhotoPreview(p);
            refreshLoggedHeaderProfile(p);
            renderProfileSelectionScreen();
            showToast(`Foto de ${p.name} atualizada!`);
          };
          img.src = e.target.result;
        };
        reader.readAsDataURL(file);
      };
      inp.click();
    }

    function removeEditProfilePhoto() {
      if (!CURRENT_USER) return;
      const p = STATE.profiles[CURRENT_USER.id];
      if (!p) return;
      p.photo = null;
      CURRENT_USER = p;
      saveState();
      updateEditProfilePhotoPreview(p);
      refreshLoggedHeaderProfile(p);
      renderProfileSelectionScreen();
      showToast('Foto removida!');
    }

    function openEditProfileModal() {
      document.getElementById('profileDropdown').classList.add('hidden');
      const p = STATE.profiles[CURRENT_USER.id] || CURRENT_USER;
      document.getElementById('epName').value = p.name;
      document.getElementById('epRole').value = p.role;
      document.getElementById('epPass').value = p.password;
      document.getElementById('epPass').type = 'password';
      updateEditProfilePhotoPreview(p);
      document.getElementById('editProfileModal').classList.remove('hidden');
      lucide.createIcons();
    }

    function saveProfileEdit() {
      const p = STATE.profiles[CURRENT_USER.id];
      p.name = document.getElementById('epName').value.trim() || p.name;
      p.role = document.getElementById('epRole').value.trim() || p.role;
      p.password = document.getElementById('epPass').value.trim() || p.password;
      CURRENT_USER = p;
      saveState();
      document.getElementById('editProfileModal').classList.add('hidden');
      refreshLoggedHeaderProfile(p);
      renderProfileSelectionScreen();
      logActivity('Editou Perfil de Acesso', p.name);
      showToast('Perfil e senha atualizados!');
    }

    function downloadTextFile(filename, content, mime) {
      const blob = new Blob([content], { type: mime });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = filename;
      a.click();
    }

    function exportHighlightsCSV() {
      const rows = ['Setor;Lider;T1_Pct;T2_Pct;T3_Pct;T4_Pct;Pontos_Ativo'];
      STATE.sectors.forEach(sec => {
        const s1 = calcSectorQuarterSummary(sec, 'T1').avgPct.toFixed(2);
        const s2 = calcSectorQuarterSummary(sec, 'T2').avgPct.toFixed(2);
        const s3 = calcSectorQuarterSummary(sec, 'T3').avgPct.toFixed(2);
        const s4 = calcSectorQuarterSummary(sec, 'T4').avgPct.toFixed(2);
        const pts = calcSectorQuarterSummary(sec, ACTIVE_QUARTER).totalPts;
        rows.push(`"${sec.code}. ${sec.name}";"${sec.leader}";${s1};${s2};${s3};${s4};${pts}`);
      });
      downloadTextFile(`Ateky_Destaques_${ACTIVE_QUARTER}_2026.csv`, rows.join('\n'), 'text/csv;charset=utf-8;');
    }

    function exportAuditCSV() {
      const qMonths = getActivePeriodMonths();
      const rows = [`Setor;Indicador;Nivel;BomPara;${qMonths.map(m=>m+'_Plan;'+m+'_Real;'+m+'_Pct').join(';')};Media_Tri_Pct`];
      STATE.sectors.forEach(sec => {
        sec.indicators.forEach(ind => {
          const mCols = qMonths.map(m => {
            const mr = calcIndicatorMonth(ind, m);
            return mr.hasData ? `${mr.p};${mr.r};${mr.pct.toFixed(2)}%` : ';;';
          }).join(';');
          const qr = calcIndicatorQuarter(ind, ACTIVE_QUARTER);
          rows.push(`"${sec.code}. ${sec.name}";"${ind.name.replace(/"/g,'')}";${ind.tier};${ind.bomPara};${mCols};${qr.hasData ? qr.avgPct.toFixed(2)+'%' : ''}`);
        });
      });
      downloadTextFile(`Ateky_Auditoria_${ACTIVE_QUARTER}_2026.csv`, rows.join('\n'), 'text/csv;charset=utf-8;');
    }

    function exportFullBackupJSON() {
      downloadTextFile('Ateky_Indicadores_2026_Backup.json', JSON.stringify(STATE, null, 2), 'application/json');
    }

    // Inicializar tela de perfis, restaurar sessão ativa (ao dar F5) e sincronizar Supabase
    renderProfileSelectionScreen();
    try {
      const savedSess = JSON.parse(localStorage.getItem(SESSION_STORAGE_KEY) || 'null');
      if (savedSess && savedSess.userId && STATE.profiles[savedSess.userId]) {
        if (savedSess.quarter && QUARTERS[savedSess.quarter]) ACTIVE_QUARTER = savedSess.quarter;
        if (savedSess.month) ACTIVE_MONTH = savedSess.month;
        if (savedSess.mainTab) ACTIVE_MAIN_TAB = savedSess.mainTab;
        if (savedSess.sectorTab) ACTIVE_SECTOR_TAB = savedSess.sectorTab;
        enterAppAs(STATE.profiles[savedSess.userId], true);
      }
    } catch (e) {}
    loadFromSupabase();

    // =========================================================================
    // MINI-PLAYER SPOTIFY FLUTUANTE
    // =========================================================================
    const SPOTIFY_STORAGE_KEY = 'ateky_spotify_url';
    const DEFAULT_SPOTIFY_EMBED = 'https://open.spotify.com/embed/playlist/37i9dQZF1DX8Uebhn9wzrS?utm_source=generator&theme=0';
    let SPOTIFY_OPEN = false;
    let SPOTIFY_MINIMIZED = false;

    function extractSpotifyEmbedUrl(rawUrl) {
      const url = (rawUrl || '').trim();
      if (!url) return null;
      const m = url.match(/open\.spotify\.com\/(?:intl-[a-z]+\/)?(track|album|playlist|episode|show)\/([a-zA-Z0-9]+)/);
      if (m) {
        return `https://open.spotify.com/embed/${m[1]}/${m[2]}?utm_source=generator&theme=0`;
      }
      return null;
    }

    function toggleSpotifyWidget() {
      const w = document.getElementById('spotifyFloatingWidget');
      if (!w) return;
      if (!SPOTIFY_OPEN) {
        SPOTIFY_OPEN = true;
        SPOTIFY_MINIMIZED = false;
        w.classList.remove('hidden');
        document.getElementById('spotifyBodyWrap').classList.remove('h-0', 'overflow-hidden', 'opacity-0');
        const iframe = document.getElementById('spotifyIframe');
        if (!iframe.src || iframe.src === 'about:blank') {
          iframe.src = localStorage.getItem(SPOTIFY_STORAGE_KEY) || DEFAULT_SPOTIFY_EMBED;
        }
      } else {
        SPOTIFY_OPEN = false;
        w.classList.add('hidden');
      }
      lucide.createIcons();
    }

    function minimizeSpotifyWidget() {
      const wrap = document.getElementById('spotifyBodyWrap');
      if (!wrap) return;
      SPOTIFY_MINIMIZED = !SPOTIFY_MINIMIZED;
      if (SPOTIFY_MINIMIZED) {
        wrap.classList.add('h-0', 'overflow-hidden', 'opacity-0');
      } else {
        wrap.classList.remove('h-0', 'overflow-hidden', 'opacity-0');
      }
    }

    function selectSpotifyPreset(embedUrl) {
      const iframe = document.getElementById('spotifyIframe');
      if (iframe) iframe.src = embedUrl;
      localStorage.setItem(SPOTIFY_STORAGE_KEY, embedUrl);
      showToast('Playlist do Spotify carregada!');
    }

    function loadSpotifyCustomUrl() {
      const inp = document.getElementById('spotifyCustomInput');
      const embed = extractSpotifyEmbedUrl(inp ? inp.value : '');
      if (!embed) {
        showToast('Cole um link válido do open.spotify.com (faixa, álbum ou playlist).');
        return;
      }
      selectSpotifyPreset(embed);
      inp.value = '';
    }
  </script>

  <!-- MINI-PLAYER SPOTIFY FLUTUANTE -->
  <div id="spotifyFloatingWidget" class="hidden fixed bottom-4 right-4 z-[9000] w-80 sm:w-96 bg-slate-950 text-white rounded-2xl shadow-2xl border border-emerald-500/30 overflow-hidden">
    <div class="px-3.5 py-2.5 bg-gradient-to-r from-[#121212] to-[#1a2e22] flex items-center justify-between border-b border-white/10">
      <div class="flex items-center gap-2">
        <span class="w-6 h-6 rounded-full bg-[#1DB954] text-slate-950 flex items-center justify-center"><svg class="w-3.5 h-3.5 fill-slate-950" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0C5.4 0 0 5.4 0 12s5.4 12 12 12 12-5.4 12-12S18.66 0 12 0zm5.521 17.34c-.24.359-.66.48-1.021.24-2.82-1.74-6.36-2.101-10.561-1.141-.418.122-.779-.179-.899-.539-.12-.421.18-.78.54-.9 4.56-1.021 8.52-.6 11.64 1.32.42.18.479.659.301 1.02zm1.44-3.3c-.301.42-.841.6-1.262.3-3.239-1.98-8.159-2.58-11.939-1.38-.479.12-1.02-.12-1.14-.6-.12-.48.12-1.021.6-1.141C9.6 9.9 15 10.561 18.72 12.84c.361.181.54.78.241 1.2zm.12-3.36C15.24 8.4 8.82 8.16 5.16 9.301c-.6.179-1.2-.181-1.38-.721-.18-.601.18-1.2.72-1.381 4.26-1.26 11.28-1.02 15.721 1.621.539.3.719 1.02.419 1.56-.299.421-1.02.599-1.559.3z"/></svg></span>
        <span class="text-xs font-extrabold tracking-tight">Spotify • Foco Ateky</span>
      </div>
      <div class="flex items-center gap-1">
        <button onclick="minimizeSpotifyWidget()" class="p-1 rounded-lg hover:bg-white/10 text-slate-300" title="Minimizar / Expandir"><i data-lucide="minus" class="w-3.5 h-3.5"></i></button>
        <button onclick="toggleSpotifyWidget()" class="p-1 rounded-lg hover:bg-white/10 text-slate-300" title="Fechar"><i data-lucide="x" class="w-3.5 h-3.5"></i></button>
      </div>
    </div>
    <div id="spotifyBodyWrap" class="transition-all duration-200">
      <div class="px-3 pt-2.5 pb-2 space-y-2 bg-[#121212]">
        <div class="flex flex-wrap gap-1.5">
          <button onclick="selectSpotifyPreset('https://open.spotify.com/embed/playlist/4lLAc3OP8EKMMzObJrWuxZ?utm_source=generator&theme=0')" class="px-2 py-1 rounded-lg bg-white/10 hover:bg-[#1DB954]/30 text-[10px] font-bold">Sertanejo</button>
          <button onclick="selectSpotifyPreset('https://open.spotify.com/embed/playlist/37i9dQZF1DWTkIwO2HDifB?utm_source=generator&theme=0')" class="px-2 py-1 rounded-lg bg-white/10 hover:bg-[#1DB954]/30 text-[10px] font-bold">Funk</button>
          <button onclick="selectSpotifyPreset('https://open.spotify.com/embed/playlist/6oET9lNk2V3uetULMfI92k?utm_source=generator&theme=0')" class="px-2 py-1 rounded-lg bg-white/10 hover:bg-[#1DB954]/30 text-[10px] font-bold">MPB</button>
          <button onclick="selectSpotifyPreset('https://open.spotify.com/embed/playlist/37i9dQZF1DWXRqgorJj26U?utm_source=generator&theme=0')" class="px-2 py-1 rounded-lg bg-white/10 hover:bg-[#1DB954]/30 text-[10px] font-bold">Rock</button>
          <button onclick="selectSpotifyPreset('https://open.spotify.com/embed/playlist/37i9dQZF1DX4UtSsGT1Sbe?utm_source=generator&theme=0')" class="px-2 py-1 rounded-lg bg-white/10 hover:bg-[#1DB954]/30 text-[10px] font-bold">Flashback</button>
          <button onclick="selectSpotifyPreset('https://open.spotify.com/embed/playlist/37i9dQZF1DX8Uebhn9wzrS?utm_source=generator&theme=0')" class="px-2 py-1 rounded-lg bg-white/10 hover:bg-[#1DB954]/30 text-[10px] font-bold">Chill Lofi</button>
          <button onclick="selectSpotifyPreset('https://open.spotify.com/embed/playlist/37i9dQZF1DWZeKCadgRdKQ?utm_source=generator&theme=0')" class="px-2 py-1 rounded-lg bg-white/10 hover:bg-[#1DB954]/30 text-[10px] font-bold">Deep Focus</button>
        </div>
        <div class="flex gap-1.5">
          <input id="spotifyCustomInput" type="text" placeholder="Cole link do Spotify (playlist/música)..." class="flex-1 bg-black/60 border border-white/15 rounded-lg px-2.5 py-1 text-[11px] text-white placeholder-slate-400 focus:outline-none focus:border-[#1DB954]">
          <button onclick="loadSpotifyCustomUrl()" class="px-2.5 py-1 rounded-lg bg-[#1DB954] hover:bg-[#1ed760] text-slate-950 text-[11px] font-extrabold">Abrir</button>
        </div>
      </div>
      <iframe id="spotifyIframe" style="border-radius:0" src="about:blank" width="100%" height="152" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>
    </div>
  </div>
</body>
</html>
'''

final_html = html_template.replace('__WORKBOOK_JSON__', data_json)
out_path = os.path.join(_BASE_DIR, 'index.html')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(final_html)

print(f'Generated {out_path} ({len(final_html)} bytes)')
