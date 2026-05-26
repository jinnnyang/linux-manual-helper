---
title: gsl-randist(1) - Linux man page
source: "https://linux.die.net/man/1/gsl-randist"
---

# gsl-randist(1) - Linux man page

## Name

gsl-randist - generate random samples from various distributions

## Synopsys

**gsl-randist seed n DIST param1 param2 [..]**

## Description

**gsl-randist** is a demonstration program for the GNU Scientific Library. It generates n random samples from the distribution DIST using the distribution parameters param1, param2, ...

## Example

Here is an example. We generate 10000 random samples from a Cauchy distribution with a width of 30 and histogram them over the range -100 to 100, using 200 bins.  
gsl-randist 0 10000 cauchy 30 | gsl-histogram -100 100 200 > histogram.dat

A plot of the resulting histogram will show the familiar shape of the Cauchy distribution with fluctuations caused by the finite sample size.

awk '{print $1, $3 ; print $2, $3}' histogram.dat | graph -T X

## See Also

*****[gsl](https://linux.die.net/man/3/gsl)** (3)*** , *****[gsl-histogram](https://linux.die.net/man/1/gsl-histogram)** (1)*** .

## Author

**gsl-randist** was written by James Theiler and Brian Gough. Copyright 1996-2000; for copying conditions see the GNU General Public Licence.

This manual page was added by the Dirk Eddelbuettel <[edd@debian.org](mailto:edd@debian.org)>, the Debian GNU/Linux maintainer for **GSL** .