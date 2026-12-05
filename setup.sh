#!/bin/bash
# Dragon Gate - setup + generazione 3D (TRELLIS.2) su pod RunPod
set -x
cd /workspace || mkdir -p /workspace && cd /workspace
[ -d TRELLIS.2 ] || git clone --depth 1 https://github.com/microsoft/TRELLIS.2.git
cd TRELLIS.2
pip install --no-cache-dir trimesh kornia timm transformers tensorboard pandas lpips zstandard "gradio==6.0.1" imageio imageio-ffmpeg opencv-python-headless ninja
pip install --no-cache-dir "git+https://github.com/EasternJournalist/utils3d.git@9a4eb15e4021b67b12c460c7057d642626897ec8"
pip install --no-cache-dir /workspace/TRELLIS.2/o-voxel --no-build-isolation
python3 -c "import o_voxel, trimesh; print('DEPS_OK')"
mkdir -p /workspace/dragon
[ -f /workspace/dragon/in_gen.png ] || curl -sL -o /workspace/dragon/in_gen.png https://raw.githubusercontent.com/lilithbun/dg-tools/main/in_gen.png
[ -f /workspace/dragon/run.py ] || curl -sL -o /workspace/dragon/run.py https://raw.githubusercontent.com/lilithbun/dg-tools/main/run.py
python3 /workspace/dragon/run.py 1024 2>&1 | tail -40 || python3 /workspace/dragon/run.py 512 2>&1 | tail -40
echo "=== FINITO"
ls -la /workspace/dragon/
