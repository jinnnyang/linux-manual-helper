---
title: revpath(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/revpath"
---

# revpath(1) - Linux man page

## Name

revpath - generate a relative path that can be used to undo a change-directory

## Synopsis

**revpath** *path*

## Description

The *revpath* program prints out a relative path that is the ''reverse'' or ''inverse'' of *path* . Start with two directories *top* and *bottom* , with the latter below the former, and *path* is the location of *bottom* relative to *top* . The output of *revpath* is the location of *top* relative to *bottom* . The resulting path contains a trailing '/' character when the result is non-trivial. If *path* is equivalent to '.', the resulting output is empty. If *path* is invalid in some way (e.g., doesn't represent the path to a subdirectory) the output is also empty and no error messages are ever generated.

## Diagnostics

There are no diagnostics. Error conditions are silently ignored, and the exit status is always 0.

## Bugs

It isn't possible to reverse arbitrary relative paths. If any path element between the two end points of *path* is a symbolic link, the results will probably be incorrect. '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBpUGwymihowRI8hhgODqCA&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/e2c54e7a-01fe-47cf-aecc-d29062d803f1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/e2c54e7a-01fe-47cf-aecc-d29062d803f1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTwSby9N-B0E9AFQOoMo0ymhKgIdEX79B6_8-Xe4oZ4mua_Jx5lHTyhK1vCm_TRIWCy5La6czpvwX89op0S7tHQ9mPNRQ)