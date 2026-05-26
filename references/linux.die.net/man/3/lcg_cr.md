---
title: "lcg_cr(3): copy/register file - Linux man page"
source: "https://linux.die.net/man/3/lcg_cr"
---

# lcg_cr(3) - Linux man page

## Name

lcg_cr - copy and register a file

## Synopsis

**#include "lcg_util.h"**

**int lcg_cr (char *** *src_file* **, char *** *dest_file* **, char *** *guid* **, char *** *lfn* **, char *** *vo* **, char *** *relative_path* **, int** *nbstreams* **, char *** *conf_file* **, int** *insecure* **, int** *verbose* **, char *** *actual_gid* **);**

**int lcg_crt (char *** *src_file* **, char *** *dest_file* **, char *** *guid* **, char *** *lfn* **, char *** *vo* **, char *** *relative_path* **, int** *nbstreams* **, char *** *conf_file* **, int** *insecure* **, int** *verbose* **, int** *timeout* **, char *** *actual_gid* **);**

**int lcg_crx (char *** *src_file* **, char *** *dest_file* **, char *** *guid* **, char *** *lfn* **, char *** *vo* **, char *** *relative_path* **, int** *nbstreams* **, char *** *conf_file* **, int** *insecure* **, int** *verbose* **, char *** *actual_gid* **, char *** *errbuf* **, int** *errbufsz* **);**

**int lcg_crxt (char *** *src_file* **, char *** *dest_file* **, char *** *guid* **, char *** *lfn* **, char *** *vo* **, char *** *relative_path* **, int** *nbstreams* **, char *** *conf_file* **, int** *insecure* **, int** *verbose* **, int** *timeout* **, char *** *actual_gid* **, char *** *errbuf* **, int** *errbufsz* **);**

**int lcg_cr2 (char *** *src_file* **, char *** *dest_file* **, char *** *guid* **, char *** *lfn* **, char *** *vo* **, char *** *relative_path* **, int** *nbstreams* **, char *** *conf_file* **, int** *insecure* **, int** *verbose* **, int** *timeout* **, char *** *spacetokendesc* **, char *** *actual_gid* **, char *** *errbuf* **, int** *errbufsz* **);**

**int lcg_cr3 (char *** *src_file* **, char *** *dest_file* **, char *** *guid* **, char *** *lfn* **, enum se_type** *defaulttype* **, enum se_type** *setype* **, int** *nobdii* **, char *** *vo* **, char *** *relative_path* **, int** *nbstreams* **, char *** *conf_file* **, int** *insecure* **, int** *verbose* **, int** *timeout* **, char *** *spacetokendesc* **, char *** *actual_gid* **, char *** *errbuf* **, int** *errbufsz* **);**

**int lcg_cr4 (char *** *src_file* **, char *** *dest_file* **, char *** *guid* **, char *** *lfn* **, enum se_type** *defaulttype* **, enum se_type** *setype* **, int** *nobdii* **, char *** *vo* **, char *** *relative_path* **, int** *nbstreams* **, char *** *conf_file* **, int** *insecure* **, int** *verbose* **, int** *timeout* **, char *** *spacetokendesc* **, char *** *actual_gid* **, enum gfal_cksm_type** *cksmtype* **, char *** *errbuf* **, int** *errbufsz* **);**

**int lcg_cr5 (char *** *src_file* **, char *** *dest_file* **, char *** *guid* **, char *** *lfn* **, enum se_type** *defaulttype* **, enum se_type** *setype* **, int** *nobdii* **, char *** *vo* **, char *** *relative_path* **, int** *nbstreams* **, char *** *conf_file* **, int** *insecure* **, int** *verbose* **, int** *timeout* **, char *** *spacetokendesc* **, char *** *actual_gid* **, enum gfal_cksm_type** *cksmtype* **, char**** *dst_protocols* **, char *** *errbuf* **, int** *errbufsz* **);**

**int lcg_cr6 (char *** *src_file* **, char *** *dest_file* **, char *** *guid* **, char *** *lfn* **, enum se_type** *defaulttype* **, enum se_type** *setype* **, int** *nobdii* **, char *** *vo* **, char *** *relative_path* **, int** *nbstreams* **, char *** *conf_file* **, int** *insecure* **, int** *verbose* **, int** *timeout* **, char *** *spacetokendesc* **, char *** *actual_gid* **, enum gfal_cksm_type** *cksmtype* **, char**** *dst_protocols* **, int** *nofilsizecheck,* **char *** *errbuf* **, int** *errbufsz* **);**

## Description

**lcg_cr** copies a file to a Storage Element and registers the file in the Replica Catalog or the LFC.

*src_file*
: specifies the source file name: the protocol can be **file:** or **gsiftp:** .

*dest_file*
: specifies the destination. It can be the Storage Element fully qualified hostname or an SURL. In the latter case, the scheme can be **sfn:** for a classical SE or **srm:** . If only the fully qualified hostname is given, a filename is generated in the same format as with the Replica Manager.

*guid*
: specifies the Grid Unique IDentifier. If NULL, a GUID is generated internally.

*lfn*
: specifies the Logical File Name associated with the file. If not NULL, an entry is added to the Replica Metadata Catalog or the LFC.

*relative_path*
: specifies the path relative to the SARoot for the given VO.

*nbstreams*
: specifies the number of parallel streams (default 1).

*timeout*
: specifies the value of timeout (default 0).

