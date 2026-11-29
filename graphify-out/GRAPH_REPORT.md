# Graph Report - Air-Gesture  (2026-11-29)

## Corpus Check
- 45 files · ~14,828 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 352 nodes · 678 edges · 20 communities (10 shown, 10 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 107 edges (avg confidence: 0.55)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0b18ba86`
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
- [[_COMMUNITY_Community 15|Community 15]]
- [[_COMMUNITY_Community 16|Community 16]]
- [[_COMMUNITY_Community 17|Community 17]]
- [[_COMMUNITY_Community 18|Community 18]]

## God Nodes (most connected - your core abstractions)
1. `Driver` - 40 edges
2. `GestureStateMachine` - 29 edges
3. `Config` - 27 edges
4. `GestureStateMachine` - 20 edges
5. `ClassifierTests` - 19 edges
6. `make_hand()` - 18 edges
7. `LeftButtonTests` - 16 edges
8. `Pipeline` - 16 edges
9. `Pipeline` - 15 edges
10. `CursorMapper` - 15 edges

## Surprising Connections (you probably didn't know these)
- `GestureStateMachine` --uses--> `Config`  [INFERRED]
  gesture_core/state_machine.py → aerotouch/config.py
- `GestureStateMachine` --uses--> `ActionCommand`  [INFERRED]
  gesture_core/state_machine.py → aerotouch/types.py
- `GestureStateMachine` --uses--> `GestureEvent`  [INFERRED]
  gesture_core/state_machine.py → aerotouch/types.py
- `Pipeline` --uses--> `CursorMapper`  [INFERRED]
  gesture_core/pipeline.py → aerotouch/cursor_mapper.py
- `Pipeline` --uses--> `LatencyStats`  [INFERRED]
  gesture_core/pipeline.py → aerotouch/metrics.py

## Communities (20 total, 10 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.05
Nodes (27): CapturedFrame, CaptureThread, Thread 1: capture kamera. Frame di-flip (cermin) dan ditaruh di buffer tunggal., HeuristicClassifier, Klasifikasi gestur statis berbasis heuristik geometri landmark (tanpa ML).  Semu, Config, Konfigurasi. Semua ambang batas di sini perlu di-tuning dengan kamera/tangan nya, Folder proyek saat dev; sys._MEIPASS saat dibundel PyInstaller (model ikut di sa (+19 more)

### Community 1 - "Community 1"
Cohesion: 0.13
Nodes (11): CursorMapper, State, CursorMapperTests, Driver, FreezeTests, LeftButtonTests, ModeTests, Menyuapi state machine pada 30 fps dan mengumpulkan perintah. (+3 more)

### Community 2 - "Community 2"
Cohesion: 0.06
Nodes (20): CapturedFrame, CaptureThread, Thread 1: capture kamera. Frame di-flip (cermin) dan ditaruh di buffer tunggal., Klasifikasi gestur statis berbasis heuristik geometri landmark (tanpa ML).  Semu, Config, Konfigurasi. Semua ambang batas di sini perlu di-tuning dengan kamera/tangan nya, Folder proyek saat dev; sys._MEIPASS saat dibundel PyInstaller (model ikut di sa, _resource_root() (+12 more)

### Community 3 - "Community 3"
Cohesion: 0.1
Nodes (13): ABC, button(), DryRunBackend, get_backend(), InputBackend, move(), Abstraksi injeksi input OS (PRD §10.7). Port macOS = implementasi InputBackend b, Tidak menyentuh OS: hanya mencatat. Aman untuk uji pertama & untuk non-Windows. (+5 more)

### Community 4 - "Community 4"
Cohesion: 0.14
Nodes (7): ev(), make_hand(), Generator landmark tangan sintetis (tangan menghadap kamera, jari ke atas, y ke, ClassifierTests, n(), PipelineSmoke, Smoke test pipeline end-to-end tanpa kamera/MediaPipe: landmark sintetis -> back

### Community 5 - "Community 5"
Cohesion: 0.07
Nodes (26): 1. Klasifikasi gestur (tanpa machine learning), 2. State machine: mode kursor, 3. Dari tangan ke kursor, 4. Injeksi input, 🖐️ AeroTouch, Alur data, Bagaimana sistem bekerja, Batasan pengukuran latensi (+18 more)

### Community 6 - "Community 6"
Cohesion: 0.09
Nodes (9): _alpha(), OneEuroFilter, One Euro Filter (Casiez et al., 2012). Waktu dalam detik., CursorMapper, Peta koordinat tangan (ternormalisasi) -> piksel layar, lalu One Euro Filter di, _alpha(), OneEuroFilter, One Euro Filter (Casiez et al., 2012). Waktu dalam detik. (+1 more)

### Community 7 - "Community 7"
Cohesion: 0.18
Nodes (6): _engaged_state_for(), GestureStateMachine, _ms(), State machine gestur -> perintah abstrak (ActionCommand).  Semua waktu `t` adala, Rate control: kecepatan scroll sebanding offset vertikal dari titik awal pose du, Aman dipanggil dari thread lain (mis. hotkey).

### Community 8 - "Community 8"
Cohesion: 0.23
Nodes (5): _engaged_state_for(), GestureStateMachine, _ms(), Rate control: kecepatan scroll sebanding offset vertikal dari titik awal pose du, Aman dipanggil dari thread lain (mis. hotkey).

## Knowledge Gaps
- **68 isolated node(s):** `Titik masuk untuk PyInstaller (setara `python -m gesture_core`).`, `Titik masuk untuk PyInstaller (setara `python -m aerotouch`).`, `GestureInput (AirControl) - Fase 0 proof of concept.`, `Titik masuk:  python -m gesture_core [--dry-run] [--no-preview] [--config profil`, `Klasifikasi gestur statis berbasis heuristik geometri landmark (tanpa ML).  Semu` (+63 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Config` connect `Community 0` to `Community 1`, `Community 2`, `Community 4`, `Community 6`, `Community 7`, `Community 8`, `Community 11`?**
  _High betweenness centrality (0.316) - this node is a cross-community bridge._
- **Why does `Pipeline` connect `Community 0` to `Community 1`, `Community 2`, `Community 9`, `Community 7`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Why does `GestureStateMachine` connect `Community 7` to `Community 0`, `Community 1`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Driver` (e.g. with `Config` and `CursorMapper`) actually correct?**
  _`Driver` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Are the 12 inferred relationships involving `GestureStateMachine` (e.g. with `Pipeline` and `Driver`) actually correct?**
  _`GestureStateMachine` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Are the 26 inferred relationships involving `Config` (e.g. with `HeuristicClassifier` and `InferenceThread`) actually correct?**
  _`Config` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Are the 3 inferred relationships involving `GestureStateMachine` (e.g. with `Config` and `ActionCommand`) actually correct?**
  _`GestureStateMachine` has 3 INFERRED edges - model-reasoned connections that need verification._