---
title: fwlogwatch(8) - Linux man page
source: "https://linux.die.net/man/8/fwlogwatch"
---

# fwlogwatch(8) - Linux man page

## Name

fwlogwatch - a firewall log analyzer and realtime response agent

## Synopsis

**fwlogwatch** [ *options* ] [ *input_files* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CuthmlsgCapnPGPWV_tMPrqGc2QfSqLOEhwGk8fWXyRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3QFP0LPoPCjkUY8V_jTMr2bOPwJJIlyqfNACwT_gvhNdxTJ9lGxm7-rxfIb-aIC33xuEhvFnGYfKSDh48adDsZp0b52YO7urmLHzUdI4tMZeGb906kkkAyOPg3RfwvIjxC3V22jAc3U3Jjme2vuiHWUiitZCiY9YvzsLE8zMVAbNr0DZQh7d1S2fLvaQVGUtDwf9GT7FKpl9WmzXj-tXP5C83jQsHL5URVCzSNBujSbU9k1m45ktM1jcTfBQPtbVqzthmL_q6EBOxU9sCjPFuBUqhFjSgE1WE_radUwuSsAE_OTmltkFiAWEjs_WV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKf338mPs5QDsQlXKcyVnbTmiIAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCLH248mPs5QDFfWKfwQdrhAne_ANAogOCdgTC9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADgSeZAEgoxODYyNzc5NjQyGAGyGAkSAotPGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImfLjyY-zlAMV9Yp_BB2uECd7EAEYASAAEgJQrfD_BwE&num=1&cid=CAQS0gEABaugfeG47LXHgp9fa4BUu7lOe6-IdDBSuePhxv1G8gbHRHfnyiQOndJju03KEeySBn8FQuueeC-_JEBNFdSxYw-ERgxElbA1xUEKVrAnUuxkteMHipVZ3AsNhIcq5-QQb_0pAI3oTOkkDL2qz7nJIx4-PHfYIKMZj-6iNmBOSTKLX8mQ8mRhMuXEx40fUetMNjdnjCnsDPGZUWirWA_KtWk1mvIdkAatU-mDzqIX0GTK4NKnAHndM16bfGrsKedIDbBF8jqtqpHfKzL-5bXQ-pcYAQ&sig=AOD64_3KeKMD0isL0-Buxu3TwIaZJDa9sA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMImfLjyY-zlAMV9Yp_BB2uECd7EAEYASAAEgJQrfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVVxVEqhW0a2vyjDvM1xpk_w3_9wRC8EUF3K_tOz8KBh0GL-zyuoYK90cXs58OXH8lo_KX2aM3r7PK_emkEY3R65K_89eht79I9DtDO4qIK0dQwB0yR1p5CRAA3Y--lLwrkuAoZ5IvoC2ncypieFl6U_GFfcGOQgKscsEYM8xMXq4QmbMgF42Ya8VVZFm6irXrFBJzEqFPFQZzeVAHuh0KYb0yxjkLvHB1_xo5BA2HsgMIrrKyuzcwLLNOGTvzAxwvtKbP-HgzAqmq2TBpDDCcIjZlVn8oONcbhM-rKzOmubYMI6qROMwgL8-G7iu3OLT0zjL22JU1oPEIniuQz169jkdeoG3xskYVJIS3ImIEf1JONbrOmjjEBwd6_VaNZMvUkbzGMPOyvtOMbv3utql8WcZci0fIc9i9tP608LlA1QgZhM4PaHVYKi3RzadkoY1KPop7OpwuFU41JHB9mcR6vmaiZi7KxD5sV22K7PtAAD9cgGj22WpsesdK0E4ylpdXxrdDpcouF2s2UOFPYAv7jiRKgPGDmG1djLt6b8KExDZqJ3_OxysajYAyhZKNLN_ntoc8k6fvbdgLTIENImW5klvfEuVhpiNwiYDcnA9qejN4sSW-uWxK0esFpPiv9WV4aQSk-nUWyZT33OC-VJ4gR-NWv4CfCaeqcslWnN2r-FuM6mGA8RFbhsmVvxgpbssREI-xEZt0B1GvXBzAvcwBWty4GcY3FLAI-oIrdy6LD54uj3hEIUf4dZ25cyfFLkfHLegS_IFYv4STxpj7oy32eYLVq9z8HrTu8ES12rkO9P_OmSkyHjzyLu2nw2aG2nOTfUsZ2QFP9kCi8XfQTZRe42ty_r7C6QtVTUqru8TVfwgItsYdroz2JMqVz9jL20AUs2u3NWaCbw2HGa-xpbdGBGZsvSP5wogdUedFQFhqNPrGNxD1LAp5wNfG81a02W8l3zGNcO5aGc_EuVtNi0ZRpqil3FNWYUjbEnqybUMMWKBKbpTweS81bjl49Y9c6-4e2AJTWZSDq8Lhj8HDzKCD4miOCR-eMDj5Jmz8K-ZdbglYs4n_wW7PDK58ofqJJHwNQmvQfbHodqQW3lBzNCxHm6URkUVOfkCvS2fbb7NHurgtHkZaU5fyo-bAuzz2PqY7raGc4doYZ6iJnu5Z5fpgYmeljx5glXIUMHo-4-ojXH0sPZuRxTtSG2OXmvabUm4G6O4NZUNAOqjhvdq6X8SIV0xq3y3eemjqMuw3wI4vienADJyk6L0yPS0fXzQjj_hdoiHqJ_l-9DemIAPDTZ_6cxo5BJJfHwiAFOr6OKuo6MgssY8te6UD-TpuzpMeIn2LD3uCRGJA58p-ehs1lUzdmvL0v2vfO9huCAsRa42mSS0daHRdCoS4Nv9i5E-E9tZEWL97Q9lhn23N0JhdxYYVdpeDEdiA9tndlA-6klM2IvvGbgqTpSZG9U06-v43ok6Ea82kzLAi9Yqfwg5hhrafujuezReq99O5Q4qZ2EXjevdINVBn01QiTezzfZLadeRP1Pki9HEdRT-O4nQhCmUVVvsHpR8wCciMQ20_eO6syKP9h9ZhKJXJxKeVwqX9-lozp3v71mkyczA4aruG3V_5ppR9LtHjPVIXyCP6WjjFeMC6tchK3IifmXLJwUIE8EVhI4s7pOLWKspxY9G6L_Xkuq9iChMhdf9xJn2uUuvFGWPnI5LbzeMyUr--17o6-QofcNDt1D45HFF95Cmdhr0MqrtyGahdHfC5ywxiPPM3LOeEr5n2jrIQnUEUjA5ZZ-gB8MtH7YmwCnY4xuh309ETU41BFz9atKctT5JSbVC7-y0Hp8hBtd97AiP0u3fgWgdyI46anEsa92i3CAMlBj-SKGKi5Ee5hUD_pWeYrKEys8Q2MBReAN90CC-CCHjoHdtSB2mNvFA-aZyey9e90zv3kpGJwFUjIl1_mbGOunMDhBjedty1u9EbDXz1_0SDYFdhxnFMSIxcy-MGRp7OQ3O7n4eey8KAERkGm4gw2qQ5Nh9xZOo_2kEv0HPtzRAzO8CJt6Hwj9x1PLCx0zwR11hnYm_x_Z2mkKHnr0yN3n-hIMNIlYBvyWvhYMbJhk2uJswMmKrvlApBJtWh7vRATfutZ-nSx32RFHiCKXfqK9T8ilWs1ZksLrbgeqSLzRS0sL3A7xXiWJ1mhakPLf7Hh8y7r2SO2ZuRBH2u1meLAXGMd2UoCPF0_XBIEvmcwxGyVBjqgUnvnHvffXtlIALvSNhRcusZho072Hl_gr42Nyot8CeQaHL8ZiMqR1zYxbQfDcGwVDufIIxTzFU-eWpetarr1xJE-p4KPV-xPNkkUPBuNcQqiF8R8_V7JcpyzRzponSc8CwTFnH31&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTPj4JfivYGJZVGZ_SKxnLSUchtikxxo7QG5j2CdIjQMLsDID5du6vPhQcvajDaZwtIz16zg71WjIgbX9DclEdLWOOE6g) **fwlogwatch** produces Linux ipchains, Linux netfilter/iptables, Solaris/BSD/Irix/HP-UX ipfilter, ipfw, Cisco IOS, Cisco PIX/ASA, NetScreen, Elsa Lancom router and Snort IDS log summary reports in plain text and HTML form and has a lot of options to analyze and display relevant patterns. It also can run as daemon (with web interface) doing realtime log monitoring and reporting anomalies or starting attack countermeasures.

