---
title: spmvtest5(1) - Linux man page
source: "https://linux.die.net/man/1/spmvtest5"
---

# spmvtest5(1) - Linux man page

## Name

spmvtest5 - SpMV kernel benchmark for specified matrix storage format

## Synopsis

**spmvtest5** *matrix_filename matrix_type iter* [ *block* ]

## Description

This program inputs the matrix data from *matrix_filename* and compute the multiply of the matrix with *matrix_type* and a vector (1, ..., 1)^T. The FLOPS performance is measured as the average of *iter* iterations. The Matrix Market format is supported for *matrix_filename* . If necessary, the block size of the BSR and BSC formats can be specified by *block* . See Lis User Manual for more information.

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: An error occurred

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)* , ***[lsolve](https://linux.die.net/man/1/lsolve)** (1)* , ***[esolve](https://linux.die.net/man/1/esolve)** (1)* , ***[spmvtest1](https://linux.die.net/man/1/spmvtest1)** (1)* , ***[spmvtest2](https://linux.die.net/man/1/spmvtest2)** (1)* , ***[spmvtest3](https://linux.die.net/man/1/spmvtest3)** (1)* , ***[spmvtest4](https://linux.die.net/man/1/spmvtest4)** (1)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)  
[http://math.nist.gov/MatrixMarket/](http://math.nist.gov/MatrixMarket/)