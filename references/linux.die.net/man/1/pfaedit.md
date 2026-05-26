---
title: pfaedit(1) - Linux man page
source: "https://linux.die.net/man/1/pfaedit"
---

# pfaedit(1) - Linux man page

## Name

**pfaedit - create and modify PostScript and TrueType fonts**

## Synopsis

**pfaedit** [ **-cmap** *maptype* ] [ **-depth** *pixeld* ] [ **-display** *str* ] [ **-last** ] [ **-help** ] [ **-keyboard** *ktype* ] [ **-new** ] [ **-nosplash** [ **-recover** *mode* ] [ **-script** *file* ] [ **-sync** [ **-usage** ] [ **-vc** *vclass* ] [ **-version** ] *fontfile* ...

## Description

The program *pfaedit* allows you to create and modify font files, accepting input in the following formats (with associated file extensions appearing in parentheses):

Glyph Bitmap Distribution (.bdf)
Macintosh resource fonts (.dfont, .bin, .hqx)
OpenType (.otf)
*pfaedit* spline font database (.sfd)
, which includes:
ASCII format (.pfa)
Binary format (.pfb)
CID-keyed fonts, Adobe convention used primarily for Asian characters (.cid, .otf)
Type 0 (.ps)
Type 3 (.ps)
Scaleable vector graphics fonts (.svg)
TeX bitmap (.pk)
TrueType (.ttf, .ttc)
X11 bitmap (.pcf)

If the argument list contains a font file name (or several), *pfaedit* opens a **fontview** window for each font displaying the characters of the that font. In the absence of options or arguments, the program opens a file-picker window, allowing you to browse your disk to find a font file, or create a new one.

This manual page is intended only as a rudimentary overview; see the HTML Users Manual for more complete information.

## Options

**-cmap maptype**
: Employ the specified method to control 8-bit colormaps, where *maptype* assumes one of these three values:

**current**
: Attempt to allocate colors in the current (shared) colormap. The program will likely not find everything it requires.

**copy**
: Allocate what can be allocated, then copy the current colormap; it can thus make use of cells other programs are using.

**private**
: Create a new colormap and fill it with the required colors.

**-depth** *pixeld*
: Attempt to employ a visual that matches the specified pixel depth, *pixeld* .

**-display** *str*
: Employ the X display specified by the string *str* (for example: localhost:0).

**-help**
: Display the usage description and start a web client displaying the online documentation.

**-keyboard** *ktype*
: Alter the displayed menus to employ modifier keys appropriate to the specified keyboard type, where *ktype* assumes one of the following four values:

**ibm**
: IBM PC type keyboard.

**mac**
: Apple Macintosh keyboard.

**sun**
: Sun workstation keyboard.

**ppc**
: Macintosh keyboard, but on a system running SuSe linux (the mappings differ from those used under MacOS X).

**-last**
: Opens whatever font you last edited with *pfaedit.* If you specify *n* **-last** *pfaedit* will open the last *n* fonts.

**-new**
: Create a new font with the ISO 8859-1 encoding (the international encoding standard for western Europe, and the standard for most X fonts).

**-nosplash**
: Suppress display of the splash screen.

**-recover** *mode*
: Control the crash recovery mechanism (helpful if crash recovery causes problems), where *mode* takes on one of three allowed settings:

**auto**
: perform automatic recovery (default) if the program crashed before saving changes.

**clean**
: Delete recovery information.

**none**
: Suppress crash recovery.

**-script** *file*
: Execute the script named *file* . Does not open the X display. This must be the first argument passed to pfaedit. Any other arguments are handled by the scriptfile itself. Any other command line arguments will be passed to the script. The program contains a command interpreter which allows access to most but not all of its interactive features. If a scriptfile is executable, and if its first line contains the string "pfaedit", then the argument **-script** may be omitted. This means that pfaedit can be used as an interpreter.

**-sync**
: Make X synchronous. Used primarily for debugging, this option slows X down.

**-usage**
: Display the usage description.

**-vc vclass**
: Attempt to use a visual that matches the class, *vclass* , specified as either the name of a visual class or an integer enumerating a visual class.

**-version**
: Display the current version (a six digit string containing the date stamp of the source files).

## Environment

If any of the following environment variables exist, they are used:

**BROWSER**
: Specifies the name of a browser program for examining documentation.

**AUTOTRACE**
: Specifies the location of the autotrace program (usually PfaEdit can figure this out without help, but not always).

**MF**
: Specifies the location of the metafont program.

**PFAEDIT_VERBOSE**
: Turns on verbose mode in scripting. Each statement is printed as it is executed.

## Files

**~/.PfaEdit/autosave/**
: crash recovery directory

**/usr/local/share/pfaedit/*.ui**
: translations for the user interface

**/usr/local/share/doc/pfaedit/*.html**
: optional location for online documentation.

**/usr/local/share/pfaedit/*.cidmap**
: "encoding" files for Adobe's cid formats from [http://pfaedit.sourceforge.net/cidmaps.tgz](http://pfaedit.sourceforge.net/cidmaps.tgz)

## See Also

***[sfddiff](https://linux.die.net/man/1/sfddiff)** (1)*

The HTML version of the *pfaedit* manual, available online at:

[http://pfaedit.sourceforge.net/](http://pfaedit.sourceforge.net/)
[http://fontforge.sourceforge.net/](http://fontforge.sourceforge.net/).

## Note

**pfaedit** is changing its name to **fontforge.**

## Author

Copyright © 2000-2004 by George Williams ([gww@silcom.com](mailto:gww@silcom.com)). Original manual page by Tom Harvey, subsequently modified by George Williams. Heavily rewritten and modified to use standard **-man** (5)macros *by* R.P.C. *Rodgers* ([rodgers@nlm.nih.gov](mailto:rodgers@nlm.nih.gov)), *23* October *2002.*

## Bugs

Undoubtedly many, but unknown and ever changing. See

[http://pfaedit.sourceforge.net/#known-bugs](http://pfaedit.sourceforge.net/#known-bugs)
[http://fontforge.sourceforge.net/#known-bugs](http://fontforge.sourceforge.net/#known-bugs)
: for a current list.