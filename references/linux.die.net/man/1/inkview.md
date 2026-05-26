---
title: inkview(1) - Linux man page
source: "https://linux.die.net/man/1/inkview"
---

# inkview(1) - Linux man page

## Name

inkview - slideshow program which uses SVG files

## Synopsis

**inkview** [ *FILES* ] ... [ *somewhere/*.svg* ] ...

## Description

Inkview is a slideshow program which uses SVG files. One or more *FILES* may be specified on the command-line and the slideshow will consist of the files supplied on the command line in the given order.

## Keybindings

Left or Page Up: show previous slide  
Right, Page Down, or space bar: show next slide  
Up: go to first slide  
Down: go to last slide  
Escape, q or Q: quit  
F11: go to fullscreen mode/revert back to window mode  
Return: pop up window with slide buttons (first, prev, next, last)

## Examples

You can use the command **inkview /usr/share/inkscape/examples/*.svg*** to browse through the examples included in the inkscape package.

## Options

There are no options yet.

## Todo

add a default SVG for when a document does not load.  
add a usage/help command line switch

## See Also

*****[inkscape](https://linux.die.net/man/1/inkscape)** (1)*** and the inkview related part of the inkscape wiki:

[http://www.inkscape.org/wiki/index.php/Inkview](http://www.inkscape.org/wiki/index.php/Inkview)

[http://www.inkscape.org/](http://www.inkscape.org/)

## Authors

Johan Ceuppens

This codebase owes its existence to a large number of contributors throughout its various incarnations. See ***[inkscape](https://linux.die.net/man/1/inkscape)** (1)* for more information.

This man-page was written by Wolfram Quester <[wolfi@mittelerde.physik.uni-konstanz.de](mailto:wolfi@mittelerde.physik.uni-konstanz.de)>