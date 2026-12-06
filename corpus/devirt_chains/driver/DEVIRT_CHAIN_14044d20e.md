# Devirtualized pseudocode — chain driver_14044d20e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044d20e` |
| seed | `0xa4a995c33ca15383` |
| insns_emulated | `4000` |
| expected_insns | `1305` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a5a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1268 |
| raw mem_writes | 6573 |
| stmts after lifting | 2733 |
| constant-only writes before fold | 1294 |
| constant-only writes after fold  | 1294 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a5c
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
  t132 = (v6200 - v6207)
  t133 = (v6227 ^ v6223)
  t134 = (v6229 * v6223)
  t135 = (v6240 >> 0x3c)
  t136 = (v6249 >> 0x20)
  t137 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
  t138 = (v6265 + v6215)
  t139 = (v6258 ^ v6236)
  t140 = (v6275 * v6223)
  t141 = (v6288 ^ v6286)
  t142 = (v6290 * v6286)
  t143 = (v6301 >> 0x3c)
  t144 = (v6310 >> 0x20)
  t145 = (v6312 >> (zext<64>(extract<7:0>(v6303)) & 0x3f))
  t146 = (v6319 ^ v6297)
  t147 = (v6326 * v6286)
  t148 = (v6333 ^ v6282)
  t149 = (v6344 ^ v6337)
  t150 = (v6355 ^ v6353)
  t151 = (v6357 * v6353)
  t152 = (v6368 >> 0x3c)
  t153 = (v6377 >> 0x20)
  t154 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
  t155 = (v6386 ^ v6364)
  t156 = (v6393 * v6353)
  t157 = (v6400 ^ v6282)
  t158 = (v6415 ^ v6408)
  t159 = concat(0x0, ((v6429 == 1) ? 0x1 : 0x0))
  t160 = (v6446 ^ v6444)
  t161 = (v6448 * v6444)
  t162 = (v6459 >> 0x3c)
  t163 = (v6468 >> 0x20)
  t164 = (v6470 >> (zext<64>(extract<7:0>(v6461)) & 0x3f))
  t165 = (v6477 ^ v6455)
  t166 = (v6484 * v6444)
  t167 = (v6491 ^ v6282)
  t168 = (v6502 ^ v6495)
  t169 = (v6504 | v6346)
  t170 = (v6424 | v6511)
  t171 = concat(0x0, ((v6541 == 0) ? 0x1 : 0x0))
  t172 = (v5012 ^ v6595)
  t173 = (v6597 * v6595)
  t174 = (v6608 >> 0x3c)
  t175 = (v6617 >> 0x20)
  t176 = (v6619 >> (zext<64>(extract<7:0>(v6610)) & 0x3f))
  t177 = (v6626 ^ v6604)
  t178 = (v6633 * v6595)
  t179 = (v6640 ^ v5106)
  t180 = -(v6664)
  t181 = (v6674 - v6545)
  t182 = (v6698 + v6690)
  t183 = (v6700 + v6651)
  t184 = (v6778 + v6728)
  t185 = (v7111 - v6545)
  t186 = (v7150 + v7142)
  t187 = (v6545 + v4297)
  t188 = (v7184 + v7209)
  t189 = (v7278 * v7268)
  t190 = (v7292 - v7284)
  t191 = (v7268 - v7308)
  t192 = (v7352 - v7284)
  t193 = (v7378 * v7380)
  t194 = (v7386 * v7380)
  t195 = (v7392 * v7407)
  t196 = -(v7284)
  t197 = (v7382 - v7429)
  t198 = (v7388 - v7429)
  t199 = (v7624 - v7429)
  t200 = zext<?>(v7703)
  t201 = (v7704 + v7704)
  t202 = (v7719 + 0x466af1c3)
  t203 = (v7721 - v7711)
  t204 = (v7745 & v7741)
  t205 = (v7731 & v7754)
  t206 = (v7701 >> 0x21)
  t207 = (v7793 >> 0x20)
  t208 = zext<?>(v7829)
  t209 = zext<?>(v7845)
  t210 = (v7871 & v7754)
  t211 = zext<?>(v7888)
  t212 = (v7889 << 0x21)
  t213 = (v7899 | v7873)
  t214 = (v7906 & v7741)
  t215 = (v7913 * v7747)
  t216 = zext<?>(v7924)
  t217 = zext<?>(v7932)
  t218 = zext<?>(v7937)
  t219 = (v7942 << 0x22)
  t220 = (v7944 + v4804)
  t221 = (v7970 * v7951)
  t222 = (v7972 + v7743)
  t223 = (v7935 >> 0x24)
  t224 = zext<?>(v8002)
  t225 = zext<?>(v8007)
  t226 = (v8008 << 0x24)
  t227 = (v8016 + v7920)
  t228 = (v8031 - v8023)
  t229 = (v8041 * v8043)
  t230 = (v8049 - v8023)
  t231 = (v8023 + v8045)
  t232 = (v8051 - v8045)
  t233 = (v8033 - v8045)
  t234 = (v8208 * v8200)
  t235 = (v8238 - v8215)
  t236 = (v8262 + v8254)
  t237 = (v8317 * v5777)
  t238 = (v8286 + v8319)
  t239 = (v8325 - v8323)
  t240 = (v8327 + v8315)
  t241 = (v8389 - v8319)
  t242 = (v8365 - v8319)
  t243 = (v8381 - v8319)
  t244 = zext<?>(v8452)
  t245 = zext<?>(v8461)
  t246 = zext<?>(v8474)
  t247 = (v8349 - v8323)
  t248 = (v8483 + v8475)
  t249 = (v8597 + v8589)
  t250 = (v8621 * v7951)
  t251 = concat(0x0, ((v8640 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v8646)
  t253 = (v8654 | v8656)
  t254 = (v8672 * v7976)
  t255 = (v8679 + v8623)
  t256 = (v8702 - v8700)
  t257 = (v8704 - v8693)
  t258 = (v8720 + v8712)
  t259 = (v8766 * v8722)
  t260 = (v8787 + v8773)
  t261 = (v8803 | v5130)
  t262 = zext<?>(v8814)
  t263 = (v8805 | v5210)
  t264 = (v8831 + v8829)
  t265 = concat(extract<63:8>(v8833), v5303)
  t266 = concat(extract<63:8>(v8880), ((v8827 == 0) ? 0x1 : 0x0))
  t267 = concat(0x0, (0x1 | ((v8827 == 0) ? 0x1 : 0x0)))
  t268 = zext<?>(v8949)
  t269 = zext<?>(v8952)
  t270 = (v8960 * v2796)
  t271 = (v8962 * v8966)
  t272 = (v8973 + v4675)
  t273 = concat(extract<63:8>(v8998), v5303)
  t274 = (v9002 * v9000)
  t275 = (v9020 * v9012)
  t276 = (v9004 - v9026)
  t277 = (v9012 - v9046)
  t278 = (v8996 & 0xffffffffffffff00)
  t279 = (v9062 - v9026)
  t280 = (v9146 - v9148)
  t281 = (v9170 - v9162)
  t282 = (v9180 + v9172)
  t283 = (v9162 + v4297)
  t284 = (v9198 + v9190)
  t285 = (v9233 * v8748)
  t286 = (v9245 * v8748)
  t287 = (v9251 + v9247)
  t288 = (v9273 + v9265)
  t289 = (v9295 + v9287)
  t290 = (v9317 + v9309)
  t291 = (v9339 + v9331)
  t292 = (v9361 + v9353)
  t293 = (v9375 + v2792)
  t294 = (v9433 + v9425)
  t295 = (v9435 + v7219)
  t296 = (v9619 * v9617)
  t297 = (v9625 >> 0x20)
  t298 = (v9634 >> 0x3c)
  t299 = (v9627 >> (zext<64>(extract<7:0>(v9636)) & 0x3f))
  t300 = (v9643 ^ v9621)
  t301 = (v9652 * v9617)
  t302 = (v9659 ^ v9613)
  t303 = (v9615 << 0x30)
  t304 = (v9670 | v9509)
  t305 = (v9684 * v9663)
  t306 = -(v9686)
  t307 = (v9702 * v9663)
  t308 = (v9708 ^ v9613)
  t309 = (v9710 ^ v9704)
  t310 = (v9724 * v9663)
  t311 = (v9730 - v9726)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = extract<63:56>(v2403)
  t376 = extract<55:48>(v2403)
  t377 = extract<47:40>(v2403)
  t378 = extract<39:32>(v2403)
  t379 = extract<31:24>(v2403)
  t380 = extract<23:16>(v2403)
  t381 = extract<15:8>(v2403)
  t382 = extract<63:56>(v2059)
  t383 = extract<55:48>(v2059)
  t384 = extract<47:40>(v2059)
  t385 = extract<39:32>(v2059)
  t386 = extract<31:24>(v2059)
  t387 = extract<23:16>(v2059)
  t388 = extract<15:8>(v2059)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<63:56>(v2796)
  t397 = extract<55:48>(v2796)
  t398 = extract<47:40>(v2796)
  t399 = extract<39:32>(v2796)
  t400 = extract<31:24>(v2796)
  t401 = extract<23:16>(v2796)
  t402 = extract<15:8>(v2796)
  t403 = extract<63:56>(v3654)
  t404 = extract<55:48>(v3654)
  t405 = extract<47:40>(v3654)
  t406 = extract<39:32>(v3654)
  t407 = extract<31:24>(v3654)
  t408 = extract<23:16>(v3654)
  t409 = extract<15:8>(v3654)
  t410 = (0x1208ba0b * extract<31:0>(v3654))
  t411 = extract<31:0>((0x10 + v3668))
  t412 = extract<7:0>((0x10 + v3668))
  t413 = zext<?>(v3888)
  t414 = (0x6fa92604 - v3889)
  t415 = extract<31:24>(v3889)
  t416 = extract<23:16>(v3889)
  t417 = extract<15:8>(v3889)
  t418 = (v3892 + 0xffffeef8)
  t419 = (v3910 + v3889)
  t420 = extract<63:56>(v4310)
  t421 = extract<55:48>(v4310)
  t422 = extract<47:40>(v4310)
  t423 = extract<39:32>(v4310)
  t424 = extract<31:24>(v4310)
  t425 = extract<23:16>(v4310)
  t426 = extract<15:8>(v4310)
  t427 = extract<63:56>(v4323)
  t428 = extract<55:48>(v4323)
  t429 = extract<47:40>(v4323)
  t430 = extract<39:32>(v4323)
  t431 = extract<31:24>(v4323)
  t432 = extract<23:16>(v4323)
  t433 = extract<15:8>(v4323)
  t434 = extract<63:56>(v4336)
  t435 = extract<55:48>(v4336)
  t436 = extract<47:40>(v4336)
  t437 = extract<39:32>(v4336)
  t438 = extract<31:24>(v4336)
  t439 = extract<23:16>(v4336)
  t440 = extract<15:8>(v4336)
  t441 = extract<63:56>(v4349)
  t442 = extract<55:48>(v4349)
  t443 = extract<47:40>(v4349)
  t444 = extract<39:32>(v4349)
  t445 = extract<31:24>(v4349)
  t446 = extract<23:16>(v4349)
  t447 = extract<15:8>(v4349)
  t448 = extract<63:56>(v4362)
  t449 = extract<55:48>(v4362)
  t450 = extract<47:40>(v4362)
  t451 = extract<39:32>(v4362)
  t452 = extract<31:24>(v4362)
  t453 = extract<23:16>(v4362)
  t454 = extract<15:8>(v4362)
  t455 = extract<63:56>(v4375)
  t456 = extract<55:48>(v4375)
  t457 = extract<47:40>(v4375)
  t458 = extract<39:32>(v4375)
  t459 = extract<31:24>(v4375)
  t460 = extract<23:16>(v4375)
  t461 = extract<15:8>(v4375)
  t462 = extract<63:56>(v4388)
  t463 = extract<55:48>(v4388)
  t464 = extract<47:40>(v4388)
  t465 = extract<39:32>(v4388)
  t466 = extract<31:24>(v4388)
  t467 = extract<23:16>(v4388)
  t468 = extract<15:8>(v4388)
  t469 = extract<63:56>(v4675)
  t470 = extract<55:48>(v4675)
  t471 = extract<47:40>(v4675)
  t472 = extract<39:32>(v4675)
  t473 = extract<31:24>(v4675)
  t474 = extract<23:16>(v4675)
  t475 = extract<15:8>(v4675)
  t476 = (extract<95:64>((zext<?>(v4705) * 0x1c0000000000)) + zext<?>(v4721))
  t477 = (v4727 << 0x1e)
  t478 = extract<63:56>(v4664)
  t479 = extract<55:48>(v4664)
  t480 = extract<47:40>(v4664)
  t481 = extract<39:32>(v4664)
  t482 = extract<31:24>(v4664)
  t483 = extract<23:16>(v4664)
  t484 = extract<15:8>(v4664)
  t485 = (extract<31:0>(v4771) | v4740)
  t486 = (v4778 + extract<31:0>(v4788))
  t487 = extract<63:56>(v4804)
  t488 = extract<55:48>(v4804)
  t489 = extract<47:40>(v4804)
  t490 = extract<39:32>(v4804)
  t491 = extract<31:24>(v4804)
  t492 = extract<23:16>(v4804)
  t493 = extract<15:8>(v4804)
  t494 = (v4666 - v4804)
  t495 = (v4839 - 0x10)
  t496 = extract<31:0>((v4796 + v4837))
  t497 = extract<63:56>(v4855)
  t498 = extract<55:48>(v4855)
  t499 = extract<47:40>(v4855)
  t500 = extract<39:32>(v4855)
  t501 = extract<31:24>((v4796 + v4837))
  t502 = extract<23:16>((v4796 + v4837))
  t503 = extract<15:8>((v4796 + v4837))
  t504 = ((v4795 + extract<31:0>(v4837)) + zext<?>(v4848))
  t505 = extract<63:56>(v4891)
  t506 = extract<55:48>(v4891)
  t507 = extract<47:40>(v4891)
  t508 = extract<39:32>(v4891)
  t509 = extract<31:24>(v4891)
  t510 = extract<23:16>(v4891)
  t511 = extract<15:8>(v4891)
  t512 = extract<31:0>(v4981)
  t513 = extract<63:56>(v5130)
  t514 = extract<55:48>(v5130)
  t515 = extract<47:40>(v5130)
  t516 = extract<39:32>(v5130)
  t517 = extract<31:24>(v5130)
  t518 = extract<23:16>(v5130)
  t519 = extract<15:8>(v5130)
  t520 = extract<63:56>(v5210)
  t521 = extract<55:48>(v5210)
  t522 = extract<47:40>(v5210)
  t523 = extract<39:32>(v5210)
  t524 = extract<31:24>(v5210)
  t525 = extract<23:16>(v5210)
  t526 = extract<15:8>(v5210)
  t527 = extract<15:8>(v4120)
  t528 = extract<15:0>(v4120)
  t529 = extract<63:56>(v5328)
  t530 = extract<55:48>(v5328)
  t531 = extract<47:40>(v5328)
  t532 = extract<39:32>(v5328)
  t533 = extract<31:24>(v5328)
  t534 = extract<23:16>(v5328)
  t535 = extract<15:8>(v5328)
  t536 = (extract<31:0>(v5348) & extract<31:0>(v5242))
  t537 = extract<63:56>(v5351)
  t538 = extract<55:48>(v5351)
  t539 = extract<47:40>(v5351)
  t540 = extract<39:32>(v5351)
  t541 = extract<31:24>(v5350)
  t542 = extract<23:16>(v5350)
  t543 = extract<15:8>(v5350)
  t544 = extract<63:56>(v5369)
  t545 = extract<55:48>(v5369)
  t546 = extract<47:40>(v5369)
  t547 = extract<39:32>(v5369)
  t548 = extract<31:24>(v5369)
  t549 = extract<23:16>(v5369)
  t550 = extract<15:8>(v5369)
  t551 = extract<63:56>(v5411)
  t552 = extract<55:48>(v5411)
  t553 = extract<47:40>(v5411)
  t554 = extract<39:32>(v5411)
  t555 = extract<31:24>(v5411)
  t556 = extract<23:16>(v5411)
  t557 = extract<15:8>(v5411)
  t558 = extract<63:56>(v5662)
  t559 = extract<55:48>(v5662)
  t560 = extract<47:40>(v5662)
  t561 = extract<39:32>(v5662)
  t562 = extract<31:24>(v5662)
  t563 = extract<23:16>(v5662)
  t564 = extract<15:8>(v5662)
  t565 = (v5755 - v5762)
  t566 = (extract<31:0>(v5774) & extract<31:0>(v5704))
  t567 = extract<63:56>(v5777)
  t568 = extract<55:48>(v5777)
  t569 = extract<47:40>(v5777)
  t570 = extract<39:32>(v5777)
  t571 = extract<31:24>(v5776)
  t572 = extract<23:16>(v5776)
  t573 = extract<15:8>(v5776)
  t574 = extract<63:56>(v6511)
  t575 = extract<55:48>(v6511)
  t576 = extract<47:40>(v6511)
  t577 = extract<39:32>(v6511)
  t578 = extract<31:24>(v6511)
  t579 = extract<23:16>(v6511)
  t580 = extract<15:8>(v6511)
  t581 = extract<63:56>(v6644)
  t582 = extract<55:48>(v6644)
  t583 = extract<47:40>(v6644)
  t584 = extract<39:32>(v6644)
  t585 = extract<31:24>(v6644)
  t586 = extract<23:16>(v6644)
  t587 = extract<15:8>(v6644)
  t588 = extract<63:56>(v7219)
  t589 = extract<55:48>(v7219)
  t590 = extract<47:40>(v7219)
  t591 = extract<39:32>(v7219)
  t592 = extract<31:24>(v7219)
  t593 = extract<23:16>(v7219)
  t594 = extract<15:8>(v7219)
  t595 = extract<63:56>(v7407)
  t596 = extract<55:48>(v7407)
  t597 = extract<47:40>(v7407)
  t598 = extract<39:32>(v7407)
  t599 = extract<63:56>(v7575)
  t600 = extract<55:48>(v7575)
  t601 = extract<47:40>(v7575)
  t602 = extract<39:32>(v7575)
  t603 = extract<31:24>(v7575)
  t604 = extract<23:16>(v7575)
  t605 = extract<15:8>(v7575)
  t606 = extract<63:56>(v7676)
  t607 = extract<55:48>(v7676)
  t608 = extract<47:40>(v7676)
  t609 = extract<39:32>(v7676)
  t610 = extract<31:24>(v7676)
  t611 = extract<23:16>(v7676)
  t612 = extract<15:8>(v7676)
  t613 = (0x466af1c3 & extract<31:0>(v7701))
  t614 = (0x381adc3a & extract<31:0>(v7795))
  t615 = (v7772 - v7765)
  t616 = ((0x1c0d6e1d + extract<31:0>(v7786)) + zext<?>(v7839))
  t617 = (v7772 - v7873)
  t618 = (v7845 - (v7829 + zext<?>(v7882)))
  t619 = (v7888 >> 0x3)
  t620 = extract<31:0>(v7743)
  t621 = (v7932 * v7924)
  t622 = extract<63:56>(v7951)
  t623 = extract<55:48>(v7951)
  t624 = extract<47:40>(v7951)
  t625 = extract<39:32>(v7951)
  t626 = extract<31:24>(v7951)
  t627 = extract<23:16>(v7951)
  t628 = extract<15:8>(v7951)
  t629 = extract<63:56>(v7976)
  t630 = extract<55:48>(v7976)
  t631 = extract<47:40>(v7976)
  t632 = extract<39:32>(v7976)
  t633 = extract<31:24>(v7976)
  t634 = extract<23:16>(v7976)
  t635 = extract<15:8>(v7976)
  t636 = (extract<31:0>(v7995) * extract<31:0>(v7733))
  t637 = (v8002 + v7937)
  t638 = extract<63:56>(v8118)
  t639 = extract<55:48>(v8118)
  t640 = extract<47:40>(v8118)
  t641 = extract<39:32>(v8118)
  t642 = extract<31:24>(v8118)
  t643 = extract<23:16>(v8118)
  t644 = extract<15:8>(v8118)
  t645 = (0xd59a8b60 - v3889)
  t646 = (v8452 + 0x8a554394)
  t647 = (v8461 + v3889)
  t648 = (extract<31:0>(v8644) & extract<31:0>(v8642))
  t649 = (v8646 | 0x1)
  t650 = extract<63:56>(v8841)
  t651 = extract<55:48>(v8841)
  t652 = extract<47:40>(v8841)
  t653 = extract<39:32>(v8841)
  t654 = extract<31:24>(v8841)
  t655 = extract<23:16>(v8841)
  t656 = extract<15:8>(v8841)
  t657 = extract<63:56>(v8854)
  t658 = extract<55:48>(v8854)
  t659 = extract<47:40>(v8854)
  t660 = extract<39:32>(v8854)
  t661 = extract<31:24>(v8854)
  t662 = extract<23:16>(v8854)
  t663 = extract<15:8>(v8854)
  t664 = extract<63:56>(v8867)
  t665 = extract<55:48>(v8867)
  t666 = extract<47:40>(v8867)
  t667 = extract<39:32>(v8867)
  t668 = extract<31:24>(v8867)
  t669 = extract<23:16>(v8867)
  t670 = extract<15:8>(v8867)
  t671 = extract<63:56>(v8880)
  t672 = extract<55:48>(v8880)
  t673 = extract<47:40>(v8880)
  t674 = extract<39:32>(v8880)
  t675 = extract<31:24>(v8880)
  t676 = extract<23:16>(v8880)
  t677 = extract<15:8>(v8880)
  t678 = extract<63:56>(v8276)
  t679 = extract<55:48>(v8276)
  t680 = extract<47:40>(v8276)
  t681 = extract<39:32>(v8276)
  t682 = extract<31:24>(v8276)
  t683 = extract<23:16>(v8276)
  t684 = extract<15:8>(v8276)
  t685 = extract<63:56>(v8613)
  t686 = extract<55:48>(v8613)
  t687 = extract<47:40>(v8613)
  t688 = extract<39:32>(v8613)
  t689 = extract<31:24>(v8613)
  t690 = extract<23:16>(v8613)
  t691 = extract<15:8>(v8613)
  t692 = extract<63:56>(v8683)
  t693 = extract<55:48>(v8683)
  t694 = extract<47:40>(v8683)
  t695 = extract<39:32>(v8683)
  t696 = extract<31:24>(v8683)
  t697 = extract<23:16>(v8683)
  t698 = extract<15:8>(v8683)
  t699 = extract<63:56>(v8795)
  t700 = extract<55:48>(v8795)
  t701 = extract<47:40>(v8795)
  t702 = extract<39:32>(v8795)
  t703 = extract<31:24>(v8795)
  t704 = extract<23:16>(v8795)
  t705 = extract<15:8>(v8795)
  t706 = (0x1 | ((v8827 == 0) ? 0x1 : 0x0))
  t707 = zext<?>(v8948)
  t708 = (v8949 & v8814)
  t709 = extract<63:56>(v8977)
  t710 = extract<55:48>(v8977)
  t711 = extract<47:40>(v8977)
  t712 = extract<39:32>(v8977)
  t713 = extract<31:24>(v8977)
  t714 = extract<23:16>(v8977)
  t715 = extract<15:8>(v8977)
  t716 = extract<63:56>(v9127)
  t717 = extract<55:48>(v9127)
  t718 = extract<47:40>(v9127)
  t719 = extract<39:32>(v9127)
  t720 = extract<31:24>(v9127)
  t721 = extract<23:16>(v9127)
  t722 = extract<15:8>(v9127)
  t723 = extract<63:56>(v9212)
  t724 = extract<55:48>(v9212)
  t725 = extract<47:40>(v9212)
  t726 = extract<39:32>(v9212)
  t727 = extract<31:24>(v9212)
  t728 = extract<23:16>(v9212)
  t729 = extract<15:8>(v9212)
  t730 = extract<63:56>(v9491)
  t731 = extract<55:48>(v9491)
  t732 = extract<47:40>(v9491)
  t733 = extract<39:32>(v9491)
  t734 = extract<31:24>(v9491)
  t735 = extract<23:16>(v9491)
  t736 = extract<15:8>(v9491)
  t737 = extract<63:56>(v9499)
  t738 = extract<55:48>(v9499)
  t739 = extract<47:40>(v9499)
  t740 = extract<39:32>(v9499)
  t741 = extract<31:24>(v9499)
  t742 = extract<23:16>(v9499)
  t743 = extract<15:8>(v9499)
  t744 = extract<63:56>(v9531)
  t745 = extract<55:48>(v9531)
  t746 = extract<47:40>(v9531)
  t747 = extract<39:32>(v9531)
  t748 = extract<31:24>(v9531)
  t749 = extract<23:16>(v9531)
  t750 = extract<15:8>(v9531)
  t751 = extract<63:56>(v9529)
  t752 = extract<55:48>(v9529)
  t753 = extract<47:40>(v9529)
  t754 = extract<39:32>(v9529)
  t755 = extract<31:24>(v9529)
  t756 = extract<23:16>(v9529)
  t757 = extract<15:8>(v9529)
  t758 = extract<7:0>(v9677)
  t759 = (0x2 * extract<7:0>(v9677))
  t760 = (0x3 * extract<7:0>(v9677))
  t761 = (0x4 * extract<7:0>(v9677))
  t762 = (0x5 * extract<7:0>(v9677))
  t763 = (0x6 * extract<7:0>(v9677))
  t764 = (0x7 * extract<7:0>(v9677))
  t765 = (0x8 * extract<7:0>(v9677))
  t766 = (0x9 * extract<7:0>(v9677))
  t767 = (0xa * extract<7:0>(v9677))
  t768 = (0xb * extract<7:0>(v9677))
  t769 = (0xc * extract<7:0>(v9677))
  t770 = (0xd * extract<7:0>(v9677))
  t771 = (0xe * extract<7:0>(v9677))
  t772 = (0xf * extract<7:0>(v9677))
  t773 = (0x10 * extract<7:0>(v9677))
  t774 = (0x11 * extract<7:0>(v9677))
  t775 = (0x12 * extract<7:0>(v9677))
  t776 = (0x13 * extract<7:0>(v9677))
  t777 = (0x14 * extract<7:0>(v9677))
  t778 = (0x15 * extract<7:0>(v9677))
  t779 = (0x16 * extract<7:0>(v9677))
  t780 = (0x17 * extract<7:0>(v9677))
  t781 = (0x18 * extract<7:0>(v9677))
  t782 = (0x19 * extract<7:0>(v9677))
  t783 = (0x1a * extract<7:0>(v9677))
  t784 = (0x1b * extract<7:0>(v9677))
  t785 = (0x1c * extract<7:0>(v9677))
  t786 = (0x1d * extract<7:0>(v9677))
  t787 = (0x1e * extract<7:0>(v9677))
  t788 = (0x1f * extract<7:0>(v9677))
  t789 = (0x20 * extract<7:0>(v9677))
  t790 = (0x21 * extract<7:0>(v9677))
  t791 = (0x22 * extract<7:0>(v9677))
  t792 = (0x23 * extract<7:0>(v9677))
  t793 = (0x24 * extract<7:0>(v9677))
  t794 = (0x25 * extract<7:0>(v9677))
  t795 = (0x26 * extract<7:0>(v9677))
  t796 = (0x27 * extract<7:0>(v9677))
  t797 = (0x28 * extract<7:0>(v9677))
  t798 = (0x29 * extract<7:0>(v9677))
  t799 = (0x2a * extract<7:0>(v9677))
  t800 = (0x2b * extract<7:0>(v9677))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402126db: mov rax, qword ptr [r12]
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

    // 0x140a06a0d: mov r9, rdx
    r9 = v2842;

    // 0x140a06a1d: mov rcx, r11
    rcx = v2815;

    // 0x140a06a23: mov rdx, rcx
    rdx = v2872;

    // 0x140a06a3d: add r10, rsi
    r10 = v2904;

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

    // 0x140a06abf: mov r10, r9
    r10 = v2859;

    // 0x140a06ac9: sub rdx, rax
    rdx = v3071;

    // 0x140a06adc: add r14, rax
    r14 = v3097;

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

    // 0x140a06b87: add r12, rdx
    r12 = v3179;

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

    // 0x140a06db8: add rdx, rax
    rdx = v3925;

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

    // 0x140a06fd3: sub rcx, rdx
    rcx = v4572;

    // 0x140a06fe3: add rdx, rax
    rdx = v4535;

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
    r10 = v5986;

    // 0x140a0751a: sub rsi, r10
    rsi = t132;

    // 0x140a07527: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4323;

    // 0x140a0752b: mov r8, rdi
    r8 = v6225;

    // 0x140a0752e: xor r8, rdx
    r8 = t133;

    // 0x140a07531: imul r8, rdx
    r8 = t134;

    // 0x140a07535: mov rcx, r8
    rcx = v6236;

    // 0x140a07538: shr rcx, 0x3c
    rcx = t135;

    // 0x140a0753c: mov rax, r8
    rax = v6236;

    // 0x140a0753f: shr rax, 0x20
    rax = t136;

    // 0x140a07543: shr rax, cl
    rax = t137;

    // 0x140a07550: add r9, rsi
    r9 = t138;

    // 0x140a07553: xor rax, r8
    rax = t139;

    // 0x140a07556: imul rax, rdx
    rax = t140;

    // 0x140a07564: mov rsi, rdi
    rsi = v6225;

    // 0x140a07567: xor rsi, rdx
    rsi = t141;

    // 0x140a0756a: imul rsi, rdx
    rsi = t142;

    // 0x140a0756e: mov rcx, rsi
    rcx = v6297;

    // 0x140a07571: shr rcx, 0x3c
    rcx = t143;

    // 0x140a07575: mov r8, rsi
    r8 = v6297;

    // 0x140a07578: shr r8, 0x20
    r8 = t144;

    // 0x140a0757c: shr r8, cl
    r8 = t145;

    // 0x140a0757f: xor r8, rsi
    r8 = t146;

    // 0x140a07582: imul r8, rdx
    r8 = t147;

    // 0x140a07586: xor r8, rax
    r8 = t148;

    // 0x140a07593: xor rdx, r8
    rdx = t149;

    // 0x140a075a0: mov r8, rdi
    r8 = v6225;

    // 0x140a075a3: xor r8, rsi
    r8 = t150;

    // 0x140a075a6: imul r8, rsi
    r8 = t151;

    // 0x140a075aa: mov rcx, r8
    rcx = v6364;

    // 0x140a075ad: shr rcx, 0x3c
    rcx = t152;

    // 0x140a075b1: mov rbx, r8
    rbx = v6364;

    // 0x140a075b4: shr rbx, 0x20
    rbx = t153;

    // 0x140a075b8: shr rbx, cl
    rbx = t154;

    // 0x140a075bb: xor rbx, r8
    rbx = t155;

    // 0x140a075be: imul rbx, rsi
    rbx = t156;

    // 0x140a075c6: xor rbx, rax
    rbx = t157;

    // 0x140a075d5: xor rsi, rbx
    rsi = t158;

    // 0x140a075d8: sete cl
    rcx = t159;

    // 0x140a075ec: mov rbx, rdi
    rbx = v6225;

    // 0x140a075ef: xor rbx, r8
    rbx = t160;

    // 0x140a075f2: imul rbx, r8
    rbx = t161;

    // 0x140a075f6: mov rcx, rbx
    rcx = v6455;

    // 0x140a075f9: shr rcx, 0x3c
    rcx = t162;

    // 0x140a075fd: mov r13, rbx
    r13 = v6455;

    // 0x140a07600: shr r13, 0x20
    r13 = t163;

    // 0x140a07604: shr r13, cl
    r13 = t164;

    // 0x140a07607: xor r13, rbx
    r13 = t165;

    // 0x140a0760a: imul r13, r8
    r13 = t166;

    // 0x140a0760e: xor r13, rax
    r13 = t167;

    // 0x140a0761b: xor rax, r13
    rax = t168;

    // 0x140a0761e: or rax, rdx
    rax = t169;

    // 0x140a0762a: or rsi, rax
    rsi = t170;

    // 0x140a0762d: setne cl
    rcx = t171;

    // 0x140a07630: add r9, r10
    r9 = v6207;

    // 0x140a07633: mov rax, qword ptr [rbp - 0x10]
    rax = v3319;

    // 0x140a07639: mov r8, rcx
    r8 = v6555;

    // 0x140a07640: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5351;

    // 0x140a07654: xor r15, rax
    r15 = t172;

    // 0x140a07657: imul r15, rax
    r15 = t173;

    // 0x140a0765b: mov rcx, r15
    rcx = v6604;

    // 0x140a0765e: shr rcx, 0x3c
    rcx = t174;

    // 0x140a07662: mov rdx, r15
    rdx = v6604;

    // 0x140a07665: shr rdx, 0x20
    rdx = t175;

    // 0x140a07669: shr rdx, cl
    rdx = t176;

    // 0x140a0766c: xor rdx, r15
    rdx = t177;

    // 0x140a0766f: imul rdx, rax
    rdx = t178;

    // 0x140a07673: xor rdx, r14
    rdx = t179;

    // 0x140a07676: mov rsi, rdx
    rsi = v6644;

    // 0x140a07680: mov rdx, r9
    rdx = v6545;

    // 0x140a07683: neg rdx
    rdx = t180;

    // 0x140a07690: sub rax, r9
    rax = t181;

    // 0x140a07697: mov rcx, rdx
    rcx = v6666;

    // 0x140a0769a: sub rcx, rax
    rcx = v6688;

    // 0x140a076a7: add r10, rcx
    r10 = t182;

    // 0x140a076aa: add r10, rsi
    r10 = t183;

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
    rbx = t184;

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
    r14 = t185;

    // 0x140a0780c: sub r14, rax
    r14 = v7118;

    // 0x140a0780f: sub r14, rbx
    r14 = v7126;

    // 0x140a07812: sub r14, r10
    r14 = v7134;

    // 0x140a0781f: add rcx, r14
    rcx = t186;

    // 0x140a07822: add r9, qword ptr [rbp - 0xc8]
    r9 = t187;

    // 0x140a07829: add r9, rax
    r9 = v7160;

    // 0x140a0782c: add r9, r10
    r9 = v7168;

    // 0x140a0782f: add r9, rbx
    r9 = v7176;

    // 0x140a07836: mov r12, rdi
    r12 = v7053;

    // 0x140a0784a: add r9, rax
    r9 = t188;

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
    rcx = t189;

    // 0x140a0787b: add rax, rcx
    rax = v7280;

    // 0x140a0787e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3654;

    // 0x140a07885: sub rdi, rax
    rdi = t190;

    // 0x140a07888: mov r14, qword ptr [rbp - 0x30]
    r14 = v5996;

    // 0x140a07890: add rcx, rdi
    rcx = v7280;

    // 0x140a07893: sub r13, rcx
    r13 = t191;

    // 0x140a078a4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4738;

    // 0x140a078ab: mov rdx, r11
    rdx = v7341;

    // 0x140a078b8: sub rcx, rax
    rcx = t192;

    // 0x140a078bb: add rcx, rdx
    rcx = v7354;

    // 0x140a078be: mov r10, r13
    r10 = v7316;

    // 0x140a078c1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6169;

    // 0x140a078d3: mov r8, qword ptr [rbp - 0x28]
    r8 = v4323;

    // 0x140a078d7: imul r9, r8
    r9 = t193;

    // 0x140a078e5: imul rbx, r8
    rbx = t194;

    // 0x140a078e9: sub r8, r11
    r8 = v7380;

    // 0x140a078ec: or r14, rsi
    r14 = v7276;

    // 0x140a078ef: or r14, rdx
    r14 = v7400;

    // 0x140a078f6: imul r8, r14
    r8 = t195;

    // 0x140a078fa: add r8, r11
    r8 = v7425;

    // 0x140a078fd: mov rsi, r11
    rsi = v7341;

    // 0x140a07900: sub rsi, rax
    rsi = t196;

    // 0x140a07903: mov rdx, rdi
    rdx = v7304;

    // 0x140a07906: sub rsi, rdi
    rsi = v7439;

    // 0x140a07909: sub rsi, r10
    rsi = v7449;

    // 0x140a0790c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6555;

    // 0x140a07914: sub rcx, rdx
    rcx = v7362;

    // 0x140a07917: sub rcx, r10
    rcx = v7471;

    // 0x140a0791a: add r10, rsi
    r10 = v7467;

    // 0x140a0791d: sub rcx, rsi
    rcx = v7479;

    // 0x140a07920: add rdx, rax
    rdx = v7284;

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
    r9 = t197;

    // 0x140a0795a: sub rbx, r8
    rbx = t198;

    // 0x140a0795d: sub rbx, r9
    rbx = v7606;

    // 0x140a07960: mov r15, qword ptr [rbp - 0x40]
    r15 = v4336;

    // 0x140a07964: mov rax, r15
    rax = v7622;

    // 0x140a07967: sub rax, r8
    rax = t199;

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
    rax = t200;

    // 0x140a079a2: add rax, rax
    rax = t201;

    // 0x140a079a5: lea r13, [r10 + rcx]
    r13 = v7701;

    // 0x140a079a9: add r13, 0x466af1c3
    r13 = t202;

    // 0x140a079b0: mov r8, rcx
    r8 = v7701;

    // 0x140a079b3: mov rbx, r13
    rbx = v7721;

    // 0x140a079b6: sub r13, rax
    r13 = t203;

    // 0x140a079c3: mov r14, qword ptr [rbp - 0x120]
    r14 = v4362;

    // 0x140a079ca: mov rsi, r14
    rsi = v7743;

    // 0x140a079cd: and rsi, r11
    rsi = t204;

    // 0x140a079da: mov rdi, r10
    rdi = v7695;

    // 0x140a079e3: and rbx, r9
    rbx = t205;

    // 0x140a079ea: shr rcx, 0x21
    rcx = t206;

    // 0x140a079ee: mov rax, r8
    rax = v7729;

    // 0x140a079f1: shr rax, 0x20
    rax = t207;

    // 0x140a079f5: mov r8, rdx
    r8 = v7765;

    // 0x140a07a0a: and edi, eax
    rdi = t208;

    // 0x140a07a0f: adc r10d, ecx
    r10 = t209;

    // 0x140a07a1c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4058;

    // 0x140a07a23: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4635;

    // 0x140a07a2e: mov rax, r13
    rax = v7733;

    // 0x140a07a31: and rax, r9
    rax = t210;

    // 0x140a07a37: sbb r10d, edi
    r10 = t211;

    // 0x140a07a3a: mov ecx, r10d
    rcx = t211;

    // 0x140a07a3d: shl r10, 0x21
    r10 = t212;

    // 0x140a07a41: or r10, rax
    r10 = t213;

    // 0x140a07a44: and r10, r11
    r10 = t214;

    // 0x140a07a47: imul r10, rsi
    r10 = t215;

    // 0x140a07a4b: shr ecx, 3
    rcx = t216;

    // 0x140a07a4e: mov eax, r14d
    rax = t217;

    // 0x140a07a51: mov rdx, r14
    rdx = v7743;

    // 0x140a07a54: imul eax, ecx
    rax = t218;

    // 0x140a07a57: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4855;

    // 0x140a07a5b: shl rcx, 0x22
    rcx = t219;

    // 0x140a07a5f: add rcx, qword ptr [rbp - 0x80]
    rcx = t220;

    // 0x140a07a71: imul rsi, rcx
    rsi = t221;

    // 0x140a07a75: add rsi, r14
    rsi = t222;

    // 0x140a07a7c: shr rdx, 0x24
    rdx = t223;

    // 0x140a07a80: imul edx, r13d
    rdx = t224;

    // 0x140a07a84: add edx, eax
    rdx = t225;

    // 0x140a07a86: shl rdx, 0x24
    rdx = t226;

    // 0x140a07a8a: add rdx, r10
    rdx = t227;

    // 0x140a07a8d: mov rcx, r15
    rcx = v7622;

    // 0x140a07a90: sub rcx, rdx
    rcx = t228;

    // 0x140a07a93: mov rax, rcx
    rax = v8033;

    // 0x140a07a96: mov r15, qword ptr [rbp - 0x28]
    r15 = v7407;

    // 0x140a07a9a: imul rax, r15
    rax = t229;

    // 0x140a07a9e: mov r11, qword ptr [rbp - 0x158]
    r11 = v4664;

    // 0x140a07aa5: sub r11, rdx
    r11 = t230;

    // 0x140a07aa8: add rdx, rax
    rdx = t231;

    // 0x140a07aab: sub r11, rax
    r11 = t232;

    // 0x140a07aae: sub rcx, rax
    rcx = t233;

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
    r12 = t234;

    // 0x140a07b14: mov r10, qword ptr [rbp - 0x50]
    r10 = v2809;

    // 0x140a07b22: sub rdx, rsi
    rdx = v8230;

    // 0x140a07b25: add rsi, r12
    rsi = v8215;

    // 0x140a07b28: sub rdx, r12
    rdx = t235;

    // 0x140a07b35: add r11, rdx
    r11 = t236;

    // 0x140a07b3c: add r11, rsi
    r11 = v8246;

    // 0x140a07b56: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3543;

    // 0x140a07b80: imul r13, qword ptr [rbp - 0x38]
    r13 = t237;

    // 0x140a07b85: lea r9, [rdx + r13]
    r9 = t238;

    // 0x140a07b89: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4515;

    // 0x140a07b90: sub rcx, r9
    rcx = t239;

    // 0x140a07b93: add rcx, r8
    rcx = t240;

    // 0x140a07b96: mov r15, qword ptr [rbp - 0x30]
    r15 = v5996;

    // 0x140a07b9e: sub r8, rcx
    r8 = v8315;

    // 0x140a07ba1: add rbx, r8
    rbx = v8349;

    // 0x140a07ba7: add rdi, r8
    rdi = v8349;

    // 0x140a07bb0: sub rsi, r13
    rsi = t241;

    // 0x140a07bb3: sub rbx, r13
    rbx = t242;

    // 0x140a07bb6: sub rdi, r13
    rdi = t243;

    // 0x140a07bd8: mov eax, dword ptr [rbp - 0x9c]
    rax = t7;

    // 0x140a07bde: sub edx, eax
    rdx = t244;

    // 0x140a07be0: add edx, 0x8a554394
    rdx = t245;

    // 0x140a07be6: imul edx, r13d
    rdx = t245;

    // 0x140a07bea: add edx, eax
    rdx = t246;

    // 0x140a07bec: sub r8, r9
    r8 = t247;

    // 0x140a07bef: add r8, rdx
    r8 = t248;

    // 0x140a07bf2: add rcx, r9
    rcx = v8323;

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
    rdi = t249;

    // 0x140a07c34: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7551;

    // 0x140a07c3c: add rdi, r8
    rdi = v8599;

    // 0x140a07c49: imul rax, qword ptr [rbp - 0x48]
    rax = t250;

    // 0x140a07c58: sete dl
    rdx = t251;

    // 0x140a07c5b: mov r14, qword ptr [rbp - 0x100]
    r14 = v6431;

    // 0x140a07c62: and r14d, edx
    r14 = t252;

    // 0x140a07c65: mov r8, r14
    r8 = v8647;

    // 0x140a07c68: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3289;

    // 0x140a07c6f: or r8, rbx
    r8 = t253;

    // 0x140a07c72: or r8, rsi
    r8 = v8658;

    // 0x140a07c75: or r8, r13
    r8 = v8665;

    // 0x140a07c78: imul r8, qword ptr [rbp - 0x80]
    r8 = t254;

    // 0x140a07c7d: add r8, rax
    r8 = t255;

    // 0x140a07c8e: mov r9, qword ptr [rbp - 0x98]
    r9 = v3023;

    // 0x140a07c95: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4375;

    // 0x140a07c9c: sub rcx, r9
    rcx = t256;

    // 0x140a07c9f: sub rcx, rax
    rcx = t257;

    // 0x140a07cac: add rdx, rcx
    rdx = t258;

    // 0x140a07caf: mov rsi, r15
    rsi = v8343;

    // 0x140a07cb2: mov r15, r10
    r15 = v8545;

    // 0x140a07cb5: or rsi, r10
    rsi = v8545;

    // 0x140a07cb8: or rsi, r12
    rsi = v8507;

    // 0x140a07cbb: mov r12, qword ptr [rbp - 0x38]
    r12 = v5777;

    // 0x140a07cbf: or rsi, r12
    rsi = v8748;

    // 0x140a07cc2: mov r10, qword ptr [rbp - 0x10]
    r10 = v7551;

    // 0x140a07cc6: or rsi, r10
    rsi = v8750;

    // 0x140a07cc9: or rsi, r13
    rsi = v8759;

    // 0x140a07ccc: imul rsi, rdx
    rsi = t259;

    // 0x140a07ce0: add rdx, rsi
    rdx = t260;

    // 0x140a07ce3: mov rax, qword ptr [rbp - 0x150]
    rax = v5328;

    // 0x140a07cea: or rax, qword ptr [rbp - 0x160]
    rax = t261;

    // 0x140a07cf1: mov rsi, rbx
    rsi = v8656;

    // 0x140a07cf4: or r14d, esi
    r14 = t262;

    // 0x140a07cf7: or rax, qword ptr [rbp - 0x168]
    rax = t263;

    // 0x140a07cfe: mov rax, qword ptr [rbp - 0x148]
    rax = v4891;

    // 0x140a07d05: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5369;

    // 0x140a07d0c: lea rax, [rcx + rax]
    rax = t264;

    // 0x140a07d10: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5411;

    // 0x140a07d17: mov al, byte ptr [rcx + rax]
    rax = t265;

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
    rcx = t266;

    // 0x140a07d65: mov rdx, rsi
    rdx = v8812;

    // 0x140a07d68: or dl, cl
    rdx = t267;

    // 0x140a07d6a: movzx ecx, dl
    rcx = t268;

    // 0x140a07d6d: and ecx, r14d
    rcx = t269;

    // 0x140a07d7a: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t270;

    // 0x140a07d82: or rcx, r10
    rcx = v8953;

    // 0x140a07d85: imul rdx, rcx
    rdx = t271;

    // 0x140a07d89: add rdx, qword ptr [rbp - 0x180]
    rdx = t272;

    // 0x140a07d97: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4388;

    // 0x140a07d9e: mov rcx, rsi
    rcx = v8996;

    // 0x140a07da1: mov cl, al
    rcx = t273;

    // 0x140a07dad: imul rax, rcx
    rax = t274;

    // 0x140a07db1: mov rcx, rsi
    rcx = v8996;

    // 0x140a07db4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4456;

    // 0x140a07db8: sub rcx, rdx
    rcx = v9008;

    // 0x140a07dbb: mov r8, qword ptr [rbp - 0x28]
    r8 = v7407;

    // 0x140a07dbf: imul r8, rcx
    r8 = t275;

    // 0x140a07dc3: add rdx, r8
    rdx = v9022;

    // 0x140a07dc6: sub rax, rdx
    rax = t276;

    // 0x140a07dcd: add r8, rax
    r8 = v9022;

    // 0x140a07dd0: sub rcx, r8
    rcx = t277;

    // 0x140a07dd3: and rsi, 0xffffffffffffff00
    rsi = t278;

    // 0x140a07dda: sub rsi, rdx
    rsi = t279;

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
    rax = t280;

    // 0x140a07e1d: add rax, rcx
    rax = v9148;

    // 0x140a07e20: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6644;

    // 0x140a07e27: sub rdx, rax
    rdx = t281;

    // 0x140a07e34: add rcx, rdx
    rcx = t282;

    // 0x140a07e37: add rax, qword ptr [rbp - 0xc8]
    rax = t283;

    // 0x140a07e48: add rdx, rax
    rdx = t284;

    // 0x140a07e4f: add rdx, rcx
    rdx = v9200;

    // 0x140a07e6a: imul r10, r12
    r10 = t285;

    // 0x140a07e78: imul rcx, r12
    rcx = t286;

    // 0x140a07e86: add rax, rcx
    rax = t287;

    // 0x140a07e8e: sub rcx, rax
    rcx = v9247;

    // 0x140a07e9b: add rdx, rcx
    rdx = t288;

    // 0x140a07ea3: sub rcx, rdx
    rcx = v9265;

    // 0x140a07eb0: add rsi, rcx
    rsi = t289;

    // 0x140a07eb7: sub rcx, rsi
    rcx = v9287;

    // 0x140a07ec4: add rdi, rcx
    rdi = t290;

    // 0x140a07ecb: sub rcx, rdi
    rcx = v9309;

    // 0x140a07ed8: add r8, rcx
    r8 = t291;

    // 0x140a07ee0: sub rcx, r8
    rcx = v9331;

    // 0x140a07eed: add r9, rcx
    r9 = t292;

    // 0x140a07ef8: mov rcx, r10
    rcx = v9241;

    // 0x140a07efb: add rcx, qword ptr [rbp - 0xd8]
    rcx = t293;

    // 0x140a07f02: add rcx, rax
    rcx = v9377;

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
    rax = t294;

    // 0x140a07f21: add rax, qword ptr [rbp - 0x60]
    rax = t295;

    // 0x140a07f25: mov r12, rbx
    r12 = v8839;

    // 0x140a07f2f: pop rbp
    rbp = v2057;

    // 0x1403a096a: mov rsp, r12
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

    // 0x14014ff78: mov rsi, r8
    rsi = v9485;

    // 0x14014ff7b: mov rax, rcx
    rax = v9479;

    // 0x14014ff88: mov r10, rsi
    r10 = v9613;

    // 0x14014ff8b: imul r10, r8
    r10 = t296;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9621;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t297;

    // 0x14014ff96: mov rcx, r10
    rcx = v9621;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t298;

    // 0x14014ff9d: shr rbx, cl
    rbx = t299;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9535;

    // 0x14014ffa3: xor rbx, r10
    rbx = t300;

    // 0x14014ffa6: imul rbx, r8
    rbx = t301;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t302;

    // 0x14014ffad: shl rax, 0x30
    rax = t303;

    // 0x14014ffb1: or rax, r9
    rax = t304;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t305;

    // 0x14014ffc9: neg rcx
    rcx = t306;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t307;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t308;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t309;

    // 0x14014fff8: imul rdx, rbx
    rdx = t310;

    // 0x140150003: sub r9, rdx
    r9 = t311;

    // 0x140150006: mov rdx, rax
    rdx = v9677;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee77 = t319;
    *(uint8_t*)0x7fff001fee76 = t320;
    *(uint8_t*)0x7fff001fee75 = t321;
    *(uint8_t*)0x7fff001fee74 = t322;
    *(uint8_t*)0x7fff001fee73 = t323;
    *(uint8_t*)0x7fff001fee72 = t324;
    *(uint8_t*)0x7fff001fee71 = t325;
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
    *(uint8_t*)0x7fff001fee97 = t326;
    *(uint8_t*)0x7fff001fee96 = t327;
    *(uint8_t*)0x7fff001fee95 = t328;
    *(uint8_t*)0x7fff001fee94 = t329;
    *(uint8_t*)0x7fff001fee93 = t330;
    *(uint8_t*)0x7fff001fee92 = t331;
    *(uint8_t*)0x7fff001fee91 = t332;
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
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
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
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef97 = t375;
    *(uint8_t*)0x7fff001fef96 = t376;
    *(uint8_t*)0x7fff001fef95 = t377;
    *(uint8_t*)0x7fff001fef94 = t378;
    *(uint8_t*)0x7fff001fef93 = t379;
    *(uint8_t*)0x7fff001fef92 = t380;
    *(uint8_t*)0x7fff001fef91 = t381;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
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
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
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

    // 0x14044d225: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402126ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402126fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a069b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a069d4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t396;
    *(uint8_t*)0x7fff001fed76 = t397;
    *(uint8_t*)0x7fff001fed75 = t398;
    *(uint8_t*)0x7fff001fed74 = t399;
    *(uint8_t*)0x7fff001fed73 = t400;
    *(uint8_t*)0x7fff001fed72 = t401;
    *(uint8_t*)0x7fff001fed71 = t402;
    *(uint64_t*)0x7fff001fed70 = v2796;

    // 0x140a069ff: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd3ecb7c2cc8aaf78;

    // 0x140a06a09: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x140a06a40: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2912;

    // 0x140a06a50: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x8cee4d59fe4ea088;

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
    *(bytes<0>*)<sym> = 0xa799a696a9f0d35f;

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
    *(bytes<0>*)<sym> = 0xa799a696a9f0d360;

    // 0x140a06b83: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3319;

    // 0x140a06be2: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x23;
    *(uint8_t*)0x7fff001fede6 = 0xa0;
    *(uint8_t*)0x7fff001fede5 = 0xed;
    *(uint8_t*)0x7fff001fede4 = 0x63;
    *(uint8_t*)0x7fff001fede3 = 0x90;
    *(uint8_t*)0x7fff001fede2 = 0x56;
    *(uint8_t*)0x7fff001fede1 = 0xc0;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x140a06c7c: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3605;

    // 0x140a06c84: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3620;

    // 0x140a06ca2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t403;
    *(uint8_t*)0x7fff001feda6 = t404;
    *(uint8_t*)0x7fff001feda5 = t405;
    *(uint8_t*)0x7fff001feda4 = t406;
    *(uint8_t*)0x7fff001feda3 = t407;
    *(uint8_t*)0x7fff001feda2 = t408;
    *(uint8_t*)0x7fff001feda1 = t409;
    *(uint64_t*)0x7fff001feda0 = v3654;

    // 0x140a06ca9: imul esi, eax
    *(bytes<0>*)<sym> = t410;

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
    *(bytes<0>*)<sym> = t411;

    // 0x140a06d58: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x140a06d6d: movzx ecx, cl
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x140a06d70: sub r8d, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x140a06d75: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = t415;
    *(uint8_t*)0x7fff001fed96 = t416;
    *(uint8_t*)0x7fff001fed95 = t417;
    *(uint8_t*)0x7fff001fed94 = v3888;
    *(uint32_t*)0x7fff001fed94 = v3889;

    // 0x140a06d7b: add r8d, 0xffffeef8
    *(bytes<0>*)<sym> = t418;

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
    *(bytes<0>*)<sym> = t419;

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
    *(uint8_t*)0x7fff001fedbf = t420;
    *(uint8_t*)0x7fff001fedbe = t421;
    *(uint8_t*)0x7fff001fedbd = t422;
    *(uint8_t*)0x7fff001fedbc = t423;
    *(uint8_t*)0x7fff001fedbb = t424;
    *(uint8_t*)0x7fff001fedba = t425;
    *(uint8_t*)0x7fff001fedb9 = t426;
    *(uint64_t*)0x7fff001fedb8 = v4310;

    // 0x140a06ed9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t427;
    *(uint8_t*)0x7fff001fee0e = t428;
    *(uint8_t*)0x7fff001fee0d = t429;
    *(uint8_t*)0x7fff001fee0c = t430;
    *(uint8_t*)0x7fff001fee0b = t431;
    *(uint8_t*)0x7fff001fee0a = t432;
    *(uint8_t*)0x7fff001fee09 = t433;
    *(uint64_t*)0x7fff001fee08 = v4323;

    // 0x140a06ee4: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t434;
    *(uint8_t*)0x7fff001fedf6 = t435;
    *(uint8_t*)0x7fff001fedf5 = t436;
    *(uint8_t*)0x7fff001fedf4 = t437;
    *(uint8_t*)0x7fff001fedf3 = t438;
    *(uint8_t*)0x7fff001fedf2 = t439;
    *(uint8_t*)0x7fff001fedf1 = t440;
    *(uint64_t*)0x7fff001fedf0 = v4336;

    // 0x140a06eef: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t441;
    *(uint8_t*)0x7fff001fecc6 = t442;
    *(uint8_t*)0x7fff001fecc5 = t443;
    *(uint8_t*)0x7fff001fecc4 = t444;
    *(uint8_t*)0x7fff001fecc3 = t445;
    *(uint8_t*)0x7fff001fecc2 = t446;
    *(uint8_t*)0x7fff001fecc1 = t447;
    *(uint64_t*)0x7fff001fecc0 = v4349;

    // 0x140a06efd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t448;
    *(uint8_t*)0x7fff001fed16 = t449;
    *(uint8_t*)0x7fff001fed15 = t450;
    *(uint8_t*)0x7fff001fed14 = t451;
    *(uint8_t*)0x7fff001fed13 = t452;
    *(uint8_t*)0x7fff001fed12 = t453;
    *(uint8_t*)0x7fff001fed11 = t454;
    *(uint64_t*)0x7fff001fed10 = v4362;

    // 0x140a06f0b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t455;
    *(uint8_t*)0x7fff001fedae = t456;
    *(uint8_t*)0x7fff001fedad = t457;
    *(uint8_t*)0x7fff001fedac = t458;
    *(uint8_t*)0x7fff001fedab = t459;
    *(uint8_t*)0x7fff001fedaa = t460;
    *(uint8_t*)0x7fff001feda9 = t461;
    *(uint64_t*)0x7fff001feda8 = v4375;

    // 0x140a06f19: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t462;
    *(uint8_t*)0x7fff001feca6 = t463;
    *(uint8_t*)0x7fff001feca5 = t464;
    *(uint8_t*)0x7fff001feca4 = t465;
    *(uint8_t*)0x7fff001feca3 = t466;
    *(uint8_t*)0x7fff001feca2 = t467;
    *(uint8_t*)0x7fff001feca1 = t468;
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
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v4635;

    // 0x140a07034: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t469;
    *(uint8_t*)0x7fff001fecb6 = t470;
    *(uint8_t*)0x7fff001fecb5 = t471;
    *(uint8_t*)0x7fff001fecb4 = t472;
    *(uint8_t*)0x7fff001fecb3 = t473;
    *(uint8_t*)0x7fff001fecb2 = t474;
    *(uint8_t*)0x7fff001fecb1 = t475;
    *(uint64_t*)0x7fff001fecb0 = v4675;

    // 0x140a07063: adc edx, 0
    *(bytes<0>*)<sym> = t476;

    // 0x140a07074: shl edx, 0x1e
    *(bytes<0>*)<sym> = t477;

    // 0x140a07077: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t478;
    *(uint8_t*)0x7fff001fecde = t479;
    *(uint8_t*)0x7fff001fecdd = t480;
    *(uint8_t*)0x7fff001fecdc = t481;
    *(uint8_t*)0x7fff001fecdb = t482;
    *(uint8_t*)0x7fff001fecda = t483;
    *(uint8_t*)0x7fff001fecd9 = t484;
    *(uint64_t*)0x7fff001fecd8 = v4664;

    // 0x140a0708e: or eax, edx
    *(bytes<0>*)<sym> = t485;

    // 0x140a07097: add eax, edx
    *(bytes<0>*)<sym> = t486;

    // 0x140a0709c: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t487;
    *(uint8_t*)0x7fff001fedb6 = t488;
    *(uint8_t*)0x7fff001fedb5 = t489;
    *(uint8_t*)0x7fff001fedb4 = t490;
    *(uint8_t*)0x7fff001fedb3 = t491;
    *(uint8_t*)0x7fff001fedb2 = t492;
    *(uint8_t*)0x7fff001fedb1 = t493;
    *(uint64_t*)0x7fff001fedb0 = v4804;

    // 0x140a070a2: cmp r10, r9
    *(bytes<0>*)<sym> = t494;

    // 0x140a070ab: cmp rsi, 0x10
    *(bytes<0>*)<sym> = t495;

    // 0x140a070af: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t496;

    // 0x140a070b2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t497;
    *(uint8_t*)0x7fff001fedee = t498;
    *(uint8_t*)0x7fff001feded = t499;
    *(uint8_t*)0x7fff001fedec = t500;
    *(uint8_t*)0x7fff001fedeb = t501;
    *(uint8_t*)0x7fff001fedea = t502;
    *(uint8_t*)0x7fff001fede9 = t503;
    *(uint64_t*)0x7fff001fede8 = v4855;

    // 0x140a070b6: adc eax, edx
    *(bytes<0>*)<sym> = t504;

    // 0x140a070fe: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t505;
    *(uint8_t*)0x7fff001fecee = t506;
    *(uint8_t*)0x7fff001feced = t507;
    *(uint8_t*)0x7fff001fecec = t508;
    *(uint8_t*)0x7fff001feceb = t509;
    *(uint8_t*)0x7fff001fecea = t510;
    *(uint8_t*)0x7fff001fece9 = t511;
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
    *(bytes<0>*)<sym> = t512;

    // 0x140a07192: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t513;
    *(uint8_t*)0x7fff001fecd6 = t514;
    *(uint8_t*)0x7fff001fecd5 = t515;
    *(uint8_t*)0x7fff001fecd4 = t516;
    *(uint8_t*)0x7fff001fecd3 = t517;
    *(uint8_t*)0x7fff001fecd2 = t518;
    *(uint8_t*)0x7fff001fecd1 = t519;
    *(uint64_t*)0x7fff001fecd0 = v5130;

    // 0x140a071d5: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t520;
    *(uint8_t*)0x7fff001fecce = t521;
    *(uint8_t*)0x7fff001feccd = t522;
    *(uint8_t*)0x7fff001feccc = t523;
    *(uint8_t*)0x7fff001feccb = t524;
    *(uint8_t*)0x7fff001fecca = t525;
    *(uint8_t*)0x7fff001fecc9 = t526;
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
    *(uint8_t*)0x7fff001fed51 = t527;
    *(uint16_t*)0x7fff001fed50 = t528;

    // 0x140a0723b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t529;
    *(uint8_t*)0x7fff001fece6 = t530;
    *(uint8_t*)0x7fff001fece5 = t531;
    *(uint8_t*)0x7fff001fece4 = t532;
    *(uint8_t*)0x7fff001fece3 = t533;
    *(uint8_t*)0x7fff001fece2 = t534;
    *(uint8_t*)0x7fff001fece1 = t535;
    *(uint64_t*)0x7fff001fece0 = v5328;

    // 0x140a0724a: and ecx, eax
    *(bytes<0>*)<sym> = t536;

    // 0x140a0724c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t537;
    *(uint8_t*)0x7fff001fee16 = t538;
    *(uint8_t*)0x7fff001fee15 = t539;
    *(uint8_t*)0x7fff001fee14 = t540;
    *(uint8_t*)0x7fff001fee13 = t541;
    *(uint8_t*)0x7fff001fee12 = t542;
    *(uint8_t*)0x7fff001fee11 = t543;
    *(uint64_t*)0x7fff001fee10 = v5351;

    // 0x140a07254: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t544;
    *(uint8_t*)0x7fff001fecf6 = t545;
    *(uint8_t*)0x7fff001fecf5 = t546;
    *(uint8_t*)0x7fff001fecf4 = t547;
    *(uint8_t*)0x7fff001fecf3 = t548;
    *(uint8_t*)0x7fff001fecf2 = t549;
    *(uint8_t*)0x7fff001fecf1 = t550;
    *(uint64_t*)0x7fff001fecf0 = v5369;

    // 0x140a07272: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t551;
    *(uint8_t*)0x7fff001fecfe = t552;
    *(uint8_t*)0x7fff001fecfd = t553;
    *(uint8_t*)0x7fff001fecfc = t554;
    *(uint8_t*)0x7fff001fecfb = t555;
    *(uint8_t*)0x7fff001fecfa = t556;
    *(uint8_t*)0x7fff001fecf9 = t557;
    *(uint64_t*)0x7fff001fecf8 = v5411;

    // 0x140a0734c: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t558;
    *(uint8_t*)0x7fff001fed06 = t559;
    *(uint8_t*)0x7fff001fed05 = t560;
    *(uint8_t*)0x7fff001fed04 = t561;
    *(uint8_t*)0x7fff001fed03 = t562;
    *(uint8_t*)0x7fff001fed02 = t563;
    *(uint8_t*)0x7fff001fed01 = t564;
    *(uint64_t*)0x7fff001fed00 = v5662;

    // 0x140a0739f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x140a073aa: and ecx, esi
    *(bytes<0>*)<sym> = t566;

    // 0x140a073af: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t567;
    *(uint8_t*)0x7fff001fedfe = t568;
    *(uint8_t*)0x7fff001fedfd = t569;
    *(uint8_t*)0x7fff001fedfc = t570;
    *(uint8_t*)0x7fff001fedfb = t571;
    *(uint8_t*)0x7fff001fedfa = t572;
    *(uint8_t*)0x7fff001fedf9 = t573;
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
    *(uint8_t*)0x7fff001fed3f = t574;
    *(uint8_t*)0x7fff001fed3e = t575;
    *(uint8_t*)0x7fff001fed3d = t576;
    *(uint8_t*)0x7fff001fed3c = t577;
    *(uint8_t*)0x7fff001fed3b = t578;
    *(uint8_t*)0x7fff001fed3a = t579;
    *(uint8_t*)0x7fff001fed39 = t580;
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
    *(uint8_t*)0x7fff001fed2f = t581;
    *(uint8_t*)0x7fff001fed2e = t582;
    *(uint8_t*)0x7fff001fed2d = t583;
    *(uint8_t*)0x7fff001fed2c = t584;
    *(uint8_t*)0x7fff001fed2b = t585;
    *(uint8_t*)0x7fff001fed2a = t586;
    *(uint8_t*)0x7fff001fed29 = t587;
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
    *(uint8_t*)0x7fff001fedd7 = t588;
    *(uint8_t*)0x7fff001fedd6 = t589;
    *(uint8_t*)0x7fff001fedd5 = t590;
    *(uint8_t*)0x7fff001fedd4 = t591;
    *(uint8_t*)0x7fff001fedd3 = t592;
    *(uint8_t*)0x7fff001fedd2 = t593;
    *(uint8_t*)0x7fff001fedd1 = t594;
    *(uint64_t*)0x7fff001fedd0 = v7219;

    // 0x140a078f2: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t595;
    *(uint8_t*)0x7fff001fee0e = t596;
    *(uint8_t*)0x7fff001fee0d = t597;
    *(uint8_t*)0x7fff001fee0c = t598;
    *(uint8_t*)0x7fff001fee0b = t571;
    *(uint8_t*)0x7fff001fee0a = t572;
    *(uint8_t*)0x7fff001fee09 = t573;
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
    *(uint8_t*)0x7fff001feda7 = t599;
    *(uint8_t*)0x7fff001feda6 = t600;
    *(uint8_t*)0x7fff001feda5 = t601;
    *(uint8_t*)0x7fff001feda4 = t602;
    *(uint8_t*)0x7fff001feda3 = t603;
    *(uint8_t*)0x7fff001feda2 = t604;
    *(uint8_t*)0x7fff001feda1 = t605;
    *(uint64_t*)0x7fff001feda0 = v7575;

    // 0x140a07984: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t606;
    *(uint8_t*)0x7fff001fedbe = t607;
    *(uint8_t*)0x7fff001fedbd = t608;
    *(uint8_t*)0x7fff001fedbc = t609;
    *(uint8_t*)0x7fff001fedbb = t610;
    *(uint8_t*)0x7fff001fedba = t611;
    *(uint8_t*)0x7fff001fedb9 = t612;
    *(uint64_t*)0x7fff001fedb8 = v7676;

    // 0x140a079a0: and eax, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x140a079fc: cmp rdx, rdi
    *(bytes<0>*)<sym> = v7765;

    // 0x140a07a0a: and edi, eax
    *(bytes<0>*)<sym> = t614;

    // 0x140a07a0c: cmp rbx, rdx
    *(bytes<0>*)<sym> = t615;

    // 0x140a07a0f: adc r10d, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x140a07a2a: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7858;

    // 0x140a07a34: cmp rbx, rax
    *(bytes<0>*)<sym> = t617;

    // 0x140a07a37: sbb r10d, edi
    *(bytes<0>*)<sym> = t618;

    // 0x140a07a4b: shr ecx, 3
    *(bytes<0>*)<sym> = t619;

    // 0x140a07a4e: mov eax, r14d
    *(bytes<0>*)<sym> = t620;

    // 0x140a07a54: imul eax, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x140a07a63: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t622;
    *(uint8_t*)0x7fff001fedee = t623;
    *(uint8_t*)0x7fff001feded = t624;
    *(uint8_t*)0x7fff001fedec = t625;
    *(uint8_t*)0x7fff001fedeb = t626;
    *(uint8_t*)0x7fff001fedea = t627;
    *(uint8_t*)0x7fff001fede9 = t628;
    *(uint64_t*)0x7fff001fede8 = v7951;

    // 0x140a07a78: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t629;
    *(uint8_t*)0x7fff001fedb6 = t630;
    *(uint8_t*)0x7fff001fedb5 = t631;
    *(uint8_t*)0x7fff001fedb4 = t632;
    *(uint8_t*)0x7fff001fedb3 = t633;
    *(uint8_t*)0x7fff001fedb2 = t634;
    *(uint8_t*)0x7fff001fedb1 = t635;
    *(uint64_t*)0x7fff001fedb0 = v7976;

    // 0x140a07a80: imul edx, r13d
    *(bytes<0>*)<sym> = t636;

    // 0x140a07a84: add edx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x140a07acd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t638;
    *(uint8_t*)0x7fff001fedf6 = t639;
    *(uint8_t*)0x7fff001fedf5 = t640;
    *(uint8_t*)0x7fff001fedf4 = t641;
    *(uint8_t*)0x7fff001fedf3 = t642;
    *(uint8_t*)0x7fff001fedf2 = t643;
    *(uint8_t*)0x7fff001fedf1 = t644;
    *(uint64_t*)0x7fff001fedf0 = v8118;

    // 0x140a07bde: sub edx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x140a07be0: add edx, 0x8a554394
    *(bytes<0>*)<sym> = t646;

    // 0x140a07bea: add edx, eax
    *(bytes<0>*)<sym> = t647;

    // 0x140a07c50: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v6511;

    // 0x140a07c62: and r14d, edx
    *(bytes<0>*)<sym> = t648;

    // 0x140a07cf4: or r14d, esi
    *(bytes<0>*)<sym> = t649;

    // 0x140a07d25: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t650;
    *(uint8_t*)0x7fff001fee46 = t651;
    *(uint8_t*)0x7fff001fee45 = t652;
    *(uint8_t*)0x7fff001fee44 = t653;
    *(uint8_t*)0x7fff001fee43 = t654;
    *(uint8_t*)0x7fff001fee42 = t655;
    *(uint8_t*)0x7fff001fee41 = t656;
    *(uint64_t*)0x7fff001fee40 = v8841;

    // 0x140a07d2f: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t657;
    *(uint8_t*)0x7fff001fee4e = t658;
    *(uint8_t*)0x7fff001fee4d = t659;
    *(uint8_t*)0x7fff001fee4c = t660;
    *(uint8_t*)0x7fff001fee4b = t661;
    *(uint8_t*)0x7fff001fee4a = t662;
    *(uint8_t*)0x7fff001fee49 = t663;
    *(uint64_t*)0x7fff001fee48 = v8854;

    // 0x140a07d37: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t664;
    *(uint8_t*)0x7fff001fee76 = t665;
    *(uint8_t*)0x7fff001fee75 = t666;
    *(uint8_t*)0x7fff001fee74 = t667;
    *(uint8_t*)0x7fff001fee73 = t668;
    *(uint8_t*)0x7fff001fee72 = t669;
    *(uint8_t*)0x7fff001fee71 = t670;
    *(uint64_t*)0x7fff001fee70 = v8867;

    // 0x140a07d3f: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t671;
    *(uint8_t*)0x7fff001feece = t672;
    *(uint8_t*)0x7fff001feecd = t673;
    *(uint8_t*)0x7fff001feecc = t674;
    *(uint8_t*)0x7fff001feecb = t675;
    *(uint8_t*)0x7fff001feeca = t676;
    *(uint8_t*)0x7fff001feec9 = t677;
    *(uint64_t*)0x7fff001feec8 = v8880;

    // 0x140a07d46: mov qword ptr [rbx + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t678;
    *(uint8_t*)0x7fff001fef2e = t679;
    *(uint8_t*)0x7fff001fef2d = t680;
    *(uint8_t*)0x7fff001fef2c = t681;
    *(uint8_t*)0x7fff001fef2b = t682;
    *(uint8_t*)0x7fff001fef2a = t683;
    *(uint8_t*)0x7fff001fef29 = t684;
    *(uint64_t*)0x7fff001fef28 = v8276;

    // 0x140a07d4d: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t685;
    *(uint8_t*)0x7fff001fef36 = t686;
    *(uint8_t*)0x7fff001fef35 = t687;
    *(uint8_t*)0x7fff001fef34 = t688;
    *(uint8_t*)0x7fff001fef33 = t689;
    *(uint8_t*)0x7fff001fef32 = t690;
    *(uint8_t*)0x7fff001fef31 = t691;
    *(uint64_t*)0x7fff001fef30 = v8613;

    // 0x140a07d54: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t692;
    *(uint8_t*)0x7fff001fef66 = t693;
    *(uint8_t*)0x7fff001fef65 = t694;
    *(uint8_t*)0x7fff001fef64 = t695;
    *(uint8_t*)0x7fff001fef63 = t696;
    *(uint8_t*)0x7fff001fef62 = t697;
    *(uint8_t*)0x7fff001fef61 = t698;
    *(uint64_t*)0x7fff001fef60 = v8683;

    // 0x140a07d5b: mov qword ptr [rbx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t699;
    *(uint8_t*)0x7fff001fef96 = t700;
    *(uint8_t*)0x7fff001fef95 = t701;
    *(uint8_t*)0x7fff001fef94 = t702;
    *(uint8_t*)0x7fff001fef93 = t703;
    *(uint8_t*)0x7fff001fef92 = t704;
    *(uint8_t*)0x7fff001fef91 = t705;
    *(uint64_t*)0x7fff001fef90 = v8795;

    // 0x140a07d6a: movzx ecx, dl
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x140a07d6d: and ecx, r14d
    *(bytes<0>*)<sym> = t708;

    // 0x140a07d90: mov qword ptr [rbx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t709;
    *(uint8_t*)0x7fff001fef9e = t710;
    *(uint8_t*)0x7fff001fef9d = t711;
    *(uint8_t*)0x7fff001fef9c = t712;
    *(uint8_t*)0x7fff001fef9b = t713;
    *(uint8_t*)0x7fff001fef9a = t714;
    *(uint8_t*)0x7fff001fef99 = t715;
    *(uint64_t*)0x7fff001fef98 = v8977;

    // 0x140a07dfe: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t716;
    *(uint8_t*)0x7fff001fefb6 = t717;
    *(uint8_t*)0x7fff001fefb5 = t718;
    *(uint8_t*)0x7fff001fefb4 = t719;
    *(uint8_t*)0x7fff001fefb3 = t720;
    *(uint8_t*)0x7fff001fefb2 = t721;
    *(uint8_t*)0x7fff001fefb1 = t722;
    *(uint64_t*)0x7fff001fefb0 = v9127;

    // 0x140a07e52: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t723;
    *(uint8_t*)0x7fff001fefde = t724;
    *(uint8_t*)0x7fff001fefdd = t725;
    *(uint8_t*)0x7fff001fefdc = t726;
    *(uint8_t*)0x7fff001fefdb = t727;
    *(uint8_t*)0x7fff001fefda = t728;
    *(uint8_t*)0x7fff001fefd9 = t729;
    *(uint64_t*)0x7fff001fefd8 = v9212;

    // 0x1403a096d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1403a0972;

    // 0x1403a097a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x1403a097e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t730;
    *(uint8_t*)0x7fff001feff6 = t731;
    *(uint8_t*)0x7fff001feff5 = t732;
    *(uint8_t*)0x7fff001feff4 = t733;
    *(uint8_t*)0x7fff001feff3 = t734;
    *(uint8_t*)0x7fff001feff2 = t735;
    *(uint8_t*)0x7fff001feff1 = t736;
    *(uint64_t*)0x7fff001feff0 = v9491;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t737;
    *(uint8_t*)0x7fff001fefee = t738;
    *(uint8_t*)0x7fff001fefed = t739;
    *(uint8_t*)0x7fff001fefec = t740;
    *(uint8_t*)0x7fff001fefeb = t741;
    *(uint8_t*)0x7fff001fefea = t742;
    *(uint8_t*)0x7fff001fefe9 = t743;
    *(uint64_t*)0x7fff001fefe8 = v9499;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t744;
    *(uint8_t*)0x7fff001fefe6 = t745;
    *(uint8_t*)0x7fff001fefe5 = t746;
    *(uint8_t*)0x7fff001fefe4 = t747;
    *(uint8_t*)0x7fff001fefe3 = t748;
    *(uint8_t*)0x7fff001fefe2 = t749;
    *(uint8_t*)0x7fff001fefe1 = t750;
    *(uint64_t*)0x7fff001fefe0 = v9531;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t751;
    *(uint8_t*)0x7fff001fefde = t752;
    *(uint8_t*)0x7fff001fefdd = t753;
    *(uint8_t*)0x7fff001fefdc = t754;
    *(uint8_t*)0x7fff001fefdb = t755;
    *(uint8_t*)0x7fff001fefda = t756;
    *(uint8_t*)0x7fff001fefd9 = t757;
    *(uint64_t*)0x7fff001fefd8 = v9529;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;
```
