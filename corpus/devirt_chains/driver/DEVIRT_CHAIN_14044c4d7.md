# Devirtualized pseudocode — chain driver_14044c4d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044c4d7` |
| seed | `0x53527068392ad215` |
| insns_emulated | `2108` |
| expected_insns | `1268` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1938 |
| raw mem_writes | 1671 |
| stmts after lifting | 3609 |
| constant-only writes before fold | 2168 |
| constant-only writes after fold  | 2168 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 1589 |
| CSE duplicate RHS avoided | 10 |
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
   r13 = 0x6e0ef6515c7010d0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2840 - v2794)
    t2 = (v2842 - v2800)
    t3 = (v2869 + v2861)
    t4 = (v2800 + v2794)
    t5 = (v3249 - v2794)
    t6 = (v3261 + v3251)
    t7 = (v3261 + v2842)
    t8 = (v3392 - v3388)
    t9 = (v3388 + v3242)
   t10 = (v3461 - v3433)
   t11 = (v3479 + v3471)
   t12 = (v3433 + v2794)
   t13 = (v3532 - v3443)
   t14 = (v3542 + v3534)
   t15 = (v3860 - v3862)
   t16 = (v3864 + v3443)
   t17 = (v3880 + v3872)
   t18 = (v3882 + v3890)
   t19 = (v4154 - v4147)
   t20 = (v4164 + v4156)
   t21 = (v4178 - v3938)
   t22 = (v4147 + v4191)
   t23 = (v4199 - v4112)
   t24 = (v4207 + v4174)
   t25 = (v4215 - v4223)
   t26 = (v4257 + v4249)
   t27 = (v4331 - v4333)
   t28 = (v4525 + v4191)
   t29 = (v4532 - v4542)
   t30 = (v4557 + v4549)
   t31 = (v4599 + v4335)
   t32 = (v4614 + v4606)
   t33 = (v4637 - v4624)
   t34 = (v4653 + v4645)
   t35 = (v4677 + v4335)
   t36 = (v4692 + v4684)
   t37 = (v5287 - v4667)
   t38 = (v4667 + v2782)
   t39 = (v5299 + 0xffffffffffffffa8)
   t40 = (v5327 + v4335)
   t41 = (v5342 + v5334)
   t42 = (v5361 - v5371)
   t43 = (v5383 + v5375)
   t44 = (v5407 + v4335)
   t45 = (v5422 + v5414)
   t46 = (v5432 - v5397)
   t47 = (v5397 + v2782)
   t48 = (v5539 + 0xffffffffffffffa8)
   t49 = (v5575 - v5568)
   t50 = (v5585 + v5577)
   t51 = concat(extract<63:8>(v5577), 0x1)
   t52 = (v5568 + v3858)
   t53 = (v5610 + v5606)
   t54 = -(v7621)
   t55 = (v7602 - v7621)
   t56 = (v7742 - v7735)
   t57 = (v7752 + v7744)
   t58 = (v7770 + v3858)
   t59 = (v7777 - v7735)
   t60 = (v7785 - v7764)
   t61 = (v7801 + v7793)
   t62 = (v7754 - v7764)
   t63 = (v7764 + v7735)
   t64 = (v7856 + v7848)
   t65 = concat(extract<63:8>(v7848), 0x1)
   t66 = concat(extract<63:8>(v7725), 0x1)
   t67 = (v8093 - v8080)
   t68 = (v8109 + v8101)
   t69 = (v8325 - v8321)
   t70 = (v8341 + v8333)
   t71 = (v8614 + v8633)
   t72 = (v8635 & v8624)
   t73 = (v8633 >> 0x23)
   t74 = zext<?>(v8690)
   t75 = (v8691 << 0x23)
   t76 = (v8699 + v8637)
   t77 = (v8706 + v8660)
   t78 = (v8722 + v8714)
   t79 = (v9532 + v9520)
   t80 = (v9520 + v2053)
   t81 = (v10911 ^ v10909)
   t82 = (v10915 * v10909)
   t83 = (v10926 >> 0x3c)
   t84 = (v10935 >> 0x20)
   t85 = (v10937 >> (zext<64>(extract<7:0>(v10928)) & 0x3f))
   t86 = (v10953 ^ v10951)
   t87 = (v10957 * v10951)
   t88 = (v10968 >> 0x3c)
   t89 = (v10977 >> 0x20)
   t90 = (v10979 >> (zext<64>(extract<7:0>(v10970)) & 0x3f))
   t91 = (v10944 ^ v10922)
   t92 = (v10993 * v10909)
   t93 = (v10986 ^ v10964)
   t94 = (v11004 * v10951)
   t95 = (v11011 ^ v11000)
   t96 = (v11022 ^ v11015)
   t97 = (v11033 ^ v11031)
   t98 = (v11035 * v11031)
   t99 = (v11046 >> 0x3c)
  t100 = (v11055 >> 0x20)
  t101 = (v11057 >> (zext<64>(extract<7:0>(v11048)) & 0x3f))
  t102 = (v11064 ^ v11042)
  t103 = (v11071 * v11031)
  t104 = (v11078 ^ v11000)
  t105 = (v11089 ^ v11082)
  t106 = (v11091 | v11024)
  t107 = concat(extract<63:8>(v11024), ((v11141 == 1) ? 0x1 : 0x0))
  t108 = (v11158 ^ v11145)
  t109 = (v11160 * v11145)
  t110 = (v11171 >> 0x3c)
  t111 = (v11180 >> 0x20)
  t112 = (v11182 >> (zext<64>(extract<7:0>(v11173)) & 0x3f))
  t113 = concat(extract<63:8>(v11024), (((v11141 == 1) ? 0x1 : 0x0) & 0x1))
  t114 = (v11189 ^ v11167)
  t115 = (v11203 * v11145)
  t116 = (v11210 ^ v11000)
  t117 = concat(0x0, ((v11229 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v11236)
  t119 = zext<?>(v11239)
  t120 = (v11262 ^ v11260)
  t121 = (v11264 * v11260)
  t122 = (v11275 >> 0x3c)
  t123 = (v11284 >> 0x20)
  t124 = (v11286 >> (zext<64>(extract<7:0>(v11277)) & 0x3f))
  t125 = (v11293 ^ v11271)
  t126 = (v11300 * v11260)
  t127 = (v11307 ^ v11000)
  t128 = (v11311 - v10905)
  t129 = (v11318 - v11134)
  t130 = (v11360 + v11339)
  t131 = (v11374 ^ v11372)
  t132 = (v11376 * v11372)
  t133 = (v11387 >> 0x3c)
  t134 = (v11396 >> 0x20)
  t135 = (v11398 >> (zext<64>(extract<7:0>(v11389)) & 0x3f))
  t136 = (v11405 ^ v11383)
  t137 = (v11421 ^ v11419)
  t138 = (v11423 * v11419)
  t139 = (v11434 >> 0x3c)
  t140 = (v11443 >> 0x20)
  t141 = (v11445 >> (zext<64>(extract<7:0>(v11436)) & 0x3f))
  t142 = (v11412 * v11372)
  t143 = (v11452 ^ v11430)
  t144 = (v11463 * v11419)
  t145 = (v11470 ^ v11459)
  t146 = (v11483 ^ v11481)
  t147 = (v11485 * v11481)
  t148 = (v11496 >> 0x3c)
  t149 = (v11505 >> 0x20)
  t150 = (v11507 >> (zext<64>(extract<7:0>(v11498)) & 0x3f))
  t151 = (v11521 ^ v11474)
  t152 = (v11514 ^ v11492)
  t153 = (v11530 * v11481)
  t154 = (v11537 ^ v11459)
  t155 = (v11548 ^ v11541)
  t156 = (v11550 | v11523)
  t157 = (v11566 ^ v11564)
  t158 = (v11568 * v11564)
  t159 = (v11579 >> 0x3c)
  t160 = (v11588 >> 0x20)
  t161 = (v11590 >> (zext<64>(extract<7:0>(v11581)) & 0x3f))
  t162 = (v11597 ^ v11575)
  t163 = (v11604 * v11564)
  t164 = (v11611 ^ v11459)
  t165 = (v11622 ^ v11615)
  t166 = (v11362 * v11247)
  t167 = (v11347 + v11631)
  t168 = (v11677 + v11326)
  t169 = (v11687 - v11679)
  t170 = (v11624 | v11557)
  t171 = concat(0x0, ((v11726 == 1) ? 0x1 : 0x0))
  t172 = (v11370 ^ v11842)
  t173 = (v11844 * v11842)
  t174 = (v11855 >> 0x3c)
  t175 = (v11864 >> 0x20)
  t176 = (v11866 >> (zext<64>(extract<7:0>(v11857)) & 0x3f))
  t177 = (v11873 ^ v11851)
  t178 = (v11904 * v11842)
  t179 = (v11911 ^ v11459)
  t180 = (v11922 - v10905)
  t181 = (v11924 - v11134)
  t182 = (v11932 - v11631)
  t183 = (v11956 + v11948)
  t184 = (v11679 + v11739)
  t185 = (v11982 + v11974)
  t186 = (v11752 - v12039)
  t187 = -(v12039)
  t188 = (v12123 + v12131)
  t189 = (v12115 - v12131)
  t190 = (v12143 * v12164)
  t191 = (v12171 + v12135)
  t192 = (v12245 * v12238)
  t193 = (v12247 + v12223)
  t194 = (v12375 * v12238)
  t195 = (v12424 | v12162)
  t196 = (v12442 * v12431)
  t197 = (v12450 + v12440)
  t198 = (v12473 * v12238)
  t199 = (v12475 + v12223)
  t200 = (v12507 - v12500)
  t201 = (v12517 + v12509)
  t202 = (v12519 * v12238)
  t203 = (v12529 + v12537)
  t204 = (v12560 * v12562)
  t205 = (v12593 * v12595)
  t206 = (v12628 * v12238)
  t207 = (v12709 + v12701)
  t208 = (v12903 * v12162)
  t209 = (v12893 - v12911)
  t210 = (v12923 + v12915)
  t211 = (v12945 + v12937)
  t212 = (v12983 + v12911)
  t213 = (v13015 + v13007)
  t214 = (v13017 + v12007)
  t215 = (v13199 * v13197)
  t216 = (v13205 >> 0x20)
  t217 = (v13214 >> 0x3c)
  t218 = (v13207 >> (zext<64>(extract<7:0>(v13216)) & 0x3f))
  t219 = (v13223 ^ v13201)
  t220 = (v13232 * v13197)
  t221 = (v13239 ^ v13193)
  t222 = (v13195 << 0x30)
  t223 = (v13250 | v13089)
  t224 = (v13264 * v13243)
  t225 = -(v13266)
  t226 = (v13282 * v13243)
  t227 = (v13288 ^ v13193)
  t228 = (v13290 ^ v13284)
  t229 = (v13304 * v13243)
  t230 = (v13310 - v13306)
  t231 = (v13376 * v13374)
  t232 = (v13382 >> 0x20)
  t233 = (v13391 >> 0x3c)
  t234 = (v13384 >> (zext<64>(extract<7:0>(v13393)) & 0x3f))
  t235 = (v13400 ^ v13378)
  t236 = (v13407 * v13374)
  t237 = (v13414 ^ v13372)
  t238 = (v13425 * v13418)
  t239 = (v13431 ^ v13427)
  t240 = (v13440 * v13418)
  t241 = (v13446 ^ v13442)
  t242 = (v13455 * v13418)
  t243 = (v13461 ^ v13457)
  t244 = (v13480 * v13370)
  t245 = extract<127:64>((zext<?>(v13480) * zext<?>(v13370)))
  t246 = extract<63:0>(bvudiv(concat(v13483, v13482), 0x0))
  t247 = extract<63:0>(bvurem(concat(v13483, v13482), 0x0))
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2050)
  t256 = extract<55:48>(v2050)
  t257 = extract<47:40>(v2050)
  t258 = extract<39:32>(v2050)
  t259 = extract<31:24>(v2050)
  t260 = extract<23:16>(v2050)
  t261 = extract<15:8>(v2050)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2403)
  t312 = extract<55:48>(v2403)
  t313 = extract<47:40>(v2403)
  t314 = extract<39:32>(v2403)
  t315 = extract<31:24>(v2403)
  t316 = extract<23:16>(v2403)
  t317 = extract<15:8>(v2403)
  t318 = extract<63:56>(v2059)
  t319 = extract<55:48>(v2059)
  t320 = extract<47:40>(v2059)
  t321 = extract<39:32>(v2059)
  t322 = extract<31:24>(v2059)
  t323 = extract<23:16>(v2059)
  t324 = extract<15:8>(v2059)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v2842)
  t333 = extract<55:48>(v2842)
  t334 = extract<47:40>(v2842)
  t335 = extract<39:32>(v2842)
  t336 = extract<31:24>(v2842)
  t337 = extract<23:16>(v2842)
  t338 = extract<15:8>(v2842)
  t339 = extract<63:56>(v2974)
  t340 = extract<55:48>(v2974)
  t341 = extract<47:40>(v2974)
  t342 = extract<39:32>(v2974)
  t343 = extract<31:24>(v2974)
  t344 = extract<23:16>(v2974)
  t345 = extract<15:8>(v2974)
  t346 = extract<63:56>(v2987)
  t347 = extract<55:48>(v2987)
  t348 = extract<47:40>(v2987)
  t349 = extract<39:32>(v2987)
  t350 = extract<31:24>(v2987)
  t351 = extract<23:16>(v2987)
  t352 = extract<15:8>(v2987)
  t353 = extract<63:56>(v3000)
  t354 = extract<55:48>(v3000)
  t355 = extract<47:40>(v3000)
  t356 = extract<39:32>(v3000)
  t357 = extract<31:24>(v3000)
  t358 = extract<23:16>(v3000)
  t359 = extract<15:8>(v3000)
  t360 = extract<63:56>(v3039)
  t361 = extract<55:48>(v3039)
  t362 = extract<47:40>(v3039)
  t363 = extract<39:32>(v3039)
  t364 = extract<31:24>(v3039)
  t365 = extract<23:16>(v3039)
  t366 = extract<15:8>(v3039)
  t367 = extract<63:56>(v3052)
  t368 = extract<55:48>(v3052)
  t369 = extract<47:40>(v3052)
  t370 = extract<39:32>(v3052)
  t371 = extract<31:24>(v3052)
  t372 = extract<23:16>(v3052)
  t373 = extract<15:8>(v3052)
  t374 = extract<63:56>(v3251)
  t375 = extract<55:48>(v3251)
  t376 = extract<47:40>(v3251)
  t377 = extract<39:32>(v3251)
  t378 = extract<31:24>(v3251)
  t379 = extract<23:16>(v3251)
  t380 = extract<15:8>(v3251)
  t381 = extract<63:56>(v3858)
  t382 = extract<55:48>(v3858)
  t383 = extract<47:40>(v3858)
  t384 = extract<39:32>(v3858)
  t385 = extract<31:24>(v3858)
  t386 = extract<23:16>(v3858)
  t387 = extract<15:8>(v3858)
  t388 = extract<63:56>(v7725)
  t389 = extract<55:48>(v7725)
  t390 = extract<47:40>(v7725)
  t391 = extract<39:32>(v7725)
  t392 = extract<31:24>(v7725)
  t393 = extract<23:16>(v7725)
  t394 = extract<15:8>(v7725)
  t395 = extract<63:56>(v7877)
  t396 = extract<55:48>(v7877)
  t397 = extract<47:40>(v7877)
  t398 = extract<39:32>(v7877)
  t399 = extract<31:24>(v7877)
  t400 = extract<23:16>(v7877)
  t401 = extract<15:8>(v7877)
  t402 = extract<63:56>(v7990)
  t403 = extract<55:48>(v7990)
  t404 = extract<47:40>(v7990)
  t405 = extract<39:32>(v7990)
  t406 = extract<31:24>(v7990)
  t407 = extract<23:16>(v7990)
  t408 = extract<15:8>(v7990)
  t409 = extract<63:56>(v8161)
  t410 = extract<55:48>(v8161)
  t411 = extract<47:40>(v8161)
  t412 = extract<39:32>(v8161)
  t413 = extract<31:24>(v8161)
  t414 = extract<23:16>(v8161)
  t415 = extract<15:8>(v8161)
  t416 = extract<63:56>(v8387)
  t417 = extract<55:48>(v8387)
  t418 = extract<47:40>(v8387)
  t419 = extract<39:32>(v8387)
  t420 = extract<31:24>(v8387)
  t421 = extract<23:16>(v8387)
  t422 = extract<15:8>(v8387)
  t423 = (v8637 - v8626)
  t424 = (extract<31:0>(v8668) + zext<?>(v8684))
  t425 = extract<63:56>(v9274)
  t426 = extract<55:48>(v9274)
  t427 = extract<47:40>(v9274)
  t428 = extract<39:32>(v9274)
  t429 = extract<31:24>(v9274)
  t430 = extract<23:16>(v9274)
  t431 = extract<15:8>(v9274)
  t432 = extract<63:56>(v9534)
  t433 = extract<55:48>(v9534)
  t434 = extract<47:40>(v9534)
  t435 = extract<39:32>(v9534)
  t436 = extract<31:24>(v9534)
  t437 = extract<23:16>(v9534)
  t438 = extract<15:8>(v9534)
  t439 = extract<63:56>(v9553)
  t440 = extract<55:48>(v9553)
  t441 = extract<47:40>(v9553)
  t442 = extract<39:32>(v9553)
  t443 = extract<31:24>(v9553)
  t444 = extract<23:16>(v9553)
  t445 = extract<15:8>(v9553)
  t446 = extract<63:56>(v10955)
  t447 = extract<55:48>(v10955)
  t448 = extract<47:40>(v10955)
  t449 = extract<39:32>(v10955)
  t450 = extract<31:24>(v10955)
  t451 = extract<23:16>(v10955)
  t452 = extract<15:8>(v10955)
  t453 = (v11214 - v11221)
  t454 = (((v11141 == 1) ? 0x1 : 0x0) & 0x1)
  t455 = zext<?>(v11235)
  t456 = (extract<31:0>(v11233) & v11236)
  t457 = extract<63:56>(v11240)
  t458 = extract<55:48>(v11240)
  t459 = extract<47:40>(v11240)
  t460 = extract<39:32>(v11240)
  t461 = extract<31:24>(v11239)
  t462 = extract<23:16>(v11239)
  t463 = extract<15:8>(v11239)
  t464 = extract<63:56>(v11631)
  t465 = extract<55:48>(v11631)
  t466 = extract<47:40>(v11631)
  t467 = extract<39:32>(v11631)
  t468 = extract<31:24>(v11631)
  t469 = extract<23:16>(v11631)
  t470 = extract<15:8>(v11631)
  t471 = extract<63:56>(v11754)
  t472 = extract<55:48>(v11754)
  t473 = extract<47:40>(v11754)
  t474 = extract<39:32>(v11754)
  t475 = extract<31:24>(v11754)
  t476 = extract<23:16>(v11754)
  t477 = extract<15:8>(v11754)
  t478 = extract<63:56>(v11767)
  t479 = extract<55:48>(v11767)
  t480 = extract<47:40>(v11767)
  t481 = extract<39:32>(v11767)
  t482 = extract<31:24>(v11767)
  t483 = extract<23:16>(v11767)
  t484 = extract<15:8>(v11767)
  t485 = extract<63:56>(v11780)
  t486 = extract<55:48>(v11780)
  t487 = extract<47:40>(v11780)
  t488 = extract<39:32>(v11780)
  t489 = extract<31:24>(v11780)
  t490 = extract<23:16>(v11780)
  t491 = extract<15:8>(v11780)
  t492 = extract<63:56>(v11793)
  t493 = extract<55:48>(v11793)
  t494 = extract<47:40>(v11793)
  t495 = extract<39:32>(v11793)
  t496 = extract<31:24>(v11793)
  t497 = extract<23:16>(v11793)
  t498 = extract<15:8>(v11793)
  t499 = extract<63:56>(v12007)
  t500 = extract<55:48>(v12007)
  t501 = extract<47:40>(v12007)
  t502 = extract<39:32>(v12007)
  t503 = extract<31:24>(v12007)
  t504 = extract<23:16>(v12007)
  t505 = extract<15:8>(v12007)
  t506 = extract<63:56>(v12015)
  t507 = extract<55:48>(v12015)
  t508 = extract<47:40>(v12015)
  t509 = extract<39:32>(v12015)
  t510 = extract<31:24>(v12015)
  t511 = extract<23:16>(v12015)
  t512 = extract<15:8>(v12015)
  t513 = extract<63:56>(v12175)
  t514 = extract<55:48>(v12175)
  t515 = extract<47:40>(v12175)
  t516 = extract<39:32>(v12175)
  t517 = extract<31:24>(v12175)
  t518 = extract<23:16>(v12175)
  t519 = extract<15:8>(v12175)
  t520 = extract<63:56>(v12251)
  t521 = extract<55:48>(v12251)
  t522 = extract<47:40>(v12251)
  t523 = extract<39:32>(v12251)
  t524 = extract<31:24>(v12251)
  t525 = extract<23:16>(v12251)
  t526 = extract<15:8>(v12251)
  t527 = extract<63:56>(v12387)
  t528 = extract<55:48>(v12387)
  t529 = extract<47:40>(v12387)
  t530 = extract<39:32>(v12387)
  t531 = extract<31:24>(v12387)
  t532 = extract<23:16>(v12387)
  t533 = extract<15:8>(v12387)
  t534 = extract<63:56>(v12454)
  t535 = extract<55:48>(v12454)
  t536 = extract<47:40>(v12454)
  t537 = extract<39:32>(v12454)
  t538 = extract<31:24>(v12454)
  t539 = extract<23:16>(v12454)
  t540 = extract<15:8>(v12454)
  t541 = extract<63:56>(v12479)
  t542 = extract<55:48>(v12479)
  t543 = extract<47:40>(v12479)
  t544 = extract<39:32>(v12479)
  t545 = extract<31:24>(v12479)
  t546 = extract<23:16>(v12479)
  t547 = extract<15:8>(v12479)
  t548 = extract<63:56>(v12541)
  t549 = extract<55:48>(v12541)
  t550 = extract<47:40>(v12541)
  t551 = extract<39:32>(v12541)
  t552 = extract<31:24>(v12541)
  t553 = extract<23:16>(v12541)
  t554 = extract<15:8>(v12541)
  t555 = extract<63:56>(v12574)
  t556 = extract<55:48>(v12574)
  t557 = extract<47:40>(v12574)
  t558 = extract<39:32>(v12574)
  t559 = extract<31:24>(v12574)
  t560 = extract<23:16>(v12574)
  t561 = extract<15:8>(v12574)
  t562 = extract<63:56>(v12605)
  t563 = extract<55:48>(v12605)
  t564 = extract<47:40>(v12605)
  t565 = extract<39:32>(v12605)
  t566 = extract<31:24>(v12605)
  t567 = extract<23:16>(v12605)
  t568 = extract<15:8>(v12605)
  t569 = extract<63:56>(v12640)
  t570 = extract<55:48>(v12640)
  t571 = extract<47:40>(v12640)
  t572 = extract<39:32>(v12640)
  t573 = extract<31:24>(v12640)
  t574 = extract<23:16>(v12640)
  t575 = extract<15:8>(v12640)
  t576 = extract<63:56>(v13071)
  t577 = extract<55:48>(v13071)
  t578 = extract<47:40>(v13071)
  t579 = extract<39:32>(v13071)
  t580 = extract<31:24>(v13071)
  t581 = extract<23:16>(v13071)
  t582 = extract<15:8>(v13071)
  t583 = extract<63:56>(v13079)
  t584 = extract<55:48>(v13079)
  t585 = extract<47:40>(v13079)
  t586 = extract<39:32>(v13079)
  t587 = extract<31:24>(v13079)
  t588 = extract<23:16>(v13079)
  t589 = extract<15:8>(v13079)
  t590 = extract<63:56>(v13111)
  t591 = extract<55:48>(v13111)
  t592 = extract<47:40>(v13111)
  t593 = extract<39:32>(v13111)
  t594 = extract<31:24>(v13111)
  t595 = extract<23:16>(v13111)
  t596 = extract<15:8>(v13111)
  t597 = extract<63:56>(v13109)
  t598 = extract<55:48>(v13109)
  t599 = extract<47:40>(v13109)
  t600 = extract<39:32>(v13109)
  t601 = extract<31:24>(v13109)
  t602 = extract<23:16>(v13109)
  t603 = extract<15:8>(v13109)
  t604 = extract<63:56>(v13193)
  t605 = extract<55:48>(v13193)
  t606 = extract<47:40>(v13193)
  t607 = extract<39:32>(v13193)
  t608 = extract<31:24>(v13193)
  t609 = extract<23:16>(v13193)
  t610 = extract<15:8>(v13193)
  t611 = extract<63:56>(v13230)
  t612 = extract<55:48>(v13230)
  t613 = extract<47:40>(v13230)
  t614 = extract<39:32>(v13230)
  t615 = extract<31:24>(v13230)
  t616 = extract<23:16>(v13230)
  t617 = extract<15:8>(v13230)
  t618 = extract<63:56>(v13243)
  t619 = extract<55:48>(v13243)
  t620 = extract<47:40>(v13243)
  t621 = extract<39:32>(v13243)
  t622 = extract<31:24>(v13243)
  t623 = extract<23:16>(v13243)
  t624 = extract<15:8>(v13243)
  t625 = (v13448 & v13433)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ff9ee: mov rax, qword ptr [r12]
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

    // 0x1429b4ae0: add rax, rdi
    rax = t4;

    // 0x1429b4ae3: add rax, rdx
    rax = v2894;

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
    r11 = t5;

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
    rcx = t6;

    // 0x1429b4c92: imul rcx, rdx
    rcx = v3386;

    // 0x1429b4c96: add rsi, qword ptr [rbp - 0x18]
    rsi = t7;

    // 0x1429b4c9a: sub rsi, rcx
    rsi = t8;

    // 0x1429b4cb3: mov rbx, rdx
    rbx = v3429;

    // 0x1429b4cb6: add rcx, rax
    rcx = t9;

    // 0x1429b4ccd: mov r9, rdx
    r9 = v3443;

    // 0x1429b4cd0: sub r9, rcx
    r9 = t10;

    // 0x1429b4cd3: sub r9, rsi
    r9 = v3463;

    // 0x1429b4ce0: add r10, r9
    r10 = t11;

    // 0x1429b4ce3: add rcx, rdi
    rcx = t12;

    // 0x1429b4ce6: add rcx, rsi
    rcx = v3489;

    // 0x1429b4ced: mov r8, rbx
    r8 = v3431;

    // 0x1429b4cf0: add rcx, r10
    rcx = v3497;

    // 0x1429b4d01: mov rcx, r11
    rcx = v3251;

    // 0x1429b4d04: sub rcx, rdx
    rcx = t13;

    // 0x1429b4d11: add rsi, rcx
    rsi = t14;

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
    rcx = t15;

    // 0x1429b4e24: add rcx, rdx
    rcx = t16;

    // 0x1429b4e31: add rax, rcx
    rax = t17;

    // 0x1429b4e34: imul rsi, r9
    rsi = v3544;

    // 0x1429b4e38: mov rdx, r9
    rdx = v3856;

    // 0x1429b4e3b: add rax, rsi
    rax = t18;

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

    // 0x1429b4eb9: sub r9, r14
    r9 = v4033;

    // 0x1429b4ebc: add rsi, r14
    rsi = v4049;

    // 0x1429b4ebf: mov r13, r11
    r13 = v3908;

    // 0x1429b4ec6: add rsi, r9
    rsi = v4071;

    // 0x1429b4ed3: mov rsi, qword ptr [r9 + rsi]
    rsi = v2792;

    // 0x1429b4ee5: mov r11, qword ptr [rbp - 0x88]
    r11 = v3240;

    // 0x1429b4f0f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3251;

    // 0x1429b4f13: sub rcx, r10
    rcx = t19;

    // 0x1429b4f20: add rbx, rcx
    rbx = t20;

    // 0x1429b4f23: imul rbx, r8
    rbx = v4166;

    // 0x1429b4f27: mov rcx, r15
    rcx = v3858;

    // 0x1429b4f31: sub rcx, rdi
    rcx = t21;

    // 0x1429b4f34: add r10, rcx
    r10 = t22;

    // 0x1429b4f37: sub r10, rsi
    r10 = t23;

    // 0x1429b4f3a: add r10, rbx
    r10 = t24;

    // 0x1429b4f3d: imul rax, rdx
    rax = v4129;

    // 0x1429b4f41: mov rbx, rdx
    rbx = v4019;

    // 0x1429b4f4b: sub r10, rax
    r10 = t25;

    // 0x1429b4f4e: sub r10, r9
    r10 = v4241;

    // 0x1429b4f5b: add r8, r10
    r8 = t26;

    // 0x1429b4f64: add rsi, r9
    rsi = v4275;

    // 0x1429b4f6b: mov r12, r13
    r12 = v4079;

    // 0x1429b4f72: add rsi, r8
    rsi = v4283;

    // 0x1429b4f7f: mov rax, qword ptr [rax + rsi]
    rax = v2792;

    // 0x1429b4f8a: mov r13, r15
    r13 = v3858;

    // 0x1429b4f91: sub r13, rax
    r13 = t27;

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

    // 0x1429b5003: sub rsi, rbx
    rsi = v4463;

    // 0x1429b500f: add rdi, rbx
    rdi = v4495;

    // 0x1429b5016: add rdi, rsi
    rdi = v4503;

    // 0x1429b5026: add rdx, rcx
    rdx = t28;

    // 0x1429b5036: sub rdx, rcx
    rdx = t29;

    // 0x1429b5043: add r10, rdx
    r10 = t30;

    // 0x1429b505e: add rsi, r10
    rsi = v4577;

    // 0x1429b506e: add rcx, r13
    rcx = t31;

    // 0x1429b507b: add rdx, rcx
    rdx = t32;

    // 0x1429b507e: imul rdx, rax
    rdx = v4616;

    // 0x1429b5092: sub rcx, rdx
    rcx = t33;

    // 0x1429b509f: add r12, rcx
    r12 = t34;

    // 0x1429b50a6: add r12, rdx
    r12 = v4624;

    // 0x1429b50b6: add rcx, r13
    rcx = t35;

    // 0x1429b50c3: add r8, rcx
    r8 = t36;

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
    r8 = t37;

    // 0x1429b527c: lea rax, [r12 + rbp]
    rax = t38;

    // 0x1429b5280: add rax, -0x58
    rax = t39;

    // 0x1429b529d: add rax, r13
    rax = t40;

    // 0x1429b52aa: add rcx, rax
    rcx = t41;

    // 0x1429b52be: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3357;

    // 0x1429b52c2: imul rcx, rbx
    rcx = v5344;

    // 0x1429b52c6: sub rdx, rcx
    rdx = t42;

    // 0x1429b52d3: add rax, rdx
    rax = t43;

    // 0x1429b52da: add rax, rcx
    rax = v5371;

    // 0x1429b52ea: add rdx, r13
    rdx = t44;

    // 0x1429b52f7: add rcx, rdx
    rcx = t45;

    // 0x1429b52fa: imul rcx, rsi
    rcx = v5424;

    // 0x1429b5331: mov r13, r15
    r13 = v5273;

    // 0x1429b5341: sub rcx, rax
    rcx = t46;

    // 0x1429b5344: add rax, rbp
    rax = t47;

    // 0x1429b5347: add rax, -0x58
    rax = t48;

    // 0x1429b535f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2842;

    // 0x1429b5363: sub rcx, r8
    rcx = t49;

    // 0x1429b5370: add rax, rcx
    rax = t50;

    // 0x1429b5373: mov cl, byte ptr [rbp - 1]
    rcx = t51;

    // 0x1429b5376: or cl, r13b
    rcx = t51;

    // 0x1429b537c: imul rax, rcx
    rax = v5587;

    // 0x1429b5380: add r8, qword ptr [rbp - 0x90]
    r8 = t52;

    // 0x1429b5387: add r8, rax
    r8 = t53;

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

    // 0x1429b5798: lea rbx, [r8 + r10]
    rbx = v6470;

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
    r10 = v7169;

    // 0x1429b58af: sub rdx, r10
    rdx = v7192;

    // 0x1429b58b5: mov r11, qword ptr [rbp - 0x38]
    r11 = v4079;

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

    // 0x1429b5926: sub rcx, rdx
    rcx = v7342;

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

    // 0x1429b597f: mov rbx, r12
    rbx = v7296;

    // 0x1429b5982: sub rcx, rdx
    rcx = v7456;

    // 0x1429b5985: sub rcx, rax
    rcx = v7470;

    // 0x1429b599c: add r8, r10
    r8 = v7496;

    // 0x1429b599f: add r8, rdx
    r8 = v7504;

    // 0x1429b59a2: add r8, rax
    r8 = v7512;

    // 0x1429b59b2: mov r9, qword ptr [rbp - 0x88]
    r9 = v3240;

    // 0x1429b59c2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4095;

    // 0x1429b59d1: add rax, rsi
    rax = v7530;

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
    rsi = t54;

    // 0x1429b5a04: sub r8, rcx
    r8 = t55;

    // 0x1429b5a07: mov r12, qword ptr [rbp - 0x20]
    r12 = v6544;

    // 0x1429b5a0f: add rdx, rsi
    rdx = v7637;

    // 0x1429b5a12: sub r8, rsi
    r8 = v7653;

    // 0x1429b5a15: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7212;

    // 0x1429b5a19: or rcx, rdi
    rcx = v7370;

    // 0x1429b5a1c: mov rsi, rcx
    rsi = v7685;

    // 0x1429b5a1f: mov rax, qword ptr [rbp - 0x30]
    rax = v6839;

    // 0x1429b5a23: or rsi, rax
    rsi = v7694;

    // 0x1429b5a26: or rsi, rbx
    rsi = v7468;

    // 0x1429b5a31: add rsi, rdx
    rsi = v7667;

    // 0x1429b5a41: mov r8, qword ptr [rbp - 0x110]
    r8 = v2987;

    // 0x1429b5a48: sub r8, rdx
    r8 = t56;

    // 0x1429b5a55: add rdi, r8
    rdi = t57;

    // 0x1429b5a58: mov r8, r11
    r8 = v7612;

    // 0x1429b5a5b: imul r8, rdi
    r8 = v7754;

    // 0x1429b5a6c: add r10, qword ptr [rbp - 0x90]
    r10 = t58;

    // 0x1429b5a73: sub r10, rdx
    r10 = t59;

    // 0x1429b5a76: sub r10, r8
    r10 = t60;

    // 0x1429b5a83: add r15, r10
    r15 = t61;

    // 0x1429b5a86: sub rdi, r8
    rdi = t62;

    // 0x1429b5a89: add r8, rdx
    r8 = t63;

    // 0x1429b5a8c: mov rdx, rax
    rdx = v7694;

    // 0x1429b5a8f: or rdx, r12
    rdx = v7661;

    // 0x1429b5a96: sub rdi, r15
    rdi = v7811;

    // 0x1429b5a99: add r8, r15
    r8 = v7819;

    // 0x1429b5aa6: add r10, r8
    r10 = t64;

    // 0x1429b5aa9: or rcx, rbx
    rcx = v7468;

    // 0x1429b5ab0: add r10, rdi
    r10 = v7858;

    // 0x1429b5ab3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6686;

    // 0x1429b5ac1: mov r15, qword ptr [rbp - 0x118]
    r15 = v3000;

    // 0x1429b5ac8: sub r15, r13
    r15 = v7894;

    // 0x1429b5ad1: mov r8b, byte ptr [rbp - 1]
    r8 = t65;

    // 0x1429b5adf: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1429b5ae6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7581;

    // 0x1429b5af8: setne sil
    rsi = t66;

    // 0x1429b5afc: or sil, r8b
    rsi = t66;

    // 0x1429b5aff: and sil, dil
    rsi = t66;

    // 0x1429b5b06: or rsi, rcx
    rsi = v7977;

    // 0x1429b5b09: imul rsi, r15
    rsi = v7896;

    // 0x1429b5b0d: add rsi, r13
    rsi = v7986;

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
    r8 = t67;

    // 0x1429b5b74: add r10, r8
    r10 = t68;

    // 0x1429b5b77: add rsi, rdi
    rsi = v8080;

    // 0x1429b5b7a: mov r8, r15
    r8 = v8070;

    // 0x1429b5b84: add rsi, r10
    rsi = v8119;

    // 0x1429b5b87: sub r8, r10
    r8 = v8129;

    // 0x1429b5b8e: add r8, rsi
    r8 = v8141;

    // 0x1429b5ba6: mov r10, qword ptr [rbp - 0x80]
    r10 = v3556;

    // 0x1429b5bba: mov r8, r11
    r8 = v7612;

    // 0x1429b5bbd: imul r8, r10
    r8 = v8201;

    // 0x1429b5bd1: sub r10, r14
    r10 = v8239;

    // 0x1429b5bd4: add r14, rsi
    r14 = v8215;

    // 0x1429b5be8: add rsi, r10
    rsi = v8277;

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
    rsi = t69;

    // 0x1429b5c25: add rdi, rsi
    rdi = t70;

    // 0x1429b5c2c: lea rdx, [r11 + r9]
    rdx = v8321;

    // 0x1429b5c30: mov rsi, r8
    rsi = v8313;

    // 0x1429b5c36: add rdx, rdi
    rdx = v8355;

    // 0x1429b5c39: sub rsi, rdi
    rsi = v8359;

    // 0x1429b5c40: add rsi, rdx
    rsi = v8367;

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
    r9 = t71;

    // 0x1429b5d2c: and r9, rcx
    r9 = t72;

    // 0x1429b5d3c: mov r14, qword ptr [rbp - 0x10]
    r14 = v7212;

    // 0x1429b5d44: sub rsi, rcx
    rsi = v8526;

    // 0x1429b5d47: shr r10, 0x23
    r10 = t73;

    // 0x1429b5d52: adc edi, r10d
    rdi = t74;

    // 0x1429b5d55: shl rdi, 0x23
    rdi = t75;

    // 0x1429b5d59: add rdi, r9
    rdi = t76;

    // 0x1429b5d5c: add rdi, rsi
    rdi = t77;

    // 0x1429b5d69: add r8, rdi
    r8 = t78;

    // 0x1429b5d6c: mov r10, qword ptr [rbp - 0x28]
    r10 = v7468;

    // 0x1429b5d74: sub rsi, r8
    rsi = v8660;

    // 0x1429b5d84: mov rsi, r15
    rsi = v8406;

    // 0x1429b5d8a: add rdx, rcx
    rdx = v8758;

    // 0x1429b5d8d: add rdx, r8
    rdx = v8766;

    // 0x1429b5d9d: mov r15, qword ptr [rbp - 0x50]
    r15 = v7370;

    // 0x1429b5da5: add rcx, rdi
    rcx = v8784;

    // 0x1429b5dbe: mov r11, qword ptr [rbp - 0x98]
    r11 = v3026;

    // 0x1429b5dc9: mov rdi, rsi
    rdi = v8756;

    // 0x1429b5dcc: add rdx, rcx
    rdx = v8825;

    // 0x1429b5de4: sub rcx, rsi
    rcx = v8819;

    // 0x1429b5df1: add rdx, rcx
    rdx = v8867;

    // 0x1429b5e02: add rsi, rcx
    rsi = v8879;

    // 0x1429b5e0f: add rcx, rsi
    rcx = v8891;

    // 0x1429b5e16: add rcx, rdx
    rcx = v8893;

    // 0x1429b5e21: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6388;

    // 0x1429b5e25: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6870;

    // 0x1429b5e43: sub rax, rcx
    rax = v8950;

    // 0x1429b5e56: add rsi, rcx
    rsi = v8976;

    // 0x1429b5e6a: add rax, rdx
    rax = v8994;

    // 0x1429b5e98: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3357;

    // 0x1429b5e9c: imul rax, rcx
    rax = v9054;

    // 0x1429b5eaa: imul rdx, rcx
    rdx = v9062;

    // 0x1429b5ec0: sub rdx, rcx
    rdx = v9064;

    // 0x1429b5ed5: sub rdx, rsi
    rdx = v9082;

    // 0x1429b5ee9: sub rdx, rdi
    rdx = v9104;

    // 0x1429b5efd: sub rdx, r8
    rdx = v9126;

    // 0x1429b5f11: sub rdx, r9
    rdx = v9148;

    // 0x1429b5f28: add rax, rcx
    rax = v9192;

    // 0x1429b5f2b: add rax, rsi
    rax = v9200;

    // 0x1429b5f2e: add rax, rdi
    rax = v9208;

    // 0x1429b5f31: add rax, r8
    rax = v9216;

    // 0x1429b5f34: add rax, r9
    rax = v9224;

    // 0x1429b5f37: add rax, r10
    rax = v9232;

    // 0x1429b5f51: pop rbp
    rbp = v2057;

    // 0x1423b6ea4: mov rbp, rsp
    rbp = v9279;

    // 0x1423b6eae: mov r13, qword ptr [r12 + 0x198]
    r13 = v8798;

    // 0x1423b6ed5: mov rsi, rdx
    rsi = v9329;

    // 0x1423b6ed8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1423b6f0d: mov rcx, rdx
    rcx = v9371;

    // 0x1423b6f10: or rcx, rsi
    rcx = v9331;

    // 0x1423b6f13: mov rbx, rsi
    rbx = v9331;

    // 0x1423b6f24: mov rdx, rax
    rdx = v9406;

    // 0x1423b6f2a: mov rsi, rdx
    rsi = v9410;

    // 0x1423b6f44: add r10, rdi
    r10 = v9442;

    // 0x1423b6f58: mov rdi, rsi
    rdi = v9471;

    // 0x1423b6f90: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7877;

    // 0x1423b6f95: add rcx, rdx
    rcx = t79;

    // 0x1423b6f9f: add rdx, qword ptr [r12 + 0xf8]
    rdx = t80;

    // 0x1423b6fb1: mov r10, r9
    r10 = v9333;

    // 0x1423b6fbb: add r11, rsi
    r11 = v9572;

    // 0x1423b6fe6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1423b701e: imul r9, rdi
    r9 = v9674;

    // 0x1423b7032: imul r14, r8
    r14 = v9713;

    // 0x1423b7036: mov r11, qword ptr [r12 + 0xf0]
    r11 = v8281;

    // 0x1423b703e: mov rcx, r11
    rcx = v9725;

    // 0x1423b704f: mov rax, rcx
    rax = v9729;

    // 0x1423b7055: mov rsi, rax
    rsi = v9740;

    // 0x1423b7096: add rax, rsi
    rax = v9745;

    // 0x1423b709b: mov rcx, rax
    rcx = v9827;

    // 0x1423b70af: add rcx, rcx
    rcx = v9868;

    // 0x1423b70b8: lea rsi, [rax + r14]
    rsi = v9883;

    // 0x1423b70cc: add rcx, rax
    rcx = v9827;

    // 0x1423b7114: mov rbx, rdx
    rbx = v10004;

    // 0x1423b7128: mov r9, r11
    r9 = v9725;

    // 0x1423b712b: xor r9, rsi
    r9 = v10049;

    // 0x1423b7132: mov rcx, r9
    rcx = v10060;

    // 0x1423b7139: mov rdx, r9
    rdx = v10060;

    // 0x1423b7161: mov rsi, r11
    rsi = v9725;

    // 0x1423b7164: mov r14, r11
    r14 = v9725;

    // 0x1423b7167: xor rsi, rax
    rsi = v10110;

    // 0x1423b716e: mov rcx, rsi
    rcx = v10123;

    // 0x1423b7175: mov r9, rsi
    r9 = v10123;

    // 0x1423b7182: mov r11, r9
    r11 = v10152;

    // 0x1423b718f: mov r10, r14
    r10 = v10114;

    // 0x1423b7192: xor r10, r9
    r10 = v10161;

    // 0x1423b7199: mov rcx, r10
    rcx = v10172;

    // 0x1423b71a0: mov rsi, r10
    rsi = v10172;

    // 0x1423b71c2: mov r9, r14
    r9 = v10114;

    // 0x1423b71c5: xor r9, rax
    r9 = v10223;

    // 0x1423b71cc: mov rcx, r9
    rcx = v10234;

    // 0x1423b71d3: mov r10, r9
    r10 = v10234;

    // 0x1423b7201: imul r15, r8
    r15 = v10091;

    // 0x1423b7239: mov r10, r14
    r10 = v10114;

    // 0x1423b723c: xor r10, r9
    r10 = v10366;

    // 0x1423b7243: mov rcx, r10
    rcx = v10377;

    // 0x1423b724a: mov r11, r10
    r11 = v10377;

    // 0x1423b7275: mov rbx, rcx
    rbx = v10438;

    // 0x1423b7289: mov r9, r14
    r9 = v10114;

    // 0x1423b728c: xor r9, rsi
    r9 = v10458;

    // 0x1423b7293: mov rcx, r9
    rcx = v10469;

    // 0x1423b729a: mov rdx, r9
    rdx = v10469;

    // 0x1423b72b1: mov r11, r14
    r11 = v10114;

    // 0x1423b72b4: xor r11, r10
    r11 = v10505;

    // 0x1423b72bb: mov rcx, r11
    rcx = v10516;

    // 0x1423b72c2: mov r9, r11
    r9 = v10516;

    // 0x1423b72e4: mov r10, r14
    r10 = v10114;

    // 0x1423b72e7: xor r10, rsi
    r10 = v10567;

    // 0x1423b72ee: mov rcx, r10
    rcx = v10578;

    // 0x1423b72f5: mov r11, r10
    r11 = v10578;

    // 0x1423b72fc: shr r11, cl
    r11 = v10593;

    // 0x1423b7336: sub rsi, rax
    rsi = v10656;

    // 0x1423b7344: imul rsi, r10
    rsi = v10658;

    // 0x1423b7358: mov r10, r14
    r10 = v10114;

    // 0x1423b7362: xor r10, r9
    r10 = v10692;

    // 0x1423b7369: mov rcx, r10
    rcx = v10714;

    // 0x1423b7370: mov r11, r10
    r11 = v10714;

    // 0x1423b739a: mov r11, rdi
    r11 = v10785;

    // 0x1423b73a7: mov r9, r14
    r9 = v10114;

    // 0x1423b73aa: xor r9, rdi
    r9 = v10789;

    // 0x1423b73b1: mov rcx, r9
    rcx = v10800;

    // 0x1423b73b8: mov r10, r9
    r10 = v10800;

    // 0x1423b73bf: shr r10, cl
    r10 = v10815;

    // 0x1423b73d6: add rsi, rax
    rsi = v10679;

    // 0x1423b73ed: add rax, rsi
    rax = v10867;

    // 0x1423b73f0: mov r14, rax
    r14 = v10897;

    // 0x1423b73f3: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1423b7405: mov rsi, rax
    rsi = v10907;

    // 0x1423b7408: mov r10, rax
    r10 = v10907;

    // 0x1423b740b: xor rsi, rdx
    rsi = t81;

    // 0x1423b740e: imul rsi, rdx
    rsi = t82;

    // 0x1423b7412: mov rcx, rsi
    rcx = v10922;

    // 0x1423b7415: shr rcx, 0x3c
    rcx = t83;

    // 0x1423b7419: mov rax, rsi
    rax = v10922;

    // 0x1423b741c: shr rax, 0x20
    rax = t84;

    // 0x1423b7420: shr rax, cl
    rax = t85;

    // 0x1423b742d: mov r9, r10
    r9 = v10913;

    // 0x1423b7430: mov r11, r10
    r11 = v10913;

    // 0x1423b7433: xor r9, rdi
    r9 = t86;

    // 0x1423b7436: imul r9, rdi
    r9 = t87;

    // 0x1423b743a: mov rcx, r9
    rcx = v10964;

    // 0x1423b743d: shr rcx, 0x3c
    rcx = t88;

    // 0x1423b7441: mov r10, r9
    r10 = v10964;

    // 0x1423b7444: shr r10, 0x20
    r10 = t89;

    // 0x1423b7448: shr r10, cl
    r10 = t90;

    // 0x1423b744b: xor rax, rsi
    rax = t91;

    // 0x1423b744e: imul rax, rdx
    rax = t92;

    // 0x1423b7452: xor r10, r9
    r10 = t93;

    // 0x1423b7455: imul r10, rdi
    r10 = t94;

    // 0x1423b7459: xor r10, rax
    r10 = t95;

    // 0x1423b7466: xor rdx, r10
    rdx = t96;

    // 0x1423b7473: mov rdi, r11
    rdi = v10955;

    // 0x1423b7476: xor rdi, rsi
    rdi = t97;

    // 0x1423b7479: imul rdi, rsi
    rdi = t98;

    // 0x1423b747d: mov rcx, rdi
    rcx = v11042;

    // 0x1423b7480: shr rcx, 0x3c
    rcx = t99;

    // 0x1423b7484: mov r9, rdi
    r9 = v11042;

    // 0x1423b7487: shr r9, 0x20
    r9 = t100;

    // 0x1423b748b: shr r9, cl
    r9 = t101;

    // 0x1423b748e: xor r9, rdi
    r9 = t102;

    // 0x1423b7491: imul r9, rsi
    r9 = t103;

    // 0x1423b7495: xor r9, rax
    r9 = t104;

    // 0x1423b74a2: xor rcx, r9
    rcx = t105;

    // 0x1423b74bf: imul rdi, rsi
    rdi = v11109;

    // 0x1423b74c3: mov r10, rdi
    r10 = v11130;

    // 0x1423b74c6: or rcx, rdx
    rcx = t106;

    // 0x1423b74c9: sete dl
    rdx = t107;

    // 0x1423b74dd: mov rdi, r11
    rdi = v10955;

    // 0x1423b74e0: xor rdi, rsi
    rdi = t108;

    // 0x1423b74e3: imul rdi, rsi
    rdi = t109;

    // 0x1423b74e7: mov rcx, rdi
    rcx = v11167;

    // 0x1423b74ea: shr rcx, 0x3c
    rcx = t110;

    // 0x1423b74ee: mov r9, rdi
    r9 = v11167;

    // 0x1423b74f1: shr r9, 0x20
    r9 = t111;

    // 0x1423b74f5: shr r9, cl
    r9 = t112;

    // 0x1423b74f8: and dl, r8b
    rdx = t113;

    // 0x1423b74fb: xor r9, rdi
    r9 = t114;

    // 0x1423b74fe: imul r9, rsi
    r9 = t115;

    // 0x1423b7502: xor r9, rax
    r9 = t116;

    // 0x1423b7517: sete sil
    rsi = t117;

    // 0x1423b751b: movzx ecx, dl
    rcx = t118;

    // 0x1423b751e: and esi, ecx
    rsi = t119;

    // 0x1423b7520: mov rdi, rsi
    rdi = v11240;

    // 0x1423b7531: mov rsi, r11
    rsi = v10955;

    // 0x1423b7534: xor rsi, rdx
    rsi = t120;

    // 0x1423b7537: imul rsi, rdx
    rsi = t121;

    // 0x1423b753b: mov rcx, rsi
    rcx = v11271;

    // 0x1423b753e: shr rcx, 0x3c
    rcx = t122;

    // 0x1423b7542: mov r8, rsi
    r8 = v11271;

    // 0x1423b7545: shr r8, 0x20
    r8 = t123;

    // 0x1423b7549: shr r8, cl
    r8 = t124;

    // 0x1423b754c: xor r8, rsi
    r8 = t125;

    // 0x1423b754f: imul r8, rdx
    r8 = t126;

    // 0x1423b7553: xor r8, rax
    r8 = t127;

    // 0x1423b7556: sub r8, r14
    r8 = t128;

    // 0x1423b7559: mov rbx, r14
    rbx = v10905;

    // 0x1423b7560: sub r8, r10
    r8 = t129;

    // 0x1423b7563: mov r15, r10
    r15 = v11134;

    // 0x1423b7574: add r11, r8
    r11 = t130;

    // 0x1423b7577: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1423b7586: mov rsi, r8
    rsi = v11370;

    // 0x1423b7589: xor rsi, rax
    rsi = t131;

    // 0x1423b758c: imul rsi, rax
    rsi = t132;

    // 0x1423b7590: mov rcx, rsi
    rcx = v11383;

    // 0x1423b7593: shr rcx, 0x3c
    rcx = t133;

    // 0x1423b7597: mov rdx, rsi
    rdx = v11383;

    // 0x1423b759a: shr rdx, 0x20
    rdx = t134;

    // 0x1423b759e: shr rdx, cl
    rdx = t135;

    // 0x1423b75a1: xor rdx, rsi
    rdx = t136;

    // 0x1423b75ae: mov r10, r8
    r10 = v11370;

    // 0x1423b75b1: xor r10, r9
    r10 = t137;

    // 0x1423b75b4: imul r10, r9
    r10 = t138;

    // 0x1423b75b8: mov rcx, r10
    rcx = v11430;

    // 0x1423b75bb: shr rcx, 0x3c
    rcx = t139;

    // 0x1423b75bf: mov rsi, r10
    rsi = v11430;

    // 0x1423b75c2: shr rsi, 0x20
    rsi = t140;

    // 0x1423b75c6: shr rsi, cl
    rsi = t141;

    // 0x1423b75c9: imul rdx, rax
    rdx = t142;

    // 0x1423b75cd: xor rsi, r10
    rsi = t143;

    // 0x1423b75d0: imul rsi, r9
    rsi = t144;

    // 0x1423b75d4: xor rsi, rdx
    rsi = t145;

    // 0x1423b75e1: mov r9, r8
    r9 = v11370;

    // 0x1423b75e4: xor r9, rax
    r9 = t146;

    // 0x1423b75e7: imul r9, rax
    r9 = t147;

    // 0x1423b75eb: mov rcx, r9
    rcx = v11492;

    // 0x1423b75ee: shr rcx, 0x3c
    rcx = t148;

    // 0x1423b75f2: mov r10, r9
    r10 = v11492;

    // 0x1423b75f5: shr r10, 0x20
    r10 = t149;

    // 0x1423b75f9: shr r10, cl
    r10 = t150;

    // 0x1423b7606: xor rcx, rsi
    rcx = t151;

    // 0x1423b7609: xor r10, r9
    r10 = t152;

    // 0x1423b760c: imul r10, rax
    r10 = t153;

    // 0x1423b7610: xor r10, rdx
    r10 = t154;

    // 0x1423b761d: xor rax, r10
    rax = t155;

    // 0x1423b7620: or rax, rcx
    rax = t156;

    // 0x1423b762d: mov r9, r8
    r9 = v11370;

    // 0x1423b7630: xor r9, rsi
    r9 = t157;

    // 0x1423b7633: imul r9, rsi
    r9 = t158;

    // 0x1423b7637: mov rcx, r9
    rcx = v11575;

    // 0x1423b763a: shr rcx, 0x3c
    rcx = t159;

    // 0x1423b763e: mov r10, r9
    r10 = v11575;

    // 0x1423b7641: shr r10, 0x20
    r10 = t160;

    // 0x1423b7645: shr r10, cl
    r10 = t161;

    // 0x1423b7648: xor r10, r9
    r10 = t162;

    // 0x1423b764b: imul r10, rsi
    r10 = t163;

    // 0x1423b764f: xor r10, rdx
    r10 = t164;

    // 0x1423b765c: xor rcx, r10
    rcx = t165;

    // 0x1423b765f: imul r11, rdi
    r11 = t166;

    // 0x1423b7672: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9331;

    // 0x1423b767f: lea r13, [r15 + r11]
    r13 = t167;

    // 0x1423b7683: add r13, rbx
    r13 = t168;

    // 0x1423b7690: sub rsi, r13
    rsi = t169;

    // 0x1423b76a2: or rcx, rax
    rcx = t170;

    // 0x1423b76a9: mov rbx, qword ptr [r12]
    rbx = v7926;

    // 0x1423b76b4: mov rax, qword ptr [r12 + 8]
    rax = v7725;

    // 0x1423b76b9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v8161;

    // 0x1423b76c5: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1423b76d4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1423b76e0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8387;

    // 0x1423b76f9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9450;

    // 0x1423b770f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9593;

    // 0x1423b771b: sete r11b
    r11 = t171;

    // 0x1423b7729: xor r8, rdi
    r8 = t172;

    // 0x1423b772c: imul r8, rdi
    r8 = t173;

    // 0x1423b7730: mov rcx, r8
    rcx = v11851;

    // 0x1423b7733: shr rcx, 0x3c
    rcx = t174;

    // 0x1423b7737: mov r9, r8
    r9 = v11851;

    // 0x1423b773a: shr r9, 0x20
    r9 = t175;

    // 0x1423b773e: shr r9, cl
    r9 = t176;

    // 0x1423b7741: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9769;

    // 0x1423b7745: mov r12, qword ptr [rbp - 0xd8]
    r12 = v9796;

    // 0x1423b774c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10303;

    // 0x1423b775a: xor r9, r8
    r9 = t177;

    // 0x1423b775d: imul r9, rdi
    r9 = t178;

    // 0x1423b7761: xor r9, rdx
    r9 = t179;

    // 0x1423b7764: mov rcx, r9
    rcx = v11915;

    // 0x1423b7767: sub rcx, qword ptr [rbp - 0x50]
    rcx = t180;

    // 0x1423b776b: sub rcx, qword ptr [rbp - 0x58]
    rcx = t181;

    // 0x1423b776f: sub rcx, qword ptr [rbp - 0x60]
    rcx = t182;

    // 0x1423b7773: sub rcx, rsi
    rcx = v11940;

    // 0x1423b7780: add rdi, rcx
    rdi = t183;

    // 0x1423b7783: add r13, rbx
    r13 = t184;

    // 0x1423b7786: add r13, rsi
    r13 = v11966;

    // 0x1423b7793: add rcx, r13
    rcx = t185;

    // 0x1423b779e: add rcx, rdi
    rcx = v11984;

    // 0x1423b77a1: mov rdx, rcx
    rdx = v12007;

    // 0x1423b77b1: mov r14, qword ptr [rbp - 0x28]
    r14 = v11780;

    // 0x1423b77b5: sub rax, r14
    rax = t186;

    // 0x1423b77be: mov r8, qword ptr [rbp - 0x48]
    r8 = v10831;

    // 0x1423b77c2: or r8, rsi
    r8 = v12051;

    // 0x1423b77c9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9301;

    // 0x1423b77d3: mov r10, qword ptr [rbp - 0x68]
    r10 = v11810;

    // 0x1423b77d7: mov rbx, r10
    rbx = v12088;

    // 0x1423b77dd: sub rbx, r14
    rbx = t187;

    // 0x1423b77e0: sub rbx, r8
    rbx = v12099;

    // 0x1423b77e3: sub rax, r8
    rax = v12041;

    // 0x1423b77e6: add r8, r14
    r8 = v12039;

    // 0x1423b77e9: imul rbx, qword ptr [rbp - 0x40]
    rbx = v12107;

    // 0x1423b77ee: add r8, rbx
    r8 = t188;

    // 0x1423b77f1: sub rax, rbx
    rax = t189;

    // 0x1423b77f4: mov rcx, r11
    rcx = v11897;

    // 0x1423b77f7: or rcx, qword ptr [rbp - 0x38]
    rcx = v11697;

    // 0x1423b77fb: mov rbx, rcx
    rbx = v12153;

    // 0x1423b77fe: mov r11, qword ptr [rbp - 0x78]
    r11 = v11240;

    // 0x1423b7802: or rbx, r11
    rbx = v12162;

    // 0x1423b7805: imul rax, rbx
    rax = t190;

    // 0x1423b7809: add rax, r8
    rax = t191;

    // 0x1423b780c: mov r12, qword ptr [rbp - 0x70]
    r12 = v7924;

    // 0x1423b781c: or rdi, qword ptr [rbp - 0xf8]
    rdi = v9371;

    // 0x1423b7834: or rdi, r11
    rdi = v12162;

    // 0x1423b7837: or rdi, rcx
    rdi = v12231;

    // 0x1423b783a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9534;

    // 0x1423b7841: imul r8, rdi
    r8 = t192;

    // 0x1423b7845: add r8, rax
    r8 = t193;

    // 0x1423b784d: mov rdx, r10
    rdx = v12088;

    // 0x1423b7850: mov r8, r10
    r8 = v12088;

    // 0x1423b7870: and r15, r10
    r15 = v12294;

    // 0x1423b7890: or r13, rdx
    r13 = v12328;

    // 0x1423b7893: mov rdx, qword ptr [rbp - 0x80]
    rdx = v11754;

    // 0x1423b7897: sub rdx, r13
    rdx = v12373;

    // 0x1423b789a: imul rdx, rdi
    rdx = t194;

    // 0x1423b789e: add rdx, r13
    rdx = v12383;

    // 0x1423b78a9: mov r14, qword ptr [rbp - 0x40]
    r14 = v11117;

    // 0x1423b78ad: or rsi, r14
    rsi = v12406;

    // 0x1423b78b0: mov r10, qword ptr [rbp - 0x48]
    r10 = v10831;

    // 0x1423b78b4: or rsi, r10
    rsi = v12408;

    // 0x1423b78b7: or rsi, rcx
    rsi = v12417;

    // 0x1423b78ba: or rsi, r11
    rsi = t195;

    // 0x1423b78bd: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10114;

    // 0x1423b78c4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v10004;

    // 0x1423b78ce: imul rcx, rsi
    rcx = t196;

    // 0x1423b78d2: add rcx, r8
    rcx = t197;

    // 0x1423b78dd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9553;

    // 0x1423b78e4: imul rcx, rdi
    rcx = t198;

    // 0x1423b78e8: add rcx, rax
    rcx = t199;

    // 0x1423b7901: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11767;

    // 0x1423b7908: sub rdx, rax
    rdx = t200;

    // 0x1423b7915: add rcx, rdx
    rcx = t201;

    // 0x1423b7925: imul rcx, rdi
    rcx = t202;

    // 0x1423b7929: add rsi, rcx
    rsi = t203;

    // 0x1423b793e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11780;

    // 0x1423b7942: imul rax, rcx
    rax = t204;

    // 0x1423b7946: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11897;

    // 0x1423b794e: add rax, rcx
    rax = v12562;

    // 0x1423b7963: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10955;

    // 0x1423b796a: imul rax, rcx
    rax = t205;

    // 0x1423b7972: add rax, rcx
    rax = v12595;

    // 0x1423b797d: mov rax, qword ptr [rbp - 0x98]
    rax = v11793;

    // 0x1423b7984: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11827;

    // 0x1423b7988: sub rax, rcx
    rax = v12624;

    // 0x1423b798b: imul rax, rdi
    rax = t206;

    // 0x1423b798f: add rax, rcx
    rax = v12636;

    // 0x1423b79a4: mov r8, qword ptr [rbp - 0x88]
    r8 = v11739;

    // 0x1423b79ae: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10438;

    // 0x1423b79c3: sub rcx, rax
    rcx = v12677;

    // 0x1423b79c6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11697;

    // 0x1423b79ce: sub r9, rax
    r9 = v11915;

    // 0x1423b79d1: sub r9, rcx
    r9 = v12693;

    // 0x1423b79de: add rsi, r9
    rsi = t207;

    // 0x1423b79e1: add rax, r8
    rax = v12661;

    // 0x1423b79e4: add rax, rcx
    rax = v12719;

    // 0x1423b79f8: add rcx, rsi
    rcx = v12737;

    // 0x1423b7a69: add rcx, rsi
    rcx = v12835;

    // 0x1423b7a6c: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v12837;

    // 0x1423b7a88: sub rsi, rdi
    rsi = v12849;

    // 0x1423b7a98: imul r8, r14
    r8 = v12881;

    // 0x1423b7aac: imul r9, r11
    r9 = t208;

    // 0x1423b7ab0: sub rsi, r9
    rsi = t209;

    // 0x1423b7abd: add r10, rsi
    r10 = t210;

    // 0x1423b7ac4: sub rsi, r10
    rsi = v12915;

    // 0x1423b7ad1: add r11, rsi
    r11 = t211;

    // 0x1423b7ad8: add rax, qword ptr [rbp - 0x100]
    rax = v9333;

    // 0x1423b7ae2: add rax, rdi
    rax = v12967;

    // 0x1423b7ae8: add rax, r9
    rax = t212;

    // 0x1423b7aeb: add rax, r10
    rax = v12991;

    // 0x1423b7aee: add rax, r11
    rax = v12999;

    // 0x1423b7afb: add rcx, rax
    rcx = t213;

    // 0x1423b7afe: add rcx, qword ptr [rbp - 0x18]
    rcx = t214;

    // 0x1423b7b09: pop rbp
    rbp = v9274;

    // 0x140411b44: mov rsp, r12
    rsp = v12183;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12175;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12251;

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
    rsi = v7990;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12387;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12454;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12479;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12541;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12574;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12605;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12640;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13065;

    // 0x14014ff7b: mov rax, rcx
    rax = v13059;

    // 0x14014ff88: mov r10, rsi
    r10 = v13193;

    // 0x14014ff8b: imul r10, r8
    r10 = t215;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13201;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t216;

    // 0x14014ff96: mov rcx, r10
    rcx = v13201;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t217;

    // 0x14014ff9d: shr rbx, cl
    rbx = t218;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13115;

    // 0x14014ffa3: xor rbx, r10
    rbx = t219;

    // 0x14014ffa6: imul rbx, r8
    rbx = t220;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t221;

    // 0x14014ffad: shl rax, 0x30
    rax = t222;

    // 0x14014ffb1: or rax, r9
    rax = t223;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t224;

    // 0x14014ffc9: neg rcx
    rcx = t225;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t226;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t227;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t228;

    // 0x14014fff8: imul rdx, rbx
    rdx = t229;

    // 0x140150003: sub r9, rdx
    r9 = t230;

    // 0x140150006: mov rdx, rax
    rdx = v13257;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v13320;

    // 0x140097d94: mov rax, rcx
    rax = v13297;

    // 0x140097da1: mov r10, rcx
    r10 = v13297;

    // 0x140097da4: imul r10, rdx
    r10 = t231;

    // 0x140097da8: mov rsi, r10
    rsi = v13378;

    // 0x140097dab: shr rsi, 0x20
    rsi = t232;

    // 0x140097daf: mov rcx, r10
    rcx = v13378;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t233;

    // 0x140097db6: shr rsi, cl
    rsi = t234;

    // 0x140097db9: xor rsi, r10
    rsi = t235;

    // 0x140097dbc: imul rsi, rdx
    rsi = t236;

    // 0x140097dc0: xor rsi, rax
    rsi = t237;

    // 0x140097dcd: imul rax, rsi
    rax = t238;

    // 0x140097ddb: xor rcx, rax
    rcx = t239;

    // 0x140097de8: imul rax, rsi
    rax = t240;

    // 0x140097df6: xor r11, rax
    r11 = t241;

    // 0x140097e03: imul rax, rsi
    rax = t242;

    // 0x140097e11: xor rsi, rax
    rsi = t243;

    // 0x140097e14: mov r10, rcx
    r10 = v13433;

    // 0x140097e1c: mov rax, r10
    rax = v13470;

    // 0x140097e1f: mul r9
    rax = t244;
    rdx = t245;

    // 0x140097e22: div r8
    rax = t246;
    rdx = t247;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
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
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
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
    *(uint8_t*)0x7fff001fee97 = t262;
    *(uint8_t*)0x7fff001fee96 = t263;
    *(uint8_t*)0x7fff001fee95 = t264;
    *(uint8_t*)0x7fff001fee94 = t265;
    *(uint8_t*)0x7fff001fee93 = t266;
    *(uint8_t*)0x7fff001fee92 = t267;
    *(uint8_t*)0x7fff001fee91 = t268;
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
    *(uint8_t*)0x7fff001feecf = t269;
    *(uint8_t*)0x7fff001feece = t270;
    *(uint8_t*)0x7fff001feecd = t271;
    *(uint8_t*)0x7fff001feecc = t272;
    *(uint8_t*)0x7fff001feecb = t273;
    *(uint8_t*)0x7fff001feeca = t274;
    *(uint8_t*)0x7fff001feec9 = t275;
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
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t318;
    *(uint8_t*)0x7fff001fef9e = t319;
    *(uint8_t*)0x7fff001fef9d = t320;
    *(uint8_t*)0x7fff001fef9c = t321;
    *(uint8_t*)0x7fff001fef9b = t322;
    *(uint8_t*)0x7fff001fef9a = t323;
    *(uint8_t*)0x7fff001fef99 = t324;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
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

    // 0x14044c4ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ff9ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ffa10: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429b4a65: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429b4a9f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7ee73ce8e34f6bf;

    // 0x1429b4ab3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7ee73ce8e34f6c0;

    // 0x1429b4ac4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t332;
    *(uint8_t*)0x7fff001fee1e = t333;
    *(uint8_t*)0x7fff001fee1d = t334;
    *(uint8_t*)0x7fff001fee1c = t335;
    *(uint8_t*)0x7fff001fee1b = t336;
    *(uint8_t*)0x7fff001fee1a = t337;
    *(uint8_t*)0x7fff001fee19 = t338;
    *(uint64_t*)0x7fff001fee18 = v2842;

    // 0x1429b4adc: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x1429b4b0b: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1429b4b16: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2961;

    // 0x1429b4b22: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t339;
    *(uint8_t*)0x7fff001fed2e = t340;
    *(uint8_t*)0x7fff001fed2d = t341;
    *(uint8_t*)0x7fff001fed2c = t342;
    *(uint8_t*)0x7fff001fed2b = t343;
    *(uint8_t*)0x7fff001fed2a = t344;
    *(uint8_t*)0x7fff001fed29 = t345;
    *(uint64_t*)0x7fff001fed28 = v2974;

    // 0x1429b4b2e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t346;
    *(uint8_t*)0x7fff001fed26 = t347;
    *(uint8_t*)0x7fff001fed25 = t348;
    *(uint8_t*)0x7fff001fed24 = t349;
    *(uint8_t*)0x7fff001fed23 = t350;
    *(uint8_t*)0x7fff001fed22 = t351;
    *(uint8_t*)0x7fff001fed21 = t352;
    *(uint64_t*)0x7fff001fed20 = v2987;

    // 0x1429b4b3d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t353;
    *(uint8_t*)0x7fff001fed1e = t354;
    *(uint8_t*)0x7fff001fed1d = t355;
    *(uint8_t*)0x7fff001fed1c = t356;
    *(uint8_t*)0x7fff001fed1b = t357;
    *(uint8_t*)0x7fff001fed1a = t358;
    *(uint8_t*)0x7fff001fed19 = t359;
    *(uint64_t*)0x7fff001fed18 = v3000;

    // 0x1429b4b4c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3013;

    // 0x1429b4b58: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3026;

    // 0x1429b4b67: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t360;
    *(uint8_t*)0x7fff001fed16 = t361;
    *(uint8_t*)0x7fff001fed15 = t362;
    *(uint8_t*)0x7fff001fed14 = t363;
    *(uint8_t*)0x7fff001fed13 = t364;
    *(uint8_t*)0x7fff001fed12 = t365;
    *(uint8_t*)0x7fff001fed11 = t366;
    *(uint64_t*)0x7fff001fed10 = v3039;

    // 0x1429b4b76: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t367;
    *(uint8_t*)0x7fff001fed0e = t368;
    *(uint8_t*)0x7fff001fed0d = t369;
    *(uint8_t*)0x7fff001fed0c = t370;
    *(uint8_t*)0x7fff001fed0b = t371;
    *(uint8_t*)0x7fff001fed0a = t372;
    *(uint8_t*)0x7fff001fed09 = t373;
    *(uint64_t*)0x7fff001fed08 = v3052;

    // 0x1429b4b87: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x1a7 = 0x0;
    *(uint8_t*)0x1a6 = 0x0;
    *(uint8_t*)0x1a5 = 0x0;
    *(uint8_t*)0x1a4 = 0x0;
    *(uint8_t*)0x1a3 = 0x0;
    *(uint8_t*)0x1a2 = 0x0;
    *(uint8_t*)0x1a1 = 0x0;
    *(uint64_t*)0x1a0 = v2792;

    // 0x1429b4c03: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3147;

    // 0x1429b4c79: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b4c86: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3357;

    // 0x1429b4c8a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t374;
    *(uint8_t*)0x7fff001fee0e = t375;
    *(uint8_t*)0x7fff001fee0d = t376;
    *(uint8_t*)0x7fff001fee0c = t377;
    *(uint8_t*)0x7fff001fee0b = t378;
    *(uint8_t*)0x7fff001fee0a = t379;
    *(uint8_t*)0x7fff001fee09 = t380;
    *(uint64_t*)0x7fff001fee08 = v3251;

    // 0x1429b4cad: cmp r12, r9
    *(bytes<0>*)<sym> = 0x689cb4fc43575b60;

    // 0x1429b4cc6: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3240;

    // 0x1429b4cfd: mov qword ptr [rsi + rcx], r15
    *(uint64_t*)0x7fff001fedd8 = v2792;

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
    *(uint8_t*)0x7fff001feda7 = t381;
    *(uint8_t*)0x7fff001feda6 = t382;
    *(uint8_t*)0x7fff001feda5 = t383;
    *(uint8_t*)0x7fff001feda4 = t384;
    *(uint8_t*)0x7fff001feda3 = t385;
    *(uint8_t*)0x7fff001feda2 = t386;
    *(uint8_t*)0x7fff001feda1 = t387;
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
    *(uint64_t*)0x7fff001fed38 = v4934;

    // 0x1429b519a: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4869;

    // 0x1429b51c3: mov qword ptr [rcx + rdi], rsi
    *(uint64_t*)0x7fff001fedd8 = v4589;

    // 0x1429b51d5: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v4865;

    // 0x1429b51ea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b51f1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5078;

    // 0x1429b5233: mov qword ptr [rbp - 0xf0], rcx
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
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
    *(uint64_t*)0x7fff001fee48 = v7725;

    // 0x1429b5af3: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
    *(uint64_t*)0x7fff001fee70 = v7877;

    // 0x1429b5b10: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t402;
    *(uint8_t*)0x7fff001feece = t403;
    *(uint8_t*)0x7fff001feecd = t404;
    *(uint8_t*)0x7fff001feecc = t405;
    *(uint8_t*)0x7fff001feecb = t406;
    *(uint8_t*)0x7fff001feeca = t407;
    *(uint8_t*)0x7fff001feec9 = t408;
    *(uint64_t*)0x7fff001feec8 = v7990;

    // 0x1429b5b91: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t409;
    *(uint8_t*)0x7fff001fef2e = t410;
    *(uint8_t*)0x7fff001fef2d = t411;
    *(uint8_t*)0x7fff001fef2c = t412;
    *(uint8_t*)0x7fff001fef2b = t413;
    *(uint8_t*)0x7fff001fef2a = t414;
    *(uint8_t*)0x7fff001fef29 = t415;
    *(uint64_t*)0x7fff001fef28 = v8161;

    // 0x1429b5beb: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v8281;

    // 0x1429b5c43: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
    *(uint64_t*)0x7fff001fefb0 = v8387;

    // 0x1429b5d4f: cmp r9, r8
    *(bytes<0>*)<sym> = t423;

    // 0x1429b5d52: adc edi, r10d
    *(bytes<0>*)<sym> = t424;

    // 0x1429b5da8: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8798;

    // 0x1429b5e19: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8905;

    // 0x1429b5e6d: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9006;

    // 0x1429b5e86: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v9035;

    // 0x1423b6ea3: push rbp
    *(uint8_t*)0x7fff001fee37 = t425;
    *(uint8_t*)0x7fff001fee36 = t426;
    *(uint8_t*)0x7fff001fee35 = t427;
    *(uint8_t*)0x7fff001fee34 = t428;
    *(uint8_t*)0x7fff001fee33 = t429;
    *(uint8_t*)0x7fff001fee32 = t430;
    *(uint8_t*)0x7fff001fee31 = t431;
    *(uint64_t*)0x7fff001fee30 = v9274;

    // 0x1423b6ecf: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe62eed4cbe2d1272;

    // 0x1423b6eed: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7059337cdba6d00;

    // 0x1423b6f00: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7059337cdba6cff;

    // 0x1423b6f06: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9371;

    // 0x1423b6f16: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9331;

    // 0x1423b6f47: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9450;

    // 0x1423b6f5b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x37;
    *(uint8_t*)0x7fff001fed46 = 0x8a;
    *(uint8_t*)0x7fff001fed45 = 0x38;
    *(uint8_t*)0x7fff001fed44 = 0x50;
    *(uint8_t*)0x7fff001fed43 = 0x57;
    *(uint8_t*)0x7fff001fed42 = 0xf1;
    *(uint8_t*)0x7fff001fed41 = 0x98;
    *(uint64_t*)0x7fff001fed40 = v9471;

    // 0x1423b6f98: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t432;
    *(uint8_t*)0x7fff001fed4e = t433;
    *(uint8_t*)0x7fff001fed4d = t434;
    *(uint8_t*)0x7fff001fed4c = t435;
    *(uint8_t*)0x7fff001fed4b = t436;
    *(uint8_t*)0x7fff001fed4a = t437;
    *(uint8_t*)0x7fff001fed49 = t438;
    *(uint64_t*)0x7fff001fed48 = v9534;

    // 0x1423b6fa7: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t439;
    *(uint8_t*)0x7fff001fed2e = t440;
    *(uint8_t*)0x7fff001fed2d = t441;
    *(uint8_t*)0x7fff001fed2c = t442;
    *(uint8_t*)0x7fff001fed2b = t443;
    *(uint8_t*)0x7fff001fed2a = t444;
    *(uint8_t*)0x7fff001fed29 = t445;
    *(uint64_t*)0x7fff001fed28 = v9553;

    // 0x1423b6fb4: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v9333;

    // 0x1423b6fbe: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v9593;

    // 0x1423b6fcc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4898800992346853;

    // 0x1423b6fcf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423b6fdf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4898800992346854;

    // 0x1423b706a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9769;

    // 0x1423b7075: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9796;

    // 0x1423b70e4: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b70ec: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b7117: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xc8;
    *(uint8_t*)0x7fff001fed66 = 0xe7;
    *(uint8_t*)0x7fff001fed65 = 0x6a;
    *(uint8_t*)0x7fff001fed64 = 0x46;
    *(uint8_t*)0x7fff001fed63 = 0x38;
    *(uint8_t*)0x7fff001fed62 = 0xf9;
    *(uint8_t*)0x7fff001fed61 = 0xbe;
    *(uint64_t*)0x7fff001fed60 = v10004;

    // 0x1423b7208: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x14;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v10303;

    // 0x1423b7212: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xec;
    *(uint8_t*)0x7fff001fed56 = 0x16;
    *(uint8_t*)0x7fff001fed55 = 0x43;
    *(uint8_t*)0x7fff001fed54 = 0xc9;
    *(uint8_t*)0x7fff001fed53 = 0xa0;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0x9a;
    *(uint64_t*)0x7fff001fed50 = v10322;

    // 0x1423b7268: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x90ae00e4585c9b18;

    // 0x1423b7278: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10438;

    // 0x1423b733d: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10666;

    // 0x1423b735b: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10114;

    // 0x1423b7393: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd42620e5affb12cd;

    // 0x1423b73c8: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10831;

    // 0x1423b74bb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11117;

    // 0x1423b74d6: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t446;
    *(uint8_t*)0x7fff001fed96 = t447;
    *(uint8_t*)0x7fff001fed95 = t448;
    *(uint8_t*)0x7fff001fed94 = t449;
    *(uint8_t*)0x7fff001fed93 = t450;
    *(uint8_t*)0x7fff001fed92 = t451;
    *(uint8_t*)0x7fff001fed91 = t452;
    *(uint64_t*)0x7fff001fed90 = v10955;

    // 0x1423b750f: cmp r9, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x1423b751b: movzx ecx, dl
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x1423b751e: and esi, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x1423b7523: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t457;
    *(uint8_t*)0x7fff001fedbe = t458;
    *(uint8_t*)0x7fff001fedbd = t459;
    *(uint8_t*)0x7fff001fedbc = t460;
    *(uint8_t*)0x7fff001fedbb = t461;
    *(uint8_t*)0x7fff001fedba = t462;
    *(uint8_t*)0x7fff001fedb9 = t463;
    *(uint64_t*)0x7fff001fedb8 = v11240;

    // 0x1423b755c: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x8a;
    *(uint8_t*)0x7fff001fede6 = 0xe0;
    *(uint8_t*)0x7fff001fede5 = 0x28;
    *(uint8_t*)0x7fff001fede4 = 0x7f;
    *(uint8_t*)0x7fff001fede3 = 0xee;
    *(uint8_t*)0x7fff001fede2 = 0xa;
    *(uint8_t*)0x7fff001fede1 = 0xa1;
    *(uint64_t*)0x7fff001fede0 = v10905;

    // 0x1423b7566: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x3b;
    *(uint8_t*)0x7fff001fedde = 0xde;
    *(uint8_t*)0x7fff001feddd = 0x87;
    *(uint8_t*)0x7fff001feddc = 0xd7;
    *(uint8_t*)0x7fff001feddb = 0x36;
    *(uint8_t*)0x7fff001fedda = 0x8e;
    *(uint8_t*)0x7fff001fedd9 = 0x1d;
    *(uint64_t*)0x7fff001fedd8 = v11134;

    // 0x1423b7663: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t464;
    *(uint8_t*)0x7fff001fedd6 = t465;
    *(uint8_t*)0x7fff001fedd5 = t466;
    *(uint8_t*)0x7fff001fedd4 = t467;
    *(uint8_t*)0x7fff001fedd3 = t468;
    *(uint8_t*)0x7fff001fedd2 = t469;
    *(uint8_t*)0x7fff001fedd1 = t470;
    *(uint64_t*)0x7fff001fedd0 = v11631;

    // 0x1423b7667: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xa1;
    *(uint8_t*)0x7fff001fee06 = 0x78;
    *(uint8_t*)0x7fff001fee05 = 0x2b;
    *(uint8_t*)0x7fff001fee04 = 0xd8;
    *(uint8_t*)0x7fff001fee03 = 0xb8;
    *(uint8_t*)0x7fff001fee02 = 0xd9;
    *(uint8_t*)0x7fff001fee01 = 0x79;
    *(uint64_t*)0x7fff001fee00 = v9301;

    // 0x1423b7697: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11697;

    // 0x1423b76a5: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v7924;

    // 0x1423b76ad: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x4e;
    *(uint8_t*)0x7fff001fedae = 0x66;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0xb3;
    *(uint8_t*)0x7fff001fedab = 0xa5;
    *(uint8_t*)0x7fff001fedaa = 0x59;
    *(uint8_t*)0x7fff001feda9 = 0x26;
    *(uint64_t*)0x7fff001feda8 = v11739;

    // 0x1423b76c1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t471;
    *(uint8_t*)0x7fff001fedb6 = t472;
    *(uint8_t*)0x7fff001fedb5 = t473;
    *(uint8_t*)0x7fff001fedb4 = t474;
    *(uint8_t*)0x7fff001fedb3 = t475;
    *(uint8_t*)0x7fff001fedb2 = t476;
    *(uint8_t*)0x7fff001fedb1 = t477;
    *(uint64_t*)0x7fff001fedb0 = v11754;

    // 0x1423b76cd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t478;
    *(uint8_t*)0x7fff001feda6 = t479;
    *(uint8_t*)0x7fff001feda5 = t480;
    *(uint8_t*)0x7fff001feda4 = t481;
    *(uint8_t*)0x7fff001feda3 = t482;
    *(uint8_t*)0x7fff001feda2 = t483;
    *(uint8_t*)0x7fff001feda1 = t484;
    *(uint64_t*)0x7fff001feda0 = v11767;

    // 0x1423b76dc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t485;
    *(uint8_t*)0x7fff001fee0e = t486;
    *(uint8_t*)0x7fff001fee0d = t487;
    *(uint8_t*)0x7fff001fee0c = t488;
    *(uint8_t*)0x7fff001fee0b = t489;
    *(uint8_t*)0x7fff001fee0a = t490;
    *(uint8_t*)0x7fff001fee09 = t491;
    *(uint64_t*)0x7fff001fee08 = v11780;

    // 0x1423b76e8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t492;
    *(uint8_t*)0x7fff001fed9e = t493;
    *(uint8_t*)0x7fff001fed9d = t494;
    *(uint8_t*)0x7fff001fed9c = t495;
    *(uint8_t*)0x7fff001fed9b = t496;
    *(uint8_t*)0x7fff001fed9a = t497;
    *(uint8_t*)0x7fff001fed99 = t498;
    *(uint64_t*)0x7fff001fed98 = v11793;

    // 0x1423b7701: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11810;

    // 0x1423b7717: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11827;

    // 0x1423b7753: mov qword ptr [r12 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11884;

    // 0x1423b779a: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11897;

    // 0x1423b77a4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t499;
    *(uint8_t*)0x7fff001fee1e = t500;
    *(uint8_t*)0x7fff001fee1d = t501;
    *(uint8_t*)0x7fff001fee1c = t502;
    *(uint8_t*)0x7fff001fee1b = t503;
    *(uint8_t*)0x7fff001fee1a = t504;
    *(uint8_t*)0x7fff001fee19 = t505;
    *(uint64_t*)0x7fff001fee18 = v12007;

    // 0x1423b7810: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t506;
    *(uint8_t*)0x7fff001fee46 = t507;
    *(uint8_t*)0x7fff001fee45 = t508;
    *(uint8_t*)0x7fff001fee44 = t509;
    *(uint8_t*)0x7fff001fee43 = t510;
    *(uint8_t*)0x7fff001fee42 = t511;
    *(uint8_t*)0x7fff001fee41 = t512;
    *(uint64_t*)0x7fff001fee40 = v12015;

    // 0x1423b7814: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v12175;

    // 0x1423b7848: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t520;
    *(uint8_t*)0x7fff001fee76 = t521;
    *(uint8_t*)0x7fff001fee75 = t522;
    *(uint8_t*)0x7fff001fee74 = t523;
    *(uint8_t*)0x7fff001fee73 = t524;
    *(uint8_t*)0x7fff001fee72 = t525;
    *(uint8_t*)0x7fff001fee71 = t526;
    *(uint64_t*)0x7fff001fee70 = v12251;

    // 0x1423b7876: cmp r15, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b7883: cmp r15, rdx
    *(bytes<0>*)<sym> = v12296;

    // 0x1423b78a1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t527;
    *(uint8_t*)0x7fff001fef2e = t528;
    *(uint8_t*)0x7fff001fef2d = t529;
    *(uint8_t*)0x7fff001fef2c = t530;
    *(uint8_t*)0x7fff001fef2b = t531;
    *(uint8_t*)0x7fff001fef2a = t532;
    *(uint8_t*)0x7fff001fef29 = t533;
    *(uint64_t*)0x7fff001fef28 = v12387;

    // 0x1423b78d5: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t534;
    *(uint8_t*)0x7fff001fef36 = t535;
    *(uint8_t*)0x7fff001fef35 = t536;
    *(uint8_t*)0x7fff001fef34 = t537;
    *(uint8_t*)0x7fff001fef33 = t538;
    *(uint8_t*)0x7fff001fef32 = t539;
    *(uint8_t*)0x7fff001fef31 = t540;
    *(uint64_t*)0x7fff001fef30 = v12454;

    // 0x1423b78eb: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t541;
    *(uint8_t*)0x7fff001fef3e = t542;
    *(uint8_t*)0x7fff001fef3d = t543;
    *(uint8_t*)0x7fff001fef3c = t544;
    *(uint8_t*)0x7fff001fef3b = t545;
    *(uint8_t*)0x7fff001fef3a = t546;
    *(uint8_t*)0x7fff001fef39 = t547;
    *(uint64_t*)0x7fff001fef38 = v12479;

    // 0x1423b792c: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t548;
    *(uint8_t*)0x7fff001fef46 = t549;
    *(uint8_t*)0x7fff001fef45 = t550;
    *(uint8_t*)0x7fff001fef44 = t551;
    *(uint8_t*)0x7fff001fef43 = t552;
    *(uint8_t*)0x7fff001fef42 = t553;
    *(uint8_t*)0x7fff001fef41 = t554;
    *(uint64_t*)0x7fff001fef40 = v12541;

    // 0x1423b7951: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t555;
    *(uint8_t*)0x7fff001fef96 = t556;
    *(uint8_t*)0x7fff001fef95 = t557;
    *(uint8_t*)0x7fff001fef94 = t558;
    *(uint8_t*)0x7fff001fef93 = t559;
    *(uint8_t*)0x7fff001fef92 = t560;
    *(uint8_t*)0x7fff001fef91 = t561;
    *(uint64_t*)0x7fff001fef90 = v12574;

    // 0x1423b7975: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t562;
    *(uint8_t*)0x7fff001fef9e = t563;
    *(uint8_t*)0x7fff001fef9d = t564;
    *(uint8_t*)0x7fff001fef9c = t565;
    *(uint8_t*)0x7fff001fef9b = t566;
    *(uint8_t*)0x7fff001fef9a = t567;
    *(uint8_t*)0x7fff001fef99 = t568;
    *(uint64_t*)0x7fff001fef98 = v12605;

    // 0x1423b7992: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v12640;

    // 0x1423b79fb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12749;

    // 0x1423b7a0d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12768;

    // 0x1423b7a1f: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v12781;

    // 0x1423b7a3b: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v12804;

    // 0x140411b47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x140411b4c;

    // 0x140411b54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x140411b58;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t576;
    *(uint8_t*)0x7fff001feff6 = t577;
    *(uint8_t*)0x7fff001feff5 = t578;
    *(uint8_t*)0x7fff001feff4 = t579;
    *(uint8_t*)0x7fff001feff3 = t580;
    *(uint8_t*)0x7fff001feff2 = t581;
    *(uint8_t*)0x7fff001feff1 = t582;
    *(uint64_t*)0x7fff001feff0 = v13071;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t583;
    *(uint8_t*)0x7fff001fefee = t584;
    *(uint8_t*)0x7fff001fefed = t585;
    *(uint8_t*)0x7fff001fefec = t586;
    *(uint8_t*)0x7fff001fefeb = t587;
    *(uint8_t*)0x7fff001fefea = t588;
    *(uint8_t*)0x7fff001fefe9 = t589;
    *(uint64_t*)0x7fff001fefe8 = v13079;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t590;
    *(uint8_t*)0x7fff001fefe6 = t591;
    *(uint8_t*)0x7fff001fefe5 = t592;
    *(uint8_t*)0x7fff001fefe4 = t593;
    *(uint8_t*)0x7fff001fefe3 = t594;
    *(uint8_t*)0x7fff001fefe2 = t595;
    *(uint8_t*)0x7fff001fefe1 = t596;
    *(uint64_t*)0x7fff001fefe0 = v13111;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint8_t*)0x7fff001fefdb = t601;
    *(uint8_t*)0x7fff001fefda = t602;
    *(uint8_t*)0x7fff001fefd9 = t603;
    *(uint64_t*)0x7fff001fefd8 = v13109;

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
    *(uint8_t*)0x7fff001fefa7 = t604;
    *(uint8_t*)0x7fff001fefa6 = t605;
    *(uint8_t*)0x7fff001fefa5 = t606;
    *(uint8_t*)0x7fff001fefa4 = t607;
    *(uint8_t*)0x7fff001fefa3 = t608;
    *(uint8_t*)0x7fff001fefa2 = t609;
    *(uint8_t*)0x7fff001fefa1 = t610;
    *(uint64_t*)0x7fff001fefa0 = v13193;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t611;
    *(uint8_t*)0x7fff001fef9e = t612;
    *(uint8_t*)0x7fff001fef9d = t613;
    *(uint8_t*)0x7fff001fef9c = t614;
    *(uint8_t*)0x7fff001fef9b = t615;
    *(uint8_t*)0x7fff001fef9a = t616;
    *(uint8_t*)0x7fff001fef99 = t617;
    *(uint64_t*)0x7fff001fef98 = v13230;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t618;
    *(uint8_t*)0x7fff001fef96 = t619;
    *(uint8_t*)0x7fff001fef95 = t620;
    *(uint8_t*)0x7fff001fef94 = t621;
    *(uint8_t*)0x7fff001fef93 = t622;
    *(uint8_t*)0x7fff001fef92 = t623;
    *(uint8_t*)0x7fff001fef91 = t624;
    *(uint64_t*)0x7fff001fef90 = v13243;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t625;
```
