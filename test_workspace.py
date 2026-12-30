"""Offline regression tests. No display, command execution or actual readings."""

import unittest
from shell_workspace import ACCENT, INK, PAPER, THEMES, ansi_colors, launcher_items, panel_states
from shell_workspace import Activity, SAMPLES, SLOTS, Readings, Sessions, battery_percent, desktop_theme
from shell_workspace import busy_percent, cpu_ticks, memory_mib, tick_marks


def shell():
    state = Sessions()
    state.focus(True)
    state.enter(0)
    state.started(0)
    return state


class SessionTests(unittest.TestCase):
    def test_terminal_palettes_supply_sixteen_colors_for_each_mode(self):
        for name in THEMES:
            colors = ansi_colors(name)
            self.assertEqual(len(colors), 16)
            self.assertEqual(colors[4], ACCENT[name])
            self.assertNotEqual(INK[name], PAPER[name])
            for code in colors:
                self.assertEqual(code[0], '#')
                self.assertEqual(len(code), 7)
                self.assertGreaterEqual(int(code[1:], 16), 0)

    def test_launcher_blocks_pty_input_and_cancels_on_loss_of_focus(self):
        state = shell()
        state.launching = True
        self.assertFalse(state.accepts(0))
        self.assertFalse(state.branch())
        state.focus(False)
        self.assertFalse(state.launching)
        state.focus(True)
        self.assertFalse(state.accepts(0))
        state.enter(0)
        self.assertTrue(state.accepts(0))

    def test_launcher_prefers_prefixes_and_searches_literal_terms(self):
        actions = [('open', 'Open files'), ('split', 'Split terminal')]
        apps = [('one.desktop', 'Files'), ('two.desktop', 'MATE Terminal')]
        self.assertEqual(launcher_items('files', actions, apps, 1),
                         [(1, 'one.desktop', 'Files')])
        self.assertEqual(launcher_items('term mate', actions, apps, 4),
                         [(1, 'two.desktop', 'MATE Terminal')])
        self.assertFalse(launcher_items('$(command)', actions, apps, 5))
        self.assertEqual(len(launcher_items('', actions, apps, 2)), 2)

    def test_panel_only_observes_free_selected_open_and_unseen(self):
        state = shell()
        self.assertEqual(panel_states(state, 0), ('selected', 'free', 'free'))
        state.enter(1)
        self.assertEqual(panel_states(state, 0), ('open', 'selected', 'free'))
        self.assertEqual(panel_states(state, 1), ('unseen', 'selected', 'free'))
        state.ended(0)
        self.assertEqual(panel_states(state, 1), ('free', 'selected', 'free'))

    def test_login_prepares_one_pty_and_waits_for_focus(self):
        state = Sessions()
        self.assertTrue(state.engage(0))
        self.assertFalse(state.engage(0))
        self.assertTrue(state.exposed)
        state.started(0)
        self.assertFalse(state.accepts(0))
        state.focus(True)
        self.assertTrue(state.accepts(0))
        state.focus(False)
        state.focus(True)
        self.assertFalse(state.accepts(0))
        self.assertTrue(state.engage(2))
        self.assertFalse(state.accepts(0))

    def test_theme_comes_from_known_profiles(self):
        self.assertEqual(desktop_theme('Trinity-white-ab123'), 'white')
        self.assertEqual(desktop_theme('Trinity-blue'), 'blue')
        self.assertEqual(desktop_theme('Other-blue'), 'black')
        self.assertEqual(desktop_theme('Trinity'), 'black')

    def test_focus_alone_never_starts_or_reconnects(self):
        state = Sessions()
        self.assertFalse(state.enter())
        self.assertTrue(state.idle())
        state.focus(True)
        self.assertFalse(state.accepts(0))
        self.assertTrue(state.enter())
        self.assertFalse(state.enter())
        self.assertFalse(state.accepts(0))
        state.started(0)
        self.assertTrue(state.accepts(0))
        state.focus(False)
        self.assertFalse(state.exposed)
        state.focus(True)
        self.assertFalse(state.accepts(0))
        self.assertFalse(state.enter())
        self.assertTrue(state.accepts(0))

    def test_monitor_is_read_only_and_cover_wins(self):
        state = shell()
        state.monitor = True
        state.focus(False)
        self.assertTrue(state.exposed)
        self.assertFalse(state.accepts(0))
        self.assertFalse(state.enter(1))
        self.assertEqual(state.current, 0)
        state.park()
        state.focus(True)
        self.assertFalse(state.exposed)
        state.ended(0)
        self.assertFalse(state.monitor)

    def test_late_spawn_never_steals_input(self):
        state = Sessions()
        state.focus(True)
        state.enter()
        state.enter(1)
        state.started(1)
        state.started(0)
        self.assertFalse(state.accepts(0))
        self.assertTrue(state.accepts(1))
        state.ended(0)
        self.assertTrue(state.accepts(1))

    def test_failed_start_and_exit_allow_explicit_retry(self):
        state = Sessions()
        state.focus(True)
        self.assertTrue(state.enter())
        state.ended(0)
        state.started(0)
        self.assertTrue(state.idle())
        self.assertFalse(state.accepts(0))
        self.assertTrue(state.enter())
        state.focus(False)
        state.started(0)
        self.assertFalse(state.exposed)
        self.assertFalse(state.accepts(0))

    def test_three_shells_one_input_target(self):
        state = Sessions()
        state.focus(True)
        for i in range(SLOTS):
            self.assertTrue(state.enter(i))
            state.started(i)
            self.assertEqual([j for j in range(SLOTS) if state.accepts(j)], [i])
        state.park()
        self.assertFalse(any(state.accepts(i) for i in range(SLOTS)))
        self.assertEqual(state.slots, ['running'] * SLOTS)
        for bad in (-1, SLOTS, '1', False):
            self.assertRaises(ValueError, state.enter, bad)

    def test_split_replaces_only_selected_pane(self):
        state = shell()
        self.assertTrue(state.split())
        self.assertEqual(state.panes, [0, 1])
        self.assertFalse(state.accepts(0))
        state.started(1)
        self.assertTrue(state.accepts(1))
        state.enter(0)
        self.assertEqual(state.panes, [0, 1])
        self.assertTrue(state.enter(2))
        state.started(2)
        self.assertEqual(state.panes, [2, 1])
        self.assertFalse(state.split())
        self.assertEqual(state.panes, [2])
        self.assertEqual(state.slots, ['running'] * SLOTS)

    def test_branch_never_replaces_a_busy_slot(self):
        state = shell()
        self.assertTrue(state.branch())
        self.assertEqual(state.panes, [0, 1])
        self.assertFalse(state.branch())
        state.started(1)
        self.assertTrue(state.branch())
        state.started(2)
        self.assertFalse(state.branch())
        self.assertEqual(state.slots, ['running', 'running', 'running'])
        self.assertTrue(state.accepts(2))
        state.ended(1)
        self.assertTrue(state.branch())
        self.assertEqual(state.panes, [2, 1])

    def test_split_reuses_a_running_shell(self):
        state = shell()
        state.enter(2)
        state.started(2)
        state.enter(0)
        self.assertFalse(state.split())
        self.assertEqual(state.panes, [0, 2])
        self.assertTrue(state.accepts(2))
        state.ended(0)
        self.assertEqual(state.panes, [2])
        self.assertTrue(state.accepts(2))

    def test_split_exit_never_redirects_typing(self):
        state = shell()
        state.split()
        state.started(1)
        state.ended(1)
        self.assertEqual(state.panes, [0])
        self.assertFalse(state.accepts(0))
        self.assertFalse(state.exposed)
        state.enter()
        self.assertTrue(state.accepts(0))

    def test_find_disarms_vte_and_focus_loss_cancels_find(self):
        state = shell()
        state.finding = True
        self.assertFalse(state.accepts(0))
        self.assertFalse(state.split())
        state.focus(False)
        self.assertFalse(state.finding)
        self.assertFalse(state.exposed)
        state.focus(True)
        self.assertFalse(state.accepts(0))

    def test_guest_time_not_double_counted(self):
        start = cpu_ticks('cpu 10 0 0 0 0 0 0 0 1 1')
        end = cpu_ticks('cpu 45 5 10 40 10 0 0 0 15 5')
        self.assertEqual(busy_percent(start, end), 50.0)
        for bad in (None, start, (0,) * 8):
            self.assertIsNone(busy_percent(start, bad))
        for bad in ('', 'cpu0 0 0 1 2 3 4 5 6', 'cpu 1 2', 'cpu 1 2 3 -4 5 6 7 8'):
            self.assertIsNone(cpu_ticks(bad))

    def test_missing_evidence_is_not_a_zero(self):
        readings = Readings()
        readings.sample('', '', '')
        self.assertEqual(readings.history, [None])
        self.assertNotIn('bat', readings.summary())
        self.assertIn('--', readings.summary())
        self.assertEqual(battery_percent('0\n'), 0)
        self.assertEqual(battery_percent('100'), 100)
        for bad in ('-1', '101', '1.0', '50%', ''):
            self.assertIsNone(battery_percent(bad))

    def test_memory_uses_available_not_free(self):
        info = 'MemTotal: 8192 kB\nMemFree: 123 kB\nMemAvailable: 3072 kB'
        self.assertEqual(memory_mib(info), (5, 8))
        for bad in ('', info.replace('kB', 'B'), info.replace('3072', '9999'),
                    info + '\nMemTotal: 1000 kB'):
            self.assertIsNone(memory_mib(bad))

    def test_history_has_fixed_bound_and_honest_gaps(self):
        readings = Readings()
        for n in range(SAMPLES + 4):
            readings.sample('cpu %d 0 0 0 0 0 0 0' % n, '', '55')
        self.assertEqual(readings.history, [100.0] * SAMPLES)
        self.assertIn('100.0%', readings.summary())
        readings.sample('', '', '')
        readings.sample('cpu 1 1 1 1 1 1 1 1', '', '')
        self.assertEqual(readings.history[-2:], [None, None])

    def test_activity_records_bits_and_skips_seen_shells(self):
        activity = Activity()
        activity.changed(0, True)
        activity.changed(2, False)
        activity.changed(2, False)
        activity.sample()
        self.assertEqual(activity.history, [5])
        self.assertEqual(activity.next(0), 2)
        activity.seen(2)
        self.assertIsNone(activity.next(0))
        for _ in range(SAMPLES):
            activity.sample()
        self.assertEqual(activity.history, [0] * SAMPLES)
        activity.sample(True)
        self.assertEqual(activity.history, [0])

    def test_ruler_uses_terminal_cells(self):
        self.assertEqual(list(tick_marks(50, 0)), [])
        self.assertEqual(list(tick_marks(80, 10)), [(0, 5)])
        marks = list(tick_marks(721, 9))
        self.assertEqual(marks[1], (72, 2))
        self.assertEqual(marks[5], (360, 5))
        self.assertEqual(marks[-1], (720, 8))


if __name__ == '__main__':
    unittest.main()
