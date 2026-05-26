---
title: winegcc(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/winegcc"
---

# winegcc(1) - Linux man page

## Name

winegcc - Wine C and C++ MinGW Compatible Compiler

## Synopsis

**winegcc** *[options]* ***infile*** ...

## Description

**winegcc** is a gcc wrapper which tries to provide a MinGW compatible compiler under Linux. This is most useful to Win32 developers who can simply take their MinGW code from Windows, and recompile it without modifications under Winelib on Linux. wineg++ accepts mostly the same options as winegcc.

The goal of winegcc is to be able to simply replace gcc/g++/windres with winegcc/wineg++/wrc in a MinGW Makefile, and just recompile the application using Winelib under Wine. While typically there are small adjustments that must be made to the application source code and/or Makefile, it is quite easy to do them in a fashion that is compatible between the MinGW and Wine environments.

This manual will document only the differences from gcc; please consult the gcc manual for more information on those options.

## Options

**gcc options:** All gcc options are supported, and are passed along to the backend compiler.

**-B *prefix***
: This option specifies where to find the executables, libraries, include files, and data files of the compiler itself. This is a standard gcc option that has been extended to recognize a *prefix* ending with '/tools/winebuild', in which case winegcc enters a special mode for building Wine itself. Developers should avoid prefixes ending with the magic suffix, or if that is not possible, simply express it differently, such as '/tools/winebuild/', to avoid the special behaviour.

**-fno-short-wchar**
: Override the underlying type for wchar_t to be the default for the target, instead of using short unsigned int, which is the default for Win32.

**-mconsole**
: This option passes '--subsystem console' to winebuild, to build console applications. It is the default.

**-mno-cygwin**
: Use Wine's implementation of MSVCRT, instead of linking against the host system's libc. This is necessary for the vast majority of Win32 applications, as they typically depend on various features of MSVCRT. This switch is also used by the MinGW compiler to link against MSVCRT on Windows, instead of linking against Cygwin's libc. Sharing the syntax with MinGW makes it very easy to write Makefiles that work under Wine, MinGW+MSYS, or MinGW+Cygwin.

**-municode**
: Set the default entry point of the application to be the Unicode **wmain()** instead of the standard **main()** .

**-mwindows**
: This option adds -lgdi32, -lcomdlg32, and -lshell32 to the list of default libraries, and passes '--subsystem windows' to winebuild to build graphical applications.

**-nodefaultlibs**
: Do not use the standard system libraries when linking. These include at a minimum -lkernel32, -luser32, -ladvapi32, and any default libraries used by the backend compiler. The -mwindows option augments the list of default libraries as described above.

**-nostartfiles**
: Do not add the winecrt0 library when linking.

**-Wb,option**
: Pass option as an option to winebuild. If option contains commas, it is split into multiple options at the commas.

## Defines

winegcc defines __WINE__, for code that needs to know when it is being compiled under Wine. It also defines WIN32, _WIN32, __WIN32, __WIN32__, __WINNT, and __WINNT__ for compatibility with MinGW.

## Bugs

The dllimport/dllexport attributes are not supported at the moment, due to lack of support for these features in the ELF version of gcc.

Static linking is not currently supported against Wine's DLL. As a result, the -static, --static, and -Wl,-static options will generate an error.

## Authors

**winegcc** was written by Dimitrie O. Paun.

## See Also

*****[gcc](https://linux.die.net/man/1/gcc)** (1)*** **,** *****[winebuild](https://linux.die.net/man/1/winebuild)** (1)*** **,** *****[wrc](https://linux.die.net/man/1/wrc)** (1)*** **,** *****[wine](https://linux.die.net/man/1/wine)** (1)*** **, Winelib User Guide** , **Wine Developers Guide** . '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENsF9Jxs1yC7xLEYTpNahtU&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/dfb3c5c2-44c0-11f1-b338-0a580aae531e_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/dfb3c5c2-44c0-11f1-b338-0a580aae531e_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQJ4b3xqpTpPYyol6lZcrr1PutrpadOnDxSyjRHMYjX41zEptRraZQrSOvth-WulLUlA1uOgNcmLHicxsk0vfwIB1oiKw)