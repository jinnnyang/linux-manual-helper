---
title: cons.saver(8) - Linux man page
source: "https://linux.die.net/man/8/cons.saver"
---

# cons.saver(8) - Linux man page

## Name

cons.saver - general-purpose Linux console screen save and restore server

## Synopsis

```
cons.saver  TTY
```

## Description

Invoke this helper program with the Ctrl-o key combination to save and restore the user session on the screen.

## Options

cons.saver takes only one argument, the *TTY NAME* from which the system will save and restore.

## Security

Cons.saver does not need to be invoked by root. It only needs read and write access to /dev/vcsa*, which is a priviledged operation. You should create an unprivileged user, make cons.saver setuid to that user, and assure that all the vcsa* are owned by that user too.

## Author

Manpage written by Rodrigo Rubira Branco <[rrbranco@br.ibm.com](mailto:rrbranco@br.ibm.com)>

## See Also

**[mc](https://linux.die.net/man/1/mc)** (1), **mcserv** (8)