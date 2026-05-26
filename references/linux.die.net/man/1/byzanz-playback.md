---
title: byzanz-playback(1) - Linux man page
source: "https://linux.die.net/man/1/byzanz-playback"
---

# byzanz-playback(1) - Linux man page

## Name

byzanz-playback - Process a byzanz debug recording

## Synopsis

**byzanz-record** [ *options* ] *INFILE OUTFILE*

## Description

Byzanz debug recording can be created by using the extension *.byzanz* . To convert these recordings into the other formats supported by Byzanz, **byzanz-playback** can be used. The INFILE must e a byzanz debug file, the OUTFILE is the file to convert it to. Its extension determines the format to be used. See the ***[byzanz-record](https://linux.die.net/man/1/byzanz-record)** (1)* man page for a list of supported formats and their extensions.

## Options

### Help Options:

**-h** , **--help**
: Show help options

## See Also

***[byzanz-record](https://linux.die.net/man/1/byzanz-record)** (1)*

## Author

Byzanz was written by Benjamin Otte <[otte@gnome.org](mailto:otte@gnome.org)>.

This manual page was last updated for version 0.2.1.