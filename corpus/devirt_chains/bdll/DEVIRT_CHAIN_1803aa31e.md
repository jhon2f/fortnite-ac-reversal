# Devirtualized pseudocode — chain bdll_1803aa31e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803aa31e` |
| seed | `0x3a67113f77e6d7f3` |
| insns_emulated | `3828` |
| expected_insns | `1406` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1353 |
| raw mem_writes | 6108 |
| stmts after lifting | 2921 |
| constant-only writes before fold | 1888 |
| constant-only writes after fold  | 1888 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 1139 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd4e8
```

## CSE common sub-expressions

```
    t1 = (0x10 + v5486)
    t2 = (v5490 & v5488)
    t3 = (v5529 >> 0x25)
    t4 = zext<?>(v5548)
    t5 = (v5549 << 0x25)
    t6 = (v5557 | v5492)
    t7 = (v5564 - v4872)
    t8 = (v5621 - zext<?>(v5615))
    t9 = (v5741 ^ v5739)
   t10 = (v5743 * v5739)
   t11 = (v5754 >> 0x3c)
   t12 = (v5782 >> 0x18)
   t13 = zext<?>(v5793)
   t14 = (v5786 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
   t15 = (v5805 ^ v5803)
   t16 = (v5809 * v5803)
   t17 = (v5820 >> 0x3c)
   t18 = (v5829 >> 0x18)
   t19 = zext<?>(v5840)
   t20 = (v5833 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
   t21 = (v5796 ^ v5750)
   t22 = (v5850 * v5739)
   t23 = (v5843 ^ v5816)
   t24 = (v5861 * v5803)
   t25 = (v5857 ^ v5868)
   t26 = (v5881 ^ v5879)
   t27 = (v5883 * v5879)
   t28 = (v5894 >> 0x3c)
   t29 = (v5903 >> 0x18)
   t30 = zext<?>(v5914)
   t31 = (v5907 >> (zext<64>(extract<7:0>(v5896)) & 0x3f))
   t32 = (v5924 + v5872)
   t33 = (v5917 ^ v5890)
   t34 = (v5934 * v5879)
   t35 = (v5941 ^ v5868)
   t36 = (v5963 ^ v5965)
   t37 = (v5967 * v5965)
   t38 = (v5978 >> 0x3c)
   t39 = (v5987 >> 0x18)
   t40 = zext<?>(v5998)
   t41 = (v5991 >> (zext<64>(extract<7:0>(v5980)) & 0x3f))
   t42 = (v6008 ^ v5945)
   t43 = (v6001 ^ v5974)
   t44 = (v6017 * v5965)
   t45 = (v6024 ^ v5868)
   t46 = (v6035 ^ v6028)
   t47 = (v6037 | v6010)
   t48 = concat(0x0, ((v6056 == 1) ? 0x1 : 0x0))
   t49 = (v6062 ^ v6060)
   t50 = (v6064 * v6060)
   t51 = (v6075 >> 0x3c)
   t52 = (v6084 >> 0x18)
   t53 = zext<?>(v6095)
   t54 = (v6088 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t55 = (v6098 ^ v6071)
   t56 = (v6105 * v6060)
   t57 = (v6112 ^ v5868)
   t58 = concat(0x0, ((v6138 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v6188)
   t60 = (v5926 * v6189)
   t61 = (v6299 - v6273)
   t62 = (v6322 + v6273)
   t63 = (v6780 - v6787)
   t64 = (v6803 + v6795)
   t65 = (v7078 - v6904)
   t66 = (v7324 - v6904)
   t67 = (v7414 + v7360)
   t68 = (v7528 - v7520)
   t69 = (v7894 - v6904)
   t70 = (v7928 + v7920)
   t71 = (v7520 + v6419)
   t72 = (v7954 + v7946)
   t73 = (v8018 - v8016)
   t74 = (v8127 - v8134)
   t75 = (v8144 + v8136)
   t76 = (v8134 + v8174)
   t77 = (v8180 - v8187)
   t78 = (v8197 + v8189)
   t79 = (v8211 * v8134)
   t80 = (v8213 - v8217)
   t81 = -(v8217)
   t82 = (v8241 - v8134)
   t83 = (v8243 + v8253)
   t84 = (v8280 + v8272)
   t85 = (v8370 - v8372)
   t86 = (v8405 + v8372)
   t87 = (v8372 + v8580)
   t88 = ((v8604 + v8368) + zext<?>(v8598))
   t89 = -(zext<?>(v9185))
   t90 = (v9193 - zext<?>(v9223))
   t91 = (v9576 * v9578)
   t92 = (v9584 * v9578)
   t93 = (v9590 + v9586)
   t94 = (v9586 - v9600)
   t95 = (v9612 + v9604)
   t96 = (v9634 + v9626)
   t97 = (v9656 + v9648)
   t98 = (v9678 + v9670)
   t99 = (v9700 + v9692)
  t100 = (v9580 + v4120)
  t101 = (v9714 + v9600)
  t102 = (v9770 + v9762)
  t103 = (v9772 + v7968)
  t104 = (v9978 * v9976)
  t105 = (v9984 >> 0x20)
  t106 = (v9993 >> 0x3c)
  t107 = (v9986 >> (zext<64>(extract<7:0>(v9995)) & 0x3f))
  t108 = (v10002 ^ v9980)
  t109 = (v10009 * v9976)
  t110 = (v10016 ^ v9974)
  t111 = (v10027 * v10020)
  t112 = -(v10029)
  t113 = (v10045 * v10020)
  t114 = -(v10047)
  t115 = (v10063 * v10020)
  t116 = -(v10065)
  t117 = (v10081 * v10020)
  t118 = -(v10083)
  t119 = (v10099 * v10020)
  t120 = (v10105 ^ v9974)
  t121 = (v10107 ^ v10101)
  t122 = (v10121 * v10020)
  t123 = (v10127 - v10123)
  t124 = extract<63:56>(v2059)
  t125 = extract<55:48>(v2059)
  t126 = extract<47:40>(v2059)
  t127 = extract<39:32>(v2059)
  t128 = extract<31:24>(v2059)
  t129 = extract<23:16>(v2059)
  t130 = extract<15:8>(v2059)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2056)
  t139 = extract<55:48>(v2056)
  t140 = extract<47:40>(v2056)
  t141 = extract<39:32>(v2056)
  t142 = extract<31:24>(v2056)
  t143 = extract<23:16>(v2056)
  t144 = extract<15:8>(v2056)
  t145 = extract<63:56>(v2048)
  t146 = extract<55:48>(v2048)
  t147 = extract<47:40>(v2048)
  t148 = extract<39:32>(v2048)
  t149 = extract<31:24>(v2048)
  t150 = extract<23:16>(v2048)
  t151 = extract<15:8>(v2048)
  t152 = extract<63:56>(v2049)
  t153 = extract<55:48>(v2049)
  t154 = extract<47:40>(v2049)
  t155 = extract<39:32>(v2049)
  t156 = extract<31:24>(v2049)
  t157 = extract<23:16>(v2049)
  t158 = extract<15:8>(v2049)
  t159 = extract<63:56>(v2055)
  t160 = extract<55:48>(v2055)
  t161 = extract<47:40>(v2055)
  t162 = extract<39:32>(v2055)
  t163 = extract<31:24>(v2055)
  t164 = extract<23:16>(v2055)
  t165 = extract<15:8>(v2055)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2051)
  t174 = extract<55:48>(v2051)
  t175 = extract<47:40>(v2051)
  t176 = extract<39:32>(v2051)
  t177 = extract<31:24>(v2051)
  t178 = extract<23:16>(v2051)
  t179 = extract<15:8>(v2051)
  t180 = extract<63:56>(v2247)
  t181 = extract<55:48>(v2247)
  t182 = extract<47:40>(v2247)
  t183 = extract<39:32>(v2247)
  t184 = extract<31:24>(v2247)
  t185 = extract<23:16>(v2247)
  t186 = extract<15:8>(v2247)
  t187 = extract<63:56>(v2058)
  t188 = extract<55:48>(v2058)
  t189 = extract<47:40>(v2058)
  t190 = extract<39:32>(v2058)
  t191 = extract<31:24>(v2058)
  t192 = extract<23:16>(v2058)
  t193 = extract<15:8>(v2058)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2057)
  t202 = extract<55:48>(v2057)
  t203 = extract<47:40>(v2057)
  t204 = extract<39:32>(v2057)
  t205 = extract<31:24>(v2057)
  t206 = extract<23:16>(v2057)
  t207 = extract<15:8>(v2057)
  t208 = (v5492 - 0x10)
  t209 = (extract<31:0>(v5533) + zext<?>(v5542))
  t210 = extract<63:56>(v5564)
  t211 = extract<55:48>(v5564)
  t212 = extract<47:40>(v5564)
  t213 = extract<39:32>(v5564)
  t214 = extract<31:24>(v5564)
  t215 = extract<23:16>(v5564)
  t216 = extract<15:8>(v5564)
  t217 = extract<31:0>(v5756)
  t218 = extract<31:0>(v5822)
  t219 = extract<31:0>(v5896)
  t220 = extract<63:56>(v5807)
  t221 = extract<55:48>(v5807)
  t222 = extract<47:40>(v5807)
  t223 = extract<39:32>(v5807)
  t224 = extract<31:24>(v5807)
  t225 = extract<23:16>(v5807)
  t226 = extract<15:8>(v5807)
  t227 = extract<31:0>(v5980)
  t228 = extract<31:0>(v6077)
  t229 = (v6116 - v6123)
  t230 = (extract<31:0>(v6140) & extract<31:0>(v6058))
  t231 = extract<63:56>(v6189)
  t232 = extract<55:48>(v6189)
  t233 = extract<47:40>(v6189)
  t234 = extract<39:32>(v6189)
  t235 = extract<31:24>(v6188)
  t236 = extract<23:16>(v6188)
  t237 = extract<15:8>(v6188)
  t238 = extract<63:56>(v6273)
  t239 = extract<55:48>(v6273)
  t240 = extract<47:40>(v6273)
  t241 = extract<39:32>(v6273)
  t242 = extract<31:24>(v6273)
  t243 = extract<23:16>(v6273)
  t244 = extract<15:8>(v6273)
  t245 = extract<63:56>(v6432)
  t246 = extract<55:48>(v6432)
  t247 = extract<47:40>(v6432)
  t248 = extract<39:32>(v6432)
  t249 = extract<31:24>(v6432)
  t250 = extract<23:16>(v6432)
  t251 = extract<15:8>(v6432)
  t252 = extract<63:56>(v6445)
  t253 = extract<55:48>(v6445)
  t254 = extract<47:40>(v6445)
  t255 = extract<39:32>(v6445)
  t256 = extract<31:24>(v6445)
  t257 = extract<23:16>(v6445)
  t258 = extract<15:8>(v6445)
  t259 = extract<63:56>(v6458)
  t260 = extract<55:48>(v6458)
  t261 = extract<47:40>(v6458)
  t262 = extract<39:32>(v6458)
  t263 = extract<31:24>(v6458)
  t264 = extract<23:16>(v6458)
  t265 = extract<15:8>(v6458)
  t266 = extract<63:56>(v6497)
  t267 = extract<55:48>(v6497)
  t268 = extract<47:40>(v6497)
  t269 = extract<39:32>(v6497)
  t270 = extract<31:24>(v6497)
  t271 = extract<23:16>(v6497)
  t272 = extract<15:8>(v6497)
  t273 = extract<63:56>(v6904)
  t274 = extract<55:48>(v6904)
  t275 = extract<47:40>(v6904)
  t276 = extract<39:32>(v6904)
  t277 = extract<31:24>(v6904)
  t278 = extract<23:16>(v6904)
  t279 = extract<15:8>(v6904)
  t280 = extract<63:56>(v7968)
  t281 = extract<55:48>(v7968)
  t282 = extract<47:40>(v7968)
  t283 = extract<39:32>(v7968)
  t284 = extract<31:24>(v7968)
  t285 = extract<23:16>(v7968)
  t286 = extract<15:8>(v7968)
  t287 = extract<63:56>(v8104)
  t288 = extract<55:48>(v8104)
  t289 = extract<47:40>(v8104)
  t290 = extract<39:32>(v8104)
  t291 = extract<31:24>(v8104)
  t292 = extract<23:16>(v8104)
  t293 = extract<15:8>(v8104)
  t294 = extract<63:56>(v8409)
  t295 = extract<55:48>(v8409)
  t296 = extract<47:40>(v8409)
  t297 = extract<39:32>(v8409)
  t298 = extract<31:24>(v8409)
  t299 = extract<23:16>(v8409)
  t300 = extract<15:8>(v8409)
  t301 = extract<63:56>(v8881)
  t302 = extract<55:48>(v8881)
  t303 = extract<47:40>(v8881)
  t304 = extract<39:32>(v8881)
  t305 = extract<31:24>(v8881)
  t306 = extract<23:16>(v8881)
  t307 = extract<15:8>(v8881)
  t308 = extract<63:56>(v8894)
  t309 = extract<55:48>(v8894)
  t310 = extract<47:40>(v8894)
  t311 = extract<39:32>(v8894)
  t312 = extract<31:24>(v8894)
  t313 = extract<23:16>(v8894)
  t314 = extract<15:8>(v8894)
  t315 = extract<63:56>(v8351)
  t316 = extract<55:48>(v8351)
  t317 = extract<47:40>(v8351)
  t318 = extract<39:32>(v8351)
  t319 = extract<31:24>(v8351)
  t320 = extract<23:16>(v8351)
  t321 = extract<15:8>(v8351)
  t322 = extract<63:56>(v9263)
  t323 = extract<55:48>(v9263)
  t324 = extract<47:40>(v9263)
  t325 = extract<39:32>(v9263)
  t326 = extract<31:24>(v9263)
  t327 = extract<23:16>(v9263)
  t328 = extract<15:8>(v9263)
  t329 = extract<63:56>(v9836)
  t330 = extract<55:48>(v9836)
  t331 = extract<47:40>(v9836)
  t332 = extract<39:32>(v9836)
  t333 = extract<31:24>(v9836)
  t334 = extract<23:16>(v9836)
  t335 = extract<15:8>(v9836)
  t336 = extract<63:56>(v9840)
  t337 = extract<55:48>(v9840)
  t338 = extract<47:40>(v9840)
  t339 = extract<39:32>(v9840)
  t340 = extract<31:24>(v9840)
  t341 = extract<23:16>(v9840)
  t342 = extract<15:8>(v9840)
  t343 = extract<63:56>(v9856)
  t344 = extract<55:48>(v9856)
  t345 = extract<47:40>(v9856)
  t346 = extract<39:32>(v9856)
  t347 = extract<31:24>(v9856)
  t348 = extract<23:16>(v9856)
  t349 = extract<15:8>(v9856)
  t350 = extract<63:56>(v9814)
  t351 = extract<55:48>(v9814)
  t352 = extract<47:40>(v9814)
  t353 = extract<39:32>(v9814)
  t354 = extract<31:24>(v9814)
  t355 = extract<23:16>(v9814)
  t356 = extract<15:8>(v9814)
  t357 = extract<63:56>(v9848)
  t358 = extract<55:48>(v9848)
  t359 = extract<47:40>(v9848)
  t360 = extract<39:32>(v9848)
  t361 = extract<31:24>(v9848)
  t362 = extract<23:16>(v9848)
  t363 = extract<15:8>(v9848)
  t364 = extract<7:0>(v10123)
  t365 = (0x2 * extract<7:0>(v10123))
  t366 = (0x3 * extract<7:0>(v10123))
  t367 = (0x4 * extract<7:0>(v10123))
  t368 = (0x5 * extract<7:0>(v10123))
  t369 = (0x6 * extract<7:0>(v10123))
  t370 = (0x7 * extract<7:0>(v10123))
  t371 = (0x8 * extract<7:0>(v10123))
  t372 = (0x9 * extract<7:0>(v10123))
  t373 = (0xa * extract<7:0>(v10123))
  t374 = (0xb * extract<7:0>(v10123))
  t375 = (0xc * extract<7:0>(v10123))
  t376 = (0xd * extract<7:0>(v10123))
  t377 = (0xe * extract<7:0>(v10123))
  t378 = (0xf * extract<7:0>(v10123))
  t379 = (0x10 * extract<7:0>(v10123))
  t380 = (0x11 * extract<7:0>(v10123))
  t381 = (0x12 * extract<7:0>(v10123))
  t382 = (0x13 * extract<7:0>(v10123))
  t383 = (0x14 * extract<7:0>(v10123))
  t384 = (0x15 * extract<7:0>(v10123))
  t385 = (0x16 * extract<7:0>(v10123))
  t386 = (0x17 * extract<7:0>(v10123))
  t387 = (0x18 * extract<7:0>(v10123))
  t388 = (0x19 * extract<7:0>(v10123))
  t389 = (0x1a * extract<7:0>(v10123))
  t390 = (0x1b * extract<7:0>(v10123))
  t391 = (0x1c * extract<7:0>(v10123))
  t392 = (0x1d * extract<7:0>(v10123))
  t393 = (0x1e * extract<7:0>(v10123))
  t394 = (0x1f * extract<7:0>(v10123))
  t395 = (0x20 * extract<7:0>(v10123))
  t396 = (0x21 * extract<7:0>(v10123))
  t397 = (0x22 * extract<7:0>(v10123))
  t398 = (0x23 * extract<7:0>(v10123))
  t399 = (0x24 * extract<7:0>(v10123))
  t400 = (0x25 * extract<7:0>(v10123))
  t401 = (0x26 * extract<7:0>(v10123))
  t402 = (0x27 * extract<7:0>(v10123))
  t403 = (0x28 * extract<7:0>(v10123))
  t404 = (0x29 * extract<7:0>(v10123))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18151d58b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ab9504: mov rbp, rsp
    rbp = v2770;

    // 0x180ab950e: mov rax, r12
    rax = v2673;

    // 0x180ab9511: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180ab9519: mov rcx, rax
    rcx = v2792;

    // 0x180ab952d: mov rdx, r12
    rdx = v2794;

    // 0x180ab953f: mov rax, r12
    rax = v2794;

    // 0x180ab954b: mov rbx, rax
    rbx = v2842;

    // 0x180ab955f: mov r10, r12
    r10 = v2794;

    // 0x180ab9562: xor r10, r9
    r10 = v2876;

    // 0x180ab9569: mov rax, r10
    rax = v2887;

    // 0x180ab9570: mov r8, qword ptr [rcx + 0x198]
    r8 = v2731;

    // 0x180ab9585: mov rdi, r10
    rdi = v2887;

    // 0x180ab9593: or rsi, r11
    rsi = v2833;

    // 0x180ab95a0: mov r14, r12
    r14 = v2794;

    // 0x180ab95a3: xor r14, rdx
    r14 = v2951;

    // 0x180ab95aa: mov rax, r14
    rax = v2962;

    // 0x180ab95b1: mov r11, r14
    r11 = v2962;

    // 0x180ab95da: mov r9, r12
    r9 = v2794;

    // 0x180ab95dd: xor r9, r14
    r9 = v3024;

    // 0x180ab95e4: mov rax, r9
    rax = v3035;

    // 0x180ab95eb: mov r10, r9
    r10 = v3035;

    // 0x180ab9631: or rcx, rax
    rcx = v3079;

    // 0x180ab9642: mov r11, r12
    r11 = v2794;

    // 0x180ab9645: xor r11, r9
    r11 = v3139;

    // 0x180ab964c: mov rax, r11
    rax = v3150;

    // 0x180ab9653: mov r15, r11
    r15 = v3150;

    // 0x180ab9686: imul r14, rax
    r14 = v3115;

    // 0x180ab96b0: mov rdx, rcx
    rdx = v3268;

    // 0x180ab9737: mov rax, r12
    rax = v2794;

    // 0x180ab974b: mov rcx, r12
    rcx = v2794;

    // 0x180ab976d: or r9, rax
    r9 = v3461;

    // 0x180ab9772: mov rdx, r12
    rdx = v2794;

    // 0x180ab9790: mov r11, r12
    r11 = v2794;

    // 0x180ab9793: xor r11, rsi
    r11 = v3590;

    // 0x180ab979a: mov rax, r11
    rax = v3601;

    // 0x180ab97a9: mov r15, r11
    r15 = v3601;

    // 0x180ab97c4: or r9, rdx
    r9 = v3651;

    // 0x180ab97d8: mov rdx, r12
    rdx = v2794;

    // 0x180ab97db: xor rdx, rsi
    rdx = v3676;

    // 0x180ab97e2: mov rax, rdx
    rax = v3687;

    // 0x180ab97e9: mov r11, rdx
    r11 = v3687;

    // 0x180ab9818: mov rax, r12
    rax = v2794;

    // 0x180ab981b: xor rax, rdi
    rax = v3747;

    // 0x180ab9822: mov rsi, rax
    rsi = v3758;

    // 0x180ab9829: mov r15, rax
    r15 = v3758;

    // 0x180ab986f: mov rax, r12
    rax = v2794;

    // 0x180ab9872: xor rax, r10
    rax = v3848;

    // 0x180ab9879: mov rdx, rax
    rdx = v3859;

    // 0x180ab9880: mov rdi, rax
    rdi = v3859;

    // 0x180ab98b6: mov rax, qword ptr [rbp - 0x20]
    rax = v3367;

    // 0x180ab98ba: sub r9, rax
    r9 = v3940;

    // 0x180ab98bd: add r9, r15
    r9 = v3950;

    // 0x180ab98c0: add rax, r14
    rax = v3329;

    // 0x180ab98ce: mov rsi, rcx
    rsi = v3985;

    // 0x180ab98d1: sub rsi, r12
    rsi = v3987;

    // 0x180ab98d4: mov r10, qword ptr [rbp - 0x38]
    r10 = v3215;

    // 0x180ab98d8: mov rax, r10
    rax = v3997;

    // 0x180ab98db: imul rax, rsi
    rax = v3989;

    // 0x180ab98e6: mov rdx, r14
    rdx = v4005;

    // 0x180ab98e9: sub rdx, r12
    rdx = v4007;

    // 0x180ab98f6: add rax, r12
    rax = v4001;

    // 0x180ab98f9: mov r11, qword ptr [rbp - 8]
    r11 = v3354;

    // 0x180ab9901: add rax, rdx
    rax = v4037;

    // 0x180ab990b: sub rsi, rdx
    rsi = v4029;

    // 0x180ab990e: mov r8, rsi
    r8 = v4070;

    // 0x180ab991b: mov r15, qword ptr [rbp - 0x10]
    r15 = v2900;

    // 0x180ab993f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x180ab9946: mov rdx, qword ptr [rdx + 0x50]
    rdx = v2234;

    // 0x180ab9961: mov rax, qword ptr [rbp - 0x18]
    rax = v3424;

    // 0x180ab9969: add rdx, rsi
    rdx = v4143;

    // 0x180ab999f: mov rdi, rbx
    rdi = v2859;

    // 0x180ab99af: or rdx, rax
    rdx = v4210;

    // 0x180ab99b2: mov rax, rcx
    rax = v3985;

    // 0x180ab99b8: imul rax, r10
    rax = v4264;

    // 0x180ab99bc: mov rcx, r10
    rcx = v3997;

    // 0x180ab99c2: mov rdx, r14
    rdx = v4005;

    // 0x180ab99cc: mov r8, rdx
    r8 = v4296;

    // 0x180ab99e4: mov r14, qword ptr [rbp - 0x30]
    r14 = v3470;

    // 0x180ab99f4: or r11, rdx
    r11 = v4306;

    // 0x180ab99ff: mov r10, qword ptr [rbp - 0x28]
    r10 = v3549;

    // 0x180ab9a1a: or r11, rdx
    r11 = v4389;

    // 0x180ab9a2e: sub r11, r8
    r11 = v4417;

    // 0x180ab9a31: add r11, rdx
    r11 = v4425;

    // 0x180ab9a34: add r8, rax
    r8 = v4278;

    // 0x180ab9a43: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2904;

    // 0x180ab9a4b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3424;

    // 0x180ab9a7f: or rsi, rdx
    rsi = v4521;

    // 0x180ab9a8c: imul r15, rcx
    r15 = v4562;

    // 0x180ab9abe: or r8, rdx
    r8 = v4600;

    // 0x180ab9adc: or r8, rdx
    r8 = v4675;

    // 0x180ab9ae6: mov rdx, rcx
    rdx = v4689;

    // 0x180ab9af3: sub r8, rdi
    r8 = v4705;

    // 0x180ab9af6: add r8, rdx
    r8 = v4713;

    // 0x180ab9af9: add rdi, r15
    rdi = v4574;

    // 0x180ab9b03: mov rax, qword ptr [rbp - 0x18]
    rax = v3424;

    // 0x180ab9b12: mov r14, qword ptr [rbp - 0x10]
    r14 = v2900;

    // 0x180ab9b57: mov r10, qword ptr [rbp - 0x58]
    r10 = v2859;

    // 0x180ab9b65: or rsi, rdx
    rsi = v4831;

    // 0x180ab9b68: mov r15, rsi
    r15 = v4865;

    // 0x180ab9b82: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4120;

    // 0x180ab9b9e: mov rsi, rcx
    rsi = v4689;

    // 0x180ab9ba4: mov rax, qword ptr [rbp - 0x38]
    rax = v3215;

    // 0x180ab9ba8: imul rsi, rax
    rsi = v4925;

    // 0x180ab9bb3: mov r9, r8
    r9 = v4939;

    // 0x180ab9bc6: mov rsi, qword ptr [rbp - 8]
    rsi = v3354;

    // 0x180ab9bd9: mov r9, r10
    r9 = v4846;

    // 0x180ab9be4: or r9, rdx
    r9 = v4916;

    // 0x180ab9be7: mov r10, rcx
    r10 = v4689;

    // 0x180ab9bed: imul r10, rax
    r10 = v5029;

    // 0x180ab9bf4: mov rdx, r8
    rdx = v4939;

    // 0x180ab9bfe: mov r9, rdx
    r9 = v5059;

    // 0x180ab9c15: mov rax, qword ptr [rbp - 0x30]
    rax = v3470;

    // 0x180ab9c1b: mov rsi, rax
    rsi = v5095;

    // 0x180ab9c22: or rbx, rsi
    rbx = v5069;

    // 0x180ab9c46: or rbx, rsi
    rbx = v5152;

    // 0x180ab9c49: mov rax, rcx
    rax = v4689;

    // 0x180ab9c53: mov rcx, rbx
    rcx = v5166;

    // 0x180ab9c5d: sub rcx, r9
    rcx = v5200;

    // 0x180ab9c60: add rcx, rax
    rcx = v5208;

    // 0x180ab9c63: mov r13, rcx
    r13 = v5216;

    // 0x180ab9c66: add r9, r10
    r9 = v5041;

    // 0x180ab9c87: mov r9, r14
    r9 = v4765;

    // 0x180ab9caa: mov r14, qword ptr [rbp - 0x18]
    r14 = v3424;

    // 0x180ab9cb2: add rax, rsi
    rax = v5303;

    // 0x180ab9cc6: mov rax, r9
    rax = v5263;

    // 0x180ab9ccc: mov r9, qword ptr [rbp - 0x88]
    r9 = v2792;

    // 0x180ab9cd3: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2398;

    // 0x180ab9ced: imul rsi, qword ptr [rbp - 0x108]
    rsi = v5359;

    // 0x180ab9d25: mov rcx, r8
    rcx = v4939;

    // 0x180ab9d2e: mov r8, qword ptr [rbp - 0x40]
    r8 = v3268;

    // 0x180ab9d36: add rcx, rdi
    rcx = v5425;

    // 0x180ab9d40: sub rdx, rdi
    rdx = v5433;

    // 0x180ab9d50: mov rdi, rcx
    rdi = v5476;

    // 0x180ab9d53: mov rsi, qword ptr [r9 + 0xb8]
    rsi = v2054;

    // 0x180ab9d5a: lea rcx, [rsi + 0x10]
    rcx = t1;

    // 0x180ab9d68: and rdx, rcx
    rdx = t2;

    // 0x180ab9d81: mov rcx, rsi
    rcx = v5486;

    // 0x180ab9d84: mov r9, rsi
    r9 = v5486;

    // 0x180ab9d87: shr rcx, 0x25
    rcx = t3;

    // 0x180ab9d8f: adc ecx, 0
    rcx = t4;

    // 0x180ab9d92: shl rcx, 0x25
    rcx = t5;

    // 0x180ab9d96: or rcx, rdx
    rcx = t6;

    // 0x180ab9da4: mov rax, r15
    rax = v4872;

    // 0x180ab9db3: sub rcx, r15
    rcx = t7;

    // 0x180ab9db6: mov rdx, rsi
    rdx = v5486;

    // 0x180ab9db9: sbb rdx, r12
    rdx = t8;

    // 0x180ab9dc4: mov rsi, rcx
    rsi = v5635;

    // 0x180ab9dc7: add rsi, r15
    rsi = v4872;

    // 0x180ab9dca: mov rdi, rdx
    rdi = v5631;

    // 0x180ab9dcd: mov r8, r12
    r8 = v2794;

    // 0x180ab9dd3: sub rax, rcx
    rax = v5595;

    // 0x180ab9dd6: sbb r10, rdx
    r10 = v5605;

    // 0x180ab9de7: add rax, rsi
    rax = v5641;

    // 0x180ab9e05: mov r15, r9
    r15 = v5531;

    // 0x180ab9e08: xor r15, rdx
    r15 = t9;

    // 0x180ab9e0b: imul r15, rdx
    r15 = t10;

    // 0x180ab9e0f: mov rdi, r15
    rdi = v5750;

    // 0x180ab9e12: shr rdi, 0x3c
    rdi = t11;

    // 0x180ab9e16: mov rax, qword ptr [rbp - 0x10]
    rax = v2900;

    // 0x180ab9e22: mov r10, r15
    r10 = v5750;

    // 0x180ab9e27: shr r10, cl
    r10 = t12;

    // 0x180ab9e2a: mov ecx, edi
    rcx = t13;

    // 0x180ab9e2c: shr r10, cl
    r10 = t14;

    // 0x180ab9e39: mov r13, r9
    r13 = v5531;

    // 0x180ab9e3c: mov r14, r9
    r14 = v5531;

    // 0x180ab9e3f: xor r13, rsi
    r13 = t15;

    // 0x180ab9e42: imul r13, rsi
    r13 = t16;

    // 0x180ab9e46: mov rdi, r13
    rdi = v5816;

    // 0x180ab9e49: shr rdi, 0x3c
    rdi = t17;

    // 0x180ab9e4d: mov r9, r13
    r9 = v5816;

    // 0x180ab9e52: shr r9, cl
    r9 = t18;

    // 0x180ab9e55: mov ecx, edi
    rcx = t19;

    // 0x180ab9e57: shr r9, cl
    r9 = t20;

    // 0x180ab9e5a: xor r10, r15
    r10 = t21;

    // 0x180ab9e5d: imul r10, rdx
    r10 = t22;

    // 0x180ab9e61: xor r9, r13
    r9 = t23;

    // 0x180ab9e64: imul r9, rsi
    r9 = t24;

    // 0x180ab9e68: xor r10, r9
    r10 = t25;

    // 0x180ab9e75: mov r13, r14
    r13 = v5807;

    // 0x180ab9e78: xor r13, rsi
    r13 = t26;

    // 0x180ab9e7b: imul r13, rsi
    r13 = t27;

    // 0x180ab9e7f: mov rdi, r13
    rdi = v5890;

    // 0x180ab9e82: shr rdi, 0x3c
    rdi = t28;

    // 0x180ab9e86: mov r15, r13
    r15 = v5890;

    // 0x180ab9e8b: shr r15, cl
    r15 = t29;

    // 0x180ab9e8e: mov ecx, edi
    rcx = t30;

    // 0x180ab9e90: shr r15, cl
    r15 = t31;

    // 0x180ab9e9d: add rdx, r10
    rdx = t32;

    // 0x180ab9ea0: xor r15, r13
    r15 = t33;

    // 0x180ab9ea3: imul r15, rsi
    r15 = t34;

    // 0x180ab9ea7: xor r15, r9
    r15 = t35;

    // 0x180ab9eae: mov rsi, r14
    rsi = v5807;

    // 0x180ab9ebb: xor rsi, rax
    rsi = t36;

    // 0x180ab9ebe: imul rsi, rax
    rsi = t37;

    // 0x180ab9ec2: mov rdi, rsi
    rdi = v5974;

    // 0x180ab9ec5: shr rdi, 0x3c
    rdi = t38;

    // 0x180ab9ec9: mov r10, rsi
    r10 = v5974;

    // 0x180ab9ece: shr r10, cl
    r10 = t39;

    // 0x180ab9ed1: mov ecx, edi
    rcx = t40;

    // 0x180ab9ed3: shr r10, cl
    r10 = t41;

    // 0x180ab9ee0: xor rcx, r15
    rcx = t42;

    // 0x180ab9ee3: xor r10, rsi
    r10 = t43;

    // 0x180ab9ee6: imul r10, rax
    r10 = t44;

    // 0x180ab9eea: xor r10, r9
    r10 = t45;

    // 0x180ab9ef7: xor rsi, r10
    rsi = t46;

    // 0x180ab9efd: or rsi, rcx
    rsi = t47;

    // 0x180ab9f00: sete r10b
    r10 = t48;

    // 0x180ab9f0e: mov r15, r14
    r15 = v5807;

    // 0x180ab9f11: xor r15, rsi
    r15 = t49;

    // 0x180ab9f14: imul r15, rsi
    r15 = t50;

    // 0x180ab9f18: mov rdi, r15
    rdi = v6071;

    // 0x180ab9f1b: shr rdi, 0x3c
    rdi = t51;

    // 0x180ab9f1f: mov r13, r15
    r13 = v6071;

    // 0x180ab9f24: shr r13, cl
    r13 = t52;

    // 0x180ab9f27: mov ecx, edi
    rcx = t53;

    // 0x180ab9f29: shr r13, cl
    r13 = t54;

    // 0x180ab9f2c: xor r13, r15
    r13 = t55;

    // 0x180ab9f2f: imul r13, rsi
    r13 = t56;

    // 0x180ab9f33: xor r13, r9
    r13 = t57;

    // 0x180ab9f45: sete sil
    rsi = t58;

    // 0x180ab9f53: mov r15, r12
    r15 = v2794;

    // 0x180ab9f56: xor r15, rax
    r15 = v6142;

    // 0x180ab9f5d: mov rdi, r15
    rdi = v6153;

    // 0x180ab9f64: mov rbx, r15
    rbx = v6153;

    // 0x180ab9f76: and esi, r10d
    rsi = t59;

    // 0x180ab9f87: mov r13, r8
    r13 = v5651;

    // 0x180ab9f8a: xor r13, r9
    r13 = v6207;

    // 0x180ab9f91: mov rdi, r13
    rdi = v6218;

    // 0x180ab9f98: mov r10, r13
    r10 = v6218;

    // 0x180ab9fb4: imul rdx, rsi
    rdx = t60;

    // 0x180ab9fbc: mov r13, qword ptr [rbp - 0x108]
    r13 = v3300;

    // 0x180ab9fd3: sub r9, rdx
    r9 = t61;

    // 0x180ab9fdd: imul r9, rax
    r9 = v6301;

    // 0x180aba00b: mov rbx, r8
    rbx = v5651;

    // 0x180aba00e: xor rbx, rsi
    rbx = v6373;

    // 0x180aba015: mov rdi, rbx
    rdi = v6384;

    // 0x180aba01c: mov r15, rbx
    r15 = v6384;

    // 0x180aba02a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x180aba031: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x180aba038: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180aba043: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180aba051: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x180aba07b: mov rcx, qword ptr [rdi + 0x178]
    rcx = v2057;

    // 0x180aba09e: mov rax, qword ptr [rbp - 0x20]
    rax = v3966;

    // 0x180aba0a2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4176;

    // 0x180aba0ad: mov rax, qword ptr [rbp - 0xd0]
    rax = v4051;

    // 0x180aba0b4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4157;

    // 0x180aba0bb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4191;

    // 0x180aba0f7: mov rbx, r8
    rbx = v5651;

    // 0x180aba0fa: xor rbx, rsi
    rbx = v6601;

    // 0x180aba101: mov rdi, rbx
    rdi = v6612;

    // 0x180aba108: mov r14, rbx
    r14 = v6612;

    // 0x180aba152: mov r14, r8
    r14 = v5651;

    // 0x180aba155: xor r14, rsi
    r14 = v6717;

    // 0x180aba15c: mov rdi, r14
    rdi = v6728;

    // 0x180aba163: mov r15, r14
    r15 = v6728;

    // 0x180aba171: mov rax, qword ptr [rbp - 0xb0]
    rax = v4441;

    // 0x180aba18c: add r9, qword ptr [rbp - 8]
    r9 = t62;

    // 0x180aba190: sub r15, r9
    r15 = t63;

    // 0x180aba19d: add rdi, r15
    rdi = t64;

    // 0x180aba1a5: mov rbx, rax
    rbx = v6815;

    // 0x180aba1b6: mov r14, r8
    r14 = v5651;

    // 0x180aba1b9: mov r11, r8
    r11 = v5651;

    // 0x180aba1bc: xor r11, r10
    r11 = v6835;

    // 0x180aba1c3: mov rsi, r11
    rsi = v6848;

    // 0x180aba1ca: mov r8, qword ptr [rbp - 0x10]
    r8 = v2900;

    // 0x180aba1d5: mov rdx, r11
    rdx = v6848;

    // 0x180aba1e6: add rdi, r9
    rdi = v6787;

    // 0x180aba1e9: xor rdx, r11
    rdx = v6848;

    // 0x180aba1fa: mov r10, r14
    r10 = v6837;

    // 0x180aba1fd: xor r10, r9
    r10 = v6923;

    // 0x180aba204: mov rsi, r10
    rsi = v6934;

    // 0x180aba20b: mov r11, r10
    r11 = v6934;

    // 0x180aba218: xor r11, r10
    r11 = v6934;

    // 0x180aba239: mov r11, r14
    r11 = v6837;

    // 0x180aba23c: mov r13, r14
    r13 = v6837;

    // 0x180aba23f: xor r11, r10
    r11 = v6994;

    // 0x180aba246: mov rsi, r11
    rsi = v7007;

    // 0x180aba24d: mov rbx, r11
    rbx = v7007;

    // 0x180aba25a: xor rbx, r11
    rbx = v7007;

    // 0x180aba271: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3268;

    // 0x180aba284: sub r12, rdi
    r12 = t65;

    // 0x180aba296: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4769;

    // 0x180aba29d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4812;

    // 0x180aba2ba: xor r14, r11
    r14 = v7120;

    // 0x180aba2c1: mov rsi, r14
    rsi = v7129;

    // 0x180aba2c8: mov r15, r14
    r15 = v7129;

    // 0x180aba2d5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4729;

    // 0x180aba2dc: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4750;

    // 0x180aba2e7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4895;

    // 0x180aba2ee: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4959;

    // 0x180aba2f5: mov r8, qword ptr [rbp - 0x180]
    r8 = v4980;

    // 0x180aba300: xor r15, r14
    r15 = v7129;

    // 0x180aba329: mov r11, rsi
    r11 = v7231;

    // 0x180aba33a: mov r9, r13
    r9 = v6998;

    // 0x180aba33d: xor r9, r8
    r9 = v7251;

    // 0x180aba344: mov rsi, r9
    rsi = v7262;

    // 0x180aba34b: mov r10, r9
    r10 = v7262;

    // 0x180aba358: xor r10, r9
    r10 = v7262;

    // 0x180aba369: mov rdx, r10
    rdx = v7306;

    // 0x180aba36c: mov rsi, rdi
    rsi = v6904;

    // 0x180aba376: sub rdx, rdi
    rdx = t66;

    // 0x180aba379: mov r14, r12
    r14 = v7101;

    // 0x180aba383: sub rdx, r12
    rdx = v7339;

    // 0x180aba390: mov r10, r13
    r10 = v6998;

    // 0x180aba393: xor r10, r9
    r10 = v7368;

    // 0x180aba39a: mov rax, r10
    rax = v7379;

    // 0x180aba3a1: mov r8, r10
    r8 = v7379;

    // 0x180aba3bb: add rdi, rdx
    rdi = t67;

    // 0x180aba3cf: mov r9, r13
    r9 = v6998;

    // 0x180aba3d2: xor r9, rdx
    r9 = v7435;

    // 0x180aba3d9: mov rax, r9
    rax = v7446;

    // 0x180aba3e0: mov r10, r9
    r10 = v7446;

    // 0x180aba3f8: mov rax, qword ptr [rbp - 0x10]
    rax = v2900;

    // 0x180aba407: mov r12, qword ptr [rbp - 0x18]
    r12 = v3424;

    // 0x180aba412: add r9, rsi
    r9 = v7326;

    // 0x180aba41f: sub r11, r9
    r11 = t68;

    // 0x180aba453: mov r14, r13
    r14 = v6998;

    // 0x180aba456: xor r14, rdx
    r14 = v7588;

    // 0x180aba45d: mov rax, r14
    rax = v7599;

    // 0x180aba464: mov r15, r14
    r15 = v7599;

    // 0x180aba4a3: mov r15, r13
    r15 = v6998;

    // 0x180aba4a6: mov rdx, r13
    rdx = v6998;

    // 0x180aba4b0: xor r15, r14
    r15 = v7685;

    // 0x180aba4b7: mov rax, r15
    rax = v7709;

    // 0x180aba4be: mov r13, r15
    r13 = v7709;

    // 0x180aba4cb: mov rax, qword ptr [rbp - 0x48]
    rax = v5226;

    // 0x180aba4cf: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5307;

    // 0x180aba4d6: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5499;

    // 0x180aba510: xor rdx, r14
    rdx = v7805;

    // 0x180aba517: mov rax, rdx
    rax = v7814;

    // 0x180aba51e: mov r13, rdx
    r13 = v7814;

    // 0x180aba533: mov r12, rax
    r12 = v7856;

    // 0x180aba547: mov rax, r13
    rax = v7876;

    // 0x180aba54a: sub rax, qword ptr [rbp - 0x90]
    rax = t69;

    // 0x180aba551: sub rax, qword ptr [rbp - 0xb0]
    rax = v7896;

    // 0x180aba558: sub rax, rdi
    rax = v7904;

    // 0x180aba55b: sub rax, r11
    rax = v7912;

    // 0x180aba568: add rcx, rax
    rcx = t70;

    // 0x180aba56b: add r9, qword ptr [rbp - 0x68]
    r9 = t71;

    // 0x180aba56f: add r9, r11
    r9 = v7938;

    // 0x180aba57c: add rax, r9
    rax = t72;

    // 0x180aba583: add rax, rcx
    rax = v7956;

    // 0x180aba58a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6688;

    // 0x180aba5b0: mov rdi, qword ptr [rbp - 0x158]
    rdi = v6458;

    // 0x180aba5b7: mov r8, qword ptr [rbp - 0x160]
    r8 = v6432;

    // 0x180aba5be: sub r8, rdi
    r8 = t73;

    // 0x180aba5ec: mov r13, qword ptr [rbp - 0x20]
    r13 = v7231;

    // 0x180aba603: add rax, rdi
    rax = v8016;

    // 0x180aba617: mov r15, qword ptr [rbp - 0x10]
    r15 = v2900;

    // 0x180aba61e: mov r9, qword ptr [rbp - 0x170]
    r9 = v6445;

    // 0x180aba625: sub rcx, r9
    rcx = t74;

    // 0x180aba632: add rax, rcx
    rax = t75;

    // 0x180aba635: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6815;

    // 0x180aba639: or rcx, qword ptr [rbp - 0x78]
    rcx = v6309;

    // 0x180aba644: imul rax, rcx
    rax = v8146;

    // 0x180aba655: lea rcx, [r9 + rax]
    rcx = t76;

    // 0x180aba659: sub rsi, rcx
    rsi = t77;

    // 0x180aba666: add r8, rsi
    r8 = t78;

    // 0x180aba678: imul rsi, r9
    rsi = t79;

    // 0x180aba67c: add rax, r8
    rax = v8174;

    // 0x180aba67f: sub rsi, rax
    rsi = t80;

    // 0x180aba682: neg rax
    rax = t81;

    // 0x180aba685: mov rdi, rax
    rdi = v8233;

    // 0x180aba688: sub rdi, r9
    rdi = t82;

    // 0x180aba698: add rdi, r9
    rdi = t83;

    // 0x180aba69f: sub rdi, rsi
    rdi = v8260;

    // 0x180aba6ac: add r9, rdi
    r9 = t84;

    // 0x180aba6af: add r8, rcx
    r8 = v8187;

    // 0x180aba6b2: sub rax, rsi
    rax = v8233;

    // 0x180aba6b5: add r8, rsi
    r8 = v8290;

    // 0x180aba6b8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7538;

    // 0x180aba6c0: sub rax, r9
    rax = v8298;

    // 0x180aba6c3: add r8, r9
    r8 = v8306;

    // 0x180aba6ce: add r8, rax
    r8 = v8328;

    // 0x180aba6d5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5807;

    // 0x180aba6d9: mov rcx, rdi
    rcx = v8368;

    // 0x180aba6dc: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v5564;

    // 0x180aba6e3: sub rcx, r14
    rcx = t85;

    // 0x180aba6ec: or rax, r12
    rax = v8384;

    // 0x180aba6ef: or rax, r13
    rax = v8391;

    // 0x180aba6f2: imul rax, rcx
    rax = v8374;

    // 0x180aba6f6: add rax, r14
    rax = t86;

    // 0x180aba700: mov rax, qword ptr [rbp - 0x130]
    rax = v6484;

    // 0x180aba707: mov r10, rax
    r10 = v8428;

    // 0x180aba712: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6471;

    // 0x180aba719: sbb rdx, rcx
    rdx = v8440;

    // 0x180aba71c: mov r9, qword ptr [rbp - 0x80]
    r9 = v4872;

    // 0x180aba720: sub r9, rax
    r9 = v8452;

    // 0x180aba723: mov r13, qword ptr [rbp - 0x128]
    r13 = v6998;

    // 0x180aba72a: mov rbx, r13
    rbx = v8462;

    // 0x180aba72d: sbb rbx, rcx
    rbx = v8464;

    // 0x180aba73c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3300;

    // 0x180aba748: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6360;

    // 0x180aba759: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3268;

    // 0x180aba764: mov r12, r15
    r12 = v8125;

    // 0x180aba76b: imul r9, rsi
    r9 = v8454;

    // 0x180aba76f: mov r11, r9
    r11 = v8556;

    // 0x180aba783: add r14, r10
    r14 = t87;

    // 0x180aba786: mov rsi, rdx
    rsi = v8588;

    // 0x180aba789: adc rsi, rdi
    rsi = t88;

    // 0x180aba794: sub r11, r14
    r11 = v8562;

    // 0x180aba797: sbb rax, rsi
    rax = v8572;

    // 0x180aba79a: mov r15, qword ptr [rbp - 0x18]
    r15 = v3424;

    // 0x180aba7a1: mov rdi, rax
    rdi = v8630;

    // 0x180aba7a4: mov r12, qword ptr [rbp - 0x20]
    r12 = v7231;

    // 0x180aba7ac: mov rcx, r11
    rcx = v8622;

    // 0x180aba7b3: sub r10, r14
    r10 = v8580;

    // 0x180aba7b6: sbb rdx, rsi
    rdx = v8588;

    // 0x180aba7c0: sub r10, rcx
    r10 = v8677;

    // 0x180aba7c3: sbb rdx, rdi
    rdx = v8685;

    // 0x180aba7f2: sub r11, rcx
    r11 = v8622;

    // 0x180aba7f5: sbb rax, rdi
    rax = v8630;

    // 0x180aba7f8: sub r11, r10
    r11 = v8755;

    // 0x180aba7fb: sbb rax, rdx
    rax = v8763;

    // 0x180aba80a: add r14, qword ptr [rbp - 0x130]
    r14 = v6484;

    // 0x180aba81b: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v5447;

    // 0x180aba822: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v5514;

    // 0x180aba82e: add r14, r9
    r14 = v8556;

    // 0x180aba834: add r14, rcx
    r14 = v8847;

    // 0x180aba83a: mov r12, qword ptr [rbp - 0x88]
    r12 = v2792;

    // 0x180aba841: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7968;

    // 0x180aba849: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8104;

    // 0x180aba855: add r14, r10
    r14 = v8863;

    // 0x180aba863: add r14, r11
    r14 = v8907;

    // 0x180aba877: mov r15, qword ptr [rbp - 0x128]
    r15 = v6998;

    // 0x180aba882: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6189;

    // 0x180aba894: mov rax, rcx
    rax = v8962;

    // 0x180aba89b: add rax, rdi
    rax = v8956;

    // 0x180aba8aa: add rdx, rcx
    rdx = v8982;

    // 0x180aba8ad: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4872;

    // 0x180aba8b1: add rdi, rdx
    rdi = v9000;

    // 0x180aba8b4: imul rdi, qword ptr [rbp - 0x100]
    rdi = v9002;

    // 0x180aba8c3: add rcx, r8
    rcx = v9018;

    // 0x180aba8c6: add rdx, qword ptr [rbp - 0x38]
    rdx = v5166;

    // 0x180aba8ca: add rax, rdi
    rax = v9010;

    // 0x180aba8d0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7231;

    // 0x180aba8d4: or rdi, qword ptr [rbp - 8]
    rdi = v7088;

    // 0x180aba8dc: add rax, rdi
    rax = v9042;

    // 0x180aba8df: sub rdx, rdi
    rdx = v9050;

    // 0x180aba8e2: sub rcx, rdi
    rcx = v9026;

    // 0x180aba8ea: add rax, rdx
    rax = v9071;

    // 0x180aba8ed: sub rcx, rdx
    rcx = v9087;

    // 0x180aba8f5: add rcx, rax
    rcx = v9099;

    // 0x180aba8f8: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v6512;

    // 0x180aba8ff: sub r15, r10
    r15 = v8954;

    // 0x180aba907: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v6499;

    // 0x180aba90e: sbb rdi, r9
    rdi = v9137;

    // 0x180aba911: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8512;

    // 0x180aba915: mov r8, rbx
    r8 = v9149;

    // 0x180aba920: mov rax, rbx
    rax = v9157;

    // 0x180aba923: add rax, r10
    rax = v9127;

    // 0x180aba926: mov rdx, r8
    rdx = v9153;

    // 0x180aba92c: mov r11, qword ptr [rbp - 0x58]
    r11 = v5807;

    // 0x180aba930: sub r11, r10
    r11 = v9181;

    // 0x180aba939: sbb r10, r9
    r10 = t89;

    // 0x180aba93c: mov r9, rbx
    r9 = v9157;

    // 0x180aba948: sbb r13, r8
    r13 = v9211;

    // 0x180aba94b: sub r11, rbx
    r11 = v9183;

    // 0x180aba94e: sbb r10, r8
    r10 = t90;

    // 0x180aba951: mov r8, qword ptr [rbp - 0x40]
    r8 = v8532;

    // 0x180aba95d: add rax, r11
    rax = v9243;

    // 0x180aba963: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8409;

    // 0x180aba972: sub r9, r11
    r9 = v9203;

    // 0x180aba975: mov r8, r13
    r8 = v9213;

    // 0x180aba978: sbb r8, r10
    r8 = v9284;

    // 0x180aba983: mov rsi, r8
    rsi = v9286;

    // 0x180aba986: mov r10, r8
    r10 = v9286;

    // 0x180aba989: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7231;

    // 0x180aba991: mov r8, r9
    r8 = v9276;

    // 0x180aba998: add rax, r8
    rax = v9317;

    // 0x180aba9a6: add r15, r9
    r15 = v9276;

    // 0x180aba9ac: sub r15, r8
    r15 = v9348;

    // 0x180aba9af: sbb rdi, rsi
    rdi = v9356;

    // 0x180aba9b2: mov r14, qword ptr [rbp - 0x10]
    r14 = v8640;

    // 0x180aba9be: add rax, r15
    rax = v9386;

    // 0x180aba9cc: sub r9, r8
    r9 = v9276;

    // 0x180aba9cf: mov rcx, r10
    rcx = v9307;

    // 0x180aba9d2: sbb rcx, rsi
    rcx = v9425;

    // 0x180aba9d5: sub r9, r15
    r9 = v9417;

    // 0x180aba9d8: sbb rcx, rdi
    rcx = v9427;

    // 0x180aba9db: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8729;

    // 0x180aba9e7: add r9, rax
    r9 = v9390;

    // 0x180abaa12: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7876;

    // 0x180abaa19: sub rdx, rax
    rdx = v9513;

    // 0x180abaa29: add rax, qword ptr [rbp - 0x68]
    rax = v6419;

    // 0x180abaa3a: mov r11, qword ptr [rbp - 0x48]
    r11 = v7863;

    // 0x180abaa42: add rdx, rcx
    rdx = v9543;

    // 0x180abaa57: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6189;

    // 0x180abaa5b: imul rax, rcx
    rax = t91;

    // 0x180abaa69: imul rdx, rcx
    rdx = t92;

    // 0x180abaa77: add rcx, rdx
    rcx = t93;

    // 0x180abaa7a: imul rcx, qword ptr [rbp - 0x78]
    rcx = v9592;

    // 0x180abaa7f: sub rdx, rcx
    rdx = t94;

    // 0x180abaa8c: add rsi, rdx
    rsi = t95;

    // 0x180abaa94: sub rdx, rsi
    rdx = v9604;

    // 0x180abaaa1: add rdi, rdx
    rdi = t96;

    // 0x180abaaa9: sub rdx, rdi
    rdx = v9626;

    // 0x180abaab6: add r8, rdx
    r8 = t97;

    // 0x180abaabd: sub rdx, r8
    rdx = v9648;

    // 0x180abaaca: add r9, rdx
    r9 = t98;

    // 0x180abaad2: sub rdx, r9
    rdx = v9670;

    // 0x180abaadf: add r10, rdx
    r10 = t99;

    // 0x180abaae6: add rax, qword ptr [rbp - 0x140]
    rax = t100;

    // 0x180abaaed: add rax, rcx
    rax = t101;

    // 0x180abaaf0: add rax, rsi
    rax = v9722;

    // 0x180abaaf3: add rax, rdi
    rax = v9730;

    // 0x180abaaf6: add rax, r8
    rax = v9738;

    // 0x180abaaf9: add rax, r9
    rax = v9746;

    // 0x180abaafc: add rax, r10
    rax = v9754;

    // 0x180abab09: add rcx, rax
    rcx = t102;

    // 0x180abab0c: add rcx, qword ptr [rbp - 0x50]
    rcx = t103;

    // 0x180abab17: pop rbp
    rbp = v2057;

    // 0x1803ff8c6: mov rsp, r12
    rsp = v8879;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8894;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8351;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9263;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9119;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9830;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9828;

    // 0x180185aad: mov rdx, rcx
    rdx = v9828;

    // 0x180185ab0: imul rdx, rax
    rdx = t104;

    // 0x180185ab4: mov r15, rdx
    r15 = v9980;

    // 0x180185ab7: shr r15, 0x20
    r15 = t105;

    // 0x180185abb: mov rcx, rdx
    rcx = v9980;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t106;

    // 0x180185ac2: shr r15, cl
    r15 = t107;

    // 0x180185ac5: xor r15, rdx
    r15 = t108;

    // 0x180185ac8: imul r15, rax
    r15 = t109;

    // 0x180185acc: xor r15, rbx
    r15 = t110;

    // 0x180185ad9: imul rax, r15
    rax = t111;

    // 0x180185ae4: neg rax
    rax = t112;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t113;

    // 0x180185b00: neg rax
    rax = t114;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t115;

    // 0x180185b1c: neg rax
    rax = t116;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t117;

    // 0x180185b38: neg rax
    rax = t118;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t119;

    // 0x180185b57: xor r8, rbx
    r8 = t120;

    // 0x180185b5a: xor r8, rax
    r8 = t121;

    // 0x180185b67: imul rax, r15
    rax = t122;

    // 0x180185b72: sub r9, rax
    r9 = t123;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t131;
    *(uint8_t*)0x7fff001fee7e = t132;
    *(uint8_t*)0x7fff001fee7d = t133;
    *(uint8_t*)0x7fff001fee7c = t134;
    *(uint8_t*)0x7fff001fee7b = t135;
    *(uint8_t*)0x7fff001fee7a = t136;
    *(uint8_t*)0x7fff001fee79 = t137;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t138;
    *(uint8_t*)0x7fff001fee26 = t139;
    *(uint8_t*)0x7fff001fee25 = t140;
    *(uint8_t*)0x7fff001fee24 = t141;
    *(uint8_t*)0x7fff001fee23 = t142;
    *(uint8_t*)0x7fff001fee22 = t143;
    *(uint8_t*)0x7fff001fee21 = t144;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t145;
    *(uint8_t*)0x7fff001feebe = t146;
    *(uint8_t*)0x7fff001feebd = t147;
    *(uint8_t*)0x7fff001feebc = t148;
    *(uint8_t*)0x7fff001feebb = t149;
    *(uint8_t*)0x7fff001feeba = t150;
    *(uint8_t*)0x7fff001feeb9 = t151;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t152;
    *(uint8_t*)0x7fff001feec6 = t153;
    *(uint8_t*)0x7fff001feec5 = t154;
    *(uint8_t*)0x7fff001feec4 = t155;
    *(uint8_t*)0x7fff001feec3 = t156;
    *(uint8_t*)0x7fff001feec2 = t157;
    *(uint8_t*)0x7fff001feec1 = t158;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t159;
    *(uint8_t*)0x7fff001feee6 = t160;
    *(uint8_t*)0x7fff001feee5 = t161;
    *(uint8_t*)0x7fff001feee4 = t162;
    *(uint8_t*)0x7fff001feee3 = t163;
    *(uint8_t*)0x7fff001feee2 = t164;
    *(uint8_t*)0x7fff001feee1 = t165;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t166;
    *(uint8_t*)0x7fff001feefe = t167;
    *(uint8_t*)0x7fff001feefd = t168;
    *(uint8_t*)0x7fff001feefc = t169;
    *(uint8_t*)0x7fff001feefb = t170;
    *(uint8_t*)0x7fff001feefa = t171;
    *(uint8_t*)0x7fff001feef9 = t172;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t173;
    *(uint8_t*)0x7fff001fef0e = t174;
    *(uint8_t*)0x7fff001fef0d = t175;
    *(uint8_t*)0x7fff001fef0c = t176;
    *(uint8_t*)0x7fff001fef0b = t177;
    *(uint8_t*)0x7fff001fef0a = t178;
    *(uint8_t*)0x7fff001fef09 = t179;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t180;
    *(uint8_t*)0x7fff001fef36 = t181;
    *(uint8_t*)0x7fff001fef35 = t182;
    *(uint8_t*)0x7fff001fef34 = t183;
    *(uint8_t*)0x7fff001fef33 = t184;
    *(uint8_t*)0x7fff001fef32 = t185;
    *(uint8_t*)0x7fff001fef31 = t186;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t194;
    *(uint8_t*)0x7fff001fef7e = t195;
    *(uint8_t*)0x7fff001fef7d = t196;
    *(uint8_t*)0x7fff001fef7c = t197;
    *(uint8_t*)0x7fff001fef7b = t198;
    *(uint8_t*)0x7fff001fef7a = t199;
    *(uint8_t*)0x7fff001fef79 = t200;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t201;
    *(uint8_t*)0x7fff001fefbe = t202;
    *(uint8_t*)0x7fff001fefbd = t203;
    *(uint8_t*)0x7fff001fefbc = t204;
    *(uint8_t*)0x7fff001fefbb = t205;
    *(uint8_t*)0x7fff001fefba = t206;
    *(uint8_t*)0x7fff001fefb9 = t207;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803aa335: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18151d59c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18151d5ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ab9503: push rbp
    *(uint8_t*)0x7fff001fee37 = t201;
    *(uint8_t*)0x7fff001fee36 = t202;
    *(uint8_t*)0x7fff001fee35 = t203;
    *(uint8_t*)0x7fff001fee34 = t204;
    *(uint8_t*)0x7fff001fee33 = t205;
    *(uint8_t*)0x7fff001fee32 = t206;
    *(uint8_t*)0x7fff001fee31 = t207;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ab951c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x180ab9533: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2813;

    // 0x180ab9546: cmp r11, rdx
    *(bytes<0>*)<sym> = v2833;

    // 0x180ab957d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2904;

    // 0x180ab95f4: mov dword ptr [rbp - 0x60], r15d
    *(uint32_t*)0x7fff001fedd0 = 0x32166b20;

    // 0x180ab9674: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9682: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3215;

    // 0x180ab9694: cmp r8, rax
    *(bytes<0>*)<sym> = 0xad35f00935cdd34f;

    // 0x180ab96aa: cmp r8, rax
    *(bytes<0>*)<sym> = 0xad35f00935cdd350;

    // 0x180ab96b3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3268;

    // 0x180ab96c3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3d6928bde8e97530;

    // 0x180ab96c9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3300;

    // 0x180ab96da: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3d6928bde8e9752f;

    // 0x180ab96f8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3354;

    // 0x180ab9700: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3367;

    // 0x180ab970e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9a7cba913391789d;

    // 0x180ab9724: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9a7cba913391789e;

    // 0x180ab9727: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x180ab972e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3424;

    // 0x180ab9740: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180ab9752: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3470;

    // 0x180ab975c: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180ab975f: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x180ab9779: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3549;

    // 0x180ab977d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab98a5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x398110ff4d772bf8;

    // 0x180ab98c3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3966;

    // 0x180ab9904: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xed;
    *(uint64_t*)0x7fff001fed60 = v4051;

    // 0x180ab994a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v4120;

    // 0x180ab996c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint64_t*)0x7fff001fed88 = v4157;

    // 0x180ab9977: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4176;

    // 0x180ab9982: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v4191;

    // 0x180ab999b: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab99a2: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2859;

    // 0x180ab99e1: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180ab99fd: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9a37: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4441;

    // 0x180ab9a72: cmp rdx, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = v4521;

    // 0x180ab9aaf: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180ab9ac3: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9afc: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v4729;

    // 0x180ab9b0b: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4750;

    // 0x180ab9b1f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4769;

    // 0x180ab9b3a: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4812;

    // 0x180ab9b53: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9b8f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x80;
    *(uint8_t*)0x7fff001fed7a = 0x2f;
    *(uint8_t*)0x7fff001fed79 = 0x4b;
    *(uint64_t*)0x7fff001fed78 = v4895;

    // 0x180ab9bbf: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xed;
    *(uint64_t*)0x7fff001feca8 = v4959;

    // 0x180ab9bce: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4980;

    // 0x180ab9bd5: cmp rdx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c0f: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c27: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c56: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5166;

    // 0x180ab9c69: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5226;

    // 0x180ab9cb5: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5307;

    // 0x180ab9d39: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf3;
    *(uint64_t*)0x7fff001fec70 = v5447;

    // 0x180ab9d6f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5499;

    // 0x180ab9d7a: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5514;

    // 0x180ab9d8b: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t208;

    // 0x180ab9d8f: adc ecx, 0
    *(bytes<0>*)<sym> = t209;

    // 0x180ab9d99: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t210;
    *(uint8_t*)0x7fff001fec86 = t211;
    *(uint8_t*)0x7fff001fec85 = t212;
    *(uint8_t*)0x7fff001fec84 = t213;
    *(uint8_t*)0x7fff001fec83 = t214;
    *(uint8_t*)0x7fff001fec82 = t215;
    *(uint8_t*)0x7fff001fec81 = t216;
    *(uint64_t*)0x7fff001fec80 = v5564;

    // 0x180ab9da0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4872;

    // 0x180ab9dea: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5701;

    // 0x180ab9df4: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5720;

    // 0x180ab9e2a: mov ecx, edi
    *(bytes<0>*)<sym> = t217;

    // 0x180ab9e55: mov ecx, edi
    *(bytes<0>*)<sym> = t218;

    // 0x180ab9e8e: mov ecx, edi
    *(bytes<0>*)<sym> = t219;

    // 0x180ab9eaa: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t220;
    *(uint8_t*)0x7fff001fedde = t221;
    *(uint8_t*)0x7fff001feddd = t222;
    *(uint8_t*)0x7fff001feddc = t223;
    *(uint8_t*)0x7fff001feddb = t224;
    *(uint8_t*)0x7fff001fedda = t225;
    *(uint8_t*)0x7fff001fedd9 = t226;
    *(uint64_t*)0x7fff001fedd8 = v5807;

    // 0x180ab9ed1: mov ecx, edi
    *(bytes<0>*)<sym> = t227;

    // 0x180ab9f27: mov ecx, edi
    *(bytes<0>*)<sym> = t228;

    // 0x180ab9f42: cmp r13, rcx
    *(bytes<0>*)<sym> = t229;

    // 0x180ab9f76: and esi, r10d
    *(bytes<0>*)<sym> = t230;

    // 0x180ab9f79: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t231;
    *(uint8_t*)0x7fff001fedc6 = t232;
    *(uint8_t*)0x7fff001fedc5 = t233;
    *(uint8_t*)0x7fff001fedc4 = t234;
    *(uint8_t*)0x7fff001fedc3 = t235;
    *(uint8_t*)0x7fff001fedc2 = t236;
    *(uint8_t*)0x7fff001fedc1 = t237;
    *(uint64_t*)0x7fff001fedc0 = v6189;

    // 0x180ab9fb8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t238;
    *(uint8_t*)0x7fff001fee2e = t239;
    *(uint8_t*)0x7fff001fee2d = t240;
    *(uint8_t*)0x7fff001fee2c = t241;
    *(uint8_t*)0x7fff001fee2b = t242;
    *(uint8_t*)0x7fff001fee2a = t243;
    *(uint8_t*)0x7fff001fee29 = t244;
    *(uint64_t*)0x7fff001fee28 = v6273;

    // 0x180ab9fd9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6309;

    // 0x180ab9ff3: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x1a;
    *(uint8_t*)0x7fff001fecce = 0x96;
    *(uint8_t*)0x7fff001feccd = 0x3d;
    *(uint8_t*)0x7fff001feccc = 0xec;
    *(uint8_t*)0x7fff001feccb = 0xc0;
    *(uint8_t*)0x7fff001fecca = 0x2e;
    *(uint8_t*)0x7fff001fecc9 = 0x89;
    *(uint64_t*)0x7fff001fecc8 = v6342;

    // 0x180ab9ffd: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6360;

    // 0x180aba034: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x76;
    *(uint8_t*)0x7fff001fedce = 0x89;
    *(uint8_t*)0x7fff001fedcd = 0xc4;
    *(uint8_t*)0x7fff001fedcc = 0x1a;
    *(uint8_t*)0x7fff001fedcb = 0x48;
    *(uint8_t*)0x7fff001fedca = 0xb;
    *(uint8_t*)0x7fff001fedc9 = 0x47;
    *(uint64_t*)0x7fff001fedc8 = v6419;

    // 0x180aba03c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t245;
    *(uint8_t*)0x7fff001fecd6 = t246;
    *(uint8_t*)0x7fff001fecd5 = t247;
    *(uint8_t*)0x7fff001fecd4 = t248;
    *(uint8_t*)0x7fff001fecd3 = t249;
    *(uint8_t*)0x7fff001fecd2 = t250;
    *(uint8_t*)0x7fff001fecd1 = t251;
    *(uint64_t*)0x7fff001fecd0 = v6432;

    // 0x180aba04a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t252;
    *(uint8_t*)0x7fff001fecc6 = t253;
    *(uint8_t*)0x7fff001fecc5 = t254;
    *(uint8_t*)0x7fff001fecc4 = t255;
    *(uint8_t*)0x7fff001fecc3 = t256;
    *(uint8_t*)0x7fff001fecc2 = t257;
    *(uint8_t*)0x7fff001fecc1 = t258;
    *(uint64_t*)0x7fff001fecc0 = v6445;

    // 0x180aba058: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t259;
    *(uint8_t*)0x7fff001fecde = t260;
    *(uint8_t*)0x7fff001fecdd = t261;
    *(uint8_t*)0x7fff001fecdc = t262;
    *(uint8_t*)0x7fff001fecdb = t263;
    *(uint8_t*)0x7fff001fecda = t264;
    *(uint8_t*)0x7fff001fecd9 = t265;
    *(uint64_t*)0x7fff001fecd8 = v6458;

    // 0x180aba066: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6471;

    // 0x180aba074: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6484;

    // 0x180aba089: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6499;

    // 0x180aba097: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v6512;

    // 0x180aba0a9: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fed17 = t266;
    *(uint8_t*)0x7fff001fed16 = t267;
    *(uint8_t*)0x7fff001fed15 = t268;
    *(uint8_t*)0x7fff001fed14 = t269;
    *(uint8_t*)0x7fff001fed13 = t270;
    *(uint8_t*)0x7fff001fed12 = t271;
    *(uint8_t*)0x7fff001fed11 = t272;
    *(uint64_t*)0x7fff001fed10 = v6497;

    // 0x180aba0c2: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fed10 = v6542;

    // 0x180aba0dd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xdd;
    *(uint8_t*)0x7fff001fed96 = 0x42;
    *(uint8_t*)0x7fff001fed95 = 0xca;
    *(uint8_t*)0x7fff001fed94 = 0x53;
    *(uint8_t*)0x7fff001fed93 = 0x42;
    *(uint8_t*)0x7fff001fed92 = 0x15;
    *(uint8_t*)0x7fff001fed91 = 0xbb;
    *(uint64_t*)0x7fff001fed90 = v6577;

    // 0x180aba136: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x6d;
    *(uint8_t*)0x7fff001fed9e = 0x7c;
    *(uint8_t*)0x7fff001fed9d = 0x4f;
    *(uint8_t*)0x7fff001fed9c = 0x24;
    *(uint8_t*)0x7fff001fed9b = 0x50;
    *(uint8_t*)0x7fff001fed9a = 0x91;
    *(uint8_t*)0x7fff001fed99 = 0x30;
    *(uint64_t*)0x7fff001fed98 = v6688;

    // 0x180aba142: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180aba1a8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6815;

    // 0x180aba28b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7088;

    // 0x180aba2e3: mov dword ptr [rsi + rcx], r10d
    *(uint32_t*)0x7fff001fed10 = 0x27;

    // 0x180aba2fc: mov qword ptr [r8 + rsi], rcx
    *(uint64_t*)0x7fff001fed10 = v7173;

    // 0x180aba317: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xef340b76469d348a;

    // 0x180aba32c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7231;

    // 0x180aba362: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xd2;
    *(uint8_t*)0x7fff001fed56 = 0x68;
    *(uint8_t*)0x7fff001fed55 = 0xfc;
    *(uint8_t*)0x7fff001fed54 = 0x38;
    *(uint8_t*)0x7fff001fed53 = 0x85;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0x9a;
    *(uint64_t*)0x7fff001fed50 = v7306;

    // 0x180aba36f: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t273;
    *(uint8_t*)0x7fff001feda6 = t274;
    *(uint8_t*)0x7fff001feda5 = t275;
    *(uint8_t*)0x7fff001feda4 = t276;
    *(uint8_t*)0x7fff001feda3 = t277;
    *(uint8_t*)0x7fff001feda2 = t278;
    *(uint8_t*)0x7fff001feda1 = t279;
    *(uint64_t*)0x7fff001feda0 = v6904;

    // 0x180aba37c: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7101;

    // 0x180aba425: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7538;

    // 0x180aba43c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5d58791c8cf7974c;

    // 0x180aba443: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180aba48a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfb5947c0ee3adf8b;

    // 0x180aba493: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180aba4a9: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6998;

    // 0x180aba4dd: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7744;

    // 0x180aba4f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc483d0d2c8f3ea45;

    // 0x180aba500: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180aba540: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x30;
    *(uint8_t*)0x7fff001fed4e = 0xdc;
    *(uint8_t*)0x7fff001fed4d = 0x9f;
    *(uint8_t*)0x7fff001fed4c = 0x7f;
    *(uint8_t*)0x7fff001fed4b = 0xda;
    *(uint8_t*)0x7fff001fed4a = 0x3a;
    *(uint8_t*)0x7fff001fed49 = 0xe3;
    *(uint64_t*)0x7fff001fed48 = v7876;

    // 0x180aba586: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t280;
    *(uint8_t*)0x7fff001fede6 = t281;
    *(uint8_t*)0x7fff001fede5 = t282;
    *(uint8_t*)0x7fff001fede4 = t283;
    *(uint8_t*)0x7fff001fede3 = t284;
    *(uint8_t*)0x7fff001fede2 = t285;
    *(uint8_t*)0x7fff001fede1 = t286;
    *(uint64_t*)0x7fff001fede0 = v7968;

    // 0x180aba606: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t287;
    *(uint8_t*)0x7fff001fed46 = t288;
    *(uint8_t*)0x7fff001fed45 = t289;
    *(uint8_t*)0x7fff001fed44 = t290;
    *(uint8_t*)0x7fff001fed43 = t291;
    *(uint8_t*)0x7fff001fed42 = t292;
    *(uint8_t*)0x7fff001fed41 = t293;
    *(uint64_t*)0x7fff001fed40 = v8104;

    // 0x180aba63d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8156;

    // 0x180aba6c6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7863;

    // 0x180aba6f9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t294;
    *(uint8_t*)0x7fff001fed3e = t295;
    *(uint8_t*)0x7fff001fed3d = t296;
    *(uint8_t*)0x7fff001fed3c = t297;
    *(uint8_t*)0x7fff001fed3b = t298;
    *(uint8_t*)0x7fff001fed3a = t299;
    *(uint8_t*)0x7fff001fed39 = t300;
    *(uint64_t*)0x7fff001fed38 = v8409;

    // 0x180aba755: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8512;

    // 0x180aba760: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8532;

    // 0x180aba7e6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8640;

    // 0x180aba7fe: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8729;

    // 0x180aba829: movups xmmword ptr [r12 + r13], xmm1
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint8_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint128_t*)0x7fff001ff300 = 0x10;

    // 0x180aba845: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t301;
    *(uint8_t*)0x7fff001fee46 = t302;
    *(uint8_t*)0x7fff001fee45 = t303;
    *(uint8_t*)0x7fff001fee44 = t304;
    *(uint8_t*)0x7fff001fee43 = t305;
    *(uint8_t*)0x7fff001fee42 = t306;
    *(uint8_t*)0x7fff001fee41 = t307;
    *(uint64_t*)0x7fff001fee40 = v8881;

    // 0x180aba850: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t308;
    *(uint8_t*)0x7fff001feebe = t309;
    *(uint8_t*)0x7fff001feebd = t310;
    *(uint8_t*)0x7fff001feebc = t311;
    *(uint8_t*)0x7fff001feebb = t312;
    *(uint8_t*)0x7fff001feeba = t313;
    *(uint8_t*)0x7fff001feeb9 = t314;
    *(uint64_t*)0x7fff001feeb8 = v8894;

    // 0x180aba85b: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t315;
    *(uint8_t*)0x7fff001feec6 = t316;
    *(uint8_t*)0x7fff001feec5 = t317;
    *(uint8_t*)0x7fff001feec4 = t318;
    *(uint8_t*)0x7fff001feec3 = t319;
    *(uint8_t*)0x7fff001feec2 = t320;
    *(uint8_t*)0x7fff001feec1 = t321;
    *(uint64_t*)0x7fff001feec0 = v8351;

    // 0x180aba96a: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t322;
    *(uint8_t*)0x7fff001feefe = t323;
    *(uint8_t*)0x7fff001feefd = t324;
    *(uint8_t*)0x7fff001feefc = t325;
    *(uint8_t*)0x7fff001feefb = t326;
    *(uint8_t*)0x7fff001feefa = t327;
    *(uint8_t*)0x7fff001feef9 = t328;
    *(uint64_t*)0x7fff001feef8 = v9263;

    // 0x180aba97b: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8942;

    // 0x180aba99e: mov qword ptr [r12 + 0x140], r14
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8934;

    // 0x180aba9c4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9119;

    // 0x180aba9ed: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v9469;

    // 0x180aba9f5: mov qword ptr [r12 + 0x180], r9
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9461;

    // 0x180abaa45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9557;

    // 0x1803ff8c9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1803ff8ce;

    // 0x1803ff8d6: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1803ff8db;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t329;
    *(uint8_t*)0x7fff001feff6 = t330;
    *(uint8_t*)0x7fff001feff5 = t331;
    *(uint8_t*)0x7fff001feff4 = t332;
    *(uint8_t*)0x7fff001feff3 = t333;
    *(uint8_t*)0x7fff001feff2 = t334;
    *(uint8_t*)0x7fff001feff1 = t335;
    *(uint64_t*)0x7fff001feff0 = v9836;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t336;
    *(uint8_t*)0x7fff001fefee = t337;
    *(uint8_t*)0x7fff001fefed = t338;
    *(uint8_t*)0x7fff001fefec = t339;
    *(uint8_t*)0x7fff001fefeb = t340;
    *(uint8_t*)0x7fff001fefea = t341;
    *(uint8_t*)0x7fff001fefe9 = t342;
    *(uint64_t*)0x7fff001fefe8 = v9840;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9850;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t343;
    *(uint8_t*)0x7fff001fefde = t344;
    *(uint8_t*)0x7fff001fefdd = t345;
    *(uint8_t*)0x7fff001fefdc = t346;
    *(uint8_t*)0x7fff001fefdb = t347;
    *(uint8_t*)0x7fff001fefda = t348;
    *(uint8_t*)0x7fff001fefd9 = t349;
    *(uint64_t*)0x7fff001fefd8 = v9856;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t350;
    *(uint8_t*)0x7fff001fefd6 = t351;
    *(uint8_t*)0x7fff001fefd5 = t352;
    *(uint8_t*)0x7fff001fefd4 = t353;
    *(uint8_t*)0x7fff001fefd3 = t354;
    *(uint8_t*)0x7fff001fefd2 = t355;
    *(uint8_t*)0x7fff001fefd1 = t356;
    *(uint64_t*)0x7fff001fefd0 = v9814;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t357;
    *(uint8_t*)0x7fff001fefce = t358;
    *(uint8_t*)0x7fff001fefcd = t359;
    *(uint8_t*)0x7fff001fefcc = t360;
    *(uint8_t*)0x7fff001fefcb = t361;
    *(uint8_t*)0x7fff001fefca = t362;
    *(uint8_t*)0x7fff001fefc9 = t363;
    *(uint64_t*)0x7fff001fefc8 = v9848;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;
```
