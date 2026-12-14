import unittest
from app import validate_payload


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.valid = {
            "age": "17",
            "studytime": "2",
            "failures": "0",
            "absences": "4",
            "famsup": "yes",
            "internet": "no",
        }

    def test_valid_values_are_normalized(self):
        values = validate_payload(self.valid)
        self.assertEqual(values["age"], 17)
        self.assertEqual(values["studytime"], 2)
        self.assertEqual(values["famsup"], "yes")

    def test_missing_value_is_rejected(self):
        payload = dict(self.valid)
        payload["age"] = ""
        with self.assertRaisesRegex(ValueError, "required"):
            validate_payload(payload)

    def test_out_of_range_value_is_rejected(self):
        payload = dict(self.valid)
        payload["absences"] = "94"
        with self.assertRaisesRegex(ValueError, "between 0 and 93"):
            validate_payload(payload)

    def test_non_integer_is_rejected(self):
        payload = dict(self.valid)
        payload["age"] = "17.5"
        with self.assertRaisesRegex(ValueError, "whole number"):
            validate_payload(payload)

    def test_invalid_category_is_rejected(self):
        payload = dict(self.valid)
        payload["internet"] = "sometimes"
        with self.assertRaisesRegex(ValueError, "Yes or No"):
            validate_payload(payload)


if __name__ == "__main__":
    unittest.main()
