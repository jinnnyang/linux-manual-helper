---
title: "colon(1): null utility - Linux man page"
source: "https://linux.die.net/man/1/colon"
---

# colon(1) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

colon - null utility

## Synopsis

**: [** *argument* **...]**

## Description

This utility shall only expand command *argument* s. It is used when a command is needed, as in the **then** condition of an **if** command, but nothing is to be done by the command.

## Options

None.

## Operands

See the DESCRIPTION.

## Stdin

Not used.

## Input Files

None.

## Environment Variables

None.

## Asynchronous Events

Default.

## Stdout

Not used.

## Stderr

The standard error shall be used only for diagnostic messages.

## Output Files

None.

## Extended Description

None.

## Exit Status

Zero.

## Consequences of Errors

Default.

*The following sections are informative.*

## Application Usage

None.

## Examples

> ```
> : ${X=abc}
> if     false
> then   :
> else   echo $X
> fi
> abc
> ```

As with any of the special built-ins, the null utility can also have variable assignments and redirections associated with it, such as:

> ```
> x=y : > z
> ```

which sets variable *x* to the value *y* (so that it persists after the null utility completes) and creates or truncates file **z** .

## Rationale

None.

## Future Directions

None.

## See Also

*Special Built-In Utilities*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .