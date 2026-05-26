---
title: "gneutronica(1): MIDI drum machine application - Linux man page"
source: "https://linux.die.net/man/1/gneutronica"
---

# gneutronica(1) - Linux man page

## Name

gneutronica - a MIDI drum machine application

## Synopsis

**gneutronica [ -d outputdevice ] [ -i inputdevice ] [ -k drumkit ] [ -m ]**

## Description

Gneutronica is an application for creating and playing back drum tracks to MIDI devices, typically keyboards, drum machines or other sound modules. It provides flexible tempo control allowing for tempo changes at measure boundaries, specification of arbitrary measure length (in beats) and allows for arbitrary placement of notes,

**-d device**
: Specify the device file to which MIDI commands are sent. (e.g. a percussion sound module, or a softsynth.) The default is /dev/snd/midi1.

**-i inputdevice**
: Specify the device file from which MIDI commands are read. (e.g. a MIDI input device of some sort, a keyboard or drum pad, for instance.) Probably something like /dev/snd/MIDIC?D0

**-k drumkit**
: Specify a drumkit file. There are a number of drumkit files included with gneutronica in /usr/local/share/gneutronica/drumkits corresponding to various devices, or you may create your own drumkit files for your particular devices.

**-m**
: Do not maximize the windows at startup. By default, the windows are maximized to occupy the entire screen. (You can switch between the two windows with alt-tab, or whatever method your window manager provides for this purpose.)

## Files

/dev/snd/midi* /usr/local/share/gneutronica/drumkits/* /tmp/zzz.gdt

## Author

Written by Stephen M. Cameron

## Reporting Bugs

Report bugs to <[smcameron@users.sourceforge.net](mailto:smcameron@users.sourceforge.net)>.

## Copyright

Copyright © 2005,2006 Stephen M. Cameron.  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

The full documentation for **gneutronica** is maintained as an HTML file. **pointing your browser to file:///usr/local/share/gneutronica/documentation/gneutronica.html** should give you access to the complete manual, such as it is.