---
title: "isympy(1): interactive shell for SymPy - Linux man page"
source: "https://linux.die.net/man/1/isympy"
---

# isympy(1) - Linux man page

## Name

isympy - interactive shell for SymPy

## Synopsis

**isympy** [ **-c** | **--console** ] **  
isympy** [ { **-h** | **--help** } | { **-v** | **--version** } ]

## Description

isympy is a Python shell for SymPy. It is just a normal python shell (ipython shell if you have the ipython package installed) that executes the following commands so that you don't have to:

```
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z = symbols("xyz")
>>> k, m, n = symbols("kmn", integer=True)
```

So starting isympy is equivalent to starting python (or ipython) and executing the above commands by hand. It is intended for easy and quick experimentation with SymPy. For more complicated programs, it is recommended to write a script and import things explicitly (using the "from sympy import sin, log, Symbol, ..." idiom).

## Options

**-c** *shell* , **--console=** *shell*

: 
  Use the specified shell (python or ipython) as console backend instead of the default one (ipython if present or python otherwise).
  
  Example: isympy -c python

## Files

*${HOME}/.sympy-history*

: Saves the history of commands when using the python shell as backend.

## Bugs

The upstreams BTS can be found at <[http://code.google.com/p/sympy/issues/list](http://code.google.com/p/sympy/issues/list)> Please report all bugs that you find in there, this will help improve the overall quality of SymPy.

## See Also

**[ipython](https://linux.die.net/man/1/ipython)** (1), **[python](https://linux.die.net/man/1/python)** (1)