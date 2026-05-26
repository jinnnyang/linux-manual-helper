---
title: ncl_ngsetc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_ngsetc"
---

# ncl_ngsetc(3) - Linux man page

## Name

NGSETC - Used to set the character value of a specified internal parameter.

## Synopsis

CALL NGSETC (CNP, CVP)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_ngsetc (char *cnp, char *cvp)

## Description

CNP

(an input expression of type CHARACTER) is the name of an internal parameter of Ngmisc. Only the first two characters will be examined.

CVP

(an input expression of type CHARACTER) is the desired new value of the parameter specified by CNP. This value will be used until the next call resetting it.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Ngmisc parameters. For a complete list of parameters available in this utility, see the ngmisc_params man page.

## Access

To use NGSETC or c_ngsetc, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: ngmisc_params, nggetc, ngseti, nggeti, ngsetr, nggetr, ncarg_cbind.

Online URL: [http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html](http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html)

Hardcopy: NCAR Graphics Fundamentals, UNIX Version;

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.