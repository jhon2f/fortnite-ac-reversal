# Devirtualized pseudocode — chain driver_14049b412

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b412` |
| seed | `0x630a51e1c544e4ae` |
| insns_emulated | `4000` |
| expected_insns | `1305` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f95735540` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1231 |
| raw mem_writes | 6602 |
| stmts after lifting | 2651 |
| constant-only writes before fold | 1256 |
| constant-only writes after fold  | 1256 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 668 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.93 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735542
```

## CSE common sub-expressions

```
    t1 = (v2813 - v2796)
    t2 = (v2794 - v2815)
    t3 = (v2959 + v2952)
    t4 = (v2975 + v2967)
    t5 = zext<?>(v3667)
    t6 = zext<?>(v3856)
    t7 = zext<?>(v3889)
    t8 = zext<?>(v3892)
    t9 = zext<?>(v3910)
   t10 = zext<?>(v4120)
   t11 = (v4654 * v4336)
   t12 = (v4662 & v4660)
   t13 = (v4673 * v4401)
   t14 = (v4690 & v4675)
   t15 = (v4692 * 0x38)
   t16 = (v4703 >> 0x27)
   t17 = (v4705 * v4712)
   t18 = extract<127:64>((zext<?>(v4705) * 0x1c0000000000))
   t19 = (v4714 + v4699)
   t20 = zext<?>(v4727)
   t21 = zext<?>(v4740)
   t22 = (v4719 + v4664)
   t23 = (v4761 + 0x10)
   t24 = (v4719 >> 0x22)
   t25 = zext<?>(v4778)
   t26 = (v4786 >> 0x22)
   t27 = zext<?>(v4795)
   t28 = (v4759 & v4660)
   t29 = concat(0x0, (((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0))
   t30 = (v4763 & v4660)
   t31 = zext<?>(v4854)
   t32 = zext<?>(v4868)
   t33 = (v4869 << 0x22)
   t34 = (v4877 | v4839)
   t35 = (v4904 * v4375)
   t36 = (v4916 & v4660)
   t37 = (v4925 & v4660)
   t38 = (v4934 - v4891)
   t39 = (v4912 >> 0x22)
   t40 = zext<?>(v4996)
   t41 = (v4997 << 0x22)
   t42 = (v5005 | v4927)
   t43 = (v5021 ^ v5019)
   t44 = (v5023 * v5019)
   t45 = (v5034 >> 0x3c)
   t46 = (v5043 >> 0x20)
   t47 = (v5045 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
   t48 = (v5061 ^ v5059)
   t49 = (v5063 * v5059)
   t50 = (v5074 >> 0x3c)
   t51 = (v5083 >> 0x20)
   t52 = (v5085 >> (zext<64>(extract<7:0>(v5076)) & 0x3f))
   t53 = (v5052 ^ v5030)
   t54 = (v5099 * v5019)
   t55 = (v5092 ^ v5070)
   t56 = (v5110 * v5059)
   t57 = (v5117 ^ v5106)
   t58 = (v5128 ^ v5121)
   t59 = (v5152 ^ v5150)
   t60 = (v5154 * v5150)
   t61 = (v5165 >> 0x3c)
   t62 = (v5174 >> 0x20)
   t63 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
   t64 = (v5183 ^ v5161)
   t65 = (v5190 * v5150)
   t66 = (v5197 ^ v5106)
   t67 = (v5208 ^ v5201)
   t68 = (v5210 | v5137)
   t69 = concat(0x0, ((v5240 == 1) ? 0x1 : 0x0))
   t70 = (v5246 ^ v5244)
   t71 = (v5248 * v5244)
   t72 = (v5259 >> 0x3c)
   t73 = (v5268 >> 0x20)
   t74 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
   t75 = (v5277 ^ v5255)
   t76 = (v5308 * v5244)
   t77 = (v5315 ^ v5106)
   t78 = (v5326 ^ v5319)
   t79 = concat(0x0, ((v5333 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5350)
   t81 = (v4944 * v5351)
   t82 = (v5393 - v4946)
   t83 = (v5395 - v5369)
   t84 = (v5428 ^ v5426)
   t85 = (v5430 * v5426)
   t86 = (v5441 >> 0x3c)
   t87 = (v5450 >> 0x20)
   t88 = (v5452 >> (zext<64>(extract<7:0>(v5443)) & 0x3f))
   t89 = (v5468 ^ v5466)
   t90 = (v5470 * v5466)
   t91 = (v5481 >> 0x3c)
   t92 = (v5490 >> 0x20)
   t93 = (v5492 >> (zext<64>(extract<7:0>(v5483)) & 0x3f))
   t94 = (v5459 ^ v5437)
   t95 = (v5506 * v5426)
   t96 = (v5499 ^ v5477)
   t97 = (v5517 * v5466)
   t98 = (v5530 ^ v5528)
   t99 = (v5532 * v5528)
  t100 = (v5543 >> 0x3c)
  t101 = (v5552 >> 0x20)
  t102 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
  t103 = (v5561 ^ v5539)
  t104 = (v5568 * v5528)
  t105 = (v5575 ^ v5513)
  t106 = (v5588 ^ v5586)
  t107 = (v5590 * v5586)
  t108 = (v5601 >> 0x3c)
  t109 = (v5610 >> 0x20)
  t110 = (v5612 >> (zext<64>(extract<7:0>(v5603)) & 0x3f))
  t111 = (v5626 ^ v5579)
  t112 = (v5619 ^ v5597)
  t113 = (v5635 * v5586)
  t114 = (v5642 ^ v5513)
  t115 = (v5653 ^ v5646)
  t116 = (v5524 ^ v5513)
  t117 = (v5680 + v5662)
  t118 = (v5655 | v5628)
  t119 = concat(0x0, ((v5702 == 1) ? 0x1 : 0x0))
  t120 = (v4401 ^ v5706)
  t121 = (v5708 * v5706)
  t122 = (v5719 >> 0x3c)
  t123 = (v5728 >> 0x20)
  t124 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
  t125 = (v5737 ^ v5715)
  t126 = (v5744 * v5706)
  t127 = (v5751 ^ v5513)
  t128 = concat(0x0, ((v5770 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5776)
  t130 = (v5682 * v5784)
  t131 = (v6014 - v5986)
  t132 = (v6024 + v5986)
  t133 = (v6200 - v6207)
  t134 = (v6227 ^ v6223)
  t135 = (v6229 * v6223)
  t136 = (v6240 >> 0x3c)
  t137 = (v6249 >> 0x20)
  t138 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
  t139 = (v6265 + v6215)
  t140 = (v6258 ^ v6236)
  t141 = (v6275 * v6223)
  t142 = (v6288 ^ v6286)
  t143 = (v6290 * v6286)
  t144 = (v6301 >> 0x3c)
  t145 = (v6310 >> 0x20)
  t146 = (v6312 >> (zext<64>(extract<7:0>(v6303)) & 0x3f))
  t147 = (v6319 ^ v6297)
  t148 = (v6326 * v6286)
  t149 = (v6333 ^ v6282)
  t150 = (v6344 ^ v6337)
  t151 = (v6355 ^ v6353)
  t152 = (v6357 * v6353)
  t153 = (v6368 >> 0x3c)
  t154 = (v6377 >> 0x20)
  t155 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
  t156 = (v6386 ^ v6364)
  t157 = (v6393 * v6353)
  t158 = (v6400 ^ v6282)
  t159 = (v6415 ^ v6408)
  t160 = concat(0x0, ((v6429 == 1) ? 0x1 : 0x0))
  t161 = (v6446 ^ v6444)
  t162 = (v6448 * v6444)
  t163 = (v6459 >> 0x3c)
  t164 = (v6468 >> 0x20)
  t165 = (v6470 >> (zext<64>(extract<7:0>(v6461)) & 0x3f))
  t166 = (v6477 ^ v6455)
  t167 = (v6484 * v6444)
  t168 = (v6491 ^ v6282)
  t169 = (v6502 ^ v6495)
  t170 = (v6504 | v6346)
  t171 = (v6424 | v6511)
  t172 = concat(0x0, ((v6541 == 0) ? 0x1 : 0x0))
  t173 = (v5012 ^ v6595)
  t174 = (v6597 * v6595)
  t175 = (v6608 >> 0x3c)
  t176 = (v6617 >> 0x20)
  t177 = (v6619 >> (zext<64>(extract<7:0>(v6610)) & 0x3f))
  t178 = (v6626 ^ v6604)
  t179 = (v6633 * v6595)
  t180 = (v6640 ^ v5106)
  t181 = -(v6664)
  t182 = (v6674 - v6545)
  t183 = (v6698 + v6690)
  t184 = (v6700 + v6651)
  t185 = (v6778 + v6728)
  t186 = (v7111 - v6545)
  t187 = (v7150 + v7142)
  t188 = (v6545 + v4297)
  t189 = (v7184 + v7209)
  t190 = (v7278 * v7268)
  t191 = (v7292 - v7284)
  t192 = (v7280 + v7304)
  t193 = (v7268 - v7308)
  t194 = (v7352 - v7284)
  t195 = (v7378 * v7380)
  t196 = (v7386 * v7380)
  t197 = (v7302 | v7276)
  t198 = (v7392 * v7407)
  t199 = -(v7284)
  t200 = (v7439 - v7304)
  t201 = (v7362 - v7447)
  t202 = (v7447 + v7284)
  t203 = (v7382 - v7429)
  t204 = (v7388 - v7429)
  t205 = (v7624 - v7429)
  t206 = zext<?>(v7703)
  t207 = (v7704 + v7704)
  t208 = (v7719 + 0x466af1c3)
  t209 = (v7721 - v7711)
  t210 = (v7745 & v7741)
  t211 = (v7731 & v7754)
  t212 = (v7701 >> 0x21)
  t213 = (v7793 >> 0x20)
  t214 = zext<?>(v7829)
  t215 = zext<?>(v7845)
  t216 = (v7871 & v7754)
  t217 = zext<?>(v7888)
  t218 = (v7889 << 0x21)
  t219 = (v7899 | v7873)
  t220 = (v7906 & v7741)
  t221 = (v7913 * v7747)
  t222 = zext<?>(v7924)
  t223 = zext<?>(v7932)
  t224 = zext<?>(v7937)
  t225 = (v7942 << 0x22)
  t226 = (v7944 + v4804)
  t227 = (v7970 * v7951)
  t228 = (v7972 + v7743)
  t229 = (v7935 >> 0x24)
  t230 = zext<?>(v8002)
  t231 = zext<?>(v8007)
  t232 = (v8008 << 0x24)
  t233 = (v8016 + v7920)
  t234 = (v8031 - v8023)
  t235 = (v8041 * v8043)
  t236 = (v8049 - v8023)
  t237 = (v8023 + v8045)
  t238 = (v8051 - v8045)
  t239 = (v8033 - v8045)
  t240 = (v8208 * v8200)
  t241 = (v8238 - v8215)
  t242 = (v8262 + v8254)
  t243 = (v8317 * v5777)
  t244 = (v8286 + v8319)
  t245 = (v8325 - v8323)
  t246 = (v8327 + v8315)
  t247 = (v8315 - v8345)
  t248 = (v8357 - v8286)
  t249 = (v8373 - v8286)
  t250 = (v8307 + v8349)
  t251 = (v8389 - v8319)
  t252 = (v8365 - v8319)
  t253 = (v8381 - v8319)
  t254 = zext<?>(v8452)
  t255 = zext<?>(v8461)
  t256 = zext<?>(v8474)
  t257 = (v8349 - v8323)
  t258 = (v8483 + v8475)
  t259 = (v8345 + v8323)
  t260 = (v8597 + v8589)
  t261 = (v8621 * v7951)
  t262 = concat(0x0, ((v8640 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v8646)
  t264 = (v8654 | v8656)
  t265 = (v8672 * v7976)
  t266 = (v8679 + v8623)
  t267 = (v8702 - v8700)
  t268 = (v8704 - v8693)
  t269 = (v8720 + v8712)
  t270 = (v8741 | v8748)
  t271 = (v8766 * v8722)
  t272 = (v8787 + v8773)
  t273 = (v8803 | v5130)
  t274 = zext<?>(v8814)
  t275 = (v8805 | v5210)
  t276 = (v8831 + v8829)
  t277 = concat(extract<63:8>(v8833), v5303)
  t278 = concat(extract<63:8>(v8880), ((v8827 == 0) ? 0x1 : 0x0))
  t279 = concat(0x0, (0x1 | ((v8827 == 0) ? 0x1 : 0x0)))
  t280 = zext<?>(v8949)
  t281 = zext<?>(v8952)
  t282 = (v8960 * v2796)
  t283 = (v8962 * v8966)
  t284 = (v8973 + v4675)
  t285 = concat(extract<63:8>(v8998), v5303)
  t286 = (v9002 * v9000)
  t287 = (v9020 * v9012)
  t288 = (v9004 - v9026)
  t289 = (v9012 - v9046)
  t290 = (v8996 & 0xffffffffffffff00)
  t291 = (v9062 - v9026)
  t292 = (v9146 - v9148)
  t293 = (v9170 - v9162)
  t294 = (v9180 + v9172)
  t295 = (v9162 + v4297)
  t296 = (v9198 + v9190)
  t297 = (v9233 * v8748)
  t298 = (v9245 * v8748)
  t299 = (v9251 + v9247)
  t300 = (v9247 - v9261)
  t301 = (v9273 + v9265)
  t302 = (v9295 + v9287)
  t303 = (v9317 + v9309)
  t304 = (v9339 + v9331)
  t305 = (v9361 + v9353)
  t306 = (v9375 + v2792)
  t307 = (v9377 + v9261)
  t308 = (v9433 + v9425)
  t309 = (v9435 + v7219)
  t310 = extract<63:56>(v2048)
  t311 = extract<55:48>(v2048)
  t312 = extract<47:40>(v2048)
  t313 = extract<39:32>(v2048)
  t314 = extract<31:24>(v2048)
  t315 = extract<23:16>(v2048)
  t316 = extract<15:8>(v2048)
  t317 = extract<63:56>(v2050)
  t318 = extract<55:48>(v2050)
  t319 = extract<47:40>(v2050)
  t320 = extract<39:32>(v2050)
  t321 = extract<31:24>(v2050)
  t322 = extract<23:16>(v2050)
  t323 = extract<15:8>(v2050)
  t324 = extract<63:56>(v2054)
  t325 = extract<55:48>(v2054)
  t326 = extract<47:40>(v2054)
  t327 = extract<39:32>(v2054)
  t328 = extract<31:24>(v2054)
  t329 = extract<23:16>(v2054)
  t330 = extract<15:8>(v2054)
  t331 = extract<63:56>(v2058)
  t332 = extract<55:48>(v2058)
  t333 = extract<47:40>(v2058)
  t334 = extract<39:32>(v2058)
  t335 = extract<31:24>(v2058)
  t336 = extract<23:16>(v2058)
  t337 = extract<15:8>(v2058)
  t338 = extract<63:56>(v2056)
  t339 = extract<55:48>(v2056)
  t340 = extract<47:40>(v2056)
  t341 = extract<39:32>(v2056)
  t342 = extract<31:24>(v2056)
  t343 = extract<23:16>(v2056)
  t344 = extract<15:8>(v2056)
  t345 = extract<63:56>(v2051)
  t346 = extract<55:48>(v2051)
  t347 = extract<47:40>(v2051)
  t348 = extract<39:32>(v2051)
  t349 = extract<31:24>(v2051)
  t350 = extract<23:16>(v2051)
  t351 = extract<15:8>(v2051)
  t352 = extract<63:56>(v2053)
  t353 = extract<55:48>(v2053)
  t354 = extract<47:40>(v2053)
  t355 = extract<39:32>(v2053)
  t356 = extract<31:24>(v2053)
  t357 = extract<23:16>(v2053)
  t358 = extract<15:8>(v2053)
  t359 = extract<63:56>(v2055)
  t360 = extract<55:48>(v2055)
  t361 = extract<47:40>(v2055)
  t362 = extract<39:32>(v2055)
  t363 = extract<31:24>(v2055)
  t364 = extract<23:16>(v2055)
  t365 = extract<15:8>(v2055)
  t366 = extract<63:56>(v2057)
  t367 = extract<55:48>(v2057)
  t368 = extract<47:40>(v2057)
  t369 = extract<39:32>(v2057)
  t370 = extract<31:24>(v2057)
  t371 = extract<23:16>(v2057)
  t372 = extract<15:8>(v2057)
  t373 = extract<63:56>(v2403)
  t374 = extract<55:48>(v2403)
  t375 = extract<47:40>(v2403)
  t376 = extract<39:32>(v2403)
  t377 = extract<31:24>(v2403)
  t378 = extract<23:16>(v2403)
  t379 = extract<15:8>(v2403)
  t380 = extract<63:56>(v2059)
  t381 = extract<55:48>(v2059)
  t382 = extract<47:40>(v2059)
  t383 = extract<39:32>(v2059)
  t384 = extract<31:24>(v2059)
  t385 = extract<23:16>(v2059)
  t386 = extract<15:8>(v2059)
  t387 = extract<63:56>(v2049)
  t388 = extract<55:48>(v2049)
  t389 = extract<47:40>(v2049)
  t390 = extract<39:32>(v2049)
  t391 = extract<31:24>(v2049)
  t392 = extract<23:16>(v2049)
  t393 = extract<15:8>(v2049)
  t394 = extract<63:56>(v2796)
  t395 = extract<55:48>(v2796)
  t396 = extract<47:40>(v2796)
  t397 = extract<39:32>(v2796)
  t398 = extract<31:24>(v2796)
  t399 = extract<23:16>(v2796)
  t400 = extract<15:8>(v2796)
  t401 = extract<63:56>(v2844)
  t402 = extract<55:48>(v2844)
  t403 = extract<47:40>(v2844)
  t404 = extract<39:32>(v2844)
  t405 = extract<31:24>(v2844)
  t406 = extract<23:16>(v2844)
  t407 = extract<15:8>(v2844)
  t408 = extract<63:56>(v3654)
  t409 = extract<55:48>(v3654)
  t410 = extract<47:40>(v3654)
  t411 = extract<39:32>(v3654)
  t412 = extract<31:24>(v3654)
  t413 = extract<23:16>(v3654)
  t414 = extract<15:8>(v3654)
  t415 = (0x44c477af * extract<31:0>(v3654))
  t416 = extract<31:0>((0x10 + v3668))
  t417 = extract<7:0>((0x10 + v3668))
  t418 = zext<?>(v3888)
  t419 = (0x3ced9878 - v3889)
  t420 = extract<31:24>(v3889)
  t421 = extract<23:16>(v3889)
  t422 = extract<15:8>(v3889)
  t423 = (v3892 + 0xffffeef8)
  t424 = (v3910 + v3889)
  t425 = extract<63:56>(v4310)
  t426 = extract<55:48>(v4310)
  t427 = extract<47:40>(v4310)
  t428 = extract<39:32>(v4310)
  t429 = extract<31:24>(v4310)
  t430 = extract<23:16>(v4310)
  t431 = extract<15:8>(v4310)
  t432 = extract<63:56>(v4323)
  t433 = extract<55:48>(v4323)
  t434 = extract<47:40>(v4323)
  t435 = extract<39:32>(v4323)
  t436 = extract<31:24>(v4323)
  t437 = extract<23:16>(v4323)
  t438 = extract<15:8>(v4323)
  t439 = extract<63:56>(v4336)
  t440 = extract<55:48>(v4336)
  t441 = extract<47:40>(v4336)
  t442 = extract<39:32>(v4336)
  t443 = extract<31:24>(v4336)
  t444 = extract<23:16>(v4336)
  t445 = extract<15:8>(v4336)
  t446 = extract<63:56>(v4349)
  t447 = extract<55:48>(v4349)
  t448 = extract<47:40>(v4349)
  t449 = extract<39:32>(v4349)
  t450 = extract<31:24>(v4349)
  t451 = extract<23:16>(v4349)
  t452 = extract<15:8>(v4349)
  t453 = extract<63:56>(v4362)
  t454 = extract<55:48>(v4362)
  t455 = extract<47:40>(v4362)
  t456 = extract<39:32>(v4362)
  t457 = extract<31:24>(v4362)
  t458 = extract<23:16>(v4362)
  t459 = extract<15:8>(v4362)
  t460 = extract<63:56>(v4375)
  t461 = extract<55:48>(v4375)
  t462 = extract<47:40>(v4375)
  t463 = extract<39:32>(v4375)
  t464 = extract<31:24>(v4375)
  t465 = extract<23:16>(v4375)
  t466 = extract<15:8>(v4375)
  t467 = extract<63:56>(v4388)
  t468 = extract<55:48>(v4388)
  t469 = extract<47:40>(v4388)
  t470 = extract<39:32>(v4388)
  t471 = extract<31:24>(v4388)
  t472 = extract<23:16>(v4388)
  t473 = extract<15:8>(v4388)
  t474 = extract<63:56>(v4675)
  t475 = extract<55:48>(v4675)
  t476 = extract<47:40>(v4675)
  t477 = extract<39:32>(v4675)
  t478 = extract<31:24>(v4675)
  t479 = extract<23:16>(v4675)
  t480 = extract<15:8>(v4675)
  t481 = (extract<95:64>((zext<?>(v4705) * 0x1c0000000000)) + zext<?>(v4721))
  t482 = (v4727 << 0x1e)
  t483 = extract<63:56>(v4664)
  t484 = extract<55:48>(v4664)
  t485 = extract<47:40>(v4664)
  t486 = extract<39:32>(v4664)
  t487 = extract<31:24>(v4664)
  t488 = extract<23:16>(v4664)
  t489 = extract<15:8>(v4664)
  t490 = (extract<31:0>(v4771) | v4740)
  t491 = (v4778 + extract<31:0>(v4788))
  t492 = extract<63:56>(v4804)
  t493 = extract<55:48>(v4804)
  t494 = extract<47:40>(v4804)
  t495 = extract<39:32>(v4804)
  t496 = extract<31:24>(v4804)
  t497 = extract<23:16>(v4804)
  t498 = extract<15:8>(v4804)
  t499 = (v4666 - v4804)
  t500 = (v4839 - 0x10)
  t501 = extract<31:0>((v4796 + v4837))
  t502 = extract<63:56>(v4855)
  t503 = extract<55:48>(v4855)
  t504 = extract<47:40>(v4855)
  t505 = extract<39:32>(v4855)
  t506 = extract<31:24>((v4796 + v4837))
  t507 = extract<23:16>((v4796 + v4837))
  t508 = extract<15:8>((v4796 + v4837))
  t509 = ((v4795 + extract<31:0>(v4837)) + zext<?>(v4848))
  t510 = extract<63:56>(v4891)
  t511 = extract<55:48>(v4891)
  t512 = extract<47:40>(v4891)
  t513 = extract<39:32>(v4891)
  t514 = extract<31:24>(v4891)
  t515 = extract<23:16>(v4891)
  t516 = extract<15:8>(v4891)
  t517 = extract<31:0>(v4981)
  t518 = extract<63:56>(v5130)
  t519 = extract<55:48>(v5130)
  t520 = extract<47:40>(v5130)
  t521 = extract<39:32>(v5130)
  t522 = extract<31:24>(v5130)
  t523 = extract<23:16>(v5130)
  t524 = extract<15:8>(v5130)
  t525 = extract<63:56>(v5210)
  t526 = extract<55:48>(v5210)
  t527 = extract<47:40>(v5210)
  t528 = extract<39:32>(v5210)
  t529 = extract<31:24>(v5210)
  t530 = extract<23:16>(v5210)
  t531 = extract<15:8>(v5210)
  t532 = extract<15:8>(v4120)
  t533 = extract<15:0>(v4120)
  t534 = extract<63:56>(v5328)
  t535 = extract<55:48>(v5328)
  t536 = extract<47:40>(v5328)
  t537 = extract<39:32>(v5328)
  t538 = extract<31:24>(v5328)
  t539 = extract<23:16>(v5328)
  t540 = extract<15:8>(v5328)
  t541 = (extract<31:0>(v5348) & extract<31:0>(v5242))
  t542 = extract<63:56>(v5351)
  t543 = extract<55:48>(v5351)
  t544 = extract<47:40>(v5351)
  t545 = extract<39:32>(v5351)
  t546 = extract<31:24>(v5350)
  t547 = extract<23:16>(v5350)
  t548 = extract<15:8>(v5350)
  t549 = extract<63:56>(v5369)
  t550 = extract<55:48>(v5369)
  t551 = extract<47:40>(v5369)
  t552 = extract<39:32>(v5369)
  t553 = extract<31:24>(v5369)
  t554 = extract<23:16>(v5369)
  t555 = extract<15:8>(v5369)
  t556 = extract<63:56>(v5411)
  t557 = extract<55:48>(v5411)
  t558 = extract<47:40>(v5411)
  t559 = extract<39:32>(v5411)
  t560 = extract<31:24>(v5411)
  t561 = extract<23:16>(v5411)
  t562 = extract<15:8>(v5411)
  t563 = extract<63:56>(v5662)
  t564 = extract<55:48>(v5662)
  t565 = extract<47:40>(v5662)
  t566 = extract<39:32>(v5662)
  t567 = extract<31:24>(v5662)
  t568 = extract<23:16>(v5662)
  t569 = extract<15:8>(v5662)
  t570 = (v5755 - v5762)
  t571 = (extract<31:0>(v5774) & extract<31:0>(v5704))
  t572 = extract<63:56>(v5777)
  t573 = extract<55:48>(v5777)
  t574 = extract<47:40>(v5777)
  t575 = extract<39:32>(v5777)
  t576 = extract<31:24>(v5776)
  t577 = extract<23:16>(v5776)
  t578 = extract<15:8>(v5776)
  t579 = extract<63:56>(v6511)
  t580 = extract<55:48>(v6511)
  t581 = extract<47:40>(v6511)
  t582 = extract<39:32>(v6511)
  t583 = extract<31:24>(v6511)
  t584 = extract<23:16>(v6511)
  t585 = extract<15:8>(v6511)
  t586 = extract<63:56>(v6644)
  t587 = extract<55:48>(v6644)
  t588 = extract<47:40>(v6644)
  t589 = extract<39:32>(v6644)
  t590 = extract<31:24>(v6644)
  t591 = extract<23:16>(v6644)
  t592 = extract<15:8>(v6644)
  t593 = extract<63:56>(v7219)
  t594 = extract<55:48>(v7219)
  t595 = extract<47:40>(v7219)
  t596 = extract<39:32>(v7219)
  t597 = extract<31:24>(v7219)
  t598 = extract<23:16>(v7219)
  t599 = extract<15:8>(v7219)
  t600 = extract<63:56>(v7407)
  t601 = extract<55:48>(v7407)
  t602 = extract<47:40>(v7407)
  t603 = extract<39:32>(v7407)
  t604 = extract<31:24>(v7407)
  t605 = extract<23:16>(v7407)
  t606 = extract<15:8>(v7407)
  t607 = extract<63:56>(v7575)
  t608 = extract<55:48>(v7575)
  t609 = extract<47:40>(v7575)
  t610 = extract<39:32>(v7575)
  t611 = extract<31:24>(v7575)
  t612 = extract<23:16>(v7575)
  t613 = extract<15:8>(v7575)
  t614 = extract<63:56>(v7676)
  t615 = extract<55:48>(v7676)
  t616 = extract<47:40>(v7676)
  t617 = extract<39:32>(v7676)
  t618 = extract<31:24>(v7676)
  t619 = extract<23:16>(v7676)
  t620 = extract<15:8>(v7676)
  t621 = (0x466af1c3 & extract<31:0>(v7701))
  t622 = (0x381adc3a & extract<31:0>(v7795))
  t623 = (v7772 - v7765)
  t624 = ((0x1c0d6e1d + extract<31:0>(v7786)) + zext<?>(v7839))
  t625 = (v7772 - v7873)
  t626 = (v7845 - (v7829 + zext<?>(v7882)))
  t627 = (v7888 >> 0x3)
  t628 = extract<31:0>(v7743)
  t629 = (v7932 * v7924)
  t630 = extract<63:56>(v7951)
  t631 = extract<55:48>(v7951)
  t632 = extract<47:40>(v7951)
  t633 = extract<39:32>(v7951)
  t634 = extract<31:24>(v7951)
  t635 = extract<23:16>(v7951)
  t636 = extract<15:8>(v7951)
  t637 = extract<63:56>(v7976)
  t638 = extract<55:48>(v7976)
  t639 = extract<47:40>(v7976)
  t640 = extract<39:32>(v7976)
  t641 = extract<31:24>(v7976)
  t642 = extract<23:16>(v7976)
  t643 = extract<15:8>(v7976)
  t644 = (extract<31:0>(v7995) * extract<31:0>(v7733))
  t645 = (v8002 + v7937)
  t646 = extract<63:56>(v8118)
  t647 = extract<55:48>(v8118)
  t648 = extract<47:40>(v8118)
  t649 = extract<39:32>(v8118)
  t650 = extract<31:24>(v8118)
  t651 = extract<23:16>(v8118)
  t652 = extract<15:8>(v8118)
  t653 = (0x86de351c - v3889)
  t654 = (v8452 + 0x8a554394)
  t655 = (v8461 + v3889)
  t656 = (extract<31:0>(v8644) & extract<31:0>(v8642))
  t657 = (v8646 | 0x1)
  t658 = extract<63:56>(v8841)
  t659 = extract<55:48>(v8841)
  t660 = extract<47:40>(v8841)
  t661 = extract<39:32>(v8841)
  t662 = extract<31:24>(v8841)
  t663 = extract<23:16>(v8841)
  t664 = extract<15:8>(v8841)
  t665 = extract<63:56>(v8854)
  t666 = extract<55:48>(v8854)
  t667 = extract<47:40>(v8854)
  t668 = extract<39:32>(v8854)
  t669 = extract<31:24>(v8854)
  t670 = extract<23:16>(v8854)
  t671 = extract<15:8>(v8854)
  t672 = extract<63:56>(v8867)
  t673 = extract<55:48>(v8867)
  t674 = extract<47:40>(v8867)
  t675 = extract<39:32>(v8867)
  t676 = extract<31:24>(v8867)
  t677 = extract<23:16>(v8867)
  t678 = extract<15:8>(v8867)
  t679 = extract<63:56>(v8880)
  t680 = extract<55:48>(v8880)
  t681 = extract<47:40>(v8880)
  t682 = extract<39:32>(v8880)
  t683 = extract<31:24>(v8880)
  t684 = extract<23:16>(v8880)
  t685 = extract<15:8>(v8880)
  t686 = extract<63:56>(v8276)
  t687 = extract<55:48>(v8276)
  t688 = extract<47:40>(v8276)
  t689 = extract<39:32>(v8276)
  t690 = extract<31:24>(v8276)
  t691 = extract<23:16>(v8276)
  t692 = extract<15:8>(v8276)
  t693 = extract<63:56>(v8613)
  t694 = extract<55:48>(v8613)
  t695 = extract<47:40>(v8613)
  t696 = extract<39:32>(v8613)
  t697 = extract<31:24>(v8613)
  t698 = extract<23:16>(v8613)
  t699 = extract<15:8>(v8613)
  t700 = extract<63:56>(v8683)
  t701 = extract<55:48>(v8683)
  t702 = extract<47:40>(v8683)
  t703 = extract<39:32>(v8683)
  t704 = extract<31:24>(v8683)
  t705 = extract<23:16>(v8683)
  t706 = extract<15:8>(v8683)
  t707 = extract<63:56>(v8795)
  t708 = extract<55:48>(v8795)
  t709 = extract<47:40>(v8795)
  t710 = extract<39:32>(v8795)
  t711 = extract<31:24>(v8795)
  t712 = extract<23:16>(v8795)
  t713 = extract<15:8>(v8795)
  t714 = (0x1 | ((v8827 == 0) ? 0x1 : 0x0))
  t715 = zext<?>(v8948)
  t716 = (v8949 & v8814)
  t717 = extract<63:56>(v8977)
  t718 = extract<55:48>(v8977)
  t719 = extract<47:40>(v8977)
  t720 = extract<39:32>(v8977)
  t721 = extract<31:24>(v8977)
  t722 = extract<23:16>(v8977)
  t723 = extract<15:8>(v8977)
  t724 = extract<63:56>(v9127)
  t725 = extract<55:48>(v9127)
  t726 = extract<47:40>(v9127)
  t727 = extract<39:32>(v9127)
  t728 = extract<31:24>(v9127)
  t729 = extract<23:16>(v9127)
  t730 = extract<15:8>(v9127)
  t731 = extract<63:56>(v9212)
  t732 = extract<55:48>(v9212)
  t733 = extract<47:40>(v9212)
  t734 = extract<39:32>(v9212)
  t735 = extract<31:24>(v9212)
  t736 = extract<23:16>(v9212)
  t737 = extract<15:8>(v9212)
  t738 = extract<7:0>(v9511)
  t739 = (0x2 * extract<7:0>(v9511))
  t740 = (0x3 * extract<7:0>(v9511))
  t741 = (0x4 * extract<7:0>(v9511))
  t742 = (0x5 * extract<7:0>(v9511))
  t743 = (0x6 * extract<7:0>(v9511))
  t744 = (0x7 * extract<7:0>(v9511))
  t745 = (0x8 * extract<7:0>(v9511))
  t746 = (0x9 * extract<7:0>(v9511))
  t747 = (0xa * extract<7:0>(v9511))
  t748 = (0xb * extract<7:0>(v9511))
  t749 = (0xc * extract<7:0>(v9511))
  t750 = (0xd * extract<7:0>(v9511))
  t751 = (0xe * extract<7:0>(v9511))
  t752 = (0xf * extract<7:0>(v9511))
  t753 = (0x10 * extract<7:0>(v9511))
  t754 = (0x11 * extract<7:0>(v9511))
  t755 = (0x12 * extract<7:0>(v9511))
  t756 = (0x13 * extract<7:0>(v9511))
  t757 = (0x14 * extract<7:0>(v9511))
  t758 = (0x15 * extract<7:0>(v9511))
  t759 = (0x16 * extract<7:0>(v9511))
  t760 = (0x17 * extract<7:0>(v9511))
  t761 = (0x18 * extract<7:0>(v9511))
  t762 = (0x19 * extract<7:0>(v9511))
  t763 = (0x1a * extract<7:0>(v9511))
  t764 = (0x1b * extract<7:0>(v9511))
  t765 = (0x1c * extract<7:0>(v9511))
  t766 = (0x1d * extract<7:0>(v9511))
  t767 = (0x1e * extract<7:0>(v9511))
  t768 = (0x1f * extract<7:0>(v9511))
  t769 = (0x20 * extract<7:0>(v9511))
  t770 = (0x21 * extract<7:0>(v9511))
  t771 = (0x22 * extract<7:0>(v9511))
  t772 = (0x23 * extract<7:0>(v9511))
  t773 = (0x24 * extract<7:0>(v9511))
  t774 = (0x25 * extract<7:0>(v9511))
  t775 = (0x26 * extract<7:0>(v9511))
  t776 = (0x27 * extract<7:0>(v9511))
  t777 = (0x28 * extract<7:0>(v9511))
  t778 = (0x29 * extract<7:0>(v9511))
  t779 = (0x2a * extract<7:0>(v9511))
  t780 = (0x2b * extract<7:0>(v9511))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a0143e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a069b2: mov rbp, rsp
    rbp = v2770;

    // 0x140a069bc: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140a069c4: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140a069cc: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140a069db: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140a069ea: mov rsi, rdx
    rsi = v2811;

    // 0x140a069ed: mov r11, rdx
    r11 = v2811;

    // 0x140a069f0: sub rsi, rcx
    rsi = t1;

    // 0x140a06a05: imul rsi, rdx
    rsi = v2817;

    // 0x140a06a0d: mov r9, rdx
    r9 = v2842;

    // 0x140a06a1d: mov rcx, r11
    rcx = v2815;

    // 0x140a06a23: mov rdx, rcx
    rdx = v2872;

    // 0x140a06a36: imul rsi, r9
    rsi = v2892;

    // 0x140a06a63: sub rax, r11
    rax = t2;

    // 0x140a06a66: add rax, rdx
    rax = t3;

    // 0x140a06a73: add rdx, rax
    rdx = t4;

    // 0x140a06a76: mov r15, rdx
    r15 = v2977;

    // 0x140a06aa3: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140a06aab: mov rdx, rsi
    rdx = v3023;

    // 0x140a06abb: imul rax, r9
    rax = v3006;

    // 0x140a06abf: mov r10, r9
    r10 = v2859;

    // 0x140a06ae3: add r14, rcx
    r14 = v3105;

    // 0x140a06aea: mov rcx, rsi
    rcx = v3023;

    // 0x140a06b00: mov r14, r12
    r14 = v2673;

    // 0x140a06b10: mov rax, rdx
    rax = v3167;

    // 0x140a06b27: mov r9, rsi
    r9 = v3023;

    // 0x140a06b31: mov rsi, r11
    rsi = v3186;

    // 0x140a06b54: imul r12, r10
    r12 = v3230;

    // 0x140a06bbb: sub rdx, rsi
    rdx = v3380;

    // 0x140a06bce: add r12, rsi
    r12 = v3406;

    // 0x140a06bd5: add r12, rdi
    r12 = v3414;

    // 0x140a06c16: mov rax, qword ptr [r14 + 0xf0]
    rax = v2406;

    // 0x140a06c27: mov rdi, rax
    rdi = v3499;

    // 0x140a06c2a: xor rdi, r15
    rdi = v3501;

    // 0x140a06c31: mov rcx, rdi
    rcx = v3512;

    // 0x140a06c38: mov rdx, rdi
    rdx = v3512;

    // 0x140a06c4c: mov r13, rax
    r13 = v3499;

    // 0x140a06c4f: xor rax, r8
    rax = v3541;

    // 0x140a06c56: mov rcx, rax
    rcx = v3552;

    // 0x140a06c5d: mov r11, rax
    r11 = v3552;

    // 0x140a06c75: mov r9, rbx
    r9 = v2948;

    // 0x140a06c88: mov r10, qword ptr [rbp - 0x50]
    r10 = v2809;

    // 0x140a06c9b: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x140a06ca9: imul esi, eax
    rsi = t5;

    // 0x140a06cd4: mov rdi, r13
    rdi = v3543;

    // 0x140a06cd7: xor rdi, rax
    rdi = v3707;

    // 0x140a06cde: mov rcx, rdi
    rcx = v3718;

    // 0x140a06ce5: mov r8, rdi
    r8 = v3718;

    // 0x140a06d16: mov rdi, r13
    rdi = v3543;

    // 0x140a06d19: xor rdi, rax
    rdi = v3781;

    // 0x140a06d20: mov rcx, rdi
    rcx = v3792;

    // 0x140a06d27: mov r8, rdi
    r8 = v3792;

    // 0x140a06d4b: lea ecx, [r13 + rsi + 0x10]
    rcx = t6;

    // 0x140a06d6d: movzx ecx, cl
    rcx = t7;

    // 0x140a06d70: sub r8d, ecx
    r8 = t8;

    // 0x140a06d73: mov esi, ecx
    rsi = t7;

    // 0x140a06d7b: add r8d, 0xffffeef8
    r8 = t9;

    // 0x140a06d82: imul r8d, eax
    r8 = t9;

    // 0x140a06db0: mov r15, qword ptr [rbp - 0x18]
    r15 = v2859;

    // 0x140a06db4: imul rdx, r15
    rdx = v3951;

    // 0x140a06dbb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3186;

    // 0x140a06dc2: mov rdi, rdx
    rdi = v3965;

    // 0x140a06de4: mov rbx, r10
    rbx = v3635;

    // 0x140a06dea: sub rcx, rax
    rcx = v4010;

    // 0x140a06e01: add rdi, rax
    rdi = v4036;

    // 0x140a06e04: mov r11, r9
    r11 = v3603;

    // 0x140a06e0b: add rdi, rdx
    rdi = v4044;

    // 0x140a06e1c: mov rcx, r13
    rcx = v3543;

    // 0x140a06e2d: mov rax, rcx
    rax = v4090;

    // 0x140a06e33: mov rdi, rax
    rdi = v4101;

    // 0x140a06e40: add r8d, esi
    r8 = t10;

    // 0x140a06e5a: mov rax, r13
    rax = v3543;

    // 0x140a06e6d: add rax, rdi
    rax = v4106;

    // 0x140a06e7d: mov r10, rax
    r10 = v4156;

    // 0x140a06e83: add r10, r10
    r10 = v4176;

    // 0x140a06e86: lea rbx, [rax + rdi]
    rbx = v4172;

    // 0x140a06e8a: mov rcx, rbx
    rcx = v4191;

    // 0x140a06e8d: sub rbx, r10
    rbx = v4191;

    // 0x140a06e90: mov r10, rax
    r10 = v4156;

    // 0x140a06ec3: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x140a06ecd: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x140a06ed5: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x140a06edd: mov rdi, qword ptr [r14 + 0x88]
    rdi = v2058;

    // 0x140a06ee8: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x140a06ef6: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2057;

    // 0x140a06f04: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x140a06f12: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x140a06f20: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2796;

    // 0x140a06f27: mov rax, qword ptr [rbp - 0x48]
    rax = v2844;

    // 0x140a06f40: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2912;

    // 0x140a06f56: mov rax, qword ptr [rbp - 0x68]
    rax = v3238;

    // 0x140a06f70: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3117;

    // 0x140a06f7c: mov rcx, rdx
    rcx = v4219;

    // 0x140a06f82: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3253;

    // 0x140a06fa1: mov rax, qword ptr [rbp - 0xd8]
    rax = v2792;

    // 0x140a06fc5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2809;

    // 0x140a06fcf: imul rdx, r15
    rdx = v4553;

    // 0x140a06ffb: add rax, rsi
    rax = v4612;

    // 0x140a0700f: imul rax, rdi
    rax = t11;

    // 0x140a0701d: mov r10, rax
    r10 = v4656;

    // 0x140a07020: mov rdi, rax
    rdi = v4656;

    // 0x140a07023: and r10, rcx
    r10 = t12;

    // 0x140a07030: imul rdx, r13
    rdx = t13;

    // 0x140a07045: and rax, rdx
    rax = t14;

    // 0x140a07048: imul rsi, rax, 0x38
    rsi = t15;

    // 0x140a0704c: mov rax, rdx
    rax = v4675;

    // 0x140a0704f: shr rax, 0x27
    rax = t16;

    // 0x140a0705d: mul rdx
    rax = t17;
    rdx = t18;

    // 0x140a07060: add rax, rsi
    rax = t19;

    // 0x140a07063: adc edx, 0
    rdx = t20;

    // 0x140a07070: mov r14, qword ptr [rsi + r12]
    r14 = v4456;

    // 0x140a07074: shl edx, 0x1e
    rdx = t21;

    // 0x140a0707e: lea r9, [rax + rdi]
    r9 = t22;

    // 0x140a07082: lea rsi, [rax + rdi]
    rsi = t22;

    // 0x140a07086: add rsi, 0x10
    rsi = t23;

    // 0x140a0708a: shr rax, 0x22
    rax = t24;

    // 0x140a0708e: or eax, edx
    rax = t25;

    // 0x140a07090: mov rdx, rdi
    rdx = v4664;

    // 0x140a07093: shr rdx, 0x22
    rdx = t26;

    // 0x140a07097: add eax, edx
    rax = t27;

    // 0x140a07099: and r9, rcx
    r9 = t28;

    // 0x140a070a5: seta dl
    rdx = t29;

    // 0x140a070a8: and rsi, rcx
    rsi = t30;

    // 0x140a070af: lea edi, [rax + rdx]
    rdi = t31;

    // 0x140a070b6: adc eax, edx
    rax = t32;

    // 0x140a070b8: shl rax, 0x22
    rax = t33;

    // 0x140a070bc: or rax, rsi
    rax = t34;

    // 0x140a070bf: mov rsi, rax
    rsi = v4884;

    // 0x140a070dc: imul r15, qword ptr [rbp - 0x88]
    r15 = t35;

    // 0x140a070e4: mov rax, r15
    rax = v4912;

    // 0x140a070e7: and rax, rcx
    rax = t36;

    // 0x140a070ea: lea rdx, [r14 + r15]
    rdx = v4912;

    // 0x140a070ee: and rdx, rcx
    rdx = t37;

    // 0x140a070f5: sub rcx, rsi
    rcx = t38;

    // 0x140a070f8: mov rdi, rcx
    rdi = v4936;

    // 0x140a070fb: mov r9, rsi
    r9 = v4891;

    // 0x140a07105: mov rcx, r14
    rcx = v4738;

    // 0x140a07108: mov r12, r14
    r12 = v4738;

    // 0x140a07116: shr r15, 0x22
    r15 = t39;

    // 0x140a0711d: adc r15d, ecx
    r15 = t40;

    // 0x140a07120: shl r15, 0x22
    r15 = t41;

    // 0x140a07124: or r15, rdx
    r15 = t42;

    // 0x140a07131: mov rdx, r15
    rdx = v5012;

    // 0x140a07134: xor rdx, rax
    rdx = t43;

    // 0x140a07137: imul rdx, rax
    rdx = t44;

    // 0x140a0713b: mov rcx, rdx
    rcx = v5030;

    // 0x140a0713e: shr rcx, 0x3c
    rcx = t45;

    // 0x140a07142: mov r14, rdx
    r14 = v5030;

    // 0x140a07145: shr r14, 0x20
    r14 = t46;

    // 0x140a07149: shr r14, cl
    r14 = t47;

    // 0x140a07156: mov r10, r15
    r10 = v5012;

    // 0x140a07159: xor r10, rsi
    r10 = t48;

    // 0x140a0715c: imul r10, rsi
    r10 = t49;

    // 0x140a07160: mov rcx, r10
    rcx = v5070;

    // 0x140a07163: shr rcx, 0x3c
    rcx = t50;

    // 0x140a07167: mov rbx, r10
    rbx = v5070;

    // 0x140a0716a: shr rbx, 0x20
    rbx = t51;

    // 0x140a0716e: shr rbx, cl
    rbx = t52;

    // 0x140a07171: xor r14, rdx
    r14 = t53;

    // 0x140a07174: imul r14, rax
    r14 = t54;

    // 0x140a07178: xor rbx, r10
    rbx = t55;

    // 0x140a0717b: imul rbx, rsi
    rbx = t56;

    // 0x140a0717f: xor rbx, r14
    rbx = t57;

    // 0x140a0718c: xor rax, rbx
    rax = t58;

    // 0x140a0718f: mov r10, rax
    r10 = v5130;

    // 0x140a071a3: mov rdx, r15
    rdx = v5012;

    // 0x140a071a6: xor rdx, rax
    rdx = t59;

    // 0x140a071a9: imul rdx, rax
    rdx = t60;

    // 0x140a071ad: mov rcx, rdx
    rcx = v5161;

    // 0x140a071b0: shr rcx, 0x3c
    rcx = t61;

    // 0x140a071b4: mov rsi, rdx
    rsi = v5161;

    // 0x140a071b7: shr rsi, 0x20
    rsi = t62;

    // 0x140a071bb: shr rsi, cl
    rsi = t63;

    // 0x140a071be: xor rsi, rdx
    rsi = t64;

    // 0x140a071c1: imul rsi, rax
    rsi = t65;

    // 0x140a071c5: xor rsi, r14
    rsi = t66;

    // 0x140a071d2: xor rcx, rsi
    rcx = t67;

    // 0x140a071de: or rcx, r10
    rcx = t68;

    // 0x140a071e1: sete al
    rax = t69;

    // 0x140a071ee: mov rsi, r15
    rsi = v5012;

    // 0x140a071f1: xor rsi, rdx
    rsi = t70;

    // 0x140a071f4: imul rsi, rdx
    rsi = t71;

    // 0x140a071f8: mov rcx, rsi
    rcx = v5255;

    // 0x140a071fb: shr rcx, 0x3c
    rcx = t72;

    // 0x140a071ff: mov r10, rsi
    r10 = v5255;

    // 0x140a07202: shr r10, 0x20
    r10 = t73;

    // 0x140a07206: shr r10, cl
    r10 = t74;

    // 0x140a07210: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3605;

    // 0x140a07218: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3620;

    // 0x140a07221: mov r8, rcx
    r8 = v5284;

    // 0x140a07224: xor r10, rsi
    r10 = t75;

    // 0x140a07227: imul r10, rdx
    r10 = t76;

    // 0x140a0722b: xor r10, r14
    r10 = t77;

    // 0x140a07238: xor rcx, r10
    rcx = t78;

    // 0x140a07247: sete cl
    rcx = t79;

    // 0x140a0724a: and ecx, eax
    rcx = t80;

    // 0x140a07250: imul rdi, rcx
    rdi = t81;

    // 0x140a0725b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3289;

    // 0x140a07262: or rax, r11
    rax = v5384;

    // 0x140a07265: mov rcx, r8
    rcx = v5306;

    // 0x140a07268: sub rcx, r9
    rcx = t82;

    // 0x140a0726b: sub rcx, rdi
    rcx = t83;

    // 0x140a0726e: imul rcx, rax
    rcx = v5403;

    // 0x140a07283: mov rsi, r13
    rsi = v4401;

    // 0x140a07286: xor rsi, rax
    rsi = t84;

    // 0x140a07289: imul rsi, rax
    rsi = t85;

    // 0x140a0728d: mov rcx, rsi
    rcx = v5437;

    // 0x140a07290: shr rcx, 0x3c
    rcx = t86;

    // 0x140a07294: mov rdx, rsi
    rdx = v5437;

    // 0x140a07297: shr rdx, 0x20
    rdx = t87;

    // 0x140a0729b: shr rdx, cl
    rdx = t88;

    // 0x140a072a8: mov r10, r13
    r10 = v4401;

    // 0x140a072ab: xor r10, r8
    r10 = t89;

    // 0x140a072ae: imul r10, r8
    r10 = t90;

    // 0x140a072b2: mov rcx, r10
    rcx = v5477;

    // 0x140a072b5: shr rcx, 0x3c
    rcx = t91;

    // 0x140a072b9: mov rdi, r10
    rdi = v5477;

    // 0x140a072bc: shr rdi, 0x20
    rdi = t92;

    // 0x140a072c0: shr rdi, cl
    rdi = t93;

    // 0x140a072c3: xor rdx, rsi
    rdx = t94;

    // 0x140a072c6: imul rdx, rax
    rdx = t95;

    // 0x140a072ca: xor rdi, r10
    rdi = t96;

    // 0x140a072cd: imul rdi, r8
    rdi = t97;

    // 0x140a072db: mov r8, r13
    r8 = v4401;

    // 0x140a072de: xor r8, rsi
    r8 = t98;

    // 0x140a072e1: imul r8, rsi
    r8 = t99;

    // 0x140a072e5: mov rcx, r8
    rcx = v5539;

    // 0x140a072e8: shr rcx, 0x3c
    rcx = t100;

    // 0x140a072ec: mov rax, r8
    rax = v5539;

    // 0x140a072ef: shr rax, 0x20
    rax = t101;

    // 0x140a072f3: shr rax, cl
    rax = t102;

    // 0x140a072f6: xor rax, r8
    rax = t103;

    // 0x140a072f9: imul rax, rsi
    rax = t104;

    // 0x140a072fd: xor rax, rdx
    rax = t105;

    // 0x140a0730a: mov r8, r13
    r8 = v4401;

    // 0x140a0730d: xor r8, rsi
    r8 = t106;

    // 0x140a07310: imul r8, rsi
    r8 = t107;

    // 0x140a07314: mov rcx, r8
    rcx = v5597;

    // 0x140a07317: shr rcx, 0x3c
    rcx = t108;

    // 0x140a0731b: mov r10, r8
    r10 = v5597;

    // 0x140a0731e: shr r10, 0x20
    r10 = t109;

    // 0x140a07322: shr r10, cl
    r10 = t110;

    // 0x140a0732f: xor rcx, rax
    rcx = t111;

    // 0x140a07332: xor r10, r8
    r10 = t112;

    // 0x140a07335: imul r10, rsi
    r10 = t113;

    // 0x140a07339: xor r10, rdx
    r10 = t114;

    // 0x140a07346: xor r8, r10
    r8 = t115;

    // 0x140a07349: xor rdi, rdx
    rdi = t116;

    // 0x140a0735d: add rax, rdi
    rax = t117;

    // 0x140a07362: or r8, rcx
    r8 = t118;

    // 0x140a07365: sete sil
    rsi = t119;

    // 0x140a07373: xor r13, r8
    r13 = t120;

    // 0x140a07376: imul r13, r8
    r13 = t121;

    // 0x140a0737a: mov rcx, r13
    rcx = v5715;

    // 0x140a0737d: shr rcx, 0x3c
    rcx = t122;

    // 0x140a07381: mov rbx, r13
    rbx = v5715;

    // 0x140a07384: shr rbx, 0x20
    rbx = t123;

    // 0x140a07388: shr rbx, cl
    rbx = t124;

    // 0x140a0738b: xor rbx, r13
    rbx = t125;

    // 0x140a0738e: imul rbx, r8
    rbx = t126;

    // 0x140a07392: xor rbx, rdx
    rbx = t127;

    // 0x140a073a7: sete cl
    rcx = t128;

    // 0x140a073aa: and ecx, esi
    rcx = t129;

    // 0x140a073ac: mov rdi, rcx
    rdi = v5777;

    // 0x140a073bd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3543;

    // 0x140a073c4: mov r10, rdx
    r10 = v5799;

    // 0x140a073c7: xor r10, r8
    r10 = v5797;

    // 0x140a073ce: mov rcx, r10
    rcx = v5810;

    // 0x140a073d5: mov rsi, r10
    rsi = v5810;

    // 0x140a073e9: mov r12, rdx
    r12 = v5799;

    // 0x140a073ec: mov r9, rdx
    r9 = v5799;

    // 0x140a073ef: xor r12, rbx
    r12 = v5839;

    // 0x140a073f6: mov rcx, r12
    rcx = v5852;

    // 0x140a073fd: mov rdx, r12
    rdx = v5852;

    // 0x140a0742f: mov r10, r9
    r10 = v5843;

    // 0x140a07432: xor r10, rsi
    r10 = v5919;

    // 0x140a07439: mov rcx, r10
    rcx = v5930;

    // 0x140a07440: mov rbx, r10
    rbx = v5930;

    // 0x140a07461: imul rax, rdi
    rax = t130;

    // 0x140a07465: mov r11, qword ptr [rbp - 0x50]
    r11 = v2809;

    // 0x140a0746c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2859;

    // 0x140a07480: sub r10, rax
    r10 = t131;

    // 0x140a07483: imul r10, rsi
    r10 = v6016;

    // 0x140a07497: mov r8, r9
    r8 = v5843;

    // 0x140a0749a: mov r13, r9
    r13 = v5843;

    // 0x140a0749d: xor r8, rsi
    r8 = v6037;

    // 0x140a074a4: mov rcx, r8
    rcx = v6050;

    // 0x140a074ab: mov r12, r8
    r12 = v6050;

    // 0x140a074bf: mov r9, rdi
    r9 = v6090;

    // 0x140a074d8: mov rdi, rsi
    rdi = v6123;

    // 0x140a074e5: mov rbx, r13
    rbx = v6041;

    // 0x140a074e8: xor rbx, r8
    rbx = v6127;

    // 0x140a074ef: mov rcx, rbx
    rcx = v6138;

    // 0x140a074f6: mov rsi, rbx
    rsi = v6138;

    // 0x140a07506: mov r12, rdi
    r12 = v6169;

    // 0x140a07517: add r10, rax
    r10 = t132;

    // 0x140a0751a: sub rsi, r10
    rsi = t133;

    // 0x140a07527: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4323;

    // 0x140a0752b: mov r8, rdi
    r8 = v6225;

    // 0x140a0752e: xor r8, rdx
    r8 = t134;

    // 0x140a07531: imul r8, rdx
    r8 = t135;

    // 0x140a07535: mov rcx, r8
    rcx = v6236;

    // 0x140a07538: shr rcx, 0x3c
    rcx = t136;

    // 0x140a0753c: mov rax, r8
    rax = v6236;

    // 0x140a0753f: shr rax, 0x20
    rax = t137;

    // 0x140a07543: shr rax, cl
    rax = t138;

    // 0x140a07550: add r9, rsi
    r9 = t139;

    // 0x140a07553: xor rax, r8
    rax = t140;

    // 0x140a07556: imul rax, rdx
    rax = t141;

    // 0x140a07564: mov rsi, rdi
    rsi = v6225;

    // 0x140a07567: xor rsi, rdx
    rsi = t142;

    // 0x140a0756a: imul rsi, rdx
    rsi = t143;

    // 0x140a0756e: mov rcx, rsi
    rcx = v6297;

    // 0x140a07571: shr rcx, 0x3c
    rcx = t144;

    // 0x140a07575: mov r8, rsi
    r8 = v6297;

    // 0x140a07578: shr r8, 0x20
    r8 = t145;

    // 0x140a0757c: shr r8, cl
    r8 = t146;

    // 0x140a0757f: xor r8, rsi
    r8 = t147;

    // 0x140a07582: imul r8, rdx
    r8 = t148;

    // 0x140a07586: xor r8, rax
    r8 = t149;

    // 0x140a07593: xor rdx, r8
    rdx = t150;

    // 0x140a075a0: mov r8, rdi
    r8 = v6225;

    // 0x140a075a3: xor r8, rsi
    r8 = t151;

    // 0x140a075a6: imul r8, rsi
    r8 = t152;

    // 0x140a075aa: mov rcx, r8
    rcx = v6364;

    // 0x140a075ad: shr rcx, 0x3c
    rcx = t153;

    // 0x140a075b1: mov rbx, r8
    rbx = v6364;

    // 0x140a075b4: shr rbx, 0x20
    rbx = t154;

    // 0x140a075b8: shr rbx, cl
    rbx = t155;

    // 0x140a075bb: xor rbx, r8
    rbx = t156;

    // 0x140a075be: imul rbx, rsi
    rbx = t157;

    // 0x140a075c6: xor rbx, rax
    rbx = t158;

    // 0x140a075d5: xor rsi, rbx
    rsi = t159;

    // 0x140a075d8: sete cl
    rcx = t160;

    // 0x140a075ec: mov rbx, rdi
    rbx = v6225;

    // 0x140a075ef: xor rbx, r8
    rbx = t161;

    // 0x140a075f2: imul rbx, r8
    rbx = t162;

    // 0x140a075f6: mov rcx, rbx
    rcx = v6455;

    // 0x140a075f9: shr rcx, 0x3c
    rcx = t163;

    // 0x140a075fd: mov r13, rbx
    r13 = v6455;

    // 0x140a07600: shr r13, 0x20
    r13 = t164;

    // 0x140a07604: shr r13, cl
    r13 = t165;

    // 0x140a07607: xor r13, rbx
    r13 = t166;

    // 0x140a0760a: imul r13, r8
    r13 = t167;

    // 0x140a0760e: xor r13, rax
    r13 = t168;

    // 0x140a0761b: xor rax, r13
    rax = t169;

    // 0x140a0761e: or rax, rdx
    rax = t170;

    // 0x140a0762a: or rsi, rax
    rsi = t171;

    // 0x140a0762d: setne cl
    rcx = t172;

    // 0x140a07630: add r9, r10
    r9 = v6207;

    // 0x140a07633: mov rax, qword ptr [rbp - 0x10]
    rax = v3319;

    // 0x140a07639: mov r8, rcx
    r8 = v6555;

    // 0x140a07640: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5351;

    // 0x140a07654: xor r15, rax
    r15 = t173;

    // 0x140a07657: imul r15, rax
    r15 = t174;

    // 0x140a0765b: mov rcx, r15
    rcx = v6604;

    // 0x140a0765e: shr rcx, 0x3c
    rcx = t175;

    // 0x140a07662: mov rdx, r15
    rdx = v6604;

    // 0x140a07665: shr rdx, 0x20
    rdx = t176;

    // 0x140a07669: shr rdx, cl
    rdx = t177;

    // 0x140a0766c: xor rdx, r15
    rdx = t178;

    // 0x140a0766f: imul rdx, rax
    rdx = t179;

    // 0x140a07673: xor rdx, r14
    rdx = t180;

    // 0x140a07676: mov rsi, rdx
    rsi = v6644;

    // 0x140a07680: mov rdx, r9
    rdx = v6545;

    // 0x140a07683: neg rdx
    rdx = t181;

    // 0x140a07690: sub rax, r9
    rax = t182;

    // 0x140a07697: mov rcx, rdx
    rcx = v6666;

    // 0x140a0769a: sub rcx, rax
    rcx = v6688;

    // 0x140a076a7: add r10, rcx
    r10 = t183;

    // 0x140a076aa: add r10, rsi
    r10 = t184;

    // 0x140a076b1: sub rdx, rax
    rdx = v6666;

    // 0x140a076b4: sub rdx, r10
    rdx = v6720;

    // 0x140a076c1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4456;

    // 0x140a076c5: mov r8, rdi
    r8 = v6738;

    // 0x140a076c8: xor r8, rsi
    r8 = v6736;

    // 0x140a076cf: mov rcx, r8
    rcx = v6749;

    // 0x140a076d6: mov r14, r8
    r14 = v6749;

    // 0x140a076ea: add rbx, rdx
    rbx = t185;

    // 0x140a076fe: mov r8, rdi
    r8 = v6738;

    // 0x140a07701: xor r8, rsi
    r8 = v6799;

    // 0x140a07708: mov rcx, r8
    rcx = v6810;

    // 0x140a0770f: mov rdx, r8
    rdx = v6810;

    // 0x140a0772d: mov r8, rdi
    r8 = v6738;

    // 0x140a07730: mov r12, rdi
    r12 = v6738;

    // 0x140a07733: xor r8, rsi
    r8 = v6857;

    // 0x140a0773a: mov rcx, r8
    rcx = v6870;

    // 0x140a07741: mov r15, r8
    r15 = v6870;

    // 0x140a07748: shr r15, cl
    r15 = v6885;

    // 0x140a07772: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4052;

    // 0x140a07796: mov r14, r12
    r14 = v6861;

    // 0x140a07799: xor r14, r8
    r14 = v6972;

    // 0x140a077a0: mov rcx, r14
    rcx = v6983;

    // 0x140a077a7: mov r15, r14
    r15 = v6983;

    // 0x140a077e4: mov r8, r12
    r8 = v6861;

    // 0x140a077e7: xor r8, rsi
    r8 = v7060;

    // 0x140a077ee: mov rcx, r8
    rcx = v7071;

    // 0x140a077f5: mov r14, r8
    r14 = v7071;

    // 0x140a07809: sub r14, r9
    r14 = t186;

    // 0x140a0780c: sub r14, rax
    r14 = v7118;

    // 0x140a0780f: sub r14, rbx
    r14 = v7126;

    // 0x140a07812: sub r14, r10
    r14 = v7134;

    // 0x140a0781f: add rcx, r14
    rcx = t187;

    // 0x140a07822: add r9, qword ptr [rbp - 0xc8]
    r9 = t188;

    // 0x140a07829: add r9, rax
    r9 = v7160;

    // 0x140a0782c: add r9, r10
    r9 = v7168;

    // 0x140a0782f: add r9, rbx
    r9 = v7176;

    // 0x140a07836: mov r12, rdi
    r12 = v7053;

    // 0x140a0784a: add r9, rax
    r9 = t189;

    // 0x140a0784d: add r9, rcx
    r9 = v7211;

    // 0x140a07854: mov rdx, r11
    rdx = v5990;

    // 0x140a0785f: mov rax, qword ptr [rbp - 0xb8]
    rax = v4422;

    // 0x140a07869: mov r13, qword ptr [rbp - 0x78]
    r13 = v4310;

    // 0x140a0786d: sub r13, rax
    r13 = v7266;

    // 0x140a07870: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5777;

    // 0x140a07874: mov rcx, rsi
    rcx = v7276;

    // 0x140a07877: imul rcx, r13
    rcx = t190;

    // 0x140a0787b: add rax, rcx
    rax = v7280;

    // 0x140a0787e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3654;

    // 0x140a07885: sub rdi, rax
    rdi = t191;

    // 0x140a07888: mov r14, qword ptr [rbp - 0x30]
    r14 = v5996;

    // 0x140a0788c: imul rdi, r14
    rdi = v7294;

    // 0x140a07890: add rcx, rdi
    rcx = t192;

    // 0x140a07893: sub r13, rcx
    r13 = t193;

    // 0x140a078a4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4738;

    // 0x140a078ab: mov rdx, r11
    rdx = v7341;

    // 0x140a078b8: sub rcx, rax
    rcx = t194;

    // 0x140a078bb: add rcx, rdx
    rcx = v7354;

    // 0x140a078be: mov r10, r13
    r10 = v7316;

    // 0x140a078c1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6169;

    // 0x140a078d3: mov r8, qword ptr [rbp - 0x28]
    r8 = v4323;

    // 0x140a078d7: imul r9, r8
    r9 = t195;

    // 0x140a078e5: imul rbx, r8
    rbx = t196;

    // 0x140a078e9: sub r8, r11
    r8 = v7380;

    // 0x140a078ec: or r14, rsi
    r14 = t197;

    // 0x140a078ef: or r14, rdx
    r14 = v7400;

    // 0x140a078f6: imul r8, r14
    r8 = t198;

    // 0x140a078fa: add r8, r11
    r8 = v7425;

    // 0x140a078fd: mov rsi, r11
    rsi = v7341;

    // 0x140a07900: sub rsi, rax
    rsi = t199;

    // 0x140a07903: mov rdx, rdi
    rdx = v7304;

    // 0x140a07906: sub rsi, rdi
    rsi = t200;

    // 0x140a07909: sub rsi, r10
    rsi = v7449;

    // 0x140a0790c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6555;

    // 0x140a07914: sub rcx, rdx
    rcx = t201;

    // 0x140a07917: sub rcx, r10
    rcx = v7471;

    // 0x140a0791a: add r10, rsi
    r10 = v7467;

    // 0x140a0791d: sub rcx, rsi
    rcx = v7479;

    // 0x140a07920: add rdx, rax
    rdx = t202;

    // 0x140a07923: mov rax, r13
    rax = v7316;

    // 0x140a07926: sub rax, r10
    rax = v7511;

    // 0x140a07929: add rdx, r10
    rdx = v7503;

    // 0x140a0792c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6577;

    // 0x140a07934: sub rcx, rax
    rcx = v7495;

    // 0x140a07937: add rdx, rax
    rdx = v7521;

    // 0x140a0793a: or r12, qword ptr [rbp - 0x70]
    r12 = v6946;

    // 0x140a07942: mov r10, r12
    r10 = v7551;

    // 0x140a07949: add rdx, rcx
    rdx = v7543;

    // 0x140a07953: sub r9, r8
    r9 = t203;

    // 0x140a0795a: sub rbx, r8
    rbx = t204;

    // 0x140a0795d: sub rbx, r9
    rbx = v7606;

    // 0x140a07960: mov r15, qword ptr [rbp - 0x40]
    r15 = v4336;

    // 0x140a07964: mov rax, r15
    rax = v7622;

    // 0x140a07967: sub rax, r8
    rax = t205;

    // 0x140a0796a: sub rax, r9
    rax = v7626;

    // 0x140a0796d: add r9, r8
    r9 = v7429;

    // 0x140a07974: mov r12, rsi
    r12 = v7529;

    // 0x140a07977: sub rax, rbx
    rax = v7634;

    // 0x140a0797a: add r9, rbx
    r9 = v7642;

    // 0x140a07981: add r9, rax
    r9 = v7664;

    // 0x140a07988: mov r10, qword ptr [rbp - 0x118]
    r10 = v4405;

    // 0x140a07996: mov rdx, rax
    rdx = v7697;

    // 0x140a07999: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4375;

    // 0x140a079a0: and eax, ecx
    rax = t206;

    // 0x140a079a2: add rax, rax
    rax = t207;

    // 0x140a079a5: lea r13, [r10 + rcx]
    r13 = v7701;

    // 0x140a079a9: add r13, 0x466af1c3
    r13 = t208;

    // 0x140a079b0: mov r8, rcx
    r8 = v7701;

    // 0x140a079b3: mov rbx, r13
    rbx = v7721;

    // 0x140a079b6: sub r13, rax
    r13 = t209;

    // 0x140a079c3: mov r14, qword ptr [rbp - 0x120]
    r14 = v4362;

    // 0x140a079ca: mov rsi, r14
    rsi = v7743;

    // 0x140a079cd: and rsi, r11
    rsi = t210;

    // 0x140a079da: mov rdi, r10
    rdi = v7695;

    // 0x140a079e3: and rbx, r9
    rbx = t211;

    // 0x140a079ea: shr rcx, 0x21
    rcx = t212;

    // 0x140a079ee: mov rax, r8
    rax = v7729;

    // 0x140a079f1: shr rax, 0x20
    rax = t213;

    // 0x140a079f5: mov r8, rdx
    r8 = v7765;

    // 0x140a07a0a: and edi, eax
    rdi = t214;

    // 0x140a07a0f: adc r10d, ecx
    r10 = t215;

    // 0x140a07a1c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4058;

    // 0x140a07a23: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4635;

    // 0x140a07a2e: mov rax, r13
    rax = v7733;

    // 0x140a07a31: and rax, r9
    rax = t216;

    // 0x140a07a37: sbb r10d, edi
    r10 = t217;

    // 0x140a07a3a: mov ecx, r10d
    rcx = t217;

    // 0x140a07a3d: shl r10, 0x21
    r10 = t218;

    // 0x140a07a41: or r10, rax
    r10 = t219;

    // 0x140a07a44: and r10, r11
    r10 = t220;

    // 0x140a07a47: imul r10, rsi
    r10 = t221;

    // 0x140a07a4b: shr ecx, 3
    rcx = t222;

    // 0x140a07a4e: mov eax, r14d
    rax = t223;

    // 0x140a07a51: mov rdx, r14
    rdx = v7743;

    // 0x140a07a54: imul eax, ecx
    rax = t224;

    // 0x140a07a57: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4855;

    // 0x140a07a5b: shl rcx, 0x22
    rcx = t225;

    // 0x140a07a5f: add rcx, qword ptr [rbp - 0x80]
    rcx = t226;

    // 0x140a07a71: imul rsi, rcx
    rsi = t227;

    // 0x140a07a75: add rsi, r14
    rsi = t228;

    // 0x140a07a7c: shr rdx, 0x24
    rdx = t229;

    // 0x140a07a80: imul edx, r13d
    rdx = t230;

    // 0x140a07a84: add edx, eax
    rdx = t231;

    // 0x140a07a86: shl rdx, 0x24
    rdx = t232;

    // 0x140a07a8a: add rdx, r10
    rdx = t233;

    // 0x140a07a8d: mov rcx, r15
    rcx = v7622;

    // 0x140a07a90: sub rcx, rdx
    rcx = t234;

    // 0x140a07a93: mov rax, rcx
    rax = v8033;

    // 0x140a07a96: mov r15, qword ptr [rbp - 0x28]
    r15 = v7407;

    // 0x140a07a9a: imul rax, r15
    rax = t235;

    // 0x140a07a9e: mov r11, qword ptr [rbp - 0x158]
    r11 = v4664;

    // 0x140a07aa5: sub r11, rdx
    r11 = t236;

    // 0x140a07aa8: add rdx, rax
    rdx = t237;

    // 0x140a07aab: sub r11, rax
    r11 = t238;

    // 0x140a07aae: sub rcx, rax
    rcx = t239;

    // 0x140a07ab1: mov r14, qword ptr [rbp - 0x58]
    r14 = v6555;

    // 0x140a07ab5: or r12, r14
    r12 = v8083;

    // 0x140a07abc: add rdx, r11
    rdx = v8059;

    // 0x140a07abf: sub rcx, r11
    rcx = v8075;

    // 0x140a07ac2: mov r8, qword ptr [rbp - 0x10]
    r8 = v7551;

    // 0x140a07aca: add rcx, rdx
    rcx = v8096;

    // 0x140a07ad1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4422;

    // 0x140a07ad8: mov rdx, rcx
    rdx = v8137;

    // 0x140a07aec: mov rsi, rcx
    rsi = v8137;

    // 0x140a07af6: or rsi, rdx
    rsi = v8184;

    // 0x140a07af9: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4349;

    // 0x140a07b00: sub rcx, rsi
    rcx = v8198;

    // 0x140a07b03: or r12, r15
    r12 = v8043;

    // 0x140a07b06: imul r12, rcx
    r12 = t240;

    // 0x140a07b14: mov r10, qword ptr [rbp - 0x50]
    r10 = v2809;

    // 0x140a07b22: sub rdx, rsi
    rdx = v8230;

    // 0x140a07b25: add rsi, r12
    rsi = v8215;

    // 0x140a07b28: sub rdx, r12
    rdx = t241;

    // 0x140a07b35: add r11, rdx
    r11 = t242;

    // 0x140a07b3c: add r11, rsi
    r11 = v8246;

    // 0x140a07b56: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3543;

    // 0x140a07b80: imul r13, qword ptr [rbp - 0x38]
    r13 = t243;

    // 0x140a07b85: lea r9, [rdx + r13]
    r9 = t244;

    // 0x140a07b89: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4515;

    // 0x140a07b90: sub rcx, r9
    rcx = t245;

    // 0x140a07b93: add rcx, r8
    rcx = t246;

    // 0x140a07b96: mov r15, qword ptr [rbp - 0x30]
    r15 = v5996;

    // 0x140a07b9a: imul rcx, r15
    rcx = v8335;

    // 0x140a07b9e: sub r8, rcx
    r8 = t247;

    // 0x140a07ba1: add rbx, r8
    rbx = v8349;

    // 0x140a07ba4: sub rbx, rdx
    rbx = t248;

    // 0x140a07ba7: add rdi, r8
    rdi = v8349;

    // 0x140a07baa: sub rdi, rdx
    rdi = t249;

    // 0x140a07bad: add rsi, r8
    rsi = t250;

    // 0x140a07bb0: sub rsi, r13
    rsi = t251;

    // 0x140a07bb3: sub rbx, r13
    rbx = t252;

    // 0x140a07bb6: sub rdi, r13
    rdi = t253;

    // 0x140a07bd8: mov eax, dword ptr [rbp - 0x9c]
    rax = t7;

    // 0x140a07bde: sub edx, eax
    rdx = t254;

    // 0x140a07be0: add edx, 0x8a554394
    rdx = t255;

    // 0x140a07be6: imul edx, r13d
    rdx = t255;

    // 0x140a07bea: add edx, eax
    rdx = t256;

    // 0x140a07bec: sub r8, r9
    r8 = t257;

    // 0x140a07bef: add r8, rdx
    r8 = t258;

    // 0x140a07bf2: add rcx, r9
    rcx = t259;

    // 0x140a07bf5: mov r12, qword ptr [rbp - 0x18]
    r12 = v6169;

    // 0x140a07bfd: sub rbx, rsi
    rbx = v8405;

    // 0x140a07c00: sub rdi, rsi
    rdi = v8413;

    // 0x140a07c03: sub r8, rsi
    r8 = v8491;

    // 0x140a07c06: add rcx, rsi
    rcx = v8499;

    // 0x140a07c09: mov r10, r14
    r10 = v8083;

    // 0x140a07c10: sub rdi, rbx
    rdi = v8521;

    // 0x140a07c13: sub r8, rbx
    r8 = v8529;

    // 0x140a07c16: add rcx, rbx
    rcx = v8537;

    // 0x140a07c19: mov r13, qword ptr [rbp - 0x20]
    r13 = v6577;

    // 0x140a07c21: sub r8, rdi
    r8 = v8559;

    // 0x140a07c24: add rcx, rdi
    rcx = v8567;

    // 0x140a07c31: add rdi, rcx
    rdi = t260;

    // 0x140a07c34: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7551;

    // 0x140a07c3c: add rdi, r8
    rdi = v8599;

    // 0x140a07c49: imul rax, qword ptr [rbp - 0x48]
    rax = t261;

    // 0x140a07c58: sete dl
    rdx = t262;

    // 0x140a07c5b: mov r14, qword ptr [rbp - 0x100]
    r14 = v6431;

    // 0x140a07c62: and r14d, edx
    r14 = t263;

    // 0x140a07c65: mov r8, r14
    r8 = v8647;

    // 0x140a07c68: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3289;

    // 0x140a07c6f: or r8, rbx
    r8 = t264;

    // 0x140a07c72: or r8, rsi
    r8 = v8658;

    // 0x140a07c75: or r8, r13
    r8 = v8665;

    // 0x140a07c78: imul r8, qword ptr [rbp - 0x80]
    r8 = t265;

    // 0x140a07c7d: add r8, rax
    r8 = t266;

    // 0x140a07c8e: mov r9, qword ptr [rbp - 0x98]
    r9 = v3023;

    // 0x140a07c95: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4375;

    // 0x140a07c9c: sub rcx, r9
    rcx = t267;

    // 0x140a07c9f: sub rcx, rax
    rcx = t268;

    // 0x140a07cac: add rdx, rcx
    rdx = t269;

    // 0x140a07caf: mov rsi, r15
    rsi = v8343;

    // 0x140a07cb2: mov r15, r10
    r15 = v8545;

    // 0x140a07cb5: or rsi, r10
    rsi = v8730;

    // 0x140a07cb8: or rsi, r12
    rsi = v8734;

    // 0x140a07cbb: mov r12, qword ptr [rbp - 0x38]
    r12 = v5777;

    // 0x140a07cbf: or rsi, r12
    rsi = t270;

    // 0x140a07cc2: mov r10, qword ptr [rbp - 0x10]
    r10 = v7551;

    // 0x140a07cc6: or rsi, r10
    rsi = v8750;

    // 0x140a07cc9: or rsi, r13
    rsi = v8759;

    // 0x140a07ccc: imul rsi, rdx
    rsi = t271;

    // 0x140a07ce0: add rdx, rsi
    rdx = t272;

    // 0x140a07ce3: mov rax, qword ptr [rbp - 0x150]
    rax = v5328;

    // 0x140a07cea: or rax, qword ptr [rbp - 0x160]
    rax = t273;

    // 0x140a07cf1: mov rsi, rbx
    rsi = v8656;

    // 0x140a07cf4: or r14d, esi
    r14 = t274;

    // 0x140a07cf7: or rax, qword ptr [rbp - 0x168]
    rax = t275;

    // 0x140a07cfe: mov rax, qword ptr [rbp - 0x148]
    rax = v4891;

    // 0x140a07d05: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5369;

    // 0x140a07d0c: lea rax, [rcx + rax]
    rax = t276;

    // 0x140a07d10: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5411;

    // 0x140a07d17: mov al, byte ptr [rcx + rax]
    rax = t277;

    // 0x140a07d1a: mov rbx, qword ptr [rbp - 0x188]
    rbx = v3163;

    // 0x140a07d21: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7219;

    // 0x140a07d28: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7575;

    // 0x140a07d33: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7676;

    // 0x140a07d3b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8118;

    // 0x140a07d62: setne cl
    rcx = t278;

    // 0x140a07d65: mov rdx, rsi
    rdx = v8812;

    // 0x140a07d68: or dl, cl
    rdx = t279;

    // 0x140a07d6a: movzx ecx, dl
    rcx = t280;

    // 0x140a07d6d: and ecx, r14d
    rcx = t281;

    // 0x140a07d7a: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t282;

    // 0x140a07d82: or rcx, r10
    rcx = v8953;

    // 0x140a07d85: imul rdx, rcx
    rdx = t283;

    // 0x140a07d89: add rdx, qword ptr [rbp - 0x180]
    rdx = t284;

    // 0x140a07d97: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4388;

    // 0x140a07d9e: mov rcx, rsi
    rcx = v8996;

    // 0x140a07da1: mov cl, al
    rcx = t285;

    // 0x140a07dad: imul rax, rcx
    rax = t286;

    // 0x140a07db1: mov rcx, rsi
    rcx = v8996;

    // 0x140a07db4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4456;

    // 0x140a07db8: sub rcx, rdx
    rcx = v9008;

    // 0x140a07dbb: mov r8, qword ptr [rbp - 0x28]
    r8 = v7407;

    // 0x140a07dbf: imul r8, rcx
    r8 = t287;

    // 0x140a07dc3: add rdx, r8
    rdx = v9022;

    // 0x140a07dc6: sub rax, rdx
    rax = t288;

    // 0x140a07dcd: add r8, rax
    r8 = v9022;

    // 0x140a07dd0: sub rcx, r8
    rcx = t289;

    // 0x140a07dd3: and rsi, 0xffffffffffffff00
    rsi = t290;

    // 0x140a07dda: sub rsi, rdx
    rsi = t291;

    // 0x140a07ddd: add rsi, qword ptr [rbp - 0x198]
    rsi = v9069;

    // 0x140a07de4: add rdx, rax
    rdx = v9026;

    // 0x140a07de7: sub rsi, rax
    rsi = v9077;

    // 0x140a07dea: mov rax, rsi
    rax = v9093;

    // 0x140a07df1: add rdx, rcx
    rdx = v9085;

    // 0x140a07df4: sub rax, rcx
    rax = v9101;

    // 0x140a07dfb: add rax, rdx
    rax = v9107;

    // 0x140a07e0f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5662;

    // 0x140a07e16: sub rax, rcx
    rax = t292;

    // 0x140a07e1d: add rax, rcx
    rax = v9148;

    // 0x140a07e20: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6644;

    // 0x140a07e27: sub rdx, rax
    rdx = t293;

    // 0x140a07e34: add rcx, rdx
    rcx = t294;

    // 0x140a07e37: add rax, qword ptr [rbp - 0xc8]
    rax = t295;

    // 0x140a07e48: add rdx, rax
    rdx = t296;

    // 0x140a07e4f: add rdx, rcx
    rdx = v9200;

    // 0x140a07e6a: imul r10, r12
    r10 = t297;

    // 0x140a07e78: imul rcx, r12
    rcx = t298;

    // 0x140a07e86: add rax, rcx
    rax = t299;

    // 0x140a07e89: imul rax, qword ptr [rbp - 0x30]
    rax = v9253;

    // 0x140a07e8e: sub rcx, rax
    rcx = t300;

    // 0x140a07e9b: add rdx, rcx
    rdx = t301;

    // 0x140a07ea3: sub rcx, rdx
    rcx = v9265;

    // 0x140a07eb0: add rsi, rcx
    rsi = t302;

    // 0x140a07eb7: sub rcx, rsi
    rcx = v9287;

    // 0x140a07ec4: add rdi, rcx
    rdi = t303;

    // 0x140a07ecb: sub rcx, rdi
    rcx = v9309;

    // 0x140a07ed8: add r8, rcx
    r8 = t304;

    // 0x140a07ee0: sub rcx, r8
    rcx = v9331;

    // 0x140a07eed: add r9, rcx
    r9 = t305;

    // 0x140a07ef8: mov rcx, r10
    rcx = v9241;

    // 0x140a07efb: add rcx, qword ptr [rbp - 0xd8]
    rcx = t306;

    // 0x140a07f02: add rcx, rax
    rcx = t307;

    // 0x140a07f05: add rcx, rdx
    rcx = v9385;

    // 0x140a07f08: add rcx, rsi
    rcx = v9393;

    // 0x140a07f0b: add rcx, rdi
    rcx = v9401;

    // 0x140a07f0e: add rcx, r8
    rcx = v9409;

    // 0x140a07f11: add rcx, r9
    rcx = v9417;

    // 0x140a07f1e: add rax, rcx
    rax = t308;

    // 0x140a07f21: add rax, qword ptr [rbp - 0x60]
    rax = t309;

    // 0x140a07f25: mov r12, rbx
    r12 = v8839;

    // 0x140a07f2f: pop rbp
    rbp = v2057;

    // 0x140455213: mov rsp, r12
    rsp = v9451;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8854;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8867;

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
    rsi = v8880;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8276;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8613;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8683;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8795;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8977;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9127;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140455223: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t310;
    *(uint8_t*)0x7fff001fee4e = t311;
    *(uint8_t*)0x7fff001fee4d = t312;
    *(uint8_t*)0x7fff001fee4c = t313;
    *(uint8_t*)0x7fff001fee4b = t314;
    *(uint8_t*)0x7fff001fee4a = t315;
    *(uint8_t*)0x7fff001fee49 = t316;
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
    *(uint8_t*)0x7fff001fee77 = t317;
    *(uint8_t*)0x7fff001fee76 = t318;
    *(uint8_t*)0x7fff001fee75 = t319;
    *(uint8_t*)0x7fff001fee74 = t320;
    *(uint8_t*)0x7fff001fee73 = t321;
    *(uint8_t*)0x7fff001fee72 = t322;
    *(uint8_t*)0x7fff001fee71 = t323;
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
    *(uint8_t*)0x7fff001fee97 = t324;
    *(uint8_t*)0x7fff001fee96 = t325;
    *(uint8_t*)0x7fff001fee95 = t326;
    *(uint8_t*)0x7fff001fee94 = t327;
    *(uint8_t*)0x7fff001fee93 = t328;
    *(uint8_t*)0x7fff001fee92 = t329;
    *(uint8_t*)0x7fff001fee91 = t330;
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
    *(uint8_t*)0x7fff001feecf = t331;
    *(uint8_t*)0x7fff001feece = t332;
    *(uint8_t*)0x7fff001feecd = t333;
    *(uint8_t*)0x7fff001feecc = t334;
    *(uint8_t*)0x7fff001feecb = t335;
    *(uint8_t*)0x7fff001feeca = t336;
    *(uint8_t*)0x7fff001feec9 = t337;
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
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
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
    *(uint8_t*)0x7fff001fef2f = t345;
    *(uint8_t*)0x7fff001fef2e = t346;
    *(uint8_t*)0x7fff001fef2d = t347;
    *(uint8_t*)0x7fff001fef2c = t348;
    *(uint8_t*)0x7fff001fef2b = t349;
    *(uint8_t*)0x7fff001fef2a = t350;
    *(uint8_t*)0x7fff001fef29 = t351;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t352;
    *(uint8_t*)0x7fff001fef3e = t353;
    *(uint8_t*)0x7fff001fef3d = t354;
    *(uint8_t*)0x7fff001fef3c = t355;
    *(uint8_t*)0x7fff001fef3b = t356;
    *(uint8_t*)0x7fff001fef3a = t357;
    *(uint8_t*)0x7fff001fef39 = t358;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t359;
    *(uint8_t*)0x7fff001fef46 = t360;
    *(uint8_t*)0x7fff001fef45 = t361;
    *(uint8_t*)0x7fff001fef44 = t362;
    *(uint8_t*)0x7fff001fef43 = t363;
    *(uint8_t*)0x7fff001fef42 = t364;
    *(uint8_t*)0x7fff001fef41 = t365;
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
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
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
    *(uint8_t*)0x7fff001fef97 = t373;
    *(uint8_t*)0x7fff001fef96 = t374;
    *(uint8_t*)0x7fff001fef95 = t375;
    *(uint8_t*)0x7fff001fef94 = t376;
    *(uint8_t*)0x7fff001fef93 = t377;
    *(uint8_t*)0x7fff001fef92 = t378;
    *(uint8_t*)0x7fff001fef91 = t379;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t380;
    *(uint8_t*)0x7fff001fef9e = t381;
    *(uint8_t*)0x7fff001fef9d = t382;
    *(uint8_t*)0x7fff001fef9c = t383;
    *(uint8_t*)0x7fff001fef9b = t384;
    *(uint8_t*)0x7fff001fef9a = t385;
    *(uint8_t*)0x7fff001fef99 = t386;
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
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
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

    // 0x14049b429: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a0144f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a01460: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a069b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t366;
    *(uint8_t*)0x7fff001fee36 = t367;
    *(uint8_t*)0x7fff001fee35 = t368;
    *(uint8_t*)0x7fff001fee34 = t369;
    *(uint8_t*)0x7fff001fee33 = t370;
    *(uint8_t*)0x7fff001fee32 = t371;
    *(uint8_t*)0x7fff001fee31 = t372;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a069d4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t394;
    *(uint8_t*)0x7fff001fed76 = t395;
    *(uint8_t*)0x7fff001fed75 = t396;
    *(uint8_t*)0x7fff001fed74 = t397;
    *(uint8_t*)0x7fff001fed73 = t398;
    *(uint8_t*)0x7fff001fed72 = t399;
    *(uint8_t*)0x7fff001fed71 = t400;
    *(uint64_t*)0x7fff001fed70 = v2796;

    // 0x140a069ff: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x15a92d49ff466d3c;

    // 0x140a06a09: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t401;
    *(uint8_t*)0x7fff001fedee = t402;
    *(uint8_t*)0x7fff001feded = t403;
    *(uint8_t*)0x7fff001fedec = t404;
    *(uint8_t*)0x7fff001fedeb = t405;
    *(uint8_t*)0x7fff001fedea = t406;
    *(uint8_t*)0x7fff001fede9 = t407;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x140a06a40: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2912;

    // 0x140a06a50: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xceaac2e1310a5e4c;

    // 0x140a06aae: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x140a06ac2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2859;

    // 0x140a06ae6: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3117;

    // 0x140a06b23: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3186;

    // 0x140a06b2a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3023;

    // 0x140a06b48: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3238;

    // 0x140a06b50: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3253;

    // 0x140a06b64: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe9561c1ddcac9123;

    // 0x140a06b6a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3289;

    // 0x140a06b7d: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe9561c1ddcac9124;

    // 0x140a06b83: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3319;

    // 0x140a06be2: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x65;
    *(uint8_t*)0x7fff001fede6 = 0x5d;
    *(uint8_t*)0x7fff001fede5 = 0x62;
    *(uint8_t*)0x7fff001fede4 = 0xea;
    *(uint8_t*)0x7fff001fede3 = 0xc3;
    *(uint8_t*)0x7fff001fede2 = 0x12;
    *(uint8_t*)0x7fff001fede1 = 0x7e;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x140a06c7c: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3605;

    // 0x140a06c84: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3620;

    // 0x140a06ca2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t408;
    *(uint8_t*)0x7fff001feda6 = t409;
    *(uint8_t*)0x7fff001feda5 = t410;
    *(uint8_t*)0x7fff001feda4 = t411;
    *(uint8_t*)0x7fff001feda3 = t412;
    *(uint8_t*)0x7fff001feda2 = t413;
    *(uint8_t*)0x7fff001feda1 = t414;
    *(uint64_t*)0x7fff001feda0 = v3654;

    // 0x140a06ca9: imul esi, eax
    *(bytes<0>*)<sym> = t415;

    // 0x140a06cbb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a06cc4: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x140a06d03: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a06d09: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a06d48: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a06d4b: lea ecx, [r13 + rsi + 0x10]
    *(bytes<0>*)<sym> = t416;

    // 0x140a06d58: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x140a06d6d: movzx ecx, cl
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x140a06d70: sub r8d, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x140a06d75: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = t420;
    *(uint8_t*)0x7fff001fed96 = t421;
    *(uint8_t*)0x7fff001fed95 = t422;
    *(uint8_t*)0x7fff001fed94 = v3888;
    *(uint32_t*)0x7fff001fed94 = v3889;

    // 0x140a06d7b: add r8d, 0xffffeef8
    *(bytes<0>*)<sym> = t423;

    // 0x140a06e0e: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xbb;
    *(uint8_t*)0x7fff001fed0e = 0x42;
    *(uint8_t*)0x7fff001fed0d = 0x1a;
    *(uint8_t*)0x7fff001fed0c = 0xb6;
    *(uint8_t*)0x7fff001fed0b = 0xfc;
    *(uint8_t*)0x7fff001fed0a = 0x71;
    *(uint8_t*)0x7fff001fed09 = 0x22;
    *(uint64_t*)0x7fff001fed08 = v4058;

    // 0x140a06e15: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3543;

    // 0x140a06e40: add r8d, esi
    *(bytes<0>*)<sym> = t424;

    // 0x140a06eaf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a06eb9: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a06ebc: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v3163;

    // 0x140a06ec6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x30;
    *(uint8_t*)0x7fff001fed6e = 0x6;
    *(uint8_t*)0x7fff001fed6d = 0x21;
    *(uint8_t*)0x7fff001fed6c = 0x91;
    *(uint8_t*)0x7fff001fed6b = 0x78;
    *(uint8_t*)0x7fff001fed6a = 0x23;
    *(uint8_t*)0x7fff001fed69 = 0xca;
    *(uint64_t*)0x7fff001fed68 = v4297;

    // 0x140a06ed1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t425;
    *(uint8_t*)0x7fff001fedbe = t426;
    *(uint8_t*)0x7fff001fedbd = t427;
    *(uint8_t*)0x7fff001fedbc = t428;
    *(uint8_t*)0x7fff001fedbb = t429;
    *(uint8_t*)0x7fff001fedba = t430;
    *(uint8_t*)0x7fff001fedb9 = t431;
    *(uint64_t*)0x7fff001fedb8 = v4310;

    // 0x140a06ed9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t432;
    *(uint8_t*)0x7fff001fee0e = t433;
    *(uint8_t*)0x7fff001fee0d = t434;
    *(uint8_t*)0x7fff001fee0c = t435;
    *(uint8_t*)0x7fff001fee0b = t436;
    *(uint8_t*)0x7fff001fee0a = t437;
    *(uint8_t*)0x7fff001fee09 = t438;
    *(uint64_t*)0x7fff001fee08 = v4323;

    // 0x140a06ee4: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t439;
    *(uint8_t*)0x7fff001fedf6 = t440;
    *(uint8_t*)0x7fff001fedf5 = t441;
    *(uint8_t*)0x7fff001fedf4 = t442;
    *(uint8_t*)0x7fff001fedf3 = t443;
    *(uint8_t*)0x7fff001fedf2 = t444;
    *(uint8_t*)0x7fff001fedf1 = t445;
    *(uint64_t*)0x7fff001fedf0 = v4336;

    // 0x140a06eef: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t446;
    *(uint8_t*)0x7fff001fecc6 = t447;
    *(uint8_t*)0x7fff001fecc5 = t448;
    *(uint8_t*)0x7fff001fecc4 = t449;
    *(uint8_t*)0x7fff001fecc3 = t450;
    *(uint8_t*)0x7fff001fecc2 = t451;
    *(uint8_t*)0x7fff001fecc1 = t452;
    *(uint64_t*)0x7fff001fecc0 = v4349;

    // 0x140a06efd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t453;
    *(uint8_t*)0x7fff001fed16 = t454;
    *(uint8_t*)0x7fff001fed15 = t455;
    *(uint8_t*)0x7fff001fed14 = t456;
    *(uint8_t*)0x7fff001fed13 = t457;
    *(uint8_t*)0x7fff001fed12 = t458;
    *(uint8_t*)0x7fff001fed11 = t459;
    *(uint64_t*)0x7fff001fed10 = v4362;

    // 0x140a06f0b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t460;
    *(uint8_t*)0x7fff001fedae = t461;
    *(uint8_t*)0x7fff001fedad = t462;
    *(uint8_t*)0x7fff001fedac = t463;
    *(uint8_t*)0x7fff001fedab = t464;
    *(uint8_t*)0x7fff001fedaa = t465;
    *(uint8_t*)0x7fff001feda9 = t466;
    *(uint64_t*)0x7fff001feda8 = v4375;

    // 0x140a06f19: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t467;
    *(uint8_t*)0x7fff001feca6 = t468;
    *(uint8_t*)0x7fff001feca5 = t469;
    *(uint8_t*)0x7fff001feca4 = t470;
    *(uint8_t*)0x7fff001feca3 = t471;
    *(uint8_t*)0x7fff001feca2 = t472;
    *(uint8_t*)0x7fff001feca1 = t473;
    *(uint64_t*)0x7fff001feca0 = v4388;

    // 0x140a06f2f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4405;

    // 0x140a06f48: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4422;

    // 0x140a06f5f: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4439;

    // 0x140a06f78: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4456;

    // 0x140a06f86: mov qword ptr [rdx + r10], rax
    *(uint64_t*)0x7fff001fed50 = v4456;

    // 0x140a06f9a: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xe5;
    *(uint8_t*)0x7fff001fecbe = 0xed;
    *(uint8_t*)0x7fff001fecbd = 0x4c;
    *(uint8_t*)0x7fff001fecbc = 0xf;
    *(uint8_t*)0x7fff001fecbb = 0x95;
    *(uint8_t*)0x7fff001fecba = 0x73;
    *(uint8_t*)0x7fff001fecb9 = 0x40;
    *(uint64_t*)0x7fff001fecb8 = v4515;

    // 0x140a06ff7: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4052;

    // 0x140a06ffe: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xe5;
    *(uint8_t*)0x7fff001fed26 = 0xed;
    *(uint8_t*)0x7fff001fed25 = 0x4c;
    *(uint8_t*)0x7fff001fed24 = 0xf;
    *(uint8_t*)0x7fff001fed23 = 0x95;
    *(uint8_t*)0x7fff001fed22 = 0x73;
    *(uint8_t*)0x7fff001fed21 = 0x40;
    *(uint64_t*)0x7fff001fed20 = v4635;

    // 0x140a07034: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t474;
    *(uint8_t*)0x7fff001fecb6 = t475;
    *(uint8_t*)0x7fff001fecb5 = t476;
    *(uint8_t*)0x7fff001fecb4 = t477;
    *(uint8_t*)0x7fff001fecb3 = t478;
    *(uint8_t*)0x7fff001fecb2 = t479;
    *(uint8_t*)0x7fff001fecb1 = t480;
    *(uint64_t*)0x7fff001fecb0 = v4675;

    // 0x140a07063: adc edx, 0
    *(bytes<0>*)<sym> = t481;

    // 0x140a07074: shl edx, 0x1e
    *(bytes<0>*)<sym> = t482;

    // 0x140a07077: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t483;
    *(uint8_t*)0x7fff001fecde = t484;
    *(uint8_t*)0x7fff001fecdd = t485;
    *(uint8_t*)0x7fff001fecdc = t486;
    *(uint8_t*)0x7fff001fecdb = t487;
    *(uint8_t*)0x7fff001fecda = t488;
    *(uint8_t*)0x7fff001fecd9 = t489;
    *(uint64_t*)0x7fff001fecd8 = v4664;

    // 0x140a0708e: or eax, edx
    *(bytes<0>*)<sym> = t490;

    // 0x140a07097: add eax, edx
    *(bytes<0>*)<sym> = t491;

    // 0x140a0709c: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t492;
    *(uint8_t*)0x7fff001fedb6 = t493;
    *(uint8_t*)0x7fff001fedb5 = t494;
    *(uint8_t*)0x7fff001fedb4 = t495;
    *(uint8_t*)0x7fff001fedb3 = t496;
    *(uint8_t*)0x7fff001fedb2 = t497;
    *(uint8_t*)0x7fff001fedb1 = t498;
    *(uint64_t*)0x7fff001fedb0 = v4804;

    // 0x140a070a2: cmp r10, r9
    *(bytes<0>*)<sym> = t499;

    // 0x140a070ab: cmp rsi, 0x10
    *(bytes<0>*)<sym> = t500;

    // 0x140a070af: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t501;

    // 0x140a070b2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t502;
    *(uint8_t*)0x7fff001fedee = t503;
    *(uint8_t*)0x7fff001feded = t504;
    *(uint8_t*)0x7fff001fedec = t505;
    *(uint8_t*)0x7fff001fedeb = t506;
    *(uint8_t*)0x7fff001fedea = t507;
    *(uint8_t*)0x7fff001fede9 = t508;
    *(uint64_t*)0x7fff001fede8 = v4855;

    // 0x140a070b6: adc eax, edx
    *(bytes<0>*)<sym> = t509;

    // 0x140a070fe: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t510;
    *(uint8_t*)0x7fff001fecee = t511;
    *(uint8_t*)0x7fff001feced = t512;
    *(uint8_t*)0x7fff001fecec = t513;
    *(uint8_t*)0x7fff001feceb = t514;
    *(uint8_t*)0x7fff001fecea = t515;
    *(uint8_t*)0x7fff001fece9 = t516;
    *(uint64_t*)0x7fff001fece8 = v4891;

    // 0x140a0710b: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4738;

    // 0x140a0711a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a0711d: adc r15d, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x140a07192: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t518;
    *(uint8_t*)0x7fff001fecd6 = t519;
    *(uint8_t*)0x7fff001fecd5 = t520;
    *(uint8_t*)0x7fff001fecd4 = t521;
    *(uint8_t*)0x7fff001fecd3 = t522;
    *(uint8_t*)0x7fff001fecd2 = t523;
    *(uint8_t*)0x7fff001fecd1 = t524;
    *(uint64_t*)0x7fff001fecd0 = v5130;

    // 0x140a071d5: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t525;
    *(uint8_t*)0x7fff001fecce = t526;
    *(uint8_t*)0x7fff001feccd = t527;
    *(uint8_t*)0x7fff001feccc = t528;
    *(uint8_t*)0x7fff001feccb = t529;
    *(uint8_t*)0x7fff001fecca = t530;
    *(uint8_t*)0x7fff001fecc9 = t531;
    *(uint64_t*)0x7fff001fecc8 = v5210;

    // 0x140a07214: mov qword ptr [rbx + rcx], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4961;

    // 0x140a0721c: mov word ptr [rbx + rcx], r8w
    *(uint8_t*)0x7fff001fed51 = t532;
    *(uint16_t*)0x7fff001fed50 = t533;

    // 0x140a0723b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t534;
    *(uint8_t*)0x7fff001fece6 = t535;
    *(uint8_t*)0x7fff001fece5 = t536;
    *(uint8_t*)0x7fff001fece4 = t537;
    *(uint8_t*)0x7fff001fece3 = t538;
    *(uint8_t*)0x7fff001fece2 = t539;
    *(uint8_t*)0x7fff001fece1 = t540;
    *(uint64_t*)0x7fff001fece0 = v5328;

    // 0x140a0724a: and ecx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x140a0724c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t542;
    *(uint8_t*)0x7fff001fee16 = t543;
    *(uint8_t*)0x7fff001fee15 = t544;
    *(uint8_t*)0x7fff001fee14 = t545;
    *(uint8_t*)0x7fff001fee13 = t546;
    *(uint8_t*)0x7fff001fee12 = t547;
    *(uint8_t*)0x7fff001fee11 = t548;
    *(uint64_t*)0x7fff001fee10 = v5351;

    // 0x140a07254: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t549;
    *(uint8_t*)0x7fff001fecf6 = t550;
    *(uint8_t*)0x7fff001fecf5 = t551;
    *(uint8_t*)0x7fff001fecf4 = t552;
    *(uint8_t*)0x7fff001fecf3 = t553;
    *(uint8_t*)0x7fff001fecf2 = t554;
    *(uint8_t*)0x7fff001fecf1 = t555;
    *(uint64_t*)0x7fff001fecf0 = v5369;

    // 0x140a07272: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t556;
    *(uint8_t*)0x7fff001fecfe = t557;
    *(uint8_t*)0x7fff001fecfd = t558;
    *(uint8_t*)0x7fff001fecfc = t559;
    *(uint8_t*)0x7fff001fecfb = t560;
    *(uint8_t*)0x7fff001fecfa = t561;
    *(uint8_t*)0x7fff001fecf9 = t562;
    *(uint64_t*)0x7fff001fecf8 = v5411;

    // 0x140a0734c: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t563;
    *(uint8_t*)0x7fff001fed06 = t564;
    *(uint8_t*)0x7fff001fed05 = t565;
    *(uint8_t*)0x7fff001fed04 = t566;
    *(uint8_t*)0x7fff001fed03 = t567;
    *(uint8_t*)0x7fff001fed02 = t568;
    *(uint8_t*)0x7fff001fed01 = t569;
    *(uint64_t*)0x7fff001fed00 = v5662;

    // 0x140a0739f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x140a073aa: and ecx, esi
    *(bytes<0>*)<sym> = t571;

    // 0x140a073af: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t572;
    *(uint8_t*)0x7fff001fedfe = t573;
    *(uint8_t*)0x7fff001fedfd = t574;
    *(uint8_t*)0x7fff001fedfc = t575;
    *(uint8_t*)0x7fff001fedfb = t576;
    *(uint8_t*)0x7fff001fedfa = t577;
    *(uint8_t*)0x7fff001fedf9 = t578;
    *(uint64_t*)0x7fff001fedf8 = v5777;

    // 0x140a07472: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5996;

    // 0x140a074d1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8f0ddda47eea46b7;

    // 0x140a07509: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6169;

    // 0x140a075db: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6431;

    // 0x140a07621: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t579;
    *(uint8_t*)0x7fff001fed3e = t580;
    *(uint8_t*)0x7fff001fed3d = t581;
    *(uint8_t*)0x7fff001fed3c = t582;
    *(uint8_t*)0x7fff001fed3b = t583;
    *(uint8_t*)0x7fff001fed3a = t584;
    *(uint8_t*)0x7fff001fed39 = t585;
    *(uint64_t*)0x7fff001fed38 = v6511;

    // 0x140a0763c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6555;

    // 0x140a07646: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6577;

    // 0x140a07679: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t586;
    *(uint8_t*)0x7fff001fed2e = t587;
    *(uint8_t*)0x7fff001fed2d = t588;
    *(uint8_t*)0x7fff001fed2c = t589;
    *(uint8_t*)0x7fff001fed2b = t590;
    *(uint8_t*)0x7fff001fed2a = t591;
    *(uint8_t*)0x7fff001fed29 = t592;
    *(uint64_t*)0x7fff001fed28 = v6644;

    // 0x140a0777d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6946;

    // 0x140a077c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4919a81524c474a6;

    // 0x140a07839: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7053;

    // 0x140a07850: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t593;
    *(uint8_t*)0x7fff001fedd6 = t594;
    *(uint8_t*)0x7fff001fedd5 = t595;
    *(uint8_t*)0x7fff001fedd4 = t596;
    *(uint8_t*)0x7fff001fedd3 = t597;
    *(uint8_t*)0x7fff001fedd2 = t598;
    *(uint8_t*)0x7fff001fedd1 = t599;
    *(uint64_t*)0x7fff001fedd0 = v7219;

    // 0x140a078f2: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t600;
    *(uint8_t*)0x7fff001fee0e = t601;
    *(uint8_t*)0x7fff001fee0d = t602;
    *(uint8_t*)0x7fff001fee0c = t603;
    *(uint8_t*)0x7fff001fee0b = t604;
    *(uint8_t*)0x7fff001fee0a = t605;
    *(uint8_t*)0x7fff001fee09 = t606;
    *(uint64_t*)0x7fff001fee08 = v7407;

    // 0x140a07945: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7551;

    // 0x140a0794c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t607;
    *(uint8_t*)0x7fff001feda6 = t608;
    *(uint8_t*)0x7fff001feda5 = t609;
    *(uint8_t*)0x7fff001feda4 = t610;
    *(uint8_t*)0x7fff001feda3 = t611;
    *(uint8_t*)0x7fff001feda2 = t612;
    *(uint8_t*)0x7fff001feda1 = t613;
    *(uint64_t*)0x7fff001feda0 = v7575;

    // 0x140a07984: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t614;
    *(uint8_t*)0x7fff001fedbe = t615;
    *(uint8_t*)0x7fff001fedbd = t616;
    *(uint8_t*)0x7fff001fedbc = t617;
    *(uint8_t*)0x7fff001fedbb = t618;
    *(uint8_t*)0x7fff001fedba = t619;
    *(uint8_t*)0x7fff001fedb9 = t620;
    *(uint64_t*)0x7fff001fedb8 = v7676;

    // 0x140a079a0: and eax, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x140a079fc: cmp rdx, rdi
    *(bytes<0>*)<sym> = v7765;

    // 0x140a07a0a: and edi, eax
    *(bytes<0>*)<sym> = t622;

    // 0x140a07a0c: cmp rbx, rdx
    *(bytes<0>*)<sym> = t623;

    // 0x140a07a0f: adc r10d, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x140a07a2a: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v7858;

    // 0x140a07a34: cmp rbx, rax
    *(bytes<0>*)<sym> = t625;

    // 0x140a07a37: sbb r10d, edi
    *(bytes<0>*)<sym> = t626;

    // 0x140a07a4b: shr ecx, 3
    *(bytes<0>*)<sym> = t627;

    // 0x140a07a4e: mov eax, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x140a07a54: imul eax, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x140a07a63: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t630;
    *(uint8_t*)0x7fff001fedee = t631;
    *(uint8_t*)0x7fff001feded = t632;
    *(uint8_t*)0x7fff001fedec = t633;
    *(uint8_t*)0x7fff001fedeb = t634;
    *(uint8_t*)0x7fff001fedea = t635;
    *(uint8_t*)0x7fff001fede9 = t636;
    *(uint64_t*)0x7fff001fede8 = v7951;

    // 0x140a07a78: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t637;
    *(uint8_t*)0x7fff001fedb6 = t638;
    *(uint8_t*)0x7fff001fedb5 = t639;
    *(uint8_t*)0x7fff001fedb4 = t640;
    *(uint8_t*)0x7fff001fedb3 = t641;
    *(uint8_t*)0x7fff001fedb2 = t642;
    *(uint8_t*)0x7fff001fedb1 = t643;
    *(uint64_t*)0x7fff001fedb0 = v7976;

    // 0x140a07a80: imul edx, r13d
    *(bytes<0>*)<sym> = t644;

    // 0x140a07a84: add edx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x140a07acd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t646;
    *(uint8_t*)0x7fff001fedf6 = t647;
    *(uint8_t*)0x7fff001fedf5 = t648;
    *(uint8_t*)0x7fff001fedf4 = t649;
    *(uint8_t*)0x7fff001fedf3 = t650;
    *(uint8_t*)0x7fff001fedf2 = t651;
    *(uint8_t*)0x7fff001fedf1 = t652;
    *(uint64_t*)0x7fff001fedf0 = v8118;

    // 0x140a07bde: sub edx, eax
    *(bytes<0>*)<sym> = t653;

    // 0x140a07be0: add edx, 0x8a554394
    *(bytes<0>*)<sym> = t654;

    // 0x140a07bea: add edx, eax
    *(bytes<0>*)<sym> = t655;

    // 0x140a07c50: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v6511;

    // 0x140a07c62: and r14d, edx
    *(bytes<0>*)<sym> = t656;

    // 0x140a07cf4: or r14d, esi
    *(bytes<0>*)<sym> = t657;

    // 0x140a07d25: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v8841;

    // 0x140a07d2f: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t665;
    *(uint8_t*)0x7fff001fee4e = t666;
    *(uint8_t*)0x7fff001fee4d = t667;
    *(uint8_t*)0x7fff001fee4c = t668;
    *(uint8_t*)0x7fff001fee4b = t669;
    *(uint8_t*)0x7fff001fee4a = t670;
    *(uint8_t*)0x7fff001fee49 = t671;
    *(uint64_t*)0x7fff001fee48 = v8854;

    // 0x140a07d37: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t672;
    *(uint8_t*)0x7fff001fee76 = t673;
    *(uint8_t*)0x7fff001fee75 = t674;
    *(uint8_t*)0x7fff001fee74 = t675;
    *(uint8_t*)0x7fff001fee73 = t676;
    *(uint8_t*)0x7fff001fee72 = t677;
    *(uint8_t*)0x7fff001fee71 = t678;
    *(uint64_t*)0x7fff001fee70 = v8867;

    // 0x140a07d3f: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t679;
    *(uint8_t*)0x7fff001feece = t680;
    *(uint8_t*)0x7fff001feecd = t681;
    *(uint8_t*)0x7fff001feecc = t682;
    *(uint8_t*)0x7fff001feecb = t683;
    *(uint8_t*)0x7fff001feeca = t684;
    *(uint8_t*)0x7fff001feec9 = t685;
    *(uint64_t*)0x7fff001feec8 = v8880;

    // 0x140a07d46: mov qword ptr [rbx + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t686;
    *(uint8_t*)0x7fff001fef2e = t687;
    *(uint8_t*)0x7fff001fef2d = t688;
    *(uint8_t*)0x7fff001fef2c = t689;
    *(uint8_t*)0x7fff001fef2b = t690;
    *(uint8_t*)0x7fff001fef2a = t691;
    *(uint8_t*)0x7fff001fef29 = t692;
    *(uint64_t*)0x7fff001fef28 = v8276;

    // 0x140a07d4d: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t693;
    *(uint8_t*)0x7fff001fef36 = t694;
    *(uint8_t*)0x7fff001fef35 = t695;
    *(uint8_t*)0x7fff001fef34 = t696;
    *(uint8_t*)0x7fff001fef33 = t697;
    *(uint8_t*)0x7fff001fef32 = t698;
    *(uint8_t*)0x7fff001fef31 = t699;
    *(uint64_t*)0x7fff001fef30 = v8613;

    // 0x140a07d54: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t700;
    *(uint8_t*)0x7fff001fef66 = t701;
    *(uint8_t*)0x7fff001fef65 = t702;
    *(uint8_t*)0x7fff001fef64 = t703;
    *(uint8_t*)0x7fff001fef63 = t704;
    *(uint8_t*)0x7fff001fef62 = t705;
    *(uint8_t*)0x7fff001fef61 = t706;
    *(uint64_t*)0x7fff001fef60 = v8683;

    // 0x140a07d5b: mov qword ptr [rbx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t707;
    *(uint8_t*)0x7fff001fef96 = t708;
    *(uint8_t*)0x7fff001fef95 = t709;
    *(uint8_t*)0x7fff001fef94 = t710;
    *(uint8_t*)0x7fff001fef93 = t711;
    *(uint8_t*)0x7fff001fef92 = t712;
    *(uint8_t*)0x7fff001fef91 = t713;
    *(uint64_t*)0x7fff001fef90 = v8795;

    // 0x140a07d6a: movzx ecx, dl
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x140a07d6d: and ecx, r14d
    *(bytes<0>*)<sym> = t716;

    // 0x140a07d90: mov qword ptr [rbx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t717;
    *(uint8_t*)0x7fff001fef9e = t718;
    *(uint8_t*)0x7fff001fef9d = t719;
    *(uint8_t*)0x7fff001fef9c = t720;
    *(uint8_t*)0x7fff001fef9b = t721;
    *(uint8_t*)0x7fff001fef9a = t722;
    *(uint8_t*)0x7fff001fef99 = t723;
    *(uint64_t*)0x7fff001fef98 = v8977;

    // 0x140a07dfe: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t724;
    *(uint8_t*)0x7fff001fefb6 = t725;
    *(uint8_t*)0x7fff001fefb5 = t726;
    *(uint8_t*)0x7fff001fefb4 = t727;
    *(uint8_t*)0x7fff001fefb3 = t728;
    *(uint8_t*)0x7fff001fefb2 = t729;
    *(uint8_t*)0x7fff001fefb1 = t730;
    *(uint64_t*)0x7fff001fefb0 = v9127;

    // 0x140a07e52: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t731;
    *(uint8_t*)0x7fff001fefde = t732;
    *(uint8_t*)0x7fff001fefdd = t733;
    *(uint8_t*)0x7fff001fefdc = t734;
    *(uint8_t*)0x7fff001fefdb = t735;
    *(uint8_t*)0x7fff001fefda = t736;
    *(uint8_t*)0x7fff001fefd9 = t737;
    *(uint64_t*)0x7fff001fefd8 = v9212;

    // 0x140455216: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x14045521b;

    // 0x140455223: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x140455227;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t738;
    *(uint8_t*)0xe5ed4c0f957340ae = t738;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t739;
    *(uint8_t*)0xe5ed4c0f957340ae = t739;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t740;
    *(uint8_t*)0xe5ed4c0f957340ae = t740;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t741;
    *(uint8_t*)0xe5ed4c0f957340ae = t741;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t742;
    *(uint8_t*)0xe5ed4c0f957340ae = t742;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t743;
    *(uint8_t*)0xe5ed4c0f957340ae = t743;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t744;
    *(uint8_t*)0xe5ed4c0f957340ae = t744;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t745;
    *(uint8_t*)0xe5ed4c0f957340ae = t745;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t746;
    *(uint8_t*)0xe5ed4c0f957340ae = t746;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t747;
    *(uint8_t*)0xe5ed4c0f957340ae = t747;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t748;
    *(uint8_t*)0xe5ed4c0f957340ae = t748;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t749;
    *(uint8_t*)0xe5ed4c0f957340ae = t749;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t750;
    *(uint8_t*)0xe5ed4c0f957340ae = t750;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t751;
    *(uint8_t*)0xe5ed4c0f957340ae = t751;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t752;
    *(uint8_t*)0xe5ed4c0f957340ae = t752;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t753;
    *(uint8_t*)0xe5ed4c0f957340ae = t753;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t754;
    *(uint8_t*)0xe5ed4c0f957340ae = t754;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t755;
    *(uint8_t*)0xe5ed4c0f957340ae = t755;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t756;
    *(uint8_t*)0xe5ed4c0f957340ae = t756;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t757;
    *(uint8_t*)0xe5ed4c0f957340ae = t757;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t758;
    *(uint8_t*)0xe5ed4c0f957340ae = t758;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t759;
    *(uint8_t*)0xe5ed4c0f957340ae = t759;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t760;
    *(uint8_t*)0xe5ed4c0f957340ae = t760;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t761;
    *(uint8_t*)0xe5ed4c0f957340ae = t761;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t762;
    *(uint8_t*)0xe5ed4c0f957340ae = t762;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t763;
    *(uint8_t*)0xe5ed4c0f957340ae = t763;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t764;
    *(uint8_t*)0xe5ed4c0f957340ae = t764;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t765;
    *(uint8_t*)0xe5ed4c0f957340ae = t765;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t766;
    *(uint8_t*)0xe5ed4c0f957340ae = t766;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t767;
    *(uint8_t*)0xe5ed4c0f957340ae = t767;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t768;
    *(uint8_t*)0xe5ed4c0f957340ae = t768;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t769;
    *(uint8_t*)0xe5ed4c0f957340ae = t769;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t770;
    *(uint8_t*)0xe5ed4c0f957340ae = t770;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t771;
    *(uint8_t*)0xe5ed4c0f957340ae = t771;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t772;
    *(uint8_t*)0xe5ed4c0f957340ae = t772;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t773;
    *(uint8_t*)0xe5ed4c0f957340ae = t773;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t774;
    *(uint8_t*)0xe5ed4c0f957340ae = t774;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t775;
    *(uint8_t*)0xe5ed4c0f957340ae = t775;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t776;
    *(uint8_t*)0xe5ed4c0f957340ae = t776;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t777;
    *(uint8_t*)0xe5ed4c0f957340ae = t777;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t778;
    *(uint8_t*)0xe5ed4c0f957340ae = t778;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t779;
    *(uint8_t*)0xe5ed4c0f957340ae = t779;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t780;
    *(uint8_t*)0xe5ed4c0f957340ae = t780;
```
