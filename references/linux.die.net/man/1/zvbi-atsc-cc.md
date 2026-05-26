---
title: "zvbi-atsc-cc(1): ATSC Closed Caption decoder - Linux man page"
source: "https://linux.die.net/man/1/zvbi-atsc-cc"
---

# zvbi-atsc-cc(1) - Linux man page

## Name

zvbi-atsc-cc - ATSC Closed Caption decoder

## Synopsis

**zvbi-atsc-cc [ options ] [-n] station name**

## Description

**zvbi-atsc-cc** captures ATSC TV transmissions using a Linux DVB device and decodes the enclosed Closed Caption data. It can record both NTSC caption (EIA 608-B) and DTVCC caption (CEA 708-C).

## Options

**-? -h --help --usage**

: Print a short usage message.

**-q --quiet**
: Suppress all progress and error messages.

**-v --verbose**
: Increase verbosity.

**Device options**

**-a** number
**--adapter-num** number
: Select a different DVB device to capture the signal (/dev/dvb/adapterN). The default is adapter 0.

**-i** number
**--frontend-id** number
: Select a different frontend on the DVB device (/dev/dvb/adapterN/frontendM). Most devices have only one frontend. The default is frontend 0.

**-d** number
**--demux-id** number
: Select a different demultiplexer on the DVB device (/dev/dvb/adapterN/demuxM). Most devices have only one demultiplexer. The default is demultiplexer 0.

**-r** number
**--dvr-id** number
: Select a different DVR interface on the DVB device (/dev/dvb/adapterN/dvrM). Most devices have only one DVR interface. The default is DVR interface 0.

**-T**

**--ts**

Decode an MPEG-2 Transport Stream on standard input instead of opening a DVB device.
: **zvbi-ntsc-cc** still needs a station name to determine the Program ID of the video elementary stream it should extract.

**Tuning options**

**-e** file name
**--channel-conf** file name
: To tune in a TV station **zvbi-ntsc-cc** needs a channel configuration file. We use the config file of the **azap** tuning tool from the linuxtv-dvb-apps package. You can create it with the **scan** tool from the same package.
: 
  This option selects a different channel configuration file. The default is
  
  ```
  $HOME/.azap/channels.conf
  ```

**-L --list**
: List all stations in the channel configuration file and their transponder frequency.

**-n** station name
**--station** station name
: The station to tune in. Usually the **-n** can be omitted.
: **zvbi-ntsc-cc** can record caption from multiple stations at once if they share a transponder frequency. Just specify multiple station names on the command line to enable this.

**Caption options**

With the caption and XDS options you must specify for each station which data **zvbi-ntsc-cc** should extract. If multiple station names are given these options apply to the next station on the command line.
**-c --cc**
: Print any received caption on standard output.

**-C** file name
**--cc-file** file name
: Append any received caption to the specified file.

**-l** number
**--channel** number
: Print NTSC Closed Caption channel 1, 2, 3 or 4 on standard output.

**-1** ... **-4** file name
**--cc1-file** ... **--cc4-file** file name
: Filter out NTSC Closed Caption channel CC1 ... CC4 and append the text to the specified file. CC1 is the primary, CC3 the secondary caption service. If both services are transmitted CC1 usually carries English, CC3 Spanish caption.

**-5** ... **-8** file name
**--t1-file** ... **--t4-file** file name
: Filter out NTSC Text service T1 ... T4 and append the text to the specified file.

**-9** ... **-0** file name
**--s1-file** ... **--s2-file** file name
: Filter out DTVCC service 1 or 2 and append the text to the specified file. Service 1 is the primary, service 2 the secondary caption service. If both services are transmitted service 1 usually carries English, service 2 Spanish caption.
: Digital TV stations are supposed to transmit language codes and other information about the available caption services but these are not presently evaluated. **zvbi-atsc-cc** filters out text which does not appear to be caption, such as tickers or vertically printed text.

**-b --no-webtv**
: Do not print WebTV links.

**-m --timestamps**
: Prepend timestamps (YYYYMMDDHHMMSS) to caption lines.

**-s --sentences**
: Print caption one sentence at a time.

**-j** type
**--format** type
: When type is "plain" **zvbi-atsc-cc** prints caption and XDS text without any markup. When type is "vt100" it faithfully reproduces the caption foreground and background color, italic and underline attributes by inserting VT.100 terminal control codes. With type "ntsc-cc" it mimics the output of the **ntsc-cc** and **zvbi-ntsc-cc** tool, which is also the default.
: **zvbi-atsc-cc supports all Closed Caption character sets and** converts to the encoding of the current locale, usually UTF-8.

**-p --plain**
: Same as **-j plain**

**XDS options**

**-x --xds**
: Print all received XDS data on standard output.

**-X** file name
**--xds-file** file name
: Filter out eXtended Data Service data (station name, program name, program rating etc.) and append it as text to the specified file.

**-f** type[,type]*
**--filter** type[,type]*
: Filter out specific XDS information: all, call (station call sign), desc (program synopsis), length, network, rating, time, timecode, timezone, title. Multiple **-f** options accumulate. The default is "all".

## Examples

```
zvbi-ntsc-cc -c NJN-HD

zvbi-ntsc-cc --cc1-file wnyw.txt WNYW-DT --cc1-file wwor.txt WWOR-DT

(NJN-HD, WNYW-DT and WWOR-DT are TV stations in New York.)
```

## Files

*$HOME/.azap/channels.conf*

## See Also

zvbi-ntsc-cc, azap

[http://zapping.sourceforge.net](http://zapping.sourceforge.net/)

## Authors

Michael H. Schimek (mschimek AT users.sourceforge.net)  
[timecop@japan.co.jp](mailto:timecop@japan.co.jp)  
Mike Baker  
Mark K. Kim

## Copyright

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.