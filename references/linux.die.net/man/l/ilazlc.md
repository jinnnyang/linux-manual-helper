---
title: "ilazlc(l): scans for its last non-zero column - Linux man page"
source: "https://linux.die.net/man/l/ilazlc"
---

# ilazlc(l) - Linux man page

## Name

ILAZLC - scans A for its last non-zero column

## Synopsis

INTEGER FUNCTION

ILAZLC(M, N, A, LDA)

IMPLICIT

NONE

INTEGER

M, N, LDA

COMPLEX*16

A( LDA, * )

## Purpose

ILAZLC scans A for its last non-zero column.

## Arguments

M (input) INTEGER

: The number of rows of the matrix A.

N (input) INTEGER
: The number of columns of the matrix A.

A (input) COMPLEX*16 array, dimension (LDA,N)
: The m by n matrix A.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,M).