<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AI Mock Interviewer — Real-Time Multimodal Interview Platform</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: { sans: ['Inter', 'sans-serif'] },
        }
      }
    }
  </script>
  <style>
    body {
      font-family: 'Inter', sans-serif;
      background-color: #f8fafc;
      color: #0f172a;
    }
    /* Crisp light scrollbars */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #f1f5f9; }
    ::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 9999px; }
    ::-webkit-scrollbar-thumb:hover { background: #94a3b8; }
    @keyframes pulse-dot {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.35; }
    }
    .animate-pulse-dot { animation: pulse-dot 1.8s ease-in-out infinite; }
  </style>
</head>
<body class="min-h-screen flex flex-col bg-[#f8fafc] text-[#0f172a] antialiased selection:bg-blue-100 selection:text-blue-900">

  <!-- Toast Notification Banner (No alert/confirm) -->
  <div id="toast" class="fixed bottom-5 right-5 z-50 hidden max-w-sm rounded-xl border border-[#e2e8f0] bg-white px-4 py-3 text-sm text-[#0f172a] shadow-lg transition-all duration-200">
    <div class="flex items-center gap-2.5">
      <span id="toast-dot" class="h-2.5 w-2.5 shrink-0 rounded-full bg-[#2563eb]"></span>
      <span id="toast-msg" class="font-medium">Notification</span>
    </div>
  </div>

  <!-- 1. TOP NAVIGATION BAR -->
  <header class="sticky top-0 z-30 border-b border-[#e2e8f0] bg-white/95 backdrop-blur">
    <div class="mx-auto flex flex-wrap items-center justify-between gap-3 px-4 py-3 sm:px-6 max-w-[1600px]">
      <!-- Brand -->
      <div class="flex items-center gap-3">
        <div class="flex h-9 w-9 items-center justify-center rounded-lg bg-[#2563eb] text-white shadow-sm">
          <svg class="h-5 w-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
          </svg>
        </div>
        <div>
          <div class="flex items-center gap-2">
            <h1 class="text-sm font-bold tracking-tight text-[#0f172a] sm:text-base">AI Mock Interviewer</h1>
            <span class="rounded-md border border-blue-200 bg-blue-50 px-2 py-0.5 text-[11px] font-medium text-[#2563eb]">Real NLP Grader</span>
          </div>
          <p class="text-[11px] text-slate-500">Real-Time Multimodal Interview Platform • Local-First</p>
        </div>
      </div>

      <!-- Always-visible Privacy Badges -->
      <div class="flex flex-wrap items-center gap-2 text-xs font-medium">
        <div id="nav-cam-badge" class="flex items-center gap-1.5 rounded-full border border-[#e2e8f0] bg-slate-50 px-3 py-1.5 text-slate-600">
          <span id="nav-cam-dot" class="h-2 w-2 rounded-full bg-slate-400"></span>
          <span id="nav-cam-text">Camera OFF</span>
        </div>

        <button id="nav-mic-btn" type="button" class="flex items-center gap-1.5 rounded-full border border-[#e2e8f0] bg-slate-50 px-3 py-1.5 text-slate-700 transition hover:bg-slate-100">
          <span id="nav-mic-dot" class="h-2 w-2 rounded-full bg-slate-400"></span>
          <span id="nav-mic-text">Mic OFF</span>
        </button>

        <div class="hidden items-center gap-1.5 rounded-full border border-green-200 bg-green-50 px-3 py-1.5 text-[#16a34a] md:flex">
          <svg class="h-3.5 w-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
          </svg>
          <span>Local Processing Only • No Video Recorded</span>
        </div>
      </div>
    </div>
  </header>

  <!-- MAIN TWO-COLUMN LAYOUT -->
  <main class="mx-auto grid w-full max-w-[1600px] flex-1 grid-cols-1 gap-5 p-4 sm:p-6 lg:grid-cols-12">

    <!-- 2. LEFT PANEL: LIVE MULTIMODAL PREVIEW & METRICS -->
    <section class="flex flex-col gap-4 lg:col-span-5">
      <div class="overflow-hidden rounded-xl border border-[#e2e8f0] bg-white shadow-sm">
        <!-- Stage Header -->
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-[#e2e8f0] bg-slate-50/70 px-4 py-2.5 text-xs">
          <span class="font-semibold text-slate-700">Live Camera Preview</span>
          <span class="rounded border border-amber-200 bg-amber-50 px-2 py-0.5 text-[11px] font-medium text-[#d97706]">
            Simulated CV Estimate — no emotion detection
          </span>
        </div>

        <!-- Video / Light Standby Stage -->
        <div class="relative aspect-video w-full overflow-hidden bg-slate-100">
          <video id="webcam-video" autoplay playsinline muted class="hidden h-full w-full scale-x-[-1] object-cover"></video>

          <!-- Clean Light-Mode Standby Placeholder -->
          <div id="camera-standby" class="flex h-full w-full flex-col items-center justify-center p-6 text-center">
            <div class="mb-3 flex h-14 w-14 items-center justify-center rounded-full border border-[#e2e8f0] bg-white text-slate-400 shadow-sm">
              <svg class="h-7 w-7" fill="none" stroke="currentColor" stroke-width="1.6" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
              </svg>
            </div>
            <p class="text-sm font-semibold text-slate-700">Camera Standby</p>
            <p class="mt-1 max-w-xs text-xs text-slate-500">Click <strong>Turn Camera ON</strong> to enable your local browser webcam feed. Video never leaves your device.</p>
          </div>

          <!-- Toggleable CV Telemetry Overlay -->
          <div id="cv-overlay" class="pointer-events-none absolute inset-0 flex flex-col justify-between p-3 transition-opacity duration-200">
            <div class="flex flex-wrap items-start justify-between gap-2 text-[11px]">
              <div class="space-y-1 rounded-lg border border-[#e2e8f0]/90 bg-white/90 px-2.5 py-1.5 shadow-sm backdrop-blur">
                <div class="flex items-center gap-1.5">
                  <span class="h-1.5 w-1.5 rounded-full bg-[#16a34a]"></span>
                  <span class="text-slate-500">Face Visibility:</span>
                  <span id="cv-face" class="font-semibold text-slate-800">Standby</span>
                </div>
                <div class="flex items-center gap-1.5">
                  <span class="h-1.5 w-1.5 rounded-full bg-[#2563eb]"></span>
                  <span class="text-slate-500">Posture Note:</span>
                  <span id="cv-posture" class="font-semibold text-slate-800">Upright (est.)</span>
                </div>
              </div>
              <div class="rounded-lg border border-[#e2e8f0]/90 bg-white/90 px-2.5 py-1.5 shadow-sm backdrop-blur">
                <span class="text-slate-500">Head Pose:</span>
                <span id="cv-pose" class="ml-1 font-mono font-semibold text-slate-800">Yaw 0° • Pitch 0°</span>
              </div>
            </div>
            <div class="flex justify-end">
              <span class="rounded border border-[#e2e8f0] bg-white/90 px-2 py-0.5 text-[10px] font-medium text-slate-500 backdrop-blur">
                Simulated CV Estimate • no emotion detection
              </span>
            </div>
          </div>
        </div>

        <!-- Stage Controls -->
        <div class="flex flex-wrap items-center justify-between gap-2 border-t border-[#e2e8f0] bg-white px-4 py-3">
          <div class="flex flex-wrap items-center gap-2">
            <button id="btn-toggle-cam" type="button" class="flex items-center gap-1.5 rounded-lg bg-[#2563eb] px-3.5 py-2 text-xs font-semibold text-white shadow-sm transition hover:bg-blue-700 active:scale-[0.98]">
              <svg class="h-3.5 w-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
              </svg>
              <span id="btn-toggle-cam-text">Turn Camera ON</span>
            </button>
            <button id="btn-toggle-overlay" type="button" class="rounded-lg border border-[#e2e8f0] bg-white px-3 py-2 text-xs font-medium text-slate-700 transition hover:bg-slate-50">
              <span id="btn-toggle-overlay-text">Hide CV Overlay</span>
            </button>
          </div>
          <button id="btn-view-report" type="button" class="rounded-lg border border-[#e2e8f0] bg-slate-50 px-3 py-2 text-xs font-semibold text-[#2563eb] transition hover:bg-blue-50 hover:border-blue-200">
            View Analytics Report
          </button>
        </div>
      </div>

      <!-- Real-Time Objective Session Metrics (Zero fake numbers) -->
      <div class="rounded-xl border border-[#e2e8f0] bg-white p-4 shadow-sm">
        <div class="mb-3 flex items-center justify-between">
          <h2 class="text-xs font-semibold uppercase tracking-wider text-slate-500">Live Session Metrics (Real Data)</h2>
          <span id="live-answered-count" class="rounded-full bg-slate-100 px-2 py-0.5 text-[11px] font-medium text-slate-600">0 Answered</span>
        </div>
        <div class="grid grid-cols-2 gap-3 sm:grid-cols-4 lg:grid-cols-2">
          <div class="rounded-lg border border-[#e2e8f0] bg-slate-50/70 p-3">
            <div class="text-[11px] font-medium text-slate-500">Avg Tech Score</div>
            <div class="mt-0.5 text-xl font-bold text-[#0f172a]"><span id="live-avg-score">0</span><span class="text-xs font-normal text-slate-400">/100</span></div>
          </div>
          <div class="rounded-lg border border-[#e2e8f0] bg-slate-50/70 p-3">
            <div class="text-[11px] font-medium text-slate-500">Speaking Speed</div>
            <div class="mt-0.5 text-xl font-bold text-[#0f172a]"><span id="live-wpm">0</span> <span class="text-xs font-normal text-slate-400">WPM</span></div>
          </div>
          <div class="rounded-lg border border-[#e2e8f0] bg-slate-50/70 p-3">
            <div class="text-[11px] font-medium text-slate-500">Total Words</div>
            <div class="mt-0.5 text-xl font-bold text-[#0f172a]" id="live-words">0</div>
          </div>
          <div class="rounded-lg border border-[#e2e8f0] bg-slate-50/70 p-3">
            <div class="text-[11px] font-medium text-slate-500">Filler Words</div>
            <div class="mt-0.5 text-xl font-bold text-[#d97706]" id="live-fillers">0</div>
          </div>
        </div>
      </div>

      <!-- How the Real NLP Grader Works Card -->
      <div class="rounded-xl border border-[#e2e8f0] bg-white p-4 shadow-sm text-xs text-slate-600 leading-relaxed">
        <p class="font-semibold text-[#0f172a] mb-1">How Client-Side NLP Evaluation Works</p>
        <p>Every answer is tokenized, cleaned of stopwords, and scored strictly against the question's required technical concepts and synonyms. Short/irrelevant responses (e.g., <em>"it is test"</em>, <em>"idk"</em>, or &lt; 4 meaningful words) receive <strong>0–10%</strong> with honest feedback and the correct model answer.</p>
      </div>
    </section>

    <!-- 3. RIGHT PANEL: CONFIGURATION, LIVE TRANSCRIPT & INPUT -->
    <section class="flex flex-col gap-4 lg:col-span-7">
      <!-- Interview Configuration Bar -->
      <div class="rounded-xl border border-[#e2e8f0] bg-white p-4 shadow-sm">
        <div class="mb-3 flex flex-wrap items-center justify-between gap-2">
          <h2 class="text-sm font-semibold text-[#0f172a]">Interview Configuration</h2>
          <div class="flex items-center gap-2">
            <select id="voice-select" title="Choose Interviewer Voice" class="max-w-[165px] rounded-lg border border-[#e2e8f0] bg-white px-2 py-1 text-[11px] font-medium text-slate-700 outline-none transition focus:border-[#2563eb]">
              <option value="">Auto Voice</option>
            </select>
            <button id="btn-test-voice" type="button" class="rounded-lg border border-[#e2e8f0] bg-slate-50 px-2 py-1 text-[11px] font-medium text-[#2563eb] transition hover:bg-blue-50">
              Test
            </button>
            <button id="btn-tts-toggle" type="button" class="flex items-center gap-1.5 rounded-lg border border-[#e2e8f0] bg-slate-50 px-2.5 py-1 text-[11px] font-medium text-slate-700 transition hover:bg-slate-100">
              <span id="tts-dot" class="h-1.5 w-1.5 rounded-full bg-[#2563eb]"></span>
              <span id="tts-label">Voice TTS: ON</span>
            </button>
            <div class="flex items-center gap-1.5 rounded-lg border border-[#e2e8f0] bg-slate-50 px-2.5 py-1 font-mono text-xs font-semibold text-slate-700">
              <svg class="h-3.5 w-3.5 text-slate-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <span id="countdown-timer">15:00</span>
            </div>
          </div>
        </div>
        <div class="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-5">
          <div>
            <label for="role-select" class="mb-1 block text-[11px] font-medium text-slate-500">Role</label>
            <select id="role-select" class="w-full rounded-lg border border-[#e2e8f0] bg-white px-2.5 py-2 text-xs font-medium text-[#0f172a] outline-none transition focus:border-[#2563eb] focus:ring-2 focus:ring-blue-100">
              <option value="Backend Developer">Backend Developer</option>
              <option value="Frontend Developer">Frontend Developer</option>
              <option value="Python Developer">Python Developer</option>
              <option value="AI/ML Engineer">AI/ML Engineer</option>
              <option value="Data Scientist">Data Scientist</option>
            </select>
          </div>
          <div>
            <label for="niche-select" class="mb-1 block text-[11px] font-medium text-slate-500">Niche / Topic Focus</label>
            <select id="niche-select" class="w-full rounded-lg border border-[#e2e8f0] bg-white px-2.5 py-2 text-xs font-medium text-[#0f172a] outline-none transition focus:border-[#2563eb] focus:ring-2 focus:ring-blue-100">
              <option value="All">All Topics (Mixed)</option>
            </select>
          </div>
          <div>
            <label for="difficulty-select" class="mb-1 block text-[11px] font-medium text-slate-500">Difficulty</label>
            <select id="difficulty-select" class="w-full rounded-lg border border-[#e2e8f0] bg-white px-2.5 py-2 text-xs font-medium text-[#0f172a] outline-none transition focus:border-[#2563eb] focus:ring-2 focus:ring-blue-100">
              <option value="All">All Levels</option>
              <option value="Beginner">Beginner</option>
              <option value="Intermediate">Intermediate</option>
              <option value="Advanced">Advanced</option>
            </select>
          </div>
          <div>
            <label for="language-select" class="mb-1 block text-[11px] font-medium text-slate-500">Language</label>
            <select id="language-select" class="w-full rounded-lg border border-[#e2e8f0] bg-white px-2.5 py-2 text-xs font-medium text-[#0f172a] outline-none transition focus:border-[#2563eb] focus:ring-2 focus:ring-blue-100">
              <option value="Hinglish" selected>Hinglish (Mixed)</option>
              <option value="English">English</option>
              <option value="Hindi">Hindi (हिंदी)</option>
            </select>
          </div>
          <div>
            <label for="duration-select" class="mb-1 block text-[11px] font-medium text-slate-500">Duration</label>
            <select id="duration-select" class="w-full rounded-lg border border-[#e2e8f0] bg-white px-2.5 py-2 text-xs font-medium text-[#0f172a] outline-none transition focus:border-[#2563eb] focus:ring-2 focus:ring-blue-100">
              <option value="10">10 min</option>
              <option value="15" selected>15 min</option>
              <option value="20">20 min</option>
              <option value="30">30 min</option>
            </select>
          </div>
        </div>

        <div class="mt-3 flex flex-wrap items-center gap-2">
          <button id="btn-start" type="button" class="rounded-lg bg-[#2563eb] px-4 py-2 text-xs font-semibold text-white shadow-sm transition hover:bg-blue-700 active:scale-[0.98]">
            Start Interview
          </button>
          <button id="btn-pause" type="button" disabled class="rounded-lg border border-[#e2e8f0] bg-white px-3.5 py-2 text-xs font-medium text-slate-700 transition hover:bg-slate-50 disabled:cursor-not-allowed disabled:opacity-45">
            Pause
          </button>
          <button id="btn-end" type="button" disabled class="rounded-lg border border-red-200 bg-red-50 px-3.5 py-2 text-xs font-semibold text-[#dc2626] transition hover:bg-red-100 disabled:cursor-not-allowed disabled:opacity-45">
            End Interview
          </button>
          <button id="btn-barge-in" type="button" class="hidden rounded-lg border border-amber-200 bg-amber-50 px-3 py-2 text-xs font-semibold text-[#d97706] transition hover:bg-amber-100">
            Interrupt AI (Barge-In)
          </button>
          <span id="session-state-pill" class="ml-auto rounded-full border border-[#e2e8f0] bg-slate-50 px-2.5 py-1 text-[11px] font-mono font-semibold text-slate-600">IDLE</span>
        </div>
      </div>

      <!-- Live Interview Transcript Card -->
      <div class="flex flex-1 flex-col overflow-hidden rounded-xl border border-[#e2e8f0] bg-white shadow-sm min-h-[460px]">
        <div class="flex items-center justify-between border-b border-[#e2e8f0] bg-slate-50/70 px-4 py-2.5">
          <h2 class="text-xs font-semibold uppercase tracking-wider text-slate-600">Live Interview Transcript</h2>
          <span id="q-progress" class="text-[11px] font-medium text-slate-500">Ready</span>
        </div>

        <!-- Scrollable Feed -->
        <div id="transcript-box" class="flex-1 space-y-4 overflow-y-auto p-4 text-sm">
          <div class="rounded-xl border border-[#e2e8f0] bg-slate-50 p-4 text-xs text-slate-600 leading-relaxed">
            Select your <strong>Role</strong> (Backend, Frontend, Python, AI/ML, or Data Science), then click <strong class="text-[#2563eb]">Start Interview</strong>. You can type your answers or click <strong>Mic Dictate</strong> to speak directly using your browser's speech recognition.
          </div>
        </div>

        <!-- Live Two-Way Interaction Strip (Quick Prompts + Active Voice Wave) -->
        <div class="flex flex-wrap items-center justify-between gap-2 border-t border-[#e2e8f0] bg-white px-4 py-2 text-[11px]">
          <div class="flex flex-wrap items-center gap-1.5">
            <span class="font-semibold text-slate-500 mr-1">Quick Live Test:</span>
            <button type="button" onclick="sendQuickInteraction('Can you hear me?')" class="rounded-full border border-[#e2e8f0] bg-slate-50 px-2.5 py-1 font-medium text-slate-700 transition hover:border-blue-200 hover:bg-blue-50 hover:text-[#2563eb]">
              "Can you hear me?"
            </button>
            <button type="button" onclick="sendQuickInteraction('Repeat the question')" class="rounded-full border border-[#e2e8f0] bg-slate-50 px-2.5 py-1 font-medium text-slate-700 transition hover:border-blue-200 hover:bg-blue-50 hover:text-[#2563eb]">
              "Repeat Question"
            </button>
            <button type="button" onclick="sendQuickInteraction('Hindi mein bolo')" class="rounded-full border border-[#e2e8f0] bg-slate-50 px-2.5 py-1 font-medium text-slate-700 transition hover:border-blue-200 hover:bg-blue-50 hover:text-[#2563eb]">
              "Hindi mein bolo"
            </button>
          </div>
          <div id="live-wave-indicator" class="hidden items-center gap-1 text-[#16a34a] font-medium">
            <span class="inline-block h-2.5 w-1 rounded-full bg-[#16a34a] animate-pulse"></span>
            <span class="inline-block h-4 w-1 rounded-full bg-[#16a34a] animate-pulse" style="animation-delay:0.15s"></span>
            <span class="inline-block h-3 w-1 rounded-full bg-[#16a34a] animate-pulse" style="animation-delay:0.3s"></span>
            <span id="live-wave-label" class="ml-1">Live</span>
          </div>
        </div>

        <!-- Auto-Next Countdown Banner (Shown right after evaluation) -->
        <div id="auto-next-banner" class="hidden flex-wrap items-center justify-between gap-2 border-t border-blue-200 bg-blue-50 px-4 py-2.5 text-xs">
          <div class="flex items-center gap-2 font-medium text-[#2563eb]">
            <span class="h-2 w-2 rounded-full bg-[#2563eb] animate-pulse-dot"></span>
            <span id="auto-next-text">Moving to next question in 5s...</span>
          </div>
          <div class="flex items-center gap-2">
            <button id="btn-pause-autonext" type="button" class="rounded-md border border-blue-200 bg-white px-2.5 py-1 text-[11px] font-semibold text-slate-700 transition hover:bg-slate-50">
              Pause Auto-Next
            </button>
            <button id="btn-next-now" type="button" class="rounded-md bg-[#2563eb] px-2.5 py-1 text-[11px] font-semibold text-white transition hover:bg-blue-700">
              Next Question Now
            </button>
          </div>
        </div>

        <!-- Bottom Answer Input Bar -->
        <div class="border-t border-[#e2e8f0] bg-slate-50/70 p-3">
          <div class="flex flex-col gap-2">
            <textarea id="answer-input" rows="2" placeholder="Say or type 'Can you hear me?' anytime, or start the interview to answer..." class="w-full resize-none rounded-lg border border-[#e2e8f0] bg-white px-3 py-2 text-sm text-[#0f172a] placeholder-slate-400 outline-none transition focus:border-[#2563eb] focus:ring-2 focus:ring-blue-100"></textarea>
            <div class="flex flex-wrap items-center justify-between gap-2">
              <div class="flex flex-wrap items-center gap-2">
                <button id="btn-mic-dictate" type="button" class="flex items-center gap-1.5 rounded-lg border border-[#e2e8f0] bg-white px-3 py-1.5 text-xs font-medium text-slate-700 transition hover:bg-slate-100">
                  <svg class="h-3.5 w-3.5 text-slate-500" id="dictate-icon" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" />
                  </svg>
                  <span id="btn-mic-dictate-text">Mic Dictate</span>
                </button>
                <label class="flex items-center gap-1.5 text-[11px] font-medium text-slate-600 cursor-pointer select-none">
                  <input id="auto-send-voice" type="checkbox" checked class="h-3.5 w-3.5 rounded border-slate-300 text-[#2563eb] focus:ring-blue-200" />
                  <span>Auto-reply on voice</span>
                </label>
                <span id="dictate-status" class="text-[11px] text-slate-500"></span>
              </div>
              <button id="btn-submit-answer" type="button" class="rounded-lg bg-[#2563eb] px-4 py-1.5 text-xs font-semibold text-white shadow-sm transition hover:bg-blue-700">
                Send / Evaluate
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- 4. REAL POST-INTERVIEW ANALYTICS DASHBOARD MODAL -->
  <div id="analytics-modal" class="fixed inset-0 z-50 hidden items-center justify-center bg-slate-900/40 p-4 backdrop-blur-sm">
    <div class="flex max-h-[90vh] w-full max-w-4xl flex-col overflow-hidden rounded-2xl border border-[#e2e8f0] bg-white shadow-2xl">
      <!-- Header -->
      <div class="flex items-center justify-between border-b border-[#e2e8f0] px-6 py-4">
        <div>
          <h2 class="text-lg font-bold text-[#0f172a]">Post-Interview Analytics Report</h2>
          <p id="report-subtitle" class="text-xs text-slate-500">Calculated dynamically from your actual session responses</p>
        </div>
        <button id="btn-close-modal" type="button" class="rounded-lg p-1.5 text-slate-400 transition hover:bg-slate-100 hover:text-slate-700">
          <svg class="h-5 w-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>

      <!-- Body -->
      <div id="report-body" class="flex-1 space-y-6 overflow-y-auto p-6">
        <!-- Empty state warning when 0 answers submitted -->
        <div id="report-empty-notice" class="hidden rounded-xl border border-amber-200 bg-amber-50 p-4 text-sm text-[#d97706]">
          <strong>No answers submitted yet</strong> — complete at least 1 question to generate real metrics. All scores below are genuinely <strong>0/100</strong>.
        </div>

        <!-- Objective KPIs -->
        <div class="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6">
          <div class="rounded-xl border border-[#e2e8f0] bg-slate-50 p-3">
            <div class="text-[11px] font-medium text-slate-500">Tech Score</div>
            <div class="mt-1 text-xl font-bold text-[#0f172a]"><span id="rep-tech">0</span><span class="text-xs font-normal text-slate-400">/100</span></div>
          </div>
          <div class="rounded-xl border border-[#e2e8f0] bg-slate-50 p-3">
            <div class="text-[11px] font-medium text-slate-500">Communication</div>
            <div class="mt-1 text-xl font-bold text-[#0f172a]"><span id="rep-comm">0</span><span class="text-xs font-normal text-slate-400">/100</span></div>
          </div>
          <div class="rounded-xl border border-[#e2e8f0] bg-slate-50 p-3">
            <div class="text-[11px] font-medium text-slate-500">Avg Relevance</div>
            <div class="mt-1 text-xl font-bold text-[#2563eb]"><span id="rep-rel">0</span>%</div>
          </div>
          <div class="rounded-xl border border-[#e2e8f0] bg-slate-50 p-3">
            <div class="text-[11px] font-medium text-slate-500">Total Words</div>
            <div class="mt-1 text-xl font-bold text-[#0f172a]" id="rep-words">0</div>
          </div>
          <div class="rounded-xl border border-[#e2e8f0] bg-slate-50 p-3">
            <div class="text-[11px] font-medium text-slate-500">Filler Words</div>
            <div class="mt-1 text-xl font-bold text-[#d97706]" id="rep-fillers">0</div>
          </div>
          <div class="rounded-xl border border-[#e2e8f0] bg-slate-50 p-3">
            <div class="text-[11px] font-medium text-slate-500">Avg WPM / Time</div>
            <div class="mt-1 text-base font-bold text-[#0f172a]"><span id="rep-wpm">0</span> <span class="text-[10px] font-normal text-slate-400">WPM</span></div>
            <div class="text-[10px] text-slate-500" id="rep-duration">00:00</div>
          </div>
        </div>

        <!-- Per-Question Breakdown Table -->
        <div>
          <h3 class="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500">Per-Question Evaluation Breakdown</h3>
          <div class="overflow-x-auto rounded-xl border border-[#e2e8f0]">
            <table class="w-full text-left text-xs">
              <thead class="border-b border-[#e2e8f0] bg-slate-50 text-slate-600">
                <tr>
                  <th class="px-3 py-2.5 font-semibold">Question</th>
                  <th class="px-3 py-2.5 font-semibold whitespace-nowrap">Your Score</th>
                  <th class="px-3 py-2.5 font-semibold">Matched Concepts</th>
                  <th class="px-3 py-2.5 font-semibold">Missing Concepts</th>
                </tr>
              </thead>
              <tbody id="rep-table-body" class="divide-y divide-[#e2e8f0] bg-white">
                <tr><td colspan="4" class="px-3 py-4 text-center text-slate-400">No questions evaluated yet.</td></tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- Strongest / Weakest Answers -->
        <div class="grid grid-cols-1 gap-3 sm:grid-cols-2">
          <div class="rounded-xl border border-green-200 bg-green-50/70 p-4">
            <div class="mb-1 text-[11px] font-semibold uppercase tracking-wider text-[#16a34a]">Strongest Answer</div>
            <p id="rep-strongest" class="text-xs text-slate-700 leading-relaxed">No answer recorded yet.</p>
          </div>
          <div class="rounded-xl border border-red-200 bg-red-50/70 p-4">
            <div class="mb-1 text-[11px] font-semibold uppercase tracking-wider text-[#dc2626]">Weakest Answer</div>
            <p id="rep-weakest" class="text-xs text-slate-700 leading-relaxed">No answer recorded yet.</p>
          </div>
        </div>

        <!-- Personalized Recommendations -->
        <div class="rounded-xl border border-[#e2e8f0] bg-slate-50 p-4">
          <h4 class="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-600">Personalized Improvement Recommendations</h4>
          <ul id="rep-recommendations" class="list-inside list-disc space-y-1.5 text-xs text-slate-700">
            <li>Complete at least one interview question to receive tailored recommendations.</li>
          </ul>
        </div>
      </div>

      <!-- Footer -->
      <div class="flex flex-wrap items-center justify-between gap-3 border-t border-[#e2e8f0] bg-slate-50 px-6 py-3.5">
        <button id="btn-delete-history" type="button" class="flex items-center gap-1.5 rounded-lg border border-red-200 bg-white px-3.5 py-2 text-xs font-semibold text-[#dc2626] transition hover:bg-red-50">
          <svg class="h-3.5 w-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
          </svg>
          Delete Session History
        </button>
        <button id="btn-close-report" type="button" class="rounded-lg bg-[#2563eb] px-5 py-2 text-xs font-semibold text-white transition hover:bg-blue-700">
          Done
        </button>
      </div>
    </div>
  </div>

  <!-- APPLICATION SCRIPT -->
  <script>
    // =========================================================================
    // 2. REAL-TIME CONVERSATIONAL HANDLER (Audio checks, greetings, repeats)
    // =========================================================================
    function handleConversationalIntent(rawText) {
      const t = rawText.toLowerCase().trim();
      const lang = languageSelect.value || 'Hinglish';
      const q = sessionQuestions[currentQIndex];

      const isAudioCheck = /(can you hear|can u hear|hear me|here me|audible|sunai de raha|awaaz aa rahi|awaz aa rahi|mic check|are you there|you there|reply please|reply me|can you reply|hey interviewer|are you listening)/.test(t);
      const isGreeting = /^(hi|hello|hey|namaste|good morning|good afternoon|good evening|hlo|yo)\b/.test(t) && t.split(/\s+/).length <= 5;
      const isRepeat = /(repeat|again|dobara|phir se|fir se|samajh nahi|what was the question)/.test(t);
      const isSwitchHindi = /(speak in hindi|hindi mein|hindi me bolo|in hindi)/.test(t);
      const isSwitchHinglish = /(hinglish|mix language)/.test(t);
      const isSwitchEnglish = /(speak in english|english please|in english|english mein)/.test(t);

      if (isAudioCheck) {
        if (lang === 'Hindi') return 'जी हाँ, मैं आपको बिल्कुल साफ़ सुन पा रहा हूँ! आपका माइक ठीक से काम कर रहा है। आप आराम से अपना जवाब शुरू कर सकते हैं।';
        if (lang === 'Hinglish') return 'Haan ji bilkul! Main aapko clearly sun pa raha hoon. Aapka mic sahi chal raha hai — aaram se apna answer boliye.';
        return 'Yes, I can hear you loud and clear! Your microphone is working great. Please go ahead with your answer whenever you are ready.';
      }
      if (isGreeting) {
        if (lang === 'Hindi') return 'नमस्ते! मैं तैयार हूँ। चलिए सीधे सवाल पर आते हैं — आप आराम से जवाब दीजिए।';
        if (lang === 'Hinglish') return 'Hello! Kaise hain aap? Main bilkul ready hoon. Aap current question ka answer dijiye, phir hum aage badhenge.';
        return 'Hello! I am ready whenever you are. Feel free to answer the current question.';
      }
      if (isRepeat && q) {
        if (lang === 'Hindi') return `ज़रूर, मैं सवाल दोहराता हूँ: ${q.question}`;
        if (lang === 'Hinglish') return `Bilkul, main question repeat karta hoon: ${q.question}`;
        return `Of course, here is the question again: ${q.question}`;
      }
      if (isSwitchHindi) {
        languageSelect.value = 'Hindi';
        return 'ठीक है! अब हम हिंदी में बातचीत करेंगे।';
      }
      if (isSwitchHinglish) {
        languageSelect.value = 'Hinglish';
        return 'Done! Ab hum natural Hinglish mein interview continue karenge.';
      }
      if (isSwitchEnglish) {
        languageSelect.value = 'English';
        return 'Sure! We will continue the interview in English.';
      }
      return null;
    }

    function renderConversationReply(userText, replyText) {
      const userCard = document.createElement('div');
      userCard.className = 'ml-4 rounded-xl border border-[#e2e8f0] bg-slate-50 p-3';
      userCard.innerHTML = `
        <div class="mb-0.5 text-[11px] font-semibold text-slate-600">You (Conversation)</div>
        <p class="text-sm text-[#0f172a]">${escapeHTML(userText)}</p>
      `;
      transcriptBox.appendChild(userCard);

      const botCard = document.createElement('div');
      botCard.className = 'rounded-xl border border-indigo-200 bg-indigo-50/70 p-3';
      botCard.innerHTML = `
        <div class="mb-0.5 text-[11px] font-semibold text-indigo-700">Interviewer (Live Reply)</div>
        <p class="text-sm text-[#0f172a] leading-relaxed">${escapeHTML(replyText)}</p>
      `;
      transcriptBox.appendChild(botCard);
      scrollTranscript();
      speakText(replyText);
    }

    // =========================================================================
    // 2B. REAL CLIENT-SIDE NLP ANSWER EVALUATION ENGINE
    // =========================================================================
    const QUESTION_BANK = {
      "Backend Developer": [
        {
          niche: "APIs",
          difficulty: "Intermediate",
          question: "What is the key difference between REST and GraphQL, and when would you choose one over the other?",
          concepts: [
            { label: "multiple endpoints vs single endpoint", terms: ["endpoint", "endpoints", "single endpoint", "multiple endpoints"] },
            { label: "over-fetching / under-fetching", terms: ["overfetching", "over-fetching", "underfetching", "under-fetching", "exact data", "only what you need"] },
            { label: "schema / strong typing", terms: ["schema", "typed", "strongly typed", "type system"] },
            { label: "HTTP caching", terms: ["cache", "caching", "http caching", "cdn"] },
            { label: "client-driven queries", terms: ["query", "queries", "client", "flexible"] }
          ],
          modelAnswer: "REST exposes multiple resource-based endpoints and integrates naturally with standard HTTP caching, making it great for simple CRUD APIs and public services. GraphQL uses a single strongly-typed endpoint where clients request the exact fields they need, preventing over-fetching and under-fetching in complex frontends with nested data."
        },
        {
          niche: "Databases",
          difficulty: "Intermediate",
          question: "How does a database index speed up read queries, and what is the main trade-off on writes?",
          concepts: [
            { label: "B-Tree / lookup structure", terms: ["b-tree", "btree", "tree", "hash", "data structure", "lookup", "sorted"] },
            { label: "avoids full table scan", terms: ["full table scan", "table scan", "scan", "logarithmic", "o(log n)"] },
            { label: "slower writes (INSERT/UPDATE/DELETE)", terms: ["write", "writes", "insert", "update", "delete", "slower"] },
            { label: "extra storage / disk space", terms: ["storage", "disk", "space", "memory", "overhead"] }
          ],
          modelAnswer: "An index maintains a separate sorted data structure (commonly a B-Tree) that lets the database locate matching rows in logarithmic time instead of performing a full table scan. The trade-off is extra disk/memory usage and slower INSERT, UPDATE, and DELETE operations because the index must also be updated."
        },
        {
          niche: "System Design",
          difficulty: "Advanced",
          question: "How would you design a rate limiter for a public API? Mention a common algorithm.",
          concepts: [
            { label: "token bucket / leaky bucket / sliding window", terms: ["token bucket", "leaky bucket", "sliding window", "fixed window", "algorithm"] },
            { label: "Redis / distributed store", terms: ["redis", "distributed", "in-memory", "shared cache", "counter"] },
            { label: "HTTP 429 Too Many Requests", terms: ["429", "too many requests", "status code", "throttle", "reject"] },
            { label: "key by user/IP/API key", terms: ["ip", "user", "api key", "identifier", "per user"] }
          ],
          modelAnswer: "Use a fast shared store like Redis to track request counts keyed by user ID, API key, or IP address. Apply an algorithm such as Token Bucket or Sliding Window Log to enforce quotas smoothly across multiple servers, and return HTTP 429 (Too Many Requests) with a Retry-After header when the limit is exceeded."
        },
        {
          niche: "Caching",
          difficulty: "Beginner",
          question: "What is caching with Redis, and what is the cache-aside pattern?",
          concepts: [
            { label: "in-memory fast storage", terms: ["in-memory", "memory", "ram", "fast", "latency"] },
            { label: "check cache first", terms: ["check cache", "cache hit", "hit", "miss", "first"] },
            { label: "fallback to database", terms: ["database", "db", "source of truth", "query"] },
            { label: "TTL / expiration / invalidation", terms: ["ttl", "expire", "expiration", "invalidation", "stale"] }
          ],
          modelAnswer: "Redis stores frequently accessed data in memory for sub-millisecond reads, reducing database load. In the cache-aside pattern, the app checks Redis first: on a cache hit it returns the data immediately; on a cache miss it queries the database, saves the result in Redis with a TTL (expiration), and returns it."
        },
        {
          niche: "Architecture",
          difficulty: "Intermediate",
          question: "Compare microservices and a monolith architecture. What are the main trade-offs?",
          concepts: [
            { label: "single deployable unit (monolith)", terms: ["monolith", "single", "one codebase", "simple", "coupled"] },
            { label: "independent scaling/deployment", terms: ["independent", "scale", "scaling", "deploy", "microservices"] },
            { label: "network latency & complexity", terms: ["network", "latency", "complexity", "distributed", "overhead"] },
            { label: "fault isolation", terms: ["fault", "isolation", "resilience", "failure"] }
          ],
          modelAnswer: "A monolith bundles all logic into a single deployable unit, which is simpler to build, debug, and test early on. Microservices split features into independently deployable services offering better team autonomy, fault isolation, and targeted scaling—at the cost of higher distributed-system complexity, network latency, and observability overhead."
        }
      ],
      "Frontend Developer": [
        {
          niche: "React & DOM",
          difficulty: "Intermediate",
          question: "What is the Virtual DOM and how does reconciliation improve UI performance?",
          concepts: [
            { label: "in-memory lightweight representation", terms: ["in-memory", "memory", "lightweight", "copy", "javascript object", "tree"] },
            { label: "diffing algorithm", terms: ["diff", "diffing", "compare", "changes", "previous"] },
            { label: "minimal real DOM updates", terms: ["minimal", "batch", "real dom", "re-render", "update", "expensive"] },
            { label: "keys for lists", terms: ["key", "keys", "list"] }
          ],
          modelAnswer: "The Virtual DOM is a lightweight in-memory representation of the real DOM. When state changes, React builds a new virtual tree, diffs it against the previous one (reconciliation), and batches only the minimal necessary changes to the real DOM—avoiding expensive full repaints. Stable `key` props help match list items efficiently."
        },
        {
          niche: "CSS Layout",
          difficulty: "Beginner",
          question: "When should you use CSS Flexbox versus CSS Grid?",
          concepts: [
            { label: "1D vs 2D layout", terms: ["1d", "one-dimensional", "one dimensional", "2d", "two-dimensional", "two dimensional"] },
            { label: "rows OR columns (Flexbox)", terms: ["row", "column", "axis", "flex", "flexbox", "navbar", "alignment"] },
            { label: "rows AND columns (Grid)", terms: ["grid", "rows and columns", "template", "dashboard", "areas"] }
          ],
          modelAnswer: "Flexbox is designed for one-dimensional layouts—aligning items along a single row or column (like navbars, toolbars, or card headers). CSS Grid is designed for two-dimensional layouts—controlling both rows and columns simultaneously (like full page shells, dashboards, or galleries)."
        },
        {
          niche: "JavaScript",
          difficulty: "Advanced",
          question: "Explain the JavaScript Event Loop and the difference between microtasks and macrotasks.",
          concepts: [
            { label: "single-threaded & call stack", terms: ["single-threaded", "single thread", "call stack", "stack", "non-blocking"] },
            { label: "microtasks (Promises)", terms: ["microtask", "microtasks", "promise", "promises", "queueMicrotask", "then"] },
            { label: "macrotasks (setTimeout/events)", terms: ["macrotask", "macrotasks", "settimeout", "setinterval", "task queue", "callback queue"] },
            { label: "priority order", terms: ["before", "priority", "first", "drain", "empty"] }
          ],
          modelAnswer: "JavaScript runs on a single thread using a call stack. After the call stack clears, the event loop drains the entire microtask queue (e.g., Promise `.then` callbacks) BEFORE executing the next macrotask (e.g., `setTimeout`, DOM events). That's why resolved promises always run before `setTimeout(..., 0)`."
        },
        {
          niche: "Performance",
          difficulty: "Intermediate",
          question: "How does memoization help optimize frontend performance in React?",
          concepts: [
            { label: "caching computed results", terms: ["cache", "caching", "store", "remember", "reuse"] },
            { label: "prevent unnecessary re-renders", terms: ["re-render", "rerender", "skip", "avoid", "unnecessary"] },
            { label: "React.memo / useMemo / useCallback", terms: ["usememo", "usecallback", "react.memo", "memo"] },
            { label: "dependency array", terms: ["dependency", "dependencies", "deps", "props"] }
          ],
          modelAnswer: "Memoization caches expensive calculations or component outputs and only recomputes them when their inputs (dependencies) change. In React, `React.memo`, `useMemo`, and `useCallback` prevent unnecessary re-renders and heavy recalculations, though overusing them adds memory and comparison overhead."
        },
        {
          niche: "Accessibility",
          difficulty: "Beginner",
          question: "Why are semantic HTML and web accessibility (a11y) important?",
          concepts: [
            { label: "screen readers / assistive tech", terms: ["screen reader", "assistive", "blind", "vision", "aria"] },
            { label: "keyboard navigation", terms: ["keyboard", "tab", "focus", "navigation"] },
            { label: "semantic tags", terms: ["semantic", "header", "nav", "main", "button", "article", "seo"] }
          ],
          modelAnswer: "Semantic HTML tags like `<nav>`, `<main>`, `<button>`, and `<article>` convey meaning and structure to browsers, search engines (SEO), and screen readers. Paired with proper labels, color contrast, and keyboard navigation (`tab`/focus states), it ensures everyone—including users with disabilities—can use the app."
        }
      ],
      "Python Developer": [
        {
          niche: "Concurrency",
          difficulty: "Advanced",
          question: "What is Python's GIL (Global Interpreter Lock), and how does it affect threading vs multiprocessing?",
          concepts: [
            { label: "one thread executes bytecode at a time", terms: ["mutex", "lock", "one thread", "bytecode", "cpython", "single thread"] },
            { label: "I/O-bound tasks (threading/asyncio)", terms: ["i/o", "io", "network", "disk", "wait", "threading", "asyncio"] },
            { label: "CPU-bound tasks (multiprocessing)", terms: ["cpu", "cpu-bound", "multiprocessing", "processes", "parallel", "cores"] }
          ],
          modelAnswer: "The GIL is a mutex in CPython that allows only one thread to execute Python bytecode at a time. Threading (or `asyncio`) still speeds up I/O-bound tasks because the GIL is released while waiting on network/disk. For true parallel CPU-bound work across cores, you must use `multiprocessing`."
        },
        {
          niche: "Core Python",
          difficulty: "Intermediate",
          question: "What are Python decorators and give a practical use case?",
          concepts: [
            { label: "higher-order function / wraps another function", terms: ["function", "wrap", "wrapper", "takes a function", "higher-order", "modify"] },
            { label: "@ syntax", terms: ["@", "syntax", "annotation", "sugar"] },
            { label: "use case (logging, auth, timing, caching)", terms: ["logging", "auth", "authentication", "timing", "cache", "retry", "lru_cache"] },
            { label: "functools.wraps", terms: ["wraps", "functools", "metadata"] }
          ],
          modelAnswer: "A decorator is a callable that takes a function, wraps it with extra behavior, and returns a new function—applied cleanly with the `@decorator` syntax. Common uses include logging, authentication checks, timing execution, and caching (`@lru_cache`). Using `@functools.wraps` preserves the original function's metadata."
        },
        {
          niche: "Memory & Data",
          difficulty: "Beginner",
          question: "What is the difference between a generator and a list in Python?",
          concepts: [
            { label: "lazy evaluation / yield", terms: ["yield", "lazy", "on demand", "one at a time", "iterator"] },
            { label: "memory efficiency", terms: ["memory", "ram", "efficient", "large", "stream"] },
            { label: "eager storage (list)", terms: ["list", "all items", "store", "index", "indexing", "reusable"] }
          ],
          modelAnswer: "A list computes and stores every element in memory at once, allowing indexing and repeated iteration. A generator uses `yield` to produce items lazily one at a time, making it far more memory-efficient for large files or infinite streams—though it can only be consumed once."
        },
        {
          niche: "Pitfalls",
          difficulty: "Intermediate",
          question: "Why are mutable default arguments dangerous in Python functions, and how do you fix them?",
          concepts: [
            { label: "evaluated once at definition time", terms: ["once", "definition", "import", "shared", "persists", "same object"] },
            { label: "lists/dicts retain state across calls", terms: ["list", "dict", "state", "bug", "previous", "calls", "mutated"] },
            { label: "fix using None sentinel", terms: ["none", "if", "is none", "default none"] }
          ],
          modelAnswer: "Default argument expressions are evaluated only once when the function is defined, not on every call. So a default like `def add(item, items=[])` shares the same list across calls, causing state bugs. Fix it by defaulting to `None` and creating a fresh list inside the function body (`if items is None: items = []`)."
        },
        {
          niche: "OOP",
          difficulty: "Advanced",
          question: "What is Method Resolution Order (MRO) in Python's multiple inheritance?",
          concepts: [
            { label: "lookup order for methods/attributes", terms: ["order", "lookup", "search", "inheritance", "multiple"] },
            { label: "C3 linearization", terms: ["c3", "linearization", "algorithm"] },
            { label: "super() and .mro()", terms: ["super", "mro()", "__mro__", "diamond"] }
          ],
          modelAnswer: "MRO defines the deterministic order Python searches classes when resolving methods or attributes in multiple inheritance (solving the diamond problem). Python computes it using the C3 linearization algorithm. You can inspect it with `ClassName.mro()` and follow it safely using `super()`."
        }
      ],
      "AI/ML Engineer": [
        {
          niche: "LLMs & RAG",
          difficulty: "Intermediate",
          question: "Explain RAG (Retrieval-Augmented Generation) architecture and why it reduces hallucinations.",
          concepts: [
            { label: "embeddings & vector database", terms: ["embedding", "embeddings", "vector", "vector db", "faiss", "chroma", "pinecone", "similarity"] },
            { label: "chunking & retrieval", terms: ["chunk", "chunking", "retrieve", "retrieval", "search", "context", "top-k"] },
            { label: "grounded prompt generation", terms: ["prompt", "ground", "grounded", "llm", "context window", "facts", "sources"] },
            { label: "hallucination / fresh data", terms: ["hallucination", "hallucinations", "up-to-date", "fresh", "private"] }
          ],
          modelAnswer: "RAG splits external documents into chunks, converts them into embeddings, and stores them in a vector database. When a user asks a question, the system retrieves the most relevant chunks and injects them into the LLM's prompt. Grounding the answer in retrieved facts dramatically reduces hallucinations and adds up-to-date or private knowledge without retraining."
        },
        {
          niche: "Core ML",
          difficulty: "Beginner",
          question: "What is the difference between overfitting and underfitting, and how do you fix overfitting?",
          concepts: [
            { label: "memorizing training noise (overfitting)", terms: ["overfitting", "noise", "memorize", "training", "generalize", "variance"] },
            { label: "too simple model (underfitting)", terms: ["underfitting", "simple", "bias", "both"] },
            { label: "regularization / dropout / more data", terms: ["regularization", "dropout", "l1", "l2", "more data", "cross-validation", "early stopping"] }
          ],
          modelAnswer: "Overfitting happens when a model learns training data and noise too well, performing great on train sets but poorly on unseen test data. Underfitting happens when a model is too simple to capture the underlying pattern. Fix overfitting with more data, regularization (L1/L2), dropout, early stopping, or reducing model complexity."
        },
        {
          niche: "Deep Learning",
          difficulty: "Advanced",
          question: "What causes the vanishing gradient problem in deep neural networks, and how is it solved?",
          concepts: [
            { label: "chain rule / tiny gradients", terms: ["chain rule", "multiply", "small", "tiny", "zero", "backprop", "backpropagation"] },
            { label: "saturating activations (sigmoid/tanh)", terms: ["sigmoid", "tanh", "saturation", "derivative"] },
            { label: "ReLU / residual connections / normalization", terms: ["relu", "residual", "skip", "resnet", "batchnorm", "layernorm", "lstm"] }
          ],
          modelAnswer: "During backpropagation, gradients are multiplied layer by layer via the chain rule. With saturating activations like sigmoid or tanh (whose derivatives are < 1), gradients shrink exponentially toward zero, stopping early layers from learning. It's solved using ReLU activations, residual/skip connections (ResNet), LayerNorm/BatchNorm, and proper weight initialization."
        },
        {
          niche: "Evaluation",
          difficulty: "Intermediate",
          question: "Explain the bias-variance tradeoff in machine learning.",
          concepts: [
            { label: "bias = error from wrong assumptions", terms: ["bias", "assumptions", "underfit", "simple", "systematic"] },
            { label: "variance = sensitivity to training data", terms: ["variance", "sensitive", "overfit", "fluctuate", "noise"] },
            { label: "sweet spot / total error", terms: ["tradeoff", "balance", "complexity", "total error", "generalization"] }
          ],
          modelAnswer: "High bias comes from overly simple models that miss relevant patterns (underfitting). High variance comes from overly complex models that are too sensitive to small fluctuations in training data (overfitting). Finding the optimal model complexity balances both to minimize total generalization error on unseen data."
        },
        {
          niche: "Metrics",
          difficulty: "Beginner",
          question: "What is the difference between Precision and Recall, and when would you prioritize Recall?",
          concepts: [
            { label: "precision = TP / (TP + FP)", terms: ["precision", "false positive", "false positives", "predicted positive"] },
            { label: "recall = TP / (TP + FN)", terms: ["recall", "sensitivity", "false negative", "false negatives", "actual positive"] },
            { label: "high-recall example (cancer/fraud)", terms: ["cancer", "disease", "medical", "fraud", "miss", "safety"] }
          ],
          modelAnswer: "Precision measures how many predicted positives are actually correct (penalizing false positives). Recall measures how many actual positives the model successfully caught (penalizing false negatives). You prioritize Recall when missing a positive case is very costly—such as cancer screening or fraud detection."
        }
      ],
      "Data Scientist": [
        {
          niche: "Experimentation",
          difficulty: "Intermediate",
          question: "In A/B testing, what is a p-value and what does statistical significance actually mean?",
          concepts: [
            { label: "null hypothesis", terms: ["null", "null hypothesis", "no difference", "no effect"] },
            { label: "probability of observing data by chance", terms: ["probability", "chance", "extreme", "observed", "random"] },
            { label: "alpha threshold (e.g. 0.05)", terms: ["0.05", "alpha", "threshold", "reject", "significant", "significance"] }
          ],
          modelAnswer: "A p-value is the probability of observing results at least as extreme as yours assuming the null hypothesis (no real difference) is true. If the p-value is below your chosen alpha threshold (commonly 0.05), you reject the null hypothesis and call the result statistically significant—meaning it's unlikely due to random chance alone."
        },
        {
          niche: "Class Imbalance",
          difficulty: "Intermediate",
          question: "How do you handle a heavily imbalanced dataset (e.g., 99% negative, 1% positive)?",
          concepts: [
            { label: "avoid accuracy metric (use F1/PR-AUC)", terms: ["f1", "pr-auc", "roc", "precision", "recall", "accuracy"] },
            { label: "resampling / SMOTE / undersampling", terms: ["smote", "oversampling", "undersampling", "resampling", "resample"] },
            { label: "class weights / threshold tuning", terms: ["class weight", "class_weight", "weights", "threshold", "penalty"] }
          ],
          modelAnswer: "First, avoid raw accuracy because predicting the majority class gives 99%. Use metrics like PR-AUC, F1-score, precision, and recall. To train effectively, apply class weights (`class_weight='balanced'`), oversample the minority class (e.g., SMOTE), undersample the majority class, or tune the decision threshold."
        }
      ]
    };

    const STOPWORDS = new Set([
      "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
      "in", "on", "at", "to", "for", "of", "with", "by", "from", "as", "into",
      "and", "or", "but", "if", "so", "that", "this", "it", "its", "they", "them",
      "we", "you", "i", "me", "my", "our", "your", "can", "will", "would", "should",
      "do", "does", "did", "have", "has", "had", "not", "no", "very", "just", "also",
      "about", "more", "some", "any", "all", "one", "use", "used", "using", "when", "where", "how", "what", "why"
    ]);
    const FILLER_REGEX = /\b(um|uh|like|basically|actually|you know|matlab|yaani)\b/gi;
    const LOW_EFFORT_PHRASES = [
      "it is test", "this is a test", "test", "testing", "idk", "i don't know", "i dont know",
      "no idea", "skip", "pass", "nothing", "hello", "hi", "asdf", "abc", "pata nahi", "nahi pata"
    ];

    const LANG_PACK = {
      English: {
        speechLang: 'en-IN',
        ttsLang: 'en-IN',
        strongLabel: 'Strong Answer',
        partialLabel: 'Partial Answer',
        weakLabel: 'Needs Improvement',
        noAnswerLabel: 'No Technical Answer',
        transition: 'Great, let’s move to the next question:',
        lowEffortFeedback: (count) => `It looks like you gave a very short or test response (${count} meaningful word(s)). Please explain the core concept in your own words.`,
        strongFeedback: (matched, missing) => `Strong answer! You clearly covered ${matched.join(', ')}.` + (missing.length ? ` To make it even sharper, consider mentioning: ${missing.join(', ')}.` : ''),
        partialFeedback: (matched, missing) => `Good start! You touched on ${matched.join(', ')}, though you missed ${missing.join(', ')}.`,
        weakFeedback: (missing) => `Needs improvement — your response didn't cover the core concepts (${missing.join(', ')}). Review the model answer below.`,
        modelTitle: 'Correct Model Answer (Plain Language)'
      },
      Hinglish: {
        speechLang: 'en-IN',
        ttsLang: 'hi-IN',
        strongLabel: 'Strong Answer',
        partialLabel: 'Partial Answer',
        weakLabel: 'Thoda Improve Karein',
        noAnswerLabel: 'Proper Answer Nahi Mila',
        transition: 'Chaliye ab next question dekhte hain:',
        lowEffortFeedback: (count) => `Lagta hai aapne sirf test ya bahut chhota answer diya hai (${count} meaningful word(s)). Real interview ki tarah concept ko thoda detail mein explain karein.`,
        strongFeedback: (matched, missing) => `Bohot badhiya answer! Aapne ${matched.join(', ')} clearly explain kiya.` + (missing.length ? ` Agar aap ${missing.join(', ')} bhi add karte toh answer aur strong hota.` : ''),
        partialFeedback: (matched, missing) => `Acchi shuruaat hai! Aapne ${matched.join(', ')} cover kiya, par ${missing.join(', ')} miss ho gaya.`,
        weakFeedback: (missing) => `Abhi core points miss ho gaye (${missing.join(', ')}). Neeche diya gaya simple model answer zaroor padhein.`,
        modelTitle: 'Sahi Model Answer (Simple Hinglish)'
      },
      Hindi: {
        speechLang: 'hi-IN',
        ttsLang: 'hi-IN',
        strongLabel: 'उत्कृष्ट उत्तर',
        partialLabel: 'आंशिक उत्तर',
        weakLabel: 'सुधार की आवश्यकता',
        noAnswerLabel: 'कोई तकनीकी उत्तर नहीं',
        transition: 'चलिए अब अगले सवाल पर चलते हैं:',
        lowEffortFeedback: (count) => `लगता है आपने बहुत छोटा या टेस्ट उत्तर दिया है (${count} मुख्य शब्द)। कृपया अपने शब्दों में तकनीकी कॉन्सेप्ट को समझाइए।`,
        strongFeedback: (matched, missing) => `बहुत अच्छा उत्तर! आपने ${matched.join(', ')} को स्पष्ट रूप से समझाया।` + (missing.length ? ` और बेहतर बनाने के लिए ${missing.join(', ')} भी जोड़ सकते हैं।` : ''),
        partialFeedback: (matched, missing) => `अच्छी कोशिश! आपने ${matched.join(', ')} का ज़िक्र किया, लेकिन ${missing.join(', ')} छूट गया।`,
        weakFeedback: (missing) => `उत्तर में मुख्य बिंदु छूट गए (${missing.join(', ')})। कृपया नीचे दिया गया सरल मॉडल उत्तर देखें।`,
        modelTitle: 'सही मॉडल उत्तर (सरल भाषा में)'
      }
    };

    // =========================================================================
    // 2. REAL CLIENT-SIDE NLP ANSWER EVALUATION ENGINE
    // =========================================================================
    function evaluateAnswerNLP(rawText, questionObj) {
      const lang = document.getElementById('language-select').value || 'Hinglish';
      const pack = LANG_PACK[lang] || LANG_PACK.Hinglish;
      const cleanedLower = rawText.toLowerCase().trim();
      const rawWords = cleanedLower.match(/[a-z0-9_+#.-]+/g) || [];
      const wordCount = rawWords.length;
      const fillers = (rawText.match(FILLER_REGEX) || []).length;

      // Remove punctuation & stopwords for meaningful tokens
      const meaningfulTokens = rawWords
        .map(w => w.replace(/[^a-z0-9_+#-]/g, ""))
        .filter(w => w.length > 1 && !STOPWORDS.has(w));

      const uniqueMeaningful = new Set(meaningfulTokens);

      // Detect low-effort / test / empty answers honestly
      const isLowEffort =
        meaningfulTokens.length < 3 ||
        LOW_EFFORT_PHRASES.some(p => cleanedLower === p || (wordCount <= 5 && cleanedLower.includes(p)));

      // Match against required technical concepts & synonyms
      const matched = [];
      const missing = [];
      const normalizedFull = " " + cleanedLower.replace(/[^a-z0-9_+#\s-]/g, " ") + " ";

      questionObj.concepts.forEach(concept => {
        const hit = concept.terms.some(term => {
          const t = term.toLowerCase();
          if (t.includes(" ") || t.includes("-") || t.includes("(")) {
            return normalizedFull.includes(t);
          }
          return uniqueMeaningful.has(t) || normalizedFull.includes(" " + t + " ");
        });
        if (hit) matched.push(concept.label);
        else missing.push(concept.label);
      });

      const totalConcepts = questionObj.concepts.length || 1;
      const conceptRatio = matched.length / totalConcepts;

      // Calculate genuine Technical Score (0–100)
      let score = Math.round(conceptRatio * 100);
      if (isLowEffort) {
        score = Math.min(10, Math.round(conceptRatio * 15));
      } else if (meaningfulTokens.length < 8) {
        score = Math.round(score * 0.78);
      }
      score = Math.max(0, Math.min(100, score));

      const relevance = isLowEffort ? Math.min(10, Math.round(conceptRatio * 100)) : Math.round(conceptRatio * 100);

      // Communication score based on clarity & filler ratio
      const fillerRatio = wordCount > 0 ? fillers / wordCount : 0;
      let commScore = isLowEffort ? 15 : Math.max(25, Math.min(100, Math.round(85 - fillerRatio * 180 + (wordCount >= 18 ? 10 : 0))));

      // Honest localized feedback category
      let tier = "incorrect";
      let badgeText = pack.weakLabel;
      let feedback = "";

      if (isLowEffort) {
        tier = "incorrect";
        badgeText = pack.noAnswerLabel;
        feedback = pack.lowEffortFeedback(meaningfulTokens.length);
      } else if (score >= 70) {
        tier = "correct";
        badgeText = pack.strongLabel;
        feedback = pack.strongFeedback(matched, missing);
      } else if (score >= 35) {
        tier = "partial";
        badgeText = pack.partialLabel;
        feedback = pack.partialFeedback(matched, missing);
      } else {
        tier = "incorrect";
        badgeText = pack.weakLabel;
        feedback = pack.weakFeedback(missing);
      }

      return {
        score,
        relevance,
        commScore,
        wordCount,
        meaningfulCount: meaningfulTokens.length,
        fillers,
        matched,
        missing,
        tier,
        badgeText,
        feedback,
        modelTitle: pack.modelTitle,
        isLowEffort
      };
    }

    // =========================================================================
    // 3. APPLICATION STATE
    // =========================================================================
    let cameraStream = null;
    let cameraOn = false;
    let overlayVisible = true;
    let ttsEnabled = true;

    let sessionActive = false;
    let sessionPaused = false;
    let sessionQuestions = [];
    let currentQIndex = -1;
    let currentQStartTime = null;
    let sessionTurns = [];

    let remainingSeconds = 15 * 60;
    let elapsedSeconds = 0;
    let sessionTimer = null;

    let autoNextTimer = null;
    let autoNextRemaining = 5;
    let autoNextPaused = false;

    // Web Speech API
    const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
    let recognition = null;
    let isDictating = false;
    let silenceSubmitTimer = null;
    let handsFreeLoop = false;
    let isAiSpeaking = false;

    // DOM Refs
    const roleSelect = document.getElementById('role-select');
    const nicheSelect = document.getElementById('niche-select');
    const difficultySelect = document.getElementById('difficulty-select');
    const languageSelect = document.getElementById('language-select');
    const durationSelect = document.getElementById('duration-select');
    const voiceSelect = document.getElementById('voice-select');
    const transcriptBox = document.getElementById('transcript-box');
    const answerInput = document.getElementById('answer-input');
    const countdownEl = document.getElementById('countdown-timer');
    const autoNextBanner = document.getElementById('auto-next-banner');
    const autoNextText = document.getElementById('auto-next-text');
    const analyticsModal = document.getElementById('analytics-modal');
    const videoEl = document.getElementById('webcam-video');
    const standbyEl = document.getElementById('camera-standby');
    const cvOverlay = document.getElementById('cv-overlay');

    // =========================================================================
    // 4. HELPERS (Toast, Timer, TTS, Niche Dropdown)
    // =========================================================================
    let toastTimer = null;
    function showToast(msg, dotClass = 'bg-[#2563eb]') {
      const toast = document.getElementById('toast');
      document.getElementById('toast-msg').textContent = msg;
      document.getElementById('toast-dot').className = `h-2.5 w-2.5 shrink-0 rounded-full ${dotClass}`;
      toast.classList.remove('hidden');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.add('hidden'), 3200);
    }

    function formatTime(totalSec) {
      const m = String(Math.floor(totalSec / 60)).padStart(2, '0');
      const s = String(totalSec % 60).padStart(2, '0');
      return `${m}:${s}`;
    }

    function populateNiches() {
      const role = roleSelect.value;
      const list = QUESTION_BANK[role] || [];
      const niches = [...new Set(list.map(q => q.niche))];
      nicheSelect.innerHTML = '<option value="All">All Topics (Mixed)</option>' +
        niches.map(n => `<option value="${escapeHTML(n)}">${escapeHTML(n)}</option>`).join('');
    }
    roleSelect.addEventListener('change', populateNiches);
    populateNiches();

    // Populate natural browser voices (filters/sorts friendly voices to the top)
    let availableVoices = [];
    function loadVoices() {
      if (!('speechSynthesis' in window) || !voiceSelect) return;
      availableVoices = window.speechSynthesis.getVoices() || [];
      if (availableVoices.length === 0) return;

      const preferred = availableVoices.filter(v =>
        /en-IN|hi-IN|en-US|en-GB/i.test(v.lang)
      );
      const list = preferred.length ? preferred : availableVoices;

      // Sort Google / Natural / Microsoft Online voices first for better quality
      list.sort((a, b) => {
        const score = (v) => (/natural|neural|google|online|samantha|neerja|prabhat|aria|zira|heera/i.test(v.name) ? 1 : 0);
        return score(b) - score(a);
      });

      const currentVal = voiceSelect.value;
      voiceSelect.innerHTML = '<option value="">Auto (Best Match)</option>' +
        list.map(v => `<option value="${escapeHTML(v.name)}">${escapeHTML(v.name.replace(/Microsoft |Google /i, ''))} (${v.lang})</option>`).join('');
      if (currentVal) voiceSelect.value = currentVal;
    }

    if ('speechSynthesis' in window) {
      loadVoices();
      window.speechSynthesis.onvoiceschanged = loadVoices;
    }

    document.getElementById('btn-test-voice').addEventListener('click', () => {
      const lang = languageSelect.value || 'Hinglish';
      const sample = lang === 'Hindi'
        ? 'नमस्ते! क्या यह आवाज़ अब बेहतर और स्वाभाविक लग रही है?'
        : lang === 'Hinglish'
        ? 'Hey! Kya ab yeh voice better aur natural lag rahi hai?'
        : 'Hi there! Does this voice sound much clearer and friendlier for your interview?';
      speakText(sample);
    });

    function speakText(text, onDone = null) {
      if (!ttsEnabled || !('speechSynthesis' in window)) {
        if (onDone) onDone();
        return;
      }
      try {
        const lang = languageSelect.value || 'Hinglish';
        const pack = LANG_PACK[lang] || LANG_PACK.Hinglish;
        window.speechSynthesis.cancel();
        isAiSpeaking = true;

        // Pause mic while AI speaks to prevent echo
        if (isDictating && recognition) {
          clearTimeout(silenceSubmitTimer);
          try { recognition.stop(); } catch (e) {}
        }

        const u = new SpeechSynthesisUtterance(text);
        u.lang = pack.ttsLang;
        u.rate = 0.98;
        u.pitch = 1.05;

        // Apply selected voice if user chose one, else auto-pick a natural voice
        const chosenName = voiceSelect ? voiceSelect.value : '';
        if (chosenName) {
          const match = availableVoices.find(v => v.name === chosenName);
          if (match) {
            u.voice = match;
            u.lang = match.lang;
          }
        } else {
          const autoMatch = availableVoices.find(v =>
            /natural|neural|google/i.test(v.name) && v.lang.toLowerCase().startsWith(pack.ttsLang.slice(0, 2).toLowerCase())
          );
          if (autoMatch) u.voice = autoMatch;
        }

        setVoiceState('AI_SPEAKING');
        const bargeBtn = document.getElementById('btn-barge-in');
        if (bargeBtn) bargeBtn.classList.remove('hidden');

        const finishSpeaking = () => {
          clearTimeout(ttsSafetyTimer);
          isAiSpeaking = false;
          if (bargeBtn) bargeBtn.classList.add('hidden');
          if (sessionActive && !sessionPaused) setVoiceState('LISTENING');
          else setVoiceState('IDLE');
          if (onDone) onDone();
          else if (handsFreeLoop && sessionActive && !sessionPaused && !isDictating) {
            setTimeout(() => startDictationSafe(), 450);
          }
        };

        // Safety fallback: prevent isAiSpeaking from ever getting stuck if browser blocks TTS
        const ttsSafetyTimer = setTimeout(finishSpeaking, Math.min(12000, Math.max(3000, text.length * 90)));

        u.onend = finishSpeaking;
        u.onerror = finishSpeaking;
        window.speechSynthesis.speak(u);
      } catch (e) {
        isAiSpeaking = false;
        if (onDone) onDone();
      }
    }

    function setVoiceState(state) {
      const pill = document.getElementById('session-state-pill');
      const wave = document.getElementById('live-wave-indicator');
      const waveLabel = document.getElementById('live-wave-label');
      if (wave) {
        if (state === 'LISTENING' || state === 'AI_SPEAKING') {
          wave.classList.remove('hidden');
          wave.classList.add('flex');
          if (waveLabel) waveLabel.textContent = state === 'AI_SPEAKING' ? 'AI Speaking' : 'Listening...';
        } else {
          wave.classList.add('hidden');
          wave.classList.remove('flex');
        }
      }
      if (!pill) return;
      pill.textContent = state;
      const styles = {
        IDLE: 'border-[#e2e8f0] bg-slate-50 text-slate-600',
        AI_SPEAKING: 'border-blue-200 bg-blue-50 text-[#2563eb]',
        LISTENING: 'border-green-200 bg-green-50 text-[#16a34a]',
        PROCESSING: 'border-indigo-200 bg-indigo-50 text-indigo-700',
        GENERATING_RESPONSE: 'border-purple-200 bg-purple-50 text-purple-700',
        INTERRUPTED: 'border-amber-200 bg-amber-50 text-[#d97706]',
        SESSION_ENDED: 'border-red-200 bg-red-50 text-[#dc2626]'
      };
      pill.className = `ml-auto rounded-full border px-2.5 py-1 text-[11px] font-mono font-semibold ${styles[state] || styles.IDLE}`;
    }

    document.getElementById('btn-barge-in').addEventListener('click', () => {
      if ('speechSynthesis' in window) window.speechSynthesis.cancel();
      isAiSpeaking = false;
      document.getElementById('btn-barge-in').classList.add('hidden');
      setVoiceState('INTERRUPTED');
      showToast('AI speech interrupted (barge-in). Listening...', 'bg-[#d97706]');
      if (!isDictating && SpeechRec) setTimeout(() => startDictationSafe(), 200);
    });

    // =========================================================================
    // 5. CAMERA & CV OVERLAY CONTROLS
    // =========================================================================
    function setCameraUI(on) {
      cameraOn = on;
      document.getElementById('btn-toggle-cam-text').textContent = on ? 'Turn Camera OFF' : 'Turn Camera ON';
      document.getElementById('nav-cam-text').textContent = on ? 'Camera ON' : 'Camera OFF';
      document.getElementById('nav-cam-dot').className = on ? 'h-2 w-2 rounded-full bg-[#16a34a] animate-pulse-dot' : 'h-2 w-2 rounded-full bg-slate-400';
      document.getElementById('cv-face').textContent = on ? 'Active Feed' : 'Standby';
      videoEl.classList.toggle('hidden', !on);
      standbyEl.classList.toggle('hidden', on);
    }

    document.getElementById('btn-toggle-cam').addEventListener('click', async () => {
      if (cameraOn) {
        if (cameraStream) cameraStream.getTracks().forEach(t => t.stop());
        cameraStream = null;
        videoEl.srcObject = null;
        setCameraUI(false);
        showToast('Camera turned OFF — stream released.', 'bg-slate-400');
      } else {
        try {
          if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) throw new Error('Unavailable');
          cameraStream = await navigator.mediaDevices.getUserMedia({ video: true, audio: false });
          videoEl.srcObject = cameraStream;
          setCameraUI(true);
          showToast('Live webcam active (Local only — not recorded).', 'bg-[#16a34a]');
        } catch (err) {
          setCameraUI(false);
          showToast('Camera permission denied or unavailable.', 'bg-[#d97706]');
        }
      }
    });

    document.getElementById('btn-toggle-overlay').addEventListener('click', () => {
      overlayVisible = !overlayVisible;
      cvOverlay.style.opacity = overlayVisible ? '1' : '0';
      document.getElementById('btn-toggle-overlay-text').textContent = overlayVisible ? 'Hide CV Overlay' : 'Show CV Overlay';
    });

    // Subtle simulated head pose telemetry (clearly marked simulated)
    setInterval(() => {
      if (!overlayVisible || !cameraOn) return;
      const yaw = Math.floor(Math.random() * 5) - 2;
      const pitch = Math.floor(Math.random() * 5) - 2;
      document.getElementById('cv-pose').textContent = `Yaw ${yaw >= 0 ? '+' : ''}${yaw}° • Pitch ${pitch >= 0 ? '+' : ''}${pitch}°`;
    }, 2200);

    // =========================================================================
    // 6. REAL MICROPHONE SPEECH-TO-TEXT (Web Speech API)
    // =========================================================================
    function updateMicUI(active) {
      isDictating = active;
      document.getElementById('nav-mic-text').textContent = active ? 'Mic ON (Listening)' : 'Mic OFF';
      document.getElementById('nav-mic-dot').className = active ? 'h-2 w-2 rounded-full bg-[#16a34a] animate-pulse-dot' : 'h-2 w-2 rounded-full bg-slate-400';
      document.getElementById('btn-mic-dictate-text').textContent = active ? 'Stop Dictation' : 'Mic Dictate';
      document.getElementById('dictate-status').textContent = active ? 'Listening... speak your answer' : '';
      document.getElementById('btn-mic-dictate').className = active
        ? 'flex items-center gap-1.5 rounded-lg border border-red-200 bg-red-50 px-3 py-1.5 text-xs font-semibold text-[#dc2626] transition'
        : 'flex items-center gap-1.5 rounded-lg border border-[#e2e8f0] bg-white px-3 py-1.5 text-xs font-medium text-slate-700 transition hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-45';
    }

    function toggleDictation() {
      if (!SpeechRec) {
        showToast('SpeechRecognition is not supported in this browser. Please type your answer.', 'bg-[#d97706]');
        return;
      }
      if (isDictating && recognition) {
        clearTimeout(silenceSubmitTimer);
        recognition.stop();
        updateMicUI(false);
        return;
      }
      try {
        const lang = languageSelect.value || 'Hinglish';
        const pack = LANG_PACK[lang] || LANG_PACK.Hinglish;
        recognition = new SpeechRec();
        recognition.lang = pack.speechLang;
        recognition.continuous = true;
        recognition.interimResults = true;
        const baseText = answerInput.value.trim();

        recognition.onresult = (event) => {
          if (isAiSpeaking) return;
          let transcript = '';
          for (let i = 0; i < event.results.length; i++) {
            transcript += event.results[i][0].transcript;
          }
          answerInput.value = (baseText ? baseText + ' ' : '') + transcript;

          // Real-time silence detection: auto-send 1.6s after you stop speaking (works before & during interview)
          clearTimeout(silenceSubmitTimer);
          const autoSend = document.getElementById('auto-send-voice');
          if (autoSend && autoSend.checked) {
            document.getElementById('dictate-status').textContent = 'Listening... (auto-reply on pause)';
            silenceSubmitTimer = setTimeout(() => {
              if (answerInput.value.trim().length > 0) {
                try { recognition.stop(); } catch (e) {}
                handleSubmitAnswer();
              }
            }, 1600);
          }
        };
        recognition.onerror = () => {
          clearTimeout(silenceSubmitTimer);
          updateMicUI(false);
        };
        recognition.onend = () => {
          clearTimeout(silenceSubmitTimer);
          updateMicUI(false);
        };

        recognition.start();
        updateMicUI(true);
      } catch (e) {
        updateMicUI(false);
        showToast('Could not start microphone dictation.', 'bg-[#dc2626]');
      }
    }

    document.getElementById('btn-mic-dictate').addEventListener('click', () => {
      const autoSend = document.getElementById('auto-send-voice');
      if (!isDictating && autoSend && autoSend.checked) {
        handsFreeLoop = true;
      } else if (isDictating) {
        handsFreeLoop = false;
      }
      toggleDictation();
    });
    document.getElementById('nav-mic-btn').addEventListener('click', () => {
      toggleDictation();
    });

    function startDictationSafe() {
      if (isDictating || isAiSpeaking || !SpeechRec) return;
      toggleDictation();
    }

    document.getElementById('btn-tts-toggle').addEventListener('click', () => {
      ttsEnabled = !ttsEnabled;
      document.getElementById('tts-label').textContent = ttsEnabled ? 'Voice TTS: ON' : 'Voice TTS: OFF';
      document.getElementById('tts-dot').className = ttsEnabled
        ? 'h-1.5 w-1.5 rounded-full bg-[#2563eb]'
        : 'h-1.5 w-1.5 rounded-full bg-slate-400';
      if (!ttsEnabled && 'speechSynthesis' in window) window.speechSynthesis.cancel();
    });

    // =========================================================================
    // 7. TRANSCRIPT RENDERING & AUTO-NEXT LOGIC
    // =========================================================================
    function escapeHTML(str) {
      return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }

    function scrollTranscript() {
      transcriptBox.scrollTop = transcriptBox.scrollHeight;
    }

    function askCurrentQuestion() {
      clearAutoNext();
      if (currentQIndex >= sessionQuestions.length) {
        finishInterview();
        return;
      }
      const q = sessionQuestions[currentQIndex];
      const lang = languageSelect.value || 'Hinglish';
      const pack = LANG_PACK[lang] || LANG_PACK.Hinglish;
      currentQStartTime = Date.now();
      document.getElementById('q-progress').textContent = `Question ${currentQIndex + 1} of ${sessionQuestions.length}`;

      const card = document.createElement('div');
      card.className = 'rounded-xl border border-blue-200 bg-blue-50/50 p-3.5';
      const prefix = currentQIndex > 0 ? `<span class="text-slate-500 font-normal mr-1">${escapeHTML(pack.transition)}</span>` : '';
      card.innerHTML = `
        <div class="mb-1.5 flex flex-wrap items-center justify-between gap-2 text-[11px]">
          <span class="font-semibold text-[#2563eb]">Interviewer (${escapeHTML(lang)}) • Q${currentQIndex + 1}</span>
          <div class="flex items-center gap-1.5">
            <span class="rounded bg-white border border-[#e2e8f0] px-1.5 py-0.5 font-medium text-slate-600">${escapeHTML(q.niche)}</span>
            <span class="rounded bg-white border border-[#e2e8f0] px-1.5 py-0.5 font-medium text-slate-600">${escapeHTML(q.difficulty)}</span>
          </div>
        </div>
        <p class="text-sm font-medium text-[#0f172a] leading-relaxed">${prefix}${escapeHTML(q.question)}</p>
      `;
      transcriptBox.appendChild(card);
      scrollTranscript();
      speakText(currentQIndex > 0 ? `${pack.transition} ${q.question}` : q.question);
    }

    function renderEvaluationCard(userText, q, evalRes, durationSec, wpm) {
      // User Answer Bubble
      const userCard = document.createElement('div');
      userCard.className = 'ml-4 rounded-xl border border-[#e2e8f0] bg-slate-50 p-3.5';
      userCard.innerHTML = `
        <div class="mb-1 flex items-center justify-between text-[11px]">
          <span class="font-semibold text-slate-700">Your Answer</span>
          <span class="text-slate-500">${evalRes.wordCount} words • ${durationSec}s • ${wpm} WPM • ${evalRes.fillers} filler(s)</span>
        </div>
        <p class="text-sm text-[#0f172a] leading-relaxed">${escapeHTML(userText)}</p>
      `;
      transcriptBox.appendChild(userCard);

      // Color theme based on real score
      const theme = evalRes.tier === 'correct'
        ? { border: 'border-green-200', bg: 'bg-green-50/70', badge: 'bg-[#16a34a] text-white', text: 'text-[#16a34a]' }
        : evalRes.tier === 'partial'
        ? { border: 'border-amber-200', bg: 'bg-amber-50/70', badge: 'bg-[#d97706] text-white', text: 'text-[#d97706]' }
        : { border: 'border-red-200', bg: 'bg-red-50/70', badge: 'bg-[#dc2626] text-white', text: 'text-[#dc2626]' };

      const evalCard = document.createElement('div');
      evalCard.className = `rounded-xl border ${theme.border} ${theme.bg} p-3.5 space-y-2.5`;

      const matchedChips = evalRes.matched.length
        ? evalRes.matched.map(c => `<span class="rounded border border-green-200 bg-white px-2 py-0.5 text-[11px] font-medium text-[#16a34a]">✓ ${escapeHTML(c)}</span>`).join('')
        : '<span class="text-[11px] text-slate-500">None</span>';

      const missingChips = evalRes.missing.length
        ? evalRes.missing.map(c => `<span class="rounded border border-red-200 bg-white px-2 py-0.5 text-[11px] font-medium text-[#dc2626]">✗ ${escapeHTML(c)}</span>`).join('')
        : '<span class="text-[11px] text-[#16a34a] font-medium">All core concepts covered!</span>';

      const showModelAnswer = evalRes.score < 70;

      evalCard.innerHTML = `
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div class="flex items-center gap-2">
            <span class="rounded-md px-2 py-0.5 text-[11px] font-bold ${theme.badge}">${evalRes.score}% • ${evalRes.badgeText}</span>
            <span class="text-[11px] font-medium text-slate-600">Relevance: ${evalRes.relevance}%</span>
          </div>
          <span class="text-[11px] text-slate-500">NLP Evaluation</span>
        </div>
        <p class="text-xs font-medium text-[#0f172a] leading-relaxed">${escapeHTML(evalRes.feedback)}</p>
        <div class="flex flex-wrap items-center gap-1.5 pt-0.5">
          <span class="text-[10px] font-semibold uppercase tracking-wide text-slate-500 mr-1">Matched:</span>${matchedChips}
        </div>
        <div class="flex flex-wrap items-center gap-1.5">
          <span class="text-[10px] font-semibold uppercase tracking-wide text-slate-500 mr-1">Missing:</span>${missingChips}
        </div>
        ${showModelAnswer ? `
          <div class="mt-2 rounded-lg border border-[#e2e8f0] bg-white p-3">
            <div class="mb-1 text-[10px] font-bold uppercase tracking-wider text-[#2563eb]">${escapeHTML(evalRes.modelTitle)}</div>
            <p class="text-xs text-slate-700 leading-relaxed">${escapeHTML(q.modelAnswer)}</p>
          </div>
        ` : ''}
      `;
      transcriptBox.appendChild(evalCard);
      scrollTranscript();
      speakText(evalRes.badgeText + ". " + evalRes.feedback);
    }

    function clearAutoNext() {
      clearInterval(autoNextTimer);
      autoNextTimer = null;
      autoNextPaused = false;
      autoNextBanner.classList.add('hidden');
      autoNextBanner.classList.remove('flex');
      document.getElementById('btn-pause-autonext').textContent = 'Pause Auto-Next';
    }

    function startAutoNextCountdown() {
      clearAutoNext();
      if (currentQIndex + 1 >= sessionQuestions.length) {
        autoNextText.textContent = 'Final question complete! Opening report in 5s...';
      } else {
        autoNextText.textContent = 'Moving to next question in 5s...';
      }
      autoNextRemaining = 5;
      autoNextBanner.classList.remove('hidden');
      autoNextBanner.classList.add('flex');

      autoNextTimer = setInterval(() => {
        if (autoNextPaused || sessionPaused) return;
        autoNextRemaining--;
        if (autoNextRemaining <= 0) {
          clearAutoNext();
          currentQIndex++;
          askCurrentQuestion();
        } else {
          autoNextText.textContent = currentQIndex + 1 >= sessionQuestions.length
            ? `Final question complete! Opening report in ${autoNextRemaining}s...`
            : `Moving to next question in ${autoNextRemaining}s...`;
        }
      }, 1000);
    }

    document.getElementById('btn-pause-autonext').addEventListener('click', () => {
      autoNextPaused = !autoNextPaused;
      document.getElementById('btn-pause-autonext').textContent = autoNextPaused ? 'Resume Auto-Next' : 'Pause Auto-Next';
    });

    document.getElementById('btn-next-now').addEventListener('click', () => {
      clearAutoNext();
      currentQIndex++;
      askCurrentQuestion();
    });

    // =========================================================================
    // 8. LIVE METRICS & INTERVIEW CONTROLS
    // =========================================================================
    function updateLiveMetricsUI() {
      const count = sessionTurns.length;
      document.getElementById('live-answered-count').textContent = `${count} Answered`;
      if (count === 0) {
        document.getElementById('live-avg-score').textContent = '0';
        document.getElementById('live-wpm').textContent = '0';
        document.getElementById('live-words').textContent = '0';
        document.getElementById('live-fillers').textContent = '0';
        return;
      }
      const avgScore = Math.round(sessionTurns.reduce((a, t) => a + t.score, 0) / count);
      const totalWords = sessionTurns.reduce((a, t) => a + t.wordCount, 0);
      const totalFillers = sessionTurns.reduce((a, t) => a + t.fillers, 0);
      const avgWpm = Math.round(sessionTurns.reduce((a, t) => a + t.wpm, 0) / count);

      document.getElementById('live-avg-score').textContent = avgScore;
      document.getElementById('live-wpm').textContent = avgWpm;
      document.getElementById('live-words').textContent = totalWords;
      document.getElementById('live-fillers').textContent = totalFillers;
    }

    function setControlsActive(active) {
      sessionActive = active;
      document.getElementById('btn-start').disabled = active;
      document.getElementById('btn-pause').disabled = !active;
      document.getElementById('btn-end').disabled = !active;
      roleSelect.disabled = active;
      nicheSelect.disabled = active;
      difficultySelect.disabled = active;
      languageSelect.disabled = active;
      durationSelect.disabled = active;

      const pill = document.getElementById('session-state-pill');
      pill.textContent = active ? 'Live' : 'Idle';
      pill.className = active
        ? 'ml-auto rounded-full border border-green-200 bg-green-50 px-2.5 py-1 text-[11px] font-semibold text-[#16a34a]'
        : 'ml-auto rounded-full border border-[#e2e8f0] bg-slate-50 px-2.5 py-1 text-[11px] font-medium text-slate-500';
    }

    document.getElementById('btn-start').addEventListener('click', () => {
      const role = roleSelect.value;
      const niche = nicheSelect.value;
      const diff = difficultySelect.value;
      const autoSend = document.getElementById('auto-send-voice');
      handsFreeLoop = Boolean(autoSend && autoSend.checked);

      let pool = QUESTION_BANK[role] || [];
      if (niche !== 'All') pool = pool.filter(q => q.niche === niche);
      if (diff !== 'All') {
        const diffFiltered = pool.filter(q => q.difficulty === diff);
        if (diffFiltered.length > 0) pool = diffFiltered;
      }

      sessionQuestions = pool.length > 0 ? [...pool] : [...QUESTION_BANK[role]];
      sessionTurns = [];
      currentQIndex = 0;
      elapsedSeconds = 0;
      sessionPaused = false;
      remainingSeconds = parseInt(durationSelect.value, 10) * 60;
      countdownEl.textContent = formatTime(remainingSeconds);
      transcriptBox.innerHTML = '';
      answerInput.value = '';
      updateLiveMetricsUI();
      setControlsActive(true);
      document.getElementById('btn-pause').textContent = 'Pause';

      clearInterval(sessionTimer);
      sessionTimer = setInterval(() => {
        if (sessionPaused) return;
        elapsedSeconds++;
        remainingSeconds = Math.max(0, remainingSeconds - 1);
        countdownEl.textContent = formatTime(remainingSeconds);
        if (remainingSeconds === 0) finishInterview();
      }, 1000);

      askCurrentQuestion();
      answerInput.focus();
      showToast(`Started ${role} interview (${sessionQuestions.length} questions).`, 'bg-[#16a34a]');
    });

    document.getElementById('btn-pause').addEventListener('click', () => {
      sessionPaused = !sessionPaused;
      document.getElementById('btn-pause').textContent = sessionPaused ? 'Resume' : 'Pause';
      document.getElementById('session-state-pill').textContent = sessionPaused ? 'Paused' : 'Live';
    });

    function handleSubmitAnswer() {
      const text = answerInput.value.trim();
      if (!text) {
        showToast('Please type or dictate a message first.', 'bg-[#d97706]');
        return;
      }
      if (isDictating && recognition) {
        clearTimeout(silenceSubmitTimer);
        recognition.stop();
        updateMicUI(false);
      }

      // Check for real-time conversational phrases ALWAYS (even before Start Interview)
      const convoReply = handleConversationalIntent(text);
      if (convoReply) {
        answerInput.value = '';
        renderConversationReply(text, convoReply);
        return;
      }

      if (!sessionActive || currentQIndex >= sessionQuestions.length) {
        answerInput.value = '';
        renderConversationReply(
          text,
          languageSelect.value === 'Hindi'
            ? 'मैं सुन रहा हूँ! तकनीकी सवालों और मूल्यांकन के लिए ऊपर "Start Interview" पर क्लिक करें।'
            : languageSelect.value === 'Hinglish'
            ? 'Main sun raha hoon! Agar technical interview shuru karna hai toh upar "Start Interview" par click karein.'
            : 'I can hear you! Click "Start Interview" above whenever you are ready for technical questions.'
        );
        return;
      }

      const q = sessionQuestions[currentQIndex];
      const evalRes = evaluateAnswerNLP(text, q);
      const durationSec = Math.max(2, Math.round((Date.now() - (currentQStartTime || Date.now())) / 1000));
      const wpm = Math.round((evalRes.wordCount / durationSec) * 60);

      sessionTurns.push({
        question: q.question,
        niche: q.niche,
        answer: text,
        durationSec,
        wpm,
        ...evalRes
      });

      answerInput.value = '';
      updateLiveMetricsUI();
      renderEvaluationCard(text, q, evalRes, durationSec, wpm);
      startAutoNextCountdown();
    }

    function sendQuickInteraction(phrase) {
      answerInput.value = phrase;
      handleSubmitAnswer();
    }

    document.getElementById('btn-submit-answer').addEventListener('click', handleSubmitAnswer);
    answerInput.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        handleSubmitAnswer();
      }
    });

    function finishInterview() {
      handsFreeLoop = false;
      isAiSpeaking = false;
      clearInterval(sessionTimer);
      clearAutoNext();
      if (isDictating && recognition) recognition.stop();
      if ('speechSynthesis' in window) window.speechSynthesis.cancel();
      setControlsActive(false);
      openAnalyticsReport();
    }

    document.getElementById('btn-end').addEventListener('click', finishInterview);

    // =========================================================================
    // 9. REAL POST-INTERVIEW ANALYTICS MODAL (ZERO FAKE NUMBERS)
    // =========================================================================
    function openAnalyticsReport() {
      const count = sessionTurns.length;
      document.getElementById('report-subtitle').textContent = `${roleSelect.value} • ${count} answer(s) evaluated by client-side NLP`;

      const emptyNotice = document.getElementById('report-empty-notice');
      const tableBody = document.getElementById('rep-table-body');
      const recList = document.getElementById('rep-recommendations');

      if (count === 0) {
        emptyNotice.classList.remove('hidden');
        document.getElementById('rep-tech').textContent = '0';
        document.getElementById('rep-comm').textContent = '0';
        document.getElementById('rep-rel').textContent = '0';
        document.getElementById('rep-words').textContent = '0';
        document.getElementById('rep-fillers').textContent = '0';
        document.getElementById('rep-wpm').textContent = '0';
        document.getElementById('rep-duration').textContent = formatTime(elapsedSeconds);
        document.getElementById('rep-strongest').textContent = 'No answer recorded yet.';
        document.getElementById('rep-weakest').textContent = 'No answer recorded yet.';
        tableBody.innerHTML = '<tr><td colspan="4" class="px-3 py-4 text-center text-slate-400">No answers submitted yet — complete at least 1 question to generate real metrics.</td></tr>';
        recList.innerHTML = '<li>Complete at least one interview question to receive tailored recommendations.</li>';
      } else {
        emptyNotice.classList.add('hidden');
        const avgTech = Math.round(sessionTurns.reduce((a, t) => a + t.score, 0) / count);
        const avgComm = Math.round(sessionTurns.reduce((a, t) => a + t.commScore, 0) / count);
        const avgRel = Math.round(sessionTurns.reduce((a, t) => a + t.relevance, 0) / count);
        const totalWords = sessionTurns.reduce((a, t) => a + t.wordCount, 0);
        const totalFillers = sessionTurns.reduce((a, t) => a + t.fillers, 0);
        const avgWpm = Math.round(sessionTurns.reduce((a, t) => a + t.wpm, 0) / count);

        document.getElementById('rep-tech').textContent = avgTech;
        document.getElementById('rep-comm').textContent = avgComm;
        document.getElementById('rep-rel').textContent = avgRel;
        document.getElementById('rep-words').textContent = totalWords;
        document.getElementById('rep-fillers').textContent = totalFillers;
        document.getElementById('rep-wpm').textContent = avgWpm;
        document.getElementById('rep-duration').textContent = formatTime(elapsedSeconds);

        // Per-question breakdown table
        tableBody.innerHTML = sessionTurns.map((t, i) => {
          const scoreClass = t.score >= 70 ? 'text-[#16a34a] bg-green-50 border-green-200'
            : t.score >= 35 ? 'text-[#d97706] bg-amber-50 border-amber-200'
            : 'text-[#dc2626] bg-red-50 border-red-200';
          return `
            <tr>
              <td class="px-3 py-2.5 text-[#0f172a] font-medium">Q${i + 1}: ${escapeHTML(t.question)}</td>
              <td class="px-3 py-2.5 whitespace-nowrap"><span class="rounded border px-2 py-0.5 font-bold ${scoreClass}">${t.score}%</span></td>
              <td class="px-3 py-2.5 text-[#16a34a]">${t.matched.length ? escapeHTML(t.matched.join(', ')) : '<span class="text-slate-400">None</span>'}</td>
              <td class="px-3 py-2.5 text-[#dc2626]">${t.missing.length ? escapeHTML(t.missing.join(', ')) : '<span class="text-slate-400">None</span>'}</td>
            </tr>
          `;
        }).join('');

        // Real Strongest & Weakest Answers
        const sorted = [...sessionTurns].sort((a, b) => b.score - a.score);
        const best = sorted[0];
        const worst = sorted[sorted.length - 1];
        document.getElementById('rep-strongest').innerHTML = `<strong>${best.score}% (${escapeHTML(best.niche)}):</strong> "${escapeHTML(best.answer)}"`;
        document.getElementById('rep-weakest').innerHTML = `<strong>${worst.score}% (${escapeHTML(worst.niche)}):</strong> "${escapeHTML(worst.answer)}"`;

        // Tailored Recommendations from actual missed concepts & fillers
        const recs = [];
        const allMissed = [...new Set(sessionTurns.flatMap(t => t.missing))];
        if (allMissed.length > 0) {
          recs.push(`Review these missed concepts: <strong>${escapeHTML(allMissed.slice(0, 6).join(', '))}</strong>.`);
        }
        if (totalFillers > 0) {
          recs.push(`Detected <strong>${totalFillers} filler word(s)</strong> (um/uh/like/basically). Pause silently for 1 second instead while structuring your point.`);
        }
        if (sessionTurns.some(t => t.isLowEffort)) {
          recs.push(`One or more responses were too brief to evaluate properly. Aim for 20–50 clear technical words per answer.`);
        }
        if (avgTech >= 75 && allMissed.length === 0) {
          recs.push(`Excellent technical precision! Try moving to Advanced difficulty to challenge yourself further.`);
        }
        if (recs.length === 0) {
          recs.push(`Keep practicing structured explanations: define the concept, mention trade-offs, and give one concrete example.`);
        }
        recList.innerHTML = recs.map(r => `<li>${r}</li>`).join('');
      }

      analyticsModal.classList.remove('hidden');
      analyticsModal.classList.add('flex');
    }

    document.getElementById('btn-view-report').addEventListener('click', openAnalyticsReport);
    document.getElementById('btn-close-modal').addEventListener('click', () => {
      analyticsModal.classList.add('hidden');
      analyticsModal.classList.remove('flex');
    });
    document.getElementById('btn-close-report').addEventListener('click', () => {
      analyticsModal.classList.add('hidden');
      analyticsModal.classList.remove('flex');
    });

    document.getElementById('btn-delete-history').addEventListener('click', () => {
      sessionTurns = [];
      elapsedSeconds = 0;
      updateLiveMetricsUI();
      transcriptBox.innerHTML = '<div class="rounded-xl border border-[#e2e8f0] bg-slate-50 p-4 text-xs text-slate-500">Session history permanently deleted from local browser memory.</div>';
      document.getElementById('q-progress').textContent = 'Ready';
      analyticsModal.classList.add('hidden');
      analyticsModal.classList.remove('flex');
      showToast('Session history deleted cleanly.', 'bg-[#dc2626]');
    });
  </script>
</body>
</html>
