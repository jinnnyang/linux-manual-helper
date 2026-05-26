---
title: "myisamlog(1): MyISAM log file contents - Linux man page"
source: "https://linux.die.net/man/1/myisamlog"
---

# myisamlog(1) - Linux man page

## Name

myisamlog - display MyISAM log file contents

## Synopsis

**myisamlog [** *options* **] [** *log_file* **[** *tbl_name* **] ...]**

## Description

**myisamlog** processes the contents of a MyISAM log file.

Invoke **myisamlog** like this:

: 
  ```
  shell>  myisamlog [  options  ] [  log_file   [  tbl_name  ] ...]
   shell>  isamlog [  options  ] [  log_file   [  tbl_name  ] ...]
  ```

The default operation is update ( **-u** ). If a recovery is done ( **-r** ), all writes and possibly updates and deletes are done and errors are only counted. The default log file name is myisam.log for **myisamlog** and isam.log for **isamlog** if no *log_file* argument is given. If tables are named on the command line, only those tables are updated.

**myisamlog** supports the following options:
: 
  • **-?** , **-I**
  
  Display a help message and exit.
: 
  • **-c** *N*
  
  Execute only *N* commands.
: 
  • **-f** *N*
  
  Specify the maximum number of open files.
: 
  • **-i**
  
  Display extra information before exiting.
: 
  • **-o** *offset*
  
  Specify the starting offset.
: 
  • **-p** *N*
  
  Remove *N* components from path.
: 
  • **-r**
  
  Perform a recovery operation.
: 
  • **-R** *record_pos_file record_pos*
  
  Specify record position file and record position.
: 
  • **-u**
  
  Perform an update operation.
: 
  • **-v**
  
  Verbose mode. Print more output about what the program does. This option can be given multiple times to produce more and more output.
: 
  • **-w** *write_file*
  
  Specify the write file.
: 
  • **-V**
  
  Display version information.

