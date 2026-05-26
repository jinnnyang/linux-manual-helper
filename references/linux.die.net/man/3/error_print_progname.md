---
title: error_print_progname(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/error_print_progname"
---

# error_print_progname(3) - Linux man page

## Name

error, error_at_line, error_message_count, error_one_per_line, error_print_progname - glibc error reporting functions

## Synopsis

```
#include <error.h>
void error(int status, int errnum,
const char *format, ...);
void error_at_line(int status, int errnum,
const char *filename,
                   unsigned int linenum,
const char *format, ...);
extern unsigned int error_message_count;
extern int error_one_per_line;
extern void (* error_print_progname) (void);
```

## Description

**error** () is a general error-reporting function. It flushes *stdout* , and then outputs to *stderr* the program name, a colon and a space, the message specified by the ***[printf](https://linux.die.net/man/3/printf)** (3)* -style format string *format* , and, if *errnum* is nonzero, a second colon and a space followed by the string given by *strerror(errnum)* . Any arguments required for *format* should follow *format* in the argument list. The output is terminated by a newline character.

The program name printed by **error** () is the value of the global variable ***[program_invocation_name](https://linux.die.net/man/3/program_invocation_name)** (3)* . *program_invocation_name* initially has the same value as *main* ()'s *argv[0]* . The value of this variable can be modified to change the output of **error** ().

If *status* has a nonzero value, then **error** () calls ***[exit](https://linux.die.net/man/3/exit)** (3)* to terminate the program using the given value as the exit status.

The **error_at_line** () function is exactly the same as **error** (), except for the addition of the arguments *filename* and *linenum* . The output produced is as for **error** (), except that after the program name are written: a colon, the value of *filename* , a colon, and the value of *linenum* . The preprocessor values **__LINE__** and **__FILE__** may be useful when calling **error_at_line** (), but other values can also be used. For example, these arguments could refer to a location in an input file.

If the global variable *error_one_per_line* is set nonzero, a sequence of **error_at_line** () calls with the same value of *filename* and *linenum* will result in only one message (the first) being output.

The global variable *error_message_count* counts the number of messages that have been output by **error** () and **error_at_line** ().

If the global variable *error_print_progname* is assigned the address of a function (i.e., is not NULL), then that function is called instead of prefixing the message with the program name and colon. The function should print a suitable string to *stderr* .

## Conforming to

These functions and variables are GNU extensions, and should not be used in programs intended to be portable.

## See Also

***[err](https://linux.die.net/man/3/err)** (3)* , ***[errno](https://linux.die.net/man/3/errno)** (3)* , ***[exit](https://linux.die.net/man/3/exit)** (3)* , ***[perror](https://linux.die.net/man/3/perror)** (3)* , ***[program_invocation_name](https://linux.die.net/man/3/program_invocation_name)** (3)* , ***[strerror](https://linux.die.net/man/3/strerror)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDl5XJwvRp5WFHMnrVp_L8s&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)