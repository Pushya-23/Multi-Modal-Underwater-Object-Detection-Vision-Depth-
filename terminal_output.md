  bzip2 cpp cpp-13 cpp-13-x86-64-linux-gnu cpp-x86-64-linux-gnu dpkg-dev fakeroot g++ g++-13 g++-13-x86-64-linux-gnu
  g++-x86-64-linux-gnu gcc gcc-13 gcc-13-base gcc-13-x86-64-linux-gnu gcc-x86-64-linux-gnu libalgorithm-diff-perl
  libalgorithm-diff-xs-perl libalgorithm-merge-perl libaom3 libasan8 libatomic1 libc-dev-bin libc-devtools libc6-dev
  libcc1-0 libcrypt-dev libde265-0 libdpkg-perl libfakeroot libfile-fcntllock-perl libgcc-13-dev libgd3 libgomp1
  libheif-plugin-aomdec libheif-plugin-aomenc libheif-plugin-libde265 libheif1 libhwasan0 libisl23 libitm1 liblsan0
  libmpc3 libquadmath0 libstdc++-13-dev libtsan2 libubsan1 libxpm4 linux-libc-dev lto-disabled-list make
  manpages-dev rpcsvc-proto
Suggested packages:
  bzip2-doc cpp-doc gcc-13-locales cpp-13-doc debian-keyring g++-multilib g++-13-multilib gcc-13-doc gcc-multilib
  autoconf automake libtool flex bison gdb gcc-doc gcc-13-multilib gdb-x86-64-linux-gnu glibc-doc bzr libgd-tools
  libheif-plugin-x265 libheif-plugin-ffmpegdec libheif-plugin-jpegdec libheif-plugin-jpegenc libheif-plugin-j2kdec
  libheif-plugin-j2kenc libheif-plugin-rav1e libheif-plugin-svtenc libstdc++-13-doc make-doc
The following NEW packages will be installed:
  build-essential bzip2 cpp cpp-13 cpp-13-x86-64-linux-gnu cpp-x86-64-linux-gnu dpkg-dev fakeroot g++ g++-13
  g++-13-x86-64-linux-gnu g++-x86-64-linux-gnu gcc gcc-13 gcc-13-base gcc-13-x86-64-linux-gnu gcc-x86-64-linux-gnu
  libalgorithm-diff-perl libalgorithm-diff-xs-perl libalgorithm-merge-perl libaom3 libasan8 libatomic1 libc-dev-bin
  libc-devtools libc6-dev libcc1-0 libcrypt-dev libde265-0 libdpkg-perl libfakeroot libfile-fcntllock-perl
  libgcc-13-dev libgd3 libgomp1 libheif-plugin-aomdec libheif-plugin-aomenc libheif-plugin-libde265 libheif1
  libhwasan0 libisl23 libitm1 liblsan0 libmpc3 libquadmath0 libstdc++-13-dev libtsan2 libubsan1 libxpm4
  linux-libc-dev lto-disabled-list make manpages-dev rpcsvc-proto
0 upgraded, 54 newly installed, 0 to remove and 0 not upgraded.
Need to get 10.7 MB/71.5 MB of archives.
After this operation, 242 MB of additional disk space will be used.
Get:1 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1 [10.7 MB]
Ign:1 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1
Get:1 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1 [10.7 MB]
Ign:1 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1
Get:1 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1 [10.7 MB]
Ign:1 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1
Get:1 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1 [10.7 MB]
Ign:1 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1
Get:1 http://security.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1 [10.7 MB]
Err:1 http://security.ubuntu.com/ubuntu noble-updates/main amd64 cpp-13-x86-64-linux-gnu amd64 13.3.0-6ubuntu2~24.04.1
  Undetermined Error [IP: 185.125.190.81 80]
E: Failed to fetch http://security.ubuntu.com/ubuntu/pool/main/g/gcc-13/cpp-13-x86-64-linux-gnu_13.3.0-6ubuntu2%7e24.04.1_amd64.deb  Undetermined Error [IP: 185.125.190.81 80]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ python3 train.py 
Using device: cuda
Compiling model via Triton (takes a moment)...
/tmp/tmp2or3mwds/cuda_utils.c:9:10: fatal error: Python.h: No such file or directory
    9 | #include <Python.h>
      |          ^~~~~~~~~~
