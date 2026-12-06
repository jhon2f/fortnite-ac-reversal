# Devirtualized pseudocode — chain driver_1403b30be

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b30be` |
| seed | `0xaf62662e8c1c1bef` |
| insns_emulated | `4000` |
| expected_insns | `1791` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd71dbdc7c624da27` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1666 |
| raw mem_writes | 5948 |
| stmts after lifting | 3400 |
| constant-only writes before fold | 2162 |
| constant-only writes after fold  | 2162 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 1445 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0xd71dbdc7c624c961
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd71dbdc7c624da29
```

## CSE common sub-expressions

```
    t1 = (v3488 * v3475)
    t2 = (v3505 + v3490)
    t3 = zext<?>(v6492)
    t4 = zext<?>(v6495)
    t5 = zext<?>(v6510)
    t6 = zext<?>(v7222)
    t7 = zext<?>(v7225)
    t8 = zext<?>(v7238)
    t9 = (v7542 - v7534)
   t10 = (v7562 + v7560)
   t11 = (v7582 + v7590)
   t12 = (v8707 ^ v8703)
   t13 = (v8709 * v8703)
   t14 = (v8720 >> 0x3c)
   t15 = (v8729 >> 0x20)
   t16 = (v8731 >> (zext<64>(extract<7:0>(v8722)) & 0x3f))
   t17 = (v8738 ^ v8716)
   t18 = (v8755 * v8703)
   t19 = (v8768 ^ v8766)
   t20 = (v8770 * v8766)
   t21 = (v8781 >> 0x3c)
   t22 = (v8790 >> 0x20)
   t23 = (v8792 >> (zext<64>(extract<7:0>(v8783)) & 0x3f))
   t24 = (v8799 ^ v8777)
   t25 = (v8806 * v8766)
   t26 = (v8813 ^ v8762)
   t27 = (v8826 ^ v8824)
   t28 = (v8828 * v8824)
   t29 = (v8839 >> 0x3c)
   t30 = (v8848 >> 0x20)
   t31 = (v8850 >> (zext<64>(extract<7:0>(v8841)) & 0x3f))
   t32 = (v8864 ^ v8817)
   t33 = (v8857 ^ v8835)
   t34 = (v8873 * v8824)
   t35 = (v8880 ^ v8762)
   t36 = (v8891 ^ v8884)
   t37 = (v8893 | v8866)
   t38 = concat(0x0, ((v8944 == 1) ? 0x1 : 0x0))
   t39 = (v8950 ^ v8948)
   t40 = (v8952 * v8948)
   t41 = (v8963 >> 0x3c)
   t42 = (v8972 >> 0x20)
   t43 = (v8974 >> (zext<64>(extract<7:0>(v8965)) & 0x3f))
   t44 = (v8981 ^ v8959)
   t45 = (v9005 * v8948)
   t46 = (v9012 ^ v8762)
   t47 = (v9023 ^ v9016)
   t48 = concat(0x0, ((v9037 == 1) ? 0x1 : 0x0))
   t49 = (v9045 ^ v9043)
   t50 = (v9047 * v9043)
   t51 = (v9058 >> 0x3c)
   t52 = (v9067 >> 0x20)
   t53 = (v9069 >> (zext<64>(extract<7:0>(v9060)) & 0x3f))
   t54 = zext<?>(v9098)
   t55 = (v9076 ^ v9054)
   t56 = (v9117 * v9043)
   t57 = (v9124 ^ v8762)
   t58 = (v9170 + v9162)
   t59 = (v9172 * v9099)
   t60 = (v9271 - v9249)
   t61 = (v9287 + v9279)
   t62 = (v9381 - v9333)
   t63 = (v9438 - v9249)
   t64 = (v9458 - v9446)
   t65 = (v9474 + v9466)
   t66 = (v9492 + v9249)
   t67 = (v9508 + v9446)
   t68 = (v9524 + v9516)
   t69 = (v9557 + v3490)
   t70 = (v9567 * v3475)
   t71 = (v9032 | v8939)
   t72 = concat(0x0, ((v9585 == 0) ? 0x1 : 0x0))
   t73 = (v9635 - v9642)
   t74 = (v9694 + v9644)
   t75 = (v9797 - v9820)
   t76 = (v9847 + v9839)
   t77 = (v10142 * v3475)
   t78 = (v10148 + v10176)
   t79 = (v10166 - v10176)
   t80 = (v10236 * v10238)
   t81 = (v10240 + v10244)
   t82 = (v10252 - v10248)
   t83 = (v10244 - v10266)
   t84 = (v10240 + v10274)
   t85 = (v10282 * v9099)
   t86 = (v10305 - v10298)
   t87 = (v10298 - v10266)
   t88 = (v10266 + v10290)
   t89 = (v10341 - v10333)
   t90 = (v10325 - v10290)
   t91 = (v10371 + v10363)
   t92 = (v10381 * v10238)
   t93 = (v10383 + v10274)
   t94 = (v10387 - v10290)
   t95 = (v10403 - v10419)
   t96 = (v10411 + v10419)
   t97 = (v10439 + v10431)
   t98 = (v10567 + v10307)
   t99 = (v10773 * v9099)
  t100 = (v10793 - v10781)
  t101 = (v10811 + v10801)
  t102 = (v10855 - v10809)
  t103 = -(v10809)
  t104 = (v10899 + v10923)
  t105 = (v10915 - v10923)
  t106 = (v11077 + v11062)
  t107 = (v11079 + v11081)
  t108 = (v11091 - v11085)
  t109 = (v11103 + v11095)
  t110 = (v11290 * v11273)
  t111 = -(v4200)
  t112 = (v11430 + v11426)
  t113 = (v11446 - v11340)
  t114 = (v11464 + v11456)
  t115 = (v11474 + v11454)
  t116 = -(v11508)
  t117 = (v11524 + v11500)
  t118 = (v11594 + v11592)
  t119 = (v11596 * v11604)
  t120 = (v11628 - v11606)
  t121 = (v11646 + v11644)
  t122 = (v11670 * v11604)
  t123 = -(v11678)
  t124 = (v11692 + v11684)
  t125 = (v11715 - v11085)
  t126 = (v11079 + v11717)
  t127 = (v11733 * v11708)
  t128 = (v11717 + v11062)
  t129 = (v11753 * v4226)
  t130 = (v11759 + v11745)
  t131 = (v11755 + v11745)
  t132 = (v11085 + v11781)
  t133 = (v11793 - v11741)
  t134 = (v11801 - v11741)
  t135 = (v11809 + v11741)
  t136 = (v11825 - v11843)
  t137 = (v11833 + v11843)
  t138 = (v11863 + v11855)
  t139 = (v11920 - v11606)
  t140 = (v11946 + v11944)
  t141 = (v11972 + v11606)
  t142 = (v11996 + v11988)
  t143 = (v12037 + v12029)
  t144 = (v12029 - v12047)
  t145 = (v12059 + v12051)
  t146 = (v12099 + v11678)
  t147 = (v12115 + v12047)
  t148 = (v12139 + v12131)
  t149 = (v12141 + v9538)
  t150 = extract<63:56>(v2048)
  t151 = extract<55:48>(v2048)
  t152 = extract<47:40>(v2048)
  t153 = extract<39:32>(v2048)
  t154 = extract<31:24>(v2048)
  t155 = extract<23:16>(v2048)
  t156 = extract<15:8>(v2048)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2054)
  t165 = extract<55:48>(v2054)
  t166 = extract<47:40>(v2054)
  t167 = extract<39:32>(v2054)
  t168 = extract<31:24>(v2054)
  t169 = extract<23:16>(v2054)
  t170 = extract<15:8>(v2054)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2056)
  t179 = extract<55:48>(v2056)
  t180 = extract<47:40>(v2056)
  t181 = extract<39:32>(v2056)
  t182 = extract<31:24>(v2056)
  t183 = extract<23:16>(v2056)
  t184 = extract<15:8>(v2056)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2053)
  t193 = extract<55:48>(v2053)
  t194 = extract<47:40>(v2053)
  t195 = extract<39:32>(v2053)
  t196 = extract<31:24>(v2053)
  t197 = extract<23:16>(v2053)
  t198 = extract<15:8>(v2053)
  t199 = extract<63:56>(v2055)
  t200 = extract<55:48>(v2055)
  t201 = extract<47:40>(v2055)
  t202 = extract<39:32>(v2055)
  t203 = extract<31:24>(v2055)
  t204 = extract<23:16>(v2055)
  t205 = extract<15:8>(v2055)
  t206 = extract<63:56>(v2057)
  t207 = extract<55:48>(v2057)
  t208 = extract<47:40>(v2057)
  t209 = extract<39:32>(v2057)
  t210 = extract<31:24>(v2057)
  t211 = extract<23:16>(v2057)
  t212 = extract<15:8>(v2057)
  t213 = extract<63:56>(v2403)
  t214 = extract<55:48>(v2403)
  t215 = extract<47:40>(v2403)
  t216 = extract<39:32>(v2403)
  t217 = extract<31:24>(v2403)
  t218 = extract<23:16>(v2403)
  t219 = extract<15:8>(v2403)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v3475)
  t235 = extract<55:48>(v3475)
  t236 = extract<47:40>(v3475)
  t237 = extract<39:32>(v3475)
  t238 = extract<31:24>(v3475)
  t239 = extract<23:16>(v3475)
  t240 = extract<15:8>(v3475)
  t241 = extract<63:56>(v3490)
  t242 = extract<55:48>(v3490)
  t243 = extract<47:40>(v3490)
  t244 = extract<39:32>(v3490)
  t245 = extract<31:24>(v3490)
  t246 = extract<23:16>(v3490)
  t247 = extract<15:8>(v3490)
  t248 = extract<63:56>(v3507)
  t249 = extract<55:48>(v3507)
  t250 = extract<47:40>(v3507)
  t251 = extract<39:32>(v3507)
  t252 = extract<31:24>(v3507)
  t253 = extract<23:16>(v3507)
  t254 = extract<15:8>(v3507)
  t255 = extract<63:56>(v4148)
  t256 = extract<55:48>(v4148)
  t257 = extract<47:40>(v4148)
  t258 = extract<39:32>(v4148)
  t259 = extract<31:24>(v4148)
  t260 = extract<23:16>(v4148)
  t261 = extract<15:8>(v4148)
  t262 = extract<63:56>(v4174)
  t263 = extract<55:48>(v4174)
  t264 = extract<47:40>(v4174)
  t265 = extract<39:32>(v4174)
  t266 = extract<31:24>(v4174)
  t267 = extract<23:16>(v4174)
  t268 = extract<15:8>(v4174)
  t269 = extract<63:56>(v4200)
  t270 = extract<55:48>(v4200)
  t271 = extract<47:40>(v4200)
  t272 = extract<39:32>(v4200)
  t273 = extract<31:24>(v4200)
  t274 = extract<23:16>(v4200)
  t275 = extract<15:8>(v4200)
  t276 = extract<63:56>(v4213)
  t277 = extract<55:48>(v4213)
  t278 = extract<47:40>(v4213)
  t279 = extract<39:32>(v4213)
  t280 = extract<31:24>(v4213)
  t281 = extract<23:16>(v4213)
  t282 = extract<15:8>(v4213)
  t283 = extract<63:56>(v4226)
  t284 = extract<55:48>(v4226)
  t285 = extract<47:40>(v4226)
  t286 = extract<39:32>(v4226)
  t287 = extract<31:24>(v4226)
  t288 = extract<23:16>(v4226)
  t289 = extract<15:8>(v4226)
  t290 = extract<31:0>(v6490)
  t291 = (v6492 - 0xc2f13419)
  t292 = (v6495 + 0xc2f13419)
  t293 = extract<31:24>(v6510)
  t294 = extract<23:16>(v6510)
  t295 = extract<15:8>(v6510)
  t296 = extract<7:0>(v6510)
  t297 = extract<31:0>(v7220)
  t298 = (v7222 - 0x7208d53c)
  t299 = (v7225 + 0x7208d53c)
  t300 = extract<31:24>(v7238)
  t301 = extract<23:16>(v7238)
  t302 = extract<15:8>(v7238)
  t303 = extract<7:0>(v7238)
  t304 = extract<63:56>(v7594)
  t305 = extract<55:48>(v7594)
  t306 = extract<47:40>(v7594)
  t307 = extract<39:32>(v7594)
  t308 = extract<31:24>(v7594)
  t309 = extract<23:16>(v7594)
  t310 = extract<15:8>(v7594)
  t311 = extract<63:56>(v8990)
  t312 = extract<55:48>(v8990)
  t313 = extract<47:40>(v8990)
  t314 = extract<39:32>(v8990)
  t315 = extract<31:24>(v8990)
  t316 = extract<23:16>(v8990)
  t317 = extract<15:8>(v8990)
  t318 = (extract<31:0>(v9041) & extract<31:0>(v8946))
  t319 = extract<63:56>(v9099)
  t320 = extract<55:48>(v9099)
  t321 = extract<47:40>(v9099)
  t322 = extract<39:32>(v9099)
  t323 = extract<31:24>(v9098)
  t324 = extract<23:16>(v9098)
  t325 = extract<15:8>(v9098)
  t326 = extract<63:56>(v9128)
  t327 = extract<55:48>(v9128)
  t328 = extract<47:40>(v9128)
  t329 = extract<39:32>(v9128)
  t330 = extract<31:24>(v9128)
  t331 = extract<23:16>(v9128)
  t332 = extract<15:8>(v9128)
  t333 = extract<63:56>(v9538)
  t334 = extract<55:48>(v9538)
  t335 = extract<47:40>(v9538)
  t336 = extract<39:32>(v9538)
  t337 = extract<31:24>(v9538)
  t338 = extract<23:16>(v9538)
  t339 = extract<15:8>(v9538)
  t340 = extract<63:56>(v9696)
  t341 = extract<55:48>(v9696)
  t342 = extract<47:40>(v9696)
  t343 = extract<39:32>(v9696)
  t344 = extract<31:24>(v9696)
  t345 = extract<23:16>(v9696)
  t346 = extract<15:8>(v9696)
  t347 = extract<63:56>(v9820)
  t348 = extract<55:48>(v9820)
  t349 = extract<47:40>(v9820)
  t350 = extract<39:32>(v9820)
  t351 = extract<31:24>(v9820)
  t352 = extract<23:16>(v9820)
  t353 = extract<15:8>(v9820)
  t354 = extract<63:56>(v10212)
  t355 = extract<55:48>(v10212)
  t356 = extract<47:40>(v10212)
  t357 = extract<39:32>(v10212)
  t358 = extract<31:24>(v10212)
  t359 = extract<23:16>(v10212)
  t360 = extract<15:8>(v10212)
  t361 = extract<63:56>(v10202)
  t362 = extract<55:48>(v10202)
  t363 = extract<47:40>(v10202)
  t364 = extract<39:32>(v10202)
  t365 = extract<31:24>(v10202)
  t366 = extract<23:16>(v10202)
  t367 = extract<15:8>(v10202)
  t368 = extract<63:56>(v10453)
  t369 = extract<55:48>(v10453)
  t370 = extract<47:40>(v10453)
  t371 = extract<39:32>(v10453)
  t372 = extract<31:24>(v10453)
  t373 = extract<23:16>(v10453)
  t374 = extract<15:8>(v10453)
  t375 = extract<63:56>(v10947)
  t376 = extract<55:48>(v10947)
  t377 = extract<47:40>(v10947)
  t378 = extract<39:32>(v10947)
  t379 = extract<31:24>(v10947)
  t380 = extract<23:16>(v10947)
  t381 = extract<15:8>(v10947)
  t382 = extract<63:56>(v11528)
  t383 = extract<55:48>(v11528)
  t384 = extract<47:40>(v11528)
  t385 = extract<39:32>(v11528)
  t386 = extract<31:24>(v11528)
  t387 = extract<23:16>(v11528)
  t388 = extract<15:8>(v11528)
  t389 = extract<63:56>(v11879)
  t390 = extract<55:48>(v11879)
  t391 = extract<47:40>(v11879)
  t392 = extract<39:32>(v11879)
  t393 = extract<31:24>(v11879)
  t394 = extract<23:16>(v11879)
  t395 = extract<15:8>(v11879)
  t396 = extract<63:56>(v12010)
  t397 = extract<55:48>(v12010)
  t398 = extract<47:40>(v12010)
  t399 = extract<39:32>(v12010)
  t400 = extract<31:24>(v12010)
  t401 = extract<23:16>(v12010)
  t402 = extract<15:8>(v12010)
  t403 = extract<7:0>(v12217)
  t404 = (0x2 * extract<7:0>(v12217))
  t405 = (0x3 * extract<7:0>(v12217))
  t406 = (0x4 * extract<7:0>(v12217))
  t407 = (0x5 * extract<7:0>(v12217))
  t408 = (0x6 * extract<7:0>(v12217))
  t409 = (0x7 * extract<7:0>(v12217))
  t410 = (0x8 * extract<7:0>(v12217))
  t411 = (0x9 * extract<7:0>(v12217))
  t412 = (0xa * extract<7:0>(v12217))
  t413 = (0xb * extract<7:0>(v12217))
  t414 = (0xc * extract<7:0>(v12217))
  t415 = (0xd * extract<7:0>(v12217))
  t416 = (0xe * extract<7:0>(v12217))
  t417 = (0xf * extract<7:0>(v12217))
  t418 = (0x10 * extract<7:0>(v12217))
  t419 = (0x11 * extract<7:0>(v12217))
  t420 = (0x12 * extract<7:0>(v12217))
  t421 = (0x13 * extract<7:0>(v12217))
  t422 = (0x14 * extract<7:0>(v12217))
  t423 = (0x15 * extract<7:0>(v12217))
  t424 = (0x16 * extract<7:0>(v12217))
  t425 = (0x17 * extract<7:0>(v12217))
  t426 = (0x18 * extract<7:0>(v12217))
  t427 = (0x19 * extract<7:0>(v12217))
  t428 = (0x1a * extract<7:0>(v12217))
  t429 = (0x1b * extract<7:0>(v12217))
  t430 = (0x1c * extract<7:0>(v12217))
  t431 = (0x1d * extract<7:0>(v12217))
  t432 = (0x1e * extract<7:0>(v12217))
  t433 = (0x1f * extract<7:0>(v12217))
  t434 = (0x20 * extract<7:0>(v12217))
  t435 = (0x21 * extract<7:0>(v12217))
  t436 = (0x22 * extract<7:0>(v12217))
  t437 = (0x23 * extract<7:0>(v12217))
  t438 = (0x24 * extract<7:0>(v12217))
  t439 = (0x25 * extract<7:0>(v12217))
  t440 = (0x26 * extract<7:0>(v12217))
  t441 = (0x27 * extract<7:0>(v12217))
  t442 = (0x28 * extract<7:0>(v12217))
  t443 = (0x29 * extract<7:0>(v12217))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009bc0b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142581560: mov rbp, rsp
    rbp = v2770;

    // 0x14258156f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142581577: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1425815cd: imul rcx, rbx
    rcx = v2871;

    // 0x1425815e5: mov rdx, r10
    rdx = v2792;

    // 0x1425815ef: mov rcx, rdx
    rcx = v2921;

    // 0x1425815f6: mov r11, rdx
    r11 = v2921;

    // 0x14258160a: mov rdi, r10
    rdi = v2792;

    // 0x142581614: mov rcx, rdi
    rcx = v2961;

    // 0x14258161b: mov r9, rdi
    r9 = v2961;

    // 0x142581654: mov rsi, r10
    rsi = v2792;

    // 0x14258165e: mov rcx, rsi
    rcx = v3050;

    // 0x142581665: mov rdi, rsi
    rdi = v3050;

    // 0x142581697: mov rdi, r10
    rdi = v2792;

    // 0x1425816a1: mov rcx, rdi
    rcx = v3128;

    // 0x1425816a8: mov r9, rdi
    r9 = v3128;

    // 0x1425816f7: mov rdx, rax
    rdx = v3244;

    // 0x1425816fa: or rdx, rcx
    rdx = v3215;

    // 0x14258170e: imul rax, rdx
    rax = v3282;

    // 0x14258171f: mov r10, rcx
    r10 = v3290;

    // 0x142581722: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142581737: mov rsi, rax
    rsi = v3302;

    // 0x14258173a: mov rbx, rax
    rbx = v3302;

    // 0x14258173d: xor rsi, rdx
    rsi = v3304;

    // 0x142581744: mov rcx, rsi
    rcx = v3317;

    // 0x14258174b: mov rax, rsi
    rax = v3317;

    // 0x14258175f: mov r9, rbx
    r9 = v3308;

    // 0x142581762: xor r9, rdi
    r9 = v3346;

    // 0x142581769: mov rcx, r9
    rcx = v3357;

    // 0x142581770: mov r11, r9
    r11 = v3357;

    // 0x1425817a2: mov rsi, rbx
    rsi = v3308;

    // 0x1425817a5: xor rsi, rax
    rsi = v3424;

    // 0x1425817ac: mov rcx, rsi
    rcx = v3435;

    // 0x1425817b3: mov rdi, rsi
    rdi = v3435;

    // 0x1425817c4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1425817da: imul rcx, rax
    rcx = t1;

    // 0x1425817e5: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1425817ea: add rax, rcx
    rax = t2;

    // 0x142581830: mov r10, r11
    r10 = v3404;

    // 0x14258185a: mov r9, rbx
    r9 = v3308;

    // 0x14258185d: xor r9, rdi
    r9 = v3641;

    // 0x142581864: mov rcx, r9
    rcx = v3652;

    // 0x14258186b: mov r11, r9
    r11 = v3652;

    // 0x1425818a5: mov rdi, rbx
    rdi = v3308;

    // 0x1425818a8: xor rdi, rdx
    rdi = v3742;

    // 0x1425818af: mov rcx, rdi
    rcx = v3753;

    // 0x1425818b6: mov rsi, rdi
    rsi = v3753;

    // 0x1425818cd: mov r9, rbx
    r9 = v3308;

    // 0x1425818d0: xor r9, rdi
    r9 = v3789;

    // 0x1425818d7: mov rcx, r9
    rcx = v3800;

    // 0x1425818de: mov r11, r9
    r11 = v3800;

    // 0x1425818e5: shr r11, cl
    r11 = v3815;

    // 0x142581916: mov rdi, rbx
    rdi = v3308;

    // 0x142581919: mov r8, rbx
    r8 = v3308;

    // 0x142581923: xor rdi, rsi
    rdi = v3880;

    // 0x14258192a: mov rcx, rdi
    rcx = v3904;

    // 0x142581931: mov r9, rdi
    r9 = v3904;

    // 0x142581945: mov rbx, r11
    rbx = v3840;

    // 0x14258195c: mov r11, rcx
    r11 = v3966;

    // 0x14258196d: mov rdi, r8
    rdi = v3884;

    // 0x142581970: xor rdi, rsi
    rdi = v3986;

    // 0x142581977: mov rcx, rdi
    rcx = v3997;

    // 0x14258197e: mov r9, rdi
    r9 = v3997;

    // 0x1425819ab: mov r13, rsi
    r13 = v4074;

    // 0x1425819d6: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1425819e1: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1425819ed: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1425819fc: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142581a1a: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142581a29: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142581a38: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142581aa8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3729;

    // 0x142581aac: or rsi, rcx
    rsi = v4403;

    // 0x142581aaf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3563;

    // 0x142581ab7: imul rdx, rsi
    rdx = v4414;

    // 0x142581abb: mov r11, rsi
    r11 = v4405;

    // 0x142581ac2: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2842;

    // 0x142581acc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3543;

    // 0x142581ad0: mov r9, qword ptr [rbp - 0x40]
    r9 = v2794;

    // 0x142581ada: mov r13, qword ptr [rbp - 0x20]
    r13 = v2838;

    // 0x142581ade: imul rax, r13
    rax = v4443;

    // 0x142581ae9: mov rdx, r9
    rdx = v4453;

    // 0x142581aec: mov rsi, r9
    rsi = v4453;

    // 0x142581b00: mov r14, qword ptr [rbp - 0x98]
    r14 = v2796;

    // 0x142581b53: mov rdx, rbx
    rdx = v4597;

    // 0x142581b61: imul rbx, r11
    rbx = v4618;

    // 0x142581b6b: imul rax, r13
    rax = v4632;

    // 0x142581bb8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3867;

    // 0x142581bc2: mov rax, rcx
    rax = v4743;

    // 0x142581bd1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3628;

    // 0x142581c01: sub r13, rax
    r13 = v4827;

    // 0x142581c08: add r13, rax
    r13 = v4763;

    // 0x142581c15: mov r10, qword ptr [rbp - 0x90]
    r10 = v3308;

    // 0x142581c1c: mov rsi, r10
    rsi = v4868;

    // 0x142581c1f: xor rsi, r11
    rsi = v4866;

    // 0x142581c26: mov rcx, rsi
    rcx = v4879;

    // 0x142581c2d: mov r8, rsi
    r8 = v4879;

    // 0x142581c41: mov rax, r10
    rax = v4868;

    // 0x142581c44: xor rax, rdi
    rax = v4908;

    // 0x142581c4b: mov rcx, rax
    rcx = v4919;

    // 0x142581c52: mov rdx, rax
    rdx = v4919;

    // 0x142581c6d: mov rdi, rdx
    rdi = v4966;

    // 0x142581c87: mov rsi, r10
    rsi = v4868;

    // 0x142581c8a: xor rsi, rdx
    rsi = v4988;

    // 0x142581c91: mov rcx, rsi
    rcx = v4999;

    // 0x142581c98: mov r8, rsi
    r8 = v4999;

    // 0x142581cd4: mov rdx, r10
    rdx = v4868;

    // 0x142581cd7: xor rdx, rax
    rdx = v5082;

    // 0x142581cde: mov rcx, rdx
    rcx = v5093;

    // 0x142581ce5: mov rsi, rdx
    rsi = v5093;

    // 0x142581cec: shr rsi, cl
    rsi = v5108;

    // 0x142581d1f: mov rsi, r10
    rsi = v4868;

    // 0x142581d22: mov rax, r10
    rax = v4868;

    // 0x142581d25: xor rax, r8
    rax = v5172;

    // 0x142581d2c: mov rcx, rax
    rcx = v5185;

    // 0x142581d33: mov rdx, rax
    rdx = v5185;

    // 0x142581d40: mov r10, rdx
    r10 = v5214;

    // 0x142581d4d: mov rdx, rsi
    rdx = v5174;

    // 0x142581d50: mov rdi, rsi
    rdi = v5174;

    // 0x142581d53: xor rdx, rax
    rdx = v5223;

    // 0x142581d5a: mov rcx, rdx
    rcx = v5236;

    // 0x142581d61: mov rsi, rdx
    rsi = v5236;

    // 0x142581d9c: mov rdx, rdi
    rdx = v5227;

    // 0x142581d9f: xor rdx, rax
    rdx = v5316;

    // 0x142581da6: mov rcx, rdx
    rcx = v5327;

    // 0x142581dad: mov rsi, rdx
    rsi = v5327;

    // 0x142581dc1: mov r11, qword ptr [rbp - 0x30]
    r11 = v4477;

    // 0x142581e06: mov rsi, rdi
    rsi = v5227;

    // 0x142581e09: xor rsi, rax
    rsi = v5439;

    // 0x142581e10: mov rcx, rsi
    rcx = v5450;

    // 0x142581e17: mov r8, rsi
    r8 = v5450;

    // 0x142581e21: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4706;

    // 0x142581e25: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4640;

    // 0x142581e62: mov r15, rax
    r15 = v5564;

    // 0x142581e6c: sub r9, r13
    r9 = v5571;

    // 0x142581e76: mov rdx, r11
    rdx = v5596;

    // 0x142581e80: mov rax, rdx
    rax = v5602;

    // 0x142581e83: sub rax, r13
    rax = v5610;

    // 0x142581e91: mov r14, qword ptr [rbp - 0x88]
    r14 = v4385;

    // 0x142581e9c: add rcx, r9
    rcx = v5622;

    // 0x142581e9f: sub rax, r9
    rax = v5612;

    // 0x142581eac: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2796;

    // 0x142581ebd: mov rsi, r12
    rsi = v4697;

    // 0x142581ec0: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4161;

    // 0x142581eeb: mov r9, qword ptr [rbp - 0x18]
    r9 = v4405;

    // 0x142581eef: imul rdi, r9
    rdi = v5696;

    // 0x142581ef6: mov r13, qword ptr [rbp - 0x20]
    r13 = v2838;

    // 0x142581efa: imul rax, r13
    rax = v5644;

    // 0x142581f02: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4657;

    // 0x142581f09: mov rax, rdi
    rax = v5747;

    // 0x142581f0f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4743;

    // 0x142581f24: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4502;

    // 0x142581f3f: sub rsi, rcx
    rsi = v5786;

    // 0x142581f47: add rsi, rcx
    rsi = v5761;

    // 0x142581f4e: sub rax, rsi
    rax = v5825;

    // 0x142581f51: sub rdx, rsi
    rdx = v5602;

    // 0x142581f54: lea rcx, [rsi + rbp]
    rcx = v2782;

    // 0x142581f60: add rcx, rax
    rcx = v5847;

    // 0x142581f63: sub rdx, rax
    rdx = v5837;

    // 0x142581f7a: mov rsi, r13
    rsi = v5730;

    // 0x142581f7d: imul rdx, r13
    rdx = v5867;

    // 0x142581f81: mov r8, r9
    r8 = v5716;

    // 0x142581f84: imul rax, r9
    rax = v5885;

    // 0x142581f99: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4805;

    // 0x142581fa0: mov r9, qword ptr [rbp - 0x70]
    r9 = v3563;

    // 0x142581fa8: imul rcx, r8
    rcx = v5938;

    // 0x142581fac: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2842;

    // 0x142581fb6: mov r14, qword ptr [rbp - 0x40]
    r14 = v2794;

    // 0x142581fc0: imul rax, r13
    rax = v5954;

    // 0x142581fd5: mov rax, qword ptr [rax + rdx]
    rax = v5905;

    // 0x142581fdd: mov rcx, r12
    rcx = v6007;

    // 0x142581fe3: imul rcx, r8
    rcx = v6011;

    // 0x142581fe7: mov r13, r8
    r13 = v5899;

    // 0x142581fea: mov rdx, r11
    rdx = v5596;

    // 0x142581ff6: imul rdx, rsi
    rdx = v6043;

    // 0x142581ffa: mov r8, rsi
    r8 = v5893;

    // 0x14258200d: mov rcx, r9
    rcx = v5936;

    // 0x142582016: imul rcx, r13
    rcx = v6071;

    // 0x142582023: mov rsi, r8
    rsi = v6055;

    // 0x142582026: imul rax, r8
    rax = v6091;

    // 0x142582037: mov r15, qword ptr [rax + r10]
    r15 = v5905;

    // 0x14258203b: mov r9, r12
    r9 = v6007;

    // 0x142582041: imul r9, r13
    r9 = v6135;

    // 0x142582068: imul r8, rsi
    r8 = v6182;

    // 0x14258206c: mov r11, rsi
    r11 = v6115;

    // 0x142582120: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4213;

    // 0x142582127: mov ecx, r15d
    rcx = t3;

    // 0x14258212a: sub ecx, r12d
    rcx = t4;

    // 0x14258212d: mov r13, r11
    r13 = v6194;

    // 0x142582130: imul ecx, r13d
    rcx = t4;

    // 0x142582134: add ecx, r12d
    rcx = t5;

    // 0x142582145: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5984;

    // 0x142582149: mov rcx, qword ptr [rax + rcx]
    rcx = v5905;

    // 0x142582157: mov rdi, rcx
    rdi = v6530;

    // 0x14258216b: mov r9, rdi
    r9 = v6569;

    // 0x1425821a4: mov rcx, r11
    rcx = v6654;

    // 0x1425821aa: mov r14, qword ptr [rbp - 0x18]
    r14 = v4405;

    // 0x1425821ae: imul rcx, r14
    rcx = v6658;

    // 0x1425821c2: imul rdi, r13
    rdi = v6690;

    // 0x1425821d3: mov rcx, qword ptr [rcx + r10]
    rcx = v5905;

    // 0x1425821de: mov rax, rcx
    rax = v6706;

    // 0x1425821f1: mov r8, rax
    r8 = v6743;

    // 0x14258221b: mov rax, r11
    rax = v6654;

    // 0x142582225: imul rax, r14
    rax = v6828;

    // 0x142582229: mov rcx, rax
    rcx = v6847;

    // 0x14258223d: mov r12, qword ptr [rbp - 0x98]
    r12 = v2796;

    // 0x14258225e: imul rcx, r13
    rcx = v6901;

    // 0x14258231b: mov rbx, r15
    rbx = v6490;

    // 0x14258231e: mov ecx, ebx
    rcx = t6;

    // 0x142582320: sub ecx, eax
    rcx = t7;

    // 0x142582322: imul ecx, r13d
    rcx = t7;

    // 0x142582326: add ecx, eax
    rcx = t8;

    // 0x14258232e: mov r9, qword ptr [rbp - 0x28]
    r9 = v4743;

    // 0x142582332: mov rax, r9
    rax = v7254;

    // 0x142582335: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4827;

    // 0x142582347: mov rdi, r12
    rdi = v6866;

    // 0x14258234d: mov r14, qword ptr [rbp - 0x68]
    r14 = v4502;

    // 0x142582354: sub rcx, rax
    rcx = v7277;

    // 0x142582364: mov r10, qword ptr [rbp - 0x48]
    r10 = v4785;

    // 0x14258236c: add rdx, rax
    rdx = v7260;

    // 0x14258237c: mov rcx, r14
    rcx = v7275;

    // 0x14258237f: mov r12, r14
    r12 = v7275;

    // 0x142582382: sub rcx, rdx
    rcx = v7326;

    // 0x142582388: mov rax, rsi
    rax = v7258;

    // 0x14258238b: mov r15, qword ptr [rbp - 0x180]
    r15 = v5564;

    // 0x142582396: sub rax, rdx
    rax = v7350;

    // 0x142582399: add rdx, rbp
    rdx = v2782;

    // 0x1425823a0: mov r8, qword ptr [rbp - 0x88]
    r8 = v4385;

    // 0x1425823ab: add rdx, rax
    rdx = v7370;

    // 0x1425823b2: sub rcx, rax
    rcx = v7338;

    // 0x1425823cf: mov rdx, qword ptr [rbp - 0x188]
    rdx = v5656;

    // 0x142582400: mov r11, rdi
    r11 = v7266;

    // 0x142582417: add rax, rcx
    rax = v7423;

    // 0x142582429: add rcx, rdi
    rcx = v7504;

    // 0x14258243d: mov rdx, rbx
    rdx = v7220;

    // 0x142582440: sub rdx, rax
    rdx = t9;

    // 0x142582443: sub rdx, rcx
    rdx = v7544;

    // 0x142582446: mov rsi, rdx
    rsi = v7552;

    // 0x142582453: add rdx, rsi
    rdx = t10;

    // 0x142582456: add rax, rcx
    rax = v7534;

    // 0x142582466: imul rdx, r13
    rdx = v7564;

    // 0x14258246a: add rcx, rdx
    rcx = t11;

    // 0x14258248b: mov rcx, r9
    rcx = v7254;

    // 0x14258248e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5786;

    // 0x14258249d: mov rdx, r12
    rdx = v7328;

    // 0x1425824a0: sub rdx, rcx
    rdx = v7644;

    // 0x1425824a6: mov rsi, rdx
    rsi = v7646;

    // 0x1425824bd: add rcx, rax
    rcx = v7681;

    // 0x1425824c0: sub rdx, rax
    rdx = v7673;

    // 0x1425824c3: mov rax, rdi
    rax = v7640;

    // 0x1425824c6: sub rax, rcx
    rax = v7701;

    // 0x1425824c9: add rcx, rbp
    rcx = v2782;

    // 0x1425824d4: add rcx, rax
    rcx = v7719;

    // 0x1425824db: sub rdx, rax
    rdx = v7693;

    // 0x1425824eb: mov r8, rax
    r8 = v7760;

    // 0x1425824f3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3300;

    // 0x1425824fa: mov r9, rdx
    r9 = v7772;

    // 0x14258250e: mov rdi, r15
    rdi = v7797;

    // 0x14258251c: mov rcx, rsi
    rcx = v7810;

    // 0x142582531: add rcx, rax
    rcx = v7823;

    // 0x142582534: mov r12, rcx
    r12 = v7838;

    // 0x142582537: add rcx, rdi
    rcx = v7803;

    // 0x14258253a: imul r14, r13
    r14 = v7413;

    // 0x142582545: imul r8, r13
    r8 = v7768;

    // 0x142582590: mov rbx, rdi
    rbx = v7895;

    // 0x1425825ea: mov rax, qword ptr [rbp - 0xa0]
    rax = v3300;

    // 0x142582600: mov rax, rdi
    rax = v7895;

    // 0x142582614: mov r9, qword ptr [rbp - 0x10]
    r9 = v6819;

    // 0x142582618: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6847;

    // 0x142582627: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6909;

    // 0x14258262b: mov r14d, dword ptr [rbp - 0x13c]
    r14 = t8;

    // 0x142582697: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4578;

    // 0x1425826a5: imul r13, qword ptr [rbp - 0x20]
    r13 = v8400;

    // 0x1425826b4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3308;

    // 0x1425826bb: mov rdx, rsi
    rdx = v8414;

    // 0x1425826be: xor rdx, rax
    rdx = v8412;

    // 0x1425826c5: mov rcx, rdx
    rcx = v8425;

    // 0x1425826cc: mov rdi, rdx
    rdi = v8425;

    // 0x1425826f2: mov rdx, rsi
    rdx = v8414;

    // 0x1425826f5: mov r8, rsi
    r8 = v8414;

    // 0x1425826f8: xor rdx, rax
    rdx = v8483;

    // 0x1425826ff: mov rcx, rdx
    rcx = v8496;

    // 0x142582706: mov rsi, rdx
    rsi = v8496;

    // 0x142582734: mov rcx, rsi
    rcx = v8536;

    // 0x142582737: sub rcx, rax
    rcx = v8568;

    // 0x14258274c: add rdi, rax
    rdi = v8564;

    // 0x142582759: mov rdx, r8
    rdx = v8487;

    // 0x14258275c: xor rdx, rax
    rdx = v8600;

    // 0x142582763: mov rcx, rdx
    rcx = v8611;

    // 0x14258276a: mov rsi, rdx
    rsi = v8611;

    // 0x142582789: mov r9, rdi
    r9 = v8592;

    // 0x14258278f: mov r15, qword ptr [rbp - 0x88]
    r15 = v4385;

    // 0x14258279a: mov rax, rsi
    rax = v8651;

    // 0x14258279d: sub rax, rdi
    rax = v8685;

    // 0x1425827a0: sub rax, r9
    rax = v8687;

    // 0x1425827ad: mov r11, qword ptr [rbp - 0x148]
    r11 = v4174;

    // 0x1425827b4: mov rsi, r11
    rsi = v8705;

    // 0x1425827b7: xor rsi, rdx
    rsi = t12;

    // 0x1425827ba: imul rsi, rdx
    rsi = t13;

    // 0x1425827be: mov rcx, rsi
    rcx = v8716;

    // 0x1425827c1: shr rcx, 0x3c
    rcx = t14;

    // 0x1425827c5: mov rbx, rsi
    rbx = v8716;

    // 0x1425827c8: shr rbx, 0x20
    rbx = t15;

    // 0x1425827cc: shr rbx, cl
    rbx = t16;

    // 0x1425827dc: xor rbx, rsi
    rbx = t17;

    // 0x1425827df: imul rbx, rdx
    rbx = t18;

    // 0x1425827ed: mov rsi, r11
    rsi = v8705;

    // 0x1425827f0: xor rsi, rdx
    rsi = t19;

    // 0x1425827f3: imul rsi, rdx
    rsi = t20;

    // 0x1425827f7: mov rcx, rsi
    rcx = v8777;

    // 0x1425827fa: shr rcx, 0x3c
    rcx = t21;

    // 0x1425827fe: mov rax, rsi
    rax = v8777;

    // 0x142582801: shr rax, 0x20
    rax = t22;

    // 0x142582805: shr rax, cl
    rax = t23;

    // 0x142582808: xor rax, rsi
    rax = t24;

    // 0x14258280b: imul rax, rdx
    rax = t25;

    // 0x14258280f: xor rax, rbx
    rax = t26;

    // 0x14258281c: mov rsi, r11
    rsi = v8705;

    // 0x14258281f: xor rsi, rdx
    rsi = t27;

    // 0x142582822: imul rsi, rdx
    rsi = t28;

    // 0x142582826: mov rcx, rsi
    rcx = v8835;

    // 0x142582829: shr rcx, 0x3c
    rcx = t29;

    // 0x14258282d: mov r8, rsi
    r8 = v8835;

    // 0x142582830: shr r8, 0x20
    r8 = t30;

    // 0x142582834: shr r8, cl
    r8 = t31;

    // 0x142582841: xor rcx, rax
    rcx = t32;

    // 0x142582844: xor r8, rsi
    r8 = t33;

    // 0x142582847: imul r8, rdx
    r8 = t34;

    // 0x14258284b: xor r8, rbx
    r8 = t35;

    // 0x142582858: xor r10, r8
    r10 = t36;

    // 0x142582862: mov rax, qword ptr [rbp - 0x50]
    rax = v5154;

    // 0x142582873: or r10, rcx
    r10 = t37;

    // 0x142582876: sete dl
    rdx = t38;

    // 0x142582883: mov rsi, r11
    rsi = v8705;

    // 0x142582886: xor rsi, rax
    rsi = t39;

    // 0x142582889: imul rsi, rax
    rsi = t40;

    // 0x14258288d: mov rcx, rsi
    rcx = v8959;

    // 0x142582890: shr rcx, 0x3c
    rcx = t41;

    // 0x142582894: mov r8, rsi
    r8 = v8959;

    // 0x142582897: shr r8, 0x20
    r8 = t42;

    // 0x14258289b: shr r8, cl
    r8 = t43;

    // 0x14258289e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7384;

    // 0x1425828a2: mov r15, qword ptr [rbp - 0x60]
    r15 = v7594;

    // 0x1425828a6: mov r12, qword ptr [rbp - 0xd0]
    r12 = v7856;

    // 0x1425828b1: xor r8, rsi
    r8 = t44;

    // 0x1425828b4: imul r8, rax
    r8 = t45;

    // 0x1425828b8: xor r8, rbx
    r8 = t46;

    // 0x1425828c7: xor r15, r8
    r15 = t47;

    // 0x1425828ca: sete cl
    rcx = t48;

    // 0x1425828cd: mov r12, rcx
    r12 = v9039;

    // 0x1425828da: mov rax, r11
    rax = v8705;

    // 0x1425828dd: xor rax, rsi
    rax = t49;

    // 0x1425828e0: imul rax, rsi
    rax = t50;

    // 0x1425828e4: mov rcx, rax
    rcx = v9054;

    // 0x1425828e7: shr rcx, 0x3c
    rcx = t51;

    // 0x1425828eb: mov r8, rax
    r8 = v9054;

    // 0x1425828ee: shr r8, 0x20
    r8 = t52;

    // 0x1425828f2: shr r8, cl
    r8 = t53;

    // 0x1425828f5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7731;

    // 0x1425828f9: mov r11, qword ptr [rbp - 0x78]
    r11 = v7871;

    // 0x142582901: and r12d, edx
    r12 = t54;

    // 0x142582908: xor r8, rax
    r8 = t55;

    // 0x14258290b: imul r8, rsi
    r8 = t56;

    // 0x14258290f: xor r8, rbx
    r8 = t57;

    // 0x142582919: sub r8, rdi
    r8 = v9128;

    // 0x14258291c: sub r8, r9
    r8 = v9146;

    // 0x14258291f: sub r8, r14
    r8 = v9154;

    // 0x14258292c: add rax, r8
    rax = t58;

    // 0x142582939: mov r8, qword ptr [rbp - 0x90]
    r8 = v3308;

    // 0x142582940: xor r8, rsi
    r8 = v9180;

    // 0x142582947: mov rcx, r8
    rcx = v9191;

    // 0x14258294e: mov rdx, r8
    rdx = v9191;

    // 0x14258296d: imul rax, r12
    rax = t59;

    // 0x142582971: mov rcx, rdx
    rcx = v9231;

    // 0x142582974: sub rcx, rdi
    rcx = v9253;

    // 0x142582977: sub rcx, r9
    rcx = v9255;

    // 0x14258297a: sub rcx, r14
    rcx = v9263;

    // 0x14258297d: sub rcx, rax
    rcx = t60;

    // 0x14258298a: add rsi, rcx
    rsi = t61;

    // 0x14258298d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5546;

    // 0x1425829a7: add rbx, rax
    rbx = v9249;

    // 0x1425829aa: add rbx, rsi
    rbx = v9325;

    // 0x1425829b7: mov r13, qword ptr [rbp - 0x168]
    r13 = v2792;

    // 0x1425829c5: mov rcx, r13
    rcx = v9352;

    // 0x1425829cc: mov rdx, r13
    rdx = v9352;

    // 0x1425829e0: sub rcx, rbx
    rcx = t62;

    // 0x1425829f8: mov rbx, rdx
    rbx = v9402;

    // 0x1425829fb: sub rbx, rdi
    rbx = v9420;

    // 0x1425829fe: sub rbx, r9
    rbx = v9422;

    // 0x142582a01: sub rbx, r14
    rbx = v9430;

    // 0x142582a04: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v9383;

    // 0x142582a0c: sub rbx, rax
    rbx = t63;

    // 0x142582a0f: sub rbx, rsi
    rbx = v9450;

    // 0x142582a12: sub rbx, rcx
    rbx = t64;

    // 0x142582a1f: add r9, rbx
    r9 = t65;

    // 0x142582a22: add rdi, qword ptr [rbp - 0x160]
    rdi = v4135;

    // 0x142582a29: add rdi, r8
    rdi = v9484;

    // 0x142582a2c: add rdi, rax
    rdi = t66;

    // 0x142582a2f: add rdi, rsi
    rdi = v9500;

    // 0x142582a32: add rdi, rcx
    rdi = t67;

    // 0x142582a3f: add rax, rdi
    rax = t68;

    // 0x142582a4a: add rax, r9
    rax = v9526;

    // 0x142582a51: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4706;

    // 0x142582a55: add rbx, qword ptr [rbp - 0x110]
    rbx = t69;

    // 0x142582a66: imul r14, qword ptr [rbp - 0x150]
    r14 = t70;

    // 0x142582a71: or r15, r10
    r15 = t71;

    // 0x142582a74: setne r13b
    r13 = t72;

    // 0x142582a78: mov rax, qword ptr [rbp - 0x100]
    rax = v5303;

    // 0x142582a86: mov r11, qword ptr [rbp - 0x38]
    r11 = v5529;

    // 0x142582a9c: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3300;

    // 0x142582aa3: sub rax, r12
    rax = v9609;

    // 0x142582ac4: mov r8, qword ptr [rbp - 0x128]
    r8 = v4200;

    // 0x142582acb: sub rdx, r8
    rdx = t73;

    // 0x142582ad8: mov r10, qword ptr [rbp - 0x90]
    r10 = v3308;

    // 0x142582adf: mov rdi, r10
    rdi = v9654;

    // 0x142582ae2: xor rdi, rsi
    rdi = v9652;

    // 0x142582ae9: mov rcx, rdi
    rcx = v9665;

    // 0x142582af0: mov rax, rdi
    rax = v9665;

    // 0x142582b04: add rcx, rdx
    rcx = t74;

    // 0x142582b07: mov r9, rcx
    r9 = v9696;

    // 0x142582b22: mov rsi, r10
    rsi = v9654;

    // 0x142582b25: xor rsi, rdx
    rsi = v9728;

    // 0x142582b2c: mov rcx, rsi
    rcx = v9739;

    // 0x142582b33: mov rdi, rsi
    rdi = v9739;

    // 0x142582b62: mov rax, qword ptr [rbp - 0x28]
    rax = v4743;

    // 0x142582b66: mov rdx, rax
    rdx = v9801;

    // 0x142582b74: add rdx, r8
    rdx = v9642;

    // 0x142582b7b: sub rcx, rdx
    rcx = t75;

    // 0x142582b88: add rdx, rcx
    rdx = t76;

    // 0x142582b99: mov rcx, rax
    rcx = v9801;

    // 0x142582ba7: mov rax, qword ptr [rbp - 0x20]
    rax = v8536;

    // 0x142582bab: sub rax, rsi
    rax = v9884;

    // 0x142582bbb: mov rax, qword ptr [rbp - 0x48]
    rax = v4785;

    // 0x142582bbf: mov r9, qword ptr [rbp - 0x138]
    r9 = v4074;

    // 0x142582bc6: or r9, rax
    r9 = v9906;

    // 0x142582bf0: sub rdi, r8
    rdi = v9954;

    // 0x142582c23: add rdx, r12
    rdx = v10015;

    // 0x142582c32: or r11, rcx
    r11 = v9600;

    // 0x142582c59: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8910;

    // 0x142582c62: mov r10, qword ptr [rbp - 0x30]
    r10 = v9299;

    // 0x142582c77: imul rsi, qword ptr [rbp - 0x150]
    rsi = t77;

    // 0x142582c7f: add r14, r13
    r14 = v9569;

    // 0x142582c82: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3507;

    // 0x142582c89: sub rax, r13
    rax = v10156;

    // 0x142582c8c: sub rsi, r13
    rsi = v10144;

    // 0x142582c8f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3215;

    // 0x142582c96: imul rax, r11
    rax = v10158;

    // 0x142582c9a: add r14, rax
    r14 = t78;

    // 0x142582c9d: sub rsi, rax
    rsi = t79;

    // 0x142582ca0: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3244;

    // 0x142582cab: add rsi, r14
    rsi = v10180;

    // 0x142582cae: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x142582cb5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9538;

    // 0x142582cca: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4148;

    // 0x142582cd1: imul rdi, rdx
    rdi = t80;

    // 0x142582cdf: lea rsi, [rdi + r8]
    rsi = t81;

    // 0x142582ce3: imul rsi, r9
    rsi = v10246;

    // 0x142582cf1: sub r9, rsi
    r9 = t82;

    // 0x142582cf8: add r9, rsi
    r9 = v10248;

    // 0x142582cfb: sub r8, r9
    r8 = t83;

    // 0x142582cfe: add rdi, r8
    rdi = t84;

    // 0x142582d01: imul rdi, qword ptr [rbp - 0x18]
    rdi = t85;

    // 0x142582d10: mov r15, qword ptr [rbp - 0x98]
    r15 = v2796;

    // 0x142582d1a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4174;

    // 0x142582d21: sub rcx, r14
    rcx = t86;

    // 0x142582d31: sub r14, r9
    r14 = t87;

    // 0x142582d34: add r9, rdi
    r9 = t88;

    // 0x142582d41: sub r13, r9
    r13 = t89;

    // 0x142582d48: sub r14, rdi
    r14 = t90;

    // 0x142582d4b: sub r14, r13
    r14 = v10355;

    // 0x142582d58: add rax, r14
    rax = t91;

    // 0x142582d65: imul r14, rdx
    r14 = t92;

    // 0x142582d69: add r14, r8
    r14 = t93;

    // 0x142582d6c: sub r14, rdi
    r14 = t94;

    // 0x142582d6f: sub r14, r13
    r14 = v10395;

    // 0x142582d72: add r13, r9
    r13 = v10333;

    // 0x142582d75: imul rax, r11
    rax = v10373;

    // 0x142582d79: sub r14, rax
    r14 = t95;

    // 0x142582d7c: add r13, rax
    r13 = t96;

    // 0x142582d89: add rax, r13
    rax = t97;

    // 0x142582d90: add rax, r14
    rax = v10441;

    // 0x142582d93: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2673;

    // 0x142582d9e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10049;

    // 0x142582da9: or rdx, qword ptr [rbp - 0x28]
    rdx = v10476;

    // 0x142582db1: mov rax, qword ptr [rbp - 0x168]
    rax = v2792;

    // 0x142582db8: mov r9, qword ptr [rbp - 0x198]
    r9 = v4187;

    // 0x142582dbf: sub rax, r9
    rax = v10501;

    // 0x142582dc2: imul rax, rdx
    rax = v10505;

    // 0x142582dc6: add rax, r9
    rax = v10513;

    // 0x142582dd7: mov r8, qword ptr [rbp - 0x40]
    r8 = v2794;

    // 0x142582de3: add rax, r8
    rax = v10538;

    // 0x142582df7: add rax, rcx
    rax = t98;

    // 0x142582e08: or rdx, rbx
    rdx = v10196;

    // 0x142582e0f: add rsi, rdx
    rsi = v10604;

    // 0x142582e35: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9926;

    // 0x142582e3c: mov r10, qword ptr [rbp - 0x78]
    r10 = v9964;

    // 0x142582e44: sub rax, rdi
    rax = v10629;

    // 0x142582e47: sub rsi, rdi
    rsi = v10635;

    // 0x142582e54: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3300;

    // 0x142582e5f: sub rdx, rdi
    rdx = v10665;

    // 0x142582e65: mov r14, qword ptr [rbp - 0x88]
    r14 = v4385;

    // 0x142582e70: sub rax, r11
    rax = v10645;

    // 0x142582e73: sub rax, rdi
    rax = v10691;

    // 0x142582e83: mov rax, qword ptr [rbp - 0x120]
    rax = v4657;

    // 0x142582e8a: sub rax, r11
    rax = v10717;

    // 0x142582e8d: sub rax, rcx
    rax = v10719;

    // 0x142582e90: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9941;

    // 0x142582e97: add rcx, r10
    rcx = v10641;

    // 0x142582e9a: sub rax, r10
    rax = v10727;

    // 0x142582e9d: sub rsi, r11
    rsi = v10653;

    // 0x142582ea5: sub rax, rdi
    rax = v10745;

    // 0x142582ea8: sub rax, r8
    rax = v10765;

    // 0x142582eab: imul rax, qword ptr [rbp - 0x18]
    rax = t99;

    // 0x142582eb0: sub rsi, rdi
    rsi = v10753;

    // 0x142582eb3: sub rsi, r8
    rsi = v10785;

    // 0x142582eb6: sub rsi, rax
    rsi = t100;

    // 0x142582eb9: mov r10, rax
    r10 = v10781;

    // 0x142582ec6: add rax, rsi
    rax = t101;

    // 0x142582ec9: add rcx, rdi
    rcx = v10687;

    // 0x142582ecc: sub rdx, rdi
    rdx = v10669;

    // 0x142582ecf: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8372;

    // 0x142582ed3: sub rsi, rcx
    rsi = v10837;

    // 0x142582ed6: add rcx, r8
    rcx = v10761;

    // 0x142582ed9: sub rsi, r8
    rsi = v10839;

    // 0x142582edc: sub rdx, r8
    rdx = v10829;

    // 0x142582edf: add rcx, r10
    rcx = v10809;

    // 0x142582ee2: sub rsi, r10
    rsi = t102;

    // 0x142582ee5: sub rdx, r10
    rdx = t103;

    // 0x142582eed: add rcx, rax
    rcx = v10871;

    // 0x142582ef0: sub rsi, rax
    rsi = v10879;

    // 0x142582ef3: sub rdx, rax
    rdx = v10887;

    // 0x142582ef6: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v10907;

    // 0x142582efe: add rcx, rsi
    rcx = t104;

    // 0x142582f01: sub rdx, rsi
    rdx = t105;

    // 0x142582f08: add rdx, rcx
    rdx = v10927;

    // 0x142582f1c: add rax, r9
    rax = v10966;

    // 0x142582f29: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4161;

    // 0x142582f37: imul rax, qword ptr [rbp - 0x38]
    rax = v10984;

    // 0x142582f61: mov rax, qword ptr [rbp - 0x10]
    rax = v9979;

    // 0x142582f69: add rax, qword ptr [rbp - 0x100]
    rax = v9805;

    // 0x142582f70: mov rdi, rax
    rdi = v11050;

    // 0x142582f85: mov rax, qword ptr [rbp - 0x158]
    rax = v4226;

    // 0x142582f8c: lea rbx, [rax + rcx]
    rbx = t106;

    // 0x142582f9a: lea r9, [rbx + rax]
    r9 = t107;

    // 0x142582f9e: imul r9, qword ptr [rbp - 0x138]
    r9 = v11083;

    // 0x142582fb4: sub rax, r9
    rax = t108;

    // 0x142582fc1: add r15, rax
    r15 = t109;

    // 0x142582fc4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9994;

    // 0x142582fc8: add rdx, qword ptr [rbp - 0xf8]
    rdx = v9869;

    // 0x142582fd3: mov r13, rdx
    r13 = v11115;

    // 0x142582fd9: mov rax, r14
    rax = v10685;

    // 0x142582fe0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8651;

    // 0x142582fe7: sub rcx, rdx
    rcx = v11150;

    // 0x142582fea: sub rcx, r13
    rcx = v11152;

    // 0x142582ffa: mov rdx, rdi
    rdx = v11058;

    // 0x142583004: mov r11, rdi
    r11 = v11191;

    // 0x14258300b: sub r12, qword ptr [rbp - 0x60]
    r12 = v10011;

    // 0x14258300f: mov rcx, r12
    rcx = v11205;

    // 0x14258301a: mov rax, qword ptr [rbp - 0x50]
    rax = v8910;

    // 0x142583026: sub r12, rcx
    r12 = v11205;

    // 0x142583033: add rcx, r12
    rcx = v11248;

    // 0x14258303e: or rax, qword ptr [rbp - 0x18]
    rax = v9099;

    // 0x142583042: mov r10, qword ptr [rbp - 0x110]
    r10 = v9696;

    // 0x142583049: sub r10, rdx
    r10 = v11280;

    // 0x14258304c: sub r10, r11
    r10 = v11282;

    // 0x142583059: mov r8, qword ptr [rbp - 0x90]
    r8 = v3308;

    // 0x142583060: mov rsi, r8
    rsi = v11300;

    // 0x142583063: xor rsi, rcx
    rsi = v11298;

    // 0x14258306a: mov rcx, rsi
    rcx = v11311;

    // 0x142583071: mov rdx, rsi
    rdx = v11311;

    // 0x142583078: shr rdx, cl
    rdx = v11326;

    // 0x14258307b: imul r10, rax
    r10 = t110;

    // 0x142583089: xor r8, rcx
    r8 = v11344;

    // 0x142583090: mov rcx, r8
    rcx = v11353;

    // 0x142583097: mov rax, r8
    rax = v11353;

    // 0x1425830e1: sub rdi, qword ptr [rbp - 0x128]
    rdi = t111;

    // 0x1425830e8: add rdi, rax
    rdi = t112;

    // 0x1425830eb: sub rdi, r11
    rdi = v11438;

    // 0x1425830ee: lea rax, [r11 + r10]
    rax = v11340;

    // 0x1425830f2: sub rdi, r10
    rdi = t113;

    // 0x1425830ff: add rcx, rdi
    rcx = t114;

    // 0x142583102: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9820;

    // 0x142583106: add rdx, rax
    rdx = t115;

    // 0x142583109: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11058;

    // 0x14258310d: add rsi, rax
    rsi = v11454;

    // 0x142583110: mov r8, qword ptr [rbp - 0x30]
    r8 = v9299;

    // 0x142583118: add rdx, rcx
    rdx = v11476;

    // 0x14258311b: add rsi, rcx
    rsi = v11486;

    // 0x14258311e: neg rsi
    rsi = t116;

    // 0x142583121: imul rsi, qword ptr [rbp - 0x170]
    rsi = v11516;

    // 0x142583129: add rsi, rdx
    rsi = t117;

    // 0x14258312c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x14258313a: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3526;

    // 0x142583148: mov rax, qword ptr [rbp - 0xf0]
    rax = v9128;

    // 0x14258314f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11115;

    // 0x142583153: sub rax, rsi
    rax = v11562;

    // 0x142583156: sub rax, r13
    rax = v11566;

    // 0x142583159: mov r11, r14
    r11 = v11236;

    // 0x14258315c: sub rax, r14
    rax = v11574;

    // 0x14258315f: mov rcx, rax
    rcx = v11584;

    // 0x14258316c: add rax, rcx
    rax = t118;

    // 0x14258316f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9099;

    // 0x142583173: imul rax, rdx
    rax = t119;

    // 0x142583177: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9231;

    // 0x14258317e: sub rcx, rsi
    rcx = v11610;

    // 0x142583181: sub rcx, r13
    rcx = v11612;

    // 0x142583184: sub rcx, r14
    rcx = v11620;

    // 0x142583187: sub rcx, rax
    rcx = t120;

    // 0x14258318a: mov rsi, rcx
    rsi = v11636;

    // 0x142583197: add rcx, rsi
    rcx = t121;

    // 0x14258319e: sub r12, qword ptr [rbp - 0x40]
    r12 = v11240;

    // 0x1425831ac: add rdi, r12
    rdi = v11668;

    // 0x1425831af: imul rdi, rdx
    rdi = t122;

    // 0x1425831b3: mov rsi, rdx
    rsi = v11604;

    // 0x1425831b6: sub r12, rdi
    r12 = t123;

    // 0x1425831c3: add r10, r12
    r10 = t124;

    // 0x1425831c6: mov rdx, r8
    rdx = v11494;

    // 0x1425831cd: or rdx, rsi
    rdx = v11682;

    // 0x1425831da: sub rsi, r9
    rsi = t125;

    // 0x1425831dd: add rbx, rsi
    rbx = t126;

    // 0x1425831e0: sub rbx, r15
    rbx = v11725;

    // 0x1425831e3: imul rbx, rdx
    rbx = t127;

    // 0x1425831e7: add rsi, qword ptr [rbp - 0x38]
    rsi = t128;

    // 0x1425831f5: imul rdx, qword ptr [rbp - 0x158]
    rdx = t129;

    // 0x1425831fd: mov r8, qword ptr [rbp - 0x128]
    r8 = v4200;

    // 0x142583204: add r8, rsi
    r8 = t130;

    // 0x142583207: add rdx, rsi
    rdx = t131;

    // 0x142583214: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4161;

    // 0x14258321f: add r9, rsi
    r9 = t132;

    // 0x142583222: sub r8, r15
    r8 = v11761;

    // 0x142583225: sub rdx, r15
    rdx = v11769;

    // 0x142583228: add r9, r15
    r9 = v11785;

    // 0x14258322b: sub r8, rbx
    r8 = t133;

    // 0x14258322e: sub rdx, rbx
    rdx = t134;

    // 0x142583231: add r9, rbx
    r9 = t135;

    // 0x142583234: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3215;

    // 0x14258323b: imul r8, rbx
    r8 = v11817;

    // 0x14258323f: sub rdx, r8
    rdx = t136;

    // 0x142583242: add r9, r8
    r9 = t137;

    // 0x14258324f: add rsi, r9
    rsi = t138;

    // 0x142583252: mov r9, qword ptr [rbp - 0x130]
    r9 = v3244;

    // 0x14258325d: add rsi, rdx
    rsi = v11865;

    // 0x142583260: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x14258326e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9402;

    // 0x142583275: mov r8, qword ptr [rbp - 0x20]
    r8 = v11115;

    // 0x142583279: sub rdx, r8
    rdx = v11900;

    // 0x14258327c: sub rdx, r13
    rdx = v11904;

    // 0x14258327f: sub rdx, r11
    rdx = v11912;

    // 0x142583282: sub rdx, rax
    rdx = t139;

    // 0x142583285: sub rdx, rcx
    rdx = v11928;

    // 0x142583288: mov rsi, rdx
    rsi = v11936;

    // 0x142583295: add rdx, rsi
    rdx = t140;

    // 0x142583298: add r8, qword ptr [rbp - 0x160]
    r8 = v4135;

    // 0x14258329f: add r8, r13
    r8 = v11956;

    // 0x1425832a2: add r8, r11
    r8 = v11964;

    // 0x1425832a5: add r8, rax
    r8 = t141;

    // 0x1425832a8: add r8, rcx
    r8 = v11980;

    // 0x1425832b5: add rax, r8
    rax = t142;

    // 0x1425832bc: add rax, rdx
    rax = v11998;

    // 0x1425832c6: sub r12, r10
    r12 = v11684;

    // 0x1425832d3: add rax, r12
    rax = t143;

    // 0x1425832d6: imul rax, rbx
    rax = v12039;

    // 0x1425832da: sub r12, rax
    r12 = t144;

    // 0x1425832e7: add rcx, r12
    rcx = t145;

    // 0x1425832ee: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10069;

    // 0x1425832f2: add rdx, r14
    rdx = v11779;

    // 0x1425832f5: add rdx, qword ptr [rbp - 0x60]
    rdx = v12075;

    // 0x1425832f9: add rdx, qword ptr [rbp - 0x28]
    rdx = v12083;

    // 0x1425832fd: add rdx, qword ptr [rbp - 0x40]
    rdx = v12091;

    // 0x142583301: add rdx, rdi
    rdx = t146;

    // 0x142583304: add rdx, r10
    rdx = v12107;

    // 0x142583307: add rdx, rax
    rdx = t147;

    // 0x14258330a: add rdx, rcx
    rdx = v12123;

    // 0x142583317: add rax, rdx
    rax = t148;

    // 0x14258331a: add rax, qword ptr [rbp - 0x68]
    rax = t149;

    // 0x14258331e: mov r12, r15
    r12 = v11887;

    // 0x142583328: pop rbp
    rbp = v2057;

    // 0x1404215f8: mov rsp, r12
    rsp = v12157;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10202;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10453;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10517;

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
    r9 = v10608;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10947;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11012;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11528;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11549;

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
    rdx = v11879;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140421608: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee77 = t157;
    *(uint8_t*)0x7fff001fee76 = t158;
    *(uint8_t*)0x7fff001fee75 = t159;
    *(uint8_t*)0x7fff001fee74 = t160;
    *(uint8_t*)0x7fff001fee73 = t161;
    *(uint8_t*)0x7fff001fee72 = t162;
    *(uint8_t*)0x7fff001fee71 = t163;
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
    *(uint8_t*)0x7fff001fee97 = t164;
    *(uint8_t*)0x7fff001fee96 = t165;
    *(uint8_t*)0x7fff001fee95 = t166;
    *(uint8_t*)0x7fff001fee94 = t167;
    *(uint8_t*)0x7fff001fee93 = t168;
    *(uint8_t*)0x7fff001fee92 = t169;
    *(uint8_t*)0x7fff001fee91 = t170;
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
    *(uint8_t*)0x7fff001feecf = t171;
    *(uint8_t*)0x7fff001feece = t172;
    *(uint8_t*)0x7fff001feecd = t173;
    *(uint8_t*)0x7fff001feecc = t174;
    *(uint8_t*)0x7fff001feecb = t175;
    *(uint8_t*)0x7fff001feeca = t176;
    *(uint8_t*)0x7fff001feec9 = t177;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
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
    *(uint8_t*)0x7fff001fef2f = t185;
    *(uint8_t*)0x7fff001fef2e = t186;
    *(uint8_t*)0x7fff001fef2d = t187;
    *(uint8_t*)0x7fff001fef2c = t188;
    *(uint8_t*)0x7fff001fef2b = t189;
    *(uint8_t*)0x7fff001fef2a = t190;
    *(uint8_t*)0x7fff001fef29 = t191;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t192;
    *(uint8_t*)0x7fff001fef3e = t193;
    *(uint8_t*)0x7fff001fef3d = t194;
    *(uint8_t*)0x7fff001fef3c = t195;
    *(uint8_t*)0x7fff001fef3b = t196;
    *(uint8_t*)0x7fff001fef3a = t197;
    *(uint8_t*)0x7fff001fef39 = t198;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t213;
    *(uint8_t*)0x7fff001fef96 = t214;
    *(uint8_t*)0x7fff001fef95 = t215;
    *(uint8_t*)0x7fff001fef94 = t216;
    *(uint8_t*)0x7fff001fef93 = t217;
    *(uint8_t*)0x7fff001fef92 = t218;
    *(uint8_t*)0x7fff001fef91 = t219;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t220;
    *(uint8_t*)0x7fff001fef9e = t221;
    *(uint8_t*)0x7fff001fef9d = t222;
    *(uint8_t*)0x7fff001fef9c = t223;
    *(uint8_t*)0x7fff001fef9b = t224;
    *(uint8_t*)0x7fff001fef9a = t225;
    *(uint8_t*)0x7fff001fef99 = t226;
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
    *(uint8_t*)0x7fff001fefb7 = t227;
    *(uint8_t*)0x7fff001fefb6 = t228;
    *(uint8_t*)0x7fff001fefb5 = t229;
    *(uint8_t*)0x7fff001fefb4 = t230;
    *(uint8_t*)0x7fff001fefb3 = t231;
    *(uint8_t*)0x7fff001fefb2 = t232;
    *(uint8_t*)0x7fff001fefb1 = t233;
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

    // 0x1403b30d5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009bc1c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009bc2d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14258155f: push rbp
    *(uint8_t*)0x7fff001fee37 = t206;
    *(uint8_t*)0x7fff001fee36 = t207;
    *(uint8_t*)0x7fff001fee35 = t208;
    *(uint8_t*)0x7fff001fee34 = t209;
    *(uint8_t*)0x7fff001fee33 = t210;
    *(uint8_t*)0x7fff001fee32 = t211;
    *(uint8_t*)0x7fff001fee31 = t212;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142581596: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc16bc27c74f1d15;

    // 0x142581599: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1425815a9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc16bc27c74f1d16;

    // 0x1425815b9: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2842;

    // 0x1425815d4: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x14258164d: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x142581679: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v2997;

    // 0x1425816cf: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xcd;
    *(uint8_t*)0x7fff001fed9e = 0x6e;
    *(uint8_t*)0x7fff001fed9d = 0xb3;
    *(uint8_t*)0x7fff001fed9c = 0x52;
    *(uint8_t*)0x7fff001fed9b = 0x52;
    *(uint8_t*)0x7fff001fed9a = 0x2b;
    *(uint8_t*)0x7fff001fed99 = 0x47;
    *(uint64_t*)0x7fff001fed98 = v2796;

    // 0x1425816d6: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x1425816dc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3215;

    // 0x1425816f0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3244;

    // 0x1425816fd: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3264;

    // 0x1425817c9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t234;
    *(uint8_t*)0x7fff001fece6 = t235;
    *(uint8_t*)0x7fff001fece5 = t236;
    *(uint8_t*)0x7fff001fece4 = t237;
    *(uint8_t*)0x7fff001fece3 = t238;
    *(uint8_t*)0x7fff001fece2 = t239;
    *(uint8_t*)0x7fff001fece1 = t240;
    *(uint64_t*)0x7fff001fece0 = v3475;

    // 0x1425817de: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t241;
    *(uint8_t*)0x7fff001fed26 = t242;
    *(uint8_t*)0x7fff001fed25 = t243;
    *(uint8_t*)0x7fff001fed24 = t244;
    *(uint8_t*)0x7fff001fed23 = t245;
    *(uint8_t*)0x7fff001fed22 = t246;
    *(uint8_t*)0x7fff001fed21 = t247;
    *(uint64_t*)0x7fff001fed20 = v3490;

    // 0x1425817ed: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t248;
    *(uint8_t*)0x7fff001fec96 = t249;
    *(uint8_t*)0x7fff001fec95 = t250;
    *(uint8_t*)0x7fff001fec94 = t251;
    *(uint8_t*)0x7fff001fec93 = t252;
    *(uint8_t*)0x7fff001fec92 = t253;
    *(uint8_t*)0x7fff001fec91 = t254;
    *(uint64_t*)0x7fff001fec90 = v3507;

    // 0x1425817fd: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3526;

    // 0x142581811: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3543;

    // 0x14258181c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3563;

    // 0x142581833: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v3404;

    // 0x14258184c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3628;

    // 0x142581897: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3729;

    // 0x142581908: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3867;

    // 0x14258191c: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3308;

    // 0x142581948: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v3840;

    // 0x14258195f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3966;

    // 0x1425819ae: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v4074;

    // 0x1425819d0: cmp di, bx
    *(bytes<0>*)<sym> = 0x800b;

    // 0x1425819da: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0xcf;
    *(uint8_t*)0x7fff001fecd6 = 0x33;
    *(uint8_t*)0x7fff001fecd5 = 0x64;
    *(uint8_t*)0x7fff001fecd4 = 0xd0;
    *(uint8_t*)0x7fff001fecd3 = 0xc2;
    *(uint8_t*)0x7fff001fecd2 = 0x83;
    *(uint8_t*)0x7fff001fecd1 = 0xad;
    *(uint64_t*)0x7fff001fecd0 = v4135;

    // 0x1425819e6: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t255;
    *(uint8_t*)0x7fff001feca6 = t256;
    *(uint8_t*)0x7fff001feca5 = t257;
    *(uint8_t*)0x7fff001feca4 = t258;
    *(uint8_t*)0x7fff001feca3 = t259;
    *(uint8_t*)0x7fff001feca2 = t260;
    *(uint8_t*)0x7fff001feca1 = t261;
    *(uint64_t*)0x7fff001feca0 = v4148;

    // 0x1425819f5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v4161;

    // 0x142581a04: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t262;
    *(uint8_t*)0x7fff001fecee = t263;
    *(uint8_t*)0x7fff001feced = t264;
    *(uint8_t*)0x7fff001fecec = t265;
    *(uint8_t*)0x7fff001feceb = t266;
    *(uint8_t*)0x7fff001fecea = t267;
    *(uint8_t*)0x7fff001fece9 = t268;
    *(uint64_t*)0x7fff001fece8 = v4174;

    // 0x142581a13: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4187;

    // 0x142581a22: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t269;
    *(uint8_t*)0x7fff001fed0e = t270;
    *(uint8_t*)0x7fff001fed0d = t271;
    *(uint8_t*)0x7fff001fed0c = t272;
    *(uint8_t*)0x7fff001fed0b = t273;
    *(uint8_t*)0x7fff001fed0a = t274;
    *(uint8_t*)0x7fff001fed09 = t275;
    *(uint64_t*)0x7fff001fed08 = v4200;

    // 0x142581a31: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t276;
    *(uint8_t*)0x7fff001fed66 = t277;
    *(uint8_t*)0x7fff001fed65 = t278;
    *(uint8_t*)0x7fff001fed64 = t279;
    *(uint8_t*)0x7fff001fed63 = t280;
    *(uint8_t*)0x7fff001fed62 = t281;
    *(uint8_t*)0x7fff001fed61 = t282;
    *(uint64_t*)0x7fff001fed60 = v4213;

    // 0x142581a40: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t283;
    *(uint8_t*)0x7fff001fecde = t284;
    *(uint8_t*)0x7fff001fecdd = t285;
    *(uint8_t*)0x7fff001fecdc = t286;
    *(uint8_t*)0x7fff001fecdb = t287;
    *(uint8_t*)0x7fff001fecda = t288;
    *(uint8_t*)0x7fff001fecd9 = t289;
    *(uint64_t*)0x7fff001fecd8 = v4226;

    // 0x142581a51: mov qword ptr [rdi + r14], r9
    *(uint8_t*)0x7fff001fecbf = t283;
    *(uint8_t*)0x7fff001fecbe = t284;
    *(uint8_t*)0x7fff001fecbd = t285;
    *(uint8_t*)0x7fff001fecbc = t286;
    *(uint8_t*)0x7fff001fecbb = t287;
    *(uint8_t*)0x7fff001fecba = t288;
    *(uint8_t*)0x7fff001fecb9 = t289;
    *(uint64_t*)0x7fff001fecb8 = v4226;

    // 0x142581a55: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3300;

    // 0x142581a73: cmp di, bx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x142581a94: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142581aa1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4385;

    // 0x142581abe: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4405;

    // 0x142581ae5: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4477;

    // 0x142581b0d: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4502;

    // 0x142581b49: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4578;

    // 0x142581b56: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v4597;

    // 0x142581b6f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4640;

    // 0x142581b80: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xd6;
    *(uint8_t*)0x7fff001fed16 = 0x79;
    *(uint8_t*)0x7fff001fed15 = 0x13;
    *(uint8_t*)0x7fff001fed14 = 0x48;
    *(uint8_t*)0x7fff001fed13 = 0xf8;
    *(uint8_t*)0x7fff001fed12 = 0x9b;
    *(uint8_t*)0x7fff001fed11 = 0xc7;
    *(uint64_t*)0x7fff001fed10 = v4657;

    // 0x142581b8a: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x142581bab: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4706;

    // 0x142581bbe: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4743;

    // 0x142581bcb: test r10, r10
    *(bytes<0>*)<sym> = v3708;

    // 0x142581bd7: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4785;

    // 0x142581be8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4805;

    // 0x142581bfd: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4827;

    // 0x142581cac: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4977;

    // 0x142581d03: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x135f1819998784af;

    // 0x142581d11: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5154;

    // 0x142581d8b: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5303;

    // 0x142581dc5: mov word ptr [rcx + r11], r15w
    *(uint16_t*)0x7fff001fecb8 = 0x2702;

    // 0x142581dd4: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v5265;

    // 0x142581ded: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5410;

    // 0x142581e29: mov qword ptr [rdi + rbx], rcx
    *(uint64_t*)0x7fff001fecb8 = v5479;

    // 0x142581e43: cmp r8, rax
    *(bytes<0>*)<sym> = 0x189bd24396ff489d;

    // 0x142581e49: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5529;

    // 0x142581e57: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5546;

    // 0x142581e65: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5564;

    // 0x142581eb6: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x1e;
    *(uint8_t*)0x7fff001fecae = 0x1;
    *(uint8_t*)0x7fff001fecad = 0xa6;
    *(uint8_t*)0x7fff001fecac = 0x74;
    *(uint8_t*)0x7fff001fecab = 0x19;
    *(uint8_t*)0x7fff001fecaa = 0x98;
    *(uint8_t*)0x7fff001feca9 = 0xd3;
    *(uint64_t*)0x7fff001feca8 = v5656;

    // 0x142581efe: mov qword ptr [rax + rcx], r8
    *(uint64_t*)0x7fff001fecb8 = v5722;

    // 0x142581f38: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v5786;

    // 0x142581f8b: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fecbf = 0x36;
    *(uint8_t*)0x7fff001fecbe = 0x77;
    *(uint8_t*)0x7fff001fecbd = 0x53;
    *(uint8_t*)0x7fff001fecbc = 0x79;
    *(uint8_t*)0x7fff001fecbb = 0xd7;
    *(uint8_t*)0x7fff001fecba = 0x83;
    *(uint8_t*)0x7fff001fecb9 = 0xd9;
    *(uint64_t*)0x7fff001fecb8 = v5905;

    // 0x142581fc7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5984;

    // 0x1425820b6: cmp si, r14w
    *(bytes<0>*)<sym> = 0xedfc;

    // 0x1425820be: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0xed13;

    // 0x1425820e6: cmp ax, di
    *(bytes<0>*)<sym> = 0x2ae6;

    // 0x1425820ec: cmp r14w, ax
    *(bytes<0>*)<sym> = 0xabf5;

    // 0x1425820fd: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x2bf5;

    // 0x142582127: mov ecx, r15d
    *(bytes<0>*)<sym> = t290;

    // 0x14258212a: sub ecx, r12d
    *(bytes<0>*)<sym> = t291;

    // 0x142582134: add ecx, r12d
    *(bytes<0>*)<sym> = t292;

    // 0x142582137: mov dword ptr [r8 + rax], ecx
    *(uint8_t*)0x7fff001ff033 = t293;
    *(uint8_t*)0x7fff001ff032 = t294;
    *(uint8_t*)0x7fff001ff031 = t295;
    *(uint8_t*)0x7fff001ff030 = t296;
    *(uint32_t*)0x7fff001ff030 = v6510;

    // 0x142582161: cmp esi, 4
    *(bytes<0>*)<sym> = 0x3d90a;

    // 0x14258217c: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0xde75e;

    // 0x1425821e7: cmp r10d, 4
    *(bytes<0>*)<sym> = 0x3d90a;

    // 0x142582202: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0xde75e;

    // 0x142582221: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6819;

    // 0x14258222c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xc9;
    *(uint8_t*)0x7fff001fed76 = 0x89;
    *(uint8_t*)0x7fff001fed75 = 0x2c;
    *(uint8_t*)0x7fff001fed74 = 0x85;
    *(uint8_t*)0x7fff001fed73 = 0x28;
    *(uint8_t*)0x7fff001fed72 = 0x9c;
    *(uint8_t*)0x7fff001fed71 = 0x14;
    *(uint64_t*)0x7fff001fed70 = v6847;

    // 0x142582262: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6909;

    // 0x14258229c: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x590a;

    // 0x1425822a5: cmp di, r10w
    *(bytes<0>*)<sym> = 0xeffc;

    // 0x1425822d2: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x2f07;

    // 0x1425822e0: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x2f07;

    // 0x1425822ea: cmp bx, r14w
    *(bytes<0>*)<sym> = 0xe9f4;

    // 0x14258231e: mov ecx, ebx
    *(bytes<0>*)<sym> = t297;

    // 0x142582320: sub ecx, eax
    *(bytes<0>*)<sym> = t298;

    // 0x142582326: add ecx, eax
    *(bytes<0>*)<sym> = t299;

    // 0x142582328: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = t300;
    *(uint8_t*)0x7fff001fecf6 = t301;
    *(uint8_t*)0x7fff001fecf5 = t302;
    *(uint8_t*)0x7fff001fecf4 = t303;
    *(uint32_t*)0x7fff001fecf4 = v7238;

    // 0x1425823ae: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7384;

    // 0x14258246d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t304;
    *(uint8_t*)0x7fff001fedd6 = t305;
    *(uint8_t*)0x7fff001fedd5 = t306;
    *(uint8_t*)0x7fff001fedd4 = t307;
    *(uint8_t*)0x7fff001fedd3 = t308;
    *(uint8_t*)0x7fff001fedd2 = t309;
    *(uint8_t*)0x7fff001fedd1 = t310;
    *(uint64_t*)0x7fff001fedd0 = v7594;

    // 0x1425824d7: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7731;

    // 0x14258252a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7823;

    // 0x14258253e: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x2;
    *(uint64_t*)0x7fff001fed60 = v7856;

    // 0x142582549: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v7871;

    // 0x1425825aa: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425825b1: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x224c961;

    // 0x142582609: cmp qword ptr [rbp - 0xc8], r12
    *(bytes<0>*)<sym> = v7823;

    // 0x142582622: cmp rdi, r12
    *(bytes<0>*)<sym> = v7895;

    // 0x142582632: mov dword ptr [rdx + r9], r14d
    *(uint8_t*)0x7fff001ff02b = t300;
    *(uint8_t*)0x7fff001ff02a = t301;
    *(uint8_t*)0x7fff001ff029 = t302;
    *(uint8_t*)0x7fff001ff028 = t303;
    *(uint32_t*)0x7fff001ff028 = v7238;

    // 0x14258264c: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258265b: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142582670: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x36f71f1;

    // 0x142582693: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xd7;
    *(uint8_t*)0x7fff001fedc6 = 0x1d;
    *(uint8_t*)0x7fff001fedc5 = 0xbd;
    *(uint8_t*)0x7fff001fedc4 = 0xc7;
    *(uint8_t*)0x7fff001fedc3 = 0xc6;
    *(uint8_t*)0x7fff001fedc2 = 0x24;
    *(uint8_t*)0x7fff001fedc1 = 0xc9;
    *(uint64_t*)0x7fff001fedc0 = v8372;

    // 0x1425826e4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8465;

    // 0x14258271e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8536;

    // 0x142582782: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x3;
    *(uint8_t*)0x7fff001fed2e = 0xf2;
    *(uint8_t*)0x7fff001fed2d = 0xd8;
    *(uint8_t*)0x7fff001fed2c = 0xf7;
    *(uint8_t*)0x7fff001fed2b = 0xee;
    *(uint8_t*)0x7fff001fed2a = 0xd2;
    *(uint8_t*)0x7fff001fed29 = 0x9f;
    *(uint64_t*)0x7fff001fed28 = v8651;

    // 0x142582869: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8910;

    // 0x1425828ad: mov qword ptr [r12 + rcx], r15
    *(uint8_t*)0x7fff001ff027 = t311;
    *(uint8_t*)0x7fff001ff026 = t312;
    *(uint8_t*)0x7fff001ff025 = t313;
    *(uint8_t*)0x7fff001ff024 = t314;
    *(uint8_t*)0x7fff001ff023 = t315;
    *(uint8_t*)0x7fff001ff022 = t316;
    *(uint8_t*)0x7fff001ff021 = t317;
    *(uint64_t*)0x7fff001ff020 = v8990;

    // 0x1425828fd: mov qword ptr [r11 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xbd;
    *(uint8_t*)0x7fff001ff00c = 0xc7;
    *(uint8_t*)0x7fff001ff00b = 0xc6;
    *(uint8_t*)0x7fff001ff00a = 0x24;
    *(uint8_t*)0x7fff001ff009 = 0xc9;
    *(uint64_t*)0x7fff001ff008 = v8900;

    // 0x142582901: and r12d, edx
    *(bytes<0>*)<sym> = t318;

    // 0x142582904: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t319;
    *(uint8_t*)0x7fff001fee1e = t320;
    *(uint8_t*)0x7fff001fee1d = t321;
    *(uint8_t*)0x7fff001fee1c = t322;
    *(uint8_t*)0x7fff001fee1b = t323;
    *(uint8_t*)0x7fff001fee1a = t324;
    *(uint8_t*)0x7fff001fee19 = t325;
    *(uint64_t*)0x7fff001fee18 = v9099;

    // 0x142582912: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t326;
    *(uint8_t*)0x7fff001fed46 = t327;
    *(uint8_t*)0x7fff001fed45 = t328;
    *(uint8_t*)0x7fff001fed44 = t329;
    *(uint8_t*)0x7fff001fed43 = t330;
    *(uint8_t*)0x7fff001fed42 = t331;
    *(uint8_t*)0x7fff001fed41 = t332;
    *(uint64_t*)0x7fff001fed40 = v9128;

    // 0x142582966: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xb9;
    *(uint8_t*)0x7fff001fed4e = 0xc;
    *(uint8_t*)0x7fff001fed4d = 0x39;
    *(uint8_t*)0x7fff001fed4c = 0xca;
    *(uint8_t*)0x7fff001fed4b = 0x95;
    *(uint8_t*)0x7fff001fed4a = 0x8d;
    *(uint8_t*)0x7fff001fed49 = 0x31;
    *(uint64_t*)0x7fff001fed48 = v9231;

    // 0x142582997: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9299;

    // 0x1425829f1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x10;
    *(uint8_t*)0x7fff001fed1e = 0x49;
    *(uint8_t*)0x7fff001fed1d = 0x8d;
    *(uint8_t*)0x7fff001fed1c = 0xf6;
    *(uint8_t*)0x7fff001fed1b = 0xf5;
    *(uint8_t*)0x7fff001fed1a = 0x9d;
    *(uint8_t*)0x7fff001fed19 = 0x39;
    *(uint64_t*)0x7fff001fed18 = v9402;

    // 0x142582a4d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t333;
    *(uint8_t*)0x7fff001fedce = t334;
    *(uint8_t*)0x7fff001fedcd = t335;
    *(uint8_t*)0x7fff001fedcc = t336;
    *(uint8_t*)0x7fff001fedcb = t337;
    *(uint8_t*)0x7fff001fedca = t338;
    *(uint8_t*)0x7fff001fedc9 = t339;
    *(uint64_t*)0x7fff001fedc8 = v9538;

    // 0x142582b0a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t340;
    *(uint8_t*)0x7fff001fed26 = t341;
    *(uint8_t*)0x7fff001fed25 = t342;
    *(uint8_t*)0x7fff001fed24 = t343;
    *(uint8_t*)0x7fff001fed23 = t344;
    *(uint8_t*)0x7fff001fed22 = t345;
    *(uint8_t*)0x7fff001fed21 = t346;
    *(uint64_t*)0x7fff001fed20 = v9696;

    // 0x142582b6d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9805;

    // 0x142582b77: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t347;
    *(uint8_t*)0x7fff001fedb6 = t348;
    *(uint8_t*)0x7fff001fedb5 = t349;
    *(uint8_t*)0x7fff001fedb4 = t350;
    *(uint8_t*)0x7fff001fedb3 = t351;
    *(uint8_t*)0x7fff001fedb2 = t352;
    *(uint8_t*)0x7fff001fedb1 = t353;
    *(uint64_t*)0x7fff001fedb0 = v9820;

    // 0x142582ba0: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9869;

    // 0x142582bc9: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9908;

    // 0x142582bd4: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9926;

    // 0x142582bdf: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9941;

    // 0x142582bf7: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9964;

    // 0x142582bff: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9979;

    // 0x142582c07: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9994;

    // 0x142582c2a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10025;

    // 0x142582c35: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v10049;

    // 0x142582c47: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10069;

    // 0x142582c51: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10086;

    // 0x142582cb9: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t354;
    *(uint8_t*)0x7fff001fee46 = t355;
    *(uint8_t*)0x7fff001fee45 = t356;
    *(uint8_t*)0x7fff001fee44 = t357;
    *(uint8_t*)0x7fff001fee43 = t358;
    *(uint8_t*)0x7fff001fee42 = t359;
    *(uint8_t*)0x7fff001fee41 = t360;
    *(uint64_t*)0x7fff001fee40 = v10212;

    // 0x142582cbc: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
    *(uint64_t*)0x7fff001fee48 = v10202;

    // 0x142582d9a: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
    *(uint64_t*)0x7fff001fee70 = v10453;

    // 0x142582dad: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10483;

    // 0x142582dc9: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10517;

    // 0x142582de6: mov qword ptr [r13 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10548;

    // 0x142582e12: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v10608;

    // 0x142582f0b: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t375;
    *(uint8_t*)0x7fff001fef36 = t376;
    *(uint8_t*)0x7fff001fef35 = t377;
    *(uint8_t*)0x7fff001fef34 = t378;
    *(uint8_t*)0x7fff001fef33 = t379;
    *(uint8_t*)0x7fff001fef32 = t380;
    *(uint8_t*)0x7fff001fef31 = t381;
    *(uint64_t*)0x7fff001fef30 = v10947;

    // 0x142582f5a: mov qword ptr [r13 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11012;

    // 0x142582f65: add qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t347;
    *(uint8_t*)0x7fff001fedb6 = t348;
    *(uint8_t*)0x7fff001fedb5 = t349;
    *(uint8_t*)0x7fff001fedb4 = t350;
    *(uint8_t*)0x7fff001fedb3 = t351;
    *(uint8_t*)0x7fff001fedb2 = t352;
    *(uint8_t*)0x7fff001fedb1 = t353;
    *(uint64_t*)0x7fff001fedb0 = v9820;

    // 0x142582f81: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xce;
    *(uint8_t*)0x7fff001fedfe = 0xd1;
    *(uint8_t*)0x7fff001fedfd = 0x3d;
    *(uint8_t*)0x7fff001fedfc = 0x9f;
    *(uint8_t*)0x7fff001fedfb = 0xc5;
    *(uint8_t*)0x7fff001fedfa = 0x47;
    *(uint8_t*)0x7fff001fedf9 = 0xc0;
    *(uint64_t*)0x7fff001fedf8 = v11062;

    // 0x142582fcf: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11115;

    // 0x142582ffd: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11058;

    // 0x142583016: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11215;

    // 0x14258303a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11258;

    // 0x142583133: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
    *(uint64_t*)0x7fff001fef60 = v11528;

    // 0x142583141: mov qword ptr [rcx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11549;

    // 0x142583267: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
    *(uint64_t*)0x7fff001fefb0 = v11879;

    // 0x1425832bf: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t396;
    *(uint8_t*)0x7fff001fefde = t397;
    *(uint8_t*)0x7fff001fefdd = t398;
    *(uint8_t*)0x7fff001fefdc = t399;
    *(uint8_t*)0x7fff001fefdb = t400;
    *(uint8_t*)0x7fff001fefda = t401;
    *(uint8_t*)0x7fff001fefd9 = t402;
    *(uint64_t*)0x7fff001fefd8 = v12010;

    // 0x1404215fb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x140421600;

    // 0x140421608: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x14042160c;

    // 0xd71dbdc7c624c961: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t403;
    *(uint8_t*)0xd71dbdc7c624c961 = t403;

    // 0xd71dbdc7c624c963: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t404;
    *(uint8_t*)0xd71dbdc7c624c961 = t404;

    // 0xd71dbdc7c624c965: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t405;
    *(uint8_t*)0xd71dbdc7c624c961 = t405;

    // 0xd71dbdc7c624c967: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t406;
    *(uint8_t*)0xd71dbdc7c624c961 = t406;

    // 0xd71dbdc7c624c969: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t407;
    *(uint8_t*)0xd71dbdc7c624c961 = t407;

    // 0xd71dbdc7c624c96b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t408;
    *(uint8_t*)0xd71dbdc7c624c961 = t408;

    // 0xd71dbdc7c624c96d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t409;
    *(uint8_t*)0xd71dbdc7c624c961 = t409;

    // 0xd71dbdc7c624c96f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t410;
    *(uint8_t*)0xd71dbdc7c624c961 = t410;

    // 0xd71dbdc7c624c971: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t411;
    *(uint8_t*)0xd71dbdc7c624c961 = t411;

    // 0xd71dbdc7c624c973: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t412;
    *(uint8_t*)0xd71dbdc7c624c961 = t412;

    // 0xd71dbdc7c624c975: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t413;
    *(uint8_t*)0xd71dbdc7c624c961 = t413;

    // 0xd71dbdc7c624c977: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t414;
    *(uint8_t*)0xd71dbdc7c624c961 = t414;

    // 0xd71dbdc7c624c979: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t415;
    *(uint8_t*)0xd71dbdc7c624c961 = t415;

    // 0xd71dbdc7c624c97b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t416;
    *(uint8_t*)0xd71dbdc7c624c961 = t416;

    // 0xd71dbdc7c624c97d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t417;
    *(uint8_t*)0xd71dbdc7c624c961 = t417;

    // 0xd71dbdc7c624c97f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t418;
    *(uint8_t*)0xd71dbdc7c624c961 = t418;

    // 0xd71dbdc7c624c981: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t419;
    *(uint8_t*)0xd71dbdc7c624c961 = t419;

    // 0xd71dbdc7c624c983: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t420;
    *(uint8_t*)0xd71dbdc7c624c961 = t420;

    // 0xd71dbdc7c624c985: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t421;
    *(uint8_t*)0xd71dbdc7c624c961 = t421;

    // 0xd71dbdc7c624c987: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t422;
    *(uint8_t*)0xd71dbdc7c624c961 = t422;

    // 0xd71dbdc7c624c989: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t423;
    *(uint8_t*)0xd71dbdc7c624c961 = t423;

    // 0xd71dbdc7c624c98b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t424;
    *(uint8_t*)0xd71dbdc7c624c961 = t424;

    // 0xd71dbdc7c624c98d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t425;
    *(uint8_t*)0xd71dbdc7c624c961 = t425;

    // 0xd71dbdc7c624c98f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t426;
    *(uint8_t*)0xd71dbdc7c624c961 = t426;

    // 0xd71dbdc7c624c991: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t427;
    *(uint8_t*)0xd71dbdc7c624c961 = t427;

    // 0xd71dbdc7c624c993: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t428;
    *(uint8_t*)0xd71dbdc7c624c961 = t428;

    // 0xd71dbdc7c624c995: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t429;
    *(uint8_t*)0xd71dbdc7c624c961 = t429;

    // 0xd71dbdc7c624c997: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t430;
    *(uint8_t*)0xd71dbdc7c624c961 = t430;

    // 0xd71dbdc7c624c999: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t431;
    *(uint8_t*)0xd71dbdc7c624c961 = t431;

    // 0xd71dbdc7c624c99b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t432;
    *(uint8_t*)0xd71dbdc7c624c961 = t432;

    // 0xd71dbdc7c624c99d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t433;
    *(uint8_t*)0xd71dbdc7c624c961 = t433;

    // 0xd71dbdc7c624c99f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t434;
    *(uint8_t*)0xd71dbdc7c624c961 = t434;

    // 0xd71dbdc7c624c9a1: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t435;
    *(uint8_t*)0xd71dbdc7c624c961 = t435;

    // 0xd71dbdc7c624c9a3: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t436;
    *(uint8_t*)0xd71dbdc7c624c961 = t436;

    // 0xd71dbdc7c624c9a5: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t437;
    *(uint8_t*)0xd71dbdc7c624c961 = t437;

    // 0xd71dbdc7c624c9a7: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t438;
    *(uint8_t*)0xd71dbdc7c624c961 = t438;

    // 0xd71dbdc7c624c9a9: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t439;
    *(uint8_t*)0xd71dbdc7c624c961 = t439;

    // 0xd71dbdc7c624c9ab: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t440;
    *(uint8_t*)0xd71dbdc7c624c961 = t440;

    // 0xd71dbdc7c624c9ad: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t441;
    *(uint8_t*)0xd71dbdc7c624c961 = t441;

    // 0xd71dbdc7c624c9af: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t442;
    *(uint8_t*)0xd71dbdc7c624c961 = t442;

    // 0xd71dbdc7c624c9b1: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t443;
    *(uint8_t*)0xd71dbdc7c624c961 = t443;
```
