---
title: "xkbevd(1): XKB event daemon - Linux man pagetemu"
source: "https://linux.die.net/man/1/xkbevd"
---

# xkbevd(1) - Linux man page

## Name

xkbevd - XKB event daemon

## Synopsis

**xkbevd** [ options ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECvXwlVNvZoedsk7iLqcJI8&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR4hOKeo5OgTP7GR_VVymBWqXLB0vhMNm3YhVoikihv3uMIVo9NopswXfUvH7NrI63eeWP8XQ_VcejJRUI1ukwK6Stttw)

This command is very raw and is therefore only partially implemented; we present it here as a rough prototype for developers, not as a general purpose tool for end users. Something like this might make a suitable replacement for xev; I'm not signing up, mind you, but it's an interesting idea.

The *xkbevd* event daemon listens for specified XKB events and executes requested commands if they occur. The configuration file consists of a list of event specification/action pairs and/or variable definitions.

An event specification consists of a short XKB event name followed by a string or identifier which serves as a qualifier in parentheses; empty parenthesis indicate no qualification and serve to specify the default command which is applied to events which do not match any of the other specifications. The interpretation of the qualifier depends on the type of the event: Bell events match using the name of the bell, message events match on the contents of the message string and slow key events accept any of *press* , *release* , *accept* , or *reject* . No other events are currently recognized.

An action consists of an optional keyword followed by an optional string argument. Currently, *xkbev* recognizes the actions: *none* , *ignore* , *echo* , *printEvent* , *sound* , and *shell* . If the action is not specified, the string is taken as the name of a sound file to be played unless it begins with an exclamation point, in which case it is taken as a shell command.

Variable definitions in the argument string are expanded with fields from the event in question before the argument string is passed to the action processor. The general syntax for a variable is either $ *cP or $(* str), where *c* is a single character and *str* is a string of arbitrary length. All parameters have both single-character and long names.

The list of recognized parameters varies from event to event and is too long to list here right now. This is a developer release anyway, so you can be expected to look at the source code (evargs.c is of particular interest).

The *ignore* , *echo* , *printEvent* , *sound* ,and *shell* actions do what you would expect commands named *ignore* , *echo* , *printEvent* , *sound* , and *shell* to do, except that the sound command has only been implemented and tested for SGI machines. It launches an external program right now, so it should be pretty easy to adapt, especially if you like audio cues that arrive about a half-second after you expect them.

The only currently recognized variables are *soundDirectory* and *soundCmd* . I'm sure you can figure out what they do.

## Options

**-help**
: Prints a usage message that is far more up-to-date than anything in this man page.

**-cfg *file***
: Specifies the configuration file to read. If no configuration file is specified, *xkbevd* looks for ~/.xkb/xkbevd.cf and $(LIBDIR)/xkb/xkbevd.cf in that order.

**-sc *cmd***
: Specifies the command used to play sounds.

**-sd *directory***
: Specifies a top-level directory for sound files.

**-display *display***
: Specifies the display to use. If not present, *xkbevd* uses $DISPLAY.

**-bg**
: Tells *xkbevd* to fork itself (and run in the background).

**-synch**
: Forces synchronization of all X requests. Slow.

**-v**
: Print more information, including debugging messages. Multiple specifications of *-v* cause more output, to a point.

## See Also

***[x](https://linux.die.net/man/7/x)** (7)*

## Copyright

Copyright 1995, Silicon Graphics Computer Systems Copyright 1995, 1998 The Open Group  
See ***[x](https://linux.die.net/man/7/x)** (7)* for a full statement of rights and permissions.

## Author

Erik Fortune, Silicon Graphics