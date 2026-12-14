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

The UI reacts to state changes dispatched through the Store. Swap `KeyboardPlugin` for a different input plugin and your application code remains unchanged.

> For more examples, see the **[Cookbook](https://github.com/fabriziosalmi/navigator/blob/main/apps/docs-site/cookbook.md)**.

## Performance Optimizations

Navigator Core includes performance features to reduce startup overhead:

### Parallel Plugin Initialization

Plugins are initialized in parallel based on priority, reducing startup time when multiple critical plugins are registered:

```typescript
// Critical plugins (priority >= 100) load in parallel
// Deferred plugins (priority < 100) load in background

const core = new NavigatorCore();
core.registerPlugin('keyboard', new KeyboardPlugin(), { priority: 100 });
core.registerPlugin('analytics', new AnalyticsPlugin(), { priority: 50 });

await core.init();
```

Critical plugins with high priority are initialized concurrently; lower-priority plugins are deferred to the background.

### Debounced State Watchers

The legacy `AppState` API (deprecated, see [Architecture](https://github.com/fabriziosalmi/navigator/blob/main/apps/docs-site/architecture.md)) supports opt-in debouncing to reduce callback frequency for high-frequency updates:

```typescript
// High-frequency updates: debounce mode
appState.watch('user.mousePosition', (pos) => {
  renderCursor(pos);
}, { mode: 'debounce', debounceMs: 16 });
```

Note: `AppState` is deprecated in v3.0. New code should use `store.subscribe()`.

## Documentation

- **[Cookbook](https://github.com/fabriziosalmi/navigator/blob/main/apps/docs-site/cookbook.md)** - Working examples
- **[Architecture](https://github.com/fabriziosalmi/navigator/blob/main/apps/docs-site/architecture.md)** - Design and data flow
- **[Plugin Development](https://github.com/fabriziosalmi/navigator/blob/main/apps/docs-site/plugin-architecture.md)** - Build your own plugins
- **[Behavioral State Middleware](https://github.com/fabriziosalmi/navigator/blob/main/apps/docs-site/cognitive-intelligence.md)** - How user behavior classification works
- **[Optimization Guide](https://github.com/fabriziosalmi/navigator/blob/main/apps/docs-site/optimization-guide.md)** - Performance tips

## Architecture

Navigator is a **monorepo** containing the core SDK, official plugins, framework wrappers, and demo applications.

```
/navigator
├── packages/                # The SDK (published to npm)
│   ├── core/                # Core engine (Store, EventBus, AppState, Lifecycle)
│   ├── types/               # TypeScript definitions
│   ├── pdk/                 # Plugin Development Kit
│   ├── cli/                 # Scaffolding tool (`create-app`)
│   ├── create-navigator-app/ # App scaffolding tool
│   ├── plugin-keyboard/     # Keyboard input plugin
│   ├── plugin-logger/       # Configurable logging plugin
│   ├── plugin-dom-renderer/ # DOM manipulation helpers
│   ├── plugin-mock-gesture/ # Testing utilities
│   └── react/               # React wrapper (`useNavigator` hook)
│
├── apps/                    # Example applications
│   ├── showcase/            # Demo showcase application
│   ├── docs-site/           # Documentation
│   ├── pdk-demo/            # PDK demonstration
│   └── react-test-app/      # E2E validation app
│
└── project-docs/            # Project documentation
    ├── adrs/                # Architecture Decision Records
    ├── reports/             # Project reports
    └── research/            # Research documents
```

### Core Principles

1. **Input Plugins Capture, They Don't Act**
   Plugins translate physical inputs into Store actions. They never manipulate your application directly.

2. **Your App Subscribes to State, Not Raw Events**
   Subscribe to `store.subscribe()` for state changes. Changing the input plugin doesn't require changing your application code.

3. **The Store is the Single Source of Truth**
   All state changes flow through the Redux-like Store.

[Cut here. The rest is in the README at the source.]
