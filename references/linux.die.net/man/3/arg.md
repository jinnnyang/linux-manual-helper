---
title: "arg(3): Parsing of arguments - Linux man page"
source: "https://linux.die.net/man/3/arg"
---

# arg(3) - Linux man page

## Name

Arg - Parsing of command line arguments.

## Module

Module Arg

## Documentation

Module **Arg** :  
**sig end**

Parsing of command line arguments.

This module provides a general mechanism for extracting options and arguments from the command line to the program.

Syntax of command lines: A keyword is a character string starting with a **-** . An option is a keyword alone or followed by an argument. The types of keywords are: **Unit** , **Bool** , **Set** , **Clear** , **String** , **Set_string** , **Int** , **Set_int** , **Float** , **Set_float** , **Tuple** , **Symbol** , and **Rest** . **Unit** , **Set** and **Clear** keywords take no argument. A **Rest** keyword takes the remaining of the command line as arguments. Every other keyword takes the following word on the command line as argument. Arguments not preceded by a keyword are called anonymous arguments.

Examples ( **cmd** is assumed to be the command name):

- **cmd -flag** (a unit option)

- **cmd -int 1** (an int option with argument **1** )

- **cmd -string foobar** (a string option with argument **foobar** )

- **cmd -float 12.34** (a float option with argument **12.34** )

- **cmd a b c** (three anonymous arguments: **a** , **b** , and **c** )

- **cmd a b -- c d** (two anonymous arguments and a rest option with two arguments)

*type* spec = | Unit  
**of (unit -> unit)** (* Call the function with unit argument *) | Bool  
**of (bool -> unit)** (* Call the function with a bool argument *) | Set  
**of bool Pervasives.ref** (* Set the reference to true *) | Clear  
**of bool Pervasives.ref** (* Set the reference to false *) | String  
**of (string -> unit)** (* Call the function with a string argument *) | Set_string  
**of string Pervasives.ref** (* Set the reference to the string argument *) | Int  
**of (int -> unit)** (* Call the function with an int argument *) | Set_int  
**of int Pervasives.ref** (* Set the reference to the int argument *) | Float  
**of (float -> unit)** (* Call the function with a float argument *) | Set_float  
**of float Pervasives.ref** (* Set the reference to the float argument *) | Tuple  
**of spec list** (* Take several arguments according to the spec list *) | Symbol  
**of string list * (string -> unit)** (* Take one of the symbols as argument and call the function with the symbol *) | Rest  
**of (string -> unit)** (* Stop interpreting keywords and call the function with each remaining argument *)

The concrete type describing the behavior associated with a keyword.

*type* key = **string**

*type* doc = **string**

*type* usage_msg = **string**

*type* anon_fun = **string -> unit**

*val* parse : **(key * spec * doc) list -> anon_fun -> usage_msg -> unit**

**Arg.parse speclist anon_fun usage_msg** parses the command line. **speclist** is a list of triples **(key, spec, doc)** . **key** is the option keyword, it must start with a **'-'** character. **spec** gives the option type and the function to call when this option is found on the command line. **doc** is a one-line description of this option. **anon_fun** is called on anonymous arguments. The functions in **spec** and **anon_fun** are called in the same order as their arguments appear on the command line.

If an error occurs, **Arg.parse** exits the program, after printing an error message as follows:

- The reason for the error: unknown option, invalid or missing argument, etc.

- **usage_msg**

- The list of options, each followed by the corresponding **doc** string.

For the user to be able to specify anonymous arguments starting with a **-** , include for example **("-", String anon_fun, doc)** in **speclist** .

By default, **parse** recognizes two unit options, **-help** and **--help** , which will display **usage_msg** and the list of options, and exit the program. You can override this behaviour by specifying your own **-help** and **--help** options in **speclist** .

*val* parse_argv : **?current:int Pervasives.ref -> string array -> (key * spec * doc) list -> anon_fun -> usage_msg -> unit**

**Arg.parse_argv ~current args speclist anon_fun usage_msg** parses the array **args** as if it were the command line. It uses and updates the value of **~current** (if given), or **Arg.current** . You must set it before calling **parse_argv** . The initial value of **current** is the index of the program name (argument 0) in the array. If an error occurs, **Arg.parse_argv** raises **Arg.Bad** with the error message as argument. If option **-help** or **--help** is given, **Arg.parse_argv** raises **Arg.Help** with the help message as argument.

*exception* Help **of string**

Raised by **Arg.parse_argv** when the user asks for help.

*exception* Bad **of string**

Functions in **spec** or **anon_fun** can raise **Arg.Bad** with an error message to reject invalid arguments. **Arg.Bad** is also raised by **Arg.parse_argv** in case of an error.

*val* usage : **(key * spec * doc) list -> usage_msg -> unit**

**Arg.usage speclist usage_msg** prints an error message including the list of valid options. This is the same message that **Arg.parse** prints in case of error. **speclist** and **usage_msg** are the same as for **Arg.parse** .

*val* align : **(key * spec * doc) list -> (key * spec * doc) list**

Align the documentation strings by inserting spaces at the first space, according to the length of the keyword. Use a space as the first character in a doc string if you want to align the whole string. The doc strings corresponding to **Symbol** arguments are aligned on the next line.

*val* current : **int Pervasives.ref**

