# Devirtualized pseudocode — chain driver_140472a22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140472a22` |
| seed | `0x32542841d34de48` |
| insns_emulated | `2114` |
| expected_insns | `7205` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1944 |
| raw mem_writes | 1607 |
| stmts after lifting | 3551 |
| constant-only writes before fold | 2287 |
| constant-only writes after fold  | 2287 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 1619 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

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
    t1 = (v2840 - v2794)
    t2 = (v2842 - v2800)
    t3 = (v2869 + v2861)
    t4 = (v2800 + v2794)
    t5 = (v2894 + v2879)
    t6 = (v3249 - v2794)
    t7 = (v3261 + v3251)
    t8 = (v3261 + v2842)
    t9 = (v3392 - v3388)
   t10 = (v3388 + v3242)
   t11 = (v3461 - v3433)
   t12 = (v3463 - v3408)
   t13 = (v3479 + v3471)
   t14 = (v3433 + v2794)
   t15 = (v3489 + v3408)
   t16 = (v3497 + v3505)
   t17 = (v3532 - v3443)
   t18 = (v3542 + v3534)
   t19 = (v3860 - v3862)
   t20 = (v3864 + v3443)
   t21 = (v3880 + v3872)
   t22 = (v3882 + v3890)
   t23 = (v4154 - v4147)
   t24 = (v4164 + v4156)
   t25 = (v4178 - v3938)
   t26 = (v4147 + v4191)
   t27 = (v4199 - v4112)
   t28 = (v4207 + v4174)
   t29 = (v4215 - v4223)
   t30 = (v4241 - v4237)
   t31 = (v4257 + v4249)
   t32 = (v4283 + v4291)
   t33 = (v4331 - v4333)
   t34 = (v4525 + v4191)
   t35 = (v4532 - v4542)
   t36 = (v4557 + v4549)
   t37 = (v4577 + v4585)
   t38 = (v4599 + v4335)
   t39 = (v4614 + v4606)
   t40 = (v4637 - v4624)
   t41 = (v4653 + v4645)
   t42 = (v4663 + v4624)
   t43 = (v4677 + v4335)
   t44 = (v4692 + v4684)
   t45 = (v5287 - v4667)
   t46 = (v4667 + v2782)
   t47 = (v5299 + 0xffffffffffffffa8)
   t48 = (v5327 + v4335)
   t49 = (v5342 + v5334)
   t50 = (v5361 - v5371)
   t51 = (v5383 + v5375)
   t52 = (v5393 + v5371)
   t53 = (v5407 + v4335)
   t54 = (v5422 + v5414)
   t55 = (v5432 - v5397)
   t56 = (v5397 + v2782)
   t57 = (v5539 + 0xffffffffffffffa8)
   t58 = (v5575 - v5568)
   t59 = (v5585 + v5577)
   t60 = concat(extract<63:8>(v5577), 0x0)
   t61 = concat(extract<63:8>(v5577), 0x1)
   t62 = (v5568 + v3858)
   t63 = (v5610 + v5606)
   t64 = (v7629 - v7621)
   t65 = (v7602 - v7621)
   t66 = (v7637 + v7663)
   t67 = (v7653 - v7663)
   t68 = (v7721 + v7667)
   t69 = (v7742 - v7735)
   t70 = (v7752 + v7744)
   t71 = (v7770 + v3858)
   t72 = (v7777 - v7735)
   t73 = (v7785 - v7764)
   t74 = (v7801 + v7793)
   t75 = (v7754 - v7764)
   t76 = (v7764 + v7735)
   t77 = (v7811 - v7836)
   t78 = (v7819 + v7836)
   t79 = (v7856 + v7848)
   t80 = (v7858 + v7873)
   t81 = (v7894 - v7625)
   t82 = concat(extract<63:8>(v7848), 0x0)
   t83 = concat(extract<63:8>(v7725), 0x1)
   t84 = concat(extract<63:8>(v7725), 0x0)
   t85 = (v7986 + v7625)
   t86 = (v8093 - v8080)
   t87 = (v8109 + v8101)
   t88 = (v8119 + v8137)
   t89 = -(v8137)
   t90 = (v8157 + v8141)
   t91 = (v8325 - v8321)
   t92 = (v8341 + v8333)
   t93 = (v8355 + v8351)
   t94 = -(v8351)
   t95 = (v8383 + v8367)
   t96 = (v8614 + v8633)
   t97 = (v8635 & v8624)
   t98 = (v8633 >> 0x23)
   t99 = zext<?>(v8690)
  t100 = (v8691 << 0x23)
  t101 = (v8699 + v8637)
  t102 = (v8706 + v8660)
  t103 = (v8722 + v8714)
  t104 = (v8660 - v8734)
  t105 = (v8746 + v8738)
  t106 = (v8766 + v8734)
  t107 = (v8782 + v8774)
  t108 = (v8784 + v8794)
  t109 = (v9849 * v9836)
  t110 = (v9851 + 0x600000000400)
  t111 = (v9876 + v7990)
  t112 = (v11083 ^ v11079)
  t113 = (v11085 * v11079)
  t114 = (v11096 >> 0x3c)
  t115 = (v11105 >> 0x20)
  t116 = (v11107 >> (zext<64>(extract<7:0>(v11098)) & 0x3f))
  t117 = (v11114 ^ v11092)
  t118 = (v11131 * v11079)
  t119 = (v11144 ^ v11142)
  t120 = (v11148 * v11142)
  t121 = (v11159 >> 0x3c)
  t122 = (v11168 >> 0x20)
  t123 = (v11170 >> (zext<64>(extract<7:0>(v11161)) & 0x3f))
  t124 = (v11177 ^ v11155)
  t125 = (v11184 * v11142)
  t126 = (v11138 ^ v11191)
  t127 = (v11202 ^ v11195)
  t128 = (v11081 ^ v11211)
  t129 = (v11213 * v11211)
  t130 = (v11224 >> 0x3c)
  t131 = (v11233 >> 0x20)
  t132 = (v11235 >> (zext<64>(extract<7:0>(v11226)) & 0x3f))
  t133 = (v11242 ^ v11220)
  t134 = (v11249 * v11211)
  t135 = (v11256 ^ v11191)
  t136 = (v11269 ^ v11267)
  t137 = (v11271 * v11267)
  t138 = (v11282 >> 0x3c)
  t139 = (v11291 >> 0x20)
  t140 = (v11293 >> (zext<64>(extract<7:0>(v11284)) & 0x3f))
  t141 = (v11307 ^ v11260)
  t142 = (v11309 | v11204)
  t143 = (v11300 ^ v11278)
  t144 = (v11323 * v11267)
  t145 = (v11330 ^ v11191)
  t146 = (v11341 ^ v11334)
  t147 = zext<?>(v11419)
  t148 = (v11343 | v11316)
  t149 = concat(0x0, ((v11439 == 0) ? 0x1 : 0x0))
  t150 = (v11682 * v11684)
  t151 = (v11674 + v11684)
  t152 = (v11686 + v11674)
  t153 = (v11755 + v9855)
  t154 = (v11765 * v9836)
  t155 = (v11771 + v11767)
  t156 = (v11773 + v11806)
  t157 = (v11818 + v9880)
  t158 = (v11840 + v11828)
  t159 = -(v10391)
  t160 = (v12252 - v12239)
  t161 = (v12227 + v12254)
  t162 = (v12235 + v12272)
  t163 = -(v12276)
  t164 = (v12292 - v12237)
  t165 = (v12302 + v12294)
  t166 = (v12337 + v12329)
  t167 = (v12349 + v12339)
  t168 = (v12462 - v12469)
  t169 = (v12487 + v12479)
  t170 = (v12509 * v12469)
  t171 = (v12501 + v12469)
  t172 = (v12511 - v12501)
  t173 = -(v12501)
  t174 = (v12582 * v12584)
  t175 = (v12659 + v12651)
  t176 = (v12681 + v12673)
  t177 = (v12272 + v12239)
  t178 = (v12723 + v12715)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2403)
  t243 = extract<55:48>(v2403)
  t244 = extract<47:40>(v2403)
  t245 = extract<39:32>(v2403)
  t246 = extract<31:24>(v2403)
  t247 = extract<23:16>(v2403)
  t248 = extract<15:8>(v2403)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v2842)
  t264 = extract<55:48>(v2842)
  t265 = extract<47:40>(v2842)
  t266 = extract<39:32>(v2842)
  t267 = extract<31:24>(v2842)
  t268 = extract<23:16>(v2842)
  t269 = extract<15:8>(v2842)
  t270 = extract<63:56>(v2974)
  t271 = extract<55:48>(v2974)
  t272 = extract<47:40>(v2974)
  t273 = extract<39:32>(v2974)
  t274 = extract<31:24>(v2974)
  t275 = extract<23:16>(v2974)
  t276 = extract<15:8>(v2974)
  t277 = extract<63:56>(v2987)
  t278 = extract<55:48>(v2987)
  t279 = extract<47:40>(v2987)
  t280 = extract<39:32>(v2987)
  t281 = extract<31:24>(v2987)
  t282 = extract<23:16>(v2987)
  t283 = extract<15:8>(v2987)
  t284 = extract<63:56>(v3000)
  t285 = extract<55:48>(v3000)
  t286 = extract<47:40>(v3000)
  t287 = extract<39:32>(v3000)
  t288 = extract<31:24>(v3000)
  t289 = extract<23:16>(v3000)
  t290 = extract<15:8>(v3000)
  t291 = extract<63:56>(v3039)
  t292 = extract<55:48>(v3039)
  t293 = extract<47:40>(v3039)
  t294 = extract<39:32>(v3039)
  t295 = extract<31:24>(v3039)
  t296 = extract<23:16>(v3039)
  t297 = extract<15:8>(v3039)
  t298 = extract<63:56>(v3052)
  t299 = extract<55:48>(v3052)
  t300 = extract<47:40>(v3052)
  t301 = extract<39:32>(v3052)
  t302 = extract<31:24>(v3052)
  t303 = extract<23:16>(v3052)
  t304 = extract<15:8>(v3052)
  t305 = extract<63:56>(v3251)
  t306 = extract<55:48>(v3251)
  t307 = extract<47:40>(v3251)
  t308 = extract<39:32>(v3251)
  t309 = extract<31:24>(v3251)
  t310 = extract<23:16>(v3251)
  t311 = extract<15:8>(v3251)
  t312 = extract<63:56>(v3858)
  t313 = extract<55:48>(v3858)
  t314 = extract<47:40>(v3858)
  t315 = extract<39:32>(v3858)
  t316 = extract<31:24>(v3858)
  t317 = extract<23:16>(v3858)
  t318 = extract<15:8>(v3858)
  t319 = extract<63:56>(v4589)
  t320 = extract<55:48>(v4589)
  t321 = extract<47:40>(v4589)
  t322 = extract<39:32>(v4589)
  t323 = extract<31:24>(v4589)
  t324 = extract<23:16>(v4589)
  t325 = extract<15:8>(v4589)
  t326 = extract<63:56>(v6210)
  t327 = extract<55:48>(v6210)
  t328 = extract<47:40>(v6210)
  t329 = extract<39:32>(v6210)
  t330 = extract<31:24>(v6210)
  t331 = extract<23:16>(v6210)
  t332 = extract<15:8>(v6210)
  t333 = extract<63:56>(v7725)
  t334 = extract<55:48>(v7725)
  t335 = extract<47:40>(v7725)
  t336 = extract<39:32>(v7725)
  t337 = extract<31:24>(v7725)
  t338 = extract<23:16>(v7725)
  t339 = extract<15:8>(v7725)
  t340 = extract<63:56>(v7877)
  t341 = extract<55:48>(v7877)
  t342 = extract<47:40>(v7877)
  t343 = extract<39:32>(v7877)
  t344 = extract<31:24>(v7877)
  t345 = extract<23:16>(v7877)
  t346 = extract<15:8>(v7877)
  t347 = extract<63:56>(v7990)
  t348 = extract<55:48>(v7990)
  t349 = extract<47:40>(v7990)
  t350 = extract<39:32>(v7990)
  t351 = extract<31:24>(v7990)
  t352 = extract<23:16>(v7990)
  t353 = extract<15:8>(v7990)
  t354 = extract<63:56>(v8161)
  t355 = extract<55:48>(v8161)
  t356 = extract<47:40>(v8161)
  t357 = extract<39:32>(v8161)
  t358 = extract<31:24>(v8161)
  t359 = extract<23:16>(v8161)
  t360 = extract<15:8>(v8161)
  t361 = extract<63:56>(v8387)
  t362 = extract<55:48>(v8387)
  t363 = extract<47:40>(v8387)
  t364 = extract<39:32>(v8387)
  t365 = extract<31:24>(v8387)
  t366 = extract<23:16>(v8387)
  t367 = extract<15:8>(v8387)
  t368 = (v8637 - v8626)
  t369 = (extract<31:0>(v8668) + zext<?>(v8684))
  t370 = extract<63:56>(v8798)
  t371 = extract<55:48>(v8798)
  t372 = extract<47:40>(v8798)
  t373 = extract<39:32>(v8798)
  t374 = extract<31:24>(v8798)
  t375 = extract<23:16>(v8798)
  t376 = extract<15:8>(v8798)
  t377 = extract<63:56>(v9274)
  t378 = extract<55:48>(v9274)
  t379 = extract<47:40>(v9274)
  t380 = extract<39:32>(v9274)
  t381 = extract<31:24>(v9274)
  t382 = extract<23:16>(v9274)
  t383 = extract<15:8>(v9274)
  t384 = extract<63:56>(v9836)
  t385 = extract<55:48>(v9836)
  t386 = extract<47:40>(v9836)
  t387 = extract<39:32>(v9836)
  t388 = extract<31:24>(v9836)
  t389 = extract<23:16>(v9836)
  t390 = extract<15:8>(v9836)
  t391 = extract<63:56>(v9855)
  t392 = extract<55:48>(v9855)
  t393 = extract<47:40>(v9855)
  t394 = extract<39:32>(v9855)
  t395 = extract<31:24>(v9855)
  t396 = extract<23:16>(v9855)
  t397 = extract<15:8>(v9855)
  t398 = extract<63:56>(v9880)
  t399 = extract<55:48>(v9880)
  t400 = extract<47:40>(v9880)
  t401 = extract<39:32>(v9880)
  t402 = extract<31:24>(v9880)
  t403 = extract<23:16>(v9880)
  t404 = extract<15:8>(v9880)
  t405 = extract<63:56>(v10326)
  t406 = extract<55:48>(v10326)
  t407 = extract<47:40>(v10326)
  t408 = extract<39:32>(v10326)
  t409 = extract<31:24>(v10326)
  t410 = extract<23:16>(v10326)
  t411 = extract<15:8>(v10326)
  t412 = extract<63:56>(v10339)
  t413 = extract<55:48>(v10339)
  t414 = extract<47:40>(v10339)
  t415 = extract<39:32>(v10339)
  t416 = extract<31:24>(v10339)
  t417 = extract<23:16>(v10339)
  t418 = extract<15:8>(v10339)
  t419 = extract<63:56>(v10352)
  t420 = extract<55:48>(v10352)
  t421 = extract<47:40>(v10352)
  t422 = extract<39:32>(v10352)
  t423 = extract<31:24>(v10352)
  t424 = extract<23:16>(v10352)
  t425 = extract<15:8>(v10352)
  t426 = extract<63:56>(v10378)
  t427 = extract<55:48>(v10378)
  t428 = extract<47:40>(v10378)
  t429 = extract<39:32>(v10378)
  t430 = extract<31:24>(v10378)
  t431 = extract<23:16>(v10378)
  t432 = extract<15:8>(v10378)
  t433 = extract<63:56>(v10391)
  t434 = extract<55:48>(v10391)
  t435 = extract<47:40>(v10391)
  t436 = extract<39:32>(v10391)
  t437 = extract<31:24>(v10391)
  t438 = extract<23:16>(v10391)
  t439 = extract<15:8>(v10391)
  t440 = (extract<31:0>(v11417) >> 0xc)
  t441 = extract<63:56>(v11810)
  t442 = extract<55:48>(v11810)
  t443 = extract<47:40>(v11810)
  t444 = extract<39:32>(v11810)
  t445 = extract<31:24>(v11810)
  t446 = extract<23:16>(v11810)
  t447 = extract<15:8>(v11810)
  t448 = extract<63:56>(v11848)
  t449 = extract<55:48>(v11848)
  t450 = extract<47:40>(v11848)
  t451 = extract<39:32>(v11848)
  t452 = extract<31:24>(v11848)
  t453 = extract<23:16>(v11848)
  t454 = extract<15:8>(v11848)
  t455 = extract<63:56>(v12561)
  t456 = extract<55:48>(v12561)
  t457 = extract<47:40>(v12561)
  t458 = extract<39:32>(v12561)
  t459 = extract<31:24>(v12561)
  t460 = extract<23:16>(v12561)
  t461 = extract<15:8>(v12561)
  t462 = extract<63:56>(v12737)
  t463 = extract<55:48>(v12737)
  t464 = extract<47:40>(v12737)
  t465 = extract<39:32>(v12737)
  t466 = extract<31:24>(v12737)
  t467 = extract<23:16>(v12737)
  t468 = extract<15:8>(v12737)
  t469 = extract<63:56>(v13000)
  t470 = extract<55:48>(v13000)
  t471 = extract<47:40>(v13000)
  t472 = extract<39:32>(v13000)
  t473 = extract<31:24>(v13000)
  t474 = extract<23:16>(v13000)
  t475 = extract<15:8>(v13000)
  t476 = extract<63:56>(v13008)
  t477 = extract<55:48>(v13008)
  t478 = extract<47:40>(v13008)
  t479 = extract<39:32>(v13008)
  t480 = extract<31:24>(v13008)
  t481 = extract<23:16>(v13008)
  t482 = extract<15:8>(v13008)
  t483 = extract<63:56>(v13040)
  t484 = extract<55:48>(v13040)
  t485 = extract<47:40>(v13040)
  t486 = extract<39:32>(v13040)
  t487 = extract<31:24>(v13040)
  t488 = extract<23:16>(v13040)
  t489 = extract<15:8>(v13040)
  t490 = extract<63:56>(v13038)
  t491 = extract<55:48>(v13038)
  t492 = extract<47:40>(v13038)
  t493 = extract<39:32>(v13038)
  t494 = extract<31:24>(v13038)
  t495 = extract<23:16>(v13038)
  t496 = extract<15:8>(v13038)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018578c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429b4a66: mov rbp, rsp
    rbp = v2770;

    // 0x1429b4a70: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1429b4a78: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1429b4a80: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1429b4ac1: sub rcx, rdi
    rcx = t1;

    // 0x1429b4ac8: sub rcx, rax
    rcx = t2;

    // 0x1429b4ad5: add rdx, rcx
    rdx = t3;

    // 0x1429b4ad8: imul rdx, r13
    rdx = v2871;

    // 0x1429b4ae0: add rax, rdi
    rax = t4;

    // 0x1429b4ae3: add rax, rdx
    rax = t5;

    // 0x1429b4af0: mov rsi, r15
    rsi = v2792;

    // 0x1429b4af3: xor rsi, rdx
    rsi = v2910;

    // 0x1429b4afa: mov rcx, rsi
    rcx = v2921;

    // 0x1429b4b01: mov r8, rsi
    r8 = v2921;

    // 0x1429b4b12: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1429b4b1d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1429b4b29: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1429b4b35: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1429b4b44: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1429b4b50: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1429b4b5f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1429b4b6e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1429b4b9c: mov rsi, r15
    rsi = v2792;

    // 0x1429b4b9f: xor rsi, rdx
    rsi = v3089;

    // 0x1429b4ba6: mov rcx, rsi
    rcx = v3100;

    // 0x1429b4bad: mov rax, rsi
    rax = v3100;

    // 0x1429b4bc1: mov r9, r8
    r9 = v3085;

    // 0x1429b4bce: mov rsi, r15
    rsi = v2792;

    // 0x1429b4bd1: xor rsi, rdx
    rsi = v3149;

    // 0x1429b4bd8: mov rcx, rsi
    rcx = v3160;

    // 0x1429b4bdf: mov r8, rsi
    r8 = v3160;

    // 0x1429b4c00: mov rdx, r9
    rdx = v3147;

    // 0x1429b4c1e: mov r12, r11
    r12 = v2796;

    // 0x1429b4c28: sub r11, rdi
    r11 = t6;

    // 0x1429b4c3a: or r9, rcx
    r9 = v3191;

    // 0x1429b4c4a: mov r10, r15
    r10 = v2792;

    // 0x1429b4c4d: xor r10, r9
    r10 = v3285;

    // 0x1429b4c54: mov rcx, r10
    rcx = v3296;

    // 0x1429b4c5b: mov r14, r10
    r14 = v3296;

    // 0x1429b4c8e: lea rcx, [rsi + r11]
    rcx = t7;

    // 0x1429b4c92: imul rcx, rdx
    rcx = v3386;

    // 0x1429b4c96: add rsi, qword ptr [rbp - 0x18]
    rsi = t8;

    // 0x1429b4c9a: sub rsi, rcx
    rsi = t9;

    // 0x1429b4c9d: imul rsi, r13
    rsi = v3400;

    // 0x1429b4cb3: mov rbx, rdx
    rbx = v3429;

    // 0x1429b4cb6: add rcx, rax
    rcx = t10;

    // 0x1429b4ccd: mov r9, rdx
    r9 = v3443;

    // 0x1429b4cd0: sub r9, rcx
    r9 = t11;

    // 0x1429b4cd3: sub r9, rsi
    r9 = t12;

    // 0x1429b4ce0: add r10, r9
    r10 = t13;

    // 0x1429b4ce3: add rcx, rdi
    rcx = t14;

    // 0x1429b4ce6: add rcx, rsi
    rcx = t15;

    // 0x1429b4ce9: imul r10, rbx
    r10 = v3481;

    // 0x1429b4ced: mov r8, rbx
    r8 = v3431;

    // 0x1429b4cf0: add rcx, r10
    rcx = t16;

    // 0x1429b4d01: mov rcx, r11
    rcx = v3251;

    // 0x1429b4d04: sub rcx, rdx
    rcx = t17;

    // 0x1429b4d11: add rsi, rcx
    rsi = t18;

    // 0x1429b4d1e: mov rbx, r15
    rbx = v2792;

    // 0x1429b4d21: mov r13, r15
    r13 = v2792;

    // 0x1429b4d24: xor rbx, r10
    rbx = v3552;

    // 0x1429b4d2b: mov rcx, rbx
    rcx = v3565;

    // 0x1429b4d32: mov r9, rbx
    r9 = v3565;

    // 0x1429b4d46: mov rax, r15
    rax = v2792;

    // 0x1429b4d49: xor rax, r14
    rax = v3594;

    // 0x1429b4d50: mov rcx, rax
    rcx = v3605;

    // 0x1429b4d57: mov r15, rax
    r15 = v3605;

    // 0x1429b4d8d: mov rbx, r13
    rbx = v3556;

    // 0x1429b4d90: xor rbx, r9
    rbx = v3672;

    // 0x1429b4d97: mov rcx, rbx
    rcx = v3694;

    // 0x1429b4d9e: mov r14, rbx
    r14 = v3694;

    // 0x1429b4dc5: or rcx, r10
    rcx = v3665;

    // 0x1429b4dd5: mov r10, r13
    r10 = v3556;

    // 0x1429b4dd8: xor r10, r9
    r10 = v3777;

    // 0x1429b4ddf: mov rcx, r10
    rcx = v3788;

    // 0x1429b4de6: mov r14, r10
    r14 = v3788;

    // 0x1429b4e11: mov r9, rcx
    r9 = v3849;

    // 0x1429b4e14: mov r15, rdi
    r15 = v2794;

    // 0x1429b4e17: mov rcx, rdi
    rcx = v2794;

    // 0x1429b4e21: sub rcx, rdi
    rcx = t19;

    // 0x1429b4e24: add rcx, rdx
    rcx = t20;

    // 0x1429b4e31: add rax, rcx
    rax = t21;

    // 0x1429b4e34: imul rsi, r9
    rsi = v3544;

    // 0x1429b4e38: mov rdx, r9
    rdx = v3856;

    // 0x1429b4e3b: add rax, rsi
    rax = t22;

    // 0x1429b4e3e: imul rax, r8
    rax = v3896;

    // 0x1429b4e42: mov r11, r8
    r11 = v3509;

    // 0x1429b4e49: mov rcx, rdi
    rcx = v3862;

    // 0x1429b4e61: mov rax, r10
    rax = v3934;

    // 0x1429b4e64: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3026;

    // 0x1429b4e7e: sub r10, r13
    r10 = v3934;

    // 0x1429b4e81: imul r10, rdx
    r10 = v3966;

    // 0x1429b4e85: mov r8, rdx
    r8 = v3894;

    // 0x1429b4e97: add r9, r13
    r9 = v3995;

    // 0x1429b4e9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3357;

    // 0x1429b4ea1: imul rbx, rdx
    rbx = v3991;

    // 0x1429b4eb1: mov r12, qword ptr [rbp - 0x10]
    r12 = v2838;

    // 0x1429b4eb5: imul r14, r12
    r14 = v4025;

    // 0x1429b4ebf: mov r13, r11
    r13 = v3908;

    // 0x1429b4ec2: imul r9, r11
    r9 = v4063;

    // 0x1429b4ee5: mov r11, qword ptr [rbp - 0x88]
    r11 = v3240;

    // 0x1429b4f0f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3251;

    // 0x1429b4f13: sub rcx, r10
    rcx = t23;

    // 0x1429b4f20: add rbx, rcx
    rbx = t24;

    // 0x1429b4f23: imul rbx, r8
    rbx = v4166;

    // 0x1429b4f27: mov rcx, r15
    rcx = v3858;

    // 0x1429b4f31: sub rcx, rdi
    rcx = t25;

    // 0x1429b4f34: add r10, rcx
    r10 = t26;

    // 0x1429b4f37: sub r10, rsi
    r10 = t27;

    // 0x1429b4f3a: add r10, rbx
    r10 = t28;

    // 0x1429b4f3d: imul rax, rdx
    rax = v4129;

    // 0x1429b4f41: mov rbx, rdx
    rbx = v4019;

    // 0x1429b4f47: imul r9, r12
    r9 = v4229;

    // 0x1429b4f4b: sub r10, rax
    r10 = t29;

    // 0x1429b4f4e: sub r10, r9
    r10 = t30;

    // 0x1429b4f5b: add r8, r10
    r8 = t31;

    // 0x1429b4f67: imul r8, r13
    r8 = v4259;

    // 0x1429b4f6b: mov r12, r13
    r12 = v4079;

    // 0x1429b4f72: add rsi, r8
    rsi = t32;

    // 0x1429b4f8a: mov r13, r15
    r13 = v3858;

    // 0x1429b4f91: sub r13, rax
    r13 = t33;

    // 0x1429b4f94: mov r15, qword ptr [rbp - 0x20]
    r15 = v3013;

    // 0x1429b4f98: mov r14, r15
    r14 = v4343;

    // 0x1429b4fc3: mov rax, rbx
    rax = v4227;

    // 0x1429b4fc6: imul rdx, rbx
    rdx = v4387;

    // 0x1429b4fea: mov r9, qword ptr [rbp - 0x10]
    r9 = v2838;

    // 0x1429b4fee: imul rbx, r9
    rbx = v4428;

    // 0x1429b5012: imul rsi, r12
    rsi = v4479;

    // 0x1429b5026: add rdx, rcx
    rdx = t34;

    // 0x1429b5036: sub rdx, rcx
    rdx = t35;

    // 0x1429b5043: add r10, rdx
    r10 = t36;

    // 0x1429b505a: imul r10, r9
    r10 = v4559;

    // 0x1429b505e: add rsi, r10
    rsi = t37;

    // 0x1429b506e: add rcx, r13
    rcx = t38;

    // 0x1429b507b: add rdx, rcx
    rdx = t39;

    // 0x1429b507e: imul rdx, rax
    rdx = v4616;

    // 0x1429b5092: sub rcx, rdx
    rcx = t40;

    // 0x1429b509f: add r12, rcx
    r12 = t41;

    // 0x1429b50a2: imul r12, r9
    r12 = v4655;

    // 0x1429b50a6: add r12, rdx
    r12 = t42;

    // 0x1429b50b6: add rcx, r13
    rcx = t43;

    // 0x1429b50c3: add r8, rcx
    r8 = t44;

    // 0x1429b50c6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4318;

    // 0x1429b50cd: mov rcx, rax
    rcx = v4702;

    // 0x1429b50e0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4095;

    // 0x1429b50e4: mov r10, rdx
    r10 = v4723;

    // 0x1429b50e7: sub r10, rax
    r10 = v4725;

    // 0x1429b50ea: mov r15, rdx
    r15 = v4723;

    // 0x1429b50f1: mov rbx, rax
    rbx = v4702;

    // 0x1429b5111: or r15, r10
    r15 = v4753;

    // 0x1429b511e: mov rbx, r15
    rbx = v4807;

    // 0x1429b5121: xor rbx, r10
    rbx = v4814;

    // 0x1429b5128: mov rcx, rbx
    rcx = v4825;

    // 0x1429b512f: mov rdx, rbx
    rdx = v4825;

    // 0x1429b5136: shr rdx, cl
    rdx = v4840;

    // 0x1429b5140: mov r14, rdx
    r14 = v4861;

    // 0x1429b514d: mov rdx, r15
    rdx = v4807;

    // 0x1429b5150: xor r15, r10
    r15 = v4867;

    // 0x1429b5157: mov rcx, r15
    rcx = v4878;

    // 0x1429b515e: mov rbx, r15
    rbx = v4878;

    // 0x1429b5197: mov rax, rdx
    rax = v4869;

    // 0x1429b51a1: xor rax, rbx
    rax = v4954;

    // 0x1429b51a8: mov rcx, rax
    rcx = v4976;

    // 0x1429b51af: mov r15, rax
    r15 = v4976;

    // 0x1429b51b6: shr r15, cl
    r15 = v4991;

    // 0x1429b51ce: or r10, qword ptr [rbp - 0x50]
    r10 = v3894;

    // 0x1429b5202: xor rdx, rsi
    rdx = v5093;

    // 0x1429b5209: mov rcx, rdx
    rcx = v5102;

    // 0x1429b5210: mov rbx, rdx
    rbx = v5102;

    // 0x1429b523e: or rsi, rax
    rsi = v5091;

    // 0x1429b5241: or rsi, r10
    rsi = v5029;

    // 0x1429b526b: mov r15, qword ptr [rbp - 0x38]
    r15 = v4079;

    // 0x1429b5275: imul r8, rsi
    r8 = v4694;

    // 0x1429b5279: sub r8, r12
    r8 = t45;

    // 0x1429b527c: lea rax, [r12 + rbp]
    rax = t46;

    // 0x1429b5280: add rax, -0x58
    rax = t47;

    // 0x1429b5284: imul r8, r15
    r8 = v5291;

    // 0x1429b529d: add rax, r13
    rax = t48;

    // 0x1429b52aa: add rcx, rax
    rcx = t49;

    // 0x1429b52be: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3357;

    // 0x1429b52c2: imul rcx, rbx
    rcx = v5344;

    // 0x1429b52c6: sub rdx, rcx
    rdx = t50;

    // 0x1429b52d3: add rax, rdx
    rax = t51;

    // 0x1429b52d6: imul rax, r9
    rax = v5385;

    // 0x1429b52da: add rax, rcx
    rax = t52;

    // 0x1429b52ea: add rdx, r13
    rdx = t53;

    // 0x1429b52f7: add rcx, rdx
    rcx = t54;

    // 0x1429b52fa: imul rcx, rsi
    rcx = v5424;

    // 0x1429b5331: mov r13, r15
    r13 = v5273;

    // 0x1429b5341: sub rcx, rax
    rcx = t55;

    // 0x1429b5344: add rax, rbp
    rax = t56;

    // 0x1429b5347: add rax, -0x58
    rax = t57;

    // 0x1429b534b: imul rcx, r15
    rcx = v5531;

    // 0x1429b535f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2842;

    // 0x1429b5363: sub rcx, r8
    rcx = t58;

    // 0x1429b5370: add rax, rcx
    rax = t59;

    // 0x1429b5373: mov cl, byte ptr [rbp - 1]
    rcx = t60;

    // 0x1429b5376: or cl, r13b
    rcx = t61;

    // 0x1429b537c: imul rax, rcx
    rax = v5587;

    // 0x1429b5380: add r8, qword ptr [rbp - 0x90]
    r8 = t62;

    // 0x1429b5387: add r8, rax
    r8 = t63;

    // 0x1429b5397: mov rax, qword ptr [rbp - 0x68]
    rax = v4444;

    // 0x1429b53ab: imul rdi, rcx
    rdi = v5647;

    // 0x1429b53b3: mov r11, qword ptr [rbp - 0x80]
    r11 = v3556;

    // 0x1429b53b7: mov rsi, r11
    rsi = v5667;

    // 0x1429b53c8: mov rax, rsi
    rax = v5671;

    // 0x1429b53ce: mov rcx, rax
    rcx = v5682;

    // 0x1429b53f2: mov r15, r11
    r15 = v5667;

    // 0x1429b5404: add rax, rcx
    rax = v5687;

    // 0x1429b5411: add rdi, rdi
    rdi = v5770;

    // 0x1429b5419: lea rcx, [rax + rsi]
    rcx = v5785;

    // 0x1429b541d: mov r10, rcx
    r10 = v5787;

    // 0x1429b5420: sub rcx, rdi
    rcx = v5787;

    // 0x1429b5426: mov r14, rax
    r14 = v5752;

    // 0x1429b5475: mov rdx, r11
    rdx = v5667;

    // 0x1429b5478: xor rdx, rax
    rdx = v5922;

    // 0x1429b547f: mov rcx, rdx
    rcx = v5933;

    // 0x1429b5486: mov rsi, rdx
    rsi = v5933;

    // 0x1429b548d: shr rsi, cl
    rsi = v5948;

    // 0x1429b549b: mov r13, rsi
    r13 = v5973;

    // 0x1429b54ac: mov r9, qword ptr [rbp - 0x40]
    r9 = v4095;

    // 0x1429b54b0: mov rax, r9
    rax = v5995;

    // 0x1429b54b3: xor rax, rsi
    rax = v5993;

    // 0x1429b54ba: mov rcx, rax
    rcx = v6006;

    // 0x1429b54c1: mov rdx, rax
    rdx = v6006;

    // 0x1429b54d8: mov r10, r9
    r10 = v5995;

    // 0x1429b54db: xor r10, rdi
    r10 = v6042;

    // 0x1429b54e2: mov rcx, r10
    rcx = v6053;

    // 0x1429b54e9: mov rax, r10
    rax = v6053;

    // 0x1429b550b: mov rdi, r9
    rdi = v5995;

    // 0x1429b550e: xor rdi, rsi
    rdi = v6104;

    // 0x1429b5515: mov rcx, rdi
    rcx = v6115;

    // 0x1429b551c: mov r10, rdi
    r10 = v6115;

    // 0x1429b5557: imul rdi, rbx
    rdi = v6182;

    // 0x1429b556a: mov rcx, qword ptr [rcx + r8]
    rcx = v4589;

    // 0x1429b5582: mov r8, r9
    r8 = v5995;

    // 0x1429b5585: mov r11, r9
    r11 = v5995;

    // 0x1429b5588: xor r8, rsi
    r8 = v6225;

    // 0x1429b558f: mov rcx, r8
    rcx = v6238;

    // 0x1429b5596: mov r10, r8
    r10 = v6238;

    // 0x1429b55cb: mov r9, rsi
    r9 = v6315;

    // 0x1429b55d8: mov r8, r11
    r8 = v6229;

    // 0x1429b55db: xor r8, rsi
    r8 = v6319;

    // 0x1429b55e2: mov rcx, r8
    rcx = v6330;

    // 0x1429b55e9: mov r10, r8
    r10 = v6330;

    // 0x1429b5608: mov rax, r10
    rax = v6388;

    // 0x1429b5625: mov rsi, r15
    rsi = v5735;

    // 0x1429b5628: xor rsi, rax
    rsi = v6426;

    // 0x1429b562f: mov rcx, rsi
    rcx = v6437;

    // 0x1429b5636: mov rdx, rsi
    rdx = v6437;

    // 0x1429b5644: add r8, rdi
    r8 = v6190;

    // 0x1429b5658: mov rsi, r15
    rsi = v5735;

    // 0x1429b565b: xor rsi, rax
    rsi = v6489;

    // 0x1429b5662: mov rcx, rsi
    rcx = v6500;

    // 0x1429b5669: mov rdi, rsi
    rdi = v6500;

    // 0x1429b567a: mov rax, qword ptr [rbp - 0x88]
    rax = v3240;

    // 0x1429b5681: mov r9, qword ptr [rbp - 0x10]
    r9 = v2838;

    // 0x1429b5699: imul r10, rax
    r10 = v6564;

    // 0x1429b56c3: mov rdi, r15
    rdi = v5735;

    // 0x1429b56c6: xor rdi, rsi
    rdi = v6612;

    // 0x1429b56cd: mov rcx, rdi
    rcx = v6623;

    // 0x1429b56d4: mov rbx, rdi
    rbx = v6623;

    // 0x1429b570f: mov rbx, r15
    rbx = v5735;

    // 0x1429b5712: mov r11, r15
    r11 = v5735;

    // 0x1429b5715: xor rbx, rsi
    rbx = v6706;

    // 0x1429b571c: mov rcx, rbx
    rcx = v6719;

    // 0x1429b5723: mov r15, rbx
    r15 = v6719;

    // 0x1429b5755: mov r9, rcx
    r9 = v6790;

    // 0x1429b5762: mov rdi, r11
    rdi = v6710;

    // 0x1429b5765: xor rdi, rsi
    rdi = v6799;

    // 0x1429b576c: mov rcx, rdi
    rcx = v6810;

    // 0x1429b5773: mov r11, rdi
    r11 = v6810;

    // 0x1429b5780: mov r12, r9
    r12 = v6839;

    // 0x1429b579c: mov rdx, r11
    rdx = v6870;

    // 0x1429b57ac: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3910;

    // 0x1429b57b0: mov r15, rdi
    r15 = v6902;

    // 0x1429b57b3: xor r15, rsi
    r15 = v6900;

    // 0x1429b57ba: mov rcx, r15
    rcx = v6913;

    // 0x1429b57c1: mov rax, r15
    rax = v6913;

    // 0x1429b57e9: mov r15, rdi
    r15 = v6902;

    // 0x1429b57ec: xor r15, rsi
    r15 = v6963;

    // 0x1429b57f3: mov rcx, r15
    rcx = v6974;

    // 0x1429b57fa: mov rdx, r15
    rdx = v6974;

    // 0x1429b5825: mov r15, rdi
    r15 = v6902;

    // 0x1429b5828: xor r15, rax
    r15 = v7030;

    // 0x1429b582f: mov rcx, r15
    rcx = v7041;

    // 0x1429b5836: mov r13, r15
    r13 = v7041;

    // 0x1429b5861: xor rdi, r15
    rdi = v7097;

    // 0x1429b5868: mov rcx, rdi
    rcx = v7106;

    // 0x1429b586f: mov r13, rdi
    r13 = v7106;

    // 0x1429b58a2: add r10, r9
    r10 = v6572;

    // 0x1429b58b5: mov r11, qword ptr [rbp - 0x38]
    r11 = v4079;

    // 0x1429b58c0: imul rdx, rcx
    rdx = v7202;

    // 0x1429b58c4: mov rax, qword ptr [rbp - 0xf0]
    rax = v5158;

    // 0x1429b58cb: or rax, qword ptr [rbp - 0xf8]
    rax = v4934;

    // 0x1429b58e2: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4869;

    // 0x1429b58e9: xor r15, rsi
    r15 = v7252;

    // 0x1429b58f0: mov rcx, r15
    rcx = v7263;

    // 0x1429b58f7: mov rdi, r15
    rdi = v7263;

    // 0x1429b5904: mov r12, qword ptr [rbp - 0x28]
    r12 = v5078;

    // 0x1429b591d: mov rcx, rdi
    rcx = v7314;

    // 0x1429b5923: sub rcx, r9
    rcx = v7334;

    // 0x1429b5936: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3894;

    // 0x1429b5947: mov r15, qword ptr [rbp - 0x80]
    r15 = v3556;

    // 0x1429b594b: xor r15, rsi
    r15 = v7377;

    // 0x1429b5952: mov rcx, r15
    rcx = v7388;

    // 0x1429b5959: mov r11, r15
    r11 = v7388;

    // 0x1429b5972: mov rcx, r11
    rcx = v7428;

    // 0x1429b5978: sub rcx, r9
    rcx = v7448;

    // 0x1429b597b: imul rax, r12
    rax = v7360;

    // 0x1429b597f: mov rbx, r12
    rbx = v7296;

    // 0x1429b59b2: mov r9, qword ptr [rbp - 0x88]
    r9 = v3240;

    // 0x1429b59c2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4095;

    // 0x1429b59cd: imul rsi, rdi
    rsi = v7488;

    // 0x1429b59d8: mov r8, qword ptr [rbp - 0x108]
    r8 = v2974;

    // 0x1429b59df: sub r8, rdx
    r8 = v7600;

    // 0x1429b59e2: mov r11, qword ptr [rbp - 0x18]
    r11 = v6359;

    // 0x1429b59e6: or r11, qword ptr [rbp - 0x48]
    r11 = v3357;

    // 0x1429b59ea: mov rcx, r11
    rcx = v7612;

    // 0x1429b59ed: imul rcx, r8
    rcx = v7602;

    // 0x1429b59f1: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6210;

    // 0x1429b59f8: mov rsi, r13
    rsi = v7625;

    // 0x1429b59fb: sub rsi, rdx
    rsi = v7627;

    // 0x1429b59fe: add rdx, rcx
    rdx = v7621;

    // 0x1429b5a01: sub rsi, rcx
    rsi = t64;

    // 0x1429b5a04: sub r8, rcx
    r8 = t65;

    // 0x1429b5a07: mov r12, qword ptr [rbp - 0x20]
    r12 = v6544;

    // 0x1429b5a0b: imul rsi, r12
    rsi = v7645;

    // 0x1429b5a0f: add rdx, rsi
    rdx = t66;

    // 0x1429b5a12: sub r8, rsi
    r8 = t67;

    // 0x1429b5a15: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7212;

    // 0x1429b5a1c: mov rsi, rcx
    rsi = v7685;

    // 0x1429b5a1f: mov rax, qword ptr [rbp - 0x30]
    rax = v6839;

    // 0x1429b5a23: or rsi, rax
    rsi = v7692;

    // 0x1429b5a2d: imul rsi, r8
    rsi = v7675;

    // 0x1429b5a31: add rsi, rdx
    rsi = t68;

    // 0x1429b5a41: mov r8, qword ptr [rbp - 0x110]
    r8 = v2987;

    // 0x1429b5a48: sub r8, rdx
    r8 = t69;

    // 0x1429b5a55: add rdi, r8
    rdi = t70;

    // 0x1429b5a58: mov r8, r11
    r8 = v7612;

    // 0x1429b5a5b: imul r8, rdi
    r8 = v7754;

    // 0x1429b5a6c: add r10, qword ptr [rbp - 0x90]
    r10 = t71;

    // 0x1429b5a73: sub r10, rdx
    r10 = t72;

    // 0x1429b5a76: sub r10, r8
    r10 = t73;

    // 0x1429b5a83: add r15, r10
    r15 = t74;

    // 0x1429b5a86: sub rdi, r8
    rdi = t75;

    // 0x1429b5a89: add r8, rdx
    r8 = t76;

    // 0x1429b5a8c: mov rdx, rax
    rdx = v7694;

    // 0x1429b5a8f: or rdx, r12
    rdx = v7661;

    // 0x1429b5a92: imul r15, rdx
    r15 = v7803;

    // 0x1429b5a96: sub rdi, r15
    rdi = t77;

    // 0x1429b5a99: add r8, r15
    r8 = t78;

    // 0x1429b5aa6: add r10, r8
    r10 = t79;

    // 0x1429b5aac: imul rdi, rcx
    rdi = v7840;

    // 0x1429b5ab0: add r10, rdi
    r10 = t80;

    // 0x1429b5ab3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6686;

    // 0x1429b5ac1: mov r15, qword ptr [rbp - 0x118]
    r15 = v3000;

    // 0x1429b5ac8: sub r15, r13
    r15 = t81;

    // 0x1429b5ad1: mov r8b, byte ptr [rbp - 1]
    r8 = t82;

    // 0x1429b5adf: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1429b5ae6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7581;

    // 0x1429b5af8: setne sil
    rsi = t83;

    // 0x1429b5afc: or sil, r8b
    rsi = t83;

    // 0x1429b5aff: and sil, dil
    rsi = t84;

    // 0x1429b5b06: or rsi, rcx
    rsi = v7866;

    // 0x1429b5b09: imul rsi, r15
    rsi = v7896;

    // 0x1429b5b0d: add rsi, r13
    rsi = t85;

    // 0x1429b5b22: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4095;

    // 0x1429b5b43: or rsi, rdi
    rsi = v8054;

    // 0x1429b5b46: mov r15, qword ptr [rbp - 0x120]
    r15 = v3039;

    // 0x1429b5b4d: sub r15, rsi
    r15 = v8068;

    // 0x1429b5b50: mov rdi, r11
    rdi = v7612;

    // 0x1429b5b53: imul rdi, r15
    rdi = v8070;

    // 0x1429b5b64: sub r8, rsi
    r8 = v8086;

    // 0x1429b5b67: sub r8, rdi
    r8 = t86;

    // 0x1429b5b74: add r10, r8
    r10 = t87;

    // 0x1429b5b77: add rsi, rdi
    rsi = v8080;

    // 0x1429b5b7a: mov r8, r15
    r8 = v8070;

    // 0x1429b5b80: imul r10, rdx
    r10 = v8111;

    // 0x1429b5b84: add rsi, r10
    rsi = t88;

    // 0x1429b5b87: sub r8, r10
    r8 = t89;

    // 0x1429b5b8a: imul r8, rcx
    r8 = v8149;

    // 0x1429b5b8e: add r8, rsi
    r8 = t90;

    // 0x1429b5ba6: mov r10, qword ptr [rbp - 0x80]
    r10 = v3556;

    // 0x1429b5bba: mov r8, r11
    r8 = v7612;

    // 0x1429b5bbd: imul r8, r10
    r8 = v8201;

    // 0x1429b5bcd: imul r14, rdx
    r14 = v8231;

    // 0x1429b5be4: imul r10, rcx
    r10 = v8251;

    // 0x1429b5c00: mov r8, qword ptr [rbp - 0x128]
    r8 = v3052;

    // 0x1429b5c07: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4318;

    // 0x1429b5c0e: sub r8, r9
    r8 = v8309;

    // 0x1429b5c11: imul r11, r8
    r11 = v8313;

    // 0x1429b5c15: sub rsi, r9
    rsi = v8302;

    // 0x1429b5c18: sub rsi, r11
    rsi = t91;

    // 0x1429b5c25: add rdi, rsi
    rdi = t92;

    // 0x1429b5c28: imul rdi, rdx
    rdi = v8343;

    // 0x1429b5c2c: lea rdx, [r11 + r9]
    rdx = v8321;

    // 0x1429b5c30: mov rsi, r8
    rsi = v8313;

    // 0x1429b5c36: add rdx, rdi
    rdx = t93;

    // 0x1429b5c39: sub rsi, rdi
    rsi = t94;

    // 0x1429b5c3c: imul rsi, rcx
    rsi = v8375;

    // 0x1429b5c40: add rsi, rdx
    rsi = t95;

    // 0x1429b5c4b: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2961;

    // 0x1429b5c52: mov rax, r15
    rax = v8406;

    // 0x1429b5c58: mov rsi, rax
    rsi = v8410;

    // 0x1429b5c5b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5973;

    // 0x1429b5c74: sub rsi, rdx
    rsi = v8422;

    // 0x1429b5c77: add rdx, rcx
    rdx = v8420;

    // 0x1429b5c87: mov r13, qword ptr [rbp - 0x30]
    r13 = v6839;

    // 0x1429b5c99: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4869;

    // 0x1429b5ca0: mov r10, r11
    r10 = v8478;

    // 0x1429b5ca3: xor r10, r9
    r10 = v8476;

    // 0x1429b5caa: mov rcx, r10
    rcx = v8489;

    // 0x1429b5cb1: mov rdi, r10
    rdi = v8489;

    // 0x1429b5cbb: add rdx, r8
    rdx = v8452;

    // 0x1429b5cbe: sub rsi, r8
    rsi = v8444;

    // 0x1429b5cd2: mov r10, r11
    r10 = v8478;

    // 0x1429b5cd5: xor r10, r8
    r10 = v8545;

    // 0x1429b5cdc: mov rcx, r10
    rcx = v8556;

    // 0x1429b5ce3: mov r9, r10
    r9 = v8556;

    // 0x1429b5d11: mov r8, rdi
    r8 = v8614;

    // 0x1429b5d21: mov r10, qword ptr [rbp - 0x90]
    r10 = v3858;

    // 0x1429b5d28: lea r9, [rdi + r10]
    r9 = t96;

    // 0x1429b5d2c: and r9, rcx
    r9 = t97;

    // 0x1429b5d3c: mov r14, qword ptr [rbp - 0x10]
    r14 = v7212;

    // 0x1429b5d40: imul rcx, r14
    rcx = v8646;

    // 0x1429b5d47: shr r10, 0x23
    r10 = t98;

    // 0x1429b5d52: adc edi, r10d
    rdi = t99;

    // 0x1429b5d55: shl rdi, 0x23
    rdi = t100;

    // 0x1429b5d59: add rdi, r9
    rdi = t101;

    // 0x1429b5d5c: add rdi, rsi
    rdi = t102;

    // 0x1429b5d69: add r8, rdi
    r8 = t103;

    // 0x1429b5d6c: mov r10, qword ptr [rbp - 0x28]
    r10 = v7468;

    // 0x1429b5d70: imul r8, r10
    r8 = v8724;

    // 0x1429b5d74: sub rsi, r8
    rsi = t104;

    // 0x1429b5d81: add rdi, rsi
    rdi = t105;

    // 0x1429b5d84: mov rsi, r15
    rsi = v8406;

    // 0x1429b5d8d: add rdx, r8
    rdx = t106;

    // 0x1429b5d9a: add rcx, rdx
    rcx = t107;

    // 0x1429b5d9d: mov r15, qword ptr [rbp - 0x50]
    r15 = v7370;

    // 0x1429b5da1: imul rdi, r15
    rdi = v8748;

    // 0x1429b5da5: add rcx, rdi
    rcx = t108;

    // 0x1429b5dbe: mov r11, qword ptr [rbp - 0x98]
    r11 = v3026;

    // 0x1429b5dc9: mov rdi, rsi
    rdi = v8756;

    // 0x1429b5dcc: add rdx, rcx
    rdx = v8825;

    // 0x1429b5de0: imul rsi, r10
    rsi = v8847;

    // 0x1429b5e02: add rsi, rcx
    rsi = v8855;

    // 0x1429b5e12: imul rdx, r15
    rdx = v8869;

    // 0x1429b5e21: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6388;

    // 0x1429b5e25: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6870;

    // 0x1429b5e43: sub rax, rcx
    rax = v8950;

    // 0x1429b5e56: add rsi, rcx
    rsi = v8976;

    // 0x1429b5e66: imul rdx, r15
    rdx = v8968;

    // 0x1429b5e98: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3357;

    // 0x1429b5e9c: imul rax, rcx
    rax = v9054;

    // 0x1429b5eaa: imul rdx, rcx
    rdx = v9062;

    // 0x1429b5ec0: sub rdx, rcx
    rdx = v9064;

    // 0x1429b5ed0: imul rsi, qword ptr [rbp - 0x20]
    rsi = v9092;

    // 0x1429b5ee9: sub rdx, rdi
    rdx = v9104;

    // 0x1429b5ef9: imul r8, r14
    r8 = v9136;

    // 0x1429b5f0d: imul r9, r10
    r9 = v9158;

    // 0x1429b5f21: imul r10, r15
    r10 = v9180;

    // 0x1429b5f28: add rax, rcx
    rax = v9192;

    // 0x1429b5f2e: add rax, rdi
    rax = v9208;

    // 0x1429b5f51: pop rbp
    rbp = v2057;

    // 0x141475010: mov rbp, rsp
    rbp = v9279;

    // 0x14147501a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141475022: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v8905;

    // 0x14147502a: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v9035;

    // 0x141475032: mov r10, r12
    r10 = v7924;

    // 0x14147509d: mov rdx, rcx
    rdx = v9412;

    // 0x1414750a3: mov rdi, rdx
    rdi = v9416;

    // 0x1414750bd: mov rdi, r9
    rdi = v9301;

    // 0x1414750c0: add r12, r8
    r12 = v9448;

    // 0x1414750fb: add r9, r8
    r9 = v9514;

    // 0x141475112: add r14, rdx
    r14 = v9502;

    // 0x141475140: mov r10, rsi
    r10 = v9303;

    // 0x14147514a: mov rcx, r10
    rcx = v9609;

    // 0x141475151: mov r13, r10
    r13 = v9609;

    // 0x141475165: mov r15, rsi
    r15 = v9303;

    // 0x14147516f: mov rcx, r15
    rcx = v9649;

    // 0x141475176: mov rax, r15
    rax = v9649;

    // 0x141475198: mov rbx, rsi
    rbx = v9303;

    // 0x1414751a2: mov rcx, rbx
    rcx = v9711;

    // 0x1414751a9: mov rdx, rbx
    rdx = v9711;

    // 0x1414751c7: mov rbx, rsi
    rbx = v9303;

    // 0x1414751d1: mov rcx, rbx
    rcx = v9769;

    // 0x1414751d8: mov r15, rbx
    r15 = v9769;

    // 0x141475206: mov r15, qword ptr [rbp - 0x20]
    r15 = v7924;

    // 0x14147520a: mov rdx, qword ptr [r15 + 0x120]
    rdx = v2057;

    // 0x14147521f: imul rbx, rdx
    rbx = t109;

    // 0x141475223: add rbx, qword ptr [r15 + 0x48]
    rbx = t110;

    // 0x14147523c: add rdx, qword ptr [r15 + 0x88]
    rdx = t111;

    // 0x14147524a: mov rdx, r13
    rdx = v9685;

    // 0x14147527d: mov rcx, rsi
    rcx = v9954;

    // 0x141475284: mov rbx, rsi
    rbx = v9954;

    // 0x1414752df: mov rdx, qword ptr [r15 + 0x1a8]
    rdx = v9006;

    // 0x1414752f0: mov rbx, rdx
    rbx = v10081;

    // 0x1414752fa: mov rcx, rbx
    rcx = v10094;

    // 0x141475301: mov rax, rbx
    rax = v10094;

    // 0x14147531c: mov rbx, rdx
    rbx = v10081;

    // 0x141475326: mov rcx, rbx
    rcx = v10145;

    // 0x14147532d: mov r15, rbx
    r15 = v10145;

    // 0x141475358: mov r10, rdx
    r10 = v10081;

    // 0x141475362: mov rcx, r10
    rcx = v10212;

    // 0x141475369: mov r15, r10
    r15 = v10212;

    // 0x1414753a4: sub r10, r13
    r10 = v10290;

    // 0x1414753a7: imul r10, rsi
    r10 = v10292;

    // 0x1414753ae: mov r11, qword ptr [rbp - 0x20]
    r11 = v7924;

    // 0x1414753b2: mov rcx, qword ptr [r11]
    rcx = v7926;

    // 0x1414753b9: mov rcx, qword ptr [r11 + 8]
    rcx = v7725;

    // 0x1414753c1: mov rcx, qword ptr [r11 + 0x30]
    rcx = v7877;

    // 0x1414753c9: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v8161;

    // 0x1414753d7: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v8281;

    // 0x1414753e5: mov rcx, qword ptr [r11 + 0x170]
    rcx = v8387;

    // 0x1414753f3: mov rcx, qword ptr [r11 + 0x198]
    rcx = v8798;

    // 0x14147542f: mov r15, rdx
    r15 = v10081;

    // 0x141475439: mov rcx, r15
    rcx = v10436;

    // 0x141475440: mov r12, r15
    r12 = v10436;

    // 0x141475481: mov rdi, rsi
    rdi = v10519;

    // 0x141475499: mov rcx, rdx
    rcx = v10548;

    // 0x1414754a0: mov r8, rdx
    r8 = v10548;

    // 0x1414754bb: add r10, r13
    r10 = v10300;

    // 0x1414754be: mov rcx, r8
    rcx = v10588;

    // 0x1414754df: mov rsi, r11
    rsi = v10406;

    // 0x1414754e2: xor rsi, rdx
    rsi = v10638;

    // 0x1414754e9: mov rcx, rsi
    rcx = v10649;

    // 0x1414754f0: mov rdi, rsi
    rdi = v10649;

    // 0x1414754fa: add rax, r10
    rax = v10606;

    // 0x14147550e: mov r8, r11
    r8 = v10406;

    // 0x141475511: xor r8, rdx
    r8 = v10697;

    // 0x141475518: mov rcx, r8
    rcx = v10708;

    // 0x14147551f: mov rsi, r8
    rsi = v10708;

    // 0x14147554a: mov r8, r11
    r8 = v10406;

    // 0x14147554d: mov r14, r11
    r14 = v10406;

    // 0x141475550: xor r8, rdi
    r8 = v10764;

    // 0x141475557: mov rcx, r8
    rcx = v10777;

    // 0x14147555e: mov r9, r8
    r9 = v10777;

    // 0x14147557f: mov r8, qword ptr [rbp - 0x50]
    r8 = v9305;

    // 0x14147558f: mov r11, r8
    r11 = v10833;

    // 0x1414755b1: imul r13, rdi
    r13 = v10863;

    // 0x1414755c6: mov r8, r14
    r8 = v10768;

    // 0x1414755c9: mov rbx, r14
    rbx = v10768;

    // 0x1414755cc: xor r8, rdx
    r8 = v10897;

    // 0x1414755d3: mov rcx, r8
    rcx = v10910;

    // 0x1414755da: mov r9, r8
    r9 = v10910;

    // 0x14147560d: mov r9, r14
    r9 = v10768;

    // 0x141475610: xor r9, r8
    r9 = v10983;

    // 0x141475617: mov rcx, r9
    rcx = v10994;

    // 0x14147561e: mov r10, r9
    r10 = v10994;

    // 0x14147563c: mov rsi, r10
    rsi = v11043;

    // 0x14147564f: mov r14, qword ptr [rbp - 0x58]
    r14 = v10339;

    // 0x141475653: mov r10, r14
    r10 = v11081;

    // 0x141475656: xor r10, rdi
    r10 = t112;

    // 0x141475659: imul r10, rdi
    r10 = t113;

    // 0x14147565d: mov rcx, r10
    rcx = v11092;

    // 0x141475660: shr rcx, 0x3c
    rcx = t114;

    // 0x141475664: mov r8, r10
    r8 = v11092;

    // 0x141475667: shr r8, 0x20
    r8 = t115;

    // 0x14147566b: shr r8, cl
    r8 = t116;

    // 0x14147567b: xor r8, r10
    r8 = t117;

    // 0x14147567e: imul r8, rdi
    r8 = t118;

    // 0x14147568c: mov r10, r14
    r10 = v11081;

    // 0x14147568f: mov r15, r14
    r15 = v11081;

    // 0x141475692: xor r10, rdi
    r10 = t119;

    // 0x141475695: imul r10, rdi
    r10 = t120;

    // 0x141475699: mov rcx, r10
    rcx = v11155;

    // 0x14147569c: shr rcx, 0x3c
    rcx = t121;

    // 0x1414756a0: mov rsi, r10
    rsi = v11155;

    // 0x1414756a3: shr rsi, 0x20
    rsi = t122;

    // 0x1414756a7: shr rsi, cl
    rsi = t123;

    // 0x1414756aa: xor rsi, r10
    rsi = t124;

    // 0x1414756ad: imul rsi, rdi
    rsi = t125;

    // 0x1414756b1: xor r8, rsi
    r8 = t126;

    // 0x1414756be: xor rdi, r8
    rdi = t127;

    // 0x1414756cb: xor r14, r10
    r14 = t128;

    // 0x1414756ce: imul r14, r10
    r14 = t129;

    // 0x1414756d2: mov rcx, r14
    rcx = v11220;

    // 0x1414756d5: shr rcx, 0x3c
    rcx = t130;

    // 0x1414756d9: mov r8, r14
    r8 = v11220;

    // 0x1414756dc: shr r8, 0x20
    r8 = t131;

    // 0x1414756e0: shr r8, cl
    r8 = t132;

    // 0x1414756e3: xor r8, r14
    r8 = t133;

    // 0x1414756e6: imul r8, r10
    r8 = t134;

    // 0x1414756ea: xor r8, rsi
    r8 = t135;

    // 0x1414756f7: mov r14, r15
    r14 = v11146;

    // 0x1414756fa: xor r14, r10
    r14 = t136;

    // 0x1414756fd: imul r14, r10
    r14 = t137;

    // 0x141475701: mov rcx, r14
    rcx = v11278;

    // 0x141475704: shr rcx, 0x3c
    rcx = t138;

    // 0x141475708: mov r15, r14
    r15 = v11278;

    // 0x14147570b: shr r15, 0x20
    r15 = t139;

    // 0x14147570f: shr r15, cl
    r15 = t140;

    // 0x14147571c: xor r12, r8
    r12 = t141;

    // 0x14147571f: or r12, rdi
    r12 = t142;

    // 0x141475722: xor r15, r14
    r15 = t143;

    // 0x141475725: imul r15, r10
    r15 = t144;

    // 0x141475729: xor r15, rsi
    r15 = t145;

    // 0x141475736: xor rsi, r15
    rsi = t146;

    // 0x141475739: mov r14, rdx
    r14 = v11025;

    // 0x141475744: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9360;

    // 0x141475751: add r8, r9
    r8 = v11378;

    // 0x141475769: mov r15, rdi
    r15 = v11398;

    // 0x141475773: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10391;

    // 0x141475777: shr edi, 0xc
    rdi = t147;

    // 0x14147577d: or rsi, r12
    rsi = t148;

    // 0x141475780: setne r10b
    r10 = t149;

    // 0x141475789: mov r10, rdx
    r10 = v11450;

    // 0x14147578c: add r8, rcx
    r8 = v11380;

    // 0x1414757a3: add rax, r9
    rax = v11485;

    // 0x1414757a6: add rax, rcx
    rax = v11493;

    // 0x1414757bf: mov r12, rbx
    r12 = v10901;

    // 0x1414757c2: mov rax, rbx
    rax = v10901;

    // 0x1414757cc: add r13, rsi
    r13 = v11511;

    // 0x1414757e2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10326;

    // 0x1414757e6: sub rbx, rax
    rbx = v11590;

    // 0x1414757ef: or rcx, r14
    rcx = v11350;

    // 0x1414757f2: mov r14, rcx
    r14 = v11609;

    // 0x1414757f5: mov r9, rcx
    r9 = v11609;

    // 0x1414757fc: or r14, r10
    r14 = v11457;

    // 0x1414757ff: mov rcx, rbx
    rcx = v11592;

    // 0x141475806: add rcx, rax
    rcx = v11540;

    // 0x141475831: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10339;

    // 0x141475835: imul rsi, rdx
    rsi = t150;

    // 0x141475839: lea rdi, [rcx + rdx]
    rdi = t151;

    // 0x14147583d: add rsi, rcx
    rsi = t152;

    // 0x141475844: sub rsi, rdi
    rsi = v11692;

    // 0x141475847: add rdi, rax
    rdi = v11665;

    // 0x141475857: mov rdx, r10
    rdx = v11457;

    // 0x141475862: add r11, rsi
    r11 = v11722;

    // 0x14147586f: add rax, qword ptr [rbp - 0xa0]
    rax = t153;

    // 0x141475880: imul rsi, qword ptr [rbp - 0x18]
    rsi = t154;

    // 0x14147588f: add r10, rsi
    r10 = t155;

    // 0x14147589e: or rsi, rdx
    rsi = v11792;

    // 0x1414758a1: imul rax, rsi
    rax = v11757;

    // 0x1414758a5: add r10, rax
    r10 = t156;

    // 0x1414758b2: add rax, qword ptr [rbp - 0xb0]
    rax = t157;

    // 0x1414758b9: imul rax, rsi
    rax = v11820;

    // 0x1414758d9: add r9, rax
    r9 = t158;

    // 0x1414758e1: mov rsi, r12
    rsi = v11536;

    // 0x1414758e8: mov r8, r12
    r8 = v11536;

    // 0x14147591d: or rsi, rax
    rsi = v11940;

    // 0x141475947: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7924;

    // 0x14147594e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11644;

    // 0x141475983: or rax, r8
    rax = v12126;

    // 0x141475986: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10352;

    // 0x14147598d: sub rcx, rax
    rcx = v12140;

    // 0x141475994: add rcx, rax
    rcx = v12133;

    // 0x1414759a4: mov rax, qword ptr [rbp - 0x98]
    rax = v10365;

    // 0x1414759ab: sub rax, qword ptr [rbp - 0x38]
    rax = t159;

    // 0x1414759b7: mov r9, qword ptr [rbp - 0x60]
    r9 = v10519;

    // 0x1414759bb: or r8, r9
    r8 = v12201;

    // 0x1414759cc: mov r12, qword ptr [rbp - 0x50]
    r12 = v9305;

    // 0x1414759e0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9901;

    // 0x1414759e7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10313;

    // 0x1414759f3: mov rax, qword ptr [rbp - 0x18]
    rax = v9836;

    // 0x1414759f7: sub rax, rdi
    rax = t160;

    // 0x1414759fa: add rsi, rax
    rsi = t161;

    // 0x1414759fd: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10277;

    // 0x141475a04: imul rsi, rdi
    rsi = v12262;

    // 0x141475a08: add rcx, rsi
    rcx = t162;

    // 0x141475a0b: neg rcx
    rcx = t163;

    // 0x141475a0e: mov rax, rcx
    rax = v12284;

    // 0x141475a11: sub rax, rdx
    rax = t164;

    // 0x141475a1e: add rdx, rax
    rdx = t165;

    // 0x141475a21: mov rax, r9
    rax = v12201;

    // 0x141475a2c: sub rcx, rdx
    rcx = v12284;

    // 0x141475a2f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11043;

    // 0x141475a33: add rdx, rcx
    rdx = t166;

    // 0x141475a36: mov r9, rcx
    r9 = v12329;

    // 0x141475a43: add r10, rdx
    r10 = t167;

    // 0x141475a5f: add r13, rbx
    r13 = v12365;

    // 0x141475a62: imul r13, rdi
    r13 = v12367;

    // 0x141475a66: mov r11, qword ptr [rbp - 0x80]
    r11 = v11025;

    // 0x141475a82: sub rbx, r15
    rbx = v12385;

    // 0x141475a92: mov rax, qword ptr [rbp - 0xa8]
    rax = v10871;

    // 0x141475a99: imul rdi, rax
    rdi = v12417;

    // 0x141475ab1: or r11, rax
    r11 = v12425;

    // 0x141475ac1: mov rax, qword ptr [rbp - 0x38]
    rax = v10391;

    // 0x141475ac5: sub r14, rax
    r14 = t168;

    // 0x141475ac8: sub r14, r8
    r14 = v12471;

    // 0x141475ad5: add r12, r14
    r12 = t169;

    // 0x141475ad8: imul r12, r11
    r12 = v12489;

    // 0x141475adc: add r12, r8
    r12 = v12497;

    // 0x141475ae9: imul r8, rax
    r8 = t170;

    // 0x141475aed: lea r11, [r12 + rax]
    r11 = t171;

    // 0x141475af1: sub r8, r12
    r8 = t172;

    // 0x141475af4: neg r12
    r12 = t173;

    // 0x141475af7: mov rax, qword ptr [rbp - 0x88]
    rax = v11398;

    // 0x141475b02: add r11, r12
    r11 = v12515;

    // 0x141475b05: sub r8, r12
    r8 = v12517;

    // 0x141475b08: mov r12, qword ptr [rbp - 0x40]
    r12 = v11457;

    // 0x141475b10: add r8, r11
    r8 = v12539;

    // 0x141475b13: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7924;

    // 0x141475b28: mov r11, qword ptr [rbp - 0xd0]
    r11 = v10378;

    // 0x141475b2f: imul r8, r11
    r8 = t174;

    // 0x141475b33: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10410;

    // 0x141475b3a: sub r11, r14
    r11 = v12584;

    // 0x141475b42: sub r8, r14
    r8 = v12586;

    // 0x141475b45: add r14, r11
    r14 = v12600;

    // 0x141475b48: sub r8, r11
    r8 = v12604;

    // 0x141475b4f: add r8, r14
    r8 = v12612;

    // 0x141475b59: sub r9, r10
    r9 = v12347;

    // 0x141475b66: add r8, r9
    r8 = t175;

    // 0x141475b6d: sub r9, r8
    r9 = v12651;

    // 0x141475b7a: add r11, r9
    r11 = t176;

    // 0x141475b7d: add rsi, qword ptr [rbp - 0x10]
    rsi = t177;

    // 0x141475b81: add rsi, qword ptr [rbp - 0x18]
    rsi = v12691;

    // 0x141475b85: add rsi, r10
    rsi = v12699;

    // 0x141475b88: add rsi, r8
    rsi = v12707;

    // 0x141475b95: add r8, rsi
    r8 = t178;

    // 0x141475b9c: add r8, r11
    r8 = v12725;

    // 0x141475b9f: mov r11, rcx
    r11 = v12569;

    // 0x141475ba9: mov r10, qword ptr [rbp - 0x70]
    r10 = v9456;

    // 0x141475bad: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10313;

    // 0x141475bd4: add r9, r8
    r9 = v12780;

    // 0x141475c08: sub rbx, rdx
    rbx = v12431;

    // 0x141475c1c: sub rbx, r8
    rbx = v12842;

    // 0x141475c30: add rsi, r10
    rsi = v12758;

    // 0x141475c36: add rsi, r15
    rsi = v12894;

    // 0x141475c3c: add rsi, rdx
    rsi = v12910;

    // 0x141475c3f: add rsi, r8
    rsi = v12918;

    // 0x141475c42: add rsi, r9
    rsi = v12926;

    // 0x141475c56: mov r12, r11
    r12 = v12745;

    // 0x141475c60: pop rbp
    rbp = v9274;

    // 0x140489182: mov rsp, r12
    rsp = v12960;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12052;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11747;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11810;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11848;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12154;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12561;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v12632;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12994;

    // 0x14014ff7b: mov rax, rcx
    rax = v12988;

    // 0x14014ff88: mov r10, rsi
    r10 = v13122;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13130;

    // 0x14014ff96: mov rcx, r10
    rcx = v13130;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13044;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v13018;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v13186;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v13249;

    // 0x140097d94: mov rax, rcx
    rax = v13226;

    // 0x140097da1: mov r10, rcx
    r10 = v13226;

    // 0x140097da8: mov rsi, r10
    rsi = v13307;

    // 0x140097daf: mov rcx, r10
    rcx = v13307;

    // 0x140097db6: shr rsi, cl
    rsi = v13313;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v13362;

    // 0x140097e1c: mov rax, r10
    rax = v13399;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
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
    *(uint8_t*)0x7fff001fee97 = t193;
    *(uint8_t*)0x7fff001fee96 = t194;
    *(uint8_t*)0x7fff001fee95 = t195;
    *(uint8_t*)0x7fff001fee94 = t196;
    *(uint8_t*)0x7fff001fee93 = t197;
    *(uint8_t*)0x7fff001fee92 = t198;
    *(uint8_t*)0x7fff001fee91 = t199;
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
    *(uint8_t*)0x7fff001feecf = t200;
    *(uint8_t*)0x7fff001feece = t201;
    *(uint8_t*)0x7fff001feecd = t202;
    *(uint8_t*)0x7fff001feecc = t203;
    *(uint8_t*)0x7fff001feecb = t204;
    *(uint8_t*)0x7fff001feeca = t205;
    *(uint8_t*)0x7fff001feec9 = t206;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001fef2f = t214;
    *(uint8_t*)0x7fff001fef2e = t215;
    *(uint8_t*)0x7fff001fef2d = t216;
    *(uint8_t*)0x7fff001fef2c = t217;
    *(uint8_t*)0x7fff001fef2b = t218;
    *(uint8_t*)0x7fff001fef2a = t219;
    *(uint8_t*)0x7fff001fef29 = t220;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t221;
    *(uint8_t*)0x7fff001fef3e = t222;
    *(uint8_t*)0x7fff001fef3d = t223;
    *(uint8_t*)0x7fff001fef3c = t224;
    *(uint8_t*)0x7fff001fef3b = t225;
    *(uint8_t*)0x7fff001fef3a = t226;
    *(uint8_t*)0x7fff001fef39 = t227;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t228;
    *(uint8_t*)0x7fff001fef46 = t229;
    *(uint8_t*)0x7fff001fef45 = t230;
    *(uint8_t*)0x7fff001fef44 = t231;
    *(uint8_t*)0x7fff001fef43 = t232;
    *(uint8_t*)0x7fff001fef42 = t233;
    *(uint8_t*)0x7fff001fef41 = t234;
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
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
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
    *(uint8_t*)0x7fff001fef97 = t242;
    *(uint8_t*)0x7fff001fef96 = t243;
    *(uint8_t*)0x7fff001fef95 = t244;
    *(uint8_t*)0x7fff001fef94 = t245;
    *(uint8_t*)0x7fff001fef93 = t246;
    *(uint8_t*)0x7fff001fef92 = t247;
    *(uint8_t*)0x7fff001fef91 = t248;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t249;
    *(uint8_t*)0x7fff001fef9e = t250;
    *(uint8_t*)0x7fff001fef9d = t251;
    *(uint8_t*)0x7fff001fef9c = t252;
    *(uint8_t*)0x7fff001fef9b = t253;
    *(uint8_t*)0x7fff001fef9a = t254;
    *(uint8_t*)0x7fff001fef99 = t255;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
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

    // 0x140472a39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018579d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401857ae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429b4a65: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429b4a9f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7c320847e72d92e7;

    // 0x1429b4ab3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7c320847e72d92e8;

    // 0x1429b4ac4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t263;
    *(uint8_t*)0x7fff001fee1e = t264;
    *(uint8_t*)0x7fff001fee1d = t265;
    *(uint8_t*)0x7fff001fee1c = t266;
    *(uint8_t*)0x7fff001fee1b = t267;
    *(uint8_t*)0x7fff001fee1a = t268;
    *(uint8_t*)0x7fff001fee19 = t269;
    *(uint64_t*)0x7fff001fee18 = v2842;

    // 0x1429b4adc: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x1429b4b0b: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1429b4b16: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2961;

    // 0x1429b4b22: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t270;
    *(uint8_t*)0x7fff001fed2e = t271;
    *(uint8_t*)0x7fff001fed2d = t272;
    *(uint8_t*)0x7fff001fed2c = t273;
    *(uint8_t*)0x7fff001fed2b = t274;
    *(uint8_t*)0x7fff001fed2a = t275;
    *(uint8_t*)0x7fff001fed29 = t276;
    *(uint64_t*)0x7fff001fed28 = v2974;

    // 0x1429b4b2e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t277;
    *(uint8_t*)0x7fff001fed26 = t278;
    *(uint8_t*)0x7fff001fed25 = t279;
    *(uint8_t*)0x7fff001fed24 = t280;
    *(uint8_t*)0x7fff001fed23 = t281;
    *(uint8_t*)0x7fff001fed22 = t282;
    *(uint8_t*)0x7fff001fed21 = t283;
    *(uint64_t*)0x7fff001fed20 = v2987;

    // 0x1429b4b3d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t284;
    *(uint8_t*)0x7fff001fed1e = t285;
    *(uint8_t*)0x7fff001fed1d = t286;
    *(uint8_t*)0x7fff001fed1c = t287;
    *(uint8_t*)0x7fff001fed1b = t288;
    *(uint8_t*)0x7fff001fed1a = t289;
    *(uint8_t*)0x7fff001fed19 = t290;
    *(uint64_t*)0x7fff001fed18 = v3000;

    // 0x1429b4b4c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3013;

    // 0x1429b4b58: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3026;

    // 0x1429b4b67: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t291;
    *(uint8_t*)0x7fff001fed16 = t292;
    *(uint8_t*)0x7fff001fed15 = t293;
    *(uint8_t*)0x7fff001fed14 = t294;
    *(uint8_t*)0x7fff001fed13 = t295;
    *(uint8_t*)0x7fff001fed12 = t296;
    *(uint8_t*)0x7fff001fed11 = t297;
    *(uint64_t*)0x7fff001fed10 = v3039;

    // 0x1429b4b76: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t298;
    *(uint8_t*)0x7fff001fed0e = t299;
    *(uint8_t*)0x7fff001fed0d = t300;
    *(uint8_t*)0x7fff001fed0c = t301;
    *(uint8_t*)0x7fff001fed0b = t302;
    *(uint8_t*)0x7fff001fed0a = t303;
    *(uint8_t*)0x7fff001fed09 = t304;
    *(uint64_t*)0x7fff001fed08 = v3052;

    // 0x1429b4b87: mov qword ptr [rcx + rax], r15
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1429b4c03: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3147;

    // 0x1429b4c79: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b4c86: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3357;

    // 0x1429b4c8a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t305;
    *(uint8_t*)0x7fff001fee0e = t306;
    *(uint8_t*)0x7fff001fee0d = t307;
    *(uint8_t*)0x7fff001fee0c = t308;
    *(uint8_t*)0x7fff001fee0b = t309;
    *(uint8_t*)0x7fff001fee0a = t310;
    *(uint8_t*)0x7fff001fee09 = t311;
    *(uint64_t*)0x7fff001fee08 = v3251;

    // 0x1429b4cad: cmp r12, r9
    *(bytes<0>*)<sym> = 0xce049759c4ff788;

    // 0x1429b4cc6: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3240;

    // 0x1429b4cfd: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x10f = 0x0;
    *(uint8_t*)0x10e = 0x0;
    *(uint8_t*)0x10d = 0x0;
    *(uint8_t*)0x10c = 0x0;
    *(uint8_t*)0x10b = 0x0;
    *(uint8_t*)0x10a = 0x0;
    *(uint8_t*)0x109 = 0x0;
    *(uint64_t*)0x108 = v2792;

    // 0x1429b4d89: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v3556;

    // 0x1429b4db2: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3652;

    // 0x1429b4e04: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b4e4c: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3910;

    // 0x1429b4e88: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3894;

    // 0x1429b4ed7: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4095;

    // 0x1429b4f2a: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t312;
    *(uint8_t*)0x7fff001feda6 = t313;
    *(uint8_t*)0x7fff001feda5 = t314;
    *(uint8_t*)0x7fff001feda4 = t315;
    *(uint8_t*)0x7fff001feda3 = t316;
    *(uint8_t*)0x7fff001feda2 = t317;
    *(uint8_t*)0x7fff001feda1 = t318;
    *(uint64_t*)0x7fff001feda0 = v3858;

    // 0x1429b4f6e: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4079;

    // 0x1429b4f83: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4318;

    // 0x1429b4f9e: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4347;

    // 0x1429b4ffc: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4444;

    // 0x1429b50fb: cmp r10, rcx
    *(bytes<0>*)<sym> = v4753;

    // 0x1429b5102: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1429b5182: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4934;

    // 0x1429b519a: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4869;

    // 0x1429b51c3: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fed7f = t319;
    *(uint8_t*)0x7fff001fed7e = t320;
    *(uint8_t*)0x7fff001fed7d = t321;
    *(uint8_t*)0x7fff001fed7c = t322;
    *(uint8_t*)0x7fff001fed7b = t323;
    *(uint8_t*)0x7fff001fed7a = t324;
    *(uint8_t*)0x7fff001fed79 = t325;
    *(uint64_t*)0x7fff001fed78 = v4589;

    // 0x1429b51d5: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x78;
    *(uint8_t*)0x7fff001fed4e = 0x89;
    *(uint8_t*)0x7fff001fed4d = 0xa4;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0xe6;
    *(uint8_t*)0x7fff001fed4a = 0x2c;
    *(uint8_t*)0x7fff001fed49 = 0xf6;
    *(uint64_t*)0x7fff001fed48 = v4865;

    // 0x1429b51ea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b51f1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5078;

    // 0x1429b5233: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5158;

    // 0x1429b528c: mov byte ptr [r8 + rax], r10b
    *(uint8_t*)0x1af = 0x0;

    // 0x1429b534f: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x1ab = 0x0;
    *(uint8_t*)0x1aa = 0x0;
    *(uint8_t*)0x1a9 = 0x0;
    *(uint8_t*)0x1a8 = 0x1;
    *(uint32_t*)0x1a8 = 0x1;

    // 0x1429b544b: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b5453: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b549e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v5973;

    // 0x1429b556e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t326;
    *(uint8_t*)0x7fff001fed5e = t327;
    *(uint8_t*)0x7fff001fed5d = t328;
    *(uint8_t*)0x7fff001fed5c = t329;
    *(uint8_t*)0x7fff001fed5b = t330;
    *(uint8_t*)0x7fff001fed5a = t331;
    *(uint8_t*)0x7fff001fed59 = t332;
    *(uint64_t*)0x7fff001fed58 = v6210;

    // 0x1429b55aa: mov qword ptr [rcx + r12], r14
    *(uint64_t*)0x7fff001fed78 = v5915;

    // 0x1429b55c4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa3139721d3a177e5;

    // 0x1429b55f6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6359;

    // 0x1429b5604: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v6388;

    // 0x1429b5688: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6544;

    // 0x1429b56af: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6592;

    // 0x1429b56fa: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6686;

    // 0x1429b5744: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6768;

    // 0x1429b5783: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6839;

    // 0x1429b5791: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x2f;
    *(uint8_t*)0x7fff001fed56 = 0x5;
    *(uint8_t*)0x7fff001fed55 = 0x28;
    *(uint8_t*)0x7fff001fed54 = 0x13;
    *(uint8_t*)0x7fff001fed53 = 0x35;
    *(uint8_t*)0x7fff001fed52 = 0x15;
    *(uint8_t*)0x7fff001fed51 = 0xf7;
    *(uint64_t*)0x7fff001fed50 = v6870;

    // 0x1429b58bc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7212;

    // 0x1429b5919: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v7314;

    // 0x1429b596e: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v7428;

    // 0x1429b59c9: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v7370;

    // 0x1429b59d4: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7581;

    // 0x1429b5a29: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7468;

    // 0x1429b5aea: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v7926;

    // 0x1429b5aee: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
    *(uint64_t*)0x7fff001fee48 = v7725;

    // 0x1429b5af3: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
    *(uint64_t*)0x7fff001fee70 = v7877;

    // 0x1429b5b10: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t347;
    *(uint8_t*)0x7fff001feece = t348;
    *(uint8_t*)0x7fff001feecd = t349;
    *(uint8_t*)0x7fff001feecc = t350;
    *(uint8_t*)0x7fff001feecb = t351;
    *(uint8_t*)0x7fff001feeca = t352;
    *(uint8_t*)0x7fff001feec9 = t353;
    *(uint64_t*)0x7fff001feec8 = v7990;

    // 0x1429b5b91: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v8161;

    // 0x1429b5beb: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v8281;

    // 0x1429b5c43: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
    *(uint64_t*)0x7fff001fefb0 = v8387;

    // 0x1429b5d4f: cmp r9, r8
    *(bytes<0>*)<sym> = t368;

    // 0x1429b5d52: adc edi, r10d
    *(bytes<0>*)<sym> = t369;

    // 0x1429b5da8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t370;
    *(uint8_t*)0x7fff001fefde = t371;
    *(uint8_t*)0x7fff001fefdd = t372;
    *(uint8_t*)0x7fff001fefdc = t373;
    *(uint8_t*)0x7fff001fefdb = t374;
    *(uint8_t*)0x7fff001fefda = t375;
    *(uint8_t*)0x7fff001fefd9 = t376;
    *(uint64_t*)0x7fff001fefd8 = v8798;

    // 0x1429b5e19: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8905;

    // 0x1429b5e6d: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9006;

    // 0x1429b5e86: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v9035;

    // 0x14147500f: push rbp
    *(uint8_t*)0x7fff001fee37 = t377;
    *(uint8_t*)0x7fff001fee36 = t378;
    *(uint8_t*)0x7fff001fee35 = t379;
    *(uint8_t*)0x7fff001fee34 = t380;
    *(uint8_t*)0x7fff001fee33 = t381;
    *(uint8_t*)0x7fff001fee32 = t382;
    *(uint8_t*)0x7fff001fee31 = t383;
    *(uint64_t*)0x7fff001fee30 = v9274;

    // 0x141475035: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v7924;

    // 0x141475050: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdc5257c58748e37d;

    // 0x141475053: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141475063: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdc5257c58748e37e;

    // 0x141475069: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9360;

    // 0x141475077: cmp r11, rax
    *(bytes<0>*)<sym> = 0x12b7479c09415f00;

    // 0x141475088: cmp r11, rax
    *(bytes<0>*)<sym> = 0x12b7479c09415eff;

    // 0x14147512f: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v9456;

    // 0x141475211: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t384;
    *(uint8_t*)0x7fff001fee1e = t385;
    *(uint8_t*)0x7fff001fee1d = t386;
    *(uint8_t*)0x7fff001fee1c = t387;
    *(uint8_t*)0x7fff001fee1b = t388;
    *(uint8_t*)0x7fff001fee1a = t389;
    *(uint8_t*)0x7fff001fee19 = t390;
    *(uint64_t*)0x7fff001fee18 = v9836;

    // 0x141475227: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t391;
    *(uint8_t*)0x7fff001fed96 = t392;
    *(uint8_t*)0x7fff001fed95 = t393;
    *(uint8_t*)0x7fff001fed94 = t394;
    *(uint8_t*)0x7fff001fed93 = t395;
    *(uint8_t*)0x7fff001fed92 = t396;
    *(uint8_t*)0x7fff001fed91 = t397;
    *(uint64_t*)0x7fff001fed90 = v9855;

    // 0x141475243: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t398;
    *(uint8_t*)0x7fff001fed86 = t399;
    *(uint8_t*)0x7fff001fed85 = t400;
    *(uint8_t*)0x7fff001fed84 = t401;
    *(uint8_t*)0x7fff001fed83 = t402;
    *(uint8_t*)0x7fff001fed82 = t403;
    *(uint8_t*)0x7fff001fed81 = t404;
    *(uint64_t*)0x7fff001fed80 = v9880;

    // 0x141475250: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xa1;
    *(uint8_t*)0x7fff001fed5e = 0xf2;
    *(uint8_t*)0x7fff001fed5d = 0xe0;
    *(uint8_t*)0x7fff001fed5c = 0xb7;
    *(uint8_t*)0x7fff001fed5b = 0xe6;
    *(uint8_t*)0x7fff001fed5a = 0x86;
    *(uint8_t*)0x7fff001fed59 = 0x91;
    *(uint64_t*)0x7fff001fed58 = v9901;

    // 0x1414752a2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe40e364e3b57b8e0;

    // 0x1414752af: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10015;

    // 0x1414752c1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x314b41560d0344e9;

    // 0x1414752c4: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1414752d4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x314b41560d0344ea;

    // 0x1414752d7: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xaa;
    *(uint8_t*)0x7fff001fede6 = 0x1;
    *(uint8_t*)0x7fff001fede5 = 0x7e;
    *(uint8_t*)0x7fff001fede4 = 0x65;
    *(uint8_t*)0x7fff001fede3 = 0x41;
    *(uint8_t*)0x7fff001fede2 = 0xfb;
    *(uint8_t*)0x7fff001fede1 = 0x45;
    *(uint64_t*)0x7fff001fede0 = v9305;

    // 0x141475393: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10277;

    // 0x1414753b5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x95;
    *(uint8_t*)0x7fff001fedee = 0x80;
    *(uint8_t*)0x7fff001feded = 0x29;
    *(uint8_t*)0x7fff001fedec = 0xbe;
    *(uint8_t*)0x7fff001fedeb = 0x55;
    *(uint8_t*)0x7fff001fedea = 0xf0;
    *(uint8_t*)0x7fff001fede9 = 0xc4;
    *(uint64_t*)0x7fff001fede8 = v10313;

    // 0x1414753bd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
    *(uint64_t*)0x7fff001fee20 = v10326;

    // 0x1414753c5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t412;
    *(uint8_t*)0x7fff001fedde = t413;
    *(uint8_t*)0x7fff001feddd = t414;
    *(uint8_t*)0x7fff001feddc = t415;
    *(uint8_t*)0x7fff001feddb = t416;
    *(uint8_t*)0x7fff001fedda = t417;
    *(uint8_t*)0x7fff001fedd9 = t418;
    *(uint64_t*)0x7fff001fedd8 = v10339;

    // 0x1414753d0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t419;
    *(uint8_t*)0x7fff001feda6 = t420;
    *(uint8_t*)0x7fff001feda5 = t421;
    *(uint8_t*)0x7fff001feda4 = t422;
    *(uint8_t*)0x7fff001feda3 = t423;
    *(uint8_t*)0x7fff001feda2 = t424;
    *(uint8_t*)0x7fff001feda1 = t425;
    *(uint64_t*)0x7fff001feda0 = v10352;

    // 0x1414753de: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10365;

    // 0x1414753ec: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t426;
    *(uint8_t*)0x7fff001fed66 = t427;
    *(uint8_t*)0x7fff001fed65 = t428;
    *(uint8_t*)0x7fff001fed64 = t429;
    *(uint8_t*)0x7fff001fed63 = t430;
    *(uint8_t*)0x7fff001fed62 = t431;
    *(uint8_t*)0x7fff001fed61 = t432;
    *(uint64_t*)0x7fff001fed60 = v10378;

    // 0x1414753fa: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t433;
    *(uint8_t*)0x7fff001fedfe = t434;
    *(uint8_t*)0x7fff001fedfd = t435;
    *(uint8_t*)0x7fff001fedfc = t436;
    *(uint8_t*)0x7fff001fedfb = t437;
    *(uint8_t*)0x7fff001fedfa = t438;
    *(uint8_t*)0x7fff001fedf9 = t439;
    *(uint64_t*)0x7fff001fedf8 = v10391;

    // 0x14147541a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10410;

    // 0x141475454: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9590;

    // 0x14147546f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5d6b4945502e6903;

    // 0x141475484: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10519;

    // 0x1414754b4: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x9f;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0x76;
    *(uint8_t*)0x7fff001fed74 = 0x31;
    *(uint8_t*)0x7fff001fed73 = 0xd2;
    *(uint8_t*)0x7fff001fed72 = 0x1d;
    *(uint8_t*)0x7fff001fed71 = 0x21;
    *(uint64_t*)0x7fff001fed70 = v10588;

    // 0x141475589: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x84;

    // 0x1414755aa: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10871;

    // 0x1414755fd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4a31276f1bf43503;

    // 0x141475638: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xa0;
    *(uint8_t*)0x7fff001fee0e = 0x60;
    *(uint8_t*)0x7fff001fee0d = 0xb0;
    *(uint8_t*)0x7fff001fee0c = 0x4d;
    *(uint8_t*)0x7fff001fee0b = 0xc0;
    *(uint8_t*)0x7fff001fee0a = 0x52;
    *(uint8_t*)0x7fff001fee09 = 0x4e;
    *(uint64_t*)0x7fff001fee08 = v11043;

    // 0x14147573c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11025;

    // 0x14147576c: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11398;

    // 0x141475777: shr edi, 0xc
    *(bytes<0>*)<sym> = t440;

    // 0x1414757cf: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x7a;
    *(uint8_t*)0x7fff001fedbe = 0x73;
    *(uint8_t*)0x7fff001fedbd = 0x80;
    *(uint8_t*)0x7fff001fedbc = 0xfd;
    *(uint8_t*)0x7fff001fedbb = 0x99;
    *(uint8_t*)0x7fff001fedba = 0x33;
    *(uint8_t*)0x7fff001fedb9 = 0x10;
    *(uint64_t*)0x7fff001fedb8 = v11551;

    // 0x1414757f8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11609;

    // 0x141475809: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11644;

    // 0x14147585a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11457;

    // 0x1414758f8: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475901: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14147592c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475934: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475945: cmp edx, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14147594b: mov qword ptr [rdx], r13
    *(uint8_t*)0x7fff001fee47 = 0x7a;
    *(uint8_t*)0x7fff001fee46 = 0x73;
    *(uint8_t*)0x7fff001fee45 = 0x80;
    *(uint8_t*)0x7fff001fee44 = 0xfd;
    *(uint8_t*)0x7fff001fee43 = 0x99;
    *(uint8_t*)0x7fff001fee42 = 0x33;
    *(uint8_t*)0x7fff001fee41 = 0x10;
    *(uint64_t*)0x7fff001fee40 = v11551;

    // 0x141475952: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12052;

    // 0x141475956: mov qword ptr [rdx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x6e;
    *(uint8_t*)0x7fff001fee76 = 0xe;
    *(uint8_t*)0x7fff001fee75 = 0xf6;
    *(uint8_t*)0x7fff001fee74 = 0x51;
    *(uint8_t*)0x7fff001fee73 = 0x5c;
    *(uint8_t*)0x7fff001fee72 = 0x70;
    *(uint8_t*)0x7fff001fee71 = 0x10;
    *(uint64_t*)0x7fff001fee70 = v11747;

    // 0x14147595a: mov qword ptr [rdx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t441;
    *(uint8_t*)0x7fff001fee8e = t442;
    *(uint8_t*)0x7fff001fee8d = t443;
    *(uint8_t*)0x7fff001fee8c = t444;
    *(uint8_t*)0x7fff001fee8b = t445;
    *(uint8_t*)0x7fff001fee8a = t446;
    *(uint8_t*)0x7fff001fee89 = t447;
    *(uint64_t*)0x7fff001fee88 = v11810;

    // 0x14147595e: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t448;
    *(uint8_t*)0x7fff001feece = t449;
    *(uint8_t*)0x7fff001feecd = t450;
    *(uint8_t*)0x7fff001feecc = t451;
    *(uint8_t*)0x7fff001feecb = t452;
    *(uint8_t*)0x7fff001feeca = t453;
    *(uint8_t*)0x7fff001feec9 = t454;
    *(uint64_t*)0x7fff001feec8 = v11848;

    // 0x141475997: mov qword ptr [rdx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12154;

    // 0x1414759ef: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x37;
    *(uint8_t*)0x7fff001fee26 = 0x73;
    *(uint8_t*)0x7fff001fee25 = 0xa;
    *(uint8_t*)0x7fff001fee24 = 0x76;
    *(uint8_t*)0x7fff001fee23 = 0x3c;
    *(uint8_t*)0x7fff001fee22 = 0x77;
    *(uint8_t*)0x7fff001fee21 = 0x56;
    *(uint64_t*)0x7fff001fee20 = v12239;

    // 0x141475a28: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12314;

    // 0x141475b17: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t455;
    *(uint8_t*)0x7fff001fef36 = t456;
    *(uint8_t*)0x7fff001fef35 = t457;
    *(uint8_t*)0x7fff001fef34 = t458;
    *(uint8_t*)0x7fff001fef33 = t459;
    *(uint8_t*)0x7fff001fef32 = t460;
    *(uint8_t*)0x7fff001fef31 = t461;
    *(uint64_t*)0x7fff001fef30 = v12561;

    // 0x141475b52: mov qword ptr [rcx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12632;

    // 0x141475ba2: mov qword ptr [rcx + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t462;
    *(uint8_t*)0x7fff001fefde = t463;
    *(uint8_t*)0x7fff001fefdd = t464;
    *(uint8_t*)0x7fff001fefdc = t465;
    *(uint8_t*)0x7fff001fefdb = t466;
    *(uint8_t*)0x7fff001fefda = t467;
    *(uint8_t*)0x7fff001fefd9 = t468;
    *(uint64_t*)0x7fff001fefd8 = v12737;

    // 0x141475bd7: mov qword ptr [r11 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v12788;

    // 0x141475bf2: mov qword ptr [r11 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v12817;

    // 0x140489185: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x14048918a;

    // 0x140489192: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x140489196;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t469;
    *(uint8_t*)0x7fff001feff6 = t470;
    *(uint8_t*)0x7fff001feff5 = t471;
    *(uint8_t*)0x7fff001feff4 = t472;
    *(uint8_t*)0x7fff001feff3 = t473;
    *(uint8_t*)0x7fff001feff2 = t474;
    *(uint8_t*)0x7fff001feff1 = t475;
    *(uint64_t*)0x7fff001feff0 = v13000;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t476;
    *(uint8_t*)0x7fff001fefee = t477;
    *(uint8_t*)0x7fff001fefed = t478;
    *(uint8_t*)0x7fff001fefec = t479;
    *(uint8_t*)0x7fff001fefeb = t480;
    *(uint8_t*)0x7fff001fefea = t481;
    *(uint8_t*)0x7fff001fefe9 = t482;
    *(uint64_t*)0x7fff001fefe8 = v13008;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t483;
    *(uint8_t*)0x7fff001fefe6 = t484;
    *(uint8_t*)0x7fff001fefe5 = t485;
    *(uint8_t*)0x7fff001fefe4 = t486;
    *(uint8_t*)0x7fff001fefe3 = t487;
    *(uint8_t*)0x7fff001fefe2 = t488;
    *(uint8_t*)0x7fff001fefe1 = t489;
    *(uint64_t*)0x7fff001fefe0 = v13040;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t490;
    *(uint8_t*)0x7fff001fefde = t491;
    *(uint8_t*)0x7fff001fefdd = t492;
    *(uint8_t*)0x7fff001fefdc = t493;
    *(uint8_t*)0x7fff001fefdb = t494;
    *(uint8_t*)0x7fff001fefda = t495;
    *(uint8_t*)0x7fff001fefd9 = t496;
    *(uint64_t*)0x7fff001fefd8 = v13038;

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
    *(uint8_t*)0x7fff001fefa7 = 0x6e;
    *(uint8_t*)0x7fff001fefa6 = 0xe;
    *(uint8_t*)0x7fff001fefa5 = 0xf6;
    *(uint8_t*)0x7fff001fefa4 = 0x51;
    *(uint8_t*)0x7fff001fefa3 = 0x5c;
    *(uint8_t*)0x7fff001fefa2 = 0x70;
    *(uint8_t*)0x7fff001fefa1 = 0x10;
    *(uint64_t*)0x7fff001fefa0 = v13122;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13159;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x16;
    *(uint8_t*)0x7fff001fef96 = 0xe1;
    *(uint8_t*)0x7fff001fef95 = 0x72;
    *(uint8_t*)0x7fff001fef94 = 0x3a;
    *(uint8_t*)0x7fff001fef93 = 0xc;
    *(uint8_t*)0x7fff001fef92 = 0x47;
    *(uint8_t*)0x7fff001fef91 = 0x6b;
    *(uint64_t*)0x7fff001fef90 = v13172;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
