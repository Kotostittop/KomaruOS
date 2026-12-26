# KomaruOS

> **Experimental lightweight Linux-based environment designed to unify iOS (`.ipa`), Android (`.apk`), and Windows (`.exe`) execution layers on standard PC hardware.**

## About the Project
**KomaruOS** is an independent, open-source operating system concept and compatibility wrapper. Instead of heavy virtualization, it aims to route native and decrypted application packages directly to open-source translation layers under a unified lightweight desktop environment.

### Planned Architecture
* **Core:** Minimalist Linux kernel (optimized for low-end and modern x86_64 hardware)
* **Windows Layer:** Wine / Proton integration for `.exe` binaries
* **Android Layer:** Waydroid container integration for `.apk` packages
* **iOS Layer:** Open-source HLE/translation wrapper (e.g., touchHLE) for decrypted `.ipa` archives
* **Unified Launcher (`komaru-run`):** Automatic MIME-type routing for double-click execution

## Status
**Early Development (Pre-Alpha)** — Building the core ISO pipeline and unified file dispatcher.

## Author & License
Created by **Kotosti_ttop**.  
Distributed under the **MIT License**. See `LICENSE` for more information.

---

### Legal Disclaimer
*KomaruOS is an independent hobbyist project and is **not** affiliated with, endorsed by, sponsored by, or connected to Apple Inc., Google LLC, or Microsoft Corporation. All product names, logos, and brands are property of their respective owners. This repository contains **no** proprietary code, copyrighted system files, DRM circumvention tools, or third-party applications.*
