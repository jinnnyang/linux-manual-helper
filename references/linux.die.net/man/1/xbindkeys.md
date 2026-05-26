---
title: "xbindkeys(1): grabbing keys program for X - Linux man pagetemu"
source: "https://linux.die.net/man/1/xbindkeys"
---

# xbindkeys(1) - Linux man page

## Name

xbindkeys - a grabbing keys program for X

## Synopsis

**xbindkeys** [ *options* ]

## Description

*XbindKeys* is a program that grab keys and mouse button events in X and starts associated shell command.

## Command Line Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJkMb4bWcHdgu0OttrxasPc&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTpaOD4MHIgrz_BJbtOxT8jq5lgeYu4FTs7YihIa4TGITFpa9KDSLIZiGDeoS8XvismyEW_i2QPUWhg3ohxojUG6qCCmg)

Available command line options are as follows:

**-d, --defaults**
: Print a default rc file

**-f, --file**
: Use an alternative rc file

**-h, --help**
: Short help on options plus version/author info.

**-X, --display**
: Set X display to use

**-v, --verbose**
: More information on xbindkeys when it run

**-k, --key**
: Identify one key pressed (useful to fill the configuration file)

**-mk, --multikey**
: Identify multi key pressed (useful to fill the configuration file)

**-g, --geometry**
: size and position of window with -k|-mk option

**-n, --nodaemon**
: don't start as daemon

If guile support have not been disabled:
**-dg, --defaults-guile**
: Print a default guile configuration file

**-fg, --file-guile**
: Use an alternative guile configuration file

## Xbindkeysrc

XBindKeys uses a configuration files. This file is $HOME/.xbindkeysrc, used only for one user. All whitespace is ignored in the files except for within the commands names double quotes.

The configuration file consists of commands names in double quotes, and associated keys in the next line.

Comments are started with a pound (#) and extend to the end of the line.

You can see a default file with the --defaults option or create a default $HOME/.xbindkeysrc with

```
'xbindkeys --defaults > $HOME/.xbindkeysrc'.
```

## Keysyms

The program expects combinations of keysyms to be used by using plus(+) characters to combine them together.

The format of a command line is:

```
"command to start &"
   associated key
```

To specify an associated key, you can use 'xbindkeys --key' or 'xbindkeys --multikey' and put one of the two lines in the configuration file.

A list of keys is in /usr/include/X11/keysym.h and in /usr/include/X11/keysymdef.h. The XK_ is not needed.

List of modifiers:

```
Release, Control, Shift, Mod1 (Alt), Mod2 (NumLock),
Mod3 (CapsLock), Mod4, Mod5 (Scroll).
```

The release modifier is not a standard X modifier, but you can use it if you want to catch release events instead of press events.

By defaults, xbindkeys does not pay attention with the modifiers NumLock, CapsLock and ScrollLock. Add the lines above in the configuration file, if you want to pay attention to them.

keystate_numlock = enable

```
keystate_capslock = enable
keystate_scrolllock= enable
```

## Examples

# control+shift+d starts an xterm (it's a comment)

```
"xterm"
  control+shift + q

# Menu key starts xbindkeys_show
"xbindkeys_show"
  Menu

# Control + mouse button 1 starts an xterm
"xterm"
  Control + b:1

# Control+Shift+a  release event starts rxvt
"rxvt"
  release+control+shift + a

# Control + mouse button 2 release event starts rxvt
"rxvt"
  Control + b:2 + Release
```

## Scheme Configuration Style

If the guile support have not been disabled, you can use an alternate configuration file written in scheme. xbindkeys read first the scheme configuration file, and if this file doesn't exist, it read the standard configuration file.

For more details, please see here

```
http://www.gnu.org/software/guile/guile.html

 Note: The guile configuration file is the prefered way if you have a non trivial
configuration like for example double click, timed click or keys combinations.

 The defaults is ~/.xbindkeysrc.scm

Use xbindkeys --defaults-guile for more details.

And xbindkeys --defaults-guile > ~/.xbindkeysrc.scm to use this method.
```

## Note

xbindkeys reload its configuration file each time it has changed. But if you want to force it reloading its configuration file, you can send a HUP signal:

killall -HUP xbindkeys

When HUP signal is send to xbindkeys, changes in $HOME/.xbindkeysrc takes effect only after moving mouse.

## Bugs

If you find a bug, please send a mail to <[hocwp@free.fr](mailto:hocwp@free.fr)>

## Homepage

```
http://hocwp.free.fr/xbindkeys
```

## Author

Philippe Brochard <[hocwp@free.fr](mailto:hocwp@free.fr)>

```
Marcello Mathias Herreshoff for the guile support <marcello@hummer.stanford.edu>
```

## Files

```
$HOME/.xbindkeysrc
        The users configuration file.

$HOME/.xbindkeysrc.scm
        The users configuration file in scheme style (if guile support have not been disabled).
```

## See Also

```
xbindkeys_show
     Utility for showing the actual keybinding with xbindkeys
  xmodmap (1x)
     Utility for modifying keymap & button mappings in X.
  xev (1x)
     Print contents of X events.
 /usr/include/X11/keysymdef.h
     X11 KeySym definitions.
```