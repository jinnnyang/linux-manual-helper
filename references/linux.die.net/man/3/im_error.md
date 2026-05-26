---
title: "im_error(3): handle error messages from VIPS - Linux man page"
source: "https://linux.die.net/man/3/im_error"
---

# im_error(3) - Linux man page

## Name

im_error_buffer, im_verror, im_error, im_error_clear, im_warn, im_diag, error_exit - handle error messages from VIPS

## Synopsis

**#include <vips/vips.h> #include <vips/stdarg.h>**

**const char *im_error_buffer( void )**

**void im_verror( const char *domain, const char *fmt, va_list ap )**

**void im_error( const char *domain, const char *fmt, ... )**

**void im_error_system( int errno, const char *domain, const char *fmt, ... )**

**void im_error_clear()**

**void im_warn( const char *domain, const char *fmt, ... )**

**void im_diag( const char *domain, const char *fmt, ... )**

**void error_exit( const char *fmt, ... )**

## Description

*****im_error** (3)*** formats its arguments as printf and appends the string, with a newline, to the error buffer. The **domain** argument indicates the error source and should not be marked for translation.

For example, the call:

im_error( "mystuff", _( "bad argument %d" ), a );

might appear in the error buffer as:

mystuff: bad argument 12

*****im_verror** (3)*** works exactly as *****im_error** (3)*** but takes stdarg arguments.

*****im_error_system** (3)*** works exactly as *****im_error** (3)*** but additionally will translate and append a system error code.

*****im_error_buffer** (3)*** returns a pointer to the start of the error buffer.

*****im_error_clear** (3)*** empties the error buffer.

*****error_exit** (3)*** formats its arguments as printf and sends the result to the error output, together with the contents of the error log, before terminating with an error status.

*****im_warn** (3)*** works as **im_error(),** but output is sent to the list of warnings.

If an environment variable IM_WARNING exists, messages are suppressed. Warnings should be used for non-critical recoverable errors such as values being clipped.

*****im_diag** (3)*** works as **im_error(),** but output is sent to the list of diagnosic errors.

If an environment variable IM_DIAGNOSTICS exists, messages are suppressed. Diagnostics should be used to give extra feedback about the result of the operation.

## See Also

***error_exit** (3)* , ***im_intro** (3)* .

## Copyright

Birkbeck College

## Author

N. Dessipris - 22/04/1991

## Referenced By

**[im_header_get_type](https://linux.die.net/man/3/im_header_get_type)** (3), **[im_lu_solve](https://linux.die.net/man/3/im_lu_solve)** (3), **[im_matinv](https://linux.die.net/man/3/im_matinv)** (3), **[im_meta_set_string](https://linux.die.net/man/3/im_meta_set_string)** (3), **[im_printdesc](https://linux.die.net/man/3/im_printdesc)** (3)