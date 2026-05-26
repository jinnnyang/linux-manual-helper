---
title: "info(1): read Info documents - Linux man page"
source: "https://linux.die.net/man/1/info"
---

# info(1) - Linux man page

## Name

info - read Info documents

## Synopsis

**info** [ *OPTION* ]... [ *MENU-ITEM* ...]

## Description

Read documentation in Info format.

## Options

**-k** , **--apropos** = *STRING*
: look up STRING in all indices of all manuals.

**-d** , **--directory** = *DIR*
: add DIR to INFOPATH.

**--dribble** = *FILENAME*
: remember user keystrokes in FILENAME.

**-f** , **--file** = *FILENAME*
: specify Info file to visit.

**-h** , **--help**
: display this help and exit.

**--index-search** = *STRING*
: go to node pointed by index entry STRING.

**-n** , **--node** = *NODENAME*
: specify nodes in first visited Info file.

**-o** , **--output** = *FILENAME*
: output selected nodes to FILENAME.

**-R** , **--raw-escapes**
: output "raw" ANSI escapes (default).

**--no-raw-escapes**
: output escapes as literal text.

**--restore** = *FILENAME*
: read initial keystrokes from FILENAME.

**-O** , **--show-options** , **--usage**
: go to command-line options node.

**--subnodes**
: recursively output menu items.

**--vi-keys**
: use vi-like and less-like key bindings.

**--version**
: display version information and exit.

**-w** , **--where** , **--location**
: print physical location of Info file.

The first non-option argument, if present, is the menu entry to start from; it is searched for in all 'dir' files along INFOPATH. If it is not present, info merges all 'dir' files and shows the result. Any remaining arguments are treated as the names of menu items relative to the initial node visited.

For a summary of key bindings, type h within Info.

## Examples

info
: show top-level dir menu

info info
: show the general manual for Info readers

info info-stnd
: show the manual specific to this Info program

info emacs
: start at emacs node from top-level dir

info emacs buffers
: start at buffers node within emacs manual

info **--show-options** emacs
: start at node with emacs' command line options

info **--subnodes -o** out.txt emacs
: dump entire manual to out.txt

info **-f** ./foo.info
: show file ./foo.info, not searching dir

## Reporting Bugs

Email bug reports to [bug-texinfo@gnu.org](mailto:bug-texinfo@gnu.org), general questions and discussion to [help-texinfo@gnu.org](mailto:help-texinfo@gnu.org). Texinfo home page: [http://www.gnu.org/software/texinfo/](http://www.gnu.org/software/texinfo/)

## Copyright

Copyright © 2008 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## Referenced By

**[amd](https://linux.die.net/man/8/amd)** (8), **[amd.conf](https://linux.die.net/man/5/amd.conf)** (5), **[amq](https://linux.die.net/man/8/amq)** (8), **[automount2amd](https://linux.die.net/man/8/automount2amd)** (8), **[eplain](https://linux.die.net/man/1/eplain)** (1), **[fixmount](https://linux.die.net/man/8/fixmount)** (8), **[fsinfo](https://linux.die.net/man/8/fsinfo)** (8), **[groff](https://linux.die.net/man/1/groff)** (1), **[groff](https://linux.die.net/man/7/groff)** (7), **[groff_diff](https://linux.die.net/man/7/groff_diff)** (7), **[groff_tmac](https://linux.die.net/man/5/groff_tmac)** (5), **[groff_trace](https://linux.die.net/man/7/groff_trace)** (7), **[hlfsd](https://linux.die.net/man/8/hlfsd)** (8), **[info](https://linux.die.net/man/5/info)** (5), **[ldp](https://linux.die.net/man/7/ldp)** (7), **[mk-amd-map](https://linux.die.net/man/8/mk-amd-map)** (8), **[parted](https://linux.die.net/man/8/parted)** (8), **[pawd](https://linux.die.net/man/1/pawd)** (1), **[texinfo](https://linux.die.net/man/5/texinfo)** (5), **[troff](https://linux.die.net/man/1/troff)** (1), **[wire-test](https://linux.die.net/man/8/wire-test)** (8), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1)