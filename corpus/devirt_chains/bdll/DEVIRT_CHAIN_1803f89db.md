# Devirtualized pseudocode — chain bdll_1803f89db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f89db` |
| seed | `0xd3ee556f1cdc5953` |
| insns_emulated | `4000` |
| expected_insns | `1935` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd9594a7e9659ae39` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1854 |
| raw mem_writes | 5585 |
| stmts after lifting | 3613 |
| constant-only writes before fold | 1842 |
| constant-only writes after fold  | 1842 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1228 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.56 |

## Final register state (meta.final_regs)

```
   rax = 0xeec33eb11e2423e3
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xd9594a7e9659ae3b
```

## CSE common sub-expressions

```
    t1 = (v3296 ^ v3294)
    t2 = (v3298 * v3294)
    t3 = (v3309 >> 0x3c)
    t4 = (v3318 >> 0x20)
    t5 = (v3320 >> (zext<64>(extract<7:0>(v3311)) & 0x3f))
    t6 = (v3327 ^ v3305)
    t7 = (v3349 * v3294)
    t8 = (v3364 ^ v3360)
    t9 = (v3366 * v3360)
   t10 = (v3377 >> 0x3c)
   t11 = (v3386 >> 0x20)
   t12 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
   t13 = (v3395 ^ v3373)
   t14 = (v3292 ^ v3411)
   t15 = (v3413 * v3411)
   t16 = (v3424 >> 0x3c)
   t17 = (v3433 >> 0x20)
   t18 = (v3435 >> (zext<64>(extract<7:0>(v3426)) & 0x3f))
   t19 = (v3409 * v3360)
   t20 = (v3442 ^ v3420)
   t21 = (v3453 * v3411)
   t22 = (v3460 ^ v3356)
   t23 = (v3473 ^ v3471)
   t24 = (v3486 * v3471)
   t25 = (v3497 >> 0x3c)
   t26 = (v3506 >> 0x20)
   t27 = (v3508 >> (zext<64>(extract<7:0>(v3499)) & 0x3f))
   t28 = (v3522 ^ v3464)
   t29 = (v3515 ^ v3493)
   t30 = (v3531 * v3471)
   t31 = (v3538 ^ v3356)
   t32 = (v3549 ^ v3542)
   t33 = (v3449 ^ v3356)
   t34 = (v3600 + v3582)
   t35 = (v3551 | v3524)
   t36 = concat(0x0, ((v3622 == 1) ? 0x1 : 0x0))
   t37 = (v3628 ^ v3626)
   t38 = (v3630 * v3626)
   t39 = (v3641 >> 0x3c)
   t40 = (v3650 >> 0x20)
   t41 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t42 = (v3659 ^ v3637)
   t43 = (v3666 * v3626)
   t44 = (v3673 ^ v3356)
   t45 = concat(0x0, ((v3699 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3745)
   t47 = (v3602 * v3753)
   t48 = (v3978 - v3937)
   t49 = (v3988 + v3937)
   t50 = (v4167 - v4174)
   t51 = (v4190 + v4182)
   t52 = (v4408 - v4204)
   t53 = (v4763 - v4204)
   t54 = (v4765 - v4431)
   t55 = (v4781 + v4773)
   t56 = (v4822 ^ v4820)
   t57 = (v4824 * v4820)
   t58 = (v4835 >> 0x3c)
   t59 = (v4844 >> 0x20)
   t60 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t61 = (v4853 ^ v4831)
   t62 = (v4899 * v4820)
   t63 = (v4912 ^ v4910)
   t64 = (v4914 * v4910)
   t65 = (v4925 >> 0x3c)
   t66 = (v4934 >> 0x20)
   t67 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
   t68 = (v4943 ^ v4921)
   t69 = (v4950 * v4910)
   t70 = (v4957 ^ v4906)
   t71 = (v4970 ^ v4968)
   t72 = (v4972 * v4968)
   t73 = (v4983 >> 0x3c)
   t74 = (v4992 >> 0x20)
   t75 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
   t76 = (v5008 ^ v4961)
   t77 = (v5001 ^ v4979)
   t78 = (v5017 * v4968)
   t79 = (v5024 ^ v4906)
   t80 = (v5035 ^ v5028)
   t81 = (v5053 + v4204)
   t82 = (v5063 - v5055)
   t83 = (v5037 | v5010)
   t84 = concat(0x0, ((v5095 == 1) ? 0x1 : 0x0))
   t85 = (v5101 ^ v5099)
   t86 = (v5103 * v5099)
   t87 = (v5114 >> 0x3c)
   t88 = (v5123 >> 0x20)
   t89 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t90 = (v5132 ^ v5110)
   t91 = (v5139 * v5099)
   t92 = concat(0x0, (((v5095 == 1) ? 0x1 : 0x0) & 0x1))
   t93 = (v5146 ^ v4906)
   t94 = concat(0x0, ((v5179 == 1) ? 0x1 : 0x0))
   t95 = (v4601 ^ v5185)
   t96 = (v5187 * v5185)
   t97 = (v5198 >> 0x3c)
   t98 = (v5207 >> 0x20)
   t99 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
  t100 = zext<?>(v5224)
  t101 = zext<?>(v5227)
  t102 = (v5216 ^ v5194)
  t103 = (v5235 * v5185)
  t104 = (v5242 ^ v4906)
  t105 = (v5246 - v4204)
  t106 = (v5253 - v4431)
  t107 = (v5269 - v5086)
  t108 = (v5285 + v5277)
  t109 = (v5055 + v4521)
  t110 = (v5295 + v5086)
  t111 = (v5311 + v5303)
  t112 = (v5287 * v5228)
  t113 = (v5313 + v5321)
  t114 = (v5370 ^ v3362)
  t115 = (v5396 - v5387)
  t116 = concat(extract<63:8>(v5277), 0xf8)
  t117 = concat(extract<63:8>(v5338), 0x0)
  t118 = (v5435 * v5394)
  t119 = (v5437 - v5387)
  t120 = (v5479 - v5475)
  t121 = (v5398 - v5475)
  t122 = (v5475 + v5387)
  t123 = (v5503 + v5513)
  t124 = (v5495 - v5513)
  t125 = (v5525 * v5325)
  t126 = (v5533 + v5517)
  t127 = (v5554 * v5556)
  t128 = (v5562 * v5556)
  t129 = (v5556 - v5568)
  t130 = (v5580 * v5570)
  t131 = (v5582 + v5568)
  t132 = (v5387 - v5586)
  t133 = (v5558 - v5586)
  t134 = (v5564 - v5586)
  t135 = (v5586 + v5596)
  t136 = (v5611 - v5596)
  t137 = (v5619 - v5596)
  t138 = (v5596 + v5582)
  t139 = (v5570 - v5651)
  t140 = (v5627 + v5680)
  t141 = (v5643 - v5680)
  t142 = (v5659 - v5680)
  t143 = (v5684 + v5710)
  t144 = (v5700 - v5710)
  t145 = (v5722 * v5730)
  t146 = (v5732 + v5714)
  t147 = (v5753 - v5746)
  t148 = (v5755 + v5763)
  t149 = (v5773 * v5765)
  t150 = (v4599 - v5775)
  t151 = (v5779 - v5746)
  t152 = (v5787 + v5763)
  t153 = (v5765 - v5775)
  t154 = (v5775 + v5746)
  t155 = (v5803 - v5819)
  t156 = (v5811 + v5819)
  t157 = (v5839 + v5831)
  t158 = (v5849 | v5708)
  t159 = (v5858 | v5667)
  t160 = (v5823 * v5860)
  t161 = (v5841 + v5867)
  t162 = (v5883 & v5879)
  t163 = (v5885 * 0x2)
  t164 = (v5879 + v5881)
  t165 = (v5903 - v5901)
  t166 = (v5923 & v5921)
  t167 = (v5911 & v5921)
  t168 = (v5913 & v5921)
  t169 = (v5946 >> 0x26)
  t170 = (v5881 >> 0x25)
  t171 = zext<?>(v5962)
  t172 = concat(0x0, (((~(v5979) & ~(v5983)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5998)
  t174 = zext<?>(v6051)
  t175 = zext<?>(v6071)
  t176 = zext<?>(v6080)
  t177 = (v6081 << 0x26)
  t178 = (v6089 | v5939)
  t179 = (v6124 * v6126)
  t180 = (v6126 - v6096)
  t181 = (v6140 * v6142)
  t182 = (v6096 + v6144)
  t183 = (v6165 - v6148)
  t184 = (v6116 + v6175)
  t185 = (v6128 - v6148)
  t186 = (v6148 + v6191)
  t187 = (v6195 - v6191)
  t188 = (v6191 + v6144)
  t189 = (v6132 - v6219)
  t190 = (v6203 + v6235)
  t191 = (v6227 - v6235)
  t192 = (v6247 * v5851)
  t193 = (v6255 + v6239)
  t194 = (v6305 * v6142)
  t195 = (v6313 * v6142)
  t196 = (v6297 + v6319)
  t197 = (v6307 * v6321)
  t198 = (v6327 - v6167)
  t199 = (v6347 - v6323)
  t200 = (v6363 + v6355)
  t201 = (v6373 * v6319)
  t202 = (v6379 * v6319)
  t203 = (v6375 + v6297)
  t204 = (v6381 + v6297)
  t205 = (v6385 - v6323)
  t206 = (v6393 - v6323)
  t207 = (v6321 - v6323)
  t208 = (v6323 + v6287)
  t209 = (v6401 - v6435)
  t210 = (v6409 - v6435)
  t211 = (v6417 - v6435)
  t212 = (v6425 + v6435)
  t213 = (v6447 - v6473)
  t214 = (v6455 - v6473)
  t215 = (v6463 + v6473)
  t216 = (v6485 - v6503)
  t217 = (v6493 + v6503)
  t218 = (v6523 + v6515)
  t219 = (v6507 * v6533)
  t220 = (v6525 + v6535)
  t221 = (v6558 + v6329)
  t222 = (v6560 * v6568)
  t223 = (v6339 + v6575)
  t224 = (v6602 * v6568)
  t225 = (v6633 - v6635)
  t226 = (v6645 + v6635)
  t227 = (v6657 - v6649)
  t228 = (v6667 + v6659)
  t229 = (v6689 - v6681)
  t230 = (v6681 + v4521)
  t231 = (v6707 + v6699)
  t232 = (v6709 + v6717)
  t233 = (v6740 + v6315)
  t234 = (v6315 - v6750)
  t235 = (v6762 + v6754)
  t236 = (v6754 - v6772)
  t237 = (v6784 + v6776)
  t238 = (v6776 - v6794)
  t239 = (v6806 + v6798)
  t240 = (v6808 * v6533)
  t241 = (v6309 + v4560)
  t242 = (v6820 + v6750)
  t243 = (v6828 + v6772)
  t244 = (v6836 + v6794)
  t245 = (v6844 + v6816)
  t246 = (v6860 + v6852)
  t247 = (v6862 + v5338)
  t248 = (v6941 ^ v6928)
  t249 = concat(0x0, (((~(v6975) & ~(v6979)) == 1) ? 0x1 : 0x0))
  t250 = (v6994 ^ v6928)
  t251 = (v6996 - v6943)
  t252 = (v7011 + v7003)
  t253 = (v7013 * v6981)
  t254 = (v6943 + v6913)
  t255 = (v7025 + v7021)
  t256 = zext<?>(v7504)
  t257 = concat(extract<63:8>(v7505), (extract<7:0>(v7502) ^ 0x1))
  t258 = concat(extract<63:8>(v7505), ((extract<7:0>(v7502) ^ 0x1) ^ 0x1))
  t259 = concat(extract<63:8>(v7505), 0x0)
  t260 = concat(extract<63:8>(v7505), 0x1)
  t261 = (v7713 + v7800)
  t262 = (v7840 * v6981)
  t263 = (v7865 & v7541)
  t264 = (v7874 + v7672)
  t265 = (v7876 & v7541)
  t266 = (v7852 >> 0x25)
  t267 = zext<?>(v7906)
  t268 = (v7907 << 0x25)
  t269 = (v7915 | v7884)
  t270 = (v7931 - v7922)
  t271 = concat(0xfb7ffdfffffffb, (extract<7:0>(v7502) ^ 0x1))
  t272 = concat(0xfb7ffdfffffffb, ((extract<7:0>(v7502) ^ 0x1) ^ 0x1))
  t273 = (v8354 ^ v6928)
  t274 = (v8365 + v8356)
  t275 = (v8381 + v8373)
  t276 = (v7922 + v8420)
  t277 = (v8927 ^ v6928)
  t278 = (v8929 + v6913)
  t279 = (v8944 - v8936)
  t280 = (v8954 + v8946)
  t281 = concat(0x0, (extract<7:0>(v7502) ^ 0x1))
  t282 = concat(0x0, ((extract<7:0>(v7502) ^ 0x1) ^ 0x1))
  t283 = (v9066 + v8946)
  t284 = (v9547 - v8964)
  t285 = (v9555 + v9543)
  t286 = (v8964 + v8936)
  t287 = (v9563 * v9579)
  t288 = (v9571 + v9581)
  t289 = zext<?>(v9998)
  t290 = (v10027 * v9999)
  t291 = (v10039 - v10035)
  t292 = (v10089 + v10041)
  t293 = (v10479 - v10035)
  t294 = (v10503 + v10495)
  t295 = (v9792 + v7594)
  t296 = (v10521 + v10035)
  t297 = (v10575 + v10567)
  t298 = (v10683 * v10685)
  t299 = (v10687 * v10654)
  t300 = (v10691 + v10685)
  t301 = zext<?>(v10805)
  t302 = (v10808 | v10716)
  t303 = -(v10810)
  t304 = (v10817 + v10806)
  t305 = (v10825 + 0x1ff)
  t306 = (v10806 + v10716)
  t307 = concat(0x0, ((v10858 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v10874)
  t309 = (v10833 & v10789)
  t310 = (v10875 << 0x25)
  t311 = (v10883 | v10890)
  t312 = (v10897 - v10798)
  t313 = (v10912 + v10798)
  t314 = (v10924 * v10926)
  t315 = (v10932 * v10926)
  t316 = (v10928 - v10916)
  t317 = (v10934 - v10916)
  t318 = (v10970 - v10966)
  t319 = (v10986 * v10634)
  t320 = (v11054 - v10916)
  t321 = (v11092 - v10966)
  t322 = (v11100 - v10988)
  t323 = (v10916 + v10966)
  t324 = (v11120 + v11122)
  t325 = (v10978 - v11122)
  t326 = (v11169 - v10916)
  t327 = (v11207 - v10966)
  t328 = (v11215 - v10988)
  t329 = (v11259 ^ v6928)
  t330 = (v11268 + v11261)
  t331 = zext<?>(v11280)
  t332 = zext<?>(v11285)
  t333 = zext<?>(v11294)
  t334 = zext<?>(v11297)
  t335 = (v11298 + (v11286 * 0x2))
  t336 = (v11278 + v11283)
  t337 = (v11307 - v11305)
  t338 = (v11270 ^ v11278)
  t339 = (v11326 >> 0x20)
  t340 = (v11278 >> 0x20)
  t341 = zext<?>(v11344)
  t342 = (v11352 - v11354)
  t343 = (v11354 + v11368)
  t344 = (v11319 - v11372)
  t345 = (v11380 * v9999)
  t346 = (v11392 & v11394)
  t347 = (v11309 & v11394)
  t348 = (v11283 >> 0x21)
  t349 = (v11335 >> 0x21)
  t350 = zext<?>(v11432)
  t351 = (v11311 & v11394)
  t352 = zext<?>(v11458)
  t353 = (v11459 << 0x21)
  t354 = (v11467 | v11441)
  t355 = (v11372 + v11388)
  t356 = (v11388 + v11368)
  t357 = (v11356 - v11489)
  t358 = (v11505 - v11481)
  t359 = (v11585 ^ v6928)
  t360 = (v11587 + v11594)
  t361 = (v11596 - v11581)
  t362 = (v11612 + v11604)
  t363 = (v11614 * v11633)
  t364 = (v11581 + v11635)
  t365 = (v11643 + v11645)
  t366 = (v11696 + v11581)
  t367 = -(v11698)
  t368 = (v11716 - v11645)
  t369 = -(v11581)
  t370 = (v11708 - v11635)
  t371 = (v11751 - v11635)
  t372 = (v11474 - v11852)
  t373 = concat(0x7fff001fee, (0x1 | ((v6954 == 1) ? 0x1 : 0x0)))
  t374 = zext<?>(v11942)
  t375 = zext<?>(v11947)
  t376 = (v11955 * v11854)
  t377 = zext<?>(v11970)
  t378 = concat(extract<63:8>(v11971), (extract<7:0>(v11968) ^ 0xd0))
  t379 = concat(extract<63:8>(v11971), ((extract<7:0>(v11968) ^ 0xd0) + 0x32))
  t380 = (v11990 >> (zext<64>(((extract<7:0>(v11968) ^ 0xd0) + 0x32)) & 0x3f))
  t381 = (v12001 >> (zext<64>(((extract<7:0>(v11968) ^ 0xd0) + 0x32)) & 0x3f))
  t382 = (v11966 + v11852)
  t383 = (v12003 - v11992)
  t384 = (v12041 + v11992)
  t385 = (v12053 * v11999)
  t386 = (v11999 - v12045)
  t387 = (v12055 - v12045)
  t388 = (v12071 - v12067)
  t389 = (v12087 * v11633)
  t390 = concat(extract<63:8>(v12093), (extract<7:0>(v12093) ^ 0x4d))
  t391 = concat(extract<63:8>(v12093), ((extract<7:0>(v12093) ^ 0x4d) + 0x73))
  t392 = (v12110 >> (zext<64>(((extract<7:0>(v12093) ^ 0x4d) + 0x73)) & 0x3f))
  t393 = (v12112 - v12045)
  t394 = (v12119 - v12067)
  t395 = (v12127 - v12089)
  t396 = (v12045 + v12067)
  t397 = (v12147 + v12149)
  t398 = (v12079 - v12149)
  t399 = (v12167 >> (zext<64>(((extract<7:0>(v12093) ^ 0x4d) + 0x73)) & 0x3f))
  t400 = (v12169 - v12045)
  t401 = (v12176 - v12067)
  t402 = (v12184 - v12089)
  t403 = (v12405 * v12413)
  t404 = (v12438 * v12413)
  t405 = (v12444 + v12440)
  t406 = (v12446 * v7687)
  t407 = (v12672 + v7594)
  t408 = (v12741 * v12545)
  t409 = (v12731 - v12749)
  t410 = (v12753 + v12761)
  t411 = (v12777 + v12769)
  t412 = (v12791 + v12761)
  t413 = (v12811 + v12749)
  t414 = (v12835 + v10611)
  t415 = (v12853 + v12843)
  t416 = (v13061 * v13059)
  t417 = (v13067 >> 0x20)
  t418 = (v13076 >> 0x3c)
  t419 = (v13069 >> (zext<64>(extract<7:0>(v13078)) & 0x3f))
  t420 = (v13085 ^ v13063)
  t421 = (v13092 * v13059)
  t422 = (v13099 ^ v13057)
  t423 = (v13110 * v13103)
  t424 = -(v13112)
  t425 = (v13128 * v13103)
  t426 = -(v13130)
  t427 = (v13146 * v13103)
  t428 = -(v13148)
  t429 = (v13164 * v13103)
  t430 = -(v13166)
  t431 = (v13182 * v13103)
  t432 = (v13188 ^ v13057)
  t433 = (v13190 ^ v13184)
  t434 = (v13204 * v13103)
  t435 = (v13210 - v13206)
  t436 = extract<63:56>(v2059)
  t437 = extract<55:48>(v2059)
  t438 = extract<47:40>(v2059)
  t439 = extract<39:32>(v2059)
  t440 = extract<31:24>(v2059)
  t441 = extract<23:16>(v2059)
  t442 = extract<15:8>(v2059)
  t443 = extract<63:56>(v2050)
  t444 = extract<55:48>(v2050)
  t445 = extract<47:40>(v2050)
  t446 = extract<39:32>(v2050)
  t447 = extract<31:24>(v2050)
  t448 = extract<23:16>(v2050)
  t449 = extract<15:8>(v2050)
  t450 = extract<63:56>(v2056)
  t451 = extract<55:48>(v2056)
  t452 = extract<47:40>(v2056)
  t453 = extract<39:32>(v2056)
  t454 = extract<31:24>(v2056)
  t455 = extract<23:16>(v2056)
  t456 = extract<15:8>(v2056)
  t457 = extract<63:56>(v2048)
  t458 = extract<55:48>(v2048)
  t459 = extract<47:40>(v2048)
  t460 = extract<39:32>(v2048)
  t461 = extract<31:24>(v2048)
  t462 = extract<23:16>(v2048)
  t463 = extract<15:8>(v2048)
  t464 = extract<63:56>(v2049)
  t465 = extract<55:48>(v2049)
  t466 = extract<47:40>(v2049)
  t467 = extract<39:32>(v2049)
  t468 = extract<31:24>(v2049)
  t469 = extract<23:16>(v2049)
  t470 = extract<15:8>(v2049)
  t471 = extract<63:56>(v2055)
  t472 = extract<55:48>(v2055)
  t473 = extract<47:40>(v2055)
  t474 = extract<39:32>(v2055)
  t475 = extract<31:24>(v2055)
  t476 = extract<23:16>(v2055)
  t477 = extract<15:8>(v2055)
  t478 = extract<63:56>(v2054)
  t479 = extract<55:48>(v2054)
  t480 = extract<47:40>(v2054)
  t481 = extract<39:32>(v2054)
  t482 = extract<31:24>(v2054)
  t483 = extract<23:16>(v2054)
  t484 = extract<15:8>(v2054)
  t485 = extract<63:56>(v2051)
  t486 = extract<55:48>(v2051)
  t487 = extract<47:40>(v2051)
  t488 = extract<39:32>(v2051)
  t489 = extract<31:24>(v2051)
  t490 = extract<23:16>(v2051)
  t491 = extract<15:8>(v2051)
  t492 = extract<63:56>(v2247)
  t493 = extract<55:48>(v2247)
  t494 = extract<47:40>(v2247)
  t495 = extract<39:32>(v2247)
  t496 = extract<31:24>(v2247)
  t497 = extract<23:16>(v2247)
  t498 = extract<15:8>(v2247)
  t499 = extract<63:56>(v2058)
  t500 = extract<55:48>(v2058)
  t501 = extract<47:40>(v2058)
  t502 = extract<39:32>(v2058)
  t503 = extract<31:24>(v2058)
  t504 = extract<23:16>(v2058)
  t505 = extract<15:8>(v2058)
  t506 = extract<63:56>(v2053)
  t507 = extract<55:48>(v2053)
  t508 = extract<47:40>(v2053)
  t509 = extract<39:32>(v2053)
  t510 = extract<31:24>(v2053)
  t511 = extract<23:16>(v2053)
  t512 = extract<15:8>(v2053)
  t513 = extract<63:56>(v2057)
  t514 = extract<55:48>(v2057)
  t515 = extract<47:40>(v2057)
  t516 = extract<39:32>(v2057)
  t517 = extract<31:24>(v2057)
  t518 = extract<23:16>(v2057)
  t519 = extract<15:8>(v2057)
  t520 = extract<63:56>(v3362)
  t521 = extract<55:48>(v3362)
  t522 = extract<47:40>(v3362)
  t523 = extract<39:32>(v3362)
  t524 = extract<31:24>(v3362)
  t525 = extract<23:16>(v3362)
  t526 = extract<15:8>(v3362)
  t527 = extract<63:56>(v3582)
  t528 = extract<55:48>(v3582)
  t529 = extract<47:40>(v3582)
  t530 = extract<39:32>(v3582)
  t531 = extract<31:24>(v3582)
  t532 = extract<23:16>(v3582)
  t533 = extract<15:8>(v3582)
  t534 = (v3677 - v3684)
  t535 = (extract<31:0>(v3703) & extract<31:0>(v3624))
  t536 = extract<63:56>(v3746)
  t537 = extract<55:48>(v3746)
  t538 = extract<47:40>(v3746)
  t539 = extract<39:32>(v3746)
  t540 = extract<31:24>(v3745)
  t541 = extract<23:16>(v3745)
  t542 = extract<15:8>(v3745)
  t543 = extract<63:56>(v4534)
  t544 = extract<55:48>(v4534)
  t545 = extract<47:40>(v4534)
  t546 = extract<39:32>(v4534)
  t547 = extract<31:24>(v4534)
  t548 = extract<23:16>(v4534)
  t549 = extract<15:8>(v4534)
  t550 = extract<63:56>(v4547)
  t551 = extract<55:48>(v4547)
  t552 = extract<47:40>(v4547)
  t553 = extract<39:32>(v4547)
  t554 = extract<31:24>(v4547)
  t555 = extract<23:16>(v4547)
  t556 = extract<15:8>(v4547)
  t557 = extract<63:56>(v4573)
  t558 = extract<55:48>(v4573)
  t559 = extract<47:40>(v4573)
  t560 = extract<39:32>(v4573)
  t561 = extract<31:24>(v4573)
  t562 = extract<23:16>(v4573)
  t563 = extract<15:8>(v4573)
  t564 = extract<63:56>(v4586)
  t565 = extract<55:48>(v4586)
  t566 = extract<47:40>(v4586)
  t567 = extract<39:32>(v4586)
  t568 = extract<31:24>(v4586)
  t569 = extract<23:16>(v4586)
  t570 = extract<15:8>(v4586)
  t571 = extract<63:56>(v4616)
  t572 = extract<55:48>(v4616)
  t573 = extract<47:40>(v4616)
  t574 = extract<39:32>(v4616)
  t575 = extract<31:24>(v4616)
  t576 = extract<23:16>(v4616)
  t577 = extract<15:8>(v4616)
  t578 = extract<63:56>(v4629)
  t579 = extract<55:48>(v4629)
  t580 = extract<47:40>(v4629)
  t581 = extract<39:32>(v4629)
  t582 = extract<31:24>(v4629)
  t583 = extract<23:16>(v4629)
  t584 = extract<15:8>(v4629)
  t585 = extract<63:56>(v4642)
  t586 = extract<55:48>(v4642)
  t587 = extract<47:40>(v4642)
  t588 = extract<39:32>(v4642)
  t589 = extract<31:24>(v4642)
  t590 = extract<23:16>(v4642)
  t591 = extract<15:8>(v4642)
  t592 = (v5157 - v5164)
  t593 = (((v5095 == 1) ? 0x1 : 0x0) & 0x1)
  t594 = zext<?>(v5223)
  t595 = (extract<31:0>(v5183) & v5224)
  t596 = extract<63:56>(v5228)
  t597 = extract<55:48>(v5228)
  t598 = extract<47:40>(v5228)
  t599 = extract<39:32>(v5228)
  t600 = extract<31:24>(v5227)
  t601 = extract<23:16>(v5227)
  t602 = extract<15:8>(v5227)
  t603 = extract<63:56>(v5338)
  t604 = extract<55:48>(v5338)
  t605 = extract<47:40>(v5338)
  t606 = extract<39:32>(v5338)
  t607 = extract<31:24>(v5338)
  t608 = extract<23:16>(v5338)
  t609 = extract<15:8>(v5338)
  t610 = (extract<31:0>(v5955) & 0x62faaa)
  t611 = (v5939 - v5932)
  t612 = (extract<31:0>(v5985) | v5962)
  t613 = (v5932 - v5925)
  t614 = extract<63:56>(v6016)
  t615 = extract<55:48>(v6016)
  t616 = extract<47:40>(v6016)
  t617 = extract<39:32>(v6016)
  t618 = extract<31:24>(v6016)
  t619 = extract<23:16>(v6016)
  t620 = extract<15:8>(v6016)
  t621 = extract<63:56>(v5537)
  t622 = extract<55:48>(v5537)
  t623 = extract<47:40>(v5537)
  t624 = extract<39:32>(v5537)
  t625 = extract<31:24>(v5537)
  t626 = extract<23:16>(v5537)
  t627 = extract<15:8>(v5537)
  t628 = extract<63:56>(v5736)
  t629 = extract<55:48>(v5736)
  t630 = extract<47:40>(v5736)
  t631 = extract<39:32>(v5736)
  t632 = extract<31:24>(v5736)
  t633 = extract<23:16>(v5736)
  t634 = extract<15:8>(v5736)
  t635 = (extract<31:0>(v5948) + zext<?>(v6008))
  t636 = extract<63:56>(v5871)
  t637 = extract<55:48>(v5871)
  t638 = extract<47:40>(v5871)
  t639 = extract<39:32>(v5871)
  t640 = extract<31:24>(v5871)
  t641 = extract<23:16>(v5871)
  t642 = extract<15:8>(v5871)
  t643 = (v6051 - v5998)
  t644 = (v6071 + 0x317d55)
  t645 = extract<63:56>(v6259)
  t646 = extract<55:48>(v6259)
  t647 = extract<47:40>(v6259)
  t648 = extract<39:32>(v6259)
  t649 = extract<31:24>(v6259)
  t650 = extract<23:16>(v6259)
  t651 = extract<15:8>(v6259)
  t652 = extract<63:56>(v6539)
  t653 = extract<55:48>(v6539)
  t654 = extract<47:40>(v6539)
  t655 = extract<39:32>(v6539)
  t656 = extract<31:24>(v6539)
  t657 = extract<23:16>(v6539)
  t658 = extract<15:8>(v6539)
  t659 = extract<63:56>(v6579)
  t660 = extract<55:48>(v6579)
  t661 = extract<47:40>(v6579)
  t662 = extract<39:32>(v6579)
  t663 = extract<31:24>(v6579)
  t664 = extract<23:16>(v6579)
  t665 = extract<15:8>(v6579)
  t666 = extract<63:56>(v6614)
  t667 = extract<55:48>(v6614)
  t668 = extract<47:40>(v6614)
  t669 = extract<39:32>(v6614)
  t670 = extract<31:24>(v6614)
  t671 = extract<23:16>(v6614)
  t672 = extract<15:8>(v6614)
  t673 = extract<63:56>(v6721)
  t674 = extract<55:48>(v6721)
  t675 = extract<47:40>(v6721)
  t676 = extract<39:32>(v6721)
  t677 = extract<31:24>(v6721)
  t678 = extract<23:16>(v6721)
  t679 = extract<15:8>(v6721)
  t680 = extract<63:56>(v6886)
  t681 = extract<55:48>(v6886)
  t682 = extract<47:40>(v6886)
  t683 = extract<39:32>(v6886)
  t684 = extract<31:24>(v6886)
  t685 = extract<23:16>(v6886)
  t686 = extract<15:8>(v6886)
  t687 = extract<63:56>(v6928)
  t688 = extract<55:48>(v6928)
  t689 = extract<47:40>(v6928)
  t690 = extract<39:32>(v6928)
  t691 = extract<31:24>(v6928)
  t692 = extract<23:16>(v6928)
  t693 = extract<15:8>(v6928)
  t694 = (v6928 - v6950)
  t695 = ((v6954 == 1) ? 0x1 : 0x0)
  t696 = (v6928 - v6964)
  t697 = extract<31:0>(v7502)
  t698 = (extract<7:0>(v7502) ^ 0x1)
  t699 = extract<63:56>(v7594)
  t700 = extract<55:48>(v7594)
  t701 = extract<47:40>(v7594)
  t702 = extract<39:32>(v7594)
  t703 = extract<31:24>(v7594)
  t704 = extract<23:16>(v7594)
  t705 = extract<15:8>(v7594)
  t706 = extract<63:56>(v7607)
  t707 = extract<55:48>(v7607)
  t708 = extract<47:40>(v7607)
  t709 = extract<39:32>(v7607)
  t710 = extract<31:24>(v7607)
  t711 = extract<23:16>(v7607)
  t712 = extract<15:8>(v7607)
  t713 = extract<63:56>(v7620)
  t714 = extract<55:48>(v7620)
  t715 = extract<47:40>(v7620)
  t716 = extract<39:32>(v7620)
  t717 = extract<31:24>(v7620)
  t718 = extract<23:16>(v7620)
  t719 = extract<15:8>(v7620)
  t720 = extract<63:56>(v7646)
  t721 = extract<55:48>(v7646)
  t722 = extract<47:40>(v7646)
  t723 = extract<39:32>(v7646)
  t724 = extract<31:24>(v7646)
  t725 = extract<23:16>(v7646)
  t726 = extract<15:8>(v7646)
  t727 = extract<63:56>(v7659)
  t728 = extract<55:48>(v7659)
  t729 = extract<47:40>(v7659)
  t730 = extract<39:32>(v7659)
  t731 = extract<31:24>(v7659)
  t732 = extract<23:16>(v7659)
  t733 = extract<15:8>(v7659)
  t734 = extract<63:56>(v7674)
  t735 = extract<55:48>(v7674)
  t736 = extract<47:40>(v7674)
  t737 = extract<39:32>(v7674)
  t738 = extract<31:24>(v7674)
  t739 = extract<23:16>(v7674)
  t740 = extract<15:8>(v7674)
  t741 = extract<63:56>(v7687)
  t742 = extract<55:48>(v7687)
  t743 = extract<47:40>(v7687)
  t744 = extract<39:32>(v7687)
  t745 = extract<31:24>(v7687)
  t746 = extract<23:16>(v7687)
  t747 = extract<15:8>(v7687)
  t748 = extract<63:56>(v7700)
  t749 = extract<55:48>(v7700)
  t750 = extract<47:40>(v7700)
  t751 = extract<39:32>(v7700)
  t752 = extract<31:24>(v7700)
  t753 = extract<23:16>(v7700)
  t754 = extract<15:8>(v7700)
  t755 = extract<63:56>(v7819)
  t756 = extract<55:48>(v7819)
  t757 = extract<47:40>(v7819)
  t758 = extract<39:32>(v7819)
  t759 = extract<31:24>(v7819)
  t760 = extract<23:16>(v7819)
  t761 = extract<15:8>(v7819)
  t762 = extract<63:56>(v7672)
  t763 = extract<55:48>(v7672)
  t764 = extract<47:40>(v7672)
  t765 = extract<39:32>(v7672)
  t766 = extract<31:24>(v7672)
  t767 = extract<23:16>(v7672)
  t768 = extract<15:8>(v7672)
  t769 = (v7884 - v7867)
  t770 = ((extract<31:0>(v7891) + 0xffffffff) + zext<?>(v7900))
  t771 = extract<63:56>(v7935)
  t772 = extract<55:48>(v7935)
  t773 = extract<47:40>(v7935)
  t774 = extract<39:32>(v7935)
  t775 = extract<31:24>(v7935)
  t776 = extract<23:16>(v7935)
  t777 = extract<15:8>(v7935)
  t778 = (extract<31:0>(v9996) & extract<31:0>(v9579))
  t779 = extract<63:56>(v9999)
  t780 = extract<55:48>(v9999)
  t781 = extract<47:40>(v9999)
  t782 = extract<39:32>(v9999)
  t783 = extract<31:24>(v9998)
  t784 = extract<23:16>(v9998)
  t785 = extract<15:8>(v9998)
  t786 = extract<63:56>(v10611)
  t787 = extract<55:48>(v10611)
  t788 = extract<47:40>(v10611)
  t789 = extract<39:32>(v10611)
  t790 = extract<31:24>(v10611)
  t791 = extract<23:16>(v10611)
  t792 = extract<15:8>(v10611)
  t793 = extract<63:56>(v10636)
  t794 = extract<55:48>(v10636)
  t795 = extract<47:40>(v10636)
  t796 = extract<39:32>(v10636)
  t797 = extract<63:56>(v10654)
  t798 = extract<55:48>(v10654)
  t799 = extract<47:40>(v10654)
  t800 = extract<39:32>(v10654)
  t801 = extract<63:56>(v10695)
  t802 = extract<55:48>(v10695)
  t803 = extract<47:40>(v10695)
  t804 = extract<39:32>(v10695)
  t805 = extract<31:24>(v10695)
  t806 = extract<23:16>(v10695)
  t807 = extract<15:8>(v10695)
  t808 = extract<31:0>(v7672)
  t809 = (v10841 - v10716)
  t810 = (v10841 - v10833)
  t811 = (extract<31:0>(v10864) - zext<?>(v10868))
  t812 = extract<31:0>(v11278)
  t813 = (v11280 & extract<31:0>(v11283))
  t814 = zext<?>(v11293)
  t815 = (v11294 & 0x1)
  t816 = (extract<31:0>(v11337) & extract<31:0>(v11328))
  t817 = (v11403 - v11396)
  t818 = ((extract<31:0>(v11417) + extract<31:0>(v11410)) + zext<?>(v11426))
  t819 = (v11403 - v11441)
  t820 = (v11432 - (v11344 + zext<?>(v11452)))
  t821 = extract<63:56>(v11871)
  t822 = extract<55:48>(v11871)
  t823 = extract<47:40>(v11871)
  t824 = extract<39:32>(v11871)
  t825 = extract<31:24>(v11871)
  t826 = extract<23:16>(v11871)
  t827 = extract<15:8>(v11871)
  t828 = extract<63:56>(v11884)
  t829 = extract<55:48>(v11884)
  t830 = extract<47:40>(v11884)
  t831 = extract<39:32>(v11884)
  t832 = extract<31:24>(v11884)
  t833 = extract<23:16>(v11884)
  t834 = extract<15:8>(v11884)
  t835 = extract<63:56>(v11251)
  t836 = extract<55:48>(v11251)
  t837 = extract<47:40>(v11251)
  t838 = extract<39:32>(v11251)
  t839 = extract<31:24>(v11251)
  t840 = extract<23:16>(v11251)
  t841 = extract<15:8>(v11251)
  t842 = extract<63:56>(v11569)
  t843 = extract<55:48>(v11569)
  t844 = extract<47:40>(v11569)
  t845 = extract<39:32>(v11569)
  t846 = extract<31:24>(v11569)
  t847 = extract<23:16>(v11569)
  t848 = extract<15:8>(v11569)
  t849 = extract<63:56>(v11835)
  t850 = extract<55:48>(v11835)
  t851 = extract<47:40>(v11835)
  t852 = extract<39:32>(v11835)
  t853 = extract<31:24>(v11835)
  t854 = extract<23:16>(v11835)
  t855 = extract<15:8>(v11835)
  t856 = (0x1 | ((v6954 == 1) ? 0x1 : 0x0))
  t857 = zext<?>(v11941)
  t858 = (v9998 & v11942)
  t859 = extract<31:0>(v11968)
  t860 = extract<63:56>(v12010)
  t861 = extract<55:48>(v12010)
  t862 = extract<47:40>(v12010)
  t863 = extract<39:32>(v12010)
  t864 = extract<31:24>(v12010)
  t865 = extract<23:16>(v12010)
  t866 = extract<15:8>(v12010)
  t867 = extract<63:56>(v12232)
  t868 = extract<55:48>(v12232)
  t869 = extract<47:40>(v12232)
  t870 = extract<39:32>(v12232)
  t871 = extract<31:24>(v12232)
  t872 = extract<23:16>(v12232)
  t873 = extract<15:8>(v12232)
  t874 = extract<63:56>(v12419)
  t875 = extract<55:48>(v12419)
  t876 = extract<47:40>(v12419)
  t877 = extract<39:32>(v12419)
  t878 = extract<31:24>(v12419)
  t879 = extract<23:16>(v12419)
  t880 = extract<15:8>(v12419)
  t881 = extract<63:56>(v12454)
  t882 = extract<55:48>(v12454)
  t883 = extract<47:40>(v12454)
  t884 = extract<39:32>(v12454)
  t885 = extract<31:24>(v12454)
  t886 = extract<23:16>(v12454)
  t887 = extract<15:8>(v12454)
  t888 = extract<63:56>(v12686)
  t889 = extract<55:48>(v12686)
  t890 = extract<47:40>(v12686)
  t891 = extract<39:32>(v12686)
  t892 = extract<31:24>(v12686)
  t893 = extract<23:16>(v12686)
  t894 = extract<15:8>(v12686)
  t895 = extract<63:56>(v12919)
  t896 = extract<55:48>(v12919)
  t897 = extract<47:40>(v12919)
  t898 = extract<39:32>(v12919)
  t899 = extract<31:24>(v12919)
  t900 = extract<23:16>(v12919)
  t901 = extract<15:8>(v12919)
  t902 = extract<63:56>(v12923)
  t903 = extract<55:48>(v12923)
  t904 = extract<47:40>(v12923)
  t905 = extract<39:32>(v12923)
  t906 = extract<31:24>(v12923)
  t907 = extract<23:16>(v12923)
  t908 = extract<15:8>(v12923)
  t909 = extract<63:56>(v12939)
  t910 = extract<55:48>(v12939)
  t911 = extract<47:40>(v12939)
  t912 = extract<39:32>(v12939)
  t913 = extract<31:24>(v12939)
  t914 = extract<23:16>(v12939)
  t915 = extract<15:8>(v12939)
  t916 = extract<63:56>(v12897)
  t917 = extract<55:48>(v12897)
  t918 = extract<47:40>(v12897)
  t919 = extract<39:32>(v12897)
  t920 = extract<31:24>(v12897)
  t921 = extract<23:16>(v12897)
  t922 = extract<15:8>(v12897)
  t923 = extract<63:56>(v12931)
  t924 = extract<55:48>(v12931)
  t925 = extract<47:40>(v12931)
  t926 = extract<39:32>(v12931)
  t927 = extract<31:24>(v12931)
  t928 = extract<23:16>(v12931)
  t929 = extract<15:8>(v12931)
  t930 = extract<7:0>(v13206)
  t931 = (0x2 * extract<7:0>(v13206))
  t932 = (0x3 * extract<7:0>(v13206))
  t933 = (0x4 * extract<7:0>(v13206))
  t934 = (0x5 * extract<7:0>(v13206))
  t935 = (0x6 * extract<7:0>(v13206))
  t936 = (0x7 * extract<7:0>(v13206))
  t937 = (0x8 * extract<7:0>(v13206))
  t938 = (0x9 * extract<7:0>(v13206))
  t939 = (0xa * extract<7:0>(v13206))
  t940 = (0xb * extract<7:0>(v13206))
  t941 = (0xc * extract<7:0>(v13206))
  t942 = (0xd * extract<7:0>(v13206))
  t943 = (0xe * extract<7:0>(v13206))
  t944 = (0xf * extract<7:0>(v13206))
  t945 = (0x10 * extract<7:0>(v13206))
  t946 = (0x11 * extract<7:0>(v13206))
  t947 = (0x12 * extract<7:0>(v13206))
  t948 = (0x13 * extract<7:0>(v13206))
  t949 = (0x14 * extract<7:0>(v13206))
  t950 = (0x15 * extract<7:0>(v13206))
  t951 = (0x16 * extract<7:0>(v13206))
  t952 = (0x17 * extract<7:0>(v13206))
  t953 = (0x18 * extract<7:0>(v13206))
  t954 = (0x19 * extract<7:0>(v13206))
  t955 = (0x1a * extract<7:0>(v13206))
  t956 = (0x1b * extract<7:0>(v13206))
  t957 = (0x1c * extract<7:0>(v13206))
  t958 = (0x1d * extract<7:0>(v13206))
  t959 = (0x1e * extract<7:0>(v13206))
  t960 = (0x1f * extract<7:0>(v13206))
  t961 = (0x20 * extract<7:0>(v13206))
  t962 = (0x21 * extract<7:0>(v13206))
  t963 = (0x22 * extract<7:0>(v13206))
  t964 = (0x23 * extract<7:0>(v13206))
  t965 = (0x24 * extract<7:0>(v13206))
  t966 = (0x25 * extract<7:0>(v13206))
  t967 = (0x26 * extract<7:0>(v13206))
  t968 = (0x27 * extract<7:0>(v13206))
  t969 = (0x28 * extract<7:0>(v13206))
  t970 = (0x29 * extract<7:0>(v13206))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ff78cc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810f9fd3: mov rbp, rsp
    rbp = v2770;

    // 0x1810f9fdd: mov rsi, r12
    rsi = v2673;

    // 0x1810f9fe0: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1810f9fe8: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1810f9ffb: mov rcx, r13
    rcx = v2809;

    // 0x1810f9ffe: sub rcx, r14
    rcx = v2811;

    // 0x1810fa001: mov r8, rcx
    r8 = v2813;

    // 0x1810fa044: imul r8, rdx
    r8 = v2821;

    // 0x1810fa05e: mov rdi, r14
    rdi = v2794;

    // 0x1810fa07a: or r15, r9
    r15 = v2918;

    // 0x1810fa080: mov r9, r14
    r9 = v2794;

    // 0x1810fa0a7: or r15, r11
    r15 = v3022;

    // 0x1810fa0ae: mov rax, r13
    rax = v2809;

    // 0x1810fa0b4: imul rax, rdx
    rax = v3049;

    // 0x1810fa0d4: or r15, r11
    r15 = v3074;

    // 0x1810fa0ec: or r15, rax
    r15 = v3149;

    // 0x1810fa0ef: mov rax, r13
    rax = v2809;

    // 0x1810fa0f5: imul rax, rdx
    rax = v3165;

    // 0x1810fa110: or r11, rdi
    r11 = v3190;

    // 0x1810fa125: or r11, rax
    r11 = v3250;

    // 0x1810fa132: mov r9, qword ptr [rsi + 0x178]
    r9 = v2057;

    // 0x1810fa143: mov r8, r9
    r8 = v3292;

    // 0x1810fa146: xor r8, rax
    r8 = t1;

    // 0x1810fa149: imul r8, rax
    r8 = t2;

    // 0x1810fa14d: mov rcx, r8
    rcx = v3305;

    // 0x1810fa150: shr rcx, 0x3c
    rcx = t3;

    // 0x1810fa154: mov rdi, r8
    rdi = v3305;

    // 0x1810fa157: shr rdi, 0x20
    rdi = t4;

    // 0x1810fa15b: shr rdi, cl
    rdi = t5;

    // 0x1810fa15e: imul r13, rdx
    r13 = v3284;

    // 0x1810fa169: xor rdi, r8
    rdi = t6;

    // 0x1810fa16c: imul rdi, rax
    rdi = t7;

    // 0x1810fa17a: mov r11, r9
    r11 = v3292;

    // 0x1810fa17d: mov rax, r9
    rax = v3292;

    // 0x1810fa180: xor rax, rdx
    rax = t8;

    // 0x1810fa183: imul rax, rdx
    rax = t9;

    // 0x1810fa187: mov rcx, rax
    rcx = v3373;

    // 0x1810fa18a: shr rcx, 0x3c
    rcx = t10;

    // 0x1810fa18e: mov r8, rax
    r8 = v3373;

    // 0x1810fa191: shr r8, 0x20
    r8 = t11;

    // 0x1810fa195: shr r8, cl
    r8 = t12;

    // 0x1810fa198: xor r8, rax
    r8 = t13;

    // 0x1810fa19b: mov r10, r8
    r10 = v3402;

    // 0x1810fa1a8: xor r9, rax
    r9 = t14;

    // 0x1810fa1ab: imul r9, rax
    r9 = t15;

    // 0x1810fa1af: mov rcx, r9
    rcx = v3420;

    // 0x1810fa1b2: shr rcx, 0x3c
    rcx = t16;

    // 0x1810fa1b6: mov r8, r9
    r8 = v3420;

    // 0x1810fa1b9: shr r8, 0x20
    r8 = t17;

    // 0x1810fa1bd: shr r8, cl
    r8 = t18;

    // 0x1810fa1c0: imul r10, rdx
    r10 = t19;

    // 0x1810fa1c4: xor r8, r9
    r8 = t20;

    // 0x1810fa1c7: imul r8, rax
    r8 = t21;

    // 0x1810fa1cb: xor r8, rdi
    r8 = t22;

    // 0x1810fa1d8: mov rdx, r11
    rdx = v3362;

    // 0x1810fa1df: xor rdx, rax
    rdx = t23;

    // 0x1810fa1e2: imul rdx, rax
    rdx = t24;

    // 0x1810fa1e6: mov rcx, rdx
    rcx = v3493;

    // 0x1810fa1e9: shr rcx, 0x3c
    rcx = t25;

    // 0x1810fa1ed: mov r9, rdx
    r9 = v3493;

    // 0x1810fa1f0: shr r9, 0x20
    r9 = t26;

    // 0x1810fa1f4: shr r9, cl
    r9 = t27;

    // 0x1810fa201: xor rcx, r8
    rcx = t28;

    // 0x1810fa204: xor r9, rdx
    r9 = t29;

    // 0x1810fa207: imul r9, rax
    r9 = t30;

    // 0x1810fa20b: xor r9, rdi
    r9 = t31;

    // 0x1810fa218: xor rax, r9
    rax = t32;

    // 0x1810fa22d: xor r10, rdi
    r10 = t33;

    // 0x1810fa241: add rdx, r10
    rdx = t34;

    // 0x1810fa246: or rax, rcx
    rax = t35;

    // 0x1810fa249: sete bl
    rbx = t36;

    // 0x1810fa256: mov r8, r11
    r8 = v3362;

    // 0x1810fa259: xor r8, rax
    r8 = t37;

    // 0x1810fa25c: imul r8, rax
    r8 = t38;

    // 0x1810fa260: mov rcx, r8
    rcx = v3637;

    // 0x1810fa263: shr rcx, 0x3c
    rcx = t39;

    // 0x1810fa267: mov r9, r8
    r9 = v3637;

    // 0x1810fa26a: shr r9, 0x20
    r9 = t40;

    // 0x1810fa26e: shr r9, cl
    r9 = t41;

    // 0x1810fa271: xor r9, r8
    r9 = t42;

    // 0x1810fa274: imul r9, rax
    r9 = t43;

    // 0x1810fa278: xor r9, rdi
    r9 = t44;

    // 0x1810fa28a: sete cl
    rcx = t45;

    // 0x1810fa28d: mov r9, rcx
    r9 = v3701;

    // 0x1810fa29a: mov rdi, r14
    rdi = v2794;

    // 0x1810fa29d: xor rdi, rax
    rdi = v3705;

    // 0x1810fa2a4: mov rcx, rdi
    rcx = v3716;

    // 0x1810fa2ab: mov r8, rdi
    r8 = v3716;

    // 0x1810fa2b2: shr r8, cl
    r8 = v3731;

    // 0x1810fa2b5: and r9d, ebx
    r9 = t46;

    // 0x1810fa2b8: mov r10, r9
    r10 = v3746;

    // 0x1810fa2d0: mov r9, r14
    r9 = v2794;

    // 0x1810fa2d3: xor r9, rax
    r9 = v3777;

    // 0x1810fa2da: mov rcx, r9
    rcx = v3788;

    // 0x1810fa2e1: mov rdi, r9
    rdi = v3788;

    // 0x1810fa302: mov rsi, rax
    rsi = v3837;

    // 0x1810fa313: mov r8, r14
    r8 = v2794;

    // 0x1810fa316: xor r8, rax
    r8 = v3857;

    // 0x1810fa31d: mov rcx, r8
    rcx = v3868;

    // 0x1810fa324: mov r9, r8
    r9 = v3868;

    // 0x1810fa345: mov rcx, rax
    rcx = v3917;

    // 0x1810fa34f: imul rdx, r10
    rdx = t47;

    // 0x1810fa35e: mov r13, r12
    r13 = v2796;

    // 0x1810fa377: sub r8, rdx
    r8 = t48;

    // 0x1810fa37a: imul r8, rax
    r8 = v3980;

    // 0x1810fa37e: mov rax, rsi
    rax = v3844;

    // 0x1810fa391: mov r10, r14
    r10 = v2794;

    // 0x1810fa394: xor r10, r9
    r10 = v4003;

    // 0x1810fa39b: mov rcx, r10
    rcx = v4014;

    // 0x1810fa3a2: mov r11, r10
    r11 = v4014;

    // 0x1810fa3dd: mov r9, rcx
    r9 = v4096;

    // 0x1810fa3ee: mov rsi, r14
    rsi = v2794;

    // 0x1810fa3f1: xor rsi, rax
    rsi = v4116;

    // 0x1810fa3f8: mov rcx, rsi
    rcx = v4127;

    // 0x1810fa3ff: mov r10, rsi
    r10 = v4127;

    // 0x1810fa413: add r8, rdx
    r8 = t49;

    // 0x1810fa416: sub r10, r8
    r10 = t50;

    // 0x1810fa423: add r11, r10
    r11 = t51;

    // 0x1810fa42a: add r11, r8
    r11 = v4174;

    // 0x1810fa437: mov rdi, r14
    rdi = v2794;

    // 0x1810fa43a: xor rdi, rax
    rdi = v4212;

    // 0x1810fa441: mov rcx, rdi
    rcx = v4223;

    // 0x1810fa448: mov rdx, rdi
    rdx = v4223;

    // 0x1810fa44f: shr rdx, cl
    rdx = v4238;

    // 0x1810fa45c: mov r8, r14
    r8 = v2794;

    // 0x1810fa45f: xor r8, rsi
    r8 = v4252;

    // 0x1810fa466: mov rcx, r8
    rcx = v4263;

    // 0x1810fa46d: mov r10, r8
    r10 = v4263;

    // 0x1810fa49f: mov rdi, r14
    rdi = v2794;

    // 0x1810fa4a2: xor rdi, rsi
    rdi = v4330;

    // 0x1810fa4a9: mov rcx, rdi
    rcx = v4341;

    // 0x1810fa4b0: mov r8, rdi
    r8 = v4341;

    // 0x1810fa4e5: sub r12, r11
    r12 = t52;

    // 0x1810fa4f2: imul r12, rsi
    r12 = v4410;

    // 0x1810fa506: mov rdi, r14
    rdi = v2794;

    // 0x1810fa509: xor rdi, rsi
    rdi = v4444;

    // 0x1810fa510: mov rcx, rdi
    rcx = v4455;

    // 0x1810fa517: mov r10, rdi
    r10 = v4455;

    // 0x1810fa53b: mov r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x1810fa53f: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x1810fa546: mov rcx, qword ptr [r8 + 8]
    rcx = v2059;

    // 0x1810fa551: mov rcx, qword ptr [r8 + 0x38]
    rcx = v2050;

    // 0x1810fa55c: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2234;

    // 0x1810fa564: mov rcx, qword ptr [r8 + 0x78]
    rcx = v2048;

    // 0x1810fa56f: mov rcx, qword ptr [r8 + 0x80]
    rcx = v2049;

    // 0x1810fa57d: mov r10, qword ptr [r8 + 0xa0]
    r10 = v2055;

    // 0x1810fa584: mov r9, qword ptr [r8 + 0xb8]
    r9 = v2054;

    // 0x1810fa58b: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2398;

    // 0x1810fa599: mov rcx, qword ptr [r8 + 0xc8]
    rcx = v2051;

    // 0x1810fa5a7: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2247;

    // 0x1810fa5b5: mov rcx, qword ptr [r8 + 0x120]
    rcx = v2058;

    // 0x1810fa5c0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2890;

    // 0x1810fa5d5: mov rsi, rcx
    rsi = v4674;

    // 0x1810fa5e6: mov rdi, r14
    rdi = v2794;

    // 0x1810fa5e9: xor rdi, rax
    rdi = v4694;

    // 0x1810fa5f0: mov rcx, rdi
    rcx = v4705;

    // 0x1810fa5f7: mov r8, rdi
    r8 = v4705;

    // 0x1810fa612: mov rax, r8
    rax = v4745;

    // 0x1810fa615: sub rax, r11
    rax = t53;

    // 0x1810fa618: sub rax, r12
    rax = t54;

    // 0x1810fa625: add rdi, rax
    rdi = t55;

    // 0x1810fa636: mov rsi, r13
    rsi = v3956;

    // 0x1810fa64d: mov rax, r9
    rax = v4601;

    // 0x1810fa650: xor rax, rdx
    rax = t56;

    // 0x1810fa653: imul rax, rdx
    rax = t57;

    // 0x1810fa657: mov rcx, rax
    rcx = v4831;

    // 0x1810fa65a: shr rcx, 0x3c
    rcx = t58;

    // 0x1810fa65e: mov r13, rax
    r13 = v4831;

    // 0x1810fa661: shr r13, 0x20
    r13 = t59;

    // 0x1810fa665: shr r13, cl
    r13 = t60;

    // 0x1810fa66f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3029;

    // 0x1810fa673: mov r8, qword ptr [rbp - 0x28]
    r8 = v3057;

    // 0x1810fa67b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3173;

    // 0x1810fa683: xor r13, rax
    r13 = t61;

    // 0x1810fa686: imul r13, rdx
    r13 = t62;

    // 0x1810fa694: mov r14, r9
    r14 = v4601;

    // 0x1810fa697: xor r14, rax
    r14 = t63;

    // 0x1810fa69a: imul r14, rax
    r14 = t64;

    // 0x1810fa69e: mov rcx, r14
    rcx = v4921;

    // 0x1810fa6a1: shr rcx, 0x3c
    rcx = t65;

    // 0x1810fa6a5: mov rdx, r14
    rdx = v4921;

    // 0x1810fa6a8: shr rdx, 0x20
    rdx = t66;

    // 0x1810fa6ac: shr rdx, cl
    rdx = t67;

    // 0x1810fa6af: xor rdx, r14
    rdx = t68;

    // 0x1810fa6b2: imul rdx, rax
    rdx = t69;

    // 0x1810fa6b6: xor rdx, r13
    rdx = t70;

    // 0x1810fa6c3: mov r14, r9
    r14 = v4601;

    // 0x1810fa6c6: xor r14, rax
    r14 = t71;

    // 0x1810fa6c9: imul r14, rax
    r14 = t72;

    // 0x1810fa6cd: mov rcx, r14
    rcx = v4979;

    // 0x1810fa6d0: shr rcx, 0x3c
    rcx = t73;

    // 0x1810fa6d4: mov r15, r14
    r15 = v4979;

    // 0x1810fa6d7: shr r15, 0x20
    r15 = t74;

    // 0x1810fa6db: shr r15, cl
    r15 = t75;

    // 0x1810fa6e8: xor rcx, rdx
    rcx = t76;

    // 0x1810fa6eb: xor r15, r14
    r15 = t77;

    // 0x1810fa6ee: imul r15, rax
    r15 = t78;

    // 0x1810fa6f2: xor r15, r13
    r15 = t79;

    // 0x1810fa6ff: xor rax, r15
    rax = t80;

    // 0x1810fa706: lea r14, [r12 + rdi]
    r14 = v4431;

    // 0x1810fa70a: add r14, r11
    r14 = t81;

    // 0x1810fa717: sub r15, r14
    r15 = t82;

    // 0x1810fa721: imul r15, rdx
    r15 = v5065;

    // 0x1810fa725: or rax, rcx
    rax = t83;

    // 0x1810fa728: sete dl
    rdx = t84;

    // 0x1810fa735: mov r8, r9
    r8 = v4601;

    // 0x1810fa738: xor r8, rax
    r8 = t85;

    // 0x1810fa73b: imul r8, rax
    r8 = t86;

    // 0x1810fa73f: mov rcx, r8
    rcx = v5110;

    // 0x1810fa742: shr rcx, 0x3c
    rcx = t87;

    // 0x1810fa746: mov rsi, r8
    rsi = v5110;

    // 0x1810fa749: shr rsi, 0x20
    rsi = t88;

    // 0x1810fa74d: shr rsi, cl
    rsi = t89;

    // 0x1810fa750: xor rsi, r8
    rsi = t90;

    // 0x1810fa753: imul rsi, rax
    rsi = t91;

    // 0x1810fa757: and dl, bl
    rdx = t92;

    // 0x1810fa759: xor rsi, r13
    rsi = t93;

    // 0x1810fa76b: sete cl
    rcx = t94;

    // 0x1810fa76e: mov r8, rcx
    r8 = v5181;

    // 0x1810fa77b: xor r9, rax
    r9 = t95;

    // 0x1810fa77e: imul r9, rax
    r9 = t96;

    // 0x1810fa782: mov rcx, r9
    rcx = v5194;

    // 0x1810fa785: shr rcx, 0x3c
    rcx = t97;

    // 0x1810fa789: mov rsi, r9
    rsi = v5194;

    // 0x1810fa78c: shr rsi, 0x20
    rsi = t98;

    // 0x1810fa790: shr rsi, cl
    rsi = t99;

    // 0x1810fa793: movzx ecx, dl
    rcx = t100;

    // 0x1810fa796: and r8d, ecx
    r8 = t101;

    // 0x1810fa799: xor rsi, r9
    rsi = t102;

    // 0x1810fa79c: imul rsi, rax
    rsi = t103;

    // 0x1810fa7a0: xor rsi, r13
    rsi = t104;

    // 0x1810fa7a3: sub rsi, r11
    rsi = t105;

    // 0x1810fa7a6: sub rsi, r12
    rsi = t106;

    // 0x1810fa7a9: sub rsi, rdi
    rsi = v5261;

    // 0x1810fa7ac: sub rsi, r15
    rsi = t107;

    // 0x1810fa7b9: add rax, rsi
    rax = t108;

    // 0x1810fa7bc: add r14, qword ptr [rbp - 0x40]
    r14 = t109;

    // 0x1810fa7c0: add r14, r15
    r14 = t110;

    // 0x1810fa7cd: add rcx, r14
    rcx = t111;

    // 0x1810fa7d0: imul rax, r8
    rax = t112;

    // 0x1810fa7d4: mov r14, r8
    r14 = v5228;

    // 0x1810fa7db: add rcx, rax
    rcx = t113;

    // 0x1810fa7ec: mov r15, qword ptr [rbp - 0x58]
    r15 = v3956;

    // 0x1810fa800: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4072;

    // 0x1810fa80b: xor rax, qword ptr [rbp - 0x78]
    rax = t114;

    // 0x1810fa80f: mov r8, qword ptr [rbp - 0x98]
    r8 = v4534;

    // 0x1810fa816: mov rdx, r8
    rdx = v5394;

    // 0x1810fa819: sub rdx, rax
    rdx = t115;

    // 0x1810fa81c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4674;

    // 0x1810fa820: or rbx, qword ptr [rbp - 0x88]
    rbx = v4418;

    // 0x1810fa827: mov sil, byte ptr [rbp - 1]
    rsi = t116;

    // 0x1810fa82b: mov cl, byte ptr [rbp - 0x48]
    rcx = t117;

    // 0x1810fa82e: or sil, cl
    rsi = t116;

    // 0x1810fa846: imul r9, r8
    r9 = t118;

    // 0x1810fa858: or rsi, rbx
    rsi = v5408;

    // 0x1810fa85b: imul rsi, rdx
    rsi = v5398;

    // 0x1810fa85f: sub r9, rax
    r9 = t119;

    // 0x1810fa862: sub r9, rsi
    r9 = t120;

    // 0x1810fa865: sub rdx, rsi
    rdx = t121;

    // 0x1810fa868: add rsi, rax
    rsi = t122;

    // 0x1810fa86b: mov r8, qword ptr [rbp - 0x20]
    r8 = v5073;

    // 0x1810fa86f: imul r9, r8
    r9 = v5487;

    // 0x1810fa873: add rsi, r9
    rsi = t123;

    // 0x1810fa876: sub rdx, r9
    rdx = t124;

    // 0x1810fa879: imul rdx, r14
    rdx = t125;

    // 0x1810fa87d: add rdx, rsi
    rdx = t126;

    // 0x1810fa880: mov r13, qword ptr [rbp - 0x10]
    r13 = v4096;

    // 0x1810fa884: or r13, qword ptr [rbp - 0xb8]
    r13 = v3960;

    // 0x1810fa895: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4547;

    // 0x1810fa89c: imul rsi, rdi
    rsi = t127;

    // 0x1810fa8aa: imul r9, rdi
    r9 = t128;

    // 0x1810fa8ae: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4642;

    // 0x1810fa8b2: sub rdi, rcx
    rdi = t129;

    // 0x1810fa8b5: mov r12, qword ptr [rbp - 0x70]
    r12 = v3746;

    // 0x1810fa8b9: mov r11, r12
    r11 = v5578;

    // 0x1810fa8bc: imul r11, rdi
    r11 = t130;

    // 0x1810fa8c0: lea r14, [r11 + rcx]
    r14 = t131;

    // 0x1810fa8c4: sub rax, r14
    rax = t132;

    // 0x1810fa8c7: imul rax, r13
    rax = v5588;

    // 0x1810fa8cf: sub rsi, r14
    rsi = t133;

    // 0x1810fa8d2: sub r9, r14
    r9 = t134;

    // 0x1810fa8d5: add r14, rax
    r14 = t135;

    // 0x1810fa8d8: sub rsi, rax
    rsi = t136;

    // 0x1810fa8db: sub r9, rax
    r9 = t137;

    // 0x1810fa8de: add rax, r11
    rax = t138;

    // 0x1810fa8e1: sub rdi, rax
    rdi = t139;

    // 0x1810fa8e4: mov r11, rbx
    r11 = v5408;

    // 0x1810fa8eb: imul rsi, rbx
    rsi = v5635;

    // 0x1810fa8ef: add r14, rsi
    r14 = t140;

    // 0x1810fa8f2: sub r9, rsi
    r9 = t141;

    // 0x1810fa8f5: sub rdi, rsi
    rdi = t142;

    // 0x1810fa8f8: mov rcx, r8
    rcx = v5511;

    // 0x1810fa8fb: imul r9, r8
    r9 = v5692;

    // 0x1810fa8ff: add r14, r9
    r14 = t143;

    // 0x1810fa902: sub rdi, r9
    rdi = t144;

    // 0x1810fa905: mov r8, qword ptr [rbp - 0x28]
    r8 = v5228;

    // 0x1810fa909: imul rdi, r8
    rdi = t145;

    // 0x1810fa90d: add rdi, r14
    rdi = t146;

    // 0x1810fa91d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4573;

    // 0x1810fa924: sub rbx, rax
    rbx = t147;

    // 0x1810fa931: add rbx, rsi
    rbx = t148;

    // 0x1810fa934: mov r9, r12
    r9 = v5578;

    // 0x1810fa937: imul r9, rbx
    r9 = t149;

    // 0x1810fa93b: sub r10, r9
    r10 = t150;

    // 0x1810fa93e: sub r10, rax
    r10 = t151;

    // 0x1810fa941: add r10, rsi
    r10 = t152;

    // 0x1810fa944: sub rbx, r9
    rbx = t153;

    // 0x1810fa947: add r9, rax
    r9 = t154;

    // 0x1810fa94a: imul r10, r13
    r10 = v5795;

    // 0x1810fa94e: sub rbx, r10
    rbx = t155;

    // 0x1810fa951: add r9, r10
    r9 = t156;

    // 0x1810fa95e: add r10, r9
    r10 = t157;

    // 0x1810fa961: mov rsi, r8
    rsi = v5730;

    // 0x1810fa964: or rsi, rcx
    rsi = t158;

    // 0x1810fa967: mov r13, rsi
    r13 = v5851;

    // 0x1810fa96a: or r13, r11
    r13 = t159;

    // 0x1810fa96d: imul rbx, r13
    rbx = t160;

    // 0x1810fa971: add r10, rbx
    r10 = t161;

    // 0x1810fa97e: mov rax, qword ptr [rbp - 0x78]
    rax = v3362;

    // 0x1810fa982: mov r9, rax
    r9 = v5881;

    // 0x1810fa985: and r9, r14
    r9 = t162;

    // 0x1810fa991: lea r9, [r11 + r9*2]
    r9 = t163;

    // 0x1810fa995: add r14, rax
    r14 = t164;

    // 0x1810fa998: mov r11, r14
    r11 = v5903;

    // 0x1810fa99b: sub r14, r9
    r14 = t165;

    // 0x1810fa9a8: mov rbx, rax
    rbx = v5881;

    // 0x1810fa9ab: and rbx, r9
    rbx = t166;

    // 0x1810fa9ae: and r11, r9
    r11 = t167;

    // 0x1810fa9b1: and r14, r9
    r14 = t168;

    // 0x1810fa9b4: mov r9, rax
    r9 = v5881;

    // 0x1810fa9b7: shr r9, 0x26
    r9 = t169;

    // 0x1810fa9bb: shr rax, 0x25
    rax = t170;

    // 0x1810fa9bf: and eax, 0x62faaa
    rax = t171;

    // 0x1810fa9ca: seta r15b
    r15 = t172;

    // 0x1810fa9ce: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3266;

    // 0x1810fa9d5: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3334;

    // 0x1810fa9e4: or r15d, eax
    r15 = t173;

    // 0x1810fa9ea: mov r12, qword ptr [rbp - 0x68]
    r12 = v2792;

    // 0x1810fa9ee: mov rax, qword ptr [rbp - 0x30]
    rax = v5338;

    // 0x1810faa00: adc r9d, 0
    r9 = t174;

    // 0x1810faa09: sub r9d, r15d
    r9 = t175;

    // 0x1810faa0c: add r9d, 0x317d55
    r9 = t176;

    // 0x1810faa13: shl r9, 0x26
    r9 = t177;

    // 0x1810faa17: or r9, r14
    r9 = t178;

    // 0x1810faa24: mov rax, qword ptr [rbp - 0x58]
    rax = v3956;

    // 0x1810faa42: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4586;

    // 0x1810faa49: imul r10, r14
    r10 = t179;

    // 0x1810faa4d: sub r14, r9
    r14 = t180;

    // 0x1810faa50: mov r15, r14
    r15 = v6132;

    // 0x1810faa53: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3746;

    // 0x1810faa57: imul r15, rcx
    r15 = t181;

    // 0x1810faa5b: add r9, r15
    r9 = t182;

    // 0x1810faa6b: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4603;

    // 0x1810faa75: sub r11, r9
    r11 = t183;

    // 0x1810faa78: add rdi, r11
    rdi = t184;

    // 0x1810faa7b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6183;

    // 0x1810faa80: sub r10, r9
    r10 = t185;

    // 0x1810faa83: add r9, rdi
    r9 = t186;

    // 0x1810faa86: sub r10, rdi
    r10 = t187;

    // 0x1810faa89: add rdi, r15
    rdi = t188;

    // 0x1810faa8c: sub r14, rdi
    r14 = t189;

    // 0x1810faa8f: imul r10, qword ptr [rbp - 0x18]
    r10 = v6211;

    // 0x1810faa94: add r9, r10
    r9 = t190;

    // 0x1810faa97: sub r14, r10
    r14 = t191;

    // 0x1810faa9a: imul r14, rsi
    r14 = t192;

    // 0x1810faa9e: add r14, r9
    r14 = t193;

    // 0x1810faad1: mov r15, rcx
    r15 = v6142;

    // 0x1810faad4: imul r9, rcx
    r9 = t194;

    // 0x1810faae2: imul r10, rcx
    r10 = t195;

    // 0x1810faae6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4616;

    // 0x1810faaed: lea r14, [r8 + rcx]
    r14 = t196;

    // 0x1810faaf1: imul r15, r14
    r15 = t197;

    // 0x1810faaf5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4629;

    // 0x1810faafc: sub rsi, rdx
    rsi = t198;

    // 0x1810fab0f: sub rdx, r15
    rdx = t199;

    // 0x1810fab1c: add rbx, rdx
    rbx = t200;

    // 0x1810fab29: imul rdx, rcx
    rdx = t201;

    // 0x1810fab37: imul rax, rcx
    rax = t202;

    // 0x1810fab3b: add rdx, r8
    rdx = t203;

    // 0x1810fab3e: add rax, r8
    rax = t204;

    // 0x1810fab41: sub rdx, r15
    rdx = t205;

    // 0x1810fab44: sub rax, r15
    rax = t206;

    // 0x1810fab47: sub r14, r15
    r14 = t207;

    // 0x1810fab4a: add r15, rdi
    r15 = t208;

    // 0x1810fab4d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5547;

    // 0x1810fab51: imul rbx, r8
    rbx = v6365;

    // 0x1810fab55: sub rdx, rbx
    rdx = t209;

    // 0x1810fab58: sub rax, rbx
    rax = t210;

    // 0x1810fab5b: sub r14, rbx
    r14 = t211;

    // 0x1810fab5e: add r15, rbx
    r15 = t212;

    // 0x1810fab61: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5408;

    // 0x1810fab65: imul rdx, rbx
    rdx = v6439;

    // 0x1810fab69: sub rax, rdx
    rax = t213;

    // 0x1810fab6c: sub r14, rdx
    r14 = t214;

    // 0x1810fab6f: add r15, rdx
    r15 = t215;

    // 0x1810fab72: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5073;

    // 0x1810fab76: imul rax, rdi
    rax = v6477;

    // 0x1810fab7a: sub r14, rax
    r14 = t216;

    // 0x1810fab7d: add r15, rax
    r15 = t217;

    // 0x1810fab8a: add rdx, r15
    rdx = t218;

    // 0x1810fab8d: mov r15, qword ptr [rbp - 0x28]
    r15 = v5228;

    // 0x1810fab91: imul r14, r15
    r14 = t219;

    // 0x1810fab95: add rdx, r14
    rdx = t220;

    // 0x1810fabaa: add rdx, rsi
    rdx = t221;

    // 0x1810fabad: or r13, qword ptr [rbp - 0x48]
    r13 = v5860;

    // 0x1810fabb1: imul rdx, r13
    rdx = t222;

    // 0x1810fabb5: add r11, rdx
    r11 = t223;

    // 0x1810fabc0: mov rax, qword ptr [rbp - 0x60]
    rax = v4642;

    // 0x1810fabc4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2794;

    // 0x1810fabcb: sub rax, rcx
    rax = v6598;

    // 0x1810fabce: imul rax, r13
    rax = t224;

    // 0x1810fabd2: add rax, rcx
    rax = v6610;

    // 0x1810fabe7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3582;

    // 0x1810fabee: sub rax, rdx
    rax = t225;

    // 0x1810fabf1: imul rax, qword ptr [rbp - 0x88]
    rax = v6637;

    // 0x1810fabf9: add rax, rdx
    rax = t226;

    // 0x1810fabfc: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4745;

    // 0x1810fac03: sub rcx, rax
    rcx = t227;

    // 0x1810fac10: add rdx, rcx
    rdx = t228;

    // 0x1810fac18: add rdx, rax
    rdx = v6649;

    // 0x1810fac25: sub rax, rdx
    rax = t229;

    // 0x1810fac28: add rdx, qword ptr [rbp - 0x40]
    rdx = t230;

    // 0x1810fac36: add rsi, rdx
    rsi = t231;

    // 0x1810fac39: imul rax, rdi
    rax = v6691;

    // 0x1810fac3d: add rsi, rax
    rsi = t232;

    // 0x1810fac52: add rax, r10
    rax = t233;

    // 0x1810fac55: imul rax, r8
    rax = v6742;

    // 0x1810fac59: sub r10, rax
    r10 = t234;

    // 0x1810fac66: add rdx, r10
    rdx = t235;

    // 0x1810fac69: imul rdx, rbx
    rdx = v6764;

    // 0x1810fac6d: sub r10, rdx
    r10 = t236;

    // 0x1810fac7a: add rsi, r10
    rsi = t237;

    // 0x1810fac7d: imul rsi, rdi
    rsi = v6786;

    // 0x1810fac81: sub r10, rsi
    r10 = t238;

    // 0x1810fac8e: add rdi, r10
    rdi = t239;

    // 0x1810fac91: imul rdi, r15
    rdi = t240;

    // 0x1810fac95: add r9, qword ptr [rbp - 0x80]
    r9 = t241;

    // 0x1810fac99: add r9, rax
    r9 = t242;

    // 0x1810fac9c: add r9, rdx
    r9 = t243;

    // 0x1810fac9f: add r9, rsi
    r9 = t244;

    // 0x1810faca2: add r9, rdi
    r9 = t245;

    // 0x1810facaf: add rax, r9
    rax = t246;

    // 0x1810facb2: add rax, qword ptr [rbp - 0x30]
    rax = t247;

    // 0x1810facbd: pop rbp
    rbp = v2057;

    // 0x180e90567: mov rbp, rsp
    rbp = v6891;

    // 0x180e90571: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180e9057d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180e90585: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6721;

    // 0x180e9059b: xor rsi, rcx
    rsi = t248;

    // 0x180e905be: seta dil
    rdi = t249;

    // 0x180e905d0: xor rax, rcx
    rax = t250;

    // 0x180e905d3: sub rax, rsi
    rax = t251;

    // 0x180e905e0: add rcx, rax
    rcx = t252;

    // 0x180e905e3: imul rcx, rdi
    rcx = t253;

    // 0x180e905e7: add rsi, r8
    rsi = t254;

    // 0x180e905ea: add rsi, rcx
    rsi = t255;

    // 0x180e905ed: mov r14, rdx
    r14 = v6926;

    // 0x180e905fe: mov rdi, rdx
    rdi = v6926;

    // 0x180e90604: mov r11, rdx
    r11 = v6926;

    // 0x180e90607: mov r15, rdx
    r15 = v6926;

    // 0x180e90624: mov r8, rdx
    r8 = v6926;

    // 0x180e90627: xor r8, rax
    r8 = v7098;

    // 0x180e9062e: mov rcx, r8
    rcx = v7109;

    // 0x180e90635: mov rdx, r8
    rdx = v7109;

    // 0x180e9064c: mov r10, r15
    r10 = v7063;

    // 0x180e9064f: xor r10, r9
    r10 = v7145;

    // 0x180e90656: mov rcx, r10
    rcx = v7156;

    // 0x180e9065d: mov r8, r10
    r8 = v7156;

    // 0x180e9067f: mov r9, r15
    r9 = v7063;

    // 0x180e90682: xor r9, rax
    r9 = v7207;

    // 0x180e90689: mov rcx, r9
    rcx = v7218;

    // 0x180e90690: mov r10, r9
    r10 = v7218;

    // 0x180e906cb: mov r9, r15
    r9 = v7063;

    // 0x180e906ce: xor r9, r8
    r9 = v7290;

    // 0x180e906d5: mov rcx, r9
    rcx = v7301;

    // 0x180e906dc: mov r10, r9
    r10 = v7301;

    // 0x180e90708: sub rax, r15
    rax = v7366;

    // 0x180e9073f: mov r10, rdx
    r10 = v7446;

    // 0x180e90758: mov rax, qword ptr [rbp - 0x18]
    rax = v6928;

    // 0x180e9075c: mov ecx, eax
    rcx = t256;

    // 0x180e9075e: xor cl, 1
    rcx = t257;

    // 0x180e90764: xor cl, r9b
    rcx = t258;

    // 0x180e90767: and cl, dil
    rcx = t259;

    // 0x180e9076a: xor cl, r9b
    rcx = t260;

    // 0x180e90771: mov r9, r13
    r9 = v7376;

    // 0x180e90783: or r14, rax
    r14 = v7543;

    // 0x180e9078a: or r10, r8
    r10 = v7429;

    // 0x180e9078d: mov rax, qword ptr [r12]
    rax = v6016;

    // 0x180e90798: mov rax, qword ptr [r12 + 8]
    rax = v5537;

    // 0x180e907a1: mov rax, qword ptr [r12 + 0x38]
    rax = v5736;

    // 0x180e907aa: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e907b6: mov rax, qword ptr [r12 + 0x78]
    rax = v5871;

    // 0x180e907c2: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180e907d1: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v6539;

    // 0x180e907d9: mov rax, qword ptr [r12 + 0x120]
    rax = v6614;

    // 0x180e907e8: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180e907f7: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180e90806: mov r8, qword ptr [r12 + 0x80]
    r8 = v6259;

    // 0x180e90824: mov rax, r14
    rax = v7573;

    // 0x180e90837: imul r10, rcx
    r10 = v7762;

    // 0x180e90842: mov r13, rcx
    r13 = v7770;

    // 0x180e90853: add r8, rax
    r8 = t261;

    // 0x180e90864: sub r10, rdx
    r10 = v7838;

    // 0x180e90867: imul r10, qword ptr [rbp - 0x10]
    r10 = t262;

    // 0x180e9086c: mov r8, rdi
    r8 = v7672;

    // 0x180e90876: mov rax, rdi
    rax = v7672;

    // 0x180e90879: and rax, r9
    rax = t263;

    // 0x180e90886: add rcx, rdi
    rcx = t264;

    // 0x180e90889: and rcx, r9
    rcx = t265;

    // 0x180e9088c: shr r8, 0x25
    r8 = t266;

    // 0x180e90893: adc r8d, -1
    r8 = t267;

    // 0x180e90897: shl r8, 0x25
    r8 = t268;

    // 0x180e9089b: or r8, rcx
    r8 = t269;

    // 0x180e908a5: mov rdx, rax
    rdx = v7929;

    // 0x180e908a8: mov rdi, rax
    rdi = v7929;

    // 0x180e908ab: sub rdx, r8
    rdx = t270;

    // 0x180e908b7: sub rax, r15
    rax = v7954;

    // 0x180e908cb: mov r11, r15
    r11 = v7063;

    // 0x180e908dc: mov rsi, r15
    rsi = v7063;

    // 0x180e908df: xor r15, rax
    r15 = v8018;

    // 0x180e908e6: mov rcx, r15
    rcx = v8029;

    // 0x180e908ed: mov r14, r15
    r14 = v8029;

    // 0x180e90911: mov r15, rsi
    r15 = v8020;

    // 0x180e90914: xor r15, rbx
    r15 = v8085;

    // 0x180e9091b: mov rcx, r15
    rcx = v8096;

    // 0x180e90922: mov rax, r15
    rax = v8096;

    // 0x180e90940: mov r15, rsi
    r15 = v8020;

    // 0x180e9094a: xor r15, rbx
    r15 = v8143;

    // 0x180e90951: mov rcx, r15
    rcx = v8165;

    // 0x180e9095f: mov r12, r15
    r12 = v8165;

    // 0x180e90966: shr r12, cl
    r12 = v8191;

    // 0x180e9099a: mov r15, rsi
    r15 = v8020;

    // 0x180e9099d: xor r15, rbx
    r15 = v8248;

    // 0x180e909a4: mov rcx, r15
    rcx = v8259;

    // 0x180e909ab: mov r12, r15
    r12 = v8259;

    // 0x180e909d9: mov cl, byte ptr [rbp - 1]
    rcx = t271;

    // 0x180e909dc: xor cl, al
    rcx = t272;

    // 0x180e909eb: xor r9, qword ptr [rbp - 0x18]
    r9 = t273;

    // 0x180e909ef: mov r11, qword ptr [rbp - 0x20]
    r11 = v6913;

    // 0x180e909f6: add r11, r9
    r11 = t274;

    // 0x180e90a03: add r14, r11
    r14 = t275;

    // 0x180e90a0f: mov r15, r13
    r15 = v7787;

    // 0x180e90a15: imul r15, rdx
    r15 = v7935;

    // 0x180e90a19: add r8, r15
    r8 = t276;

    // 0x180e90a1c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7717;

    // 0x180e90a20: mov rax, rbx
    rax = v8432;

    // 0x180e90a27: mov rsi, rax
    rsi = v8436;

    // 0x180e90a38: mov rdx, rbx
    rdx = v8432;

    // 0x180e90a4c: add rax, rbx
    rax = v8478;

    // 0x180e90a64: mov r11, rbx
    r11 = v8432;

    // 0x180e90a7e: mov rdx, rbx
    rdx = v8432;

    // 0x180e90a81: xor rdx, r13
    rdx = v8552;

    // 0x180e90a88: mov rcx, rdx
    rcx = v8563;

    // 0x180e90a8f: mov rax, rdx
    rax = v8563;

    // 0x180e90aad: mov r13, rbx
    r13 = v8432;

    // 0x180e90ab0: xor r13, rdx
    r13 = v8610;

    // 0x180e90ab7: mov rcx, r13
    rcx = v8621;

    // 0x180e90abe: mov r9, r13
    r9 = v8621;

    // 0x180e90ae9: mov rdx, rbx
    rdx = v8432;

    // 0x180e90aec: xor rdx, rsi
    rdx = v8677;

    // 0x180e90af3: mov rcx, rdx
    rcx = v8688;

    // 0x180e90afa: mov rax, rdx
    rax = v8688;

    // 0x180e90b18: mov rdx, rbx
    rdx = v8432;

    // 0x180e90b1b: xor rdx, rdi
    rdx = v8735;

    // 0x180e90b22: mov rcx, rdx
    rcx = v8746;

    // 0x180e90b29: mov rsi, rdx
    rsi = v8746;

    // 0x180e90b7d: add r14, qword ptr [rbp - 0x30]
    r14 = v7935;

    // 0x180e90b94: mov r15, qword ptr [r14 + r8]
    r15 = v4072;

    // 0x180e90ba9: xor rdi, qword ptr [rbp - 0x18]
    rdi = t277;

    // 0x180e90bad: add rdi, qword ptr [rbp - 0x20]
    rdi = t278;

    // 0x180e90bbb: sub r12, rdi
    r12 = t279;

    // 0x180e90bc5: add rax, r12
    rax = t280;

    // 0x180e90bc8: imul rax, qword ptr [rbp - 0x50]
    rax = v8956;

    // 0x180e90beb: mov rcx, r8
    rcx = v8987;

    // 0x180e90c0a: mov rsi, rbx
    rsi = v8432;

    // 0x180e90c0d: xor rsi, rdx
    rsi = v9026;

    // 0x180e90c14: mov rcx, rsi
    rcx = v9037;

    // 0x180e90c1b: mov r10, rsi
    r10 = v9037;

    // 0x180e90c39: mov rsi, rbx
    rsi = v8432;

    // 0x180e90c3c: xor rsi, rdx
    rsi = v9084;

    // 0x180e90c43: mov rcx, rsi
    rcx = v9095;

    // 0x180e90c4a: mov r8, rsi
    r8 = v9095;

    // 0x180e90c75: mov rsi, rbx
    rsi = v8432;

    // 0x180e90c78: xor rsi, rdx
    rsi = v9151;

    // 0x180e90c7f: mov rcx, rsi
    rcx = v9162;

    // 0x180e90c86: mov r10, rsi
    r10 = v9162;

    // 0x180e90ca4: mov rsi, rbx
    rsi = v8432;

    // 0x180e90ca7: xor rsi, rdx
    rsi = v9209;

    // 0x180e90cae: mov rcx, rsi
    rcx = v9220;

    // 0x180e90cb5: mov r11, rsi
    r11 = v9220;

    // 0x180e90cf6: mov rdx, rbx
    rdx = v8432;

    // 0x180e90d05: sub r8, rbx
    r8 = v9328;

    // 0x180e90d0b: mov r10, r8
    r10 = v9338;

    // 0x180e90d12: mov r8, qword ptr [rbp - 0x78]
    r8 = v8436;

    // 0x180e90d5c: mov sil, byte ptr [rbp - 1]
    rsi = t281;

    // 0x180e90d60: xor sil, bl
    rsi = t282;

    // 0x180e90d79: imul rcx, r11
    rcx = v9294;

    // 0x180e90d7d: add r15, r12
    r15 = t283;

    // 0x180e90d80: sub r15, rax
    r15 = t284;

    // 0x180e90d83: add r15, rcx
    r15 = t285;

    // 0x180e90d86: add rax, rdi
    rax = t286;

    // 0x180e90d89: mov r8, qword ptr [rbp - 0x10]
    r8 = v6981;

    // 0x180e90d8d: imul r15, r8
    r15 = t287;

    // 0x180e90d91: add rax, r15
    rax = t288;

    // 0x180e90d9e: mov rcx, qword ptr [rcx + rax]
    rcx = v4072;

    // 0x180e90dac: mov rsi, rcx
    rsi = v9595;

    // 0x180e90daf: mov r9, rcx
    r9 = v9595;

    // 0x180e90db9: mov rcx, rsi
    rcx = v9610;

    // 0x180e90dc0: mov rdx, rsi
    rdx = v9610;

    // 0x180e90ddb: mov rdi, r9
    rdi = v9601;

    // 0x180e90de5: mov rcx, rdi
    rcx = v9661;

    // 0x180e90dec: mov rax, rdi
    rax = v9661;

    // 0x180e90e0a: mov rdi, r9
    rdi = v9601;

    // 0x180e90e0d: mov r10, r9
    r10 = v9601;

    // 0x180e90e17: mov rcx, rdi
    rcx = v9721;

    // 0x180e90e1e: mov r9, rdi
    r9 = v9721;

    // 0x180e90e56: mov r11, qword ptr [rbp - 0x50]
    r11 = v8398;

    // 0x180e90e5a: mov r14, r11
    r14 = v9788;

    // 0x180e90e5d: imul r14, rsi
    r14 = v9786;

    // 0x180e90e74: mov r9, r10
    r9 = v9712;

    // 0x180e90e77: mov rdx, r10
    rdx = v9712;

    // 0x180e90e81: mov rcx, r9
    rcx = v9825;

    // 0x180e90e88: mov r10, r9
    r10 = v9825;

    // 0x180e90eb3: mov r10, rcx
    r10 = v9886;

    // 0x180e90ec4: mov rdi, rdx
    rdi = v9816;

    // 0x180e90ece: mov rcx, rdi
    rcx = v9917;

    // 0x180e90ed5: mov r9, rdi
    r9 = v9917;

    // 0x180e90efc: imul r12, r11
    r12 = v9968;

    // 0x180e90f14: mov rax, qword ptr [rbp - 0x18]
    rax = v6928;

    // 0x180e90f18: and eax, r8d
    rax = t289;

    // 0x180e90f1f: sub r12, rsi
    r12 = v9970;

    // 0x180e90f2f: imul r15, rax
    r15 = t290;

    // 0x180e90f33: mov rdi, r12
    rdi = v10017;

    // 0x180e90f36: sub rdi, r15
    rdi = t291;

    // 0x180e90f43: mov r10, rdx
    r10 = v9816;

    // 0x180e90f4d: mov rcx, r10
    rcx = v10060;

    // 0x180e90f54: mov rax, r10
    rax = v10060;

    // 0x180e90f68: add r13, rdi
    r13 = t292;

    // 0x180e90f7c: mov r9, rdx
    r9 = v9816;

    // 0x180e90f86: mov rcx, r9
    rcx = v10121;

    // 0x180e90f8d: mov r10, r9
    r10 = v10121;

    // 0x180e90fbf: mov r9, rdx
    r9 = v9816;

    // 0x180e90fc9: mov rcx, r9
    rcx = v10199;

    // 0x180e90fd0: mov r10, r9
    r10 = v10199;

    // 0x180e90ff8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8864;

    // 0x180e91006: mov rbx, r13
    rbx = v10091;

    // 0x180e9101e: mov r11, rdx
    r11 = v9816;

    // 0x180e9102c: mov rcx, r11
    rcx = v10325;

    // 0x180e91033: mov r10, r11
    r10 = v10325;

    // 0x180e91080: mov rcx, rdx
    rcx = v10421;

    // 0x180e91087: mov r10, rdx
    r10 = v10421;

    // 0x180e910a5: sub r12, r15
    r12 = t293;

    // 0x180e910a8: sub r12, rbx
    r12 = v10487;

    // 0x180e910b5: add rax, r12
    rax = t294;

    // 0x180e910b8: add r14, qword ptr [rbp - 0xa0]
    r14 = t295;

    // 0x180e910bf: add r14, rsi
    r14 = v10513;

    // 0x180e910c2: add r14, r15
    r14 = t296;

    // 0x180e910c5: sub r13, rbx
    r13 = v10091;

    // 0x180e910c8: add r14, rbx
    r14 = v10529;

    // 0x180e910cb: mov r12, r8
    r12 = v10405;

    // 0x180e910d2: sub r13, rax
    r13 = v10537;

    // 0x180e910d5: add r14, rax
    r14 = v10545;

    // 0x180e910e2: add rcx, r14
    rcx = t297;

    // 0x180e910e9: mov rax, qword ptr [rbp - 0x20]
    rax = v10275;

    // 0x180e910f7: add rcx, r13
    rcx = v10577;

    // 0x180e910fe: mov rcx, rax
    rcx = v10587;

    // 0x180e91101: mov r14, rax
    r14 = v10587;

    // 0x180e91104: mov r11, qword ptr [rbp - 0x28]
    r11 = v9999;

    // 0x180e91108: or rcx, r11
    rcx = v10634;

    // 0x180e91112: or rcx, r8
    rcx = v10636;

    // 0x180e9112a: mov rax, qword ptr [rbp - 0x60]
    rax = v7607;

    // 0x180e9112e: imul rdx, rax
    rdx = t298;

    // 0x180e91132: imul rdx, rcx
    rdx = t299;

    // 0x180e91136: add rdx, rax
    rdx = t300;

    // 0x180e91156: mov rax, r13
    rax = v10714;

    // 0x180e91174: mov rax, r10
    rax = v10756;

    // 0x180e91184: or rax, rcx
    rax = v10791;

    // 0x180e91187: mov ecx, dword ptr [rbp - 0x98]
    rcx = t301;

    // 0x180e9118d: mov rsi, rcx
    rsi = v10806;

    // 0x180e91190: or rsi, r8
    rsi = t302;

    // 0x180e91193: neg rsi
    rsi = t303;

    // 0x180e91196: add rsi, rcx
    rsi = t304;

    // 0x180e91199: add rsi, 0x1ff
    rsi = t305;

    // 0x180e911a0: add rcx, r8
    rcx = t306;

    // 0x180e911a8: setb dil
    rdi = t307;

    // 0x180e911af: sbb edi, 0
    rdi = t308;

    // 0x180e911b2: and rsi, rdx
    rsi = t309;

    // 0x180e911b5: shl rdi, 0x25
    rdi = t310;

    // 0x180e911b9: or rsi, rdi
    rsi = t311;

    // 0x180e911bc: sub rsi, rax
    rsi = t312;

    // 0x180e911bf: imul rsi, qword ptr [rbp - 0x58]
    rsi = v10904;

    // 0x180e911c4: add rsi, rax
    rsi = t313;

    // 0x180e911d1: mov rax, qword ptr [rbp - 0x40]
    rax = v7620;

    // 0x180e911d5: imul rdx, rax
    rdx = t314;

    // 0x180e911e3: imul rdi, rax
    rdi = t315;

    // 0x180e911e7: mov rax, qword ptr [rbp - 0x50]
    rax = v8398;

    // 0x180e911eb: or rax, qword ptr [rbp - 0x80]
    rax = v10938;

    // 0x180e911f3: sub rdx, rsi
    rdx = t316;

    // 0x180e911f6: imul rdx, rax
    rdx = v10958;

    // 0x180e911fa: sub rdi, rsi
    rdi = t317;

    // 0x180e911fd: sub rdi, rdx
    rdi = t318;

    // 0x180e91200: mov r9, rdi
    r9 = v10978;

    // 0x180e91203: imul r9, r11
    r9 = t319;

    // 0x180e9120b: mov rax, r11
    rax = v10992;

    // 0x180e9123f: sub rax, rsi
    rax = t320;

    // 0x180e91242: add rax, rcx
    rax = v11084;

    // 0x180e91245: sub rax, rdx
    rax = t321;

    // 0x180e91248: sub rax, r9
    rax = t322;

    // 0x180e9124f: lea rcx, [rsi + rdx]
    rcx = t323;

    // 0x180e91253: lea r8, [r9 + rax]
    r8 = v10988;

    // 0x180e91257: add rcx, r8
    rcx = t324;

    // 0x180e9125a: sub rdi, r8
    rdi = t325;

    // 0x180e91261: add rcx, rdi
    rcx = v11124;

    // 0x180e91278: sub r10, rsi
    r10 = t326;

    // 0x180e9127f: add r10, r8
    r10 = v11192;

    // 0x180e91282: sub r10, rdx
    r10 = t327;

    // 0x180e91285: sub r10, r9
    r10 = t328;

    // 0x180e91288: sub r10, rax
    r10 = v11223;

    // 0x180e9128b: sub r10, rdi
    r10 = v11231;

    // 0x180e91293: add r10, rcx
    r10 = v11144;

    // 0x180e912a0: xor rcx, qword ptr [rbp - 0x18]
    rcx = t329;

    // 0x180e912ae: add rax, rcx
    rax = t330;

    // 0x180e912b1: mov r15, qword ptr [rbp - 0xf0]
    r15 = v7700;

    // 0x180e912b8: mov ecx, r15d
    rcx = t331;

    // 0x180e912bb: mov r12, qword ptr [rbp - 0x90]
    r12 = v7659;

    // 0x180e912c2: and ecx, r12d
    rcx = t332;

    // 0x180e912c5: movzx edx, byte ptr [rbp - 1]
    rdx = t333;

    // 0x180e912c9: and edx, 1
    rdx = t334;

    // 0x180e912cc: lea rcx, [rdx + rcx*2]
    rcx = t335;

    // 0x180e912d0: lea rdx, [r15 + r12]
    rdx = t336;

    // 0x180e912d4: mov rsi, rdx
    rsi = v11307;

    // 0x180e912d7: sub rdx, rcx
    rdx = t337;

    // 0x180e912da: xor rax, r15
    rax = t338;

    // 0x180e912dd: mov rcx, r12
    rcx = v11283;

    // 0x180e912e0: shr rcx, 0x20
    rcx = t339;

    // 0x180e912e4: mov r13, r15
    r13 = v11278;

    // 0x180e912e7: shr r15, 0x20
    r15 = t340;

    // 0x180e912eb: and r15d, ecx
    r15 = t341;

    // 0x180e912ee: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v7646;

    // 0x180e912f5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9816;

    // 0x180e912f9: sub rbx, rcx
    rbx = t342;

    // 0x180e912fc: mov r11, qword ptr [rbp - 0x40]
    r11 = v10940;

    // 0x180e91300: mov rdi, r11
    rdi = v11364;

    // 0x180e91303: imul rdi, rbx
    rdi = v11356;

    // 0x180e91307: add rcx, rdi
    rcx = t343;

    // 0x180e9130a: sub rax, rcx
    rax = t344;

    // 0x180e9130d: imul rax, qword ptr [rbp - 0x28]
    rax = t345;

    // 0x180e91312: mov r8, r12
    r8 = v11283;

    // 0x180e9131f: and r8, r14
    r8 = t346;

    // 0x180e91322: and rsi, r14
    rsi = t347;

    // 0x180e91325: shr r12, 0x21
    r12 = t348;

    // 0x180e91329: shr r13, 0x21
    r13 = t349;

    // 0x180e91330: adc r13d, r12d
    r13 = t350;

    // 0x180e91333: and rdx, r14
    rdx = t351;

    // 0x180e91336: mov r8, r14
    r8 = v11394;

    // 0x180e9133c: sbb r13d, r15d
    r13 = t352;

    // 0x180e9133f: shl r13, 0x21
    r13 = t353;

    // 0x180e91343: or r13, rdx
    r13 = t354;

    // 0x180e91346: add rcx, rax
    rcx = t355;

    // 0x180e91349: add rax, rdi
    rax = t356;

    // 0x180e9134c: sub rbx, rax
    rbx = t357;

    // 0x180e9134f: mov rax, r13
    rax = v11474;

    // 0x180e91352: sub rax, rcx
    rax = t358;

    // 0x180e91355: mov rsi, rax
    rsi = v11507;

    // 0x180e9135d: sub rbx, rsi
    rbx = v11497;

    // 0x180e91360: sub rax, rsi
    rax = v11507;

    // 0x180e91363: add rsi, rcx
    rsi = v11481;

    // 0x180e9136b: sub rax, rbx
    rax = v11529;

    // 0x180e9136e: add rsi, rbx
    rsi = v11537;

    // 0x180e91376: add rsi, rax
    rsi = v11557;

    // 0x180e91379: mov rax, r11
    rax = v11364;

    // 0x180e9137c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v7819;

    // 0x180e91383: imul rax, rbx
    rax = v11579;

    // 0x180e91391: xor rcx, qword ptr [rbp - 0x18]
    rcx = t359;

    // 0x180e91395: mov r14, qword ptr [rbp - 0x118]
    r14 = v7800;

    // 0x180e9139c: add rcx, r14
    rcx = t360;

    // 0x180e9139f: sub rcx, rax
    rcx = t361;

    // 0x180e913ac: add rdi, rcx
    rdi = t362;

    // 0x180e913af: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7717;

    // 0x180e913ba: mov r15, qword ptr [rbp - 0x28]
    r15 = v9999;

    // 0x180e913be: imul rdi, r15
    rdi = t363;

    // 0x180e913c2: mov r11, qword ptr [rbp - 0x70]
    r11 = v7573;

    // 0x180e913c6: mov r8, qword ptr [rbp - 0x120]
    r8 = v7772;

    // 0x180e913d1: lea r9, [rax + rdi]
    r9 = t364;

    // 0x180e913d5: add rcx, r9
    rcx = t365;

    // 0x180e913dc: mov r12, qword ptr [rbp - 0x78]
    r12 = v8436;

    // 0x180e913eb: add rdx, r12
    rdx = v11673;

    // 0x180e913ee: mov r11, r8
    r11 = v11641;

    // 0x180e913f1: add r11, rax
    r11 = t366;

    // 0x180e913f4: mov r8, rdx
    r8 = v11688;

    // 0x180e913f7: sub r8, r11
    r8 = t367;

    // 0x180e913fa: mov r11, rbx
    r11 = v11579;

    // 0x180e913fd: sub r11, r9
    r11 = t368;

    // 0x180e91400: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9435;

    // 0x180e9140b: add r9, qword ptr [rbp - 0xe8]
    r9 = v9407;

    // 0x180e91415: sub r9, rax
    r9 = t369;

    // 0x180e91418: sub r8, rdi
    r8 = t370;

    // 0x180e9141b: sub r9, rdi
    r9 = t371;

    // 0x180e9141e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10275;

    // 0x180e91426: add rcx, r8
    rcx = v11647;

    // 0x180e91429: mov rax, r11
    rax = v11718;

    // 0x180e9142c: sub rax, r8
    rax = v11789;

    // 0x180e9142f: sub r9, r8
    r9 = v11767;

    // 0x180e91432: mov r12, qword ptr [rbp - 0x38]
    r12 = v10405;

    // 0x180e9143a: add rcx, rax
    rcx = v11781;

    // 0x180e9143d: sub r9, rax
    r9 = v11799;

    // 0x180e91440: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10589;

    // 0x180e91448: add r9, rcx
    r9 = v11813;

    // 0x180e9144b: mov rax, qword ptr [rbp - 0xb8]
    rax = v10381;

    // 0x180e91459: mov r11, qword ptr [rbp - 0x90]
    r11 = v7659;

    // 0x180e91460: sub r13, r11
    r13 = t372;

    // 0x180e9146a: mov rax, qword ptr [rbp - 0x100]
    rax = v6014;

    // 0x180e91471: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10611;

    // 0x180e91478: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10695;

    // 0x180e9148f: mov r10, rax
    r10 = v11869;

    // 0x180e91495: or al, byte ptr [rbp - 2]
    rax = t373;

    // 0x180e91498: movzx eax, al
    rax = t374;

    // 0x180e9149b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10636;

    // 0x180e914a2: and ecx, eax
    rcx = t375;

    // 0x180e914a4: or ecx, edi
    rcx = t375;

    // 0x180e914a6: imul rcx, r13
    rcx = t376;

    // 0x180e914aa: mov r8, rcx
    r8 = v11962;

    // 0x180e914ad: mov r9, qword ptr [rbp - 0x18]
    r9 = v6928;

    // 0x180e914b1: mov ecx, r9d
    rcx = t377;

    // 0x180e914b4: xor cl, 0xd0
    rcx = t378;

    // 0x180e914b7: add cl, 0x32
    rcx = t379;

    // 0x180e914ba: mov r14, qword ptr [rbp - 0x88]
    r14 = v8914;

    // 0x180e914c1: mov rsi, r14
    rsi = v11988;

    // 0x180e914c4: shr rsi, cl
    rsi = t380;

    // 0x180e914c7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7672;

    // 0x180e914ce: mov rax, rdi
    rax = v11999;

    // 0x180e914d1: shr rax, cl
    rax = t381;

    // 0x180e914d4: add r8, r11
    r8 = t382;

    // 0x180e914de: mov r11, r10
    r11 = v11930;

    // 0x180e914e1: sub rax, rsi
    rax = t383;

    // 0x180e914e4: mov r13, qword ptr [rbp - 0x58]
    r13 = v7770;

    // 0x180e914e8: imul rax, r13
    rax = v12031;

    // 0x180e914ec: add rax, rsi
    rax = t384;

    // 0x180e914f9: imul rsi, rdi
    rsi = t385;

    // 0x180e914fd: sub rdi, rax
    rdi = t386;

    // 0x180e91500: imul rdi, qword ptr [rbp - 0x40]
    rdi = v12059;

    // 0x180e91505: sub rsi, rax
    rsi = t387;

    // 0x180e91508: sub rsi, rdi
    rsi = t388;

    // 0x180e9150b: mov r8, rsi
    r8 = v12079;

    // 0x180e9150e: imul r8, r15
    r8 = t389;

    // 0x180e91512: mov rcx, r9
    rcx = v11968;

    // 0x180e91515: xor cl, 0x4d
    rcx = t390;

    // 0x180e91518: add cl, 0x73
    rcx = t391;

    // 0x180e9151b: mov r15, qword ptr [rbp - 0x30]
    r15 = v9816;

    // 0x180e9151f: shr r15, cl
    r15 = t392;

    // 0x180e91522: sub r15, rax
    r15 = t393;

    // 0x180e91525: sub r15, rdi
    r15 = t394;

    // 0x180e91528: sub r15, r8
    r15 = t395;

    // 0x180e9152f: lea r9, [rax + rdi]
    r9 = t396;

    // 0x180e91533: lea r10, [r8 + r15]
    r10 = v12089;

    // 0x180e91537: add r9, r10
    r9 = t397;

    // 0x180e9153a: sub rsi, r10
    rsi = t398;

    // 0x180e9153d: mov r10, r14
    r10 = v11988;

    // 0x180e91540: shr r10, cl
    r10 = t399;

    // 0x180e91543: sub r10, rax
    r10 = t400;

    // 0x180e91546: sub r10, rdi
    r10 = t401;

    // 0x180e91549: sub r10, r8
    r10 = t402;

    // 0x180e9154c: sub r10, r15
    r10 = v12192;

    // 0x180e91553: add r9, rsi
    r9 = v12151;

    // 0x180e91556: sub r10, rsi
    r10 = v12200;

    // 0x180e9155e: add r10, r9
    r10 = v12212;

    // 0x180e91572: mov rax, qword ptr [rbp - 0x128]
    rax = v8020;

    // 0x180e91581: mov rsi, r13
    rsi = v12039;

    // 0x180e91584: imul rsi, rax
    rsi = v12259;

    // 0x180e9158c: mov rbx, qword ptr [rbp - 0x130]
    rbx = v7743;

    // 0x180e91596: add rbx, rcx
    rbx = v12255;

    // 0x180e915ab: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8398;

    // 0x180e915bd: imul r13, rcx
    r13 = v12320;

    // 0x180e915c1: imul rsi, rcx
    rsi = v12306;

    // 0x180e915d7: mov r14, qword ptr [rbp - 0x108]
    r14 = v8897;

    // 0x180e915e8: mov r15, qword ptr [rbp - 0x80]
    r15 = v9886;

    // 0x180e915ec: or rcx, r15
    rcx = v12360;

    // 0x180e91605: add r9, rdi
    r9 = v12347;

    // 0x180e9160c: add r14, qword ptr [rbp - 0x138]
    r14 = v7674;

    // 0x180e91617: add rcx, r14
    rcx = v12393;

    // 0x180e9161a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10654;

    // 0x180e91621: imul rcx, rsi
    rcx = t403;

    // 0x180e91625: add rcx, r9
    rcx = v12415;

    // 0x180e91639: imul rcx, rsi
    rcx = t404;

    // 0x180e91647: add rsi, rcx
    rsi = t405;

    // 0x180e9164a: imul rsi, qword ptr [rbp - 0x140]
    rsi = t406;

    // 0x180e91659: add rbx, qword ptr [rbp - 0x58]
    rbx = v12269;

    // 0x180e9165d: mov r9, qword ptr [rbp - 0x68]
    r9 = v7717;

    // 0x180e91664: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7573;

    // 0x180e91674: mov rsi, rax
    rsi = v12505;

    // 0x180e9167b: add rcx, rsi
    rcx = v12523;

    // 0x180e9167e: sub r9, rsi
    r9 = v12489;

    // 0x180e91681: mov rdi, r9
    rdi = v12535;

    // 0x180e91684: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9999;

    // 0x180e9168c: sub rdx, rsi
    rdx = v12513;

    // 0x180e9168f: sub rdx, rdi
    rdx = v12551;

    // 0x180e91692: mov r12, qword ptr [rbp - 0x20]
    r12 = v10275;

    // 0x180e9169e: add rdi, rsi
    rdi = v12523;

    // 0x180e916a1: sub rax, rdi
    rax = v12505;

    // 0x180e916a4: sub rax, rdx
    rax = v12583;

    // 0x180e916a7: add rcx, r8
    rcx = v12573;

    // 0x180e916aa: sub r9, r8
    r9 = v12535;

    // 0x180e916ad: mov r14, qword ptr [rbp - 0x38]
    r14 = v10405;

    // 0x180e916b5: add rcx, rax
    rcx = v12617;

    // 0x180e916b8: sub r9, rax
    r9 = v12607;

    // 0x180e916bb: mov r10, qword ptr [rbp - 0x10]
    r10 = v10589;

    // 0x180e916c3: add r9, rcx
    r9 = v12621;

    // 0x180e916e8: add rcx, qword ptr [rbp - 0xa0]
    rcx = t407;

    // 0x180e916f3: add rcx, rax
    rcx = v12674;

    // 0x180e916fd: mov r9, r13
    r9 = v12322;

    // 0x180e91711: mov r8, qword ptr [rbp - 0x18]
    r8 = v12326;

    // 0x180e9171c: sub r8, rax
    r8 = v12717;

    // 0x180e9172c: imul rcx, rbx
    rcx = t408;

    // 0x180e91730: sub r8, rcx
    r8 = t409;

    // 0x180e9173d: lea rsi, [r8 + rdx]
    rsi = t410;

    // 0x180e91745: sub r8, rsi
    r8 = v12753;

    // 0x180e91752: add rdi, r8
    rdi = t411;

    // 0x180e91759: sub r8, rdi
    r8 = v12769;

    // 0x180e9175c: add r8, rdx
    r8 = t412;

    // 0x180e91763: add rax, r9
    rax = v12707;

    // 0x180e91766: add rax, rcx
    rax = t413;

    // 0x180e91769: add rax, rsi
    rax = v12819;

    // 0x180e9176c: add rax, rdi
    rax = v12827;

    // 0x180e9176f: add rax, qword ptr [rbp - 0x48]
    rax = t414;

    // 0x180e9177d: add rcx, r8
    rcx = v12851;

    // 0x180e91780: add rcx, rax
    rcx = t415;

    // 0x180e91783: mov r12, r11
    r12 = v12029;

    // 0x180e9178d: pop rbp
    rbp = v6886;

    // 0x1803c35b5: mov rsp, r12
    rsp = v12869;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11884;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11251;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11569;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11835;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12010;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12232;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6579;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12419;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12454;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12643;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v12913;

    // 0x180185aa0: mov rbx, rcx
    rbx = v12911;

    // 0x180185aad: mov rdx, rcx
    rdx = v12911;

    // 0x180185ab0: imul rdx, rax
    rdx = t416;

    // 0x180185ab4: mov r15, rdx
    r15 = v13063;

    // 0x180185ab7: shr r15, 0x20
    r15 = t417;

    // 0x180185abb: mov rcx, rdx
    rcx = v13063;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t418;

    // 0x180185ac2: shr r15, cl
    r15 = t419;

    // 0x180185ac5: xor r15, rdx
    r15 = t420;

    // 0x180185ac8: imul r15, rax
    r15 = t421;

    // 0x180185acc: xor r15, rbx
    r15 = t422;

    // 0x180185ad9: imul rax, r15
    rax = t423;

    // 0x180185ae4: neg rax
    rax = t424;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t425;

    // 0x180185b00: neg rax
    rax = t426;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t427;

    // 0x180185b1c: neg rax
    rax = t428;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t429;

    // 0x180185b38: neg rax
    rax = t430;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t431;

    // 0x180185b57: xor r8, rbx
    r8 = t432;

    // 0x180185b5a: xor r8, rax
    r8 = t433;

    // 0x180185b67: imul rax, r15
    rax = t434;

    // 0x180185b72: sub r9, rax
    r9 = t435;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t436;
    *(uint8_t*)0x7fff001fee4e = t437;
    *(uint8_t*)0x7fff001fee4d = t438;
    *(uint8_t*)0x7fff001fee4c = t439;
    *(uint8_t*)0x7fff001fee4b = t440;
    *(uint8_t*)0x7fff001fee4a = t441;
    *(uint8_t*)0x7fff001fee49 = t442;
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
    *(uint8_t*)0x7fff001fee7f = t443;
    *(uint8_t*)0x7fff001fee7e = t444;
    *(uint8_t*)0x7fff001fee7d = t445;
    *(uint8_t*)0x7fff001fee7c = t446;
    *(uint8_t*)0x7fff001fee7b = t447;
    *(uint8_t*)0x7fff001fee7a = t448;
    *(uint8_t*)0x7fff001fee79 = t449;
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
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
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
    *(uint8_t*)0x7fff001feebf = t457;
    *(uint8_t*)0x7fff001feebe = t458;
    *(uint8_t*)0x7fff001feebd = t459;
    *(uint8_t*)0x7fff001feebc = t460;
    *(uint8_t*)0x7fff001feebb = t461;
    *(uint8_t*)0x7fff001feeba = t462;
    *(uint8_t*)0x7fff001feeb9 = t463;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t464;
    *(uint8_t*)0x7fff001feec6 = t465;
    *(uint8_t*)0x7fff001feec5 = t466;
    *(uint8_t*)0x7fff001feec4 = t467;
    *(uint8_t*)0x7fff001feec3 = t468;
    *(uint8_t*)0x7fff001feec2 = t469;
    *(uint8_t*)0x7fff001feec1 = t470;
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
    *(uint8_t*)0x7fff001feee7 = t471;
    *(uint8_t*)0x7fff001feee6 = t472;
    *(uint8_t*)0x7fff001feee5 = t473;
    *(uint8_t*)0x7fff001feee4 = t474;
    *(uint8_t*)0x7fff001feee3 = t475;
    *(uint8_t*)0x7fff001feee2 = t476;
    *(uint8_t*)0x7fff001feee1 = t477;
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
    *(uint8_t*)0x7fff001feeff = t478;
    *(uint8_t*)0x7fff001feefe = t479;
    *(uint8_t*)0x7fff001feefd = t480;
    *(uint8_t*)0x7fff001feefc = t481;
    *(uint8_t*)0x7fff001feefb = t482;
    *(uint8_t*)0x7fff001feefa = t483;
    *(uint8_t*)0x7fff001feef9 = t484;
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
    *(uint8_t*)0x7fff001fef0f = t485;
    *(uint8_t*)0x7fff001fef0e = t486;
    *(uint8_t*)0x7fff001fef0d = t487;
    *(uint8_t*)0x7fff001fef0c = t488;
    *(uint8_t*)0x7fff001fef0b = t489;
    *(uint8_t*)0x7fff001fef0a = t490;
    *(uint8_t*)0x7fff001fef09 = t491;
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
    *(uint8_t*)0x7fff001fef37 = t492;
    *(uint8_t*)0x7fff001fef36 = t493;
    *(uint8_t*)0x7fff001fef35 = t494;
    *(uint8_t*)0x7fff001fef34 = t495;
    *(uint8_t*)0x7fff001fef33 = t496;
    *(uint8_t*)0x7fff001fef32 = t497;
    *(uint8_t*)0x7fff001fef31 = t498;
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
    *(uint8_t*)0x7fff001fef67 = t499;
    *(uint8_t*)0x7fff001fef66 = t500;
    *(uint8_t*)0x7fff001fef65 = t501;
    *(uint8_t*)0x7fff001fef64 = t502;
    *(uint8_t*)0x7fff001fef63 = t503;
    *(uint8_t*)0x7fff001fef62 = t504;
    *(uint8_t*)0x7fff001fef61 = t505;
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
    *(uint8_t*)0x7fff001fef7f = t506;
    *(uint8_t*)0x7fff001fef7e = t507;
    *(uint8_t*)0x7fff001fef7d = t508;
    *(uint8_t*)0x7fff001fef7c = t509;
    *(uint8_t*)0x7fff001fef7b = t510;
    *(uint8_t*)0x7fff001fef7a = t511;
    *(uint8_t*)0x7fff001fef79 = t512;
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
    *(uint8_t*)0x7fff001fefbf = t513;
    *(uint8_t*)0x7fff001fefbe = t514;
    *(uint8_t*)0x7fff001fefbd = t515;
    *(uint8_t*)0x7fff001fefbc = t516;
    *(uint8_t*)0x7fff001fefbb = t517;
    *(uint8_t*)0x7fff001fefba = t518;
    *(uint8_t*)0x7fff001fefb9 = t519;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f89f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ff78dd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ff78ee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810f9fd2: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810f9ff0: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1810fa00e: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4adcc56d9cdb7af4;

    // 0x1810fa023: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x87a4cf944a39d6a4;

    // 0x1810fa029: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1810fa036: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x87a4cf944a39d6a3;

    // 0x1810fa048: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2890;

    // 0x1810fa069: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1810fa087: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fa0aa: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3029;

    // 0x1810fa0b8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3057;

    // 0x1810fa0c3: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1810fa0d9: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fa0f9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3173;

    // 0x1810fa104: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1810fa113: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fa128: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v3266;

    // 0x1810fa162: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v3334;

    // 0x1810fa1db: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t520;
    *(uint8_t*)0x7fff001fedbe = t521;
    *(uint8_t*)0x7fff001fedbd = t522;
    *(uint8_t*)0x7fff001fedbc = t523;
    *(uint8_t*)0x7fff001fedbb = t524;
    *(uint8_t*)0x7fff001fedba = t525;
    *(uint8_t*)0x7fff001fedb9 = t526;
    *(uint64_t*)0x7fff001fedb8 = v3362;

    // 0x1810fa22a: mov dword ptr [rbp - 0x4c], edx
    *(uint32_t*)0x7fff001fede4 = 0x561eb47;

    // 0x1810fa230: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t527;
    *(uint8_t*)0x7fff001fed36 = t528;
    *(uint8_t*)0x7fff001fed35 = t529;
    *(uint8_t*)0x7fff001fed34 = t530;
    *(uint8_t*)0x7fff001fed33 = t531;
    *(uint8_t*)0x7fff001fed32 = t532;
    *(uint8_t*)0x7fff001fed31 = t533;
    *(uint64_t*)0x7fff001fed30 = v3582;

    // 0x1810fa287: cmp r9, rax
    *(bytes<0>*)<sym> = t534;

    // 0x1810fa2b5: and r9d, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x1810fa2bb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t536;
    *(uint8_t*)0x7fff001fedc6 = t537;
    *(uint8_t*)0x7fff001fedc5 = t538;
    *(uint8_t*)0x7fff001fedc4 = t539;
    *(uint8_t*)0x7fff001fedc3 = t540;
    *(uint8_t*)0x7fff001fedc2 = t541;
    *(uint8_t*)0x7fff001fedc1 = t542;
    *(uint64_t*)0x7fff001fedc0 = v3746;

    // 0x1810fa305: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3837;

    // 0x1810fa348: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3917;

    // 0x1810fa366: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3960;

    // 0x1810fa3c8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x70;
    *(uint8_t*)0x7fff001fed8e = 0xda;
    *(uint8_t*)0x7fff001fed8d = 0xdd;
    *(uint8_t*)0x7fff001fed8c = 0x3c;
    *(uint8_t*)0x7fff001fed8b = 0x8d;
    *(uint8_t*)0x7fff001fed8a = 0x4e;
    *(uint8_t*)0x7fff001fed89 = 0xbb;
    *(uint64_t*)0x7fff001fed88 = v4072;

    // 0x1810fa3e0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4096;

    // 0x1810fa4eb: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4418;

    // 0x1810fa538: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xedec1f69576b4d8f;

    // 0x1810fa542: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4521;

    // 0x1810fa54a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t543;
    *(uint8_t*)0x7fff001fed9e = t544;
    *(uint8_t*)0x7fff001fed9d = t545;
    *(uint8_t*)0x7fff001fed9c = t546;
    *(uint8_t*)0x7fff001fed9b = t547;
    *(uint8_t*)0x7fff001fed9a = t548;
    *(uint8_t*)0x7fff001fed99 = t549;
    *(uint64_t*)0x7fff001fed98 = v4534;

    // 0x1810fa555: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t550;
    *(uint8_t*)0x7fff001fed96 = t551;
    *(uint8_t*)0x7fff001fed95 = t552;
    *(uint8_t*)0x7fff001fed94 = t553;
    *(uint8_t*)0x7fff001fed93 = t554;
    *(uint8_t*)0x7fff001fed92 = t555;
    *(uint8_t*)0x7fff001fed91 = t556;
    *(uint64_t*)0x7fff001fed90 = v4547;

    // 0x1810fa560: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4560;

    // 0x1810fa568: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t557;
    *(uint8_t*)0x7fff001feda6 = t558;
    *(uint8_t*)0x7fff001feda5 = t559;
    *(uint8_t*)0x7fff001feda4 = t560;
    *(uint8_t*)0x7fff001feda3 = t561;
    *(uint8_t*)0x7fff001feda2 = t562;
    *(uint8_t*)0x7fff001feda1 = t563;
    *(uint64_t*)0x7fff001feda0 = v4573;

    // 0x1810fa576: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t564;
    *(uint8_t*)0x7fff001fed76 = t565;
    *(uint8_t*)0x7fff001fed75 = t566;
    *(uint8_t*)0x7fff001fed74 = t567;
    *(uint8_t*)0x7fff001fed73 = t568;
    *(uint8_t*)0x7fff001fed72 = t569;
    *(uint8_t*)0x7fff001fed71 = t570;
    *(uint64_t*)0x7fff001fed70 = v4586;

    // 0x1810fa592: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4603;

    // 0x1810fa5a0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t571;
    *(uint8_t*)0x7fff001fed5e = t572;
    *(uint8_t*)0x7fff001fed5d = t573;
    *(uint8_t*)0x7fff001fed5c = t574;
    *(uint8_t*)0x7fff001fed5b = t575;
    *(uint8_t*)0x7fff001fed5a = t576;
    *(uint8_t*)0x7fff001fed59 = t577;
    *(uint64_t*)0x7fff001fed58 = v4616;

    // 0x1810fa5ae: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t578;
    *(uint8_t*)0x7fff001fed56 = t579;
    *(uint8_t*)0x7fff001fed55 = t580;
    *(uint8_t*)0x7fff001fed54 = t581;
    *(uint8_t*)0x7fff001fed53 = t582;
    *(uint8_t*)0x7fff001fed52 = t583;
    *(uint8_t*)0x7fff001fed51 = t584;
    *(uint64_t*)0x7fff001fed50 = v4629;

    // 0x1810fa5bc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t585;
    *(uint8_t*)0x7fff001fedd6 = t586;
    *(uint8_t*)0x7fff001fedd5 = t587;
    *(uint8_t*)0x7fff001fedd4 = t588;
    *(uint8_t*)0x7fff001fedd3 = t589;
    *(uint8_t*)0x7fff001fedd2 = t590;
    *(uint8_t*)0x7fff001fedd1 = t591;
    *(uint64_t*)0x7fff001fedd0 = v4642;

    // 0x1810fa5c4: mov qword ptr [rcx + r14], r14
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x1810fa5d8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4674;

    // 0x1810fa60b: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v4745;

    // 0x1810fa639: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3956;

    // 0x1810fa63d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x16d09e284375780;

    // 0x1810fa668: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x1810fa677: mov qword ptr [r8 + rcx], r14
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x1810fa67f: mov qword ptr [rcx + r15], r14
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x1810fa71d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5073;

    // 0x1810fa768: cmp rsi, rax
    *(bytes<0>*)<sym> = t592;

    // 0x1810fa793: movzx ecx, dl
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x1810fa796: and r8d, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x1810fa7d7: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t596;
    *(uint8_t*)0x7fff001fee0e = t597;
    *(uint8_t*)0x7fff001fee0d = t598;
    *(uint8_t*)0x7fff001fee0c = t599;
    *(uint8_t*)0x7fff001fee0b = t600;
    *(uint8_t*)0x7fff001fee0a = t601;
    *(uint8_t*)0x7fff001fee09 = t602;
    *(uint64_t*)0x7fff001fee08 = v5228;

    // 0x1810fa7de: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t603;
    *(uint8_t*)0x7fff001fee06 = t604;
    *(uint8_t*)0x7fff001fee05 = t605;
    *(uint8_t*)0x7fff001fee04 = t606;
    *(uint8_t*)0x7fff001fee03 = t607;
    *(uint8_t*)0x7fff001fee02 = t608;
    *(uint8_t*)0x7fff001fee01 = t609;
    *(uint64_t*)0x7fff001fee00 = v5338;

    // 0x1810fa854: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5455;

    // 0x1810fa8cb: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5547;

    // 0x1810fa8e7: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5408;

    // 0x1810fa9bf: and eax, 0x62faaa
    *(bytes<0>*)<sym> = t610;

    // 0x1810fa9c7: cmp r14, r11
    *(bytes<0>*)<sym> = t611;

    // 0x1810fa9df: mov word ptr [r8 + r12], cx
    *(uint16_t*)0x7fff001fed28 = 0xeb47;

    // 0x1810fa9e4: or r15d, eax
    *(bytes<0>*)<sym> = t612;

    // 0x1810fa9e7: cmp r11, rbx
    *(bytes<0>*)<sym> = t613;

    // 0x1810fa9f2: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t614;
    *(uint8_t*)0x7fff001fee46 = t615;
    *(uint8_t*)0x7fff001fee45 = t616;
    *(uint8_t*)0x7fff001fee44 = t617;
    *(uint8_t*)0x7fff001fee43 = t618;
    *(uint8_t*)0x7fff001fee42 = t619;
    *(uint8_t*)0x7fff001fee41 = t620;
    *(uint64_t*)0x7fff001fee40 = v6016;

    // 0x1810fa9f6: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v5537;

    // 0x1810fa9fb: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t628;
    *(uint8_t*)0x7fff001fee7e = t629;
    *(uint8_t*)0x7fff001fee7d = t630;
    *(uint8_t*)0x7fff001fee7c = t631;
    *(uint8_t*)0x7fff001fee7b = t632;
    *(uint8_t*)0x7fff001fee7a = t633;
    *(uint8_t*)0x7fff001fee79 = t634;
    *(uint64_t*)0x7fff001fee78 = v5736;

    // 0x1810faa00: adc r9d, 0
    *(bytes<0>*)<sym> = t635;

    // 0x1810faa04: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t636;
    *(uint8_t*)0x7fff001feebe = t637;
    *(uint8_t*)0x7fff001feebd = t638;
    *(uint8_t*)0x7fff001feebc = t639;
    *(uint8_t*)0x7fff001feebb = t640;
    *(uint8_t*)0x7fff001feeba = t641;
    *(uint8_t*)0x7fff001feeb9 = t642;
    *(uint64_t*)0x7fff001feeb8 = v5871;

    // 0x1810faa09: sub r9d, r15d
    *(bytes<0>*)<sym> = t643;

    // 0x1810faa0c: add r9d, 0x317d55
    *(bytes<0>*)<sym> = t644;

    // 0x1810faaa1: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t645;
    *(uint8_t*)0x7fff001feec6 = t646;
    *(uint8_t*)0x7fff001feec5 = t647;
    *(uint8_t*)0x7fff001feec4 = t648;
    *(uint8_t*)0x7fff001feec3 = t649;
    *(uint8_t*)0x7fff001feec2 = t650;
    *(uint8_t*)0x7fff001feec1 = t651;
    *(uint64_t*)0x7fff001feec0 = v6259;

    // 0x1810fab98: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t652;
    *(uint8_t*)0x7fff001fef0e = t653;
    *(uint8_t*)0x7fff001fef0d = t654;
    *(uint8_t*)0x7fff001fef0c = t655;
    *(uint8_t*)0x7fff001fef0b = t656;
    *(uint8_t*)0x7fff001fef0a = t657;
    *(uint8_t*)0x7fff001fef09 = t658;
    *(uint64_t*)0x7fff001fef08 = v6539;

    // 0x1810fabb8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v6579;

    // 0x1810fabd5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t666;
    *(uint8_t*)0x7fff001fef66 = t667;
    *(uint8_t*)0x7fff001fef65 = t668;
    *(uint8_t*)0x7fff001fef64 = t669;
    *(uint8_t*)0x7fff001fef63 = t670;
    *(uint8_t*)0x7fff001fef62 = t671;
    *(uint8_t*)0x7fff001fef61 = t672;
    *(uint64_t*)0x7fff001fef60 = v6614;

    // 0x1810fac40: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v6721;

    // 0x180e90566: push rbp
    *(uint8_t*)0x7fff001fee37 = t680;
    *(uint8_t*)0x7fff001fee36 = t681;
    *(uint8_t*)0x7fff001fee35 = t682;
    *(uint8_t*)0x7fff001fee34 = t683;
    *(uint8_t*)0x7fff001fee33 = t684;
    *(uint8_t*)0x7fff001fee32 = t685;
    *(uint8_t*)0x7fff001fee31 = t686;
    *(uint64_t*)0x7fff001fee30 = v6886;

    // 0x180e90579: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6913;

    // 0x180e9058d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t687;
    *(uint8_t*)0x7fff001fee1e = t688;
    *(uint8_t*)0x7fff001fee1d = t689;
    *(uint8_t*)0x7fff001fee1c = t690;
    *(uint8_t*)0x7fff001fee1b = t691;
    *(uint8_t*)0x7fff001fee1a = t692;
    *(uint8_t*)0x7fff001fee19 = t693;
    *(uint64_t*)0x7fff001fee18 = v6928;

    // 0x180e905a8: cmp rcx, rax
    *(bytes<0>*)<sym> = t694;

    // 0x180e905ab: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t695;
    *(uint8_t*)0x7fff001fee2e = t695;

    // 0x180e905bb: cmp rcx, rax
    *(bytes<0>*)<sym> = t696;

    // 0x180e905c2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6981;

    // 0x180e90610: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e9071d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e90734: cmp r8, rdi
    *(bytes<0>*)<sym> = v7429;

    // 0x180e9075c: mov ecx, eax
    *(bytes<0>*)<sym> = t697;

    // 0x180e90761: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t698;
    *(uint8_t*)0x7fff001fee2f = t698;

    // 0x180e90777: cmp rax, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e90791: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t699;
    *(uint8_t*)0x7fff001fed96 = t700;
    *(uint8_t*)0x7fff001fed95 = t701;
    *(uint8_t*)0x7fff001fed94 = t702;
    *(uint8_t*)0x7fff001fed93 = t703;
    *(uint8_t*)0x7fff001fed92 = t704;
    *(uint8_t*)0x7fff001fed91 = t705;
    *(uint64_t*)0x7fff001fed90 = v7594;

    // 0x180e9079d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t706;
    *(uint8_t*)0x7fff001fedd6 = t707;
    *(uint8_t*)0x7fff001fedd5 = t708;
    *(uint8_t*)0x7fff001fedd4 = t709;
    *(uint8_t*)0x7fff001fedd3 = t710;
    *(uint8_t*)0x7fff001fedd2 = t711;
    *(uint8_t*)0x7fff001fedd1 = t712;
    *(uint64_t*)0x7fff001fedd0 = v7607;

    // 0x180e907a6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t713;
    *(uint8_t*)0x7fff001fedf6 = t714;
    *(uint8_t*)0x7fff001fedf5 = t715;
    *(uint8_t*)0x7fff001fedf4 = t716;
    *(uint8_t*)0x7fff001fedf3 = t717;
    *(uint8_t*)0x7fff001fedf2 = t718;
    *(uint8_t*)0x7fff001fedf1 = t719;
    *(uint64_t*)0x7fff001fedf0 = v7620;

    // 0x180e907af: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v7633;

    // 0x180e907bb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t720;
    *(uint8_t*)0x7fff001fed3e = t721;
    *(uint8_t*)0x7fff001fed3d = t722;
    *(uint8_t*)0x7fff001fed3c = t723;
    *(uint8_t*)0x7fff001fed3b = t724;
    *(uint8_t*)0x7fff001fed3a = t725;
    *(uint8_t*)0x7fff001fed39 = t726;
    *(uint64_t*)0x7fff001fed38 = v7646;

    // 0x180e907ca: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t727;
    *(uint8_t*)0x7fff001feda6 = t728;
    *(uint8_t*)0x7fff001feda5 = t729;
    *(uint8_t*)0x7fff001feda4 = t730;
    *(uint8_t*)0x7fff001feda3 = t731;
    *(uint8_t*)0x7fff001feda2 = t732;
    *(uint8_t*)0x7fff001feda1 = t733;
    *(uint64_t*)0x7fff001feda0 = v7659;

    // 0x180e907e1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t734;
    *(uint8_t*)0x7fff001fecfe = t735;
    *(uint8_t*)0x7fff001fecfd = t736;
    *(uint8_t*)0x7fff001fecfc = t737;
    *(uint8_t*)0x7fff001fecfb = t738;
    *(uint8_t*)0x7fff001fecfa = t739;
    *(uint8_t*)0x7fff001fecf9 = t740;
    *(uint64_t*)0x7fff001fecf8 = v7674;

    // 0x180e907f0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t741;
    *(uint8_t*)0x7fff001fecf6 = t742;
    *(uint8_t*)0x7fff001fecf5 = t743;
    *(uint8_t*)0x7fff001fecf4 = t744;
    *(uint8_t*)0x7fff001fecf3 = t745;
    *(uint8_t*)0x7fff001fecf2 = t746;
    *(uint8_t*)0x7fff001fecf1 = t747;
    *(uint64_t*)0x7fff001fecf0 = v7687;

    // 0x180e907ff: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t748;
    *(uint8_t*)0x7fff001fed46 = t749;
    *(uint8_t*)0x7fff001fed45 = t750;
    *(uint8_t*)0x7fff001fed44 = t751;
    *(uint8_t*)0x7fff001fed43 = t752;
    *(uint8_t*)0x7fff001fed42 = t753;
    *(uint8_t*)0x7fff001fed41 = t754;
    *(uint64_t*)0x7fff001fed40 = v7700;

    // 0x180e9081c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7717;

    // 0x180e90820: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7573;

    // 0x180e9082a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v7743;

    // 0x180e9083b: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7772;

    // 0x180e90845: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7770;

    // 0x180e9084c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v7800;

    // 0x180e90856: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t755;
    *(uint8_t*)0x7fff001fed26 = t756;
    *(uint8_t*)0x7fff001fed25 = t757;
    *(uint8_t*)0x7fff001fed24 = t758;
    *(uint8_t*)0x7fff001fed23 = t759;
    *(uint8_t*)0x7fff001fed22 = t760;
    *(uint8_t*)0x7fff001fed21 = t761;
    *(uint64_t*)0x7fff001fed20 = v7819;

    // 0x180e9086f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t762;
    *(uint8_t*)0x7fff001fed9e = t763;
    *(uint8_t*)0x7fff001fed9d = t764;
    *(uint8_t*)0x7fff001fed9c = t765;
    *(uint8_t*)0x7fff001fed9b = t766;
    *(uint8_t*)0x7fff001fed9a = t767;
    *(uint8_t*)0x7fff001fed99 = t768;
    *(uint64_t*)0x7fff001fed98 = v7672;

    // 0x180e90890: cmp rcx, rax
    *(bytes<0>*)<sym> = t769;

    // 0x180e90893: adc r8d, -1
    *(bytes<0>*)<sym> = t770;

    // 0x180e908ae: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t771;
    *(uint8_t*)0x7fff001fee06 = t772;
    *(uint8_t*)0x7fff001fee05 = t773;
    *(uint8_t*)0x7fff001fee04 = t774;
    *(uint8_t*)0x7fff001fee03 = t775;
    *(uint8_t*)0x7fff001fee02 = t776;
    *(uint8_t*)0x7fff001fee01 = t777;
    *(uint64_t*)0x7fff001fee00 = v7935;

    // 0x180e908bd: cmp rax, r11
    *(bytes<0>*)<sym> = v7964;

    // 0x180e90943: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8020;

    // 0x180e90958: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v6014;

    // 0x180e90a0b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8398;

    // 0x180e90a2a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8436;

    // 0x180e90a3e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8460;

    // 0x180e90a52: cmp rax, rdx
    *(bytes<0>*)<sym> = v8488;

    // 0x180e90b79: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v8864;

    // 0x180e90b88: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8897;

    // 0x180e90b98: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x70;
    *(uint8_t*)0x7fff001fedae = 0xda;
    *(uint8_t*)0x7fff001fedad = 0xdd;
    *(uint8_t*)0x7fff001fedac = 0x3c;
    *(uint8_t*)0x7fff001fedab = 0x8d;
    *(uint8_t*)0x7fff001fedaa = 0x4e;
    *(uint8_t*)0x7fff001feda9 = 0xbb;
    *(uint64_t*)0x7fff001feda8 = v8914;

    // 0x180e90bf2: cmp ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0xd1a9d762;

    // 0x180e90d0e: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e90d1c: cmp r10, rdx
    *(bytes<0>*)<sym> = v9345;

    // 0x180e90d31: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9407;

    // 0x180e90d38: cmp rdx, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v9407;

    // 0x180e90d42: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9435;

    // 0x180e90ea6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x80346e2ed8e752cb;

    // 0x180e90eb6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9886;

    // 0x180e90f18: and eax, r8d
    *(bytes<0>*)<sym> = t778;

    // 0x180e90f1b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t779;
    *(uint8_t*)0x7fff001fee0e = t780;
    *(uint8_t*)0x7fff001fee0d = t781;
    *(uint8_t*)0x7fff001fee0c = t782;
    *(uint8_t*)0x7fff001fee0b = t783;
    *(uint8_t*)0x7fff001fee0a = t784;
    *(uint8_t*)0x7fff001fee09 = t785;
    *(uint64_t*)0x7fff001fee08 = v9999;

    // 0x180e90fae: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x36;
    *(uint8_t*)0x7fff001fed76 = 0x88;
    *(uint8_t*)0x7fff001fed75 = 0xa7;
    *(uint8_t*)0x7fff001fed74 = 0xe1;
    *(uint8_t*)0x7fff001fed73 = 0x9b;
    *(uint8_t*)0x7fff001fed72 = 0x6a;
    *(uint8_t*)0x7fff001fed71 = 0x12;
    *(uint64_t*)0x7fff001fed70 = v10170;

    // 0x180e90ff1: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xf2;
    *(uint8_t*)0x7fff001fed6e = 0xb8;
    *(uint8_t*)0x7fff001fed6d = 0x9f;
    *(uint8_t*)0x7fff001fed6c = 0xfc;
    *(uint8_t*)0x7fff001fed6b = 0x96;
    *(uint8_t*)0x7fff001fed6a = 0x7d;
    *(uint8_t*)0x7fff001fed69 = 0xbd;
    *(uint64_t*)0x7fff001fed68 = v10248;

    // 0x180e91002: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10275;

    // 0x180e91021: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x70;
    *(uint8_t*)0x7fff001fee06 = 0xda;
    *(uint8_t*)0x7fff001fee05 = 0xdd;
    *(uint8_t*)0x7fff001fee04 = 0x3c;
    *(uint8_t*)0x7fff001fee03 = 0x8d;
    *(uint8_t*)0x7fff001fee02 = 0x4e;
    *(uint8_t*)0x7fff001fee01 = 0xbb;
    *(uint64_t*)0x7fff001fee00 = v9816;

    // 0x180e91057: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x36;
    *(uint8_t*)0x7fff001fed7e = 0xf4;
    *(uint8_t*)0x7fff001fed7d = 0x97;
    *(uint8_t*)0x7fff001fed7c = 0x4e;
    *(uint8_t*)0x7fff001fed7b = 0x2c;
    *(uint8_t*)0x7fff001fed7a = 0x39;
    *(uint8_t*)0x7fff001fed79 = 0x2c;
    *(uint64_t*)0x7fff001fed78 = v10381;

    // 0x180e9109b: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xf9;
    *(uint8_t*)0x7fff001fed5e = 0x2;
    *(uint8_t*)0x7fff001fed5d = 0x67;
    *(uint8_t*)0x7fff001fed5c = 0x59;
    *(uint8_t*)0x7fff001fed5b = 0x56;
    *(uint8_t*)0x7fff001fed5a = 0x55;
    *(uint8_t*)0x7fff001fed59 = 0x4d;
    *(uint64_t*)0x7fff001fed58 = v10461;

    // 0x180e910ef: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10589;

    // 0x180e910fa: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t786;
    *(uint8_t*)0x7fff001fedee = t787;
    *(uint8_t*)0x7fff001feded = t788;
    *(uint8_t*)0x7fff001fedec = t789;
    *(uint8_t*)0x7fff001fedeb = t790;
    *(uint8_t*)0x7fff001fedea = t791;
    *(uint8_t*)0x7fff001fede9 = t792;
    *(uint64_t*)0x7fff001fede8 = v10611;

    // 0x180e9110b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t793;
    *(uint8_t*)0x7fff001fed86 = t794;
    *(uint8_t*)0x7fff001fed85 = t795;
    *(uint8_t*)0x7fff001fed84 = t796;
    *(uint8_t*)0x7fff001fed83 = t783;
    *(uint8_t*)0x7fff001fed82 = t784;
    *(uint8_t*)0x7fff001fed81 = t785;
    *(uint64_t*)0x7fff001fed80 = v10636;

    // 0x180e91115: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t797;
    *(uint8_t*)0x7fff001fed66 = t798;
    *(uint8_t*)0x7fff001fed65 = t799;
    *(uint8_t*)0x7fff001fed64 = t800;
    *(uint8_t*)0x7fff001fed63 = t783;
    *(uint8_t*)0x7fff001fed62 = t784;
    *(uint8_t*)0x7fff001fed61 = t785;
    *(uint64_t*)0x7fff001fed60 = v10654;

    // 0x180e9111c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10405;

    // 0x180e91139: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t801;
    *(uint8_t*)0x7fff001fedd6 = t802;
    *(uint8_t*)0x7fff001fedd5 = t803;
    *(uint8_t*)0x7fff001fedd4 = t804;
    *(uint8_t*)0x7fff001fedd3 = t805;
    *(uint8_t*)0x7fff001fedd2 = t806;
    *(uint8_t*)0x7fff001fedd1 = t807;
    *(uint64_t*)0x7fff001fedd0 = v10695;

    // 0x180e91150: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x8d4ebb16;

    // 0x180e9116a: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x8d4ebbff;

    // 0x180e91187: mov ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t808;

    // 0x180e911a5: cmp rcx, r8
    *(bytes<0>*)<sym> = t809;

    // 0x180e911ac: cmp rcx, rsi
    *(bytes<0>*)<sym> = t810;

    // 0x180e911af: sbb edi, 0
    *(bytes<0>*)<sym> = t811;

    // 0x180e911ef: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10940;

    // 0x180e91222: cmp r11, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180e91235: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8d4ebbff;

    // 0x180e91267: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180e91271: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x8d4ebbff;

    // 0x180e912b8: mov ecx, r15d
    *(bytes<0>*)<sym> = t812;

    // 0x180e912c2: and ecx, r12d
    *(bytes<0>*)<sym> = t813;

    // 0x180e912c5: movzx edx, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t814;

    // 0x180e912c9: and edx, 1
    *(bytes<0>*)<sym> = t815;

    // 0x180e912eb: and r15d, ecx
    *(bytes<0>*)<sym> = t816;

    // 0x180e9132d: cmp rsi, r8
    *(bytes<0>*)<sym> = t817;

    // 0x180e91330: adc r13d, r12d
    *(bytes<0>*)<sym> = t818;

    // 0x180e91339: cmp rsi, rdx
    *(bytes<0>*)<sym> = t819;

    // 0x180e9133c: sbb r13d, r15d
    *(bytes<0>*)<sym> = t820;

    // 0x180e913d8: cmp rdx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e91475: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t821;
    *(uint8_t*)0x7fff001fee46 = t822;
    *(uint8_t*)0x7fff001fee45 = t823;
    *(uint8_t*)0x7fff001fee44 = t824;
    *(uint8_t*)0x7fff001fee43 = t825;
    *(uint8_t*)0x7fff001fee42 = t826;
    *(uint8_t*)0x7fff001fee41 = t827;
    *(uint64_t*)0x7fff001fee40 = v11871;

    // 0x180e9147c: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t828;
    *(uint8_t*)0x7fff001fee4e = t829;
    *(uint8_t*)0x7fff001fee4d = t830;
    *(uint8_t*)0x7fff001fee4c = t831;
    *(uint8_t*)0x7fff001fee4b = t832;
    *(uint8_t*)0x7fff001fee4a = t833;
    *(uint8_t*)0x7fff001fee49 = t834;
    *(uint64_t*)0x7fff001fee48 = v11884;

    // 0x180e91480: mov qword ptr [rax + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t835;
    *(uint8_t*)0x7fff001fee7e = t836;
    *(uint8_t*)0x7fff001fee7d = t837;
    *(uint8_t*)0x7fff001fee7c = t838;
    *(uint8_t*)0x7fff001fee7b = t839;
    *(uint8_t*)0x7fff001fee7a = t840;
    *(uint8_t*)0x7fff001fee79 = t841;
    *(uint64_t*)0x7fff001fee78 = v11251;

    // 0x180e91484: mov qword ptr [rax + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t842;
    *(uint8_t*)0x7fff001feebe = t843;
    *(uint8_t*)0x7fff001feebd = t844;
    *(uint8_t*)0x7fff001feebc = t845;
    *(uint8_t*)0x7fff001feebb = t846;
    *(uint8_t*)0x7fff001feeba = t847;
    *(uint8_t*)0x7fff001feeb9 = t848;
    *(uint64_t*)0x7fff001feeb8 = v11569;

    // 0x180e91488: mov qword ptr [rax + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t849;
    *(uint8_t*)0x7fff001feec6 = t850;
    *(uint8_t*)0x7fff001feec5 = t851;
    *(uint8_t*)0x7fff001feec4 = t852;
    *(uint8_t*)0x7fff001feec3 = t853;
    *(uint8_t*)0x7fff001feec2 = t854;
    *(uint8_t*)0x7fff001feec1 = t855;
    *(uint64_t*)0x7fff001feec0 = v11835;

    // 0x180e91498: movzx eax, al
    *(bytes<0>*)<sym> = t856;
    *(bytes<0>*)<sym> = t857;

    // 0x180e914a2: and ecx, eax
    *(bytes<0>*)<sym> = t858;

    // 0x180e914b1: mov ecx, r9d
    *(bytes<0>*)<sym> = t859;

    // 0x180e914d7: mov qword ptr [r10 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t860;
    *(uint8_t*)0x7fff001feefe = t861;
    *(uint8_t*)0x7fff001feefd = t862;
    *(uint8_t*)0x7fff001feefc = t863;
    *(uint8_t*)0x7fff001feefb = t864;
    *(uint8_t*)0x7fff001feefa = t865;
    *(uint8_t*)0x7fff001feef9 = t866;
    *(uint64_t*)0x7fff001feef8 = v12010;

    // 0x180e91561: mov qword ptr [r11 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t867;
    *(uint8_t*)0x7fff001fef0e = t868;
    *(uint8_t*)0x7fff001fef0d = t869;
    *(uint8_t*)0x7fff001fef0c = t870;
    *(uint8_t*)0x7fff001fef0b = t871;
    *(uint8_t*)0x7fff001fef0a = t872;
    *(uint8_t*)0x7fff001fef09 = t873;
    *(uint64_t*)0x7fff001fef08 = v12232;

    // 0x180e91588: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v12269;

    // 0x180e915c5: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xfc;
    *(uint8_t*)0x7fff001fee1e = 0x2c;
    *(uint8_t*)0x7fff001fee1d = 0x76;
    *(uint8_t*)0x7fff001fee1c = 0x15;
    *(uint8_t*)0x7fff001fee1b = 0x82;
    *(uint8_t*)0x7fff001fee1a = 0xed;
    *(uint8_t*)0x7fff001fee19 = 0xe0;
    *(uint64_t*)0x7fff001fee18 = v12326;

    // 0x180e91628: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t874;
    *(uint8_t*)0x7fff001fef66 = t875;
    *(uint8_t*)0x7fff001fef65 = t876;
    *(uint8_t*)0x7fff001fef64 = t877;
    *(uint8_t*)0x7fff001fef63 = t878;
    *(uint8_t*)0x7fff001fef62 = t879;
    *(uint8_t*)0x7fff001fef61 = t880;
    *(uint64_t*)0x7fff001fef60 = v12419;

    // 0x180e91652: mov qword ptr [r11 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t881;
    *(uint8_t*)0x7fff001fef7e = t882;
    *(uint8_t*)0x7fff001fef7d = t883;
    *(uint8_t*)0x7fff001fef7c = t884;
    *(uint8_t*)0x7fff001fef7b = t885;
    *(uint8_t*)0x7fff001fef7a = t886;
    *(uint8_t*)0x7fff001fef79 = t887;
    *(uint64_t*)0x7fff001fef78 = v12454;

    // 0x180e916c6: mov qword ptr [r11 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12643;

    // 0x180e916f6: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t888;
    *(uint8_t*)0x7fff001fefde = t889;
    *(uint8_t*)0x7fff001fefdd = t890;
    *(uint8_t*)0x7fff001fefdc = t891;
    *(uint8_t*)0x7fff001fefdb = t892;
    *(uint8_t*)0x7fff001fefda = t893;
    *(uint8_t*)0x7fff001fefd9 = t894;
    *(uint64_t*)0x7fff001fefd8 = v12686;

    // 0x1803c35b8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1803c35bd;

    // 0x1803c35c5: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1803c35ca;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t895;
    *(uint8_t*)0x7fff001feff6 = t896;
    *(uint8_t*)0x7fff001feff5 = t897;
    *(uint8_t*)0x7fff001feff4 = t898;
    *(uint8_t*)0x7fff001feff3 = t899;
    *(uint8_t*)0x7fff001feff2 = t900;
    *(uint8_t*)0x7fff001feff1 = t901;
    *(uint64_t*)0x7fff001feff0 = v12919;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t902;
    *(uint8_t*)0x7fff001fefee = t903;
    *(uint8_t*)0x7fff001fefed = t904;
    *(uint8_t*)0x7fff001fefec = t905;
    *(uint8_t*)0x7fff001fefeb = t906;
    *(uint8_t*)0x7fff001fefea = t907;
    *(uint8_t*)0x7fff001fefe9 = t908;
    *(uint64_t*)0x7fff001fefe8 = v12923;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v12933;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t909;
    *(uint8_t*)0x7fff001fefde = t910;
    *(uint8_t*)0x7fff001fefdd = t911;
    *(uint8_t*)0x7fff001fefdc = t912;
    *(uint8_t*)0x7fff001fefdb = t913;
    *(uint8_t*)0x7fff001fefda = t914;
    *(uint8_t*)0x7fff001fefd9 = t915;
    *(uint64_t*)0x7fff001fefd8 = v12939;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t916;
    *(uint8_t*)0x7fff001fefd6 = t917;
    *(uint8_t*)0x7fff001fefd5 = t918;
    *(uint8_t*)0x7fff001fefd4 = t919;
    *(uint8_t*)0x7fff001fefd3 = t920;
    *(uint8_t*)0x7fff001fefd2 = t921;
    *(uint8_t*)0x7fff001fefd1 = t922;
    *(uint64_t*)0x7fff001fefd0 = v12897;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t923;
    *(uint8_t*)0x7fff001fefce = t924;
    *(uint8_t*)0x7fff001fefcd = t925;
    *(uint8_t*)0x7fff001fefcc = t926;
    *(uint8_t*)0x7fff001fefcb = t927;
    *(uint8_t*)0x7fff001fefca = t928;
    *(uint8_t*)0x7fff001fefc9 = t929;
    *(uint64_t*)0x7fff001fefc8 = v12931;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xd9594a7e96599ef7: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t930;
    *(uint8_t*)0xeec33eb11e2423e3 = t930;

    // 0xd9594a7e96599ef9: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t931;
    *(uint8_t*)0xeec33eb11e2423e3 = t931;

    // 0xd9594a7e96599efb: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t932;
    *(uint8_t*)0xeec33eb11e2423e3 = t932;

    // 0xd9594a7e96599efd: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t933;
    *(uint8_t*)0xeec33eb11e2423e3 = t933;

    // 0xd9594a7e96599eff: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t934;
    *(uint8_t*)0xeec33eb11e2423e3 = t934;

    // 0xd9594a7e96599f01: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t935;
    *(uint8_t*)0xeec33eb11e2423e3 = t935;

    // 0xd9594a7e96599f03: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t936;
    *(uint8_t*)0xeec33eb11e2423e3 = t936;

    // 0xd9594a7e96599f05: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t937;
    *(uint8_t*)0xeec33eb11e2423e3 = t937;

    // 0xd9594a7e96599f07: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t938;
    *(uint8_t*)0xeec33eb11e2423e3 = t938;

    // 0xd9594a7e96599f09: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t939;
    *(uint8_t*)0xeec33eb11e2423e3 = t939;

    // 0xd9594a7e96599f0b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t940;
    *(uint8_t*)0xeec33eb11e2423e3 = t940;

    // 0xd9594a7e96599f0d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t941;
    *(uint8_t*)0xeec33eb11e2423e3 = t941;

    // 0xd9594a7e96599f0f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t942;
    *(uint8_t*)0xeec33eb11e2423e3 = t942;

    // 0xd9594a7e96599f11: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t943;
    *(uint8_t*)0xeec33eb11e2423e3 = t943;

    // 0xd9594a7e96599f13: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t944;
    *(uint8_t*)0xeec33eb11e2423e3 = t944;

    // 0xd9594a7e96599f15: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t945;
    *(uint8_t*)0xeec33eb11e2423e3 = t945;

    // 0xd9594a7e96599f17: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t946;
    *(uint8_t*)0xeec33eb11e2423e3 = t946;

    // 0xd9594a7e96599f19: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t947;
    *(uint8_t*)0xeec33eb11e2423e3 = t947;

    // 0xd9594a7e96599f1b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t948;
    *(uint8_t*)0xeec33eb11e2423e3 = t948;

    // 0xd9594a7e96599f1d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t949;
    *(uint8_t*)0xeec33eb11e2423e3 = t949;

    // 0xd9594a7e96599f1f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t950;
    *(uint8_t*)0xeec33eb11e2423e3 = t950;

    // 0xd9594a7e96599f21: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t951;
    *(uint8_t*)0xeec33eb11e2423e3 = t951;

    // 0xd9594a7e96599f23: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t952;
    *(uint8_t*)0xeec33eb11e2423e3 = t952;

    // 0xd9594a7e96599f25: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t953;
    *(uint8_t*)0xeec33eb11e2423e3 = t953;

    // 0xd9594a7e96599f27: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t954;
    *(uint8_t*)0xeec33eb11e2423e3 = t954;

    // 0xd9594a7e96599f29: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t955;
    *(uint8_t*)0xeec33eb11e2423e3 = t955;

    // 0xd9594a7e96599f2b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t956;
    *(uint8_t*)0xeec33eb11e2423e3 = t956;

    // 0xd9594a7e96599f2d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t957;
    *(uint8_t*)0xeec33eb11e2423e3 = t957;

    // 0xd9594a7e96599f2f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t958;
    *(uint8_t*)0xeec33eb11e2423e3 = t958;

    // 0xd9594a7e96599f31: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t959;
    *(uint8_t*)0xeec33eb11e2423e3 = t959;

    // 0xd9594a7e96599f33: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t960;
    *(uint8_t*)0xeec33eb11e2423e3 = t960;

    // 0xd9594a7e96599f35: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t961;
    *(uint8_t*)0xeec33eb11e2423e3 = t961;

    // 0xd9594a7e96599f37: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t962;
    *(uint8_t*)0xeec33eb11e2423e3 = t962;

    // 0xd9594a7e96599f39: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t963;
    *(uint8_t*)0xeec33eb11e2423e3 = t963;

    // 0xd9594a7e96599f3b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t964;
    *(uint8_t*)0xeec33eb11e2423e3 = t964;

    // 0xd9594a7e96599f3d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t965;
    *(uint8_t*)0xeec33eb11e2423e3 = t965;

    // 0xd9594a7e96599f3f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t966;
    *(uint8_t*)0xeec33eb11e2423e3 = t966;

    // 0xd9594a7e96599f41: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t967;
    *(uint8_t*)0xeec33eb11e2423e3 = t967;

    // 0xd9594a7e96599f43: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t968;
    *(uint8_t*)0xeec33eb11e2423e3 = t968;

    // 0xd9594a7e96599f45: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t969;
    *(uint8_t*)0xeec33eb11e2423e3 = t969;

    // 0xd9594a7e96599f47: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t970;
    *(uint8_t*)0xeec33eb11e2423e3 = t970;
```
