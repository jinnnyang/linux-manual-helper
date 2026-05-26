---
title: "userinfo(1): graphical equivilient to chfn - Linux man page"
source: "https://linux.die.net/man/1/userinfo"
---

# userinfo(1) - Linux man page

## Name

userinfo - A graphical equivilient to chfn.

## Synopsis

**userinfo** [ *options* ]

## Description

**userinfo** is a graphical tool to allow users to conveniently change their finger information.

## Options

This program has no command line options of its own, but it does take the standard X program options like **-display** and such. See the ***X** (1)* man page for some of the common options.

## See Also

***[chfn](https://linux.die.net/man/1/chfn)** (1)* , ***[finger](https://linux.die.net/man/1/finger)** (1)* , ***[passwd](https://linux.die.net/man/5/passwd)** (5)*

## Bugs

Currently doesn't give feedback to the user when the helper fails. (things like incorrect passwords and such) The next iteration should fix this bug.

## Author

Otto Hammersmith <[otto@redhat.com](mailto:otto@redhat.com)>

## Referenced By

**[userhelper](https://linux.die.net/man/8/userhelper)** (8)