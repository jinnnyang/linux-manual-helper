---
title: alert(3) - Linux man page
source: "https://linux.die.net/man/3/alert"
---

# alert(3) - Linux man page

## Name

alert - Displays a popup alert box. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int alert(const char *s1, *s2, *s3, const char *b1, *b2, int c1, c2);**

## Description

Displays a popup alert box, containing three lines of text (s1-s3), and with either one or two buttons. The text for these buttons is passed in 'b1' and 'b2' ('b2' may be NULL), and the keyboard shortcuts in 'c1' and 'c2' as ASCII value. Example:

```
if (!exists(CONFIG_FILE))
   alert(CONFIG_FILE, "not found.", "Using defaults.",
         "&Continue", NULL, 'c', 0);
```

## Return Value

Returns 1 or 2 depending on which button was clicked. If the alert is dismissed by pressing ESC when ESC is not one of the keyboard shortcuts, it treats it as a click on the second button (this is consistent with the common "Ok", "Cancel" alert).

## See Also

***[alert3](https://linux.die.net/man/3/alert3)** (3)* , ***[gui_fg_color](https://linux.die.net/man/3/gui_fg_color)** (3)* , ***[exgui](https://linux.die.net/man/3/exgui)** (3)* , ***[expackf](https://linux.die.net/man/3/expackf)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)*

## Referenced By

**[gui_text_list_proc](https://linux.die.net/man/3/gui_text_list_proc)** (3)