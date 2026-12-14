# navigator

The Sentient Interface SDK. Navigate the web with gesture, voice, and predictive AI.

- Source: https://github.com/fabriziosalmi/navigator
- Site: https://fabriziosalmi.github.io/navigator/
- Language: TypeScript
- License: MIT
- Topics: accessibility, keyboard-navigation, sdk, state-management, typescript, web

A plugin-based SDK for building keyboard-navigable web interfaces with a Redux-like state management layer.

**[Documentation](https://github.com/fabriziosalmi/navigator/tree/main/apps/docs-site)** | **[Cookbook](https://github.com/fabriziosalmi/navigator/blob/main/apps/docs-site/cookbook.md)**

Navigator is a **decoupled, plugin-based SDK** for building web interfaces driven by pluggable input sources. The core provides lifecycle management, a Redux-like Store, and a cognitive middleware that classifies user interaction patterns into behavioral states (neutral, frustrated, concentrated, exploring, learning).

## Table of Contents

- Key Features
- Quick Start (React)
- Performance Optimizations
- Documentation
- Architecture
- Quality & Validation
- Available Packages
- Use Cases
- Contributing
- Community & Support
- License
- Acknowledgments

## Key Features

*   **Plugin-Based Architecture:** The entire system is modular. Register input plugins (e.g., keyboard) or output plugins (e.g., DOM renderer) independently. Plugins communicate through a central Store rather than talking directly to each other.
*   **Redux-Like Store:** Unidirectional data flow with actions, reducers, and middleware. State is read-only and updated only through dispatched actions.
*   **Behavioral State Middleware:** A built-in cognitive middleware tracks user interaction patterns (error rate, action variety, timing) and classifies behavior into states. Plugins can subscribe to these states to adapt the UI.
*   **Parallel Plugin Initialization:** Plugins with higher priority are initialized in parallel, reducing startup time for setups with multiple critical plugins.
*   **Framework Agnostic:** The core has no DOM or framework dependencies. An official React wrapper (`@navigator.menu/react`) is included.
*   **TypeScript First:** All packages are written in TypeScript with full type definitions exported.
*   **Scaffolding Tools:** A CLI (`@navigator.menu/cli`) and `create-navigator-app` help you bootstrap new projects quickly.

## Quick Start (React)

Get a keyboard-controlled app running in under 5 minutes.

### Prerequisites

- Node.js 18.0.0 or higher
- npm, yarn, or pnpm

### 1. Install Dependencies

Using npm:

```bash
npm install @navigator.menu/core @navigator.menu/react @navigator.menu/plugin-keyboard
```

Using pnpm:

```bash
pnpm add @navigator.menu/core @navigator.menu/react @navigator.menu/plugin-keyboard
```

Using yarn:

```bash
yarn add @navigator.menu/core @navigator.menu/react @navigator.menu/plugin-keyboard
```

### 2. Add to Your React App

```tsx
import { useState, useEffect } from 'react';
import { useNavigator } from '@navigator.menu/react';
import { KeyboardPlugin } from '@navigator.menu/plugin-keyboard';

function App() {
  const [currentCard, setCurrentCard] = useState(0);
  const [behavioralState, setBehavioralState] = useState('neutral');

  // Initialize Navigator with KeyboardPlugin
  const { core } = useNavigator({
    plugins: [new KeyboardPlugin()],
    autoStart: true
  });

  // Subscribe to Store state changes
  useEffect(() => {
    if (!core) return;

    const unsubscribe = core.store.subscribe(() => {
      const state = core.store.getState();
      setCurrentCard(state.navigation.currentCard);
      setBehavioralState(state.cognitive.currentState);
    });

    return unsubscribe;
  }, [core]);

  return (
    <div>
      <h1>Navigator Demo</h1>
      <p>Use Arrow Keys to navigate!</p>
      <div>Current Card: <strong>{currentCard}</strong></div>
      <div>Behavioral State: <strong>{behavioralState}</strong></div>
    </div>
  );
}
```

### 3. Run it!

```bash
npm run dev
```

[Cut here. The rest is in the README at the source.]
