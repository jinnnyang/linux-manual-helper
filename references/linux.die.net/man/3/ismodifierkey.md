---
title: "ismodifierkey(3): keysym classification macros - Linux man page"
source: "https://linux.die.net/man/3/ismodifierkey"
---

# ismodifierkey(3) - Linux man page

## Name

IsCursorKey, IsFunctionKey, IsKeypadKey, IsMiscFunctionKey, IsModifierKey, IsPFKey, IsPrivateKeypadKey - keysym classification macros

## Syntax

int IsCursorKey(KeySym *keysym* );

int IsFunctionKey(KeySym *keysym* );

int IsKeypadKey(KeySym *keysym* );

int IsMiscFunctionKey(KeySym *keysym* );

int IsModifierKey(KeySym *keysym* );

int IsPFKey(KeySym *keysym* );

int IsPrivateKeypadKey(KeySym *keysym* );

## Arguments

*keysym*

Specifies the KeySym that is to be tested.

## Description

The *IsCursorKey* macro returns *True* if the specified KeySym is a cursor key.

The *IsFunctionKey* macro returns *True* if the KeySym is a function key.

The *IsKeypadKey* macro returns *True* if the specified KeySym is a keypad key.

The *IsMiscFunctionKey* macro returns *True* if the specified KeySym is a miscellaneous function key.

The *IsModifierKey* macro returns *True* if the specified KeySym is a modifier key.

The *IsPFKey* macro returns *True* if the specified KeySym is a PF key.

The *IsPrivateKeypadKey* macro returns *True* if the specified KeySym is a vendor-private keypad key.

## See Also

**[xkbkeytypesforcoresymbols](https://linux.die.net/man/3/xkbkeytypesforcoresymbols)** (3), **[allplanes](https://linux.die.net/man/3/allplanes)** (3), **[blackpixelofscreen](https://linux.die.net/man/3/blackpixelofscreen)** (3), **[imagebyteorder](https://linux.die.net/man/3/imagebyteorder)** (3) *  
Xlib - C Language X Interface*