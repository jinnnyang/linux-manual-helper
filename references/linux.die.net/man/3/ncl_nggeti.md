---
title: ncl_nggeti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_nggeti"
---

# ncl_nggeti(3) - Linux man page

## Name

NGGETI - Gets the current integer value of an internal parameter of Ngmisc of type INTEGER. See the ngmisc_params man page for a complete list of all the Ngmisc internal parameters.

## Synopsis

CALL NGGETI (PNAM,IVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_nggeti (char *pnam, int *ival)

## Description

PNAM

(an input constant or variable of type CHARACTER) specifies the name of the parameter whose value is to be retrieved. Only the first two characters of the string are examined.

IVAL

(an output variable of type INTEGER) is the current value of the internal parameter.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to retrieve the current value of Ngmisc parameters. For a complete list of parameters available in this utility, see the ngmisc_params man page.

## Access

To use NGGETI or c_nggeti, load the NCAR Graphics libraries ncarg, ncarg_gks, ncarg_c, and ncarg_c, preferably in that order.

## See Also

Online: ngmisc_params, ngseti, nggetc, ngsetc, nggetr, ngsetr, ncarg_cbind.

Online URL: [http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html](http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html)

Hardcopy: NCAR Graphics Fundamentals, UNIX Version;

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.