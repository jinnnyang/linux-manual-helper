---
title: "fc-scan(1): scan font files/directories - Linux man page"
source: "https://linux.die.net/man/1/fc-scan"
---

# fc-scan(1) - Linux man page

## Name

fc-scan - scan font files or directories

## Synopsis

**fc-scan** [ **-Vh** ]

[ **[ -f** *format* **] [ --format** *format* **]** ] [ **--version** ] [ **--help** ] *file...*

## Description

**fc-scan** scans **file** (s) recursively and prints out font pattern for each face found.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-f**

Format output according to the format specifier *format* .

**-V**

Show version of the program and exit.

**-h**

Show summary of options.

*file*

Scan *file* recursively for font faces.

## Return Codes

**fc-scan** returns error code 0 if at least one font was found or 1 otherwise.

## See Also

**[fc-query](https://linux.die.net/man/1/fc-query)** (1) **[fcfilescan](https://linux.die.net/man/3/fcfilescan)** (3) **[fcdirscan](https://linux.die.net/man/3/fcdirscan)** (3) **[fcpatternformat](https://linux.die.net/man/3/fcpatternformat)** (3) **[fc-cat](https://linux.die.net/man/1/fc-cat)** (1) **[fc-cache](https://linux.die.net/man/1/fc-cache)** (1) **[fc-list](https://linux.die.net/man/1/fc-list)** (1) **[fc-match](https://linux.die.net/man/1/fc-match)** (1)

The fontconfig user's guide, in HTML format: */usr/share/doc/fontconfig/fontconfig-user.html* .

## Author

This manual page was updated by Behdad Esfahbod <[behdad@behdad.org](mailto:behdad@behdad.org)>.