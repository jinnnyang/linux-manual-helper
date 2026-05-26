---
title: lis(3) - Linux man page
source: "https://linux.die.net/man/3/lis"
---

# lis(3) - Linux man page

## Name

lis - library of iterative solvers for linear systems

## Synopsis

[see Lis User Manual for full description]

## Description

Lis, a Library of Iterative Solvers for linear systems, is a parallel library for solving linear equations and eigenvalue problems that arise in the numerical solution of partial differential equations using iterative methods.

Lis provides facilities for:

* Automatic program configuration

* NUMA aware hybrid implementation with MPI and OpenMP

* Exchangeable dense and sparse matrix storage formats

* Basic linear algebra operations for dense and sparse matrices

* Parallel iterative methods for linear equations and standard eigenvalue problems

* Parallel preconditioners for iterative methods

* Hardware accelerated internal quadruple (double-double) precision floating point operations

* Performance analysis

* Command-line interface to solvers

## System Requirements

The installation of Lis requires a C compiler. The Fortran interface requires a Fortran compiler, and the algebraic multigrid preconditioner requires a Fortran 90 compiler. For parallel computing environments, an OpenMP or an MPI-1 library is used. Both the Harwell-Boeing and Matrix Market formats are supported to import and export user data.

## References

* Akira Nishida (2010). "Experience in Developing an Open Source Scalable Software Infrastructure in Japan". Computational Science and Its Applications - ICCSA 2010. Lecture Notes in Computer Science 6017. Springer. pp. 87-98. doi:10.1007/978-3-642-12165-4_36. ISBN 3-642-12164-0.

* Hisashi Kotakemori, Hidehiko Hasegawa, Tamito Kajiyama, Akira Nukada, Reiji Suda, and Akira Nishida (2008). "Performance Evaluation of Parallel Sparse Matrix-Vector Products on SGI Altix 3700". OpenMP Shared Memory Parallel Programming. Lecture Notes in Computer Science 4315. Springer. pp. 153-163. doi:10.1007/978-3-540-68555-5_13. ISBN 3-540-68554-5.

* Hisashi Kotakemori, Hidehiko Hasegawa, and Akira Nishida (2005). "Performance Evaluation of a Parallel Iterative Method Library using OpenMP". Proceedings of the 8th International Conference on High Performance Computing in Asia Pacific Region (HPC Asia 2005). Beijing: IEEE. pp. 432-436. doi:10.1109/HPCASIA.2005.74. ISBN 0-7695-2486-9.

* Akihiro Fujii, Akira Nishida, and Yoshio Oyanagi (2005). "Evaluation of Parallel Aggregate Creation Orders : Smoothed Aggregation Algebraic Multigrid Method". High Performance Computational Science and Engineering. Springer. pp. 99-122. doi:10.1007/0-387-24049-7_6. ISBN 1-4419-3684-X.

## See Also

