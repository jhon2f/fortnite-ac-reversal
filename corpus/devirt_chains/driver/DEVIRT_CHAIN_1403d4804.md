# Devirtualized pseudocode — chain driver_1403d4804

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d4804` |
| seed | `0x9321e213c96ea144` |
| insns_emulated | `3776` |
| expected_insns | `3715` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140444ce0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3389 |
| raw mem_writes | 2957 |
| stmts after lifting | 6346 |
| constant-only writes before fold | 4220 |
| constant-only writes after fold  | 4220 |
| byte-stores coalesced | 290 |
| stmts killed by DCE | 2788 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff360
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2839 & v2815)
    t2 = (v2792 >> 0x27)
    t3 = zext<?>(v2885)
    t4 = (v2886 << 0x27)
    t5 = (v2894 | v2841)
    t6 = (v3218 - v2901)
    t7 = (v9632 & v9628)
    t8 = (v9615 | v9634)
    t9 = (v9663 | v9634)
   t10 = (v9674 * v9672)
   t11 = (v9676 - v9630)
   t12 = (v9641 * v9694)
   t13 = (v9696 - v9700)
   t14 = (v9672 * v9665)
   t15 = -(v9630)
   t16 = (v9732 + v9746)
   t17 = (v9665 * v9694)
   t18 = (v9762 + v9746)
   t19 = (v9826 * v9630)
   t20 = (v9621 - v9973)
   t21 = (v9983 + v9975)
   t22 = -(v10041)
   t23 = -(v10043)
   t24 = (v10279 - v10291)
   t25 = (v10287 - v10291)
   t26 = (v10275 * v10291)
   t27 = (v10283 * v10291)
   t28 = (v10371 * v10291)
   t29 = (v11212 - v11216)
   t30 = (v11234 - v11238)
   t31 = -(v11216)
   t32 = (v11360 * v11216)
   t33 = (v13930 ^ v13928)
   t34 = (v13932 * v13928)
   t35 = (v13943 >> 0x3c)
   t36 = (v13952 >> 0x20)
   t37 = (v13954 >> (zext<64>(extract<7:0>(v13945)) & 0x3f))
   t38 = (v13961 ^ v13939)
   t39 = (v13977 ^ v13975)
   t40 = (v13979 * v13975)
   t41 = (v13990 >> 0x3c)
   t42 = (v13999 >> 0x20)
   t43 = (v14001 >> (zext<64>(extract<7:0>(v13992)) & 0x3f))
   t44 = (v13968 * v13928)
   t45 = (v14008 ^ v13986)
   t46 = (v14019 * v13975)
   t47 = (v14015 ^ v14026)
   t48 = concat(0x0, ((v14126 == 1) ? 0x1 : 0x0))
   t49 = (v14145 ^ v14143)
   t50 = (v14147 * v14143)
   t51 = (v14158 >> 0x3c)
   t52 = (v14167 >> 0x20)
   t53 = (v14169 >> (zext<64>(extract<7:0>(v14160)) & 0x3f))
   t54 = (v14176 ^ v14154)
   t55 = (v14183 * v14143)
   t56 = (v14190 ^ v14026)
   t57 = concat(0x0, ((v14209 == 1) ? 0x1 : 0x0))
   t58 = (v14219 ^ v14217)
   t59 = (v14232 * v14217)
   t60 = (v14243 >> 0x3c)
   t61 = (v14252 >> 0x20)
   t62 = (v14254 >> (zext<64>(extract<7:0>(v14245)) & 0x3f))
   t63 = (v14261 ^ v14239)
   t64 = (v14268 * v14217)
   t65 = zext<?>(v14279)
   t66 = concat(extract<63:8>(v14280), (((v14126 == 1) ? 0x1 : 0x0) & ((v14209 == 1) ? 0x1 : 0x0)))
   t67 = concat(extract<63:8>(v14280), 0x0)
   t68 = (v14275 ^ v14026)
   t69 = concat(0x0, ((v14318 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v14322)
   t71 = (v14334 ^ v14332)
   t72 = (v14336 * v14332)
   t73 = (v14347 >> 0x3c)
   t74 = (v14356 >> 0x20)
   t75 = (v14358 >> (zext<64>(extract<7:0>(v14349)) & 0x3f))
   t76 = (v14365 ^ v14343)
   t77 = (v14372 * v14332)
   t78 = (v14379 ^ v14026)
   t79 = (v14406 + v14398)
   t80 = (v14465 ^ v14461)
   t81 = (v14467 * v14461)
   t82 = (v14478 >> 0x3c)
   t83 = (v14487 >> 0x20)
   t84 = (v14489 >> (zext<64>(extract<7:0>(v14480)) & 0x3f))
   t85 = (v14496 ^ v14474)
   t86 = (v14503 * v14461)
   t87 = (v14516 ^ v14514)
   t88 = (v14518 * v14514)
   t89 = (v14529 >> 0x3c)
   t90 = (v14538 >> 0x20)
   t91 = (v14540 >> (zext<64>(extract<7:0>(v14531)) & 0x3f))
   t92 = (v14547 ^ v14525)
   t93 = (v14554 * v14514)
   t94 = (v14561 ^ v14510)
   t95 = (v14574 ^ v14572)
   t96 = (v14576 * v14572)
   t97 = (v14587 >> 0x3c)
   t98 = (v14596 >> 0x20)
   t99 = (v14598 >> (zext<64>(extract<7:0>(v14589)) & 0x3f))
  t100 = (v14612 ^ v14565)
  t101 = (v14605 ^ v14583)
  t102 = (v14621 * v14572)
  t103 = (v14628 ^ v14510)
  t104 = (v14639 ^ v14632)
  t105 = (v14641 | v14614)
  t106 = (v14657 ^ v14655)
  t107 = (v14659 * v14655)
  t108 = (v14670 >> 0x3c)
  t109 = (v14679 >> 0x20)
  t110 = (v14681 >> (zext<64>(extract<7:0>(v14672)) & 0x3f))
  t111 = (v14688 ^ v14666)
  t112 = (v14695 * v14655)
  t113 = (v14702 ^ v14510)
  t114 = (v14713 ^ v14706)
  t115 = (v14715 | v14648)
  t116 = concat(0x0, ((v14734 == 0) ? 0x1 : 0x0))
  t117 = (v15325 & v15327)
  t118 = (v15329 + v15329)
  t119 = (v15323 + v15327)
  t120 = (v15344 - v15336)
  t121 = (v15356 >> 0x24)
  t122 = zext<?>(v15374)
  t123 = (v15384 & v15382)
  t124 = (v15346 & v15382)
  t125 = (v15323 >> 0x25)
  t126 = zext<?>(v15424)
  t127 = (v15348 & v15382)
  t128 = zext<?>(v15448)
  t129 = (v15449 << 0x25)
  t130 = (v15457 | v15433)
  t131 = (v15471 * v15464)
  t132 = (v15477 - v15479)
  t133 = (v15473 - v15479)
  t134 = (v15595 * v15597)
  t135 = (v15615 * v15464)
  t136 = zext<?>(v15889)
  t137 = concat(extract<63:8>(v15890), (((v14318 == 1) ? 0x1 : 0x0) & ((v14209 == 1) ? 0x1 : 0x0)))
  t138 = concat(extract<63:8>(v15890), 0x0)
  t139 = zext<?>(v15928)
  t140 = concat(extract<63:8>(v15929), 0x0)
  t141 = zext<?>(v16972)
  t142 = zext<?>(v17183)
  t143 = zext<?>(v17244)
  t144 = zext<?>(v17575)
  t145 = zext<?>(v17666)
  t146 = (v18291 * v18278)
  t147 = (v18299 ^ v18297)
  t148 = (v18303 * v18297)
  t149 = (v18314 >> 0x3c)
  t150 = (v18323 >> 0x20)
  t151 = (v18325 >> (zext<64>(extract<7:0>(v18316)) & 0x3f))
  t152 = (v18332 ^ v18310)
  t153 = (v18339 * v18297)
  t154 = (v18354 ^ v18352)
  t155 = (v18356 * v18352)
  t156 = (v18367 >> 0x3c)
  t157 = (v18376 >> 0x20)
  t158 = (v18378 >> (zext<64>(extract<7:0>(v18369)) & 0x3f))
  t159 = (v18394 ^ v18392)
  t160 = (v18407 * v18392)
  t161 = (v18418 >> 0x3c)
  t162 = (v18427 >> 0x20)
  t163 = (v18429 >> (zext<64>(extract<7:0>(v18420)) & 0x3f))
  t164 = (v18385 ^ v18363)
  t165 = (v18443 * v18352)
  t166 = (v18436 ^ v18414)
  t167 = (v18454 * v18392)
  t168 = (v18467 ^ v18465)
  t169 = (v18469 * v18465)
  t170 = (v18480 >> 0x3c)
  t171 = (v18489 >> 0x20)
  t172 = (v18491 >> (zext<64>(extract<7:0>(v18482)) & 0x3f))
  t173 = (v18498 ^ v18476)
  t174 = (v18505 * v18465)
  t175 = (v18450 ^ v18350)
  t176 = (v18461 ^ v18350)
  t177 = (v18512 ^ v18350)
  t178 = (v18592 ^ v18585)
  t179 = concat(0x0, ((v18606 == 0) ? 0x1 : 0x0))
  t180 = (v18621 ^ v18578)
  t181 = concat(0x0, ((v18635 == 0) ? 0x1 : 0x0))
  t182 = (v18650 ^ v18571)
  t183 = concat(0x0, ((v18664 == 0) ? 0x1 : 0x0))
  t184 = (v18659 | v18630)
  t185 = (v18679 | v18601)
  t186 = concat(0x0, ((v18691 == 1) ? 0x1 : 0x0))
  t187 = (v18956 * v18939)
  t188 = (v18964 * v18962)
  t189 = (v18958 + v18966)
  t190 = (v20233 ^ v20231)
  t191 = (v20235 * v20231)
  t192 = (v20246 >> 0x3c)
  t193 = (v20255 >> 0x20)
  t194 = (v20257 >> (zext<64>(extract<7:0>(v20248)) & 0x3f))
  t195 = (v20264 ^ v20242)
  t196 = (v20283 * v20231)
  t197 = (v20290 ^ v18350)
  t198 = (v20386 + v20336)
  t199 = -(v20863)
  t200 = (v20948 * v20950)
  t201 = (v20966 * v20964)
  t202 = (v20968 + v20952)
  t203 = (v20960 * v20946)
  t204 = (v20984 * v20950)
  t205 = (v20986 + v20980)
  t206 = (v21018 * v20950)
  t207 = (v20950 * v20964)
  t208 = (v21047 >> 0x1f)
  t209 = (v21020 + v21051)
  t210 = (v21058 + v21010)
  t211 = (v21074 + v21010)
  t212 = (v21127 | v18608)
  t213 = (v21136 | v17858)
  t214 = (v21138 | v21154)
  t215 = (v21168 * v21161)
  t216 = (v21174 + v21170)
  t217 = (v21201 * v21208)
  t218 = (v21218 * v21216)
  t219 = (v21220 + v21214)
  t220 = (v21242 * v21208)
  t221 = (v21244 + v19012)
  t222 = (v21208 * v21216)
  t223 = (v21256 + v18993)
  t224 = -(v21612)
  t225 = zext<?>(v21652)
  t226 = zext<?>(v21657)
  t227 = zext<?>(v21667)
  t228 = zext<?>(v21670)
  t229 = zext<?>(v21678)
  t230 = zext<?>(v21687)
  t231 = zext<?>(v21695)
  t232 = zext<?>(v21704)
  t233 = zext<?>(v21707)
  t234 = zext<?>(v21716)
  t235 = concat(0x0, (((~(v21802) & ~(v21806)) == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, (((~(v21819) & ~(v21823)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v21844)
  t238 = zext<?>(v21847)
  t239 = (v21856 << 0x19)
  t240 = (v21717 | v21858)
  t241 = zext<?>(v21872)
  t242 = zext<?>(v21880)
  t243 = concat(0x0, (((~(v21898) & ~(v21902)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v21913)
  t245 = zext<?>(v21916)
  t246 = concat(0x0, ((v21923 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v21927)
  t248 = zext<?>(v21935)
  t249 = concat(extract<63:16>(v21936), (extract<15:0>(v21935) - zext<?>(v21945)))
  t250 = (v21865 & v22059)
  t251 = (v22061 + v21648)
  t252 = zext<?>(v22076)
  t253 = (v22077 << 0x32)
  t254 = (v22092 + v22085)
  t255 = (v22179 + v20294)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = extract<63:56>(v2403)
  t320 = extract<55:48>(v2403)
  t321 = extract<47:40>(v2403)
  t322 = extract<39:32>(v2403)
  t323 = extract<31:24>(v2403)
  t324 = extract<23:16>(v2403)
  t325 = extract<15:8>(v2403)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = (extract<31:0>(v2848) + zext<?>(v2879))
  t341 = extract<63:56>(v3392)
  t342 = extract<55:48>(v3392)
  t343 = extract<47:40>(v3392)
  t344 = extract<39:32>(v3392)
  t345 = extract<31:24>(v3392)
  t346 = extract<23:16>(v3392)
  t347 = extract<15:8>(v3392)
  t348 = extract<63:56>(v3405)
  t349 = extract<55:48>(v3405)
  t350 = extract<47:40>(v3405)
  t351 = extract<39:32>(v3405)
  t352 = extract<31:24>(v3405)
  t353 = extract<23:16>(v3405)
  t354 = extract<15:8>(v3405)
  t355 = extract<63:56>(v3418)
  t356 = extract<55:48>(v3418)
  t357 = extract<47:40>(v3418)
  t358 = extract<39:32>(v3418)
  t359 = extract<31:24>(v3418)
  t360 = extract<23:16>(v3418)
  t361 = extract<15:8>(v3418)
  t362 = extract<63:56>(v3444)
  t363 = extract<55:48>(v3444)
  t364 = extract<47:40>(v3444)
  t365 = extract<39:32>(v3444)
  t366 = extract<31:24>(v3444)
  t367 = extract<23:16>(v3444)
  t368 = extract<15:8>(v3444)
  t369 = extract<63:56>(v9939)
  t370 = extract<55:48>(v9939)
  t371 = extract<47:40>(v9939)
  t372 = extract<39:32>(v9939)
  t373 = extract<31:24>(v9939)
  t374 = extract<23:16>(v9939)
  t375 = extract<15:8>(v9939)
  t376 = extract<63:56>(v10249)
  t377 = extract<55:48>(v10249)
  t378 = extract<47:40>(v10249)
  t379 = extract<39:32>(v10249)
  t380 = extract<31:24>(v10249)
  t381 = extract<23:16>(v10249)
  t382 = extract<15:8>(v10249)
  t383 = extract<63:56>(v10479)
  t384 = extract<55:48>(v10479)
  t385 = extract<47:40>(v10479)
  t386 = extract<39:32>(v10479)
  t387 = extract<31:24>(v10479)
  t388 = extract<23:16>(v10479)
  t389 = extract<15:8>(v10479)
  t390 = extract<63:56>(v11437)
  t391 = extract<55:48>(v11437)
  t392 = extract<47:40>(v11437)
  t393 = extract<39:32>(v11437)
  t394 = extract<31:24>(v11437)
  t395 = extract<23:16>(v11437)
  t396 = extract<15:8>(v11437)
  t397 = extract<63:56>(v12037)
  t398 = extract<55:48>(v12037)
  t399 = extract<47:40>(v12037)
  t400 = extract<39:32>(v12037)
  t401 = extract<31:24>(v12037)
  t402 = extract<23:16>(v12037)
  t403 = extract<15:8>(v12037)
  t404 = extract<63:56>(v12321)
  t405 = extract<55:48>(v12321)
  t406 = extract<47:40>(v12321)
  t407 = extract<39:32>(v12321)
  t408 = extract<31:24>(v12321)
  t409 = extract<23:16>(v12321)
  t410 = extract<15:8>(v12321)
  t411 = extract<63:56>(v12346)
  t412 = extract<55:48>(v12346)
  t413 = extract<47:40>(v12346)
  t414 = extract<39:32>(v12346)
  t415 = extract<31:24>(v12346)
  t416 = extract<23:16>(v12346)
  t417 = extract<15:8>(v12346)
  t418 = extract<63:56>(v12372)
  t419 = extract<55:48>(v12372)
  t420 = extract<47:40>(v12372)
  t421 = extract<39:32>(v12372)
  t422 = extract<31:24>(v12372)
  t423 = extract<23:16>(v12372)
  t424 = extract<15:8>(v12372)
  t425 = extract<63:56>(v12385)
  t426 = extract<55:48>(v12385)
  t427 = extract<47:40>(v12385)
  t428 = extract<39:32>(v12385)
  t429 = extract<31:24>(v12385)
  t430 = extract<23:16>(v12385)
  t431 = extract<15:8>(v12385)
  t432 = extract<63:56>(v12437)
  t433 = extract<55:48>(v12437)
  t434 = extract<47:40>(v12437)
  t435 = extract<39:32>(v12437)
  t436 = extract<31:24>(v12437)
  t437 = extract<23:16>(v12437)
  t438 = extract<15:8>(v12437)
  t439 = extract<63:56>(v12452)
  t440 = extract<55:48>(v12452)
  t441 = extract<47:40>(v12452)
  t442 = extract<39:32>(v12452)
  t443 = extract<31:24>(v12452)
  t444 = extract<23:16>(v12452)
  t445 = extract<15:8>(v12452)
  t446 = extract<63:56>(v12478)
  t447 = extract<55:48>(v12478)
  t448 = extract<47:40>(v12478)
  t449 = extract<39:32>(v12478)
  t450 = extract<31:24>(v12478)
  t451 = extract<23:16>(v12478)
  t452 = extract<15:8>(v12478)
  t453 = (v14104 - v14111)
  t454 = (v14194 - v14201)
  t455 = ((v14209 == 1) ? 0x1 : 0x0)
  t456 = extract<63:56>(v12502)
  t457 = extract<55:48>(v12502)
  t458 = extract<47:40>(v12502)
  t459 = extract<39:32>(v12502)
  t460 = extract<31:24>(v12502)
  t461 = extract<23:16>(v12502)
  t462 = extract<15:8>(v12502)
  t463 = extract<31:0>(v14130)
  t464 = (v14296 - v14303)
  t465 = extract<31:0>(v14320)
  t466 = ((v14318 == 1) ? 0x1 : 0x0)
  t467 = extract<31:0>(v14736)
  t468 = (extract<31:0>(v15358) & 0x600)
  t469 = (v15393 - v15386)
  t470 = ((0x300 + extract<31:0>(v15400)) + zext<?>(v15418))
  t471 = (v15393 - v15433)
  t472 = (v15424 - (v15374 + zext<?>(v15442)))
  t473 = extract<63:56>(v15587)
  t474 = extract<55:48>(v15587)
  t475 = extract<47:40>(v15587)
  t476 = extract<39:32>(v15587)
  t477 = extract<31:24>(v15587)
  t478 = extract<23:16>(v15587)
  t479 = extract<15:8>(v15587)
  t480 = extract<63:56>(v15607)
  t481 = extract<55:48>(v15607)
  t482 = extract<47:40>(v15607)
  t483 = extract<39:32>(v15607)
  t484 = extract<31:24>(v15607)
  t485 = extract<23:16>(v15607)
  t486 = extract<15:8>(v15607)
  t487 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v11448, v11449, v11450, v11451, v11452, v11453, v11454, v11455)
  t488 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t489 = concat(v10917, v10918, v10919, v10920, v10921, v10922, v10923, v10924, v16149, v16150, v16151, v16152, v16153, v16154, v16155, v16156)
  t490 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v16088, v16089, v16090, v16091, v16092, v16093, v16094, v16095)
  t491 = concat(v16077, v16078, v16079, v16080, v16081, v16082, v16083, v16084, v16066, v16067, v16068, v16069, v16070, v16071, v16072, v16073)
  t492 = extract<63:56>(v16882)
  t493 = extract<55:48>(v16882)
  t494 = extract<47:40>(v16882)
  t495 = extract<39:32>(v16882)
  t496 = extract<31:24>(v16882)
  t497 = extract<23:16>(v16882)
  t498 = extract<15:8>(v16882)
  t499 = extract<63:56>(v18278)
  t500 = extract<55:48>(v18278)
  t501 = extract<47:40>(v18278)
  t502 = extract<39:32>(v18278)
  t503 = extract<31:24>(v18278)
  t504 = extract<23:16>(v18278)
  t505 = extract<15:8>(v18278)
  t506 = extract<63:56>(v18301)
  t507 = extract<55:48>(v18301)
  t508 = extract<47:40>(v18301)
  t509 = extract<39:32>(v18301)
  t510 = extract<31:24>(v18301)
  t511 = extract<23:16>(v18301)
  t512 = extract<15:8>(v18301)
  t513 = extract<63:56>(v18350)
  t514 = extract<55:48>(v18350)
  t515 = extract<47:40>(v18350)
  t516 = extract<39:32>(v18350)
  t517 = extract<31:24>(v18350)
  t518 = extract<23:16>(v18350)
  t519 = extract<15:8>(v18350)
  t520 = extract<63:56>(v18706)
  t521 = extract<55:48>(v18706)
  t522 = extract<47:40>(v18706)
  t523 = extract<39:32>(v18706)
  t524 = extract<31:24>(v18706)
  t525 = extract<23:16>(v18706)
  t526 = extract<15:8>(v18706)
  t527 = extract<63:56>(v18747)
  t528 = extract<55:48>(v18747)
  t529 = extract<47:40>(v18747)
  t530 = extract<39:32>(v18747)
  t531 = extract<31:24>(v18747)
  t532 = extract<23:16>(v18747)
  t533 = extract<15:8>(v18747)
  t534 = extract<63:56>(v18773)
  t535 = extract<55:48>(v18773)
  t536 = extract<47:40>(v18773)
  t537 = extract<39:32>(v18773)
  t538 = extract<31:24>(v18773)
  t539 = extract<23:16>(v18773)
  t540 = extract<15:8>(v18773)
  t541 = extract<63:56>(v18801)
  t542 = extract<55:48>(v18801)
  t543 = extract<47:40>(v18801)
  t544 = extract<39:32>(v18801)
  t545 = extract<31:24>(v18801)
  t546 = extract<23:16>(v18801)
  t547 = extract<15:8>(v18801)
  t548 = extract<63:56>(v18941)
  t549 = extract<55:48>(v18941)
  t550 = extract<47:40>(v18941)
  t551 = extract<39:32>(v18941)
  t552 = extract<31:24>(v18941)
  t553 = extract<23:16>(v18941)
  t554 = extract<15:8>(v18941)
  t555 = extract<63:56>(v18993)
  t556 = extract<55:48>(v18993)
  t557 = extract<47:40>(v18993)
  t558 = extract<39:32>(v18993)
  t559 = extract<31:24>(v18993)
  t560 = extract<23:16>(v18993)
  t561 = extract<15:8>(v18993)
  t562 = extract<63:56>(v19012)
  t563 = extract<55:48>(v19012)
  t564 = extract<47:40>(v19012)
  t565 = extract<39:32>(v19012)
  t566 = extract<31:24>(v19012)
  t567 = extract<23:16>(v19012)
  t568 = extract<15:8>(v19012)
  t569 = extract<63:56>(v20294)
  t570 = extract<55:48>(v20294)
  t571 = extract<47:40>(v20294)
  t572 = extract<39:32>(v20294)
  t573 = extract<31:24>(v20294)
  t574 = extract<23:16>(v20294)
  t575 = extract<15:8>(v20294)
  t576 = extract<63:56>(v21108)
  t577 = extract<55:48>(v21108)
  t578 = extract<47:40>(v21108)
  t579 = extract<39:32>(v21108)
  t580 = extract<31:24>(v21108)
  t581 = extract<23:16>(v21108)
  t582 = extract<15:8>(v21108)
  t583 = extract<63:56>(v21303)
  t584 = extract<55:48>(v21303)
  t585 = extract<47:40>(v21303)
  t586 = extract<39:32>(v21303)
  t587 = extract<31:24>(v21303)
  t588 = extract<23:16>(v21303)
  t589 = extract<15:8>(v21303)
  t590 = extract<31:0>(v21650)
  t591 = (v21652 & 0x1ffffff)
  t592 = (v21667 | 0x1ffff)
  t593 = (0x1ffff + extract<31:0>(v21650))
  t594 = (v21678 & 0x1ffffff)
  t595 = -(v21670)
  t596 = extract<31:0>((v21650 + v21696))
  t597 = (v21704 + 0x1ffff)
  t598 = (v21707 & 0x1ffffff)
  t599 = extract<63:56>(v21648)
  t600 = extract<55:48>(v21648)
  t601 = extract<47:40>(v21648)
  t602 = extract<39:32>(v21648)
  t603 = extract<31:24>(v21648)
  t604 = extract<23:16>(v21648)
  t605 = extract<15:8>(v21648)
  t606 = (v21657 - v21687)
  t607 = (v21716 - v21687)
  t608 = extract<31:0>(v21808)
  t609 = (v21844 - extract<31:0>(v21825))
  t610 = (extract<31:0>(v21650) >> 0x19)
  t611 = (extract<31:0>(v21808) + v21872)
  t612 = (v21847 - v21880)
  t613 = extract<31:0>(v21825)
  t614 = (v21913 + v21872)
  t615 = (extract<31:0>(v21925) & extract<31:0>(v21825))
  t616 = (v21927 | extract<31:0>(v21904))
  t617 = (v21880 - v21872)
  t618 = extract<63:56>(v20938)
  t619 = extract<55:48>(v20938)
  t620 = extract<47:40>(v20938)
  t621 = extract<39:32>(v20938)
  t622 = extract<31:24>(v20938)
  t623 = extract<23:16>(v20938)
  t624 = extract<15:8>(v20938)
  t625 = extract<63:56>(v21977)
  t626 = extract<55:48>(v21977)
  t627 = extract<47:40>(v21977)
  t628 = extract<39:32>(v21977)
  t629 = extract<31:24>(v21977)
  t630 = extract<23:16>(v21977)
  t631 = extract<15:8>(v21977)
  t632 = extract<63:56>(v22003)
  t633 = extract<55:48>(v22003)
  t634 = extract<47:40>(v22003)
  t635 = extract<39:32>(v22003)
  t636 = extract<31:24>(v22003)
  t637 = extract<23:16>(v22003)
  t638 = extract<15:8>(v22003)
  t639 = -(extract<31:0>(v22040))
  t640 = extract<63:56>(v22160)
  t641 = extract<55:48>(v22160)
  t642 = extract<47:40>(v22160)
  t643 = extract<39:32>(v22160)
  t644 = extract<31:24>(v22160)
  t645 = extract<23:16>(v22160)
  t646 = extract<15:8>(v22160)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f47f1b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405629f1: mov rbp, rsp
    rbp = v2770;

    // 0x1405629fb: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140562a03: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140562a12: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140562a32: mov rax, rcx
    rax = v2811;

    // 0x140562a38: mov rdx, rax
    rdx = v2819;

    // 0x140562a42: lea rax, [rcx + rdi]
    rax = v2792;

    // 0x140562a46: and rax, rsi
    rax = t1;

    // 0x140562a49: shr rdi, 0x27
    rdi = t2;

    // 0x140562a4d: mov rsi, rcx
    rsi = v2811;

    // 0x140562a50: mov r9, rcx
    r9 = v2811;

    // 0x140562a61: adc edi, esi
    rdi = t3;

    // 0x140562a63: shl rdi, 0x27
    rdi = t4;

    // 0x140562a67: or rdi, rax
    rdi = t5;

    // 0x140562a80: mov r10, rcx
    r10 = v2936;

    // 0x140562a91: mov rsi, r9
    rsi = v2857;

    // 0x140562a94: xor rsi, rdx
    rsi = v2951;

    // 0x140562a9b: mov rcx, rsi
    rcx = v2962;

    // 0x140562aa2: mov rax, rsi
    rax = v2962;

    // 0x140562ab9: mov r8, r9
    r8 = v2857;

    // 0x140562abc: mov r11, r9
    r11 = v2857;

    // 0x140562abf: xor r8, rsi
    r8 = v2998;

    // 0x140562ac6: mov rcx, r8
    rcx = v3011;

    // 0x140562acd: mov r9, r8
    r9 = v3011;

    // 0x140562aef: mov rsi, r11
    rsi = v3002;

    // 0x140562af6: xor rsi, rdx
    rsi = v3062;

    // 0x140562afd: mov rcx, rsi
    rcx = v3084;

    // 0x140562b04: mov r8, rsi
    r8 = v3084;

    // 0x140562b43: mov rsi, r11
    rsi = v3002;

    // 0x140562b46: xor rsi, rax
    rsi = v3167;

    // 0x140562b4d: mov rcx, rsi
    rcx = v3178;

    // 0x140562b54: mov r8, rsi
    r8 = v3178;

    // 0x140562b6c: sub rcx, rdi
    rcx = t6;

    // 0x140562b6f: imul rcx, r10
    rcx = v3220;

    // 0x140562ba4: mov rax, rsi
    rax = v3268;

    // 0x140562bab: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140562bc7: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140562bd9: mov r15, rsi
    r15 = v3326;

    // 0x140562bf9: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140562c04: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140562c10: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140562c1c: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140562c3a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140562c5b: mov r11, rcx
    r11 = v3457;

    // 0x140562c5e: mov r13, rcx
    r13 = v3457;

    // 0x140562c61: xor r11, rdi
    r11 = v3461;

    // 0x140562c68: mov rcx, r11
    rcx = v3474;

    // 0x140562c6f: mov rdx, r11
    rdx = v3474;

    // 0x140562c83: mov rax, r13
    rax = v3465;

    // 0x140562c86: xor rax, rbx
    rax = v3503;

    // 0x140562c8d: mov rcx, rax
    rcx = v3514;

    // 0x140562c94: mov r14, rax
    r14 = v3514;

    // 0x140562cca: mov r11, r13
    r11 = v3465;

    // 0x140562ccd: xor r11, rdx
    r11 = v3581;

    // 0x140562cd4: mov rcx, r11
    rcx = v3603;

    // 0x140562cdb: mov rbx, r11
    rbx = v3603;

    // 0x140562d02: or rcx, rdi
    rcx = v3574;

    // 0x140562d12: mov r11, r13
    r11 = v3465;

    // 0x140562d15: xor r11, rdi
    r11 = v3686;

    // 0x140562d1c: mov rcx, r11
    rcx = v3697;

    // 0x140562d23: mov rbx, r11
    rbx = v3697;

    // 0x140562d63: mov rax, rdi
    rax = v3789;

    // 0x140562d76: mov rdx, rax
    rdx = v3809;

    // 0x140562d94: or r8, rcx
    r8 = v3459;

    // 0x140562d97: mov rcx, r8
    rcx = v3859;

    // 0x140562d9a: imul rcx, r15
    rcx = v3346;

    // 0x140562da1: imul rdx, qword ptr [rbp - 0x18]
    rdx = v3872;

    // 0x140562db7: mov r10, rax
    r10 = v3892;

    // 0x140562dba: xor r10, r9
    r10 = v3894;

    // 0x140562dc1: mov rcx, r10
    rcx = v3905;

    // 0x140562dc8: mov rdx, r10
    rdx = v3905;

    // 0x140562ddf: mov r11, rax
    r11 = v3892;

    // 0x140562de2: mov rbx, rax
    rbx = v3892;

    // 0x140562de5: xor r11, r10
    r11 = v3941;

    // 0x140562dec: mov rcx, r11
    rcx = v3954;

    // 0x140562df3: mov rax, r11
    rax = v3954;

    // 0x140562e15: mov r10, rbx
    r10 = v3945;

    // 0x140562e18: mov r14, rbx
    r14 = v3945;

    // 0x140562e22: xor r10, r9
    r10 = v4005;

    // 0x140562e29: mov rcx, r10
    rcx = v4029;

    // 0x140562e30: mov r11, r10
    r11 = v4029;

    // 0x140562e6c: mov r15, qword ptr [rbp - 0x20]
    r15 = v2807;

    // 0x140562e73: mov r11, rsi
    r11 = v3326;

    // 0x140562e86: mov r13, r11
    r13 = v4128;

    // 0x140562e92: or r10, rcx
    r10 = v4060;

    // 0x140562ea2: mov r11, r14
    r11 = v4009;

    // 0x140562ea5: xor r11, r10
    r11 = v4165;

    // 0x140562eac: mov rcx, r11
    rcx = v4176;

    // 0x140562eb3: mov r14, r11
    r14 = v4176;

    // 0x140562ee8: mov rax, rdi
    rax = v3789;

    // 0x140562f0d: mov rcx, r10
    rcx = v4255;

    // 0x140562f10: imul rcx, r13
    rcx = v4136;

    // 0x140562f14: mov rdx, rax
    rdx = v4272;

    // 0x140562f1a: mov rax, qword ptr [rbp - 0x18]
    rax = v2936;

    // 0x140562f1e: imul rdx, rax
    rdx = v4328;

    // 0x140562f53: add rcx, rdx
    rcx = v4390;

    // 0x140562f7b: mov r9, rdx
    r9 = v4350;

    // 0x140562f7e: mov r11, rdx
    r11 = v4350;

    // 0x140562f81: xor r9, r8
    r9 = v4435;

    // 0x140562f88: mov rcx, r9
    rcx = v4448;

    // 0x140562f8f: mov rdx, r9
    rdx = v4448;

    // 0x140562faa: mov rbx, r11
    rbx = v4439;

    // 0x140562fad: xor rbx, r9
    rbx = v4488;

    // 0x140562fb4: mov rcx, rbx
    rcx = v4499;

    // 0x140562fbb: mov r8, rbx
    r8 = v4499;

    // 0x140562fd9: mov rbx, r11
    rbx = v4439;

    // 0x140562fe3: xor rbx, r9
    rbx = v4546;

    // 0x140562fea: mov rcx, rbx
    rcx = v4568;

    // 0x140562ff1: mov r15, rbx
    r15 = v4568;

    // 0x14056302c: mov rbx, r11
    rbx = v4439;

    // 0x14056302f: xor rbx, r9
    rbx = v4640;

    // 0x140563036: mov rcx, rbx
    rcx = v4651;

    // 0x14056303d: mov r15, rbx
    r15 = v4651;

    // 0x140563073: or rcx, r10
    rcx = v4255;

    // 0x140563084: imul rsi, rcx
    rsi = v4382;

    // 0x14056308e: imul r14, rax
    r14 = v4776;

    // 0x1405630bf: mov r8, rdx
    r8 = v4838;

    // 0x140563136: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4838;

    // 0x1405631c1: add rcx, rax
    rcx = v5243;

    // 0x140563204: mov r8, rcx
    r8 = v5262;

    // 0x14056336a: mov r8, rcx
    r8 = v5978;

    // 0x140563474: mov rbx, rdi
    rbx = v6476;

    // 0x140563491: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3945;

    // 0x140563498: mov rcx, r10
    rcx = v6540;

    // 0x1405634a8: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4439;

    // 0x1405634cf: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3002;

    // 0x1405634d3: mov r8, rsi
    r8 = v6596;

    // 0x1405634d6: xor r8, rdi
    r8 = v6594;

    // 0x1405634dd: mov rcx, r8
    rcx = v6607;

    // 0x1405634e4: mov rdx, r8
    rdx = v6607;

    // 0x1405634ee: or r10, rax
    r10 = v6557;

    // 0x140563502: mov rdi, rsi
    rdi = v6596;

    // 0x140563505: xor rdi, rax
    rdi = v6654;

    // 0x14056350c: mov rcx, rdi
    rcx = v6665;

    // 0x140563513: mov r8, rdi
    r8 = v6665;

    // 0x140563542: sub r13, r10
    r13 = v6732;

    // 0x140563545: mov r15, qword ptr [rbp - 0x90]
    r15 = v4738;

    // 0x14056354c: imul r13, r15
    r13 = v6734;

    // 0x140563557: sub rsi, r10
    rsi = v6748;

    // 0x14056355d: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6758;

    // 0x14056358f: mov r9, rbx
    r9 = v6533;

    // 0x14056359c: mov r14, qword ptr [rbp - 0x10]
    r14 = v4796;

    // 0x1405635e6: lea rcx, [r10 + r13]
    rcx = v6744;

    // 0x140563669: mov r9, qword ptr [rbp - 0x98]
    r9 = v4128;

    // 0x140563670: imul r9, r15
    r9 = v7217;

    // 0x140563674: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4272;

    // 0x140563682: mov r8, qword ptr [rbp - 0x18]
    r8 = v2936;

    // 0x140563686: imul r10, r8
    r10 = v7225;

    // 0x1405636d1: imul r15, qword ptr [rbp - 0xa8]
    r15 = v3346;

    // 0x1405636d9: mov rax, qword ptr [rbp - 0xb0]
    rax = v3809;

    // 0x1405636e7: imul rax, r8
    rax = v7392;

    // 0x1405636f9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3002;

    // 0x1405636fd: xor rsi, rdx
    rsi = v7414;

    // 0x140563704: mov rcx, rsi
    rcx = v7425;

    // 0x14056370b: mov r8, rsi
    r8 = v7425;

    // 0x140563718: mov r10, r8
    r10 = v7454;

    // 0x140563725: mov r9, rax
    r9 = v7412;

    // 0x14056372f: mov rcx, r9
    rcx = v7474;

    // 0x140563736: mov rsi, r9
    rsi = v7474;

    // 0x140563748: mov r11, r10
    r11 = v7507;

    // 0x14056375c: mov r9, rax
    r9 = v7412;

    // 0x140563766: mov rcx, r9
    rcx = v7538;

    // 0x14056376d: mov rdx, r9
    rdx = v7538;

    // 0x14056378b: mov r10, rax
    r10 = v7412;

    // 0x140563795: mov rcx, r10
    rcx = v7596;

    // 0x14056379c: mov r8, r10
    r8 = v7596;

    // 0x1405637b3: mov rbx, rcx
    rbx = v7627;

    // 0x1405637d8: mov rcx, rax
    rcx = v7674;

    // 0x1405637df: mov r9, rax
    r9 = v7674;

    // 0x140563814: mov rsi, rax
    rsi = v7743;

    // 0x140563828: mov rax, r11
    rax = v7514;

    // 0x140563833: mov r10, qword ptr [rbp - 0x28]
    r10 = v3268;

    // 0x14056383f: sub rax, r8
    rax = v7765;

    // 0x140563868: mov rsi, rdi
    rsi = v7836;

    // 0x140563872: mov rcx, rsi
    rcx = v7851;

    // 0x140563879: mov r9, rsi
    r9 = v7851;

    // 0x140563890: mov r12, rdi
    r12 = v7836;

    // 0x14056389a: mov rcx, r12
    rcx = v7898;

    // 0x1405638a1: mov rsi, r12
    rsi = v7898;

    // 0x1405638e1: mov r11, rdi
    r11 = v7836;

    // 0x1405638eb: mov rcx, r11
    rcx = v7988;

    // 0x1405638f2: mov r14, r11
    r14 = v7988;

    // 0x14056392e: mov r11, rdi
    r11 = v7836;

    // 0x140563938: mov rcx, r11
    rcx = v8074;

    // 0x14056393f: mov r14, r11
    r14 = v8074;

    // 0x140563977: mov rcx, r10
    rcx = v7780;

    // 0x140563981: mov r9, qword ptr [rbp - 0x50]
    r9 = v4716;

    // 0x140563998: mov r13, rax
    r13 = v7797;

    // 0x14056399b: sub r13, r8
    r13 = v8214;

    // 0x1405639ba: mov rcx, rdi
    rcx = v8256;

    // 0x1405639c1: mov r10, rdi
    r10 = v8256;

    // 0x1405639cb: add r13, r8
    r13 = v8210;

    // 0x1405639d8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x1405639fc: mov r9, rcx
    r9 = v8349;

    // 0x140563a03: sub rax, r13
    rax = v7797;

    // 0x140563a1d: mov r15, qword ptr [rbp - 0x78]
    r15 = v3002;

    // 0x140563a21: mov r8, r15
    r8 = v8389;

    // 0x140563a24: xor r8, rdi
    r8 = v8387;

    // 0x140563a2b: mov rcx, r8
    rcx = v8400;

    // 0x140563a32: mov rsi, r8
    rsi = v8400;

    // 0x140563a50: mov rdi, r15
    rdi = v8389;

    // 0x140563a53: xor rdi, rax
    rdi = v8448;

    // 0x140563a5a: mov rcx, rdi
    rcx = v8459;

    // 0x140563a61: mov r11, rdi
    r11 = v8459;

    // 0x140563a8c: mov rdi, r15
    rdi = v8389;

    // 0x140563a8f: xor rdi, rax
    rdi = v8515;

    // 0x140563a96: mov rcx, rdi
    rcx = v8526;

    // 0x140563a9d: mov r11, rdi
    r11 = v8526;

    // 0x140563abe: mov rax, qword ptr [rbp - 0xe0]
    rax = v3379;

    // 0x140563ac5: mov r14, qword ptr [rbp - 0x48]
    r14 = v7782;

    // 0x140563ac9: lea r10, [r14 + rax]
    r10 = v8582;

    // 0x140563acd: add r10, r13
    r10 = v8586;

    // 0x140563ad4: add r10, rbx
    r10 = v8588;

    // 0x140563af0: mov r11, r15
    r11 = v8389;

    // 0x140563af3: xor r11, r8
    r11 = v8635;

    // 0x140563afa: mov rcx, r11
    rcx = v8646;

    // 0x140563b01: mov r12, r11
    r12 = v8646;

    // 0x140563b32: mov r11, r15
    r11 = v8389;

    // 0x140563b35: xor r11, r8
    r11 = v8712;

    // 0x140563b3c: mov rcx, r11
    rcx = v8723;

    // 0x140563b43: mov r9, r11
    r9 = v8723;

    // 0x140563b64: add r13, r14
    r13 = v8584;

    // 0x140563b6b: mov rax, r9
    rax = v8781;

    // 0x140563b6e: sub rax, r11
    rax = v8809;

    // 0x140563b7b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3945;

    // 0x140563b82: xor r8, rsi
    r8 = v8819;

    // 0x140563b89: mov rcx, r8
    rcx = v8830;

    // 0x140563b90: mov r12, r8
    r12 = v8830;

    // 0x140563baa: mov rax, qword ptr [rbp - 0x70]
    rax = v7514;

    // 0x140563bc6: add r11, r15
    r11 = v8914;

    // 0x140563bc9: sub rax, r11
    rax = v8895;

    // 0x140563be3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3465;

    // 0x140563be7: xor rdx, rax
    rdx = v8944;

    // 0x140563bee: mov rcx, rdx
    rcx = v8955;

    // 0x140563bf5: mov rsi, rdx
    rsi = v8955;

    // 0x140563c11: mov rax, qword ptr [rbp - 0x40]
    rax = v4237;

    // 0x140563c20: add r11, r14
    r11 = v9033;

    // 0x140563c23: mov rax, rsi
    rax = v8995;

    // 0x140563c26: sub rax, r11
    rax = v9045;

    // 0x140563c36: imul r9, qword ptr [rbp - 0x88]
    r9 = v9057;

    // 0x140563c3e: add r11, r9
    r11 = v9065;

    // 0x140563c4b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2794;

    // 0x140563c52: mov rax, rdi
    rax = v9079;

    // 0x140563c55: xor rax, rsi
    rax = v9077;

    // 0x140563c5c: mov rcx, rax
    rcx = v9090;

    // 0x140563c63: mov rdx, rax
    rdx = v9090;

    // 0x140563c8b: mov rsi, rdi
    rsi = v9079;

    // 0x140563c8e: mov rbx, rdi
    rbx = v9079;

    // 0x140563c91: xor rsi, rax
    rsi = v9140;

    // 0x140563c98: mov rcx, rsi
    rcx = v9153;

    // 0x140563c9f: mov r11, rsi
    r11 = v9153;

    // 0x140563cbd: mov rax, rbx
    rax = v9144;

    // 0x140563cc0: mov r12, rbx
    r12 = v9144;

    // 0x140563cc3: xor rax, rdi
    rax = v9200;

    // 0x140563cca: mov rcx, rax
    rcx = v9213;

    // 0x140563cd1: mov rsi, rax
    rsi = v9213;

    // 0x140563cff: add r10, r15
    r10 = v8600;

    // 0x140563d02: add r10, r14
    r10 = v9278;

    // 0x140563d08: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2807;

    // 0x140563d0c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2936;

    // 0x140563d16: imul r8, rsi
    r8 = v9121;

    // 0x140563d2d: mov rdi, r12
    rdi = v9204;

    // 0x140563d30: xor rdi, rsi
    rdi = v9345;

    // 0x140563d37: mov rcx, rdi
    rcx = v9356;

    // 0x140563d3e: mov r11, rdi
    r11 = v9356;

    // 0x140563d4f: mov rcx, rbx
    rcx = v9304;

    // 0x140563d77: mov rdi, r12
    rdi = v9204;

    // 0x140563d7a: xor rdi, rax
    rdi = v9433;

    // 0x140563d81: mov rcx, rdi
    rcx = v9444;

    // 0x140563d88: mov r12, rdi
    r12 = v9444;

    // 0x140563da2: mov rax, r12
    rax = v9502;

    // 0x140563da5: sub rax, r13
    rax = v9509;

    // 0x140563da8: sub rax, qword ptr [rbp - 0xf0]
    rax = v9511;

    // 0x140563daf: sub rax, r15
    rax = v9519;

    // 0x140563db2: sub rax, r14
    rax = v9527;

    // 0x140563dcc: add rcx, r10
    rcx = v9328;

    // 0x140563dd3: mov rax, qword ptr [rbp - 0xf8]
    rax = v7743;

    // 0x140563df7: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x140563e05: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3392;

    // 0x140563e0c: mov r8, rcx
    r8 = v9630;

    // 0x140563e0f: and r8, rsi
    r8 = t7;

    // 0x140563e12: or rdx, r8
    rdx = t8;

    // 0x140563e1d: or r9, r8
    r9 = t9;

    // 0x140563e2a: mov rbx, rdx
    rbx = v9641;

    // 0x140563e2d: imul rbx, r10
    rbx = t10;

    // 0x140563e31: sub rbx, rcx
    rbx = t11;

    // 0x140563e34: mov r14, qword ptr [rbp - 0x28]
    r14 = v3268;

    // 0x140563e46: imul rdx, rax
    rdx = t12;

    // 0x140563e4a: lea r8, [rbx + rcx]
    r8 = v9630;

    // 0x140563e4e: sub rdx, r8
    rdx = t13;

    // 0x140563e51: mov r15, qword ptr [rbp - 0x38]
    r15 = v8192;

    // 0x140563e59: add r8, rdx
    r8 = v9700;

    // 0x140563e5c: add rdx, rbx
    rdx = v9690;

    // 0x140563e5f: imul r10, r9
    r10 = t14;

    // 0x140563e66: mov rbx, rdx
    rbx = v9736;

    // 0x140563e69: sub rbx, rcx
    rbx = t15;

    // 0x140563e6c: add r10, rbx
    r10 = t16;

    // 0x140563e6f: imul r9, rax
    r9 = t17;

    // 0x140563e73: add r9, rbx
    r9 = t18;

    // 0x140563e76: mov r11, qword ptr [rbp - 0x50]
    r11 = v8171;

    // 0x140563e7e: add r8, r10
    r8 = v9716;

    // 0x140563e81: sub r9, r10
    r9 = v9766;

    // 0x140563e84: sub rdx, r10
    rdx = v9736;

    // 0x140563e87: mov r13, qword ptr [rbp - 0x30]
    r13 = v8349;

    // 0x140563e8f: add r8, r9
    r8 = v9780;

    // 0x140563e92: sub rdx, r9
    rdx = v9796;

    // 0x140563e98: imul rax, rcx
    rax = t19;

    // 0x140563e9c: mov r9, rdx
    r9 = v9818;

    // 0x140563ea4: add r8, r9
    r8 = v9810;

    // 0x140563ea7: add rax, rdx
    rax = v9833;

    // 0x140563eaa: sub rax, r9
    rax = v9851;

    // 0x140563ead: sub rdx, r9
    rdx = v9818;

    // 0x140563eb5: add r8, rax
    r8 = v9843;

    // 0x140563eb8: sub rdx, rax
    rdx = v9867;

    // 0x140563ebb: mov rax, qword ptr [rbp - 0x58]
    rax = v9473;

    // 0x140563ebf: or rax, qword ptr [rbp - 0x60]
    rax = v9306;

    // 0x140563ec7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3758;

    // 0x140563ece: or rcx, rax
    rcx = v9915;

    // 0x140563ed9: add rdx, r8
    rdx = v9879;

    // 0x140563edc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x140563ee0: mov rax, qword ptr [rbp - 0x68]
    rax = v9573;

    // 0x140563eeb: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3405;

    // 0x140563ef2: sub rdi, rbx
    rdi = t20;

    // 0x140563eff: add rdx, rdi
    rdx = t21;

    // 0x140563f16: mov rax, qword ptr [rbp - 0xb8]
    rax = v3945;

    // 0x140563f24: or r8, rsi
    r8 = v10013;

    // 0x140563f27: mov rdi, r14
    rdi = v9688;

    // 0x140563f3c: lea r9, [rdi + rbx]
    r9 = v9973;

    // 0x140563f40: mov r14, rbx
    r14 = v9973;

    // 0x140563f43: sub r8, r9
    r8 = t22;

    // 0x140563f46: mov rsi, r8
    rsi = v10045;

    // 0x140563f4d: add rdi, rsi
    rdi = v10055;

    // 0x140563f50: sub rdx, rdi
    rdx = v9985;

    // 0x140563f53: mov r15, r11
    r15 = v9774;

    // 0x140563f5a: sub r8, rsi
    r8 = v10045;

    // 0x140563f5d: sub r8, rdx
    r8 = v10081;

    // 0x140563f67: mov r10, rdi
    r10 = v10101;

    // 0x140563f6a: sub rdi, r14
    rdi = t23;

    // 0x140563f6d: add rdi, rax
    rdi = v10111;

    // 0x140563f70: add rsi, r9
    rsi = v10041;

    // 0x140563f73: sub r10, rdx
    r10 = v10109;

    // 0x140563f76: sub rdi, rdx
    rdi = v10119;

    // 0x140563f79: add rsi, rdx
    rsi = v10127;

    // 0x140563f7c: mov rcx, r13
    rcx = v9804;

    // 0x140563f83: sub r10, r8
    r10 = v10135;

    // 0x140563f86: sub rdi, r8
    rdi = v10143;

    // 0x140563f89: add rsi, r8
    rsi = v10151;

    // 0x140563f8c: mov rdx, r10
    rdx = v10165;

    // 0x140563f8f: mov r11, qword ptr [rbp - 0x10]
    r11 = v8752;

    // 0x140563f97: sub rdi, rdx
    rdi = v10173;

    // 0x140563f9a: sub r10, rdx
    r10 = v10165;

    // 0x140563f9d: add rsi, rdx
    rsi = v10181;

    // 0x140563fa0: mov r14, qword ptr [rbp - 0x40]
    r14 = v9015;

    // 0x140563fa8: sub r10, rdi
    r10 = v10205;

    // 0x140563fab: add rsi, rdi
    rsi = v10213;

    // 0x140563fae: mov r13, qword ptr [rbp - 0x18]
    r13 = v9917;

    // 0x140563fb6: add rsi, r10
    rsi = v10235;

    // 0x140563fb9: mov rax, qword ptr [rbp - 0x118]
    rax = v6851;

    // 0x140563ff1: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3418;

    // 0x140563ff8: sub r9, rbx
    r9 = t24;

    // 0x140564000: sub r10, rbx
    r10 = t25;

    // 0x140564003: sub r10, r9
    r10 = v10305;

    // 0x14056400b: add r10, r9
    r10 = v10301;

    // 0x14056400e: imul rdx, rbx
    rdx = t26;

    // 0x140564012: sub rdx, r10
    rdx = v10333;

    // 0x140564019: lea r8, [r10 + rbx]
    r8 = v10291;

    // 0x14056401d: add r8, rdx
    r8 = v10349;

    // 0x140564020: add rdx, r10
    rdx = v10325;

    // 0x140564023: imul rdi, rbx
    rdi = t27;

    // 0x140564031: imul r9, rbx
    r9 = t28;

    // 0x140564035: sub rdi, rdx
    rdi = v10367;

    // 0x140564038: mov r10, rdi
    r10 = v10377;

    // 0x140564042: sub rdx, r10
    rdx = v10391;

    // 0x140564045: add r9, rdx
    r9 = v10373;

    // 0x140564048: mov rax, r11
    rax = v10191;

    // 0x14056404f: add r10, r9
    r10 = v10417;

    // 0x140564052: add r8, r10
    r8 = v10351;

    // 0x140564055: sub rdi, r10
    rdi = v10377;

    // 0x140564058: sub rdx, r9
    rdx = v10399;

    // 0x14056405f: mov rcx, r14
    rcx = v10221;

    // 0x140564062: add r8, rdi
    r8 = v10429;

    // 0x140564065: sub rdx, rdi
    rdx = v10445;

    // 0x14056406c: add rdx, r8
    rdx = v10459;

    // 0x14056406f: mov r15, qword ptr [rbp - 0x78]
    r15 = v3002;

    // 0x14056408b: mov r9, qword ptr [rbp - 0x150]
    r9 = v2859;

    // 0x140564096: mov r13, qword ptr [rbp - 0x80]
    r13 = v2673;

    // 0x1405640a2: or r9, rdi
    r9 = v10493;

    // 0x1405640af: imul r8, r9
    r8 = v10545;

    // 0x1405640bd: imul rsi, r9
    rsi = v10551;

    // 0x1405640cb: mov r10, qword ptr [rbp - 0x120]
    r10 = v6714;

    // 0x140564101: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3268;

    // 0x140564109: add r8, rbx
    r8 = v10547;

    // 0x14056410c: sub rsi, rbx
    rsi = v10553;

    // 0x140564112: mov r11, qword ptr [rbp - 0x38]
    r11 = v8192;

    // 0x140564116: mov rdi, r11
    rdi = v10629;

    // 0x14056411d: add rbx, rdi
    rbx = v10633;

    // 0x140564120: sub r9, rbx
    r9 = v10575;

    // 0x140564128: sub r10, rdi
    r10 = v10621;

    // 0x14056412b: sub r10, r9
    r10 = v10657;

    // 0x14056412e: add r15, rsi
    r15 = v10613;

    // 0x140564131: add rsi, qword ptr [rbp - 0xd8]
    rsi = v10613;

    // 0x140564138: mov r14, r10
    r14 = v10665;

    // 0x140564140: sub r15, r9
    r15 = v10673;

    // 0x140564143: sub r15, rdi
    r15 = v10695;

    // 0x140564146: sub r15, r14
    r15 = v10703;

    // 0x140564149: mov rbx, r15
    rbx = v10711;

    // 0x140564150: sub r10, r14
    r10 = v10665;

    // 0x140564153: sub r10, rbx
    r10 = v10725;

    // 0x14056415a: sub rsi, r9
    rsi = v10681;

    // 0x14056415d: sub rsi, rdi
    rsi = v10745;

    // 0x140564160: sub rsi, r14
    rsi = v10753;

    // 0x140564163: sub rsi, rbx
    rsi = v10761;

    // 0x140564166: add rbx, r10
    rbx = v10741;

    // 0x140564169: sub rsi, r10
    rsi = v10769;

    // 0x14056416c: add rdi, r8
    rdi = v10605;

    // 0x14056416f: add rdi, r9
    rdi = v10793;

    // 0x140564172: add rdi, r14
    rdi = v10801;

    // 0x140564175: mov r8, r15
    r8 = v10711;

    // 0x140564178: sub r8, rbx
    r8 = v10817;

    // 0x14056417b: add rdi, rbx
    rdi = v10809;

    // 0x14056417e: imul r8, qword ptr [rbp - 0x88]
    r8 = v10819;

    // 0x140564191: add rdi, rsi
    rdi = v10855;

    // 0x140564194: mov r9, qword ptr [rbp - 0x130]
    r9 = v4817;

    // 0x14056419b: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4838;

    // 0x1405641a2: add r9, r10
    r9 = v10869;

    // 0x1405641a5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4847;

    // 0x1405641ac: add rsi, rsi
    rsi = v10879;

    // 0x1405641af: mov r8, r9
    r8 = v10871;

    // 0x1405641b2: sub r8, rsi
    r8 = v10889;

    // 0x1405641e3: or r8, rsi
    r8 = v10963;

    // 0x14056420a: mov r8, qword ptr [rbp - 0x160]
    r8 = v3431;

    // 0x140564211: sub rdi, r8
    rdi = v10981;

    // 0x140564214: mov r10, qword ptr [rbp - 0x28]
    r10 = v3268;

    // 0x14056421c: sub r9, r8
    r9 = v10989;

    // 0x14056421f: sub r9, rdi
    r9 = v11009;

    // 0x140564222: mov r15, r11
    r15 = v10629;

    // 0x140564229: add r9, rdi
    r9 = v11005;

    // 0x140564230: sub rdx, r9
    rdx = v11039;

    // 0x140564233: mov r14, qword ptr [rbp - 0x50]
    r14 = v8171;

    // 0x14056423f: add rdi, rdx
    rdi = v11053;

    // 0x140564242: add rdx, r9
    rdx = v11031;

    // 0x140564249: mov r9, r8
    r9 = v10993;

    // 0x14056425a: sub rsi, rdx
    rsi = v11075;

    // 0x14056425d: mov r9, rsi
    r9 = v11087;

    // 0x140564260: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8349;

    // 0x14056426b: sub rdx, r9
    rdx = v11103;

    // 0x14056426e: add r8, rdx
    r8 = v11111;

    // 0x140564276: add r9, r8
    r9 = v11127;

    // 0x140564279: add rdi, r9
    rdi = v11131;

    // 0x14056427c: sub rsi, r9
    rsi = v11087;

    // 0x14056427f: sub rdx, r8
    rdx = v11111;

    // 0x140564287: add rdi, rsi
    rdi = v11163;

    // 0x14056428a: sub rdx, rsi
    rdx = v11155;

    // 0x140564292: add rdx, rdi
    rdx = v11167;

    // 0x1405642a6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7361;

    // 0x1405642ad: mov r8, rbx
    r8 = v11208;

    // 0x1405642b4: mov r9, qword ptr [rbp - 0x168]
    r9 = v3444;

    // 0x1405642bb: sub r8, r9
    r8 = t29;

    // 0x1405642c2: mov r13, r10
    r13 = v11003;

    // 0x1405642d3: lea rdx, [r8 + r9]
    rdx = v11216;

    // 0x1405642d7: sub rbx, rdx
    rbx = t30;

    // 0x1405642de: add rdx, rbx
    rdx = v11238;

    // 0x1405642e1: add rbx, r8
    rbx = v11226;

    // 0x1405642e4: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4439;

    // 0x1405642f2: mov r8, rbx
    r8 = v11274;

    // 0x1405642f5: sub r8, r9
    r8 = t31;

    // 0x1405642f8: add rdi, r8
    rdi = v11284;

    // 0x1405642ff: add r10, r8
    r10 = v11284;

    // 0x140564306: add rdx, rdi
    rdx = v11252;

    // 0x140564309: sub r10, rdi
    r10 = v11304;

    // 0x14056430c: sub rbx, rdi
    rbx = v11274;

    // 0x140564313: add rdx, r10
    rdx = v11316;

    // 0x140564316: sub rbx, r10
    rbx = v11332;

    // 0x14056431c: imul rsi, r9
    rsi = t32;

    // 0x140564320: mov rdi, rbx
    rdi = v11352;

    // 0x140564323: mov r9, qword ptr [rbp - 0x10]
    r9 = v8752;

    // 0x14056432b: add rdx, rdi
    rdx = v11344;

    // 0x14056432e: add rsi, rbx
    rsi = v11367;

    // 0x140564331: sub rsi, rdi
    rsi = v11387;

    // 0x140564334: sub rbx, rdi
    rbx = v11352;

    // 0x140564337: mov r11, qword ptr [rbp - 0x40]
    r11 = v9015;

    // 0x14056433f: add rdx, rsi
    rdx = v11379;

    // 0x140564342: sub rbx, rsi
    rbx = v11403;

    // 0x14056434a: add rbx, rdx
    rbx = v11417;

    // 0x14056434d: mov rax, qword ptr [rbp - 0x80]
    rax = v2673;

    // 0x140564362: mov r8, qword ptr [rbp - 0x70]
    r8 = v7514;

    // 0x14056436e: sub r8, rax
    r8 = v11460;

    // 0x140564382: mov rdx, r8
    rdx = v11468;

    // 0x140564385: sub rdx, rdi
    rdx = v11490;

    // 0x14056438f: mov r13, r14
    r13 = v11051;

    // 0x140564392: add rdx, rdi
    rdx = v11486;

    // 0x1405643a6: sub r8, rdx
    r8 = v11468;

    // 0x1405643b8: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8781;

    // 0x1405643bf: sub r8, r14
    r8 = v11556;

    // 0x1405643d3: add r14, rdi
    r14 = v11576;

    // 0x1405643d6: mov r9, qword ptr [rbp - 0x48]
    r9 = v8895;

    // 0x1405643da: sub r9, r14
    r9 = v11588;

    // 0x1405643ee: mov rcx, r11
    rcx = v11411;

    // 0x1405643f1: add r14, r8
    r14 = v11608;

    // 0x1405643f4: mov r11, qword ptr [rbp - 0x110]
    r11 = v8995;

    // 0x1405643fb: sub r11, r14
    r11 = v11622;

    // 0x14056440b: mov r15, qword ptr [rbp - 0x88]
    r15 = v3758;

    // 0x140564412: imul r9, r15
    r9 = v11634;

    // 0x140564416: add r14, r9
    r14 = v11644;

    // 0x140564426: imul rbx, qword ptr [rbp - 0x60]
    rbx = v11658;

    // 0x14056442b: sub r12, r10
    r12 = v9502;

    // 0x14056442e: sub r12, rsi
    r12 = v11670;

    // 0x140564431: sub r12, rdi
    r12 = v11678;

    // 0x140564434: sub r12, r8
    r12 = v11686;

    // 0x14056444f: add rax, qword ptr [rbp - 0xe0]
    rax = v3379;

    // 0x140564456: add rax, rdx
    rax = v11732;

    // 0x140564459: add rax, rsi
    rax = v11740;

    // 0x14056445c: add rax, rdi
    rax = v11748;

    // 0x14056445f: add rax, r8
    rax = v11756;

    // 0x140564475: add rdx, r10
    rdx = v11790;

    // 0x140564478: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x14056449d: lea rax, [rsi + rdx]
    rax = v11825;

    // 0x1405644a6: sub rsi, rax
    rsi = v11821;

    // 0x1405644b3: add r11, rsi
    r11 = v11841;

    // 0x1405644ba: sub rsi, r11
    rsi = v11833;

    // 0x1405644bd: lea rdi, [rsi + rdx]
    rdi = v11825;

    // 0x1405644c6: sub rsi, rdi
    rsi = v11855;

    // 0x1405644d3: add r8, rsi
    r8 = v11877;

    // 0x1405644db: sub rsi, r8
    rsi = v11869;

    // 0x1405644de: add rdx, rsi
    rdx = v11825;

    // 0x1405644e5: sub rsi, rdx
    rsi = v11891;

    // 0x1405644f2: add r9, rsi
    r9 = v11919;

    // 0x1405644f5: imul r9, r15
    r9 = v11921;

    // 0x140564509: imul r10, qword ptr [rbp - 0x20]
    r10 = v11943;

    // 0x14056450e: add rax, qword ptr [rbp - 0x170]
    rax = v3294;

    // 0x140564515: add rax, r11
    rax = v11955;

    // 0x140564518: add rax, rdi
    rax = v11963;

    // 0x14056451b: add rax, r8
    rax = v11971;

    // 0x14056451e: add rax, rdx
    rax = v11979;

    // 0x14056453f: pop rbp
    rbp = v2057;

    // 0x1423b1a99: mov rbp, rsp
    rbp = v12042;

    // 0x1423b1aa3: mov rax, qword ptr [r12]
    rax = v9949;

    // 0x1423b1aae: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1423b1ab6: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1423b1ac5: mov r15, qword ptr [r12 + 0x198]
    r15 = v11798;

    // 0x1423b1afe: mov r11, rdi
    r11 = v12134;

    // 0x1423b1b35: mov rbx, rdi
    rbx = v12186;

    // 0x1423b1b46: mov rdi, rcx
    rdi = v12203;

    // 0x1423b1b4c: sub rdi, rsi
    rdi = v12213;

    // 0x1423b1b63: add rdx, rsi
    rdx = v12243;

    // 0x1423b1b66: add rdx, r8
    rdx = v12251;

    // 0x1423b1ba3: mov rsi, qword ptr [r12 + 8]
    rsi = v9939;

    // 0x1423b1bb0: add rdi, r8
    rdi = v12334;

    // 0x1423b1bb3: mov rsi, qword ptr [r12 + 0x30]
    rsi = v10249;

    // 0x1423b1bc8: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1423b1bd1: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1423b1bfb: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v10859;

    // 0x1423b1c0a: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1423b1c21: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1423b1c30: mov r8, qword ptr [r12 + 0x128]
    r8 = v11187;

    // 0x1423b1c3f: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1423b1c55: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1423b1c78: mov rdi, rcx
    rdi = v12203;

    // 0x1423b1c92: add rdx, r8
    rdx = v12550;

    // 0x1423b1cb1: mov rdi, rcx
    rdi = v12203;

    // 0x1423b1ccb: add rdx, r8
    rdx = v12603;

    // 0x1423b1cf0: mov rdi, rcx
    rdi = v12203;

    // 0x1423b1d0a: add rdx, r8
    rdx = v12667;

    // 0x1423b1d2f: mov rdi, rcx
    rdi = v12203;

    // 0x1423b1d49: add rdx, r8
    rdx = v12731;

    // 0x1423b1d6e: mov rdi, rcx
    rdi = v12203;

    // 0x1423b1d88: add rdx, r8
    rdx = v12795;

    // 0x1423b1da6: mov rdx, rcx
    rdx = v12203;

    // 0x1423b1dc0: add rsi, rdi
    rsi = v12848;

    // 0x1423b1dd4: mov rdx, rcx
    rdx = v12203;

    // 0x1423b1dee: add rsi, rdi
    rsi = v12908;

    // 0x1423b1e02: mov rdx, rcx
    rdx = v12203;

    // 0x1423b1e1c: add rsi, rdi
    rsi = v12968;

    // 0x1423b1e47: add rdi, rdx
    rdi = v13022;

    // 0x1423b1e5b: mov rdi, r10
    rdi = v12813;

    // 0x1423b1e5e: xor rdi, rax
    rdi = v13053;

    // 0x1423b1e65: mov rcx, rdi
    rcx = v13064;

    // 0x1423b1e6c: mov rdx, rdi
    rdx = v13064;

    // 0x1423b1e80: mov r9, r10
    r9 = v12813;

    // 0x1423b1e83: mov r14, r10
    r14 = v12813;

    // 0x1423b1e86: xor r9, r8
    r9 = v13093;

    // 0x1423b1e8d: mov rcx, r9
    rcx = v13106;

    // 0x1423b1e94: mov r10, r9
    r10 = v13106;

    // 0x1423b1ec6: mov r8, r14
    r8 = v13097;

    // 0x1423b1ec9: xor r8, rdi
    r8 = v13174;

    // 0x1423b1ed0: mov rcx, r8
    rcx = v13185;

    // 0x1423b1ed7: mov r9, r8
    r9 = v13185;

    // 0x1423b1f02: mov r9, r14
    r9 = v13097;

    // 0x1423b1f0c: xor r9, rdi
    r9 = v13241;

    // 0x1423b1f13: mov rcx, r9
    rcx = v13263;

    // 0x1423b1f1a: mov r10, r9
    r10 = v13263;

    // 0x1423b1f4e: mov r9, r14
    r9 = v13097;

    // 0x1423b1f51: xor r9, r8
    r9 = v13335;

    // 0x1423b1f58: mov rcx, r9
    rcx = v13346;

    // 0x1423b1f5f: mov r10, r9
    r10 = v13346;

    // 0x1423b1f91: mov r10, rbx
    r10 = v12450;

    // 0x1423b1f94: xor r10, r9
    r10 = v13412;

    // 0x1423b1f9b: mov rcx, r10
    rcx = v13423;

    // 0x1423b1fa2: mov rdx, r10
    rdx = v13423;

    // 0x1423b1fc4: mov r9, rbx
    r9 = v12450;

    // 0x1423b1fc7: xor r9, rdi
    r9 = v13474;

    // 0x1423b1fce: mov rcx, r9
    rcx = v13485;

    // 0x1423b1fd5: mov rax, r9
    rax = v13485;

    // 0x1423b1ff3: mov r9, rbx
    r9 = v12450;

    // 0x1423b1ff6: xor r9, rdi
    r9 = v13532;

    // 0x1423b1ffd: mov rcx, r9
    rcx = v13543;

    // 0x1423b2004: mov r10, r9
    r10 = v13543;

    // 0x1423b2043: mov rdi, r11
    rdi = v12136;

    // 0x1423b205d: sub r8, r14
    r8 = v13663;

    // 0x1423b207b: mov r10, rbx
    r10 = v12450;

    // 0x1423b207e: xor r10, r9
    r10 = v13694;

    // 0x1423b2085: mov rcx, r10
    rcx = v13705;

    // 0x1423b208c: mov r11, r10
    r11 = v13705;

    // 0x1423b20bc: mov rsi, rcx
    rsi = v13786;

    // 0x1423b20c9: xor rbx, r9
    rbx = v13790;

    // 0x1423b20d0: mov rcx, rbx
    rcx = v13799;

    // 0x1423b20d7: mov rdi, rbx
    rdi = v13799;

    // 0x1423b20f2: mov rax, qword ptr [rbp - 0x90]
    rax = v12064;

    // 0x1423b20f9: add rax, r14
    rax = v13857;

    // 0x1423b2103: add r14, r8
    r14 = v13681;

    // 0x1423b2106: mov rax, rdi
    rax = v13839;

    // 0x1423b2109: sub rax, r14
    rax = v13886;

    // 0x1423b211e: mov rdi, rsi
    rdi = v13908;

    // 0x1423b212f: mov rax, r13
    rax = v12502;

    // 0x1423b2132: xor rax, rsi
    rax = t33;

    // 0x1423b2135: imul rax, rsi
    rax = t34;

    // 0x1423b2139: mov rcx, rax
    rcx = v13939;

    // 0x1423b213c: shr rcx, 0x3c
    rcx = t35;

    // 0x1423b2140: mov rdx, rax
    rdx = v13939;

    // 0x1423b2143: shr rdx, 0x20
    rdx = t36;

    // 0x1423b2147: shr rdx, cl
    rdx = t37;

    // 0x1423b214a: xor rdx, rax
    rdx = t38;

    // 0x1423b2157: mov r10, r13
    r10 = v12502;

    // 0x1423b215a: xor r10, r9
    r10 = t39;

    // 0x1423b215d: imul r10, r9
    r10 = t40;

    // 0x1423b2161: mov rcx, r10
    rcx = v13986;

    // 0x1423b2164: shr rcx, 0x3c
    rcx = t41;

    // 0x1423b2168: mov rax, r10
    rax = v13986;

    // 0x1423b216b: shr rax, 0x20
    rax = t42;

    // 0x1423b216f: shr rax, cl
    rax = t43;

    // 0x1423b2172: imul rdx, rsi
    rdx = t44;

    // 0x1423b2176: xor rax, r10
    rax = t45;

    // 0x1423b2179: imul rax, r9
    rax = t46;

    // 0x1423b2192: mov rdi, qword ptr [rbp - 0x78]
    rdi = v12186;

    // 0x1423b2199: add r14, r11
    r14 = v14030;

    // 0x1423b21a6: sub rsi, r14
    rsi = v14075;

    // 0x1423b21b4: mov r12, rsi
    r12 = v14098;

    // 0x1423b21b7: xor rdx, rax
    rdx = t47;

    // 0x1423b21c9: sete sil
    rsi = t48;

    // 0x1423b21cd: mov r10, rsi
    r10 = v14128;

    // 0x1423b21e1: mov rsi, r13
    rsi = v12502;

    // 0x1423b21e4: xor rsi, rdx
    rsi = t49;

    // 0x1423b21e7: imul rsi, rdx
    rsi = t50;

    // 0x1423b21eb: mov rcx, rsi
    rcx = v14154;

    // 0x1423b21ee: shr rcx, 0x3c
    rcx = t51;

    // 0x1423b21f2: mov r9, rsi
    r9 = v14154;

    // 0x1423b21f5: shr r9, 0x20
    r9 = t52;

    // 0x1423b21f9: shr r9, cl
    r9 = t53;

    // 0x1423b21fc: xor r9, rsi
    r9 = t54;

    // 0x1423b21ff: imul r9, rdx
    r9 = t55;

    // 0x1423b2203: xor r9, rax
    r9 = t56;

    // 0x1423b2213: sete r11b
    r11 = t57;

    // 0x1423b2225: mov rsi, r13
    rsi = v12502;

    // 0x1423b222c: xor rsi, rdx
    rsi = t58;

    // 0x1423b222f: imul rsi, rdx
    rsi = t59;

    // 0x1423b2233: mov rcx, rsi
    rcx = v14239;

    // 0x1423b2236: shr rcx, 0x3c
    rcx = t60;

    // 0x1423b223a: mov r9, rsi
    r9 = v14239;

    // 0x1423b223d: shr r9, 0x20
    r9 = t61;

    // 0x1423b2241: shr r9, cl
    r9 = t62;

    // 0x1423b2244: xor r9, rsi
    r9 = t63;

    // 0x1423b2247: imul r9, rdx
    r9 = t64;

    // 0x1423b224b: mov edx, r10d
    rdx = t65;

    // 0x1423b224e: and dl, r11b
    rdx = t66;

    // 0x1423b2251: and dl, dil
    rdx = t67;

    // 0x1423b2254: xor r9, rax
    r9 = t68;

    // 0x1423b2266: sete sil
    rsi = t69;

    // 0x1423b226a: mov edi, esi
    rdi = t70;

    // 0x1423b2279: mov r9, r13
    r9 = v12502;

    // 0x1423b227c: xor r9, rsi
    r9 = t71;

    // 0x1423b227f: imul r9, rsi
    r9 = t72;

    // 0x1423b2283: mov rcx, r9
    rcx = v14343;

    // 0x1423b2286: shr rcx, 0x3c
    rcx = t73;

    // 0x1423b228a: mov r10, r9
    r10 = v14343;

    // 0x1423b228d: shr r10, 0x20
    r10 = t74;

    // 0x1423b2291: shr r10, cl
    r10 = t75;

    // 0x1423b2294: xor r10, r9
    r10 = t76;

    // 0x1423b2297: imul r10, rsi
    r10 = t77;

    // 0x1423b229b: xor r10, rax
    r10 = t78;

    // 0x1423b229e: sub r10, r14
    r10 = v14383;

    // 0x1423b22a1: sub r10, r12
    r10 = v14390;

    // 0x1423b22ae: add r13, r10
    r13 = t79;

    // 0x1423b22e0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12385;

    // 0x1423b22e4: mov rsi, rdi
    rsi = v14463;

    // 0x1423b22e7: xor rsi, rdx
    rsi = t80;

    // 0x1423b22ea: imul rsi, rdx
    rsi = t81;

    // 0x1423b22ee: mov rcx, rsi
    rcx = v14474;

    // 0x1423b22f1: shr rcx, 0x3c
    rcx = t82;

    // 0x1423b22f5: mov rax, rsi
    rax = v14474;

    // 0x1423b22f8: shr rax, 0x20
    rax = t83;

    // 0x1423b22fc: shr rax, cl
    rax = t84;

    // 0x1423b22ff: xor rax, rsi
    rax = t85;

    // 0x1423b2302: imul rax, rdx
    rax = t86;

    // 0x1423b2310: mov r10, rdi
    r10 = v14463;

    // 0x1423b2313: xor r10, rsi
    r10 = t87;

    // 0x1423b2316: imul r10, rsi
    r10 = t88;

    // 0x1423b231a: mov rcx, r10
    rcx = v14525;

    // 0x1423b231d: shr rcx, 0x3c
    rcx = t89;

    // 0x1423b2321: mov rdx, r10
    rdx = v14525;

    // 0x1423b2324: shr rdx, 0x20
    rdx = t90;

    // 0x1423b2328: shr rdx, cl
    rdx = t91;

    // 0x1423b232b: xor rdx, r10
    rdx = t92;

    // 0x1423b232e: imul rdx, rsi
    rdx = t93;

    // 0x1423b2332: xor rdx, rax
    rdx = t94;

    // 0x1423b233f: mov r10, rdi
    r10 = v14463;

    // 0x1423b2342: xor r10, rsi
    r10 = t95;

    // 0x1423b2345: imul r10, rsi
    r10 = t96;

    // 0x1423b2349: mov rcx, r10
    rcx = v14583;

    // 0x1423b234c: shr rcx, 0x3c
    rcx = t97;

    // 0x1423b2350: mov r11, r10
    r11 = v14583;

    // 0x1423b2353: shr r11, 0x20
    r11 = t98;

    // 0x1423b2357: shr r11, cl
    r11 = t99;

    // 0x1423b2364: xor rcx, rdx
    rcx = t100;

    // 0x1423b2367: xor r11, r10
    r11 = t101;

    // 0x1423b236a: imul r11, rsi
    r11 = t102;

    // 0x1423b236e: xor r11, rax
    r11 = t103;

    // 0x1423b237b: xor rdx, r11
    rdx = t104;

    // 0x1423b237e: or rdx, rcx
    rdx = t105;

    // 0x1423b238b: mov r10, rdi
    r10 = v14463;

    // 0x1423b238e: xor r10, rsi
    r10 = t106;

    // 0x1423b2391: imul r10, rsi
    r10 = t107;

    // 0x1423b2395: mov rcx, r10
    rcx = v14666;

    // 0x1423b2398: shr rcx, 0x3c
    rcx = t108;

    // 0x1423b239c: mov r11, r10
    r11 = v14666;

    // 0x1423b239f: shr r11, 0x20
    r11 = t109;

    // 0x1423b23a3: shr r11, cl
    r11 = t110;

    // 0x1423b23a6: xor r11, r10
    r11 = t111;

    // 0x1423b23a9: imul r11, rsi
    r11 = t112;

    // 0x1423b23ad: xor r11, rax
    r11 = t113;

    // 0x1423b23ba: xor rax, r11
    rax = t114;

    // 0x1423b23c0: or rax, rdx
    rax = t115;

    // 0x1423b23c3: setne r9b
    r9 = t116;

    // 0x1423b23dc: mov r11, rsi
    r11 = v14745;

    // 0x1423b23df: xor r11, rax
    r11 = v14747;

    // 0x1423b23e6: mov rcx, r11
    rcx = v14758;

    // 0x1423b23ed: mov rdx, r11
    rdx = v14758;

    // 0x1423b2402: add rcx, r14
    rcx = v14067;

    // 0x1423b240f: sub rdi, rcx
    rdi = v14808;

    // 0x1423b2423: mov rbx, rsi
    rbx = v14745;

    // 0x1423b2426: xor rbx, r11
    rbx = v14829;

    // 0x1423b242d: mov rcx, rbx
    rcx = v14840;

    // 0x1423b2434: mov rax, rbx
    rax = v14840;

    // 0x1423b2452: mov r10, rsi
    r10 = v14745;

    // 0x1423b2455: xor r10, r11
    r10 = v14887;

    // 0x1423b245c: mov rcx, r10
    rcx = v14898;

    // 0x1423b2463: mov rbx, r10
    rbx = v14898;

    // 0x1423b24a3: or rdx, rcx
    rdx = v14929;

    // 0x1423b24b3: mov r11, rsi
    r11 = v14745;

    // 0x1423b24b6: xor r11, r10
    r11 = v15003;

    // 0x1423b24bd: mov rcx, r11
    rcx = v15014;

    // 0x1423b24c4: mov rbx, r11
    rbx = v15014;

    // 0x1423b24f5: mov r10, qword ptr [rbp - 0x10]
    r10 = v12856;

    // 0x1423b250e: mov r10, qword ptr [rbp - 0x28]
    r10 = v12916;

    // 0x1423b2524: mov r10, qword ptr [rbp - 0x20]
    r10 = v12976;

    // 0x1423b253e: xor rsi, r10
    rsi = v15138;

    // 0x1423b2545: mov rcx, rsi
    rcx = v15147;

    // 0x1423b254c: mov r9, rsi
    r9 = v15147;

    // 0x1423b2567: mov rax, r9
    rax = v15187;

    // 0x1423b256a: sub rax, r14
    rax = v15205;

    // 0x1423b256d: sub rax, r12
    rax = v15207;

    // 0x1423b2570: sub rax, r13
    rax = v15215;

    // 0x1423b2573: sub rax, rdi
    rax = v15223;

    // 0x1423b2589: add r8, qword ptr [rbp - 0x98]
    r8 = v13859;

    // 0x1423b2590: add r8, qword ptr [rbp - 0xc8]
    r8 = v15258;

    // 0x1423b2597: add r8, qword ptr [rbp - 0xb8]
    r8 = v15266;

    // 0x1423b259e: add r8, rdi
    r8 = v15274;

    // 0x1423b25b2: add rax, rcx
    rax = v15292;

    // 0x1423b25b9: mov r9, qword ptr [rbp - 0x58]
    r9 = v12502;

    // 0x1423b25bd: mov rax, r9
    rax = v15323;

    // 0x1423b25c0: mov r13, qword ptr [rbp - 0x38]
    r13 = v12359;

    // 0x1423b25c4: and rax, r13
    rax = t117;

    // 0x1423b25c7: add rax, rax
    rax = t118;

    // 0x1423b25ca: lea rcx, [r9 + r13]
    rcx = t119;

    // 0x1423b25ce: mov rdx, rcx
    rdx = v15344;

    // 0x1423b25d1: sub rcx, rax
    rcx = t120;

    // 0x1423b25d4: mov rsi, r9
    rsi = v15323;

    // 0x1423b25d7: shr rsi, 0x24
    rsi = t121;

    // 0x1423b25db: mov rax, r13
    rax = v15327;

    // 0x1423b25e2: and esi, eax
    rsi = t122;

    // 0x1423b25ee: mov r8, r9
    r8 = v15323;

    // 0x1423b25f1: and r8, rdi
    r8 = t123;

    // 0x1423b25f4: and rdx, rdi
    rdx = t124;

    // 0x1423b25f7: shr r9, 0x25
    r9 = t125;

    // 0x1423b25fb: mov rax, r13
    rax = v15327;

    // 0x1423b2605: adc eax, r9d
    rax = t126;

    // 0x1423b2608: and rcx, rdi
    rcx = t127;

    // 0x1423b260e: sbb eax, esi
    rax = t128;

    // 0x1423b2610: shl rax, 0x25
    rax = t129;

    // 0x1423b2614: or rax, rcx
    rax = t130;

    // 0x1423b2621: imul r8, rax
    r8 = t131;

    // 0x1423b2625: mov rcx, rax
    rcx = v15464;

    // 0x1423b2628: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12321;

    // 0x1423b262c: sub rcx, rdx
    rcx = t132;

    // 0x1423b262f: mov r9, qword ptr [rbp - 0x80]
    r9 = v13645;

    // 0x1423b2637: sub r8, rdx
    r8 = t133;

    // 0x1423b263a: sub r8, rcx
    r8 = v15495;

    // 0x1423b263d: mov r14, qword ptr [rbp - 0x68]
    r14 = v13908;

    // 0x1423b2645: add r8, rcx
    r8 = v15491;

    // 0x1423b2648: add rdx, r8
    rdx = v15479;

    // 0x1423b264b: mov rsi, rdx
    rsi = v15525;

    // 0x1423b264e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14418;

    // 0x1423b2655: or rdx, qword ptr [rbp - 0x60]
    rdx = v14972;

    // 0x1423b2659: mov r12, rdx
    r12 = v15537;

    // 0x1423b265c: mov r10, qword ptr [rbp - 0x70]
    r10 = v14085;

    // 0x1423b2660: or r12, r10
    r12 = v15546;

    // 0x1423b2663: mov rcx, r12
    rcx = v15548;

    // 0x1423b266a: or rcx, r15
    rcx = v15251;

    // 0x1423b2674: add r8, rsi
    r8 = v15533;

    // 0x1423b2681: mov rcx, qword ptr [rbp - 0x118]
    rcx = v12346;

    // 0x1423b2688: imul r11, rcx
    r11 = t134;

    // 0x1423b2690: add r11, rcx
    r11 = v15597;

    // 0x1423b269d: imul rdi, rax
    rdi = t135;

    // 0x1423b26a1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v15089;

    // 0x1423b26a8: sub rax, rsi
    rax = v15464;

    // 0x1423b26ab: mov rcx, r9
    rcx = v15489;

    // 0x1423b26b2: add rax, rsi
    rax = v15621;

    // 0x1423b26b5: sub rdi, rax
    rdi = v15617;

    // 0x1423b26ca: sub r9, rax
    r9 = v15659;

    // 0x1423b26cd: sub r13, rax
    r13 = v15327;

    // 0x1423b26d0: add rax, rdi
    rax = v15653;

    // 0x1423b26d3: sub r9, rdi
    r9 = v15663;

    // 0x1423b26d6: sub r13, rdi
    r13 = v15671;

    // 0x1423b26dd: add rax, r9
    rax = v15703;

    // 0x1423b26e0: mov rdi, r13
    rdi = v15695;

    // 0x1423b26e3: sub rdi, r9
    rdi = v15715;

    // 0x1423b26e6: mov rbx, r15
    rbx = v15251;

    // 0x1423b26e9: or rdx, r15
    rdx = v15251;

    // 0x1423b26f0: add rdi, rax
    rdi = v15707;

    // 0x1423b26f7: mov rax, qword ptr [rbp - 0x40]
    rax = v12372;

    // 0x1423b26fb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15123;

    // 0x1423b26ff: sub rax, rdx
    rax = v15757;

    // 0x1423b2702: mov r9, rcx
    r9 = v15631;

    // 0x1423b2705: or r9, r14
    r9 = v15511;

    // 0x1423b2708: mov rdi, r14
    rdi = v15511;

    // 0x1423b270b: or r9, r15
    r9 = v15251;

    // 0x1423b2715: or r9, r12
    r9 = v15548;

    // 0x1423b271c: add rax, rdx
    rax = v15759;

    // 0x1423b2723: mov rax, qword ptr [rbp - 0x18]
    rax = v12385;

    // 0x1423b2727: mov rcx, qword ptr [rbp - 0x108]
    rcx = v13097;

    // 0x1423b272e: sub rax, rcx
    rax = v15828;

    // 0x1423b2735: add rax, rcx
    rax = v15830;

    // 0x1423b2746: mov r14, qword ptr [rbp - 0x120]
    r14 = v12411;

    // 0x1423b274d: sub r14, r12
    r14 = v15867;

    // 0x1423b2755: mov rcx, qword ptr [rbp - 0x128]
    rcx = v12398;

    // 0x1423b275c: sbb rcx, r10
    rcx = v15879;

    // 0x1423b275f: mov esi, dword ptr [rbp - 0x4c]
    rsi = t136;

    // 0x1423b2762: and sil, byte ptr [rbp - 1]
    rsi = t137;

    // 0x1423b2766: mov rax, qword ptr [rbp - 0x78]
    rax = v12186;

    // 0x1423b276a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v12136;

    // 0x1423b2773: and sil, al
    rsi = t138;

    // 0x1423b277a: mov r15, qword ptr [rbp - 0xd8]
    r15 = v14128;

    // 0x1423b2784: mov r13d, dword ptr [rbp - 0x48]
    r13 = t139;

    // 0x1423b2788: and r13b, byte ptr [rbp - 0x44]
    r13 = t140;

    // 0x1423b278f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v12092;

    // 0x1423b279c: or rdx, rax
    rdx = v15942;

    // 0x1423b279f: or rdx, rdi
    rdx = v15778;

    // 0x1423b27a2: or r15, rbx
    r15 = v15725;

    // 0x1423b27a5: or r15, rdx
    r15 = v15958;

    // 0x1423b27a8: mov rax, r15
    rax = v15972;

    // 0x1423b27b2: add rdx, rcx
    rdx = v15986;

    // 0x1423b27b5: add rax, r12
    rax = v15865;

    // 0x1423b27bb: mov r10, qword ptr [rbp - 0xe8]
    r10 = v13768;

    // 0x1423b27cc: mov rbx, rsi
    rbx = v15940;

    // 0x1423b27e1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v12424;

    // 0x1423b2803: mov r13, qword ptr [rbp - 0x110]
    r13 = v13034;

    // 0x1423b280e: mov r13, qword ptr [rbp - 0x140]
    r13 = v11806;

    // 0x1423b2815: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15304;

    // 0x1423b2825: mov rdi, qword ptr [rbp - 0x38]
    rdi = v15738;

    // 0x1423b282d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v15809;

    // 0x1423b2835: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15844;

    // 0x1423b2859: or rax, qword ptr [rbp - 0x30]
    rax = v16175;

    // 0x1423b286f: add rcx, r15
    rcx = v16035;

    // 0x1423b2884: add rax, rdx
    rax = v16204;

    // 0x1423b2887: mov r14, qword ptr [rbp - 0xa8]
    r14 = v15251;

    // 0x1423b2892: add rax, rcx
    rax = v16194;

    // 0x1423b289c: mov rax, qword ptr [rbp - 0x150]
    rax = v12437;

    // 0x1423b28a3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15106;

    // 0x1423b28a7: sub rax, rcx
    rax = v16245;

    // 0x1423b28ae: add rax, rcx
    rax = v16247;

    // 0x1423b28b8: mov rax, qword ptr [rbp - 0x158]
    rax = v12452;

    // 0x1423b28bf: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12685;

    // 0x1423b28c6: sub rax, rcx
    rax = v16280;

    // 0x1423b28cd: add rax, rcx
    rax = v16282;

    // 0x1423b28e1: mov rcx, qword ptr [rbp - 0x160]
    rcx = v12465;

    // 0x1423b28f0: add rax, rcx
    rax = v16317;

    // 0x1423b28fa: mov rax, qword ptr [rbp - 0x168]
    rax = v12478;

    // 0x1423b2901: mov rcx, qword ptr [rbp - 0x148]
    rcx = v12621;

    // 0x1423b2908: sub rax, rcx
    rax = v16346;

    // 0x1423b290f: add rax, rcx
    rax = v16348;

    // 0x1423b2919: mov rax, qword ptr [rbp - 0x58]
    rax = v12502;

    // 0x1423b291d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v12749;

    // 0x1423b2924: sub rax, rcx
    rax = v16381;

    // 0x1423b292b: add rax, rcx
    rax = v16383;

    // 0x1423b2946: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12064;

    // 0x1423b294d: mov rcx, rdx
    rcx = v16426;

    // 0x1423b2950: sub rcx, r10
    rcx = v16428;

    // 0x1423b2956: mov r15, qword ptr [rbp - 0x68]
    r15 = v13908;

    // 0x1423b295e: add r10, rax
    r10 = v16448;

    // 0x1423b2961: sub rcx, rax
    rcx = v16430;

    // 0x1423b296e: sub rax, r10
    rax = v16468;

    // 0x1423b2971: mov rdi, qword ptr [rbp - 0x70]
    rdi = v14085;

    // 0x1423b2979: add r10, rax
    r10 = v16480;

    // 0x1423b297c: sub rcx, rax
    rcx = v16460;

    // 0x1423b298c: mov r11, qword ptr [rbp - 0x60]
    r11 = v14972;

    // 0x1423b2994: add rax, r10
    rax = v16484;

    // 0x1423b29a1: sub rcx, rax
    rcx = v16524;

    // 0x1423b29a8: add rcx, rax
    rcx = v16516;

    // 0x1423b29da: sub rdx, rcx
    rdx = v16584;

    // 0x1423b29dd: mov rsi, rdx
    rsi = v16596;

    // 0x1423b29ed: add rcx, rax
    rcx = v16559;

    // 0x1423b2a01: add rax, rdx
    rax = v16626;

    // 0x1423b2a15: mov r9, qword ptr [rbp - 0x170]
    r9 = v12079;

    // 0x1423b2a37: mov r8, qword ptr [rbp - 0x80]
    r8 = v13645;

    // 0x1423b2a57: add rcx, r8
    rcx = v16702;

    // 0x1423b2a5e: sub r8, rcx
    r8 = v16698;

    // 0x1423b2a6b: add rdx, r8
    rdx = v16724;

    // 0x1423b2a72: sub r8, rdx
    r8 = v16716;

    // 0x1423b2a7f: add rsi, r8
    rsi = v16746;

    // 0x1423b2a8a: sub r8, rsi
    r8 = v16738;

    // 0x1423b2a97: add rdi, r8
    rdi = v16768;

    // 0x1423b2a9e: sub r8, rdi
    r8 = v16760;

    // 0x1423b2aa1: mov r10, r8
    r10 = v16782;

    // 0x1423b2aae: add r8, r10
    r8 = v16792;

    // 0x1423b2ab5: add rax, r9
    rax = v16659;

    // 0x1423b2ab8: add rax, rcx
    rax = v16806;

    // 0x1423b2abb: add rax, rdx
    rax = v16814;

    // 0x1423b2abe: add rax, rsi
    rax = v16822;

    // 0x1423b2ac1: add rax, rdi
    rax = v16830;

    // 0x1423b2ac4: add rax, r8
    rax = v16838;

    // 0x1423b2ad8: mov r12, r13
    r12 = v16061;

    // 0x1423b2ae2: pop rbp
    rbp = v12037;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v16638;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v16669;

    // 0x14038d65a: mov rsp, r12
    rsp = v16872;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;

    // 0x14038d691: mov r12, rsp
    r12 = v17689;

    // 0x140ea2879: mov rbp, rsp
    rbp = v17781;

    // 0x140ea288f: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v17742;

    // 0x140ea28a5: sub r10, rax
    r10 = v17829;

    // 0x140ea28a8: mov r11, r10
    r11 = v17831;

    // 0x140ea28d3: mov r15, rcx
    r15 = v17888;

    // 0x140ea2914: mov rdx, rcx
    rdx = v17920;

    // 0x140ea2917: mov rdi, rcx
    rdi = v17920;

    // 0x140ea291a: xor rdx, rax
    rdx = v17938;

    // 0x140ea2921: mov rcx, rdx
    rcx = v17951;

    // 0x140ea2928: mov r14, rdx
    r14 = v17951;

    // 0x140ea293c: mov r8, rdi
    r8 = v17942;

    // 0x140ea293f: xor r8, rsi
    r8 = v17980;

    // 0x140ea2946: mov rcx, r8
    rcx = v17991;

    // 0x140ea294d: mov r9, r8
    r9 = v17991;

    // 0x140ea2983: mov rsi, rdi
    rsi = v17942;

    // 0x140ea2986: xor rsi, rdx
    rsi = v18058;

    // 0x140ea298d: mov rcx, rsi
    rcx = v18080;

    // 0x140ea2994: mov r8, rsi
    r8 = v18080;

    // 0x140ea29c3: mov r8, rdi
    r8 = v17942;

    // 0x140ea29c6: xor r8, rsi
    r8 = v18147;

    // 0x140ea29cd: mov rcx, r8
    rcx = v18158;

    // 0x140ea29d4: mov r9, r8
    r9 = v18158;

    // 0x140ea29fe: mov r10, r15
    r10 = v17890;

    // 0x140ea2a08: imul r11, rcx
    r11 = v17839;

    // 0x140ea2a18: mov rsi, rcx
    rsi = v18274;

    // 0x140ea2a1b: mov rax, qword ptr [r12 + 0x30]
    rax = v15607;

    // 0x140ea2a2e: imul rcx, rax
    rcx = t146;

    // 0x140ea2a3c: mov r8, rcx
    r8 = v18293;

    // 0x140ea2a3f: mov rdi, rcx
    rdi = v18293;

    // 0x140ea2a42: xor r8, rax
    r8 = t147;

    // 0x140ea2a45: imul r8, rax
    r8 = t148;

    // 0x140ea2a49: mov rcx, r8
    rcx = v18310;

    // 0x140ea2a4c: shr rcx, 0x3c
    rcx = t149;

    // 0x140ea2a50: mov rdx, r8
    rdx = v18310;

    // 0x140ea2a53: shr rdx, 0x20
    rdx = t150;

    // 0x140ea2a57: shr rdx, cl
    rdx = t151;

    // 0x140ea2a5a: xor rdx, r8
    rdx = t152;

    // 0x140ea2a5d: imul rdx, rax
    rdx = t153;

    // 0x140ea2a61: mov r14, rdx
    r14 = v18346;

    // 0x140ea2a6e: mov r15, rdi
    r15 = v18301;

    // 0x140ea2a71: xor r15, r9
    r15 = t154;

    // 0x140ea2a74: imul r15, r9
    r15 = t155;

    // 0x140ea2a78: mov rcx, r15
    rcx = v18363;

    // 0x140ea2a7b: shr rcx, 0x3c
    rcx = t156;

    // 0x140ea2a7f: mov rdx, r15
    rdx = v18363;

    // 0x140ea2a82: shr rdx, 0x20
    rdx = t157;

    // 0x140ea2a86: shr rdx, cl
    rdx = t158;

    // 0x140ea2a93: mov r8, rdi
    r8 = v18301;

    // 0x140ea2a9a: xor r8, r13
    r8 = t159;

    // 0x140ea2a9d: imul r8, r13
    r8 = t160;

    // 0x140ea2aa1: mov rcx, r8
    rcx = v18414;

    // 0x140ea2aa4: shr rcx, 0x3c
    rcx = t161;

    // 0x140ea2aa8: mov rax, r8
    rax = v18414;

    // 0x140ea2aab: shr rax, 0x20
    rax = t162;

    // 0x140ea2aaf: shr rax, cl
    rax = t163;

    // 0x140ea2ab2: xor rdx, r15
    rdx = t164;

    // 0x140ea2ab5: imul rdx, r9
    rdx = t165;

    // 0x140ea2ab9: xor rax, r8
    rax = t166;

    // 0x140ea2abc: imul rax, r13
    rax = t167;

    // 0x140ea2aca: mov r9, rdi
    r9 = v18301;

    // 0x140ea2acd: xor r9, r8
    r9 = t168;

    // 0x140ea2ad0: imul r9, r8
    r9 = t169;

    // 0x140ea2ad4: mov rcx, r9
    rcx = v18476;

    // 0x140ea2ad7: shr rcx, 0x3c
    rcx = t170;

    // 0x140ea2adb: mov r13, r9
    r13 = v18476;

    // 0x140ea2ade: shr r13, 0x20
    r13 = t171;

    // 0x140ea2ae2: shr r13, cl
    r13 = t172;

    // 0x140ea2ae5: xor r13, r9
    r13 = t173;

    // 0x140ea2ae8: imul r13, r8
    r13 = t174;

    // 0x140ea2aee: mov rbx, rsi
    rbx = v18516;

    // 0x140ea2af8: mov rdi, qword ptr [rbp - 0x90]
    rdi = v17816;

    // 0x140ea2b05: mov r11, r10
    r11 = v18230;

    // 0x140ea2b10: xor rdx, r14
    rdx = t175;

    // 0x140ea2b13: xor rax, r14
    rax = t176;

    // 0x140ea2b16: xor r13, r14
    r13 = t177;

    // 0x140ea2b25: xor rcx, r13
    rcx = t178;

    // 0x140ea2b28: setne sil
    rsi = t179;

    // 0x140ea2b3f: xor r8, rax
    r8 = t180;

    // 0x140ea2b42: setne sil
    rsi = t181;

    // 0x140ea2b59: xor rax, rdx
    rax = t182;

    // 0x140ea2b5c: setne sil
    rsi = t183;

    // 0x140ea2b67: or rax, r8
    rax = t184;

    // 0x140ea2b6a: or rax, rcx
    rax = t185;

    // 0x140ea2b6d: mov rax, qword ptr [r12]
    rax = v17721;

    // 0x140ea2b78: mov rax, qword ptr [r12 + 8]
    rax = v15587;

    // 0x140ea2ba4: mov rax, qword ptr [r12 + 0xe8]
    rax = v10479;

    // 0x140ea2bbc: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140ea2be2: mov rax, qword ptr [r12 + 0x170]
    rax = v11437;

    // 0x140ea2c05: mov rax, qword ptr [rbp - 8]
    rax = v17803;

    // 0x140ea2c09: mov rdx, qword ptr [rbp - 0x70]
    rdx = v18245;

    // 0x140ea2c16: sete r13b
    r13 = t186;

    // 0x140ea2c24: mov r10, r9
    r10 = v18799;

    // 0x140ea2c31: mov rsi, rdi
    rsi = v18536;

    // 0x140ea2c4a: or r11, rbx
    r11 = v18892;

    // 0x140ea2c5c: mov r15, r11
    r15 = v18899;

    // 0x140ea2c5f: or r15, rdx
    r15 = v18930;

    // 0x140ea2c62: mov rbx, qword ptr [rbp - 0x50]
    rbx = v18747;

    // 0x140ea2c66: imul r15, rbx
    r15 = v18939;

    // 0x140ea2c7b: imul rdi, rbx
    rdi = t187;

    // 0x140ea2c89: mov rdx, r15
    rdx = v18941;

    // 0x140ea2c8c: imul rdx, r11
    rdx = t188;

    // 0x140ea2c90: add rdi, rdx
    rdi = t189;

    // 0x140ea2c9e: sub rdx, rdi
    rdx = v18966;

    // 0x140ea2ca5: add rcx, rdx
    rcx = v18993;

    // 0x140ea2caf: mov rdx, r9
    rdx = v18799;

    // 0x140ea2cc0: or rdx, r8
    rdx = v18852;

    // 0x140ea2cca: mov r8, rdi
    r8 = v19070;

    // 0x140ea2cd0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v18232;

    // 0x140ea2cd4: imul r8, rcx
    r8 = v19074;

    // 0x140ea2ce9: mov r11, rdi
    r11 = v19070;

    // 0x140ea2cec: mov rbx, rdi
    rbx = v19070;

    // 0x140ea2cf2: mov rdx, r11
    rdx = v19103;

    // 0x140ea2d05: imul r15, rcx
    r15 = v19123;

    // 0x140ea2d88: mov rax, qword ptr [rbp - 0x40]
    rax = v17858;

    // 0x140ea2d8c: or rax, r13
    rax = v19319;

    // 0x140ea2d8f: imul rax, rdx
    rax = v19283;

    // 0x140ea2dbd: mov r10, qword ptr [rbp - 0x68]
    r10 = v18230;

    // 0x140ea2dc5: add rcx, rbx
    rcx = v19101;

    // 0x140ea2dc8: mov r15, rcx
    r15 = v19400;

    // 0x140ea2dd2: mov r8, rbx
    r8 = v19101;

    // 0x140ea2de0: mov rdx, r9
    rdx = v18799;

    // 0x140ea2df6: mov r12, rdx
    r12 = v19460;

    // 0x140ea2dfd: or r12, rax
    r12 = v19427;

    // 0x140ea2e28: add r12, rax
    r12 = v19549;

    // 0x140ea2e35: mov rbx, rsi
    rbx = v18859;

    // 0x140ea2e5f: add r8, rcx
    r8 = v19421;

    // 0x140ea2e66: sub rax, rcx
    rax = v19607;

    // 0x140ea2e76: mov r8, rcx
    r8 = v19644;

    // 0x140ea2eb7: mov r9, rcx
    r9 = v19700;

    // 0x140ea2ec4: mov r11, qword ptr [rbp - 0x60]
    r11 = v18719;

    // 0x140ea2ec8: mov rdi, r11
    rdi = v19712;

    // 0x140ea2ecb: xor rdi, rsi
    rdi = v19710;

    // 0x140ea2ed2: mov rcx, rdi
    rcx = v19723;

    // 0x140ea2ed9: mov rax, rdi
    rax = v19723;

    // 0x140ea2ee7: add r9, rdx
    r9 = v19708;

    // 0x140ea2f02: mov rsi, r11
    rsi = v19712;

    // 0x140ea2f05: mov r9, r11
    r9 = v19712;

    // 0x140ea2f08: xor rsi, rdx
    rsi = v19786;

    // 0x140ea2f0f: mov rcx, rsi
    rcx = v19799;

    // 0x140ea2f16: mov r15, rsi
    r15 = v19799;

    // 0x140ea2f34: mov rsi, r11
    rsi = v19712;

    // 0x140ea2f37: xor rsi, rdx
    rsi = v19846;

    // 0x140ea2f3e: mov rcx, rsi
    rcx = v19857;

    // 0x140ea2f45: mov rdi, rsi
    rdi = v19857;

    // 0x140ea2f4c: shr rdi, cl
    rdi = v19872;

    // 0x140ea2f70: mov rsi, r9
    rsi = v19790;

    // 0x140ea2f73: xor rsi, rdx
    rsi = v19914;

    // 0x140ea2f7a: mov rcx, rsi
    rcx = v19925;

    // 0x140ea2f81: mov r15, rsi
    r15 = v19925;

    // 0x140ea2fd1: mov r8, r9
    r8 = v19790;

    // 0x140ea2fd4: xor r8, rdx
    r8 = v20025;

    // 0x140ea2fdb: mov rcx, r8
    rcx = v20036;

    // 0x140ea2fe2: mov rsi, r8
    rsi = v20036;

    // 0x140ea3018: mov rsi, qword ptr [rbp - 0x38]
    rsi = v17942;

    // 0x140ea301c: xor rsi, rdx
    rsi = v20113;

    // 0x140ea3023: mov rcx, rsi
    rcx = v20124;

    // 0x140ea302a: mov r9, rsi
    r9 = v20124;

    // 0x140ea3052: sub rdi, rax
    rdi = v20191;

    // 0x140ea3059: add rdi, rax
    rdi = v20109;

    // 0x140ea305c: sub r9, rdi
    r9 = v20184;

    // 0x140ea3076: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18301;

    // 0x140ea307a: xor rdx, rax
    rdx = t190;

    // 0x140ea307d: imul rdx, rax
    rdx = t191;

    // 0x140ea3081: mov rcx, rdx
    rcx = v20242;

    // 0x140ea3084: shr rcx, 0x3c
    rcx = t192;

    // 0x140ea3088: mov rsi, rdx
    rsi = v20242;

    // 0x140ea308b: shr rsi, 0x20
    rsi = t193;

    // 0x140ea308f: shr rsi, cl
    rsi = t194;

    // 0x140ea309a: add r8, rdi
    r8 = v20205;

    // 0x140ea309d: xor rsi, rdx
    rsi = t195;

    // 0x140ea30a0: imul rsi, rax
    rsi = t196;

    // 0x140ea30a4: xor rsi, qword ptr [rbp - 0x18]
    rsi = t197;

    // 0x140ea30b6: sub r15, r8
    r15 = v20312;

    // 0x140ea30be: mov rdx, rsi
    rdx = v20294;

    // 0x140ea30c1: sub rdx, r8
    rdx = v20326;

    // 0x140ea30c4: sub rdx, r15
    rdx = v20328;

    // 0x140ea30d1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v18760;

    // 0x140ea30d5: mov r11, rdi
    r11 = v20346;

    // 0x140ea30d8: xor r11, r9
    r11 = v20344;

    // 0x140ea30df: mov rcx, r11
    rcx = v20357;

    // 0x140ea30e6: mov rsi, r11
    rsi = v20357;

    // 0x140ea30fa: add r10, rdx
    r10 = t198;

    // 0x140ea310e: mov r9, rdi
    r9 = v20346;

    // 0x140ea3111: xor r9, rdx
    r9 = v20407;

    // 0x140ea3118: mov rcx, r9
    rcx = v20418;

    // 0x140ea311f: mov r11, r9
    r11 = v20418;

    // 0x140ea3126: shr r11, cl
    r11 = v20433;

    // 0x140ea314a: mov r11, rdi
    r11 = v20346;

    // 0x140ea314d: xor r11, r9
    r11 = v20474;

    // 0x140ea3154: mov rcx, r11
    rcx = v20485;

    // 0x140ea315b: mov r14, r11
    r14 = v20485;

    // 0x140ea318b: add r14, r8
    r14 = v20275;

    // 0x140ea3198: sub r9, r14
    r9 = v20564;

    // 0x140ea31b7: mov rdx, rdi
    rdx = v20346;

    // 0x140ea31ba: xor rdx, r11
    rdx = v20600;

    // 0x140ea31c1: mov rcx, rdx
    rcx = v20611;

    // 0x140ea31c8: mov rax, rdx
    rax = v20611;

    // 0x140ea31f8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v19340;

    // 0x140ea3200: mov rax, qword ptr [rbp - 0xa8]
    rax = v19400;

    // 0x140ea3212: mov r12, rdx
    r12 = v20703;

    // 0x140ea321f: xor rdi, rax
    rdi = v20707;

    // 0x140ea3226: mov rcx, rdi
    rcx = v20716;

    // 0x140ea322d: mov r11, rdi
    r11 = v20716;

    // 0x140ea3247: sub r11, r8
    r11 = v20765;

    // 0x140ea324a: sub r11, r15
    r11 = v20772;

    // 0x140ea324d: sub r11, r10
    r11 = v20780;

    // 0x140ea3250: sub r11, r9
    r11 = v20788;

    // 0x140ea3260: add r14, qword ptr [rbp - 0x98]
    r14 = v18693;

    // 0x140ea3267: add r14, r9
    r14 = v20814;

    // 0x140ea327b: add rcx, rax
    rcx = v20832;

    // 0x140ea3282: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v18706;

    // 0x140ea3289: sub r13, rdx
    r13 = t199;

    // 0x140ea328c: mov rax, qword ptr [rbp - 0x10]
    rax = v18872;

    // 0x140ea3290: or rax, qword ptr [rbp - 8]
    rax = v18917;

    // 0x140ea3298: mov r15, qword ptr [rbp - 0x20]
    r15 = v20690;

    // 0x140ea329c: sub r15, rdx
    r15 = t199;

    // 0x140ea329f: sub r15, r13
    r15 = v20888;

    // 0x140ea32a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v20574;

    // 0x140ea32aa: add r15, r13
    r15 = v20882;

    // 0x140ea32ad: add rdx, r15
    rdx = v20863;

    // 0x140ea32b7: add r15, rdx
    r15 = v20918;

    // 0x140ea32c8: mov r10, qword ptr [rbp - 0x80]
    r10 = v18278;

    // 0x140ea32cc: imul r8, r10
    r8 = t200;

    // 0x140ea32d0: mov r11, qword ptr [rbp - 0xb8]
    r11 = v18899;

    // 0x140ea32d7: mov rsi, r11
    rsi = v20956;

    // 0x140ea32da: imul rsi, r10
    rsi = v20950;

    // 0x140ea32e8: mov rdx, rsi
    rdx = v20960;

    // 0x140ea32eb: imul rdx, rcx
    rdx = t201;

    // 0x140ea32ef: add rdx, r8
    rdx = t202;

    // 0x140ea32f2: imul rsi, rdi
    rsi = t203;

    // 0x140ea3300: imul rdi, r10
    rdi = t204;

    // 0x140ea3304: add rdi, rsi
    rdi = t205;

    // 0x140ea330b: add rdx, rdi
    rdx = v20972;

    // 0x140ea330e: sub rsi, rdi
    rsi = v20980;

    // 0x140ea3315: imul rdi, r10
    rdi = t206;

    // 0x140ea3319: imul r10, rcx
    r10 = t207;

    // 0x140ea331d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v17816;

    // 0x140ea332a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v18773;

    // 0x140ea3331: mov r14, r8
    r14 = v21045;

    // 0x140ea3334: mov r13, r8
    r13 = v21045;

    // 0x140ea3337: shr r14, cl
    r14 = t208;

    // 0x140ea333a: add rdi, r14
    rdi = t209;

    // 0x140ea333d: add rdi, rsi
    rdi = t210;

    // 0x140ea3340: mov rcx, r10
    rcx = v21024;

    // 0x140ea3343: add rcx, rsi
    rcx = t211;

    // 0x140ea334a: add rdx, rdi
    rdx = v21002;

    // 0x140ea334d: sub rcx, rdi
    rcx = v21076;

    // 0x140ea3354: add rcx, rdx
    rcx = v21088;

    // 0x140ea335b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v18637;

    // 0x140ea3362: or rcx, qword ptr [rbp - 0x100]
    rcx = t212;

    // 0x140ea3369: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v18666;

    // 0x140ea3370: or rdx, qword ptr [rbp - 0x40]
    rdx = t213;

    // 0x140ea3374: mov rbx, r12
    rbx = v20747;

    // 0x140ea3377: or rbx, r9
    rbx = v20904;

    // 0x140ea337a: or rcx, rbx
    rcx = v21129;

    // 0x140ea337d: or rdx, rcx
    rdx = t214;

    // 0x140ea338a: imul rcx, rdx
    rcx = t215;

    // 0x140ea3398: add rdx, rcx
    rdx = t216;

    // 0x140ea33b1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v18747;

    // 0x140ea33b5: imul rcx, rsi
    rcx = t217;

    // 0x140ea33b9: mov rdi, rcx
    rdi = v21210;

    // 0x140ea33c6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v18941;

    // 0x140ea33cd: imul rdx, rcx
    rdx = t218;

    // 0x140ea33d1: add rdx, rdi
    rdx = t219;

    // 0x140ea33d4: add rdx, qword ptr [rbp - 0xd8]
    rdx = v21224;

    // 0x140ea33db: mov rdi, rdx
    rdi = v21232;

    // 0x140ea33e2: imul rdx, rsi
    rdx = t220;

    // 0x140ea33e6: add rdx, qword ptr [rbp - 0xe0]
    rdx = t221;

    // 0x140ea33ed: imul rsi, rcx
    rsi = t222;

    // 0x140ea33f1: add rsi, qword ptr [rbp - 0x70]
    rsi = t223;

    // 0x140ea33f9: add rdi, rdx
    rdi = v21240;

    // 0x140ea33fc: sub rsi, rdx
    rsi = v21260;

    // 0x140ea3407: add rsi, rdi
    rsi = v21272;

    // 0x140ea341c: mov r8, qword ptr [rbp - 0x48]
    r8 = v18760;

    // 0x140ea3424: mov r10, r11
    r10 = v20956;

    // 0x140ea3435: mov rdi, r10
    rdi = v21334;

    // 0x140ea343c: add rdi, rdx
    rdi = v21328;

    // 0x140ea3451: add rcx, r10
    rcx = v21354;

    // 0x140ea345c: add r8, r10
    r8 = v21354;

    // 0x140ea345f: add rdi, rcx
    rdi = v21372;

    // 0x140ea3462: sub r8, rcx
    r8 = v21380;

    // 0x140ea3469: add r8, rdi
    r8 = v21388;

    // 0x140ea3470: mov r11, r13
    r11 = v21049;

    // 0x140ea3473: mov rdx, qword ptr [rbp - 0x108]
    rdx = v18814;

    // 0x140ea347a: sub r11, rdx
    r11 = v21427;

    // 0x140ea347d: mov rax, qword ptr [rbp - 0x88]
    rax = v18516;

    // 0x140ea3484: or rax, qword ptr [rbp - 0x30]
    rax = v20155;

    // 0x140ea3488: mov rcx, rax
    rcx = v21441;

    // 0x140ea348b: mov rsi, qword ptr [rbp - 8]
    rsi = v18917;

    // 0x140ea348f: or rcx, rsi
    rcx = v21450;

    // 0x140ea3492: mov r8, qword ptr [rbp - 0x10]
    r8 = v18872;

    // 0x140ea3496: or rcx, r8
    rcx = v21459;

    // 0x140ea349d: sub r14, rdx
    r14 = v21051;

    // 0x140ea34a0: add rdx, rcx
    rdx = v21468;

    // 0x140ea34a3: sub r14, rcx
    r14 = v21472;

    // 0x140ea34a6: sub r11, rcx
    r11 = v21431;

    // 0x140ea34ad: add rdx, r14
    rdx = v21504;

    // 0x140ea34b0: sub r11, r14
    r11 = v21496;

    // 0x140ea34b7: add r11, rdx
    r11 = v21508;

    // 0x140ea34ba: mov rcx, rsi
    rcx = v21450;

    // 0x140ea34bd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v18786;

    // 0x140ea34d6: add rdi, rdx
    rdi = v21538;

    // 0x140ea34f5: add r9, r10
    r9 = v21566;

    // 0x140ea34fc: mov r12, r8
    r12 = v21459;

    // 0x140ea34ff: add rdi, r9
    rdi = v21578;

    // 0x140ea3502: sub r10, r9
    r10 = v21566;

    // 0x140ea3509: add r10, rdi
    r10 = v21584;

    // 0x140ea350c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v18801;

    // 0x140ea3533: add r9, rcx
    r9 = v21612;

    // 0x140ea3536: mov rax, r14
    rax = v21626;

    // 0x140ea3539: sub rax, rcx
    rax = t224;

    // 0x140ea353c: mov rbx, rax
    rbx = v21640;

    // 0x140ea353f: mov r8, r13
    r8 = v21049;

    // 0x140ea3542: mov eax, r8d
    rax = t225;

    // 0x140ea354a: and eax, esi
    rax = t226;

    // 0x140ea3552: mov ecx, r8d
    rcx = t227;

    // 0x140ea3555: or ecx, r13d
    rcx = t228;

    // 0x140ea3558: add r13d, r8d
    r13 = t229;

    // 0x140ea355b: and r13d, esi
    r13 = t230;

    // 0x140ea355e: neg ecx
    rcx = t231;

    // 0x140ea3560: lea edi, [r8 + rcx]
    rdi = t232;

    // 0x140ea3564: add edi, 0x1ffff
    rdi = t233;

    // 0x140ea356a: and edi, esi
    rdi = t234;

    // 0x140ea3576: mov rcx, qword ptr [rbp - 0x20]
    rcx = v20690;

    // 0x140ea357e: mov rsi, rbx
    rsi = v21648;

    // 0x140ea3585: add rbx, rcx
    rbx = v21648;

    // 0x140ea358d: add r9, rbx
    r9 = v21630;

    // 0x140ea3590: add rdx, rsi
    rdx = v21732;

    // 0x140ea3593: sub rdx, rbx
    rdx = v21765;

    // 0x140ea359a: add r9, rdx
    r9 = v21757;

    // 0x140ea35a3: seta r12b
    r12 = t235;

    // 0x140ea35ac: seta cl
    rcx = t236;

    // 0x140ea35af: mov rax, qword ptr [rbp - 0x68]
    rax = v19615;

    // 0x140ea35b3: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v19756;

    // 0x140ea35ba: mov r13, qword ptr [rbp - 0xb0]
    r13 = v19994;

    // 0x140ea35c6: mov eax, r12d
    rax = t237;

    // 0x140ea35c9: sub eax, ecx
    rax = t238;

    // 0x140ea35cb: mov r13, rax
    r13 = v21848;

    // 0x140ea35ce: shl r13, 0x19
    r13 = t239;

    // 0x140ea35d2: or rdi, r13
    rdi = t240;

    // 0x140ea35d5: shr r8d, 0x19
    r8 = t241;

    // 0x140ea35d9: add r12d, r8d
    r12 = t242;

    // 0x140ea35e1: seta sil
    rsi = t243;

    // 0x140ea35e8: mov eax, ecx
    rax = t244;

    // 0x140ea35ea: add eax, r8d
    rax = t245;

    // 0x140ea35ed: sete r13b
    r13 = t246;

    // 0x140ea35f1: and r13d, ecx
    r13 = t247;

    // 0x140ea35f4: or r13d, esi
    r13 = t248;

    // 0x140ea35fa: mov r12, qword ptr [rbp - 0x78]
    r12 = v17698;

    // 0x140ea35fe: mov rax, qword ptr [rbp - 0x28]
    rax = v20844;

    // 0x140ea360b: mov rax, qword ptr [rbp - 0x80]
    rax = v21108;

    // 0x140ea3614: mov rax, qword ptr [rbp - 0x40]
    rax = v21184;

    // 0x140ea3620: mov rax, qword ptr [rbp - 0x50]
    rax = v21303;

    // 0x140ea362c: mov rax, qword ptr [rbp - 0x48]
    rax = v21408;

    // 0x140ea3640: sbb r13w, 0
    r13 = t249;

    // 0x140ea3657: and rdi, rax
    rdi = t250;

    // 0x140ea365a: add rdi, qword ptr [rbp - 0x38]
    rdi = t251;

    // 0x140ea365e: neg r13d
    r13 = t252;

    // 0x140ea3661: shl r13, 0x32
    r13 = t253;

    // 0x140ea3665: sub rdi, rbx
    rdi = v22068;

    // 0x140ea3668: add rdi, r13
    rdi = t254;

    // 0x140ea366b: sub r14, rbx
    r14 = v21626;

    // 0x140ea366e: sub rdi, rdx
    rdi = v22100;

    // 0x140ea3671: sub r14, rdx
    r14 = v22108;

    // 0x140ea3674: mov r11, qword ptr [rbp - 0x18]
    r11 = v20574;

    // 0x140ea367c: add r9, rdi
    r9 = v21785;

    // 0x140ea367f: sub r14, rdi
    r14 = v22124;

    // 0x140ea3682: mov r10, qword ptr [rbp - 0x58]
    r10 = v20747;

    // 0x140ea368a: add r14, r9
    r14 = v22138;

    // 0x140ea369f: add rax, qword ptr [rbp - 0x60]
    rax = t255;

    // 0x140ea36b4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v18872;

    // 0x140ea36bc: add rcx, rax
    rcx = v22191;

    // 0x140ea36d1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v20155;

    // 0x140ea36f8: add rcx, r8
    rcx = v22246;

    // 0x140ea3703: sub r8, rcx
    r8 = v22242;

    // 0x140ea3710: add rdx, r8
    rdx = v22268;

    // 0x140ea3718: sub r8, rdx
    r8 = v22260;

    // 0x140ea3725: add rsi, r8
    rsi = v22290;

    // 0x140ea372c: sub r8, rsi
    r8 = v22282;

    // 0x140ea3739: add rdi, r8
    rdi = v22312;

    // 0x140ea3740: sub r8, rdi
    r8 = v22304;

    // 0x140ea3743: mov r9, r8
    r9 = v22326;

    // 0x140ea3750: add r8, r9
    r8 = v22336;

    // 0x140ea3757: add rax, qword ptr [rbp - 0xa0]
    rax = v18734;

    // 0x140ea375e: add rax, rcx
    rax = v22350;

    // 0x140ea3761: add rax, rdx
    rax = v22358;

    // 0x140ea3764: add rax, rsi
    rax = v22366;

    // 0x140ea3767: add rax, rdi
    rax = v22374;

    // 0x140ea376a: add rax, r8
    rax = v22382;

    // 0x140ea3785: pop rbp
    rbp = v16882;

    // 0x140444cd0: mov rsp, r12
    rsp = v21951;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20938;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v21977;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v21990;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v22003;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v22016;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v21528;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v21604;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v22160;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140444ce0: ret
    rsp = 0x7fff001ff360;

    // 0x1403d480c: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x1403d4811;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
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
    *(uint8_t*)0x7fff001fee77 = t263;
    *(uint8_t*)0x7fff001fee76 = t264;
    *(uint8_t*)0x7fff001fee75 = t265;
    *(uint8_t*)0x7fff001fee74 = t266;
    *(uint8_t*)0x7fff001fee73 = t267;
    *(uint8_t*)0x7fff001fee72 = t268;
    *(uint8_t*)0x7fff001fee71 = t269;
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
    *(uint8_t*)0x7fff001fee97 = t270;
    *(uint8_t*)0x7fff001fee96 = t271;
    *(uint8_t*)0x7fff001fee95 = t272;
    *(uint8_t*)0x7fff001fee94 = t273;
    *(uint8_t*)0x7fff001fee93 = t274;
    *(uint8_t*)0x7fff001fee92 = t275;
    *(uint8_t*)0x7fff001fee91 = t276;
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
    *(uint8_t*)0x7fff001feecf = t277;
    *(uint8_t*)0x7fff001feece = t278;
    *(uint8_t*)0x7fff001feecd = t279;
    *(uint8_t*)0x7fff001feecc = t280;
    *(uint8_t*)0x7fff001feecb = t281;
    *(uint8_t*)0x7fff001feeca = t282;
    *(uint8_t*)0x7fff001feec9 = t283;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t291;
    *(uint8_t*)0x7fff001fef2e = t292;
    *(uint8_t*)0x7fff001fef2d = t293;
    *(uint8_t*)0x7fff001fef2c = t294;
    *(uint8_t*)0x7fff001fef2b = t295;
    *(uint8_t*)0x7fff001fef2a = t296;
    *(uint8_t*)0x7fff001fef29 = t297;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t298;
    *(uint8_t*)0x7fff001fef3e = t299;
    *(uint8_t*)0x7fff001fef3d = t300;
    *(uint8_t*)0x7fff001fef3c = t301;
    *(uint8_t*)0x7fff001fef3b = t302;
    *(uint8_t*)0x7fff001fef3a = t303;
    *(uint8_t*)0x7fff001fef39 = t304;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t305;
    *(uint8_t*)0x7fff001fef46 = t306;
    *(uint8_t*)0x7fff001fef45 = t307;
    *(uint8_t*)0x7fff001fef44 = t308;
    *(uint8_t*)0x7fff001fef43 = t309;
    *(uint8_t*)0x7fff001fef42 = t310;
    *(uint8_t*)0x7fff001fef41 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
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
    *(uint8_t*)0x7fff001fef97 = t319;
    *(uint8_t*)0x7fff001fef96 = t320;
    *(uint8_t*)0x7fff001fef95 = t321;
    *(uint8_t*)0x7fff001fef94 = t322;
    *(uint8_t*)0x7fff001fef93 = t323;
    *(uint8_t*)0x7fff001fef92 = t324;
    *(uint8_t*)0x7fff001fef91 = t325;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t326;
    *(uint8_t*)0x7fff001fef9e = t327;
    *(uint8_t*)0x7fff001fef9d = t328;
    *(uint8_t*)0x7fff001fef9c = t329;
    *(uint8_t*)0x7fff001fef9b = t330;
    *(uint8_t*)0x7fff001fef9a = t331;
    *(uint8_t*)0x7fff001fef99 = t332;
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
    *(uint8_t*)0x7fff001fefb7 = t333;
    *(uint8_t*)0x7fff001fefb6 = t334;
    *(uint8_t*)0x7fff001fefb5 = t335;
    *(uint8_t*)0x7fff001fefb4 = t336;
    *(uint8_t*)0x7fff001fefb3 = t337;
    *(uint8_t*)0x7fff001fefb2 = t338;
    *(uint8_t*)0x7fff001fefb1 = t339;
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

    // 0x1403d481b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f47f2c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f47f3d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405629f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140562a0b: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x140562a3b: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v2819;

    // 0x140562a57: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v2859;

    // 0x140562a5e: cmp rax, rdx
    *(bytes<0>*)<sym> = v2841;

    // 0x140562a61: adc edi, esi
    *(bytes<0>*)<sym> = t340;

    // 0x140562a76: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1874cfbd59b3d5ec;

    // 0x140562a79: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x140562a83: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x140562af2: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3002;

    // 0x140562b25: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3051;

    // 0x140562b8e: test rdx, rdx
    *(bytes<0>*)<sym> = v3160;

    // 0x140562b96: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3268;

    // 0x140562bb3: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3294;

    // 0x140562bec: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v3346;

    // 0x140562bfd: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3379;

    // 0x140562c09: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t341;
    *(uint8_t*)0x7fff001fecfe = t342;
    *(uint8_t*)0x7fff001fecfd = t343;
    *(uint8_t*)0x7fff001fecfc = t344;
    *(uint8_t*)0x7fff001fecfb = t345;
    *(uint8_t*)0x7fff001fecfa = t346;
    *(uint8_t*)0x7fff001fecf9 = t347;
    *(uint64_t*)0x7fff001fecf8 = v3392;

    // 0x140562c15: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t348;
    *(uint8_t*)0x7fff001fecf6 = t349;
    *(uint8_t*)0x7fff001fecf5 = t350;
    *(uint8_t*)0x7fff001fecf4 = t351;
    *(uint8_t*)0x7fff001fecf3 = t352;
    *(uint8_t*)0x7fff001fecf2 = t353;
    *(uint8_t*)0x7fff001fecf1 = t354;
    *(uint64_t*)0x7fff001fecf0 = v3405;

    // 0x140562c24: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t355;
    *(uint8_t*)0x7fff001fecee = t356;
    *(uint8_t*)0x7fff001feced = t357;
    *(uint8_t*)0x7fff001fecec = t358;
    *(uint8_t*)0x7fff001feceb = t359;
    *(uint8_t*)0x7fff001fecea = t360;
    *(uint8_t*)0x7fff001fece9 = t361;
    *(uint64_t*)0x7fff001fece8 = v3418;

    // 0x140562c33: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v3431;

    // 0x140562c42: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t362;
    *(uint8_t*)0x7fff001fecce = t363;
    *(uint8_t*)0x7fff001feccd = t364;
    *(uint8_t*)0x7fff001feccc = t365;
    *(uint8_t*)0x7fff001feccb = t366;
    *(uint8_t*)0x7fff001fecca = t367;
    *(uint8_t*)0x7fff001fecc9 = t368;
    *(uint64_t*)0x7fff001fecc8 = v3444;

    // 0x140562cc6: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3465;

    // 0x140562cef: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3561;

    // 0x140562d41: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140562d4e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3758;

    // 0x140562d5c: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3322;

    // 0x140562d79: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3809;

    // 0x140562d90: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3840;

    // 0x140562e1b: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v3945;

    // 0x140562e51: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3994;

    // 0x140562e89: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4128;

    // 0x140562ed1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140562ee1: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4237;

    // 0x140562ef1: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4272;

    // 0x140562f09: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4301;

    // 0x140562f28: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140562f65: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffffff8000007fff;

    // 0x140562f6e: mov dword ptr [rbp - 0x30], ebx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140562fdc: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v4439;

    // 0x140563069: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4716;

    // 0x140563076: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4738;

    // 0x140563095: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4796;

    // 0x1405630c2: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4838;

    // 0x1405630e8: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v4817;

    // 0x140563101: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v4847;

    // 0x14056310d: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140563115: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056314a: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140563155: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140563166: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140563172: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405631e2: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x3f;

    // 0x14056320b: cmp r15w, bx
    *(bytes<0>*)<sym> = 0x1f67;

    // 0x14056321f: cmp r10w, bx
    *(bytes<0>*)<sym> = 0xe132;

    // 0x140563243: test r9w, r9w
    *(bytes<0>*)<sym> = 0x1d;

    // 0x14056325c: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x14056329c: cmp r15w, bx
    *(bytes<0>*)<sym> = 0xffe4;

    // 0x1405632ac: cmp dx, r14w
    *(bytes<0>*)<sym> = 0xfff6;

    // 0x1405632b3: test ax, ax
    *(bytes<0>*)<sym> = 0xa;

    // 0x1405632e3: cmp cx, bx
    *(bytes<0>*)<sym> = 0xff7a;

    // 0x14056330a: cmp dx, r15w
    *(bytes<0>*)<sym> = 0x1b;

    // 0x140563316: cmp dx, di
    *(bytes<0>*)<sym> = 0x22;

    // 0x140563327: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056332e: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140563384: cmp eax, edx
    *(bytes<0>*)<sym> = 0xf6;

    // 0x140563398: cmp r10w, 0x21
    *(bytes<0>*)<sym> = 0x1b0f;

    // 0x1405633a0: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x1b0f;

    // 0x1405633fa: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x800;

    // 0x14056342c: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x800;

    // 0x14056344b: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x3;

    // 0x140563466: cmp cx, dx
    *(bytes<0>*)<sym> = 0x3;

    // 0x14056347d: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405634ba: cmp rax, rcx
    *(bytes<0>*)<sym> = v6557;

    // 0x140563534: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v6714;

    // 0x14056357d: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140563585: cmp dl, al
    *(bytes<0>*)<sym> = 0x1f;

    // 0x1405635a7: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v6851;

    // 0x1405635da: cmp dl, cl
    *(bytes<0>*)<sym> = 0x13;

    // 0x1405635e1: cmp dl, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x14056361e: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0xe390;

    // 0x14056362d: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x20;

    // 0x140563643: test r8d, r8d
    *(bytes<0>*)<sym> = 0x601;

    // 0x14056364d: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405636a3: cmp dx, cx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405636b5: cmp r12w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405636c6: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7361;

    // 0x1405636cd: mov dword ptr [r10 + r9], esi
    *(uint32_t*)0x7fff001fed48 = 0x6cc03c64;

    // 0x1405637b6: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v7627;

    // 0x1405637f6: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v7705;

    // 0x140563817: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v7743;

    // 0x14056382b: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v7514;

    // 0x14056383b: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v7782;

    // 0x1405638c6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x21ea9df2cb0e9519;

    // 0x1405638d0: mov dword ptr [rbp - 0x90], r11d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140563913: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2b1f17f2bdb2bca7;

    // 0x14056391d: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140563966: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x514c61cf3393d0a;

    // 0x140563970: mov dword ptr [rbp - 0xbc], r9d
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140563990: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v8192;

    // 0x1405639a5: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8171;

    // 0x1405639ef: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v8332;

    // 0x1405639ff: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8349;

    // 0x140563ad7: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v8596;

    // 0x140563b21: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8b0f588963c7f701;

    // 0x140563b4f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8752;

    // 0x140563b5d: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v8781;

    // 0x140563bbe: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8895;

    // 0x140563c0a: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v8995;

    // 0x140563c18: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9015;

    // 0x140563d12: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9306;

    // 0x140563d63: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe3342028c9fb4425;

    // 0x140563d94: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v9473;

    // 0x140563dcf: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9573;

    // 0x140563ec3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9897;

    // 0x140563ed1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9917;

    // 0x140563ee4: mov qword ptr [rcx], rax
    *(uint64_t*)0x7fff001fee40 = v9949;

    // 0x140563ee7: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v9939;

    // 0x140564084: cmp rdi, qword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = v10493;

    // 0x14056409a: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
    *(uint64_t*)0x7fff001fee70 = v10249;

    // 0x1405641b7: cmp r10, r9
    *(bytes<0>*)<sym> = v10869;

    // 0x1405641be: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t383;
    *(uint8_t*)0x7fff001fef2e = t384;
    *(uint8_t*)0x7fff001fef2d = t385;
    *(uint8_t*)0x7fff001fef2c = t386;
    *(uint8_t*)0x7fff001fef2b = t387;
    *(uint8_t*)0x7fff001fef2a = t388;
    *(uint8_t*)0x7fff001fef29 = t389;
    *(uint64_t*)0x7fff001fef28 = v10479;

    // 0x1405641c5: cmp r9, r8
    *(bytes<0>*)<sym> = v10871;

    // 0x1405641cb: mov qword ptr [r13 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v10859;

    // 0x140564295: mov qword ptr [r13 + 0x128], rdx
    *(uint64_t*)0x7fff001fef68 = v11187;

    // 0x140564351: mov qword ptr [rax + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
    *(uint64_t*)0x7fff001fefb0 = v11437;

    // 0x14056447c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11798;

    // 0x1423b1a98: push rbp
    *(uint8_t*)0x7fff001fee37 = t397;
    *(uint8_t*)0x7fff001fee36 = t398;
    *(uint8_t*)0x7fff001fee35 = t399;
    *(uint8_t*)0x7fff001fee34 = t400;
    *(uint8_t*)0x7fff001fee33 = t401;
    *(uint8_t*)0x7fff001fee32 = t402;
    *(uint8_t*)0x7fff001fee31 = t403;
    *(uint64_t*)0x7fff001fee30 = v12037;

    // 0x1423b1aa7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc9;
    *(uint8_t*)0x7fff001feda6 = 0xec;
    *(uint8_t*)0x7fff001feda5 = 0x34;
    *(uint8_t*)0x7fff001feda4 = 0x7b;
    *(uint8_t*)0x7fff001feda3 = 0xb2;
    *(uint8_t*)0x7fff001feda2 = 0x8f;
    *(uint8_t*)0x7fff001feda1 = 0xc0;
    *(uint64_t*)0x7fff001feda0 = v12064;

    // 0x1423b1abe: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v12079;

    // 0x1423b1ae4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc58097be880ce871;

    // 0x1423b1ae7: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1423b1af7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc58097be880ce872;

    // 0x1423b1b2e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb4711907871d8ad4;

    // 0x1423b1b38: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12186;

    // 0x1423b1ba8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = t407;
    *(uint8_t*)0x7fff001fee03 = t408;
    *(uint8_t*)0x7fff001fee02 = t409;
    *(uint8_t*)0x7fff001fee01 = t410;
    *(uint64_t*)0x7fff001fee00 = v12321;

    // 0x1423b1bb8: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t411;
    *(uint8_t*)0x7fff001fed1e = t412;
    *(uint8_t*)0x7fff001fed1d = t413;
    *(uint8_t*)0x7fff001fed1c = t414;
    *(uint8_t*)0x7fff001fed1b = t415;
    *(uint8_t*)0x7fff001fed1a = t416;
    *(uint8_t*)0x7fff001fed19 = t417;
    *(uint64_t*)0x7fff001fed18 = v12346;

    // 0x1423b1bc4: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v12359;

    // 0x1423b1bcd: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t418;
    *(uint8_t*)0x7fff001fedf6 = t419;
    *(uint8_t*)0x7fff001fedf5 = t420;
    *(uint8_t*)0x7fff001fedf4 = t421;
    *(uint8_t*)0x7fff001fedf3 = t422;
    *(uint8_t*)0x7fff001fedf2 = t423;
    *(uint8_t*)0x7fff001fedf1 = t424;
    *(uint64_t*)0x7fff001fedf0 = v12372;

    // 0x1423b1bd9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t425;
    *(uint8_t*)0x7fff001fee1e = t426;
    *(uint8_t*)0x7fff001fee1d = t427;
    *(uint8_t*)0x7fff001fee1c = t428;
    *(uint8_t*)0x7fff001fee1b = t429;
    *(uint8_t*)0x7fff001fee1a = t430;
    *(uint8_t*)0x7fff001fee19 = t431;
    *(uint64_t*)0x7fff001fee18 = v12385;

    // 0x1423b1be5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12398;

    // 0x1423b1bf4: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12411;

    // 0x1423b1c03: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12424;

    // 0x1423b1c12: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t432;
    *(uint8_t*)0x7fff001fece6 = t433;
    *(uint8_t*)0x7fff001fece5 = t434;
    *(uint8_t*)0x7fff001fece4 = t435;
    *(uint8_t*)0x7fff001fece3 = t436;
    *(uint8_t*)0x7fff001fece2 = t437;
    *(uint8_t*)0x7fff001fece1 = t438;
    *(uint64_t*)0x7fff001fece0 = v12437;

    // 0x1423b1c29: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t439;
    *(uint8_t*)0x7fff001fecde = t440;
    *(uint8_t*)0x7fff001fecdd = t441;
    *(uint8_t*)0x7fff001fecdc = t442;
    *(uint8_t*)0x7fff001fecdb = t443;
    *(uint8_t*)0x7fff001fecda = t444;
    *(uint8_t*)0x7fff001fecd9 = t445;
    *(uint64_t*)0x7fff001fecd8 = v12452;

    // 0x1423b1c38: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12465;

    // 0x1423b1c47: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t446;
    *(uint8_t*)0x7fff001fecce = t447;
    *(uint8_t*)0x7fff001feccd = t448;
    *(uint8_t*)0x7fff001feccc = t449;
    *(uint8_t*)0x7fff001feccb = t450;
    *(uint8_t*)0x7fff001fecca = t451;
    *(uint8_t*)0x7fff001fecc9 = t452;
    *(uint64_t*)0x7fff001fecc8 = v12478;

    // 0x1423b1c4e: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v11806;

    // 0x1423b1c67: mov qword ptr [r8 + rdx], rdi
    *(uint64_t*)0x7fff001ff2f8 = v12338;

    // 0x1423b1cdc: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12621;

    // 0x1423b1d1b: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12685;

    // 0x1423b1d5a: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12749;

    // 0x1423b1dc3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v12856;

    // 0x1423b1df1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v12916;

    // 0x1423b1e1f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v12976;

    // 0x1423b1e4a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x56;
    *(uint8_t*)0x7fff001fed26 = 0xdc;
    *(uint8_t*)0x7fff001fed25 = 0xaf;
    *(uint8_t*)0x7fff001fed24 = 0x3b;
    *(uint8_t*)0x7fff001fed23 = 0xa9;
    *(uint8_t*)0x7fff001fed22 = 0xed;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v13034;

    // 0x1423b1f05: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13097;

    // 0x1423b1f80: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x81fe3072f18341e5;

    // 0x1423b201b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x3a;
    *(uint8_t*)0x7fff001fed3e = 0x7a;
    *(uint8_t*)0x7fff001fed3d = 0x97;
    *(uint8_t*)0x7fff001fed3c = 0x30;
    *(uint8_t*)0x7fff001fed3b = 0xeb;
    *(uint8_t*)0x7fff001fed3a = 0x95;
    *(uint8_t*)0x7fff001fed39 = 0x56;
    *(uint64_t*)0x7fff001fed38 = v13574;

    // 0x1423b2039: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x88;
    *(uint8_t*)0x7fff001fed46 = 0x54;
    *(uint8_t*)0x7fff001fed45 = 0xbe;
    *(uint8_t*)0x7fff001fed44 = 0xcf;
    *(uint8_t*)0x7fff001fed43 = 0x74;
    *(uint8_t*)0x7fff001fed42 = 0x3e;
    *(uint8_t*)0x7fff001fed41 = 0x76;
    *(uint64_t*)0x7fff001fed40 = v13612;

    // 0x1423b2046: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12136;

    // 0x1423b204f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13645;

    // 0x1423b20b2: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x88;
    *(uint8_t*)0x7fff001fed4e = 0x38;
    *(uint8_t*)0x7fff001fed4d = 0xc9;
    *(uint8_t*)0x7fff001fed4c = 0x4e;
    *(uint8_t*)0x7fff001fed4b = 0xac;
    *(uint8_t*)0x7fff001fed4a = 0x44;
    *(uint8_t*)0x7fff001fed49 = 0x2a;
    *(uint64_t*)0x7fff001fed48 = v13768;

    // 0x1423b20eb: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x64;
    *(uint8_t*)0x7fff001fed36 = 0xea;
    *(uint8_t*)0x7fff001fed35 = 0xc7;
    *(uint8_t*)0x7fff001fed34 = 0x36;
    *(uint8_t*)0x7fff001fed33 = 0x1a;
    *(uint8_t*)0x7fff001fed32 = 0x81;
    *(uint8_t*)0x7fff001fed31 = 0xc3;
    *(uint64_t*)0x7fff001fed30 = v13839;

    // 0x1423b20fc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xc9;
    *(uint8_t*)0x7fff001fed9e = 0xec;
    *(uint8_t*)0x7fff001fed9d = 0x34;
    *(uint8_t*)0x7fff001fed9c = 0x7b;
    *(uint8_t*)0x7fff001fed9b = 0xb2;
    *(uint8_t*)0x7fff001fed9a = 0x8f;
    *(uint8_t*)0x7fff001fed99 = 0xc0;
    *(uint64_t*)0x7fff001fed98 = v13859;

    // 0x1423b2121: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13908;

    // 0x1423b2181: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14030;

    // 0x1423b2188: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x24;
    *(uint8_t*)0x7fff001fed66 = 0x88;
    *(uint8_t*)0x7fff001fed65 = 0x26;
    *(uint8_t*)0x7fff001fed64 = 0x4;
    *(uint8_t*)0x7fff001fed63 = 0xc3;
    *(uint8_t*)0x7fff001fed62 = 0xcc;
    *(uint8_t*)0x7fff001fed61 = 0xd9;
    *(uint64_t*)0x7fff001fed60 = v12092;

    // 0x1423b21ac: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14085;

    // 0x1423b21c6: cmp rdx, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x1423b21d0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14128;

    // 0x1423b2210: cmp r9, rcx
    *(bytes<0>*)<sym> = t454;

    // 0x1423b2217: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t455;
    *(uint8_t*)0x7fff001fee2f = t455;

    // 0x1423b2228: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v12502;

    // 0x1423b224b: mov edx, r10d
    *(bytes<0>*)<sym> = t463;

    // 0x1423b2263: cmp r9, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x1423b226a: mov edi, esi
    *(bytes<0>*)<sym> = t465;

    // 0x1423b226c: mov dword ptr [rbp - 0x4c], esi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = t466;
    *(uint32_t*)0x7fff001fede4 = t465;

    // 0x1423b22b6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14418;

    // 0x1423b22cd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4d3136947bac8f92;

    // 0x1423b23c7: mov dword ptr [rbp - 0x48], r9d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t467;

    // 0x1423b23fb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14787;

    // 0x1423b2491: mov dword ptr [rbp - 0x44], r15d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1423b249b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14972;

    // 0x1423b24e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b24fd: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15089;

    // 0x1423b2516: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15106;

    // 0x1423b252c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15123;

    // 0x1423b2560: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xb7;
    *(uint8_t*)0x7fff001fed86 = 0x44;
    *(uint8_t*)0x7fff001fed85 = 0xca;
    *(uint8_t*)0x7fff001fed84 = 0x24;
    *(uint8_t*)0x7fff001fed83 = 0x4;
    *(uint8_t*)0x7fff001fed82 = 0xd4;
    *(uint8_t*)0x7fff001fed81 = 0x96;
    *(uint64_t*)0x7fff001fed80 = v15187;

    // 0x1423b25b5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x42;
    *(uint8_t*)0x7fff001fee26 = 0xea;
    *(uint8_t*)0x7fff001fee25 = 0xb4;
    *(uint8_t*)0x7fff001fee24 = 0xb8;
    *(uint8_t*)0x7fff001fee23 = 0x39;
    *(uint8_t*)0x7fff001fee22 = 0x48;
    *(uint8_t*)0x7fff001fee21 = 0xa;
    *(uint64_t*)0x7fff001fee20 = v15304;

    // 0x1423b25e2: and esi, eax
    *(bytes<0>*)<sym> = t468;

    // 0x1423b2602: cmp rdx, r8
    *(bytes<0>*)<sym> = t469;

    // 0x1423b2605: adc eax, r9d
    *(bytes<0>*)<sym> = t470;

    // 0x1423b260b: cmp rdx, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x1423b260e: sbb eax, esi
    *(bytes<0>*)<sym> = t472;

    // 0x1423b2666: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15548;

    // 0x1423b26f3: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15738;

    // 0x1423b270e: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15251;

    // 0x1423b271f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15809;

    // 0x1423b2738: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15844;

    // 0x1423b275f: mov esi, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t465;

    // 0x1423b2784: mov r13d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t467;

    // 0x1423b2819: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = 0x42;
    *(uint8_t*)0x7fff001fee46 = 0xea;
    *(uint8_t*)0x7fff001fee45 = 0xb4;
    *(uint8_t*)0x7fff001fee44 = 0xb8;
    *(uint8_t*)0x7fff001fee43 = 0x39;
    *(uint8_t*)0x7fff001fee42 = 0x48;
    *(uint8_t*)0x7fff001fee41 = 0xa;
    *(uint64_t*)0x7fff001fee40 = v16063;

    // 0x1423b281d: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v15587;

    // 0x1423b2821: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v15607;

    // 0x1423b2829: mov qword ptr [r13 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v16098;

    // 0x1423b2831: mov qword ptr [r13 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v16111;

    // 0x1423b2839: mov qword ptr [r13 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v16124;

    // 0x1423b2840: mov qword ptr [r13 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v15998;

    // 0x1423b2847: mov qword ptr [r13 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v16006;

    // 0x1423b2895: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v16226;

    // 0x1423b28b1: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v16261;

    // 0x1423b28d0: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v16296;

    // 0x1423b28f3: mov qword ptr [r13 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v16327;

    // 0x1423b2912: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v16362;

    // 0x1423b292e: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v16397;

    // 0x1423b29ab: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v16538;

    // 0x1423b2a04: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v16638;

    // 0x1423b2a26: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0xfb;
    *(uint64_t*)0x7fff001fefe8 = v16669;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v16886;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t487;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff317 = v2644;
    *(uint8_t*)0x7fff001ff316 = v2645;
    *(uint8_t*)0x7fff001ff315 = v2646;
    *(uint8_t*)0x7fff001ff314 = v2647;
    *(uint8_t*)0x7fff001ff313 = v2648;
    *(uint8_t*)0x7fff001ff312 = v2649;
    *(uint8_t*)0x7fff001ff311 = v2650;
    *(uint8_t*)0x7fff001ff310 = v2651;
    *(uint8_t*)0x7fff001ff30f = v11448;
    *(uint8_t*)0x7fff001ff30e = v11449;
    *(uint8_t*)0x7fff001ff30d = v11450;
    *(uint8_t*)0x7fff001ff30c = v11451;
    *(uint8_t*)0x7fff001ff30b = v11452;
    *(uint8_t*)0x7fff001ff30a = v11453;
    *(uint8_t*)0x7fff001ff309 = v11454;
    *(uint128_t*)0x7fff001ff308 = v16972;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint8_t*)0x7fff001ff2d0 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t488;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2a7 = v2494;
    *(uint8_t*)0x7fff001ff2a6 = v2495;
    *(uint8_t*)0x7fff001ff2a5 = v2496;
    *(uint8_t*)0x7fff001ff2a4 = v2497;
    *(uint8_t*)0x7fff001ff2a3 = v2498;
    *(uint8_t*)0x7fff001ff2a2 = v2499;
    *(uint8_t*)0x7fff001ff2a1 = v2500;
    *(uint8_t*)0x7fff001ff2a0 = v2501;
    *(uint8_t*)0x7fff001ff29f = v2483;
    *(uint8_t*)0x7fff001ff29e = v2484;
    *(uint8_t*)0x7fff001ff29d = v2485;
    *(uint8_t*)0x7fff001ff29c = v2486;
    *(uint8_t*)0x7fff001ff29b = v2487;
    *(uint8_t*)0x7fff001ff29a = v2488;
    *(uint8_t*)0x7fff001ff299 = v2489;
    *(uint128_t*)0x7fff001ff298 = v17183;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t489;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff287 = v10917;
    *(uint8_t*)0x7fff001ff286 = v10918;
    *(uint8_t*)0x7fff001ff285 = v10919;
    *(uint8_t*)0x7fff001ff284 = v10920;
    *(uint8_t*)0x7fff001ff283 = v10921;
    *(uint8_t*)0x7fff001ff282 = v10922;
    *(uint8_t*)0x7fff001ff281 = v10923;
    *(uint8_t*)0x7fff001ff27f = v16149;
    *(uint8_t*)0x7fff001ff27e = v16150;
    *(uint8_t*)0x7fff001ff27d = v16151;
    *(uint8_t*)0x7fff001ff27c = v16152;
    *(uint8_t*)0x7fff001ff27b = v16153;
    *(uint8_t*)0x7fff001ff27a = v16154;
    *(uint8_t*)0x7fff001ff279 = v16155;
    *(uint128_t*)0x7fff001ff278 = v17244;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x1;
    *(uint8_t*)0x7fff001ff25b = 0x40;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x3d;
    *(uint128_t*)0x7fff001ff258 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x7f;
    *(uint8_t*)0x7fff001ff244 = 0xff;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x1f;
    *(uint8_t*)0x7fff001ff241 = 0xf0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x2;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint8_t*)0x7fff001ff210 = 0x0;
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint128_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t490;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v2143;
    *(uint8_t*)0x7fff001ff1d6 = v2144;
    *(uint8_t*)0x7fff001ff1d5 = v2145;
    *(uint8_t*)0x7fff001ff1d4 = v2146;
    *(uint8_t*)0x7fff001ff1d3 = v2147;
    *(uint8_t*)0x7fff001ff1d2 = v2148;
    *(uint8_t*)0x7fff001ff1d1 = v2149;
    *(uint8_t*)0x7fff001ff1d0 = v2150;
    *(uint8_t*)0x7fff001ff1cf = v16088;
    *(uint8_t*)0x7fff001ff1ce = v16089;
    *(uint8_t*)0x7fff001ff1cd = v16090;
    *(uint8_t*)0x7fff001ff1cc = v16091;
    *(uint8_t*)0x7fff001ff1cb = v16092;
    *(uint8_t*)0x7fff001ff1ca = v16093;
    *(uint8_t*)0x7fff001ff1c9 = v16094;
    *(uint128_t*)0x7fff001ff1c8 = v17575;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t491;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1a7 = v16077;
    *(uint8_t*)0x7fff001ff1a6 = v16078;
    *(uint8_t*)0x7fff001ff1a5 = v16079;
    *(uint8_t*)0x7fff001ff1a4 = v16080;
    *(uint8_t*)0x7fff001ff1a3 = v16081;
    *(uint8_t*)0x7fff001ff1a2 = v16082;
    *(uint8_t*)0x7fff001ff1a1 = v16083;
    *(uint8_t*)0x7fff001ff19f = v16066;
    *(uint8_t*)0x7fff001ff19e = v16067;
    *(uint8_t*)0x7fff001ff19d = v16068;
    *(uint8_t*)0x7fff001ff19c = v16069;
    *(uint8_t*)0x7fff001ff19b = v16070;
    *(uint8_t*)0x7fff001ff19a = v16071;
    *(uint8_t*)0x7fff001ff199 = v16072;
    *(uint128_t*)0x7fff001ff198 = v17666;

    // 0x1413decb4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff198 = v17721;

    // 0x1413decc5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff33f = 0x27;
    *(uint8_t*)0x7fff001ff33e = 0x9;
    *(uint8_t*)0x7fff001ff33d = 0x4;
    *(uint8_t*)0x7fff001ff33c = 0xf6;
    *(uint8_t*)0x7fff001ff33b = 0x23;
    *(uint8_t*)0x7fff001ff33a = 0x7;
    *(uint8_t*)0x7fff001ff339 = 0x64;
    *(uint64_t*)0x7fff001ff338 = v17742;

    // 0x140ea2878: push rbp
    *(uint8_t*)0x7fff001ff187 = t492;
    *(uint8_t*)0x7fff001ff186 = t493;
    *(uint8_t*)0x7fff001ff185 = t494;
    *(uint8_t*)0x7fff001ff184 = t495;
    *(uint8_t*)0x7fff001ff183 = t496;
    *(uint8_t*)0x7fff001ff182 = t497;
    *(uint8_t*)0x7fff001ff181 = t498;
    *(uint64_t*)0x7fff001ff180 = v16882;

    // 0x140ea288b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001ff178 = v17803;

    // 0x140ea2897: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001ff0f7 = 0x27;
    *(uint8_t*)0x7fff001ff0f6 = 0x9;
    *(uint8_t*)0x7fff001ff0f5 = 0x4;
    *(uint8_t*)0x7fff001ff0f4 = 0xf6;
    *(uint8_t*)0x7fff001ff0f3 = 0x23;
    *(uint8_t*)0x7fff001ff0f2 = 0x7;
    *(uint8_t*)0x7fff001ff0f1 = 0x64;
    *(uint64_t*)0x7fff001ff0f0 = v17816;

    // 0x140ea28b7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbf9fa96ffb62a3b3;

    // 0x140ea28bd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001ff140 = v17858;

    // 0x140ea28cd: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbf9fa96ffb62a3b4;

    // 0x140ea28e2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfa62d211d6ee94ee;

    // 0x140ea28ea: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001ff150 = 0x0;

    // 0x140ea28ff: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfa62d211d6ee94ed;

    // 0x140ea297f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001ff148 = v17942;

    // 0x140ea29a8: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001ff158 = v18027;

    // 0x140ea2a04: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001ff108 = v18232;

    // 0x140ea2a0c: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001ff110 = v18245;

    // 0x140ea2a20: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001ff107 = t499;
    *(uint8_t*)0x7fff001ff106 = t500;
    *(uint8_t*)0x7fff001ff105 = t501;
    *(uint8_t*)0x7fff001ff104 = t502;
    *(uint8_t*)0x7fff001ff103 = t503;
    *(uint8_t*)0x7fff001ff102 = t504;
    *(uint8_t*)0x7fff001ff101 = t505;
    *(uint64_t*)0x7fff001ff100 = v18278;

    // 0x140ea2a96: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001ff167 = t506;
    *(uint8_t*)0x7fff001ff166 = t507;
    *(uint8_t*)0x7fff001ff165 = t508;
    *(uint8_t*)0x7fff001ff164 = t509;
    *(uint8_t*)0x7fff001ff163 = t510;
    *(uint8_t*)0x7fff001ff162 = t511;
    *(uint8_t*)0x7fff001ff161 = t512;
    *(uint64_t*)0x7fff001ff160 = v18301;

    // 0x140ea2af1: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v18516;

    // 0x140ea2b08: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001ff118 = v18230;

    // 0x140ea2b0c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001ff16f = t513;
    *(uint8_t*)0x7fff001ff16e = t514;
    *(uint8_t*)0x7fff001ff16d = t515;
    *(uint8_t*)0x7fff001ff16c = t516;
    *(uint8_t*)0x7fff001ff16b = t517;
    *(uint8_t*)0x7fff001ff16a = t518;
    *(uint8_t*)0x7fff001ff169 = t519;
    *(uint64_t*)0x7fff001ff168 = v18350;

    // 0x140ea2b2c: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v18608;

    // 0x140ea2b46: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v18637;

    // 0x140ea2b60: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v18666;

    // 0x140ea2b71: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001ff0ef = 0xb;
    *(uint8_t*)0x7fff001ff0ee = 0x6d;
    *(uint8_t*)0x7fff001ff0ed = 0x1e;
    *(uint8_t*)0x7fff001ff0ec = 0xed;
    *(uint8_t*)0x7fff001ff0eb = 0x89;
    *(uint8_t*)0x7fff001ff0ea = 0xcd;
    *(uint8_t*)0x7fff001ff0e9 = 0x84;
    *(uint64_t*)0x7fff001ff0e8 = v18693;

    // 0x140ea2b7d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001ff0c7 = t520;
    *(uint8_t*)0x7fff001ff0c6 = t521;
    *(uint8_t*)0x7fff001ff0c5 = t522;
    *(uint8_t*)0x7fff001ff0c4 = t523;
    *(uint8_t*)0x7fff001ff0c3 = t524;
    *(uint8_t*)0x7fff001ff0c2 = t525;
    *(uint8_t*)0x7fff001ff0c1 = t526;
    *(uint64_t*)0x7fff001ff0c0 = v18706;

    // 0x140ea2b89: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001ff120 = v18719;

    // 0x140ea2b9d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x1;
    *(uint8_t*)0x7fff001ff0e3 = 0x40;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x3d;
    *(uint64_t*)0x7fff001ff0e0 = v18734;

    // 0x140ea2bac: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001ff137 = t527;
    *(uint8_t*)0x7fff001ff136 = t528;
    *(uint8_t*)0x7fff001ff135 = t529;
    *(uint8_t*)0x7fff001ff134 = t530;
    *(uint8_t*)0x7fff001ff133 = t531;
    *(uint8_t*)0x7fff001ff132 = t532;
    *(uint8_t*)0x7fff001ff131 = t533;
    *(uint64_t*)0x7fff001ff130 = v18747;

    // 0x140ea2bb8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001ff138 = v18760;

    // 0x140ea2bc4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001ff09f = t534;
    *(uint8_t*)0x7fff001ff09e = t535;
    *(uint8_t*)0x7fff001ff09d = t536;
    *(uint8_t*)0x7fff001ff09c = t537;
    *(uint8_t*)0x7fff001ff09b = t538;
    *(uint8_t*)0x7fff001ff09a = t539;
    *(uint8_t*)0x7fff001ff099 = t540;
    *(uint64_t*)0x7fff001ff098 = v18773;

    // 0x140ea2bd3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v18786;

    // 0x140ea2bea: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001ff06f = t541;
    *(uint8_t*)0x7fff001ff06e = t542;
    *(uint8_t*)0x7fff001ff06d = t543;
    *(uint8_t*)0x7fff001ff06c = t544;
    *(uint8_t*)0x7fff001ff06b = t545;
    *(uint8_t*)0x7fff001ff06a = t546;
    *(uint8_t*)0x7fff001ff069 = t547;
    *(uint64_t*)0x7fff001ff068 = v18801;

    // 0x140ea2bf9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v18814;

    // 0x140ea2c3e: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint64_t*)0x7fff001ff170 = v18872;

    // 0x140ea2c4d: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v18899;

    // 0x140ea2c58: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint64_t*)0x7fff001ff178 = v18917;

    // 0x140ea2c6a: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001ff0b7 = t548;
    *(uint8_t*)0x7fff001ff0b6 = t549;
    *(uint8_t*)0x7fff001ff0b5 = t550;
    *(uint8_t*)0x7fff001ff0b4 = t551;
    *(uint8_t*)0x7fff001ff0b3 = t552;
    *(uint8_t*)0x7fff001ff0b2 = t553;
    *(uint8_t*)0x7fff001ff0b1 = t554;
    *(uint64_t*)0x7fff001ff0b0 = v18941;

    // 0x140ea2c97: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v18978;

    // 0x140ea2ca1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001ff117 = t555;
    *(uint8_t*)0x7fff001ff116 = t556;
    *(uint8_t*)0x7fff001ff115 = t557;
    *(uint8_t*)0x7fff001ff114 = t558;
    *(uint8_t*)0x7fff001ff113 = t559;
    *(uint8_t*)0x7fff001ff112 = t560;
    *(uint8_t*)0x7fff001ff111 = t561;
    *(uint64_t*)0x7fff001ff110 = v18993;

    // 0x140ea2ca8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001ff0a7 = t562;
    *(uint8_t*)0x7fff001ff0a6 = t563;
    *(uint8_t*)0x7fff001ff0a5 = t564;
    *(uint8_t*)0x7fff001ff0a4 = t565;
    *(uint8_t*)0x7fff001ff0a3 = t566;
    *(uint8_t*)0x7fff001ff0a2 = t567;
    *(uint8_t*)0x7fff001ff0a1 = t568;
    *(uint64_t*)0x7fff001ff0a0 = v19012;

    // 0x140ea2cb6: cmp r8, r10
    *(bytes<0>*)<sym> = v18852;

    // 0x140ea2d2f: cmp r13d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140ea2d3a: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea2d73: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x724e4561ff3bf6f6;

    // 0x140ea2d84: mov dword ptr [rdi + r10], eax
    *(uint32_t*)0x7fff001ff060 = 0x0;

    // 0x140ea2d99: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001ff128 = v19340;

    // 0x140ea2dcb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x7f;
    *(uint8_t*)0x7fff001ff0dc = 0xff;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x1f;
    *(uint8_t*)0x7fff001ff0d9 = 0xf0;
    *(uint64_t*)0x7fff001ff0d8 = v19400;

    // 0x140ea2de9: cmp eax, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea2df2: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x7f;
    *(uint8_t*)0x7fff001ff10c = 0xff;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x1f;
    *(uint8_t*)0x7fff001ff109 = 0xf1;
    *(uint64_t*)0x7fff001ff108 = v17698;

    // 0x140ea2e06: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea2e62: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x7f;
    *(uint8_t*)0x7fff001ff11c = 0xff;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x1f;
    *(uint8_t*)0x7fff001ff119 = 0xf0;
    *(uint64_t*)0x7fff001ff118 = v19615;

    // 0x140ea2eea: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001ff0bf = 0xa0;
    *(uint8_t*)0x7fff001ff0be = 0x85;
    *(uint8_t*)0x7fff001ff0bd = 0x5e;
    *(uint8_t*)0x7fff001ff0bc = 0xca;
    *(uint8_t*)0x7fff001ff0bb = 0x26;
    *(uint8_t*)0x7fff001ff0ba = 0xd0;
    *(uint8_t*)0x7fff001ff0b9 = 0xdf;
    *(uint64_t*)0x7fff001ff0b8 = v19756;

    // 0x140ea2fb7: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v19994;

    // 0x140ea3002: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2d7be496155b3b74;

    // 0x140ea3039: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint64_t*)0x7fff001ff150 = v20155;

    // 0x140ea30a8: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001ff127 = t569;
    *(uint8_t*)0x7fff001ff126 = t570;
    *(uint8_t*)0x7fff001ff125 = t571;
    *(uint8_t*)0x7fff001ff124 = t572;
    *(uint8_t*)0x7fff001ff123 = t573;
    *(uint8_t*)0x7fff001ff122 = t574;
    *(uint8_t*)0x7fff001ff121 = t575;
    *(uint64_t*)0x7fff001ff120 = v20294;

    // 0x140ea319f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint64_t*)0x7fff001ff168 = v20574;

    // 0x140ea31eb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf54c90fe0cddff19;

    // 0x140ea320b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint64_t*)0x7fff001ff160 = v20690;

    // 0x140ea327e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff15f = 0xe9;
    *(uint8_t*)0x7fff001ff15e = 0x82;
    *(uint8_t*)0x7fff001ff15d = 0x4d;
    *(uint8_t*)0x7fff001ff15c = 0xe0;
    *(uint8_t*)0x7fff001ff15b = 0xec;
    *(uint8_t*)0x7fff001ff15a = 0xb3;
    *(uint8_t*)0x7fff001ff159 = 0xc7;
    *(uint64_t*)0x7fff001ff158 = v20844;

    // 0x140ea3357: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001ff107 = t576;
    *(uint8_t*)0x7fff001ff106 = t577;
    *(uint8_t*)0x7fff001ff105 = t578;
    *(uint8_t*)0x7fff001ff104 = t579;
    *(uint8_t*)0x7fff001ff103 = t580;
    *(uint8_t*)0x7fff001ff102 = t581;
    *(uint8_t*)0x7fff001ff101 = t582;
    *(uint64_t*)0x7fff001ff100 = v21108;

    // 0x140ea33a0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint64_t*)0x7fff001ff140 = v21184;

    // 0x140ea3403: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v20747;

    // 0x140ea340a: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001ff137 = t583;
    *(uint8_t*)0x7fff001ff136 = t584;
    *(uint8_t*)0x7fff001ff135 = t585;
    *(uint8_t*)0x7fff001ff134 = t586;
    *(uint8_t*)0x7fff001ff133 = t587;
    *(uint8_t*)0x7fff001ff132 = t588;
    *(uint8_t*)0x7fff001ff131 = t589;
    *(uint64_t*)0x7fff001ff130 = v21303;

    // 0x140ea346c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v21408;

    // 0x140ea3542: mov eax, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x140ea354a: and eax, esi
    *(bytes<0>*)<sym> = t591;

    // 0x140ea3552: mov ecx, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x140ea3555: or ecx, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x140ea3558: add r13d, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x140ea355b: and r13d, esi
    *(bytes<0>*)<sym> = t594;

    // 0x140ea355e: neg ecx
    *(bytes<0>*)<sym> = t595;

    // 0x140ea3560: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x140ea3564: add edi, 0x1ffff
    *(bytes<0>*)<sym> = t597;

    // 0x140ea356a: and edi, esi
    *(bytes<0>*)<sym> = t598;

    // 0x140ea3581: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001ff14f = t599;
    *(uint8_t*)0x7fff001ff14e = t600;
    *(uint8_t*)0x7fff001ff14d = t601;
    *(uint8_t*)0x7fff001ff14c = t602;
    *(uint8_t*)0x7fff001ff14b = t603;
    *(uint8_t*)0x7fff001ff14a = t604;
    *(uint8_t*)0x7fff001ff149 = t605;
    *(uint64_t*)0x7fff001ff148 = v21648;

    // 0x140ea35a0: cmp eax, r13d
    *(bytes<0>*)<sym> = t606;

    // 0x140ea35a9: cmp edi, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x140ea35c1: mov qword ptr [r13 + rax], rsi
    *(uint8_t*)0x7fff001ff067 = 0xa0;
    *(uint8_t*)0x7fff001ff066 = 0x85;
    *(uint8_t*)0x7fff001ff065 = 0x5e;
    *(uint8_t*)0x7fff001ff064 = 0xca;
    *(uint8_t*)0x7fff001ff063 = 0x26;
    *(uint8_t*)0x7fff001ff062 = 0xd0;
    *(uint8_t*)0x7fff001ff061 = 0xdf;
    *(uint64_t*)0x7fff001ff060 = v21829;

    // 0x140ea35c6: mov eax, r12d
    *(bytes<0>*)<sym> = t608;

    // 0x140ea35c9: sub eax, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x140ea35d5: shr r8d, 0x19
    *(bytes<0>*)<sym> = t610;

    // 0x140ea35d9: add r12d, r8d
    *(bytes<0>*)<sym> = t611;

    // 0x140ea35de: cmp eax, r12d
    *(bytes<0>*)<sym> = t612;

    // 0x140ea35e8: mov eax, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x140ea35ea: add eax, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x140ea35f1: and r13d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x140ea35f4: or r13d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x140ea35f7: cmp r12d, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x140ea3602: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001ff19f = 0xe9;
    *(uint8_t*)0x7fff001ff19e = 0x82;
    *(uint8_t*)0x7fff001ff19d = 0x4d;
    *(uint8_t*)0x7fff001ff19c = 0xe0;
    *(uint8_t*)0x7fff001ff19b = 0xec;
    *(uint8_t*)0x7fff001ff19a = 0xb3;
    *(uint8_t*)0x7fff001ff199 = 0xc7;
    *(uint64_t*)0x7fff001ff198 = v21953;

    // 0x140ea3606: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001ff1a7 = t618;
    *(uint8_t*)0x7fff001ff1a6 = t619;
    *(uint8_t*)0x7fff001ff1a5 = t620;
    *(uint8_t*)0x7fff001ff1a4 = t621;
    *(uint8_t*)0x7fff001ff1a3 = t622;
    *(uint8_t*)0x7fff001ff1a2 = t623;
    *(uint8_t*)0x7fff001ff1a1 = t624;
    *(uint64_t*)0x7fff001ff1a0 = v20938;

    // 0x140ea360f: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001ff1cf = t625;
    *(uint8_t*)0x7fff001ff1ce = t626;
    *(uint8_t*)0x7fff001ff1cd = t627;
    *(uint8_t*)0x7fff001ff1cc = t628;
    *(uint8_t*)0x7fff001ff1cb = t629;
    *(uint8_t*)0x7fff001ff1ca = t630;
    *(uint8_t*)0x7fff001ff1c9 = t631;
    *(uint64_t*)0x7fff001ff1c8 = v21977;

    // 0x140ea3618: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint64_t*)0x7fff001ff220 = v21990;

    // 0x140ea3624: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001ff287 = t632;
    *(uint8_t*)0x7fff001ff286 = t633;
    *(uint8_t*)0x7fff001ff285 = t634;
    *(uint8_t*)0x7fff001ff284 = t635;
    *(uint8_t*)0x7fff001ff283 = t636;
    *(uint8_t*)0x7fff001ff282 = t637;
    *(uint8_t*)0x7fff001ff281 = t638;
    *(uint64_t*)0x7fff001ff280 = v22003;

    // 0x140ea3630: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint64_t*)0x7fff001ff288 = v22016;

    // 0x140ea3638: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint64_t*)0x7fff001ff298 = v21528;

    // 0x140ea3645: mov qword ptr [r12 + 0x128], r10
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint64_t*)0x7fff001ff2c0 = v21604;

    // 0x140ea365e: neg r13d
    *(bytes<0>*)<sym> = t639;

    // 0x140ea368d: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001ff30f = t640;
    *(uint8_t*)0x7fff001ff30e = t641;
    *(uint8_t*)0x7fff001ff30d = t642;
    *(uint8_t*)0x7fff001ff30c = t643;
    *(uint8_t*)0x7fff001ff30b = t644;
    *(uint8_t*)0x7fff001ff30a = t645;
    *(uint8_t*)0x7fff001ff309 = t646;
    *(uint64_t*)0x7fff001ff308 = v22160;

    // 0x140ea36bf: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff337 = 0xe3;
    *(uint8_t*)0x7fff001ff336 = 0xbb;
    *(uint8_t*)0x7fff001ff335 = 0xae;
    *(uint8_t*)0x7fff001ff334 = 0xc9;
    *(uint8_t*)0x7fff001ff333 = 0x71;
    *(uint8_t*)0x7fff001ff332 = 0x80;
    *(uint8_t*)0x7fff001ff331 = 0x19;
    *(uint64_t*)0x7fff001ff330 = v22205;

    // 0x140444cd3: call 0x14038d18e
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x1;
    *(uint8_t*)0x7fff001ff193 = 0x40;
    *(uint8_t*)0x7fff001ff192 = 0x44;
    *(uint8_t*)0x7fff001ff191 = 0x4c;
    *(uint64_t*)0x7fff001ff190 = 0x140444cd8;
```
