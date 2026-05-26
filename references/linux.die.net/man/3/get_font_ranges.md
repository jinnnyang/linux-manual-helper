---
title: get_font_ranges(3) - Linux man page
source: "https://linux.die.net/man/3/get_font_ranges"
---

# get_font_ranges(3) - Linux man page

## Name

get_font_ranges - Returns the number of character ranges in a font. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int get_font_ranges(FONT *f)**

## Description

Use this function to find out the number of character ranges in a font. You should query each of these ranges with get_font_range_begin() and get_font_range_end() to find out what characters are available in the font. Example:

```
FONT *f;
int range;
int n;
...

range =  get_font_ranges (f);
printf("The font has %d character ranges:\n", range);
for (n = 0; n < range; n++)
   printf("Range %d from 0x%03x - 0x%03x\n",
          get_font_range_begin(f, n),
          get_font_range_end(f, n));
```

## Return Value

Returns the number of continuous character ranges in a font, or -1 if that information is not available.

## See Also

***[get_font_range_begin](https://linux.die.net/man/3/get_font_range_begin)** (3)* , ***[get_font_range_end](https://linux.die.net/man/3/get_font_range_end)** (3)* , ***[transpose_font](https://linux.die.net/man/3/transpose_font)** (3)*