---
title: userpasswd(1) - Linux man page
source: "https://linux.die.net/man/1/userpasswd"
---

# userpasswd(1) - Linux man page

## Name

userpasswd - A graphical tool to allow users to change their passwords.

## Synopsis

**userpasswd** [ *options* ]

## Description

**userpasswd** is a graphical tool to allow users to easily change their passwords. Aside from being a nice GUI frontend, this program does the right thing when the pam configuration has changed.

## Options

This program has no command line options of its own, but it does take the standard X program options like **-display** and such. See the ***X** (1)* man page for some of the common options.

## See Also

***[userhelper](https://linux.die.net/man/8/userhelper)** (8)*

## Bugs

No known bugs, but compatability with bizarre changes in the pam configuration have not been tested aggressively. If you have a non-standard pam configuration, I'd be interested to hear whether it worked and what kind of configuration you have.

## Author

Otto Hammersmith <[otto@redhat.com](mailto:otto@redhat.com)>