---
title: "oggz(1): inspect/change Ogg multimedia files - Linux man page"
source: "https://linux.die.net/man/1/oggz"
---

# oggz(1) - Linux man page

## Name

oggz -- inspect and manipulate Ogg multimedia files

## Synopsis

**oggz** help **command** command **args**

## Description

**oggz** is a suite of tools for manipulating Ogg multimedia files. It supports multiplexed files conformant with RFC3533. Oggz can parse headers for CELT, CMML, Dirac, FLAC, Kate, PCM, Speex, Theora and Vorbis, and can read and write Ogg Skeleton logical bitstreams.

## Commands

: **help** Display help for a specific subcommand (eg. "oggz help chop")

### Reporting

: **diff** Hexdump the packets of two Ogg files and output differences.
: **dump** Hexdump packets of an Ogg file, or revert an Ogg file from such a hexdump.
: **info** Display information about one or more Ogg files and their bitstreams.
: **scan** Scan an Ogg file and output characteristic landmarks.
: **validate** Validate the Ogg framing of one or more files.

### Extraction

: **rip** Extract one or more logical bitstreams from an Ogg file.

### Editing

: **chop** Extract the part of an Ogg file between given start and/or end times.
: **comment** List or edit comments in an Ogg file. **merge** Merge Ogg files together, interleaving pages in order of presentation time. **sort** Sort the pages of an Ogg file in order of presentation time.

## Options

**oggz** accepts the following options:

### Miscellaneous options

-h, --help
: Display usage information and exit.

-v, --version
: Output version information and exit.

## Author

Conrad Parker July 9, 2008;

## Copyright

Copyright © 2008 Annodex Association

## See Also

*****[ogginfo](https://linux.die.net/man/1/ogginfo)** (1) **hogg** (1)***

## Referenced By

**[oggz-known-codecs](https://linux.die.net/man/1/oggz-known-codecs)** (1)