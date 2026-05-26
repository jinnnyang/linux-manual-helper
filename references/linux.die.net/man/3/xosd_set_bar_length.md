---
title: xosd_set_bar_length(3) - Linux man page
source: "https://linux.die.net/man/3/xosd_set_bar_length"
---

# xosd_set_bar_length(3) - Linux man page

## Name

xosd_set_bar_length - Change the length of the percentage bar or slider

## Synopsis

#include <xosd.h>

int **xosd_set_bar_length** (xosd * *osd* , int *displayPercentage* );

## Description

**xosd_set_bar_length** changes the percentage of the display used by a slider or percentage bar. Normally the XOSD choses a sensible length for the bar, but you may wish to change the default behavior if there are only a small number of possible values to be displayed.

## Arguments

*osd*

The XOSD window to alter.
*displayPercentage*
: The percentage of the display to be used up by the slider or percentage bar, as an interger between 0 and 100. Setting *displayPercentage* to -1 reverts to the default behaviour.

## Return Value

On success, a zero is returned. On error, -1 is returned and *xosd_error* is set to indicate the reason for the error.

## Environment

*char *xosd_error*

: A string describing the error, if one occurred.

## Bugs

There are no known bugs with **xosd_set_bar_length** . Bug reports can be sent to <[xosd@ignavus.net](mailto:xosd@ignavus.net)>.

## Authors

The XOSD library was originally written by André Renaud, and is currently maintained by Tim Wright. This document was written by Michael JasonSmith.

## See Also

**xosd_create** (3xosd), **xosd_display** (3xosd).