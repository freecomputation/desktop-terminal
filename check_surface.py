"""Exercise real widget construction without a child process or desktop settings."""

from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent / 'terminal_core'))

from desktop_surface import Gio, Gtk, Surface, Vte


def main():
    app = Gtk.Application(application_id='org.freecomputation.Trinity.TerminalTest',
                          flags=Gio.ApplicationFlags.NON_UNIQUE)
    app.register(None)
    window = Surface(app)
    try:
        assert not any(window.terminals)
        assert window.stack.get_visible_child_name() == 'cover'
        window.choose(2)
        window.hide()
        window.reveal()
        assert not any(window.terminals)
        assert not window.state.armed
        terminal = Vte.Terminal()
        terminal.set_input_enabled(False)
        assert not terminal.get_input_enabled()
        terminal.destroy()
    finally:
        window.close()


if __name__ == '__main__':
    main()
