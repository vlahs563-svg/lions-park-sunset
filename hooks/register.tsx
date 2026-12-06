import type { Register, ThemeSetArgs, ThemeSound, ThemeStyle } from 'claude-code'

import { makeColors } from './make-colors.js'
import { SCENE } from './scene'

// A ballpark at sunset: the sixth inning, just as the light towers come on.
// Dark is dusk (navy sky, sodium light); light is golden hour an hour earlier.
const { theme, problems } = makeColors({
  label: 'Lions Park Sunset',
  roles: {
    accent: '#1e5bc6', // home blue
    danger: '#e2553d', // count lamp red
    success: '#3f9a5e', // lit grass
    warning: '#e8913f', // sunset
    pro: '#8a5bb8', // dusk violet
  },
  light: {
    gray: {
      anchors: {
        'surface-0': '#f1e8e0',
        'surface-1': '#f6efe8',
        'surface-2': '#fbf7f2',
        'text-primary': '#221d31',
        'text-secondary': '#463f57',
        'text-muted': '#655c74',
      },
    },
  },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#151931',
        'surface-1': '#1b203b',
        'surface-2': '#212744',
        'surface-3': '#272d4c',
        'text-primary': '#f5efe2',
        'text-secondary': '#d5ccbf',
        'text-muted': '#aca5ba',
      },
    },
  },
})

// Message colors per mode, which makeColors does not take.
theme.inputs.light = {
  ...theme.inputs.light,
  'bg-user-message': '#dce6fa',
  'text-user-message': '#16224a',
  'bg-assistant-message': '#fbf7f2',
  'text-assistant-message': '#221d31',
}
theme.inputs.dark = {
  ...theme.inputs.dark,
  'bg-user-message': '#1d3f86',
  'text-user-message': '#f5efe2',
  'bg-assistant-message': '#1b203b',
  'text-assistant-message': '#f5efe2',
}

// The user's bubble carries the outfield wall's yellow line along its foot.
const STYLE: ThemeStyle = {
  UserMessage: {
    backgroundColor: 'bg-user-message',
    color: 'text-user-message',
    radius: 16,
    paddingX: 18,
    paddingY: 12,
    fill: {
      vector: {
        viewBox: 48,
        slice: 16,
        paths: [
          { d: 'M16 0H32Q48 0 48 16V32Q48 48 32 48H16Q0 48 0 32V16Q0 0 16 0Z', color: 'bg-user-message' },
          { d: 'M10 43H38V45H10Z', color: '#f5c542' },
        ],
      },
    },
  },
  AssistantMessage: {
    backgroundColor: 'bg-assistant-message',
    color: 'text-assistant-message',
    radius: 12,
    padding: 16,
    shadow: { y: 2, blur: 10, color: '#0000002a' },
  },
  Heading: { color: 'text-accent' },
  ToolUse: { backgroundColor: 'surface-1', radius: 8, paddingX: 10, paddingY: 4 },
}

// A crowd far off across the field, a summer evening's insects, a rare swell.
const SOUND: ThemeSound = {
  ambience: {
    layers: [
      { wave: 'brown', drone: true, gain: 0.22, filter: { type: 'bandpass', hz: 420, to: 520 }, tremolo: { hz: 0.08, depth: 0.35 } },
      { wave: 'pink', scatter: 0.04, gain: 0.12, attack: 1.4, release: 2.4, filter: { type: 'bandpass', hz: 700 } },
      { wave: 'sine', scatter: 0.3, notes: [4200, 4400, 4600], gain: 0.03, attack: 0.02, release: 0.12, pan: -0.6 },
      { wave: 'sine', scatter: 0.25, notes: [4300, 4500], gain: 0.03, attack: 0.02, release: 0.12, pan: 0.6 },
    ],
    reverb: 0.5,
  },
  cues: {
    send: { layers: [{ wave: 'triangle', notes: ['G4'], gain: 0.25, release: 0.25 }] },
    tool: { layers: [{ wave: 'crackle', gain: 0.12, release: 0.05 }] },
    done: { layers: [{ wave: 'bell', notes: ['C5', 'E5', 'G5'], step: 0.12, gain: 0.3, release: 1.2 }], reverb: 0.4 },
    ask: { layers: [{ wave: 'bell', notes: ['G5', 'D5'], step: 0.15, gain: 0.25, release: 0.8 }] },
    error: { layers: [{ wave: 'triangle', notes: ['A3', 'F3'], step: 0.15, gain: 0.25, release: 0.4 }] },
  },
}

const BASE: ThemeSetArgs = {
  colors: theme,
  backdrop: { scene: 'lions-park-sunset', glass: { blur: 18, opacity: 0.68 } },
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))

    if (unpainted !== undefined) {
      $.ui.toast(unpainted)
    }

    try {
      await $.theme.set({ ...BASE, style: STYLE, sound: SOUND })
    } catch (error) {
      $.ui.log(String(error))
      await $.theme.set(BASE)
    }

    return next(e)
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.surface !== 'desktop' && e.surface !== 'mobile') {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)

    return <Svg source={SCENE} alt="노을 하늘 아래 파란 관중석, 노란 타월로 VAMOS V9 최강삼성 응원" isInteractive />
  })
}
