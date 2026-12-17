/** Un .progreso.json (lo escribe motor/progreso.py) más lo que el mod deduce de su fecha. */
export type Render = {
  video: string
  pieza: string
  modo: string
  paso: string
  cola: string[]
  cuadros: number
  total: number | null
  pct: number
  eta_s: number | null
  error: string | null
  estado: 'activo' | 'listo' | 'error'
}

declare module 'claude-code' {
  interface PluginState {
    'progreso-render': { renders: Shaped<Render[]> }
  }
}