Position (in **Sys.argv** ) of the argument being processed. You can change this value, e.g. to force **Arg.parse** to skip some arguments. **Arg.parse** uses the initial value of **Arg.current** as the index of argument 0 (the program name) and starts parsing arguments at the next element.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVeNSP-V8PhexfH6e32bCFWV7PmYOkyntEyEAcM8sH1n9FyijVHAqpJ5nx7-JWs98d-sTRh35nArqm-dE4gzLvqJ81h6TXwSsPTDGkCXJKzhBPn_8kAs9xwSiJWUUwZjgPbcyvOKvaJZw2--Or8ZJNOXlRU_dgBl5xFk_h0vFfnyEWNoTCxxDieTkRATQMxK5s9iNATiTsgilTB85wIAeOEM1odQEg2bwz1bnODbtM7ngG2Uqafa7xa2haw2zDbyQjCnUr6nW4GCNOoAfkHMx0zriNWHOVR8CvjgbRKn88XG3REKBDEMIpLghNkY5FIWfXc540t-HXGE1NHcoOFVNHIpmmkkTwl_syPMqtRXfC9E6OZRatEiUmhz0ytMy_xFG7guLxW5UnfJYSF_nUKM9Uz56K6fcXkQ_c5nr4p8lY5s50tq2-XowmMZMO0bUG0saXnNm0eqR2RSDzcAiC2eno8hC6RsooJsnBOf1DMTil3D2QWBpwnJTOS4iZ7brLyM2WVs2Ep5oi3na3uRvWmZxCWzOYhcxP61CPXaPYw41q0FDtOnqZ6Lxc0ElMhvFbTCjYuoTgG8ZMd95ilXfZQIfT-SABdaLZkEYpCWYp9xLKEE7H-H8mGTqt6F1Ji0lcm0Bc9fVuvi4vd4dfMqWT9EVUMnigJcW-xEheMlzymvg9YOod68L41LQaWA4c9Q60QKjJz8ZDALiXOGqxxCVhWssQRBdbetxLyNUJexl4mxAeAG4qQka_Z7jha7yBEOuesIaxWbZXKzf5L6rWp75wzmT9YNUu5VrsNFY-TQIBloKZs_kRv88-FTgrHR-Ca57_zCpNgMFFM0RmsvEhWgxVWHFLYwffglUbJ0WOOpRJD5Q-HKF-FWfnc8XnR_IvgoyYCcrZJeAJ5AKzCZhqu0MmXIVXyLX4v9DHqCVd3p4g4ataofAICpUo4_k-HmhEHengJPclglEHouf9m0DG-9Hy-vAcBv7yRCExm1hvBMLuKAL4lkohpH35tPiGD7tdeEHg4v_JuEAvYsyTsbxndEg1Kkqu48EUngb4F4jkrNgFl-92xW160RIIvcfoWCTgqINtaJ3RIXoHZJEsCB-ZtNu2aHemyG5sBMHDUvnuB6_YgnrB-Qqd6x8XUdRjea4z-FGrNRYxu2tdq7LOCDF3KJK1NmjksYDjup68kFlGxfSme-NFyht8lIa84I8YPxYQa8mMI7z4CU0IUdydPPIZhcfG1rKjK6AEtr57iQCT14bnK3btMI8n25492q8Jkol-f2InKmgyPgFzpfmhBgTALvdZJyKtUGgCho8brrPRL8SvG69fv3fQJKtlziLkTPdoFLIhLaQJiAYOWknuVk2F9PeUYyJblesO6nyT8mwFrtyohxEGDebSSN_qEUopS4QrZk0tPtwnb7iZ7piA8H0UYcMF6_69FX16wU9lhsh79yq0P5ZSgBzfKpYlR2KkuxW_6uItNkgeLmljQgmw5tzt_KHU2wShACJF2exrh_BBKsq_Poq55HHPuQ8d4Fpwe0AXC85YjQT2ube6iTjKhRzZrWJYvRnVb_dA7YPWKOb8u8Qgxn_MCkSskYpdUX502UaHkST0yf_jw4JYOBLF4YgicUrLJFD2Gp3pKDhK0V62871MZJcur-c4eXGJi4s0RwH6-rvVXhX_BrI7KDWpb6S57V5KYTxkCp1tBsrGzaSGy7XSqrRtYG7cbYuLSKutUyylRIRDwUfMfI_vuONFwoG3e4cMHnwy_m_EyG4dzHJVORXkwrlQPE1sYW4zMhbiuV6i2znm3LZUZ7UuzAg6ugOU9TP6i3At7PSVci-kitC7jk1fcRNsyajY6aV2JJT95_TtoCzeL_MwOHuhz7ZjXQyz969oy5SG2_YQmOFmjs7Ukeb736BB-rij6tX4JxO8lzQlsKLU6uPTdPq98VysBNV8rV1UGLw8T5WLPqppdlbxpQpZpDOBuVTea_qyKj2l2MqOUQ0Yhx1Fc-huEkVAAvJgkIQF2oaJWZdPJyPJG9fDBRKl6KhP_EzzucgN1gmdiupoL-_muLl_sLV5JIqCNTAyB4CTfpHTW5pgdEyYBcAiJCugmrpz2P94KsHNfH7iRRtZtIDaj8bXF0izYzUdYI9sPrOphUPmt-trseCoke6v5yxr32EXZbuv59sFBG9tZIsb7tTmLtWkJhPp8ahX41_79shgEW7NLhS8gylk7RLavFaLkLng5pxeXMTnTlWW7CEMv6C38fY9iCjVVBIWCMRBaFeT1-bDUc9ROLzM5p5SUh0-7wDPm3mHR5JcJezFBxbghyOOmmHWVr9rTjn5yWohXluFTrM5fFavsTpV4HK_sFIFIgzeEf7p5t51do18sw537BP_oxMsqaZcp8UXGctOSt7Ep5QQ7zh9pP2KOj5Lg6B129npNL8nrD-h1a1MzbLxq2em9&opi=122715837)Learn moreReplayLearn more