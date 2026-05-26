---
title: "wxpaste(1): output cutbuffer to stdout - Linux man page"
source: "https://linux.die.net/man/1/wxpaste"
---

# wxpaste(1) - Linux man page

## Name

wxpaste - output a cutbuffer to stdout

## Synopsis

**wxpaste** [options]

## Description

**wxpaste** outputs the contents of the specified cutbuffer to stdout. If no cutbuffer is specified, the cutbuffer 0 will be used as default.

## Options

**-cutbuffer number**
: The data will be pasted from the specified cutbuffer, instead of the default 0.

**-display display-name**
: Specifies the display where wxpaste should look for the data to be pasted.

**-selection [selection-name]**
: The data will be copied from the named selection. If cutting from the selection fails, the cutbuffer will be used. The default value for the selection name is PRIMARY.

## Bugs

The -selection option must be the last one. The syntax could be
: 
  cleaned, but backwards compatibility prevents that...
  
  INCR and MULTIPLE selection types are not handled. Actually, only simple text selections are handled, wich should be enough for most uses of a utility such as this.

## See Also

***wxcopy** (1x)* , ***wmaker** (1x)*

## Author

This man page was written by Marcelo Magallon <[mmagallo@debian.org](mailto:mmagallo@debian.org)>.

Window Maker was written by Alfredo K. Kojima <[kojima@windowmaker.org](mailto:kojima@windowmaker.org)>.