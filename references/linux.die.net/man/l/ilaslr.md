---
title: "ilaslr(l): scans for its last non-zero row - Linux man page"
source: "https://linux.die.net/man/l/ilaslr"
---

# ilaslr(l) - Linux man page

## Name

ILASLR - scans A for its last non-zero row

## Synopsis

INTEGER FUNCTION

ILASLR(M, N, A, LDA)

IMPLICIT

NONE

INTEGER

M, N, LDA

REAL

A( LDA, * )

## Purpose

ILASLR scans A for its last non-zero row.

## Arguments

M (input) INTEGER

: The number of rows of the matrix A.

N (input) INTEGER
: The number of columns of the matrix A.

A (input) REAL array, dimension (LDA,N)
: The m by n matrix A.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,M).