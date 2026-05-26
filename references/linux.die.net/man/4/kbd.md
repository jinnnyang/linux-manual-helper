---
title: "kbd(4): Keyboard input driver - Linux man pagetemu"
source: "https://linux.die.net/man/4/kbd"
---

# kbd(4) - Linux man page

## Name

kbd - Keyboard input driver

## Synopsis

```
Section InputDevice  Identifier idevname  Driver kbd  ...
EndSection
```

## Description

**kbd** is an Xorg input driver for keyboards. The driver supports the standard OS-provided keyboard interface, but these are currently only available to this driver module for Linux, BSD, and Solaris. This driver is the replacement for the built-in **keyboard** driver formerly included in Xorg.

The **kbd** driver functions as a keyboard input device.

## Configuration Details

Depending on the X server version in use, input device options may be set in either a xorg.conf file, an xorg.conf.d snippet, or in the configuration files read by the Hardware Abstraction Layer (HAL) daemon, ***hald** (1)* .

Please refer to ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* for general configuration details and for options that can be used with all input drivers. This section only covers configuration details specific to this driver.

The following driver **Options** are supported:

**Option Device** *string*
: Specify the keyboard device. Default: the OS's default console keyboard input source. Property: "Device Node" (read-only).

**Option Protocol** *string*
: Specify the keyboard protocol. Valid protocol types include:

> Standard, Xqueue.

> Not all protocols are supported on all platforms. Default: "Standard".

**Option XLeds** *ledlist*
: makes the keyboard LEDs specified in *ledlist* available for client use instead of their traditional function (Scroll Lock, Caps Lock and Num Lock). The numbers in the list are in the range 1 to 3. Default: empty list.

**Option XkbRules** *rules*
: specifies which XKB rules file to use for interpreting the **XkbModel** , **XkbLayout** , **XkbVariant** , and **XkbOptions** settings. Default: "base" for most platforms. If you use the "base" value then you can find listing of all valid values for these four options in the /usr/share/X11/xkb/rules/base.lst file.

**Option XkbModel** *modelname*
: specifies the XKB keyboard model name. Default: "pc105" for most platforms.

**Option XkbLayout** *layoutname*
: specifies the XKB keyboard layout name. This is usually the country or language type of the keyboard. Default: "us" for most platforms.

**Option XkbVariant** *variants*
: specifies the XKB keyboard variant components. These can be used to enhance the keyboard layout details. Default: not set.

**Option XkbOptions** *options*
: specifies the XKB keyboard option components. These can be used to enhance the keyboard behaviour. Default: not set.

For a list of available XKB options, see *****[xkeyboard-config](https://linux.die.net/man/7/xkeyboard-config)** (7)*** **.**

## Example

The following xorg.conf fragment ensures that user will be able to switch between *us* and *sk* layouts by pressing the "menu" key. The scroll lock LED shows which layout is currently active.

The **XkbVariant** option defines which variants of the two layouts should be used. In case of the *us* layout its default variant is used. In case of the *sk* layout its *qwerty* variant is used.

```
Section InputDevice
Identifier   "Generic Keyboard"
Driver       "kbd"
Option       "CoreKeyboard"
Option       "XkbRules"      "base"
Option       "XkbModel"      "pc105"
Option       "XkbLayout"     "us,sk"
Option       "XkbVariant"    ",qwerty"
Option       "XkbOptions"    "grp:menu_toggle,grp_led:scroll"
EndSection
```

## See Also

***[xorg](https://linux.die.net/man/1/xorg)** (1)* , ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* , ***[xserver](https://linux.die.net/man/1/xserver)** (1)* , ***[x](https://linux.die.net/man/7/x)** (7)* .

***hal** (7)* , ***[hald](https://linux.die.net/man/8/hald)** (8)* , ***fdi** (5)* .

***[xkeyboard-config](https://linux.die.net/man/7/xkeyboard-config)** (7)* .

## Referenced By

**[keyboard](https://linux.die.net/man/4/keyboard)** (4) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEA5T1tr2-X8W6EwndAPr8qQ&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTFUjvpSHsjOhel0Mv81-x34aJGLSN85F5-zUJsGbrl95VOocrkuvbqYvYnLYsOpZnAw9QJ8PINYiqHpxnckgmDsykukA)