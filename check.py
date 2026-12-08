#!/usr/bin/env python3
"""Checks answers.yml for Lab 1. Prints a hint for each wrong answer, never the answer. Exit 1 if any fail."""
import re
import sys
from pathlib import Path

# A tiny reader for this flat file, so the lab needs no packages.
def read(path):
    out, section = {}, None
    for raw in Path(path).read_text(encoding='utf8').splitlines():
        line = raw.split('#', 1)[0].rstrip()
        if not line.strip():
            continue
        m = re.match(r'^(\s*)([\w-]+):\s*(.*)$', line)
        if not m:
            continue
        indent, key, val = m.groups()
        if not indent:
            section = key if not val else None
            out[key] = {} if not val else val.strip().lower()
        elif section:
            out[section][key] = val.strip().lower()
    return out

EXPECT = {
    ('gateway_is_private',): ({'yes', 'no'}, None, 'Answer yes or no. Home gateways are almost always private.'),
    ('gateway_replied',): ({'yes', 'no'}, None, 'Answer yes or no, from your own ping.'),
    ('home', 'wifi_box'): ({'switch', 'router', 'both'}, 'both', 'Does the Wi-Fi box only pass messages inside the home, or does it also send them out?'),
    ('home', 'office_switch'): ({'switch', 'router', 'both'}, 'switch', 'Does anything from the office switch go straight out of the home?'),
    ('cases', 'case-1'): ({'inside', 'road-out', 'none'}, 'road-out', 'The gateway replied. Which half does that rule out?'),
    ('cases', 'case-2'): ({'inside', 'road-out', 'none'}, 'inside', 'Can the laptop even reach its own router?'),
    ('cases', 'case-3'): ({'inside', 'road-out', 'none'}, 'none', 'Which address did the friend ping first, and is it their gateway?'),
}


def main():
    a = read(Path(__file__).with_name('answers.yml'))
    bad = 0
    for path, (allowed, right, hint) in EXPECT.items():
        v = a
        for k in path:
            v = v.get(k, '') if isinstance(v, dict) else ''
        v = '' if isinstance(v, dict) else v
        name = '.'.join(path)
        if v not in allowed:
            print(f'FAIL {name}: "{v or "empty"}" is not one of {sorted(allowed)}')
            bad += 1
        elif right and v != right:
            print(f'FAIL {name}: hint: {hint}')
            bad += 1
        else:
            print(f'ok   {name}')
    print('All passed. Well done.' if not bad else f'{bad} to fix. Push again when ready.')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