## Copyright

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWi3-XTdd-vKCJu3exl5DRPcoN39xv59zcZCClB9uJPsAxq9Yysfn4BkF1VUkEDvTuqB1zmpwpGsXErgIHtSvGlMMy2GtOTTFyZtc7LM5_fZrcddyV0icwLhvtBml8Z-2Iuzei4XIMKRKMOBTMgmQzQNTnItysa33ST6zYKzB2fdGiyVu9u0MeX0sIULrqxBrECZe23Iy7_S3zMEyW1-ULFyepKHYehYIZuhZMWUapPJkc0GE04vhC1YdJfp9AvwI3GvBIUdQbbbfa5XmRSZnWdE9klSFig5PbUdVA7ETmgOmW0Hi_GqcMrwvGgon7od3AtlzF-6MxKDsdHa0AeJO3U6YkABJEGv4YNpbBjx9ZTWJgGtA3AhS18VmbhjDmMVp5HKi05wfoPrKaPuR9H-tNgZ8tJWwPAg4jiHNNP4W2yC6fjHav6dC4fWsb0SNUi6mdGhFZJjWsDz8TDzbTldZO39PT7AOadR7y8SunBLbBBZMnU-dS-41q0azB2GiyqmJ-p4TdRZXo-dL21KXhQAzcooe0VVriUNnP5lgTW6ZBY8rVVLOcomMwb7-DRK-nMbO8bFjKIArg6XwIPHceOktefNh6wf4JIWqM8-knCiWgKXYST_uz-4RwI79WMw0BDtpuOw_X6EgdedWUidAuWo4dvtSlvj3vfTaMpTLkRhG8si7haNvVv6sBEs-2_YRTpDeXUQ2gEoFszxbYOxkF8-i0aNOzz59EFFkIAosTo5vYy9_V15ZsChPEnFwh99UPGKUGmHqjSz31aZusjCH5F2ICNP2yWOwgIJBoF-HoKPdJV8Xji8SG51FdgMNDH1yDsk0VQuPVO_nAR94qlcNe6KoUbf3g1qUuxnayfpWCoxgJGEYTG4Dbftjq-5MiFt3lCGLNrmRf1GtSjpBiEIwHZ1-lOit6jIjWAkimDCzCBDexE8H1p1SnM6-EvYHm-QXRxuRDVzObC0IwbWtVHemR9ekIaMmgSsUtEM9H7YJmfbs6teI6sKP32Xt-6o8TPS1Qp8mWSx7x7DrMfkFahJ6WR1kHV6rQ80ed81JJfIf1KZ85BLNWQh_H30yyAH-YoOEl-TE6hoKpaUrWbQBVvpYfF4pqYznXB70Fs7nM67mod--yc12LT_gvZrvcD4BSYQC6RarMB-GMXMP-y_Pit4iVmIeyob6jJhIXnKIEfwH3NuHpFhYzqYMX3P8g6bE0Wxa3yWXQhsw0I7yU8R4ESwy9sSGPBlRorCSQ_yBWdJfg1xxPFlZQqAuv453_uN0JZUmeHiJ94qrvY1prdZjzDipwiXL38VuHE0-fgKWDn1DrsvwZ1WjfH-Z6cIVYYm29AL5IzXlJuSQx2lsfZb29fcE_i_-OBpqn4F-CsJxmU_0EaLHVbPoYWoKhEyNVmL37WWe3Iuk8s0MAYAZBI4dRJM57q3r77VT7fbDEK5swRxCdfuQZXDRXZjgA5JK6-ywonlddkAIoXmYnZ4e_2qa3wqprceyDiFIalRyiDW36RxpvsxixPwNbIyCr786wKKiY_0PJbxUryYuOZDVttlgI69QJrizyrTANW_8KHVdXKO0xx-kWwGzzZ-gJ9zLG3xqHgF2exGCqixj_WEzTFFemxLgblEOvXNuyKCaEgF9R0kdOoBrmOcVc4R0Z9Yp188wXYcxJoSOUOec624jutHinSxzv_MqQbkATwtWnBexz2P6dfEz8iRg6_2Z-rozQfN0JXfwGnvff2nXo4bjmfxiX_a9p-6BklmhOKOdC61TtgFK4YHvgKLLYI0RV5wZCc3_LCTvhzX48Knwtk2KtySg9GPBEn4Hh4MESEKKPYY-X0gsh2KwfkHIK5GDhQY1ntoG4ng3nMWZPT1Dw5VKci88QE-uVou9OOkIkpOlprsuCdYypw07ZJSBY1q6Do5k94HKBtLItbwqMQFm9GHawkvyewNq6LjWEVuFeZma0ie5AYBGEp_eWG9f4HS2xYltVtmOUMdYAA15sP5d3kThvrl7fGcTgSsQyQExWboUETpYY5S4PzaJJHB1hfVvoKXlMiUzEoyxcShumTNnZLx9VQw3U5oynU-IvZ8UX-GqxHkTKmvY1kF6h_fqgcAvJT_osmixhNSCrbDwa1glA65OqV9aphjgwoddrZtHxdw5FTnDnmaCH_tZVVwbyQiBWsoEuCwaqN5xRkiICA30HF6ESYqhHYeNgtrabyIi9oXdT6JijL9b79mvQKs2qvmg_mXB0Dciz_rGL-w8XlWGijPQvSUWUN09I1L3sJGCjCdQBh-VmF8cfp037yYeHiSmZczb4_VtTCsYPEFazFg04AZDwcRvKby0cbZv46XAHYiVBRBaa9-rlBZP3gGtyO1sqffHgGjBc3RUPvzSYvnQ0NjUe2tp-qV7WLSZwdNDlskmWQ7pHiUjmPOBFFmsfAFfLkEmH4rdAJ_FaALmqdcpDo0dXlctQOH9Ot-Vhyg4HVb-c2su6VzOfnoQSb_T74EyQOK8x7eUVZkAUJEr0oRmwxGX8H09IXv2G-vCy54A&opi=122715837)Learn moreReplayLearn more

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