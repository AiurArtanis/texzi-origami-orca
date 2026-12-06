// Texzi Origami Glass worker: dual-key appearance (palette x mode), as Texzi
// persists `appearance.palette` and `appearance.theme` separately (DNA D2).
// It publishes the bundled theme + terminal JSON through `appearance.apply`
// so one press switches Orca's app, editor and terminal colors together.

import { readFile } from 'node:fs/promises'

const ROOT = new URL('./', import.meta.url)
const MODES = ['light', 'dark']
const MODE_LABEL = { light: '浅色', dark: '深色' }

/** @type {{ default: string, palettes: { id: string, name: string }[] } | null} */
let catalog = null

async function loadCatalog() {
  if (!catalog) catalog = JSON.parse(await readFile(new URL('panel/palettes.json', ROOT), 'utf8'))
  return catalog
}

async function readArtifact(dir, palette, mode) {
  const text = await readFile(new URL(`${dir}/${palette}-${mode}.json`, ROOT), 'utf8')
  return JSON.stringify(JSON.parse(text)) // minified; Orca caps each artifact at 16 KiB
}

export default function activate(orca) {
  const call = (method, params) => orca.host.call(method, params)

  async function state() {
    const cat = await loadCatalog()
    const palette = (await orca.storage.get('palette')) ?? cat.default
    const mode = (await orca.storage.get('mode')) ?? 'light'
    const appliedAt = (await orca.storage.get('appliedAt')) ?? null
    const p = cat.palettes.find((x) => x.id === palette) ?? cat.palettes[0]
    return { palette: p.id, name: p.name, mode, appliedAt }
  }

  async function paintStatus(s) {
    try {
      await call('statusBar.update', {
        id: 'palette',
        text: `${s.name} · ${MODE_LABEL[s.mode]}`,
        tooltip: `Texzi 折纸玻璃：${s.name} · ${MODE_LABEL[s.mode]}（点击切换浅色 / 深色）`,
      })
    } catch (err) {
      orca.log(`statusBar.update failed: ${err?.code ?? err}`)
    }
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
    await orca.storage.set('palette', p.id)
    await orca.storage.set('mode', mode)
    await orca.storage.set('appliedAt', appliedAt)
    const s = { palette: p.id, name: p.name, mode, appliedAt, themeId: result.themeId }
    await paintStatus(s)
    orca.panels.post('texzi.applied', s)
    orca.log(`applied ${p.id}-${mode} as ${result.themeId}`)
    return s
  }

  // The panel paints itself from the same token catalog, so it gets it here
  // instead of fetching files from its frame.
  orca.panels.handle('texzi.state', async () => ({ ...(await state()), palettes: (await loadCatalog()).palettes }))
  orca.panels.handle('texzi.apply', (input) => apply(input?.palette, input?.mode))

  orca.commands.register('texzi.toggleMode', async () => {
    const s = await state()
    const next = await apply(s.palette, s.mode === 'light' ? 'dark' : 'light')
    return `Texzi：${next.name} · ${MODE_LABEL[next.mode]}`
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
