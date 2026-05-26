---
title: fio_generate_plots(1) - Linux man page
source: "https://linux.die.net/man/1/fio_generate_plots"
---

# fio_generate_plots(1) - Linux man page

## Name

fio_generate_plots - Generate plots for Flexible I/O Tester

## Synopsis

**fio_generate_plots** title

## Description

This manual page documents briefly the **fio_generate_plots** command. This manual page was written for the Debian distribution because the original program does not have a manual page.

**fio_generate_plots** is a shell script that uses gnuplot to generate plots from fio run with --latency-log (-l) and/or --bandwidth-log (-w). It expects the log files that fio generated in the current directory.

## Options

The script takes the title of the plot as only argument. It does not offer any additional options.

## Author

fio_generate_plots was written by Jens Axboe <[jens.axboe@oracle.com](mailto:jens.axboe@oracle.com)>, now Jens Axboe <[jaxboe@fusionio.com](mailto:jaxboe@fusionio.com)>.

This manual page was written by Martin Steigerwald <[ms@teamix.de](mailto:ms@teamix.de)>, for the Debian project (but may be used by others).