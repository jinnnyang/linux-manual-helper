---
title: "irunner(1): interactive runner interface - Linux man page"
source: "https://linux.die.net/man/1/irunner"
---

# irunner(1) - Linux man page

## Name

**irunner - interactive runner interface**

## Synopsis

```
irunner  [ options ]  file_to_run
```

## Description

irunner is an interface to the various interactive runners available in IPython's **irunner** module.

The already implemented runners are listed below; adding one for a new program is a trivial task, see the source for examples.

## Options

**-h, --help**

: show this help message and exit

**--ipython**
: IPython interactive runner (default).

**--python**
: Python interactive runner.

**--sage**

SAGE interactive runner.

## Example

irunner.py --python -- --help will pass --help to the python runner. Similarly, irunner.py --ipython -- --interact script.ipy

## See Also

****[ipython](https://linux.die.net/man/1/ipython)** (1)**

## Author

**irunner** is an extension of Ken Schutte <kschutte-AT-csail.mit.edu>'s script contributed on the ipython-user list: [http://scipy.net/pipermail/ipython-user/2006-May/001705.html](http://scipy.net/pipermail/ipython-user/2006-May/001705.html)

This manual page was written by Bernd Zeimetz <[bernd@bzed.de](mailto:bernd@bzed.de)>, for the Debian project (but may be used by others). Modified by Fernando Perez <[Fernando.Perez@berkeley.edu](mailto:Fernando.Perez@berkeley.edu)> for inclusion in IPython.