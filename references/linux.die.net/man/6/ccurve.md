---
title: "ccurve(6): self-similar linear fractals - Linux man page"
source: "https://linux.die.net/man/6/ccurve"
---

# ccurve(6) - Linux man page

## Name

ccurve - self-similar linear fractals.

## Synopsis

**ccurve** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-delay *number* ] [-pause *number* ] [-limit *number* ] [-fps]

## Description

Generates self-similar linear fractals, including the classic ''C Curve.''

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-delay *number***
: Delay. 0 - 60. Default: 1.

**-pause *number***
: Duration. 1 - 60. Default: 3.

**-limit *number***
: Density. 3 - 300000. Default: 200000.

**-fps**
: Display the current frame rate and CPU load.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 2002 by Rick Campbell. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Rick Campbell.