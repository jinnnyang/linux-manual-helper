---
title: "gifdiff(1): compares GIF images - Linux man page"
source: "https://linux.die.net/man/1/gifdiff"
---

# gifdiff(1) - Linux man page

## Name

gifdiff - compares GIF images

## Synopsis

**gifdiff** [options] GIF-file-1 GIF-file-2

## Description

**gifdiff** compares two GIF files and determines if they appear identical. Differences that don't affect appearance (like colormap ordering or how much an animation is optimized) are not reported.

**gifdiff** prints details of any differences it finds. If the GIFs are the same, it prints nothing. It exits with status 0 if there were no differences, 1 if there were some differences, and 2 if there was trouble.

## Options

**--brief** , **-q**

: Report only whether the GIFs differ, not the details of the differences.

**--help**
: Print usage information and exit.

**--version**
: Print the version number and some quickie warranty information and exit.

## See Also

**[gifsicle](https://linux.die.net/man/1/gifsicle)** (1)

## Bugs

Please email suggestions, additions, patches and bugs to [ekohler@gmail.com](mailto:ekohler@gmail.com).

## Authors

Eddie Kohler, [ekohler@gmail.com](mailto:ekohler@gmail.com)  
[http://www.cs.ucla.edu/~kohler/](http://www.cs.ucla.edu/~kohler/)

[http://www.lcdf.org/gifsicle/](http://www.lcdf.org/gifsicle/)  
The **gifsicle** home page.