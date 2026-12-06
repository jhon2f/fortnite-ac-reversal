# Devirtualized pseudocode — chain driver_140432daf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140432daf` |
| seed | `0x5b586ba381a4f5c6` |
| insns_emulated | `3568` |
| expected_insns | `929` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048bdb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 945 |
| raw mem_writes | 6190 |
| stmts after lifting | 2177 |
| constant-only writes before fold | 1297 |
| constant-only writes after fold  | 1297 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 686 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048bdd
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3099)
    t2 = zext<?>(v3904)
    t3 = zext<?>(v3913)
    t4 = (v4766 ^ v4762)
    t5 = (v4768 * v4762)
    t6 = (v4779 >> 0x3c)
    t7 = (v4788 >> 0x20)
    t8 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
    t9 = (v4806 ^ v4804)
   t10 = (v4808 * v4804)
   t11 = (v4819 >> 0x3c)
   t12 = (v4828 >> 0x20)
   t13 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
   t14 = (v4797 ^ v4775)
   t15 = (v4844 * v4762)
   t16 = (v4837 ^ v4815)
   t17 = (v4855 * v4804)
   t18 = (v4851 ^ v4862)
   t19 = (v4873 ^ v4866)
   t20 = (v4884 ^ v4882)
   t21 = (v4886 * v4882)
   t22 = (v4897 >> 0x3c)
   t23 = (v4906 >> 0x20)
   t24 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
   t25 = (v4915 ^ v4893)
   t26 = (v4922 * v4882)
   t27 = (v4929 ^ v4862)
   t28 = (v4940 ^ v4933)
   t29 = (v4951 ^ v4949)
   t30 = (v4953 * v4949)
   t31 = (v4964 >> 0x3c)
   t32 = (v4973 >> 0x20)
   t33 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t34 = (v4942 | v4875)
   t35 = (v4982 ^ v4960)
   t36 = (v4996 * v4949)
   t37 = (v5003 ^ v4862)
   t38 = (v5014 ^ v5007)
   t39 = (v5016 | v4989)
   t40 = concat(0x0, ((v5070 == 1) ? 0x1 : 0x0))
   t41 = (v5098 ^ v5096)
   t42 = (v5100 * v5096)
   t43 = (v5111 >> 0x3c)
   t44 = (v5120 >> 0x20)
   t45 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t46 = (v5129 ^ v5107)
   t47 = (v5136 * v5096)
   t48 = (v5143 ^ v4862)
   t49 = (v5170 + v5162)
   t50 = (v5619 ^ v5617)
   t51 = (v5621 * v5617)
   t52 = (v5632 >> 0x3c)
   t53 = (v5641 >> 0x20)
   t54 = (v5643 >> (zext<64>(extract<7:0>(v5634)) & 0x3f))
   t55 = (v5650 ^ v5628)
   t56 = (v5667 * v5617)
   t57 = (v5680 ^ v5678)
   t58 = (v5682 * v5678)
   t59 = (v5693 >> 0x3c)
   t60 = (v5702 >> 0x20)
   t61 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
   t62 = (v5711 ^ v5689)
   t63 = (v5718 * v5678)
   t64 = (v5725 ^ v5674)
   t65 = (v5736 ^ v5729)
   t66 = (v5747 ^ v5745)
   t67 = (v5749 * v5745)
   t68 = (v5760 >> 0x3c)
   t69 = (v5769 >> 0x20)
   t70 = (v5771 >> (zext<64>(extract<7:0>(v5762)) & 0x3f))
   t71 = (v5778 ^ v5756)
   t72 = (v5785 * v5745)
   t73 = (v5792 ^ v5674)
   t74 = (v5805 ^ v5803)
   t75 = (v5807 * v5803)
   t76 = (v5818 >> 0x3c)
   t77 = (v5827 >> 0x20)
   t78 = (v5829 >> (zext<64>(extract<7:0>(v5820)) & 0x3f))
   t79 = (v5843 ^ v5796)
   t80 = (v5845 | v5738)
   t81 = (v5836 ^ v5814)
   t82 = (v5859 * v5803)
   t83 = (v5866 ^ v5674)
   t84 = (v5877 ^ v5870)
   t85 = (v5879 | v5852)
   t86 = concat(0x0, ((v5954 == 1) ? 0x1 : 0x0))
   t87 = (v5969 ^ v5967)
   t88 = (v5971 * v5967)
   t89 = (v5982 >> 0x3c)
   t90 = (v5991 >> 0x20)
   t91 = (v5993 >> (zext<64>(extract<7:0>(v5984)) & 0x3f))
   t92 = (v6000 ^ v5978)
   t93 = (v6007 * v5967)
   t94 = (v6014 ^ v5674)
   t95 = (v6068 + v6060)
   t96 = -(v6161)
   t97 = (v6211 & v4764)
   t98 = (v6213 + v6213)
   t99 = (v6228 + v4764)
  t100 = (v6238 - v6220)
  t101 = (v6248 >> 0x25)
  t102 = (v4764 >> 0x24)
  t103 = zext<?>(v6266)
  t104 = zext<?>(v6274)
  t105 = (v6257 & v6292)
  t106 = (v6301 & v6292)
  t107 = (v6230 & v6292)
  t108 = zext<?>(v6325)
  t109 = (v6240 - 0x1)
  t110 = (v6334 & v6292)
  t111 = concat(0x0, ((v6361 == 0) ? 0x1 : 0x0))
  t112 = zext<?>(v6373)
  t113 = zext<?>(v6382)
  t114 = zext<?>(v6385)
  t115 = zext<?>(v6396)
  t116 = zext<?>(v6412)
  t117 = zext<?>(v6438)
  t118 = (v6439 << 0x25)
  t119 = (v6383 << 0x25)
  t120 = (v6454 | v6303)
  t121 = (v6303 - v6161)
  t122 = (v6479 + v6447)
  t123 = (v6487 - v6207)
  t124 = (v6507 + v6161)
  t125 = (v6560 - v6562)
  t126 = (v6564 - v6553)
  t127 = (v6580 + v6572)
  t128 = (v6924 - v6917)
  t129 = (v6934 + v6926)
  t130 = (v7281 >> 0x3)
  t131 = (v7383 - v7381)
  t132 = (v7393 + v7385)
  t133 = (v7805 * v7803)
  t134 = (v7811 >> 0x20)
  t135 = (v7820 >> 0x3c)
  t136 = (v7813 >> (zext<64>(extract<7:0>(v7822)) & 0x3f))
  t137 = (v7829 ^ v7807)
  t138 = (v7836 * v7803)
  t139 = (v7843 ^ v7797)
  t140 = (v7854 * v7847)
  t141 = (v7860 ^ v7856)
  t142 = (v7862 * v7795)
  t143 = (v7873 * v7847)
  t144 = -(v7875)
  t145 = (v7891 * v7847)
  t146 = -(v7893)
  t147 = (v7909 * v7847)
  t148 = (v7915 ^ v7797)
  t149 = (v7917 ^ v7911)
  t150 = (v7799 * v7847)
  t151 = (v7951 - v7947)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v2805)
  t237 = extract<55:48>(v2805)
  t238 = extract<47:40>(v2805)
  t239 = extract<39:32>(v2805)
  t240 = extract<31:24>(v2805)
  t241 = extract<23:16>(v2805)
  t242 = extract<15:8>(v2805)
  t243 = extract<63:56>(v3002)
  t244 = extract<55:48>(v3002)
  t245 = extract<47:40>(v3002)
  t246 = extract<39:32>(v3002)
  t247 = extract<31:24>(v3002)
  t248 = extract<23:16>(v3002)
  t249 = extract<15:8>(v3002)
  t250 = extract<63:56>(v3042)
  t251 = extract<55:48>(v3042)
  t252 = extract<47:40>(v3042)
  t253 = extract<39:32>(v3042)
  t254 = extract<31:24>(v3042)
  t255 = extract<23:16>(v3042)
  t256 = extract<15:8>(v3042)
  t257 = extract<63:56>(v3071)
  t258 = extract<55:48>(v3071)
  t259 = extract<47:40>(v3071)
  t260 = extract<39:32>(v3071)
  t261 = extract<31:24>(v3071)
  t262 = extract<23:16>(v3071)
  t263 = extract<15:8>(v3071)
  t264 = extract<31:0>(v2059)
  t265 = extract<63:56>(v3102)
  t266 = extract<55:48>(v3102)
  t267 = extract<47:40>(v3102)
  t268 = extract<39:32>(v3102)
  t269 = extract<31:24>(v3102)
  t270 = extract<23:16>(v3102)
  t271 = extract<15:8>(v3102)
  t272 = extract<63:56>(v3097)
  t273 = extract<55:48>(v3097)
  t274 = extract<47:40>(v3097)
  t275 = extract<39:32>(v3097)
  t276 = extract<31:24>(v3097)
  t277 = extract<23:16>(v3097)
  t278 = extract<15:8>(v3097)
  t279 = (0x838ee907 - v3099)
  t280 = (v3904 + 0xa48eb2a5)
  t281 = extract<7:0>(v2059)
  t282 = extract<63:56>(v6018)
  t283 = extract<55:48>(v6018)
  t284 = extract<47:40>(v6018)
  t285 = extract<39:32>(v6018)
  t286 = extract<31:24>(v6018)
  t287 = extract<23:16>(v6018)
  t288 = extract<15:8>(v6018)
  t289 = (extract<31:0>(v6259) & 0x6e8fe3f)
  t290 = (extract<31:0>(v6250) - v6266)
  t291 = (v6310 - v6294)
  t292 = (v6274 + zext<?>(v6319))
  t293 = (v6341 - v6292)
  t294 = (v6310 - v6303)
  t295 = (v6325 - zext<?>(v6367))
  t296 = extract<31:0>((0x3747f1f + v6374))
  t297 = (v6373 + extract<31:0>(v6363))
  t298 = (v6382 | 0xf)
  t299 = (v6341 - v6303)
  t300 = (v6385 - (v6396 + zext<?>(v6406)))
  t301 = (v6412 + 0x3747f2e)
  t302 = extract<63:56>(v6461)
  t303 = extract<55:48>(v6461)
  t304 = extract<47:40>(v6461)
  t305 = extract<39:32>(v6461)
  t306 = extract<31:24>(v6461)
  t307 = extract<23:16>(v6461)
  t308 = extract<15:8>(v6461)
  t309 = extract<63:56>(v6515)
  t310 = extract<55:48>(v6515)
  t311 = extract<47:40>(v6515)
  t312 = extract<39:32>(v6515)
  t313 = extract<31:24>(v6515)
  t314 = extract<23:16>(v6515)
  t315 = extract<15:8>(v6515)
  t316 = extract<63:56>(v7632)
  t317 = extract<55:48>(v7632)
  t318 = extract<47:40>(v7632)
  t319 = extract<39:32>(v7632)
  t320 = extract<31:24>(v7632)
  t321 = extract<23:16>(v7632)
  t322 = extract<15:8>(v7632)
  t323 = extract<63:56>(v7608)
  t324 = extract<55:48>(v7608)
  t325 = extract<47:40>(v7608)
  t326 = extract<39:32>(v7608)
  t327 = extract<31:24>(v7608)
  t328 = extract<23:16>(v7608)
  t329 = extract<15:8>(v7608)
  t330 = extract<63:56>(v7630)
  t331 = extract<55:48>(v7630)
  t332 = extract<47:40>(v7630)
  t333 = extract<39:32>(v7630)
  t334 = extract<31:24>(v7630)
  t335 = extract<23:16>(v7630)
  t336 = extract<15:8>(v7630)
  t337 = extract<63:56>(v7616)
  t338 = extract<55:48>(v7616)
  t339 = extract<47:40>(v7616)
  t340 = extract<39:32>(v7616)
  t341 = extract<31:24>(v7616)
  t342 = extract<23:16>(v7616)
  t343 = extract<15:8>(v7616)
  t344 = extract<63:56>(v7648)
  t345 = extract<55:48>(v7648)
  t346 = extract<47:40>(v7648)
  t347 = extract<39:32>(v7648)
  t348 = extract<31:24>(v7648)
  t349 = extract<23:16>(v7648)
  t350 = extract<15:8>(v7648)
  t351 = extract<63:56>(v7638)
  t352 = extract<55:48>(v7638)
  t353 = extract<47:40>(v7638)
  t354 = extract<39:32>(v7638)
  t355 = extract<31:24>(v7638)
  t356 = extract<23:16>(v7638)
  t357 = extract<15:8>(v7638)
  t358 = extract<63:56>(v7646)
  t359 = extract<55:48>(v7646)
  t360 = extract<47:40>(v7646)
  t361 = extract<39:32>(v7646)
  t362 = extract<31:24>(v7646)
  t363 = extract<23:16>(v7646)
  t364 = extract<15:8>(v7646)
  t365 = extract<7:0>(v7953)
  t366 = (0x2 * extract<7:0>(v7953))
  t367 = (0x3 * extract<7:0>(v7953))
  t368 = (0x4 * extract<7:0>(v7953))
  t369 = (0x5 * extract<7:0>(v7953))
  t370 = (0x6 * extract<7:0>(v7953))
  t371 = (0x7 * extract<7:0>(v7953))
  t372 = (0x8 * extract<7:0>(v7953))
  t373 = (0x9 * extract<7:0>(v7953))
  t374 = (0xa * extract<7:0>(v7953))
  t375 = (0xb * extract<7:0>(v7953))
  t376 = (0xc * extract<7:0>(v7953))
  t377 = (0xd * extract<7:0>(v7953))
  t378 = (0xe * extract<7:0>(v7953))
  t379 = (0xf * extract<7:0>(v7953))
  t380 = (0x10 * extract<7:0>(v7953))
  t381 = (0x11 * extract<7:0>(v7953))
  t382 = (0x12 * extract<7:0>(v7953))
  t383 = (0x13 * extract<7:0>(v7953))
  t384 = (0x14 * extract<7:0>(v7953))
  t385 = (0x15 * extract<7:0>(v7953))
  t386 = (0x16 * extract<7:0>(v7953))
  t387 = (0x17 * extract<7:0>(v7953))
  t388 = (0x18 * extract<7:0>(v7953))
  t389 = (0x19 * extract<7:0>(v7953))
  t390 = (0x1a * extract<7:0>(v7953))
  t391 = (0x1b * extract<7:0>(v7953))
  t392 = (0x1c * extract<7:0>(v7953))
  t393 = (0x1d * extract<7:0>(v7953))
  t394 = (0x1e * extract<7:0>(v7953))
  t395 = (0x1f * extract<7:0>(v7953))
  t396 = (0x20 * extract<7:0>(v7953))
  t397 = (0x21 * extract<7:0>(v7953))
  t398 = (0x22 * extract<7:0>(v7953))
  t399 = (0x23 * extract<7:0>(v7953))
  t400 = (0x24 * extract<7:0>(v7953))
  t401 = (0x25 * extract<7:0>(v7953))
  t402 = (0x26 * extract<7:0>(v7953))
  t403 = (0x27 * extract<7:0>(v7953))
  t404 = (0x28 * extract<7:0>(v7953))
  t405 = (0x29 * extract<7:0>(v7953))
  t406 = (0x2a * extract<7:0>(v7953))
  t407 = (0x2b * extract<7:0>(v7953))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142c15922: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bd330c: mov rbp, rsp
    rbp = v2770;

    // 0x140bd3316: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140bd3321: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140bd332a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140bd3332: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140bd335a: mov rdi, rsi
    rdi = v2848;

    // 0x140bd337e: mov r13, rdi
    r13 = v2850;

    // 0x140bd33a2: add rsi, rcx
    rsi = v2824;

    // 0x140bd33cb: mov r11, rax
    r11 = v2960;

    // 0x140bd33d5: mov r8, rdi
    r8 = v2964;

    // 0x140bd33de: sub r8, rcx
    r8 = v2976;

    // 0x140bd33ee: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140bd33fe: add rsi, rcx
    rsi = v3015;

    // 0x140bd3401: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140bd3414: mov rbx, r11
    rbx = v2962;

    // 0x140bd3417: add rsi, r10
    rsi = v3034;

    // 0x140bd341a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140bd3422: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140bd3431: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140bd343d: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140bd3445: mov r8d, dword ptr [r12 + 0x158]
    r8 = t1;

    // 0x140bd344d: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x140bd3499: add rsi, r11
    rsi = v3132;

    // 0x140bd34c0: mov r11, rdi
    r11 = v3209;

    // 0x140bd34c6: sub r11, r15
    r11 = v3219;

    // 0x140bd34dd: add rsi, r15
    rsi = v3256;

    // 0x140bd34e4: add rsi, r12
    rsi = v3264;

    // 0x140bd3523: mov rax, r13
    rax = v2883;

    // 0x140bd3526: add r10, rsi
    r10 = v3299;

    // 0x140bd354a: mov rsi, rdi
    rsi = v3209;

    // 0x140bd3550: sub rsi, r11
    rsi = v3380;

    // 0x140bd3563: add r10, r11
    r10 = v3406;

    // 0x140bd356a: mov r13, rbx
    r13 = v3059;

    // 0x140bd356d: add r10, r15
    r10 = v3414;

    // 0x140bd35c9: mov r15, r12
    r15 = v3502;

    // 0x140bd35cc: sub r15, rbx
    r15 = v3525;

    // 0x140bd35e7: add rbx, rsi
    rbx = v3541;

    // 0x140bd35ea: add rbx, r15
    rbx = v3535;

    // 0x140bd363a: mov rsi, rax
    rsi = v3337;

    // 0x140bd3641: add r10, r11
    r10 = v3623;

    // 0x140bd3665: mov r11, rdi
    r11 = v3209;

    // 0x140bd366b: sub r11, r15
    r11 = v3704;

    // 0x140bd367e: add r10, r15
    r10 = v3730;

    // 0x140bd3681: mov rbx, r13
    rbx = v3426;

    // 0x140bd3688: add r10, r12
    r10 = v3738;

    // 0x140bd36b9: add r11, r15
    r11 = v3762;

    // 0x140bd36d9: mov rax, r14
    rax = v2902;

    // 0x140bd36e3: sub rdi, r12
    rdi = v3841;

    // 0x140bd36f6: add r11, r12
    r11 = v3867;

    // 0x140bd36fd: add r11, r15
    r11 = v3875;

    // 0x140bd370a: sub r15d, r8d
    r15 = t2;

    // 0x140bd370d: add r15d, 0xa48eb2a5
    r15 = t3;

    // 0x140bd3718: add r15d, r8d
    r15 = t1;

    // 0x140bd374d: add r14, r8
    r14 = v3936;

    // 0x140bd3785: sub r8, r12
    r8 = v4044;

    // 0x140bd3798: add r14, r12
    r14 = v4070;

    // 0x140bd37a3: add r14, r13
    r14 = v4078;

    // 0x140bd37df: add rcx, r8
    rcx = v4122;

    // 0x140bd3813: sub r13, r12
    r13 = v4219;

    // 0x140bd3826: add rcx, r12
    rcx = v4245;

    // 0x140bd3836: mov rdi, rdx
    rdi = v4263;

    // 0x140bd3847: mov rax, qword ptr [rbp - 0x68]
    rax = v3084;

    // 0x140bd384b: mov r12, rax
    r12 = v4279;

    // 0x140bd384e: xor r12, r13
    r12 = v4277;

    // 0x140bd3855: mov rcx, r12
    rcx = v4290;

    // 0x140bd385c: mov rdx, r12
    rdx = v4290;

    // 0x140bd3866: add rdi, r8
    rdi = v4271;

    // 0x140bd387e: mov r12, rax
    r12 = v4279;

    // 0x140bd3881: mov r9, rax
    r9 = v4279;

    // 0x140bd3884: xor r12, r8
    r12 = v4349;

    // 0x140bd388b: mov rcx, r12
    rcx = v4362;

    // 0x140bd3892: mov r13, r12
    r13 = v4362;

    // 0x140bd38bd: xor rax, r12
    rax = v4419;

    // 0x140bd38c4: mov rcx, rax
    rcx = v4428;

    // 0x140bd38cb: mov r13, rax
    r13 = v4428;

    // 0x140bd38dc: mov rax, qword ptr [rbp - 0x70]
    rax = v3602;

    // 0x140bd3907: mov rax, r9
    rax = v4353;

    // 0x140bd390a: xor rax, r12
    rax = v4523;

    // 0x140bd3911: mov rcx, rax
    rcx = v4534;

    // 0x140bd3918: mov r13, rax
    r13 = v4534;

    // 0x140bd392c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3568;

    // 0x140bd396b: mov rsi, r9
    rsi = v4353;

    // 0x140bd396e: xor rsi, rax
    rsi = v4641;

    // 0x140bd3975: mov rcx, rsi
    rcx = v4652;

    // 0x140bd397c: mov r9, rsi
    r9 = v4652;

    // 0x140bd39c2: mov rbx, rax
    rbx = v4742;

    // 0x140bd39d6: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3042;

    // 0x140bd39dd: mov r12, r14
    r12 = v4764;

    // 0x140bd39e0: xor r12, r11
    r12 = t4;

    // 0x140bd39e3: imul r12, r11
    r12 = t5;

    // 0x140bd39e7: mov rcx, r12
    rcx = v4775;

    // 0x140bd39ea: shr rcx, 0x3c
    rcx = t6;

    // 0x140bd39ee: mov r15, r12
    r15 = v4775;

    // 0x140bd39f1: shr r15, 0x20
    r15 = t7;

    // 0x140bd39f5: shr r15, cl
    r15 = t8;

    // 0x140bd3a02: mov rdx, r14
    rdx = v4764;

    // 0x140bd3a05: xor rdx, rax
    rdx = t9;

    // 0x140bd3a08: imul rdx, rax
    rdx = t10;

    // 0x140bd3a0c: mov rcx, rdx
    rcx = v4815;

    // 0x140bd3a0f: shr rcx, 0x3c
    rcx = t11;

    // 0x140bd3a13: mov r10, rdx
    r10 = v4815;

    // 0x140bd3a16: shr r10, 0x20
    r10 = t12;

    // 0x140bd3a1a: shr r10, cl
    r10 = t13;

    // 0x140bd3a1d: xor r15, r12
    r15 = t14;

    // 0x140bd3a20: imul r15, r11
    r15 = t15;

    // 0x140bd3a24: xor r10, rdx
    r10 = t16;

    // 0x140bd3a27: imul r10, rax
    r10 = t17;

    // 0x140bd3a2b: xor r15, r10
    r15 = t18;

    // 0x140bd3a38: xor r11, r15
    r11 = t19;

    // 0x140bd3a45: mov rdx, r14
    rdx = v4764;

    // 0x140bd3a48: xor rdx, rax
    rdx = t20;

    // 0x140bd3a4b: imul rdx, rax
    rdx = t21;

    // 0x140bd3a4f: mov rcx, rdx
    rcx = v4893;

    // 0x140bd3a52: shr rcx, 0x3c
    rcx = t22;

    // 0x140bd3a56: mov r9, rdx
    r9 = v4893;

    // 0x140bd3a59: shr r9, 0x20
    r9 = t23;

    // 0x140bd3a5d: shr r9, cl
    r9 = t24;

    // 0x140bd3a60: xor r9, rdx
    r9 = t25;

    // 0x140bd3a63: imul r9, rax
    r9 = t26;

    // 0x140bd3a67: xor r9, r10
    r9 = t27;

    // 0x140bd3a74: xor r15, r9
    r15 = t28;

    // 0x140bd3a81: mov rdx, r14
    rdx = v4764;

    // 0x140bd3a84: xor rdx, rax
    rdx = t29;

    // 0x140bd3a87: imul rdx, rax
    rdx = t30;

    // 0x140bd3a8b: mov rcx, rdx
    rcx = v4960;

    // 0x140bd3a8e: shr rcx, 0x3c
    rcx = t31;

    // 0x140bd3a92: mov r9, rdx
    r9 = v4960;

    // 0x140bd3a95: shr r9, 0x20
    r9 = t32;

    // 0x140bd3a99: shr r9, cl
    r9 = t33;

    // 0x140bd3a9c: or r15, r11
    r15 = t34;

    // 0x140bd3a9f: xor r9, rdx
    r9 = t35;

    // 0x140bd3aa2: imul r9, rax
    r9 = t36;

    // 0x140bd3aa6: xor r9, r10
    r9 = t37;

    // 0x140bd3ab3: xor rax, r9
    rax = t38;

    // 0x140bd3aba: mov r13, qword ptr [rbp - 0x30]
    r13 = v2820;

    // 0x140bd3ac1: mov rdx, qword ptr [rbp - 8]
    rdx = v3657;

    // 0x140bd3ad5: sub r11, r8
    r11 = v5051;

    // 0x140bd3adc: or rax, r15
    rax = t39;

    // 0x140bd3ae4: sete al
    rax = t40;

    // 0x140bd3ae9: mov rsi, rax
    rsi = v5076;

    // 0x140bd3afa: mov rdx, r14
    rdx = v4764;

    // 0x140bd3afd: xor rdx, rax
    rdx = t41;

    // 0x140bd3b00: imul rdx, rax
    rdx = t42;

    // 0x140bd3b04: mov rcx, rdx
    rcx = v5107;

    // 0x140bd3b07: shr rcx, 0x3c
    rcx = t43;

    // 0x140bd3b0b: mov r9, rdx
    r9 = v5107;

    // 0x140bd3b0e: shr r9, 0x20
    r9 = t44;

    // 0x140bd3b12: shr r9, cl
    r9 = t45;

    // 0x140bd3b15: xor r9, rdx
    r9 = t46;

    // 0x140bd3b18: imul r9, rax
    r9 = t47;

    // 0x140bd3b1c: xor r9, r10
    r9 = t48;

    // 0x140bd3b1f: add r11, r8
    r11 = v5023;

    // 0x140bd3b22: sub r9, r11
    r9 = v5147;

    // 0x140bd3b2f: add rdi, r9
    rdi = t49;

    // 0x140bd3b40: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3117;

    // 0x140bd3b44: mov rdx, rbx
    rdx = v5186;

    // 0x140bd3b47: xor rdx, rax
    rdx = v5184;

    // 0x140bd3b4e: mov rcx, rdx
    rcx = v5197;

    // 0x140bd3b55: mov r12, rdx
    r12 = v5197;

    // 0x140bd3b5f: add rdi, r11
    rdi = v5154;

    // 0x140bd3b73: mov r8, rbx
    r8 = v5186;

    // 0x140bd3b76: xor r8, rax
    r8 = v5245;

    // 0x140bd3b7d: mov rcx, r8
    rcx = v5256;

    // 0x140bd3b84: mov rdx, r8
    rdx = v5256;

    // 0x140bd3b95: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3835;

    // 0x140bd3ba8: sub r15, rdi
    r15 = v5307;

    // 0x140bd3bd7: mov r9, rbx
    r9 = v5186;

    // 0x140bd3bda: xor r9, rax
    r9 = v5360;

    // 0x140bd3be1: mov rcx, r9
    rcx = v5371;

    // 0x140bd3be8: mov r11, r9
    r11 = v5371;

    // 0x140bd3c1b: mov r11, rbx
    r11 = v5186;

    // 0x140bd3c1e: xor r11, r9
    r11 = v5444;

    // 0x140bd3c25: mov rcx, r11
    rcx = v5455;

    // 0x140bd3c2c: mov r12, r11
    r12 = v5455;

    // 0x140bd3c64: mov r9, rbx
    r9 = v5186;

    // 0x140bd3c67: xor r9, rax
    r9 = v5523;

    // 0x140bd3c6e: mov rcx, r9
    rcx = v5534;

    // 0x140bd3c75: mov r11, r9
    r11 = v5534;

    // 0x140bd3c90: mov r8, r11
    r8 = v5581;

    // 0x140bd3c93: sub r8, rdi
    r8 = v5599;

    // 0x140bd3c96: sub r8, r15
    r8 = v5601;

    // 0x140bd3ca3: mov r11, r14
    r11 = v4764;

    // 0x140bd3ca6: xor r11, r9
    r11 = t50;

    // 0x140bd3ca9: imul r11, r9
    r11 = t51;

    // 0x140bd3cad: mov rcx, r11
    rcx = v5628;

    // 0x140bd3cb0: shr rcx, 0x3c
    rcx = t52;

    // 0x140bd3cb4: mov rdx, r11
    rdx = v5628;

    // 0x140bd3cb7: shr rdx, 0x20
    rdx = t53;

    // 0x140bd3cbb: shr rdx, cl
    rdx = t54;

    // 0x140bd3ccb: xor rdx, r11
    rdx = t55;

    // 0x140bd3cce: imul rdx, r9
    rdx = t56;

    // 0x140bd3cdc: mov r9, r14
    r9 = v4764;

    // 0x140bd3cdf: xor r9, r8
    r9 = t57;

    // 0x140bd3ce2: imul r9, r8
    r9 = t58;

    // 0x140bd3ce6: mov rcx, r9
    rcx = v5689;

    // 0x140bd3ce9: shr rcx, 0x3c
    rcx = t59;

    // 0x140bd3ced: mov r11, r9
    r11 = v5689;

    // 0x140bd3cf0: shr r11, 0x20
    r11 = t60;

    // 0x140bd3cf4: shr r11, cl
    r11 = t61;

    // 0x140bd3cf7: xor r11, r9
    r11 = t62;

    // 0x140bd3cfa: imul r11, r8
    r11 = t63;

    // 0x140bd3cfe: xor r11, rdx
    r11 = t64;

    // 0x140bd3d0b: xor r8, r11
    r8 = t65;

    // 0x140bd3d18: mov r12, r14
    r12 = v4764;

    // 0x140bd3d1b: xor r12, r9
    r12 = t66;

    // 0x140bd3d1e: imul r12, r9
    r12 = t67;

    // 0x140bd3d22: mov rcx, r12
    rcx = v5756;

    // 0x140bd3d25: shr rcx, 0x3c
    rcx = t68;

    // 0x140bd3d29: mov r11, r12
    r11 = v5756;

    // 0x140bd3d2c: shr r11, 0x20
    r11 = t69;

    // 0x140bd3d30: shr r11, cl
    r11 = t70;

    // 0x140bd3d33: xor r11, r12
    r11 = t71;

    // 0x140bd3d36: imul r11, r9
    r11 = t72;

    // 0x140bd3d3a: xor r11, rdx
    r11 = t73;

    // 0x140bd3d47: mov r12, r14
    r12 = v4764;

    // 0x140bd3d4a: xor r12, r9
    r12 = t74;

    // 0x140bd3d4d: imul r12, r9
    r12 = t75;

    // 0x140bd3d51: mov rcx, r12
    rcx = v5814;

    // 0x140bd3d54: shr rcx, 0x3c
    rcx = t76;

    // 0x140bd3d58: mov r13, r12
    r13 = v5814;

    // 0x140bd3d5b: shr r13, 0x20
    r13 = t77;

    // 0x140bd3d5f: shr r13, cl
    r13 = t78;

    // 0x140bd3d6c: xor rcx, r11
    rcx = t79;

    // 0x140bd3d6f: or rcx, r8
    rcx = t80;

    // 0x140bd3d72: xor r13, r12
    r13 = t81;

    // 0x140bd3d75: imul r13, r9
    r13 = t82;

    // 0x140bd3d79: xor r13, rdx
    r13 = t83;

    // 0x140bd3d86: xor r9, r13
    r9 = t84;

    // 0x140bd3d94: mov r13, qword ptr [rbp - 0x18]
    r13 = v3746;

    // 0x140bd3da3: add r8, rdi
    r8 = v5226;

    // 0x140bd3db0: sub r11, r8
    r11 = v5922;

    // 0x140bd3dc2: or r9, rcx
    r9 = t85;

    // 0x140bd3dca: sete bl
    rbx = t86;

    // 0x140bd3dda: mov rax, r14
    rax = v4764;

    // 0x140bd3ddd: xor rax, r9
    rax = t87;

    // 0x140bd3de0: imul rax, r9
    rax = t88;

    // 0x140bd3de4: mov rcx, rax
    rcx = v5978;

    // 0x140bd3de7: shr rcx, 0x3c
    rcx = t89;

    // 0x140bd3deb: mov r13, rax
    r13 = v5978;

    // 0x140bd3dee: shr r13, 0x20
    r13 = t90;

    // 0x140bd3df2: shr r13, cl
    r13 = t91;

    // 0x140bd3df5: xor r13, rax
    r13 = t92;

    // 0x140bd3df8: imul r13, r9
    r13 = t93;

    // 0x140bd3dfc: xor r13, rdx
    r13 = t94;

    // 0x140bd3e06: sub r13, rdi
    r13 = v6018;

    // 0x140bd3e09: sub r13, r15
    r13 = v6036;

    // 0x140bd3e0c: sub r13, rsi
    r13 = v6044;

    // 0x140bd3e0f: sub r13, r11
    r13 = v6052;

    // 0x140bd3e1c: add rax, r13
    rax = t95;

    // 0x140bd3e1f: add r8, qword ptr [rbp - 0x88]
    r8 = v2792;

    // 0x140bd3e26: add r8, r11
    r8 = v6078;

    // 0x140bd3e41: add rcx, rax
    rcx = v6096;

    // 0x140bd3e48: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4725;

    // 0x140bd3e4f: or r11, qword ptr [rbp - 0x28]
    r11 = v6138;

    // 0x140bd3e5a: or r11, qword ptr [rbp - 0x38]
    r11 = v6147;

    // 0x140bd3e5e: mov r15, qword ptr [rbp - 0x50]
    r15 = v2805;

    // 0x140bd3e62: mov rax, qword ptr [rbp - 0x10]
    rax = v3117;

    // 0x140bd3e66: sub rax, r15
    rax = t96;

    // 0x140bd3e69: mov rcx, qword ptr [rbp - 8]
    rcx = v5076;

    // 0x140bd3e6d: or rcx, qword ptr [rbp - 0x20]
    rcx = v5033;

    // 0x140bd3e75: or r11, rcx
    r11 = v6154;

    // 0x140bd3e78: or r11, r10
    r11 = v6193;

    // 0x140bd3e7b: imul r11, rax
    r11 = v6165;

    // 0x140bd3e89: and rax, r14
    rax = t97;

    // 0x140bd3e8c: add rax, rax
    rax = t98;

    // 0x140bd3e99: add r8, r14
    r8 = t99;

    // 0x140bd3e9c: mov rdx, r8
    rdx = v6230;

    // 0x140bd3e9f: sub rdx, rax
    rdx = t100;

    // 0x140bd3ea2: mov rax, r14
    rax = v4764;

    // 0x140bd3ea5: shr rax, 0x25
    rax = t101;

    // 0x140bd3ea9: mov r9, r14
    r9 = v4764;

    // 0x140bd3eac: shr r14, 0x24
    r14 = t102;

    // 0x140bd3eb0: and r14d, 0x6e8fe3f
    r14 = t103;

    // 0x140bd3eb7: sub eax, r14d
    rax = t104;

    // 0x140bd3eba: or rbx, r12
    rbx = v5932;

    // 0x140bd3ebd: mov r12, rbx
    r12 = v6283;

    // 0x140bd3eca: and r9, r10
    r9 = t105;

    // 0x140bd3ecd: mov rcx, rdx
    rcx = v6240;

    // 0x140bd3ed0: and rcx, r10
    rcx = t106;

    // 0x140bd3ed3: and r8, r10
    r8 = t107;

    // 0x140bd3ed9: adc eax, 0
    rax = t108;

    // 0x140bd3edc: dec rdx
    rdx = t109;

    // 0x140bd3edf: and rdx, r10
    rdx = t110;

    // 0x140bd3ee7: setne bl
    rbx = t111;

    // 0x140bd3eed: sbb eax, 0
    rax = t112;

    // 0x140bd3ef0: lea r8d, [rax + 0x3747f1f]
    r8 = t113;

    // 0x140bd3ef7: add eax, ebx
    rax = t114;

    // 0x140bd3ef9: mov ebx, r8d
    rbx = t113;

    // 0x140bd3efc: or ebx, 0xf
    rbx = t115;

    // 0x140bd3f02: sbb eax, ebx
    rax = t116;

    // 0x140bd3f0e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4319;

    // 0x140bd3f12: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4101;

    // 0x140bd3f1d: add eax, 0x3747f2e
    rax = t117;

    // 0x140bd3f22: shl rax, 0x25
    rax = t118;

    // 0x140bd3f26: shl r8, 0x25
    r8 = t119;

    // 0x140bd3f2a: or r8, rcx
    r8 = t120;

    // 0x140bd3f31: sub rcx, r15
    rcx = t121;

    // 0x140bd3f34: add rcx, rax
    rcx = t122;

    // 0x140bd3f37: sub rcx, r11
    rcx = t123;

    // 0x140bd3f3e: add rcx, r11
    rcx = v6207;

    // 0x140bd3f41: add rcx, r15
    rcx = t124;

    // 0x140bd3f44: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x140bd3f48: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6119;

    // 0x140bd3f5d: mov r14, qword ptr [rbp - 0x30]
    r14 = v2820;

    // 0x140bd3f64: mov rax, qword ptr [rbp - 0x58]
    rax = v3002;

    // 0x140bd3f68: mov r8, qword ptr [rbp - 0x60]
    r8 = v2818;

    // 0x140bd3f6c: sub rax, r8
    rax = t125;

    // 0x140bd3f6f: sub rax, rcx
    rax = t126;

    // 0x140bd3f7c: add rdx, rax
    rdx = t127;

    // 0x140bd3f7f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4742;

    // 0x140bd3f86: mov r9, r10
    r9 = v6590;

    // 0x140bd3f9a: lea r15, [rcx + r9]
    r15 = v6553;

    // 0x140bd3fc6: add rax, rsi
    rax = v6633;

    // 0x140bd3fd2: sub rsi, rax
    rsi = v6629;

    // 0x140bd3fdf: add rax, rsi
    rax = v6666;

    // 0x140bd3feb: sub rsi, rax
    rsi = v6658;

    // 0x140bd3ff8: add r11, rsi
    r11 = v6699;

    // 0x140bd3ffb: mov rax, qword ptr [rbp - 0x28]
    rax = v5317;

    // 0x140bd4007: sub rsi, r11
    rsi = v6691;

    // 0x140bd4014: add rbx, rsi
    rbx = v6734;

    // 0x140bd4017: mov r13, qword ptr [rbp - 0x90]
    r13 = v5563;

    // 0x140bd4026: or r13, rax
    r13 = v6709;

    // 0x140bd4039: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6175;

    // 0x140bd4041: sub rax, rdi
    rax = v6777;

    // 0x140bd4051: sub rdx, rdi
    rdx = v6582;

    // 0x140bd4054: sub rdx, r9
    rdx = v6809;

    // 0x140bd405a: add rcx, r9
    rcx = v6825;

    // 0x140bd405d: add rcx, rdi
    rcx = v6833;

    // 0x140bd4064: sub rdx, r15
    rdx = v6817;

    // 0x140bd4067: add rcx, r15
    rcx = v6841;

    // 0x140bd407f: add rax, rdx
    rax = v6871;

    // 0x140bd4082: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x140bd4097: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3071;

    // 0x140bd409e: sub rdx, rax
    rdx = t128;

    // 0x140bd40ab: add rcx, rdx
    rcx = t129;

    // 0x140bd40ae: mov rdx, r10
    rdx = v6590;

    // 0x140bd40c2: add rax, rdx
    rax = v6917;

    // 0x140bd40e9: sub rdi, r9
    rdi = v6998;

    // 0x140bd40f9: sub rcx, r9
    rcx = v6936;

    // 0x140bd40fc: sub rcx, rdx
    rcx = v7024;

    // 0x140bd40ff: add r9, rax
    r9 = v6959;

    // 0x140bd4106: sub rcx, r15
    rcx = v7032;

    // 0x140bd4109: add r9, r15
    r9 = v7040;

    // 0x140bd411d: add rax, rcx
    rax = v7070;

    // 0x140bd4127: mov r14, r8
    r14 = v6902;

    // 0x140bd412a: mov r15, qword ptr [rbp - 0x80]
    r15 = v3102;

    // 0x140bd412e: mov rcx, r10
    rcx = v6590;

    // 0x140bd4143: mov r9, qword ptr [rbp - 0x68]
    r9 = v3084;

    // 0x140bd4147: mov r12, qword ptr [rbp - 0x70]
    r12 = v3602;

    // 0x140bd414b: add r9, r12
    r9 = v7119;

    // 0x140bd4152: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3464;

    // 0x140bd4159: mov rdx, r11
    rdx = v7133;

    // 0x140bd415c: sub rdx, rcx
    rdx = v7135;

    // 0x140bd4163: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3502;

    // 0x140bd416a: mov rdi, r8
    rdi = v7149;

    // 0x140bd416d: sub rdi, rcx
    rdi = v7151;

    // 0x140bd4170: sub rdi, rdx
    rdi = v7153;

    // 0x140bd4173: sub r9, rcx
    r9 = v7121;

    // 0x140bd4176: sub r9, rdx
    r9 = v7169;

    // 0x140bd4179: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3541;

    // 0x140bd4180: add rcx, rbx
    rcx = v7185;

    // 0x140bd4183: add rcx, rdx
    rcx = v7145;

    // 0x140bd418a: sub r9, rdi
    r9 = v7177;

    // 0x140bd418d: add rcx, rdi
    rcx = v7203;

    // 0x140bd4190: mov r10, qword ptr [rbp - 0x38]
    r10 = v6290;

    // 0x140bd4198: add rcx, r9
    rcx = v7225;

    // 0x140bd41a2: mov rdx, r15
    rdx = v7107;

    // 0x140bd41a5: sub r11, r15
    r11 = v7133;

    // 0x140bd41ad: mov r9, r8
    r9 = v7149;

    // 0x140bd41b0: sub r9, r15
    r9 = v7262;

    // 0x140bd41b3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x140bd41ba: mov r8, qword ptr [rbp - 0x48]
    r8 = v6461;

    // 0x140bd41be: shr r8, cl
    r8 = t130;

    // 0x140bd41c1: sub r9, r11
    r9 = v7264;

    // 0x140bd41c8: add r8, r12
    r8 = v7283;

    // 0x140bd41cb: sub r8, r15
    r8 = v7302;

    // 0x140bd41ce: sub r8, r11
    r8 = v7310;

    // 0x140bd41d1: sub r8, r9
    r8 = v7318;

    // 0x140bd41d8: add rdx, rbx
    rdx = v7185;

    // 0x140bd41db: add rdx, r11
    rdx = v7258;

    // 0x140bd41de: add rdx, r9
    rdx = v7298;

    // 0x140bd41e1: add rdx, r8
    rdx = v7334;

    // 0x140bd41eb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5581;

    // 0x140bd41ef: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6018;

    // 0x140bd41f6: sub rdi, rdx
    rdi = t131;

    // 0x140bd4203: add rcx, rdi
    rcx = t132;

    // 0x140bd420d: mov rdi, rdx
    rdi = v7403;

    // 0x140bd421d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5960;

    // 0x140bd4228: add rdx, rcx
    rdx = v7415;

    // 0x140bd4232: mov r8, qword ptr [rbp - 0x50]
    r8 = v6746;

    // 0x140bd4236: sub rsi, r8
    rsi = v6726;

    // 0x140bd4243: add rcx, rsi
    rcx = v7458;

    // 0x140bd424e: sub rsi, rcx
    rsi = v7450;

    // 0x140bd425b: add rdx, rsi
    rdx = v7480;

    // 0x140bd4262: add rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x140bd4266: add rax, qword ptr [rbp - 0x20]
    rax = v7494;

    // 0x140bd426a: add rax, qword ptr [rbp - 8]
    rax = v7502;

    // 0x140bd426e: add rax, qword ptr [rbp - 0x58]
    rax = v7510;

    // 0x140bd4272: add rax, r8
    rax = v7518;

    // 0x140bd4275: add rax, rcx
    rax = v7526;

    // 0x140bd4278: add rax, rdx
    rax = v7534;

    // 0x140bd428c: mov r12, r14
    r12 = v7101;

    // 0x140bd4296: pop rbp
    rbp = v2057;

    // 0x1403dd6a6: mov rsp, r12
    rsp = v7568;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6515;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6894;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7082;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7229;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7362;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7626;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7602;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7596;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t1;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3097;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v7797;

    // 0x1401c0827: imul r8, rdx
    r8 = t133;

    // 0x1401c082b: mov r13, r8
    r13 = v7807;

    // 0x1401c082e: shr r13, 0x20
    r13 = t134;

    // 0x1401c0832: mov rcx, r8
    rcx = v7807;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t135;

    // 0x1401c0839: shr r13, cl
    r13 = t136;

    // 0x1401c083c: xor r13, r8
    r13 = t137;

    // 0x1401c083f: imul r13, rdx
    r13 = t138;

    // 0x1401c0843: xor r13, rbx
    r13 = t139;

    // 0x1401c0850: imul rcx, r13
    rcx = t140;

    // 0x1401c085e: xor r14, rcx
    r14 = t141;

    // 0x1401c0861: imul r14, rax
    r14 = t142;

    // 0x1401c086f: imul rax, r13
    rax = t143;

    // 0x1401c087a: neg rax
    rax = t144;

    // 0x1401c088b: imul rax, r13
    rax = t145;

    // 0x1401c0896: neg rax
    rax = t146;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t147;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t148;

    // 0x1401c08b8: xor rbp, rax
    rbp = t149;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7889;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t150;

    // 0x1401c08d0: sub rax, r12
    rax = t151;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7924;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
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
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140432dc6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142c15933: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142c15944: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bd330b: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bd331a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0x51;
    *(uint8_t*)0x7fff001fedad = 0x51;
    *(uint8_t*)0x7fff001fedac = 0xd0;
    *(uint8_t*)0x7fff001fedab = 0x53;
    *(uint8_t*)0x7fff001fedaa = 0x17;
    *(uint8_t*)0x7fff001feda9 = 0xf4;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140bd3326: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t236;
    *(uint8_t*)0x7fff001fede6 = t237;
    *(uint8_t*)0x7fff001fede5 = t238;
    *(uint8_t*)0x7fff001fede4 = t239;
    *(uint8_t*)0x7fff001fede3 = t240;
    *(uint8_t*)0x7fff001fede2 = t241;
    *(uint8_t*)0x7fff001fede1 = t242;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140bd3353: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc55b7a0451de573e;

    // 0x140bd338e: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5300272eff30eee4;

    // 0x140bd33c5: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x3eca2e9ad6b44616;

    // 0x140bd33f3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t243;
    *(uint8_t*)0x7fff001fedde = t244;
    *(uint8_t*)0x7fff001feddd = t245;
    *(uint8_t*)0x7fff001feddc = t246;
    *(uint8_t*)0x7fff001feddb = t247;
    *(uint8_t*)0x7fff001fedda = t248;
    *(uint8_t*)0x7fff001fedd9 = t249;
    *(uint64_t*)0x7fff001fedd8 = v3002;

    // 0x140bd33fa: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x140bd3409: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t250;
    *(uint8_t*)0x7fff001fed7e = t251;
    *(uint8_t*)0x7fff001fed7d = t252;
    *(uint8_t*)0x7fff001fed7c = t253;
    *(uint8_t*)0x7fff001fed7b = t254;
    *(uint8_t*)0x7fff001fed7a = t255;
    *(uint8_t*)0x7fff001fed79 = t256;
    *(uint64_t*)0x7fff001fed78 = v3042;

    // 0x140bd342a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t257;
    *(uint8_t*)0x7fff001fed46 = t258;
    *(uint8_t*)0x7fff001fed45 = t259;
    *(uint8_t*)0x7fff001fed44 = t260;
    *(uint8_t*)0x7fff001fed43 = t261;
    *(uint8_t*)0x7fff001fed42 = t262;
    *(uint8_t*)0x7fff001fed41 = t263;
    *(uint64_t*)0x7fff001fed40 = v3071;

    // 0x140bd3439: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3084;

    // 0x140bd3445: mov r8d, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t264;

    // 0x140bd3455: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t265;
    *(uint8_t*)0x7fff001fedb6 = t266;
    *(uint8_t*)0x7fff001fedb5 = t267;
    *(uint8_t*)0x7fff001fedb4 = t268;
    *(uint8_t*)0x7fff001fedb3 = t269;
    *(uint8_t*)0x7fff001fedb2 = t270;
    *(uint8_t*)0x7fff001fedb1 = t271;
    *(uint64_t*)0x7fff001fedb0 = v3102;

    // 0x140bd3467: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3117;

    // 0x140bd34c9: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140bd34f1: mov qword ptr [r11 + rsi], r10
    *(uint8_t*)0x7fff001ff03f = t272;
    *(uint8_t*)0x7fff001ff03e = t273;
    *(uint8_t*)0x7fff001ff03d = t274;
    *(uint8_t*)0x7fff001ff03c = t275;
    *(uint8_t*)0x7fff001ff03b = t276;
    *(uint8_t*)0x7fff001ff03a = t277;
    *(uint8_t*)0x7fff001ff039 = t278;
    *(uint64_t*)0x7fff001ff038 = v3097;

    // 0x140bd359a: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x57;
    *(uint8_t*)0x7fff001fed56 = 0x5;
    *(uint8_t*)0x7fff001fed55 = 0x7d;
    *(uint8_t*)0x7fff001fed54 = 0x3d;
    *(uint8_t*)0x7fff001fed53 = 0xa0;
    *(uint8_t*)0x7fff001fed52 = 0xc3;
    *(uint8_t*)0x7fff001fed51 = 0x8d;
    *(uint64_t*)0x7fff001fed50 = v3464;

    // 0x140bd35be: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x4f;
    *(uint8_t*)0x7fff001fed4e = 0x9e;
    *(uint8_t*)0x7fff001fed4d = 0xf3;
    *(uint8_t*)0x7fff001fed4c = 0x6f;
    *(uint8_t*)0x7fff001fed4b = 0x57;
    *(uint8_t*)0x7fff001fed4a = 0xd3;
    *(uint8_t*)0x7fff001fed49 = 0x8e;
    *(uint64_t*)0x7fff001fed48 = v3502;

    // 0x140bd35e0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3541;

    // 0x140bd35ed: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3568;

    // 0x140bd35fb: mov qword ptr [r15 + r10], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3568;

    // 0x140bd360c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3602;

    // 0x140bd370a: sub r15d, r8d
    *(bytes<0>*)<sym> = t279;

    // 0x140bd370d: add r15d, 0xa48eb2a5
    *(bytes<0>*)<sym> = t280;

    // 0x140bd3749: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3657;

    // 0x140bd3771: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3835;

    // 0x140bd379f: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3746;

    // 0x140bd37a6: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xe6;
    *(uint8_t*)0x7fff001fed6e = 0xc3;
    *(uint8_t*)0x7fff001fed6d = 0x4c;
    *(uint8_t*)0x7fff001fed6c = 0x6a;
    *(uint8_t*)0x7fff001fed6b = 0xbd;
    *(uint8_t*)0x7fff001fed6a = 0xa3;
    *(uint8_t*)0x7fff001fed69 = 0x7;
    *(uint64_t*)0x7fff001fed68 = v4101;

    // 0x140bd37c7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x10;
    *(uint8_t*)0x7fff001fee06 = 0xb6;
    *(uint8_t*)0x7fff001fee05 = 0x9;
    *(uint8_t*)0x7fff001fee04 = 0x8b;
    *(uint8_t*)0x7fff001fee03 = 0xd;
    *(uint8_t*)0x7fff001fee02 = 0xdd;
    *(uint8_t*)0x7fff001fee01 = 0x92;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x140bd3869: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4319;

    // 0x140bd38e0: add qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t265;
    *(uint8_t*)0x7fff001fedb6 = t266;
    *(uint8_t*)0x7fff001fedb5 = t267;
    *(uint8_t*)0x7fff001fedb4 = t268;
    *(uint8_t*)0x7fff001fedb3 = t269;
    *(uint8_t*)0x7fff001fedb2 = t270;
    *(uint8_t*)0x7fff001fedb1 = t271;
    *(uint64_t*)0x7fff001fedb0 = v3102;

    // 0x140bd38f9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4510;

    // 0x140bd3930: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4565;

    // 0x140bd3950: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4612;

    // 0x140bd3990: mov dword ptr [rcx + r11], r15d
    *(uint8_t*)0x7fff001ff023 = t226;
    *(uint8_t*)0x7fff001ff022 = t227;
    *(uint8_t*)0x7fff001ff021 = t228;
    *(uint8_t*)0x7fff001ff020 = t281;
    *(uint32_t*)0x7fff001ff020 = v3099;

    // 0x140bd39aa: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe54e5957a534650d;

    // 0x140bd39b0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4725;

    // 0x140bd39c5: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4742;

    // 0x140bd3ac7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5033;

    // 0x140bd3aec: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5076;

    // 0x140bd3bae: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5317;

    // 0x140bd3bc6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x642c0230c0c77d6;

    // 0x140bd3c0b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9007e151f087531d;

    // 0x140bd3c4a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x866a5db7b74dcc2f;

    // 0x140bd3c8c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xea;
    *(uint8_t*)0x7fff001fedf6 = 0x35;
    *(uint8_t*)0x7fff001fedf5 = 0xc;
    *(uint8_t*)0x7fff001fedf4 = 0x10;
    *(uint8_t*)0x7fff001fedf3 = 0xb0;
    *(uint8_t*)0x7fff001fedf2 = 0x61;
    *(uint8_t*)0x7fff001fedf1 = 0x85;
    *(uint64_t*)0x7fff001fedf0 = v5581;

    // 0x140bd3d89: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5563;

    // 0x140bd3dbb: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5932;

    // 0x140bd3dff: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t282;
    *(uint8_t*)0x7fff001fed86 = t283;
    *(uint8_t*)0x7fff001fed85 = t284;
    *(uint8_t*)0x7fff001fed84 = t285;
    *(uint8_t*)0x7fff001fed83 = t286;
    *(uint8_t*)0x7fff001fed82 = t287;
    *(uint8_t*)0x7fff001fed81 = t288;
    *(uint64_t*)0x7fff001fed80 = v6018;

    // 0x140bd3e36: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5960;

    // 0x140bd3e44: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x56;
    *(uint8_t*)0x7fff001fee1e = 0x39;
    *(uint8_t*)0x7fff001fee1d = 0x9d;
    *(uint8_t*)0x7fff001fee1c = 0xdb;
    *(uint8_t*)0x7fff001fee1b = 0x39;
    *(uint8_t*)0x7fff001fee1a = 0xd2;
    *(uint8_t*)0x7fff001fee19 = 0x3c;
    *(uint64_t*)0x7fff001fee18 = v6119;

    // 0x140bd3e71: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6175;

    // 0x140bd3eb0: and r14d, 0x6e8fe3f
    *(bytes<0>*)<sym> = t289;

    // 0x140bd3eb7: sub eax, r14d
    *(bytes<0>*)<sym> = t290;

    // 0x140bd3ed6: cmp r8, r9
    *(bytes<0>*)<sym> = t291;

    // 0x140bd3ed9: adc eax, 0
    *(bytes<0>*)<sym> = t292;

    // 0x140bd3ee4: cmp rdx, r10
    *(bytes<0>*)<sym> = t293;

    // 0x140bd3eea: cmp r8, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x140bd3eed: sbb eax, 0
    *(bytes<0>*)<sym> = t295;

    // 0x140bd3ef0: lea r8d, [rax + 0x3747f1f]
    *(bytes<0>*)<sym> = t296;

    // 0x140bd3ef7: add eax, ebx
    *(bytes<0>*)<sym> = t297;

    // 0x140bd3efc: or ebx, 0xf
    *(bytes<0>*)<sym> = t298;

    // 0x140bd3eff: cmp rdx, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x140bd3f02: sbb eax, ebx
    *(bytes<0>*)<sym> = t300;

    // 0x140bd3f19: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6423;

    // 0x140bd3f1d: add eax, 0x3747f2e
    *(bytes<0>*)<sym> = t301;

    // 0x140bd3f2d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t302;
    *(uint8_t*)0x7fff001fedee = t303;
    *(uint8_t*)0x7fff001feded = t304;
    *(uint8_t*)0x7fff001fedec = t305;
    *(uint8_t*)0x7fff001fedeb = t306;
    *(uint8_t*)0x7fff001fedea = t307;
    *(uint8_t*)0x7fff001fede9 = t308;
    *(uint64_t*)0x7fff001fede8 = v6461;

    // 0x140bd3f4c: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0x56;
    *(uint8_t*)0x7fff001fee46 = 0x39;
    *(uint8_t*)0x7fff001fee45 = 0x9d;
    *(uint8_t*)0x7fff001fee44 = 0xdb;
    *(uint8_t*)0x7fff001fee43 = 0x39;
    *(uint8_t*)0x7fff001fee42 = 0xd2;
    *(uint8_t*)0x7fff001fee41 = 0x3c;
    *(uint64_t*)0x7fff001fee40 = v6525;

    // 0x140bd3f4f: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
    *(uint64_t*)0x7fff001fee48 = v6515;

    // 0x140bd3fce: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6643;

    // 0x140bd3fe7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6676;

    // 0x140bd4003: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6711;

    // 0x140bd4022: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6746;

    // 0x140bd4077: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6290;

    // 0x140bd4086: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x24;
    *(uint8_t*)0x7fff001fee71 = 0x7b;
    *(uint64_t*)0x7fff001fee70 = v6894;

    // 0x140bd4120: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0xb0;
    *(uint8_t*)0x7fff001fef2e = 0x5c;
    *(uint8_t*)0x7fff001fef2d = 0xdf;
    *(uint8_t*)0x7fff001fef2c = 0xb1;
    *(uint8_t*)0x7fff001fef2b = 0xdf;
    *(uint8_t*)0x7fff001fef2a = 0xb6;
    *(uint8_t*)0x7fff001fef29 = 0x5;
    *(uint64_t*)0x7fff001fef28 = v7082;

    // 0x140bd419b: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7229;

    // 0x140bd41e4: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7362;

    // 0x140bd422b: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7429;

    // 0x1403dd6a9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1403dd6ae;

    // 0x1403dd6b6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x1403dd6ba;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t316;
    *(uint8_t*)0x7fff001feff6 = t317;
    *(uint8_t*)0x7fff001feff5 = t318;
    *(uint8_t*)0x7fff001feff4 = t319;
    *(uint8_t*)0x7fff001feff3 = t320;
    *(uint8_t*)0x7fff001feff2 = t321;
    *(uint8_t*)0x7fff001feff1 = t322;
    *(uint64_t*)0x7fff001feff0 = v7632;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t323;
    *(uint8_t*)0x7fff001fefee = t324;
    *(uint8_t*)0x7fff001fefed = t325;
    *(uint8_t*)0x7fff001fefec = t326;
    *(uint8_t*)0x7fff001fefeb = t327;
    *(uint8_t*)0x7fff001fefea = t328;
    *(uint8_t*)0x7fff001fefe9 = t329;
    *(uint64_t*)0x7fff001fefe8 = v7608;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t330;
    *(uint8_t*)0x7fff001fefe6 = t331;
    *(uint8_t*)0x7fff001fefe5 = t332;
    *(uint8_t*)0x7fff001fefe4 = t333;
    *(uint8_t*)0x7fff001fefe3 = t334;
    *(uint8_t*)0x7fff001fefe2 = t335;
    *(uint8_t*)0x7fff001fefe1 = t336;
    *(uint64_t*)0x7fff001fefe0 = v7630;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7606;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t337;
    *(uint8_t*)0x7fff001fefd6 = t338;
    *(uint8_t*)0x7fff001fefd5 = t339;
    *(uint8_t*)0x7fff001fefd4 = t340;
    *(uint8_t*)0x7fff001fefd3 = t341;
    *(uint8_t*)0x7fff001fefd2 = t342;
    *(uint8_t*)0x7fff001fefd1 = t343;
    *(uint64_t*)0x7fff001fefd0 = v7616;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t344;
    *(uint8_t*)0x7fff001fefce = t345;
    *(uint8_t*)0x7fff001fefcd = t346;
    *(uint8_t*)0x7fff001fefcc = t347;
    *(uint8_t*)0x7fff001fefcb = t348;
    *(uint8_t*)0x7fff001fefca = t349;
    *(uint8_t*)0x7fff001fefc9 = t350;
    *(uint64_t*)0x7fff001fefc8 = v7648;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t351;
    *(uint8_t*)0x7fff001fefc6 = t352;
    *(uint8_t*)0x7fff001fefc5 = t353;
    *(uint8_t*)0x7fff001fefc4 = t354;
    *(uint8_t*)0x7fff001fefc3 = t355;
    *(uint8_t*)0x7fff001fefc2 = t356;
    *(uint8_t*)0x7fff001fefc1 = t357;
    *(uint64_t*)0x7fff001fefc0 = v7638;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t358;
    *(uint8_t*)0x7fff001fefbe = t359;
    *(uint8_t*)0x7fff001fefbd = t360;
    *(uint8_t*)0x7fff001fefbc = t361;
    *(uint8_t*)0x7fff001fefbb = t362;
    *(uint8_t*)0x7fff001fefba = t363;
    *(uint8_t*)0x7fff001fefb9 = t364;
    *(uint64_t*)0x7fff001fefb8 = v7646;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v7652;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t365;
    *(uint8_t*)0xc7ac146427047829 = t365;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t366;
    *(uint8_t*)0xc7ac146427047829 = t366;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t367;
    *(uint8_t*)0xc7ac146427047829 = t367;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t368;
    *(uint8_t*)0xc7ac146427047829 = t368;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t369;
    *(uint8_t*)0xc7ac146427047829 = t369;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t370;
    *(uint8_t*)0xc7ac146427047829 = t370;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t371;
    *(uint8_t*)0xc7ac146427047829 = t371;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t372;
    *(uint8_t*)0xc7ac146427047829 = t372;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t373;
    *(uint8_t*)0xc7ac146427047829 = t373;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t374;
    *(uint8_t*)0xc7ac146427047829 = t374;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t375;
    *(uint8_t*)0xc7ac146427047829 = t375;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t376;
    *(uint8_t*)0xc7ac146427047829 = t376;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t377;
    *(uint8_t*)0xc7ac146427047829 = t377;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t378;
    *(uint8_t*)0xc7ac146427047829 = t378;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t379;
    *(uint8_t*)0xc7ac146427047829 = t379;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t380;
    *(uint8_t*)0xc7ac146427047829 = t380;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t381;
    *(uint8_t*)0xc7ac146427047829 = t381;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t382;
    *(uint8_t*)0xc7ac146427047829 = t382;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t383;
    *(uint8_t*)0xc7ac146427047829 = t383;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t384;
    *(uint8_t*)0xc7ac146427047829 = t384;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t385;
    *(uint8_t*)0xc7ac146427047829 = t385;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t386;
    *(uint8_t*)0xc7ac146427047829 = t386;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t387;
    *(uint8_t*)0xc7ac146427047829 = t387;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t388;
    *(uint8_t*)0xc7ac146427047829 = t388;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t389;
    *(uint8_t*)0xc7ac146427047829 = t389;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t390;
    *(uint8_t*)0xc7ac146427047829 = t390;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t391;
    *(uint8_t*)0xc7ac146427047829 = t391;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t392;
    *(uint8_t*)0xc7ac146427047829 = t392;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t393;
    *(uint8_t*)0xc7ac146427047829 = t393;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t394;
    *(uint8_t*)0xc7ac146427047829 = t394;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t395;
    *(uint8_t*)0xc7ac146427047829 = t395;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t396;
    *(uint8_t*)0xc7ac146427047829 = t396;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t397;
    *(uint8_t*)0xc7ac146427047829 = t397;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t398;
    *(uint8_t*)0xc7ac146427047829 = t398;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t399;
    *(uint8_t*)0xc7ac146427047829 = t399;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t400;
    *(uint8_t*)0xc7ac146427047829 = t400;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t401;
    *(uint8_t*)0xc7ac146427047829 = t401;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t402;
    *(uint8_t*)0xc7ac146427047829 = t402;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t403;
    *(uint8_t*)0xc7ac146427047829 = t403;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t404;
    *(uint8_t*)0xc7ac146427047829 = t404;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t405;
    *(uint8_t*)0xc7ac146427047829 = t405;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t406;
    *(uint8_t*)0xc7ac146427047829 = t406;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t407;
    *(uint8_t*)0xc7ac146427047829 = t407;
```
