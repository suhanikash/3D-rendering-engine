# High-Fidelity 3D Ray-Casting Engine (Python)

A modular rendering system developed at Cal Poly SLO (CPE 101) to simulate the physics of light transport and geometric intersection. This project implements a custom linear algebra foundation to calculate ray-sphere intersections, recursive shading logic, and shadow occlusion.

## 📐 Computational Architecture
This engine is built on a strictly object-oriented framework designed to handle high-precision 3D coordinate transformations.

### 1. Vector Optics & Geometry
* **Coordinate Systems:** Custom implementation of 3D `Point` and `Vector` classes to manage spatial data without external dependencies.
* **Collision Detection:** Utilizes the quadratic formula to solve for precise intersection points between light rays and spherical volumes.
* **Normal Mapping:** Dynamically calculates surface normals at intersection points to determine light reflection vectors.

### 2. Multi-Stage Shading Pipeline
The engine employs a sophisticated lighting model to achieve realistic surface rendering:
* **Ambient Occlusion:** Simulates base-level environmental light saturation.
* **Lambertian Diffuse Shading:** Calculates light intensity based on the dot product of the surface normal and the light source direction.
* **Phong Specular Highlighting:** Models the reflection of light sources toward the eye point, accounting for surface roughness and specular coefficients.
* **Shadow Mapping:** Implements secondary ray-casting to detect occlusions and calculate shadow regions relative to point-light sources.

## System Components
* `data.py`: Defines the core primitives and data structures (Point, Vector, Ray, Sphere).
* `collisions.py`: Contains the geometric algorithms and mathematical kernels for intersection testing.
* `cast.py`: The primary rendering pipeline that manages the ray-tracing loop and color-scaling logic.
* `tests.py`: A comprehensive unit testing suite ensuring mathematical integrity and edge-case handling.

## 🚀 Execution
The engine generates raw image data in the **Netpbm (PPM)** format by casting rays through a virtual viewport.

```bash
python casting_test.py > output.ppm
