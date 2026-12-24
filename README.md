# 🛡️ Hervy — Secure-by-Design Voice Interface (PoC)

![Status](https://img.shields.io/badge/Status-Work%20in%20Progress-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-blue?style=for-the-badge)
![Edge-TTS](https://img.shields.io/badge/TTS-Edge--TTS-purple?style=for-the-badge)
![AI Security](https://img.shields.io/badge/Focus-AI%20Security-red?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey?style=for-the-badge&logo=apple)
![License](https://img.shields.io/github/license/leonardomaldonadoescobedo-create/hervy-ai-security?style=for-the-badge)

> **⚠️ Work in Progress — Phase 1 PoC**
>
> Hervy is an early-stage Proof of Concept under active development. Phase 1 establishes a deterministic, zero-arbitrary-input voice execution baseline before introducing Speech-to-Text (STT), Large Language Models (LLMs), or agentic capabilities in future phases.

**Hervy** is an experimental multilingual voice assistant interface built in Python using Object-Oriented Programming (OOP). Its architecture follows a **Secure-by-Design** approach, prioritizing controlled execution, reduced input exposure, and explicit system boundaries.

Rather than connecting an unrestricted LLM directly to system-level tools, Hervy begins with a closed and deterministic execution model. It combines a Tkinter visual state interface with Edge-TTS neural speech synthesis across **Spanish, English, and Japanese**.

The long-term objective is to explore how AI assistant capabilities can be introduced progressively while maintaining security controls against threats such as Prompt Injection, Command Injection, and Excessive Agency.

---

## 📋 Table of Contents

1. [Executive Summary & AI Security Approach](#1-executive-summary--ai-security-approach)
2. [Visual Demo & UI Preview](#2-visual-demo--ui-preview)
3. [Architecture & Execution Flow](#3-architecture--execution-flow)
4. [Security Analysis & Threat Model](#4-security-analysis--threat-model)
5. [Quickstart & Usage](#5-quickstart--usage)
6. [Development Roadmap](#6-development-roadmap)
7. [Responsible Use & Security Policy](#7-responsible-use--security-policy)
8. [Contributing](#8-contributing)
9. [License](#9-license)

---

## 1. Executive Summary & AI Security Approach

Many experimental AI voice assistants introduce unrestricted text or audio input and connect it to an LLM before establishing clear execution boundaries.

Hervy takes a different development approach: **establish a controlled baseline first, then introduce additional capabilities under explicit security constraints.**

### Zero-Arbitrary-Input Baseline

During Phase 1, Hervy uses a deterministic execution catalog:

- **Controlled Speech Content:** Spoken phrases are hardcoded within dedicated language methods (`speak_spanish`, `speak_english`, and `speak_japanese`). Arbitrary user-provided text is not currently exposed to the speech execution pipeline.
- **Shell-Free Process Invocation:** Audio playback uses an explicit argument list through `subprocess.run()` rather than `shell=True`. This avoids shell interpretation of command arguments.
- **Localized Error Handling:** Language execution methods include error-handling logic to manage runtime failures within the current workflow.
- **Explicit Execution Sequence:** The startup routine follows a predefined language sequence rather than making autonomous decisions or invoking external tools.

This baseline reduces the current input attack surface. It does not represent a complete security guarantee or eliminate all possible runtime risks.

---

## 2. Visual Demo & UI Preview

### Live Execution Demo — Spanish / English / Japanese

The demonstration shows Hervy's sequential multilingual startup routine and the corresponding visual state transitions.

**Demo recording:** `assets/hervy-demo.mp4`

[▶ Watch the Hervy multilingual demonstration](assets/hervy-demo.mp4)

### Active Language Visual States

| Spanish Active | English Active | Japanese Active |
|:---:|:---:|:---:|
| ![Spanish Active State](assets/state_es.png) | ![English Active State](assets/state_en.png) | ![Japanese Active State](assets/state_ja.png) |
| **Cyan** — `#00BFFF` | **Blue** — `#2542FF` | **Purple** — `#912FEC` |
| `es-MX-JorgeNeural` | `en-GB-RyanNeural` | `ja-JP-KeitaNeural` |

The initial interface state uses a white ring (`#FFFFFF`) before the multilingual sequence begins.

---

## 3. Architecture & Execution Flow

### Step-by-Step Pipeline

When `main.py` executes, Hervy initializes its Tkinter interface and begins a predefined multilingual startup sequence.

The current execution pipeline consists of:

1. Initialize the `Hervy` class and GUI components.
2. Render the visual interface and initial white state ring.
3. Execute the Spanish speech method.
4. Execute the English speech method.
5. Execute the Japanese speech method.
6. Enter the Tkinter event loop through `mainloop()`.

Each language method invokes the shared speech pipeline with its corresponding text, voice, and visual state.

### Execution Flow Diagram

```mermaid
flowchart TD
    A["Initialize Hervy"] --> B["Create Tkinter Interface"]
    B --> C["Initial State: White Ring"]

    C --> D["Spanish: speak_spanish()"]
    D --> E["English: speak_english()"]
    E --> F["Japanese: speak_japanese()"]

    subgraph Speech_Pipeline ["Shared Speech Pipeline"]
        G["Update Visual State"]
        H["Generate Speech with Edge-TTS"]
        I["Save Temporary MP3"]
        J["Play Audio using afplay"]
        K["Remove Temporary File"]

        G --> H --> I --> J --> K
    end

    D -.-> G
    E -.-> G
    F -.-> G

    F --> L["Enter Tkinter mainloop()"]
```

### Component Stack

| Component | Technology | Architectural Role |
|:---|:---|:---|
| GUI & Visual State | `tkinter` / `Canvas` | Renders the interface and language state ring. |
| Neural Speech Synthesis | `edge_tts` | Generates multilingual neural speech. |
| Async Runtime | `asyncio` | Executes asynchronous Edge-TTS synthesis. |
| Audio Playback | `subprocess` / `afplay` | Invokes native macOS audio playback without shell execution. |
| Temporary File Management | `os` | Removes generated temporary audio files after playback. |
| Concurrency Foundation | Python runtime | Current speech execution is synchronous from the GUI workflow. |

### Language & Visual State Mapping

| Execution Order | Method | `self.counter` | Neural Voice | Ring Color |
|:---|:---|:---:|:---|:---|
| Initialization | `__init__()` | `0` | — | White `#FFFFFF` |
| 1st | `speak_spanish()` | `3` | `es-MX-JorgeNeural` | Cyan `#00BFFF` |
| 2nd | `speak_english()` | `1` | `en-GB-RyanNeural` | Blue `#2542FF` |
| 3rd | `speak_japanese()` | `2` | `ja-JP-KeitaNeural` | Purple `#912FEC` |

### Speech Pipeline Details

The shared speech workflow currently performs the following operations:

- Updates the visual state.
- Generates speech using `edge_tts.Communicate`.
- Saves the generated audio to `voz_temp.mp3`.
- Plays the audio through `afplay`.
- Removes the temporary file after playback completes.

The current implementation uses a fixed temporary filename and synchronous audio playback. These are known areas for future hardening.

---

## 4. Security Analysis & Threat Model

Security transparency is a core principle of Hervy's development.

The following table documents current implementation limitations and planned improvements. Identifying a potential weakness does not mean that an exploit has been demonstrated.

| Threat Vector / Weakness | Current Implementation & Risk | Planned Mitigation |
|:---|:---|:---|
| **Predictable Temporary Files** | Uses `voz_temp.mp3` in the working directory. Concurrent executions, unexpected failures, or an unsafe shared directory could create file-handling risks. | Introduce secure temporary-file handling through `tempfile`, restrictive permissions, and `try/finally` cleanup. |
| **OS Binary Dependency** | Relies on macOS `afplay` for audio playback. This limits portability. | Evaluate a cross-platform audio backend. |
| **Main Thread Blocking** | `asyncio.run()` and synchronous subprocess playback can block the Tkinter GUI thread during speech generation and playback. | Introduce background workers using `threading` and `queue.Queue`. |
| **Unused Constructor State** | Attributes such as `self.name` and `self.voice` are initialized but are not consistently used by the hardcoded language methods. | Centralize language profiles and allowed phrases in a configuration structure. |
| **Future Untrusted Input** | Phase 1 does not expose arbitrary user text or audio input. Future STT and LLM integration will introduce new input-handling risks. | Implement input validation, constrained intent routing, and security testing before expanding execution capabilities. |

### Security Design Principles

Hervy's development follows these principles:

1. **Least Privilege:** Future assistant capabilities should receive only the permissions required for their intended functions.
2. **Controlled Execution:** External commands and system interactions should remain explicitly defined and constrained.
3. **Input Validation:** Future user-provided content must be validated before reaching sensitive execution components.
4. **Separation of Concerns:** Speech synthesis, interface updates, input processing, and execution logic should be separated as the architecture evolves.
5. **Defense in Depth:** No single input filter or prompt-level restriction should be treated as a complete security boundary.

---

## 5. Quickstart & Usage

### Prerequisites

- **Operating System:** macOS (Phase 1 uses native `afplay`).
- **Python:** Python 3 with Tkinter support.
- **Network:** Active internet connection for Edge-TTS cloud speech synthesis.
- **Dependency:** `edge-tts`.

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/leonardomaldonadoescobedo-create/hervy-ai-security.git

# 2. Enter the project directory
cd hervy-ai-security

# 3. Create a virtual environment
python3 -m venv .venv

# 4. Activate the virtual environment
source .venv/bin/activate

# 5. Install the dependency
pip install edge-tts

# 6. Run Hervy
python3 main.py
```

### Expected Output

Running the application initializes the GUI and starts the predefined multilingual speech sequence.

The expected sequence is:

```text
[Spanish]
Bienvenido a casa.
Señor estoy a sus ordenes.

[English]
Welcome home.
At your service, sir.

[Japanese]
お帰りなさい。
先生、お世話になっております。
```

The visual ring changes according to the active language.

**Runtime Note:** Audio synthesis and playback currently execute synchronously in the GUI workflow. The interface may become temporarily unresponsive while these operations are running. This is a known limitation scheduled for Phase 2.

---

## 6. Development Roadmap

Hervy is being developed incrementally, with each phase introducing additional functionality and security considerations.

### Phase 1 — Deterministic Voice & Visual Core

**Current PoC**

- [x] Tkinter graphical interface and visual state ring.
- [x] Initial white state and three language-specific visual states.
- [x] Multilingual neural TTS using Edge-TTS.
- [x] Spanish, English, and Japanese voice profiles.
- [x] Shell-free audio playback through `subprocess.run()`.
- [x] Temporary audio file cleanup after normal playback.

### Phase 2 — Hardened Runtime & Cross-Platform Audio

**Next Development Phase**

- [ ] Improve temporary-file security and lifecycle management.
- [ ] Evaluate in-memory audio processing or secure temporary-file alternatives.
- [ ] Replace the macOS-specific audio dependency with a cross-platform backend.
- [ ] Move speech synthesis and playback away from the Tkinter main thread.
- [ ] Introduce `threading` and `queue.Queue` for background task coordination.
- [ ] Refactor hardcoded phrases and unused constructor attributes into structured configuration.

### Phase 3 — Guardrailed Input & Agentic Controls

**Planned**

- [ ] Introduce a controlled Speech-to-Text (STT) input pipeline.
- [ ] Establish input validation and explicit trust boundaries.
- [ ] Integrate LLM reasoning behind constrained execution interfaces.
- [ ] Implement allowlisted intent routing and permission checks.
- [ ] Evaluate defenses against direct and indirect prompt injection.
- [ ] Add automated security tests, malformed-input tests, and runtime failure tests.
- [ ] Evaluate safeguards against excessive agency and unauthorized tool invocation.

---

## 7. Responsible Use & Security Policy

### Disclaimer

Hervy is an experimental **AI security and software architecture research project** intended for educational, prototyping, and defensive engineering purposes.

It is provided "as is", without warranties of any kind.

Phase 1 is not designed for production deployment. Its current implementation has documented limitations involving temporary-file handling, synchronous execution, and platform-specific audio playback.

Future integrations involving STT, LLMs, or system-level tools must undergo additional security design, testing, and validation before being considered suitable for broader use.

### Reporting Security Issues

Security feedback and responsible vulnerability reports are welcome.

Please avoid publishing sensitive vulnerability details or exploit instructions in public issues. Use GitHub's private vulnerability reporting feature if it is enabled for this repository, or contact the repository maintainer through GitHub.

---

## 8. Contributing

Hervy is an active development project. Contributions, technical feedback, and architectural reviews are welcome, particularly in the following areas:

### Priority Areas

1. **Secure Audio Handling:** Improving temporary-file lifecycle management and exploring in-memory audio processing.
2. **Non-Blocking UI Architecture:** Separating asynchronous TTS operations from Tkinter's main event loop.
3. **Cross-Platform Audio:** Evaluating portable audio playback solutions.
4. **AI Security Testing:** Developing tests for input validation, prompt injection boundaries, and constrained execution.
5. **Code Architecture:** Improving separation of concerns and configuration management.

### How to Contribute

1. Fork the repository.
2. Create a feature branch:

   ```bash
   git checkout -b feat/your-feature
   ```

3. Implement and test your changes.
4. Ensure new features preserve the project's controlled-execution principles.
5. Submit a Pull Request describing the changes and their security implications.

---

## 9. License

Distributed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.

See the [LICENSE](LICENSE) file for the complete license terms.

---

<p align="center">
  <strong>Hervy — Building AI Interfaces with Security at the Core.</strong>
</p>
