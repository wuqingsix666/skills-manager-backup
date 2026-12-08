import hashlib
import unittest

from compare_csv_records import CsvError, MAX_BYTES, compare_records

EXPECTED = b"order_id,amount,status\nSYN-001,19.00,paid\nSYN-002,59.00,pending\n"


def compare(actual, numeric=True):
    return compare_records(EXPECTED, actual, "order_id", ["amount"] if numeric else [])


class CsvTests(unittest.TestCase):
    def test_matching_rows_allow_reordering_and_exact_numeric_notation(self):
        actual = b"status,amount,order_id\npending,59.000,SYN-002\npaid,19,SYN-001\n"
        self.assertTrue(compare(actual)["matches"])

    def test_wrong_amount_and_status_are_observed_despite_success_receipt(self):
        synthetic_receipt = {"exit_code": 0}
        actual = b"order_id,amount,status\nSYN-001,19.00,paid\nSYN-002,5900.00,paid\n"
        self.assertEqual(synthetic_receipt["exit_code"], 0)
        result = compare(actual)
        self.assertFalse(result["matches"])
        self.assertEqual(result["differences"], [{"key": "SYN-002", "fields": ["amount", "status"]}])

    def test_fresh_output_digest_changes_after_mutation(self):
        old = compare(EXPECTED)
        changed = EXPECTED.replace(b"59.00", b"59.01")
        new = compare(changed)
        self.assertNotEqual(old["actual_sha256"], new["actual_sha256"])
        self.assertEqual(new["actual_sha256"], hashlib.sha256(changed).hexdigest())
        self.assertFalse(new["matches"])

    def test_decimal_retains_difference_lost_by_float_rounding(self):
        actual = EXPECTED.replace(b"59.00", b"59.00000000000000000001")
        self.assertFalse(compare(actual)["matches"])

    def test_without_numeric_contract_format_difference_is_visible(self):
        actual = EXPECTED.replace(b"59.00", b"59")
        self.assertFalse(compare(actual, numeric=False)["matches"])

    def test_missing_and_unexpected_rows_are_distinct(self):
        actual = b"order_id,amount,status\nSYN-001,19.00,paid\nSYN-003,99.00,paid\n"
        result = compare(actual)
        self.assertEqual(result["missing_keys"], ["SYN-002"])
        self.assertEqual(result["unexpected_keys"], ["SYN-003"])

    def test_extra_column_fails_content_contract(self):
        actual = b"order_id,amount,status,extra\nSYN-001,19.00,paid,x\nSYN-002,59.00,pending,y\n"
        result = compare(actual)
        self.assertFalse(result["matches"])
        self.assertEqual(result["unexpected_columns"], ["extra"])

    def test_duplicate_or_empty_identity_rejected(self):
        actuals = [EXPECTED + b"SYN-001,19.00,paid\n", EXPECTED + b",0,pending\n"]
        for actual in actuals:
            with self.subTest(actual=actual), self.assertRaises(CsvError):
                compare(actual)

    def test_missing_required_column_rejected(self):
        for actual in (b"amount,status\n19.00,paid\n", b"order_id,status\nSYN-001,paid\n"):
            with self.subTest(actual=actual), self.assertRaises(CsvError):
                compare(actual)

    def test_invalid_empty_or_nonfinite_numbers_rejected(self):
        for value in (b"oops", b"", b"NaN", b"Infinity", b"-Infinity"):
            with self.subTest(value=value), self.assertRaises(CsvError):
                compare(EXPECTED.replace(b"59.00", value))

    def test_bad_headers_and_ragged_rows_rejected(self):
        for actual in (b"", b"order_id,amount,amount\nSYN-001,1,1\n", EXPECTED + b"SYN-003,2\n", EXPECTED + b"SYN-003,2,paid,extra\n"):
            with self.subTest(actual=actual), self.assertRaises(CsvError):
                compare(actual)

    def test_bom_and_csv_quoting_supported(self):
        actual = b'\xef\xbb\xbforder_id,amount,status\n"SYN-001","19.00","paid"\n"SYN-002","59","pending"\n'
        self.assertTrue(compare(actual)["matches"])

    def test_invalid_encoding_and_size_rejected(self):
        for actual in (b"\xff\xff", b"x" * (MAX_BYTES + 1)):
            with self.subTest(size=len(actual)), self.assertRaises(CsvError):
                compare(actual)

    def test_numeric_key_and_duplicate_numeric_contract_rejected(self):
        for numeric_fields in (["order_id"], ["amount", "amount"]):
            with self.subTest(numeric_fields=numeric_fields), self.assertRaises(CsvError):
                compare_records(EXPECTED, EXPECTED, "order_id", numeric_fields)


if __name__ == "__main__":
    unittest.main()
