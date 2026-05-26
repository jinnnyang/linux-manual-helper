---
title: "wxcopy(1): copy stdin/file into cutbuffer - Linux man page"
source: "https://linux.die.net/man/1/wxcopy"
---

# wxcopy(1) - Linux man page

## Name

wxcopy - copy stdin or file into cutbuffer

## Synopsis

**wxcopy** [options] [filename]

## Description

**wxcopy** copies stdin or *filename* into the cutbuffer. If no cutbuffer is specified, the data will be copied into cutbuffer 0 and the other cutbuffers will be rotated, if present. If a cutbuffer is specified, the data is copied into that cutbuffer, and no rotation of buffers is performed.

## Options

**-cutbuffer number**
: Specifies the number of the cutbuffer to copy data to.

**-display display-name**
: The data will be copied in the cutbuffers of the specified display/screen.

**-nolimit**
: Makes the normal 64kb limit check not to be performed, making the buffer attempt to grow to whatever size is required.

**-clearselection**
: Clears the PRIMARY selection owner. In practice it means that when you try to paste the data with the middle mouse button (for example) it will paste the data from cut buffer 0, instead of any eventually existing mouse selection.

## See Also

***wxpaste** (1x)* , ***wmaker** (1x)*

## Author

This man page was written by Marcelo Magallon <[mmagallo@debian.org](mailto:mmagallo@debian.org)>.

Window Maker was written by Alfredo K. Kojima <[kojima@windowmaker.org](mailto:kojima@windowmaker.org)>.

Binary data compatibility and -nolimit stuff by Luke Kendall <[luke@research.canon.com.au](mailto:luke@research.canon.com.au)>.