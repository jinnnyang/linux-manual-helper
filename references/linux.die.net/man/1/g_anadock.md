---
title: g_anadock(1) - Linux man page
source: "https://linux.die.net/man/1/g_anadock"
---

# g_anadock(1) - Linux man page

## Name

g_anadock - cluster structures from Autodock runs

**VERSION 4.5.4-dev-20110404-bc5695c**

## Synopsis

**g_anadock -f** *eiwit.pdb* **-ox** *cluster.pdb* **-od** *edocked.xvg* **-of** *efree.xvg* **-g** *anadock.log* **-[no]h -[no]version -nice** *int* **-xvg** *enum* **-[no]free -[no]rms -cutoff** *real*

## Description

**g_anadock** analyses the results of an Autodock run and clusters the structures together, based on distance or RMSD. The docked energy and free energy estimates are analysed, and for each cluster the energy statistics are printed.

An alternative approach to this is to cluster the structures first using **g_cluster** and then sort the clusters on either lowest energy or average energy.

## Files

**-f** *eiwit.pdb* **Input** Protein data bank file

**-ox** *cluster.pdb* **Output** Protein data bank file

**-od** *edocked.xvg* **Output** xvgr/xmgr file

**-of** *efree.xvg* **Output** xvgr/xmgr file

**-g** *anadock.log* **Output** Log file

## Other Options

**-[no]h** *no* Print help info and quit

**-[no]version** *no* Print version info and quit

**-nice** *int* **0** Set the nicelevel

**-xvg** *enum* **xmgrace** xvg plot formatting: **xmgrace** , **xmgr** or **none**

**-[no]free** *no* Use Free energy estimate from autodock for sorting the classes

**-[no]rms** *yes* Cluster on RMS or distance

**-cutoff** *real* **0.2** Maximum RMSD/distance for belonging to the same cluster

## See Also

*****[gromacs](https://linux.die.net/man/7/gromacs)** (7)***

More information about **GROMACS** is available at <[http://www.gromacs.org/](http://www.gromacs.org/)>.