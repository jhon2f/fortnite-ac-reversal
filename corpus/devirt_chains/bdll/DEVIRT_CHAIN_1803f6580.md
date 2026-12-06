# Devirtualized pseudocode — chain bdll_1803f6580

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f6580` |
| seed | `0x45067b002cd9f6ae` |
| insns_emulated | `4000` |
| expected_insns | `1839` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x76578f2b551596e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1752 |
| raw mem_writes | 5709 |
| stmts after lifting | 3385 |
| constant-only writes before fold | 1936 |
| constant-only writes after fold  | 1936 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 1366 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.87 |

## Final register state (meta.final_regs)

```
   rax = 0x726eab5364146263
   rcx = 0x187fad964c624513
   rdx = 0x6000000005d8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x76578f2b551596ea
```

## CSE common sub-expressions

```
    t1 = (v3346 + v3327)
    t2 = (v3406 + v3387)
    t3 = (v5793 & v5795)
    t4 = (v5797 + v5797)
    t5 = (v5785 + v5795)
    t6 = (v5812 - v5804)
    t7 = (v5837 + v5835)
    t8 = (v5869 & v5871)
    t9 = (v5814 & v5871)
   t10 = (v5887 >> 0x2a)
   t11 = (v5795 >> 0x29)
   t12 = zext<?>(v5919)
   t13 = zext<?>(v5935)
   t14 = (v5816 & v5871)
   t15 = zext<?>(v5959)
   t16 = (v5960 << 0x2a)
   t17 = (v5968 + v5944)
   t18 = (v5983 - v5865)
   t19 = (v5975 + v5985)
   t20 = (v5993 + v5835)
   t21 = (v5839 - v5865)
   t22 = (v6021 + v5865)
   t23 = (v6059 + v6051)
   t24 = (v6129 + v6127)
   t25 = (v6196 - v6141)
   t26 = (v6213 + v6221)
   t27 = (v6131 - v6141)
   t28 = (v6247 + v6141)
   t29 = (v6283 + v6275)
   t30 = (v6309 & v6305)
   t31 = (v6311 + v6311)
   t32 = (v6307 + v6305)
   t33 = (v6326 - v6318)
   t34 = (v6334 & v6344)
   t35 = (v6336 & v6344)
   t36 = zext<?>(v6360)
   t37 = concat(0x0, (((~(v6377) & ~(v6381)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6385)
   t39 = zext<?>(v6442)
   t40 = zext<?>(v6462)
   t41 = zext<?>(v6471)
   t42 = (v6472 << 0x2a)
   t43 = (v6480 | v6353)
   t44 = (v6509 & 0xffffffffffffff00)
   t45 = (v6513 - v6487)
   t46 = (v6522 + v6520)
   t47 = (v6511 - v6487)
   t48 = (v6546 + v6487)
   t49 = (v6530 - v6546)
   t50 = (v6538 - v6546)
   t51 = (v8023 + v8004)
   t52 = (v8083 + v8064)
   t53 = zext<?>(v8668)
   t54 = (v8760 ^ v8758)
   t55 = (v8762 * v8758)
   t56 = (v8773 >> 0x3c)
   t57 = (v8782 >> 0x20)
   t58 = (v8784 >> (zext<64>(extract<7:0>(v8775)) & 0x3f))
   t59 = (v8791 ^ v8769)
   t60 = (v8816 * v8758)
   t61 = (v8829 ^ v8827)
   t62 = (v8831 * v8827)
   t63 = (v8842 >> 0x3c)
   t64 = (v8851 >> 0x20)
   t65 = (v8853 >> (zext<64>(extract<7:0>(v8844)) & 0x3f))
   t66 = (v8860 ^ v8838)
   t67 = (v8867 * v8827)
   t68 = (v8823 ^ v8874)
   t69 = (v8885 ^ v8878)
   t70 = (v8896 ^ v8894)
   t71 = (v8898 * v8894)
   t72 = (v8909 >> 0x3c)
   t73 = (v8918 >> 0x20)
   t74 = (v8920 >> (zext<64>(extract<7:0>(v8911)) & 0x3f))
   t75 = (v8927 ^ v8905)
   t76 = (v8934 * v8894)
   t77 = (v8941 ^ v8874)
   t78 = (v8952 ^ v8945)
   t79 = (v8954 | v8887)
   t80 = concat(0x0, ((v9059 == 1) ? 0x1 : 0x0))
   t81 = (v9065 ^ v9063)
   t82 = (v9067 * v9063)
   t83 = (v9078 >> 0x3c)
   t84 = (v9087 >> 0x20)
   t85 = (v9089 >> (zext<64>(extract<7:0>(v9080)) & 0x3f))
   t86 = (v9096 ^ v9074)
   t87 = (v9103 * v9063)
   t88 = concat(0x0, (((v9059 == 1) ? 0x1 : 0x0) & 0x1))
   t89 = (v9110 ^ v8874)
   t90 = concat(0x0, ((v9136 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v9143)
   t92 = zext<?>(v9146)
   t93 = (v9167 ^ v9165)
   t94 = (v9169 * v9165)
   t95 = (v9180 >> 0x3c)
   t96 = (v9189 >> 0x20)
   t97 = (v9191 >> (zext<64>(extract<7:0>(v9182)) & 0x3f))
   t98 = (v9198 ^ v9176)
   t99 = (v9205 * v9165)
  t100 = (v9212 ^ v8874)
  t101 = (v9242 - v9234)
  t102 = (v9252 + v9244)
  t103 = (v9264 ^ v9262)
  t104 = (v9266 * v9262)
  t105 = (v9277 >> 0x3c)
  t106 = (v9286 >> 0x20)
  t107 = (v9288 >> (zext<64>(extract<7:0>(v9279)) & 0x3f))
  t108 = (v9304 ^ v9302)
  t109 = (v9306 * v9302)
  t110 = (v9317 >> 0x3c)
  t111 = (v9326 >> 0x20)
  t112 = (v9328 >> (zext<64>(extract<7:0>(v9319)) & 0x3f))
  t113 = (v9295 ^ v9273)
  t114 = (v9342 * v9262)
  t115 = (v9335 ^ v9313)
  t116 = (v9353 * v9302)
  t117 = (v9360 ^ v9349)
  t118 = (v9371 ^ v9364)
  t119 = (v9382 ^ v9380)
  t120 = (v9384 * v9380)
  t121 = (v9395 >> 0x3c)
  t122 = (v9404 >> 0x20)
  t123 = (v9406 >> (zext<64>(extract<7:0>(v9397)) & 0x3f))
  t124 = (v9413 ^ v9391)
  t125 = (v9420 * v9380)
  t126 = (v9427 ^ v9349)
  t127 = (v9438 ^ v9431)
  t128 = (v9254 * v9147)
  t129 = (v9440 | v9373)
  t130 = concat(extract<63:8>(v9391), ((v9456 == 1) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v9391), (((v9456 == 1) ? 0x1 : 0x0) & v7874))
  t132 = (v9469 ^ v9467)
  t133 = (v9482 * v9467)
  t134 = (v9493 >> 0x3c)
  t135 = (v9502 >> 0x20)
  t136 = (v9504 >> (zext<64>(extract<7:0>(v9495)) & 0x3f))
  t137 = (v9511 ^ v9489)
  t138 = (v9518 * v9467)
  t139 = (v9525 ^ v9349)
  t140 = concat(0x0, ((v9551 == 1) ? 0x1 : 0x0))
  t141 = (v8669 ^ v9557)
  t142 = (v9559 * v9557)
  t143 = (v9570 >> 0x3c)
  t144 = (v9579 >> 0x20)
  t145 = (v9581 >> (zext<64>(extract<7:0>(v9572)) & 0x3f))
  t146 = zext<?>(v9596)
  t147 = zext<?>(v9599)
  t148 = (v9588 ^ v9566)
  t149 = (v9618 * v9557)
  t150 = (v9625 ^ v9349)
  t151 = (v9447 + v9234)
  t152 = (v9629 - v9636)
  t153 = (v9652 + v9644)
  t154 = (v9654 * v9600)
  t155 = (v9636 + v9733)
  t156 = (v9772 - v9770)
  t157 = (v9799 - v9636)
  t158 = (v9801 - v9733)
  t159 = (v9865 + v9817)
  t160 = (v10256 - v9636)
  t161 = (v10258 - v9733)
  t162 = (v10290 + v10282)
  t163 = (v9770 + v8168)
  t164 = (v10328 ^ v10324)
  t165 = (v10330 * v10324)
  t166 = (v10341 >> 0x3c)
  t167 = (v10350 >> 0x20)
  t168 = (v10352 >> (zext<64>(extract<7:0>(v10343)) & 0x3f))
  t169 = (v10359 ^ v10337)
  t170 = (v10389 * v10324)
  t171 = (v10402 ^ v10400)
  t172 = (v10404 * v10400)
  t173 = (v10415 >> 0x3c)
  t174 = (v10424 >> 0x20)
  t175 = (v10426 >> (zext<64>(extract<7:0>(v10417)) & 0x3f))
  t176 = (v10433 ^ v10411)
  t177 = (v10440 * v10400)
  t178 = (v10447 ^ v10396)
  t179 = (v10458 ^ v10451)
  t180 = (v10467 + v10460)
  t181 = (v10477 & v10479)
  t182 = (v10481 + v10481)
  t183 = (v10469 + v10479)
  t184 = (v10496 - v10488)
  t185 = (v10521 + v10519)
  t186 = (v10547 * v10523)
  t187 = (v10553 & v10555)
  t188 = (v10498 & v10555)
  t189 = (v10571 >> 0x2a)
  t190 = (v10580 >> 0x2a)
  t191 = (v10479 >> 0x29)
  t192 = (v10469 >> 0x29)
  t193 = zext<?>(v10603)
  t194 = zext<?>(v10619)
  t195 = (v10500 & v10555)
  t196 = zext<?>(v10643)
  t197 = (v10644 << 0x2a)
  t198 = (v10652 + v10628)
  t199 = (v10667 - v10549)
  t200 = (v10659 + v10669)
  t201 = (v10677 + v10519)
  t202 = (v10523 - v10549)
  t203 = (v10705 + v10549)
  t204 = (v10685 * v10721)
  t205 = (v10693 - v10723)
  t206 = (v10713 + v10723)
  t207 = (v10743 + v10735)
  t208 = (v10792 ^ v10451)
  t209 = (v10801 + v10794)
  t210 = (v10813 + v10811)
  t211 = (v10823 * v10815)
  t212 = (v10829 & v10831)
  t213 = (v10840 + v10803)
  t214 = (v10842 & v10831)
  t215 = (v10803 >> 0x2a)
  t216 = zext<?>(v10872)
  t217 = (v10850 + v8064)
  t218 = (v10873 << 0x2a)
  t219 = (v10889 + v10896)
  t220 = (v10881 - v10825)
  t221 = (v10898 + v10906)
  t222 = (v10815 - v10825)
  t223 = (v10932 + v10825)
  t224 = (v10914 * v10721)
  t225 = (v10922 - v10948)
  t226 = (v10940 + v10948)
  t227 = (v10968 + v10960)
  t228 = (v10994 & v10990)
  t229 = (v10996 + v10996)
  t230 = (v10992 + v10990)
  t231 = (v11011 - v11003)
  t232 = (v11019 & v11029)
  t233 = (v11021 & v11029)
  t234 = zext<?>(v11045)
  t235 = concat(0x0, (((~(v11062) & ~(v11066)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v11070)
  t237 = (0x8a2a + (v11086 + v11088))
  t238 = zext<?>(v11127)
  t239 = zext<?>(v11147)
  t240 = zext<?>(v11156)
  t241 = (v11157 << 0x2a)
  t242 = (v11165 | v11038)
  t243 = concat(extract<63:8>(v10451), (extract<7:0>(v10451) ^ 0x88))
  t244 = concat(extract<63:8>(v10451), ((extract<7:0>(v10451) ^ 0x88) + 0x33))
  t245 = (v11194 & 0xffffffffffffff00)
  t246 = zext<?>(v11206)
  t247 = (v11198 - v11172)
  t248 = (v11209 + v11207)
  t249 = (v11196 - v11172)
  t250 = (v10540 * v11225)
  t251 = (v11233 + v11172)
  t252 = (v11217 - v11233)
  t253 = (v11225 - v11233)
  t254 = (v11239 * v10721)
  t255 = (v11237 + v11255)
  t256 = (v11247 - v11255)
  t257 = (v11352 | v11359)
  t258 = (v11361 | v10721)
  t259 = (v11368 * v11304)
  t260 = (v11444 * v11359)
  t261 = (v11458 - v11452)
  t262 = (v11516 + v11466)
  t263 = (v11610 - v11452)
  t264 = (v11634 + v11626)
  t265 = (v11650 - v11452)
  t266 = (v11682 + v11674)
  t267 = (v11452 + v11425)
  t268 = (v11716 + v11708)
  t269 = (v11793 + v9216)
  t270 = (v11801 * v11456)
  t271 = (v11809 + v11777)
  t272 = (v11821 - v11813)
  t273 = (v11835 - v11813)
  t274 = (v11853 + v11845)
  t275 = (v11867 - v11813)
  t276 = (v11869 - v11753)
  t277 = (v11901 + v11893)
  t278 = (v11913 + v11813)
  t279 = (v11945 + v11937)
  t280 = (v11994 * v9147)
  t281 = (v11984 - v11996)
  t282 = (v12008 + v12000)
  t283 = (v12010 * v9600)
  t284 = (v12000 - v12018)
  t285 = (v12030 + v12022)
  t286 = (v12044 + v11992)
  t287 = (v12072 + v11996)
  t288 = (v12080 + v12018)
  t289 = (v12114 + v12112)
  t290 = (v12116 + v11090)
  t291 = zext<?>(v12344)
  t292 = (v12351 * v12349)
  t293 = (v12357 >> 0x20)
  t294 = (v12366 >> 0x3c)
  t295 = (v12359 >> (zext<64>(extract<7:0>(v12368)) & 0x3f))
  t296 = (v12375 ^ v12353)
  t297 = (v12382 * v12349)
  t298 = (v12389 ^ v12166)
  t299 = (0x28 + v12347)
  t300 = (v12402 * v12393)
  t301 = (v12408 ^ v12166)
  t302 = (v12410 ^ v12404)
  t303 = (v12424 * v12393)
  t304 = (v12430 - v12426)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2048)
  t327 = extract<55:48>(v2048)
  t328 = extract<47:40>(v2048)
  t329 = extract<39:32>(v2048)
  t330 = extract<31:24>(v2048)
  t331 = extract<23:16>(v2048)
  t332 = extract<15:8>(v2048)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2247)
  t362 = extract<55:48>(v2247)
  t363 = extract<47:40>(v2247)
  t364 = extract<39:32>(v2247)
  t365 = extract<31:24>(v2247)
  t366 = extract<23:16>(v2247)
  t367 = extract<15:8>(v2247)
  t368 = extract<63:56>(v2058)
  t369 = extract<55:48>(v2058)
  t370 = extract<47:40>(v2058)
  t371 = extract<39:32>(v2058)
  t372 = extract<31:24>(v2058)
  t373 = extract<23:16>(v2058)
  t374 = extract<15:8>(v2058)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2057)
  t383 = extract<55:48>(v2057)
  t384 = extract<47:40>(v2057)
  t385 = extract<39:32>(v2057)
  t386 = extract<31:24>(v2057)
  t387 = extract<23:16>(v2057)
  t388 = extract<15:8>(v2057)
  t389 = extract<63:56>(v3348)
  t390 = extract<55:48>(v3348)
  t391 = extract<47:40>(v3348)
  t392 = extract<39:32>(v3348)
  t393 = extract<31:24>(v3348)
  t394 = extract<23:16>(v3348)
  t395 = extract<15:8>(v3348)
  t396 = extract<63:56>(v3408)
  t397 = extract<55:48>(v3408)
  t398 = extract<47:40>(v3408)
  t399 = extract<39:32>(v3408)
  t400 = extract<31:24>(v3408)
  t401 = extract<23:16>(v3408)
  t402 = extract<15:8>(v3408)
  t403 = extract<63:56>(v3504)
  t404 = extract<55:48>(v3504)
  t405 = extract<47:40>(v3504)
  t406 = extract<39:32>(v3504)
  t407 = extract<31:24>(v3504)
  t408 = extract<23:16>(v3504)
  t409 = extract<15:8>(v3504)
  t410 = extract<63:56>(v3517)
  t411 = extract<55:48>(v3517)
  t412 = extract<47:40>(v3517)
  t413 = extract<39:32>(v3517)
  t414 = extract<31:24>(v3517)
  t415 = extract<23:16>(v3517)
  t416 = extract<15:8>(v3517)
  t417 = extract<63:56>(v3530)
  t418 = extract<55:48>(v3530)
  t419 = extract<47:40>(v3530)
  t420 = extract<39:32>(v3530)
  t421 = extract<31:24>(v3530)
  t422 = extract<23:16>(v3530)
  t423 = extract<15:8>(v3530)
  t424 = (0x7188a6 & extract<31:0>(v5905))
  t425 = (v5880 - v5873)
  t426 = ((0x38c453 + extract<31:0>(v5889)) + zext<?>(v5929))
  t427 = (v5880 - v5944)
  t428 = (v5935 - (v5919 + zext<?>(v5953)))
  t429 = (extract<31:0>(v5905) & 0x49ef0)
  t430 = (v6353 - v6346)
  t431 = (extract<31:0>(v6383) | v6360)
  t432 = (v6346 - v6305)
  t433 = extract<63:56>(v6100)
  t434 = extract<55:48>(v6100)
  t435 = extract<47:40>(v6100)
  t436 = extract<39:32>(v6100)
  t437 = extract<31:24>(v6100)
  t438 = extract<23:16>(v6100)
  t439 = extract<15:8>(v6100)
  t440 = (extract<31:0>(v5889) + zext<?>(v6395))
  t441 = extract<63:56>(v6297)
  t442 = extract<55:48>(v6297)
  t443 = extract<47:40>(v6297)
  t444 = extract<39:32>(v6297)
  t445 = extract<31:24>(v6297)
  t446 = extract<23:16>(v6297)
  t447 = extract<15:8>(v6297)
  t448 = (v6442 - v6385)
  t449 = (v6462 + 0x24f78)
  t450 = extract<63:56>(v6592)
  t451 = extract<55:48>(v6592)
  t452 = extract<47:40>(v6592)
  t453 = extract<39:32>(v6592)
  t454 = extract<31:24>(v6592)
  t455 = extract<23:16>(v6592)
  t456 = extract<15:8>(v6592)
  t457 = extract<63:56>(v6692)
  t458 = extract<55:48>(v6692)
  t459 = extract<47:40>(v6692)
  t460 = extract<39:32>(v6692)
  t461 = extract<31:24>(v6692)
  t462 = extract<23:16>(v6692)
  t463 = extract<15:8>(v6692)
  t464 = extract<63:56>(v7455)
  t465 = extract<55:48>(v7455)
  t466 = extract<47:40>(v7455)
  t467 = extract<39:32>(v7455)
  t468 = extract<31:24>(v7455)
  t469 = extract<23:16>(v7455)
  t470 = extract<15:8>(v7455)
  t471 = extract<63:56>(v8025)
  t472 = extract<55:48>(v8025)
  t473 = extract<47:40>(v8025)
  t474 = extract<39:32>(v8025)
  t475 = extract<31:24>(v8025)
  t476 = extract<23:16>(v8025)
  t477 = extract<15:8>(v8025)
  t478 = extract<63:56>(v8085)
  t479 = extract<55:48>(v8085)
  t480 = extract<47:40>(v8085)
  t481 = extract<39:32>(v8085)
  t482 = extract<31:24>(v8085)
  t483 = extract<23:16>(v8085)
  t484 = extract<15:8>(v8085)
  t485 = extract<63:56>(v8181)
  t486 = extract<55:48>(v8181)
  t487 = extract<47:40>(v8181)
  t488 = extract<39:32>(v8181)
  t489 = extract<31:24>(v8181)
  t490 = extract<23:16>(v8181)
  t491 = extract<15:8>(v8181)
  t492 = extract<63:56>(v8194)
  t493 = extract<55:48>(v8194)
  t494 = extract<47:40>(v8194)
  t495 = extract<39:32>(v8194)
  t496 = extract<31:24>(v8194)
  t497 = extract<23:16>(v8194)
  t498 = extract<15:8>(v8194)
  t499 = extract<63:56>(v8207)
  t500 = extract<55:48>(v8207)
  t501 = extract<47:40>(v8207)
  t502 = extract<39:32>(v8207)
  t503 = extract<31:24>(v8207)
  t504 = extract<23:16>(v8207)
  t505 = extract<15:8>(v8207)
  t506 = concat(v1911, v1909, v1907, v1905)
  t507 = (v9121 - v9128)
  t508 = (((v9059 == 1) ? 0x1 : 0x0) & 0x1)
  t509 = zext<?>(v9142)
  t510 = (extract<31:0>(v9140) & v9143)
  t511 = extract<63:56>(v9147)
  t512 = extract<55:48>(v9147)
  t513 = extract<47:40>(v9147)
  t514 = extract<39:32>(v9147)
  t515 = extract<31:24>(v9146)
  t516 = extract<23:16>(v9146)
  t517 = extract<15:8>(v9146)
  t518 = extract<63:56>(v9216)
  t519 = extract<55:48>(v9216)
  t520 = extract<47:40>(v9216)
  t521 = extract<39:32>(v9216)
  t522 = extract<31:24>(v9216)
  t523 = extract<23:16>(v9216)
  t524 = extract<15:8>(v9216)
  t525 = extract<63:56>(v8669)
  t526 = extract<55:48>(v8669)
  t527 = extract<47:40>(v8669)
  t528 = extract<39:32>(v8669)
  t529 = (v9529 - v9536)
  t530 = (((v9456 == 1) ? 0x1 : 0x0) & v7874)
  t531 = zext<?>(v9595)
  t532 = (extract<31:0>(v9555) & v9596)
  t533 = extract<63:56>(v9600)
  t534 = extract<55:48>(v9600)
  t535 = extract<47:40>(v9600)
  t536 = extract<39:32>(v9600)
  t537 = extract<31:24>(v9599)
  t538 = extract<23:16>(v9599)
  t539 = extract<15:8>(v9599)
  t540 = extract<63:56>(v9636)
  t541 = extract<55:48>(v9636)
  t542 = extract<47:40>(v9636)
  t543 = extract<39:32>(v9636)
  t544 = extract<31:24>(v9636)
  t545 = extract<23:16>(v9636)
  t546 = extract<15:8>(v9636)
  t547 = extract<63:56>(v10370)
  t548 = extract<55:48>(v10370)
  t549 = extract<47:40>(v10370)
  t550 = extract<39:32>(v10370)
  t551 = extract<31:24>(v10370)
  t552 = extract<23:16>(v10370)
  t553 = extract<15:8>(v10370)
  t554 = (extract<31:0>(v10596) & extract<31:0>(v10589))
  t555 = (v10564 - v10557)
  t556 = ((extract<31:0>(v10582) + extract<31:0>(v10573)) + zext<?>(v10613))
  t557 = (v10564 - v10628)
  t558 = (v10619 - (v10603 + zext<?>(v10637)))
  t559 = (v10850 - v10833)
  t560 = ((extract<31:0>(v10857) + 0x18) + zext<?>(v10866))
  t561 = (extract<31:0>(v10589) & 0x49ef0)
  t562 = (v11038 - v11031)
  t563 = (extract<31:0>(v11068) | v11045)
  t564 = (v11031 - v10990)
  t565 = extract<63:56>(v11090)
  t566 = extract<55:48>(v11090)
  t567 = extract<47:40>(v11090)
  t568 = extract<39:32>(v11090)
  t569 = extract<31:24>(v11090)
  t570 = extract<23:16>(v11090)
  t571 = extract<15:8>(v11090)
  t572 = extract<63:56>(v10784)
  t573 = extract<55:48>(v10784)
  t574 = extract<47:40>(v10784)
  t575 = extract<39:32>(v10784)
  t576 = extract<31:24>(v10784)
  t577 = extract<23:16>(v10784)
  t578 = extract<15:8>(v10784)
  t579 = (extract<31:0>(v10573) + zext<?>(v11080))
  t580 = extract<63:56>(v10982)
  t581 = extract<55:48>(v10982)
  t582 = extract<47:40>(v10982)
  t583 = extract<39:32>(v10982)
  t584 = extract<31:24>(v10982)
  t585 = extract<23:16>(v10982)
  t586 = extract<15:8>(v10982)
  t587 = (v11127 - v11070)
  t588 = (v11147 + 0x24f78)
  t589 = ((extract<7:0>(v10451) ^ 0x88) + 0x33)
  t590 = zext<?>(v11205)
  t591 = extract<63:56>(v11279)
  t592 = extract<55:48>(v11279)
  t593 = extract<47:40>(v11279)
  t594 = extract<39:32>(v11279)
  t595 = extract<31:24>(v11279)
  t596 = extract<23:16>(v11279)
  t597 = extract<15:8>(v11279)
  t598 = extract<63:56>(v11379)
  t599 = extract<55:48>(v11379)
  t600 = extract<47:40>(v11379)
  t601 = extract<39:32>(v11379)
  t602 = extract<31:24>(v11379)
  t603 = extract<23:16>(v11379)
  t604 = extract<15:8>(v11379)
  t605 = extract<63:56>(v11732)
  t606 = extract<55:48>(v11732)
  t607 = extract<47:40>(v11732)
  t608 = extract<39:32>(v11732)
  t609 = extract<31:24>(v11732)
  t610 = extract<23:16>(v11732)
  t611 = extract<15:8>(v11732)
  t612 = extract<63:56>(v11959)
  t613 = extract<55:48>(v11959)
  t614 = extract<47:40>(v11959)
  t615 = extract<39:32>(v11959)
  t616 = extract<31:24>(v11959)
  t617 = extract<23:16>(v11959)
  t618 = extract<15:8>(v11959)
  t619 = extract<63:56>(v12182)
  t620 = extract<55:48>(v12182)
  t621 = extract<47:40>(v12182)
  t622 = extract<39:32>(v12182)
  t623 = extract<31:24>(v12182)
  t624 = extract<23:16>(v12182)
  t625 = extract<15:8>(v12182)
  t626 = extract<63:56>(v12186)
  t627 = extract<55:48>(v12186)
  t628 = extract<47:40>(v12186)
  t629 = extract<39:32>(v12186)
  t630 = extract<31:24>(v12186)
  t631 = extract<23:16>(v12186)
  t632 = extract<15:8>(v12186)
  t633 = extract<63:56>(v12206)
  t634 = extract<55:48>(v12206)
  t635 = extract<47:40>(v12206)
  t636 = extract<39:32>(v12206)
  t637 = extract<31:24>(v12206)
  t638 = extract<23:16>(v12206)
  t639 = extract<15:8>(v12206)
  t640 = extract<63:56>(v12202)
  t641 = extract<55:48>(v12202)
  t642 = extract<47:40>(v12202)
  t643 = extract<39:32>(v12202)
  t644 = extract<31:24>(v12202)
  t645 = extract<23:16>(v12202)
  t646 = extract<15:8>(v12202)
  t647 = extract<63:56>(v12160)
  t648 = extract<55:48>(v12160)
  t649 = extract<47:40>(v12160)
  t650 = extract<39:32>(v12160)
  t651 = extract<31:24>(v12160)
  t652 = extract<23:16>(v12160)
  t653 = extract<15:8>(v12160)
  t654 = extract<63:56>(v12216)
  t655 = extract<55:48>(v12216)
  t656 = extract<47:40>(v12216)
  t657 = extract<39:32>(v12216)
  t658 = extract<31:24>(v12216)
  t659 = extract<23:16>(v12216)
  t660 = extract<15:8>(v12216)
  t661 = extract<63:56>(v12194)
  t662 = extract<55:48>(v12194)
  t663 = extract<47:40>(v12194)
  t664 = extract<39:32>(v12194)
  t665 = extract<31:24>(v12194)
  t666 = extract<23:16>(v12194)
  t667 = extract<15:8>(v12194)
  t668 = extract<31:0>(v12176)
  t669 = extract<7:0>(v12426)
  t670 = (0x2 * extract<7:0>(v12426))
  t671 = (0x3 * extract<7:0>(v12426))
  t672 = (0x4 * extract<7:0>(v12426))
  t673 = (0x5 * extract<7:0>(v12426))
  t674 = (0x6 * extract<7:0>(v12426))
  t675 = (0x7 * extract<7:0>(v12426))
  t676 = (0x8 * extract<7:0>(v12426))
  t677 = (0x9 * extract<7:0>(v12426))
  t678 = (0xa * extract<7:0>(v12426))
  t679 = (0xb * extract<7:0>(v12426))
  t680 = (0xc * extract<7:0>(v12426))
  t681 = (0xd * extract<7:0>(v12426))
  t682 = (0xe * extract<7:0>(v12426))
  t683 = (0xf * extract<7:0>(v12426))
  t684 = (0x10 * extract<7:0>(v12426))
  t685 = (0x11 * extract<7:0>(v12426))
  t686 = (0x12 * extract<7:0>(v12426))
  t687 = (0x13 * extract<7:0>(v12426))
  t688 = (0x14 * extract<7:0>(v12426))
  t689 = (0x15 * extract<7:0>(v12426))
  t690 = (0x16 * extract<7:0>(v12426))
  t691 = (0x17 * extract<7:0>(v12426))
  t692 = (0x18 * extract<7:0>(v12426))
  t693 = (0x19 * extract<7:0>(v12426))
  t694 = (0x1a * extract<7:0>(v12426))
  t695 = (0x1b * extract<7:0>(v12426))
  t696 = (0x1c * extract<7:0>(v12426))
  t697 = (0x1d * extract<7:0>(v12426))
  t698 = (0x1e * extract<7:0>(v12426))
  t699 = (0x1f * extract<7:0>(v12426))
  t700 = (0x20 * extract<7:0>(v12426))
  t701 = (0x21 * extract<7:0>(v12426))
  t702 = (0x22 * extract<7:0>(v12426))
  t703 = (0x23 * extract<7:0>(v12426))
  t704 = (0x24 * extract<7:0>(v12426))
  t705 = (0x25 * extract<7:0>(v12426))
  t706 = (0x26 * extract<7:0>(v12426))
  t707 = (0x27 * extract<7:0>(v12426))
  t708 = (0x28 * extract<7:0>(v12426))
  t709 = (0x29 * extract<7:0>(v12426))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18142cbc1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18090f154: mov rbp, rsp
    rbp = v2783;

    // 0x18090f15e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18090f166: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18090f16e: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x18090f197: mov rdi, rcx
    rdi = v2807;

    // 0x18090f19a: mov r8, rcx
    r8 = v2807;

    // 0x18090f19d: xor rdi, r10
    rdi = v2822;

    // 0x18090f1a4: mov rcx, rdi
    rcx = v2835;

    // 0x18090f1ab: mov r9, rdi
    r9 = v2835;

    // 0x18090f1cc: mov rbx, r8
    rbx = v2826;

    // 0x18090f1cf: mov r15, r8
    r15 = v2826;

    // 0x18090f1d2: xor rbx, r11
    rbx = v2881;

    // 0x18090f1d9: mov rcx, rbx
    rcx = v2894;

    // 0x18090f1e0: mov rdi, rbx
    rdi = v2894;

    // 0x18090f216: mov r11, r15
    r11 = v2885;

    // 0x18090f21d: xor r11, r9
    r11 = v2964;

    // 0x18090f224: mov rcx, r11
    rcx = v2986;

    // 0x18090f22b: mov rbx, r11
    rbx = v2986;

    // 0x18090f24e: or rcx, r10
    rcx = v2957;

    // 0x18090f25e: mov r10, r15
    r10 = v2885;

    // 0x18090f261: xor r10, r9
    r10 = v3058;

    // 0x18090f268: mov rcx, r10
    rcx = v3069;

    // 0x18090f26f: mov r11, r10
    r11 = v3069;

    // 0x18090f29e: imul r8, rcx
    r8 = v2925;

    // 0x18090f2c5: mov r15, r14
    r15 = v2809;

    // 0x18090f2dd: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18090f2f0: add rax, rsi
    rax = v3251;

    // 0x18090f316: mov rsi, rdx
    rsi = v3226;

    // 0x18090f31c: mov rdx, rsi
    rdx = v3306;

    // 0x18090f330: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x18090f335: add r8, rdx
    r8 = t1;

    // 0x18090f35d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18090f362: add rdx, rsi
    rdx = t2;

    // 0x18090f37b: mov r9, rsi
    r9 = v3427;

    // 0x18090f3a8: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x18090f3b3: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18090f3bc: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18090f3cb: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18090f3e1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x18090f418: mov r8, r10
    r8 = v3200;

    // 0x18090f421: imul r8, rax
    r8 = v3618;

    // 0x18090f42f: mov rcx, r9
    rcx = v3554;

    // 0x18090f43c: mov rax, r9
    rax = v3554;

    // 0x18090f453: mov rbx, r9
    rbx = v3554;

    // 0x18090f456: mov r14, r9
    r14 = v3554;

    // 0x18090f460: mov rcx, rbx
    rcx = v3690;

    // 0x18090f467: mov r9, rbx
    r9 = v3690;

    // 0x18090f489: mov rbx, r14
    rbx = v3681;

    // 0x18090f493: mov rcx, rbx
    rcx = v3755;

    // 0x18090f49a: mov r12, rbx
    r12 = v3755;

    // 0x18090f4b8: mov rbx, r14
    rbx = v3681;

    // 0x18090f4bb: mov rdx, r14
    rdx = v3681;

    // 0x18090f4c9: mov rcx, rbx
    rcx = v3826;

    // 0x18090f4d0: mov r14, rbx
    r14 = v3826;

    // 0x18090f516: mov r11, rdx
    r11 = v3806;

    // 0x18090f520: mov rcx, r11
    rcx = v3934;

    // 0x18090f527: mov r14, r11
    r14 = v3934;

    // 0x18090f556: mov r10, rcx
    r10 = v3997;

    // 0x18090f567: mov r8, qword ptr [rbp - 0x80]
    r8 = v2885;

    // 0x18090f56b: xor r8, rsi
    r8 = v4017;

    // 0x18090f572: mov rcx, r8
    rcx = v4028;

    // 0x18090f579: mov r9, r8
    r9 = v4028;

    // 0x18090f587: add r13, rax
    r13 = v3899;

    // 0x18090f59b: mov r8, rdx
    r8 = v3991;

    // 0x18090f59e: xor r8, rax
    r8 = v4080;

    // 0x18090f5a5: mov rcx, r8
    rcx = v4091;

    // 0x18090f5ac: mov rsi, r8
    rsi = v4091;

    // 0x18090f5d1: mov r8, rdx
    r8 = v3991;

    // 0x18090f5d4: xor r8, rdi
    r8 = v4149;

    // 0x18090f5db: mov rcx, r8
    rcx = v4160;

    // 0x18090f5e2: mov rax, r8
    rax = v4160;

    // 0x18090f60d: mov rdi, rdx
    rdi = v3991;

    // 0x18090f610: xor rdi, rsi
    rdi = v4216;

    // 0x18090f617: mov rcx, rdi
    rcx = v4227;

    // 0x18090f61e: mov r11, rdi
    r11 = v4227;

    // 0x18090f667: imul rsi, qword ptr [rbp - 0x50]
    rsi = v4324;

    // 0x18090f66c: mov r10, qword ptr [rbp - 0x18]
    r10 = v3187;

    // 0x18090f676: mov r13, r15
    r13 = v3185;

    // 0x18090f6a5: mov r11, rdx
    r11 = v3991;

    // 0x18090f6a8: xor r11, r8
    r11 = v4385;

    // 0x18090f6af: mov rcx, r11
    rcx = v4396;

    // 0x18090f6b6: mov r14, r11
    r14 = v4396;

    // 0x18090f6f8: mov r11, rdx
    r11 = v3991;

    // 0x18090f6fb: xor r11, r8
    r11 = v4484;

    // 0x18090f702: mov rcx, r11
    rcx = v4495;

    // 0x18090f709: mov r9, r11
    r9 = v4495;

    // 0x18090f724: add rdi, rsi
    rdi = v4332;

    // 0x18090f727: mov rax, r9
    rax = v4535;

    // 0x18090f744: mov r11, rdx
    r11 = v3991;

    // 0x18090f747: xor r11, rsi
    r11 = v4581;

    // 0x18090f74e: mov rcx, r11
    rcx = v4592;

    // 0x18090f755: mov rax, r11
    rax = v4592;

    // 0x18090f769: mov r14, rdx
    r14 = v3991;

    // 0x18090f76c: xor r14, rbx
    r14 = v4621;

    // 0x18090f773: mov rcx, r14
    rcx = v4632;

    // 0x18090f77a: mov r15, r14
    r15 = v4632;

    // 0x18090f7ac: mov rbx, rdx
    rbx = v3991;

    // 0x18090f7af: xor rbx, r11
    rbx = v4699;

    // 0x18090f7b6: mov rcx, rbx
    rcx = v4710;

    // 0x18090f7bd: mov r14, rbx
    r14 = v4710;

    // 0x18090f7e2: or rcx, rsi
    rcx = v4692;

    // 0x18090f7f5: mov r10, rdx
    r10 = v3991;

    // 0x18090f7ff: xor r10, rsi
    r10 = v4786;

    // 0x18090f806: mov rcx, r10
    rcx = v4808;

    // 0x18090f80d: mov r11, r10
    r11 = v4808;

    // 0x18090f834: mov r8, rsi
    r8 = v4872;

    // 0x18090f841: xor rdx, rsi
    rdx = v4876;

    // 0x18090f848: mov rcx, rdx
    rcx = v4885;

    // 0x18090f84f: mov r11, rdx
    r11 = v4885;

    // 0x18090f86d: add r9, rdi
    r9 = v4553;

    // 0x18090f88a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3681;

    // 0x18090f88e: mov rsi, rdx
    rsi = v4980;

    // 0x18090f898: mov rcx, rsi
    rcx = v4991;

    // 0x18090f89f: mov rdi, rsi
    rdi = v4991;

    // 0x18090f8be: mov rax, r13
    rax = v4347;

    // 0x18090f8c5: mov r10, qword ptr [rbp - 0x10]
    r10 = v3594;

    // 0x18090f8d0: lea r11, [r9 + r14]
    r11 = v4952;

    // 0x18090f8ec: mov rax, rdi
    rax = v5031;

    // 0x18090f8f2: sub rax, r14
    rax = v5117;

    // 0x18090f8f5: sub rax, r8
    rax = v5125;

    // 0x18090f902: mov rbx, rdx
    rbx = v4980;

    // 0x18090f90c: mov rcx, rbx
    rcx = v5152;

    // 0x18090f913: mov r12, rbx
    r12 = v5152;

    // 0x18090f93b: mov rax, rdx
    rax = v4980;

    // 0x18090f93e: mov rbx, rdx
    rbx = v4980;

    // 0x18090f948: mov rcx, rbx
    rcx = v5215;

    // 0x18090f94f: mov rdx, rbx
    rdx = v5215;

    // 0x18090f960: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3997;

    // 0x18090f967: mov r9, r10
    r9 = v5066;

    // 0x18090f991: mov r15, rax
    r15 = v5204;

    // 0x18090f994: mov r10, rax
    r10 = v5204;

    // 0x18090f99e: mov rcx, r15
    rcx = v5320;

    // 0x18090f9a5: mov r12, r15
    r12 = v5320;

    // 0x18090f9e0: mov rcx, rax
    rcx = v5402;

    // 0x18090f9e7: mov r12, rax
    r12 = v5402;

    // 0x18090f9f5: mov r9, qword ptr [rbp - 0x20]
    r9 = v4283;

    // 0x18090fa24: mov r9, rax
    r9 = v5483;

    // 0x18090fa35: mov rdi, r10
    rdi = v5311;

    // 0x18090fa3f: mov rcx, rdi
    rcx = v5514;

    // 0x18090fa46: mov r10, rdi
    r10 = v5514;

    // 0x18090fa5e: mov rcx, r10
    rcx = v5554;

    // 0x18090fa65: sub rcx, r14
    rcx = v5574;

    // 0x18090fa68: sub rcx, r8
    rcx = v5582;

    // 0x18090fa6b: sub rcx, rsi
    rcx = v5590;

    // 0x18090fa82: add r11, r8
    r11 = v5616;

    // 0x18090fa85: add r11, rsi
    r11 = v5624;

    // 0x18090fa92: mov r8, qword ptr [rbp - 0x90]
    r8 = v3991;

    // 0x18090fa99: mov rdi, r8
    rdi = v5642;

    // 0x18090fa9c: xor rdi, rdx
    rdi = v5640;

    // 0x18090faa3: mov rcx, rdi
    rcx = v5653;

    // 0x18090faaa: mov rsi, rdi
    rsi = v5653;

    // 0x18090fab8: add r11, rax
    r11 = v5632;

    // 0x18090fad0: mov rdi, r8
    rdi = v5642;

    // 0x18090fad3: xor rdi, rax
    rdi = v5716;

    // 0x18090fada: mov rcx, rdi
    rcx = v5727;

    // 0x18090fae1: mov rdx, rdi
    rdx = v5727;

    // 0x18090fb0f: mov rsi, r9
    rsi = v5785;

    // 0x18090fb12: mov r12, qword ptr [rbp - 0x28]
    r12 = v3504;

    // 0x18090fb16: and rsi, r12
    rsi = t3;

    // 0x18090fb19: add rsi, rsi
    rsi = t4;

    // 0x18090fb1c: lea rax, [r9 + r12]
    rax = t5;

    // 0x18090fb20: mov rcx, rax
    rcx = v5812;

    // 0x18090fb23: sub rax, rsi
    rax = t6;

    // 0x18090fb26: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4347;

    // 0x18090fb3b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3348;

    // 0x18090fb42: add r15, r10
    r15 = t7;

    // 0x18090fb4c: or rdi, qword ptr [rbp - 0x48]
    rdi = v5849;

    // 0x18090fb50: mov rsi, rdi
    rsi = v5856;

    // 0x18090fb53: imul rsi, r15
    rsi = v5839;

    // 0x18090fb57: mov r13, r12
    r13 = v5795;

    // 0x18090fb64: and r13, r11
    r13 = t8;

    // 0x18090fb67: and rcx, r11
    rcx = t9;

    // 0x18090fb6a: mov r14, r12
    r14 = v5795;

    // 0x18090fb6d: shr r14, 0x2a
    r14 = t10;

    // 0x18090fb71: mov r8, r9
    r8 = v5785;

    // 0x18090fb78: shr r12, 0x29
    r12 = t11;

    // 0x18090fb80: and r9d, r12d
    r9 = t12;

    // 0x18090fb86: adc r8d, r14d
    r8 = t13;

    // 0x18090fb89: and rax, r11
    rax = t14;

    // 0x18090fb8f: sbb r8d, r9d
    r8 = t15;

    // 0x18090fb92: shl r8, 0x2a
    r8 = t16;

    // 0x18090fb96: add r8, rax
    r8 = t17;

    // 0x18090fb99: mov rax, qword ptr [rbp - 0xb0]
    rax = v3327;

    // 0x18090fba0: sub rax, rsi
    rax = t18;

    // 0x18090fba3: add r8, rax
    r8 = t19;

    // 0x18090fba6: add r8, r10
    r8 = t20;

    // 0x18090fba9: sub r15, rsi
    r15 = t21;

    // 0x18090fbac: mov r11, qword ptr [rbp - 0x78]
    r11 = v3226;

    // 0x18090fbb0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3286;

    // 0x18090fbba: add rax, rsi
    rax = t22;

    // 0x18090fbbd: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4916;

    // 0x18090fbc5: sub r15, r8
    r15 = v6009;

    // 0x18090fbc8: add rax, r8
    rax = v6029;

    // 0x18090fbd5: add r8, rax
    r8 = t23;

    // 0x18090fbd8: mov r10, qword ptr [rbp - 0x30]
    r10 = v5257;

    // 0x18090fbdc: or r10, qword ptr [rbp - 0x18]
    r10 = v5098;

    // 0x18090fbe4: or r10, qword ptr [rbp - 0x20]
    r10 = v5483;

    // 0x18090fbec: add r8, r15
    r8 = v6061;

    // 0x18090fc13: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3408;

    // 0x18090fc1a: add r13, rax
    r13 = t24;

    // 0x18090fc1d: mov rcx, rdi
    rcx = v5856;

    // 0x18090fc20: imul rcx, r13
    rcx = v6131;

    // 0x18090fc24: mov r15, r9
    r15 = v6119;

    // 0x18090fc34: mov rax, qword ptr [rbp - 0xc0]
    rax = v3427;

    // 0x18090fc67: sub rax, rcx
    rax = t25;

    // 0x18090fc6a: add r9, rax
    r9 = t26;

    // 0x18090fc6d: sub r13, rcx
    r13 = t27;

    // 0x18090fc70: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3369;

    // 0x18090fc7a: add rsi, rcx
    rsi = t28;

    // 0x18090fc81: sub r13, r9
    r13 = v6237;

    // 0x18090fc84: add rsi, r9
    rsi = v6255;

    // 0x18090fc91: add rcx, rsi
    rcx = t29;

    // 0x18090fc98: add rcx, r13
    rcx = v6285;

    // 0x18090fca5: mov r11, qword ptr [rbp - 0x28]
    r11 = v3504;

    // 0x18090fca9: mov r9, r11
    r9 = v6307;

    // 0x18090fcac: and r9, rsi
    r9 = t30;

    // 0x18090fcaf: add r9, r9
    r9 = t31;

    // 0x18090fcb2: add r11, rsi
    r11 = t32;

    // 0x18090fcb5: mov r15, r11
    r15 = v6326;

    // 0x18090fcb8: sub r11, r9
    r11 = t33;

    // 0x18090fcc5: and r15, rax
    r15 = t34;

    // 0x18090fcc8: and r11, rax
    r11 = t35;

    // 0x18090fccb: and r12d, 0x49ef0
    r12 = t36;

    // 0x18090fcd8: seta r13b
    r13 = t37;

    // 0x18090fcdc: or r13d, r12d
    r13 = t38;

    // 0x18090fcec: mov rax, qword ptr [rbp - 0x38]
    rax = v5686;

    // 0x18090fcfc: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x18090fd0a: adc r14d, 0
    r14 = t39;

    // 0x18090fd12: sub r14d, r13d
    r14 = t40;

    // 0x18090fd15: add r14d, 0x24f78
    r14 = t41;

    // 0x18090fd1c: shl r14, 0x2a
    r14 = t42;

    // 0x18090fd20: or r14, r11
    r14 = t43;

    // 0x18090fd29: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3517;

    // 0x18090fd30: mov rcx, rsi
    rcx = v6509;

    // 0x18090fd33: and rsi, 0xffffffffffffff00
    rsi = t44;

    // 0x18090fd3d: sub rsi, r14
    rsi = t45;

    // 0x18090fd40: add rsi, rdx
    rsi = t46;

    // 0x18090fd43: sub rcx, r14
    rcx = t47;

    // 0x18090fd46: imul rdi, rcx
    rdi = v6538;

    // 0x18090fd4a: lea rdx, [rdi + r14]
    rdx = t48;

    // 0x18090fd4e: sub rsi, rdi
    rsi = t49;

    // 0x18090fd51: sub rcx, rdi
    rcx = t50;

    // 0x18090fd58: add rdx, rsi
    rdx = v6550;

    // 0x18090fd5b: sub rcx, rsi
    rcx = v6560;

    // 0x18090fd62: add rcx, rdx
    rcx = v6572;

    // 0x18090fd6c: mov r10, rax
    r10 = v6418;

    // 0x18090fd6f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2885;

    // 0x18090fd73: mov rax, qword ptr [rbp - 0x108]
    rax = v3530;

    // 0x18090fd7a: sub rax, rsi
    rax = v6615;

    // 0x18090fd87: mov r8, qword ptr [rbp - 0x50]
    r8 = v3130;

    // 0x18090fd8b: imul rdx, r8
    rdx = v6625;

    // 0x18090fd9c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4359;

    // 0x18090fda7: or rcx, r8
    rcx = v6627;

    // 0x18090fdaa: mov r11, qword ptr [rbp - 0x20]
    r11 = v5483;

    // 0x18090fdae: or rcx, r11
    rcx = v6649;

    // 0x18090fdb1: or rcx, qword ptr [rbp - 0x10]
    rcx = v6658;

    // 0x18090fdb5: mov r14, qword ptr [rbp - 0x48]
    r14 = v4466;

    // 0x18090fdb9: or rcx, r14
    rcx = v6665;

    // 0x18090fdbc: or rcx, rbx
    rcx = v6674;

    // 0x18090fdbf: imul rcx, rax
    rcx = v6617;

    // 0x18090fdc3: add rcx, rsi
    rcx = v6688;

    // 0x18090fdcd: mov r9, r10
    r9 = v6611;

    // 0x18090fdda: mov rax, qword ptr [rbp - 0x68]
    rax = v4347;

    // 0x18090fdee: imul rdi, r8
    rdi = v6726;

    // 0x18090fe13: mov rbx, r14
    rbx = v6672;

    // 0x18090fe19: sub r10, r8
    r10 = v6771;

    // 0x18090fe26: mov rax, qword ptr [rbp - 0x70]
    rax = v3681;

    // 0x18090fe2a: mov r15, rax
    r15 = v6789;

    // 0x18090fe34: mov rcx, r15
    rcx = v6800;

    // 0x18090fe3b: mov r13, r15
    r13 = v6800;

    // 0x18090fe63: mov r14, rax
    r14 = v6789;

    // 0x18090fe6d: mov rcx, r14
    rcx = v6861;

    // 0x18090fe74: mov r15, r14
    r15 = v6861;

    // 0x18090fe95: mov r15, qword ptr [rbp - 0x18]
    r15 = v5098;

    // 0x18090fea0: sub rcx, r8
    rcx = v6923;

    // 0x18090fea3: sub rcx, rsi
    rcx = v6931;

    // 0x18090feb3: mov r13, qword ptr [rbp - 0x30]
    r13 = v5257;

    // 0x18090febe: sub rax, r8
    rax = v6963;

    // 0x18090fec1: sub rax, rsi
    rax = v6971;

    // 0x18090fec4: sub rax, r10
    rax = v6979;

    // 0x18090fed4: add r8, rdi
    r8 = v6738;

    // 0x18090fed7: add r8, rsi
    r8 = v7005;

    // 0x18090feda: add r8, r10
    r8 = v7013;

    // 0x18090feea: mov r14, r11
    r14 = v6656;

    // 0x18090fef1: add rsi, rcx
    rsi = v7031;

    // 0x18090fef4: mov r11, r9
    r11 = v6711;

    // 0x18090fefe: mov r10, qword ptr [rbp - 0x78]
    r10 = v3226;

    // 0x18090ff02: mov rax, qword ptr [rbp - 0x100]
    rax = v4120;

    // 0x18090ff19: mov r9, qword ptr [rbp - 0x50]
    r9 = v3130;

    // 0x18090ff1d: imul rcx, r9
    rcx = v7080;

    // 0x18090ff21: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3306;

    // 0x18090ff43: add rsi, rcx
    rsi = v7090;

    // 0x18090ff54: mov rax, qword ptr [rbp - 0xa0]
    rax = v5031;

    // 0x18090ff5e: sub rax, rcx
    rax = v7150;

    // 0x18090ff72: mov rax, qword ptr [rbp - 0x40]
    rax = v5554;

    // 0x18090ff7c: sub rax, rcx
    rax = v7190;

    // 0x18090ff7f: sub rax, rdi
    rax = v7198;

    // 0x18090ff8f: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3491;

    // 0x18090ff9c: add rbx, rcx
    rbx = v7234;

    // 0x18090ff9f: add rbx, rdi
    rbx = v7242;

    // 0x18090ffb3: add rcx, r8
    rcx = v7260;

    // 0x18090ffc7: imul rax, r9
    rax = v7291;

    // 0x18090ffcb: sub rdx, r12
    rdx = v6629;

    // 0x18090ffe1: sub rdx, rsi
    rdx = v7297;

    // 0x18090fff6: sub rdx, rdi
    rdx = v7313;

    // 0x18091000b: sub rdx, r8
    rdx = v7335;

    // 0x180910018: add rax, r12
    rax = v7377;

    // 0x18091001b: add rax, rsi
    rax = v7385;

    // 0x18091001e: add rax, rdi
    rax = v7393;

    // 0x180910021: add rax, r8
    rax = v7401;

    // 0x180910024: add rax, rdx
    rax = v7409;

    // 0x180910027: mov rcx, rax
    rcx = v7417;

    // 0x18091003b: mov r12, r11
    r12 = v7053;

    // 0x180910045: pop rbp
    rbp = v2057;

    // 0x18090f154: mov rbp, rsp
    rbp = v7460;

    // 0x18090f15e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18090f166: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18090f16e: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v7272;

    // 0x18090f197: mov rdi, rcx
    rdi = v7484;

    // 0x18090f19a: mov r8, rcx
    r8 = v7484;

    // 0x18090f19d: xor rdi, r10
    rdi = v7499;

    // 0x18090f1a4: mov rcx, rdi
    rcx = v7512;

    // 0x18090f1ab: mov r9, rdi
    r9 = v7512;

    // 0x18090f1cc: mov rbx, r8
    rbx = v7503;

    // 0x18090f1cf: mov r15, r8
    r15 = v7503;

    // 0x18090f1d2: xor rbx, r11
    rbx = v7558;

    // 0x18090f1d9: mov rcx, rbx
    rcx = v7571;

    // 0x18090f1e0: mov rdi, rbx
    rdi = v7571;

    // 0x18090f216: mov r11, r15
    r11 = v7562;

    // 0x18090f21d: xor r11, r9
    r11 = v7641;

    // 0x18090f224: mov rcx, r11
    rcx = v7663;

    // 0x18090f22b: mov rbx, r11
    rbx = v7663;

    // 0x18090f24e: or rcx, r10
    rcx = v7634;

    // 0x18090f25e: mov r10, r15
    r10 = v7562;

    // 0x18090f261: xor r10, r9
    r10 = v7735;

    // 0x18090f268: mov rcx, r10
    rcx = v7746;

    // 0x18090f26f: mov r11, r10
    r11 = v7746;

    // 0x18090f29e: imul r8, rcx
    r8 = v7602;

    // 0x18090f2c5: mov r15, r14
    r15 = v7486;

    // 0x18090f2dd: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18090f2e9: imul rsi, r9
    rsi = v7916;

    // 0x18090f316: mov rsi, rdx
    rsi = v7903;

    // 0x18090f31c: mov rdx, rsi
    rdx = v7983;

    // 0x18090f330: mov r8, qword ptr [r12 + 0x38]
    r8 = v6100;

    // 0x18090f335: add r8, rdx
    r8 = t51;

    // 0x18090f35d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v6297;

    // 0x18090f362: add rdx, rsi
    rdx = t52;

    // 0x18090f37b: mov r9, rsi
    r9 = v8104;

    // 0x18090f3a8: mov rdx, qword ptr [r12]
    rdx = v6405;

    // 0x18090f3b3: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18090f3bc: mov rdx, qword ptr [r12 + 0x80]
    rdx = v6592;

    // 0x18090f3cb: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6692;

    // 0x18090f3e1: mov r9, qword ptr [r12 + 0x198]
    r9 = v7045;

    // 0x18090f418: mov r8, r10
    r8 = v7877;

    // 0x18090f42f: mov rcx, r9
    rcx = v8231;

    // 0x18090f43c: mov rax, r9
    rax = v8231;

    // 0x18090f453: mov rbx, r9
    rbx = v8231;

    // 0x18090f456: mov r14, r9
    r14 = v8231;

    // 0x18090f460: mov rcx, rbx
    rcx = v8367;

    // 0x18090f467: mov r9, rbx
    r9 = v8367;

    // 0x18090f489: mov rbx, r14
    rbx = v8358;

    // 0x18090f493: mov rcx, rbx
    rcx = v8432;

    // 0x18090f49a: mov r12, rbx
    r12 = v8432;

    // 0x18090f4b8: mov rbx, r14
    rbx = v8358;

    // 0x18090f4bb: mov rdx, r14
    rdx = v8358;

    // 0x18090f4c9: mov rcx, rbx
    rcx = v8503;

    // 0x18090f4d0: mov r14, rbx
    r14 = v8503;

    // 0x18090f516: mov r11, rdx
    r11 = v8483;

    // 0x18090f520: mov rcx, r11
    rcx = v8611;

    // 0x18090f527: mov r14, r11
    r14 = v8611;

    // 0x18090f548: mov edx, dword ptr [r8 + rsi]
    rdx = t53;

    // 0x18090f556: mov r10, rcx
    r10 = v8675;

    // 0x18090f567: mov r8, qword ptr [rbp - 0x80]
    r8 = v7562;

    // 0x18090f56b: xor r8, rsi
    r8 = v8695;

    // 0x18090f572: mov rcx, r8
    rcx = v8706;

    // 0x18090f579: mov r9, r8
    r9 = v8706;

    // 0x18090f587: add r13, rax
    r13 = v8576;

    // 0x18090f59b: mov r8, rdx
    r8 = v8669;

    // 0x18090f59e: xor r8, rax
    r8 = t54;

    // 0x18090f5a1: imul r8, rax
    r8 = t55;

    // 0x18090f5a5: mov rcx, r8
    rcx = v8769;

    // 0x18090f5a8: shr rcx, 0x3c
    rcx = t56;

    // 0x18090f5ac: mov rsi, r8
    rsi = v8769;

    // 0x18090f5af: shr rsi, 0x20
    rsi = t57;

    // 0x18090f5b3: shr rsi, cl
    rsi = t58;

    // 0x18090f5c0: xor rsi, r8
    rsi = t59;

    // 0x18090f5c3: imul rsi, rax
    rsi = t60;

    // 0x18090f5d1: mov r8, rdx
    r8 = v8669;

    // 0x18090f5d4: xor r8, rdi
    r8 = t61;

    // 0x18090f5d7: imul r8, rdi
    r8 = t62;

    // 0x18090f5db: mov rcx, r8
    rcx = v8838;

    // 0x18090f5de: shr rcx, 0x3c
    rcx = t63;

    // 0x18090f5e2: mov rax, r8
    rax = v8838;

    // 0x18090f5e5: shr rax, 0x20
    rax = t64;

    // 0x18090f5e9: shr rax, cl
    rax = t65;

    // 0x18090f5ec: xor rax, r8
    rax = t66;

    // 0x18090f5ef: imul rax, rdi
    rax = t67;

    // 0x18090f5f3: xor rsi, rax
    rsi = t68;

    // 0x18090f600: xor r8, rsi
    r8 = t69;

    // 0x18090f60d: mov rdi, rdx
    rdi = v8669;

    // 0x18090f610: xor rdi, rsi
    rdi = t70;

    // 0x18090f613: imul rdi, rsi
    rdi = t71;

    // 0x18090f617: mov rcx, rdi
    rcx = v8905;

    // 0x18090f61a: shr rcx, 0x3c
    rcx = t72;

    // 0x18090f61e: mov r11, rdi
    r11 = v8905;

    // 0x18090f621: shr r11, 0x20
    r11 = t73;

    // 0x18090f625: shr r11, cl
    r11 = t74;

    // 0x18090f628: xor r11, rdi
    r11 = t75;

    // 0x18090f62b: imul r11, rsi
    r11 = t76;

    // 0x18090f62f: xor r11, rax
    r11 = t77;

    // 0x18090f63c: xor rcx, r11
    rcx = t78;

    // 0x18090f667: imul rsi, qword ptr [rbp - 0x50]
    rsi = v9002;

    // 0x18090f66c: mov r10, qword ptr [rbp - 0x18]
    r10 = v7864;

    // 0x18090f676: mov r13, r15
    r13 = v7862;

    // 0x18090f691: imul rdi, r9
    rdi = v9029;

    // 0x18090f695: or rcx, r8
    rcx = t79;

    // 0x18090f698: sete bl
    rbx = t80;

    // 0x18090f6a5: mov r11, rdx
    r11 = v8669;

    // 0x18090f6a8: xor r11, r8
    r11 = t81;

    // 0x18090f6ab: imul r11, r8
    r11 = t82;

    // 0x18090f6af: mov rcx, r11
    rcx = v9074;

    // 0x18090f6b2: shr rcx, 0x3c
    rcx = t83;

    // 0x18090f6b6: mov r14, r11
    r14 = v9074;

    // 0x18090f6b9: shr r14, 0x20
    r14 = t84;

    // 0x18090f6bd: shr r14, cl
    r14 = t85;

    // 0x18090f6c0: xor r14, r11
    r14 = t86;

    // 0x18090f6c3: imul r14, r8
    r14 = t87;

    // 0x18090f6c7: and bl, r10b
    rbx = t88;

    // 0x18090f6ca: xor r14, rax
    r14 = t89;

    // 0x18090f6e0: sete r10b
    r10 = t90;

    // 0x18090f6e4: movzx ecx, bl
    rcx = t91;

    // 0x18090f6e7: and r10d, ecx
    r10 = t92;

    // 0x18090f6f8: mov r11, rdx
    r11 = v8669;

    // 0x18090f6fb: xor r11, r8
    r11 = t93;

    // 0x18090f6fe: imul r11, r8
    r11 = t94;

    // 0x18090f702: mov rcx, r11
    rcx = v9176;

    // 0x18090f705: shr rcx, 0x3c
    rcx = t95;

    // 0x18090f709: mov r9, r11
    r9 = v9176;

    // 0x18090f70c: shr r9, 0x20
    r9 = t96;

    // 0x18090f710: shr r9, cl
    r9 = t97;

    // 0x18090f713: xor r9, r11
    r9 = t98;

    // 0x18090f716: imul r9, r8
    r9 = t99;

    // 0x18090f71a: xor r9, rax
    r9 = t100;

    // 0x18090f727: mov rax, r9
    rax = v9216;

    // 0x18090f72a: sub rax, rdi
    rax = t101;

    // 0x18090f737: add r9, rax
    r9 = t102;

    // 0x18090f744: mov r11, rdx
    r11 = v8669;

    // 0x18090f747: xor r11, rsi
    r11 = t103;

    // 0x18090f74a: imul r11, rsi
    r11 = t104;

    // 0x18090f74e: mov rcx, r11
    rcx = v9273;

    // 0x18090f751: shr rcx, 0x3c
    rcx = t105;

    // 0x18090f755: mov rax, r11
    rax = v9273;

    // 0x18090f758: shr rax, 0x20
    rax = t106;

    // 0x18090f75c: shr rax, cl
    rax = t107;

    // 0x18090f769: mov r14, rdx
    r14 = v8669;

    // 0x18090f76c: xor r14, rbx
    r14 = t108;

    // 0x18090f76f: imul r14, rbx
    r14 = t109;

    // 0x18090f773: mov rcx, r14
    rcx = v9313;

    // 0x18090f776: shr rcx, 0x3c
    rcx = t110;

    // 0x18090f77a: mov r15, r14
    r15 = v9313;

    // 0x18090f77d: shr r15, 0x20
    r15 = t111;

    // 0x18090f781: shr r15, cl
    r15 = t112;

    // 0x18090f784: xor rax, r11
    rax = t113;

    // 0x18090f787: imul rax, rsi
    rax = t114;

    // 0x18090f78b: xor r15, r14
    r15 = t115;

    // 0x18090f78e: imul r15, rbx
    r15 = t116;

    // 0x18090f792: xor r15, rax
    r15 = t117;

    // 0x18090f79f: xor rsi, r15
    rsi = t118;

    // 0x18090f7ac: mov rbx, rdx
    rbx = v8669;

    // 0x18090f7af: xor rbx, r11
    rbx = t119;

    // 0x18090f7b2: imul rbx, r11
    rbx = t120;

    // 0x18090f7b6: mov rcx, rbx
    rcx = v9391;

    // 0x18090f7b9: shr rcx, 0x3c
    rcx = t121;

    // 0x18090f7bd: mov r14, rbx
    r14 = v9391;

    // 0x18090f7c0: shr r14, 0x20
    r14 = t122;

    // 0x18090f7c4: shr r14, cl
    r14 = t123;

    // 0x18090f7c7: xor r14, rbx
    r14 = t124;

    // 0x18090f7ca: imul r14, r11
    r14 = t125;

    // 0x18090f7ce: xor r14, rax
    r14 = t126;

    // 0x18090f7db: xor rcx, r14
    rcx = t127;

    // 0x18090f7de: imul r9, r10
    r9 = t128;

    // 0x18090f7e2: or rcx, rsi
    rcx = t129;

    // 0x18090f7e5: sete bl
    rbx = t130;

    // 0x18090f7e8: and bl, byte ptr [rbp - 0x18]
    rbx = t131;

    // 0x18090f7f5: mov r10, rdx
    r10 = v8669;

    // 0x18090f7ff: xor r10, rsi
    r10 = t132;

    // 0x18090f802: imul r10, rsi
    r10 = t133;

    // 0x18090f806: mov rcx, r10
    rcx = v9489;

    // 0x18090f809: shr rcx, 0x3c
    rcx = t134;

    // 0x18090f80d: mov r11, r10
    r11 = v9489;

    // 0x18090f810: shr r11, 0x20
    r11 = t135;

    // 0x18090f814: shr r11, cl
    r11 = t136;

    // 0x18090f817: xor r11, r10
    r11 = t137;

    // 0x18090f81a: imul r11, rsi
    r11 = t138;

    // 0x18090f81e: xor r11, rax
    r11 = t139;

    // 0x18090f830: sete sil
    rsi = t140;

    // 0x18090f834: mov r8, rsi
    r8 = v9553;

    // 0x18090f841: xor rdx, rsi
    rdx = t141;

    // 0x18090f844: imul rdx, rsi
    rdx = t142;

    // 0x18090f848: mov rcx, rdx
    rcx = v9566;

    // 0x18090f84b: shr rcx, 0x3c
    rcx = t143;

    // 0x18090f84f: mov r11, rdx
    r11 = v9566;

    // 0x18090f852: shr r11, 0x20
    r11 = t144;

    // 0x18090f856: shr r11, cl
    r11 = t145;

    // 0x18090f859: movzx ecx, bl
    rcx = t146;

    // 0x18090f85c: and r8d, ecx
    r8 = t147;

    // 0x18090f863: xor r11, rdx
    r11 = t148;

    // 0x18090f866: imul r11, rsi
    r11 = t149;

    // 0x18090f86a: xor r11, rax
    r11 = t150;

    // 0x18090f86d: add r9, rdi
    r9 = t151;

    // 0x18090f870: sub r11, r9
    r11 = t152;

    // 0x18090f87d: add r14, r11
    r14 = t153;

    // 0x18090f88a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8358;

    // 0x18090f88e: mov rsi, rdx
    rsi = v9664;

    // 0x18090f898: mov rcx, rsi
    rcx = v9675;

    // 0x18090f89f: mov rdi, rsi
    rdi = v9675;

    // 0x18090f8ba: imul r14, r8
    r14 = t154;

    // 0x18090f8be: mov rax, r13
    rax = v9025;

    // 0x18090f8c5: mov r10, qword ptr [rbp - 0x10]
    r10 = v8271;

    // 0x18090f8d0: lea r11, [r9 + r14]
    r11 = t155;

    // 0x18090f8de: sub r8, r11
    r8 = t156;

    // 0x18090f8ec: mov rax, rdi
    rax = v9715;

    // 0x18090f8ef: sub rax, r9
    rax = t157;

    // 0x18090f8f2: sub rax, r14
    rax = t158;

    // 0x18090f8f5: sub rax, r8
    rax = v9809;

    // 0x18090f902: mov rbx, rdx
    rbx = v9664;

    // 0x18090f90c: mov rcx, rbx
    rcx = v9836;

    // 0x18090f913: mov r12, rbx
    r12 = v9836;

    // 0x18090f927: add rsi, rax
    rsi = t159;

    // 0x18090f93b: mov rax, rdx
    rax = v9664;

    // 0x18090f93e: mov rbx, rdx
    rbx = v9664;

    // 0x18090f948: mov rcx, rbx
    rcx = v9899;

    // 0x18090f94f: mov rdx, rbx
    rdx = v9899;

    // 0x18090f960: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8675;

    // 0x18090f967: mov r9, r10
    r9 = v9750;

    // 0x18090f991: mov r15, rax
    r15 = v9888;

    // 0x18090f994: mov r10, rax
    r10 = v9888;

    // 0x18090f99e: mov rcx, r15
    rcx = v10004;

    // 0x18090f9a5: mov r12, r15
    r12 = v10004;

    // 0x18090f9e0: mov rcx, rax
    rcx = v10086;

    // 0x18090f9e7: mov r12, rax
    r12 = v10086;

    // 0x18090f9f5: mov r9, qword ptr [rbp - 0x20]
    r9 = v8961;

    // 0x18090fa24: mov r9, rax
    r9 = v10167;

    // 0x18090fa35: mov rdi, r10
    rdi = v9995;

    // 0x18090fa3f: mov rcx, rdi
    rcx = v10198;

    // 0x18090fa46: mov r10, rdi
    r10 = v10198;

    // 0x18090fa5e: mov rcx, r10
    rcx = v10238;

    // 0x18090fa61: sub rcx, qword ptr [rbp - 0x38]
    rcx = t160;

    // 0x18090fa65: sub rcx, r14
    rcx = t161;

    // 0x18090fa68: sub rcx, r8
    rcx = v10266;

    // 0x18090fa6b: sub rcx, rsi
    rcx = v10274;

    // 0x18090fa78: add rax, rcx
    rax = t162;

    // 0x18090fa7b: add r11, qword ptr [rbp - 0x88]
    r11 = t163;

    // 0x18090fa82: add r11, r8
    r11 = v10300;

    // 0x18090fa85: add r11, rsi
    r11 = v10308;

    // 0x18090fa92: mov r8, qword ptr [rbp - 0x90]
    r8 = v8669;

    // 0x18090fa99: mov rdi, r8
    rdi = v10326;

    // 0x18090fa9c: xor rdi, rdx
    rdi = t164;

    // 0x18090fa9f: imul rdi, rdx
    rdi = t165;

    // 0x18090faa3: mov rcx, rdi
    rcx = v10337;

    // 0x18090faa6: shr rcx, 0x3c
    rcx = t166;

    // 0x18090faaa: mov rsi, rdi
    rsi = v10337;

    // 0x18090faad: shr rsi, 0x20
    rsi = t167;

    // 0x18090fab1: shr rsi, cl
    rsi = t168;

    // 0x18090fab8: add r11, rax
    r11 = v10316;

    // 0x18090fabf: xor rsi, rdi
    rsi = t169;

    // 0x18090fac2: imul rsi, rdx
    rsi = t170;

    // 0x18090fad0: mov rdi, r8
    rdi = v10326;

    // 0x18090fad3: xor rdi, rax
    rdi = t171;

    // 0x18090fad6: imul rdi, rax
    rdi = t172;

    // 0x18090fada: mov rcx, rdi
    rcx = v10411;

    // 0x18090fadd: shr rcx, 0x3c
    rcx = t173;

    // 0x18090fae1: mov rdx, rdi
    rdx = v10411;

    // 0x18090fae4: shr rdx, 0x20
    rdx = t174;

    // 0x18090fae8: shr rdx, cl
    rdx = t175;

    // 0x18090faeb: xor rdx, rdi
    rdx = t176;

    // 0x18090faee: imul rdx, rax
    rdx = t177;

    // 0x18090faf2: xor rdx, rsi
    rdx = t178;

    // 0x18090faff: xor rax, rdx
    rax = t179;

    // 0x18090fb0c: add r9, rax
    r9 = t180;

    // 0x18090fb0f: mov rsi, r9
    rsi = v10469;

    // 0x18090fb12: mov r12, qword ptr [rbp - 0x28]
    r12 = v8181;

    // 0x18090fb16: and rsi, r12
    rsi = t181;

    // 0x18090fb19: add rsi, rsi
    rsi = t182;

    // 0x18090fb1c: lea rax, [r9 + r12]
    rax = t183;

    // 0x18090fb20: mov rcx, rax
    rcx = v10496;

    // 0x18090fb23: sub rax, rsi
    rax = t184;

    // 0x18090fb26: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9025;

    // 0x18090fb3b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v8025;

    // 0x18090fb42: add r15, r10
    r15 = t185;

    // 0x18090fb4c: or rdi, qword ptr [rbp - 0x48]
    rdi = v9147;

    // 0x18090fb50: mov rsi, rdi
    rsi = v10540;

    // 0x18090fb53: imul rsi, r15
    rsi = t186;

    // 0x18090fb57: mov r13, r12
    r13 = v10479;

    // 0x18090fb64: and r13, r11
    r13 = t187;

    // 0x18090fb67: and rcx, r11
    rcx = t188;

    // 0x18090fb6a: mov r14, r12
    r14 = v10479;

    // 0x18090fb6d: shr r14, 0x2a
    r14 = t189;

    // 0x18090fb71: mov r8, r9
    r8 = v10469;

    // 0x18090fb74: shr r8, 0x2a
    r8 = t190;

    // 0x18090fb78: shr r12, 0x29
    r12 = t191;

    // 0x18090fb7c: shr r9, 0x29
    r9 = t192;

    // 0x18090fb80: and r9d, r12d
    r9 = t193;

    // 0x18090fb86: adc r8d, r14d
    r8 = t194;

    // 0x18090fb89: and rax, r11
    rax = t195;

    // 0x18090fb8f: sbb r8d, r9d
    r8 = t196;

    // 0x18090fb92: shl r8, 0x2a
    r8 = t197;

    // 0x18090fb96: add r8, rax
    r8 = t198;

    // 0x18090fb99: mov rax, qword ptr [rbp - 0xb0]
    rax = v8004;

    // 0x18090fba0: sub rax, rsi
    rax = t199;

    // 0x18090fba3: add r8, rax
    r8 = t200;

    // 0x18090fba6: add r8, r10
    r8 = t201;

    // 0x18090fba9: sub r15, rsi
    r15 = t202;

    // 0x18090fbac: mov r11, qword ptr [rbp - 0x78]
    r11 = v7903;

    // 0x18090fbb0: mov rax, qword ptr [rbp - 0xb8]
    rax = v7963;

    // 0x18090fbba: add rax, rsi
    rax = t203;

    // 0x18090fbbd: mov rbx, qword ptr [rbp - 0x60]
    rbx = v9600;

    // 0x18090fbc1: imul r8, rbx
    r8 = t204;

    // 0x18090fbc5: sub r15, r8
    r15 = t205;

    // 0x18090fbc8: add rax, r8
    rax = t206;

    // 0x18090fbd5: add r8, rax
    r8 = t207;

    // 0x18090fbd8: mov r10, qword ptr [rbp - 0x30]
    r10 = v9941;

    // 0x18090fbdc: or r10, qword ptr [rbp - 0x18]
    r10 = v9782;

    // 0x18090fbe4: or r10, qword ptr [rbp - 0x20]
    r10 = v10167;

    // 0x18090fbec: add r8, r15
    r8 = v10745;

    // 0x18090fbf9: xor rcx, rdx
    rcx = t208;

    // 0x18090fc06: add r9, rcx
    r9 = t209;

    // 0x18090fc13: mov r13, qword ptr [rbp - 0xd0]
    r13 = v8085;

    // 0x18090fc1a: add r13, rax
    r13 = t210;

    // 0x18090fc1d: mov rcx, rdi
    rcx = v10540;

    // 0x18090fc20: imul rcx, r13
    rcx = t211;

    // 0x18090fc24: mov r15, r9
    r15 = v10803;

    // 0x18090fc31: and r15, rsi
    r15 = t212;

    // 0x18090fc34: mov rax, qword ptr [rbp - 0xc0]
    rax = v8104;

    // 0x18090fc3b: add rax, r9
    rax = t213;

    // 0x18090fc3e: and rax, rsi
    rax = t214;

    // 0x18090fc41: shr r9, 0x2a
    r9 = t215;

    // 0x18090fc48: adc r9d, dword ptr [rbp - 0xc8]
    r9 = t216;

    // 0x18090fc4f: add rax, qword ptr [rbp - 0xd8]
    rax = t217;

    // 0x18090fc56: shl r9, 0x2a
    r9 = t218;

    // 0x18090fc64: add r9, rsi
    r9 = t219;

    // 0x18090fc67: sub rax, rcx
    rax = t220;

    // 0x18090fc6a: add r9, rax
    r9 = t221;

    // 0x18090fc6d: sub r13, rcx
    r13 = t222;

    // 0x18090fc70: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8046;

    // 0x18090fc7a: add rsi, rcx
    rsi = t223;

    // 0x18090fc7d: imul r9, rbx
    r9 = t224;

    // 0x18090fc81: sub r13, r9
    r13 = t225;

    // 0x18090fc84: add rsi, r9
    rsi = t226;

    // 0x18090fc91: add rcx, rsi
    rcx = t227;

    // 0x18090fc98: add rcx, r13
    rcx = v10970;

    // 0x18090fca5: mov r11, qword ptr [rbp - 0x28]
    r11 = v8181;

    // 0x18090fca9: mov r9, r11
    r9 = v10992;

    // 0x18090fcac: and r9, rsi
    r9 = t228;

    // 0x18090fcaf: add r9, r9
    r9 = t229;

    // 0x18090fcb2: add r11, rsi
    r11 = t230;

    // 0x18090fcb5: mov r15, r11
    r15 = v11011;

    // 0x18090fcb8: sub r11, r9
    r11 = t231;

    // 0x18090fcc5: and r15, rax
    r15 = t232;

    // 0x18090fcc8: and r11, rax
    r11 = t233;

    // 0x18090fccb: and r12d, 0x49ef0
    r12 = t234;

    // 0x18090fcd8: seta r13b
    r13 = t235;

    // 0x18090fcdc: or r13d, r12d
    r13 = t236;

    // 0x18090fcec: mov rax, qword ptr [rbp - 0x38]
    rax = v10370;

    // 0x18090fcf0: lea rsi, [rsi + rax + 0x8a2a]
    rsi = t237;

    // 0x18090fcfc: mov rax, qword ptr [rbp - 0x98]
    rax = v7445;

    // 0x18090fd0a: adc r14d, 0
    r14 = t238;

    // 0x18090fd12: sub r14d, r13d
    r14 = t239;

    // 0x18090fd15: add r14d, 0x24f78
    r14 = t240;

    // 0x18090fd1c: shl r14, 0x2a
    r14 = t241;

    // 0x18090fd20: or r14, r11
    r14 = t242;

    // 0x18090fd23: xor dl, 0x88
    rdx = t243;

    // 0x18090fd26: add dl, 0x33
    rdx = t244;

    // 0x18090fd29: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8194;

    // 0x18090fd30: mov rcx, rsi
    rcx = v11194;

    // 0x18090fd33: and rsi, 0xffffffffffffff00
    rsi = t245;

    // 0x18090fd3a: movzx edx, dl
    rdx = t246;

    // 0x18090fd3d: sub rsi, r14
    rsi = t247;

    // 0x18090fd40: add rsi, rdx
    rsi = t248;

    // 0x18090fd43: sub rcx, r14
    rcx = t249;

    // 0x18090fd46: imul rdi, rcx
    rdi = t250;

    // 0x18090fd4a: lea rdx, [rdi + r14]
    rdx = t251;

    // 0x18090fd4e: sub rsi, rdi
    rsi = t252;

    // 0x18090fd51: sub rcx, rdi
    rcx = t253;

    // 0x18090fd54: imul rsi, rbx
    rsi = t254;

    // 0x18090fd58: add rdx, rsi
    rdx = t255;

    // 0x18090fd5b: sub rcx, rsi
    rcx = t256;

    // 0x18090fd62: add rcx, rdx
    rcx = v11259;

    // 0x18090fd6c: mov r10, rax
    r10 = v11103;

    // 0x18090fd6f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7562;

    // 0x18090fd73: mov rax, qword ptr [rbp - 0x108]
    rax = v8207;

    // 0x18090fd7a: sub rax, rsi
    rax = v11302;

    // 0x18090fd87: mov r8, qword ptr [rbp - 0x50]
    r8 = v7807;

    // 0x18090fd8b: imul rdx, r8
    rdx = v11312;

    // 0x18090fd9c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9037;

    // 0x18090fda3: imul r12, rcx
    r12 = v11322;

    // 0x18090fda7: or rcx, r8
    rcx = v11330;

    // 0x18090fdaa: mov r11, qword ptr [rbp - 0x20]
    r11 = v10167;

    // 0x18090fdae: or rcx, r11
    rcx = v11336;

    // 0x18090fdb1: or rcx, qword ptr [rbp - 0x10]
    rcx = v11345;

    // 0x18090fdb5: mov r14, qword ptr [rbp - 0x48]
    r14 = v9147;

    // 0x18090fdb9: or rcx, r14
    rcx = t257;

    // 0x18090fdbc: or rcx, rbx
    rcx = t258;

    // 0x18090fdbf: imul rcx, rax
    rcx = t259;

    // 0x18090fdc3: add rcx, rsi
    rcx = v11375;

    // 0x18090fdcd: mov r9, r10
    r9 = v11298;

    // 0x18090fdda: mov rax, qword ptr [rbp - 0x68]
    rax = v9025;

    // 0x18090fdee: imul rdi, r8
    rdi = v11413;

    // 0x18090fe0f: imul r8, r14
    r8 = t260;

    // 0x18090fe13: mov rbx, r14
    rbx = v11359;

    // 0x18090fe19: sub r10, r8
    r10 = t261;

    // 0x18090fe26: mov rax, qword ptr [rbp - 0x70]
    rax = v8358;

    // 0x18090fe2a: mov r15, rax
    r15 = v11476;

    // 0x18090fe34: mov rcx, r15
    rcx = v11487;

    // 0x18090fe3b: mov r13, r15
    r13 = v11487;

    // 0x18090fe4f: add rsi, r10
    rsi = t262;

    // 0x18090fe63: mov r14, rax
    r14 = v11476;

    // 0x18090fe6d: mov rcx, r14
    rcx = v11548;

    // 0x18090fe74: mov r15, r14
    r15 = v11548;

    // 0x18090fe95: mov r15, qword ptr [rbp - 0x18]
    r15 = v9782;

    // 0x18090fea0: sub rcx, r8
    rcx = t263;

    // 0x18090fea3: sub rcx, rsi
    rcx = v11618;

    // 0x18090feb0: add r10, rcx
    r10 = t264;

    // 0x18090feb3: mov r13, qword ptr [rbp - 0x30]
    r13 = v9941;

    // 0x18090febe: sub rax, r8
    rax = t265;

    // 0x18090fec1: sub rax, rsi
    rax = v11658;

    // 0x18090fec4: sub rax, r10
    rax = v11666;

    // 0x18090fed1: add rcx, rax
    rcx = t266;

    // 0x18090fed4: add r8, rdi
    r8 = t267;

    // 0x18090fed7: add r8, rsi
    r8 = v11692;

    // 0x18090feda: add r8, r10
    r8 = v11700;

    // 0x18090fee7: add rsi, r8
    rsi = t268;

    // 0x18090feea: mov r14, r11
    r14 = v11343;

    // 0x18090fef1: add rsi, rcx
    rsi = v11718;

    // 0x18090fef4: mov r11, r9
    r11 = v11398;

    // 0x18090fefe: mov r10, qword ptr [rbp - 0x78]
    r10 = v7903;

    // 0x18090ff02: mov rax, qword ptr [rbp - 0x100]
    rax = v8798;

    // 0x18090ff19: mov r9, qword ptr [rbp - 0x50]
    r9 = v7807;

    // 0x18090ff1d: imul rcx, r9
    rcx = v11767;

    // 0x18090ff21: mov rdi, qword ptr [rbp - 0x110]
    rdi = v7983;

    // 0x18090ff38: add rsi, qword ptr [rbp - 0xf0]
    rsi = t269;

    // 0x18090ff3f: imul rsi, rbx
    rsi = t270;

    // 0x18090ff43: add rsi, rcx
    rsi = t271;

    // 0x18090ff4d: sub rcx, rsi
    rcx = t272;

    // 0x18090ff54: mov rax, qword ptr [rbp - 0xa0]
    rax = v9715;

    // 0x18090ff5b: sub rax, rsi
    rax = t273;

    // 0x18090ff5e: sub rax, rcx
    rax = v11837;

    // 0x18090ff6b: add rdi, rax
    rdi = t274;

    // 0x18090ff72: mov rax, qword ptr [rbp - 0x40]
    rax = v10238;

    // 0x18090ff76: sub rax, rsi
    rax = t275;

    // 0x18090ff79: sub rax, r10
    rax = t276;

    // 0x18090ff7c: sub rax, rcx
    rax = v11877;

    // 0x18090ff7f: sub rax, rdi
    rax = v11885;

    // 0x18090ff8c: add r8, rax
    r8 = t277;

    // 0x18090ff8f: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8168;

    // 0x18090ff99: add rbx, rsi
    rbx = t278;

    // 0x18090ff9c: add rbx, rcx
    rbx = v11921;

    // 0x18090ff9f: add rbx, rdi
    rbx = v11929;

    // 0x18090ffac: add rcx, rbx
    rcx = t279;

    // 0x18090ffb3: add rcx, r8
    rcx = v11947;

    // 0x18090ffc7: imul rax, r9
    rax = v11978;

    // 0x18090ffdc: imul rsi, qword ptr [rbp - 0x48]
    rsi = t280;

    // 0x18090ffe1: sub rdx, rsi
    rdx = t281;

    // 0x18090ffee: add rdi, rdx
    rdi = t282;

    // 0x18090fff1: imul rdi, qword ptr [rbp - 0x60]
    rdi = t283;

    // 0x18090fff6: sub rdx, rdi
    rdx = t284;

    // 0x180910003: add r8, rdx
    r8 = t285;

    // 0x18091000b: sub rdx, r8
    rdx = v12022;

    // 0x18091000e: add rdx, rcx
    rdx = t286;

    // 0x18091001b: add rax, rsi
    rax = t287;

    // 0x18091001e: add rax, rdi
    rax = t288;

    // 0x180910021: add rax, r8
    rax = v12088;

    // 0x180910024: add rax, rdx
    rax = v12096;

    // 0x180910027: mov rcx, rax
    rcx = v12104;

    // 0x180910034: add rax, rcx
    rax = t289;

    // 0x180910037: add rax, qword ptr [rbp - 0x28]
    rax = t290;

    // 0x18091003b: mov r12, r11
    r12 = v11740;

    // 0x180910045: pop rbp
    rbp = v7455;

    // 0x1803d5565: mov rsp, r12
    rsp = v12132;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10784;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10982;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11279;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11379;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180043fc2: mov rsi, r8
    rsi = v12166;

    // 0x180043fc5: mov ebp, edx
    rbp = t291;

    // 0x180043fc7: mov rbx, rcx
    rbx = v12174;

    // 0x180043fd4: mov rdx, r8
    rdx = v12166;

    // 0x180043fd7: imul rdx, rax
    rdx = t292;

    // 0x180043fdb: mov r15, rdx
    r15 = v12353;

    // 0x180043fde: shr r15, 0x20
    r15 = t293;

    // 0x180043fe2: mov rcx, rdx
    rcx = v12353;

    // 0x180043fe5: shr rcx, 0x3c
    rcx = t294;

    // 0x180043fe9: shr r15, cl
    r15 = t295;

    // 0x180043fec: xor r15, rdx
    r15 = t296;

    // 0x180043fef: imul r15, rax
    r15 = t297;

    // 0x180043ff3: xor r15, r8
    r15 = t298;

    // 0x180043ff6: lea rdi, [rbx + 0x28]
    rdi = t299;

    // 0x180044004: imul rax, r15
    rax = t300;

    // 0x180044012: xor rcx, r8
    rcx = t301;

    // 0x180044015: xor rcx, rax
    rcx = t302;

    // 0x180044022: imul rax, r15
    rax = t303;

    // 0x18004402d: sub r8, rax
    r8 = t304;

    // 0x180044030: mov rdx, rdi
    rdx = v12400;

    // 0x180044033: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee7f = t312;
    *(uint8_t*)0x7fff001fee7e = t313;
    *(uint8_t*)0x7fff001fee7d = t314;
    *(uint8_t*)0x7fff001fee7c = t315;
    *(uint8_t*)0x7fff001fee7b = t316;
    *(uint8_t*)0x7fff001fee7a = t317;
    *(uint8_t*)0x7fff001fee79 = t318;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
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
    *(uint8_t*)0x7fff001feebf = t326;
    *(uint8_t*)0x7fff001feebe = t327;
    *(uint8_t*)0x7fff001feebd = t328;
    *(uint8_t*)0x7fff001feebc = t329;
    *(uint8_t*)0x7fff001feebb = t330;
    *(uint8_t*)0x7fff001feeba = t331;
    *(uint8_t*)0x7fff001feeb9 = t332;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t333;
    *(uint8_t*)0x7fff001feec6 = t334;
    *(uint8_t*)0x7fff001feec5 = t335;
    *(uint8_t*)0x7fff001feec4 = t336;
    *(uint8_t*)0x7fff001feec3 = t337;
    *(uint8_t*)0x7fff001feec2 = t338;
    *(uint8_t*)0x7fff001feec1 = t339;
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
    *(uint8_t*)0x7fff001feee7 = t340;
    *(uint8_t*)0x7fff001feee6 = t341;
    *(uint8_t*)0x7fff001feee5 = t342;
    *(uint8_t*)0x7fff001feee4 = t343;
    *(uint8_t*)0x7fff001feee3 = t344;
    *(uint8_t*)0x7fff001feee2 = t345;
    *(uint8_t*)0x7fff001feee1 = t346;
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
    *(uint8_t*)0x7fff001feeff = t347;
    *(uint8_t*)0x7fff001feefe = t348;
    *(uint8_t*)0x7fff001feefd = t349;
    *(uint8_t*)0x7fff001feefc = t350;
    *(uint8_t*)0x7fff001feefb = t351;
    *(uint8_t*)0x7fff001feefa = t352;
    *(uint8_t*)0x7fff001feef9 = t353;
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
    *(uint8_t*)0x7fff001fef0f = t354;
    *(uint8_t*)0x7fff001fef0e = t355;
    *(uint8_t*)0x7fff001fef0d = t356;
    *(uint8_t*)0x7fff001fef0c = t357;
    *(uint8_t*)0x7fff001fef0b = t358;
    *(uint8_t*)0x7fff001fef0a = t359;
    *(uint8_t*)0x7fff001fef09 = t360;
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
    *(uint8_t*)0x7fff001fef37 = t361;
    *(uint8_t*)0x7fff001fef36 = t362;
    *(uint8_t*)0x7fff001fef35 = t363;
    *(uint8_t*)0x7fff001fef34 = t364;
    *(uint8_t*)0x7fff001fef33 = t365;
    *(uint8_t*)0x7fff001fef32 = t366;
    *(uint8_t*)0x7fff001fef31 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef7f = t375;
    *(uint8_t*)0x7fff001fef7e = t376;
    *(uint8_t*)0x7fff001fef7d = t377;
    *(uint8_t*)0x7fff001fef7c = t378;
    *(uint8_t*)0x7fff001fef7b = t379;
    *(uint8_t*)0x7fff001fef7a = t380;
    *(uint8_t*)0x7fff001fef79 = t381;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t382;
    *(uint8_t*)0x7fff001fefbe = t383;
    *(uint8_t*)0x7fff001fefbd = t384;
    *(uint8_t*)0x7fff001fefbc = t385;
    *(uint8_t*)0x7fff001fefbb = t386;
    *(uint8_t*)0x7fff001fefba = t387;
    *(uint8_t*)0x7fff001fefb9 = t388;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f6597: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18142cbd2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18142cbe0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18142cbf5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18090f153: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18090f219: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v2885;

    // 0x18090f28d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090f29a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3130;

    // 0x18090f2ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe47438cc0e50874d;

    // 0x18090f2c2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe47438cc0e50874e;

    // 0x18090f2cc: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3187;

    // 0x18090f2e2: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3226;

    // 0x18090f30f: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3286;

    // 0x18090f31f: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3306;

    // 0x18090f329: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3327;

    // 0x18090f338: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t389;
    *(uint8_t*)0x7fff001fed8e = t390;
    *(uint8_t*)0x7fff001fed8d = t391;
    *(uint8_t*)0x7fff001fed8c = t392;
    *(uint8_t*)0x7fff001fed8b = t393;
    *(uint8_t*)0x7fff001fed8a = t394;
    *(uint8_t*)0x7fff001fed89 = t395;
    *(uint64_t*)0x7fff001fed88 = v3348;

    // 0x18090f34c: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3369;

    // 0x18090f356: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3387;

    // 0x18090f365: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t396;
    *(uint8_t*)0x7fff001fed66 = t397;
    *(uint8_t*)0x7fff001fed65 = t398;
    *(uint8_t*)0x7fff001fed64 = t399;
    *(uint8_t*)0x7fff001fed63 = t400;
    *(uint8_t*)0x7fff001fed62 = t401;
    *(uint8_t*)0x7fff001fed61 = t402;
    *(uint64_t*)0x7fff001fed60 = v3408;

    // 0x18090f374: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3427;

    // 0x18090f382: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v3442;

    // 0x18090f39f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x400;

    // 0x18090f3ac: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3491;

    // 0x18090f3b8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v3504;

    // 0x18090f3c4: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t410;
    *(uint8_t*)0x7fff001fed3e = t411;
    *(uint8_t*)0x7fff001fed3d = t412;
    *(uint8_t*)0x7fff001fed3c = t413;
    *(uint8_t*)0x7fff001fed3b = t414;
    *(uint8_t*)0x7fff001fed3a = t415;
    *(uint8_t*)0x7fff001fed39 = t416;
    *(uint64_t*)0x7fff001fed38 = v3517;

    // 0x18090f3d3: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x18090f3da: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t417;
    *(uint8_t*)0x7fff001fed2e = t418;
    *(uint8_t*)0x7fff001fed2d = t419;
    *(uint8_t*)0x7fff001fed2c = t420;
    *(uint8_t*)0x7fff001fed2b = t421;
    *(uint8_t*)0x7fff001fed2a = t422;
    *(uint8_t*)0x7fff001fed29 = t423;
    *(uint64_t*)0x7fff001fed28 = v3530;

    // 0x18090f3f3: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint16_t*)0x7fff001fed1c = 0x0;

    // 0x18090f40a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x786fd57889548b76;

    // 0x18090f410: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3594;

    // 0x18090f443: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x68;

    // 0x18090f4be: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3681;

    // 0x18090f545: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5e3d50ae239a51e9;

    // 0x18090f559: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3997;

    // 0x18090f5b9: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v4120;

    // 0x18090f644: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4283;

    // 0x18090f68a: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4359;

    // 0x18090f6d7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb7610683adf7aaf;

    // 0x18090f6ea: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4466;

    // 0x18090f71d: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v4535;

    // 0x18090f7f8: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3991;

    // 0x18090f82d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090f85f: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4916;

    // 0x18090f8b3: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5031;

    // 0x18090f8c1: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v4347;

    // 0x18090f8cc: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4952;

    // 0x18090f8e4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5098;

    // 0x18090f96a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5257;

    // 0x18090f981: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xff77e4549727425f;

    // 0x18090f9c8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x897b1a8ef3239493;

    // 0x18090fa15: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcfa8994cac49d068;

    // 0x18090fa27: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5483;

    // 0x18090fa5a: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5554;

    // 0x18090fabb: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5686;

    // 0x18090fb80: and r9d, r12d
    *(bytes<0>*)<sym> = t424;

    // 0x18090fb83: cmp rcx, r13
    *(bytes<0>*)<sym> = t425;

    // 0x18090fb86: adc r8d, r14d
    *(bytes<0>*)<sym> = t426;

    // 0x18090fb8c: cmp rcx, rax
    *(bytes<0>*)<sym> = t427;

    // 0x18090fb8f: sbb r8d, r9d
    *(bytes<0>*)<sym> = t428;

    // 0x18090fbe0: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6071;

    // 0x18090fc45: cmp rax, r15
    *(bytes<0>*)<sym> = 0x400;

    // 0x18090fccb: and r12d, 0x49ef0
    *(bytes<0>*)<sym> = t429;

    // 0x18090fcd5: cmp r11, r15
    *(bytes<0>*)<sym> = t430;

    // 0x18090fcdc: or r13d, r12d
    *(bytes<0>*)<sym> = t431;

    // 0x18090fcdf: cmp r15, rsi
    *(bytes<0>*)<sym> = t432;

    // 0x18090fcf8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6405;

    // 0x18090fd03: mov qword ptr [rax], rsi
    *(uint64_t*)0x7fff001fee40 = v6405;

    // 0x18090fd06: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t433;
    *(uint8_t*)0x7fff001fee7e = t434;
    *(uint8_t*)0x7fff001fee7d = t435;
    *(uint8_t*)0x7fff001fee7c = t436;
    *(uint8_t*)0x7fff001fee7b = t437;
    *(uint8_t*)0x7fff001fee7a = t438;
    *(uint8_t*)0x7fff001fee79 = t439;
    *(uint64_t*)0x7fff001fee78 = v6100;

    // 0x18090fd0a: adc r14d, 0
    *(bytes<0>*)<sym> = t440;

    // 0x18090fd0e: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t441;
    *(uint8_t*)0x7fff001feebe = t442;
    *(uint8_t*)0x7fff001feebd = t443;
    *(uint8_t*)0x7fff001feebc = t444;
    *(uint8_t*)0x7fff001feebb = t445;
    *(uint8_t*)0x7fff001feeba = t446;
    *(uint8_t*)0x7fff001feeb9 = t447;
    *(uint64_t*)0x7fff001feeb8 = v6297;

    // 0x18090fd12: sub r14d, r13d
    *(bytes<0>*)<sym> = t448;

    // 0x18090fd15: add r14d, 0x24f78
    *(bytes<0>*)<sym> = t449;

    // 0x18090fd65: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t450;
    *(uint8_t*)0x7fff001feec6 = t451;
    *(uint8_t*)0x7fff001feec5 = t452;
    *(uint8_t*)0x7fff001feec4 = t453;
    *(uint8_t*)0x7fff001feec3 = t454;
    *(uint8_t*)0x7fff001feec2 = t455;
    *(uint8_t*)0x7fff001feec1 = t456;
    *(uint64_t*)0x7fff001feec0 = v6592;

    // 0x18090fdc6: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t457;
    *(uint8_t*)0x7fff001fef36 = t458;
    *(uint8_t*)0x7fff001fef35 = t459;
    *(uint8_t*)0x7fff001fef34 = t460;
    *(uint8_t*)0x7fff001fef33 = t461;
    *(uint8_t*)0x7fff001fef32 = t462;
    *(uint8_t*)0x7fff001fef31 = t463;
    *(uint64_t*)0x7fff001fef30 = v6692;

    // 0x18090fef7: mov qword ptr [r9 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7045;

    // 0x18090ffb6: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7272;

    // 0x18090f153: push rbp
    *(uint8_t*)0x7fff001fee37 = t464;
    *(uint8_t*)0x7fff001fee36 = t465;
    *(uint8_t*)0x7fff001fee35 = t466;
    *(uint8_t*)0x7fff001fee34 = t467;
    *(uint8_t*)0x7fff001fee33 = t468;
    *(uint8_t*)0x7fff001fee32 = t469;
    *(uint8_t*)0x7fff001fee31 = t470;
    *(uint64_t*)0x7fff001fee30 = v7455;

    // 0x18090f219: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7562;

    // 0x18090f28d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090f29a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7807;

    // 0x18090f2ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x65ae0a1b08d7913b;

    // 0x18090f2b2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18090f2c2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x65ae0a1b08d7913c;

    // 0x18090f2cc: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7864;

    // 0x18090f2e2: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v7903;

    // 0x18090f30f: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xfc;
    *(uint8_t*)0x7fff001fed7e = 0x93;
    *(uint8_t*)0x7fff001fed7d = 0xf0;
    *(uint8_t*)0x7fff001fed7c = 0x70;
    *(uint8_t*)0x7fff001fed7b = 0xef;
    *(uint8_t*)0x7fff001fed7a = 0xf6;
    *(uint8_t*)0x7fff001fed79 = 0x21;
    *(uint64_t*)0x7fff001fed78 = v7963;

    // 0x18090f31f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xfe;
    *(uint8_t*)0x7fff001fed23 = 0x80;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x49;
    *(uint64_t*)0x7fff001fed20 = v7983;

    // 0x18090f329: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x3;
    *(uint8_t*)0x7fff001fed86 = 0x6c;
    *(uint8_t*)0x7fff001fed85 = 0xf;
    *(uint8_t*)0x7fff001fed84 = 0x8d;
    *(uint8_t*)0x7fff001fed83 = 0x90;
    *(uint8_t*)0x7fff001fed82 = 0xa;
    *(uint8_t*)0x7fff001fed81 = 0x27;
    *(uint64_t*)0x7fff001fed80 = v8004;

    // 0x18090f338: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t471;
    *(uint8_t*)0x7fff001fed8e = t472;
    *(uint8_t*)0x7fff001fed8d = t473;
    *(uint8_t*)0x7fff001fed8c = t474;
    *(uint8_t*)0x7fff001fed8b = t475;
    *(uint8_t*)0x7fff001fed8a = t476;
    *(uint8_t*)0x7fff001fed89 = t477;
    *(uint64_t*)0x7fff001fed88 = v8025;

    // 0x18090f34c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xcd;
    *(uint8_t*)0x7fff001fed4e = 0x83;
    *(uint8_t*)0x7fff001fed4d = 0x29;
    *(uint8_t*)0x7fff001fed4c = 0x78;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xa9;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v8046;

    // 0x18090f356: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x32;
    *(uint8_t*)0x7fff001fed5e = 0x7c;
    *(uint8_t*)0x7fff001fed5d = 0xd6;
    *(uint8_t*)0x7fff001fed5c = 0x85;
    *(uint8_t*)0x7fff001fed5b = 0x80;
    *(uint8_t*)0x7fff001fed5a = 0x57;
    *(uint8_t*)0x7fff001fed59 = 0x42;
    *(uint64_t*)0x7fff001fed58 = v8064;

    // 0x18090f365: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t478;
    *(uint8_t*)0x7fff001fed66 = t479;
    *(uint8_t*)0x7fff001fed65 = t480;
    *(uint8_t*)0x7fff001fed64 = t481;
    *(uint8_t*)0x7fff001fed63 = t482;
    *(uint8_t*)0x7fff001fed62 = t483;
    *(uint8_t*)0x7fff001fed61 = t484;
    *(uint64_t*)0x7fff001fed60 = v8085;

    // 0x18090f374: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v8104;

    // 0x18090f382: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8119;

    // 0x18090f39f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x400;

    // 0x18090f3ac: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x2f;
    *(uint8_t*)0x7fff001fedae = 0x8d;
    *(uint8_t*)0x7fff001fedad = 0xb4;
    *(uint8_t*)0x7fff001fedac = 0xc;
    *(uint8_t*)0x7fff001fedab = 0xfb;
    *(uint8_t*)0x7fff001fedaa = 0xd6;
    *(uint8_t*)0x7fff001feda9 = 0x4f;
    *(uint64_t*)0x7fff001feda8 = v8168;

    // 0x18090f3b8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t485;
    *(uint8_t*)0x7fff001fee0e = t486;
    *(uint8_t*)0x7fff001fee0d = t487;
    *(uint8_t*)0x7fff001fee0c = t488;
    *(uint8_t*)0x7fff001fee0b = t489;
    *(uint8_t*)0x7fff001fee0a = t490;
    *(uint8_t*)0x7fff001fee09 = t491;
    *(uint64_t*)0x7fff001fee08 = v8181;

    // 0x18090f3c4: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t492;
    *(uint8_t*)0x7fff001fed3e = t493;
    *(uint8_t*)0x7fff001fed3d = t494;
    *(uint8_t*)0x7fff001fed3c = t495;
    *(uint8_t*)0x7fff001fed3b = t496;
    *(uint8_t*)0x7fff001fed3a = t497;
    *(uint8_t*)0x7fff001fed39 = t498;
    *(uint64_t*)0x7fff001fed38 = v8194;

    // 0x18090f3d3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7445;

    // 0x18090f3da: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t499;
    *(uint8_t*)0x7fff001fed2e = t500;
    *(uint8_t*)0x7fff001fed2d = t501;
    *(uint8_t*)0x7fff001fed2c = t502;
    *(uint8_t*)0x7fff001fed2b = t503;
    *(uint8_t*)0x7fff001fed2a = t504;
    *(uint8_t*)0x7fff001fed29 = t505;
    *(uint64_t*)0x7fff001fed28 = v8207;

    // 0x18090f3f3: mov word ptr [rdx + rax], cx
    *(uint16_t*)0x7fff001feddc = 0x2e1e;

    // 0x18090f40a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf9a9a6c783db9564;

    // 0x18090f410: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8271;

    // 0x18090f443: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x68;

    // 0x18090f4be: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x51;
    *(uint8_t*)0x7fff001fedc6 = 0xf2;
    *(uint8_t*)0x7fff001fedc5 = 0x43;
    *(uint8_t*)0x7fff001fedc4 = 0x94;
    *(uint8_t*)0x7fff001fedc3 = 0x9;
    *(uint8_t*)0x7fff001fedc2 = 0xa6;
    *(uint8_t*)0x7fff001fedc1 = 0x1d;
    *(uint64_t*)0x7fff001fedc0 = v8358;

    // 0x18090f545: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x35030f40250e480;

    // 0x18090f548: mov edx, dword ptr [r8 + rsi]
    *(bytes<0>*)<sym> = t506;

    // 0x18090f559: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8675;

    // 0x18090f5b9: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x81;
    *(uint8_t*)0x7fff001fed36 = 0xbc;
    *(uint8_t*)0x7fff001fed35 = 0x59;
    *(uint8_t*)0x7fff001fed34 = 0xdf;
    *(uint8_t*)0x7fff001fed33 = 0x26;
    *(uint8_t*)0x7fff001fed32 = 0x39;
    *(uint8_t*)0x7fff001fed31 = 0x9e;
    *(uint64_t*)0x7fff001fed30 = v8798;

    // 0x18090f644: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v8961;

    // 0x18090f657: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x6073063a;

    // 0x18090f68a: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9037;

    // 0x18090f6d7: cmp r14, rcx
    *(bytes<0>*)<sym> = t507;

    // 0x18090f6e4: movzx ecx, bl
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x18090f6e7: and r10d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x18090f6ea: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t511;
    *(uint8_t*)0x7fff001fedee = t512;
    *(uint8_t*)0x7fff001feded = t513;
    *(uint8_t*)0x7fff001fedec = t514;
    *(uint8_t*)0x7fff001fedeb = t515;
    *(uint8_t*)0x7fff001fedea = t516;
    *(uint8_t*)0x7fff001fede9 = t517;
    *(uint64_t*)0x7fff001fede8 = v9147;

    // 0x18090f71d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t518;
    *(uint8_t*)0x7fff001fed46 = t519;
    *(uint8_t*)0x7fff001fed45 = t520;
    *(uint8_t*)0x7fff001fed44 = t521;
    *(uint8_t*)0x7fff001fed43 = t522;
    *(uint8_t*)0x7fff001fed42 = t523;
    *(uint8_t*)0x7fff001fed41 = t524;
    *(uint64_t*)0x7fff001fed40 = v9216;

    // 0x18090f7f8: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t525;
    *(uint8_t*)0x7fff001feda6 = t526;
    *(uint8_t*)0x7fff001feda5 = t527;
    *(uint8_t*)0x7fff001feda4 = t528;
    *(uint8_t*)0x7fff001feda3 = v1911;
    *(uint8_t*)0x7fff001feda2 = v1909;
    *(uint8_t*)0x7fff001feda1 = v1907;
    *(uint64_t*)0x7fff001feda0 = v8669;

    // 0x18090f82d: cmp r11, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x18090f859: movzx ecx, bl
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x18090f85c: and r8d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x18090f85f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t533;
    *(uint8_t*)0x7fff001fedd6 = t534;
    *(uint8_t*)0x7fff001fedd5 = t535;
    *(uint8_t*)0x7fff001fedd4 = t536;
    *(uint8_t*)0x7fff001fedd3 = t537;
    *(uint8_t*)0x7fff001fedd2 = t538;
    *(uint8_t*)0x7fff001fedd1 = t539;
    *(uint64_t*)0x7fff001fedd0 = v9600;

    // 0x18090f8b3: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x48;
    *(uint8_t*)0x7fff001fed96 = 0xd5;
    *(uint8_t*)0x7fff001fed95 = 0x2a;
    *(uint8_t*)0x7fff001fed94 = 0x78;
    *(uint8_t*)0x7fff001fed93 = 0x83;
    *(uint8_t*)0x7fff001fed92 = 0xd7;
    *(uint8_t*)0x7fff001fed91 = 0xc9;
    *(uint64_t*)0x7fff001fed90 = v9715;

    // 0x18090f8c1: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xce;
    *(uint8_t*)0x7fff001fedce = 0x60;
    *(uint8_t*)0x7fff001fedcd = 0x7c;
    *(uint8_t*)0x7fff001fedcc = 0x42;
    *(uint8_t*)0x7fff001fedcb = 0x2c;
    *(uint8_t*)0x7fff001fedca = 0x1c;
    *(uint8_t*)0x7fff001fedc9 = 0x65;
    *(uint64_t*)0x7fff001fedc8 = v9025;

    // 0x18090f8cc: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t540;
    *(uint8_t*)0x7fff001fedfe = t541;
    *(uint8_t*)0x7fff001fedfd = t542;
    *(uint8_t*)0x7fff001fedfc = t543;
    *(uint8_t*)0x7fff001fedfb = t544;
    *(uint8_t*)0x7fff001fedfa = t545;
    *(uint8_t*)0x7fff001fedf9 = t546;
    *(uint64_t*)0x7fff001fedf8 = v9636;

    // 0x18090f8e4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9782;

    // 0x18090f96a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9941;

    // 0x18090f981: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb55837d90fb6e623;

    // 0x18090f9c8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc602015c5c8e554e;

    // 0x18090f9fd: mov dword ptr [r9 + rcx], r13d
    *(uint8_t*)0x7fff001feddf = 0x60;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0x6;
    *(uint8_t*)0x7fff001feddc = 0x3a;
    *(uint32_t*)0x7fff001feddc = 0x6073063a;

    // 0x18090fa15: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe870d7c3243f9909;

    // 0x18090fa27: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10167;

    // 0x18090fa5a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xe8;
    *(uint8_t*)0x7fff001fedf6 = 0x19;
    *(uint8_t*)0x7fff001fedf5 = 0xb7;
    *(uint8_t*)0x7fff001fedf4 = 0x76;
    *(uint8_t*)0x7fff001fedf3 = 0x70;
    *(uint8_t*)0x7fff001fedf2 = 0xb;
    *(uint8_t*)0x7fff001fedf1 = 0x5f;
    *(uint64_t*)0x7fff001fedf0 = v10238;

    // 0x18090fabb: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t547;
    *(uint8_t*)0x7fff001fedfe = t548;
    *(uint8_t*)0x7fff001fedfd = t549;
    *(uint8_t*)0x7fff001fedfc = t550;
    *(uint8_t*)0x7fff001fedfb = t551;
    *(uint8_t*)0x7fff001fedfa = t552;
    *(uint8_t*)0x7fff001fedf9 = t553;
    *(uint64_t*)0x7fff001fedf8 = v10370;

    // 0x18090fb80: and r9d, r12d
    *(bytes<0>*)<sym> = t554;

    // 0x18090fb83: cmp rcx, r13
    *(bytes<0>*)<sym> = t555;

    // 0x18090fb86: adc r8d, r14d
    *(bytes<0>*)<sym> = t556;

    // 0x18090fb8c: cmp rcx, rax
    *(bytes<0>*)<sym> = t557;

    // 0x18090fb8f: sbb r8d, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x18090fbe0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10755;

    // 0x18090fc45: cmp rax, r15
    *(bytes<0>*)<sym> = t559;

    // 0x18090fc48: adc r9d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t560;

    // 0x18090fccb: and r12d, 0x49ef0
    *(bytes<0>*)<sym> = t561;

    // 0x18090fcd5: cmp r11, r15
    *(bytes<0>*)<sym> = t562;

    // 0x18090fcdc: or r13d, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x18090fcdf: cmp r15, rsi
    *(bytes<0>*)<sym> = t564;

    // 0x18090fcf8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t565;
    *(uint8_t*)0x7fff001fee0e = t566;
    *(uint8_t*)0x7fff001fee0d = t567;
    *(uint8_t*)0x7fff001fee0c = t568;
    *(uint8_t*)0x7fff001fee0b = t569;
    *(uint8_t*)0x7fff001fee0a = t570;
    *(uint8_t*)0x7fff001fee09 = t571;
    *(uint64_t*)0x7fff001fee08 = v11090;

    // 0x18090fd03: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t565;
    *(uint8_t*)0x7fff001fee46 = t566;
    *(uint8_t*)0x7fff001fee45 = t567;
    *(uint8_t*)0x7fff001fee44 = t568;
    *(uint8_t*)0x7fff001fee43 = t569;
    *(uint8_t*)0x7fff001fee42 = t570;
    *(uint8_t*)0x7fff001fee41 = t571;
    *(uint64_t*)0x7fff001fee40 = v11090;

    // 0x18090fd06: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t572;
    *(uint8_t*)0x7fff001fee7e = t573;
    *(uint8_t*)0x7fff001fee7d = t574;
    *(uint8_t*)0x7fff001fee7c = t575;
    *(uint8_t*)0x7fff001fee7b = t576;
    *(uint8_t*)0x7fff001fee7a = t577;
    *(uint8_t*)0x7fff001fee79 = t578;
    *(uint64_t*)0x7fff001fee78 = v10784;

    // 0x18090fd0a: adc r14d, 0
    *(bytes<0>*)<sym> = t579;

    // 0x18090fd0e: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t580;
    *(uint8_t*)0x7fff001feebe = t581;
    *(uint8_t*)0x7fff001feebd = t582;
    *(uint8_t*)0x7fff001feebc = t583;
    *(uint8_t*)0x7fff001feebb = t584;
    *(uint8_t*)0x7fff001feeba = t585;
    *(uint8_t*)0x7fff001feeb9 = t586;
    *(uint64_t*)0x7fff001feeb8 = v10982;

    // 0x18090fd12: sub r14d, r13d
    *(bytes<0>*)<sym> = t587;

    // 0x18090fd15: add r14d, 0x24f78
    *(bytes<0>*)<sym> = t588;

    // 0x18090fd3a: movzx edx, dl
    *(bytes<0>*)<sym> = t589;
    *(bytes<0>*)<sym> = t590;

    // 0x18090fd65: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t591;
    *(uint8_t*)0x7fff001feec6 = t592;
    *(uint8_t*)0x7fff001feec5 = t593;
    *(uint8_t*)0x7fff001feec4 = t594;
    *(uint8_t*)0x7fff001feec3 = t595;
    *(uint8_t*)0x7fff001feec2 = t596;
    *(uint8_t*)0x7fff001feec1 = t597;
    *(uint64_t*)0x7fff001feec0 = v11279;

    // 0x18090fdc6: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t598;
    *(uint8_t*)0x7fff001fef36 = t599;
    *(uint8_t*)0x7fff001fef35 = t600;
    *(uint8_t*)0x7fff001fef34 = t601;
    *(uint8_t*)0x7fff001fef33 = t602;
    *(uint8_t*)0x7fff001fef32 = t603;
    *(uint8_t*)0x7fff001fef31 = t604;
    *(uint64_t*)0x7fff001fef30 = v11379;

    // 0x18090fef7: mov qword ptr [r9 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t605;
    *(uint8_t*)0x7fff001fefde = t606;
    *(uint8_t*)0x7fff001fefdd = t607;
    *(uint8_t*)0x7fff001fefdc = t608;
    *(uint8_t*)0x7fff001fefdb = t609;
    *(uint8_t*)0x7fff001fefda = t610;
    *(uint8_t*)0x7fff001fefd9 = t611;
    *(uint64_t*)0x7fff001fefd8 = v11732;

    // 0x18090ffb6: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t612;
    *(uint8_t*)0x7fff001fefe6 = t613;
    *(uint8_t*)0x7fff001fefe5 = t614;
    *(uint8_t*)0x7fff001fefe4 = t615;
    *(uint8_t*)0x7fff001fefe3 = t616;
    *(uint8_t*)0x7fff001fefe2 = t617;
    *(uint8_t*)0x7fff001fefe1 = t618;
    *(uint64_t*)0x7fff001fefe0 = v11959;

    // 0x1803d5568: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1803d556d;

    // 0x1803d5575: call 0x180043fb2
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1803d557a;

    // 0x180043fb2: push r15
    *(uint8_t*)0x7fff001feff7 = t619;
    *(uint8_t*)0x7fff001feff6 = t620;
    *(uint8_t*)0x7fff001feff5 = t621;
    *(uint8_t*)0x7fff001feff4 = t622;
    *(uint8_t*)0x7fff001feff3 = t623;
    *(uint8_t*)0x7fff001feff2 = t624;
    *(uint8_t*)0x7fff001feff1 = t625;
    *(uint64_t*)0x7fff001feff0 = v12182;

    // 0x180043fb4: push r14
    *(uint8_t*)0x7fff001fefef = t626;
    *(uint8_t*)0x7fff001fefee = t627;
    *(uint8_t*)0x7fff001fefed = t628;
    *(uint8_t*)0x7fff001fefec = t629;
    *(uint8_t*)0x7fff001fefeb = t630;
    *(uint8_t*)0x7fff001fefea = t631;
    *(uint8_t*)0x7fff001fefe9 = t632;
    *(uint64_t*)0x7fff001fefe8 = v12186;

    // 0x180043fb6: push r13
    *(uint8_t*)0x7fff001fefe7 = t633;
    *(uint8_t*)0x7fff001fefe6 = t634;
    *(uint8_t*)0x7fff001fefe5 = t635;
    *(uint8_t*)0x7fff001fefe4 = t636;
    *(uint8_t*)0x7fff001fefe3 = t637;
    *(uint8_t*)0x7fff001fefe2 = t638;
    *(uint8_t*)0x7fff001fefe1 = t639;
    *(uint64_t*)0x7fff001fefe0 = v12206;

    // 0x180043fb8: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12196;

    // 0x180043fba: push rsi
    *(uint8_t*)0x7fff001fefd7 = t640;
    *(uint8_t*)0x7fff001fefd6 = t641;
    *(uint8_t*)0x7fff001fefd5 = t642;
    *(uint8_t*)0x7fff001fefd4 = t643;
    *(uint8_t*)0x7fff001fefd3 = t644;
    *(uint8_t*)0x7fff001fefd2 = t645;
    *(uint8_t*)0x7fff001fefd1 = t646;
    *(uint64_t*)0x7fff001fefd0 = v12202;

    // 0x180043fbb: push rdi
    *(uint8_t*)0x7fff001fefcf = t647;
    *(uint8_t*)0x7fff001fefce = t648;
    *(uint8_t*)0x7fff001fefcd = t649;
    *(uint8_t*)0x7fff001fefcc = t650;
    *(uint8_t*)0x7fff001fefcb = t651;
    *(uint8_t*)0x7fff001fefca = t652;
    *(uint8_t*)0x7fff001fefc9 = t653;
    *(uint64_t*)0x7fff001fefc8 = v12160;

    // 0x180043fbc: push rbp
    *(uint8_t*)0x7fff001fefc7 = t654;
    *(uint8_t*)0x7fff001fefc6 = t655;
    *(uint8_t*)0x7fff001fefc5 = t656;
    *(uint8_t*)0x7fff001fefc4 = t657;
    *(uint8_t*)0x7fff001fefc3 = t658;
    *(uint8_t*)0x7fff001fefc2 = t659;
    *(uint8_t*)0x7fff001fefc1 = t660;
    *(uint64_t*)0x7fff001fefc0 = v12216;

    // 0x180043fbd: push rbx
    *(uint8_t*)0x7fff001fefbf = t661;
    *(uint8_t*)0x7fff001fefbe = t662;
    *(uint8_t*)0x7fff001fefbd = t663;
    *(uint8_t*)0x7fff001fefbc = t664;
    *(uint8_t*)0x7fff001fefbb = t665;
    *(uint8_t*)0x7fff001fefba = t666;
    *(uint8_t*)0x7fff001fefb9 = t667;
    *(uint64_t*)0x7fff001fefb8 = v12194;

    // 0x180043fc5: mov ebp, edx
    *(bytes<0>*)<sym> = t668;

    // 0x180044033: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x4;
    *(uint8_t*)0x7fff001fef89 = 0x40;
    *(uint64_t*)0x7fff001fef88 = 0x180044036;

    // 0x76578f2b551586ac: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t669;
    *(uint8_t*)0x726eab5364146263 = t669;

    // 0x76578f2b551586ae: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t670;
    *(uint8_t*)0x726eab5364146263 = t670;

    // 0x76578f2b551586b0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t671;
    *(uint8_t*)0x726eab5364146263 = t671;

    // 0x76578f2b551586b2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t672;
    *(uint8_t*)0x726eab5364146263 = t672;

    // 0x76578f2b551586b4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t673;
    *(uint8_t*)0x726eab5364146263 = t673;

    // 0x76578f2b551586b6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t674;
    *(uint8_t*)0x726eab5364146263 = t674;

    // 0x76578f2b551586b8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t675;
    *(uint8_t*)0x726eab5364146263 = t675;

    // 0x76578f2b551586ba: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t676;
    *(uint8_t*)0x726eab5364146263 = t676;

    // 0x76578f2b551586bc: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t677;
    *(uint8_t*)0x726eab5364146263 = t677;

    // 0x76578f2b551586be: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t678;
    *(uint8_t*)0x726eab5364146263 = t678;

    // 0x76578f2b551586c0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t679;
    *(uint8_t*)0x726eab5364146263 = t679;

    // 0x76578f2b551586c2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t680;
    *(uint8_t*)0x726eab5364146263 = t680;

    // 0x76578f2b551586c4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t681;
    *(uint8_t*)0x726eab5364146263 = t681;

    // 0x76578f2b551586c6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t682;
    *(uint8_t*)0x726eab5364146263 = t682;

    // 0x76578f2b551586c8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t683;
    *(uint8_t*)0x726eab5364146263 = t683;

    // 0x76578f2b551586ca: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t684;
    *(uint8_t*)0x726eab5364146263 = t684;

    // 0x76578f2b551586cc: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t685;
    *(uint8_t*)0x726eab5364146263 = t685;

    // 0x76578f2b551586ce: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t686;
    *(uint8_t*)0x726eab5364146263 = t686;

    // 0x76578f2b551586d0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t687;
    *(uint8_t*)0x726eab5364146263 = t687;

    // 0x76578f2b551586d2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t688;
    *(uint8_t*)0x726eab5364146263 = t688;

    // 0x76578f2b551586d4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t689;
    *(uint8_t*)0x726eab5364146263 = t689;

    // 0x76578f2b551586d6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t690;
    *(uint8_t*)0x726eab5364146263 = t690;

    // 0x76578f2b551586d8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t691;
    *(uint8_t*)0x726eab5364146263 = t691;

    // 0x76578f2b551586da: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t692;
    *(uint8_t*)0x726eab5364146263 = t692;

    // 0x76578f2b551586dc: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t693;
    *(uint8_t*)0x726eab5364146263 = t693;

    // 0x76578f2b551586de: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t694;
    *(uint8_t*)0x726eab5364146263 = t694;

    // 0x76578f2b551586e0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t695;
    *(uint8_t*)0x726eab5364146263 = t695;

    // 0x76578f2b551586e2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t696;
    *(uint8_t*)0x726eab5364146263 = t696;

    // 0x76578f2b551586e4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t697;
    *(uint8_t*)0x726eab5364146263 = t697;

    // 0x76578f2b551586e6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t698;
    *(uint8_t*)0x726eab5364146263 = t698;

    // 0x76578f2b551586e8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t699;
    *(uint8_t*)0x726eab5364146263 = t699;

    // 0x76578f2b551586ea: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t700;
    *(uint8_t*)0x726eab5364146263 = t700;

    // 0x76578f2b551586ec: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t701;
    *(uint8_t*)0x726eab5364146263 = t701;

    // 0x76578f2b551586ee: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t702;
    *(uint8_t*)0x726eab5364146263 = t702;

    // 0x76578f2b551586f0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t703;
    *(uint8_t*)0x726eab5364146263 = t703;

    // 0x76578f2b551586f2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t704;
    *(uint8_t*)0x726eab5364146263 = t704;

    // 0x76578f2b551586f4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t705;
    *(uint8_t*)0x726eab5364146263 = t705;

    // 0x76578f2b551586f6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t706;
    *(uint8_t*)0x726eab5364146263 = t706;

    // 0x76578f2b551586f8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t707;
    *(uint8_t*)0x726eab5364146263 = t707;

    // 0x76578f2b551586fa: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t708;
    *(uint8_t*)0x726eab5364146263 = t708;

    // 0x76578f2b551586fc: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t709;
    *(uint8_t*)0x726eab5364146263 = t709;
```
