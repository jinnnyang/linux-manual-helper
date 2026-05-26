---
title: "omega(1): extended unicode TeX - Linux man page"
source: "https://linux.die.net/man/1/omega"
---

# omega(1) - Linux man page

## Name

omega, iniomega, viromega - extended unicode TeX

## Synopsis

**omega** [ *options* ] [ **&** *format* ] [ *file* | **\** *commands* ]

## Description

Run the Omega typesetter on *file* , usually creating *file.dvi* . If the file argument has no extension, ".tex" will be appended to it. Instead of a filename, a set of Omega commands can be given, the first of which must start with a backslash. With a **&** *format* argument Omega uses a different set of precompiled commands, contained in *format.fmt* ; it is usually better to use the **-fmt** *format* option instead.

Omega is a version of the TeX program modified for multilingual typesetting. It uses unicode, and has additional primitives for (among other things) bidirectional typesetting.

The **iniomega** and **viromega** commands are Omega's analogues to the **initex** and **virtex** commands. In this installation, they are symlinks to the **omega** executable.

Omega's command line options are similar to those of TeX.

Omega is experimental software.

## Options

This version of Omega understands the following command line options.

**--oft** *format*
: Use *format* as the name of the format to be used, instead of the name by which Omega was called or a *%&* line.

**-halt-on-error**
: Exit with an error code when an error is encountered during processing.

**--help**

Print help message and exit.

**--ini**

Be **iniomega** , for dumping formats; this is implicitly true if the program is called as **iniomega** .
**--interaction** *mode*
: Sets the interaction mode. The mode can be one of *batchmode* , *nonstopmode* , *scrollmode* , and *errorstopmode* . The meaning of these modes is the same as that of the corresponding \commands.

**--ipc**

Send DVI output to a socket as well as the usual output file. Whether this option is available is the choice of the installer.
**--ipc-start**
: As **--ipc** , and starts the server at the other end as well. Whether this option is available is the choice of the installer.

**--kpathsea-debug** *bitmask*
: Sets path searching debugging flags according to the bitmask. See the *Kpathsea* manual for details.

**--maketex** *fmt*
: Enable mktex *fmt* , where *fmt* must be one of *tex* or *tfm* .

**--no-maketex** *fmt*
: Disable mktex *fmt* , where *fmt* must be one of *tex* or *tfm* .

**--output-comment** *string*
: Use *string* for the DVI file comment instead of the date.

**-output-directory** *directory*
: *directory* instead of the current directory. Look up input files in *directory* first, the along the normal search path.

**--parse-first-line**
: If the first line of the main input file begins with *%&* parse it to look for a dump name.

**--progname** *name*
: Pretend to be program *name* . This affects both the format used and the search paths.

**--recorder**
: Enable the filename recorder. This leaves a trace of the files opened for input and output in a file with extension *.ofl* . (This option is always on.)

**--shell-escape**
: Enable the **\write18{** *command* **}** construct. The *command* can be any Bourne shell command. This construct is normally disallowed for security reasons.

**--version**
: Print version information and exit.

## Environment

See the Kpathsearch library documentation (the 'Path specifications' node) for precise details of how the environment variables are used. The **kpsewhich** utility can be used to query the values of the variables.

One caveat: In most Omega formats, you cannot use ~ in a filename you give directly to Omega, because ~ is an active character, and hence is expanded, not taken as part of the filename. Other programs, such as Metafont, do not have this problem.

TEXMFOUTPUT
: Normally, Omega puts its output files in the current directory. If any output file cannot be opened there, it tries to open it in the directory specified in the environment variable TEXMFOUTPUT. There is no default value for that variable. For example, if you say *tex paper* and the current directory is not writable, if TEXMFOUTPUT has the value */tmp* , Omega attempts to create */tmp/paper.log* (and */tmp/paper.dvi* , if any output is produced.)

TEXINPUTS
: Search path for *\input* and *\openin* files. This should probably start with ''.'', so that user files are found before system files. An empty path component will be replaced with the paths defined in the *texmf.cnf* file. For example, set TEXINPUTS to ".:/home/usr/tex:" to prepend the current direcory and ''/home/user/tex'' to the standard search path.

