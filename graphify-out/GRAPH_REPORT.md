# Graph Report - Air-Gesture  (2026-11-29)

## Corpus Check
- 27 files · ~9,894 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 250 nodes · 548 edges · 16 communities (10 shown, 6 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 115 edges (avg confidence: 0.64)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `46abee58`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- [[_COMMUNITY_Community 0|Community 0]]
- [[_COMMUNITY_Community 1|Community 1]]
- [[_COMMUNITY_Community 2|Community 2]]
- [[_COMMUNITY_Community 3|Community 3]]
- [[_COMMUNITY_Community 4|Community 4]]
- [[_COMMUNITY_Community 5|Community 5]]
- [[_COMMUNITY_Community 6|Community 6]]
- [[_COMMUNITY_Community 7|Community 7]]
- [[_COMMUNITY_Community 8|Community 8]]
- [[_COMMUNITY_Community 9|Community 9]]
- [[_COMMUNITY_Community 10|Community 10]]
- [[_COMMUNITY_Community 11|Community 11]]
- [[_COMMUNITY_Community 12|Community 12]]
- [[_COMMUNITY_Community 13|Community 13]]
- [[_COMMUNITY_Community 14|Community 14]]

## God Nodes (most connected - your core abstractions)
1. `Driver` - 40 edges
2. `GestureStateMachine` - 30 edges
3. `Config` - 30 edges
4. `Pipeline` - 20 edges
5. `ClassifierTests` - 19 edges
6. `make_hand()` - 19 edges
7. `CursorMapper` - 17 edges
8. `LeftButtonTests` - 16 edges
9. `DryRunBackend` - 14 edges
10. `ModeTests` - 13 edges

## Surprising Connections (you probably didn't know these)
- `make_hand()` --calls--> `HandLandmarks`  [INFERRED]
  tests/synth.py → gesture_core/types.py
- `Driver` --uses--> `State`  [INFERRED]
  tests/test_state_machine.py → gesture_core/state_machine.py
- `ModeTests` --uses--> `State`  [INFERRED]
  tests/test_state_machine.py → gesture_core/state_machine.py
- `LeftButtonTests` --uses--> `State`  [INFERRED]
  tests/test_state_machine.py → gesture_core/state_machine.py
- `Driver` --uses--> `GestureStateMachine`  [INFERRED]
  tests/test_state_machine.py → gesture_core/state_machine.py

## Communities (16 total, 6 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.19
Nodes (5): Driver, LeftButtonTests, ModeTests, Menyuapi state machine pada 30 fps dan mengumpulkan perintah., Masuk mode kursor: telapak terbuka ditahan > engage_hold_s.

### Community 1 - "Community 1"
Cohesion: 0.08
Nodes (11): ABC, DryRunBackend, get_backend(), InputBackend, Abstraksi injeksi input OS (PRD §10.7). Port macOS = implementasi InputBackend b, Tidak menyentuh OS: hanya mencatat. Aman untuk uji pertama & untuk non-Windows., Backend Windows murni ctypes (tanpa pynput untuk output -> latensi rendah, depen, WindowsBackend (+3 more)

### Community 2 - "Community 2"
Cohesion: 0.12
Nodes (13): CapturedFrame, CaptureThread, Thread 1: capture kamera. Frame di-flip (cermin) dan ditaruh di buffer tunggal., InferenceThread, Thread 2: MediaPipe HandLandmarker (LIVE_STREAM + detect_async)., Pipeline, put_latest(), Antrean 'latest wins' (PRD §9.2: buffer tunggal, frame lama dibuang). (+5 more)

### Community 3 - "Community 3"
Cohesion: 0.07
Nodes (26): 1. Klasifikasi gestur (tanpa machine learning), 2. State machine: mode kursor, 3. Dari tangan ke kursor, 4. Injeksi input, 🖐️ AirControl — GestureInput, Alur data, Bagaimana sistem bekerja, Batasan pengukuran latensi (+18 more)

### Community 4 - "Community 4"
Cohesion: 0.17
Nodes (6): HeuristicClassifier, GestureEvent, ev(), make_hand(), Generator landmark tangan sintetis (tangan menghadap kamera, jari ke atas, y ke, ClassifierTests

### Community 5 - "Community 5"
Cohesion: 0.11
Nodes (12): Klasifikasi gestur statis berbasis heuristik geometri landmark (tanpa ML).  Semu, Konfigurasi. Semua ambang batas di sini perlu di-tuning dengan kamera/tangan nya, Folder proyek saat dev; sys._MEIPASS saat dibundel PyInstaller (model ikut di sa, _resource_root(), Peta koordinat tangan (ternormalisasi) -> piksel layar, lalu One Euro Filter di, draw(), Jendela preview debug: skeleton tangan, region aktif, label & rasio untuk tuning, main() (+4 more)

### Community 6 - "Community 6"
Cohesion: 0.25
Nodes (6): _engaged_state_for(), GestureStateMachine, _ms(), Rate control: kecepatan scroll sebanding offset vertikal dari titik awal pose du, Aman dipanggil dari thread lain (mis. hotkey)., ActionCommand

### Community 7 - "Community 7"
Cohesion: 0.19
Nodes (8): Config, CursorMapper, State, ConfigTests, CursorMapperTests, FreezeTests, RightClickTests, ScrollTests

### Community 8 - "Community 8"
Cohesion: 0.21
Nodes (4): _alpha(), OneEuroFilter, One Euro Filter (Casiez et al., 2012). Waktu dalam detik., OneEuroTests

## Knowledge Gaps
- **46 isolated node(s):** `Titik masuk untuk PyInstaller (setara `python -m gesture_core`).`, `GestureInput (AirControl) - Fase 0 proof of concept.`, `Titik masuk:  python -m gesture_core [--dry-run] [--no-preview] [--config profil`, `Klasifikasi gestur statis berbasis heuristik geometri landmark (tanpa ML).  Semu`, `Kontrak antarmuka inti (PRD §15) + field tambahan untuk latensi/debug.` (+41 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Config` connect `Community 7` to `Community 0`, `Community 2`, `Community 4`, `Community 5`, `Community 6`?**
  _High betweenness centrality (0.316) - this node is a cross-community bridge._
- **Why does `DryRunBackend` connect `Community 1` to `Community 2`?**
  _High betweenness centrality (0.143) - this node is a cross-community bridge._
- **Why does `GestureStateMachine` connect `Community 6` to `Community 0`, `Community 2`, `Community 4`, `Community 5`, `Community 7`, `Community 9`?**
  _High betweenness centrality (0.130) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Driver` (e.g. with `Config` and `CursorMapper`) actually correct?**
  _`Driver` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Are the 12 inferred relationships involving `GestureStateMachine` (e.g. with `Config` and `ActionCommand`) actually correct?**
  _`GestureStateMachine` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Are the 28 inferred relationships involving `Config` (e.g. with `HeuristicClassifier` and `InferenceThread`) actually correct?**
  _`Config` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Are the 13 inferred relationships involving `Pipeline` (e.g. with `HeuristicClassifier` and `Config`) actually correct?**
  _`Pipeline` has 13 INFERRED edges - model-reasoned connections that need verification._