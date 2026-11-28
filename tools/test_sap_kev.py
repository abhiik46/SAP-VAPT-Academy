# SPDX-License-Identifier: MIT
import unittest
from sap_kev import select_sap


class CatalogTests(unittest.TestCase):
    def test_filter_and_sort(self):
        rows = select_sap({'vulnerabilities': [
            {'vendorProject': 'SAP', 'cveID': 'CVE-TEST-1', 'dateAdded': '2025-01-01'},
            {'vendorProject': 'Other', 'cveID': 'CVE-TEST-2'},
            {'vendorProject': ' sap ', 'cveID': 'CVE-TEST-3', 'dateAdded': '2026-01-01'},
        ]})
        self.assertEqual([r['cveID'] for r in rows], ['CVE-TEST-3', 'CVE-TEST-1'])

    def test_empty(self):
        self.assertEqual(select_sap({'vulnerabilities': []}), [])

    def test_invalid_catalog(self):
        with self.assertRaises(ValueError):
            select_sap({})

    def test_missing_cve(self):
        with self.assertRaises(ValueError):
            select_sap({'vulnerabilities': [{'vendorProject': 'SAP'}]})

    def test_invalid_entry(self):
        with self.assertRaises(ValueError):
            select_sap({'vulnerabilities': [None]})


if __name__ == '__main__':
    unittest.main()
