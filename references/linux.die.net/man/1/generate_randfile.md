---
title: "generate_randfile(1): make file of random data - Linux man page"
source: "https://linux.die.net/man/1/generate_randfile"
---

# generate_randfile(1) - Linux man page

## Name

**generate_randfile** - a program to generate a file of random data

## Synopsis

**generate_randfile** [ **-s** seed] [ **-f** file] **count**

## Description

Produces a file comprised of random integers in network-byte-order from the ***[rand](https://linux.die.net/man/3/rand)** (3)* library call.

## Options

**-s**
: the seed to use to create the random numbers.

**-f**
: the file to create for writing the output (default is to use standard output).

**count**
: the number of integers to write.

## See Also

***[rand](https://linux.die.net/man/3/rand)** (3)*

## Author

These programs were written by Russell Coker <[russell@coker.com.au](mailto:russell@coker.com.au)>. May be freely used and distributed without restriction.

## Availability

The source is available from [http://www.coker.com.au/bonnie](http://www.coker.com.au/bonnie)++ .

See [http://etbe.coker.com.au/category/benchmark](http://etbe.coker.com.au/category/benchmark) for further information.