---
title: ncl_curvp1(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/ncl_curvp1"
---

# ncl_curvp1(3) - Linux man page

## Name

CURVP1 - calculate values for CURVP2 usage.

## Synopsis

CALL CURVP1 (N, X, Y, P, YP, TEMP, SIGMA, IER)

This subroutine calculates certain values that are used by CURVP2 in order to compute an interpolatory spline under tension through a sequence of functional values for a periodic function. The actual computation of the interpolated values must be done using CURVP2 .

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELkMagop7H-y3aG6_9nckw8&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTWRCbTYw6TCp2ZCGF5eXjBI7-f5qq5dsoCQApdOhF1N8f6ZDcRDIXgaCI4NOlQvLh-jgy2Zea8PB8KikXErquHoYoUQA)

N
: (integer, input) The number of input data values. (N > 1)

X
: (real, input) An array containing the abscissae for the input function.

Y
: (real, input) An array containing the functional values of the input function -- **Y** (K) is the functional value at **X** (K) for K=1,N.

P
: (real, input) The period of the function. P must be greater than **X** (N)- ***X** (1)* .

YP
: (real, output) Contains values for the second derivative (these are calculated by CURVP1).

TEMP
: (real, input) Scratch space.

SIGMA
: (integer, input) Tension factor. Values near zero result in a cubic spline; large values (e.g. 50) result in nearly a polygonal line. A typical value is 1.

IER
: 
  (integer, output) An error return value. If IER is returned as 0, then no errors were detected.
  
  = 1 if N is less than 2.  
  = 2 if P is less than or equal to **X** (N)- ***X** (1)* .  
  = 3 if the X values are not strictly increasing.

## Access

To use CURVP1, load the NCAR Graphics library ngmath.

## See Also

curvp2, fitgrid_params.

Complete documentation for Fitgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.