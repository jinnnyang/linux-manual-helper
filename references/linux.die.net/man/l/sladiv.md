---
title: sladiv(l) - Linux man page
source: "https://linux.die.net/man/l/sladiv"
---

# sladiv(l) - Linux man page

## Name

SLADIV - performs complex division in real arithmetic a + i*b p + i*q = --------- c + i*d The algorithm is due to Robert L

## Synopsis

SUBROUTINE SLADIV(

A, B, C, D, P, Q )

REAL

A, B, C, D, P, Q

## Purpose

SLADIV performs complex division in real arithmetic in D. Knuth, The art of Computer Programming, Vol.2, p.195

## Arguments

A (input) REAL

: B (input) REAL C (input) REAL D (input) REAL The scalars a, b, c, and d in the above expression.

P (output) REAL
: Q (output) REAL The scalars p and q in the above expression.