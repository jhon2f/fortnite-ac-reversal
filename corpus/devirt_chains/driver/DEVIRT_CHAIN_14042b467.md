# Devirtualized pseudocode — chain driver_14042b467

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042b467` |
| seed | `0x66bd874f49778a1a` |
| insns_emulated | `4000` |
| expected_insns | `1875` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbd7345abcfe068e1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1758 |
| raw mem_writes | 5940 |
| stmts after lifting | 3780 |
| constant-only writes before fold | 2495 |
| constant-only writes after fold  | 2495 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1612 |
| CSE duplicate RHS avoided | 106 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.71 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff058
   rdx = 0x6
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbd7345abcfe068e3
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = zext<?>(v4100)
    t3 = (v4060 * v4101)
    t4 = (v4090 + v4108)
    t5 = (v4153 * v4101)
    t6 = (v4179 + v4187)
    t7 = (v4218 * v4101)
    t8 = (v4236 + v4244)
    t9 = (v4328 * v4101)
   t10 = (v4340 + v4336)
   t11 = (v4348 - v4356)
   t12 = (v4368 + v4360)
   t13 = (v4426 - v4419)
   t14 = (v4436 + v4428)
   t15 = (v4530 * v3131)
   t16 = (v4532 + v4557)
   t17 = (v5616 >> 0x2)
   t18 = zext<?>(v5625)
   t19 = zext<?>(v5718)
   t20 = zext<?>(v5726)
   t21 = zext<?>(v5738)
   t22 = zext<?>(v5746)
   t23 = zext<?>(v5755)
   t24 = zext<?>(v5764)
   t25 = zext<?>(v5767)
   t26 = zext<?>(v5776)
   t27 = zext<?>(v5783)
   t28 = zext<?>(v5791)
   t29 = zext<?>(v5799)
   t30 = zext<?>(v5816)
   t31 = zext<?>(v5826)
   t32 = zext<?>(v5870)
   t33 = concat(0x0, ((v5902 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v5937)
   t35 = zext<?>(v5945)
   t36 = zext<?>(v5959)
   t37 = zext<?>(v5968)
   t38 = concat(0x0, (((~(v5985) & ~(v5989)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5995)
   t40 = zext<?>(v6006)
   t41 = zext<?>(v6015)
   t42 = zext<?>(v6026)
   t43 = zext<?>(v6034)
   t44 = zext<?>(v6066)
   t45 = zext<?>(v6099)
   t46 = zext<?>(v6107)
   t47 = concat(0x0, ((v6194 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v6198)
   t49 = concat(0x0, ((v6217 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v6225)
   t51 = zext<?>(v6304)
   t52 = zext<?>(v6312)
   t53 = zext<?>(v6315)
   t54 = concat(0x0, (((~(v6332) & ~(v6336)) == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v6357)
   t56 = zext<?>(v6365)
   t57 = concat(0x0, ((v6386 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v6390)
   t59 = zext<?>(v6398)
   t60 = zext<?>(v6406)
   t61 = zext<?>(v6415)
   t62 = zext<?>(v6424)
   t63 = zext<?>(v6558)
   t64 = zext<?>(v6581)
   t65 = zext<?>(v7646)
   t66 = (v7857 * v4101)
   t67 = (v7869 + v7865)
   t68 = (v7899 + v7891)
   t69 = concat(extract<63:8>(v9127), 0x0)
   t70 = (v9260 - v9262)
   t71 = -(v9262)
   t72 = (v9423 - v9414)
   t73 = (v9425 + v9433)
   t74 = (v9451 - v9414)
   t75 = (v9459 + v9433)
   t76 = (v9555 * v9557)
   t77 = (v9660 - v9653)
   t78 = (v9662 + v9670)
   t79 = (v9686 & v9684)
   t80 = (v9641 & v9684)
   t81 = (v9630 >> 0x29)
   t82 = zext<?>(v9718)
   t83 = zext<?>(v9734)
   t84 = zext<?>(v9758)
   t85 = (v9759 << 0x29)
   t86 = (v9767 + v9670)
   t87 = (v9774 + v9790)
   t88 = zext<?>(v10322)
   t89 = zext<?>(v10332)
   t90 = zext<?>(v10341)
   t91 = zext<?>(v10352)
   t92 = zext<?>(v10426)
   t93 = zext<?>(v10563)
   t94 = zext<?>(v10608)
   t95 = zext<?>(v10623)
   t96 = zext<?>(v10638)
   t97 = zext<?>(v10879)
   t98 = zext<?>(v11762)
   t99 = concat(0x0, (((~(v11790) & ~(v11794)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v11843)
  t101 = zext<?>(v11939)
  t102 = zext<?>(v11942)
  t103 = zext<?>(v11951)
  t104 = zext<?>(v11960)
  t105 = (v11961 << 0x18)
  t106 = (v11976 | v11969)
  t107 = (v11985 & v11978)
  t108 = (v12012 * v12005)
  t109 = (v12074 - v12066)
  t110 = (v12076 + v12097)
  t111 = (v12341 >> 0x2)
  t112 = (v12350 * v12343)
  t113 = (v12356 * v12343)
  t114 = (v12358 + v12339)
  t115 = (v12377 + v12352)
  t116 = (v12955 * v12953)
  t117 = (v12961 >> 0x20)
  t118 = (v12970 >> 0x3c)
  t119 = (v12963 >> (zext<64>(extract<7:0>(v12972)) & 0x3f))
  t120 = (v12979 ^ v12957)
  t121 = (v12986 * v12953)
  t122 = (v12993 ^ v12947)
  t123 = (v12951 * v12997)
  t124 = -(v13004)
  t125 = zext<?>(v13027)
  t126 = zext<?>(v13032)
  t127 = zext<?>(v13060)
  t128 = concat(extract<63:8>(v13061), (extract<7:0>(v13060) ^ 0x89))
  t129 = zext<?>(v13072)
  t130 = zext<?>(v13080)
  t131 = concat(extract<63:8>(v13081), (extract<7:0>(v13080) ^ 0xd9))
  t132 = concat(extract<63:8>(v13081), ((extract<7:0>(v13080) ^ 0xd9) & extract<7:0>(v13072)))
  t133 = (v12949 * v12997)
  t134 = -(v13099)
  t135 = (v13131 * v12997)
  t136 = (v12947 ^ v13137)
  t137 = (v13139 ^ v13133)
  t138 = (v13153 * v12997)
  t139 = (v13159 - v13155)
  t140 = extract<63:56>(v2048)
  t141 = extract<55:48>(v2048)
  t142 = extract<47:40>(v2048)
  t143 = extract<39:32>(v2048)
  t144 = extract<31:24>(v2048)
  t145 = extract<23:16>(v2048)
  t146 = extract<15:8>(v2048)
  t147 = extract<63:56>(v2050)
  t148 = extract<55:48>(v2050)
  t149 = extract<47:40>(v2050)
  t150 = extract<39:32>(v2050)
  t151 = extract<31:24>(v2050)
  t152 = extract<23:16>(v2050)
  t153 = extract<15:8>(v2050)
  t154 = extract<63:56>(v2054)
  t155 = extract<55:48>(v2054)
  t156 = extract<47:40>(v2054)
  t157 = extract<39:32>(v2054)
  t158 = extract<31:24>(v2054)
  t159 = extract<23:16>(v2054)
  t160 = extract<15:8>(v2054)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2053)
  t183 = extract<55:48>(v2053)
  t184 = extract<47:40>(v2053)
  t185 = extract<39:32>(v2053)
  t186 = extract<31:24>(v2053)
  t187 = extract<23:16>(v2053)
  t188 = extract<15:8>(v2053)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2057)
  t197 = extract<55:48>(v2057)
  t198 = extract<47:40>(v2057)
  t199 = extract<39:32>(v2057)
  t200 = extract<31:24>(v2057)
  t201 = extract<23:16>(v2057)
  t202 = extract<15:8>(v2057)
  t203 = extract<63:56>(v2403)
  t204 = extract<55:48>(v2403)
  t205 = extract<47:40>(v2403)
  t206 = extract<39:32>(v2403)
  t207 = extract<31:24>(v2403)
  t208 = extract<23:16>(v2403)
  t209 = extract<15:8>(v2403)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2049)
  t218 = extract<55:48>(v2049)
  t219 = extract<47:40>(v2049)
  t220 = extract<39:32>(v2049)
  t221 = extract<31:24>(v2049)
  t222 = extract<23:16>(v2049)
  t223 = extract<15:8>(v2049)
  t224 = extract<63:56>(v2807)
  t225 = extract<55:48>(v2807)
  t226 = extract<47:40>(v2807)
  t227 = extract<39:32>(v2807)
  t228 = extract<31:24>(v2807)
  t229 = extract<23:16>(v2807)
  t230 = extract<15:8>(v2807)
  t231 = extract<63:56>(v3001)
  t232 = extract<55:48>(v3001)
  t233 = extract<47:40>(v3001)
  t234 = extract<39:32>(v3001)
  t235 = extract<31:24>(v3001)
  t236 = extract<23:16>(v3001)
  t237 = extract<15:8>(v3001)
  t238 = extract<63:56>(v3027)
  t239 = extract<55:48>(v3027)
  t240 = extract<47:40>(v3027)
  t241 = extract<39:32>(v3027)
  t242 = extract<31:24>(v3027)
  t243 = extract<23:16>(v3027)
  t244 = extract<15:8>(v3027)
  t245 = extract<63:56>(v3053)
  t246 = extract<55:48>(v3053)
  t247 = extract<47:40>(v3053)
  t248 = extract<39:32>(v3053)
  t249 = extract<31:24>(v3053)
  t250 = extract<23:16>(v3053)
  t251 = extract<15:8>(v3053)
  t252 = extract<63:56>(v3066)
  t253 = extract<55:48>(v3066)
  t254 = extract<47:40>(v3066)
  t255 = extract<39:32>(v3066)
  t256 = extract<31:24>(v3066)
  t257 = extract<23:16>(v3066)
  t258 = extract<15:8>(v3066)
  t259 = extract<63:56>(v3079)
  t260 = extract<55:48>(v3079)
  t261 = extract<47:40>(v3079)
  t262 = extract<39:32>(v3079)
  t263 = extract<31:24>(v3079)
  t264 = extract<23:16>(v3079)
  t265 = extract<15:8>(v3079)
  t266 = extract<63:56>(v3092)
  t267 = extract<55:48>(v3092)
  t268 = extract<47:40>(v3092)
  t269 = extract<39:32>(v3092)
  t270 = extract<31:24>(v3092)
  t271 = extract<23:16>(v3092)
  t272 = extract<15:8>(v3092)
  t273 = extract<63:56>(v3105)
  t274 = extract<55:48>(v3105)
  t275 = extract<47:40>(v3105)
  t276 = extract<39:32>(v3105)
  t277 = extract<31:24>(v3105)
  t278 = extract<23:16>(v3105)
  t279 = extract<15:8>(v3105)
  t280 = extract<63:56>(v3118)
  t281 = extract<55:48>(v3118)
  t282 = extract<47:40>(v3118)
  t283 = extract<39:32>(v3118)
  t284 = extract<31:24>(v3118)
  t285 = extract<23:16>(v3118)
  t286 = extract<15:8>(v3118)
  t287 = extract<63:56>(v3131)
  t288 = extract<55:48>(v3131)
  t289 = extract<47:40>(v3131)
  t290 = extract<39:32>(v3131)
  t291 = extract<31:24>(v3131)
  t292 = extract<23:16>(v3131)
  t293 = extract<15:8>(v3131)
  t294 = (extract<31:0>(v4098) >> 0x1f)
  t295 = extract<63:56>(v4101)
  t296 = extract<55:48>(v4101)
  t297 = extract<47:40>(v4101)
  t298 = extract<39:32>(v4101)
  t299 = extract<31:24>(v4100)
  t300 = extract<23:16>(v4100)
  t301 = extract<15:8>(v4100)
  t302 = (extract<31:0>(v5618) * 0xacb722e7)
  t303 = extract<63:56>(v5626)
  t304 = extract<55:48>(v5626)
  t305 = extract<47:40>(v5626)
  t306 = extract<39:32>(v5626)
  t307 = extract<31:24>(v5625)
  t308 = extract<23:16>(v5625)
  t309 = extract<15:8>(v5625)
  t310 = (v5625 & 0x7ff)
  t311 = (v5625 & 0x1f5)
  t312 = (v5738 + v5738)
  t313 = -(v5746)
  t314 = extract<31:0>((v5655 + v5756))
  t315 = (v5764 + 0x1f5)
  t316 = extract<31:0>((v5655 + v5734))
  t317 = (v5776 & 0x7ff)
  t318 = (v5767 & 0x7ff)
  t319 = (v5625 >> 0xb)
  t320 = (v5816 & 0x7ff)
  t321 = extract<31:24>(v5870)
  t322 = extract<23:16>(v5870)
  t323 = extract<15:8>(v5870)
  t324 = (v5791 - 0x1f5)
  t325 = extract<31:0>((v5927 + v5908))
  t326 = extract<63:56>(v5946)
  t327 = extract<55:48>(v5946)
  t328 = extract<47:40>(v5946)
  t329 = extract<39:32>(v5946)
  t330 = extract<31:24>((v5927 + v5908))
  t331 = extract<23:16>((v5927 + v5908))
  t332 = extract<15:8>((v5927 + v5908))
  t333 = (v5816 + v5816)
  t334 = (v5959 & 0x46e)
  t335 = (extract<15:0>(v5799) - extract<15:0>(v5791))
  t336 = (0x637 + v5945)
  t337 = (v5995 - extract<31:0>(v5991))
  t338 = (v6006 - v5968)
  t339 = (v6015 << 0xb)
  t340 = (v6026 | v5799)
  t341 = extract<63:56>(v6035)
  t342 = extract<55:48>(v6035)
  t343 = extract<47:40>(v6035)
  t344 = extract<39:32>(v6035)
  t345 = extract<31:24>(v6034)
  t346 = extract<23:16>(v6034)
  t347 = extract<15:8>(v6034)
  t348 = (v5625 >> 0x16)
  t349 = (v5995 & 0x7ff)
  t350 = (v6015 & 0x7ff)
  t351 = (extract<31:0>((v5927 + v5908)) & 0x7ff)
  t352 = (extract<31:0>(v6196) & extract<31:0>(v5908))
  t353 = (v6099 - 0x637)
  t354 = (extract<31:0>(v6223) | v6198)
  t355 = (v5937 >> 0xa)
  t356 = extract<31:0>((v6305 + (v6296 * 0x2)))
  t357 = (v6312 & 0xb7)
  t358 = (extract<15:0>(v6107) - extract<15:0>(v6099))
  t359 = (v5968 | extract<31:0>(v5991))
  t360 = -(v6357)
  t361 = (v6365 & 0x7ff)
  t362 = (extract<31:0>(v6388) & extract<31:0>(v5991))
  t363 = (v6390 | extract<31:0>(v6338))
  t364 = (v6398 + v6315)
  t365 = (v6066 + v6225)
  t366 = (v6415 - v6406)
  t367 = (v6424 << 0x16)
  t368 = extract<63:56>(v6559)
  t369 = extract<55:48>(v6559)
  t370 = extract<47:40>(v6559)
  t371 = extract<39:32>(v6559)
  t372 = extract<31:24>(v6558)
  t373 = extract<23:16>(v6558)
  t374 = extract<15:8>(v6558)
  t375 = (v6034 & 0x3fffff)
  t376 = extract<63:56>(v6582)
  t377 = extract<55:48>(v6582)
  t378 = extract<47:40>(v6582)
  t379 = extract<39:32>(v6582)
  t380 = extract<31:24>(v6581)
  t381 = extract<23:16>(v6581)
  t382 = extract<15:8>(v6581)
  t383 = extract<31:0>((0xffffffff96c00000 + (v7644 + v7642)))
  t384 = extract<31:24>((0xffffffff96c00000 + (v7644 + v7642)))
  t385 = extract<23:16>((0xffffffff96c00000 + (v7644 + v7642)))
  t386 = extract<15:8>((0xffffffff96c00000 + (v7644 + v7642)))
  t387 = extract<63:56>(v9393)
  t388 = extract<55:48>(v9393)
  t389 = extract<47:40>(v9393)
  t390 = extract<39:32>(v9393)
  t391 = extract<31:24>(v9393)
  t392 = extract<23:16>(v9393)
  t393 = extract<15:8>(v9393)
  t394 = extract<63:56>(v9578)
  t395 = extract<55:48>(v9578)
  t396 = extract<47:40>(v9578)
  t397 = extract<39:32>(v9578)
  t398 = extract<31:24>(v9578)
  t399 = extract<23:16>(v9578)
  t400 = extract<15:8>(v9578)
  t401 = extract<31:0>(v9702)
  t402 = (v9695 - v9688)
  t403 = (extract<31:0>(v9702) + zext<?>(v9728))
  t404 = (v9734 - (v9718 + zext<?>(v9752)))
  t405 = (v5625 & 0x46e162)
  t406 = (v5625 + 0x46e162)
  t407 = (v10322 + v10322)
  t408 = (v10332 - v10341)
  t409 = (v5625 & 0xffffff)
  t410 = extract<31:24>(v10426)
  t411 = extract<23:16>(v10426)
  t412 = extract<15:8>(v10426)
  t413 = extract<7:0>(v10426)
  t414 = extract<31:24>(v10563)
  t415 = extract<23:16>(v10563)
  t416 = extract<15:8>(v10563)
  t417 = extract<7:0>(v10563)
  t418 = extract<31:24>(v10608)
  t419 = extract<23:16>(v10608)
  t420 = extract<15:8>(v10608)
  t421 = extract<7:0>(v10608)
  t422 = (v10332 & 0xffffff)
  t423 = extract<31:24>(v10623)
  t424 = extract<23:16>(v10623)
  t425 = extract<15:8>(v10623)
  t426 = extract<7:0>(v10623)
  t427 = (v10352 & 0xffffff)
  t428 = extract<63:56>(v10639)
  t429 = extract<55:48>(v10639)
  t430 = extract<47:40>(v10639)
  t431 = extract<39:32>(v10639)
  t432 = extract<31:24>(v10638)
  t433 = extract<23:16>(v10638)
  t434 = extract<15:8>(v10638)
  t435 = (v5625 >> 0x18)
  t436 = (v5625 >> 0x17)
  t437 = (v10638 - v10623)
  t438 = (v10879 & 0xb3)
  t439 = (v10623 - v10608)
  t440 = extract<63:56>(v11874)
  t441 = extract<55:48>(v11874)
  t442 = extract<47:40>(v11874)
  t443 = extract<39:32>(v11874)
  t444 = extract<31:24>(v11874)
  t445 = extract<23:16>(v11874)
  t446 = extract<15:8>(v11874)
  t447 = extract<63:56>(v11900)
  t448 = extract<55:48>(v11900)
  t449 = extract<47:40>(v11900)
  t450 = extract<39:32>(v11900)
  t451 = extract<31:24>(v11900)
  t452 = extract<23:16>(v11900)
  t453 = extract<15:8>(v11900)
  t454 = extract<31:0>((v11796 + (v11844 * 0x2)))
  t455 = (v10879 + zext<?>(v11853))
  t456 = (v11942 - v11939)
  t457 = (v11951 + 0xb3)
  t458 = extract<63:56>(v12099)
  t459 = extract<55:48>(v12099)
  t460 = extract<47:40>(v12099)
  t461 = extract<39:32>(v12099)
  t462 = extract<31:24>(v12099)
  t463 = extract<23:16>(v12099)
  t464 = extract<15:8>(v12099)
  t465 = extract<63:56>(v12381)
  t466 = extract<55:48>(v12381)
  t467 = extract<47:40>(v12381)
  t468 = extract<39:32>(v12381)
  t469 = extract<31:24>(v12381)
  t470 = extract<23:16>(v12381)
  t471 = extract<15:8>(v12381)
  t472 = extract<63:56>(v12443)
  t473 = extract<55:48>(v12443)
  t474 = extract<47:40>(v12443)
  t475 = extract<39:32>(v12443)
  t476 = extract<31:24>(v12443)
  t477 = extract<23:16>(v12443)
  t478 = extract<15:8>(v12443)
  t479 = extract<63:56>(v12819)
  t480 = extract<55:48>(v12819)
  t481 = extract<47:40>(v12819)
  t482 = extract<39:32>(v12819)
  t483 = extract<31:24>(v12819)
  t484 = extract<23:16>(v12819)
  t485 = extract<15:8>(v12819)
  t486 = extract<63:56>(v12827)
  t487 = extract<55:48>(v12827)
  t488 = extract<47:40>(v12827)
  t489 = extract<39:32>(v12827)
  t490 = extract<31:24>(v12827)
  t491 = extract<23:16>(v12827)
  t492 = extract<15:8>(v12827)
  t493 = extract<63:56>(v12859)
  t494 = extract<55:48>(v12859)
  t495 = extract<47:40>(v12859)
  t496 = extract<39:32>(v12859)
  t497 = extract<31:24>(v12859)
  t498 = extract<23:16>(v12859)
  t499 = extract<15:8>(v12859)
  t500 = extract<63:56>(v12849)
  t501 = extract<55:48>(v12849)
  t502 = extract<47:40>(v12849)
  t503 = extract<39:32>(v12849)
  t504 = extract<31:24>(v12849)
  t505 = extract<23:16>(v12849)
  t506 = extract<15:8>(v12849)
  t507 = extract<63:56>(v12857)
  t508 = extract<55:48>(v12857)
  t509 = extract<47:40>(v12857)
  t510 = extract<39:32>(v12857)
  t511 = extract<31:24>(v12857)
  t512 = extract<23:16>(v12857)
  t513 = extract<15:8>(v12857)
  t514 = (extract<31:0>(v12997) * 0x1e0ff9bd)
  t515 = (v13027 ^ 0x85f60866)
  t516 = (extract<31:0>(v12997) * 0x2f)
  t517 = (0x340 >> (zext<32>((extract<7:0>(v13060) ^ 0x89)) & 0x1f))
  t518 = (extract<31:0>(v12997) * 0xffffffc8)
  t519 = ((extract<7:0>(v13080) ^ 0xd9) & extract<7:0>(v13072))
  t520 = extract<7:0>(v13155)
  t521 = (0x2 * extract<7:0>(v13155))
  t522 = (0x3 * extract<7:0>(v13155))
  t523 = (0x4 * extract<7:0>(v13155))
  t524 = (0x5 * extract<7:0>(v13155))
  t525 = (0x6 * extract<7:0>(v13155))
  t526 = (0x7 * extract<7:0>(v13155))
  t527 = (0x8 * extract<7:0>(v13155))
  t528 = (0x9 * extract<7:0>(v13155))
  t529 = (0xa * extract<7:0>(v13155))
  t530 = (0xb * extract<7:0>(v13155))
  t531 = (0xc * extract<7:0>(v13155))
  t532 = (0xd * extract<7:0>(v13155))
  t533 = (0xe * extract<7:0>(v13155))
  t534 = (0xf * extract<7:0>(v13155))
  t535 = (0x10 * extract<7:0>(v13155))
  t536 = (0x11 * extract<7:0>(v13155))
  t537 = (0x12 * extract<7:0>(v13155))
  t538 = (0x13 * extract<7:0>(v13155))
  t539 = (0x14 * extract<7:0>(v13155))
  t540 = (0x15 * extract<7:0>(v13155))
  t541 = (0x16 * extract<7:0>(v13155))
  t542 = (0x17 * extract<7:0>(v13155))
  t543 = (0x18 * extract<7:0>(v13155))
  t544 = (0x19 * extract<7:0>(v13155))
  t545 = (0x1a * extract<7:0>(v13155))
  t546 = (0x1b * extract<7:0>(v13155))
  t547 = (0x1c * extract<7:0>(v13155))
  t548 = (0x1d * extract<7:0>(v13155))
  t549 = (0x1e * extract<7:0>(v13155))
  t550 = (0x1f * extract<7:0>(v13155))
  t551 = (0x20 * extract<7:0>(v13155))
  t552 = (0x21 * extract<7:0>(v13155))
  t553 = (0x22 * extract<7:0>(v13155))
  t554 = (0x23 * extract<7:0>(v13155))
  t555 = (0x24 * extract<7:0>(v13155))
  t556 = (0x25 * extract<7:0>(v13155))
  t557 = (0x26 * extract<7:0>(v13155))
  t558 = (0x27 * extract<7:0>(v13155))
  t559 = (0x28 * extract<7:0>(v13155))
  t560 = (0x29 * extract<7:0>(v13155))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424f5b1d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d3ec9b: mov rbp, rsp
    rbp = v2770;

    // 0x141d3eca5: mov r13, r12
    r13 = v2673;

    // 0x141d3eca8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d3ecb3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d3ecbf: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141d3ecce: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141d3ecdd: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141d3ece8: mov rdx, rax
    rdx = v2848;

    // 0x141d3ed16: mov r9, rdx
    r9 = v2855;

    // 0x141d3ed59: sub rcx, rax
    rcx = v2973;

    // 0x141d3ed5c: add rax, rsi
    rax = v2866;

    // 0x141d3ed63: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x141d3ed76: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x141d3ed81: mov rdx, qword ptr [r13 + 0xa8]
    rdx = v2315;

    // 0x141d3ed8c: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x141d3ed9a: mov rdx, qword ptr [r13 + 0xf8]
    rdx = v2053;

    // 0x141d3eda8: mov rdx, qword ptr [r13 + 0x100]
    rdx = v2055;

    // 0x141d3edb3: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x141d3edc1: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x141d3edcc: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x141d3edda: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x141d3edf6: mov rsi, rcx
    rsi = v3144;

    // 0x141d3edf9: mov r8, rcx
    r8 = v3144;

    // 0x141d3edfc: xor rsi, rax
    rsi = v3146;

    // 0x141d3ee03: mov rdx, rsi
    rdx = v3159;

    // 0x141d3ee15: mov rdi, rsi
    rdi = v3159;

    // 0x141d3ee34: mov rsi, r8
    rsi = v3150;

    // 0x141d3ee37: mov r10, r8
    r10 = v3150;

    // 0x141d3ee3a: xor rsi, rax
    rsi = v3220;

    // 0x141d3ee41: mov rdx, rsi
    rdx = v3233;

    // 0x141d3ee48: mov r8, rsi
    r8 = v3233;

    // 0x141d3ee96: setne r15b
    r15 = t1;

    // 0x141d3eea4: mov r9, r10
    r9 = v3224;

    // 0x141d3eea7: mov rdi, r10
    rdi = v3224;

    // 0x141d3eeb1: xor r9, rsi
    r9 = v3344;

    // 0x141d3eeb8: mov rdx, r9
    rdx = v3368;

    // 0x141d3eebf: mov r10, r9
    r10 = v3368;

    // 0x141d3eeed: mov rsi, r8
    rsi = v3273;

    // 0x141d3ef0b: setne r15b
    r15 = t1;

    // 0x141d3ef19: xor rdi, r8
    rdi = v3480;

    // 0x141d3ef20: mov rdx, rdi
    rdx = v3489;

    // 0x141d3ef27: mov r10, rdi
    r10 = v3489;

    // 0x141d3ef69: imul rcx, rdx
    rcx = v3580;

    // 0x141d3ef6d: mov r10, rdx
    r10 = v3576;

    // 0x141d3ef80: mov r11, qword ptr [rbp - 0x18]
    r11 = v2958;

    // 0x141d3ef88: add rcx, rax
    rcx = v3606;

    // 0x141d3efbd: imul rdx, r10
    rdx = v3662;

    // 0x141d3efce: add rdx, rcx
    rdx = v3684;

    // 0x141d3f003: imul rdx, r10
    rdx = v3738;

    // 0x141d3f014: add rdx, rcx
    rdx = v3760;

    // 0x141d3f046: imul rdx, r10
    rdx = v3814;

    // 0x141d3f057: add rdx, rcx
    rdx = v3836;

    // 0x141d3f089: imul rdx, r10
    rdx = v3890;

    // 0x141d3f09a: add rdx, rcx
    rdx = v3912;

    // 0x141d3f0cc: imul rdx, r10
    rdx = v3966;

    // 0x141d3f0dd: add rdx, rcx
    rdx = v3988;

    // 0x141d3f101: mov rdx, rsi
    rdx = v3578;

    // 0x141d3f104: mov rdi, rsi
    rdi = v3578;

    // 0x141d3f107: mov rbx, qword ptr [rbp - 8]
    rbx = v3040;

    // 0x141d3f10e: mov rcx, rdx
    rcx = v4038;

    // 0x141d3f111: mov r9, rdx
    r9 = v4038;

    // 0x141d3f124: mov rcx, rbx
    rcx = v4036;

    // 0x141d3f12a: mov r14, r8
    r14 = v3588;

    // 0x141d3f13d: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v3092;

    // 0x141d3f144: shr r15d, 0x1f
    r15 = t2;

    // 0x141d3f148: imul rdx, r15
    rdx = t3;

    // 0x141d3f14c: add rax, rdx
    rax = t4;

    // 0x141d3f15c: mov rdx, rdi
    rdx = v4034;

    // 0x141d3f15f: mov r8, qword ptr [rbp - 0x158]
    r8 = v2820;

    // 0x141d3f169: mov rcx, rdx
    rcx = v4133;

    // 0x141d3f18f: imul rdi, r15
    rdi = t5;

    // 0x141d3f193: add rcx, rdi
    rcx = t6;

    // 0x141d3f1c3: imul rdi, r15
    rdi = t7;

    // 0x141d3f1ce: add rdx, rdi
    rdx = t8;

    // 0x141d3f1de: mov r8, r9
    r8 = v4048;

    // 0x141d3f1e5: mov rdi, r9
    rdi = v4048;

    // 0x141d3f215: imul r9, r15
    r9 = t9;

    // 0x141d3f21c: add rdi, r9
    rdi = t10;

    // 0x141d3f21f: imul rsi, r10
    rsi = v4301;

    // 0x141d3f223: sub rdi, rsi
    rdi = t11;

    // 0x141d3f230: add r8, rdi
    r8 = t12;

    // 0x141d3f23d: add r14, r8
    r14 = v4386;

    // 0x141d3f254: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3105;

    // 0x141d3f258: sub rdi, rsi
    rdi = t13;

    // 0x141d3f265: add r8, rdi
    r8 = t14;

    // 0x141d3f279: add rdi, r8
    rdi = v4448;

    // 0x141d3f2ac: mov r14, r11
    r14 = v3614;

    // 0x141d3f2c6: imul rax, qword ptr [rbp - 0x100]
    rax = t15;

    // 0x141d3f2e5: add rax, rcx
    rax = t16;

    // 0x141d3f2f7: sub rcx, rax
    rcx = v4557;

    // 0x141d3f2fa: add rcx, qword ptr [rdx + rdi]
    rcx = v4588;

    // 0x141d3f31f: mov r11, qword ptr [rbp - 0x30]
    r11 = v4048;

    // 0x141d3f32e: imul rcx, r10
    rcx = v4636;

    // 0x141d3f349: add rdx, rax
    rdx = v4696;

    // 0x141d3f375: imul rcx, r10
    rcx = v4757;

    // 0x141d3f389: add rdx, rax
    rdx = v4787;

    // 0x141d3f393: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3782;

    // 0x141d3f399: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3706;

    // 0x141d3f3a5: mov r9, rdx
    r9 = v4818;

    // 0x141d3f406: mov r13, r9
    r13 = v4833;

    // 0x141d3f489: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3706;

    // 0x141d3f52b: mov rdi, rax
    rdi = v5499;

    // 0x141d3f538: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2846;

    // 0x141d3f54f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4048;

    // 0x141d3f556: imul rcx, qword ptr [rbp - 0x108]
    rcx = v5532;

    // 0x141d3f571: add rsi, rax
    rsi = v5568;

    // 0x141d3f587: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3066;

    // 0x141d3f58e: shr rdx, 2
    rdx = t17;

    // 0x141d3f592: imul edx, eax
    rdx = t18;

    // 0x141d3f595: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3858;

    // 0x141d3f59f: lea eax, [rcx + rdx]
    rax = t18;

    // 0x141d3f5a2: mov r10, rcx
    r10 = v5630;

    // 0x141d3f5a5: mov r9d, eax
    r9 = t18;

    // 0x141d3f5a8: sub eax, r8d
    rax = t18;

    // 0x141d3f5ab: sub eax, r8d
    rax = t18;

    // 0x141d3f5bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5182;

    // 0x141d3f5c7: mov ebx, edx
    rbx = t18;

    // 0x141d3f5c9: mov r11, rdx
    r11 = v5626;

    // 0x141d3f5d0: and ebx, r15d
    rbx = t19;

    // 0x141d3f5d3: and r9d, r15d
    r9 = t20;

    // 0x141d3f5db: mov ecx, eax
    rcx = t18;

    // 0x141d3f5dd: and ecx, esi
    rcx = t21;

    // 0x141d3f5df: add ecx, ecx
    rcx = t22;

    // 0x141d3f5e1: neg ecx
    rcx = t23;

    // 0x141d3f5e3: lea r15d, [rax + rcx]
    r15 = t24;

    // 0x141d3f5e7: add r15d, 0x1f5
    r15 = t25;

    // 0x141d3f5ee: lea edi, [rax + rsi]
    rdi = t26;

    // 0x141d3f5f1: mov r14d, eax
    r14 = t18;

    // 0x141d3f5f9: and r14d, eax
    r14 = t27;

    // 0x141d3f5fc: and edi, eax
    rdi = t28;

    // 0x141d3f5fe: and r15d, eax
    r15 = t29;

    // 0x141d3f607: shr r11d, 0xb
    r11 = t30;

    // 0x141d3f60b: lea r12d, [rcx + r11]
    r12 = t30;

    // 0x141d3f60f: and r11d, eax
    r11 = t31;

    // 0x141d3f622: add r12d, edx
    r12 = t30;

    // 0x141d3f625: mov ebx, r12d
    rbx = t30;

    // 0x141d3f628: and ebx, eax
    rbx = t32;

    // 0x141d3f62d: sub r12d, r13d
    r12 = t30;

    // 0x141d3f635: setb r10b
    r10 = t33;

    // 0x141d3f642: sub r12d, ebx
    r12 = t30;

    // 0x141d3f645: mov esi, r12d
    rsi = t30;

    // 0x141d3f648: and esi, eax
    rsi = t34;

    // 0x141d3f64a: lea r9d, [r12 + r10]
    r9 = t35;

    // 0x141d3f655: add r12d, r12d
    r12 = t36;

    // 0x141d3f658: and r12d, 0x46e
    r12 = t37;

    // 0x141d3f666: seta r14b
    r14 = t38;

    // 0x141d3f66f: add eax, r9d
    rax = t39;

    // 0x141d3f672: mov r9d, eax
    r9 = t39;

    // 0x141d3f675: sub eax, r14d
    rax = t40;

    // 0x141d3f678: sub eax, r12d
    rax = t41;

    // 0x141d3f67b: mov edi, eax
    rdi = t41;

    // 0x141d3f67d: shl eax, 0xb
    rax = t42;

    // 0x141d3f680: or eax, r15d
    rax = t43;

    // 0x141d3f687: mov rax, qword ptr [rbp - 0x78]
    rax = v3858;

    // 0x141d3f692: mov rax, qword ptr [rbp - 0x80]
    rax = v5626;

    // 0x141d3f696: shr eax, 0x16
    rax = t44;

    // 0x141d3f699: add eax, r15d
    rax = t44;

    // 0x141d3f6a0: sub eax, r8d
    rax = t44;

    // 0x141d3f6a9: and r9d, r8d
    r9 = t45;

    // 0x141d3f6ac: and edi, r8d
    rdi = t46;

    // 0x141d3f6af: mov r15d, edi
    r15 = t46;

    // 0x141d3f6b5: mov edi, dword ptr [rbp - 0x38]
    rdi = t32;

    // 0x141d3f6d5: add r11d, eax
    r11 = t44;

    // 0x141d3f6e4: sete cl
    rcx = t47;

    // 0x141d3f6e7: and ecx, r10d
    rcx = t48;

    // 0x141d3f6f4: setb al
    rax = t49;

    // 0x141d3f6f7: or eax, ecx
    rax = t50;

    // 0x141d3f717: sub r11d, edx
    r11 = t44;

    // 0x141d3f71a: shr esi, 0xa
    rsi = t51;

    // 0x141d3f71d: lea ecx, [rsi + r11*2]
    rcx = t52;

    // 0x141d3f721: and ecx, 0xb7
    rcx = t53;

    // 0x141d3f72d: seta dl
    rdx = t54;

    // 0x141d3f73a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4398;

    // 0x141d3f741: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4460;

    // 0x141d3f74c: or r12d, r14d
    r12 = t55;

    // 0x141d3f74f: neg r12d
    r12 = t56;

    // 0x141d3f75b: sete sil
    rsi = t57;

    // 0x141d3f75f: and esi, r14d
    rsi = t58;

    // 0x141d3f762: or esi, edx
    rsi = t59;

    // 0x141d3f764: add esi, ecx
    rsi = t60;

    // 0x141d3f766: add r11d, eax
    r11 = t61;

    // 0x141d3f769: sub r11d, esi
    r11 = t62;

    // 0x141d3f78a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4048;

    // 0x141d3f791: imul rcx, qword ptr [rbp - 0x108]
    rcx = v6454;

    // 0x141d3f7ac: add rdx, rax
    rdx = v6490;

    // 0x141d3f7b6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3934;

    // 0x141d3f7bc: mov rax, qword ptr [rbp - 0x88]
    rax = v3630;

    // 0x141d3f7c9: mov rdx, rcx
    rdx = v6521;

    // 0x141d3f7cc: mov rdi, rax
    rdi = v6525;

    // 0x141d3f7d8: shl r11d, 0x16
    r11 = t63;

    // 0x141d3f7e3: mov rax, qword ptr [rbp - 0x68]
    rax = v6035;

    // 0x141d3f7ec: and eax, ebx
    rax = t64;

    // 0x141d3f7f5: mov rbx, rdi
    rbx = v6538;

    // 0x141d3f88b: mov r12, qword ptr [rbp - 0x20]
    r12 = v4708;

    // 0x141d3f8ce: mov rax, qword ptr [rbp - 0x88]
    rax = v3630;

    // 0x141d3f8dc: mov rax, qword ptr [rbp - 0x70]
    rax = v3934;

    // 0x141d3f975: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2846;

    // 0x141d3f98c: mov r15, qword ptr [rbp - 0x30]
    r15 = v4048;

    // 0x141d3f998: imul rcx, qword ptr [rbp - 0x108]
    rcx = v7226;

    // 0x141d3f9a3: mov r12, qword ptr [rbp - 8]
    r12 = v3040;

    // 0x141d3f9ad: mov r14, qword ptr [rbp - 0x18]
    r14 = v2958;

    // 0x141d3f9b5: add rdx, rax
    rdx = v7258;

    // 0x141d3f9c6: mov rax, qword ptr [rbp - 0x20]
    rax = v6903;

    // 0x141d3f9d5: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4010;

    // 0x141d3fa19: mov r10, rdi
    r10 = v7331;

    // 0x141d3fa33: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5685;

    // 0x141d3fa37: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5663;

    // 0x141d3faa0: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4799;

    // 0x141d3fab4: mov rax, qword ptr [rbp - 0x68]
    rax = v6582;

    // 0x141d3fab8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6559;

    // 0x141d3fabf: lea eax, [rcx + rax - 0x69400000]
    rax = t65;

    // 0x141d3fad5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5580;

    // 0x141d3faf0: mov rdi, r12
    rdi = v7248;

    // 0x141d3faf3: mov rax, r12
    rax = v7248;

    // 0x141d3fb0a: mov r12, r13
    r12 = v7205;

    // 0x141d3fb3a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3542;

    // 0x141d3fb41: or rdx, qword ptr [rbp - 0x130]
    rdx = v3460;

    // 0x141d3fb4b: mov r10, qword ptr [rbp - 0x50]
    r10 = v3329;

    // 0x141d3fb56: mov rsi, r15
    rsi = v7224;

    // 0x141d3fb59: mov rdx, r15
    rdx = v7224;

    // 0x141d3fb6c: imul rcx, r10
    rcx = v7731;

    // 0x141d3fb90: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t66;

    // 0x141d3fb9b: add rcx, rdx
    rcx = t67;

    // 0x141d3fb9e: mov r11, qword ptr [rbp - 0x90]
    r11 = v2855;

    // 0x141d3fba9: sub rcx, rax
    rcx = v7877;

    // 0x141d3fbb6: add rdx, rcx
    rdx = t68;

    // 0x141d3fbb9: mov rcx, r9
    rcx = v7759;

    // 0x141d3fbbf: add rcx, rax
    rcx = v7911;

    // 0x141d3fbc6: add rcx, rdx
    rcx = v7919;

    // 0x141d3fbea: mov r8, qword ptr [rbp - 0x158]
    r8 = v2820;

    // 0x141d3fc18: sub rcx, rdx
    rcx = v8009;

    // 0x141d3fc2b: add rax, rdx
    rax = v8035;

    // 0x141d3fc3f: add rcx, rdi
    rcx = v8053;

    // 0x141d3fc53: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3630;

    // 0x141d3fc5a: mov r8, rsi
    r8 = v8086;

    // 0x141d3fc5d: xor r8, rdi
    r8 = v8084;

    // 0x141d3fc64: mov rdx, r8
    rdx = v8097;

    // 0x141d3fc6b: mov rax, r8
    rax = v8097;

    // 0x141d3fc91: mov r8, rsi
    r8 = v8086;

    // 0x141d3fc94: xor r8, rdi
    r8 = v8143;

    // 0x141d3fc9b: mov rdx, r8
    rdx = v8154;

    // 0x141d3fca2: mov r9, r8
    r9 = v8154;

    // 0x141d3fcb3: mov rbx, r9
    rbx = v8187;

    // 0x141d3fcc0: mov r10, rsi
    r10 = v8086;

    // 0x141d3fcc3: xor r10, r9
    r10 = v8196;

    // 0x141d3fcca: mov rdx, r10
    rdx = v8207;

    // 0x141d3fcd1: mov r8, r10
    r8 = v8207;

    // 0x141d3fcf7: mov r9, rsi
    r9 = v8086;

    // 0x141d3fcfa: xor r9, rdi
    r9 = v8262;

    // 0x141d3fd01: mov rdx, r9
    rdx = v8273;

    // 0x141d3fd08: mov r10, r9
    r10 = v8273;

    // 0x141d3fd44: mov r9, r11
    r9 = v7885;

    // 0x141d3fd77: add rdi, r14
    rdi = v8378;

    // 0x141d3fd93: mov r8, rsi
    r8 = v8086;

    // 0x141d3fd96: xor r8, rdi
    r8 = v8423;

    // 0x141d3fd9d: mov rdx, r8
    rdx = v8434;

    // 0x141d3fda4: mov r11, r8
    r11 = v8434;

    // 0x141d3fdaf: shr r11, cl
    r11 = v8451;

    // 0x141d3fdce: mov rsi, rcx
    rsi = v8502;

    // 0x141d3fddb: mov rax, qword ptr [rbp - 0x148]
    rax = v3224;

    // 0x141d3fde2: xor rax, rdi
    rax = v8506;

    // 0x141d3fde9: mov rdx, rax
    rdx = v8517;

    // 0x141d3fdf0: mov r8, rax
    r8 = v8517;

    // 0x141d3fe07: mov rax, r8
    rax = v8568;

    // 0x141d3fe14: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3014;

    // 0x141d3fe1b: mov rbx, r13
    rbx = v8579;

    // 0x141d3fe25: mov rdx, rbx
    rdx = v8590;

    // 0x141d3fe37: mov r11, rbx
    r11 = v8590;

    // 0x141d3fe3c: shr r11, cl
    r11 = v8620;

    // 0x141d3fe67: mov r8, r13
    r8 = v8579;

    // 0x141d3fe71: mov rdx, r8
    rdx = v8684;

    // 0x141d3fe78: mov r15, r8
    r15 = v8684;

    // 0x141d3fe7d: shr r15, cl
    r15 = v8697;

    // 0x141d3fea6: mov r8, r13
    r8 = v8579;

    // 0x141d3feb0: mov rdx, r8
    rdx = v8755;

    // 0x141d3feb7: mov r15, r8
    r15 = v8755;

    // 0x141d3febc: shr r15, cl
    r15 = v8768;

    // 0x141d3fedb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8388;

    // 0x141d3fee8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7786;

    // 0x141d3fef6: sub r14, rdi
    r14 = v8356;

    // 0x141d3ff06: add rdi, r14
    rdi = v8862;

    // 0x141d3ff0d: mov rax, qword ptr [rbp - 0x18]
    rax = v2958;

    // 0x141d3ff16: sub r14, rdi
    r14 = v8852;

    // 0x141d3ff23: add r8, r14
    r8 = v8901;

    // 0x141d3ff37: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7313;

    // 0x141d3ff3b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7291;

    // 0x141d3ff54: mov r12, r13
    r12 = v8579;

    // 0x141d3ff5e: mov rdx, r12
    rdx = v8954;

    // 0x141d3ff65: mov r13, r12
    r13 = v8954;

    // 0x141d3ff6a: shr r13, cl
    r13 = v8967;

    // 0x141d3ff7c: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6502;

    // 0x141d3ffa5: mov r13, rdx
    r13 = v9040;

    // 0x141d3ffb2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3014;

    // 0x141d3ffc0: mov rdx, rcx
    rdx = v9055;

    // 0x141d3ffc7: mov r15, rcx
    r15 = v9055;

    // 0x141d3ffca: mov r12, rcx
    r12 = v9055;

    // 0x141d3ffcf: shr r15, cl
    r15 = v9068;

    // 0x141d3fff4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4101;

    // 0x141d3fffb: and dl, byte ptr [rbp - 0x18]
    rdx = t69;

    // 0x141d3fffe: sub r14, r8
    r14 = v8893;

    // 0x141d40001: add rax, r14
    rax = v9119;

    // 0x141d4000f: sub r14, rax
    r14 = v9136;

    // 0x141d4001c: add rcx, r14
    rcx = v9175;

    // 0x141d4001f: add r9, qword ptr [rbp - 0x180]
    r9 = v2794;

    // 0x141d40026: add r9, qword ptr [rbp - 0x10]
    r9 = v9185;

    // 0x141d4002a: add r9, rdi
    r9 = v9193;

    // 0x141d4002d: add r9, r8
    r9 = v9201;

    // 0x141d40030: add r9, rax
    r9 = v9209;

    // 0x141d40048: add rax, rcx
    rax = v9227;

    // 0x141d4004f: mov rdi, qword ptr [rbp - 0x160]
    rdi = v2807;

    // 0x141d40056: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3079;

    // 0x141d4005a: sub rdi, rsi
    rdi = t70;

    // 0x141d4005d: mov rax, qword ptr [rbp - 0x90]
    rax = v2855;

    // 0x141d40064: or rax, qword ptr [rbp - 0x50]
    rax = v8834;

    // 0x141d40068: mov r15, qword ptr [rbp - 0x30]
    r15 = v8550;

    // 0x141d4006c: or rax, r15
    rax = v9281;

    // 0x141d4006f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2846;

    // 0x141d4007f: mov r14, qword ptr [rbp - 0x140]
    r14 = v4502;

    // 0x141d40086: mov rdx, r14
    rdx = v9309;

    // 0x141d4008c: mov rcx, rax
    rcx = v9283;

    // 0x141d40093: sub rdx, rsi
    rdx = t71;

    // 0x141d40096: add rsi, rcx
    rsi = v9262;

    // 0x141d40099: sub rdx, rcx
    rdx = v9326;

    // 0x141d4009c: sub rdi, rcx
    rdi = v9264;

    // 0x141d4009f: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8911;

    // 0x141d400aa: add rsi, rdx
    rsi = v9334;

    // 0x141d400ad: mov rcx, rdi
    rcx = v9350;

    // 0x141d400b0: sub rcx, rdx
    rcx = v9372;

    // 0x141d400b3: or r13, r10
    r13 = v9235;

    // 0x141d400ba: add rcx, rsi
    rcx = v9364;

    // 0x141d400d1: mov rbx, r8
    rbx = v9290;

    // 0x141d400d4: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3001;

    // 0x141d400d8: sub rdi, rcx
    rdi = t72;

    // 0x141d400e5: add rdi, rdx
    rdi = t73;

    // 0x141d400e8: mov rsi, rax
    rsi = v9283;

    // 0x141d400ef: mov r8, qword ptr [rbp - 0x40]
    r8 = v3105;

    // 0x141d400f3: sub r8, rsi
    r8 = v9449;

    // 0x141d400f6: sub r8, rcx
    r8 = t74;

    // 0x141d400f9: add r8, rdx
    r8 = t75;

    // 0x141d40100: sub rdi, r8
    rdi = v9435;

    // 0x141d40103: sub rdi, rsi
    rdi = v9479;

    // 0x141d40106: add rsi, rcx
    rsi = v9414;

    // 0x141d40109: add rsi, r8
    rsi = v9495;

    // 0x141d40124: add rcx, rdi
    rcx = v9513;

    // 0x141d40138: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3027;

    // 0x141d4013f: imul rdx, rcx
    rdx = t76;

    // 0x141d4014e: add rdx, rcx
    rdx = v9557;

    // 0x141d4015f: mov rcx, qword ptr [rbp - 8]
    rcx = v3040;

    // 0x141d4016b: add rdx, rcx
    rdx = v9599;

    // 0x141d40175: mov rcx, r14
    rcx = v9309;

    // 0x141d40178: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3118;

    // 0x141d4017f: or rcx, r11
    rcx = v9630;

    // 0x141d40182: lea rdx, [r14 + r11]
    rdx = v9630;

    // 0x141d40186: mov rdi, rdx
    rdi = v9639;

    // 0x141d40199: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3053;

    // 0x141d401a0: sub r10, rcx
    r10 = t77;

    // 0x141d401ad: add r10, rsi
    r10 = t78;

    // 0x141d401be: mov r9, r11
    r9 = v9630;

    // 0x141d401c1: and r9, r8
    r9 = t79;

    // 0x141d401c4: and rdi, r8
    rdi = t80;

    // 0x141d401c7: shr r11, 0x29
    r11 = t81;

    // 0x141d401d2: or ebx, r11d
    rbx = t82;

    // 0x141d401d8: adc r14d, r11d
    r14 = t83;

    // 0x141d401e1: sbb r14d, ebx
    r14 = t84;

    // 0x141d401e4: shl r14, 0x29
    r14 = t85;

    // 0x141d401e8: add r14, rsi
    r14 = t86;

    // 0x141d401eb: add rcx, rax
    rcx = v9653;

    // 0x141d401f1: add r14, rdx
    r14 = t87;

    // 0x141d401f4: sub r10, rax
    r10 = v9672;

    // 0x141d401f7: mov rax, r14
    rax = v9798;

    // 0x141d401fe: sub r10, rax
    r10 = v9806;

    // 0x141d40201: add rax, rcx
    rax = v9782;

    // 0x141d40215: add rcx, r10
    rcx = v9846;

    // 0x141d4022d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2833;

    // 0x141d40238: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3416;

    // 0x141d4023f: or rsi, r15
    rsi = v9879;

    // 0x141d40250: mov rdx, rsi
    rdx = v9888;

    // 0x141d40257: add rdx, rcx
    rdx = v9875;

    // 0x141d4026c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3782;

    // 0x141d40272: mov r12, qword ptr [rbp - 0x88]
    r12 = v3630;

    // 0x141d4027f: mov rbx, rsi
    rbx = v9940;

    // 0x141d40294: mov r8, qword ptr [rbp - 0x78]
    r8 = v3858;

    // 0x141d4029c: mov r14, qword ptr [rbp - 0x150]
    r14 = v4010;

    // 0x141d402a6: mov r15, qword ptr [rbp - 0x70]
    r15 = v3934;

    // 0x141d402ad: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3706;

    // 0x141d402c4: mov r11, r15
    r11 = v10003;

    // 0x141d402ea: mov rbx, r8
    rbx = v9989;

    // 0x141d40316: mov rdx, r14
    rdx = v9993;

    // 0x141d4031d: mov r8, qword ptr [rbp - 0x80]
    r8 = v5626;

    // 0x141d40321: lea r10d, [rax + r8]
    r10 = t18;

    // 0x141d40325: sub r10d, esi
    r10 = t18;

    // 0x141d40338: mov edi, r10d
    rdi = t18;

    // 0x141d4033b: sub r10d, eax
    r10 = t18;

    // 0x141d40343: mov ecx, r10d
    rcx = t18;

    // 0x141d40346: and ecx, eax
    rcx = t88;

    // 0x141d40348: mov esi, r10d
    rsi = t18;

    // 0x141d4034b: add r10d, eax
    r10 = t89;

    // 0x141d4034e: add ecx, ecx
    rcx = t90;

    // 0x141d40350: mov eax, r10d
    rax = t89;

    // 0x141d40353: sub r10d, ecx
    r10 = t91;

    // 0x141d40356: mov r14, r10
    r14 = v10353;

    // 0x141d4037b: mov r9, rbx
    r9 = v10142;

    // 0x141d4038a: mov r13d, r8d
    r13 = t18;

    // 0x141d4038d: and r13d, ecx
    r13 = t92;

    // 0x141d4039e: mov r8, qword ptr [rbp - 8]
    r8 = v10025;

    // 0x141d403b0: mov r10, qword ptr [rbp - 0x28]
    r10 = v10122;

    // 0x141d403c1: mov r10, qword ptr [rbp - 0x10]
    r10 = v10183;

    // 0x141d403d2: mov r10, qword ptr [rbp - 0x18]
    r10 = v10234;

    // 0x141d403dd: and edi, ecx
    rdi = t93;

    // 0x141d403f2: and esi, ecx
    rsi = t94;

    // 0x141d403fa: and eax, ecx
    rax = t95;

    // 0x141d40402: and r14d, ecx
    r14 = t96;

    // 0x141d40421: add rcx, qword ptr [rbp - 0xf8]
    rcx = v9919;

    // 0x141d40434: mov r15, qword ptr [rbp - 0x48]
    r15 = v3782;

    // 0x141d40452: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3706;

    // 0x141d4045c: mov r9, rdx
    r9 = v10736;

    // 0x141d40471: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9940;

    // 0x141d40481: mov rsi, rdi
    rsi = v10798;

    // 0x141d4049d: mov rsi, rdx
    rsi = v10776;

    // 0x141d404ac: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5626;

    // 0x141d404b0: shr ecx, 0x18
    rcx = t97;

    // 0x141d404c5: mov r8, qword ptr [rbp - 8]
    r8 = v10452;

    // 0x141d404ed: mov r9, qword ptr [rbp - 0x28]
    r9 = v10481;

    // 0x141d404fa: mov r11, qword ptr [rbp - 0xb0]
    r11 = v7678;

    // 0x141d40501: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7739;

    // 0x141d4052b: mov r8, qword ptr [rbp - 0x70]
    r8 = v3934;

    // 0x141d40538: mov r13, qword ptr [rbp - 0x10]
    r13 = v10513;

    // 0x141d4055d: mov r8, r9
    r8 = v10967;

    // 0x141d40583: mov r11, qword ptr [rbp - 0x78]
    r11 = v3858;

    // 0x141d405e6: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3706;

    // 0x141d40608: mov r15, qword ptr [rbp - 0x120]
    r15 = v7272;

    // 0x141d4061a: mov r13, qword ptr [rbp - 0x88]
    r13 = v10756;

    // 0x141d40636: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10545;

    // 0x141d40670: mov r15, qword ptr [rbp - 0x150]
    r15 = v4010;

    // 0x141d4067e: add ecx, edx
    rcx = t97;

    // 0x141d40680: sub ecx, eax
    rcx = t97;

    // 0x141d40689: add ecx, r15d
    rcx = t97;

    // 0x141d4068f: add ecx, eax
    rcx = t97;

    // 0x141d40694: sub ecx, ebx
    rcx = t97;

    // 0x141d40696: sub ecx, r14d
    rcx = t97;

    // 0x141d40699: add ecx, r9d
    rcx = t97;

    // 0x141d4069c: sub ecx, r11d
    rcx = t97;

    // 0x141d4069f: sub ecx, r10d
    rcx = t97;

    // 0x141d406a6: add ecx, r14d
    rcx = t97;

    // 0x141d406a9: sub ecx, edi
    rcx = t97;

    // 0x141d406ad: sub ecx, r8d
    rcx = t97;

    // 0x141d406b0: mov edi, dword ptr [rbp - 0x194]
    rdi = t93;

    // 0x141d406bc: adc ecx, 0
    rcx = t97;

    // 0x141d406de: sub ecx, r12d
    rcx = t97;

    // 0x141d406e4: mov rax, qword ptr [rbp - 0x40]
    rax = v10590;

    // 0x141d406f0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5626;

    // 0x141d406f4: shr edx, 0x17
    rdx = t98;

    // 0x141d406fb: mov r10d, dword ptr [rbp - 0x19c]
    r10 = t95;

    // 0x141d40702: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v10639;

    // 0x141d4070c: seta dl
    rdx = t99;

    // 0x141d4070f: mov ebx, dword ptr [rbp - 0x1a0]
    rbx = t94;

    // 0x141d40717: sbb ecx, esi
    rcx = t97;

    // 0x141d40723: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7931;

    // 0x141d4072a: mov r9, qword ptr [rbp - 0x118]
    r9 = v8065;

    // 0x141d40735: sub ecx, eax
    rcx = t97;

    // 0x141d40737: mov eax, ecx
    rax = t97;

    // 0x141d40739: and eax, 0xb3
    rax = t100;

    // 0x141d40741: mov r15, qword ptr [rbp - 0x1e8]
    r15 = v2792;

    // 0x141d40748: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9241;

    // 0x141d4074f: mov rdi, qword ptr [rbp - 0x160]
    rdi = v9393;

    // 0x141d4075a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9536;

    // 0x141d40765: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9578;

    // 0x141d4076d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9609;

    // 0x141d4077b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9850;

    // 0x141d40789: lea eax, [rdx + rax*2]
    rax = t101;

    // 0x141d4078c: adc ecx, 0
    rcx = t102;

    // 0x141d4078f: sub ecx, eax
    rcx = t103;

    // 0x141d40791: add ecx, 0xb3
    rcx = t104;

    // 0x141d40797: shl rcx, 0x18
    rcx = t105;

    // 0x141d4079b: mov rdx, r8
    rdx = v11786;

    // 0x141d4079e: or rdx, rcx
    rdx = t106;

    // 0x141d407ab: and rax, rdx
    rax = t107;

    // 0x141d407b8: mov r11, qword ptr [rbp - 0x168]
    r11 = v2833;

    // 0x141d407c2: or rax, rcx
    rax = v11987;

    // 0x141d407cf: imul rcx, rax
    rcx = t108;

    // 0x141d407d3: add rcx, qword ptr [rbp - 0x1e0]
    rcx = v12014;

    // 0x141d407e8: add r11, qword ptr [rbp - 0xf8]
    r11 = v9919;

    // 0x141d407ef: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8834;

    // 0x141d407f7: mov rbx, qword ptr [rbp - 0x140]
    rbx = v9900;

    // 0x141d407fe: add rbx, rcx
    rbx = v12042;

    // 0x141d40801: sub r11, rcx
    r11 = v12032;

    // 0x141d40804: mov rax, qword ptr [rbp - 0x170]
    rax = v4573;

    // 0x141d4080b: add rax, qword ptr [rbp - 0x1f0]
    rax = v4536;

    // 0x141d40812: mov r12, qword ptr [rbp - 0x100]
    r12 = v3131;

    // 0x141d40819: sub r12, rax
    r12 = t109;

    // 0x141d4081c: mov rdi, rax
    rdi = v12066;

    // 0x141d40830: add r12, rax
    r12 = t110;

    // 0x141d40833: mov r9, r12
    r9 = v12099;

    // 0x141d40867: mov r8, qword ptr [rbp - 0x30]
    r8 = v8550;

    // 0x141d40881: add r12, rdx
    r12 = v12160;

    // 0x141d4088c: mov rcx, rdi
    rcx = v12084;

    // 0x141d40892: sub rcx, r8
    rcx = v12180;

    // 0x141d408a2: mov rcx, rsi
    rcx = v12040;

    // 0x141d408a9: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4596;

    // 0x141d408b0: sub rsi, r8
    rsi = v12212;

    // 0x141d408b3: sub rsi, r9
    rsi = v12214;

    // 0x141d408b6: mov r10, qword ptr [rbp - 0xf0]
    r10 = v8911;

    // 0x141d408c8: sub rdx, r12
    rdx = v12156;

    // 0x141d408d5: add rsi, rdx
    rsi = v12255;

    // 0x141d408dc: sub rdx, rsi
    rdx = v12247;

    // 0x141d408e9: add rdi, rdx
    rdi = v12277;

    // 0x141d408f0: or r10, qword ptr [rbp - 0xb8]
    r10 = v9235;

    // 0x141d408f7: or r10, qword ptr [rbp - 0xc0]
    r10 = v9092;

    // 0x141d40902: add r11, rbx
    r11 = v12048;

    // 0x141d4090c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2846;

    // 0x141d4091b: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v3066;

    // 0x141d40922: mov r11, r13
    r11 = v12339;

    // 0x141d40925: shr r11, cl
    r11 = t111;

    // 0x141d40932: imul rcx, r11
    rcx = t112;

    // 0x141d40940: imul rbx, r11
    rbx = t113;

    // 0x141d40944: add rbx, r13
    rbx = t114;

    // 0x141d40947: or r10, qword ptr [rbp - 0x108]
    r10 = v3586;

    // 0x141d4094e: imul r10, rbx
    r10 = v12362;

    // 0x141d40952: add r10, rcx
    r10 = t115;

    // 0x141d40963: mov r10, qword ptr [rbp - 0x200]
    r10 = v2928;

    // 0x141d4096a: or r10, rcx
    r10 = v12409;

    // 0x141d4096d: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3092;

    // 0x141d40974: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v4485;

    // 0x141d4097b: sub rcx, r11
    rcx = v12418;

    // 0x141d4097e: mov rbx, qword ptr [rbp - 0x138]
    rbx = v9382;

    // 0x141d40985: or r10, rbx
    r10 = v12411;

    // 0x141d40988: imul r10, rcx
    r10 = v12422;

    // 0x141d4098c: add r10, r11
    r10 = v12439;

    // 0x141d40996: mov rcx, qword ptr [rbp - 0x100]
    rcx = v12099;

    // 0x141d4099d: sub rcx, r8
    rcx = v12462;

    // 0x141d409a0: sub rcx, r9
    rcx = v12464;

    // 0x141d409a3: mov r14, qword ptr [rbp - 0x178]
    r14 = v12232;

    // 0x141d409aa: sub rcx, r14
    rcx = v12472;

    // 0x141d409b1: mov r10, rcx
    r10 = v12490;

    // 0x141d409b4: add r8, qword ptr [rbp - 0x170]
    r8 = v12066;

    // 0x141d409bb: add r8, r9
    r8 = v12496;

    // 0x141d409be: add r8, r14
    r8 = v12504;

    // 0x141d409ce: add rcx, r10
    rcx = v12522;

    // 0x141d409f3: mov r9, qword ptr [rbp - 0x180]
    r9 = v2794;

    // 0x141d409fd: sub r9, rax
    r9 = v12561;

    // 0x141d40a08: sub r9, rcx
    r9 = v12571;

    // 0x141d40a18: add rcx, rax
    rcx = v12152;

    // 0x141d40a25: add rax, rcx
    rax = v12617;

    // 0x141d40a28: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9235;

    // 0x141d40a33: add rax, r10
    rax = v12619;

    // 0x141d40a56: sub rdx, rdi
    rdx = v12269;

    // 0x141d40a63: add rax, rdx
    rax = v12677;

    // 0x141d40a6e: sub rdx, rax
    rdx = v12669;

    // 0x141d40a7b: add rcx, rdx
    rcx = v12699;

    // 0x141d40a82: add r8, qword ptr [rbp - 0x158]
    r8 = v2820;

    // 0x141d40a89: add r8, r12
    r8 = v12713;

    // 0x141d40a8c: add r8, rsi
    r8 = v12721;

    // 0x141d40a8f: add r8, rdi
    r8 = v12729;

    // 0x141d40a92: add r8, rax
    r8 = v12737;

    // 0x141d40a95: add r8, rcx
    r8 = v12745;

    // 0x141d40aa9: mov r12, r15
    r12 = v11859;

    // 0x141d40ab3: pop rbp
    rbp = v2057;

    // 0x14048d131: mov rsp, r12
    rsp = v12779;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11874;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11887;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11900;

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
    r9 = v11926;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12309;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12381;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12443;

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
    rdx = v12530;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b8067: mov r10, rdx
    r10 = v12863;

    // 0x1401b806a: mov r14, rcx
    r14 = v12807;

    // 0x1401b808b: mov rdx, rcx
    rdx = v12807;

    // 0x1401b808e: imul rdx, rax
    rdx = t116;

    // 0x1401b8092: mov rsi, rdx
    rsi = v12957;

    // 0x1401b8095: shr rsi, 0x20
    rsi = t117;

    // 0x1401b8099: mov rcx, rdx
    rcx = v12957;

    // 0x1401b809c: shr rcx, 0x3c
    rcx = t118;

    // 0x1401b80a0: shr rsi, cl
    rsi = t119;

    // 0x1401b80a3: xor rsi, rdx
    rsi = t120;

    // 0x1401b80a6: imul rsi, rax
    rsi = t121;

    // 0x1401b80aa: xor rsi, r14
    rsi = t122;

    // 0x1401b80ad: imul rbx, rsi
    rbx = t123;

    // 0x1401b80b8: neg rbx
    rbx = t124;

    // 0x1401b80d4: imul eax, esi, 0x1e0ff9bd
    rax = t125;

    // 0x1401b80da: xor eax, 0x85f60866
    rax = t126;

    // 0x1401b80e1: xchg rbx, rbp
    rbx = v12849;
    rbp = v13010;

    // 0x1401b80e6: xchg rbx, rbp
    rbx = v13048;
    rbp = v13051;

    // 0x1401b80eb: imul ecx, esi, 0x2f
    rcx = t127;

    // 0x1401b80ee: xor cl, 0x89
    rcx = t128;

    // 0x1401b80f1: shr eax, cl
    rax = t129;

    // 0x1401b80f3: imul ecx, esi, -0x38
    rcx = t130;

    // 0x1401b80f6: xor cl, 0xd9
    rcx = t131;

    // 0x1401b80f9: and cl, al
    rcx = t132;

    // 0x1401b80fb: imul rdi, rsi
    rdi = t133;

    // 0x1401b8106: neg rdi
    rdi = t134;

    // 0x1401b8125: imul rax, rsi
    rax = t135;

    // 0x1401b8133: xor r14, rcx
    r14 = t136;

    // 0x1401b8136: xor r14, rax
    r14 = t137;

    // 0x1401b8143: imul rax, rsi
    rax = t138;

    // 0x1401b814e: sub r11, rax
    r11 = t139;

    // 0x1401b8151: mov rcx, r10
    rcx = v12945;

    // 0x1401b8154: mov rdx, r8
    rdx = v12813;

    // 0x1401b8157: mov r8, r14
    r8 = v13146;

    // 0x1401b815a: pop rbx
    rbx = v12857;

    // 0x1401b815b: pop rbp
    rbp = v12849;

    // 0x1401b815c: pop rdi
    rdi = v12859;

    // 0x1401b815d: pop rsi
    rsi = v12827;

    // 0x1401b815e: pop r14
    r14 = v12819;
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t140;
    *(uint8_t*)0x7fff001fee4e = t141;
    *(uint8_t*)0x7fff001fee4d = t142;
    *(uint8_t*)0x7fff001fee4c = t143;
    *(uint8_t*)0x7fff001fee4b = t144;
    *(uint8_t*)0x7fff001fee4a = t145;
    *(uint8_t*)0x7fff001fee49 = t146;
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
    *(uint8_t*)0x7fff001fee77 = t147;
    *(uint8_t*)0x7fff001fee76 = t148;
    *(uint8_t*)0x7fff001fee75 = t149;
    *(uint8_t*)0x7fff001fee74 = t150;
    *(uint8_t*)0x7fff001fee73 = t151;
    *(uint8_t*)0x7fff001fee72 = t152;
    *(uint8_t*)0x7fff001fee71 = t153;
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
    *(uint8_t*)0x7fff001fee97 = t154;
    *(uint8_t*)0x7fff001fee96 = t155;
    *(uint8_t*)0x7fff001fee95 = t156;
    *(uint8_t*)0x7fff001fee94 = t157;
    *(uint8_t*)0x7fff001fee93 = t158;
    *(uint8_t*)0x7fff001fee92 = t159;
    *(uint8_t*)0x7fff001fee91 = t160;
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
    *(uint8_t*)0x7fff001feecf = t161;
    *(uint8_t*)0x7fff001feece = t162;
    *(uint8_t*)0x7fff001feecd = t163;
    *(uint8_t*)0x7fff001feecc = t164;
    *(uint8_t*)0x7fff001feecb = t165;
    *(uint8_t*)0x7fff001feeca = t166;
    *(uint8_t*)0x7fff001feec9 = t167;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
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
    *(uint8_t*)0x7fff001fef2f = t175;
    *(uint8_t*)0x7fff001fef2e = t176;
    *(uint8_t*)0x7fff001fef2d = t177;
    *(uint8_t*)0x7fff001fef2c = t178;
    *(uint8_t*)0x7fff001fef2b = t179;
    *(uint8_t*)0x7fff001fef2a = t180;
    *(uint8_t*)0x7fff001fef29 = t181;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t182;
    *(uint8_t*)0x7fff001fef3e = t183;
    *(uint8_t*)0x7fff001fef3d = t184;
    *(uint8_t*)0x7fff001fef3c = t185;
    *(uint8_t*)0x7fff001fef3b = t186;
    *(uint8_t*)0x7fff001fef3a = t187;
    *(uint8_t*)0x7fff001fef39 = t188;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t189;
    *(uint8_t*)0x7fff001fef46 = t190;
    *(uint8_t*)0x7fff001fef45 = t191;
    *(uint8_t*)0x7fff001fef44 = t192;
    *(uint8_t*)0x7fff001fef43 = t193;
    *(uint8_t*)0x7fff001fef42 = t194;
    *(uint8_t*)0x7fff001fef41 = t195;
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
    *(uint8_t*)0x7fff001fef67 = t196;
    *(uint8_t*)0x7fff001fef66 = t197;
    *(uint8_t*)0x7fff001fef65 = t198;
    *(uint8_t*)0x7fff001fef64 = t199;
    *(uint8_t*)0x7fff001fef63 = t200;
    *(uint8_t*)0x7fff001fef62 = t201;
    *(uint8_t*)0x7fff001fef61 = t202;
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
    *(uint8_t*)0x7fff001fef97 = t203;
    *(uint8_t*)0x7fff001fef96 = t204;
    *(uint8_t*)0x7fff001fef95 = t205;
    *(uint8_t*)0x7fff001fef94 = t206;
    *(uint8_t*)0x7fff001fef93 = t207;
    *(uint8_t*)0x7fff001fef92 = t208;
    *(uint8_t*)0x7fff001fef91 = t209;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t210;
    *(uint8_t*)0x7fff001fef9e = t211;
    *(uint8_t*)0x7fff001fef9d = t212;
    *(uint8_t*)0x7fff001fef9c = t213;
    *(uint8_t*)0x7fff001fef9b = t214;
    *(uint8_t*)0x7fff001fef9a = t215;
    *(uint8_t*)0x7fff001fef99 = t216;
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
    *(uint8_t*)0x7fff001fefb7 = t217;
    *(uint8_t*)0x7fff001fefb6 = t218;
    *(uint8_t*)0x7fff001fefb5 = t219;
    *(uint8_t*)0x7fff001fefb4 = t220;
    *(uint8_t*)0x7fff001fefb3 = t221;
    *(uint8_t*)0x7fff001fefb2 = t222;
    *(uint8_t*)0x7fff001fefb1 = t223;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042b47e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424f5b2e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424f5b3f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d3ec9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t196;
    *(uint8_t*)0x7fff001fee36 = t197;
    *(uint8_t*)0x7fff001fee35 = t198;
    *(uint8_t*)0x7fff001fee34 = t199;
    *(uint8_t*)0x7fff001fee33 = t200;
    *(uint8_t*)0x7fff001fee32 = t201;
    *(uint8_t*)0x7fff001fee31 = t202;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d3ecac: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x4e;
    *(uint8_t*)0x7fff001fecb6 = 0x65;
    *(uint8_t*)0x7fff001fecb5 = 0x8;
    *(uint8_t*)0x7fff001fecb4 = 0x2d;
    *(uint8_t*)0x7fff001fecb3 = 0x33;
    *(uint8_t*)0x7fff001fecb2 = 0x22;
    *(uint8_t*)0x7fff001fecb1 = 0x1f;
    *(uint64_t*)0x7fff001fecb0 = v2794;

    // 0x141d3ecb8: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t224;
    *(uint8_t*)0x7fff001fecd6 = t225;
    *(uint8_t*)0x7fff001fecd5 = t226;
    *(uint8_t*)0x7fff001fecd4 = t227;
    *(uint8_t*)0x7fff001fecd3 = t228;
    *(uint8_t*)0x7fff001fecd2 = t229;
    *(uint8_t*)0x7fff001fecd1 = t230;
    *(uint64_t*)0x7fff001fecd0 = v2807;

    // 0x141d3ecc7: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v2820;

    // 0x141d3ecd6: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2833;

    // 0x141d3ed19: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2855;

    // 0x141d3ed2c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbc6a54ac0eeba21d;

    // 0x141d3ed32: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v2928;

    // 0x141d3ed45: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbc6a54ac0eeba21e;

    // 0x141d3ed4b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2958;

    // 0x141d3ed67: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t231;
    *(uint8_t*)0x7fff001fedd6 = t232;
    *(uint8_t*)0x7fff001fedd5 = t233;
    *(uint8_t*)0x7fff001fedd4 = t234;
    *(uint8_t*)0x7fff001fedd3 = t235;
    *(uint8_t*)0x7fff001fedd2 = t236;
    *(uint8_t*)0x7fff001fedd1 = t237;
    *(uint64_t*)0x7fff001fedd0 = v3001;

    // 0x141d3ed6f: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x141d3ed7a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t238;
    *(uint8_t*)0x7fff001fed5e = t239;
    *(uint8_t*)0x7fff001fed5d = t240;
    *(uint8_t*)0x7fff001fed5c = t241;
    *(uint8_t*)0x7fff001fed5b = t242;
    *(uint8_t*)0x7fff001fed5a = t243;
    *(uint8_t*)0x7fff001fed59 = t244;
    *(uint64_t*)0x7fff001fed58 = v3027;

    // 0x141d3ed88: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3040;

    // 0x141d3ed93: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t245;
    *(uint8_t*)0x7fff001fed4e = t246;
    *(uint8_t*)0x7fff001fed4d = t247;
    *(uint8_t*)0x7fff001fed4c = t248;
    *(uint8_t*)0x7fff001fed4b = t249;
    *(uint8_t*)0x7fff001fed4a = t250;
    *(uint8_t*)0x7fff001fed49 = t251;
    *(uint64_t*)0x7fff001fed48 = v3053;

    // 0x141d3eda1: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t252;
    *(uint8_t*)0x7fff001fec86 = t253;
    *(uint8_t*)0x7fff001fec85 = t254;
    *(uint8_t*)0x7fff001fec84 = t255;
    *(uint8_t*)0x7fff001fec83 = t256;
    *(uint8_t*)0x7fff001fec82 = t257;
    *(uint8_t*)0x7fff001fec81 = t258;
    *(uint64_t*)0x7fff001fec80 = v3066;

    // 0x141d3edaf: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t259;
    *(uint8_t*)0x7fff001fedde = t260;
    *(uint8_t*)0x7fff001feddd = t261;
    *(uint8_t*)0x7fff001feddc = t262;
    *(uint8_t*)0x7fff001feddb = t263;
    *(uint8_t*)0x7fff001fedda = t264;
    *(uint8_t*)0x7fff001fedd9 = t265;
    *(uint64_t*)0x7fff001fedd8 = v3079;

    // 0x141d3edba: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t266;
    *(uint8_t*)0x7fff001fec8e = t267;
    *(uint8_t*)0x7fff001fec8d = t268;
    *(uint8_t*)0x7fff001fec8c = t269;
    *(uint8_t*)0x7fff001fec8b = t270;
    *(uint8_t*)0x7fff001fec8a = t271;
    *(uint8_t*)0x7fff001fec89 = t272;
    *(uint64_t*)0x7fff001fec88 = v3092;

    // 0x141d3edc8: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t273;
    *(uint8_t*)0x7fff001fedf6 = t274;
    *(uint8_t*)0x7fff001fedf5 = t275;
    *(uint8_t*)0x7fff001fedf4 = t276;
    *(uint8_t*)0x7fff001fedf3 = t277;
    *(uint8_t*)0x7fff001fedf2 = t278;
    *(uint8_t*)0x7fff001fedf1 = t279;
    *(uint64_t*)0x7fff001fedf0 = v3105;

    // 0x141d3edd3: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t280;
    *(uint8_t*)0x7fff001fed56 = t281;
    *(uint8_t*)0x7fff001fed55 = t282;
    *(uint8_t*)0x7fff001fed54 = t283;
    *(uint8_t*)0x7fff001fed53 = t284;
    *(uint8_t*)0x7fff001fed52 = t285;
    *(uint8_t*)0x7fff001fed51 = t286;
    *(uint64_t*)0x7fff001fed50 = v3118;

    // 0x141d3ede1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t287;
    *(uint8_t*)0x7fff001fed36 = t288;
    *(uint8_t*)0x7fff001fed35 = t289;
    *(uint8_t*)0x7fff001fed34 = t290;
    *(uint8_t*)0x7fff001fed33 = t291;
    *(uint8_t*)0x7fff001fed32 = t292;
    *(uint8_t*)0x7fff001fed31 = t293;
    *(uint64_t*)0x7fff001fed30 = v3131;

    // 0x141d3ee8c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3ee92: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3329;

    // 0x141d3eeaa: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v3224;

    // 0x141d3eede: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3416;

    // 0x141d3eef0: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v3273;

    // 0x141d3ef04: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3460;

    // 0x141d3ef4c: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3542;

    // 0x141d3ef98: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3630;

    // 0x141d3efde: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3706;

    // 0x141d3f024: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3782;

    // 0x141d3f067: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3858;

    // 0x141d3f0aa: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3934;

    // 0x141d3f0ed: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4010;

    // 0x141d3f144: shr r15d, 0x1f
    *(bytes<0>*)<sym> = t294;

    // 0x141d3f1c7: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t295;
    *(uint8_t*)0x7fff001fed7e = t296;
    *(uint8_t*)0x7fff001fed7d = t297;
    *(uint8_t*)0x7fff001fed7c = t298;
    *(uint8_t*)0x7fff001fed7b = t299;
    *(uint8_t*)0x7fff001fed7a = t300;
    *(uint8_t*)0x7fff001fed79 = t301;
    *(uint64_t*)0x7fff001fed78 = v4101;

    // 0x141d3f1e1: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4048;

    // 0x141d3f240: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v4398;

    // 0x141d3f27c: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4460;

    // 0x141d3f292: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4485;

    // 0x141d3f2a1: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4502;

    // 0x141d3f2d1: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x10;
    *(uint8_t*)0x7fff001fec46 = 0x96;
    *(uint8_t*)0x7fff001fec45 = 0xde;
    *(uint8_t*)0x7fff001fec44 = 0x2e;
    *(uint8_t*)0x7fff001fec43 = 0xa6;
    *(uint8_t*)0x7fff001fec42 = 0x71;
    *(uint8_t*)0x7fff001fec41 = 0x8e;
    *(uint64_t*)0x7fff001fec40 = v4536;

    // 0x141d3f2f0: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v4573;

    // 0x141d3f2fe: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v4596;

    // 0x141d3f327: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3586;

    // 0x141d3f338: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4653;

    // 0x141d3f34c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4708;

    // 0x141d3f35d: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0xac;
    *(uint8_t*)0x7fff001fed6e = 0x16;
    *(uint8_t*)0x7fff001fed6d = 0xa7;
    *(uint8_t*)0x7fff001fed6c = 0x83;
    *(uint8_t*)0x7fff001fed6b = 0x46;
    *(uint8_t*)0x7fff001fed6a = 0xd4;
    *(uint8_t*)0x7fff001fed69 = 0x62;
    *(uint64_t*)0x7fff001fed68 = v2846;

    // 0x141d3f38c: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v4799;

    // 0x141d3f3bd: mov dword ptr [rbp - 0x120], edx
    *(uint32_t*)0x7fff001fed10 = 0x388cfa8c;

    // 0x141d3f3eb: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v2792;

    // 0x141d3f422: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f42b: cmp r12w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f446: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141d3f449: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x106;

    // 0x141d3f460: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f47e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5182;

    // 0x141d3f4b0: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f4bc: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f4d3: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f4e1: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f502: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f511: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f521: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x6b7;

    // 0x141d3f574: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5580;

    // 0x141d3f592: imul edx, eax
    *(bytes<0>*)<sym> = t302;

    // 0x141d3f5b1: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v5663;

    // 0x141d3f5c3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5685;

    // 0x141d3f5cc: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t303;
    *(uint8_t*)0x7fff001fedb6 = t304;
    *(uint8_t*)0x7fff001fedb5 = t305;
    *(uint8_t*)0x7fff001fedb4 = t306;
    *(uint8_t*)0x7fff001fedb3 = t307;
    *(uint8_t*)0x7fff001fedb2 = t308;
    *(uint8_t*)0x7fff001fedb1 = t309;
    *(uint64_t*)0x7fff001fedb0 = v5626;

    // 0x141d3f5d0: and ebx, r15d
    *(bytes<0>*)<sym> = t310;

    // 0x141d3f5d3: and r9d, r15d
    *(bytes<0>*)<sym> = t310;

    // 0x141d3f5dd: and ecx, esi
    *(bytes<0>*)<sym> = t311;

    // 0x141d3f5df: add ecx, ecx
    *(bytes<0>*)<sym> = t312;

    // 0x141d3f5e1: neg ecx
    *(bytes<0>*)<sym> = t313;

    // 0x141d3f5e3: lea r15d, [rax + rcx]
    *(bytes<0>*)<sym> = t314;

    // 0x141d3f5e7: add r15d, 0x1f5
    *(bytes<0>*)<sym> = t315;

    // 0x141d3f5ee: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t316;

    // 0x141d3f5f9: and r14d, eax
    *(bytes<0>*)<sym> = t310;

    // 0x141d3f5fc: and edi, eax
    *(bytes<0>*)<sym> = t317;

    // 0x141d3f5fe: and r15d, eax
    *(bytes<0>*)<sym> = t318;

    // 0x141d3f607: shr r11d, 0xb
    *(bytes<0>*)<sym> = t319;

    // 0x141d3f60f: and r11d, eax
    *(bytes<0>*)<sym> = t320;

    // 0x141d3f61b: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f628: and ebx, eax
    *(bytes<0>*)<sym> = t320;

    // 0x141d3f62a: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = t321;
    *(uint8_t*)0x7fff001fedfa = t322;
    *(uint8_t*)0x7fff001fedf9 = t323;
    *(uint32_t*)0x7fff001fedf8 = v5870;

    // 0x141d3f633: cmp edi, esi
    *(bytes<0>*)<sym> = t324;

    // 0x141d3f63b: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f648: and esi, eax
    *(bytes<0>*)<sym> = t320;

    // 0x141d3f64a: lea r9d, [r12 + r10]
    *(bytes<0>*)<sym> = t325;

    // 0x141d3f64e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t326;
    *(uint8_t*)0x7fff001fed9e = t327;
    *(uint8_t*)0x7fff001fed9d = t328;
    *(uint8_t*)0x7fff001fed9c = t329;
    *(uint8_t*)0x7fff001fed9b = t330;
    *(uint8_t*)0x7fff001fed9a = t331;
    *(uint8_t*)0x7fff001fed99 = t332;
    *(uint64_t*)0x7fff001fed98 = v5946;

    // 0x141d3f655: add r12d, r12d
    *(bytes<0>*)<sym> = t333;

    // 0x141d3f658: and r12d, 0x46e
    *(bytes<0>*)<sym> = t334;

    // 0x141d3f662: cmp r15w, di
    *(bytes<0>*)<sym> = t335;

    // 0x141d3f66f: add eax, r9d
    *(bytes<0>*)<sym> = t336;

    // 0x141d3f675: sub eax, r14d
    *(bytes<0>*)<sym> = t337;

    // 0x141d3f678: sub eax, r12d
    *(bytes<0>*)<sym> = t338;

    // 0x141d3f67d: shl eax, 0xb
    *(bytes<0>*)<sym> = t339;

    // 0x141d3f680: or eax, r15d
    *(bytes<0>*)<sym> = t340;

    // 0x141d3f683: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t341;
    *(uint8_t*)0x7fff001fedce = t342;
    *(uint8_t*)0x7fff001fedcd = t343;
    *(uint8_t*)0x7fff001fedcc = t344;
    *(uint8_t*)0x7fff001fedcb = t345;
    *(uint8_t*)0x7fff001fedca = t346;
    *(uint8_t*)0x7fff001fedc9 = t347;
    *(uint64_t*)0x7fff001fedc8 = v6035;

    // 0x141d3f696: shr eax, 0x16
    *(bytes<0>*)<sym> = t348;

    // 0x141d3f6a9: and r9d, r8d
    *(bytes<0>*)<sym> = t349;

    // 0x141d3f6ac: and edi, r8d
    *(bytes<0>*)<sym> = t350;

    // 0x141d3f6b8: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f6c5: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f6da: test dword ptr [rbp - 0x98], 0x7ff
    *(bytes<0>*)<sym> = t351;

    // 0x141d3f6e7: and ecx, r10d
    *(bytes<0>*)<sym> = t352;

    // 0x141d3f6f1: cmp r9d, edx
    *(bytes<0>*)<sym> = t353;

    // 0x141d3f6f7: or eax, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x141d3f6fb: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f709: test r13d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f71a: shr esi, 0xa
    *(bytes<0>*)<sym> = t355;

    // 0x141d3f71d: lea ecx, [rsi + r11*2]
    *(bytes<0>*)<sym> = t356;

    // 0x141d3f721: and ecx, 0xb7
    *(bytes<0>*)<sym> = t357;

    // 0x141d3f729: cmp r15w, r9w
    *(bytes<0>*)<sym> = t358;

    // 0x141d3f748: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001fec7f = 0xe1;
    *(uint8_t*)0x7fff001fec7e = 0x56;
    *(uint8_t*)0x7fff001fec7d = 0xe7;
    *(uint8_t*)0x7fff001fec7c = 0x21;
    *(uint64_t*)0x7fff001fec78 = v6344;

    // 0x141d3f74c: or r12d, r14d
    *(bytes<0>*)<sym> = t359;

    // 0x141d3f74f: neg r12d
    *(bytes<0>*)<sym> = t360;

    // 0x141d3f754: test r12d, 0x7ff
    *(bytes<0>*)<sym> = t361;

    // 0x141d3f75f: and esi, r14d
    *(bytes<0>*)<sym> = t362;

    // 0x141d3f762: or esi, edx
    *(bytes<0>*)<sym> = t363;

    // 0x141d3f764: add esi, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x141d3f766: add r11d, eax
    *(bytes<0>*)<sym> = t365;

    // 0x141d3f769: sub r11d, esi
    *(bytes<0>*)<sym> = t366;

    // 0x141d3f7af: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v6502;

    // 0x141d3f7d8: shl r11d, 0x16
    *(bytes<0>*)<sym> = t367;

    // 0x141d3f7dc: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t368;
    *(uint8_t*)0x7fff001fed8e = t369;
    *(uint8_t*)0x7fff001fed8d = t370;
    *(uint8_t*)0x7fff001fed8c = t371;
    *(uint8_t*)0x7fff001fed8b = t372;
    *(uint8_t*)0x7fff001fed8a = t373;
    *(uint8_t*)0x7fff001fed89 = t374;
    *(uint64_t*)0x7fff001fed88 = v6559;

    // 0x141d3f7ec: and eax, ebx
    *(bytes<0>*)<sym> = t375;

    // 0x141d3f7ee: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t376;
    *(uint8_t*)0x7fff001fedce = t377;
    *(uint8_t*)0x7fff001fedcd = t378;
    *(uint8_t*)0x7fff001fedcc = t379;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v6582;

    // 0x141d3f844: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f84f: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f857: mov dword ptr [rbp - 0x38], r9d
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141d3f86f: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141d3f876: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x645;

    // 0x141d3f8ad: cmp r14w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f8ca: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6903;

    // 0x141d3f8f9: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f905: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f91f: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f92e: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f955: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f95e: cmp r10w, di
    *(bytes<0>*)<sym> = 0x62;

    // 0x141d3f9b8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x16;
    *(uint8_t*)0x7fff001fed16 = 0xa6;
    *(uint8_t*)0x7fff001fed15 = 0x4c;
    *(uint8_t*)0x7fff001fed14 = 0x29;
    *(uint8_t*)0x7fff001fed13 = 0xf0;
    *(uint8_t*)0x7fff001fed12 = 0x49;
    *(uint8_t*)0x7fff001fed11 = 0xb1;
    *(uint64_t*)0x7fff001fed10 = v7272;

    // 0x141d3f9c2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7291;

    // 0x141d3f9d1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7313;

    // 0x141d3fa27: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3fa2f: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x6b0;

    // 0x141d3fa7f: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3fa8e: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3fab1: cmp ax, cx
    *(bytes<0>*)<sym> = 0x16b;

    // 0x141d3fabf: lea eax, [rcx + rax - 0x69400000]
    *(bytes<0>*)<sym> = t383;

    // 0x141d3fadc: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001fec7b = t384;
    *(uint8_t*)0x7fff001fec7a = t385;
    *(uint8_t*)0x7fff001fec79 = t386;
    *(uint32_t*)0x7fff001fec78 = v7646;

    // 0x141d3fae9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7678;

    // 0x141d3fb24: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7739;

    // 0x141d3fb52: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v7786;

    // 0x141d3fbc9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xd1;
    *(uint8_t*)0x7fff001fed0e = 0x32;
    *(uint8_t*)0x7fff001fed0d = 0x48;
    *(uint8_t*)0x7fff001fed0c = 0xd3;
    *(uint8_t*)0x7fff001fed0b = 0x6;
    *(uint8_t*)0x7fff001fed0a = 0xf3;
    *(uint8_t*)0x7fff001fed09 = 0xc;
    *(uint64_t*)0x7fff001fed08 = v7931;

    // 0x141d3fc42: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x1b;
    *(uint8_t*)0x7fff001fed19 = 0x80;
    *(uint64_t*)0x7fff001fed18 = v8065;

    // 0x141d3fd66: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x3c;
    *(uint8_t*)0x7fff001fed06 = 0x3b;
    *(uint8_t*)0x7fff001fed05 = 0x57;
    *(uint8_t*)0x7fff001fed04 = 0x6f;
    *(uint8_t*)0x7fff001fed03 = 0xd5;
    *(uint8_t*)0x7fff001fed02 = 0xab;
    *(uint8_t*)0x7fff001fed01 = 0x8f;
    *(uint64_t*)0x7fff001fed00 = v8360;

    // 0x141d3fd7d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8388;

    // 0x141d3fdc8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3d0ad04eee293d54;

    // 0x141d3fe00: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8550;

    // 0x141d3fe4f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xca;
    *(uint8_t*)0x7fff001fecee = 0xb4;
    *(uint8_t*)0x7fff001feced = 0xa6;
    *(uint8_t*)0x7fff001fecec = 0x60;
    *(uint8_t*)0x7fff001feceb = 0x6a;
    *(uint8_t*)0x7fff001fecea = 0xd2;
    *(uint8_t*)0x7fff001fece9 = 0x84;
    *(uint64_t*)0x7fff001fece8 = v8644;

    // 0x141d3fee4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8817;

    // 0x141d3fef2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8834;

    // 0x141d3ff29: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8911;

    // 0x141d3ff9f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x61ad1ad4b6a00022;

    // 0x141d40008: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9092;

    // 0x141d4004b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xc2;
    *(uint8_t*)0x7fff001fedce = 0xbc;
    *(uint8_t*)0x7fff001fedcd = 0xa1;
    *(uint8_t*)0x7fff001fedcc = 0xdf;
    *(uint8_t*)0x7fff001fedcb = 0xdc;
    *(uint8_t*)0x7fff001fedca = 0x14;
    *(uint8_t*)0x7fff001fedc9 = 0x42;
    *(uint64_t*)0x7fff001fedc8 = v9241;

    // 0x141d400bd: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t387;
    *(uint8_t*)0x7fff001fecd6 = t388;
    *(uint8_t*)0x7fff001fecd5 = t389;
    *(uint8_t*)0x7fff001fecd4 = t390;
    *(uint8_t*)0x7fff001fecd3 = t391;
    *(uint8_t*)0x7fff001fecd2 = t392;
    *(uint8_t*)0x7fff001fecd1 = t393;
    *(uint64_t*)0x7fff001fecd0 = v9393;

    // 0x141d4011d: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9382;

    // 0x141d40127: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9536;

    // 0x141d40143: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9235;

    // 0x141d40151: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t394;
    *(uint8_t*)0x7fff001fedfe = t395;
    *(uint8_t*)0x7fff001fedfd = t396;
    *(uint8_t*)0x7fff001fedfc = t397;
    *(uint8_t*)0x7fff001fedfb = t398;
    *(uint8_t*)0x7fff001fedfa = t399;
    *(uint8_t*)0x7fff001fedf9 = t400;
    *(uint64_t*)0x7fff001fedf8 = v9578;

    // 0x141d4016e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v9609;

    // 0x141d401d2: or ebx, r11d
    *(bytes<0>*)<sym> = t401;

    // 0x141d401d5: cmp rdi, r9
    *(bytes<0>*)<sym> = t402;

    // 0x141d401d8: adc r14d, r11d
    *(bytes<0>*)<sym> = t403;

    // 0x141d401de: cmp rdi, rdx
    *(bytes<0>*)<sym> = v9695;

    // 0x141d401e1: sbb r14d, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x141d40218: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9850;

    // 0x141d4025a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9900;

    // 0x141d40265: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9919;

    // 0x141d40282: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9940;

    // 0x141d4028a: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141d402bd: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v10025;

    // 0x141d402e3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10122;

    // 0x141d402fd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10183;

    // 0x141d40312: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10234;

    // 0x141d40346: and ecx, eax
    *(bytes<0>*)<sym> = t405;

    // 0x141d4034b: add r10d, eax
    *(bytes<0>*)<sym> = t406;

    // 0x141d4034e: add ecx, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x141d40353: sub r10d, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x141d40364: mov dword ptr [rbp - 0x188], r9d
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x141d40371: mov dword ptr [rbp - 0x190], r10d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x141d4038d: and r13d, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x141d40390: mov dword ptr [rbp - 0x198], r13d
    *(uint8_t*)0x7fff001fec9b = t410;
    *(uint8_t*)0x7fff001fec9a = t411;
    *(uint8_t*)0x7fff001fec99 = t412;
    *(uint8_t*)0x7fff001fec98 = t413;
    *(uint32_t*)0x7fff001fec98 = v10426;

    // 0x141d403a5: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10452;

    // 0x141d403b7: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10481;

    // 0x141d403bb: and dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141d403c8: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10513;

    // 0x141d403cc: and dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141d403d9: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10545;

    // 0x141d403dd: and edi, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x141d403df: mov dword ptr [rbp - 0x194], edi
    *(uint8_t*)0x7fff001fec9f = t414;
    *(uint8_t*)0x7fff001fec9e = t415;
    *(uint8_t*)0x7fff001fec9d = t416;
    *(uint8_t*)0x7fff001fec9c = t417;
    *(uint32_t*)0x7fff001fec9c = v10563;

    // 0x141d403e5: and dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141d403ee: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10590;

    // 0x141d403f2: and esi, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x141d403f4: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = t418;
    *(uint8_t*)0x7fff001fec92 = t419;
    *(uint8_t*)0x7fff001fec91 = t420;
    *(uint8_t*)0x7fff001fec90 = t421;
    *(uint32_t*)0x7fff001fec90 = v10608;

    // 0x141d403fa: and eax, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x141d403fc: mov dword ptr [rbp - 0x19c], eax
    *(uint8_t*)0x7fff001fec97 = t423;
    *(uint8_t*)0x7fff001fec96 = t424;
    *(uint8_t*)0x7fff001fec95 = t425;
    *(uint8_t*)0x7fff001fec94 = t426;
    *(uint32_t*)0x7fff001fec94 = v10623;

    // 0x141d40402: and r14d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x141d40405: mov qword ptr [rbp - 0x1d8], r14
    *(uint8_t*)0x7fff001fec5f = t428;
    *(uint8_t*)0x7fff001fec5e = t429;
    *(uint8_t*)0x7fff001fec5d = t430;
    *(uint8_t*)0x7fff001fec5c = t431;
    *(uint8_t*)0x7fff001fec5b = t432;
    *(uint8_t*)0x7fff001fec5a = t433;
    *(uint8_t*)0x7fff001fec59 = t434;
    *(uint64_t*)0x7fff001fec58 = v10639;

    // 0x141d40428: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10670;

    // 0x141d4044c: mov dword ptr [rbp - 0x18c], edx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x141d4045f: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v10736;

    // 0x141d4046a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10756;

    // 0x141d4047a: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d40484: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v10798;

    // 0x141d404a0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10776;

    // 0x141d404a6: mov dword ptr [rbp - 0x184], edi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x141d404b0: shr ecx, 0x18
    *(bytes<0>*)<sym> = t435;

    // 0x141d404b8: cmp dword ptr [rbp - 0x188], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d404c9: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d404d3: mov dword ptr [rbp - 0x48], r9d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141d404e0: cmp dword ptr [rbp - 0x58], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d404e7: mov dword ptr [rbp - 0x60], r9d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141d404f1: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d404f7: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141d40513: mov dword ptr [rbp - 0xb0], r10d
    *(uint8_t*)0x7fff001fed83 = 0x1d;
    *(uint8_t*)0x7fff001fed82 = 0xb;
    *(uint8_t*)0x7fff001fed81 = 0x5e;
    *(uint32_t*)0x7fff001fed80 = 0x1d0b5eb0;

    // 0x141d40543: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4054a: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141d40550: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4057b: mov dword ptr [rbp - 8], r10d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141d4059a: cmp dword ptr [rbp - 0x190], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d405a4: mov dword ptr [rbp - 0x78], r8d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141d405ab: cmp dword ptr [rbp - 0x18], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d405b3: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141d405f7: cmp dword ptr [rbp - 0x40], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d40615: mov dword ptr [r13 + r15], eax
    *(uint8_t*)0x7fff001fec7b = 0x1d;
    *(uint8_t*)0x7fff001fec7a = 0xb;
    *(uint8_t*)0x7fff001fec79 = 0x5e;
    *(uint32_t*)0x7fff001fec78 = 0x1d0b5eb0;

    // 0x141d406b6: cmp edi, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d406f4: shr edx, 0x17
    *(bytes<0>*)<sym> = t436;

    // 0x141d40709: cmp r8d, r10d
    *(bytes<0>*)<sym> = t437;

    // 0x141d40715: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d40731: mov qword ptr [rsi + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v11820;

    // 0x141d40739: and eax, 0xb3
    *(bytes<0>*)<sym> = t438;

    // 0x141d4073e: cmp r10d, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x141d4074c: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = 0xc2;
    *(uint8_t*)0x7fff001fee46 = 0xbc;
    *(uint8_t*)0x7fff001fee45 = 0xa1;
    *(uint8_t*)0x7fff001fee44 = 0xdf;
    *(uint8_t*)0x7fff001fee43 = 0xdc;
    *(uint8_t*)0x7fff001fee42 = 0x14;
    *(uint8_t*)0x7fff001fee41 = 0x42;
    *(uint64_t*)0x7fff001fee40 = v11861;

    // 0x141d40756: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v11874;

    // 0x141d40761: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v11887;

    // 0x141d40769: mov qword ptr [r15 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t447;
    *(uint8_t*)0x7fff001fee96 = t448;
    *(uint8_t*)0x7fff001fee95 = t449;
    *(uint8_t*)0x7fff001fee94 = t450;
    *(uint8_t*)0x7fff001fee93 = t451;
    *(uint8_t*)0x7fff001fee92 = t452;
    *(uint8_t*)0x7fff001fee91 = t453;
    *(uint64_t*)0x7fff001fee90 = v11900;

    // 0x141d40774: mov qword ptr [r15 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11913;

    // 0x141d40782: mov qword ptr [r15 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11926;

    // 0x141d40789: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t454;

    // 0x141d4078c: adc ecx, 0
    *(bytes<0>*)<sym> = t455;

    // 0x141d4078f: sub ecx, eax
    *(bytes<0>*)<sym> = t456;

    // 0x141d40791: add ecx, 0xb3
    *(bytes<0>*)<sym> = t457;

    // 0x141d4081f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x10;
    *(uint8_t*)0x7fff001fecc6 = 0x96;
    *(uint8_t*)0x7fff001fecc5 = 0xde;
    *(uint8_t*)0x7fff001fecc4 = 0x2e;
    *(uint8_t*)0x7fff001fecc3 = 0xa6;
    *(uint8_t*)0x7fff001fecc2 = 0x71;
    *(uint8_t*)0x7fff001fecc1 = 0x8e;
    *(uint64_t*)0x7fff001fecc0 = v12066;

    // 0x141d40836: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t458;
    *(uint8_t*)0x7fff001fed36 = t459;
    *(uint8_t*)0x7fff001fed35 = t460;
    *(uint8_t*)0x7fff001fed34 = t461;
    *(uint8_t*)0x7fff001fed33 = t462;
    *(uint8_t*)0x7fff001fed32 = t463;
    *(uint8_t*)0x7fff001fed31 = t464;
    *(uint64_t*)0x7fff001fed30 = v12099;

    // 0x141d408c1: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v12232;

    // 0x141d40905: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12309;

    // 0x141d40955: mov qword ptr [r15 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v12381;

    // 0x141d4098f: mov qword ptr [r15 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t472;
    *(uint8_t*)0x7fff001fef66 = t473;
    *(uint8_t*)0x7fff001fef65 = t474;
    *(uint8_t*)0x7fff001fef64 = t475;
    *(uint8_t*)0x7fff001fef63 = t476;
    *(uint8_t*)0x7fff001fef62 = t477;
    *(uint8_t*)0x7fff001fef61 = t478;
    *(uint64_t*)0x7fff001fef60 = v12443;

    // 0x141d409d1: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v12530;

    // 0x141d40a36: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12633;

    // 0x141d40a3d: mov qword ptr [r15 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v12563;

    // 0x14048d134: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14048d139;

    // 0x14048d141: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x14048d145;

    // 0x1401b8061: push r14
    *(uint8_t*)0x7fff001feff7 = t479;
    *(uint8_t*)0x7fff001feff6 = t480;
    *(uint8_t*)0x7fff001feff5 = t481;
    *(uint8_t*)0x7fff001feff4 = t482;
    *(uint8_t*)0x7fff001feff3 = t483;
    *(uint8_t*)0x7fff001feff2 = t484;
    *(uint8_t*)0x7fff001feff1 = t485;
    *(uint64_t*)0x7fff001feff0 = v12819;

    // 0x1401b8063: push rsi
    *(uint8_t*)0x7fff001fefef = t486;
    *(uint8_t*)0x7fff001fefee = t487;
    *(uint8_t*)0x7fff001fefed = t488;
    *(uint8_t*)0x7fff001fefec = t489;
    *(uint8_t*)0x7fff001fefeb = t490;
    *(uint8_t*)0x7fff001fefea = t491;
    *(uint8_t*)0x7fff001fefe9 = t492;
    *(uint64_t*)0x7fff001fefe8 = v12827;

    // 0x1401b8064: push rdi
    *(uint8_t*)0x7fff001fefe7 = t493;
    *(uint8_t*)0x7fff001fefe6 = t494;
    *(uint8_t*)0x7fff001fefe5 = t495;
    *(uint8_t*)0x7fff001fefe4 = t496;
    *(uint8_t*)0x7fff001fefe3 = t497;
    *(uint8_t*)0x7fff001fefe2 = t498;
    *(uint8_t*)0x7fff001fefe1 = t499;
    *(uint64_t*)0x7fff001fefe0 = v12859;

    // 0x1401b8065: push rbp
    *(uint8_t*)0x7fff001fefdf = t500;
    *(uint8_t*)0x7fff001fefde = t501;
    *(uint8_t*)0x7fff001fefdd = t502;
    *(uint8_t*)0x7fff001fefdc = t503;
    *(uint8_t*)0x7fff001fefdb = t504;
    *(uint8_t*)0x7fff001fefda = t505;
    *(uint8_t*)0x7fff001fefd9 = t506;
    *(uint64_t*)0x7fff001fefd8 = v12849;

    // 0x1401b8066: push rbx
    *(uint8_t*)0x7fff001fefd7 = t507;
    *(uint8_t*)0x7fff001fefd6 = t508;
    *(uint8_t*)0x7fff001fefd5 = t509;
    *(uint8_t*)0x7fff001fefd4 = t510;
    *(uint8_t*)0x7fff001fefd3 = t511;
    *(uint8_t*)0x7fff001fefd2 = t512;
    *(uint8_t*)0x7fff001fefd1 = t513;
    *(uint64_t*)0x7fff001fefd0 = v12857;

    // 0x1401b80bb: cmp byte ptr [rax + rbx], 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1401b80d4: imul eax, esi, 0x1e0ff9bd
    *(bytes<0>*)<sym> = t514;

    // 0x1401b80da: xor eax, 0x85f60866
    *(bytes<0>*)<sym> = t515;

    // 0x1401b80eb: imul ecx, esi, 0x2f
    *(bytes<0>*)<sym> = t516;

    // 0x1401b80f1: shr eax, cl
    *(bytes<0>*)<sym> = t517;

    // 0x1401b80f3: imul ecx, esi, -0x38
    *(bytes<0>*)<sym> = t518;

    // 0x1401b8109: mov byte ptr [rax + rdi], cl
    *(uint8_t*)0xed05127f4c341dfd = t519;
    *(uint8_t*)0xed05127f4c341dfd = t519;

    // 0x1401b8113: mov byte ptr [rax + rbx], 1
    *(uint8_t*)0x7d919cc284f66da7 = 0x1;

    // 0x1401b8117: test cl, cl
    *(bytes<0>*)<sym> = t519;

    // 0xbd7345abcfe05943: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xbd7345abcfe05945: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xbd7345abcfe05947: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xbd7345abcfe05949: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xbd7345abcfe0594b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xbd7345abcfe0594d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xbd7345abcfe0594f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xbd7345abcfe05951: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xbd7345abcfe05953: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xbd7345abcfe05955: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xbd7345abcfe05957: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xbd7345abcfe05959: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xbd7345abcfe0595b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xbd7345abcfe0595d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xbd7345abcfe0595f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xbd7345abcfe05961: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xbd7345abcfe05963: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xbd7345abcfe05965: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xbd7345abcfe05967: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xbd7345abcfe05969: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xbd7345abcfe0596b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xbd7345abcfe0596d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xbd7345abcfe0596f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xbd7345abcfe05971: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xbd7345abcfe05973: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xbd7345abcfe05975: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xbd7345abcfe05977: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xbd7345abcfe05979: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xbd7345abcfe0597b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xbd7345abcfe0597d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xbd7345abcfe0597f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xbd7345abcfe05981: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xbd7345abcfe05983: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xbd7345abcfe05985: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xbd7345abcfe05987: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xbd7345abcfe05989: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xbd7345abcfe0598b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xbd7345abcfe0598d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xbd7345abcfe0598f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xbd7345abcfe05991: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xbd7345abcfe05993: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;
```
