import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Render } from '../types'

const PANEL = 'renders'
const CADA_MS = 1000
// El motor reescribe el archivo cada segundo: si calla este tiempo, el proceso murió.
const MUERTO_MS = 20_000
// Un render terminado o fallido deja de mostrarse después de esto.
const RECIENTE_MS = 60 * 60_000

const renders = atom({ plugin: 'progreso-render', key: 'renders' } as const, [], {
  shape: 'renders-1',
})

const leer = async ($: EngineInterface, ruta: string, ahora: number): Promise<Render | null> => {
  const stat = await $.fs.stat(ruta).catch(() => null)
  if (stat === null || ahora - stat.mtimeMs > RECIENTE_MS) return null
  try {
    const d = JSON.parse(await $.fs.read(ruta))
    const isMuerto = d.paso !== 'listo' && d.paso !== 'error' && ahora - stat.mtimeMs > MUERTO_MS
    return {
      video: String(d.video),
      pieza: String(d.pieza),
      modo: String(d.modo),
      paso: d.paso === 'error' ? String(d.paso_fallido ?? 'error') : String(d.paso),
      cola: Array.isArray(d.cola) ? d.cola.map(String) : [],
      cuadros: Number(d.cuadros) || 0,
      total: typeof d.total === 'number' ? d.total : null,
      pct: Number(d.pct) || 0,
      eta_s: typeof d.eta_s === 'number' ? d.eta_s : null,
      error: isMuerto ? 'interrumpido' : d.paso === 'error' ? String(d.error ?? 'falló') : null,
      estado: isMuerto || d.paso === 'error' ? 'error' : d.paso === 'listo' ? 'listo' : 'activo',
    }
  } catch {
    return null
  }
}

const ORDEN = { activo: 0, error: 1, listo: 2 }

const buscar = async ($: EngineInterface): Promise<Render[]> => {
  const videos = `${await $.session.root()}/videos`
  const dirs = await $.fs.list(videos).catch(() => [])
  const ahora = await $.clock.now()
  const vistos = await Promise.all(
    dirs
      .filter(d => d.kind === 'dir')
      .map(d => leer($, `${videos}/${d.name}/build/render/.progreso.json`, ahora)),
  )
  return vistos
    .filter((r): r is Render => r !== null)
    .sort((a, b) => ORDEN[a.estado] - ORDEN[b.estado])
}

const falta = (r: Render): string => {
  if (r.eta_s === null || r.pct >= 100) return ''
  return r.eta_s < 60 ? ' · <1 min' : ` · ~${Math.round(r.eta_s / 60)} min`
}

const avance = (r: Render): string =>
  r.cuadros === 0 ? `${r.paso} · preparando` : `${r.paso} ${Math.floor(r.pct)} %${falta(r)}`

const barra = (lista: Render[]): string | undefined => {
  const vivos = lista.filter(r => r.estado !== 'listo')
  const r = vivos[0]
  if (r === undefined) return undefined
  const mas = vivos.length > 1 ? ` (+${vivos.length - 1})` : ''
  return r.estado === 'error'
    ? `❌ ${r.pieza} · ${r.paso} · ${r.error === 'interrumpido' ? 'interrumpido' : 'error'}${mas}`
    : `🎬 ${r.pieza} · ${avance(r)}${mas}`
}

const fila = (r: Render, pieza: string, i: number): string => {
  const actual = r.cola.indexOf(r.pieza)
  if (r.estado === 'listo' || i < actual) return `✓ ${pieza}`
  if (i > actual) return `· ${pieza} · en cola`
  return r.estado === 'error' ? `✗ ${pieza} · ${r.paso} · error` : `▶ ${pieza} · ${avance(r)}`
}

export const register: Register = on => {
  // El panel se abre solo al empezar un render y se cierra solo al terminar, salvo que la persona lo haya pedido.
  let isAuto = false
  let habiaActivo = false

  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'renders',
      description: 'Abre el panel con el progreso de los renders',
    })

    let isBusy = false
    let antes = ''
    const tic = async () => {
      if (isBusy) return
      isBusy = true
      try {
        const lista = await buscar($)
        const texto = JSON.stringify(lista)
        if (texto !== antes) {
          antes = texto
          $.ui.status(barra(lista))
          await update($, renders, () => lista)
        }
        const hayActivo = lista.some(r => r.estado === 'activo')
        const empieza = hayActivo && !habiaActivo
        const termina = !hayActivo && habiaActivo
        habiaActivo = hayActivo
        if (empieza && !(await $.ui.panes()).some(p => p.id === PANEL)) {
          isAuto = true
          await $.ui.open({ id: PANEL, title: 'Renders' })
        }
        // Con un error se queda abierto, para que se vea qué falló.
        if (termina && isAuto && !lista.some(r => r.estado === 'error')) {
          isAuto = false
          await $.ui.close({ id: PANEL })
        }
      } finally {
        isBusy = false
      }
    }
    $.ui.status(undefined)
    await update($, renders, () => [])
    $.clock.every(CADA_MS, () => void tic())

    return next(e)
  })

  on('command.run', { command: 'renders' }, async $ => {
    isAuto = false
    await $.ui.open({ id: PANEL, title: 'Renders' })

    return { text: 'Panel de renders abierto.' }
  })

  on('ui.render', { component: 'Pane', requestId: PANEL }, async ($, e) => {
    const { Box, Text } = $.ui.resolve(e)
    const lista = await read($, renders)

    return (
      <Box flexDirection="column">
        {lista.length === 0 && <Text dimColor>No hay renders en curso.</Text>}
        {lista.map(r => (
          <Box flexDirection="column" marginBottom={1}>
            <Text bold>
              {r.video} ({r.modo})
            </Text>
            {r.cola.map((p, i) => (
              <Text dimColor={r.estado === 'listo' || p !== r.pieza}>{fila(r, p, i)}</Text>
            ))}
            {r.estado === 'activo' && r.total !== null && (
              <Text dimColor>
                {r.cuadros} / {r.total} cuadros
              </Text>
            )}
            {r.error !== null && <Text color="error">{r.error}</Text>}
          </Box>
        ))}
      </Box>
    )
  })
}
