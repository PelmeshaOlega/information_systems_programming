import unittest

from io import StringIO
from unittest.mock import patch
from task26 import Request, RequestList, read_file

class TestRequestList(unittest.TestCase):

    def test_read_line(self):

        request = Request.read_line("01:01:01 101 20000")

        self.assertIsInstance(request, Request)

        self.assertEqual(request.time, "01:01:01")
        self.assertEqual(request.client_id, 101)
        self.assertEqual(request.volume, 20000)


    def test_read_file(self):

        virtual_file = StringIO()

        virtual_file.write("2 140000\n")
        virtual_file.write("01:01:01 101 20000\n")
        virtual_file.write("03:03:03 202 110000\n")

        virtual_file.seek(0)

        with patch("builtins.open", return_value=virtual_file):

            request_list = read_file("test_input.txt")

        self.assertIsInstance(request_list, RequestList)
        self.assertEqual(request_list.capacity, 140000)
        self.assertEqual(len(request_list.requests), 2)

        first = request_list.requests[0]
        second = request_list.requests[1]

        self.assertIsInstance(first, Request)
        self.assertIsInstance(second, Request)

        self.assertEqual(first.time, "01:01:01")
        self.assertEqual(first.client_id, 101)
        self.assertEqual(first.volume, 20000)

        self.assertEqual(second.time, "03:03:03")
        self.assertEqual(second.client_id, 202)
        self.assertEqual(second.volume, 110000)

        self.assertIsNot(first, second)


    def test_solve(self):

        request_list = RequestList(140000)

        lines = [
            "01:01:01 101 20000",
            "03:03:03 202 110000",
            "05:05:05 101 90000",
            "07:07:07 303 62000",
            "10:10:10 101 48000",
            "15:15:15 202 12000",
            "21:21:21 303 120000",
            "23:23:23 404 134000"
        ]

        for line in lines:

            request = Request.read_line(line)

            request_list.add_request(request)

        self.assertEqual(request_list.solve(), (303, 220000))

        self.assertEqual(
            request_list.backups,
            [
                ("05:05:05", 130000),
                ("07:07:07", 90000),
                ("21:21:21", 122000),
                ("23:23:23", 120000)
            ]
        )