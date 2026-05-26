---
title: gnome-dictionary(1) - Linux man page
source: "https://linux.die.net/man/1/gnome-dictionary"
---

# gnome-dictionary(1) - Linux man page

## Name

gnome-dictionary - Look up words on dictionaries

## Synopsis

```
gnome-dictionary
gnome-dictionary [options]
```

or select **Dictionary** from the **Accessories** submenu of the Applications menu.

## Description

**GNOME Dictionary** provides dictionary definitions of words, using a dictionary source.

For full documentation see the **GNOME Dictionary** online help.

## Options

**--look-up** *word*
: Looks up the specified word using the pre-defined dictionary source.

**-s** *source or* **--source** *source*
: Uses the specified source for looking up words. This does not affect the global settings.

**-l** or **--list-sources**
: Lists all the sources available.

**-n** or **--no-window**
: Using this switch with the --look-up will print the definitions found on the console without launching the GUI.

**--help**
: Display help information.

## Configuration

All the configuration is handled using GConf.

## Author

**GNOME Dictionary** was originally written by Spiros Papadimitriou (<spapadim+@cs.cmu.edu>), Mike Hughes (<[mfh@psilord.com](mailto:mfh@psilord.com)>) and Bradford Hovinen (<[hovinen@udel.edu](mailto:hovinen@udel.edu)>).

Emmanuele Bassi (<[ebassi@gmail.com](mailto:ebassi@gmail.com)>) rewrote it from scratch.

This manual page was originally written by Jochen Voss <[voss@mathematik.uni-kl.de](mailto:voss@mathematik.uni-kl.de)>.

## See Also

***[dict](https://linux.die.net/man/1/dict)** (1)* , ***[dictd](https://linux.die.net/man/8/dictd)** (8)* , ***[http://www.dict.org/](http://www.dict.org/)** ,* **RFC 2229**

## Referenced By

**[stardict](https://linux.die.net/man/1/stardict)** (1)