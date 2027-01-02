"""Check shared SWE instruction sources offline, not installed project copies."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULES = ROOT / 'swe-setup/references'
TRACKER = RULES / 'TRACKER.md'
NEXT = RULES / 'NEXT.md'


def read(path):
    return path.read_text(encoding='utf-8')


def fail(path, message):
    sys.exit(f'{path.relative_to(ROOT)}: {message}')


versions = re.findall(r'^Rules version: (\d+)$', read(TRACKER), re.M)
if len(versions) != 1:
    fail(TRACKER, 'Expected one rules version.')

consumers = [ROOT / skill / 'SKILL.md' for skill in ('swe', 'swe-align', 'swe-apply', 'swe-retro')]
consumers.append(ROOT / 'swe/agents/SOLO-BUILDER.md')
for path in consumers:
    if re.findall(r'`Rules version: (\d+)`', read(path)) != versions:
        fail(path, f'Expected the tracker rules version ({versions[0]}).')

# Catch known shortcuts even if someone restores just one instruction.
legacy = re.compile(
    r'send the message without a question|step 5 needed no answer|starts without an answer'
    r'|you may start it without a question|they merged a spec with tickets, and its retro follows'
    r'|you merged three or more tickets|after every third merged ticket'
    r'|open the main agent with its start command and no prompt', re.I
)
for skill in ('swe', 'swe-align', 'swe-apply', 'swe-retro', 'swe-setup'):
    for path in (ROOT / skill).rglob('*.md'):
        match = legacy.search(' '.join(read(path).split()))
        if match:
            fail(path, f'Remove the automatic handoff: {match[0]}')

routing = ' '.join(read(NEXT).replace('*', '').replace('`', '').split())
consent = routing.find('Get consent before')
if 'Start retro / Skip' not in routing or not 0 <= consent < routing.find('Use handoff.'):
    fail(NEXT, 'Offer a retro and require consent before invoking handoff.')

print(f'Rules version {versions[0]} matches all consumers. No known automatic handoffs found.')
