---
title: pnmflip(1) - Linux man page
source: "https://linux.die.net/man/1/pnmflip"
---

# pnmflip(1) - Linux man page

**pnmflip** was replaced in Netpbm 10.13 (December 2002) by **[pamflip](https://linux.die.net/man/1/pamflip)** (1).

**pamflip** is mostly backward compatible with **pnmflip** , but works on PAM images too.

One way **pamflip** is not backward compatible with **pnmflip** is that **pnmflip** lets you specify any number of basic flip options, whereas **pamflip** requires exactly one. ( **pamflip** provides the **-xform** option for requesting multiple transformations, though). Because of this incompatibility, **pnmflip** still exists as a separate program, and all it does is translate its options to **pamflip** style and run **pamflip** .

You should not make any new use of **pnmflip** and if you modify an existing use, you should upgrade to **pamflip** .