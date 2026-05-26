---
title: lttng-gen-tp(1) - Linux man page
source: "https://linux.die.net/man/1/lttng-gen-tp"
---

# lttng-gen-tp(1) - Linux man page

## Name

lttng-gen-tp - LTTng UST 2.0 tracepoint code generator

## Synopsis

```
lttng-gen-tp [OPTIONS] TEMPLATE_FILE
```

## Description

The LTTng project aims at providing highly efficient tracing tools for Linux. It's tracers help tracking down performance issues and debugging problems involving multiple concurrent processes and threads. Tracing across multiple systems is also possible.

The **lttng-gen-tp** tool simplify the generation of the UST tracepoint files. It takes a simple template file and generate the necessary code to use the defined tracepoints in your application. The section TEMPLATE FILE FORMAT describe the content of the template file.

Currently, the tool can generate the .h, .c and .o associated to your tracepoint. The generated .h can be directly included in your application. You can let the tool generate the .o or compile the .c yourself. You can compile the .c into a .o, .a or .so at your choice and link it with your application. Refer to the UST documentation for the advantages and disadvantage of each form. To compile the resulting .c file, you need to add the options "-llttng-ust -I.". Note for C++ support: although an application instrumented with tracepoints can be compiled with g++, tracepoint probes should be compiled with gcc (only tested with gcc so far).

## Options

This program follow the usual GNU command line syntax with long options starting with two dashes. Below is a summary of the available options.

**-h, --help**
: Show summary of possible options and commands.

**-v, --verbose**
: Increase verbosity.

**-o, --output**
: Specify the generated file. The type of the generated file depend on the file extension (.h, .c, .o). This option can be specfied multiple times to generate different file type.

When no output is specified de default files are generated with the same base filename as the template file. The default files are: .h, .c, .o.

## Template File Format

The template file, which has the usual extension **.tp** , contains a list of TRACEPOINT_EVENT definitions and other optional definition entries like TRACEPOINT_LOGLEVEL. (See **[lttng-ust](https://linux.die.net/man/3/lttng-ust)** (3) for the complete list of available definition.)

You write them as you would write them in a C header file. You can add comments with **/* */** , **//** and **#** .

The provider name (the first field of TRACEPOINT_EVENT) must be the same for the whole file.

## Example

```
TRACEPOINT_EVENT(

            sample_tracepoint,
            message, // Comment
            TP_ARGS(char *, text),
            /* Next are the fields */
            TP_FIELDS(
                ctf_string(message, text)
            )
        )
```

## Environment Variables

When the tool generate an .o file, it will look for the following environment variables

CC

Specifer which C compiler to use. If the variable is not specified, the tool will try "cc" and "gcc"

CFLAGS

Flags directly passed to the compiler

## See Also

**[lttng-ust](https://linux.die.net/man/3/lttng-ust)** (3), **[lttng](https://linux.die.net/man/1/lttng)** (1)

## Bugs

If you encounter any issues or usability problem, please report it on our mailing list <[lttng-dev@lists.lttng.org](mailto:lttng-dev@lists.lttng.org)> to help improve this project.

## Credits

lttng-gen-tp is distributed under the GNU General Public License version 2. See the file COPYING for details.

A Web site is available at [http://lttng.org](http://lttng.org/) for more information on the LTTng project.

You can also find our git tree at [http://git.lttng.org](http://git.lttng.org/).

Mailing lists for support and development: <[lttng-dev@lists.lttng.org](mailto:lttng-dev@lists.lttng.org)>.

You can find us on IRC server irc.oftc.net (OFTC) in #lttng.

## Authors

lttng-gen-tp is written by Yannick Brosseau <[yannick.brosseau@gmail.com](mailto:yannick.brosseau@gmail.com)>.