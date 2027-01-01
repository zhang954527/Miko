(() => {
  // ===== OFFICIAL HD VECTOR LOGOS + SAPPHIRE-BLUE UNOFFICIAL VARIANTS + CUSTOM/MONOCHROME ENGINE =====
  // Official OpenAI / Codex 6-petal interwoven knot path (viewBox 0 0 24 24)
  const OPENAI_PATH = 'M22.282 9.821a5.985 5.985 0 0 0-.516-4.91 6.046 6.046 0 0 0-6.51-2.9A6.065 6.065 0 0 0 4.981 4.18a5.985 5.985 0 0 0-3.998 2.9 6.046 6.046 0 0 0 .743 7.097 5.98 5.98 0 0 0 .51 4.911 6.051 6.051 0 0 0 6.515 2.9A5.985 5.985 0 0 0 13.26 24a6.056 6.056 0 0 0 5.772-4.206 5.99 5.99 0 0 0 3.997-2.9 6.056 6.056 0 0 0-.747-7.073zM13.26 22.43a4.476 4.476 0 0 1-2.876-1.04l.141-.081 4.779-2.758a.795.795 0 0 0 .392-.681v-6.737l2.02 1.168a.071.071 0 0 1 .038.052v5.583a4.504 4.504 0 0 1-4.494 4.494zM3.6 18.304a4.47 4.47 0 0 1-.535-3.014l.142.085 4.783 2.759a.771.771 0 0 0 .78 0l5.843-3.369v2.332a.08.08 0 0 1-.033.062L9.74 19.95a4.5 4.5 0 0 1-6.14-1.646zM2.34 7.896a4.485 4.485 0 0 1 2.366-1.973V11.6a.766.766 0 0 0 .388.676l5.815 3.355-2.02 1.168a.076.076 0 0 1-.071 0l-4.83-2.786A4.504 4.504 0 0 1 2.34 7.872zm16.597 3.855-5.833-3.387L15.119 7.2a.076.076 0 0 1 .071 0l4.83 2.791a4.494 4.494 0 0 1-.676 8.105v-5.678a.79.79 0 0 0-.407-.667zm2.01-3.023-.141-.085-4.774-2.782a.776.776 0 0 0-.785 0L9.409 9.23V6.897a.066.066 0 0 1 .028-.061l4.83-2.787a4.5 4.5 0 0 1 6.68 4.66zm-12.64 4.135-2.02-1.164a.08.08 0 0 1-.038-.057V6.075a4.5 4.5 0 0 1 7.375-3.453l-.142.08L8.704 5.46a.795.795 0 0 0-.393.681zm1.097-2.365 2.602-1.5 2.607 1.5v2.999l-2.597 1.5-2.607-1.5Z';
  // Official Anthropic Claude 12-ray starburst path (viewBox 0 0 24 24)
  const CLAUDE_PATH = 'M17.304 3.541l-3.672 6.803 6.265-3.953a.72.72 0 0 1 1.016.256.72.72 0 0 1-.21.978l-6.115 4.185 7.454-.406a.72.72 0 0 1 .76.678.72.72 0 0 1-.674.762l-7.418.436 6.205 4.045a.72.72 0 0 1 .229.974.72.72 0 0 1-.998.273l-6.34-3.831 3.797 6.734a.72.72 0 0 1-.263.979.72.72 0 0 1-.985-.245l-3.93-6.657.33 7.72a.72.72 0 0 1-.688.75.72.72 0 0 1-.753-.684l-.357-7.717-3.794 6.735a.72.72 0 0 1-.979.263.72.72 0 0 1-.278-.976l3.669-6.805-6.264 3.954a.72.72 0 0 1-1.017-.256.72.72 0 0 1 .21-.978l6.116-4.185-7.455.406a.72.72 0 0 1-.76-.678.72.72 0 0 1 .674-.762l7.418-.436-6.205-4.045a.72.72 0 0 1-.229-.974.72.72 0 0 1 .998-.273l6.34 3.831L6.4 3.553a.72.72 0 0 1 .263-.979.72.72 0 0 1 .985.245l3.93 6.657-.33-7.72a.72.72 0 0 1 .688-.75.72.72 0 0 1 .753.684l.357 7.717 3.794-6.735a.72.72 0 0 1 .979-.263.72.72 0 0 1 .278.976z';
  // Official Google Gemini 4-point sparkle path (viewBox 0 0 192 192)
  const GEMINI_PATH = 'M164.93 86.68c-13.56-5.84-25.42-13.84-35.6-24.01-10.17-10.17-18.18-22.04-24.01-35.6-2.23-5.19-4.04-10.54-5.42-16.02C99.45 9.26 97.85 8 96 8s-3.45 1.26-3.9 3.05c-1.38 5.48-3.18 10.81-5.42 16.02-5.84 13.56-13.84 25.43-24.01 35.6-10.17 10.16-22.04 18.17-35.6 24.01-5.19 2.23-10.54 4.04-16.02 5.42C9.26 92.55 8 94.15 8 96s1.26 3.45 3.05 3.9c5.48 1.38 10.81 3.18 16.02 5.42 13.56 5.84 25.42 13.84 35.6 24.01 10.17 10.17 18.18 22.04 24.01 35.6 2.24 5.2 4.04 10.54 5.42 16.02A4.03 4.03 0 0 0 96 184c1.85 0 3.45-1.26 3.9-3.05 1.38-5.48 3.18-10.81 5.42-16.02 5.84-13.56 13.84-25.42 24.01-35.6 10.17-10.17 22.04-18.18 35.6-24.01 5.2-2.24 10.54-4.04 16.02-5.42A4.03 4.03 0 0 0 184 96c0-1.85-1.26-3.45-3.05-3.9-5.48-1.38-10.81-3.18-16.02-5.42';

  const CLI_MONO_SWATCHES = [
    { label: 'Auto', color: 'currentColor', swatchBg: 'linear-gradient(135deg,#e2e8f0 50%,#334155 50%)' },
    { label: 'Sapphire', color: '#3b82f6', swatchBg: '#3b82f6' },
    { label: 'Emerald', color: '#10b981', swatchBg: '#10b981' },
    { label: 'Claude Coral', color: '#d97757', swatchBg: '#d97757' },
    { label: 'Violet', color: '#8b5cf6', swatchBg: '#8b5cf6' },
    { label: 'Amber', color: '#f59e0b', swatchBg: '#f59e0b' },
    { label: 'Rose', color: '#f43f5e', swatchBg: '#f43f5e' },
  ];

  const CLI_LOGOS = {
    // 1. Official Antigravity / Gemini — Official HD multi-color Google Gemini Sparkle
    'agy': `<img class="cli-svg-logo" src="/static/logo-gemini.svg?v=5" width="16" height="16" alt="Antigravity" />`,
    // 2. Non-Official Antigravity (e.g. Ark / custom proxy) — Official Sparkle in Sapphire Blue
    'agy-ark': `<img class="cli-svg-logo" src="/static/logo-gemini-ark.svg?v=5" width="16" height="16" alt="Agy·Custom" />`,
    // 3. Official OpenAI Codex — Official HD 6-petal interwoven knot (adapts to dark/light/cream)
    'codex': `<svg class="cli-svg-logo cli-logo-codex" width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
      <path d="${OPENAI_PATH}"/>
    </svg>`,
    // 4. Non-Official Codex (e.g. Ark / custom proxy) — Official OpenAI knot in Sapphire Blue
    'codex-ark': `<img class="cli-svg-logo" src="/static/logos/codex-unofficial.svg?v=5" width="16" height="16" alt="Codex·Custom" />`,
    // 5. Official Anthropic Claude Code — Official HD 12-ray starburst in Claude terracotta (#D97757)
    'claude': `<img class="cli-svg-logo" src="/static/logos/claude-official.svg?v=5" width="16" height="16" alt="Claude Code" />`,
    // 6. Non-Official Claude — Official 12-ray starburst in Sapphire Blue
    'claude-unofficial': `<img class="cli-svg-logo" src="/static/logos/claude-unofficial.svg?v=5" width="16" height="16" alt="Claude·Custom" />`,
    // 7. Generic custom CLI fallback
    'custom': `<img class="cli-svg-logo" src="/static/logos/custom-cli.svg?v=5" width="16" height="16" alt="CLI" />`,
    // Main Agent Miko Logo
    'dot': `<img class="dot-inline-logo" src="/static/logo-mochi.png?v=4" alt="Miko" />`,
  };

  const REMOTE_NODE_BADGE_SVG = `<svg width="9" height="9" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="12" rx="2"/><line x1="2" y1="20" x2="22" y2="20"/></svg>`;

  const ICONS = {
    chev: '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m6 9 6 6 6-6"/></svg>',
    chevRight: '<svg class="activity-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m9 18 6-6-6-6"/></svg>',
    folder: '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/></svg>',
    branch: '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M6 8.5v1a4 4 0 0 0 4 4h4a4 4 0 0 0 4-4v-1"/><path d="M12 13.5v2"/></svg>',
    trash: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M3 6h18"/><path d="M8 6V4a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1v2"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6"/><line x1="10" y1="11" x2="10" y2="17"/><line x1="14" y1="11" x2="14" y2="17"/></svg>',
    pin: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 17v5"/><path d="M9 10.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H8a2 2 0 0 0 0 4 1 1 0 0 1 1 1z"/></svg>',
    unpin: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><line x1="2" y1="2" x2="22" y2="22"/><path d="M12 17v5"/><path d="M9 9v1.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h11"/><path d="M15 9.34V6h1a2 2 0 0 0 0-4H7.89"/></svg>',
    archive: '<svg width="13.5" height="13.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18"/><path d="M12 12v5"/><path d="m9.5 14.5 2.5 2.5 2.5-2.5"/></svg>',
    unarchive: '<svg width="13.5" height="13.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18"/><path d="M12 17v-5"/><path d="m9.5 14.5 2.5-2.5 2.5 2.5"/></svg>',
    more: '<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="5.5" r="1.65"/><circle cx="12" cy="12" r="1.65"/><circle cx="12" cy="18.5" r="1.65"/></svg>',
    rename: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/></svg>',
    unread: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5v3.5a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h8.5"/><circle cx="19" cy="5" r="2.6" fill="currentColor" stroke="none"/></svg>',
    chevMenu: '<svg class="ctx-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>',
    plus: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
    copy: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>',
    check: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>',
    smilePlus: '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11v1a10 10 0 1 1-9-10"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><line x1="9" y1="9" x2="9.01" y2="9"/><line x1="15" y1="9" x2="15.01" y2="9"/><path d="M16 5h6"/><path d="M19 2v6"/></svg>',
    reply: '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 10 4 15 9 20"/><path d="M20 4v7a4 4 0 0 1-4 4H4"/></svg>',
    thumbUp: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/></svg>',
    thumbDown: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M17 14V2"/><path d="M9 18.12 10 14H4.17a2 2 0 0 1-1.92-2.56l2.33-8A2 2 0 0 1 6.5 2H20a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2.76a2 2 0 0 0-1.79 1.11L12 22a3.13 3.13 0 0 1-3-3.88Z"/></svg>',
    pinTop: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="5" x2="19" y2="5"/><polyline points="7 14 12 9 17 14"/><line x1="12" y1="9" x2="12" y2="20"/></svg>',
    zap: '<svg width="12.5" height="12.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
  };

  const DEFAULT_SETTINGS = {
    queuedMode: 'queue',          // 'queue' | 'immediate' (Steering)
    sendKey: 'enter',             // 'enter' | 'cmd_enter'
    defaultPermissionMode: 'auto', // 'auto' | 'ask'
  };

  function loadSettings() {
    try {
      return { ...DEFAULT_SETTINGS, ...(JSON.parse(localStorage.getItem('pa_settings') || '{}')) };
    } catch {
      return { ...DEFAULT_SETTINGS };
    }
  }

  function saveSettings(patch) {
    state.settings = { ...state.settings, ...patch };
    localStorage.setItem('pa_settings', JSON.stringify(state.settings));
  }

  function getEffectiveRunMode() {
    return state.composerRunModeOverride || state.settings.queuedMode || 'queue';
  }

  const DRAFT_CONV_ID = '__draft_new_session__';

  const state = {
    settings: loadSettings(),
    composerRunModeOverride: null, // null -> use settings.queuedMode, or 'queue' | 'immediate'
    editingQueueItemId: null,
    activeSettingsTab: 'general',
    mainConvId: 'main-agent',
    draftSession: null,
    draftInputs: {},
    creatingDraft: false,
    cliOrder: ['agy', 'agy-ark', 'codex', 'codex-ark'],
    cliProfiles: {},
    cliHealth: {},
    defaultPurposes: [],
    projects: [],
    conversations: [],
    fleetStats: { total: 0, running: 0, byCli: {}, byPurpose: {} },
    todos: [],
    todoMdPath: '',
    todoViewRaw: false,
    watches: [],
    radarRecent: [],
    feishuMessages: [],
    feishuChats: [],
    memoryWiki: null,
    worktrees: [],
    allWorktrees: [],
    worktreeConfig: { auto_create: true, base_dir: '', branch_prefix: 'miko/', purposes: ['开发实现', '问题排查'] },
    issues: [],
    issueConfig: null,
    issueProviderFilter: 'all',
    reviewComments: [],
    reviewAnchor: null,
    nodes: [],
    workerJobs: [],
    lastPairingInfo: null,
    pendingPermissions: [],
    queues: {},
    activeConvId: 'main-agent',
    activeMessages: [],
    hasMoreMessages: false,
    oldestMsgCursor: null,
    totalMsgCount: 0,
    loadingConv: false,
    loadingEarlier: false,
    suppressAutoLoadUntil: 0,
    selectReqSeq: 0,
    convMsgCache: new Map(), // convId -> { messages, hasMore, oldestCursor, totalCount }
    streamingBlocks: null,
    externalRunning: false,
    sideChatOpen: false,
    sideChatParentId: null,
    sideChatConv: null,
    sideChatMessages: [],
    sideChatStreamingBlocks: null,
    sideChatDrafts: {},
    dotDispatchConfig: { cli_type: 'agy', model_id: 'gemini-4-neon', thought_level: 'high' },
    dotBgJobs: [],
    dotRecentDone: [],
    seenDoneTaskIds: new Set(JSON.parse(localStorage.getItem('pa_seen_done_tasks') || '[]')),
    expandedResultCards: new Set(),
    digestActiveTab: {},
    reportDrawerOpen: false,
    reportDrawerItems: [],
    reportDrawerActiveId: '',
    dotJobsTrayOpen: false,
    frontdeskBusy: false,
    dotStreamingText: '',
    expandedDotJobs: new Set(),
    animatingMsgIds: new Set(),
    animatingIndicators: new Set(),
    replyTo: null, // { id, preview }
    emojiPickerMsgId: null,
    agyCommands: [],
    pendingImages: [], // [{ mimeType, data, name }]
    pendingFiles: [],  // [{ path, name, size }]
    codexModes: { goal: false, plan: false, fast: false },
    rulesCache: {},    // cwd -> rules list
    selPopoverText: '',
    selPopoverSource: 'main',
    selectedCliFilter: 'all',
    groupMode: 'purpose', // 'purpose' | 'folder' | 'status' | 'inactive'
    collapsedGroups: new Set(),
    visibleGroupKeys: [],
    inactiveLimit: 25,
    ctxMenuConvId: null,
    editingConvId: null,
    dragPinnedId: null,
    dragGroupName: null,
    groupOrders: JSON.parse(localStorage.getItem('pa_group_orders') || '{}'),
    animatingQueueIds: new Set(),
    justPinnedQueueId: null,
    convMutationSeq: 0,
    promptSuggestions: {}, // convId -> { lastMsgId, text }
    dismissedSuggestionKey: null,
    ghostVisible: false,
    ghostSuggestTimer: null,
    expandedGroupLimits: {},
    expandedActivities: new Set(),
    expandedTools: new Set(),
    answeredQuestions: new Set(),
    shownUserFooters: new Set(),
    msgFeedback: JSON.parse(localStorage.getItem('pa_msg_feedback') || '{}'),
    streamingStartedAt: null,
    activePanel: null,
    dispatchCli: 'agy',
    fleetVisibleLimit: 60,
    sidebarOpen: localStorage.getItem('pa_sidebar_open') !== '0',
    sidebarCompact: localStorage.getItem('pa_sidebar_compact') === '1',
    sidebarWidth: Math.max(220, Math.min(460, parseInt(localStorage.getItem('pa_sidebar_w') || '288', 10))),
    panelWidth: Math.max(320, Math.min(760, parseInt(localStorage.getItem('pa_panel_w') || '430', 10))),
    theme: localStorage.getItem('pa_theme') || 'dark',
    homeDir: '~',
    defaultCodeDir: '~/Code',
    localWorkerEnabled: true,
    integrations: { feishu: false, radar: true, memoryWiki: true, llmConfigured: false },
    cliLogoOverrides: {},
    cwdBrowsePath: '',
    cwdBrowseParent: '',
    ws: null,
    term: null,
    termFit: null,
    termWs: null,
    previewDrawerOpen: false,
    previewTabs: [],
    activePreviewId: null,
    previewZoom: 0,
    previewWide: false,
    previewTreeOpen: true,
    previewTreeRoot: '',
    previewTreeConvId: '',
    previewTreeCache: new Map(),
    previewExpandedDirs: new Set(),
    previewWordWrap: localStorage.getItem('pa_pv_wrap') === '1',
    reviewDrawerOpen: false,
    reviewWide: false,
    reviewData: null,
    expandedDiffCards: new Set(),
  };

  const $ = (id) => document.getElementById(id);

  marked.setOptions({
    breaks: true,
    gfm: true,
    highlight: (code, lang) => {
      try {
        if (lang && hljs.getLanguage(lang)) return hljs.highlight(code, { language: lang }).value;
        return hljs.highlightAuto(code).value;
      } catch {
        return code;
      }
    },
  });

  function escHtml(s) {
    return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function formatRelTime(ts) {
    if (!ts) return '';
    const diff = Math.max(0, Math.floor(Date.now() / 1000 - ts));
    if (diff < 60) {
      const l = window.MikoI18n ? window.MikoI18n.getLang() : 'en';
      return l === 'zh-CN' ? '刚刚' : (l === 'ja' ? 'たった今' : (l === 'ko' ? '방금' : 'now'));
    }
    if (diff < 3600) return `${Math.floor(diff / 60)}m`;
    if (diff < 86400) return `${Math.floor(diff / 3600)}h`;
    return `${Math.floor(diff / 86400)}d`;
  }

  function formatChatTime(ts) {
    if (!ts) return '';
    const diff = Math.max(0, Math.floor(Date.now() / 1000 - ts));
    if (diff < 45) return 'just now';
    if (diff < 3600) return `${Math.floor(diff / 60)}m ago`;
    if (diff < 86400) return `${Math.floor(diff / 3600)}h ago`;
    return `${Math.floor(diff / 86400)}d ago`;
  }

  function formatEffortLabel(ef) {
    const s = String(ef || 'high').trim();
    return s ? s.charAt(0).toUpperCase() + s.slice(1).toLowerCase() : '';
  }

  function formatAbsTime(ts) {
    if (!ts) return '';
    const d = new Date(ts * 1000);
    const pad = (n) => String(n).padStart(2, '0');
    return `${d.getFullYear()}年${d.getMonth() + 1}月${d.getDate()}日 ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  }

  async function copyText(text) {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(text);
        return true;
      }
    } catch {}
    try {
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.style.cssText = 'position:fixed;opacity:0;left:-9999px;';
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      ta.remove();
      return true;
    } catch {
      return false;
    }
  }

  // Floating dark pill timestamp tooltip (Antigravity Studio style, works on hover & mobile tap!)
  let tooltipTarget = null;
  let tooltipHideTimer = null;
  function showArkTooltip(el) {
    const tip = $('ark-tooltip');
    const text = el && el.dataset && el.dataset.tooltip;
    if (!tip || !text) return;
    clearTimeout(tooltipHideTimer);
    tooltipTarget = el;
    tip.textContent = text;
    const rect = el.getBoundingClientRect();
    let cx = rect.left + rect.width / 2;
    tip.style.left = `${cx}px`;
    tip.style.top = `${rect.top}px`;
    tip.classList.add('visible');
    const tipRect = tip.getBoundingClientRect();
    if (tipRect.left < 8) tip.style.left = `${cx + (8 - tipRect.left)}px`;
    else if (tipRect.right > window.innerWidth - 8) tip.style.left = `${cx - (tipRect.right - (window.innerWidth - 8))}px`;
  }
  function hideArkTooltip() {
    clearTimeout(tooltipHideTimer);
    tooltipTarget = null;
    $('ark-tooltip')?.classList.remove('visible');
  }
  document.addEventListener('mouseover', (e) => {
    const t = e.target.closest?.('[data-tooltip]');
    if (t && t !== tooltipTarget) showArkTooltip(t);
  });
  document.addEventListener('mouseout', (e) => {
    if (!tooltipTarget) return;
    const rel = e.relatedTarget?.closest?.('[data-tooltip]');
    if (rel !== tooltipTarget) hideArkTooltip();
  });
  document.addEventListener('click', (e) => {
    const t = e.target.closest?.('[data-tooltip]');
    if (t) {
      e.stopPropagation();
      if (tooltipTarget === t) hideArkTooltip();
      else {
        showArkTooltip(t);
        tooltipHideTimer = setTimeout(hideArkTooltip, 2600);
      }
    } else if (tooltipTarget) {
      hideArkTooltip();
    }
  });
  document.addEventListener('scroll', hideArkTooltip, true);
  setInterval(() => {
    document.querySelectorAll('.msg-time[data-ts]').forEach((el) => {
      const ts = parseFloat(el.dataset.ts || '0');
      if (ts > 0) el.textContent = formatChatTime(ts);
    });
  }, 60000);

  function renderKatexMath(expr, displayMode = false) {
    const clean = String(expr || '')
      .replace(/&lt;/g, '<')
      .replace(/&gt;/g, '>')
      .replace(/&amp;/g, '&')
      .trim();
    if (!clean) return '';
    if (typeof katex !== 'undefined' && typeof katex.renderToString === 'function') {
      try {
        const rendered = katex.renderToString(clean, {
          displayMode: Boolean(displayMode),
          throwOnError: false,
          strict: false,
          trust: false,
        });
        return displayMode ? `<div class="katex-block-scroll">${rendered}</div>` : rendered;
      } catch {}
    }
    return displayMode ? `$$${escHtml(clean)}$$` : `$${escHtml(clean)}$`;
  }

  function renderMarkdown(raw, { fast = false } = {}) {
    // Fix CommonMark bold around CJK punctuation & inline code spans, AND render LaTeX math via KaTeX
    // BEFORE marked.parse so underscores (_), table pipes (|), and backslashes (\) inside formulas are never mangled.
    const src = String(raw || '');
    const mathSlots = [];
    const stashMath = (expr, displayMode) => {
      const idx = mathSlots.length;
      mathSlots.push(renderKatexMath(expr, displayMode));
      return displayMode ? `\n\n@@PAMATH${idx}END@@\n\n` : `@@PAMATH${idx}END@@`;
    };

    const blocks = src.split(/(```[\s\S]*?```)/g);
    const fixed = blocks.map((seg, i) => {
      if (i % 2 === 1) return seg;
      const codeSlots = [];
      const masked = seg.replace(/`[^`\n]+`/g, (c) => {
        const idx = codeSlots.length;
        codeSlots.push(c);
        return `\u0001CODE${idx}\u0001`;
      });

      // Extract LaTeX display & inline math before markdown parsing (protects _, |, \\ inside formulas)
      let mathMasked = masked
        // 1. Display math: $$ ... $$
        .replace(/(?<!\\)\$\$([\s\S]+?)(?<!\\)\$\$/g, (m, inner) => {
          if (!inner || !inner.trim()) return m;
          return stashMath(inner, true);
        })
        // 2. Display math: \[ ... \]
        .replace(/(?<!\\)\\\[([\s\S]+?)(?<!\\)\\\]/g, (m, inner) => {
          if (!inner || !inner.trim()) return m;
          return stashMath(inner, true);
        })
        // 3. Inline math: \( ... \)
        .replace(/(?<!\\)\\\(([^\n]+?)(?<!\\)\\\)/g, (m, inner) => {
          if (!inner || !inner.trim()) return m;
          return stashMath(inner, false);
        })
        // 4. Inline math: $ ... $ (currency-safe: no leading/trailing space, no trailing digit like $10-$20)
        .replace(/(?<!\\)\$(?!\$)(?![\s$])([^\n$]+?)(?<![\s\\])\$(?!\d)/g, (m, inner) => {
          // Guard against accidental prose between two currency amounts (e.g. "$50，另一个 $80")
          if (/^\d[\d,.]*\s+[^\s\\^_=+*/<>|{}\[\]()]/.test(inner)) return m;
          return stashMath(inner, false);
        });

      const boldFixed = mathMasked.replace(/\*\*([^*\n]+?)\*\*/g, (m, inner) => {
        const edge = (inner[0] || '') + (inner[inner.length - 1] || '');
        if (/[“”‘’「」『』《》（）【】：，。？！()\[\]"\u0001]/.test(edge)) {
          return `<strong>${inner}</strong>`;
        }
        return m;
      });
      // Escape single `~` (Chinese number ranges like `1.2~1.5 斤（600~750g）` or cute `~` endings)
      // so GFM does not turn text between two single tildes into <del> strikethrough, while preserving real `~~del~~`.
      const tildeSafe = boldFixed.replace(/(?<!~)~(?!~)/g, '&#126;');
      return tildeSafe.replace(/\u0001CODE(\d+)\u0001/g, (_, idx) => codeSlots[Number(idx)] || '');
    }).join('');
    let html = fast ? marked.parse(fixed, { highlight: null }) : marked.parse(fixed);
    if (mathSlots.length) {
      html = html.replace(/@@PAMATH(\d+)END@@/g, (_, idx) => mathSlots[Number(idx)] || '');
    }
    return html;
  }

  function formatDuration(sec) {
    const total = Math.max(0, Math.round(Number(sec) || 0));
    if (total < 60) return `${total}s`;
    const days = Math.floor(total / 86400);
    const hours = Math.floor((total % 86400) / 3600);
    const mins = Math.floor((total % 3600) / 60);
    const remSec = total % 60;
    if (days >= 1) {
      const dLabel = days === 1 ? '1 Day' : `${days} Days`;
      const parts = [dLabel];
      if (hours > 0) parts.push(`${hours}h`);
      if (mins > 0) parts.push(`${mins}m`);
      return parts.join(' ');
    }
    if (hours >= 1) {
      const parts = [`${hours}h`];
      if (mins > 0 || remSec > 0) parts.push(`${mins}m`);
      if (remSec > 0) parts.push(`${remSec}s`);
      return parts.join(' ');
    }
    return remSec > 0 ? `${mins}m ${remSec}s` : `${mins}m`;
  }

  function getFileIconHtml(pathOrName) {
    const raw = String(pathOrName || '').toLowerCase();
    const clean = raw.split('#')[0].split('?')[0];
    const ext = clean.includes('.') ? clean.slice(clean.lastIndexOf('.') + 1) : '';
    if (ext === 'js' || ext === 'mjs' || ext === 'cjs' || ext === 'jsx') {
      return '<span class="fl-ico fl-js">JS</span>';
    }
    if (ext === 'ts' || ext === 'tsx') {
      return '<span class="fl-ico fl-ts">TS</span>';
    }
    if (ext === 'css' || ext === 'scss' || ext === 'less') {
      return '<span class="fl-ico fl-css">{}</span>';
    }
    if (ext === 'py' || ext === 'pyw') {
      const pySvg = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 128 128'%3E%3Cdefs%3E%3ClinearGradient id='a' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0%25' stop-color='%235A9FD4'/%3E%3Cstop offset='100%25' stop-color='%23306998'/%3E%3C/linearGradient%3E%3ClinearGradient id='b' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0%25' stop-color='%23FFD43B'/%3E%3Cstop offset='100%25' stop-color='%23E5A817'/%3E%3C/linearGradient%3E%3C/defs%3E%3Cpath fill='url(%23a)' d='M63.4 9.5c-27.5 0-25.8 11.9-25.8 11.9l.03 12.35h26.25v3.71H27.2S9.5 35.46 9.5 63.35c0 27.9 15.4 26.9 15.4 26.9h9.2v-12.9s-.5-15.4 15.15-15.4h26.1s14.66.24 14.66-14.17V24.05S92.25 9.5 63.4 9.5zM48.8 17.9a4.75 4.75 0 1 1 0 9.5 4.75 4.75 0 0 1 0-9.5z'/%3E%3Cpath fill='url(%23b)' d='M64.6 118.5c27.5 0 25.8-11.9 25.8-11.9l-.03-12.35H64.12v-3.71h36.68s17.7 2 17.7-25.89c0-27.9-15.4-26.9-15.4-26.9h-9.2v12.9s.5 15.4-15.15 15.4h-26.1s-14.66-.24-14.66 14.17v23.73S35.75 118.5 64.6 118.5zm14.6-8.4a4.75 4.75 0 1 1 0-9.5 4.75 4.75 0 0 1 0 9.5z'/%3E%3C/svg%3E";
      return `<span class="fl-ico fl-py"><img class="fl-py-img" src="${pySvg}" alt="py" /></span>`;
    }
    if (ext === 'go') return '<span class="fl-ico fl-go">GO</span>';
    if (ext === 'rs') return '<span class="fl-ico fl-rs">RS</span>';
    if (ext === 'html' || ext === 'htm' || ext === 'vue' || ext === 'svelte') {
      return '<span class="fl-ico fl-html">&lt;&gt;</span>';
    }
    if (ext === 'json' || ext === 'yaml' || ext === 'yml' || ext === 'toml') {
      return '<span class="fl-ico fl-json">{}</span>';
    }
    if (ext === 'sh' || ext === 'bash' || ext === 'zsh') {
      return '<span class="fl-ico fl-sh">$_</span>';
    }
    if (ext === 'sql' || ext === 'db' || ext === 'sqlite') {
      return '<span class="fl-ico fl-sql">DB</span>';
    }
    if (['png', 'jpg', 'jpeg', 'webp', 'gif', 'avif', 'bmp', 'ico', 'svg'].includes(ext)) {
      return '<span class="fl-ico fl-img">IMG</span>';
    }
    if (ext === 'pdf') return '<span class="fl-ico fl-pdf">PDF</span>';
    if (['mp4', 'webm', 'mov', 'mp3', 'wav', 'm4a', 'ogg'].includes(ext)) {
      return '<span class="fl-ico fl-media">▶</span>';
    }
    if (ext === 'md' || ext === 'mdx' || ext === 'txt') {
      return '<span class="fl-ico fl-md"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/></svg></span>';
    }
    return '<span class="fl-ico fl-gen"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg></span>';
  }

  function resolveLocalBaseDir(explicitBaseDir = '') {
    let dir = String(explicitBaseDir || '').trim();
    if (!dir) {
      const conv = typeof getActiveConv === 'function' ? getActiveConv() : null;
      dir = String((conv && conv.cwd) || '').trim();
    }
    if (!dir) return '';
    const home = getHomeDir();
    if (home && home.startsWith('/')) {
      if (dir === '~') dir = home;
      else if (dir.startsWith('~/')) dir = home.replace(/\/+$/, '') + dir.slice(1);
    }
    return dir.replace(/\/+$/, '');
  }

  function joinNormalizedLocalPath(baseDir, relPath) {
    const cleanBase = resolveLocalBaseDir(baseDir);
    if (!cleanBase || !cleanBase.startsWith('/')) return '';
    const parts = cleanBase.split('/');
    String(relPath || '').split('/').forEach((seg) => {
      if (!seg || seg === '.') return;
      if (seg === '..') {
        if (parts.length > 1) parts.pop();
      } else {
        parts.push(seg);
      }
    });
    return parts.join('/') || '/';
  }

  function parseFileLinkHref(href, baseDir = '') {
    const raw = String(href || '').trim();
    if (!raw || raw.startsWith('#') || raw.startsWith('//')) return null;
    let rest = '';
    const lower = raw.toLowerCase();
    if (lower.startsWith('file://')) {
      rest = raw.replace(/^file:\/\//i, '');
    } else if (/^[a-z][a-z0-9+.-]*:/i.test(raw)) {
      // External scheme (http:, https:, mailto:, javascript:, data:, etc.)
      return null;
    } else if (raw.startsWith('/api/') || raw.startsWith('/static/')) {
      return null;
    } else if (raw.startsWith('~/')) {
      const home = getHomeDir();
      if (!home || !home.startsWith('/')) return null;
      rest = home.replace(/\/+$/, '') + raw.slice(1);
    } else if (
      raw.startsWith('/') &&
      ((getHomeDir().startsWith('/') && raw.startsWith(getHomeDir() + '/')) ||
        raw.startsWith('/home/') ||
        raw.startsWith('/Users/') ||
        raw.startsWith('/data00/'))
    ) {
      rest = raw;
    } else {
      // Relative path inside the active conversation / markdown document directory
      const resolvedBase = resolveLocalBaseDir(baseDir);
      if (!resolvedBase || !resolvedBase.startsWith('/')) return null;
      const isLikelyRelativeFile =
        raw.startsWith('./') ||
        raw.startsWith('../') ||
        raw.includes('/') ||
        /\.[a-z0-9]{1,8}(?:[?#].*)?$/i.test(raw);
      if (!isLikelyRelativeFile) return null;
      rest = raw;
    }

    let hash = '';
    const hIdx = rest.indexOf('#');
    if (hIdx >= 0) {
      hash = rest.slice(hIdx + 1);
      rest = rest.slice(0, hIdx);
    }
    const qIdx = rest.indexOf('?');
    if (qIdx >= 0) {
      rest = rest.slice(0, qIdx);
    }
    try { rest = decodeURIComponent(rest); } catch {}
    if (!rest) return null;
    if (!rest.startsWith('/')) {
      rest = joinNormalizedLocalPath(baseDir, rest);
      if (!rest) return null;
    }
    let lineStart = 0;
    let lineEnd = 0;
    const lm = hash.match(/^L?(\d+)(?:-L?(\d+))?$/i);
    if (lm) {
      lineStart = parseInt(lm[1], 10) || 0;
      lineEnd = parseInt(lm[2] || lm[1], 10) || lineStart;
    }
    return { path: rest, lineStart, lineEnd };
  }

  function hljsLangFromExt(ext) {
    const map = {
      '.js': 'javascript', '.mjs': 'javascript', '.cjs': 'javascript', '.jsx': 'javascript',
      '.ts': 'typescript', '.tsx': 'typescript',
      '.py': 'python', '.go': 'go', '.rs': 'rust',
      '.css': 'css', '.scss': 'scss', '.html': 'xml', '.htm': 'xml', '.xml': 'xml',
      '.json': 'json', '.yaml': 'yaml', '.yml': 'yaml', '.toml': 'ini',
      '.sh': 'bash', '.bash': 'bash', '.zsh': 'bash',
      '.sql': 'sql', '.md': 'markdown', '.c': 'c', '.cpp': 'cpp', '.java': 'java',
    };
    return map[String(ext || '').toLowerCase()] || '';
  }

  let currentCodeViewerState = { path: '', content: '' };

  function closeCodeViewer() {
    $('modal-code-viewer')?.classList.add('hidden');
  }

  async function openLocalFileViewer(filePath, lineStart = 0, lineEnd = 0) {
    const modal = $('modal-code-viewer');
    const body = $('cv-body');
    if (!modal || !body || !filePath) return;

    const baseName = filePath.split('/').filter(Boolean).pop() || filePath;
    $('cv-file-icon').innerHTML = getFileIconHtml(baseName);
    $('cv-file-name').textContent = baseName;
    $('cv-file-path').textContent = filePath;
    const badge = $('cv-line-badge');
    if (lineStart > 0) {
      badge.textContent = lineEnd > lineStart ? `L${lineStart}–L${lineEnd}` : `L${lineStart}`;
      badge.classList.remove('hidden');
    } else {
      badge.classList.add('hidden');
    }
    currentCodeViewerState = { path: filePath, content: '' };
    body.innerHTML = '<div class="cv-loading"><span class="activity-spinner"></span><span>正在加载文件...</span></div>';
    modal.classList.remove('hidden');

    try {
      const data = await api(`/api/local-file?path=${encodeURIComponent(filePath)}`);
      if (data.binary) {
        body.innerHTML = '<div class="cv-empty">该文件为二进制文件，暂不支持文本预览。</div>';
        return;
      }
      const content = data.content || '';
      currentCodeViewerState = { path: data.path || filePath, content };
      const lang = hljsLangFromExt(data.ext);
      const rawLines = content.split('\n');
      let hlLines = null;
      if (lang && typeof hljs !== 'undefined' && hljs.getLanguage(lang)) {
        try {
          hlLines = hljs.highlight(content, { language: lang }).value.split('\n');
        } catch {}
      }

      const table = document.createElement('table');
      table.className = 'cv-table';
      const tbody = document.createElement('tbody');
      const useHl = hlLines && hlLines.length === rawLines.length;
      rawLines.forEach((rawLine, idx) => {
        const ln = idx + 1;
        const tr = document.createElement('tr');
        tr.dataset.line = String(ln);
        if (lineStart > 0 && ln >= lineStart && ln <= (lineEnd || lineStart)) {
          tr.className = 'cv-line-hl';
        }
        const tdNum = document.createElement('td');
        tdNum.className = 'cv-ln';
        tdNum.textContent = String(ln);
        const tdCode = document.createElement('td');
        tdCode.className = 'cv-code';
        if (useHl) tdCode.innerHTML = hlLines[idx] || ' ';
        else tdCode.textContent = rawLine || ' ';
        tr.appendChild(tdNum);
        tr.appendChild(tdCode);
        tbody.appendChild(tr);
      });
      table.appendChild(tbody);
      body.innerHTML = '';
      if (data.truncated) {
        const note = document.createElement('div');
        note.className = 'cv-trunc-note';
        note.textContent = '文件较大，当前仅预览前 256 KB 内容。';
        body.appendChild(note);
      }
      body.appendChild(table);

      if (lineStart > 0) {
        requestAnimationFrame(() => {
          const targetRow = tbody.querySelector(`tr[data-line="${lineStart}"]`);
          if (targetRow) targetRow.scrollIntoView({ block: 'center', behavior: 'instant' });
        });
      }
    } catch (e) {
      body.innerHTML = `<div class="cv-empty">无法打开文件：${escHtml(e.message)}</div>`;
    }
  }

  function wrapMarkdownTables(root, opts = {}) {
    root.querySelectorAll('table').forEach((tbl) => {
      if (tbl.parentElement && tbl.parentElement.classList.contains('md-table-scroll')) return;
      const box = document.createElement('div');
      box.className = 'md-table-scroll';
      tbl.parentNode.insertBefore(box, tbl);
      box.appendChild(tbl);
    });
    const effectiveBaseDir = resolveLocalBaseDir(opts.baseDir || root.dataset?.mdBaseDir || '');
    // Decorate images inside markdown: rewrite local & relative paths to /api/local-raw and make clickable for right-drawer preview
    root.querySelectorAll('img').forEach((img) => {
      const rawSrc = (img.getAttribute('src') || '').trim();
      if (!rawSrc) return;
      const rewritten = rewriteLocalAssetSrc(rawSrc, effectiveBaseDir);
      if (rewritten && rewritten !== rawSrc) img.setAttribute('src', rewritten);
      if (!img.classList.contains('dot-inline-logo') && !img.classList.contains('cli-svg-logo')) {
        img.classList.add('md-preview-img');
        img.title = img.title || '点击在右侧栏预览图片';
      }
    });
    // Add crisp "预览" pill on fenced html / svg / markdown code blocks
    root.querySelectorAll('pre > code').forEach((codeEl) => {
      const cls = codeEl.className || '';
      const m = cls.match(/language-(html|htm|svg|markdown|md)\b/i);
      if (!m) return;
      const pre = codeEl.parentElement;
      if (!pre || pre.parentElement?.classList.contains('code-block-wrap')) return;
      const lang = m[1].toLowerCase();
      const wrap = document.createElement('div');
      wrap.className = 'code-block-wrap';
      pre.parentNode.insertBefore(wrap, pre);
      wrap.appendChild(pre);
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'code-preview-btn';
      btn.title = '在右侧栏实时预览';
      btn.textContent = '预览';
      btn.onclick = (ev) => {
        ev.preventDefault();
        ev.stopPropagation();
        const codeText = codeEl.textContent || '';
        const kind = (lang === 'svg') ? 'svg' : ((lang === 'md' || lang === 'markdown') ? 'markdown' : 'html');
        openPreviewDrawer({
          id: `inline:${kind}:${hashShortStr(codeText)}`,
          kind,
          title: kind === 'svg' ? 'SVG 片段预览' : (kind === 'markdown' ? 'Markdown 片段预览' : 'HTML 片段预览'),
          subtitle: '对话内代码实时渲染',
          inlineContent: codeText,
        });
      };
      wrap.appendChild(btn);
    });
    // Decorate local & file:// links with crisp file-type icons & built-in preview/code viewer; open external links in new tab
    root.querySelectorAll('a[href]').forEach((a) => {
      const href = (a.getAttribute('href') || '').trim();
      if (!href || href.startsWith('#') || href.toLowerCase().startsWith('javascript:')) return;
      const fileInfo = parseFileLinkHref(href, effectiveBaseDir);
      if (fileInfo) {
        a.classList.add('file-link-chip');
        a.dataset.filePath = fileInfo.path;
        const rawAssetUrl = toLocalRawUrl(fileInfo.path);
        if (rawAssetUrl) a.setAttribute('href', rawAssetUrl);
        if (fileInfo.lineStart) a.dataset.lineStart = String(fileInfo.lineStart);
        if (fileInfo.lineEnd) a.dataset.lineEnd = String(fileInfo.lineEnd);
        a.removeAttribute('target');
        const tipLine = fileInfo.lineStart
          ? (fileInfo.lineEnd > fileInfo.lineStart ? `:${fileInfo.lineStart}-${fileInfo.lineEnd}` : `:${fileInfo.lineStart}`)
          : '';
        const pvKind = detectPreviewKind(fileInfo.path, false);
        a.title = pvKind === 'download'
          ? `点击下载或右键操作：${fileInfo.path}`
          : (pvKind
            ? `点击在右侧栏预览，右键可下载：${fileInfo.path}`
            : `点击在右侧工作区查看代码，右键可下载：${fileInfo.path}${tipLine}`);
        if (!a.querySelector('.fl-ico')) {
          const label = a.textContent || fileInfo.path.split('/').pop() || 'file';
          a.innerHTML = `${getFileIconHtml(fileInfo.path)}<span class="fl-name">${escHtml(label)}</span>`;
        }
        return;
      }
      a.setAttribute('target', '_blank');
      a.setAttribute('rel', 'noopener noreferrer');
    });
  }

  function shortPath(p) {
    if (!p) return '~/';
    const home = getHomeDir().replace(/\/+$/, '');
    let clean = String(p);
    if (home && home.startsWith('/') && (clean === home || clean.startsWith(home + '/'))) {
      clean = '~' + clean.slice(home.length);
    }
    const parts = clean.split('/').filter(Boolean);
    return parts.length <= 2 ? clean : '…/' + parts.slice(-1)[0];
  }

  const recentToastKeys = new Map();

  function toast(msg, opts = {}) {
    const dedupKey = opts.dedupKey || `txt:${msg}`;
    const dedupWindowMs = opts.dedupKey ? 6000 : 2000;
    const now = Date.now();
    const prevTs = recentToastKeys.get(dedupKey) || 0;
    if (now - prevTs < dedupWindowMs) return;
    recentToastKeys.set(dedupKey, now);
    if (recentToastKeys.size > 40) {
      for (const [k, ts] of recentToastKeys) {
        if (now - ts > 15000) recentToastKeys.delete(k);
      }
    }

    const stack = $('toast-stack');
    const el = document.createElement('div');
    const clickable = typeof opts.onClick === 'function';
    el.className = 'toast' + (clickable ? ' clickable' : '');
    if (clickable) {
      el.innerHTML = `<span style="flex:1;min-width:0;">${escHtml(msg)}</span><span class="toast-arrow">↗</span>`;
      el.title = opts.title || '点击跳转到对应对话';
    } else {
      el.textContent = msg;
    }
    stack.appendChild(el);
    const dur = opts.duration || (clickable ? 5600 : 3600);
    let timer = setTimeout(() => el.remove(), dur);
    if (clickable) {
      el.onmouseenter = () => clearTimeout(timer);
      el.onmouseleave = () => { timer = setTimeout(() => el.remove(), 2200); };
      el.onclick = () => {
        clearTimeout(timer);
        el.remove();
        opts.onClick();
      };
    }
  }

  // ----- Lightweight Batched Client Action & Error Telemetry -----
  const _clientLogQueue = [];
  let _clientLogTimer = null;

  function flushClientLogs(useBeacon = false) {
    if (_clientLogTimer) {
      clearTimeout(_clientLogTimer);
      _clientLogTimer = null;
    }
    if (!_clientLogQueue.length) return;
    const batch = _clientLogQueue.splice(0, 40);
    const payload = JSON.stringify({ events: batch });
    if (useBeacon && navigator.sendBeacon) {
      try {
        const blob = new Blob([payload], { type: 'application/json' });
        navigator.sendBeacon('/api/client-logs', blob);
        return;
      } catch {}
    }
    fetch('/api/client-logs', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: payload,
      keepalive: true,
    }).catch(() => {});
  }

  function logClientEvent(event, detail = {}, level = 'info') {
    try {
      const convId = (detail && detail.conv_id) || (state.activeConvId && state.activeConvId !== DRAFT_CONV_ID ? state.activeConvId : '');
      _clientLogQueue.push({
        event: String(event || 'ui.event'),
        level: String(level || 'info'),
        conv_id: convId,
        detail: { ...detail, client_ts: Date.now() },
      });
      if (_clientLogQueue.length > 80) _clientLogQueue.splice(0, _clientLogQueue.length - 80);
      if (level === 'error' || _clientLogQueue.length >= 20) {
        flushClientLogs(false);
      } else if (!_clientLogTimer) {
        _clientLogTimer = setTimeout(() => flushClientLogs(false), 3500);
      }
    } catch {}
  }

  async function api(url, opts = {}) {
    const t0 = performance.now();
    const method = (opts.method || 'GET').toUpperCase();
    let res;
    try {
      res = await fetch(url, {
        headers: { 'Content-Type': 'application/json', ...(opts.headers || {}) },
        ...opts,
      });
    } catch (netErr) {
      if (!String(url).startsWith('/api/client-logs')) {
        logClientEvent('ui.api_network_error', { method, url: String(url).split('?')[0], error: netErr?.message || 'NetworkError', ms: Math.round(performance.now() - t0) }, 'error');
      }
      throw netErr;
    }
    if (res.status === 401) {
      window.location.replace('/login');
      throw new Error('Unauthorized');
    }
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      const errMsg = data.error || `HTTP ${res.status}`;
      if (!String(url).startsWith('/api/client-logs')) {
        logClientEvent('ui.api_error', { method, url: String(url).split('?')[0], status: res.status, error: errMsg, ms: Math.round(performance.now() - t0) }, res.status >= 500 ? 'error' : 'warn');
      }
      throw new Error(errMsg);
    }
    return data;
  }

  function getHomeDir() {
    return (state.homeDir && state.homeDir !== '~') ? state.homeDir : '~';
  }

  function getCodeDir() {
    return (state.defaultCodeDir && state.defaultCodeDir !== '~/Code') ? state.defaultCodeDir : getHomeDir();
  }

  function isGenericHomePath(p) {
    const clean = String(p || '').trim().replace(/\/+$/, '');
    if (!clean || clean === '~' || clean === '/') return true;
    const h = getHomeDir().replace(/\/+$/, '');
    const c = getCodeDir().replace(/\/+$/, '');
    return clean === h || clean === c || clean === `${h}/Code`;
  }

  function makeFreshDraft(defaultCwd = '', preset = {}) {
    const effCwd = defaultCwd || getHomeDir();
    const pname = preset.projectName !== undefined ? preset.projectName : '';
    const pid = preset.projectId !== undefined ? preset.projectId : '';
    const pref = preset.projectPrefix !== undefined ? preset.projectPrefix : '';
    return {
      id: DRAFT_CONV_ID,
      is_draft: true,
      is_main: false,
      title: pref ? `[${pref}] New Session` : 'New Session',
      cli_type: preset.cliType || (state.cliOrder && state.cliOrder[0]) || 'agy',
      model_id: 'gemini-4-neon',
      thought_level: 'high',
      permission_mode: state.settings.defaultPermissionMode || 'auto',
      purpose: '开发实现',
      project_prefix: pref,
      project_name: pname,
      project_id: pid,
      cwd: effCwd,
      work_in_new_worktree: null, // null = follow worktreeConfig.auto_create
      pinned: false,
      status: 'idle',
      unread: false,
      usage: {},
    };
  }

  function resolveConvProjectName(c) {
    if (!c) return '';
    const explicit = (c.project_name || '').trim();
    if (explicit) return explicit;
    const rawCwd = (c.cwd || '').trim().replace(/\/+$/, '');
    if (rawCwd && !isGenericHomePath(rawCwd)) {
      const hit = (state.projects || []).find((p) => {
        const pp = (p.path || '').replace(/\/+$/, '');
        return pp && !isGenericHomePath(pp) && (rawCwd === pp || rawCwd.startsWith(pp + '/'));
      });
      if (hit) return hit.name;
      if (c.git_is_worktree && c.git_repo) return c.git_repo;
      const bn = lastDirName(rawCwd);
      if (bn && bn !== '~' && bn !== 'Code') return bn;
    }
    return '';
  }

  function getSelectableProjects() {
    const out = [];
    const seen = new Set();
    (state.projects || []).forEach((p) => {
      const nm = (p.name || '').trim();
      if (!nm || nm === 'Workspace (~)' || nm === 'Code') return;
      const key = nm.toLowerCase();
      if (seen.has(key)) return;
      seen.add(key);
      out.push(p);
    });
    return out;
  }

  // ===== RICH INLINE QUOTE COMPOSER (contenteditable with atomic inline quote chips at exact caret) =====
  const editorSavedRanges = new WeakMap();

  function saveEditorSelection(editorEl) {
    if (!editorEl) return;
    const sel = window.getSelection();
    if (!sel || sel.rangeCount === 0) return;
    const r = sel.getRangeAt(0);
    if (editorEl.contains(r.commonAncestorContainer)) {
      editorSavedRanges.set(editorEl, r.cloneRange());
    }
  }

  function normalizeEditorEmpty(editorEl) {
    if (!editorEl) return;
    const hasChip = Boolean(editorEl.querySelector('.inline-quote-chip'));
    const plain = (editorEl.textContent || '').replace(/\u200B/g, '');
    if (!hasChip && plain === '') {
      editorEl.innerHTML = '';
    }
  }

  function makeQuoteChipEl(quoteText, editorEl) {
    const clean = String(quoteText || '').trim();
    const compact = clean.replace(/\s+/g, ' ');
    const preview = compact.length > 34 ? compact.slice(0, 34) + '…' : compact;
    const chip = document.createElement('span');
    chip.className = 'inline-quote-chip';
    chip.setAttribute('contenteditable', 'false');
    chip.dataset.quote = clean;
    chip.dataset.tooltip = clean.length > 220 ? clean.slice(0, 220) + '…' : clean;
    chip.innerHTML = `<span class="iq-mark">“</span><span class="iq-text">${escHtml(preview)}</span><button type="button" class="iq-remove" tabindex="-1" title="移除引用">×</button>`;
    const rm = chip.querySelector('.iq-remove');
    rm.onmousedown = (e) => e.preventDefault();
    rm.onclick = (e) => {
      e.preventDefault();
      e.stopPropagation();
      hideArkTooltip();
      chip.remove();
      normalizeEditorEmpty(editorEl);
      editorEl.dispatchEvent(new Event('input', { bubbles: true }));
      editorEl.focus();
    };
    return chip;
  }

  function insertQuoteIntoEditor(editorEl, quoteText) {
    const clean = String(quoteText || '').trim();
    if (!editorEl || !clean) return;
    editorEl.focus();
    const sel = window.getSelection();
    let range = editorSavedRanges.get(editorEl);
    if (!range || !editorEl.contains(range.commonAncestorContainer)) {
      range = document.createRange();
      range.selectNodeContents(editorEl);
      range.collapse(false);
    }
    range.deleteContents();
    const chip = makeQuoteChipEl(clean, editorEl);
    const spacer = document.createTextNode(' ');
    range.insertNode(spacer);
    range.insertNode(chip);
    const afterRange = document.createRange();
    afterRange.setStartAfter(spacer);
    afterRange.collapse(true);
    sel.removeAllRanges();
    sel.addRange(afterRange);
    editorSavedRanges.set(editorEl, afterRange.cloneRange());
    editorEl.dispatchEvent(new Event('input', { bubbles: true }));
    scrollEditorCaretIntoView(editorEl);
  }

  function isCaretAtEditorEnd(editorEl, range) {
    if (!editorEl || !range || !editorEl.contains(range.endContainer)) return true;
    try {
      const tail = document.createRange();
      tail.setStart(range.endContainer, range.endOffset);
      tail.setEnd(editorEl, editorEl.childNodes.length);
      const frag = tail.cloneContents();
      if ((frag.textContent || '').replace(/\u200B/g, '').length > 0) return false;
      for (const el of frag.querySelectorAll('*')) {
        if (el.tagName !== 'BR') return false;
      }
      return true;
    } catch {
      return false;
    }
  }

  function scrollEditorCaretIntoView(editorEl) {
    if (!editorEl) return;
    const doScroll = () => {
      if (editorEl.scrollHeight <= editorEl.clientHeight) return;
      const sel = window.getSelection();
      const range = (sel && sel.rangeCount > 0 && editorEl.contains(sel.anchorNode))
        ? sel.getRangeAt(0)
        : null;
      if (!range || isCaretAtEditorEnd(editorEl, range)) {
        editorEl.scrollTop = editorEl.scrollHeight;
        return;
      }
      let rect = range.getClientRects()[0] || range.getBoundingClientRect();
      if (!rect || (rect.width === 0 && rect.height === 0)) {
        const marker = document.createElement('span');
        marker.textContent = '\u200B';
        const clone = range.cloneRange();
        clone.collapse(false);
        clone.insertNode(marker);
        rect = marker.getBoundingClientRect();
        marker.remove();
        editorEl.normalize();
      }
      if (!rect || (rect.width === 0 && rect.height === 0)) {
        editorEl.scrollTop = editorEl.scrollHeight;
        return;
      }
      const edRect = editorEl.getBoundingClientRect();
      const pad = 10;
      if (rect.bottom > edRect.bottom - pad) {
        editorEl.scrollTop += (rect.bottom - edRect.bottom) + pad + 4;
      } else if (rect.top < edRect.top + pad) {
        editorEl.scrollTop -= (edRect.top - rect.top) + pad;
      }
    };
    doScroll();
    requestAnimationFrame(doScroll);
  }

  function insertPlainTextAtCaret(editorEl, text) {
    if (!editorEl || !text) return;
    const sel = window.getSelection();
    if (!sel || sel.rangeCount === 0 || !editorEl.contains(sel.anchorNode)) {
      editorEl.appendChild(document.createTextNode(text));
      return;
    }
    const range = sel.getRangeAt(0);
    range.deleteContents();
    const tn = document.createTextNode(text);
    range.insertNode(tn);
    const after = document.createRange();
    after.setStartAfter(tn);
    after.collapse(true);
    sel.removeAllRanges();
    sel.addRange(after);
    editorSavedRanges.set(editorEl, after.cloneRange());
  }

  function captureEditorSegments(editorEl) {
    if (!editorEl) return [];
    const segs = [];
    const pushText = (t) => {
      if (!t) return;
      if (segs.length && segs[segs.length - 1].type === 'text') segs[segs.length - 1].text += t;
      else segs.push({ type: 'text', text: t });
    };
    const walk = (node) => {
      if (node.nodeType === Node.TEXT_NODE) {
        pushText((node.nodeValue || '').replace(/\u200B/g, ''));
      } else if (node.nodeType === Node.ELEMENT_NODE) {
        if (node.classList.contains('inline-quote-chip')) {
          segs.push({ type: 'quote', text: node.dataset.quote || '' });
        } else if (node.classList.contains('inline-mention-chip')) {
          try {
            segs.push({ type: 'mention', info: JSON.parse(node.dataset.mention || '{}') });
          } catch {}
        } else if (node.tagName === 'BR') {
          if (node.dataset && node.dataset.tail === '1') return;
          pushText('\n');
        } else {
          const isBlock = node.tagName === 'DIV' || node.tagName === 'P';
          if (isBlock && segs.length > 0) {
            const last = segs[segs.length - 1];
            if (!(last.type === 'text' && last.text.endsWith('\n'))) pushText('\n');
          }
          node.childNodes.forEach(walk);
        }
      }
    };
    editorEl.childNodes.forEach(walk);
    if (segs.length === 1 && segs[0].type === 'text' && !segs[0].text.trim()) return [];
    return segs;
  }

  function restoreEditorSegments(editorEl, segments) {
    if (!editorEl) return;
    editorEl.innerHTML = '';
    editorSavedRanges.delete(editorEl);
    if (!segments) return;
    if (typeof segments === 'string') {
      if (segments) editorEl.appendChild(document.createTextNode(segments));
      return;
    }
    if (!Array.isArray(segments) || segments.length === 0) return;
    segments.forEach((s) => {
      if (s.type === 'quote' && s.text) {
        editorEl.appendChild(makeQuoteChipEl(s.text, editorEl));
      } else if (s.type === 'mention' && s.info) {
        editorEl.appendChild(makeInlineMentionChip(s.info, editorEl));
      } else if (s.type === 'text' && s.text) {
        editorEl.appendChild(document.createTextNode(s.text));
      }
    });
    normalizeEditorEmpty(editorEl);
  }

  function serializeComposerPayload(editorEl) {
    const segs = captureEditorSegments(editorEl);
    const mentions = [];
    const text = segs
      .map((s) => {
        if (s.type === 'quote') return `[引用: 「${s.text}」]`;
        if (s.type === 'mention' && s.info) {
          mentions.push(s.info);
          return `@${s.info.label || s.info.rel || ''}`;
        }
        return s.text || '';
      })
      .join('')
      .trim();
    return { text, mentions };
  }

  function serializeEditorPrompt(editorEl) {
    return serializeComposerPayload(editorEl).text;
  }

  function clearEditor(editorEl) {
    if (!editorEl) return;
    editorEl.innerHTML = '';
    editorSavedRanges.delete(editorEl);
  }

  function setEditorPlainText(editorEl, text) {
    if (!editorEl) return;
    editorEl.innerHTML = '';
    editorSavedRanges.delete(editorEl);
    if (text) {
      editorEl.appendChild(document.createTextNode(text));
      const r = document.createRange();
      r.selectNodeContents(editorEl);
      r.collapse(false);
      editorSavedRanges.set(editorEl, r);
    }
  }

  function bindRichEditor(editorEl, { onSend, onInput, onPasteFiles, onKeyDownIntercept }) {
    if (!editorEl) return;
    editorEl.addEventListener('input', () => {
      normalizeEditorEmpty(editorEl);
      saveEditorSelection(editorEl);
      if (onInput) onInput();
    });
    editorEl.addEventListener('keyup', () => saveEditorSelection(editorEl));
    editorEl.addEventListener('mouseup', () => saveEditorSelection(editorEl));
    editorEl.addEventListener('blur', () => saveEditorSelection(editorEl));
    editorEl.addEventListener('paste', (e) => {
      const cd = e.clipboardData || window.clipboardData;
      const files = [];
      if (cd && cd.items) {
        for (const it of cd.items) {
          if (it.kind === 'file') {
            const f = it.getAsFile();
            if (f) files.push(f);
          }
        }
      } else if (cd && cd.files && cd.files.length) {
        for (const f of cd.files) files.push(f);
      }
      if (files.length && onPasteFiles) {
        e.preventDefault();
        onPasteFiles(files);
        return;
      }
      e.preventDefault();
      const plain = cd?.getData('text/plain') || '';
      if (plain) {
        insertPlainTextAtCaret(editorEl, plain);
        editorEl.dispatchEvent(new Event('input', { bubbles: true }));
        scrollEditorCaretIntoView(editorEl);
      }
    });
    editorEl.addEventListener('keydown', (e) => {
      if (onKeyDownIntercept && onKeyDownIntercept(e)) return;
      const isImeEnter = Boolean(e.isComposing || e.keyCode === 229);
      const isMobileTouch = isMobileTouchInput();
      const isCmdEnter = state.settings.sendKey === 'cmd_enter' || isMobileTouch;
      const shouldSend = isCmdEnter
        ? (e.key === 'Enter' && (e.metaKey || e.ctrlKey) && !isImeEnter)
        : (e.key === 'Enter' && !e.shiftKey && !isImeEnter);
      if (shouldSend) {
        e.preventDefault();
        if (onSend) onSend();
      } else if (e.key === 'Enter' && !isImeEnter) {
        e.preventDefault();
        insertPlainTextAtCaret(editorEl, '\n');
        const sel = window.getSelection();
        if (sel && sel.rangeCount > 0) {
          const r = sel.getRangeAt(0);
          if (isCaretAtEditorEnd(editorEl, r)) {
            const last = editorEl.lastChild;
            if (!(last && last.nodeType === Node.ELEMENT_NODE && last.tagName === 'BR' && last.dataset.tail === '1')) {
              const br = document.createElement('br');
              br.dataset.tail = '1';
              editorEl.appendChild(br);
              const keep = document.createRange();
              keep.setStartBefore(br);
              keep.collapse(true);
              sel.removeAllRanges();
              sel.addRange(keep);
              editorSavedRanges.set(editorEl, keep.cloneRange());
            }
          }
        }
        editorEl.dispatchEvent(new Event('input', { bubbles: true }));
        scrollEditorCaretIntoView(editorEl);
      }
    });
  }

  document.addEventListener('selectionchange', () => {
    const ae = document.activeElement;
    if (ae && ae.classList && ae.classList.contains('prompt-editor')) {
      saveEditorSelection(ae);
    }
  });

  function saveCurrentInputDraft() {
    const input = $('prompt-input');
    if (!input || !state.activeConvId) return;
    const segs = captureEditorSegments(input);
    if (segs.length) state.draftInputs[state.activeConvId] = segs;
    else delete state.draftInputs[state.activeConvId];
  }

  function autoResizePromptInput() {
    normalizeEditorEmpty($('prompt-input'));
  }

  function restoreInputDraft(convId) {
    const input = $('prompt-input');
    if (!input) return;
    restoreEditorSegments(input, state.draftInputs[convId] || []);
  }

  function getActiveConv() {
    if (state.activeConvId === DRAFT_CONV_ID && state.draftSession) {
      return state.draftSession;
    }
    return state.conversations.find((c) => c.id === state.activeConvId) || state.conversations.find((c) => c.is_main) || null;
  }

  function parseRemoteCliId(cliType) {
    const raw = String(cliType || '');
    const m = raw.match(/^w:([^:]+):(.+)$/);
    if (!m) return null;
    return { nodeId: m[1], baseCli: m[2] };
  }

  function resolveCliBrandMeta(cliType) {
    const prof = (state.cliProfiles && state.cliProfiles[cliType]) || null;
    const parsed = parseRemoteCliId(cliType);
    const baseCli = ((prof && prof.base_cli) || (parsed && parsed.baseCli) || String(cliType || 'agy')).toLowerCase();
    let family = (prof && prof.brand_family) ? String(prof.brand_family).toLowerCase() : '';
    if (!family) {
      if (baseCli.startsWith('agy') || baseCli.startsWith('gemini')) family = 'agy';
      else if (baseCli.startsWith('codex') || baseCli.startsWith('openai')) family = 'codex';
      else if (baseCli.startsWith('claude')) family = 'claude';
      else family = 'custom';
    }
    let isOfficial = (prof && prof.is_official !== undefined) ? Boolean(prof.is_official) : null;
    if (isOfficial === null) {
      isOfficial = (baseCli === 'agy' || baseCli === 'codex' || baseCli === 'claude');
    }
    return { prof, parsed, baseCli, family, isOfficial };
  }

  function renderMonoSvgForFamily(family, color) {
    const fill = escHtml(color || 'currentColor');
    if (family === 'codex') {
      return `<svg class="cli-svg-logo cli-mono-svg" width="16" height="16" viewBox="0 0 24 24" fill="${fill}"><path d="${OPENAI_PATH}"/></svg>`;
    }
    if (family === 'claude') {
      return `<svg class="cli-svg-logo cli-mono-svg" width="16" height="16" viewBox="0 0 24 24" fill="${fill}"><path d="${CLAUDE_PATH}"/></svg>`;
    }
    if (family === 'agy') {
      return `<svg class="cli-svg-logo cli-mono-svg" width="16" height="16" viewBox="0 0 192 192" fill="${fill}"><path d="${GEMINI_PATH}"/></svg>`;
    }
    return `<svg class="cli-svg-logo cli-mono-svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="${fill}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="4" width="19" height="16" rx="3.5"/><polyline points="7.5 10 10.5 12.5 7.5 15"/><line x1="13" y1="15" x2="16.5" y2="15"/></svg>`;
  }

  function renderBaseCliLogo(cliType) {
    const { baseCli, family, isOfficial } = resolveCliBrandMeta(cliType);
    const ov = (state.cliLogoOverrides && (state.cliLogoOverrides[cliType] || state.cliLogoOverrides[baseCli])) || null;
    const isMono = Boolean(ov && ov.monochrome);
    const monoColor = (ov && ov.monoColor) || 'currentColor';

    // 1. User-uploaded custom image (with optional single-color monochrome mask)
    if (ov && ov.customImageUrl) {
      const safeUrl = escHtml(ov.customImageUrl);
      if (isMono) {
        return `<span class="cli-mono-mask" style="--cli-mask-url:url('${safeUrl}');--cli-mono-color:${escHtml(monoColor)};" aria-hidden="true"></span>`;
      }
      return `<img class="cli-svg-logo cli-custom-img" src="${safeUrl}" width="16" height="16" alt="${escHtml(baseCli)}" />`;
    }

    // 2. Monochrome single-color mode on official HD vector mark
    if (isMono) {
      return renderMonoSvgForFamily(family, monoColor);
    }

    // 3. Built-in Official HD logos vs Sapphire-Blue Non-Official logos
    if (family === 'agy') {
      return isOfficial ? CLI_LOGOS['agy'] : CLI_LOGOS['agy-ark'];
    }
    if (family === 'codex') {
      return isOfficial ? CLI_LOGOS['codex'] : CLI_LOGOS['codex-ark'];
    }
    if (family === 'claude') {
      return isOfficial ? CLI_LOGOS['claude'] : CLI_LOGOS['claude-unofficial'];
    }
    return CLI_LOGOS[baseCli] || CLI_LOGOS['custom'];
  }

  function cliLogoHtml(cliType, isMain = false) {
    if (isMain) return CLI_LOGOS.dot;
    const { prof, parsed } = resolveCliBrandMeta(cliType);
    const baseLogo = renderBaseCliLogo(cliType);
    if (parsed || (prof && prof.is_remote)) {
      const nodeLabel = (prof && prof.node_name) || (parsed && parsed.nodeId) || 'Worker';
      const online = prof ? Boolean(prof.node_online) : false;
      return `<span class="cli-logo-wrap is-remote${online ? ' is-online' : ' is-offline'}" title="Remote Worker: ${escHtml(nodeLabel)}">${baseLogo}<span class="cli-node-corner" aria-hidden="true">${REMOTE_NODE_BADGE_SVG}</span></span>`;
    }
    return baseLogo;
  }

  function purposeColor(purpose) {
    const found = state.defaultPurposes.find((p) => p.id === purpose);
    return found ? found.color : '#a8c7fa';
  }

  function splitTitlePrefix(title, prefix) {
    const raw = title || '';
    const m = raw.match(/^\[([^\]]+)\]\s*(.*)$/);
    if (m) return { prefix: m[1], rest: m[2] || raw };
    return { prefix: prefix || '', rest: raw };
  }

  // ===== SIDEBAR RENDER =====
  function renderCliFilterStrip() {
    const strip = $('cli-filter-strip');
    const stats = state.fleetStats || { total: 0, running: 0, byCli: {} };
    const totalClis = (state.cliOrder || []).length || 4;
    const items = [
      {
        id: 'all',
        label: 'All',
        nodeTag: '',
        isRemote: false,
        nodeOnline: true,
        logo: `<span style="font-size:12px;font-weight:700;color:var(--text-strong);">${totalClis}×</span>`,
        total: stats.total || 0,
        running: stats.running || 0,
      },
      ...state.cliOrder.map((cid) => {
        const prof = state.cliProfiles[cid] || { short: cid };
        const st = (stats.byCli && stats.byCli[cid]) || { total: 0, running: 0 };
        const isRemote = Boolean(prof.is_remote || parseRemoteCliId(cid));
        return {
          id: cid,
          label: prof.short || cid,
          nodeTag: isRemote ? (prof.node_short || 'Worker') : '',
          nodeName: prof.node_name || '',
          isRemote,
          nodeOnline: isRemote ? Boolean(prof.node_online) : true,
          logo: cliLogoHtml(cid),
          total: st.total,
          running: st.running,
        };
      }),
    ];
    strip.innerHTML = '';
    items.forEach((it) => {
      const btn = document.createElement('button');
      btn.className = 'cli-pill-btn'
        + (state.selectedCliFilter === it.id ? ' active' : '')
        + (it.isRemote ? ' is-remote-cli' : '')
        + (it.isRemote && !it.nodeOnline ? ' is-remote-offline' : '');
      if (it.id === 'all') {
        btn.title = `查看全部 ${totalClis} 个 CLI（本机 + 远端 Worker）`;
      } else if (it.isRemote) {
        btn.title = `[远端 Worker · ${it.nodeName || it.nodeTag}] ${it.label}（${it.nodeOnline ? '在线，可直接派活' : '当前离线'}）`;
      } else {
        btn.title = `[Local Worker] ${it.label}`;
      }
      const statusDot = it.running > 0
        ? '<span class="cli-pill-running" title="有运行中会话"></span>'
        : (it.isRemote ? `<span class="cli-pill-node-dot ${it.nodeOnline ? 'online' : 'offline'}" title="${it.nodeOnline ? 'Worker 在线' : 'Worker 离线'}"></span>` : '');
      const labelHtml = it.isRemote
        ? `<span class="cli-pill-label-remote">${escHtml(it.label)}<em class="cli-pill-node-tag">${escHtml(it.nodeTag)}</em></span>`
        : `<span>${escHtml(it.label)}</span>`;
      btn.innerHTML = `
        ${statusDot}
        ${it.logo}
        ${labelHtml}
        <span class="cli-pill-count">${it.running > 0 ? `${it.running}/${it.total}` : it.total}</span>
      `;
      btn.onclick = () => {
        state.selectedCliFilter = it.id;
        renderSidebar();
      };
      strip.appendChild(btn);
    });
  }

  function renderMainAgentCard() {
    const main = state.conversations.find((c) => c.is_main);
    const card = $('main-agent-card');
    card.classList.toggle('active', Boolean(main && state.activeConvId === main.id));
    const newBtn = $('btn-new-dispatch');
    if (newBtn) newBtn.classList.toggle('active', state.activeConvId === DRAFT_CONV_ID);
    const compactNewBtn = $('btn-compact-new-session');
    if (compactNewBtn) compactNewBtn.classList.toggle('active', state.activeConvId === DRAFT_CONV_ID);
    const ind = $('main-agent-indicator');
    if (!main) return;
    if (main.status === 'running') {
      ind.innerHTML = '<span class="agy-dots-running"><i></i><i></i><i></i><i></i></span>';
    } else if (main.unread && state.activeConvId !== main.id) {
      ind.innerHTML = '<span class="unread-dot" title="主 Agent 有新消息"></span>';
    } else {
      ind.innerHTML = '<span class="status-dot running" title="Miko 在线"></span>';
    }
  }

  const INACTIVE_SECONDS = 3 * 24 * 3600; // 3 days without activity -> archive

  function isRunningStatus(status) {
    return status === 'running' || status === 'queued' || status === 'needs_approval';
  }

  function isWaitingStatus(status) {
    return status === 'waiting';
  }

  function isTopActiveStatus(status) {
    return isRunningStatus(status) || isWaitingStatus(status);
  }

  function isManuallyArchived(c) {
    return Boolean(c && !c.is_main && c.archived);
  }

  function isStaleInactive(c) {
    if (!c || c.is_main || c.archived) return false;
    if (c.pinned || isTopActiveStatus(c.status)) return false;
    const ts = Number(c.updated_at || c.created_at || 0);
    if (!ts) return false;
    return (Date.now() / 1000 - ts) >= INACTIVE_SECONDS;
  }

  function isInactiveSession(c) {
    return isManuallyArchived(c) || isStaleInactive(c);
  }

  function closeConvContextMenu() {
    const menu = $('conv-ctx-menu');
    if (menu) {
      menu.classList.add('hidden');
      menu.innerHTML = '';
    }
    if (state.ctxMenuConvId) {
      state.ctxMenuConvId = null;
      document.querySelectorAll('.conv-item.menu-open').forEach((n) => n.classList.remove('menu-open'));
    }
  }

  function startInlineRename(convId) {
    closeConvContextMenu();
    state.editingConvId = convId;
    renderSidebar({ force: true });
  }

  function openConvContextMenu(conv, anchorEl) {
    const menu = $('conv-ctx-menu');
    if (!menu || !conv || conv.is_main) return;
    if (state.ctxMenuConvId === conv.id && !menu.classList.contains('hidden')) {
      closeConvContextMenu();
      return;
    }
    closeConvContextMenu();
    state.ctxMenuConvId = conv.id;
    const rowEl = anchorEl.closest('.conv-item');
    if (rowEl) rowEl.classList.add('menu-open');

    const isPinned = Boolean(conv.pinned);
    const isUnread = Boolean(conv.unread);
    const isArchived = Boolean(conv.archived);

    menu.innerHTML = `
      <button type="button" class="ctx-item" data-act="rename">
        ${ICONS.rename}
        <span class="ctx-label">重命名</span>
      </button>
      <button type="button" class="ctx-item" data-act="pin">
        ${isPinned ? ICONS.unpin : ICONS.pin}
        <span class="ctx-label">${isPinned ? '取消置顶' : '置顶'}</span>
      </button>
      <button type="button" class="ctx-item" data-act="unread">
        ${ICONS.unread}
        <span class="ctx-label">${isUnread ? '标为已读' : '标为未读'}</span>
      </button>
      <div class="ctx-divider"></div>
      <div class="ctx-sub-wrap" id="ctx-copy-wrap">
        <button type="button" class="ctx-item" data-act="copy-toggle">
          ${ICONS.copy}
          <span class="ctx-label">复制</span>
          ${ICONS.chevMenu}
        </button>
        <div class="ctx-submenu">
          <button type="button" class="ctx-item" data-act="copy-title">
            <span class="ctx-label">复制标题</span>
          </button>
          ${conv.cwd ? `<button type="button" class="ctx-item" data-act="copy-cwd"><span class="ctx-label">复制目录路径</span></button>` : ''}
          <button type="button" class="ctx-item" data-act="copy-id">
            <span class="ctx-label">复制会话 ID</span>
          </button>
        </div>
      </div>
      <div class="ctx-divider"></div>
      <button type="button" class="ctx-item" data-act="archive">
        ${isArchived ? ICONS.unarchive : ICONS.archive}
        <span class="ctx-label">${isArchived ? '取消归档' : '归档'}</span>
      </button>
      <button type="button" class="ctx-item danger" data-act="delete">
        ${ICONS.trash}
        <span class="ctx-label">删除</span>
      </button>
    `;

    menu.classList.remove('hidden');
    const r = anchorEl.getBoundingClientRect();
    const mw = menu.offsetWidth || 200;
    const mh = menu.offsetHeight || 260;
    let left = r.right - 22;
    if (left + mw > window.innerWidth - 10) left = Math.max(10, window.innerWidth - mw - 10);
    let top = r.bottom + 6;
    if (top + mh > window.innerHeight - 10) top = Math.max(10, r.top - mh - 6);
    menu.style.left = `${Math.round(left)}px`;
    menu.style.top = `${Math.round(top)}px`;

    const copyWrap = menu.querySelector('#ctx-copy-wrap');
    if (copyWrap && (left + mw + 178 > window.innerWidth)) {
      copyWrap.classList.add('flip-left');
    }

    menu.onclick = async (ev) => {
      ev.stopPropagation();
      const btn = ev.target.closest('.ctx-item');
      if (!btn) return;
      const act = btn.dataset.act;
      if (act === 'copy-toggle') {
        copyWrap?.classList.toggle('open');
        return;
      }
      if (act === 'rename') {
        startInlineRename(conv.id);
        return;
      }
      if (act === 'pin') {
        closeConvContextMenu();
        await patchConversation(conv.id, { pinned: !isPinned });
        return;
      }
      if (act === 'unread') {
        closeConvContextMenu();
        await patchConversation(conv.id, { unread: !isUnread });
        return;
      }
      if (act === 'copy-title') {
        closeConvContextMenu();
        if (await copyText(conv.title || '')) toast('已复制会话标题');
        return;
      }
      if (act === 'copy-cwd') {
        closeConvContextMenu();
        if (await copyText(conv.cwd || '')) toast('已复制目录路径');
        return;
      }
      if (act === 'copy-id') {
        closeConvContextMenu();
        if (await copyText(conv.external_session_id || conv.id || '')) toast('已复制会话 ID');
        return;
      }
      if (act === 'archive') {
        closeConvContextMenu();
        await patchConversation(conv.id, { archived: !isArchived });
        return;
      }
      if (act === 'delete') {
        closeConvContextMenu();
        await deleteConversation(conv.id);
      }
    };
  }

  function lastDirName(p) {
    if (!p) return '~';
    const clean = String(p).replace(/\/+$/, '');
    const home = getHomeDir().replace(/\/+$/, '');
    if (!clean || clean === home || clean === '~') return '~';
    const segs = clean.split('/').filter(Boolean);
    return segs.length ? segs[segs.length - 1] : '~';
  }

  function makeSessionEl(c, opts = {}) {
    const el = document.createElement('div');
    const isRunning = isRunningStatus(c.status);
    const isMenuOpen = state.ctxMenuConvId === c.id;
    const isEditing = state.editingConvId === c.id;
    el.className = 'conv-item' + (c.id === state.activeConvId ? ' active' : '') + (isRunning ? ' is-running' : '') + (c.pinned ? ' is-pinned' : '') + (isMenuOpen ? ' menu-open' : '');
    el.dataset.convId = c.id;

    if (opts.draggablePinned && !isEditing) {
      el.draggable = true;
      el.addEventListener('dragstart', (e) => {
        state.dragPinnedId = c.id;
        el.classList.add('is-dragging');
        if (e.dataTransfer) {
          e.dataTransfer.effectAllowed = 'move';
          e.dataTransfer.setData('text/plain', c.id);
        }
      });
      el.addEventListener('dragover', (e) => {
        if (!state.dragPinnedId || state.dragPinnedId === c.id) return;
        e.preventDefault();
        if (e.dataTransfer) e.dataTransfer.dropEffect = 'move';
        const rect = el.getBoundingClientRect();
        const after = (e.clientY - rect.top) > rect.height / 2;
        el.classList.toggle('drop-before', !after);
        el.classList.toggle('drop-after', after);
      });
      el.addEventListener('dragleave', () => {
        el.classList.remove('drop-before', 'drop-after');
      });
      el.addEventListener('drop', (e) => {
        e.preventDefault();
        const fromId = state.dragPinnedId || e.dataTransfer?.getData('text/plain');
        const rect = el.getBoundingClientRect();
        const after = (e.clientY - rect.top) > rect.height / 2;
        el.classList.remove('drop-before', 'drop-after');
        if (!fromId || fromId === c.id) return;
        reorderPinnedSessions(fromId, c.id, after);
      });
      el.addEventListener('dragend', () => {
        state.dragPinnedId = null;
        document.querySelectorAll('#pinned-list .conv-item').forEach((n) => {
          n.classList.remove('is-dragging', 'drop-before', 'drop-after');
        });
      });
    }

    const { prefix, rest } = splitTitlePrefix(c.title, c.project_prefix);
    const titleHtml = prefix
      ? `<span class="prefix-tag">${escHtml(prefix)}</span>${escHtml(rest)}`
      : escHtml(rest);

    const pinInd = c.pinned ? `<span class="pinned-badge" title="已置顶">${ICONS.pin}</span>` : '';
    let indHtml = `${pinInd}<span class="conv-time">${formatRelTime(c.updated_at)}</span>`;
    if (c.status === 'running' || c.status === 'queued') {
      indHtml = '<span class="agy-dots-running" title="运行中（自动置顶）"><i></i><i></i><i></i><i></i></span>';
    } else if (c.status === 'waiting') {
      indHtml = '<span class="agy-waiting-pill" title="等待后台任务 / 定时唤醒，完成后将自动继续"><i class="agy-waiting-dot"></i><span>待唤醒</span></span>';
    } else if (c.status === 'needs_approval') {
      indHtml = '<span class="status-dot needs_approval" title="等待审批"></span>';
    } else if (c.status === 'error') {
      indHtml = `${pinInd}<span class="status-dot error" title="执行出错"></span>`;
    } else if (c.unread) {
      indHtml = `${pinInd}<span class="unread-dot" title="未读"></span>`;
    }

    const cliProf = state.cliProfiles[c.cli_type] || { short: c.cli_type };
    const subParts = [];
    if (opts.showArchivedTag) {
      subParts.push(`<span class="sub-chip archived">${c.archived ? '已归档' : '未活跃'}</span>`);
    }
    if (c.cwd && !opts.hideFolder) {
      const folderName = (c.git_is_worktree && c.git_repo) ? c.git_repo : lastDirName(c.cwd);
      subParts.push(`<span class="sub-chip folder" title="${escHtml(c.cwd)}">${ICONS.folder}<span>${escHtml(folderName)}</span></span>`);
    }
    const wtLabel = c.git_worktree || c.git_branch || '';
    if (wtLabel) {
      const wtBadge = c.git_is_worktree
        ? `<span class="wt-inline-tag ${c.status === 'running' ? 'is-live' : ''}">WT</span>`
        : '';
      subParts.push(`<span class="sub-chip branch ${c.git_is_worktree ? 'is-worktree' : ''}" title="${c.git_is_worktree ? '独立 Git Worktree: ' : 'Branch: '}${escHtml(wtLabel)}">${ICONS.branch}${wtBadge}<span>${escHtml(wtLabel)}</span></span>`);
    }

    const hasSubRow = subParts.length > 0;
    if (!hasSubRow) el.classList.add('single-line');

    const isArchived = Boolean(c.archived);
    el.innerHTML = `
      <div class="conv-top-row">
        <span class="cli-logo-wrap" title="${escHtml(cliProf.name || c.cli_type)}">${cliLogoHtml(c.cli_type)}</span>
        ${isEditing
          ? `<input type="text" class="conv-rename-input" value="${escHtml(c.title || '')}" />`
          : `<span class="conv-item-title" title="${escHtml(c.title)}">${titleHtml}</span><span class="conv-right-ind">${indHtml}</span>`}
      </div>
      ${hasSubRow ? `<div class="conv-sub-row">${subParts.join('')}</div>` : ''}
      ${isEditing ? '' : `
      <div class="conv-item-actions">
        <button type="button" class="mini-btn act-archive" title="${isArchived ? '取消归档' : '归档'}">${isArchived ? ICONS.unarchive : ICONS.archive}</button>
        <button type="button" class="mini-btn act-pin ${c.pinned ? 'is-pinned' : ''}" title="${c.pinned ? '取消置顶' : '置顶'}">${c.pinned ? ICONS.unpin : ICONS.pin}</button>
        <button type="button" class="mini-btn act-more" title="更多操作">${ICONS.more}</button>
      </div>`}
    `;

    if (isEditing) {
      const inp = el.querySelector('.conv-rename-input');
      let finished = false;
      let imeComposing = false;
      let imeEndedAt = 0;
      const finish = async (save) => {
        if (finished) return;
        finished = true;
        const nextTitle = (inp.value || '').trim();
        state.editingConvId = null;
        if (save && nextTitle && nextTitle !== c.title) {
          await patchConversation(c.id, { title: nextTitle });
          renderSidebar({ force: true });
        } else {
          renderSidebar({ force: true });
        }
      };
      inp.onclick = (e) => e.stopPropagation();
      inp.addEventListener('compositionstart', () => {
        imeComposing = true;
      });
      inp.addEventListener('compositionend', () => {
        imeComposing = false;
        imeEndedAt = Date.now();
      });
      inp.onkeydown = (e) => {
        const isIme = imeComposing || e.isComposing || e.keyCode === 229 || (Date.now() - imeEndedAt < 80);
        if (isIme) return;
        if (e.key === 'Enter') { e.preventDefault(); finish(true); }
        else if (e.key === 'Escape') { e.preventDefault(); finish(false); }
      };
      inp.onblur = () => {
        // Never commit half-typed text if DOM was detached or user is mid-IME composition
        if (!inp.isConnected || imeComposing) return;
        finish(true);
      };
      requestAnimationFrame(() => {
        if (!inp.isConnected) return;
        inp.focus();
        inp.select();
      });
      return el;
    }

    el.onclick = (e) => {
      if (e.target.closest('.act-archive')) {
        e.stopPropagation();
        closeConvContextMenu();
        patchConversation(c.id, { archived: !isArchived });
        return;
      }
      if (e.target.closest('.act-pin')) {
        e.stopPropagation();
        closeConvContextMenu();
        patchConversation(c.id, { pinned: !c.pinned });
        return;
      }
      const moreBtn = e.target.closest('.act-more');
      if (moreBtn) {
        e.stopPropagation();
        openConvContextMenu(c, moreBtn);
        return;
      }
      closeConvContextMenu();
      selectConversation(c.id);
      if (isMobileDrawerMode()) setSidebarOpen(false);
    };
    return el;
  }

  async function reorderPinnedSessions(fromId, targetId, insertAfter) {
    const pinned = state.conversations
      .filter((c) => !c.is_main && !c.is_side_chat && !c.archived && c.pinned)
      .sort((a, b) => (Number(a.pin_order || 0) - Number(b.pin_order || 0)) || (Number(b.updated_at || 0) - Number(a.updated_at || 0)));
    const ids = pinned.map((c) => c.id);
    const fromIdx = ids.indexOf(fromId);
    const targetIdx = ids.indexOf(targetId);
    if (fromIdx < 0 || targetIdx < 0) return;
    ids.splice(fromIdx, 1);
    const newTargetIdx = ids.indexOf(targetId);
    ids.splice(insertAfter ? newTargetIdx + 1 : newTargetIdx, 0, fromId);
    ids.forEach((cid, i) => {
      const conv = state.conversations.find((c) => c.id === cid);
      if (conv) conv.pin_order = i + 1;
    });
    renderSidebar();
    try {
      await api('/api/conversations/pinned-order', {
        method: 'POST',
        body: JSON.stringify({ ids }),
      });
    } catch (e) {
      toast(`保存置顶顺序失败：${e.message}`);
    }
  }

  const GROUP_MODE_OPTIONS = [
    { mode: 'time', i18nKey: 'sidebar.group.time', fallback: '按时间' },
    { mode: 'project', i18nKey: 'sidebar.group.project', fallback: '按项目' },
    { mode: 'purpose', i18nKey: 'sidebar.group.purpose', fallback: '按目的' },
    { mode: 'folder', i18nKey: 'sidebar.group.folder', fallback: '按目录' },
    { mode: 'status', i18nKey: 'sidebar.group.status', fallback: '按状态' },
    { mode: 'inactive', i18nKey: 'sidebar.group.inactive', fallback: '归档' },
  ];

  function getGroupModeLabel(mode) {
    const opt = GROUP_MODE_OPTIONS.find((o) => o.mode === mode) || GROUP_MODE_OPTIONS[2];
    const tabBtn = document.querySelector(`#group-mode-bar .group-tab[data-mode="${opt.mode}"]`);
    if (opt.mode === 'inactive') {
      const sp = tabBtn?.querySelector('[data-i18n]');
      return (sp?.textContent || opt.fallback).trim();
    }
    return (tabBtn?.textContent || opt.fallback).trim();
  }

  function syncCompactSortLabel() {
    const lbl = $('compact-sort-label');
    if (lbl) lbl.textContent = getGroupModeLabel(state.groupMode);
  }

  function applySidebarCompactMode(compact, persist = true) {
    const isCompact = Boolean(compact);
    state.sidebarCompact = isCompact;
    $('sidebar')?.classList.toggle('is-compact', isCompact);
    if (isCompact) document.documentElement.setAttribute('data-sidebar-compact', '1');
    else document.documentElement.removeAttribute('data-sidebar-compact');
    const btn = $('btn-sidebar-compact');
    if (btn) {
      btn.classList.toggle('active', isCompact);
      btn.setAttribute('aria-pressed', isCompact ? 'true' : 'false');
      btn.title = isCompact ? '展开筛选与搜索栏' : '精简模式：收起筛选栏，专注会话列表';
    }
    if (!isCompact) closeSidebarSortPopover();
    if (persist) localStorage.setItem('pa_sidebar_compact', isCompact ? '1' : '0');
  }

  function closeSidebarSortPopover() {
    $('pop-sidebar-sort')?.classList.add('hidden');
    $('btn-compact-sort')?.classList.remove('open');
  }

  function renderSidebarSortPopover() {
    const pop = $('pop-sidebar-sort');
    if (!pop) return;
    pop.innerHTML = '';
    const inactiveCntText = ($('inactive-tab-count')?.textContent || '').trim();
    GROUP_MODE_OPTIONS.forEach((opt) => {
      if (opt.mode === 'inactive') {
        const sep = document.createElement('div');
        sep.className = 'pop-sort-sep';
        pop.appendChild(sep);
      }
      const isAct = state.groupMode === opt.mode;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pop-sort-item' + (isAct ? ' active' : '');
      btn.setAttribute('role', 'menuitemradio');
      btn.setAttribute('aria-checked', isAct ? 'true' : 'false');
      const labelText = getGroupModeLabel(opt.mode);
      const cntHtml = (opt.mode === 'inactive' && inactiveCntText)
        ? `<span class="pop-sort-cnt">${escHtml(inactiveCntText)}</span>`
        : '';
      btn.innerHTML = `
        <span>${escHtml(labelText)}${cntHtml}</span>
        <span class="pop-sort-check">${isAct ? WT_CHECK_SVG : ''}</span>
      `;
      btn.onclick = () => {
        state.groupMode = opt.mode;
        document.querySelectorAll('.group-tab').forEach((b) => b.classList.toggle('active', b.dataset.mode === opt.mode));
        closeSidebarSortPopover();
        renderSidebar();
      };
      pop.appendChild(btn);
    });
  }

  function openSidebarSortPopover() {
    const pop = $('pop-sidebar-sort');
    const anchor = $('btn-compact-sort');
    if (!pop || !anchor) return;
    renderSidebarSortPopover();
    pop.classList.remove('hidden');
    anchor.classList.add('open');
    const r = anchor.getBoundingClientRect();
    const popW = 158;
    const left = Math.max(8, Math.min(r.right - popW, window.innerWidth - popW - 8));
    const top = Math.min(r.bottom + 5, window.innerHeight - 230);
    pop.style.left = `${Math.round(left)}px`;
    pop.style.top = `${Math.round(top)}px`;
  }

  function _t(key, fallback) {
    return window.MikoI18n ? window.MikoI18n.t(key, fallback) : (fallback !== undefined ? fallback : key);
  }
  function _tf(key, vars, fallback) {
    return window.MikoI18n ? window.MikoI18n.tf(key, vars, fallback) : (fallback !== undefined ? fallback : key);
  }
  function translateGroupDisplayName(gName) {
    const s = String(gName || '').trim();
    if (s === '今天') return _t('sidebar.time.today', s);
    if (s === '昨天') return _t('sidebar.time.yesterday', s);
    if (s === '近 3 天') return _t('sidebar.time.recent3d', s);
    if (s === '更早') return _t('sidebar.time.earlier', s);
    if (s === '无项目') return _t('sidebar.no_project', s);
    if (s === '异常 / 待处理') return _t('sidebar.status.error', s);
    if (s === '已完成') return _t('sidebar.status.done', s);
    if (s === '运行中') return _t('sidebar.status.running', s);
    if (s === '空闲') return _t('sidebar.status.idle', s);
    if (window.MikoI18n && window.MikoI18n.translatePurpose) {
      return window.MikoI18n.translatePurpose(s);
    }
    return s;
  }

  function updateCollapseAllButton() {
    syncCompactSortLabel();
    const btn = $('btn-toggle-all-groups');
    if (!btn) return;
    const keys = state.visibleGroupKeys || [];
    const show = keys.length > 0 && state.groupMode !== 'inactive';
    btn.classList.toggle('hidden', !show);
    if (!show) return;
    const allCollapsed = keys.every((k) => state.collapsedGroups.has(k));
    btn.dataset.state = allCollapsed ? 'collapsed' : 'expanded';
    btn.querySelector('span').textContent = allCollapsed
      ? _t('sidebar.expand_all', '全部展开')
      : _t('sidebar.collapse_all', '全部收起');
    btn.title = allCollapsed
      ? _t('sidebar.expand_all', '全部展开')
      : _t('sidebar.collapse_all', '全部收起');
  }

  function renderSidebar(opts = {}) {
    const force = Boolean(opts && opts.force);
    // Do NOT tear down the live inline rename <input> during background WS / polling refreshes!
    // Otherwise detaching the focused input fires `blur` and auto-commits half-typed IME text.
    if (!force && state.editingConvId) {
      const activeInp = document.querySelector('.conv-rename-input');
      if (activeInp && activeInp.isConnected) return;
    }
    renderMainAgentCard();
    renderCliFilterStrip();

    const q = ($('conv-search').value || '').trim().toLowerCase();
    const workersAll = state.conversations
      .filter((c) => {
        if (c.is_main) return false;
        if (state.selectedCliFilter !== 'all' && c.cli_type !== state.selectedCliFilter) return false;
        if (!q) return true;
        return (
          (c.title || '').toLowerCase().includes(q) ||
          (c.purpose || '').toLowerCase().includes(q) ||
          (c.project_prefix || '').toLowerCase().includes(q) ||
          (c.project_name || '').toLowerCase().includes(q) ||
          (c.cwd || '').toLowerCase().includes(q) ||
          (c.cli_type || '').toLowerCase().includes(q)
        );
      })
      .sort((a, b) => Number(b.updated_at || 0) - Number(a.updated_at || 0));

    const inactiveList = workersAll.filter((c) => isInactiveSession(c));
    const inactiveCntEl = $('inactive-tab-count');
    if (inactiveCntEl) {
      inactiveCntEl.textContent = inactiveList.length > 0 ? `(${inactiveList.length})` : '';
    }

    const hintEl = $('sidebar-active-hint');
    const runSec = $('running-section');
    const pinSec = $('pinned-section');
    const container = $('grouped-sessions');
    container.innerHTML = '';

    // Mode 4: Archive (manually archived + 3+ days inactive)
    if (state.groupMode === 'inactive') {
      runSec.classList.add('hidden');
      if (pinSec) pinSec.classList.add('hidden');
      state.visibleGroupKeys = [];
      const manualArchived = inactiveList.filter((c) => isManuallyArchived(c));
      const staleInactive = inactiveList.filter((c) => !isManuallyArchived(c));
      if (hintEl) {
        hintEl.textContent = manualArchived.length > 0
          ? `手动归档 ${manualArchived.length} · 3 天未活跃 ${staleInactive.length}`
          : `归档与 3 天以上未活跃 · ${inactiveList.length} 个`;
      }
      updateCollapseAllButton();

      if (inactiveList.length === 0) {
        container.innerHTML = '<div style="padding:20px 10px;text-align:center;font-size:12px;color:var(--text-dim);">暂无已归档或 3 天以上未活跃的 Session</div>';
      } else {
        if (manualArchived.length > 0) {
          const hdr = document.createElement('div');
          hdr.className = 'archive-sub-header';
          hdr.innerHTML = `<span>已归档</span><span class="count-pill">${manualArchived.length}</span>`;
          container.appendChild(hdr);
          const mWrap = document.createElement('div');
          mWrap.className = 'conv-list';
          manualArchived.forEach((c) => mWrap.appendChild(makeSessionEl(c)));
          container.appendChild(mWrap);
        }
        if (staleInactive.length > 0) {
          if (manualArchived.length > 0) {
            const hdr2 = document.createElement('div');
            hdr2.className = 'archive-sub-header';
            hdr2.innerHTML = `<span>3 天以上未活跃</span><span class="count-pill">${staleInactive.length}</span>`;
            container.appendChild(hdr2);
          }
          const listWrap = document.createElement('div');
          listWrap.className = 'conv-list';
          staleInactive.slice(0, state.inactiveLimit).forEach((c) => listWrap.appendChild(makeSessionEl(c)));
          container.appendChild(listWrap);
          if (staleInactive.length > state.inactiveLimit) {
            const moreBtn = document.createElement('button');
            moreBtn.className = 'show-more-btn';
            moreBtn.textContent = `展开更多归档会话（剩余 ${staleInactive.length - state.inactiveLimit} 个）`;
            moreBtn.onclick = () => {
              state.inactiveLimit += 30;
              renderSidebar();
            };
            container.appendChild(moreBtn);
          }
        }
      }
    } else {
      // Active views: hide 3+ day inactive sessions unless searching
      const workers = q ? workersAll : workersAll.filter((c) => !isInactiveSession(c));
      if (hintEl) {
        hintEl.textContent = q
          ? `${workers.length}`
          : _tf('sidebar.active_count', { n: workers.length }, `近 3 天活跃 · ${workers.length} 个`);
      }

      // 1. Running & Waiting-for-wakeup sessions ALWAYS pinned at very top!
      const runningList = workers
        .filter((c) => isTopActiveStatus(c.status))
        .sort((a, b) => {
          const wa = isWaitingStatus(a.status) ? 1 : 0;
          const wb = isWaitingStatus(b.status) ? 1 : 0;
          if (wa !== wb) return wa - wb;
          return Number(b.updated_at || 0) - Number(a.updated_at || 0);
        });
      runSec.classList.toggle('hidden', runningList.length === 0);
      $('running-count-badge').textContent = String(runningList.length);
      const runWrap = $('running-list');
      runWrap.innerHTML = '';
      runningList.slice(0, 20).forEach((c) => runWrap.appendChild(makeSessionEl(c)));
      if (runningList.length > 20) {
        const more = document.createElement('button');
        more.className = 'show-more-btn';
        more.textContent = `在并发矩阵查看全部 ${runningList.length} 个活跃 Session ↗`;
        more.onclick = () => openPanel('fleet');
        runWrap.appendChild(more);
      }

      // 2. User-pinned sessions ALWAYS pinned right below running/waiting (draggable reorderable)!
      const pinnedList = workers
        .filter((c) => !isTopActiveStatus(c.status) && c.pinned)
        .sort((a, b) => (Number(a.pin_order || 0) - Number(b.pin_order || 0)) || (Number(b.updated_at || 0) - Number(a.updated_at || 0)));
      if (pinSec) {
        pinSec.classList.toggle('hidden', pinnedList.length === 0);
        $('pinned-count-badge').textContent = String(pinnedList.length);
        const pinWrap = $('pinned-list');
        pinWrap.innerHTML = '';
        pinnedList.forEach((c) => pinWrap.appendChild(makeSessionEl(c, { draggablePinned: true })));
      }

      // 3. Group remaining active workers by Time / Purpose / Project / Folder / Status
      const nonRunning = workers.filter((c) => !isTopActiveStatus(c.status) && !c.pinned);
      const groups = new Map();
      const folderMetaByKey = new Map();
      const projectMetaByKey = new Map();
      const nowDate = new Date();
      const startOfToday = new Date(nowDate.getFullYear(), nowDate.getMonth(), nowDate.getDate()).getTime() / 1000;
      const startOfYesterday = startOfToday - 86400;
      const getGroupKey = (c) => {
        if (state.groupMode === 'time') {
          const ts = Number(c.updated_at || c.created_at || 0);
          if (ts >= startOfToday) return '今天';
          if (ts >= startOfYesterday) return '昨天';
          if ((Date.now() / 1000 - ts) < INACTIVE_SECONDS) return '近 3 天';
          return '更早';
        }
        if (state.groupMode === 'project') {
          const pname = resolveConvProjectName(c) || '无项目';
          if (!projectMetaByKey.has(pname)) {
            const pObj = getSelectableProjects().find((p) => p.name.toLowerCase() === pname.toLowerCase());
            projectMetaByKey.set(pname, {
              projectName: pname === '无项目' ? '' : pname,
              projectId: pObj ? pObj.id : '',
              cwd: (pObj && pObj.path) || (c.cwd || getHomeDir()),
              prefix: '',
            });
          }
          return pname;
        }
        if (state.groupMode === 'folder') {
          const rawCwd = (c.cwd || getHomeDir()).trim();
          const label = (c.git_is_worktree && c.git_repo) ? c.git_repo : lastDirName(rawCwd);
          if (!folderMetaByKey.has(label)) {
            folderMetaByKey.set(label, { cwd: rawCwd, prefix: '' });
          }
          return label;
        }
        if (state.groupMode === 'status') {
          if (c.status === 'error') return '异常 / 待处理';
          if (c.status === 'done') return '已完成';
          return '空闲';
        }
        return c.purpose || '日常协作';
      };

      nonRunning.forEach((c) => {
        const k = getGroupKey(c);
        if (!groups.has(k)) groups.set(k, []);
        groups.get(k).push(c);
      });

      const visibleKeys = [];
      const isSortableGroupMode = ['project', 'folder', 'purpose'].includes(state.groupMode);
      const saveGroupOrder = (mode, orderedNames) => {
        state.groupOrders[mode] = orderedNames;
        localStorage.setItem('pa_group_orders', JSON.stringify(state.groupOrders));
      };
      const reorderSidebarGroups = (mode, fromName, targetName, after) => {
        if (!fromName || !targetName || fromName === targetName) return;
        const curNames = Array.from(groups.keys());
        const saved = Array.isArray(state.groupOrders[mode]) ? state.groupOrders[mode] : [];
        const base = [
          ...saved.filter((n) => curNames.includes(n)),
          ...curNames.filter((n) => !saved.includes(n)),
        ];
        const fromIdx = base.indexOf(fromName);
        if (fromIdx < 0) return;
        base.splice(fromIdx, 1);
        let toIdx = base.indexOf(targetName);
        if (toIdx < 0) return;
        if (after) toIdx += 1;
        base.splice(toIdx, 0, fromName);
        // Preserve any non-currently-visible saved groups at the end so custom order isn't lost across filters
        const hiddenSaved = saved.filter((n) => !base.includes(n));
        saveGroupOrder(mode, [...base, ...hiddenSaved]);
        renderSidebar();
      };

      const orderedEntries = (() => {
        const entries = Array.from(groups.entries());
        if (!isSortableGroupMode) return entries;
        const saved = Array.isArray(state.groupOrders[state.groupMode]) ? state.groupOrders[state.groupMode] : [];
        if (!saved.length) return entries;
        const rank = new Map(saved.map((n, i) => [n, i]));
        return entries.sort((a, b) => {
          const ra = rank.has(a[0]) ? rank.get(a[0]) : 1e9;
          const rb = rank.has(b[0]) ? rank.get(b[0]) : 1e9;
          return ra - rb;
        });
      })();

      if (workers.length === 0) {
        if (!q && inactiveList.length > 0) {
          container.innerHTML = `
            <div style="padding:18px 10px;text-align:center;font-size:12px;color:var(--text-dim);">
              近 3 天暂无活跃子 Session<br/>
              <button type="button" id="btn-jump-inactive" class="archive-link-btn">查看未活跃归档（${inactiveList.length}）→</button>
            </div>`;
          const jBtn = container.querySelector('#btn-jump-inactive');
          if (jBtn) {
            jBtn.onclick = () => {
              state.groupMode = 'inactive';
              document.querySelectorAll('.group-tab').forEach((b) => b.classList.toggle('active', b.dataset.mode === 'inactive'));
              renderSidebar();
            };
          }
        } else {
          container.innerHTML = '<div style="padding:18px 10px;text-align:center;font-size:12px;color:var(--text-dim);">暂无子 Session<br/>点击上方「新建 Session」或在主 Agent 中下达任务</div>';
        }
      } else {
        for (const [gName, list] of orderedEntries) {
          const gEl = document.createElement('div');
          const gKey = `${state.groupMode}:${gName}`;
          const isFolderMode = state.groupMode === 'folder';
          const isProjectMode = state.groupMode === 'project';
          const fMeta = isFolderMode ? folderMetaByKey.get(gName) : null;
          const pMeta = isProjectMode ? projectMetaByKey.get(gName) : null;
          visibleKeys.push(gKey);
          gEl.className = 'session-group'
            + ((isFolderMode || isProjectMode) ? ' is-folder-group' : '')
            + (isSortableGroupMode ? ' is-draggable-group' : '')
            + (state.collapsedGroups.has(gKey) ? ' collapsed' : '');
          gEl.dataset.groupName = gName;

          const hdr = document.createElement('div');
          hdr.className = 'group-header';
          if (isSortableGroupMode) {
            hdr.draggable = true;
            hdr.addEventListener('dragstart', (e) => {
              if (e.target.closest('.group-add-btn')) {
                e.preventDefault();
                return;
              }
              state.dragGroupName = gName;
              gEl.classList.add('is-dragging-group');
              if (e.dataTransfer) {
                e.dataTransfer.effectAllowed = 'move';
                e.dataTransfer.setData('text/plain', `group:${gName}`);
              }
            });
            hdr.addEventListener('dragend', () => {
              state.dragGroupName = null;
              container.querySelectorAll('.session-group').forEach((n) => {
                n.classList.remove('is-dragging-group', 'group-drop-before', 'group-drop-after');
              });
            });
            gEl.addEventListener('dragover', (e) => {
              if (!state.dragGroupName || state.dragGroupName === gName) return;
              e.preventDefault();
              if (e.dataTransfer) e.dataTransfer.dropEffect = 'move';
              const rect = gEl.getBoundingClientRect();
              const after = (e.clientY - rect.top) > rect.height / 2;
              gEl.classList.toggle('group-drop-before', !after);
              gEl.classList.toggle('group-drop-after', after);
            });
            gEl.addEventListener('dragleave', (e) => {
              if (!gEl.contains(e.relatedTarget)) {
                gEl.classList.remove('group-drop-before', 'group-drop-after');
              }
            });
            gEl.addEventListener('drop', (e) => {
              if (!state.dragGroupName || state.dragGroupName === gName) return;
              e.preventDefault();
              const rect = gEl.getBoundingClientRect();
              const after = (e.clientY - rect.top) > rect.height / 2;
              const fromName = state.dragGroupName;
              state.dragGroupName = null;
              gEl.classList.remove('group-drop-before', 'group-drop-after');
              reorderSidebarGroups(state.groupMode, fromName, gName, after);
            });
          }
          const displayGName = (isFolderMode || (isProjectMode && gName !== '无项目'))
            ? gName
            : translateGroupDisplayName(gName);
          hdr.innerHTML = `
            ${ICONS.chev}
            ${(isFolderMode || isProjectMode)
              ? `<span class="group-folder-ico">${ICONS.folder}</span>`
              : `<span class="group-color-dot" style="background:${purposeColor(gName)}"></span>`}
            <span class="group-name" title="${escHtml((fMeta && fMeta.cwd) || (pMeta && pMeta.cwd) || displayGName)}">${escHtml(displayGName)}</span>
            ${(isFolderMode || isProjectMode) ? `<button type="button" class="group-add-btn" title="${escHtml(displayGName)}">${ICONS.plus}</button>` : ''}
            <span class="count-pill">${list.length}</span>
          `;
          if (isFolderMode && fMeta) {
            const addBtn = hdr.querySelector('.group-add-btn');
            addBtn.onclick = (e) => {
              e.stopPropagation();
              createInstantSession({
                cwd: fMeta.cwd,
                projectPrefix: fMeta.prefix,
                cliType: state.selectedCliFilter !== 'all' ? state.selectedCliFilter : 'agy',
              });
            };
          } else if (isProjectMode && pMeta) {
            const addBtn = hdr.querySelector('.group-add-btn');
            addBtn.onclick = (e) => {
              e.stopPropagation();
              createInstantSession({
                projectName: pMeta.projectName,
                projectId: pMeta.projectId,
                cwd: pMeta.cwd,
                projectPrefix: pMeta.prefix,
                cliType: state.selectedCliFilter !== 'all' ? state.selectedCliFilter : 'agy',
              });
            };
          }
          hdr.onclick = () => {
            if (state.collapsedGroups.has(gKey)) state.collapsedGroups.delete(gKey);
            else state.collapsedGroups.add(gKey);
            gEl.classList.toggle('collapsed');
            updateCollapseAllButton();
          };

          const itemsWrap = document.createElement('div');
          itemsWrap.className = 'group-items';
          const defaultLim = state.groupMode === 'time' ? 20 : 8;
          const limit = state.expandedGroupLimits[gKey] || defaultLim;
          list.slice(0, limit).forEach((c) => itemsWrap.appendChild(makeSessionEl(c, { showArchivedTag: Boolean(q && isInactiveSession(c)), hideFolder: isFolderMode || (isProjectMode && gName !== '无项目') })));
          if (list.length > limit) {
            const moreBtn = document.createElement('button');
            moreBtn.className = 'show-more-btn';
            moreBtn.textContent = `展开更多（剩余 ${list.length - limit} 个）`;
            moreBtn.onclick = () => {
              state.expandedGroupLimits[gKey] = limit + 25;
              renderSidebar();
            };
            itemsWrap.appendChild(moreBtn);
          }

          gEl.appendChild(hdr);
          gEl.appendChild(itemsWrap);
          container.appendChild(gEl);
        }
      }
      state.visibleGroupKeys = visibleKeys;
      updateCollapseAllButton();
    }

    // Footer fleet summary
    const st = state.fleetStats || { total: 0, running: 0 };
    $('fleet-running-dot').className = 'status-dot' + (st.running > 0 ? ' running' : '');
    $('fleet-summary-text').textContent = _tf('sidebar.fleet_pill', { running: st.running || 0, total: st.total || 0 }, `${st.running || 0} 运行中 · ${st.total || 0} 子 Session`);
    const fleetBadge = $('fleet-badge');
    if (fleetBadge) fleetBadge.textContent = String(st.total || 0);
  }

  function applyTheme(themeName) {
    const valid = ['dark', 'light', 'cream'].includes(themeName) ? themeName : 'dark';
    state.theme = valid;
    const bgHex = valid === 'light' ? '#ffffff' : (valid === 'cream' ? '#faf9f6' : '#0c0d10');
    document.documentElement.dataset.theme = valid;
    document.documentElement.style.backgroundColor = bgHex;
    localStorage.setItem('pa_theme', valid);
    const metaTheme = document.querySelector('meta[name="theme-color"]');
    if (metaTheme) {
      metaTheme.setAttribute('content', bgHex);
    }
    document.querySelectorAll('#theme-switcher .theme-dot').forEach((b) => {
      b.classList.toggle('active', b.dataset.theme === valid);
    });
    document.querySelectorAll('#seg-settings-theme .settings-seg-btn').forEach((b) => {
      b.classList.toggle('active', b.dataset.val === valid);
    });
    syncTerminalTheme();
  }

  function cleanBranchName(branch) {
    return String(branch || '').trim().replace(/^refs\/heads\//, '').replace(/^\/heads\//, '');
  }

  function isRemoteCliType(cli) {
    return String(cli || '').startsWith('w:');
  }

  function resolveRepoWorktreesForCwd(cwd) {
    const raw = (cwd || '').trim();
    if (!raw) return { isRepo: false, items: [] };
    const normCwd = normalizeHomePath(raw).replace(/\/+$/, '');
    const all = state.allWorktrees || [];
    if (!all.length || !normCwd) return { isRepo: false, items: [] };

    let matched = all.find((w) => normalizeHomePath(w.path || '').replace(/\/+$/, '') === normCwd);
    if (!matched) {
      // Check if cwd is inside one of the known worktrees (prefer longest path)
      const containing = all
        .filter((w) => {
          const wp = normalizeHomePath(w.path || '').replace(/\/+$/, '');
          return wp && normCwd.startsWith(wp + '/');
        })
        .sort((a, b) => (b.path || '').length - (a.path || '').length);
      matched = containing[0] || null;
    }
    if (!matched) {
      matched = all.find((w) => normalizeHomePath(w.repo_root || '').replace(/\/+$/, '') === normCwd) || null;
    }
    if (!matched) return { isRepo: false, items: [] };

    const normRoot = normalizeHomePath(matched.repo_root || matched.path || '').replace(/\/+$/, '');
    const items = all
      .filter((w) => normalizeHomePath(w.repo_root || w.path || '').replace(/\/+$/, '') === normRoot)
      .sort((a, b) => {
        if (Boolean(a.is_main) !== Boolean(b.is_main)) return a.is_main ? -1 : 1;
        return cleanBranchName(a.branch).localeCompare(cleanBranchName(b.branch));
      });
    return {
      isRepo: true,
      repoName: matched.repo_name || (normRoot.split('/').pop() || 'Repository'),
      repoRoot: matched.repo_root || matched.path,
      currentWt: matched,
      items,
    };
  }

  function getDraftNewWorktreeEnabled(conv, wtInfo = null) {
    if (!conv || !conv.is_draft) return false;
    if (isRemoteCliType(conv.cli_type)) return false;
    const info = wtInfo || resolveRepoWorktreesForCwd(conv.cwd);
    if (!info.isRepo) return false;
    if (typeof conv.work_in_new_worktree === 'boolean') return conv.work_in_new_worktree;
    return state.worktreeConfig?.auto_create !== false;
  }

  const WT_BRANCH_SVG = '<svg width="12.5" height="12.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><line x1="6" y1="3" x2="6" y2="15"/><circle cx="18" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M18 9a9 9 0 0 1-9 9"/></svg>';
  const WT_SPLIT_SVG = '<svg width="12.5" height="12.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M16 3h5v5"/><path d="M8 3H3v5"/><path d="M12 22v-8.3a4 4 0 0 0-1.172-2.872L3 3"/><path d="m15 9 6-6"/></svg>';
  const WT_CHECK_SVG = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>';

  function renderPreChatBar(conv) {
    const bar = $('composer-pre-bar');
    if (!bar) return;
    const isFreshSession = Boolean(conv && !conv.is_main && state.activeMessages.length === 0 && !state.streamingBlocks);
    bar.classList.toggle('hidden', !isFreshSession);
    if (!isFreshSession) {
      $('pop-worktree')?.classList.remove('open');
      return;
    }

    const prof = state.cliProfiles[conv.cli_type] || { short: conv.cli_type };
    $('pre-cli-logo').innerHTML = cliLogoHtml(conv.cli_type);
    $('pre-cli-name').textContent = prof.short || conv.cli_type;
    const activeProjName = (conv.project_name || '').trim();
    $('pre-cwd-label').textContent = activeProjName || '无项目';
    $('pre-cwd-btn').title = activeProjName
      ? `项目：${activeProjName}（工作目录：${conv.cwd || '~'}）`
      : `无项目（工作目录：${conv.cwd || '~'}）`;

    // Worktree / Branch selector pill
    const wtBtn = $('pre-worktree-btn');
    if (wtBtn) {
      const wtInfo = !isRemoteCliType(conv.cli_type) ? resolveRepoWorktreesForCwd(conv.cwd) : { isRepo: false };
      if (!wtInfo.isRepo) {
        wtBtn.classList.add('hidden');
        $('pop-worktree')?.classList.remove('open');
      } else {
        const curWt = wtInfo.currentWt;
        const br = cleanBranchName(curWt?.branch) || 'HEAD';
        const useNewWt = getDraftNewWorktreeEnabled(conv, wtInfo);
        wtBtn.classList.remove('hidden');
        wtBtn.classList.toggle('is-new-wt', useNewWt);
        const icoEl = $('pre-wt-ico');
        if (icoEl) icoEl.innerHTML = (!curWt?.is_main && !useNewWt) ? WT_SPLIT_SVG : WT_BRANCH_SVG;
        const lblEl = $('pre-wt-label');
        if (lblEl) {
          lblEl.innerHTML = useNewWt
            ? `<span class="pre-wt-branch">${escHtml(br)}</span><span class="pre-wt-new-tag">· 新 Worktree</span>`
            : `<span class="pre-wt-branch">${escHtml(br)}</span>`;
        }
        const wtPathHint = curWt?.path ? shortPath(curWt.path) : '';
        wtBtn.title = useNewWt
          ? `基于 ${br} 自动新建隔离 Worktree（点击可切换已有 Worktree 或取消）`
          : `当前 Worktree：${br}（${wtPathHint}），点击切换或开启新建隔离 Worktree`;
      }
    }

    const pSel = $('pre-purpose-select');
    if (pSel.options.length === 0) {
      state.defaultPurposes.forEach((p) => {
        const o = document.createElement('option');
        o.value = p.id;
        o.textContent = p.label;
        pSel.appendChild(o);
      });
    }
    pSel.value = conv.purpose || '开发实现';
    const prefInp = $('pre-prefix-input');
    if (document.activeElement !== prefInp) {
      prefInp.value = conv.project_prefix || '';
    }
  }

  function renderWorktreePickerPopover() {
    const conv = getActiveConv();
    if (!conv || conv.is_main) return;
    const wtInfo = resolveRepoWorktreesForCwd(conv.cwd);
    if (!wtInfo.isRepo) {
      $('pop-worktree')?.classList.remove('open');
      return;
    }
    const repoEl = $('pop-wt-repo-name');
    if (repoEl) repoEl.textContent = wtInfo.repoName;
    const cntEl = $('pop-wt-count');
    if (cntEl) cntEl.textContent = wtInfo.items.length > 1 ? `${wtInfo.items.length} 个工作区` : '';

    const listEl = $('pop-wt-list');
    if (listEl) {
      listEl.innerHTML = '';
      const curNorm = normalizeHomePath(wtInfo.currentWt?.path || conv.cwd || '').replace(/\/+$/, '');
      const hasLinked = wtInfo.items.some((w) => !w.is_main);
      wtInfo.items.forEach((w) => {
        const wNorm = normalizeHomePath(w.path || '').replace(/\/+$/, '');
        const isSelected = wNorm === curNorm;
        const br = cleanBranchName(w.branch) || 'HEAD';
        const dirBase = (w.path || '').split('/').filter(Boolean).pop() || '';
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'pop-wt-item' + (isSelected ? ' selected' : '');
        btn.title = `${br} · ${w.path || ''}`;
        btn.innerHTML = `
          <span class="pop-wt-item-ico">${w.is_main ? WT_BRANCH_SVG : WT_SPLIT_SVG}</span>
          <span class="pop-wt-item-info">
            <span class="pop-wt-item-name">
              <span class="pop-wt-item-branch">${escHtml(br)}</span>
              ${(w.is_main && hasLinked) ? '<span class="pop-wt-main-badge">主目录</span>' : ''}
            </span>
            ${!w.is_main ? `<span class="pop-wt-item-path">${escHtml(dirBase)}</span>` : ''}
          </span>
          <span class="pop-wt-check">${isSelected ? WT_CHECK_SVG : ''}</span>
        `;
        btn.onclick = async () => {
          const patch = { cwd: w.path };
          if (conv.is_draft && !w.is_main) {
            // Explicitly picking an existing linked worktree uses it directly
            patch.work_in_new_worktree = false;
          }
          await patchConversation(conv.id, patch);
          $('pop-worktree')?.classList.remove('open');
        };
        listEl.appendChild(btn);
      });
    }

    const toggleBtn = $('pop-wt-new-toggle');
    if (toggleBtn) {
      const canToggleNew = Boolean(conv.is_draft);
      toggleBtn.classList.toggle('hidden', !canToggleNew);
      if (canToggleNew) {
        const enabled = getDraftNewWorktreeEnabled(conv, wtInfo);
        const isFollowingSetting = typeof conv.work_in_new_worktree !== 'boolean';
        toggleBtn.classList.toggle('is-checked', enabled);
        const checkEl = $('pop-wt-new-check');
        if (checkEl) checkEl.innerHTML = enabled ? WT_CHECK_SVG : '';
        const subEl = $('pop-wt-toggle-sub');
        if (subEl) {
          const pref = (state.worktreeConfig?.branch_prefix || '').trim();
          const prefHint = pref ? ` · 前缀 ${pref}` : '';
          subEl.textContent = isFollowingSetting
            ? `保持主目录干净 · 跟随设置${enabled ? prefHint : ''}`
            : (enabled ? `保持主目录干净${prefHint}` : '直接在当前选定目录中工作');
        }
      }
    }
  }

  function createInstantSession(preset = {}) {
    saveCurrentInputDraft();
    const active = getActiveConv();
    const selectable = getSelectableProjects();
    let initProjectName = '';
    let initProjectId = '';
    let initCwd = getHomeDir();
    if (preset.projectName !== undefined) {
      initProjectName = preset.projectName;
      initProjectId = preset.projectId || '';
      initCwd = preset.cwd || getHomeDir();
    } else if (preset.cwd) {
      initCwd = preset.cwd;
      const hit = selectable.find((p) => p.path === preset.cwd);
      if (hit) { initProjectName = hit.name; initProjectId = hit.id; }
    } else if (active && !active.is_main) {
      const activePName = resolveConvProjectName(active);
      const hit = activePName ? selectable.find((p) => p.name.toLowerCase() === activePName.toLowerCase()) : null;
      if (hit) {
        initProjectName = hit.name;
        initProjectId = hit.id;
        initCwd = hit.path;
      } else if (active.cwd) {
        initCwd = active.cwd;
      }
    } else if (selectable.length > 0) {
      initProjectName = selectable[0].name;
      initProjectId = selectable[0].id;
      initCwd = selectable[0].path;
    }

    const defaultCli = preset.cliType
      || (state.selectedCliFilter && state.selectedCliFilter !== 'all' && state.cliProfiles[state.selectedCliFilter]
        ? state.selectedCliFilter
        : 'agy');
    if (!state.draftSession) {
      state.draftSession = makeFreshDraft(initCwd, {
        projectName: initProjectName,
        projectId: initProjectId,
        projectPrefix: preset.projectPrefix || '',
        cliType: defaultCli,
      });
    } else if (preset.projectName !== undefined || preset.cwd) {
      state.draftSession.project_name = initProjectName;
      state.draftSession.project_id = initProjectId;
      state.draftSession.cwd = initCwd;
      state.draftSession.work_in_new_worktree = null;
    }
    if (preset.cliType || (state.selectedCliFilter && state.selectedCliFilter !== 'all' && state.cliProfiles[state.selectedCliFilter])) {
      const prof = state.cliProfiles[defaultCli];
      state.draftSession.cli_type = defaultCli;
      if (prof && prof.default_model) state.draftSession.model_id = prof.default_model;
    }
    if (Object.prototype.hasOwnProperty.call(preset, 'projectPrefix')) {
      const pref = (preset.projectPrefix || '').trim().replace(/^\[|\]$/g, '');
      state.draftSession.project_prefix = pref;
      state.draftSession.title = pref ? `[${pref}] New Session` : 'New Session';
    }
    resetDotStreamRunner();
    state.dotStreamingText = '';
    state.activeConvId = DRAFT_CONV_ID;
    state.activeMessages = [];
    state.streamingBlocks = null;
    state.loadingConv = false;
    state.externalRunning = false;
    state.hasMoreMessages = false;
    state.oldestMsgCursor = null;
    state.totalMsgCount = 0;
    hidePromptGhost();
    sendWatchConv('');
    syncSideChatForParent(DRAFT_CONV_ID);
    renderSidebar();
    renderHeaderAndComposer();
    renderMessages(true, false, true);
    restoreInputDraft(DRAFT_CONV_ID);
    if (!state.allWorktrees.length) refreshAllWorktrees(true);
    if (isMobileDrawerMode()) setSidebarOpen(false, false);
    $('prompt-input')?.focus();
  }

  function renderProjectPickerPopover() {
    const conv = getActiveConv();
    const listEl = $('pop-project-list');
    if (!listEl) return;
    const curName = ((conv && conv.project_name) || '').trim();
    const projects = getSelectableProjects();
    listEl.innerHTML = '';

    projects.forEach((p) => {
      const selected = curName && curName.toLowerCase() === (p.name || '').toLowerCase();
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'proj-pick-item' + (selected ? ' selected' : '');
      btn.title = `${p.name} · ${p.path}`;
      btn.innerHTML = `
        ${ICONS.folder}
        <span class="proj-pick-info">
          <span class="proj-pick-name">${escHtml(p.name)}</span>
          <span class="proj-pick-path">${escHtml(shortPath(p.path))}</span>
        </span>
        <span class="proj-pick-check">${selected ? '✓' : ''}</span>
      `;
      btn.onclick = async () => {
        if (!conv) return;
        const patch = {
          project_id: p.id,
          project_name: p.name,
          cwd: p.path,
        };
        if (conv.is_draft) patch.work_in_new_worktree = null;
        await patchConversation(conv.id, patch);
        $('pop-cwd').classList.remove('open');
      };
      listEl.appendChild(btn);
    });

    $('btn-select-no-project')?.classList.toggle('selected', !curName);
  }

  async function loadCwdPickerDir(pathStr) {
    const target = pathStr || ($('pop-cwd-input')?.value || '').trim() || getCodeDir();
    try {
      const res = await api(`/api/fs/dirs?path=${encodeURIComponent(target)}`);
      state.cwdBrowsePath = res.path;
      state.cwdBrowseParent = res.parent || '';
      if ($('pop-cwd-input')) $('pop-cwd-input').value = res.path;
      if ($('pop-cwd-cur')) $('pop-cwd-cur').textContent = res.path;
      const quick = $('pop-cwd-quick');
      if (quick) {
        quick.innerHTML = '';
        const quickPaths = [
          { label: '~/Code', path: getCodeDir() },
          { label: '~', path: getHomeDir() },
        ];
        quickPaths.forEach((qp) => {
          const b = document.createElement('button');
          b.type = 'button';
          b.className = 'small-btn';
          b.style.cssText = 'padding:2px 7px;font-size:11px;';
          b.textContent = qp.label;
          b.onclick = () => loadCwdPickerDir(qp.path);
          quick.appendChild(b);
        });
      }
      const list = $('pop-cwd-list');
      if (list) {
        list.innerHTML = '';
        (res.dirs || []).forEach((d) => {
          const row = document.createElement('button');
          row.type = 'button';
          row.className = 'cwd-dir-item';
          row.innerHTML = `<span>📁</span><span style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${escHtml(d.name)}</span>`;
          row.onclick = () => {
            if ($('pop-cwd-input')) $('pop-cwd-input').value = d.path;
            if ($('new-proj-name') && !$('new-proj-name').value.trim()) {
              $('new-proj-name').value = d.name;
            }
            loadCwdPickerDir(d.path);
          };
          list.appendChild(row);
        });
      }
    } catch (e) {
      toast(`读取目录失败：${e.message}`);
    }
  }

  function positionAnchoredPopover(popEl, anchorEl, width = 338) {
    if (!popEl || !anchorEl) return;
    const r = anchorEl.getBoundingClientRect();
    const popW = Math.min(width, window.innerWidth - 24);
    const left = Math.max(12, Math.min(r.left, window.innerWidth - popW - 12));
    const availAbove = Math.max(180, r.top - 16);
    popEl.style.left = `${Math.round(left)}px`;
    popEl.style.bottom = `${Math.round(window.innerHeight - r.top + 8)}px`;
    popEl.style.top = 'auto';
    popEl.style.maxHeight = `${Math.min(580, Math.round(availAbove))}px`;
  }

  // ===== HEADER & COMPOSER =====
  function renderHeaderAndComposer() {
    const conv = getActiveConv();
    if (!conv) return;
    renderAttachmentStrip();
    const prof = state.cliProfiles[conv.cli_type] || { name: conv.cli_type, short: conv.cli_type, models: [] };

    $('topbar-cli-logo').innerHTML = cliLogoHtml(conv.cli_type, conv.is_main);
    $('active-conv-title').textContent = (conv.is_main && (!conv.title || conv.title === 'Personal Agent · DOT' || conv.title === 'Kiki')) ? 'Miko' : conv.title;
    const purposeEl = $('active-purpose-pill');
    if (purposeEl) {
      purposeEl.textContent = conv.is_main
        ? _t('purpose.main', '主控调度')
        : (window.MikoI18n ? window.MikoI18n.translatePurpose(conv.purpose || '日常协作') : (conv.purpose || '日常协作'));
      purposeEl.classList.toggle('hidden', Boolean(conv.is_main));
    }
    const subRowEl = document.querySelector('.topbar-sub-row');
    if (subRowEl) subRowEl.classList.toggle('hidden', Boolean(conv.is_main));
    $('active-cli-pill').textContent = prof.short || prof.name || conv.cli_type;

    const rawCwd = conv.cwd || '';
    const friendlyCwd = (conv.git_is_worktree && conv.git_repo)
      ? conv.git_repo
      : (rawCwd ? rawCwd.replace(/^\/data00\/home\/zhang\.ziqing/, '~').replace(/^\/home\/zhang\.ziqing/, '~') : '~');
    const cwdEl = $('active-cwd-pill');
    cwdEl.innerHTML = `${ICONS.folder}<span>${escHtml(friendlyCwd || '~')}</span>`;
    cwdEl.title = rawCwd || '~';

    const wtLabel = conv.git_worktree || conv.git_branch || '';
    const brEl = $('active-branch-pill');
    const brSep = $('active-branch-sep');
    const diffBtn = $('btn-header-git-diff');
    if (wtLabel) {
      const wtBadge = conv.git_is_worktree
        ? `<span class="wt-inline-tag ${conv.status === 'running' ? 'is-live' : ''}">WT</span>`
        : '';
      brEl.innerHTML = `${ICONS.branch}${wtBadge}<span>${escHtml(wtLabel)}</span>`;
      brEl.classList.toggle('is-worktree', Boolean(conv.git_is_worktree));
      brEl.title = conv.git_is_worktree
        ? `独立 Git Worktree (${conv.cwd}) — 点击查看管理面板`
        : `Git Branch: ${wtLabel} — 点击查看 Worktree 面板`;
      brEl.classList.remove('hidden');
      brSep?.classList.remove('hidden');
      diffBtn?.classList.toggle('hidden', Boolean(conv.is_main || conv.is_draft));
    } else {
      brEl.classList.add('hidden');
      brSep?.classList.add('hidden');
      diffBtn?.classList.add('hidden');
    }

    $('btn-header-pin').classList.toggle('hidden', Boolean(conv.is_main || conv.is_draft));
    $('btn-header-pin').classList.toggle('active', Boolean(conv.pinned));
    $('main-quick-bar')?.classList.toggle('hidden', !conv.is_main);

    const usagePill = $('active-usage-pill');
    const usageSep = $('active-usage-sep');
    if (conv.usage && conv.usage.used > 0) {
      const pct = Math.max(1, Math.round((conv.usage.used / (conv.usage.size || 256000)) * 100));
      usagePill.textContent = `ctx ${pct}%`;
      usagePill.classList.remove('hidden');
      usageSep?.classList.remove('hidden');
    } else {
      usagePill.classList.add('hidden');
      usageSep?.classList.add('hidden');
    }

    $('trigger-cli-logo').innerHTML = cliLogoHtml(conv.cli_type);
    $('trigger-cli-name').textContent = prof.short || conv.cli_type;
    const mObj = (prof.models || []).find((m) => m.id === conv.model_id);
    $('trigger-model-name').textContent = mObj ? mObj.label : (conv.model_id || 'Default');
    $('trigger-effort').textContent = formatEffortLabel(conv.thought_level || 'high');

    const running = !conv.is_main && (conv.status === 'running' || conv.status === 'needs_approval');
    const effMode = getEffectiveRunMode();
    $('btn-stop').classList.toggle('hidden', !running);
    const runModeWrap = $('composer-run-mode');
    if (runModeWrap) {
      runModeWrap.classList.toggle('hidden', !running);
      runModeWrap.querySelectorAll('.run-mode-btn').forEach((b) => {
        b.classList.toggle('active', b.dataset.mode === effMode);
      });
    }
    const sendBtn = $('btn-send');
    if (sendBtn) {
      sendBtn.classList.toggle('is-steer', Boolean(running && effMode === 'immediate'));
      if (running) {
        sendBtn.title = effMode === 'immediate'
          ? 'Steering：立即中断当前执行并插入发送 (Send Immediately)'
          : 'Queue：加入排队队列，当前任务结束后按顺序自动发送';
      } else {
        sendBtn.title = state.settings.sendKey === 'cmd_enter' ? '发送 (⌘/Ctrl+Enter)' : '发送 (Enter)';
      }
    }
    $('trigger-role-tag')?.classList.toggle('hidden', !conv.is_main);
    $('btn-dispatch-model-trigger')?.classList.toggle('hidden', !conv.is_main);
    if (conv.is_main) renderDispatchModelTriggerAndPopover();
    $('prompt-input').dataset.placeholder = conv.is_main
      ? _t('composer.dot_placeholder', '对 Miko 说话：随时聊、查进度、派任务，干活期间也能直接插话...')
      : running
        ? (effMode === 'immediate'
          ? '⚡ ' + _t('composer.mode.immediate', '插入') + '...'
          : '📋 ' + _t('composer.mode.queue', '排队') + '...')
        : _tf('composer.session_placeholder', { name: prof.name }, `与 ${prof.name} Session 对话（完成后主 Agent 会自动感知并汇报）...`);

    renderCliModelPopover(conv);
    renderPreChatBar(conv);
    renderDotJobsTray();
    renderQueueStrip();
    renderPermissions();
    renderPromptGhost();
  }

  // ===== CODEX-STYLE CONTEXT-AWARE GHOST PROMPT PREDICTION =====
  function isMobileTouchInput() {
    if (window.matchMedia && window.matchMedia('(pointer: coarse)').matches) return true;
    if (/iPhone|iPad|iPod|Android|Mobile/i.test(navigator.userAgent || '')) return true;
    return ('ontouchstart' in window || (navigator.maxTouchPoints || 0) > 1) && window.innerWidth <= 1024;
  }

  function isPromptEditorEmpty() {
    const ed = $('prompt-input');
    if (!ed) return false;
    if (ed.querySelector('.inline-quote-chip, .inline-mention-chip')) return false;
    const plain = (ed.textContent || '').replace(/\u200B/g, '');
    if (plain.length > 0) return false;
    if ((state.pendingImages || []).length > 0 || (state.pendingFiles || []).length > 0) return false;
    return true;
  }

  function getActiveGhostSuggestion() {
    const conv = getActiveConv();
    if (!conv || conv.id === DRAFT_CONV_ID || state.loadingConv) return null;
    if (state.streamingBlocks || state.dotStreamingText) return null;
    if (!conv.is_main && isRunningStatus(conv.status)) return null;
    if (conv.is_main && state.frontdeskBusy) return null;
    if (!isPromptEditorEmpty()) return null;
    const msgs = state.activeMessages || [];
    if (!msgs.length) return null;
    const lastMsg = msgs[msgs.length - 1];
    if (!lastMsg || lastMsg.role !== 'assistant' || !lastMsg.id) return null;
    const entry = state.promptSuggestions[conv.id];
    if (!entry || !entry.text || entry.lastMsgId !== lastMsg.id) return null;
    const key = `${conv.id}:${lastMsg.id}`;
    if (state.dismissedSuggestionKey === key) return null;
    return { text: entry.text, key, convId: conv.id, lastMsgId: lastMsg.id };
  }

  function hidePromptGhost() {
    const ghostEl = $('prompt-ghost');
    const ed = $('prompt-input');
    if (ghostEl) ghostEl.classList.add('hidden');
    if (ed) ed.classList.remove('has-ghost');
    state.ghostVisible = false;
  }

  function renderPromptGhost() {
    const ghostEl = $('prompt-ghost');
    const txtEl = $('prompt-ghost-text');
    const kbdEl = $('prompt-ghost-kbd');
    const ed = $('prompt-input');
    if (!ghostEl || !txtEl || !ed) return;
    if (state.activeConvId === state.mainConvId && !state.dotStreamingText && !dotStream.pendingDone) {
      reconcileOrphanDotStream();
    }
    const active = getActiveGhostSuggestion();
    if (!active) {
      hidePromptGhost();
      return;
    }
    txtEl.textContent = active.text;
    if (kbdEl) kbdEl.textContent = isMobileTouchInput() ? '空格' : 'Tab';
    ed.classList.add('has-ghost');
    ghostEl.classList.remove('hidden');
    state.ghostVisible = true;
  }

  function acceptPromptGhost() {
    const active = getActiveGhostSuggestion();
    const ed = $('prompt-input');
    if (!active || !ed) return false;
    hidePromptGhost();
    setEditorPlainText(ed, active.text);
    ed.focus();
    const sel = window.getSelection();
    if (sel) {
      const r = document.createRange();
      r.selectNodeContents(ed);
      r.collapse(false);
      sel.removeAllRanges();
      sel.addRange(r);
      editorSavedRanges.set(ed, r.cloneRange());
    }
    saveCurrentInputDraft();
    scrollEditorCaretIntoView(ed);
    return true;
  }

  function scheduleFetchPromptSuggestion(convId) {
    if (state.ghostSuggestTimer) {
      clearTimeout(state.ghostSuggestTimer);
      state.ghostSuggestTimer = null;
    }
    if (!convId || convId === DRAFT_CONV_ID) return;
    const conv = state.conversations.find((c) => c.id === convId);
    if (!conv || (!conv.is_main && isRunningStatus(conv.status))) return;
    const msgs = state.activeMessages || [];
    const lastMsg = msgs.length ? msgs[msgs.length - 1] : null;
    if (!lastMsg || lastMsg.role !== 'assistant' || !lastMsg.id) return;
    const existing = state.promptSuggestions[convId];
    if (existing && existing.lastMsgId === lastMsg.id && existing.text) {
      renderPromptGhost();
      return;
    }
    const targetMsgId = lastMsg.id;
    state.ghostSuggestTimer = setTimeout(async () => {
      if (state.activeConvId !== convId) return;
      try {
        const res = await api(`/api/conversations/${convId}/suggest-next`);
        if (res && res.suggestion && res.last_msg_id) {
          state.promptSuggestions[convId] = {
            lastMsgId: res.last_msg_id,
            text: res.suggestion,
          };
          if (state.activeConvId === convId && res.last_msg_id === targetMsgId) {
            renderPromptGhost();
          }
        }
      } catch {}
    }, 240);
  }

  function markQueueItemEnter(itemId) {
    if (!itemId) return;
    state.animatingQueueIds.add(itemId);
    setTimeout(() => state.animatingQueueIds.delete(itemId), 420);
  }

  function renderQueueStrip(opts = {}) {
    const stack = $('queue-stack');
    if (!stack) return;
    const force = Boolean(opts && opts.force);
    const convId = state.activeConvId;
    const items = (convId && convId !== DRAFT_CONV_ID && state.queues[convId]) || [];

    const editingStillQueued = Boolean(
      state.editingQueueItemId && items.some((x) => x.id === state.editingQueueItemId)
    );
    if (!force && editingStillQueued) {
      const liveInp = stack.querySelector('.queue-edit-input');
      if (liveInp && liveInp.isConnected && stack.dataset.editingConvId === String(convId || '')) {
        // Keep the live input, IME buffer, and cursor completely untouched during background WS updates!
        const hdrCount = stack.querySelector('.queue-stack-hdr-count');
        if (hdrCount) hdrCount.textContent = `排队队列 · ${items.length} 条（按发送顺序依次执行）`;
        return;
      }
    }

    // Snapshot previous row vertical positions for crisp FLIP animation on reorder / pin-to-top!
    const prevTops = new Map();
    stack.querySelectorAll('.queue-item[data-qid]').forEach((el) => {
      prevTops.set(el.dataset.qid, el.getBoundingClientRect().top);
    });

    stack.classList.toggle('hidden', items.length === 0);
    stack.innerHTML = '';
    if (items.length === 0 || !editingStillQueued) {
      if (!editingStillQueued) state.editingQueueItemId = null;
      if (items.length === 0) {
        stack.dataset.editingConvId = '';
        return;
      }
    }
    stack.dataset.editingConvId = String(convId || '');

    const hdr = document.createElement('div');
    hdr.className = 'queue-stack-hdr';
    hdr.innerHTML = `
      <span class="queue-stack-hdr-left">
        <span class="queue-stack-dot"></span>
        <span class="queue-stack-hdr-count">排队队列 · ${items.length} 条（按发送顺序依次执行）</span>
      </span>
      <span style="font-size:11px;color:var(--text-dim);">可置顶 · 立即插入 · 编辑 · 删除</span>
    `;
    stack.appendChild(hdr);

    // Index of the first non-immediate waiting item (items already at this position don't need pin)
    const firstWaitingIdx = items.findIndex((x) => !x.immediate);
    const renderedRows = [];

    items.forEach((it, idx) => {
      const row = document.createElement('div');
      const isEntering = state.animatingQueueIds.has(it.id);
      const isJustPinned = state.justPinnedQueueId === it.id;
      row.className = 'queue-item'
        + (it.immediate ? ' is-immediate' : '')
        + (isEntering ? ' q-enter' : '')
        + (isJustPinned ? ' q-just-pinned' : '');
      row.dataset.qid = it.id;
      const preview = (it.text || '').replace(/\s+/g, ' ').trim()
        || (it.file_count ? `[${it.file_count} 个附件]` : '')
        || (it.image_count ? `[${it.image_count} 张图片]` : '');
      const suffixParts = [];
      if (it.text && it.image_count) suffixParts.push(`+${it.image_count} 图`);
      if (it.text && it.file_count) suffixParts.push(`+${it.file_count} 附件`);
      const imgSuffix = suffixParts.length ? ` [${suffixParts.join(' · ')}]` : '';
      const badgeCls = it.immediate ? 'queue-badge immediate' : 'queue-badge';
      const badgeText = it.immediate
        ? '⚡ 正在插入'
        : (idx === firstWaitingIdx ? `#${idx + 1} 下一条` : `#${idx + 1}`);
      const timeStr = it.created_at ? formatDotClockTime(it.created_at) : '';
      const isEditing = state.editingQueueItemId === it.id;

      if (isEditing) {
        row.innerHTML = `
          <span class="${badgeCls}">${badgeText}</span>
          <div class="queue-edit-wrap">
            <input type="text" class="queue-edit-input" value="${escHtml(it.text || '')}" placeholder="编辑排队内容..." />
            <button type="button" class="queue-act-btn q-edit-save" style="color:var(--agy-blue);border-color:var(--agy-blue-border);">保存</button>
            <button type="button" class="queue-act-btn q-edit-cancel">取消</button>
          </div>
        `;
        const inp = row.querySelector('.queue-edit-input');
        let imeComposing = false;
        let imeEndedAt = 0;
        const commitEdit = () => saveQueuedItemEdit(convId, it.id, inp.value);
        const cancelEdit = () => {
          state.editingQueueItemId = null;
          renderQueueStrip({ force: true });
        };
        row.querySelector('.q-edit-save').onclick = commitEdit;
        row.querySelector('.q-edit-cancel').onclick = cancelEdit;
        inp.addEventListener('compositionstart', () => { imeComposing = true; });
        inp.addEventListener('compositionend', () => {
          imeComposing = false;
          imeEndedAt = Date.now();
        });
        inp.addEventListener('keydown', (e) => {
          const isIme = imeComposing || e.isComposing || e.keyCode === 229 || (Date.now() - imeEndedAt < 80);
          if (isIme) return;
          if (e.key === 'Enter') {
            e.preventDefault();
            commitEdit();
          } else if (e.key === 'Escape') {
            e.preventDefault();
            cancelEdit();
          }
        });
        stack.appendChild(row);
        renderedRows.push(row);
        requestAnimationFrame(() => {
          if (!inp.isConnected) return;
          inp.focus();
          inp.setSelectionRange(inp.value.length, inp.value.length);
        });
        return;
      }

      const canPin = !it.immediate && idx > firstWaitingIdx;
      row.innerHTML = `
        <span class="${badgeCls}">${badgeText}</span>
        ${timeStr ? `<span class="queue-time" title="发送时间">${escHtml(timeStr)}</span>` : ''}
        <span class="queue-text" title="${escHtml(preview + imgSuffix)}">${escHtml(preview + imgSuffix)}</span>
        <span class="queue-actions">
          <button type="button" class="queue-act-btn icon-only q-act-pin" ${canPin ? '' : 'disabled'} title="${canPin ? '置顶：调至队首，下一条立即运行到此任务' : '已在队首，下一条即运行'}">${ICONS.pinTop}</button>
          <button type="button" class="queue-act-btn q-act-steer" ${it.immediate ? 'disabled' : ''} title="转为 Steering 状态，立即中断当前任务并发送出去">${ICONS.zap}<span>立即发送</span></button>
          <button type="button" class="queue-act-btn icon-only q-act-edit" title="编辑这段排队内容">${ICONS.rename}</button>
          <button type="button" class="queue-act-btn icon-only q-act-del" title="删除此排队任务">${ICONS.trash}</button>
        </span>
      `;
      row.querySelector('.q-act-pin').onclick = () => pinQueuedItem(convId, it.id);
      row.querySelector('.q-act-steer').onclick = () => sendQueuedNow(convId, it.id);
      row.querySelector('.q-act-edit').onclick = () => {
        state.editingQueueItemId = it.id;
        renderQueueStrip({ force: true });
      };
      row.querySelector('.q-act-del').onclick = () => removeQueuedItem(convId, it.id);
      stack.appendChild(row);
      renderedRows.push(row);
    });

    // Execute smooth hardware-accelerated FLIP glide when items reorder (e.g. Pin to top)!
    if (prevTops.size > 0) {
      const moving = [];
      renderedRows.forEach((row) => {
        const qid = row.dataset.qid;
        if (!prevTops.has(qid) || row.classList.contains('q-enter')) return;
        const dy = prevTops.get(qid) - row.getBoundingClientRect().top;
        if (Math.abs(dy) > 1.5) {
          moving.push({ row, dy });
          row.style.transition = 'none';
          row.style.transform = `translateY(${dy}px)`;
        }
      });
      if (moving.length > 0) {
        void stack.offsetHeight; // commit inverted position
        requestAnimationFrame(() => {
          moving.forEach(({ row }) => {
            row.style.transition = 'transform 0.24s cubic-bezier(0.2, 1.18, 0.32, 1)';
            row.style.transform = 'translateY(0)';
            const cleanup = () => {
              row.style.transition = '';
              row.style.transform = '';
            };
            row.addEventListener('transitionend', cleanup, { once: true });
            setTimeout(cleanup, 320);
          });
        });
      }
    }
  }

  async function pinQueuedItem(convId, itemId) {
    try {
      state.justPinnedQueueId = itemId;
      setTimeout(() => {
        if (state.justPinnedQueueId === itemId) state.justPinnedQueueId = null;
      }, 620);
      const res = await api(`/api/conversations/${convId}/queue/${itemId}/pin`, { method: 'POST' });
      if (Array.isArray(res.queue)) {
        state.queues[convId] = res.queue;
        renderQueueStrip();
      }
      toast('已置顶，下一条将优先执行该任务');
    } catch (e) {
      state.justPinnedQueueId = null;
      toast(`置顶失败：${e.message}`);
    }
  }

  async function sendQueuedNow(convId, itemId) {
    try {
      const res = await api(`/api/conversations/${convId}/queue/${itemId}/send-now`, { method: 'POST' });
      if (Array.isArray(res.queue)) {
        state.queues[convId] = res.queue;
        renderQueueStrip();
      }
      toast('⚡ 已切换为 Steering，正在立即插入发送');
    } catch (e) {
      toast(`立即发送失败：${e.message}`);
    }
  }

  async function saveQueuedItemEdit(convId, itemId, newText) {
    const cleaned = (newText || '').trim();
    if (!cleaned) {
      toast('排队内容不能为空');
      return;
    }
    try {
      const res = await api(`/api/conversations/${convId}/queue/${itemId}`, {
        method: 'PATCH',
        body: JSON.stringify({ text: cleaned }),
      });
      state.editingQueueItemId = null;
      if (Array.isArray(res.queue)) {
        state.queues[convId] = res.queue;
      }
      renderQueueStrip({ force: true });
      toast('已更新排队内容');
    } catch (e) {
      toast(`保存失败：${e.message}`);
    }
  }

  async function removeQueuedItem(convId, itemId) {
    try {
      const res = await api(`/api/conversations/${convId}/queue/${itemId}`, { method: 'DELETE' });
      if (state.editingQueueItemId === itemId) state.editingQueueItemId = null;
      if (Array.isArray(res.queue)) {
        state.queues[convId] = res.queue;
        renderQueueStrip();
      }
    } catch (e) {
      toast(`删除失败：${e.message}`);
    }
  }

  function renderDispatchModelTriggerAndPopover() {
    const cfg = state.dotDispatchConfig || { cli_type: 'agy', model_id: 'gemini-4-neon', thought_level: 'high' };
    const prof = state.cliProfiles[cfg.cli_type] || { short: cfg.cli_type, models: [], efforts: ['low', 'medium', 'high'] };
    const mObj = (prof.models || []).find((m) => m.id === cfg.model_id);
    $('disp-trigger-cli-logo').innerHTML = cliLogoHtml(cfg.cli_type);
    $('disp-trigger-cli-name').textContent = prof.short || cfg.cli_type;
    $('disp-trigger-model-name').textContent = mObj ? mObj.label : (cfg.model_id || 'Default');
    $('disp-trigger-effort').textContent = formatEffortLabel(cfg.thought_level || 'high');

    const cliList = $('pop-disp-cli-list');
    if (!cliList) return;
    cliList.innerHTML = '';
    state.cliOrder.forEach((cid) => {
      const p = state.cliProfiles[cid];
      if (!p) return;
      const btn = document.createElement('button');
      btn.className = 'pop-cli-btn' + (cfg.cli_type === cid ? ' selected' : '') + (p.is_remote ? ' is-remote' : '');
      const tag = p.is_remote ? `<span class="pop-cli-node-tag${p.node_online ? ' online' : ''}">${escHtml(p.node_short || 'Worker')}</span>` : '';
      btn.innerHTML = `${cliLogoHtml(cid)}<span>${escHtml(p.short)}</span>${tag}`;
      btn.onclick = async (e) => {
        e.stopPropagation();
        await patchDotDispatchConfig({ cli_type: cid, model_id: p.default_model });
        positionAnchoredPopover($('pop-dispatch-model'), $('btn-dispatch-model-trigger'), 330);
      };
      cliList.appendChild(btn);
    });

    const models = prof.models || [];
    const cntEl = $('pop-disp-model-count');
    if (cntEl) cntEl.textContent = `(${models.length})`;
    const mList = $('pop-disp-model-list');
    mList.innerHTML = '';
    models.forEach((m) => {
      const btn = document.createElement('button');
      btn.className = 'pop-item' + (cfg.model_id === m.id ? ' selected' : '');
      btn.innerHTML = `<span style="width:14px">${cfg.model_id === m.id ? '✓' : ''}</span><span style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${escHtml(m.label)}</span>`;
      btn.onclick = async () => {
        const nextEffort = (m.efforts && m.efforts.length && !m.efforts.includes(cfg.thought_level))
          ? (m.defaultEffort || m.efforts[0])
          : cfg.thought_level;
        await patchDotDispatchConfig({ model_id: m.id, thought_level: nextEffort });
        $('pop-dispatch-model').classList.remove('open');
      };
      mList.appendChild(btn);
    });

    const curM = models.find((m) => m.id === cfg.model_id);
    const efforts = (curM && curM.efforts && curM.efforts.length)
      ? curM.efforts
      : (prof.efforts && prof.efforts.length ? prof.efforts : ['low', 'medium', 'high']);
    const efRow = $('pop-disp-effort-row');
    efRow.style.gridTemplateColumns = `repeat(${Math.min(4, Math.max(2, efforts.length))}, 1fr)`;
    efRow.innerHTML = '';
    efforts.forEach((ef) => {
      const b = document.createElement('button');
      b.className = 'effort-chip' + (ef === (cfg.thought_level || 'high') ? ' selected' : '');
      b.textContent = formatEffortLabel(ef);
      b.onclick = async (e) => {
        e.stopPropagation();
        await patchDotDispatchConfig({ thought_level: ef });
      };
      efRow.appendChild(b);
    });
  }

  async function patchDotDispatchConfig(patch) {
    try {
      const res = await api('/api/dot/dispatch-config', { method: 'PATCH', body: JSON.stringify(patch) });
      if (res.config) {
        state.dotDispatchConfig = res.config;
        renderDispatchModelTriggerAndPopover();
      }
    } catch (e) {
      toast(`更新派发引擎失败：${e.message}`);
    }
  }

  function renderCliModelPopover(conv) {
    const cliList = $('pop-cli-list');
    cliList.innerHTML = '';
    state.cliOrder.forEach((cid) => {
      const prof = state.cliProfiles[cid];
      if (!prof) return;
      const btn = document.createElement('button');
      btn.className = 'pop-cli-btn' + (conv.cli_type === cid ? ' selected' : '') + (prof.is_remote ? ' is-remote' : '');
      const tag = prof.is_remote ? `<span class="pop-cli-node-tag${prof.node_online ? ' online' : ''}">${escHtml(prof.node_short || 'Worker')}</span>` : '';
      btn.innerHTML = `${cliLogoHtml(cid)}<span>${escHtml(prof.short)}</span>${tag}`;
      btn.onclick = async (e) => {
        e.stopPropagation();
        await patchConversation(conv.id, { cli_type: cid, model_id: prof.default_model });
        // Keep popover open so user can immediately see & pick models under the chosen CLI!
        positionCliPopover();
      };
      cliList.appendChild(btn);
    });

    const curProf = state.cliProfiles[conv.cli_type] || { models: [], efforts: ['low', 'medium', 'high'] };
    const mList = $('pop-model-list');
    const models = curProf.models || [];
    const cntEl = $('pop-model-count');
    if (cntEl) cntEl.textContent = `(${models.length})`;
    mList.innerHTML = '';
    models.forEach((m) => {
      const btn = document.createElement('button');
      btn.className = 'pop-item' + (conv.model_id === m.id ? ' selected' : '');
      btn.innerHTML = `<span style="width:14px">${conv.model_id === m.id ? '✓' : ''}</span><span style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${escHtml(m.label)}</span>`;
      btn.onclick = () => {
        const nextEffort = (m.efforts && m.efforts.length && !m.efforts.includes(conv.thought_level))
          ? (m.defaultEffort || m.efforts[0])
          : conv.thought_level;
        patchConversation(conv.id, { model_id: m.id, thought_level: nextEffort });
        $('pop-cli-model').classList.remove('open');
      };
      mList.appendChild(btn);
    });

    const curModelObj = models.find((m) => m.id === conv.model_id);
    const efforts = (curModelObj && curModelObj.efforts && curModelObj.efforts.length)
      ? curModelObj.efforts
      : (curProf.efforts && curProf.efforts.length ? curProf.efforts : ['low', 'medium', 'high']);
    const efRow = $('pop-effort-row');
    efRow.style.gridTemplateColumns = `repeat(${Math.min(4, Math.max(2, efforts.length))}, 1fr)`;
    efRow.innerHTML = '';
    efforts.forEach((ef) => {
      const b = document.createElement('button');
      b.className = 'effort-chip' + (ef === (conv.thought_level || 'high') ? ' selected' : '');
      b.textContent = formatEffortLabel(ef);
      b.onclick = (e) => {
        e.stopPropagation();
        patchConversation(conv.id, { thought_level: ef });
      };
      efRow.appendChild(b);
    });

    document.querySelectorAll('.perm-chip').forEach((b) => {
      b.classList.toggle('selected', b.dataset.perm === (conv.permission_mode || 'auto'));
      b.onclick = (e) => {
        e.stopPropagation();
        patchConversation(conv.id, { permission_mode: b.dataset.perm });
      };
    });
  }

  function splitThought(raw) {
    const text = (raw || '').trim();
    const m = text.match(/^\*\*(.+?)\*\*\s*\n?([\s\S]*)$/);
    if (m) return { heading: m[1].trim(), body: m[2].trim() };
    return { heading: '', body: text };
  }

  function renderActivityGroup(actKey, items, isLive, duration) {
    const isOpen = state.expandedActivities.has(actKey);
    const groupEl = document.createElement('div');
    groupEl.className = 'activity-group' + (isOpen ? ' open' : '');

    const thoughts = items.filter((x) => x.type === 'thought');
    const tools = items.filter((x) => x.type === 'tool');
    const latest = items[items.length - 1];

    let label = 'Worked';
    let detail = '';
    const metaParts = [];
    if (isLive) {
      label = 'Working';
      if (latest && latest.type === 'tool') {
        detail = latest.status === 'completed' ? '' : (latest.title || latest.name);
      } else if (latest) {
        detail = splitThought(latest.text).heading || '';
      }
      if (tools.length > 0) metaParts.push(`${tools.length} tool${tools.length > 1 ? 's' : ''}`);
    } else {
      if (duration) label = `Worked for ${formatDuration(duration)}`;
      else if (thoughts.length > 0) label = 'Thought process';
      else label = `Executed ${tools.length} tool${tools.length > 1 ? 's' : ''}`;
      if (tools.length > 0 && (duration || thoughts.length > 0)) {
        metaParts.push(`${tools.length} tool${tools.length > 1 ? 's' : ''}`);
      }
    }

    const toggle = document.createElement('button');
    toggle.type = 'button';
    toggle.className = 'activity-toggle' + (isLive ? ' live' : '');
    toggle.innerHTML = isLive
      ? `
        <span class="activity-spinner"></span>
        <span class="activity-shimmer">${escHtml(label)}</span>
        ${detail ? `<span class="working-detail">· ${escHtml(detail)}</span>` : ''}
        ${metaParts.length ? `<span class="activity-meta">· ${escHtml(metaParts.join(' · '))}</span>` : ''}
        ${ICONS.chevRight}
      `
      : `
        <span>${escHtml(label)}</span>
        ${metaParts.length ? `<span class="activity-meta">· ${escHtml(metaParts.join(' · '))}</span>` : ''}
        ${ICONS.chevRight}
      `;
    toggle.onclick = () => {
      if (state.expandedActivities.has(actKey)) state.expandedActivities.delete(actKey);
      else state.expandedActivities.add(actKey);
      groupEl.replaceWith(renderActivityGroup(actKey, items, isLive, duration));
    };
    groupEl.appendChild(toggle);

    if (isLive && !isOpen && latest) {
      const prev = document.createElement('div');
      prev.className = 'activity-live-preview';
      prev.textContent = latest.type === 'tool'
        ? `⚙ ${latest.title || latest.name}`
        : (splitThought(latest.text).body || splitThought(latest.text).heading).slice(-220);
      groupEl.appendChild(prev);
    }

    if (isOpen) {
      const tl = document.createElement('div');
      tl.className = 'activity-timeline';
      items.forEach((it, idx) => {
        if (it.type === 'thought') {
          const sp = splitThought(it.text);
          const th = document.createElement('div');
          th.className = 'tl-thought';
          if (sp.heading) {
            const h = document.createElement('div');
            h.className = 'tl-thought-heading';
            h.textContent = sp.heading;
            th.appendChild(h);
          }
          if (sp.body) {
            const bd = document.createElement('div');
            bd.className = 'tl-thought-body';
            bd.textContent = sp.body;
            th.appendChild(bd);
          }
          tl.appendChild(th);
        } else if (it.type === 'tool') {
          const tKey = `${actKey}:t${idx}`;
          const tOpen = state.expandedTools.has(tKey);
          const box = document.createElement('div');
          box.className = 'tl-tool';
          const head = document.createElement('div');
          head.className = 'tl-tool-head';
          const st = it.status || 'completed';
          head.innerHTML = `
            <span class="tl-tool-title">${escHtml(it.title || it.name)}</span>
            <span class="tl-tool-status ${escHtml(st)}">${escHtml(st)}</span>
          `;
          head.onclick = () => {
            if (state.expandedTools.has(tKey)) state.expandedTools.delete(tKey);
            else state.expandedTools.add(tKey);
            renderMessages(false);
          };
          box.appendChild(head);
          if (tOpen) {
            const body = document.createElement('div');
            body.className = 'tl-tool-body';
            const parts = [];
            if (it.args && Object.keys(it.args).length) parts.push(`Input:\n${JSON.stringify(it.args, null, 2)}`);
            if (it.output) parts.push(`Output:\n${it.output}`);
            body.textContent = parts.join('\n\n') || '(无详情)';
            box.appendChild(body);
          }
          tl.appendChild(box);
        }
      });
      groupEl.appendChild(tl);
    }
    return groupEl;
  }

  function renderStepsCard(steps, opts = {}) {
    const list = Array.isArray(steps) ? steps : [];
    const isLive = Boolean(opts.isLive);
    const isWaiting = Boolean(opts.isWaiting);
    const hasError = Boolean(opts.hasError);
    const card = document.createElement('div');
    card.className = 'steps-card';
    const listEl = document.createElement('div');
    listEl.className = 'steps-card-list';
    list.forEach((s) => {
      const st = s.status || 'pending';
      const row = document.createElement('div');
      let effectiveSt = st;
      let iconHtml = '';
      if (st === 'in_progress') {
        if (isLive) {
          iconHtml = '<span class="step-dots-running" aria-label="进行中"><i></i><i></i><i></i><i></i></span>';
        } else if (isWaiting) {
          effectiveSt = 'waiting';
          iconHtml = '<span class="step-icon waiting" title="等待后台任务唤醒"></span>';
        } else if (hasError) {
          effectiveSt = 'failed';
          iconHtml = '<span class="step-icon failed" title="执行中断">✕</span>';
        } else {
          effectiveSt = 'paused';
          iconHtml = '<span class="step-icon paused" title="本轮已结束"></span>';
        }
      } else if (st === 'done') {
        iconHtml = '<span class="step-icon done"><svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg></span>';
      } else if (st === 'failed') {
        iconHtml = '<span class="step-icon failed">✕</span>';
      } else if (st === 'skipped') {
        iconHtml = '<span class="step-icon skipped">–</span>';
      } else {
        iconHtml = '<span class="step-icon pending"></span>';
      }
      row.className = `step-row ${effectiveSt}`;
      row.innerHTML = `${iconHtml}<span class="step-title">${escHtml(s.title || '')}</span>`;
      listEl.appendChild(row);
    });
    card.appendChild(listEl);
    return card;
  }

  function renderQuestionCard(qBlock, msgId, isLatestMsg) {
    const qKey = qBlock.toolCallId || `${msgId}:q`;
    const isAnswered = state.answeredQuestions.has(qKey) || qBlock.status === 'completed' || !isLatestMsg;
    const questions = Array.isArray(qBlock.questions) ? qBlock.questions : [];
    const card = document.createElement('div');
    card.className = 'question-card' + (isAnswered ? ' answered' : '');

    const selections = questions.map(() => ({ chosen: new Set(), custom: '' }));

    questions.forEach((q, qi) => {
      const multi = Boolean(q.is_multi_select);
      const sec = document.createElement('div');
      sec.innerHTML = `<div class="question-card-title">${escHtml(q.question || '请选择')} ${multi ? '<span style="font-size:11px;color:var(--text-muted);font-weight:400;">(可多选)</span>' : ''}</div>`;
      const optsWrap = document.createElement('div');
      optsWrap.className = 'question-opts';
      (q.options || []).forEach((opt, oi) => {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'question-opt-btn';
        btn.disabled = isAnswered;
        btn.innerHTML = `<span class="question-opt-idx">${oi + 1}</span><span>${escHtml(opt)}</span>`;
        btn.onclick = () => {
          if (isAnswered) return;
          if (multi) {
            if (selections[qi].chosen.has(opt)) selections[qi].chosen.delete(opt);
            else selections[qi].chosen.add(opt);
          } else {
            selections[qi].chosen.clear();
            selections[qi].chosen.add(opt);
            optsWrap.querySelectorAll('.question-opt-btn').forEach((b) => b.classList.remove('selected'));
          }
          btn.classList.toggle('selected', selections[qi].chosen.has(opt));
        };
        optsWrap.appendChild(btn);
      });
      sec.appendChild(optsWrap);

      if (!isAnswered) {
        const inp = document.createElement('input');
        inp.type = 'text';
        inp.className = 'question-custom-input';
        inp.placeholder = '或者输入其他自定义回答...';
        inp.oninput = () => { selections[qi].custom = inp.value.trim(); };
        sec.appendChild(inp);
      }
      card.appendChild(sec);
    });

    const foot = document.createElement('div');
    foot.className = 'question-footer';
    if (isAnswered) {
      foot.innerHTML = '<span style="font-size:11.5px;color:var(--green);">✓ 已回答</span>';
    } else {
      foot.innerHTML = '<span style="font-size:11.5px;color:var(--text-muted);">点选上方选项后提交，Agent 将继续执行</span>';
      const subBtn = document.createElement('button');
      subBtn.type = 'button';
      subBtn.className = 'primary-btn small';
      subBtn.textContent = '提交选择';
      subBtn.onclick = async () => {
        const lines = [];
        questions.forEach((q, qi) => {
          const picked = [...selections[qi].chosen];
          if (selections[qi].custom) picked.push(selections[qi].custom);
          if (picked.length) lines.push(`${q.question}: ${picked.join(', ')}`);
        });
        if (!lines.length) {
          toast('请先点选一个选项或输入自定义回答');
          return;
        }
        state.answeredQuestions.add(qKey);
        subBtn.disabled = true;
        const conv = getActiveConv();
        if (conv) {
          try {
            await api(`/api/conversations/${conv.id}/prompt`, {
              method: 'POST',
              body: JSON.stringify({ text: lines.join('\n'), mode: 'queue' }),
            });
          } catch (e) {
            state.answeredQuestions.delete(qKey);
            subBtn.disabled = false;
            toast(`提交失败：${e.message}`);
          }
        }
      };
      foot.appendChild(subBtn);
    }
    card.appendChild(foot);
    return card;
  }

  function getSessionGreeting() {
    const h = new Date().getHours();
    if (h < 6) return '夜深了，还有什么想一起推进？';
    if (h < 12) return '早上好，今天想先推进什么？';
    if (h < 14) return '中午好，接下来想做点什么？';
    if (h < 18) return '下午好，下一步我们搞定什么？';
    return '晚上好，现在有什么新想法？';
  }

  function escapeRawHtmlOutsideCode(raw) {
    const src = String(raw || '');
    const blocks = src.split(/(```[\s\S]*?```)/g);
    return blocks.map((seg, i) => {
      if (i % 2 === 1) return seg;
      const codeSlots = [];
      const masked = seg.replace(/`[^`\n]+`/g, (c) => {
        const idx = codeSlots.length;
        codeSlots.push(c);
        return `\u0002UCODE${idx}\u0002`;
      });
      // Escape raw HTML tags like <tag> while keeping line-start `>` Markdown blockquotes intact
      const safe = masked.replace(/<(?=[a-zA-Z!/])/g, '&lt;');
      return safe.replace(/\u0002UCODE(\d+)\u0002/g, (_, idx) => codeSlots[Number(idx)] || '');
    }).join('');
  }

  function renderUserBubbleContent(bubble, txt) {
    const src = String(txt || '');
    const quotePills = [];
    // Preserve inline quote pills [引用: 「...」] outside fenced code blocks
    const segs = src.split(/(```[\s\S]*?```)/g);
    const withTokens = segs.map((seg, i) => {
      if (i % 2 === 1) return seg;
      return seg.replace(/\[引用:\s*「([\s\S]*?)」\]/g, (_, rawQ) => {
        const idx = quotePills.length;
        const fullQ = (rawQ || '').trim();
        const compact = fullQ.replace(/\s+/g, ' ');
        const preview = compact.length > 36 ? compact.slice(0, 36) + '…' : compact;
        const tip = fullQ.length > 260 ? fullQ.slice(0, 260) + '…' : fullQ;
        quotePills.push(
          `<span class="sent-quote-pill" data-tooltip="${escHtml(tip)}"><span class="iq-mark">“</span><span class="iq-text">${escHtml(preview)}</span></span>`
        );
        return `PAUSERQUOTE${idx}END`;
      });
    }).join('');

    let html = renderMarkdown(escapeRawHtmlOutsideCode(withTokens));
    quotePills.forEach((pillHtml, idx) => {
      html = html.replace(`PAUSERQUOTE${idx}END`, pillHtml);
    });

    bubble.classList.add('user-md', 'md-body');
    bubble.innerHTML = html;
    wrapMarkdownTables(bubble);
  }

  function markMsgPopIn(msgId) {
    if (!msgId) return;
    state.animatingMsgIds.add(msgId);
    setTimeout(() => state.animatingMsgIds.delete(msgId), 680);
  }

  function markIndicatorPopIn(key) {
    if (!key) return;
    state.animatingIndicators.add(key);
    setTimeout(() => state.animatingIndicators.delete(key), 560);
  }

  const DOT_REACTION_EMOJIS = ['👍', '❤️', '😂', '🎉', '🔥', '👀', '🙏', '🤔'];

  function renderReplyBar() {
    const bar = $('composer-reply-bar');
    const prev = $('reply-bar-preview');
    if (!bar || !prev) return;
    const conv = getActiveConv();
    if (!state.replyTo || !conv || !conv.is_main) {
      bar.classList.add('hidden');
      prev.textContent = '';
      return;
    }
    prev.textContent = state.replyTo.preview || '';
    bar.classList.remove('hidden');
  }

  function setDotReplyTo(msgId, text) {
    const clean = (text || '').replace(/\s+/g, ' ').trim();
    const preview = clean.length > 110 ? clean.slice(0, 110) + '…' : (clean || '（消息内容）');
    state.replyTo = { id: msgId, preview };
    renderReplyBar();
    const input = $('prompt-input');
    if (input) {
      input.focus();
      const sel = window.getSelection();
      if (sel) {
        const range = document.createRange();
        range.selectNodeContents(input);
        range.collapse(false);
        sel.removeAllRanges();
        sel.addRange(range);
      }
    }
  }

  function clearDotReplyTo() {
    state.replyTo = null;
    renderReplyBar();
  }

  function closeDotEmojiPicker() {
    const picker = $('dot-emoji-picker');
    if (picker) picker.classList.add('hidden');
    if (state.emojiPickerMsgId) {
      document.querySelectorAll('.msg.assistant.picker-open').forEach((el) => el.classList.remove('picker-open'));
      state.emojiPickerMsgId = null;
    }
  }

  async function toggleMessageReaction(msgId, emoji) {
    if (!msgId || !emoji) return;
    closeDotEmojiPicker();
    const msg = state.activeMessages.find((x) => x.id === msgId);
    if (msg) {
      const cur = Array.isArray(msg.meta?.reactions) ? [...msg.meta.reactions] : [];
      const next = cur.includes(emoji) ? cur.filter((e) => e !== emoji) : [...cur, emoji];
      msg.meta = { ...(msg.meta || {}), reactions: next };
      cacheConvMessages(state.activeConvId);
      renderMessages(false);
    }
    try {
      const res = await api(`/api/messages/${encodeURIComponent(msgId)}/reaction`, {
        method: 'POST',
        body: JSON.stringify({ emoji }),
      });
      if (msg && Array.isArray(res.reactions)) {
        msg.meta = { ...(msg.meta || {}), reactions: res.reactions };
        cacheConvMessages(state.activeConvId);
        renderMessages(false);
      }
    } catch (e) {
      toast(`表情回复失败：${e.message}`);
    }
  }

  let dotEmojiPickerOpenedAt = 0;

  function openDotEmojiPicker(msgId, anchorBtn, msgWrap) {
    const picker = $('dot-emoji-picker');
    if (!picker) return;
    if (state.emojiPickerMsgId === msgId && !picker.classList.contains('hidden')) {
      closeDotEmojiPicker();
      return;
    }
    closeDotEmojiPicker();
    dotEmojiPickerOpenedAt = Date.now();
    state.emojiPickerMsgId = msgId;
    if (msgWrap) msgWrap.classList.add('picker-open');

    const msg = state.activeMessages.find((x) => x.id === msgId);
    const activeSet = new Set(Array.isArray(msg?.meta?.reactions) ? msg.meta.reactions : []);
    picker.innerHTML = '';
    DOT_REACTION_EMOJIS.forEach((em) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'dot-emoji-opt' + (activeSet.has(em) ? ' active' : '');
      btn.textContent = em;
      btn.title = activeSet.has(em) ? `取消 ${em}` : `用 ${em} 回应`;
      btn.onclick = (e) => {
        e.stopPropagation();
        toggleMessageReaction(msgId, em);
      };
      picker.appendChild(btn);
    });
    picker.classList.remove('hidden');

    const rect = anchorBtn.getBoundingClientRect();
    const pw = picker.offsetWidth || 280;
    const ph = picker.offsetHeight || 42;
    let left = rect.left + rect.width / 2 - pw / 2;
    left = Math.max(12, Math.min(window.innerWidth - pw - 12, left));
    let top = rect.top - ph - 8;
    if (top < 66) top = rect.bottom + 8;
    picker.style.left = `${Math.round(left)}px`;
    picker.style.top = `${Math.round(top)}px`;
  }

  function scrollToMessageById(msgId) {
    if (!msgId) return;
    const target = document.querySelector(`.msg[data-msg-id="${CSS.escape(msgId)}"]`);
    if (!target) {
      toast('原消息不在当前已加载范围内，可向上滚动加载更早消息');
      return;
    }
    target.scrollIntoView({ behavior: 'smooth', block: 'center' });
    target.classList.remove('msg-highlight');
    void target.offsetWidth;
    target.classList.add('msg-highlight');
    setTimeout(() => target.classList.remove('msg-highlight'), 1300);
  }

  function formatDotClockTime(ts) {
    if (!ts) return '';
    const d = new Date(ts * 1000);
    if (Number.isNaN(d.getTime())) return '';
    return `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
  }

  function formatDotDividerTime(ts) {
    if (!ts) return '';
    const d = new Date(ts * 1000);
    if (Number.isNaN(d.getTime())) return '';
    const now = new Date();
    const startToday = new Date(now.getFullYear(), now.getMonth(), now.getDate()).getTime();
    const startMsg = new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime();
    const dayDiff = Math.round((startToday - startMsg) / 86400000);
    const hm = formatDotClockTime(ts);
    if (dayDiff === 0) return `${_t('sidebar.time.today', '今天')} ${hm}`;
    if (dayDiff === 1) return `${_t('sidebar.time.yesterday', '昨天')} ${hm}`;
    if (d.getFullYear() === now.getFullYear()) return `${d.getMonth() + 1}月${d.getDate()}日 ${hm}`;
    return `${d.getFullYear()}年${d.getMonth() + 1}月${d.getDate()}日 ${hm}`;
  }

  function shouldShowDotTimeDivider(prevTs, curTs) {
    if (!curTs) return false;
    if (!prevTs) return true;
    if (Math.abs(curTs - prevTs) >= 300) return true; // 5-minute interval grouping
    const a = new Date(prevTs * 1000);
    const b = new Date(curTs * 1000);
    return a.getFullYear() !== b.getFullYear() || a.getMonth() !== b.getMonth() || a.getDate() !== b.getDate();
  }

  function buildMessageElement(m, opts = {}) {
    const isSide = Boolean(opts.isSide);
    const isDotMain = Boolean(opts.isMain && !isSide);
    const isLatestMsg = Boolean(opts.isLatestMsg);
    const isLastUser = Boolean(opts.isLastUser);
    const wrap = document.createElement('div');
    wrap.className = `msg ${m.role}` + (m.id && state.animatingMsgIds.has(m.id) ? ' msg-pop-in' : '');
    if (m.id) wrap.dataset.msgId = m.id;
    const msgFp = msgContentFingerprint(m);
    if (msgFp) wrap.dataset.msgFp = msgFp.slice(0, 140);
    if (m.role === 'user') {
      if (state.shownUserFooters.has(m.id)) wrap.classList.add('show-footer');
      const replyTo = m.meta && m.meta.reply_to;
      if (isDotMain && replyTo && replyTo.preview) {
        const rq = document.createElement('button');
        rq.type = 'button';
        rq.className = 'msg-reply-context';
        rq.title = '点击定位到被回复的消息';
        rq.innerHTML = `<span class="msg-reply-icon">${ICONS.reply}</span><span class="msg-reply-text">${escHtml(replyTo.preview)}</span>`;
        rq.onclick = (e) => {
          e.stopPropagation();
          if (replyTo.id) scrollToMessageById(replyTo.id);
        };
        wrap.appendChild(rq);
      }
      const blocks = m.blocks || [];
      const imgBlocks = blocks.filter((b) => b.type === 'image_ref' || b.type === 'image');
      if (imgBlocks.length) {
        const strip = document.createElement('div');
        strip.className = 'msg-user-images';
        imgBlocks.forEach((ib) => {
          const imgUrl = ib.type === 'image_ref'
            ? `/api/local-image?path=${encodeURIComponent(ib.path || '')}`
            : `data:${ib.mimeType || 'image/png'};base64,${ib.data || ''}`;
          const img = document.createElement('img');
          img.className = 'msg-user-thumb';
          img.src = imgUrl;
          img.alt = ib.name || 'image';
          img.loading = 'lazy';
          img.onclick = (e) => {
            e.stopPropagation();
            openPreviewDrawer({
              id: `img:${imgUrl.slice(0, 120)}`,
              kind: 'image',
              title: ib.name || '图片预览',
              subtitle: ib.mimeType || '',
              url: imgUrl,
            });
          };
          strip.appendChild(img);
        });
        wrap.appendChild(strip);
      }
      const formatAttachmentSize = (bytes) => {
        const n = Number(bytes || 0);
        if (!n || n <= 0) return '';
        if (n < 1024) return `${n} B`;
        if (n < 1024 * 1024) return `${(n / 1024).toFixed(n < 10240 ? 1 : 0)} KB`;
        if (n < 1024 * 1024 * 1024) return `${(n / (1024 * 1024)).toFixed(1)} MB`;
        return `${(n / (1024 * 1024 * 1024)).toFixed(2)} GB`;
      };
      const fileBlocks = blocks.filter((b) => b.type === 'file' && (b.path || b.name));
      if (fileBlocks.length) {
        const fStrip = document.createElement('div');
        fStrip.className = 'msg-user-files';
        fileBlocks.forEach((fb) => {
          const fname = fb.name || (fb.path ? fb.path.split('/').filter(Boolean).pop() : 'file');
          const fpath = fb.path || '';
          const szLabel = formatAttachmentSize(fb.size);
          const chip = document.createElement('button');
          chip.type = 'button';
          chip.className = 'msg-user-file-chip';
          chip.title = `${fpath || fname}\n已随本条消息传给模型 · 点击右侧预览，右键可下载`;
          chip.innerHTML = `${getFileIconHtml(fname)}<span class="msg-user-file-name">${escHtml(fname)}</span>${szLabel ? `<span class="msg-user-file-size">${escHtml(szLabel)}</span>` : ''}<span class="msg-user-file-sent" title="已随本条消息传给模型">✓</span>`;
          chip.onclick = (e) => {
            e.stopPropagation();
            if (!fpath) return;
            const pvKind = detectPreviewKind(fpath, false);
            openPreviewDrawer({
              id: `file:${fpath}`,
              kind: pvKind || 'code',
              title: fname,
              subtitle: shortPath(fpath),
              filePath: fpath,
              url: toLocalRawUrl(fpath),
            });
          };
          chip.oncontextmenu = (ev) => {
            if (!fpath) return;
            ev.preventDefault();
            ev.stopPropagation();
            openFileContextMenu(fpath, ev.clientX, ev.clientY, { title: fname });
          };
          fStrip.appendChild(chip);
        });
        wrap.appendChild(fStrip);
      }
      const txt = blocks.filter((b) => b.type === 'text').map((b) => b.text).join('\n');
      if (txt && isDotMain) {
        const uRow = document.createElement('div');
        uRow.className = 'dot-user-row';

        const sideActs = document.createElement('div');
        sideActs.className = 'dot-side-actions is-user';
        if (m.created_at) {
          const tEl = document.createElement('span');
          tEl.className = 'dot-hover-time';
          tEl.textContent = formatDotClockTime(m.created_at);
          tEl.dataset.tooltip = formatAbsTime(m.created_at);
          sideActs.appendChild(tEl);
        }
        const copyBtn = document.createElement('button');
        copyBtn.type = 'button';
        copyBtn.className = 'dot-side-btn';
        copyBtn.title = '复制内容';
        copyBtn.innerHTML = ICONS.copy;
        copyBtn.onclick = async (e) => {
          e.stopPropagation();
          await copyText(txt);
          copyBtn.classList.add('copied');
          copyBtn.innerHTML = ICONS.check;
          setTimeout(() => {
            copyBtn.classList.remove('copied');
            copyBtn.innerHTML = ICONS.copy;
          }, 1400);
        };
        sideActs.appendChild(copyBtn);
        uRow.appendChild(sideActs);

        const bubble = document.createElement('div');
        bubble.className = 'msg-user-bubble';
        renderUserBubbleContent(bubble, txt);
        bubble.onclick = () => {
          const sel = window.getSelection();
          if (sel && !sel.isCollapsed) return;
          if (window.matchMedia('(hover: none)').matches) {
            wrap.classList.toggle('touch-actions-open');
          }
        };
        uRow.appendChild(bubble);
        wrap.appendChild(uRow);

        const isRead = Boolean(m.meta && m.meta.read_at);
        if (!isRead || isLastUser) {
          const isJustSent = Boolean(!isRead && m.id && state.animatingMsgIds.has(m.id));
          const rc = document.createElement('div');
          rc.className = 'msg-read-receipt' + (isRead ? ' is-read' : '') + (isJustSent ? ' just-sent' : '');
          rc.dataset.msgReadId = m.id;
          rc.innerHTML = getUnifiedReceiptHtml();
          wrap.appendChild(rc);
        }
      } else if (txt) {
        const bubble = document.createElement('div');
        bubble.className = 'msg-user-bubble';
        renderUserBubbleContent(bubble, txt);
        bubble.onclick = () => {
          const sel = window.getSelection();
          if (sel && !sel.isCollapsed) return;
          const shown = wrap.classList.toggle('show-footer');
          if (shown) state.shownUserFooters.add(m.id);
          else state.shownUserFooters.delete(m.id);
        };
        wrap.appendChild(bubble);

        const footer = document.createElement('div');
        footer.className = 'msg-footer user-footer';
        footer.innerHTML = `
          <span class="msg-time" data-ts="${m.created_at || ''}" data-tooltip="${escHtml(formatAbsTime(m.created_at))}">${escHtml(formatChatTime(m.created_at))}</span>
          <button class="msg-act-btn btn-msg-copy" title="复制内容">${ICONS.copy}</button>
        `;
        const copyBtn = footer.querySelector('.btn-msg-copy');
        copyBtn.onclick = async (e) => {
          e.stopPropagation();
          await copyText(txt);
          copyBtn.classList.add('copied');
          copyBtn.innerHTML = ICONS.check;
          setTimeout(() => {
            copyBtn.classList.remove('copied');
            copyBtn.innerHTML = ICONS.copy;
          }, 1400);
        };
        wrap.appendChild(footer);
      }
      return wrap;
    }

    const isProactive = !isSide && m.source && m.source !== 'chat';
    const mMeta = m.meta || {};
    const blocks = m.blocks || [];
    const copyPayload = blocks
      .filter((b) => b.type === 'text' || b.type === 'error')
      .map((b) => b.text || '')
      .join('\n\n')
      .trim();

    const buildReplyAnchorEl = (trigPreview, trigMsgId) => {
      if (!trigPreview) return null;
      const anchor = document.createElement('button');
      anchor.type = 'button';
      anchor.className = 'dot-reply-anchor';
      anchor.title = trigMsgId ? '点击跳回并高亮对应的原提问' : `原提问：${trigPreview}`;
      anchor.innerHTML = `${ICONS.reply}<span class="dot-reply-anchor-txt">${escHtml(_tf('msg.reply_to', { q: trigPreview }, `针对你的提问：「${trigPreview}」`))}</span>`;
      anchor.onclick = (e) => {
        e.stopPropagation();
        if (trigMsgId) scrollToMessageById(trigMsgId);
      };
      return anchor;
    };

    const isBatchDigest = Boolean(isDotMain && !m.streaming && mMeta.kind === 'batch_digest' && Array.isArray(mMeta.items) && mMeta.items.length);
    const isDotTaskMsg = Boolean(
      isDotMain && !m.streaming && !mMeta.frontdesk && !isBatchDigest &&
      (mMeta.bg_job_id || mMeta.linked_conv_id || mMeta.kind === 'session_callback' || mMeta.kind === 'session_error')
    );
    const isLongReport = Boolean(
      isDotTaskMsg && (mMeta.is_long_report || copyPayload.length > 280 || (copyPayload.match(/\n/g) || []).length >= 5)
    );

    const card = document.createElement('div');
    if (isBatchDigest) {
      card.className = 'dot-digest-card';
      const items = mMeta.items;
      const activeIdx = Math.max(0, Math.min(items.length - 1, state.digestActiveTab[m.id] || 0));
      const curItem = items[activeIdx];

      const hdr = document.createElement('div');
      hdr.className = 'dot-digest-hdr';
      hdr.innerHTML = `
        <span class="dot-digest-title"><span>📑</span><span>${escHtml(mMeta.title || `多任务结果汇总（${items.length} 项）`)}</span></span>
        <button type="button" class="dot-rc-btn primary btn-digest-drawer">${escHtml(_t('card.digest_read_all', '右侧精读全部 ↗'))}</button>
      `;
      hdr.querySelector('.btn-digest-drawer').onclick = (e) => {
        e.stopPropagation();
        openReportDrawer({ items, activeId: curItem.id });
      };
      card.appendChild(hdr);

      const tabsEl = document.createElement('div');
      tabsEl.className = 'dot-digest-tabs';
      items.forEach((it, idx) => {
        const tb = document.createElement('button');
        tb.type = 'button';
        tb.className = 'dot-digest-tab' + (idx === activeIdx ? ' active' : '');
        tb.title = it.title || '';
        tb.innerHTML = `<span>${escHtml(it.emoji || '✨')}</span><span class="dt-label">${escHtml(it.title || '任务')}</span>`;
        tb.onclick = (e) => {
          e.stopPropagation();
          state.digestActiveTab[m.id] = idx;
          renderMessages(false);
        };
        tabsEl.appendChild(tb);
      });
      card.appendChild(tabsEl);

      const pane = document.createElement('div');
      pane.className = 'dot-digest-pane';
      const anch = buildReplyAnchorEl(curItem.trigger_preview, curItem.trigger_msg_id);
      if (anch) pane.appendChild(anch);
      const tldrBox = document.createElement('div');
      tldrBox.className = 'dot-rc-tldr md-body';
      tldrBox.innerHTML = renderMarkdown(curItem.tldr || curItem.full_text || '');
      wrapMarkdownTables(tldrBox);
      pane.appendChild(tldrBox);
      card.appendChild(pane);

      const foot = document.createElement('div');
      foot.className = 'dot-rc-foot';
      foot.innerHTML = `
        <button type="button" class="dot-rc-btn primary btn-d-read">${escHtml(_t('card.digest_read_one', '右侧精读此项 ↗'))}</button>
        <button type="button" class="dot-rc-btn btn-d-ask">${escHtml(_t('card.follow_up', '追问这项'))}</button>
        ${curItem.linked_conv_id ? `<button type="button" class="dot-rc-btn btn-d-sess">${escHtml(_t('card.open_session', '原 Session ↗'))}</button>` : ''}
        <span class="dot-rc-meta" style="margin-left:auto;">${escHtml((state.cliProfiles[curItem.cli_type] || {}).short || curItem.cli_type || 'Agy')}${curItem.elapsed ? ` · ${formatDuration(curItem.elapsed)}` : ''}${curItem.tool_count ? ` · ${curItem.tool_count} tools` : ''}</span>
      `;
      foot.querySelector('.btn-d-read').onclick = (e) => {
        e.stopPropagation();
        openReportDrawer({ items, activeId: curItem.id });
      };
      foot.querySelector('.btn-d-ask').onclick = (e) => {
        e.stopPropagation();
        setDotReplyTo(curItem.msg_id || m.id, `[${curItem.title}] ${curItem.tldr || ''}`);
      };
      const sessBtn = foot.querySelector('.btn-d-sess');
      if (sessBtn) {
        sessBtn.onclick = (e) => {
          e.stopPropagation();
          selectConversation(curItem.linked_conv_id, { revealInSidebar: true });
        };
      }
      card.appendChild(foot);
    } else if (isLongReport) {
      const isErr = Boolean(mMeta.error || mMeta.kind === 'session_error');
      const expanded = state.expandedResultCards.has(m.id);
      const rawTitle = (mMeta.bg_job_title || mMeta.linked_conv_title || mMeta.title || '后台任务报告').replace(/\s*·\s*(已完成|执行失败)$/, '');
      const emoji = mMeta.emoji || (isErr ? '⚠️' : '✨');
      const prof = state.cliProfiles[mMeta.cli_type] || { short: mMeta.cli_type || 'Agy' };
      const metaParts = [prof.short];
      if (mMeta.elapsed) metaParts.push(formatDuration(mMeta.elapsed));
      if (mMeta.tool_count) metaParts.push(`${mMeta.tool_count} tools`);
      const tldrText = (mMeta.tldr || '').trim() || extractClientTldr(copyPayload);

      card.className = 'dot-result-card' + (isErr ? ' is-error' : '');
      const hdr = document.createElement('div');
      hdr.className = 'dot-rc-hdr';
      hdr.innerHTML = `
        <div class="dot-rc-hdr-left">
          <span class="dot-rc-emoji">${escHtml(emoji)}</span>
          <span class="dot-rc-title" title="${escHtml(rawTitle)}">${escHtml(rawTitle)}</span>
          <span class="dot-rc-status${isErr ? ' is-error' : ''}">${escHtml(isErr ? _t('card.error', '异常') : _t('card.done', '已完成'))}</span>
        </div>
        <span class="dot-rc-meta">${escHtml(metaParts.join(' · '))}</span>
      `;
      card.appendChild(hdr);

      const body = document.createElement('div');
      body.className = 'dot-rc-body';
      if (expanded) {
        const fullMd = document.createElement('div');
        fullMd.className = 'dot-rc-full md-body';
        fullMd.innerHTML = renderMarkdown(copyPayload);
        wrapMarkdownTables(fullMd);
        body.appendChild(fullMd);
      } else {
        const tldrMd = document.createElement('div');
        tldrMd.className = 'dot-rc-tldr md-body';
        tldrMd.innerHTML = renderMarkdown(tldrText);
        wrapMarkdownTables(tldrMd);
        body.appendChild(tldrMd);
      }
      card.appendChild(body);

      const foot = document.createElement('div');
      foot.className = 'dot-rc-foot';
      foot.innerHTML = `
        <button type="button" class="dot-rc-btn btn-rc-toggle">${escHtml(expanded ? _t('card.collapse', '收起全文 ▴') : _t('card.expand', '展开全文 ▾'))}</button>
        <button type="button" class="dot-rc-btn primary btn-rc-drawer">${escHtml(_t('card.read_panel', '右侧精读 ↗'))}</button>
        <button type="button" class="dot-rc-btn btn-rc-ask">${escHtml(_t('card.follow_up', '追问这项'))}</button>
        ${mMeta.linked_conv_id ? `<button type="button" class="dot-rc-btn btn-rc-sess">${escHtml(_t('card.open_session', '原 Session ↗'))}</button>` : ''}
      `;
      foot.querySelector('.btn-rc-toggle').onclick = (e) => {
        e.stopPropagation();
        if (state.expandedResultCards.has(m.id)) state.expandedResultCards.delete(m.id);
        else state.expandedResultCards.add(m.id);
        renderMessages(false);
      };
      foot.querySelector('.btn-rc-drawer').onclick = (e) => {
        e.stopPropagation();
        const reportItem = buildReportItemFromMsg(m, copyPayload);
        markDoneTaskSeen(reportItem.id);
        openReportDrawer({ activeId: reportItem.id, fallbackItem: reportItem });
      };
      foot.querySelector('.btn-rc-ask').onclick = (e) => {
        e.stopPropagation();
        setDotReplyTo(m.id, `[${rawTitle}] ${tldrText}`);
      };
      const sessBtn = foot.querySelector('.btn-rc-sess');
      if (sessBtn) {
        sessBtn.onclick = (e) => {
          e.stopPropagation();
          selectConversation(mMeta.linked_conv_id, { revealInSidebar: true });
        };
      }
      card.appendChild(foot);
    } else {
      card.className = 'msg-asst-card' + (isProactive ? ` proactive kind-${m.source}` : '');

      if (isProactive) {
        const meta = m.meta || {};
        const hdr = document.createElement('div');
        hdr.className = 'proactive-header';
        const logo = meta.cli_type ? cliLogoHtml(meta.cli_type) : CLI_LOGOS.dot;
        hdr.innerHTML = `
          ${logo}
          <span class="proactive-badge">${escHtml(meta.badge || 'MIKO PROACTIVE')}</span>
          <span class="proactive-title">${escHtml(meta.title || '主动推送')}</span>
          <span class="msg-time">${formatRelTime(m.created_at)}</span>
        `;
        card.appendChild(hdr);
      }

      const metaBlock = blocks.find((b) => b.type === 'meta');
      const totalDuration = metaBlock ? metaBlock.duration : null;
      const hasQuestionBlock = blocks.some((b) => b.type === 'question');

      const latestStepsBlock = [...blocks].reverse().find((b) => b.type === 'steps' && Array.isArray(b.steps) && b.steps.length);
      if (latestStepsBlock) {
        const curConv = !isSide ? getActiveConv() : null;
        const stepHasError = blocks.some((b) => b.type === 'error');
        const stepIsLive = Boolean(
          m.streaming
          || (isLatestMsg && !stepHasError && !isSide && curConv && curConv.status === 'running')
        );
        const stepIsWaiting = Boolean(
          !stepIsLive && !stepHasError && isLatestMsg && !isSide && curConv && curConv.status === 'waiting'
        );
        card.appendChild(renderStepsCard(latestStepsBlock.steps, {
          isLive: stepIsLive,
          isWaiting: stepIsWaiting,
          hasError: stepHasError,
        }));
      }

      const bodyBlocks = blocks.filter((b) => b.type !== 'steps');
      let bi = 0;
      let actIdx = 0;
      let lastWasLiveActivity = false;
      while (bi < bodyBlocks.length) {
        const b = bodyBlocks[bi];
        if (b.type === 'thought' || b.type === 'tool') {
          const actItems = [];
          while (bi < bodyBlocks.length && (bodyBlocks[bi].type === 'thought' || bodyBlocks[bi].type === 'tool')) {
            actItems.push(bodyBlocks[bi]);
            bi++;
          }
          const isTailLive = Boolean(m.streaming && bi === bodyBlocks.length);
          if (isTailLive) lastWasLiveActivity = true;
          const actKey = `${m.id || 'stream'}:a${actIdx++}`;
          card.appendChild(renderActivityGroup(actKey, actItems, isTailLive, totalDuration));
        } else if (b.type === 'question') {
          card.appendChild(renderQuestionCard(b, m.id, isLatestMsg));
          bi++;
        } else if (b.type === 'text') {
          const txt = (b.text || '').trim();
          if (!(hasQuestionBlock && isLatestMsg && txt.includes('- [1]'))) {
            const md = document.createElement('div');
            md.className = 'md-body';
            md.innerHTML = renderMarkdown(b.text || '');
            wrapMarkdownTables(md);
            card.appendChild(md);
          }
          bi++;
        } else if (b.type === 'error') {
          const err = document.createElement('div');
          err.className = 'err-box';
          err.textContent = b.text;
          card.appendChild(err);
          bi++;
        } else {
          bi++;
        }
      }

      if (m.streaming && !lastWasLiveActivity) {
        const sp = document.createElement('div');
        sp.style.cssText = 'display:flex;align-items:center;gap:8px;margin-top:8px;font-size:12px;color:var(--agy-blue);';
        sp.innerHTML = '<span class="activity-spinner"></span><span class="activity-shimmer">Working</span>';
        card.appendChild(sp);
      }

      if (!m.streaming && !isSide) {
        const diffCard = buildTurnDiffCard(m, opts.turnPrompt || '');
        if (diffCard) card.appendChild(diffCard);
      }

      if (isProactive && m.meta) {
        const acts = document.createElement('div');
        acts.className = 'proactive-actions';
        if (m.meta.linked_conv_id) {
          const btn = document.createElement('button');
          btn.className = 'jump-session-btn';
          btn.innerHTML = `${cliLogoHtml(m.meta.cli_type)}<span>打开子 Session：${escHtml(m.meta.linked_conv_title || '')} ↗</span>`;
          btn.onclick = () => selectConversation(m.meta.linked_conv_id, { revealInSidebar: true });
          acts.appendChild(btn);
        }
        if (m.source === 'radar' && Array.isArray(m.meta.items) && m.meta.items.length) {
          m.meta.items.slice(0, 3).forEach((item) => {
            const btn = document.createElement('button');
            btn.className = 'jump-session-btn';
            const shortT = (item.title || '').length > 26 ? item.title.slice(0, 26) + '…' : (item.title || '最新动态');
            btn.textContent = `⚡ 派发调研：${shortT}`;
            btn.onclick = () => quickDispatchRadarItem(item);
            acts.appendChild(btn);
          });
        }
        if (acts.children.length) card.appendChild(acts);
      }
    }

    if (isDotMain) {
      if (state.emojiPickerMsgId && state.emojiPickerMsgId === m.id) {
        wrap.classList.add('picker-open');
      }
      const row = document.createElement('div');
      row.className = 'dot-asst-row';

      const bubbleCol = document.createElement('div');
      bubbleCol.className = 'dot-bubble-col';
      if (!isBatchDigest && mMeta.trigger_preview) {
        const anchorEl = buildReplyAnchorEl(mMeta.trigger_preview, mMeta.trigger_msg_id);
        if (anchorEl) bubbleCol.appendChild(anchorEl);
      }
      card.addEventListener('click', (e) => {
        if (e.target.closest('a, button')) return;
        const sel = window.getSelection();
        if (sel && !sel.isCollapsed) return;
        if (window.matchMedia('(hover: none)').matches) {
          wrap.classList.toggle('touch-actions-open');
        }
      });
      bubbleCol.appendChild(card);

      const reactions = Array.isArray(m.meta && m.meta.reactions) ? m.meta.reactions : [];
      if (reactions.length) {
        const reactRow = document.createElement('div');
        reactRow.className = 'msg-reactions-row';
        reactions.forEach((em) => {
          const chip = document.createElement('button');
          chip.type = 'button';
          chip.className = 'msg-reaction-chip';
          chip.textContent = em;
          chip.title = `点击取消 ${em}`;
          chip.onclick = (e) => {
            e.stopPropagation();
            toggleMessageReaction(m.id, em);
          };
          reactRow.appendChild(chip);
        });
        bubbleCol.appendChild(reactRow);
      }

      row.appendChild(bubbleCol);

      if (!m.streaming && m.id) {
        const sideActs = document.createElement('div');
        sideActs.className = 'dot-side-actions';

        const emojiBtn = document.createElement('button');
        emojiBtn.type = 'button';
        emojiBtn.className = 'dot-side-btn';
        emojiBtn.title = '用表情回应';
        emojiBtn.innerHTML = ICONS.smilePlus;
        emojiBtn.onclick = (e) => {
          e.stopPropagation();
          openDotEmojiPicker(m.id, emojiBtn, wrap);
        };

        const replyBtn = document.createElement('button');
        replyBtn.type = 'button';
        replyBtn.className = 'dot-side-btn';
        replyBtn.title = '回复这条消息';
        replyBtn.innerHTML = ICONS.reply;
        replyBtn.onclick = (e) => {
          e.stopPropagation();
          setDotReplyTo(m.id, copyPayload);
        };

        const copyBtn = document.createElement('button');
        copyBtn.type = 'button';
        copyBtn.className = 'dot-side-btn';
        copyBtn.title = '复制内容';
        copyBtn.innerHTML = ICONS.copy;
        copyBtn.onclick = async (e) => {
          e.stopPropagation();
          await copyText(copyPayload);
          copyBtn.classList.add('copied');
          copyBtn.innerHTML = ICONS.check;
          setTimeout(() => {
            copyBtn.classList.remove('copied');
            copyBtn.innerHTML = ICONS.copy;
          }, 1400);
        };

        sideActs.appendChild(emojiBtn);
        sideActs.appendChild(replyBtn);
        sideActs.appendChild(copyBtn);
        if (m.created_at) {
          const tEl = document.createElement('span');
          tEl.className = 'dot-hover-time';
          tEl.textContent = formatDotClockTime(m.created_at);
          tEl.dataset.tooltip = formatAbsTime(m.created_at);
          sideActs.appendChild(tEl);
        }
        row.appendChild(sideActs);
      }

      wrap.appendChild(row);
    } else {
      wrap.appendChild(card);

      if (!m.streaming) {
        const fb = state.msgFeedback[m.id] || '';
        const footer = document.createElement('div');
        footer.className = 'msg-footer';
        footer.innerHTML = `
          <button class="msg-act-btn btn-msg-copy" title="复制回复">${ICONS.copy}</button>
          <button class="msg-act-btn btn-msg-up ${fb === 'up' ? 'active-up' : ''}" title="有帮助">${ICONS.thumbUp}</button>
          <button class="msg-act-btn btn-msg-down ${fb === 'down' ? 'active-down' : ''}" title="待改进">${ICONS.thumbDown}</button>
          <span class="msg-time" data-ts="${m.created_at || ''}" data-tooltip="${escHtml(formatAbsTime(m.created_at))}">${escHtml(formatChatTime(m.created_at))}</span>
        `;
        const copyBtn = footer.querySelector('.btn-msg-copy');
        copyBtn.onclick = async () => {
          await copyText(copyPayload);
          copyBtn.classList.add('copied');
          copyBtn.innerHTML = ICONS.check;
          setTimeout(() => {
            copyBtn.classList.remove('copied');
            copyBtn.innerHTML = ICONS.copy;
          }, 1400);
        };
        const upBtn = footer.querySelector('.btn-msg-up');
        const downBtn = footer.querySelector('.btn-msg-down');
        const setFb = (val) => {
          if (state.msgFeedback[m.id] === val) delete state.msgFeedback[m.id];
          else state.msgFeedback[m.id] = val;
          localStorage.setItem('pa_msg_feedback', JSON.stringify(state.msgFeedback));
          upBtn.classList.toggle('active-up', state.msgFeedback[m.id] === 'up');
          downBtn.classList.toggle('active-down', state.msgFeedback[m.id] === 'down');
        };
        upBtn.onclick = () => setFb('up');
        downBtn.onclick = () => setFb('down');
        wrap.appendChild(footer);
      }
    }
    return wrap;
  }

  function renderMessageList(container, allMsgs, opts = {}) {
    const isSide = Boolean(opts.isSide);
    const isDotMain = Boolean(opts.isMain && !isSide);
    container.innerHTML = '';
    let lastDividerAnchorTs = 0;
    let lastUserMsgId = '';
    if (isDotMain) {
      for (let i = allMsgs.length - 1; i >= 0; i--) {
        if (allMsgs[i].role === 'user' && allMsgs[i].id) {
          lastUserMsgId = allMsgs[i].id;
          break;
        }
      }
    }
    let lastUserPromptText = '';
    allMsgs.forEach((m, idx) => {
      if (m.role === 'user') {
        const uTxt = (m.blocks || [])
          .filter((b) => b && b.type === 'text')
          .map((b) => b.text || '')
          .join(' ')
          .replace(/\s+/g, ' ')
          .trim();
        if (uTxt) lastUserPromptText = uTxt;
      }
      if (isDotMain && m.created_at && shouldShowDotTimeDivider(lastDividerAnchorTs, m.created_at)) {
        const div = document.createElement('div');
        div.className = 'dot-time-divider';
        div.dataset.ts = String(m.created_at);
        div.innerHTML = `<span data-tooltip="${escHtml(formatAbsTime(m.created_at))}">${escHtml(formatDotDividerTime(m.created_at))}</span>`;
        container.appendChild(div);
        lastDividerAnchorTs = m.created_at;
      }
      const el = buildMessageElement(m, {
        isSide,
        isMain: Boolean(opts.isMain),
        isLatestMsg: idx === allMsgs.length - 1,
        isLastUser: Boolean(m.id && m.id === lastUserMsgId),
        turnPrompt: m.role === 'assistant' ? lastUserPromptText : '',
      });
      container.appendChild(el);
    });
  }

  const dotStream = {
    streamId: '',
    finishedStreamIds: new Set(),
    target: '',
    shownLen: 0,
    rafId: 0,
    lastFrameTs: 0,
    lastChunkAt: 0,
    stallTimer: null,
    pendingDoneTimer: null,
    pendingDone: null,
  };

  function markDotStreamFinished(streamId) {
    if (!streamId) return;
    dotStream.finishedStreamIds.add(streamId);
    if (dotStream.finishedStreamIds.size > 32) {
      const oldest = dotStream.finishedStreamIds.values().next().value;
      if (oldest !== undefined) dotStream.finishedStreamIds.delete(oldest);
    }
  }

  function clearDotStreamTimers() {
    if (dotStream.stallTimer) { clearTimeout(dotStream.stallTimer); dotStream.stallTimer = null; }
    if (dotStream.pendingDoneTimer) { clearTimeout(dotStream.pendingDoneTimer); dotStream.pendingDoneTimer = null; }
  }

  function resetDotStreamRunner() {
    if (dotStream.rafId) {
      cancelAnimationFrame(dotStream.rafId);
      dotStream.rafId = 0;
    }
    clearDotStreamTimers();
    dotStream.streamId = '';
    dotStream.target = '';
    dotStream.shownLen = 0;
    dotStream.lastFrameTs = 0;
    dotStream.lastChunkAt = 0;
    dotStream.pendingDone = null;
  }

  /**
   * Invariant guard: if `#dot-live-stream-msg` is still sitting in the DOM while no DOT stream
   * is active or finalizing (`!state.dotStreamingText && !dotStream.pendingDone`), seamlessly
   * replace it with the persisted assistant message (if not yet in DOM) or remove the orphan.
   */
  function reconcileOrphanDotStream(preferredMsg = null) {
    if (state.activeConvId !== state.mainConvId) return;
    if (state.dotStreamingText || dotStream.pendingDone) return;
    const container = $('messages-container');
    if (!container) return;
    const liveEl = container.querySelector('#dot-live-stream-msg');
    if (!liveEl) return;
    const candidate = (preferredMsg && preferredMsg.role === 'assistant' && preferredMsg.id)
      ? preferredMsg
      : (() => {
          const last = state.activeMessages[state.activeMessages.length - 1];
          return (last && last.role === 'assistant' && last.id) ? last : null;
        })();
    if (candidate && !container.querySelector(`.msg[data-msg-id="${CSS.escape(candidate.id)}"]`)) {
      try {
        appendLiveDotMessage(candidate, {
          forceScroll: false,
          nextFrontdeskBusy: state.frontdeskBusy,
          nextDotBgJobs: state.dotBgJobs,
        });
      } catch (err) {
        console.warn('reconcileOrphanDotStream fallback:', err);
        liveEl.remove();
        renderMessages(false, true);
      }
      return;
    }
    liveEl.remove();
  }

  function armDotStreamStallWatchdog() {
    if (dotStream.stallTimer) clearTimeout(dotStream.stallTimer);
    dotStream.stallTimer = setTimeout(() => {
      dotStream.stallTimer = null;
      if (!state.dotStreamingText) return;
      if (dotStream.pendingDone) {
        finalizePendingDotStream();
        return;
      }
      // Stream went silent for >4.5s (e.g. missed WS turn_done or silent network drop) -> auto-recover!
      probeWsAndResync();
    }, 4500);
  }

  function ensureLiveDotStreamEl(container, nextFrontdeskBusy) {
    let liveEl = container.querySelector('#dot-live-stream-msg');
    if (liveEl) return { liveEl, created: false };
    const workStack = container.querySelector('#dot-working-stack');
    liveEl = document.createElement('div');
    liveEl.id = 'dot-live-stream-msg';
    liveEl.className = 'msg assistant msg-pop-in is-streaming-dot';
    liveEl.innerHTML = `
      <div class="dot-asst-row">
        <div class="dot-bubble-col">
          <div class="msg-asst-card">
            <div class="md-body"></div>
          </div>
        </div>
      </div>
    `;
    if (workStack) container.insertBefore(liveEl, workStack);
    else container.appendChild(liveEl);
    if (typeof nextFrontdeskBusy === 'boolean') state.frontdeskBusy = nextFrontdeskBusy;
    renderDotWorkingStack(container);
    return { liveEl, created: true };
  }

  function paintDotStreamSlice(textSlice, { isFirst = false } = {}) {
    const conv = getActiveConv();
    const container = $('messages-container');
    const stream = $('chat-stream');
    if (!conv || !conv.is_main || !container) return;
    if (!String(textSlice || '').trim()) return;

    const wasNearBottom = isChatStreamNearBottom(stream);
    $('empty-state')?.classList.add('hidden');
    container.classList.add('is-dot-chat');

    const { liveEl, created } = ensureLiveDotStreamEl(container, false);
    const md = liveEl.querySelector('.md-body');
    if (md) {
      md.innerHTML = renderMarkdown(textSlice || '', { fast: true });
      wrapMarkdownTables(md);
    }

    if (stream && wasNearBottom) {
      if (created || isFirst) {
        requestAnimationFrame(() => stream.scrollTo({ top: stream.scrollHeight, behavior: 'smooth' }));
      } else {
        stream.scrollTop = stream.scrollHeight;
      }
    } else if (stream) {
      updateScrollBottomBtn({ markUnread: true });
    }
  }

  function finalizePendingDotStream() {
    const p = dotStream.pendingDone;
    resetDotStreamRunner();
    state.dotStreamingText = '';
    if (!p) {
      reconcileOrphanDotStream();
      return;
    }
    if (state.activeConvId === state.mainConvId && p.msg) {
      try {
        appendLiveDotMessage(p.msg, {
          forceScroll: false,
          nextFrontdeskBusy: p.nextFrontdeskBusy,
          nextDotBgJobs: p.nextDotBgJobs,
        });
      } catch (err) {
        console.warn('finalizePendingDotStream error, falling back to full render:', err);
        renderMessages(true, true);
      }
      // Guarantee `#dot-live-stream-msg` can NEVER survive finalization
      reconcileOrphanDotStream(p.msg);
      renderHeaderAndComposer();
    }
  }

  function stepDotStream(now) {
    dotStream.rafId = 0;
    const conv = getActiveConv();
    if (!conv || !conv.is_main) {
      resetDotStreamRunner();
      return;
    }

    const dt = dotStream.lastFrameTs ? Math.min(48, Math.max(8, now - dotStream.lastFrameTs)) : 16;
    dotStream.lastFrameTs = now;
    const total = dotStream.target.length;
    const rem = total - dotStream.shownLen;

    if (rem > 0) {
      // Silky 60fps adaptive velocity: smooths out bursty backend chunks into liquid-even flow
      const isFinishing = Boolean(dotStream.pendingDone);
      const cps = isFinishing
        ? Math.max(115, Math.min(420, rem * 6.5))
        : Math.max(46, Math.min(260, 52 + rem * 3.8));
      const step = Math.max(1, Math.round((cps * dt) / 1000));
      let nextLen = Math.min(total, dotStream.shownLen + step);

      // Avoid splitting an emoji surrogate pair or a `**` bold marker mid-frame
      if (nextLen < total) {
        const code = dotStream.target.charCodeAt(nextLen - 1);
        if (code >= 0xD800 && code <= 0xDBFF) nextLen = Math.min(total, nextLen + 1);
        else if (dotStream.target[nextLen - 1] === '*' && dotStream.target[nextLen] === '*') nextLen = Math.min(total, nextLen + 1);
      }

      const isFirst = dotStream.shownLen === 0;
      dotStream.shownLen = nextLen;
      try {
        paintDotStreamSlice(dotStream.target.slice(0, nextLen), { isFirst });
      } catch (err) {
        console.warn('paintDotStreamSlice error:', err);
      }

      if (dotStream.shownLen < total) {
        dotStream.rafId = requestAnimationFrame(stepDotStream);
        return;
      }
    }

    if (dotStream.pendingDone) {
      finalizePendingDotStream();
    }
  }

  function updateLiveDotStreamBubble(text, { first = false, nextFrontdeskBusy = false } = {}) {
    const conv = getActiveConv();
    const container = $('messages-container');
    if (!conv || !conv.is_main || !container) return;

    const full = String(text || '');
    if (!full) return;

    dotStream.lastChunkAt = Date.now();
    armDotStreamStallWatchdog();

    // If re-rendering after switching back mid-stream, paint current snapshot immediately
    if (first && !dotStream.target) {
      dotStream.shownLen = 0;
      dotStream.lastFrameTs = 0;
    }
    if (full.length < dotStream.shownLen) {
      dotStream.shownLen = full.length;
    }
    dotStream.target = full;

    if (typeof nextFrontdeskBusy === 'boolean') state.frontdeskBusy = nextFrontdeskBusy;
    if (!dotStream.rafId) {
      dotStream.lastFrameTs = performance.now();
      dotStream.rafId = requestAnimationFrame(stepDotStream);
    }
  }

  /**
   * Zero-jitter atomic incremental append for live messages in Personal Agent DOT:
   * - Never wipes container.innerHTML (prevents scroll collapse & vertical bounce!)
   * - If a `#dot-live-stream-msg` is already streaming on screen, replaces it IN PLACE with ZERO re-bounce!
   * - Swaps out the typing/bg-job indicator in the exact same synchronous frame as adding the reply!
   */
  function appendLiveDotMessage(msg, { forceScroll = false, nextFrontdeskBusy = undefined, nextDotBgJobs = undefined } = {}) {
    const conv = getActiveConv();
    const container = $('messages-container');
    const stream = $('chat-stream');
    if (!conv || !conv.is_main || !container || state.streamingBlocks || state.loadingConv) {
      if (typeof nextFrontdeskBusy === 'boolean') state.frontdeskBusy = nextFrontdeskBusy;
      if (Array.isArray(nextDotBgJobs)) state.dotBgJobs = nextDotBgJobs;
      renderMessages(true, true, forceScroll);
      return;
    }

    const wasNearBottom = isChatStreamNearBottom(stream);
    $('empty-state')?.classList.add('hidden');
    container.classList.add('is-dot-chat');

    const liveEl = msg.role === 'assistant' ? container.querySelector('#dot-live-stream-msg') : null;
    if (liveEl) {
      // Seamless in-place finalization of the already-streamed bubble (no duplicate animation, zero jump!)
      state.animatingMsgIds.delete(msg.id);
      const finalEl = buildMessageElement(msg, {
        isSide: false,
        isMain: true,
        isLatestMsg: true,
        isLastUser: false,
      });
      liveEl.replaceWith(finalEl);
      if (typeof nextFrontdeskBusy === 'boolean') state.frontdeskBusy = nextFrontdeskBusy;
      if (Array.isArray(nextDotBgJobs)) state.dotBgJobs = nextDotBgJobs;
      renderDotWorkingStack(container);
      if (stream && (forceScroll || wasNearBottom)) {
        stream.scrollTop = stream.scrollHeight;
        updateScrollBottomBtn({ clearUnread: true });
      } else if (stream) {
        updateScrollBottomBtn({ markUnread: true });
      }
      return;
    }

    // Determine last divider anchor timestamp from existing DOM
    const dividers = container.querySelectorAll('.dot-time-divider');
    const lastDivTs = dividers.length ? Number(dividers[dividers.length - 1].dataset.ts || 0) : 0;
    const workStack = container.querySelector('#dot-working-stack');

    if (msg.created_at && shouldShowDotTimeDivider(lastDivTs, msg.created_at)) {
      const div = document.createElement('div');
      div.className = 'dot-time-divider';
      div.dataset.ts = String(msg.created_at);
      div.innerHTML = `<span data-tooltip="${escHtml(formatAbsTime(msg.created_at))}">${escHtml(formatDotDividerTime(msg.created_at))}</span>`;
      if (workStack) container.insertBefore(div, workStack);
      else container.appendChild(div);
    }

    // Keep only the latest user message's read receipt visible (clean iMessage style)
    if (msg.role === 'user') {
      container.querySelectorAll('.msg-read-receipt.is-read').forEach((el) => el.remove());
    }

    const el = buildMessageElement(msg, {
      isSide: false,
      isMain: true,
      isLatestMsg: true,
      isLastUser: msg.role === 'user',
    });
    if (workStack) container.insertBefore(el, workStack);
    else container.appendChild(el);

    // Atomically update working stack in the EXACT same frame (zero up-then-down jump!)
    if (typeof nextFrontdeskBusy === 'boolean') state.frontdeskBusy = nextFrontdeskBusy;
    if (Array.isArray(nextDotBgJobs)) state.dotBgJobs = nextDotBgJobs;
    renderDotWorkingStack(container);

    if (stream && (forceScroll || wasNearBottom)) {
      if (forceScroll) {
        smoothScrollChatToBottom(stream, { holdMs: 1100 });
      } else {
        requestAnimationFrame(() => {
          stream.scrollTo({ top: stream.scrollHeight, behavior: 'smooth' });
          updateScrollBottomBtn({ clearUnread: true });
        });
      }
    } else if (stream) {
      updateScrollBottomBtn({ markUnread: true });
    }
  }

  const INITIAL_MSG_LIMIT = 6;
  const LOAD_MORE_LIMIT = 10;
  let _lastChatScrollTop = 0;
  let _chatTouching = false;
  let _chatTouchEndWaiters = [];

  function waitForChatTouchRelease(maxWaitMs = 900) {
    if (!_chatTouching) return Promise.resolve();
    return new Promise((resolve) => {
      let done = false;
      const finish = () => {
        if (done) return;
        done = true;
        clearTimeout(timer);
        resolve();
      };
      const timer = setTimeout(finish, maxWaitMs);
      _chatTouchEndWaiters.push(finish);
    });
  }

  function applyScrollTopHardLock(stream, targetTop) {
    if (!stream) return;
    const clamped = Math.max(0, Math.round(targetTop));
    if (isMobileTouchInput()) {
      // Cancel active iOS/WebKit inertial momentum & rubber-band scroll so the compositor
      // cannot overwrite our restored scrollTop back to 0 on the next frame!
      const prevOv = stream.style.overflowY;
      stream.style.overflowY = 'hidden';
      void stream.offsetHeight;
      stream.scrollTop = clamped;
      stream.style.overflowY = prevOv;
    }
    stream.scrollTop = clamped;
    _lastChatScrollTop = stream.scrollTop;
  }

  function cacheConvMessages(convId) {
    if (!convId || convId === DRAFT_CONV_ID) return;
    if (state.convMsgCache.size > 30) {
      const oldestKey = state.convMsgCache.keys().next().value;
      if (oldestKey && oldestKey !== convId) state.convMsgCache.delete(oldestKey);
    }
    let streamSnap = null;
    if (Array.isArray(state.streamingBlocks) && state.streamingBlocks.length > 0) {
      try {
        streamSnap = JSON.parse(JSON.stringify(state.streamingBlocks));
      } catch {
        streamSnap = state.streamingBlocks.slice();
      }
    }
    state.convMsgCache.set(convId, {
      messages: state.activeMessages.slice(-24),
      hasMore: state.hasMoreMessages || state.activeMessages.length > 24,
      oldestCursor: state.activeMessages.length > 24
        ? (state.activeMessages[state.activeMessages.length - 24]?.rowid || state.oldestMsgCursor)
        : state.oldestMsgCursor,
      totalCount: state.totalMsgCount,
      streamingBlocks: streamSnap,
      externalRunning: Boolean(state.externalRunning),
    });
  }

  function syncLoadEarlierBar(container) {
    if (!container) return;
    let bar = container.querySelector(':scope > .load-earlier-bar');
    if (!state.hasMoreMessages) {
      if (bar) bar.remove();
      return;
    }
    if (!bar) {
      bar = document.createElement('div');
      bar.className = 'load-earlier-bar';
      container.prepend(bar);
    }
    const remaining = Math.max(0, (state.totalMsgCount || 0) - state.activeMessages.length);
    bar.innerHTML = '';
    if (state.loadingEarlier) {
      bar.innerHTML = `<button type="button" class="load-earlier-btn" disabled><span class="activity-spinner"></span><span>正在加载更早消息...</span></button>`;
    } else {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'load-earlier-btn';
      btn.textContent = `↑ 加载更早消息${remaining > 0 ? `（还有 ${remaining} 条）` : ''}`;
      btn.onclick = () => loadEarlierMessages({ manual: true });
      bar.appendChild(btn);
    }
  }

  function renderLoadEarlierBar(container) {
    syncLoadEarlierBar(container);
  }

  async function loadEarlierMessages({ keepBottom = false, manual = false } = {}) {
    const convId = state.activeConvId;
    if (!convId || convId === DRAFT_CONV_ID || !state.hasMoreMessages || state.loadingEarlier || !state.oldestMsgCursor) return;
    if (!manual && !keepBottom && Date.now() < (state.suppressAutoLoadUntil || 0)) return;
    state.loadingEarlier = true;
    const container = $('messages-container');
    syncLoadEarlierBar(container);
    try {
      const data = await api(`/api/conversations/${convId}?limit=${LOAD_MORE_LIMIT}&before=${encodeURIComponent(state.oldestMsgCursor)}`);
      if (state.activeConvId !== convId) {
        state.loadingEarlier = false;
        return;
      }
      const older = data.messages || [];
      const existingIds = new Set(state.activeMessages.map((m) => m.id));
      const existingFps = new Set(state.activeMessages.map(msgContentFingerprint).filter(Boolean));
      const fresh = older.filter((m) => {
        if (existingIds.has(m.id)) return false;
        const fp = msgContentFingerprint(m);
        if (fp && existingFps.has(fp)) return false;
        return true;
      });

      state.hasMoreMessages = Boolean(data.hasMore);
      if (data.oldestCursor && data.oldestCursor !== state.oldestMsgCursor) {
        state.oldestMsgCursor = data.oldestCursor;
      } else if (!fresh.length) {
        // Cursor did not advance and no new messages arrived — prevent infinite reload loop
        state.hasMoreMessages = false;
      }
      state.totalMsgCount = data.totalCount || state.totalMsgCount;

      const stream = $('chat-stream');
      if (fresh.length > 0) {
        // On touch devices, wait until the user lifts their finger before mutating DOM above viewport,
        // otherwise iOS UIScrollView snaps the active drag straight to scrollTop = 0 (top of new batch).
        if (isMobileTouchInput() && !keepBottom && _chatTouching) {
          await waitForChatTouchRelease(1000);
          if (state.activeConvId !== convId) {
            state.loadingEarlier = false;
            return;
          }
        }
        state.activeMessages = [...fresh, ...state.activeMessages];

        // Capture exact visual anchor RIGHT BEFORE mutating the DOM (never stale from before await!)
        let anchorEl = null;
        let anchorBeforeTop = 0;
        const prevScrollHeight = stream ? stream.scrollHeight : 0;
        const prevScrollTop = stream ? Math.max(0, stream.scrollTop) : 0;
        if (stream && container && !keepBottom) {
          const streamRect = stream.getBoundingClientRect();
          const msgEls = container.querySelectorAll(':scope > .msg');
          for (const el of msgEls) {
            const r = el.getBoundingClientRect();
            if (r.bottom > streamRect.top + 4) {
              anchorEl = el;
              anchorBeforeTop = r.top;
              break;
            }
          }
          if (!anchorEl && msgEls.length) {
            anchorEl = msgEls[0];
            anchorBeforeTop = anchorEl.getBoundingClientRect().top;
          }
        }

        // Incremental DOM prepend: preserve ALL existing message nodes (zero innerHTML wipe, zero layout jank!)
        const conv = getActiveConv();
        const isMainDot = Boolean(conv && conv.is_main);
        const canPrependInPlace = Boolean(container && container.querySelector(':scope > .msg'));
        if (canPrependInPlace) {
          const frag = document.createDocumentFragment();
          let lastDividerAnchorTs = 0;
          let lastUserPromptText = '';
          const prependedImgs = [];
          fresh.forEach((m) => {
            if (m.role === 'user') {
              const uTxt = (m.blocks || [])
                .filter((b) => b && b.type === 'text')
                .map((b) => b.text || '')
                .join(' ')
                .replace(/\s+/g, ' ')
                .trim();
              if (uTxt) lastUserPromptText = uTxt;
            }
            if (isMainDot && m.created_at && shouldShowDotTimeDivider(lastDividerAnchorTs, m.created_at)) {
              const div = document.createElement('div');
              div.className = 'dot-time-divider msg-prepend-in';
              div.dataset.ts = String(m.created_at);
              div.innerHTML = `<span data-tooltip="${escHtml(formatAbsTime(m.created_at))}">${escHtml(formatDotDividerTime(m.created_at))}</span>`;
              frag.appendChild(div);
              lastDividerAnchorTs = m.created_at;
            }
            const el = buildMessageElement(m, {
              isSide: false,
              isMain: isMainDot,
              isLatestMsg: false,
              isLastUser: false,
              turnPrompt: m.role === 'assistant' ? lastUserPromptText : '',
            });
            el.classList.add('msg-prepend-in');
            el.querySelectorAll('img').forEach((img) => {
              if (!img.complete) prependedImgs.push(img);
            });
            frag.appendChild(el);
          });

          const bar = container.querySelector(':scope > .load-earlier-bar');
          const firstContentNode = bar ? bar.nextSibling : container.firstChild;
          // Remove redundant time divider on the old first message if it belongs to the same time bucket
          if (
            isMainDot
            && lastDividerAnchorTs
            && firstContentNode
            && firstContentNode.nodeType === 1
            && firstContentNode.classList?.contains('dot-time-divider')
          ) {
            const existingTs = Number(firstContentNode.dataset.ts || 0);
            if (existingTs && !shouldShowDotTimeDivider(lastDividerAnchorTs, existingTs)) {
              firstContentNode.remove();
            }
          }
          const insertBeforeNode = bar ? bar.nextSibling : container.firstChild;
          container.insertBefore(frag, insertBeforeNode);
          state.loadingEarlier = false;
          syncLoadEarlierBar(container);

          // Restore exact sub-pixel visual position AND cancel any residual iOS momentum scroll
          if (stream) {
            if (keepBottom) {
              applyScrollTopHardLock(stream, stream.scrollHeight);
            } else if (anchorEl && anchorEl.isConnected) {
              const shift = anchorEl.getBoundingClientRect().top - anchorBeforeTop;
              const targetTop = Math.max(0, Math.max(0, stream.scrollTop) + shift);
              applyScrollTopHardLock(stream, targetTop);

              // 3-frame post-paint anchor guard: if WebKit's compositor tries to snap scrollTop back to 0
              // on the next frames (and the user hasn't started a new touch/wheel), snap right back to anchor!
              let userInteracted = false;
              const markInteracted = () => { userInteracted = true; };
              stream.addEventListener('touchstart', markInteracted, { passive: true, once: true });
              stream.addEventListener('wheel', markInteracted, { passive: true, once: true });
              const guardAnchor = (framesLeft) => {
                if (framesLeft <= 0 || userInteracted || _chatTouching || !anchorEl.isConnected || state.activeConvId !== convId) {
                  stream.removeEventListener('touchstart', markInteracted);
                  stream.removeEventListener('wheel', markInteracted);
                  return;
                }
                const curShift = anchorEl.getBoundingClientRect().top - anchorBeforeTop;
                if (Math.abs(curShift) > 1.5) {
                  applyScrollTopHardLock(stream, Math.max(0, stream.scrollTop) + curShift);
                }
                requestAnimationFrame(() => guardAnchor(framesLeft - 1));
              };
              requestAnimationFrame(() => guardAnchor(3));
            } else {
              const delta = stream.scrollHeight - prevScrollHeight;
              applyScrollTopHardLock(stream, prevScrollTop + delta);
            }
            updateScrollBottomBtn();
          }

          // Compensate if any prepended image finishes loading asynchronously above the viewport anchor
          if (prependedImgs.length && stream && anchorEl && !keepBottom) {
            const deadline = Date.now() + 2000;
            prependedImgs.forEach((img) => {
              img.addEventListener('load', () => {
                if (Date.now() > deadline || !anchorEl.isConnected || state.activeConvId !== convId) return;
                const aRect = anchorEl.getBoundingClientRect();
                const iRect = img.getBoundingClientRect();
                if (iRect.bottom <= aRect.top + 4) {
                  const deltaH = img.getBoundingClientRect().height;
                  if (deltaH > 0) {
                    stream.scrollTop += deltaH;
                    _lastChatScrollTop = stream.scrollTop;
                  }
                }
              }, { once: true });
            });
          }
        } else {
          state.loadingEarlier = false;
          renderMessages(false);
          if (stream) {
            if (keepBottom) {
              applyScrollTopHardLock(stream, stream.scrollHeight);
            } else {
              const delta = stream.scrollHeight - prevScrollHeight;
              applyScrollTopHardLock(stream, prevScrollTop + delta);
            }
            updateScrollBottomBtn();
          }
        }
      } else {
        state.loadingEarlier = false;
        syncLoadEarlierBar(container);
      }

      // Cooldown prevents residual inertial momentum from cascading another batch
      state.suppressAutoLoadUntil = Date.now() + 550;
      cacheConvMessages(convId);
    } catch (e) {
      state.loadingEarlier = false;
      syncLoadEarlierBar(container);
      toast(`加载历史消息失败：${e.message}`);
    }
  }

  // ===== STICKY-BOTTOM READING LOCK & FLOATING SCROLL-TO-BOTTOM BUTTON =====
  let _bgChatAnchor = null;
  let _liveChatAnchor = null;
  let _liveAnchorTimer = null;
  let _userScrolledSinceResume = false;

  function captureChatReadingAnchor(streamEl = $('chat-stream'), { bottomThreshold = 16 } = {}) {
    if (!streamEl || !state.activeConvId || state.activeConvId === DRAFT_CONV_ID) return null;
    if (streamEl.clientHeight <= 0 || streamEl.scrollHeight <= 0) return null;
    const distFromBottom = Math.max(0, streamEl.scrollHeight - streamEl.scrollTop - streamEl.clientHeight);
    const atBottom = distFromBottom <= bottomThreshold || Date.now() < (state.autoScrollUntil || 0);
    const anchor = {
      convId: state.activeConvId,
      atBottom,
      scrollTop: streamEl.scrollTop,
      distFromBottom,
      clientHeight: streamEl.clientHeight,
      scrollHeight: streamEl.scrollHeight,
      msgId: '',
      msgFp: '',
      msgOffsetTop: 0,
      ts: Date.now(),
    };
    if (!atBottom) {
      const sRect = streamEl.getBoundingClientRect();
      const nodes = streamEl.querySelectorAll('#messages-container > .msg');
      for (const el of nodes) {
        const r = el.getBoundingClientRect();
        if (r.bottom > sRect.top + 8) {
          anchor.msgId = el.dataset.msgId || '';
          anchor.msgFp = el.dataset.msgFp || '';
          anchor.msgOffsetTop = r.top - sRect.top;
          break;
        }
      }
    }
    return anchor;
  }

  function restoreChatReadingAnchor(anchor, streamEl = $('chat-stream')) {
    if (!anchor || !streamEl || anchor.convId !== state.activeConvId) return false;
    if (anchor.atBottom) {
      streamEl.scrollTop = streamEl.scrollHeight;
      _lastChatScrollTop = streamEl.scrollTop;
      updateScrollBottomBtn({ clearUnread: true });
      return true;
    }
    let targetEl = null;
    if (anchor.msgId) {
      targetEl = streamEl.querySelector(`#messages-container > .msg[data-msg-id="${CSS.escape(anchor.msgId)}"]`);
    }
    if (!targetEl && anchor.msgFp) {
      const nodes = streamEl.querySelectorAll('#messages-container > .msg');
      for (const el of nodes) {
        if (el.dataset.msgFp === anchor.msgFp) {
          targetEl = el;
          break;
        }
      }
    }
    if (targetEl) {
      const sRect = streamEl.getBoundingClientRect();
      const eRect = targetEl.getBoundingClientRect();
      const delta = (eRect.top - sRect.top) - anchor.msgOffsetTop;
      if (Math.abs(delta) > 0.5) {
        streamEl.scrollTop = Math.max(0, streamEl.scrollTop + delta);
      }
      _lastChatScrollTop = streamEl.scrollTop;
      return true;
    }
    streamEl.scrollTop = Math.max(0, anchor.scrollTop);
    _lastChatScrollTop = streamEl.scrollTop;
    return true;
  }

  function isChatStreamNearBottom(streamEl, threshold = 84) {
    if (!streamEl) return true;
    if (Date.now() < (state.autoScrollUntil || 0)) return true;
    const dist = streamEl.scrollHeight - streamEl.scrollTop - streamEl.clientHeight;
    return dist <= threshold;
  }

  function smoothScrollChatToBottom(streamEl = $('chat-stream'), { holdMs = 950 } = {}) {
    if (!streamEl) return;
    state.autoScrollUntil = Math.max(state.autoScrollUntil || 0, Date.now() + holdMs);
    const run = () => {
      if (!streamEl) return;
      if (streamEl.scrollTo) {
        streamEl.scrollTo({ top: streamEl.scrollHeight, behavior: 'smooth' });
      } else {
        streamEl.scrollTop = streamEl.scrollHeight;
      }
      updateScrollBottomBtn({ clearUnread: true });
    };
    requestAnimationFrame(() => {
      run();
      // Second frame catches late height expansion (pop-in bubble, read receipt, or image layout)
      requestAnimationFrame(() => {
        if (Date.now() < (state.autoScrollUntil || 0)) run();
      });
    });
  }

  function hasActiveBottomTask() {
    const conv = getActiveConv();
    if (!conv || conv.id === DRAFT_CONV_ID) return false;
    if (conv.is_main) {
      const awaitingFd = Date.now() < (state.awaitingFrontdeskUntil || 0);
      return Boolean(
        awaitingFd
        || state.frontdeskBusy
        || state.dotStreamingText
        || dotStream.pendingDone
        || (state.dotBgJobs && state.dotBgJobs.length > 0)
      );
    }
    return Boolean(state.streamingBlocks || state.externalRunning || isRunningStatus(conv.status));
  }

  function updateScrollBottomBtn({ markUnread = false, clearUnread = false } = {}) {
    const btn = $('btn-scroll-bottom');
    const dot = $('scroll-bottom-dot');
    const stream = $('chat-stream');
    if (!btn || !stream) return;
    const dist = stream.scrollHeight - stream.scrollTop - stream.clientHeight;
    const running = hasActiveBottomTask();
    const farFromBottom = dist > (running ? 90 : 150);
    btn.classList.toggle('hidden', !farFromBottom);
    btn.classList.toggle('is-running', Boolean(farFromBottom && running));
    btn.title = (farFromBottom && running) ? '底部有任务正在运行，点击滚动到底部' : '回到底部查看最新消息';
    if (dot) {
      if (clearUnread || !farFromBottom || running) {
        dot.classList.add('hidden');
      } else if (markUnread && farFromBottom) {
        dot.classList.remove('hidden');
      }
    }
  }

  // ===== CHAT STREAM RENDER =====
  function renderMessages(scrollBottom = true, smoothScroll = false, forceScroll = false) {
    const conv = getActiveConv();
    const container = $('messages-container');
    const stream = $('chat-stream');
    const empty = $('empty-state');
    const isMainDot = Boolean(conv && conv.is_main);
    container.classList.toggle('is-dot-chat', isMainDot);

    // Snapshot user's exact reading anchor BEFORE rebuilding DOM so updates NEVER yank a reading user!
    const prevScrollTop = stream ? stream.scrollTop : 0;
    const readingAnchor = stream ? captureChatReadingAnchor(stream, { bottomThreshold: 84 }) : null;
    const wasNearBottom = Boolean(readingAnchor ? readingAnchor.atBottom : isChatStreamNearBottom(stream));

    if (state.loadingConv && state.activeMessages.length === 0 && !state.streamingBlocks) {
      empty.classList.add('hidden');
      renderPreChatBar(conv);
      container.innerHTML = `
        <div class="chat-loading-state">
          <div class="chat-loading-spinner"></div>
          <span>正在加载对话...</span>
        </div>
      `;
      updateScrollBottomBtn({ clearUnread: true });
      return;
    }

    const allMsgs = state.activeMessages.map((m) => ({ ...m }));
    const isConvActivelyRunning = Boolean(
      state.externalRunning
      || (conv && !conv.is_main && conv.status === 'running')
    );
    if (state.streamingBlocks) {
      allMsgs.push({ id: '__streaming__', role: 'assistant', source: 'chat', blocks: state.streamingBlocks, meta: {}, streaming: true });
    } else if (isConvActivelyRunning && allMsgs.length > 0) {
      const tail = allMsgs[allMsgs.length - 1];
      if (tail.role === 'assistant') {
        const nonMeta = (tail.blocks || []).filter((b) => b.type !== 'meta');
        const endsWithText = nonMeta.length > 0 && nonMeta[nonMeta.length - 1].type === 'text';
        if (!endsWithText) {
          tail.streaming = true;
        } else {
          allMsgs.push({ id: '__ext_streaming__', role: 'assistant', source: 'chat', blocks: [], meta: {}, streaming: true });
        }
      } else if (tail.role === 'user') {
        allMsgs.push({ id: '__ext_streaming__', role: 'assistant', source: 'chat', blocks: [], meta: {}, streaming: true });
      }
    }
    empty.classList.toggle('hidden', allMsgs.length > 0);
    if (allMsgs.length === 0 && conv) {
      $('empty-logo-slot').innerHTML = cliLogoHtml(conv.cli_type, conv.is_main);
      $('empty-title').textContent = conv.is_main ? '随时准备出发，下一步想做什么？' : getSessionGreeting();
      $('empty-hint').textContent = '';
    }
    renderPreChatBar(conv);
    renderReplyBar();
    renderMessageList(container, allMsgs, { isSide: false, isMain: isMainDot });
    if (isMainDot && dotStream.pendingDone) {
      // The final message is already in state.activeMessages and was just rendered above —
      // clear pending stream state cleanly so we NEVER mount a phantom empty gray bubble underneath it!
      resetDotStreamRunner();
      state.dotStreamingText = '';
    } else if (isMainDot && state.dotStreamingText) {
      const shown = dotStream.shownLen > 0 ? dotStream.target.slice(0, dotStream.shownLen) : state.dotStreamingText;
      if (shown && shown.trim()) {
        paintDotStreamSlice(shown, { isFirst: false });
      }
      updateLiveDotStreamBubble(state.dotStreamingText, { first: false, nextFrontdeskBusy: false });
    }
    if (isMainDot) renderDotWorkingStack(container);
    if (!isMainDot && !state.streamingBlocks && conv && conv.status === 'waiting') {
      const wb = document.createElement('div');
      wb.className = 'agy-waiting-banner';
      wb.innerHTML = `
        <span class="agy-waiting-dot"></span>
        <div class="agy-waiting-banner-body">
          <div class="agy-waiting-banner-title">等待后台任务 / 定时唤醒中</div>
          <div class="agy-waiting-banner-sub">当前轮次已暂停等待后台任务完成，完成后将自动唤醒继续执行；你也可以随时直接发消息</div>
        </div>
      `;
      container.appendChild(wb);
    }
    renderLoadEarlierBar(container);

    if (stream) {
      const shouldJump = forceScroll || (scrollBottom && wasNearBottom);
      if (shouldJump) {
        if (smoothScroll && stream.scrollTo) {
          // Keep previous viewport position right before starting smooth glide so DOM rebuild never teleports
          if (forceScroll && prevScrollTop > 0) {
            stream.scrollTop = prevScrollTop;
          }
          smoothScrollChatToBottom(stream, { holdMs: forceScroll ? 1100 : 650 });
        } else {
          stream.scrollTop = stream.scrollHeight;
          updateScrollBottomBtn({ clearUnread: true });
        }
      } else {
        // Lock user's exact reading anchor pixel-accurately (handles native UUID re-seeding & bottom collapse!)
        if (!restoreChatReadingAnchor(readingAnchor, stream)) {
          stream.scrollTop = prevScrollTop;
        }
        updateScrollBottomBtn({ markUnread: Boolean(scrollBottom) });
      }
      _lastChatScrollTop = stream.scrollTop;
    }
  }

  // Unified single-DOM receipt markup: transitioning Sent -> Read toggles `.is-read` purely via GPU transitions
  // (1st tick stays rock-solid, 2nd tick glides beside it, label crossfades cleanly — ZERO innerHTML swap or flicker!)
  function getUnifiedReceiptHtml() {
    const sent = escHtml(_t('msg.sent', '已发送'));
    const read = escHtml(_t('msg.read', '已读'));
    return `<svg class="rc-check-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path class="rc-tick-1" pathLength="1" d="M18 6 7 17l-5-5"/><path class="rc-tick-2" pathLength="1" d="m22 10-7.5 7.5L13 16"/></svg><span class="rc-label-stack"><span class="rc-txt rc-txt-sent">${sent}</span><span class="rc-txt rc-txt-read">${read}</span></span>`;
  }

  function pruneExpandedDotJobs(jobs) {
    const liveIds = new Set((jobs || []).map((j) => j.id));
    for (const id of Array.from(state.expandedDotJobs)) {
      if (!liveIds.has(id)) state.expandedDotJobs.delete(id);
    }
  }

  function applyDotBgJobsState(nextJobs, nextFrontdeskBusy, { dropJobId = '', nextRecentDone = undefined } = {}) {
    if (Array.isArray(nextJobs)) {
      state.dotBgJobs = dropJobId ? nextJobs.filter((j) => j.id !== dropJobId) : nextJobs;
    } else if (dropJobId) {
      state.dotBgJobs = (state.dotBgJobs || []).filter((j) => j.id !== dropJobId);
    }
    if (dropJobId) state.expandedDotJobs.delete(dropJobId);
    pruneExpandedDotJobs(state.dotBgJobs);
    if (Array.isArray(nextRecentDone)) {
      state.dotRecentDone = nextRecentDone;
    }
    if (typeof nextFrontdeskBusy === 'boolean') {
      state.frontdeskBusy = nextFrontdeskBusy;
    }
    updateTopbarReportButton();
  }

  function extractClientTldr(text) {
    const lines = [];
    let inCode = false;
    for (const rawLn of String(text || '').split('\n')) {
      const s = rawLn.trim();
      if (s.startsWith('```')) { inCode = !inCode; continue; }
      if (inCode || !s) continue;
      const clean = s.replace(/^#+\s*/, '');
      lines.push(clean);
      if (lines.join('\n').length >= 210 || lines.length >= 3) break;
    }
    return lines.join('\n').slice(0, 250);
  }

  function buildReportItemFromMsg(m, fullText) {
    const meta = m.meta || {};
    return {
      id: String(meta.bg_job_id || meta.linked_conv_id || m.id),
      msg_id: m.id,
      title: String(meta.bg_job_title || meta.linked_conv_title || meta.title || '任务报告').replace(/\s*·\s*(已完成|执行失败)$/, ''),
      emoji: meta.emoji || (meta.error || meta.kind === 'session_error' ? '⚠️' : '✨'),
      cli_type: meta.cli_type || 'agy',
      elapsed: meta.elapsed || 0,
      tool_count: meta.tool_count || 0,
      linked_conv_id: meta.linked_conv_id || '',
      trigger_msg_id: meta.trigger_msg_id || '',
      trigger_preview: meta.trigger_preview || '',
      tldr: meta.tldr || extractClientTldr(fullText),
      full_text: fullText,
      ok: !meta.error && meta.kind !== 'session_error',
      created_at: m.created_at || 0,
    };
  }

  function persistSeenDoneTasks() {
    const arr = Array.from(state.seenDoneTaskIds).slice(-160);
    localStorage.setItem('pa_seen_done_tasks', JSON.stringify(arr));
  }

  function syncSeenDoneIdsToServer(ids, markAll = false) {
    const clean = (ids || []).map((x) => String(x || '').trim()).filter(Boolean);
    if (!clean.length && !markAll) return;
    api('/api/dot/inbox/seen', {
      method: 'POST',
      body: JSON.stringify({ ids: clean, all: Boolean(markAll) }),
    }).then((res) => {
      if (res && Array.isArray(res.dotSeenDoneIds)) {
        res.dotSeenDoneIds.forEach((id) => state.seenDoneTaskIds.add(String(id)));
        persistSeenDoneTasks();
      }
    }).catch(() => {});
  }

  function applyServerSeenDoneIds(serverIds, { migrateLocal = false } = {}) {
    if (!Array.isArray(serverIds)) return;
    const serverSet = new Set(serverIds.map((x) => String(x || '').trim()).filter(Boolean));
    let changed = false;
    serverSet.forEach((id) => {
      if (!state.seenDoneTaskIds.has(id)) {
        state.seenDoneTaskIds.add(id);
        changed = true;
      }
    });
    if (migrateLocal) {
      // One-time upward migration for browsers that marked items read in localStorage before server sync existed
      const localOnly = Array.from(state.seenDoneTaskIds).filter((id) => !serverSet.has(id));
      if (localOnly.length) {
        syncSeenDoneIdsToServer(localOnly, false);
      }
    }
    if (changed) {
      persistSeenDoneTasks();
      updateTopbarReportButton();
      renderDotJobsTray();
      if (state.reportDrawerOpen) renderReportDrawer();
    }
  }

  function markDoneTaskSeen(taskId) {
    if (!taskId) return;
    const sid = String(taskId);
    state.seenDoneTaskIds.add(sid);
    persistSeenDoneTasks();
    syncSeenDoneIdsToServer([sid], false);
    updateTopbarReportButton();
    renderDotJobsTray();
  }

  function markAllDoneTasksSeen() {
    const ids = (state.dotRecentDone || []).map((it) => String(it.id)).filter(Boolean);
    ids.forEach((id) => state.seenDoneTaskIds.add(id));
    persistSeenDoneTasks();
    syncSeenDoneIdsToServer(ids, true);
    updateTopbarReportButton();
    renderDotJobsTray();
  }

  function updateTopbarReportButton() {
    const btn = $('btn-open-report-drawer');
    const badge = $('report-drawer-badge');
    if (!btn) return;
    const conv = getActiveConv();
    const list = state.dotRecentDone || [];
    const unseen = list.filter((it) => !state.seenDoneTaskIds.has(String(it.id))).length;
    btn.classList.toggle('hidden', !conv || !conv.is_main || list.length === 0);
    btn.classList.toggle('active', Boolean(state.reportDrawerOpen));
    if (badge) {
      badge.textContent = String(unseen);
      badge.classList.toggle('hidden', unseen === 0);
    }
  }

  // ===== RIGHT RICH PREVIEW DRAWER (Images / HTML / Markdown / SVG / PDF / Media) =====
  function hashShortStr(str) {
    let h = 2166136261;
    const s = String(str || '');
    for (let i = 0; i < Math.min(s.length, 4000); i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return (h >>> 0).toString(36);
  }

  function toLocalRawUrl(absPath) {
    const clean = String(absPath || '').trim().replace(/^file:\/\//i, '').replace(/^\/+/, '');
    if (!clean) return '';
    return '/api/local-raw/' + clean.split('/').map((seg) => encodeURIComponent(seg)).join('/');
  }

  function rewriteLocalAssetSrc(rawSrc, baseDir = '') {
    const s = String(rawSrc || '').trim();
    if (!s || s.startsWith('data:') || s.startsWith('blob:') || s.startsWith('/api/') || s.startsWith('/static/')) {
      return s;
    }
    if (/^https?:\/\//i.test(s)) return s;
    if (/^file:\/\//i.test(s)) {
      const parsed = parseFileLinkHref(s, baseDir);
      return parsed?.path ? toLocalRawUrl(parsed.path) : s;
    }
    if (s.startsWith('~/')) {
      const home = getHomeDir();
      if (home && home.startsWith('/')) return toLocalRawUrl(home.replace(/\/+$/, '') + s.slice(1));
    }
    if (s.startsWith('/') && ((getHomeDir().startsWith('/') && s.startsWith(getHomeDir() + '/')) || s.startsWith('/home/') || s.startsWith('/Users/') || s.startsWith('/data00/'))) {
      return toLocalRawUrl(s);
    }
    const cleanBase = resolveLocalBaseDir(baseDir);
    if (cleanBase && !s.startsWith('/')) {
      let cleanRel = s.split('#')[0].split('?')[0];
      try { cleanRel = decodeURIComponent(cleanRel); } catch {}
      const joined = joinNormalizedLocalPath(cleanBase, cleanRel);
      if (joined) return toLocalRawUrl(joined);
    }
    return s;
  }

  function detectPreviewKind(target, isRemote = false) {
    const raw = String(target || '').trim();
    if (!raw) return '';
    let pathPart = raw;
    let host = '';
    if (isRemote) {
      if (!/^https?:\/\//i.test(raw)) return '';
      try {
        const u = new URL(raw);
        pathPart = u.pathname || '';
        host = (u.hostname || '').toLowerCase();
      } catch {
        return '';
      }
      if (host.endsWith('.preview.local')) return 'html';
    } else {
      pathPart = raw.split('#')[0].split('?')[0];
    }
    const base = pathPart.split('/').pop() || '';
    const dot = base.lastIndexOf('.');
    const ext = dot >= 0 ? base.slice(dot + 1).toLowerCase() : '';
    if (['png', 'jpg', 'jpeg', 'webp', 'gif', 'avif', 'bmp', 'ico'].includes(ext)) return 'image';
    if (ext === 'svg') return 'svg';
    if (ext === 'html' || ext === 'htm') return 'html';
    if (ext === 'md' || ext === 'mdx' || ext === 'markdown') return 'markdown';
    if (ext === 'pdf') return 'pdf';
    if (['mp4', 'webm', 'mov'].includes(ext)) return 'video';
    if (['mp3', 'wav', 'm4a', 'ogg'].includes(ext)) return 'audio';
    if (!isRemote && ['zip', 'tar', 'gz', 'tgz', 'bz2', 'xz', '7z', 'rar', 'blend', 'exr', 'fbx', 'glb', 'gltf', 'obj', 'usd', 'usdz', 'dmg', 'pkg', 'whl', 'bin', 'pt', 'pth', 'safetensors', 'onnx', 'npy', 'npz'].includes(ext)) return 'download';
    return '';
  }

  function getActivePreviewItem() {
    return (state.previewTabs || []).find((t) => t.id === state.activePreviewId) || null;
  }

  function syncPreviewExpandButton() {
    const btn = $('btn-pv-expand');
    if (!btn) return;
    const item = getActivePreviewItem();
    const isImage = Boolean(item && item.kind === 'image' && item.url);
    const isExpanded = !isImage && Boolean(state.previewWide);
    btn.classList.toggle('is-expanded', isExpanded);
    btn.classList.toggle('active', isExpanded);
    btn.setAttribute('aria-pressed', isExpanded ? 'true' : 'false');
    btn.title = isImage ? '全屏大图查看' : (isExpanded ? '收缩恢复默认宽度' : '宽屏展开');
  }

  function normalizeHomePath(p) {
    return String(p || '').trim().replace(/\/+$/, '') || '/';
  }

  function getConvWorkspaceRoot() {
    const conv = getActiveConv();
    const raw = String((conv && conv.cwd) || '').trim().replace(/\/+$/, '');
    if (raw && raw.startsWith('/')) return normalizeHomePath(raw);
    return getHomeDir();
  }

  function renderFilesPathBar(rootDir) {
    const trail = $('pv-path-trail');
    const homeBtn = $('btn-pv-home-cwd');
    if (!trail) return;
    const cleanRoot = normalizeHomePath(rootDir || getConvWorkspaceRoot());
    const convCwd = getConvWorkspaceRoot();
    if (homeBtn) {
      homeBtn.classList.toggle('hidden', cleanRoot === convCwd);
      homeBtn.title = `回到当前对话目录：${convCwd}`;
    }

    // Build clickable hierarchy segments (collapse home prefix into `~` for clean display)
    const segs = [];
    let prefix = '';
    const homePref = getHomeDir().replace(/\/+$/, '');
    const homePrefixes = homePref && homePref !== '~' ? [homePref] : [];
    const matchedHome = homePrefixes.find((hp) => cleanRoot === hp || cleanRoot.startsWith(hp + '/'));
    if (matchedHome) {
      segs.push({ label: '~', path: matchedHome, isHome: true });
      prefix = matchedHome;
      const rest = cleanRoot.slice(matchedHome.length).split('/').filter(Boolean);
      let acc = matchedHome;
      rest.forEach((part) => {
        acc = `${acc}/${part}`;
        segs.push({ label: part, path: acc, isHome: false });
      });
    } else {
      segs.push({ label: '/', path: '/', isHome: false });
      const parts = cleanRoot.split('/').filter(Boolean);
      let acc = '';
      parts.forEach((part) => {
        acc = `${acc}/${part}`;
        segs.push({ label: part, path: acc, isHome: false });
      });
    }

    trail.innerHTML = '';
    const homeSvg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9.5"/></svg>';
    const chevSvg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 6 15 12 9 18"/></svg>';
    segs.forEach((seg, idx) => {
      if (idx > 0) {
        const sep = document.createElement('span');
        sep.className = 'pv-path-sep';
        sep.setAttribute('aria-hidden', 'true');
        sep.innerHTML = chevSvg;
        trail.appendChild(sep);
      }
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pv-path-seg' + (idx === segs.length - 1 ? ' is-current' : '');
      btn.title = `切换到目录：${seg.path}`;
      btn.innerHTML = seg.isHome ? `${homeSvg}<span>~</span>` : `<span>${escHtml(seg.label)}</span>`;
      btn.onclick = () => navigateFilesRoot(seg.path);
      trail.appendChild(btn);
    });
    requestAnimationFrame(() => {
      trail.scrollLeft = trail.scrollWidth;
    });
  }

  async function navigateFilesRoot(targetPath, { forceRefresh = false } = {}) {
    const clean = String(targetPath || getConvWorkspaceRoot()).replace(/\/+$/, '') || '/';
    state.previewTreeOpen = true;
    state.previewTreeRoot = clean;
    state.previewExpandedDirs = new Set();
    renderFilesPathBar(clean);
    await syncPreviewExplorerForItem(getActivePreviewItem(), forceRefresh, {
      autoExpandAncestors: false,
      explicitRoot: clean,
    });
    if (!getActivePreviewItem()) {
      renderFilesEmptyStage(clean);
    }
  }

  function renderFilesTabBar() {
    const tabsEl = $('pv-tabs');
    if (!tabsEl) return;
    tabsEl.innerHTML = '';
    const tabs = state.previewTabs || [];
    tabs.forEach((tb) => {
      const el = document.createElement('div');
      const isEmpty = tb.kind === 'empty';
      el.className = 'pv-tab' + (tb.id === state.activePreviewId ? ' active' : '') + (isEmpty ? ' is-empty-tab' : '');
      el.title = tb.filePath || tb.url || tb.title;
      const icoHtml = isEmpty
        ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>'
        : getFileIconHtml(tb.title);
      el.innerHTML = `<span class="pv-tab-ico">${icoHtml}</span><span class="pv-tab-name">${escHtml(tb.title)}</span><button type="button" class="pv-tab-x" title="关闭标签页">×</button>`;
      el.onmousedown = (e) => {
        if (e.button === 1) e.preventDefault();
      };
      el.onauxclick = (e) => {
        if (e.button === 1) {
          e.preventDefault();
          e.stopPropagation();
          closePreviewTab(tb.id);
        }
      };
      el.onclick = (e) => {
        if (e.target.closest('.pv-tab-x')) {
          e.stopPropagation();
          closePreviewTab(tb.id);
          return;
        }
        state.activePreviewId = tb.id;
        state.previewZoom = 0;
        renderPreviewDrawer({ autoExpandAncestors: true });
      };
      tabsEl.appendChild(el);
    });
    requestAnimationFrame(() => {
      const act = tabsEl.querySelector('.pv-tab.active');
      if (act) act.scrollIntoView({ inline: 'nearest', block: 'nearest' });
    });
  }

  function createNewEmptyPreviewTab() {
    const id = `empty:${Date.now()}:${Math.random().toString(36).slice(2, 6)}`;
    const tab = {
      id,
      kind: 'empty',
      title: '新标签页',
      subtitle: '',
      filePath: '',
      url: '',
      inlineContent: null,
      isRemote: false,
      mode: 'source',
      loadedText: null,
      ext: '',
      projectRoot: '',
      projectName: '',
      relPath: '',
      lineStart: 0,
      lineEnd: 0,
      truncated: false,
      binary: false,
      reloadNonce: 0,
    };
    state.previewTabs.push(tab);
    if (state.previewTabs.length > 12) state.previewTabs.shift();
    state.activePreviewId = id;
    state.previewZoom = 0;
    renderPreviewDrawer({ autoExpandAncestors: false });
  }

  function toLocalDownloadUrl(absPath, fallbackUrl = '') {
    const base = absPath ? toLocalRawUrl(absPath) : String(fallbackUrl || '').trim();
    if (!base) return '';
    return `${base}${base.includes('?') ? '&' : '?'}download=1`;
  }

  function triggerFileDownload(filePath, filename = '', fallbackUrl = '') {
    const dlUrl = toLocalDownloadUrl(filePath, fallbackUrl);
    if (!dlUrl) {
      toast('当前文件暂不支持下载');
      return;
    }
    const name = filename || (filePath ? filePath.split('/').filter(Boolean).pop() : '') || 'download';
    const link = document.createElement('a');
    link.href = dlUrl;
    link.download = name;
    link.style.display = 'none';
    document.body.appendChild(link);
    link.click();
    setTimeout(() => link.remove(), 200);
    toast(`开始下载：${name}`);
  }

  function triggerFolderDownload(dirPath, folderName) {
    if (!dirPath) return;
    const name = (folderName || dirPath.split('/').filter(Boolean).pop() || 'folder') + '.zip';
    const dlUrl = `/api/fs/download-dir?path=${encodeURIComponent(dirPath)}`;
    const link = document.createElement('a');
    link.href = dlUrl;
    link.download = name;
    link.style.display = 'none';
    document.body.appendChild(link);
    link.click();
    setTimeout(() => link.remove(), 200);
    toast(`正在打包并下载：${name}`);
  }

  let _pvUploadTargetDir = '';
  let _pvUploadTargetRel = '';
  let _pvActiveUpload = null;

  function setExplorerUploadBar(visible, text = '', pct = 0) {
    const bar = $('pv-upload-bar');
    const txt = $('pv-upload-bar-text');
    const fill = $('pv-upload-bar-fill');
    if (!bar) return;
    bar.classList.toggle('hidden', !visible);
    if (txt && text) txt.textContent = text;
    if (fill) fill.style.width = `${Math.max(0, Math.min(100, pct))}%`;
  }

  function triggerFolderUploadPicker(dirPath, opts = {}) {
    if (!dirPath) return;
    _pvUploadTargetDir = dirPath;
    _pvUploadTargetRel = opts.rel || '';
    const input = $(opts.directory ? 'pv-folder-dir-input' : 'pv-folder-upload-input');
    if (!input) return;
    input.value = '';
    input.click();
  }

  async function collectDroppedItems(dataTransfer) {
    const items = Array.from(dataTransfer?.items || []);
    const collected = [];
    const readEntry = (entry, prefix) => new Promise((resolve) => {
      if (!entry) return resolve();
      if (entry.isFile) {
        entry.file(
          (f) => {
            collected.push({ file: f, rel: prefix ? `${prefix}/${f.name}` : f.name });
            resolve();
          },
          () => resolve()
        );
      } else if (entry.isDirectory) {
        const reader = entry.createReader();
        const dirPrefix = prefix ? `${prefix}/${entry.name}` : entry.name;
        const readBatch = () => {
          reader.readEntries(
            async (entries) => {
              if (!entries || !entries.length) return resolve();
              for (const child of entries) {
                await readEntry(child, dirPrefix);
              }
              readBatch();
            },
            () => resolve()
          );
        };
        readBatch();
      } else {
        resolve();
      }
    });

    let usedEntries = false;
    for (const it of items) {
      if (it.kind === 'file' && typeof it.webkitGetAsEntry === 'function') {
        const entry = it.webkitGetAsEntry();
        if (entry) {
          usedEntries = true;
          await readEntry(entry, '');
        }
      }
    }
    if (!usedEntries) {
      const files = Array.from(dataTransfer?.files || []);
      for (const f of files) {
        collected.push({ file: f, rel: f.webkitRelativePath || f.name });
      }
    }
    return collected;
  }

  function uploadSingleFileToFolder(targetDir, file, relPath, onProgress) {
    const xhr = new XMLHttpRequest();
    const promise = new Promise((resolve, reject) => {
      const fname = file.name || 'upload.bin';
      const qs = new URLSearchParams({ dir: targetDir, name: fname });
      if (relPath && relPath.includes('/')) qs.set('rel', relPath);
      xhr.open('POST', `/api/fs/upload?${qs.toString()}`, true);
      xhr.withCredentials = true;
      xhr.setRequestHeader('Content-Type', 'application/octet-stream');
      xhr.setRequestHeader('X-File-Name', encodeURIComponent(fname));
      xhr.upload.onprogress = (ev) => {
        if (typeof onProgress === 'function' && ev.lengthComputable && ev.total > 0) {
          onProgress(Math.min(99, Math.round((ev.loaded / ev.total) * 100)));
        }
      };
      xhr.onload = () => {
        if (xhr.status === 401) {
          window.location.href = '/login';
          reject(new Error('Unauthorized'));
          return;
        }
        let data = {};
        try {
          data = JSON.parse(xhr.responseText || '{}');
        } catch {
          data = {};
        }
        if (xhr.status >= 200 && xhr.status < 300 && data.ok) {
          resolve(data);
        } else {
          reject(new Error(data.error || `上传失败 (${xhr.status})`));
        }
      };
      xhr.onerror = () => reject(new Error('网络错误，上传中断'));
      xhr.onabort = () => reject(Object.assign(new Error('已取消上传'), { aborted: true }));
      xhr.send(file);
    });
    return { promise, abort: () => xhr.abort() };
  }

  async function uploadFilesToFolder(targetDir, rawFiles, opts = {}) {
    if (!targetDir) return;
    const list = (rawFiles || [])
      .map((item) => (item && item.file ? item : { file: item, rel: item?.webkitRelativePath || item?.name || '' }))
      .filter((x) => x.file);
    if (!list.length) return;

    const session = { cancelled: false, abortCurrent: null };
    _pvActiveUpload = session;
    const total = list.length;
    let uploadedCount = 0;
    let lastName = '';
    const targetName = targetDir.split('/').filter(Boolean).pop() || targetDir;

    try {
      for (let i = 0; i < total; i++) {
        if (session.cancelled) break;
        const { file, rel } = list[i];
        const label = total > 1 ? `(${i + 1}/${total}) ${file.name}` : file.name;
        setExplorerUploadBar(true, `上传 ${label} · 0%`, Math.round((i / total) * 100));
        const { promise, abort } = uploadSingleFileToFolder(targetDir, file, rel, (pct) => {
          const overall = Math.round(((i + pct / 100) / total) * 100);
          setExplorerUploadBar(true, `上传 ${label} · ${pct}%`, overall);
        });
        session.abortCurrent = abort;
        const res = await promise;
        uploadedCount += 1;
        lastName = res.name || file.name;
      }
      if (uploadedCount > 0) {
        const root = state.previewTreeRoot || getConvWorkspaceRoot();
        if (opts.rel) {
          state.previewExpandedDirs.add(opts.rel);
        } else if (root && targetDir.startsWith(root + '/')) {
          const relDir = targetDir.slice(root.length + 1).replace(/\/+$/, '');
          if (relDir) state.previewExpandedDirs.add(relDir);
        }
        await syncPreviewExplorerForItem(getActivePreviewItem(), true, {
          autoExpandAncestors: false,
          explicitRoot: root,
        });
        toast(uploadedCount === 1
          ? `已上传 ${lastName} 到 ${targetName}`
          : `已上传 ${uploadedCount} 个文件到 ${targetName}`);
      }
    } catch (err) {
      if (!session.cancelled && !err?.aborted) {
        toast(`上传失败：${err?.message || '未知错误'}`);
      } else {
        toast('已取消上传');
      }
      if (uploadedCount > 0) {
        syncPreviewExplorerForItem(getActivePreviewItem(), true, {
          autoExpandAncestors: false,
          explicitRoot: state.previewTreeRoot || getConvWorkspaceRoot(),
        });
      }
    } finally {
      if (_pvActiveUpload === session) _pvActiveUpload = null;
      setExplorerUploadBar(false, '', 0);
    }
  }

  function openFolderContextMenu(dirPath, clientX, clientY, opts = {}) {
    const menu = $('file-ctx-menu');
    if (!menu || !dirPath) return;
    closeConvContextMenu();
    closeFileContextMenu();
    const baseName = opts.title || dirPath.split('/').filter(Boolean).pop() || dirPath;
    const upSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>';
    const upDirSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/><polyline points="12 11 12 17"/><polyline points="9 14 12 11 15 14"/></svg>';
    const dlSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>';
    const enterSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 6 15 12 9 18"/></svg>';
    const cpSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';
    menu.innerHTML = `
      <button type="button" class="ctx-item" data-dir-act="upload-files">${upSvg}<span class="ctx-label">上传文件到此文件夹</span></button>
      <button type="button" class="ctx-item" data-dir-act="upload-dir">${upDirSvg}<span class="ctx-label">上传文件夹到此目录</span></button>
      <button type="button" class="ctx-item" data-dir-act="download-dir">${dlSvg}<span class="ctx-label">打包下载文件夹 (.zip)</span></button>
      <button type="button" class="ctx-item" data-dir-act="enter-dir">${enterSvg}<span class="ctx-label">进入此目录</span></button>
      <div class="ctx-sep"></div>
      <button type="button" class="ctx-item" data-dir-act="copy-path">${cpSvg}<span class="ctx-label">复制路径</span></button>
    `;
    menu.querySelectorAll('.ctx-item').forEach((btn) => {
      btn.onclick = async (ev) => {
        ev.stopPropagation();
        const act = btn.dataset.dirAct;
        closeFileContextMenu();
        if (act === 'upload-files') {
          triggerFolderUploadPicker(dirPath, { rel: opts.rel || '' });
        } else if (act === 'upload-dir') {
          triggerFolderUploadPicker(dirPath, { rel: opts.rel || '', directory: true });
        } else if (act === 'download-dir') {
          triggerFolderDownload(dirPath, baseName);
        } else if (act === 'enter-dir') {
          navigateFilesRoot(dirPath);
        } else if (act === 'copy-path') {
          try {
            await navigator.clipboard.writeText(dirPath);
            toast('已复制文件夹路径');
          } catch {
            toast('复制失败');
          }
        }
      };
    });
    menu.classList.remove('hidden');
    const mw = menu.offsetWidth || 196;
    const mh = menu.offsetHeight || 196;
    const left = Math.max(8, Math.min(clientX + 2, window.innerWidth - mw - 10));
    const top = Math.max(8, Math.min(clientY + 2, window.innerHeight - mh - 10));
    menu.style.left = `${Math.round(left)}px`;
    menu.style.top = `${Math.round(top)}px`;
  }

  function closeFileContextMenu() {
    const menu = $('file-ctx-menu');
    if (menu) {
      menu.classList.add('hidden');
      menu.innerHTML = '';
    }
  }

  function openFileContextMenu(filePath, clientX, clientY, opts = {}) {
    const menu = $('file-ctx-menu');
    if (!menu || !filePath) return;
    closeConvContextMenu();
    closeFileContextMenu();
    const baseName = opts.title || filePath.split('/').filter(Boolean).pop() || filePath;
    const rawUrl = toLocalRawUrl(filePath);
    const pvKind = detectPreviewKind(filePath, false);
    const dlSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>';
    const eyeSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>';
    const extSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>';
    const cpSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';
    menu.innerHTML = `
      <button type="button" class="ctx-item" data-file-act="download">${dlSvg}<span class="ctx-label">下载文件</span></button>
      <button type="button" class="ctx-item" data-file-act="preview">${eyeSvg}<span class="ctx-label">${pvKind && pvKind !== 'download' ? '右侧栏预览' : '右侧栏打开'}</span></button>
      ${rawUrl ? `<button type="button" class="ctx-item" data-file-act="open-tab">${extSvg}<span class="ctx-label">新标签页打开</span></button>` : ''}
      <div class="ctx-sep"></div>
      <button type="button" class="ctx-item" data-file-act="copy-path">${cpSvg}<span class="ctx-label">复制路径</span></button>
    `;
    menu.querySelectorAll('.ctx-item').forEach((btn) => {
      btn.onclick = async (ev) => {
        ev.stopPropagation();
        const act = btn.dataset.fileAct;
        closeFileContextMenu();
        if (act === 'download') {
          triggerFileDownload(filePath, baseName);
        } else if (act === 'preview') {
          openPreviewDrawer({
            id: `file:${filePath}`,
            kind: (pvKind && !opts.lineStart) ? pvKind : 'code',
            title: baseName,
            subtitle: shortPath(filePath),
            filePath,
            lineStart: opts.lineStart || 0,
            lineEnd: opts.lineEnd || 0,
            url: rawUrl,
          });
        } else if (act === 'open-tab' && rawUrl) {
          window.open(rawUrl, '_blank', 'noopener,noreferrer');
        } else if (act === 'copy-path') {
          try {
            await navigator.clipboard.writeText(filePath);
            toast('已复制文件路径');
          } catch {
            toast('复制失败');
          }
        }
      };
    });
    menu.classList.remove('hidden');
    const mw = menu.offsetWidth || 168;
    const mh = menu.offsetHeight || 148;
    const left = Math.max(8, Math.min(clientX + 2, window.innerWidth - mw - 10));
    const top = Math.max(8, Math.min(clientY + 2, window.innerHeight - mh - 10));
    menu.style.left = `${Math.round(left)}px`;
    menu.style.top = `${Math.round(top)}px`;
  }

  function renderFilesEmptyStage(rootDir) {
    if (_pvImgCtrl) { _pvImgCtrl.destroy(); _pvImgCtrl = null; }
    const stage = $('pv-stage');
    const bc = $('pv-breadcrumb');
    if (bc) {
      bc.classList.add('hidden');
      bc.innerHTML = '';
    }
    $('pv-mode-seg')?.classList.add('hidden');
    $('pv-zoom-bar')?.classList.add('hidden');
    $('btn-pv-reload')?.classList.add('hidden');
    $('btn-pv-wrap')?.classList.add('hidden');
    $('btn-pv-download')?.classList.add('hidden');
    $('btn-pv-copy')?.classList.add('hidden');
    $('btn-pv-external')?.classList.add('hidden');
    renderFilesTabBar();
    if (!stage) return;
    const displayDir = shortPath(rootDir || state.previewTreeRoot || getConvWorkspaceRoot());
    stage.innerHTML = `
      <div class="pv-empty-stage">
        <div class="pv-empty-ico">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>
        </div>
        <div class="pv-empty-title">选择文件开始浏览</div>
        <div class="pv-empty-path" title="${escHtml(rootDir || '')}">${escHtml(displayDir)}</div>
        <div class="pv-empty-sub">点击左侧文件可预览代码、文档或图片，点击顶部路径可切换目录。</div>
      </div>
    `;
  }

  function getTargetFilesPanelWidth() {
    const wantsTree = Boolean(state.previewTreeOpen);
    const baseMin = wantsTree ? 720 : 540;
    return state.previewWide
      ? Math.min(1180, Math.round(window.innerWidth * 0.72))
      : Math.max(baseMin, Math.min(Math.round(window.innerWidth * 0.62), Math.max(state.panelWidth, baseMin)));
  }

  function setPreviewDrawerVisible(visible) {
    if (visible) {
      state.previewDrawerOpen = true;
      openPanel('files', { fromPreview: true });
    } else {
      state.previewDrawerOpen = false;
      if (state.activePanel === 'files') openPanel(null);
    }
    syncPreviewExpandButton();
  }

  function openPreviewDrawer(spec) {
    if (!spec || !spec.kind) return;
    const id = spec.id || `${spec.kind}:${spec.filePath || spec.url || Date.now()}`;
    let existing = state.previewTabs.find((t) => t.id === id);
    if (!existing) {
      const nextTab = {
        id,
        kind: spec.kind,
        title: spec.title || '预览',
        subtitle: spec.subtitle || '',
        filePath: spec.filePath || '',
        url: spec.url || '',
        inlineContent: spec.inlineContent !== undefined ? spec.inlineContent : null,
        isRemote: Boolean(spec.isRemote),
        mode: spec.kind === 'code' ? 'source' : 'render',
        loadedText: spec.inlineContent !== undefined ? spec.inlineContent : null,
        ext: spec.ext || '',
        projectRoot: spec.projectRoot || '',
        projectName: spec.projectName || '',
        relPath: spec.relPath || '',
        lineStart: Number(spec.lineStart || 0),
        lineEnd: Number(spec.lineEnd || 0),
        truncated: false,
        binary: false,
        reloadNonce: 0,
      };
      // Reuse the currently active tab by default (only open a new tab when user clicked `+` or requested `newTab`)
      const activeIdx = state.previewTabs.findIndex((t) => t.id === state.activePreviewId);
      if (!spec.newTab && activeIdx >= 0) {
        state.previewTabs[activeIdx] = nextTab;
      } else {
        state.previewTabs.push(nextTab);
        if (state.previewTabs.length > 12) state.previewTabs.shift();
      }
      existing = nextTab;
    } else {
      if (spec.title) existing.title = spec.title;
      if (spec.url) existing.url = spec.url;
      if (spec.lineStart !== undefined) existing.lineStart = Number(spec.lineStart || 0);
      if (spec.lineEnd !== undefined) existing.lineEnd = Number(spec.lineEnd || 0);
      if (spec.inlineContent !== undefined) {
        existing.inlineContent = spec.inlineContent;
        existing.loadedText = spec.inlineContent;
      }
    }
    if (spec.kind === 'code') state.previewTreeOpen = true;
    else if (spec.keepTree) state.previewTreeOpen = true;
    state.activePreviewId = existing.id;
    state.previewZoom = 0;
    state.previewDrawerOpen = true;
    openPanel('files', { fromPreview: true });
    renderPreviewDrawer({ autoExpandAncestors: true });
  }

  function closePreviewTab(id) {
    const idx = state.previewTabs.findIndex((t) => t.id === id);
    if (idx < 0) return;
    state.previewTabs.splice(idx, 1);
    if (state.previewTabs.length === 0) {
      state.activePreviewId = null;
      state.previewTreeOpen = true;
      renderFilesEmptyStage(state.previewTreeRoot || getConvWorkspaceRoot());
      syncPreviewExplorerForItem(null, false, { autoExpandAncestors: false });
      return;
    }
    if (state.activePreviewId === id) {
      const next = state.previewTabs[Math.min(idx, state.previewTabs.length - 1)];
      state.activePreviewId = next.id;
    }
    state.previewZoom = 0;
    renderPreviewDrawer({ autoExpandAncestors: true });
  }

  let _pvImgCtrl = null;

  function applyPreviewImageZoom(opts = {}) {
    if (_pvImgCtrl && typeof _pvImgCtrl.syncFromState === 'function') {
      _pvImgCtrl.syncFromState(opts);
      return;
    }
    const lbl = $('pv-zoom-val');
    if (lbl) lbl.textContent = state.previewZoom ? `${Math.round(state.previewZoom * 100)}%` : '适应';
  }

  function mountSmoothImageCanvas(stage, item) {
    if (_pvImgCtrl && typeof _pvImgCtrl.destroy === 'function') {
      _pvImgCtrl.destroy();
      _pvImgCtrl = null;
    }
    stage.innerHTML = '';
    const canvas = document.createElement('div');
    canvas.className = 'pv-img-canvas';

    const img = document.createElement('img');
    img.className = 'pv-img-el';
    img.alt = item.title || 'image';
    img.draggable = false;
    let blobUrl = '';
    if (item.kind === 'svg' && item.inlineContent !== null && !item.url) {
      const blob = new Blob([item.inlineContent], { type: 'image/svg+xml;charset=utf-8' });
      blobUrl = URL.createObjectURL(blob);
      img.src = blobUrl;
    } else {
      img.src = item.url;
    }

    const hud = document.createElement('div');
    hud.className = 'pv-img-hud';
    hud.innerHTML = `
      <button type="button" class="pv-hud-btn pv-hud-out" title="缩小 (−)">−</button>
      <button type="button" class="pv-hud-btn pv-hud-pct" title="点击切换 100% / 适应">适应</button>
      <button type="button" class="pv-hud-btn pv-hud-in" title="放大 (+)">+</button>
      <span class="pv-hud-sep"></span>
      <button type="button" class="pv-hud-btn pv-hud-fit" title="适应画布">适应</button>
      <span class="pv-hud-sep"></span>
      <span class="pv-hud-meta">加载中...</span>
    `;
    const hudOut = hud.querySelector('.pv-hud-out');
    const hudPct = hud.querySelector('.pv-hud-pct');
    const hudIn = hud.querySelector('.pv-hud-in');
    const hudFit = hud.querySelector('.pv-hud-fit');
    const hudMeta = hud.querySelector('.pv-hud-meta');

    canvas.appendChild(img);
    stage.appendChild(canvas);
    stage.appendChild(hud);

    const MIN_SCALE = 0.05;
    const MAX_SCALE = 8.0;
    let natW = 0;
    let natH = 0;
    let scale = 1;
    let fitScale = 1;
    let tx = 0;
    let ty = 0;
    let isFit = true;
    let rafId = 0;
    let animTimer = null;
    let dragging = false;
    let dragStartX = 0;
    let dragStartY = 0;
    let dragBaseTx = 0;
    let dragBaseTy = 0;
    let gestureBaseScale = 1;
    let lastPointerX = 0;
    let lastPointerY = 0;

    const getCanvasSize = () => ({
      cw: canvas.clientWidth || stage.clientWidth || 640,
      ch: canvas.clientHeight || stage.clientHeight || 480,
    });

    const computeFitScale = () => {
      if (!natW || !natH) return 1;
      const { cw, ch } = getCanvasSize();
      const padX = 40;
      const padY = 76;
      const availW = Math.max(80, cw - padX);
      const availH = Math.max(80, ch - padY);
      return Math.max(MIN_SCALE, Math.min(availW / natW, availH / natH, 1));
    };

    const clampPan = () => {
      if (!natW || !natH) return;
      const { cw, ch } = getCanvasSize();
      const sw = natW * scale;
      const sh = natH * scale;
      const padX = 28;
      const padTop = 20;
      const padBottom = 64;
      if (sw <= cw - padX * 2) {
        tx = (cw - sw) / 2;
      } else {
        const minX = cw - sw - padX;
        const maxX = padX;
        tx = Math.max(minX, Math.min(maxX, tx));
      }
      if (sh <= ch - padTop - padBottom) {
        ty = padTop + (ch - padTop - padBottom - sh) / 2;
      } else {
        const minY = ch - sh - padBottom;
        const maxY = padTop;
        ty = Math.max(minY, Math.min(maxY, ty));
      }
    };

    const syncLabels = () => {
      const pctText = `${Math.round(scale * 100)}%`;
      const topLbl = $('pv-zoom-val');
      if (topLbl) topLbl.textContent = isFit ? '适应' : pctText;
      if (hudPct) hudPct.textContent = pctText;
      canvas.classList.toggle('is-pannable', !isFit && (natW * scale > getCanvasSize().cw - 40 || natH * scale > getCanvasSize().ch - 80));
    };

    const flushTransform = (animate = false) => {
      if (animTimer) { clearTimeout(animTimer); animTimer = null; }
      if (animate) {
        img.classList.add('is-animating');
        animTimer = setTimeout(() => img.classList.remove('is-animating'), 220);
      } else {
        img.classList.remove('is-animating');
      }
      img.style.transform = `translate3d(${tx.toFixed(2)}px, ${ty.toFixed(2)}px, 0) scale(${scale.toFixed(5)})`;
      state.previewZoom = isFit ? 0 : +scale.toFixed(4);
      syncLabels();
    };

    const scheduleFlush = () => {
      if (rafId) return;
      rafId = requestAnimationFrame(() => {
        rafId = 0;
        flushTransform(false);
      });
    };

    const fitToCanvas = (animate = false) => {
      if (!natW || !natH) return;
      fitScale = computeFitScale();
      scale = fitScale;
      isFit = true;
      const { cw, ch } = getCanvasSize();
      tx = (cw - natW * scale) / 2;
      ty = Math.max(16, (ch - 44 - natH * scale) / 2);
      clampPan();
      flushTransform(animate);
    };

    const zoomTo = (nextScale, anchorX = null, anchorY = null, animate = false) => {
      if (!natW || !natH) return;
      const clamped = Math.max(MIN_SCALE, Math.min(MAX_SCALE, nextScale));
      const { cw, ch } = getCanvasSize();
      const ax = anchorX === null ? cw / 2 : anchorX;
      const ay = anchorY === null ? (ch - 32) / 2 : anchorY;
      const ratio = clamped / scale;
      tx = ax - (ax - tx) * ratio;
      ty = ay - (ay - ty) * ratio;
      scale = clamped;
      fitScale = computeFitScale();
      isFit = Math.abs(scale - fitScale) < 0.004;
      clampPan();
      if (animate) flushTransform(true);
      else scheduleFlush();
    };

    const stepZoom = (dir) => {
      const factor = dir > 0 ? 1.28 : (1 / 1.28);
      zoomTo(scale * factor, null, null, true);
    };

    img.onload = () => {
      natW = img.naturalWidth || 800;
      natH = img.naturalHeight || 600;
      img.style.width = `${natW}px`;
      img.style.height = `${natH}px`;
      const ext = (item.title.split('.').pop() || item.kind).toUpperCase().slice(0, 6);
      if (hudMeta) hudMeta.textContent = `${natW} × ${natH} · ${ext}`;
      fitToCanvas(false);
    };
    img.onerror = () => {
      if (hudMeta) hudMeta.textContent = '图片加载失败';
    };

    // Silky smooth trackpad pinch (ctrlKey/metaKey wheel) + 2-finger pan (regular wheel when zoomed)
    const onWheel = (ev) => {
      if (!natW || !natH) return;
      const rect = canvas.getBoundingClientRect();
      const ax = ev.clientX - rect.left;
      const ay = ev.clientY - rect.top;
      lastPointerX = ax;
      lastPointerY = ay;

      if (ev.ctrlKey || ev.metaKey) {
        ev.preventDefault();
        let dy = ev.deltaY;
        if (ev.deltaMode === 1) dy *= 24;
        else if (ev.deltaMode === 2) dy *= 120;
        // Clamp giant wheel spikes while preserving silky 1:1 MacBook trackpad pinch precision
        dy = Math.max(-140, Math.min(140, dy));
        const factor = Math.exp(-dy * 0.0085);
        zoomTo(scale * factor, ax, ay, false);
        return;
      }

      // When zoomed in, allow smooth 2D trackpad / wheel panning
      if (!isFit) {
        ev.preventDefault();
        tx -= ev.deltaX;
        ty -= ev.deltaY;
        clampPan();
        scheduleFlush();
      }
    };
    canvas.addEventListener('wheel', onWheel, { passive: false });

    // Safari native trackpad pinch support
    const onGestureStart = (ev) => {
      ev.preventDefault();
      gestureBaseScale = scale;
    };
    const onGestureChange = (ev) => {
      ev.preventDefault();
      const rect = canvas.getBoundingClientRect();
      const ax = (typeof ev.clientX === 'number' && ev.clientX > 0) ? (ev.clientX - rect.left) : (lastPointerX || rect.width / 2);
      const ay = (typeof ev.clientY === 'number' && ev.clientY > 0) ? (ev.clientY - rect.top) : (lastPointerY || rect.height / 2);
      zoomTo(gestureBaseScale * (ev.scale || 1), ax, ay, false);
    };
    canvas.addEventListener('gesturestart', onGestureStart, { passive: false });
    canvas.addEventListener('gesturechange', onGestureChange, { passive: false });

    // Mouse / pointer drag-to-pan
    const onPointerDown = (ev) => {
      if (ev.button !== 0 || ev.target.closest('.pv-img-hud')) return;
      if (isFit) return;
      dragging = true;
      dragStartX = ev.clientX;
      dragStartY = ev.clientY;
      dragBaseTx = tx;
      dragBaseTy = ty;
      canvas.classList.add('is-dragging');
      try { canvas.setPointerCapture(ev.pointerId); } catch {}
    };
    const onPointerMove = (ev) => {
      const rect = canvas.getBoundingClientRect();
      lastPointerX = ev.clientX - rect.left;
      lastPointerY = ev.clientY - rect.top;
      if (!dragging) return;
      tx = dragBaseTx + (ev.clientX - dragStartX);
      ty = dragBaseTy + (ev.clientY - dragStartY);
      clampPan();
      scheduleFlush();
    };
    const onPointerUp = (ev) => {
      if (!dragging) return;
      dragging = false;
      canvas.classList.remove('is-dragging');
      try { canvas.releasePointerCapture(ev.pointerId); } catch {}
    };
    canvas.addEventListener('pointerdown', onPointerDown);
    canvas.addEventListener('pointermove', onPointerMove);
    canvas.addEventListener('pointerup', onPointerUp);
    canvas.addEventListener('pointercancel', onPointerUp);

    // Double-click smoothly toggles Fit <-> 100% (or 2.2x Fit) anchored at cursor
    canvas.addEventListener('dblclick', (ev) => {
      if (ev.target.closest('.pv-img-hud') || !natW) return;
      const rect = canvas.getBoundingClientRect();
      const ax = ev.clientX - rect.left;
      const ay = ev.clientY - rect.top;
      if (isFit) {
        const target = fitScale < 0.75 ? 1.0 : Math.min(MAX_SCALE, fitScale * 2.2);
        zoomTo(target, ax, ay, true);
      } else {
        fitToCanvas(true);
      }
    });

    hudIn.onclick = (e) => { e.stopPropagation(); stepZoom(1); };
    hudOut.onclick = (e) => { e.stopPropagation(); stepZoom(-1); };
    hudFit.onclick = (e) => { e.stopPropagation(); fitToCanvas(true); };
    hudPct.onclick = (e) => {
      e.stopPropagation();
      if (Math.abs(scale - 1) > 0.02) zoomTo(1, null, null, true);
      else fitToCanvas(true);
    };

    const ro = typeof ResizeObserver !== 'undefined'
      ? new ResizeObserver(() => {
        if (!natW || !canvas.isConnected) return;
        if (isFit) fitToCanvas(false);
        else { clampPan(); scheduleFlush(); }
      })
      : null;
    if (ro) ro.observe(canvas);

    _pvImgCtrl = {
      stepZoom,
      fit: () => fitToCanvas(true),
      syncFromState: () => {
        if (!state.previewZoom) fitToCanvas(true);
        else zoomTo(state.previewZoom, null, null, true);
      },
      destroy: () => {
        if (rafId) cancelAnimationFrame(rafId);
        if (animTimer) clearTimeout(animTimer);
        if (ro) ro.disconnect();
        if (blobUrl) URL.revokeObjectURL(blobUrl);
      },
    };
  }

  function renderPreviewSourceInto(stage, text, extOrLang, opts = {}) {
    const lineStart = Number(opts.lineStart || 0);
    const lineEnd = Number(opts.lineEnd || lineStart);
    const scroll = document.createElement('div');
    scroll.className = 'pv-source-scroll' + (state.previewWordWrap ? ' is-wrap' : '');
    if (opts.truncated) {
      const note = document.createElement('div');
      note.className = 'cv-trunc-note';
      note.textContent = '文件较大，当前仅展示前 1 MB 内容。';
      scroll.appendChild(note);
    }
    const rawLines = String(text || '').split('\n');
    const lang = hljsLangFromExt(extOrLang.startsWith('.') ? extOrLang : `.${extOrLang}`);
    let hlLines = null;
    if (lang && typeof hljs !== 'undefined' && hljs.getLanguage(lang)) {
      try {
        hlLines = hljs.highlight(String(text || ''), { language: lang }).value.split('\n');
      } catch {}
    }
    const tbl = document.createElement('table');
    tbl.className = 'cv-table';
    const tbody = document.createElement('tbody');
    const useHl = hlLines && hlLines.length === rawLines.length;
    rawLines.forEach((rawLine, idx) => {
      const ln = idx + 1;
      const tr = document.createElement('tr');
      tr.dataset.line = String(ln);
      if (lineStart > 0 && ln >= lineStart && ln <= (lineEnd || lineStart)) {
        tr.className = 'cv-line-hl';
      }
      const tdNum = document.createElement('td');
      tdNum.className = 'cv-ln';
      tdNum.textContent = String(ln);
      const tdCode = document.createElement('td');
      tdCode.className = 'cv-code';
      if (useHl) tdCode.innerHTML = hlLines[idx] || ' ';
      else tdCode.textContent = rawLine || ' ';
      tr.appendChild(tdNum);
      tr.appendChild(tdCode);
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    scroll.appendChild(tbl);
    stage.innerHTML = '';
    stage.appendChild(scroll);
    if (lineStart > 0) {
      requestAnimationFrame(() => {
        const targetRow = tbody.querySelector(`tr[data-line="${lineStart}"]`);
        if (targetRow) targetRow.scrollIntoView({ block: 'center', behavior: 'instant' });
      });
    }
  }

  function inferFallbackProjectRoot(filePath) {
    const clean = String(filePath || '').trim();
    if (!clean) return { root: '', name: '', rel: '' };
    const norm = clean;
    const conv = getActiveConv();
    const candidates = [];
    if (conv && conv.cwd && !isGenericHomePath(conv.cwd)) {
      candidates.push(conv.cwd.replace(/\/+$/, ''));
    }
    const mCode = clean.match(/^(.+?\/Code\/[^/]+)/);
    if (mCode) candidates.push(mCode[1]);
    for (const cand of candidates) {
      const candNorm = cand;
      if (norm.startsWith(candNorm + '/')) {
        const rel = norm.slice(candNorm.length + 1);
        return { root: cand, name: cand.split('/').filter(Boolean).pop() || cand, rel };
      }
    }
    const idx = clean.lastIndexOf('/');
    const parent = idx > 0 ? clean.slice(0, idx) : clean;
    return { root: parent, name: parent.split('/').filter(Boolean).pop() || 'FILES', rel: clean.slice(idx + 1) };
  }

  async function ensurePreviewItemText(item) {
    if (item.loadedText !== null && item.loadedText !== undefined && (item.projectRoot || !item.filePath)) {
      return item.loadedText;
    }
    if (item.filePath) {
      const data = await api(`/api/local-file?path=${encodeURIComponent(item.filePath)}`);
      item.ext = data.ext || item.ext;
      const fb = inferFallbackProjectRoot(data.path || item.filePath);
      item.projectRoot = data.projectRoot || item.projectRoot || fb.root;
      item.projectName = data.projectName || item.projectName || fb.name;
      item.relPath = data.relPath || item.relPath || fb.rel;
      item.truncated = Boolean(data.truncated);
      item.binary = Boolean(data.binary);
      if (data.binary) {
        if (item.kind === 'code') throw new Error('该文件为二进制文件，暂不支持文本源码预览');
        return '';
      }
      item.loadedText = data.content || '';
      return item.loadedText;
    }
    if (item.url && item.isRemote) {
      const resp = await fetch(item.url);
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      item.loadedText = await resp.text();
      return item.loadedText;
    }
    return '';
  }

  async function fetchPreviewTreeDir(root, rel = '', force = false) {
    const key = `${root}::${rel}`;
    if (!force && state.previewTreeCache.has(key)) return state.previewTreeCache.get(key);
    const res = await api(`/api/fs/tree?cwd=${encodeURIComponent(root)}&rel=${encodeURIComponent(rel)}`);
    const items = Array.isArray(res.items) ? res.items : [];
    state.previewTreeCache.set(key, items);
    return items;
  }

  async function syncPreviewExplorerForItem(item, forceRefresh = false, opts = {}) {
    const expEl = $('pv-explorer');
    const treeBtn = $('btn-pv-tree');
    const treeEl = $('pv-exp-tree');
    const rootNameEl = $('pv-exp-root-name');
    if (!expEl || !treeEl) return;

    const autoExpandAncestors = Boolean(opts.autoExpandAncestors);
    const explicitRoot = opts.explicitRoot ? String(opts.explicitRoot).replace(/\/+$/, '') : '';

    if (treeBtn) {
      treeBtn.classList.remove('hidden');
      treeBtn.classList.toggle('active', Boolean(state.previewTreeOpen));
    }

    // Resolve root directory: explicit user navigation > existing root if item is inside it > item's projectRoot > conversation cwd
    let root = explicitRoot ? normalizeHomePath(explicitRoot) : '';
    if (!root && item && item.filePath) {
      const convRoot = getConvWorkspaceRoot();
      const isGenericHome = isGenericHomePath(convRoot);
      const normFile = normalizeHomePath(item.filePath);
      const normTreeRoot = state.previewTreeRoot ? normalizeHomePath(state.previewTreeRoot) : '';
      if (normTreeRoot && !isGenericHomePath(normTreeRoot) && (normFile === normTreeRoot || normFile.startsWith(normTreeRoot + '/'))) {
        root = normTreeRoot;
      } else if (!isGenericHome && convRoot && normFile.startsWith(convRoot + '/')) {
        root = convRoot;
      } else {
        if (!item.projectRoot) {
          try {
            const meta = await api(`/api/local-file?path=${encodeURIComponent(item.filePath)}`);
            const fb = inferFallbackProjectRoot(meta.path || item.filePath);
            item.projectRoot = meta.projectRoot || fb.root;
            item.projectName = meta.projectName || fb.name;
            item.relPath = meta.relPath || fb.rel;
            if (!meta.binary && item.loadedText === null) item.loadedText = meta.content || '';
          } catch {
            const fb = inferFallbackProjectRoot(item.filePath);
            item.projectRoot = fb.root;
            item.projectName = fb.name;
            item.relPath = fb.rel;
          }
        }
        root = normalizeHomePath(item.projectRoot || convRoot);
      }
    }
    if (!root) {
      root = normalizeHomePath(state.previewTreeRoot || getConvWorkspaceRoot());
    }
    root = normalizeHomePath(root);

    renderFilesPathBar(root);

    if (!state.previewTreeOpen) {
      expEl.classList.add('hidden');
      return;
    }

    expEl.classList.remove('hidden');
    if (rootNameEl) {
      rootNameEl.textContent = root.split('/').filter(Boolean).pop() || root;
      rootNameEl.title = root;
    }

    if (forceRefresh || state.previewTreeRoot !== root) {
      if (forceRefresh) {
        for (const k of Array.from(state.previewTreeCache.keys())) {
          if (k.startsWith(`${root}::`)) state.previewTreeCache.delete(k);
        }
      }
      if (state.previewTreeRoot !== root) {
        state.previewTreeRoot = root;
        state.previewExpandedDirs = new Set();
      }
    }

    // Compute active file's path relative to the current Explorer root
    let activeRelInRoot = '';
    if (item && item.filePath) {
      const fp = normalizeHomePath(item.filePath);
      if (root === '/' && fp.startsWith('/')) {
        activeRelInRoot = fp.slice(1);
      } else if (fp.startsWith(root + '/')) {
        activeRelInRoot = fp.slice(root.length + 1);
      }
    }

    // Only auto-expand ancestor folders when switching to a file (NOT when user manually collapses a folder!)
    const dirsToFetch = new Set(['']);
    if (autoExpandAncestors && activeRelInRoot) {
      const relParts = activeRelInRoot.split('/').filter(Boolean);
      for (let i = 0; i < relParts.length - 1; i++) {
        const dirRel = relParts.slice(0, i + 1).join('/');
        state.previewExpandedDirs.add(dirRel);
        dirsToFetch.add(dirRel);
      }
    }
    for (const openDir of state.previewExpandedDirs) {
      dirsToFetch.add(openDir);
    }

    try {
      await Promise.all(Array.from(dirsToFetch).map((r) => fetchPreviewTreeDir(root, r, forceRefresh)));
    } catch (err) {
      treeEl.innerHTML = `<div class="pv-tree-empty">目录加载失败：${escHtml(err.message)}</div>`;
      return;
    }

    const renderNodes = (relDir, depth, frag) => {
      const entries = state.previewTreeCache.get(`${root}::${relDir}`) || [];
      entries.forEach((ent) => {
        const row = document.createElement('div');
        const isDir = Boolean(ent.isDir);
        const isOpen = isDir && state.previewExpandedDirs.has(ent.rel);
        const isActive = !isDir && Boolean(activeRelInRoot) && ent.rel === activeRelInRoot;
        const containsActive = isDir && !isOpen && Boolean(activeRelInRoot) && activeRelInRoot.startsWith(ent.rel + '/');
        row.className = `pv-tree-row${isOpen ? ' is-open' : ''}${isActive ? ' active' : ''}`;
        row.style.paddingLeft = `${8 + depth * 14}px`;
        row.title = ent.rel;

        if (isDir) {
          const fullDir = root === '/' ? `/${ent.rel}` : `${root}/${ent.rel}`;
          row.dataset.dirPath = fullDir;
          const folderSvg = isOpen
            ? '<svg class="pv-tree-folder-ico" viewBox="0 0 24 24" fill="none"><path d="M3 7a2 2 0 0 1 2-2h4.2a2 2 0 0 1 1.4.58L12 7h7a2 2 0 0 1 2 2v1H3V7z" fill="currentColor" opacity="0.55"/><path d="M2.6 10.5A1.5 1.5 0 0 1 4.06 9h15.88a1.5 1.5 0 0 1 1.46 1.84l-1.5 6.5A2 2 0 0 1 17.95 19H6.05a2 2 0 0 1-1.95-1.66l-1.5-6.5a1.5 1.5 0 0 1 0-.34z" fill="currentColor"/></svg>'
            : '<svg class="pv-tree-folder-ico" viewBox="0 0 24 24" fill="none"><path d="M3 6.5A2.5 2.5 0 0 1 5.5 4h3.67a2 2 0 0 1 1.41.59L12 6h6.5A2.5 2.5 0 0 1 21 8.5v9A2.5 2.5 0 0 1 18.5 20h-13A2.5 2.5 0 0 1 3 17.5v-11z" fill="currentColor" opacity="0.92"/></svg>';
          row.innerHTML = `<span class="pv-tree-chev"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 6 15 12 9 18"/></svg></span>${folderSvg}<span class="pv-tree-name">${escHtml(ent.name)}</span>${containsActive ? '<span class="pv-tree-active-dot" title="当前打开的文件位于此文件夹内"></span>' : ''}<span class="pv-tree-row-acts"><button type="button" class="pv-tree-act-btn" data-act="upload" title="上传文件到此文件夹"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg></button><button type="button" class="pv-tree-act-btn" data-act="download" title="打包下载文件夹 (.zip)"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg></button><button type="button" class="pv-tree-drill-btn" title="进入此目录作为当前层级"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 6 15 12 9 18"/></svg></button></span>`;
          row.querySelector('[data-act="upload"]').onclick = (e) => {
            e.stopPropagation();
            triggerFolderUploadPicker(fullDir, { rel: ent.rel });
          };
          row.querySelector('[data-act="download"]').onclick = (e) => {
            e.stopPropagation();
            triggerFolderDownload(fullDir, ent.name);
          };
          row.querySelector('.pv-tree-drill-btn').onclick = (e) => {
            e.stopPropagation();
            navigateFilesRoot(fullDir);
          };
          row.oncontextmenu = (ev) => {
            ev.preventDefault();
            ev.stopPropagation();
            openFolderContextMenu(fullDir, ev.clientX, ev.clientY, { title: ent.name, rel: ent.rel });
          };
          row.ondragover = (ev) => {
            if (!ev.dataTransfer?.types?.includes('Files')) return;
            ev.preventDefault();
            ev.stopPropagation();
            ev.dataTransfer.dropEffect = 'copy';
            treeEl.classList.remove('is-drop-target');
            row.classList.add('is-drop-target');
          };
          row.ondragleave = (ev) => {
            if (!row.contains(ev.relatedTarget)) row.classList.remove('is-drop-target');
          };
          row.ondrop = async (ev) => {
            if (!ev.dataTransfer?.types?.includes('Files')) return;
            ev.preventDefault();
            ev.stopPropagation();
            row.classList.remove('is-drop-target');
            const dropped = await collectDroppedItems(ev.dataTransfer);
            if (dropped.length) uploadFilesToFolder(fullDir, dropped, { rel: ent.rel });
          };
          row.onclick = async () => {
            if (state.previewExpandedDirs.has(ent.rel)) {
              state.previewExpandedDirs.delete(ent.rel);
            } else {
              state.previewExpandedDirs.add(ent.rel);
              try { await fetchPreviewTreeDir(root, ent.rel); } catch {}
            }
            syncPreviewExplorerForItem(getActivePreviewItem(), false, {
              autoExpandAncestors: false,
              explicitRoot: root,
            });
          };
          frag.appendChild(row);
          if (isOpen) renderNodes(ent.rel, depth + 1, frag);
        } else {
          const fullPath = root === '/' ? `/${ent.rel}` : `${root}/${ent.rel}`;
          row.dataset.filePath = fullPath;
          row.innerHTML = `<span class="pv-tree-chev"></span>${getFileIconHtml(ent.name)}<span class="pv-tree-name">${escHtml(ent.name)}</span><span class="pv-tree-row-acts"><button type="button" class="pv-tree-act-btn" data-act="download-file" title="下载文件"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg></button></span>`;
          row.querySelector('[data-act="download-file"]').onclick = (e) => {
            e.stopPropagation();
            triggerFileDownload(fullPath, ent.name);
          };
          row.onclick = () => {
            const pvKind = detectPreviewKind(fullPath, false);
            openPreviewDrawer({
              id: `file:${fullPath}`,
              kind: pvKind || 'code',
              title: ent.name,
              subtitle: shortPath(fullPath),
              filePath: fullPath,
              projectRoot: root,
              projectName: root.split('/').filter(Boolean).pop() || root,
              relPath: ent.rel,
              url: toLocalRawUrl(fullPath),
              keepTree: true,
            });
          };
          row.oncontextmenu = (ev) => {
            ev.preventDefault();
            ev.stopPropagation();
            openFileContextMenu(fullPath, ev.clientX, ev.clientY, { title: ent.name });
          };
          frag.appendChild(row);
        }
      });
    };

    const frag = document.createDocumentFragment();
    renderNodes('', 0, frag);
    treeEl.innerHTML = '';
    if (!frag.childNodes.length) {
      treeEl.innerHTML = '<div class="pv-tree-empty">空目录</div>';
    } else {
      treeEl.appendChild(frag);
      if (autoExpandAncestors) {
        requestAnimationFrame(() => {
          const actRow = treeEl.querySelector('.pv-tree-row.active');
          if (actRow) actRow.scrollIntoView({ block: 'nearest', behavior: 'instant' });
        });
      }
    }
  }

  function renderPreviewBreadcrumb(item) {
    const bc = $('pv-breadcrumb');
    if (!bc) return;
    if (!item || !item.filePath) {
      bc.classList.add('hidden');
      bc.innerHTML = '';
      return;
    }
    const parts = (item.relPath || item.title || '').split('/').filter(Boolean);
    const rootName = item.projectName || '';
    const segs = rootName ? [rootName, ...parts] : parts;
    const html = segs.map((seg, i) => {
      const cls = i === segs.length - 1 ? 'pv-bc-leaf' : '';
      const sep = i > 0 ? '<span class="pv-bc-sep">›</span>' : '';
      return `${sep}<span class="${cls}">${escHtml(seg)}</span>`;
    }).join('');
    const lineBadge = item.lineStart > 0
      ? `<span class="pv-bc-lines">${item.lineEnd > item.lineStart ? `L${item.lineStart}–L${item.lineEnd}` : `L${item.lineStart}`}</span>`
      : '';
    bc.innerHTML = html + lineBadge;
    bc.classList.remove('hidden');
  }

  async function renderPreviewDrawer(opts = {}) {
    if (_pvImgCtrl) { _pvImgCtrl.destroy(); _pvImgCtrl = null; }
    const item = getActivePreviewItem();
    const stage = $('pv-stage');
    if (!stage) return;
    if (!item || item.kind === 'empty') {
      renderFilesEmptyStage(state.previewTreeRoot || getConvWorkspaceRoot());
      syncPreviewExplorerForItem(null, false, { autoExpandAncestors: false });
      return;
    }

    const canToggleSource = (
      ['markdown', 'svg'].includes(item.kind) ||
      (item.kind === 'html' && (Boolean(item.filePath) || item.inlineContent !== null))
    );
    const seg = $('pv-mode-seg');
    if (seg) {
      seg.classList.toggle('hidden', !canToggleSource);
      seg.querySelectorAll('.pv-seg-btn').forEach((b) => {
        b.classList.toggle('active', b.dataset.pvMode === item.mode);
      });
    }
    const isSourceShowing = (item.kind === 'code') || (canToggleSource && item.mode === 'source');
    const wrapBtn = $('btn-pv-wrap');
    if (wrapBtn) {
      wrapBtn.classList.toggle('hidden', !isSourceShowing);
      wrapBtn.classList.toggle('active', Boolean(state.previewWordWrap));
    }
    $('pv-zoom-bar')?.classList.toggle('hidden', !(item.kind === 'image' || (item.kind === 'svg' && item.mode === 'render')));
    $('btn-pv-reload')?.classList.toggle('hidden', !(item.kind === 'html' || item.kind === 'pdf'));
    const canDownload = Boolean(item.filePath || (item.url && !item.isRemote) || item.inlineContent !== null);
    $('btn-pv-download')?.classList.toggle('hidden', !canDownload);
    $('btn-pv-copy')?.classList.remove('hidden');
    $('btn-pv-external')?.classList.toggle('hidden', !(item.url && item.kind !== 'code'));
    syncPreviewExpandButton();
    renderFilesTabBar();

    const renderToken = `${item.id}:${item.mode}:${item.reloadNonce}:${item.lineStart}:${item.lineEnd}`;
    stage.dataset.renderToken = renderToken;

    // 0. VS Code-style Source Code File View (always right-drawer with project Explorer tree!)
    if (item.kind === 'code') {
      stage.innerHTML = '<div class="pv-loading"><span class="activity-spinner"></span><span>正在加载代码文件...</span></div>';
      try {
        const text = await ensurePreviewItemText(item);
        if (stage.dataset.renderToken !== renderToken) return;
        renderPreviewBreadcrumb(item);
        syncPreviewExplorerForItem(item, false, { autoExpandAncestors: Boolean(opts.autoExpandAncestors) });
        const ext = item.ext || (item.title.includes('.') ? '.' + item.title.split('.').pop() : '');
        renderPreviewSourceInto(stage, text, ext, {
          lineStart: item.lineStart,
          lineEnd: item.lineEnd,
          truncated: item.truncated,
        });
      } catch (err) {
        if (stage.dataset.renderToken !== renderToken) return;
        renderPreviewBreadcrumb(item);
        syncPreviewExplorerForItem(item, false, { autoExpandAncestors: Boolean(opts.autoExpandAncestors) });
        stage.innerHTML = `<div class="pv-error">无法打开文件：${escHtml(err.message)}</div>`;
      }
      return;
    }

    // For other local previewable files (MD / HTML / Image / SVG / PDF), keep Explorer tree toggleable & breadcrumb updated
    renderPreviewBreadcrumb(item);
    syncPreviewExplorerForItem(item, false, { autoExpandAncestors: Boolean(opts.autoExpandAncestors) });

    // 1. Source Code View (HTML / Markdown / SVG)
    if (canToggleSource && item.mode === 'source') {
      stage.innerHTML = '<div class="pv-loading"><span class="activity-spinner"></span><span>正在加载源码...</span></div>';
      try {
        const text = await ensurePreviewItemText(item);
        if (stage.dataset.renderToken !== renderToken) return;
        const ext = item.kind === 'markdown' ? '.md' : (item.kind === 'svg' ? '.xml' : '.html');
        renderPreviewSourceInto(stage, text, ext);
      } catch (err) {
        if (stage.dataset.renderToken !== renderToken) return;
        stage.innerHTML = `<div class="pv-error">无法加载源码：${escHtml(err.message)}</div>`;
      }
      return;
    }

    // 2. Image / SVG Studio Canvas (GPU-smooth cursor-anchored zoom, pan & HUD +/- controls)
    if (item.kind === 'image' || item.kind === 'svg') {
      mountSmoothImageCanvas(stage, item);
      return;
    }

    // 3. HTML / PDF Live Iframe Preview
    if (item.kind === 'html' || item.kind === 'pdf') {
      stage.innerHTML = '';
      const wrap = document.createElement('div');
      wrap.className = 'pv-iframe-wrap';
      const iframe = document.createElement('iframe');
      iframe.className = 'pv-iframe';
      if (item.kind === 'html') {
        iframe.setAttribute('sandbox', 'allow-scripts allow-same-origin allow-forms allow-popups allow-downloads');
        if (item.inlineContent !== null && !item.url) {
          iframe.srcdoc = item.inlineContent;
        } else {
          const sep = item.url.includes('?') ? '&' : '?';
          iframe.src = item.reloadNonce ? `${item.url}${sep}_pv=${item.reloadNonce}` : item.url;
        }
      } else {
        iframe.src = item.url;
      }
      wrap.appendChild(iframe);
      stage.appendChild(wrap);
      return;
    }

    // 4. Editorial Markdown Reader
    if (item.kind === 'markdown') {
      stage.innerHTML = '<div class="pv-loading"><span class="activity-spinner"></span><span>正在渲染 Markdown 文档...</span></div>';
      try {
        const text = await ensurePreviewItemText(item);
        if (stage.dataset.renderToken !== renderToken) return;
        const scroll = document.createElement('div');
        scroll.className = 'pv-md-scroll';
        const art = document.createElement('article');
        art.className = 'pv-md-article md-body';
        if (item.filePath) {
          const idx = item.filePath.lastIndexOf('/');
          if (idx > 0) art.dataset.mdBaseDir = item.filePath.slice(0, idx);
        }
        art.innerHTML = renderMarkdown(text || '');
        wrapMarkdownTables(art);
        scroll.appendChild(art);
        stage.innerHTML = '';
        stage.appendChild(scroll);
      } catch (err) {
        if (stage.dataset.renderToken !== renderToken) return;
        stage.innerHTML = `<div class="pv-error">无法加载 Markdown：${escHtml(err.message)}</div>`;
      }
      return;
    }

    // 5. Video / Audio Native Player (with graceful codec fallback + direct download)
    if (item.kind === 'video' || item.kind === 'audio') {
      stage.innerHTML = '';
      const wrap = document.createElement('div');
      wrap.className = 'pv-media-wrap';
      const media = document.createElement(item.kind);
      media.controls = true;
      media.preload = 'metadata';
      if (item.kind === 'video') media.playsInline = true;
      media.src = item.url;
      media.onerror = () => {
        const dlUrl = toLocalDownloadUrl(item.filePath, item.url);
        wrap.innerHTML = `
          <div class="pv-empty-state" style="gap:12px;">
            <div style="font-size:32px;line-height:1;">🎬</div>
            <div style="font-size:14px;font-weight:600;color:var(--text);">${escHtml(item.title || '视频文件')}</div>
            <div style="font-size:12px;color:var(--muted);max-width:440px;text-align:center;line-height:1.6;">
              当前浏览器无法直接解码该视频编码（例如 ProRes / 10-bit / 非 H.264 编码），请下载到本地播放器打开。
            </div>
            ${dlUrl ? `<a class="small-btn active" href="${escHtml(dlUrl)}" download style="text-decoration:none;margin-top:4px;">⬇ 直接下载原文件</a>` : ''}
          </div>
        `;
      };
      wrap.appendChild(media);
      stage.appendChild(wrap);
      return;
    }

    // 6. Binary / Archive Download Card (.blend, .zip, .exr, etc.)
    if (item.kind === 'download') {
      const dlUrl = item.url ? `${item.url}${item.url.includes('?') ? '&' : '?'}download=1` : '';
      stage.innerHTML = `
        <div class="pv-empty-state" style="gap:12px;">
          <div style="font-size:32px;line-height:1;">📦</div>
          <div style="font-size:14px;font-weight:600;color:var(--text);">${escHtml(item.title || '二进制文件')}</div>
          <div style="font-size:12px;color:var(--muted);word-break:break-all;max-width:440px;text-align:center;">${escHtml(item.filePath || item.subtitle || '')}</div>
          ${dlUrl ? `<a class="small-btn active" href="${escHtml(dlUrl)}" download style="text-decoration:none;margin-top:4px;">⬇ 下载文件</a>` : ''}
        </div>
      `;
    }
  }

  $('btn-pv-new-tab')?.addEventListener('click', () => {
    createNewEmptyPreviewTab();
  });
  $('btn-pv-home-cwd')?.addEventListener('click', () => {
    navigateFilesRoot(getConvWorkspaceRoot());
  });
  $('btn-pv-tree')?.addEventListener('click', () => {
    state.previewTreeOpen = !state.previewTreeOpen;
    syncPreviewExplorerForItem(getActivePreviewItem(), false, {
      autoExpandAncestors: false,
      explicitRoot: state.previewTreeRoot || getConvWorkspaceRoot(),
    });
    if (state.activePanel === 'files') {
      applyDrawerWidth($('side-panel'), getTargetFilesPanelWidth());
    }
  });
  $('btn-pv-exp-upload')?.addEventListener('click', () => {
    const root = state.previewTreeRoot || getConvWorkspaceRoot();
    if (root) triggerFolderUploadPicker(root);
  });
  $('btn-pv-exp-download')?.addEventListener('click', () => {
    const root = state.previewTreeRoot || getConvWorkspaceRoot();
    if (root) triggerFolderDownload(root, root.split('/').filter(Boolean).pop() || 'folder');
  });
  $('btn-pv-upload-cancel')?.addEventListener('click', () => {
    if (_pvActiveUpload) {
      _pvActiveUpload.cancelled = true;
      _pvActiveUpload.abortCurrent?.();
    }
  });
  $('pv-folder-upload-input')?.addEventListener('change', (e) => {
    const files = Array.from(e.target.files || []);
    const targetDir = _pvUploadTargetDir || state.previewTreeRoot || getConvWorkspaceRoot();
    const targetRel = _pvUploadTargetRel || '';
    e.target.value = '';
    if (files.length && targetDir) {
      uploadFilesToFolder(targetDir, files, { rel: targetRel });
    }
  });
  $('pv-folder-dir-input')?.addEventListener('change', (e) => {
    const files = Array.from(e.target.files || []);
    const targetDir = _pvUploadTargetDir || state.previewTreeRoot || getConvWorkspaceRoot();
    const targetRel = _pvUploadTargetRel || '';
    e.target.value = '';
    if (files.length && targetDir) {
      uploadFilesToFolder(targetDir, files, { rel: targetRel });
    }
  });
  const expTreeEl = $('pv-exp-tree');
  if (expTreeEl) {
    expTreeEl.addEventListener('dragover', (ev) => {
      if (!ev.dataTransfer?.types?.includes('Files')) return;
      ev.preventDefault();
      ev.dataTransfer.dropEffect = 'copy';
      expTreeEl.classList.add('is-drop-target');
    });
    expTreeEl.addEventListener('dragleave', (ev) => {
      if (!expTreeEl.contains(ev.relatedTarget)) expTreeEl.classList.remove('is-drop-target');
    });
    expTreeEl.addEventListener('drop', async (ev) => {
      if (!ev.dataTransfer?.types?.includes('Files')) return;
      ev.preventDefault();
      expTreeEl.classList.remove('is-drop-target');
      const root = state.previewTreeRoot || getConvWorkspaceRoot();
      const dropped = await collectDroppedItems(ev.dataTransfer);
      if (dropped.length && root) uploadFilesToFolder(root, dropped);
    });
    expTreeEl.addEventListener('contextmenu', (ev) => {
      if (ev.target.closest('.pv-tree-row')) return;
      ev.preventDefault();
      const root = state.previewTreeRoot || getConvWorkspaceRoot();
      if (root) openFolderContextMenu(root, ev.clientX, ev.clientY, { title: root.split('/').filter(Boolean).pop() || root });
    });
  }
  $('btn-pv-exp-refresh')?.addEventListener('click', () => {
    syncPreviewExplorerForItem(getActivePreviewItem(), true, {
      autoExpandAncestors: false,
      explicitRoot: state.previewTreeRoot || getConvWorkspaceRoot(),
    });
  });
  $('pv-mode-seg')?.addEventListener('click', (e) => {
    const btn = e.target.closest('.pv-seg-btn');
    const item = getActivePreviewItem();
    if (!btn || !item) return;
    item.mode = btn.dataset.pvMode || 'render';
    renderPreviewDrawer();
  });
  $('btn-pv-zoom-in')?.addEventListener('click', () => {
    if (_pvImgCtrl) {
      _pvImgCtrl.stepZoom(1);
      return;
    }
    const cur = state.previewZoom || 1;
    state.previewZoom = Math.min(8, +(cur * 1.28).toFixed(3));
    applyPreviewImageZoom();
  });
  $('btn-pv-zoom-out')?.addEventListener('click', () => {
    if (_pvImgCtrl) {
      _pvImgCtrl.stepZoom(-1);
      return;
    }
    const cur = state.previewZoom || 1;
    state.previewZoom = Math.max(0.05, +(cur / 1.28).toFixed(3));
    applyPreviewImageZoom();
  });
  $('btn-pv-zoom-fit')?.addEventListener('click', () => {
    if (_pvImgCtrl) {
      _pvImgCtrl.fit();
      return;
    }
    state.previewZoom = 0;
    applyPreviewImageZoom();
  });
  $('btn-pv-reload')?.addEventListener('click', () => {
    const item = getActivePreviewItem();
    if (!item) return;
    item.reloadNonce = (item.reloadNonce || 0) + 1;
    renderPreviewDrawer();
  });
  $('btn-pv-wrap')?.addEventListener('click', () => {
    state.previewWordWrap = !state.previewWordWrap;
    localStorage.setItem('pa_pv_wrap', state.previewWordWrap ? '1' : '0');
    $('btn-pv-wrap')?.classList.toggle('active', state.previewWordWrap);
    $('pv-stage')?.querySelector('.pv-source-scroll')?.classList.toggle('is-wrap', state.previewWordWrap);
  });
  $('btn-pv-download')?.addEventListener('click', () => {
    const item = getActivePreviewItem();
    if (!item) return;
    if (item.filePath || (item.url && !item.isRemote)) {
      triggerFileDownload(item.filePath || '', item.title || '', item.url || '');
      return;
    }
    if (item.inlineContent !== null && item.inlineContent !== undefined) {
      const ext = item.kind === 'svg' ? '.svg' : (item.kind === 'markdown' ? '.md' : '.html');
      const name = item.title && item.title.includes('.') ? item.title : `${item.title || 'snippet'}${ext}`;
      const blob = new Blob([String(item.inlineContent)], { type: 'text/plain;charset=utf-8' });
      const blobUrl = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = blobUrl;
      a.download = name;
      document.body.appendChild(a);
      a.click();
      setTimeout(() => { a.remove(); URL.revokeObjectURL(blobUrl); }, 200);
      toast(`开始下载：${name}`);
    }
  });
  $('btn-pv-copy')?.addEventListener('click', async () => {
    const item = getActivePreviewItem();
    if (!item) return;
    const textToCopy = item.loadedText || item.filePath || item.url || item.title;
    try {
      await navigator.clipboard.writeText(textToCopy);
      toast(item.loadedText ? '已复制完整内容' : '已复制链接 / 路径');
    } catch {
      toast('复制失败');
    }
  });
  $('btn-pv-external')?.addEventListener('click', () => {
    const item = getActivePreviewItem();
    if (item && item.url) window.open(item.url, '_blank', 'noopener,noreferrer');
  });
  $('btn-pv-expand')?.addEventListener('click', () => {
    const item = getActivePreviewItem();
    if (item && item.kind === 'image' && item.url) {
      openImageLightbox(item.url);
      return;
    }
    state.previewWide = !state.previewWide;
    if (state.activePanel === 'files') {
      applyDrawerWidth($('side-panel'), getTargetFilesPanelWidth());
    }
    syncPreviewExpandButton();
  });

  async function syncDotJobsFromServer() {
    try {
      const res = await api('/api/dot/jobs');
      applyDotBgJobsState(
        Array.isArray(res.jobs) ? res.jobs : [],
        typeof res.frontdeskBusy === 'boolean' ? res.frontdeskBusy : false,
        { nextRecentDone: Array.isArray(res.recentDone) ? res.recentDone : undefined },
      );
      if (state.activeConvId === state.mainConvId) {
        syncDotWorkingStack(false, false);
      }
    } catch {
      // Ignore transient network errors; WS reconnect will push authoritative snapshot.
    }
  }

  async function createBatchDigestCard(ids = []) {
    try {
      const res = await api('/api/dot/digest', {
        method: 'POST',
        body: JSON.stringify({ ids, limit: 6 }),
      });
      if (res && res.ok) {
        if ((state.dotBgJobs || []).length === 0) {
          animateDismissDotTray(() => markAllDoneTasksSeen());
        } else {
          state.dotJobsTrayOpen = false;
          markAllDoneTasksSeen();
        }
        toast(`📑 已在主对话生成 ${res.count} 项任务的多标签汇总卡`);
      }
    } catch (e) {
      toast(`生成汇总卡失败：${e.message}`);
    }
  }

  // Unified right-drawer transition helper: zero double-width bounce when swapping between right drawers!
  function anyRightDrawerOpen(except = '') {
    if (except !== 'panel' && state.activePanel) return true;
    if (except !== 'sideChat' && state.sideChatOpen) return true;
    if (except !== 'report' && state.reportDrawerOpen) return true;
    if (except !== 'review' && state.reviewDrawerOpen) return true;
    return false;
  }

  function applyDrawerWidth(el, w) {
    if (!el) return;
    const px = Math.max(320, Math.round(w)) + 'px';
    el.style.width = px;
    el.style.setProperty('--panel-w', px);
  }

  function instantHideDrawerEl(el) {
    if (!el) return;
    el.classList.add('is-instant-hide', 'is-closed');
    el.classList.remove('is-swap-in', 'is-instant-swap');
    // Restore display after layout settles so subsequent normal opens animate cleanly
    requestAnimationFrame(() => {
      requestAnimationFrame(() => {
        el.classList.remove('is-instant-hide');
      });
    });
  }

  function showDrawerEl(el, widthPx, isSwap) {
    if (!el) return;
    el.classList.remove('is-instant-hide', 'is-swap-in');
    applyDrawerWidth(el, widthPx);
    if (isSwap) {
      el.classList.add('is-instant-swap');
      el.classList.remove('is-closed');
      void el.offsetWidth;
      el.classList.add('is-swap-in');
      requestAnimationFrame(() => el.classList.remove('is-instant-swap'));
    } else {
      el.classList.remove('is-instant-swap');
      el.classList.remove('is-closed');
    }
  }

  function closeOtherRightDrawers(except, instant) {
    if (except !== 'panel' && state.activePanel) {
      state.activePanel = null;
      const p = $('side-panel');
      if (instant) instantHideDrawerEl(p);
      else p?.classList.add('is-closed');
      document.querySelectorAll('.panel-toggle-btn[data-panel], .editor-tab[data-panel]').forEach((b) => b.classList.remove('active'));
    }
    if (except !== 'sideChat' && state.sideChatOpen) {
      state.sideChatOpen = false;
      const sc = $('side-chat-pane');
      if (instant) instantHideDrawerEl(sc);
      else sc?.classList.add('is-closed');
      renderSideChatHeader();
    }
    if (except !== 'report' && state.reportDrawerOpen) {
      state.reportDrawerOpen = false;
      const rd = $('report-drawer');
      if (instant) instantHideDrawerEl(rd);
      else rd?.classList.add('is-closed');
      updateTopbarReportButton();
    }
    if (except !== 'review' && state.reviewDrawerOpen) {
      state.reviewDrawerOpen = false;
      const rv = $('review-drawer');
      if (instant) instantHideDrawerEl(rv);
      else rv?.classList.add('is-closed');
    }
  }

  // ===== TURN CODE CHANGES EXTRACTOR & REVIEW DIFF DRAWER =====
  const REVIEW_DIFF_ICON_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="9" y1="13" x2="15" y2="13"/><line x1="12" y1="10" x2="12" y2="16"/><line x1="9" y1="18" x2="15" y2="18"/></svg>';

  function unwrapToolStr(v) {
    if (typeof v !== 'string') return v == null ? '' : String(v);
    const s = v;
    if (s.length >= 2 && s[0] === '"' && s[s.length - 1] === '"') {
      try {
        const parsed = JSON.parse(s);
        if (typeof parsed === 'string') return parsed;
      } catch {}
    }
    return s;
  }

  function parseToolJsonMaybe(v) {
    if (Array.isArray(v) || (v && typeof v === 'object')) return v;
    if (typeof v === 'string') {
      try {
        return JSON.parse(v);
      } catch {}
    }
    return null;
  }

  function splitDiffLines(str) {
    const s = String(str || '').replace(/\r\n/g, '\n').replace(/\r/g, '\n');
    if (!s) return [];
    const arr = s.split('\n');
    if (arr.length > 1 && arr[arr.length - 1] === '') arr.pop();
    return arr;
  }

  function computeLineDiffOps(oldText, newText) {
    const a = splitDiffLines(oldText);
    const b = splitDiffLines(newText);
    let prefix = 0;
    const minLen = Math.min(a.length, b.length);
    while (prefix < minLen && a[prefix] === b[prefix]) prefix++;
    let suffix = 0;
    while (suffix < minLen - prefix && a[a.length - 1 - suffix] === b[b.length - 1 - suffix]) suffix++;

    const aMid = a.slice(prefix, a.length - suffix);
    const bMid = b.slice(prefix, b.length - suffix);
    const ops = [];
    for (let i = 0; i < prefix; i++) ops.push({ type: 'ctx', text: a[i] });

    const m = aMid.length;
    const n = bMid.length;
    if (m === 0 && n === 0) {
      // No change
    } else if (m === 0) {
      for (let j = 0; j < n; j++) ops.push({ type: 'add', text: bMid[j] });
    } else if (n === 0) {
      for (let i = 0; i < m; i++) ops.push({ type: 'del', text: aMid[i] });
    } else if (m * n <= 160000) {
      // Exact LCS DP on middle changed slice
      const dp = new Uint32Array((m + 1) * (n + 1));
      const stride = n + 1;
      for (let i = m - 1; i >= 0; i--) {
        const ai = aMid[i];
        const row = i * stride;
        const nextRow = (i + 1) * stride;
        for (let j = n - 1; j >= 0; j--) {
          if (ai === bMid[j]) dp[row + j] = dp[nextRow + j + 1] + 1;
          else dp[row + j] = dp[nextRow + j] >= dp[row + j + 1] ? dp[nextRow + j] : dp[row + j + 1];
        }
      }
      let i = 0;
      let j = 0;
      while (i < m && j < n) {
        if (aMid[i] === bMid[j]) {
          ops.push({ type: 'ctx', text: aMid[i] });
          i++;
          j++;
        } else if (dp[(i + 1) * stride + j] >= dp[i * stride + j + 1]) {
          ops.push({ type: 'del', text: aMid[i] });
          i++;
        } else {
          ops.push({ type: 'add', text: bMid[j] });
          j++;
        }
      }
      while (i < m) ops.push({ type: 'del', text: aMid[i++] });
      while (j < n) ops.push({ type: 'add', text: bMid[j++] });
    } else {
      for (let i = 0; i < m; i++) ops.push({ type: 'del', text: aMid[i] });
      for (let j = 0; j < n; j++) ops.push({ type: 'add', text: bMid[j] });
    }

    for (let i = a.length - suffix; i < a.length; i++) ops.push({ type: 'ctx', text: a[i] });
    return ops;
  }

  function tokenizeInlineDiff(line) {
    return String(line || '').match(/([A-Za-z0-9_]+|\s+|[^\sA-Za-z0-9_])/g) || [];
  }

  function renderInlineWordDiffPair(oldLine, newLine) {
    const a = tokenizeInlineDiff(oldLine);
    const b = tokenizeInlineDiff(newLine);
    if (a.length * b.length > 18000) {
      return { oldHtml: escHtml(oldLine), newHtml: escHtml(newLine) };
    }
    const m = a.length;
    const n = b.length;
    const stride = n + 1;
    const dp = new Uint16Array((m + 1) * stride);
    for (let i = m - 1; i >= 0; i--) {
      const row = i * stride;
      const next = (i + 1) * stride;
      for (let j = n - 1; j >= 0; j--) {
        if (a[i] === b[j]) dp[row + j] = dp[next + j + 1] + 1;
        else dp[row + j] = dp[next + j] >= dp[row + j + 1] ? dp[next + j] : dp[row + j + 1];
      }
    }
    const oldParts = [];
    const newParts = [];
    let i = 0;
    let j = 0;
    while (i < m && j < n) {
      if (a[i] === b[j]) {
        oldParts.push({ t: 'eq', s: a[i] });
        newParts.push({ t: 'eq', s: b[j] });
        i++;
        j++;
      } else if (dp[(i + 1) * stride + j] >= dp[i * stride + j + 1]) {
        oldParts.push({ t: 'chg', s: a[i++] });
      } else {
        newParts.push({ t: 'chg', s: b[j++] });
      }
    }
    while (i < m) oldParts.push({ t: 'chg', s: a[i++] });
    while (j < n) newParts.push({ t: 'chg', s: b[j++] });

    const joinParts = (parts, cls) => {
      let out = '';
      let buf = '';
      let curT = '';
      const flush = () => {
        if (!buf) return;
        out += curT === 'chg' ? `<span class="${cls}">${escHtml(buf)}</span>` : escHtml(buf);
        buf = '';
      };
      for (const p of parts) {
        if (p.t !== curT) {
          flush();
          curT = p.t;
        }
        buf += p.s;
      }
      flush();
      return out;
    };
    return {
      oldHtml: joinParts(oldParts, 'rv-word-del'),
      newHtml: joinParts(newParts, 'rv-word-add'),
    };
  }

  function parseApplyPatchFiles(patchText) {
    const out = [];
    const lines = String(patchText || '').replace(/\r\n/g, '\n').split('\n');
    let cur = null;
    const flush = () => {
      if (cur && cur.ops.length) out.push(cur);
      cur = null;
    };
    for (const ln of lines) {
      const mUpd = ln.match(/^\*\*\*\s+(Update|Add|Delete)\s+File:\s+(.+)$/);
      if (mUpd) {
        flush();
        cur = { path: mUpd[2].trim(), isNew: mUpd[1] === 'Add', ops: [] };
        continue;
      }
      if (!cur) continue;
      if (ln.startsWith('*** End Patch') || ln.startsWith('*** Move to:')) continue;
      if (ln.startsWith('@@')) continue;
      if (ln.startsWith('+')) cur.ops.push({ type: 'add', text: ln.slice(1) });
      else if (ln.startsWith('-')) cur.ops.push({ type: 'del', text: ln.slice(1) });
      else if (ln.startsWith(' ')) cur.ops.push({ type: 'ctx', text: ln.slice(1) });
    }
    flush();
    return out;
  }

  function stripTruncatedTag(s) {
    return String(s || '').replace(/\n?<truncated \d+ bytes>\s*$/, '');
  }

  function decodePartialJsonString(raw, startQuoteIdx) {
    let out = '';
    let i = startQuoteIdx + 1;
    while (i < raw.length) {
      const ch = raw[i];
      if (ch === '"') return { value: out, endIdx: i, complete: true };
      if (ch === '\\') {
        if (i + 1 >= raw.length) break;
        const nx = raw[i + 1];
        if (nx === 'n') { out += '\n'; i += 2; }
        else if (nx === 'r') { out += '\r'; i += 2; }
        else if (nx === 't') { out += '\t'; i += 2; }
        else if (nx === '"' || nx === '\\' || nx === '/') { out += nx; i += 2; }
        else if (nx === 'u' && i + 5 < raw.length) {
          const hex = raw.slice(i + 2, i + 6);
          if (/^[0-9a-fA-F]{4}$/.test(hex)) {
            out += String.fromCharCode(parseInt(hex, 16));
            i += 6;
          } else { out += nx; i += 2; }
        } else { out += nx; i += 2; }
      } else {
        out += ch;
        i++;
      }
    }
    return { value: out, endIdx: i, complete: false };
  }

  function parseTruncatedEditsArray(rawVal) {
    if (Array.isArray(rawVal)) return { edits: rawVal, truncated: false };
    if (typeof rawVal !== 'string') return { edits: [], truncated: false };
    const truncated = /<truncated \d+ bytes>/.test(rawVal);
    const cleaned = stripTruncatedTag(rawVal).trim();
    if (!cleaned) return { edits: [], truncated };
    try {
      const parsed = JSON.parse(cleaned);
      if (Array.isArray(parsed)) return { edits: parsed, truncated };
    } catch {}

    // Recover all complete `{...}` objects + partial trailing object from truncated JSON array
    const edits = [];
    let inStr = false;
    let esc = false;
    let depth = 0;
    let objStart = -1;
    let lastObjEnd = 0;
    for (let i = 0; i < cleaned.length; i++) {
      const ch = cleaned[i];
      if (inStr) {
        if (esc) { esc = false; continue; }
        if (ch === '\\') { esc = true; continue; }
        if (ch === '"') inStr = false;
        continue;
      }
      if (ch === '"') { inStr = true; continue; }
      if (ch === '{') {
        if (depth === 0) objStart = i;
        depth++;
      } else if (ch === '}') {
        depth--;
        if (depth === 0 && objStart >= 0) {
          try {
            const obj = JSON.parse(cleaned.slice(objStart, i + 1));
            if (obj && typeof obj === 'object') edits.push(obj);
          } catch {}
          lastObjEnd = i + 1;
          objStart = -1;
        }
      }
    }
    // Recover partial trailing `{...}` if truncated mid-edit
    if (objStart >= 0 && objStart >= lastObjEnd) {
      const tail = cleaned.slice(objStart);
      const extractKey = (k) => {
        const m = new RegExp(`"${k}"\\s*:\\s*"`).exec(tail);
        if (!m) return null;
        return decodePartialJsonString(tail, m.index + m[0].length - 1);
      };
      const rHit = extractKey('Replacement') || extractKey('replacement') || extractKey('ReplacementContent');
      const tHit = extractKey('Target') || extractKey('target') || extractKey('TargetContent');
      if (rHit || tHit) {
        edits.push({
          Target: tHit ? tHit.value : '',
          Replacement: rHit ? rHit.value : '',
          _partial: true,
        });
      }
    }
    return { edits, truncated: true };
  }

  function extractTurnCodeChanges(msg) {
    if (!msg || !Array.isArray(msg.blocks)) return null;
    const fileMap = new Map();

    const ensureFile = (rawPath) => {
      const p = unwrapToolStr(rawPath || '').trim();
      if (!p) return null;
      if (!fileMap.has(p)) {
        const parts = p.split('/');
        const name = parts.pop() || p;
        const dir = parts.join('/') || '/';
        const shortDir = parts.slice(-1)[0] || dir;
        fileMap.set(p, {
          path: p,
          name,
          dir,
          shortDir,
          added: 0,
          removed: 0,
          isNew: false,
          truncated: false,
          hunks: [],
        });
      }
      return fileMap.get(p);
    };

    const pushHunk = (rec, ops, lineHint = 0, targetText = '', replText = '', countStats = true) => {
      if (!rec || !ops.length) return;
      let add = 0;
      let del = 0;
      for (const op of ops) {
        if (op.type === 'add') add++;
        else if (op.type === 'del') del++;
      }
      if (add === 0 && del === 0) return;
      if (countStats) {
        rec.added += add;
        rec.removed += del;
      }
      rec.hunks.push({
        lineHint: Number(lineHint || 0),
        targetText: String(targetText || ''),
        replText: String(replText || ''),
        ops,
        added: add,
        removed: del,
      });
    };

    for (const b of msg.blocks) {
      if (!b || b.type !== 'tool') continue;
      const st = String(b.status || '').toLowerCase();
      if (st === 'error' || st === 'failed' || st === 'rejected' || st === 'cancelled') continue;
      const name = String(b.name || '').toLowerCase();
      const args = (b.args && typeof b.args === 'object') ? b.args : (parseToolJsonMaybe(b.args) || {});
      const outputStr = String(b.output || '');
      const lineMatch = outputStr.match(/starting at line (\d+)/i);
      const lineHint = lineMatch ? Number(lineMatch[1]) : 0;
      const outDeltaMatch = outputStr.match(/\(\+(\d+)\/-(\d+)\s*lines?\)/i);
      const outAdded = outDeltaMatch ? Number(outDeltaMatch[1]) : null;
      const outRemoved = outDeltaMatch ? Number(outDeltaMatch[2]) : null;

      if (name === 'edit_file' || name === 'replace_file_content' || name === 'multi_replace_file_content') {
        const rawPath = args.Path || args.path || args.TargetFile || args.file_path || '';
        const rec = ensureFile(rawPath);
        if (!rec) continue;
        const rawEdits = args.Edits ?? args.edits ?? args.ReplacementChunks;
        if (rawEdits !== undefined) {
          const { edits: editsList, truncated } = parseTruncatedEditsArray(rawEdits);
          if (truncated) rec.truncated = true;
          const useOutStats = truncated && outAdded !== null && outRemoved !== null;
          if (useOutStats) {
            rec.added += outAdded;
            rec.removed += outRemoved;
          }
          for (const ed of editsList) {
            if (!ed || typeof ed !== 'object') continue;
            let tgt = stripTruncatedTag(unwrapToolStr(ed.Target ?? ed.target ?? ed.TargetContent ?? ''));
            let rep = stripTruncatedTag(unwrapToolStr(ed.Replacement ?? ed.replacement ?? ed.ReplacementContent ?? ''));
            if (ed._partial && (!tgt || !rep)) {
              const sampleLines = splitDiffLines(rep || tgt);
              if (sampleLines.length) {
                const ops = sampleLines.map((ln) => ({ type: rep ? 'add' : 'del', text: ln }));
                pushHunk(rec, ops, ed.StartLine || lineHint, tgt, rep, !useOutStats);
              }
              continue;
            }
            if (ed._partial && tgt && rep) {
              // Drop trailing truncated tail lines caused by compact transcript 2048-byte cutoff
              const tL = splitDiffLines(tgt);
              const rL = splitDiffLines(rep);
              if (tL.length && rL.length && tL.length <= rL.length) {
                const lastT = tL[tL.length - 1];
                const matchIdx = rL.findIndex((ln, idx) => idx >= tL.length - 1 && ln.startsWith(lastT));
                if (matchIdx >= 0) {
                  tgt = tL.slice(0, -1).join('\n');
                  rep = rL.slice(0, matchIdx).join('\n');
                }
              }
            }
            const ops = computeLineDiffOps(tgt, rep);
            pushHunk(rec, ops, ed.StartLine || lineHint, tgt, rep, !useOutStats);
          }
        } else if ('Target' in args || 'Replacement' in args || 'TargetContent' in args || 'ReplacementContent' in args) {
          const rawTgt = unwrapToolStr(args.Target ?? args.target ?? args.TargetContent ?? '');
          const rawRep = unwrapToolStr(args.Replacement ?? args.replacement ?? args.ReplacementContent ?? '');
          const truncated = /<truncated \d+ bytes>/.test(rawTgt) || /<truncated \d+ bytes>/.test(rawRep);
          if (truncated) rec.truncated = true;
          const useOutStats = truncated && outAdded !== null && outRemoved !== null;
          if (useOutStats) {
            rec.added += outAdded;
            rec.removed += outRemoved;
          }
          const tgt = stripTruncatedTag(rawTgt);
          const rep = stripTruncatedTag(rawRep);
          const ops = computeLineDiffOps(tgt, rep);
          pushHunk(rec, ops, args.StartLine || lineHint, tgt, rep, !useOutStats);
        }
      } else if (name === 'write_file' || name === 'write_to_file') {
        const rawPath = args.Path || args.path || args.TargetFile || '';
        const rec = ensureFile(rawPath);
        if (!rec) continue;
        const rawContent = unwrapToolStr(args.Content ?? args.content ?? args.CodeContent ?? '');
        if (/<truncated \d+ bytes>/.test(rawContent)) rec.truncated = true;
        const content = stripTruncatedTag(rawContent);
        const lines = splitDiffLines(content);
        if (!lines.length) continue;
        const isCreated = /created file/i.test(outputStr) || !args.Overwrite;
        if (isCreated) rec.isNew = true;
        const ops = lines.map((ln) => ({ type: 'add', text: ln }));
        pushHunk(rec, ops, 1, '', content);
      } else if (name === 'apply_patch' || (name === 'file_change' && (args.patch || args.changes))) {
        const patchStr = stripTruncatedTag(unwrapToolStr(args.patch || args.input || outputStr || ''));
        if (patchStr.includes('*** Update File:') || patchStr.includes('*** Add File:')) {
          for (const pf of parseApplyPatchFiles(patchStr)) {
            const rec = ensureFile(pf.path);
            if (!rec) continue;
            if (pf.isNew) rec.isNew = true;
            pushHunk(rec, pf.ops, 0, '', '');
          }
        } else if (Array.isArray(args.changes)) {
          for (const ch of args.changes) {
            if (!ch || !ch.path) continue;
            const rec = ensureFile(ch.path);
            if (!rec) continue;
            if (ch.kind === 'add' || ch.kind === 'create') rec.isNew = true;
            const ops = ch.diff
              ? parseApplyPatchFiles(`*** Update File: ${ch.path}\n${ch.diff}`).flatMap((x) => x.ops)
              : computeLineDiffOps(ch.old_content || '', ch.new_content || '');
            if (ops.length) pushHunk(rec, ops, 0, ch.old_content || '', ch.new_content || '');
            else {
              rec.added += Number(ch.added || 0);
              rec.removed += Number(ch.removed || 0);
            }
          }
        }
      }
    }

    const files = Array.from(fileMap.values()).filter((f) => f.added > 0 || f.removed > 0 || f.hunks.length > 0);
    if (!files.length) return null;
    const totalAdded = files.reduce((s, f) => s + f.added, 0);
    const totalRemoved = files.reduce((s, f) => s + f.removed, 0);
    return {
      msgId: msg.id || '',
      files,
      totalAdded,
      totalRemoved,
    };
  }

  function buildTurnDiffCard(msg, turnPrompt = '') {
    const changes = extractTurnCodeChanges(msg);
    if (!changes) return null;
    const stableFileSig = changes.files.map((f) => `${f.path}:${f.added}:${f.removed}`).join('|');
    const cardKey = `${stableFileSig}@${Math.round(Number(msg.created_at || 0))}`;
    const card = document.createElement('div');
    card.className = 'turn-diff-card' + (state.expandedDiffCards.has(cardKey) ? ' is-open' : '');

    const n = changes.files.length;
    const countText = n === 1 ? '1 file changed' : `${n} files changed`;
    const statsHtml = [
      changes.totalAdded > 0 ? `<span class="tdc-add">+${changes.totalAdded}</span>` : '',
      changes.totalRemoved > 0 ? `<span class="tdc-del">-${changes.totalRemoved}</span>` : '',
    ].filter(Boolean).join('');

    const head = document.createElement('div');
    head.className = 'tdc-head';
    head.innerHTML = `
      <div class="tdc-head-left">
        <span class="tdc-count">${escHtml(countText)}</span>
        <span class="tdc-stats">${statsHtml}</span>
        <span class="tdc-chev" aria-hidden="true">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg>
        </span>
      </div>
      <button type="button" class="tdc-review-btn" title="在右侧栏查看代码变更 Diff">
        ${REVIEW_DIFF_ICON_SVG}
        <span>Review</span>
      </button>
    `;

    head.addEventListener('click', (e) => {
      if (e.target.closest('.tdc-review-btn')) return;
      const open = card.classList.toggle('is-open');
      if (open) state.expandedDiffCards.add(cardKey);
      else state.expandedDiffCards.delete(cardKey);
    });

    head.querySelector('.tdc-review-btn').addEventListener('click', (e) => {
      e.stopPropagation();
      openReviewDrawer({ ...changes, turnPrompt });
    });

    const filesEl = document.createElement('div');
    filesEl.className = 'tdc-files';
    changes.files.forEach((f) => {
      const row = document.createElement('button');
      row.type = 'button';
      row.className = 'tdc-file-row';
      row.title = `查看 ${f.path} 的 Diff`;
      const fStats = [
        f.added > 0 ? `<span class="tdc-add">+${f.added}</span>` : '',
        f.removed > 0 ? `<span class="tdc-del">-${f.removed}</span>` : '',
      ].filter(Boolean).join('');
      row.innerHTML = `
        <span class="tdc-file-ico">${getFileIconHtml(f.name)}</span>
        <span class="tdc-file-name">${escHtml(f.name)}</span>
        ${f.isNew ? '<span class="tdc-new-badge">NEW</span>' : ''}
        <span class="tdc-file-dir">${escHtml(f.dir)}</span>
        <span class="tdc-file-stats">${fStats}</span>
      `;
      row.addEventListener('click', (e) => {
        e.stopPropagation();
        openReviewDrawer({ ...changes, turnPrompt }, f.path);
      });
      filesEl.appendChild(row);
    });

    card.appendChild(head);
    card.appendChild(filesEl);
    return card;
  }

  function syncReviewExpandButton() {
    const btn = $('btn-rv-expand');
    if (!btn) return;
    const isExpanded = Boolean(state.reviewWide);
    btn.classList.toggle('is-expanded', isExpanded);
    btn.classList.toggle('active', isExpanded);
    btn.setAttribute('aria-pressed', isExpanded ? 'true' : 'false');
    btn.title = isExpanded ? '收缩恢复默认宽度' : '宽屏展开';
  }

  function setReviewDrawerVisible(visible) {
    const drawer = $('review-drawer');
    const resizer = $('panel-resizer');
    if (!drawer) return;
    if (visible) {
      const isSwap = anyRightDrawerOpen('review');
      state.reviewDrawerOpen = true;
      closeOtherRightDrawers('review', isSwap);
      const targetW = state.reviewWide
        ? Math.min(1180, Math.round(window.innerWidth * 0.72))
        : Math.max(580, Math.min(Math.round(window.innerWidth * 0.56), Math.max(state.panelWidth, 620)));
      showDrawerEl(drawer, targetW, isSwap);
      resizer?.classList.remove('is-closed');
    } else {
      state.reviewDrawerOpen = false;
      drawer.classList.remove('is-swap-in');
      drawer.classList.add('is-closed');
      if (!anyRightDrawerOpen()) resizer?.classList.add('is-closed');
    }
    syncReviewExpandButton();
  }

  function findLinesAnchorInFile(fileLines, replText, targetText, hintLine = 0) {
    if (!Array.isArray(fileLines) || !fileLines.length) return 0;
    const tryFind = (needleLines) => {
      if (!needleLines.length) return 0;
      const maxStart = fileLines.length - needleLines.length;
      if (maxStart < 0) return 0;
      const matches = [];
      const first = needleLines[0];
      for (let i = 0; i <= maxStart; i++) {
        if (fileLines[i] !== first) continue;
        let ok = true;
        for (let k = 1; k < needleLines.length; k++) {
          if (fileLines[i + k] !== needleLines[k]) {
            ok = false;
            break;
          }
        }
        if (ok) matches.push(i + 1);
      }
      if (!matches.length) return 0;
      if (matches.length === 1 || !hintLine) return matches[0];
      let best = matches[0];
      let bestDist = Math.abs(best - hintLine);
      for (const m of matches) {
        const d = Math.abs(m - hintLine);
        if (d < bestDist) {
          best = m;
          bestDist = d;
        }
      }
      return best;
    };
    const rLines = splitDiffLines(replText);
    const hit1 = tryFind(rLines);
    if (hit1) return hit1;
    const tLines = splitDiffLines(targetText);
    return tryFind(tLines);
  }

  function updateReviewCommentBar() {
    const bar = $('rv-comment-bar');
    const txt = $('rv-comment-bar-text');
    if (!bar || !txt) return;
    const list = state.reviewComments || [];
    if (!list.length) {
      bar.classList.add('hidden');
      return;
    }
    const fileSet = new Set(list.map((c) => c.filePath));
    txt.textContent = `已添加 ${list.length} 条行级批注（${fileSet.size} 个文件）`;
    bar.classList.remove('hidden');
  }

  function formatReviewCommentsPrompt(comments) {
    const lines = [
      '请根据以下行级代码 Review 批注进行精准修改并完成必要验证：',
      '',
    ];
    comments.forEach((c, idx) => {
      const rangeStr = c.lineStart && c.lineEnd && c.lineEnd !== c.lineStart
        ? `L${c.lineStart}-L${c.lineEnd}`
        : (c.lineStart ? `L${c.lineStart}` : 'diff');
      lines.push(`### ${idx + 1}. \`${c.filePath}\` (${rangeStr})`);
      if (c.codeSnippet) {
        lines.push('```');
        lines.push(c.codeSnippet);
        lines.push('```');
      }
      lines.push(`> **修改批注**：${c.body}`);
      lines.push('');
    });
    return lines.join('\n').trim();
  }

  async function sendReviewCommentsToAgent(comments, targetConvId = '') {
    if (!Array.isArray(comments) || !comments.length) return;
    const convId = targetConvId || (state.reviewData && state.reviewData.convId) || state.activeConvId;
    const conv = state.conversations.find((c) => c.id === convId) || getActiveConv();
    if (!conv || conv.is_draft) {
      toast('请先切换到具体代码会话后再回传批注');
      return;
    }
    const promptText = formatReviewCommentsPrompt(comments);
    try {
      const mode = conv.status === 'running' ? getEffectiveRunMode() : 'queue';
      await api(`/api/conversations/${conv.id}/prompt`, {
        method: 'POST',
        body: JSON.stringify({ text: promptText, mode }),
      });
      const sentIds = new Set(comments.map((c) => c.id));
      state.reviewComments = (state.reviewComments || []).filter((c) => !sentIds.has(c.id));
      updateReviewCommentBar();
      document.querySelectorAll('.rv-comment-card-row').forEach((el) => {
        if (sentIds.has(el.dataset.commentId)) el.remove();
      });
      toast(`✅ 已回传 ${comments.length} 条行级批注给「${conv.title}」处理`);
      if (state.activeConvId !== conv.id) {
        await selectConversation(conv.id);
      }
    } catch (e) {
      toast(`回传批注失败：${e.message}`);
    }
  }

  function renderSavedCommentRow(cmt) {
    const tr = document.createElement('tr');
    tr.className = 'rv-comment-card-row';
    tr.dataset.commentId = cmt.id;
    const rangeLbl = cmt.lineStart && cmt.lineEnd && cmt.lineEnd !== cmt.lineStart
      ? `L${cmt.lineStart}–L${cmt.lineEnd}`
      : (cmt.lineStart ? `L${cmt.lineStart}` : '行批注');
    tr.innerHTML = `
      <td colspan="2">
        <div class="rv-cmt-card">
          <div class="rv-cmt-card-head">
            <span class="rv-cmt-line-tag">${escHtml(rangeLbl)}</span>
            <span class="rv-cmt-file-tag">${escHtml(cmt.fileName)}</span>
            <div class="rv-cmt-card-acts">
              <button type="button" class="rv-cmt-mini-btn act-send-one" title="立即发给 Agent 修复">⚡ 立即修复</button>
              <button type="button" class="rv-cmt-mini-btn act-del-cmt" title="删除批注">删除</button>
            </div>
          </div>
          <div class="rv-cmt-card-body">${escHtml(cmt.body)}</div>
        </div>
      </td>
    `;
    tr.querySelector('.act-send-one').onclick = () => sendReviewCommentsToAgent([cmt]);
    tr.querySelector('.act-del-cmt').onclick = () => {
      state.reviewComments = (state.reviewComments || []).filter((x) => x.id !== cmt.id);
      tr.remove();
      updateReviewCommentBar();
    };
    return tr;
  }

  function openInlineCommentEditor(anchorTr, fileRec, lineStart, lineEnd, lineType, codeSnippet) {
    const tbody = anchorTr.parentNode;
    if (!tbody) return;
    tbody.querySelectorAll('.rv-comment-editor-row').forEach((r) => r.remove());

    const rangeLbl = lineStart && lineEnd && lineEnd !== lineStart
      ? `L${lineStart}–L${lineEnd}`
      : (lineStart ? `L${lineStart}` : '当前行');

    const edTr = document.createElement('tr');
    edTr.className = 'rv-comment-editor-row';
    edTr.innerHTML = `
      <td colspan="2">
        <div class="rv-cmt-editor">
          <div class="rv-cmt-ed-head">
            <span class="rv-cmt-line-tag">${escHtml(rangeLbl)}</span>
            <span class="rv-cmt-ed-hint">针对 ${escHtml(fileRec.name)} 添加行级批注</span>
          </div>
          <textarea class="rv-cmt-textarea" rows="3" placeholder="输入修改要求或问题说明（⌘/Ctrl + Enter 暂存）..."></textarea>
          <div class="rv-cmt-ed-foot">
            <button type="button" class="small-btn act-cancel">取消</button>
            <div style="display:flex;gap:6px;">
              <button type="button" class="small-btn act-stage">暂存批注</button>
              <button type="button" class="primary-btn small act-send-now">⚡ 立即发给 Agent 修复</button>
            </div>
          </div>
        </div>
      </td>
    `;
    anchorTr.insertAdjacentElement('afterend', edTr);
    const ta = edTr.querySelector('.rv-cmt-textarea');

    const buildCmt = () => {
      const body = (ta.value || '').trim();
      if (!body) return null;
      return {
        id: `rc_${Date.now()}_${Math.random().toString(36).slice(2, 7)}`,
        filePath: fileRec.path,
        fileName: fileRec.name,
        lineStart: Number(lineStart) || 0,
        lineEnd: Number(lineEnd) || Number(lineStart) || 0,
        lineType: lineType || 'ctx',
        codeSnippet: String(codeSnippet || '').slice(0, 600),
        body,
      };
    };

    const doStage = () => {
      const cmt = buildCmt();
      if (!cmt) {
        ta.focus();
        return;
      }
      state.reviewComments.push(cmt);
      const cardRow = renderSavedCommentRow(cmt);
      edTr.replaceWith(cardRow);
      updateReviewCommentBar();
    };

    edTr.querySelector('.act-cancel').onclick = () => edTr.remove();
    edTr.querySelector('.act-stage').onclick = doStage;
    edTr.querySelector('.act-send-now').onclick = async () => {
      const cmt = buildCmt();
      if (!cmt) {
        ta.focus();
        return;
      }
      edTr.remove();
      await sendReviewCommentsToAgent([cmt]);
    };
    ta.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        e.preventDefault();
        edTr.remove();
      } else if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        doStage();
      }
    });
    requestAnimationFrame(() => ta.focus());
  }

  function renderDiffOpsIntoTbody(tbody, fileRec, fileLines) {
    tbody.innerHTML = '';
    const totalFileLines = Array.isArray(fileLines) ? fileLines.length : 0;

    // Anchor each hunk's real line number when live file content is available
    const anchoredHunks = fileRec.hunks.map((hk) => {
      const anchoredStart = findLinesAnchorInFile(fileLines, hk.replText, hk.targetText, hk.lineHint) || hk.lineHint || 0;
      const newLineCount = hk.ops.filter((o) => o.type !== 'del').length;
      return { ...hk, startLine: anchoredStart, endLine: anchoredStart ? anchoredStart + Math.max(1, newLineCount) - 1 : 0 };
    });

    if (anchoredHunks.every((h) => h.startLine > 0)) {
      anchoredHunks.sort((a, b) => a.startLine - b.startLine);
    }
    if (anchoredHunks.length && anchoredHunks[0].startLine > 0) {
      fileRec.anchoredFirstLine = anchoredHunks[0].startLine;
    }

    const rowSeq = { idx: 0 };
    const appendCodeRow = (type, lnVal, htmlContent, rawText = '') => {
      rowSeq.idx += 1;
      const effLine = Number(lnVal) || 0;
      const tr = document.createElement('tr');
      tr.className = `rv-row is-${type}`;
      tr.dataset.lineNo = String(effLine);
      tr.dataset.rowType = type;
      tr.dataset.rawCode = rawText || '';
      tr.innerHTML = `<td class="rv-ln"><button type="button" class="rv-add-cmt-btn" title="添加行级批注（Shift+点击选中多行）">+</button><span class="rv-ln-num">${lnVal ? escHtml(String(lnVal)) : ''}</span></td><td class="rv-code">${htmlContent || ' '}</td>`;
      tr.querySelector('.rv-add-cmt-btn').addEventListener('click', (e) => {
        e.stopPropagation();
        let startLn = effLine;
        let endLn = effLine;
        let snippet = tr.dataset.rawCode || tr.querySelector('.rv-code')?.textContent || '';
        if (e.shiftKey && state.reviewAnchor && state.reviewAnchor.filePath === fileRec.path && state.reviewAnchor.lineNo && effLine) {
          startLn = Math.min(state.reviewAnchor.lineNo, effLine);
          endLn = Math.max(state.reviewAnchor.lineNo, effLine);
          if (Array.isArray(fileLines) && fileLines.length && endLn <= fileLines.length) {
            snippet = fileLines.slice(startLn - 1, endLn).join('\n');
          }
        }
        state.reviewAnchor = { filePath: fileRec.path, lineNo: effLine };
        openInlineCommentEditor(tr, fileRec, startLn, endLn, type, snippet);
      });
      tbody.appendChild(tr);

      // Re-attach any staged comments anchored to this line
      if (effLine > 0 && Array.isArray(state.reviewComments) && state.reviewComments.length) {
        const matched = state.reviewComments.filter(
          (c) => c.filePath === fileRec.path && (c.lineEnd === effLine || (!c.lineEnd && c.lineStart === effLine))
        );
        matched.forEach((cmt) => tbody.appendChild(renderSavedCommentRow(cmt)));
      }
    };

    const appendFoldBar = (fromLine, toLine) => {
      const hiddenCount = toLine - fromLine + 1;
      if (hiddenCount <= 0) return;
      const tr = document.createElement('tr');
      tr.className = 'rv-fold-row';
      const td = document.createElement('td');
      td.colSpan = 2;
      const inner = document.createElement('div');
      inner.className = 'rv-fold-inner';
      const label = document.createElement('span');
      label.textContent = `+${hiddenCount.toLocaleString()} more lines`;
      inner.appendChild(label);

      if (totalFileLines > 0) {
        if (hiddenCount > 12) {
          const btn10 = document.createElement('button');
          btn10.type = 'button';
          btn10.className = 'rv-fold-btn';
          btn10.textContent = '+10';
          btn10.title = '展开 10 行上下文';
          btn10.onclick = () => {
            const sliceEnd = Math.min(toLine, fromLine + 9);
            const frag = document.createDocumentFragment();
            for (let ln = fromLine; ln <= sliceEnd; ln++) {
              const r = document.createElement('tr');
              r.className = 'rv-row is-ctx';
              r.innerHTML = `<td class="rv-ln">${ln}</td><td class="rv-code">${escHtml(fileLines[ln - 1] || '') || ' '}</td>`;
              frag.appendChild(r);
            }
            tr.parentNode.insertBefore(frag, tr);
            const rem = toLine - sliceEnd;
            if (rem <= 0) {
              tr.remove();
            } else {
              fromLine = sliceEnd + 1;
              label.textContent = `+${rem.toLocaleString()} more lines`;
              if (rem <= 12) btn10.remove();
            }
          };
          inner.appendChild(btn10);
        }
        const btnAll = document.createElement('button');
        btnAll.type = 'button';
        btnAll.className = 'rv-fold-btn';
        btnAll.textContent = hiddenCount <= 12 ? '展开' : '展开全部';
        btnAll.onclick = () => {
          const cap = Math.min(toLine, fromLine + 199);
          const frag = document.createDocumentFragment();
          for (let ln = fromLine; ln <= cap; ln++) {
            const r = document.createElement('tr');
            r.className = 'rv-row is-ctx';
            r.innerHTML = `<td class="rv-ln">${ln}</td><td class="rv-code">${escHtml(fileLines[ln - 1] || '') || ' '}</td>`;
            frag.appendChild(r);
          }
          tr.parentNode.insertBefore(frag, tr);
          if (cap >= toLine) {
            tr.remove();
          } else {
            fromLine = cap + 1;
            label.textContent = `+${(toLine - cap).toLocaleString()} more lines`;
          }
        };
        inner.appendChild(btnAll);
      }
      td.appendChild(inner);
      tr.appendChild(td);
      tbody.appendChild(tr);
    };

    let prevRenderedEnd = 0;

    anchoredHunks.forEach((hk, hIdx) => {
      const start = hk.startLine;
      if (totalFileLines > 0 && start > 1) {
        if (hIdx === 0) {
          // Show top 3 lines of file + fold bar if hunk is far below line 1 (Antigravity Image 3 style!)
          const preCtxStart = Math.max(1, start - 2);
          if (preCtxStart > 5) {
            for (let ln = 1; ln <= 3; ln++) {
              appendCodeRow('ctx', ln, escHtml(fileLines[ln - 1] || ''));
            }
            appendFoldBar(4, preCtxStart - 1);
            for (let ln = preCtxStart; ln < start; ln++) {
              appendCodeRow('ctx', ln, escHtml(fileLines[ln - 1] || ''));
            }
          } else {
            for (let ln = 1; ln < start; ln++) {
              appendCodeRow('ctx', ln, escHtml(fileLines[ln - 1] || ''));
            }
          }
        } else if (prevRenderedEnd > 0 && start > prevRenderedEnd + 1) {
          const gap = start - prevRenderedEnd - 1;
          if (gap <= 4) {
            for (let ln = prevRenderedEnd + 1; ln < start; ln++) {
              appendCodeRow('ctx', ln, escHtml(fileLines[ln - 1] || ''));
            }
          } else {
            appendFoldBar(prevRenderedEnd + 1, start - 1);
          }
        }
      } else if (hIdx > 0) {
        // Fallback divider between unanchored hunks
        const tr = document.createElement('tr');
        tr.className = 'rv-fold-row';
        tr.innerHTML = `<td colspan="2"><div class="rv-fold-inner"><span>···</span></div></td>`;
        tbody.appendChild(tr);
      }

      // Render hunk ops with paired intra-line word diff highlighting, keeping compact 3-line context around edits
      const ops = hk.ops;
      const keepMask = new Uint8Array(ops.length);
      let hasChange = false;
      for (let k = 0; k < ops.length; k++) {
        if (ops[k].type !== 'ctx') {
          hasChange = true;
          const lo = Math.max(0, k - 3);
          const hi = Math.min(ops.length - 1, k + 3);
          for (let z = lo; z <= hi; z++) keepMask[z] = 1;
        }
      }
      if (!hasChange) keepMask.fill(1);

      let curLine = start || 1;
      let oi = 0;
      while (oi < ops.length) {
        if (!keepMask[oi]) {
          const skipStartLine = curLine;
          let skipped = 0;
          while (oi < ops.length && !keepMask[oi]) {
            if (ops[oi].type !== 'del') curLine++;
            skipped++;
            oi++;
          }
          if (start && totalFileLines > 0) {
            appendFoldBar(skipStartLine, curLine - 1);
          } else if (skipped > 0) {
            const tr = document.createElement('tr');
            tr.className = 'rv-fold-row';
            tr.innerHTML = `<td colspan="2"><div class="rv-fold-inner"><span>+${skipped} more lines</span></div></td>`;
            tbody.appendChild(tr);
          }
          continue;
        }
        if (ops[oi].type === 'ctx') {
          appendCodeRow('ctx', start ? curLine : '', escHtml(ops[oi].text), ops[oi].text);
          curLine++;
          oi++;
        } else {
          // Gather contiguous del + add block for paired word-level diff
          const dels = [];
          const adds = [];
          while (oi < ops.length && ops[oi].type === 'del') dels.push(ops[oi++]);
          while (oi < ops.length && ops[oi].type === 'add') adds.push(ops[oi++]);
          const pairCount = Math.min(dels.length, adds.length);
          const delHtmls = dels.map((d) => escHtml(d.text));
          const addHtmls = adds.map((a) => escHtml(a.text));
          for (let k = 0; k < pairCount; k++) {
            const pair = renderInlineWordDiffPair(dels[k].text, adds[k].text);
            delHtmls[k] = pair.oldHtml;
            addHtmls[k] = pair.newHtml;
          }
          dels.forEach((d, k) => appendCodeRow('del', start ? curLine + k : '', delHtmls[k], d.text));
          adds.forEach((a, k) => appendCodeRow('add', start ? curLine + k : '', addHtmls[k], a.text));
          curLine += adds.length;
        }
      }
      if (start) {
        prevRenderedEnd = curLine - 1;
      }
    });

    // Trailing fold bar if live file has more lines after last hunk
    if (totalFileLines > 0 && prevRenderedEnd > 0 && prevRenderedEnd < totalFileLines) {
      const postEnd = Math.min(totalFileLines, prevRenderedEnd + 2);
      for (let ln = prevRenderedEnd + 1; ln <= postEnd; ln++) {
        appendCodeRow('ctx', ln, escHtml(fileLines[ln - 1] || ''));
      }
      if (postEnd < totalFileLines) {
        appendFoldBar(postEnd + 1, totalFileLines);
      }
    }
  }

  async function openReviewDrawer(data, focusFilePath = '') {
    if (!data || !Array.isArray(data.files) || !data.files.length) return;
    state.reviewData = { ...data, convId: data.convId || state.activeConvId };
    state.reviewAnchor = null;
    setReviewDrawerVisible(true);
    updateReviewCommentBar();
    await renderReviewDrawer(focusFilePath);
  }

  async function openLiveGitDiffReview(cwd, opts = {}) {
    try {
      const qs = cwd
        ? `cwd=${encodeURIComponent(cwd)}`
        : `conv_id=${encodeURIComponent(opts.convId || state.activeConvId)}`;
      const res = await api(`/api/worktrees/diff?${qs}`);
      if (!res.files || !res.files.length) {
        toast(`当前工作区 (${res.branch || 'git'}) 暂无未提交改动或相对基线差异`);
        return;
      }
      await openReviewDrawer({
        files: res.files,
        totalAdded: res.totalAdded || 0,
        totalRemoved: res.totalRemoved || 0,
        turnPrompt: `Git Diff · ${res.repo_name} (${res.branch}${res.diff_mode && res.diff_mode.startsWith('branch:') ? ` vs ${res.base_branch}` : ' · 工作区变更'})`,
        convId: opts.convId || state.activeConvId,
      });
    } catch (e) {
      toast(`读取 Git Diff 失败：${e.message}`);
    }
  }

  async function renderReviewDrawer(focusFilePath = '') {
    const data = state.reviewData;
    const body = $('rv-body');
    if (!data || !body) return;

    const statsEl = $('rv-hdr-stats');
    if (statsEl) {
      const fCnt = data.files.length;
      statsEl.innerHTML = [
        `<span>${fCnt} ${fCnt === 1 ? 'file' : 'files'}</span>`,
        data.totalAdded > 0 ? `<span class="tdc-add">+${data.totalAdded}</span>` : '',
        data.totalRemoved > 0 ? `<span class="tdc-del">-${data.totalRemoved}</span>` : '',
      ].filter(Boolean).join('');
    }

    const turnBar = $('rv-turn-bar');
    const turnText = $('rv-turn-text');
    if (turnBar && turnText) {
      const pTxt = String(data.turnPrompt || '').trim();
      if (pTxt) {
        turnText.textContent = pTxt;
        turnText.title = pTxt;
        turnBar.classList.remove('hidden');
      } else {
        turnBar.classList.add('hidden');
      }
    }

    body.innerHTML = '';
    const cardRefs = new Map();

    data.files.forEach((f) => {
      const card = document.createElement('div');
      card.className = 'rv-file-card';
      card.dataset.filePath = f.path;

      const fStats = [
        f.added > 0 ? `<span class="tdc-add">+${f.added}</span>` : '',
        f.removed > 0 ? `<span class="tdc-del">-${f.removed}</span>` : '',
      ].filter(Boolean).join('');

      const hdr = document.createElement('div');
      hdr.className = 'rv-file-hdr';
      hdr.innerHTML = `
        <span class="tdc-file-ico">${getFileIconHtml(f.name)}</span>
        <span class="rv-file-title">${escHtml(f.name)}</span>
        <span class="rv-file-sub" title="${escHtml(f.dir)}">${escHtml(f.shortDir)}</span>
        <span class="tdc-file-stats">${fStats}</span>
        <button type="button" class="rv-open-src-btn" title="在右侧代码视图打开完整文件">源码 ↗</button>
        <span class="rv-file-chev" aria-hidden="true">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>
        </span>
      `;
      hdr.addEventListener('click', (e) => {
        if (e.target.closest('.rv-open-src-btn')) return;
        card.classList.toggle('is-collapsed');
      });
      hdr.querySelector('.rv-open-src-btn').addEventListener('click', (e) => {
        e.stopPropagation();
        const firstLine = f.anchoredFirstLine || (f.hunks[0] && f.hunks[0].lineHint) || 0;
        openPreviewDrawer({
          id: `file:${f.path}`,
          kind: 'code',
          title: f.name,
          subtitle: shortPath(f.path),
          filePath: f.path,
          url: toLocalRawUrl(f.path),
          lineStart: firstLine,
          lineEnd: 0,
          keepTree: true,
        });
      });

      const scroll = document.createElement('div');
      scroll.className = 'rv-diff-scroll';
      const table = document.createElement('table');
      table.className = 'rv-diff-table';
      const tbody = document.createElement('tbody');
      table.appendChild(tbody);
      scroll.appendChild(table);

      // Immediate zero-latency render from hunk ops
      renderDiffOpsIntoTbody(tbody, f, null);

      card.appendChild(hdr);
      card.appendChild(scroll);
      body.appendChild(card);
      cardRefs.set(f.path, { card, tbody, file: f });
    });

    if (focusFilePath && cardRefs.has(focusFilePath)) {
      const targetCard = cardRefs.get(focusFilePath).card;
      requestAnimationFrame(() => targetCard.scrollIntoView({ behavior: 'smooth', block: 'start' }));
    }

    // Asynchronously fetch live file content to anchor real line numbers & expandable context folds
    const renderSnapshot = state.reviewData;
    await Promise.all(
      data.files.map(async (f) => {
        if (f.isNew) return;
        try {
          const res = await api(`/api/local-file?path=${encodeURIComponent(f.path)}`);
          if (state.reviewData !== renderSnapshot) return;
          if (res && typeof res.content === 'string') {
            const fileLines = res.content.replace(/\r\n/g, '\n').split('\n');
            const ref = cardRefs.get(f.path);
            if (ref) renderDiffOpsIntoTbody(ref.tbody, f, fileLines);
          }
        } catch {
          // Keep hunk-only diff if file was moved/deleted or outside allowed roots
        }
      })
    );
  }

  $('btn-close-review-drawer')?.addEventListener('click', () => setReviewDrawerVisible(false));
  $('btn-rv-expand')?.addEventListener('click', () => {
    state.reviewWide = !state.reviewWide;
    setReviewDrawerVisible(true);
  });
  $('btn-rv-clear-comments')?.addEventListener('click', () => {
    state.reviewComments = [];
    document.querySelectorAll('.rv-comment-card-row').forEach((el) => el.remove());
    updateReviewCommentBar();
  });
  $('btn-rv-send-comments')?.addEventListener('click', () => {
    sendReviewCommentsToAgent((state.reviewComments || []).slice());
  });
  $('active-branch-pill')?.addEventListener('click', () => openPanel('worktrees'));
  $('btn-header-git-diff')?.addEventListener('click', () => {
    const conv = getActiveConv();
    if (conv && conv.cwd) openLiveGitDiffReview(conv.cwd, { convId: conv.id });
  });

  function setReportDrawerVisible(visible) {
    const drawer = $('report-drawer');
    const resizer = $('panel-resizer');
    if (!drawer) return;
    if (visible) {
      const isSwap = anyRightDrawerOpen('report');
      state.reportDrawerOpen = true;
      closeOtherRightDrawers('report', isSwap);
      showDrawerEl(drawer, Math.max(420, state.panelWidth), isSwap);
      resizer?.classList.remove('is-closed');
    } else {
      state.reportDrawerOpen = false;
      drawer.classList.remove('is-swap-in');
      drawer.classList.add('is-closed');
      if (!anyRightDrawerOpen()) resizer?.classList.add('is-closed');
    }
    updateTopbarReportButton();
  }

  function openReportDrawer({ items = null, activeId = '', fallbackItem = null } = {}) {
    let list = Array.isArray(items) && items.length ? [...items] : [...(state.dotRecentDone || [])];
    if (fallbackItem && !list.some((x) => x.id === fallbackItem.id)) {
      list.unshift(fallbackItem);
    }
    if (!list.length) {
      toast('当前暂无可精读的任务报告');
      return;
    }
    state.reportDrawerItems = list;
    state.reportDrawerActiveId = activeId || list[0].id;
    markDoneTaskSeen(state.reportDrawerActiveId);
    setReportDrawerVisible(true);
    renderReportDrawer();
  }

  function renderReportDrawer() {
    const tabsEl = $('report-drawer-tabs');
    const bodyEl = $('report-drawer-body');
    const footEl = $('report-drawer-footer');
    if (!tabsEl || !bodyEl || !footEl) return;
    const items = state.reportDrawerItems.length ? state.reportDrawerItems : (state.dotRecentDone || []);
    if (!items.length) {
      tabsEl.innerHTML = '';
      bodyEl.innerHTML = '<div style="padding:28px 10px;text-align:center;color:var(--text-muted);font-size:13px;">暂无已完成任务报告</div>';
      footEl.innerHTML = '';
      return;
    }
    let active = items.find((x) => x.id === state.reportDrawerActiveId) || items[0];
    state.reportDrawerActiveId = active.id;

    tabsEl.innerHTML = '';
    items.forEach((it) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'report-tab' + (it.id === active.id ? ' active' : '');
      b.title = it.title || '';
      const unseen = !state.seenDoneTaskIds.has(String(it.id));
      b.innerHTML = `${unseen ? '<span class="dot-tray-unread-dot"></span>' : ''}<span>${escHtml(it.emoji || '✨')}</span><span class="report-tab-txt">${escHtml(it.title || '任务')}</span>`;
      b.onclick = () => {
        state.reportDrawerActiveId = it.id;
        markDoneTaskSeen(it.id);
        renderReportDrawer();
      };
      tabsEl.appendChild(b);
    });

    bodyEl.innerHTML = '';
    if (active.trigger_preview) {
      const anchor = document.createElement('button');
      anchor.type = 'button';
      anchor.className = 'dot-reply-anchor';
      anchor.style.marginBottom = '10px';
      anchor.innerHTML = `${ICONS.reply}<span class="dot-reply-anchor-txt">${escHtml(_tf('msg.reply_to', { q: active.trigger_preview }, `针对你的提问：「${active.trigger_preview}」`))}</span>`;
      anchor.onclick = () => {
        if (active.trigger_msg_id) scrollToMessageById(active.trigger_msg_id);
      };
      bodyEl.appendChild(anchor);
    }

    const prof = state.cliProfiles[active.cli_type] || { short: active.cli_type || 'Agy' };
    const metaRow = document.createElement('div');
    metaRow.className = 'report-meta-row';
    metaRow.innerHTML = `
      <span class="report-meta-chip">${cliLogoHtml(active.cli_type)}<span>${escHtml(prof.short)}</span></span>
      ${active.elapsed ? `<span class="report-meta-chip">耗时 ${escHtml(formatDuration(active.elapsed))}</span>` : ''}
      ${active.tool_count ? `<span class="report-meta-chip">${active.tool_count} tools</span>` : ''}
      ${active.created_at ? `<span class="report-meta-chip">${escHtml(formatDotDividerTime(active.created_at))}</span>` : ''}
      <span class="dot-rc-status${active.ok === false ? ' is-error' : ''}">${active.ok === false ? '异常' : '已完成'}</span>
    `;
    bodyEl.appendChild(metaRow);

    const md = document.createElement('div');
    md.className = 'md-body';
    md.innerHTML = renderMarkdown(active.full_text || active.tldr || '');
    wrapMarkdownTables(md);
    bodyEl.appendChild(md);
    bodyEl.scrollTop = 0;

    footEl.innerHTML = `
      <button type="button" class="dot-rc-btn primary btn-rd-ask">针对此报告追问</button>
      <button type="button" class="dot-rc-btn btn-rd-copy">${ICONS.copy}<span>复制全文</span></button>
      ${active.msg_id ? '<button type="button" class="dot-rc-btn btn-rd-locate">定位到对话</button>' : ''}
      ${active.linked_conv_id ? '<button type="button" class="dot-rc-btn btn-rd-sess">进入原 Session ↗</button>' : ''}
    `;
    footEl.querySelector('.btn-rd-ask').onclick = () => {
      setDotReplyTo(active.msg_id || '', `[${active.title}] ${active.tldr || ''}`);
    };
    footEl.querySelector('.btn-rd-copy').onclick = async () => {
      await copyText(active.full_text || '');
      toast('已复制完整报告内容');
    };
    const locBtn = footEl.querySelector('.btn-rd-locate');
    if (locBtn) locBtn.onclick = () => scrollToMessageById(active.msg_id);
    const sessBtn = footEl.querySelector('.btn-rd-sess');
    if (sessBtn) {
      sessBtn.onclick = () => {
        setReportDrawerVisible(false);
        selectConversation(active.linked_conv_id, { revealInSidebar: true });
      };
    }
  }

  let dotTrayTickTimer = null;

  function tickDotTrayElapsedInPlace() {
    const jobs = state.dotBgJobs || [];
    if (!jobs.length) return;
    const nowSec = Date.now() / 1000;
    const prevEl = $('dot-jobs-preview');
    const latest = jobs[jobs.length - 1];
    if (prevEl && latest) {
      const elapsedSec = Math.max(0, Math.round(nowSec - (latest.started_at || nowSec)));
      prevEl.textContent = `· ${latest.title || latest.latest_activity || '处理中...'}（${formatDuration(elapsedSec)}）`;
    }
    const pop = $('dot-jobs-popover');
    if (pop && !pop.classList.contains('hidden')) {
      pop.querySelectorAll('.dot-tray-elapsed[data-start]').forEach((el) => {
        const st = Number(el.dataset.start || 0);
        if (st > 0) {
          el.textContent = formatDuration(Math.max(0, Math.round(nowSec - st)));
        }
      });
    }
  }

  function ensureDotTrayTicker() {
    const needTick = Boolean(state.activeConvId === state.mainConvId && (state.dotBgJobs || []).length > 0);
    if (needTick && !dotTrayTickTimer) {
      dotTrayTickTimer = setInterval(() => {
        if (state.activeConvId !== state.mainConvId || !(state.dotBgJobs || []).length) {
          clearInterval(dotTrayTickTimer);
          dotTrayTickTimer = null;
          return;
        }
        tickDotTrayElapsedInPlace();
      }, 1000);
    } else if (!needTick && dotTrayTickTimer) {
      clearInterval(dotTrayTickTimer);
      dotTrayTickTimer = null;
    }
  }

  let _dotTrayAnimating = false;

  function closeDotJobsPopoverAnimated() {
    const pop = $('dot-jobs-popover');
    const tray = $('dot-jobs-tray');
    const bar = $('dot-jobs-bar');
    if (!state.dotJobsTrayOpen || !pop || pop.classList.contains('hidden')) {
      state.dotJobsTrayOpen = false;
      renderDotJobsTray();
      return;
    }
    if (_dotTrayAnimating) return;
    _dotTrayAnimating = true;
    tray?.classList.remove('is-open');
    bar?.setAttribute('aria-expanded', 'false');
    const lblEl = $('dot-jobs-toggle-label');
    if (lblEl) lblEl.textContent = _t('inbox.label', '收件箱');
    pop.classList.add('is-closing');
    setTimeout(() => {
      pop.classList.remove('is-closing');
      state.dotJobsTrayOpen = false;
      _dotTrayAnimating = false;
      renderDotJobsTray();
    }, 190);
  }

  function animateDismissDotTray(commitFn) {
    const tray = $('dot-jobs-tray');
    const pop = $('dot-jobs-popover');
    if (!tray || _dotTrayAnimating) {
      commitFn();
      return;
    }
    _dotTrayAnimating = true;

    // 1. Stagger-sweep unread cards cleanly to the right
    const unseenCards = pop ? Array.from(pop.querySelectorAll('.dot-tray-item.is-unseen')) : [];
    unseenCards.slice(0, 6).forEach((el, idx) => {
      setTimeout(() => el.classList.add('is-clearing-read'), idx * 22);
    });

    // 2. Glide popover down & fade out
    const popDelay = unseenCards.length ? Math.min(130, 50 + unseenCards.length * 18) : 0;
    setTimeout(() => {
      if (pop && !pop.classList.contains('hidden')) {
        pop.classList.add('is-closing');
      }
      tray.classList.remove('is-open');
    }, popDelay);

    // 3. Smoothly collapse the tray bar height & margin so composer stays calm
    setTimeout(() => {
      tray.style.maxHeight = `${tray.offsetHeight}px`;
      void tray.offsetHeight;
      tray.classList.add('is-dismissing');
    }, popDelay + 90);

    // 4. Commit state and reset inline styles
    setTimeout(() => {
      pop?.classList.remove('is-closing');
      tray.classList.remove('is-dismissing');
      tray.style.maxHeight = '';
      state.dotJobsTrayOpen = false;
      _dotTrayAnimating = false;
      commitFn();
    }, popDelay + 340);
  }

  function animateMarkSingleDoneSeen(taskId, rowEl, btnEl) {
    if (_dotTrayAnimating) return;
    if (btnEl) {
      btnEl.disabled = true;
      btnEl.textContent = '✓ 已读';
      btnEl.classList.add('is-read-done');
    }
    const jobs = state.dotBgJobs || [];
    const remainingUnseen = (state.dotRecentDone || []).filter(
      (it) => String(it.id) !== String(taskId) && !state.seenDoneTaskIds.has(String(it.id))
    ).length;

    if (jobs.length === 0 && remainingUnseen === 0) {
      animateDismissDotTray(() => markDoneTaskSeen(taskId));
      return;
    }

    if (!rowEl) {
      markDoneTaskSeen(taskId);
      return;
    }
    _dotTrayAnimating = true;
    rowEl.style.maxHeight = `${rowEl.offsetHeight}px`;
    void rowEl.offsetHeight;
    setTimeout(() => {
      rowEl.classList.add('is-marking-read');
    }, 55);
    setTimeout(() => {
      _dotTrayAnimating = false;
      markDoneTaskSeen(taskId);
    }, 300);
  }

  function animateMarkAllDoneSeen(btnEl) {
    if (_dotTrayAnimating) return;
    if (btnEl) {
      btnEl.disabled = true;
      btnEl.textContent = '✓ 已全部已读';
      btnEl.classList.add('is-read-done');
    }
    const jobs = state.dotBgJobs || [];
    if (jobs.length === 0) {
      animateDismissDotTray(() => markAllDoneTasksSeen());
      return;
    }
    const pop = $('dot-jobs-popover');
    const unseenCards = pop ? Array.from(pop.querySelectorAll('.dot-tray-item.is-unseen')) : [];
    if (!unseenCards.length) {
      markAllDoneTasksSeen();
      return;
    }
    _dotTrayAnimating = true;
    unseenCards.slice(0, 6).forEach((el, idx) => {
      setTimeout(() => el.classList.add('is-clearing-read'), idx * 20);
    });
    setTimeout(() => {
      _dotTrayAnimating = false;
      markAllDoneTasksSeen();
    }, 240);
  }

  function renderDotJobsTray() {
    if (_dotTrayAnimating) return;
    const tray = $('dot-jobs-tray');
    const pop = $('dot-jobs-popover');
    const bar = $('dot-jobs-bar');
    if (!tray || !pop || !bar) return;

    const conv = getActiveConv();
    const jobs = state.dotBgJobs || [];
    const recentDone = state.dotRecentDone || [];
    const unseenDone = recentDone.filter((it) => !state.seenDoneTaskIds.has(String(it.id)));
    const show = Boolean(conv && conv.is_main && (jobs.length > 0 || unseenDone.length > 0));
    const stream = $('chat-stream');
    const wasHidden = tray.classList.contains('hidden');
    const wasNearBottom = Boolean(stream && isChatStreamNearBottom(stream, 110));
    tray.classList.toggle('hidden', !show);
    updateTopbarReportButton();
    if (show && wasHidden && wasNearBottom && stream) {
      // Tray just appeared above the composer (shrinking #chat-stream height):
      // keep the latest reply / thinking indicator completely clear above the tray & feather veil!
      requestAnimationFrame(() => {
        if (!stream) return;
        stream.scrollTop = stream.scrollHeight;
        _lastChatScrollTop = stream.scrollTop;
        updateScrollBottomBtn({ clearUnread: true });
      });
    }
    if (!show) {
      state.dotJobsTrayOpen = false;
      tray.classList.remove('is-open');
      pop.classList.add('hidden');
      bar.setAttribute('aria-expanded', 'false');
      ensureDotTrayTicker();
      return;
    }

    const pulseEl = bar.querySelector('.dot-tray-pulse');
    const emojisEl = $('dot-jobs-emojis');
    const countEl = $('dot-jobs-count');
    const prevEl = $('dot-jobs-preview');
    const lblEl = $('dot-jobs-toggle-label');

    if (pulseEl) pulseEl.classList.toggle('is-done-only', jobs.length === 0);

    if (emojisEl) {
      const src = jobs.length ? jobs : unseenDone;
      emojisEl.textContent = src.slice(0, 4).map((j) => j.emoji || '✨').join('');
    }
    if (countEl) {
      if (jobs.length > 0 && unseenDone.length > 0) {
        countEl.textContent = _tf('inbox.running_and_done', { running: jobs.length, done: unseenDone.length }, `${jobs.length} 个运行中 · ${unseenDone.length} 个已完成待看`);
      } else if (jobs.length > 0) {
        countEl.textContent = _tf('inbox.running_only', { running: jobs.length }, `${jobs.length} 个任务运行中`);
      } else {
        countEl.textContent = _tf('inbox.done_only', { done: unseenDone.length }, `${unseenDone.length} 个后台任务已完成待看`);
      }
    }
    if (prevEl) {
      if (jobs.length > 0) {
        const latest = jobs[jobs.length - 1];
        const elapsedSec = Math.max(0, Math.round(Date.now() / 1000 - (latest.started_at || Date.now() / 1000)));
        prevEl.textContent = `· ${latest.title || latest.latest_activity || '处理中...'}（${formatDuration(elapsedSec)}）`;
        prevEl.title = `${latest.title} — ${latest.latest_activity || ''}`;
      } else if (unseenDone.length > 0) {
        prevEl.textContent = `· ${unseenDone[0].title}${unseenDone.length > 1 ? ` 等 ${unseenDone.length} 项` : ''}`;
        prevEl.title = unseenDone.map((x) => x.title).join(' / ');
      } else {
        prevEl.textContent = '';
      }
    }

    const isOpen = Boolean(state.dotJobsTrayOpen);
    tray.classList.toggle('is-open', isOpen);
    pop.classList.toggle('hidden', !isOpen);
    bar.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    if (lblEl) lblEl.textContent = isOpen ? _t('inbox.collapse', '收起') : _t('inbox.label', '收件箱');

    if (isOpen) {
      // Preserve user's scroll position inside the inbox popover across live WS updates!
      const prevListScrollTop = pop.querySelector('.dot-tray-pop-list')?.scrollTop || 0;
      pop.innerHTML = '';
      const hdr = document.createElement('div');
      hdr.className = 'dot-tray-pop-hdr';
      hdr.innerHTML = `
        <span>${escHtml(_tf('inbox.header', { running: jobs.length, done: unseenDone.length }, `后台任务收件箱（运行 ${jobs.length} · 待看 ${unseenDone.length}）`))}</span>
        <span class="dot-tray-sec-acts">
          ${recentDone.length >= 2 ? '<button type="button" class="dot-tray-mini-btn btn-tray-digest">📑 Tabs</button>' : ''}
          ${recentDone.length >= 1 ? `<button type="button" class="dot-tray-mini-btn btn-tray-open-all">${escHtml(_t('card.digest_read_all', '精读全部 ↗'))}</button>` : ''}
          ${unseenDone.length >= 1 ? `<button type="button" class="dot-tray-mini-btn btn-tray-seen-all">${escHtml(_t('inbox.mark_all_read', '全部已读'))}</button>` : ''}
        </span>
      `;
      hdr.querySelector('.btn-tray-digest')?.addEventListener('click', (e) => {
        e.stopPropagation();
        createBatchDigestCard();
      });
      hdr.querySelector('.btn-tray-open-all')?.addEventListener('click', (e) => {
        e.stopPropagation();
        state.dotJobsTrayOpen = false;
        renderDotJobsTray();
        openReportDrawer({ items: recentDone, activeId: (unseenDone[0] || recentDone[0]).id });
      });
      hdr.querySelector('.btn-tray-seen-all')?.addEventListener('click', (e) => {
        e.stopPropagation();
        animateMarkAllDoneSeen(e.currentTarget);
      });
      pop.appendChild(hdr);

      const list = document.createElement('div');
      list.className = 'dot-tray-pop-list';

      if (jobs.length > 0) {
        const sh = document.createElement('div');
        sh.className = 'dot-tray-sec-hdr';
        sh.innerHTML = `<span>正在运行（${jobs.length}）</span><span style="font-weight:400;color:var(--text-dim);">不占用主对话区</span>`;
        list.appendChild(sh);

        jobs.forEach((j) => {
          const item = document.createElement('div');
          item.className = 'dot-tray-item';
          const prof = state.cliProfiles[j.cli_type] || { short: j.cli_type };
          const elapsedSec = Math.max(0, Math.round(Date.now() / 1000 - (j.started_at || Date.now() / 1000)));
          const kindLabel = j.is_bg_job ? '后台快查' : '独立 Session';
          item.innerHTML = `
            <div class="dot-tray-item-top">
              <div class="dot-tray-item-title">
                <span>${escHtml(j.emoji || '✨')}</span>
                ${cliLogoHtml(j.cli_type)}
                <span class="dot-tray-item-title-txt" title="${escHtml(j.title)}">${escHtml(j.title)}</span>
                <span class="dot-tray-kind-tag">${kindLabel}</span>
              </div>
              <span class="dot-tray-item-meta">${escHtml(prof.short)} · <span class="dot-tray-elapsed" data-start="${j.started_at || ''}">${formatDuration(elapsedSec)}</span>${j.tool_count ? ` · ${j.tool_count} tools` : ''}</span>
            </div>
            <div class="dot-tray-item-step">${escHtml(j.latest_activity || '正在后台执行中...')}</div>
            <div class="dot-tray-item-foot">
              <span style="font-size:11px;color:var(--text-dim);">${j.trigger_preview ? `↩ ${escHtml(j.trigger_preview.slice(0, 32))}` : '你可以随时继续在主对话聊别的'}</span>
              <span class="dot-tray-item-acts">
                ${j.is_bg_job
                  ? '<button type="button" class="dot-tray-open-btn dot-tray-promote-btn" title="将该隐形后台任务提升为正式可见 Session，立即进去查看完整工具调用与思考过程">↗ 转成可见 Session 查看</button>'
                  : '<button type="button" class="dot-tray-open-btn dot-tray-enter-btn" title="跳转到该独立 Session 查看实时详情">进入会话 ↗</button>'}
                <button type="button" class="dot-job-cancel-btn">取消任务</button>
              </span>
            </div>
          `;
          const promoteBtn = item.querySelector('.dot-tray-promote-btn');
          if (promoteBtn) {
            promoteBtn.onclick = async (e) => {
              e.stopPropagation();
              promoteBtn.disabled = true;
              promoteBtn.textContent = '正在转换...';
              try {
                const res = await api(`/api/dot/jobs/${encodeURIComponent(j.id)}/promote`, { method: 'POST' });
                if (res && res.conversation) {
                  if (!state.conversations.some((c) => c.id === res.conversation.id)) {
                    state.conversations.unshift(res.conversation);
                  }
                  state.dotJobsTrayOpen = false;
                  renderDotJobsTray();
                  toast(`已将「${res.conversation.title}」转为可见 Session`);
                  await selectConversation(res.conversation.id, { revealInSidebar: true });
                }
              } catch (err) {
                promoteBtn.disabled = false;
                promoteBtn.textContent = '↗ 转成可见 Session 查看';
                toast(`转换失败：${err.message}`);
              }
            };
          }
          const enterBtn = item.querySelector('.dot-tray-enter-btn');
          if (enterBtn) {
            enterBtn.onclick = (e) => {
              e.stopPropagation();
              state.dotJobsTrayOpen = false;
              renderDotJobsTray();
              selectConversation(j.id, { revealInSidebar: true });
            };
          }
          item.querySelector('.dot-job-cancel-btn').onclick = async (e) => {
            e.stopPropagation();
            await api(`/api/dot/jobs/${encodeURIComponent(j.id)}/cancel`, { method: 'POST' });
            state.expandedDotJobs.delete(j.id);
            toast('已取消该后台任务');
          };
          list.appendChild(item);
        });
      }

      const seenDone = recentDone.filter((d) => state.seenDoneTaskIds.has(String(d.id)));
      const buildDoneCard = (d, isUnseen) => {
        const row = document.createElement('div');
        row.className = 'dot-tray-item ' + (isUnseen ? 'is-unseen' : 'is-seen');
        row.innerHTML = `
          <div class="dot-tray-item-top">
            <div class="dot-tray-item-title">
              ${isUnseen ? '<span class="dot-tray-unread-dot" title="待看"></span>' : ''}
              <span>${escHtml(d.emoji || '✨')}</span>
              <span class="dot-tray-item-title-txt" title="${escHtml(d.title)}">${escHtml(d.title)}</span>
              ${isUnseen ? '<span class="dot-tray-unseen-pill">待看</span>' : ''}
            </div>
            <span class="dot-tray-item-meta">${d.elapsed ? formatDuration(d.elapsed) : formatRelTime(d.created_at)}</span>
          </div>
          <div class="dot-tray-item-step">${escHtml((d.tldr || d.full_text || '').replace(/\s+/g, ' ').slice(0, 110))}</div>
          <div class="dot-tray-item-foot">
            <span style="font-size:11px;color:var(--text-dim);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${d.trigger_preview ? `↩ ${escHtml(d.trigger_preview.slice(0, 36))}` : ''}</span>
            <span class="dot-tray-item-acts">
              ${isUnseen ? '<button type="button" class="dot-tray-mini-btn btn-td-seen" title="标为已看">已读</button>' : ''}
              <button type="button" class="dot-tray-open-btn btn-td-read">精读 ↗</button>
              ${d.linked_conv_id ? '<button type="button" class="dot-tray-mini-btn btn-td-session" title="跳转到对应子 Session">进入会话 ↗</button>' : ''}
              ${d.msg_id ? '<button type="button" class="dot-tray-mini-btn btn-td-loc">定位</button>' : ''}
            </span>
          </div>
        `;
        row.querySelector('.btn-td-seen')?.addEventListener('click', (e) => {
          e.stopPropagation();
          animateMarkSingleDoneSeen(d.id, row, e.currentTarget);
        });
        row.querySelector('.btn-td-read').onclick = (e) => {
          e.stopPropagation();
          state.dotJobsTrayOpen = false;
          renderDotJobsTray();
          openReportDrawer({ items: recentDone, activeId: d.id });
        };
        row.querySelector('.btn-td-session')?.addEventListener('click', (e) => {
          e.stopPropagation();
          state.dotJobsTrayOpen = false;
          markDoneTaskSeen(d.id);
          renderDotJobsTray();
          selectConversation(d.linked_conv_id, { revealInSidebar: true });
        });
        row.querySelector('.btn-td-loc')?.addEventListener('click', (e) => {
          e.stopPropagation();
          state.dotJobsTrayOpen = false;
          markDoneTaskSeen(d.id);
          renderDotJobsTray();
          scrollToMessageById(d.msg_id);
        });
        return row;
      };

      if (unseenDone.length > 0) {
        const shUnseen = document.createElement('div');
        shUnseen.className = 'dot-tray-sec-hdr is-unseen-hdr';
        shUnseen.innerHTML = `<span class="dot-tray-sec-title"><span class="dot-tray-unread-dot"></span>待看（${unseenDone.length}）</span><span style="font-weight:400;color:var(--text-dim);">点精读或定位后自动归入已看</span>`;
        list.appendChild(shUnseen);
        unseenDone.forEach((d) => list.appendChild(buildDoneCard(d, true)));
      }

      if (seenDone.length > 0) {
        const shSeen = document.createElement('div');
        shSeen.className = 'dot-tray-sec-hdr';
        shSeen.innerHTML = `<span>已看（${seenDone.length}）</span>`;
        list.appendChild(shSeen);
        seenDone.forEach((d) => list.appendChild(buildDoneCard(d, false)));
      }
      pop.appendChild(list);
      if (prevListScrollTop > 0) {
        list.scrollTop = prevListScrollTop;
      }
    }

    ensureDotTrayTicker();
  }

  function renderDotWorkingStack(container) {
    const prev = container.querySelector('#dot-working-stack');
    if (prev) prev.remove();
    const jobs = state.dotBgJobs || [];
    pruneExpandedDotJobs(jobs);
    // Keep Main Agent chat stream 100% uncluttered: running background tasks now live in the docked #dot-jobs-tray above the composer!
    renderDotJobsTray();
    const showFd = Boolean(state.frontdeskBusy);
    if (!showFd) return;

    const stack = document.createElement('div');
    stack.className = 'dot-working-stack';
    stack.id = 'dot-working-stack';

    const fdPill = document.createElement('div');
    fdPill.className = 'dot-emoji-pill dot-typing-pill' + (state.animatingIndicators.has('__fd__') ? ' dot-pill-pop-in' : '');
    fdPill.title = 'Miko 正在输入...';
    fdPill.innerHTML = '<span class="dot-typing-dots"><i></i><i></i><i></i></span>';
    stack.appendChild(fdPill);

    container.appendChild(stack);
  }

  function syncDotWorkingStack(scrollBottom = false, smoothScroll = false) {
    const conv = getActiveConv();
    if (!conv || !conv.is_main) return;
    const container = $('messages-container');
    if (!container) return;
    const stream = $('chat-stream');
    // Measure sticky-bottom state BEFORE inserting the typing indicator, otherwise appending
    // the ~52px indicator increases scrollHeight and tricks isChatStreamNearBottom into false!
    const hadStack = Boolean(container.querySelector('#dot-working-stack'));
    const wasNearBottom = Boolean(stream && isChatStreamNearBottom(stream, 140));
    renderDotWorkingStack(container);
    const hasStackNow = Boolean(container.querySelector('#dot-working-stack'));
    const shouldStick = Boolean(stream && ((scrollBottom && wasNearBottom) || (!hadStack && hasStackNow && wasNearBottom)));
    if (shouldStick) {
      stream.scrollTop = stream.scrollHeight;
      _lastChatScrollTop = stream.scrollTop;
      requestAnimationFrame(() => {
        if (!stream) return;
        stream.scrollTop = stream.scrollHeight;
        _lastChatScrollTop = stream.scrollTop;
        updateScrollBottomBtn({ clearUnread: true });
      });
    }
  }

  // ===== EPHEMERAL SIDE CHAT PANE (Bound strictly to current parent session) =====
  function renderSideChatHeader() {
    const sc = state.sideChatConv;
    const parent = getActiveConv();
    const resumeBtn = $('btn-header-side-chat');
    if (resumeBtn) {
      const hasSide = Boolean(sc && parent && sc.parent_conv_id === parent.id);
      resumeBtn.classList.toggle('hidden', !hasSide);
      resumeBtn.classList.toggle('active', Boolean(hasSide && state.sideChatOpen));
    }
    if (!sc) return;
    const prof = state.cliProfiles[sc.cli_type] || { short: sc.cli_type, models: [] };
    const mObj = (prof.models || []).find((m) => m.id === sc.model_id);
    $('side-chat-cli-logo').innerHTML = cliLogoHtml(sc.cli_type);
    $('side-chat-sub').textContent = parent ? `附属于「${parent.title}」` : '附属于当前会话';
    $('side-chat-model-badge').textContent = `${prof.short || sc.cli_type} · ${mObj ? mObj.label : (sc.model_id || 'Default')}`;
    const running = sc.status === 'running' || sc.status === 'needs_approval';
    $('btn-side-stop').classList.toggle('hidden', !running);
  }

  function renderSideChatMessages(scrollBottom = true, forceScroll = false) {
    const container = $('side-chat-messages');
    const stream = $('side-chat-stream');
    const empty = $('side-chat-empty');
    if (!container) return;
    const prevTop = stream ? stream.scrollTop : 0;
    const wasNearBottom = isChatStreamNearBottom(stream, 80);
    const allMsgs = (state.sideChatMessages || []).map((m) => ({ ...m }));
    if (state.sideChatStreamingBlocks) {
      allMsgs.push({ id: '__side_streaming__', role: 'assistant', source: 'chat', blocks: state.sideChatStreamingBlocks, meta: {}, streaming: true });
    }
    if (empty) empty.classList.toggle('hidden', allMsgs.length > 0);
    renderMessageList(container, allMsgs, { isSide: true });
    if (stream) {
      if (forceScroll || (scrollBottom && wasNearBottom)) {
        stream.scrollTop = stream.scrollHeight;
      } else {
        stream.scrollTop = prevTop;
      }
    }
  }

  function setSideChatVisible(visible) {
    const pane = $('side-chat-pane');
    const resizer = $('panel-resizer');
    if (visible) {
      const isSwap = anyRightDrawerOpen('sideChat');
      state.sideChatOpen = true;
      closeOtherRightDrawers('sideChat', isSwap);
      showDrawerEl(pane, state.panelWidth, isSwap);
      resizer.classList.remove('is-closed');
    } else {
      state.sideChatOpen = false;
      pane.classList.remove('is-swap-in');
      pane.classList.add('is-closed');
      if (!anyRightDrawerOpen()) resizer.classList.add('is-closed');
    }
    renderSideChatHeader();
  }

  async function syncSideChatForParent(parentId) {
    if (state.sideChatParentId) {
      const prevSegs = captureEditorSegments($('side-prompt-input'));
      if (prevSegs.length) state.sideChatDrafts[state.sideChatParentId] = prevSegs;
      else delete state.sideChatDrafts[state.sideChatParentId];
    }
    state.sideChatParentId = parentId;
    state.sideChatConv = null;
    state.sideChatMessages = [];
    state.sideChatStreamingBlocks = null;
    restoreEditorSegments($('side-prompt-input'), state.sideChatDrafts[parentId] || []);

    if (!parentId || parentId === DRAFT_CONV_ID) {
      setSideChatVisible(false);
      return;
    }
    try {
      const data = await api(`/api/conversations/${parentId}/side-chat`);
      if (state.activeConvId !== parentId) return;
      if (data.conversation) {
        state.sideChatConv = data.conversation;
        const msgs = data.messages || [];
        const last = msgs[msgs.length - 1];
        if (last && last.streaming) {
          state.sideChatStreamingBlocks = last.blocks || [];
          state.sideChatMessages = msgs.slice(0, -1);
        } else {
          state.sideChatStreamingBlocks = null;
          state.sideChatMessages = msgs;
        }
        renderSideChatHeader();
        renderSideChatMessages(true);
      } else {
        setSideChatVisible(false);
      }
    } catch {
      setSideChatVisible(false);
    }
  }

  async function openSideChatForActive({ quoteText = '', reset = false } = {}) {
    const parentId = state.activeConvId;
    if (!parentId || parentId === DRAFT_CONV_ID) {
      toast('请先发送一条消息创建会话后再开启侧边聊天');
      return;
    }
    try {
      const data = await api(`/api/conversations/${parentId}/side-chat`, {
        method: 'POST',
        body: JSON.stringify({ reset }),
      });
      state.sideChatParentId = parentId;
      state.sideChatConv = data.conversation;
      const msgs = data.messages || [];
      const last = msgs[msgs.length - 1];
      if (last && last.streaming) {
        state.sideChatStreamingBlocks = last.blocks || [];
        state.sideChatMessages = msgs.slice(0, -1);
      } else {
        state.sideChatStreamingBlocks = null;
        state.sideChatMessages = msgs;
      }
      if (reset) {
        clearEditor($('side-prompt-input'));
        delete state.sideChatDrafts[parentId];
      }
      setSideChatVisible(true);
      renderSideChatHeader();
      renderSideChatMessages(true);
      if (quoteText) {
        requestAnimationFrame(() => insertQuoteIntoEditor($('side-prompt-input'), quoteText));
      } else {
        requestAnimationFrame(() => $('side-prompt-input')?.focus());
      }
    } catch (e) {
      toast(`打开侧边聊天失败：${e.message}`);
    }
  }

  async function sendSidePrompt() {
    const sc = state.sideChatConv;
    if (!sc) return;
    const editor = $('side-prompt-input');
    const text = serializeEditorPrompt(editor);
    if (!text) return;
    const prevSegs = captureEditorSegments(editor);
    clearEditor(editor);
    delete state.sideChatDrafts[sc.parent_conv_id];
    try {
      await api(`/api/conversations/${sc.id}/prompt`, {
        method: 'POST',
        body: JSON.stringify({ text, mode: 'queue' }),
      });
    } catch (e) {
      restoreEditorSegments(editor, prevSegs);
      toast(`发送失败：${e.message}`);
    }
  }

  // ===== TEXT SELECTION FLOATING POPOVER (添加到对话 | 在侧边聊天中提问) =====
  function hideSelectionPopover() {
    $('selection-popover')?.classList.add('hidden');
    state.selPopoverText = '';
  }

  function updateSelectionPopover() {
    const pop = $('selection-popover');
    if (!pop) return;
    const sel = window.getSelection();
    if (!sel || sel.isCollapsed || sel.rangeCount === 0) {
      hideSelectionPopover();
      return;
    }
    const text = sel.toString().trim();
    if (!text) {
      hideSelectionPopover();
      return;
    }
    const anchorEl = sel.anchorNode?.nodeType === Node.ELEMENT_NODE ? sel.anchorNode : sel.anchorNode?.parentElement;
    const focusEl = sel.focusNode?.nodeType === Node.ELEMENT_NODE ? sel.focusNode : sel.focusNode?.parentElement;
    if (!anchorEl || !focusEl) {
      hideSelectionPopover();
      return;
    }
    if (anchorEl.closest('.prompt-editor, input, textarea, button, .msg-footer, .selection-popover')) {
      hideSelectionPopover();
      return;
    }
    let source = null;
    if (anchorEl.closest('#messages-container') && focusEl.closest('#messages-container')) {
      source = 'main';
    } else if (anchorEl.closest('#side-chat-messages') && focusEl.closest('#side-chat-messages')) {
      source = 'side';
    } else {
      hideSelectionPopover();
      return;
    }

    const range = sel.getRangeAt(0);
    const rects = range.getClientRects();
    const rect = (rects && rects.length ? rects[0] : range.getBoundingClientRect());
    if (!rect || (rect.width === 0 && rect.height === 0)) {
      hideSelectionPopover();
      return;
    }

    state.selPopoverText = text;
    state.selPopoverSource = source;
    // Side chat can ONLY quote, NEVER spawn another nested side chat!
    const allowSideChat = source === 'main' && state.activeConvId && state.activeConvId !== DRAFT_CONV_ID;
    $('btn-sel-sidechat')?.classList.toggle('hidden', !allowSideChat);
    $('sel-pop-sep')?.classList.toggle('hidden', !allowSideChat);

    pop.classList.remove('hidden');
    const pw = pop.offsetWidth || (allowSideChat ? 236 : 104);
    const ph = pop.offsetHeight || 38;
    let left = rect.left + Math.min(rect.width / 2, 120) - pw / 2;
    left = Math.max(10, Math.min(left, window.innerWidth - pw - 10));
    let top = rect.top - ph - 10;
    if (top < 62) top = rect.bottom + 10;
    pop.style.left = `${Math.round(left)}px`;
    pop.style.top = `${Math.round(top)}px`;
  }

  function renderPermissions() {
    const stack = $('permission-stack');
    const perms = state.pendingPermissions.filter((p) => p.conv_id === state.activeConvId);
    stack.classList.toggle('hidden', perms.length === 0);
    stack.innerHTML = '';
    perms.forEach((p) => {
      const card = document.createElement('div');
      card.className = 'perm-card';
      card.innerHTML = `
        <div>
          <strong style="color:var(--amber);font-size:12.5px;">等待工具审批</strong>
          <div style="font-size:12px;color:var(--text);">${escHtml((p.tool_call && (p.tool_call.title || p.tool_call.name)) || 'Tool execution')}</div>
        </div>
        <div style="display:flex;gap:6px;">
          <button class="primary-btn small btn-allow">允许</button>
          <button class="secondary-btn small btn-auto">总是自动</button>
          <button class="secondary-btn small btn-deny" style="color:var(--red);">拒绝</button>
        </div>
      `;
      card.querySelector('.btn-allow').onclick = () => resolvePerm(p.id, 'allow');
      card.querySelector('.btn-auto').onclick = () => resolvePerm(p.id, 'auto');
      card.querySelector('.btn-deny').onclick = () => resolvePerm(p.id, 'deny');
      stack.appendChild(card);
    });
  }

  async function resolvePerm(permId, decision) {
    await api(`/api/permissions/${permId}`, { method: 'POST', body: JSON.stringify({ decision }) });
  }

  // ===== RIGHT PANEL RENDERERS =====
  function openPanel(name, opts = {}) {
    if (name === 'nodes') {
      openSettingsModal('nodes');
      return;
    }
    const panel = $('side-panel');
    const resizer = $('panel-resizer');
    if (!name) {
      state.activePanel = null;
      state.previewDrawerOpen = false;
      panel.classList.remove('is-swap-in');
      panel.classList.add('is-closed');
      if (!anyRightDrawerOpen()) resizer.classList.add('is-closed');
    } else {
      const wasPanelAlreadyOpen = Boolean(state.activePanel);
      const isSwap = !wasPanelAlreadyOpen && anyRightDrawerOpen('panel');
      state.activePanel = name;
      state.previewDrawerOpen = (name === 'files');
      closeOtherRightDrawers('panel', isSwap);
      const targetW = name === 'files' ? getTargetFilesPanelWidth() : state.panelWidth;
      if (!wasPanelAlreadyOpen) {
        showDrawerEl(panel, targetW, isSwap);
      } else {
        applyDrawerWidth(panel, targetW);
        panel.classList.remove('is-closed');
      }
      resizer.classList.remove('is-closed');
    }
    document.querySelectorAll('.panel-toggle-btn[data-panel], .editor-tab[data-panel]').forEach((b) => {
      b.classList.toggle('active', b.dataset.panel === name);
    });
    ['todo', 'worktrees', 'issues', 'fleet', 'radar', 'feishu', 'memory', 'files', 'terminal'].forEach((p) => {
      $(`panel-${p}`)?.classList.toggle('hidden', p !== name);
    });
    if (name === 'todo') renderTodos();
    if (name === 'worktrees') refreshWorktreesPanel();
    if (name === 'issues') renderIssuesPanel();
    if (name === 'fleet') renderFleetPanel();
    if (name === 'radar') renderRadarPanel();
    if (name === 'feishu') renderFeishuPanel();
    if (name === 'memory') renderMemoryPanel();
    if (name === 'files' && !opts.fromPreview) loadFilesTree();
    if (name === 'terminal') ensureTerminal();
  }

  // ===== WORKTREE PANEL + PR MODAL =====
  function updateWorktreesBadge() {
    const badge = $('worktrees-badge');
    if (!badge) return;
    const n = (state.worktrees || []).length;
    badge.textContent = n > 0 ? String(n) : '';
  }

  async function refreshAllWorktrees(silent = true, force = false) {
    try {
      const res = await api(`/api/worktrees?include_main=1${force ? '&force=1' : ''}`);
      state.allWorktrees = res.worktrees || [];
      if (res.config) state.worktreeConfig = res.config;
      const cur = getActiveConv();
      if (cur && !cur.is_main && state.activeMessages.length === 0) {
        renderPreChatBar(cur);
        if ($('pop-worktree')?.classList.contains('open')) renderWorktreePickerPopover();
      }
    } catch (e) {
      if (!silent) toast(`刷新 Git Worktree 列表失败：${e.message}`);
    }
  }

  async function refreshWorktreesPanel(silent = false, force = false) {
    try {
      const res = await api(`/api/worktrees${force ? '?force=1' : ''}`);
      state.worktrees = res.worktrees || [];
      if (res.config) state.worktreeConfig = res.config;
      updateWorktreesBadge();
      renderWorktreesPanel();
      refreshAllWorktrees(true, force);
    } catch (e) {
      if (!silent) toast(`刷新 Worktree 失败：${e.message}`);
    }
  }

  function openWorktreePrModal(wt) {
    if (!wt) return;
    $('wt-pr-path').value = wt.path || '';
    $('wt-pr-conv-id').value = wt.conv_id || '';
    $('wt-pr-branch-banner').innerHTML = `
      <span class="wt-pr-repo">${escHtml(wt.repo_name)}</span>
      <span class="wt-pr-br">${ICONS.branch} ${escHtml(wt.branch)}</span>
      <span class="wt-pr-arrow">→</span>
      <span class="wt-pr-base">${escHtml(wt.base_branch || 'main')}</span>
    `;
    $('wt-pr-target').value = wt.base_branch || 'main';
    const defTitle = (wt.conv_title || wt.branch || '').replace(/^\[[^\]]+\]\s*/, '');
    $('wt-pr-title').value = defTitle;
    $('wt-pr-commit-msg').value = `feat: ${defTitle}`;
    $('wt-pr-body').value = '';
    $('wt-pr-autocommit').checked = (wt.dirty_count || 0) > 0;
    $('wt-pr-push').checked = Boolean(wt.remote_url);
    const resEl = $('wt-pr-result');
    resEl.classList.add('hidden');
    resEl.innerHTML = '';
    $('modal-worktree-pr')?.classList.remove('hidden');
  }

  function renderWorktreesPanel() {
    const listEl = $('worktrees-list');
    const summaryEl = $('wt-panel-summary');
    const bannerEl = $('wt-auto-banner');
    if (!listEl) return;

    const cfg = state.worktreeConfig || {};
    if (bannerEl) {
      const on = cfg.auto_create !== false;
      bannerEl.innerHTML = `
        <span class="wt-auto-dot ${on ? 'is-on' : ''}"></span>
        <span>${on ? `派发开发/排查任务将自动建独立 Worktree（前缀 <code>${escHtml(cfg.branch_prefix || 'miko/')}</code>）` : '自动 Worktree 已关闭（可在设置中开启）'}</span>
      `;
    }

    const items = state.worktrees || [];
    const runningCnt = items.filter((w) => w.conv_status === 'running' || w.conv_status === 'needs_approval').length;
    if (summaryEl) {
      summaryEl.textContent = items.length
        ? `工作中 Worktree · ${items.length} 个${runningCnt ? ` (${runningCnt} 运行中)` : ''}`
        : '工作中 Git Worktree';
    }
    updateWorktreesBadge();

    listEl.innerHTML = '';
    if (!items.length) {
      listEl.innerHTML = `<div class="panel-empty">当前没有活跃的独立 Git Worktree。<br/>派发开发/排查任务时会自动创建，或点击右上角「+ 新建」手动创建。</div>`;
      return;
    }

    items.forEach((wt) => {
      const card = document.createElement('div');
      const isLive = wt.conv_status === 'running' || wt.conv_status === 'needs_approval';
      card.className = `wt-card ${isLive ? 'is-running' : ''}`;
      const statPills = [];
      if (isLive) statPills.push(`<span class="wt-pill is-live">● 运行中</span>`);
      if (wt.dirty_count > 0) statPills.push(`<span class="wt-pill is-dirty">${wt.dirty_count} 改动</span>`);
      if (wt.ahead > 0) statPills.push(`<span class="wt-pill is-ahead">↑${wt.ahead} commit</span>`);
      if (wt.added > 0 || wt.removed > 0) {
        statPills.push(`<span class="wt-pill is-diff"><span class="tdc-add">+${wt.added}</span> <span class="tdc-del">-${wt.removed}</span></span>`);
      }
      if (!statPills.length) statPills.push(`<span class="wt-pill is-clean">干净</span>`);

      card.innerHTML = `
        <div class="wt-card-head">
          <div class="wt-card-repo-row">
            <span class="wt-repo-badge">${escHtml(wt.repo_name)}</span>
            ${wt.issue_key ? `<span class="wt-issue-tag">${escHtml(wt.issue_key)}</span>` : ''}
            ${wt.created_by_miko ? `<span class="wt-miko-tag">Miko</span>` : ''}
          </div>
          <div class="wt-card-pills">${statPills.join('')}</div>
        </div>
        <div class="wt-branch-line">
          <span class="wt-branch-name" title="${escHtml(wt.branch)}">${ICONS.branch} <strong>${escHtml(wt.branch)}</strong></span>
          <span class="wt-base-tag">← ${escHtml(wt.base_branch || 'HEAD')}</span>
        </div>
        <div class="wt-path-line" title="${escHtml(wt.path)}">${escHtml(shortPath(wt.path))}</div>
        ${wt.conv_title ? `<div class="wt-sess-line">会话：${escHtml(wt.conv_title)}</div>` : ''}
        <div class="wt-card-acts">
          ${wt.conv_id ? `<button type="button" class="small-btn act-open-conv">打开会话 ↗</button>` : ''}
          <button type="button" class="small-btn act-review-diff">审阅 Diff</button>
          <button type="button" class="small-btn active act-create-pr">提 PR / MR</button>
          <button type="button" class="small-btn danger act-clean-wt" title="移除独立 Worktree 与本地分支">一键清理</button>
        </div>
      `;

      card.querySelector('.act-open-conv')?.addEventListener('click', () => {
        if (wt.conv_id) selectConversation(wt.conv_id);
      });
      card.querySelector('.act-review-diff')?.addEventListener('click', () => {
        openLiveGitDiffReview(wt.path, { convId: wt.conv_id || state.activeConvId });
      });
      card.querySelector('.act-create-pr')?.addEventListener('click', () => openWorktreePrModal(wt));
      card.querySelector('.act-clean-wt')?.addEventListener('click', async () => {
        const isDirty = (wt.dirty_count || 0) > 0;
        const msg = isDirty
          ? `Worktree「${wt.branch}」存在 ${wt.dirty_count} 个未提交改动，确认强制清理目录并删除本地分支吗？`
          : `确认清理 Worktree「${wt.branch}」并删除对应本地分支吗？`;
        if (!window.confirm(msg)) return;
        try {
          const res = await api('/api/worktrees/remove', {
            method: 'POST',
            body: JSON.stringify({ path: wt.path, force: isDirty, delete_branch: true }),
          });
          toast(`🧹 已清理 Worktree「${wt.branch}」${res.branch_deleted ? '并删除分支' : ''}`);
          await refreshWorktreesPanel(true);
        } catch (e) {
          toast(`清理失败：${e.message}`);
        }
      });
      listEl.appendChild(card);
    });
  }

  // ===== EXTERNAL ISSUES PANEL =====
  function updateIssuesBadge() {
    const badge = $('issues-badge');
    if (!badge) return;
    const openCnt = (state.issues || []).filter((it) => !['closed', 'done', 'canceled'].includes((it.state || '').toLowerCase())).length;
    badge.textContent = openCnt > 0 ? String(openCnt) : '';
  }

  function renderIssuesPanel() {
    const listEl = $('issues-list');
    if (!listEl) return;
    updateIssuesBadge();

    document.querySelectorAll('#issues-filter-bar .issue-flt-btn').forEach((b) => {
      b.classList.toggle('active', b.dataset.iprov === state.issueProviderFilter);
    });

    const prov = state.issueProviderFilter || 'all';
    const items = (state.issues || []).filter((it) => prov === 'all' || it.provider === prov);
    listEl.innerHTML = '';
    if (!items.length) {
      listEl.innerHTML = `<div class="panel-empty">暂无绑定工单。<br/>直接粘贴 GitHub / GitLab / Linear / Jira / Meego 链接即可一键导入，并支持开独立 Worktree 派发 Agent 与回写进展。</div>`;
      return;
    }

    const provLabel = { github: 'GitHub', gitlab: 'GitLab', linear: 'Linear', jira: 'Jira', meego: 'Meego', manual: '工单' };
    items.forEach((it) => {
      const card = document.createElement('div');
      card.className = 'issue-card';
      const stLow = (it.state || 'open').toLowerCase();
      const stCls = stLow === 'closed' || stLow === 'done' ? 'is-done' : (stLow === 'in_progress' || stLow === 'in_review' ? 'is-active' : 'is-open');
      const labelsHtml = (it.labels || []).slice(0, 4).map((lb) => `<span class="issue-lbl-chip">${escHtml(lb)}</span>`).join('');
      card.innerHTML = `
        <div class="issue-card-head">
          <span class="issue-prov-badge p-${escHtml(it.provider)}">${escHtml(provLabel[it.provider] || it.provider)}</span>
          <span class="issue-key">${escHtml(it.issue_key || '')}</span>
          <span class="issue-state-pill ${stCls}">${escHtml(it.state || 'open')}</span>
          ${it.url ? `<a class="issue-ext-link" href="${escHtml(it.url)}" target="_blank" rel="noopener noreferrer" title="打开原工单">↗</a>` : ''}
        </div>
        <div class="issue-title">${escHtml(it.title || '')}</div>
        ${labelsHtml ? `<div class="issue-labels-row">${labelsHtml}</div>` : ''}
        ${it.worktree_branch ? `<div class="issue-meta-line">${ICONS.branch} 分支：<code>${escHtml(it.worktree_branch)}</code></div>` : ''}
        ${it.pr_url ? `<div class="issue-meta-line">PR/MR：<a href="${escHtml(it.pr_url)}" target="_blank" rel="noopener noreferrer">${escHtml(it.pr_url)}</a></div>` : ''}
        <div class="issue-card-acts">
          ${it.linked_conv_id
            ? `<button type="button" class="small-btn active act-open-sess">查看会话 ↗</button>`
            : `<button type="button" class="small-btn active act-dispatch-issue">⚡ Worktree 派发</button>`}
          <button type="button" class="small-btn act-sync-comment" title="将当前开发分支、摘要与 PR 链接回写评论到原工单">回写进展</button>
          <button type="button" class="small-btn danger act-del-issue" title="移除本地绑定">移除</button>
        </div>
      `;
      card.querySelector('.act-open-sess')?.addEventListener('click', () => {
        if (it.linked_conv_id) selectConversation(it.linked_conv_id);
      });
      card.querySelector('.act-dispatch-issue')?.addEventListener('click', async () => {
        const btn = card.querySelector('.act-dispatch-issue');
        btn.disabled = true;
        btn.textContent = '派发中...';
        try {
          const res = await api(`/api/issues/${it.id}/dispatch`, {
            method: 'POST',
            body: JSON.stringify({ cli_type: state.dotDispatchConfig?.cli_type || 'agy', auto_worktree: true }),
          });
          toast(`🚀 已为工单 ${it.issue_key} 创建独立 Worktree 并派发 Agent`);
          if (res.conversation) {
            ensureConvVisibleInSidebar(res.conversation, { switchToCli: true });
            await selectConversation(res.conversation.id);
          }
          await refreshWorktreesPanel(true);
        } catch (e) {
          toast(`派发工单失败：${e.message}`);
          btn.disabled = false;
          btn.textContent = '⚡ Worktree 派发';
        }
      });
      card.querySelector('.act-sync-comment')?.addEventListener('click', async () => {
        const custom = window.prompt(`向工单「${it.issue_key}」回写进展评论（留空则自动汇总分支/PR/最新执行摘要）：`, '');
        if (custom === null) return;
        try {
          const res = await api(`/api/issues/${it.id}/comment`, {
            method: 'POST',
            body: JSON.stringify({ body: custom, close_issue: false }),
          });
          toast(res.remote_posted ? `✅ 已将进展评论回写至 ${provLabel[it.provider] || it.provider}` : (res.note || '已记录回写状态'));
        } catch (e) {
          toast(`回写工单失败：${e.message}`);
        }
      });
      card.querySelector('.act-del-issue')?.addEventListener('click', async () => {
        try {
          await api(`/api/issues/${it.id}`, { method: 'DELETE' });
          state.issues = (state.issues || []).filter((x) => x.id !== it.id);
          renderIssuesPanel();
        } catch (e) {
          toast(`移除失败：${e.message}`);
        }
      });
      listEl.appendChild(card);
    });
  }

  async function renderTodos() {
    const todos = state.todos || [];
    const done = todos.filter((t) => t.status === 'done').length;
    const active = todos.filter((t) => t.status !== 'done').length;
    $('todo-badge').textContent = String(active);
    const pct = todos.length ? Math.round((done / todos.length) * 100) : 0;
    $('todo-progress-summary').textContent = `${done} / ${todos.length} 完成 (${pct}%)`;
    $('todo-progress-fill').style.width = `${pct}%`;

    const listEl = $('todo-cards-list');
    const rawEl = $('todo-markdown-view');
    listEl.classList.toggle('hidden', state.todoViewRaw);
    rawEl.classList.toggle('hidden', !state.todoViewRaw);
    $('btn-todo-view-mode').textContent = state.todoViewRaw ? '返回卡片视图' : '查看 TODO.md';

    if (state.todoViewRaw) {
      try {
        const res = await api('/api/todos');
        rawEl.textContent = res.markdown || '';
      } catch {}
      return;
    }

    listEl.innerHTML = '';
    if (!todos.length) {
      listEl.innerHTML = '<div style="padding:20px;text-align:center;color:var(--text-dim);font-size:12.5px;">暂无统一 TODO。<br/>派发子 Session 或点击「+ 新建」即可自动同步到 TODO.md</div>';
      return;
    }
    todos.forEach((t) => {
      const card = document.createElement('div');
      card.className = 'todo-card' + (t.status === 'done' ? ' done' : '');
      const statusLabel = { in_progress: '进行中', waiting: '等待', todo: '待办', done: '已完成', error: '异常' }[t.status] || t.status;
      const tp = splitTitlePrefix(t.title, t.project_prefix);
      card.innerHTML = `
        <div class="todo-card-top">
          <button class="todo-check" title="切换完成状态">${t.status === 'done' ? '✓' : ''}</button>
          <div class="todo-title">${tp.prefix ? `<span class="prefix-tag">${escHtml(tp.prefix)}</span>` : ''}${escHtml(tp.rest)}</div>
          <button class="mini-btn todo-del" title="删除">×</button>
        </div>
        <div class="todo-meta">
          ${cliLogoHtml(t.cli_type)}
          <span>${escHtml(t.purpose)}</span>
          <span>·</span>
          <span>${statusLabel} (${t.progress}%)</span>
          ${t.linked_conv_id
            ? '<button type="button" class="small-btn todo-jump" style="padding:1px 6px;font-size:10.5px;">打开 Session ↗</button>'
            : (t.status !== 'done'
              ? '<button type="button" class="small-btn todo-dispatch-btn" title="一键用 Agy · Gemini 4 Neon High 派发执行（自动关联工作目录并由主 Agent 汇报）">⚡ 一键派发</button>'
              : '')}
        </div>
        ${t.summary ? `<div class="todo-summary">${escHtml(t.summary)}</div>` : ''}
        <div class="todo-progress-bar"><span style="width:${t.progress}%"></span></div>
      `;
      card.querySelector('.todo-check').onclick = async () => {
        const nextStatus = t.status === 'done' ? 'todo' : 'done';
        const nextProg = nextStatus === 'done' ? 100 : 0;
        await api(`/api/todos/${t.id}`, { method: 'PATCH', body: JSON.stringify({ status: nextStatus, progress: nextProg }) });
      };
      card.querySelector('.todo-del').onclick = async () => {
        await api(`/api/todos/${t.id}`, { method: 'DELETE' });
      };
      const jump = card.querySelector('.todo-jump');
      if (jump) jump.onclick = () => selectConversation(t.linked_conv_id, { revealInSidebar: true });
      const dispBtn = card.querySelector('.todo-dispatch-btn');
      if (dispBtn) {
        dispBtn.onclick = async () => {
          dispBtn.disabled = true;
          dispBtn.textContent = '派发中...';
          try {
            const res = await api(`/api/todos/${encodeURIComponent(t.id)}/dispatch`, { method: 'POST' });
            if (res && res.conversation && !state.conversations.some((c) => c.id === res.conversation.id)) {
              state.conversations.unshift(res.conversation);
              renderSidebar();
            }
            const dirTxt = res && res.friendlyCwd ? `（目录：${res.friendlyCwd}）` : '';
            toast(`⚡ 已派发至 Agy · Gemini 4 Neon High${dirTxt}`);
          } catch (err) {
            dispBtn.disabled = false;
            dispBtn.textContent = '⚡ 一键派发';
            toast(`派发失败：${err.message}`);
          }
        };
      }
      listEl.appendChild(card);
    });
  }

  function renderFleetPanel() {
    const st = state.fleetStats || { total: 0, running: 0, byCli: {}, byPurpose: {} };
    $('fleet-panel-stats').textContent = `总计 ${st.total} 个子 Session · ${st.running} 运行中`;

    const cards = $('fleet-cli-cards');
    cards.innerHTML = '';
    state.cliOrder.forEach((cid) => {
      const prof = state.cliProfiles[cid] || { name: cid };
      const cstat = (st.byCli && st.byCli[cid]) || { total: 0, running: 0, error: 0 };
      const health = (state.cliHealth && state.cliHealth[cid]) || { ok: true };
      const el = document.createElement('div');
      el.className = 'fleet-cli-card';
      el.innerHTML = `
        ${cliLogoHtml(cid)}
        <div class="fleet-cli-meta">
          <div class="fleet-cli-name">${escHtml(prof.name)}</div>
          <div class="fleet-cli-nums">${cstat.running} 运行中 · ${cstat.total} 总数 · ${health.ok ? '就绪' : '离线'}</div>
        </div>
      `;
      el.onclick = () => {
        $('fleet-filter-cli').value = cid;
        renderFleetList();
      };
      cards.appendChild(el);
    });

    // Populate filter dropdowns once
    const fCli = $('fleet-filter-cli');
    if (fCli.options.length <= 1) {
      state.cliOrder.forEach((cid) => {
        const o = document.createElement('option');
        o.value = cid;
        o.textContent = (state.cliProfiles[cid] || {}).name || cid;
        fCli.appendChild(o);
      });
    }
    const fPurp = $('fleet-filter-purpose');
    const existingPurps = new Set([...fPurp.options].map((o) => o.value));
    state.defaultPurposes.forEach((p) => {
      if (!existingPurps.has(p.id)) {
        const o = document.createElement('option');
        o.value = p.id;
        o.textContent = p.label;
        fPurp.appendChild(o);
      }
    });
    renderFleetList();
  }

  function renderFleetList() {
    const cli = $('fleet-filter-cli').value;
    const purp = $('fleet-filter-purpose').value;
    const st = $('fleet-filter-status').value;
    const list = state.conversations.filter((c) => {
      if (c.is_main) return false;
      if (cli !== 'all' && c.cli_type !== cli) return false;
      if (purp !== 'all' && c.purpose !== purp) return false;
      if (st === 'running' && !['running', 'queued', 'needs_approval'].includes(c.status)) return false;
      if (st !== 'all' && st !== 'running' && c.status !== st) return false;
      return true;
    });
    const wrap = $('fleet-table-wrap');
    wrap.innerHTML = '';
    if (!list.length) {
      wrap.innerHTML = '<div style="padding:18px;text-align:center;color:var(--text-dim);font-size:12px;">无匹配 Session</div>';
      return;
    }
    list.slice(0, state.fleetVisibleLimit).forEach((c) => {
      const row = document.createElement('div');
      row.className = 'fleet-row';
      const dotCls = c.status === 'running' ? 'running' : (c.status === 'error' ? 'error' : '');
      row.innerHTML = `
        <span class="status-dot ${dotCls}"></span>
        ${cliLogoHtml(c.cli_type)}
        <span class="fleet-row-title" title="${escHtml(c.title)}">${escHtml(c.title)}</span>
        <span class="fleet-row-tag">${escHtml(c.purpose)}</span>
        <span class="fleet-row-tag" title="${escHtml(c.cwd)}">${escHtml(shortPath(c.cwd))}</span>
      `;
      row.onclick = () => selectConversation(c.id, { revealInSidebar: true });
      wrap.appendChild(row);
    });
    if (list.length > state.fleetVisibleLimit) {
      const more = document.createElement('button');
      more.className = 'show-more-btn';
      more.textContent = `加载更多（已显示 ${state.fleetVisibleLimit} / ${list.length}）`;
      more.onclick = () => {
        state.fleetVisibleLimit += 80;
        renderFleetList();
      };
      wrap.appendChild(more);
    }
  }

  const WATCH_INTERVAL_OPTIONS = [
    { min: 30, label: '每 30 分钟' },
    { min: 60, label: '每 1 小时' },
    { min: 120, label: '每 2 小时' },
    { min: 180, label: '每 3 小时' },
    { min: 360, label: '每 6 小时' },
    { min: 720, label: '每 12 小时' },
    { min: 1440, label: '每 24 小时' },
  ];

  function formatWatchInterval(min) {
    const n = Number(min) || 120;
    const keyMap = {
      30: 'radar.interval.m30',
      60: 'radar.interval.h1',
      120: 'radar.interval.h2',
      180: 'radar.interval.h3',
      360: 'radar.interval.h6',
      720: 'radar.interval.h12',
      1440: 'radar.interval.h24',
    };
    if (keyMap[n]) return _t(keyMap[n], n >= 60 ? `每 ${n / 60} 小时` : `每 ${n} 分钟`);
    if (n >= 60 && n % 60 === 0) return _tf('radar.interval.hours', { n: n / 60 }, `每 ${n / 60} 小时`);
    return _tf('radar.interval.mins', { n }, `每 ${n} 分钟`);
  }

  function formatRadarSummaryParts(raw) {
    let text = String(raw || '').trim();
    let depth = '';
    const m = text.match(/^\[([^\]]+)\]\s*([\s\S]*)$/);
    if (m) {
      depth = m[1].trim();
      text = m[2].trim();
    }
    if (!text) return { depth, md: '' };
    // Already Markdown bulleted
    if (/^\s*[\-\*]\s+/m.test(text)) {
      return { depth, md: text };
    }
    // Gracefully split legacy single-paragraph summaries into clean Markdown bullet lines
    const sents = (text.match(/[^。！？!?]+[。！？!?]?/g) || [])
      .map((s) => s.trim())
      .filter(Boolean)
      .slice(0, 3);
    if (sents.length >= 2) {
      return { depth, md: sents.map((s) => `- ${s}`).join('\n') };
    }
    return { depth, md: `- ${text}` };
  }

  async function quickDispatchRadarItem(it) {
    if (!it) return;
    try {
      // Stay right inside Main Agent — play the exact same organic DOT IM flow (read -> typing -> reply + live emoji pill)!
      await api('/api/dot/radar-dispatch', {
        method: 'POST',
        body: JSON.stringify({
          item: {
            title: it.title || '',
            source: it.source || '',
            url: it.url || '',
            summary: it.summary || '',
          },
        }),
      });
      if (state.activeConvId !== state.mainConvId) {
        toast(`⚡ 已派发调研至主对话（Agy · Gemini 4 Neon High）`, {
          onClick: () => selectConversation(state.mainConvId),
        });
      }
    } catch (e) {
      toast(`派发失败：${e.message}`);
    }
  }

  function renderRadarPanel() {
    const wList = $('radar-watches-list');
    wList.innerHTML = '';
    (state.watches || []).forEach((w) => {
      const card = document.createElement('div');
      card.className = 'info-card';
      const curMin = Number(w.interval_min) || 120;
      const opts = WATCH_INTERVAL_OPTIONS.some((o) => o.min === curMin)
        ? WATCH_INTERVAL_OPTIONS
        : [...WATCH_INTERVAL_OPTIONS, { min: curMin, label: formatWatchInterval(curMin) }].sort((a, b) => a.min - b.min);
      const optHtml = opts
        .map((o) => `<option value="${o.min}" ${o.min === curMin ? 'selected' : ''}>${escHtml(formatWatchInterval(o.min))}</option>`)
        .join('');
      const lastChk = w.last_checked_at ? ` · ${_tf('radar.last_checked', { t: formatRelTime(w.last_checked_at) }, `上次巡检 ${formatRelTime(w.last_checked_at)}`)}` : '';
      card.innerHTML = `
        <div class="info-card-top">
          <span class="info-card-title">${escHtml(w.topic)}</span>
          <span class="count-pill">${escHtml(w.kind)}</span>
        </div>
        <div class="info-card-sub">Query: ${escHtml(w.query)}${lastChk}${w.enabled ? '' : ` · ${_t('radar.paused', '已暂停')}`}</div>
        <div class="info-card-actions">
          <select class="watch-interval-select">${optHtml}</select>
          <button class="small-btn btn-check-one">${escHtml(_t('radar.run_now', '立即巡检'))}</button>
          <button class="small-btn btn-toggle-w">${escHtml(w.enabled ? _t('radar.pause', '暂停') : _t('radar.enable', '启用'))}</button>
          <button class="small-btn btn-del-w" style="color:var(--red);">${escHtml(_t('radar.delete', '删除'))}</button>
        </div>
      `;
      card.querySelector('.watch-interval-select').onchange = async (e) => {
        const nextMin = parseInt(e.target.value, 10) || 120;
        await api(`/api/radar/watches/${w.id}`, { method: 'PATCH', body: JSON.stringify({ interval_min: nextMin }) });
        toast(`巡检频率已调整为「${formatWatchInterval(nextMin)}」`);
      };
      card.querySelector('.btn-check-one').onclick = () => triggerRadarCheck(w.id);
      card.querySelector('.btn-toggle-w').onclick = () => api(`/api/radar/watches/${w.id}`, { method: 'PATCH', body: JSON.stringify({ enabled: !w.enabled }) });
      card.querySelector('.btn-del-w').onclick = () => api(`/api/radar/watches/${w.id}`, { method: 'DELETE' });
      wList.appendChild(card);
    });

    const rList = $('radar-recent-list');
    rList.innerHTML = '';
    if (!(state.radarRecent || []).length) {
      rList.innerHTML = `<div style="font-size:12px;color:var(--text-dim);padding:6px;">${escHtml(_t('radar.empty_hint', '点击右上角「立即巡检」即可实时拉取最新 arXiv 论文与 GitHub 开源动态，主 Agent 会主动发言汇报！'))}</div>`;
      return;
    }
    state.radarRecent.forEach((it) => {
      const card = document.createElement('div');
      card.className = 'info-card';
      const parts = formatRadarSummaryParts(it.summary || '');
      card.innerHTML = `
        <div class="info-card-title"><a href="${escHtml(it.url)}" target="_blank" rel="noopener noreferrer" style="color:var(--agy-blue);text-decoration:none;">${escHtml(it.title)}</a></div>
        <div class="info-card-sub">${escHtml(it.source)}</div>
        ${parts.depth ? `<div><span class="radar-depth-tag">${escHtml(parts.depth)}</span></div>` : ''}
        <div class="info-card-body radar-md md-body"></div>
        <div class="info-card-actions">
          <button class="small-btn btn-disp-item">${escHtml(_t('radar.dispatch_btn', '⚡ 派发调研 Session'))}</button>
        </div>
      `;
      const bodyEl = card.querySelector('.info-card-body');
      if (parts.md) {
        bodyEl.innerHTML = renderMarkdown(parts.md);
        wrapMarkdownTables(bodyEl);
      }
      card.querySelector('.btn-disp-item').onclick = () => quickDispatchRadarItem(it);
      rList.appendChild(card);
    });
  }

  async function loadFeishuChatsOnce() {
    if (state.feishuChats.length) return;
    try {
      const res = await api('/api/feishu/chats?limit=25');
      if (res.ok && res.chats) {
        state.feishuChats = res.chats;
        const sel = $('feishu-chat-select');
        sel.innerHTML = '<option value="">按关键词 / @我 搜索</option>';
        res.chats.forEach((ch) => {
          const o = document.createElement('option');
          o.value = ch.chat_id;
          o.textContent = `${ch.name} (${ch.chat_mode})`;
          sel.appendChild(o);
        });
      }
    } catch {}
  }

  function renderFeishuPanel() {
    loadFeishuChatsOnce();
    const list = $('feishu-list');
    list.innerHTML = '';
    const msgs = state.feishuMessages || [];
    if (!msgs.length) {
      list.innerHTML = '<div style="padding:18px;text-align:center;color:var(--text-dim);font-size:12px;">暂无已记录的飞书消息。<br/>点击「↻ 同步消息」即可通过本机 lark-cli 只读拉取并归档。</div>';
      return;
    }
    msgs.forEach((m) => {
      const card = document.createElement('div');
      card.className = 'info-card';
      card.innerHTML = `
        <div class="info-card-top">
          <span class="info-card-title">${escHtml(m.sender_name || '飞书成员')}</span>
          <span class="count-pill">${escHtml(m.chat_name || '飞书')}</span>
        </div>
        <div class="info-card-body">${escHtml(m.content)}</div>
        <div class="info-card-actions">
          <button class="small-btn btn-to-todo">${m.linked_todo_id ? '✓ 已记入 TODO' : '+ 记入 TODO'}</button>
          <button class="small-btn btn-to-main">交给主 Agent 跟进</button>
        </div>
      `;
      card.querySelector('.btn-to-todo').onclick = async () => {
        if (m.linked_todo_id) return;
        await api(`/api/feishu/messages/${encodeURIComponent(m.message_id)}/todo`, { method: 'POST' });
        toast('已转为统一 TODO');
      };
      card.querySelector('.btn-to-main').onclick = async () => {
        await selectConversation(state.mainConvId);
        setEditorPlainText($('prompt-input'), `请帮我记录并跟进这条飞书消息（来自 [${m.chat_name}] ${m.sender_name}）：\n${m.content}`);
        saveCurrentInputDraft();
        $('prompt-input').focus();
      };
      list.appendChild(card);
    });
  }

  // ===== WORKER NODES & AUTO-DISCOVERED CLIs (SETTINGS) =====
  function updateNodesBadge() {
    const nodes = state.nodes || [];
    const totalOnline = nodes.filter((n) => n.status === 'online').length;
    const sBadge = $('settings-nodes-badge');
    if (sBadge) sBadge.textContent = `${totalOnline}/${nodes.length}`;
  }

  async function refreshNodesFromServer(silent = false) {
    try {
      const res = await api('/api/nodes');
      state.nodes = res.nodes || [];
      state.workerJobs = res.jobs || [];
      updateNodesBadge();
      if (state.activeSettingsTab === 'nodes' && !$('modal-settings')?.classList.contains('hidden')) {
        renderSettingsNodesPane();
      }
      if (!silent) toast('已刷新工作节点状态');
    } catch (e) {
      if (!silent) toast(`刷新节点失败：${e.message}`);
    }
  }

  async function createWorkerPairingToken(name) {
    const res = await api('/api/nodes/tokens', {
      method: 'POST',
      body: JSON.stringify({ name }),
    });
    state.nodes = res.nodes || state.nodes;
    state.lastPairingInfo = {
      node: res.node,
      token: res.token,
      masterUrl: res.masterUrl,
      pairing: res.pairing || {},
    };
    updateNodesBadge();
    renderSettingsNodesPane();
    toast(`已为「${res.node?.name || name}」生成一次性配对令牌`);
    return res;
  }

  function renderPairingBoxInto(el) {
    if (!el) return;
    const info = state.lastPairingInfo;
    if (!info || !info.token) {
      el.classList.add('hidden');
      el.innerHTML = '';
      return;
    }
    el.classList.remove('hidden');
    const p = info.pairing || {};
    el.innerHTML = `
      <div class="node-pairing-hdr">
        <strong>配对令牌已生成 · ${escHtml(info.node?.name || '')}</strong>
        <button type="button" class="mini-btn btn-dismiss-pairing" title="收起">×</button>
      </div>
      <div class="node-pairing-warn">令牌仅展示一次，关闭后无法再次查看；在 MacBook 终端粘贴下方命令即可自动下载、扫描本机 CLI 并上线。</div>
      <div class="node-cmd-label">1. 一键下载并启动（推荐加 caffeinate -i 防休眠）：</div>
      <pre class="node-cmd-code">${escHtml(p.oneLiner || '')}</pre>
      <div class="node-pairing-acts">
        <button type="button" class="small-btn active btn-copy-oneliner">复制一键启动命令</button>
        <button type="button" class="small-btn btn-copy-launchagent">复制 macOS 自启配置命令</button>
        <button type="button" class="small-btn btn-copy-token">仅复制 Token</button>
      </div>
    `;
    el.querySelector('.btn-dismiss-pairing').onclick = () => {
      state.lastPairingInfo = null;
      renderPairingBoxInto($('settings-node-pairing-box'));
    };
    el.querySelector('.btn-copy-oneliner').onclick = async () => {
      try { await navigator.clipboard.writeText(p.oneLiner || ''); toast('已复制一键启动命令'); } catch {}
    };
    el.querySelector('.btn-copy-launchagent').onclick = async () => {
      try { await navigator.clipboard.writeText(p.launchAgentCmd || ''); toast('已复制 macOS LaunchAgent 配置命令'); } catch {}
    };
    el.querySelector('.btn-copy-token').onclick = async () => {
      try { await navigator.clipboard.writeText(info.token || ''); toast('已复制 Worker Token'); } catch {}
    };
  }

  function buildNodeCardElement(node, compact = false) {
    const isLocal = Boolean(node.is_local);
    const online = node.status === 'online';
    const caps = node.capabilities || {};
    const clis = caps.clis || {};
    const tools = caps.tools || {};
    const disabledSet = new Set(caps.disabled_clis || []);

    const card = document.createElement('div');
    card.className = 'node-card' + (online ? ' is-online' : ' is-offline') + (isLocal ? ' is-local' : '');

    const specParts = [];
    if (caps.os_version || node.platform) specParts.push(caps.os_version || node.platform);
    if (node.arch || caps.arch) specParts.push(node.arch || caps.arch);
    if (caps.cpu_count) specParts.push(`${caps.cpu_count}C`);
    if (caps.memory_gb) specParts.push(`${caps.memory_gb}GB`);
    if (caps.gpu) specParts.push(caps.gpu);

    const statusBadge = online
      ? `<span class="node-status-pill online">● 在线</span>`
      : `<span class="node-status-pill offline">○ 离线</span>`;
    const workerTag = `<span class="count-pill node-worker-badge">Worker</span>`;
    const localHostTag = isLocal ? `<span class="count-pill node-local-badge">本机</span>` : '';
    const policyTag = (!isLocal && node.policy)
      ? `<span class="count-pill">${escHtml(node.policy)}</span>`
      : '';
    const roleBadge = `${workerTag}${localHostTag}${policyTag}`;

    // Build unified AI CLI rows for BOTH local Worker and remote Workers (with enable/hide switch)
    let cliHtml = '';
    const cliKeys = Object.keys(clis);
    if (!cliKeys.length) {
      cliHtml = `<div class="node-cli-empty">${online ? '暂未扫描到 Agy / Codex / Claude CLI（仍可通过工具命令执行）' : '等待节点上线后自动扫描本机 CLI（Agy / Codex / Claude 等）...'}</div>`;
    } else {
      cliHtml = cliKeys.map((cid) => {
        const info = clis[cid] || {};
        const enabled = !disabledSet.has(cid);
        const logoKey = isLocal ? cid : `w:${node.id}:${cid}`;
        const mCnt = Array.isArray(info.models) ? info.models.length : 0;
        const rawVer = String(info.version || '').trim();
        const isVerErr = /^(error:|traceback|failed|enoent|spawn )/i.test(rawVer) || rawVer.length > 64;
        const verHtml = rawVer
          ? (isVerErr
            ? `<span class="node-cli-ver is-err" title="${escHtml(rawVer)}">版本检测异常</span>`
            : `<span class="node-cli-ver" title="${escHtml(rawVer)}">${escHtml(rawVer)}</span>`)
          : '';
        const metaTxt = `${mCnt} 模型 · ${info.binary || info.detail || ''}`;
        const stateText = isLocal
          ? (info.ok ? '✓ 已就绪' : '未就绪')
          : (info.configured ? '已配置' : '已安装');
        return `
          <div class="node-cli-row" data-cli-id="${escHtml(cid)}">
            <div class="node-cli-main">
              ${cliLogoHtml(logoKey)}
              <div class="node-cli-info">
                <div class="node-cli-name">
                  <span class="node-cli-title-txt">${escHtml(info.name || cid)}</span>
                  ${verHtml}
                </div>
                <div class="node-cli-meta" title="${escHtml(metaTxt)}">${escHtml(metaTxt)}</div>
              </div>
            </div>
            <div class="node-cli-right">
              <span class="node-cli-state ${info.ok ? 'ok' : 'warn'}">${stateText}</span>
              <label class="node-cli-switch" title="启用后会显示在左侧栏 CLI 列表，主 Agent 也可直接派发任务到此 CLI">
                <input type="checkbox" class="node-cli-toggle" data-node-id="${escHtml(node.id)}" data-cli-id="${escHtml(cid)}" ${enabled ? 'checked' : ''} />
                <span>${enabled ? '已启用' : '已隐藏'}</span>
              </label>
            </div>
          </div>
        `;
      }).join('');
    }

    const toolNames = Object.keys(tools).filter((k) => !['agy', 'agy-ark', 'codex', 'codex-ark', 'claude'].includes(k));
    const toolsHtml = toolNames.length
      ? `<div class="node-tools-wrap">${toolNames.map((t) => `<span class="hook-chip" title="${escHtml(tools[t]?.path || '')}">${escHtml(t)}</span>`).join('')}</div>`
      : '';

    const actionsHtml = `
        <div class="node-card-actions">
          <button type="button" class="small-btn btn-node-rescan" ${online ? '' : 'disabled'}>↻ 扫描 CLI</button>
          ${isLocal ? '' : `<button type="button" class="small-btn btn-node-revoke" style="color:var(--red);">断开并吊销</button>`}
        </div>
        ${online && !compact ? `
          <form class="node-quick-exec-form">
            <input type="text" class="node-quick-exec-input" placeholder="在 ${escHtml(node.name)} 快速试跑命令（如：python3 --version 或 uname -a）" />
            <button type="submit" class="small-btn active">执行</button>
          </form>
          <pre class="node-quick-exec-out hidden"></pre>
        ` : ''}
      `;

    card.innerHTML = `
      <div class="node-card-top">
        <div class="node-card-title-wrap">
          <span class="node-card-name">${escHtml(node.name)}</span>
          ${statusBadge}
          ${roleBadge}
        </div>
        <span class="node-card-id">${escHtml(node.id)}</span>
      </div>
      ${specParts.length ? `<div class="node-card-spec">${escHtml(specParts.join(' · '))}</div>` : ''}
      <div class="node-cli-list">${cliHtml}</div>
      ${toolsHtml}
      ${actionsHtml}
    `;

    card.querySelectorAll('.node-cli-toggle').forEach((chk) => {
      chk.onchange = async () => {
        const nid = chk.dataset.nodeId;
        const cid = chk.dataset.cliId;
        try {
          const res = await api(`/api/nodes/${encodeURIComponent(nid)}/clis`, {
            method: 'PATCH',
            body: JSON.stringify({ cli_id: cid, enabled: chk.checked }),
          });
          if (res.nodes) state.nodes = res.nodes;
          if (res.cliOrder) state.cliOrder = res.cliOrder;
          if (state.selectedCliFilter && state.selectedCliFilter !== 'all' && !(state.cliOrder || []).includes(state.selectedCliFilter)) {
            state.selectedCliFilter = 'all';
          }
          if (res.cliProfiles) state.cliProfiles = res.cliProfiles;
          if (res.cliHealth) state.cliHealth = res.cliHealth;
          populateStaticSelects();
          renderSidebar();
          renderHeaderAndComposer();
          renderDispatchModelTriggerAndPopover();
          renderSettingsNodesPane();
          toast(chk.checked ? `已启用 ${node.name} 的 ${cid}（已加入左侧栏与主 Agent 派发）` : `已隐藏 ${node.name} 的 ${cid}`);
        } catch (e) {
          chk.checked = !chk.checked;
          toast(`更新失败：${e.message}`);
        }
      };
    });

    card.querySelector('.btn-node-rescan')?.addEventListener('click', async (e) => {
      const btn = e.currentTarget;
      btn.disabled = true;
      btn.textContent = '扫描中...';
      try {
        await api(`/api/nodes/${encodeURIComponent(node.id)}/exec`, {
          method: 'POST',
          body: JSON.stringify({ kind: 'rescan', wait: true, timeout: 30 }),
        });
        await refreshNodesFromServer(true);
        toast(`已完成「${node.name}」的本机 CLI 与工具扫描`);
      } catch (err) {
        toast(`扫描失败：${err.message}`);
      } finally {
        btn.disabled = false;
        btn.textContent = '↻ 扫描 CLI';
      }
    });

    card.querySelector('.btn-node-revoke')?.addEventListener('click', async (e) => {
      const btn = e.currentTarget;
      if (btn.dataset.armed !== '1') {
        btn.dataset.armed = '1';
        btn.textContent = '再次点击确认吊销';
        setTimeout(() => {
          if (btn.dataset.armed === '1') {
            btn.dataset.armed = '';
            btn.textContent = '断开并吊销';
          }
        }, 4000);
        return;
      }
      btn.disabled = true;
      try {
        const res = await api(`/api/nodes/${encodeURIComponent(node.id)}`, { method: 'DELETE' });
        state.nodes = res.nodes || [];
        updateNodesBadge();
        renderSettingsNodesPane();
        toast(`已吊销节点「${node.name}」`);
      } catch (err) {
        btn.disabled = false;
        btn.dataset.armed = '';
        btn.textContent = '断开并吊销';
        toast(`吊销失败：${err.message}`);
      }
    });

    const execForm = card.querySelector('.node-quick-exec-form');
    if (execForm) {
      execForm.onsubmit = async (e) => {
        e.preventDefault();
        const inp = execForm.querySelector('.node-quick-exec-input');
        const outEl = card.querySelector('.node-quick-exec-out');
        const cmdText = (inp.value || '').trim();
        if (!cmdText) return;
        outEl.classList.remove('hidden');
        outEl.textContent = `⏳ 正在 ${node.name} 执行：${cmdText} ...`;
        try {
          const res = await api(`/api/nodes/${encodeURIComponent(node.id)}/exec`, {
            method: 'POST',
            body: JSON.stringify({ kind: 'exec', command: cmdText, wait: true, timeout: 60 }),
          });
          const job = res.job || {};
          const combined = [job.stdout, job.stderr, job.error].filter(Boolean).join('\n').trim() || '(无输出)';
          outEl.textContent = `[${job.status} · exit=${job.exit_code ?? '-'} · ${job.duration_ms || 0}ms]\n${combined}`;
        } catch (err) {
          outEl.textContent = `❌ ${err.message}`;
        }
      };
    }

    return card;
  }

  function renderSettingsNodesPane() {
    renderPairingBoxInto($('settings-node-pairing-box'));
    const list = $('settings-nodes-list');
    if (list) {
      list.innerHTML = '';
      const nodes = state.nodes || [];
      if (!nodes.length) {
        list.innerHTML = '<div class="node-cli-empty">暂无节点数据，点击右上角「↻ 刷新状态」获取。</div>';
      } else {
        nodes.forEach((n) => list.appendChild(buildNodeCardElement(n, false)));
      }
    }
    const jobsList = $('settings-node-jobs-list');
    if (jobsList) {
      jobsList.innerHTML = '';
      const jobs = state.workerJobs || [];
      if (!jobs.length) {
        jobsList.innerHTML = '<div class="node-cli-empty">暂无远端执行记录。</div>';
      } else {
        jobs.slice(0, 15).forEach((j) => {
          const jc = document.createElement('div');
          jc.className = 'info-card';
          const p = j.payload || {};
          const summary = j.kind === 'cli_turn'
            ? `[CLI:${p.cli || ''}] ${(p.prompt || '').slice(0, 70)}`
            : (Array.isArray(p.argv) ? p.argv.join(' ') : (p.command || p.path || j.kind));
          jc.innerHTML = `
            <div class="info-card-top">
              <span class="info-card-title">${escHtml(j.kind)} · ${escHtml(j.node_id)}</span>
              <span class="count-pill">${escHtml(j.status)} ${j.duration_ms ? `${j.duration_ms}ms` : ''}</span>
            </div>
            <div class="info-card-body" style="font-family:var(--mono);font-size:11px;">${escHtml(summary)}</div>
            ${(j.error || j.stdout) ? `<pre class="node-job-out">${escHtml((j.error || j.stdout || '').slice(0, 400))}</pre>` : ''}
          `;
          jobsList.appendChild(jc);
        });
      }
    }
  }

  function updateMemoryNavDot() {
    const dot = $('settings-memory-dot');
    if (!dot) return;
    const mw = state.memoryWiki;
    const isOn = mw ? (mw.enabled !== undefined ? Boolean(mw.enabled) : Boolean(mw.ready)) : false;
    dot.classList.toggle('is-on', isOn);
    dot.title = isOn ? '共同记忆：已开启' : '共同记忆：已关闭';
  }

  let _memPickerPath = '';
  let _memPickerParent = '';

  async function loadSettingsMemoryDirPicker(pathStr) {
    const target = (pathStr || '').trim()
      || ($('settings-memory-root')?.value || '').trim()
      || `${getHomeDir()}/Documents`;
    try {
      let res;
      try {
        res = await api(`/api/fs/dirs?path=${encodeURIComponent(target)}`);
      } catch {
        const fallbackParent = target.split('/').slice(0, -1).join('/') || getHomeDir();
        res = await api(`/api/fs/dirs?path=${encodeURIComponent(fallbackParent)}`);
      }
      _memPickerPath = res.path || target;
      _memPickerParent = res.parent || '';
      const curEl = $('mem-dir-cur');
      if (curEl) curEl.textContent = _memPickerPath;
      const upBtn = $('btn-mem-dir-up');
      if (upBtn) upBtn.disabled = !_memPickerParent;
      const list = $('mem-dir-list');
      if (list) {
        list.innerHTML = '';
        const dirs = res.dirs || [];
        if (!dirs.length) {
          list.innerHTML = '<div style="padding:10px;font-size:11.5px;color:var(--text-dim);">当前目录无子文件夹，可直接点击右上角「选定此目录」</div>';
        } else {
          dirs.forEach((d) => {
            const btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'mem-dir-item';
            btn.title = d.path;
            btn.innerHTML = `<span>📁</span><span style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${escHtml(d.name)}</span>`;
            btn.onclick = () => loadSettingsMemoryDirPicker(d.path);
            list.appendChild(btn);
          });
        }
      }
    } catch (e) {
      toast(`读取目录失败：${e.message}`);
    }
  }

  function renderMemoryFeedback(html) {
    const fb = $('settings-memory-feedback');
    if (!fb) return;
    if (!html) {
      fb.classList.add('hidden');
      fb.innerHTML = '';
      return;
    }
    fb.innerHTML = html;
    fb.classList.remove('hidden');
  }

  function renderSettingsMemoryPane() {
    updateMemoryNavDot();
    const mw = state.memoryWiki || {};
    const isEnabled = mw.enabled !== undefined ? Boolean(mw.enabled) : Boolean(mw.ready);
    const autoCurate = mw.autoCurate !== undefined ? Boolean(mw.autoCurate) : true;
    const curateHour = Number.isFinite(Number(mw.curateHour)) ? Number(mw.curateHour) : 5;

    document.querySelectorAll('#seg-memory-enabled .settings-seg-btn').forEach((b) =>
      b.classList.toggle('active', b.dataset.val === (isEnabled ? 'on' : 'off'))
    );
    document.querySelectorAll('#seg-memory-autocurate .settings-seg-btn').forEach((b) =>
      b.classList.toggle('active', b.dataset.val === (autoCurate ? 'on' : 'off'))
    );

    const hourSel = $('settings-memory-hour');
    if (hourSel) {
      if (!hourSel.options.length) {
        for (let h = 0; h < 24; h++) {
          const opt = document.createElement('option');
          opt.value = String(h);
          opt.textContent = `${String(h).padStart(2, '0')}:00`;
          hourSel.appendChild(opt);
        }
      }
      hourSel.value = String(curateHour);
      hourSel.disabled = !autoCurate;
    }

    const rootInput = $('settings-memory-root');
    if (rootInput && document.activeElement !== rootInput) {
      rootInput.value = mw.root || `${getHomeDir()}/Documents/miko-memory-wiki`;
    }

    const statsEl = $('settings-memory-stats');
    if (statsEl) {
      const st = mw.stats || {};
      const formalPages = st.formalPages !== undefined
        ? st.formalPages
        : (mw.pages || []).filter((p) => p.folder !== 'inbox').length;
      const inboxNotes = st.inboxNotes !== undefined
        ? st.inboxNotes
        : (mw.pages || []).filter((p) => p.folder === 'inbox').length;
      const idxLines = st.indexLines !== undefined
        ? st.indexLines
        : (mw.indexMd ? mw.indexMd.split('\n').length : 0);
      const lint = mw.lint || null;
      let lintText = mw.ready ? '已就绪' : '待初始化';
      let lintCls = mw.ready ? 'is-ok' : 'is-warn';
      if (lint && Array.isArray(lint.checks) && lint.checks.length) {
        const passed = lint.checks.filter((c) => c.ok).length;
        lintText = lint.ok ? `${passed}/${lint.checks.length} 通过` : `${lint.errorCount || 0} 项异常`;
        lintCls = lint.ok ? 'is-ok' : 'is-err';
      }
      statsEl.innerHTML = `
        <div class="mem-stat-cell">
          <div class="mem-stat-val">${formalPages}</div>
          <div class="mem-stat-lbl">L2 正式知识页</div>
        </div>
        <div class="mem-stat-cell">
          <div class="mem-stat-val ${inboxNotes > 0 ? 'is-warn' : ''}">${inboxNotes}</div>
          <div class="mem-stat-lbl">待编纂 inbox 便签</div>
        </div>
        <div class="mem-stat-cell">
          <div class="mem-stat-val">${idxLines}<span style="font-size:11px;font-weight:500;color:var(--text-dim);">/200</span></div>
          <div class="mem-stat-lbl">L1 总目行数</div>
        </div>
        <div class="mem-stat-cell">
          <div class="mem-stat-val ${lintCls}">${escHtml(lintText)}</div>
          <div class="mem-stat-lbl">Wiki 健康校验</div>
        </div>
      `;
    }

    const hooksEl = $('settings-memory-hooks');
    if (hooksEl) {
      const detail = mw.hooksDetail || {};
      const simple = mw.hooks || {};
      const labels = { agy: 'Agy', 'agy-ark': 'Agy·Ark', codex: 'Codex', 'codex-ark': 'Codex·Ark' };
      const keys = Object.keys(detail).length ? Object.keys(detail) : Object.keys(simple);
      hooksEl.innerHTML = keys.map((k) => {
        const d = detail[k];
        const ok = d ? Boolean(d.ok) : Boolean(simple[k]);
        const managed = d ? d.managed : (ok ? 'legacy' : 'none');
        let cls = '';
        let suffix = '未挂载';
        if (ok && managed === 'miko') {
          cls = 'is-miko';
          suffix = isEnabled ? '✓ Miko 托管' : '已暂停';
        } else if (ok) {
          cls = 'is-legacy';
          suffix = '✓ 已挂载 (可升级托管)';
        }
        return `<span class="mem-hook-pill ${cls}"><strong>${escHtml(labels[k] || k)}</strong><span>${escHtml(suffix)}</span></span>`;
      }).join('');
    }

    const lastLogEl = $('settings-memory-last-log');
    if (lastLogEl) {
      const parts = [];
      if (mw.lastCurateAt) parts.push(`上次编纂：${mw.lastCurateAt}`);
      if (mw.lastLogEntry) parts.push(`最新记录：${mw.lastLogEntry}`);
      lastLogEl.textContent = parts.length
        ? parts.join(' · ')
        : '随时触发一次增量编纂整理，或运行 5 项确定性 Lint 检查。';
    }
  }

  async function saveMemoryConfigPatch(patch, okMsg) {
    try {
      const res = await api('/api/memory/config', {
        method: 'POST',
        body: JSON.stringify(patch),
      });
      if (res && res.memoryWiki) {
        state.memoryWiki = res.memoryWiki;
      }
      renderSettingsMemoryPane();
      if (state.activePanel === 'memory') renderMemoryPanel();
      if (okMsg) toast(okMsg);
      return res;
    } catch (e) {
      const msg = String(e.message || e);
      if (msg.includes('404')) {
        toast('共同记忆配置接口需重启 personal-agent-studio.service 后生效');
      } else {
        toast(`保存共同记忆设置失败：${msg}`);
      }
      renderSettingsMemoryPane();
      return null;
    }
  }

  async function renderMemoryPanel(rel = '') {
    const mw = state.memoryWiki;
    const box = $('memory-status-box');
    if (!mw) return;
    updateMemoryNavDot();
    const titleEl = $('memory-panel-title');
    if (titleEl) {
      const folderName = mw.folderName || (mw.root ? mw.root.split('/').filter(Boolean).pop() : '共同记忆');
      titleEl.textContent = `共同记忆 · ${folderName}`;
    }
    const isEnabled = mw.enabled !== undefined ? Boolean(mw.enabled) : Boolean(mw.ready);
    const hookChips = Object.entries(mw.hooks || {})
      .map(([k, ok]) => `<span class="hook-chip">${escHtml(k)}: ${ok ? '✓ 已挂载' : '未配置'}</span>`)
      .join('');
    const statusHtml = isEnabled
      ? (mw.ready
        ? '<span style="color:var(--green);">已开启 · 跨 CLI 共享生效中</span>'
        : '<span style="color:#f59e0b;">已开启 · 待初始化目录</span>')
      : '<span style="color:var(--text-dim);">已关闭（本地记忆文件已保留）</span>';
    box.innerHTML = `
      <div><strong>状态：</strong>${statusHtml}</div>
      <div style="font-size:11px;color:var(--text-dim);margin-top:3px;font-family:var(--mono);">${escHtml(mw.root || '')}</div>
      <div class="memory-hooks-grid">${hookChips}</div>
    `;

    const bar = $('memory-pages-bar');
    bar.innerHTML = '';
    const idxBtn = document.createElement('button');
    idxBtn.className = 'small-btn' + (!rel ? ' active' : '');
    idxBtn.textContent = 'index.md';
    idxBtn.onclick = () => renderMemoryPanel('');
    bar.appendChild(idxBtn);
    (mw.pages || []).forEach((p) => {
      const b = document.createElement('button');
      b.className = 'small-btn' + (rel === p.rel ? ' active' : '');
      b.textContent = p.rel;
      b.onclick = () => renderMemoryPanel(p.rel);
      bar.appendChild(b);
    });

    const view = $('memory-content-view');
    if (!rel) {
      view.innerHTML = renderMarkdown(mw.indexMd || '_Empty_');
      wrapMarkdownTables(view);
    } else {
      try {
        const res = await api(`/api/memory?rel=${encodeURIComponent(rel)}`);
        view.innerHTML = renderMarkdown(res.content || '');
        wrapMarkdownTables(view);
      } catch (e) {
        view.textContent = e.message;
      }
    }
  }

  async function loadFilesTree(explicitRoot = '') {
    const conv = getActiveConv();
    const convId = (conv && conv.id) || '';
    const convCwd = getConvWorkspaceRoot();
    const convChanged = Boolean(convId && state.previewTreeConvId && state.previewTreeConvId !== convId);
    state.previewTreeConvId = convId;
    const root = explicitRoot || (convChanged ? convCwd : (state.previewTreeRoot || convCwd));
    state.previewTreeOpen = true;
    const activeItem = getActivePreviewItem();
    renderFilesPathBar(root);
    if (!activeItem) {
      renderFilesEmptyStage(root);
    } else {
      renderPreviewDrawer({ autoExpandAncestors: false });
    }
    await syncPreviewExplorerForItem(activeItem, false, {
      autoExpandAncestors: false,
      explicitRoot: root,
    });
    syncPreviewExpandButton();
  }

  function getTerminalTheme(themeName) {
    if (themeName === 'light') {
      return {
        background: '#f8f9fb',
        foreground: '#1f2328',
        cursor: '#334155',
        cursorAccent: '#ffffff',
        selectionBackground: 'rgba(51, 65, 85, 0.16)',
        black: '#24292f',
        red: '#cf222e',
        green: '#116329',
        yellow: '#9a6700',
        blue: '#0969da',
        magenta: '#8250df',
        cyan: '#1b7c83',
        white: '#6e7781',
        brightBlack: '#57606a',
        brightRed: '#a40e26',
        brightGreen: '#1a7f37',
        brightYellow: '#bf8700',
        brightBlue: '#218bff',
        brightMagenta: '#a475f9',
        brightCyan: '#3192aa',
        brightWhite: '#8c959f',
      };
    }
    if (themeName === 'cream') {
      return {
        background: '#f5f3ee',
        foreground: '#292524',
        cursor: '#3c3832',
        cursorAccent: '#faf9f6',
        selectionBackground: 'rgba(41, 37, 36, 0.14)',
        black: '#292524',
        red: '#b91c1c',
        green: '#1e6f43',
        yellow: '#9a6700',
        blue: '#2d5b88',
        magenta: '#6d4c9c',
        cyan: '#1d6f73',
        white: '#78716c',
        brightBlack: '#57534e',
        brightRed: '#dc2626',
        brightGreen: '#23824f',
        brightYellow: '#b47b08',
        brightBlue: '#3b6f9e',
        brightMagenta: '#8460b8',
        brightCyan: '#25878c',
        brightWhite: '#a8a29e',
      };
    }
    return {
      background: '#161920',
      foreground: '#e6edf3',
      cursor: '#cbd5e1',
      cursorAccent: '#161920',
      selectionBackground: 'rgba(148, 163, 184, 0.24)',
      black: '#484f58',
      red: '#ff7b72',
      green: '#7ee787',
      yellow: '#f2cc60',
      blue: '#79c0ff',
      magenta: '#d2a8ff',
      cyan: '#76e3ea',
      white: '#c9d1d9',
      brightBlack: '#6e7681',
      brightRed: '#ffa198',
      brightGreen: '#56d364',
      brightYellow: '#e3b341',
      brightBlue: '#a5d6ff',
      brightMagenta: '#e2c5ff',
      brightCyan: '#b3f0ff',
      brightWhite: '#f0f6fc',
    };
  }

  function syncTerminalTheme() {
    if (!state.term) return;
    try {
      state.term.options.theme = getTerminalTheme(state.theme);
    } catch {}
  }

  function setTerminalConnStatus(status) {
    const dot = $('term-conn-dot');
    const txt = $('term-status-text');
    const cls = status === 'connected' ? '' : (status === 'disconnected' ? 'disconnected' : 'connecting');
    if (dot) dot.className = `term-conn-dot${cls ? ' ' + cls : ''}`;
    if (txt) {
      txt.className = `term-status-text${cls ? ' ' + cls : ''}`;
      txt.textContent = status === 'connected' ? '● 已连接' : (status === 'disconnected' ? '● 已断开' : '● 连接中');
    }
  }

  function fitTerminal() {
    if (!state.term || !state.termFit) return;
    const container = $('term-container');
    if (!container || container.clientWidth < 40 || container.clientHeight < 40) return;
    try {
      state.termFit.fit();
      const sz = $('term-size-label');
      if (sz) sz.textContent = `${state.term.cols} × ${state.term.rows}`;
      if (state.termWs && state.termWs.readyState === 1) {
        state.termWs.send(JSON.stringify(['set_size', state.term.rows, state.term.cols]));
      }
    } catch {}
  }

  function ensureTerminal() {
    const conv = getActiveConv();
    const cwd = (conv && conv.cwd) || getCodeDir();
    if (!state.term) {
      const savedFs = parseFloat(localStorage.getItem('pa_term_font') || '12.5');
      const fontSize = [11.5, 12.5, 13.5].includes(savedFs) ? savedFs : 12.5;
      state.term = new Terminal({
        cursorBlink: true,
        cursorStyle: 'bar',
        cursorWidth: 2,
        cursorInactiveStyle: 'outline',
        fontSize,
        lineHeight: 1.32,
        fontFamily: '"JetBrains Mono", "SF Mono", Menlo, Consolas, monospace',
        theme: getTerminalTheme(state.theme),
      });
      state.termFit = new FitAddon.FitAddon();
      state.term.loadAddon(state.termFit);
      const container = $('term-container');
      state.term.open(container);
      state.term.onData((d) => {
        if (state.termWs && state.termWs.readyState === 1) {
          state.termWs.send(JSON.stringify(['stdin', d]));
        }
      });
      if (typeof ResizeObserver !== 'undefined' && container) {
        state.termResizeObs = new ResizeObserver(() => fitTerminal());
        state.termResizeObs.observe(container);
      }
    } else {
      syncTerminalTheme();
    }
    if (!state.termWs || state.termWs.readyState > 1) {
      setTerminalConnStatus('connecting');
      const proto = location.protocol === 'https:' ? 'wss' : 'ws';
      const ws = new WebSocket(`${proto}://${location.host}/ws/term?cwd=${encodeURIComponent(cwd)}`);
      state.termWs = ws;
      ws.onopen = () => {
        if (state.termWs !== ws) return;
        setTerminalConnStatus('connected');
        fitTerminal();
      };
      ws.onmessage = (ev) => {
        if (state.termWs !== ws) return;
        try {
          const msg = JSON.parse(ev.data);
          if (msg[0] === 'stdout') state.term.write(msg[1]);
        } catch {}
      };
      ws.onclose = () => {
        if (state.termWs !== ws) return;
        setTerminalConnStatus('disconnected');
      };
      ws.onerror = () => {
        if (state.termWs !== ws) return;
        setTerminalConnStatus('disconnected');
      };
    }
    setTimeout(() => fitTerminal(), 120);
  }

  function applyIntegrationVisibility() {
    const feishuOn = Boolean(state.integrations && state.integrations.feishu);
    $('btn-quick-feishu')?.classList.toggle('hidden', !feishuOn);
    document.querySelectorAll('.editor-tab[data-panel="feishu"]').forEach((el) => {
      el.classList.toggle('hidden', !feishuOn);
    });
  }

  function initLanguageControls() {
    const i18n = window.MikoI18n;
    if (!i18n) return;
    const fillSelect = (sel, compact) => {
      if (!sel) return;
      sel.innerHTML = '';
      i18n.SUPPORTED_LANGS.forEach((l) => {
        const opt = document.createElement('option');
        opt.value = l.code;
        opt.textContent = compact ? l.code.split('-')[0].toUpperCase() : `${l.flag} ${l.native} (${l.label})`;
        if (l.code === i18n.getLang()) opt.selected = true;
        sel.appendChild(opt);
      });
      sel.onchange = () => {
        i18n.setLang(sel.value);
        const other = sel.id === 'sidebar-lang-select' ? $('settings-lang-select') : $('sidebar-lang-select');
        if (other) other.value = i18n.getLang();
        renderSidebar();
        renderHeaderAndComposer();
        renderMessages(false);
        renderDotJobsTray();
        renderRadarPanel();
        if (typeof renderFleetPanel === 'function' && state.activePanel === 'fleet') renderFleetPanel();
        if (state.activeSettingsTab === 'appearance' && !$('modal-settings')?.classList.contains('hidden')) {
          renderSettingsCliLogosPane();
        }
      };
    };
    fillSelect($('sidebar-lang-select'), true);
    fillSelect($('settings-lang-select'), false);
    i18n.applyDom(document);
  }

  async function saveCliLogoConfig(cliId, patch) {
    try {
      const res = await api('/api/cli-logos', {
        method: 'POST',
        body: JSON.stringify({ cli_id: cliId, ...patch }),
      });
      if (res && res.cliLogoOverrides) {
        state.cliLogoOverrides = res.cliLogoOverrides;
        renderSidebar();
        renderHeaderAndComposer();
        renderSettingsCliLogosPane();
      }
    } catch (err) {
      toast(`Logo update failed: ${err.message}`);
    }
  }

  function renderSettingsCliLogosPane() {
    const box = $('settings-cli-logos-list');
    if (!box) return;
    const t = (k, fb) => (window.MikoI18n ? window.MikoI18n.t(k, fb) : fb);
    box.innerHTML = '';
    const cliIds = (state.cliOrder && state.cliOrder.length) ? state.cliOrder : Object.keys(state.cliProfiles || {});
    if (!cliIds.length) {
      box.innerHTML = '<div class="node-cli-empty">No CLIs discovered yet.</div>';
      return;
    }
    cliIds.forEach((cid) => {
      const prof = (state.cliProfiles && state.cliProfiles[cid]) || { id: cid, name: cid, short: cid };
      const { isOfficial } = resolveCliBrandMeta(cid);
      const ov = (state.cliLogoOverrides && state.cliLogoOverrides[cid]) || {};
      const isMono = Boolean(ov.monochrome);
      const monoColor = ov.monoColor || 'currentColor';

      const row = document.createElement('div');
      row.className = 'cli-logo-row';
      row.innerHTML = `
        <div class="cli-logo-row-left">
          <div class="cli-logo-preview-box">${cliLogoHtml(cid)}</div>
          <div>
            <div class="cli-logo-meta-title">
              <span>${escHtml(prof.name || cid)}</span>
              <span class="cli-origin-badge ${isOfficial ? 'is-official' : 'is-unofficial'}">${escHtml(isOfficial ? t('settings.logo.official', '官方标') : t('settings.logo.unofficial', '非官方蓝标'))}</span>
            </div>
            <div class="cli-logo-meta-sub">${escHtml(cid)}${prof.vendor ? ` · ${escHtml(prof.vendor)}` : ''}</div>
          </div>
        </div>
        <div class="cli-logo-row-controls">
          <label class="small-btn" style="cursor:pointer;">
            ${escHtml(t('settings.logo.upload', '上传图片'))}
            <input type="file" accept="image/*,.svg" class="cli-logo-file-input" style="display:none;" />
          </label>
          <button type="button" class="cli-mono-toggle${isMono ? ' is-on' : ''}">${escHtml(t('settings.logo.mono', '单色'))}</button>
          <div class="cli-logo-swatches"></div>
          <input type="color" class="cli-color-picker" value="${monoColor.startsWith('#') ? escHtml(monoColor) : '#3b82f6'}" title="Custom single color" />
          <button type="button" class="small-btn cli-logo-reset-btn">${escHtml(t('settings.logo.reset', '恢复默认'))}</button>
        </div>
      `;

      const swWrap = row.querySelector('.cli-logo-swatches');
      CLI_MONO_SWATCHES.forEach((sw) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'cli-swatch-btn' + (isMono && monoColor === sw.color ? ' active' : '');
        b.style.background = sw.swatchBg;
        b.title = sw.label;
        b.onclick = () => saveCliLogoConfig(cid, { monochrome: true, monoColor: sw.color });
        swWrap.appendChild(b);
      });

      row.querySelector('.cli-mono-toggle').onclick = () => {
        saveCliLogoConfig(cid, { monochrome: !isMono, monoColor: monoColor || 'currentColor' });
      };

      row.querySelector('.cli-color-picker').onchange = (e) => {
        saveCliLogoConfig(cid, { monochrome: true, monoColor: e.target.value });
      };

      row.querySelector('.cli-logo-file-input').onchange = (e) => {
        const file = e.target.files && e.target.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = async () => {
          try {
            const res = await api('/api/cli-logos/upload', {
              method: 'POST',
              body: JSON.stringify({ cli_id: cid, name: file.name, data: reader.result }),
            });
            if (res && res.cliLogoOverrides) {
              state.cliLogoOverrides = res.cliLogoOverrides;
              renderSidebar();
              renderHeaderAndComposer();
              renderSettingsCliLogosPane();
              toast(`✓ ${prof.short || cid} logo updated`);
            }
          } catch (err) {
            toast(`Upload failed: ${err.message}`);
          }
        };
        reader.readAsDataURL(file);
      };

      row.querySelector('.cli-logo-reset-btn').onclick = () => {
        saveCliLogoConfig(cid, { reset: true });
      };

      box.appendChild(row);
    });
  }

  // ===== ACTIONS & API CALLS =====
  async function loadState() {
    const data = await api('/api/state');
    state.mainConvId = data.mainConvId || 'main-agent';
    if (data.homeDir) state.homeDir = data.homeDir;
    if (data.defaultCodeDir) state.defaultCodeDir = data.defaultCodeDir;
    state.localWorkerEnabled = data.localWorkerEnabled !== false;
    state.cliLogoOverrides = data.cliLogoOverrides || {};
    if (data.integrations) state.integrations = data.integrations;
    if (window.MikoI18n && data.defaultLanguage) {
      window.MikoI18n.initFromServerDefault(data.defaultLanguage);
    }
    initLanguageControls();
    applyIntegrationVisibility();
    state.cliOrder = data.cliOrder || state.cliOrder;
    state.cliProfiles = data.cliProfiles || {};
    state.cliHealth = data.cliHealth || {};
    state.defaultPurposes = data.defaultPurposes || [];
    state.projects = data.projects || [];
    state.conversations = data.conversations || [];
    state.fleetStats = data.fleetStats || state.fleetStats;
    state.todos = data.todos || [];
    state.todoMdPath = data.todoMdPath || '';
    state.watches = data.watches || [];
    state.radarRecent = data.radarRecent || [];
    state.feishuMessages = data.feishuMessages || [];
    state.memoryWiki = data.memoryWiki || null;
    updateMemoryNavDot();
    state.nodes = data.nodes || [];
    state.workerJobs = data.workerJobs || [];
    if (data.worktreeConfig) state.worktreeConfig = data.worktreeConfig;
    state.issues = data.issues || [];
    if (data.issueConfig) state.issueConfig = data.issueConfig;
    updateNodesBadge();
    updateIssuesBadge();
    refreshWorktreesPanel(true);
    if (Array.isArray(data.agyCommands) && data.agyCommands.length) {
      state.agyCommands = data.agyCommands;
    }
    state.pendingPermissions = data.pendingPermissions || [];
    state.queues = data.queues || {};
    if (data.dotDispatchConfig) state.dotDispatchConfig = data.dotDispatchConfig;
    state.dotBgJobs = data.dotBgJobs || [];
    state.dotRecentDone = data.dotRecentDone || [];
    if (Array.isArray(data.dotSeenDoneIds)) {
      applyServerSeenDoneIds(data.dotSeenDoneIds, { migrateLocal: true });
    }
    state.frontdeskBusy = Boolean(data.frontdeskBusy);

    populateStaticSelects();
    renderSidebar();
    renderTodos();
    if (state.activeConvId === DRAFT_CONV_ID && state.draftSession) {
      renderHeaderAndComposer();
      renderMessages(false);
      return;
    }
    if (!state.conversations.some((c) => c.id === state.activeConvId)) {
      state.activeConvId = state.mainConvId;
    }
    await selectConversation(state.activeConvId);
  }

  function populateStaticSelects() {
    const fillPurp = (sel) => {
      sel.innerHTML = '';
      state.defaultPurposes.forEach((p) => {
        const o = document.createElement('option');
        o.value = p.id;
        o.textContent = p.label;
        sel.appendChild(o);
      });
    };
    const fillCli = (sel) => {
      sel.innerHTML = '';
      state.cliOrder.forEach((cid) => {
        const o = document.createElement('option');
        o.value = cid;
        o.textContent = (state.cliProfiles[cid] || {}).name || cid;
        sel.appendChild(o);
      });
    };
    fillPurp($('disp-purpose'));
    fillPurp($('todo-new-purpose'));
    fillCli($('todo-new-cli'));
  }

  function openImageLightbox(src) {
    const lb = $('img-lightbox');
    const img = $('img-lightbox-img');
    if (!lb || !img || !src) return;
    img.src = src;
    lb.classList.remove('hidden');
  }

  function sendWatchConv(convId) {
    if (state.ws && state.ws.readyState === 1) {
      try {
        state.ws.send(JSON.stringify({ type: 'watch_conv', conv_id: convId || '' }));
      } catch {}
    }
  }

  async function selectConversation(convId, opts = {}) {
    hideSelectionPopover();
    if (convId !== state.mainConvId) resetDotStreamRunner();
    if (convId === DRAFT_CONV_ID) {
      createInstantSession();
      sendWatchConv('');
      syncSideChatForParent(DRAFT_CONV_ID);
      return;
    }
    if (state.activeConvId && state.activeConvId !== DRAFT_CONV_ID && !state.loadingConv) {
      cacheConvMessages(state.activeConvId);
    }
    saveCurrentInputDraft();

    const reqSeq = ++state.selectReqSeq;
    state.activeConvId = convId;
    state.loadingEarlier = false;

    const knownConv = state.conversations.find((c) => c.id === convId);
    logClientEvent('ui.select_conv', {
      conv_id: convId,
      status: knownConv?.status || '',
      cli_type: knownConv?.cli_type || '',
      had_cache: Boolean(state.convMsgCache.has(convId)),
    });
    const knownRunning = Boolean(knownConv && !knownConv.is_main && isRunningStatus(knownConv.status));
    if (state.activePanel === 'files') {
      loadFilesTree();
    }
    if (opts.revealInSidebar && knownConv && !knownConv.is_main) {
      ensureConvVisibleInSidebar(knownConv, { switchToCli: true });
      if (isInactiveSession(knownConv)) {
        state.groupMode = 'inactive';
        document.querySelectorAll('.group-tab').forEach((b) => {
          b.classList.toggle('active', b.dataset.mode === 'inactive');
        });
      }
    }

    // INSTANT 0ms UI switch: preserve cached messages AND live streaming blocks / To-Do steps so
    // switching back to a running session never blanks out the active progress while hydrating!
    const cached = state.convMsgCache.get(convId);
    if (cached) {
      state.activeMessages = cached.messages || [];
      state.hasMoreMessages = Boolean(cached.hasMore);
      state.oldestMsgCursor = cached.oldestCursor || null;
      state.totalMsgCount = cached.totalCount || state.activeMessages.length;
      state.streamingBlocks = (knownRunning && Array.isArray(cached.streamingBlocks) && cached.streamingBlocks.length)
        ? cached.streamingBlocks
        : null;
      state.externalRunning = !state.streamingBlocks && Boolean(knownRunning && (cached.externalRunning || knownConv?.status === 'running'));
      state.loadingConv = false;
    } else {
      state.activeMessages = [];
      state.hasMoreMessages = false;
      state.oldestMsgCursor = null;
      state.totalMsgCount = 0;
      state.streamingBlocks = null;
      state.externalRunning = Boolean(knownRunning && knownConv?.status === 'running');
      state.loadingConv = true;
    }

    // Immediately highlight sidebar row (O(1) DOM class toggle when filter didn't change!), update topbar/composer BEFORE waiting on HTTP!
    if (opts.revealInSidebar) {
      renderSidebar();
      requestAnimationFrame(() => {
        document.querySelector('#sidebar-scroll .conv-item.active')?.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      });
    } else {
      $('main-agent-card')?.classList.toggle('active', convId === state.mainConvId);
      $('btn-new-dispatch')?.classList.remove('active');
      $('btn-compact-new-session')?.classList.remove('active');
      document.querySelectorAll('#sidebar-scroll .conv-item.active').forEach((n) => n.classList.remove('active'));
      const hitRow = document.querySelector(`#sidebar-scroll .conv-item[data-conv-id="${CSS.escape(convId)}"]`);
      if (hitRow) hitRow.classList.add('active');
    }
    renderHeaderAndComposer();
    renderMessages(true, false, true);
    restoreInputDraft(convId);
    sendWatchConv(convId);
    syncSideChatForParent(convId);

    // Fetch ONLY the latest 6 messages (fills screen fast; older turns load on demand when scrolling up!)
    let data;
    try {
      data = await api(`/api/conversations/${convId}?limit=${INITIAL_MSG_LIMIT}`);
    } catch (e) {
      if (state.selectReqSeq !== reqSeq || state.activeConvId !== convId) return;
      state.loadingConv = false;
      renderMessages(false);
      toast(`加载会话失败：${e.message}`);
      return;
    }
    // Discard stale response if user already clicked another conversation!
    if (state.selectReqSeq !== reqSeq || state.activeConvId !== convId) return;

    const idx = state.conversations.findIndex((c) => c.id === convId);
    if (idx >= 0) state.conversations[idx] = data.conversation;
    else state.conversations.push(data.conversation);

    if (opts.revealInSidebar && !knownConv && data.conversation && !data.conversation.is_main) {
      ensureConvVisibleInSidebar(data.conversation, { switchToCli: true });
      if (isInactiveSession(data.conversation)) {
        state.groupMode = 'inactive';
        document.querySelectorAll('.group-tab').forEach((b) => {
          b.classList.toggle('active', b.dataset.mode === 'inactive');
        });
      }
    }

    const msgs = data.messages || [];
    const last = msgs[msgs.length - 1];
    state.loadingConv = false;
    state.hasMoreMessages = Boolean(data.hasMore);
    state.oldestMsgCursor = data.oldestCursor || null;
    state.totalMsgCount = data.totalCount || msgs.length;
    if (data.conversation && data.conversation.is_main) {
      if (Array.isArray(data.dotSeenDoneIds)) {
        applyServerSeenDoneIds(data.dotSeenDoneIds);
      }
      applyDotBgJobsState(
        Array.isArray(data.dotBgJobs) ? data.dotBgJobs : undefined,
        typeof data.frontdeskBusy === 'boolean' ? data.frontdeskBusy : undefined,
        { nextRecentDone: Array.isArray(data.dotRecentDone) ? data.dotRecentDone : undefined },
      );
    }
    state.queues[convId] = Array.isArray(data.queue) ? data.queue : [];
    state.composerRunModeOverride = null;
    state.editingQueueItemId = null;
    if (last && last.streaming) {
      state.streamingBlocks = last.blocks || [];
      state.activeMessages = msgs.slice(0, -1);
      state.externalRunning = false;
    } else {
      state.streamingBlocks = null;
      state.activeMessages = msgs;
      state.externalRunning = Boolean(data.externalRunning);
    }
    cacheConvMessages(convId);

    if (data.conversation.unread) {
      patchConversation(convId, { unread: false });
    }
    renderSidebar();
    renderHeaderAndComposer();
    renderMessages(true, false, !cached);
    scheduleFetchPromptSuggestion(convId);

    // If the latest 6 messages are short and don't fill the viewport yet while more exist, auto-pull one batch to fill the screen!
    requestAnimationFrame(() => {
      if (state.activeConvId !== convId || !state.hasMoreMessages || state.loadingEarlier) return;
      const stream = $('chat-stream');
      if (stream && stream.scrollHeight <= stream.clientHeight + 60) {
        loadEarlierMessages({ keepBottom: true });
      }
    });
  }

  async function patchConversation(convId, patch) {
    if (convId === DRAFT_CONV_ID && state.draftSession) {
      const next = { ...state.draftSession, ...patch };
      if (patch.cli_type && !patch.model_id) {
        const prof = state.cliProfiles[patch.cli_type];
        if (prof && prof.default_model) next.model_id = prof.default_model;
      }
      if (Object.prototype.hasOwnProperty.call(patch, 'project_prefix')) {
        const pref = (patch.project_prefix || '').trim().replace(/^\[|\]$/g, '');
        next.project_prefix = pref;
        next.title = pref ? `[${pref}] New Session` : 'New Session';
      }
      state.draftSession = next;
      renderHeaderAndComposer();
      renderMessages(false);
      return;
    }

    // Optimistic instant update + mutation sequence bump so NO in-flight resyncLiveState
    // can ever overwrite a just-clicked Pin / Archive / Rename / Unread action!
    state.convMutationSeq += 1;
    const idxBefore = state.conversations.findIndex((c) => c.id === convId);
    const prevSnap = idxBefore >= 0 ? { ...state.conversations[idxBefore] } : null;
    if (prevSnap) {
      const optimistic = { ...prevSnap, ...patch };
      if (patch.pinned && !prevSnap.pinned) {
        const minOrder = state.conversations
          .filter((c) => !c.is_main && c.pinned)
          .reduce((acc, c) => Math.min(acc, Number(c.pin_order || 0)), 1);
        optimistic.pin_order = minOrder - 1;
      } else if (patch.archived) {
        optimistic.pinned = false;
        optimistic.pin_order = 0;
      }
      state.conversations[idxBefore] = optimistic;
      renderSidebar();
      if (convId === state.activeConvId) renderHeaderAndComposer();
    }

    let res;
    try {
      res = await api(`/api/conversations/${convId}`, { method: 'PATCH', body: JSON.stringify(patch) });
    } catch (e) {
      if (prevSnap) {
        const rollbackIdx = state.conversations.findIndex((c) => c.id === convId);
        if (rollbackIdx >= 0) state.conversations[rollbackIdx] = prevSnap;
        renderSidebar();
        if (convId === state.activeConvId) renderHeaderAndComposer();
      }
      toast(`更新失败：${e.message}`);
      return;
    }

    state.convMutationSeq += 1;
    const idx = state.conversations.findIndex((c) => c.id === convId);
    if (idx >= 0) state.conversations[idx] = res.conversation;
    renderSidebar();
    if (convId === state.activeConvId) renderHeaderAndComposer();
    if (Object.prototype.hasOwnProperty.call(patch, 'pinned')) {
      toast(res.conversation.pinned ? '📌 已置顶该对话' : '已取消置顶');
    } else if (Object.prototype.hasOwnProperty.call(patch, 'archived')) {
      toast(res.conversation.archived ? `已归档「${res.conversation.title}」` : `已取消归档「${res.conversation.title}」`);
    } else if (Object.prototype.hasOwnProperty.call(patch, 'unread') && Object.keys(patch).length === 1) {
      if (patch.unread) toast('已标为未读');
    } else if (Object.prototype.hasOwnProperty.call(patch, 'title') && Object.keys(patch).length === 1) {
      toast('已重命名会话');
    }
  }

  async function deleteConversation(convId) {
    const target = state.conversations.find((c) => c.id === convId);
    try {
      await api(`/api/conversations/${convId}`, { method: 'DELETE' });
      state.conversations = state.conversations.filter((c) => c.id !== convId);
      if (state.activeConvId === convId) await selectConversation(state.mainConvId);
      else renderSidebar();
      if (target) toast(`已删除「${target.title}」`);
    } catch (e) {
      toast(e.message);
    }
  }

  function ensureConvVisibleInSidebar(conv, { switchToCli = false } = {}) {
    if (!conv || conv.is_main || conv.is_side_chat) return;
    if (switchToCli && conv.cli_type) {
      state.selectedCliFilter = conv.cli_type;
    } else if (state.selectedCliFilter !== 'all' && conv.cli_type && state.selectedCliFilter !== conv.cli_type) {
      state.selectedCliFilter = conv.cli_type;
    }
    if (state.groupMode === 'inactive') {
      state.groupMode = 'purpose';
      document.querySelectorAll('.group-tab').forEach((b) => {
        b.classList.toggle('active', b.dataset.mode === 'purpose');
      });
    }
    const searchEl = $('conv-search');
    if (searchEl && searchEl.value.trim()) {
      searchEl.value = '';
    }
    const sbScroll = $('sidebar-scroll');
    if (sbScroll) sbScroll.scrollTop = 0;
  }

  // ===== ATTACHMENTS (IMAGES + FILES) & CLI-AWARE SLASH (/) + MENTION (@) ENGINE =====
  const CODEX_SLASH_COMMANDS = [
    { name: 'review', description: '代码审查 · 用 Codex Review 检查当前仓库未提交改动' },
    { name: 'goal', description: '目标模式 · 启用 --enable goals 持续自主推进直到验收完成' },
    { name: 'plan', description: '计划模式 · 只读调研代码并输出分步实施计划' },
    { name: 'side', description: '侧边聊天 · 打开当前会话专属侧边追问抽屉' },
    { name: 'fork', description: '创建聊天分支 · 基于当前上下文新开独立分支 Session' },
    { name: 'init', description: '初始化 · 检查当前仓库并生成/完善 AGENTS.md 指令文件' },
    { name: 'compact', description: '压缩上下文 · 提炼当前对话核心进展与待办以压缩上下文' },
    { name: 'mcp', description: 'MCP 状态 · 实时查看当前 Codex 已启用的 MCP 服务器' },
    { name: 'fast', description: '快速模式 · 开启/关闭 Codex fast_mode 加速响应' },
    { name: 'archive', description: '归档 · 将当前对话移入归档列表' },
  ];

  const DOT_MAIN_SLASH_COMMANDS = [
    { name: 'dispatch', description: '派发新子 Agent Session（可选 CLI / 模型 / 目录）' },
    { name: 'digest', description: '汇总近期后台任务结果为一张多标签切换卡片' },
    { name: 'goal', description: '派发持续自主推进的 Goal 目标任务（Agy/Codex）' },
    { name: 'radar', description: '立即巡检最新论文与开源仓库并深度总结' },
    { name: 'feishu', description: '只读拉取并同步最新飞书消息记录' },
    { name: 'todo', description: '打开右侧统一 TODO 进度面板' },
  ];

  function isCodexCli(cliType) {
    return cliType === 'codex' || cliType === 'codex-ark';
  }

  function slashIconSvg(name) {
    const s = 'width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"';
    if (name === 'goal') return `<svg ${s}><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/></svg>`;
    if (name === 'plan') return `<svg ${s}><path d="M9 18h6"/><path d="M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V16h8v-1.3A7 7 0 0 0 12 2z"/></svg>`;
    if (name === 'review') return `<svg ${s}><circle cx="6" cy="6" r="3"/><circle cx="18" cy="18" r="3"/><path d="M8.5 6H16a2 2 0 0 1 2 2v7"/><path d="M6 9v9"/></svg>`;
    if (name === 'fork') return `<svg ${s}><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M6 8.5v2a4 4 0 0 0 4 4h4a4 4 0 0 0 4-4v-2"/><path d="M12 14.5V16"/></svg>`;
    if (name === 'side') return `<svg ${s}><rect x="3" y="4" width="18" height="16" rx="2.5"/><line x1="15" y1="4" x2="15" y2="20"/></svg>`;
    if (name === 'compact') return `<svg ${s}><path d="m7 4 5 5 5-5"/><path d="m7 20 5-5 5 5"/></svg>`;
    if (name === 'mcp') return `<svg ${s}><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>`;
    if (name === 'fast' || name === 'boost' || name === 'dispatch') return `<svg ${s}><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>`;
    if (name === 'archive') return ICONS.archive;
    if (name === 'init') return `<svg ${s}><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>`;
    if (name === 'schedule') return `<svg ${s}><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>`;
    if (name === 'browser') return `<svg ${s}><circle cx="12" cy="12" r="9"/><path d="M2.5 12h19"/><path d="M12 3a14 14 0 0 1 0 18"/></svg>`;
    if (name === 'grill-me') return `<svg ${s}><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>`;
    if (name === 'teamwork') return `<svg ${s}><circle cx="12" cy="5" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M12 7.5V12m0 0-5 3.5m5-3.5 5 3.5"/></svg>`;
    return `<svg ${s}><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>`;
  }

  function mentionIconSvg(type) {
    const s = 'width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"';
    if (type === 'rule' || type === 'rules-nav') return `<svg ${s}><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/><path d="M9 7h6"/></svg>`;
    if (type === 'conversation' || type === 'convs-nav') return `<svg ${s}><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>`;
    if (type === 'folder') return `<svg ${s}><path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/></svg>`;
    if (type === 'upload') return `<svg ${s}><path d="m21.44 11.05-9.19 9.19a6 6 0 0 1-8.49-8.49l8.57-8.57A4 4 0 1 1 18 8.84l-8.59 8.57a2 2 0 0 1-2.83-2.83l8.49-8.48"/></svg>`;
    if (type === 'goal') return slashIconSvg('goal');
    if (type === 'plan') return slashIconSvg('plan');
    return `<svg ${s}><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/></svg>`;
  }

  function makeInlineMentionChip(info, editorEl = $('prompt-input')) {
    const chip = document.createElement('span');
    chip.className = 'inline-mention-chip';
    chip.contentEditable = 'false';
    chip.dataset.mention = JSON.stringify(info);
    chip.title = info.path || info.label || '';
    const ico = info.type === 'file' ? getFileIconHtml(info.label || info.path) : mentionIconSvg(info.type);
    chip.innerHTML = `${ico}<span class="iq-text">${escHtml(info.label || info.rel || '')}</span><button class="iq-rm" type="button" tabindex="-1" title="移除引用">×</button>`;
    chip.querySelector('.iq-rm').addEventListener('mousedown', (e) => { e.preventDefault(); e.stopPropagation(); });
    chip.querySelector('.iq-rm').addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      chip.remove();
      normalizeEditorEmpty(editorEl);
      saveCurrentInputDraft();
      editorEl?.focus();
    });
    return chip;
  }

  function renderAttachmentStrip() {
    const strip = $('attachment-strip');
    if (!strip) return;
    const conv = getActiveConv();
    const isCodex = Boolean(conv && !conv.is_main && isCodexCli(conv.cli_type));
    const activeModes = [];
    if (isCodex && state.codexModes.goal) activeModes.push({ key: 'goal', cls: 'is-goal', label: '🎯 Goal 持续目标模式' });
    if (isCodex && state.codexModes.plan) activeModes.push({ key: 'plan', cls: 'is-plan', label: '💡 计划模式（只读规划）' });
    if (isCodex && state.codexModes.fast) activeModes.push({ key: 'fast', cls: '', label: '⚡ 快速模式' });

    const total = state.pendingImages.length + state.pendingFiles.length + activeModes.length;
    strip.classList.toggle('hidden', total === 0);
    strip.innerHTML = '';
    if (!total) return;

    activeModes.forEach((m) => {
      const chip = document.createElement('div');
      chip.className = `att-mode-chip ${m.cls}`;
      chip.innerHTML = `<span>${escHtml(m.label)}</span><button type="button" class="att-chip-rm" title="关闭该模式">×</button>`;
      chip.querySelector('.att-chip-rm').onclick = () => {
        state.codexModes[m.key] = false;
        renderAttachmentStrip();
      };
      strip.appendChild(chip);
    });

    state.pendingImages.forEach((img, idx) => {
      const box = document.createElement('div');
      box.className = 'att-img-box';
      const src = `data:${img.mimeType || 'image/png'};base64,${img.data}`;
      box.innerHTML = `<img src="${src}" alt="${escHtml(img.name || 'image')}" /><button type="button" class="att-rm-btn" title="移除图片">×</button>`;
      box.querySelector('img').onclick = () => openImageLightbox(src);
      box.querySelector('.att-rm-btn').onclick = (e) => {
        e.stopPropagation();
        state.pendingImages.splice(idx, 1);
        renderAttachmentStrip();
      };
      strip.appendChild(box);
    });

    state.pendingFiles.forEach((f, idx) => {
      const chip = document.createElement('div');
      chip.className = f.uploading ? 'att-file-chip is-uploading' : 'att-file-chip';
      if (f.uploadId) chip.dataset.uploadId = f.uploadId;
      chip.title = f.uploading ? `正在上传 ${f.name}...` : f.path;
      const pctHtml = f.uploading
        ? `<em class="att-chip-pct">${typeof f.progress === 'number' && f.progress > 0 ? `${f.progress}%` : '上传中'}</em>`
        : '';
      chip.innerHTML = `${getFileIconHtml(f.name)}<span>${escHtml(f.name)}</span>${pctHtml}<button type="button" class="att-chip-rm" title="${f.uploading ? '取消上传' : '移除文件'}">×</button>`;
      chip.querySelector('.att-chip-rm').onclick = () => {
        if (f.uploading && typeof f.abort === 'function') {
          f.cancelled = true;
          f.abort();
        }
        const curIdx = state.pendingFiles.indexOf(f);
        if (curIdx >= 0) state.pendingFiles.splice(curIdx, 1);
        renderAttachmentStrip();
      };
      strip.appendChild(chip);
    });
  }

  function readFileAsBase64(file) {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onload = () => {
        const res = String(reader.result || '');
        const comma = res.indexOf(',');
        resolve(comma >= 0 ? res.slice(comma + 1) : res);
      };
      reader.onerror = () => reject(new Error('读取文件失败'));
      reader.readAsDataURL(file);
    });
  }

  function compressImageFile(file) {
    return new Promise((resolve, reject) => {
      const url = URL.createObjectURL(file);
      const img = new Image();
      img.onload = () => {
        URL.revokeObjectURL(url);
        const maxDim = 2048;
        let w = img.naturalWidth || img.width;
        let h = img.naturalHeight || img.height;
        if (w > maxDim || h > maxDim) {
          const scale = maxDim / Math.max(w, h);
          w = Math.round(w * scale);
          h = Math.round(h * scale);
        }
        const canvas = document.createElement('canvas');
        canvas.width = w;
        canvas.height = h;
        canvas.getContext('2d').drawImage(img, 0, 0, w, h);
        const outMime = file.type === 'image/png' && file.size < 1800000 ? 'image/png' : 'image/jpeg';
        const dataUrl = canvas.toDataURL(outMime, 0.88);
        const base64 = dataUrl.slice(dataUrl.indexOf(',') + 1);
        resolve({ mimeType: outMime, data: base64, name: file.name || 'image.png' });
      };
      img.onerror = () => {
        URL.revokeObjectURL(url);
        reject(new Error('解析图片失败'));
      };
      img.src = url;
    });
  }

  let _uploadSeq = 0;

  function uploadAttachmentStreaming(file, onProgress) {
    const xhr = new XMLHttpRequest();
    const promise = new Promise((resolve, reject) => {
      const fname = file.name || 'attachment.bin';
      xhr.open('POST', `/api/uploads?name=${encodeURIComponent(fname)}`, true);
      xhr.withCredentials = true;
      xhr.setRequestHeader('Content-Type', 'application/octet-stream');
      xhr.setRequestHeader('X-File-Name', encodeURIComponent(fname));
      xhr.upload.onprogress = (ev) => {
        if (typeof onProgress === 'function' && ev.lengthComputable && ev.total > 0) {
          onProgress(Math.min(99, Math.round((ev.loaded / ev.total) * 100)), ev.loaded, ev.total);
        }
      };
      xhr.onload = () => {
        if (xhr.status === 401) {
          window.location.href = '/login';
          reject(new Error('Unauthorized'));
          return;
        }
        let data = {};
        try {
          data = JSON.parse(xhr.responseText || '{}');
        } catch {
          data = {};
        }
        if (xhr.status >= 200 && xhr.status < 300 && data.ok && data.path) {
          resolve(data);
        } else {
          reject(new Error(data.error || `上传失败 (${xhr.status})`));
        }
      };
      xhr.onerror = () => reject(new Error('网络错误，上传中断'));
      xhr.onabort = () => reject(Object.assign(new Error('已取消上传'), { aborted: true }));
      xhr.send(file);
    });
    return { promise, abort: () => xhr.abort() };
  }

  function startStreamingFileUpload(file) {
    const uploadId = `up_${++_uploadSeq}`;
    const entry = {
      uploadId,
      path: '',
      name: file.name || 'attachment.bin',
      size: file.size || 0,
      uploading: true,
      progress: 0,
      cancelled: false,
      abort: null,
    };
    state.pendingFiles.push(entry);
    renderAttachmentStrip();

    const { promise, abort } = uploadAttachmentStreaming(file, (pct) => {
      if (entry.progress === pct) return;
      entry.progress = pct;
      const pctEl = document.querySelector(`.att-file-chip[data-upload-id="${uploadId}"] .att-chip-pct`);
      if (pctEl) pctEl.textContent = `${pct}%`;
    });
    entry.abort = abort;

    return promise
      .then((up) => {
        if (entry.cancelled) return;
        entry.path = up.path;
        entry.name = up.name || file.name || 'attachment.bin';
        entry.size = up.size || file.size || 0;
        entry.uploading = false;
        entry.progress = 100;
        entry.abort = null;
        renderAttachmentStrip();
      })
      .catch((err) => {
        const idx = state.pendingFiles.indexOf(entry);
        if (idx >= 0) state.pendingFiles.splice(idx, 1);
        renderAttachmentStrip();
        if (!entry.cancelled && !err?.aborted) {
          toast(`添加附件失败：${err?.message || '未知错误'}`);
        }
      });
  }

  async function addAttachmentFiles(fileList) {
    const files = Array.from(fileList || []);
    if (!files.length) return;
    for (const file of files) {
      try {
        if (file.type && file.type.startsWith('image/')) {
          if (state.pendingImages.length >= 6) {
            toast('单次最多附加 6 张图片');
            break;
          }
          try {
            let imgObj;
            if (file.size > 2 * 1024 * 1024) {
              imgObj = await compressImageFile(file);
            } else {
              const data = await readFileAsBase64(file);
              imgObj = { mimeType: file.type || 'image/png', data, name: file.name || 'pasted-image.png' };
            }
            state.pendingImages.push(imgObj);
            renderAttachmentStrip();
            continue;
          } catch {
            // Fall through to streaming file upload for non-browser-decodable image formats (e.g. EXR/TIFF/HEIC)
          }
        }
        startStreamingFileUpload(file);
      } catch (e) {
        toast(`添加附件失败：${e.message}`);
      }
    }
    $('prompt-input')?.focus();
  }

  // ----- Live Slash (/) and Mention (@) Autocomplete Engine -----
  const cmdMenu = {
    open: false,
    trigger: null, // '/' | '@'
    subMode: null, // null | 'rules' | 'conversations'
    query: '',
    items: [],
    activeIdx: 0,
    anchorNode: null,
    startOffset: 0,
    endOffset: 0,
    searchTimer: null,
    reqSeq: 0,
  };

  function closeCmdMenu() {
    cmdMenu.open = false;
    cmdMenu.trigger = null;
    cmdMenu.subMode = null;
    cmdMenu.items = [];
    cmdMenu.activeIdx = 0;
    clearTimeout(cmdMenu.searchTimer);
    $('composer-cmd-menu')?.classList.add('hidden');
  }

  function detectComposerTrigger() {
    const ed = $('prompt-input');
    const sel = window.getSelection();
    if (!ed || !sel || !sel.rangeCount || !sel.isCollapsed) return null;
    const range = sel.getRangeAt(0);
    if (!ed.contains(range.commonAncestorContainer)) return null;
    const node = range.startContainer;
    if (node.nodeType !== Node.TEXT_NODE) return null;
    const before = (node.nodeValue || '').slice(0, range.startOffset);
    const m = before.match(/(?:^|[\s\u00A0])([/@])([^\s\u00A0]*)$/);
    if (!m) return null;
    const trigger = m[1];
    const query = m[2] || '';
    const startOffset = range.startOffset - query.length - 1;
    if (trigger === '/' && startOffset > 0 && before[startOffset - 1] !== '\n') {
      return null;
    }
    return { trigger, query, node, startOffset, endOffset: range.startOffset };
  }

  function replaceActiveTrigger(replacementNode, appendSpace = true) {
    const ed = $('prompt-input');
    if (!ed) return;
    ed.focus();
    const sel = window.getSelection();
    const range = document.createRange();
    if (cmdMenu.anchorNode && ed.contains(cmdMenu.anchorNode)) {
      const len = cmdMenu.anchorNode.nodeValue?.length || 0;
      range.setStart(cmdMenu.anchorNode, Math.min(cmdMenu.startOffset, len));
      range.setEnd(cmdMenu.anchorNode, Math.min(cmdMenu.endOffset, len));
      range.deleteContents();
    } else {
      range.selectNodeContents(ed);
      range.collapse(false);
    }
    if (replacementNode) {
      range.insertNode(replacementNode);
      range.setStartAfter(replacementNode);
      range.collapse(true);
      if (appendSpace) {
        const sp = document.createTextNode('\u00A0');
        range.insertNode(sp);
        range.setStartAfter(sp);
        range.collapse(true);
      }
    }
    if (sel) {
      sel.removeAllRanges();
      sel.addRange(range);
    }
    editorSavedRanges.set(ed, range.cloneRange());
    normalizeEditorEmpty(ed);
    saveCurrentInputDraft();
  }

  function renderCmdMenu() {
    const box = $('composer-cmd-menu');
    if (!box) return;
    if (!cmdMenu.open) {
      box.classList.add('hidden');
      return;
    }
    box.classList.remove('hidden');
    box.innerHTML = '';

    if (cmdMenu.trigger === '@' && cmdMenu.subMode) {
      const head = document.createElement('div');
      head.className = 'cmd-sub-head';
      head.innerHTML = `<button class="cmd-back-btn" type="button">← 返回</button><span>${cmdMenu.subMode === 'rules' ? 'Rules 规则文件' : 'Conversations 历史对话'}</span>`;
      head.querySelector('.cmd-back-btn').onmousedown = (e) => e.preventDefault();
      head.querySelector('.cmd-back-btn').onclick = () => {
        cmdMenu.subMode = null;
        cmdMenu.activeIdx = 0;
        refreshMentionItems();
      };
      box.appendChild(head);
    }

    if (!cmdMenu.items.length) {
      const empty = document.createElement('div');
      empty.className = 'cmd-empty';
      empty.textContent = cmdMenu.trigger === '/' ? '没有匹配的指令' : '没有匹配的文件或功能';
      box.appendChild(empty);
      return;
    }

    cmdMenu.activeIdx = Math.max(0, Math.min(cmdMenu.activeIdx, cmdMenu.items.length - 1));
    cmdMenu.items.forEach((item, idx) => {
      if (item.sectionLabel) {
        const lbl = document.createElement('div');
        lbl.className = 'cmd-section-label';
        lbl.textContent = item.sectionLabel;
        box.appendChild(lbl);
      } else if (item.dividerBefore && idx > 0) {
        const div = document.createElement('div');
        div.className = 'cmd-divider';
        box.appendChild(div);
      }
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'cmd-item' + (idx === cmdMenu.activeIdx ? ' active' : '');
      btn.innerHTML = `
        <span class="cmd-icon">${item.icon}</span>
        <span class="cmd-name">${escHtml(item.name)}</span>
        <span class="cmd-desc">${escHtml(item.desc || '')}</span>
      `;
      btn.onmousedown = (e) => e.preventDefault();
      btn.onmouseenter = () => {
        cmdMenu.activeIdx = idx;
        box.querySelectorAll('.cmd-item').forEach((el, j) => el.classList.toggle('active', j === idx));
      };
      btn.onclick = () => selectCmdMenuItem(item);
      box.appendChild(btn);
    });

    const activeEl = box.querySelector('.cmd-item.active');
    if (activeEl) activeEl.scrollIntoView({ block: 'nearest' });
  }

  async function runInstantCodexSlash(cmdName, restText = '') {
    const conv = getActiveConv();
    if (!conv || conv.is_main) return false;
    if (cmdName === 'side') {
      openSideChatForActive();
      return true;
    }
    if (cmdName === 'archive') {
      await patchConversation(conv.id, { archived: true });
      toast('已归档当前对话');
      return true;
    }
    if (cmdName === 'fast') {
      state.codexModes.fast = !state.codexModes.fast;
      renderAttachmentStrip();
      toast(state.codexModes.fast ? '⚡ 已开启 Codex 快速模式 (fast_mode)' : '已关闭快速模式，恢复标准速度');
      return true;
    }
    if (cmdName === 'goal') {
      state.codexModes.goal = true;
      renderAttachmentStrip();
      toast('🎯 已启用 Goal 目标持续推进模式（--enable goals）');
      return !restText;
    }
    if (cmdName === 'plan') {
      state.codexModes.plan = true;
      renderAttachmentStrip();
      toast('💡 已启用计划模式（只读调研规划，不改文件）');
      return !restText;
    }
    if (cmdName === 'mcp') {
      toast('正在查询 Codex MCP 服务器状态...');
      try {
        const res = await api(`/api/codex/mcp?cli_type=${encodeURIComponent(conv.cli_type || 'codex')}`);
        const list = res.servers || [];
        if (!list.length) toast('当前 Codex 未配置任何 MCP 服务器');
        else toast(`MCP (${conv.cli_type}): ` + list.map((s) => `${s.name}(${s.status})`).join(' · '));
      } catch (e) {
        toast(`查询 MCP 失败：${e.message}`);
      }
      return true;
    }
    if (cmdName === 'fork') {
      if (conv.is_draft) {
        toast('当前为新建草稿，发送消息后即可创建分支');
        return true;
      }
      try {
        const res = await api(`/api/conversations/${conv.id}/fork`, { method: 'POST' });
        if (res.conversation) {
          toast(`🌿 已基于当前上下文创建分支：${res.conversation.title}`);
          await selectConversation(res.conversation.id, { revealInSidebar: true });
        }
      } catch (e) {
        toast(`创建分支失败：${e.message}`);
      }
      return true;
    }
    return false;
  }

  async function selectCmdMenuItem(item) {
    if (!item) return;
    if (item.kind === 'slash') {
      const conv = getActiveConv();
      if (conv && !conv.is_main && isCodexCli(conv.cli_type)) {
        if (['side', 'archive', 'fast', 'mcp', 'fork', 'goal', 'plan'].includes(item.name)) {
          replaceActiveTrigger(null, false);
          closeCmdMenu();
          await runInstantCodexSlash(item.name, '');
          return;
        }
      }
      replaceActiveTrigger(document.createTextNode(`/${item.name}`), true);
      closeCmdMenu();
      return;
    }
    if (item.kind === 'codex-mode') {
      replaceActiveTrigger(null, false);
      closeCmdMenu();
      state.codexModes[item.modeKey] = true;
      renderAttachmentStrip();
      toast(item.modeKey === 'goal' ? '🎯 已启用 Goal 目标持续推进模式（--enable goals）' : '💡 已启用计划模式（只读规划）');
      return;
    }
    if (item.kind === 'upload-files') {
      replaceActiveTrigger(null, false);
      closeCmdMenu();
      $('composer-file-input')?.click();
      return;
    }
    if (item.kind === 'rules-nav') {
      cmdMenu.subMode = 'rules';
      cmdMenu.activeIdx = 0;
      refreshMentionItems();
      return;
    }
    if (item.kind === 'convs-nav') {
      cmdMenu.subMode = 'conversations';
      cmdMenu.activeIdx = 0;
      refreshMentionItems();
      return;
    }
    const chip = makeInlineMentionChip({
      type: item.mtype,
      label: item.label || item.name,
      rel: item.rel || item.name,
      path: item.path || '',
      conv_id: item.conv_id || '',
    });
    replaceActiveTrigger(chip, true);
    closeCmdMenu();
  }

  function refreshSlashItems() {
    const conv = getActiveConv();
    const q = cmdMenu.query.toLowerCase();
    let src = [];
    if (conv && conv.is_main) {
      src = DOT_MAIN_SLASH_COMMANDS;
    } else if (conv && isCodexCli(conv.cli_type)) {
      src = CODEX_SLASH_COMMANDS;
    } else {
      src = state.agyCommands && state.agyCommands.length ? state.agyCommands : [];
    }
    const list = src.filter((c) => !q || c.name.toLowerCase().includes(q) || (c.description || '').toLowerCase().includes(q));
    cmdMenu.items = list.map((c) => ({
      kind: 'slash',
      name: c.name,
      desc: c.description || '',
      icon: slashIconSvg(c.name),
    }));
    cmdMenu.activeIdx = 0;
    renderCmdMenu();
  }

  async function ensureRulesForCwd(cwd) {
    const key = cwd || getHomeDir();
    if (state.rulesCache[key]) return state.rulesCache[key];
    try {
      const res = await api(`/api/fs/rules?cwd=${encodeURIComponent(key)}`);
      state.rulesCache[key] = res.items || [];
      return state.rulesCache[key];
    } catch {
      return [];
    }
  }

  async function refreshMentionItems() {
    const conv = getActiveConv();
    const cwd = (conv && conv.cwd) || getHomeDir();
    const isCodex = Boolean(conv && !conv.is_main && isCodexCli(conv.cli_type));
    const isAgy = Boolean(conv && !conv.is_main && !isCodex);
    const q = cmdMenu.query.toLowerCase();
    const mySeq = ++cmdMenu.reqSeq;

    if (cmdMenu.subMode === 'rules') {
      const rules = await ensureRulesForCwd(cwd);
      if (mySeq !== cmdMenu.reqSeq || !cmdMenu.open) return;
      cmdMenu.items = rules
        .filter((r) => !q || r.name.toLowerCase().includes(q) || r.rel.toLowerCase().includes(q))
        .map((r) => ({
          kind: 'mention',
          mtype: 'rule',
          name: r.name,
          label: r.name,
          rel: r.rel,
          path: r.path,
          desc: r.preview || (r.scope === 'global' ? 'Global rule' : r.rel),
          icon: mentionIconSvg('rule'),
        }));
      cmdMenu.activeIdx = 0;
      renderCmdMenu();
      return;
    }

    if (cmdMenu.subMode === 'conversations') {
      cmdMenu.items = state.conversations
        .filter((c) => !c.is_main && !c.is_side_chat && c.id !== state.activeConvId)
        .filter((c) => !q || (c.title || '').toLowerCase().includes(q))
        .slice(0, 20)
        .map((c) => ({
          kind: 'mention',
          mtype: 'conversation',
          name: c.title,
          label: c.title,
          rel: c.title,
          conv_id: c.id,
          desc: `${c.purpose || 'Session'} · ${formatRelTime(c.updated_at || c.created_at)}`,
          icon: mentionIconSvg('conversation'),
        }));
      cmdMenu.activeIdx = 0;
      renderCmdMenu();
      return;
    }

    const items = [];
    if (isCodex) {
      // Codex native @ actions (real working features: Files/Images, Goal, Plan Mode)
      if (!q || '文件'.includes(q) || 'file'.includes(q) || 'upload'.includes(q) || '图片'.includes(q)) {
        items.push({ kind: 'upload-files', name: '文件和文件夹 / 图片', desc: '上传本地图片或代码文件', icon: mentionIconSvg('upload'), sectionLabel: '添加' });
      }
      if (!q || 'goal'.includes(q) || '目标'.includes(q)) {
        items.push({ kind: 'codex-mode', modeKey: 'goal', name: '目标 (Goal)', desc: '设置要持续追求的目标（--enable goals）', icon: mentionIconSvg('goal') });
      }
      if (!q || 'plan'.includes(q) || '计划'.includes(q)) {
        items.push({ kind: 'codex-mode', modeKey: 'plan', name: '计划模式 (Plan)', desc: '开启只读调研与规划模式（不改文件）', icon: mentionIconSvg('plan') });
      }
    } else if (isAgy) {
      // AGY / AGY·Ark native @ entries (1:1 synced with Antigravity Ark Studio)
      if (!q || 'rules'.includes(q) || '规则'.includes(q)) {
        items.push({ kind: 'rules-nav', name: 'Rules', desc: '浏览项目与全局规则文件', icon: mentionIconSvg('rules-nav') });
      }
      if (!q || 'conversation'.includes(q) || 'chat'.includes(q) || '对话'.includes(q)) {
        items.push({ kind: 'convs-nav', name: 'Conversation', desc: '引用历史对话上下文', icon: mentionIconSvg('convs-nav') });
      }
    } else {
      // Main Agent DOT
      if (!q || 'conversation'.includes(q) || 'session'.includes(q) || '对话'.includes(q)) {
        items.push({ kind: 'convs-nav', name: 'Conversation', desc: '引用其他子 Session 上下文', icon: mentionIconSvg('convs-nav') });
      }
    }

    try {
      const res = await api(`/api/fs/search?cwd=${encodeURIComponent(cwd)}&q=${encodeURIComponent(cmdMenu.query)}`);
      if (mySeq !== cmdMenu.reqSeq || !cmdMenu.open) return;
      const files = (res.items || []).slice(0, 16);
      files.forEach((f, idx) => {
        items.push({
          kind: 'mention',
          mtype: f.isDir ? 'folder' : 'file',
          name: f.name,
          label: f.name,
          rel: f.rel,
          path: f.path,
          desc: f.rel,
          icon: f.isDir ? mentionIconSvg('folder') : getFileIconHtml(f.name),
          sectionLabel: idx === 0 && items.length > 0 ? '当前工作目录文件' : '',
        });
      });
    } catch {}

    if (mySeq !== cmdMenu.reqSeq || !cmdMenu.open) return;
    cmdMenu.items = items;
    cmdMenu.activeIdx = 0;
    renderCmdMenu();
  }

  function updateCmdMenuFromCaret() {
    const trig = detectComposerTrigger();
    if (!trig) {
      if (cmdMenu.open) closeCmdMenu();
      return;
    }
    const triggerChanged = cmdMenu.trigger !== trig.trigger;
    cmdMenu.open = true;
    cmdMenu.trigger = trig.trigger;
    if (triggerChanged) cmdMenu.subMode = null;
    cmdMenu.query = trig.query;
    cmdMenu.anchorNode = trig.node;
    cmdMenu.startOffset = trig.startOffset;
    cmdMenu.endOffset = trig.endOffset;

    if (trig.trigger === '/') {
      refreshSlashItems();
    } else {
      clearTimeout(cmdMenu.searchTimer);
      cmdMenu.searchTimer = setTimeout(refreshMentionItems, trig.query ? 100 : 0);
    }
  }

  function renderAddContextPopover() {
    const pop = $('pop-add-context');
    if (!pop) return;
    const conv = getActiveConv();
    const isCodex = Boolean(conv && !conv.is_main && isCodexCli(conv.cli_type));
    const items = [
      {
        id: 'upload',
        icon: mentionIconSvg('upload'),
        label: '上传图片 / 文件',
        sub: '支持粘贴',
        onClick: () => $('composer-file-input')?.click(),
      },
      {
        id: 'mention',
        icon: '<span style="font-weight:700;font-size:13px;">@</span>',
        label: isCodex ? '引用文件 / 目录' : '引用文件 / 规则 / 对话',
        sub: '@',
        onClick: () => {
          const ed = $('prompt-input');
          ed?.focus();
          insertPlainTextAtCaret(ed, '@');
          ed?.dispatchEvent(new Event('input', { bubbles: true }));
        },
      },
      {
        id: 'slash',
        icon: '<span style="font-weight:700;font-size:13px;">/</span>',
        label: '快捷指令',
        sub: '/',
        onClick: () => {
          const ed = $('prompt-input');
          ed?.focus();
          insertPlainTextAtCaret(ed, '/');
          ed?.dispatchEvent(new Event('input', { bubbles: true }));
        },
      },
    ];
    if (isCodex) {
      items.push(
        {
          id: 'goal',
          icon: mentionIconSvg('goal'),
          label: state.codexModes.goal ? '关闭 Goal 目标模式' : '启用 Goal 目标模式',
          sub: 'Codex',
          onClick: () => {
            state.codexModes.goal = !state.codexModes.goal;
            renderAttachmentStrip();
            toast(state.codexModes.goal ? '🎯 已启用 Goal 目标持续推进模式' : '已关闭 Goal 模式');
          },
        },
        {
          id: 'plan',
          icon: mentionIconSvg('plan'),
          label: state.codexModes.plan ? '关闭计划模式' : '启用计划模式 (Plan)',
          sub: '只读',
          onClick: () => {
            state.codexModes.plan = !state.codexModes.plan;
            renderAttachmentStrip();
            toast(state.codexModes.plan ? '💡 已启用只读计划模式' : '已关闭计划模式');
          },
        }
      );
    }

    pop.innerHTML = '<div class="add-ctx-hdr">Add Context</div>';
    items.forEach((it) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'add-ctx-item';
      btn.innerHTML = `<span class="cmd-icon">${it.icon}</span><span>${escHtml(it.label)}</span><span class="ctx-sub">${escHtml(it.sub || '')}</span>`;
      btn.onclick = () => {
        pop.classList.remove('open');
        $('btn-composer-add')?.classList.remove('open');
        it.onClick();
      };
      pop.appendChild(btn);
    });
  }

  async function sendPrompt() {
    const conv = getActiveConv();
    if (!conv) return;
    closeCmdMenu();
    const input = $('prompt-input');
    const prevSegs = captureEditorSegments(input);
    const { text: rawText, mentions } = serializeComposerPayload(input);
    const images = state.pendingImages.slice();
    if (state.pendingFiles.some((f) => f.uploading)) {
      toast('附件仍在上传中，请稍候...');
      return;
    }
    const uploadedFiles = state.pendingFiles.slice();
    if (!rawText && !images.length && !uploadedFiles.length && !mentions.length) return;

    let text = rawText;
    const allMentions = [
      ...mentions,
      ...uploadedFiles.map((f) => ({ type: 'file', label: f.name, rel: f.name, path: f.path, size: f.size || 0, uploaded: true })),
    ];

    // Built-in instant slash shortcuts in Main Agent
    if (conv.is_main && text.startsWith('/')) {
      const cmd = text.split(/\s+/)[0].toLowerCase();
      if (cmd === '/dispatch') {
        clearEditor(input);
        delete state.draftInputs[conv.id];
        openDispatchModal({ prompt: text.slice(9).trim() });
        return;
      }
      if (cmd === '/digest') {
        clearEditor(input);
        delete state.draftInputs[conv.id];
        await createBatchDigestCard();
        return;
      }
      if (cmd === '/radar') {
        clearEditor(input);
        delete state.draftInputs[conv.id];
        triggerRadarCheck(null);
        return;
      }
      if (cmd === '/feishu') {
        clearEditor(input);
        delete state.draftInputs[conv.id];
        triggerFeishuSync(text.slice(7).trim());
        return;
      }
      if (cmd === '/todo') {
        clearEditor(input);
        delete state.draftInputs[conv.id];
        openPanel('todo');
        return;
      }
      if (cmd === '/goal') {
        const rest = text.slice(5).trim();
        text = rest ? `请用深度 Goal 持续推进模式派发一个独立 Session 完成以下目标（自主排查验证直到完整达成）：\n${rest}` : text;
      }
    }

    // Real Codex / Codex·Ark slash commands
    const codexOpts = {};
    if (!conv.is_main && isCodexCli(conv.cli_type)) {
      if (state.codexModes.goal) codexOpts.goal = true;
      if (state.codexModes.plan) codexOpts.plan = true;
      if (state.codexModes.fast) codexOpts.fast = true;

      if (text.startsWith('/')) {
        const spIdx = text.search(/\s/);
        const cmdName = (spIdx >= 0 ? text.slice(1, spIdx) : text.slice(1)).toLowerCase();
        const restText = spIdx >= 0 ? text.slice(spIdx + 1).trim() : '';
        if (['side', 'archive', 'fast', 'mcp', 'fork'].includes(cmdName)) {
          clearEditor(input);
          delete state.draftInputs[conv.id];
          await runInstantCodexSlash(cmdName, restText);
          return;
        }
        if (cmdName === 'goal') {
          codexOpts.goal = true;
          if (!restText) {
            clearEditor(input);
            await runInstantCodexSlash('goal', '');
            return;
          }
          text = restText;
        } else if (cmdName === 'plan') {
          codexOpts.plan = true;
          if (!restText) {
            clearEditor(input);
            await runInstantCodexSlash('plan', '');
            return;
          }
          text = restText;
        } else if (cmdName === 'review') {
          codexOpts.review = true;
          text = restText || '请对当前仓库未提交的更改进行全面代码审查，指出潜在 Bug、并发/边界风险与改进建议。';
        } else if (cmdName === 'init') {
          text = restText || '请检查当前仓库的结构、技术栈与构建测试方式，创建或更新一份清晰实用的 AGENTS.md 仓库开发指南。';
        } else if (cmdName === 'compact') {
          text = restText || '请将我们当前会话已完成的改动、关键决策、遗留问题和下一步计划提炼成一份结构化紧凑总结，以便后续高效继续。';
        }
      }
    }

    if (!text && uploadedFiles.length) {
      text = `请查看我上传的文件：${uploadedFiles.map((f) => f.name).join('、')}`;
    } else if (!text && images.length) {
      text = '请帮我看看这张图片。';
    }

    // Lazy materialize draft session only when the user actually sends their first message!
    if (conv.is_draft) {
      if (state.creatingDraft) return;
      state.creatingDraft = true;
      const draftSnap = { ...conv };
      clearEditor(input);
      delete state.draftInputs[DRAFT_CONV_ID];
      state.pendingImages = [];
      state.pendingFiles = [];
      renderAttachmentStrip();
      try {
        const wtInfo = !isRemoteCliType(draftSnap.cli_type) ? resolveRepoWorktreesForCwd(draftSnap.cwd) : { isRepo: false };
        const useNewWt = getDraftNewWorktreeEnabled(draftSnap, wtInfo);
        let realConv = null;
        if (useNewWt && wtInfo.isRepo) {
          const cleanTitle = (text || '').replace(/\s+/g, ' ').trim().slice(0, 56) || 'New Session';
          const baseBranch = cleanBranchName(wtInfo.currentWt?.branch || '');
          const wtRes = await api('/api/worktrees', {
            method: 'POST',
            body: JSON.stringify({
              cwd: wtInfo.currentWt?.path || draftSnap.cwd,
              title: cleanTitle,
              base_ref: baseBranch,
              create_session: true,
              cli_type: draftSnap.cli_type || 'agy',
              model_id: draftSnap.model_id || 'gemini-4-neon',
              thought_level: draftSnap.thought_level || 'high',
              permission_mode: draftSnap.permission_mode || 'auto',
              purpose: draftSnap.purpose || '开发实现',
              project_prefix: draftSnap.project_prefix || '',
            }),
          });
          realConv = wtRes.conversation;
          if (realConv && (draftSnap.project_prefix || (draftSnap.permission_mode && draftSnap.permission_mode !== 'auto'))) {
            try {
              const pRes = await api(`/api/conversations/${realConv.id}`, {
                method: 'PATCH',
                body: JSON.stringify({
                  project_prefix: draftSnap.project_prefix || '',
                  permission_mode: draftSnap.permission_mode || 'auto',
                }),
              });
              if (pRes && pRes.conversation) realConv = pRes.conversation;
            } catch {}
          }
          if (wtRes.worktree?.branch) {
            toast(`🌿 已创建独立 Worktree：${wtRes.worktree.branch}`);
          }
          refreshWorktreesPanel(true, true);
        } else {
          const created = await api('/api/conversations', {
            method: 'POST',
            body: JSON.stringify({
              title: 'New Session',
              cli_type: draftSnap.cli_type || 'agy',
              model_id: draftSnap.model_id || 'gemini-4-neon',
              thought_level: draftSnap.thought_level || 'high',
              permission_mode: draftSnap.permission_mode || 'auto',
              purpose: draftSnap.purpose || '开发实现',
              project_prefix: draftSnap.project_prefix || '',
              project_name: draftSnap.project_name || '',
              project_id: draftSnap.project_id || null,
              cwd: draftSnap.cwd || getHomeDir(),
            }),
          });
          realConv = created.conversation;
        }
        state.draftSession = null;
        if (!state.conversations.some((c) => c.id === realConv.id)) {
          state.conversations.unshift(realConv);
        }
        state.activeConvId = realConv.id;
        state.activeMessages = [];
        state.streamingBlocks = null;
        state.hasMoreMessages = false;
        state.oldestMsgCursor = null;
        state.totalMsgCount = 0;
        ensureConvVisibleInSidebar(realConv, { switchToCli: true });
        renderSidebar();
        renderHeaderAndComposer();
        const draftRes = await api(`/api/conversations/${realConv.id}/prompt`, {
          method: 'POST',
          body: JSON.stringify({ text, images, mentions: allMentions, codex_opts: codexOpts, mode: 'queue' }),
        });
        if (draftRes && draftRes.message && !draftRes.queued && state.activeConvId === realConv.id) {
          ingestLiveMessage(realConv.id, draftRes.message, { forceScroll: true });
        }
      } catch (e) {
        state.draftSession = draftSnap;
        state.activeConvId = DRAFT_CONV_ID;
        state.draftInputs[DRAFT_CONV_ID] = prevSegs;
        state.pendingImages = images;
        state.pendingFiles = uploadedFiles;
        restoreEditorSegments(input, prevSegs);
        renderAttachmentStrip();
        renderSidebar();
        renderHeaderAndComposer();
        toast(`发送失败：${e.message}`);
      } finally {
        state.creatingDraft = false;
      }
      return;
    }

    clearEditor(input);
    delete state.draftInputs[conv.id];
    delete state.promptSuggestions[conv.id];
    hidePromptGhost();
    state.pendingImages = [];
    state.pendingFiles = [];
    renderAttachmentStrip();
    const pendingReplyTo = conv.is_main && state.replyTo ? { ...state.replyTo } : null;
    if (pendingReplyTo) clearDotReplyTo();
    if (conv.is_main) {
      // Immediately surface the animated `•••` pill if user is reading above while reply starts below
      state.awaitingFrontdeskUntil = Date.now() + 4500;
      updateScrollBottomBtn({ markUnread: true });
    }
    if (!conv.is_main) {
      ensureConvVisibleInSidebar(conv, { switchToCli: false });
      renderSidebar();
    }
    try {
      const isRunningSession = !conv.is_main && (conv.status === 'running' || conv.status === 'needs_approval');
      const sendMode = isRunningSession ? getEffectiveRunMode() : 'queue';
      const payload = { text, images, mentions: allMentions, codex_opts: codexOpts, mode: sendMode };
      if (pendingReplyTo) payload.reply_to = pendingReplyTo;
      const res = await api(`/api/conversations/${conv.id}/prompt`, {
        method: 'POST',
        body: JSON.stringify(payload),
      });
      state.composerRunModeOverride = null;
      if (res && res.queued && Array.isArray(res.queue)) {
        if (res.item && res.item.id) markQueueItemEnter(res.item.id);
        state.queues[conv.id] = res.queue;
        renderHeaderAndComposer();
        toast(sendMode === 'immediate' ? '⚡ Steering：正在中断当前执行并立即插入发送' : `📋 已加入排队队列（第 ${res.queue.length} 位）`);
      } else {
        // Render user's sent bubble immediately from HTTP response (deduped against WS user_message)
        // Strictly preserve user's reading scroll position if scrolled up; only follow if already near bottom!
        if (res && res.message && state.activeConvId === conv.id) {
          ingestLiveMessage(conv.id, res.message, { forceScroll: false });
        }
        updateScrollBottomBtn({ markUnread: true });
        if (isRunningSession) renderHeaderAndComposer();
      }
    } catch (e) {
      state.pendingImages = images;
      state.pendingFiles = uploadedFiles;
      renderAttachmentStrip();
      state.draftInputs[conv.id] = prevSegs;
      restoreEditorSegments(input, prevSegs);
      toast(`发送失败：${e.message}`);
    }
  }

  // ===== DISPATCH MODAL =====
  function openDispatchModal(preset = {}) {
    state.dispatchCli = preset.cli_type || state.dispatchCli || 'agy';
    renderDispatchCliGrid();
    if (preset.purpose) $('disp-purpose').value = preset.purpose;
    $('disp-prefix').value = preset.project_prefix || '';
    $('disp-title').value = preset.title || '';
    $('disp-cwd').value = preset.cwd || getCodeDir();
    $('disp-prompt').value = preset.prompt || '';
    const wtChk = $('disp-auto-worktree');
    if (wtChk) {
      const cfgOn = state.worktreeConfig?.auto_create !== false;
      const curPurp = $('disp-purpose')?.value || '开发实现';
      const autoPurps = state.worktreeConfig?.purposes || ['开发实现', '问题排查'];
      wtChk.checked = typeof preset.auto_worktree === 'boolean' ? preset.auto_worktree : (cfgOn && autoPurps.includes(curPurp));
    }
    $('modal-dispatch').classList.remove('hidden');
    $('disp-prompt').focus();
  }

  function renderDispatchCliGrid() {
    const grid = $('dispatch-cli-grid');
    grid.innerHTML = '';
    state.cliOrder.forEach((cid) => {
      const prof = state.cliProfiles[cid];
      if (!prof) return;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'dispatch-cli-opt' + (state.dispatchCli === cid ? ' selected' : '');
      btn.innerHTML = `
        ${cliLogoHtml(cid)}
        <div>
          <div class="d-name">${escHtml(prof.name)}</div>
          <div class="d-vendor">${escHtml(prof.vendor)}</div>
        </div>
      `;
      btn.onclick = () => {
        state.dispatchCli = cid;
        renderDispatchCliGrid();
      };
      grid.appendChild(btn);
    });

    const mSel = $('disp-model');
    mSel.innerHTML = '';
    const prof = state.cliProfiles[state.dispatchCli] || { models: [] };
    (prof.models || []).forEach((m) => {
      const o = document.createElement('option');
      o.value = m.id;
      o.textContent = m.label;
      if (m.id === prof.default_model) o.selected = true;
      mSel.appendChild(o);
    });
  }

  async function triggerRadarCheck(watchId = null) {
    toast('📡 正在巡检并精读论文原文 / 源码仓库，总结完成后自动推送...');
    try {
      const res = await api('/api/radar/check', { method: 'POST', body: JSON.stringify({ watch_id: watchId, speak: true, async: true }) });
      if (res.busy) {
        toast('📡 情报雷达正在精读总结中，请稍候...');
        return;
      }
      if (!res.started) {
        const n = (res.newItems || []).length;
        toast(n > 0 ? `📡 发现 ${n} 条新进展，已精读总结并推送！` : '📡 巡检完成，暂无未读新条目');
        if (n > 0 && state.activeConvId !== state.mainConvId) {
          await selectConversation(state.mainConvId);
        }
      }
    } catch (e) {
      toast(`巡检失败：${e.message}`);
    }
  }

  async function triggerFeishuSync(queryOverride = null) {
    const query = queryOverride !== null ? queryOverride : ($('feishu-query')?.value || '').trim();
    const chatId = $('feishu-chat-select')?.value || '';
    toast('💬 正在通过 lark-cli 只读同步飞书消息...');
    try {
      const res = await api('/api/feishu/sync', {
        method: 'POST',
        body: JSON.stringify({ query, chat_id: chatId, is_at_me: !query && !chatId, notify_main: true }),
      });
      if (!res.ok) {
        toast(`飞书同步提示：${res.error || '请检查 lark-cli 登录态'}`);
      } else {
        toast(`💬 已拉取 ${res.fetched} 条，新归档 ${res.added} 条飞书消息`);
      }
      openPanel('feishu');
    } catch (e) {
      toast(`飞书同步失败：${e.message}`);
    }
  }

  // ===== WEBSOCKET REALTIME SYNC + MOBILE / iOS ZOMBIE-SOCKET SELF-HEALING =====
  const wsLive = {
    connectedOnce: false,
    lastRxAt: 0,
    pingTimer: null,
    pongTimer: null,
    reconnectTimer: null,
    safetyPollTimer: null,
    resyncInFlight: false,
    lastResyncAt: 0,
  };

  function clearWsTimers() {
    if (wsLive.pingTimer) { clearInterval(wsLive.pingTimer); wsLive.pingTimer = null; }
    if (wsLive.pongTimer) { clearTimeout(wsLive.pongTimer); wsLive.pongTimer = null; }
    if (wsLive.reconnectTimer) { clearTimeout(wsLive.reconnectTimer); wsLive.reconnectTimer = null; }
  }

  function sendWsPing(timeoutMs = 4500) {
    const ws = state.ws;
    if (!ws || ws.readyState !== WebSocket.OPEN) return false;
    try {
      ws.send(JSON.stringify({ type: 'ping' }));
    } catch {
      forceReconnectWs();
      return false;
    }
    if (wsLive.pongTimer) clearTimeout(wsLive.pongTimer);
    wsLive.pongTimer = setTimeout(() => {
      // Half-open zombie socket (common on iOS / iPhone Duo after sleep or app switch) -> force reconnect!
      forceReconnectWs();
    }, timeoutMs);
    return true;
  }

  function forceReconnectWs() {
    clearWsTimers();
    const old = state.ws;
    state.ws = null;
    if (old) {
      try {
        old.onopen = null;
        old.onmessage = null;
        old.onclose = null;
        old.onerror = null;
        old.close();
      } catch {}
    }
    connectWs();
  }

  function msgContentFingerprint(m) {
    if (!m || !m.role) return '';
    const ts = Math.round(Number(m.created_at || 0));
    const blocks = Array.isArray(m.blocks) ? m.blocks : [];
    const txt = blocks
      .filter((b) => b && (b.type === 'text' || b.type === 'error'))
      .map((b) => String(b.text || '').trim())
      .join('\n')
      .slice(0, 220);
    const imgs = blocks
      .filter((b) => b && (b.type === 'image_ref' || b.type === 'image'))
      .map((b) => b.path || b.name || '')
      .join(',');
    const toolSig = blocks
      .filter((b) => b && b.type === 'tool')
      .map((b) => b.name || '')
      .slice(0, 6)
      .join(',');
    if (!ts && !txt && !imgs && !toolSig) return '';
    return `${m.role}|${ts}|${txt}|${imgs}|${toolSig}`;
  }

  function compareMessagesChrono(a, b) {
    const ra = Number(a?.rowid || 0);
    const rb = Number(b?.rowid || 0);
    if (ra > 0 && rb > 0 && ra !== rb) return ra - rb;
    const ta = Number(a?.created_at || 0);
    const tb = Number(b?.created_at || 0);
    if (ta !== tb) return ta - tb;
    return ra - rb;
  }

  /**
   * Idempotently ingest a live message (from HTTP POST /prompt or WebSocket) while strictly
   * preserving chronological order (never duplicates, never appends an earlier message below a newer one).
   */
  function ingestLiveMessage(convId, msg, { forceScroll = false, nextFrontdeskBusy = undefined, nextDotBgJobs = undefined } = {}) {
    if (!msg || !msg.id || convId !== state.activeConvId) return false;
    if (state.activeMessages.some((m) => m.id === msg.id)) return false;

    const prevLast = state.activeMessages.length ? state.activeMessages[state.activeMessages.length - 1] : null;
    const isOutOfOrder = Boolean(prevLast && compareMessagesChrono(msg, prevLast) < 0);

    markMsgPopIn(msg.id);
    state.activeMessages.push(msg);
    if (isOutOfOrder) {
      state.activeMessages.sort(compareMessagesChrono);
    }
    cacheConvMessages(convId);

    if (isOutOfOrder) {
      if (typeof nextFrontdeskBusy === 'boolean') state.frontdeskBusy = nextFrontdeskBusy;
      if (Array.isArray(nextDotBgJobs)) state.dotBgJobs = nextDotBgJobs;
      renderMessages(forceScroll, true, forceScroll);
    } else if (convId === state.mainConvId) {
      appendLiveDotMessage(msg, { forceScroll, nextFrontdeskBusy, nextDotBgJobs });
    } else {
      renderMessages(true, true, forceScroll);
    }
    return true;
  }

  async function resyncLiveState({ force = false } = {}) {
    const now = Date.now();
    if (wsLive.resyncInFlight) return;
    if (!force && (now - wsLive.lastResyncAt) < 1200) return;
    wsLive.resyncInFlight = true;
    wsLive.lastResyncAt = now;
    const startMutSeq = state.convMutationSeq;
    try {
      const [convRes, jobsRes] = await Promise.all([
        api('/api/conversations?limit=500').catch(() => null),
        api('/api/dot/jobs').catch(() => null),
      ]);
      // Guard against stale network overwrite: if user pinned/archived/renamed or a live WS
      // conversation event landed while this GET was in flight, do NOT clobber newer state!
      if (convRes && Array.isArray(convRes.conversations) && state.convMutationSeq === startMutSeq) {
        state.conversations = convRes.conversations;
        if (convRes.fleetStats) state.fleetStats = convRes.fleetStats;
      }
      if (jobsRes) {
        if (Array.isArray(jobsRes.seenDoneIds)) {
          applyServerSeenDoneIds(jobsRes.seenDoneIds);
        }
        applyDotBgJobsState(
          Array.isArray(jobsRes.jobs) ? jobsRes.jobs : [],
          typeof jobsRes.frontdeskBusy === 'boolean' ? jobsRes.frontdeskBusy : false,
          { nextRecentDone: Array.isArray(jobsRes.recentDone) ? jobsRes.recentDone : undefined },
        );
      }
      renderSidebar();
      if (state.activePanel === 'fleet') renderFleetPanel();
      if (state.activeConvId === state.mainConvId) {
        syncDotWorkingStack(false, false);
      }

      // Silently catch up any missed messages in the active conversation (including recovering stalled streams!)
      const activeId = state.activeConvId;
      const dotStreamStale = Boolean(state.dotStreamingText && (Date.now() - (dotStream.lastChunkAt || 0) >= 3500));
      const canCheckTail = Boolean(
        activeId
        && activeId !== DRAFT_CONV_ID
        && !state.loadingConv
        && (force || (!state.streamingBlocks && !state.dotStreamingText) || dotStreamStale || Boolean(state.streamingBlocks))
      );
      if (canCheckTail) {
        const tail = await api(`/api/conversations/${activeId}?limit=12`).catch(() => null);
        if (tail && state.activeConvId === activeId && Array.isArray(tail.messages)) {
          if (tail.conversation) {
            const idx = state.conversations.findIndex((c) => c.id === activeId);
            if (idx >= 0) state.conversations[idx] = tail.conversation;
          }
          if (Array.isArray(tail.queue)) state.queues[activeId] = tail.queue;
          const incoming = tail.messages;
          const last = incoming[incoming.length - 1];
          const persistedIncoming = (last && last.streaming) ? incoming.slice(0, -1) : incoming;
          const activeConvObj = tail.conversation || state.conversations.find((c) => c.id === activeId) || null;
          const isExternalNative = Boolean(activeConvObj && activeConvObj.external_session_id && !activeConvObj.is_main);

          // Native CLI sessions re-sync from on-disk transcripts (which may re-seed rowids/UUIDs):
          // replace the tail window cleanly instead of appending by UUID, preventing duplicate bubbles!
          if (isExternalNative && !state.streamingBlocks && !(last && last.streaming)) {
            const stream = $('chat-stream');
            const prevH = stream ? stream.scrollHeight : 0;
            const prevTop = stream ? stream.scrollTop : 0;
            const nearBottom = stream ? (prevH - prevTop - stream.clientHeight < 140) : true;
            if (!nearBottom && state.activeMessages.length > persistedIncoming.length) {
              state.totalMsgCount = Math.max(state.totalMsgCount, tail.totalCount || 0);
              state.externalRunning = Boolean(tail.externalRunning);
              renderHeaderAndComposer();
            } else {
              const targetSlice = Math.max(INITIAL_MSG_LIMIT, state.activeMessages.length);
              const trimmed = persistedIncoming.length > targetSlice ? persistedIncoming.slice(-targetSlice) : persistedIncoming;
              const prevSig = state.activeMessages.map(msgContentFingerprint).join('||');
              const nextSig = trimmed.map(msgContentFingerprint).join('||');
              const runningChanged = state.externalRunning !== Boolean(tail.externalRunning);
              state.activeMessages = trimmed;
              state.oldestMsgCursor = trimmed.length ? (trimmed[0].rowid || tail.oldestCursor || null) : null;
              state.totalMsgCount = tail.totalCount || trimmed.length;
              state.hasMoreMessages = Boolean(tail.hasMore || state.totalMsgCount > trimmed.length);
              state.externalRunning = Boolean(tail.externalRunning);
              cacheConvMessages(activeId);
              if (prevSig !== nextSig || runningChanged) {
                renderHeaderAndComposer();
                renderMessages(nearBottom);
              }
            }
          } else {
          // Backfill authoritative rowid & meta onto already-loaded messages first
          const byId = new Map(persistedIncoming.map((m) => [m.id, m]));
          let metaChanged = false;
          state.activeMessages.forEach((m, i) => {
            const fresh = byId.get(m.id);
            if (!fresh) return;
            if (fresh.rowid && !m.rowid) m.rowid = fresh.rowid;
            const prevMeta = m.meta || {};
            const nextMeta = fresh.meta || {};
            if (JSON.stringify(nextMeta) !== JSON.stringify(prevMeta)) {
              // If ONLY read_at changed, flip receipt in-place without triggering a full DOM re-render blink!
              const { read_at: _pR, ...prevRest } = prevMeta;
              const { read_at: _nR, ...nextRest } = nextMeta;
              state.activeMessages[i] = fresh;
              if (JSON.stringify(prevRest) === JSON.stringify(nextRest) && nextMeta.read_at) {
                const rc = document.querySelector(`.msg-read-receipt[data-msg-read-id="${CSS.escape(m.id)}"]`);
                if (rc && !rc.classList.contains('is-read')) {
                  rc.classList.remove('just-sent');
                  rc.classList.add('is-read');
                }
                cacheConvMessages(activeId);
              } else {
                metaChanged = true;
              }
            }
          });

          // CRITICAL: Never treat messages OLDER than our currently loaded window as new tail messages!
          // (selectConversation loads limit=6 while resync fetches limit=12; older history belongs to "加载更早消息"!)
          const firstLoaded = state.activeMessages[0] || null;
          const lastLoaded = state.activeMessages[state.activeMessages.length - 1] || null;
          const existingIds = new Set(state.activeMessages.map((m) => m.id));
          const existingFps = new Set(state.activeMessages.map(msgContentFingerprint).filter(Boolean));

          const isBeforeLoadedWindow = (m) => {
            if (!firstLoaded) return false;
            return compareMessagesChrono(m, firstLoaded) < 0;
          };
          const isAfterLoadedTail = (m) => {
            if (!lastLoaded) return true;
            return compareMessagesChrono(m, lastLoaded) >= 0;
          };

          const genuinelyMissed = persistedIncoming
            .filter((m) => {
              if (!m.id || existingIds.has(m.id) || isBeforeLoadedWindow(m)) return false;
              const fp = msgContentFingerprint(m);
              if (fp && existingFps.has(fp)) return false;
              return true;
            })
            .sort(compareMessagesChrono);

          if (last && last.streaming) {
            state.streamingBlocks = last.blocks || [];
            if (genuinelyMissed.length > 0) {
              state.activeMessages.push(...genuinelyMissed);
              state.activeMessages.sort(compareMessagesChrono);
            }
            renderMessages(true);
          } else if (genuinelyMissed.length > 0) {
            // If a stream had stalled (missed WS turn_done), clear streaming state so the final persisted
            // assistant message seamlessly replaces `#dot-live-stream-msg` in-place with ZERO manual refresh!
            if (state.streamingBlocks) state.streamingBlocks = null;
            const hasNewAsst = genuinelyMissed.some((m) => m.role === 'assistant');
            if (activeId === state.mainConvId && hasNewAsst && (state.dotStreamingText || dotStream.target)) {
              resetDotStreamRunner();
              state.dotStreamingText = '';
            }

            const gapMissed = genuinelyMissed.filter((m) => !isAfterLoadedTail(m));
            const tailNew = genuinelyMissed.filter((m) => isAfterLoadedTail(m));

            if (gapMissed.length > 0) {
              genuinelyMissed.forEach((m) => markMsgPopIn(m.id));
              state.activeMessages.push(...genuinelyMissed);
              state.activeMessages.sort(compareMessagesChrono);
              state.totalMsgCount = Math.max(state.totalMsgCount, tail.totalCount || state.activeMessages.length);
              cacheConvMessages(activeId);
              renderMessages(false, true);
            } else {
              tailNew.forEach((m) => {
                markMsgPopIn(m.id);
                state.activeMessages.push(m);
                if (activeId === state.mainConvId) {
                  appendLiveDotMessage(m, {
                    forceScroll: false,
                    nextFrontdeskBusy: state.frontdeskBusy,
                    nextDotBgJobs: state.dotBgJobs,
                  });
                }
              });
              state.totalMsgCount = Math.max(state.totalMsgCount, tail.totalCount || state.activeMessages.length);
              cacheConvMessages(activeId);
              if (activeId !== state.mainConvId) renderMessages(true, true);
            }
            if (state.reportDrawerOpen) renderReportDrawer();
            scheduleFetchPromptSuggestion(activeId);
          } else {
            // If child session finished on server with no new message or stale streamingBlocks, clear spinner
            if (state.streamingBlocks && tail.conversation && !isRunningStatus(tail.conversation.status)) {
              state.streamingBlocks = null;
              renderMessages(false);
            } else if (
              activeId === state.mainConvId
              && state.dotStreamingText
              && !state.frontdeskBusy
              && (Date.now() - (dotStream.lastChunkAt || 0) >= 8000)
            ) {
              // Orphaned stream bubble (e.g. backend restarted mid-stream or missed WS close)
              resetDotStreamRunner();
              state.dotStreamingText = '';
              reconcileOrphanDotStream();
            } else if (activeId === state.mainConvId && !state.dotStreamingText && !dotStream.pendingDone) {
              reconcileOrphanDotStream();
              if (metaChanged) {
                cacheConvMessages(activeId);
                renderMessages(false);
              }
            } else if (metaChanged) {
              cacheConvMessages(activeId);
              renderMessages(false);
            }
          }
          }
          renderHeaderAndComposer();
          renderSidebar();
        }
      }
    } finally {
      wsLive.resyncInFlight = false;
    }
  }

  function probeWsAndResync() {
    if (dotStream.pendingDone) {
      finalizePendingDotStream();
    }
    resyncLiveState({ force: true });
    if (!state.ws || state.ws.readyState > 1) {
      connectWs();
    } else if (state.ws.readyState === WebSocket.OPEN) {
      // Probe live socket with short 2.5s timeout to catch iOS half-open zombie TCP sockets instantly
      sendWsPing(2500);
    }
  }

  function ensureLiveSafetyPoll() {
    if (wsLive.safetyPollTimer) return;
    wsLive.safetyPollTimer = setInterval(() => {
      if (document.visibilityState !== 'visible') return;
      const anyStreaming = Boolean(state.dotStreamingText || state.streamingBlocks || state.frontdeskBusy);
      const anyRunning = anyStreaming
        || (state.dotBgJobs || []).length > 0
        || state.conversations.some((c) => !c.is_main && isRunningStatus(c.status));
      const wsHealthy = Boolean(state.ws && state.ws.readyState === WebSocket.OPEN && (Date.now() - wsLive.lastRxAt <= 22000));
      if (!wsHealthy || (anyStreaming && (Date.now() - (dotStream.lastChunkAt || 0) >= 4500))) {
        resyncLiveState({ force: false });
      } else if (anyRunning && (Date.now() - wsLive.lastResyncAt) >= 24000) {
        resyncLiveState({ force: false });
      }
    }, 6000);
  }

  function connectWs() {
    // Prevent duplicate parallel WebSockets (which previously caused every WS event & toast to fire twice!)
    if (state.ws && (state.ws.readyState === WebSocket.OPEN || state.ws.readyState === WebSocket.CONNECTING)) {
      return;
    }
    clearWsTimers();
    if (state.ws) {
      const old = state.ws;
      state.ws = null;
      try {
        old.onopen = null;
        old.onmessage = null;
        old.onerror = null;
        old.onclose = null;
        old.close();
      } catch {}
    }
    const proto = location.protocol === 'https:' ? 'wss' : 'ws';
    const ws = new WebSocket(`${proto}://${location.host}/ws/events`);
    state.ws = ws;
    ws.onopen = () => {
      if (state.ws !== ws) return;
      wsLive.lastRxAt = Date.now();
      logClientEvent('ui.ws_open', { reconnect: Boolean(wsLive.connectedOnce) });
      if (state.activeConvId && state.activeConvId !== DRAFT_CONV_ID) {
        sendWatchConv(state.activeConvId);
      }
      if (wsLive.connectedOnce) {
        // Catch up any events missed during disconnect (mobile sleep / Wi-Fi switch / restart)
        resyncLiveState({ force: true });
      }
      wsLive.connectedOnce = true;
      wsLive.pingTimer = setInterval(() => {
        if (document.visibilityState === 'visible') sendWsPing(4500);
      }, 12000);
      ensureLiveSafetyPoll();
    };
    ws.onmessage = (ev) => {
      if (state.ws !== ws) return;
      wsLive.lastRxAt = Date.now();
      if (wsLive.pongTimer) { clearTimeout(wsLive.pongTimer); wsLive.pongTimer = null; }
      let msg;
      try { msg = JSON.parse(ev.data); } catch { return; }
      if (msg.type === 'pong') return;
      handleWsEvent(msg);
    };
    ws.onerror = () => {
      logClientEvent('ui.ws_error', {}, 'warn');
      try { ws.close(); } catch {}
    };
    ws.onclose = (ev) => {
      if (state.ws !== ws) return;
      logClientEvent('ui.ws_close', { code: ev?.code || 0, reason: ev?.reason || '' }, 'warn');
      clearWsTimers();
      wsLive.reconnectTimer = setTimeout(connectWs, 1600);
    };
  }

  function handleWsEvent(ev) {
    const t = ev.type;
    // Ignore invisible DOT background job conversation lifecycle events so they NEVER enter the sidebar!
    if (ev.conversation && ev.conversation.is_bg_job) return;
    if (t === 'acp_commands_updated') {
      if (Array.isArray(ev.commands) && ev.commands.length) {
        state.agyCommands = ev.commands;
      }
      return;
    }
    if (t === 'prompt_suggestion') {
      if (ev.conv_id && ev.last_msg_id && ev.suggestion) {
        state.promptSuggestions[ev.conv_id] = {
          lastMsgId: ev.last_msg_id,
          text: ev.suggestion,
        };
        if (ev.conv_id === state.activeConvId) {
          renderPromptGhost();
        }
      }
      return;
    }
    if (t === 'dot_dispatch_config_updated') {
      if (ev.config) {
        state.dotDispatchConfig = ev.config;
        renderDispatchModelTriggerAndPopover();
      }
      return;
    }
    if (t === 'frontdesk_stream') {
      state.awaitingFrontdeskUntil = 0;
      if (ev.stream_id && dotStream.finishedStreamIds.has(ev.stream_id)) {
        return;
      }
      if (dotStream.pendingDone && (!ev.stream_id || ev.stream_id === dotStream.streamId)) {
        return;
      }
      if (ev.stream_id) dotStream.streamId = ev.stream_id;
      state.dotStreamingText = ev.text || '';
      if (typeof ev.frontdeskBusy === 'boolean') state.frontdeskBusy = ev.frontdeskBusy;
      if (ev.conv_id === state.activeConvId && ev.conv_id === state.mainConvId) {
        updateLiveDotStreamBubble(state.dotStreamingText, {
          first: Boolean(ev.first),
          nextFrontdeskBusy: typeof ev.frontdeskBusy === 'boolean' ? ev.frontdeskBusy : false,
        });
        updateScrollBottomBtn();
      }
      return;
    }
    if (t === 'dot_bg_jobs') {
      const prevFd = Boolean(state.frontdeskBusy);
      const prevJobIds = new Set((state.dotBgJobs || []).map((j) => j.id));
      const nextJobs = ev.jobs || [];
      const nextFd = typeof ev.frontdeskBusy === 'boolean' ? ev.frontdeskBusy : prevFd;
      let newlyAppeared = false;
      if (!prevFd && nextFd) {
        markIndicatorPopIn('__fd__');
        newlyAppeared = true;
      }
      nextJobs.forEach((j) => {
        if (!prevJobIds.has(j.id)) {
          markIndicatorPopIn(j.id);
          newlyAppeared = true;
        }
      });
      applyDotBgJobsState(nextJobs, nextFd, {
        nextRecentDone: Array.isArray(ev.recentDone) ? ev.recentDone : undefined,
      });
      if (state.activeConvId === state.mainConvId) {
        const stream = $('chat-stream');
        const nearBottom = isChatStreamNearBottom(stream, 140);
        syncDotWorkingStack(nearBottom, newlyAppeared);
        updateScrollBottomBtn();
      }
      if (state.reportDrawerOpen) renderReportDrawer();
      return;
    }
    if (t === 'message_reaction') {
      if (ev.conv_id === state.activeConvId && ev.message_id) {
        const m = state.activeMessages.find((x) => x.id === ev.message_id);
        if (m) {
          m.meta = { ...(m.meta || {}), reactions: ev.reactions || [] };
          cacheConvMessages(ev.conv_id);
          renderMessages(false);
        }
      } else if (ev.conv_id) {
        state.convMsgCache.delete(ev.conv_id);
      }
      return;
    }
    if (t === 'projects_changed') {
      state.projects = ev.projects || state.projects;
      if ($('pop-cwd')?.classList.contains('open')) renderProjectPickerPopover();
      renderSidebar();
      return;
    }
    if (t === 'worktrees_updated') {
      refreshWorktreesPanel(true);
      return;
    }
    if (t === 'worktree_config_updated') {
      if (ev.worktreeConfig) state.worktreeConfig = ev.worktreeConfig;
      syncSettingsControls();
      if (state.activePanel === 'worktrees') renderWorktreesPanel();
      const cur = getActiveConv();
      if (cur && !cur.is_main && state.activeMessages.length === 0) {
        renderPreChatBar(cur);
        if ($('pop-worktree')?.classList.contains('open')) renderWorktreePickerPopover();
      }
      return;
    }
    if (t === 'issues_updated') {
      if (Array.isArray(ev.issues)) state.issues = ev.issues;
      updateIssuesBadge();
      if (state.activePanel === 'issues') renderIssuesPanel();
      return;
    }
    if (t === 'issue_config_updated') {
      if (ev.issueConfig) state.issueConfig = ev.issueConfig;
      syncSettingsControls();
      return;
    }
    if (t === 'message_read') {
      if (ev.conv_id === state.activeConvId && ev.message_id) {
        const m = state.activeMessages.find((x) => x.id === ev.message_id);
        if (m) {
          m.meta = { ...(m.meta || {}), read_at: ev.read_at || Date.now() / 1000 };
          cacheConvMessages(ev.conv_id);
        }
        const rc = document.querySelector(`.msg-read-receipt[data-msg-read-id="${CSS.escape(ev.message_id)}"]`);
        if (rc && !rc.classList.contains('is-read')) {
          // Pure GPU class toggle on unified SVG + crossfade stack: zero innerHTML replacement, zero forced reflow, zero flash!
          rc.classList.remove('just-sent');
          rc.classList.add('is-read', 'just-read');
        }
      }
      return;
    }
    // Route ephemeral side-chat events strictly to the right-hand side chat pane (NEVER into sidebar!)
    const isSideConvObj = Boolean(ev.conversation && ev.conversation.is_side_chat);
    const isActiveSideId = Boolean(state.sideChatConv && (ev.conv_id === state.sideChatConv.id || (ev.conversation && ev.conversation.id === state.sideChatConv.id)));
    if (isSideConvObj || isActiveSideId) {
      if (ev.conversation && isActiveSideId) {
        state.sideChatConv = ev.conversation;
        renderSideChatHeader();
      }
      if (!isActiveSideId) return;
      if (t === 'user_message') {
        state.sideChatMessages.push(ev.message);
        renderSideChatMessages(true);
        return;
      }
      if (t === 'turn_start') {
        state.sideChatStreamingBlocks = [];
        renderSideChatMessages(true);
        renderSideChatHeader();
        return;
      }
      if (t === 'thought_delta') {
        if (!state.sideChatStreamingBlocks) state.sideChatStreamingBlocks = [];
        const last = state.sideChatStreamingBlocks[state.sideChatStreamingBlocks.length - 1];
        if (last && last.type === 'thought') last.text += ev.text;
        else state.sideChatStreamingBlocks.push({ type: 'thought', text: ev.text });
        renderSideChatMessages(true);
        return;
      }
      if (t === 'text_delta') {
        if (!state.sideChatStreamingBlocks) state.sideChatStreamingBlocks = [];
        const last = state.sideChatStreamingBlocks[state.sideChatStreamingBlocks.length - 1];
        if (last && last.type === 'text') last.text += ev.text;
        else state.sideChatStreamingBlocks.push({ type: 'text', text: ev.text });
        renderSideChatMessages(true);
        return;
      }
      if (t === 'steps_update') {
        if (!state.sideChatStreamingBlocks) state.sideChatStreamingBlocks = [];
        const idx = state.sideChatStreamingBlocks.findIndex((b) => b.type === 'steps');
        const sb = { type: 'steps', steps: ev.steps || [] };
        if (idx >= 0) state.sideChatStreamingBlocks[idx] = sb;
        else state.sideChatStreamingBlocks.push(sb);
        renderSideChatMessages(true);
        return;
      }
      if (t === 'tool_update') {
        if (!state.sideChatStreamingBlocks) state.sideChatStreamingBlocks = [];
        const idx = state.sideChatStreamingBlocks.findIndex((b) => b.type === 'tool' && b.toolCallId === ev.tool.toolCallId);
        if (idx >= 0) state.sideChatStreamingBlocks[idx] = ev.tool;
        else state.sideChatStreamingBlocks.push(ev.tool);
        renderSideChatMessages(true);
        return;
      }
      if (t === 'turn_done') {
        state.sideChatStreamingBlocks = null;
        if (ev.message) state.sideChatMessages.push(ev.message);
        renderSideChatMessages(true);
        renderSideChatHeader();
        return;
      }
      return;
    }

    if (t === 'conversation_created') {
      state.convMutationSeq += 1;
      if (!state.conversations.some((c) => c.id === ev.conversation.id)) {
        state.conversations.unshift(ev.conversation);
      }
      renderSidebar();
      if (state.activePanel === 'fleet') renderFleetPanel();
      return;
    }
    if (t === 'conversation_updated') {
      state.convMutationSeq += 1;
      const idx = state.conversations.findIndex((c) => c.id === ev.conversation.id);
      if (idx >= 0) state.conversations[idx] = ev.conversation;
      else state.conversations.unshift(ev.conversation);
      renderSidebar();
      if (ev.conversation.id === state.activeConvId) renderHeaderAndComposer();
      if (state.activePanel === 'fleet') renderFleetPanel();
      return;
    }
    if (t === 'conversation_deleted') {
      state.convMutationSeq += 1;
      state.conversations = state.conversations.filter((c) => c.id !== ev.id);
      renderSidebar();
      if (state.activePanel === 'fleet') renderFleetPanel();
      return;
    }
    if (t === 'pinned_order_updated') {
      state.convMutationSeq += 1;
      const ids = ev.ids || [];
      ids.forEach((cid, i) => {
        const conv = state.conversations.find((c) => c.id === cid);
        if (conv) conv.pin_order = i + 1;
      });
      renderSidebar();
      return;
    }
    if (t === 'fleet_stats') {
      state.fleetStats = ev.stats;
      renderSidebar();
      if (state.activePanel === 'fleet') renderFleetPanel();
      return;
    }
    if (t === 'fleet_reloaded') {
      loadState();
      return;
    }
    if (t === 'todos_changed') {
      state.todos = ev.todos || [];
      renderTodos();
      return;
    }
    if (t === 'radar_updated') {
      state.watches = ev.watches || [];
      state.radarRecent = ev.recent || [];
      if (state.activePanel === 'radar') renderRadarPanel();
      return;
    }
    if (t === 'radar_check_done') {
      const n = ev.newCount || 0;
      if (n > 0) {
        toast(`📡 情报雷达精读完成，已推送 ${n} 条深度总结！`, {
          onClick: () => selectConversation(state.mainConvId),
        });
      } else if (ev.busy) {
        toast('📡 情报雷达正在巡检中，请稍候...');
      } else {
        toast('📡 巡检完成，暂无未读新条目');
      }
      return;
    }
    if (t === 'feishu_updated') {
      state.feishuMessages = ev.messages || [];
      if (state.activePanel === 'feishu') renderFeishuPanel();
      return;
    }
    if (t === 'memory_updated') {
      if (ev.memoryWiki) state.memoryWiki = ev.memoryWiki;
      updateMemoryNavDot();
      if (state.activePanel === 'memory') renderMemoryPanel();
      if (state.activeSettingsTab === 'memory' && !$('modal-settings')?.classList.contains('hidden')) {
        renderSettingsMemoryPane();
      }
      return;
    }
    if (t === 'nodes_updated') {
      state.nodes = ev.nodes || [];
      updateNodesBadge();
      if (state.activeSettingsTab === 'nodes' && !$('modal-settings')?.classList.contains('hidden')) {
        renderSettingsNodesPane();
      }
      return;
    }
    if (t === 'worker_job_update') {
      if (ev.job) {
        const idx = (state.workerJobs || []).findIndex((j) => j.id === ev.job.id);
        if (idx >= 0) state.workerJobs[idx] = ev.job;
        else state.workerJobs = [ev.job, ...(state.workerJobs || [])].slice(0, 30);
      }
      if (state.activeSettingsTab === 'nodes' && !$('modal-settings')?.classList.contains('hidden')) {
        renderSettingsNodesPane();
      }
      return;
    }
    if (t === 'dot_seen_done_updated') {
      if (Array.isArray(ev.dotSeenDoneIds)) {
        applyServerSeenDoneIds(ev.dotSeenDoneIds);
      }
      return;
    }
    if (t === 'proactive_message') {
      if (ev.conversation) {
        const idx = state.conversations.findIndex((c) => c.id === ev.conversation.id);
        if (idx >= 0) state.conversations[idx] = ev.conversation;
      }
      const msgMeta = (ev.message && ev.message.meta) || {};
      const completedBgId = msgMeta.bg_job_id || '';
      if (ev.conv_id === state.activeConvId) {
        const isDup = Boolean(ev.message && ev.message.id && state.activeMessages.some((m) => m.id === ev.message.id));
        if (!isDup) {
          if (ev.message && ev.message.id) markMsgPopIn(ev.message.id);
          state.activeMessages.push(ev.message);
          cacheConvMessages(ev.conv_id);
        }
        if (ev.conv_id === state.mainConvId) {
          applyDotBgJobsState(
            Array.isArray(ev.dotBgJobs) ? ev.dotBgJobs : undefined,
            typeof ev.frontdeskBusy === 'boolean' ? ev.frontdeskBusy : undefined,
            { dropJobId: completedBgId, nextRecentDone: Array.isArray(ev.dotRecentDone) ? ev.dotRecentDone : undefined },
          );
          if (!isDup) {
            appendLiveDotMessage(ev.message, {
              forceScroll: false,
              nextFrontdeskBusy: state.frontdeskBusy,
              nextDotBgJobs: state.dotBgJobs,
            });
          } else {
            syncDotWorkingStack(false, false);
          }
          if (state.reportDrawerOpen) renderReportDrawer();
        } else if (!isDup) {
          renderMessages(true, true);
        }
      } else {
        // Always sync live DOT bg jobs even when user is currently viewing another session!
        if (ev.conv_id === state.mainConvId || Array.isArray(ev.dotBgJobs) || completedBgId || Array.isArray(ev.dotRecentDone)) {
          applyDotBgJobsState(
            Array.isArray(ev.dotBgJobs) ? ev.dotBgJobs : undefined,
            typeof ev.frontdeskBusy === 'boolean' ? ev.frontdeskBusy : undefined,
            { dropJobId: completedBgId, nextRecentDone: Array.isArray(ev.dotRecentDone) ? ev.dotRecentDone : undefined },
          );
        }
        state.convMsgCache.delete(ev.conv_id);
        const linkedId = msgMeta.linked_conv_id || '';
        // If user is ALREADY viewing the exact finished child session, they see the result live — no redundant toast!
        if (linkedId && linkedId === state.activeConvId) {
          renderSidebar();
          return;
        }
        const targetId = linkedId || (ev.conv_id || state.mainConvId);
        const isChildSession = Boolean(linkedId);
        const emoji = msgMeta.emoji || (msgMeta.error ? '⚠️' : '✨');
        const rawTitle = (
          msgMeta.linked_conv_title
          || msgMeta.bg_job_title
          || String(msgMeta.title || '').replace(/\s*·\s*(已完成|执行失败)\s*$/, '')
        ).trim();
        const statusWord = msgMeta.error ? '执行失败' : '已完成';
        const toastText = rawTitle
          ? `${emoji} ${statusWord}：${rawTitle}`
          : `Miko 主动消息：${msgMeta.title || '有新动态'}`;
        const dedupKey = ev.message && ev.message.id
          ? `proactive:${ev.message.id}`
          : `proactive:${linkedId || completedBgId || rawTitle}`;
        toast(toastText, {
          dedupKey,
          title: isChildSession ? '点击进入该会话查看结果' : '点击回到 Miko 查看',
          onClick: () => selectConversation(targetId, { revealInSidebar: isChildSession }),
        });
      }
      renderSidebar();
      return;
    }
    if (t === 'user_message' && ev.conv_id === state.activeConvId) {
      ingestLiveMessage(ev.conv_id, ev.message, { forceScroll: false });
      updateScrollBottomBtn({ markUnread: true });
      return;
    }
    if (t === 'conv_live_synced') {
      if (ev.fleetStats) state.fleetStats = ev.fleetStats;
      if (ev.conversation) {
        const idx = state.conversations.findIndex((c) => c.id === ev.conversation.id);
        if (idx >= 0) state.conversations[idx] = ev.conversation;
        else state.conversations.unshift(ev.conversation);
        renderSidebar();
      } else if (ev.fleetStats) {
        renderSidebar();
      }
      if (ev.conv_id === state.activeConvId && !state.streamingBlocks) {
        const stream = $('chat-stream');
        const prevH = stream ? stream.scrollHeight : 0;
        const prevTop = stream ? stream.scrollTop : 0;
        const nearBottom = stream ? (prevH - prevTop - stream.clientHeight < 140) : true;
        const incoming = ev.messages || [];
        // If user already scrolled up and loaded older pages beyond the tail sync window, don't clobber their older history!
        if (!nearBottom && state.activeMessages.length > incoming.length) {
          state.totalMsgCount = Math.max(state.totalMsgCount, ev.totalCount || 0);
          state.externalRunning = Boolean(ev.externalRunning);
          renderHeaderAndComposer();
          return;
        }
        const targetSlice = Math.max(INITIAL_MSG_LIMIT, state.activeMessages.length);
        const trimmed = incoming.length > targetSlice ? incoming.slice(-targetSlice) : incoming;
        state.activeMessages = trimmed;
        state.oldestMsgCursor = trimmed.length ? (trimmed[0].rowid || ev.oldestCursor || null) : null;
        state.totalMsgCount = ev.totalCount || trimmed.length;
        state.hasMoreMessages = Boolean(ev.hasMore || state.totalMsgCount > trimmed.length);
        state.loadingConv = false;
        state.externalRunning = Boolean(ev.externalRunning);
        cacheConvMessages(ev.conv_id);
        renderHeaderAndComposer();
        renderMessages(nearBottom);
      } else if (ev.conv_id && Array.isArray(ev.messages) && ev.messages.length > 0) {
        // Keep background conversation cache hot with the latest live transcript (To-Do steps + active tools)
        // so switching back to that conversation renders live progress in 0ms!
        const incoming = ev.messages.slice(-24);
        state.convMsgCache.set(ev.conv_id, {
          messages: incoming,
          hasMore: Boolean(ev.hasMore || (ev.totalCount || 0) > incoming.length),
          oldestCursor: incoming.length ? (incoming[0].rowid || ev.oldestCursor || null) : null,
          totalCount: ev.totalCount || incoming.length,
          streamingBlocks: null,
          externalRunning: Boolean(ev.externalRunning),
        });
      } else if (ev.conv_id) {
        state.convMsgCache.delete(ev.conv_id);
      }
      return;
    }
    if (t === 'turn_start' && ev.conv_id === state.activeConvId) {
      state.streamingBlocks = [];
      renderMessages(true);
      renderHeaderAndComposer();
      return;
    }
    if (t === 'thought_delta' && ev.conv_id === state.activeConvId) {
      if (!state.streamingBlocks) state.streamingBlocks = [];
      const last = state.streamingBlocks[state.streamingBlocks.length - 1];
      if (last && last.type === 'thought') last.text += ev.text;
      else state.streamingBlocks.push({ type: 'thought', text: ev.text });
      renderMessages(true);
      return;
    }
    if (t === 'text_delta' && ev.conv_id === state.activeConvId) {
      if (!state.streamingBlocks) state.streamingBlocks = [];
      const last = state.streamingBlocks[state.streamingBlocks.length - 1];
      if (last && last.type === 'text') last.text += ev.text;
      else state.streamingBlocks.push({ type: 'text', text: ev.text });
      renderMessages(true);
      return;
    }
    if (t === 'cli_logos_updated') {
      state.cliLogoOverrides = ev.cliLogoOverrides || {};
      renderSidebar();
      renderHeaderAndComposer();
      renderDispatchModelTriggerAndPopover();
      if (state.activeSettingsTab === 'appearance' && !$('modal-settings')?.classList.contains('hidden')) {
        renderSettingsCliLogosPane();
      }
      return;
    }
    if (t === 'cli_profiles_updated') {
      if (Array.isArray(ev.cliOrder) && ev.cliOrder.length) state.cliOrder = ev.cliOrder;
      state.cliProfiles = ev.cliProfiles || state.cliProfiles;
      if (ev.cliHealth) state.cliHealth = ev.cliHealth;
      populateStaticSelects();
      renderSidebar();
      renderHeaderAndComposer();
      renderDispatchModelTriggerAndPopover();
      if (state.activeSettingsTab === 'nodes' && !$('modal-settings')?.classList.contains('hidden')) {
        renderSettingsNodesPane();
      }
      return;
    }
    if (t === 'steps_update' && ev.conv_id === state.activeConvId) {
      if (!state.streamingBlocks) state.streamingBlocks = [];
      const idx = state.streamingBlocks.findIndex((b) => b.type === 'steps');
      const sb = { type: 'steps', steps: ev.steps || [] };
      if (idx >= 0) state.streamingBlocks[idx] = sb;
      else state.streamingBlocks.push(sb);
      renderMessages(true);
      return;
    }
    if (t === 'question_update' && ev.conv_id === state.activeConvId) {
      if (!state.streamingBlocks) state.streamingBlocks = [];
      const q = ev.question;
      const idx = state.streamingBlocks.findIndex((b) => b.type === 'question' && b.toolCallId === q.toolCallId);
      if (idx >= 0) state.streamingBlocks[idx] = q;
      else state.streamingBlocks.push(q);
      renderMessages(true);
      return;
    }
    if (t === 'tool_update' && ev.conv_id === state.activeConvId) {
      if (!state.streamingBlocks) state.streamingBlocks = [];
      const idx = state.streamingBlocks.findIndex((b) => b.type === 'tool' && b.toolCallId === ev.tool.toolCallId);
      if (idx >= 0) state.streamingBlocks[idx] = ev.tool;
      else state.streamingBlocks.push(ev.tool);
      renderMessages(true);
      return;
    }
    if (t === 'turn_done') {
      if (ev.conv_id === state.mainConvId) state.awaitingFrontdeskUntil = 0;
      if (ev.stream_id) markDotStreamFinished(ev.stream_id);
      if (ev.conversation) {
        const idx = state.conversations.findIndex((c) => c.id === ev.conversation.id);
        if (idx >= 0) state.conversations[idx] = ev.conversation;
      }
      if (ev.conv_id === state.activeConvId) {
        state.streamingBlocks = null;
        const isDupTurn = Boolean(ev.message && ev.message.id && state.activeMessages.some((m) => m.id === ev.message.id));
        if (ev.message && !isDupTurn) {
          if (ev.message.id && !ev.wasStreamed) markMsgPopIn(ev.message.id);
          state.activeMessages.push(ev.message);
        }
        cacheConvMessages(ev.conv_id);
        if (isDupTurn) {
          resetDotStreamRunner();
          state.dotStreamingText = '';
          if (ev.conv_id === state.mainConvId) {
            if (typeof ev.frontdeskBusy === 'boolean') state.frontdeskBusy = ev.frontdeskBusy;
            if (Array.isArray(ev.dotBgJobs)) state.dotBgJobs = ev.dotBgJobs;
            reconcileOrphanDotStream(ev.message);
            syncDotWorkingStack(false, false);
          }
          renderHeaderAndComposer();
          renderSidebar();
          return;
        }
        if (ev.conv_id === state.mainConvId && ev.message) {
          if (Array.isArray(ev.dotBgJobs)) {
            const prevJobIds = new Set((state.dotBgJobs || []).map((j) => j.id));
            ev.dotBgJobs.forEach((j) => {
              if (!prevJobIds.has(j.id)) markIndicatorPopIn(j.id);
            });
          }
          const finalText = (ev.message.blocks || [])
            .filter((b) => b.type === 'text')
            .map((b) => b.text || '')
            .join('\n\n')
            .trim();
          const liveEl = $('messages-container')?.querySelector('#dot-live-stream-msg');
          const remainChars = finalText.length - dotStream.shownLen;
          if (liveEl && finalText && remainChars > 4 && document.visibilityState === 'visible') {
            // Smoothly finish gliding out the remaining tail characters before in-place swap!
            // Tight 650ms failsafe guarantees instant completion even if Chrome PWA throttles RAF.
            dotStream.target = finalText;
            dotStream.pendingDone = {
              msg: ev.message,
              nextFrontdeskBusy: typeof ev.frontdeskBusy === 'boolean' ? ev.frontdeskBusy : false,
              nextDotBgJobs: Array.isArray(ev.dotBgJobs) ? ev.dotBgJobs : undefined,
            };
            if (dotStream.pendingDoneTimer) clearTimeout(dotStream.pendingDoneTimer);
            dotStream.pendingDoneTimer = setTimeout(() => {
              if (dotStream.pendingDone) finalizePendingDotStream();
            }, 650);
            if (!dotStream.rafId) {
              dotStream.lastFrameTs = performance.now();
              dotStream.rafId = requestAnimationFrame(stepDotStream);
            }
          } else {
            resetDotStreamRunner();
            state.dotStreamingText = '';
            appendLiveDotMessage(ev.message, {
              forceScroll: false,
              nextFrontdeskBusy: typeof ev.frontdeskBusy === 'boolean' ? ev.frontdeskBusy : false,
              nextDotBgJobs: Array.isArray(ev.dotBgJobs) ? ev.dotBgJobs : undefined,
            });
            reconcileOrphanDotStream(ev.message);
            renderHeaderAndComposer();
          }
        } else {
          if (ev.conv_id === state.mainConvId) {
            resetDotStreamRunner();
            state.dotStreamingText = '';
          }
          if (typeof ev.frontdeskBusy === 'boolean') state.frontdeskBusy = ev.frontdeskBusy;
          renderMessages(true, true);
          renderHeaderAndComposer();
        }
      } else if (ev.conv_id) {
        if (ev.conv_id === state.mainConvId) {
          resetDotStreamRunner();
          state.dotStreamingText = '';
          applyDotBgJobsState(
            Array.isArray(ev.dotBgJobs) ? ev.dotBgJobs : undefined,
            typeof ev.frontdeskBusy === 'boolean' ? ev.frontdeskBusy : false,
          );
        }
        state.convMsgCache.delete(ev.conv_id);
      }
      renderSidebar();
      return;
    }
    if (t === 'queue_updated') {
      const prevIds = new Set(((state.queues[ev.conv_id]) || []).map((x) => x.id));
      const nextQ = ev.queue || [];
      nextQ.forEach((it) => {
        if (it.id && !prevIds.has(it.id)) markQueueItemEnter(it.id);
      });
      state.queues[ev.conv_id] = nextQ;
      if (ev.conv_id === state.activeConvId) {
        renderQueueStrip();
      }
      return;
    }
    if (t === 'permission_request') {
      state.pendingPermissions.push(ev.permission);
      renderPermissions();
      return;
    }
    if (t === 'permission_resolved') {
      state.pendingPermissions = state.pendingPermissions.filter((p) => p.id !== ev.id);
      renderPermissions();
    }
  }

  // ===== SIDEBAR DOCK / COLLAPSE & RESIZERS =====
  function isMobileDrawerMode() {
    return window.innerWidth <= 640;
  }

  function setSidebarOpen(open, persist = true) {
    const sb = $('sidebar');
    const rz = $('sidebar-resizer');
    const bd = $('drawer-backdrop');
    const openBtn = $('btn-open-sidebar');
    if (isMobileDrawerMode()) {
      sb.classList.remove('is-closed');
      sb.classList.toggle('mobile-open', open);
      bd.classList.toggle('open', open);
      rz.classList.add('is-closed');
    } else {
      sb.classList.remove('mobile-open');
      bd.classList.remove('open');
      sb.classList.toggle('is-closed', !open);
      rz.classList.toggle('is-closed', !open);
      if (open) sb.style.width = state.sidebarWidth + 'px';
      state.sidebarOpen = open;
      if (persist) localStorage.setItem('pa_sidebar_open', open ? '1' : '0');
    }
    if (openBtn) {
      // Desktop: show expand button in topbar ONLY when sidebar is collapsed (never duplicate collapse button!)
      const hideInTopbar = !isMobileDrawerMode() && open;
      openBtn.classList.toggle('hidden', hideInTopbar);
      openBtn.classList.remove('active');
      openBtn.title = open ? '收起左侧栏' : '展开并固定左侧栏';
    }
  }

  function toggleSidebar() {
    if (isMobileDrawerMode()) {
      setSidebarOpen(!$('sidebar').classList.contains('mobile-open'), false);
    } else {
      setSidebarOpen($('sidebar').classList.contains('is-closed'), true);
    }
  }

  function initResizers() {
    const bindDrag = (resizerEl, getStart, onMove, onEnd) => {
      if (!resizerEl) return;
      resizerEl.addEventListener('mousedown', (e) => {
        if (isMobileDrawerMode()) return;
        e.preventDefault();
        const startX = e.clientX;
        const startW = getStart();
        document.body.style.userSelect = 'none';
        document.body.style.cursor = 'col-resize';
        const move = (ev) => onMove(startW, ev.clientX - startX);
        const up = () => {
          document.body.style.userSelect = '';
          document.body.style.cursor = '';
          window.removeEventListener('mousemove', move);
          window.removeEventListener('mouseup', up);
          onEnd();
        };
        window.addEventListener('mousemove', move);
        window.addEventListener('mouseup', up);
      });
    };
    bindDrag(
      $('sidebar-resizer'),
      () => $('sidebar').getBoundingClientRect().width,
      (startW, dx) => {
        const w = Math.max(220, Math.min(460, Math.round(startW + dx)));
        state.sidebarWidth = w;
        $('sidebar').style.width = w + 'px';
      },
      () => localStorage.setItem('pa_sidebar_w', String(state.sidebarWidth))
    );
    bindDrag(
      $('panel-resizer'),
      () => (state.reviewDrawerOpen ? $('review-drawer') : (state.sideChatOpen ? $('side-chat-pane') : (state.reportDrawerOpen ? $('report-drawer') : $('side-panel')))).getBoundingClientRect().width,
      (startW, dx) => {
        const isWideEligible = (state.activePanel === 'files' || state.reviewDrawerOpen);
        const maxW = isWideEligible ? Math.min(1180, Math.round(window.innerWidth * 0.72)) : 760;
        const w = Math.max(320, Math.min(maxW, Math.round(startW - dx)));
        state.panelWidth = w;
        if (state.reviewDrawerOpen) {
          applyDrawerWidth($('review-drawer'), w);
          const wideTarget = Math.min(1180, Math.round(window.innerWidth * 0.72));
          const nowWide = w >= wideTarget - 24;
          if (state.reviewWide !== nowWide) {
            state.reviewWide = nowWide;
            syncReviewExpandButton();
          }
        }
        else if (state.sideChatOpen) applyDrawerWidth($('side-chat-pane'), w);
        else if (state.reportDrawerOpen) applyDrawerWidth($('report-drawer'), w);
        else {
          applyDrawerWidth($('side-panel'), w);
          if (state.activePanel === 'files') {
            const wideTarget = Math.min(1180, Math.round(window.innerWidth * 0.72));
            const nowWide = w >= wideTarget - 24;
            if (state.previewWide !== nowWide) {
              state.previewWide = nowWide;
              syncPreviewExpandButton();
            }
          }
        }
      },
      () => localStorage.setItem('pa_panel_w', String(state.panelWidth))
    );
  }

  let _wasMobileDrawer = isMobileDrawerMode();
  function syncResponsiveSidebarLayout() {
    const nowMobile = isMobileDrawerMode();
    if (!nowMobile) {
      setSidebarOpen(state.sidebarOpen, false);
    } else if (!_wasMobileDrawer) {
      // Crossing from landscape/desktop into portrait mobile: close overlay drawer & ensure open button is visible
      setSidebarOpen(false, false);
    } else {
      // Already in portrait mobile (e.g. virtual keyboard or browser bar resize): preserve open state, always show open button
      $('sidebar')?.classList.remove('is-closed');
      $('btn-open-sidebar')?.classList.remove('hidden');
    }
    _wasMobileDrawer = nowMobile;
  }
  window.addEventListener('resize', syncResponsiveSidebarLayout);
  window.addEventListener('orientationchange', () => setTimeout(syncResponsiveSidebarLayout, 80));

  // Mobile Left-Edge Swipe Gesture: swipe right from left edge to pull open sidebar, swipe left to dismiss
  (function initMobileSidebarSwipeGesture() {
    const EDGE_ZONE_PX = 42;
    const LOCK_THRESHOLD_PX = 10;
    let gesture = null;

    function isElVisible(id) {
      const el = $(id);
      return Boolean(el && !el.classList.contains('hidden'));
    }

    function hasBlockingOverlay() {
      if (anyRightDrawerOpen()) return true;
      return (
        isElVisible('modal-settings')
        || isElVisible('modal-dispatch')
        || isElVisible('modal-worktree-pr')
        || isElVisible('img-lightbox')
        || isElVisible('code-viewer')
      );
    }

    function isInsideHorizontalScroller(target) {
      let el = target;
      while (el && el !== document.body) {
        if (el.nodeType === 1) {
          const tag = el.tagName;
          if (tag === 'PRE' || tag === 'TABLE' || tag === 'INPUT' || tag === 'TEXTAREA') {
            if (el.scrollWidth > el.clientWidth + 4) return true;
          }
          if (el.classList?.contains('composer-controls') && el.scrollWidth > el.clientWidth + 4) {
            return true;
          }
        }
        el = el.parentElement;
      }
      return false;
    }

    function cleanupGestureStyles(sb, bd) {
      if (sb) {
        sb.classList.remove('is-dragging');
        sb.style.transform = '';
      }
      if (bd) {
        bd.classList.remove('is-dragging');
        bd.style.opacity = '';
      }
    }

    document.addEventListener('touchstart', (e) => {
      if (!isMobileDrawerMode()) return;
      if (!e.touches || e.touches.length !== 1) {
        gesture = null;
        return;
      }
      const sb = $('sidebar');
      const bd = $('drawer-backdrop');
      if (!sb || !bd) return;
      const t = e.touches[0];
      const isOpen = sb.classList.contains('mobile-open');

      if (!isOpen) {
        if (t.clientX > EDGE_ZONE_PX) return;
        if (hasBlockingOverlay()) return;
        if (isInsideHorizontalScroller(e.target)) return;
        gesture = {
          mode: 'open',
          startX: t.clientX,
          startY: t.clientY,
          lastX: t.clientX,
          startTime: performance.now(),
          locked: false,
          drawerW: Math.min(310, Math.round(window.innerWidth * 0.82)) || 280,
          sb,
          bd,
        };
      } else {
        if (!e.target.closest('#sidebar') && e.target !== bd) return;
        gesture = {
          mode: 'close',
          startX: t.clientX,
          startY: t.clientY,
          lastX: t.clientX,
          startTime: performance.now(),
          locked: false,
          drawerW: sb.getBoundingClientRect().width || 280,
          sb,
          bd,
        };
      }
    }, { passive: true });

    document.addEventListener('touchmove', (e) => {
      if (!gesture || !e.touches || e.touches.length !== 1) return;
      const t = e.touches[0];
      const dx = t.clientX - gesture.startX;
      const dy = t.clientY - gesture.startY;
      gesture.lastX = t.clientX;

      if (!gesture.locked) {
        const absX = Math.abs(dx);
        const absY = Math.abs(dy);
        if (absX < LOCK_THRESHOLD_PX && absY < LOCK_THRESHOLD_PX) return;
        // Abort if user is scrolling vertically or dragging the wrong direction
        if (absY * 1.15 > absX) {
          gesture = null;
          return;
        }
        if ((gesture.mode === 'open' && dx <= 0) || (gesture.mode === 'close' && dx >= 0)) {
          gesture = null;
          return;
        }
        gesture.locked = true;
        gesture.sb.classList.add('is-dragging');
        gesture.bd.classList.add('is-dragging');
      }

      if (e.cancelable) e.preventDefault();
      const w = gesture.drawerW;
      if (gesture.mode === 'open') {
        const clamped = Math.max(0, Math.min(w, dx));
        const progress = clamped / w;
        gesture.sb.style.transform = `translate3d(${Math.round(clamped - w)}px, 0, 0)`;
        gesture.bd.style.opacity = String(progress.toFixed(3));
      } else {
        const clamped = Math.min(0, Math.max(-w, dx));
        const progress = 1 + clamped / w;
        gesture.sb.style.transform = `translate3d(${Math.round(clamped)}px, 0, 0)`;
        gesture.bd.style.opacity = String(Math.max(0, progress).toFixed(3));
      }
    }, { passive: false });

    function finishGesture() {
      if (!gesture) return;
      const g = gesture;
      gesture = null;
      if (!g.locked) return;
      const dx = g.lastX - g.startX;
      const elapsed = Math.max(16, performance.now() - g.startTime);
      const velocity = Math.abs(dx) / elapsed; // px/ms
      const ratio = Math.abs(dx) / g.drawerW;
      cleanupGestureStyles(g.sb, g.bd);

      if (g.mode === 'open') {
        const shouldOpen = dx > 0 && (ratio >= 0.26 || (velocity >= 0.35 && dx > 36));
        setSidebarOpen(shouldOpen, false);
      } else {
        const shouldClose = dx < 0 && (ratio >= 0.24 || (velocity >= 0.35 && Math.abs(dx) > 36));
        setSidebarOpen(!shouldClose, false);
      }
    }

    document.addEventListener('touchend', finishGesture, { passive: true });
    document.addEventListener('touchcancel', () => {
      if (!gesture) return;
      const g = gesture;
      gesture = null;
      if (g.locked) cleanupGestureStyles(g.sb, g.bd);
    }, { passive: true });
  })();

  $('main-agent-card').onclick = () => {
    selectConversation(state.mainConvId);
    if (isMobileDrawerMode()) setSidebarOpen(false, false);
  };
  $('btn-new-dispatch').onclick = () => createInstantSession();
  $('btn-compact-new-session')?.addEventListener('click', (e) => {
    e.stopPropagation();
    createInstantSession();
  });
  $('btn-sidebar-compact')?.addEventListener('click', () => {
    applySidebarCompactMode(!state.sidebarCompact, true);
  });
  $('btn-compact-sort')?.addEventListener('click', (e) => {
    e.stopPropagation();
    const pop = $('pop-sidebar-sort');
    if (pop && !pop.classList.contains('hidden')) closeSidebarSortPopover();
    else openSidebarSortPopover();
  });
  $('pop-sidebar-sort')?.addEventListener('click', (e) => e.stopPropagation());
  applySidebarCompactMode(state.sidebarCompact, false);
  $('theme-switcher').onclick = (e) => {
    const dot = e.target.closest('.theme-dot');
    if (dot) applyTheme(dot.dataset.theme);
  };
  $('btn-sync-history').onclick = async () => {
    toast('↻ 正在同步本机 4 个 CLI 的原生历史对话...');
    try {
      const res = await api('/api/history/sync', { method: 'POST', body: JSON.stringify({ limit_per_cli: 20 }) });
      const c = res.counts || {};
      const summary = Object.entries(c).map(([k, v]) => `${k}:${v.synced}`).join(' · ');
      toast(`✓ 4 CLI 历史已同步 (${summary})`);
    } catch (e) {
      toast(`同步失败：${e.message}`);
    }
  };
  $('btn-refresh-models').onclick = async (e) => {
    e.stopPropagation();
    toast('↻ 正在从 4 个 CLI 实时拉取真实模型目录...');
    try {
      const res = await api('/api/models/refresh', { method: 'POST' });
      state.cliProfiles = res.cliProfiles || state.cliProfiles;
      renderHeaderAndComposer();
      toast('✓ 已同步 4 个 CLI 的全部真实模型');
    } catch (err) {
      toast(`刷新模型失败：${err.message}`);
    }
  };
  $('btn-open-fleet').onclick = () => openPanel('fleet');

  // ===== SETTINGS MODAL =====
  function syncSettingsControls() {
    document.querySelectorAll('#seg-queued-mode .settings-seg-btn').forEach((b) =>
      b.classList.toggle('active', b.dataset.val === state.settings.queuedMode)
    );
    document.querySelectorAll('#seg-send-key .settings-seg-btn').forEach((b) =>
      b.classList.toggle('active', b.dataset.val === state.settings.sendKey)
    );
    document.querySelectorAll('#seg-settings-theme .settings-seg-btn').forEach((b) =>
      b.classList.toggle('active', b.dataset.val === state.theme)
    );
    document.querySelectorAll('#seg-default-perm .settings-seg-btn').forEach((b) =>
      b.classList.toggle('active', b.dataset.val === state.settings.defaultPermissionMode)
    );
    const wtAutoOn = state.worktreeConfig?.auto_create !== false;
    document.querySelectorAll('#seg-wt-auto .settings-seg-btn').forEach((b) =>
      b.classList.toggle('active', b.dataset.val === (wtAutoOn ? 'on' : 'off'))
    );
    if ($('settings-wt-prefix') && state.worktreeConfig) {
      $('settings-wt-prefix').value = state.worktreeConfig.branch_prefix ?? 'miko/';
    }
    if ($('settings-wt-root') && state.worktreeConfig) {
      $('settings-wt-root').value = state.worktreeConfig.base_dir || '';
    }
    const ic = state.issueConfig;
    if (ic) {
      document.querySelectorAll('#seg-issue-autocomment .settings-seg-btn').forEach((b) =>
        b.classList.toggle('active', b.dataset.val === (ic.auto_comment_on_done ? 'on' : 'off'))
      );
      if ($('iss-cfg-gh-repo')) $('iss-cfg-gh-repo').value = ic.github?.repo || '';
      if ($('iss-cfg-gh-token')) $('iss-cfg-gh-token').placeholder = ic.github?.has_token ? `已保存 (${ic.github.token_masked})` : 'GitHub PAT（可选，也可直接复用 gh CLI）';
      if ($('iss-cfg-gl-host')) $('iss-cfg-gl-host').value = ic.gitlab?.host || 'https://gitlab.com';
      if ($('iss-cfg-gl-project')) $('iss-cfg-gl-project').value = ic.gitlab?.project || '';
      if ($('iss-cfg-gl-token')) $('iss-cfg-gl-token').placeholder = ic.gitlab?.has_token ? `已保存 (${ic.gitlab.token_masked})` : 'GitLab Personal Access Token';
      if ($('iss-cfg-ln-team')) $('iss-cfg-ln-team').value = ic.linear?.team || '';
      if ($('iss-cfg-ln-key')) $('iss-cfg-ln-key').placeholder = ic.linear?.has_token ? `已保存 (${ic.linear.token_masked})` : 'Linear API Key';
      if ($('iss-cfg-jr-url')) $('iss-cfg-jr-url').value = ic.jira?.base_url || '';
      if ($('iss-cfg-jr-email')) $('iss-cfg-jr-email').value = ic.jira?.email || '';
      if ($('iss-cfg-jr-token')) $('iss-cfg-jr-token').placeholder = ic.jira?.has_token ? `已保存 (${ic.jira.token_masked})` : 'Jira API Token';
    }
  }

  function switchSettingsTab(tab) {
    state.activeSettingsTab = tab || 'general';
    document.querySelectorAll('#modal-settings .settings-nav-item').forEach((b) =>
      b.classList.toggle('active', b.dataset.stab === state.activeSettingsTab)
    );
    document.querySelectorAll('#modal-settings .settings-pane').forEach((p) =>
      p.classList.toggle('hidden', p.dataset.spane !== state.activeSettingsTab)
    );
    if (state.activeSettingsTab === 'nodes') {
      renderSettingsNodesPane();
      refreshNodesFromServer(true);
    } else if (state.activeSettingsTab === 'appearance') {
      renderSettingsCliLogosPane();
    } else if (state.activeSettingsTab === 'memory') {
      renderSettingsMemoryPane();
      api('/api/memory').then((mw) => {
        if (mw) {
          state.memoryWiki = mw;
          renderSettingsMemoryPane();
        }
      }).catch(() => {});
    }
  }

  function openSettingsModal(tab = 'general') {
    switchSettingsTab(tab);
    syncSettingsControls();
    $('modal-settings')?.classList.remove('hidden');
  }

  function closeSettingsModal() {
    $('modal-settings')?.classList.add('hidden');
  }

  $('btn-open-settings')?.addEventListener('click', () => openSettingsModal('general'));
  $('btn-close-settings')?.addEventListener('click', closeSettingsModal);
  $('modal-settings')?.addEventListener('click', (e) => {
    if (e.target === $('modal-settings')) closeSettingsModal();
  });
  document.querySelectorAll('#modal-settings .settings-nav-item').forEach((b) => {
    b.addEventListener('click', () => switchSettingsTab(b.dataset.stab));
  });
  document.querySelectorAll('#seg-queued-mode .settings-seg-btn').forEach((b) => {
    b.addEventListener('click', () => {
      saveSettings({ queuedMode: b.dataset.val });
      state.composerRunModeOverride = null;
      syncSettingsControls();
      renderHeaderAndComposer();
      toast(b.dataset.val === 'immediate' ? '默认模式已设为：Steering 立即插入' : '默认模式已设为：Queue 排队等待');
    });
  });
  document.querySelectorAll('#seg-send-key .settings-seg-btn').forEach((b) => {
    b.addEventListener('click', () => {
      saveSettings({ sendKey: b.dataset.val });
      syncSettingsControls();
      renderHeaderAndComposer();
      toast(b.dataset.val === 'cmd_enter' ? '快捷键已设为：⌘/Ctrl + Enter 发送' : '快捷键已设为：Enter 发送');
    });
  });
  document.querySelectorAll('#seg-settings-theme .settings-seg-btn').forEach((b) => {
    b.addEventListener('click', () => {
      applyTheme(b.dataset.val);
      syncSettingsControls();
    });
  });
  document.querySelectorAll('#seg-default-perm .settings-seg-btn').forEach((b) => {
    b.addEventListener('click', () => {
      saveSettings({ defaultPermissionMode: b.dataset.val });
      syncSettingsControls();
      toast(`新会话默认权限已设为：${b.dataset.val === 'ask' ? 'Ask Review' : 'Auto'}`);
    });
  });

  // Shared Memory Settings Handlers
  document.querySelectorAll('#seg-memory-enabled .settings-seg-btn').forEach((b) => {
    b.addEventListener('click', async () => {
      const nextOn = b.dataset.val === 'on';
      await saveMemoryConfigPatch(
        { enabled: nextOn, syncHooks: true, initIfMissing: nextOn },
        nextOn ? '共同记忆已开启，并已同步至本地 CLI' : '共同记忆已关闭（本地记忆文件已完整保留）',
      );
    });
  });
  document.querySelectorAll('#seg-memory-autocurate .settings-seg-btn').forEach((b) => {
    b.addEventListener('click', async () => {
      const nextOn = b.dataset.val === 'on';
      await saveMemoryConfigPatch(
        { autoCurate: nextOn, syncHooks: false },
        nextOn ? '已开启每日自动编纂（Curator）' : '已关闭每日自动编纂',
      );
    });
  });
  $('settings-memory-hour')?.addEventListener('change', async (e) => {
    const h = Number(e.target.value);
    if (!Number.isFinite(h)) return;
    await saveMemoryConfigPatch(
      { curateHour: h, syncHooks: false },
      `每日自动编纂时间已设为 ${String(h).padStart(2, '0')}:00`,
    );
  });
  $('btn-memory-browse-dir')?.addEventListener('click', async () => {
    const picker = $('mem-dir-picker');
    if (!picker) return;
    const willOpen = picker.classList.contains('hidden');
    picker.classList.toggle('hidden', !willOpen);
    if (willOpen) {
      await loadSettingsMemoryDirPicker($('settings-memory-root')?.value || '');
    }
  });
  $('btn-mem-dir-up')?.addEventListener('click', () => {
    if (_memPickerParent) loadSettingsMemoryDirPicker(_memPickerParent);
  });
  $('btn-mem-dir-use')?.addEventListener('click', () => {
    if (_memPickerPath && $('settings-memory-root')) {
      $('settings-memory-root').value = _memPickerPath;
    }
    $('mem-dir-picker')?.classList.add('hidden');
  });
  async function submitMemoryRootDir() {
    const rootVal = ($('settings-memory-root')?.value || '').trim();
    if (!rootVal) {
      toast('请先填写记忆库目录路径');
      return;
    }
    const res = await saveMemoryConfigPatch(
      { root: rootVal, initIfMissing: true, syncHooks: true },
      null,
    );
    if (res && res.ok) {
      $('mem-dir-picker')?.classList.add('hidden');
      const created = (res.init && res.init.created) || [];
      if (created.length) {
        toast(`已切换目录并自动初始化 Compiled Wiki（新建 ${created.length} 项）`);
      } else {
        toast('记忆库目录已保存并同步生效');
      }
    }
  }
  $('btn-memory-save-dir')?.addEventListener('click', submitMemoryRootDir);
  $('settings-memory-root')?.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      e.preventDefault();
      submitMemoryRootDir();
    }
  });
  $('btn-memory-sync-hooks')?.addEventListener('click', async () => {
    try {
      const res = await api('/api/memory/hooks/sync', { method: 'POST', body: '{}' });
      if (res && res.memoryWiki) state.memoryWiki = res.memoryWiki;
      renderSettingsMemoryPane();
      if (state.activePanel === 'memory') renderMemoryPanel();
      toast('已将 Miko 共同记忆 Hook 同步挂载到全部本地 CLI');
    } catch (e) {
      toast(`同步挂载失败：${e.message}`);
    }
  });
  $('btn-memory-lint')?.addEventListener('click', async () => {
    try {
      const res = await api('/api/memory/lint', { method: 'POST', body: '{}' });
      if (res && res.memoryWiki) state.memoryWiki = res.memoryWiki;
      renderSettingsMemoryPane();
      const lint = res.lint || {};
      const chips = (lint.checks || [])
        .map((c) => `<span class="mem-check-chip ${c.ok ? 'ok' : 'bad'}">${c.ok ? '✓' : '✕'} ${escHtml(c.name)}：${escHtml(c.detail)}</span>`)
        .join('');
      const errs = (lint.errors || []).map((x) => `<div style="color:#f87171;margin-top:4px;">• ${escHtml(x)}</div>`).join('');
      const warns = (lint.warnings || []).map((x) => `<div style="color:#fbbf24;margin-top:4px;">• ${escHtml(x)}</div>`).join('');
      renderMemoryFeedback(
        `<div><strong>${lint.ok ? '✓ 5 项健康检查全部通过' : '⚠ 发现待修复项'}</strong></div>`
        + `<div class="mem-check-grid">${chips}</div>${errs}${warns}`,
      );
      toast(lint.ok ? '共同记忆 5 项健康检查全部通过' : `发现 ${(lint.errors || []).length} 项异常`);
    } catch (e) {
      toast(`健康检查失败：${e.message}`);
    }
  });
  $('btn-memory-curate-now')?.addEventListener('click', async () => {
    try {
      const res = await api('/api/memory/curate', { method: 'POST', body: JSON.stringify({ force: false }) });
      if (res && res.memoryWiki) state.memoryWiki = res.memoryWiki;
      renderSettingsMemoryPane();
      if (res.skipped) {
        renderMemoryFeedback(`<div><strong>当前暂无新增量</strong>：${escHtml(res.reason || '无需编纂')}</div>`);
        toast('当前暂无新增便签或轨迹增量');
      } else if (res.convId) {
        renderMemoryFeedback(`<div><strong>已派发编纂任务</strong>：${escHtml(res.title || '共同记忆编纂')}（inbox ${res.counts?.inboxNotes || 0} 条 · 轨迹 ${res.counts?.engineHighlights || 0} 条）</div>`);
        toast('已启动共同记忆编纂整理任务', {
          onClick: () => {
            closeSettingsModal();
            selectConversation(res.convId);
          },
        });
      }
    } catch (e) {
      toast(`触发编纂失败：${e.message}`);
    }
  });
  $('btn-settings-memory-open-panel')?.addEventListener('click', () => {
    closeSettingsModal();
    openPanel('memory');
  });
  $('btn-memory-open-settings')?.addEventListener('click', () => openSettingsModal('memory'));
  $('composer-run-mode')?.addEventListener('click', (e) => {
    const btn = e.target.closest('.run-mode-btn');
    if (!btn) return;
    state.composerRunModeOverride = btn.dataset.mode;
    renderHeaderAndComposer();
    $('prompt-input')?.focus();
  });

  let logoutConfirmUntil = 0;
  $('btn-logout').onclick = async () => {
    const now = Date.now();
    if (now > logoutConfirmUntil) {
      logoutConfirmUntil = now + 3500;
      toast('再点一次退出登录按钮确认退出');
      return;
    }
    await fetch('/api/auth/logout', { method: 'POST' });
    window.location.replace('/login');
  };
  $('btn-collapse-sidebar').onclick = () => setSidebarOpen(false);
  $('btn-open-sidebar').onclick = () => toggleSidebar();
  $('drawer-backdrop').onclick = () => setSidebarOpen(false, false);
  $('img-lightbox')?.addEventListener('click', () => $('img-lightbox').classList.add('hidden'));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      $('img-lightbox')?.classList.add('hidden');
      closeSettingsModal();
      if (state.dotJobsTrayOpen) {
        closeDotJobsPopoverAnimated();
      }
      if (state.reportDrawerOpen) {
        setReportDrawerVisible(false);
      }
      if (state.reviewDrawerOpen) {
        setReviewDrawerVisible(false);
      }
    }
  });
  $('btn-open-report-drawer')?.addEventListener('click', () => {
    if (state.reportDrawerOpen) setReportDrawerVisible(false);
    else openReportDrawer();
  });
  $('btn-close-report-drawer')?.addEventListener('click', () => setReportDrawerVisible(false));
  $('btn-drawer-create-digest')?.addEventListener('click', () => createBatchDigestCard());
  $('dot-jobs-bar')?.addEventListener('click', (e) => {
    e.stopPropagation();
    if (state.dotJobsTrayOpen) {
      closeDotJobsPopoverAnimated();
    } else {
      state.dotJobsTrayOpen = true;
      renderDotJobsTray();
    }
  });
  $('dot-jobs-popover')?.addEventListener('click', (e) => e.stopPropagation());

  $('conv-search').oninput = () => renderSidebar();
  $('group-mode-bar').onclick = (e) => {
    const btn = e.target.closest('.group-tab');
    if (!btn) return;
    state.groupMode = btn.dataset.mode;
    document.querySelectorAll('.group-tab').forEach((b) => b.classList.toggle('active', b === btn));
    renderSidebar();
  };
  $('btn-toggle-all-groups').onclick = () => {
    const keys = state.visibleGroupKeys || [];
    if (!keys.length) return;
    const allCollapsed = keys.every((k) => state.collapsedGroups.has(k));
    if (allCollapsed) {
      keys.forEach((k) => state.collapsedGroups.delete(k));
    } else {
      keys.forEach((k) => state.collapsedGroups.add(k));
    }
    renderSidebar();
  };

  $('btn-header-pin').onclick = () => {
    const conv = getActiveConv();
    if (conv && !conv.is_main) patchConversation(conv.id, { pinned: !conv.pinned });
  };

  document.querySelectorAll('.panel-toggle-btn[data-panel], .editor-tab[data-panel]').forEach((b) => {
    b.onclick = () => {
      const p = b.dataset.panel;
      if (b.classList.contains('panel-toggle-btn') && state.activePanel === p) openPanel(null);
      else {
        openPanel(p);
        if (b.classList.contains('editor-tab')) {
          b.scrollIntoView({ behavior: 'smooth', inline: 'nearest', block: 'nearest' });
        }
      }
    };
  });
  const editorTabsEl = document.querySelector('.editor-tabs');
  if (editorTabsEl) {
    editorTabsEl.addEventListener('wheel', (e) => {
      if (Math.abs(e.deltaY) > Math.abs(e.deltaX) && editorTabsEl.scrollWidth > editorTabsEl.clientWidth) {
        e.preventDefault();
        editorTabsEl.scrollLeft += e.deltaY;
      }
    }, { passive: false });
  }
  $('btn-close-panel').onclick = () => openPanel(null);

  $('btn-quick-radar').onclick = () => triggerRadarCheck(null);
  $('btn-quick-feishu').onclick = () => triggerFeishuSync(null);
  $('btn-radar-run-now').onclick = () => triggerRadarCheck(null);
  $('btn-feishu-sync-now').onclick = () => triggerFeishuSync(null);
  $('btn-memory-refresh').onclick = async () => {
    state.memoryWiki = await api('/api/memory');
    renderMemoryPanel('');
  };
  $('btn-settings-nodes-refresh')?.addEventListener('click', () => refreshNodesFromServer(false));
  $('settings-node-add-form')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const inp = $('settings-node-new-name');
    const name = (inp?.value || '').trim();
    if (!name) return;
    try {
      await createWorkerPairingToken(name);
      inp.value = '';
    } catch (err) {
      toast(`生成令牌失败：${err.message}`);
    }
  });
  const termFontBtn = $('btn-term-font');
  if (termFontBtn) {
    termFontBtn.onclick = () => {
      if (!state.term) return;
      const steps = [11.5, 12.5, 13.5];
      const cur = Number(state.term.options.fontSize) || 12.5;
      const next = steps[(steps.indexOf(cur) + 1) % steps.length];
      state.term.options.fontSize = next;
      localStorage.setItem('pa_term_font', String(next));
      fitTerminal();
      toast(`终端字号：${next}px`, 'info');
    };
  }
  const termClearBtn = $('btn-term-clear');
  if (termClearBtn) {
    termClearBtn.onclick = () => {
      if (state.term) state.term.clear();
    };
  }
  $('btn-term-reconn').onclick = () => {
    if (state.termWs) {
      try { state.termWs.close(); } catch {}
    }
    state.termWs = null;
    ensureTerminal();
  };

  // Main Agent quick chips (optional if present)
  const mainQuickBar = $('main-quick-bar');
  if (mainQuickBar) {
    mainQuickBar.onclick = async (e) => {
      const chip = e.target.closest('.qchip');
      if (!chip) return;
      const cmd = chip.dataset.cmd;
      if (cmd === 'dispatch') createInstantSession();
      if (cmd === 'radar') triggerRadarCheck(null);
      if (cmd === 'feishu') triggerFeishuSync(null);
      if (cmd === 'todo') openPanel('todo');
      if (cmd === 'fleet120') {
        await api('/api/fleet/demo', { method: 'POST', body: JSON.stringify({ action: 'seed', count: 120 }) });
        toast('🚀 已生成 120 个跨 4 CLI / 多项目并发示例 Session！');
        openPanel('fleet');
      }
    };
  }

  // Composer controls
  function positionCliPopover(anchorEl = null) {
    positionAnchoredPopover($('pop-cli-model'), anchorEl || $('btn-cli-model-trigger'), 330);
  }
  $('btn-cli-model-trigger').onclick = (e) => {
    e.stopPropagation();
    $('pop-cwd').classList.remove('open');
    $('pop-worktree')?.classList.remove('open');
    $('pop-dispatch-model')?.classList.remove('open');
    const pop = $('pop-cli-model');
    const opening = !pop.classList.contains('open');
    if (opening) positionCliPopover($('btn-cli-model-trigger'));
    pop.classList.toggle('open', opening);
  };
  $('btn-dispatch-model-trigger').onclick = (e) => {
    e.stopPropagation();
    $('pop-cwd').classList.remove('open');
    $('pop-worktree')?.classList.remove('open');
    $('pop-cli-model').classList.remove('open');
    const pop = $('pop-dispatch-model');
    const opening = !pop.classList.contains('open');
    if (opening) {
      renderDispatchModelTriggerAndPopover();
      positionAnchoredPopover(pop, $('btn-dispatch-model-trigger'), 330);
    }
    pop.classList.toggle('open', opening);
  };
  $('pop-dispatch-model')?.addEventListener('click', (e) => e.stopPropagation());
  $('pre-cli-btn').onclick = (e) => {
    e.stopPropagation();
    $('pop-cwd').classList.remove('open');
    $('pop-worktree')?.classList.remove('open');
    const pop = $('pop-cli-model');
    const opening = !pop.classList.contains('open');
    if (opening) positionCliPopover($('pre-cli-btn'));
    pop.classList.toggle('open', opening);
  };
  $('pre-cwd-btn').onclick = (e) => {
    e.stopPropagation();
    $('pop-cli-model').classList.remove('open');
    $('pop-worktree')?.classList.remove('open');
    const pop = $('pop-cwd');
    const opening = !pop.classList.contains('open');
    if (opening) {
      $('pop-new-project-form')?.classList.add('hidden');
      renderProjectPickerPopover();
      positionAnchoredPopover(pop, $('pre-cwd-btn'), 330);
    }
    pop.classList.toggle('open', opening);
  };
  $('pre-worktree-btn')?.addEventListener('click', (e) => {
    e.stopPropagation();
    $('pop-cli-model')?.classList.remove('open');
    $('pop-dispatch-model')?.classList.remove('open');
    $('pop-cwd')?.classList.remove('open');
    $('pop-add-context')?.classList.remove('open');
    $('btn-composer-add')?.classList.remove('open');
    const pop = $('pop-worktree');
    if (!pop) return;
    const opening = !pop.classList.contains('open');
    if (opening) {
      renderWorktreePickerPopover();
      positionAnchoredPopover(pop, $('pre-worktree-btn'), 304);
      refreshAllWorktrees(true);
    }
    pop.classList.toggle('open', opening);
  });
  $('pop-worktree')?.addEventListener('click', (e) => e.stopPropagation());
  $('pop-wt-new-toggle')?.addEventListener('click', async () => {
    const conv = getActiveConv();
    if (!conv || !conv.is_draft) return;
    const nextVal = !getDraftNewWorktreeEnabled(conv);
    await patchConversation(conv.id, { work_in_new_worktree: nextVal });
    renderWorktreePickerPopover();
  });
  $('pop-cwd').addEventListener('click', (e) => e.stopPropagation());
  $('btn-toggle-new-project')?.addEventListener('click', () => {
    const form = $('pop-new-project-form');
    if (!form) return;
    const opening = form.classList.contains('hidden');
    form.classList.toggle('hidden', !opening);
    if (opening) {
      if ($('new-proj-name')) $('new-proj-name').value = '';
      loadCwdPickerDir(getCodeDir());
      positionAnchoredPopover($('pop-cwd'), $('pre-cwd-btn'), 340);
      requestAnimationFrame(() => $('new-proj-name')?.focus());
    }
  });
  $('btn-cancel-new-project')?.addEventListener('click', () => {
    $('pop-new-project-form')?.classList.add('hidden');
  });
  $('btn-create-new-project')?.addEventListener('click', async () => {
    const name = ($('new-proj-name')?.value || '').trim();
    const pathVal = ($('pop-cwd-input')?.value || '').trim();
    if (!pathVal) {
      toast('请填写项目工作目录路径');
      return;
    }
    try {
      const res = await api('/api/projects', {
        method: 'POST',
        body: JSON.stringify({ name: name || undefined, path: pathVal }),
      });
      const proj = res.project;
      if (proj) {
        if (!state.projects.some((p) => p.id === proj.id)) state.projects.push(proj);
        const conv = getActiveConv();
        if (conv && !conv.is_main) {
          const patch = { project_id: proj.id, project_name: proj.name, cwd: proj.path };
          if (conv.is_draft) patch.work_in_new_worktree = null;
          await patchConversation(conv.id, patch);
        }
        $('pop-new-project-form')?.classList.add('hidden');
        $('pop-cwd').classList.remove('open');
        refreshAllWorktrees(true, true);
        renderSidebar();
        toast(`✓ 已创建并选中项目「${proj.name}」`);
      }
    } catch (err) {
      toast(`创建项目失败：${err.message}`);
    }
  });
  $('btn-select-no-project')?.addEventListener('click', async () => {
    const conv = getActiveConv();
    if (conv && !conv.is_main) {
      await patchConversation(conv.id, {
        project_id: '',
        project_name: '',
        cwd: getHomeDir(),
      });
    }
    $('pop-cwd').classList.remove('open');
  });
  $('btn-cwd-up')?.addEventListener('click', () => {
    if (state.cwdBrowseParent) loadCwdPickerDir(state.cwdBrowseParent);
  });
  $('pop-cwd-input')?.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      e.preventDefault();
      const val = ($('pop-cwd-input').value || '').trim();
      if (val) loadCwdPickerDir(val);
    }
  });
  $('pre-purpose-select').onchange = (e) => {
    const conv = getActiveConv();
    if (conv && !conv.is_main) patchConversation(conv.id, { purpose: e.target.value });
  };
  $('pre-prefix-input').onblur = (e) => {
    const conv = getActiveConv();
    if (conv && !conv.is_main) patchConversation(conv.id, { project_prefix: e.target.value.trim() });
  };
  $('pre-prefix-input').addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      e.preventDefault();
      e.target.blur();
    }
  });
  $('btn-cancel-reply')?.addEventListener('click', () => clearDotReplyTo());
  $('chat-stream')?.addEventListener('scroll', () => {
    if (Date.now() - dotEmojiPickerOpenedAt > 200) closeDotEmojiPicker();
  }, { passive: true });
  document.addEventListener('click', (e) => {
    if (!e.target?.closest?.('#dot-emoji-picker') && !e.target?.closest?.('.dot-side-btn')) {
      closeDotEmojiPicker();
    }
  });
  window.addEventListener('resize', () => {
    closeConvContextMenu();
    closeDotEmojiPicker();
    autoResizePromptInput();
    if ($('pop-cli-model')?.classList.contains('open')) positionCliPopover();
    if ($('pop-dispatch-model')?.classList.contains('open')) positionAnchoredPopover($('pop-dispatch-model'), $('btn-dispatch-model-trigger'), 330);
    if ($('pop-cwd')?.classList.contains('open')) positionAnchoredPopover($('pop-cwd'), $('pre-cwd-btn'), 340);
    if ($('pop-worktree')?.classList.contains('open')) positionAnchoredPopover($('pop-worktree'), $('pre-worktree-btn'), 304);
  });
  $('sidebar-scroll')?.addEventListener('scroll', () => {
    closeConvContextMenu();
    closeSidebarSortPopover();
  }, { passive: true });
  $('btn-cv-close')?.addEventListener('click', closeCodeViewer);
  $('modal-code-viewer')?.addEventListener('click', (e) => {
    if (e.target === $('modal-code-viewer')) closeCodeViewer();
  });
  $('btn-cv-copy-path')?.addEventListener('click', async () => {
    if (!currentCodeViewerState.path) return;
    await copyText(currentCodeViewerState.path);
    toast('已复制文件路径');
  });
  $('btn-cv-copy-code')?.addEventListener('click', async () => {
    if (!currentCodeViewerState.content) return;
    await copyText(currentCodeViewerState.content);
    toast('已复制代码内容');
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeCodeViewer();
      closeCmdMenu();
      closeConvContextMenu();
      closeFileContextMenu();
      closeDotEmojiPicker();
      if (state.replyTo) clearDotReplyTo();
      $('pop-cli-model')?.classList.remove('open');
      $('pop-dispatch-model')?.classList.remove('open');
      $('pop-cwd')?.classList.remove('open');
      $('pop-worktree')?.classList.remove('open');
      closeSidebarSortPopover();
      $('pop-add-context')?.classList.remove('open');
      $('btn-composer-add')?.classList.remove('open');
    }
  });
  $('pop-cli-model').addEventListener('click', (e) => e.stopPropagation());
  // Global safeguard: previewable images / HTML / Markdown / SVG / PDF / media open in right preview drawer; code opens code viewer; other links open new tab
  document.addEventListener('click', (e) => {
    const img = e.target?.closest?.('img.md-preview-img');
    if (img && !e.target?.closest?.('#panel-files .pv-img-canvas')) {
      const src = img.currentSrc || img.getAttribute('src') || '';
      if (src) {
        e.preventDefault();
        e.stopPropagation();
        if (img.closest('#panel-files .pv-md-article')) {
          openImageLightbox(src);
          return;
        }
        const name = (img.getAttribute('alt') || '').trim() || src.split('?')[0].split('/').filter(Boolean).pop() || '图片预览';
        openPreviewDrawer({
          id: `img:${src}`,
          kind: 'image',
          title: name,
          subtitle: src.startsWith('/api/local-raw/') ? shortPath('/' + decodeURIComponent(src.slice('/api/local-raw/'.length))) : '',
          url: src,
        });
        return;
      }
    }
    const a = e.target?.closest?.('a[href]');
    if (!a) return;
    const href = (a.getAttribute('href') || '').trim();
    if (!href || href.startsWith('#') || href.toLowerCase().startsWith('javascript:')) return;
    const mdCtxRoot = a.closest('[data-md-base-dir]');
    const ctxBaseDir = (mdCtxRoot && mdCtxRoot.dataset && mdCtxRoot.dataset.mdBaseDir) || '';
    const parsedLink = parseFileLinkHref(href, ctxBaseDir);
    const filePath = a.dataset.filePath || (parsedLink?.path || '');
    if (filePath) {
      e.preventDefault();
      e.stopPropagation();
      const parsed = parsedLink || {};
      const ls = parseInt(a.dataset.lineStart || '', 10) || parsed.lineStart || 0;
      const le = parseInt(a.dataset.lineEnd || '', 10) || parsed.lineEnd || 0;
      const pvKind = detectPreviewKind(filePath, false);
      openPreviewDrawer({
        id: `file:${filePath}`,
        kind: (pvKind && !ls) ? pvKind : 'code',
        title: filePath.split('/').filter(Boolean).pop() || filePath,
        subtitle: shortPath(filePath),
        filePath,
        lineStart: ls,
        lineEnd: le,
        url: toLocalRawUrl(filePath),
      });
      return;
    }
    if (!e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey) {
      const remoteKind = detectPreviewKind(href, true);
      if (remoteKind && a.closest('.md-body, .msg, .pv-md-article, .report-drawer-body')) {
        e.preventDefault();
        e.stopPropagation();
        const label = (a.textContent || '').trim() || href.split('?')[0].split('/').filter(Boolean).pop() || href;
        openPreviewDrawer({
          id: `url:${href}`,
          kind: remoteKind,
          title: label.slice(0, 64),
          subtitle: href,
          url: href,
          isRemote: true,
        });
        return;
      }
    }
    a.setAttribute('target', '_blank');
    a.setAttribute('rel', 'noopener noreferrer');
  }, true);

  // Right-click context menu on chat file links (.file-link-chip) for 1-click download / preview / copy path
  document.addEventListener('contextmenu', (e) => {
    const a = e.target?.closest?.('a.file-link-chip[data-file-path]');
    if (!a) return;
    const fp = (a.dataset.filePath || '').trim();
    if (!fp) return;
    e.preventDefault();
    e.stopPropagation();
    openFileContextMenu(fp, e.clientX, e.clientY, {
      title: fp.split('/').filter(Boolean).pop() || (a.textContent || '').trim(),
      lineStart: parseInt(a.dataset.lineStart || '', 10) || 0,
      lineEnd: parseInt(a.dataset.lineEnd || '', 10) || 0,
    });
  }, true);

  document.addEventListener('click', (e) => {
    if (!e.target.closest('#conv-ctx-menu') && !e.target.closest('.act-more')) {
      closeConvContextMenu();
    }
    if (!e.target.closest('#file-ctx-menu')) {
      closeFileContextMenu();
    }
    if (!e.target.closest('#pop-cli-model') && !e.target.closest('#btn-cli-model-trigger') && !e.target.closest('#pre-cli-btn')) {
      $('pop-cli-model').classList.remove('open');
    }
    if (!e.target.closest('#pop-dispatch-model') && !e.target.closest('#btn-dispatch-model-trigger')) {
      $('pop-dispatch-model')?.classList.remove('open');
    }
    if (!e.target.closest('#pop-cwd') && !e.target.closest('#pre-cwd-btn')) {
      $('pop-cwd').classList.remove('open');
    }
    if (!e.target.closest('#pop-worktree') && !e.target.closest('#pre-worktree-btn')) {
      $('pop-worktree')?.classList.remove('open');
    }
    if (!e.target.closest('#pop-sidebar-sort') && !e.target.closest('#btn-compact-sort')) {
      closeSidebarSortPopover();
    }
    if (!e.target.closest('#pop-add-context') && !e.target.closest('#btn-composer-add')) {
      $('pop-add-context')?.classList.remove('open');
      $('btn-composer-add')?.classList.remove('open');
    }
    if (cmdMenu.open && !e.target.closest('#composer-cmd-menu') && !e.target.closest('#prompt-input')) {
      closeCmdMenu();
    }
    if (state.dotJobsTrayOpen && !e.target.closest('#dot-jobs-tray')) {
      closeDotJobsPopoverAnimated();
    }
  });
  $('btn-composer-add')?.addEventListener('click', (e) => {
    e.stopPropagation();
    closeCmdMenu();
    $('pop-cli-model')?.classList.remove('open');
    $('pop-dispatch-model')?.classList.remove('open');
    $('pop-cwd')?.classList.remove('open');
    $('pop-worktree')?.classList.remove('open');
    const pop = $('pop-add-context');
    const opening = !pop.classList.contains('open');
    if (opening) renderAddContextPopover();
    pop.classList.toggle('open', opening);
    $('btn-composer-add').classList.toggle('open', opening);
    if (opening) positionAnchoredPopover(pop, $('btn-composer-add'), 224);
  });
  $('pop-add-context')?.addEventListener('click', (e) => e.stopPropagation());
  $('composer-file-input')?.addEventListener('change', (e) => {
    if (e.target.files && e.target.files.length) addAttachmentFiles(e.target.files);
    e.target.value = '';
  });
  const composerBox = document.querySelector('.composer');
  if (composerBox) {
    composerBox.addEventListener('dragover', (e) => {
      if (e.dataTransfer && e.dataTransfer.types && Array.from(e.dataTransfer.types).includes('Files')) {
        e.preventDefault();
        composerBox.classList.add('drag-over');
      }
    });
    composerBox.addEventListener('dragleave', (e) => {
      if (!composerBox.contains(e.relatedTarget)) composerBox.classList.remove('drag-over');
    });
    composerBox.addEventListener('drop', (e) => {
      composerBox.classList.remove('drag-over');
      if (e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files.length) {
        e.preventDefault();
        addAttachmentFiles(e.dataTransfer.files);
      }
    });
  }
  $('btn-send').onclick = sendPrompt;
  $('btn-stop').onclick = async () => {
    const conv = getActiveConv();
    if (conv) await api(`/api/conversations/${conv.id}/cancel`, { method: 'POST' });
  };
  const promptEd = $('prompt-input');
  if (promptEd) {
    promptEd.addEventListener('compositionstart', () => {
      // Immediately hide ghost text the instant IME composition begins (zero overlap with Pinyin!)
      hidePromptGhost();
    });
    promptEd.addEventListener('compositionend', () => {
      renderPromptGhost();
    });
    promptEd.addEventListener('beforeinput', (e) => {
      // Mobile / iPhone Duo: Space on an empty composer accepts the ghost suggestion cleanly!
      if (
        isMobileTouchInput()
        && !cmdMenu.open
        && e.inputType === 'insertText'
        && e.data === ' '
        && getActiveGhostSuggestion()
      ) {
        e.preventDefault();
        acceptPromptGhost();
      }
    });
  }
  bindRichEditor($('prompt-input'), {
    onSend: sendPrompt,
    onInput: () => {
      // Mobile fallback when virtual keyboard inserts a single space without firing keydown/beforeinput
      const ed = $('prompt-input');
      if (
        isMobileTouchInput()
        && !cmdMenu.open
        && state.ghostVisible
        && ed
        && !ed.querySelector('.inline-quote-chip, .inline-mention-chip')
        && (ed.textContent || '').replace(/\u200B/g, '') === ' '
      ) {
        clearEditor(ed);
        if (acceptPromptGhost()) return;
      }
      saveCurrentInputDraft();
      updateCmdMenuFromCaret();
      renderPromptGhost();
    },
    onPasteFiles: (files) => addAttachmentFiles(files),
    onKeyDownIntercept: (e) => {
      if (cmdMenu.open) {
        if (e.key === 'ArrowDown') {
          e.preventDefault();
          cmdMenu.activeIdx = (cmdMenu.activeIdx + 1) % Math.max(1, cmdMenu.items.length);
          renderCmdMenu();
          return true;
        }
        if (e.key === 'ArrowUp') {
          e.preventDefault();
          cmdMenu.activeIdx = (cmdMenu.activeIdx - 1 + Math.max(1, cmdMenu.items.length)) % Math.max(1, cmdMenu.items.length);
          renderCmdMenu();
          return true;
        }
        if ((e.key === 'Enter' || e.key === 'Tab') && !e.shiftKey && !e.isComposing) {
          e.preventDefault();
          if (cmdMenu.items[cmdMenu.activeIdx]) selectCmdMenuItem(cmdMenu.items[cmdMenu.activeIdx]);
          return true;
        }
        if (e.key === 'Escape') {
          e.preventDefault();
          closeCmdMenu();
          return true;
        }
        return false;
      }
      // Codex-style Ghost Prediction completion: Desktop Tab, Mobile/Touch Space, Escape dismiss
      const activeGhost = getActiveGhostSuggestion();
      if (activeGhost && !e.isComposing) {
        if (e.key === 'Tab' && !e.shiftKey && !e.ctrlKey && !e.metaKey && !e.altKey) {
          e.preventDefault();
          acceptPromptGhost();
          return true;
        }
        if (isMobileTouchInput() && (e.key === ' ' || e.code === 'Space') && !e.ctrlKey && !e.metaKey && !e.altKey) {
          e.preventDefault();
          acceptPromptGhost();
          return true;
        }
        if (e.key === 'Escape') {
          e.preventDefault();
          state.dismissedSuggestionKey = activeGhost.key;
          hidePromptGhost();
          return true;
        }
      }
      return false;
    },
  });
  bindRichEditor($('side-prompt-input'), {
    onSend: sendSidePrompt,
    onInput: () => {
      if (state.sideChatParentId) {
        const segs = captureEditorSegments($('side-prompt-input'));
        if (segs.length) state.sideChatDrafts[state.sideChatParentId] = segs;
        else delete state.sideChatDrafts[state.sideChatParentId];
      }
    },
  });

  // Side chat buttons
  $('btn-side-send').onclick = sendSidePrompt;
  $('btn-side-stop').onclick = async () => {
    if (state.sideChatConv) await api(`/api/conversations/${state.sideChatConv.id}/cancel`, { method: 'POST' });
  };
  $('btn-close-side-chat').onclick = () => setSideChatVisible(false);
  $('btn-side-chat-reset').onclick = () => openSideChatForActive({ reset: true });
  $('btn-header-side-chat').onclick = () => {
    if (state.sideChatOpen) setSideChatVisible(false);
    else openSideChatForActive();
  };

  // Text selection floating popover (添加到对话 | 在侧边聊天中提问)
  let selPopTimer = null;
  const scheduleSelPop = () => {
    clearTimeout(selPopTimer);
    selPopTimer = setTimeout(updateSelectionPopover, 40);
  };
  document.addEventListener('mouseup', (e) => {
    if (e.target?.closest?.('#selection-popover')) return;
    scheduleSelPop();
  });
  document.addEventListener('keyup', (e) => {
    if (e.shiftKey) scheduleSelPop();
  });
  document.addEventListener('selectionchange', () => {
    const sel = window.getSelection();
    if (!sel || sel.isCollapsed) {
      hideSelectionPopover();
    } else if (isMobileDrawerMode()) {
      scheduleSelPop();
    }
  });
  $('btn-scroll-bottom')?.addEventListener('click', () => {
    smoothScrollChatToBottom($('chat-stream'), { holdMs: 900 });
  });
  $('chat-stream')?.addEventListener('wheel', (e) => {
    if (e.deltaY < 0) state.autoScrollUntil = 0;
  }, { passive: true });
  $('chat-stream')?.addEventListener('touchstart', () => {
    state.autoScrollUntil = 0;
    _chatTouching = true;
  }, { passive: true });
  const releaseChatTouch = () => {
    _chatTouching = false;
    if (_chatTouchEndWaiters.length) {
      const cbs = _chatTouchEndWaiters.splice(0);
      cbs.forEach((fn) => fn());
    }
  };
  $('chat-stream')?.addEventListener('touchend', releaseChatTouch, { passive: true });
  $('chat-stream')?.addEventListener('touchcancel', releaseChatTouch, { passive: true });
  $('chat-stream')?.addEventListener('scroll', () => {
    hideSelectionPopover();
    updateScrollBottomBtn();
    const stream = $('chat-stream');
    if (!stream) return;
    const curTop = stream.scrollTop;
    const scrollingUp = curTop < _lastChatScrollTop;
    _lastChatScrollTop = curTop;
    if (
      scrollingUp &&
      stream.scrollHeight > stream.clientHeight + 40 &&
      curTop < 120 &&
      Date.now() >= (state.suppressAutoLoadUntil || 0) &&
      state.hasMoreMessages &&
      !state.loadingEarlier &&
      !state.loadingConv
    ) {
      loadEarlierMessages();
    }
  }, { passive: true });
  $('side-chat-stream')?.addEventListener('scroll', hideSelectionPopover, { passive: true });
  $('selection-popover')?.addEventListener('mousedown', (e) => e.preventDefault());
  $('btn-sel-quote').onclick = () => {
    const txt = state.selPopoverText;
    const src = state.selPopoverSource;
    hideSelectionPopover();
    window.getSelection()?.removeAllRanges();
    if (!txt) return;
    const target = src === 'side' ? $('side-prompt-input') : $('prompt-input');
    insertQuoteIntoEditor(target, txt);
  };
  $('btn-sel-sidechat').onclick = () => {
    const txt = state.selPopoverText;
    hideSelectionPopover();
    window.getSelection()?.removeAllRanges();
    if (!txt) return;
    openSideChatForActive({ quoteText: txt });
  };

  // Dispatch modal submit
  $('btn-close-dispatch').onclick = () => $('modal-dispatch').classList.add('hidden');
  $('btn-cancel-dispatch').onclick = () => $('modal-dispatch').classList.add('hidden');
  $('dispatch-form').onsubmit = async (e) => {
    e.preventDefault();
    const prompt = $('disp-prompt').value.trim();
    const payload = {
      cli_type: state.dispatchCli,
      purpose: $('disp-purpose').value,
      project_prefix: $('disp-prefix').value.trim(),
      title: $('disp-title').value.trim(),
      cwd: $('disp-cwd').value.trim(),
      model_id: $('disp-model').value,
      prompt,
      create_todo: $('disp-create-todo').checked,
      auto_worktree: Boolean($('disp-auto-worktree')?.checked),
      auto_start: Boolean(prompt),
    };
    try {
      const res = await api('/api/dispatch', { method: 'POST', body: JSON.stringify(payload) });
      $('modal-dispatch').classList.add('hidden');
      const wtInfo = res.worktree ? ` · Worktree ${res.worktree.branch}` : '';
      toast(`⚡ 已派发至 ${(state.cliProfiles[state.dispatchCli] || {}).name}${wtInfo}`);
      if (res.worktree) refreshWorktreesPanel(true);
      if (res.conversation) {
        ensureConvVisibleInSidebar(res.conversation, { switchToCli: true });
        await selectConversation(res.conversation.id);
      }
    } catch (err) {
      toast(`派发失败：${err.message}`);
    }
  };

  // TODO panel actions
  $('btn-todo-view-mode').onclick = () => {
    state.todoViewRaw = !state.todoViewRaw;
    renderTodos();
  };
  $('btn-todo-add-toggle').onclick = () => $('todo-add-form').classList.toggle('hidden');
  $('btn-todo-cancel').onclick = () => $('todo-add-form').classList.add('hidden');
  $('todo-add-form').onsubmit = async (e) => {
    e.preventDefault();
    await api('/api/todos', {
      method: 'POST',
      body: JSON.stringify({
        title: $('todo-new-title').value.trim(),
        purpose: $('todo-new-purpose').value,
        project_prefix: $('todo-new-prefix').value.trim(),
        cli_type: $('todo-new-cli').value,
      }),
    });
    $('todo-new-title').value = '';
    $('todo-add-form').classList.add('hidden');
    toast('已写入统一 TODO 文档');
  };

  // Worktree panel & PR modal handlers
  $('btn-wt-settings')?.addEventListener('click', () => openSettingsModal('agent'));
  $('btn-wt-refresh')?.addEventListener('click', () => refreshWorktreesPanel(false, true));
  $('btn-wt-add-toggle')?.addEventListener('click', () => {
    const f = $('wt-add-form');
    f?.classList.toggle('hidden');
    if (f && !f.classList.contains('hidden')) {
      const conv = getActiveConv();
      if ($('wt-new-cwd') && !$('wt-new-cwd').value && conv && conv.cwd) {
        $('wt-new-cwd').value = conv.cwd;
      }
      $('wt-new-title')?.focus();
    }
  });
  $('btn-wt-add-cancel')?.addEventListener('click', () => $('wt-add-form')?.classList.add('hidden'));
  $('wt-add-form')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    try {
      const res = await api('/api/worktrees', {
        method: 'POST',
        body: JSON.stringify({
          cwd: $('wt-new-cwd').value.trim(),
          title: $('wt-new-title').value.trim(),
          base_ref: $('wt-new-base').value.trim(),
          create_session: Boolean($('wt-new-create-sess')?.checked),
        }),
      });
      $('wt-new-title').value = '';
      $('wt-add-form')?.classList.add('hidden');
      toast(`🌿 已创建 Worktree 分支：${res.worktree?.branch || ''}`);
      await refreshWorktreesPanel(true);
      if (res.conversation) {
        ensureConvVisibleInSidebar(res.conversation, { switchToCli: true });
        await selectConversation(res.conversation.id);
      }
    } catch (err) {
      toast(`创建 Worktree 失败：${err.message}`);
    }
  });

  $('btn-close-wt-pr')?.addEventListener('click', () => $('modal-worktree-pr')?.classList.add('hidden'));
  $('btn-cancel-wt-pr')?.addEventListener('click', () => $('modal-worktree-pr')?.classList.add('hidden'));
  $('wt-pr-form')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const btn = $('btn-submit-wt-pr');
    const resEl = $('wt-pr-result');
    btn.disabled = true;
    btn.textContent = '提交推送中...';
    resEl.classList.add('hidden');
    try {
      const res = await api('/api/worktrees/pr', {
        method: 'POST',
        body: JSON.stringify({
          path: $('wt-pr-path').value,
          conv_id: $('wt-pr-conv-id').value,
          target_branch: $('wt-pr-target').value.trim(),
          title: $('wt-pr-title').value.trim(),
          body: $('wt-pr-body').value.trim(),
          commit_message: $('wt-pr-commit-msg').value.trim(),
          auto_commit: Boolean($('wt-pr-autocommit')?.checked),
          push: Boolean($('wt-pr-push')?.checked),
        }),
      });
      resEl.classList.remove('hidden');
      const linkHtml = res.pr_url
        ? `<a href="${escHtml(res.pr_url)}" target="_blank" rel="noopener noreferrer">${escHtml(res.pr_url)} ↗</a>`
        : escHtml(res.note || '已完成本地提交');
      resEl.innerHTML = `<div><strong>✅ 完成</strong>（${res.committed ? '已提交' : '无新改动'}${res.pushed ? ' · 已推送' : ''}）</div><div style="margin-top:4px;word-break:break-all;">${linkHtml}</div>`;
      toast('🚀 分支提交/PR 流程已完成');
      refreshWorktreesPanel(true);
    } catch (err) {
      resEl.classList.remove('hidden');
      resEl.innerHTML = `<span style="color:#f87171;">失败：${escHtml(err.message)}</span>`;
    } finally {
      btn.disabled = false;
      btn.textContent = '提交并提 PR/MR';
    }
  });

  // External Issue Tracker handlers
  $('btn-issues-settings')?.addEventListener('click', () => openSettingsModal('agent'));
  $('btn-issues-sync')?.addEventListener('click', async () => {
    const btn = $('btn-issues-sync');
    btn.disabled = true;
    btn.textContent = '同步中...';
    try {
      const res = await api('/api/issues/sync', { method: 'POST', body: JSON.stringify({ provider: state.issueProviderFilter || 'all' }) });
      if (Array.isArray(res.issues)) state.issues = res.issues;
      renderIssuesPanel();
      const errKeys = Object.keys(res.errors || {});
      if (errKeys.length && !(res.added || res.updated)) {
        toast(`工单同步提示：${res.errors[errKeys[0]]}`);
      } else {
        toast(`🔄 已同步工单：新增 ${res.added || 0} 条，更新 ${res.updated || 0} 条`);
      }
    } catch (e) {
      toast(`同步工单失败：${e.message}`);
    } finally {
      btn.disabled = false;
      btn.textContent = '↻ 同步';
    }
  });
  $('issue-import-form')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const raw = $('issue-import-url').value.trim();
    const title = $('issue-import-title').value.trim();
    if (!raw) return;
    const isUrl = /^https?:\/\//i.test(raw);
    try {
      const res = await api('/api/issues/import', {
        method: 'POST',
        body: JSON.stringify({ url: isUrl ? raw : '', title: isUrl ? title : raw }),
      });
      if (Array.isArray(res.issues)) state.issues = res.issues;
      $('issue-import-url').value = '';
      $('issue-import-title').value = '';
      renderIssuesPanel();
      toast(res.note || `✅ 已导入工单 ${res.issue?.issue_key || ''}`);
    } catch (err) {
      toast(`导入工单失败：${err.message}`);
    }
  });
  document.querySelectorAll('#issues-filter-bar .issue-flt-btn').forEach((b) => {
    b.addEventListener('click', () => {
      state.issueProviderFilter = b.dataset.iprov || 'all';
      renderIssuesPanel();
    });
  });

  // Settings -> Agent -> Worktree & Issue Tracker Config Handlers
  document.querySelectorAll('#seg-wt-auto .settings-seg-btn').forEach((b) => {
    b.addEventListener('click', async () => {
      const on = b.dataset.val === 'on';
      try {
        const res = await api('/api/worktrees/config', { method: 'PATCH', body: JSON.stringify({ auto_create: on }) });
        state.worktreeConfig = res.config;
        syncSettingsControls();
        toast(on ? '🌿 已开启派发自动创建独立 Git Worktree' : '已关闭自动 Worktree 创建');
      } catch (e) {
        toast(`保存失败：${e.message}`);
      }
    });
  });
  $('btn-wt-save-cfg')?.addEventListener('click', async () => {
    try {
      const res = await api('/api/worktrees/config', {
        method: 'PATCH',
        body: JSON.stringify({
          branch_prefix: $('settings-wt-prefix').value.trim(),
          base_dir: $('settings-wt-root').value.trim(),
        }),
      });
      state.worktreeConfig = res.config;
      syncSettingsControls();
      toast('✅ Worktree 分支前缀与目录已保存');
    } catch (e) {
      toast(`保存失败：${e.message}`);
    }
  });
  document.querySelectorAll('#seg-issue-autocomment .settings-seg-btn').forEach((b) => {
    b.addEventListener('click', async () => {
      const on = b.dataset.val === 'on';
      try {
        const res = await api('/api/issues/config', { method: 'PATCH', body: JSON.stringify({ auto_comment_on_done: on }) });
        state.issueConfig = res.config;
        syncSettingsControls();
        toast(on ? '已开启会话完成自动回写工单进展' : '已关闭自动回写工单进展');
      } catch (e) {
        toast(`保存失败：${e.message}`);
      }
    });
  });
  $('btn-issue-save-cfg')?.addEventListener('click', async () => {
    const ghRepo = $('iss-cfg-gh-repo').value.trim();
    const ghTok = $('iss-cfg-gh-token').value.trim();
    const glHost = $('iss-cfg-gl-host').value.trim() || 'https://gitlab.com';
    const glProj = $('iss-cfg-gl-project').value.trim();
    const glTok = $('iss-cfg-gl-token').value.trim();
    const lnTeam = $('iss-cfg-ln-team').value.trim();
    const lnKey = $('iss-cfg-ln-key').value.trim();
    const jrUrl = $('iss-cfg-jr-url').value.trim();
    const jrEmail = $('iss-cfg-jr-email').value.trim();
    const jrTok = $('iss-cfg-jr-token').value.trim();
    try {
      const res = await api('/api/issues/config', {
        method: 'PATCH',
        body: JSON.stringify({
          github: { enabled: true, repo: ghRepo, ...(ghTok ? { token: ghTok } : {}) },
          gitlab: { enabled: Boolean(glProj || glTok || state.issueConfig?.gitlab?.has_token), host: glHost, project: glProj, ...(glTok ? { token: glTok } : {}) },
          linear: { enabled: Boolean(lnKey || state.issueConfig?.linear?.has_token), team: lnTeam, ...(lnKey ? { api_key: lnKey } : {}) },
          jira: { enabled: Boolean(jrUrl && (jrTok || state.issueConfig?.jira?.has_token)), base_url: jrUrl, email: jrEmail, ...(jrTok ? { api_token: jrTok } : {}) },
        }),
      });
      state.issueConfig = res.config;
      ['iss-cfg-gh-token', 'iss-cfg-gl-token', 'iss-cfg-ln-key', 'iss-cfg-jr-token'].forEach((id) => {
        if ($(id)) $(id).value = '';
      });
      syncSettingsControls();
      toast('✅ 工单平台配置已安全保存');
    } catch (e) {
      toast(`保存失败：${e.message}`);
    }
  });

  // Fleet filters & demo seed/clear
  $('fleet-filter-cli').onchange = renderFleetList;
  $('fleet-filter-purpose').onchange = renderFleetList;
  $('fleet-filter-status').onchange = renderFleetList;
  $('btn-seed-fleet').onclick = async () => {
    await api('/api/fleet/demo', { method: 'POST', body: JSON.stringify({ action: 'seed', count: 120 }) });
    toast('🚀 已生成 120 个跨项目多 CLI 并发压测 Session');
  };
  $('btn-clear-fleet').onclick = async () => {
    await api('/api/fleet/demo', { method: 'POST', body: JSON.stringify({ action: 'clear' }) });
    toast('已清理压测示例数据');
  };

  // Radar add watch
  $('radar-add-form').onsubmit = async (e) => {
    e.preventDefault();
    const intervalMin = parseInt($('radar-interval')?.value || '120', 10) || 120;
    await api('/api/radar/watches', {
      method: 'POST',
      body: JSON.stringify({
        topic: $('radar-topic').value.trim(),
        kind: $('radar-kind').value,
        query: $('radar-query').value.trim() || $('radar-topic').value.trim(),
        interval_min: intervalMin,
      }),
    });
    $('radar-topic').value = '';
    $('radar-query').value = '';
    toast(`已添加主动雷达订阅（${formatWatchInterval(intervalMin)}自动巡检推送）`);
  };

  // iOS WebKit / Android mobile visualViewport keyboard-lift & dismiss recovery (mobile-only)
  function isInputFocused() {
    const ae = document.activeElement;
    return Boolean(ae && (ae.isContentEditable || ae.tagName === 'INPUT' || ae.tagName === 'TEXTAREA' || ae.tagName === 'SELECT'));
  }
  function isMobileKeyboardOpen() {
    // A virtual keyboard is only open when an editable control actually has focus.
    // Prevents foldable unfold/fold (e.g. iPhone Duo outer->inner screen) or resize transitions
    // from falsely triggering keyboard layout shrinkage when window.innerHeight and visualViewport.height desync!
    if (!isInputFocused()) return false;
    const vv = window.visualViewport;
    if (!vv || !window.innerHeight) return false;
    // Ignore pinch-zoom (which shrinks visualViewport.height without opening a keyboard)
    if (vv.scale && Math.abs(vv.scale - 1) > 0.08) return false;
    // Ignore transient fold/unfold glitch frames where vv.height momentarily collapses on a tall viewport
    if (vv.height < 160 && window.innerHeight > 420) return false;
    return (window.innerHeight - vv.height) > 100;
  }
  function isViewportStuckOffset() {
    const vv = window.visualViewport;
    return Boolean(
      window.scrollY !== 0
      || window.scrollX !== 0
      || document.documentElement.scrollTop !== 0
      || document.body.scrollTop !== 0
      || (vv && (Math.abs(vv.offsetTop) > 1 || Math.abs(vv.offsetLeft) > 1))
    );
  }
  let _mobileKbWasOpen = false;
  let _vpRecoveryTimers = [];
  let _vpSyncRaf = 0;
  function clearVpRecoveryTimers() {
    _vpRecoveryTimers.forEach((id) => clearTimeout(id));
    _vpRecoveryTimers = [];
  }
  function clearMobileViewportVars() {
    const root = document.documentElement;
    root.style.removeProperty('--vv-h');
    root.style.removeProperty('--vv-top');
    root.classList.remove('is-kb-open', 'is-kb-tight');
  }
  function resetRootScrollIfIdle({ force = false } = {}) {
    if (!isMobileTouchInput()) return;
    if (isMobileKeyboardOpen()) return;
    if (!force && isInputFocused()) return;
    clearMobileViewportVars();
    if (!isViewportStuckOffset()) return;

    window.scrollTo(0, 0);
    document.documentElement.scrollTop = 0;
    document.body.scrollTop = 0;

    // iOS WebKit often leaves visualViewport.offsetTop > 0 even when scrollY reports 0;
    // temporarily nudging scrollTo(0, 1) -> (0, 0) forces WebKit to flush the visual viewport back to top.
    requestAnimationFrame(() => {
      if (isMobileKeyboardOpen() || !isViewportStuckOffset()) return;
      const htmlEl = document.documentElement;
      const bodyEl = document.body;
      const prevHtmlOv = htmlEl.style.overflow;
      const prevBodyOv = bodyEl.style.overflow;
      htmlEl.style.overflow = 'auto';
      bodyEl.style.overflow = 'auto';
      window.scrollTo(0, 1);
      window.scrollTo(0, 0);
      htmlEl.scrollTop = 0;
      bodyEl.scrollTop = 0;
      requestAnimationFrame(() => {
        htmlEl.style.overflow = prevHtmlOv;
        bodyEl.style.overflow = prevBodyOv;
        window.scrollTo(0, 0);
      });
    });
  }
  function scheduleMobileViewportRecovery({ force = false } = {}) {
    if (!isMobileTouchInput()) return;
    clearVpRecoveryTimers();
    resetRootScrollIfIdle({ force });
    [60, 200, 420, 680].forEach((ms) => {
      _vpRecoveryTimers.push(setTimeout(() => resetRootScrollIfIdle({ force }), ms));
    });
  }
  function syncMobileVisualViewport() {
    _vpSyncRaf = 0;
    if (!isMobileTouchInput()) return;
    const vv = window.visualViewport;
    if (!vv) return;
    const root = document.documentElement;
    const kbOpen = isMobileKeyboardOpen();

    if (kbOpen) {
      const justOpened = !_mobileKbWasOpen;
      const stream = $('chat-stream');
      const wasNearBottom = justOpened && stream ? isChatStreamNearBottom(stream, 120) : false;
      const sideStream = $('side-chat-stream');
      const sideNearBottom = justOpened && sideStream
        ? (sideStream.scrollHeight - sideStream.scrollTop - sideStream.clientHeight) <= 120
        : false;

      _mobileKbWasOpen = true;
      clearVpRecoveryTimers();

      // Lock #app directly to the live visualViewport rectangle so topbar stays pinned at the top,
      // chat stream shrinks smoothly in the middle, and the composer lifts right above the keyboard!
      const hPx = Math.max(120, Math.round(vv.height));
      const topPx = Math.max(0, Math.round(vv.offsetTop));
      root.style.setProperty('--vv-h', `${hPx}px`);
      root.style.setProperty('--vv-top', `${topPx}px`);
      root.classList.add('is-kb-open');
      root.classList.toggle('is-kb-tight', hPx < 260);

      // Keep latest message visible right above the lifted composer when user was at the bottom
      if (justOpened) {
        requestAnimationFrame(() => {
          if (wasNearBottom && stream) {
            stream.scrollTop = stream.scrollHeight;
            _lastChatScrollTop = stream.scrollTop;
          }
          if (sideNearBottom && sideStream) {
            sideStream.scrollTop = sideStream.scrollHeight;
          }
        });
      }
      return;
    }

    // Keyboard closed: restore full height immediately and clear any leftover WebKit offset
    clearMobileViewportVars();
    if (_mobileKbWasOpen) {
      _mobileKbWasOpen = false;
      const ae = document.activeElement;
      if (ae && (ae.id === 'prompt-input' || ae.id === 'side-prompt-input') && typeof ae.blur === 'function') {
        try { ae.blur(); } catch {}
      }
      scheduleMobileViewportRecovery({ force: true });
    } else if (isViewportStuckOffset()) {
      scheduleMobileViewportRecovery({ force: true });
    }
  }
  function scheduleSyncMobileVp() {
    if (!isMobileTouchInput()) return;
    if (_vpSyncRaf) return;
    _vpSyncRaf = requestAnimationFrame(syncMobileVisualViewport);
  }

  document.addEventListener('focusin', (e) => {
    if (!isMobileTouchInput()) return;
    const t = e.target;
    if (t && (t.isContentEditable || t.tagName === 'INPUT' || t.tagName === 'TEXTAREA')) {
      setTimeout(scheduleSyncMobileVp, 120);
      setTimeout(scheduleSyncMobileVp, 320);
    }
  });
  document.addEventListener('focusout', () => {
    if (!isMobileTouchInput()) return;
    // Wait a tick in case focus moved directly to another input
    setTimeout(() => {
      if (!isMobileKeyboardOpen()) {
        _mobileKbWasOpen = false;
        clearMobileViewportVars();
        scheduleMobileViewportRecovery({ force: true });
      }
    }, 60);
  });
  if (window.visualViewport) {
    window.visualViewport.addEventListener('resize', scheduleSyncMobileVp);
    window.visualViewport.addEventListener('scroll', scheduleSyncMobileVp);
  }
  // Safety net: if WebKit ever fails to emit visualViewport events after keyboard close, first touch snaps back
  document.addEventListener('touchstart', () => {
    if (!isMobileTouchInput()) return;
    if (!isMobileKeyboardOpen() && (isViewportStuckOffset() || document.documentElement.classList.contains('is-kb-open'))) {
      clearMobileViewportVars();
      resetRootScrollIfIdle({ force: true });
    }
  }, { passive: true });
  let _lastMobileVpWidth = window.innerWidth;
  window.addEventListener('resize', () => {
    if (!isMobileTouchInput()) return;
    const dw = Math.abs(window.innerWidth - _lastMobileVpWidth);
    _lastMobileVpWidth = window.innerWidth;
    if (dw > 40) {
      // Foldable screen switch (outer portrait <-> inner landscape) or rotation:
      // immediately release any stale keyboard height lock and re-evaluate once geometry settles.
      _mobileKbWasOpen = false;
      clearMobileViewportVars();
      scheduleMobileViewportRecovery({ force: true });
      setTimeout(scheduleSyncMobileVp, 180);
      setTimeout(scheduleSyncMobileVp, 420);
    } else {
      scheduleSyncMobileVp();
    }
  });
  window.addEventListener('orientationchange', () => {
    _mobileKbWasOpen = false;
    clearMobileViewportVars();
    scheduleMobileViewportRecovery({ force: true });
    setTimeout(scheduleSyncMobileVp, 220);
  });

  // Global browser error & UI click breadcrumb capture -> persisted in `<state_dir>/logs/events.jsonl`
  window.addEventListener('error', (ev) => {
    logClientEvent('ui.js_error', {
      message: ev?.message || 'Script error',
      file: (ev?.filename || '').split('/').pop() || '',
      line: ev?.lineno || 0,
      col: ev?.colno || 0,
      stack: String(ev?.error?.stack || '').slice(0, 320),
    }, 'error');
  });
  window.addEventListener('unhandledrejection', (ev) => {
    const r = ev?.reason;
    logClientEvent('ui.unhandled_rejection', {
      message: (r && (r.message || String(r))) || 'Unhandled promise rejection',
      stack: String(r?.stack || '').slice(0, 320),
    }, 'error');
  });
  document.addEventListener('click', (ev) => {
    const btn = ev.target?.closest?.('button, [role="button"], .editor-tab, .group-tab, .pv-tab');
    if (!btn) return;
    const id = btn.id || '';
    const act = btn.dataset?.panel || btn.dataset?.mode || btn.dataset?.act || btn.dataset?.fileAct || btn.dataset?.dirAct || '';
    if (!id && !act) return;
    const label = (btn.title || btn.getAttribute('aria-label') || btn.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 48);
    logClientEvent('ui.click', { id, act, label });
  }, { capture: true, passive: true });
  function snapshotAnchorForBackground() {
    const stream = $('chat-stream');
    const fresh = captureChatReadingAnchor(stream, { bottomThreshold: 14 });
    // Prefer fresh capture if valid; fall back to last clean visible scroll anchor if iOS already collapsed viewport
    if (fresh && fresh.clientHeight > 120) {
      _bgChatAnchor = fresh;
    } else if (_liveChatAnchor && _liveChatAnchor.convId === state.activeConvId) {
      _bgChatAnchor = _liveChatAnchor;
    }
  }

  window.addEventListener('pagehide', () => {
    snapshotAnchorForBackground();
    flushClientLogs(true);
  });

  function restoreBgChatScrollOnResume() {
    const anchor = _bgChatAnchor || (_liveChatAnchor && _liveChatAnchor.convId === state.activeConvId ? _liveChatAnchor : null);
    if (!anchor || anchor.convId !== state.activeConvId) return;
    _userScrolledSinceResume = false;
    const stream = $('chat-stream');
    if (anchor.atBottom) {
      state.autoScrollUntil = Math.max(state.autoScrollUntil || 0, Date.now() + 900);
    } else {
      // Explicitly clear any stale autoScrollUntil so resume resync NEVER jumps a mid-page reader to bottom!
      state.autoScrollUntil = 0;
    }
    const apply = () => {
      if (_chatTouching || _userScrolledSinceResume) return;
      const cur = _bgChatAnchor || anchor;
      if (!cur || cur.convId !== state.activeConvId) return;
      restoreChatReadingAnchor(cur, stream);
    };
    requestAnimationFrame(apply);
    setTimeout(apply, 180);
    setTimeout(apply, 420);
  }

  $('chat-stream')?.addEventListener('scroll', () => {
    if (document.visibilityState !== 'visible') return;
    if (_liveAnchorTimer) return;
    _liveAnchorTimer = setTimeout(() => {
      _liveAnchorTimer = null;
      if (document.visibilityState === 'visible') {
        const snap = captureChatReadingAnchor($('chat-stream'), { bottomThreshold: 14 });
        if (snap) _liveChatAnchor = snap;
      }
    }, 100);
  }, { passive: true });
  $('chat-stream')?.addEventListener('touchstart', () => {
    _userScrolledSinceResume = true;
  }, { passive: true });
  $('chat-stream')?.addEventListener('wheel', () => {
    _userScrolledSinceResume = true;
  }, { passive: true });

  // Self-heal WebSocket (catches iPhone Duo / iOS zombie sockets), catch up missed events & restore viewport
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') {
      snapshotAnchorForBackground();
      flushClientLogs(true);
    } else if (document.visibilityState === 'visible' && wsLive.connectedOnce) {
      const st = $('chat-stream');
      logClientEvent('ui.page_visible', {
        ws_state: state.ws ? state.ws.readyState : -1,
        anchor_at_bottom: Boolean(_bgChatAnchor?.atBottom),
        anchor_dist: Math.round(_bgChatAnchor?.distFromBottom ?? -1),
        anchor_top: Math.round(_bgChatAnchor?.scrollTop ?? -1),
        cur_top: Math.round(st ? st.scrollTop : -1),
        cur_ch: Math.round(st ? st.clientHeight : -1),
        cur_sh: Math.round(st ? st.scrollHeight : -1),
      });
      restoreBgChatScrollOnResume();
      probeWsAndResync();
      setTimeout(resetRootScrollIfIdle, 150);
    }
  });
  window.addEventListener('pageshow', (e) => {
    if (e.persisted || wsLive.connectedOnce) {
      restoreBgChatScrollOnResume();
      probeWsAndResync();
      setTimeout(resetRootScrollIfIdle, 150);
    }
  });
  window.addEventListener('focus', () => {
    if (wsLive.connectedOnce) {
      probeWsAndResync();
    }
  });
  window.addEventListener('online', () => {
    forceReconnectWs();
    resyncLiveState({ force: true });
  });

  // Init
  applyTheme(state.theme);
  $('side-panel').style.width = state.panelWidth + 'px';
  initResizers();
  setSidebarOpen(!isMobileDrawerMode() ? state.sidebarOpen : false, false);
  loadState().then(() => {
    connectWs();
    openPanel(null);
  });
})();
