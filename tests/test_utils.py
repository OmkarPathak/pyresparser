import unittest

from pyresparser.utils import extract_mobile_number


class ExtractMobileNumberTests(unittest.TestCase):
    def test_extracts_all_digits_from_international_number_with_country_code(self):
        number = extract_mobile_number("Contact: +91 98765 43210")
        self.assertEqual(number, "919876543210")

    def test_extracts_international_number_with_parentheses_and_hyphens(self):
        number = extract_mobile_number("Phone: +44 (20) 7946-0958")
        self.assertEqual(number, "442079460958")

    def test_keeps_existing_domestic_number_behavior(self):
        number = extract_mobile_number("Phone: 415-555-2671")
        self.assertEqual(number, "415-555-2671")

    def test_custom_regex_still_takes_precedence(self):
        number = extract_mobile_number("Phone: +91 98765 43210", custom_regex=r"\+91\s\d{5}")
        self.assertEqual(number, "+91 98765")


if __name__ == "__main__":
    unittest.main()
