# Devirtualized pseudocode — chain driver_14042fb0c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042fb0c` |
| seed | `0x52579876ca7abe09` |
| insns_emulated | `2001` |
| expected_insns | `942` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1832 |
| raw mem_writes | 1607 |
| stmts after lifting | 3439 |
| constant-only writes before fold | 2201 |
| constant-only writes after fold  | 2201 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 1533 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3747 >> 0x23)
    t2 = (v3800 & v3771)
    t3 = (v4630 ^ v4628)
    t4 = (v4632 * v4628)
    t5 = (v4643 >> 0x3c)
    t6 = (v4652 >> 0x20)
    t7 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
    t8 = (v4670 ^ v4668)
    t9 = (v4674 * v4668)
   t10 = (v4685 >> 0x3c)
   t11 = (v4694 >> 0x20)
   t12 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t13 = (v4661 ^ v4639)
   t14 = (v4710 * v4628)
   t15 = (v4703 ^ v4681)
   t16 = (v4721 * v4668)
   t17 = (v4717 ^ v4728)
   t18 = (v4739 ^ v4732)
   t19 = (v4750 ^ v4748)
   t20 = (v4752 * v4748)
   t21 = (v4763 >> 0x3c)
   t22 = (v4772 >> 0x20)
   t23 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t24 = (v4781 ^ v4759)
   t25 = (v4788 * v4748)
   t26 = (v4795 ^ v4728)
   t27 = (v4806 ^ v4799)
   t28 = (v4808 | v4741)
   t29 = concat(0x0, ((v4873 == 1) ? 0x1 : 0x0))
   t30 = (v4892 ^ v4877)
   t31 = (v4894 * v4877)
   t32 = (v4905 >> 0x3c)
   t33 = (v4914 >> 0x20)
   t34 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t35 = (v4923 ^ v4901)
   t36 = (v4937 * v4877)
   t37 = (v4944 ^ v4728)
   t38 = concat(0x0, ((v4970 == 1) ? 0x1 : 0x0))
   t39 = (v4978 ^ v4976)
   t40 = (v4980 * v4976)
   t41 = (v4991 >> 0x3c)
   t42 = (v5000 >> 0x20)
   t43 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t44 = (v5009 ^ v4987)
   t45 = (v5038 * v4976)
   t46 = (v5045 ^ v4728)
   t47 = (v5049 - v4622)
   t48 = (v5136 + v5077)
   t49 = -(v5717)
   t50 = (v5673 - v5739)
   t51 = (v5446 - v5717)
   t52 = (v5444 - v5879)
   t53 = (v5886 + v5894)
   t54 = (v5879 + v5906)
   t55 = (v5918 - v5910)
   t56 = (v5920 + v5894)
   t57 = (v5962 - v5910)
   t58 = (v6004 + v5996)
   t59 = (v6030 + v6022)
   t60 = zext<?>(v6085)
   t61 = zext<?>(v6095)
   t62 = zext<?>(v6146)
   t63 = zext<?>(v6149)
   t64 = zext<?>(v6157)
   t65 = (v6181 >> 0x19)
   t66 = zext<?>(v6190)
   t67 = zext<?>(v6193)
   t68 = zext<?>(v6201)
   t69 = zext<?>(v6204)
   t70 = concat(0x0, (((~(v6238) & ~(v6242)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v6273)
   t72 = zext<?>(v6289)
   t73 = zext<?>(v6298)
   t74 = (v6290 << 0x19)
   t75 = (v6083 >> 0x32)
   t76 = zext<?>(v6336)
   t77 = concat(0x0, (((~(v6408) & ~(v6412)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v6470)
   t79 = zext<?>(v6479)
   t80 = concat(0x0, ((v6500 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6504)
   t82 = zext<?>(v6512)
   t83 = zext<?>(v6520)
   t84 = zext<?>(v6529)
   t85 = zext<?>(v6546)
   t86 = (v6555 & v6313)
   t87 = (v6547 << 0x32)
   t88 = (v6557 - v6575)
   t89 = (v6583 + v6564)
   t90 = (v6599 - v6573)
   t91 = (v7127 - v7096)
   t92 = (v7129 - v7123)
   t93 = (v7147 + v7145)
   t94 = (v7207 - v7200)
   t95 = (v7209 + v7217)
   t96 = (v7200 + v7229)
   t97 = -(v7233)
   t98 = (v7243 + v7217)
   t99 = (v7283 - v7233)
  t100 = (v7311 + v7309)
  t101 = (v7341 + v7333)
  t102 = (v10747 - v10821)
  t103 = (v10877 - v10895)
  t104 = (v10980 - v10982)
  t105 = (v11032 - v11024)
  t106 = (v10984 - v11024)
  t107 = (v11024 + v11030)
  t108 = (v11052 + v11060)
  t109 = (v11044 - v11060)
  t110 = -(v11380)
  t111 = (v11548 + v11570)
  t112 = -(v11570)
  t113 = concat(extract<63:8>(v11885), 0x1)
  t114 = (v11999 * v12001)
  t115 = (v12635 * v12633)
  t116 = (v12641 >> 0x20)
  t117 = (v12650 >> 0x3c)
  t118 = (v12643 >> (zext<64>(extract<7:0>(v12652)) & 0x3f))
  t119 = (v12659 ^ v12637)
  t120 = (v12668 * v12633)
  t121 = (v12675 ^ v12629)
  t122 = (v12700 * v12679)
  t123 = -(v12702)
  t124 = (v12718 * v12679)
  t125 = (v12724 ^ v12629)
  t126 = (v12726 ^ v12720)
  t127 = (v12740 * v12679)
  t128 = (v12746 - v12742)
  t129 = (v12812 * v12810)
  t130 = (v12818 >> 0x20)
  t131 = (v12827 >> 0x3c)
  t132 = (v12820 >> (zext<64>(extract<7:0>(v12829)) & 0x3f))
  t133 = (v12836 ^ v12814)
  t134 = (v12843 * v12810)
  t135 = (v12850 ^ v12808)
  t136 = (v12861 * v12854)
  t137 = (v12867 ^ v12863)
  t138 = (v12876 * v12854)
  t139 = (v12882 ^ v12878)
  t140 = (v12891 * v12854)
  t141 = (v12897 ^ v12893)
  t142 = (v12916 * v12806)
  t143 = extract<127:64>((zext<?>(v12916) * zext<?>(v12806)))
  t144 = extract<63:0>(bvudiv(concat(v12919, v12918), 0x0))
  t145 = extract<63:0>(bvurem(concat(v12919, v12918), 0x0))
  t146 = extract<63:56>(v2048)
  t147 = extract<55:48>(v2048)
  t148 = extract<47:40>(v2048)
  t149 = extract<39:32>(v2048)
  t150 = extract<31:24>(v2048)
  t151 = extract<23:16>(v2048)
  t152 = extract<15:8>(v2048)
  t153 = extract<63:56>(v2050)
  t154 = extract<55:48>(v2050)
  t155 = extract<47:40>(v2050)
  t156 = extract<39:32>(v2050)
  t157 = extract<31:24>(v2050)
  t158 = extract<23:16>(v2050)
  t159 = extract<15:8>(v2050)
  t160 = extract<63:56>(v2054)
  t161 = extract<55:48>(v2054)
  t162 = extract<47:40>(v2054)
  t163 = extract<39:32>(v2054)
  t164 = extract<31:24>(v2054)
  t165 = extract<23:16>(v2054)
  t166 = extract<15:8>(v2054)
  t167 = extract<63:56>(v2058)
  t168 = extract<55:48>(v2058)
  t169 = extract<47:40>(v2058)
  t170 = extract<39:32>(v2058)
  t171 = extract<31:24>(v2058)
  t172 = extract<23:16>(v2058)
  t173 = extract<15:8>(v2058)
  t174 = extract<63:56>(v2056)
  t175 = extract<55:48>(v2056)
  t176 = extract<47:40>(v2056)
  t177 = extract<39:32>(v2056)
  t178 = extract<31:24>(v2056)
  t179 = extract<23:16>(v2056)
  t180 = extract<15:8>(v2056)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2053)
  t189 = extract<55:48>(v2053)
  t190 = extract<47:40>(v2053)
  t191 = extract<39:32>(v2053)
  t192 = extract<31:24>(v2053)
  t193 = extract<23:16>(v2053)
  t194 = extract<15:8>(v2053)
  t195 = extract<63:56>(v2055)
  t196 = extract<55:48>(v2055)
  t197 = extract<47:40>(v2055)
  t198 = extract<39:32>(v2055)
  t199 = extract<31:24>(v2055)
  t200 = extract<23:16>(v2055)
  t201 = extract<15:8>(v2055)
  t202 = extract<63:56>(v2057)
  t203 = extract<55:48>(v2057)
  t204 = extract<47:40>(v2057)
  t205 = extract<39:32>(v2057)
  t206 = extract<31:24>(v2057)
  t207 = extract<23:16>(v2057)
  t208 = extract<15:8>(v2057)
  t209 = extract<63:56>(v2403)
  t210 = extract<55:48>(v2403)
  t211 = extract<47:40>(v2403)
  t212 = extract<39:32>(v2403)
  t213 = extract<31:24>(v2403)
  t214 = extract<23:16>(v2403)
  t215 = extract<15:8>(v2403)
  t216 = extract<63:56>(v2059)
  t217 = extract<55:48>(v2059)
  t218 = extract<47:40>(v2059)
  t219 = extract<39:32>(v2059)
  t220 = extract<31:24>(v2059)
  t221 = extract<23:16>(v2059)
  t222 = extract<15:8>(v2059)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v3745)
  t231 = extract<55:48>(v3745)
  t232 = extract<47:40>(v3745)
  t233 = extract<39:32>(v3745)
  t234 = extract<31:24>(v3745)
  t235 = extract<23:16>(v3745)
  t236 = extract<15:8>(v3745)
  t237 = extract<63:56>(v4672)
  t238 = extract<55:48>(v4672)
  t239 = extract<47:40>(v4672)
  t240 = extract<39:32>(v4672)
  t241 = extract<31:24>(v4672)
  t242 = extract<23:16>(v4672)
  t243 = extract<15:8>(v4672)
  t244 = (v4948 - v4955)
  t245 = extract<63:56>(v5448)
  t246 = extract<55:48>(v5448)
  t247 = extract<47:40>(v5448)
  t248 = extract<39:32>(v5448)
  t249 = extract<31:24>(v5448)
  t250 = extract<23:16>(v5448)
  t251 = extract<15:8>(v5448)
  t252 = extract<63:56>(v5461)
  t253 = extract<55:48>(v5461)
  t254 = extract<47:40>(v5461)
  t255 = extract<39:32>(v5461)
  t256 = extract<31:24>(v5461)
  t257 = extract<23:16>(v5461)
  t258 = extract<15:8>(v5461)
  t259 = extract<63:56>(v6064)
  t260 = extract<55:48>(v6064)
  t261 = extract<47:40>(v6064)
  t262 = extract<39:32>(v6064)
  t263 = extract<31:24>(v6064)
  t264 = extract<23:16>(v6064)
  t265 = extract<15:8>(v6064)
  t266 = extract<31:0>(v6083)
  t267 = extract<63:56>(v6110)
  t268 = extract<55:48>(v6110)
  t269 = extract<47:40>(v6110)
  t270 = extract<39:32>(v6110)
  t271 = extract<31:24>(v6110)
  t272 = extract<23:16>(v6110)
  t273 = extract<15:8>(v6110)
  t274 = extract<63:56>(v6129)
  t275 = extract<55:48>(v6129)
  t276 = extract<47:40>(v6129)
  t277 = extract<39:32>(v6129)
  t278 = extract<31:24>(v6129)
  t279 = extract<23:16>(v6129)
  t280 = extract<15:8>(v6129)
  t281 = (v6146 & 0x1ffffff)
  t282 = (v6095 & 0x1ffffff)
  t283 = extract<31:0>(v6183)
  t284 = (v6190 & 0x1ffffff)
  t285 = -(v6157)
  t286 = (v6201 & 0x1ffffff)
  t287 = -(extract<31:0>(v6244))
  t288 = (0x1ffffff & v6289)
  t289 = extract<31:0>(v6320)
  t290 = (v6298 - v6273)
  t291 = extract<63:56>(v5869)
  t292 = extract<55:48>(v5869)
  t293 = extract<47:40>(v5869)
  t294 = extract<39:32>(v5869)
  t295 = extract<31:24>(v5869)
  t296 = extract<23:16>(v5869)
  t297 = extract<15:8>(v5869)
  t298 = extract<63:56>(v6457)
  t299 = extract<55:48>(v6457)
  t300 = extract<47:40>(v6457)
  t301 = extract<39:32>(v6457)
  t302 = extract<31:24>(v6457)
  t303 = extract<23:16>(v6457)
  t304 = extract<15:8>(v6457)
  t305 = (v6204 + extract<31:0>(v6244))
  t306 = -(v6470)
  t307 = (v6479 & 0x1ffffff)
  t308 = (extract<31:0>(v6502) & extract<31:0>(v6244))
  t309 = (v6504 | extract<31:0>(v6455))
  t310 = (v6512 + v6336)
  t311 = (v6529 - v6520)
  t312 = extract<63:56>(v6840)
  t313 = extract<55:48>(v6840)
  t314 = extract<47:40>(v6840)
  t315 = extract<39:32>(v6840)
  t316 = extract<31:24>(v6840)
  t317 = extract<23:16>(v6840)
  t318 = extract<15:8>(v6840)
  t319 = extract<63:56>(v6951)
  t320 = extract<55:48>(v6951)
  t321 = extract<47:40>(v6951)
  t322 = extract<39:32>(v6951)
  t323 = extract<31:24>(v6951)
  t324 = extract<23:16>(v6951)
  t325 = extract<15:8>(v6951)
  t326 = extract<63:56>(v7351)
  t327 = extract<55:48>(v7351)
  t328 = extract<47:40>(v7351)
  t329 = extract<39:32>(v7351)
  t330 = extract<31:24>(v7351)
  t331 = extract<23:16>(v7351)
  t332 = extract<15:8>(v7351)
  t333 = extract<63:56>(v7548)
  t334 = extract<55:48>(v7548)
  t335 = extract<47:40>(v7548)
  t336 = extract<39:32>(v7548)
  t337 = extract<31:24>(v7548)
  t338 = extract<23:16>(v7548)
  t339 = extract<15:8>(v7548)
  t340 = extract<63:56>(v8348)
  t341 = extract<55:48>(v8348)
  t342 = extract<47:40>(v8348)
  t343 = extract<39:32>(v8348)
  t344 = extract<31:24>(v8348)
  t345 = extract<23:16>(v8348)
  t346 = extract<15:8>(v8348)
  t347 = extract<63:56>(v8361)
  t348 = extract<55:48>(v8361)
  t349 = extract<47:40>(v8361)
  t350 = extract<39:32>(v8361)
  t351 = extract<31:24>(v8361)
  t352 = extract<23:16>(v8361)
  t353 = extract<15:8>(v8361)
  t354 = extract<63:56>(v8374)
  t355 = extract<55:48>(v8374)
  t356 = extract<47:40>(v8374)
  t357 = extract<39:32>(v8374)
  t358 = extract<31:24>(v8374)
  t359 = extract<23:16>(v8374)
  t360 = extract<15:8>(v8374)
  t361 = extract<63:56>(v8400)
  t362 = extract<55:48>(v8400)
  t363 = extract<47:40>(v8400)
  t364 = extract<39:32>(v8400)
  t365 = extract<31:24>(v8400)
  t366 = extract<23:16>(v8400)
  t367 = extract<15:8>(v8400)
  t368 = extract<63:56>(v11084)
  t369 = extract<55:48>(v11084)
  t370 = extract<47:40>(v11084)
  t371 = extract<39:32>(v11084)
  t372 = extract<31:24>(v11084)
  t373 = extract<23:16>(v11084)
  t374 = extract<15:8>(v11084)
  t375 = extract<63:56>(v11133)
  t376 = extract<55:48>(v11133)
  t377 = extract<47:40>(v11133)
  t378 = extract<39:32>(v11133)
  t379 = extract<31:24>(v11133)
  t380 = extract<23:16>(v11133)
  t381 = extract<15:8>(v11133)
  t382 = extract<63:56>(v11359)
  t383 = extract<55:48>(v11359)
  t384 = extract<47:40>(v11359)
  t385 = extract<39:32>(v11359)
  t386 = extract<31:24>(v11359)
  t387 = extract<23:16>(v11359)
  t388 = extract<15:8>(v11359)
  t389 = extract<63:56>(v11872)
  t390 = extract<55:48>(v11872)
  t391 = extract<47:40>(v11872)
  t392 = extract<39:32>(v11872)
  t393 = extract<31:24>(v11872)
  t394 = extract<23:16>(v11872)
  t395 = extract<15:8>(v11872)
  t396 = extract<63:56>(v11885)
  t397 = extract<55:48>(v11885)
  t398 = extract<47:40>(v11885)
  t399 = extract<39:32>(v11885)
  t400 = extract<31:24>(v11885)
  t401 = extract<23:16>(v11885)
  t402 = extract<15:8>(v11885)
  t403 = extract<63:56>(v11594)
  t404 = extract<55:48>(v11594)
  t405 = extract<47:40>(v11594)
  t406 = extract<39:32>(v11594)
  t407 = extract<31:24>(v11594)
  t408 = extract<23:16>(v11594)
  t409 = extract<15:8>(v11594)
  t410 = extract<63:56>(v12507)
  t411 = extract<55:48>(v12507)
  t412 = extract<47:40>(v12507)
  t413 = extract<39:32>(v12507)
  t414 = extract<31:24>(v12507)
  t415 = extract<23:16>(v12507)
  t416 = extract<15:8>(v12507)
  t417 = extract<63:56>(v12515)
  t418 = extract<55:48>(v12515)
  t419 = extract<47:40>(v12515)
  t420 = extract<39:32>(v12515)
  t421 = extract<31:24>(v12515)
  t422 = extract<23:16>(v12515)
  t423 = extract<15:8>(v12515)
  t424 = extract<63:56>(v12547)
  t425 = extract<55:48>(v12547)
  t426 = extract<47:40>(v12547)
  t427 = extract<39:32>(v12547)
  t428 = extract<31:24>(v12547)
  t429 = extract<23:16>(v12547)
  t430 = extract<15:8>(v12547)
  t431 = extract<63:56>(v12629)
  t432 = extract<55:48>(v12629)
  t433 = extract<47:40>(v12629)
  t434 = extract<39:32>(v12629)
  t435 = extract<31:24>(v12629)
  t436 = extract<23:16>(v12629)
  t437 = extract<15:8>(v12629)
  t438 = extract<63:56>(v12679)
  t439 = extract<55:48>(v12679)
  t440 = extract<47:40>(v12679)
  t441 = extract<39:32>(v12679)
  t442 = extract<31:24>(v12679)
  t443 = extract<23:16>(v12679)
  t444 = extract<15:8>(v12679)
  t445 = (v12884 & v12869)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141322b94: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141569d02: mov rbp, rsp
    rbp = v2770;

    // 0x141569d10: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141569d18: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141569d20: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141569d80: mov r8, rdi
    r8 = v2890;

    // 0x141569d93: imul rdx, rcx
    rdx = v2910;

    // 0x141569da1: mov rsi, r9
    rsi = v2805;

    // 0x141569da4: xor r9, r8
    r9 = v2922;

    // 0x141569dab: mov rcx, r9
    rcx = v2933;

    // 0x141569db2: mov r11, r9
    r11 = v2933;

    // 0x141569dbc: mov rax, rbx
    rax = v2811;

    // 0x141569dc2: mov rbx, r10
    rbx = v2803;

    // 0x141569ddd: mov r9, rsi
    r9 = v2924;

    // 0x141569de0: xor r9, r8
    r9 = v3004;

    // 0x141569de7: mov rcx, r9
    rcx = v3015;

    // 0x141569dee: mov rdx, r9
    rdx = v3015;

    // 0x141569e0c: mov r9, rsi
    r9 = v2924;

    // 0x141569e0f: mov r15, rsi
    r15 = v2924;

    // 0x141569e16: xor r9, r8
    r9 = v3062;

    // 0x141569e1d: mov rcx, r9
    rcx = v3086;

    // 0x141569e24: mov r10, r9
    r10 = v3086;

    // 0x141569e7a: mov rsi, rbx
    rsi = v2972;

    // 0x141569e86: or r14, rcx
    r14 = v3117;

    // 0x141569e96: mov r14, r15
    r14 = v3066;

    // 0x141569e99: xor r14, r10
    r14 = v3211;

    // 0x141569ea0: mov rcx, r14
    rcx = v3222;

    // 0x141569ea7: mov r15, r14
    r15 = v3222;

    // 0x141569ed2: imul r9, rcx
    r9 = v3174;

    // 0x141569ed6: mov rbx, rcx
    rbx = v3283;

    // 0x141569f04: sub r8, r10
    r8 = v3342;

    // 0x141569f0a: mov rcx, rax
    rcx = v3133;

    // 0x141569f13: add rcx, r10
    rcx = v3380;

    // 0x141569f16: mov r14, qword ptr [rbp - 0x28]
    r14 = v2673;

    // 0x141569f1a: mov rdi, qword ptr [r14 + 0xa8]
    rdi = v2315;

    // 0x141569f21: mov rax, qword ptr [rbp - 0x10]
    rax = v2835;

    // 0x141569f29: add rcx, r8
    rcx = v3388;

    // 0x141569f50: imul rcx, rbx
    rcx = v3452;

    // 0x141569f89: sub r10, rdx
    r10 = v3506;

    // 0x141569f9d: mov rbx, rax
    rbx = v3400;

    // 0x141569fc2: sub r10, rdx
    r10 = v3566;

    // 0x141569fc5: sub r10, r8
    r10 = v3574;

    // 0x141569fdb: add rsi, rdx
    rsi = v3608;

    // 0x141569fde: add rsi, r8
    rsi = v3616;

    // 0x141569fe5: mov rdi, rax
    rdi = v3555;

    // 0x141569fec: add rsi, r9
    rsi = v3624;

    // 0x141569ffd: mov r15, r13
    r15 = v2807;

    // 0x14156a024: add rcx, rax
    rcx = v3672;

    // 0x14156a044: mov rdx, qword ptr [r14 + 0x150]
    rdx = v2403;

    // 0x14156a04b: mov rax, rdx
    rax = v3745;

    // 0x14156a04e: shr rax, 0x23
    rax = t1;

    // 0x14156a052: mov r14, qword ptr [rbp - 0x60]
    r14 = v2924;

    // 0x14156a05a: mov r9, r14
    r9 = v3756;

    // 0x14156a061: mov rsi, rdx
    rsi = v3745;

    // 0x14156a06f: add r9, rax
    r9 = v3758;

    // 0x14156a080: mov rdx, r14
    rdx = v3756;

    // 0x14156a086: and rax, rsi
    rax = t2;

    // 0x14156a08c: mov r10, r9
    r10 = v3788;

    // 0x14156a097: add r9, rax
    r9 = v3818;

    // 0x14156a0af: mov rdx, rax
    rdx = v3872;

    // 0x14156a0b2: sub rax, rbx
    rax = v3872;

    // 0x14156a0b9: mov rsi, r9
    rsi = v3839;

    // 0x14156a0cd: mov rbx, r9
    rbx = v3839;

    // 0x14156a115: add rcx, r8
    rcx = v4027;

    // 0x14156a118: mov rax, rsi
    rax = v4009;

    // 0x14156a138: mov r9, rax
    r9 = v4065;

    // 0x14156a145: mov r8, r14
    r8 = v3756;

    // 0x14156a148: xor r8, rax
    r8 = v4075;

    // 0x14156a14f: mov rcx, r8
    rcx = v4086;

    // 0x14156a156: mov rsi, r8
    rsi = v4086;

    // 0x14156a164: add r9, rdx
    r9 = v4073;

    // 0x14156a17f: mov r8, r14
    r8 = v3756;

    // 0x14156a182: xor r8, rax
    r8 = v4149;

    // 0x14156a189: mov rcx, r8
    rcx = v4160;

    // 0x14156a190: mov rdx, r8
    rdx = v4160;

    // 0x14156a1b5: mov r9, r14
    r9 = v3756;

    // 0x14156a1b8: xor r9, r8
    r9 = v4218;

    // 0x14156a1bf: mov rcx, r9
    rcx = v4229;

    // 0x14156a1c6: mov rax, r9
    rax = v4229;

    // 0x14156a1f1: mov r8, r14
    r8 = v3756;

    // 0x14156a1f4: xor r8, rdx
    r8 = v4285;

    // 0x14156a1fb: mov rcx, r8
    rcx = v4296;

    // 0x14156a202: mov r10, r8
    r10 = v4296;

    // 0x14156a230: imul r8, qword ptr [rbp - 0x38]
    r8 = v4354;

    // 0x14156a260: mov r10, r14
    r10 = v3756;

    // 0x14156a263: xor r10, r9
    r10 = v4409;

    // 0x14156a26a: mov rcx, r10
    rcx = v4420;

    // 0x14156a271: mov r11, r10
    r11 = v4420;

    // 0x14156a2a9: mov r10, r14
    r10 = v3756;

    // 0x14156a2ac: xor r10, r9
    r10 = v4495;

    // 0x14156a2b3: mov rcx, r10
    rcx = v4506;

    // 0x14156a2ba: mov r11, r10
    r11 = v4506;

    // 0x14156a2db: add rdx, r8
    rdx = v4362;

    // 0x14156a2de: mov rax, r11
    rax = v4564;

    // 0x14156a2f5: add rcx, rdx
    rcx = v4582;

    // 0x14156a2f8: mov r11, rcx
    r11 = v4614;

    // 0x14156a2fb: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x14156a2ff: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x14156a310: mov r8, rax
    r8 = v4626;

    // 0x14156a313: xor r8, rdi
    r8 = t3;

    // 0x14156a316: imul r8, rdi
    r8 = t4;

    // 0x14156a31a: mov rcx, r8
    rcx = v4639;

    // 0x14156a31d: shr rcx, 0x3c
    rcx = t5;

    // 0x14156a321: mov rdx, r8
    rdx = v4639;

    // 0x14156a324: shr rdx, 0x20
    rdx = t6;

    // 0x14156a328: shr rdx, cl
    rdx = t7;

    // 0x14156a335: mov r10, rax
    r10 = v4626;

    // 0x14156a338: mov rsi, rax
    rsi = v4626;

    // 0x14156a33b: xor r10, r9
    r10 = t8;

    // 0x14156a33e: imul r10, r9
    r10 = t9;

    // 0x14156a342: mov rcx, r10
    rcx = v4681;

    // 0x14156a345: shr rcx, 0x3c
    rcx = t10;

    // 0x14156a349: mov rax, r10
    rax = v4681;

    // 0x14156a34c: shr rax, 0x20
    rax = t11;

    // 0x14156a350: shr rax, cl
    rax = t12;

    // 0x14156a353: xor rdx, r8
    rdx = t13;

    // 0x14156a356: imul rdx, rdi
    rdx = t14;

    // 0x14156a35a: xor rax, r10
    rax = t15;

    // 0x14156a35d: imul rax, r9
    rax = t16;

    // 0x14156a361: xor rdx, rax
    rdx = t17;

    // 0x14156a36e: xor rdi, rdx
    rdi = t18;

    // 0x14156a37b: mov r8, rsi
    r8 = v4672;

    // 0x14156a37e: xor r8, rdx
    r8 = t19;

    // 0x14156a381: imul r8, rdx
    r8 = t20;

    // 0x14156a385: mov rcx, r8
    rcx = v4759;

    // 0x14156a388: shr rcx, 0x3c
    rcx = t21;

    // 0x14156a38c: mov r9, r8
    r9 = v4759;

    // 0x14156a38f: shr r9, 0x20
    r9 = t22;

    // 0x14156a393: shr r9, cl
    r9 = t23;

    // 0x14156a396: xor r9, r8
    r9 = t24;

    // 0x14156a399: imul r9, rdx
    r9 = t25;

    // 0x14156a39d: xor r9, rax
    r9 = t26;

    // 0x14156a3aa: xor rcx, r9
    rcx = t27;

    // 0x14156a3ad: mov r10, qword ptr [rbp - 0x10]
    r10 = v2835;

    // 0x14156a3b4: mov r12, r13
    r12 = v2807;

    // 0x14156a3d6: mov r15, r8
    r15 = v4862;

    // 0x14156a3d9: or rcx, rdi
    rcx = t28;

    // 0x14156a3dc: sete bl
    rbx = t29;

    // 0x14156a3e9: mov r9, rsi
    r9 = v4672;

    // 0x14156a3f3: mov rdi, rsi
    rdi = v4672;

    // 0x14156a3f6: xor rdi, rdx
    rdi = t30;

    // 0x14156a3f9: imul rdi, rdx
    rdi = t31;

    // 0x14156a3fd: mov rcx, rdi
    rcx = v4901;

    // 0x14156a400: shr rcx, 0x3c
    rcx = t32;

    // 0x14156a404: mov r8, rdi
    r8 = v4901;

    // 0x14156a407: shr r8, 0x20
    r8 = t33;

    // 0x14156a40b: shr r8, cl
    r8 = t34;

    // 0x14156a411: xor r8, rdi
    r8 = t35;

    // 0x14156a414: imul r8, rdx
    r8 = t36;

    // 0x14156a418: xor r8, rax
    r8 = t37;

    // 0x14156a42a: sete dl
    rdx = t38;

    // 0x14156a42d: mov r8, rdx
    r8 = v4972;

    // 0x14156a43a: mov rdi, r9
    rdi = v4879;

    // 0x14156a43d: xor rdi, rsi
    rdi = t39;

    // 0x14156a440: imul rdi, rsi
    rdi = t40;

    // 0x14156a444: mov rcx, rdi
    rcx = v4987;

    // 0x14156a447: shr rcx, 0x3c
    rcx = t41;

    // 0x14156a44b: mov rdx, rdi
    rdx = v4987;

    // 0x14156a44e: shr rdx, 0x20
    rdx = t42;

    // 0x14156a452: shr rdx, cl
    rdx = t43;

    // 0x14156a45b: mov r10, r8
    r10 = v5018;

    // 0x14156a465: xor rdx, rdi
    rdx = t44;

    // 0x14156a468: imul rdx, rsi
    rdx = t45;

    // 0x14156a46c: xor rdx, rax
    rdx = t46;

    // 0x14156a46f: mov r8, r11
    r8 = v4622;

    // 0x14156a476: sub rdx, r11
    rdx = t47;

    // 0x14156a479: sub rdx, r15
    rdx = v5069;

    // 0x14156a48a: mov rdi, r14
    rdi = v3756;

    // 0x14156a48d: xor rdi, rax
    rdi = v5096;

    // 0x14156a494: mov rcx, rdi
    rcx = v5107;

    // 0x14156a49b: mov rsi, rdi
    rsi = v5107;

    // 0x14156a4af: add r13, rdx
    r13 = t48;

    // 0x14156a4c3: mov rdi, r14
    rdi = v3756;

    // 0x14156a4c6: xor rdi, rax
    rdi = v5157;

    // 0x14156a4cd: mov rcx, rdi
    rcx = v5168;

    // 0x14156a4d4: mov rdx, rdi
    rdx = v5168;

    // 0x14156a4ff: mov rdi, r14
    rdi = v3756;

    // 0x14156a502: xor rdi, rsi
    rdi = v5224;

    // 0x14156a509: mov rcx, rdi
    rcx = v5235;

    // 0x14156a510: mov r9, rdi
    r9 = v5235;

    // 0x14156a538: mov r10, qword ptr [rbp - 8]
    r10 = v3555;

    // 0x14156a543: add r11, r8
    r11 = v5056;

    // 0x14156a56e: mov rsi, r14
    rsi = v3756;

    // 0x14156a571: xor rsi, rax
    rsi = v5352;

    // 0x14156a578: mov rcx, rsi
    rcx = v5363;

    // 0x14156a57f: mov r9, rsi
    r9 = v5363;

    // 0x14156a5a3: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x14156a5a7: mov r10, qword ptr [rax]
    r10 = v2710;

    // 0x14156a5b1: mov r15, qword ptr [rax + 8]
    r15 = v2048;

    // 0x14156a5b5: mov r8, qword ptr [rax + 0x30]
    r8 = v2050;

    // 0x14156a5b9: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x14156a5bd: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14156a5c8: mov rax, qword ptr [rax + 0x100]
    rax = v2055;

    // 0x14156a5dd: mov r9, qword ptr [rbp - 0x20]
    r9 = v2974;

    // 0x14156a5ef: mov r9, qword ptr [rbp - 0x18]
    r9 = v3406;

    // 0x14156a616: xor r14, r9
    r14 = v5521;

    // 0x14156a61d: mov rcx, r14
    rcx = v5530;

    // 0x14156a624: mov rax, r14
    rax = v5530;

    // 0x14156a62b: shr rax, cl
    rax = v5545;

    // 0x14156a643: sub rax, qword ptr [rbp - 0x50]
    rax = v5588;

    // 0x14156a647: sub rax, r13
    rax = v5596;

    // 0x14156a64a: sub rax, rdi
    rax = v5604;

    // 0x14156a65d: add r11, rdi
    r11 = v5630;

    // 0x14156a660: mov r14, qword ptr [rbp - 0x18]
    r14 = v5503;

    // 0x14156a668: add r11, rcx
    r11 = v5638;

    // 0x14156a672: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2924;

    // 0x14156a676: sub r15, rdi
    r15 = v5442;

    // 0x14156a679: mov r13, qword ptr [rbp - 0x80]
    r13 = v2807;

    // 0x14156a686: mov rax, r12
    rax = v5478;

    // 0x14156a68c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3283;

    // 0x14156a690: mov rcx, rbx
    rcx = v5709;

    // 0x14156a693: imul rcx, r15
    rcx = v5673;

    // 0x14156a697: add rdi, rcx
    rdi = v5713;

    // 0x14156a69a: sub rax, rdi
    rax = t49;

    // 0x14156a69d: mov r9, qword ptr [rbp - 0x30]
    r9 = v4368;

    // 0x14156a6a5: add rcx, rax
    rcx = v5713;

    // 0x14156a6a8: sub r15, rcx
    r15 = t50;

    // 0x14156a6ab: sub rsi, rdi
    rsi = t51;

    // 0x14156a6ae: lea rcx, [rdi + rax]
    rcx = v5717;

    // 0x14156a6b2: sub rsi, rax
    rsi = v5755;

    // 0x14156a6b5: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5018;

    // 0x14156a6bc: or rdi, qword ptr [rbp - 0x40]
    rdi = v4849;

    // 0x14156a6c7: or rdi, qword ptr [rbp - 0x68]
    rdi = v4535;

    // 0x14156a6cb: mov rax, rdi
    rax = v5793;

    // 0x14156a6ce: mov r11, rdi
    r11 = v5793;

    // 0x14156a6d9: add rcx, rax
    rcx = v5763;

    // 0x14156a6dc: sub rsi, rax
    rsi = v5765;

    // 0x14156a6df: sub r15, rax
    r15 = v5747;

    // 0x14156a6e2: mov r10, qword ptr [rbp - 0x78]
    r10 = v5326;

    // 0x14156a6ea: add rcx, rsi
    rcx = v5819;

    // 0x14156a6ed: sub r15, rsi
    r15 = v5835;

    // 0x14156a6f4: add r15, rcx
    r15 = v5849;

    // 0x14156a704: sub r8, rax
    r8 = t52;

    // 0x14156a711: add r8, rdx
    r8 = t53;

    // 0x14156a714: mov rdi, rbx
    rdi = v5709;

    // 0x14156a717: imul rdi, r8
    rdi = v5896;

    // 0x14156a71b: add rax, rdi
    rax = t54;

    // 0x14156a71e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3745;

    // 0x14156a725: sub rcx, rax
    rcx = t55;

    // 0x14156a728: add rcx, rdx
    rcx = t56;

    // 0x14156a72f: sub r8, rcx
    r8 = v5896;

    // 0x14156a74a: sub rdx, rax
    rdx = t57;

    // 0x14156a74d: sub rdx, rcx
    rdx = v5980;

    // 0x14156a750: sub rdx, r8
    rdx = v5988;

    // 0x14156a75d: add rdi, rdx
    rdi = t58;

    // 0x14156a760: add rcx, rax
    rcx = v5910;

    // 0x14156a763: add rcx, r8
    rcx = v6014;

    // 0x14156a770: add rdx, rcx
    rdx = t59;

    // 0x14156a773: mov rax, r14
    rax = v5646;

    // 0x14156a776: or rax, r10
    rax = v5843;

    // 0x14156a781: add rdx, rdi
    rdx = v6032;

    // 0x14156a78b: mov r13, qword ptr [rbp - 0x70]
    r13 = v5461;

    // 0x14156a78f: mov eax, r13d
    rax = t60;

    // 0x14156a792: or eax, r12d
    rax = t60;

    // 0x14156a795: lea r10d, [r12 + r13]
    r10 = t61;

    // 0x14156a799: mov ecx, r10d
    rcx = t61;

    // 0x14156a79f: mov rax, qword ptr [rbp - 8]
    rax = v5448;

    // 0x14156a7a3: sub rax, qword ptr [rbp - 0x10]
    rax = v6108;

    // 0x14156a7ab: imul rbx, rax
    rbx = v6110;

    // 0x14156a7bb: mov ebx, r13d
    rbx = t62;

    // 0x14156a7be: and ebx, edi
    rbx = t63;

    // 0x14156a7c0: and ecx, edi
    rcx = t64;

    // 0x14156a7c5: mov r14, r12
    r14 = v5478;

    // 0x14156a7cc: mov rsi, r13
    rsi = v6083;

    // 0x14156a7cf: shr rsi, 0x19
    rsi = t65;

    // 0x14156a7d3: mov r9d, esi
    r9 = t66;

    // 0x14156a7d6: and r9d, edi
    r9 = t67;

    // 0x14156a7d9: lea r8d, [r14 + rsi]
    r8 = t68;

    // 0x14156a7dd: or esi, r14d
    rsi = t69;

    // 0x14156a7ed: seta r11b
    r11 = t70;

    // 0x14156a7fb: mov rax, qword ptr [rbp - 0x58]
    rax = v3649;

    // 0x14156a7ff: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4119;

    // 0x14156a80a: add r8d, edx
    r8 = t68;

    // 0x14156a80d: mov ecx, r8d
    rcx = t68;

    // 0x14156a810: and ecx, edi
    rcx = t71;

    // 0x14156a815: sub r8d, r11d
    r8 = t72;

    // 0x14156a818: and edi, r8d
    rdi = t73;

    // 0x14156a81b: shl r8, 0x19
    r8 = t74;

    // 0x14156a81f: or r10, r8
    r10 = v6306;

    // 0x14156a822: shr r13, 0x32
    r13 = t75;

    // 0x14156a82d: or ebx, r13d
    rbx = t76;

    // 0x14156a85d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5652;

    // 0x14156a870: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2673;

    // 0x14156a87b: seta al
    rax = t77;

    // 0x14156a87e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6064;

    // 0x14156a889: add esi, r11d
    rsi = t78;

    // 0x14156a88c: neg esi
    rsi = t79;

    // 0x14156a896: sete cl
    rcx = t80;

    // 0x14156a899: and ecx, r11d
    rcx = t81;

    // 0x14156a89c: or ecx, eax
    rcx = t82;

    // 0x14156a89e: add ecx, ebx
    rcx = t83;

    // 0x14156a8a0: add r12d, r13d
    r12 = t84;

    // 0x14156a8a3: add r12d, r9d
    r12 = t84;

    // 0x14156a8a6: sub r12d, ecx
    r12 = t85;

    // 0x14156a8b3: and rax, r10
    rax = t86;

    // 0x14156a8b6: shl r12, 0x32
    r12 = t87;

    // 0x14156a8ba: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5484;

    // 0x14156a8be: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6129;

    // 0x14156a8c5: add rcx, rdx
    rcx = v6573;

    // 0x14156a8c8: sub rax, rcx
    rax = t88;

    // 0x14156a8cb: add rax, r12
    rax = t89;

    // 0x14156a8ce: mov r13, qword ptr [rbp - 8]
    r13 = v6110;

    // 0x14156a8d2: sub r13, rdx
    r13 = t90;

    // 0x14156a8d5: mov r11, qword ptr [rbp - 0x30]
    r11 = v4368;

    // 0x14156a8dd: add rcx, rax
    rcx = v6575;

    // 0x14156a8e0: sub r13, rax
    r13 = v6601;

    // 0x14156a8e3: mov rax, qword ptr [rbp - 0xc8]
    rax = v5570;

    // 0x14156a908: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4535;

    // 0x14156a910: add rdx, rax
    rdx = v6643;

    // 0x14156a91d: mov r12, qword ptr [rbp - 0x38]
    r12 = v3283;

    // 0x14156a921: mov rsi, r12
    rsi = v6669;

    // 0x14156a924: imul rsi, r9
    rsi = v6667;

    // 0x14156a932: imul r8, r12
    r8 = v6677;

    // 0x14156a94b: sub r8, rax
    r8 = v6679;

    // 0x14156a955: sub r8, r9
    r8 = v6708;

    // 0x14156a96d: mov r14, qword ptr [rbp - 0x40]
    r14 = v4849;

    // 0x14156a971: mov r10, qword ptr [rbp - 0x78]
    r10 = v5326;

    // 0x14156a975: or r14, r10
    r14 = v6752;

    // 0x14156a978: sub r8, rax
    r8 = v6728;

    // 0x14156a98c: sub r8, r11
    r8 = v6761;

    // 0x14156a99c: mov r10, qword ptr [rbp - 0x18]
    r10 = v5503;

    // 0x14156a9a8: or r10, rbx
    r10 = v6653;

    // 0x14156a9ab: mov rbx, r14
    rbx = v6754;

    // 0x14156a9ae: mov r15, qword ptr [rbp - 0x88]
    r15 = v5018;

    // 0x14156a9b5: or rbx, r15
    rbx = v6820;

    // 0x14156a9b8: or rbx, r10
    rbx = v6811;

    // 0x14156a9bf: add r13, rcx
    r13 = v6615;

    // 0x14156a9c9: mov r13, qword ptr [rbp - 0x60]
    r13 = v2924;

    // 0x14156a9cd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4009;

    // 0x14156a9d4: sub rcx, r13
    rcx = v6861;

    // 0x14156a9dc: add rcx, r13
    rcx = v6859;

    // 0x14156a9e6: mov rcx, r14
    rcx = v6754;

    // 0x14156a9e9: or rcx, qword ptr [rbp - 0x30]
    rcx = v4368;

    // 0x14156a9ed: or rcx, r15
    rcx = v6820;

    // 0x14156a9f0: or rcx, r10
    rcx = v6811;

    // 0x14156a9f7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5461;

    // 0x14156a9fb: sub rbx, r13
    rbx = v6928;

    // 0x14156a9fe: mov r10, rcx
    r10 = v6910;

    // 0x14156aa01: or r10, r12
    r10 = v6669;

    // 0x14156aa04: imul r10, rbx
    r10 = v6930;

    // 0x14156aa08: add r10, r13
    r10 = v6947;

    // 0x14156aa15: mov r14, r13
    r14 = v6859;

    // 0x14156aa18: xor r14, rbx
    r14 = v6959;

    // 0x14156aa1f: mov rcx, r14
    rcx = v6970;

    // 0x14156aa26: mov r15, r14
    r15 = v6970;

    // 0x14156aa41: xor r13, r10
    r13 = v7010;

    // 0x14156aa48: mov rcx, r13
    rcx = v7019;

    // 0x14156aa4f: mov r12, r13
    r12 = v7019;

    // 0x14156aa8f: mov r14, qword ptr [rbp - 0x80]
    r14 = v2807;

    // 0x14156aaa6: mov r12, qword ptr [rbp - 0x38]
    r12 = v3283;

    // 0x14156aaaa: imul rbx, r12
    rbx = v7113;

    // 0x14156aaae: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3745;

    // 0x14156aab5: sub r10, rcx
    r10 = t91;

    // 0x14156aab8: sub r10, rbx
    r10 = t92;

    // 0x14156aabb: mov r15, r10
    r15 = v7137;

    // 0x14156aac8: add r10, r15
    r10 = t93;

    // 0x14156aae0: add rcx, r10
    rcx = v7171;

    // 0x14156aaf7: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4672;

    // 0x14156aafe: sub r14, rcx
    r14 = t94;

    // 0x14156ab0b: add r14, r10
    r14 = t95;

    // 0x14156ab0e: mov rbx, r12
    rbx = v7121;

    // 0x14156ab11: imul rbx, r14
    rbx = v7219;

    // 0x14156ab15: add rcx, rbx
    rcx = t96;

    // 0x14156ab18: mov r15, qword ptr [rbp - 0x10]
    r15 = v5484;

    // 0x14156ab1c: sub r15, rcx
    r15 = t97;

    // 0x14156ab1f: add r15, r10
    r15 = t98;

    // 0x14156ab27: sub r14, r15
    r14 = v7219;

    // 0x14156ab32: mov r10, qword ptr [rbp - 0x48]
    r10 = v5962;

    // 0x14156ab36: sub r10, rcx
    r10 = t99;

    // 0x14156ab39: sub r10, r15
    r10 = v7285;

    // 0x14156ab3c: sub r10, r14
    r10 = v7293;

    // 0x14156ab3f: mov rbx, r10
    rbx = v7301;

    // 0x14156ab4c: add r10, rbx
    r10 = t100;

    // 0x14156ab54: add r15, rcx
    r15 = v7233;

    // 0x14156ab57: add r15, r14
    r15 = v7325;

    // 0x14156ab64: add rcx, r15
    rcx = t101;

    // 0x14156ab67: add rcx, r10
    rcx = v7343;

    // 0x14156ab7b: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4535;

    // 0x14156ab8d: add r10, rcx
    r10 = v7378;

    // 0x14156ab90: add r10, rdx
    r10 = v7380;

    // 0x14156ab9a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4189;

    // 0x14156aba1: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4564;

    // 0x14156abc3: mov r10, rdx
    r10 = v7433;

    // 0x14156abd3: add rdx, rcx
    rdx = v7445;

    // 0x14156abe4: add rsi, qword ptr [rbp - 8]
    rsi = v7472;

    // 0x14156abe8: add rsi, r9
    rsi = v7480;

    // 0x14156abeb: add rsi, rax
    rsi = v7488;

    // 0x14156abee: add rsi, r11
    rsi = v7496;

    // 0x14156abf1: add rsi, r8
    rsi = v7504;

    // 0x14156ac05: mov r12, rdi
    r12 = v6431;

    // 0x14156ac0f: pop rbp
    rbp = v2057;

    // 0x141837c5b: mov rbp, rsp
    rbp = v7553;

    // 0x141837c65: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141837c71: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141837c79: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v7453;

    // 0x141837ca9: mov rcx, rdx
    rcx = v7620;

    // 0x141837caf: mov rsi, rcx
    rsi = v7624;

    // 0x141837cc2: imul rdi, r10
    rdi = v7644;

    // 0x141837cfa: mov rdi, rdx
    rdi = v7711;

    // 0x141837d0d: mov rdi, rsi
    rdi = v7731;

    // 0x141837d10: imul rdi, r10
    rdi = v7739;

    // 0x141837d57: imul r9, rax
    r9 = v7805;

    // 0x141837d82: mov r9, r15
    r9 = v7834;

    // 0x141837d85: add r14, rsi
    r14 = v7868;

    // 0x141837da9: imul rdx, r10
    rdx = v7909;

    // 0x141837dd4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v6875;

    // 0x141837de0: add rsi, rdi
    rsi = v7978;

    // 0x141837dea: imul r8, rax
    r8 = v7959;

    // 0x141837df7: mov r11, r9
    r11 = v7880;

    // 0x141837e02: add r15, rsi
    r15 = v8046;

    // 0x141837e2f: imul rdi, r10
    rdi = v8107;

    // 0x141837e57: imul rsi, rax
    rsi = v8157;

    // 0x141837e75: mov r9, rdi
    r9 = v8203;

    // 0x141837e7c: mov r10, qword ptr [rbp - 0x30]
    r10 = v7986;

    // 0x141837e80: mov rdi, r10
    rdi = v8217;

    // 0x141837e91: mov rax, rdi
    rax = v8221;

    // 0x141837e97: mov rsi, rax
    rsi = v8232;

    // 0x141837e9a: mov r11, rdx
    r11 = v8233;

    // 0x141837e9d: add r9, r8
    r9 = v8211;

    // 0x141837eb1: mov r8, r12
    r8 = v7538;

    // 0x141837edb: mov rdi, rax
    rdi = v8299;

    // 0x141837ede: add rdi, rsi
    rdi = v8237;

    // 0x141837eeb: mov rax, qword ptr [r8]
    rax = v6418;

    // 0x141837ef5: mov r11, qword ptr [r8 + 8]
    r11 = v5869;

    // 0x141837ef9: mov rax, qword ptr [r8 + 0x30]
    rax = v6457;

    // 0x141837f01: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x141837f09: mov rax, qword ptr [r8 + 0xe8]
    rax = v6840;

    // 0x141837f14: mov rax, qword ptr [r8 + 0x150]
    rax = v7179;

    // 0x141837f22: mov rax, qword ptr [r8 + 0x170]
    rax = v7351;

    // 0x141837f30: mov rax, qword ptr [r8 + 0x198]
    rax = v7388;

    // 0x141837f48: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7683;

    // 0x141837f7c: mov rsi, rdi
    rsi = v8306;

    // 0x141837f88: mov rcx, rdi
    rcx = v8306;

    // 0x141837fbc: mov rax, rdi
    rax = v8306;

    // 0x141838044: mov rax, qword ptr [rbp - 0x48]
    rax = v7588;

    // 0x141838065: mov r15, qword ptr [rbp - 0x68]
    r15 = v7590;

    // 0x14183806f: mov r13, qword ptr [rbp - 0x18]
    r13 = v7618;

    // 0x141838073: imul rdx, r13
    rdx = v8839;

    // 0x141838097: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8882;

    // 0x1418380b0: mov rsi, r14
    rsi = v8767;

    // 0x1418380b3: xor rsi, rax
    rsi = v8931;

    // 0x1418380ba: mov rcx, rsi
    rcx = v8942;

    // 0x1418380c1: mov r9, rsi
    r9 = v8942;

    // 0x1418380d5: mov r8, r14
    r8 = v8767;

    // 0x1418380d8: xor r8, rdi
    r8 = v8971;

    // 0x1418380df: mov rcx, r8
    rcx = v8982;

    // 0x1418380e6: mov rdx, r8
    rdx = v8982;

    // 0x141838108: mov rdi, r14
    rdi = v8767;

    // 0x14183810b: xor rdi, rsi
    rdi = v9033;

    // 0x141838112: mov rcx, rdi
    rcx = v9044;

    // 0x141838119: mov rax, rdi
    rax = v9044;

    // 0x141838137: mov rdi, r14
    rdi = v8767;

    // 0x14183813a: xor rdi, rsi
    rdi = v9091;

    // 0x141838141: mov rcx, rdi
    rcx = v9102;

    // 0x141838148: mov r8, rdi
    r8 = v9102;

    // 0x1418381a0: mov r8, r14
    r8 = v8767;

    // 0x1418381a3: xor r8, rdi
    r8 = v9211;

    // 0x1418381aa: mov rcx, r8
    rcx = v9222;

    // 0x1418381b1: mov r9, r8
    r9 = v9222;

    // 0x1418381dc: mov rbx, rcx
    rbx = v9283;

    // 0x1418381ed: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7986;

    // 0x1418381f1: mov r8, rdx
    r8 = v9305;

    // 0x1418381f4: xor r8, rdi
    r8 = v9303;

    // 0x1418381fb: mov rcx, r8
    rcx = v9316;

    // 0x141838202: mov rsi, r8
    rsi = v9316;

    // 0x141838216: mov r10, rdx
    r10 = v9305;

    // 0x141838219: mov r12, rdx
    r12 = v9305;

    // 0x14183821c: xor r10, r9
    r10 = v9345;

    // 0x141838223: mov rcx, r10
    rcx = v9358;

    // 0x14183822a: mov rdx, r10
    rdx = v9358;

    // 0x14183825c: mov r8, r12
    r8 = v9349;

    // 0x14183825f: xor r8, rsi
    r8 = v9425;

    // 0x141838266: mov rcx, r8
    rcx = v9436;

    // 0x14183826d: mov r9, r8
    r9 = v9436;

    // 0x1418382a6: sub r10, rax
    r10 = v9516;

    // 0x1418382a9: imul r10, rsi
    r10 = v9518;

    // 0x1418382bd: mov rdi, r12
    rdi = v9349;

    // 0x1418382c0: xor rdi, rsi
    rdi = v9539;

    // 0x1418382c7: mov rcx, rdi
    rcx = v9550;

    // 0x1418382ce: mov r8, rdi
    r8 = v9550;

    // 0x141838301: mov r9, rsi
    r9 = v9620;

    // 0x141838312: mov rdi, r12
    rdi = v9349;

    // 0x141838315: xor rdi, rsi
    rdi = v9640;

    // 0x14183831c: mov rcx, rdi
    rcx = v9651;

    // 0x141838323: mov r8, rdi
    r8 = v9651;

    // 0x14183833e: add r10, rax
    r10 = v9526;

    // 0x141838341: mov rax, r8
    rax = v9691;

    // 0x14183835e: mov rdi, r12
    rdi = v9349;

    // 0x141838361: xor rdi, rax
    rdi = v9737;

    // 0x141838368: mov rcx, rdi
    rcx = v9748;

    // 0x14183836f: mov rsi, rdi
    rsi = v9748;

    // 0x14183837d: add rdx, r10
    rdx = v9709;

    // 0x141838391: mov r8, r12
    r8 = v9349;

    // 0x141838394: xor r8, rdi
    r8 = v9800;

    // 0x14183839b: mov rcx, r8
    rcx = v9811;

    // 0x1418383a2: mov rax, r8
    rax = v9811;

    // 0x1418383c0: mov r8, r12
    r8 = v9349;

    // 0x1418383c3: xor r8, rdi
    r8 = v9858;

    // 0x1418383ca: mov rcx, r8
    rcx = v9869;

    // 0x1418383d1: mov r9, r8
    r9 = v9869;

    // 0x141838402: mov r8, qword ptr [rbp - 0x10]
    r8 = v7776;

    // 0x14183841d: imul rdi, rax
    rdi = v9947;

    // 0x14183843b: mov r9, r12
    r9 = v9349;

    // 0x14183843e: xor r9, r8
    r9 = v9999;

    // 0x141838445: mov rcx, r9
    rcx = v10010;

    // 0x14183844c: mov r10, r9
    r10 = v10010;

    // 0x141838453: shr r10, cl
    r10 = v10025;

    // 0x141838481: mov r13, rcx
    r13 = v10083;

    // 0x141838492: mov r8, r12
    r8 = v9349;

    // 0x141838495: xor r8, rax
    r8 = v10103;

    // 0x14183849c: mov rcx, r8
    rcx = v10114;

    // 0x1418384a3: mov r9, r8
    r9 = v10114;

    // 0x1418384d4: mov r8, r14
    r8 = v8767;

    // 0x1418384d7: xor r8, rsi
    r8 = v10187;

    // 0x1418384de: mov rcx, r8
    rcx = v10198;

    // 0x1418384e5: mov rax, r8
    rax = v10198;

    // 0x1418384fc: mov r9, r14
    r9 = v8767;

    // 0x1418384ff: xor r9, r8
    r9 = v10234;

    // 0x141838506: mov rcx, r9
    rcx = v10245;

    // 0x14183850d: mov rbx, r9
    rbx = v10245;

    // 0x14183852f: mov r8, r14
    r8 = v8767;

    // 0x141838532: mov r12, r14
    r12 = v8767;

    // 0x141838535: xor r8, rsi
    r8 = v10296;

    // 0x14183853c: mov rcx, r8
    rcx = v10309;

    // 0x141838543: mov r9, r8
    r9 = v10309;

    // 0x141838578: mov r9, qword ptr [rbp - 0x38]
    r9 = v7880;

    // 0x14183857f: lea r14, [rdi + r10]
    r14 = v9968;

    // 0x1418385b3: mov r9, r12
    r9 = v10300;

    // 0x1418385b6: mov r13, r12
    r13 = v10300;

    // 0x1418385c0: xor r9, r8
    r9 = v10442;

    // 0x1418385c7: mov rcx, r9
    rcx = v10466;

    // 0x1418385ce: mov r12, r9
    r12 = v10466;

    // 0x141838600: mov r12, r8
    r12 = v10529;

    // 0x14183860d: mov r8, r13
    r8 = v10446;

    // 0x141838610: xor r8, rsi
    r8 = v10538;

    // 0x141838617: mov rcx, r8
    rcx = v10549;

    // 0x14183861e: mov r9, r8
    r9 = v10549;

    // 0x141838636: mov rcx, r9
    rcx = v10589;

    // 0x14183863f: sub rcx, r10
    rcx = v10617;

    // 0x141838642: sub rcx, rax
    rcx = v10625;

    // 0x141838659: add r14, rax
    r14 = v10651;

    // 0x14183866d: add rax, rdx
    rax = v10669;

    // 0x141838697: mov r8, qword ptr [rbp - 0x80]
    r8 = v8744;

    // 0x14183869b: mov rax, r8
    rax = v10736;

    // 0x1418386a1: sub r11, rax
    r11 = v8346;

    // 0x1418386a4: mov r13, qword ptr [rbp - 0x78]
    r13 = v9283;

    // 0x1418386a8: mov rdx, r13
    rdx = v10755;

    // 0x1418386af: add rax, rdx
    rax = v10759;

    // 0x1418386b2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7588;

    // 0x1418386b6: sub rcx, rax
    rcx = v10771;

    // 0x1418386bc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9498;

    // 0x1418386c0: imul r14, rsi
    r14 = v10781;

    // 0x1418386cd: mov rdi, r8
    rdi = v10736;

    // 0x1418386d3: add rdx, r14
    rdx = v10791;

    // 0x1418386d6: sub r11, rdx
    r11 = t102;

    // 0x1418386d9: sub rdi, rax
    rdi = v10814;

    // 0x1418386df: add r14, rax
    r14 = v10791;

    // 0x1418386e2: mov rax, r11
    rax = v10829;

    // 0x1418386e5: mov r15, qword ptr [rbp - 0x70]
    r15 = v9620;

    // 0x1418386ed: sub rdi, rax
    rdi = v10845;

    // 0x1418386f0: sub r11, rax
    r11 = v10829;

    // 0x1418386f3: add r14, rax
    r14 = v10853;

    // 0x1418386f6: mov r9, qword ptr [rbp - 0x18]
    r9 = v9955;

    // 0x1418386fa: imul rdi, r9
    rdi = v10869;

    // 0x1418386fe: sub r11, rdi
    r11 = t103;

    // 0x14183870b: mov r8, r12
    r8 = v10536;

    // 0x14183870e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10409;

    // 0x141838712: or r8, rcx
    r8 = v10928;

    // 0x14183871c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10083;

    // 0x141838720: or r8, rbx
    r8 = v10948;

    // 0x14183872e: add r14, r11
    r14 = v10957;

    // 0x141838731: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8348;

    // 0x141838735: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8387;

    // 0x14183873c: sub rdi, rdx
    rdi = t104;

    // 0x14183873f: or r15, rsi
    r15 = v10789;

    // 0x141838742: mov rax, r9
    rax = v10893;

    // 0x141838745: or rax, rcx
    rax = v10999;

    // 0x14183874b: or r15, r13
    r15 = v10992;

    // 0x14183874e: mov rcx, r15
    rcx = v11015;

    // 0x141838751: imul rcx, rdi
    rcx = v10984;

    // 0x14183875f: mov rsi, rdx
    rsi = v10982;

    // 0x141838766: sub rdx, rcx
    rdx = t105;

    // 0x141838769: sub rdi, rcx
    rdi = t106;

    // 0x14183876c: add rcx, rsi
    rcx = t107;

    // 0x14183876f: imul rdx, r9
    rdx = v11036;

    // 0x141838773: add rcx, rdx
    rcx = t108;

    // 0x141838776: sub rdi, rdx
    rdi = t109;

    // 0x14183877d: add rdi, rcx
    rdi = v11064;

    // 0x141838784: or rax, rbx
    rax = v11008;

    // 0x141838787: or rax, r12
    rax = v11103;

    // 0x141838794: imul rcx, rax
    rcx = v11117;

    // 0x1418387a5: imul rax, qword ptr [rbp - 0x40]
    rax = v8361;

    // 0x1418387bd: mov r10, qword ptr [rbp - 0x80]
    r10 = v8744;

    // 0x1418387c1: mov rcx, r10
    rcx = v11154;

    // 0x1418387c4: or rcx, r9
    rcx = v11150;

    // 0x1418387cb: mov rdx, rax
    rdx = v11165;

    // 0x1418387ce: sub rax, rcx
    rax = v11165;

    // 0x1418387d1: mov rcx, r10
    rcx = v11154;

    // 0x1418387e4: mov r11, r10
    r11 = v11154;

    // 0x1418387eb: mov r12, r9
    r12 = v11150;

    // 0x141838811: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8241;

    // 0x141838818: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8912;

    // 0x141838827: or r11, rax
    r11 = v11238;

    // 0x14183882a: mov rdx, r10
    rdx = v11154;

    // 0x141838852: or r12, rax
    r12 = v11330;

    // 0x14183885c: mov rax, qword ptr [rbp - 0x28]
    rax = v8374;

    // 0x141838860: sub rax, r11
    rax = v11357;

    // 0x141838867: mov r10, r15
    r10 = v11015;

    // 0x14183886a: imul r10, rax
    r10 = v11359;

    // 0x1418388c1: or rcx, rax
    rcx = v11526;

    // 0x1418388c4: sub rcx, r11
    rcx = v11533;

    // 0x1418388c7: lea rax, [r10 + r11]
    rax = v11380;

    // 0x1418388cb: sub rcx, r10
    rcx = t110;

    // 0x1418388ce: mov r13, qword ptr [rbp - 0x28]
    r13 = v11359;

    // 0x1418388d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v9955;

    // 0x1418388d9: imul rcx, r8
    rcx = v11550;

    // 0x1418388dd: add rax, rcx
    rax = t111;

    // 0x1418388e0: sub r13, rcx
    r13 = t112;

    // 0x1418388eb: add r13, rax
    r13 = v11574;

    // 0x1418388f8: mov rax, qword ptr [rbp - 0x30]
    rax = v7986;

    // 0x1418388fc: mov rdi, rax
    rdi = v11604;

    // 0x14183890a: mov rax, qword ptr [rbp - 0xd8]
    rax = v8801;

    // 0x141838911: add rax, rdi
    rax = v11623;

    // 0x141838914: imul rax, qword ptr [rbp - 0x20]
    rax = v11625;

    // 0x141838919: add r9, rax
    r9 = v11633;

    // 0x141838922: mov rax, r11
    rax = v11645;

    // 0x141838925: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9620;

    // 0x141838937: mov r12, qword ptr [rbp - 0x68]
    r12 = v7590;

    // 0x141838941: sub rcx, rax
    rcx = v11680;

    // 0x141838951: imul rdx, r8
    rdx = v11698;

    // 0x141838955: lea rcx, [rax + rdx]
    rcx = v11706;

    // 0x14183895f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v10300;

    // 0x141838966: add rdi, r8
    rdi = v11653;

    // 0x141838969: sub rdi, rax
    rdi = v11730;

    // 0x14183896f: mov rax, r11
    rax = v11720;

    // 0x141838972: mov r10, qword ptr [rbp - 0x58]
    r10 = v10083;

    // 0x14183897a: add r9, rax
    r9 = v11712;

    // 0x14183897d: sub rdi, rax
    rdi = v11746;

    // 0x141838980: sub r11, rax
    r11 = v11720;

    // 0x141838983: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10409;

    // 0x14183898b: add r9, rdi
    r9 = v11762;

    // 0x14183898e: sub r11, rdi
    r11 = v11778;

    // 0x141838991: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v10536;

    // 0x14183899c: add r11, r9
    r11 = v11792;

    // 0x14183899f: mov rax, r12
    rax = v11671;

    // 0x1418389a9: mov rcx, rax
    rcx = v11828;

    // 0x1418389ac: mov rax, qword ptr [rbp - 0xb8]
    rax = v10059;

    // 0x1418389ba: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8277;

    // 0x1418389c1: mov rax, qword ptr [rbp - 0x10]
    rax = v10681;

    // 0x1418389ce: mov rax, qword ptr [rbp - 0x50]
    rax = v11084;

    // 0x1418389d7: mov rax, qword ptr [rbp - 0x40]
    rax = v11133;

    // 0x1418389f0: setne al
    rax = t113;

    // 0x1418389f3: or al, dl
    rax = t113;

    // 0x141838a00: or rax, qword ptr [rbp - 0xa8]
    rax = v10930;

    // 0x141838a1f: add rax, rdx
    rax = v11960;

    // 0x141838a42: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8400;

    // 0x141838a49: imul rax, rcx
    rax = t114;

    // 0x141838a4d: sub rcx, r8
    rcx = v12001;

    // 0x141838a53: mov r9, r10
    r9 = v11756;

    // 0x141838a5a: sub rax, r8
    rax = v12003;

    // 0x141838a61: sub rax, r15
    rax = v12028;

    // 0x141838a64: sub rcx, r15
    rcx = v12007;

    // 0x141838a6b: add rdx, rax
    rdx = v12054;

    // 0x141838a6e: sub rcx, rax
    rcx = v12046;

    // 0x141838a71: mov r11, rdi
    r11 = v11808;

    // 0x141838a78: add rcx, rdx
    rcx = v12058;

    // 0x141838a83: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9167;

    // 0x141838a8a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9691;

    // 0x141838aa5: add rax, rcx
    rax = v12099;

    // 0x141838ab9: mov r10, rsi
    r10 = v11786;

    // 0x141838abc: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8413;

    // 0x141838ac6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8333;

    // 0x141838acd: sub rdi, rcx
    rdi = v12151;

    // 0x141838ae3: add rax, rcx
    rax = v12187;

    // 0x141838af7: add rcx, rdx
    rcx = v12205;

    // 0x141838b25: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9283;

    // 0x141838b45: lea rdx, [rsi + rcx]
    rdx = v12279;

    // 0x141838b49: imul rdx, qword ptr [rbp - 0x20]
    rdx = v12281;

    // 0x141838b62: sub rsi, rdi
    rsi = v12287;

    // 0x141838b72: imul r8, qword ptr [rbp - 0x18]
    r8 = v12319;

    // 0x141838b81: sub rsi, rcx
    rsi = v12331;

    // 0x141838b95: sub rsi, r9
    rsi = v12351;

    // 0x141838ba9: add rax, qword ptr [rbp - 0x48]
    rax = v7588;

    // 0x141838bb0: add rax, rdi
    rax = v12403;

    // 0x141838bb6: add rax, rcx
    rax = v12419;

    // 0x141838bb9: add rax, r9
    rax = v12427;

    // 0x141838bbc: add rax, r10
    rax = v12435;

    // 0x141838bd7: pop rbp
    rbp = v7548;

    // 0x14044ac9b: mov rsp, r12
    rsp = v11846;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10972;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11872;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11885;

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
    r9 = v11594;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11814;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6951;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11977;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12080;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12501;

    // 0x14014ff7b: mov rax, rcx
    rax = v12495;

    // 0x14014ff88: mov r10, rsi
    r10 = v12629;

    // 0x14014ff8b: imul r10, r8
    r10 = t115;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12637;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t116;

    // 0x14014ff96: mov rcx, r10
    rcx = v12637;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t117;

    // 0x14014ff9d: shr rbx, cl
    rbx = t118;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12551;

    // 0x14014ffa3: xor rbx, r10
    rbx = t119;

    // 0x14014ffa6: imul rbx, r8
    rbx = t120;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t121;

    // 0x14014ffb1: or rax, r9
    rax = v12525;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t122;

    // 0x14014ffc9: neg rcx
    rcx = t123;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t124;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t125;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t126;

    // 0x14014fff8: imul rdx, rbx
    rdx = t127;

    // 0x140150003: sub r9, rdx
    r9 = t128;

    // 0x140150006: mov rdx, rax
    rdx = v12693;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v12756;

    // 0x140097d94: mov rax, rcx
    rax = v12733;

    // 0x140097da1: mov r10, rcx
    r10 = v12733;

    // 0x140097da4: imul r10, rdx
    r10 = t129;

    // 0x140097da8: mov rsi, r10
    rsi = v12814;

    // 0x140097dab: shr rsi, 0x20
    rsi = t130;

    // 0x140097daf: mov rcx, r10
    rcx = v12814;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t131;

    // 0x140097db6: shr rsi, cl
    rsi = t132;

    // 0x140097db9: xor rsi, r10
    rsi = t133;

    // 0x140097dbc: imul rsi, rdx
    rsi = t134;

    // 0x140097dc0: xor rsi, rax
    rsi = t135;

    // 0x140097dcd: imul rax, rsi
    rax = t136;

    // 0x140097ddb: xor rcx, rax
    rcx = t137;

    // 0x140097de8: imul rax, rsi
    rax = t138;

    // 0x140097df6: xor r11, rax
    r11 = t139;

    // 0x140097e03: imul rax, rsi
    rax = t140;

    // 0x140097e11: xor rsi, rax
    rsi = t141;

    // 0x140097e14: mov r10, rcx
    r10 = v12869;

    // 0x140097e1c: mov rax, r10
    rax = v12906;

    // 0x140097e1f: mul r9
    rax = t142;
    rdx = t143;

    // 0x140097e22: div r8
    rax = t144;
    rdx = t145;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t146;
    *(uint8_t*)0x7fff001fee4e = t147;
    *(uint8_t*)0x7fff001fee4d = t148;
    *(uint8_t*)0x7fff001fee4c = t149;
    *(uint8_t*)0x7fff001fee4b = t150;
    *(uint8_t*)0x7fff001fee4a = t151;
    *(uint8_t*)0x7fff001fee49 = t152;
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
    *(uint8_t*)0x7fff001fee77 = t153;
    *(uint8_t*)0x7fff001fee76 = t154;
    *(uint8_t*)0x7fff001fee75 = t155;
    *(uint8_t*)0x7fff001fee74 = t156;
    *(uint8_t*)0x7fff001fee73 = t157;
    *(uint8_t*)0x7fff001fee72 = t158;
    *(uint8_t*)0x7fff001fee71 = t159;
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
    *(uint8_t*)0x7fff001fee97 = t160;
    *(uint8_t*)0x7fff001fee96 = t161;
    *(uint8_t*)0x7fff001fee95 = t162;
    *(uint8_t*)0x7fff001fee94 = t163;
    *(uint8_t*)0x7fff001fee93 = t164;
    *(uint8_t*)0x7fff001fee92 = t165;
    *(uint8_t*)0x7fff001fee91 = t166;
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
    *(uint8_t*)0x7fff001feecf = t167;
    *(uint8_t*)0x7fff001feece = t168;
    *(uint8_t*)0x7fff001feecd = t169;
    *(uint8_t*)0x7fff001feecc = t170;
    *(uint8_t*)0x7fff001feecb = t171;
    *(uint8_t*)0x7fff001feeca = t172;
    *(uint8_t*)0x7fff001feec9 = t173;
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
    *(uint8_t*)0x7fff001fee27 = t174;
    *(uint8_t*)0x7fff001fee26 = t175;
    *(uint8_t*)0x7fff001fee25 = t176;
    *(uint8_t*)0x7fff001fee24 = t177;
    *(uint8_t*)0x7fff001fee23 = t178;
    *(uint8_t*)0x7fff001fee22 = t179;
    *(uint8_t*)0x7fff001fee21 = t180;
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
    *(uint8_t*)0x7fff001fef2f = t181;
    *(uint8_t*)0x7fff001fef2e = t182;
    *(uint8_t*)0x7fff001fef2d = t183;
    *(uint8_t*)0x7fff001fef2c = t184;
    *(uint8_t*)0x7fff001fef2b = t185;
    *(uint8_t*)0x7fff001fef2a = t186;
    *(uint8_t*)0x7fff001fef29 = t187;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t188;
    *(uint8_t*)0x7fff001fef3e = t189;
    *(uint8_t*)0x7fff001fef3d = t190;
    *(uint8_t*)0x7fff001fef3c = t191;
    *(uint8_t*)0x7fff001fef3b = t192;
    *(uint8_t*)0x7fff001fef3a = t193;
    *(uint8_t*)0x7fff001fef39 = t194;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t195;
    *(uint8_t*)0x7fff001fef46 = t196;
    *(uint8_t*)0x7fff001fef45 = t197;
    *(uint8_t*)0x7fff001fef44 = t198;
    *(uint8_t*)0x7fff001fef43 = t199;
    *(uint8_t*)0x7fff001fef42 = t200;
    *(uint8_t*)0x7fff001fef41 = t201;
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
    *(uint8_t*)0x7fff001fef67 = t202;
    *(uint8_t*)0x7fff001fef66 = t203;
    *(uint8_t*)0x7fff001fef65 = t204;
    *(uint8_t*)0x7fff001fef64 = t205;
    *(uint8_t*)0x7fff001fef63 = t206;
    *(uint8_t*)0x7fff001fef62 = t207;
    *(uint8_t*)0x7fff001fef61 = t208;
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
    *(uint8_t*)0x7fff001fef97 = t209;
    *(uint8_t*)0x7fff001fef96 = t210;
    *(uint8_t*)0x7fff001fef95 = t211;
    *(uint8_t*)0x7fff001fef94 = t212;
    *(uint8_t*)0x7fff001fef93 = t213;
    *(uint8_t*)0x7fff001fef92 = t214;
    *(uint8_t*)0x7fff001fef91 = t215;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t216;
    *(uint8_t*)0x7fff001fef9e = t217;
    *(uint8_t*)0x7fff001fef9d = t218;
    *(uint8_t*)0x7fff001fef9c = t219;
    *(uint8_t*)0x7fff001fef9b = t220;
    *(uint8_t*)0x7fff001fef9a = t221;
    *(uint8_t*)0x7fff001fef99 = t222;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t223;
    *(uint8_t*)0x7fff001fefb6 = t224;
    *(uint8_t*)0x7fff001fefb5 = t225;
    *(uint8_t*)0x7fff001fefb4 = t226;
    *(uint8_t*)0x7fff001fefb3 = t227;
    *(uint8_t*)0x7fff001fefb2 = t228;
    *(uint8_t*)0x7fff001fefb1 = t229;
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

    // 0x14042fb23: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141322ba5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141322bb6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141569d01: push rbp
    *(uint8_t*)0x7fff001fee37 = t202;
    *(uint8_t*)0x7fff001fee36 = t203;
    *(uint8_t*)0x7fff001fee35 = t204;
    *(uint8_t*)0x7fff001fee34 = t205;
    *(uint8_t*)0x7fff001fee33 = t206;
    *(uint8_t*)0x7fff001fee32 = t207;
    *(uint8_t*)0x7fff001fee31 = t208;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141569d0c: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x141569d41: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9f012e65e1c636d0;

    // 0x141569d48: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x141569d59: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb9bf3cc7b2bae2a8;

    // 0x141569d6a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb9bf3cc7b2bae2a7;

    // 0x141569dc8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2974;

    // 0x141569e12: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2924;

    // 0x141569e7d: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v2972;

    // 0x141569ec5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141569ed9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3283;

    // 0x141569f2c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3406;

    // 0x141569fac: cmp r13, r10
    *(bytes<0>*)<sym> = 0x58d3e03a48b00474;

    // 0x141569fe8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3555;

    // 0x141569fef: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3649;

    // 0x14156a064: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t230;
    *(uint8_t*)0x7fff001fed96 = t231;
    *(uint8_t*)0x7fff001fed95 = t232;
    *(uint8_t*)0x7fff001fed94 = t233;
    *(uint8_t*)0x7fff001fed93 = t234;
    *(uint8_t*)0x7fff001fed92 = t235;
    *(uint8_t*)0x7fff001fed91 = t236;
    *(uint64_t*)0x7fff001fed90 = v3745;

    // 0x14156a0e7: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156a0f1: cmp rdx, rbx
    *(bytes<0>*)<sym> = v3918;

    // 0x14156a107: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4009;

    // 0x14156a167: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v4119;

    // 0x14156a19d: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v4189;

    // 0x14156a23b: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4368;

    // 0x14156a294: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x23701c26c4f4accb;

    // 0x14156a2c6: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4535;

    // 0x14156a2d4: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v4564;

    // 0x14156a3b7: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x14156a3ce: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4849;

    // 0x14156a3ec: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t237;
    *(uint8_t*)0x7fff001fed5e = t238;
    *(uint8_t*)0x7fff001fed5d = t239;
    *(uint8_t*)0x7fff001fed5c = t240;
    *(uint8_t*)0x7fff001fed5b = t241;
    *(uint8_t*)0x7fff001fed5a = t242;
    *(uint8_t*)0x7fff001fed59 = t243;
    *(uint64_t*)0x7fff001fed58 = v4672;

    // 0x14156a427: cmp r8, rcx
    *(bytes<0>*)<sym> = t244;

    // 0x14156a45e: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5018;

    // 0x14156a472: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4622;

    // 0x14156a47c: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4866;

    // 0x14156a556: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5326;

    // 0x14156a5a0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe620042782f513e5;

    // 0x14156a5aa: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v5429;

    // 0x14156a5c4: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t245;
    *(uint8_t*)0x7fff001fee2e = t246;
    *(uint8_t*)0x7fff001fee2d = t247;
    *(uint8_t*)0x7fff001fee2c = t248;
    *(uint8_t*)0x7fff001fee2b = t249;
    *(uint8_t*)0x7fff001fee2a = t250;
    *(uint8_t*)0x7fff001fee29 = t251;
    *(uint64_t*)0x7fff001fee28 = v5448;

    // 0x14156a5cf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t252;
    *(uint8_t*)0x7fff001fedc6 = t253;
    *(uint8_t*)0x7fff001fedc5 = t254;
    *(uint8_t*)0x7fff001fedc4 = t255;
    *(uint8_t*)0x7fff001fedc3 = t256;
    *(uint8_t*)0x7fff001fedc2 = t257;
    *(uint8_t*)0x7fff001fedc1 = t258;
    *(uint64_t*)0x7fff001fedc0 = v5461;

    // 0x14156a5f7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5484;

    // 0x14156a608: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5503;

    // 0x14156a638: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5570;

    // 0x14156a66b: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v5652;

    // 0x14156a6c0: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5775;

    // 0x14156a6d1: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5793;

    // 0x14156a746: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5962;

    // 0x14156a779: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6042;

    // 0x14156a784: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t259;
    *(uint8_t*)0x7fff001fed8e = t260;
    *(uint8_t*)0x7fff001fed8d = t261;
    *(uint8_t*)0x7fff001fed8c = t262;
    *(uint8_t*)0x7fff001fed8b = t263;
    *(uint8_t*)0x7fff001fed8a = t264;
    *(uint8_t*)0x7fff001fed89 = t265;
    *(uint64_t*)0x7fff001fed88 = v6064;

    // 0x14156a78f: mov eax, r13d
    *(bytes<0>*)<sym> = t266;

    // 0x14156a795: lea r10d, [r12 + r13]
    *(bytes<0>*)<sym> = t266;

    // 0x14156a7a7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t267;
    *(uint8_t*)0x7fff001fee2e = t268;
    *(uint8_t*)0x7fff001fee2d = t269;
    *(uint8_t*)0x7fff001fee2c = t270;
    *(uint8_t*)0x7fff001fee2b = t271;
    *(uint8_t*)0x7fff001fee2a = t272;
    *(uint8_t*)0x7fff001fee29 = t273;
    *(uint64_t*)0x7fff001fee28 = v6110;

    // 0x14156a7af: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t274;
    *(uint8_t*)0x7fff001fed86 = t275;
    *(uint8_t*)0x7fff001fed85 = t276;
    *(uint8_t*)0x7fff001fed84 = t277;
    *(uint8_t*)0x7fff001fed83 = t278;
    *(uint8_t*)0x7fff001fed82 = t279;
    *(uint8_t*)0x7fff001fed81 = t280;
    *(uint64_t*)0x7fff001fed80 = v6129;

    // 0x14156a7bb: mov ebx, r13d
    *(bytes<0>*)<sym> = t266;

    // 0x14156a7be: and ebx, edi
    *(bytes<0>*)<sym> = t281;

    // 0x14156a7c0: and ecx, edi
    *(bytes<0>*)<sym> = t282;

    // 0x14156a7d3: mov r9d, esi
    *(bytes<0>*)<sym> = t283;

    // 0x14156a7d6: and r9d, edi
    *(bytes<0>*)<sym> = t284;

    // 0x14156a7d9: lea r8d, [r14 + rsi]
    *(bytes<0>*)<sym> = t283;

    // 0x14156a7dd: or esi, r14d
    *(bytes<0>*)<sym> = t283;

    // 0x14156a7e2: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156a7ea: cmp r10d, ecx
    *(bytes<0>*)<sym> = t285;

    // 0x14156a806: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fed38 = v6250;

    // 0x14156a810: and ecx, edi
    *(bytes<0>*)<sym> = t286;

    // 0x14156a815: sub r8d, r11d
    *(bytes<0>*)<sym> = t287;

    // 0x14156a818: and edi, r8d
    *(bytes<0>*)<sym> = t288;

    // 0x14156a82d: or ebx, r13d
    *(bytes<0>*)<sym> = t289;

    // 0x14156a832: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156a83e: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156a851: cmp edi, ecx
    *(bytes<0>*)<sym> = t290;

    // 0x14156a86c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6418;

    // 0x14156a874: mov qword ptr [rdi], rdx
    *(uint64_t*)0x7fff001fee40 = v6418;

    // 0x14156a877: mov qword ptr [rdi + 8], r15
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
    *(uint64_t*)0x7fff001fee48 = v5869;

    // 0x14156a885: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t298;
    *(uint8_t*)0x7fff001fee76 = t299;
    *(uint8_t*)0x7fff001fee75 = t300;
    *(uint8_t*)0x7fff001fee74 = t301;
    *(uint8_t*)0x7fff001fee73 = t302;
    *(uint8_t*)0x7fff001fee72 = t303;
    *(uint8_t*)0x7fff001fee71 = t304;
    *(uint64_t*)0x7fff001fee70 = v6457;

    // 0x14156a889: add esi, r11d
    *(bytes<0>*)<sym> = t305;

    // 0x14156a88c: neg esi
    *(bytes<0>*)<sym> = t306;

    // 0x14156a890: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t307;

    // 0x14156a899: and ecx, r11d
    *(bytes<0>*)<sym> = t308;

    // 0x14156a89c: or ecx, eax
    *(bytes<0>*)<sym> = t309;

    // 0x14156a89e: add ecx, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x14156a8a0: add r12d, r13d
    *(bytes<0>*)<sym> = t289;

    // 0x14156a8a6: sub r12d, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x14156a947: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6693;

    // 0x14156a9c2: mov qword ptr [rdi + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v6840;

    // 0x14156a9df: mov qword ptr [rdi + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6875;

    // 0x14156a9f3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6910;

    // 0x14156aa30: mov qword ptr [rdi + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
    *(uint64_t*)0x7fff001fef40 = v6951;

    // 0x14156aae3: mov qword ptr [rdi + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v7179;

    // 0x14156ab6a: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t326;
    *(uint8_t*)0x7fff001fefb6 = t327;
    *(uint8_t*)0x7fff001fefb5 = t328;
    *(uint8_t*)0x7fff001fefb4 = t329;
    *(uint8_t*)0x7fff001fefb3 = t330;
    *(uint8_t*)0x7fff001fefb2 = t331;
    *(uint8_t*)0x7fff001fefb1 = t332;
    *(uint64_t*)0x7fff001fefb0 = v7351;

    // 0x14156ab93: mov qword ptr [rdi + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v7388;

    // 0x14156abd6: mov qword ptr [rdi + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7453;

    // 0x141837c5a: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v7548;

    // 0x141837c6d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7575;

    // 0x141837c9b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3317a1fd59a8a75e;

    // 0x141837ce6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7683;

    // 0x141837d1e: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa9e64066af642b3;

    // 0x141837d21: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141837d31: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa9e64066af642b4;

    // 0x141837d68: cmp r13, r8
    *(bytes<0>*)<sym> = 0xed7a55d3a48ec52a;

    // 0x141837da5: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7618;

    // 0x141837dcd: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v7588;

    // 0x141837ddc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7986;

    // 0x141837de6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7776;

    // 0x141837dfa: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v7880;

    // 0x141837e43: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x8b;
    *(uint8_t*)0x7fff001fedce = 0xb9;
    *(uint8_t*)0x7fff001fedcd = 0x4c;
    *(uint8_t*)0x7fff001fedcc = 0x71;
    *(uint8_t*)0x7fff001fedcb = 0x79;
    *(uint8_t*)0x7fff001fedca = 0x7d;
    *(uint8_t*)0x7fff001fedc9 = 0x8b;
    *(uint64_t*)0x7fff001fedc8 = v7590;

    // 0x141837ea0: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x34;
    *(uint8_t*)0x7fff001fed4e = 0xa4;
    *(uint8_t*)0x7fff001fed4d = 0x28;
    *(uint8_t*)0x7fff001fed4c = 0xad;
    *(uint8_t*)0x7fff001fed4b = 0x2a;
    *(uint8_t*)0x7fff001fed4a = 0x60;
    *(uint8_t*)0x7fff001fed49 = 0x72;
    *(uint64_t*)0x7fff001fed48 = v8241;

    // 0x141837ee4: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v8277;

    // 0x141837eee: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x51;
    *(uint8_t*)0x7fff001feda6 = 0x30;
    *(uint8_t*)0x7fff001feda5 = 0xf5;
    *(uint8_t*)0x7fff001feda4 = 0xf;
    *(uint8_t*)0x7fff001feda3 = 0xdd;
    *(uint8_t*)0x7fff001feda2 = 0xe3;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v8333;

    // 0x141837efd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t340;
    *(uint8_t*)0x7fff001fede6 = t341;
    *(uint8_t*)0x7fff001fede5 = t342;
    *(uint8_t*)0x7fff001fede4 = t343;
    *(uint8_t*)0x7fff001fede3 = t344;
    *(uint8_t*)0x7fff001fede2 = t345;
    *(uint8_t*)0x7fff001fede1 = t346;
    *(uint64_t*)0x7fff001fede0 = v8348;

    // 0x141837f05: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t347;
    *(uint8_t*)0x7fff001fedf6 = t348;
    *(uint8_t*)0x7fff001fedf5 = t349;
    *(uint8_t*)0x7fff001fedf4 = t350;
    *(uint8_t*)0x7fff001fedf3 = t351;
    *(uint8_t*)0x7fff001fedf2 = t352;
    *(uint8_t*)0x7fff001fedf1 = t353;
    *(uint64_t*)0x7fff001fedf0 = v8361;

    // 0x141837f10: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v8374;

    // 0x141837f1b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x53;
    *(uint8_t*)0x7fff001fedae = 0x41;
    *(uint8_t*)0x7fff001fedad = 0x9a;
    *(uint8_t*)0x7fff001fedac = 0xdc;
    *(uint8_t*)0x7fff001fedab = 0x96;
    *(uint8_t*)0x7fff001fedaa = 0x91;
    *(uint8_t*)0x7fff001feda9 = 0x8a;
    *(uint64_t*)0x7fff001feda8 = v8387;

    // 0x141837f29: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t361;
    *(uint8_t*)0x7fff001fed3e = t362;
    *(uint8_t*)0x7fff001fed3d = t363;
    *(uint8_t*)0x7fff001fed3c = t364;
    *(uint8_t*)0x7fff001fed3b = t365;
    *(uint8_t*)0x7fff001fed3a = t366;
    *(uint8_t*)0x7fff001fed39 = t367;
    *(uint64_t*)0x7fff001fed38 = v8400;

    // 0x141837f37: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xf3;
    *(uint8_t*)0x7fff001fed36 = 0x4c;
    *(uint8_t*)0x7fff001fed35 = 0xf3;
    *(uint8_t*)0x7fff001fed34 = 0x4a;
    *(uint8_t*)0x7fff001fed33 = 0xe1;
    *(uint8_t*)0x7fff001fed32 = 0xe8;
    *(uint8_t*)0x7fff001fed31 = 0xe8;
    *(uint64_t*)0x7fff001fed30 = v8413;

    // 0x141837f4c: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001fed2f = 0x42;
    *(uint8_t*)0x7fff001fed2e = 0x22;
    *(uint8_t*)0x7fff001fed2d = 0xbd;
    *(uint8_t*)0x7fff001fed2c = 0x95;
    *(uint8_t*)0x7fff001fed2b = 0x41;
    *(uint8_t*)0x7fff001fed2a = 0x70;
    *(uint8_t*)0x7fff001fed29 = 0x2e;
    *(uint64_t*)0x7fff001fed28 = v8428;

    // 0x141837f98: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141837f9f: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x141837fda: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141837fe8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141837ffb: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x11a12c;

    // 0x14183800b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8744;

    // 0x14183803d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0x5a;
    *(uint8_t*)0x7fff001fed5d = 0x8;
    *(uint8_t*)0x7fff001fed5c = 0xd0;
    *(uint8_t*)0x7fff001fed5b = 0x96;
    *(uint8_t*)0x7fff001fed5a = 0x27;
    *(uint8_t*)0x7fff001fed59 = 0xa3;
    *(uint64_t*)0x7fff001fed58 = v8801;

    // 0x14183809f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v8912;

    // 0x141838179: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xb2;
    *(uint8_t*)0x7fff001fed56 = 0xef;
    *(uint8_t*)0x7fff001fed55 = 0x8e;
    *(uint8_t*)0x7fff001fed54 = 0x6e;
    *(uint8_t*)0x7fff001fed53 = 0xf1;
    *(uint8_t*)0x7fff001fed52 = 0x8;
    *(uint8_t*)0x7fff001fed51 = 0x6e;
    *(uint64_t*)0x7fff001fed50 = v9167;

    // 0x1418381cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd7ea7231dcb0c14c;

    // 0x1418381df: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9283;

    // 0x141838298: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9498;

    // 0x1418382ef: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9dc5a13dd4c1b03d;

    // 0x141838304: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9620;

    // 0x141838337: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xa9;
    *(uint8_t*)0x7fff001fed6e = 0xf2;
    *(uint8_t*)0x7fff001fed6d = 0xa;
    *(uint8_t*)0x7fff001fed6c = 0x8;
    *(uint8_t*)0x7fff001fed6b = 0x8e;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xc1;
    *(uint64_t*)0x7fff001fed68 = v9691;

    // 0x141838419: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9955;

    // 0x141838424: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xf7;
    *(uint8_t*)0x7fff001fed76 = 0x69;
    *(uint8_t*)0x7fff001fed75 = 0xf6;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0x93;
    *(uint8_t*)0x7fff001fed72 = 0xfc;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v9972;

    // 0x14183846d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xcd;
    *(uint8_t*)0x7fff001fed7e = 0x8c;
    *(uint8_t*)0x7fff001fed7d = 0xab;
    *(uint8_t*)0x7fff001fed7c = 0x5f;
    *(uint8_t*)0x7fff001fed7b = 0x65;
    *(uint8_t*)0x7fff001fed7a = 0xd8;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v10059;

    // 0x141838484: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10083;

    // 0x141838597: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10409;

    // 0x1418385b9: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10300;

    // 0x1418385ec: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe51ab373af567f13;

    // 0x141838632: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x8f;
    *(uint8_t*)0x7fff001fedfe = 0xa8;
    *(uint8_t*)0x7fff001fedfd = 0xbd;
    *(uint8_t*)0x7fff001fedfc = 0x2f;
    *(uint8_t*)0x7fff001fedfb = 0x80;
    *(uint8_t*)0x7fff001fedfa = 0x3a;
    *(uint8_t*)0x7fff001fedf9 = 0xf7;
    *(uint64_t*)0x7fff001fedf8 = v10589;

    // 0x141838670: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x54;
    *(uint8_t*)0x7fff001fee26 = 0xf4;
    *(uint8_t*)0x7fff001fee25 = 0x57;
    *(uint8_t*)0x7fff001fee24 = 0x26;
    *(uint8_t*)0x7fff001fee23 = 0x3d;
    *(uint8_t*)0x7fff001fee22 = 0x70;
    *(uint8_t*)0x7fff001fee21 = 0x2f;
    *(uint64_t*)0x7fff001fee20 = v10681;

    // 0x141838704: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10536;

    // 0x141838715: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10930;

    // 0x141838727: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10950;

    // 0x141838780: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t368;
    *(uint8_t*)0x7fff001fede6 = t369;
    *(uint8_t*)0x7fff001fede5 = t370;
    *(uint8_t*)0x7fff001fede4 = t371;
    *(uint8_t*)0x7fff001fede3 = t372;
    *(uint8_t*)0x7fff001fede2 = t373;
    *(uint8_t*)0x7fff001fede1 = t374;
    *(uint64_t*)0x7fff001fede0 = v11084;

    // 0x1418387aa: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t375;
    *(uint8_t*)0x7fff001fedf6 = t376;
    *(uint8_t*)0x7fff001fedf5 = t377;
    *(uint8_t*)0x7fff001fedf4 = t378;
    *(uint8_t*)0x7fff001fedf3 = t379;
    *(uint8_t*)0x7fff001fedf2 = t380;
    *(uint8_t*)0x7fff001fedf1 = t381;
    *(uint64_t*)0x7fff001fedf0 = v11133;

    // 0x1418387f8: cmp rdx, rcx
    *(bytes<0>*)<sym> = v11188;

    // 0x141838801: cmp rdx, rax
    *(bytes<0>*)<sym> = v11188;

    // 0x14183881f: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11265;

    // 0x141838863: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t382;
    *(uint8_t*)0x7fff001fee0e = t383;
    *(uint8_t*)0x7fff001fee0d = t384;
    *(uint8_t*)0x7fff001fee0c = t385;
    *(uint8_t*)0x7fff001fee0b = t386;
    *(uint8_t*)0x7fff001fee0a = t387;
    *(uint8_t*)0x7fff001fee09 = t388;
    *(uint64_t*)0x7fff001fee08 = v11359;

    // 0x141838880: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141838890: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141838899: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x1418388a7: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x1418389c5: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x54;
    *(uint8_t*)0x7fff001fee46 = 0xf4;
    *(uint8_t*)0x7fff001fee45 = 0x57;
    *(uint8_t*)0x7fff001fee44 = 0x26;
    *(uint8_t*)0x7fff001fee43 = 0x3d;
    *(uint8_t*)0x7fff001fee42 = 0x70;
    *(uint8_t*)0x7fff001fee41 = 0x2f;
    *(uint64_t*)0x7fff001fee40 = v11848;

    // 0x1418389c9: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10972;

    // 0x1418389d2: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t389;
    *(uint8_t*)0x7fff001fee76 = t390;
    *(uint8_t*)0x7fff001fee75 = t391;
    *(uint8_t*)0x7fff001fee74 = t392;
    *(uint8_t*)0x7fff001fee73 = t393;
    *(uint8_t*)0x7fff001fee72 = t394;
    *(uint8_t*)0x7fff001fee71 = t395;
    *(uint64_t*)0x7fff001fee70 = v11872;

    // 0x1418389db: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t396;
    *(uint8_t*)0x7fff001fee96 = t397;
    *(uint8_t*)0x7fff001fee95 = t398;
    *(uint8_t*)0x7fff001fee94 = t399;
    *(uint8_t*)0x7fff001fee93 = t400;
    *(uint8_t*)0x7fff001fee92 = t401;
    *(uint8_t*)0x7fff001fee91 = t402;
    *(uint64_t*)0x7fff001fee90 = v11885;

    // 0x1418389e0: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t403;
    *(uint8_t*)0x7fff001fef2e = t404;
    *(uint8_t*)0x7fff001fef2d = t405;
    *(uint8_t*)0x7fff001fef2c = t406;
    *(uint8_t*)0x7fff001fef2b = t407;
    *(uint8_t*)0x7fff001fef2a = t408;
    *(uint8_t*)0x7fff001fef29 = t409;
    *(uint64_t*)0x7fff001fef28 = v11594;

    // 0x1418389e8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v11814;

    // 0x141838a2d: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v11977;

    // 0x141838a7b: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12080;

    // 0x141838afa: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12217;

    // 0x141838b13: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12246;

    // 0x14044ac9e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x14044aca3;

    // 0x14044acab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x14044acaf;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t410;
    *(uint8_t*)0x7fff001feff6 = t411;
    *(uint8_t*)0x7fff001feff5 = t412;
    *(uint8_t*)0x7fff001feff4 = t413;
    *(uint8_t*)0x7fff001feff3 = t414;
    *(uint8_t*)0x7fff001feff2 = t415;
    *(uint8_t*)0x7fff001feff1 = t416;
    *(uint64_t*)0x7fff001feff0 = v12507;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t417;
    *(uint8_t*)0x7fff001fefee = t418;
    *(uint8_t*)0x7fff001fefed = t419;
    *(uint8_t*)0x7fff001fefec = t420;
    *(uint8_t*)0x7fff001fefeb = t421;
    *(uint8_t*)0x7fff001fefea = t422;
    *(uint8_t*)0x7fff001fefe9 = t423;
    *(uint64_t*)0x7fff001fefe8 = v12515;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t424;
    *(uint8_t*)0x7fff001fefe6 = t425;
    *(uint8_t*)0x7fff001fefe5 = t426;
    *(uint8_t*)0x7fff001fefe4 = t427;
    *(uint8_t*)0x7fff001fefe3 = t428;
    *(uint8_t*)0x7fff001fefe2 = t429;
    *(uint8_t*)0x7fff001fefe1 = t430;
    *(uint64_t*)0x7fff001fefe0 = v12547;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x6e;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0xf6;
    *(uint8_t*)0x7fff001fefdc = 0x51;
    *(uint8_t*)0x7fff001fefdb = 0x5c;
    *(uint8_t*)0x7fff001fefda = 0x70;
    *(uint8_t*)0x7fff001fefd9 = 0x10;
    *(uint64_t*)0x7fff001fefd8 = v12545;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t431;
    *(uint8_t*)0x7fff001fefa6 = t432;
    *(uint8_t*)0x7fff001fefa5 = t433;
    *(uint8_t*)0x7fff001fefa4 = t434;
    *(uint8_t*)0x7fff001fefa3 = t435;
    *(uint8_t*)0x7fff001fefa2 = t436;
    *(uint8_t*)0x7fff001fefa1 = t437;
    *(uint64_t*)0x7fff001fefa0 = v12629;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12666;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t438;
    *(uint8_t*)0x7fff001fef96 = t439;
    *(uint8_t*)0x7fff001fef95 = t440;
    *(uint8_t*)0x7fff001fef94 = t441;
    *(uint8_t*)0x7fff001fef93 = t442;
    *(uint8_t*)0x7fff001fef92 = t443;
    *(uint8_t*)0x7fff001fef91 = t444;
    *(uint64_t*)0x7fff001fef90 = v12679;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t445;
```