## General Options

These options are independent from the main modes of operation.

-h
: Show the available options.

-L
: Show time of the first and the last log entry. The input **file** (s) can be compressed or plain log **file** (s). Summary mode will show the time of the first and last packet log entry, this log times mode will show the time of the first and last entry overall.

-V
: Show version and copyright information and the options used to compile fwlogwatch.

## Global Options

The global options for all modes are:

-b
: Show the amount of data in bytes this entry represents, this is the sum of total packet lengths of packets matching this rule (obviously only available for log formats that contain this information).

-c *config*
: Use the alternate configuration file *config* instead of the default configuration file **/etc/fwlogwatch.config** (which does not need to exist). Only options not specified in the files can be overridden by command line options.

-D
: Do not differentiate destination IP addresses. Useful for finding scans in whole subnets.

-d
: Differentiate destination ports.

-E *format*
: Specific hosts, ports, chains and branches (targets) can be selected or excluded, selections an exclusions can be added and combined. The *format* is composed of one of the functions *i* include or *e* exclude, then one of the parameters *h* host, *p* port, *c* chain or *b* branch. In case of a host or port a third parameter for *s* source or *d* destination is needed. Finally, the object is directly appended, in case of a host this is an IP address (networks can be specified in CIDR format), port is a number and chain and branch are strings. To show entries with destination port 25 you would use **-Eipd25** and to exclude entries which have the class C network 192.168.1.0 as source or belong to the chain INPUT: **-Eehs192.168.1.0/24 -EecINPUT**

