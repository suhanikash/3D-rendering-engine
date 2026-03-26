import math
from data import Ray, Point, Sphere, Vector

def sphere_intersection_point(ray, sphere):
    x = ray.pt.x - sphere.center.x
    y = ray.pt.y - sphere.center.y
    z = ray.pt.z - sphere.center.z

    a = (ray.dir.x ** 2 + ray.dir.y ** 2 + ray.dir.z ** 2)
    b = 2.0 * (x * ray.dir.x + y * ray.dir.y + z * ray.dir.z)
    c = (x ** 2 + y ** 2 + z ** 2) - (sphere.radius ** 2)

    discriminant = (b ** 2) - (4 * a * c)

    if discriminant < 0:
        return None  # Ray misses the sphere

    t1 = (-b - math.sqrt(discriminant)) / (2 * a)
    t2 = (-b + math.sqrt(discriminant)) / (2 * a)

    t_val = None
    if t1 >= 0 and t2 >= 0:
        t_val = min(t1, t2)
    elif t1 >= 0:
        t_val = t1
    elif t2 >= 0:
        t_val = t2

    if t_val is not None:
        return Point(
            ray.pt.x + t_val * ray.dir.x,
            ray.pt.y + t_val * ray.dir.y,
            ray.pt.z + t_val * ray.dir.z
        )

    return None


def find_intersection_points(sphere_list, ray):
    result = []

    for sphere in sphere_list:
        hit_point = sphere_intersection_point(ray, sphere)

        if hit_point is not None:
            result.append((sphere, hit_point))

    return result


def sphere_normal_at_point(sphere, point):
    nx = point.x - sphere.center.x
    ny = point.y - sphere.center.y
    nz = point.z - sphere.center.z

    mag = math.sqrt(nx ** 2 + ny ** 2 + nz ** 2)

    return Vector(nx / mag, ny / mag, nz / mag)
