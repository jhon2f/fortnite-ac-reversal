# Devirtualized pseudocode — chain driver_14039014a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039014a` |
| seed | `0xf79481443bc97835` |
| insns_emulated | `3627` |
| expected_insns | `1202` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1276` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1121 |
| raw mem_writes | 6073 |
| stmts after lifting | 2552 |
| constant-only writes before fold | 1377 |
| constant-only writes after fold  | 1377 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 767 |
| CSE duplicate RHS avoided | 95 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff078
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1278
```

## CSE common sub-expressions

```
    t1 = (v3926 - v3089)
    t2 = (v4965 ^ v4961)
    t3 = (v4967 * v4961)
    t4 = (v4978 >> 0x3c)
    t5 = (v4987 >> 0x20)
    t6 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
    t7 = (v4996 ^ v4974)
    t8 = (v5034 * v4961)
    t9 = (v5047 ^ v5045)
   t10 = (v5049 * v5045)
   t11 = (v5060 >> 0x3c)
   t12 = (v5069 >> 0x20)
   t13 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t14 = (v5078 ^ v5056)
   t15 = (v5085 * v5045)
   t16 = (v5092 ^ v5041)
   t17 = (v5105 ^ v5103)
   t18 = (v5107 * v5103)
   t19 = (v5118 >> 0x3c)
   t20 = (v5127 >> 0x20)
   t21 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t22 = (v5143 ^ v5096)
   t23 = (v5136 ^ v5114)
   t24 = (v5152 * v5103)
   t25 = (v5159 ^ v5041)
   t26 = (v5170 ^ v5163)
   t27 = (v5172 | v5145)
   t28 = (v5188 ^ v5186)
   t29 = (v5192 * v5186)
   t30 = (v5203 >> 0x3c)
   t31 = (v5212 >> 0x20)
   t32 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t33 = (v5221 ^ v5199)
   t34 = (v5228 * v5186)
   t35 = (v5235 ^ v5041)
   t36 = (v5246 ^ v5239)
   t37 = (v5248 | v5179)
   t38 = concat(0x0, ((v5302 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5308)
   t40 = (v5331 ^ v5329)
   t41 = (v5333 * v5329)
   t42 = (v5344 >> 0x3c)
   t43 = (v5353 >> 0x20)
   t44 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
   t45 = (v5362 ^ v5340)
   t46 = (v5369 * v5329)
   t47 = (v5376 ^ v5041)
   t48 = (v5406 - v5398)
   t49 = (v5416 + v5408)
   t50 = (v5418 * v5316)
   t51 = (v5426 + v5398)
   t52 = (v5645 - v5470)
   t53 = (v5647 + 0xce1a3)
   t54 = (v5870 - v5470)
   t55 = (v5872 - v5676)
   t56 = (v5888 + v5880)
   t57 = (v5902 ^ v5898)
   t58 = (v5904 * v5898)
   t59 = (v5915 >> 0x3c)
   t60 = (v5924 >> 0x20)
   t61 = (v5926 >> (zext<64>(extract<7:0>(v5917)) & 0x3f))
   t62 = (v5933 ^ v5911)
   t63 = (v5949 ^ v5947)
   t64 = (v5951 * v5947)
   t65 = (v5962 >> 0x3c)
   t66 = (v5971 >> 0x20)
   t67 = (v5973 >> (zext<64>(extract<7:0>(v5964)) & 0x3f))
   t68 = (v5940 * v5898)
   t69 = (v5980 ^ v5958)
   t70 = (v5991 * v5947)
   t71 = (v5987 ^ v5998)
   t72 = (v6011 ^ v6009)
   t73 = (v6015 * v6009)
   t74 = (v6026 >> 0x3c)
   t75 = (v6035 >> 0x20)
   t76 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
   t77 = (v6051 ^ v6002)
   t78 = (v6044 ^ v6022)
   t79 = (v6060 * v6009)
   t80 = (v6067 ^ v5998)
   t81 = (v6078 ^ v6071)
   t82 = (v6102 + v5470)
   t83 = (v6112 - v6104)
   t84 = (v6080 | v6053)
   t85 = concat(extract<63:8>(v6139), ((v6144 == 1) ? 0x1 : 0x0))
   t86 = concat(extract<63:8>(v6139), 0x0)
   t87 = (v6157 ^ v6155)
   t88 = (v6161 * v6155)
   t89 = (v6172 >> 0x3c)
   t90 = (v6181 >> 0x20)
   t91 = (v6183 >> (zext<64>(extract<7:0>(v6174)) & 0x3f))
   t92 = (v6190 ^ v6168)
   t93 = (v6197 * v6155)
   t94 = (v6204 ^ v5998)
   t95 = concat(0x0, ((v6223 == 1) ? 0x1 : 0x0))
   t96 = (v6253 ^ v6251)
   t97 = (v6255 * v6251)
   t98 = (v6266 >> 0x3c)
   t99 = (v6275 >> 0x20)
  t100 = (v6277 >> (zext<64>(extract<7:0>(v6268)) & 0x3f))
  t101 = (v6284 ^ v6262)
  t102 = (v6291 * v6251)
  t103 = (v6298 ^ v5998)
  t104 = (v6320 - v5470)
  t105 = (v6322 - v5676)
  t106 = (v6354 + v6346)
  t107 = (v6104 + v3035)
  t108 = (v6380 + v6372)
  t109 = (v6441 & v6413)
  t110 = (v6439 >> 0x1c)
  t111 = (v6464 & v6413)
  t112 = zext<?>(v6573)
  t113 = (v6571 >> 0x1b)
  t114 = zext<?>(v6662)
  t115 = zext<?>(v6670)
  t116 = (v6678 >> 0x1c)
  t117 = concat(0x0, (((~(v6707) & ~(v6711)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6732)
  t119 = zext<?>(v6735)
  t120 = (v6754 << 0x1c)
  t121 = (v6671 | v6764)
  t122 = zext<?>(v6791)
  t123 = zext<?>(v6806)
  t124 = (v6821 >> 0x38)
  t125 = concat(0x0, (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6840)
  t127 = concat(extract<63:8>(v6807), ((v6854 == 1) ? 0x1 : 0x0))
  t128 = (v6862 >> 0x38)
  t129 = concat(0x0, ((((~(v6707) & ~(v6711)) == 1) ? 0x1 : 0x0) & ((v6854 == 1) ? 0x1 : 0x0)))
  t130 = concat(0x0, (((((~(v6707) & ~(v6711)) == 1) ? 0x1 : 0x0) & ((v6854 == 1) ? 0x1 : 0x0)) | (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0)))
  t131 = (v7042 >> 0x37)
  t132 = concat(extract<63:8>(v7058), 0x0)
  t133 = concat(extract<63:8>(v7146), (extract<7:0>(v7146) + (((((~(v6707) & ~(v6711)) == 1) ? 0x1 : 0x0) & ((v6854 == 1) ? 0x1 : 0x0)) | (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0))))
  t134 = zext<?>(v7171)
  t135 = (v7172 << 0x38)
  t136 = (v7183 & v7181)
  t137 = (v7185 | v7174)
  t138 = (v7201 | v5280)
  t139 = (v7210 - v7192)
  t140 = (v7220 * v7203)
  t141 = (v7254 - v7192)
  t142 = (v7262 - v7224)
  t143 = (v7278 + v7270)
  t144 = (v7288 - v7224)
  t145 = (v7224 + v7192)
  t146 = (v7298 + v7308)
  t147 = (v7290 - v7308)
  t148 = (v7420 - v7422)
  t149 = (v7452 | v7199)
  t150 = (v7432 * v7475)
  t151 = (v7484 + v7422)
  t152 = (v7422 - v7412)
  t153 = (v7507 + v7515)
  t154 = (v7525 * v7517)
  t155 = (v7533 - v7527)
  t156 = (v7549 + v7541)
  t157 = (v7517 - v7527)
  t158 = (v7563 - v7559)
  t159 = (v7527 + v7581)
  t160 = (v7589 + v7559)
  t161 = (v7617 - v7412)
  t162 = (v7619 + v7515)
  t163 = (v7641 - v7192)
  t164 = (v7653 + v7645)
  t165 = (v7663 | v7466)
  t166 = -(v7192)
  t167 = (v7698 - v7692)
  t168 = (v7706 * v7683)
  t169 = (v7720 | v7690)
  t170 = (v7635 * v7722)
  t171 = (v7729 + v7581)
  t172 = (v7762 * v7475)
  t173 = (v7782 + v7770)
  t174 = (v7807 - v7754)
  t175 = (v7809 - v7800)
  t176 = (v7825 + v7817)
  t177 = (v7718 + v7692)
  t178 = (v7899 + v7192)
  t179 = concat(extract<63:8>(v7790), 0x0)
  t180 = (v8376 - v8369)
  t181 = (v8378 * v7722)
  t182 = (v8386 + v8369)
  t183 = (v8411 - v8409)
  t184 = (v8421 + v8413)
  t185 = (v8502 - v8494)
  t186 = (v8512 * v8514)
  t187 = (v8520 - v8494)
  t188 = (v8494 + v8516)
  t189 = (v8522 - v8516)
  t190 = (v8504 - v8516)
  t191 = (v8530 + v8556)
  t192 = (v8546 - v8556)
  t193 = (v8599 + v5380)
  t194 = (v8601 * v8514)
  t195 = (v8613 - v8609)
  t196 = (v8623 + v8615)
  t197 = (v8635 - v8609)
  t198 = (v8658 - v8656)
  t199 = (v8674 + v8666)
  t200 = (v8609 + v8656)
  t201 = (v8700 + v8692)
  t202 = (v8735 + v6302)
  t203 = (v8798 * v7203)
  t204 = -(v8806)
  t205 = (v8810 + v8816)
  t206 = (v8816 - v8832)
  t207 = (v8844 + v8836)
  t208 = (v8868 + v8866)
  t209 = (v8882 + v8806)
  t210 = (v8890 + v8832)
  t211 = (v8922 + v8914)
  t212 = (v8924 + v8178)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v3050)
  t298 = extract<55:48>(v3050)
  t299 = extract<47:40>(v3050)
  t300 = extract<39:32>(v3050)
  t301 = extract<31:24>(v3050)
  t302 = extract<23:16>(v3050)
  t303 = extract<15:8>(v3050)
  t304 = extract<63:56>(v3063)
  t305 = extract<55:48>(v3063)
  t306 = extract<47:40>(v3063)
  t307 = extract<39:32>(v3063)
  t308 = extract<31:24>(v3063)
  t309 = extract<23:16>(v3063)
  t310 = extract<15:8>(v3063)
  t311 = extract<63:56>(v3089)
  t312 = extract<55:48>(v3089)
  t313 = extract<47:40>(v3089)
  t314 = extract<39:32>(v3089)
  t315 = extract<31:24>(v3089)
  t316 = extract<23:16>(v3089)
  t317 = extract<15:8>(v3089)
  t318 = extract<63:56>(v3102)
  t319 = extract<55:48>(v3102)
  t320 = extract<47:40>(v3102)
  t321 = extract<39:32>(v3102)
  t322 = extract<31:24>(v3102)
  t323 = extract<23:16>(v3102)
  t324 = extract<15:8>(v3102)
  t325 = extract<63:56>(v3128)
  t326 = extract<55:48>(v3128)
  t327 = extract<47:40>(v3128)
  t328 = extract<39:32>(v3128)
  t329 = extract<31:24>(v3128)
  t330 = extract<23:16>(v3128)
  t331 = extract<15:8>(v3128)
  t332 = extract<63:56>(v3156)
  t333 = extract<55:48>(v3156)
  t334 = extract<47:40>(v3156)
  t335 = extract<39:32>(v3156)
  t336 = extract<31:24>(v3156)
  t337 = extract<23:16>(v3156)
  t338 = extract<15:8>(v3156)
  t339 = extract<63:56>(v3169)
  t340 = extract<55:48>(v3169)
  t341 = extract<47:40>(v3169)
  t342 = extract<39:32>(v3169)
  t343 = extract<31:24>(v3169)
  t344 = extract<23:16>(v3169)
  t345 = extract<15:8>(v3169)
  t346 = extract<63:56>(v3182)
  t347 = extract<55:48>(v3182)
  t348 = extract<47:40>(v3182)
  t349 = extract<39:32>(v3182)
  t350 = extract<31:24>(v3182)
  t351 = extract<23:16>(v3182)
  t352 = extract<15:8>(v3182)
  t353 = extract<63:56>(v3195)
  t354 = extract<55:48>(v3195)
  t355 = extract<47:40>(v3195)
  t356 = extract<39:32>(v3195)
  t357 = extract<31:24>(v3195)
  t358 = extract<23:16>(v3195)
  t359 = extract<15:8>(v3195)
  t360 = extract<63:56>(v3208)
  t361 = extract<55:48>(v3208)
  t362 = extract<47:40>(v3208)
  t363 = extract<39:32>(v3208)
  t364 = extract<31:24>(v3208)
  t365 = extract<23:16>(v3208)
  t366 = extract<15:8>(v3208)
  t367 = extract<63:56>(v3154)
  t368 = extract<55:48>(v3154)
  t369 = extract<47:40>(v3154)
  t370 = extract<39:32>(v3154)
  t371 = extract<31:24>(v3154)
  t372 = extract<23:16>(v3154)
  t373 = extract<15:8>(v3154)
  t374 = extract<63:56>(v3471)
  t375 = extract<55:48>(v3471)
  t376 = extract<47:40>(v3471)
  t377 = extract<39:32>(v3471)
  t378 = extract<31:24>(v3471)
  t379 = extract<23:16>(v3471)
  t380 = extract<15:8>(v3471)
  t381 = extract<63:56>(v3793)
  t382 = extract<55:48>(v3793)
  t383 = extract<47:40>(v3793)
  t384 = extract<39:32>(v3793)
  t385 = extract<31:24>(v3793)
  t386 = extract<23:16>(v3793)
  t387 = extract<15:8>(v3793)
  t388 = extract<63:56>(v3857)
  t389 = extract<55:48>(v3857)
  t390 = extract<47:40>(v3857)
  t391 = extract<39:32>(v3857)
  t392 = extract<31:24>(v3857)
  t393 = extract<23:16>(v3857)
  t394 = extract<15:8>(v3857)
  t395 = (extract<31:0>(v5306) & 0x1)
  t396 = extract<63:56>(v5309)
  t397 = extract<55:48>(v5309)
  t398 = extract<47:40>(v5309)
  t399 = extract<39:32>(v5309)
  t400 = extract<31:24>(v5308)
  t401 = extract<23:16>(v5308)
  t402 = extract<15:8>(v5308)
  t403 = extract<63:56>(v5380)
  t404 = extract<55:48>(v5380)
  t405 = extract<47:40>(v5380)
  t406 = extract<39:32>(v5380)
  t407 = extract<31:24>(v5380)
  t408 = extract<23:16>(v5380)
  t409 = extract<15:8>(v5380)
  t410 = (v6208 - v6215)
  t411 = extract<63:56>(v6302)
  t412 = extract<55:48>(v6302)
  t413 = extract<47:40>(v6302)
  t414 = extract<39:32>(v6302)
  t415 = extract<31:24>(v6302)
  t416 = extract<23:16>(v6302)
  t417 = extract<15:8>(v6302)
  t418 = extract<63:56>(v6394)
  t419 = extract<55:48>(v6394)
  t420 = extract<47:40>(v6394)
  t421 = extract<39:32>(v6394)
  t422 = extract<31:24>(v6394)
  t423 = extract<23:16>(v6394)
  t424 = extract<15:8>(v6394)
  t425 = extract<63:56>(v6443)
  t426 = extract<55:48>(v6443)
  t427 = extract<47:40>(v6443)
  t428 = extract<39:32>(v6443)
  t429 = extract<31:24>(v6443)
  t430 = extract<23:16>(v6443)
  t431 = extract<15:8>(v6443)
  t432 = extract<31:0>(v6571)
  t433 = (v6573 & 0xfffffff)
  t434 = -(v6662)
  t435 = extract<31:0>(v6682)
  t436 = (v6732 + extract<31:0>(v6713))
  t437 = extract<63:56>(v6771)
  t438 = extract<55:48>(v6771)
  t439 = extract<47:40>(v6771)
  t440 = extract<39:32>(v6771)
  t441 = extract<31:24>(v6771)
  t442 = extract<23:16>(v6771)
  t443 = extract<15:8>(v6771)
  t444 = (v6735 & 0xfffffff)
  t445 = extract<31:24>(v6791)
  t446 = extract<23:16>(v6791)
  t447 = extract<15:8>(v6791)
  t448 = extract<7:0>(v6791)
  t449 = extract<31:24>(v6806)
  t450 = extract<23:16>(v6806)
  t451 = extract<15:8>(v6806)
  t452 = extract<7:0>(v6806)
  t453 = -(v6791)
  t454 = (extract<31:0>(v6682) + extract<31:0>(v6713))
  t455 = (v6840 & 0xfffffff)
  t456 = (extract<7:0>(v7146) + (((((~(v6707) & ~(v6711)) == 1) ? 0x1 : 0x0) & ((v6854 == 1) ? 0x1 : 0x0)) | (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0)))
  t457 = zext<?>(v7170)
  t458 = extract<63:56>(v7203)
  t459 = extract<55:48>(v7203)
  t460 = extract<47:40>(v7203)
  t461 = extract<39:32>(v7203)
  t462 = extract<31:24>(v7203)
  t463 = extract<23:16>(v7203)
  t464 = extract<15:8>(v7203)
  t465 = extract<63:56>(v7378)
  t466 = extract<55:48>(v7378)
  t467 = extract<47:40>(v7378)
  t468 = extract<39:32>(v7378)
  t469 = extract<31:24>(v7378)
  t470 = extract<23:16>(v7378)
  t471 = extract<15:8>(v7378)
  t472 = extract<63:56>(v7488)
  t473 = extract<55:48>(v7488)
  t474 = extract<47:40>(v7488)
  t475 = extract<39:32>(v7488)
  t476 = extract<31:24>(v7488)
  t477 = extract<23:16>(v7488)
  t478 = extract<15:8>(v7488)
  t479 = extract<63:56>(v7733)
  t480 = extract<55:48>(v7733)
  t481 = extract<47:40>(v7733)
  t482 = extract<39:32>(v7733)
  t483 = extract<31:24>(v7733)
  t484 = extract<23:16>(v7733)
  t485 = extract<15:8>(v7733)
  t486 = extract<63:56>(v7907)
  t487 = extract<55:48>(v7907)
  t488 = extract<47:40>(v7907)
  t489 = extract<39:32>(v7907)
  t490 = extract<31:24>(v7907)
  t491 = extract<23:16>(v7907)
  t492 = extract<15:8>(v7907)
  t493 = extract<63:56>(v8178)
  t494 = extract<55:48>(v8178)
  t495 = extract<47:40>(v8178)
  t496 = extract<39:32>(v8178)
  t497 = extract<31:24>(v8178)
  t498 = extract<23:16>(v8178)
  t499 = extract<15:8>(v8178)
  t500 = extract<63:56>(v8193)
  t501 = extract<55:48>(v8193)
  t502 = extract<47:40>(v8193)
  t503 = extract<39:32>(v8193)
  t504 = extract<31:24>(v8193)
  t505 = extract<23:16>(v8193)
  t506 = extract<15:8>(v8193)
  t507 = extract<63:56>(v7609)
  t508 = extract<55:48>(v7609)
  t509 = extract<47:40>(v7609)
  t510 = extract<39:32>(v7609)
  t511 = extract<31:24>(v7609)
  t512 = extract<23:16>(v7609)
  t513 = extract<15:8>(v7609)
  t514 = extract<63:56>(v8217)
  t515 = extract<55:48>(v8217)
  t516 = extract<47:40>(v8217)
  t517 = extract<39:32>(v8217)
  t518 = extract<31:24>(v8217)
  t519 = extract<23:16>(v8217)
  t520 = extract<15:8>(v8217)
  t521 = extract<63:56>(v8230)
  t522 = extract<55:48>(v8230)
  t523 = extract<47:40>(v8230)
  t524 = extract<39:32>(v8230)
  t525 = extract<31:24>(v8230)
  t526 = extract<23:16>(v8230)
  t527 = extract<15:8>(v8230)
  t528 = extract<63:56>(v7790)
  t529 = extract<55:48>(v7790)
  t530 = extract<47:40>(v7790)
  t531 = extract<39:32>(v7790)
  t532 = extract<31:24>(v7790)
  t533 = extract<23:16>(v7790)
  t534 = extract<15:8>(v7790)
  t535 = extract<63:56>(v8265)
  t536 = extract<55:48>(v8265)
  t537 = extract<47:40>(v8265)
  t538 = extract<39:32>(v8265)
  t539 = extract<31:24>(v8265)
  t540 = extract<23:16>(v8265)
  t541 = extract<15:8>(v8265)
  t542 = extract<63:56>(v8390)
  t543 = extract<55:48>(v8390)
  t544 = extract<47:40>(v8390)
  t545 = extract<39:32>(v8390)
  t546 = extract<31:24>(v8390)
  t547 = extract<23:16>(v8390)
  t548 = extract<15:8>(v8390)
  t549 = extract<63:56>(v8580)
  t550 = extract<55:48>(v8580)
  t551 = extract<47:40>(v8580)
  t552 = extract<39:32>(v8580)
  t553 = extract<31:24>(v8580)
  t554 = extract<23:16>(v8580)
  t555 = extract<15:8>(v8580)
  t556 = extract<63:56>(v8716)
  t557 = extract<55:48>(v8716)
  t558 = extract<47:40>(v8716)
  t559 = extract<39:32>(v8716)
  t560 = extract<31:24>(v8716)
  t561 = extract<23:16>(v8716)
  t562 = extract<15:8>(v8716)
  t563 = extract<7:0>(v8998)
  t564 = (0x2 * extract<7:0>(v8998))
  t565 = (0x3 * extract<7:0>(v8998))
  t566 = (0x4 * extract<7:0>(v8998))
  t567 = (0x5 * extract<7:0>(v8998))
  t568 = (0x6 * extract<7:0>(v8998))
  t569 = (0x7 * extract<7:0>(v8998))
  t570 = (0x8 * extract<7:0>(v8998))
  t571 = (0x9 * extract<7:0>(v8998))
  t572 = (0xa * extract<7:0>(v8998))
  t573 = (0xb * extract<7:0>(v8998))
  t574 = (0xc * extract<7:0>(v8998))
  t575 = (0xd * extract<7:0>(v8998))
  t576 = (0xe * extract<7:0>(v8998))
  t577 = (0xf * extract<7:0>(v8998))
  t578 = (0x10 * extract<7:0>(v8998))
  t579 = (0x11 * extract<7:0>(v8998))
  t580 = (0x12 * extract<7:0>(v8998))
  t581 = (0x13 * extract<7:0>(v8998))
  t582 = (0x14 * extract<7:0>(v8998))
  t583 = (0x15 * extract<7:0>(v8998))
  t584 = (0x16 * extract<7:0>(v8998))
  t585 = (0x17 * extract<7:0>(v8998))
  t586 = (0x18 * extract<7:0>(v8998))
  t587 = (0x19 * extract<7:0>(v8998))
  t588 = (0x1a * extract<7:0>(v8998))
  t589 = (0x1b * extract<7:0>(v8998))
  t590 = (0x1c * extract<7:0>(v8998))
  t591 = (0x1d * extract<7:0>(v8998))
  t592 = (0x1e * extract<7:0>(v8998))
  t593 = (0x1f * extract<7:0>(v8998))
  t594 = (0x20 * extract<7:0>(v8998))
  t595 = (0x21 * extract<7:0>(v8998))
  t596 = (0x22 * extract<7:0>(v8998))
  t597 = (0x23 * extract<7:0>(v8998))
  t598 = (0x24 * extract<7:0>(v8998))
  t599 = (0x25 * extract<7:0>(v8998))
  t600 = (0x26 * extract<7:0>(v8998))
  t601 = (0x27 * extract<7:0>(v8998))
  t602 = (0x28 * extract<7:0>(v8998))
  t603 = (0x29 * extract<7:0>(v8998))
  t604 = (0x2a * extract<7:0>(v8998))
  t605 = (0x2b * extract<7:0>(v8998))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142485ffd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422a22be: mov rbp, rsp
    rbp = v2770;

    // 0x1422a22c8: mov r8, r12
    r8 = v2673;

    // 0x1422a22cb: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1422a2327: mov r9, rcx
    r9 = v2903;

    // 0x1422a2340: mov r11, rax
    r11 = v2935;

    // 0x1422a2347: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422a2363: mov rdx, rax
    rdx = v2961;

    // 0x1422a2366: mov r12, rax
    r12 = v2961;

    // 0x1422a236c: mov rsi, rdx
    rsi = v2967;

    // 0x1422a237f: or r9, r11
    r9 = v2937;

    // 0x1422a2382: imul r10, r9
    r10 = v2987;

    // 0x1422a238c: mov r11, r8
    r11 = v2792;

    // 0x1422a2396: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x1422a23a8: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x1422a23b0: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x1422a23c6: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x1422a23ce: mov r8, qword ptr [r8 + 0x88]
    r8 = v2058;

    // 0x1422a23d9: mov r8, qword ptr [r11 + 0xc0]
    r8 = v2390;

    // 0x1422a23e7: mov r8, qword ptr [r11 + 0xe8]
    r8 = v2051;

    // 0x1422a23f5: mov r8, qword ptr [r11 + 0xf0]
    r8 = v2406;

    // 0x1422a2400: mov r10, qword ptr [r11 + 0xf8]
    r10 = v2053;

    // 0x1422a2407: mov rbx, qword ptr [r11 + 0x100]
    rbx = v2055;

    // 0x1422a2412: mov r14, qword ptr [r11 + 0x120]
    r14 = v2057;

    // 0x1422a2420: mov r13, qword ptr [r11 + 0x150]
    r13 = v2403;

    // 0x1422a242b: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x1422a2439: mov r11, qword ptr [r11 + 0x170]
    r11 = v2049;

    // 0x1422a245f: mov r11, rdx
    r11 = v2967;

    // 0x1422a2472: imul rbx, r9
    rbx = v3255;

    // 0x1422a2497: mov r11, rdx
    r11 = v2967;

    // 0x1422a24aa: imul rbx, r9
    rbx = v3317;

    // 0x1422a24cf: mov r10, rdx
    r10 = v2967;

    // 0x1422a24e2: imul r11, r9
    r11 = v3379;

    // 0x1422a2507: mov r10, rdx
    r10 = v2967;

    // 0x1422a251a: imul r11, r9
    r11 = v3441;

    // 0x1422a252e: mov rax, qword ptr [rbp - 0x28]
    rax = v3102;

    // 0x1422a2543: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2556: imul r10, r9
    r10 = v3505;

    // 0x1422a255a: mov rax, rcx
    rax = v2950;

    // 0x1422a257e: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2591: imul r10, r9
    r10 = v3569;

    // 0x1422a25b6: mov rdi, rdx
    rdi = v2967;

    // 0x1422a25c9: imul r10, r9
    r10 = v3631;

    // 0x1422a25ee: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2601: imul r10, r9
    r10 = v3693;

    // 0x1422a2626: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2639: imul r10, r9
    r10 = v3763;

    // 0x1422a264d: mov r8, qword ptr [rbp - 0x68]
    r8 = v3208;

    // 0x1422a2662: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2675: imul r10, r9
    r10 = v3827;

    // 0x1422a2689: mov r8, qword ptr [rbp - 0x48]
    r8 = v3050;

    // 0x1422a26a1: mov rdi, rsi
    rdi = v3879;

    // 0x1422a26c1: mov r11, rcx
    r11 = v2950;

    // 0x1422a26c7: mov r14, r12
    r14 = v2965;

    // 0x1422a26cd: mov r12, qword ptr [rbp - 0x18]
    r12 = v2873;

    // 0x1422a26d1: imul r10, r12
    r10 = v3899;

    // 0x1422a26e5: mov rcx, qword ptr [rbp - 8]
    rcx = v2935;

    // 0x1422a26e9: imul rdi, rcx
    rdi = v3952;

    // 0x1422a272e: imul rbx, rcx
    rbx = v4013;

    // 0x1422a2743: mov r13, qword ptr [rbp - 0x20]
    r13 = v2843;

    // 0x1422a274f: sub r14, qword ptr [rbp - 0x38]
    r14 = t1;

    // 0x1422a2753: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2813;

    // 0x1422a2757: or rdi, r13
    rdi = v4061;

    // 0x1422a276b: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3115;

    // 0x1422a2772: mov r11, r14
    r11 = v4108;

    // 0x1422a2778: mov rcx, rax
    rcx = v3517;

    // 0x1422a279f: imul r10, r12
    r10 = v4160;

    // 0x1422a27c3: mov rax, qword ptr [rbp - 8]
    rax = v2935;

    // 0x1422a27c7: imul r11, rax
    r11 = v4199;

    // 0x1422a27cb: mov r8, rdx
    r8 = v2967;

    // 0x1422a27eb: add r10, rbx
    r10 = v4249;

    // 0x1422a280e: imul r11, r12
    r11 = v4296;

    // 0x1422a2815: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3089;

    // 0x1422a283a: imul rdi, rax
    rdi = v4330;

    // 0x1422a284e: mov rsi, rdx
    rsi = v2967;

    // 0x1422a2861: imul rdi, r9
    rdi = v4381;

    // 0x1422a2865: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3517;

    // 0x1422a287c: mov rsi, rdx
    rsi = v2967;

    // 0x1422a288f: imul rdi, r9
    rdi = v4432;

    // 0x1422a28bd: imul rsi, r9
    rsi = v4490;

    // 0x1422a28ce: mov r13, r15
    r13 = v2794;

    // 0x1422a2919: mov r12, qword ptr [rbp - 0x30]
    r12 = v3141;

    // 0x1422a291d: mov r9, r12
    r9 = v4613;

    // 0x1422a2920: xor r9, rdi
    r9 = v4611;

    // 0x1422a2927: mov rcx, r9
    rcx = v4624;

    // 0x1422a292e: mov rsi, r9
    rsi = v4624;

    // 0x1422a2942: mov r14, r12
    r14 = v4613;

    // 0x1422a2945: xor r14, r11
    r14 = v4653;

    // 0x1422a294c: mov rcx, r14
    rcx = v4664;

    // 0x1422a2953: mov r15, r14
    r15 = v4664;

    // 0x1422a2985: mov r11, r12
    r11 = v4613;

    // 0x1422a2988: xor r11, rdi
    r11 = v4732;

    // 0x1422a298f: mov rcx, r11
    rcx = v4743;

    // 0x1422a2996: mov r14, r11
    r14 = v4743;

    // 0x1422a29c1: mov r14, r12
    r14 = v4613;

    // 0x1422a29c4: xor r14, rdi
    r14 = v4799;

    // 0x1422a29cb: mov rcx, r14
    rcx = v4810;

    // 0x1422a29d2: mov r15, r14
    r15 = v4810;

    // 0x1422a2a06: mov r14, r12
    r14 = v4613;

    // 0x1422a2a09: xor r14, r11
    r14 = v4882;

    // 0x1422a2a10: mov rcx, r14
    rcx = v4893;

    // 0x1422a2a17: mov r15, r14
    r15 = v4893;

    // 0x1422a2a3d: mov rdx, rax
    rdx = v4957;

    // 0x1422a2a4a: mov rax, qword ptr [rbp - 0x98]
    rax = v3128;

    // 0x1422a2a51: mov r14, rax
    r14 = v4963;

    // 0x1422a2a54: xor r14, r11
    r14 = t2;

    // 0x1422a2a57: imul r14, r11
    r14 = t3;

    // 0x1422a2a5b: mov rcx, r14
    rcx = v4974;

    // 0x1422a2a5e: shr rcx, 0x3c
    rcx = t4;

    // 0x1422a2a62: mov rsi, r14
    rsi = v4974;

    // 0x1422a2a65: shr rsi, 0x20
    rsi = t5;

    // 0x1422a2a69: shr rsi, cl
    rsi = t6;

    // 0x1422a2a83: xor rsi, r14
    rsi = t7;

    // 0x1422a2a86: imul rsi, r11
    rsi = t8;

    // 0x1422a2a94: mov r11, rax
    r11 = v4963;

    // 0x1422a2a97: xor r11, r10
    r11 = t9;

    // 0x1422a2a9a: imul r11, r10
    r11 = t10;

    // 0x1422a2a9e: mov rcx, r11
    rcx = v5056;

    // 0x1422a2aa1: shr rcx, 0x3c
    rcx = t11;

    // 0x1422a2aa5: mov rdi, r11
    rdi = v5056;

    // 0x1422a2aa8: shr rdi, 0x20
    rdi = t12;

    // 0x1422a2aac: shr rdi, cl
    rdi = t13;

    // 0x1422a2aaf: xor rdi, r11
    rdi = t14;

    // 0x1422a2ab2: imul rdi, r10
    rdi = t15;

    // 0x1422a2ab6: xor rdi, rsi
    rdi = t16;

    // 0x1422a2ac3: mov r11, rax
    r11 = v4963;

    // 0x1422a2ac6: xor r11, r10
    r11 = t17;

    // 0x1422a2ac9: imul r11, r10
    r11 = t18;

    // 0x1422a2acd: mov rcx, r11
    rcx = v5114;

    // 0x1422a2ad0: shr rcx, 0x3c
    rcx = t19;

    // 0x1422a2ad4: mov rbx, r11
    rbx = v5114;

    // 0x1422a2ad7: shr rbx, 0x20
    rbx = t20;

    // 0x1422a2adb: shr rbx, cl
    rbx = t21;

    // 0x1422a2ae8: xor rcx, rdi
    rcx = t22;

    // 0x1422a2aeb: xor rbx, r11
    rbx = t23;

    // 0x1422a2aee: imul rbx, r10
    rbx = t24;

    // 0x1422a2af2: xor rbx, rsi
    rbx = t25;

    // 0x1422a2aff: xor r10, rbx
    r10 = t26;

    // 0x1422a2b02: or r10, rcx
    r10 = t27;

    // 0x1422a2b0f: mov r11, rax
    r11 = v4963;

    // 0x1422a2b12: mov r14, rax
    r14 = v4963;

    // 0x1422a2b15: xor r11, rdi
    r11 = t28;

    // 0x1422a2b18: imul r11, rdi
    r11 = t29;

    // 0x1422a2b1c: mov rcx, r11
    rcx = v5199;

    // 0x1422a2b1f: shr rcx, 0x3c
    rcx = t30;

    // 0x1422a2b23: mov rbx, r11
    rbx = v5199;

    // 0x1422a2b26: shr rbx, 0x20
    rbx = t31;

    // 0x1422a2b2a: shr rbx, cl
    rbx = t32;

    // 0x1422a2b2d: xor rbx, r11
    rbx = t33;

    // 0x1422a2b30: imul rbx, rdi
    rbx = t34;

    // 0x1422a2b34: xor rbx, rsi
    rbx = t35;

    // 0x1422a2b41: xor rcx, rbx
    rcx = t36;

    // 0x1422a2b48: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2873;

    // 0x1422a2b5b: sub rdi, r9
    rdi = v5270;

    // 0x1422a2b65: imul rdi, rax
    rdi = v5272;

    // 0x1422a2b69: or rcx, r10
    rcx = t37;

    // 0x1422a2b71: sete al
    rax = t38;

    // 0x1422a2b74: and eax, edx
    rax = t39;

    // 0x1422a2b76: mov r11, rax
    r11 = v5309;

    // 0x1422a2b87: mov r10, r14
    r10 = v5190;

    // 0x1422a2b8a: xor r10, rdx
    r10 = t40;

    // 0x1422a2b8d: imul r10, rdx
    r10 = t41;

    // 0x1422a2b91: mov rcx, r10
    rcx = v5340;

    // 0x1422a2b94: shr rcx, 0x3c
    rcx = t42;

    // 0x1422a2b98: mov rax, r10
    rax = v5340;

    // 0x1422a2b9b: shr rax, 0x20
    rax = t43;

    // 0x1422a2b9f: shr rax, cl
    rax = t44;

    // 0x1422a2ba2: xor rax, r10
    rax = t45;

    // 0x1422a2ba5: imul rax, rdx
    rax = t46;

    // 0x1422a2ba9: xor rax, rsi
    rax = t47;

    // 0x1422a2bb3: add rdi, r9
    rdi = v5293;

    // 0x1422a2bb6: mov rcx, rax
    rcx = v5380;

    // 0x1422a2bb9: sub rcx, rdi
    rcx = t48;

    // 0x1422a2bc6: add rbx, rcx
    rbx = t49;

    // 0x1422a2bc9: imul rbx, r11
    rbx = t50;

    // 0x1422a2bd7: mov r9, r12
    r9 = v4613;

    // 0x1422a2bda: xor r9, rdx
    r9 = v5430;

    // 0x1422a2be1: mov rcx, r9
    rcx = v5441;

    // 0x1422a2be8: mov rsi, r9
    rsi = v5441;

    // 0x1422a2bf2: add rbx, rdi
    rbx = t51;

    // 0x1422a2c06: mov rdi, r12
    rdi = v4613;

    // 0x1422a2c09: xor rdi, rdx
    rdi = v5489;

    // 0x1422a2c10: mov rcx, rdi
    rcx = v5500;

    // 0x1422a2c17: mov r9, rdi
    r9 = v5500;

    // 0x1422a2c42: mov r9, r12
    r9 = v4613;

    // 0x1422a2c45: xor r9, rdx
    r9 = v5556;

    // 0x1422a2c4c: mov rcx, r9
    rcx = v5567;

    // 0x1422a2c53: mov r10, r9
    r10 = v5567;

    // 0x1422a2c7b: mov r14, qword ptr [rbp - 8]
    r14 = v2935;

    // 0x1422a2c8c: sub rdx, rbx
    rdx = t52;

    // 0x1422a2c8f: add rdx, 0xce1a3
    rdx = t53;

    // 0x1422a2ca1: imul rdx, rax
    rdx = v5655;

    // 0x1422a2cb6: mov r10, r12
    r10 = v4613;

    // 0x1422a2cb9: xor r10, r9
    r10 = v5689;

    // 0x1422a2cc0: mov rcx, r10
    rcx = v5700;

    // 0x1422a2cc7: mov r11, r10
    r11 = v5700;

    // 0x1422a2d0a: mov r15, rcx
    r15 = v5781;

    // 0x1422a2d1e: mov rdi, r12
    rdi = v4613;

    // 0x1422a2d21: xor rdi, rax
    rdi = v5801;

    // 0x1422a2d28: mov rcx, rdi
    rcx = v5812;

    // 0x1422a2d2f: mov r8, rdi
    r8 = v5812;

    // 0x1422a2d4a: mov rcx, r8
    rcx = v5852;

    // 0x1422a2d4d: sub rcx, rbx
    rcx = t54;

    // 0x1422a2d50: sub rcx, rdx
    rcx = t55;

    // 0x1422a2d5d: add rax, rcx
    rax = t56;

    // 0x1422a2d6a: mov r11, qword ptr [rbp - 0x68]
    r11 = v3208;

    // 0x1422a2d6e: mov rsi, r11
    rsi = v5900;

    // 0x1422a2d71: xor rsi, r8
    rsi = t57;

    // 0x1422a2d74: imul rsi, r8
    rsi = t58;

    // 0x1422a2d78: mov rcx, rsi
    rcx = v5911;

    // 0x1422a2d7b: shr rcx, 0x3c
    rcx = t59;

    // 0x1422a2d7f: mov rdi, rsi
    rdi = v5911;

    // 0x1422a2d82: shr rdi, 0x20
    rdi = t60;

    // 0x1422a2d86: shr rdi, cl
    rdi = t61;

    // 0x1422a2d89: xor rdi, rsi
    rdi = t62;

    // 0x1422a2d96: mov r10, r11
    r10 = v5900;

    // 0x1422a2d99: xor r10, r9
    r10 = t63;

    // 0x1422a2d9c: imul r10, r9
    r10 = t64;

    // 0x1422a2da0: mov rcx, r10
    rcx = v5958;

    // 0x1422a2da3: shr rcx, 0x3c
    rcx = t65;

    // 0x1422a2da7: mov rsi, r10
    rsi = v5958;

    // 0x1422a2daa: shr rsi, 0x20
    rsi = t66;

    // 0x1422a2dae: shr rsi, cl
    rsi = t67;

    // 0x1422a2db1: imul rdi, r8
    rdi = t68;

    // 0x1422a2db5: xor rsi, r10
    rsi = t69;

    // 0x1422a2db8: imul rsi, r9
    rsi = t70;

    // 0x1422a2dbc: xor rdi, rsi
    rdi = t71;

    // 0x1422a2dc9: mov r9, r11
    r9 = v5900;

    // 0x1422a2dcc: mov r14, r11
    r14 = v5900;

    // 0x1422a2dcf: xor r9, r8
    r9 = t72;

    // 0x1422a2dd2: imul r9, r8
    r9 = t73;

    // 0x1422a2dd6: mov rcx, r9
    rcx = v6022;

    // 0x1422a2dd9: shr rcx, 0x3c
    rcx = t74;

    // 0x1422a2ddd: mov r10, r9
    r10 = v6022;

    // 0x1422a2de0: shr r10, 0x20
    r10 = t75;

    // 0x1422a2de4: shr r10, cl
    r10 = t76;

    // 0x1422a2df1: xor rcx, rdi
    rcx = t77;

    // 0x1422a2df4: xor r10, r9
    r10 = t78;

    // 0x1422a2df7: imul r10, r8
    r10 = t79;

    // 0x1422a2dfb: xor r10, rsi
    r10 = t80;

    // 0x1422a2e08: xor r9, r10
    r9 = t81;

    // 0x1422a2e12: mov r11, qword ptr [rbp - 0x20]
    r11 = v2843;

    // 0x1422a2e19: lea rdi, [rdx + rax]
    rdi = v5676;

    // 0x1422a2e1d: add rdi, rbx
    rdi = t82;

    // 0x1422a2e2a: sub r8, rdi
    r8 = t83;

    // 0x1422a2e39: or r9, rcx
    r9 = t84;

    // 0x1422a2e3c: sete r9b
    r9 = t85;

    // 0x1422a2e40: and r9b, r11b
    r9 = t86;

    // 0x1422a2e4d: mov r11, r14
    r11 = v6013;

    // 0x1422a2e50: mov r15, r14
    r15 = v6013;

    // 0x1422a2e53: xor r11, r10
    r11 = t87;

    // 0x1422a2e56: imul r11, r10
    r11 = t88;

    // 0x1422a2e5a: mov rcx, r11
    rcx = v6168;

    // 0x1422a2e5d: shr rcx, 0x3c
    rcx = t89;

    // 0x1422a2e61: mov r14, r11
    r14 = v6168;

    // 0x1422a2e64: shr r14, 0x20
    r14 = t90;

    // 0x1422a2e68: shr r14, cl
    r14 = t91;

    // 0x1422a2e6b: xor r14, r11
    r14 = t92;

    // 0x1422a2e6e: imul r14, r10
    r14 = t93;

    // 0x1422a2e72: xor r14, rsi
    r14 = t94;

    // 0x1422a2e88: sete r10b
    r10 = t95;

    // 0x1422a2e93: mov r11, r10
    r11 = v6231;

    // 0x1422a2ea4: mov r10, r15
    r10 = v6159;

    // 0x1422a2ea7: xor r10, r9
    r10 = t96;

    // 0x1422a2eaa: imul r10, r9
    r10 = t97;

    // 0x1422a2eae: mov rcx, r10
    rcx = v6262;

    // 0x1422a2eb1: shr rcx, 0x3c
    rcx = t98;

    // 0x1422a2eb5: mov r14, r10
    r14 = v6262;

    // 0x1422a2eb8: shr r14, 0x20
    r14 = t99;

    // 0x1422a2ebc: shr r14, cl
    r14 = t100;

    // 0x1422a2ebf: xor r14, r10
    r14 = t101;

    // 0x1422a2ec2: imul r14, r9
    r14 = t102;

    // 0x1422a2ec6: xor r14, rsi
    r14 = t103;

    // 0x1422a2ed0: mov rcx, r14
    rcx = v6302;

    // 0x1422a2ed3: sub rcx, rbx
    rcx = t104;

    // 0x1422a2ed6: sub rcx, rdx
    rcx = t105;

    // 0x1422a2ed9: sub rcx, rax
    rcx = v6330;

    // 0x1422a2edc: sub rcx, r8
    rcx = v6338;

    // 0x1422a2ee9: add rax, rcx
    rax = t106;

    // 0x1422a2eec: add rdi, qword ptr [rbp - 0xb8]
    rdi = t107;

    // 0x1422a2ef3: add rdi, r8
    rdi = v6364;

    // 0x1422a2f00: add rcx, rdi
    rcx = t108;

    // 0x1422a2f07: add rcx, rax
    rcx = v6382;

    // 0x1422a2f16: mov r13, r12
    r13 = v4613;

    // 0x1422a2f19: mov rcx, r12
    rcx = v4613;

    // 0x1422a2f1f: mov rdx, rcx
    rdx = v6419;

    // 0x1422a2f29: mov r15, qword ptr [rbp - 0x10]
    r15 = v3156;

    // 0x1422a2f2d: mov rcx, r15
    rcx = v6439;

    // 0x1422a2f30: and rcx, rax
    rcx = t109;

    // 0x1422a2f3a: shr r15, 0x1c
    r15 = t110;

    // 0x1422a2f3e: and r15, rax
    r15 = t111;

    // 0x1422a2f41: mov r14, rcx
    r14 = v6443;

    // 0x1422a2f4b: mov rax, rcx
    rax = v6443;

    // 0x1422a2f52: mov rcx, rax
    rcx = v6493;

    // 0x1422a2f5c: mov rax, r14
    rax = v6478;

    // 0x1422a2f6e: mov rbx, r15
    rbx = v6471;

    // 0x1422a2f75: mov rsi, rbx
    rsi = v6536;

    // 0x1422a2f7c: add rsi, rcx
    rsi = v6497;

    // 0x1422a2f7f: mov r11, rsi
    r11 = v6549;

    // 0x1422a2f82: add rsi, rax
    rsi = v6527;

    // 0x1422a2f85: mov r9, rsi
    r9 = v6559;

    // 0x1422a2f8b: mov rax, qword ptr [rbp - 0x78]
    rax = v3182;

    // 0x1422a2f8f: lea r10d, [rsi + rax]
    r10 = t112;

    // 0x1422a2f95: mov rdi, rax
    rdi = v6571;

    // 0x1422a2f9a: mov edx, r10d
    rdx = t112;

    // 0x1422a2f9d: sub r10d, esi
    r10 = t112;

    // 0x1422a2fad: shr rax, 0x1b
    rax = t113;

    // 0x1422a2fb1: mov r8, r9
    r8 = v6605;

    // 0x1422a2fcd: and edx, eax
    rdx = t114;

    // 0x1422a2fcf: and r10d, eax
    r10 = t115;

    // 0x1422a2fd2: mov rcx, rdi
    rcx = v6583;

    // 0x1422a2fd5: mov r11, rdi
    r11 = v6583;

    // 0x1422a2fd8: shr rcx, 0x1c
    rcx = t116;

    // 0x1422a2fdc: mov rdi, r9
    rdi = v6605;

    // 0x1422a2fe9: seta r14b
    r14 = t117;

    // 0x1422a2ff6: lea edx, [rdi + rcx]
    rdx = t118;

    // 0x1422a2ff9: add edx, r14d
    rdx = t119;

    // 0x1422a2ffc: mov r12d, edx
    r12 = t119;

    // 0x1422a2fff: sub edx, r8d
    rdx = t119;

    // 0x1422a3002: sub edx, esi
    rdx = t119;

    // 0x1422a3004: mov eax, edx
    rax = t119;

    // 0x1422a3006: shl rdx, 0x1c
    rdx = t120;

    // 0x1422a300a: or r10, rdx
    r10 = t121;

    // 0x1422a3019: and r12d, edx
    r12 = t122;

    // 0x1422a3020: and eax, edx
    rax = t123;

    // 0x1422a3025: mov rdx, r11
    rdx = v6680;

    // 0x1422a3028: shr rdx, 0x38
    rdx = t124;

    // 0x1422a302f: seta dil
    rdi = t125;

    // 0x1422a3033: add ecx, r14d
    rcx = t126;

    // 0x1422a303c: sete al
    rax = t127;

    // 0x1422a3043: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3156;

    // 0x1422a3047: shr rcx, 0x38
    rcx = t128;

    // 0x1422a3056: mov r13, qword ptr [rbp - 0x30]
    r13 = v3141;

    // 0x1422a3066: and r14b, al
    r14 = t129;

    // 0x1422a3069: or r14b, dil
    r14 = t130;

    // 0x1422a306c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6512;

    // 0x1422a307d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6635;

    // 0x1422a30a2: mov r12, qword ptr [rbp - 0x100]
    r12 = v4452;

    // 0x1422a30cc: mov rax, qword ptr [rbp - 0x78]
    rax = v3182;

    // 0x1422a30d0: shr rax, 0x37
    rax = t131;

    // 0x1422a30d7: mov eax, dword ptr [rbp - 0x7c]
    rax = t122;

    // 0x1422a30f0: seta al
    rax = t132;

    // 0x1422a30fd: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4510;

    // 0x1422a3121: add dl, r11b
    rdx = v6823;

    // 0x1422a3124: add dl, r14b
    rdx = t133;

    // 0x1422a3127: sub dl, sil
    rdx = t133;

    // 0x1422a312a: movzx eax, dl
    rax = t134;

    // 0x1422a312d: shl rax, 0x38
    rax = t135;

    // 0x1422a313b: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v6771;

    // 0x1422a3142: and rbx, rcx
    rbx = t136;

    // 0x1422a3145: or rbx, rax
    rbx = t137;

    // 0x1422a3148: mov r8, qword ptr [rbp - 0x18]
    r8 = v5309;

    // 0x1422a314c: mov rdx, r8
    rdx = v7199;

    // 0x1422a314f: or rdx, qword ptr [rbp - 0x28]
    rdx = t138;

    // 0x1422a3153: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3050;

    // 0x1422a3157: sub rcx, rbx
    rcx = t139;

    // 0x1422a315a: mov rax, rcx
    rax = v7212;

    // 0x1422a315d: mov rsi, rcx
    rsi = v7212;

    // 0x1422a3160: imul rax, rdx
    rax = t140;

    // 0x1422a3164: mov r10, rdx
    r10 = v7203;

    // 0x1422a3175: mov r9, qword ptr [rbp - 0x60]
    r9 = v4529;

    // 0x1422a317c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3517;

    // 0x1422a3183: sub rcx, rbx
    rcx = t141;

    // 0x1422a3186: sub rcx, rax
    rcx = t142;

    // 0x1422a3193: add rdx, rcx
    rdx = t143;

    // 0x1422a3196: mov rcx, rsi
    rcx = v7222;

    // 0x1422a3199: sub rcx, rax
    rcx = t144;

    // 0x1422a319c: add rax, rbx
    rax = t145;

    // 0x1422a319f: mov r14, qword ptr [rbp - 0x90]
    r14 = v5663;

    // 0x1422a31a6: imul rdx, r14
    rdx = v7280;

    // 0x1422a31aa: add rax, rdx
    rax = t146;

    // 0x1422a31ad: sub rcx, rdx
    rcx = t147;

    // 0x1422a31b0: mov rdx, qword ptr [rbp - 8]
    rdx = v6122;

    // 0x1422a31b4: or rdx, qword ptr [rbp - 0x20]
    rdx = v6231;

    // 0x1422a31b8: mov r11, rdx
    r11 = v7330;

    // 0x1422a31bb: mov r15, rdx
    r15 = v7330;

    // 0x1422a31c2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5781;

    // 0x1422a31c9: or r11, rsi
    r11 = v7352;

    // 0x1422a31d0: mov r13, r11
    r13 = v7354;

    // 0x1422a31d7: add rcx, rax
    rcx = v7312;

    // 0x1422a31de: mov rcx, r9
    rcx = v7243;

    // 0x1422a31f5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3076;

    // 0x1422a31fc: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3063;

    // 0x1422a3203: sub rcx, rdi
    rcx = t148;

    // 0x1422a3206: mov r9, rcx
    r9 = v7424;

    // 0x1422a3211: mov r11, qword ptr [rbp - 0x58]
    r11 = v2903;

    // 0x1422a3215: or r11, r12
    r11 = v7436;

    // 0x1422a3218: or r11, r14
    r11 = v7306;

    // 0x1422a321b: or r11, r8
    r11 = t149;

    // 0x1422a321e: mov rax, r8
    rax = v7199;

    // 0x1422a3221: or r11, r15
    r11 = v7459;

    // 0x1422a3224: or r11, rsi
    r11 = v7468;

    // 0x1422a3227: mov rcx, rsi
    rcx = v7352;

    // 0x1422a322a: imul r9, r11
    r9 = t150;

    // 0x1422a322e: add r9, rdi
    r9 = t151;

    // 0x1422a3235: sub rdi, rdx
    rdi = t152;

    // 0x1422a3242: add rdi, r8
    rdi = t153;

    // 0x1422a3245: mov r15, r10
    r15 = v7228;

    // 0x1422a3248: imul r15, rdi
    r15 = t154;

    // 0x1422a324c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3985;

    // 0x1422a3256: sub rsi, r15
    rsi = t155;

    // 0x1422a3263: add r9, rsi
    r9 = t156;

    // 0x1422a3266: imul r9, r14
    r9 = v7551;

    // 0x1422a326a: sub rdi, r15
    rdi = t157;

    // 0x1422a326d: sub rdi, r9
    rdi = t158;

    // 0x1422a327d: add r15, rsi
    r15 = t159;

    // 0x1422a3280: add r15, r9
    r15 = t160;

    // 0x1422a3287: add r15, rdi
    r15 = v7597;

    // 0x1422a328a: mov r13, qword ptr [rbp - 0x38]
    r13 = v3089;

    // 0x1422a328e: sub r13, rdx
    r13 = t161;

    // 0x1422a3291: add r13, r8
    r13 = t162;

    // 0x1422a3294: mov r9, r13
    r9 = v7627;

    // 0x1422a32a1: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3517;

    // 0x1422a32a9: sub rdx, rbx
    rdx = t163;

    // 0x1422a32b6: add r8, rdx
    r8 = t164;

    // 0x1422a32b9: mov rdx, r14
    rdx = v7306;

    // 0x1422a32bc: or rdx, rax
    rdx = t165;

    // 0x1422a32bf: mov rax, qword ptr [rbp - 8]
    rax = v7330;

    // 0x1422a32c3: or rdx, rax
    rdx = v7665;

    // 0x1422a32c6: mov r10, rcx
    r10 = v7482;

    // 0x1422a32c9: or rdx, rcx
    rdx = v7674;

    // 0x1422a32cc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5280;

    // 0x1422a32d0: imul r8, rcx
    r8 = v7655;

    // 0x1422a32d4: mov r13, qword ptr [rbp - 0x30]
    r13 = v3141;

    // 0x1422a32d8: sub r13, rbx
    r13 = t166;

    // 0x1422a32db: sub r13, r8
    r13 = t167;

    // 0x1422a32de: imul r13, rdx
    r13 = t168;

    // 0x1422a32e2: mov r14, r13
    r14 = v7714;

    // 0x1422a32e5: mov r13, rdx
    r13 = v7683;

    // 0x1422a32e8: or r13, rcx
    r13 = t169;

    // 0x1422a32eb: imul r9, r13
    r9 = t170;

    // 0x1422a32ef: add r9, rsi
    r9 = t171;

    // 0x1422a3300: mov rcx, rdi
    rcx = v7639;

    // 0x1422a3314: imul rdi, r11
    rdi = t172;

    // 0x1422a3333: add rsi, rdi
    rsi = t173;

    // 0x1422a3344: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3128;

    // 0x1422a334b: sub rdi, rcx
    rdi = t174;

    // 0x1422a334e: sub rdi, r9
    rdi = t175;

    // 0x1422a335b: add r11, rdi
    r11 = t176;

    // 0x1422a335e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2813;

    // 0x1422a3362: or rdx, r12
    rdx = v7436;

    // 0x1422a3375: or rdx, r10
    rdx = v7681;

    // 0x1422a3378: or rdx, rax
    rdx = v7672;

    // 0x1422a3383: add rdi, r11
    rdi = v7854;

    // 0x1422a3386: add r14, r8
    r14 = t177;

    // 0x1422a3389: add r14, rbx
    r14 = t178;

    // 0x1422a3390: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3076;

    // 0x1422a33bd: mov r11, rcx
    r11 = v7926;

    // 0x1422a33c4: mov r9, rcx
    r9 = v7926;

    // 0x1422a340d: mov r14, rcx
    r14 = v7926;

    // 0x1422a3436: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6394;

    // 0x1422a343d: mov r12, qword ptr [rbp - 0x138]
    r12 = v2792;

    // 0x1422a3448: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7378;

    // 0x1422a3456: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7488;

    // 0x1422a345f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7733;

    // 0x1422a3478: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7907;

    // 0x1422a3494: sete sil
    rsi = t179;

    // 0x1422a34c3: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3169;

    // 0x1422a34ca: sub rcx, rax
    rcx = t180;

    // 0x1422a34cd: imul rcx, r13
    rcx = t181;

    // 0x1422a34d1: add rcx, rax
    rcx = t182;

    // 0x1422a34dc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3985;

    // 0x1422a34e3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3182;

    // 0x1422a34e7: sub rdx, rsi
    rdx = t183;

    // 0x1422a34f4: add rcx, rdx
    rcx = t184;

    // 0x1422a3509: add rdx, rcx
    rdx = v8431;

    // 0x1422a351e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3115;

    // 0x1422a3539: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8482;

    // 0x1422a3541: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3208;

    // 0x1422a3545: sub rdx, rcx
    rdx = t185;

    // 0x1422a3548: mov rax, rdx
    rax = v8504;

    // 0x1422a354b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5309;

    // 0x1422a354f: imul rax, rdi
    rax = t186;

    // 0x1422a3553: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3195;

    // 0x1422a355a: sub rsi, rcx
    rsi = t187;

    // 0x1422a355d: add rcx, rax
    rcx = t188;

    // 0x1422a3560: sub rsi, rax
    rsi = t189;

    // 0x1422a3563: sub rdx, rax
    rdx = t190;

    // 0x1422a3566: mov r9, qword ptr [rbp - 0x90]
    r9 = v5663;

    // 0x1422a356d: imul rsi, r9
    rsi = v8538;

    // 0x1422a3571: add rcx, rsi
    rcx = t191;

    // 0x1422a3574: sub rdx, rsi
    rdx = t192;

    // 0x1422a357c: add rdx, rcx
    rdx = v8560;

    // 0x1422a3591: add rax, qword ptr [rbp - 0x128]
    rax = t193;

    // 0x1422a3598: imul rax, rdi
    rax = t194;

    // 0x1422a359c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5852;

    // 0x1422a35a3: sub rdx, rax
    rdx = t195;

    // 0x1422a35b0: add rcx, rdx
    rcx = t196;

    // 0x1422a35c1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5781;

    // 0x1422a35cc: sub rdx, rax
    rdx = t197;

    // 0x1422a35cf: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3035;

    // 0x1422a35d6: sub rdx, rcx
    rdx = v8648;

    // 0x1422a35d9: sub rdx, rdi
    rdx = t198;

    // 0x1422a35e6: add rsi, rdx
    rsi = t199;

    // 0x1422a35e9: add rax, rdi
    rax = t200;

    // 0x1422a35ec: add rax, rcx
    rax = v8684;

    // 0x1422a35f9: add rcx, rax
    rcx = t201;

    // 0x1422a35fc: mov r11, qword ptr [rbp - 8]
    r11 = v7330;

    // 0x1422a3604: add rcx, rsi
    rcx = v8702;

    // 0x1422a3619: add rax, qword ptr [rbp - 0xf8]
    rax = t202;

    // 0x1422a3635: add rcx, rax
    rcx = v8759;

    // 0x1422a3640: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5016;

    // 0x1422a3647: mov rax, rdi
    rax = v8786;

    // 0x1422a3662: add rcx, rdi
    rcx = v8796;

    // 0x1422a3665: imul rcx, qword ptr [rbp - 0x10]
    rcx = t203;

    // 0x1422a3678: sub rdi, rcx
    rdi = t204;

    // 0x1422a367b: add rdx, rdi
    rdx = t205;

    // 0x1422a367e: imul rdx, r9
    rdx = v8824;

    // 0x1422a3682: sub rdi, rdx
    rdi = t206;

    // 0x1422a368f: add rsi, rdi
    rsi = t207;

    // 0x1422a3696: sub rdi, rsi
    rdi = v8836;

    // 0x1422a3699: mov r9, rdi
    r9 = v8858;

    // 0x1422a36a6: add rdi, r9
    rdi = t208;

    // 0x1422a36ad: add rax, r8
    rax = v8466;

    // 0x1422a36b0: add rax, rcx
    rax = t209;

    // 0x1422a36b3: add rax, rdx
    rax = t210;

    // 0x1422a36b6: add rax, rsi
    rax = v8898;

    // 0x1422a36b9: add rax, rdi
    rax = v8906;

    // 0x1422a36c6: add rcx, rax
    rcx = t211;

    // 0x1422a36c9: add rcx, r10
    rcx = t212;

    // 0x1422a36d3: pop rbp
    rbp = v2057;

    // 0x14045e2d9: mov rsp, r12
    rsp = v8180;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8193;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7609;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8217;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8230;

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
    r9 = v7891;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8265;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8390;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8445;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8580;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045e2e9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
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
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x140390161: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14248600e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14248601f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422a22bd: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422a22df: cmp r15, rax
    *(bytes<0>*)<sym> = 0x44c974d8db97fc51;

    // 0x1422a22e5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2813;

    // 0x1422a22f5: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf7a0cc1ee0d9f7f8;

    // 0x1422a22fb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x1422a230b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x51826ea691e932a2;

    // 0x1422a2311: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x1422a2321: cmp r15, rax
    *(bytes<0>*)<sym> = 0x51826ea691e932a1;

    // 0x1422a232a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2903;

    // 0x1422a233a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x44c974d8db97fc52;

    // 0x1422a2343: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2935;

    // 0x1422a238f: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1422a2399: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xb5;
    *(uint8_t*)0x7fff001fed7e = 0x50;
    *(uint8_t*)0x7fff001fed7d = 0x44;
    *(uint8_t*)0x7fff001fed7c = 0xb3;
    *(uint8_t*)0x7fff001fed7b = 0x68;
    *(uint8_t*)0x7fff001fed7a = 0xfa;
    *(uint8_t*)0x7fff001fed79 = 0x95;
    *(uint64_t*)0x7fff001fed78 = v3035;

    // 0x1422a23ac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t297;
    *(uint8_t*)0x7fff001fedee = t298;
    *(uint8_t*)0x7fff001feded = t299;
    *(uint8_t*)0x7fff001fedec = t300;
    *(uint8_t*)0x7fff001fedeb = t301;
    *(uint8_t*)0x7fff001fedea = t302;
    *(uint8_t*)0x7fff001fede9 = t303;
    *(uint64_t*)0x7fff001fede8 = v3050;

    // 0x1422a23b4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t304;
    *(uint8_t*)0x7fff001fecf6 = t305;
    *(uint8_t*)0x7fff001fecf5 = t306;
    *(uint8_t*)0x7fff001fecf4 = t307;
    *(uint8_t*)0x7fff001fecf3 = t308;
    *(uint8_t*)0x7fff001fecf2 = t309;
    *(uint8_t*)0x7fff001fecf1 = t310;
    *(uint64_t*)0x7fff001fecf0 = v3063;

    // 0x1422a23bf: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3076;

    // 0x1422a23ca: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t311;
    *(uint8_t*)0x7fff001fedfe = t312;
    *(uint8_t*)0x7fff001fedfd = t313;
    *(uint8_t*)0x7fff001fedfc = t314;
    *(uint8_t*)0x7fff001fedfb = t315;
    *(uint8_t*)0x7fff001fedfa = t316;
    *(uint8_t*)0x7fff001fedf9 = t317;
    *(uint64_t*)0x7fff001fedf8 = v3089;

    // 0x1422a23d5: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v3102;

    // 0x1422a23e0: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3115;

    // 0x1422a23ee: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t325;
    *(uint8_t*)0x7fff001fed9e = t326;
    *(uint8_t*)0x7fff001fed9d = t327;
    *(uint8_t*)0x7fff001fed9c = t328;
    *(uint8_t*)0x7fff001fed9b = t329;
    *(uint8_t*)0x7fff001fed9a = t330;
    *(uint8_t*)0x7fff001fed99 = t331;
    *(uint64_t*)0x7fff001fed98 = v3128;

    // 0x1422a23fc: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3141;

    // 0x1422a240e: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
    *(uint64_t*)0x7fff001fee20 = v3156;

    // 0x1422a2419: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t339;
    *(uint8_t*)0x7fff001fecee = t340;
    *(uint8_t*)0x7fff001feced = t341;
    *(uint8_t*)0x7fff001fecec = t342;
    *(uint8_t*)0x7fff001feceb = t343;
    *(uint8_t*)0x7fff001fecea = t344;
    *(uint8_t*)0x7fff001fece9 = t345;
    *(uint64_t*)0x7fff001fece8 = v3169;

    // 0x1422a2427: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t346;
    *(uint8_t*)0x7fff001fedbe = t347;
    *(uint8_t*)0x7fff001fedbd = t348;
    *(uint8_t*)0x7fff001fedbc = t349;
    *(uint8_t*)0x7fff001fedbb = t350;
    *(uint8_t*)0x7fff001fedba = t351;
    *(uint8_t*)0x7fff001fedb9 = t352;
    *(uint64_t*)0x7fff001fedb8 = v3182;

    // 0x1422a2432: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t353;
    *(uint8_t*)0x7fff001fece6 = t354;
    *(uint8_t*)0x7fff001fece5 = t355;
    *(uint8_t*)0x7fff001fece4 = t356;
    *(uint8_t*)0x7fff001fece3 = t357;
    *(uint8_t*)0x7fff001fece2 = t358;
    *(uint8_t*)0x7fff001fece1 = t359;
    *(uint64_t*)0x7fff001fece0 = v3195;

    // 0x1422a2440: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t360;
    *(uint8_t*)0x7fff001fedce = t361;
    *(uint8_t*)0x7fff001fedcd = t362;
    *(uint8_t*)0x7fff001fedcc = t363;
    *(uint8_t*)0x7fff001fedcb = t364;
    *(uint8_t*)0x7fff001fedca = t365;
    *(uint8_t*)0x7fff001fedc9 = t366;
    *(uint64_t*)0x7fff001fedc8 = v3208;

    // 0x1422a244e: mov qword ptr [r11 + rdi], rbx
    *(uint8_t*)0x7fff001fecd7 = t332;
    *(uint8_t*)0x7fff001fecd6 = t333;
    *(uint8_t*)0x7fff001fecd5 = t334;
    *(uint8_t*)0x7fff001fecd4 = t335;
    *(uint8_t*)0x7fff001fecd3 = t336;
    *(uint8_t*)0x7fff001fecd2 = t337;
    *(uint8_t*)0x7fff001fecd1 = t338;
    *(uint64_t*)0x7fff001fecd0 = v3156;

    // 0x1422a2486: mov qword ptr [r11 + rdi], rax
    *(uint8_t*)0x7fff001fecd7 = t311;
    *(uint8_t*)0x7fff001fecd6 = t312;
    *(uint8_t*)0x7fff001fecd5 = t313;
    *(uint8_t*)0x7fff001fecd4 = t314;
    *(uint8_t*)0x7fff001fecd3 = t315;
    *(uint8_t*)0x7fff001fecd2 = t316;
    *(uint8_t*)0x7fff001fecd1 = t317;
    *(uint64_t*)0x7fff001fecd0 = v3089;

    // 0x1422a24be: mov qword ptr [r11 + rdi], r10
    *(uint8_t*)0x7fff001fecd7 = t367;
    *(uint8_t*)0x7fff001fecd6 = t368;
    *(uint8_t*)0x7fff001fecd5 = t369;
    *(uint8_t*)0x7fff001fecd4 = t370;
    *(uint8_t*)0x7fff001fecd3 = t371;
    *(uint8_t*)0x7fff001fecd2 = t372;
    *(uint8_t*)0x7fff001fecd1 = t373;
    *(uint64_t*)0x7fff001fecd0 = v3154;

    // 0x1422a24f6: mov qword ptr [r10 + rdi], rsi
    *(uint64_t*)0x7fff001fecd0 = v3076;

    // 0x1422a2532: mov qword ptr [r10 + rdi], rax
    *(uint8_t*)0x7fff001fecd7 = t374;
    *(uint8_t*)0x7fff001fecd6 = t375;
    *(uint8_t*)0x7fff001fecd5 = t376;
    *(uint8_t*)0x7fff001fecd4 = t377;
    *(uint8_t*)0x7fff001fecd3 = t378;
    *(uint8_t*)0x7fff001fecd2 = t379;
    *(uint8_t*)0x7fff001fecd1 = t380;
    *(uint64_t*)0x7fff001fecd0 = v3471;

    // 0x1422a256d: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecd7 = t353;
    *(uint8_t*)0x7fff001fecd6 = t354;
    *(uint8_t*)0x7fff001fecd5 = t355;
    *(uint8_t*)0x7fff001fecd4 = t356;
    *(uint8_t*)0x7fff001fecd3 = t357;
    *(uint8_t*)0x7fff001fecd2 = t358;
    *(uint8_t*)0x7fff001fecd1 = t359;
    *(uint64_t*)0x7fff001fecd0 = v3195;

    // 0x1422a25a5: mov qword ptr [rdi + rsi], r14
    *(uint8_t*)0x7fff001fecd7 = t339;
    *(uint8_t*)0x7fff001fecd6 = t340;
    *(uint8_t*)0x7fff001fecd5 = t341;
    *(uint8_t*)0x7fff001fecd4 = t342;
    *(uint8_t*)0x7fff001fecd3 = t343;
    *(uint8_t*)0x7fff001fecd2 = t344;
    *(uint8_t*)0x7fff001fecd1 = t345;
    *(uint64_t*)0x7fff001fecd0 = v3169;

    // 0x1422a25dd: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fecd7 = t346;
    *(uint8_t*)0x7fff001fecd6 = t347;
    *(uint8_t*)0x7fff001fecd5 = t348;
    *(uint8_t*)0x7fff001fecd4 = t349;
    *(uint8_t*)0x7fff001fecd3 = t350;
    *(uint8_t*)0x7fff001fecd2 = t351;
    *(uint8_t*)0x7fff001fecd1 = t352;
    *(uint64_t*)0x7fff001fecd0 = v3182;

    // 0x1422a2651: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecd7 = t381;
    *(uint8_t*)0x7fff001fecd6 = t382;
    *(uint8_t*)0x7fff001fecd5 = t383;
    *(uint8_t*)0x7fff001fecd4 = t384;
    *(uint8_t*)0x7fff001fecd3 = t385;
    *(uint8_t*)0x7fff001fecd2 = t386;
    *(uint8_t*)0x7fff001fecd1 = t387;
    *(uint64_t*)0x7fff001fecd0 = v3793;

    // 0x1422a268d: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecd7 = t388;
    *(uint8_t*)0x7fff001fecd6 = t389;
    *(uint8_t*)0x7fff001fecd5 = t390;
    *(uint8_t*)0x7fff001fecd4 = t391;
    *(uint8_t*)0x7fff001fecd3 = t392;
    *(uint8_t*)0x7fff001fecd2 = t393;
    *(uint8_t*)0x7fff001fecd1 = t394;
    *(uint64_t*)0x7fff001fecd0 = v3857;

    // 0x1422a270a: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xc7;
    *(uint8_t*)0x7fff001fed86 = 0x58;
    *(uint8_t*)0x7fff001fed85 = 0xe;
    *(uint8_t*)0x7fff001fed84 = 0xd0;
    *(uint8_t*)0x7fff001fed83 = 0x8c;
    *(uint8_t*)0x7fff001fed82 = 0x1a;
    *(uint8_t*)0x7fff001fed81 = 0x20;
    *(uint64_t*)0x7fff001fed80 = v3985;

    // 0x1422a274b: mov qword ptr [rdi + r10], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4035;

    // 0x1422a277b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3517;

    // 0x1422a2899: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x3e;
    *(uint8_t*)0x7fff001fed36 = 0x30;
    *(uint8_t*)0x7fff001fed35 = 0xb6;
    *(uint8_t*)0x7fff001fed34 = 0x28;
    *(uint8_t*)0x7fff001fed33 = 0x95;
    *(uint8_t*)0x7fff001fed32 = 0x9a;
    *(uint8_t*)0x7fff001fed31 = 0x68;
    *(uint64_t*)0x7fff001fed30 = v4452;

    // 0x1422a28c7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x58;
    *(uint8_t*)0x7fff001fed1e = 0x68;
    *(uint8_t*)0x7fff001fed1d = 0xb0;
    *(uint8_t*)0x7fff001fed1c = 0xa7;
    *(uint8_t*)0x7fff001fed1b = 0xe5;
    *(uint8_t*)0x7fff001fed1a = 0x62;
    *(uint8_t*)0x7fff001fed19 = 0xb;
    *(uint64_t*)0x7fff001fed18 = v4510;

    // 0x1422a28de: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x1d1d9a8a;

    // 0x1422a28fd: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xcf;
    *(uint8_t*)0x7fff001fed26 = 0x59;
    *(uint8_t*)0x7fff001fed25 = 0x55;
    *(uint8_t*)0x7fff001fed24 = 0xcc;
    *(uint8_t*)0x7fff001fed23 = 0x5e;
    *(uint8_t*)0x7fff001fed22 = 0x9f;
    *(uint8_t*)0x7fff001fed21 = 0x59;
    *(uint64_t*)0x7fff001fed20 = v4573;

    // 0x1422a2908: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v4592;

    // 0x1422a2a37: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4966f2a89f1c78fb;

    // 0x1422a2a76: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4352;

    // 0x1422a2a7c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5016;

    // 0x1422a2b61: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5280;

    // 0x1422a2b74: and eax, edx
    *(bytes<0>*)<sym> = t395;

    // 0x1422a2b79: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t396;
    *(uint8_t*)0x7fff001fee1e = t397;
    *(uint8_t*)0x7fff001fee1d = t398;
    *(uint8_t*)0x7fff001fee1c = t399;
    *(uint8_t*)0x7fff001fee1b = t400;
    *(uint8_t*)0x7fff001fee1a = t401;
    *(uint8_t*)0x7fff001fee19 = t402;
    *(uint64_t*)0x7fff001fee18 = v5309;

    // 0x1422a2bac: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t403;
    *(uint8_t*)0x7fff001fed0e = t404;
    *(uint8_t*)0x7fff001fed0d = t405;
    *(uint8_t*)0x7fff001fed0c = t406;
    *(uint8_t*)0x7fff001fed0b = t407;
    *(uint8_t*)0x7fff001fed0a = t408;
    *(uint8_t*)0x7fff001fed09 = t409;
    *(uint64_t*)0x7fff001fed08 = v5380;

    // 0x1422a2c77: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0xd2;
    *(uint8_t*)0x7fff001fedd6 = 0x10;
    *(uint8_t*)0x7fff001fedd5 = 0x74;
    *(uint8_t*)0x7fff001fedd4 = 0x3f;
    *(uint8_t*)0x7fff001fedd3 = 0xfa;
    *(uint8_t*)0x7fff001fedd2 = 0xa5;
    *(uint8_t*)0x7fff001fedd1 = 0x77;
    *(uint64_t*)0x7fff001fedd0 = v4529;

    // 0x1422a2c9a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5663;

    // 0x1422a2cf9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd13061858acdfc95;

    // 0x1422a2d0d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5781;

    // 0x1422a2d43: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x4d;
    *(uint8_t*)0x7fff001fed16 = 0x2a;
    *(uint8_t*)0x7fff001fed15 = 0x89;
    *(uint8_t*)0x7fff001fed14 = 0xe9;
    *(uint8_t*)0x7fff001fed13 = 0xa3;
    *(uint8_t*)0x7fff001fed12 = 0x26;
    *(uint8_t*)0x7fff001fed11 = 0xc8;
    *(uint64_t*)0x7fff001fed10 = v5852;

    // 0x1422a2e31: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v6122;

    // 0x1422a2e7f: cmp r14, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x1422a2e96: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6231;

    // 0x1422a2ec9: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t411;
    *(uint8_t*)0x7fff001fed3e = t412;
    *(uint8_t*)0x7fff001fed3d = t413;
    *(uint8_t*)0x7fff001fed3c = t414;
    *(uint8_t*)0x7fff001fed3b = t415;
    *(uint8_t*)0x7fff001fed3a = t416;
    *(uint8_t*)0x7fff001fed39 = t417;
    *(uint64_t*)0x7fff001fed38 = v6302;

    // 0x1422a2f0a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t418;
    *(uint8_t*)0x7fff001fed46 = t419;
    *(uint8_t*)0x7fff001fed45 = t420;
    *(uint8_t*)0x7fff001fed44 = t421;
    *(uint8_t*)0x7fff001fed43 = t422;
    *(uint8_t*)0x7fff001fed42 = t423;
    *(uint8_t*)0x7fff001fed41 = t424;
    *(uint64_t*)0x7fff001fed40 = v6394;

    // 0x1422a2f22: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6419;

    // 0x1422a2f44: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t425;
    *(uint8_t*)0x7fff001fed4e = t426;
    *(uint8_t*)0x7fff001fed4d = t427;
    *(uint8_t*)0x7fff001fed4c = t428;
    *(uint8_t*)0x7fff001fed4b = t429;
    *(uint8_t*)0x7fff001fed4a = t430;
    *(uint8_t*)0x7fff001fed49 = t431;
    *(uint64_t*)0x7fff001fed48 = v6443;

    // 0x1422a2f55: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6493;

    // 0x1422a2f63: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6512;

    // 0x1422a2f8f: lea r10d, [rsi + rax]
    *(bytes<0>*)<sym> = t432;

    // 0x1422a2fbe: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6635;

    // 0x1422a2fcd: and edx, eax
    *(bytes<0>*)<sym> = t433;

    // 0x1422a2fcf: and r10d, eax
    *(bytes<0>*)<sym> = t433;

    // 0x1422a2fe6: cmp r12d, edx
    *(bytes<0>*)<sym> = t434;

    // 0x1422a2fef: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a2ff6: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t435;

    // 0x1422a2ff9: add edx, r14d
    *(bytes<0>*)<sym> = t436;

    // 0x1422a300d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t437;
    *(uint8_t*)0x7fff001fed5e = t438;
    *(uint8_t*)0x7fff001fed5d = t439;
    *(uint8_t*)0x7fff001fed5c = t440;
    *(uint8_t*)0x7fff001fed5b = t441;
    *(uint8_t*)0x7fff001fed5a = t442;
    *(uint8_t*)0x7fff001fed59 = t443;
    *(uint64_t*)0x7fff001fed58 = v6771;

    // 0x1422a3019: and r12d, edx
    *(bytes<0>*)<sym> = t444;

    // 0x1422a301c: mov dword ptr [rbp - 0x7c], r12d
    *(uint8_t*)0x7fff001fedb7 = t445;
    *(uint8_t*)0x7fff001fedb6 = t446;
    *(uint8_t*)0x7fff001fedb5 = t447;
    *(uint8_t*)0x7fff001fedb4 = t448;
    *(uint32_t*)0x7fff001fedb4 = v6791;

    // 0x1422a3020: and eax, edx
    *(bytes<0>*)<sym> = t444;

    // 0x1422a3022: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t449;
    *(uint8_t*)0x7fff001fedb2 = t450;
    *(uint8_t*)0x7fff001fedb1 = t451;
    *(uint8_t*)0x7fff001fedb0 = t452;
    *(uint32_t*)0x7fff001fedb0 = v6806;

    // 0x1422a302c: cmp edi, r12d
    *(bytes<0>*)<sym> = t453;

    // 0x1422a3033: add ecx, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x1422a3036: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t455;

    // 0x1422a3052: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6871;

    // 0x1422a3084: cmp qword ptr [rbp - 0xe0], rdi
    *(bytes<0>*)<sym> = v6493;

    // 0x1422a3091: cmp rdi, r9
    *(bytes<0>*)<sym> = v6936;

    // 0x1422a30ad: mov dword ptr [rdi + r12], r10d
    *(uint32_t*)0x7fff001fecd0 = 0x1d1d9a8a;

    // 0x1422a30da: cmp dword ptr [rbp - 0x80], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a3104: movups xmmword ptr [rdi + rbx], xmm0
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint8_t*)0x7fff001fecd8 = 0xff;
    *(uint8_t*)0x7fff001fecd7 = 0xcf;
    *(uint8_t*)0x7fff001fecd6 = 0x59;
    *(uint8_t*)0x7fff001fecd5 = 0x55;
    *(uint8_t*)0x7fff001fecd4 = 0xcc;
    *(uint8_t*)0x7fff001fecd3 = 0x5e;
    *(uint8_t*)0x7fff001fecd2 = 0x9f;
    *(uint8_t*)0x7fff001fecd1 = 0x59;
    *(uint128_t*)0x7fff001fecd0 = 0xffffffffffffffffcf5955cc5e9f5952;

    // 0x1422a310e: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a312a: movzx eax, dl
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x1422a3167: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v7203;

    // 0x1422a31be: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7330;

    // 0x1422a31d3: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7354;

    // 0x1422a31da: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t465;
    *(uint8_t*)0x7fff001fedee = t466;
    *(uint8_t*)0x7fff001feded = t467;
    *(uint8_t*)0x7fff001fedec = t468;
    *(uint8_t*)0x7fff001fedeb = t469;
    *(uint8_t*)0x7fff001fedea = t470;
    *(uint8_t*)0x7fff001fede9 = t471;
    *(uint64_t*)0x7fff001fede8 = v7378;

    // 0x1422a3231: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t472;
    *(uint8_t*)0x7fff001fedde = t473;
    *(uint8_t*)0x7fff001feddd = t474;
    *(uint8_t*)0x7fff001feddc = t475;
    *(uint8_t*)0x7fff001feddb = t476;
    *(uint8_t*)0x7fff001fedda = t477;
    *(uint8_t*)0x7fff001fedd9 = t478;
    *(uint64_t*)0x7fff001fedd8 = v7488;

    // 0x1422a32f2: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t479;
    *(uint8_t*)0x7fff001fedfe = t480;
    *(uint8_t*)0x7fff001fedfd = t481;
    *(uint8_t*)0x7fff001fedfc = t482;
    *(uint8_t*)0x7fff001fedfb = t483;
    *(uint8_t*)0x7fff001fedfa = t484;
    *(uint8_t*)0x7fff001fedf9 = t485;
    *(uint64_t*)0x7fff001fedf8 = v7733;

    // 0x1422a337b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7869;

    // 0x1422a338c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t486;
    *(uint8_t*)0x7fff001fee06 = t487;
    *(uint8_t*)0x7fff001fee05 = t488;
    *(uint8_t*)0x7fff001fee04 = t489;
    *(uint8_t*)0x7fff001fee03 = t490;
    *(uint8_t*)0x7fff001fee02 = t491;
    *(uint8_t*)0x7fff001fee01 = t492;
    *(uint64_t*)0x7fff001fee00 = v7907;

    // 0x1422a33d5: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x400;

    // 0x1422a33df: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x1422a341b: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1422a3429: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1422a3433: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xfff80000;

    // 0x1422a3444: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t493;
    *(uint8_t*)0x7fff001fee46 = t494;
    *(uint8_t*)0x7fff001fee45 = t495;
    *(uint8_t*)0x7fff001fee44 = t496;
    *(uint8_t*)0x7fff001fee43 = t497;
    *(uint8_t*)0x7fff001fee42 = t498;
    *(uint8_t*)0x7fff001fee41 = t499;
    *(uint64_t*)0x7fff001fee40 = v8178;

    // 0x1422a344c: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v8193;

    // 0x1422a3451: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t507;
    *(uint8_t*)0x7fff001fee76 = t508;
    *(uint8_t*)0x7fff001fee75 = t509;
    *(uint8_t*)0x7fff001fee74 = t510;
    *(uint8_t*)0x7fff001fee73 = t511;
    *(uint8_t*)0x7fff001fee72 = t512;
    *(uint8_t*)0x7fff001fee71 = t513;
    *(uint64_t*)0x7fff001fee70 = v7609;

    // 0x1422a345a: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t514;
    *(uint8_t*)0x7fff001fee8e = t515;
    *(uint8_t*)0x7fff001fee8d = t516;
    *(uint8_t*)0x7fff001fee8c = t517;
    *(uint8_t*)0x7fff001fee8b = t518;
    *(uint8_t*)0x7fff001fee8a = t519;
    *(uint8_t*)0x7fff001fee89 = t520;
    *(uint64_t*)0x7fff001fee88 = v8217;

    // 0x1422a3463: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t521;
    *(uint8_t*)0x7fff001fee96 = t522;
    *(uint8_t*)0x7fff001fee95 = t523;
    *(uint8_t*)0x7fff001fee94 = t524;
    *(uint8_t*)0x7fff001fee93 = t525;
    *(uint8_t*)0x7fff001fee92 = t526;
    *(uint8_t*)0x7fff001fee91 = t527;
    *(uint64_t*)0x7fff001fee90 = v8230;

    // 0x1422a3468: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t528;
    *(uint8_t*)0x7fff001feeee = t529;
    *(uint8_t*)0x7fff001feeed = t530;
    *(uint8_t*)0x7fff001feeec = t531;
    *(uint8_t*)0x7fff001feeeb = t532;
    *(uint8_t*)0x7fff001feeea = t533;
    *(uint8_t*)0x7fff001feee9 = t534;
    *(uint64_t*)0x7fff001feee8 = v7790;

    // 0x1422a3470: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v7891;

    // 0x1422a347c: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t535;
    *(uint8_t*)0x7fff001fef36 = t536;
    *(uint8_t*)0x7fff001fef35 = t537;
    *(uint8_t*)0x7fff001fef34 = t538;
    *(uint8_t*)0x7fff001fef33 = t539;
    *(uint8_t*)0x7fff001fef32 = t540;
    *(uint8_t*)0x7fff001fef31 = t541;
    *(uint64_t*)0x7fff001fef30 = v8265;

    // 0x1422a348d: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0xff80000;

    // 0x1422a34d4: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v8390;

    // 0x1422a350c: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8445;

    // 0x1422a357f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v8580;

    // 0x1422a3607: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t556;
    *(uint8_t*)0x7fff001fefde = t557;
    *(uint8_t*)0x7fff001fefdd = t558;
    *(uint8_t*)0x7fff001fefdc = t559;
    *(uint8_t*)0x7fff001fefdb = t560;
    *(uint8_t*)0x7fff001fefda = t561;
    *(uint8_t*)0x7fff001fefd9 = t562;
    *(uint64_t*)0x7fff001fefd8 = v8716;

    // 0x1422a3638: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0xdd;
    *(uint64_t*)0x7fff001fefe0 = v8767;

    // 0x14045e2dc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x14045e2e1;

    // 0x14045e2e9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x14045e2ed;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;
```
