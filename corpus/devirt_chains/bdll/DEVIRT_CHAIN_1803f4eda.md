# Devirtualized pseudocode — chain bdll_1803f4eda

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f4eda` |
| seed | `0x1fc7dcd65cef3fbd` |
| insns_emulated | `3599` |
| expected_insns | `883` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948958` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 890 |
| raw mem_writes | 6433 |
| stmts after lifting | 2229 |
| constant-only writes before fold | 1194 |
| constant-only writes after fold  | 1194 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 606 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed394895a
```

## CSE common sub-expressions

```
    t1 = (v3605 - v3459)
    t2 = (v3496 + v3624)
    t3 = zext<?>(v3732)
    t4 = zext<?>(v3735)
    t5 = (v3743 >> 0x17)
    t6 = concat(0x0, ((v3772 == 1) ? 0x1 : 0x0))
    t7 = zext<?>(v3780)
    t8 = (v3789 << 0x17)
    t9 = (v3736 | v3791)
   t10 = (v3805 >> 0x2e)
   t11 = concat(0x0, ((v3826 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3830)
   t13 = zext<?>(v3838)
   t14 = (v3847 & v3798)
   t15 = (v3839 << 0x2e)
   t16 = (v3849 | v3856)
   t17 = (v4184 - v3863)
   t18 = (v3269 - v3863)
   t19 = (v4194 + v3863)
   t20 = (v4200 - v4194)
   t21 = concat(extract<63:8>(v4194), 0x1)
   t22 = (v5093 ^ v5089)
   t23 = (v5095 * v5089)
   t24 = (v5106 >> 0x3c)
   t25 = (v5115 >> 0x20)
   t26 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
   t27 = (v5133 ^ v5131)
   t28 = (v5135 * v5131)
   t29 = (v5146 >> 0x3c)
   t30 = (v5155 >> 0x20)
   t31 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
   t32 = (v5124 ^ v5102)
   t33 = (v5171 * v5089)
   t34 = (v5164 ^ v5142)
   t35 = (v5182 * v5131)
   t36 = (v5178 ^ v5189)
   t37 = (v5200 ^ v5193)
   t38 = (v5211 ^ v5209)
   t39 = (v5213 * v5209)
   t40 = (v5224 >> 0x3c)
   t41 = (v5233 >> 0x20)
   t42 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
   t43 = (v5242 ^ v5220)
   t44 = (v5249 * v5209)
   t45 = (v5256 ^ v5189)
   t46 = (v5267 ^ v5260)
   t47 = (v5269 | v5202)
   t48 = concat(extract<63:8>(v5306), ((v5311 == 1) ? 0x1 : 0x0))
   t49 = concat(extract<63:8>(v5306), 0x0)
   t50 = (v5324 ^ v5322)
   t51 = (v5326 * v5322)
   t52 = (v5337 >> 0x3c)
   t53 = (v5346 >> 0x20)
   t54 = (v5348 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
   t55 = (v5355 ^ v5333)
   t56 = (v5362 * v5322)
   t57 = (v5369 ^ v5189)
   t58 = concat(0x0, ((v5388 == 1) ? 0x1 : 0x0))
   t59 = (v5091 ^ v5405)
   t60 = (v5407 * v5405)
   t61 = (v5418 >> 0x3c)
   t62 = (v5427 >> 0x20)
   t63 = (v5429 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
   t64 = (v5436 ^ v5414)
   t65 = (v5443 * v5405)
   t66 = (v5450 ^ v5189)
   t67 = (v5472 - v4895)
   t68 = (v5506 + v5498)
   t69 = (v5664 - v5638)
   t70 = (v5693 - v5689)
   t71 = (v5709 + v5701)
   t72 = (v5638 + v5689)
   t73 = (v5921 - v5901)
   t74 = (v5919 & 0xffffffffffffff00)
   t75 = (v5945 - v5937)
   t76 = (v5968 - v5937)
   t77 = (v5937 + v5978)
   t78 = (v5960 - v5978)
   t79 = (v5923 - v5998)
   t80 = (v6046 + v3459)
   t81 = (v6067 - v6048)
   t82 = (v6069 + v6077)
   t83 = (v6102 & v6104)
   t84 = (v6106 + v6106)
   t85 = (v6100 + v6104)
   t86 = (v6121 - v6113)
   t87 = (v6139 & v5586)
   t88 = (v6123 & v5586)
   t89 = (v6157 >> 0x27)
   t90 = (v6166 >> 0x27)
   t91 = (v6175 >> 0x26)
   t92 = (v6100 >> 0x26)
   t93 = zext<?>(v6191)
   t94 = zext<?>(v6207)
   t95 = (v6125 & v6155)
   t96 = zext<?>(v6231)
   t97 = (v6232 << 0x27)
   t98 = (v6240 | v6216)
   t99 = (v6254 + v6048)
  t100 = (v6264 + v6247)
  t101 = (v6288 - v6282)
  t102 = (v6306 - v6282)
  t103 = (v6322 + v6282)
  t104 = (v6374 & v6372)
  t105 = (v6376 + v6376)
  t106 = (v6104 + v6372)
  t107 = (v6391 - v6383)
  t108 = (v6393 & v6403)
  t109 = (v6395 & v6403)
  t110 = zext<?>(v6419)
  t111 = concat(0x0, (((~(v6436) & ~(v6440)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v6444)
  t113 = zext<?>(v6460)
  t114 = zext<?>(v6469)
  t115 = zext<?>(v6478)
  t116 = (v6479 << 0x27)
  t117 = (v6487 | v6412)
  t118 = (v6501 - v6494)
  t119 = zext<?>(v6517)
  t120 = (v6518 - v6494)
  t121 = (v6511 + v6494)
  t122 = (v6520 - v6511)
  t123 = (v6104 - v6247)
  t124 = (v6708 + v6256)
  t125 = concat(extract<63:8>(v6256), 0x69)
  t126 = concat(extract<63:8>(v6256), 0x96)
  t127 = concat(extract<63:8>(v6256), 0x97)
  t128 = (v7024 - v7002)
  t129 = (v7042 + v7034)
  t130 = (v7510 * v7508)
  t131 = (v7516 >> 0x20)
  t132 = (v7525 >> 0x3c)
  t133 = (v7518 >> (zext<64>(extract<7:0>(v7527)) & 0x3f))
  t134 = (v7534 ^ v7512)
  t135 = (v7545 * v7508)
  t136 = (v7554 ^ v7492)
  t137 = (v7552 * v7558)
  t138 = (v7543 ^ v7492)
  t139 = (v7588 ^ v7584)
  t140 = (v7541 * v7558)
  t141 = (v7500 ^ v7492)
  t142 = (v7606 ^ v7602)
  t143 = (v7498 * v7558)
  t144 = (v7620 ^ v7496)
  t145 = (v7506 * v7558)
  t146 = -(v7631)
  t147 = (v7647 * v7558)
  t148 = -(v7649)
  t149 = (v7665 * v7558)
  t150 = -(v7667)
  t151 = (v7504 * v7558)
  t152 = -(v7683)
  t153 = (v7502 * v7558)
  t154 = (v7703 - v7699)
  t155 = extract<63:56>(v2059)
  t156 = extract<55:48>(v2059)
  t157 = extract<47:40>(v2059)
  t158 = extract<39:32>(v2059)
  t159 = extract<31:24>(v2059)
  t160 = extract<23:16>(v2059)
  t161 = extract<15:8>(v2059)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2049)
  t184 = extract<55:48>(v2049)
  t185 = extract<47:40>(v2049)
  t186 = extract<39:32>(v2049)
  t187 = extract<31:24>(v2049)
  t188 = extract<23:16>(v2049)
  t189 = extract<15:8>(v2049)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2247)
  t212 = extract<55:48>(v2247)
  t213 = extract<47:40>(v2247)
  t214 = extract<39:32>(v2247)
  t215 = extract<31:24>(v2247)
  t216 = extract<23:16>(v2247)
  t217 = extract<15:8>(v2247)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v3353)
  t240 = extract<55:48>(v3353)
  t241 = extract<47:40>(v3353)
  t242 = extract<39:32>(v3353)
  t243 = extract<31:24>(v3353)
  t244 = extract<23:16>(v3353)
  t245 = extract<15:8>(v3353)
  t246 = extract<63:56>(v3379)
  t247 = extract<55:48>(v3379)
  t248 = extract<47:40>(v3379)
  t249 = extract<39:32>(v3379)
  t250 = extract<31:24>(v3379)
  t251 = extract<23:16>(v3379)
  t252 = extract<15:8>(v3379)
  t253 = extract<63:56>(v3392)
  t254 = extract<55:48>(v3392)
  t255 = extract<47:40>(v3392)
  t256 = extract<39:32>(v3392)
  t257 = extract<31:24>(v3392)
  t258 = extract<23:16>(v3392)
  t259 = extract<15:8>(v3392)
  t260 = extract<63:56>(v3405)
  t261 = extract<55:48>(v3405)
  t262 = extract<47:40>(v3405)
  t263 = extract<39:32>(v3405)
  t264 = extract<31:24>(v3405)
  t265 = extract<23:16>(v3405)
  t266 = extract<15:8>(v3405)
  t267 = extract<63:56>(v3418)
  t268 = extract<55:48>(v3418)
  t269 = extract<47:40>(v3418)
  t270 = extract<39:32>(v3418)
  t271 = extract<31:24>(v3418)
  t272 = extract<23:16>(v3418)
  t273 = extract<15:8>(v3418)
  t274 = extract<63:56>(v3431)
  t275 = extract<55:48>(v3431)
  t276 = extract<47:40>(v3431)
  t277 = extract<39:32>(v3431)
  t278 = extract<31:24>(v3431)
  t279 = extract<23:16>(v3431)
  t280 = extract<15:8>(v3431)
  t281 = extract<63:56>(v3446)
  t282 = extract<55:48>(v3446)
  t283 = extract<47:40>(v3446)
  t284 = extract<39:32>(v3446)
  t285 = extract<31:24>(v3446)
  t286 = extract<23:16>(v3446)
  t287 = extract<15:8>(v3446)
  t288 = extract<63:56>(v3459)
  t289 = extract<55:48>(v3459)
  t290 = extract<47:40>(v3459)
  t291 = extract<39:32>(v3459)
  t292 = extract<31:24>(v3459)
  t293 = extract<23:16>(v3459)
  t294 = extract<15:8>(v3459)
  t295 = extract<63:56>(v3472)
  t296 = extract<55:48>(v3472)
  t297 = extract<47:40>(v3472)
  t298 = extract<39:32>(v3472)
  t299 = extract<31:24>(v3472)
  t300 = extract<23:16>(v3472)
  t301 = extract<15:8>(v3472)
  t302 = extract<63:56>(v3624)
  t303 = extract<55:48>(v3624)
  t304 = extract<47:40>(v3624)
  t305 = extract<39:32>(v3624)
  t306 = extract<31:24>(v3624)
  t307 = extract<23:16>(v3624)
  t308 = extract<15:8>(v3624)
  t309 = extract<63:56>(v3643)
  t310 = extract<55:48>(v3643)
  t311 = extract<47:40>(v3643)
  t312 = extract<39:32>(v3643)
  t313 = extract<31:24>(v3643)
  t314 = extract<23:16>(v3643)
  t315 = extract<15:8>(v3643)
  t316 = extract<31:0>((0x2 + v3351))
  t317 = (v3732 & 0x7fffff)
  t318 = extract<63:56>(v3351)
  t319 = extract<55:48>(v3351)
  t320 = extract<47:40>(v3351)
  t321 = extract<39:32>(v3351)
  t322 = extract<31:24>(v3351)
  t323 = extract<23:16>(v3351)
  t324 = extract<15:8>(v3351)
  t325 = (v3735 - 0x2)
  t326 = (extract<31:0>(v3756) + extract<31:0>(v3778))
  t327 = (v3780 & 0x7fffff)
  t328 = (extract<31:0>(v3828) & extract<31:0>(v3778))
  t329 = (v3830 + extract<31:0>(v3807))
  t330 = extract<63:56>(v4323)
  t331 = extract<55:48>(v4323)
  t332 = extract<47:40>(v4323)
  t333 = extract<39:32>(v4323)
  t334 = extract<31:24>(v4323)
  t335 = extract<23:16>(v4323)
  t336 = extract<15:8>(v4323)
  t337 = (v5373 - v5380)
  t338 = extract<63:56>(v5454)
  t339 = extract<55:48>(v5454)
  t340 = extract<47:40>(v5454)
  t341 = extract<39:32>(v5454)
  t342 = extract<31:24>(v5454)
  t343 = extract<23:16>(v5454)
  t344 = extract<15:8>(v5454)
  t345 = extract<63:56>(v5805)
  t346 = extract<55:48>(v5805)
  t347 = extract<47:40>(v5805)
  t348 = extract<39:32>(v5805)
  t349 = extract<31:24>(v5805)
  t350 = extract<23:16>(v5805)
  t351 = extract<15:8>(v5805)
  t352 = extract<63:56>(v6048)
  t353 = extract<55:48>(v6048)
  t354 = extract<47:40>(v6048)
  t355 = extract<39:32>(v6048)
  t356 = extract<31:24>(v6048)
  t357 = extract<23:16>(v6048)
  t358 = extract<15:8>(v6048)
  t359 = extract<63:56>(v6079)
  t360 = extract<55:48>(v6079)
  t361 = extract<47:40>(v6079)
  t362 = extract<39:32>(v6079)
  t363 = extract<31:24>(v6079)
  t364 = extract<23:16>(v6079)
  t365 = extract<15:8>(v6079)
  t366 = (extract<31:0>(v6184) & extract<31:0>(v6177))
  t367 = (v6148 - v6141)
  t368 = ((extract<31:0>(v6168) + extract<31:0>(v6159)) + zext<?>(v6201))
  t369 = (v6148 - v6216)
  t370 = (v6207 - (v6191 + zext<?>(v6225)))
  t371 = (extract<31:0>(v6177) & 0x1e9be74)
  t372 = (v6412 - v6405)
  t373 = (extract<31:0>(v6442) | v6419)
  t374 = (v6405 - v6372)
  t375 = (extract<31:0>(v6159) + zext<?>(v6454))
  t376 = (v6460 - v6444)
  t377 = (v6469 + 0x1f4df3a)
  t378 = extract<31:0>(v6515)
  t379 = extract<63:56>(v6572)
  t380 = extract<55:48>(v6572)
  t381 = extract<47:40>(v6572)
  t382 = extract<39:32>(v6572)
  t383 = extract<31:24>(v6572)
  t384 = extract<23:16>(v6572)
  t385 = extract<15:8>(v6572)
  t386 = extract<63:56>(v6834)
  t387 = extract<55:48>(v6834)
  t388 = extract<47:40>(v6834)
  t389 = extract<39:32>(v6834)
  t390 = extract<31:24>(v6834)
  t391 = extract<23:16>(v6834)
  t392 = extract<15:8>(v6834)
  t393 = extract<63:56>(v6038)
  t394 = extract<55:48>(v6038)
  t395 = extract<47:40>(v6038)
  t396 = extract<39:32>(v6038)
  t397 = extract<31:24>(v6038)
  t398 = extract<23:16>(v6038)
  t399 = extract<15:8>(v6038)
  t400 = extract<63:56>(v6364)
  t401 = extract<55:48>(v6364)
  t402 = extract<47:40>(v6364)
  t403 = extract<39:32>(v6364)
  t404 = extract<31:24>(v6364)
  t405 = extract<23:16>(v6364)
  t406 = extract<15:8>(v6364)
  t407 = extract<63:56>(v6869)
  t408 = extract<55:48>(v6869)
  t409 = extract<47:40>(v6869)
  t410 = extract<39:32>(v6869)
  t411 = extract<31:24>(v6869)
  t412 = extract<23:16>(v6869)
  t413 = extract<15:8>(v6869)
  t414 = extract<63:56>(v6673)
  t415 = extract<55:48>(v6673)
  t416 = extract<47:40>(v6673)
  t417 = extract<39:32>(v6673)
  t418 = extract<31:24>(v6673)
  t419 = extract<23:16>(v6673)
  t420 = extract<15:8>(v6673)
  t421 = extract<63:56>(v6700)
  t422 = extract<55:48>(v6700)
  t423 = extract<47:40>(v6700)
  t424 = extract<39:32>(v6700)
  t425 = extract<31:24>(v6700)
  t426 = extract<23:16>(v6700)
  t427 = extract<15:8>(v6700)
  t428 = extract<63:56>(v6712)
  t429 = extract<55:48>(v6712)
  t430 = extract<47:40>(v6712)
  t431 = extract<39:32>(v6712)
  t432 = extract<31:24>(v6712)
  t433 = extract<23:16>(v6712)
  t434 = extract<15:8>(v6712)
  t435 = extract<63:56>(v6967)
  t436 = extract<55:48>(v6967)
  t437 = extract<47:40>(v6967)
  t438 = extract<39:32>(v6967)
  t439 = extract<31:24>(v6967)
  t440 = extract<23:16>(v6967)
  t441 = extract<15:8>(v6967)
  t442 = extract<63:56>(v7332)
  t443 = extract<55:48>(v7332)
  t444 = extract<47:40>(v7332)
  t445 = extract<39:32>(v7332)
  t446 = extract<31:24>(v7332)
  t447 = extract<23:16>(v7332)
  t448 = extract<15:8>(v7332)
  t449 = extract<63:56>(v7336)
  t450 = extract<55:48>(v7336)
  t451 = extract<47:40>(v7336)
  t452 = extract<39:32>(v7336)
  t453 = extract<31:24>(v7336)
  t454 = extract<23:16>(v7336)
  t455 = extract<15:8>(v7336)
  t456 = extract<63:56>(v7356)
  t457 = extract<55:48>(v7356)
  t458 = extract<47:40>(v7356)
  t459 = extract<39:32>(v7356)
  t460 = extract<31:24>(v7356)
  t461 = extract<23:16>(v7356)
  t462 = extract<15:8>(v7356)
  t463 = extract<63:56>(v7352)
  t464 = extract<55:48>(v7352)
  t465 = extract<47:40>(v7352)
  t466 = extract<39:32>(v7352)
  t467 = extract<31:24>(v7352)
  t468 = extract<23:16>(v7352)
  t469 = extract<15:8>(v7352)
  t470 = extract<63:56>(v7310)
  t471 = extract<55:48>(v7310)
  t472 = extract<47:40>(v7310)
  t473 = extract<39:32>(v7310)
  t474 = extract<31:24>(v7310)
  t475 = extract<23:16>(v7310)
  t476 = extract<15:8>(v7310)
  t477 = extract<63:56>(v7366)
  t478 = extract<55:48>(v7366)
  t479 = extract<47:40>(v7366)
  t480 = extract<39:32>(v7366)
  t481 = extract<31:24>(v7366)
  t482 = extract<23:16>(v7366)
  t483 = extract<15:8>(v7366)
  t484 = extract<63:56>(v7344)
  t485 = extract<55:48>(v7344)
  t486 = extract<47:40>(v7344)
  t487 = extract<39:32>(v7344)
  t488 = extract<31:24>(v7344)
  t489 = extract<23:16>(v7344)
  t490 = extract<15:8>(v7344)
  t491 = extract<63:56>(v7494)
  t492 = extract<55:48>(v7494)
  t493 = extract<47:40>(v7494)
  t494 = extract<39:32>(v7494)
  t495 = extract<31:24>(v7494)
  t496 = extract<23:16>(v7494)
  t497 = extract<15:8>(v7494)
  t498 = extract<7:0>(v7705)
  t499 = (0x2 * extract<7:0>(v7705))
  t500 = (0x3 * extract<7:0>(v7705))
  t501 = (0x4 * extract<7:0>(v7705))
  t502 = (0x5 * extract<7:0>(v7705))
  t503 = (0x6 * extract<7:0>(v7705))
  t504 = (0x7 * extract<7:0>(v7705))
  t505 = (0x8 * extract<7:0>(v7705))
  t506 = (0x9 * extract<7:0>(v7705))
  t507 = (0xa * extract<7:0>(v7705))
  t508 = (0xb * extract<7:0>(v7705))
  t509 = (0xc * extract<7:0>(v7705))
  t510 = (0xd * extract<7:0>(v7705))
  t511 = (0xe * extract<7:0>(v7705))
  t512 = (0xf * extract<7:0>(v7705))
  t513 = (0x10 * extract<7:0>(v7705))
  t514 = (0x11 * extract<7:0>(v7705))
  t515 = (0x12 * extract<7:0>(v7705))
  t516 = (0x13 * extract<7:0>(v7705))
  t517 = (0x14 * extract<7:0>(v7705))
  t518 = (0x15 * extract<7:0>(v7705))
  t519 = (0x16 * extract<7:0>(v7705))
  t520 = (0x17 * extract<7:0>(v7705))
  t521 = (0x18 * extract<7:0>(v7705))
  t522 = (0x19 * extract<7:0>(v7705))
  t523 = (0x1a * extract<7:0>(v7705))
  t524 = (0x1b * extract<7:0>(v7705))
  t525 = (0x1c * extract<7:0>(v7705))
  t526 = (0x1d * extract<7:0>(v7705))
  t527 = (0x1e * extract<7:0>(v7705))
  t528 = (0x1f * extract<7:0>(v7705))
  t529 = (0x20 * extract<7:0>(v7705))
  t530 = (0x21 * extract<7:0>(v7705))
  t531 = (0x22 * extract<7:0>(v7705))
  t532 = (0x23 * extract<7:0>(v7705))
  t533 = (0x24 * extract<7:0>(v7705))
  t534 = (0x25 * extract<7:0>(v7705))
  t535 = (0x26 * extract<7:0>(v7705))
  t536 = (0x27 * extract<7:0>(v7705))
  t537 = (0x28 * extract<7:0>(v7705))
  t538 = (0x29 * extract<7:0>(v7705))
  t539 = (0x2a * extract<7:0>(v7705))
  t540 = (0x2b * extract<7:0>(v7705))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013168c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e2805a: mov rbp, rsp
    rbp = v2770;

    // 0x180e28064: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180e28070: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180e2807f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180e280a8: mov r8, rax
    r8 = v2831;

    // 0x180e280ab: mov rsi, rax
    rsi = v2831;

    // 0x180e280ae: xor r8, rdi
    r8 = v2833;

    // 0x180e280b5: mov rcx, r8
    rcx = v2846;

    // 0x180e280bc: mov rax, r8
    rax = v2846;

    // 0x180e280d0: mov rdx, rax
    rdx = v2890;

    // 0x180e280dd: mov r8, rsi
    r8 = v2837;

    // 0x180e280e0: xor r8, rdi
    r8 = v2896;

    // 0x180e280e7: mov rcx, r8
    rcx = v2907;

    // 0x180e280ee: mov rbx, r8
    rbx = v2907;

    // 0x180e28132: mov r8, rsi
    r8 = v2837;

    // 0x180e28139: xor r8, rdi
    r8 = v2993;

    // 0x180e28140: mov rcx, r8
    rcx = v3015;

    // 0x180e28147: mov rbx, r8
    rbx = v3015;

    // 0x180e2817a: or rcx, r10
    rcx = v2973;

    // 0x180e2818b: mov r10, rsi
    r10 = v2837;

    // 0x180e2818e: xor r10, r8
    r10 = v3118;

    // 0x180e28195: mov rcx, r10
    rcx = v3129;

    // 0x180e2819c: mov rbx, r10
    rbx = v3129;

    // 0x180e281da: imul rcx, r14
    rcx = v3217;

    // 0x180e28203: mov rsi, r15
    rsi = v2818;

    // 0x180e28211: mov rdx, rdi
    rdx = v3269;

    // 0x180e28214: mov r8, qword ptr [rbp - 0x10]
    r8 = v2792;

    // 0x180e2822f: add r9, r11
    r9 = v3318;

    // 0x180e28232: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e2823d: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180e28242: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e2824b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e28257: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180e28263: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180e2826f: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180e2827b: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180e28287: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180e2829e: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180e282aa: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x180e282b9: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180e282cf: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180e28306: mov r11, r12
    r11 = v3521;

    // 0x180e2830d: sub r11, rax
    r11 = v3523;

    // 0x180e28310: imul r11, r14
    r11 = v3536;

    // 0x180e28314: add r11, rax
    r11 = v3544;

    // 0x180e28349: sub rax, rbx
    rax = t1;

    // 0x180e28353: add rdx, rax
    rdx = t2;

    // 0x180e28361: mov r14, r10
    r14 = v3267;

    // 0x180e28376: mov rsi, rax
    rsi = v3685;

    // 0x180e28379: mov rcx, rdi
    rcx = v3269;

    // 0x180e2837f: sub rcx, r9
    rcx = v3691;

    // 0x180e28382: add r9, r11
    r9 = v3548;

    // 0x180e28392: lea ecx, [r15 + 2]
    rcx = t3;

    // 0x180e28396: and ecx, 0x7fffff
    rcx = t4;

    // 0x180e2839c: mov r8, r15
    r8 = v3351;

    // 0x180e283a6: shr r8, 0x17
    r8 = t5;

    // 0x180e283af: setb bl
    rbx = t6;

    // 0x180e283b2: add r8d, ebx
    r8 = t7;

    // 0x180e283b5: mov r9, r8
    r9 = v3781;

    // 0x180e283b8: shl r9, 0x17
    r9 = t8;

    // 0x180e283bc: or rcx, r9
    rcx = t9;

    // 0x180e283bf: mov r9, r15
    r9 = v3351;

    // 0x180e283c2: shr r9, 0x2e
    r9 = t10;

    // 0x180e283d0: sete r11b
    r11 = t11;

    // 0x180e283d4: and r11d, ebx
    r11 = t12;

    // 0x180e283d7: add r11d, r9d
    r11 = t13;

    // 0x180e283e4: and r9, rcx
    r9 = t14;

    // 0x180e283e7: shl r11, 0x2e
    r11 = t15;

    // 0x180e283eb: or r9, r11
    r9 = t16;

    // 0x180e283f8: mov r15, r10
    r15 = v3730;

    // 0x180e283fb: xor r15, rbx
    r15 = v3870;

    // 0x180e28402: mov rcx, r15
    rcx = v3881;

    // 0x180e28409: mov r11, r15
    r11 = v3881;

    // 0x180e2841d: mov rdx, r10
    rdx = v3730;

    // 0x180e28420: xor rdx, r8
    rdx = v3910;

    // 0x180e28427: mov rcx, rdx
    rcx = v3921;

    // 0x180e2842e: mov rax, rdx
    rax = v3921;

    // 0x180e28456: mov r15, rcx
    r15 = v3981;

    // 0x180e2846a: mov rdx, r10
    rdx = v3730;

    // 0x180e2846d: xor rdx, rax
    rdx = v4001;

    // 0x180e28474: mov rcx, rdx
    rcx = v4012;

    // 0x180e2847b: mov r8, rdx
    r8 = v4012;

    // 0x180e284a5: or rax, r15
    rax = v3988;

    // 0x180e284b5: mov rdx, r10
    rdx = v3730;

    // 0x180e284b8: xor rdx, rax
    rdx = v4095;

    // 0x180e284bf: mov rcx, rdx
    rcx = v4106;

    // 0x180e284c6: mov r8, rdx
    r8 = v4106;

    // 0x180e284f8: mov rcx, r12
    rcx = v3521;

    // 0x180e284fb: sub rcx, r9
    rcx = t17;

    // 0x180e284fe: imul rcx, rax
    rcx = v4186;

    // 0x180e28502: mov r12, rax
    r12 = v4177;

    // 0x180e28505: sub rdi, r9
    rdi = t18;

    // 0x180e28508: lea rax, [rcx + r9]
    rax = t19;

    // 0x180e2850c: sub rdi, rcx
    rdi = t20;

    // 0x180e2850f: mov cl, byte ptr [rbp - 1]
    rcx = t21;

    // 0x180e28512: or cl, sil
    rcx = t21;

    // 0x180e28518: imul rdi, rcx
    rdi = v4210;

    // 0x180e2852e: mov r15, qword ptr [rbp - 0x98]
    r15 = v3265;

    // 0x180e28549: imul rdi, r12
    rdi = v4267;

    // 0x180e2854d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3275;

    // 0x180e28557: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2792;

    // 0x180e28561: imul rdx, rcx
    rdx = v4283;

    // 0x180e28572: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3405;

    // 0x180e2859a: imul r13, r12
    r13 = v4355;

    // 0x180e285a1: imul rax, rcx
    rax = v4375;

    // 0x180e285bf: mov r9, r10
    r9 = v3730;

    // 0x180e285c2: xor r10, rdi
    r10 = v4422;

    // 0x180e285c9: mov rcx, r10
    rcx = v4433;

    // 0x180e285d0: mov rdx, r10
    rdx = v4433;

    // 0x180e285e4: mov rsi, r9
    rsi = v4424;

    // 0x180e285e7: mov rbx, r9
    rbx = v4424;

    // 0x180e285ea: xor rsi, rax
    rsi = v4462;

    // 0x180e285f1: mov rcx, rsi
    rcx = v4475;

    // 0x180e285f8: mov r9, rsi
    r9 = v4475;

    // 0x180e28610: mov r10, r9
    r10 = v4522;

    // 0x180e2861d: mov rsi, rbx
    rsi = v4466;

    // 0x180e28620: xor rsi, rax
    rsi = v4528;

    // 0x180e28627: mov rcx, rsi
    rcx = v4539;

    // 0x180e2862e: mov rdi, rsi
    rdi = v4539;

    // 0x180e2864c: mov rsi, rbx
    rsi = v4466;

    // 0x180e2864f: mov r13, rbx
    r13 = v4466;

    // 0x180e28652: xor rsi, rax
    rsi = v4586;

    // 0x180e28659: mov rcx, rsi
    rcx = v4599;

    // 0x180e28660: mov r9, rsi
    r9 = v4599;

    // 0x180e286b4: mov rsi, r13
    rsi = v4590;

    // 0x180e286be: xor rsi, rax
    rsi = v4708;

    // 0x180e286c5: mov rcx, rsi
    rcx = v4730;

    // 0x180e286cc: mov r9, rsi
    r9 = v4730;

    // 0x180e286f7: mov rsi, rax
    rsi = v4791;

    // 0x180e28708: mov r9, qword ptr [rbp - 0x18]
    r9 = v2837;

    // 0x180e2870c: xor r9, rax
    r9 = v4811;

    // 0x180e28713: mov rcx, r9
    rcx = v4822;

    // 0x180e2871a: mov rdx, r9
    rdx = v4822;

    // 0x180e28733: sub rdx, rdi
    rdx = v4862;

    // 0x180e28743: imul r10, qword ptr [rbp - 0x28]
    r10 = v4883;

    // 0x180e28748: add r10, rdi
    r10 = v4891;

    // 0x180e28755: mov rdx, r13
    rdx = v4590;

    // 0x180e28758: xor rdx, rax
    rdx = v4903;

    // 0x180e2875f: mov rcx, rdx
    rcx = v4914;

    // 0x180e28766: mov rsi, rdx
    rsi = v4914;

    // 0x180e28781: mov rax, r14
    rax = v3666;

    // 0x180e287a6: mov rax, rsi
    rax = v4954;

    // 0x180e287ac: sub rax, rbx
    rax = v5028;

    // 0x180e287c8: add rax, r10
    rax = v4895;

    // 0x180e287e2: mov r8, qword ptr [rbp - 0x70]
    r8 = v3446;

    // 0x180e287e6: mov rax, r8
    rax = v5091;

    // 0x180e287e9: xor rax, r11
    rax = t22;

    // 0x180e287ec: imul rax, r11
    rax = t23;

    // 0x180e287f0: mov rcx, rax
    rcx = v5102;

    // 0x180e287f3: shr rcx, 0x3c
    rcx = t24;

    // 0x180e287f7: mov rdi, rax
    rdi = v5102;

    // 0x180e287fa: shr rdi, 0x20
    rdi = t25;

    // 0x180e287fe: shr rdi, cl
    rdi = t26;

    // 0x180e2880b: mov r14, r8
    r14 = v5091;

    // 0x180e2880e: xor r14, r9
    r14 = t27;

    // 0x180e28811: imul r14, r9
    r14 = t28;

    // 0x180e28815: mov rcx, r14
    rcx = v5142;

    // 0x180e28818: shr rcx, 0x3c
    rcx = t29;

    // 0x180e2881c: mov rdx, r14
    rdx = v5142;

    // 0x180e2881f: shr rdx, 0x20
    rdx = t30;

    // 0x180e28823: shr rdx, cl
    rdx = t31;

    // 0x180e28826: xor rdi, rax
    rdi = t32;

    // 0x180e28829: imul rdi, r11
    rdi = t33;

    // 0x180e2882d: xor rdx, r14
    rdx = t34;

    // 0x180e28830: imul rdx, r9
    rdx = t35;

    // 0x180e28834: xor rdi, rdx
    rdi = t36;

    // 0x180e28841: xor r11, rdi
    r11 = t37;

    // 0x180e2884e: mov rdi, r8
    rdi = v5091;

    // 0x180e28851: xor rdi, rax
    rdi = t38;

    // 0x180e28854: imul rdi, rax
    rdi = t39;

    // 0x180e28858: mov rcx, rdi
    rcx = v5220;

    // 0x180e2885b: shr rcx, 0x3c
    rcx = t40;

    // 0x180e2885f: mov r9, rdi
    r9 = v5220;

    // 0x180e28862: shr r9, 0x20
    r9 = t41;

    // 0x180e28866: shr r9, cl
    r9 = t42;

    // 0x180e28869: xor r9, rdi
    r9 = t43;

    // 0x180e2886c: imul r9, rax
    r9 = t44;

    // 0x180e28870: xor r9, rdx
    r9 = t45;

    // 0x180e2887d: xor rax, r9
    rax = t46;

    // 0x180e28883: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3685;

    // 0x180e28891: mov r12, rcx
    r12 = v5287;

    // 0x180e2889b: or rax, r11
    rax = t47;

    // 0x180e2889e: sete al
    rax = t48;

    // 0x180e288a1: and al, dil
    rax = t49;

    // 0x180e288ae: mov r9, r8
    r9 = v5091;

    // 0x180e288b1: xor r9, rdi
    r9 = t50;

    // 0x180e288b4: imul r9, rdi
    r9 = t51;

    // 0x180e288b8: mov rcx, r9
    rcx = v5333;

    // 0x180e288bb: shr rcx, 0x3c
    rcx = t52;

    // 0x180e288bf: mov r14, r9
    r14 = v5333;

    // 0x180e288c2: shr r14, 0x20
    r14 = t53;

    // 0x180e288c6: shr r14, cl
    r14 = t54;

    // 0x180e288c9: xor r14, r9
    r14 = t55;

    // 0x180e288cc: imul r14, rdi
    r14 = t56;

    // 0x180e288d0: xor r14, rdx
    r14 = t57;

    // 0x180e288e5: sete cl
    rcx = t58;

    // 0x180e288ed: mov rdi, rcx
    rdi = v5396;

    // 0x180e288fa: xor r8, rax
    r8 = t59;

    // 0x180e288fd: imul r8, rax
    r8 = t60;

    // 0x180e28901: mov rcx, r8
    rcx = v5414;

    // 0x180e28904: shr rcx, 0x3c
    rcx = t61;

    // 0x180e28908: mov r11, r8
    r11 = v5414;

    // 0x180e2890b: shr r11, 0x20
    r11 = t62;

    // 0x180e2890f: shr r11, cl
    r11 = t63;

    // 0x180e28912: xor r11, r8
    r11 = t64;

    // 0x180e28915: imul r11, rax
    r11 = t65;

    // 0x180e28919: xor r11, rdx
    r11 = t66;

    // 0x180e28923: mov rax, r11
    rax = v5454;

    // 0x180e28926: sub rax, r10
    rax = t67;

    // 0x180e28929: sub rax, rbx
    rax = v5474;

    // 0x180e2892c: sub rax, r13
    rax = v5482;

    // 0x180e2892f: sub rax, rsi
    rax = v5490;

    // 0x180e2893c: add rcx, rax
    rcx = t68;

    // 0x180e28946: add r10, qword ptr [rbp - 0x40]
    r10 = v5516;

    // 0x180e2894a: add r10, rsi
    r10 = v5524;

    // 0x180e2895a: mov r10, rdi
    r10 = v5403;

    // 0x180e28965: add rax, rcx
    rax = v5542;

    // 0x180e28976: mov rax, qword ptr [rbp - 0x78]
    rax = v3500;

    // 0x180e2897a: mov rcx, rax
    rcx = v5588;

    // 0x180e28995: or rax, rdx
    rax = v5601;

    // 0x180e289a2: mov r11, r15
    r11 = v4248;

    // 0x180e289ac: mov r9, qword ptr [rbp - 0x50]
    r9 = v3353;

    // 0x180e289b0: sub r9, rax
    r9 = t69;

    // 0x180e289b3: mov r15, qword ptr [rbp - 0x20]
    r15 = v4791;

    // 0x180e289b7: mov rbx, r15
    rbx = v5674;

    // 0x180e289ba: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3210;

    // 0x180e289be: or rbx, rdi
    rbx = v5678;

    // 0x180e289c1: mov rdx, rbx
    rdx = v5680;

    // 0x180e289c4: imul rdx, r9
    rdx = v5666;

    // 0x180e289cb: sub rcx, rdx
    rcx = t70;

    // 0x180e289d8: add rsi, rcx
    rsi = t71;

    // 0x180e289db: add rax, rdx
    rax = t72;

    // 0x180e289de: mov rcx, r9
    rcx = v5666;

    // 0x180e289e4: mov r9, qword ptr [rbp - 0x18]
    r9 = v5009;

    // 0x180e289ec: add rax, rsi
    rax = v5719;

    // 0x180e289ef: sub rcx, rsi
    rcx = v5729;

    // 0x180e289f2: or r10, r12
    r10 = v5293;

    // 0x180e289fc: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x180e28a03: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4974;

    // 0x180e28a07: or rdx, r10
    rdx = v5759;

    // 0x180e28a0e: mov r10, rdx
    r10 = v5781;

    // 0x180e28a15: add rcx, rax
    rcx = v5743;

    // 0x180e28a1c: mov rcx, r11
    rcx = v5647;

    // 0x180e28a32: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4590;

    // 0x180e28a39: add rdx, rsi
    rdx = v5845;

    // 0x180e28a5b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4233;

    // 0x180e28a5f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4403;

    // 0x180e28a6b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3379;

    // 0x180e28a72: mov r12, rcx
    r12 = v5919;

    // 0x180e28a75: sub r12, rax
    r12 = t73;

    // 0x180e28a78: mov rdx, r15
    rdx = v5674;

    // 0x180e28a7f: add rax, rdx
    rax = v5901;

    // 0x180e28a82: and rcx, 0xffffffffffffff00
    rcx = t74;

    // 0x180e28a89: sub rcx, rax
    rcx = t75;

    // 0x180e28a8c: add rcx, rsi
    rcx = v5952;

    // 0x180e28a8f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3351;

    // 0x180e28a96: sub rsi, rax
    rsi = t76;

    // 0x180e28a99: imul rsi, rdi
    rsi = v5970;

    // 0x180e28a9d: add rax, rsi
    rax = t77;

    // 0x180e28aa0: sub rcx, rsi
    rcx = t78;

    // 0x180e28aa3: add rsi, rdx
    rsi = v5978;

    // 0x180e28aa6: sub r12, rsi
    r12 = t79;

    // 0x180e28aad: add rax, rcx
    rax = v5982;

    // 0x180e28ab0: sub r12, rcx
    r12 = v6006;

    // 0x180e28ab7: add r12, rax
    r12 = v6018;

    // 0x180e28aba: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3585;

    // 0x180e28abe: add rcx, qword ptr [rbp - 0xe0]
    rcx = t80;

    // 0x180e28ac9: mov rax, qword ptr [rbp - 0x60]
    rax = v3392;

    // 0x180e28acd: sub rax, rcx
    rax = t81;

    // 0x180e28ada: add rax, rcx
    rax = t82;

    // 0x180e28add: mov rsi, rax
    rsi = v6079;

    // 0x180e28ae4: mov rax, qword ptr [rbp - 0x88]
    rax = v3472;

    // 0x180e28aeb: mov rdx, rax
    rdx = v6100;

    // 0x180e28aee: mov r11, qword ptr [rbp - 0x70]
    r11 = v3446;

    // 0x180e28af2: and rdx, r11
    rdx = t83;

    // 0x180e28af5: add rdx, rdx
    rdx = t84;

    // 0x180e28af8: lea r9, [rax + r11]
    r9 = t85;

    // 0x180e28afc: mov rcx, r9
    rcx = v6121;

    // 0x180e28aff: sub r9, rdx
    r9 = t86;

    // 0x180e28b02: mov rdi, r15
    rdi = v5674;

    // 0x180e28b09: mov rdx, rax
    rdx = v6100;

    // 0x180e28b0c: and rdx, r14
    rdx = t87;

    // 0x180e28b0f: and rcx, r14
    rcx = t88;

    // 0x180e28b12: mov r10, r14
    r10 = v5586;

    // 0x180e28b15: mov r14, r11
    r14 = v6104;

    // 0x180e28b18: shr r14, 0x27
    r14 = t89;

    // 0x180e28b1c: mov r8, rax
    r8 = v6100;

    // 0x180e28b1f: shr r8, 0x27
    r8 = t90;

    // 0x180e28b23: mov rsi, r11
    rsi = v6104;

    // 0x180e28b26: shr rsi, 0x26
    rsi = t91;

    // 0x180e28b2a: shr rax, 0x26
    rax = t92;

    // 0x180e28b2e: and eax, esi
    rax = t93;

    // 0x180e28b33: adc r8d, r14d
    r8 = t94;

    // 0x180e28b36: and r9, r10
    r9 = t95;

    // 0x180e28b3c: sbb r8d, eax
    r8 = t96;

    // 0x180e28b3f: shl r8, 0x27
    r8 = t97;

    // 0x180e28b43: or r8, r9
    r8 = t98;

    // 0x180e28b50: add r15, qword ptr [rbp - 0x58]
    r15 = t99;

    // 0x180e28b54: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3624;

    // 0x180e28b5b: add rdx, r8
    rdx = t100;

    // 0x180e28b5e: sub rdx, rdi
    rdx = v6266;

    // 0x180e28b61: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6274;

    // 0x180e28b66: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3643;

    // 0x180e28b6d: sub rcx, rdi
    rcx = v6286;

    // 0x180e28b70: sub rcx, rdx
    rcx = t101;

    // 0x180e28b73: mov rax, qword ptr [rbp - 0x60]
    rax = v6079;

    // 0x180e28b77: sub rax, rdi
    rax = v6304;

    // 0x180e28b7a: sub rax, rdx
    rax = t102;

    // 0x180e28b7d: add rdi, r15
    rdi = v6256;

    // 0x180e28b80: add rdi, rdx
    rdi = t103;

    // 0x180e28b83: mov r10, qword ptr [rbp - 0x18]
    r10 = v5009;

    // 0x180e28b8b: sub rax, rcx
    rax = v6314;

    // 0x180e28b8e: add rdi, rcx
    rdi = v6330;

    // 0x180e28b96: add rdi, rax
    rdi = v6352;

    // 0x180e28ba3: mov rdx, r11
    rdx = v6104;

    // 0x180e28ba6: and rdx, r9
    rdx = t104;

    // 0x180e28ba9: add rdx, rdx
    rdx = t105;

    // 0x180e28bac: lea rax, [r11 + r9]
    rax = t106;

    // 0x180e28bb0: mov rcx, rax
    rcx = v6391;

    // 0x180e28bb3: sub rax, rdx
    rax = t107;

    // 0x180e28bc0: and rcx, rdx
    rcx = t108;

    // 0x180e28bc3: and rax, rdx
    rax = t109;

    // 0x180e28bc6: and esi, 0x1e9be74
    rsi = t110;

    // 0x180e28bd1: seta dl
    rdx = t111;

    // 0x180e28bd4: or edx, esi
    rdx = t112;

    // 0x180e28bd9: adc r14d, 0
    r14 = t113;

    // 0x180e28bdd: sub r14d, edx
    r14 = t114;

    // 0x180e28be0: add r14d, 0x1f4df3a
    r14 = t115;

    // 0x180e28be7: shl r14, 0x27
    r14 = t116;

    // 0x180e28beb: or r14, rax
    r14 = t117;

    // 0x180e28bee: mov r9, qword ptr [rbp - 0x68]
    r9 = v3418;

    // 0x180e28bf2: sub r9, r14
    r9 = t118;

    // 0x180e28bf5: imul rbx, r9
    rbx = v6503;

    // 0x180e28bf9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3431;

    // 0x180e28c00: mov eax, edx
    rax = t119;

    // 0x180e28c02: sub rax, r14
    rax = t120;

    // 0x180e28c05: lea rcx, [rbx + r14]
    rcx = t121;

    // 0x180e28c09: sub rax, rbx
    rax = t122;

    // 0x180e28c0c: mov rsi, r9
    rsi = v6503;

    // 0x180e28c16: add rcx, rax
    rcx = v6528;

    // 0x180e28c19: sub rsi, rax
    rsi = v6540;

    // 0x180e28c21: add rsi, rcx
    rsi = v6552;

    // 0x180e28c28: mov rax, qword ptr [rbp - 0x138]
    rax = v2980;

    // 0x180e28c2f: or rax, qword ptr [rbp - 0x130]
    rax = v3089;

    // 0x180e28c36: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3193;

    // 0x180e28c3d: or rsi, rax
    rsi = v6593;

    // 0x180e28c40: mov rbx, rdx
    rbx = v6515;

    // 0x180e28c43: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3500;

    // 0x180e28c47: sub rbx, rcx
    rbx = v6609;

    // 0x180e28c4a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5287;

    // 0x180e28c51: mov rdx, r9
    rdx = v6621;

    // 0x180e28c54: or rdx, r10
    rdx = v6338;

    // 0x180e28c57: or rdx, qword ptr [rbp - 0x30]
    rdx = v5403;

    // 0x180e28c5b: or rsi, rdx
    rsi = v6632;

    // 0x180e28c5e: or rdx, qword ptr [rbp - 0x28]
    rdx = v3210;

    // 0x180e28c62: or rdx, qword ptr [rbp - 0x20]
    rdx = v6646;

    // 0x180e28c66: mov r14, qword ptr [rbp - 0x38]
    r14 = v4974;

    // 0x180e28c6a: or rdx, r14
    rdx = v6653;

    // 0x180e28c6d: imul rbx, rdx
    rbx = v6613;

    // 0x180e28c71: add rbx, rcx
    rbx = v6669;

    // 0x180e28c74: sub r11, r8
    r11 = t123;

    // 0x180e28c77: or rsi, r14
    rsi = v6660;

    // 0x180e28c7e: add rsi, r8
    rsi = v6247;

    // 0x180e28c81: imul rdx, qword ptr [rbp - 0x120]
    rdx = v3605;

    // 0x180e28c89: add rdx, r15
    rdx = t124;

    // 0x180e28c8c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2805;

    // 0x180e28c93: mov r8, qword ptr [rbp - 0x80]
    r8 = v4233;

    // 0x180e28c97: sub r8, rcx
    r8 = v6722;

    // 0x180e28cac: sub rax, r8
    rax = v6738;

    // 0x180e28cb3: add rax, r8
    rax = v6732;

    // 0x180e28cb6: add rcx, rax
    rcx = v6754;

    // 0x180e28cbc: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5759;

    // 0x180e28cc7: add rax, rcx
    rax = v6762;

    // 0x180e28cca: mov r8, qword ptr [rbp - 0x100]
    r8 = v4155;

    // 0x180e28cd1: or r8, qword ptr [rbp - 0x108]
    r8 = v4061;

    // 0x180e28cd8: mov r15b, byte ptr [rbp - 2]
    r15 = t125;

    // 0x180e28cdc: not r15b
    r15 = t126;

    // 0x180e28ce2: or r15b, cl
    r15 = t127;

    // 0x180e28ce5: or r8, qword ptr [rbp - 0x110]
    r8 = v3981;

    // 0x180e28cec: mov r11, qword ptr [rbp - 0x40]
    r11 = v5567;

    // 0x180e28cf4: mov r8, qword ptr [rbp - 0x50]
    r8 = v5805;

    // 0x180e28d07: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6572;

    // 0x180e28d39: or rax, r10
    rax = v6942;

    // 0x180e28d46: imul rcx, rax
    rcx = v6951;

    // 0x180e28d57: imul rax, qword ptr [rbp - 0x88]
    rax = v3472;

    // 0x180e28d66: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3338;

    // 0x180e28d6d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4664;

    // 0x180e28d86: add rsi, rcx
    rsi = v6984;

    // 0x180e28d9a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5454;

    // 0x180e28da1: sub r8, rsi
    r8 = t128;

    // 0x180e28da4: sub r8, rdx
    r8 = v7026;

    // 0x180e28db1: add rsi, r8
    rsi = t129;

    // 0x180e28db9: add rcx, rax
    rcx = v6986;

    // 0x180e28dbc: add rcx, rdx
    rcx = v7056;

    // 0x180e28dcc: add rax, rsi
    rax = v7074;

    // 0x180e28dfb: mov rax, qword ptr [rbp - 0x20]
    rax = v4791;

    // 0x180e28e03: add rcx, qword ptr [rbp - 0x140]
    rcx = v3366;

    // 0x180e28e22: add rax, rdx
    rax = v7152;

    // 0x180e28e25: imul rax, qword ptr [rbp - 0x28]
    rax = v7154;

    // 0x180e28e3f: sub rdx, rsi
    rdx = v7166;

    // 0x180e28e53: sub rdx, rdi
    rdx = v7188;

    // 0x180e28e6a: add rax, rsi
    rax = v7232;

    // 0x180e28e6d: add rax, rdi
    rax = v7240;

    // 0x180e28e70: add rax, r8
    rax = v7248;

    // 0x180e28e83: mov r12, r13
    r12 = v5777;

    // 0x180e28e8d: pop rbp
    rbp = v2057;

    // 0x180397223: mov rsp, r12
    rsp = v7282;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6834;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6038;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6364;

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
    r9 = v6869;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6673;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6700;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6712;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6784;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6967;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v7326;

    // 0x180185c2c: mov r8, rcx
    r8 = v7324;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v7492;

    // 0x180185c78: imul rax, rdx
    rax = t130;

    // 0x180185c7c: mov rbp, rax
    rbp = v7512;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t131;

    // 0x180185c83: mov rcx, rax
    rcx = v7512;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t132;

    // 0x180185c8a: shr rbp, cl
    rbp = t133;

    // 0x180185ca1: xor rbp, rax
    rbp = t134;

    // 0x180185cae: imul rbp, rdx
    rbp = t135;

    // 0x180185cb2: xor rbp, r15
    rbp = t136;

    // 0x180185e2a: imul rax, rbp
    rax = t137;

    // 0x180185e2e: xor r14, r15
    r14 = t138;

    // 0x180185e31: xor r14, rax
    r14 = t139;

    // 0x180185e34: imul rsi, rbp
    rsi = t140;

    // 0x180185e38: xor rbx, r15
    rbx = t141;

    // 0x180185e3b: xor rbx, rsi
    rbx = t142;

    // 0x180185e3e: imul rdi, rbp
    rdi = t143;

    // 0x180185e42: xor rdi, r10
    rdi = t144;

    // 0x180185e45: imul r12, rbp
    r12 = t145;

    // 0x180185e50: neg r12
    r12 = t146;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t147;

    // 0x180185e6c: neg rax
    rax = t148;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t149;

    // 0x180185e88: neg rax
    rax = t150;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t151;

    // 0x180185e9a: neg r13
    r13 = t152;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t153;

    // 0x180185eac: sub rax, r9
    rax = t154;

    // 0x180185eaf: mov r8, r14
    r8 = v7595;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee7f = t162;
    *(uint8_t*)0x7fff001fee7e = t163;
    *(uint8_t*)0x7fff001fee7d = t164;
    *(uint8_t*)0x7fff001fee7c = t165;
    *(uint8_t*)0x7fff001fee7b = t166;
    *(uint8_t*)0x7fff001fee7a = t167;
    *(uint8_t*)0x7fff001fee79 = t168;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001feebf = t176;
    *(uint8_t*)0x7fff001feebe = t177;
    *(uint8_t*)0x7fff001feebd = t178;
    *(uint8_t*)0x7fff001feebc = t179;
    *(uint8_t*)0x7fff001feebb = t180;
    *(uint8_t*)0x7fff001feeba = t181;
    *(uint8_t*)0x7fff001feeb9 = t182;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t183;
    *(uint8_t*)0x7fff001feec6 = t184;
    *(uint8_t*)0x7fff001feec5 = t185;
    *(uint8_t*)0x7fff001feec4 = t186;
    *(uint8_t*)0x7fff001feec3 = t187;
    *(uint8_t*)0x7fff001feec2 = t188;
    *(uint8_t*)0x7fff001feec1 = t189;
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
    *(uint8_t*)0x7fff001feee7 = t190;
    *(uint8_t*)0x7fff001feee6 = t191;
    *(uint8_t*)0x7fff001feee5 = t192;
    *(uint8_t*)0x7fff001feee4 = t193;
    *(uint8_t*)0x7fff001feee3 = t194;
    *(uint8_t*)0x7fff001feee2 = t195;
    *(uint8_t*)0x7fff001feee1 = t196;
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
    *(uint8_t*)0x7fff001feeff = t197;
    *(uint8_t*)0x7fff001feefe = t198;
    *(uint8_t*)0x7fff001feefd = t199;
    *(uint8_t*)0x7fff001feefc = t200;
    *(uint8_t*)0x7fff001feefb = t201;
    *(uint8_t*)0x7fff001feefa = t202;
    *(uint8_t*)0x7fff001feef9 = t203;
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
    *(uint8_t*)0x7fff001fef0f = t204;
    *(uint8_t*)0x7fff001fef0e = t205;
    *(uint8_t*)0x7fff001fef0d = t206;
    *(uint8_t*)0x7fff001fef0c = t207;
    *(uint8_t*)0x7fff001fef0b = t208;
    *(uint8_t*)0x7fff001fef0a = t209;
    *(uint8_t*)0x7fff001fef09 = t210;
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
    *(uint8_t*)0x7fff001fef37 = t211;
    *(uint8_t*)0x7fff001fef36 = t212;
    *(uint8_t*)0x7fff001fef35 = t213;
    *(uint8_t*)0x7fff001fef34 = t214;
    *(uint8_t*)0x7fff001fef33 = t215;
    *(uint8_t*)0x7fff001fef32 = t216;
    *(uint8_t*)0x7fff001fef31 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t225;
    *(uint8_t*)0x7fff001fef7e = t226;
    *(uint8_t*)0x7fff001fef7d = t227;
    *(uint8_t*)0x7fff001fef7c = t228;
    *(uint8_t*)0x7fff001fef7b = t229;
    *(uint8_t*)0x7fff001fef7a = t230;
    *(uint8_t*)0x7fff001fef79 = t231;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t232;
    *(uint8_t*)0x7fff001fefbe = t233;
    *(uint8_t*)0x7fff001fefbd = t234;
    *(uint8_t*)0x7fff001fefbc = t235;
    *(uint8_t*)0x7fff001fefbb = t236;
    *(uint8_t*)0x7fff001fefba = t237;
    *(uint8_t*)0x7fff001fefb9 = t238;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f4ef1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013169d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801316ae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e28059: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e2806c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x180e28078: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x180e28121: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x180e28135: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2837;

    // 0x180e28158: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2894;

    // 0x180e28171: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3089;

    // 0x180e281bc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e281c2: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3193;

    // 0x180e281de: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3210;

    // 0x180e281ec: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xc1f66870f3ddc055;

    // 0x180e281ef: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180e28200: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xc1f66870f3ddc056;

    // 0x180e2821b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3275;

    // 0x180e28236: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x52;
    *(uint8_t*)0x7fff001feda6 = 0x6a;
    *(uint8_t*)0x7fff001feda5 = 0xc5;
    *(uint8_t*)0x7fff001feda4 = 0x37;
    *(uint8_t*)0x7fff001feda3 = 0x5a;
    *(uint8_t*)0x7fff001feda2 = 0x3d;
    *(uint8_t*)0x7fff001feda1 = 0xe3;
    *(uint64_t*)0x7fff001feda0 = v3338;

    // 0x180e28247: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t239;
    *(uint8_t*)0x7fff001fede6 = t240;
    *(uint8_t*)0x7fff001fede5 = t241;
    *(uint8_t*)0x7fff001fede4 = t242;
    *(uint8_t*)0x7fff001fede3 = t243;
    *(uint8_t*)0x7fff001fede2 = t244;
    *(uint8_t*)0x7fff001fede1 = t245;
    *(uint64_t*)0x7fff001fede0 = v3353;

    // 0x180e28250: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v3366;

    // 0x180e2825c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t246;
    *(uint8_t*)0x7fff001fed4e = t247;
    *(uint8_t*)0x7fff001fed4d = t248;
    *(uint8_t*)0x7fff001fed4c = t249;
    *(uint8_t*)0x7fff001fed4b = t250;
    *(uint8_t*)0x7fff001fed4a = t251;
    *(uint8_t*)0x7fff001fed49 = t252;
    *(uint64_t*)0x7fff001fed48 = v3379;

    // 0x180e2826b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t253;
    *(uint8_t*)0x7fff001fedd6 = t254;
    *(uint8_t*)0x7fff001fedd5 = t255;
    *(uint8_t*)0x7fff001fedd4 = t256;
    *(uint8_t*)0x7fff001fedd3 = t257;
    *(uint8_t*)0x7fff001fedd2 = t258;
    *(uint8_t*)0x7fff001fedd1 = t259;
    *(uint64_t*)0x7fff001fedd0 = v3392;

    // 0x180e28277: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t260;
    *(uint8_t*)0x7fff001fedee = t261;
    *(uint8_t*)0x7fff001feded = t262;
    *(uint8_t*)0x7fff001fedec = t263;
    *(uint8_t*)0x7fff001fedeb = t264;
    *(uint8_t*)0x7fff001fedea = t265;
    *(uint8_t*)0x7fff001fede9 = t266;
    *(uint64_t*)0x7fff001fede8 = v3405;

    // 0x180e28283: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t267;
    *(uint8_t*)0x7fff001fedce = t268;
    *(uint8_t*)0x7fff001fedcd = t269;
    *(uint8_t*)0x7fff001fedcc = t270;
    *(uint8_t*)0x7fff001fedcb = t271;
    *(uint8_t*)0x7fff001fedca = t272;
    *(uint8_t*)0x7fff001fedc9 = t273;
    *(uint64_t*)0x7fff001fedc8 = v3418;

    // 0x180e2828f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t274;
    *(uint8_t*)0x7fff001fed1e = t275;
    *(uint8_t*)0x7fff001fed1d = t276;
    *(uint8_t*)0x7fff001fed1c = t277;
    *(uint8_t*)0x7fff001fed1b = t278;
    *(uint8_t*)0x7fff001fed1a = t279;
    *(uint8_t*)0x7fff001fed19 = t280;
    *(uint64_t*)0x7fff001fed18 = v3431;

    // 0x180e282a6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t281;
    *(uint8_t*)0x7fff001fedc6 = t282;
    *(uint8_t*)0x7fff001fedc5 = t283;
    *(uint8_t*)0x7fff001fedc4 = t284;
    *(uint8_t*)0x7fff001fedc3 = t285;
    *(uint8_t*)0x7fff001fedc2 = t286;
    *(uint8_t*)0x7fff001fedc1 = t287;
    *(uint64_t*)0x7fff001fedc0 = v3446;

    // 0x180e282b2: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t288;
    *(uint8_t*)0x7fff001fed56 = t289;
    *(uint8_t*)0x7fff001fed55 = t290;
    *(uint8_t*)0x7fff001fed54 = t291;
    *(uint8_t*)0x7fff001fed53 = t292;
    *(uint8_t*)0x7fff001fed52 = t293;
    *(uint8_t*)0x7fff001fed51 = t294;
    *(uint64_t*)0x7fff001fed50 = v3459;

    // 0x180e282c1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t295;
    *(uint8_t*)0x7fff001fedae = t296;
    *(uint8_t*)0x7fff001fedad = t297;
    *(uint8_t*)0x7fff001fedac = t298;
    *(uint8_t*)0x7fff001fedab = t299;
    *(uint8_t*)0x7fff001fedaa = t300;
    *(uint8_t*)0x7fff001feda9 = t301;
    *(uint64_t*)0x7fff001feda8 = v3472;

    // 0x180e282c8: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x180e28309: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3500;

    // 0x180e28327: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x25;
    *(uint8_t*)0x7fff001fed9e = 0xdc;
    *(uint8_t*)0x7fff001fed9d = 0xa4;
    *(uint8_t*)0x7fff001fed9c = 0x21;
    *(uint8_t*)0x7fff001fed9b = 0x71;
    *(uint8_t*)0x7fff001fed9a = 0x7e;
    *(uint8_t*)0x7fff001fed99 = 0x6f;
    *(uint64_t*)0x7fff001fed98 = v3265;

    // 0x180e28331: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3585;

    // 0x180e28342: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v3605;

    // 0x180e2834c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t302;
    *(uint8_t*)0x7fff001fed46 = t303;
    *(uint8_t*)0x7fff001fed45 = t304;
    *(uint8_t*)0x7fff001fed44 = t305;
    *(uint8_t*)0x7fff001fed43 = t306;
    *(uint8_t*)0x7fff001fed42 = t307;
    *(uint8_t*)0x7fff001fed41 = t308;
    *(uint64_t*)0x7fff001fed40 = v3624;

    // 0x180e28356: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t309;
    *(uint8_t*)0x7fff001fed3e = t310;
    *(uint8_t*)0x7fff001fed3d = t311;
    *(uint8_t*)0x7fff001fed3c = t312;
    *(uint8_t*)0x7fff001fed3b = t313;
    *(uint8_t*)0x7fff001fed3a = t314;
    *(uint8_t*)0x7fff001fed39 = t315;
    *(uint64_t*)0x7fff001fed38 = v3643;

    // 0x180e28370: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5b62b6b5d179ce42;

    // 0x180e28389: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3685;

    // 0x180e28392: lea ecx, [r15 + 2]
    *(bytes<0>*)<sym> = t316;

    // 0x180e28396: and ecx, 0x7fffff
    *(bytes<0>*)<sym> = t317;

    // 0x180e2839f: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t318;
    *(uint8_t*)0x7fff001fed66 = t319;
    *(uint8_t*)0x7fff001fed65 = t320;
    *(uint8_t*)0x7fff001fed64 = t321;
    *(uint8_t*)0x7fff001fed63 = t322;
    *(uint8_t*)0x7fff001fed62 = t323;
    *(uint8_t*)0x7fff001fed61 = t324;
    *(uint64_t*)0x7fff001fed60 = v3351;

    // 0x180e283ac: cmp ecx, 2
    *(bytes<0>*)<sym> = t325;

    // 0x180e283b2: add r8d, ebx
    *(bytes<0>*)<sym> = t326;

    // 0x180e283c9: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t327;

    // 0x180e283d4: and r11d, ebx
    *(bytes<0>*)<sym> = t328;

    // 0x180e283d7: add r11d, r9d
    *(bytes<0>*)<sym> = t329;

    // 0x180e28459: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3981;

    // 0x180e2849c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4061;

    // 0x180e284e7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4155;

    // 0x180e28520: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4233;

    // 0x180e28576: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fecdf = t330;
    *(uint8_t*)0x7fff001fecde = t331;
    *(uint8_t*)0x7fff001fecdd = t332;
    *(uint8_t*)0x7fff001fecdc = t333;
    *(uint8_t*)0x7fff001fecdb = t334;
    *(uint8_t*)0x7fff001fecda = t335;
    *(uint8_t*)0x7fff001fecd9 = t336;
    *(uint64_t*)0x7fff001fecd8 = v4323;

    // 0x180e285ae: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xe;
    *(uint8_t*)0x7fff001fed86 = 0x3;
    *(uint8_t*)0x7fff001fed85 = 0xad;
    *(uint8_t*)0x7fff001fed84 = 0xa2;
    *(uint8_t*)0x7fff001fed83 = 0x27;
    *(uint8_t*)0x7fff001fed82 = 0xe8;
    *(uint8_t*)0x7fff001fed81 = 0x1f;
    *(uint64_t*)0x7fff001fed80 = v4403;

    // 0x180e28691: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x3b;
    *(uint8_t*)0x7fff001fedee = 0x9;
    *(uint8_t*)0x7fff001feded = 0x87;
    *(uint8_t*)0x7fff001fedec = 0xd1;
    *(uint8_t*)0x7fff001fedeb = 0x9;
    *(uint8_t*)0x7fff001fedea = 0x8b;
    *(uint8_t*)0x7fff001fede9 = 0xce;
    *(uint64_t*)0x7fff001fede8 = v4664;

    // 0x180e286b7: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4590;

    // 0x180e286ea: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7935f1306422a3b0;

    // 0x180e286fa: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4791;

    // 0x180e2877a: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xe1;
    *(uint8_t*)0x7fff001fed6e = 0xbd;
    *(uint8_t*)0x7fff001fed6d = 0x56;
    *(uint8_t*)0x7fff001fed6c = 0xd;
    *(uint8_t*)0x7fff001fed6b = 0x7b;
    *(uint8_t*)0x7fff001fed6a = 0xd6;
    *(uint8_t*)0x7fff001fed69 = 0x89;
    *(uint64_t*)0x7fff001fed68 = v4954;

    // 0x180e28787: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4974;

    // 0x180e2879e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5009;

    // 0x180e287c4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5058;

    // 0x180e28894: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5287;

    // 0x180e288dd: cmp r14, rcx
    *(bytes<0>*)<sym> = t337;

    // 0x180e2891c: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t338;
    *(uint8_t*)0x7fff001fed76 = t339;
    *(uint8_t*)0x7fff001fed75 = t340;
    *(uint8_t*)0x7fff001fed74 = t341;
    *(uint8_t*)0x7fff001fed73 = t342;
    *(uint8_t*)0x7fff001fed72 = t343;
    *(uint8_t*)0x7fff001fed71 = t344;
    *(uint64_t*)0x7fff001fed70 = v5454;

    // 0x180e2895d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5403;

    // 0x180e28968: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xdf;
    *(uint8_t*)0x7fff001fedf6 = 0x6c;
    *(uint8_t*)0x7fff001fedf5 = 0x17;
    *(uint8_t*)0x7fff001fedf4 = 0x82;
    *(uint8_t*)0x7fff001fedf3 = 0x99;
    *(uint8_t*)0x7fff001fedf2 = 0xca;
    *(uint8_t*)0x7fff001fedf1 = 0x25;
    *(uint64_t*)0x7fff001fedf0 = v5567;

    // 0x180e2898b: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5601;

    // 0x180e289f5: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5759;

    // 0x180e28a11: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5781;

    // 0x180e28a18: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t345;
    *(uint8_t*)0x7fff001fede6 = t346;
    *(uint8_t*)0x7fff001fede5 = t347;
    *(uint8_t*)0x7fff001fede4 = t348;
    *(uint8_t*)0x7fff001fede3 = t349;
    *(uint8_t*)0x7fff001fede2 = t350;
    *(uint8_t*)0x7fff001fede1 = t351;
    *(uint64_t*)0x7fff001fede0 = v5805;

    // 0x180e28a1f: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x69;

    // 0x180e28a41: cmp rdx, rsi
    *(bytes<0>*)<sym> = v5857;

    // 0x180e28a66: mov word ptr [rcx + r8], dx
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint16_t*)0x7fff001fecd8 = 0x0;

    // 0x180e28ac5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t352;
    *(uint8_t*)0x7fff001fedde = t353;
    *(uint8_t*)0x7fff001feddd = t354;
    *(uint8_t*)0x7fff001feddc = t355;
    *(uint8_t*)0x7fff001feddb = t356;
    *(uint8_t*)0x7fff001fedda = t357;
    *(uint8_t*)0x7fff001fedd9 = t358;
    *(uint64_t*)0x7fff001fedd8 = v6048;

    // 0x180e28ae0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t359;
    *(uint8_t*)0x7fff001fedd6 = t360;
    *(uint8_t*)0x7fff001fedd5 = t361;
    *(uint8_t*)0x7fff001fedd4 = t362;
    *(uint8_t*)0x7fff001fedd3 = t363;
    *(uint8_t*)0x7fff001fedd2 = t364;
    *(uint8_t*)0x7fff001fedd1 = t365;
    *(uint64_t*)0x7fff001fedd0 = v6079;

    // 0x180e28b2e: and eax, esi
    *(bytes<0>*)<sym> = t366;

    // 0x180e28b30: cmp rcx, rdx
    *(bytes<0>*)<sym> = t367;

    // 0x180e28b33: adc r8d, r14d
    *(bytes<0>*)<sym> = t368;

    // 0x180e28b39: cmp rcx, r9
    *(bytes<0>*)<sym> = t369;

    // 0x180e28b3c: sbb r8d, eax
    *(bytes<0>*)<sym> = t370;

    // 0x180e28bc6: and esi, 0x1e9be74
    *(bytes<0>*)<sym> = t371;

    // 0x180e28bce: cmp rax, rcx
    *(bytes<0>*)<sym> = t372;

    // 0x180e28bd4: or edx, esi
    *(bytes<0>*)<sym> = t373;

    // 0x180e28bd6: cmp rcx, r9
    *(bytes<0>*)<sym> = t374;

    // 0x180e28bd9: adc r14d, 0
    *(bytes<0>*)<sym> = t375;

    // 0x180e28bdd: sub r14d, edx
    *(bytes<0>*)<sym> = t376;

    // 0x180e28be0: add r14d, 0x1f4df3a
    *(bytes<0>*)<sym> = t377;

    // 0x180e28c00: mov eax, edx
    *(bytes<0>*)<sym> = t378;

    // 0x180e28c24: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t379;
    *(uint8_t*)0x7fff001fedce = t380;
    *(uint8_t*)0x7fff001fedcd = t381;
    *(uint8_t*)0x7fff001fedcc = t382;
    *(uint8_t*)0x7fff001fedcb = t383;
    *(uint8_t*)0x7fff001fedca = t384;
    *(uint8_t*)0x7fff001fedc9 = t385;
    *(uint64_t*)0x7fff001fedc8 = v6572;

    // 0x180e28cf0: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = 0xdf;
    *(uint8_t*)0x7fff001fee46 = 0x6c;
    *(uint8_t*)0x7fff001fee45 = 0x17;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0x99;
    *(uint8_t*)0x7fff001fee42 = 0xca;
    *(uint8_t*)0x7fff001fee41 = 0x25;
    *(uint64_t*)0x7fff001fee40 = v6821;

    // 0x180e28cf8: mov qword ptr [r13 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t386;
    *(uint8_t*)0x7fff001fee7e = t387;
    *(uint8_t*)0x7fff001fee7d = t388;
    *(uint8_t*)0x7fff001fee7c = t389;
    *(uint8_t*)0x7fff001fee7b = t390;
    *(uint8_t*)0x7fff001fee7a = t391;
    *(uint8_t*)0x7fff001fee79 = t392;
    *(uint64_t*)0x7fff001fee78 = v6834;

    // 0x180e28cfc: mov qword ptr [r13 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t393;
    *(uint8_t*)0x7fff001feebe = t394;
    *(uint8_t*)0x7fff001feebd = t395;
    *(uint8_t*)0x7fff001feebc = t396;
    *(uint8_t*)0x7fff001feebb = t397;
    *(uint8_t*)0x7fff001feeba = t398;
    *(uint8_t*)0x7fff001feeb9 = t399;
    *(uint64_t*)0x7fff001feeb8 = v6038;

    // 0x180e28d00: mov qword ptr [r13 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t400;
    *(uint8_t*)0x7fff001feec6 = t401;
    *(uint8_t*)0x7fff001feec5 = t402;
    *(uint8_t*)0x7fff001feec4 = t403;
    *(uint8_t*)0x7fff001feec3 = t404;
    *(uint8_t*)0x7fff001feec2 = t405;
    *(uint8_t*)0x7fff001feec1 = t406;
    *(uint64_t*)0x7fff001feec0 = v6364;

    // 0x180e28d0b: mov qword ptr [r13 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t407;
    *(uint8_t*)0x7fff001fef0e = t408;
    *(uint8_t*)0x7fff001fef0d = t409;
    *(uint8_t*)0x7fff001fef0c = t410;
    *(uint8_t*)0x7fff001fef0b = t411;
    *(uint8_t*)0x7fff001fef0a = t412;
    *(uint8_t*)0x7fff001fef09 = t413;
    *(uint64_t*)0x7fff001fef08 = v6869;

    // 0x180e28d12: mov qword ptr [r13 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t414;
    *(uint8_t*)0x7fff001fef36 = t415;
    *(uint8_t*)0x7fff001fef35 = t416;
    *(uint8_t*)0x7fff001fef34 = t417;
    *(uint8_t*)0x7fff001fef33 = t418;
    *(uint8_t*)0x7fff001fef32 = t419;
    *(uint8_t*)0x7fff001fef31 = t420;
    *(uint64_t*)0x7fff001fef30 = v6673;

    // 0x180e28d19: mov qword ptr [r13 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
    *(uint64_t*)0x7fff001fef60 = v6700;

    // 0x180e28d20: mov qword ptr [r13 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t428;
    *(uint8_t*)0x7fff001fef7e = t429;
    *(uint8_t*)0x7fff001fef7d = t430;
    *(uint8_t*)0x7fff001fef7c = t431;
    *(uint8_t*)0x7fff001fef7b = t432;
    *(uint8_t*)0x7fff001fef7a = t433;
    *(uint8_t*)0x7fff001fef79 = t434;
    *(uint64_t*)0x7fff001fef78 = v6712;

    // 0x180e28d27: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6784;

    // 0x180e28d5f: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t435;
    *(uint8_t*)0x7fff001fefbe = t436;
    *(uint8_t*)0x7fff001fefbd = t437;
    *(uint8_t*)0x7fff001fefbc = t438;
    *(uint8_t*)0x7fff001fefbb = t439;
    *(uint8_t*)0x7fff001fefba = t440;
    *(uint8_t*)0x7fff001fefb9 = t441;
    *(uint64_t*)0x7fff001fefb8 = v6967;

    // 0x180e28dcf: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7082;

    // 0x180e28dea: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7111;

    // 0x180397226: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x18039722b;

    // 0x180397233: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x180397238;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t442;
    *(uint8_t*)0x7fff001feff6 = t443;
    *(uint8_t*)0x7fff001feff5 = t444;
    *(uint8_t*)0x7fff001feff4 = t445;
    *(uint8_t*)0x7fff001feff3 = t446;
    *(uint8_t*)0x7fff001feff2 = t447;
    *(uint8_t*)0x7fff001feff1 = t448;
    *(uint64_t*)0x7fff001feff0 = v7332;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t449;
    *(uint8_t*)0x7fff001fefee = t450;
    *(uint8_t*)0x7fff001fefed = t451;
    *(uint8_t*)0x7fff001fefec = t452;
    *(uint8_t*)0x7fff001fefeb = t453;
    *(uint8_t*)0x7fff001fefea = t454;
    *(uint8_t*)0x7fff001fefe9 = t455;
    *(uint64_t*)0x7fff001fefe8 = v7336;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t456;
    *(uint8_t*)0x7fff001fefe6 = t457;
    *(uint8_t*)0x7fff001fefe5 = t458;
    *(uint8_t*)0x7fff001fefe4 = t459;
    *(uint8_t*)0x7fff001fefe3 = t460;
    *(uint8_t*)0x7fff001fefe2 = t461;
    *(uint8_t*)0x7fff001fefe1 = t462;
    *(uint64_t*)0x7fff001fefe0 = v7356;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7346;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t463;
    *(uint8_t*)0x7fff001fefd6 = t464;
    *(uint8_t*)0x7fff001fefd5 = t465;
    *(uint8_t*)0x7fff001fefd4 = t466;
    *(uint8_t*)0x7fff001fefd3 = t467;
    *(uint8_t*)0x7fff001fefd2 = t468;
    *(uint8_t*)0x7fff001fefd1 = t469;
    *(uint64_t*)0x7fff001fefd0 = v7352;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t470;
    *(uint8_t*)0x7fff001fefce = t471;
    *(uint8_t*)0x7fff001fefcd = t472;
    *(uint8_t*)0x7fff001fefcc = t473;
    *(uint8_t*)0x7fff001fefcb = t474;
    *(uint8_t*)0x7fff001fefca = t475;
    *(uint8_t*)0x7fff001fefc9 = t476;
    *(uint64_t*)0x7fff001fefc8 = v7310;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t477;
    *(uint8_t*)0x7fff001fefc6 = t478;
    *(uint8_t*)0x7fff001fefc5 = t479;
    *(uint8_t*)0x7fff001fefc4 = t480;
    *(uint8_t*)0x7fff001fefc3 = t481;
    *(uint8_t*)0x7fff001fefc2 = t482;
    *(uint8_t*)0x7fff001fefc1 = t483;
    *(uint64_t*)0x7fff001fefc0 = v7366;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t484;
    *(uint8_t*)0x7fff001fefbe = t485;
    *(uint8_t*)0x7fff001fefbd = t486;
    *(uint8_t*)0x7fff001fefbc = t487;
    *(uint8_t*)0x7fff001fefbb = t488;
    *(uint8_t*)0x7fff001fefba = t489;
    *(uint8_t*)0x7fff001fefb9 = t490;
    *(uint64_t*)0x7fff001fefb8 = v7344;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v7494;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t491;
    *(uint8_t*)0x7fff001fef9e = t492;
    *(uint8_t*)0x7fff001fef9d = t493;
    *(uint8_t*)0x7fff001fef9c = t494;
    *(uint8_t*)0x7fff001fef9b = t495;
    *(uint8_t*)0x7fff001fef9a = t496;
    *(uint8_t*)0x7fff001fef99 = t497;
    *(uint64_t*)0x7fff001fef98 = v7494;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t498;
    *(uint8_t*)0xa7a9e26ed394751e = t498;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t499;
    *(uint8_t*)0xa7a9e26ed394751e = t499;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t500;
    *(uint8_t*)0xa7a9e26ed394751e = t500;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t501;
    *(uint8_t*)0xa7a9e26ed394751e = t501;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t502;
    *(uint8_t*)0xa7a9e26ed394751e = t502;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t503;
    *(uint8_t*)0xa7a9e26ed394751e = t503;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t504;
    *(uint8_t*)0xa7a9e26ed394751e = t504;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t505;
    *(uint8_t*)0xa7a9e26ed394751e = t505;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t506;
    *(uint8_t*)0xa7a9e26ed394751e = t506;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t507;
    *(uint8_t*)0xa7a9e26ed394751e = t507;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t508;
    *(uint8_t*)0xa7a9e26ed394751e = t508;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t509;
    *(uint8_t*)0xa7a9e26ed394751e = t509;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t510;
    *(uint8_t*)0xa7a9e26ed394751e = t510;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t511;
    *(uint8_t*)0xa7a9e26ed394751e = t511;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t512;
    *(uint8_t*)0xa7a9e26ed394751e = t512;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t513;
    *(uint8_t*)0xa7a9e26ed394751e = t513;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t514;
    *(uint8_t*)0xa7a9e26ed394751e = t514;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t515;
    *(uint8_t*)0xa7a9e26ed394751e = t515;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t516;
    *(uint8_t*)0xa7a9e26ed394751e = t516;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t517;
    *(uint8_t*)0xa7a9e26ed394751e = t517;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t518;
    *(uint8_t*)0xa7a9e26ed394751e = t518;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t519;
    *(uint8_t*)0xa7a9e26ed394751e = t519;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t520;
    *(uint8_t*)0xa7a9e26ed394751e = t520;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t521;
    *(uint8_t*)0xa7a9e26ed394751e = t521;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t522;
    *(uint8_t*)0xa7a9e26ed394751e = t522;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t523;
    *(uint8_t*)0xa7a9e26ed394751e = t523;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t524;
    *(uint8_t*)0xa7a9e26ed394751e = t524;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t525;
    *(uint8_t*)0xa7a9e26ed394751e = t525;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t526;
    *(uint8_t*)0xa7a9e26ed394751e = t526;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t527;
    *(uint8_t*)0xa7a9e26ed394751e = t527;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t528;
    *(uint8_t*)0xa7a9e26ed394751e = t528;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t529;
    *(uint8_t*)0xa7a9e26ed394751e = t529;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t530;
    *(uint8_t*)0xa7a9e26ed394751e = t530;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t531;
    *(uint8_t*)0xa7a9e26ed394751e = t531;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t532;
    *(uint8_t*)0xa7a9e26ed394751e = t532;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t533;
    *(uint8_t*)0xa7a9e26ed394751e = t533;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t534;
    *(uint8_t*)0xa7a9e26ed394751e = t534;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t535;
    *(uint8_t*)0xa7a9e26ed394751e = t535;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t536;
    *(uint8_t*)0xa7a9e26ed394751e = t536;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t537;
    *(uint8_t*)0xa7a9e26ed394751e = t537;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t538;
    *(uint8_t*)0xa7a9e26ed394751e = t538;

    // 0xa7a9e26ed3947570: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t539;
    *(uint8_t*)0xa7a9e26ed394751e = t539;

    // 0xa7a9e26ed3947572: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t540;
    *(uint8_t*)0xa7a9e26ed394751e = t540;
```
