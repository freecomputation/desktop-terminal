# desktop-terminal

A terminal wallpaper for [Trinity GNU/Linux](https://github.com/freecomputation/trinity) on MATE and X11. Click the open desktop once to work in Bash. Programs and panels stay above the terminal. Three independent shells share a single keyboard. Two can be visible together.

## Run the preview

Use an ordinary desktop account. The preview uses Python 3, Bash, GTK 3 and VTE. On Trisquel the introspection packages are `python3-gi`, `gir1.2-gtk-3.0` and `gir1.2-vte-2.91`. The small line drawings use the system SVG loader.

```sh
./desktop-terminal --check
./desktop-terminal
```

White on black is the default. Use `./desktop-terminal --theme white` for black on white or `./desktop-terminal --theme blue` for white on blue. Running the command again changes the existing wallpaper. The palette lasts for this process.

The [desktop window](https://docs.gtk.org/gdk3/enum.WindowTypeHint.html) follows the primary monitor’s work area across MATE workspaces. It can cover Caja icons. It leaves the saved background, login programs, panels and shortcuts alone. No shell starts on focus or at login. A click on the empty surface starts `/bin/bash -i` in your home directory. Your normal startup files, permissions and history settings apply. Commands can change real files.

## Work at the keyboard

Hold **Ctrl+Shift** with a key below while the desktop has focus. Ordinary Ctrl+C still interrupts programs.

| Key | Action |
| --- | --- |
| 1, 2, 3 | Connect to a shell. Start it if needed. |
| S | Split the workspace or return to one pane. The other shell keeps running. |
| F | Find literal text in the selected terminal. Enter searches backward, Shift+Enter forward and Escape returns to Bash. |
| C, V | Copy the selection or paste through VTE. |
| +, −, 0 | Enlarge, reduce or reset the type. |
| T | Cycle through black, white and blue. |
| Space | Cover output or reconnect to the selected shell. |
| M | Keep output visible while another application has focus. Toggle again for privacy. |
| ? | Show the key reference. |

The short white or black stroke identifies the input pane. Click the other pane to direct typing there. The ruler marks eight-column intervals, with a long mark at 80. Narrow displays stack panes vertically. `>` marks the selected shell and `+` marks another open shell. Selecting a third shell replaces the current pane and keeps its original session running.

Losing focus [disables input](https://gnome.pages.gitlab.gnome.org/vte/gtk3/method.Terminal.set_input_enabled.html) and covers output by default. Click again to reconnect. Lock the desktop when leaving the computer. Use `exit` in each shell to end it. After all shells exit, the wallpaper remains. To return to Caja, use Ctrl+Shift+Q on the empty desktop or run `./desktop-terminal --stop` from another terminal. Both refuse to interrupt a shell.

## Read the desktop

The header shows the running kernel, architecture, CPU use, estimated used and total memory, and battery charge when available. The idle trace keeps 60 aggregate CPU readings at two-second intervals. Missing samples leave gaps. Readings come from local [kernel counters](https://docs.kernel.org/filesystems/proc.html) and battery capacity. Sampling pauses when the display reports the surface fully obscured. The center drawing follows the [freecomputation mark](https://github.com/freecomputation/freecomputation.org/blob/main/mark.svg).

There is no command recorder, remote service or global keyboard grab. Each VTE retains up to 3,000 scrollback lines. Use Trinity’s [system-console](https://github.com/freecomputation/trinity/blob/main/docs/system-console.md) for simulation and detailed inspection.

## Test

Run `make check` for the offline suite. In a disposable MATE session, `make check-ui` constructs the native widgets and tests the palettes and drawings without opening a shell. Check single-click activation, split and switch, search, focus loss, exit, the three palettes, Show Desktop and monitor resizing with the actual window manager.

The [license](LICENSE) is GNU AGPL v3. Keep transcripts, private settings and machine reports out of the repository.

## Trinity projects

[trinity](https://github.com/freecomputation/trinity) · [workstation-installer](https://github.com/freecomputation/workstation-installer) · **desktop-terminal** · [system-kernel](https://github.com/freecomputation/system-kernel) · [system-coordinator](https://github.com/freecomputation/system-coordinator) · [security-guardian](https://github.com/freecomputation/security-guardian)
