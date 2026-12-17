import { expect, mock, test } from 'claude-code/testing'

const PANE = {
  plugin: 'progreso-render',
  component: 'Pane',
  requestId: 'renders',
  props: {
    title: 'Renders',
    isFocused: false,
    bodyColumns: 60,
    placement: 'dock',
    scroll: { offset: 0, bodyRows: 20 },
    view: {},
  },
} as const

const BASE = {
  video: 'dune', pieza: 'largo', modo: 'draft', paso: 'video', cola: ['short-01', 'largo', 'short-02'],
  cuadros: 12750, total: 21249, pct: 60.0, eta_s: 240,
}

test('barra y panel siguen el archivo: activo, error, muerto, listo', async ($, on) => {
  const clock = mock.clock(on, { now: 10_000_000 })
  let datos: object = BASE
  let escrito = clock.now()
  let estado: string | undefined = 'sin llamar'
  on('command.register', () => ({ value: { command: 'renders' } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.root', () => ({ value: '/canal' }))
  on('fs.list', () => ({
    value: [{ name: 'dune', kind: 'dir', size: 0, mtimeMs: 0, isLink: false }],
  }))
  on('fs.stat', () => ({
    value: { kind: 'file', size: 1, mtimeMs: escrito, isLink: false, version: 1 },
  }))
  on('fs.read', () => ({ value: JSON.stringify(datos) }))
  on('ui.status', (_, e) => {
    estado = e.text
    return { value: undefined }
  })
  let abierto = false
  let aperturas = 0
  on('ui.panes', () => ({
    value: abierto ? [{ id: 'renders', title: 'Renders', isShown: true, isFocused: false, isPlaced: true }] : [],
  }))
  on('ui.open', () => {
    abierto = true
    aperturas += 1
    return { value: { isPlaced: true } }
  })
  on('ui.close', () => {
    abierto = false
    return { value: undefined }
  })
  const pasa = async (d: object, edad = 0) => {
    datos = d
    escrito = clock.now() + 2000 - edad
    await clock.advance(2000)
  }

  await $.session.start({ cwd: '/canal', surface: 'terminal', isInteractive: true })
  await pasa(BASE)
  expect(estado).toBe('🎬 largo · video 60 % · ~4 min')
  expect(abierto).toBe(true)

  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({ ...PANE, surface })
    expect((await ui.find({ type: 'Text', text: /short-01/ }))?.text).toBe('✓ short-01')
    expect((await ui.find({ type: 'Text', text: /▶/ }))?.text).toBe('▶ largo · video 60 % · ~4 min')
    expect((await ui.find({ type: 'Text', text: /short-02/ }))?.text).toBe('· short-02 · en cola')
    await ui.unmount()
  }

  await pasa({ ...BASE, paso: 'error', paso_fallido: 'mezcla', error: 'ffmpeg terminó con código 1' })
  expect(estado).toBe('❌ largo · mezcla · error')
  expect(abierto).toBe(true)
  await pasa({ ...BASE, cuadros: 0, pct: 0, eta_s: null })
  expect(estado).toBe('🎬 largo · video · preparando')
  await pasa(BASE, 30_000)
  expect(estado).toBe('❌ largo · video · interrumpido')
  await pasa(BASE)
  await pasa({ ...BASE, paso: 'listo' })
  expect(estado).toBe(undefined)
  expect(abierto).toBe(false)

  // Si la persona lo cierra a mitad del render, no se vuelve a abrir.
  await pasa(BASE)
  expect(aperturas).toBe(2)
  abierto = false
  await pasa({ ...BASE, pct: 70 })
  expect(aperturas).toBe(2)
  await pasa({ ...BASE, paso: 'error' }, 2 * 60 * 60_000)
  expect(estado).toBe(undefined)
})
