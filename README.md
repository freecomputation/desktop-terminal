# desktop-terminal

A Bash workspace in the desktop area of [Trinity GNU/Linux](https://github.com/freecomputation/trinity). Applications sit above it. The MATE panels remain available. The window uses the primary monitor’s work area and asks the window manager to [keep it below other windows](https://docs.gtk.org/gtk3/method.Window.set_keep_below.html).

**Development preview for MATE on X11.** This is a desktop-sized window. It can cover desktop icons while visible. Hide it to use the underlying Caja desktop. It leaves the wallpaper, panels and keyboard settings intact.

## Start

Run from an ordinary MATE account. The runtime needs Bash, Python 3, PyGObject, GTK 3 and VTE 2.91. On Trisquel the introspection packages are `python3-gi`, `gir1.2-gtk-3.0` and `gir1.2-vte-2.91`.

```sh
make check
./desktop-terminal --check
./desktop-terminal
```

Choose **Start Bash** to launch `/bin/bash -i` in your home directory. Each workspace creates a real [VTE terminal and pseudoterminal](https://gnome.pages.gitlab.gnome.org/vte/gtk3/method.Terminal.spawn_async.html) on demand. Your usual Bash startup files, history settings, programs and permissions apply. There is no shell at login and no service to enable.

## Work without losing the prompt

| Control | Effect |
| --- | --- |
| **01**, **02**, **03** or Ctrl+Shift+1 through 3 | Select a workspace. Resume explicitly or start a new shell. |
| Ctrl+Shift+Space | Cover or resume the selected workspace. |
| Ctrl+Shift+C | Copy selected text. Ctrl+C still reaches the running program. |
| **Rehearse** | Follow a synthetic change one instruction or block at a time, beside Bash. |
| **Hide** or Ctrl+Shift+H | Return to the desktop. Run `desktop-terminal` again to reveal the same workspaces. |
| `exit` | End the current Bash session. **Close** asks before closing open sessions. |

These shortcuts belong to the window. To reach it from another application, a MATE keyboard shortcut can launch the installed `/usr/bin/desktop-terminal`. The program installs no global keyboard grab.

Only one shell can receive input. Losing window focus [disables input](https://gnome.pages.gitlab.gnome.org/vte/gtk3/method.Terminal.set_input_enabled.html) and covers output by default. **Show output when inactive** is useful for a build log on a private screen. Covering a shell leaves its jobs, history and scrollback in place. Lock the desktop when leaving the computer. Closing a shell can interrupt work.

## Try a change in the side panel

With the matching Trinity `system-console` installed, choose **Rehearse** and select **kernel-trial**. Step to the first trial operation and disconnect the security wire. Compare the original and edited outcomes, then restore the wire. The panel requests only a fixed, offline simulation. It never reads terminal contents or types a command into Bash. Standalone installations can use Bash without the simulator.

## Test and recover

`make check` exercises the focus model and input validation offline. Run `make check-ui` in a disposable graphical session to exercise GTK and VTE without opening a shell. In a guest, start two shells, run a command, switch focus, cover and resume, hide and return, then check the panel and monitor boundaries. Confirm that inactive shells receive no input. Close or exit to restore the underlying desktop.

The [license](LICENSE) is GNU AGPL v3. No shell transcript, account configuration or machine state belongs in this repository.

## Trinity projects

[trinity](https://github.com/freecomputation/trinity) · [workstation-installer](https://github.com/freecomputation/workstation-installer) · **desktop-terminal** · [system-kernel](https://github.com/freecomputation/system-kernel) · [system-coordinator](https://github.com/freecomputation/system-coordinator) · [security-guardian](https://github.com/freecomputation/security-guardian)
