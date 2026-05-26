---
title: htfuzzy(1) - Linux man page
source: "https://linux.die.net/man/1/htfuzzy"
---

# htfuzzy(1) - Linux man page

## Name

htfuzzy - fuzzy command-line search utility for the ht://Dig search engine

## Synopsis

**htfuzzy [-c configfile] [-v] algorithm** *[options]*

## Description

Description to follow here

## Options

**-c** *configfile*

: Use the specified *configfile* instead of the default.

**-v**

*Verbose mode* , *-vvv* etc ). Specifying more than two v's is probably only useful for debugging purposes.

## Supported Algorithms

Different algoritms are supported for searching:

*soundex* Creates a slightly modified soundex key database. Differences with the standard soundex algorithm are: Keys are 6 digits and the first letter is also encoded.

: *metaphone* Creates a metaphone key database. This algorithm is more specific to English, but will get fewer "weird" matches than the soundex algorithm.
: 
  *accents* (No description of the algorithm at the moment)
  
  *endings* Creates two databases which can be used to match common word endings. The creation of these databases requires a list of affix rules and a dictionary which uses those affix rules. The format of the affix rules and dictionary files are the ones used by the ispell program. Included with the distribution are the affix rules for English and a fairly small English dictionary. Other languages can be supported by getting the appropriate affix rules and dictionaries. These are available for many languages; check the ispell distribu- tion for more details.
  
  *synonyms* Creates a database of synonyms for words. It reads a text database of synonyms and creates a database that htsearch can then use. Each line of the text database consists of words where the first word will have the other words on that line as synonyms.

## Notes on searching

Please consult specialised literature to find out how the different algorithms work or simply try another

: search stragegy you do not get the intended search results.

## Files

**/etc/htdig/htdig.conf**

: The default configuration file. **/var/lib/htdig/db.accents.db** (Output) Maps between characters with and without accents for accents fuzzy rule **/var/lib/htdig/db.metaphone.db** (Output) Database of similar-sounding words for metaphone fuzzy rule **/var/lib/htdig/db.soundex.db** (Output) Database of similar-sounding words for soundex fuzzy rule **/var/www/html/htdig/english.0, /var/www/html/htdig/english.aff** (Input) List of words and affix rules used to generate endings **/var/www/html/htdig/root2word.db, /var/www/html/htdig/word2rood.db** (Output) Database used for endings fuzzy rule **/var/www/html/htdig/synonyms** (Input) List of groups of words considered synonymous **/var/www/html/htdig/synonyms.db** (Output) Database used for synonyms fuzzy rule

## See Also

