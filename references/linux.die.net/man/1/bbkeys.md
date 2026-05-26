---
title: "bbkeys(1): general XWindow keygrabber - Linux man page"
source: "https://linux.die.net/man/1/bbkeys"
---

# bbkeys(1) - Linux man page

## Name

bbkeys - a general XWindow keygrabber

## Synopsis

**bbkeys** [ *OPTION* ]

## Description

**bbkeys** is the keygrabber for the blackbox window manager. **bbkeys** handles all keybindings and keyboard shortcuts for blackbox. It uses blackbox's Image classes for rendering its look and feel so that **bbkeys** will render itself to match whatever blackbox style is used. It is highly configurable either via the *bbconf* GUI utility or the (now deprecated) *bbkeysconf* GUI utility or by hand-editting bbkeys's config file.

## Usage

On startup, **bbkeys** reads *$HOME/.bbkeysrc* , which you can edit by hand or through *bbconf* or *bbkeysconf* . This is now configurable through a command-line switch as show in OPTIONS.

## Options

A summary of the options supported by **bbkeys** is included below.

**-d or --display** *<display name>*
: use alternate config file. (default is ~/.bbkeysrc)

**-D or --debug**
: print debugging information

**-c or --config** *<filename>*
: use alternate config file. (default is ~/.bbkeysrc)

**-v or --version**
: display version number and exit

**-h or --help**
: display help message

## Files

Default: *$datadir=/usr/local/share/*  
*$HOME/.bbkeysrc* maintains keybindings  
See ***[bbkeysrc](https://linux.die.net/man/5/bbkeysrc)** (5)*

## Version

0.9.0

## Bugs

This application is perfect and should solve all of your problems, up to and including male pattern baldness and world hunger. Should you, against all odds, find any bugs, please report them to the author.

## See Also

*****[bbkeysrc](https://linux.die.net/man/5/bbkeysrc)** (5)***

## Author

Jason 'vanRijn' Kasper <[vR@movingparts.net](mailto:vR@movingparts.net)> - bbkeys  
Jan Schaumann <[jschauma@netmeister.org](mailto:jschauma@netmeister.org)> - this man page

## Referenced By

**[blackbox](https://linux.die.net/man/1/blackbox)** (1)