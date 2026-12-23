// Texzi Origami Glass worker: dual-key appearance (palette x mode), as Texzi
// persists `appearance.palette` and `appearance.theme` separately (DNA D2).
// It publishes the bundled theme + terminal JSON through `appearance.apply`
// so one press switches Orca's app, editor and terminal colors together.
//
// Fully event-driven: zero background timers or polling when idle.
// Bilingual (English default, Simplified Chinese opt-in) persisted in storage:own.

import { readFile } from 'node:fs/promises'

const ROOT = new URL('./', import.meta.url)
const MODES = ['light', 'dark']
const COPY = {
  en: {
    mode: { light: 'Light', dark: 'Dark' },
    statusTooltip: (name, mode) => `Texzi Origami Glass: ${name} · ${mode} (Click to toggle Light / Dark)`,
    appliedMsg: (name, mode) => `Texzi: ${name} · ${mode}`,
    statusShown: 'Texzi: Status bar palette item shown',
    statusHidden: 'Texzi: Status bar palette item hidden (re-enable in Origami Glass › Settings)',
    langSwitched: 'Texzi: Language switched to English',
  },
  'zh-CN': {
    mode: { light: '浅色', dark: '深色' },
    statusTooltip: (name, mode) => `Texzi 折纸玻璃：${name} · ${mode}（点击切换浅色 / 深色）`,
    appliedMsg: (name, mode) => `Texzi：${name} · ${mode}`,
    statusShown: 'Texzi：已在状态栏显示当前配色',
    statusHidden: 'Texzi：已隐藏状态栏配色项（可在「折纸玻璃 › 设置」重新打开）',
    langSwitched: 'Texzi：界面语言已切换为简体中文',
  },
}

/** @param {unknown} raw @returns {'en' | 'zh-CN'} */
function normalizeLanguage(raw) {
  if (typeof raw !== 'string') return 'en'
  const v = raw.trim().toLowerCase().replace(/_/g, '-')
  if (v === 'zh' || v === 'zh-cn' || v === 'zh-hans' || v === 'zh-sg' || v.startsWith('zh-hans-')) return 'zh-CN'
  return 'en'
}

function paletteName(p, language) {
  return language === 'zh-CN' ? (p.nameZh || p.name) : (p.name || p.nameZh)
}

/** @type {{ default: string, palettes: { id: string, name: string, nameZh?: string }[] } | null} */
let catalog = null
/** @type {string | null} */
let pluginVersion = null

async function loadCatalog() {
  if (!catalog) catalog = JSON.parse(await readFile(new URL('panel/palettes.json', ROOT), 'utf8'))
  return catalog
}

async function loadVersion() {
  if (!pluginVersion) {
    const manifest = JSON.parse(await readFile(new URL('orca-plugin.json', ROOT), 'utf8'))
    pluginVersion = manifest.version || '1.3.0'
  }
  return pluginVersion
}

async function readArtifact(dir, palette, mode) {
  const text = await readFile(new URL(`${dir}/${palette}-${mode}.json`, ROOT), 'utf8')
  return JSON.stringify(JSON.parse(text)) // minified; Orca caps each artifact at 16 KiB
}

