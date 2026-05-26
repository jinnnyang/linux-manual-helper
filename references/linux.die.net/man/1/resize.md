---
title: resize(1) - Linux man page
source: "https://linux.die.net/man/1/resize"
---

# resize(1) - Linux man page

## Name

resize - set TERMCAP and terminal settings to current xterm window size

## Synopsis

**resize** [ **-u** | **-c** ] [ **-s** [ *row col* ] ]

## Description

*Resize* prints a shell command for setting the TERM and TERMCAP environment variables to indicate the current size of *xterm* window from which the command is run. For this output to take effect, *resize* must either be evaluated as part of the command line (usually done with a shell alias or function) or else redirected to a file which can then be read in. From the C shell (usually known as */bin/csh* ), the following alias could be defined in the user's *.cshrc* :

```
%  alias rs AQset noglob; eval 'resize'AQ
```

After resizing the window, the user would type:

```
%  rs
```

Users of versions of the Bourne shell (usually known as */bin/sh* ) that don't have command functions will need to send the output to a temporary file and then read it back in with the ''.'' command:

```
$  resize > /tmp/out
$  . /tmp/out
```

## Options

The following options may be used with *resize* :

**-u**
: This option indicates that Bourne shell commands should be generated even if the user's current shell isn't */bin/sh* .

**-c**
: This option indicates that C shell commands should be generated even if the user's current shell isn't */bin/csh* .

**-s [ *rows columns* ]**
: 
  This option indicates that Sun console escape sequences will be used instead of the VT100-style *xterm* escape codes. If *rows* and *columns* are given, *resize* will ask the *xterm* to resize itself. However, the window manager may choose to disallow the change.
  
  Note that the Sun console escape sequences are recognized by XFree86 *xterm* and by *dtterm* . The *resize* program may be installed as *sunsize* , which causes makes it assume the **-s** option.
  
  The *rows* and *columns* arguments must appear last; though they are normally associated with the **-s** option, they are parsed separately.

## Files

/etc/termcap
: for the base termcap entry to modify.

~/.cshrc
: user's alias for the command.

## See Also

***[csh](https://linux.die.net/man/1/csh)** (1)* , ***[tset](https://linux.die.net/man/1/tset)** (1)* , ***[xterm](https://linux.die.net/man/1/xterm)** (1)*

## Authors

Mark Vandevoorde (MIT-Athena), Edward Moy (Berkeley)  
Copyright © 1984, 1985 by X Consortium  
See ***[x](https://linux.die.net/man/7/x)** (7)* for a complete copyright notice.

## Referenced By

**[aterm](https://linux.die.net/man/1/aterm)** (1), **[mrxvt](https://linux.die.net/man/1/mrxvt)** (1), **[rxvt](https://linux.die.net/man/1/rxvt)** (1), **[urxvt](https://linux.die.net/man/1/urxvt)** (1), **[urxvt-ml](https://linux.die.net/man/1/urxvt-ml)** (1), **[urxvt256c](https://linux.die.net/man/1/urxvt256c)** (1), **[urxvt256c-ml](https://linux.die.net/man/1/urxvt256c-ml)** (1)