**verbose**
: 
  Verbose level. Here are the possible levels:
  
  > - Only critical errors are displayed on stderr or put into errbuf if not null.
  > - Warnings are displayed on stderr as well as critical errors.
  > - Debug information is displayed as well as warnings and critical errors.
  
  *defaulttype*
  : specifies the default SE type you want to use. Possible values are **TYPE_NONE** , **TYPE_SE** , **TYPE_SRM** , **TYPE_SRMv2** , for respectively no default type, classic SE, SRMv1, and SRMv2. But if according to the BDII the default type is not available for this SE, it will use another type.
  
  *setype*
  : specifies the SE type you want to use for the destination file. Possible values are **TYPE_NONE** , **TYPE_SE** , **TYPE_SRM** , **TYPE_SRMv2** , for respectively no type, classic SE, SRMv1, and SRMv2. But if according to the BDII the default type is not available for this SE, it will fail.
  
  *nobdii*
  : If set to a non-zero value, it means that you don't want to make BDII calls to get SE type. So, you must provide the type of the SE for srm: arguments, and full endpoint in SURLs. For SE type, *defaulttype* can be used.
  
  *vo*
  : specifies the Virtual Organization the user belongs to. If it is not specified, the environment variable LCG_GFAL_VO will be used.
  
  *conf_file*
  : This argument is currently ignored.
  
  *insecure*
  : This argument is currently ignored. The access to the Replica Catalog or the LFC is done according to the endpoints published in MDS while the copy is always done in secure mode.
  
  *actual_guid*
  : specifies a buffer (minimum 37 bytes) to receive the actual guid. This pointer can be NULL. In that case the actual guid is not returned.
  
  *cksmtype*
  : is the checksum type (algorithm) to use. Possible values are:
  
  **GFAL_CKSM_NONE**
  : No checksum verification
  
  **GFAL_CKSM_CRC32**
  : CRC32 algorithm will be used
  
  **GFAL_CKSM_ADLER32**
  : Adler32 algorithm will be used
  
  **GFAL_CKSM_MD5**
  : MD5 algorithm will be used
  
  **GFAL_CKSM_SHA1**
  
  SHA-1 algorithm will be used *errbuf* specifies a buffer of size *errbufsz* to receive detailed error messages. If this pointer is NULL, the message goes to stderr. The pointer should not be NULL if the application is a daemon or is multi-threaded.
  
  *spacetokendesc*
  : specifies the space token to use with *dest_file* . Can be **NULL** .
  
  *dst_protocols*
  : The ordered list of destination transfer protocols to help TURL construction. It should be a NULL-terminated string array. If the parameter is NULL, then the 1-element list containing "gsiftp" is used. If a SE does not support any of the listed protocols, errno will be set to EOPNOTSUPP.
  
  *nofilesizecheck*
  : Disables the file size check between the source and destionation file sizes.This option must be specified in case of copying named pipe.
  
  ## Note
  
  The environment variable LCG_GFAL_INFOSYS must point to the BDII, unless *nobdii* is set to a non-zero value. To use the RLS as catalog instead of the LFC, the environment variable LCG_CATALOG_TYPE must explicitely be set to "edg". By default, it is set to "lfc".
  
  ## Return Value
  
  This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **errno** is set appropriately.
  
  ## Errors
  
  **ENOENT**
  : The named file does not exist.
  
  **EACCES**
  : Permission denied.
  
  **EFAULT**
  : *src_file* , *dest_file* or *vo* is an invalid pointer.
  
  **EINVAL**
  : *src_file* or *dest_file* has an invalid syntax or *guid* is invalid.
  
  **ECOMM**
  : Communication error.
  
  **ENAMETOOLONG**
  : *vo* is too long.
  
  **EPROTONOSUPPORT**
  : Access method not supported.
  
  **EOPNOTSUPP**
  : An operation is not supported. They may be: destination protocol list is not supported.
  
  ## Files
  
  **/opt/lcg/include/lcg_util.h**
  
  **/opt/lcg/lib/liblcg_util.so**
  
  ## See Also
  
  ***[lcg_aa](https://linux.die.net/man/3/lcg_aa)** (3)* , ***[lcg_cp](https://linux.die.net/man/3/lcg_cp)** (3)* , ***lcg_cr** (3)* , ***[lcg_del](https://linux.die.net/man/3/lcg_del)** (3)* , ***[lcg_gt](https://linux.die.net/man/3/lcg_gt)** (3)* , ***[lcg_la](https://linux.die.net/man/3/lcg_la)** (3)* , ***[lcg_lg](https://linux.die.net/man/3/lcg_lg)** (3)* , ***[lcg_lr](https://linux.die.net/man/3/lcg_lr)** (3)* , ***[lcg_ra](https://linux.die.net/man/3/lcg_ra)** (3)* , ***[lcg_rep](https://linux.die.net/man/3/lcg_rep)** (3)* , ***[lcg_rf](https://linux.die.net/man/3/lcg_rf)** (3)* , ***[lcg_sd](https://linux.die.net/man/3/lcg_sd)** (3)* , ***[lcg_stmd](https://linux.die.net/man/3/lcg_stmd)** (3)* , ***[lcg_uf](https://linux.die.net/man/3/lcg_uf)** (3)*
  
  ## Referenced By
  
  **[lcg_get_checksum](https://linux.die.net/man/3/lcg_get_checksum)** (3), **[lcg_get_checksum_python](https://linux.die.net/man/3/lcg_get_checksum_python)** (3), **[lcg_set_transfer_callback](https://linux.die.net/man/3/lcg_set_transfer_callback)** (3)