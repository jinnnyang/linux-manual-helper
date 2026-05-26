---
title: uncompface(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/uncompface"
---

# uncompface(1) - Linux man page

## Name

compface, uncompface - compress and expand 48x48x1 face image files

## Synopsis

**compface** [ *infile* [ *outfile* ] ] ...

**uncompface** [-X] [ *infile* [ *outfile* ] ] ...

## Description

*compface* is a filter for generating highly compressed representations of 48x48x1 face image files. *uncompface* is an inverse filter which performs an inverse transformation with no loss of data. The algorithm used is highly tuned for its purpose and achieves better than a five to one compression ratio on average. Arguments operate identically for both programmes. The first argument, if present, causes input to be taken from the named file instead of from standard input unless it is the string ''-''. A second argument, if present, causes output to go to the named file instead of to standard output unless it is the string ''-''. Subsequent pairs of arguments may be used to specify further pairs of input and output files.

The input format for *compface* (and the output format for *uncompface* ) is 48 lines each of 3 sixteen bit hexadecimal integers, comma terminated in C initialiser style. The output format of *compface* (and the input format for *uncompface* ) is some number of lines made up of a space followed by printable characters (in the range ''!'' to ''~'' inclusive). The first line contains 72 characters and following lines contain 79 characters except that the last line may be short.

This version of compface has been patched to also be able to handle normal XBM images. uncompface will produce XBM output only if the -X switch is applied.

The amount of compression obtained varies between face image files but the output of *compface* averages less than 200 characters. The average number of output lines is three.

## Diagnostics

Exit status is normally 0. Possible errors include IO errors when opening, reading or writing files, format errors in *compface* input files and invalid arguments. Each results in an explanatory message on standard error and an exit status of 1. A warning will be produced if *compface* detects extra input data.

## Bugs

Nominating standard input as input more than once does not work.

## See Also

**[compface](https://linux.die.net/man/3/compface)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGuhcQA4bVaERF6Bvyx-o_k&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTD-n1eC7QwMjiz6iYwYiYuMKj1ZtOVGLhUCqoK5rl1wwQdeP2oZQI_PzWM-apVVKkmoqivnxkiBEnf_lE4cs2tJdQQ4g)