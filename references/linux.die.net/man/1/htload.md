---
title: htload(1) - Linux man page
source: "https://linux.die.net/man/1/htload"
---

# htload(1) - Linux man page

## Name

htload - reads in an ASCII-text version of the document database

## Synopsis

**htload** *[options]*

## Description

Htload reads in an ASCII-text version of the document database in the same form as the -t option of htdig and htdump. Note that this will overwrite data in your databases, so this should be used with great care.

## Options

**-a**
: Use alternate work files. Tells htload to append *.work* to database files, allowing it to operate on a second set of databases.

**-c *configfile***
: Use the specified *configfile* instead of the default.

**-i**
: Initial. Do not use any old databases. This is accomplished by first erasing the databases.

**-v**
: Verbose mode. This doesn't have much effect.

## File Formats

**Document Database**
: Each line in the file starts with the document id followed by a list of *fieldname* : *value* separated by tabs. The fields always appear in the order listed below:

**u**
: URL

**t**
: Title

**a**
: State (0 = normal, 1 = not found, 2 = not indexed, 3 = obsolete)

**m**
: Last modification time as reported by the server

**s**
: Size in bytes

**H**
: Excerpt

**h**
: Meta description

**l**
: Time of last retrieval

**L**
: Count of the links in the document (outgoing links)

**b**
: Count of the links to the document (incoming links or backlinks)

**c**
: HopCount of this document

**g**
: Signature of the document used for duplicate-detection

**e**
: E-mail address to use for a notification message from htnotify

**n**
: Date to send out a notification e-mail message

**S**
: Subject for a notification e-mail message

**d**
: The text of links pointing to this document. (e.g. <a href="docURL">description</a>)

**A**
: Anchors in the document (i.e. <A NAME=...)

**Word Database**
: While htdump and htload don't deal with the word database directly, it's worth mentioning it here because you need to deal with it when copying the ASCII databases from one system to another. The initial word database produced by htdig is already in ASCII format, and a binary version of it is produced by htmerge, for use by htsearch. So, when you copy over the ASCII version of the document database produced by htdump, you need to copy over the wordlist as well, then run htload to make the binary document database on the target system, followed by running htmerge to make the word index.

Each line in the word list file starts with the word
: followed by a list of *fieldname* : *value* separated by tabs. The fields always appear in the order listed below, with the last two being optional:

**i**
: Document ID

**l**
: Location of word in document (1 to 1000)

**w**
: Weight of word based on scoring factors

**c**
: Count of word's appearances in document, if more than 1

**a**
: Anchor number if word occurred after a named anchor

## Files

**/etc/htdig/htdig.conf**
: The default configuration file.

**/var/lib/htdig/db.docs**
: The default ASCII document database file.

**/var/lib/htdig/db.wordlist**
: The default ASCII word database file.

## See Also

