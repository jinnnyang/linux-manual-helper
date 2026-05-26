---
title: mkvmerge-gui(1) - Linux man page
source: "https://linux.die.net/man/1/mkvmerge-gui"
---

# mkvmerge-gui(1) - Linux man page

## Name

mmg - a GUI for mkvmerge1 including a chapter and a header editor

## Synopsis

**mmg** [[{--edit-headers} {filename.mkv}] | [preferences-file.mmg] | [source-file.ext]]

## Description

**[mmg](https://linux.die.net/man/1/mmg)** (1) is a wxWindows(TM) based GUI for **[mkvmerge](https://linux.die.net/man/1/mkvmerge)** (1). It offers easy access to all of **[mkvmerge](https://linux.die.net/man/1/mkvmerge)** (1)'s options. All settings (e.g. source files, track options etc) can be saved and restored. Included is a chapter editor that can read OGM style and XML style chapter files, write XML style chapter files and even read chapters from Matroska(TM) files and write chapters directly to Matroska(TM) files. Included is also a header editor that can be used to quickly change properties of existing Matroska(TM) files without needing a complete remux.

**[mmg](https://linux.die.net/man/1/mmg)** (1) knows few options. The first possibility is to start it with a single file name. If that file name's extenion is '.mmg' then it will be treated as a preferences file and **[mmg](https://linux.die.net/man/1/mmg)** (1) will load its setting when it starts. Otherwise the name is interpreted as being the name of an input file which will be added.

The second operation mode is invoked with the option **--edit-headers** and a file name. This lets **[mmg](https://linux.die.net/man/1/mmg)** (1) run its header editor and load the file.

The full documentation is available in HTML form ( *doc/mkvmerge-gui.html* ).

## See Also

**[mkvmerge](https://linux.die.net/man/1/mkvmerge)** (1), **[mkvextract](https://linux.die.net/man/1/mkvextract)** (1), **[mkvinfo](https://linux.die.net/man/1/mkvinfo)** (1), **[mkvpropedit](https://linux.die.net/man/1/mkvpropedit)** (1)

## Www

The latest version can always be found at *the MKVToolNix homepage* [1].

## Author

**Moritz Bunkus** <[moritz@bunkus.org](mailto:moritz@bunkus.org)>

: Developer

## Notes

1.

the MKVToolNix homepage
: [http://www.bunkus.org/videotools/mkvtoolnix/](http://www.bunkus.org/videotools/mkvtoolnix/)