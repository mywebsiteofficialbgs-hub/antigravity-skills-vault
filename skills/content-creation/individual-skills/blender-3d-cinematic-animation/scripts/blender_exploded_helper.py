"""Reusable Blender 5.3.0 headless helper module for studio 3D scenes & 2D label projection."""
from __future__ import annotations

import json
import math
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def configure_eevee(
    width: int = 1080,
    height: int = 1920,
    fps: int = 30,
    samples: int = 16,
    transparent: bool = True,
) -> bpy.types.Scene:
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.fps = fps
    scene.render.film_transparent = transparent
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA" if transparent else "RGB"
    if hasattr(scene.eevee, "taa_render_samples"):
        scene.eevee.taa_render_samples = samples
    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        scene.view_settings.view_transform = "Standard"
    scene.view_settings.exposure = 0.0
    return scene


def make_pbr_material(
    name: str,
    base_color: tuple[float, float, float, float] = (0.8, 0.8, 0.8, 1.0),
    metallic: float = 0.0,
    roughness: float = 0.4,
    transmission: float = 0.0,
    ior: float = 1.45,
    coat: float = 0.0,
    emission_color: tuple[float, float, float, float] | None = None,
    emission_strength: float = 0.0,
) -> bpy.types.Material:
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = base_color
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = roughness
        if "IOR" in bsdf.inputs:
            bsdf.inputs["IOR"].default_value = ior
        tw = bsdf.inputs.get("Transmission Weight")
        if tw:
            tw.default_value = transmission
        cw = bsdf.inputs.get("Coat Weight")
        if cw:
            cw.default_value = coat
        if emission_color and "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = emission_color
            bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def add_area_light(
    name: str,
    location: tuple[float, float, float],
    target: tuple[float, float, float] = (0.0, 0.0, 0.0),
    energy: float = 120.0,
    size: float = 3.0,
    color: tuple[float, float, float] = (1.0, 1.0, 1.0),
) -> bpy.types.Object:
    ldata = bpy.data.lights.new(name=name, type="AREA")
    ldata.energy = energy
    ldata.size = size
    ldata.color = color
    lobj = bpy.data.objects.new(name=name, object_data=ldata)
    bpy.context.collection.objects.link(lobj)
    lobj.location = Vector(location)
    direction = Vector(target) - lobj.location
    lobj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return lobj


def setup_studio_lighting(target: tuple[float, float, float] = (0.0, 0.0, 0.0), key_side: str = "left") -> None:
    """Soft directional 3-point studio lighting; matches key side to companion photo."""
    sx = -1.0 if key_side == "left" else 1.0
    add_area_light("KeyLight", (sx * 4.5, -4.0, 5.2), target, energy=260.0, size=3.2, color=(1.0, 0.96, 0.90))
    add_area_light("FillLight", (-sx * 4.8, -3.2, 2.4), target, energy=80.0, size=4.5, color=(0.88, 0.92, 1.0))
    add_area_light("RimLight", (-sx * 1.6, 4.5, 4.2), target, energy=180.0, size=2.4, color=(1.0, 0.94, 0.84))


def add_camera(
    location: tuple[float, float, float],
    target: tuple[float, float, float] = (0.0, 0.0, 0.0),
    lens_mm: float = 55.0,
) -> bpy.types.Object:
    cdata = bpy.data.cameras.new("MainCamera")
    cdata.lens = lens_mm
    cobj = bpy.data.objects.new("MainCamera", cdata)
    bpy.context.collection.objects.link(cobj)
    cobj.location = Vector(location)
    cobj.rotation_euler = (Vector(target) - cobj.location).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = cobj
    return cobj


def set_world_color(rgb: tuple[float, float, float] = (0.05, 0.05, 0.05), strength: float = 0.4) -> None:
    world = bpy.data.worlds.new("StudioWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (*rgb, 1.0)
        bg.inputs["Strength"].default_value = strength


def export_2d_label_anchors(
    scene: bpy.types.Scene,
    cam: bpy.types.Object,
    anchors: dict[str, tuple[bpy.types.Object, tuple[float, float, float]]],
    frame_start: int,
    frame_end: int,
    out_json: str | Path,
) -> None:
    """Project each part's 3D local anchor point into pixel space for every frame."""
    res_x = scene.render.resolution_x
    res_y = scene.render.resolution_y
    out: dict[str, dict[str, list[float]]] = {}
    for f in range(frame_start, frame_end + 1):
        scene.frame_set(f)
        bpy.context.view_layer.update()
        frame_pts: dict[str, list[float]] = {}
        for label, (obj, local_offset) in anchors.items():
            world_pt = obj.matrix_world @ Vector(local_offset)
            co = world_to_camera_view(scene, cam, world_pt)
            px = round(float(co.x) * res_x, 2)
            py = round((1.0 - float(co.y)) * res_y, 2)
            frame_pts[label] = [px, py, round(float(co.z), 4)]
        out[str(f)] = frame_pts
    Path(out_json).write_text(json.dumps(out, indent=2), encoding="utf-8")
