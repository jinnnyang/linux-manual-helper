---
title: mkbindic(1) - Linux man page
source: "https://linux.die.net/man/1/mkbindic"
---

# mkbindic(1) - Linux man page

## Name

mkbindic - Convert a text-form dictionary into a binary-form dictionary

## Synopsys

**mkbindic [-m | -s] [-name** *dicname* **] [-c** *version* **]** *textfile*

## Description

**mkbindic** creates a binary-form dictionary (with extension .cbd or *dicname* ) from a text-form dictionary *textfile* . With -c mkbindic creates old format dictionary. Current supported *version* s are 3.0 and 3.7.

## Example

```
% mkbindic user.ctd

 A binary-form dictionary user.cbd and a frequency dictionary
user.cld are created from a text-form dictionary user.ctd.
```

## Environment

TMPDIR

mkbindic uses the value of this variable for the working directory when it makes temporary files. The value defaults to /tmp if not specified.

## See Also

**[dicar](https://linux.die.net/man/1/dicar)** (1), **[dpbindic](https://linux.die.net/man/1/dpbindic)** (1)