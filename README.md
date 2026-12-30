# desktop-terminal

A terminal wallpaper for [Trinity GNU/Linux](https://github.com/freecomputation/trinity) on MATE and X11. Bash opens with the wallpaper. Programs and panels stay above the terminal. Three independent shells share a single keyboard. Two can be visible together.

## Run the preview

Use an ordinary desktop account. The preview uses Python 3, Bash, GTK 3 and VTE. On Trisquel the introspection packages are `python3-gi`, `gir1.2-gtk-3.0` and `gir1.2-vte-2.91`. The small line drawings use the system SVG loader.

```sh
./desktop-terminal --check
./desktop-terminal --preview blue
```

The preview is a separate foreground workspace. It starts a real Bash shell. Type `exit` in each open shell to close it. It leaves MATE preferences and any running wallpaper alone.

Run `./desktop-terminal` for the wallpaper itself. Choose graphite with `--theme black`, paper with `--theme white` or navy with `--theme blue`. Running the command again with a theme changes the existing wallpaper. The palette lasts for this process.

The [desktop window](https://docs.gtk.org/gdk3/enum.WindowTypeHint.html) follows the primary monitor’s work area across MATE workspaces. It can cover Caja icons. The standalone command leaves the saved background, login programs, panels and shortcuts alone. Trinity's workstation package also starts the wallpaper at MATE login. A new surface opens one interactive Bash in your home directory. It only accepts typing when focused. The [startup file](terminal_core/desktop.bash) loads your normal Bash settings and adds time, identity and working directory to the prompt. Set `TRINITY_BANNER=off` in `.bashrc` to skip the one-time terminal wordmark. Set `TRINITY_PROMPT=native` to keep your own prompt. Your normal permissions and history settings apply. Commands can change real files.

## Work at the keyboard

Hold **Ctrl+Shift** with a key below while the desktop has focus. Ordinary Ctrl+C still interrupts programs.

| Key | Action |
| --- | --- |
| 1, 2, 3 | Connect to a shell. Start it if needed. |
| Enter | Branch into a free shell at the working directory of the current Bash process. Existing jobs keep running. |
| I | Toggle a plain terminal with the instruments, ruler and timeline out of the way. |
| Tab | Jump to a shell marked `!` for unseen display changes. |
| S | Split the workspace or return to one pane. The other shell keeps running. |
| F | Find literal text in the selected terminal. Enter searches backward, Shift+Enter forward and Escape returns to Bash. |
| C, V | Copy the selection or paste through VTE. |
| +, −, 0 | Enlarge, reduce or reset the type. |
| T | Cycle through black, white and blue. |
| Space | Cover output or reconnect to the selected shell. |
| M | Keep output visible while another application has focus. Toggle again for privacy. |
| ? | Show the key reference. |

The short stroke identifies the input pane. Click the other pane to direct typing there. The ruler marks eight-column intervals, with a long mark at 80. Narrow displays stack panes vertically. `>` marks the selected shell and `+` marks another open shell. Selecting a third shell replaces the current pane and keeps its original session running.

Losing focus [disables input](https://gnome.pages.gitlab.gnome.org/vte/gtk3/method.Terminal.set_input_enabled.html) and covers output by default. Click again to reconnect. Lock the desktop when leaving the computer. Use `exit` in each shell to end it. After all shells exit, the wallpaper remains. To return to Caja, use Ctrl+Shift+Q on the empty desktop or run `./desktop-terminal --stop` from another terminal. Both refuse to interrupt a shell.

## Connect to the desktop

In a Trinity installation the `desk` shell function connects to the panel hub. Try `desk --plan files + write` for a preview, then `desk files + write` to open your current folder and writing tools. `desk -` restores windows set aside by the hub. Window reuse and return require Wnck. A pre-existing command named `desk` takes priority. Standalone Bash remains usable without the hub.

## Read the desktop

The header shows the running kernel and architecture. At desktop sizes the [freecomputation mark](https://github.com/freecomputation/freecomputation.org/blob/main/mark.svg) is a live gauge. Read CPU around the blue circle, memory on the mint ellipse and battery charge on the amber ellipse. An unavailable reading has no marker. Click a numbered row to select a terminal. A foreground process group other than the shell appears as `job`. Compact screens keep the numeric readings in the header. The timeline aligns 60 aggregate CPU readings with the three terminals. Each two-second interval holds one bit per terminal for display changes. Commands, output, titles and keystrokes are never sampled by the timeline. Missing samples leave gaps. Readings come from local [kernel counters](https://docs.kernel.org/filesystems/proc.html) and battery capacity. Sampling pauses when the display reports the surface fully obscured.

There is no command recorder, remote service or global keyboard grab. Each VTE retains up to 3,000 scrollback lines. Use Trinity’s [system-console](https://github.com/freecomputation/trinity/blob/main/docs/system-console.md) for simulation and detailed inspection.

## Test

Run `make check` for the offline suite. In a disposable MATE session, `make check-ui` constructs the native widgets and tests the palettes and drawings without opening a shell. Check startup, click to reconnect, split and switch, search, focus loss, exit, the three palettes, Show Desktop and monitor resizing with the actual window manager.

The [license](LICENSE) is GNU AGPL v3. Keep transcripts, private settings and machine reports out of the repository.

## Trinity projects

[trinity](https://github.com/freecomputation/trinity) · [workstation-installer](https://github.com/freecomputation/workstation-installer) · **desktop-terminal** · [system-kernel](https://github.com/freecomputation/system-kernel) · [system-coordinator](https://github.com/freecomputation/system-coordinator) · [security-guardian](https://github.com/freecomputation/security-guardian)
