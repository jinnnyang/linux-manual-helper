---
title: "obprop(1): print standard molecular properties - Linux man page"
source: "https://linux.die.net/man/1/obprop"
---

# obprop(1) - Linux man page

## Name

**obprop** - print standard molecular properties

## Synopsis

**obprop** *filename*

: 
  ## Description

The obprop program is a tool to print a set of standard molecular properties for all molecules in a file. It also serves as example code for using the Open Babel library (libopenbabel).

Output format includes:  
name [ *Name* ]  
formula [ *Formula* ]  
mol_weight [ *Molecular Weight* ]  
exact_mass [ *Isotopic Mass* ]  
canonical_SMILES [ *String* ]  
num_atoms [ *Number* ]  
num_bonds [ *Number* ]  
num_residues [ *Number* ]  
sequence [ *Residue Sequence* ]  
num_rings [ *Number of Rings (by SSSR)* ]  
logP [ *Number (octanol-water partition)* ]  
PSA [ *Number (topological polar surface area)* ]  
MR [ *Number (molar refractivity)* ]  
$$$

The "$$$" is the separator between multiple molecular entries in a file

## Examples

obprop pyridines.sdf

## See Also

**[babel](https://linux.die.net/man/1/babel)** (1), **[obchiral](https://linux.die.net/man/1/obchiral)** (1), **[obfit](https://linux.die.net/man/1/obfit)** (1), **[obgrep](https://linux.die.net/man/1/obgrep)** (1), **[obrotate](https://linux.die.net/man/1/obrotate)** (1).

The web pages for Open Babel can be found at: < **[http://openbabel.org/](http://openbabel.org/)** >

## Authors

The obprop program was contributed by Fabien Fontaine

Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see < **[http://openbabel.org/wiki/THANKS](http://openbabel.org/wiki/THANKS)** >

## Copyright

Copyright © 2003 by Fabien Fontaine  
Some portions Copyright © 2004-2007 by Geoffrey R. Hutchison and other contributors.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

Open Babel 2.2 July 4, 2008 Open Babel 2.2