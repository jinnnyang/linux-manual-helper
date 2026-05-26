---
title: "ikec(1): Internet Key Exchange Connect - Linux man page"
source: "https://linux.die.net/man/1/ikec"
---

# ikec(1) - Linux man page

## Name

**ikec** - Internet Key Exchange Connect

## Synopsis

**ikec** [ **-r** *name* ] [ **-u** *username* ] [ **-p** *password* ] [ **-a** ]

## Description

The **ikec** Qt GUI application provides a simple interface for users to interact with **[iked](https://linux.die.net/man/8/iked)** (8) ( Shrew Soft IKE Daemon ). This interface allows a user to control an IPsec VPN Client connection with a remote gateway. The parameters used for the connection are described in a Site Configuration file. For more information about managing Site Configuration files, please see the **[ikea](https://linux.die.net/man/1/ikea)** (1) man page. Please note, the ikec application is not typically started directly by a user but as a sub-process of the **[ikea](https://linux.die.net/man/1/ikea)** (1) Qt GUI application.

The options are as follows:

```
-r   name '            Specify the Site Configuration name.
```

: 
  **-u** *username*  
  Specify the Xauth username for the connection.
  
  **-p** *password*  
  Specify the Xauth password for the connection.
  
  **-a** ' Automatically initiate the connection.
  
  ## Return Values

The command exits with 0 on success, and non-zero on errors.

## See Also

**[ikea](https://linux.die.net/man/1/ikea)** (1), **[iked](https://linux.die.net/man/8/iked)** (8),

## History

The **ikec** program was written by Matthew Grooms ( [mgrooms@shrew.net](mailto:mgrooms@shrew.net) ) as part of the Shrew Soft ( [http://www.shrew.net](http://www.shrew.net/) ) family of IPsec products.

BSD Febuary 2, 2007 BSD