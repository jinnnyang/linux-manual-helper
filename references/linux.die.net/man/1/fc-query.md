---
title: "fc-query(1): query font files - Linux man page"
source: "https://linux.die.net/man/1/fc-query"
---

# fc-query(1) - Linux man page

## Name

fc-query - query font files

## Synopsis

**fc-query** [ **-Vh** ]

[ **[ -i** *index* **] [ --index** *index* **]** ] [ **[ -f** *format* **] [ --format** *format* **]** ] [ **--version** ] [ **--help** ] *font-file...*

## Description

**fc-query** queries **font-file** (s) using the normal fontconfig rules and prints out font pattern for each face found. If **--index** is given, only one face of each file is queried, otherwise all faces are queried.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-i**

Only query face indexed *index* of each file.

**-f**

Format output according to the format specifier *format* .

**-V**

Show version of the program and exit.

**-h**

Show summary of options.
*font-file*
: Query *font-file* for font faces.

## Return Codes

**fc-query** returns error code 0 for successful parsing, or 1 if any errors occured or if at least one font face could not be opened.

## See Also

**[fc-scan](https://linux.die.net/man/1/fc-scan)** (1) **[fcfreetypequery](https://linux.die.net/man/3/fcfreetypequery)** (3) **[fcpatternformat](https://linux.die.net/man/3/fcpatternformat)** (3) **[fc-cat](https://linux.die.net/man/1/fc-cat)** (1) **[fc-cache](https://linux.die.net/man/1/fc-cache)** (1) **[fc-list](https://linux.die.net/man/1/fc-list)** (1) **[fc-match](https://linux.die.net/man/1/fc-match)** (1)

The fontconfig user's guide, in HTML format: */usr/share/doc/fontconfig/fontconfig-user.html* .

## Author

This manual page was updated by Behdad Esfahbod <[behdad@behdad.org](mailto:behdad@behdad.org)>.

## Referenced By

**[fonts-conf](https://linux.die.net/man/5/fonts-conf)** (5)