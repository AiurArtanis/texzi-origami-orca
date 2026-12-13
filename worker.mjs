// Texzi Origami Glass worker: dual-key appearance (palette x mode), as Texzi
// persists `appearance.palette` and `appearance.theme` separately (DNA D2).
// It publishes the bundled theme + terminal JSON through `appearance.apply`
// so one press switches Orca's app, editor and terminal colors together.
//
// Fully event-driven: zero background timers or polling when idle.

import { readFile } from 'node:fs/promises'

const ROOT = new URL('./', import.meta.url)
const MODES = ['light', 'dark']
const MODE_LABEL = { light: '浅色', dark: '深色' }

/** @type {{ default: string, palettes: { id: string, name: string }[] } | null} */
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
    pluginVersion = manifest.version || '1.2.1'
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
    const [cat, version, palette, mode, appliedAt, rawVisible, rawCollapsed] = await Promise.all([
      loadCatalog(),
      loadVersion(),
      orca.storage.get('palette'),
      orca.storage.get('mode'),
      orca.storage.get('appliedAt'),
      orca.storage.get('statusBarVisible'),
      orca.storage.get('panel.collapsed'),
    ])
    const p = cat.palettes.find((x) => x.id === (palette ?? cat.default)) ?? cat.palettes[0]
    const m = MODES.includes(mode) ? mode : 'light'
    const statusBarVisible = rawVisible !== false
    const collapsed = rawCollapsed && typeof rawCollapsed === 'object' ? rawCollapsed : {}

    return {
      palette: p.id,
      name: p.name,
      mode: m,
      appliedAt: appliedAt ?? null,
      statusBarVisible,
      collapsed,
      version,
    }
  }

  async function paintStatus(s) {
    try {
      await call('statusBar.update', {
        id: 'palette',
        text: `${s.name} · ${MODE_LABEL[s.mode]}`,
        tooltip: `Texzi 折纸玻璃：${s.name} · ${MODE_LABEL[s.mode]}（点击切换浅色 / 深色）`,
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

    const [rawVisible, version] = await Promise.all([orca.storage.get('statusBarVisible'), loadVersion()])
    const s = {
      palette: p.id,
      name: p.name,
      mode,
      appliedAt,
      statusBarVisible: rawVisible !== false,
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
    return `Texzi：${next.name} · ${MODE_LABEL[next.mode]}`
  })
  orca.commands.register('texzi.statusBar.toggle', async () => {
    const s = await state()
    const next = await setStatusBarVisible(!s.statusBarVisible)
    return next.statusBarVisible
      ? 'Texzi：已在状态栏显示当前配色'
      : 'Texzi：已隐藏状态栏配色项（可在「Texzi 外观 › 设置」重新打开）'
  })
  for (const id of ['soft-ribbon', 'indigo-sea', 'autumn-glow', 'burgundy-amber', 'mist-white']) {
    orca.commands.register(`texzi.palette.${id}`, async () => {
      const s = await state()
      const next = await apply(id, s.mode)
      return `Texzi：${next.name} · ${MODE_LABEL[next.mode]}`
    })
  }

  state().then(paintStatus, (err) => orca.log(`state failed: ${err}`))
}
