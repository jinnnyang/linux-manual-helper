---
title: "extresso(1): wrapper for wrestool/icotool - Linux man page"
source: "https://linux.die.net/man/1/extresso"
---

# extresso(1) - Linux man page

## Name

extresso - wrapper for wrestool and icotool

## Synopsis

**extresso** [ *OPTIONS* ]... [ *FILE* ]...

## Description

This manual page documents briefly the **extresso** command. This manual page was written for the Debian GNU distribution because the original program does not have a manual page.

Extresso reads resource scripts, and uses wrestool to extract the listed resources and icotool to convert them (if necessary).

## Options

These programs follow the usual GNU command line syntax, with long options starting with two dashes ('-').

**-o,** --output=DIR
: Where to place extracted files (default '.').

**--format=FORMAT**
: Extraction format of icon resources, passed to icotool.

**-b,** --base=DIR
: Base directory of local files in scripts. (This will be appended to ''file'' lines in the scripts.)

**-i,** --interactive
: Prompt before extraction.

**-v,** --verbose
: Explain what is being done.

**--help**
: Display a help message and exit.

**--version**
: Output version information and exit.

## Examples

Extract all resources from shell32.dll using the resource script ''win98_shell32'', assuming it is available in ''/windows/windows/system/shell32.dll'', and placing output in ''out/'':

$ extresso ../data/resscripts/win98_shell32 --base=/windows/windows --output=out/  
$ find out/ -type f | wc -l  
339  
$

## See Also

***[genresscript](https://linux.die.net/man/1/genresscript)** (1)* , ***[icotool](https://linux.die.net/man/1/icotool)** (1)* , ***[wrestool](https://linux.die.net/man/1/wrestool)** (1)* .

## Author

This manual page was written by Colin Watson <[cjwatson@debian.org](mailto:cjwatson@debian.org)> and Oskar Liljeblad <[oskar@osk.mine.nu](mailto:oskar@osk.mine.nu)>.

## Copyright

Copyright © 2001 Colin Watson

Copyright © 2001 Oskar Liljeblad

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.