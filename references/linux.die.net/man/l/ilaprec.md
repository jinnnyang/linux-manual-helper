---
title: ilaprec(l) - Linux man page
source: "https://linux.die.net/man/l/ilaprec"
---

# ilaprec(l) - Linux man page

## Name

ILAPREC - subroutine translated from a character string specifying an intermediate precision to the relevant BLAST-specified integer constant

## Synopsis

INTEGER FUNCTION

ILAPREC( PREC )

CHARACTER

PREC

## Purpose

This subroutine translated from a character string specifying an intermediate precision to the relevant BLAST-specified integer constant. ILAPREC returns an INTEGER. If ILAPREC < 0, then the input is not a character indicating a supported intermediate precision. Otherwise ILAPREC returns the constant value corresponding to PREC.

## Arguments

Specifies the form of the system of equations: = 'S': Single  
= 'D': Double  
= 'I': Indigenous  
= 'X', 'E': Extra