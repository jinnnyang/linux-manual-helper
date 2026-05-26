---
title: "ilazlr(l): scans for its last non-zero row - Linux man page"
source: "https://linux.die.net/man/l/ilazlr"
---

# ilazlr(l) - Linux man page

## Name

ILAZLR - scans A for its last non-zero row

## Synopsis

INTEGER FUNCTION

ILAZLR(M, N, A, LDA)

IMPLICIT

NONE

INTEGER

M, N, LDA

COMPLEX*16

A( LDA, * )

## Purpose

ILAZLR scans A for its last non-zero row.

## Arguments

M (input) INTEGER

: The number of rows of the matrix A.

N (input) INTEGER
: The number of columns of the matrix A.

A (input) COMPLEX*16 array, dimension (LDA,N)
: The m by n matrix A.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,M).