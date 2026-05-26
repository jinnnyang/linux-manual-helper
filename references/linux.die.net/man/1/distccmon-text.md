---
title: distccmon-text(1) - Linux man page
source: "https://linux.die.net/man/1/distccmon-text"
---

# distccmon-text(1) - Linux man page

## Name

distccmon-text - Displays current compilation jobs in text form.

## Syntax

distccmon-text [DELAY]

## Description

Displays current compilation jobs in text form. distccmon-text must be run on the client machine, with the same setting for *DISTCC_DIR* (or home directory) as the user running the distcc client.

## Options

**DELAY**
: repeatedly updates after *delay* (fractional) seconds.

## Output Format

The output of distccmon-text contains one line for each job currently being compiled. Each line contains the following columns:

*PID*
: ID of the distcc client process.

*STATE*
: Identifies the phase of operation. In order these may be "Startup", "Blocked", "Connected", "Preprocess", "Conect", "Send", "Receive" and "Done".

*FILE*
: The input filename, if known.

*HOST[SLOT]*
: The compile hostname. May be followed in square brackets by the slot index for that host.

When a delay is specified, each block of output is terminated by a blank line.

## Examples

To display currently active jobs (updated every second):

distccmon-text 1

To display the status once:

distccmon-text

## Authors

distcc was written by Martin Pool <[mbp@sourcefrog.net](mailto:mbp@sourcefrog.net)>, with the co-operation of many scholars including Wayne Davison, Frerich Raabe, Dimitri Papadopoulos and others noted in the NEWS file. Please report bugs to <[distcc@lists.samba.org](mailto:distcc@lists.samba.org)>.

## See Also

***[distccd](https://linux.die.net/man/1/distccd)** (1)* , ***[ccache](https://linux.die.net/man/1/ccache)** (1)* , ***[gcc](https://linux.die.net/man/1/gcc)** (1)* , ***[make](https://linux.die.net/man/1/make)** (1)* [http://code.google.com/p/distcc/](http://code.google.com/p/distcc/) [http://ccache.samba.org/](http://ccache.samba.org/)