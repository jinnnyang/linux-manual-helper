---
title: fbgs(1) - Linux man page
source: "https://linux.die.net/man/1/fbgs"
---

# fbgs(1) - Linux man page

## Name

fbgs - poor man's PostScript/pdf viewer for the linux framebuffer console

## Synopsis

**fbgs [ options ] file**

## Description

**fbgs** is a simple wrapper script which takes a PostScript or pdf file as input, renders the pages using ghostscript into a temporary directory and finally calls fbi to display them.

## Options

fbps understands all fbi options (they are passed through). Additionally you can specify -l, -xl or -xxl to get the pages rendered with 100, 120 or 150 dpi (default is 75). You can use option -p <password> if your PDF file requires password. With -c you can ask fbgs to render the pages in color.

## See Also

***[fbi](https://linux.die.net/man/1/fbi)** (1)* , ***[gs](https://linux.die.net/man/1/gs)** (1)*

## Author

Gerd Knorr <[kraxel@bytesex.org](mailto:kraxel@bytesex.org)>