-M *number*
: If you only want to see a fixed maximum amount of entries (e.g. the "top 20") this option will trim the output for you.

-m *count*
: When analyzing large amounts of data you usually aren't interested in entries that have a small count. You can hide entries below a certain threshold with this option.

-N
: Enable service lookups. Port numbers will be looked up in /etc/services.

-n
: Enable DNS lookups. Host names will be resolved (reverse and forward lookup with a warning if they don't match). This makes summary generation very slow if a lot of different hosts appear in the log file. Resolved host names are cached.

-O *order*
: This is the sort order of the summary and packet cache. Since entries often are equal in certain fields you can sort by several fields one after another (the sort algorithm is stable, so equal entries will remain sorted in the order they were sorted before). The sort string can be composed of up to 11 fields of the form **ab** where **a** is the sort criteria: *c* count, *t* start time, *e* end time, *z* duration, *n* target name, *p* protocol, *b* byte count (sum of total packet lengths), *S* source host, *s* source port, *D* destination host and *d* destination port. **b** is the direction: *a* ascending and *d* descending. Sorting is done in the order specified, so the last option is the primary criteria. The default in summary mode is *tacd* (start with the highest count, if two counts match list the one earlier in time first) of which *ta* is built in, so if you specify an empty sort string or everything else is equal entries will be sorted ascending by time. The realtime response mode default is *cd* ( *ta* is not built in).

-P *format*
: Only use certain parsers, where the log *format* can be one or a combination of: *i* ipchains, *n* netfilter, *f* ipfilter, *b* ipfw, *c* Cisco IOS, *p* Cisco PIX/ASA, *e* NetScreen, *l* Elsa Lancom and *s* Snort. The default is to use all parsers except the ones for NetScreen, Elsa Lancom and Snort logs.

-p
: Differentiate protocols. This is activated automatically if you differentiate source and/or destination ports.

-s
: Differentiate source ports.

-U *title*
: Set *title* as title of the report and status page.

-v
: Be verbose. You can specify it twice for more information. In very verbose mode while parsing the log file you will see "." for relevant packet filter log entries, "r" for 'last message repeated' entries concerning packet filter logs, "o" for packet filter log entries that are too old and "_" for entries that are not packet filter logs.

-y
: Differentiate TCP options. All packets with a SYN are listed separately, other TCP flags are shown in full format if they are available (ipchains does not log them, netfilter and ipfilter do, Cisco IOS doesn't even log SYNs).

## Log Summary Mode

This are additional options that are only available in log summary mode:

-e
: Show timestamp of last packet logged. End times are only available if there is more than one packet log entry with unique characteristics.

-l *time*
: Process recent events only. See **TIME FORMAT** below for the time options.

-o *file*
: Specify an output file.

-S
: Do not differentiate source IP addresses.

-T *email*
: The summary will be sent by email to this address. If HTML output is selected the report will be embedded as attachment so HTML-aware mail clients can show it directly.

-t
: Show timestamp of first packet logged.

-W
: Look up information about the source addresses in the whois database. This is slow, please don't stress the registry with too many queries.

-w
: Produce output in HTML format.

-z
: Show time interval between start and end time of packet log entries. This is only available if there is more than one packet log entry with unique characteristics.

## Realtime Response Mode

-R
: Enter realtime response mode. This means: detach and run as daemon until the TERM signal (kill) is received. The HUP signal forces a reload of the configuration file, the USR1 signal forces fwlogwatch to reopen and read the input file from the beginning (useful e.g. for log rotation). All output can be followed in the system log.

-a *count*
: Alert threshold. Notify or start countermeasures if this limit is reached. Defaults to 5.

-l *time*
: Forget events that happened this long ago (defaults to 1 day). See **TIME FORMAT** below for the time options.

-k *IP/net*
: This option defines a host or network in CIDR notation that will never be blocked or other actions taken against. To specify more than one, use the -k parameter again for each IP address or network you want to add.

-A
: The notification script is invoked when the threshold is reached. A few examples of possible notifications are included in fwlw_notify, you can add your own ones as you see fit.

-B
: The response script is invoked when the threshold is reached. Using the example script fwlw_respond this will block the attacking host with a new firewall rule. A new chain for **fwlogwatch** actions is inserted in the input chain and block rules added as needed. The chain and its content is removed if **fwlogwatch** is terminated normally. The example scripts contain actions for ipchains and netfilter, you can modify them or add others as you like.

-X *port*
: Activate the internal web server to monitor and control the current status of the daemon. It listens on the specified *port* and by default only allows connections from localhost. The default user name is **admin** and the default password is **fwlogwat** (since DES can only encrypt 8 characters). All options related to the status web server can be changed in the configuration file.

## Input Files

You can specify one or more input files (if none is given it defaults to **/var/log/messages** ). Relevant entries are automatically detected so combined log files (e.g. from a log host) are no problem. Compressed files are supported (except in realtime response mode where they don't make sense anyway). The '-' sign may be used for reading from standard input (stdin). In realtime response mode the file needs to be specified with an absolute path since the daemon uses the file system root (/) as working directory.

## Time Format

Time is specified as **nx** where **n** is a natural number and **x** is one of the following: *s* for seconds (this is the default), *m* for minutes, *h* for hours, *d* for days, *w* for weeks, *M* for months and *y* for years.

## Files

**/etc/fwlogwatch.config**
: Default configuration file.

**/var/log/messages**
: Default input log file.

**/var/run/fwlogwatch.pid**
: Default PID file generated by the daemon in realtime response mode if configured to do so.

## Features Only in Configuration File

The following features are only available in the configuration file and not on the command line, they are presented and explained in more detail in the sample configuration file.

HTML colors and stylesheet
: The colors of the HTML output and status page can be customized, an external cascading stylesheet can be referenced.

Realtime response options
: Verification of ipchains rules, PID file handling, the user **fwlogwatch** should run as, the location of the notification and response scripts, which address the status web server listens on, which host can connect, the refresh interval of the status page and the admin name and password can be configured.

## Security

Since **fwlogwatch** is a security tool special care was taken to make it secure. You can and should run it with user permissions for most functions, you can make it setgid for a group **/var/log/messages** is in if all you need is to be able to read this file. Only the realtime response mode with activated ipchains rule analysis needs superuser permissions but you might also need them to write the PID file, for actions in the response script and for binding the default status port. However, you can configure fwlogwatch to drop root privileges as soon as possible after allocating these resources (the notification and response scripts will still be executed with user privileges and log rotation might not work).

## Author

Boris Wesslowski <[bw@inside-security.de](mailto:bw@inside-security.de)>