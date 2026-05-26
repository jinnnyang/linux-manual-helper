---
title: ncl_nggetc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_nggetc"
---

# ncl_nggetc(3) - Linux man page

## Name

NGGETC - Used to retrieve the current value of a specified internal parameter.

## Synopsis

CALL NGGETC (CNP,CVP)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_nggetc (char *cnp, char *cvp, int len)

## Description

CNP

(an input expression of type CHARACTER) is the name of an internal parameter of Ngmisc. Only the first two characters of the string are examined.

CVP

(an output variable of type CHARACTER) is the name of a variable into which the value of the parameter specified by CNP is to be retrieved.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions with the following exception:

len

The size of cvp as dimensioned in the calling program.

## Usage

This routine allows you to retrieve the current value of Ngmisc parameters. For a complete list of parameters available in this utility, see the ngmisc_params man page.

## Access

To use NGGETC or c_nggetc, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: ngmisc_params, ngsetc, ngseti, nggeti, ngsetr, nggetr, ncarg_cbind.

Online URL: [http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html](http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html)

Hardcopy: NCAR Graphics Fundamentals, UNIX Version;

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.