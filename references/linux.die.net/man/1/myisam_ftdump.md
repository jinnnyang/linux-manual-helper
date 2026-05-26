---
title: "myisam_ftdump(1): full-text index info - Linux man page"
source: "https://linux.die.net/man/1/myisam_ftdump"
---

# myisam_ftdump(1) - Linux man page

## Name

myisam_ftdump - display full-text index information

## Synopsis

**myisam_ftdump [** *options* **]** *tbl_name index_num*

## Description

**myisam_ftdump** displays information about FULLTEXT indexes in MyISAM tables. It reads the MyISAM index file directly, so it must be run on the server host where the table is located. Before using **myisam_ftdump** , be sure to issue a FLUSH TABLES statement first if the server is running.

**myisam_ftdump** scans and dumps the entire index, which is not particularly fast. On the other hand, the distribution of words changes infrequently, so it need not be run often.

Invoke **myisam_ftdump** like this:

: 
  ```
  shell>  myisam_ftdump [  options  ]   tbl_name index_num
  ```

The *tbl_name* argument should be the name of a MyISAM table. You can also specify a table by naming its index file (the file with the .MYI suffix). If you do not invoke **myisam_ftdump** in the directory where the table files are located, the table or index file name must be preceded by the path name to the table's database directory. Index numbers begin with 0.

Example: Suppose that the test database contains a table named mytexttablel that has the following definition:
: 
  ```
  CREATE TABLE mytexttable
  (
    id   INT NOT NULL,
    txt  TEXT NOT NULL,
    PRIMARY KEY (id),
    FULLTEXT (txt)
  ) ENGINE=MyISAM;
  ```

The index on id is index 0 and the FULLTEXT index on txt is index 1. If your working directory is the test database directory, invoke **myisam_ftdump** as follows:
: 
  ```
  shell>  myisam_ftdump mytexttable 1
  ```

If the path name to the test database directory is /usr/local/mysql/data/test, you can also specify the table name argument using that path name. This is useful if you do not invoke **myisam_ftdump** in the database directory:
: 
  ```
  shell>  myisam_ftdump /usr/local/mysql/data/test/mytexttable 1
  ```

You can use **myisam_ftdump** to generate a list of index entries in order of frequency of occurrence like this:
: 
  ```
  shell>  myisam_ftdump -c mytexttable 1 | sort -r
  ```

**myisam_ftdump** supports the following options:
: 
  • **--help** , **-h -?**
  
  Display a help message and exit.
: 
  • **--count** , **-c**
  
  Calculate per-word statistics (counts and global weights).
: 
  • **--dump** , **-d**
  
  Dump the index, including data offsets and word weights.
: 
  • **--length** , **-l**
  
  Report the length distribution.
: 
  • **--stats** , **-s**
  
  Report global index statistics. This is the default operation if no other operation is specified.
: 
  • **--verbose** , **-v**
  
  Verbose mode. Print more output about what the program does.

