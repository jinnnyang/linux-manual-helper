---
title: i3-wsbar(1) - Linux man page
source: "https://linux.die.net/man/1/i3-wsbar"
---

# i3-wsbar(1) - Linux man page

## Name

i3-wsbar - sample implementation of a standalone workspace bar

## Synopsis

i3-wsbar -c <dzen2-commandline> [options]

## Options

**--command** <command>

: 
  This command (at the moment only dzen2 is supported) will be started for each output. %x will be replaced with the X coordinate of the output, %w will be replaced with the width of the output.
  
  Example: --command "dzen2 -dock -x %x -w %w"

**--input-on** <list-of-RandR-outputs>
: 
  Specifies on which outputs the contents of stdin should be appended to the workspace bar.
  
  Example: --input-on " LVDS1 "

**--output-on** <list-of-RandR-outputs>
: Specifies for which outputs i3-wsbar should start "command".

**--show-all**
: If enabled, all workspaces are shown (not only those of the current output). Handy to use with "--output-on".

## Referenced By

**[i3](https://linux.die.net/man/1/i3)** (1)