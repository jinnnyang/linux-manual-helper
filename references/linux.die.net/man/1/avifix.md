---
title: "avifix(1): fix header of AVI-file - Linux man page"
source: "https://linux.die.net/man/1/avifix"
---

# avifix(1) - Linux man page

## Name

avifix - fix header of AVI-file

## Synopsis

**avifix** [ **-i** *name* [ **-F** *string* ] [ **-f** *val1* **,** *val2* ] [ **-N 0x** *NN* ] [ **-b** *bitrate* ] [ **-e** *rate* **[,** *bits* **[,** *channels* **]]** ] [ **-a** *num* ] [ **-v** ] ]

## Copyright

**avifix** is Copyright © by Thomas Oestreich.

## Description

**avifix** fixes the header of an AVI-file with the supplied parameters.

## Options

**-i** *name*

: Specify the name of the AVI-file.

**-F** *string*
: Specify the video codec as FourCC.  
  Possible values are **RGB** , **RIFF** and **TIFF** . ???

**-f** *val1,val2*
: Use this option to change the frame rate and scale information in the header of the AVI-file. Both values must not be < 0.

**-N** *0xnn*
: 
  Use this option to change the audio format identifier in the header of the AVI-file. Here are some possible values:
  
  0x1 PCM uncompressed audio
  
  0x50 MPEG layer-2 aka MP2
  
  0x55 MPEG layer-3 aka MP3
  
  0x2000 AC3 audio

**-b** *bitrate*
: Use this option to change the encoder bitrate in the header of the AVI-file. *bitrate* has to be given in units of kbps.

**-e** *rate[,bits[,channels]]*
: Use this option to change the audio stream parameters of in the header of the AVI-file.

**-a** *num*

Use this option to change the audio stream parameters of audio track number *num* in the header of the AVI-file.

**-v**

Print version information and exit.

## Examples

The command

**avifix -i my_file.avi -f 30,1**

changes the header of the file *my_file.avi* and sets the frame rate to 30 fps.

## Authors

**avifix** was written by Thomas Oestreich  
<[ostreich@theorie.physik.uni-goettingen.de](mailto:ostreich@theorie.physik.uni-goettingen.de)> with contributions from many others. See AUTHORS for details.

## See Also

**[avimerge](https://linux.die.net/man/1/avimerge)** (1), **[avisplit](https://linux.die.net/man/1/avisplit)** (1), **[tccat](https://linux.die.net/man/1/tccat)** (1), **[tcdecode](https://linux.die.net/man/1/tcdecode)** (1), **[tcdemux](https://linux.die.net/man/1/tcdemux)** (1), **[tcextract](https://linux.die.net/man/1/tcextract)** (1), **[tcprobe](https://linux.die.net/man/1/tcprobe)** (1), **[tcscan](https://linux.die.net/man/1/tcscan)** (1), **[transcode](https://linux.die.net/man/1/transcode)** (1)

## Referenced By

**[aviindex](https://linux.die.net/man/1/aviindex)** (1), **[avisync](https://linux.die.net/man/1/avisync)** (1)