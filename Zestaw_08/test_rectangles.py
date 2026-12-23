# Zad 8.1
import pytest
from points import Point
from rectangles import Rectangle

def test_init():
    r = Rectangle(0, 0, 4, 2)
    assert r.pt1 == Point(0, 0)
    assert r.pt2 == Point(4, 2)
    with pytest.raises(ValueError):
        Rectangle(4, 0, 2, 2)
    with pytest.raises(ValueError):
        Rectangle(0, 5, 2, 2)
    with pytest.raises(ValueError):
        Rectangle(2, 0, 2, 4)
    with pytest.raises(ValueError):
        Rectangle(0, 3, 4, 3)

def test_from_points():
    p1 = Point(0, 0)
    p2 = Point(4, 2)
    assert Rectangle.from_points((p1, p2)) == Rectangle(0, 0, 4, 2)
    assert Rectangle.from_points([Point(1, 1), Point(3, 5)]) == Rectangle(1, 1, 3, 5)
    with pytest.raises(ValueError):
        Rectangle.from_points((p2, p1))
    with pytest.raises(ValueError):
        Rectangle.from_points((p1,))

def test_str():
    assert str(Rectangle(0, 0, 4, 2)) == "[(0, 0), (4, 2)]"
    assert str(Rectangle(1, 1, 3, 5)) == "[(1, 1), (3, 5)]"

def test_repr():
    assert repr(Rectangle(0, 0, 4, 2)) == "Rectangle(0, 0, 4, 2)"
    assert repr(Rectangle(1, 1, 3, 5)) == "Rectangle(1, 1, 3, 5)"

def test_eq():
    r1 = Rectangle(0, 0, 4, 2)
    r2 = Rectangle(1, 1, 3, 5)
    assert r1 == Rectangle(0, 0, 4, 2)
    assert not (r1 == r2)

def test_ne():
    r1 = Rectangle(0, 0, 4, 2)
    r2 = Rectangle(1, 1, 3, 5)
    assert r1 != r2
    assert not (r1 != Rectangle(0, 0, 4, 2))

def test_center():
    assert Rectangle(0, 0, 4, 2).center == Point(2.0, 1.0)
    assert Rectangle(1, 1, 3, 5).center == Point(2.0, 3.0)

def test_area():
    assert Rectangle(0, 0, 4, 2).area() == 8
    assert Rectangle(1, 1, 3, 5).area() == 8

def test_move():
    r1 = Rectangle(0, 0, 4, 2)
    r1.move(2, 3)
    assert r1 == Rectangle(2, 3, 6, 5)
    r2 = Rectangle(1, 1, 3, 5)
    r2.move(-1, -1)
    assert r2 == Rectangle(0, 0, 2, 4)

def test_intersection():
    r1 = Rectangle(0, 0, 4, 2)
    r2 = Rectangle(1, 1, 3, 5)
    r3 = Rectangle(5, 5, 7, 8)
    assert r1.intersection(r2) == Rectangle(1, 1, 3, 2)
    assert r1.intersection(Rectangle(1, 0, 2, 1)) == Rectangle(1, 0, 2, 1)
    with pytest.raises(ValueError):
        r1.intersection(r3)
    with pytest.raises(ValueError):
        r1.intersection(Rectangle(4, 0, 6, 2))

def test_cover():
    r1 = Rectangle(0, 0, 4, 2)
    r2 = Rectangle(1, 1, 3, 5)
    r3 = Rectangle(5, 5, 7, 8)
    assert r1.cover(r2) == Rectangle(0, 0, 4, 5)
    assert r1.cover(r3) == Rectangle(0, 0, 7, 8)

def test_make4():
    r1 = Rectangle(0, 0, 4, 2)
    wynik = (
        Rectangle(0, 0, 2.0, 1.0),
        Rectangle(2.0, 0, 4, 1.0),
        Rectangle(0, 1.0, 2.0, 2),
        Rectangle(2.0, 1.0, 4, 2)
    )
    assert r1.make4() == wynik

def test_coordinates():
    r = Rectangle(1, 2, 5, 8)
    assert r.left == 1
    assert r.bottom == 2
    assert r.right == 5
    assert r.top == 8
    assert r.width == 4
    assert r.height == 6

def test_corners():
    r = Rectangle(1, 2, 5, 8)
    assert r.bottomleft == Point(1, 2)
    assert r.topleft == Point(1, 8)
    assert r.bottomright == Point(5, 2)
    assert r.topright == Point(5, 8)

def test_readonly():
    r = Rectangle(0, 0, 4, 2)
    with pytest.raises(AttributeError):
        r.top = 10
    with pytest.raises(AttributeError):
        r.width = 10
    with pytest.raises(AttributeError):
        r.topleft = Point(0, 10)
    with pytest.raises(AttributeError):
        r.center = Point(1, 1)
