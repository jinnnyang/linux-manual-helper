---
title: ncl_ngseti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_ngseti"
---

# ncl_ngseti(3) - Linux man page

## Name

NGSETI - Provides a new integer value for an internal parameter of Ngmisc of type INTEGER. See the ngmisc_params man page for a complete list of all the ngmisc internal parameters.

## Synopsis

CALL NGSETI (PNAM, IVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_ngseti (char *pnam, int ival)

## Description

PNAM

(an input constant or variable of type CHARACTER) specifies the name of the parameter to be set. Only the first two characters of the string are examined.

IVAL

(an input expression of type INTEGER) is the desired value of the internal parameter.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Ngmisc parameters. For a complete list of parameters available in this utility, see the ngmisc_params man page.

## Access

To use NGSETI or c_ngseti, load the NCAR Graphics libraries ncarg, ncarg_gks, ncarg_c, and ncarg_c, preferably in that order.

## See Also

Online: ngmisc_params, nggeti, nggetc, ngsetc, nggetr, ngsetr, ncarg_cbind.

Online URL: [http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html](http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html)

Hardcopy: NCAR Graphics Fundamentals, UNIX Version;

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.