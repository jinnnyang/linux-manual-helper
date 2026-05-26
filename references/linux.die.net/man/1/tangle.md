---
title: "tangle(1): translate WEB to Pascal - Linux man pagetemutemu"
source: "https://linux.die.net/man/1/tangle"
---

# tangle(1) - Linux man page

## Name

tangle - translate WEB to Pascal

## Synopsis

**tangle** [ options ] *webfile[.web]* [ *changefile[.ch]* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGbyGIRvzCUlVAFIcQqZfF8&pixel=true) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ6GBf9FKEUkrkxT0n0earGAfPOZMPh6mUQLuEZRGhxsniK4IcuMTFSUhxAG2u7YipAjVS4C5UNOKBRdqA5pi9aLnUDTw)

This manual page is not meant to be exhaustive. The complete documentation for this version of TeX can be found in the info file or manual *Web2C: A TeX implementation* .

The **tangle** program converts a Web source document into a Pascal program that may be compiled in the usual way with the on-line Pascal compiler (e.g., **pc** (1)). The output file is packed into lines of 72 characters or less, with the only concession to readability being the termination of lines at semicolons when this can be done conveniently.

The Web language allows you to prepare a single document containing all the information that is needed both to produce a compilable Pascal program and to produce a well-formatted document describing the program in as much detail as the writer may desire. The user of Web must be familiar with both TeX and Pascal. Web also provides a relatively simple, although adequate, macro facility that permits a Pascal program to be written in small easily-understood modules.

The command line should have either one or two names on it. The first is taken as the Web file (and *.web* is added if there is no extension). If there is another name, it is a change file (and *.ch* is added if there is no extension). The change file overrides parts of the Web file, as described in the Web system documentation.

The output files are a Pascal file and a string pool file, whose names are formed by adding *.p* and *.pool* respectively to the root of the Web file name.

## Options

This version of **tangle** understands the following options. Note that some of these options may render the output unsuitable for processing by a Pascal compiler.

**--help**

Print help message and exit.
**--length** *number*
: Compare only the first *number* characters of identifiers when checking for collisions. The default is 32, the original **tangle** used 7.

**--loose**
: When checking for collisions between identifiers, honor the settings of the **--lowercase** , **--mixedcase** , **--uppercase** , and **--underline** options. This is the default.

**--lowercase**
: Convert all identifiers to lowercase.

**--mixedcase**
: Retain the case of identifiers. This is the default.

**--strict**
: When checking for collisions between identifiers, strip underlines and convert all identifiers to uppercase first.

**--underline**
: Retain underlines (also known as underscores) in identifiers.

**--uppercase**
: Convert all identifiers to uppercase. This is the behaviour of the original **tangle** .

**--version**
: Print version information and exit.

## See Also

**pc** (1), **pxp** (1) (for formatting **tangle** output when debugging), **[tex](https://linux.die.net/man/1/tex)** (1).

Donald E. Knuth, *The Web System of Structured Documentation* .

Donald E. Knuth, *Literate Programming* , Computer Journal **27** , 97-111, 1984.

Wayne Sewell, *Weaving a Program* , Van Nostrand Reinhold, 1989, ISBN 0-442-31946-0.

Donald E. Knuth, *TeX for nroff: The Program* (Volume B of *Computers and Typesetting* ), Addison-Wesley, 1986, ISBN 0-201-13437-3.

Donald E. Knuth, *Metafont: The Program* (Volume D of *Computers and Typesetting* ), Addison-Wesley, 1986, ISBN 0-201-13438-1.

These last two are by far the largest extant examples of Web programs.

There is an active Internet electronic mail discussion list on the subject of literate programming; send a subscription request to *[litprog-request@shsu.edu](mailto:litprog-request@shsu.edu)* to join.

## Authors

Web was designed by Donald E. Knuth, based on an earlier system called DOC (implemented by Ignacio Zabala). The **tangle** and **weave** programs are themselves written in Web. The system was originally ported to Unix at Stanford by Howard Trickey, and at Cornell by Pavel Curtis.

## Referenced By

**[mft](https://linux.die.net/man/1/mft)** (1), **[pooltype](https://linux.die.net/man/1/pooltype)** (1), **[weave](https://linux.die.net/man/1/weave)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGbyGIRvzCUlVAFIcQqZfF8&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRrWIXS-6Z0aBNCM6GkT-zmZAcU2jkSSWGlISJCfJsm1lvJad1DzaarYmO5hef67JOoDekAurfhi2yTmTefnhg80qGRjQ)