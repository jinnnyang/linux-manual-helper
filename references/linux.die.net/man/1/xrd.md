---
title: "xrd(1): xrootd file/directory meta-data utility - Linux man page"
source: "https://linux.die.net/man/1/xrd"
---

# xrd(1) - Linux man page

## Name

xrd - xrootd file and directory meta-data utility

## Synopsis

```
xrd  [ host ] [ options ] [ command ]

 options : [ -DS  pname stringval ] [ -DI  pname numberval ] [ options ]
         [ -O  opaqueinfo ] [ -h ]
```

## Description

The **xrd** utility executes meta-data oriented operations (e.g., ls, mv, rm, etc.) on one or more xrootd servers. Usage synopsis can be displayed by typing " **xrd -h** ". Command help is available by invoking **xrd** with no command line options or parameters and then typing "help" in response to the input prompt.

## Options

**-DS** *pname stringval*

set the internal parameter *pname* with the string value *stringval* .
**-DI** *pname numberval*
set the internal parameter *pname* with the numeric value *numberval* .
**-O** *opaqueinfo*
add opaque information *opaqueinfo* to any path.
**-h** display usage information.

## Notes

See XrdClientConst.hh for a list of parameters. Documentation for all components associated with **xrd** can be found at [http://xrootd.org/docs.html](http://xrootd.org/docs.html)

## Diagnostics

Errors yield an error message and a non-zero exit status.

## License

License terms can be displayed by typing " **xrootd -H** ".

## Support Level

The **xrd** command is supported by the xrootd collaboration. Contact information can be found at

[http://xrootd.org/contact.html](http://xrootd.org/contact.html)