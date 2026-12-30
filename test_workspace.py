"""No window, subprocess or shell is required for the state tests."""

import unittest
from shell_workspace import CASES, MAX_STEPS, SLOTS, Sessions, Trace, request


def trace():
    steps = []
    for index, block in enumerate(('grub-boot', 'grub-boot', 'system-kernel', 'desktop-session')):
        steps.append({'index': index, 'block': block, 'operation': 'Observe',
                      'reason': '', 'choice': {'optional_work': 'hold', 'reasons': ['startup']}})
    return {'case': 'conversion', 'simulation': True, 'steps': steps, 'outcome': 'verified'}


class SessionTests(unittest.TestCase):
    def test_focus_is_not_consent(self):
        state = Sessions()
        self.assertFalse(state.enter())
        state.focus(True)
        self.assertFalse(state.accepts(0))
        self.assertTrue(state.enter())
        self.assertFalse(state.accepts(0))
        self.assertFalse(state.enter())
        state.started(0, True)
        self.assertTrue(state.accepts(0))
        state.focus(False)
        state.focus(True)
        self.assertFalse(state.accepts(0))
        self.assertFalse(state.enter())
        self.assertTrue(state.accepts(0))

    def test_late_spawn_never_steals_input(self):
        state = Sessions()
        state.focus(True)
        state.enter()
        state.choose(1)
        state.enter()
        state.started(1, True)
        state.started(0, True)
        self.assertFalse(state.accepts(0))
        self.assertTrue(state.accepts(1))
        state.ended(0)
        self.assertTrue(state.accepts(1))

    def test_hide_during_start_and_return(self):
        state = Sessions()
        state.focus(True)
        state.enter()
        state.show(False)
        state.started(0, True)
        self.assertFalse(state.enter())
        self.assertFalse(state.accepts(0))
        state.show(True)
        state.focus(True)
        self.assertFalse(state.accepts(0))
        self.assertEqual(state.slots[0], 'running')
        state.enter()
        self.assertTrue(state.accepts(0))

    def test_failed_start_and_exit_allow_explicit_retry(self):
        state = Sessions()
        state.focus(True)
        state.enter()
        state.started(0, False)
        self.assertFalse(state.accepts(0))
        self.assertTrue(state.enter())
        state.ended(0)
        state.started(0, True)
        self.assertEqual(state.slots[0], 'closed')
        self.assertTrue(state.enter())

    def test_three_shells_with_one_input_target(self):
        state = Sessions()
        state.focus(True)
        for index in range(SLOTS):
            state.choose(index)
            self.assertTrue(state.enter())
            state.started(index, True)
            self.assertEqual([i for i in range(SLOTS) if state.accepts(i)], [index])
        state.park()
        self.assertFalse(any(state.accepts(i) for i in range(SLOTS)))
        self.assertEqual(state.slots, ['running'] * SLOTS)
        for bad in (-1, SLOTS, '1', False):
            self.assertRaises(ValueError, state.choose, bad)

    def test_only_fixed_simulation_requests(self):
        for case in CASES:
            self.assertEqual(request(case), ['/usr/bin/system-console', 'simulate', case, '--json'])
            self.assertEqual(request(case, 0)[-4:], ['--wire', 'security-guardian', '--at', '1'])
        for bad in ('anything', 'status', 'conversion --open', 'patches', 'release-monitor'):
            self.assertRaises(ValueError, request, bad)
        for bad in (-1, MAX_STEPS, 0.5, False):
            self.assertRaises(ValueError, request, 'patch', bad)

    def test_trace_moves_by_block(self):
        view = Trace(trace(), 'conversion')
        view.next_block()
        self.assertEqual(view.index, 2)
        view.next_block()
        self.assertEqual(view.index, 3)
        view.move(100)
        self.assertEqual(view.index, 3)
        view.move(-1)
        self.assertEqual(view.index, 0)

    def test_rejects_live_inconsistent_and_oversized_reports(self):
        for component in (None, {}, dict(trace(), simulation=False),
                          dict(trace(), case='patch'), dict(trace(), steps=[]),
                          dict(trace(), steps=[{}] * (MAX_STEPS + 1))):
            self.assertRaises(ValueError, Trace, component, 'conversion')
        for field, value in (('index', 5), ('block', 'bad\x1b'), ('operation', 'x' * 300),
                             ('choice', {'optional_work': 'allow', 'reasons': 'wrong'})):
            report = trace()
            report['steps'][0][field] = value
            self.assertRaises(ValueError, Trace, report, 'conversion')


if __name__ == '__main__':
    unittest.main()