export default function activate(orca) {
  const call = (method, params) => orca.host.call(method, params)

  async function state() {
    const [cat, version, palette, mode, appliedAt, rawVisible, rawCollapsed, rawLang] = await Promise.all([
      loadCatalog(),
      loadVersion(),
      orca.storage.get('palette'),
      orca.storage.get('mode'),
      orca.storage.get('appliedAt'),
      orca.storage.get('statusBarVisible'),
      orca.storage.get('panel.collapsed'),
      orca.storage.get('language'),
    ])
    const p = cat.palettes.find((x) => x.id === (palette ?? cat.default)) ?? cat.palettes[0]
    const m = MODES.includes(mode) ? mode : 'light'
    const statusBarVisible = rawVisible !== false
    const collapsed = rawCollapsed && typeof rawCollapsed === 'object' ? rawCollapsed : {}
    const language = normalizeLanguage(rawLang)

    return {
      palette: p.id,
      name: paletteName(p, language),
      mode: m,
      appliedAt: appliedAt ?? null,
      statusBarVisible,
      collapsed,
      language,
      version,
    }
  }

  async function paintStatus(s) {
    const t = COPY[s.language] ?? COPY.en
    const modeLabel = t.mode[s.mode] ?? t.mode.light
    try {
      await call('statusBar.update', {
        id: 'palette',
        text: `${s.name} · ${modeLabel}`,
        tooltip: t.statusTooltip(s.name, modeLabel),
        visible: s.statusBarVisible,
      })
    } catch (err) {
      orca.log(`statusBar.update failed: ${err?.code ?? err}`)
    }
  }

  async function setStatusBarVisible(visible) {
    const next = Boolean(visible)
    await orca.storage.set('statusBarVisible', next)
    const s = await state()
    await paintStatus(s)
    orca.panels.post('texzi.statusBar', { statusBarVisible: s.statusBarVisible })
    orca.log(`statusBar visibility -> ${s.statusBarVisible}`)
    return s
  }

  async function setLanguage(rawLang) {
    const next = normalizeLanguage(rawLang)
    await orca.storage.set('language', next)
    const s = await state()
    await paintStatus(s)
    orca.panels.post('texzi.language', { language: s.language, name: s.name })
    orca.log(`language -> ${s.language}`)
    return s
  }

  // One publish at a time, latest wins: each apply restyles all of Orca, so
  // a burst of clicks or commands must not stack up concurrent publishes.
  let seq = 0
  let chain = Promise.resolve()
  function apply(palette, mode) {
    const mine = ++seq
    const run = chain.then(async () => (mine === seq ? publish(palette, mode) : { ...(await state()), superseded: true }))
    chain = run.catch(() => {})
    return run
  }

  async function publish(palette, mode) {
    const cat = await loadCatalog()
    const p = cat.palettes.find((x) => x.id === palette)
    if (!p) throw Object.assign(new Error(`unknown palette ${palette}`), { code: 'invalid_params' })
    if (!MODES.includes(mode)) throw Object.assign(new Error(`unknown mode ${mode}`), { code: 'invalid_params' })

    const [app, terminal] = await Promise.all([readArtifact('themes', p.id, mode), readArtifact('terminal', p.id, mode)])
    const { revision } = await call('appearance.read')
    const result = await call('appearance.apply', { expectedRevision: revision, app, terminal })

    const appliedAt = Date.now()
    await Promise.all([
      orca.storage.set('palette', p.id),
      orca.storage.set('mode', mode),
      orca.storage.set('appliedAt', appliedAt),
    ])

    const [rawVisible, rawLang, version] = await Promise.all([
      orca.storage.get('statusBarVisible'),
      orca.storage.get('language'),
      loadVersion(),
    ])
    const language = normalizeLanguage(rawLang)
    const s = {
      palette: p.id,
      name: paletteName(p, language),
      mode,
      appliedAt,
      statusBarVisible: rawVisible !== false,
      language,
      version,
      themeId: result.themeId,
    }
    await paintStatus(s)
    orca.panels.post('texzi.applied', s)
    orca.log(`applied ${p.id}-${mode} as ${result.themeId}`)
    return s
  }

  // The panel paints itself from the same token catalog, so it gets it here
  // instead of fetching files from its frame.
  orca.panels.handle('texzi.state', async () => {
    const [s, cat] = await Promise.all([state(), loadCatalog()])
    return { ...s, palettes: cat.palettes }
  })
  orca.panels.handle('texzi.apply', (input) => apply(input?.palette, input?.mode))
  orca.panels.handle('texzi.statusBar.set', (input) => setStatusBarVisible(input?.visible))
  orca.panels.handle('texzi.language.set', (input) => setLanguage(input?.language))
  orca.panels.handle('texzi.panel.setCollapsed', async (input) => {
    const next = {
      look: Boolean(input?.look),
      settings: Boolean(input?.settings),
      dna: Boolean(input?.dna),
    }
    await orca.storage.set('panel.collapsed', next)
    orca.panels.post('texzi.collapsed', next)
    return next
  })

  orca.commands.register('texzi.toggleMode', async () => {
    const s = await state()
    const nextMode = s.mode === 'light' ? 'dark' : 'light'
    const next = await apply(s.palette, nextMode)
    const t = COPY[next.language] ?? COPY.en
    return t.appliedMsg(next.name, t.mode[next.mode])
  })
  orca.commands.register('texzi.statusBar.toggle', async () => {
    const s = await state()
    const next = await setStatusBarVisible(!s.statusBarVisible)
    const t = COPY[next.language] ?? COPY.en
    return next.statusBarVisible ? t.statusShown : t.statusHidden
  })
  orca.commands.register('texzi.language.toggle', async () => {
    const s = await state()
    const next = await setLanguage(s.language === 'zh-CN' ? 'en' : 'zh-CN')
    const t = COPY[next.language] ?? COPY.en
    return t.langSwitched
  })
  for (const id of ['soft-ribbon', 'indigo-sea', 'autumn-glow', 'burgundy-amber', 'mist-white']) {
    orca.commands.register(`texzi.palette.${id}`, async () => {
      const s = await state()
      const next = await apply(id, s.mode)
      const t = COPY[next.language] ?? COPY.en
      return t.appliedMsg(next.name, t.mode[next.mode])
    })
  }

  state().then(paintStatus, (err) => orca.log(`state failed: ${err}`))
}
