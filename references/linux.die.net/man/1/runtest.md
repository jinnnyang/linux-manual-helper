---
title: "runtest(1): DejaGnu test driver program - Linux man pagetemutemu"
source: "https://linux.die.net/man/1/runtest"
---

# runtest(1) - Linux man page

## Name

runtest - the DejaGnu test driver program

## Synopsis

**runtest** [ options ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH1tgS_s9Ax0v2zHl3yNxvc&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ48kI5Iyj8zehZ2_BY9eRMmgG-dNwvJu4Xf0ZBk977H4mLvLSaAcpwTv2QFHu-U_3qkQDrnFFmrv1jvPKswaayLfNFNQ) *DejaGnu* is a framework for running test suites on GNU tools. It is written in expect, which uses Tcl (Tool command language). **runtest** is the test driver program; use it to control what tests to run, and variations on how to run them.

You can find a comprehensive description of DejaGnu and **runtest** in The DejaGnu Testing Framework or its Info version, **dejagnu.info** .

## Options

**--all**
: Print all test output to screen. By default, only unexpected results are displayed.

**--baud** *rate*
: Set the baud rate for a serial line connection. Some serial interface programs (like **tip** ) don't use this value but instead use a separate initialization file.

**--connect** *type*
: The type of connection to use. The choices are **rlogin** , **telnet** , **rsh** , **kermit** , **tip** and **mondfe** .

**--debug**
: Turn on **expect** internal debugging output. All output is logged to a file called **dbg.out** . The output of the **--strace** also goes into this file.

**--help**
: Prints out a help screen and then exits.

**--host** *type*
: The configuration string for the host.

**--ignore** *test1.exp test2.exp ...*
: Do not run the specified tests.

**--mail** *'name1 name2 ...'*
: Electronic mail addresses to receive test results.

**--name** *hostname*
: The network hostname of the target board.

**--objdir** *path*
: *path* is a directory containing compiled test code.

**--outdir** *directory*
: The name of a directory for test log output.

**--reboot**
: Reboot the target board when **runtest** initializes (if supported).

**--srcdir** *path*
: *path* is a directory containing test directories.

**--strace** *N*
: Turns on **expect** internal tracing to *N* levels deep.

**--target** *type*
: The configuration string for the target.

**--tool** *toolname*
: Specify the tool to be tested. *toolname* controls the test suite applied, and the associated initialization module.

**--verbose, -v**
: Turns on more debugging output from test cases and DejaGnu utility code. Use more than once to increase output further.

**--version, -V**
: Prints out the versions of DejaGnu, expect and Tcl.

**-D[number]**
: Activate the Tcl debugger. **number** can be either 1 or 0. If it is 1, then the expect shell will break when it starts to run. All ^C's drop DejaGnu back to the debugger prompt. A 0 starts DejaGnu like normal, but a ^C drops to the debugger prompt.

Any file name on the command line is assumed to be a subset
: 
  of the test names to run. Usually these are the names of the expect test driver, ie... special.exp.
  
  Makefile style variables are used to specify tool names and their flags; these and other configuration dependent values are saved in the file **site.exp** , created during configuration.

## Exit Codes

**runtest** sets the exit code to 1 if any of the tests failed, or sets it to 0 if all the tests passed.

## See Also

*The* DejaGnu Testing Framework ( **dejagnu.info** ). This is the DejaGnu manual; its source is the SGML files doc/*.sgml. in the DejaGnu distribution.

## Author

Rob Savoye ([rob@welcomehome.org](mailto:rob@welcomehome.org)) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH1tgS_s9Ax0v2zHl3yNxvc&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTi_EPkmWBPy080FeZQJDJ0cGnPhtdKV0e3J1CUuYgjk-1_sirOvoKzaM1JtNSOVtp7Abt_brRhYNFwyk37o4o5k-G9Vw)