Please refer to the HTML pages (in the htdig-doc package) **/usr/share/doc/htdig-doc/html/index.html** and the manual pages ***[htdig](https://linux.die.net/man/1/htdig)** (1)* , ***[htmerge](https://linux.die.net/man/1/htmerge)** (1)* and ***[htdump](https://linux.die.net/man/1/htdump)** (1)* for a detailed description of ht://Dig and its commands.

## Author

This manual page was written by Stijn de Bekker, based on the HTML documentation of ht://Dig. [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW5CjMlDYcs68qrKKmg1TlflT3RWFo5Y0XxOOznaM0MzN52Zu07t5WAPtdrMmCSWdpMeboxEZVn7suPvh85z4gRn9-t3FYVB8r_mHq_XnLZRPumaU-nf4LihHABQCOg18eSZtl3CurzAKPZQYbOVD6mWp130IyAZ_pXvewzbhtj7VMY4tUEeub8tbWusnIm9XI0-zIP6hqUaVKLFxA0BpFs8HT41Mo-2BgkC_a0MT76ck4gNMscq5P9RXzu372gShh5g5dPk2krSWT3Gu5n29KFCMVCxACf_U90uzGXroWnpBS_KgrnRlzQSJ3F1JkHieQ7i1JjJl_GS1ot6WEKTsoR22l2BrqfieWUTqqQ95ztjQc5T0Y8eQN0HB9PBOswtj7k_oIfnu-aaUWh4NyHvtR6KbhoMM5qdALl_beYBwO8L59a_-cZ6k842Qn8YpcQ1Ub132qV-zVHaCnxXTw2GELdHDb4UedL0NIIqpPYSnHoOlQv2gvq4wiGCr7GbDUjKN8UPHquTKLLqcbyOkUEDYiUXZCt5w1NNDtmDKbWObBPMiIHlLNyUgCvP1gkLEFRYfj0s0tz-gnGeCwgylHtreBweJlaJAmAV9tBPoeEHEAcRjb5W7QXcXz8zAWu_Ad2hQYFO7T5N5cv5KNk6uXOXJ5qQQc9FopuebEvrBuBO8S7ll1wgPgJ6fVb1eY9hDQiRLMieixX5U2QR1GUmPVSkakTgncyYEEG0SMmaRDggK8OFbI1A76gdq4WXJbtsmhkIs-YoSc16-8KeBuzPFv_NksmfO3W9hJ5WrAcUzLFLY7wNjHeWB4Q-ipUjtkFGn_nEFZxDdramuDCN0W5fxeuxBskAdDeze3gCVOp6ZTgT7oB54RVb4-sEJyMtA-DLBb6ywgu2TxztZF6AwwwiHHfjJ9ualEgIH6mFOr6_4hbOtBqPyUPYamDyIDj7nmY1AqXOxL7onqH9y88AZo6cMf229f3Kr_jvVLc-KwtWdD4QuU_mW2PtAfThsVvFZEEsZsokFMO3LIHGEWAAuJgRnyKnFzbMcQw3jsYfftd-Xd72lzzhtyOwuqSAXfNGWMsBzYyAmHcvdUEMYnz0PvT06Hr89IkX9UKosJGW4HET06aj5zTRLQ_3BKVMx0qx_w5rvO8ENEXvhoXJDux0NuzT1Y6XH2nk2AAGkoW1k9we1htRbi8ACrKPdEQrWKcD6e8MabGmmT8bxWb7HG28tkH5ifXcGIwHHb2yn4JmUCknEMcJufXdpuL5NjKs5ytZD8Mx-YYOAHnfkZ9BQJHPsdWeF2DQqvG9kJCr4NTZuuQwBGc22n99r1a4cpkcIG_MVbDytS5O3PvFnXNNqsSjGvM6NqjSuZAIGixWdMAMysv7iewOAOyWD2iOpMrXzE0VsnBTv6rpZaMpiyntVgmVZbAd080mLVO5k1QCrH-kJ3YFLqd5WduWP6pQr5-hw7FigxMnwkBKiYgTBORAmpj2fCqTObP0SzawdxexQk76Y1D6ll9onNczIQ7k59SAmttdfZOu234sd3XK0bNcuzuFSWZ69IHrIkQFXUWve3FQQyZosVoIb62oj86kDFoXr8dCv5p8_XlFdKE-0nS38sCf4aKGwm0fy9mHy9DrTLQGIFimS0wZMo44I-RsmKZhN7LCYsGlxXcfDI4pim56VR4EB4FFsEXvzh8rHpnoJvt-xoiOLwGkWt8i9i9iqlVPV_juFaESUfGM4NbTTPZAaAi8SuAYGQP1NL4oZtX9l3xVLVUK-ebqVYlz-ltv7VpJvKtKHeJY6GclI5gHsk_XbB918O7OCTVgNr4EVmcT1nvfrliVM_YUBZJso85eEdL58wrT5ZsdIYxiBfAYn7e2Xqr2bKcObzxnkIUP6np1Sea0dUyR-wIP2r-zRU0Z58WokpJFjr9PyreiDl3QpD2ASqkqBvkHu709oOjDUTs_2RdLU1IEqDsrRs0ZE_Jhab6QZEOYuTNm0JAhZNp6wjNkvFIR0WDhQgga6DzBFVDdrN6fjE61ZaAIStJf9686OarE8vzk-Qduvevo8SMsDgCy2NbhZV5cC2aGTw5QezTlwd47YbHmT33xEDcdUrVgKIlTfz_wJWcham4WjlW9oY26mjEC9JZJS9bShbpt2B3X8iegmsNu14yUrOPThmclLbPWQySYow2PfiMD8Ad-POeYP_yGLboRC26eN3Fs0a6Nu1F3JmKq4fLt06txReez-pgicl7o3fQd-MPrVYuzxB4BNNZ4xzVMrX9MDsPaw8pfu4lQs_0Dqr4uU26OEkAW3k5Z5QJw9aqOvhI7EtyYDhS8lcrLP7eOMPS_lKF443t6fBoBjhJIeIa-J8DRdAPKMo89bi1dLbfu6wTyohJaHcWJiDI6xM2ZMtrXEOoayCIesnMQ9kYFRr996tIa_CSaEFkFXiMxjAgg4gq5OyUgcQJX4yKDPXnD3ofA7Q9tJYcLe4zA0Tvg1XO3SaexrustAYTca-xGxtTy_yoeBRFUUewqPJMi0VNQw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRFDU-bx5gOz1xE-agmYHlwf__h540Jfgv5nDDXLlhkps6G0KHoLegkBnYgxWpbedTquHK3wGIKl36jCDCGGPDW_1cfYw)