TEXEDIT
: Command template for switching to editor. The default, usually **vi** , is set when Omega is compiled.

## Files

The location of the files mentioned below varies from system to system. Use the **kpsewhich** utility to find their locations.

*omega.pool*
: Encoded text of Omega's messages.

**.oft*

Predigested Omega format (.oft) files.

## Notes

This manual page is not meant to be exhaustive. The complete documentation for this version of Omega can be found in the info manual *Web2C: A TeX implementation* .

## Bugs

This version of Omega implements a number of optional extensions. In fact, many of these extensions conflict to a greater or lesser extent with the definition of Omega. When such extensions are enabled, the banner printed when Omega starts is changed to print **Omegak** instead of **Omega** .

This version of Omega fails to trap arithmetic overflow when dimensions are added or subtracted. Cases where this occurs are rare, but when it does the generated *DVI* file will be invalid.

The *DVI* files produced by Omega may use extensions which make them incompatible with most software designed to handle *DVI* files. In order to print or preview them, you should use **odvips** to generate a PostScript file.

Omega is experimental software, and if you are an active user it is strongly recommended that you subscribe to the Omega mailing list. Visit the Omega website **[http://omega.cse.unsw.edu.au](http://omega.cse.unsw.edu.au/)** for information on how to subscribe.

## See Also

**[tex](https://linux.die.net/man/1/tex)** (1), **[mf](https://linux.die.net/man/1/mf)** (1), odvips **(1),**

## Authors

The primary authors of Omega are John Plaice and Yannis Haralambous.

## Referenced By

**[mkocp](https://linux.die.net/man/1/mkocp)** (1), **[ofm2opl](https://linux.die.net/man/1/ofm2opl)** (1), **[opl2ofm](https://linux.die.net/man/1/opl2ofm)** (1), **[otp2ocp](https://linux.die.net/man/1/otp2ocp)** (1), **[outocp](https://linux.die.net/man/1/outocp)** (1), **[ovf2ovp](https://linux.die.net/man/1/ovf2ovp)** (1), **[ovp2ovf](https://linux.die.net/man/1/ovp2ovf)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU8zn5aUx7CfBtGk_pX_f-7YYiSeHnZt2LTtMr8N5gI7UtLMblEdlodlvoT7oDH9YpSeTeK6YgKQVBTlRNVrhyrmhfi0ju6lgqnjEkLr4rZB9lDaKfsRmcpp77WUBWsZ9K0DNJ8Glafeh_CEFQu9kbN9end7hqKnxgPrDMyE6o4RzQk13KyhJvoJ_HOEH9rKXMnMwGTiNw7OPK6Jv4ed-4kQua8qhyHj81houutzIpDB3AWe7gs-0hoIGjYEpcq6nsRu5hyMSH_sexsUh9QxMqYL8iabrRCtyIctgH8OnyGvMorEYgdMF9zj7UDKAN6iFSvZdDnYUjcleGCN9jT7aPSoe_zPt4kRIuiU7bfrE1XrHyxmNCa1ljmYKJQ8iVXJ6QvgoUzJZVMOJoisHEKDgL_aPWbVbzMxxlRLkoKyODg2FJ3KJW3xAgKZ0LfJToP6YYx6RgqlpJ2sRpEf-Z7yq9v24WUXoUC0xqM8WhBf7orMbNCCh9SS35juV8Yd1W3GmU4VF2JC_HV6nPUWYH-A9-JzdCiw3nBJSQ9tupRGq72BmSuAi80iUN-lrUO742yvyh6oo09eeaHtq23ICNnP3yUfEWjgNZ9Lq6HEmW4V47WFhqrp0FQQ_zCcCQj0uXwBlAhlXtyg50cUHBOC1ZL7sAYVfelieaRDQ6RERFf8Shtg9j06ziVr5645oULdVFFlR_2OGlHZ3nZSSpp1nwIZF3Ly6hvLOpzIRlKSxPNBnfDOeuQb06wDebWuzIxq1gM9E73QqPNjmP6YmhDXxOHNi54QAfqSct9l5sGU7Dck8DU-t12HjybF95b4mK9Iil26YrkrUSfPtbuy-uKOUuRElH8owMB9Ui78P-Z7tTjBQuRcWeQbViX89SI1s9oOTbSeQPFQP6DI4DXmG1LZx1cT1s99zYZofFqRl8SSZ___VUTApTB47zFxnuoMWSjh1SqI4pl0deQe1Rq1TkrXoQCiTyeiujli8qfs1XJ4thrR3zDfw9IbZgX-nLhSOBh91jO_9Yaeg_M_e2vWWpdrbc3g5WZ80wYk1CyOGihqL9a36UtSdC2M4EX9bJGr-WyrF-i0v4rTLiPVEqVRb3T1xtj3fvJ3wjpWdiy5ujTMkBTVVgBNQX2P0yJK4g4ukgO2--wqrRZ5QDKB6NErYbQWurJ1hb-PHV0dIHajUl09d3Zekjx--C64vXG6g2FqN6EbHZk9Y9za0z2F1m4pVDxd-vF59xlhVy5aNeivTIdoZIuKy1l9kHPBwtHKO4By2suoEq9MOlUZaQBHaua1XkzklbqGaPx8_YsroQyeOzgv-T2WtzJ-l0o1dzEc7O5ZqKtqqY_KD-La4yrVmbfNXQblyhfRqyKS-GhDoMxR4u4SL2sFcG5eSxvMVlL38K7ECZsFbj3hHGFfMiw2FfC9s4tFkW3v1iFbhk2LpS4TZO4ymFhwZ7CAkwugIh6bdRIJdyN13YgJSVbtF-VNGnWBAWhz8tqAN-rWEfIJa2AeE0_BGOlZW2358Qf31EG0i2G0Igv3Mwkd1hokQC-QFOjn3tbTBPP5k54LzG2t5MOQVW-3_biXimr-cjhXip5WbIwnYhbnMKID4JHYPFaf_fqG9CkX9Cg1yNL4fs-2CnMtrcQaE-lXnoQ4AhmqPM4ryKlknXzd2vHCvm3x74vRy2er7PQmZwCMoszsZCURmtTQaKB3OF6_JFwZ0iudBBZ61mt7XtpWYr-IIu3DaBOMyYPFbcAsh0Zl8KkGoPthw3azZzqAYqQDWHG_z0ztwQRY6nqZBPyGxWPOLF1tCuX3hDwBHwGjOGvKVd1ekkTdjdHIevrnAAsalqp4KTg25lYwthiowvhf3PMgfQxAJpwyGLLt7nzYVpwrj_UZwLi5V6McQtAompeSoHjRY50P3a4gari9YzK_xMjwyfucAlWPZs27pkC9Qa__FzuHCcgCucZRetkH1aM8B2fz_Y6cBaDvpPqm2rnUQ_d9fNQNrhQSh7uehY94ATsUQ4ohvDbg8j_0CCrC_2FKlWI2R-H0Z3Hkcs-NyP0k8hpzZfWfQ2jhUe0_cF21e5tVl0_rJ9wg6jDp-8gJT8s9GcJ4pi0dcZnk0xx8rBaxjANrE4JbtWVyWL3dQaGc7FXvKBTIqZYRYaBeULRpE1__opjPT9R248YEsOVvzTpvUfwj5kHRrMacRr1BdxAqIr14qf4gQckD2vij0y4WLCd_gN8JDekoQaan6uJ1Ew28pWdz5YQPHvUMawkmjhvK9WgOOSmQbRLkYd4Nqa-N98Am1vvbNa2AB7tzKrSlbpNZAbZwU3Vj_HuDBmtQrkHHSmfFEeW-YSwvD_-ubae_Zq7JuQ-vAKQVyQvC8a8_D6l4aDNOfdgx1D7sqGmUnIfPtZhJqYzVK6QVBH33vJjkT3COjAOnvr08RjYnDnNfrhj92kwHaFmjXn2U4dYVU0NRhkOHlYwWwsMTElOsQr6wmDTWxCkH2XmZH6Sep8Q1iK84gRLJxM&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTBKh4csNaNQmBTV4lIHnEOrOPJ2zImKg4hXG3h0SeDAnUdaE9VDo_yNO3bkIf4V8WS-F2ViPCWnaHdPgq2cViv6GIxvg)