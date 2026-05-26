---
title: "svgakeymap(1): generates keymaps for svgalib - Linux man page"
source: "https://linux.die.net/man/1/svgakeymap"
---

# svgakeymap(1) - Linux man page

## Name

svgakeymap - generates keymaps for svgalib

## Synopsis

**svgakeymap [** *physical_table* **[** *program_table* **]] >** *output.keymap*

## Description

Generates a keymap conversion file for ***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* from two keytable definitions. Keytables are searched for in */lib/kbd/keymaps* and are automatically filtered through ***[gzip](https://linux.die.net/man/1/gzip)** (1)* if necessary.

If only one keytable is specified, a keymap is generated that performs no conversion but contains the proper key names for that layout. If no keytables are specified, the standard US QWERTY keyboard is used.

The generated keymap is sent to the standard output and may be redirected or piped in any creative manner you wish.

## Files

*/lib/kbd/keymaps/*/*/*.map[.gz]*

> The system keytable files used by ***[loadkeys](https://linux.die.net/man/1/loadkeys)** (1)* .

## Bugs

Can get confused if there is more than one key with a given name or if names do not match properly between keytables. Keymaps may require manual editing.

## Author

Brion Vibber <[brion@pobox.com](mailto:brion@pobox.com)>

## See Also

***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)*

*README.keymap* from the svgalib distribution