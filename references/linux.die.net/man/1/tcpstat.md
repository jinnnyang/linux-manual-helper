---
title: "tcpstat(1): report network interface statistics - Linux man page"
source: "https://linux.die.net/man/1/tcpstat"
---

# tcpstat(1) - Linux man page

## Name

**tcpstat** - report network interface statistics

## Synopsis

**tcpstat** [ **-?haeFlp** ] [ **-B** *bps* ] [ **-b** *bps* ] [ **-f** *filter expr* ] [ **-i** *interface* ] [ **-o** *output* ] [ **-R** *seconds* ] [ **-r** *filename* ] [ **-s** *seconds* ] [ *interval* ]

: 
  ## Description
  
  '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/10116543526308746046)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVhFT9TkCauLWAdmejeYPx83luA3FvNGAhwG03v7SjxaMi4WeCxABIIeJ9QFgievFhPQToAGX8ai-QMgBAqkCN8m6RxNtiz6oAwHIA8kEqgTbAU_QujyJa3pIgBtsro83eZqYMxxsyYxCQ-GON3hgW81MsSt2wlL4KitH2e75EA_iKAa9dvHqtwyh8ghPTAXgFqMHjMXSSP1ms-w-D2K1eDQcouWUO4EJG5Fe0YgM6nHgd5iRmx9K8wE-acc5tF3ni91TdE-Y8bZNhCADiWxsBJbTEc1JbpnCSheQRdl8dy7BHSlt4tnkigQXrSP9AUtZZv-peC9-mIIDhccXy3yn6X7MOo95L8O9_WihvKm8Bi7NYdwty8T6AbvVANJVEhRXzee-ZrXtd8eh-gvj0MAE26K9z9oFiAWPtre_WKAGAoAHl6n5nRuoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJiI7MaHspQDsQmlABJ20Y9YwoAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCJOp7MaHspQDFVlPwwYdx2YZ1_ANAogOCdgTDNAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAgNvVAEgoxODYyNzc5NjQyGAGyGAkSArBTGAIiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIoqXsxoeylAMVWU_DBh3HZhnXEAEYASAAEgLBGvD_BwE&num=1&cid=CAQS_AEABaugfdOZC46sQbohI5A2KbwjdiP9tL3Y2A1ynpqHw6mevu5eZYo1dKJP8AJVlea5G7PLRT3b-s9e4V1jrfocM_FFvrrbaZDLXsjcJgPzDcrWOhHP5YtaWnZxD5zlpn1-m7kiDzW-PEQbmmTfyY9O_I3TBiN0b8LGmkl5v3H2Cnk__ZdSqEDQF1FdkcGF18YdwiT_Eci-2lgH_kzTEyn53Q1TKcj9kG15HMuu5mHVteqSn83u7sVCYrVZH-9zOWLDy6Pj0b65JUpCZD2FgO_bPzStndnYaU-wZ-32jmlepkz4lO08ovpOlq63BgnoM9LeKCJ71Rc3uabsIqsYAQ&sig=AOD64_0-ymz11qXpF021HKUA-KQDIvMrjA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://staffenix.com/lp-cow-ultimate-guide-to-get-free-robux-and-skins/%3Futm_source%3Dadwords%26utm_medium%3Dlinux.die.net%26utm_term%3D%26utm_content%3D196124561755%26utm_campaign%3D23755348751%26gad_source%3D5%26gad_campaignid%3D23755348751%26gclid%3DEAIaIQobChMIoqXsxoeylAMVWU_DBh3HZhnXEAEYASAAEgLBGvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU5nhwyAavdVXzA2r_LrvinHg_mxVVQu5wIAbxE9jXg6-TT4bk91Wwd4nNMDFRs7HXRn49qUEHmyzN1qAKqX-34l4Qd9L0OoDuAs6Wrgix-n0PcbGeSTFmWdDBG1bqjPJ6DkhbNhNE3bRezHMSI8m5NHcXqu0YL-DuchyozP_OdSb3Yi7OZCIahW5tF0d5-lAFd-mYjmzdqwZB9v13pNqgDU_P68fIYkeKW4MDOsqf5FwyLL1wuxbrBkmJIDKJ-Xr85PnxB8LGZNbeB_ZO5w6GCU_v-XqPGLzasaZtOKjzVfSr5leAmV7DllQsGZnh3X3K8u1P9vnsbIP40l7epPbkid50ejVyFdUDROtRxl1Jfb6Hj1Ywb2mqZ2jKRTNcFcf9zUW0TYwhaQcQ487rFjczgxXq9VUK-5B_tpGlXMSGM1z0qTb2ej1wtIEylrx5fcjChAXJ4kiDDOMr5hSbIedHqDWk1Kb1NY9195whKL_TFo4jgSje6uBZrhvpduqZid1eJuR2MjzXnvfFJ8-VOHuIuA2d6tJL9u8-Z5sePsSdF-2ifAYXsTpbvhnxY3huNDRyW9nDxvxIqLhIg42NmDng7hgVQUXrfD9CtIp0W36-851LnSJeODXOhadhxHOxcCXWQvEmLHITN_Jd6lyv5D4Mn-f-9SBS9M0bv-NbrAarLLEFFxGeCAhEQRooSmgthrAz4N1dMGslMMKB_0ACNqp-vJj1vt60EPHw5CBmaX--dVIt6pgGr62yrR4yirbnClnhriZiUZz8lEXv9WzLA5_E8bnRAhTxJw9GUv9uQJKr8iSX5CPF3Xd1TcpZNGh_abl4yDFNDFob_Td7lNjoltfTp-vgD6_ZQm9yZXV46rVT91MWu1lkdqHdh2_XRGvrL3KovoAbOsf8aYtTLnAxate0g7uMJe1ET1X_MPbSbSs5tXbGIMUexJMV5l-KZqmDQ4niwjWMcmr9E70K6IOMb67DRsJ8Zx2OGbB6wD1cA5MEZU9ZF4zOv7OKCnakkZ2W0m97MicFyRfjdckbSQF2vxxkX9-56W9JxJ12vh_pm1sWJyYSEDnnZeZaH5KXvkhVfbdl9OODtZpcCW9X6dWUH1ryLUEiR-ItTfamIXO75ASxU4t529t50-Fk5kMF0BpmjAEJfw_edZBCQrwx9tpKv9gS8tXbJLxBQPOCPvQrwhpyGznKDXW_6VSlE_X6XIfC34FccF_P_lSLnkU4b7RreV1onheFP56t_R4R5sWzOW_8JQEFDXlfzrQi12GW37-Jciq_Xpvap_5k0jazCG3Lm1KoyzAh4hT-fvk6PByIxP2lDijKl-B4aJycd39LZ2yO-E2jsSvloAb0MOY6mcmnFSHEWnGPBz-IFJJDZpLqGC9BZrYjJzXYqMcb9ozzwmIKzYt5_4Q5Abo4TmIH2VcVCSflGrIOY5-V1JDdaGKQdNwcPE3i0GH3opSlnr-3Mz7_WKZKEf8JUxLDJggPZ9DdiXgf41PxfqKvTJRmm5YP2eJ6irsnRXupt3U8t3Jthxk_Vfixym388KK44U81bFoXhNqy3lneSyIpGLyU6RHAi59BqpVwIkhhnU4HPCdpEQZRx0lwXFuvLMnzLnjtS7XkS8VAwv2j33DiPpbx9fXkIaM97kM4HMXXDP3zEriEznel1i0-iESZe5_KGV8By8H2HNMGGkWlRCoxMBm8sOvpzysPNA-tHfFMjjvCGrTaIpVzBJHUu8L4CmOw2UqgWKsBg0Eq1CfkVmeyP741tscab5lVt0FXEQ5_B1aYU9Hq5J0ihhJfwzZ3QR9Nlx63YeXd4zEtsZpYBjaUz6spDqtHoEPMfr96-sOIO-fvEpThf59McPzwAOsORlKaN-YkW9HNw5u6scp_ZKFaw1-CE4KYQcMEMh1_7dwSXNM6kgbC7577SU04cUdu2bDsXs7EyHEj3D3RnuCehaKoBZsDY_Gh8JePunO4bmqGzJ6lY-oG7lcL_3SgjfvEWCA9i3F5Ie6JcHdiZGCW55_0SE5MrrE7Z2Y5W0VIk-a5SMLXBbRLsCyFzbUN8K5RZA5wO2jPmOyxDZFoQjPju99KQgaHJKi4FUScJZmq8jztWe2g1I-9mhZ7RvxeaHIpLYmf28tLoGz0sKyXolZpdh-AHFCkAMM2omowqxVFs7dcdSo8lx5Hxv-APXZh0EL4H-e8b9dTvtCYZVmLaxyGbrKt2gtnfhJn8Z6NDny0eEFOri8WzfD6R9zxRg_jLQpgeH-VlBCWblzDv2X_07jen0eVB0XEvFQZUeaCes4QHSVGWvv6-D4kBNuFu9f8A2l41hiQx8UXqRyPdy5sIjxDqFdqGO8dunb1rhljaFoUJuBi15WgXCeUVFLXiuhGBNy1f9bGorAQ2Ve6UBl8hZk5DKfszvykSvHx54EUU-WDG9KdruMgCo7s1fqW5P04HE8yJxicK2PkR5JRY3eFVAfLoeA-Zupy3BZHMjQR5qf-4VcErH6LzjnyYeGtiOvZASX4q6jVk3Tdg34WyXhEji_D40B_tUUjuoH1qndZYCAKC_c9p6aAzJrKk2aRasQhrt1fL-vehUYLsg032t4W4ht1GtSvgJCLh6qZ_Xj2J4okHfze8RYF_pebCY5GkntEMwdu088edxWxrwGzYGK3B5zzRi8SYc8GP-ap49XZhUED8JNrD_NxXCFj1ZcDsyUud4QAENyPmBidqN6nTSddw192iZ8wUvsEzmkAq80EWbhXee3R7ZKfk0lwr3G1DklHYKUgHrjk6fdfv7HtdW3auvNqkzZQZcvEN7b1my4GlsHA3Wmh_d2vK6SMoVW4TdN5PLaiG388KPN_iMJC3mOd6RipHmNRTfY1xYjQ&opi=122715837)