Please refer to the HTML pages (in the htdig-doc package) **/usr/share/doc/htdig-doc/html/index.html** and the manual pages ***[htdigconfig](https://linux.die.net/man/8/htdigconfig)** (8)* , ***[htmerge](https://linux.die.net/man/1/htmerge)** (1)* , ***[htnotify](https://linux.die.net/man/1/htnotify)** (1)* , ***[htsearch](https://linux.die.net/man/1/htsearch)** (1)* and ***[rundig](https://linux.die.net/man/1/rundig)** (1)* for a detailed description of ht://Dig and its commands.

## Author

This manual page was written by Robert Ribnitz. It is based on documentation of ht://Dig, and on earlier manpages provided by Christian Schwarz and Stijn de Bekker.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUGt4GeJiacienFnskMb2s5HfFN4M0A8kJJkdvqQHmeUjjcdD6TsafE8MqqO9REBEbf8s_rOCdw6XzuuZ0g_zFyDtSrEmVOE2aWG2IYY80dJ3Q_yJaOklaRDDsd5SlNGaHaGTGM30hi1GvukKbrM2HTAmb2xz9BfEPUYrw2txhtcGfYTva3YLDLXnq0D2ZWZGVQVjgmGlX13O1heO4c9Mux371lWPvs_QhUxHfewCuYLTnwFwg6joMy4nsTaFq_1204qgNHcxONSIwgQi0hV0kVoL2ksjS72sXPN-BHG4ZBXIz_mPIyRyNpOG8XHjv5noYTOYs1Byv_Ddnk3FVri8BTjhGkQOjtrUuAsohX_CIRD29xgFBtYvJ2nZl_5kDM03HVDUY6b-0zUJesskzGcbNvGlhMq8rggfwzjW0lhsvekfvyir9BtON3gEU5S-P_ysumWGf3veJLLlKC16jN6_b6DhVni6yj_QCjIJEK90DXrizQBxf_RPrvYZauRPEhoQ5SD4blf-0oPlFFkuFQRsbraWhiXzMtQr8VoDy-1UVkCM3dPSHeY0TO9bMOcBBqL_e7DJ_64WtMLi6K7T-Uco-eQHokeusk4rUkLMeIa6ItTvMzAN4CkyLvQodDPW0cNMj_1RFNJBqiLHjUrJGEN4DIAeAY4m5cSgyAya9BV0u01u8oHgWYBNBeH5E2RvFBRlFzQ_cb_THQpV_nnT4uiXzsqAITrA5Qes4Z-c36wrGSHBLFObxqZ2W34SwoRptxWs5qYlHrUsciTMtdlkEGHuhp1T10r_sx5Pbm6Iw4DuJnwxnU5il9gnQGXMdSDIe_ZhHyizJ5YGUZOUgMdxD7VM_uaNSxLVt-gpgKZPCdMadqxGckE-iFA-WtTyOSu86Cll13mGCAO-hJBwCmaKFsQ27WNKd6QjreUJIYDWl5mZXBwNwOTe7Yk9IaJNIixeTV_Y18HnI7z1YtOLCCWUJ0XTYsSAf4WThubXYxoALw9ntKt-xN3Y3qJSaJD8JZAOhUvOjPxuRHQQ4RRdpFp1osTKfTJvQWVQ_nXV7U8rjDr1YZlU9Ytycqk6IiiOgNnh2oKvZt7NSAoCMx6HAvq_5Gt51_hKfmSciGd0MnvWYtecyMrZVvNCSjG0Go_nKkm4V7-kNF8JQWqd3tXTEMBF9EUUyT3xW9MQpGUKBSpTfINKxe_KlYgw4l7_29h7fRxK8VGY5zlNQ7rDHCpvj3Tm9hp60N8z2cCGapx_uIT5a7haThBYnK0j3_n-EMd1orMIZaBq1Lu4yFXOikp83047J0GFjn-IaFL6VjBdjz_9bkmzq-UIKjWHKq1k61uKpTfHaZ13m6kTyGunf9XLspwOIsiZVGA8fgsn9TSDt1i-imHc8uopi4BthDKNkE14sEOIPsYKpVKtkDEy2V4ZXlwhopw4ySXtgvhMhHb0nb8W2Sj11JNJtvdFPUhFWI-L8-RD676aUL7eFXSSriDkwVqKpJAshFqbeE6Gl1rWSLWLxgntIbohSh9MvNPa3kUFpBe6LN3t1bR2MyW6N4GMPpSYavSa6pK80nhHUm-9MyWXBwMqVIDOdHqJuWkFNL9U89kkwt4zn9CrSRBYSK7ZLdn-F1Cy64crx0deUw78aP4lC82daiVsIK4_DuSvDukMd9lH5GGDHE5ZTNtUPxLkFczS90AFTKdtcn2VptAoLm-t7NtaiBAEwtw8EzgrkgqKm--wmsCXidDXsa9XgMg-yNFljqDwdihd-c3HOTDnsPyljwylGR4MhvOD7tnrtVG7x2XlYxACNGPS5FvolfhUZYfJUQ6BeVxWoXeXPs0ZXMyOB3CZ0NZbbESTf_YLj6TfeGOfHZ8YQ2SBe3dm0tIn7D0fzqrwDP0mZCOCd2af_wcx6VltidRQsUpBK6v5pLdAyR0oQwdpRvi2RlVL-8kLudqaqIGXUSQavu9QkPs_U5YvUtVY00AAyChubCznc2W4Rup0e3AUddfOjUnX8iYxVPncHbNe026zuM964G-KAtS_V3i81Gn_Bz9IL-YDL0xHJjPjwHZzgrUBqvAcThJCFhK2oZ_yzCpHoM_L3wQujyImwP-qHrLSDFJ6RmmZpmnHvnENkaACCP9nxBRKdrZDgrhkyj87AT3bnb_3oYN8Fq5jNIhaSe1OjnUVPHp7h-OIa5ONPeNi6kFDqLcdiOgNN0two1x3HTJRgahCDMzdRdS2ywaWqFeK9_DrWyqzKOMTm0DqnYKQH8APxxf8mUwXvUxI4MFukld9EYjEkPrscZdrW1n_McqiC-eLKEK7iPVoB_kzqeoyTQ886QDWEf8-mXSF6-EGa3NifptZ0m9brSVsgzh_2DOuYvSwJS0Cev0Nufknq2lstrNBzBzK-xgR8KBLLDz5Wy1AYWdKf4Ndz_n7Vt3iv1m56jPemkypbrDHfUT3j8Bl3iqqA0SyKZKeFJVVnheSn9sM7GfMvoV65-DwBjokj91vhPcw32HBFuyQXFHbUR7aAlUeijnstfiiOf4A&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ2Gu6iG619rrZ77d1TZzJ_F3xlg4AeL7V4oyjV9FPvgQyjG0iOt8CWq2lgJ7MNP1LmCUNC2WPdjl_BaObfrZgPUJ06YQ)