## Copyright

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU4NozTBN8WOemOJ2uFn9nGCNoKHxC5AGLitKckyCga9HujO3cI_a78wo34IOP6D8mvymAg84PUEwi9-aEaFk5u68ARICGTdbrTnSplzoq2IFPzfHqm8TwH4NQLHdrYZNg_BGncVSVX0KatlflD0QA5bW7DYBsvCDFqpOyTB8n25M0yPMV-bmZ5ZvQ1IgQHSx-U0btptxZ4npfFXq0f6xa_fYKvge3ZO6xClTZEcR5MkoFuOvK_7hA91P3dabGJ5Ry2dMycI8qIk5W1xwX-5jriW1eeUNi-iWAMlzrPXOcFwyQq-Leq6dqyALAGnCwD5GfjgizXLNVJYHfztHpOiVLT8_4_RhqrUq3GNez5BZRnkqF3rXBIl5nIV7yR9lVPCsrzpDbS6tIOE3PizPIpHePFFQYwUG8M-iAivQv6w_PjZwwSdfSMx_vv2rKXxMfLTQghzDtYRSGSgdHRDQ47xiztDpBkq4ORzam2xE5tLVN076xzzXqPBYTpMnZJqUk9E1XBjNV8ZXAfpk2lNP_64XEQpQWxOIU7VZcFEMjhM3DIJGysdqr43fXau_u7zmEdCXtxt5PZharoxDZB_TkyeNYA1ZdAaHkMO-_i6_RHZ3BU-_2r8U1djX5NBUJW87s1fPU-9UQDdu0cuVJFJ8Mcq4zvVNer7957Zqna07maNvVD0ab6ZRl-RDJ2Dwi2sx2AzmcK6_hIkf-8EHmgktflUk8S-39TWjCVY7IpF_by-b2zOzEK8QG1b1-LFl2k58UVZ1iUnxAZWq1H2IFGExJ_ZF5SkO36s-OmhdV10q582mYOVQG06IagMHOHYkv1pcIgeHD9ElzOVdVx5yyvj91EZNV2XrhF4YOkpCZ72xx2l95O3OD_3KlFGw3S9a0qz1dg1uPnFOZ8cOUuJbttABrmBkw7AoamIQM64AXs-ABfnLW6dDCNlSC37V-WnkACS-vcLNihbpOyZFhizkOX68EtNeM71fPbPNIX1PkqWK2qAwFdiyse6fA1EUVufX9tRSvl7pRL0R2t0jwKa8jUwetDo08TySX8glbGkErMNDE34Lsg7v6tmgIg5JFCz0suW7tDyZrwAnSQii9_GpNdTIQ_krNkAD65XdRWbqPznKkNZOZcG2a8yxp1_4BeOR69TZs8UUo6owXSiN1G085mm-0wqQhTdkhMwTAsOUEiuxzOt-uwVT18UuyyVpI-foUjkvLJ4mzKfWLxbq1dnnzNqd2rR2rYSbgnOdUxNzkTkPBYECaRmkjJhD5rW0taEKtJ9h6aSZjfwq6-AidU5nR0mPDjQZJs8NSG5N_H9VBboTDmIYewK0kI4lOaY1qbfDJv8FEE8SpPTjZ9iIhBVwrS29Qrlv9AsVF6pCV_49ifyNJMQlmqxCPEXhzt0bvIcGeb925zVYqKDVHyQuUnXN9LTlzlEsFZMrYOPyWhVLKUIincp70mytBsY4iu8wbD1tqmY7Rdi1dOYVz7WfzBtWiFTvc8njlzj8LAYn2a-k_F_D80cVal5v1C7SCGQyQvahum3Z1WqH4bFosoibdxoCTyiyoe1H5BHr2SOUGEv3e1bJkf4LjrDIH85QNA7pUk8YxTwXfSjCcyckJ7WM73zeRAI9HvK3uWzgHVngp8TEfTUH12GOKUrkrmRB3DiD-nnvMmVRnUb5EaJ4W_OCFQKsiBJAadERWGZnR-hx_DaiH4FxstYHxgHcE6XWTfZXbdOEvQuPSdTYT90oFBWQu4dwkMH9ljy5OV47p05enZEEqeEifFNHcHECPan1Tz5uGkcEwjLyfk5ZvmllsOvqy5oUEqT4oH6EF_fpVsUnB0V8vqAsTmdc8K7y_AudMU6ag6W48Asd7bW2oTb3T3jFjepmJnYymHKlHoVj4NnrO-9meZ-yBLDaN1pmYf8Q6XjDO0ADSx8tW3JVJNuN1SLtMeaentbSn2ZDareVJ0r-OHadDM32z529A0PzU9QEjaIWAHkg8472el34bQzUOulm7cyuJKbWCiCRVGHFqN-EMmdAuDd5QfueddSkuNaByfJBAuztvzt8z9Cepb4atljrYSgJA1BH7O2PeIEwtmaQisaeJ28r23WqGiOB2ah3pWrJ0fsVYyUvIYgtDxXIoS3JPgQ5aJKtjT5M4r_SeU_YxrMXlvvieKb4kYyg9nUMWiT0U4_LdmP9NuYDlc9ueHIMtRIrxas0SoF7k4cgtvYVEhMY_a-ASdwgQLIa_Np4XCe3saU2WZIeXIakViNlpg7HwREI65LNC0hgWPqEDnIaS0e461Ru04mpo1FPLnpl4JaTAU9PPUtgr5skcy9XeCSQmcwF7V7xIhS2GRA9vx2GhqUcBdxIKwCRTiPXdaVWnAHHrBGGKkZMKBvmina-Eb61mBkKeVxQ-4GN1CD__f1CoLr3vG9S_J80dtFaffGOpNtsDuxMIfSn5kb49n5ioe96MJQKQFhrapfsGKBVzaNLOto_Fweh2dzWfSYSg1Oy0Q0GldzqEOVR29svcrx9_6izRCBouMasAqH8F1OA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSuwY2fZogI_h2AjLT70VWdivbucfPu5wijHw5EylBzXESRy6Ma5nVpbPdUJpS0BDz9b5kPBuXrrtNZwR0h4JIQKt7a7g)

Copyright © 1997, 2012, Oracle and/or its affiliates. All rights reserved.

This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.

This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA or see [http://www.gnu.org/licenses/](http://www.gnu.org/licenses/).

## See Also

For more information, please refer to the MySQL Reference Manual, which may already be installed locally and which is also available online at [http://dev.mysql.com/doc/](http://dev.mysql.com/doc/).

## Author

Oracle Corporation ([http://dev.mysql.com/](http://dev.mysql.com/)).

## Referenced By

**[mysqld](https://linux.die.net/man/1/mysqld)** (1)