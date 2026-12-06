# Devirtualized pseudocode — chain driver_140406825

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140406825` |
| seed | `0x75675b10d7a61810` |
| insns_emulated | `3827` |
| expected_insns | `1164` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a1a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1144 |
| raw mem_writes | 6291 |
| stmts after lifting | 2391 |
| constant-only writes before fold | 1469 |
| constant-only writes after fold  | 1469 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 839 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a1c
```

## CSE common sub-expressions

```
    t1 = (v3159 - v3081)
    t2 = (v3161 + v3111)
    t3 = (v3169 - v3179)
    t4 = (v3194 + v3186)
    t5 = (v3236 - v3081)
    t6 = (v3246 - v3179)
    t7 = (v3256 + v3248)
    t8 = (v3266 + v3081)
    t9 = (v3268 + v3179)
   t10 = (v3299 - v3295)
   t11 = (v3295 + v3287)
   t12 = (v3238 - v3470)
   t13 = (v3487 + v3479)
   t14 = (v3470 + v3081)
   t15 = (v3501 + v3497)
   t16 = concat(extract<63:8>(v3479), 0x1)
   t17 = concat(extract<63:8>(v3479), 0x0)
   t18 = (v5727 ^ v5723)
   t19 = (v5729 * v5723)
   t20 = (v5740 >> 0x3c)
   t21 = (v5749 >> 0x20)
   t22 = (v5751 >> (zext<64>(extract<7:0>(v5742)) & 0x3f))
   t23 = (v5758 ^ v5736)
   t24 = (v5772 * v5723)
   t25 = (v5785 ^ v5783)
   t26 = (v5787 * v5783)
   t27 = (v5798 >> 0x3c)
   t28 = (v5807 >> 0x20)
   t29 = (v5809 >> (zext<64>(extract<7:0>(v5800)) & 0x3f))
   t30 = (v5816 ^ v5794)
   t31 = (v5823 * v5783)
   t32 = (v5779 ^ v5830)
   t33 = (v5841 ^ v5834)
   t34 = (v5852 ^ v5850)
   t35 = (v5854 * v5850)
   t36 = (v5865 >> 0x3c)
   t37 = (v5874 >> 0x20)
   t38 = (v5876 >> (zext<64>(extract<7:0>(v5867)) & 0x3f))
   t39 = (v5883 ^ v5861)
   t40 = (v5890 * v5850)
   t41 = (v5897 ^ v5830)
   t42 = (v5908 ^ v5901)
   t43 = (v5919 ^ v5917)
   t44 = (v5921 * v5917)
   t45 = (v5932 >> 0x3c)
   t46 = (v5928 >> 0x20)
   t47 = (v5943 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
   t48 = (v5910 | v5843)
   t49 = (v5950 ^ v5934)
   t50 = (v5964 * v5917)
   t51 = (v5971 ^ v5830)
   t52 = (v5982 ^ v5975)
   t53 = (v5984 | v5957)
   t54 = concat(0x0, ((v6003 == 0) ? 0x1 : 0x0))
   t55 = (v6554 ^ v6550)
   t56 = (v6556 * v6550)
   t57 = (v6567 >> 0x3c)
   t58 = (v6576 >> 0x20)
   t59 = (v6578 >> (zext<64>(extract<7:0>(v6569)) & 0x3f))
   t60 = (v6585 ^ v6563)
   t61 = (v6601 ^ v6599)
   t62 = (v6603 * v6599)
   t63 = (v6614 >> 0x3c)
   t64 = (v6623 >> 0x20)
   t65 = (v6625 >> (zext<64>(extract<7:0>(v6616)) & 0x3f))
   t66 = (v6592 * v6550)
   t67 = (v6632 ^ v6610)
   t68 = (v6643 * v6599)
   t69 = (v6650 ^ v6639)
   t70 = (v6663 ^ v6661)
   t71 = (v6665 * v6661)
   t72 = (v6676 >> 0x3c)
   t73 = (v6685 >> 0x20)
   t74 = (v6687 >> (zext<64>(extract<7:0>(v6678)) & 0x3f))
   t75 = (v6701 ^ v6654)
   t76 = (v6694 ^ v6672)
   t77 = (v6710 * v6661)
   t78 = (v6717 ^ v6639)
   t79 = (v6728 ^ v6721)
   t80 = (v6730 | v6703)
   t81 = (v6746 ^ v6744)
   t82 = (v6748 * v6744)
   t83 = (v6759 >> 0x3c)
   t84 = (v6768 >> 0x20)
   t85 = (v6770 >> (zext<64>(extract<7:0>(v6761)) & 0x3f))
   t86 = (v6777 ^ v6755)
   t87 = (v6784 * v6744)
   t88 = (v6791 ^ v6639)
   t89 = (v6802 ^ v6795)
   t90 = (v6804 | v6737)
   t91 = concat(0x0, ((v6861 == 1) ? 0x1 : 0x0))
   t92 = (v6869 ^ v6867)
   t93 = (v6871 * v6867)
   t94 = (v6882 >> 0x3c)
   t95 = (v6891 >> 0x20)
   t96 = (v6893 >> (zext<64>(extract<7:0>(v6884)) & 0x3f))
   t97 = (v6900 ^ v6878)
   t98 = (v6925 * v6867)
   t99 = (v6932 ^ v6639)
  t100 = (v6954 - v5715)
  t101 = (v6996 + v6988)
  t102 = (v7029 * v7031)
  t103 = (v7065 * v7063)
  t104 = (v7106 * v7031)
  t105 = -(v7135)
  t106 = (v7139 + v7113)
  t107 = (v7117 + v2990)
  t108 = (v7171 - v7135)
  t109 = (v7163 - v7135)
  t110 = (v7173 - v7135)
  t111 = (v7135 + v7049)
  t112 = (v7387 * v7383)
  t113 = (v7401 * v7385)
  t114 = (v7407 * v7385)
  t115 = (v7420 * v7418)
  t116 = (v7403 + v7426)
  t117 = (v7414 - v7426)
  t118 = (v7422 - v7426)
  t119 = (v7553 * v7549)
  t120 = (v7601 * v7551)
  t121 = (v7607 * v7551)
  t122 = (v7618 * v7551)
  t123 = (v7603 + v7624)
  t124 = (v7614 - v7624)
  t125 = (v7620 - v7624)
  t126 = (v8126 * v8128)
  t127 = (v8147 * v8145)
  t128 = (v8149 + v8130)
  t129 = (v8141 * v8124)
  t130 = (v8165 * v8128)
  t131 = (v8128 * v8145)
  t132 = (v8167 + v8161)
  t133 = (v8171 + v8161)
  t134 = (v8471 + v8469)
  t135 = (v8898 * v8896)
  t136 = (v8904 >> 0x20)
  t137 = (v8913 >> 0x3c)
  t138 = (v8906 >> (zext<64>(extract<7:0>(v8915)) & 0x3f))
  t139 = (v8922 ^ v8900)
  t140 = (v8931 * v8896)
  t141 = (v8938 ^ v8892)
  t142 = (v8894 << 0x30)
  t143 = (v8949 | v8788)
  t144 = (v8963 * v8942)
  t145 = -(v8965)
  t146 = (v8981 * v8942)
  t147 = (v8987 ^ v8892)
  t148 = (v8989 ^ v8983)
  t149 = (v9003 * v8942)
  t150 = (v9009 - v9005)
  t151 = extract<63:56>(v2048)
  t152 = extract<55:48>(v2048)
  t153 = extract<47:40>(v2048)
  t154 = extract<39:32>(v2048)
  t155 = extract<31:24>(v2048)
  t156 = extract<23:16>(v2048)
  t157 = extract<15:8>(v2048)
  t158 = extract<63:56>(v2050)
  t159 = extract<55:48>(v2050)
  t160 = extract<47:40>(v2050)
  t161 = extract<39:32>(v2050)
  t162 = extract<31:24>(v2050)
  t163 = extract<23:16>(v2050)
  t164 = extract<15:8>(v2050)
  t165 = extract<63:56>(v2054)
  t166 = extract<55:48>(v2054)
  t167 = extract<47:40>(v2054)
  t168 = extract<39:32>(v2054)
  t169 = extract<31:24>(v2054)
  t170 = extract<23:16>(v2054)
  t171 = extract<15:8>(v2054)
  t172 = extract<63:56>(v2058)
  t173 = extract<55:48>(v2058)
  t174 = extract<47:40>(v2058)
  t175 = extract<39:32>(v2058)
  t176 = extract<31:24>(v2058)
  t177 = extract<23:16>(v2058)
  t178 = extract<15:8>(v2058)
  t179 = extract<63:56>(v2056)
  t180 = extract<55:48>(v2056)
  t181 = extract<47:40>(v2056)
  t182 = extract<39:32>(v2056)
  t183 = extract<31:24>(v2056)
  t184 = extract<23:16>(v2056)
  t185 = extract<15:8>(v2056)
  t186 = extract<63:56>(v2051)
  t187 = extract<55:48>(v2051)
  t188 = extract<47:40>(v2051)
  t189 = extract<39:32>(v2051)
  t190 = extract<31:24>(v2051)
  t191 = extract<23:16>(v2051)
  t192 = extract<15:8>(v2051)
  t193 = extract<63:56>(v2053)
  t194 = extract<55:48>(v2053)
  t195 = extract<47:40>(v2053)
  t196 = extract<39:32>(v2053)
  t197 = extract<31:24>(v2053)
  t198 = extract<23:16>(v2053)
  t199 = extract<15:8>(v2053)
  t200 = extract<63:56>(v2055)
  t201 = extract<55:48>(v2055)
  t202 = extract<47:40>(v2055)
  t203 = extract<39:32>(v2055)
  t204 = extract<31:24>(v2055)
  t205 = extract<23:16>(v2055)
  t206 = extract<15:8>(v2055)
  t207 = extract<63:56>(v2057)
  t208 = extract<55:48>(v2057)
  t209 = extract<47:40>(v2057)
  t210 = extract<39:32>(v2057)
  t211 = extract<31:24>(v2057)
  t212 = extract<23:16>(v2057)
  t213 = extract<15:8>(v2057)
  t214 = extract<63:56>(v2403)
  t215 = extract<55:48>(v2403)
  t216 = extract<47:40>(v2403)
  t217 = extract<39:32>(v2403)
  t218 = extract<31:24>(v2403)
  t219 = extract<23:16>(v2403)
  t220 = extract<15:8>(v2403)
  t221 = extract<63:56>(v2059)
  t222 = extract<55:48>(v2059)
  t223 = extract<47:40>(v2059)
  t224 = extract<39:32>(v2059)
  t225 = extract<31:24>(v2059)
  t226 = extract<23:16>(v2059)
  t227 = extract<15:8>(v2059)
  t228 = extract<63:56>(v2049)
  t229 = extract<55:48>(v2049)
  t230 = extract<47:40>(v2049)
  t231 = extract<39:32>(v2049)
  t232 = extract<31:24>(v2049)
  t233 = extract<23:16>(v2049)
  t234 = extract<15:8>(v2049)
  t235 = extract<63:56>(v2805)
  t236 = extract<55:48>(v2805)
  t237 = extract<47:40>(v2805)
  t238 = extract<39:32>(v2805)
  t239 = extract<31:24>(v2805)
  t240 = extract<23:16>(v2805)
  t241 = extract<15:8>(v2805)
  t242 = extract<63:56>(v2977)
  t243 = extract<55:48>(v2977)
  t244 = extract<47:40>(v2977)
  t245 = extract<39:32>(v2977)
  t246 = extract<31:24>(v2977)
  t247 = extract<23:16>(v2977)
  t248 = extract<15:8>(v2977)
  t249 = extract<63:56>(v3003)
  t250 = extract<55:48>(v3003)
  t251 = extract<47:40>(v3003)
  t252 = extract<39:32>(v3003)
  t253 = extract<31:24>(v3003)
  t254 = extract<23:16>(v3003)
  t255 = extract<15:8>(v3003)
  t256 = extract<63:56>(v3029)
  t257 = extract<55:48>(v3029)
  t258 = extract<47:40>(v3029)
  t259 = extract<39:32>(v3029)
  t260 = extract<31:24>(v3029)
  t261 = extract<23:16>(v3029)
  t262 = extract<15:8>(v3029)
  t263 = extract<63:56>(v3055)
  t264 = extract<55:48>(v3055)
  t265 = extract<47:40>(v3055)
  t266 = extract<39:32>(v3055)
  t267 = extract<31:24>(v3055)
  t268 = extract<23:16>(v3055)
  t269 = extract<15:8>(v3055)
  t270 = extract<63:56>(v3068)
  t271 = extract<55:48>(v3068)
  t272 = extract<47:40>(v3068)
  t273 = extract<39:32>(v3068)
  t274 = extract<31:24>(v3068)
  t275 = extract<23:16>(v3068)
  t276 = extract<15:8>(v3068)
  t277 = extract<63:56>(v3083)
  t278 = extract<55:48>(v3083)
  t279 = extract<47:40>(v3083)
  t280 = extract<39:32>(v3083)
  t281 = extract<31:24>(v3083)
  t282 = extract<23:16>(v3083)
  t283 = extract<15:8>(v3083)
  t284 = extract<63:56>(v3081)
  t285 = extract<55:48>(v3081)
  t286 = extract<47:40>(v3081)
  t287 = extract<39:32>(v3081)
  t288 = extract<31:24>(v3081)
  t289 = extract<23:16>(v3081)
  t290 = extract<15:8>(v3081)
  t291 = extract<63:56>(v6936)
  t292 = extract<55:48>(v6936)
  t293 = extract<47:40>(v6936)
  t294 = extract<39:32>(v6936)
  t295 = extract<31:24>(v6936)
  t296 = extract<23:16>(v6936)
  t297 = extract<15:8>(v6936)
  t298 = extract<63:56>(v7349)
  t299 = extract<55:48>(v7349)
  t300 = extract<47:40>(v7349)
  t301 = extract<39:32>(v7349)
  t302 = extract<31:24>(v7349)
  t303 = extract<23:16>(v7349)
  t304 = extract<15:8>(v7349)
  t305 = extract<63:56>(v7530)
  t306 = extract<55:48>(v7530)
  t307 = extract<47:40>(v7530)
  t308 = extract<39:32>(v7530)
  t309 = extract<31:24>(v7530)
  t310 = extract<23:16>(v7530)
  t311 = extract<15:8>(v7530)
  t312 = extract<63:56>(v7721)
  t313 = extract<55:48>(v7721)
  t314 = extract<47:40>(v7721)
  t315 = extract<39:32>(v7721)
  t316 = extract<31:24>(v7721)
  t317 = extract<23:16>(v7721)
  t318 = extract<15:8>(v7721)
  t319 = extract<63:56>(v8215)
  t320 = extract<55:48>(v8215)
  t321 = extract<47:40>(v8215)
  t322 = extract<39:32>(v8215)
  t323 = extract<31:24>(v8215)
  t324 = extract<23:16>(v8215)
  t325 = extract<15:8>(v8215)
  t326 = extract<63:56>(v8770)
  t327 = extract<55:48>(v8770)
  t328 = extract<47:40>(v8770)
  t329 = extract<39:32>(v8770)
  t330 = extract<31:24>(v8770)
  t331 = extract<23:16>(v8770)
  t332 = extract<15:8>(v8770)
  t333 = extract<63:56>(v8778)
  t334 = extract<55:48>(v8778)
  t335 = extract<47:40>(v8778)
  t336 = extract<39:32>(v8778)
  t337 = extract<31:24>(v8778)
  t338 = extract<23:16>(v8778)
  t339 = extract<15:8>(v8778)
  t340 = extract<63:56>(v8810)
  t341 = extract<55:48>(v8810)
  t342 = extract<47:40>(v8810)
  t343 = extract<39:32>(v8810)
  t344 = extract<31:24>(v8810)
  t345 = extract<23:16>(v8810)
  t346 = extract<15:8>(v8810)
  t347 = extract<63:56>(v8808)
  t348 = extract<55:48>(v8808)
  t349 = extract<47:40>(v8808)
  t350 = extract<39:32>(v8808)
  t351 = extract<31:24>(v8808)
  t352 = extract<23:16>(v8808)
  t353 = extract<15:8>(v8808)
  t354 = extract<7:0>(v8956)
  t355 = (0x2 * extract<7:0>(v8956))
  t356 = (0x3 * extract<7:0>(v8956))
  t357 = (0x4 * extract<7:0>(v8956))
  t358 = (0x5 * extract<7:0>(v8956))
  t359 = (0x6 * extract<7:0>(v8956))
  t360 = (0x7 * extract<7:0>(v8956))
  t361 = (0x8 * extract<7:0>(v8956))
  t362 = (0x9 * extract<7:0>(v8956))
  t363 = (0xa * extract<7:0>(v8956))
  t364 = (0xb * extract<7:0>(v8956))
  t365 = (0xc * extract<7:0>(v8956))
  t366 = (0xd * extract<7:0>(v8956))
  t367 = (0xe * extract<7:0>(v8956))
  t368 = (0xf * extract<7:0>(v8956))
  t369 = (0x10 * extract<7:0>(v8956))
  t370 = (0x11 * extract<7:0>(v8956))
  t371 = (0x12 * extract<7:0>(v8956))
  t372 = (0x13 * extract<7:0>(v8956))
  t373 = (0x14 * extract<7:0>(v8956))
  t374 = (0x15 * extract<7:0>(v8956))
  t375 = (0x16 * extract<7:0>(v8956))
  t376 = (0x17 * extract<7:0>(v8956))
  t377 = (0x18 * extract<7:0>(v8956))
  t378 = (0x19 * extract<7:0>(v8956))
  t379 = (0x1a * extract<7:0>(v8956))
  t380 = (0x1b * extract<7:0>(v8956))
  t381 = (0x1c * extract<7:0>(v8956))
  t382 = (0x1d * extract<7:0>(v8956))
  t383 = (0x1e * extract<7:0>(v8956))
  t384 = (0x1f * extract<7:0>(v8956))
  t385 = (0x20 * extract<7:0>(v8956))
  t386 = (0x21 * extract<7:0>(v8956))
  t387 = (0x22 * extract<7:0>(v8956))
  t388 = (0x23 * extract<7:0>(v8956))
  t389 = (0x24 * extract<7:0>(v8956))
  t390 = (0x25 * extract<7:0>(v8956))
  t391 = (0x26 * extract<7:0>(v8956))
  t392 = (0x27 * extract<7:0>(v8956))
  t393 = (0x28 * extract<7:0>(v8956))
  t394 = (0x29 * extract<7:0>(v8956))
  t395 = (0x2a * extract<7:0>(v8956))
  t396 = (0x2b * extract<7:0>(v8956))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401be0b8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141705112: mov rbp, rsp
    rbp = v2770;

    // 0x14170511c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141705127: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141705133: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14170513b: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1417051ac: mov r15, r8
    r15 = v2887;

    // 0x1417051c1: add rax, rdx
    rax = v2961;

    // 0x1417051c4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1417051d9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1417051e5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1417051f4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141705203: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141705212: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141705221: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141705230: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141705238: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141705269: mov rdx, r11
    rdx = v3118;

    // 0x141705283: mov rdx, r9
    rdx = v2818;

    // 0x141705286: sub rdx, rdi
    rdx = t1;

    // 0x141705289: add rdx, rcx
    rdx = t2;

    // 0x141705299: sub rdx, rbx
    rdx = t3;

    // 0x1417052a6: add r10, rdx
    r10 = t4;

    // 0x1417052b7: add r10, r8
    r10 = v3196;

    // 0x1417052c1: sub rcx, rdi
    rcx = t5;

    // 0x1417052c4: mov r8, rcx
    r8 = v3238;

    // 0x1417052c7: sub r8, rbx
    r8 = t6;

    // 0x1417052d4: add rdx, r8
    rdx = t7;

    // 0x1417052e1: add r8, rdi
    r8 = t8;

    // 0x1417052e8: add r8, rbx
    r8 = t9;

    // 0x1417052eb: imul r10, r13
    r10 = v3228;

    // 0x1417052ef: mov rbx, rdx
    rbx = v3258;

    // 0x1417052f2: sub rbx, r10
    rbx = t10;

    // 0x1417052f9: add r10, r8
    r10 = t11;

    // 0x141705319: imul rdx, r13
    rdx = v3258;

    // 0x141705341: mov r8, qword ptr [rbp - 0x10]
    r8 = v2833;

    // 0x141705359: imul r10, r13
    r10 = v3425;

    // 0x14170537f: mov rax, rsi
    rax = v2820;

    // 0x141705382: sub rcx, rdx
    rcx = t12;

    // 0x14170538f: add r8, rcx
    r8 = t13;

    // 0x141705392: imul r8, r13
    r8 = v3489;

    // 0x141705396: add rdx, rdi
    rdx = t14;

    // 0x141705399: add rdx, r8
    rdx = t15;

    // 0x1417053b0: mov rsi, r14
    rsi = v3466;

    // 0x1417053c2: setne cl
    rcx = t16;

    // 0x1417053cf: sbb cl, 0
    rcx = t17;

    // 0x1417053d2: shl cl, 5
    rcx = t17;

    // 0x1417053d5: or cl, r15b
    rcx = t16;

    // 0x14170545b: mov r15, qword ptr [rbp - 0x28]
    r15 = v3122;

    // 0x141705463: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3206;

    // 0x14170546b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2833;

    // 0x141705472: sub rdx, r8
    rdx = v3809;

    // 0x141705478: add rcx, r8
    rcx = v3825;

    // 0x14170547b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2944;

    // 0x141705483: add rcx, rdx
    rcx = v3833;

    // 0x1417054bd: sub rcx, rdx
    rcx = v3891;

    // 0x1417054c3: add r14, rdx
    r14 = v3911;

    // 0x1417054ca: add r14, rcx
    r14 = v3919;

    // 0x1417054da: mov r13, qword ptr [rbp - 0x98]
    r13 = v3016;

    // 0x141705500: mov rsi, r10
    rsi = v3974;

    // 0x141705509: sub rcx, rdx
    rcx = v3986;

    // 0x14170550f: add r8, rdx
    r8 = v4002;

    // 0x141705516: add r8, rcx
    r8 = v4010;

    // 0x141705541: sub rcx, r11
    rcx = v4068;

    // 0x14170554b: add rdx, r11
    rdx = v4092;

    // 0x14170554e: add rdx, rcx
    rdx = v4100;

    // 0x141705562: mov rdx, r15
    rdx = v3797;

    // 0x141705578: mov rbx, r10
    rbx = v3974;

    // 0x14170558b: mov r11, rdi
    r11 = v3801;

    // 0x141705592: add rdx, rsi
    rdx = v4176;

    // 0x141705595: mov r10, qword ptr [rbp - 0x38]
    r10 = v2906;

    // 0x141705599: imul rdx, r10
    rdx = v4190;

    // 0x1417055bd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2887;

    // 0x1417055c5: add r12, rdx
    r12 = v4200;

    // 0x1417055e9: mov rdi, rax
    rdi = v3477;

    // 0x141705610: add r15, rdx
    r15 = v4311;

    // 0x14170562d: imul r15, r10
    r15 = v4323;

    // 0x141705652: sub rax, rcx
    rax = v4390;

    // 0x141705665: add r15, rcx
    r15 = v4420;

    // 0x14170566d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3042;

    // 0x141705674: mov r9, rsi
    r9 = v4438;

    // 0x1417056ba: mov rdi, r8
    rdi = v4542;

    // 0x1417056cc: add rdi, rax
    rdi = v4555;

    // 0x1417056d6: mov r10, rdx
    r10 = v4578;

    // 0x1417056dd: add r10, rdi
    r10 = v4570;

    // 0x141705744: mov rax, qword ptr [rbp - 0x90]
    rax = v3042;

    // 0x14170575e: mov r9, rcx
    r9 = v4608;

    // 0x141705778: mov r8, qword ptr [rbp - 0x78]
    r8 = v3857;

    // 0x141705832: mov rax, qword ptr [rbp - 0x98]
    rax = v3016;

    // 0x141705839: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4524;

    // 0x14170585a: mov r11, qword ptr [rbp - 0x88]
    r11 = v4281;

    // 0x141705867: mov r13, qword ptr [rbp - 0x30]
    r13 = v2887;

    // 0x14170586f: sub rcx, rdx
    rcx = v5190;

    // 0x14170587f: add rdx, rax
    rdx = v5153;

    // 0x141705894: add rax, rsi
    rax = v5232;

    // 0x1417058a1: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3466;

    // 0x1417058a5: mov rsi, rbx
    rsi = v5254;

    // 0x1417058af: mov rcx, rsi
    rcx = v5265;

    // 0x1417058b6: mov r8, rsi
    r8 = v5265;

    // 0x1417058ca: mov r9, rbx
    r9 = v5254;

    // 0x1417058d4: mov rcx, r9
    rcx = v5305;

    // 0x1417058db: mov r10, r9
    r10 = v5305;

    // 0x1417058fd: mov rdi, rbx
    rdi = v5254;

    // 0x141705907: mov rcx, rdi
    rcx = v5367;

    // 0x14170590e: mov rdx, rdi
    rdx = v5367;

    // 0x14170592c: mov rdi, rbx
    rdi = v5254;

    // 0x141705936: mov rcx, rdi
    rcx = v5425;

    // 0x14170593d: mov r9, rdi
    r9 = v5425;

    // 0x14170598e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4022;

    // 0x1417059a4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4108;

    // 0x1417059b0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4465;

    // 0x1417059c6: mov r10, rbx
    r10 = v5254;

    // 0x1417059d0: mov rcx, r10
    rcx = v5583;

    // 0x1417059d7: mov r9, r10
    r9 = v5583;

    // 0x1417059e1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4507;

    // 0x141705a15: mov r10, qword ptr [rbp - 0x38]
    r10 = v2906;

    // 0x141705a2a: sub rbx, rdx
    rbx = v5701;

    // 0x141705a2d: imul rbx, rax
    rbx = v5703;

    // 0x141705a31: add rbx, rdx
    rbx = v5711;

    // 0x141705a3e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3081;

    // 0x141705a42: mov rdx, r9
    rdx = v5725;

    // 0x141705a45: xor rdx, rax
    rdx = t18;

    // 0x141705a48: imul rdx, rax
    rdx = t19;

    // 0x141705a4c: mov rcx, rdx
    rcx = v5736;

    // 0x141705a4f: shr rcx, 0x3c
    rcx = t20;

    // 0x141705a53: mov rsi, rdx
    rsi = v5736;

    // 0x141705a56: shr rsi, 0x20
    rsi = t21;

    // 0x141705a5a: shr rsi, cl
    rsi = t22;

    // 0x141705a61: xor rsi, rdx
    rsi = t23;

    // 0x141705a64: imul rsi, rax
    rsi = t24;

    // 0x141705a72: mov rdi, r9
    rdi = v5725;

    // 0x141705a75: xor rdi, rdx
    rdi = t25;

    // 0x141705a78: imul rdi, rdx
    rdi = t26;

    // 0x141705a7c: mov rcx, rdi
    rcx = v5794;

    // 0x141705a7f: shr rcx, 0x3c
    rcx = t27;

    // 0x141705a83: mov rax, rdi
    rax = v5794;

    // 0x141705a86: shr rax, 0x20
    rax = t28;

    // 0x141705a8a: shr rax, cl
    rax = t29;

    // 0x141705a8d: xor rax, rdi
    rax = t30;

    // 0x141705a90: imul rax, rdx
    rax = t31;

    // 0x141705a94: xor rsi, rax
    rsi = t32;

    // 0x141705aa1: xor rdx, rsi
    rdx = t33;

    // 0x141705aae: mov rdi, r9
    rdi = v5725;

    // 0x141705ab1: xor rdi, rsi
    rdi = t34;

    // 0x141705ab4: imul rdi, rsi
    rdi = t35;

    // 0x141705ab8: mov rcx, rdi
    rcx = v5861;

    // 0x141705abb: shr rcx, 0x3c
    rcx = t36;

    // 0x141705abf: mov r8, rdi
    r8 = v5861;

    // 0x141705ac2: shr r8, 0x20
    r8 = t37;

    // 0x141705ac6: shr r8, cl
    r8 = t38;

    // 0x141705ac9: xor r8, rdi
    r8 = t39;

    // 0x141705acc: imul r8, rsi
    r8 = t40;

    // 0x141705ad0: xor r8, rax
    r8 = t41;

    // 0x141705add: xor rsi, r8
    rsi = t42;

    // 0x141705aea: mov r8, r9
    r8 = v5725;

    // 0x141705aed: xor r8, rdi
    r8 = t43;

    // 0x141705af0: imul r8, rdi
    r8 = t44;

    // 0x141705af4: mov rcx, r8
    rcx = v5928;

    // 0x141705af7: mov r9, r8
    r9 = v5928;

    // 0x141705afa: shr rcx, 0x3c
    rcx = t45;

    // 0x141705afe: shr r8, 0x20
    r8 = t46;

    // 0x141705b02: shr r8, cl
    r8 = t47;

    // 0x141705b05: or rsi, rdx
    rsi = t48;

    // 0x141705b08: xor r8, r9
    r8 = t49;

    // 0x141705b0b: imul r8, rdi
    r8 = t50;

    // 0x141705b0f: xor r8, rax
    r8 = t51;

    // 0x141705b1c: xor rax, r8
    rax = t52;

    // 0x141705b21: or rax, rsi
    rax = t53;

    // 0x141705b24: setne cl
    rcx = t54;

    // 0x141705b2d: mov r10, rax
    r10 = v6009;

    // 0x141705b3e: mov r9, r14
    r9 = v5568;

    // 0x141705b41: mov rax, r14
    rax = v5568;

    // 0x141705b44: xor rax, rsi
    rax = v6029;

    // 0x141705b4b: mov rcx, rax
    rcx = v6042;

    // 0x141705b52: mov rdx, rax
    rdx = v6042;

    // 0x141705b69: mov r8, r14
    r8 = v5568;

    // 0x141705b6c: xor r8, rdi
    r8 = v6078;

    // 0x141705b73: mov rcx, r8
    rcx = v6089;

    // 0x141705b7a: mov rax, r8
    rax = v6089;

    // 0x141705b9c: mov rdi, r14
    rdi = v5568;

    // 0x141705b9f: xor rdi, rsi
    rdi = v6140;

    // 0x141705ba6: mov rcx, rdi
    rcx = v6151;

    // 0x141705bad: mov r8, rdi
    r8 = v6151;

    // 0x141705bec: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x141705bf7: add r14, r15
    r14 = v6232;

    // 0x141705bfd: mov r8, r13
    r8 = v5198;

    // 0x141705c03: lea rsi, [rbx + r15]
    rsi = v5715;

    // 0x141705c36: mov r8, r9
    r8 = v6031;

    // 0x141705c39: mov r10, r9
    r10 = v6031;

    // 0x141705c40: xor r8, rdi
    r8 = v6306;

    // 0x141705c47: mov rcx, r8
    rcx = v6330;

    // 0x141705c4e: mov r9, r8
    r9 = v6330;

    // 0x141705c7d: mov r8, rdi
    r8 = v6393;

    // 0x141705c91: mov r9, r10
    r9 = v6310;

    // 0x141705c94: xor r9, rdx
    r9 = v6413;

    // 0x141705c9b: mov rcx, r9
    rcx = v6424;

    // 0x141705ca2: mov rdi, r9
    rdi = v6424;

    // 0x141705cba: mov rax, rdi
    rax = v6464;

    // 0x141705cc0: sub rax, r15
    rax = v6484;

    // 0x141705cc3: sub rax, r12
    rax = v6492;

    // 0x141705cdb: add r14, rax
    r14 = v6234;

    // 0x141705cde: sub rsi, rax
    rsi = v6265;

    // 0x141705cf8: mov r10, qword ptr [rbp - 0x48]
    r10 = v3003;

    // 0x141705cfc: mov r9, r10
    r9 = v6552;

    // 0x141705cff: xor r9, rsi
    r9 = t55;

    // 0x141705d02: imul r9, rsi
    r9 = t56;

    // 0x141705d06: mov rcx, r9
    rcx = v6563;

    // 0x141705d09: shr rcx, 0x3c
    rcx = t57;

    // 0x141705d0d: mov rdx, r9
    rdx = v6563;

    // 0x141705d10: shr rdx, 0x20
    rdx = t58;

    // 0x141705d14: shr rdx, cl
    rdx = t59;

    // 0x141705d17: xor rdx, r9
    rdx = t60;

    // 0x141705d24: mov rax, r10
    rax = v6552;

    // 0x141705d27: xor rax, r11
    rax = t61;

    // 0x141705d2a: imul rax, r11
    rax = t62;

    // 0x141705d2e: mov rcx, rax
    rcx = v6610;

    // 0x141705d31: shr rcx, 0x3c
    rcx = t63;

    // 0x141705d35: mov r9, rax
    r9 = v6610;

    // 0x141705d38: shr r9, 0x20
    r9 = t64;

    // 0x141705d3c: shr r9, cl
    r9 = t65;

    // 0x141705d3f: imul rdx, rsi
    rdx = t66;

    // 0x141705d43: xor r9, rax
    r9 = t67;

    // 0x141705d46: imul r9, r11
    r9 = t68;

    // 0x141705d4a: xor r9, rdx
    r9 = t69;

    // 0x141705d57: mov rsi, r10
    rsi = v6552;

    // 0x141705d5a: xor rsi, rax
    rsi = t70;

    // 0x141705d5d: imul rsi, rax
    rsi = t71;

    // 0x141705d61: mov rcx, rsi
    rcx = v6672;

    // 0x141705d64: shr rcx, 0x3c
    rcx = t72;

    // 0x141705d68: mov r11, rsi
    r11 = v6672;

    // 0x141705d6b: shr r11, 0x20
    r11 = t73;

    // 0x141705d6f: shr r11, cl
    r11 = t74;

    // 0x141705d7c: xor rcx, r9
    rcx = t75;

    // 0x141705d7f: xor r11, rsi
    r11 = t76;

    // 0x141705d82: imul r11, rax
    r11 = t77;

    // 0x141705d86: xor r11, rdx
    r11 = t78;

    // 0x141705d93: xor rsi, r11
    rsi = t79;

    // 0x141705d96: or rsi, rcx
    rsi = t80;

    // 0x141705da3: mov r9, r10
    r9 = v6552;

    // 0x141705da6: xor r9, rax
    r9 = t81;

    // 0x141705da9: imul r9, rax
    r9 = t82;

    // 0x141705dad: mov rcx, r9
    rcx = v6755;

    // 0x141705db0: shr rcx, 0x3c
    rcx = t83;

    // 0x141705db4: mov r11, r9
    r11 = v6755;

    // 0x141705db7: shr r11, 0x20
    r11 = t84;

    // 0x141705dbb: shr r11, cl
    r11 = t85;

    // 0x141705dbe: xor r11, r9
    r11 = t86;

    // 0x141705dc1: imul r11, rax
    r11 = t87;

    // 0x141705dc5: xor r11, rdx
    r11 = t88;

    // 0x141705dd2: xor rax, r11
    rax = t89;

    // 0x141705dd5: mov r8, qword ptr [rbp - 0x18]
    r8 = v4270;

    // 0x141705ddc: mov r9, qword ptr [rbp - 0x88]
    r9 = v4281;

    // 0x141705df1: add r14, rdi
    r14 = v6524;

    // 0x141705df6: or rax, rsi
    rax = t90;

    // 0x141705df9: sete cl
    rcx = t91;

    // 0x141705dfc: mov rsi, rcx
    rsi = v6863;

    // 0x141705e09: mov r11, r10
    r11 = v6552;

    // 0x141705e0c: xor r11, rax
    r11 = t92;

    // 0x141705e0f: imul r11, rax
    r11 = t93;

    // 0x141705e13: mov rcx, r11
    rcx = v6878;

    // 0x141705e16: shr rcx, 0x3c
    rcx = t94;

    // 0x141705e1a: mov r10, r11
    r10 = v6878;

    // 0x141705e1d: shr r10, 0x20
    r10 = t95;

    // 0x141705e21: shr r10, cl
    r10 = t96;

    // 0x141705e2b: xor r10, r11
    r10 = t97;

    // 0x141705e2e: imul r10, rax
    r10 = t98;

    // 0x141705e32: xor r10, rdx
    r10 = t99;

    // 0x141705e39: mov rax, r10
    rax = v6936;

    // 0x141705e3c: sub rax, rbx
    rax = t100;

    // 0x141705e3f: sub rax, r15
    rax = v6956;

    // 0x141705e42: sub rax, r12
    rax = v6964;

    // 0x141705e45: sub rax, r13
    rax = v6972;

    // 0x141705e48: sub rax, rdi
    rax = v6980;

    // 0x141705e55: add rcx, rax
    rcx = t101;

    // 0x141705e5c: add rcx, r14
    rcx = v6841;

    // 0x141705e6d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2805;

    // 0x141705e74: imul rax, rdi
    rax = t102;

    // 0x141705e78: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5657;

    // 0x141705e8e: add r14, rax
    r14 = v7033;

    // 0x141705ea9: mov r12, rdi
    r12 = v7031;

    // 0x141705eac: imul r12, r13
    r12 = t103;

    // 0x141705ec3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5536;

    // 0x141705ed0: imul r13, rdi
    r13 = t104;

    // 0x141705ed4: add r12, r15
    r12 = v7067;

    // 0x141705ed7: add rdx, r12
    rdx = v7117;

    // 0x141705eda: mov r10, qword ptr [rbp - 0x40]
    r10 = v5683;

    // 0x141705ede: imul rdx, r10
    rdx = v7125;

    // 0x141705ee2: sub r15, rdx
    r15 = t105;

    // 0x141705ee5: add r15, r13
    r15 = t106;

    // 0x141705ef2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6031;

    // 0x141705efa: add rcx, r12
    rcx = v7117;

    // 0x141705efd: lea rdi, [r12 + rbx]
    rdi = v7117;

    // 0x141705f01: add r12, qword ptr [rbp - 0xd8]
    r12 = t107;

    // 0x141705f08: mov r11, r15
    r11 = v7147;

    // 0x141705f0b: mov r13, qword ptr [rbp - 0x38]
    r13 = v6009;

    // 0x141705f13: sub rdi, rdx
    rdi = t108;

    // 0x141705f16: sub rdi, r11
    rdi = v7189;

    // 0x141705f19: mov r8, qword ptr [rbp - 0x20]
    r8 = v6273;

    // 0x141705f21: sub rcx, rdx
    rcx = t109;

    // 0x141705f24: sub rcx, r11
    rcx = v7211;

    // 0x141705f27: sub rcx, rdi
    rcx = v7219;

    // 0x141705f2a: sub r12, rdx
    r12 = t110;

    // 0x141705f2d: sub r12, r11
    r12 = v7235;

    // 0x141705f30: sub r12, rdi
    r12 = v7243;

    // 0x141705f33: add rdi, r11
    rdi = v7185;

    // 0x141705f36: add rdx, r14
    rdx = t111;

    // 0x141705f39: sub r15, rdi
    r15 = v7147;

    // 0x141705f3c: add rdx, rdi
    rdx = v7267;

    // 0x141705f3f: mov r14, qword ptr [rbp - 0xb8]
    r14 = v6393;

    // 0x141705f4a: sub r12, rcx
    r12 = v7251;

    // 0x141705f4d: sub r15, rcx
    r15 = v7275;

    // 0x141705f50: add rdx, rcx
    rdx = v7283;

    // 0x141705f53: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6824;

    // 0x141705f5b: sub r15, r12
    r15 = v7305;

    // 0x141705f5e: add rdx, r12
    rdx = v7313;

    // 0x141705f61: mov r12, qword ptr [rbp - 0x48]
    r12 = v6907;

    // 0x141705f69: add rdx, r15
    rdx = v7335;

    // 0x141705f6c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2673;

    // 0x141705f73: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7010;

    // 0x141705f88: mov r11, qword ptr [rbp - 0x80]
    r11 = v2977;

    // 0x141705f8c: mov rcx, r11
    rcx = v7385;

    // 0x141705f8f: imul rcx, rdx
    rcx = t112;

    // 0x141705f93: add rcx, rbx
    rcx = v7389;

    // 0x141705fa0: imul rdi, r11
    rdi = t113;

    // 0x141705fa7: imul rdx, r11
    rdx = t114;

    // 0x141705fab: mov rbx, r11
    rbx = v7385;

    // 0x141705fb8: imul r11, rbx
    r11 = t115;

    // 0x141705fbc: imul rcx, r10
    rcx = v7393;

    // 0x141705fc0: mov r15, r10
    r15 = v7133;

    // 0x141705fc3: add rdi, rcx
    rdi = t116;

    // 0x141705fc6: sub rdx, rcx
    rdx = t117;

    // 0x141705fc9: sub r11, rcx
    r11 = t118;

    // 0x141705fcc: mov rcx, r13
    rcx = v7183;

    // 0x141705fcf: or rcx, r8
    rcx = v7205;

    // 0x141705fd2: mov rbx, rdx
    rbx = v7440;

    // 0x141705fd9: add rdi, rbx
    rdi = v7432;

    // 0x141705fdc: sub r11, rbx
    r11 = v7448;

    // 0x141705fdf: sub rdx, rbx
    rdx = v7440;

    // 0x141705fe6: mov r10, r14
    r10 = v7291;

    // 0x141705fe9: add rdi, r11
    rdi = v7471;

    // 0x141705fec: sub rdx, r11
    rdx = v7487;

    // 0x141705fef: mov r8, r12
    r8 = v7343;

    // 0x141705ff2: or r8, rsi
    r8 = v7321;

    // 0x141705ff9: add rdx, rdi
    rdx = v7501;

    // 0x14170600a: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3029;

    // 0x141706011: mov rdi, r14
    rdi = v7551;

    // 0x141706014: imul rdi, rdx
    rdi = t119;

    // 0x141706018: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4281;

    // 0x141706031: add rbx, rdi
    rbx = v7555;

    // 0x141706034: add rax, rbx
    rax = v7585;

    // 0x141706041: imul rbx, r14
    rbx = t120;

    // 0x141706048: imul rdx, r14
    rdx = t121;

    // 0x141706056: imul rdi, r14
    rdi = t122;

    // 0x14170605a: imul rax, r15
    rax = v7593;

    // 0x14170605e: add rbx, rax
    rbx = t123;

    // 0x141706061: sub rdx, rax
    rdx = t124;

    // 0x141706064: sub rdi, rax
    rdi = t125;

    // 0x141706067: mov rax, rdx
    rax = v7636;

    // 0x14170606e: add rbx, rax
    rbx = v7628;

    // 0x141706071: sub rdi, rax
    rdi = v7644;

    // 0x141706074: sub rdx, rax
    rdx = v7636;

    // 0x14170607b: mov r11, r10
    r11 = v7499;

    // 0x14170607e: add rbx, rdi
    rbx = v7658;

    // 0x141706081: sub rdx, rdi
    rdx = v7674;

    // 0x141706088: mov r10, r8
    r10 = v7519;

    // 0x14170608f: add rdx, rbx
    rdx = v7688;

    // 0x141706099: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3623;

    // 0x1417060d5: mov rbx, rax
    rbx = v7781;

    // 0x1417060eb: add rax, rdx
    rax = v7790;

    // 0x1417060fc: add rdx, rdi
    rdx = v7796;

    // 0x14170611c: imul rbx, r15
    rbx = v7853;

    // 0x141706123: mov r8, qword ptr [rbp - 0x90]
    r8 = v3042;

    // 0x14170612a: lea r14, [rdx + r8]
    r14 = v7826;

    // 0x141706131: mov rdi, r14
    rdi = v7877;

    // 0x141706138: mov r12, qword ptr [rbp - 0x28]
    r12 = v5131;

    // 0x141706142: sub r12, rdi
    r12 = v7901;

    // 0x14170614e: add rax, r15
    rax = v7865;

    // 0x141706151: sub r14, r15
    r14 = v7877;

    // 0x141706162: add r15, rdx
    r15 = v7826;

    // 0x141706168: sub r15, rdi
    r15 = v7953;

    // 0x14170616b: sub r15, r12
    r15 = v7961;

    // 0x14170616e: mov r8, r11
    r8 = v7686;

    // 0x141706175: add rax, r14
    rax = v7923;

    // 0x141706178: sub r15, r14
    r15 = v7969;

    // 0x14170617f: add r15, rax
    r15 = v7983;

    // 0x141706193: mov rax, rsi
    rax = v7559;

    // 0x14170619e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3055;

    // 0x1417061a5: mov rdi, r12
    rdi = v8042;

    // 0x1417061a8: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3321;

    // 0x1417061af: sub rdi, r14
    rdi = v8044;

    // 0x1417061b8: mov rbx, rax
    rbx = v8058;

    // 0x1417061bb: mov r11, qword ptr [rbp - 0x30]
    r11 = v6824;

    // 0x1417061bf: or rbx, r11
    rbx = v8067;

    // 0x1417061c2: mov r10, qword ptr [rbp - 0x48]
    r10 = v6907;

    // 0x1417061c6: or rbx, r10
    rbx = v8076;

    // 0x1417061c9: or rbx, rcx
    rbx = v7458;

    // 0x1417061cc: or rbx, r8
    rbx = v7977;

    // 0x1417061cf: mov rsi, r8
    rsi = v7977;

    // 0x1417061d6: add rbx, r14
    rbx = v8046;

    // 0x1417061ee: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3068;

    // 0x1417061f5: imul rbx, r13
    rbx = t126;

    // 0x1417061f9: or rcx, qword ptr [rbp - 0x40]
    rcx = v5683;

    // 0x1417061fd: imul rcx, r13
    rcx = v8128;

    // 0x14170620b: mov r15, rcx
    r15 = v8141;

    // 0x14170620e: imul r15, r14
    r15 = t127;

    // 0x141706212: add r15, rbx
    r15 = t128;

    // 0x141706215: imul rcx, rdi
    rcx = t129;

    // 0x141706223: imul rdi, r13
    rdi = t130;

    // 0x141706227: imul r13, r14
    r13 = t131;

    // 0x14170622b: add rdi, rcx
    rdi = t132;

    // 0x14170622e: add r13, rcx
    r13 = t133;

    // 0x141706235: add r15, rdi
    r15 = v8153;

    // 0x141706238: sub r13, rdi
    r13 = v8183;

    // 0x141706240: add r13, r15
    r13 = v8195;

    // 0x14170624a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3083;

    // 0x141706251: mov r8, qword ptr [rbp - 0x70]
    r8 = v5553;

    // 0x141706255: sub rdi, r8
    rdi = v8234;

    // 0x141706258: mov r15, qword ptr [rbp - 0x38]
    r15 = v6009;

    // 0x14170625c: or rax, r15
    rax = v8246;

    // 0x141706263: add r8, rax
    r8 = v8255;

    // 0x141706266: sub rdx, r8
    rdx = v8026;

    // 0x141706276: mov rdx, rsi
    rdx = v8099;

    // 0x141706279: mov rbx, rsi
    rbx = v8099;

    // 0x14170627c: mov r14, qword ptr [rbp - 0x20]
    r14 = v6273;

    // 0x141706280: or rdx, r14
    rdx = v8289;

    // 0x141706287: mov rdx, r12
    rdx = v8042;

    // 0x14170628a: sub rdx, r8
    rdx = v8302;

    // 0x14170628d: add r8, rcx
    r8 = v8298;

    // 0x141706290: sub rdx, rcx
    rdx = v8304;

    // 0x141706293: add rcx, rax
    rcx = v8255;

    // 0x141706296: mov rax, rdi
    rax = v8238;

    // 0x141706299: sub rax, rcx
    rax = v8336;

    // 0x1417062a0: add r8, rdx
    r8 = v8346;

    // 0x1417062a3: sub rax, rdx
    rax = v8338;

    // 0x1417062aa: add rax, r8
    rax = v8350;

    // 0x1417062c2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5657;

    // 0x1417062d4: sub rax, rcx
    rax = v8405;

    // 0x1417062db: add rax, rcx
    rax = v8401;

    // 0x1417062de: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6464;

    // 0x1417062e2: sub rdx, rax
    rdx = v8427;

    // 0x1417062f6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6936;

    // 0x1417062fa: sub rdx, rax
    rdx = v8451;

    // 0x1417062fd: sub rdx, rcx
    rdx = v8453;

    // 0x141706300: mov rsi, rdx
    rsi = v8461;

    // 0x14170630d: add rdx, rsi
    rdx = t134;

    // 0x141706310: add rax, qword ptr [rbp - 0xb0]
    rax = v2792;

    // 0x141706317: add rax, rcx
    rax = v8481;

    // 0x14170632b: add rcx, rdx
    rcx = v8499;

    // 0x14170635b: add rcx, rdx
    rcx = v8542;

    // 0x14170635e: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8544;

    // 0x141706377: sub rdx, rsi
    rdx = v8556;

    // 0x14170638b: sub rdx, r8
    rdx = v8578;

    // 0x141706392: sub rdx, rbx
    rdx = v8600;

    // 0x1417063a6: sub rdx, rdi
    rdx = v8612;

    // 0x1417063ba: add rax, qword ptr [rbp - 0x98]
    rax = v3016;

    // 0x1417063c4: add rax, rsi
    rax = v8664;

    // 0x1417063c7: add rax, r8
    rax = v8672;

    // 0x1417063ca: add rax, rbx
    rax = v8680;

    // 0x1417063cd: add rax, rdi
    rax = v8688;

    // 0x1417063d0: add rax, r11
    rax = v8696;

    // 0x1417063e4: mov r12, r9
    r12 = v7357;

    // 0x1417063ee: pop rbp
    rbp = v2057;

    // 0x1403d236f: mov rsp, r12
    rsp = v8730;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7349;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7530;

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
    r9 = v7721;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8003;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8105;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8215;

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
    rdx = v8370;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8764;

    // 0x14014ff7b: mov rax, rcx
    rax = v8758;

    // 0x14014ff88: mov r10, rsi
    r10 = v8892;

    // 0x14014ff8b: imul r10, r8
    r10 = t135;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8900;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t136;

    // 0x14014ff96: mov rcx, r10
    rcx = v8900;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t137;

    // 0x14014ff9d: shr rbx, cl
    rbx = t138;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8814;

    // 0x14014ffa3: xor rbx, r10
    rbx = t139;

    // 0x14014ffa6: imul rbx, r8
    rbx = t140;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t141;

    // 0x14014ffad: shl rax, 0x30
    rax = t142;

    // 0x14014ffb1: or rax, r9
    rax = t143;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t144;

    // 0x14014ffc9: neg rcx
    rcx = t145;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t146;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t147;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t148;

    // 0x14014fff8: imul rdx, rbx
    rdx = t149;

    // 0x140150003: sub r9, rdx
    r9 = t150;

    // 0x140150006: mov rdx, rax
    rdx = v8956;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t151;
    *(uint8_t*)0x7fff001fee4e = t152;
    *(uint8_t*)0x7fff001fee4d = t153;
    *(uint8_t*)0x7fff001fee4c = t154;
    *(uint8_t*)0x7fff001fee4b = t155;
    *(uint8_t*)0x7fff001fee4a = t156;
    *(uint8_t*)0x7fff001fee49 = t157;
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
    *(uint8_t*)0x7fff001fee77 = t158;
    *(uint8_t*)0x7fff001fee76 = t159;
    *(uint8_t*)0x7fff001fee75 = t160;
    *(uint8_t*)0x7fff001fee74 = t161;
    *(uint8_t*)0x7fff001fee73 = t162;
    *(uint8_t*)0x7fff001fee72 = t163;
    *(uint8_t*)0x7fff001fee71 = t164;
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
    *(uint8_t*)0x7fff001fee97 = t165;
    *(uint8_t*)0x7fff001fee96 = t166;
    *(uint8_t*)0x7fff001fee95 = t167;
    *(uint8_t*)0x7fff001fee94 = t168;
    *(uint8_t*)0x7fff001fee93 = t169;
    *(uint8_t*)0x7fff001fee92 = t170;
    *(uint8_t*)0x7fff001fee91 = t171;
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
    *(uint8_t*)0x7fff001feecf = t172;
    *(uint8_t*)0x7fff001feece = t173;
    *(uint8_t*)0x7fff001feecd = t174;
    *(uint8_t*)0x7fff001feecc = t175;
    *(uint8_t*)0x7fff001feecb = t176;
    *(uint8_t*)0x7fff001feeca = t177;
    *(uint8_t*)0x7fff001feec9 = t178;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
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
    *(uint8_t*)0x7fff001fef2f = t186;
    *(uint8_t*)0x7fff001fef2e = t187;
    *(uint8_t*)0x7fff001fef2d = t188;
    *(uint8_t*)0x7fff001fef2c = t189;
    *(uint8_t*)0x7fff001fef2b = t190;
    *(uint8_t*)0x7fff001fef2a = t191;
    *(uint8_t*)0x7fff001fef29 = t192;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t193;
    *(uint8_t*)0x7fff001fef3e = t194;
    *(uint8_t*)0x7fff001fef3d = t195;
    *(uint8_t*)0x7fff001fef3c = t196;
    *(uint8_t*)0x7fff001fef3b = t197;
    *(uint8_t*)0x7fff001fef3a = t198;
    *(uint8_t*)0x7fff001fef39 = t199;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t200;
    *(uint8_t*)0x7fff001fef46 = t201;
    *(uint8_t*)0x7fff001fef45 = t202;
    *(uint8_t*)0x7fff001fef44 = t203;
    *(uint8_t*)0x7fff001fef43 = t204;
    *(uint8_t*)0x7fff001fef42 = t205;
    *(uint8_t*)0x7fff001fef41 = t206;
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
    *(uint8_t*)0x7fff001fef67 = t207;
    *(uint8_t*)0x7fff001fef66 = t208;
    *(uint8_t*)0x7fff001fef65 = t209;
    *(uint8_t*)0x7fff001fef64 = t210;
    *(uint8_t*)0x7fff001fef63 = t211;
    *(uint8_t*)0x7fff001fef62 = t212;
    *(uint8_t*)0x7fff001fef61 = t213;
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
    *(uint8_t*)0x7fff001fef97 = t214;
    *(uint8_t*)0x7fff001fef96 = t215;
    *(uint8_t*)0x7fff001fef95 = t216;
    *(uint8_t*)0x7fff001fef94 = t217;
    *(uint8_t*)0x7fff001fef93 = t218;
    *(uint8_t*)0x7fff001fef92 = t219;
    *(uint8_t*)0x7fff001fef91 = t220;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t221;
    *(uint8_t*)0x7fff001fef9e = t222;
    *(uint8_t*)0x7fff001fef9d = t223;
    *(uint8_t*)0x7fff001fef9c = t224;
    *(uint8_t*)0x7fff001fef9b = t225;
    *(uint8_t*)0x7fff001fef9a = t226;
    *(uint8_t*)0x7fff001fef99 = t227;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t228;
    *(uint8_t*)0x7fff001fefb6 = t229;
    *(uint8_t*)0x7fff001fefb5 = t230;
    *(uint8_t*)0x7fff001fefb4 = t231;
    *(uint8_t*)0x7fff001fefb3 = t232;
    *(uint8_t*)0x7fff001fefb2 = t233;
    *(uint8_t*)0x7fff001fefb1 = t234;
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

    // 0x14040683c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401be0c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401be0da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141705111: push rbp
    *(uint8_t*)0x7fff001fee37 = t207;
    *(uint8_t*)0x7fff001fee36 = t208;
    *(uint8_t*)0x7fff001fee35 = t209;
    *(uint8_t*)0x7fff001fee34 = t210;
    *(uint8_t*)0x7fff001fee33 = t211;
    *(uint8_t*)0x7fff001fee32 = t212;
    *(uint8_t*)0x7fff001fee31 = t213;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141705120: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x78;
    *(uint8_t*)0x7fff001fed86 = 0x70;
    *(uint8_t*)0x7fff001fed85 = 0x1a;
    *(uint8_t*)0x7fff001fed84 = 0xc1;
    *(uint8_t*)0x7fff001fed83 = 0xc3;
    *(uint8_t*)0x7fff001fed82 = 0x47;
    *(uint8_t*)0x7fff001fed81 = 0xf7;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14170512c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t235;
    *(uint8_t*)0x7fff001fed6e = t236;
    *(uint8_t*)0x7fff001fed6d = t237;
    *(uint8_t*)0x7fff001fed6c = t238;
    *(uint8_t*)0x7fff001fed6b = t239;
    *(uint8_t*)0x7fff001fed6a = t240;
    *(uint8_t*)0x7fff001fed69 = t241;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14170515a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x14170517b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb68f574ff05a7810;

    // 0x14170518f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x50b647dfd50f1ec4;

    // 0x1417051a0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x50b647dfd50f1ec3;

    // 0x1417051a6: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1417051af: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2887;

    // 0x1417051b6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2944;

    // 0x1417051c9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t242;
    *(uint8_t*)0x7fff001fedb6 = t243;
    *(uint8_t*)0x7fff001fedb5 = t244;
    *(uint8_t*)0x7fff001fedb4 = t245;
    *(uint8_t*)0x7fff001fedb3 = t246;
    *(uint8_t*)0x7fff001fedb2 = t247;
    *(uint8_t*)0x7fff001fedb1 = t248;
    *(uint64_t*)0x7fff001fedb0 = v2977;

    // 0x1417051d2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2990;

    // 0x1417051e1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t249;
    *(uint8_t*)0x7fff001fedee = t250;
    *(uint8_t*)0x7fff001feded = t251;
    *(uint8_t*)0x7fff001fedec = t252;
    *(uint8_t*)0x7fff001fedeb = t253;
    *(uint8_t*)0x7fff001fedea = t254;
    *(uint8_t*)0x7fff001fede9 = t255;
    *(uint64_t*)0x7fff001fede8 = v3003;

    // 0x1417051ed: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3016;

    // 0x1417051fc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t256;
    *(uint8_t*)0x7fff001fed56 = t257;
    *(uint8_t*)0x7fff001fed55 = t258;
    *(uint8_t*)0x7fff001fed54 = t259;
    *(uint8_t*)0x7fff001fed53 = t260;
    *(uint8_t*)0x7fff001fed52 = t261;
    *(uint8_t*)0x7fff001fed51 = t262;
    *(uint64_t*)0x7fff001fed50 = v3029;

    // 0x14170520b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3042;

    // 0x14170521a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t263;
    *(uint8_t*)0x7fff001fed46 = t264;
    *(uint8_t*)0x7fff001fed45 = t265;
    *(uint8_t*)0x7fff001fed44 = t266;
    *(uint8_t*)0x7fff001fed43 = t267;
    *(uint8_t*)0x7fff001fed42 = t268;
    *(uint8_t*)0x7fff001fed41 = t269;
    *(uint64_t*)0x7fff001fed40 = v3055;

    // 0x141705229: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t270;
    *(uint8_t*)0x7fff001fed3e = t271;
    *(uint8_t*)0x7fff001fed3d = t272;
    *(uint8_t*)0x7fff001fed3c = t273;
    *(uint8_t*)0x7fff001fed3b = t274;
    *(uint8_t*)0x7fff001fed3a = t275;
    *(uint8_t*)0x7fff001fed39 = t276;
    *(uint64_t*)0x7fff001fed38 = v3068;

    // 0x141705240: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t277;
    *(uint8_t*)0x7fff001fed36 = t278;
    *(uint8_t*)0x7fff001fed35 = t279;
    *(uint8_t*)0x7fff001fed34 = t280;
    *(uint8_t*)0x7fff001fed33 = t281;
    *(uint8_t*)0x7fff001fed32 = t282;
    *(uint8_t*)0x7fff001fed31 = t283;
    *(uint64_t*)0x7fff001fed30 = v3083;

    // 0x141705251: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff17f = t263;
    *(uint8_t*)0x7fff001ff17e = t264;
    *(uint8_t*)0x7fff001ff17d = t265;
    *(uint8_t*)0x7fff001ff17c = t266;
    *(uint8_t*)0x7fff001ff17b = t267;
    *(uint8_t*)0x7fff001ff17a = t268;
    *(uint8_t*)0x7fff001ff179 = t269;
    *(uint64_t*)0x7fff001ff178 = v3055;

    // 0x14170526f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3122;

    // 0x1417052af: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3206;

    // 0x1417052e4: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t284;
    *(uint8_t*)0x7fff001fedce = t285;
    *(uint8_t*)0x7fff001fedcd = t286;
    *(uint8_t*)0x7fff001fedcc = t287;
    *(uint8_t*)0x7fff001fedcb = t288;
    *(uint8_t*)0x7fff001fedca = t289;
    *(uint8_t*)0x7fff001fedc9 = t290;
    *(uint64_t*)0x7fff001fedc8 = v3081;

    // 0x141705300: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3321;

    // 0x141705323: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141705330: mov dword ptr [rdx + r8], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x141705355: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2906;

    // 0x1417053b3: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3466;

    // 0x1417053be: cmp r14b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1417053cc: cmp r14b, r15b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1417053e8: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x31;
    *(uint8_t*)0x7fff001fed62 = 0x62;
    *(uint8_t*)0x7fff001fed61 = 0x3e;
    *(uint64_t*)0x7fff001fed60 = v3623;

    // 0x141705406: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x2;
    *(uint8_t*)0x7fff001fed8c = 0xb6;
    *(uint32_t*)0x7fff001fed8c = 0x2b6;

    // 0x141705419: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x141705426: cmp r15b, bl
    *(bytes<0>*)<sym> = 0x16;

    // 0x141705430: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170543d: mov byte ptr [r8 + rdx], r10b
    *(uint8_t*)0x7fff001fed90 = 0xb7;

    // 0x141705494: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3857;

    // 0x141705519: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4022;

    // 0x141705551: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4108;

    // 0x1417055d5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x792163c4d13e1b68;

    // 0x141705644: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x6f;
    *(uint8_t*)0x7fff001fedae = 0x48;
    *(uint8_t*)0x7fff001fedad = 0x64;
    *(uint8_t*)0x7fff001fedac = 0x6c;
    *(uint8_t*)0x7fff001fedab = 0x42;
    *(uint8_t*)0x7fff001fedaa = 0x92;
    *(uint8_t*)0x7fff001feda9 = 0xe3;
    *(uint64_t*)0x7fff001feda8 = v4281;

    // 0x14170568b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4465;

    // 0x141705692: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4270;

    // 0x14170569e: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4507;

    // 0x1417056af: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4524;

    // 0x1417056c8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4555;

    // 0x14170571e: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141705727: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141705767: cmp qword ptr [rbp - 0x28], rdi
    *(bytes<0>*)<sym> = v4555;

    // 0x14170577c: mov qword ptr [rsi + r14], r8
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v4799;

    // 0x141705780: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4608;

    // 0x1417057d5: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417057eb: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417057f7: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417057ff: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170582e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xd2;
    *(uint8_t*)0x7fff001fee0e = 0x39;
    *(uint8_t*)0x7fff001fee0d = 0x8a;
    *(uint8_t*)0x7fff001fee0c = 0x20;
    *(uint8_t*)0x7fff001fee0b = 0xef;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0xa1;
    *(uint64_t*)0x7fff001fee08 = v5131;

    // 0x14170596e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x5f;
    *(uint8_t*)0x7fff001fedbe = 0xbf;
    *(uint8_t*)0x7fff001fedbd = 0x5b;
    *(uint8_t*)0x7fff001fedbc = 0x88;
    *(uint8_t*)0x7fff001fedbb = 0xa8;
    *(uint8_t*)0x7fff001fedba = 0x3a;
    *(uint8_t*)0x7fff001fedb9 = 0x5a;
    *(uint64_t*)0x7fff001fedb8 = v5490;

    // 0x141705996: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5536;

    // 0x1417059ac: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5553;

    // 0x1417059e5: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5244;

    // 0x1417059fd: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9b82e18cdfd43cfd;

    // 0x141705a0a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5657;

    // 0x141705a1c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5683;

    // 0x141705b30: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6009;

    // 0x141705c1b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6273;

    // 0x141705c3c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6031;

    // 0x141705c6c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8242107a39df8f7;

    // 0x141705c80: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6393;

    // 0x141705cb6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x46;
    *(uint8_t*)0x7fff001fedce = 0x9f;
    *(uint8_t*)0x7fff001fedcd = 0xec;
    *(uint8_t*)0x7fff001fedcc = 0x5f;
    *(uint8_t*)0x7fff001fedcb = 0x93;
    *(uint8_t*)0x7fff001fedca = 0x3a;
    *(uint8_t*)0x7fff001fedc9 = 0x14;
    *(uint64_t*)0x7fff001fedc8 = v6464;

    // 0x141705de9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6824;

    // 0x141705e27: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6907;

    // 0x141705e35: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t291;
    *(uint8_t*)0x7fff001fedde = t292;
    *(uint8_t*)0x7fff001feddd = t293;
    *(uint8_t*)0x7fff001feddc = t294;
    *(uint8_t*)0x7fff001feddb = t295;
    *(uint8_t*)0x7fff001fedda = t296;
    *(uint8_t*)0x7fff001fedd9 = t297;
    *(uint64_t*)0x7fff001fedd8 = v6936;

    // 0x141705e5f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x30;
    *(uint8_t*)0x7fff001fee1e = 0x9c;
    *(uint8_t*)0x7fff001fee1d = 0xca;
    *(uint8_t*)0x7fff001fee1c = 0xf0;
    *(uint8_t*)0x7fff001fee1b = 0xb3;
    *(uint8_t*)0x7fff001fee1a = 0xb4;
    *(uint8_t*)0x7fff001fee19 = 0xa7;
    *(uint64_t*)0x7fff001fee18 = v7010;

    // 0x141705f77: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = 0x30;
    *(uint8_t*)0x7fff001fee46 = 0x9c;
    *(uint8_t*)0x7fff001fee45 = 0xca;
    *(uint8_t*)0x7fff001fee44 = 0xf0;
    *(uint8_t*)0x7fff001fee43 = 0xb3;
    *(uint8_t*)0x7fff001fee42 = 0xb4;
    *(uint8_t*)0x7fff001fee41 = 0xa7;
    *(uint64_t*)0x7fff001fee40 = v7359;

    // 0x141705f7a: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
    *(uint64_t*)0x7fff001fee48 = v7349;

    // 0x141705ffc: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
    *(uint64_t*)0x7fff001fee70 = v7530;

    // 0x14170608b: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7519;

    // 0x141706092: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v7721;

    // 0x1417060ab: cmp edx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = 0x23c00;

    // 0x141706182: mov qword ptr [r9 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v8003;

    // 0x1417061d9: mov qword ptr [r9 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8105;

    // 0x141706243: mov qword ptr [r9 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t319;
    *(uint8_t*)0x7fff001fef66 = t320;
    *(uint8_t*)0x7fff001fef65 = t321;
    *(uint8_t*)0x7fff001fef64 = t322;
    *(uint8_t*)0x7fff001fef63 = t323;
    *(uint8_t*)0x7fff001fef62 = t324;
    *(uint8_t*)0x7fff001fef61 = t325;
    *(uint64_t*)0x7fff001fef60 = v8215;

    // 0x1417062ad: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8370;

    // 0x14170632e: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8511;

    // 0x1403d2372: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x1403d2377;

    // 0x1403d237f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2383;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t326;
    *(uint8_t*)0x7fff001feff6 = t327;
    *(uint8_t*)0x7fff001feff5 = t328;
    *(uint8_t*)0x7fff001feff4 = t329;
    *(uint8_t*)0x7fff001feff3 = t330;
    *(uint8_t*)0x7fff001feff2 = t331;
    *(uint8_t*)0x7fff001feff1 = t332;
    *(uint64_t*)0x7fff001feff0 = v8770;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t333;
    *(uint8_t*)0x7fff001fefee = t334;
    *(uint8_t*)0x7fff001fefed = t335;
    *(uint8_t*)0x7fff001fefec = t336;
    *(uint8_t*)0x7fff001fefeb = t337;
    *(uint8_t*)0x7fff001fefea = t338;
    *(uint8_t*)0x7fff001fefe9 = t339;
    *(uint64_t*)0x7fff001fefe8 = v8778;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t340;
    *(uint8_t*)0x7fff001fefe6 = t341;
    *(uint8_t*)0x7fff001fefe5 = t342;
    *(uint8_t*)0x7fff001fefe4 = t343;
    *(uint8_t*)0x7fff001fefe3 = t344;
    *(uint8_t*)0x7fff001fefe2 = t345;
    *(uint8_t*)0x7fff001fefe1 = t346;
    *(uint64_t*)0x7fff001fefe0 = v8810;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t347;
    *(uint8_t*)0x7fff001fefde = t348;
    *(uint8_t*)0x7fff001fefdd = t349;
    *(uint8_t*)0x7fff001fefdc = t350;
    *(uint8_t*)0x7fff001fefdb = t351;
    *(uint8_t*)0x7fff001fefda = t352;
    *(uint8_t*)0x7fff001fefd9 = t353;
    *(uint64_t*)0x7fff001fefd8 = v8808;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;
```
