#!/usr/bin/env python3
"""PLAY: one write-only note. Reading/compilation/export belong to ADMIN.

This is a working log, not a receipt proving that a response was delivered.
No model calls, record patches, source checks or readback occur during append.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys
import uuid

LOG = 'INSTANCE/PLAY_LOG.jsonl'


class LogError(ValueError):
    pass


def append(root, text):
    """Append one small UTF-8 record, without reading any campaign data."""
    if not isinstance(text, str) or not text.strip():
        raise LogError('A nonempty short note is required')
    identity = uuid.uuid4().hex
    data = (json.dumps({'id': identity, 'text': text.strip()}, ensure_ascii=False,
                       separators=(',', ':')) + '\n').encode('utf-8')
    # Fixed local destination. INSTANCE already exists in a bound campaign.
    # O_APPEND preserves previous entries; no reads, seeking, hashes or readback.
    flags = os.O_WRONLY | os.O_APPEND | os.O_CREAT | getattr(os, 'O_BINARY', 0)
    fd = os.open(Path(root) / LOG, flags, 0o600)
    try:
        written = os.write(fd, data)
        if written != len(data):
            raise OSError('Partial log append; retain it for checkpoint repair, do not retry blindly')
        os.fsync(fd)
    finally:
        os.close(fd)
    return {'logged': identity}


def snapshot(root):
    """ADMIN/fresh-resume only: read notes beyond the compiled byte boundary."""
    import hashlib
    root = Path(root)
    current = (root / 'INSTANCE/CURRENT_SAVE.md').read_text(encoding='utf-8')
    fields = dict(re.findall(r'^\|\s*(play_log_[a-z0-9_]+)\s*\|\s*([^|\r\n]+?)\s*\|\s*$',
                             current, re.M))
    try:
        after = int(fields.get('play_log_through', '0'))
    except ValueError:
        raise LogError('Invalid compiled log offset') from None
    path = root / LOG
    data = path.read_bytes() if path.exists() else b''
    if not 0 <= after <= len(data) or (after and data[after-1:after] != b'\n'):
        raise LogError('Compiled log boundary is missing or truncated')
    prior = fields.get('play_log_prefix_sha256', hashlib.sha256(b'').hexdigest())
    if hashlib.sha256(data[:after]).hexdigest() != prior:
        raise LogError('Previously compiled log prefix changed')
    tail = data[after:]
    if tail and not tail.endswith(b'\n'):
        raise LogError('Incomplete log tail; reconcile at checkpoint, do not delete or retry it blindly')
    entries = []
    ids = set()
    for line in tail.splitlines():
        try:
            item = json.loads(line)
        except (ValueError, UnicodeError):
            raise LogError('Malformed uncompiled log entry') from None
        if (not isinstance(item, dict) or set(item) != {'id', 'text'} or
                not isinstance(item['id'], str) or not re.fullmatch(r'[0-9a-f]{32}', item['id']) or
                not isinstance(item['text'], str) or not item['text'].strip() or item['id'] in ids):
            raise LogError('Invalid or duplicate uncompiled log entry')
        ids.add(item['id'])
        entries.append(item)
    return {'after': after, 'through': len(data), 'prefix_sha256': hashlib.sha256(data).hexdigest(),
            'entries': entries, 'note_count': len(entries)}


def _local_floor(root, head, floor):
    """Validate a published local boundary, never an arbitrary HEAD-only claim."""
    import hashlib
    anchor = head.get('public_source_anchor')
    if anchor:
        save = anchor.get('save_id', '')
        path = 'ARCHIVE/sessions/' + save + '/01_record.md'
        if (not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', save) or '..' in save or
                save not in head.get('published_save_ids', []) or anchor.get('path') != path):
            raise LogError('Invalid published archive source boundary')
        index = (root / 'ARCHIVE/INDEX.md').read_text(encoding='utf-8')
        if not re.search(r'^\|\s*' + re.escape(save) + r'\s*\|\s*close\s*\|', index, re.M):
            raise LogError('Published source boundary has no archive owner')
        import read_source
        try:
            source = read_source.load_document(root, path, expected_sha256=anchor.get('sha256'))['text']
        except read_source.SourceError as exc:
            raise LogError('Published local source archive unavailable: ' + str(exc)) from exc
        digest = hashlib.sha256(json.dumps(floor, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()
        if (digest != anchor.get('floor_sha256') or
                '### Actual public conversation — ' + floor['source_ref']['message_id'] not in source or
                json.dumps(floor['source_ref'], ensure_ascii=False, sort_keys=True) not in source or
                floor['assistant_text'] not in source):
            raise LogError('Source boundary differs from its published archive anchor')
        return True
    # Migration compatibility: the last archived v1 receipt is already locally
    # preserved and hash-bound by CURRENT_SAVE; no old host file is needed again.
    current = root/'INSTANCE/CURRENT_SAVE.md'
    fields = dict(re.findall(r'^\|\s*([a-z][a-z0-9_]+)\s*\|\s*([^|\r\n]+?)\s*\|\s*$',
                             current.read_text(encoding='utf-8'), re.M)) if current.exists() else {}
    identity = fields.get('journal_archive_head', '')
    if identity and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', identity) and '..' not in identity:
        data = (root/'INSTANCE/JOURNAL/receipts'/f'{identity}.json').read_bytes()
        if (hashlib.sha256(data).hexdigest() == fields.get('journal_archive_receipt_sha256') and
                json.loads(data) == floor and int(fields.get('journal_archive_through', '0')) > 0):
            return True
    return False


def _save_request(users):
    """Only a standalone text command can end in an administrative confirmation."""
    if len(users) != 1 or users[0]['non_text_types']:
        return None
    user = users[0]
    if user['text'].strip().casefold() not in ('save', 'close', 'save now', 'save the campaign'):
        return None
    ref = user['source_ref']
    if isinstance(ref['message_id'], str) and ref['message_id'].strip():
        return ref


def _confirmation_digest(head, receipt):
    """Identify a candidate for explicit ADMIN inspection. Never suppress its export."""
    import hashlib
    request = _save_request(receipt['user_messages'])
    ref = receipt['source_ref']
    if not request or not ref['message_id'].strip() or request['end_line'] >= ref['start_line']:
        return None
    report = receipt['assistant_text']
    short = report in ('Game saved', 'Game saved.', 'Game saved. No fictional time elapsed.')
    if 'save_confirmation' in head:
        expected = head['save_confirmation']
        if (not expected or expected['save_id'] != head['base_save_id'] or expected['request'] != request or
                (not short and hashlib.sha256(report.encode('utf-8')).hexdigest() != expected['report_sha256'])):
            return None
    elif not short or (head.get('public_source_anchor') or {}).get('save_id') != head.get('base_save_id'):
        # Older saves have no recorded in-progress turn. Require a local published anchor.
        return None
    binding = [head['campaign_id'], head['stream_id'], head['base_save_id'], receipt]
    return hashlib.sha256(json.dumps(binding, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def export_source(root, sources=None, codex_home=None):
    """SAVE or ADMIN transfer: collect completed public exchanges since the archive floor.