**tcpstat** reports certain network interface statistics much like **[vmstat](https://linux.die.net/man/8/vmstat)** (8) does for system statistics. Statistics include bandwidth being used, number of packets, average packet size, and much more.

Network information is collected either by reading data from *filename* , or by directly monitoring the network interface *interface* . The default action for **tcpstat** is to automatically search for an appropriate interface, and to show current statistics on it.

*interval* is the sample interval, in seconds, in which the statistics are based upon and when in default mode, how often the display is updated. If -1 is given, then the interval is taken to be the entire length of the sample. Default is 5 seconds.

When reading data from *filename* , **tcpstat** will exit immediately after the entire file has been processed. When collecting data from *interface* , **tcpstat** will keep running unless the **-s** option had been specified.

## Options

The options are as follows:

```
-a '            Accounting mode.  Displays the estimated number of bytesper second, minute, hour, day, and month.
```

: 
  **-b** *bps* ' Bandwidth mode. Displays the total number of seconds the data-throughput exceeded *bps* , and the percentage of total time this was, as if the interface were limited to *bps* bits per second. See the *NOTES* section below to see how the *interval* affects bandwidth calculation.
  
  **-B** *bps* ' "Dumb" bandwidth mode. Displays the total number of seconds the data-throughput exceeded *bps* , and the percentage of total time this was. See the *NOTES* section below to see difference between "dumb" and normal bandwidth modes.
  
  **-e** ' Suppresses the display of empty intervals.
  
  **-F** ' Flush all output streams after printing each interval. Sometimes useful when redirecting output into a file, or piping tcpstat into another program like **[grep](https://linux.die.net/man/1/grep)** (1).
  
  **-f** *filter expr*  
  Filter the packets according the rules given by *filter expr* . For the syntax of these rules, see **tcpdump** (1). The argument must be quoted if it contains spaces in order to separate it from other options.
  
  **-h** , **-** ?' Display version and a brief help message.
  
  **-i** *interface*  
  Do a live capture (rather than read from a file) on the interface *interface* given on the command line. If *interface* is "auto" then **tcpstat** tries to find an appropriate one by itself.
  
  **-l** ' Include the size of the link-layer header when calculating statistics. (Ethernet only, right now. Usually 14 bytes per packet.)
  
  **-p** ' Set the interface into non-promiscuous mode (promiscuous is the default) when doing live captures.
  
  **-o** *format*  
  Set the output format when displaying statistics. See the *OUTPUT FORMAT* section below for a description of the syntax.
  
  **-R** *seconds*  
  Show the timestamp relative to *seconds* . Avoid this option, because it will most likely go away in future versions.
  
  **-r** *filename*  
  Read all data from *filename* , which may be a regular file, a named pipe or "-" to read it's data from standard input. Acceptable file formats include pcap ( **tcpdump** (1) files) and "snoop" format files. *filename* is usually a file created by the **tcpdump** (1) command using the "-w" option.
  
  **-s** *seconds*  
  When monitoring an interface, **tcpstat** runs for only *seconds* seconds, and then quits. When reading from a data file, **tcpstat** prints statistics for *seconds* seconds relative to the first packet seen.
  
  ## Output Format

The *output* string is any quoted string, and **tcpstat** will write this string to the stdout. In addition, **tcpstat** will substitute certain values for substrings which begin with a "%", as well as most standard **[printf](https://linux.die.net/man/3/printf)** (3) "\" escape characters. Here is a list of all substitution strings:

```
%A'      the number of ARP packets
```

%a' the average packet size in bytes

%B' the number of bytes per second

%b' the number of bits per second

%C' the number of ICMP and ICMPv6 packets

%d' the standard deviation of the size of each packet in bytes

%I' the number of IPv4 packets

%l' the network "load" over the last minute, similar to **[uptime](https://linux.die.net/man/1/uptime)** (1)

%M' the maximum packet size in bytes

%m' the minimum packet size in bytes

%N' the number of bytes

%n' the number of packets

%p' the number of packets per second

%R' same as %S, but relative to the first packet seen

%r' same as %s, but relative to the first packet seen

%S' the timestamp for the interval in seconds after the "UNIX epoch"

%s' the timestamp for the interval in seconds.microseconds after the "UNIX epoch"

%T' the number of TCP packets

%U' the number of UDP packets

%V' the number of IPv6 packets

% *number*  
switch the output to the file descriptor *number* at this point in the string. All output for each interval before this parameter is by default the standard output (file descriptor 1). Useful when redirecting the output into more than one file (or fifo) for separate statistics. Be sure you know where they are going. Writing to "dangling" file descriptors (without directing them to a specific destination) may produce unexpected results.

%%' the "%" character

The default *format* string for **tcpstat** is:

"Time:%S\tn=%n\tavg=%a\tstddev=%d\tbps=%b\n"

which will produce an output which would look similar to:

Time:940948785 n=107 avg=251.81 stddev=422.45 bps=43110.40

Time:940948790

n=99

avg=400.21

stddev=539.39

bps=63393.60

Time:940948795

n=43

avg=257.16

stddev=352.83

bps=17692.80

It is worth noting for example, that many of the protocol filters (%T, %U, etc.) may be seen as being redundant because protocols can be filtered using **-f** (see *OPTIONS* above)

## Signals

Upon receiving a SIGINT, **tcpstat** will print any remaining statistics, and then exit. Upon receiving a SIGUSR1 when printing intervals, **tcpstat** will print the current statistics immediately. This can be useful when using an interval length of "-1" to print statistics on demand.

## Files

```
/dev/bpf n '             the packet filter device
```

: 
  ## Examples

tcpstat -i fxp0

Displays the default statistics every 5 seconds of all traffic currently passing through the fxp0 network interface.

tcpstat -r file.dump

Displays the default statistics every 5 seconds from the **tcpdump** (1) generated file "file.dump".

tcpstat -f 'port (smtp or http)' -o '%S %b\n' -r file.dump 2.3

Displays every 2.3 seconds the timestamp together with smtp and http traffic throughput of the data from "file.dump", in a format which would be suitable for **[gnuplot](https://linux.die.net/man/1/gnuplot)** (1).

tcpstat -b 28800 -r file.dump 0.5

Displays what percentage of the traffic in file.dump exceeded the speed of my modem (28800 bits per second.)

## See Also

**tcpdump** (1), **[pcap](https://linux.die.net/man/3/pcap)** (3), **bpf** (4), **[printf](https://linux.die.net/man/3/printf)** (3)

## Notes

**Interval size affects bandwidth**

Due to the nature of how bandwidth is actually measured (from discrete samples of data), the bandwidth numbers displayed will vary according to the *interval* variable. Generally speaking, if you often have rapid bursts of packet data, the bandwidth reported will not reflect this when *interval* is sufficiently large. This results in an "averaging" effect, which may or may not be desired. On the other hand, if *interval* is too small (say < 0.01), this results in unrealisticaly large bandwidths for very short amounts of time.

The reason for the latter is that most network interfaces do not hand over packets bit by bit, but rather packet by packet. Thus, each packet is reported as being tranfered "instantaneously", resulting in "infinite" (or rather indeterminable) bandwidth. Thus, when counting single bits on the wire, there really is no such thing as "bandwidth" because they aren't really moving from the network stack's point of view (cf. Zeno's Paradox.)

A possible solution is to internaly spline the packet sizes together and report the bandwidth as the scalar integral over the given interval, but this has yet to be implimented, and to be honest, would be the proverbial cruise missle to destroy an ant hill.

That being said (whew!), a "good value" for *interval* is usualy somewhere between 0.5 and 2.

**Difference between normal and 'dumb' bandwidth modes.**

In normal bandwidth mode, when an interval exceeds the given bandwidth, the extra bytes are "moved" into the next interval. This has the effect of trying to imagine how overloaded an interface would be if the interface had a smaller bandwidth, yet same amount of data tried to get through.

In "dumb" bandwidth mode, each interval which exceeds the given bandwidth is simply counted. Nothin' else.

## History

**tcpstat** was first written in Winter 1998 using FreeBSD 3.0, and then finaly retrofited for Linux in Spring 2000.

## Authors

Paul Herman <[pherman@frenchfries.net](mailto:pherman@frenchfries.net)>  
Cologne, Germany.

Please send all bug reports to this address.

## Bugs

Due to a bug in libpcap, tcpstat will hang indefinately under Linux when no packets arrive. This is because the timeout in pcap_open_live() is ignored under Linux when the interface is idle, which causes pcap_dispatch() to never return.

Not tested with link types other than Ethernet, PPP, and "None" types.

There may be problems reading non-IPv4 packets across platforms when reading null type link layers. This is due to a lack of a standardized packet type descriptor in libpcap for this link type.

Snoop file formats cannot be read from stdin or named pipes.

BSD April 29, 2000 BSD