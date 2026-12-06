# Devirtualized pseudocode — chain driver_1403db77e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403db77e` |
| seed | `0x282b6084496a47aa` |
| insns_emulated | `4000` |
| expected_insns | `1110` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1618` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1049 |
| raw mem_writes | 6849 |
| stmts after lifting | 7898 |
| constant-only writes before fold | 7055 |
| constant-only writes after fold  | 7055 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6426 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x1e
   r12 = 0x600000000400
   r13 = 0x7fff001ff078
   rsp = 0x7fff001feff8
   rip = 0x161a
```

## CSE common sub-expressions

```
    t1 = (v3011 * v3009)
    t2 = zext<?>(v3159)
    t3 = -(v3157)
    t4 = (v3324 + v3157)
    t5 = (v3405 - v3155)
    t6 = concat(extract<63:8>(v3160), 0x0)
    t7 = concat(extract<63:8>(v3160), 0x1)
    t8 = (v3077 - v3155)
    t9 = (v3502 - v3474)
   t10 = (v3474 + v3155)
   t11 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t12 = (v3543 - v3722)
   t13 = (v3738 + v3730)
   t14 = (v3750 + v3758)
   t15 = (v4475 ^ v4471)
   t16 = (v4477 * v4471)
   t17 = (v4488 >> 0x3c)
   t18 = (v4497 >> 0x20)
   t19 = (v4499 >> (zext<64>(extract<7:0>(v4490)) & 0x3f))
   t20 = (v4506 ^ v4484)
   t21 = (v4532 * v4471)
   t22 = (v4547 ^ v4545)
   t23 = (v4549 * v4545)
   t24 = (v4560 >> 0x3c)
   t25 = (v4569 >> 0x20)
   t26 = (v4571 >> (zext<64>(extract<7:0>(v4562)) & 0x3f))
   t27 = (v4578 ^ v4556)
   t28 = (v4594 ^ v4592)
   t29 = (v4596 * v4592)
   t30 = (v4607 >> 0x3c)
   t31 = (v4616 >> 0x20)
   t32 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
   t33 = (v4585 * v4545)
   t34 = (v4625 ^ v4603)
   t35 = (v4636 * v4592)
   t36 = (v4643 ^ v4632)
   t37 = (v4656 ^ v4654)
   t38 = (v4658 * v4654)
   t39 = (v4669 >> 0x3c)
   t40 = (v4678 >> 0x20)
   t41 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t42 = (v4694 ^ v4647)
   t43 = (v4687 ^ v4665)
   t44 = (v4703 * v4654)
   t45 = (v4710 ^ v4632)
   t46 = (v4721 ^ v4714)
   t47 = (v4543 ^ v4632)
   t48 = (v4748 + v4730)
   t49 = (v4723 | v4696)
   t50 = concat(0x0, ((v4770 == 1) ? 0x1 : 0x0))
   t51 = (v4776 ^ v4774)
   t52 = (v4778 * v4774)
   t53 = (v4789 >> 0x3c)
   t54 = (v4798 >> 0x20)
   t55 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t56 = (v4807 ^ v4785)
   t57 = (v4814 * v4774)
   t58 = (v4821 ^ v4632)
   t59 = concat(0x0, ((v4840 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4846)
   t61 = (v4750 * v4854)
   t62 = (v5154 - v5128)
   t63 = (v5164 + v5128)
   t64 = (v5285 - v5277)
   t65 = (v5295 + v5287)
   t66 = (v5515 - v5309)
   t67 = (v5742 - v5309)
   t68 = (v5744 - v5538)
   t69 = (v5760 + v5752)
   t70 = (v5970 + v5309)
   t71 = (v5980 - v5972)
   t72 = (v6157 - v5309)
   t73 = (v6164 - v5538)
   t74 = (v6180 - v6003)
   t75 = (v6196 + v6188)
   t76 = (v5972 + v3051)
   t77 = (v6206 + v6003)
   t78 = (v6214 + v6239)
   t79 = (v6294 - v6287)
   t80 = (v6306 + v6287)
   t81 = (v6341 - v6318)
   t82 = -(v6318)
   t83 = (v6375 + v6423)
   t84 = (v6391 - v6423)
   t85 = (v6450 + v6427)
   t86 = (v6785 - v6715)
   t87 = (v6803 - v6795)
   t88 = (v6795 + v6715)
   t89 = (v6827 + v6819)
   t90 = (v7011 - v7009)
   t91 = (v7038 - v7009)
   t92 = (v7040 - v7034)
   t93 = (v7056 + v7048)
   t94 = (v7034 + v7009)
   t95 = (v7074 + v7066)
   t96 = (v6745 - v7171)
   t97 = (v7181 + v7171)
   t98 = -(v7450)
   t99 = zext<?>(v7909)
  t100 = zext<?>(v7914)
  t101 = (v7923 * v7915)
  t102 = (v7930 + v7480)
  t103 = (v7470 + v7942)
  t104 = -(v7942)
  t105 = (v7964 + v7946)
  t106 = (v7987 - v7989)
  t107 = (v8005 - v7989)
  t108 = (v7989 + v7999)
  t109 = (v8012 - v7999)
  t110 = (v8036 + v8028)
  t111 = (v8046 + v8020)
  t112 = (v8071 - v8069)
  t113 = (v8081 + v8073)
  t114 = (v8103 - v8095)
  t115 = (v8119 - v8095)
  t116 = (v8121 - v8115)
  t117 = (v8139 + v8137)
  t118 = (v8095 + v3051)
  t119 = (v8153 + v8115)
  t120 = (v8169 + v8161)
  t121 = (v8200 * v8208)
  t122 = (v8214 * v8208)
  t123 = (v8220 + v8216)
  t124 = (v8216 - v8230)
  t125 = (v8251 + v8243)
  t126 = (v8243 - v8261)
  t127 = (v8273 + v8265)
  t128 = (v8265 - v8283)
  t129 = (v8295 + v8287)
  t130 = (v8309 + v3103)
  t131 = (v8311 + v8230)
  t132 = (v8319 + v8261)
  t133 = (v8327 + v8283)
  t134 = (v8351 + v8343)
  t135 = (v8353 + v7793)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2051)
  t172 = extract<55:48>(v2051)
  t173 = extract<47:40>(v2051)
  t174 = extract<39:32>(v2051)
  t175 = extract<31:24>(v2051)
  t176 = extract<23:16>(v2051)
  t177 = extract<15:8>(v2051)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
  t199 = extract<63:56>(v2403)
  t200 = extract<55:48>(v2403)
  t201 = extract<47:40>(v2403)
  t202 = extract<39:32>(v2403)
  t203 = extract<31:24>(v2403)
  t204 = extract<23:16>(v2403)
  t205 = extract<15:8>(v2403)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v3013)
  t221 = extract<55:48>(v3013)
  t222 = extract<47:40>(v3013)
  t223 = extract<39:32>(v3013)
  t224 = extract<31:24>(v3013)
  t225 = extract<23:16>(v3013)
  t226 = extract<15:8>(v3013)
  t227 = extract<63:56>(v3064)
  t228 = extract<55:48>(v3064)
  t229 = extract<47:40>(v3064)
  t230 = extract<39:32>(v3064)
  t231 = extract<31:24>(v3064)
  t232 = extract<23:16>(v3064)
  t233 = extract<15:8>(v3064)
  t234 = extract<63:56>(v3090)
  t235 = extract<55:48>(v3090)
  t236 = extract<47:40>(v3090)
  t237 = extract<39:32>(v3090)
  t238 = extract<31:24>(v3090)
  t239 = extract<23:16>(v3090)
  t240 = extract<15:8>(v3090)
  t241 = extract<63:56>(v3116)
  t242 = extract<55:48>(v3116)
  t243 = extract<47:40>(v3116)
  t244 = extract<39:32>(v3116)
  t245 = extract<31:24>(v3116)
  t246 = extract<23:16>(v3116)
  t247 = extract<15:8>(v3116)
  t248 = extract<63:56>(v3142)
  t249 = extract<55:48>(v3142)
  t250 = extract<47:40>(v3142)
  t251 = extract<39:32>(v3142)
  t252 = extract<31:24>(v3142)
  t253 = extract<23:16>(v3142)
  t254 = extract<15:8>(v3142)
  t255 = extract<31:0>(v2403)
  t256 = extract<7:0>(v2403)
  t257 = extract<63:56>(v3169)
  t258 = extract<55:48>(v3169)
  t259 = extract<47:40>(v3169)
  t260 = extract<39:32>(v3169)
  t261 = extract<31:24>(v3169)
  t262 = extract<23:16>(v3169)
  t263 = extract<15:8>(v3169)
  t264 = extract<63:56>(v3182)
  t265 = extract<55:48>(v3182)
  t266 = extract<47:40>(v3182)
  t267 = extract<39:32>(v3182)
  t268 = extract<31:24>(v3182)
  t269 = extract<23:16>(v3182)
  t270 = extract<15:8>(v3182)
  t271 = extract<63:56>(v3157)
  t272 = extract<55:48>(v3157)
  t273 = extract<47:40>(v3157)
  t274 = extract<39:32>(v3157)
  t275 = extract<31:24>(v3157)
  t276 = extract<23:16>(v3157)
  t277 = extract<15:8>(v3157)
  t278 = extract<63:56>(v3328)
  t279 = extract<55:48>(v3328)
  t280 = extract<47:40>(v3328)
  t281 = extract<39:32>(v3328)
  t282 = extract<31:24>(v3328)
  t283 = extract<23:16>(v3328)
  t284 = extract<15:8>(v3328)
  t285 = extract<63:56>(v3155)
  t286 = extract<55:48>(v3155)
  t287 = extract<47:40>(v3155)
  t288 = extract<39:32>(v3155)
  t289 = extract<31:24>(v3155)
  t290 = extract<23:16>(v3155)
  t291 = extract<15:8>(v3155)
  t292 = extract<63:56>(v3762)
  t293 = extract<55:48>(v3762)
  t294 = extract<47:40>(v3762)
  t295 = extract<39:32>(v3762)
  t296 = extract<31:24>(v3762)
  t297 = extract<23:16>(v3762)
  t298 = extract<15:8>(v3762)
  t299 = extract<63:56>(v4730)
  t300 = extract<55:48>(v4730)
  t301 = extract<47:40>(v4730)
  t302 = extract<39:32>(v4730)
  t303 = extract<31:24>(v4730)
  t304 = extract<23:16>(v4730)
  t305 = extract<15:8>(v4730)
  t306 = (v4825 - v4832)
  t307 = (extract<31:0>(v4844) & extract<31:0>(v4772))
  t308 = extract<63:56>(v4847)
  t309 = extract<55:48>(v4847)
  t310 = extract<47:40>(v4847)
  t311 = extract<39:32>(v4847)
  t312 = extract<31:24>(v4846)
  t313 = extract<23:16>(v4846)
  t314 = extract<15:8>(v4846)
  t315 = extract<63:56>(v6249)
  t316 = extract<55:48>(v6249)
  t317 = extract<47:40>(v6249)
  t318 = extract<39:32>(v6249)
  t319 = extract<31:24>(v6249)
  t320 = extract<23:16>(v6249)
  t321 = extract<15:8>(v6249)
  t322 = extract<63:56>(v6456)
  t323 = extract<55:48>(v6456)
  t324 = extract<47:40>(v6456)
  t325 = extract<39:32>(v6456)
  t326 = extract<31:24>(v6456)
  t327 = extract<23:16>(v6456)
  t328 = extract<15:8>(v6456)
  t329 = extract<63:56>(v6687)
  t330 = extract<55:48>(v6687)
  t331 = extract<47:40>(v6687)
  t332 = extract<39:32>(v6687)
  t333 = extract<31:24>(v6687)
  t334 = extract<23:16>(v6687)
  t335 = extract<15:8>(v6687)
  t336 = extract<63:56>(v7078)
  t337 = extract<55:48>(v7078)
  t338 = extract<47:40>(v7078)
  t339 = extract<39:32>(v7078)
  t340 = extract<31:24>(v7078)
  t341 = extract<23:16>(v7078)
  t342 = extract<15:8>(v7078)
  t343 = extract<31:24>((v3159 - extract<31:0>(v7450)))
  t344 = extract<23:16>((v3159 - extract<31:0>(v7450)))
  t345 = extract<15:8>((v3159 - extract<31:0>(v7450)))
  t346 = extract<7:0>((v3159 - extract<31:0>(v7450)))
  t347 = (v3159 - extract<31:0>(v7450))
  t348 = extract<63:56>(v7793)
  t349 = extract<55:48>(v7793)
  t350 = extract<47:40>(v7793)
  t351 = extract<39:32>(v7793)
  t352 = extract<31:24>(v7793)
  t353 = extract<23:16>(v7793)
  t354 = extract<15:8>(v7793)
  t355 = extract<63:56>(v7806)
  t356 = extract<55:48>(v7806)
  t357 = extract<47:40>(v7806)
  t358 = extract<39:32>(v7806)
  t359 = extract<31:24>(v7806)
  t360 = extract<23:16>(v7806)
  t361 = extract<15:8>(v7806)
  t362 = extract<63:56>(v6831)
  t363 = extract<55:48>(v6831)
  t364 = extract<47:40>(v6831)
  t365 = extract<39:32>(v6831)
  t366 = extract<31:24>(v6831)
  t367 = extract<23:16>(v6831)
  t368 = extract<15:8>(v6831)
  t369 = extract<63:56>(v7856)
  t370 = extract<55:48>(v7856)
  t371 = extract<47:40>(v7856)
  t372 = extract<39:32>(v7856)
  t373 = extract<31:24>(v7856)
  t374 = extract<23:16>(v7856)
  t375 = extract<15:8>(v7856)
  t376 = extract<63:56>(v7225)
  t377 = extract<55:48>(v7225)
  t378 = extract<47:40>(v7225)
  t379 = extract<39:32>(v7225)
  t380 = extract<31:24>(v7225)
  t381 = extract<23:16>(v7225)
  t382 = extract<15:8>(v7225)
  t383 = (v7909 + extract<31:0>(v3155))
  t384 = extract<63:56>(v7968)
  t385 = extract<55:48>(v7968)
  t386 = extract<47:40>(v7968)
  t387 = extract<39:32>(v7968)
  t388 = extract<31:24>(v7968)
  t389 = extract<23:16>(v7968)
  t390 = extract<15:8>(v7968)
  t391 = extract<63:56>(v8050)
  t392 = extract<55:48>(v8050)
  t393 = extract<47:40>(v8050)
  t394 = extract<39:32>(v8050)
  t395 = extract<31:24>(v8050)
  t396 = extract<23:16>(v8050)
  t397 = extract<15:8>(v8050)
  t398 = extract<63:56>(v8179)
  t399 = extract<55:48>(v8179)
  t400 = extract<47:40>(v8179)
  t401 = extract<39:32>(v8179)
  t402 = extract<31:24>(v8179)
  t403 = extract<23:16>(v8179)
  t404 = extract<15:8>(v8179)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005bddb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b17b8e: mov rbp, rsp
    rbp = v2770;

    // 0x142b17b98: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142b17ba0: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142b17bd9: mov rdi, rsi
    rdi = v2836;

    // 0x142b17be6: mov rdx, rax
    rdx = v2842;

    // 0x142b17bf9: imul rsi, rdi
    rsi = v2862;

    // 0x142b17bfd: mov r11, rdi
    r11 = v2838;

    // 0x142b17c31: mov r9, rdx
    r9 = v2924;

    // 0x142b17c48: mov r8, rax
    r8 = v2842;

    // 0x142b17c7c: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x142b17c81: imul r9, r8
    r9 = t1;

    // 0x142b17c89: imul rdi, r11
    rdi = v2965;

    // 0x142b17ca1: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x142b17cac: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x142b17cc4: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x142b17ccd: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142b17cdc: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x142b17ceb: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142b17cf7: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x142b17d06: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x142b17d0e: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x142b17d16: mov ebx, dword ptr [r12 + 0x150]
    rbx = t2;

    // 0x142b17d21: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142b17d2d: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142b17d6a: mov r8, r13
    r8 = v2792;

    // 0x142b17d73: imul rsi, r9
    rsi = v3235;

    // 0x142b17d9b: mov rcx, rsi
    rcx = v3284;

    // 0x142b17da5: sub rcx, r11
    rcx = t3;

    // 0x142b17da8: imul rcx, r9
    rcx = v3316;

    // 0x142b17dac: add rcx, r11
    rcx = t4;

    // 0x142b17dca: mov rdx, r13
    rdx = v2792;

    // 0x142b17dee: imul rcx, r9
    rcx = v3391;

    // 0x142b17df2: mov rdi, r9
    rdi = v3049;

    // 0x142b17df5: mov rdx, rsi
    rdx = v3371;

    // 0x142b17df8: mov r11, rsi
    r11 = v3371;

    // 0x142b17dfb: sub rdx, r14
    rdx = t5;

    // 0x142b17e23: mov bl, byte ptr [rbp - 0x48]
    rbx = t6;

    // 0x142b17e26: or bl, r9b
    rbx = t7;

    // 0x142b17e29: mov r13, r9
    r13 = v3448;

    // 0x142b17e33: imul rsi, rdx
    rsi = v3409;

    // 0x142b17e46: sub r15, r14
    r15 = t8;

    // 0x142b17e49: sub r15, rsi
    r15 = t9;

    // 0x142b17e4c: add rsi, r14
    rsi = t10;

    // 0x142b17e4f: mov r9, rdi
    r9 = v3403;

    // 0x142b17e56: imul r15, rdi
    r15 = v3510;

    // 0x142b17e5a: mov rcx, qword ptr [r15 + rsi]
    rcx = t11;

    // 0x142b17e88: mov r11, qword ptr [rbp - 0x10]
    r11 = v2838;

    // 0x142b17e8c: imul rdi, r11
    rdi = v3573;

    // 0x142b17ea3: imul rdx, r13
    rdx = v3605;

    // 0x142b17edb: imul rsi, r9
    rsi = v3666;

    // 0x142b17efa: sub rcx, rax
    rcx = t12;

    // 0x142b17f07: add rdx, rcx
    rdx = t13;

    // 0x142b17f17: imul rdx, r11
    rdx = v3740;

    // 0x142b17f1b: add rcx, rdx
    rcx = t14;

    // 0x142b17f31: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3129;

    // 0x142b17f35: mov r12, rdi
    r12 = v3794;

    // 0x142b17f49: mov rax, r9
    rax = v3819;

    // 0x142b17f57: mov r10, r15
    r10 = v3832;

    // 0x142b17f69: add r10, rcx
    r10 = v3845;

    // 0x142b17f6c: mov r13, r10
    r13 = v3860;

    // 0x142b17f6f: add r10, rax
    r10 = v3825;

    // 0x142b17faf: mov rdx, r10
    rdx = v3870;

    // 0x142b1801a: add rcx, rax
    rcx = v4122;

    // 0x142b18021: add r9, rcx
    r9 = v4130;

    // 0x142b18028: mov rax, qword ptr [rbp - 0x58]
    rax = v3129;

    // 0x142b18037: add rax, r15
    rax = v4153;

    // 0x142b1803a: add rax, r9
    rax = v4145;

    // 0x142b1803d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3887;

    // 0x142b18041: mov rcx, rsi
    rcx = v4189;

    // 0x142b18059: mov rax, rsi
    rax = v4189;

    // 0x142b180aa: mov rdx, rax
    rdx = v4376;

    // 0x142b180be: mov r15, qword ptr [rbp - 0x90]
    r15 = v2794;

    // 0x142b180cf: mov rsi, rcx
    rsi = v4407;

    // 0x142b180e5: mov r13, qword ptr [rbp - 0x60]
    r13 = v3403;

    // 0x142b180f2: imul rsi, rcx
    rsi = v4440;

    // 0x142b180fd: imul rdi, rcx
    rdi = v4421;

    // 0x142b18101: mov r8, rdi
    r8 = v4465;

    // 0x142b1810e: mov r11, qword ptr [rbp - 0x30]
    r11 = v3169;

    // 0x142b18112: mov rsi, r11
    rsi = v4473;

    // 0x142b18115: xor rsi, rdx
    rsi = t15;

    // 0x142b18118: imul rsi, rdx
    rsi = t16;

    // 0x142b1811c: mov rcx, rsi
    rcx = v4484;

    // 0x142b1811f: shr rcx, 0x3c
    rcx = t17;

    // 0x142b18123: mov rdi, rsi
    rdi = v4484;

    // 0x142b18126: shr rdi, 0x20
    rdi = t18;

    // 0x142b1812a: shr rdi, cl
    rdi = t19;

    // 0x142b18137: xor rdi, rsi
    rdi = t20;

    // 0x142b1813a: imul rdi, rdx
    rdi = t21;

    // 0x142b1813e: mov r9, rdi
    r9 = v4539;

    // 0x142b1814b: mov rsi, r11
    rsi = v4473;

    // 0x142b1814e: xor rsi, rax
    rsi = t22;

    // 0x142b18151: imul rsi, rax
    rsi = t23;

    // 0x142b18155: mov rcx, rsi
    rcx = v4556;

    // 0x142b18158: shr rcx, 0x3c
    rcx = t24;

    // 0x142b1815c: mov rdx, rsi
    rdx = v4556;

    // 0x142b1815f: shr rdx, 0x20
    rdx = t25;

    // 0x142b18163: shr rdx, cl
    rdx = t26;

    // 0x142b18166: xor rdx, rsi
    rdx = t27;

    // 0x142b18173: mov r8, r11
    r8 = v4473;

    // 0x142b18176: xor r8, rdi
    r8 = t28;

    // 0x142b18179: imul r8, rdi
    r8 = t29;

    // 0x142b1817d: mov rcx, r8
    rcx = v4603;

    // 0x142b18180: shr rcx, 0x3c
    rcx = t30;

    // 0x142b18184: mov rsi, r8
    rsi = v4603;

    // 0x142b18187: shr rsi, 0x20
    rsi = t31;

    // 0x142b1818b: shr rsi, cl
    rsi = t32;

    // 0x142b1818e: imul rdx, rax
    rdx = t33;

    // 0x142b18192: xor rsi, r8
    rsi = t34;

    // 0x142b18195: imul rsi, rdi
    rsi = t35;

    // 0x142b18199: xor rsi, rdx
    rsi = t36;

    // 0x142b181a6: mov rdi, r11
    rdi = v4473;

    // 0x142b181a9: xor rdi, rax
    rdi = t37;

    // 0x142b181ac: imul rdi, rax
    rdi = t38;

    // 0x142b181b0: mov rcx, rdi
    rcx = v4665;

    // 0x142b181b3: shr rcx, 0x3c
    rcx = t39;

    // 0x142b181b7: mov r8, rdi
    r8 = v4665;

    // 0x142b181ba: shr r8, 0x20
    r8 = t40;

    // 0x142b181be: shr r8, cl
    r8 = t41;

    // 0x142b181cb: xor rcx, rsi
    rcx = t42;

    // 0x142b181ce: xor r8, rdi
    r8 = t43;

    // 0x142b181d1: imul r8, rax
    r8 = t44;

    // 0x142b181d5: xor r8, rdx
    r8 = t45;

    // 0x142b181e2: xor rsi, r8
    rsi = t46;

    // 0x142b181e5: xor r9, rdx
    r9 = t47;

    // 0x142b181f9: add r10, r9
    r10 = t48;

    // 0x142b181fe: or rsi, rcx
    rsi = t49;

    // 0x142b18201: sete al
    rax = t50;

    // 0x142b1820e: mov r8, r11
    r8 = v4473;

    // 0x142b18211: xor r8, rsi
    r8 = t51;

    // 0x142b18214: imul r8, rsi
    r8 = t52;

    // 0x142b18218: mov rcx, r8
    rcx = v4785;

    // 0x142b1821b: shr rcx, 0x3c
    rcx = t53;

    // 0x142b1821f: mov rdi, r8
    rdi = v4785;

    // 0x142b18222: shr rdi, 0x20
    rdi = t54;

    // 0x142b18226: shr rdi, cl
    rdi = t55;

    // 0x142b18229: xor rdi, r8
    rdi = t56;

    // 0x142b1822c: imul rdi, rsi
    rdi = t57;

    // 0x142b18230: xor rdi, rdx
    rdi = t58;

    // 0x142b18245: sete cl
    rcx = t59;

    // 0x142b18248: and ecx, eax
    rcx = t60;

    // 0x142b1824a: mov r11, rcx
    r11 = v4847;

    // 0x142b1825e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3077;

    // 0x142b18265: mov rdi, r14
    rdi = v4869;

    // 0x142b1826f: mov rcx, rdi
    rcx = v4880;

    // 0x142b18276: mov rsi, rdi
    rsi = v4880;

    // 0x142b1828a: mov r9, r14
    r9 = v4869;

    // 0x142b18294: mov rcx, r9
    rcx = v4920;

    // 0x142b1829b: mov rdx, r9
    rdx = v4920;

    // 0x142b182cd: mov rdi, r14
    rdi = v4869;

    // 0x142b182d7: mov rcx, rdi
    rcx = v4998;

    // 0x142b182de: mov r8, rdi
    r8 = v4998;

    // 0x142b18309: mov r8, r14
    r8 = v4869;

    // 0x142b18313: mov rcx, r8
    rcx = v5065;

    // 0x142b1831a: mov r9, r8
    r9 = v5065;

    // 0x142b1833e: imul r10, r11
    r10 = t61;

    // 0x142b18345: mov r11, qword ptr [rbp - 0x10]
    r11 = v2838;

    // 0x142b1835a: sub rax, r10
    rax = t62;

    // 0x142b1835d: imul rax, rdi
    rax = v5156;

    // 0x142b1836a: mov r8, rdi
    r8 = v5182;

    // 0x142b1837b: mov rdi, r14
    rdi = v4869;

    // 0x142b18385: mov rcx, rdi
    rcx = v5201;

    // 0x142b1838c: mov r9, rdi
    r9 = v5201;

    // 0x142b183b1: add rax, r10
    rax = t63;

    // 0x142b183b4: mov rcx, r9
    rcx = v5259;

    // 0x142b183b7: sub rcx, rax
    rcx = t64;

    // 0x142b183c4: add rdi, rcx
    rdi = t65;

    // 0x142b183cb: add rdi, rax
    rdi = v5277;

    // 0x142b183d8: mov r14, qword ptr [rbp - 0x58]
    r14 = v3129;

    // 0x142b183dc: mov rdx, r14
    rdx = v5319;

    // 0x142b183df: xor rdx, rax
    rdx = v5317;

    // 0x142b183e6: mov rcx, rdx
    rcx = v5330;

    // 0x142b183ed: mov r10, rdx
    r10 = v5330;

    // 0x142b18401: mov r8, r14
    r8 = v5319;

    // 0x142b18404: xor r8, rsi
    r8 = v5359;

    // 0x142b1840b: mov rcx, r8
    rcx = v5370;

    // 0x142b18412: mov r9, r8
    r9 = v5370;

    // 0x142b18419: shr r9, cl
    r9 = v5385;

    // 0x142b18444: mov rsi, r14
    rsi = v5319;

    // 0x142b18447: xor rsi, rdx
    rsi = v5437;

    // 0x142b1844e: mov rcx, rsi
    rcx = v5448;

    // 0x142b18455: mov r8, rsi
    r8 = v5448;

    // 0x142b18479: mov r11, qword ptr [rbp - 0x28]
    r11 = v3448;

    // 0x142b1848a: sub r9, rdi
    r9 = t66;

    // 0x142b18494: imul r9, rcx
    r9 = v5517;

    // 0x142b184af: mov rsi, r14
    rsi = v5319;

    // 0x142b184b2: xor rsi, rdx
    rsi = v5562;

    // 0x142b184b9: mov rcx, rsi
    rcx = v5573;

    // 0x142b184c0: mov r8, rsi
    r8 = v5573;

    // 0x142b184f8: mov rbx, rcx
    rbx = v5653;

    // 0x142b18509: mov rdx, r14
    rdx = v5319;

    // 0x142b1850c: xor rdx, rax
    rdx = v5673;

    // 0x142b18513: mov rcx, rdx
    rcx = v5684;

    // 0x142b1851a: mov rsi, rdx
    rsi = v5684;

    // 0x142b18535: mov rax, rsi
    rax = v5724;

    // 0x142b18538: sub rax, rdi
    rax = t67;

    // 0x142b1853b: sub rax, r9
    rax = t68;

    // 0x142b18548: add r8, rax
    r8 = t69;

    // 0x142b18555: mov rdx, r14
    rdx = v5319;

    // 0x142b18558: xor rdx, rax
    rdx = v5770;

    // 0x142b1855f: mov rcx, rdx
    rcx = v5781;

    // 0x142b18566: mov r10, rdx
    r10 = v5781;

    // 0x142b1857d: mov r11, r14
    r11 = v5319;

    // 0x142b18580: xor r11, rsi
    r11 = v5817;

    // 0x142b18587: mov rcx, r11
    rcx = v5828;

    // 0x142b1858e: mov rdx, r11
    rdx = v5828;

    // 0x142b185b0: mov rsi, r14
    rsi = v5319;

    // 0x142b185b3: xor rsi, rax
    rsi = v5879;

    // 0x142b185ba: mov rcx, rsi
    rcx = v5890;

    // 0x142b185c1: mov r11, rsi
    r11 = v5890;

    // 0x142b185f6: mov rsi, r13
    rsi = v4431;

    // 0x142b185fc: lea r13, [r9 + r8]
    r13 = v5538;

    // 0x142b18600: add r13, rdi
    r13 = t70;

    // 0x142b1860d: sub rax, r13
    rax = t71;

    // 0x142b18618: imul rax, r11
    rax = v5982;

    // 0x142b1862f: mov r11, r14
    r11 = v5319;

    // 0x142b18632: xor r11, rsi
    r11 = v6023;

    // 0x142b18639: mov rcx, r11
    rcx = v6034;

    // 0x142b18640: mov rbx, r11
    rbx = v6034;

    // 0x142b1866f: mov rbx, rsi
    rbx = v6097;

    // 0x142b1867c: mov rsi, r14
    rsi = v5319;

    // 0x142b1867f: xor rsi, rdx
    rsi = v6106;

    // 0x142b18686: mov rcx, rsi
    rcx = v6117;

    // 0x142b1868d: mov r11, rsi
    r11 = v6117;

    // 0x142b186a1: sub r11, rdi
    r11 = t72;

    // 0x142b186a4: sub r11, r9
    r11 = t73;

    // 0x142b186a7: sub r11, r8
    r11 = v6172;

    // 0x142b186aa: sub r11, rax
    r11 = t74;

    // 0x142b186b7: add rcx, r11
    rcx = t75;

    // 0x142b186ba: add r13, qword ptr [rbp - 0xb8]
    r13 = t76;

    // 0x142b186c1: add r13, rax
    r13 = t77;

    // 0x142b186c8: mov rsi, rbx
    rsi = v6104;

    // 0x142b186d9: add r13, rax
    r13 = t78;

    // 0x142b186dc: add r13, rcx
    r13 = v6241;

    // 0x142b186ef: mov rax, qword ptr [rbp - 0x40]
    rax = v2983;

    // 0x142b186f6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3090;

    // 0x142b186fa: sub rcx, rax
    rcx = t79;

    // 0x142b186fd: mov r13, qword ptr [rbp - 0x30]
    r13 = v5136;

    // 0x142b18701: imul rcx, r13
    rcx = v6296;

    // 0x142b18705: add rcx, rax
    rcx = t80;

    // 0x142b18708: mov rax, rcx
    rax = v6310;

    // 0x142b1870f: add r12, qword ptr [rbp - 0x38]
    r12 = v3887;

    // 0x142b18721: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3013;

    // 0x142b18725: sub rdx, rax
    rdx = t81;

    // 0x142b18728: mov r10, qword ptr [rbp - 0x98]
    r10 = v5230;

    // 0x142b18733: sub r12, rax
    r12 = t82;

    // 0x142b18736: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3478;

    // 0x142b1873a: sub rcx, rax
    rcx = t82;

    // 0x142b1873d: add rax, rdx
    rax = v6318;

    // 0x142b18740: sub r12, rdx
    r12 = v6357;

    // 0x142b18743: sub rcx, rdx
    rcx = v6367;

    // 0x142b18746: mov r9, qword ptr [rbp - 0x28]
    r9 = v5653;

    // 0x142b1874a: mov rdx, r9
    rdx = v6399;

    // 0x142b1874d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5525;

    // 0x142b18751: or rdx, rbx
    rdx = v6403;

    // 0x142b18758: imul r12, rdx
    r12 = v6383;

    // 0x142b1875c: add rax, r12
    rax = t83;

    // 0x142b1875f: sub rcx, r12
    rcx = t84;

    // 0x142b18762: or rsi, qword ptr [rbp - 0x10]
    rsi = v5990;

    // 0x142b18766: imul rcx, rsi
    rcx = v6435;

    // 0x142b1876a: mov r12, rsi
    r12 = v6443;

    // 0x142b1876d: add rcx, rax
    rcx = t85;

    // 0x142b18774: mov rax, r14
    rax = v5319;

    // 0x142b1878b: mov rsi, rax
    rsi = v6488;

    // 0x142b1878e: mov rcx, rdx
    rcx = v6489;

    // 0x142b187b9: add rax, rsi
    rax = v6493;

    // 0x142b187c8: lea rsi, [rax + rcx]
    rsi = v6551;

    // 0x142b187d9: add rcx, rcx
    rcx = v6557;

    // 0x142b187dc: mov rdi, rsi
    rdi = v6553;

    // 0x142b187df: sub rsi, rcx
    rsi = v6553;

    // 0x142b187e8: mov rcx, rax
    rcx = v6535;

    // 0x142b187fb: mov r8, rax
    r8 = v6535;

    // 0x142b18825: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3694;

    // 0x142b18829: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3762;

    // 0x142b1884b: mov rdx, r15
    rdx = v4398;

    // 0x142b1885b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2792;

    // 0x142b18868: or r13, rbx
    r13 = v6304;

    // 0x142b1886b: or r9, r10
    r9 = v6351;

    // 0x142b18872: or r13, r9
    r13 = v6753;

    // 0x142b18875: mov rax, qword ptr [rbp - 0x130]
    rax = v3064;

    // 0x142b1887c: sub rax, rcx
    rax = t86;

    // 0x142b1887f: imul rax, r13
    rax = v6787;

    // 0x142b18883: mov r8, r13
    r8 = v6778;

    // 0x142b18886: mov r13, r15
    r13 = v6745;

    // 0x142b1888c: sub r13, rax
    r13 = t87;

    // 0x142b1888f: add rax, rcx
    rax = t88;

    // 0x142b18892: imul r13, r12
    r13 = v6811;

    // 0x142b18896: add r13, rax
    r13 = t89;

    // 0x142b18899: mov rax, qword ptr [rbp - 0xa0]
    rax = v3077;

    // 0x142b188aa: mov rsi, rax
    rsi = v6849;

    // 0x142b188ba: mov rsi, r8
    rsi = v6799;

    // 0x142b188c0: imul rsi, rax
    rsi = v6861;

    // 0x142b188dd: mov rax, qword ptr [rbp - 0xc8]
    rax = v5629;

    // 0x142b188eb: mov rax, qword ptr [rbp - 0xf8]
    rax = v4376;

    // 0x142b188f2: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4450;

    // 0x142b18908: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4513;

    // 0x142b18920: or rdx, r12
    rdx = v6454;

    // 0x142b1892d: imul rax, rdx
    rax = v6978;

    // 0x142b1893e: imul rdx, rdi
    rdx = v6735;

    // 0x142b18946: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3155;

    // 0x142b1894d: mov rax, qword ptr [rbp - 0x140]
    rax = v3116;

    // 0x142b18954: sub rax, rdi
    rax = t90;

    // 0x142b18957: mov r9, r8
    r9 = v6799;

    // 0x142b1895e: imul rax, r8
    rax = v7013;

    // 0x142b18962: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3619;

    // 0x142b18969: sub rdx, rdi
    rdx = t91;

    // 0x142b1896c: sub rdx, rax
    rdx = t92;

    // 0x142b18979: add r8, rdx
    r8 = t93;

    // 0x142b1897c: add rax, rdi
    rax = t94;

    // 0x142b1897f: imul r8, r12
    r8 = v7058;

    // 0x142b18983: add r8, rax
    r8 = t95;

    // 0x142b1898a: mov r8, qword ptr [rbp - 0x58]
    r8 = v3129;

    // 0x142b18991: imul r8, r9
    r8 = v7099;

    // 0x142b18995: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3284;

    // 0x142b189aa: add rdx, r8
    rdx = v7107;

    // 0x142b189b7: mov r8, qword ptr [rbp - 0x148]
    r8 = v3142;

    // 0x142b189be: sub r15, r8
    r15 = t96;

    // 0x142b189c1: imul r15, r12
    r15 = v7173;

    // 0x142b189cf: mov r9, rsi
    r9 = v6949;

    // 0x142b189d9: mov rcx, r9
    rcx = v7196;

    // 0x142b189e0: mov rax, r9
    rax = v7196;

    // 0x142b189ea: add r15, r8
    r15 = t97;

    // 0x142b189fe: mov r11, rsi
    r11 = v6949;

    // 0x142b18a08: mov rcx, r11
    rcx = v7255;

    // 0x142b18a0f: mov rdx, r11
    rdx = v7255;

    // 0x142b18a3a: mov r11, rsi
    r11 = v6949;

    // 0x142b18a44: mov rcx, r11
    rcx = v7322;

    // 0x142b18a4b: mov rbx, r11
    rbx = v7322;

    // 0x142b18a7d: mov rcx, rsi
    rcx = v7387;

    // 0x142b18a84: mov rbx, rsi
    rbx = v7387;

    // 0x142b18aa8: mov rdx, rdi
    rdx = v7009;

    // 0x142b18abd: mov r12, r10
    r12 = v7452;

    // 0x142b18ace: add r12, rdx
    r12 = v7450;

    // 0x142b18ad1: mov r11, r9
    r11 = v7458;

    // 0x142b18ad4: sub r11, rdx
    r11 = t98;

    // 0x142b18aec: mov rax, r14
    rax = v6943;

    // 0x142b18af6: mov rcx, rax
    rcx = v7528;

    // 0x142b18afd: mov rdx, rax
    rdx = v7528;

    // 0x142b18b18: mov rax, r14
    rax = v6943;

    // 0x142b18b22: mov rcx, rax
    rcx = v7579;

    // 0x142b18b29: mov rsi, rax
    rsi = v7579;

    // 0x142b18b47: mov r10, r14
    r10 = v6943;

    // 0x142b18b51: mov rcx, r10
    rcx = v7637;

    // 0x142b18b58: mov r8, r10
    r8 = v7637;

    // 0x142b18b9f: mov rcx, r14
    rcx = v7727;

    // 0x142b18ba6: mov r8, r14
    r8 = v7727;

    // 0x142b18bc9: mov r8, qword ptr [rbp - 0x150]
    r8 = v2673;

    // 0x142b18bd0: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6249;

    // 0x142b18bda: mov rax, qword ptr [rbp - 0x80]
    rax = v6456;

    // 0x142b18be6: mov rax, qword ptr [rbp - 0x40]
    rax = v6882;

    // 0x142b18bee: mov rax, qword ptr [rbp - 0x50]
    rax = v6994;

    // 0x142b18bf9: mov rax, qword ptr [rbp - 0x48]
    rax = v7078;

    // 0x142b18c04: mov rax, qword ptr [rbp - 0x88]
    rax = v7152;

    // 0x142b18c20: imul ecx, dword ptr [rbp - 0x14]
    rcx = t99;

    // 0x142b18c24: add ecx, dword ptr [rbp - 0xa8]
    rcx = t100;

    // 0x142b18c2d: imul rdi, rcx
    rdi = t101;

    // 0x142b18c31: add rdi, r11
    rdi = t102;

    // 0x142b18c34: imul rdi, qword ptr [rbp - 0x38]
    rdi = v7934;

    // 0x142b18c39: add r12, rdi
    r12 = t103;

    // 0x142b18c3c: sub r9, rdi
    r9 = t104;

    // 0x142b18c3f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6454;

    // 0x142b18c43: imul r9, rsi
    r9 = v7954;

    // 0x142b18c47: add r9, r12
    r9 = t105;

    // 0x142b18c51: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3182;

    // 0x142b18c58: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3157;

    // 0x142b18c5f: sub rdx, rcx
    rdx = t106;

    // 0x142b18c62: imul rdx, qword ptr [rbp - 0x70]
    rdx = v7991;

    // 0x142b18c78: sub rax, rcx
    rax = t107;

    // 0x142b18c7b: add rcx, rdx
    rcx = t108;

    // 0x142b18c7e: sub rax, rdx
    rax = t109;

    // 0x142b18c8b: add rdx, rax
    rdx = t110;

    // 0x142b18c8e: imul rdx, rsi
    rdx = v8038;

    // 0x142b18c92: add rdx, rcx
    rdx = t111;

    // 0x142b18c9c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4730;

    // 0x142b18ca3: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5259;

    // 0x142b18caa: sub rdx, rcx
    rdx = t112;

    // 0x142b18cb7: add rax, rdx
    rax = t113;

    // 0x142b18cc2: add rax, rcx
    rax = v8069;

    // 0x142b18ccf: sub rcx, rax
    rcx = t114;

    // 0x142b18cd2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5525;

    // 0x142b18cd6: imul rcx, rsi
    rcx = v8105;

    // 0x142b18cda: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5724;

    // 0x142b18ce1: sub rdx, rax
    rdx = t115;

    // 0x142b18ce4: sub rdx, rcx
    rdx = t116;

    // 0x142b18ce7: mov rdi, rdx
    rdi = v8129;

    // 0x142b18cf4: add rdx, rdi
    rdx = t117;

    // 0x142b18cfc: add rax, qword ptr [rbp - 0xb8]
    rax = t118;

    // 0x142b18d03: add rax, rcx
    rax = t119;

    // 0x142b18d10: add rcx, rax
    rcx = t120;

    // 0x142b18d13: add rcx, rdx
    rcx = v8171;

    // 0x142b18d2e: mov rax, qword ptr [rbp - 0x108]
    rax = v4847;

    // 0x142b18d35: imul r9, rax
    r9 = t121;

    // 0x142b18d43: imul rcx, rax
    rcx = t122;

    // 0x142b18d51: add rax, rcx
    rax = t123;

    // 0x142b18d54: imul rax, qword ptr [rbp - 0x30]
    rax = v8222;

    // 0x142b18d59: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6760;

    // 0x142b18d5d: or rdi, rsi
    rdi = v8113;

    // 0x142b18d60: sub rcx, rax
    rcx = t124;

    // 0x142b18d6d: add rdx, rcx
    rdx = t125;

    // 0x142b18d70: imul rdx, rdi
    rdx = v8253;

    // 0x142b18d74: sub rcx, rdx
    rcx = t126;

    // 0x142b18d81: add rsi, rcx
    rsi = t127;

    // 0x142b18d84: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8275;

    // 0x142b18d89: sub rcx, rsi
    rcx = t128;

    // 0x142b18d96: add rdi, rcx
    rdi = t129;

    // 0x142b18d9e: mov rcx, r9
    rcx = v8210;

    // 0x142b18da1: add rcx, qword ptr [rbp - 0xb0]
    rcx = t130;

    // 0x142b18da8: add rcx, rax
    rcx = t131;

    // 0x142b18dab: add rcx, rdx
    rcx = t132;

    // 0x142b18dae: add rcx, rsi
    rcx = t133;

    // 0x142b18db1: add rcx, rdi
    rcx = v8335;

    // 0x142b18dbe: add rax, rcx
    rax = t134;

    // 0x142b18dc1: add rax, r10
    rax = t135;

    // 0x142b18dc4: mov r12, r8
    r12 = v7791;

    // 0x142b18dce: pop rbp
    rbp = v2057;

    // 0x1403a3fc3: mov rsp, r12
    rsp = v8369;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7806;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6831;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7830;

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
    r9 = v7856;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7869;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7225;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7968;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v8050;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a3fd3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t136;
    *(uint8_t*)0x7fff001fee4e = t137;
    *(uint8_t*)0x7fff001fee4d = t138;
    *(uint8_t*)0x7fff001fee4c = t139;
    *(uint8_t*)0x7fff001fee4b = t140;
    *(uint8_t*)0x7fff001fee4a = t141;
    *(uint8_t*)0x7fff001fee49 = t142;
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
    *(uint8_t*)0x7fff001fee77 = t143;
    *(uint8_t*)0x7fff001fee76 = t144;
    *(uint8_t*)0x7fff001fee75 = t145;
    *(uint8_t*)0x7fff001fee74 = t146;
    *(uint8_t*)0x7fff001fee73 = t147;
    *(uint8_t*)0x7fff001fee72 = t148;
    *(uint8_t*)0x7fff001fee71 = t149;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t150;
    *(uint8_t*)0x7fff001fee96 = t151;
    *(uint8_t*)0x7fff001fee95 = t152;
    *(uint8_t*)0x7fff001fee94 = t153;
    *(uint8_t*)0x7fff001fee93 = t154;
    *(uint8_t*)0x7fff001fee92 = t155;
    *(uint8_t*)0x7fff001fee91 = t156;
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
    *(uint8_t*)0x7fff001feecf = t157;
    *(uint8_t*)0x7fff001feece = t158;
    *(uint8_t*)0x7fff001feecd = t159;
    *(uint8_t*)0x7fff001feecc = t160;
    *(uint8_t*)0x7fff001feecb = t161;
    *(uint8_t*)0x7fff001feeca = t162;
    *(uint8_t*)0x7fff001feec9 = t163;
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
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001fef2f = t171;
    *(uint8_t*)0x7fff001fef2e = t172;
    *(uint8_t*)0x7fff001fef2d = t173;
    *(uint8_t*)0x7fff001fef2c = t174;
    *(uint8_t*)0x7fff001fef2b = t175;
    *(uint8_t*)0x7fff001fef2a = t176;
    *(uint8_t*)0x7fff001fef29 = t177;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t178;
    *(uint8_t*)0x7fff001fef3e = t179;
    *(uint8_t*)0x7fff001fef3d = t180;
    *(uint8_t*)0x7fff001fef3c = t181;
    *(uint8_t*)0x7fff001fef3b = t182;
    *(uint8_t*)0x7fff001fef3a = t183;
    *(uint8_t*)0x7fff001fef39 = t184;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t185;
    *(uint8_t*)0x7fff001fef46 = t186;
    *(uint8_t*)0x7fff001fef45 = t187;
    *(uint8_t*)0x7fff001fef44 = t188;
    *(uint8_t*)0x7fff001fef43 = t189;
    *(uint8_t*)0x7fff001fef42 = t190;
    *(uint8_t*)0x7fff001fef41 = t191;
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
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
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
    *(uint8_t*)0x7fff001fef97 = t199;
    *(uint8_t*)0x7fff001fef96 = t200;
    *(uint8_t*)0x7fff001fef95 = t201;
    *(uint8_t*)0x7fff001fef94 = t202;
    *(uint8_t*)0x7fff001fef93 = t203;
    *(uint8_t*)0x7fff001fef92 = t204;
    *(uint8_t*)0x7fff001fef91 = t205;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t206;
    *(uint8_t*)0x7fff001fef9e = t207;
    *(uint8_t*)0x7fff001fef9d = t208;
    *(uint8_t*)0x7fff001fef9c = t209;
    *(uint8_t*)0x7fff001fef9b = t210;
    *(uint8_t*)0x7fff001fef9a = t211;
    *(uint8_t*)0x7fff001fef99 = t212;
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
    *(uint8_t*)0x7fff001fefb7 = t213;
    *(uint8_t*)0x7fff001fefb6 = t214;
    *(uint8_t*)0x7fff001fefb5 = t215;
    *(uint8_t*)0x7fff001fefb4 = t216;
    *(uint8_t*)0x7fff001fefb3 = t217;
    *(uint8_t*)0x7fff001fefb2 = t218;
    *(uint8_t*)0x7fff001fefb1 = t219;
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

    // 0x1403db795: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005bdec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005bdfd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b17b8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b17bbf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x97e7bb58e7f56edd;

    // 0x142b17bd2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x97e7bb58e7f56ede;

    // 0x142b17c00: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x142b17c34: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x5;
    *(uint8_t*)0x7fff001fecfe = 0x1;
    *(uint8_t*)0x7fff001fecfd = 0xc1;
    *(uint8_t*)0x7fff001fecfc = 0x29;
    *(uint8_t*)0x7fff001fecfb = 0x25;
    *(uint8_t*)0x7fff001fecfa = 0x3c;
    *(uint8_t*)0x7fff001fecf9 = 0x10;
    *(uint64_t*)0x7fff001fecf8 = v2924;

    // 0x142b17c6b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2983;

    // 0x142b17c85: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t220;
    *(uint8_t*)0x7fff001fedbe = t221;
    *(uint8_t*)0x7fff001fedbd = t222;
    *(uint8_t*)0x7fff001fedbc = t223;
    *(uint8_t*)0x7fff001fedbb = t224;
    *(uint8_t*)0x7fff001fedba = t225;
    *(uint8_t*)0x7fff001fedb9 = t226;
    *(uint64_t*)0x7fff001fedb8 = v3013;

    // 0x142b17c9a: cmp r10, r8
    *(bytes<0>*)<sym> = 0x478f202faea25530;

    // 0x142b17ca5: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xe3;
    *(uint8_t*)0x7fff001fed7e = 0x55;
    *(uint8_t*)0x7fff001fed7d = 0x5d;
    *(uint8_t*)0x7fff001fed7c = 0xfb;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x3b;
    *(uint8_t*)0x7fff001fed79 = 0xe;
    *(uint64_t*)0x7fff001fed78 = v3051;

    // 0x142b17cb1: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t227;
    *(uint8_t*)0x7fff001fed06 = t228;
    *(uint8_t*)0x7fff001fed05 = t229;
    *(uint8_t*)0x7fff001fed04 = t230;
    *(uint8_t*)0x7fff001fed03 = t231;
    *(uint8_t*)0x7fff001fed02 = t232;
    *(uint8_t*)0x7fff001fed01 = t233;
    *(uint64_t*)0x7fff001fed00 = v3064;

    // 0x142b17cbd: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3077;

    // 0x142b17cc9: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t234;
    *(uint8_t*)0x7fff001fedce = t235;
    *(uint8_t*)0x7fff001fedcd = t236;
    *(uint8_t*)0x7fff001fedcc = t237;
    *(uint8_t*)0x7fff001fedcb = t238;
    *(uint8_t*)0x7fff001fedca = t239;
    *(uint8_t*)0x7fff001fedc9 = t240;
    *(uint64_t*)0x7fff001fedc8 = v3090;

    // 0x142b17cd5: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3103;

    // 0x142b17ce4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t241;
    *(uint8_t*)0x7fff001fecf6 = t242;
    *(uint8_t*)0x7fff001fecf5 = t243;
    *(uint8_t*)0x7fff001fecf4 = t244;
    *(uint8_t*)0x7fff001fecf3 = t245;
    *(uint8_t*)0x7fff001fecf2 = t246;
    *(uint8_t*)0x7fff001fecf1 = t247;
    *(uint64_t*)0x7fff001fecf0 = v3116;

    // 0x142b17cf3: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3129;

    // 0x142b17cff: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t248;
    *(uint8_t*)0x7fff001fecee = t249;
    *(uint8_t*)0x7fff001feced = t250;
    *(uint8_t*)0x7fff001fecec = t251;
    *(uint8_t*)0x7fff001feceb = t252;
    *(uint8_t*)0x7fff001fecea = t253;
    *(uint8_t*)0x7fff001fece9 = t254;
    *(uint64_t*)0x7fff001fece8 = v3142;

    // 0x142b17d16: mov ebx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t255;

    // 0x142b17d1e: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = t203;
    *(uint8_t*)0x7fff001fee1e = t204;
    *(uint8_t*)0x7fff001fee1d = t205;
    *(uint8_t*)0x7fff001fee1c = t256;
    *(uint32_t*)0x7fff001fee1c = v3159;

    // 0x142b17d29: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t257;
    *(uint8_t*)0x7fff001fee06 = t258;
    *(uint8_t*)0x7fff001fee05 = t259;
    *(uint8_t*)0x7fff001fee04 = t260;
    *(uint8_t*)0x7fff001fee03 = t261;
    *(uint8_t*)0x7fff001fee02 = t262;
    *(uint8_t*)0x7fff001fee01 = t263;
    *(uint64_t*)0x7fff001fee00 = v3169;

    // 0x142b17d35: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t264;
    *(uint8_t*)0x7fff001fecd6 = t265;
    *(uint8_t*)0x7fff001fecd5 = t266;
    *(uint8_t*)0x7fff001fecd4 = t267;
    *(uint8_t*)0x7fff001fecd3 = t268;
    *(uint8_t*)0x7fff001fecd2 = t269;
    *(uint8_t*)0x7fff001fecd1 = t270;
    *(uint64_t*)0x7fff001fecd0 = v3182;

    // 0x142b17d46: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001fed77 = 0x20;
    *(uint8_t*)0x7fff001fed76 = 0x5d;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x46;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x92;
    *(uint8_t*)0x7fff001fed71 = 0x11;
    *(uint64_t*)0x7fff001fed70 = v3002;

    // 0x142b17d94: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3284;

    // 0x142b17d9e: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t271;
    *(uint8_t*)0x7fff001fecde = t272;
    *(uint8_t*)0x7fff001fecdd = t273;
    *(uint8_t*)0x7fff001fecdc = t274;
    *(uint8_t*)0x7fff001fecdb = t275;
    *(uint8_t*)0x7fff001fecda = t276;
    *(uint8_t*)0x7fff001fecd9 = t277;
    *(uint64_t*)0x7fff001fecd8 = v3157;

    // 0x142b17db9: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001ff027 = t278;
    *(uint8_t*)0x7fff001ff026 = t279;
    *(uint8_t*)0x7fff001ff025 = t280;
    *(uint8_t*)0x7fff001ff024 = t281;
    *(uint8_t*)0x7fff001ff023 = t282;
    *(uint8_t*)0x7fff001ff022 = t283;
    *(uint8_t*)0x7fff001ff021 = t284;
    *(uint64_t*)0x7fff001ff020 = v3328;

    // 0x142b17dcd: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x142b17e08: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x5982b73ef45794d3;

    // 0x142b17e1c: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x5982b73ef45794d4;

    // 0x142b17e2c: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3448;

    // 0x142b17e3b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3478;

    // 0x142b17e3f: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t285;
    *(uint8_t*)0x7fff001fed8e = t286;
    *(uint8_t*)0x7fff001fed8d = t287;
    *(uint8_t*)0x7fff001fed8c = t288;
    *(uint8_t*)0x7fff001fed8b = t289;
    *(uint8_t*)0x7fff001fed8a = t290;
    *(uint8_t*)0x7fff001fed89 = t291;
    *(uint64_t*)0x7fff001fed88 = v3155;

    // 0x142b17e52: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3403;

    // 0x142b17eb4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x8a;
    *(uint8_t*)0x7fff001fed0e = 0x1c;
    *(uint8_t*)0x7fff001fed0d = 0xa2;
    *(uint8_t*)0x7fff001fed0c = 0x11;
    *(uint8_t*)0x7fff001fed0b = 0x61;
    *(uint8_t*)0x7fff001fed0a = 0x5b;
    *(uint8_t*)0x7fff001fed09 = 0x84;
    *(uint64_t*)0x7fff001fed08 = v3619;

    // 0x142b17ebb: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xf2;
    *(uint8_t*)0x7fff001feda6 = 0x78;
    *(uint8_t*)0x7fff001feda5 = 0xe4;
    *(uint8_t*)0x7fff001feda4 = 0x9c;
    *(uint8_t*)0x7fff001feda3 = 0x94;
    *(uint8_t*)0x7fff001feda2 = 0x12;
    *(uint8_t*)0x7fff001feda1 = 0x55;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x142b17ee2: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3694;

    // 0x142b17f1e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t292;
    *(uint8_t*)0x7fff001fed26 = t293;
    *(uint8_t*)0x7fff001fed25 = t294;
    *(uint8_t*)0x7fff001fed24 = t295;
    *(uint8_t*)0x7fff001fed23 = t296;
    *(uint8_t*)0x7fff001fed22 = t297;
    *(uint8_t*)0x7fff001fed21 = t298;
    *(uint64_t*)0x7fff001fed20 = v3762;

    // 0x142b17f2a: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x142b17f65: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3845;

    // 0x142b17f82: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3887;

    // 0x142b17fc3: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b17fcb: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b17ff3: cmp r8d, 0x83dac7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b17fff: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b1804b: cmp qword ptr [rbp - 0x20], r13
    *(bytes<0>*)<sym> = v3845;

    // 0x142b18053: cmp rsi, r13
    *(bytes<0>*)<sym> = v4189;

    // 0x142b18080: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b180ad: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x41;
    *(uint8_t*)0x7fff001fed3e = 0x8a;
    *(uint8_t*)0x7fff001fed3d = 0x83;
    *(uint8_t*)0x7fff001fed3c = 0xda;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0x61;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4376;

    // 0x142b180f6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xbe;
    *(uint8_t*)0x7fff001fed46 = 0x75;
    *(uint8_t*)0x7fff001fed45 = 0xfc;
    *(uint8_t*)0x7fff001fed44 = 0x24;
    *(uint8_t*)0x7fff001fed43 = 0x38;
    *(uint8_t*)0x7fff001fed42 = 0xbd;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v4450;

    // 0x142b18130: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xb3;
    *(uint8_t*)0x7fff001fed4e = 0xc6;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xf7;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0x20;
    *(uint8_t*)0x7fff001fed49 = 0x9;
    *(uint64_t*)0x7fff001fed48 = v4513;

    // 0x142b181e8: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t299;
    *(uint8_t*)0x7fff001fed16 = t300;
    *(uint8_t*)0x7fff001fed15 = t301;
    *(uint8_t*)0x7fff001fed14 = t302;
    *(uint8_t*)0x7fff001fed13 = t303;
    *(uint8_t*)0x7fff001fed12 = t304;
    *(uint8_t*)0x7fff001fed11 = t305;
    *(uint64_t*)0x7fff001fed10 = v4730;

    // 0x142b1823d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x142b18248: and ecx, eax
    *(bytes<0>*)<sym> = t307;

    // 0x142b1824d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t308;
    *(uint8_t*)0x7fff001fed2e = t309;
    *(uint8_t*)0x7fff001fed2d = t310;
    *(uint8_t*)0x7fff001fed2c = t311;
    *(uint8_t*)0x7fff001fed2b = t312;
    *(uint8_t*)0x7fff001fed2a = t313;
    *(uint8_t*)0x7fff001fed29 = t314;
    *(uint64_t*)0x7fff001fed28 = v4847;

    // 0x142b1834c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5136;

    // 0x142b1836d: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142b18399: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5230;

    // 0x142b183aa: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xb3;
    *(uint8_t*)0x7fff001fed36 = 0x8f;
    *(uint8_t*)0x7fff001fed35 = 0xf6;
    *(uint8_t*)0x7fff001fed34 = 0x8d;
    *(uint8_t*)0x7fff001fed33 = 0xcf;
    *(uint8_t*)0x7fff001fed32 = 0xcc;
    *(uint8_t*)0x7fff001fed31 = 0x55;
    *(uint64_t*)0x7fff001fed30 = v5259;

    // 0x142b18490: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5525;

    // 0x142b1849b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xeb;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xcf;
    *(uint8_t*)0x7fff001fed63 = 0xb9;
    *(uint8_t*)0x7fff001fed62 = 0x75;
    *(uint8_t*)0x7fff001fed61 = 0x63;
    *(uint64_t*)0x7fff001fed60 = v5542;

    // 0x142b184e4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0xeb;
    *(uint8_t*)0x7fff001fed6d = 0x9b;
    *(uint8_t*)0x7fff001fed6c = 0xa;
    *(uint8_t*)0x7fff001fed6b = 0x6c;
    *(uint8_t*)0x7fff001fed6a = 0x5c;
    *(uint8_t*)0x7fff001fed69 = 0x74;
    *(uint64_t*)0x7fff001fed68 = v5629;

    // 0x142b184fb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5653;

    // 0x142b1852e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0xd8;
    *(uint8_t*)0x7fff001fed55 = 0xec;
    *(uint8_t*)0x7fff001fed54 = 0x6c;
    *(uint8_t*)0x7fff001fed53 = 0x24;
    *(uint8_t*)0x7fff001fed52 = 0x9a;
    *(uint8_t*)0x7fff001fed51 = 0x1a;
    *(uint64_t*)0x7fff001fed50 = v5724;

    // 0x142b18614: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5990;

    // 0x142b1865e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6dd6159820bad0d6;

    // 0x142b186cb: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6104;

    // 0x142b186df: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t315;
    *(uint8_t*)0x7fff001fed5e = t316;
    *(uint8_t*)0x7fff001fed5d = t317;
    *(uint8_t*)0x7fff001fed5c = t318;
    *(uint8_t*)0x7fff001fed5b = t319;
    *(uint8_t*)0x7fff001fed5a = t320;
    *(uint8_t*)0x7fff001fed59 = t321;
    *(uint64_t*)0x7fff001fed58 = v6249;

    // 0x142b18754: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6405;

    // 0x142b18770: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t322;
    *(uint8_t*)0x7fff001fedb6 = t323;
    *(uint8_t*)0x7fff001fedb5 = t324;
    *(uint8_t*)0x7fff001fedb4 = t325;
    *(uint8_t*)0x7fff001fedb3 = t326;
    *(uint8_t*)0x7fff001fedb2 = t327;
    *(uint8_t*)0x7fff001fedb1 = t328;
    *(uint64_t*)0x7fff001fedb0 = v6456;

    // 0x142b1880d: cmp rdi, r8
    *(bytes<0>*)<sym> = v6623;

    // 0x142b18816: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b18830: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = t329;
    *(uint8_t*)0x7fff001ff00e = t330;
    *(uint8_t*)0x7fff001ff00d = t331;
    *(uint8_t*)0x7fff001ff00c = t332;
    *(uint8_t*)0x7fff001ff00b = t333;
    *(uint8_t*)0x7fff001ff00a = t334;
    *(uint8_t*)0x7fff001ff009 = t335;
    *(uint64_t*)0x7fff001ff008 = v6687;

    // 0x142b1886e: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6760;

    // 0x142b188c8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v6882;

    // 0x142b18942: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v6994;

    // 0x142b1895a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6799;

    // 0x142b18986: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t336;
    *(uint8_t*)0x7fff001fedee = t337;
    *(uint8_t*)0x7fff001feded = t338;
    *(uint8_t*)0x7fff001fedec = t339;
    *(uint8_t*)0x7fff001fedeb = t340;
    *(uint8_t*)0x7fff001fedea = t341;
    *(uint8_t*)0x7fff001fede9 = t342;
    *(uint64_t*)0x7fff001fede8 = v7078;

    // 0x142b189a2: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6454;

    // 0x142b189b0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7152;

    // 0x142b18ad7: sub dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = t343;
    *(uint8_t*)0x7fff001fee1e = t344;
    *(uint8_t*)0x7fff001fee1d = t345;
    *(uint8_t*)0x7fff001fee1c = t346;
    *(uint32_t*)0x7fff001fee1c = t347;

    // 0x142b18bc6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xaad05d897499b1a8;

    // 0x142b18bd7: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t348;
    *(uint8_t*)0x7fff001fee46 = t349;
    *(uint8_t*)0x7fff001fee45 = t350;
    *(uint8_t*)0x7fff001fee44 = t351;
    *(uint8_t*)0x7fff001fee43 = t352;
    *(uint8_t*)0x7fff001fee42 = t353;
    *(uint8_t*)0x7fff001fee41 = t354;
    *(uint64_t*)0x7fff001fee40 = v7793;

    // 0x142b18bde: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
    *(uint64_t*)0x7fff001fee48 = v7806;

    // 0x142b18be2: mov qword ptr [r8 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
    *(uint64_t*)0x7fff001fee70 = v6831;

    // 0x142b18bea: mov qword ptr [r8 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7830;

    // 0x142b18bf2: mov qword ptr [r8 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7843;

    // 0x142b18bfd: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v7856;

    // 0x142b18c0b: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7869;

    // 0x142b18c12: mov qword ptr [r8 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v7225;

    // 0x142b18c20: imul ecx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t347;

    // 0x142b18c24: add ecx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t383;

    // 0x142b18c4a: mov qword ptr [r8 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t384;
    *(uint8_t*)0x7fff001fef46 = t385;
    *(uint8_t*)0x7fff001fef45 = t386;
    *(uint8_t*)0x7fff001fef44 = t387;
    *(uint8_t*)0x7fff001fef43 = t388;
    *(uint8_t*)0x7fff001fef42 = t389;
    *(uint8_t*)0x7fff001fef41 = t390;
    *(uint64_t*)0x7fff001fef40 = v7968;

    // 0x142b18c95: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
    *(uint64_t*)0x7fff001fefb0 = v8050;

    // 0x142b18d16: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t398;
    *(uint8_t*)0x7fff001fefde = t399;
    *(uint8_t*)0x7fff001fefdd = t400;
    *(uint8_t*)0x7fff001fefdc = t401;
    *(uint8_t*)0x7fff001fefdb = t402;
    *(uint8_t*)0x7fff001fefda = t403;
    *(uint8_t*)0x7fff001fefd9 = t404;
    *(uint64_t*)0x7fff001fefd8 = v8179;

    // 0x1403a3fc6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x1403a3fcb;

    // 0x1403a3fd3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x1403a3fd7;

    // 0x1618: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
