"""Digital subset of Icarus VCD. Preserve aliases, x/z, timescale and edge order.

Queries at t return the settled value; before=True returns the setup value,
as sampled by a synchronous consumer before NBA updates at that timestamp.
"""
import bisect
import gzip
import re
from pathlib import Path


class VCD:
    def __init__(self, path, header_only=False):
        self.signals, self.series = {}, {}
        scopes, now, header, timescale = [], 0, True, []
        self.tick_ps = None
        opener = gzip.open if Path(path).suffix == '.gz' else open
        with opener(path, 'rt', encoding='ascii') as stream:
            for raw in stream:
                line = raw.strip()
                if header:
                    parts = line.split()
                    if line.startswith('$timescale') or timescale:
                        timescale.append(line)
                        if '$end' in line:
                            m = re.search(r'(1|10|100)\s*(fs|ps|ns|us|ms|s)\b', ' '.join(timescale))
                            self.tick_ps = int(m[1]) * dict(fs=.001, ps=1, ns=1000, us=10**6, ms=10**9, s=10**12)[m[2]]
                            timescale.clear()
                    elif line.startswith('$scope '):
                        scopes.append(parts[2])
                    elif line.startswith('$upscope'):
                        scopes.pop()
                    elif line.startswith('$var '):
                        _, _, width, code, name, *rest = parts
                        path_name = '.'.join([*scopes, name])
                        self.signals[path_name] = (code, int(width), ''.join(rest[:-1]))
                        self.series.setdefault(code, ([], []))
                    elif line.startswith('$enddefinitions'):
                        header = False
                        if header_only:
                            break
                    continue
                if line.startswith('#'):
                    now = int(line[1:]); continue
                if not line or line[0] in '$rRsS':
                    continue
                if line[0] in 'bB':
                    value, code = line[1:].split()
                    value = value.lower()  # identifiers, unlike logic digits, are case-sensitive
                elif line[0] in '01xXzZ':
                    value, code = line[0].lower(), line[1:]
                else:
                    raise ValueError(f'Unsupported VCD record: {line}')
                ts, vs = self.series[code]
                if ts and ts[-1] == now:
                    vs[-1] = value
                else:
                    ts.append(now); vs.append(value)
        if header or self.tick_ps is None:
            raise ValueError(f'Incomplete VCD header: {path}')
        self.end = now

    def events(self, path):
        return self.series[self.signals[path][0]]

    def value(self, path, tick, before=False):
        ts, values = self.events(path)
        i = (bisect.bisect_left if before else bisect.bisect_right)(ts, tick) - 1
        return values[i] if i >= 0 else 'x'

    def number(self, path, tick, before=False):
        return int(self.value(path, tick, before), 2)  # reject x/z in measurements

    def rises(self, path):
        ts, vs = self.events(path)
        return [t for i, t in enumerate(ts) if i and vs[i-1:i+1] == ['0', '1']]

    def ns(self, tick):
        return tick * self.tick_ps / 1000
