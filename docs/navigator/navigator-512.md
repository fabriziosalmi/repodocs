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

[Cut here. The rest is in the README at the source.]
