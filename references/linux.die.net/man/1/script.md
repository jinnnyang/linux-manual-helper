---
title: "script(1): make typescript of terminal session - Linux man page"
source: "https://linux.die.net/man/1/script"
---

# script(1) - Linux man page

## Name

**script** - make typescript of terminal session

## Synopsis

**script** [ **-a** ] [ **-c** *COMMAND* ] [ **-f** ] [ **-q** ] [ **-t** ] [ *file* ]

: 
  ## Description

**Script** makes a typescript of everything printed on your terminal. It is useful for students who need a hardcopy record of an interactive session as proof of an assignment, as the typescript file can be printed out later with **lpr** (1).

If the argument *file* is given, **script** saves all dialogue in *file* . If no file name is given, the typescript is saved in the file *typescript* .

Options:

```
-a '        Append the output to  file  or  typescript , retaining the priorcontents.
```

: 
  **-c** *COMMAND*  
  Run the COMMAND rather than an interactive shell. This makes it easy for a script to capture the output of a program that behaves differently when its stdout is not a tty.
  
  **-f** ' Flush output after each write. This is nice for telecooperation: One person does 'mkfifo foo; script -f foo' and another can supervise real-time what is being done using 'cat foo'.
  
  **-q** ' Be quiet.
  
  **-t** ' Output timing data to standard error. This data contains two fields, separated by a space. The first field indicates how much time elapsed since the previous output. The second field indicates how many characters were output this time. This information can be used to replay typescripts with realistic typing and output delays.
  
  The script ends when the forked shell exits (a *control-D* to exit the Bourne shell ( **[sh](https://linux.die.net/man/1/sh)** (1)), and *exit* , *logout* or *control-d* (if *ignoreeof* is not set) for the C-shell, **[csh](https://linux.die.net/man/1/csh)** (1)).
  
  Certain interactive commands, such as **[vi](https://linux.die.net/man/1/vi)** (1), create garbage in the typescript file. **Script** works best with commands that do not manipulate the screen, the results are meant to emulate a hardcopy terminal.
  
  ## Environment

The following environment variable is utilized by **script** :

```
SHELL
```

: 
  If the variable SHELL exists, the shell forked by **script** will be that shell. If SHELL is not set, the Bourne shell is assumed. (Most shells set this variable automatically).
  
  ## See Also

**[csh](https://linux.die.net/man/1/csh)** (1) (for the *history* mechanism), **[scriptreplay](https://linux.die.net/man/1/scriptreplay)** (1).

## History

The **script** command appeared in 3.0BSD.

## Bugs

**Script** places **everything** in the log file, including linefeeds and backspaces. This is not what the naive user expects.

## Availability

The script command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

Linux July 30, 2000 Linux

## Referenced By

**[e2fsck](https://linux.die.net/man/8/e2fsck)** (8), **[e4fsck](https://linux.die.net/man/8/e4fsck)** (8), **[pty](https://linux.die.net/man/7/pty)** (7), **[sudoers](https://linux.die.net/man/5/sudoers)** (5), **[sudoreplay](https://linux.die.net/man/8/sudoreplay)** (8)