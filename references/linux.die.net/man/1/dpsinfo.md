---
title: "dpsinfo(1): PostScript info - Linux man page"
source: "https://linux.die.net/man/1/dpsinfo"
---

# dpsinfo(1) - Linux man page

## Name

dpsinfo - Display PostScript Information

## Synopsis

**dpsinfo** [ **-display** *name* ] [ **-debug** ]

## Description

**Dpsinfo** is a utility for displaying information about the DPS extension present in an X server or provided by a client-side DPS agent. **Dpsinfo** will print out the version of the DPS protocol used, the language level and version of the underlying PS interpreter, as well as the set of font formats supported.

If **-debug** is specified, **dpsinfo** will print out all the PS code sent to the server.

## See Also

***X** (1)* , ***[xdpyinfo](https://linux.die.net/man/1/xdpyinfo)** (1)* , ***[dpsexec](https://linux.die.net/man/1/dpsexec)** (1)*

## Author

Juliusz Chroboczek

## Notes

PostScript and Display PostScript are trademarks of Adobe Systems Incorporated which may be registered in certain jurisdictions.