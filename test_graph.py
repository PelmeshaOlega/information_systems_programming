from lab3 import inheritance_or_aggregation, check_for_dependencies
import unittest

class TestGraph(unittest.TestCase):
    def test_inheritance(self):
        self.assertEqual(inheritance_or_aggregation(["A --> B", "C --> B", "B --> D", "D o-> B"], "B", "-->"),
                         ["A", "C"])

    def test_aggregation(self):
        self.assertEqual(inheritance_or_aggregation(["A --> B", "C --> B", "B --> D", "D o-> B"], "B", "o->"),
                         ["D"])

    def test_mode_input_wrong(self):
        self.assertEqual(inheritance_or_aggregation(["A --> B", "C --> B", "B --> D", "D o-> B"], "B", "ihkf->"),
                         [])

    def test_line_wrong_1(self):
        self.assertEqual(inheritance_or_aggregation(["C --> aBda234"], "B", "-->"),
                         [])

    def test_line_wrong_2(self):
        self.assertEqual(inheritance_or_aggregation(["C --> Biu92r2"], "B", "-->"), ["C"])

    def test_line_wrong_3(self):
        self.assertEqual(inheritance_or_aggregation(["iu92r2C --> B"], "B", "-->"), [])

    def test_line_wrong_4(self):
        self.assertEqual(inheritance_or_aggregation([" --> B"], "B", "-->"), ["INPUT_ERROR"])


    def test_result_1(self):
        self.assertEqual(check_for_dependencies(["A --> B", "C --> B", "B --> D", "D o-> B"],"B"), ['B', ['A', 'C'], ['D']])

    def test_result_2(self):
        self.assertEqual(check_for_dependencies(["A --> C", "C --> D", "B --> D", "G o-> C"],"B"), ['B', [],[]])

    def test_result_input_wrong_1(self):
        self.assertEqual(check_for_dependencies(["--> C", "C --> D", "B --> D", "o-> C"],"C"), ['C', ["INPUT_ERROR"],["INPUT_ERROR"]])

    def test_result_input_wrong_2(self):
        self.assertEqual(check_for_dependencies(["A --> C", "C --> D", "B --> D", "F o-> C"],"1"), ['1', [],[]])
'''
Название паттерна при котором тесты пишутся параллельно основной программе или заранее

'''