---
title: tccat(1) - Linux man page
source: "https://linux.die.net/man/1/tccat"
---

# tccat(1) - Linux man page

## Name

tccat - concatenate multimedia streams from medium and print on the standard output

## Synopsis

**tccat**
: **-i** *name* [ **-t** *magic* ] [ **-T** *title[,chapter[,angle]]* ] [ **-L** ] [ **-S** *n* ] [ **-P** ] [ **-a** ] [ **-d** *mode* ] [ **-v** ]

## Copyright

**tccat** is Copyright © by Thomas Oestreich.

## Description

**tccat** is part of and usually called by **transcode** .  
However, it can also be used independently.  
**tccat** reads source (from stdin if not explicitely defined) and prints on the standard output. Directory contents is concatenated, if source files have the same format. Multiple AVI-files are also supported.

## Options

**-i *name***
: Specify input source. If ommited, *stdin* is assumed.  
  You can specify a file, directory, device, mountpoint or host address as input source. **tccat** usually handles the different types correctly.

**-t** *magic*
: Tell **tccat** about the type of input. Currently only **dvd** is supported - any other parameter will be ignored.

**-T *title*** [ **, *chapter*** [ **, *angle*** ]]
: Select DVD *title* and extract only a single *chapter* with selected viewing *angle.* Setting the argument *chapter* to **-1** means to process all available chapters on the DVD.  
  If this option is given, the input type of **dvd** will also be assumed (see option **-t** ).

**-L**
: This option tells **tccat** to loop through all chapters starting at the one given with the option **-T** .

**-S** *n*
: Seek to program stream (VOB) offset *n* x2kB before starting output.

**-P**
: Stream full DVD title specified by -T.

**-a**
: Use this option to dump an AVI-file/socket audio stream. The default is to extract and concatenate AVI-file video stream.

**-d** *level*
: 
  With this option you can specify a bitmask to enable different levels of verbosity (if supported). You can combine several levels by adding the corresponding values:
  
  QUIET 0
  
  INFO 1
  
  DEBUG 2
  
  STATS 4
  
  WATCH
  
  8
  
  FLIST 16
  
  VIDCORE 32
  
  SYNC 64
  
  COUNTER 128
  
  PRIVATE 256

**-v**
: Print version information and exit.

## Notes

**tccat** is a front end for streaming various source types and is used in **transcode** 's import modules.

## Examples

The command

**tccat -i /dev/dvd -T 1,-1 | mplayer -**

reads all chapters belonging to title *1* of a DVD (assuming that /dev/dvd/ is a symbolic link to a real DVD device) and pipes a MPEG program stream into player.

## Authors

**tccat** was written by Thomas Oestreich  
<[ostreich@theorie.physik.uni-goettingen.de](mailto:ostreich@theorie.physik.uni-goettingen.de)> with contributions from many others. See AUTHORS for details.

## See Also

***[avifix](https://linux.die.net/man/1/avifix)** (1)* , ***[avimerge](https://linux.die.net/man/1/avimerge)** (1)* , ***[avisplit](https://linux.die.net/man/1/avisplit)** (1)* , ***[tcdecode](https://linux.die.net/man/1/tcdecode)** (1)* , ***[tcdemux](https://linux.die.net/man/1/tcdemux)** (1)* , ***[tcextract](https://linux.die.net/man/1/tcextract)** (1)* , ***[tcprobe](https://linux.die.net/man/1/tcprobe)** (1)* , ***[tcscan](https://linux.die.net/man/1/tcscan)** (1)* , ***[transcode](https://linux.die.net/man/1/transcode)** (1)*

## Referenced By

**[aviindex](https://linux.die.net/man/1/aviindex)** (1), **[avisync](https://linux.die.net/man/1/avisync)** (1), **[tcexport](https://linux.die.net/man/1/tcexport)** (1), **[tcmodinfo](https://linux.die.net/man/1/tcmodinfo)** (1)