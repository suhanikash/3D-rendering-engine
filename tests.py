import unittest
from data import Sphere, Point, Vector, Ray, Color, Finish, Light
from cast import cast_ray

class TestCastRay(unittest.TestCase):
    def test_cast_ray_hit_closest(self):
        eye = Point(0.0, 0.0, -14.0)
        ray = Ray(eye, Vector(0.0, 0.0, 1.0))
        ambient_light = Color(1.0, 1.0, 1.0)
        point_light = Light(Point(0.0, 0.0, -20.0), Color(1.5, 1.5, 1.5))
        s1_finish = Finish(0.2, 0.4, 0.5, 0.05)
        s1 = Sphere(Point(0.0, 0.0, 0.0), 2.0, Color(0.0, 0.0, 1.0), s1_finish)
        s2_finish = Finish(0.4, 0.4, 0.5, 0.05)
        s2 = Sphere(Point(0.0, 0.0, 10.0), 1.0, Color(1.0, 0.0, 0.0), s2_finish)
        sphere_list = [s1, s2]
        result_color = cast_ray(ray, sphere_list, ambient_light, point_light, eye)
        self.assertNotEqual(result_color.r, 1.0)
        self.assertAlmostEqual(result_color.r, 0.75)
        self.assertAlmostEqual(result_color.g, 0.75)

    def test_cast_ray_miss(self):
        eye = Point(0.0, 0.0, -14.0)
        ray = Ray(eye, Vector(0.0, 1.0, 0.0))
        sphere_list = []
        ambient_light = Color(1.0, 1.0, 1.0)
        point_light = Light(Point(-100, 100, -100), Color(1.5, 1.5, 1.5))
        result = cast_ray(ray, sphere_list, ambient_light, point_light, eye)
        self.assertEqual(result.r, 1.0)
        self.assertEqual(result.g, 1.0)
        self.assertEqual(result.b, 1.0)

    def test_cast_ray_shadow(self):
        eye = Point(0.0, 0.0, -14.0)
        ray = Ray(eye, Vector(0.0, 0.0, 1.0))
        ambient_light = Color(1.0, 1.0, 1.0)
        point_light = Light(Point(0.0, 0.0, 10.0), Color(1.0, 1.0, 1.0))
        s1 = Sphere(Point(0.0, 0.0, 0.0), 1.0, Color(1, 1, 1), Finish(0.2, 0.4, 0.5, 0.05))
        result = cast_ray(ray, [s1], ambient_light, point_light, eye)
        self.assertAlmostEqual(result.r, 0.2)
if __name__ == '__main__':
    unittest.main()