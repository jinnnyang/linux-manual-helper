---
title: xkbsetmodactionvmods(3) - Linux man page
source: "https://linux.die.net/man/3/xkbsetmodactionvmods"
---

# xkbsetmodactionvmods(3) - Linux man page

## Name

XkbSetModActionVMods - Sets the vmods1 and vmods2 fields of act using the vmods format of an Xkb modifier description

## Synopsis

**void XkbSetModActionVMods (XkbAction** *act* **, unsigned short** *vmods* **);**

## Arguments

*- act*

action in which to set vmods
*- vmods*
: virtual mods to set

## Description

*XkbSetModActionVMods* sets the *vmods1* and *vmods2* fields of *act* using the *vmods* format of an Xkb modifier description.

## Notes

Despite the fact that the first parameter of these two macros is of type XkbAction, these macros may be used only with Actions of type XkbModAction and XkbISOAction.