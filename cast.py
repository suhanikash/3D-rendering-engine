import math
from data import Point, Vector, Ray, Color, Light
from collisions import find_intersection_points, sphere_normal_at_point


def distance(pt1, pt2):
   return math.sqrt((pt1.x - pt2.x)**2 + (pt1.y - pt2.y)**2 + (pt1.z - pt2.z)**2)
def scale_color(value):
   return int(min(value * 255, 255))

def cast_ray(ray, sphere_list, ambient_color, light, eye_pt):
   closest_distance = float("inf")
   closest_sphere = None
   hit_pt = None
   for sphere, pt in find_intersection_points(sphere_list, ray):
      dist = distance(ray.pt, pt)
      if dist < closest_distance:
           closest_distance = dist
           closest_sphere = sphere
           hit_pt = pt
   if closest_sphere is None:
      return Color(1.0, 1.0, 1.0)
   res_r = closest_sphere.color.r * closest_sphere.finish.ambient * ambient_color.r
   res_g = closest_sphere.color.g * closest_sphere.finish.ambient * ambient_color.g
   res_b = closest_sphere.color.b * closest_sphere.finish.ambient * ambient_color.b
   norm = sphere_normal_at_point(closest_sphere, hit_pt)
   p_epsilon = Point(hit_pt.x + norm.x * 0.01, hit_pt.y +norm.y * 0.01, hit_pt.z + norm.z * 0.01)
   l_vec = Vector(light.pt.x - p_epsilon.x, light.pt.y - p_epsilon.y, light.pt.z - p_epsilon.z)
   dist_to_light = math.sqrt(l_vec.x ** 2 + l_vec.y ** 2 + l_vec.z ** 2)
   l_dir = Vector(l_vec.x / dist_to_light, l_vec.y / dist_to_light, l_vec.z / dist_to_light)
   dot_n_ldir = norm.x * l_dir.x + norm.y * l_dir.y + norm.z * l_dir.z
   if dot_n_ldir > 0:
      shadow_ray = Ray(p_epsilon, l_dir)
      blocked = False
      for s, pt in find_intersection_points(sphere_list, shadow_ray):
         if distance(p_epsilon, pt) < dist_to_light:
            blocked = True
            break
      if not blocked:
         diff_factor = dot_n_ldir * closest_sphere.finish.diffuse
         res_r += light.color.r * closest_sphere.color.r * diff_factor
         res_g += light.color.g * closest_sphere.color.g * diff_factor
         res_b += light.color.b * closest_sphere.color.b * diff_factor

         refl = Vector(l_dir.x - (2 * dot_n_ldir) * norm.x,
                          l_dir.y - (2 * dot_n_ldir) * norm.y,
                          l_dir.z - (2 * dot_n_ldir) * norm.z)
         v_vec = Vector(p_epsilon.x - eye_pt.x, p_epsilon.y - eye_pt.y, p_epsilon.z - eye_pt.z)
         v_mag = math.sqrt(v_vec.x ** 2 + v_vec.y ** 2 + v_vec.z ** 2)
         v_dir = Vector(v_vec.x / v_mag, v_vec.y / v_mag, v_vec.z / v_mag)
         spec_intensity = refl.x * v_dir.x + refl.y * v_dir.y + refl.z * v_dir.z
         if spec_intensity > 0.0:
            spec_factor = closest_sphere.finish.specular * (spec_intensity ** (1 / closest_sphere.finish.roughness))
            res_r += light.color.r * spec_factor
            res_g += light.color.g * spec_factor
            res_b += light.color.b * spec_factor
   return Color(res_r, res_g, res_b)

def cast_all_rays(min_x, max_x, min_y, max_y, width, height, eye_pt, sphere_list, ambient_color, light):
   step_x = (max_x - min_x) / width
   step_y = (max_y - min_y) / height
   for y in range(height):
      current_y = max_y - (y * step_y)
      for x in range(width):
         current_x = min_x + x * step_x
         pt = Point(current_x, current_y, 0)
         direction = Vector(pt.x - eye_pt.x, pt.y - eye_pt.y, pt.z - eye_pt.z)
         ray = Ray(eye_pt, direction)
         color = cast_ray(ray, sphere_list, ambient_color, light, eye_pt)

         r = scale_color(color.r)
         g = scale_color(color.g)
         b = scale_color(color.b)

         print(f"{r} {g} {b}")
