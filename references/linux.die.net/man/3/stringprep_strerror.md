---
title: "stringprep_strerror(3): API function - Linux man page"
source: "https://linux.die.net/man/3/stringprep_strerror"
---

# stringprep_strerror(3) - Linux man page

## Name

stringprep_strerror - API function

## Synopsis

**#include <stringprep.h>**

**const char * stringprep_strerror(Stringprep_rc** *rc* **);**

## Arguments

Stringprep_rc rc
: a **Stringprep_rc** return code.

## Description

Convert a return code integer to a text string. This string can be used to output a diagnostic message to the user.

## Stringprep_ok

Successful operation. This value is guaranteed to always be zero, the remaining ones are only guaranteed to hold non-zero values, for logical comparison purposes.

## Stringprep_contains_unassigned

String contain unassigned Unicode code points, which is forbidden by the profile.

## Stringprep_contains_prohibited

String contain code points prohibited by the profile.

## Stringprep_bidi_both_l_and_ral

String contain code points with conflicting bidirection category.

## Stringprep_bidi_leadtrail_not_ral

Leading and trailing character in string not of proper bidirectional category.

## Stringprep_bidi_contains_prohibited

Contains prohibited code points detected by bidirectional code.

## Stringprep_too_small_buffer

Buffer handed to function was too small. This usually indicate a problem in the calling application.

## Stringprep_profile_error

The stringprep profile was inconsistent. This usually indicate an internal error in the library.

## Stringprep_flag_error

The supplied flag conflicted with profile. This usually indicate a problem in the calling application.

## Stringprep_unknown_profile

The supplied profile name was not known to the library.

## Stringprep_nfkc_failed

The Unicode NFKC operation failed. This usually indicate an internal error in the library.

## Stringprep_malloc_error

The **malloc()** was out of memory. This is usually a fatal error.

## Return Value

Returns a pointer to a statically allocated string containing a description of the error with the return code *rc* .

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.