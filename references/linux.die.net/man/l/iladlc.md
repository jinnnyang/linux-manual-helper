---
title: "iladlc(l): scans for its last non-zero column - Linux man page"
source: "https://linux.die.net/man/l/iladlc"
---

# iladlc(l) - Linux man page

## Name

ILADLC - scans A for its last non-zero column

## Synopsis

INTEGER FUNCTION

ILADLC(M, N, A, LDA)

IMPLICIT

NONE

INTEGER

M, N, LDA

DOUBLE

PRECISION A( LDA, * )

## Purpose

ILADLC scans A for its last non-zero column.

## Arguments

M (input) INTEGER

: The number of rows of the matrix A.

N (input) INTEGER
: The number of columns of the matrix A.

A (input) DOUBLE PRECISION array, dimension (LDA,N)
: The m by n matrix A.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,M).