---
title: pkeyparam(1) - Linux man page
source: "https://linux.die.net/man/1/pkeyparam"
---

# pkeyparam(1) - Linux man page

## Name

pkeyparam - public key algorithm parameter processing tool

## Synopsis

**openssl pkeyparam** [ **-in filename** ] [ **-out filename** ] [ **-text** ] [ **-noout** ] [ **-engine id** ]

## Description

The **pkey** command processes public or private keys. They can be converted between various forms and their components printed out.

## Command Options

**-in filename**

: This specifies the input filename to read parameters from or standard input if this option is not specified.

**-out filename**
: This specifies the output filename to write parameters to or standard output if this option is not specified.

**-text**
: prints out the parameters in plain text in addition to the encoded version.

**-noout**
: do not output the encoded version of the parameters.

**-engine id**
: specifying an engine (by its unique **id** string) will cause **pkeyparam** to attempt to obtain a functional reference to the specified engine, thus initialising it if needed. The engine will then be set as the default for all available algorithms.

## Example

Print out text version of parameters:

```
openssl pkeyparam -in param.pem -text
```

## Notes

There are no **-inform** or **-outform** options for this command because only PEM format is supported because the key type is determined by the PEM headers.

## See Also

**[genpkey](https://linux.die.net/man/1/genpkey)** (1), **[rsa](https://linux.die.net/man/1/rsa)** (1), **[pkcs8](https://linux.die.net/man/1/pkcs8)** (1), **[dsa](https://linux.die.net/man/1/dsa)** (1), **[genrsa](https://linux.die.net/man/1/genrsa)** (1), **[gendsa](https://linux.die.net/man/1/gendsa)** (1)