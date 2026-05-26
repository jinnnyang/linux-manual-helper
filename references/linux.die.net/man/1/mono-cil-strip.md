---
title: mono-cil-strip(1) - Linux man page
source: "https://linux.die.net/man/1/mono-cil-strip"
---

# mono-cil-strip(1) - Linux man page

## Name

Mono CIL strip

## Synopsis

**mono-cil-strip assembly [output-assembly]**

## Description

mono-cil-strip is a tool which takes an assembly, and empty its method bodies. This is useful to reduce an assembly size when an assembly has already been compiled using Mono's Ahead Of Time compiler (AOT), where the CIL code is no longer necessary, but the metadata still is.

## Copyright

Copyright © 2008 Novell, Inc ([http://www.novell.com](http://www.novell.com/))

## Mailing Lists

Mailing lists are listed at [http://www.mono-project.com/Mailing_Lists](http://www.mono-project.com/Mailing_Lists)

## License

mono-cil-strip is licensed under the MIT/X11 license. Please read the accompayning MIT.X11 file for details.

## See Also

*****[monolinker](https://linux.die.net/man/1/monolinker)** (1)*** **, ***[mkbundle](https://linux.die.net/man/1/mkbundle)** (1)* , ***[mono](https://linux.die.net/man/1/mono)** (1)* , ***[mcs](https://linux.die.net/man/1/mcs)** (1)* .**