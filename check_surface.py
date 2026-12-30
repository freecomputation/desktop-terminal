"""Exercise native GTK and VTE in a test session without starting a process."""

from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent / 'terminal_core'))

from desktop_surface import Gdk, Gio, Gtk, Surface, THEMES, Vte, instrument, mark, plot, rule, vector


def main():
    app = Gtk.Application(application_id='org.freecomputation.Trinity.TerminalTest',
                          flags=Gio.ApplicationFlags.NON_UNIQUE)
    app.register(None)
    surface = Surface(app)
    terminal = Vte.Terminal()
    try:
        assert surface.window.get_type_hint() == Gdk.WindowTypeHint.DESKTOP
        assert not surface.window.get_decorated()
        assert not surface.window.get_deletable()
        assert surface.desk.get_visible_child_name() == 'paper'
        assert surface.state.idle() and not any(surface.terminals)
        for theme in THEMES:
            surface.paint(theme)
            surface.set_colors(terminal)
            surface.readings.history = [0, 100, None, 37]
            surface.readings.memory = (3, 4)
            surface.readings.battery = 100
            picture = vector(220, 220, '#d2dce5', instrument(theme, surface.readings))
            assert picture.get_width() == 220
        for w, h, drawing in [(192, 192, mark()), (1240, 9, rule(1240, 9, True)),
                              (1240, 64, plot(1240, [0, 100, None, 15, 26], [1, 3, 7]))]:
            picture = vector(w, h, '#ffffff', drawing)
            assert (picture.get_width(), picture.get_height()) == (w, h)
        terminal.set_input_enabled(False)
        assert not terminal.get_input_enabled()
        assert surface.state.idle() and not any(surface.terminals)
    finally:
        terminal.destroy()
        surface.window.destroy()
    assert surface.closed


if __name__ == '__main__':
    main()
