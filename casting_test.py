from cast import cast_all_rays
from data import Sphere, Point, Color, Finish, Light

def main():
    eye = Point(0.0, 0.0, -14.0)
    ambient_light = Color(1.0, 1.0, 1.0)
    point_light = Light(Point(-100.0, 100.0, -100.0), Color(1.5, 1.5, 1.5))
    s1_finish = Finish(0.2, 0.4, 0.5, 0.05)
    s1 = Sphere(Point(1.0, 1.0, 0.0), 2.0, Color(0.0, 0.0, 1.0), s1_finish)
    s2_finish = Finish(0.4, 0.4, 0.5, 0.05)
    s2 = Sphere(Point(0.5, 1.5, -3.0), 0.5, Color(1.0, 0.0, 0.0), s2_finish)
    sphere_list = [s1, s2]
    print("P3")
    print("512 384")
    print("255")
    cast_all_rays(-10, 10, -7.5, 7.5, 512, 384, eye, sphere_list, ambient_light, point_light)

if __name__ == "__main__":
    main()