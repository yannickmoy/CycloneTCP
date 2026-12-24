# SPDX-License-Identifier: GPL-2.0-or-later
import hashlib
import json
from collections import Counter

import pytest

from investigation_queue import build_queue


def test_queue_retains_all_unresolved_categories_and_reviews_success_scope(tmp_path):
    outcomes = [
        {'status': 'proved', 'context_proof': {'status': 'context_proved'}},
        {'status': 'proved'},  # Independent success is not a combined success.
        {'status': 'native_failed'},
        {'status': 'configuration_excluded'},
        {'status': 'deferred_eva', 'eva_gate_reasons': ['missing callee effects']},
        {'status': 'wall_timeout', 'context_proof': {'status': 'unproved'}},
    ]
    identities = [f'test.c:f{i}:1' for i in range(len(outcomes))]
    inputs = b'{"frozen": true}\n'
    (tmp_path / 'run-inputs.json').write_bytes(inputs)
    summary = {'results': dict(zip(identities, outcomes)), 'selected_count': len(identities),
               'status_counts': dict(Counter(r['status'] for r in outcomes)),
               'run_inputs_sha256': hashlib.sha256(inputs).hexdigest()}
    (tmp_path / 'summary.json').write_text(json.dumps(summary))
    queue = build_queue(tmp_path, identities)
    assert queue['stage_counts'] == {'scope_and_callee_review': 1, 'investigate': 5}
    assert [item['identity'] for item in queue['items']] == identities
    assert all(not item['reviewed'] and item['review_record'] is None for item in queue['items'])
    (tmp_path / 'run-inputs.json').write_text('{}')
    with pytest.raises(ValueError, match='saved run inputs'):
        build_queue(tmp_path, identities)


def test_partial_sweep_cannot_generate_completed_review_queue(tmp_path):
    with pytest.raises(ValueError, match='completed sweep'):
        build_queue(tmp_path, ['test.c:f:1'])
