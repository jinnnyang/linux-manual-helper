---
title: "ncl_c_ftgetfa_data(3): array values - Linux man page"
source: "https://linux.die.net/man/3/ncl_c_ftgetfa_data"
---

# ncl_c_ftgetfa_data(3) - Linux man page

## Name

c_ftgetfa_data - retrieve array values

## Function Prototype

float *c_ftgetfa_data(char *);

## Synopsis

float *c_ftgetfa_data (pnam)

## Description

pnam
: The name of the control parameter whose value is to be retrieved.

## Return Value

c_ftgetfa_data returns a pointer to a array of data (or returns a null pointer if an error occurs). The size of the array can be obtained by using c_ftgetfa_size.

## Usage

c_ftgetfa_data is a called to obtain current values for any of the float valued array control parameters.

## Access

To use c_ftgetfa_data, load the NCAR Graphics library ngmath.

## See Also

fitgrid_params, c_ftsetfa, c_ftgetfa, c_ftgetfa_size

Complete documentation for Fitgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.