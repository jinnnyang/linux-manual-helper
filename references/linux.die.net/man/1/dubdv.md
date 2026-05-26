---
title: dubdv(1) - Linux man page
source: "https://linux.die.net/man/1/dubdv"
---

# dubdv(1) - Linux man page

## Name

dubdv - insert audio into a digital video stream

## Synopsis

**dubdv** [ **options** ] *audio_inputfR [ filename or - for stdin ]*

## Description

**dubdv** reads the audio from a WAV file or the OSS DSP device and overwrites the existing audio in a raw DV file or stream.

**--version**
: show dubdv version number.

**-v** , **--verbose**
: show encoder statistics / status information.

**-a** , **--audio-input** = *filter-name*
: Choose audio-input-filter: [none, >wav<, dsp] WAV is the default *audio_input* format.

**-o** , **--output** = *filter-name*
: Choose output-filter: [>raw<]

**-t** , **--truncate**
: truncate output at end of DV input.

**-r** , **--repeat** = *count*
: repeat the first video frame *count* times. This option does not dub audio into the repeated frame.

Help Options

- **?** , **--help**
: Show help message.

**--usage**
: Display brief usage message.

## See Also

***[playdv](https://linux.die.net/man/1/playdv)** (1)* , ***[dvconnect](https://linux.die.net/man/1/dvconnect)** (1)* , ***[encodedv](https://linux.die.net/man/1/encodedv)** (1)* .

## Availability

See [http://libdv.sourceforge.net/](http://libdv.sourceforge.net/) for the latest version.

## Authors

**dubdv** was written by James Bowman <[jamesb@excamera.com](mailto:jamesb@excamera.com)> and Peter Schlaile <[udbz@rz.uni-karlsruhe.de](mailto:udbz@rz.uni-karlsruhe.de)>.

This manual page is based on dubdv's help message and was written by Dan Dennedy <[dan@dennedy.org](mailto:dan@dennedy.org)>.