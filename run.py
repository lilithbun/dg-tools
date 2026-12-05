import os, sys, time
os.environ['PYTORCH_CUDA_ALLOC_CONF'] = 'expandable_segments:True'
os.environ['OPENCV_IO_ENABLE_OPENEXR'] = '1'
from PIL import Image
import torch

RES = int(sys.argv[1]) if len(sys.argv) > 1 else 1024
from trellis2.pipelines import Trellis2ImageTo3DPipeline
import o_voxel

t0 = time.time()
pipe = Trellis2ImageTo3DPipeline.from_pretrained("microsoft/TRELLIS.2-4B")
pipe.cuda()
print("WEIGHTS LOADED", round(time.time() - t0, 1), flush=True)

img = Image.open('/workspace/dragon/in_gen.png').convert('RGB')
print("INPUT", img.size, flush=True)

mesh = pipe.run(img, resolution=RES)[0]
print("MESH v/f", len(mesh.vertices), len(mesh.faces), flush=True)

glb = o_voxel.postprocess.to_glb(
    vertices=mesh.vertices, faces=mesh.faces, attr_volume=mesh.attrs, coords=mesh.coords,
    attr_layout=mesh.layout, voxel_size=mesh.voxel_size,
    aabb=[[-0.5, -0.5, -0.5], [0.5, 0.5, 0.5]],
    decimation_target=1000000, texture_size=4096, remesh=True, remesh_band=1,
    remesh_project=0, verbose=True)
out = f'/workspace/dragon/dragon_{RES}.glb'
glb.export(out, extension_webp=True)
print("EXPORT OK", out, os.path.getsize(out) // 1024, "KB", round(time.time() - t0, 1), "s", flush=True)
