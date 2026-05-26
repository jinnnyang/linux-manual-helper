---
title: podchecker(1) - Linux man page
source: "https://linux.die.net/man/1/podchecker"
---

# podchecker(1) - Linux man page

## Name

podchecker - check the syntax of POD format documentation files

## Synopsis

**podchecker** [ **-help** ] [ **-man** ] [ **-(no)warnings** ] [ *file* ...]

## Options And Arguments

**-help**

Print a brief help message and exit.

**-man**

Print the manual page and exit.
**-warnings -nowarnings**
: Turn on/off printing of warnings. Repeating **-warnings** increases the warning level, i.e. more warnings are printed. Currently increasing to level two causes flagging of unescaped "<,>" characters.

*file*

The pathname of a POD file to syntax-check (defaults to standard input).

## Description

**podchecker** will read the given input files looking for POD syntax errors in the POD documentation and will print any errors it find to STDERR . At the end, it will print a status message indicating the number of errors found.

Directories are ignored, an appropriate warning message is printed.

**podchecker** invokes the ***podchecker()*** function exported by **Pod::Checker** Please see " *podchecker()* " in Pod::Checker for more details.

## Return Value

**podchecker** returns a 0 (zero) exit status if all specified POD files are ok.

## Errors

**podchecker** returns the exit status 1 if at least one of the given POD files has syntax errors.

The status 2 indicates that at least one of the specified files does not contain *any* POD commands.

Status 1 overrides status 2. If you want unambiguous results, call **podchecker** with one single argument only.

## See Also

Pod::Parser and Pod::Checker

## Authors

Please report bugs using <[http://rt.cpan.org](http://rt.cpan.org)>.

Brad Appleton <[bradapp@enteract.com](mailto:bradapp@enteract.com)>, Marek Rouchal <[marekr@cpan.org](mailto:marekr@cpan.org)>

Based on code for ***Pod::Text::pod2text* (1)** written by Tom Christiansen <[tchrist@mox.perl.com](mailto:tchrist@mox.perl.com)>

## Referenced By

**[pod2man](https://linux.die.net/man/1/pod2man)** (1)