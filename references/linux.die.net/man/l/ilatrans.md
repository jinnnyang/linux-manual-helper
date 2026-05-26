---
title: ilatrans(l) - Linux man page
source: "https://linux.die.net/man/l/ilatrans"
---

# ilatrans(l) - Linux man page

## Name

ILATRANS - subroutine translate from a character string specifying a transposition operation to the relevant BLAST-specified integer constant

## Synopsis

INTEGER FUNCTION

ILATRANS( TRANS )

CHARACTER

TRANS

## Purpose

This subroutine translates from a character string specifying a transposition operation to the relevant BLAST-specified integer constant. ILATRANS returns an INTEGER. If ILATRANS < 0, then the input is not a character indicating a transposition operator. Otherwise ILATRANS returns the constant value corresponding to TRANS.

## Arguments

Specifies the form of the system of equations: = 'N': No transpose  
= 'T': Transpose  
= 'C': Conjugate transpose