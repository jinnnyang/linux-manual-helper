---
title: "locale(1): locale-specific info - Linux man page"
source: "https://linux.die.net/man/1/locale"
---

# locale(1) - Linux man page

## Name

locale - Get locale-specific information.

## Synopsis

**locale [** -a │ -m **]**

**locale [** -ck **]** *name* ...

## Description

The *locale* program writes information about the current locale environment, or all locales, to standard output.

When invoked without arguments, *locale* summarizes the current locale environment for each locale category defined by the LC_* environment variables.

**-a** , **--all-locales**

```
Write names of available locales.
```

**-m** , **--charmaps**

```
Write names of available charmaps.
```

**Output Format:**

**-c** , **--category-name**

```
Write names of selected categories.
```

**-k** , **--keyword-name**

```
Write names and values of selected keywords.
```

## Environment Variables

LC_CTYPE

```
Character classification and case conversion.
```

LC_COLLATE

```
Collation order.
```

LC_TIME

```
Date and time formats.
```

LC_NUMERIC

```
Non-monetary numeric formats.
```

LC_MONETARY

```
Monetary formats.
```

LC_MESSAGES

Formats of informative and diagnostic messages and interactive responses.

## Author

*locale* is written by Ulrich Drepper for the GNU C Library.

This manpage is written by Joel Klecker <[espy@debian.org](mailto:espy@debian.org)> for the Debian GNU/Linux system.

## Referenced By

**[charmap](https://linux.die.net/man/5/charmap)** (5), **[convmv](https://linux.die.net/man/1/convmv)** (1), **[koi8rxterm](https://linux.die.net/man/1/koi8rxterm)** (1), **[locale](https://linux.die.net/man/5/locale)** (5), **[locale](https://linux.die.net/man/7/locale)** (7), **[localeconv](https://linux.die.net/man/3/localeconv)** (3), **[localedef](https://linux.die.net/man/1/localedef)** (1), **[nl_langinfo](https://linux.die.net/man/3/nl_langinfo)** (3), **[scribus](https://linux.die.net/man/1/scribus)** (1), **[setlocale](https://linux.die.net/man/3/setlocale)** (3), **[sysconf](https://linux.die.net/man/3/sysconf)** (3), **[uxterm](https://linux.die.net/man/1/uxterm)** (1), **[wcd](https://linux.die.net/man/1/wcd)** (1), **[x](https://linux.die.net/man/7/x)** (7), **[xcin](https://linux.die.net/man/1/xcin)** (1)