# HollyRealms

A fantasy realm-trading board game for 2 to 6 players, human or computer, written in Hollywood.

## Build

    Hollywood HollyRealms.hws
    Hollywood HollyRealms.hws -compile HollyRealms -exetype linux64

The first line runs it from source. The second makes an executable with everything in `data/` linked in.
No plugins are needed.

## Controls

Click the buttons, or press Space for the first one and 1 to 8 for the others.
Click any space on the board to read its deed.

The game saves itself at the start of every human turn to `hollyrealms.sav` in your home folder,
or in the snap's own data folder when it runs as a snap.

## Building the snap

Hollywood can't run inside the snap build, so compile the game first and let snapcraft pack the result:

    ./build-linux.sh
    snapcraft
    sudo snap install --dangerous ./hollyrealms_*_amd64.snap

Set `HOLLYWOOD=/path/to/Hollywood` if Hollywood is not at `../Hollywood`.

## Changing things

- Board, prices, rents, heroes and card texts are tables near the top of `HollyRealms.hws`.
- Space names and prices are also painted on the board. If you change them, edit the `N` list in
  `make_assets.py` as well and run `python3 make_assets.py` (needs `pip install cairocffi`).

## License

GNU General Public License v3. See [LICENSE](LICENSE).
