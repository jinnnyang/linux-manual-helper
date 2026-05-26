---
title: "ownership(8): Compaq ownership tag retriever - Linux man page"
source: "https://linux.die.net/man/8/ownership"
---

# ownership(8) - Linux man page

## Name

ownership - Compaq ownership tag retriever

## Synopsis

**ownership** [ **OPTIONS** ]

## Description

**ownership** retrieves and prints the "ownership tag" that can be set on Compaq computers. Contrary to all other programs of the **dmidecode** package, **ownership** doesn't print any version information, nor labels, but only the raw ownership tag. This should help its integration in scripts.

## Options

**-d** , **--dev-mem FILE**
: Read memory from device **FILE** (default: **/dev/mem** )

**-h** , **--help**
: Display usage information and exit

**-V** , **--version**
: 
  Display the version
  
  and exit

## Files

*/dev/mem*

## Author

Jean Delvare

## See Also

***[biosdecode](https://linux.die.net/man/8/biosdecode)** (8)* , ***[dmidecode](https://linux.die.net/man/8/dmidecode)** (8)* , ***[mem](https://linux.die.net/man/4/mem)** (4)* , ***[vpddecode](https://linux.die.net/man/8/vpddecode)** (8)*