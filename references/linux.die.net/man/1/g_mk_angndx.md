---
title: g_mk_angndx(1) - Linux man page
source: "https://linux.die.net/man/1/g_mk_angndx"
---

# g_mk_angndx(1) - Linux man page

## Name

mk_angndx - generates index files for g_angle

**VERSION 4.5.4-dev-20110404-bc5695c**

## Synopsis

**mk_angndx -s** *topol.tpr* **-n** *angle.ndx* **-[no]h -[no]version -nice** *int* **-type** *enum* **-[no]hyd -hq** *real*

## Description

**mk_angndx** makes an index file for calculation of angle distributions etc. It uses a run input file ( **.tpx** ) for the definitions of the angles, dihedrals etc.

## Files

**-s** *topol.tpr* **Input** Run input file: tpr tpb tpa

**-n** *angle.ndx* **Output** Index file

## Other Options

**-[no]h** *no* Print help info and quit

**-[no]version** *no* Print version info and quit

**-nice** *int* **0** Set the nicelevel

**-type** *enum* **angle** Type of angle: **angle** , **dihedral** , **improper** or **ryckaert-bellemans**

**-[no]hyd** *yes* Include angles with atoms with mass 1.5

**-hq** *real* **-1** Ignore angles with atoms with mass 1.5 and |q| hq

## See Also

*****[gromacs](https://linux.die.net/man/7/gromacs)** (7)***

More information about **GROMACS** is available at <[http://www.gromacs.org/](http://www.gromacs.org/)>.