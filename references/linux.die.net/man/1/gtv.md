---
title: "gtv(1): MPEG audio/video player with GTK+ GUI - Linux man page"
source: "https://linux.die.net/man/1/gtv"
---

# gtv(1) - Linux man page

## Name

gtv - MPEG audio (MP3) and video (MPEG-1) player with GTK+ GUI

## Synopsis

**gtv**

*file*

## Description

*gtv* is an MPEG audio and video player that uses the SDL MPEG Player Library. It can play back MPEG audio (layer 1, 2 and 3), MPEG video (MPEG-1) and MPEG system (audio and video combined) files. MPEG-2 video files (as found on DVDs) are not supported.

The video player works best on a 16 bit color depth X11 display, it works on other color depths with reduced speed as well. You'll need a CPU with 300 MHz or more to play back an MPEG system stream with 25 frames per secons (fps) at full speed.

## See Also

SMPEG home page at [http://www.lokigames.com/development/smpeg.php3](http://www.lokigames.com/development/smpeg.php3)

## Author

The SDL MPEG Player Library was written by Karl Robillard and Sam Lantinga of Loki Entertainment Software. Please report any bugs and/or fixes to [smpeg@lokigames.com](mailto:smpeg@lokigames.com).

This manual page was written by Stefan Gybas <[sgybas@debian.org](mailto:sgybas@debian.org)> for the Debian GNU/Linux system, but may be used elsewhere under the GPL.