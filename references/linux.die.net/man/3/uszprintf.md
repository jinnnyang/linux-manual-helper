---
title: uszprintf(3) - Linux man page
source: "https://linux.die.net/man/3/uszprintf"
---

# uszprintf(3) - Linux man page

## Name

uszprintf - Writes formatted data into a buffer, specifying size. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int uszprintf(char *buf, int size, const char *format, ...);**

## Description

This function writes formatted data into the output buffer, whose length in bytes is specified by 'size' and which is guaranteed to be NULL terminated. Example:

```
char buffer[10];
int player_score;
...
uszprintf(buffer, sizeof(buffer), "Your score is: %d", player_score);
```

## Return Value

Returns the number of characters that would have been written without eventual truncation (like with usprintf), not including the terminating null character.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[usprintf](https://linux.die.net/man/3/usprintf)** (3)* , ***[uvszprintf](https://linux.die.net/man/3/uvszprintf)** (3)* , ***[exgui](https://linux.die.net/man/3/exgui)** (3)*

## Referenced By

**[textprintf_ex](https://linux.die.net/man/3/textprintf_ex)** (3)