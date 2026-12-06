# Devirtualized pseudocode — chain driver_1403bd17a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bd17a` |
| seed | `0x405b484afe5828eb` |
| insns_emulated | `4000` |
| expected_insns | `3824` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ff5a2338d85a1ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3545 |
| raw mem_writes | 2866 |
| stmts after lifting | 6411 |
| constant-only writes before fold | 4361 |
| constant-only writes after fold  | 4361 |
| byte-stores coalesced | 283 |
| stmts killed by DCE | 3484 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x679340e363390b1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2ff5a2338d85a1d0
```

## CSE common sub-expressions

```
    t1 = (v2845 - v2792)
    t2 = zext<?>(v2983)
    t3 = zext<?>(v2986)
    t4 = zext<?>(v3003)
    t5 = zext<?>(v3006)
    t6 = (v3014 >> 0x1b)
    t7 = zext<?>(v3034)
    t8 = zext<?>(v3037)
    t9 = zext<?>(v3062)
   t10 = zext<?>(v3065)
   t11 = (v3066 << 0x1b)
   t12 = (v3007 | v3076)
   t13 = zext<?>(v3090)
   t14 = (v3098 >> 0x36)
   t15 = zext<?>(v3323)
   t16 = concat(extract<63:16>(v3324), (extract<15:0>(v3107) + zext<?>(v3122)))
   t17 = zext<?>(v3339)
   t18 = (v3340 << 0x36)
   t19 = (v3083 & v3349)
   t20 = (v3351 | v3342)
   t21 = (v3443 - v3358)
   t22 = (v3459 - v2792)
   t23 = (v3982 - v3976)
   t24 = (v3976 + v2792)
   t25 = (v4151 - v3358)
   t26 = (v3358 + v4161)
   t27 = (v3445 - v4161)
   t28 = (v4660 >> 0x1a)
   t29 = (v4669 & v4662)
   t30 = zext<?>(v4678)
   t31 = (v4686 >> 0x24)
   t32 = zext<?>(v4697)
   t33 = zext<?>(v4705)
   t34 = (v4706 | v4679)
   t35 = (v4671 | v4713)
   t36 = zext<?>(v4782)
   t37 = zext<?>(v4790)
   t38 = zext<?>(v4798)
   t39 = (v4799 << 0xa)
   t40 = (v4806 | v4791)
   t41 = (v4720 + zext<?>(v4822))
   t42 = (v4847 << 0x24)
   t43 = (v4849 | v4813)
   t44 = (v4863 & v4856)
   t45 = (v4856 + v4872)
   t46 = (v4856 & v4872)
   t47 = (v4874 - v4876)
   t48 = (v4893 >> 0x25)
   t49 = (v4828 >> 0x1)
   t50 = zext<?>(v4909)
   t51 = zext<?>(v4912)
   t52 = zext<?>(v4920)
   t53 = (v4883 & v4929)
   t54 = (v4949 & v4929)
   t55 = zext<?>(v4977)
   t56 = zext<?>(v4994)
   t57 = (0x6 + v4885)
   t58 = (v5014 & v4929)
   t59 = zext<?>(v5033)
   t60 = (v5044 + v5016)
   t61 = (v5034 << 0x25)
   t62 = (v5052 + v5060)
   t63 = (v5067 - v4776)
   t64 = zext<?>(v5115)
   t65 = zext<?>(v5120)
   t66 = zext<?>(v5138)
   t67 = zext<?>(v5147)
   t68 = (v5139 << 0x1b)
   t69 = (v5121 | v5155)
   t70 = concat(extract<63:16>(v5177), (extract<15:0>(v5177) + zext<?>(v5171)))
   t71 = (v5162 & v5200)
   t72 = zext<?>(v5210)
   t73 = (v5211 << 0x36)
   t74 = (v5202 | v5213)
   t75 = (v5260 - v5220)
   t76 = (v5784 - v5220)
   t77 = (v5786 - v5778)
   t78 = (v5778 + v5220)
   t79 = (v5220 - v5947)
   t80 = (v5961 - v5957)
   t81 = (v5957 + v5947)
   t82 = (v7294 & v7290)
   t83 = (v7296 + v7296)
   t84 = (v7290 + v7292)
   t85 = (v7311 - v7303)
   t86 = (v7346 & v7348)
   t87 = (v7319 & v7348)
   t88 = (v7364 >> 0x25)
   t89 = (v7373 >> 0x24)
   t90 = zext<?>(v7382)
   t91 = (v7321 & v7348)
   t92 = concat(0x0, (((~(v7406) & ~(v7410)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v7414)
   t94 = zext<?>(v7430)
   t95 = zext<?>(v7439)
   t96 = zext<?>(v7448)
   t97 = (v7449 << 0x25)
   t98 = (v7457 | v7390)
   t99 = (v10477 << 0x25)
  t100 = (v10479 | v10486)
  t101 = (v10495 >> 0x2d)
  t102 = (v10497 - v10529)
  t103 = (v10616 - 0x1)
  t104 = (v10618 & v10625)
  t105 = concat(0x0, ((v10647 == 0) ? 0x1 : 0x0))
  t106 = zext<?>(v10655)
  t107 = zext<?>(v10666)
  t108 = zext<?>(v10682)
  t109 = zext<?>(v10708)
  t110 = (v10709 << 0x25)
  t111 = (v10486 - v10724)
  t112 = (v10726 + v10717)
  t113 = (v10488 - v10778)
  t114 = (v10800 - v10802)
  t115 = (v11468 - v11460)
  t116 = (v11478 + v11470)
  t117 = (v11503 - v11488)
  t118 = (v11519 + v11511)
  t119 = (v11544 - v11488)
  t120 = (v11568 + v11560)
  t121 = (v11488 + v11460)
  t122 = (v11622 + v11614)
  t123 = (v11837 - v11829)
  t124 = (v11851 - v11847)
  t125 = (v11871 + v11829)
  t126 = (v11898 - v11891)
  t127 = (v11900 + v11908)
  t128 = (v11924 - v11891)
  t129 = (v11934 + v11908)
  t130 = (v12055 & 0xffffffffffffff00)
  t131 = (v12057 - v12053)
  t132 = (v12066 + v12064)
  t133 = (v21022 ^ v21018)
  t134 = (v21024 * v21018)
  t135 = (v21035 >> 0x3c)
  t136 = (v21044 >> 0x20)
  t137 = (v21046 >> (zext<64>(extract<7:0>(v21037)) & 0x3f))
  t138 = (v21053 ^ v21031)
  t139 = (v21070 * v21018)
  t140 = (v21083 ^ v21081)
  t141 = (v21085 * v21081)
  t142 = (v21096 >> 0x3c)
  t143 = (v21105 >> 0x20)
  t144 = (v21107 >> (zext<64>(extract<7:0>(v21098)) & 0x3f))
  t145 = (v21114 ^ v21092)
  t146 = (v21121 * v21081)
  t147 = (v21077 ^ v21128)
  t148 = (v21141 ^ v21139)
  t149 = (v21143 * v21139)
  t150 = (v21154 >> 0x3c)
  t151 = (v21163 >> 0x20)
  t152 = (v21165 >> (zext<64>(extract<7:0>(v21156)) & 0x3f))
  t153 = (v21179 ^ v21132)
  t154 = (v21172 ^ v21150)
  t155 = (v21188 * v21139)
  t156 = (v21195 ^ v21128)
  t157 = (v21206 ^ v21199)
  t158 = (v21208 | v21181)
  t159 = (v21224 ^ v21222)
  t160 = (v21226 * v21222)
  t161 = (v21237 >> 0x3c)
  t162 = (v21246 >> 0x20)
  t163 = (v21248 >> (zext<64>(extract<7:0>(v21239)) & 0x3f))
  t164 = (v21255 ^ v21233)
  t165 = (v21262 * v21222)
  t166 = (v21269 ^ v21128)
  t167 = (v21280 ^ v21273)
  t168 = (v21282 | v21215)
  t169 = concat(0x0, ((v21353 == 1) ? 0x1 : 0x0))
  t170 = (v21370 ^ v21368)
  t171 = (v21372 * v21368)
  t172 = (v21383 >> 0x3c)
  t173 = (v21392 >> 0x20)
  t174 = (v21394 >> (zext<64>(extract<7:0>(v21385)) & 0x3f))
  t175 = (v21401 ^ v21379)
  t176 = (v21408 * v21368)
  t177 = (v21415 ^ v21128)
  t178 = (v21437 - v20645)
  t179 = (v21471 + v21463)
  t180 = zext<?>(v21671)
  t181 = zext<?>(v21674)
  t182 = zext<?>(v21682)
  t183 = (v21669 + v21691)
  t184 = (v21693 - v21683)
  t185 = (v21695 & v21705)
  t186 = (v21714 >> 0x22)
  t187 = (v21723 >> 0x21)
  t188 = zext<?>(v21732)
  t189 = zext<?>(v21748)
  t190 = (v21697 & v21705)
  t191 = zext<?>(v21772)
  t192 = zext<?>(v21781)
  t193 = (v21782 << 0x22)
  t194 = (v21790 | v21757)
  t195 = (v21804 - v21797)
  t196 = -(v21885)
  t197 = (v21918 - v21797)
  t198 = (v21940 - v21932)
  t199 = (v22188 - v22186)
  t200 = (v22223 - v22221)
  t201 = (v22478 - v22476)
  t202 = (v22683 + v21419)
  t203 = (v23020 * v23018)
  t204 = (v23026 >> 0x20)
  t205 = (v23035 >> 0x3c)
  t206 = (v23028 >> (zext<64>(extract<7:0>(v23037)) & 0x3f))
  t207 = (v23044 ^ v23022)
  t208 = (v23053 * v23018)
  t209 = (v23060 ^ v23014)
  t210 = (v23085 * v23064)
  t211 = -(v23087)
  t212 = (v23103 * v23064)
  t213 = (v23109 ^ v23014)
  t214 = (v23111 ^ v23105)
  t215 = (v23125 * v23064)
  t216 = (v23131 - v23127)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v2847)
  t302 = extract<55:48>(v2847)
  t303 = extract<47:40>(v2847)
  t304 = extract<39:32>(v2847)
  t305 = extract<31:24>(v2847)
  t306 = extract<23:16>(v2847)
  t307 = extract<15:8>(v2847)
  t308 = extract<31:0>(v2792)
  t309 = (v2983 & 0x7ffffff)
  t310 = extract<31:24>(v2986)
  t311 = extract<23:16>(v2986)
  t312 = extract<15:8>(v2986)
  t313 = extract<31:0>((0x4 + v2792))
  t314 = (v3003 & 0x7ffffff)
  t315 = extract<63:56>(v3016)
  t316 = extract<55:48>(v3016)
  t317 = extract<47:40>(v3016)
  t318 = extract<39:32>(v3016)
  t319 = extract<31:24>(v3016)
  t320 = extract<23:16>(v3016)
  t321 = extract<15:8>(v3016)
  t322 = extract<31:0>(v3016)
  t323 = (v3034 & 0x7ffffff)
  t324 = extract<31:24>(v3037)
  t325 = extract<23:16>(v3037)
  t326 = extract<15:8>(v3037)
  t327 = (v3006 - v2986)
  t328 = (v3062 + zext<?>(v3056))
  t329 = (v3065 & 0x7ffffff)
  t330 = extract<63:56>(v3100)
  t331 = extract<55:48>(v3100)
  t332 = extract<47:40>(v3100)
  t333 = extract<39:32>(v3100)
  t334 = extract<31:24>(v3100)
  t335 = extract<23:16>(v3100)
  t336 = extract<15:8>(v3100)
  t337 = (v3090 - v3037)
  t338 = extract<63:56>(v3152)
  t339 = extract<55:48>(v3152)
  t340 = extract<47:40>(v3152)
  t341 = extract<39:32>(v3152)
  t342 = extract<31:24>(v3152)
  t343 = extract<23:16>(v3152)
  t344 = extract<15:8>(v3152)
  t345 = extract<63:56>(v3165)
  t346 = extract<55:48>(v3165)
  t347 = extract<47:40>(v3165)
  t348 = extract<39:32>(v3165)
  t349 = extract<31:24>(v3165)
  t350 = extract<23:16>(v3165)
  t351 = extract<15:8>(v3165)
  t352 = extract<63:56>(v3191)
  t353 = extract<55:48>(v3191)
  t354 = extract<47:40>(v3191)
  t355 = extract<39:32>(v3191)
  t356 = extract<31:24>(v3191)
  t357 = extract<23:16>(v3191)
  t358 = extract<15:8>(v3191)
  t359 = extract<63:56>(v3217)
  t360 = extract<55:48>(v3217)
  t361 = extract<47:40>(v3217)
  t362 = extract<39:32>(v3217)
  t363 = extract<31:24>(v3217)
  t364 = extract<23:16>(v3217)
  t365 = extract<15:8>(v3217)
  t366 = extract<63:56>(v3243)
  t367 = extract<55:48>(v3243)
  t368 = extract<47:40>(v3243)
  t369 = extract<39:32>(v3243)
  t370 = extract<31:24>(v3243)
  t371 = extract<23:16>(v3243)
  t372 = extract<15:8>(v3243)
  t373 = extract<63:56>(v3256)
  t374 = extract<55:48>(v3256)
  t375 = extract<47:40>(v3256)
  t376 = extract<39:32>(v3256)
  t377 = extract<31:24>(v3256)
  t378 = extract<23:16>(v3256)
  t379 = extract<15:8>(v3256)
  t380 = extract<63:56>(v3269)
  t381 = extract<55:48>(v3269)
  t382 = extract<47:40>(v3269)
  t383 = extract<39:32>(v3269)
  t384 = extract<31:24>(v3269)
  t385 = extract<23:16>(v3269)
  t386 = extract<15:8>(v3269)
  t387 = extract<63:56>(v3282)
  t388 = extract<55:48>(v3282)
  t389 = extract<47:40>(v3282)
  t390 = extract<39:32>(v3282)
  t391 = extract<31:24>(v3282)
  t392 = extract<23:16>(v3282)
  t393 = extract<15:8>(v3282)
  t394 = extract<63:56>(v3295)
  t395 = extract<55:48>(v3295)
  t396 = extract<47:40>(v3295)
  t397 = extract<39:32>(v3295)
  t398 = extract<31:24>(v3295)
  t399 = extract<23:16>(v3295)
  t400 = extract<15:8>(v3295)
  t401 = extract<63:56>(v3308)
  t402 = extract<55:48>(v3308)
  t403 = extract<47:40>(v3308)
  t404 = extract<39:32>(v3308)
  t405 = extract<31:24>(v3308)
  t406 = extract<23:16>(v3308)
  t407 = extract<15:8>(v3308)
  t408 = extract<31:0>(v3107)
  t409 = (extract<15:0>(v3107) + zext<?>(v3122))
  t410 = zext<?>(v3338)
  t411 = extract<63:56>(v2792)
  t412 = extract<55:48>(v2792)
  t413 = extract<47:40>(v2792)
  t414 = extract<39:32>(v2792)
  t415 = extract<31:24>(v2792)
  t416 = extract<23:16>(v2792)
  t417 = extract<15:8>(v2792)
  t418 = extract<63:56>(v4256)
  t419 = extract<55:48>(v4256)
  t420 = extract<47:40>(v4256)
  t421 = extract<39:32>(v4256)
  t422 = extract<31:24>(v4256)
  t423 = extract<23:16>(v4256)
  t424 = extract<15:8>(v4256)
  t425 = extract<63:56>(v3992)
  t426 = extract<55:48>(v3992)
  t427 = extract<47:40>(v3992)
  t428 = extract<39:32>(v3992)
  t429 = extract<31:24>(v3992)
  t430 = extract<23:16>(v3992)
  t431 = extract<15:8>(v3992)
  t432 = extract<63:56>(v4342)
  t433 = extract<55:48>(v4342)
  t434 = extract<47:40>(v4342)
  t435 = extract<39:32>(v4342)
  t436 = extract<31:24>(v4342)
  t437 = extract<23:16>(v4342)
  t438 = extract<15:8>(v4342)
  t439 = extract<63:56>(v4430)
  t440 = extract<55:48>(v4430)
  t441 = extract<47:40>(v4430)
  t442 = extract<39:32>(v4430)
  t443 = extract<31:24>(v4430)
  t444 = extract<23:16>(v4430)
  t445 = extract<15:8>(v4430)
  t446 = extract<63:56>(v4474)
  t447 = extract<55:48>(v4474)
  t448 = extract<47:40>(v4474)
  t449 = extract<39:32>(v4474)
  t450 = extract<31:24>(v4474)
  t451 = extract<23:16>(v4474)
  t452 = extract<15:8>(v4474)
  t453 = extract<63:56>(v4518)
  t454 = extract<55:48>(v4518)
  t455 = extract<47:40>(v4518)
  t456 = extract<39:32>(v4518)
  t457 = extract<31:24>(v4518)
  t458 = extract<23:16>(v4518)
  t459 = extract<15:8>(v4518)
  t460 = extract<63:56>(v4562)
  t461 = extract<55:48>(v4562)
  t462 = extract<47:40>(v4562)
  t463 = extract<39:32>(v4562)
  t464 = extract<31:24>(v4562)
  t465 = extract<23:16>(v4562)
  t466 = extract<15:8>(v4562)
  t467 = (extract<31:0>(v4662) & 0x3ff)
  t468 = (extract<31:0>(v4688) & 0x3ffff)
  t469 = (v4697 << 0xa)
  t470 = (extract<31:0>(v4658) & 0x3ffff)
  t471 = (v4782 << 0xa)
  t472 = (extract<31:0>(v4780) & 0x3fc0000)
  t473 = (v4813 - v4791)
  t474 = extract<31:0>((v4902 + v4895))
  t475 = (extract<31:0>(v4902) & extract<31:0>(v4895))
  t476 = (v4909 - v4912)
  t477 = extract<63:56>(v4885)
  t478 = extract<55:48>(v4885)
  t479 = extract<47:40>(v4885)
  t480 = extract<39:32>(v4885)
  t481 = extract<31:24>(v4885)
  t482 = extract<23:16>(v4885)
  t483 = extract<15:8>(v4885)
  t484 = extract<63:56>(v4951)
  t485 = extract<55:48>(v4951)
  t486 = extract<47:40>(v4951)
  t487 = extract<39:32>(v4951)
  t488 = extract<31:24>(v4951)
  t489 = extract<23:16>(v4951)
  t490 = extract<15:8>(v4951)
  t491 = (v4931 - v4865)
  t492 = (v4920 + zext<?>(v4971))
  t493 = (v4931 - v4951)
  t494 = (v4977 - zext<?>(v4988))
  t495 = extract<63:56>(v4995)
  t496 = extract<55:48>(v4995)
  t497 = extract<47:40>(v4995)
  t498 = extract<39:32>(v4995)
  t499 = extract<31:24>(v4994)
  t500 = extract<23:16>(v4994)
  t501 = extract<15:8>(v4994)
  t502 = (v5016 - 0x6)
  t503 = (v4994 + zext<?>(v5025))
  t504 = extract<31:0>((0x6 + v5113))
  t505 = (v5115 & 0x7ffffff)
  t506 = (v5120 - v2986)
  t507 = (extract<31:0>(v5136) + zext<?>(v5130))
  t508 = (0x7ffffff & v5138)
  t509 = (v5147 - v3037)
  t510 = (extract<15:0>(v5177) + zext<?>(v5171))
  t511 = zext<?>(v5209)
  t512 = extract<63:56>(v5977)
  t513 = extract<55:48>(v5977)
  t514 = extract<47:40>(v5977)
  t515 = extract<39:32>(v5977)
  t516 = extract<31:24>(v5977)
  t517 = extract<23:16>(v5977)
  t518 = extract<15:8>(v5977)
  t519 = (extract<31:0>(v7375) & 0x6903480)
  t520 = (v7390 - v7357)
  t521 = (extract<31:0>(v7412) | v7382)
  t522 = (v7357 - v7350)
  t523 = (extract<31:0>(v7366) + zext<?>(v7424))
  t524 = (v7430 - v7414)
  t525 = (v7439 + 0x7481a40)
  t526 = extract<63:56>(v7464)
  t527 = extract<55:48>(v7464)
  t528 = extract<47:40>(v7464)
  t529 = extract<39:32>(v7464)
  t530 = extract<31:24>(v7464)
  t531 = extract<23:16>(v7464)
  t532 = extract<15:8>(v7464)
  t533 = extract<63:56>(v9887)
  t534 = extract<55:48>(v9887)
  t535 = extract<47:40>(v9887)
  t536 = extract<39:32>(v9887)
  t537 = extract<31:24>(v9887)
  t538 = extract<23:16>(v9887)
  t539 = extract<15:8>(v9887)
  t540 = extract<63:56>(v10597)
  t541 = extract<55:48>(v10597)
  t542 = extract<47:40>(v10597)
  t543 = extract<39:32>(v10597)
  t544 = extract<31:24>(v10597)
  t545 = extract<23:16>(v10597)
  t546 = extract<15:8>(v10597)
  t547 = (v10627 - v10625)
  t548 = (extract<31:0>(v10651) + v4994)
  t549 = (v4994 | 0x3ffff)
  t550 = (v10649 - v10486)
  t551 = (v10655 - (v10666 + zext<?>(v10676)))
  t552 = (v10682 + 0x3ffff)
  t553 = extract<63:56>(v10759)
  t554 = extract<55:48>(v10759)
  t555 = extract<47:40>(v10759)
  t556 = extract<39:32>(v10759)
  t557 = extract<31:24>(v10759)
  t558 = extract<23:16>(v10759)
  t559 = extract<15:8>(v10759)
  t560 = extract<63:56>(v10816)
  t561 = extract<55:48>(v10816)
  t562 = extract<47:40>(v10816)
  t563 = extract<39:32>(v10816)
  t564 = extract<31:24>(v10816)
  t565 = extract<23:16>(v10816)
  t566 = extract<15:8>(v10816)
  t567 = extract<63:56>(v12135)
  t568 = extract<55:48>(v12135)
  t569 = extract<47:40>(v12135)
  t570 = extract<39:32>(v12135)
  t571 = extract<31:24>(v12135)
  t572 = extract<23:16>(v12135)
  t573 = extract<15:8>(v12135)
  t574 = extract<63:56>(v12148)
  t575 = extract<55:48>(v12148)
  t576 = extract<47:40>(v12148)
  t577 = extract<39:32>(v12148)
  t578 = extract<31:24>(v12148)
  t579 = extract<23:16>(v12148)
  t580 = extract<15:8>(v12148)
  t581 = extract<63:56>(v10792)
  t582 = extract<55:48>(v10792)
  t583 = extract<47:40>(v10792)
  t584 = extract<39:32>(v10792)
  t585 = extract<31:24>(v10792)
  t586 = extract<23:16>(v10792)
  t587 = extract<15:8>(v10792)
  t588 = extract<63:56>(v12172)
  t589 = extract<55:48>(v12172)
  t590 = extract<47:40>(v12172)
  t591 = extract<39:32>(v12172)
  t592 = extract<31:24>(v12172)
  t593 = extract<23:16>(v12172)
  t594 = extract<15:8>(v12172)
  t595 = extract<63:56>(v11636)
  t596 = extract<55:48>(v11636)
  t597 = extract<47:40>(v11636)
  t598 = extract<39:32>(v11636)
  t599 = extract<31:24>(v11636)
  t600 = extract<23:16>(v11636)
  t601 = extract<15:8>(v11636)
  t602 = extract<63:56>(v11879)
  t603 = extract<55:48>(v11879)
  t604 = extract<47:40>(v11879)
  t605 = extract<39:32>(v11879)
  t606 = extract<31:24>(v11879)
  t607 = extract<23:16>(v11879)
  t608 = extract<15:8>(v11879)
  t609 = extract<63:56>(v12086)
  t610 = extract<55:48>(v12086)
  t611 = extract<47:40>(v12086)
  t612 = extract<39:32>(v12086)
  t613 = extract<31:24>(v12086)
  t614 = extract<23:16>(v12086)
  t615 = extract<15:8>(v12086)
  t616 = extract<63:56>(v12540)
  t617 = extract<55:48>(v12540)
  t618 = extract<47:40>(v12540)
  t619 = extract<39:32>(v12540)
  t620 = extract<31:24>(v12540)
  t621 = extract<23:16>(v12540)
  t622 = extract<15:8>(v12540)
  t623 = extract<63:56>(v12875)
  t624 = extract<55:48>(v12875)
  t625 = extract<47:40>(v12875)
  t626 = extract<39:32>(v12875)
  t627 = extract<31:24>(v12875)
  t628 = extract<23:16>(v12875)
  t629 = extract<15:8>(v12875)
  t630 = extract<63:56>(v12888)
  t631 = extract<55:48>(v12888)
  t632 = extract<47:40>(v12888)
  t633 = extract<39:32>(v12888)
  t634 = extract<31:24>(v12888)
  t635 = extract<23:16>(v12888)
  t636 = extract<15:8>(v12888)
  t637 = extract<63:56>(v12914)
  t638 = extract<55:48>(v12914)
  t639 = extract<47:40>(v12914)
  t640 = extract<39:32>(v12914)
  t641 = extract<31:24>(v12914)
  t642 = extract<23:16>(v12914)
  t643 = extract<15:8>(v12914)
  t644 = extract<63:56>(v12927)
  t645 = extract<55:48>(v12927)
  t646 = extract<47:40>(v12927)
  t647 = extract<39:32>(v12927)
  t648 = extract<31:24>(v12927)
  t649 = extract<23:16>(v12927)
  t650 = extract<15:8>(v12927)
  t651 = extract<63:56>(v12953)
  t652 = extract<55:48>(v12953)
  t653 = extract<47:40>(v12953)
  t654 = extract<39:32>(v12953)
  t655 = extract<31:24>(v12953)
  t656 = extract<23:16>(v12953)
  t657 = extract<15:8>(v12953)
  t658 = extract<63:56>(v12979)
  t659 = extract<55:48>(v12979)
  t660 = extract<47:40>(v12979)
  t661 = extract<39:32>(v12979)
  t662 = extract<31:24>(v12979)
  t663 = extract<23:16>(v12979)
  t664 = extract<15:8>(v12979)
  t665 = extract<63:56>(v12992)
  t666 = extract<55:48>(v12992)
  t667 = extract<47:40>(v12992)
  t668 = extract<39:32>(v12992)
  t669 = extract<31:24>(v12992)
  t670 = extract<23:16>(v12992)
  t671 = extract<15:8>(v12992)
  t672 = extract<63:56>(v13005)
  t673 = extract<55:48>(v13005)
  t674 = extract<47:40>(v13005)
  t675 = extract<39:32>(v13005)
  t676 = extract<31:24>(v13005)
  t677 = extract<23:16>(v13005)
  t678 = extract<15:8>(v13005)
  t679 = extract<63:56>(v13018)
  t680 = extract<55:48>(v13018)
  t681 = extract<47:40>(v13018)
  t682 = extract<39:32>(v13018)
  t683 = extract<31:24>(v13018)
  t684 = extract<23:16>(v13018)
  t685 = extract<15:8>(v13018)
  t686 = extract<63:56>(v21419)
  t687 = extract<55:48>(v21419)
  t688 = extract<47:40>(v21419)
  t689 = extract<39:32>(v21419)
  t690 = extract<31:24>(v21419)
  t691 = extract<23:16>(v21419)
  t692 = extract<15:8>(v21419)
  t693 = extract<31:0>(v21669)
  t694 = (v21671 & 0x418a83f6)
  t695 = (v21674 + v21674)
  t696 = (extract<31:0>(v21725) & 0x2709d22d)
  t697 = (v21707 - v21691)
  t698 = (extract<31:0>(v21716) + zext<?>(v21742))
  t699 = (v21707 - v21757)
  t700 = (v21748 - (v21732 + zext<?>(v21766)))
  t701 = (v21772 + 0x1384e916)
  t702 = extract<63:56>(v21829)
  t703 = extract<55:48>(v21829)
  t704 = extract<47:40>(v21829)
  t705 = extract<39:32>(v21829)
  t706 = extract<31:24>(v21829)
  t707 = extract<23:16>(v21829)
  t708 = extract<15:8>(v21829)
  t709 = extract<63:56>(v21899)
  t710 = extract<55:48>(v21899)
  t711 = extract<47:40>(v21899)
  t712 = extract<39:32>(v21899)
  t713 = extract<31:24>(v21899)
  t714 = extract<23:16>(v21899)
  t715 = extract<15:8>(v21899)
  t716 = extract<63:56>(v21954)
  t717 = extract<55:48>(v21954)
  t718 = extract<47:40>(v21954)
  t719 = extract<39:32>(v21954)
  t720 = extract<31:24>(v21954)
  t721 = extract<23:16>(v21954)
  t722 = extract<15:8>(v21954)
  t723 = extract<63:56>(v22202)
  t724 = extract<55:48>(v22202)
  t725 = extract<47:40>(v22202)
  t726 = extract<39:32>(v22202)
  t727 = extract<31:24>(v22202)
  t728 = extract<23:16>(v22202)
  t729 = extract<15:8>(v22202)
  t730 = extract<63:56>(v22237)
  t731 = extract<55:48>(v22237)
  t732 = extract<47:40>(v22237)
  t733 = extract<39:32>(v22237)
  t734 = extract<31:24>(v22237)
  t735 = extract<23:16>(v22237)
  t736 = extract<15:8>(v22237)
  t737 = extract<63:56>(v22492)
  t738 = extract<55:48>(v22492)
  t739 = extract<47:40>(v22492)
  t740 = extract<39:32>(v22492)
  t741 = extract<31:24>(v22492)
  t742 = extract<23:16>(v22492)
  t743 = extract<15:8>(v22492)
  t744 = extract<63:56>(v22892)
  t745 = extract<55:48>(v22892)
  t746 = extract<47:40>(v22892)
  t747 = extract<39:32>(v22892)
  t748 = extract<31:24>(v22892)
  t749 = extract<23:16>(v22892)
  t750 = extract<15:8>(v22892)
  t751 = extract<63:56>(v22900)
  t752 = extract<55:48>(v22900)
  t753 = extract<47:40>(v22900)
  t754 = extract<39:32>(v22900)
  t755 = extract<31:24>(v22900)
  t756 = extract<23:16>(v22900)
  t757 = extract<15:8>(v22900)
  t758 = extract<63:56>(v22932)
  t759 = extract<55:48>(v22932)
  t760 = extract<47:40>(v22932)
  t761 = extract<39:32>(v22932)
  t762 = extract<31:24>(v22932)
  t763 = extract<23:16>(v22932)
  t764 = extract<15:8>(v22932)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14113d337: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ee5101: mov rbp, rsp
    rbp = v2770;

    // 0x141ee510b: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x141ee5110: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141ee5140: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141ee514c: mov rdx, rax
    rdx = v2843;

    // 0x141ee514f: sub rdx, r15
    rdx = t1;

    // 0x141ee5156: mov rcx, rdi
    rcx = v2839;

    // 0x141ee5159: mov r10, rdi
    r10 = v2839;

    // 0x141ee5171: mov r13, rsi
    r13 = v2794;

    // 0x141ee5178: mov rdi, r12
    rdi = v2673;

    // 0x141ee517b: mov r12, rax
    r12 = v2843;

    // 0x141ee5181: mov rax, r12
    rax = v2911;

    // 0x141ee51a3: add rdx, rsi
    rdx = v2954;

    // 0x141ee51ab: mov esi, r15d
    rsi = t2;

    // 0x141ee51ae: and esi, eax
    rsi = t3;

    // 0x141ee51b0: mov r11d, esi
    r11 = t3;

    // 0x141ee51b6: lea r10d, [r15 + 4]
    r10 = t4;

    // 0x141ee51ba: and r10d, eax
    r10 = t5;

    // 0x141ee51bd: mov rsi, r15
    rsi = v2792;

    // 0x141ee51c0: shr rsi, 0x1b
    rsi = t6;

    // 0x141ee51c8: mov ebx, esi
    rbx = t7;

    // 0x141ee51ca: and ebx, eax
    rbx = t8;

    // 0x141ee51d8: mov eax, esi
    rax = t9;

    // 0x141ee51da: adc eax, 0
    rax = t10;

    // 0x141ee51dd: mov esi, eax
    rsi = t10;

    // 0x141ee51df: shl rax, 0x1b
    rax = t11;

    // 0x141ee51e3: or r10, rax
    r10 = t12;

    // 0x141ee51e6: and esi, r9d
    rsi = t13;

    // 0x141ee51e9: mov rax, r15
    rax = v2792;

    // 0x141ee51ec: shr rax, 0x36
    rax = t14;

    // 0x141ee51f0: mov r9, rax
    r9 = v3100;

    // 0x141ee5200: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x141ee520a: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x141ee5215: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x141ee5228: mov rax, qword ptr [rdi + 0x88]
    rax = v2058;

    // 0x141ee5236: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x141ee5244: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x141ee5252: mov rax, qword ptr [rdi + 0xf0]
    rax = v2406;

    // 0x141ee5260: mov rax, qword ptr [rdi + 0xf8]
    rax = v2053;

    // 0x141ee526e: mov rax, qword ptr [rdi + 0x100]
    rax = v2055;

    // 0x141ee527c: mov rax, qword ptr [rdi + 0x120]
    rax = v2057;

    // 0x141ee5287: mov rax, qword ptr [rdi + 0x150]
    rax = v2403;

    // 0x141ee5295: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x141ee52a0: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x141ee52b2: mov eax, r9d
    rax = t15;

    // 0x141ee52b5: adc ax, 0
    rax = t16;

    // 0x141ee52c7: movzx eax, ax
    rax = t17;

    // 0x141ee52ca: shl rax, 0x36
    rax = t18;

    // 0x141ee52d8: and r10, rcx
    r10 = t19;

    // 0x141ee52db: or r10, rax
    r10 = t20;

    // 0x141ee52fb: mov r8, qword ptr [rbp - 0x20]
    r8 = v2839;

    // 0x141ee5306: add rsi, rcx
    rsi = v3398;

    // 0x141ee531f: sub rbx, r10
    rbx = t21;

    // 0x141ee532d: mov r14, rax
    r14 = v3457;

    // 0x141ee5330: mov r12, rax
    r12 = v3457;

    // 0x141ee5333: sub r14, r15
    r14 = t22;

    // 0x141ee5392: or r11, rsi
    r11 = v3617;

    // 0x141ee53be: or r11, rax
    r11 = v3675;

    // 0x141ee53cb: mov rdx, r11
    rdx = v3691;

    // 0x141ee53ce: xor rdx, rax
    rdx = v3698;

    // 0x141ee53d5: mov rcx, rdx
    rcx = v3709;

    // 0x141ee53dc: mov rdi, rdx
    rdi = v3709;

    // 0x141ee53f7: mov rdx, r11
    rdx = v3691;

    // 0x141ee53fa: xor rdx, rax
    rdx = v3749;

    // 0x141ee5401: mov rcx, rdx
    rcx = v3760;

    // 0x141ee5408: mov rsi, rdx
    rsi = v3760;

    // 0x141ee5426: mov rdx, r11
    rdx = v3691;

    // 0x141ee5429: xor rdx, rax
    rdx = v3807;

    // 0x141ee5430: mov rcx, rdx
    rcx = v3818;

    // 0x141ee5437: mov r8, rdx
    r8 = v3818;

    // 0x141ee5467: or rdx, rcx
    rdx = v3849;

    // 0x141ee5477: xor r11, rdx
    r11 = v3899;

    // 0x141ee547e: mov rcx, r11
    rcx = v3908;

    // 0x141ee5485: mov rdi, r11
    rdi = v3908;

    // 0x141ee54b0: imul r14, rcx
    r14 = v3463;

    // 0x141ee54b4: mov r9, rcx
    r9 = v3969;

    // 0x141ee54b7: mov rax, qword ptr [rbp - 0x10]
    rax = v2847;

    // 0x141ee54bb: sub rax, r14
    rax = t23;

    // 0x141ee54be: mov rsi, r15
    rsi = v2792;

    // 0x141ee54c8: add r14, r15
    r14 = t24;

    // 0x141ee54cb: mov r15, qword ptr [rbp - 0x20]
    r15 = v2839;

    // 0x141ee54e1: mov r11, qword ptr [rbp - 0x50]
    r11 = v2794;

    // 0x141ee54e8: mov rdi, r12
    rdi = v3461;

    // 0x141ee54eb: mov rdx, r12
    rdx = v3461;

    // 0x141ee54ee: mov r8, qword ptr [rbp - 0x78]
    r8 = v2841;

    // 0x141ee550d: imul rdx, r9
    rdx = v4067;

    // 0x141ee551e: mov r12, r15
    r12 = v4013;

    // 0x141ee5525: add rax, rcx
    rax = v4114;

    // 0x141ee553c: mov rax, rdi
    rax = v4032;

    // 0x141ee553f: sub rax, r10
    rax = t25;

    // 0x141ee5542: imul rax, r9
    rax = v4153;

    // 0x141ee5546: add r10, rax
    r10 = t26;

    // 0x141ee5549: sub rbx, rax
    rbx = t27;

    // 0x141ee555c: mov rcx, r8
    rcx = v4036;

    // 0x141ee5570: mov rbx, r11
    rbx = v4023;

    // 0x141ee5579: mov rdi, rcx
    rdi = v4202;

    // 0x141ee5591: mov rax, qword ptr [rbp - 0xf0]
    rax = v3256;

    // 0x141ee55e2: mov rax, qword ptr [rbp - 0x130]
    rax = v3243;

    // 0x141ee560e: mov rax, qword ptr [rbp - 0x40]
    rax = v3178;

    // 0x141ee5637: mov rax, qword ptr [rbp - 0xa8]
    rax = v3191;

    // 0x141ee5663: mov rax, qword ptr [rbp - 0x28]
    rax = v3295;

    // 0x141ee568c: mov rax, qword ptr [rbp - 0x70]
    rax = v3269;

    // 0x141ee56b5: mov rax, qword ptr [rbp - 0x140]
    rax = v3282;

    // 0x141ee5704: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3204;

    // 0x141ee571e: mov r9, qword ptr [rbp - 0x98]
    r9 = v3165;

    // 0x141ee5725: mov rcx, r9
    rcx = v4658;

    // 0x141ee5728: shr rcx, 0x1a
    rcx = t28;

    // 0x141ee5736: and rax, rcx
    rax = t29;

    // 0x141ee5739: and ecx, 0x3ff
    rcx = t30;

    // 0x141ee573f: mov r8, r9
    r8 = v4658;

    // 0x141ee5742: shr r8, 0x24
    r8 = t31;

    // 0x141ee574b: and r8d, esi
    r8 = t32;

    // 0x141ee574e: shl r8d, 0xa
    r8 = t33;

    // 0x141ee5752: or r8, rcx
    r8 = t34;

    // 0x141ee5755: or rax, r8
    rax = t35;

    // 0x141ee5758: mov r8, rdi
    r8 = v4594;

    // 0x141ee575b: mov rcx, rdx
    rcx = v4200;

    // 0x141ee5783: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4038;

    // 0x141ee578a: imul rdx, qword ptr [rbp - 0x38]
    rdx = v4768;

    // 0x141ee578f: mov rbx, r9
    rbx = v4658;

    // 0x141ee5792: and r9d, esi
    r9 = t36;

    // 0x141ee5795: shl r9d, 0xa
    r9 = t37;

    // 0x141ee5799: and ebx, 0x3fc0000
    rbx = t38;

    // 0x141ee579f: shl rbx, 0xa
    rbx = t39;

    // 0x141ee57a3: or rbx, r9
    rbx = t40;

    // 0x141ee57a9: adc rax, 0
    rax = t41;

    // 0x141ee57b1: mov r9, rax
    r9 = v4828;

    // 0x141ee57b4: shl r9, 0x24
    r9 = t42;

    // 0x141ee57b8: or r9, rbx
    r9 = t43;

    // 0x141ee57c5: and r8, r9
    r8 = t44;

    // 0x141ee57c8: mov r14, qword ptr [rbp - 0x128]
    r14 = v3152;

    // 0x141ee57cf: lea rsi, [r9 + r14]
    rsi = t45;

    // 0x141ee57d3: and r9, r14
    r9 = t46;

    // 0x141ee57d6: mov rbx, rsi
    rbx = v4874;

    // 0x141ee57d9: sub rsi, r9
    rsi = t47;

    // 0x141ee57dc: mov r9, r14
    r9 = v4872;

    // 0x141ee57df: shr r9, 0x25
    r9 = t48;

    // 0x141ee57e3: shr rax, 1
    rax = t49;

    // 0x141ee57e6: lea ecx, [rax + r9]
    rcx = t50;

    // 0x141ee57ea: and eax, r9d
    rax = t51;

    // 0x141ee57ed: sub ecx, eax
    rcx = t52;

    // 0x141ee57f9: and rbx, r9
    rbx = t53;

    // 0x141ee5803: mov rax, rsi
    rax = v4885;

    // 0x141ee5806: and rax, r9
    rax = t54;

    // 0x141ee5810: adc ecx, 0
    rcx = t55;

    // 0x141ee5816: sbb ecx, 0
    rcx = t56;

    // 0x141ee5820: lea rax, [rsi + 6]
    rax = t57;

    // 0x141ee5824: and rax, r9
    rax = t58;

    // 0x141ee582b: mov r8d, ecx
    r8 = t56;

    // 0x141ee582e: adc r8d, 0
    r8 = t59;

    // 0x141ee5832: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2841;

    // 0x141ee5839: add r15, rax
    r15 = t60;

    // 0x141ee583c: shl r8, 0x25
    r8 = t61;

    // 0x141ee5840: add r15, r8
    r15 = t62;

    // 0x141ee5843: sub r15, rdx
    r15 = t63;

    // 0x141ee5850: mov r14, r12
    r14 = v4122;

    // 0x141ee5853: add r10, r15
    r10 = v5091;

    // 0x141ee5856: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x141ee585d: lea r15d, [rax + 6]
    r15 = t64;

    // 0x141ee5866: and r15d, eax
    r15 = t65;

    // 0x141ee586d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3016;

    // 0x141ee5871: adc ecx, 0
    rcx = t66;

    // 0x141ee5874: and eax, ecx
    rax = t67;

    // 0x141ee5876: shl rcx, 0x1b
    rcx = t68;

    // 0x141ee587a: or r15, rcx
    r15 = t69;

    // 0x141ee5880: mov rax, qword ptr [rbp - 0x60]
    rax = v3100;

    // 0x141ee5884: adc ax, 0
    rax = t70;

    // 0x141ee589a: and r15, rcx
    r15 = t71;

    // 0x141ee589d: movzx eax, ax
    rax = t72;

    // 0x141ee58a0: shl rax, 0x36
    rax = t73;

    // 0x141ee58a4: or r15, rax
    r15 = t74;

    // 0x141ee58a7: mov rax, qword ptr [rbp - 0x90]
    rax = v4138;

    // 0x141ee58b7: mov rdi, rax
    rdi = v5227;

    // 0x141ee58c7: sub r11, r15
    r11 = t75;

    // 0x141ee590f: mov rax, qword ptr [rbp - 0xe8]
    rax = v4185;

    // 0x141ee591b: mov r10, rsi
    r10 = v5344;

    // 0x141ee592a: or r13, rdx
    r13 = v5409;

    // 0x141ee5952: or r13, rcx
    r13 = v5474;

    // 0x141ee595f: mov rdi, r13
    rdi = v5481;

    // 0x141ee5962: xor rdi, rsi
    rdi = v5488;

    // 0x141ee5969: mov rcx, rdi
    rcx = v5499;

    // 0x141ee5970: mov rdx, rdi
    rdx = v5499;

    // 0x141ee598b: mov r8, r13
    r8 = v5481;

    // 0x141ee598e: xor r8, rdi
    r8 = v5539;

    // 0x141ee5995: mov rcx, r8
    rcx = v5550;

    // 0x141ee599c: mov rsi, r8
    rsi = v5550;

    // 0x141ee59ba: mov r8, r13
    r8 = v5481;

    // 0x141ee59bd: xor r8, rdi
    r8 = v5597;

    // 0x141ee59c4: mov rcx, r8
    rcx = v5608;

    // 0x141ee59cb: mov r9, r8
    r9 = v5608;

    // 0x141ee59fb: or rdi, rcx
    rdi = v5639;

    // 0x141ee5a0c: xor r13, rdi
    r13 = v5689;

    // 0x141ee5a13: mov rcx, r13
    rcx = v5698;

    // 0x141ee5a1a: mov r8, r13
    r8 = v5698;

    // 0x141ee5a45: imul r11, rcx
    r11 = v5262;

    // 0x141ee5a49: mov r13, r12
    r13 = v5187;

    // 0x141ee5a4c: mov rdx, r12
    rdx = v5187;

    // 0x141ee5a4f: sub rdx, r15
    rdx = t76;

    // 0x141ee5a52: sub rdx, r11
    rdx = t77;

    // 0x141ee5a55: add r11, r15
    r11 = t78;

    // 0x141ee5ab2: sub r15, rdx
    r15 = t79;

    // 0x141ee5ab5: imul r15, rcx
    r15 = v5949;

    // 0x141ee5abc: sub r13, r15
    r13 = t80;

    // 0x141ee5abf: add r15, rdx
    r15 = t81;

    // 0x141ee5b3e: mov rdx, r10
    rdx = v5387;

    // 0x141ee5b41: mov r13, r10
    r13 = v5387;

    // 0x141ee5b44: xor rdx, rax
    rdx = v6184;

    // 0x141ee5b4b: mov rcx, rdx
    rcx = v6197;

    // 0x141ee5b52: mov rsi, rdx
    rsi = v6197;

    // 0x141ee5b63: mov r8, rsi
    r8 = v6233;

    // 0x141ee5b70: mov rdx, r10
    rdx = v5387;

    // 0x141ee5b73: xor rdx, rax
    rdx = v6239;

    // 0x141ee5b7a: mov rcx, rdx
    rcx = v6250;

    // 0x141ee5b81: mov rsi, rdx
    rsi = v6250;

    // 0x141ee5bc1: mov rsi, r10
    rsi = v5387;

    // 0x141ee5bc4: xor rsi, rdx
    rsi = v6343;

    // 0x141ee5bcb: mov rcx, rsi
    rcx = v6354;

    // 0x141ee5bd2: mov rdi, rsi
    rdi = v6354;

    // 0x141ee5be6: mov r9, r8
    r9 = v6237;

    // 0x141ee5c12: mov rdi, r10
    rdi = v5387;

    // 0x141ee5c15: xor rdi, rdx
    rdi = v6439;

    // 0x141ee5c1c: mov rcx, rdi
    rcx = v6450;

    // 0x141ee5c23: mov r8, rdi
    r8 = v6450;

    // 0x141ee5c59: mov rdx, r10
    rdx = v5387;

    // 0x141ee5c5c: xor rdx, r8
    rdx = v6522;

    // 0x141ee5c63: mov rcx, rdx
    rcx = v6533;

    // 0x141ee5c6a: mov r9, rdx
    r9 = v6533;

    // 0x141ee5c81: mov r11, r13
    r11 = v6188;

    // 0x141ee5c84: xor r11, r10
    r11 = v6569;

    // 0x141ee5c8b: mov rcx, r11
    rcx = v6580;

    // 0x141ee5c92: mov rdx, r11
    rdx = v6580;

    // 0x141ee5cb4: mov r10, r13
    r10 = v6188;

    // 0x141ee5cb7: xor r10, r8
    r10 = v6631;

    // 0x141ee5cbe: mov rcx, r10
    rcx = v6642;

    // 0x141ee5cc5: mov r11, r10
    r11 = v6642;

    // 0x141ee5d10: mov r9, r13
    r9 = v6188;

    // 0x141ee5d13: xor r9, r8
    r9 = v6745;

    // 0x141ee5d1a: mov rcx, r9
    rcx = v6756;

    // 0x141ee5d21: mov r10, r9
    r10 = v6756;

    // 0x141ee5d28: shr r10, cl
    r10 = v6771;

    // 0x141ee5d53: mov rbx, rcx
    rbx = v6827;

    // 0x141ee5d67: mov r10, r13
    r10 = v6188;

    // 0x141ee5d6a: xor r10, r9
    r10 = v6847;

    // 0x141ee5d71: mov rcx, r10
    rcx = v6858;

    // 0x141ee5d78: mov r8, r10
    r8 = v6858;

    // 0x141ee5d8f: mov r11, r13
    r11 = v6188;

    // 0x141ee5d92: xor r11, r10
    r11 = v6894;

    // 0x141ee5d99: mov rcx, r11
    rcx = v6905;

    // 0x141ee5da0: mov rdx, r11
    rdx = v6905;

    // 0x141ee5de0: mov r9, r13
    r9 = v6188;

    // 0x141ee5de3: xor r9, r8
    r9 = v6984;

    // 0x141ee5dea: mov rcx, r9
    rcx = v6995;

    // 0x141ee5df1: mov r10, r9
    r10 = v6995;

    // 0x141ee5df8: shr r10, cl
    r10 = v7010;

    // 0x141ee5e2e: mov r9, r13
    r9 = v6188;

    // 0x141ee5e31: xor r9, rax
    r9 = v7083;

    // 0x141ee5e38: mov rcx, r9
    rcx = v7094;

    // 0x141ee5e3f: mov r10, r9
    r10 = v7094;

    // 0x141ee5e79: mov rdx, rcx
    rdx = v7185;

    // 0x141ee5e9a: mov rax, rdx
    rax = v7192;

    // 0x141ee5e9d: or rax, rbx
    rax = v6834;

    // 0x141ee5ea0: or rax, rcx
    rax = v7237;

    // 0x141ee5ea3: mov r14, qword ptr [rbp - 0x10]
    r14 = v4038;

    // 0x141ee5eae: imul rdx, rax
    rdx = v7262;

    // 0x141ee5eb9: mov r11, qword ptr [rbp - 0x30]
    r11 = v4202;

    // 0x141ee5ed4: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3308;

    // 0x141ee5edb: mov rsi, r9
    rsi = v7292;

    // 0x141ee5ede: and rsi, rcx
    rsi = t82;

    // 0x141ee5ee1: add rsi, rsi
    rsi = t83;

    // 0x141ee5ee4: add rcx, r9
    rcx = t84;

    // 0x141ee5ee7: mov rdi, rcx
    rdi = v7311;

    // 0x141ee5eea: sub rcx, rsi
    rcx = t85;

    // 0x141ee5eed: mov r15, qword ptr [rbp - 0x20]
    r15 = v2839;

    // 0x141ee5efc: mov rsi, r9
    rsi = v7292;

    // 0x141ee5f09: and rsi, rdx
    rsi = t86;

    // 0x141ee5f0c: and rdi, rdx
    rdi = t87;

    // 0x141ee5f0f: mov r10, r9
    r10 = v7292;

    // 0x141ee5f12: shr r10, 0x25
    r10 = t88;

    // 0x141ee5f16: mov r8, r9
    r8 = v7292;

    // 0x141ee5f19: shr r8, 0x24
    r8 = t89;

    // 0x141ee5f1d: and r8d, 0x6903480
    r8 = t90;

    // 0x141ee5f24: and rcx, rdx
    rcx = t91;

    // 0x141ee5f2c: seta bl
    rbx = t92;

    // 0x141ee5f2f: or ebx, r8d
    rbx = t93;

    // 0x141ee5f35: adc r10d, 0
    r10 = t94;

    // 0x141ee5f39: sub r10d, ebx
    r10 = t95;

    // 0x141ee5f3c: add r10d, 0x7481a40
    r10 = t96;

    // 0x141ee5f43: shl r10, 0x25
    r10 = t97;

    // 0x141ee5f47: or r10, rcx
    r10 = t98;

    // 0x141ee5f4e: mov rcx, r14
    rcx = v7260;

    // 0x141ee5f58: imul rcx, rax
    rcx = v7484;

    // 0x141ee5f81: mov r8, r13
    r8 = v6188;

    // 0x141ee5f84: xor r8, rdi
    r8 = v7523;

    // 0x141ee5f8b: mov rcx, r8
    rcx = v7534;

    // 0x141ee5f92: mov rax, r8
    rax = v7534;

    // 0x141ee5fc8: mov r8, r13
    r8 = v6188;

    // 0x141ee5fcb: xor r8, rdi
    r8 = v7603;

    // 0x141ee5fd2: mov rcx, r8
    rcx = v7614;

    // 0x141ee5fd9: mov rsi, r8
    rsi = v7614;

    // 0x141ee5ff7: mov r8, r13
    r8 = v6188;

    // 0x141ee5ffa: xor r8, rdi
    r8 = v7661;

    // 0x141ee6001: mov rcx, r8
    rcx = v7672;

    // 0x141ee6008: mov r9, r8
    r9 = v7672;

    // 0x141ee601f: mov r10, rcx
    r10 = v7703;

    // 0x141ee604f: mov r11, qword ptr [rbp - 0x78]
    r11 = v2841;

    // 0x141ee606d: mov rcx, rdi
    rcx = v7743;

    // 0x141ee6081: mov r8, r13
    r8 = v6188;

    // 0x141ee6084: xor r8, rdi
    r8 = v7835;

    // 0x141ee608b: mov rcx, r8
    rcx = v7846;

    // 0x141ee6092: mov r9, r8
    r9 = v7846;

    // 0x141ee60ce: add rcx, r13
    rcx = v7929;

    // 0x141ee6100: mov rax, rcx
    rax = v7931;

    // 0x141ee611e: mov r8, rdx
    r8 = v8070;

    // 0x141ee6128: mov rcx, r8
    rcx = v8083;

    // 0x141ee612f: mov rsi, r8
    rsi = v8083;

    // 0x141ee6136: shr rsi, cl
    rsi = v8098;

    // 0x141ee6146: mov r14, rdx
    r14 = v8070;

    // 0x141ee6150: mov rcx, r14
    rcx = v8130;

    // 0x141ee6157: mov r8, r14
    r8 = v8130;

    // 0x141ee6179: mov r9, rdx
    r9 = v8070;

    // 0x141ee618a: mov rcx, r9
    rcx = v8203;

    // 0x141ee6191: mov r14, r9
    r14 = v8203;

    // 0x141ee61d3: mov rcx, rdx
    rcx = v8284;

    // 0x141ee61da: mov r14, rdx
    r14 = v8284;

    // 0x141ee6201: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6805;

    // 0x141ee621e: mov rcx, r10
    rcx = v7922;

    // 0x141ee6221: or rcx, rax
    rcx = v8381;

    // 0x141ee6224: mov rax, rcx
    rax = v8396;

    // 0x141ee6227: mov r12, rcx
    r12 = v8396;

    // 0x141ee622e: mov r10, qword ptr [rbp - 0x28]
    r10 = v7798;

    // 0x141ee625a: mov rdi, r13
    rdi = v6188;

    // 0x141ee625d: xor rdi, rsi
    rdi = v8452;

    // 0x141ee6264: mov rcx, rdi
    rcx = v8463;

    // 0x141ee626b: mov rdx, rdi
    rdx = v8463;

    // 0x141ee6286: mov r9, r13
    r9 = v6188;

    // 0x141ee6289: xor r9, rsi
    r9 = v8503;

    // 0x141ee6290: mov rcx, r9
    rcx = v8514;

    // 0x141ee6297: mov r8, r9
    r8 = v8514;

    // 0x141ee62d8: mov rbx, r13
    rbx = v6188;

    // 0x141ee62db: xor rbx, rdx
    rbx = v8596;

    // 0x141ee62e2: mov rcx, rbx
    rcx = v8618;

    // 0x141ee62e9: mov r14, rbx
    r14 = v8618;

    // 0x141ee6321: mov r14, r13
    r14 = v6188;

    // 0x141ee6324: xor r14, rdx
    r14 = v8693;

    // 0x141ee632b: mov rcx, r14
    rcx = v8704;

    // 0x141ee6332: mov r13, r14
    r13 = v8704;

    // 0x141ee6375: mov rdi, r10
    rdi = v8418;

    // 0x141ee637c: sub rdi, rax
    rdi = v8810;

    // 0x141ee637f: add rax, r15
    rax = v7790;

    // 0x141ee638a: add rdi, rax
    rdi = v8822;

    // 0x141ee638d: mov r14, rdi
    r14 = v8836;

    // 0x141ee639a: mov rax, r12
    rax = v8405;

    // 0x141ee63a5: add r15, rax
    r15 = v7790;

    // 0x141ee63a8: sub r11, rax
    r11 = v8862;

    // 0x141ee63b9: mov r9, qword ptr [rbp - 0x88]
    r9 = v3321;

    // 0x141ee63c0: mov rsi, r9
    rsi = v8888;

    // 0x141ee63c3: xor rsi, rdx
    rsi = v8886;

    // 0x141ee63ca: mov rcx, rsi
    rcx = v8899;

    // 0x141ee63d1: mov rdi, rsi
    rdi = v8899;

    // 0x141ee63db: add r11, r15
    r11 = v8866;

    // 0x141ee63de: mov r10, r11
    r10 = v8928;

    // 0x141ee63f2: mov rdx, r9
    rdx = v8888;

    // 0x141ee63f5: xor rdx, rsi
    rdx = v8949;

    // 0x141ee63fc: mov rcx, rdx
    rcx = v8960;

    // 0x141ee6403: mov rax, rdx
    rax = v8960;

    // 0x141ee641a: mov r11, r9
    r11 = v8888;

    // 0x141ee641d: xor r11, rdx
    r11 = v8996;

    // 0x141ee6424: mov rcx, r11
    rcx = v9007;

    // 0x141ee642b: mov r13, r11
    r13 = v9007;

    // 0x141ee6435: mov rcx, rax
    rcx = v8989;

    // 0x141ee6443: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2839;

    // 0x141ee6467: mov r11, r12
    r11 = v9092;

    // 0x141ee646d: mov r10, rcx
    r10 = v9085;

    // 0x141ee6477: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2794;

    // 0x141ee647d: mov rsi, rcx
    rsi = v9119;

    // 0x141ee64af: mov rax, r9
    rax = v8888;

    // 0x141ee64b2: xor rax, rdx
    rax = v9175;

    // 0x141ee64b9: mov rcx, rax
    rcx = v9186;

    // 0x141ee64c0: mov r13, rax
    r13 = v9186;

    // 0x141ee64d1: or r14, rsi
    r14 = v9173;

    // 0x141ee64fa: xor r9, rsi
    r9 = v9269;

    // 0x141ee6501: mov rcx, r9
    rcx = v9278;

    // 0x141ee6504: mov rax, r9
    rax = v9278;

    // 0x141ee650b: mov r13, r9
    r13 = v9278;

    // 0x141ee6515: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5996;

    // 0x141ee6523: mov r15, qword ptr [rbp - 0x168]
    r15 = v5977;

    // 0x141ee6559: or rax, rdx
    rax = v9369;

    // 0x141ee655c: or rax, r14
    rax = v9371;

    // 0x141ee6566: imul r11, rax
    r11 = v9096;

    // 0x141ee657a: mov rax, qword ptr [rbp - 0x18]
    rax = v8396;

    // 0x141ee657e: mov r9, rbx
    r9 = v9053;

    // 0x141ee658f: sub r12, r15
    r12 = v9444;

    // 0x141ee659e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8772;

    // 0x141ee65ae: mov r13, qword ptr [rbp - 0x60]
    r13 = v6188;

    // 0x141ee65b2: mov rdx, r13
    rdx = v9480;

    // 0x141ee65b5: xor rdx, rax
    rdx = v9478;

    // 0x141ee65bc: mov rcx, rdx
    rcx = v9491;

    // 0x141ee65c3: mov rdi, rdx
    rdi = v9491;

    // 0x141ee65eb: sub rdi, r15
    rdi = v9560;

    // 0x141ee65ee: sub rdi, r12
    rdi = v9568;

    // 0x141ee6608: mov r8, r13
    r8 = v9480;

    // 0x141ee660b: xor r8, rdi
    r8 = v9594;

    // 0x141ee6612: mov rcx, r8
    rcx = v9605;

    // 0x141ee6619: mov rdx, r8
    rdx = v9605;

    // 0x141ee6630: mov r10, r13
    r10 = v9480;

    // 0x141ee6633: xor r10, r9
    r10 = v9641;

    // 0x141ee663a: mov rcx, r10
    rcx = v9652;

    // 0x141ee6641: mov r8, r10
    r8 = v9652;

    // 0x141ee6663: mov r9, r13
    r9 = v9480;

    // 0x141ee6666: xor r9, rdi
    r9 = v9703;

    // 0x141ee666d: mov rcx, r9
    rcx = v9714;

    // 0x141ee6674: mov r10, r9
    r10 = v9714;

    // 0x141ee66c0: mov r8, r13
    r8 = v9480;

    // 0x141ee66c3: xor r8, rdi
    r8 = v9817;

    // 0x141ee66ca: mov rcx, r8
    rcx = v9828;

    // 0x141ee66d1: mov r9, r8
    r9 = v9828;

    // 0x141ee66f6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7464;

    // 0x141ee66fa: mov rdi, qword ptr [rbp - 0x160]
    rdi = v7331;

    // 0x141ee6705: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7573;

    // 0x141ee670c: mov r8, qword ptr [rbp - 0x30]
    r8 = v7761;

    // 0x141ee6714: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9055;

    // 0x141ee672a: mov r10, rsi
    r10 = v9936;

    // 0x141ee673b: mov r8, r13
    r8 = v9480;

    // 0x141ee673e: xor r8, rdi
    r8 = v9956;

    // 0x141ee6745: mov rcx, r8
    rcx = v9967;

    // 0x141ee674c: mov r9, r8
    r9 = v9967;

    // 0x141ee6763: sub r9, r15
    r9 = v10014;

    // 0x141ee6766: sub r9, r12
    r9 = v10022;

    // 0x141ee6769: sub r9, rax
    r9 = v10030;

    // 0x141ee6785: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6330;

    // 0x141ee6795: mov r8, r13
    r8 = v9480;

    // 0x141ee6798: xor r8, rdi
    r8 = v10074;

    // 0x141ee679f: mov rcx, r8
    rcx = v10085;

    // 0x141ee67a6: mov r9, r8
    r9 = v10085;

    // 0x141ee67c5: sub r9, r15
    r9 = v10136;

    // 0x141ee67c8: sub r9, r12
    r9 = v10144;

    // 0x141ee67cb: sub r9, rax
    r9 = v10152;

    // 0x141ee67ce: sub r9, rdx
    r9 = v10160;

    // 0x141ee67de: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7070;

    // 0x141ee67f8: xor r13, r8
    r13 = v10202;

    // 0x141ee67ff: mov rcx, r13
    rcx = v10211;

    // 0x141ee6806: mov r10, r13
    r10 = v10211;

    // 0x141ee681e: mov rcx, rsi
    rcx = v10067;

    // 0x141ee682f: mov rsi, rcx
    rsi = v10271;

    // 0x141ee6839: sub r10, r15
    r10 = v10295;

    // 0x141ee683c: sub r10, r12
    r10 = v10303;

    // 0x141ee683f: sub r10, rax
    r10 = v10311;

    // 0x141ee6842: sub r10, rdx
    r10 = v10319;

    // 0x141ee6845: sub r10, rdi
    r10 = v10327;

    // 0x141ee685c: add r11, r15
    r11 = v10353;

    // 0x141ee685f: add r11, r12
    r11 = v10361;

    // 0x141ee6862: add r11, rax
    r11 = v10369;

    // 0x141ee6865: add r11, rdx
    r11 = v10377;

    // 0x141ee6868: add r11, rdi
    r11 = v10385;

    // 0x141ee6878: mov rax, rbx
    rax = v10195;

    // 0x141ee6882: mov r10, rax
    r10 = v10413;

    // 0x141ee6889: add rdx, rcx
    rdx = v10403;

    // 0x141ee6890: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x141ee689c: mov r9, qword ptr [rbp - 0x198]
    r9 = v4995;

    // 0x141ee68a3: mov r14, r9
    r14 = v10475;

    // 0x141ee68a6: shl r14, 0x25
    r14 = t99;

    // 0x141ee68aa: mov r8, qword ptr [rbp - 0x70]
    r8 = v4951;

    // 0x141ee68ae: or r14, r8
    r14 = t100;

    // 0x141ee68b1: mov r11, r14
    r11 = v10488;

    // 0x141ee68b4: shr r11, cl
    r11 = t101;

    // 0x141ee68c8: mov rax, qword ptr [rbp - 0x128]
    rax = v3152;

    // 0x141ee68cf: sub r11, rax
    r11 = t102;

    // 0x141ee68d2: or rsi, qword ptr [rbp - 0x20]
    rsi = v9936;

    // 0x141ee68dd: mov r13, qword ptr [rbp - 0x10]
    r13 = v9779;

    // 0x141ee68e1: or r13, r10
    r13 = v10424;

    // 0x141ee68e4: or r13, rsi
    r13 = v10539;

    // 0x141ee68e7: mov r10, qword ptr [rbp - 0x18]
    r10 = v9422;

    // 0x141ee68f0: or rcx, r13
    rcx = v10566;

    // 0x141ee68f7: mov r15, rcx
    r15 = v10584;

    // 0x141ee68fa: add r11, rax
    r11 = v10529;

    // 0x141ee6901: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4885;

    // 0x141ee6908: dec rcx
    rcx = t103;

    // 0x141ee6915: and rcx, rsi
    rcx = t104;

    // 0x141ee691d: mov rsi, rcx
    rsi = v10627;

    // 0x141ee6920: setne al
    rax = t105;

    // 0x141ee6923: mov rcx, r9
    rcx = v10475;

    // 0x141ee6926: add eax, ecx
    rax = t106;

    // 0x141ee692e: or ecx, r9d
    rcx = t107;

    // 0x141ee6934: sbb eax, ecx
    rax = t108;

    // 0x141ee6936: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7573;

    // 0x141ee693d: mov rsi, qword ptr [rbp - 0x150]
    rsi = v9070;

    // 0x141ee694c: add eax, r9d
    rax = t109;

    // 0x141ee694f: shl rax, 0x25
    rax = t110;

    // 0x141ee6953: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3165;

    // 0x141ee695a: sub r8, rcx
    r8 = t111;

    // 0x141ee695d: add r8, rax
    r8 = t112;

    // 0x141ee6960: mov rax, r8
    rax = v10734;

    // 0x141ee696b: add rax, rcx
    rax = v10724;

    // 0x141ee6972: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x141ee6979: sub r14, rax
    r14 = t113;

    // 0x141ee6980: add r14, rax
    r14 = v10778;

    // 0x141ee6983: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3308;

    // 0x141ee698a: mov rax, qword ptr [rbp - 0xa8]
    rax = v3191;

    // 0x141ee6991: sub rcx, rax
    rcx = t114;

    // 0x141ee6998: add rcx, rax
    rcx = v10802;

    // 0x141ee69ac: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2841;

    // 0x141ee69cf: or rax, r13
    rax = v10873;

    // 0x141ee69d2: imul rax, rcx
    rax = v10845;

    // 0x141ee6a2a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6188;

    // 0x141ee6a82: mov rdx, rdi
    rdx = v11105;

    // 0x141ee6a8c: mov rcx, rdx
    rcx = v11118;

    // 0x141ee6a93: mov r8, rdx
    r8 = v11118;

    // 0x141ee6a9a: shr r8, cl
    r8 = v11133;

    // 0x141ee6aa7: mov rax, rdi
    rax = v11105;

    // 0x141ee6ab1: mov rcx, rax
    rcx = v11158;

    // 0x141ee6ab8: mov rsi, rax
    rsi = v11158;

    // 0x141ee6aea: mov r8, rdi
    r8 = v11105;

    // 0x141ee6af4: mov rcx, r8
    rcx = v11236;

    // 0x141ee6afb: mov r9, r8
    r9 = v11236;

    // 0x141ee6b30: mov rcx, rdi
    rcx = v11308;

    // 0x141ee6b37: mov r8, rdi
    r8 = v11308;

    // 0x141ee6b70: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9554;

    // 0x141ee6b7c: mov rsi, qword ptr [rbp - 0x188]
    rsi = v7902;

    // 0x141ee6b96: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8381;

    // 0x141ee6ba9: or rcx, rdx
    rcx = v11444;

    // 0x141ee6bac: add rax, r12
    rax = v10928;

    // 0x141ee6baf: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3217;

    // 0x141ee6bb6: sub rsi, rax
    rsi = t115;

    // 0x141ee6bc3: add rdx, rsi
    rdx = t116;

    // 0x141ee6bc6: imul rdx, rcx
    rdx = v11480;

    // 0x141ee6bd4: mov r9, qword ptr [rbp - 0x50]
    r9 = v2794;

    // 0x141ee6bde: sub rdi, rdx
    rdi = t117;

    // 0x141ee6beb: add rsi, rdi
    rsi = t118;

    // 0x141ee6bee: mov rdi, rsi
    rdi = v11521;

    // 0x141ee6c06: sub r8, rdx
    r8 = t119;

    // 0x141ee6c09: sub r8, rdi
    r8 = v11552;

    // 0x141ee6c16: add r9, r8
    r9 = t120;

    // 0x141ee6c21: add rdx, rax
    rdx = t121;

    // 0x141ee6c24: sub rsi, rdi
    rsi = v11521;

    // 0x141ee6c27: add rdx, rdi
    rdx = v11582;

    // 0x141ee6c2a: sub rsi, r9
    rsi = v11590;

    // 0x141ee6c2d: add rdx, r9
    rdx = v11598;

    // 0x141ee6c3a: add r10, rdx
    r10 = t122;

    // 0x141ee6c42: add r10, rsi
    r10 = v11624;

    // 0x141ee6c4f: mov rdi, qword ptr [rbp - 0x180]
    rdi = v8070;

    // 0x141ee6c5a: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3230;

    // 0x141ee6c61: sub rdi, rsi
    rdi = v11648;

    // 0x141ee6c64: mov rbx, qword ptr [rbp - 0x158]
    rbx = v9119;

    // 0x141ee6c6f: add rdi, rsi
    rdi = v11652;

    // 0x141ee6c72: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2841;

    // 0x141ee6c7a: mov r11, qword ptr [rbp - 0x48]
    r11 = v7464;

    // 0x141ee6c7e: sub r11, rdi
    r11 = v11682;

    // 0x141ee6c81: mov r15, qword ptr [rbp - 0x18]
    r15 = v9422;

    // 0x141ee6c85: mov rdx, r15
    rdx = v11692;

    // 0x141ee6c8c: sub rsi, rdi
    rsi = v11678;

    // 0x141ee6c8f: mov r8, rdi
    r8 = v11668;

    // 0x141ee6c92: sub rsi, rdx
    rsi = v11700;

    // 0x141ee6c95: mov rdi, rsi
    rdi = v11710;

    // 0x141ee6ca5: add r8, rdx
    r8 = v11696;

    // 0x141ee6ca8: sub r11, rdx
    r11 = v11684;

    // 0x141ee6cab: mov r9, qword ptr [rbp - 0x88]
    r9 = v9554;

    // 0x141ee6cb6: add r8, rsi
    r8 = v11748;

    // 0x141ee6cb9: mov rax, r11
    rax = v11738;

    // 0x141ee6cbc: sub rax, rsi
    rax = v11760;

    // 0x141ee6cc3: add rax, r8
    rax = v11752;

    // 0x141ee6cdd: mov r11, qword ptr [rbp - 0x60]
    r11 = v6188;

    // 0x141ee6cea: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3243;

    // 0x141ee6cf1: sub rsi, rdx
    rsi = t123;

    // 0x141ee6cf4: imul rsi, rcx
    rsi = v11839;

    // 0x141ee6cfb: sub r11, rsi
    r11 = t124;

    // 0x141ee6d02: add r11, rsi
    r11 = v11847;

    // 0x141ee6d05: add r11, rdx
    r11 = t125;

    // 0x141ee6d12: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x141ee6d19: mov r8, qword ptr [rbp - 0x140]
    r8 = v3282;

    // 0x141ee6d20: sub r8, rcx
    r8 = t126;

    // 0x141ee6d2d: add r8, rsi
    r8 = t127;

    // 0x141ee6d30: mov rdx, r8
    rdx = v11910;

    // 0x141ee6d37: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3217;

    // 0x141ee6d3e: sub rdi, rcx
    rdi = t128;

    // 0x141ee6d41: sub rdi, rdx
    rdi = v11926;

    // 0x141ee6d44: add rdi, rsi
    rdi = t129;

    // 0x141ee6d47: mov rsi, r15
    rsi = v11692;

    // 0x141ee6d4e: sub r8, rdx
    r8 = v11910;

    // 0x141ee6d51: sub r8, rsi
    r8 = v11956;

    // 0x141ee6d58: sub rdi, rsi
    rdi = v11942;

    // 0x141ee6d5b: sub rdi, r8
    rdi = v11976;

    // 0x141ee6d62: add rdx, rcx
    rdx = v11891;

    // 0x141ee6d65: add rdx, rsi
    rdx = v11996;

    // 0x141ee6d68: add rdx, r8
    rdx = v12004;

    // 0x141ee6d78: add rcx, rdi
    rcx = v12022;

    // 0x141ee6d7f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3308;

    // 0x141ee6d86: mov rdx, rdi
    rdx = v12053;

    // 0x141ee6d89: and rdx, 0xffffffffffffff00
    rdx = t130;

    // 0x141ee6d93: sub rdx, rdi
    rdx = t131;

    // 0x141ee6d96: add rdx, rsi
    rdx = t132;

    // 0x141ee6d9e: add rdx, rdi
    rdx = v12053;

    // 0x141ee6db4: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9249;

    // 0x141ee6dc2: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v2907;

    // 0x141ee6dc9: mov r13, qword ptr [rbp - 0x30]
    r13 = v10437;

    // 0x141ee6dd1: mov r8, qword ptr [rbp - 0x28]
    r8 = v10597;

    // 0x141ee6dda: mov r8, qword ptr [rbp - 0x70]
    r8 = v10759;

    // 0x141ee6de8: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10816;

    // 0x141ee6df7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10907;

    // 0x141ee6e0e: mov rax, qword ptr [rbp - 0x48]
    rax = v11774;

    // 0x141ee6e36: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9354;

    // 0x141ee6e43: mov rcx, rbx
    rcx = v11662;

    // 0x141ee6e46: or rcx, r9
    rcx = v11746;

    // 0x141ee6e53: sub rax, rdx
    rax = v12279;

    // 0x141ee6e5a: add rdx, qword ptr [rbp - 0x148]
    rdx = v3139;

    // 0x141ee6e6e: add rcx, rax
    rcx = v12303;

    // 0x141ee6e8d: mov rax, qword ptr [rbp - 0xd8]
    rax = v9378;

    // 0x141ee6e94: imul rcx, rax
    rcx = v12332;

    // 0x141ee6e98: imul rax, rdx
    rax = v12330;

    // 0x141ee6ead: sub rcx, rsi
    rcx = v12336;

    // 0x141ee6eb7: sub rcx, rdx
    rcx = v12358;

    // 0x141ee6ecd: sub rcx, rdi
    rcx = v12378;

    // 0x141ee6ee2: sub rcx, r9
    rcx = v12394;

    // 0x141ee6ef7: sub rcx, r10
    rcx = v12416;

    // 0x141ee6f09: add rax, rsi
    rax = v12458;

    // 0x141ee6f0c: add rax, rdx
    rax = v12466;

    // 0x141ee6f0f: add rax, rdi
    rax = v12474;

    // 0x141ee6f12: add rax, r9
    rax = v12482;

    // 0x141ee6f15: add rax, r10
    rax = v12490;

    // 0x141ee6f18: add rax, rcx
    rax = v12498;

    // 0x141ee6f32: pop rbp
    rbp = v2057;

    // 0x140e537ba: mov rbp, rsp
    rbp = v12545;

    // 0x140e537c4: mov r9, qword ptr [r12 + 0xa8]
    r9 = v12185;

    // 0x140e537cc: mov r10, qword ptr [r12 + 0x150]
    r10 = v12030;

    // 0x140e537d4: mov r11, qword ptr [r12 + 0x198]
    r11 = v12311;

    // 0x140e537e3: mov rdi, rcx
    rdi = v12573;

    // 0x140e537e6: mov rsi, rcx
    rsi = v12573;

    // 0x140e537ec: mov r14, rdi
    r14 = v12579;

    // 0x140e5387a: mov rsi, rdx
    rsi = v12728;

    // 0x140e5387d: imul rsi, r15
    rsi = v12736;

    // 0x140e538ae: sub rdx, r8
    rdx = v12777;

    // 0x140e538b1: add rcx, r8
    rcx = v12793;

    // 0x140e538b8: add rcx, rdx
    rcx = v12813;

    // 0x140e538be: or rax, rbx
    rax = v12833;

    // 0x140e538c5: imul rax, r14
    rax = v12587;

    // 0x140e538c9: mov rdx, qword ptr [r12]
    rdx = v12122;

    // 0x140e538d4: mov rdx, qword ptr [r12 + 8]
    rdx = v12135;

    // 0x140e538e0: mov rdx, qword ptr [r12 + 0x30]
    rdx = v12148;

    // 0x140e538f8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v10792;

    // 0x140e53904: mov rdx, qword ptr [r12 + 0x88]
    rdx = v12172;

    // 0x140e53913: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e53922: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v11636;

    // 0x140e53931: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v12209;

    // 0x140e53940: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v11879;

    // 0x140e5394f: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140e5395e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140e5396d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v12086;

    // 0x140e539b0: mov r9, r11
    r9 = v12571;

    // 0x140e539c7: mov rcx, r14
    rcx = v12587;

    // 0x140e539e5: mov r14, rcx
    r14 = v13131;

    // 0x140e539e8: mov r11, r15
    r11 = v12639;

    // 0x140e539ef: imul r14, r15
    r14 = v13150;

    // 0x140e539f3: mov rax, rdx
    rax = v13089;

    // 0x140e53a07: sub rcx, rax
    rcx = v13194;

    // 0x140e53a0a: mov r15, rcx
    r15 = v13202;

    // 0x140e53a2e: add r14, rax
    r14 = v13252;

    // 0x140e53a42: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12688;

    // 0x140e53a56: mov rcx, rax
    rcx = v13300;

    // 0x140e53a59: imul rcx, r11
    rcx = v13308;

    // 0x140e53a8e: sub rax, rsi
    rax = v13349;

    // 0x140e53a91: add rdi, rsi
    rdi = v13365;

    // 0x140e53a9c: add rdi, rax
    rdi = v13385;

    // 0x140e53a9f: mov rax, r8
    rax = v13046;

    // 0x140e53aa4: mov r8, qword ptr [rbp - 0x10]
    r8 = v13031;

    // 0x140e53ab5: mov rdx, rax
    rdx = v13416;

    // 0x140e53abb: mov r13, rcx
    r13 = v13422;

    // 0x140e53ae3: mov rax, rdx
    rax = v13438;

    // 0x140e53b09: mov r15, r13
    r15 = v13442;

    // 0x140e53b4a: mov r11, qword ptr [rbp - 0x28]
    r11 = v13438;

    // 0x140e53b54: mov r11, qword ptr [rbp - 0x10]
    r11 = v13031;

    // 0x140e53b84: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13463;

    // 0x140e53bd0: mov rcx, rsi
    rcx = v13781;

    // 0x140e53be4: mov rdi, rsi
    rdi = v13781;

    // 0x140e53bfe: mov rcx, r8
    rcx = v13777;

    // 0x140e53c20: or rax, rdx
    rax = v13983;

    // 0x140e53c58: mov r13, r11
    r13 = v14097;

    // 0x140e53c6c: or rax, r13
    rax = v14107;

    // 0x140e53cb1: or rax, rcx
    rax = v14212;

    // 0x140e53cbe: mov rdi, rax
    rdi = v14228;

    // 0x140e53cc1: xor rdi, rsi
    rdi = v14235;

    // 0x140e53cc8: mov rcx, rdi
    rcx = v14246;

    // 0x140e53ccf: mov rdx, rdi
    rdx = v14246;

    // 0x140e53cea: mov r8, rax
    r8 = v14228;

    // 0x140e53ced: xor r8, rdi
    r8 = v14286;

    // 0x140e53cf4: mov rcx, r8
    rcx = v14297;

    // 0x140e53cfb: mov rsi, r8
    rsi = v14297;

    // 0x140e53d19: mov r8, rax
    r8 = v14228;

    // 0x140e53d1c: xor r8, rdi
    r8 = v14344;

    // 0x140e53d23: mov rcx, r8
    rcx = v14355;

    // 0x140e53d2a: mov r11, r8
    r11 = v14355;

    // 0x140e53d5a: or rdi, rcx
    rdi = v14386;

    // 0x140e53d6b: xor rax, rdi
    rax = v14436;

    // 0x140e53d72: mov rcx, rax
    rcx = v14445;

    // 0x140e53d79: mov r8, rax
    r8 = v14445;

    // 0x140e53da8: mov rdx, rax
    rdx = v14506;

    // 0x140e53dab: imul rdx, qword ptr [rbp - 8]
    rdx = v13480;

    // 0x140e53db7: mov rax, qword ptr [rbp - 0x18]
    rax = v12587;

    // 0x140e53dc2: mov rcx, rax
    rcx = v14543;

    // 0x140e53dc5: imul rcx, qword ptr [rbp - 0x38]
    rcx = v14562;

    // 0x140e53dd1: mov rax, qword ptr [rbp - 0xe8]
    rax = v12569;

    // 0x140e53deb: mov r15, qword ptr [rbp - 0x10]
    r15 = v13031;

    // 0x140e53e05: mov r14, qword ptr [rbp - 0x28]
    r14 = v13438;

    // 0x140e53e1e: mov rdi, qword ptr [rbp - 0x108]
    rdi = v13442;

    // 0x140e53eb2: add rax, qword ptr [rbp - 0xd0]
    rax = v13983;

    // 0x140e53eb9: mov r10, qword ptr [rbp - 0xc8]
    r10 = v13781;

    // 0x140e53ed2: mov r8, qword ptr [rbp - 0x80]
    r8 = v13924;

    // 0x140e53edd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13777;

    // 0x140e53ef2: mov r11, rdi
    r11 = v15013;

    // 0x140e53f0e: mov r9, r8
    r9 = v15067;

    // 0x140e53f22: or rax, r9
    rax = v15077;

    // 0x140e53f63: or rax, rcx
    rax = v15176;

    // 0x140e53f70: mov r8, rax
    r8 = v15192;

    // 0x140e53f73: xor r8, rdx
    r8 = v15199;

    // 0x140e53f7a: mov rcx, r8
    rcx = v15210;

    // 0x140e53f81: mov rsi, r8
    rsi = v15210;

    // 0x140e53f88: shr rsi, cl
    rsi = v15225;

    // 0x140e53f9c: mov r9, rax
    r9 = v15192;

    // 0x140e53f9f: xor r9, r8
    r9 = v15250;

    // 0x140e53fa6: mov rcx, r9
    rcx = v15261;

    // 0x140e53fad: mov rdx, r9
    rdx = v15261;

    // 0x140e53fcb: mov r9, rax
    r9 = v15192;

    // 0x140e53fce: xor r9, r8
    r9 = v15308;

    // 0x140e53fd5: mov rcx, r9
    rcx = v15319;

    // 0x140e53fdc: mov r10, r9
    r10 = v15319;

    // 0x140e5400c: or r8, rcx
    r8 = v15350;

    // 0x140e5401c: xor rax, r8
    rax = v15400;

    // 0x140e54023: mov rcx, rax
    rcx = v15409;

    // 0x140e5402a: mov r9, rax
    r9 = v15409;

    // 0x140e54058: mov rax, r15
    rax = v15470;

    // 0x140e5405b: imul rax, qword ptr [rbp - 8]
    rax = v13480;

    // 0x140e54067: mov rdx, qword ptr [rbp - 0x110]
    rdx = v14564;

    // 0x140e54071: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14543;

    // 0x140e54078: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v12658;

    // 0x140e54083: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v14589;

    // 0x140e5408a: add rdx, rax
    rdx = v15517;

    // 0x140e5408d: sub rcx, rax
    rcx = v15503;

    // 0x140e54090: mov r12, qword ptr [rbp - 0x60]
    r12 = v12606;

    // 0x140e540a9: mov r9, qword ptr [rbp - 0x68]
    r9 = v13077;

    // 0x140e540b7: mov r13, qword ptr [rbp - 0xc0]
    r13 = v12567;

    // 0x140e540c1: mov rsi, rax
    rsi = v15569;

    // 0x140e540d4: mov r14, qword ptr [rbp - 0x20]
    r14 = v14506;

    // 0x140e540d8: imul rsi, r14
    rsi = v15589;

    // 0x140e540e0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12688;

    // 0x140e540f7: mov r9, rax
    r9 = v15569;

    // 0x140e5410d: imul r10, r15
    r10 = v15644;

    // 0x140e5411e: mov r9, rdx
    r9 = v15615;

    // 0x140e54121: mov r11, qword ptr [rbp - 0x38]
    r11 = v12639;

    // 0x140e54125: imul r9, r11
    r9 = v15674;

    // 0x140e5413f: sub rdx, r8
    rdx = v15714;

    // 0x140e54142: add rcx, r8
    rcx = v15722;

    // 0x140e54149: add rcx, rdx
    rcx = v15742;

    // 0x140e5415d: mov rdx, qword ptr [rbp - 8]
    rdx = v13480;

    // 0x140e54161: mov rcx, rdx
    rcx = v15777;

    // 0x140e54178: mov rsi, rdx
    rsi = v15777;

    // 0x140e5418c: imul rdx, r15
    rdx = v15811;

    // 0x140e5419b: mov r9, r14
    r9 = v15597;

    // 0x140e5419e: imul rcx, r14
    rcx = v15791;

    // 0x140e541a2: mov r8, qword ptr [rbp - 0x30]
    r8 = v13131;

    // 0x140e541b3: mov rsi, r8
    rsi = v15850;

    // 0x140e541b6: imul rsi, r11
    rsi = v15874;

    // 0x140e541c7: sub r8, rdx
    r8 = v15888;

    // 0x140e541ca: mov r14, r8
    r14 = v15908;

    // 0x140e541cd: add rcx, rdx
    rcx = v15896;

    // 0x140e541da: mov r12, qword ptr [rbp - 0x68]
    r12 = v13077;

    // 0x140e541e1: mov rdi, rax
    rdi = v15569;

    // 0x140e541f4: imul rdi, r9
    rdi = v15949;

    // 0x140e541fc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12688;

    // 0x140e54226: imul r10, r15
    r10 = v16000;

    // 0x140e54237: mov r9, rsi
    r9 = v15973;

    // 0x140e5423a: imul r9, r11
    r9 = v16030;

    // 0x140e54254: sub rsi, rax
    rsi = v16068;

    // 0x140e54257: add rdx, rax
    rdx = v16076;

    // 0x140e5425a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12606;

    // 0x140e54262: add rdx, rsi
    rdx = v16096;

    // 0x140e54265: mov rsi, qword ptr [rbp - 0x28]
    rsi = v15764;

    // 0x140e5426c: mov r10, qword ptr [rbp - 0x40]
    r10 = v15541;

    // 0x140e542ad: mov rdi, qword ptr [rbp - 8]
    rdi = v13480;

    // 0x140e542c5: mov r15, rsi
    r15 = v16118;

    // 0x140e5432a: mov r11, qword ptr [rbp - 0x40]
    r11 = v15541;

    // 0x140e54335: mov r11, qword ptr [rbp - 0x28]
    r11 = v15764;

    // 0x140e5433d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v16124;

    // 0x140e54363: mov rax, qword ptr [rbp - 0x30]
    rax = v16178;

    // 0x140e543ae: mov rax, rdx
    rax = v16491;

    // 0x140e543c0: mov r8, rdx
    r8 = v16491;

    // 0x140e543ec: or r15, rdx
    r15 = v16689;

    // 0x140e54430: mov r8, rax
    r8 = v16812;

    // 0x140e54437: or r15, r8
    r15 = v16822;

    // 0x140e5447c: or r15, rax
    r15 = v16927;

    // 0x140e54489: mov rdx, r15
    rdx = v16934;

    // 0x140e5448c: xor rdx, rax
    rdx = v16941;

    // 0x140e54493: mov rcx, rdx
    rcx = v16952;

    // 0x140e5449a: mov r11, rdx
    r11 = v16952;

    // 0x140e544b5: mov rsi, r15
    rsi = v16934;

    // 0x140e544b8: xor rsi, rdx
    rsi = v16992;

    // 0x140e544bf: mov rcx, rsi
    rcx = v17003;

    // 0x140e544c6: mov rax, rsi
    rax = v17003;

    // 0x140e544cd: shr rax, cl
    rax = v17018;

    // 0x140e544e4: mov rsi, r15
    rsi = v16934;

    // 0x140e544e7: xor rsi, rdx
    rsi = v17050;

    // 0x140e544ee: mov rcx, rsi
    rcx = v17061;

    // 0x140e544f5: mov rdi, rsi
    rdi = v17061;

    // 0x140e54525: or rax, rcx
    rax = v17092;

    // 0x140e54535: xor r15, rax
    r15 = v17142;

    // 0x140e5453c: mov rcx, r15
    rcx = v17151;

    // 0x140e54543: mov rsi, r15
    rsi = v17151;

    // 0x140e54575: mov rax, qword ptr [rbp - 0x10]
    rax = v16225;

    // 0x140e54579: imul rax, rcx
    rax = v17237;

    // 0x140e54581: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16195;

    // 0x140e5458f: mov rax, qword ptr [rbp - 0x18]
    rax = v12587;

    // 0x140e545a3: mov rdx, rax
    rdx = v17287;

    // 0x140e545bf: mov rax, qword ptr [rbp - 8]
    rax = v13480;

    // 0x140e545da: imul rdx, qword ptr [rbp - 0x38]
    rdx = v17295;

    // 0x140e545e3: mov r15, qword ptr [rbp - 0x40]
    r15 = v15541;

    // 0x140e54611: mov r10, qword ptr [rbp - 0x28]
    r10 = v15764;

    // 0x140e54623: mov r8, qword ptr [rbp - 0x50]
    r8 = v16124;

    // 0x140e54699: mov rcx, r10
    rcx = v17544;

    // 0x140e546b3: add rdx, qword ptr [rbp - 0x70]
    rdx = v16689;

    // 0x140e546b7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v16487;

    // 0x140e546cc: mov r8, qword ptr [rbp - 0x78]
    r8 = v16634;

    // 0x140e546d6: mov r9, qword ptr [rbp - 0x80]
    r9 = v16491;

    // 0x140e54713: mov rbx, r8
    rbx = v17842;

    // 0x140e5471a: or rdx, rbx
    rdx = v17852;

    // 0x140e5475a: or rdx, rax
    rdx = v17951;

    // 0x140e54767: mov rdi, rdx
    rdi = v17958;

    // 0x140e5476a: xor rdi, rax
    rdi = v17965;

    // 0x140e54771: mov rcx, rdi
    rcx = v17976;

    // 0x140e54778: mov rsi, rdi
    rsi = v17976;

    // 0x140e54793: mov r8, rdx
    r8 = v17958;

    // 0x140e54796: xor r8, rdi
    r8 = v18016;

    // 0x140e5479d: mov rcx, r8
    rcx = v18027;

    // 0x140e547a4: mov rax, r8
    rax = v18027;

    // 0x140e547c2: mov r8, rdx
    r8 = v17958;

    // 0x140e547c5: xor r8, rdi
    r8 = v18074;

    // 0x140e547cc: mov rcx, r8
    rcx = v18085;

    // 0x140e547d3: mov r9, r8
    r9 = v18085;

    // 0x140e54803: or rdi, rcx
    rdi = v18116;

    // 0x140e54814: xor rdx, rdi
    rdx = v18166;

    // 0x140e5481b: mov rcx, rdx
    rcx = v18175;

    // 0x140e54822: mov r8, rdx
    r8 = v18175;

    // 0x140e54850: mov r10, qword ptr [rbp - 0xd0]
    r10 = v17310;

    // 0x140e54857: mov rax, r10
    rax = v18255;

    // 0x140e54861: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v17340;

    // 0x140e54868: imul rdx, rcx
    rdx = v18267;

    // 0x140e54879: mov rdi, qword ptr [rbp - 8]
    rdi = v17359;

    // 0x140e5488d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v12569;

    // 0x140e5489b: mov r11, qword ptr [rbp - 0x18]
    r11 = v17287;

    // 0x140e548a2: mov r14, qword ptr [rbp - 0x10]
    r14 = v17239;

    // 0x140e548ac: mov r13, qword ptr [rbp - 0xa8]
    r13 = v12658;

    // 0x140e548b7: sub r11, rsi
    r11 = v18323;

    // 0x140e548ba: add r14, rsi
    r14 = v18341;

    // 0x140e548bd: mov r12, qword ptr [rbp - 0x60]
    r12 = v12606;

    // 0x140e54953: imul rdx, qword ptr [rbp - 0x20]
    rdx = v18622;

    // 0x140e54958: mov rax, r9
    rax = v18303;

    // 0x140e5496e: imul rdi, rcx
    rdi = v18654;

    // 0x140e54979: mov rcx, r9
    rcx = v18666;

    // 0x140e54988: mov rax, rcx
    rax = v18686;

    // 0x140e5498b: imul rax, qword ptr [rbp - 0x38]
    rax = v18702;

    // 0x140e5499d: add rsi, rdi
    rsi = v18708;

    // 0x140e549a0: sub rcx, rdi
    rcx = v18724;

    // 0x140e54a2a: mov r14, qword ptr [rbp - 0x68]
    r14 = v13077;

    // 0x140e54a66: mov r15, qword ptr [rbp - 0xc0]
    r15 = v12567;

    // 0x140e54a71: mov rax, rcx
    rax = v19060;

    // 0x140e54a74: mov rbx, r9
    rbx = v18666;

    // 0x140e54b33: mov rax, r12
    rax = v18371;

    // 0x140e54b3e: mov r10, rbx
    r10 = v19066;

    // 0x140e54b41: mov r12, qword ptr [rdx + rbx]
    r12 = v19046;

    // 0x140e54b45: mov rdx, qword ptr [rsi + rbx]
    rdx = v19046;

    // 0x140e54b51: mov rdx, qword ptr [rdi + rbx]
    rdx = v19046;

    // 0x140e54b5d: mov rdx, qword ptr [r8 + rbx]
    rdx = v19046;

    // 0x140e54b69: mov rdx, qword ptr [r9 + rbx]
    rdx = v19046;

    // 0x140e54b78: mov rbx, rax
    rbx = v19261;

    // 0x140e54b7b: mov rax, qword ptr [r11 + r10]
    rax = v19046;

    // 0x140e54b90: mov r9, qword ptr [rbp - 0xf8]
    r9 = v12940;

    // 0x140e54b9a: mov rdx, r10
    rdx = v19369;

    // 0x140e54bd3: sub rdx, rsi
    rdx = v19437;

    // 0x140e54be6: add rax, rsi
    rax = v19463;

    // 0x140e54bed: add rax, r8
    rax = v19471;

    // 0x140e54c24: sub r8, rsi
    r8 = v19539;

    // 0x140e54c34: mov r10, r9
    r10 = v19367;

    // 0x140e54c3a: add rdx, rsi
    rdx = v19567;

    // 0x140e54c41: add rdx, rcx
    rdx = v19575;

    // 0x140e54c51: mov r9, qword ptr [rbp - 0x48]
    r9 = v12688;

    // 0x140e54c6c: add rsi, rcx
    rsi = v19628;

    // 0x140e54c7c: mov rdi, r14
    rdi = v19016;

    // 0x140e54c9d: mov r13, qword ptr [rbp - 0x30]
    r13 = v16487;

    // 0x140e54ca1: mov r10, r13
    r10 = v19686;

    // 0x140e54cab: mov rcx, r10
    rcx = v19697;

    // 0x140e54cb2: mov r8, r10
    r8 = v19697;

    // 0x140e54cc9: mov r11, r13
    r11 = v19686;

    // 0x140e54cd3: mov rcx, r11
    rcx = v19744;

    // 0x140e54cda: mov rbx, r11
    rbx = v19744;

    // 0x140e54ce1: shr rbx, cl
    rbx = v19759;

    // 0x140e54cef: mov r14, rbx
    r14 = v19784;

    // 0x140e54cfc: mov r10, r13
    r10 = v19686;

    // 0x140e54d06: mov rcx, r10
    rcx = v19801;

    // 0x140e54d0d: mov r11, r10
    r11 = v19801;

    // 0x140e54d38: mov r11, r13
    r11 = v19686;

    // 0x140e54d42: mov rcx, r11
    rcx = v19868;

    // 0x140e54d49: mov rbx, r11
    rbx = v19868;

    // 0x140e54dbf: mov r11, r13
    r11 = v19686;

    // 0x140e54dc9: mov rcx, r11
    rcx = v20039;

    // 0x140e54dd0: mov r15, r11
    r15 = v20039;

    // 0x140e54e0a: mov r14, qword ptr [rbp - 0x100]
    r14 = v12966;

    // 0x140e54e11: mov r10, r14
    r10 = v20120;

    // 0x140e54e14: xor r10, r8
    r10 = v20118;

    // 0x140e54e1b: mov rcx, r10
    rcx = v20131;

    // 0x140e54e22: mov r11, r10
    r11 = v20131;

    // 0x140e54e36: mov r15, r14
    r15 = v20120;

    // 0x140e54e39: xor r15, rbx
    r15 = v20160;

    // 0x140e54e40: mov rcx, r15
    rcx = v20171;

    // 0x140e54e47: mov r12, r15
    r12 = v20171;

    // 0x140e54e79: mov rbx, r14
    rbx = v20120;

    // 0x140e54e7c: xor rbx, r10
    rbx = v20238;

    // 0x140e54e83: mov rcx, rbx
    rcx = v20249;

    // 0x140e54e8a: mov r15, rbx
    r15 = v20249;

    // 0x140e54eaf: mov r12, qword ptr [rbp - 0x68]
    r12 = v13077;

    // 0x140e54eb6: mov r10, qword ptr [rbp - 0x38]
    r10 = v12639;

    // 0x140e54ecb: sub r15, r9
    r15 = v20333;

    // 0x140e54ece: imul r15, rdi
    r15 = v20335;

    // 0x140e54f09: mov r8, r14
    r8 = v20120;

    // 0x140e54f0c: xor r8, rdx
    r8 = v20386;

    // 0x140e54f13: mov rcx, r8
    rcx = v20397;

    // 0x140e54f1a: mov rbx, r8
    rbx = v20397;

    // 0x140e54f2e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v19665;

    // 0x140e54f3d: mov rcx, r10
    rcx = v20313;

    // 0x140e54f5f: mov rdi, rdx
    rdi = v20484;

    // 0x140e54f70: mov rdx, r14
    rdx = v20120;

    // 0x140e54f73: xor rdx, rax
    rdx = v20504;

    // 0x140e54f7a: mov rcx, rdx
    rcx = v20515;

    // 0x140e54f81: mov rsi, rdx
    rsi = v20515;

    // 0x140e54f99: add r15, r9
    r15 = v20343;

    // 0x140e54f9c: mov rax, rsi
    rax = v20555;

    // 0x140e54fb9: mov rsi, r13
    rsi = v19686;

    // 0x140e54fc3: mov rcx, rsi
    rcx = v20612;

    // 0x140e54fca: mov rdx, rsi
    rdx = v20612;

    // 0x140e54fd8: add r10, r15
    r10 = v20573;

    // 0x140e54fec: mov rdi, r13
    rdi = v19686;

    // 0x140e54ff6: mov rcx, rdi
    rcx = v20675;

    // 0x140e54ffd: mov rax, rdi
    rax = v20675;

    // 0x140e55004: shr rax, cl
    rax = v20690;

    // 0x140e5501b: mov rdi, r13
    rdi = v19686;

    // 0x140e55025: mov rcx, rdi
    rcx = v20733;

    // 0x140e5502c: mov r9, rdi
    r9 = v20733;

    // 0x140e5505d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v12658;

    // 0x140e55093: mov rdi, r13
    rdi = v19686;

    // 0x140e5509d: mov rcx, rdi
    rcx = v20863;

    // 0x140e550a4: mov r9, rdi
    r9 = v20863;

    // 0x140e550d3: mov r14, rsi
    r14 = v20926;

    // 0x140e550eb: mov rcx, r13
    rcx = v20955;

    // 0x140e550f2: mov rdx, r13
    rdx = v20955;

    // 0x140e55109: sub rdx, rbx
    rdx = v21002;

    // 0x140e55116: mov r8, qword ptr [rbp - 0xe0]
    r8 = v12875;

    // 0x140e5511d: mov rdi, r8
    rdi = v21020;

    // 0x140e55120: xor rdi, rsi
    rdi = t133;

    // 0x140e55123: imul rdi, rsi
    rdi = t134;

    // 0x140e55127: mov rcx, rdi
    rcx = v21031;

    // 0x140e5512a: shr rcx, 0x3c
    rcx = t135;

    // 0x140e5512e: mov rax, rdi
    rax = v21031;

    // 0x140e55131: shr rax, 0x20
    rax = t136;

    // 0x140e55135: shr rax, cl
    rax = t137;

    // 0x140e55145: xor rax, rdi
    rax = t138;

    // 0x140e55148: imul rax, rsi
    rax = t139;

    // 0x140e55156: mov rdi, r8
    rdi = v21020;

    // 0x140e55159: xor rdi, rdx
    rdi = t140;

    // 0x140e5515c: imul rdi, rdx
    rdi = t141;

    // 0x140e55160: mov rcx, rdi
    rcx = v21092;

    // 0x140e55163: shr rcx, 0x3c
    rcx = t142;

    // 0x140e55167: mov rsi, rdi
    rsi = v21092;

    // 0x140e5516a: shr rsi, 0x20
    rsi = t143;

    // 0x140e5516e: shr rsi, cl
    rsi = t144;

    // 0x140e55171: xor rsi, rdi
    rsi = t145;

    // 0x140e55174: imul rsi, rdx
    rsi = t146;

    // 0x140e55178: xor rax, rsi
    rax = t147;

    // 0x140e55185: mov rdi, r8
    rdi = v21020;

    // 0x140e55188: xor rdi, rdx
    rdi = t148;

    // 0x140e5518b: imul rdi, rdx
    rdi = t149;

    // 0x140e5518f: mov rcx, rdi
    rcx = v21150;

    // 0x140e55192: shr rcx, 0x3c
    rcx = t150;

    // 0x140e55196: mov r11, rdi
    r11 = v21150;

    // 0x140e55199: shr r11, 0x20
    r11 = t151;

    // 0x140e5519d: shr r11, cl
    r11 = t152;

    // 0x140e551aa: xor rcx, rax
    rcx = t153;

    // 0x140e551ad: xor r11, rdi
    r11 = t154;

    // 0x140e551b0: imul r11, rdx
    r11 = t155;

    // 0x140e551b4: xor r11, rsi
    r11 = t156;

    // 0x140e551c1: xor r9, r11
    r9 = t157;

    // 0x140e551c4: or r9, rcx
    r9 = t158;

    // 0x140e551d1: mov rdx, r8
    rdx = v21020;

    // 0x140e551d4: xor rdx, rax
    rdx = t159;

    // 0x140e551d7: imul rdx, rax
    rdx = t160;

    // 0x140e551db: mov rcx, rdx
    rcx = v21233;

    // 0x140e551de: shr rcx, 0x3c
    rcx = t161;

    // 0x140e551e2: mov rdi, rdx
    rdi = v21233;

    // 0x140e551e5: shr rdi, 0x20
    rdi = t162;

    // 0x140e551e9: shr rdi, cl
    rdi = t163;

    // 0x140e551ec: xor rdi, rdx
    rdi = t164;

    // 0x140e551ef: imul rdi, rax
    rdi = t165;

    // 0x140e551f3: xor rdi, rsi
    rdi = t166;

    // 0x140e55200: xor rcx, rdi
    rcx = t167;

    // 0x140e5520b: add rax, r10
    rax = v20645;

    // 0x140e5520e: mov r11, qword ptr [rbp - 0x60]
    r11 = v12606;

    // 0x140e55215: mov r15, r12
    r15 = v20309;

    // 0x140e55237: add rax, rdx
    rax = v21326;

    // 0x140e5523a: or rcx, r9
    rcx = t168;

    // 0x140e55242: sete cl
    rcx = t169;

    // 0x140e55248: mov r11, rcx
    r11 = v21359;

    // 0x140e55255: mov r9, r8
    r9 = v21020;

    // 0x140e55258: xor r9, rdi
    r9 = t170;

    // 0x140e5525b: imul r9, rdi
    r9 = t171;

    // 0x140e5525f: mov rcx, r9
    rcx = v21379;

    // 0x140e55262: shr rcx, 0x3c
    rcx = t172;

    // 0x140e55266: mov r12, r9
    r12 = v21379;

    // 0x140e55269: shr r12, 0x20
    r12 = t173;

    // 0x140e5526d: shr r12, cl
    r12 = t174;

    // 0x140e55270: xor r12, r9
    r12 = t175;

    // 0x140e55273: imul r12, rdi
    r12 = t176;

    // 0x140e55277: xor r12, rsi
    r12 = t177;

    // 0x140e5527e: mov rcx, r12
    rcx = v21419;

    // 0x140e55281: sub rcx, r10
    rcx = t178;

    // 0x140e55284: sub rcx, rbx
    rcx = v21439;

    // 0x140e55287: sub rcx, r13
    rcx = v21447;

    // 0x140e5528a: sub rcx, rdx
    rcx = v21455;

    // 0x140e55297: add rdx, rcx
    rdx = t179;

    // 0x140e552a5: add rdx, rax
    rdx = v21340;

    // 0x140e552a8: mov rdi, rdx
    rdi = v21496;

    // 0x140e552af: mov rbx, r15
    rbx = v21307;

    // 0x140e552bc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v20819;

    // 0x140e552cc: mov r12, qword ptr [rbp - 0x70]
    r12 = v20356;

    // 0x140e552d0: mov rax, r12
    rax = v21558;

    // 0x140e552d6: sub r8, rax
    r8 = v21020;

    // 0x140e552e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v20926;

    // 0x140e552e5: or rcx, qword ptr [rbp - 0x48]
    rcx = v20484;

    // 0x140e552f0: or r13, rcx
    r13 = v21588;

    // 0x140e552f3: mov r10, r14
    r10 = v21334;

    // 0x140e552f6: or r10, r11
    r10 = v21366;

    // 0x140e552f9: mov rcx, r13
    rcx = v21606;

    // 0x140e552fc: or rcx, r10
    rcx = v21615;

    // 0x140e55303: mov r14, rcx
    r14 = v21624;

    // 0x140e55306: add r8, rax
    r8 = v21562;

    // 0x140e55309: mov r15, qword ptr [rbp - 0x120]
    r15 = v12120;

    // 0x140e55317: mov r11, qword ptr [rbp - 0x128]
    r11 = v12927;

    // 0x140e5531e: mov eax, r11d
    rax = t180;

    // 0x140e55321: and eax, 0x418a83f6
    rax = t181;

    // 0x140e55326: add eax, eax
    rax = t182;

    // 0x140e55332: lea r8, [r11 + rdi]
    r8 = t183;

    // 0x140e55336: mov r9, r8
    r9 = v21693;

    // 0x140e55339: sub r8, rax
    r8 = t184;

    // 0x140e55346: and r9, rcx
    r9 = t185;

    // 0x140e55349: mov rdx, r11
    rdx = v21669;

    // 0x140e5534c: shr rdx, 0x22
    rdx = t186;

    // 0x140e55350: mov rax, r11
    rax = v21669;

    // 0x140e55353: shr rax, 0x21
    rax = t187;

    // 0x140e55357: and eax, 0x2709d22d
    rax = t188;

    // 0x140e5535f: adc edx, 0
    rdx = t189;

    // 0x140e55362: and r8, rcx
    r8 = t190;

    // 0x140e55368: sbb edx, eax
    rdx = t191;

    // 0x140e5536a: add edx, 0x1384e916
    rdx = t192;

    // 0x140e55370: shl rdx, 0x22
    rdx = t193;

    // 0x140e55374: or rdx, r8
    rdx = t194;

    // 0x140e55377: mov rax, qword ptr [rbp - 0x130]
    rax = v12888;

    // 0x140e5537e: sub rax, rdx
    rax = t195;

    // 0x140e5538c: add rax, rdx
    rax = v21797;

    // 0x140e55393: mov rax, qword ptr [rbp - 0x138]
    rax = v12901;

    // 0x140e5539a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v19326;

    // 0x140e553a8: add rsi, rax
    rsi = v21848;

    // 0x140e553af: mov rax, r12
    rax = v21558;

    // 0x140e553b2: mov rdi, qword ptr [rbp - 0x140]
    rdi = v12914;

    // 0x140e553b9: sub rax, rdi
    rax = t196;

    // 0x140e553c0: add rax, rdi
    rax = v21885;

    // 0x140e553c7: mov rax, r11
    rax = v21669;

    // 0x140e553ca: sub rax, rdx
    rax = t197;

    // 0x140e553d1: add rax, rdx
    rax = v21797;

    // 0x140e553d4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v19309;

    // 0x140e553d8: sub rdx, rax
    rdx = t198;

    // 0x140e553df: add rdx, rax
    rdx = v21932;

    // 0x140e553e9: mov rax, qword ptr [rbp - 0xc0]
    rax = v12567;

    // 0x140e55402: add rdx, rax
    rdx = v21973;

    // 0x140e5540c: mov rax, r12
    rax = v21558;

    // 0x140e55420: mov rdx, r12
    rdx = v21558;

    // 0x140e5542a: or rdx, rax
    rdx = v22049;

    // 0x140e5542d: mov rax, qword ptr [rbp - 0x148]
    rax = v12953;

    // 0x140e55434: sub rax, rdx
    rax = v22063;

    // 0x140e5543b: add rax, rdx
    rax = v22056;

    // 0x140e5545f: mov r9, qword ptr [rbp - 0x100]
    r9 = v12966;

    // 0x140e55466: lea rdi, [rdx + r9]
    rdi = v22107;

    // 0x140e5547c: add r8, rdx
    r8 = v22107;

    // 0x140e5547f: sub r8, rdi
    r8 = v22129;

    // 0x140e55482: add rdi, rax
    rdi = v22098;

    // 0x140e55496: add rax, r8
    rax = v22155;

    // 0x140e554a0: mov rax, qword ptr [rbp - 0x150]
    rax = v12979;

    // 0x140e554a7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v19345;

    // 0x140e554ab: sub rdx, rax
    rdx = t199;

    // 0x140e554b2: add rdx, rax
    rdx = v22186;

    // 0x140e554bc: mov rax, qword ptr [rbp - 0x158]
    rax = v12992;

    // 0x140e554c3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v19275;

    // 0x140e554c7: sub rdx, rax
    rdx = t200;

    // 0x140e554ce: add rdx, rax
    rdx = v22221;

    // 0x140e554d8: mov r9, qword ptr [rbp - 0x88]
    r9 = v19946;

    // 0x140e554f7: mov rcx, qword ptr [rbp - 8]
    rcx = v20100;

    // 0x140e554ff: mov rdx, qword ptr [rbp - 0x78]
    rdx = v20555;

    // 0x140e55503: sub rdx, r8
    rdx = v22282;

    // 0x140e55513: mov rdx, qword ptr [rbp - 0x48]
    rdx = v20484;

    // 0x140e55533: add rsi, rbx
    rsi = v22314;

    // 0x140e55536: mov rax, qword ptr [rbp - 0x80]
    rax = v20315;

    // 0x140e5553a: imul rsi, rax
    rsi = v22316;

    // 0x140e55552: add r8, qword ptr [rbp - 0xf0]
    r8 = v12862;

    // 0x140e55559: lea r14, [r8 + r11]
    r14 = v22352;

    // 0x140e5556a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v20819;

    // 0x140e55572: sub rbx, r13
    rbx = v22330;

    // 0x140e55586: or rdi, rax
    rdi = v22324;

    // 0x140e55589: or rdi, rcx
    rdi = v22400;

    // 0x140e5558c: or rdi, qword ptr [rbp - 0xb8]
    rdi = v22407;

    // 0x140e55593: imul rdi, r9
    rdi = v22258;

    // 0x140e55597: mov rax, qword ptr [rbp - 0x20]
    rax = v19965;

    // 0x140e555b3: add r9, rax
    r9 = v22445;

    // 0x140e555bd: mov rdi, qword ptr [rbp - 0x160]
    rdi = v13005;

    // 0x140e555c4: mov r9, qword ptr [rbp - 0x10]
    r9 = v19292;

    // 0x140e555c8: sub r9, rdi
    r9 = t201;

    // 0x140e555cf: add r9, rdi
    r9 = v22476;

    // 0x140e555d9: mov rdi, qword ptr [rbp - 0x168]
    rdi = v13018;

    // 0x140e555e0: mov rax, qword ptr [rbp - 0x90]
    rax = v20371;

    // 0x140e555e7: sub rdi, rax
    rdi = v22511;

    // 0x140e555f2: add rdi, rax
    rdi = v22513;

    // 0x140e555ff: sub rax, r11
    rax = v22546;

    // 0x140e55602: sub rax, rdx
    rax = v22554;

    // 0x140e55612: add rdx, r14
    rdx = v22360;

    // 0x140e55626: add rdi, rcx
    rdi = v22590;

    // 0x140e5563e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v12862;

    // 0x140e55666: add rcx, rdx
    rcx = v22656;

    // 0x140e5567a: add rcx, qword ptr [rbp - 0x60]
    rcx = t202;

    // 0x140e55686: mov rax, qword ptr [rbp - 0xf8]
    rax = v12940;

    // 0x140e55690: add rdi, rcx
    rdi = v22699;

    // 0x140e556be: sub rbx, r12
    rbx = v22378;

    // 0x140e556d3: sub rbx, rdi
    rbx = v22744;

    // 0x140e556e7: add rcx, rax
    rcx = v22697;

    // 0x140e556ed: add rcx, r13
    rcx = v22796;

    // 0x140e556f0: add rcx, r12
    rcx = v22804;

    // 0x140e556f3: add rcx, rdi
    rcx = v22812;

    // 0x140e556f6: add rcx, r8
    rcx = v22820;

    // 0x140e55700: mov r12, r15
    r12 = v21645;

    // 0x140e5570a: pop rbp
    rbp = v12540;

    // 0x14048b36c: mov rsp, r12
    rsp = v22852;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v21637;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v21829;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v21864;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v21899;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v21954;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v22077;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v22167;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v22202;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v22237;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v22457;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v22492;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v22527;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v22886;

    // 0x14014ff7b: mov rax, rcx
    rax = v22880;

    // 0x14014ff88: mov r10, rsi
    r10 = v23014;

    // 0x14014ff8b: imul r10, r8
    r10 = t203;

    // 0x14014ff8f: mov rbx, r10
    rbx = v23022;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t204;

    // 0x14014ff96: mov rcx, r10
    rcx = v23022;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t205;

    // 0x14014ff9d: shr rbx, cl
    rbx = t206;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v22936;

    // 0x14014ffa3: xor rbx, r10
    rbx = t207;

    // 0x14014ffa6: imul rbx, r8
    rbx = t208;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t209;

    // 0x14014ffb1: or rax, r9
    rax = v22910;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t210;

    // 0x14014ffc9: neg rcx
    rcx = t211;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t212;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t213;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t214;

    // 0x14014fff8: imul rdx, rbx
    rdx = t215;

    // 0x140150003: sub r9, rdx
    r9 = t216;

    // 0x140150006: mov rdx, rax
    rdx = v23078;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x1403bd191: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14113d348: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14113d359: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ee5100: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ee5124: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xed83f4a38b749f9b;

    // 0x141ee512a: mov dword ptr [rbp - 0x7c], ecx
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x141ee5139: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xed83f4a38b749f9c;

    // 0x141ee5152: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x141ee515c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2839;

    // 0x141ee5174: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x141ee5184: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2911;

    // 0x141ee519f: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2841;

    // 0x141ee51ab: mov esi, r15d
    *(bytes<0>*)<sym> = t308;

    // 0x141ee51ae: and esi, eax
    *(bytes<0>*)<sym> = t309;

    // 0x141ee51b3: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = t310;
    *(uint8_t*)0x7fff001fee1a = t311;
    *(uint8_t*)0x7fff001fee19 = t312;
    *(uint32_t*)0x7fff001fee18 = v2986;

    // 0x141ee51b6: lea r10d, [r15 + 4]
    *(bytes<0>*)<sym> = t313;

    // 0x141ee51ba: and r10d, eax
    *(bytes<0>*)<sym> = t314;

    // 0x141ee51c4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t315;
    *(uint8_t*)0x7fff001fedee = t316;
    *(uint8_t*)0x7fff001feded = t317;
    *(uint8_t*)0x7fff001fedec = t318;
    *(uint8_t*)0x7fff001fedeb = t319;
    *(uint8_t*)0x7fff001fedea = t320;
    *(uint8_t*)0x7fff001fede9 = t321;
    *(uint64_t*)0x7fff001fede8 = v3016;

    // 0x141ee51c8: mov ebx, esi
    *(bytes<0>*)<sym> = t322;

    // 0x141ee51ca: and ebx, eax
    *(bytes<0>*)<sym> = t323;

    // 0x141ee51cc: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = t324;
    *(uint8_t*)0x7fff001fedca = t325;
    *(uint8_t*)0x7fff001fedc9 = t326;
    *(uint32_t*)0x7fff001fedc8 = v3037;

    // 0x141ee51d5: cmp r10d, r11d
    *(bytes<0>*)<sym> = t327;

    // 0x141ee51d8: mov eax, esi
    *(bytes<0>*)<sym> = t322;

    // 0x141ee51da: adc eax, 0
    *(bytes<0>*)<sym> = t328;

    // 0x141ee51e6: and esi, r9d
    *(bytes<0>*)<sym> = t329;

    // 0x141ee51f3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t330;
    *(uint8_t*)0x7fff001fedd6 = t331;
    *(uint8_t*)0x7fff001fedd5 = t332;
    *(uint8_t*)0x7fff001fedd4 = t333;
    *(uint8_t*)0x7fff001fedd3 = t334;
    *(uint8_t*)0x7fff001fedd2 = t335;
    *(uint8_t*)0x7fff001fedd1 = t336;
    *(uint64_t*)0x7fff001fedd0 = v3100;

    // 0x141ee51f7: cmp esi, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x141ee51f9: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v2907;

    // 0x141ee5203: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3139;

    // 0x141ee520e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t338;
    *(uint8_t*)0x7fff001fed0e = t339;
    *(uint8_t*)0x7fff001fed0d = t340;
    *(uint8_t*)0x7fff001fed0c = t341;
    *(uint8_t*)0x7fff001fed0b = t342;
    *(uint8_t*)0x7fff001fed0a = t343;
    *(uint8_t*)0x7fff001fed09 = t344;
    *(uint64_t*)0x7fff001fed08 = v3152;

    // 0x141ee5219: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t345;
    *(uint8_t*)0x7fff001fed9e = t346;
    *(uint8_t*)0x7fff001fed9d = t347;
    *(uint8_t*)0x7fff001fed9c = t348;
    *(uint8_t*)0x7fff001fed9b = t349;
    *(uint8_t*)0x7fff001fed9a = t350;
    *(uint8_t*)0x7fff001fed99 = t351;
    *(uint64_t*)0x7fff001fed98 = v3165;

    // 0x141ee5224: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3178;

    // 0x141ee522f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t352;
    *(uint8_t*)0x7fff001fed8e = t353;
    *(uint8_t*)0x7fff001fed8d = t354;
    *(uint8_t*)0x7fff001fed8c = t355;
    *(uint8_t*)0x7fff001fed8b = t356;
    *(uint8_t*)0x7fff001fed8a = t357;
    *(uint8_t*)0x7fff001fed89 = t358;
    *(uint64_t*)0x7fff001fed88 = v3191;

    // 0x141ee523d: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3204;

    // 0x141ee524b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t359;
    *(uint8_t*)0x7fff001fecfe = t360;
    *(uint8_t*)0x7fff001fecfd = t361;
    *(uint8_t*)0x7fff001fecfc = t362;
    *(uint8_t*)0x7fff001fecfb = t363;
    *(uint8_t*)0x7fff001fecfa = t364;
    *(uint8_t*)0x7fff001fecf9 = t365;
    *(uint64_t*)0x7fff001fecf8 = v3217;

    // 0x141ee5259: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3230;

    // 0x141ee5267: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t366;
    *(uint8_t*)0x7fff001fed06 = t367;
    *(uint8_t*)0x7fff001fed05 = t368;
    *(uint8_t*)0x7fff001fed04 = t369;
    *(uint8_t*)0x7fff001fed03 = t370;
    *(uint8_t*)0x7fff001fed02 = t371;
    *(uint8_t*)0x7fff001fed01 = t372;
    *(uint64_t*)0x7fff001fed00 = v3243;

    // 0x141ee5275: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t373;
    *(uint8_t*)0x7fff001fed46 = t374;
    *(uint8_t*)0x7fff001fed45 = t375;
    *(uint8_t*)0x7fff001fed44 = t376;
    *(uint8_t*)0x7fff001fed43 = t377;
    *(uint8_t*)0x7fff001fed42 = t378;
    *(uint8_t*)0x7fff001fed41 = t379;
    *(uint64_t*)0x7fff001fed40 = v3256;

    // 0x141ee5283: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t380;
    *(uint8_t*)0x7fff001fedc6 = t381;
    *(uint8_t*)0x7fff001fedc5 = t382;
    *(uint8_t*)0x7fff001fedc4 = t383;
    *(uint8_t*)0x7fff001fedc3 = t384;
    *(uint8_t*)0x7fff001fedc2 = t385;
    *(uint8_t*)0x7fff001fedc1 = t386;
    *(uint64_t*)0x7fff001fedc0 = v3269;

    // 0x141ee528e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t387;
    *(uint8_t*)0x7fff001fecf6 = t388;
    *(uint8_t*)0x7fff001fecf5 = t389;
    *(uint8_t*)0x7fff001fecf4 = t390;
    *(uint8_t*)0x7fff001fecf3 = t391;
    *(uint8_t*)0x7fff001fecf2 = t392;
    *(uint8_t*)0x7fff001fecf1 = t393;
    *(uint64_t*)0x7fff001fecf0 = v3282;

    // 0x141ee529c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t394;
    *(uint8_t*)0x7fff001fee0e = t395;
    *(uint8_t*)0x7fff001fee0d = t396;
    *(uint8_t*)0x7fff001fee0c = t397;
    *(uint8_t*)0x7fff001fee0b = t398;
    *(uint8_t*)0x7fff001fee0a = t399;
    *(uint8_t*)0x7fff001fee09 = t400;
    *(uint64_t*)0x7fff001fee08 = v3295;

    // 0x141ee52a7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t401;
    *(uint8_t*)0x7fff001fed3e = t402;
    *(uint8_t*)0x7fff001fed3d = t403;
    *(uint8_t*)0x7fff001fed3c = t404;
    *(uint8_t*)0x7fff001fed3b = t405;
    *(uint8_t*)0x7fff001fed3a = t406;
    *(uint8_t*)0x7fff001fed39 = t407;
    *(uint64_t*)0x7fff001fed38 = v3308;

    // 0x141ee52b2: mov eax, r9d
    *(bytes<0>*)<sym> = t408;

    // 0x141ee52c7: movzx eax, ax
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x141ee533e: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3321;

    // 0x141ee5357: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee535e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee539e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee53a4: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee54a3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee54c1: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t411;
    *(uint8_t*)0x7fff001fed96 = t412;
    *(uint8_t*)0x7fff001fed95 = t413;
    *(uint8_t*)0x7fff001fed94 = t414;
    *(uint8_t*)0x7fff001fed93 = t415;
    *(uint8_t*)0x7fff001fed92 = t416;
    *(uint8_t*)0x7fff001fed91 = t417;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x141ee54f5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4038;

    // 0x141ee5511: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3980;

    // 0x141ee5535: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4138;

    // 0x141ee5555: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4185;

    // 0x141ee557c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4202;

    // 0x141ee5598: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001feddf = t418;
    *(uint8_t*)0x7fff001fedde = t419;
    *(uint8_t*)0x7fff001feddd = t420;
    *(uint8_t*)0x7fff001feddc = t421;
    *(uint8_t*)0x7fff001feddb = t422;
    *(uint8_t*)0x7fff001fedda = t423;
    *(uint8_t*)0x7fff001fedd9 = t424;
    *(uint64_t*)0x7fff001fedd8 = v4256;

    // 0x141ee55bd: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001feddf = t425;
    *(uint8_t*)0x7fff001fedde = t426;
    *(uint8_t*)0x7fff001feddd = t427;
    *(uint8_t*)0x7fff001feddc = t428;
    *(uint8_t*)0x7fff001feddb = t429;
    *(uint8_t*)0x7fff001fedda = t430;
    *(uint8_t*)0x7fff001fedd9 = t431;
    *(uint64_t*)0x7fff001fedd8 = v3992;

    // 0x141ee55e9: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v4342;

    // 0x141ee5612: mov qword ptr [rcx + rdx], rax
    *(uint64_t*)0x7fff001fedd8 = v4386;

    // 0x141ee563e: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001feddf = t439;
    *(uint8_t*)0x7fff001fedde = t440;
    *(uint8_t*)0x7fff001feddd = t441;
    *(uint8_t*)0x7fff001feddc = t442;
    *(uint8_t*)0x7fff001feddb = t443;
    *(uint8_t*)0x7fff001fedda = t444;
    *(uint8_t*)0x7fff001fedd9 = t445;
    *(uint64_t*)0x7fff001fedd8 = v4430;

    // 0x141ee5667: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001feddf = t446;
    *(uint8_t*)0x7fff001fedde = t447;
    *(uint8_t*)0x7fff001feddd = t448;
    *(uint8_t*)0x7fff001feddc = t449;
    *(uint8_t*)0x7fff001feddb = t450;
    *(uint8_t*)0x7fff001fedda = t451;
    *(uint8_t*)0x7fff001fedd9 = t452;
    *(uint64_t*)0x7fff001fedd8 = v4474;

    // 0x141ee5690: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001feddf = t453;
    *(uint8_t*)0x7fff001fedde = t454;
    *(uint8_t*)0x7fff001feddd = t455;
    *(uint8_t*)0x7fff001feddc = t456;
    *(uint8_t*)0x7fff001feddb = t457;
    *(uint8_t*)0x7fff001fedda = t458;
    *(uint8_t*)0x7fff001fedd9 = t459;
    *(uint64_t*)0x7fff001fedd8 = v4518;

    // 0x141ee56bc: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001feddf = t460;
    *(uint8_t*)0x7fff001fedde = t461;
    *(uint8_t*)0x7fff001feddd = t462;
    *(uint8_t*)0x7fff001feddc = t463;
    *(uint8_t*)0x7fff001feddb = t464;
    *(uint8_t*)0x7fff001fedda = t465;
    *(uint8_t*)0x7fff001fedd9 = t466;
    *(uint64_t*)0x7fff001fedd8 = v4562;

    // 0x141ee5739: and ecx, 0x3ff
    *(bytes<0>*)<sym> = t467;

    // 0x141ee574b: and r8d, esi
    *(bytes<0>*)<sym> = t468;

    // 0x141ee574e: shl r8d, 0xa
    *(bytes<0>*)<sym> = t469;

    // 0x141ee5792: and r9d, esi
    *(bytes<0>*)<sym> = t470;

    // 0x141ee5795: shl r9d, 0xa
    *(bytes<0>*)<sym> = t471;

    // 0x141ee5799: and ebx, 0x3fc0000
    *(bytes<0>*)<sym> = t472;

    // 0x141ee57a6: cmp rbx, r9
    *(bytes<0>*)<sym> = t473;

    // 0x141ee57ad: mov qword ptr [r8 + rcx], r14
    *(uint64_t*)0x7fff001fedd8 = v4613;

    // 0x141ee57e6: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t474;

    // 0x141ee57ea: and eax, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x141ee57ed: sub ecx, eax
    *(bytes<0>*)<sym> = t476;

    // 0x141ee57fc: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t477;
    *(uint8_t*)0x7fff001fed46 = t478;
    *(uint8_t*)0x7fff001fed45 = t479;
    *(uint8_t*)0x7fff001fed44 = t480;
    *(uint8_t*)0x7fff001fed43 = t481;
    *(uint8_t*)0x7fff001fed42 = t482;
    *(uint8_t*)0x7fff001fed41 = t483;
    *(uint64_t*)0x7fff001fed40 = v4885;

    // 0x141ee5809: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t484;
    *(uint8_t*)0x7fff001fedc6 = t485;
    *(uint8_t*)0x7fff001fedc5 = t486;
    *(uint8_t*)0x7fff001fedc4 = t487;
    *(uint8_t*)0x7fff001fedc3 = t488;
    *(uint8_t*)0x7fff001fedc2 = t489;
    *(uint8_t*)0x7fff001fedc1 = t490;
    *(uint64_t*)0x7fff001fedc0 = v4951;

    // 0x141ee580d: cmp rbx, r8
    *(bytes<0>*)<sym> = t491;

    // 0x141ee5810: adc ecx, 0
    *(bytes<0>*)<sym> = t492;

    // 0x141ee5813: cmp rbx, rax
    *(bytes<0>*)<sym> = t493;

    // 0x141ee5816: sbb ecx, 0
    *(bytes<0>*)<sym> = t494;

    // 0x141ee5819: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t495;
    *(uint8_t*)0x7fff001fec9e = t496;
    *(uint8_t*)0x7fff001fec9d = t497;
    *(uint8_t*)0x7fff001fec9c = t498;
    *(uint8_t*)0x7fff001fec9b = t499;
    *(uint8_t*)0x7fff001fec9a = t500;
    *(uint8_t*)0x7fff001fec99 = t501;
    *(uint64_t*)0x7fff001fec98 = v4995;

    // 0x141ee5827: cmp rax, 6
    *(bytes<0>*)<sym> = t502;

    // 0x141ee582e: adc r8d, 0
    *(bytes<0>*)<sym> = t503;

    // 0x141ee585d: lea r15d, [rax + 6]
    *(bytes<0>*)<sym> = t504;

    // 0x141ee5866: and r15d, eax
    *(bytes<0>*)<sym> = t505;

    // 0x141ee5869: cmp r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t506;

    // 0x141ee5871: adc ecx, 0
    *(bytes<0>*)<sym> = t507;

    // 0x141ee5874: and eax, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x141ee587d: cmp eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t509;

    // 0x141ee588c: mov qword ptr [r11 + r12], rdi
    *(uint64_t*)0x7fff001fedd8 = v4594;

    // 0x141ee589d: movzx eax, ax
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x141ee58ea: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee58f0: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee5932: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee5938: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee5a3a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee5a8d: cmp dil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee5a95: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee5ac2: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t512;
    *(uint8_t*)0x7fff001fecce = t513;
    *(uint8_t*)0x7fff001feccd = t514;
    *(uint8_t*)0x7fff001feccc = t515;
    *(uint8_t*)0x7fff001feccb = t516;
    *(uint8_t*)0x7fff001fecca = t517;
    *(uint8_t*)0x7fff001fecc9 = t518;
    *(uint64_t*)0x7fff001fecc8 = v5977;

    // 0x141ee5acd: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v5996;

    // 0x141ee5b01: cmp bl, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee5b06: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee5b2d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee5bb3: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6330;

    // 0x141ee5be9: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v6237;

    // 0x141ee5c02: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x141ee5c49: mov dword ptr [rbp - 0x11c], ecx
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x141ee5cdc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6673;

    // 0x141ee5cf7: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6711;

    // 0x141ee5d42: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v6805;

    // 0x141ee5d56: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6827;

    // 0x141ee5dc5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6717a57b97ec941e;

    // 0x141ee5dcf: mov dword ptr [rbp - 0x118], r9d
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141ee5e05: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v6945;

    // 0x141ee5e19: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x177b614d9c01e3f9;

    // 0x141ee5e20: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v7070;

    // 0x141ee5e65: cmp r10, r8
    *(bytes<0>*)<sym> = 0x691d3817de6639ed;

    // 0x141ee5e6b: mov dword ptr [rbp - 0x114], eax
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x141ee5e7c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7185;

    // 0x141ee5e8b: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x141ee5ef5: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v7331;

    // 0x141ee5f1d: and r8d, 0x6903480
    *(bytes<0>*)<sym> = t519;

    // 0x141ee5f29: cmp rcx, rdi
    *(bytes<0>*)<sym> = t520;

    // 0x141ee5f2f: or ebx, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x141ee5f32: cmp rdi, rsi
    *(bytes<0>*)<sym> = t522;

    // 0x141ee5f35: adc r10d, 0
    *(bytes<0>*)<sym> = t523;

    // 0x141ee5f39: sub r10d, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x141ee5f3c: add r10d, 0x7481a40
    *(bytes<0>*)<sym> = t525;

    // 0x141ee5f4a: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t526;
    *(uint8_t*)0x7fff001fedee = t527;
    *(uint8_t*)0x7fff001feded = t528;
    *(uint8_t*)0x7fff001fedec = t529;
    *(uint8_t*)0x7fff001fedeb = t530;
    *(uint8_t*)0x7fff001fedea = t531;
    *(uint8_t*)0x7fff001fede9 = t532;
    *(uint64_t*)0x7fff001fede8 = v7464;

    // 0x141ee5fb0: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7573;

    // 0x141ee6022: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x33;
    *(uint8_t*)0x7fff001feca6 = 0x69;
    *(uint8_t*)0x7fff001feca5 = 0x2d;
    *(uint8_t*)0x7fff001feca4 = 0x9e;
    *(uint8_t*)0x7fff001feca3 = 0x87;
    *(uint8_t*)0x7fff001feca2 = 0xc5;
    *(uint8_t*)0x7fff001feca1 = 0xeb;
    *(uint64_t*)0x7fff001feca0 = v7703;

    // 0x141ee6040: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v7743;

    // 0x141ee604b: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v7761;

    // 0x141ee6067: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v7798;

    // 0x141ee60b6: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xe2;
    *(uint8_t*)0x7fff001fecae = 0xe5;
    *(uint8_t*)0x7fff001fecad = 0x9f;
    *(uint8_t*)0x7fff001fecac = 0xed;
    *(uint8_t*)0x7fff001fecab = 0xd5;
    *(uint8_t*)0x7fff001fecaa = 0x4a;
    *(uint8_t*)0x7fff001feca9 = 0xf;
    *(uint64_t*)0x7fff001feca8 = v7902;

    // 0x141ee60ea: cmp edi, 1
    *(bytes<0>*)<sym> = 0x8124;

    // 0x141ee60f1: cmp eax, 2
    *(bytes<0>*)<sym> = 0x8125;

    // 0x141ee617c: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0x7e;
    *(uint64_t*)0x7fff001fecb0 = v8070;

    // 0x141ee6217: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v8381;

    // 0x141ee622a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8396;

    // 0x141ee62bd: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x678da40f17f14e1;

    // 0x141ee62c4: mov dword ptr [rbp - 0x110], edi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141ee62d4: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v6188;

    // 0x141ee6309: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x397c8def31f24613;

    // 0x141ee6311: mov dword ptr [rbp - 0x10c], edx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x141ee6355: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x38255881d9c0f05e;

    // 0x141ee6360: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8772;

    // 0x141ee644b: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v9055;

    // 0x141ee6453: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v9070;

    // 0x141ee6470: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xf1;
    *(uint8_t*)0x7fff001fed86 = 0x92;
    *(uint8_t*)0x7fff001fed85 = 0x1d;
    *(uint8_t*)0x7fff001fed84 = 0x45;
    *(uint8_t*)0x7fff001fed83 = 0xc5;
    *(uint8_t*)0x7fff001fed82 = 0xd6;
    *(uint8_t*)0x7fff001fed81 = 0x74;
    *(uint64_t*)0x7fff001fed80 = v9085;

    // 0x141ee6480: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v9119;

    // 0x141ee649a: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9155;

    // 0x141ee64e6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v9249;

    // 0x141ee652a: mov byte ptr [rcx + r15], r9b
    *(uint8_t*)0x6 = 0x10;

    // 0x141ee6544: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6a6af0a02d01acab;

    // 0x141ee654a: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v9354;

    // 0x141ee655f: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v9378;

    // 0x141ee6584: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9422;

    // 0x141ee66a5: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v9779;

    // 0x141ee66ef: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x52bceff250463ba9;

    // 0x141ee6701: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001feddf = t533;
    *(uint8_t*)0x7fff001fedde = t534;
    *(uint8_t*)0x7fff001feddd = t535;
    *(uint8_t*)0x7fff001feddc = t536;
    *(uint8_t*)0x7fff001feddb = t537;
    *(uint8_t*)0x7fff001fedda = t538;
    *(uint8_t*)0x7fff001fedd9 = t539;
    *(uint64_t*)0x7fff001fedd8 = v9887;

    // 0x141ee6710: mov qword ptr [r8 + rcx], rdi
    *(uint64_t*)0x7fff001fedd8 = v9902;

    // 0x141ee6718: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001feddf = t533;
    *(uint8_t*)0x7fff001fedde = t534;
    *(uint8_t*)0x7fff001feddd = t535;
    *(uint8_t*)0x7fff001feddc = t536;
    *(uint8_t*)0x7fff001feddb = t537;
    *(uint8_t*)0x7fff001fedda = t538;
    *(uint8_t*)0x7fff001fedd9 = t539;
    *(uint64_t*)0x7fff001fedd8 = v9887;

    // 0x141ee672d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9936;

    // 0x141ee6821: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v9554;

    // 0x141ee6832: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v10271;

    // 0x141ee6885: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10413;

    // 0x141ee688c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10437;

    // 0x141ee68d6: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v10539;

    // 0x141ee68fd: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t540;
    *(uint8_t*)0x7fff001fee0e = t541;
    *(uint8_t*)0x7fff001fee0d = t542;
    *(uint8_t*)0x7fff001fee0c = t543;
    *(uint8_t*)0x7fff001fee0b = t544;
    *(uint8_t*)0x7fff001fee0a = t545;
    *(uint8_t*)0x7fff001fee09 = t546;
    *(uint64_t*)0x7fff001fee08 = v10597;

    // 0x141ee691a: cmp rcx, rsi
    *(bytes<0>*)<sym> = t547;

    // 0x141ee6926: add eax, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x141ee692e: or ecx, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x141ee6931: cmp rsi, r8
    *(bytes<0>*)<sym> = t550;

    // 0x141ee6934: sbb eax, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x141ee6948: mov qword ptr [rsi + r11], rcx
    *(uint64_t*)0x7fff001fedd8 = v10691;

    // 0x141ee694c: add eax, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x141ee6963: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v10595;

    // 0x141ee696e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t553;
    *(uint8_t*)0x7fff001fedc6 = t554;
    *(uint8_t*)0x7fff001fedc5 = t555;
    *(uint8_t*)0x7fff001fedc4 = t556;
    *(uint8_t*)0x7fff001fedc3 = t557;
    *(uint8_t*)0x7fff001fedc2 = t558;
    *(uint8_t*)0x7fff001fedc1 = t559;
    *(uint64_t*)0x7fff001fedc0 = v10759;

    // 0x141ee699b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t560;
    *(uint8_t*)0x7fff001fed8e = t561;
    *(uint8_t*)0x7fff001fed8d = t562;
    *(uint8_t*)0x7fff001fed8c = t563;
    *(uint8_t*)0x7fff001fed8b = t564;
    *(uint8_t*)0x7fff001fed8a = t565;
    *(uint8_t*)0x7fff001fed89 = t566;
    *(uint64_t*)0x7fff001fed88 = v10816;

    // 0x141ee69f4: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v10907;

    // 0x141ee6a4c: cmp ax, 1
    *(bytes<0>*)<sym> = 0x124;

    // 0x141ee6a53: cmp dx, ax
    *(bytes<0>*)<sym> = 0x2;

    // 0x141ee6cc6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11774;

    // 0x141ee6cd1: cmp dword ptr [rbp - 0x98], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee6dcd: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v12122;

    // 0x141ee6dd5: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t567;
    *(uint8_t*)0x7fff001fee4e = t568;
    *(uint8_t*)0x7fff001fee4d = t569;
    *(uint8_t*)0x7fff001fee4c = t570;
    *(uint8_t*)0x7fff001fee4b = t571;
    *(uint8_t*)0x7fff001fee4a = t572;
    *(uint8_t*)0x7fff001fee49 = t573;
    *(uint64_t*)0x7fff001fee48 = v12135;

    // 0x141ee6dde: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t574;
    *(uint8_t*)0x7fff001fee76 = t575;
    *(uint8_t*)0x7fff001fee75 = t576;
    *(uint8_t*)0x7fff001fee74 = t577;
    *(uint8_t*)0x7fff001fee73 = t578;
    *(uint8_t*)0x7fff001fee72 = t579;
    *(uint8_t*)0x7fff001fee71 = t580;
    *(uint64_t*)0x7fff001fee70 = v12148;

    // 0x141ee6de3: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t581;
    *(uint8_t*)0x7fff001fee96 = t582;
    *(uint8_t*)0x7fff001fee95 = t583;
    *(uint8_t*)0x7fff001fee94 = t584;
    *(uint8_t*)0x7fff001fee93 = t585;
    *(uint8_t*)0x7fff001fee92 = t586;
    *(uint8_t*)0x7fff001fee91 = t587;
    *(uint64_t*)0x7fff001fee90 = v10792;

    // 0x141ee6def: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t588;
    *(uint8_t*)0x7fff001feece = t589;
    *(uint8_t*)0x7fff001feecd = t590;
    *(uint8_t*)0x7fff001feecc = t591;
    *(uint8_t*)0x7fff001feecb = t592;
    *(uint8_t*)0x7fff001feeca = t593;
    *(uint8_t*)0x7fff001feec9 = t594;
    *(uint64_t*)0x7fff001feec8 = v12172;

    // 0x141ee6dfe: mov qword ptr [r12 + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v12185;

    // 0x141ee6e06: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t595;
    *(uint8_t*)0x7fff001fef2e = t596;
    *(uint8_t*)0x7fff001fef2d = t597;
    *(uint8_t*)0x7fff001fef2c = t598;
    *(uint8_t*)0x7fff001fef2b = t599;
    *(uint8_t*)0x7fff001fef2a = t600;
    *(uint8_t*)0x7fff001fef29 = t601;
    *(uint64_t*)0x7fff001fef28 = v11636;

    // 0x141ee6e12: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v12209;

    // 0x141ee6e1a: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t602;
    *(uint8_t*)0x7fff001fef3e = t603;
    *(uint8_t*)0x7fff001fef3d = t604;
    *(uint8_t*)0x7fff001fef3c = t605;
    *(uint8_t*)0x7fff001fef3b = t606;
    *(uint8_t*)0x7fff001fef3a = t607;
    *(uint8_t*)0x7fff001fef39 = t608;
    *(uint64_t*)0x7fff001fef38 = v11879;

    // 0x141ee6e22: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v12030;

    // 0x141ee6e2a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v12086;

    // 0x141ee6e71: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12311;

    // 0x140e537b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t616;
    *(uint8_t*)0x7fff001fee36 = t617;
    *(uint8_t*)0x7fff001fee35 = t618;
    *(uint8_t*)0x7fff001fee34 = t619;
    *(uint8_t*)0x7fff001fee33 = t620;
    *(uint8_t*)0x7fff001fee32 = t621;
    *(uint8_t*)0x7fff001fee31 = t622;
    *(uint64_t*)0x7fff001fee30 = v12540;

    // 0x140e537fb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe60fc5119a002e14;

    // 0x140e5380b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x209333691abe77fb;

    // 0x140e53822: cmp r11, rax
    *(bytes<0>*)<sym> = 0x209333691abe77fc;

    // 0x140e53836: cmp r11, rax
    *(bytes<0>*)<sym> = 0xecd2353efe0c326a;

    // 0x140e53849: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xecd2353efe0c3269;

    // 0x140e5385f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v12688;

    // 0x140e53863: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v12567;

    // 0x140e538c1: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v12587;

    // 0x140e538cd: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xe8;
    *(uint8_t*)0x7fff001fed46 = 0x75;
    *(uint8_t*)0x7fff001fed45 = 0xb0;
    *(uint8_t*)0x7fff001fed44 = 0x5e;
    *(uint8_t*)0x7fff001fed43 = 0x92;
    *(uint8_t*)0x7fff001fed42 = 0xdd;
    *(uint8_t*)0x7fff001fed41 = 0x60;
    *(uint64_t*)0x7fff001fed40 = v12862;

    // 0x140e538d9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t623;
    *(uint8_t*)0x7fff001fed56 = t624;
    *(uint8_t*)0x7fff001fed55 = t625;
    *(uint8_t*)0x7fff001fed54 = t626;
    *(uint8_t*)0x7fff001fed53 = t627;
    *(uint8_t*)0x7fff001fed52 = t628;
    *(uint8_t*)0x7fff001fed51 = t629;
    *(uint64_t*)0x7fff001fed50 = v12875;

    // 0x140e538e5: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t630;
    *(uint8_t*)0x7fff001fed06 = t631;
    *(uint8_t*)0x7fff001fed05 = t632;
    *(uint8_t*)0x7fff001fed04 = t633;
    *(uint8_t*)0x7fff001fed03 = t634;
    *(uint8_t*)0x7fff001fed02 = t635;
    *(uint8_t*)0x7fff001fed01 = t636;
    *(uint64_t*)0x7fff001fed00 = v12888;

    // 0x140e538f1: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v12901;

    // 0x140e538fd: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t637;
    *(uint8_t*)0x7fff001fecf6 = t638;
    *(uint8_t*)0x7fff001fecf5 = t639;
    *(uint8_t*)0x7fff001fecf4 = t640;
    *(uint8_t*)0x7fff001fecf3 = t641;
    *(uint8_t*)0x7fff001fecf2 = t642;
    *(uint8_t*)0x7fff001fecf1 = t643;
    *(uint64_t*)0x7fff001fecf0 = v12914;

    // 0x140e5390c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t644;
    *(uint8_t*)0x7fff001fed0e = t645;
    *(uint8_t*)0x7fff001fed0d = t646;
    *(uint8_t*)0x7fff001fed0c = t647;
    *(uint8_t*)0x7fff001fed0b = t648;
    *(uint8_t*)0x7fff001fed0a = t649;
    *(uint8_t*)0x7fff001fed09 = t650;
    *(uint64_t*)0x7fff001fed08 = v12927;

    // 0x140e5391b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v12940;

    // 0x140e5392a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t651;
    *(uint8_t*)0x7fff001fecee = t652;
    *(uint8_t*)0x7fff001feced = t653;
    *(uint8_t*)0x7fff001fecec = t654;
    *(uint8_t*)0x7fff001feceb = t655;
    *(uint8_t*)0x7fff001fecea = t656;
    *(uint8_t*)0x7fff001fece9 = t657;
    *(uint64_t*)0x7fff001fece8 = v12953;

    // 0x140e53939: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12966;

    // 0x140e53948: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t658;
    *(uint8_t*)0x7fff001fece6 = t659;
    *(uint8_t*)0x7fff001fece5 = t660;
    *(uint8_t*)0x7fff001fece4 = t661;
    *(uint8_t*)0x7fff001fece3 = t662;
    *(uint8_t*)0x7fff001fece2 = t663;
    *(uint8_t*)0x7fff001fece1 = t664;
    *(uint64_t*)0x7fff001fece0 = v12979;

    // 0x140e53957: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t665;
    *(uint8_t*)0x7fff001fecde = t666;
    *(uint8_t*)0x7fff001fecdd = t667;
    *(uint8_t*)0x7fff001fecdc = t668;
    *(uint8_t*)0x7fff001fecdb = t669;
    *(uint8_t*)0x7fff001fecda = t670;
    *(uint8_t*)0x7fff001fecd9 = t671;
    *(uint64_t*)0x7fff001fecd8 = v12992;

    // 0x140e53966: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t672;
    *(uint8_t*)0x7fff001fecd6 = t673;
    *(uint8_t*)0x7fff001fecd5 = t674;
    *(uint8_t*)0x7fff001fecd4 = t675;
    *(uint8_t*)0x7fff001fecd3 = t676;
    *(uint8_t*)0x7fff001fecd2 = t677;
    *(uint8_t*)0x7fff001fecd1 = t678;
    *(uint64_t*)0x7fff001fecd0 = v13005;

    // 0x140e53975: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t679;
    *(uint8_t*)0x7fff001fecce = t680;
    *(uint8_t*)0x7fff001feccd = t681;
    *(uint8_t*)0x7fff001feccc = t682;
    *(uint8_t*)0x7fff001feccb = t683;
    *(uint8_t*)0x7fff001fecca = t684;
    *(uint8_t*)0x7fff001fecc9 = t685;
    *(uint64_t*)0x7fff001fecc8 = v13018;

    // 0x140e53980: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13031;

    // 0x140e539ac: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v13059;

    // 0x140e539c3: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v13089;

    // 0x140e539cd: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v13050;

    // 0x140e539e1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13131;

    // 0x140e539eb: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v12639;

    // 0x140e539f9: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v12658;

    // 0x140e53a1a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x10;
    *(uint64_t*)0x7fff001fed48 = v12569;

    // 0x140e53a24: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v13233;

    // 0x140e53a3b: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x9d;
    *(uint8_t*)0x7fff001fedce = 0xde;
    *(uint8_t*)0x7fff001fedcd = 0xa2;
    *(uint8_t*)0x7fff001fedcc = 0x3a;
    *(uint8_t*)0x7fff001fedcb = 0xea;
    *(uint8_t*)0x7fff001fedca = 0x99;
    *(uint8_t*)0x7fff001fedc9 = 0x9c;
    *(uint64_t*)0x7fff001fedc8 = v13077;

    // 0x140e53a94: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v12606;

    // 0x140e53aaf: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x9f1dd25c;

    // 0x140e53ac5: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140e53acc: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v13463;

    // 0x140e53ada: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13480;

    // 0x140e53ae6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v13438;

    // 0x140e53b0c: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x4f;
    *(uint8_t*)0x7fff001fed2a = 0x8e;
    *(uint8_t*)0x7fff001fed29 = 0xe9;
    *(uint64_t*)0x7fff001fed28 = v13442;

    // 0x140e53b1a: cmp cx, dx
    *(bytes<0>*)<sym> = 0x6d2;

    // 0x140e53b21: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v12120;

    // 0x140e53b2b: cmp r11w, dx
    *(bytes<0>*)<sym> = 0xfda4;

    // 0x140e53b66: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x711;

    // 0x140e53b71: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x8ef;

    // 0x140e53b81: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfe23;

    // 0x140e53ba4: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0xe23;

    // 0x140e53be7: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v13781;

    // 0x140e53bf7: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v13924;

    // 0x140e53c01: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v13777;

    // 0x140e53c19: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v13983;

    // 0x140e53c3c: cmp si, r11w
    *(bytes<0>*)<sym> = 0x6d2;

    // 0x140e53c45: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0xfda4;

    // 0x140e53c6f: cmp bx, di
    *(bytes<0>*)<sym> = 0xfff1;

    // 0x140e53c85: cmp r11w, di
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x140e53d97: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53da4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14506;

    // 0x140e53db0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v14526;

    // 0x140e53dbe: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v14543;

    // 0x140e53dca: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v14564;

    // 0x140e53dde: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v14589;

    // 0x140e53e2c: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x16d2;

    // 0x140e53e36: cmp bx, r10w
    *(bytes<0>*)<sym> = 0xeda4;

    // 0x140e53e62: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x1c4;

    // 0x140e53e6d: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x3e3c;

    // 0x140e53e7e: cmp r11w, bx
    *(bytes<0>*)<sym> = 0xc389;

    // 0x140e53e89: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x389;

    // 0x140e53ee6: cmp dx, si
    *(bytes<0>*)<sym> = 0x16d2;

    // 0x140e53efe: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xeda4;

    // 0x140e53f25: cmp r10w, si
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x140e53f2c: test r11w, r11w
    *(bytes<0>*)<sym> = 0x4;

    // 0x140e53f39: cmp r8w, si
    *(bytes<0>*)<sym> = 0xfff9;

    // 0x140e53f40: test r12w, r12w
    *(bytes<0>*)<sym> = 0x7;

    // 0x140e54048: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5409b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v15541;

    // 0x140e54159: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v15764;

    // 0x140e54190: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v15470;

    // 0x140e54277: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v16124;

    // 0x140e5427e: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed98 = 0x9f1dd25c;

    // 0x140e5428e: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140e54298: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v16178;

    // 0x140e542a9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16195;

    // 0x140e542c1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v16225;

    // 0x140e542fc: cmp ax, bx
    *(bytes<0>*)<sym> = 0x6d2;

    // 0x140e54306: cmp r11w, bx
    *(bytes<0>*)<sym> = 0xfda4;

    // 0x140e54344: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x711;

    // 0x140e5434f: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x8ef;

    // 0x140e5435f: cmp ax, r12w
    *(bytes<0>*)<sym> = 0xfe23;

    // 0x140e54381: test esi, 0xfff
    *(bytes<0>*)<sym> = 0xe23;

    // 0x140e543ba: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x1d25c;

    // 0x140e543c3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v16491;

    // 0x140e543cf: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v16634;

    // 0x140e543d5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v16487;

    // 0x140e543e8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v16689;

    // 0x140e5440b: cmp si, ax
    *(bytes<0>*)<sym> = 0x6d2;

    // 0x140e54413: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xfda4;

    // 0x140e5443a: cmp r11w, di
    *(bytes<0>*)<sym> = 0xfff1;

    // 0x140e54451: cmp ax, di
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x140e54561: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54571: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v17219;

    // 0x140e5457d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17239;

    // 0x140e54588: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x1a;
    *(uint8_t*)0x7fff001fed5e = 0xe0;
    *(uint8_t*)0x7fff001fed5d = 0xcd;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0x51;
    *(uint8_t*)0x7fff001fed5a = 0x16;
    *(uint8_t*)0x7fff001fed59 = 0x69;
    *(uint64_t*)0x7fff001fed58 = v17256;

    // 0x140e545a6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17287;

    // 0x140e545b8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x54;
    *(uint8_t*)0x7fff001fed66 = 0xe0;
    *(uint8_t*)0x7fff001fed65 = 0x79;
    *(uint8_t*)0x7fff001fed64 = 0xc8;
    *(uint8_t*)0x7fff001fed63 = 0xbe;
    *(uint8_t*)0x7fff001fed62 = 0x53;
    *(uint8_t*)0x7fff001fed61 = 0x45;
    *(uint64_t*)0x7fff001fed60 = v17310;

    // 0x140e545d3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x28;
    *(uint8_t*)0x7fff001fed6e = 0x2;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0xe3;
    *(uint8_t*)0x7fff001fed6b = 0x5e;
    *(uint8_t*)0x7fff001fed6a = 0x30;
    *(uint8_t*)0x7fff001fed69 = 0x6;
    *(uint64_t*)0x7fff001fed68 = v17340;

    // 0x140e545df: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v17359;

    // 0x140e5462f: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x16d2;

    // 0x140e54639: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0xeda4;

    // 0x140e54663: cmp di, bx
    *(bytes<0>*)<sym> = 0x1c4;

    // 0x140e5466d: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x3e3c;

    // 0x140e5467e: cmp r9w, bx
    *(bytes<0>*)<sym> = 0xc389;

    // 0x140e54689: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x389;

    // 0x140e546e0: cmp cx, di
    *(bytes<0>*)<sym> = 0x16d2;

    // 0x140e546f6: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xeda4;

    // 0x140e5471d: cmp si, di
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x140e54723: test r9w, r9w
    *(bytes<0>*)<sym> = 0x4;

    // 0x140e54730: cmp r8w, di
    *(bytes<0>*)<sym> = 0xfff9;

    // 0x140e54737: test r12w, r12w
    *(bytes<0>*)<sym> = 0x7;

    // 0x140e54842: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e548fa: cmp dil, 1
    *(bytes<0>*)<sym> = 0x5;

    // 0x140e54902: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x140e54929: cmp r8b, 8
    *(bytes<0>*)<sym> = 0xe;

    // 0x140e54933: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x8;

    // 0x140e549d5: cmp dil, 2
    *(bytes<0>*)<sym> = 0x5;

    // 0x140e549dc: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54a06: cmp dil, 1
    *(bytes<0>*)<sym> = 0xf;

    // 0x140e54a0c: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54a81: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x98;
    *(uint8_t*)0x7fff001fecc6 = 0xab;
    *(uint8_t*)0x7fff001fecc5 = 0x90;
    *(uint8_t*)0x7fff001fecc4 = 0x2;
    *(uint8_t*)0x7fff001fecc3 = 0x33;
    *(uint8_t*)0x7fff001fecc2 = 0xfb;
    *(uint8_t*)0x7fff001fecc1 = 0x33;
    *(uint64_t*)0x7fff001fecc0 = v19046;

    // 0x140e54b49: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x98;
    *(uint8_t*)0x7fff001fee0e = 0xab;
    *(uint8_t*)0x7fff001fee0d = 0x90;
    *(uint8_t*)0x7fff001fee0c = 0x2;
    *(uint8_t*)0x7fff001fee0b = 0x33;
    *(uint8_t*)0x7fff001fee0a = 0xfb;
    *(uint8_t*)0x7fff001fee09 = 0x33;
    *(uint64_t*)0x7fff001fee08 = v19275;

    // 0x140e54b55: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x98;
    *(uint8_t*)0x7fff001fee26 = 0xab;
    *(uint8_t*)0x7fff001fee25 = 0x90;
    *(uint8_t*)0x7fff001fee24 = 0x2;
    *(uint8_t*)0x7fff001fee23 = 0x33;
    *(uint8_t*)0x7fff001fee22 = 0xfb;
    *(uint8_t*)0x7fff001fee21 = 0x33;
    *(uint64_t*)0x7fff001fee20 = v19292;

    // 0x140e54b61: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x98;
    *(uint8_t*)0x7fff001fede6 = 0xab;
    *(uint8_t*)0x7fff001fede5 = 0x90;
    *(uint8_t*)0x7fff001fede4 = 0x2;
    *(uint8_t*)0x7fff001fede3 = 0x33;
    *(uint8_t*)0x7fff001fede2 = 0xfb;
    *(uint8_t*)0x7fff001fede1 = 0x33;
    *(uint64_t*)0x7fff001fede0 = v19309;

    // 0x140e54b6d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x98;
    *(uint8_t*)0x7fff001fed96 = 0xab;
    *(uint8_t*)0x7fff001fed95 = 0x90;
    *(uint8_t*)0x7fff001fed94 = 0x2;
    *(uint8_t*)0x7fff001fed93 = 0x33;
    *(uint8_t*)0x7fff001fed92 = 0xfb;
    *(uint8_t*)0x7fff001fed91 = 0x33;
    *(uint64_t*)0x7fff001fed90 = v19326;

    // 0x140e54b7f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x98;
    *(uint8_t*)0x7fff001fedf6 = 0xab;
    *(uint8_t*)0x7fff001fedf5 = 0x90;
    *(uint8_t*)0x7fff001fedf4 = 0x2;
    *(uint8_t*)0x7fff001fedf3 = 0x33;
    *(uint8_t*)0x7fff001fedf2 = 0xfb;
    *(uint8_t*)0x7fff001fedf1 = 0x33;
    *(uint64_t*)0x7fff001fedf0 = v19345;

    // 0x140e54c8f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v19665;

    // 0x140e54d77: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xa1;
    *(uint8_t*)0x7fff001fedde = 0x82;
    *(uint8_t*)0x7fff001feddd = 0x35;
    *(uint8_t*)0x7fff001feddc = 0x6a;
    *(uint8_t*)0x7fff001feddb = 0xe6;
    *(uint8_t*)0x7fff001fedda = 0xa7;
    *(uint8_t*)0x7fff001fedd9 = 0xdb;
    *(uint64_t*)0x7fff001fedd8 = v19926;

    // 0x140e54d88: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xc1;
    *(uint8_t*)0x7fff001fedae = 0x5f;
    *(uint8_t*)0x7fff001fedad = 0xe5;
    *(uint8_t*)0x7fff001fedac = 0xa5;
    *(uint8_t*)0x7fff001fedab = 0x4c;
    *(uint8_t*)0x7fff001fedaa = 0xae;
    *(uint8_t*)0x7fff001feda9 = 0xb;
    *(uint64_t*)0x7fff001feda8 = v19946;

    // 0x140e54d92: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x5a;
    *(uint8_t*)0x7fff001fee16 = 0xb;
    *(uint8_t*)0x7fff001fee15 = 0x75;
    *(uint8_t*)0x7fff001fee14 = 0xa7;
    *(uint8_t*)0x7fff001fee13 = 0x80;
    *(uint8_t*)0x7fff001fee12 = 0xa9;
    *(uint8_t*)0x7fff001fee11 = 0x3e;
    *(uint64_t*)0x7fff001fee10 = v19965;

    // 0x140e54d99: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xc8;
    *(uint8_t*)0x7fff001fed9e = 0xde;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x75;
    *(uint8_t*)0x7fff001fed9b = 0x14;
    *(uint8_t*)0x7fff001fed9a = 0x5;
    *(uint8_t*)0x7fff001fed99 = 0xcb;
    *(uint64_t*)0x7fff001fed98 = v19984;

    // 0x140e54dee: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x95e5af3bc0492ddf;

    // 0x140e54dfc: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20100;

    // 0x140e54ebd: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20315;

    // 0x140e54ee3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20356;

    // 0x140e54ef5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20371;

    // 0x140e54f32: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v20428;

    // 0x140e54f4f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9f3bf35b3562a5f7;

    // 0x140e54f62: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20484;

    // 0x140e54f95: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xf3;
    *(uint8_t*)0x7fff001fedbe = 0xe8;
    *(uint8_t*)0x7fff001fedbd = 0xbb;
    *(uint8_t*)0x7fff001fedbc = 0x59;
    *(uint8_t*)0x7fff001fedbb = 0xa7;
    *(uint8_t*)0x7fff001fedba = 0x13;
    *(uint8_t*)0x7fff001fedb9 = 0x2e;
    *(uint64_t*)0x7fff001fedb8 = v20555;

    // 0x140e55078: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v20819;

    // 0x140e550c2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed2cbc2dd6dd5718;

    // 0x140e550d6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20926;

    // 0x140e5527a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t686;
    *(uint8_t*)0x7fff001fedd6 = t687;
    *(uint8_t*)0x7fff001fedd5 = t688;
    *(uint8_t*)0x7fff001fedd4 = t689;
    *(uint8_t*)0x7fff001fedd3 = t690;
    *(uint8_t*)0x7fff001fedd2 = t691;
    *(uint8_t*)0x7fff001fedd1 = t692;
    *(uint64_t*)0x7fff001fedd0 = v21419;

    // 0x140e5529a: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21366;

    // 0x140e552ab: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xf3;
    *(uint8_t*)0x7fff001fee06 = 0xc2;
    *(uint8_t*)0x7fff001fee05 = 0xdc;
    *(uint8_t*)0x7fff001fee04 = 0x19;
    *(uint8_t*)0x7fff001fee03 = 0xaa;
    *(uint8_t*)0x7fff001fee02 = 0x56;
    *(uint8_t*)0x7fff001fee01 = 0x4b;
    *(uint64_t*)0x7fff001fee00 = v21496;

    // 0x140e552e9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v21588;

    // 0x140e55310: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = 0xf3;
    *(uint8_t*)0x7fff001fee46 = 0xc2;
    *(uint8_t*)0x7fff001fee45 = 0xdc;
    *(uint8_t*)0x7fff001fee44 = 0x19;
    *(uint8_t*)0x7fff001fee43 = 0xaa;
    *(uint8_t*)0x7fff001fee42 = 0x56;
    *(uint8_t*)0x7fff001fee41 = 0x4b;
    *(uint64_t*)0x7fff001fee40 = v21504;

    // 0x140e55313: mov qword ptr [r15 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v21637;

    // 0x140e5531e: mov eax, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x140e55321: and eax, 0x418a83f6
    *(bytes<0>*)<sym> = t694;

    // 0x140e55326: add eax, eax
    *(bytes<0>*)<sym> = t695;

    // 0x140e55357: and eax, 0x2709d22d
    *(bytes<0>*)<sym> = t696;

    // 0x140e5535c: cmp r9, rdi
    *(bytes<0>*)<sym> = t697;

    // 0x140e5535f: adc edx, 0
    *(bytes<0>*)<sym> = t698;

    // 0x140e55365: cmp r9, r8
    *(bytes<0>*)<sym> = t699;

    // 0x140e55368: sbb edx, eax
    *(bytes<0>*)<sym> = t700;

    // 0x140e5536a: add edx, 0x1384e916
    *(bytes<0>*)<sym> = t701;

    // 0x140e55381: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v21635;

    // 0x140e5538f: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t702;
    *(uint8_t*)0x7fff001fee76 = t703;
    *(uint8_t*)0x7fff001fee75 = t704;
    *(uint8_t*)0x7fff001fee74 = t705;
    *(uint8_t*)0x7fff001fee73 = t706;
    *(uint8_t*)0x7fff001fee72 = t707;
    *(uint8_t*)0x7fff001fee71 = t708;
    *(uint64_t*)0x7fff001fee70 = v21829;

    // 0x140e553ab: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v21864;

    // 0x140e553c3: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t709;
    *(uint8_t*)0x7fff001fee96 = t710;
    *(uint8_t*)0x7fff001fee95 = t711;
    *(uint8_t*)0x7fff001fee94 = t712;
    *(uint8_t*)0x7fff001fee93 = t713;
    *(uint8_t*)0x7fff001fee92 = t714;
    *(uint8_t*)0x7fff001fee91 = t715;
    *(uint64_t*)0x7fff001fee90 = v21899;

    // 0x140e553e2: mov qword ptr [r15 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t716;
    *(uint8_t*)0x7fff001feece = t717;
    *(uint8_t*)0x7fff001feecd = t718;
    *(uint8_t*)0x7fff001feecc = t719;
    *(uint8_t*)0x7fff001feecb = t720;
    *(uint8_t*)0x7fff001feeca = t721;
    *(uint8_t*)0x7fff001feec9 = t722;
    *(uint64_t*)0x7fff001feec8 = v21954;

    // 0x140e55405: mov qword ptr [r15 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v21985;

    // 0x140e5543e: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v22077;

    // 0x140e55499: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x4e;
    *(uint8_t*)0x7fff001fef36 = 0x13;
    *(uint8_t*)0x7fff001fef35 = 0xa4;
    *(uint8_t*)0x7fff001fef34 = 0x5a;
    *(uint8_t*)0x7fff001fef33 = 0x41;
    *(uint8_t*)0x7fff001fef32 = 0x8a;
    *(uint8_t*)0x7fff001fef31 = 0x83;
    *(uint64_t*)0x7fff001fef30 = v22167;

    // 0x140e554b5: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t723;
    *(uint8_t*)0x7fff001fef3e = t724;
    *(uint8_t*)0x7fff001fef3d = t725;
    *(uint8_t*)0x7fff001fef3c = t726;
    *(uint8_t*)0x7fff001fef3b = t727;
    *(uint8_t*)0x7fff001fef3a = t728;
    *(uint8_t*)0x7fff001fef39 = t729;
    *(uint64_t*)0x7fff001fef38 = v22202;

    // 0x140e554d1: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t730;
    *(uint8_t*)0x7fff001fef66 = t731;
    *(uint8_t*)0x7fff001fef65 = t732;
    *(uint8_t*)0x7fff001fef64 = t733;
    *(uint8_t*)0x7fff001fef63 = t734;
    *(uint8_t*)0x7fff001fef62 = t735;
    *(uint8_t*)0x7fff001fef61 = t736;
    *(uint64_t*)0x7fff001fef60 = v22237;

    // 0x140e555b6: mov qword ptr [r15 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x10;
    *(uint64_t*)0x7fff001fef90 = v22457;

    // 0x140e555d2: mov qword ptr [r15 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t737;
    *(uint8_t*)0x7fff001fef9e = t738;
    *(uint8_t*)0x7fff001fef9d = t739;
    *(uint8_t*)0x7fff001fef9c = t740;
    *(uint8_t*)0x7fff001fef9b = t741;
    *(uint8_t*)0x7fff001fef9a = t742;
    *(uint8_t*)0x7fff001fef99 = t743;
    *(uint64_t*)0x7fff001fef98 = v22492;

    // 0x140e555f5: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v22527;

    // 0x140e55629: mov qword ptr [r15 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v22602;

    // 0x140e55669: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v22664;

    // 0x140e556a8: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v22719;

    // 0x14048b36f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x14048b374;

    // 0x14048b37c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x14048b380;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t744;
    *(uint8_t*)0x7fff001feff6 = t745;
    *(uint8_t*)0x7fff001feff5 = t746;
    *(uint8_t*)0x7fff001feff4 = t747;
    *(uint8_t*)0x7fff001feff3 = t748;
    *(uint8_t*)0x7fff001feff2 = t749;
    *(uint8_t*)0x7fff001feff1 = t750;
    *(uint64_t*)0x7fff001feff0 = v22892;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t751;
    *(uint8_t*)0x7fff001fefee = t752;
    *(uint8_t*)0x7fff001fefed = t753;
    *(uint8_t*)0x7fff001fefec = t754;
    *(uint8_t*)0x7fff001fefeb = t755;
    *(uint8_t*)0x7fff001fefea = t756;
    *(uint8_t*)0x7fff001fefe9 = t757;
    *(uint64_t*)0x7fff001fefe8 = v22900;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t758;
    *(uint8_t*)0x7fff001fefe6 = t759;
    *(uint8_t*)0x7fff001fefe5 = t760;
    *(uint8_t*)0x7fff001fefe4 = t761;
    *(uint8_t*)0x7fff001fefe3 = t762;
    *(uint8_t*)0x7fff001fefe2 = t763;
    *(uint8_t*)0x7fff001fefe1 = t764;
    *(uint64_t*)0x7fff001fefe0 = v22932;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x10;
    *(uint64_t*)0x7fff001fefd8 = v22930;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x2ff5a2338d85a1ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
