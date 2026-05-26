---
title: "ilaclr(l): scans for its last non-zero row - Linux man page"
source: "https://linux.die.net/man/l/ilaclr"
---

# ilaclr(l) - Linux man page

## Name

ILACLR - scans A for its last non-zero row

## Synopsis

INTEGER FUNCTION

ILACLR(M, N, A, LDA)

IMPLICIT

NONE

INTEGER

M, N, LDA

COMPLEX

A( LDA, * )

## Purpose

ILACLR scans A for its last non-zero row.

## Arguments

M (input) INTEGER

: The number of rows of the matrix A.

N (input) INTEGER
: The number of columns of the matrix A.

A (input) COMPLEX array, dimension (LDA,N)
: The m by n matrix A.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,M).