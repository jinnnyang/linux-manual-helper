---
title: "g_eneconv(1): converts energy files - Linux man page"
source: "https://linux.die.net/man/1/g_eneconv"
---

# g_eneconv(1) - Linux man page

## Name

eneconv - converts energy files

**VERSION 4.5.4-dev-20110404-bc5695c**

## Synopsis

**eneconv -f** *ener.edr* **-o** *fixed.edr* **-[no]h -[no]version -nice** *int* **-b** *real* **-e** *real* **-dt** *real* **-offset** *real* **-[no]settime -[no]sort -[no]rmdh -scalefac** *real* **-[no]error**

## Description

With *multiple files* specified for the **-f** option:

Concatenates several energy files in sorted order. In the case of double time frames, the one in the later file is used. By specifying **-settime** you will be asked for the start time of each file. The input files are taken from the command line, such that the command **eneconv -f *.edr -o fixed.edr** should do the trick.

With *one file* specified for **-f** :

Reads one energy file and writes another, applying the **-dt** , **-offset** , **-t0** and **-settime** options and converting to a different format if necessary (indicated by file extentions).

**-settime** is applied first, then **-dt** / **-offset** followed by **-b** and **-e** to select which frames to write.

## Files

**-f** *ener.edr* **Input, Mult.** Energy file

**-o** *fixed.edr* **Output** Energy file

## Other Options

**-[no]h** *no* Print help info and quit

**-[no]version** *no* Print version info and quit

**-nice** *int* **19** Set the nicelevel

**-b** *real* **-1** First time to use

**-e** *real* **-1** Last time to use

**-dt** *real* **0** Only write out frame when t MOD dt = offset

**-offset** *real* **0** Time offset for **-dt** option

**-[no]settime** *no* Change starting time interactively

**-[no]sort** *yes* Sort energy files (not frames)

**-[no]rmdh** *no* Remove free energy block data

**-scalefac** *real* **1** Multiply energy component by this factor

**-[no]error** *yes* Stop on errors in the file

## Known Problems

- When combining trajectories the sigma and E2 (necessary for statistics) are not updated correctly. Only the actual energy is correct. One thus has to compute statistics in another way.

## See Also

*****[gromacs](https://linux.die.net/man/7/gromacs)** (7)***

More information about **GROMACS** is available at <[http://www.gromacs.org/](http://www.gromacs.org/)>.