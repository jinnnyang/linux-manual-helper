---
title: "doveadm-help(1): doveadm commands - Linux man page"
source: "https://linux.die.net/man/1/doveadm-help"
---

# doveadm-help(1) - Linux man page

## Name

doveadm-help - Show information about doveadm commands

## Synopsis

**doveadm** [ **-Dv** ] **help** [ *command* ]

## Description

With no *command* argument given, **doveadm help** will print:

*

the synopsis for the most of the **[doveadm](https://linux.die.net/man/1/doveadm)** (1) commands.

*

groups of commands, e.g. **log** or **mailbox** .
When the name of a *command* (or a group) was given, it will show the man page for that command.

## Options

Global **[doveadm](https://linux.die.net/man/1/doveadm)** (1) *options* :

**-D**

Enables verbosity and debug messages.

**-v**

Enables verbosity, including progress counter.

## Reporting Bugs

Report bugs, including *doveconf -n* output, to the Dovecot Mailing List <[dovecot@dovecot.org](mailto:dovecot@dovecot.org)>. Information about reporting bugs is available at: [http://dovecot.org/bugreport.html](http://dovecot.org/bugreport.html)

## See Also

**[doveadm](https://linux.die.net/man/1/doveadm)** (1)