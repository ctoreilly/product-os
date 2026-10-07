#!/usr/bin/env python3
"""Write the customer account names the customer-data guard checks against.

The guard in .githooks/pre-commit refuses a commit that puts a customer
account next to a deal amount, among other checks, and it needs a list of
account names to do that. This builds that list and writes one name per line
to $POS_DATA/crm/account-names.txt. The list is customer data, so it lives in
your local store and never in the repo.

Sources, combine as many as you like in one run:
- --csv FILE: a CSV exported from any CRM. --column names the account-name
  column; without it the script tries common headers such as "Account Name".
- --from-sf: every account with an opportunity, pulled with your own
  signed-in Salesforce CLI (`sf`), if you use Salesforce.

Usage:
  python3 System/setup/build-account-names.py --csv accounts.csv --column "Account Name"
  python3 System/setup/build-account-names.py --from-sf [--target-org ALIAS]
  add --merge to keep the names already in the file

Re-run it now and then to pick up new accounts. Delete the CSV export
afterwards, or keep it inside $POS_DATA/crm/.
"""
import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

GUESS_COLUMNS = ('account name', 'account', 'company name', 'company', 'organization',
                 'organisation', 'customer name', 'customer', 'name')
SF_QUERY = "SELECT Name FROM Account WHERE Id IN (SELECT AccountId FROM Opportunity)"


def data_store():
    env = os.environ.get('POS_DATA')
    if env:
        return Path(os.path.expanduser(env))
    config = Path(__file__).resolve().parents[2] / 'pos.config.json'
    try:
        configured = json.loads(config.read_text(encoding='utf-8')).get('data_store')
    except (OSError, ValueError, AttributeError):
        configured = None
    if isinstance(configured, str) and configured.strip():
        return Path(os.path.expanduser(configured.strip()))
    return Path(os.path.expanduser('~/POS-Data'))


def from_csv(path, column):
    try:
        f = open(path, newline='', encoding='utf-8-sig')
    except OSError as e:
        sys.exit('Cannot read %s: %s' % (path, e))
    with f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        if column:
            match = [h for h in headers if h.strip().lower() == column.strip().lower()]
            if not match:
                sys.exit('No column "%s" in %s. Columns: %s' % (column, path, ', '.join(headers)))
        else:
            lowered = {h.strip().lower(): h for h in headers}
            match = [lowered[c] for c in GUESS_COLUMNS if c in lowered][:1]
            if not match:
                sys.exit('Could not tell which column holds the account name in %s. '
                         'Pass --column. Columns: %s' % (path, ', '.join(headers)))
        col = match[0]
        names = {(row.get(col) or '').strip() for row in reader}
    names.discard('')
    print('Read %d names from %s (column "%s")' % (len(names), path, col))
    return names


def from_salesforce(target_org):
    if not shutil.which('sf'):
        sys.exit('The Salesforce CLI (sf) is not installed. Install it, or use --csv with a CRM export.')
    cmd = ['sf', 'data', 'query', '--query', SF_QUERY, '--json']
    if target_org:
        cmd += ['--target-org', target_org]
    out = subprocess.run(cmd, capture_output=True, text=True, check=False)
    try:
        records = json.loads(out.stdout)['result']['records']
    except (ValueError, KeyError, TypeError):
        sys.exit('Salesforce query failed. Sign in with: sf org login web --set-default, '
                 'or pass --target-org <alias>.\n' + (out.stdout or out.stderr)[-500:])
    names = {r['Name'].strip() for r in records if r.get('Name')}
    print('Read %d names from Salesforce' % len(names))
    return names


def main():
    ap = argparse.ArgumentParser(description='Build $POS_DATA/crm/account-names.txt for the customer-data guard.')
    ap.add_argument('--csv', action='append', default=[], metavar='FILE',
                    help='CRM export CSV; repeat for several files')
    ap.add_argument('--column', help='header of the account-name column in the CSV')
    ap.add_argument('--from-sf', action='store_true', help='also pull account names with the Salesforce CLI')
    ap.add_argument('--target-org', help='sf org alias; defaults to your default org')
    ap.add_argument('--merge', action='store_true', help='keep the names already in the file')
    args = ap.parse_args()
    if not args.csv and not args.from_sf:
        ap.error('give at least one source: --csv FILE or --from-sf')

    dest = data_store() / 'crm' / 'account-names.txt'
    names = set()
    if args.merge and dest.is_file():
        names.update(l.strip() for l in dest.read_text(encoding='utf-8').splitlines() if l.strip())
    for path in args.csv:
        names |= from_csv(path, args.column)
    if args.from_sf:
        names |= from_salesforce(args.target_org)

    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text('\n'.join(sorted(names, key=str.lower)) + '\n', encoding='utf-8')
    try:
        os.chmod(dest, 0o600)
    except OSError:
        pass
    print('Wrote %d account names to %s' % (len(names), dest))


if __name__ == '__main__':
    main()