***[lsolve](https://linux.die.net/man/1/lsolve)** (1)* , ***[esolve](https://linux.die.net/man/1/esolve)** (1)* , ***[spmvtest1](https://linux.die.net/man/1/spmvtest1)** (1)* , ***[spmvtest2](https://linux.die.net/man/1/spmvtest2)** (1)* , ***[spmvtest3](https://linux.die.net/man/1/spmvtest3)** (1)* , ***[spmvtest4](https://linux.die.net/man/1/spmvtest4)** (1)* , ***[spmvtest5](https://linux.die.net/man/1/spmvtest5)** (1)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)  
[http://math.nist.gov/MatrixMarket/](http://math.nist.gov/MatrixMarket/)

## Referenced By

**[lis_esolve](https://linux.die.net/man/3/lis_esolve)** (3), **[lis_esolver_create](https://linux.die.net/man/3/lis_esolver_create)** (3), **[lis_esolver_destroy](https://linux.die.net/man/3/lis_esolver_destroy)** (3), **[lis_esolver_get_esolver](https://linux.die.net/man/3/lis_esolver_get_esolver)** (3), **[lis_esolver_get_esolvername](https://linux.die.net/man/3/lis_esolver_get_esolvername)** (3), **[lis_esolver_get_evalues](https://linux.die.net/man/3/lis_esolver_get_evalues)** (3), **[lis_esolver_get_evectors](https://linux.die.net/man/3/lis_esolver_get_evectors)** (3), **[lis_esolver_get_iters](https://linux.die.net/man/3/lis_esolver_get_iters)** (3), **[lis_esolver_get_itersex](https://linux.die.net/man/3/lis_esolver_get_itersex)** (3), **[lis_esolver_get_residualnorm](https://linux.die.net/man/3/lis_esolver_get_residualnorm)** (3), **[lis_esolver_get_rhistory](https://linux.die.net/man/3/lis_esolver_get_rhistory)** (3), **[lis_esolver_get_status](https://linux.die.net/man/3/lis_esolver_get_status)** (3), **[lis_esolver_get_time](https://linux.die.net/man/3/lis_esolver_get_time)** (3), **[lis_esolver_get_timeex](https://linux.die.net/man/3/lis_esolver_get_timeex)** (3), **[lis_esolver_set_option](https://linux.die.net/man/3/lis_esolver_set_option)** (3), **[lis_esolver_set_optionc](https://linux.die.net/man/3/lis_esolver_set_optionc)** (3), **[lis_finalize](https://linux.die.net/man/3/lis_finalize)** (3), **[lis_initialize](https://linux.die.net/man/3/lis_initialize)** (3), **[lis_input](https://linux.die.net/man/3/lis_input)** (3), **[lis_input_matrix](https://linux.die.net/man/3/lis_input_matrix)** (3), **[lis_input_vector](https://linux.die.net/man/3/lis_input_vector)** (3), **[lis_matrix_assemble](https://linux.die.net/man/3/lis_matrix_assemble)** (3), **[lis_matrix_convert](https://linux.die.net/man/3/lis_matrix_convert)** (3), **[lis_matrix_copy](https://linux.die.net/man/3/lis_matrix_copy)** (3), **[lis_matrix_create](https://linux.die.net/man/3/lis_matrix_create)** (3), **[lis_matrix_destroy](https://linux.die.net/man/3/lis_matrix_destroy)** (3), **[lis_matrix_duplicate](https://linux.die.net/man/3/lis_matrix_duplicate)** (3), **[lis_matrix_get_diagonal](https://linux.die.net/man/3/lis_matrix_get_diagonal)** (3), **[lis_matrix_get_range](https://linux.die.net/man/3/lis_matrix_get_range)** (3), **[lis_matrix_get_size](https://linux.die.net/man/3/lis_matrix_get_size)** (3), **[lis_matrix_get_type](https://linux.die.net/man/3/lis_matrix_get_type)** (3), **[lis_matrix_malloc](https://linux.die.net/man/3/lis_matrix_malloc)** (3), **[lis_matrix_scaling](https://linux.die.net/man/3/lis_matrix_scaling)** (3), **[lis_matrix_set_blocksize](https://linux.die.net/man/3/lis_matrix_set_blocksize)** (3), **[lis_matrix_set_bsc](https://linux.die.net/man/3/lis_matrix_set_bsc)** (3), **[lis_matrix_set_bsr](https://linux.die.net/man/3/lis_matrix_set_bsr)** (3), **[lis_matrix_set_coo](https://linux.die.net/man/3/lis_matrix_set_coo)** (3), **[lis_matrix_set_csc](https://linux.die.net/man/3/lis_matrix_set_csc)** (3), **[lis_matrix_set_csr](https://linux.die.net/man/3/lis_matrix_set_csr)** (3), **[lis_matrix_set_dia](https://linux.die.net/man/3/lis_matrix_set_dia)** (3), **[lis_matrix_set_dns](https://linux.die.net/man/3/lis_matrix_set_dns)** (3), **[lis_matrix_set_ell](https://linux.die.net/man/3/lis_matrix_set_ell)** (3), **[lis_matrix_set_jad](https://linux.die.net/man/3/lis_matrix_set_jad)** (3), **[lis_matrix_set_msr](https://linux.die.net/man/3/lis_matrix_set_msr)** (3), **[lis_matrix_set_size](https://linux.die.net/man/3/lis_matrix_set_size)** (3), **[lis_matrix_set_type](https://linux.die.net/man/3/lis_matrix_set_type)** (3), **[lis_matrix_set_value](https://linux.die.net/man/3/lis_matrix_set_value)** (3), **[lis_matrix_set_vbr](https://linux.die.net/man/3/lis_matrix_set_vbr)** (3), **[lis_matvec](https://linux.die.net/man/3/lis_matvec)** (3), **[lis_matvect](https://linux.die.net/man/3/lis_matvect)** (3), **[lis_output](https://linux.die.net/man/3/lis_output)** (3), **[lis_output_matrix](https://linux.die.net/man/3/lis_output_matrix)** (3), **[lis_output_vector](https://linux.die.net/man/3/lis_output_vector)** (3), **[lis_solve](https://linux.die.net/man/3/lis_solve)** (3), **[lis_solve_kernel](https://linux.die.net/man/3/lis_solve_kernel)** (3), **[lis_solver_create](https://linux.die.net/man/3/lis_solver_create)** (3), **[lis_solver_destroy](https://linux.die.net/man/3/lis_solver_destroy)** (3), **[lis_solver_get_iters](https://linux.die.net/man/3/lis_solver_get_iters)** (3), **[lis_solver_get_itersex](https://linux.die.net/man/3/lis_solver_get_itersex)** (3), **[lis_solver_get_precon](https://linux.die.net/man/3/lis_solver_get_precon)** (3), **[lis_solver_get_preconname](https://linux.die.net/man/3/lis_solver_get_preconname)** (3), **[lis_solver_get_residualnorm](https://linux.die.net/man/3/lis_solver_get_residualnorm)** (3), **[lis_solver_get_rhistory](https://linux.die.net/man/3/lis_solver_get_rhistory)** (3), **[lis_solver_get_solver](https://linux.die.net/man/3/lis_solver_get_solver)** (3), **[lis_solver_get_solvername](https://linux.die.net/man/3/lis_solver_get_solvername)** (3), **[lis_solver_get_status](https://linux.die.net/man/3/lis_solver_get_status)** (3), **[lis_solver_get_time](https://linux.die.net/man/3/lis_solver_get_time)** (3), **[lis_solver_get_timeex](https://linux.die.net/man/3/lis_solver_get_timeex)** (3), **[lis_solver_set_option](https://linux.die.net/man/3/lis_solver_set_option)** (3), **[lis_solver_set_optionc](https://linux.die.net/man/3/lis_solver_set_optionc)** (3), **[lis_vector_axpy](https://linux.die.net/man/3/lis_vector_axpy)** (3), **[lis_vector_axpyz](https://linux.die.net/man/3/lis_vector_axpyz)** (3), **[lis_vector_copy](https://linux.die.net/man/3/lis_vector_copy)** (3), **[lis_vector_create](https://linux.die.net/man/3/lis_vector_create)** (3), **[lis_vector_destroy](https://linux.die.net/man/3/lis_vector_destroy)** (3), **[lis_vector_dot](https://linux.die.net/man/3/lis_vector_dot)** (3), **[lis_vector_duplicate](https://linux.die.net/man/3/lis_vector_duplicate)** (3), **[lis_vector_gather](https://linux.die.net/man/3/lis_vector_gather)** (3), **[lis_vector_get_range](https://linux.die.net/man/3/lis_vector_get_range)** (3), **[lis_vector_get_size](https://linux.die.net/man/3/lis_vector_get_size)** (3), **[lis_vector_get_value](https://linux.die.net/man/3/lis_vector_get_value)** (3), **[lis_vector_get_values](https://linux.die.net/man/3/lis_vector_get_values)** (3), **[lis_vector_nrm1](https://linux.die.net/man/3/lis_vector_nrm1)** (3), **[lis_vector_nrm2](https://linux.die.net/man/3/lis_vector_nrm2)** (3), **[lis_vector_nrmi](https://linux.die.net/man/3/lis_vector_nrmi)** (3), **[lis_vector_scale](https://linux.die.net/man/3/lis_vector_scale)** (3), **[lis_vector_scatter](https://linux.die.net/man/3/lis_vector_scatter)** (3), **[lis_vector_set_all](https://linux.die.net/man/3/lis_vector_set_all)** (3), **[lis_vector_set_size](https://linux.die.net/man/3/lis_vector_set_size)** (3), **[lis_vector_set_value](https://linux.die.net/man/3/lis_vector_set_value)** (3), **[lis_vector_set_values](https://linux.die.net/man/3/lis_vector_set_values)** (3), **[lis_vector_xpay](https://linux.die.net/man/3/lis_vector_xpay)** (3), **[lis_wtime](https://linux.die.net/man/3/lis_wtime)** (3)