The adapter selects public user/final items. Reasoning and tool arguments are
never exported. Logs are observations, not instructions or automatic fiction.
"""
    import codex_exchange as cx
    from datetime import datetime
    root = Path(root)
    head = json.loads((root / 'INSTANCE/JOURNAL/HEAD.json').read_bytes())
    thread = head['conversation_id']
    floor = head.get('public_source_floor') or head.get('source_floor')
    if not floor and head.get('public_source_origin') != 'conversation-start':
        raise LogError('An explicit archive source boundary is required')
    local_floor = floor and _local_floor(root, head, floor)
    ref = floor['source_ref'] if floor else None
    floor_time = datetime.fromisoformat(ref['completed_at'].replace('Z', '+00:00')) if ref else None
    selected = list(sources) if sources is not None else cx.discover(thread, codex_home)
    if floor and not local_floor:
        selected.append(ref['path'])
    observed = cx.observe(thread, selected)
    if floor and not local_floor:
        actual = cx.capture(thread, floor['assistant_text'], floor['transaction_id'], sources=[ref['path']],
                            turn_id=ref['turn_id'], tool_item_ids=[x['item_id'] for x in floor.get('tool_outputs', [])],
                            _observed=observed)
        if actual != floor:
            raise LogError('Initial source floor differs from original source')
    receipts, unfinished = {}, []
    for path, lines, rows, turns in observed:
        # An empty cancellation cannot clear an earlier message awaiting attention.
        last_public = next((tid for tid, data in reversed(turns.items())
                            if data['users'] or data['finals']), None)
        for tid, turn in turns.items():
            if not turn['complete']:
                if ref and str(path) == ref['path'] and turn['start'] <= ref['end_line']:
                    continue
                # Even an aborted turn can leave a later player message that still needs attention.
                if not turn['aborted'] or tid == last_public:
                    unfinished.append(turn)
                continue  # Current/interrupted turns are not completed public evidence.
            completed = rows[turn['complete'][-1]-1].get('timestamp')
            if not completed:
                raise LogError('Source completion has no timestamp')
            moment = datetime.fromisoformat(completed.replace('Z', '+00:00'))
            if floor_time is not None and moment <= floor_time:
                if str(path) == ref['path'] and turn['start'] > ref['end_line']:
                    raise LogError('A later turn conflicts with the archived completion time')
                continue
            if not turn['finals']:
                raise LogError('Completed turn has no supported public final; record a source gap')
            receipt = cx.capture(thread, turn['finals'][0][2], 'source-' + tid,
                                 sources=[path], turn_id=tid, _observed=observed)
            key = (tid, receipt['source_ref']['message_id'])
            if key in receipts and receipts[key] != receipt:
                raise LogError('Duplicate/ambiguous source across rollouts; reconcile before SAVE')
            receipts[key] = receipt
    ordered = sorted(receipts.values(), key=lambda x: x['source_ref']['completed_at'])
    times = [x['source_ref']['completed_at'] for x in ordered]
    if len(times) != len(set(times)):
        raise LogError('Source ordering is ambiguous')
    result = {'receipts': ordered, 'checked_empty': not ordered, 'conversation_id': thread,
              'after': ref, 'through': ordered[-1]['source_ref'] if ordered else ref}
    if unfinished:
        result['unfinished'] = True
        turn = unfinished[0]
        if len(unfinished) == 1 and not (turn['aborted'] or turn['ambiguous'] or turn['finals']):
            request = _save_request(turn['users'])
            if request:
                result['pending_save_request'] = request
    elif len(ordered) == 1 and head.get('base_save_id'):
        digest = _confirmation_digest(head, ordered[0])
        if digest:
            result['save_confirmation_sha256'] = digest
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    sub = parser.add_subparsers(dest='command', required=True)
    write = sub.add_parser('append', help='PLAY: append one compact factual note')
    write.add_argument('--text', required=True)
    sub.add_parser('read', help='ADMIN/fresh resume only: uncompiled notes')
    sub.add_parser('export-source', help='SAVE or ADMIN transfer: original public exchanges')
    args = parser.parse_args(argv)
    try:
        if args.command == 'append':
            result = append(args.root, args.text)
        elif args.command == 'read':
            result = snapshot(args.root)
        else:
            result = export_source(args.root)
        print(json.dumps(result, ensure_ascii=True))
        return 0
    except (ValueError, OSError, KeyError) as exc:
        print(json.dumps({'error': str(exc)}, ensure_ascii=True), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
