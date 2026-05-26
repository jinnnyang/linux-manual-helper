---
title: octave(1) - Linux man page
source: "https://linux.die.net/man/1/octave"
---

# octave(1) - Linux man page

## Name

octave - A high-level interactive language for numerical computations.

## Synopsis

**octave** [ *options* ]... [ *file* ]

## Description

Octave is a high-level language, primarily intended for numerical computations. It provides a convenient command line interface for solving linear and nonlinear problems numerically.

## Options

The complete set of command-line options for **octave** is available by running the following command from the shell.

```
octave --help
```

## Documentation

The primary documentation for Octave is written using Texinfo, the GNU documentation system, which allows the same source files to be used to produce on-line and printed versions of the manual.

You can read the on-line copy of the Octave documentation by issuing the following command from within **octave** .

```
octave:1> doc
```

The Info files may also be read with a stand-alone program such as **info** or **xinfo** . HTML, Postscript, or PDF versions of the documentation are installed on many systems as well.

## Bugs

The Octave project maintains a bug tracker at [http://bugs.octave.org](http://bugs.octave.org/). Before submitting a new item please read the instructions at [http://www.octave.org/bugs.html](http://www.octave.org/bugs.html) on how to submit a useful report.

## Files

Upon startup Octave looks for four initialization files. Each file may contain any number of valid Octave commands.

*octave-home* /share/octave/site/m/startup/octaverc
: Site-wide initialization file which changes options for all users. *octave-home* is the directory where Octave was installed such as **/usr/local** .

*octave-home* /share/octave/ *version* /m/startup/octaverc
: Site-wide initialization file for Octave version *version* .

~/.octaverc
: 
  User's personal initialization file. .
  
  - Project-specific initialization file located in the current directory.
  
  ## Author
  
  John W. Eaton <[jwe@octave.org](mailto:jwe@octave.org)>
  
  ## Referenced By
  
  **[mkoctfile](https://linux.die.net/man/1/mkoctfile)** (1), **[octave-bug](https://linux.die.net/man/1/octave-bug)** (1), **[octave-config](https://linux.die.net/man/1/octave-config)** (1), **[pamtooctaveimg](https://linux.die.net/man/1/pamtooctaveimg)** (1), **[sox](https://linux.die.net/man/1/sox)** (1), **[soxformat](https://linux.die.net/man/7/soxformat)** (7)