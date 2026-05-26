---
title: key(3) - Linux man page
source: "https://linux.die.net/man/3/key"
---

# key(3) - Linux man page

## Name

key - Array of flags indicating key state. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern volatile char key[KEY_MAX];**

## Description

Array of flags indicating the state of each key, ordered by scancode. Wherever possible these values will be updated asynchronously, but if keyboard_needs_poll() returns TRUE, you must manually call poll_keyboard() to update them with the current input state. The scancodes are defined in allegro/keyboard.h as a series of KEY_* constants (and are also listed below). For example, you could write:

```
if (key[KEY_SPACE])
   printf("Space is pressed\n");
```

Note that the array is supposed to represent which keys are physically held down and which keys are not, so it is semantically read-only.

These are the keyboard scancodes:

```
KEY_A ... KEY_Z,
KEY_0 ... KEY_9,
KEY_0_PAD ... KEY_9_PAD,
KEY_F1 ... KEY_F12,

KEY_ESC, KEY_TILDE, KEY_MINUS, KEY_EQUALS,
KEY_BACKSPACE, KEY_TAB, KEY_OPENBRACE, KEY_CLOSEBRACE,
KEY_ENTER, KEY_COLON, KEY_QUOTE, KEY_BACKSLASH,
KEY_BACKSLASH2, KEY_COMMA, KEY_STOP, KEY_SLASH,
KEY_SPACE,

KEY_INSERT, KEY_DEL, KEY_HOME, KEY_END, KEY_PGUP,
KEY_PGDN, KEY_LEFT, KEY_RIGHT, KEY_UP, KEY_DOWN,

KEY_SLASH_PAD, KEY_ASTERISK, KEY_MINUS_PAD,
KEY_PLUS_PAD, KEY_DEL_PAD, KEY_ENTER_PAD,

KEY_PRTSCR, KEY_PAUSE,

KEY_ABNT_C1, KEY_YEN, KEY_KANA, KEY_CONVERT, KEY_NOCONVERT,
KEY_AT, KEY_CIRCUMFLEX, KEY_COLON2, KEY_KANJI,

KEY_LSHIFT, KEY_RSHIFT,
KEY_LCONTROL, KEY_RCONTROL,
KEY_ALT, KEY_ALTGR,
KEY_LWIN, KEY_RWIN, KEY_MENU,
KEY_SCRLOCK, KEY_NUMLOCK, KEY_CAPSLOCK

KEY_EQUALS_PAD, KEY_BACKQUOTE, KEY_SEMICOLON, KEY_COMMAND
```

Finally, you may notice an 'odd' behaviour of the KEY_PAUSE key. This key only generates an interrupt when it is pressed, not when it is released. For this reason, Allegro pretends the pause key is a 'state' key, which is the only way to make it usable.

## See Also

***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[poll_keyboard](https://linux.die.net/man/3/poll_keyboard)** (3)* , ***[key_shifts](https://linux.die.net/man/3/key_shifts)** (3)*

## Referenced By

**[ex3d](https://linux.die.net/man/3/ex3d)** (3), **[excamera](https://linux.die.net/man/3/excamera)** (3), **[excustom](https://linux.die.net/man/3/excustom)** (3), **[exgui](https://linux.die.net/man/3/exgui)** (3), **[exjoy](https://linux.die.net/man/3/exjoy)** (3), **[exkeys](https://linux.die.net/man/3/exkeys)** (3), **[exlights](https://linux.die.net/man/3/exlights)** (3), **[exmidi](https://linux.die.net/man/3/exmidi)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[expackf](https://linux.die.net/man/3/expackf)** (3), **[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3), **[exsample](https://linux.die.net/man/3/exsample)** (3), **[exscn3d](https://linux.die.net/man/3/exscn3d)** (3), **[exspline](https://linux.die.net/man/3/exspline)** (3), **[exsprite](https://linux.die.net/man/3/exsprite)** (3), **[exstars](https://linux.die.net/man/3/exstars)** (3), **[extimer](https://linux.die.net/man/3/extimer)** (3), **[extruec](https://linux.die.net/man/3/extruec)** (3), **[keyboard_needs_poll](https://linux.die.net/man/3/keyboard_needs_poll)** (3)