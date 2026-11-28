# SPDX-License-Identifier: MIT
"""Generate an SAP-only review queue from a locally supplied CISA KEV JSON export."""
import argparse
import csv
import json
import sys


def select_sap(catalog):
    if not isinstance(catalog, dict) or not isinstance(catalog.get('vulnerabilities'), list):
        raise ValueError('Expected a KEV JSON object containing a vulnerabilities list')
    rows = []
    for entry in catalog['vulnerabilities']:
        if not isinstance(entry, dict):
            raise ValueError('Expected object entries')
        if str(entry.get('vendorProject', '')).strip().casefold() != 'sap':
            continue
        if not entry.get('cveID'):
            raise ValueError('SAP entry missing cveID')
        rows.append({k: entry.get(k, '') for k in ('cveID', 'vendorProject', 'product', 'dateAdded', 'dueDate', 'knownRansomwareCampaignUse')})
    return sorted(rows, key=lambda x: (x['dateAdded'], x['cveID']), reverse=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('catalog', help='Path to downloaded CISA KEV JSON')
    args = parser.parse_args()
    with open(args.catalog, encoding='utf-8') as source:
        rows = select_sap(json.load(source))
    writer = csv.DictWriter(sys.stdout, fieldnames=['cveID', 'vendorProject', 'product', 'dateAdded', 'dueDate', 'knownRansomwareCampaignUse'], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)


if __name__ == '__main__':
    main()
