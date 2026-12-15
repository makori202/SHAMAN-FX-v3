name: SHAMAN FX v3.0 CI & Windows VST3 Build

on:
  push:
    branches: [ main, master ]
  workflow_dispatch:

jobs:
  tests-linux:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Generate Project Files
        run: python3 build_all_v3.py
      - name: Build & Run Core DSP Verification
        run: |
          g++ -std=c++20 -O2 -Icore tests/verify_core.cpp -o verify_core
          ./verify_core

  windows-vst3:
    needs: tests-linux
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v4
      - name: Generate Project Files
        run: python build_all_v3.py
      - name: Configure CMake
        run: cmake -B build -G "Visual Studio 17 2022" -A x64
      - name: Build SHAMAN FX v3 VST3
        run: cmake --build build --config Release --target ShamanWorkstationV3_VST3
      - name: Upload VST3 Artifact
        uses: actions/upload-artifact@v4
        with:
          name: SHAMAN-FX-v3-VST3-Windows
          path: build/ShamanWorkstationV3_artefacts/Release/VST3/
