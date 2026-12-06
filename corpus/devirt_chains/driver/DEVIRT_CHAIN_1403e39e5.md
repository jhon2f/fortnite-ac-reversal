# Devirtualized pseudocode — chain driver_1403e39e5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e39e5` |
| seed | `0x463860b90b53fdc1` |
| insns_emulated | `4000` |
| expected_insns | `1187` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x103c1ae4313bdfa7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1120 |
| raw mem_writes | 6717 |
| stmts after lifting | 7836 |
| constant-only writes before fold | 6980 |
| constant-only writes after fold  | 6980 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 6360 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x103c1ae4313bca29
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x103c1ae4313bdfa9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3842)
    t2 = zext<?>(v3907)
    t3 = zext<?>(v3915)
    t4 = zext<?>(v3923)
    t5 = zext<?>(v3955)
    t6 = zext<?>(v3965)
    t7 = zext<?>(v4026)
    t8 = zext<?>(v4050)
    t9 = zext<?>(v4058)
   t10 = zext<?>(v4066)
   t11 = zext<?>(v4083)
   t12 = concat(extract<63:8>(v3966), 0x0)
   t13 = concat(extract<63:8>(v3908), 0x1)
   t14 = concat(extract<63:8>(v4084), extract<7:0>(v4083))
   t15 = zext<?>(v4221)
   t16 = zext<?>(v4224)
   t17 = zext<?>(v4232)
   t18 = zext<?>(v4240)
   t19 = (v5152 - v5120)
   t20 = (v5606 ^ v5602)
   t21 = (v5608 * v5602)
   t22 = (v5619 >> 0x3c)
   t23 = (v5628 >> 0x20)
   t24 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t25 = (v5646 ^ v5644)
   t26 = (v5648 * v5644)
   t27 = (v5659 >> 0x3c)
   t28 = (v5668 >> 0x20)
   t29 = (v5670 >> (zext<64>(extract<7:0>(v5661)) & 0x3f))
   t30 = (v5637 ^ v5615)
   t31 = (v5684 * v5602)
   t32 = (v5677 ^ v5655)
   t33 = (v5695 * v5644)
   t34 = (v5691 ^ v5702)
   t35 = (v5713 + v5706)
   t36 = (v5725 ^ v5723)
   t37 = (v5727 * v5723)
   t38 = (v5738 >> 0x3c)
   t39 = (v5747 >> 0x20)
   t40 = (v5749 >> (zext<64>(extract<7:0>(v5740)) & 0x3f))
   t41 = (v5756 ^ v5734)
   t42 = (v5763 * v5723)
   t43 = (v5770 ^ v5702)
   t44 = (v5781 ^ v5774)
   t45 = (v5792 ^ v5790)
   t46 = (v5794 * v5790)
   t47 = (v5805 >> 0x3c)
   t48 = (v5814 >> 0x20)
   t49 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
   t50 = (v5823 ^ v5801)
   t51 = (v5830 * v5790)
   t52 = (v5837 ^ v5702)
   t53 = (v5848 ^ v5841)
   t54 = (v5850 | v5783)
   t55 = concat(0x0, ((v5869 == 1) ? 0x1 : 0x0))
   t56 = (v5875 ^ v5873)
   t57 = (v5877 * v5873)
   t58 = (v5888 >> 0x3c)
   t59 = (v5897 >> 0x20)
   t60 = (v5899 >> (zext<64>(extract<7:0>(v5890)) & 0x3f))
   t61 = (v5906 ^ v5884)
   t62 = (v5913 * v5873)
   t63 = (v5920 ^ v5702)
   t64 = concat(0x0, ((v5946 == 1) ? 0x1 : 0x0))
   t65 = (v5954 ^ v5952)
   t66 = (v5956 * v5952)
   t67 = (v5967 >> 0x3c)
   t68 = (v5976 >> 0x20)
   t69 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
   t70 = zext<?>(v6005)
   t71 = (v5985 ^ v5963)
   t72 = (v6024 * v5952)
   t73 = (v6037 ^ v6035)
   t74 = (v6039 * v6035)
   t75 = (v6050 >> 0x3c)
   t76 = (v6059 >> 0x20)
   t77 = (v6061 >> (zext<64>(extract<7:0>(v6052)) & 0x3f))
   t78 = (v6068 ^ v6046)
   t79 = (v6075 * v6035)
   t80 = (v6082 ^ v6031)
   t81 = (v6095 ^ v6093)
   t82 = (v6097 * v6093)
   t83 = (v6108 >> 0x3c)
   t84 = (v6117 >> 0x20)
   t85 = (v6119 >> (zext<64>(extract<7:0>(v6110)) & 0x3f))
   t86 = (v6133 ^ v6086)
   t87 = (v6126 ^ v6104)
   t88 = (v6142 * v6093)
   t89 = (v6149 ^ v6031)
   t90 = (v6160 ^ v6153)
   t91 = (v6162 | v6135)
   t92 = (v6178 ^ v6176)
   t93 = (v6180 * v6176)
   t94 = (v6191 >> 0x3c)
   t95 = (v6200 >> 0x20)
   t96 = (v6202 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
   t97 = (v6209 ^ v6187)
   t98 = (v6216 * v6176)
   t99 = (v6223 ^ v6031)
  t100 = (v6234 ^ v6227)
  t101 = (v5715 * v6006)
  t102 = (v6236 | v6169)
  t103 = concat(0x0, ((v6252 == 0) ? 0x1 : 0x0))
  t104 = (v6367 - v6243)
  t105 = (v6389 - v6381)
  t106 = (v6399 + v6391)
  t107 = (v6411 ^ v6409)
  t108 = (v6413 * v6409)
  t109 = (v6424 >> 0x3c)
  t110 = (v6433 >> 0x20)
  t111 = (v6435 >> (zext<64>(extract<7:0>(v6426)) & 0x3f))
  t112 = (v6442 ^ v6420)
  t113 = (v6461 * v6409)
  t114 = (v6474 ^ v6472)
  t115 = (v6476 * v6472)
  t116 = (v6487 >> 0x3c)
  t117 = (v6496 >> 0x20)
  t118 = (v6498 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
  t119 = (v6505 ^ v6483)
  t120 = (v6512 * v6472)
  t121 = (v6468 ^ v6519)
  t122 = (v6532 ^ v6530)
  t123 = (v6534 * v6530)
  t124 = (v6545 >> 0x3c)
  t125 = (v6554 >> 0x20)
  t126 = (v6556 >> (zext<64>(extract<7:0>(v6547)) & 0x3f))
  t127 = (v6570 ^ v6523)
  t128 = (v6563 ^ v6541)
  t129 = (v6579 * v6530)
  t130 = (v6586 ^ v6519)
  t131 = (v6597 ^ v6590)
  t132 = (v6630 - v6453)
  t133 = (v6599 | v6572)
  t134 = concat(extract<63:8>(v6646), ((v6651 == 1) ? 0x1 : 0x0))
  t135 = concat(extract<63:8>(v6646), 0x0)
  t136 = (v6664 ^ v6662)
  t137 = (v6666 * v6662)
  t138 = (v6677 >> 0x3c)
  t139 = (v6686 >> 0x20)
  t140 = (v6688 >> (zext<64>(extract<7:0>(v6679)) & 0x3f))
  t141 = (v6695 ^ v6673)
  t142 = (v6702 * v6662)
  t143 = (v6709 ^ v6519)
  t144 = concat(0x0, ((v6728 == 1) ? 0x1 : 0x0))
  t145 = (v6758 ^ v6756)
  t146 = (v6760 * v6756)
  t147 = (v6771 >> 0x3c)
  t148 = (v6780 >> 0x20)
  t149 = (v6782 >> (zext<64>(extract<7:0>(v6773)) & 0x3f))
  t150 = (v6789 ^ v6767)
  t151 = (v6796 * v6756)
  t152 = (v6803 ^ v6519)
  t153 = (v6814 - v6453)
  t154 = (v6845 + v6824)
  t155 = (v7152 - v7144)
  t156 = (v7543 - v6453)
  t157 = (v7577 + v7569)
  t158 = (v7144 + v2792)
  t159 = zext<?>(v7622)
  t160 = zext<?>(v7636)
  t161 = zext<?>(v7645)
  t162 = zext<?>(v7658)
  t163 = (v7671 * v7659)
  t164 = (v7918 + v7910)
  t165 = (v8006 + v7663)
  t166 = (v8008 + 0xe12a4)
  t167 = (v8031 * v8039)
  t168 = (v8006 + v8041)
  t169 = (v8093 + v8085)
  t170 = (v8039 * v8148)
  t171 = (v8148 + v8154)
  t172 = (v8182 + v8174)
  t173 = (v8215 + v8207)
  t174 = (v8248 + v8240)
  t175 = -(v8477)
  t176 = (v8674 - v8262)
  t177 = (v8684 + v8676)
  t178 = (v8700 + v8694)
  t179 = (v8727 - v8729)
  t180 = (v8739 + v8731)
  t181 = (v8755 + v8749)
  t182 = (v8150 + v3062)
  t183 = (v8883 + v8875)
  t184 = (v8885 + v8578)
  t185 = extract<63:56>(v2048)
  t186 = extract<55:48>(v2048)
  t187 = extract<47:40>(v2048)
  t188 = extract<39:32>(v2048)
  t189 = extract<31:24>(v2048)
  t190 = extract<23:16>(v2048)
  t191 = extract<15:8>(v2048)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2057)
  t242 = extract<55:48>(v2057)
  t243 = extract<47:40>(v2057)
  t244 = extract<39:32>(v2057)
  t245 = extract<31:24>(v2057)
  t246 = extract<23:16>(v2057)
  t247 = extract<15:8>(v2057)
  t248 = extract<63:56>(v2403)
  t249 = extract<55:48>(v2403)
  t250 = extract<47:40>(v2403)
  t251 = extract<39:32>(v2403)
  t252 = extract<31:24>(v2403)
  t253 = extract<23:16>(v2403)
  t254 = extract<15:8>(v2403)
  t255 = extract<63:56>(v2059)
  t256 = extract<55:48>(v2059)
  t257 = extract<47:40>(v2059)
  t258 = extract<39:32>(v2059)
  t259 = extract<31:24>(v2059)
  t260 = extract<23:16>(v2059)
  t261 = extract<15:8>(v2059)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = extract<63:56>(v2983)
  t270 = extract<55:48>(v2983)
  t271 = extract<47:40>(v2983)
  t272 = extract<39:32>(v2983)
  t273 = extract<31:24>(v2983)
  t274 = extract<23:16>(v2983)
  t275 = extract<15:8>(v2983)
  t276 = extract<63:56>(v3036)
  t277 = extract<55:48>(v3036)
  t278 = extract<47:40>(v3036)
  t279 = extract<39:32>(v3036)
  t280 = extract<31:24>(v3036)
  t281 = extract<23:16>(v3036)
  t282 = extract<15:8>(v3036)
  t283 = extract<63:56>(v3049)
  t284 = extract<55:48>(v3049)
  t285 = extract<47:40>(v3049)
  t286 = extract<39:32>(v3049)
  t287 = extract<31:24>(v3049)
  t288 = extract<23:16>(v3049)
  t289 = extract<15:8>(v3049)
  t290 = extract<63:56>(v3088)
  t291 = extract<55:48>(v3088)
  t292 = extract<47:40>(v3088)
  t293 = extract<39:32>(v3088)
  t294 = extract<31:24>(v3088)
  t295 = extract<23:16>(v3088)
  t296 = extract<15:8>(v3088)
  t297 = extract<63:56>(v3101)
  t298 = extract<55:48>(v3101)
  t299 = extract<47:40>(v3101)
  t300 = extract<39:32>(v3101)
  t301 = extract<31:24>(v3101)
  t302 = extract<23:16>(v3101)
  t303 = extract<15:8>(v3101)
  t304 = extract<63:56>(v3114)
  t305 = extract<55:48>(v3114)
  t306 = extract<47:40>(v3114)
  t307 = extract<39:32>(v3114)
  t308 = extract<31:24>(v3114)
  t309 = extract<23:16>(v3114)
  t310 = extract<15:8>(v3114)
  t311 = (extract<31:0>(v2983) * 0xe87f1127)
  t312 = (v3842 & 0x3fff)
  t313 = extract<63:56>(v3843)
  t314 = extract<55:48>(v3843)
  t315 = extract<47:40>(v3843)
  t316 = extract<39:32>(v3843)
  t317 = extract<31:24>(v3842)
  t318 = extract<23:16>(v3842)
  t319 = extract<15:8>(v3842)
  t320 = (v3842 >> 0xe)
  t321 = (v3955 & 0x3fff)
  t322 = (0x3fff & v3955)
  t323 = (v3955 << 0xe)
  t324 = (v4058 | v3923)
  t325 = (v3842 >> 0x1c)
  t326 = extract<7:0>(v4083)
  t327 = zext<?>(v4220)
  t328 = (v4221 << 0x1c)
  t329 = (v4066 & 0xfffffff)
  t330 = (v4232 | v4224)
  t331 = extract<31:24>(v4240)
  t332 = extract<23:16>(v4240)
  t333 = extract<15:8>(v4240)
  t334 = (v5924 - v5931)
  t335 = (extract<31:0>(v5950) & extract<31:0>(v5871))
  t336 = extract<63:56>(v6006)
  t337 = extract<55:48>(v6006)
  t338 = extract<47:40>(v6006)
  t339 = extract<39:32>(v6006)
  t340 = extract<31:24>(v6005)
  t341 = extract<23:16>(v6005)
  t342 = extract<15:8>(v6005)
  t343 = (v6713 - v6720)
  t344 = (0x61f4bc13 * v3842)
  t345 = (v7622 + 0xc1493d0e)
  t346 = (v7636 + 0x1982e98f)
  t347 = extract<63:56>(v8010)
  t348 = extract<55:48>(v8010)
  t349 = extract<47:40>(v8010)
  t350 = extract<39:32>(v8010)
  t351 = extract<31:24>(v8010)
  t352 = extract<23:16>(v8010)
  t353 = extract<15:8>(v8010)
  t354 = extract<63:56>(v8578)
  t355 = extract<55:48>(v8578)
  t356 = extract<47:40>(v8578)
  t357 = extract<39:32>(v8578)
  t358 = extract<31:24>(v8578)
  t359 = extract<23:16>(v8578)
  t360 = extract<15:8>(v8578)
  t361 = extract<63:56>(v8655)
  t362 = extract<55:48>(v8655)
  t363 = extract<47:40>(v8655)
  t364 = extract<39:32>(v8655)
  t365 = extract<31:24>(v8655)
  t366 = extract<23:16>(v8655)
  t367 = extract<15:8>(v8655)
  t368 = extract<63:56>(v8708)
  t369 = extract<55:48>(v8708)
  t370 = extract<47:40>(v8708)
  t371 = extract<39:32>(v8708)
  t372 = extract<31:24>(v8708)
  t373 = extract<23:16>(v8708)
  t374 = extract<15:8>(v8708)
  t375 = extract<63:56>(v8763)
  t376 = extract<55:48>(v8763)
  t377 = extract<47:40>(v8763)
  t378 = extract<39:32>(v8763)
  t379 = extract<31:24>(v8763)
  t380 = extract<23:16>(v8763)
  t381 = extract<15:8>(v8763)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401de333: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408f7e86: mov rbp, rsp
    rbp = v2770;

    // 0x1408f7e90: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1408f7e9b: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1408f7edf: mov r8, rdx
    r8 = v2874;

    // 0x1408f7ee6: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1408f7f36: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1408f7f48: imul rdi, rbx
    rdi = v2975;

    // 0x1408f7f59: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1408f7f62: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1408f7f71: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1408f7f80: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1408f7f8c: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1408f7f9b: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1408f7faa: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1408f7fef: mov r14, r11
    r14 = v3129;

    // 0x1408f7ffc: mov r8, r10
    r8 = v3144;

    // 0x1408f8020: or rcx, r14
    rcx = v3238;

    // 0x1408f802a: mov r14, r10
    r14 = v3144;

    // 0x1408f8063: or rcx, r13
    rcx = v3338;

    // 0x1408f806d: mov rax, r15
    rax = v3361;

    // 0x1408f8070: sub rax, rcx
    rax = v3363;

    // 0x1408f8073: imul rax, rbx
    rax = v3365;

    // 0x1408f8088: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x1408f80c2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2889;

    // 0x1408f80c6: mov rdx, rcx
    rdx = v3461;

    // 0x1408f80e6: mov rax, rdi
    rax = v3397;

    // 0x1408f80f9: mov r13, rax
    r13 = v3493;

    // 0x1408f8111: add rax, rdx
    rax = v3495;

    // 0x1408f8114: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2946;

    // 0x1408f813d: sub rdx, rdi
    rdx = v3576;

    // 0x1408f8150: add rax, rdi
    rax = v3602;

    // 0x1408f815b: add rax, r13
    rax = v3610;

    // 0x1408f8162: mov r9, r15
    r9 = v3361;

    // 0x1408f8183: mov rdi, rax
    rdi = v3662;

    // 0x1408f8186: mov rdx, rax
    rdx = v3662;

    // 0x1408f81a8: or r11, r8
    r11 = v3735;

    // 0x1408f81e0: or r11, rsi
    r11 = v3828;

    // 0x1408f81e3: imul edi, dword ptr [rbp - 0x98], 0xe87f1127
    rdi = t1;

    // 0x1408f81ed: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3439;

    // 0x1408f81f7: lea r15d, [rcx + rdi]
    r15 = t1;

    // 0x1408f81fb: mov esi, r15d
    rsi = t1;

    // 0x1408f81fe: sub r15d, r8d
    r15 = t1;

    // 0x1408f8201: sub r15d, r8d
    r15 = t1;

    // 0x1408f8204: mov rax, r9
    rax = v3645;

    // 0x1408f8207: sub rax, r11
    rax = v3878;

    // 0x1408f820a: imul rax, rbx
    rax = v3880;

    // 0x1408f8217: mov edx, edi
    rdx = t1;

    // 0x1408f8219: and edx, ebx
    rdx = t2;

    // 0x1408f821b: and esi, ebx
    rsi = t3;

    // 0x1408f821d: and r15d, ebx
    r15 = t4;

    // 0x1408f8227: mov eax, edi
    rax = t1;

    // 0x1408f8229: mov r12, rdi
    r12 = v3843;

    // 0x1408f8230: shr eax, 0xe
    rax = t5;

    // 0x1408f8233: lea edi, [rax + r13]
    rdi = t5;

    // 0x1408f8237: and eax, ebx
    rax = t6;

    // 0x1408f8255: add edi, r9d
    rdi = t5;

    // 0x1408f8258: mov esi, edi
    rsi = t5;

    // 0x1408f825a: and esi, ebx
    rsi = t7;

    // 0x1408f825c: sub edi, r14d
    rdi = t5;

    // 0x1408f825f: sub edi, r10d
    rdi = t5;

    // 0x1408f8262: and ebx, edi
    rbx = t8;

    // 0x1408f8264: shl edi, 0xe
    rdi = t9;

    // 0x1408f8267: or edi, r15d
    rdi = t10;

    // 0x1408f826d: mov r15d, r12d
    r15 = t1;

    // 0x1408f8270: shr r15d, 0x1c
    r15 = t11;

    // 0x1408f827b: seta al
    rax = t12;

    // 0x1408f8288: sete dl
    rdx = t13;

    // 0x1408f8294: seta al
    rax = t12;

    // 0x1408f82a4: sete dl
    rdx = t13;

    // 0x1408f82b0: add r15b, cl
    r15 = t14;

    // 0x1408f82b3: add r15b, r9b
    r15 = t14;

    // 0x1408f82b6: sub r15b, r10b
    r15 = t14;

    // 0x1408f82b9: movzx eax, r15b
    rax = t15;

    // 0x1408f82bd: shl eax, 0x1c
    rax = t16;

    // 0x1408f82c0: and edi, 0xfffffff
    rdi = t17;

    // 0x1408f82c6: or edi, eax
    rdi = t18;

    // 0x1408f82d2: mov r13, qword ptr [rbp - 0x38]
    r13 = v2805;

    // 0x1408f82e0: mov r12, qword ptr [rbp - 0x60]
    r12 = v2889;

    // 0x1408f82e4: mov r8, r12
    r8 = v4261;

    // 0x1408f8306: mov rsi, r15
    rsi = v4283;

    // 0x1408f8309: xor rsi, rdx
    rsi = v4287;

    // 0x1408f8310: mov rcx, rsi
    rcx = v4298;

    // 0x1408f8317: mov r10, rsi
    r10 = v4298;

    // 0x1408f831e: shr r10, cl
    r10 = v4313;

    // 0x1408f833f: mov rdx, r15
    rdx = v4283;

    // 0x1408f8342: xor rdx, rax
    rdx = v4348;

    // 0x1408f8349: mov rcx, rdx
    rcx = v4359;

    // 0x1408f8350: mov rsi, rdx
    rsi = v4359;

    // 0x1408f8357: shr rsi, cl
    rsi = v4374;

    // 0x1408f8364: mov r14, r10
    r14 = v4344;

    // 0x1408f837e: mov rsi, r15
    rsi = v4283;

    // 0x1408f8381: xor rsi, rax
    rsi = v4417;

    // 0x1408f8388: mov rcx, rsi
    rcx = v4428;

    // 0x1408f838f: mov r10, rsi
    r10 = v4428;

    // 0x1408f83c6: mov rsi, r15
    rsi = v4283;

    // 0x1408f83c9: xor rsi, rdx
    rsi = v4511;

    // 0x1408f83d0: mov rcx, rsi
    rcx = v4522;

    // 0x1408f83d7: mov r10, rsi
    r10 = v4522;

    // 0x1408f8406: mov rsi, rcx
    rsi = v4583;

    // 0x1408f8417: sub rax, r9
    rax = v4609;

    // 0x1408f841a: imul rax, qword ptr [rbp - 0x10]
    rax = v4617;

    // 0x1408f842d: mov rdx, r13
    rdx = v4250;

    // 0x1408f8464: add r9, rbx
    r9 = v4259;

    // 0x1408f848b: add rbx, rcx
    rbx = v4735;

    // 0x1408f848e: mov r14, qword ptr [rbp - 0x40]
    r14 = v2908;

    // 0x1408f84a6: sub rax, rbx
    rax = v4766;

    // 0x1408f84c2: sub r13, rcx
    r13 = v4792;

    // 0x1408f84c5: sub r13, rbx
    r13 = v4812;

    // 0x1408f84c8: add r8, rbx
    r8 = v4800;

    // 0x1408f84cb: add r8, rcx
    r8 = v4828;

    // 0x1408f84d3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3075;

    // 0x1408f84d7: mov rcx, rbx
    rcx = v4848;

    // 0x1408f84e8: mov rax, rcx
    rax = v4852;

    // 0x1408f84ee: mov rsi, rax
    rsi = v4863;

    // 0x1408f84f1: add r8, r13
    r8 = v4836;

    // 0x1408f8506: mov r13, rbx
    r13 = v4848;

    // 0x1408f8516: add rax, rsi
    rax = v4868;

    // 0x1408f852f: add rcx, rax
    rcx = v4941;

    // 0x1408f8532: mov rsi, rcx
    rsi = v4943;

    // 0x1408f8535: sub rcx, rbx
    rcx = v4943;

    // 0x1408f8538: mov rbx, rax
    rbx = v4908;

    // 0x1408f854e: mov rbx, rax
    rbx = v4908;

    // 0x1408f856e: mov rax, qword ptr [rbp - 0x58]
    rax = v3888;

    // 0x1408f8583: mov rsi, rdx
    rsi = v5079;

    // 0x1408f8586: mov rcx, r13
    rcx = v4899;

    // 0x1408f8597: mov rax, rcx
    rax = v5090;

    // 0x1408f859d: mov rdi, rax
    rdi = v5101;

    // 0x1408f85a8: mov rax, rsi
    rax = v5086;

    // 0x1408f85b6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3036;

    // 0x1408f85ba: sub rdx, rax
    rdx = t19;

    // 0x1408f85c1: sub rsi, rdx
    rsi = v5133;

    // 0x1408f85c4: add rdx, rax
    rdx = v5120;

    // 0x1408f85c7: mov r14, rdx
    r14 = v5174;

    // 0x1408f85e4: add rax, rdi
    rax = v5106;

    // 0x1408f85e9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4625;

    // 0x1408f8620: mov rcx, rax
    rcx = v5200;

    // 0x1408f862b: mov r10, rax
    r10 = v5200;

    // 0x1408f865f: mov r13, rax
    r13 = v5200;

    // 0x1408f86c8: mov r12, qword ptr [rbp - 8]
    r12 = v2874;

    // 0x1408f86d0: add rsi, r14
    rsi = v5182;

    // 0x1408f86dd: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3049;

    // 0x1408f86e4: mov r9, rbx
    r9 = v5604;

    // 0x1408f86e7: xor r9, rax
    r9 = t20;

    // 0x1408f86ea: imul r9, rax
    r9 = t21;

    // 0x1408f86ee: mov rcx, r9
    rcx = v5615;

    // 0x1408f86f1: shr rcx, 0x3c
    rcx = t22;

    // 0x1408f86f5: mov rdi, r9
    rdi = v5615;

    // 0x1408f86f8: shr rdi, 0x20
    rdi = t23;

    // 0x1408f86fc: shr rdi, cl
    rdi = t24;

    // 0x1408f8709: mov r11, rbx
    r11 = v5604;

    // 0x1408f870c: xor r11, r10
    r11 = t25;

    // 0x1408f870f: imul r11, r10
    r11 = t26;

    // 0x1408f8713: mov rcx, r11
    rcx = v5655;

    // 0x1408f8716: shr rcx, 0x3c
    rcx = t27;

    // 0x1408f871a: mov rdx, r11
    rdx = v5655;

    // 0x1408f871d: shr rdx, 0x20
    rdx = t28;

    // 0x1408f8721: shr rdx, cl
    rdx = t29;

    // 0x1408f8724: xor rdi, r9
    rdi = t30;

    // 0x1408f8727: imul rdi, rax
    rdi = t31;

    // 0x1408f872b: xor rdx, r11
    rdx = t32;

    // 0x1408f872e: imul rdx, r10
    rdx = t33;

    // 0x1408f8732: xor rdi, rdx
    rdi = t34;

    // 0x1408f873f: add rax, rdi
    rax = t35;

    // 0x1408f874c: mov r9, rbx
    r9 = v5604;

    // 0x1408f874f: xor r9, rdi
    r9 = t36;

    // 0x1408f8752: imul r9, rdi
    r9 = t37;

    // 0x1408f8756: mov rcx, r9
    rcx = v5734;

    // 0x1408f8759: shr rcx, 0x3c
    rcx = t38;

    // 0x1408f875d: mov r10, r9
    r10 = v5734;

    // 0x1408f8760: shr r10, 0x20
    r10 = t39;

    // 0x1408f8764: shr r10, cl
    r10 = t40;

    // 0x1408f8767: xor r10, r9
    r10 = t41;

    // 0x1408f876a: imul r10, rdi
    r10 = t42;

    // 0x1408f876e: xor r10, rdx
    r10 = t43;

    // 0x1408f877b: xor r9, r10
    r9 = t44;

    // 0x1408f8788: mov r10, rbx
    r10 = v5604;

    // 0x1408f878b: xor r10, rdi
    r10 = t45;

    // 0x1408f878e: imul r10, rdi
    r10 = t46;

    // 0x1408f8792: mov rcx, r10
    rcx = v5801;

    // 0x1408f8795: shr rcx, 0x3c
    rcx = t47;

    // 0x1408f8799: mov r11, r10
    r11 = v5801;

    // 0x1408f879c: shr r11, 0x20
    r11 = t48;

    // 0x1408f87a0: shr r11, cl
    r11 = t49;

    // 0x1408f87a3: xor r11, r10
    r11 = t50;

    // 0x1408f87a6: imul r11, rdi
    r11 = t51;

    // 0x1408f87aa: xor r11, rdx
    r11 = t52;

    // 0x1408f87b7: xor rcx, r11
    rcx = t53;

    // 0x1408f87bc: or rcx, r9
    rcx = t54;

    // 0x1408f87bf: sete dil
    rdi = t55;

    // 0x1408f87cd: mov r10, rbx
    r10 = v5604;

    // 0x1408f87d0: xor r10, r9
    r10 = t56;

    // 0x1408f87d3: imul r10, r9
    r10 = t57;

    // 0x1408f87d7: mov rcx, r10
    rcx = v5884;

    // 0x1408f87da: shr rcx, 0x3c
    rcx = t58;

    // 0x1408f87de: mov r11, r10
    r11 = v5884;

    // 0x1408f87e1: shr r11, 0x20
    r11 = t59;

    // 0x1408f87e5: shr r11, cl
    r11 = t60;

    // 0x1408f87e8: xor r11, r10
    r11 = t61;

    // 0x1408f87eb: imul r11, r9
    r11 = t62;

    // 0x1408f87ef: xor r11, rdx
    r11 = t63;

    // 0x1408f8801: sete dl
    rdx = t64;

    // 0x1408f8804: mov r11, rdx
    r11 = v5948;

    // 0x1408f8811: mov r10, rbx
    r10 = v5604;

    // 0x1408f8814: xor r10, r9
    r10 = t65;

    // 0x1408f8817: imul r10, r9
    r10 = t66;

    // 0x1408f881b: mov rcx, r10
    rcx = v5963;

    // 0x1408f881e: shr rcx, 0x3c
    rcx = t67;

    // 0x1408f8822: mov rdx, r10
    rdx = v5963;

    // 0x1408f8825: shr rdx, 0x20
    rdx = t68;

    // 0x1408f8829: shr rdx, cl
    rdx = t69;

    // 0x1408f883a: and r11d, edi
    r11 = t70;

    // 0x1408f8841: xor rdx, r10
    rdx = t71;

    // 0x1408f8844: imul rdx, r9
    rdx = t72;

    // 0x1408f8852: mov r8, rbx
    r8 = v5604;

    // 0x1408f8855: xor r8, rdi
    r8 = t73;

    // 0x1408f8858: imul r8, rdi
    r8 = t74;

    // 0x1408f885c: mov rcx, r8
    rcx = v6046;

    // 0x1408f885f: shr rcx, 0x3c
    rcx = t75;

    // 0x1408f8863: mov rsi, r8
    rsi = v6046;

    // 0x1408f8866: shr rsi, 0x20
    rsi = t76;

    // 0x1408f886a: shr rsi, cl
    rsi = t77;

    // 0x1408f886d: xor rsi, r8
    rsi = t78;

    // 0x1408f8870: imul rsi, rdi
    rsi = t79;

    // 0x1408f8874: xor rsi, rdx
    rsi = t80;

    // 0x1408f8881: mov r8, rbx
    r8 = v5604;

    // 0x1408f8884: xor r8, rdi
    r8 = t81;

    // 0x1408f8887: imul r8, rdi
    r8 = t82;

    // 0x1408f888b: mov rcx, r8
    rcx = v6104;

    // 0x1408f888e: shr rcx, 0x3c
    rcx = t83;

    // 0x1408f8892: mov r9, r8
    r9 = v6104;

    // 0x1408f8895: shr r9, 0x20
    r9 = t84;

    // 0x1408f8899: shr r9, cl
    r9 = t85;

    // 0x1408f88a6: xor rcx, rsi
    rcx = t86;

    // 0x1408f88a9: xor r9, r8
    r9 = t87;

    // 0x1408f88ac: imul r9, rdi
    r9 = t88;

    // 0x1408f88b0: xor r9, rdx
    r9 = t89;

    // 0x1408f88bd: xor rsi, r9
    rsi = t90;

    // 0x1408f88c0: or rsi, rcx
    rsi = t91;

    // 0x1408f88cd: mov r8, rbx
    r8 = v5604;

    // 0x1408f88d0: xor r8, rdi
    r8 = t92;

    // 0x1408f88d3: imul r8, rdi
    r8 = t93;

    // 0x1408f88d7: mov rcx, r8
    rcx = v6187;

    // 0x1408f88da: shr rcx, 0x3c
    rcx = t94;

    // 0x1408f88de: mov r9, r8
    r9 = v6187;

    // 0x1408f88e1: shr r9, 0x20
    r9 = t95;

    // 0x1408f88e5: shr r9, cl
    r9 = t96;

    // 0x1408f88e8: xor r9, r8
    r9 = t97;

    // 0x1408f88eb: imul r9, rdi
    r9 = t98;

    // 0x1408f88ef: xor r9, rdx
    r9 = t99;

    // 0x1408f88fc: xor rcx, r9
    rcx = t100;

    // 0x1408f88ff: imul rax, r11
    rax = t101;

    // 0x1408f8903: or rcx, rsi
    rcx = t102;

    // 0x1408f890b: setne cl
    rcx = t103;

    // 0x1408f890e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2908;

    // 0x1408f8914: mov rdi, rcx
    rdi = v6260;

    // 0x1408f8925: xor r15, rdx
    r15 = v6280;

    // 0x1408f892c: mov rcx, r15
    rcx = v6289;

    // 0x1408f8933: mov r9, r15
    r9 = v6289;

    // 0x1408f893d: mov r8, qword ptr [rbp - 0x20]
    r8 = v4583;

    // 0x1408f8961: sub rsi, rax
    rsi = t104;

    // 0x1408f8968: add rsi, rax
    rsi = v6243;

    // 0x1408f896b: mov rax, r9
    rax = v6349;

    // 0x1408f896e: sub rax, rsi
    rax = t105;

    // 0x1408f897b: add r11, rax
    r11 = t106;

    // 0x1408f8988: mov rdi, rbx
    rdi = v5604;

    // 0x1408f898b: xor rdi, rax
    rdi = t107;

    // 0x1408f898e: imul rdi, rax
    rdi = t108;

    // 0x1408f8992: mov rcx, rdi
    rcx = v6420;

    // 0x1408f8995: shr rcx, 0x3c
    rcx = t109;

    // 0x1408f8999: mov rdx, rdi
    rdx = v6420;

    // 0x1408f899c: shr rdx, 0x20
    rdx = t110;

    // 0x1408f89a0: shr rdx, cl
    rdx = t111;

    // 0x1408f89a7: add r11, rsi
    r11 = v6381;

    // 0x1408f89aa: xor rdx, rdi
    rdx = t112;

    // 0x1408f89ad: imul rdx, rax
    rdx = t113;

    // 0x1408f89bb: mov rdi, rbx
    rdi = v5604;

    // 0x1408f89be: xor rdi, rsi
    rdi = t114;

    // 0x1408f89c1: imul rdi, rsi
    rdi = t115;

    // 0x1408f89c5: mov rcx, rdi
    rcx = v6483;

    // 0x1408f89c8: shr rcx, 0x3c
    rcx = t116;

    // 0x1408f89cc: mov rax, rdi
    rax = v6483;

    // 0x1408f89cf: shr rax, 0x20
    rax = t117;

    // 0x1408f89d3: shr rax, cl
    rax = t118;

    // 0x1408f89d6: xor rax, rdi
    rax = t119;

    // 0x1408f89d9: imul rax, rsi
    rax = t120;

    // 0x1408f89dd: xor rdx, rax
    rdx = t121;

    // 0x1408f89ea: mov rdi, rbx
    rdi = v5604;

    // 0x1408f89ed: xor rdi, rsi
    rdi = t122;

    // 0x1408f89f0: imul rdi, rsi
    rdi = t123;

    // 0x1408f89f4: mov rcx, rdi
    rcx = v6541;

    // 0x1408f89f7: shr rcx, 0x3c
    rcx = t124;

    // 0x1408f89fb: mov r8, rdi
    r8 = v6541;

    // 0x1408f89fe: shr r8, 0x20
    r8 = t125;

    // 0x1408f8a02: shr r8, cl
    r8 = t126;

    // 0x1408f8a0f: xor rcx, rdx
    rcx = t127;

    // 0x1408f8a12: xor r8, rdi
    r8 = t128;

    // 0x1408f8a15: imul r8, rsi
    r8 = t129;

    // 0x1408f8a19: xor r8, rax
    r8 = t130;

    // 0x1408f8a26: xor rdx, r8
    rdx = t131;

    // 0x1408f8a29: mov rsi, r12
    rsi = v5588;

    // 0x1408f8a2e: mov r10, qword ptr [rbp - 0x38]
    r10 = v2805;

    // 0x1408f8a43: sub r8, r11
    r8 = t132;

    // 0x1408f8a4a: mov r9, r8
    r9 = v6640;

    // 0x1408f8a4d: or rdx, rcx
    rdx = t133;

    // 0x1408f8a50: sete dl
    rdx = t134;

    // 0x1408f8a53: and dl, sil
    rdx = t135;

    // 0x1408f8a60: mov rdi, rbx
    rdi = v5604;

    // 0x1408f8a63: xor rdi, rsi
    rdi = t136;

    // 0x1408f8a66: imul rdi, rsi
    rdi = t137;

    // 0x1408f8a6a: mov rcx, rdi
    rcx = v6673;

    // 0x1408f8a6d: shr rcx, 0x3c
    rcx = t138;

    // 0x1408f8a71: mov r8, rdi
    r8 = v6673;

    // 0x1408f8a74: shr r8, 0x20
    r8 = t139;

    // 0x1408f8a78: shr r8, cl
    r8 = t140;

    // 0x1408f8a7b: xor r8, rdi
    r8 = t141;

    // 0x1408f8a7e: imul r8, rsi
    r8 = t142;

    // 0x1408f8a82: xor r8, rax
    r8 = t143;

    // 0x1408f8a97: sete sil
    rsi = t144;

    // 0x1408f8aa0: mov r14, rsi
    r14 = v6736;

    // 0x1408f8ab1: mov rsi, rbx
    rsi = v5604;

    // 0x1408f8ab4: xor rsi, rdx
    rsi = t145;

    // 0x1408f8ab7: imul rsi, rdx
    rsi = t146;

    // 0x1408f8abb: mov rcx, rsi
    rcx = v6767;

    // 0x1408f8abe: shr rcx, 0x3c
    rcx = t147;

    // 0x1408f8ac2: mov r15, rsi
    r15 = v6767;

    // 0x1408f8ac5: shr r15, 0x20
    r15 = t148;

    // 0x1408f8ac9: shr r15, cl
    r15 = t149;

    // 0x1408f8acc: xor r15, rsi
    r15 = t150;

    // 0x1408f8acf: imul r15, rdx
    r15 = t151;

    // 0x1408f8ad3: xor r15, rax
    r15 = t152;

    // 0x1408f8ad6: mov rax, r15
    rax = v6807;

    // 0x1408f8ad9: sub rax, r11
    rax = t153;

    // 0x1408f8adc: sub rax, r9
    rax = v6816;

    // 0x1408f8adf: mov r13, r9
    r13 = v6644;

    // 0x1408f8af0: add r12, rax
    r12 = t154;

    // 0x1408f8afd: mov r9, qword ptr [rbp - 0x68]
    r9 = v3647;

    // 0x1408f8b01: mov rdx, r9
    rdx = v6857;

    // 0x1408f8b04: xor rdx, rsi
    rdx = v6855;

    // 0x1408f8b0b: mov rcx, rdx
    rcx = v6868;

    // 0x1408f8b12: mov rax, rdx
    rax = v6868;

    // 0x1408f8b19: shr rax, cl
    rax = v6883;

    // 0x1408f8b29: mov rbx, r9
    rbx = v6857;

    // 0x1408f8b2c: xor rbx, r8
    rbx = v6904;

    // 0x1408f8b33: mov rcx, rbx
    rcx = v6915;

    // 0x1408f8b3a: mov rdi, rbx
    rdi = v6915;

    // 0x1408f8b5c: mov r8, r9
    r8 = v6857;

    // 0x1408f8b5f: xor r8, rsi
    r8 = v6966;

    // 0x1408f8b66: mov rcx, r8
    rcx = v6977;

    // 0x1408f8b6d: mov rbx, r8
    rbx = v6977;

    // 0x1408f8b9b: or r8, rcx
    r8 = v7008;

    // 0x1408f8ba8: mov rsi, r9
    rsi = v6857;

    // 0x1408f8bab: xor rsi, rax
    rsi = v7049;

    // 0x1408f8bb2: mov rcx, rsi
    rcx = v7060;

    // 0x1408f8bb9: mov rbx, rsi
    rbx = v7060;

    // 0x1408f8be2: mov rax, qword ptr [rbp - 0x30]
    rax = v3437;

    // 0x1408f8bef: add r10, r11
    r10 = v6453;

    // 0x1408f8bfc: sub rsi, r10
    rsi = t155;

    // 0x1408f8c0d: or rcx, r8
    rcx = v7042;

    // 0x1408f8c1d: mov r12, r9
    r12 = v6857;

    // 0x1408f8c20: xor r12, r14
    r12 = v7188;

    // 0x1408f8c27: mov rcx, r12
    rcx = v7199;

    // 0x1408f8c2e: mov r8, r12
    r8 = v7199;

    // 0x1408f8c42: mov rdx, r9
    rdx = v6857;

    // 0x1408f8c45: xor rdx, r13
    rdx = v7228;

    // 0x1408f8c4c: mov rcx, rdx
    rcx = v7239;

    // 0x1408f8c53: mov rax, rdx
    rax = v7239;

    // 0x1408f8c85: mov rdx, r9
    rdx = v6857;

    // 0x1408f8c88: xor rdx, rax
    rdx = v7306;

    // 0x1408f8c8f: mov rcx, rdx
    rcx = v7317;

    // 0x1408f8c96: mov r13, rdx
    r13 = v7317;

    // 0x1408f8cc1: mov rdx, r9
    rdx = v6857;

    // 0x1408f8cc4: xor rdx, rax
    rdx = v7373;

    // 0x1408f8ccb: mov rcx, rdx
    rcx = v7384;

    // 0x1408f8cd2: mov r13, rdx
    r13 = v7384;

    // 0x1408f8cd9: shr r13, cl
    r13 = v7399;

    // 0x1408f8d08: xor r9, rdx
    r9 = v7463;

    // 0x1408f8d0f: mov rcx, r9
    rcx = v7472;

    // 0x1408f8d16: mov rbx, r9
    rbx = v7472;

    // 0x1408f8d19: mov r8, r9
    r8 = v7472;

    // 0x1408f8d29: mov r9, rax
    r9 = v7505;

    // 0x1408f8d3d: mov rax, rbx
    rax = v7536;

    // 0x1408f8d40: sub rax, r11
    rax = t156;

    // 0x1408f8d43: sub rax, qword ptr [rbp - 0x78]
    rax = v7545;

    // 0x1408f8d47: sub rax, qword ptr [rbp - 8]
    rax = v7553;

    // 0x1408f8d4b: sub rax, rsi
    rax = v7561;

    // 0x1408f8d58: add rcx, rax
    rcx = t157;

    // 0x1408f8d5b: add r10, qword ptr [rbp - 0xb0]
    r10 = t158;

    // 0x1408f8d62: add r10, rsi
    r10 = v7587;

    // 0x1408f8d65: mov r8, qword ptr [rbp - 0x38]
    r8 = v2805;

    // 0x1408f8d76: imul eax, dword ptr [rbp - 0x70]
    rax = t159;

    // 0x1408f8d83: add eax, edx
    rax = t160;

    // 0x1408f8d85: add eax, 0x1982e98f
    rax = t161;

    // 0x1408f8d8e: rol eax, 4
    rax = t162;

    // 0x1408f8d91: add r10, rcx
    r10 = v7595;

    // 0x1408f8d9e: imul rdx, rax
    rdx = t163;

    // 0x1408f8da2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3662;

    // 0x1408f8da9: sub rdx, rcx
    rdx = v7673;

    // 0x1408f8dac: mov r14, qword ptr [rbp - 0x80]
    r14 = v6260;

    // 0x1408f8dc1: add rdx, rcx
    rdx = v7677;

    // 0x1408f8dc8: sub rax, rdx
    rax = v7695;

    // 0x1408f8dd8: mov r13, rcx
    r13 = v7731;

    // 0x1408f8de5: mov r12, qword ptr [rbp - 0x28]
    r12 = v3075;

    // 0x1408f8e10: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5133;

    // 0x1408f8e14: sub rcx, rax
    rcx = v7777;

    // 0x1408f8e17: mov rdi, rax
    rdi = v7773;

    // 0x1408f8e27: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5562;

    // 0x1408f8e2e: add r9, rcx
    r9 = v7779;

    // 0x1408f8e31: add r8, rcx
    r8 = v7779;

    // 0x1408f8e34: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6320;

    // 0x1408f8e3c: add rdi, rax
    rdi = v7827;

    // 0x1408f8e43: sub rdx, rax
    rdx = v7801;

    // 0x1408f8e46: sub r9, rax
    r9 = v7809;

    // 0x1408f8e4d: sub r8, rax
    r8 = v7817;

    // 0x1408f8e66: sub r15, rax
    r15 = v6807;

    // 0x1408f8e73: add r11, r15
    r11 = t164;

    // 0x1408f8e76: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6736;

    // 0x1408f8e7e: add r11, rax
    r11 = v7906;

    // 0x1408f8e8b: sub rax, r11
    rax = v7942;

    // 0x1408f8e8e: mov r8, qword ptr [rbp - 0x88]
    r8 = v7162;

    // 0x1408f8e9d: sub rbx, r11
    rbx = v7536;

    // 0x1408f8ea0: sub rbx, rax
    rbx = v7969;

    // 0x1408f8ebe: lea rax, [r15 + r10]
    rax = t165;

    // 0x1408f8ec2: add rax, 0xe12a4
    rax = t166;

    // 0x1408f8edd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6006;

    // 0x1408f8ee1: imul r10, rdi
    r10 = t167;

    // 0x1408f8ee5: add r15, r10
    r15 = t168;

    // 0x1408f8ef0: mov rax, rcx
    rax = v7825;

    // 0x1408f8efb: sub r10, r15
    r10 = v8041;

    // 0x1408f8f08: add rcx, r10
    rcx = t169;

    // 0x1408f8f13: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3101;

    // 0x1408f8f1a: sub r9, qword ptr [rbp - 0x70]
    r9 = v8118;

    // 0x1408f8f1e: sub r9, r13
    r9 = v8120;

    // 0x1408f8f21: mov rax, qword ptr [rbp - 0x10]
    rax = v6612;

    // 0x1408f8f2d: mov r14, rdx
    r14 = v8142;

    // 0x1408f8f3a: imul rdi, r13
    rdi = t170;

    // 0x1408f8f3e: sub r10, rcx
    r10 = v8085;

    // 0x1408f8f41: add r13, r10
    r13 = t171;

    // 0x1408f8f48: sub r10, r13
    r10 = v8154;

    // 0x1408f8f55: add rax, r10
    rax = t172;

    // 0x1408f8f60: sub r10, rax
    r10 = v8174;

    // 0x1408f8f6d: add rax, r10
    rax = t173;

    // 0x1408f8f78: sub r10, rax
    r10 = v8207;

    // 0x1408f8f85: add rdx, r10
    rdx = t174;

    // 0x1408f8f92: mov rax, qword ptr [rbp - 0x38]
    rax = v2805;

    // 0x1408f8fb1: mov rax, r14
    rax = v8146;

    // 0x1408f8fb8: mov r10, qword ptr [rbp - 8]
    r10 = v7858;

    // 0x1408f8fbc: sub r10, r14
    r10 = v8306;

    // 0x1408f8fc7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7877;

    // 0x1408f8fcb: sub rsi, r14
    rsi = v8331;

    // 0x1408f8fce: sub rsi, r10
    rsi = v8333;

    // 0x1408f8fd9: mov r14, r8
    r14 = v7952;

    // 0x1408f8fdc: sub r12, qword ptr [rbp - 0x68]
    r12 = v7755;

    // 0x1408f8fe0: sub r12, rax
    r12 = v8366;

    // 0x1408f8fe3: sub r12, r10
    r12 = v8374;

    // 0x1408f8fe6: sub r12, rsi
    r12 = v8382;

    // 0x1408f8fe9: mov rax, qword ptr [rbp - 0xc8]
    rax = v7505;

    // 0x1408f8ffa: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3407;

    // 0x1408f9001: or rbx, rcx
    rbx = v8413;

    // 0x1408f9004: or rbx, rax
    rbx = v8415;

    // 0x1408f9007: mov r8, qword ptr [rbp - 0x28]
    r8 = v7987;

    // 0x1408f901b: or rax, r14
    rax = v8364;

    // 0x1408f901e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2844;

    // 0x1408f9025: or r10, rcx
    r10 = v8468;

    // 0x1408f9028: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3088;

    // 0x1408f902f: mov r8, qword ptr [rbp - 0x90]
    r8 = v3662;

    // 0x1408f9036: sub r8, r14
    r8 = t175;

    // 0x1408f903d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6736;

    // 0x1408f9041: or r10, rdx
    r10 = v8470;

    // 0x1408f9044: or r10, rax
    r10 = v8495;

    // 0x1408f9047: or rax, rdx
    rax = v8493;

    // 0x1408f904a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2983;

    // 0x1408f9051: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7702;

    // 0x1408f9055: sub rdx, rsi
    rdx = v8516;

    // 0x1408f9058: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8070;

    // 0x1408f905c: sub rdx, rcx
    rdx = v8520;

    // 0x1408f905f: sub rdx, r9
    rdx = v8530;

    // 0x1408f9066: add rcx, rsi
    rcx = v8518;

    // 0x1408f9069: add rcx, r9
    rcx = v8138;

    // 0x1408f906c: add rcx, rdx
    rcx = v8546;

    // 0x1408f906f: mov rax, rcx
    rax = v8566;

    // 0x1408f9072: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2673;

    // 0x1408f9079: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8010;

    // 0x1408f9084: mov rax, qword ptr [rbp - 0x60]
    rax = v5086;

    // 0x1408f9088: add rax, qword ptr [rbp - 0x68]
    rax = v8602;

    // 0x1408f908c: add rax, qword ptr [rbp - 0x48]
    rax = v8604;

    // 0x1408f9090: add rax, qword ptr [rbp - 8]
    rax = v8612;

    // 0x1408f9094: add rax, qword ptr [rbp - 0x30]
    rax = v8620;

    // 0x1408f9098: add r12, rax
    r12 = v8628;

    // 0x1408f90a2: add r8, r14
    r8 = v8477;

    // 0x1408f90ac: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3101;

    // 0x1408f90b3: sub rdx, r15
    rdx = t176;

    // 0x1408f90c0: add rax, rdx
    rax = t177;

    // 0x1408f90c3: imul rbx, rax
    rbx = v8686;

    // 0x1408f90d4: add rax, rbx
    rax = t178;

    // 0x1408f90de: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3114;

    // 0x1408f90e5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8271;

    // 0x1408f90ec: sub rdx, r8
    rdx = t179;

    // 0x1408f90f9: add rax, rdx
    rax = t180;

    // 0x1408f90fc: imul r10, rax
    r10 = v8741;

    // 0x1408f910d: add rax, r10
    rax = t181;

    // 0x1408f9117: add r11, qword ptr [rbp - 0xb0]
    r11 = v2792;

    // 0x1408f911e: add r11, qword ptr [rbp - 0x58]
    r11 = v8782;

    // 0x1408f912f: add rax, qword ptr [rbp - 0x28]
    rax = v8800;

    // 0x1408f913a: add rdi, qword ptr [rbp - 0xa8]
    rdi = t182;

    // 0x1408f9141: add rdi, qword ptr [rbp - 0x18]
    rdi = v8827;

    // 0x1408f9145: add rdi, qword ptr [rbp - 0x20]
    rdi = v8835;

    // 0x1408f9149: add rdi, r13
    rdi = v8843;

    // 0x1408f914c: add rdi, qword ptr [rbp - 0x50]
    rdi = v8851;

    // 0x1408f9150: add rdi, qword ptr [rbp - 0x10]
    rdi = v8859;

    // 0x1408f9154: add rdi, qword ptr [rbp - 0x38]
    rdi = v8867;

    // 0x1408f9162: add rax, rdi
    rax = t183;

    // 0x1408f9165: add rax, rcx
    rax = t184;

    // 0x1408f9168: mov r12, rsi
    r12 = v8576;

    // 0x1408f9172: pop rbp
    rbp = v2057;

    // 0x1404924a2: mov rsp, r12
    rsp = v8901;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8574;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8636;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8655;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8708;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8763;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404924b2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t192;
    *(uint8_t*)0x7fff001fee76 = t193;
    *(uint8_t*)0x7fff001fee75 = t194;
    *(uint8_t*)0x7fff001fee74 = t195;
    *(uint8_t*)0x7fff001fee73 = t196;
    *(uint8_t*)0x7fff001fee72 = t197;
    *(uint8_t*)0x7fff001fee71 = t198;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t199;
    *(uint8_t*)0x7fff001fee96 = t200;
    *(uint8_t*)0x7fff001fee95 = t201;
    *(uint8_t*)0x7fff001fee94 = t202;
    *(uint8_t*)0x7fff001fee93 = t203;
    *(uint8_t*)0x7fff001fee92 = t204;
    *(uint8_t*)0x7fff001fee91 = t205;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t206;
    *(uint8_t*)0x7fff001feece = t207;
    *(uint8_t*)0x7fff001feecd = t208;
    *(uint8_t*)0x7fff001feecc = t209;
    *(uint8_t*)0x7fff001feecb = t210;
    *(uint8_t*)0x7fff001feeca = t211;
    *(uint8_t*)0x7fff001feec9 = t212;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t220;
    *(uint8_t*)0x7fff001fef2e = t221;
    *(uint8_t*)0x7fff001fef2d = t222;
    *(uint8_t*)0x7fff001fef2c = t223;
    *(uint8_t*)0x7fff001fef2b = t224;
    *(uint8_t*)0x7fff001fef2a = t225;
    *(uint8_t*)0x7fff001fef29 = t226;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t227;
    *(uint8_t*)0x7fff001fef3e = t228;
    *(uint8_t*)0x7fff001fef3d = t229;
    *(uint8_t*)0x7fff001fef3c = t230;
    *(uint8_t*)0x7fff001fef3b = t231;
    *(uint8_t*)0x7fff001fef3a = t232;
    *(uint8_t*)0x7fff001fef39 = t233;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t234;
    *(uint8_t*)0x7fff001fef46 = t235;
    *(uint8_t*)0x7fff001fef45 = t236;
    *(uint8_t*)0x7fff001fef44 = t237;
    *(uint8_t*)0x7fff001fef43 = t238;
    *(uint8_t*)0x7fff001fef42 = t239;
    *(uint8_t*)0x7fff001fef41 = t240;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t241;
    *(uint8_t*)0x7fff001fef66 = t242;
    *(uint8_t*)0x7fff001fef65 = t243;
    *(uint8_t*)0x7fff001fef64 = t244;
    *(uint8_t*)0x7fff001fef63 = t245;
    *(uint8_t*)0x7fff001fef62 = t246;
    *(uint8_t*)0x7fff001fef61 = t247;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t248;
    *(uint8_t*)0x7fff001fef96 = t249;
    *(uint8_t*)0x7fff001fef95 = t250;
    *(uint8_t*)0x7fff001fef94 = t251;
    *(uint8_t*)0x7fff001fef93 = t252;
    *(uint8_t*)0x7fff001fef92 = t253;
    *(uint8_t*)0x7fff001fef91 = t254;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t255;
    *(uint8_t*)0x7fff001fef9e = t256;
    *(uint8_t*)0x7fff001fef9d = t257;
    *(uint8_t*)0x7fff001fef9c = t258;
    *(uint8_t*)0x7fff001fef9b = t259;
    *(uint8_t*)0x7fff001fef9a = t260;
    *(uint8_t*)0x7fff001fef99 = t261;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t262;
    *(uint8_t*)0x7fff001fefb6 = t263;
    *(uint8_t*)0x7fff001fefb5 = t264;
    *(uint8_t*)0x7fff001fefb4 = t265;
    *(uint8_t*)0x7fff001fefb3 = t266;
    *(uint8_t*)0x7fff001fefb2 = t267;
    *(uint8_t*)0x7fff001fefb1 = t268;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e39fc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401de344: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401de355: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408f7e85: push rbp
    *(uint8_t*)0x7fff001fee37 = t241;
    *(uint8_t*)0x7fff001fee36 = t242;
    *(uint8_t*)0x7fff001fee35 = t243;
    *(uint8_t*)0x7fff001fee34 = t244;
    *(uint8_t*)0x7fff001fee33 = t245;
    *(uint8_t*)0x7fff001fee32 = t246;
    *(uint8_t*)0x7fff001fee31 = t247;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408f7e94: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x32;
    *(uint8_t*)0x7fff001fed86 = 0x68;
    *(uint8_t*)0x7fff001fed85 = 0x73;
    *(uint8_t*)0x7fff001fed84 = 0xdd;
    *(uint8_t*)0x7fff001fed83 = 0x76;
    *(uint8_t*)0x7fff001fed82 = 0x46;
    *(uint8_t*)0x7fff001fed81 = 0x9d;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1408f7ea3: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1408f7ec0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe0f7b9ac11e1dbcd;

    // 0x1408f7ec6: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x1408f7ed9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe0f7b9ac11e1dbce;

    // 0x1408f7ee2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x1408f7efa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfbdc083adc35abfe;

    // 0x1408f7f00: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2908;

    // 0x1408f7f0e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfbdc083adc35abfd;

    // 0x1408f7f1b: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2889;

    // 0x1408f7f22: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2946;

    // 0x1408f7f3b: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t269;
    *(uint8_t*)0x7fff001fed9e = t270;
    *(uint8_t*)0x7fff001fed9d = t271;
    *(uint8_t*)0x7fff001fed9c = t272;
    *(uint8_t*)0x7fff001fed9b = t273;
    *(uint8_t*)0x7fff001fed9a = t274;
    *(uint8_t*)0x7fff001fed99 = t275;
    *(uint64_t*)0x7fff001fed98 = v2983;

    // 0x1408f7f52: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1408f7f5e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t276;
    *(uint8_t*)0x7fff001fede6 = t277;
    *(uint8_t*)0x7fff001fede5 = t278;
    *(uint8_t*)0x7fff001fede4 = t279;
    *(uint8_t*)0x7fff001fede3 = t280;
    *(uint8_t*)0x7fff001fede2 = t281;
    *(uint8_t*)0x7fff001fede1 = t282;
    *(uint64_t*)0x7fff001fede0 = v3036;

    // 0x1408f7f6a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t283;
    *(uint8_t*)0x7fff001fedae = t284;
    *(uint8_t*)0x7fff001fedad = t285;
    *(uint8_t*)0x7fff001fedac = t286;
    *(uint8_t*)0x7fff001fedab = t287;
    *(uint8_t*)0x7fff001fedaa = t288;
    *(uint8_t*)0x7fff001feda9 = t289;
    *(uint64_t*)0x7fff001feda8 = v3049;

    // 0x1408f7f79: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3062;

    // 0x1408f7f88: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3075;

    // 0x1408f7f94: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t290;
    *(uint8_t*)0x7fff001fed5e = t291;
    *(uint8_t*)0x7fff001fed5d = t292;
    *(uint8_t*)0x7fff001fed5c = t293;
    *(uint8_t*)0x7fff001fed5b = t294;
    *(uint8_t*)0x7fff001fed5a = t295;
    *(uint8_t*)0x7fff001fed59 = t296;
    *(uint64_t*)0x7fff001fed58 = v3088;

    // 0x1408f7fa3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t297;
    *(uint8_t*)0x7fff001fed96 = t298;
    *(uint8_t*)0x7fff001fed95 = t299;
    *(uint8_t*)0x7fff001fed94 = t300;
    *(uint8_t*)0x7fff001fed93 = t301;
    *(uint8_t*)0x7fff001fed92 = t302;
    *(uint8_t*)0x7fff001fed91 = t303;
    *(uint64_t*)0x7fff001fed90 = v3101;

    // 0x1408f7fb2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t304;
    *(uint8_t*)0x7fff001fed4e = t305;
    *(uint8_t*)0x7fff001fed4d = t306;
    *(uint8_t*)0x7fff001fed4c = t307;
    *(uint8_t*)0x7fff001fed4b = t308;
    *(uint8_t*)0x7fff001fed4a = t309;
    *(uint8_t*)0x7fff001fed49 = t310;
    *(uint64_t*)0x7fff001fed48 = v3114;

    // 0x1408f8008: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1408f800d: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8036: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f803f: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8077: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3003;

    // 0x1408f808c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x76f518d54e893e3b;

    // 0x1408f8093: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3407;

    // 0x1408f80a7: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x76f518d54e893e3c;

    // 0x1408f80b1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3439;

    // 0x1408f8153: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3437;

    // 0x1408f816a: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3647;

    // 0x1408f8189: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3662;

    // 0x1408f8196: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f81b5: cmp dword ptr [rbp - 0x20], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f81be: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f81e3: imul edi, dword ptr [rbp - 0x98], 0xe87f1127
    *(bytes<0>*)<sym> = t311;

    // 0x1408f820e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3888;

    // 0x1408f8219: and edx, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x1408f821b: and esi, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x1408f821d: and r15d, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x1408f822c: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t313;
    *(uint8_t*)0x7fff001fedc6 = t314;
    *(uint8_t*)0x7fff001fedc5 = t315;
    *(uint8_t*)0x7fff001fedc4 = t316;
    *(uint8_t*)0x7fff001fedc3 = t317;
    *(uint8_t*)0x7fff001fedc2 = t318;
    *(uint8_t*)0x7fff001fedc1 = t319;
    *(uint64_t*)0x7fff001fedc0 = v3843;

    // 0x1408f8230: shr eax, 0xe
    *(bytes<0>*)<sym> = t320;

    // 0x1408f8237: and eax, ebx
    *(bytes<0>*)<sym> = t321;

    // 0x1408f8243: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f824d: cmp r15w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f825a: and esi, ebx
    *(bytes<0>*)<sym> = t321;

    // 0x1408f8262: and ebx, edi
    *(bytes<0>*)<sym> = t322;

    // 0x1408f8264: shl edi, 0xe
    *(bytes<0>*)<sym> = t323;

    // 0x1408f8267: or edi, r15d
    *(bytes<0>*)<sym> = t324;

    // 0x1408f8270: shr r15d, 0x1c
    *(bytes<0>*)<sym> = t325;

    // 0x1408f8278: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8281: test r13d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8291: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f829d: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f82b9: movzx eax, r15b
    *(bytes<0>*)<sym> = t326;
    *(bytes<0>*)<sym> = t327;

    // 0x1408f82bd: shl eax, 0x1c
    *(bytes<0>*)<sym> = t328;

    // 0x1408f82c0: and edi, 0xfffffff
    *(bytes<0>*)<sym> = t329;

    // 0x1408f82c6: or edi, eax
    *(bytes<0>*)<sym> = t330;

    // 0x1408f83a3: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4406;

    // 0x1408f83f5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7865ab832ef2bc90;

    // 0x1408f8409: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4583;

    // 0x1408f841f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4625;

    // 0x1408f8560: cmp rsi, rbx
    *(bytes<0>*)<sym> = v4995;

    // 0x1408f8569: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8572: mov dword ptr [rax + r11], edi
    *(uint8_t*)0x7fff001fed7b = t331;
    *(uint8_t*)0x7fff001fed7a = t332;
    *(uint8_t*)0x7fff001fed79 = t333;
    *(uint32_t*)0x7fff001fed78 = v4240;

    // 0x1408f85ab: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x10;
    *(uint8_t*)0x7fff001fedd6 = 0x3c;
    *(uint8_t*)0x7fff001fedd5 = 0x1a;
    *(uint8_t*)0x7fff001fedd4 = 0xe4;
    *(uint8_t*)0x7fff001fedd3 = 0x31;
    *(uint8_t*)0x7fff001fedd2 = 0x3b;
    *(uint8_t*)0x7fff001fedd1 = 0xca;
    *(uint64_t*)0x7fff001fedd0 = v5086;

    // 0x1408f85b2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5133;

    // 0x1408f85ed: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001fed7f = 0x21;
    *(uint8_t*)0x7fff001fed7e = 0xc6;
    *(uint8_t*)0x7fff001fed7d = 0xfa;
    *(uint8_t*)0x7fff001fed7c = 0x48;
    *(uint8_t*)0x7fff001fed7b = 0x1a;
    *(uint8_t*)0x7fff001fed7a = 0x26;
    *(uint8_t*)0x7fff001fed79 = 0x6f;
    *(uint64_t*)0x7fff001fed78 = v4661;

    // 0x1408f863c: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8643: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x33a131;

    // 0x1408f8682: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8692: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f869f: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x2883bd;

    // 0x1408f86c1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5562;

    // 0x1408f87fe: cmp r11, rcx
    *(bytes<0>*)<sym> = t334;

    // 0x1408f8836: mov qword ptr [rcx + r8], rsi
    *(uint8_t*)0x7fff001ff00f = 0x10;
    *(uint8_t*)0x7fff001ff00e = 0x3c;
    *(uint8_t*)0x7fff001ff00d = 0x1a;
    *(uint8_t*)0x7fff001ff00c = 0xe4;
    *(uint8_t*)0x7fff001ff00b = 0x31;
    *(uint8_t*)0x7fff001ff00a = 0x3b;
    *(uint8_t*)0x7fff001ff009 = 0xca;
    *(uint64_t*)0x7fff001ff008 = v5594;

    // 0x1408f883a: and r11d, edi
    *(bytes<0>*)<sym> = t335;

    // 0x1408f883d: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t336;
    *(uint8_t*)0x7fff001fede6 = t337;
    *(uint8_t*)0x7fff001fede5 = t338;
    *(uint8_t*)0x7fff001fede4 = t339;
    *(uint8_t*)0x7fff001fede3 = t340;
    *(uint8_t*)0x7fff001fede2 = t341;
    *(uint8_t*)0x7fff001fede1 = t342;
    *(uint64_t*)0x7fff001fede0 = v6006;

    // 0x1408f8917: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6260;

    // 0x1408f8944: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6320;

    // 0x1408f8953: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6349;

    // 0x1408f8a35: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6612;

    // 0x1408f8a8f: cmp r8, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x1408f8aa3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6736;

    // 0x1408f8ae2: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6644;

    // 0x1408f8bde: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v7116;

    // 0x1408f8c02: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7162;

    // 0x1408f8d2c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7505;

    // 0x1408f8d76: imul eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t344;

    // 0x1408f8d83: add eax, edx
    *(bytes<0>*)<sym> = t345;

    // 0x1408f8d85: add eax, 0x1982e98f
    *(bytes<0>*)<sym> = t346;

    // 0x1408f8dc4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7702;

    // 0x1408f8e3f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7831;

    // 0x1408f8e49: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v7858;

    // 0x1408f8e50: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v7877;

    // 0x1408f8e99: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7954;

    // 0x1408f8eb0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7987;

    // 0x1408f8ec8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t347;
    *(uint8_t*)0x7fff001fedbe = t348;
    *(uint8_t*)0x7fff001fedbd = t349;
    *(uint8_t*)0x7fff001fedbc = t350;
    *(uint8_t*)0x7fff001fedbb = t351;
    *(uint8_t*)0x7fff001fedba = t352;
    *(uint8_t*)0x7fff001fedb9 = t353;
    *(uint64_t*)0x7fff001fedb8 = v8010;

    // 0x1408f8eec: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8053;

    // 0x1408f8ef7: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8070;

    // 0x1408f8f0f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8103;

    // 0x1408f8f5c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8192;

    // 0x1408f8f74: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8225;

    // 0x1408f8fa6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe;
    *(uint8_t*)0x7fff001fed76 = 0x66;
    *(uint8_t*)0x7fff001fed75 = 0x3d;
    *(uint8_t*)0x7fff001fed74 = 0xa1;
    *(uint8_t*)0x7fff001fed73 = 0x8b;
    *(uint8_t*)0x7fff001fed72 = 0xab;
    *(uint8_t*)0x7fff001fed71 = 0x75;
    *(uint64_t*)0x7fff001fed70 = v8271;

    // 0x1408f8fb4: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8146;

    // 0x1408f8fc3: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8316;

    // 0x1408f8fd5: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8349;

    // 0x1408f900f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8431;

    // 0x1408f9017: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8446;

    // 0x1408f907d: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t354;
    *(uint8_t*)0x7fff001fee46 = t355;
    *(uint8_t*)0x7fff001fee45 = t356;
    *(uint8_t*)0x7fff001fee44 = t357;
    *(uint8_t*)0x7fff001fee43 = t358;
    *(uint8_t*)0x7fff001fee42 = t359;
    *(uint8_t*)0x7fff001fee41 = t360;
    *(uint64_t*)0x7fff001fee40 = v8578;

    // 0x1408f9080: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8574;

    // 0x1408f909b: mov qword ptr [rsi + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x10;
    *(uint8_t*)0x7fff001fef36 = 0x3c;
    *(uint8_t*)0x7fff001fef35 = 0x1a;
    *(uint8_t*)0x7fff001fef34 = 0xe4;
    *(uint8_t*)0x7fff001fef33 = 0x31;
    *(uint8_t*)0x7fff001fef32 = 0x3b;
    *(uint8_t*)0x7fff001fef31 = 0xca;
    *(uint64_t*)0x7fff001fef30 = v8636;

    // 0x1408f90a5: mov qword ptr [rsi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v8655;

    // 0x1408f90d7: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
    *(uint64_t*)0x7fff001fef60 = v8708;

    // 0x1408f9110: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
    *(uint64_t*)0x7fff001fefb0 = v8763;

    // 0x1408f9133: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x69;
    *(uint8_t*)0x7fff001fefde = 0x70;
    *(uint8_t*)0x7fff001fefdd = 0x8f;
    *(uint8_t*)0x7fff001fefdc = 0x14;
    *(uint8_t*)0x7fff001fefdb = 0xe1;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0x7d;
    *(uint64_t*)0x7fff001fefd8 = v8808;

    // 0x1404924a5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1404924aa;

    // 0x1404924b2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1404924b6;

    // 0x103c1ae4313bdfa7: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = 0xc0;
```
