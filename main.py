'Compute speech coverage, silence intervals and longest pause from fictional timestamped speech segments.'
import argparse
import json
import math
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit


def schema(v, keys):
    if not isinstance(v, dict) or set(v) != set(keys):
        raise ValueError('unexpected fields')


def integer(v, low=0, high=10**9):
    if type(v) is not int or not low <= v <= high:
        raise ValueError('integer outside bounds')
    return v


def items(v, limit=10000):
    if not isinstance(v, list) or len(v)>limit:
        raise ValueError('invalid bounded list')
    return v


def label(v):
    if not isinstance(v,str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}',v):
        raise ValueError('invalid identifier')
    return v


def day(v):
    if not isinstance(v,str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}',v):
        raise ValueError('invalid date')
    return date.fromisoformat(v)


def run(p):
    schema(p,['duration_ms','speech_intervals']); end=integer(p['duration_ms'],1); rows=[]
    for row in items(p['speech_intervals']):
        if len(items(row,2))!=2: raise ValueError('invalid interval')
        a=integer(row[0],0,end); b=integer(row[1],a,end)
        if a==b: raise ValueError('empty interval')
        rows.append((a,b))
    merged=[]
    for a,b in sorted(rows):
        if merged and a<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],b)
        else: merged.append([a,b])
    silence=[]; cursor=0
    for a,b in merged:
        if a>cursor: silence.append([cursor,a])
        cursor=b
    if cursor<end: silence.append([cursor,end])
    speech=sum(b-a for a,b in merged)
    return {'speech_ms':speech,'silence_ms':end-speech,'speech_fraction':speech/end,'silence_intervals':silence,'longest_pause_ms':max((b-a for a,b in silence),default=0)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular file required')
        with args.input.open('rb') as f:
            data=f.read(2_000_001)
        if len(data)>2_000_000:
            raise ValueError('file too large')
        print(json.dumps(run(json.loads(data)),indent=2,allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2,f'Invalid input: {type(exc).__name__}\n')

if __name__=='__main__':
    main()
