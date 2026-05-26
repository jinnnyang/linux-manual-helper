---
title: piklab(1) - Linux man page
source: "https://linux.die.net/man/1/piklab"
---

# piklab(1) - Linux man page

## Piklab

- IDE for PIC-microcontroller development.

## Synopsis

**piklab [Qt-options] [KDE-options] [file]**

**Piklab** is an integrated development environment for applications based on Microchip PIC and dsPIC microcontrollers similar to the MPLAB environment. It integrates with several compiler and assembler toolchains (like gputils, sdcc, c18) and with the simulator gpsim. It supports the most common programmers (serial, parallel, ICD2, Pickit2, PicStart+) and debuggers (ICD2).

## Options

These programs follow the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-h, --help**
: Show summary of options.

**-v, --version**
: Show version of program.

**--help-qt**
: Show Qt specific options

**--help-kde**
: Show KDE specific options

**--help-all**
: Show all options

**--author**
: Show author information

**--license**
: Show license information

**--**

End of options

## See Also

**[piklab-prog](https://linux.die.net/man/1/piklab-prog)** (1), **[piklab-hex](https://linux.die.net/man/1/piklab-hex)** (1), **[gputils](https://linux.die.net/man/1/gputils)** (1), **sdcc** (1).

## Authors

piklab was written by Nicolas Hadacek and many others, including:

* Alain Gibaud: author of Pikdev; main infrastructure; IDE interface; direct programmers; gputils integration. * Keith Baker: direct programmer support for 16F7X devices. * Xiaofan Chen: numerous tests of PICkit1/2 and ICD2 programmers. * Craig Franklin: author of gputils (disassembler and coff parser). * Manwlis Giannos: direct programmer support for PIC18FXX2/FXX8 devices. * Stephen Landamore: author of LPLAB (microchip command-line programmer). * Brian C. Lane: original code for direct programming. * Sébastion Laoût: author of Likeback. * Nestor A. Marchesini: tests of PicStart+ programmer. * Lorenz Mösenlechner and Matthias Kranz: USB support for ICD2 programmer. * Mirko Panciri: direct programmers with bidirectionnal buffers. * Sean A. Walberg: direct programmer support for 16F676/630 devices.

**Translations:** * Michele Petrecca: Italian translation. * Alain Portal: French translation. * Stefan von Halenbach: German translation. * Nagy Lázló: Hungarian translation.

## Copyright

This is free software. You may redistribute copies of it under the terms of the GNU General Public License

<[http://www.gnu.org/licenses/gpl.html](http://www.gnu.org/licenses/gpl.html)>. There is NO WARRANTY, to the extent permitted by law.

This manual page was written by Stefan <[vonHalenbach@users.sf.net](mailto:vonHalenbach@users.sf.net)>, for the Debian project (but may be used by others).