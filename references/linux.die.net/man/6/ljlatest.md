---
title: ljlatest(6) - Linux man page
source: "https://linux.die.net/man/6/ljlatest"
---

# ljlatest(6) - Linux man page

## Name

ljlatest - prints the most recent public posts on livejournal.com.

## Synopsis

**ljlatest** [--verbose] [--columns *N* ]

## Description

The *ljlatest* script reads the most recent public posts made to livejournal.com, and prints them on stdout, after doing a rudimentary conversion of HTML to plain text.

This script is just a wrapper around

```
xscreensaver-text \
  --url http://www.livejournal.com/stats/latest-rss.bml
```

As of XScreenSaver 4.21, you can just use use above URL in the "Text URL" field on the "Advanced" tab in **[xscreensaver-demo](https://linux.die.net/man/1/xscreensaver-demo)** (1).

## Bugs

This program makes it seem like morons have invaded your screen saver.

The output is always ISO-8859-1, regardless of locale.

## See Also

[http://www.livejournal.com/](http://www.livejournal.com/), **[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1), **[xscreensaver-text](https://linux.die.net/man/1/xscreensaver-text)** (1), **fortune** (1), **phosphor** (6x), **apple2** (6x), **starwars** (6x), **fontglide** (6x), **dadadodo** (1), **webcollage** (6x), **[driftnet](https://linux.die.net/man/1/driftnet)** (1) **EtherPEG** , **EtherPeek**

## Copyright

Copyright © 2003, 2005 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Jamie Zawinski <[jwz@jwz.org](mailto:jwz@jwz.org)>, 30-Aug-2003.