---
title: "swfstrings(1): Extracts strings from SWF files - Linux man page"
source: "https://linux.die.net/man/1/swfstrings"
---

# swfstrings(1) - Linux man page

## Name

swfstrings - Extracts strings from SWF files.

## Synopsis

**swfstrings [options]**

**file.swf**

## Description

This tool extracts strings from SWF files. It parses SWF font records and text records and prints unicode-encoded characters to stdout.

## Options

**-f** , **--fonts**
: Print out font information for each text block

**-x** , **--xpos** *x*
: Set bounding box x coordinate

**-y** , **--ypos** *y*
: Set bounding box y coordinate

**-W** , **--width** *width*
: Set bounding box width

**-H** , **--height** *height*
: Set bounding box height

**-V** , **--version**
: Print version information and exit

## Authors

Rainer B�hme <[rfxswf@reflex-studio.de](mailto:rfxswf@reflex-studio.de)>

Matthias Kramm <[kramm@quiss.org](mailto:kramm@quiss.org)>