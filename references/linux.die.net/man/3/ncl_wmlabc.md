---
title: ncl_wmlabc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_wmlabc"
---

# ncl_wmlabc(3) - Linux man page

## Name

WMLABC - plots weather map city names and daily hi/lows.

## Synopsis

CALL WMLABC (X, Y, CITY, TEMPS)

## C-binding Synopsis

#include <ncarg/gks.h>

void c_wmlabc(float x, float y, char *city, char *temps)

## Description

X
: (Real, Input) - An X coordinate (specified in world coordinates) of a point that specifies the center of the composite label that consists of the city name in the character variable CITY and the temperature ranges in the character variable TEMPS. The city name is plotted above the temperatures.

Y
: (Real, Input) - A Y coordinate (specified in world coordinates) of a point that specifies the center of the composite label that consists of the city name in the character variable CITY and the temperature ranges in the character variable TEMPS. The city name is plotted above the temperatures.

CITY
: (Character, Input) - A character variable that contains the name of the city being plotted.

TEMPS
: (Character, Input) - A character variable that contains the daily hi/low label for the city named in the third argument.

## Usage

Set the values for the appropriate internal parameters before calling WMLABC to produce the desired label. The internal parameters that control the appearance of the labels are: CBC, CHT, CMG, RFC. To mark the cities' position with a dot, see the documentation for WMLABS.

## Access

To use WMLABC or c_wmlabc, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: wmap, wmdflt, wmgetc, wmgeti, wmgetr, wmlabs, wmsetc, wmseti, wmsetr, wmap_params

Hardcopy: WMAP - A Package for Producing Daily Weather Maps and Plotting Station Model Data

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.