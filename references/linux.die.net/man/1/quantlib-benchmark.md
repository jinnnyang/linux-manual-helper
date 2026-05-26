---
title: quantlib-benchmark(1) - Linux man page
source: "https://linux.die.net/man/1/quantlib-benchmark"
---

# quantlib-benchmark(1) - Linux man page

## Name

quantlib-benchmark - performance benchmark executable for QuantLib

## Synopsis

**quantlib-benchmark**

## Description

**quantlib-benchmark** is created at compile-time from the *QuantLib* sources using the **oost test framework** tools. It measures the performance of a preselected set of numerically intensive test cases. The overall QuantLib Benchmark Index is given by the average performance in mflops. The number of floating point operations of a given test case was measured using the perfex library, see [http://user.it.uu.se/~mikpe/linux/perfctr](http://user.it.uu.se/~mikpe/linux/perfctr).

## See Also

The source code in the *test-suite* directory of the *QuantLib* sources, the QuantLib documentation and website at [http://quantlib.org](http://quantlib.org/) and the Boost documentation and website at [http://www.boost.org](http://www.boost.org/).

## Authors

The QuantLib Group (see *Authors.txt* ).

This manual page was added by Dirk Eddelbuettel <[edd@debian.org](mailto:edd@debian.org)>, the Debian GNU/Linux maintainer for **QuantLib** .