compilation terminated.
Traceback (most recent call last):
  File "/home/DL Project/train.py", line 185, in <module>
    outputs = optimized_model(rgb, depth)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_dynamo/eval_frame.py", line 473, in __call__
    return super().__call__(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/nn/modules/module.py", line 1778, in _wrapped_call_impl
    return self._call_impl(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/nn/modules/module.py", line 1789, in _call_impl
    return forward_call(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_dynamo/eval_frame.py", line 1055, in compile_wrapper
    raise e.remove_dynamo_frames() from None  # see TORCHDYNAMO_VERBOSE=1
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/compile_fx.py", line 1069, in _compile_fx_inner
    raise InductorError(e, currentframe()).with_traceback(
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/compile_fx.py", line 1049, in _compile_fx_inner
    mb_compiled_graph = fx_codegen_and_compile(
                        ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/compile_fx.py", line 1832, in fx_codegen_and_compile
    return scheme.codegen_and_compile(gm, example_inputs, inputs_to_check, graph_kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/compile_fx.py", line 1593, in codegen_and_compile
    compiled_module = graph.compile_to_module()
                      ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/graph.py", line 2607, in compile_to_module
    return self._compile_to_module()
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/graph.py", line 2613, in _compile_to_module
    self.codegen_with_cpp_wrapper() if self.cpp_wrapper else self.codegen()
                                                             ^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/graph.py", line 2549, in codegen
    self.scheduler.codegen()
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/scheduler.py", line 7327, in codegen
    self._codegen_partitions()
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/scheduler.py", line 7467, in _codegen_partitions
    self._codegen(partition)
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/scheduler.py", line 7618, in _codegen
    self.get_backend(device).codegen_node(node)
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/codegen/cuda_combined_scheduling.py", line 152, in codegen_node
    return self._triton_scheduling.codegen_node(node)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/codegen/simd.py", line 1864, in codegen_node
    return self._codegen_nodes(nodes, coalesce_analysis)  # type: ignore[arg-type]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/codegen/simd.py", line 1837, in _codegen_nodes
    return self.codegen_node_schedule(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/codegen/simd.py", line 1961, in codegen_node_schedule
    src_code = kernel.codegen_kernel()
               ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/codegen/triton.py", line 5744, in codegen_kernel
    **self.inductor_meta_common(),
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/_inductor/codegen/triton.py", line 5552, in inductor_meta_common
    "backend_hash": torch.utils._triton.triton_hash_with_backend(),
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/utils/_triton.py", line 219, in triton_hash_with_backend
    backend = triton_backend()
              ^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/torch/utils/_triton.py", line 193, in triton_backend
    target = driver.active.get_current_target()
             ^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/triton/runtime/driver.py", line 39, in active
    self._active = self.default
                   ^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/triton/runtime/driver.py", line 33, in default
    self._default = _create_driver()
                    ^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/triton/runtime/driver.py", line 21, in _create_driver
    return active_drivers[0]()
           ^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/triton/backends/nvidia/driver.py", line 336, in __init__
    self.utils = CudaUtils()  # TODO: make static
                 ^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/triton/backends/nvidia/driver.py", line 66, in __init__
    mod = compile_module_from_src(
          ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/triton/runtime/build.py", line 93, in compile_module_from_src
    so = _build(name, src_path, tmpdir, library_dirs or [], include_dirs or [], libraries or [], ccflags or [])
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/DL Project/dl_env/lib/python3.12/site-packages/triton/runtime/build.py", line 48, in _build
    subprocess.check_call(cc_cmd, stdout=subprocess.DEVNULL)
  File "/usr/lib/python3.12/subprocess.py", line 413, in check_call
    raise CalledProcessError(retcode, cmd)
torch._inductor.exc.InductorError: CalledProcessError: Command '['/usr/bin/gcc', '/tmp/tmp2or3mwds/cuda_utils.c', '-O3', '-shared', '-fPIC', '-Wno-psabi', '-o', '/tmp/tmp2or3mwds/cuda_utils.cpython-312-x86_64-linux-gnu.so', '-l:libcuda.so.1', '-L/home/DL Project/dl_env/lib/python3.12/site-packages/triton/backends/nvidia/lib', '-L/usr/lib/wsl/lib', '-I/home/DL Project/dl_env/lib/python3.12/site-packages/triton/backends/nvidia/include', '-I/tmp/tmp2or3mwds', '-I/usr/include/python3.12']' returned non-zero exit status 1.

Set TORCHDYNAMO_VERBOSE=1 for the internal stack trace (please do this especially if you're reporting a bug to PyTorch). For even more developer context, set TORCH_LOGS="+dynamo"

(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ sudo apt install python3-dev -y
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following additional packages will be installed:
  javascript-common libexpat1-dev libjs-jquery libjs-sphinxdoc libjs-underscore libpython3-dev libpython3.12-dev
  python3.12-dev zlib1g-dev
Suggested packages:
  apache2 | lighttpd | httpd
The following NEW packages will be installed:
  javascript-common libexpat1-dev libjs-jquery libjs-sphinxdoc libjs-underscore libpython3-dev libpython3.12-dev
  python3-dev python3.12-dev zlib1g-dev
0 upgraded, 10 newly installed, 0 to remove and 0 not upgraded.
Need to get 7851 kB of archives.
After this operation, 34.0 MB of additional disk space will be used.
Get:1 http://archive.ubuntu.com/ubuntu noble/main amd64 javascript-common all 11+nmu1 [5936 B]
Get:2 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libexpat1-dev amd64 2.6.1-2ubuntu0.4 [140 kB]
Get:3 http://archive.ubuntu.com/ubuntu noble/main amd64 libjs-jquery all 3.6.1+dfsg+~3.5.14-1 [328 kB]
Get:4 http://archive.ubuntu.com/ubuntu noble/main amd64 libjs-underscore all 1.13.4~dfsg+~1.11.4-3 [118 kB]
Get:5 http://archive.ubuntu.com/ubuntu noble/main amd64 libjs-sphinxdoc all 7.2.6-6 [149 kB]
Get:6 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 zlib1g-dev amd64 1:1.3.dfsg-3.1ubuntu2.1 [894 kB]
Get:7 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libpython3.12-dev amd64 3.12.3-1ubuntu0.12 [5681 kB]
Get:8 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libpython3-dev amd64 3.12.3-0ubuntu2.1 [10.3 kB]
Get:9 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 python3.12-dev amd64 3.12.3-1ubuntu0.12 [498 kB]
Get:10 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 python3-dev amd64 3.12.3-0ubuntu2.1 [26.7 kB]
Fetched 7851 kB in 5s (1533 kB/s)        
Selecting previously unselected package javascript-common.
(Reading database ... 46744 files and directories currently installed.)
Preparing to unpack .../0-javascript-common_11+nmu1_all.deb ...
Unpacking javascript-common (11+nmu1) ...
Selecting previously unselected package libexpat1-dev:amd64.
Preparing to unpack .../1-libexpat1-dev_2.6.1-2ubuntu0.4_amd64.deb ...
Unpacking libexpat1-dev:amd64 (2.6.1-2ubuntu0.4) ...
Selecting previously unselected package libjs-jquery.
Preparing to unpack .../2-libjs-jquery_3.6.1+dfsg+~3.5.14-1_all.deb ...
Unpacking libjs-jquery (3.6.1+dfsg+~3.5.14-1) ...
Selecting previously unselected package libjs-underscore.
Preparing to unpack .../3-libjs-underscore_1.13.4~dfsg+~1.11.4-3_all.deb ...
Unpacking libjs-underscore (1.13.4~dfsg+~1.11.4-3) ...
Selecting previously unselected package libjs-sphinxdoc.
Preparing to unpack .../4-libjs-sphinxdoc_7.2.6-6_all.deb ...
Unpacking libjs-sphinxdoc (7.2.6-6) ...
Selecting previously unselected package zlib1g-dev:amd64.
Preparing to unpack .../5-zlib1g-dev_1%3a1.3.dfsg-3.1ubuntu2.1_amd64.deb ...
Unpacking zlib1g-dev:amd64 (1:1.3.dfsg-3.1ubuntu2.1) ...
Selecting previously unselected package libpython3.12-dev:amd64.
Preparing to unpack .../6-libpython3.12-dev_3.12.3-1ubuntu0.12_amd64.deb ...
Unpacking libpython3.12-dev:amd64 (3.12.3-1ubuntu0.12) ...
Selecting previously unselected package libpython3-dev:amd64.
Preparing to unpack .../7-libpython3-dev_3.12.3-0ubuntu2.1_amd64.deb ...
Unpacking libpython3-dev:amd64 (3.12.3-0ubuntu2.1) ...
Selecting previously unselected package python3.12-dev.
Preparing to unpack .../8-python3.12-dev_3.12.3-1ubuntu0.12_amd64.deb ...
Unpacking python3.12-dev (3.12.3-1ubuntu0.12) ...
Selecting previously unselected package python3-dev.
Preparing to unpack .../9-python3-dev_3.12.3-0ubuntu2.1_amd64.deb ...
Unpacking python3-dev (3.12.3-0ubuntu2.1) ...
Setting up javascript-common (11+nmu1) ...
Setting up libexpat1-dev:amd64 (2.6.1-2ubuntu0.4) ...
Setting up zlib1g-dev:amd64 (1:1.3.dfsg-3.1ubuntu2.1) ...
Setting up libjs-jquery (3.6.1+dfsg+~3.5.14-1) ...
Setting up libjs-underscore (1.13.4~dfsg+~1.11.4-3) ...
Setting up libpython3.12-dev:amd64 (3.12.3-1ubuntu0.12) ...
Setting up python3.12-dev (3.12.3-1ubuntu0.12) ...
Setting up libjs-sphinxdoc (7.2.6-6) ...
Setting up libpython3-dev:amd64 (3.12.3-0ubuntu2.1) ...
Setting up python3-dev (3.12.3-0ubuntu2.1) ...
Processing triggers for man-db (2.12.0-4build2) ...
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ python3 train.py 
Using device: cuda
Compiling model via Triton (takes a moment)...
Epoch [1/20] | Batch [0/449] | Loss: 0.8514
Epoch [1/20] | Batch [50/449] | Loss: 0.3763
Epoch [1/20] | Batch [100/449] | Loss: 0.3687
Epoch [1/20] | Batch [150/449] | Loss: 0.3217
Epoch [1/20] | Batch [200/449] | Loss: 0.2069
Epoch [1/20] | Batch [250/449] | Loss: 0.2624
Epoch [1/20] | Batch [300/449] | Loss: 0.2704
Epoch [1/20] | Batch [350/449] | Loss: 0.3190
Epoch [1/20] | Batch [400/449] | Loss: 0.1962
--- Epoch 1 Summary | Train Loss: 0.3245 | Val Loss: 0.2592 ---
Epoch [2/20] | Batch [0/449] | Loss: 0.2824
Epoch [2/20] | Batch [50/449] | Loss: 0.2873
Epoch [2/20] | Batch [100/449] | Loss: 0.3634
Epoch [2/20] | Batch [150/449] | Loss: 0.2244
Epoch [2/20] | Batch [200/449] | Loss: 0.2049
Epoch [2/20] | Batch [250/449] | Loss: 0.2475
Epoch [2/20] | Batch [300/449] | Loss: 0.1918
Epoch [2/20] | Batch [350/449] | Loss: 0.1827
Epoch [2/20] | Batch [400/449] | Loss: 0.2816
--- Epoch 2 Summary | Train Loss: 0.2447 | Val Loss: 0.2347 ---
Epoch [3/20] | Batch [0/449] | Loss: 0.1881
Epoch [3/20] | Batch [50/449] | Loss: 0.2637
Epoch [3/20] | Batch [100/449] | Loss: 0.1465
Epoch [3/20] | Batch [150/449] | Loss: 0.1969
Epoch [3/20] | Batch [200/449] | Loss: 0.1904
Epoch [3/20] | Batch [250/449] | Loss: 0.2370
Epoch [3/20] | Batch [300/449] | Loss: 0.2236
Epoch [3/20] | Batch [350/449] | Loss: 0.1738
Epoch [3/20] | Batch [400/449] | Loss: 0.2171
--- Epoch 3 Summary | Train Loss: 0.2138 | Val Loss: 0.2027 ---
Epoch [4/20] | Batch [0/449] | Loss: 0.2095
Epoch [4/20] | Batch [50/449] | Loss: 0.1476
Epoch [4/20] | Batch [100/449] | Loss: 0.2072
Epoch [4/20] | Batch [150/449] | Loss: 0.2123
Epoch [4/20] | Batch [200/449] | Loss: 0.1668
Epoch [4/20] | Batch [250/449] | Loss: 0.1244
Epoch [4/20] | Batch [300/449] | Loss: 0.1505
Epoch [4/20] | Batch [350/449] | Loss: 0.2417
Epoch [4/20] | Batch [400/449] | Loss: 0.1824
--- Epoch 4 Summary | Train Loss: 0.1910 | Val Loss: 0.2024 ---
Epoch [5/20] | Batch [0/449] | Loss: 0.1492
Epoch [5/20] | Batch [50/449] | Loss: 0.1443
Epoch [5/20] | Batch [100/449] | Loss: 0.1124
Epoch [5/20] | Batch [150/449] | Loss: 0.2298
Epoch [5/20] | Batch [200/449] | Loss: 0.1354
Epoch [5/20] | Batch [250/449] | Loss: 0.1272
Epoch [5/20] | Batch [300/449] | Loss: 0.1538
Epoch [5/20] | Batch [350/449] | Loss: 0.1296
Epoch [5/20] | Batch [400/449] | Loss: 0.1640
--- Epoch 5 Summary | Train Loss: 0.1683 | Val Loss: 0.1838 ---
Epoch [6/20] | Batch [0/449] | Loss: 0.1829
Epoch [6/20] | Batch [50/449] | Loss: 0.2112
Epoch [6/20] | Batch [100/449] | Loss: 0.1293
Epoch [6/20] | Batch [150/449] | Loss: 0.1614
Epoch [6/20] | Batch [200/449] | Loss: 0.0906
Epoch [6/20] | Batch [250/449] | Loss: 0.2459
Epoch [6/20] | Batch [300/449] | Loss: 0.1422
Epoch [6/20] | Batch [350/449] | Loss: 0.1096
Epoch [6/20] | Batch [400/449] | Loss: 0.1572
--- Epoch 6 Summary | Train Loss: 0.1520 | Val Loss: 0.1776 ---
Epoch [7/20] | Batch [0/449] | Loss: 0.1035
Epoch [7/20] | Batch [50/449] | Loss: 0.1133
Epoch [7/20] | Batch [100/449] | Loss: 0.1095
Epoch [7/20] | Batch [150/449] | Loss: 0.1399
Epoch [7/20] | Batch [200/449] | Loss: 0.0879
Epoch [7/20] | Batch [250/449] | Loss: 0.1723
Epoch [7/20] | Batch [300/449] | Loss: 0.1616
Epoch [7/20] | Batch [350/449] | Loss: 0.0981
Epoch [7/20] | Batch [400/449] | Loss: 0.1067
--- Epoch 7 Summary | Train Loss: 0.1302 | Val Loss: 0.1893 ---
Epoch [8/20] | Batch [0/449] | Loss: 0.1239
Epoch [8/20] | Batch [50/449] | Loss: 0.1103
Epoch [8/20] | Batch [100/449] | Loss: 0.1006
Epoch [8/20] | Batch [150/449] | Loss: 0.1001
Epoch [8/20] | Batch [200/449] | Loss: 0.0928
Epoch [8/20] | Batch [250/449] | Loss: 0.0889
Epoch [8/20] | Batch [300/449] | Loss: 0.1070
Epoch [8/20] | Batch [350/449] | Loss: 0.0868
Epoch [8/20] | Batch [400/449] | Loss: 0.1297
--- Epoch 8 Summary | Train Loss: 0.1162 | Val Loss: 0.2022 ---
Epoch [9/20] | Batch [0/449] | Loss: 0.0940
Epoch [9/20] | Batch [50/449] | Loss: 0.0841
Epoch [9/20] | Batch [100/449] | Loss: 0.0646
Epoch [9/20] | Batch [150/449] | Loss: 0.0912
Epoch [9/20] | Batch [200/449] | Loss: 0.0875
Epoch [9/20] | Batch [250/449] | Loss: 0.0837
Epoch [9/20] | Batch [300/449] | Loss: 0.0895
Epoch [9/20] | Batch [350/449] | Loss: 0.1456
Epoch [9/20] | Batch [400/449] | Loss: 0.0963
--- Epoch 9 Summary | Train Loss: 0.1027 | Val Loss: 0.2133 ---
Epoch [10/20] | Batch [0/449] | Loss: 0.1022
Epoch [10/20] | Batch [50/449] | Loss: 0.1096
Epoch [10/20] | Batch [100/449] | Loss: 0.1108
Epoch [10/20] | Batch [150/449] | Loss: 0.0942
Epoch [10/20] | Batch [200/449] | Loss: 0.0608
Epoch [10/20] | Batch [250/449] | Loss: 0.0981
Epoch [10/20] | Batch [300/449] | Loss: 0.1047
Epoch [10/20] | Batch [350/449] | Loss: 0.0911
Epoch [10/20] | Batch [400/449] | Loss: 0.1180
--- Epoch 10 Summary | Train Loss: 0.0941 | Val Loss: 0.1814 ---
Epoch [11/20] | Batch [0/449] | Loss: 0.0637
Epoch [11/20] | Batch [50/449] | Loss: 0.0839
Epoch [11/20] | Batch [100/449] | Loss: 0.0893
Epoch [11/20] | Batch [150/449] | Loss: 0.0650
Epoch [11/20] | Batch [200/449] | Loss: 0.0968
Epoch [11/20] | Batch [250/449] | Loss: 0.1093
Epoch [11/20] | Batch [300/449] | Loss: 0.1124
Epoch [11/20] | Batch [350/449] | Loss: 0.0878
Epoch [11/20] | Batch [400/449] | Loss: 0.0894
--- Epoch 11 Summary | Train Loss: 0.0866 | Val Loss: 0.1825 ---
Epoch [12/20] | Batch [0/449] | Loss: 0.0725
Epoch [12/20] | Batch [50/449] | Loss: 0.0431
Epoch [12/20] | Batch [100/449] | Loss: 0.1138
Epoch [12/20] | Batch [150/449] | Loss: 0.0697
Epoch [12/20] | Batch [200/449] | Loss: 0.0823
Epoch [12/20] | Batch [250/449] | Loss: 0.1154
Epoch [12/20] | Batch [300/449] | Loss: 0.0620
Epoch [12/20] | Batch [350/449] | Loss: 0.0952
Epoch [12/20] | Batch [400/449] | Loss: 0.0869
--- Epoch 12 Summary | Train Loss: 0.0807 | Val Loss: 0.1767 ---
Epoch [13/20] | Batch [0/449] | Loss: 0.0528
Epoch [13/20] | Batch [50/449] | Loss: 0.1005
Epoch [13/20] | Batch [100/449] | Loss: 0.0656
Epoch [13/20] | Batch [150/449] | Loss: 0.0673
Epoch [13/20] | Batch [200/449] | Loss: 0.0603
Epoch [13/20] | Batch [250/449] | Loss: 0.0596
Epoch [13/20] | Batch [300/449] | Loss: 0.0829
Epoch [13/20] | Batch [350/449] | Loss: 0.0689
Epoch [13/20] | Batch [400/449] | Loss: 0.0584
--- Epoch 13 Summary | Train Loss: 0.0758 | Val Loss: 0.1886 ---
Epoch [14/20] | Batch [0/449] | Loss: 0.0425
Epoch [14/20] | Batch [50/449] | Loss: 0.0656
Epoch [14/20] | Batch [100/449] | Loss: 0.0644
Epoch [14/20] | Batch [150/449] | Loss: 0.0950
Epoch [14/20] | Batch [200/449] | Loss: 0.0823
Epoch [14/20] | Batch [250/449] | Loss: 0.0643
Epoch [14/20] | Batch [300/449] | Loss: 0.0564
Epoch [14/20] | Batch [350/449] | Loss: 0.0600
Epoch [14/20] | Batch [400/449] | Loss: 0.0563
--- Epoch 14 Summary | Train Loss: 0.0695 | Val Loss: 0.1925 ---
Epoch [15/20] | Batch [0/449] | Loss: 0.0500
Epoch [15/20] | Batch [50/449] | Loss: 0.0518
Epoch [15/20] | Batch [100/449] | Loss: 0.0605
Epoch [15/20] | Batch [150/449] | Loss: 0.0849
Epoch [15/20] | Batch [200/449] | Loss: 0.0798
Epoch [15/20] | Batch [250/449] | Loss: 0.0799
Epoch [15/20] | Batch [300/449] | Loss: 0.0684
Epoch [15/20] | Batch [350/449] | Loss: 0.0636
Epoch [15/20] | Batch [400/449] | Loss: 0.0601
--- Epoch 15 Summary | Train Loss: 0.0642 | Val Loss: 0.2088 ---
Epoch [16/20] | Batch [0/449] | Loss: 0.0608
Epoch [16/20] | Batch [50/449] | Loss: 0.0577
Epoch [16/20] | Batch [100/449] | Loss: 0.0599
Epoch [16/20] | Batch [150/449] | Loss: 0.0670
Epoch [16/20] | Batch [200/449] | Loss: 0.0677
Epoch [16/20] | Batch [250/449] | Loss: 0.0430
Epoch [16/20] | Batch [300/449] | Loss: 0.0551
Epoch [16/20] | Batch [350/449] | Loss: 0.0486
Epoch [16/20] | Batch [400/449] | Loss: 0.0518
--- Epoch 16 Summary | Train Loss: 0.0619 | Val Loss: 0.2211 ---
Epoch [17/20] | Batch [0/449] | Loss: 0.0541
Epoch [17/20] | Batch [50/449] | Loss: 0.0611
Epoch [17/20] | Batch [100/449] | Loss: 0.0517
Epoch [17/20] | Batch [150/449] | Loss: 0.0544
Epoch [17/20] | Batch [200/449] | Loss: 0.0495
Epoch [17/20] | Batch [250/449] | Loss: 0.0782
Epoch [17/20] | Batch [300/449] | Loss: 0.0646
Epoch [17/20] | Batch [350/449] | Loss: 0.0870
Epoch [17/20] | Batch [400/449] | Loss: 0.0561
--- Epoch 17 Summary | Train Loss: 0.0568 | Val Loss: 0.2273 ---
Epoch [18/20] | Batch [0/449] | Loss: 0.0566
Epoch [18/20] | Batch [50/449] | Loss: 0.0561
Epoch [18/20] | Batch [100/449] | Loss: 0.0539
Epoch [18/20] | Batch [150/449] | Loss: 0.0424
Epoch [18/20] | Batch [200/449] | Loss: 0.0475
Epoch [18/20] | Batch [250/449] | Loss: 0.0461
Epoch [18/20] | Batch [300/449] | Loss: 0.0584
Epoch [18/20] | Batch [350/449] | Loss: 0.0474
Epoch [18/20] | Batch [400/449] | Loss: 0.0474
--- Epoch 18 Summary | Train Loss: 0.0552 | Val Loss: 0.2155 ---
Epoch [19/20] | Batch [0/449] | Loss: 0.0506
Epoch [19/20] | Batch [50/449] | Loss: 0.0530
Epoch [19/20] | Batch [100/449] | Loss: 0.0509
Epoch [19/20] | Batch [150/449] | Loss: 0.0395
Epoch [19/20] | Batch [200/449] | Loss: 0.0781
Epoch [19/20] | Batch [250/449] | Loss: 0.0557
Epoch [19/20] | Batch [300/449] | Loss: 0.0501
Epoch [19/20] | Batch [350/449] | Loss: 0.0634
Epoch [19/20] | Batch [400/449] | Loss: 0.0501
--- Epoch 19 Summary | Train Loss: 0.0540 | Val Loss: 0.2457 ---
Epoch [20/20] | Batch [0/449] | Loss: 0.0431
Epoch [20/20] | Batch [50/449] | Loss: 0.0581
Epoch [20/20] | Batch [100/449] | Loss: 0.0410
Epoch [20/20] | Batch [150/449] | Loss: 0.0415
Epoch [20/20] | Batch [200/449] | Loss: 0.0337
Epoch [20/20] | Batch [250/449] | Loss: 0.0495
Epoch [20/20] | Batch [300/449] | Loss: 0.0454
Epoch [20/20] | Batch [350/449] | Loss: 0.0630
Epoch [20/20] | Batch [400/449] | Loss: 0.0559
--- Epoch 20 Summary | Train Loss: 0.0550 | Val Loss: 0.2348 ---
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ ls
 USOD10k      'dl model.ipynb'    'dl project.ipynb:Zone.Identifier'   ftest.py             stest.py   train.py
 __pycache__  'dl project.ipynb'   dl_env                             'new attempt.ipynb'   test.py    ttest.py
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ cd dl_env/
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project/dl_env$ ;s
bash: syntax error near unexpected token `;'
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project/dl_env$ ls
bin  include  lib  lib64  pyvenv.cfg  share
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project/dl_env$ cd ..
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ vim train.py 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ python3 train.py 
Using device: cuda
Compiling model via Triton (takes a moment)...
Epoch [1/50] | Batch [0/449] | Loss: 1.2153
Epoch [1/50] | Batch [50/449] | Loss: 0.4524
Epoch [1/50] | Batch [100/449] | Loss: 0.3127
Epoch [1/50] | Batch [150/449] | Loss: 0.3221
Epoch [1/50] | Batch [200/449] | Loss: 0.3876
Epoch [1/50] | Batch [250/449] | Loss: 0.3479
Epoch [1/50] | Batch [300/449] | Loss: 0.2533
Epoch [1/50] | Batch [350/449] | Loss: 0.2144
Epoch [1/50] | Batch [400/449] | Loss: 0.2587
--- Epoch 1 Summary | Train Loss: 0.3534 | Val Loss: 0.2583 ---
Epoch [2/50] | Batch [0/449] | Loss: 0.2781
Epoch [2/50] | Batch [50/449] | Loss: 0.1892
Epoch [2/50] | Batch [100/449] | Loss: 0.1894
Epoch [2/50] | Batch [150/449] | Loss: 0.2267
Epoch [2/50] | Batch [200/449] | Loss: 0.2659
Epoch [2/50] | Batch [250/449] | Loss: 0.2012
Epoch [2/50] | Batch [300/449] | Loss: 0.1671
Epoch [2/50] | Batch [350/449] | Loss: 0.2701
Epoch [2/50] | Batch [400/449] | Loss: 0.2628
--- Epoch 2 Summary | Train Loss: 0.2426 | Val Loss: 0.2293 ---
Epoch [3/50] | Batch [0/449] | Loss: 0.2773
Epoch [3/50] | Batch [50/449] | Loss: 0.2098
Epoch [3/50] | Batch [100/449] | Loss: 0.2521
Epoch [3/50] | Batch [150/449] | Loss: 0.1592
Epoch [3/50] | Batch [200/449] | Loss: 0.2213
Epoch [3/50] | Batch [250/449] | Loss: 0.2791
Epoch [3/50] | Batch [300/449] | Loss: 0.1572
Epoch [3/50] | Batch [350/449] | Loss: 0.1326
Epoch [3/50] | Batch [400/449] | Loss: 0.2753
--- Epoch 3 Summary | Train Loss: 0.2144 | Val Loss: 0.2139 ---
Epoch [4/50] | Batch [0/449] | Loss: 0.1761
Epoch [4/50] | Batch [50/449] | Loss: 0.1842
Epoch [4/50] | Batch [100/449] | Loss: 0.2349
Epoch [4/50] | Batch [150/449] | Loss: 0.1636
Epoch [4/50] | Batch [200/449] | Loss: 0.1535
Epoch [4/50] | Batch [250/449] | Loss: 0.3352
Epoch [4/50] | Batch [300/449] | Loss: 0.1638
Epoch [4/50] | Batch [350/449] | Loss: 0.2748
Epoch [4/50] | Batch [400/449] | Loss: 0.2397
--- Epoch 4 Summary | Train Loss: 0.1912 | Val Loss: 0.1907 ---
Epoch [5/50] | Batch [0/449] | Loss: 0.1323
Epoch [5/50] | Batch [50/449] | Loss: 0.1533
Epoch [5/50] | Batch [100/449] | Loss: 0.1525
Epoch [5/50] | Batch [150/449] | Loss: 0.1763
Epoch [5/50] | Batch [200/449] | Loss: 0.1288
Epoch [5/50] | Batch [250/449] | Loss: 0.1204
Epoch [5/50] | Batch [300/449] | Loss: 0.1921
Epoch [5/50] | Batch [350/449] | Loss: 0.1866
Epoch [5/50] | Batch [400/449] | Loss: 0.0911
--- Epoch 5 Summary | Train Loss: 0.1698 | Val Loss: 0.1838 ---
Epoch [6/50] | Batch [0/449] | Loss: 0.2275
Epoch [6/50] | Batch [50/449] | Loss: 0.1776
Epoch [6/50] | Batch [100/449] | Loss: 0.1604
Epoch [6/50] | Batch [150/449] | Loss: 0.1492
Epoch [6/50] | Batch [200/449] | Loss: 0.1753
Epoch [6/50] | Batch [250/449] | Loss: 0.2168
Epoch [6/50] | Batch [300/449] | Loss: 0.1994
Epoch [6/50] | Batch [350/449] | Loss: 0.1046
Epoch [6/50] | Batch [400/449] | Loss: 0.1278
--- Epoch 6 Summary | Train Loss: 0.1507 | Val Loss: 0.1835 ---
Epoch [7/50] | Batch [0/449] | Loss: 0.1522
Epoch [7/50] | Batch [50/449] | Loss: 0.1219
Epoch [7/50] | Batch [100/449] | Loss: 0.0998
Epoch [7/50] | Batch [150/449] | Loss: 0.2278
Epoch [7/50] | Batch [200/449] | Loss: 0.0701
Epoch [7/50] | Batch [250/449] | Loss: 0.1385
Epoch [7/50] | Batch [300/449] | Loss: 0.1075
Epoch [7/50] | Batch [350/449] | Loss: 0.0958
Epoch [7/50] | Batch [400/449] | Loss: 0.0958
--- Epoch 7 Summary | Train Loss: 0.1315 | Val Loss: 0.1763 ---
Epoch [8/50] | Batch [0/449] | Loss: 0.1135
Epoch [8/50] | Batch [50/449] | Loss: 0.0954
Epoch [8/50] | Batch [100/449] | Loss: 0.0636
Epoch [8/50] | Batch [150/449] | Loss: 0.0798
Epoch [8/50] | Batch [200/449] | Loss: 0.0864
Epoch [8/50] | Batch [250/449] | Loss: 0.2354
Epoch [8/50] | Batch [300/449] | Loss: 0.0847
Epoch [8/50] | Batch [350/449] | Loss: 0.1180
Epoch [8/50] | Batch [400/449] | Loss: 0.1310
--- Epoch 8 Summary | Train Loss: 0.1160 | Val Loss: 0.1876 ---
Epoch [9/50] | Batch [0/449] | Loss: 0.1580
Epoch [9/50] | Batch [50/449] | Loss: 0.1219
Epoch [9/50] | Batch [100/449] | Loss: 0.1109
Epoch [9/50] | Batch [150/449] | Loss: 0.1142
Epoch [9/50] | Batch [200/449] | Loss: 0.0945
Epoch [9/50] | Batch [250/449] | Loss: 0.1127
Epoch [9/50] | Batch [300/449] | Loss: 0.1000
Epoch [9/50] | Batch [350/449] | Loss: 0.1485
Epoch [9/50] | Batch [400/449] | Loss: 0.1064
--- Epoch 9 Summary | Train Loss: 0.1079 | Val Loss: 0.1730 ---
Epoch [10/50] | Batch [0/449] | Loss: 0.0923
Epoch [10/50] | Batch [50/449] | Loss: 0.0778
Epoch [10/50] | Batch [100/449] | Loss: 0.0855
Epoch [10/50] | Batch [150/449] | Loss: 0.0867
Epoch [10/50] | Batch [200/449] | Loss: 0.1046
Epoch [10/50] | Batch [250/449] | Loss: 0.0879
Epoch [10/50] | Batch [300/449] | Loss: 0.0883
Epoch [10/50] | Batch [350/449] | Loss: 0.0996
Epoch [10/50] | Batch [400/449] | Loss: 0.0909
--- Epoch 10 Summary | Train Loss: 0.0940 | Val Loss: 0.1787 ---
Epoch [11/50] | Batch [0/449] | Loss: 0.0817
Epoch [11/50] | Batch [50/449] | Loss: 0.0955
Epoch [11/50] | Batch [100/449] | Loss: 0.0630
Epoch [11/50] | Batch [150/449] | Loss: 0.0598
Epoch [11/50] | Batch [200/449] | Loss: 0.0894
Epoch [11/50] | Batch [250/449] | Loss: 0.0601
Epoch [11/50] | Batch [300/449] | Loss: 0.0744
Epoch [11/50] | Batch [350/449] | Loss: 0.0534
Epoch [11/50] | Batch [400/449] | Loss: 0.0647
--- Epoch 11 Summary | Train Loss: 0.0839 | Val Loss: 0.1890 ---
Epoch [12/50] | Batch [0/449] | Loss: 0.0607
Epoch [12/50] | Batch [50/449] | Loss: 0.0602
Epoch [12/50] | Batch [100/449] | Loss: 0.0600
Epoch [12/50] | Batch [150/449] | Loss: 0.0725
Epoch [12/50] | Batch [200/449] | Loss: 0.0910
Epoch [12/50] | Batch [250/449] | Loss: 0.0654
Epoch [12/50] | Batch [300/449] | Loss: 0.0834
Epoch [12/50] | Batch [350/449] | Loss: 0.0657
Epoch [12/50] | Batch [400/449] | Loss: 0.0986
--- Epoch 12 Summary | Train Loss: 0.0788 | Val Loss: 0.1780 ---
Epoch [13/50] | Batch [0/449] | Loss: 0.0657
Epoch [13/50] | Batch [50/449] | Loss: 0.0422
Epoch [13/50] | Batch [100/449] | Loss: 0.0984
Epoch [13/50] | Batch [150/449] | Loss: 0.0760
Epoch [13/50] | Batch [200/449] | Loss: 0.0717
Epoch [13/50] | Batch [250/449] | Loss: 0.0540
Epoch [13/50] | Batch [300/449] | Loss: 0.0639
Epoch [13/50] | Batch [350/449] | Loss: 0.0879
Epoch [13/50] | Batch [400/449] | Loss: 0.0697
--- Epoch 13 Summary | Train Loss: 0.0749 | Val Loss: 0.2015 ---
Epoch [14/50] | Batch [0/449] | Loss: 0.1373
Epoch [14/50] | Batch [50/449] | Loss: 0.0601
Epoch [14/50] | Batch [100/449] | Loss: 0.0557
Epoch [14/50] | Batch [150/449] | Loss: 0.0646
Epoch [14/50] | Batch [200/449] | Loss: 0.0718
Epoch [14/50] | Batch [250/449] | Loss: 0.0738
Epoch [14/50] | Batch [300/449] | Loss: 0.0622
Epoch [14/50] | Batch [350/449] | Loss: 0.1276
Epoch [14/50] | Batch [400/449] | Loss: 0.0639
--- Epoch 14 Summary | Train Loss: 0.0738 | Val Loss: 0.1928 ---
Epoch [15/50] | Batch [0/449] | Loss: 0.0477
Epoch [15/50] | Batch [50/449] | Loss: 0.0580
Epoch [15/50] | Batch [100/449] | Loss: 0.0608
Epoch [15/50] | Batch [150/449] | Loss: 0.0959
Epoch [15/50] | Batch [200/449] | Loss: 0.0670
Epoch [15/50] | Batch [250/449] | Loss: 0.0817
Epoch [15/50] | Batch [300/449] | Loss: 0.0649
Epoch [15/50] | Batch [350/449] | Loss: 0.0754
Epoch [15/50] | Batch [400/449] | Loss: 0.0808
--- Epoch 15 Summary | Train Loss: 0.0720 | Val Loss: 0.1906 ---
Epoch [16/50] | Batch [0/449] | Loss: 0.0567
Epoch [16/50] | Batch [50/449] | Loss: 0.0542
Epoch [16/50] | Batch [100/449] | Loss: 0.0469
Epoch [16/50] | Batch [150/449] | Loss: 0.0580
Epoch [16/50] | Batch [200/449] | Loss: 0.0523
Epoch [16/50] | Batch [250/449] | Loss: 0.0623
Epoch [16/50] | Batch [300/449] | Loss: 0.0618
Epoch [16/50] | Batch [350/449] | Loss: 0.0473
Epoch [16/50] | Batch [400/449] | Loss: 0.0904
--- Epoch 16 Summary | Train Loss: 0.0599 | Val Loss: 0.2078 ---
Epoch [17/50] | Batch [0/449] | Loss: 0.0626
Epoch [17/50] | Batch [50/449] | Loss: 0.0684
Epoch [17/50] | Batch [100/449] | Loss: 0.0533
Epoch [17/50] | Batch [150/449] | Loss: 0.0724
Epoch [17/50] | Batch [200/449] | Loss: 0.0448
Epoch [17/50] | Batch [250/449] | Loss: 0.0320
Epoch [17/50] | Batch [300/449] | Loss: 0.0614
Epoch [17/50] | Batch [350/449] | Loss: 0.0408
Epoch [17/50] | Batch [400/449] | Loss: 0.0463
--- Epoch 17 Summary | Train Loss: 0.0576 | Val Loss: 0.2059 ---
Epoch [18/50] | Batch [0/449] | Loss: 0.0990
Epoch [18/50] | Batch [50/449] | Loss: 0.0526
Epoch [18/50] | Batch [100/449] | Loss: 0.0512
Epoch [18/50] | Batch [150/449] | Loss: 0.0665
Epoch [18/50] | Batch [200/449] | Loss: 0.0663
Epoch [18/50] | Batch [250/449] | Loss: 0.0554
Epoch [18/50] | Batch [300/449] | Loss: 0.0800
Epoch [18/50] | Batch [350/449] | Loss: 0.0535
Epoch [18/50] | Batch [400/449] | Loss: 0.1056
--- Epoch 18 Summary | Train Loss: 0.0586 | Val Loss: 0.2110 ---
Epoch [19/50] | Batch [0/449] | Loss: 0.0774
Epoch [19/50] | Batch [50/449] | Loss: 0.0526
Epoch [19/50] | Batch [100/449] | Loss: 0.0520
Epoch [19/50] | Batch [150/449] | Loss: 0.0391
Epoch [19/50] | Batch [200/449] | Loss: 0.0532
Epoch [19/50] | Batch [250/449] | Loss: 0.0601
Epoch [19/50] | Batch [300/449] | Loss: 0.0524
Epoch [19/50] | Batch [350/449] | Loss: 0.0372
Epoch [19/50] | Batch [400/449] | Loss: 0.0512
--- Epoch 19 Summary | Train Loss: 0.0542 | Val Loss: 0.2394 ---
Epoch [20/50] | Batch [0/449] | Loss: 0.0500
Epoch [20/50] | Batch [50/449] | Loss: 0.0397
Epoch [20/50] | Batch [100/449] | Loss: 0.0586
Epoch [20/50] | Batch [150/449] | Loss: 0.0441
Epoch [20/50] | Batch [200/449] | Loss: 0.0439
Epoch [20/50] | Batch [250/449] | Loss: 0.0517
Epoch [20/50] | Batch [300/449] | Loss: 0.0625
Epoch [20/50] | Batch [350/449] | Loss: 0.0446
Epoch [20/50] | Batch [400/449] | Loss: 0.0521
--- Epoch 20 Summary | Train Loss: 0.0500 | Val Loss: 0.2138 ---
Epoch [21/50] | Batch [0/449] | Loss: 0.0383
Epoch [21/50] | Batch [50/449] | Loss: 0.0735
Epoch [21/50] | Batch [100/449] | Loss: 0.0428
Epoch [21/50] | Batch [150/449] | Loss: 0.0611
Epoch [21/50] | Batch [200/449] | Loss: 0.0510
Epoch [21/50] | Batch [250/449] | Loss: 0.0509
Epoch [21/50] | Batch [300/449] | Loss: 0.0644
Epoch [21/50] | Batch [350/449] | Loss: 0.0641
Epoch [21/50] | Batch [400/449] | Loss: 0.0484
--- Epoch 21 Summary | Train Loss: 0.0455 | Val Loss: 0.2107 ---
Epoch [22/50] | Batch [0/449] | Loss: 0.0557
Epoch [22/50] | Batch [50/449] | Loss: 0.0401
Epoch [22/50] | Batch [100/449] | Loss: 0.0375
Epoch [22/50] | Batch [150/449] | Loss: 0.0453
Epoch [22/50] | Batch [200/449] | Loss: 0.0441
Epoch [22/50] | Batch [250/449] | Loss: 0.0410
Epoch [22/50] | Batch [300/449] | Loss: 0.0488
Epoch [22/50] | Batch [350/449] | Loss: 0.0320
Epoch [22/50] | Batch [400/449] | Loss: 0.0488
--- Epoch 22 Summary | Train Loss: 0.0439 | Val Loss: 0.2488 ---
Epoch [23/50] | Batch [0/449] | Loss: 0.0439
Epoch [23/50] | Batch [50/449] | Loss: 0.0767
Epoch [23/50] | Batch [100/449] | Loss: 0.0515
Epoch [23/50] | Batch [150/449] | Loss: 0.0668
Epoch [23/50] | Batch [200/449] | Loss: 0.0354
Epoch [23/50] | Batch [250/449] | Loss: 0.0575
Epoch [23/50] | Batch [300/449] | Loss: 0.0575
Epoch [23/50] | Batch [350/449] | Loss: 0.0635
Epoch [23/50] | Batch [400/449] | Loss: 0.1737
--- Epoch 23 Summary | Train Loss: 0.0550 | Val Loss: 0.2073 ---
Epoch [24/50] | Batch [0/449] | Loss: 0.0517
Epoch [24/50] | Batch [50/449] | Loss: 0.0751
Epoch [24/50] | Batch [100/449] | Loss: 0.0579
Epoch [24/50] | Batch [150/449] | Loss: 0.0387
Epoch [24/50] | Batch [200/449] | Loss: 0.0514
Epoch [24/50] | Batch [250/449] | Loss: 0.0494
Epoch [24/50] | Batch [300/449] | Loss: 0.0599
Epoch [24/50] | Batch [350/449] | Loss: 0.0449
Epoch [24/50] | Batch [400/449] | Loss: 0.0445
--- Epoch 24 Summary | Train Loss: 0.0530 | Val Loss: 0.2125 ---
Epoch [25/50] | Batch [0/449] | Loss: 0.0447
Epoch [25/50] | Batch [50/449] | Loss: 0.0461
Epoch [25/50] | Batch [100/449] | Loss: 0.0377
Epoch [25/50] | Batch [150/449] | Loss: 0.0396
Epoch [25/50] | Batch [200/449] | Loss: 0.0359
Epoch [25/50] | Batch [250/449] | Loss: 0.0550
Epoch [25/50] | Batch [300/449] | Loss: 0.0553
Epoch [25/50] | Batch [350/449] | Loss: 0.0412
Epoch [25/50] | Batch [400/449] | Loss: 0.0544
--- Epoch 25 Summary | Train Loss: 0.0453 | Val Loss: 0.2255 ---
Epoch [26/50] | Batch [0/449] | Loss: 0.0312
Epoch [26/50] | Batch [50/449] | Loss: 0.0380
Epoch [26/50] | Batch [100/449] | Loss: 0.0280
Epoch [26/50] | Batch [150/449] | Loss: 0.0486
Epoch [26/50] | Batch [200/449] | Loss: 0.0373
Epoch [26/50] | Batch [250/449] | Loss: 0.0468
Epoch [26/50] | Batch [300/449] | Loss: 0.0300
Epoch [26/50] | Batch [350/449] | Loss: 0.0422
Epoch [26/50] | Batch [400/449] | Loss: 0.0361





--- Epoch 26 Summary | Train Loss: 0.0391 | Val Loss: 0.2421 ---
Epoch [27/50] | Batch [0/449] | Loss: 0.0339
Epoch [27/50] | Batch [50/449] | Loss: 0.0315
Epoch [27/50] | Batch [100/449] | Loss: 0.0365
Epoch [27/50] | Batch [150/449] | Loss: 0.0301
Epoch [27/50] | Batch [200/449] | Loss: 0.0423
Epoch [27/50] | Batch [250/449] | Loss: 0.0347
Epoch [27/50] | Batch [300/449] | Loss: 0.0355
Epoch [27/50] | Batch [350/449] | Loss: 0.0387
Epoch [27/50] | Batch [400/449] | Loss: 0.0419

--- Epoch 27 Summary | Train Loss: 0.0365 | Val Loss: 0.2536 ---
Epoch [28/50] | Batch [0/449] | Loss: 0.0460
Epoch [28/50] | Batch [50/449] | Loss: 0.0400
Epoch [28/50] | Batch [100/449] | Loss: 0.0324
Epoch [28/50] | Batch [150/449] | Loss: 0.0387
Epoch [28/50] | Batch [200/449] | Loss: 0.0349
Epoch [28/50] | Batch [250/449] | Loss: 0.0376
Epoch [28/50] | Batch [300/449] | Loss: 0.0380
Epoch [28/50] | Batch [350/449] | Loss: 0.0411
Epoch [28/50] | Batch [400/449] | Loss: 0.0356
--- Epoch 28 Summary | Train Loss: 0.0344 | Val Loss: 0.2499 ---
Epoch [29/50] | Batch [0/449] | Loss: 0.0332
Epoch [29/50] | Batch [50/449] | Loss: 0.0278
Epoch [29/50] | Batch [100/449] | Loss: 0.0422
Epoch [29/50] | Batch [150/449] | Loss: 0.0366
Epoch [29/50] | Batch [200/449] | Loss: 0.0393
Epoch [29/50] | Batch [250/449] | Loss: 0.0275
Epoch [29/50] | Batch [300/449] | Loss: 0.0309
Epoch [29/50] | Batch [350/449] | Loss: 0.0402
Epoch [29/50] | Batch [400/449] | Loss: 0.0279
--- Epoch 29 Summary | Train Loss: 0.0337 | Val Loss: 0.2475 ---
Epoch [30/50] | Batch [0/449] | Loss: 0.0358
Epoch [30/50] | Batch [50/449] | Loss: 0.0329
Epoch [30/50] | Batch [100/449] | Loss: 0.0488
Epoch [30/50] | Batch [150/449] | Loss: 0.0295
Epoch [30/50] | Batch [200/449] | Loss: 0.0395
Epoch [30/50] | Batch [250/449] | Loss: 0.0417
Epoch [30/50] | Batch [300/449] | Loss: 0.0347
Epoch [30/50] | Batch [350/449] | Loss: 0.0487
Epoch [30/50] | Batch [400/449] | Loss: 0.0475
--- Epoch 30 Summary | Train Loss: 0.0389 | Val Loss: 0.2522 ---
Epoch [31/50] | Batch [0/449] | Loss: 0.0563
Epoch [31/50] | Batch [50/449] | Loss: 0.0439
Epoch [31/50] | Batch [100/449] | Loss: 0.0319
Epoch [31/50] | Batch [150/449] | Loss: 0.0276
Epoch [31/50] | Batch [200/449] | Loss: 0.1112
Epoch [31/50] | Batch [250/449] | Loss: 0.0850
Epoch [31/50] | Batch [300/449] | Loss: 0.0339
Epoch [31/50] | Batch [350/449] | Loss: 0.0548
Epoch [31/50] | Batch [400/449] | Loss: 0.0363
--- Epoch 31 Summary | Train Loss: 0.0546 | Val Loss: 0.2335 ---
Epoch [32/50] | Batch [0/449] | Loss: 0.0562
Epoch [32/50] | Batch [50/449] | Loss: 0.0424
Epoch [32/50] | Batch [100/449] | Loss: 0.0400
Epoch [32/50] | Batch [150/449] | Loss: 0.0488
Epoch [32/50] | Batch [200/449] | Loss: 0.0352
Epoch [32/50] | Batch [250/449] | Loss: 0.0516
Epoch [32/50] | Batch [300/449] | Loss: 0.0458
Epoch [32/50] | Batch [350/449] | Loss: 0.0268
Epoch [32/50] | Batch [400/449] | Loss: 0.0373
--- Epoch 32 Summary | Train Loss: 0.0366 | Val Loss: 0.2441 ---
Epoch [33/50] | Batch [0/449] | Loss: 0.0310
Epoch [33/50] | Batch [50/449] | Loss: 0.0329
Epoch [33/50] | Batch [100/449] | Loss: 0.0225
Epoch [33/50] | Batch [150/449] | Loss: 0.0385
Epoch [33/50] | Batch [200/449] | Loss: 0.0240
Epoch [33/50] | Batch [250/449] | Loss: 0.0287
Epoch [33/50] | Batch [300/449] | Loss: 0.0507
Epoch [33/50] | Batch [350/449] | Loss: 0.0342
Epoch [33/50] | Batch [400/449] | Loss: 0.0280
--- Epoch 33 Summary | Train Loss: 0.0324 | Val Loss: 0.2385 ---
Epoch [34/50] | Batch [0/449] | Loss: 0.0290
Epoch [34/50] | Batch [50/449] | Loss: 0.0213
Epoch [34/50] | Batch [100/449] | Loss: 0.0206
Epoch [34/50] | Batch [150/449] | Loss: 0.0296
Epoch [34/50] | Batch [200/449] | Loss: 0.0276
Epoch [34/50] | Batch [250/449] | Loss: 0.0274
Epoch [34/50] | Batch [300/449] | Loss: 0.0342
Epoch [34/50] | Batch [350/449] | Loss: 0.0344
Epoch [34/50] | Batch [400/449] | Loss: 0.0319
--- Epoch 34 Summary | Train Loss: 0.0301 | Val Loss: 0.2592 ---
Epoch [35/50] | Batch [0/449] | Loss: 0.0289
Epoch [35/50] | Batch [50/449] | Loss: 0.0230
Epoch [35/50] | Batch [100/449] | Loss: 0.0302
Epoch [35/50] | Batch [150/449] | Loss: 0.0253
Epoch [35/50] | Batch [200/449] | Loss: 0.0258
Epoch [35/50] | Batch [250/449] | Loss: 0.0391
Epoch [35/50] | Batch [300/449] | Loss: 0.0267
Epoch [35/50] | Batch [350/449] | Loss: 0.0186
Epoch [35/50] | Batch [400/449] | Loss: 0.0319
--- Epoch 35 Summary | Train Loss: 0.0288 | Val Loss: 0.2611 ---
Epoch [36/50] | Batch [0/449] | Loss: 0.0255
Epoch [36/50] | Batch [50/449] | Loss: 0.0234
Epoch [36/50] | Batch [100/449] | Loss: 0.0335
Epoch [36/50] | Batch [150/449] | Loss: 0.0301
Epoch [36/50] | Batch [200/449] | Loss: 0.0341
Epoch [36/50] | Batch [250/449] | Loss: 0.0233
Epoch [36/50] | Batch [300/449] | Loss: 0.0229
Epoch [36/50] | Batch [350/449] | Loss: 0.0288
Epoch [36/50] | Batch [400/449] | Loss: 0.0265
--- Epoch 36 Summary | Train Loss: 0.0290 | Val Loss: 0.2732 ---
Epoch [37/50] | Batch [0/449] | Loss: 0.0242
Epoch [37/50] | Batch [50/449] | Loss: 0.0294
Epoch [37/50] | Batch [100/449] | Loss: 0.0232
Epoch [37/50] | Batch [150/449] | Loss: 0.0265
Epoch [37/50] | Batch [200/449] | Loss: 0.0334
Epoch [37/50] | Batch [250/449] | Loss: 0.0176
Epoch [37/50] | Batch [300/449] | Loss: 0.0215
Epoch [37/50] | Batch [350/449] | Loss: 0.0652
Epoch [37/50] | Batch [400/449] | Loss: 0.0796
--- Epoch 37 Summary | Train Loss: 0.0413 | Val Loss: 0.2217 ---
Epoch [38/50] | Batch [0/449] | Loss: 0.0885
Epoch [38/50] | Batch [50/449] | Loss: 0.0300
Epoch [38/50] | Batch [100/449] | Loss: 0.0362
Epoch [38/50] | Batch [150/449] | Loss: 0.0331
Epoch [38/50] | Batch [200/449] | Loss: 0.0679
Epoch [38/50] | Batch [250/449] | Loss: 0.0452
Epoch [38/50] | Batch [300/449] | Loss: 0.0312
Epoch [38/50] | Batch [350/449] | Loss: 0.0279
Epoch [38/50] | Batch [400/449] | Loss: 0.0301
--- Epoch 38 Summary | Train Loss: 0.0454 | Val Loss: 0.2520 ---
Epoch [39/50] | Batch [0/449] | Loss: 0.0288
Epoch [39/50] | Batch [50/449] | Loss: 0.0295
Epoch [39/50] | Batch [100/449] | Loss: 0.0336
Epoch [39/50] | Batch [150/449] | Loss: 0.0229
Epoch [39/50] | Batch [200/449] | Loss: 0.0278
Epoch [39/50] | Batch [250/449] | Loss: 0.0271
Epoch [39/50] | Batch [300/449] | Loss: 0.0264
Epoch [39/50] | Batch [350/449] | Loss: 0.0307
Epoch [39/50] | Batch [400/449] | Loss: 0.0293
--- Epoch 39 Summary | Train Loss: 0.0323 | Val Loss: 0.2445 ---
Epoch [40/50] | Batch [0/449] | Loss: 0.0303
Epoch [40/50] | Batch [50/449] | Loss: 0.0361
Epoch [40/50] | Batch [100/449] | Loss: 0.0230
Epoch [40/50] | Batch [150/449] | Loss: 0.0249
Epoch [40/50] | Batch [200/449] | Loss: 0.0201
Epoch [40/50] | Batch [250/449] | Loss: 0.0271
Epoch [40/50] | Batch [300/449] | Loss: 0.0383
Epoch [40/50] | Batch [350/449] | Loss: 0.0321
Epoch [40/50] | Batch [400/449] | Loss: 0.0291
--- Epoch 40 Summary | Train Loss: 0.0286 | Val Loss: 0.2590 ---
Epoch [41/50] | Batch [0/449] | Loss: 0.0265
Epoch [41/50] | Batch [50/449] | Loss: 0.0256
Epoch [41/50] | Batch [100/449] | Loss: 0.0347
Epoch [41/50] | Batch [150/449] | Loss: 0.0236
Epoch [41/50] | Batch [200/449] | Loss: 0.0177
Epoch [41/50] | Batch [250/449] | Loss: 0.0289
Epoch [41/50] | Batch [300/449] | Loss: 0.0271
Epoch [41/50] | Batch [350/449] | Loss: 0.0247
Epoch [41/50] | Batch [400/449] | Loss: 0.0545
--- Epoch 41 Summary | Train Loss: 0.0267 | Val Loss: 0.2648 ---
Epoch [42/50] | Batch [0/449] | Loss: 0.0298
Epoch [42/50] | Batch [50/449] | Loss: 0.0265
Epoch [42/50] | Batch [100/449] | Loss: 0.0249
Epoch [42/50] | Batch [150/449] | Loss: 0.0218
Epoch [42/50] | Batch [200/449] | Loss: 0.0335
Epoch [42/50] | Batch [250/449] | Loss: 0.0243
Epoch [42/50] | Batch [300/449] | Loss: 0.0240
Epoch [42/50] | Batch [350/449] | Loss: 0.0243
Epoch [42/50] | Batch [400/449] | Loss: 0.0220
--- Epoch 42 Summary | Train Loss: 0.0253 | Val Loss: 0.2875 ---
Epoch [43/50] | Batch [0/449] | Loss: 0.0199
Epoch [43/50] | Batch [50/449] | Loss: 0.0286
Epoch [43/50] | Batch [100/449] | Loss: 0.0199
Epoch [43/50] | Batch [150/449] | Loss: 0.0233
Epoch [43/50] | Batch [200/449] | Loss: 0.0248
Epoch [43/50] | Batch [250/449] | Loss: 0.0197
Epoch [43/50] | Batch [300/449] | Loss: 0.0257
Epoch [43/50] | Batch [350/449] | Loss: 0.0261
Epoch [43/50] | Batch [400/449] | Loss: 0.0195
--- Epoch 43 Summary | Train Loss: 0.0248 | Val Loss: 0.2661 ---
Epoch [44/50] | Batch [0/449] | Loss: 0.0246
Epoch [44/50] | Batch [50/449] | Loss: 0.0270
Epoch [44/50] | Batch [100/449] | Loss: 0.0295
Epoch [44/50] | Batch [150/449] | Loss: 0.0250
Epoch [44/50] | Batch [200/449] | Loss: 0.0242
Epoch [44/50] | Batch [250/449] | Loss: 0.0281
Epoch [44/50] | Batch [300/449] | Loss: 0.0242
Epoch [44/50] | Batch [350/449] | Loss: 0.0304
Epoch [44/50] | Batch [400/449] | Loss: 0.0198
--- Epoch 44 Summary | Train Loss: 0.0245 | Val Loss: 0.2870 ---
Epoch [45/50] | Batch [0/449] | Loss: 0.0218
Epoch [45/50] | Batch [50/449] | Loss: 0.0252
Epoch [45/50] | Batch [100/449] | Loss: 0.0191
Epoch [45/50] | Batch [150/449] | Loss: 0.0215
Epoch [45/50] | Batch [200/449] | Loss: 0.0236
Epoch [45/50] | Batch [250/449] | Loss: 0.1527
Epoch [45/50] | Batch [300/449] | Loss: 0.0365
Epoch [45/50] | Batch [350/449] | Loss: 0.0526
Epoch [45/50] | Batch [400/449] | Loss: 0.0612
--- Epoch 45 Summary | Train Loss: 0.0466 | Val Loss: 0.2179 ---
Epoch [46/50] | Batch [0/449] | Loss: 0.0363
Epoch [46/50] | Batch [50/449] | Loss: 0.0437
Epoch [46/50] | Batch [100/449] | Loss: 0.0319
Epoch [46/50] | Batch [150/449] | Loss: 0.0469
Epoch [46/50] | Batch [200/449] | Loss: 0.0400
Epoch [46/50] | Batch [250/449] | Loss: 0.0321
Epoch [46/50] | Batch [300/449] | Loss: 0.0651
Epoch [46/50] | Batch [350/449] | Loss: 0.0369
Epoch [46/50] | Batch [400/449] | Loss: 0.0340
--- Epoch 46 Summary | Train Loss: 0.0374 | Val Loss: 0.2613 ---
Epoch [47/50] | Batch [0/449] | Loss: 0.0366
Epoch [47/50] | Batch [50/449] | Loss: 0.0212
Epoch [47/50] | Batch [100/449] | Loss: 0.0371
Epoch [47/50] | Batch [150/449] | Loss: 0.0318
Epoch [47/50] | Batch [200/449] | Loss: 0.0395
Epoch [47/50] | Batch [250/449] | Loss: 0.0266
Epoch [47/50] | Batch [300/449] | Loss: 0.0265
Epoch [47/50] | Batch [350/449] | Loss: 0.0408
Epoch [47/50] | Batch [400/449] | Loss: 0.0256
--- Epoch 47 Summary | Train Loss: 0.0304 | Val Loss: 0.2551 ---
Epoch [48/50] | Batch [0/449] | Loss: 0.0281
Epoch [48/50] | Batch [50/449] | Loss: 0.0420
Epoch [48/50] | Batch [100/449] | Loss: 0.0292
Epoch [48/50] | Batch [150/449] | Loss: 0.0310
Epoch [48/50] | Batch [200/449] | Loss: 0.0409
Epoch [48/50] | Batch [250/449] | Loss: 0.0372
Epoch [48/50] | Batch [300/449] | Loss: 0.0303
Epoch [48/50] | Batch [350/449] | Loss: 0.0317
Epoch [48/50] | Batch [400/449] | Loss: 0.0267
--- Epoch 48 Summary | Train Loss: 0.0284 | Val Loss: 0.2586 ---
Epoch [49/50] | Batch [0/449] | Loss: 0.0312
Epoch [49/50] | Batch [50/449] | Loss: 0.0282
Epoch [49/50] | Batch [100/449] | Loss: 0.0193
Epoch [49/50] | Batch [150/449] | Loss: 0.0187
Epoch [49/50] | Batch [200/449] | Loss: 0.0162
Epoch [49/50] | Batch [250/449] | Loss: 0.0278
Epoch [49/50] | Batch [300/449] | Loss: 0.0264
Epoch [49/50] | Batch [350/449] | Loss: 0.0197
Epoch [49/50] | Batch [400/449] | Loss: 0.0198
--- Epoch 49 Summary | Train Loss: 0.0240 | Val Loss: 0.2845 ---
Epoch [50/50] | Batch [0/449] | Loss: 0.0250
Epoch [50/50] | Batch [50/449] | Loss: 0.0185
Epoch [50/50] | Batch [100/449] | Loss: 0.0213
Epoch [50/50] | Batch [150/449] | Loss: 0.0238
Epoch [50/50] | Batch [200/449] | Loss: 0.0197
Epoch [50/50] | Batch [250/449] | Loss: 0.0207
Epoch [50/50] | Batch [300/449] | Loss: 0.0260
Epoch [50/50] | Batch [350/449] | Loss: 0.0217
Epoch [50/50] | Batch [400/449] | Loss: 0.0201
--- Epoch 50 Summary | Train Loss: 0.0224 | Val Loss: 0.2873 ---
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ ls
 TEST         'dl model.ipynb'                     dl_env     'new attempt.ipynb'   train.py
 USOD10k      'dl project.ipynb'                   ftest.py    stest.py             ttest.py
 __pycache__  'dl project.ipynb:Zone.Identifier'   model.pth   test.py
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ ls
 TEST         'dl model.ipynb'                     dl_env     'new attempt.ipynb'   train.py
 USOD10k      'dl project.ipynb'                   ftest.py    stest.py             ttest.py
 __pycache__  'dl project.ipynb:Zone.Identifier'   model.pth   test.py
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ python3 test.py 
Model loaded successfully
IoU: 0.3066
Clipping input data to the valid range for imshow with RGB data ([0..1] for floats or [0..255] for integers). Got range [-1.7754089..2.5005665].
/home/DL Project/test.py:75: UserWarning: FigureCanvasAgg is non-interactive, and thus cannot be shown
  plt.show()
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$  source "/home/DL Project/dl_env/bin/activate"
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ $ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ 
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ ls
 TEST         'dl model.ipynb'                     dl_env     'new attempt.ipynb'   train.py
 USOD10k      'dl project.ipynb'                   ftest.py    stest.py             ttest.py
 __pycache__  'dl project.ipynb:Zone.Identifier'   model.pth   test.py
(dl_env) admin2@DESKTOP-I8RRJJK:/home/DL Project$ ls
 TEST         'dl model.ipynb'                     dl_env     'new attempt.ipynb'   train.py
 USOD10k      'dl project.ipynb'                   ftest.py    stest.py             ttest.