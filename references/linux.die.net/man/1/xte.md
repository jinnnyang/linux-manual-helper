---
title: xte(1) - Linux man page
source: "https://linux.die.net/man/1/xte"
---

# xte(1) - Linux man page

## Name

xte - Generates fake input using the XTest extension

## Synopsis

**xte** *[options] commands...*

## Description

**xte** is a program that generates fake input using the XTest extension, more reliable than xse.

## Options

A summary of options is included below.

**-x display**
: Send commands to remote X server. Note that some commands may not work correctly unless the display is on the console, e.g. the display is currently controlled by the keyboard and mouse and not in the background. This seems to be a limitation of the XTest extension.

**--help, -h**
: Show summary of options.

## Commands

**key** *k*
: Press and release key k

**keydown "k"**
: Press key k down

**keyup** *k*
: Release key k

**str** *string*
: Do a bunch of key X events for each char in string

**mouseclick** *i*
: Click mouse button i

**mousemove** *x y*
: Move mouse to screen position x, y

**mousermove** *x y*
: Move mouse relative from current location by x, y

**mousedown** *i*
: Press mouse button i down

**mouseup** *i*
: Release mouse button i

**sleep** *x*
: Sleep x seconds

**usleep** *x*
: Usleep x microseconds

## Some Useful Keys

This keys are case sensitive.

Home  
Left  
Up  
Right  
Down  
Page_Up  
Page_Down  
End  
Return  
BackSpace  
Tab  
Escape  
Delete  
Shift_L  
Shift_R  
Control_L  
Control_R  
Meta_L  
Meta_R  
Alt_L

Alt_R

## See Also

***[pat2ppm](https://linux.die.net/man/1/pat2ppm)** (1)* , ***[patextract](https://linux.die.net/man/1/patextract)** (1)* , ***[png2pat](https://linux.die.net/man/1/png2pat)** (1)* , ***[rgb2pat](https://linux.die.net/man/1/rgb2pat)** (1)* , ***[visgrep](https://linux.die.net/man/1/visgrep)** (1)* .

## Author

**xte** was written by Steve Slaven <[bpk@hoopajoo.net](mailto:bpk@hoopajoo.net)>.

## Referenced By

**[xautomation](https://linux.die.net/man/7/xautomation)** (7)