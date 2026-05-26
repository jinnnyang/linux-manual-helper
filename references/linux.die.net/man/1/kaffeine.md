---
title: kaffeine(1) - Linux man page
source: "https://linux.die.net/man/1/kaffeine"
---

# kaffeine(1) - Linux man page

## Name

Kaffeine: - manual page for Kaffeine Player 0.7.1

## Synopsis

**kaffeine** [ *Qt-options* ] [ *KDE-options* ] [ *options* ] [ *file* ]

## Description

A media player for KDE 3. Can use multiple backends for playback, default is xine.

## Options

### Generic options:

**--help**
: Show help about options

**--help-qt**
: Show Qt specific options

**--help-kde**
: Show KDE specific options

**--help-all**
: Show all options

**--author**
: Show author information

**-v** , **--version**
: Show version information

**--license**
: Show license information

**--**
: End of options

### Options

**-p** , **--play**
: Start playing immediately

**-f** , **--fullscreen**
: Start in fullscreen mode

**-a** , **--audiodriver** <argument> Set audio driver (e.g. alsa, arts, oss,...)
**-x** , **--videodriver** <argument> Set video driver (e.g. xv, xshm,...)
**-d** , **--device** <argument>
: Set Audio-CD/VCD/DVD device path (e.g. /dev/cdrom)

**--verbose**
: Output more debug messages

**-w** , **--wizard**
: Run installation wizard

### Arguments:

file
: **File** (s) to play. Can be a local file, a directory, or "DVD", "VCD", "AudioCD".

## More Information

[http://kaffeine.sourceforge.net](http://kaffeine.sourceforge.net/)

## Bug Reports and Suggestions

Please

send bug reports and suggestions to [kaffeine-user@lists.sourceforge.net](mailto:kaffeine-user@lists.sourceforge.net)

## Referenced By

**[gxine](https://linux.die.net/man/1/gxine)** (1), **[xine](https://linux.die.net/man/5/xine)** (5)