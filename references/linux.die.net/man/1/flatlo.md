---
title: "flatlo(1): FLATen LOgical figure - Linux man page"
source: "https://linux.die.net/man/1/flatlo"
---

# flatlo(1) - Linux man page

## Name

**flatlo** - FLATen LOgical figure

## Synopsis

**flatlo** [ **option** ] *logical_figure* [ *instance* ] *output_name*

## Description

***flatlo*** FLATen LOgical figure

**flatlo** logical_figure instance output_name flattens "instance" in "logical_figure"

**flatlo** -r logical_figure output_name flattens logical_figure to the catalog

**flatlo** -t logical_figure output_name flattens logical_figure to the transistors

## Environment Variables

*MBK_CATA_LIB*

list of directories containing descriptions. The default path is the current directory (see **mbk** (1)).

*MBK_CATAL_NAME*

Indicates the file where the behavioral description files are given. This serves to flatbeh to stop the flatten of the structural root circuit.(see **mbk** (1))

*MBK_IN_LO*

file extension for structural entity. (see **mbk** (1))

*MBK_IN_OUT*

file extension for structural entity. (see **mbk** (1))

## See Also

**[flatph](https://linux.die.net/man/1/flatph)** (1), **mbk** (1)