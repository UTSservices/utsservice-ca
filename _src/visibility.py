"""Summarize saved Search Console Pages CSV and manual AI observations locally."""
import csv
import sys
from collections import Counter
from urllib.parse import urlsplit

def report(search, observations):
    pages = Counter()
    for row in csv.DictReader(search):
        path = urlsplit(row['Top pages']).path
        group = path.strip('/').split('/')[0] or 'home'
        for metric in ['Clicks', 'Impressions']:
            pages[group, metric] += int(row[metric].replace(',', ''))
    for group in sorted({key for key, metric in pages}):
        clicks, impressions = pages[group, 'Clicks'], pages[group, 'Impressions']
        ctr = f'{clicks/impressions:.2%}' if impressions else 'n/a'
        print(f'{group}: {clicks} clicks / {impressions} impressions, CTR {ctr}')
    counts = Counter()
    for row in csv.DictReader(observations):
        platform = row['platform']
        cited = urlsplit(row['citation_url']).hostname in ('utsservice.ca', 'www.utsservice.ca')
        counts[platform, 'checks'] += 1
        counts[platform, 'citations'] += cited
        counts[platform, 'mentions'] += row['mentioned'].strip().lower() == 'yes'
    for platform in sorted({key for key, metric in counts}):
        print(f"{platform}: {counts[platform,'checks']} checks, "
              f"{counts[platform,'mentions']} mentions, {counts[platform,'citations']} UTS citations")

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig') as search, open(sys.argv[2], encoding='utf-8-sig') as ai:
        report(search, ai)
