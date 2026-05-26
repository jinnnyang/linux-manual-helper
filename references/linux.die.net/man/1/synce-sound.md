---
title: synce-sound(1) - Linux man page
source: "https://linux.die.net/man/1/synce-sound"
---

# synce-sound(1) - Linux man page

## Name

synce-sound - play sounds on device connect/disconnect

## Synopsis

**synce-sound** install | uninstall | connect | disconnect

## Description

**synce-sound** plays a sound when a device is connected or disconnected from dccm.

To play .wav files, synce-sound uses the play program supplied in the sox package.

No sounds are supplied with this program. The first time you connect after running synce-sound install it will copy the files Infbeg.wav and Infend.wav from the Windows directory on the device to the files connect.wav and disconnect.wav in the ~/.synce/sounds/ directory. You can overwrite these files to customize what sounds are played.

## Options

install
: Install the script ~/.synce/scripts/synce-sound-runner.sh that uses dccm calls to play a sound on connect and disconnect.

uninstall
: Remove synce-sound-runner.sh.

connect
: Play connect sound. Used by synce-sound-runner.sh.

disconnect
: Play disconnect sound. Used by synce-sound-runner.sh.

## Author

David Eriksson <[twogood@users.sourceforge.net](mailto:twogood@users.sourceforge.net)>.

## See Also

***[synce](https://linux.die.net/man/1/synce)** (1) **[dccm](https://linux.die.net/man/1/dccm)** (1)*