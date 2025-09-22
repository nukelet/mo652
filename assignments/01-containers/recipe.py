#!/usr/bin/env python

import hpccm

hpccm.config.set_container_format("singularity")

Stage0 += baseimage(image="ubuntu:22.04")
compiler = gnu()
Stage0 += compiler
Stage0 += mlnx_ofed(version='5.8-3.0.7.0')
Stage0 += openmpi(cuda=False, infiniband=True, ldconfig=True,
                  version='4.1.1',
                  disable_oshmem=True, disable_static=True, with_slurm=True)
Stage0 += generic_autotools(
    build_environment={'CC': 'mpicc', 'CXX': 'mpicxx'},
    enable_cuda=False,
    prefix='/usr/local/osu',
    url='http://mvapich.cse.ohio-state.edu/download/mvapich/osu-micro-benchmarks-5.7.tar.gz')
