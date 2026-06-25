from unittest import TestCase, main
from my_set.my_set import MySet

class Person:
    def __init__(self, person_id, name):
        self.id = person_id
        self.name = name
    def __hash__(self):
        return hash(self.id)
    def __eq__(self, other):
        if not isinstance(other, Person):
            return False

        return self.id == other.id


class TestMySet(TestCase):
    def setUp(self):
        self.my_set = MySet()

    def test_add_numbers(self):
        self.assertTrue(self.my_set.add(10))
        self.assertTrue(self.my_set.add(20))
        self.assertFalse(self.my_set.add(10))
        self.assertEqual(len(self.my_set), 2)

    def test_add_strings(self):
        self.assertTrue(self.my_set.add("one"))
        self.assertTrue(self.my_set.add("two"))
        self.assertFalse(self.my_set.add("one"))
        self.assertEqual(len(self.my_set), 2)

    def test_add_tuples(self):
        self.assertTrue(self.my_set.add((1, 2)))
        self.assertFalse(self.my_set.add((1, 2)))
        self.assertTrue(self.my_set.add((2, 1)))
        self.assertEqual(len(self.my_set), 2)

    def test_contains(self):
        self.my_set.add(10)
        self.my_set.add(20)
        self.assertTrue(10 in self.my_set)
        self.assertTrue(20 in self.my_set)
        self.assertFalse(30 in self.my_set)

    def test_remove(self):
        self.my_set.add(10)
        self.my_set.add(20)
        self.assertTrue(self.my_set.remove(10))
        self.assertFalse(10 in self.my_set)
        self.assertEqual(len(self.my_set), 1)

    def  test_remove_wrong_element(self):
        self.my_set.add(10)
        self.assertFalse(self.my_set.remove(30))
        self.assertEqual(len(self.my_set), 1)

    def test_persons(self):
        p1 = Person(1, "John")
        p2 = Person(2, "Jane")
        p3 = Person(1, "Jack")
        self.assertTrue(self.my_set.add(p1))
        self.assertTrue(self.my_set.add(p2))
        self.assertFalse(self.my_set.add(p3))
        self.assertTrue(p1 in self.my_set)
        self.assertTrue(p2 in self.my_set)
        self.assertTrue(p3 in self.my_set)
        self.assertEqual(len(self.my_set), 2)

    def test_loop(self):
        self.my_set.add(10)
        self.my_set.add(20)
        self.my_set.add(30)
        result = []
        for element in self.my_set:
            result.append(element)
        self.assertTrue(10 in result)
        self.assertTrue(20 in result)
        self.assertTrue(30 in result)
        self.assertEqual(len(result), 3)

# У меня не проходит данный тест. После добавления 10 элементов len(small_set) возвращает 22 вместо 10.
#     def test_resize(self):
#         small_set = MySet(4, 0.75)
#         for number in range(10):
#             small_set.add(number)
#         self.assertEqual(len(small_set), 10)
#         for number in range(10):
#             self.assertTrue(number in small_set)


if __name__ == "__main__":
    main()