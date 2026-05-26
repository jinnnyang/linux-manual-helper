---
title: "trror(2): Print LAM system error message - Linux man page"
source: "https://linux.die.net/man/2/trror"
---

# trror(2) - Linux man page

## Name

TRROR - Print LAM system error message.

## Synopsis

subroutine TRROR (strname)  
character strname*(*)

## Description

The most recent error message is displayed. Many LAM subroutines have an *ierror* argument that returns an error code. If *TRROR()* is invoked immediately after detecting an error condition from a LAM subroutine, the description corresponding to the *ierror* code will be displayed. The error message will be preceded by the contents of *strname* .

## Example

> ```
> call KENTR('app', 0, ierror)
> if (ierror .ne. 0) call TRROR('knit')
> ```