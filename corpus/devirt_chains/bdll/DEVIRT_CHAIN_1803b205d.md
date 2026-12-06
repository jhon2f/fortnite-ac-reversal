# Devirtualized pseudocode — chain bdll_1803b205d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b205d` |
| seed | `0x741cd424f973c633` |
| insns_emulated | `3327` |
| expected_insns | `3266` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803dfaf3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2936 |
| raw mem_writes | 3182 |
| stmts after lifting | 6118 |
| constant-only writes before fold | 3793 |
| constant-only writes after fold  | 3793 |
| byte-stores coalesced | 327 |
| stmts killed by DCE | 2654 |
| CSE duplicate RHS avoided | 21 |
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
   rsp = 0x7fff001ff230
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2820 - v2818)
    t2 = (v2822 + v2811)
    t3 = (v2838 + v2830)
    t4 = (v3214 - v3174)
    t5 = (v3174 + v2818)
    t6 = (v3495 + v2792)
    t7 = (v3678 - v3513)
    t8 = (v3680 + v2818)
    t9 = (v3680 + v3823)
   t10 = (v3842 - v3896)
   t11 = (v3925 >> 0x34)
   t12 = (v4043 >> 0x1a)
   t13 = zext<?>(v4054)
   t14 = zext<?>(v4057)
   t15 = zext<?>(v4065)
   t16 = zext<?>(v4068)
   t17 = zext<?>(v4076)
   t18 = zext<?>(v4085)
   t19 = zext<?>(v4120)
   t20 = zext<?>(v4131)
   t21 = concat(0x0, ((v4199 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v4203)
   t23 = concat(0x0, ((v4224 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v4228)
   t25 = zext<?>(v4236)
   t26 = (v4264 + v3299)
   t27 = (v4266 + v4257)
   t28 = (v4274 >> 0x3f)
   t29 = zext<?>(v4289)
   t30 = concat(extract<63:8>(v4290), extract<7:0>(v4282))
   t31 = zext<?>(v4315)
   t32 = zext<?>(v4323)
   t33 = concat(extract<63:8>(v4282), (extract<7:0>(v4282) ^ extract<7:0>(v4323)))
   t34 = concat(extract<63:8>(v4282), ((extract<7:0>(v4282) ^ extract<7:0>(v4323)) & extract<7:0>(v4282)))
   t35 = concat(extract<63:8>(v4282), (((extract<7:0>(v4282) ^ extract<7:0>(v4323)) & extract<7:0>(v4282)) ^ extract<7:0>(v4323)))
   t36 = (v4352 - v4354)
   t37 = (v4356 + v3852)
   t38 = zext<?>(v4373)
   t39 = (v3888 * v4374)
   t40 = (v4391 + v4387)
   t41 = (v4364 - v4401)
   t42 = (v4393 + v4411)
   t43 = (v4401 + v4354)
   t44 = (v4969 ^ v4965)
   t45 = (v4971 * v4965)
   t46 = (v4982 >> 0x3c)
   t47 = (v4991 >> 0x20)
   t48 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t49 = (v5000 ^ v4978)
   t50 = (v5015 * v4965)
   t51 = (v5028 ^ v5026)
   t52 = (v5030 * v5026)
   t53 = (v5041 >> 0x3c)
   t54 = (v5050 >> 0x20)
   t55 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
   t56 = (v5059 ^ v5037)
   t57 = (v5066 * v5026)
   t58 = (v5073 ^ v5022)
   t59 = (v5084 ^ v5077)
   t60 = (v5095 ^ v5093)
   t61 = (v5097 * v5093)
   t62 = (v5108 >> 0x3c)
   t63 = (v5117 >> 0x20)
   t64 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
   t65 = (v5126 ^ v5104)
   t66 = (v5133 * v5093)
   t67 = (v5140 ^ v5022)
   t68 = (v5153 ^ v5151)
   t69 = (v5155 * v5151)
   t70 = (v5166 >> 0x3c)
   t71 = (v5175 >> 0x20)
   t72 = (v5177 >> (zext<64>(extract<7:0>(v5168)) & 0x3f))
   t73 = (v5191 ^ v5144)
   t74 = (v5193 | v5086)
   t75 = (v5184 ^ v5162)
   t76 = (v5207 * v5151)
   t77 = (v5214 ^ v5022)
   t78 = (v5225 ^ v5218)
   t79 = (v5227 | v5200)
   t80 = concat(0x0, ((v5286 == 1) ? 0x1 : 0x0))
   t81 = (v5294 ^ v5292)
   t82 = (v5296 * v5292)
   t83 = (v5307 >> 0x3c)
   t84 = (v5316 >> 0x20)
   t85 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t86 = (v5325 ^ v5303)
   t87 = (v5352 * v5292)
   t88 = (v5359 ^ v5022)
   t89 = (v5452 + v5391)
   t90 = concat(extract<63:8>(v5871), 0x0)
   t91 = (v6000 - v5992)
   t92 = (v6002 + v6010)
   t93 = (v6075 - v6069)
   t94 = (v6083 + v6010)
   t95 = (v6012 - v6069)
   t96 = (v6069 + v5992)
   t97 = (v6137 + v6129)
   t98 = (v6190 - v5990)
   t99 = (v6192 - v6183)
  t100 = (v6210 + v6208)
  t101 = (v6263 + v6249)
  t102 = (v6336 * v6338)
  t103 = (v6356 * v6358)
  t104 = (v6493 * v6485)
  t105 = (v6495 - v6515)
  t106 = (v6543 + v6535)
  t107 = (v7396 + v5363)
  t108 = (v7434 + v7426)
  t109 = (v8735 + v8170)
  t110 = (v8737 + v8728)
  t111 = (v8767 - v8719)
  t112 = (v8745 - v8248)
  t113 = (v9355 ^ v9351)
  t114 = (v9357 * v9351)
  t115 = (v9368 >> 0x3c)
  t116 = (v9377 >> 0x20)
  t117 = (v9379 >> (zext<64>(extract<7:0>(v9370)) & 0x3f))
  t118 = (v9395 ^ v9393)
  t119 = (v9397 * v9393)
  t120 = (v9408 >> 0x3c)
  t121 = (v9417 >> 0x20)
  t122 = (v9419 >> (zext<64>(extract<7:0>(v9410)) & 0x3f))
  t123 = (v9386 ^ v9364)
  t124 = (v9433 * v9351)
  t125 = (v9426 ^ v9404)
  t126 = (v9444 * v9393)
  t127 = (v9451 ^ v9440)
  t128 = (v9462 ^ v9455)
  t129 = (v9473 ^ v9471)
  t130 = (v9475 * v9471)
  t131 = (v9486 >> 0x3c)
  t132 = (v9495 >> 0x20)
  t133 = (v9497 >> (zext<64>(extract<7:0>(v9488)) & 0x3f))
  t134 = (v9504 ^ v9482)
  t135 = (v9511 * v9471)
  t136 = (v9518 ^ v9440)
  t137 = (v9529 ^ v9522)
  t138 = (v9531 | v9464)
  t139 = concat(extract<63:8>(v9464), ((v9589 == 1) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v9464), 0x0)
  t141 = (v9602 ^ v9600)
  t142 = (v9604 * v9600)
  t143 = (v9615 >> 0x3c)
  t144 = (v9624 >> 0x20)
  t145 = (v9626 >> (zext<64>(extract<7:0>(v9617)) & 0x3f))
  t146 = (v9633 ^ v9611)
  t147 = (v9640 * v9600)
  t148 = (v9647 ^ v9440)
  t149 = concat(0x0, ((v9666 == 1) ? 0x1 : 0x0))
  t150 = (v9696 ^ v9694)
  t151 = (v9698 * v9694)
  t152 = (v9709 >> 0x3c)
  t153 = (v9718 >> 0x20)
  t154 = (v9720 >> (zext<64>(extract<7:0>(v9711)) & 0x3f))
  t155 = (v9727 ^ v9705)
  t156 = (v9734 * v9694)
  t157 = (v9741 ^ v9440)
  t158 = (v9846 + v9794)
  t159 = (v11020 - v11018)
  t160 = (v11099 + v11018)
  t161 = (v11166 - v11159)
  t162 = (v11176 + v11168)
  t163 = (v11186 + v11192)
  t164 = (v11669 + v9745)
  t165 = (v11671 + v11661)
  t166 = zext<?>(v12423)
  t167 = zext<?>(v12484)
  t168 = zext<?>(v12545)
  t169 = zext<?>(v12576)
  t170 = zext<?>(v12697)
  t171 = (v14308 & v14304)
  t172 = zext<?>(v14317)
  t173 = zext<?>(v14320)
  t174 = (v14328 >> 0x12)
  t175 = (v14332 & v14304)
  t176 = (v14346 << 0x17)
  t177 = (v14348 | v14321)
  t178 = (v14364 >> 0x25)
  t179 = (v14355 >> 0x1)
  t180 = zext<?>(v14391)
  t181 = zext<?>(v14394)
  t182 = zext<?>(v14402)
  t183 = (v14413 & v14411)
  t184 = (0x40 + v14362)
  t185 = (v14433 & v14411)
  t186 = zext<?>(v14450)
  t187 = (v14451 << 0x25)
  t188 = (v14435 - v13402)
  t189 = (v14466 + v14459)
  t190 = (v15102 >> 0x24)
  t191 = (v15111 & v15082)
  t192 = (v15159 * v14310)
  t193 = (v15165 << 0x12)
  t194 = (v15152 * v15104)
  t195 = zext<?>(v15198)
  t196 = (v15199 * v15073)
  t197 = (v15223 * v14310)
  t198 = (v15192 * v14339)
  t199 = (v15238 * v14339)
  t200 = (v15182 & v15253)
  t201 = (v15184 & v15253)
  t202 = (v15161 >> 0x12)
  t203 = (v15283 * v13499)
  t204 = concat(0x0, (((~(v15303) & ~(v15307)) == 1) ? 0x1 : 0x0))
  t205 = (v15240 + v15206)
  t206 = (v15311 + v15194)
  t207 = (v15319 + v15290)
  t208 = (v15335 + v15269)
  t209 = (v15351 + v15343)
  t210 = (v15327 << 0x12)
  t211 = (v15359 + v15309)
  t212 = (v15382 + v15367)
  t213 = (v15398 << 0x24)
  t214 = (v15400 | v15262)
  t215 = (v15407 + v15414)
  t216 = (v15407 & v15414)
  t217 = (v15416 - v15418)
  t218 = (v15390 >> 0x1)
  t219 = zext<?>(v15444)
  t220 = zext<?>(v15447)
  t221 = zext<?>(v15455)
  t222 = (v15425 & v15464)
  t223 = zext<?>(v15481)
  t224 = (0x48 + v15427)
  t225 = (v15427 & v15464)
  t226 = zext<?>(v15507)
  t227 = (v15490 & v15464)
  t228 = zext<?>(v15533)
  t229 = (v15534 << 0x25)
  t230 = (v15516 - v15549)
  t231 = (v15551 + v15542)
  t232 = (v15508 << 0x25)
  t233 = (v15579 | v15492)
  t234 = (v15715 - v15601)
  t235 = (v16007 - v15717)
  t236 = (v16059 + v15730)
  t237 = (v16178 ^ v16174)
  t238 = (v16180 * v16174)
  t239 = (v16191 >> 0x3c)
  t240 = (v16200 >> 0x20)
  t241 = (v16202 >> (zext<64>(extract<7:0>(v16193)) & 0x3f))
  t242 = (v16209 ^ v16187)
  t243 = (v16228 * v16174)
  t244 = (v16241 ^ v16239)
  t245 = (v16243 * v16239)
  t246 = (v16254 >> 0x3c)
  t247 = (v16263 >> 0x20)
  t248 = (v16265 >> (zext<64>(extract<7:0>(v16256)) & 0x3f))
  t249 = (v16272 ^ v16250)
  t250 = (v16279 * v16239)
  t251 = (v16235 ^ v16286)
  t252 = (v16176 ^ v16297)
  t253 = (v16301 * v16297)
  t254 = (v16312 >> 0x3c)
  t255 = (v16321 >> 0x20)
  t256 = (v16323 >> (zext<64>(extract<7:0>(v16314)) & 0x3f))
  t257 = (v16337 ^ v16290)
  t258 = (v16330 ^ v16308)
  t259 = (v16359 * v16297)
  t260 = (v16366 ^ v16286)
  t261 = (v16379 ^ v16377)
  t262 = (v16383 * v16377)
  t263 = (v16394 >> 0x3c)
  t264 = (v16403 >> 0x20)
  t265 = (v16405 >> (zext<64>(extract<7:0>(v16396)) & 0x3f))
  t266 = (v16419 ^ v16370)
  t267 = (v16412 ^ v16390)
  t268 = (v16441 * v16377)
  t269 = (v16448 ^ v16286)
  t270 = (v16459 ^ v16452)
  t271 = (v16538 | v16346)
  t272 = (v16540 | v16468)
  t273 = concat(0x0, ((v16552 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v16558)
  t275 = (v16581 ^ v16579)
  t276 = (v16583 * v16579)
  t277 = (v16594 >> 0x3c)
  t278 = (v16603 >> 0x20)
  t279 = (v16605 >> (zext<64>(extract<7:0>(v16596)) & 0x3f))
  t280 = (v16612 ^ v16590)
  t281 = (v16619 * v16579)
  t282 = (v16626 ^ v16286)
  t283 = (v16630 - v16637)
  t284 = (v16687 + v16639)
  t285 = (v16689 * v16566)
  t286 = (v16536 + v16726)
  t287 = (v16726 + v16637)
  t288 = (v16730 + v16220)
  t289 = -(v16768)
  t290 = (v16814 - v16806)
  t291 = (v16828 ^ v16824)
  t292 = (v16830 * v16824)
  t293 = (v16841 >> 0x3c)
  t294 = (v16850 >> 0x20)
  t295 = (v16852 >> (zext<64>(extract<7:0>(v16843)) & 0x3f))
  t296 = (v16866 + v16816)
  t297 = (v16859 ^ v16837)
  t298 = (v16876 * v16824)
  t299 = (v16889 ^ v16887)
  t300 = (v16891 * v16887)
  t301 = (v16902 >> 0x3c)
  t302 = (v16911 >> 0x20)
  t303 = (v16913 >> (zext<64>(extract<7:0>(v16904)) & 0x3f))
  t304 = (v16920 ^ v16898)
  t305 = (v16927 * v16887)
  t306 = (v16934 ^ v16883)
  t307 = (v16947 ^ v16945)
  t308 = (v16949 * v16945)
  t309 = (v16960 >> 0x3c)
  t310 = (v16969 >> 0x20)
  t311 = (v16971 >> (zext<64>(extract<7:0>(v16962)) & 0x3f))
  t312 = (v16985 ^ v16938)
  t313 = (v16978 ^ v16956)
  t314 = (v16994 * v16945)
  t315 = (v17001 ^ v16883)
  t316 = (v17012 ^ v17005)
  t317 = (v17014 | v16987)
  t318 = (v17030 ^ v17028)
  t319 = (v17032 * v17028)
  t320 = (v17043 >> 0x3c)
  t321 = (v17052 >> 0x20)
  t322 = (v17054 >> (zext<64>(extract<7:0>(v17045)) & 0x3f))
  t323 = (v17061 ^ v17039)
  t324 = (v17068 * v17028)
  t325 = (v17075 ^ v16883)
  t326 = (v17086 ^ v17079)
  t327 = (v17088 | v17021)
  t328 = concat(0x0, ((v17144 == 1) ? 0x1 : 0x0))
  t329 = (v16826 ^ v17154)
  t330 = (v17156 * v17154)
  t331 = (v17167 >> 0x3c)
  t332 = (v17176 >> 0x20)
  t333 = (v17178 >> (zext<64>(extract<7:0>(v17169)) & 0x3f))
  t334 = (v17185 ^ v17163)
  t335 = (v17201 * v17154)
  t336 = (v17208 ^ v16883)
  t337 = (v17212 - v16806)
  t338 = (v17246 + v17238)
  t339 = (v17377 - v16806)
  t340 = (v17420 + v17412)
  t341 = (v17430 + v16730)
  t342 = (v17470 + v17462)
  t343 = (v17573 | v16504)
  t344 = (v18000 - v17951)
  t345 = (v18010 + v17951)
  t346 = (v18260 - v18253)
  t347 = (v18270 * v18272)
  t348 = (v18297 - v18274)
  t349 = (v18313 + v18305)
  t350 = (v18253 + v18274)
  t351 = (v18262 - v18274)
  t352 = (v18417 * v18409)
  t353 = (v18425 - v18419)
  t354 = (v18409 - v18419)
  t355 = (v18502 | v16339)
  t356 = (v18504 | v16421)
  t357 = concat(extract<63:8>(v18363), ((v18543 == 0) ? 0x1 : 0x0))
  t358 = concat(extract<63:8>(v18363), (((v18543 == 0) ? 0x1 : 0x0) & 0x3a))
  t359 = zext<?>(v18623)
  t360 = (v18642 * v18521)
  t361 = (v18815 | v17575)
  t362 = (v18829 * v18776)
  t363 = (v18835 * v18831)
  t364 = (v18831 * v18841)
  t365 = (v18843 + v18780)
  t366 = (v18855 + v18837)
  t367 = (v18894 + v18877)
  t368 = (v19016 + v19012)
  t369 = (v18822 * v19076)
  t370 = (v19057 + v19084)
  t371 = (v19118 - v19099)
  t372 = (v19128 + v19120)
  t373 = (v19185 * v17575)
  t374 = -(v19193)
  t375 = (v19345 + v19353)
  t376 = (v19371 + v19363)
  t377 = (v19076 - v19084)
  t378 = (v19524 - v19542)
  t379 = (v19568 + v19560)
  t380 = (v19594 + v19586)
  t381 = -(v19696)
  t382 = (v19706 + v19696)
  t383 = (v19969 + v17212)
  t384 = (v20004 + v19996)
  t385 = (v20026 + v20020)
  t386 = (v20046 + v19193)
  t387 = (v20086 + v17497)
  t388 = (v20102 + v20094)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2050)
  t397 = extract<55:48>(v2050)
  t398 = extract<47:40>(v2050)
  t399 = extract<39:32>(v2050)
  t400 = extract<31:24>(v2050)
  t401 = extract<23:16>(v2050)
  t402 = extract<15:8>(v2050)
  t403 = extract<63:56>(v2056)
  t404 = extract<55:48>(v2056)
  t405 = extract<47:40>(v2056)
  t406 = extract<39:32>(v2056)
  t407 = extract<31:24>(v2056)
  t408 = extract<23:16>(v2056)
  t409 = extract<15:8>(v2056)
  t410 = extract<63:56>(v2048)
  t411 = extract<55:48>(v2048)
  t412 = extract<47:40>(v2048)
  t413 = extract<39:32>(v2048)
  t414 = extract<31:24>(v2048)
  t415 = extract<23:16>(v2048)
  t416 = extract<15:8>(v2048)
  t417 = extract<63:56>(v2049)
  t418 = extract<55:48>(v2049)
  t419 = extract<47:40>(v2049)
  t420 = extract<39:32>(v2049)
  t421 = extract<31:24>(v2049)
  t422 = extract<23:16>(v2049)
  t423 = extract<15:8>(v2049)
  t424 = extract<63:56>(v2055)
  t425 = extract<55:48>(v2055)
  t426 = extract<47:40>(v2055)
  t427 = extract<39:32>(v2055)
  t428 = extract<31:24>(v2055)
  t429 = extract<23:16>(v2055)
  t430 = extract<15:8>(v2055)
  t431 = extract<63:56>(v2054)
  t432 = extract<55:48>(v2054)
  t433 = extract<47:40>(v2054)
  t434 = extract<39:32>(v2054)
  t435 = extract<31:24>(v2054)
  t436 = extract<23:16>(v2054)
  t437 = extract<15:8>(v2054)
  t438 = extract<63:56>(v2051)
  t439 = extract<55:48>(v2051)
  t440 = extract<47:40>(v2051)
  t441 = extract<39:32>(v2051)
  t442 = extract<31:24>(v2051)
  t443 = extract<23:16>(v2051)
  t444 = extract<15:8>(v2051)
  t445 = extract<63:56>(v2247)
  t446 = extract<55:48>(v2247)
  t447 = extract<47:40>(v2247)
  t448 = extract<39:32>(v2247)
  t449 = extract<31:24>(v2247)
  t450 = extract<23:16>(v2247)
  t451 = extract<15:8>(v2247)
  t452 = extract<63:56>(v2058)
  t453 = extract<55:48>(v2058)
  t454 = extract<47:40>(v2058)
  t455 = extract<39:32>(v2058)
  t456 = extract<31:24>(v2058)
  t457 = extract<23:16>(v2058)
  t458 = extract<15:8>(v2058)
  t459 = extract<63:56>(v2053)
  t460 = extract<55:48>(v2053)
  t461 = extract<47:40>(v2053)
  t462 = extract<39:32>(v2053)
  t463 = extract<31:24>(v2053)
  t464 = extract<23:16>(v2053)
  t465 = extract<15:8>(v2053)
  t466 = extract<63:56>(v2057)
  t467 = extract<55:48>(v2057)
  t468 = extract<47:40>(v2057)
  t469 = extract<39:32>(v2057)
  t470 = extract<31:24>(v2057)
  t471 = extract<23:16>(v2057)
  t472 = extract<15:8>(v2057)
  t473 = extract<63:56>(v3152)
  t474 = extract<55:48>(v3152)
  t475 = extract<47:40>(v3152)
  t476 = extract<39:32>(v3152)
  t477 = extract<31:24>(v3152)
  t478 = extract<23:16>(v3152)
  t479 = extract<15:8>(v3152)
  t480 = extract<63:56>(v3247)
  t481 = extract<55:48>(v3247)
  t482 = extract<47:40>(v3247)
  t483 = extract<39:32>(v3247)
  t484 = extract<31:24>(v3247)
  t485 = extract<23:16>(v3247)
  t486 = extract<15:8>(v3247)
  t487 = extract<63:56>(v3260)
  t488 = extract<55:48>(v3260)
  t489 = extract<47:40>(v3260)
  t490 = extract<39:32>(v3260)
  t491 = extract<31:24>(v3260)
  t492 = extract<23:16>(v3260)
  t493 = extract<15:8>(v3260)
  t494 = extract<63:56>(v3273)
  t495 = extract<55:48>(v3273)
  t496 = extract<47:40>(v3273)
  t497 = extract<39:32>(v3273)
  t498 = extract<31:24>(v3273)
  t499 = extract<23:16>(v3273)
  t500 = extract<15:8>(v3273)
  t501 = extract<63:56>(v3299)
  t502 = extract<55:48>(v3299)
  t503 = extract<47:40>(v3299)
  t504 = extract<39:32>(v3299)
  t505 = extract<31:24>(v3299)
  t506 = extract<23:16>(v3299)
  t507 = extract<15:8>(v3299)
  t508 = extract<63:56>(v3513)
  t509 = extract<55:48>(v3513)
  t510 = extract<47:40>(v3513)
  t511 = extract<39:32>(v3513)
  t512 = extract<31:24>(v3513)
  t513 = extract<23:16>(v3513)
  t514 = extract<15:8>(v3513)
  t515 = extract<63:56>(v3896)
  t516 = extract<55:48>(v3896)
  t517 = extract<47:40>(v3896)
  t518 = extract<39:32>(v3896)
  t519 = extract<31:24>(v3896)
  t520 = extract<23:16>(v3896)
  t521 = extract<15:8>(v3896)
  t522 = extract<31:0>(v4045)
  t523 = (v4054 & 0x3ffffff)
  t524 = extract<31:0>(v4041)
  t525 = (v4065 & 0x3ffffff)
  t526 = (v4076 & 0x3ffffff)
  t527 = (v4120 & 0x3ffffff)
  t528 = (v4085 - 0x3ffffff)
  t529 = (v4120 + extract<31:0>(v4201))
  t530 = (v4203 & 0x3ffffff)
  t531 = (extract<31:0>(v4226) & extract<31:0>(v4201))
  t532 = (v4228 + extract<31:0>(v3927))
  t533 = extract<31:0>(v4282)
  t534 = (v4236 >> 0xb)
  t535 = (v4315 & 0x1)
  t536 = (((extract<7:0>(v4282) ^ extract<7:0>(v4323)) & extract<7:0>(v4282)) ^ extract<7:0>(v4323))
  t537 = zext<?>(v4372)
  t538 = extract<63:56>(v4374)
  t539 = extract<55:48>(v4374)
  t540 = extract<47:40>(v4374)
  t541 = extract<39:32>(v4374)
  t542 = extract<31:24>(v4373)
  t543 = extract<23:16>(v4373)
  t544 = extract<15:8>(v4373)
  t545 = extract<63:56>(v4449)
  t546 = extract<55:48>(v4449)
  t547 = extract<47:40>(v4449)
  t548 = extract<39:32>(v4449)
  t549 = extract<31:24>(v4449)
  t550 = extract<23:16>(v4449)
  t551 = extract<15:8>(v4449)
  t552 = extract<63:56>(v5363)
  t553 = extract<55:48>(v5363)
  t554 = extract<47:40>(v5363)
  t555 = extract<39:32>(v5363)
  t556 = extract<31:24>(v5363)
  t557 = extract<23:16>(v5363)
  t558 = extract<15:8>(v5363)
  t559 = extract<63:56>(v6160)
  t560 = extract<55:48>(v6160)
  t561 = extract<47:40>(v6160)
  t562 = extract<39:32>(v6160)
  t563 = extract<31:24>(v6160)
  t564 = extract<23:16>(v6160)
  t565 = extract<15:8>(v6160)
  t566 = extract<63:56>(v6271)
  t567 = extract<55:48>(v6271)
  t568 = extract<47:40>(v6271)
  t569 = extract<39:32>(v6271)
  t570 = extract<31:24>(v6271)
  t571 = extract<23:16>(v6271)
  t572 = extract<15:8>(v6271)
  t573 = extract<63:56>(v6942)
  t574 = extract<55:48>(v6942)
  t575 = extract<47:40>(v6942)
  t576 = extract<39:32>(v6942)
  t577 = extract<31:24>(v6942)
  t578 = extract<23:16>(v6942)
  t579 = extract<15:8>(v6942)
  t580 = extract<63:56>(v6955)
  t581 = extract<55:48>(v6955)
  t582 = extract<47:40>(v6955)
  t583 = extract<39:32>(v6955)
  t584 = extract<31:24>(v6955)
  t585 = extract<23:16>(v6955)
  t586 = extract<15:8>(v6955)
  t587 = extract<63:56>(v6348)
  t588 = extract<55:48>(v6348)
  t589 = extract<47:40>(v6348)
  t590 = extract<39:32>(v6348)
  t591 = extract<31:24>(v6348)
  t592 = extract<23:16>(v6348)
  t593 = extract<15:8>(v6348)
  t594 = extract<63:56>(v6368)
  t595 = extract<55:48>(v6368)
  t596 = extract<47:40>(v6368)
  t597 = extract<39:32>(v6368)
  t598 = extract<31:24>(v6368)
  t599 = extract<23:16>(v6368)
  t600 = extract<15:8>(v6368)
  t601 = extract<63:56>(v7671)
  t602 = extract<55:48>(v7671)
  t603 = extract<47:40>(v7671)
  t604 = extract<39:32>(v7671)
  t605 = extract<31:24>(v7671)
  t606 = extract<23:16>(v7671)
  t607 = extract<15:8>(v7671)
  t608 = extract<63:56>(v8053)
  t609 = extract<55:48>(v8053)
  t610 = extract<47:40>(v8053)
  t611 = extract<39:32>(v8053)
  t612 = extract<31:24>(v8053)
  t613 = extract<23:16>(v8053)
  t614 = extract<15:8>(v8053)
  t615 = extract<63:56>(v8066)
  t616 = extract<55:48>(v8066)
  t617 = extract<47:40>(v8066)
  t618 = extract<39:32>(v8066)
  t619 = extract<31:24>(v8066)
  t620 = extract<23:16>(v8066)
  t621 = extract<15:8>(v8066)
  t622 = extract<63:56>(v8092)
  t623 = extract<55:48>(v8092)
  t624 = extract<47:40>(v8092)
  t625 = extract<39:32>(v8092)
  t626 = extract<31:24>(v8092)
  t627 = extract<23:16>(v8092)
  t628 = extract<15:8>(v8092)
  t629 = extract<63:56>(v8105)
  t630 = extract<55:48>(v8105)
  t631 = extract<47:40>(v8105)
  t632 = extract<39:32>(v8105)
  t633 = extract<31:24>(v8105)
  t634 = extract<23:16>(v8105)
  t635 = extract<15:8>(v8105)
  t636 = extract<63:56>(v8118)
  t637 = extract<55:48>(v8118)
  t638 = extract<47:40>(v8118)
  t639 = extract<39:32>(v8118)
  t640 = extract<31:24>(v8118)
  t641 = extract<23:16>(v8118)
  t642 = extract<15:8>(v8118)
  t643 = extract<63:56>(v8157)
  t644 = extract<55:48>(v8157)
  t645 = extract<47:40>(v8157)
  t646 = extract<39:32>(v8157)
  t647 = extract<31:24>(v8157)
  t648 = extract<23:16>(v8157)
  t649 = extract<15:8>(v8157)
  t650 = extract<63:56>(v8170)
  t651 = extract<55:48>(v8170)
  t652 = extract<47:40>(v8170)
  t653 = extract<39:32>(v8170)
  t654 = extract<31:24>(v8170)
  t655 = extract<23:16>(v8170)
  t656 = extract<15:8>(v8170)
  t657 = extract<63:56>(v8183)
  t658 = extract<55:48>(v8183)
  t659 = extract<47:40>(v8183)
  t660 = extract<39:32>(v8183)
  t661 = extract<31:24>(v8183)
  t662 = extract<23:16>(v8183)
  t663 = extract<15:8>(v8183)
  t664 = (v9651 - v9658)
  t665 = extract<63:56>(v9745)
  t666 = extract<55:48>(v9745)
  t667 = extract<47:40>(v9745)
  t668 = extract<39:32>(v9745)
  t669 = extract<31:24>(v9745)
  t670 = extract<23:16>(v9745)
  t671 = extract<15:8>(v9745)
  t672 = extract<63:56>(v11103)
  t673 = extract<55:48>(v11103)
  t674 = extract<47:40>(v11103)
  t675 = extract<39:32>(v11103)
  t676 = extract<31:24>(v11103)
  t677 = extract<23:16>(v11103)
  t678 = extract<15:8>(v11103)
  t679 = extract<63:56>(v11138)
  t680 = extract<55:48>(v11138)
  t681 = extract<47:40>(v11138)
  t682 = extract<39:32>(v11138)
  t683 = extract<31:24>(v11138)
  t684 = extract<23:16>(v11138)
  t685 = extract<15:8>(v11138)
  t686 = extract<63:56>(v11200)
  t687 = extract<55:48>(v11200)
  t688 = extract<47:40>(v11200)
  t689 = extract<39:32>(v11200)
  t690 = extract<31:24>(v11200)
  t691 = extract<23:16>(v11200)
  t692 = extract<15:8>(v11200)
  t693 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v11309, v11310, v11311, v11312, v11313, v11314, v11315, v11316)
  t694 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v6969, v6970, v6971, v6972, v6973, v6974, v6975, v6976)
  t695 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v11209, v11210, v11211, v11212, v11213, v11214, v11215, v11216)
  t696 = concat(v11147, v11148, v11149, v11150, v11151, v11152, v11153, v11154, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t697 = concat(v11112, v11113, v11114, v11115, v11116, v11117, v11118, v11119, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t698 = extract<63:56>(v12003)
  t699 = extract<55:48>(v12003)
  t700 = extract<47:40>(v12003)
  t701 = extract<39:32>(v12003)
  t702 = extract<31:24>(v12003)
  t703 = extract<23:16>(v12003)
  t704 = extract<15:8>(v12003)
  t705 = extract<63:56>(v13460)
  t706 = extract<55:48>(v13460)
  t707 = extract<47:40>(v13460)
  t708 = extract<39:32>(v13460)
  t709 = extract<31:24>(v13460)
  t710 = extract<23:16>(v13460)
  t711 = extract<15:8>(v13460)
  t712 = extract<63:56>(v13486)
  t713 = extract<55:48>(v13486)
  t714 = extract<47:40>(v13486)
  t715 = extract<39:32>(v13486)
  t716 = extract<31:24>(v13486)
  t717 = extract<23:16>(v13486)
  t718 = extract<15:8>(v13486)
  t719 = extract<63:56>(v13499)
  t720 = extract<55:48>(v13499)
  t721 = extract<47:40>(v13499)
  t722 = extract<39:32>(v13499)
  t723 = extract<31:24>(v13499)
  t724 = extract<23:16>(v13499)
  t725 = extract<15:8>(v13499)
  t726 = extract<63:56>(v13512)
  t727 = extract<55:48>(v13512)
  t728 = extract<47:40>(v13512)
  t729 = extract<39:32>(v13512)
  t730 = extract<31:24>(v13512)
  t731 = extract<23:16>(v13512)
  t732 = extract<15:8>(v13512)
  t733 = extract<63:56>(v13538)
  t734 = extract<55:48>(v13538)
  t735 = extract<47:40>(v13538)
  t736 = extract<39:32>(v13538)
  t737 = extract<31:24>(v13538)
  t738 = extract<23:16>(v13538)
  t739 = extract<15:8>(v13538)
  t740 = extract<31:0>(v14310)
  t741 = (v14317 << 0x5)
  t742 = extract<63:56>(v14366)
  t743 = extract<55:48>(v14366)
  t744 = extract<47:40>(v14366)
  t745 = extract<39:32>(v14366)
  t746 = extract<31:24>(v14366)
  t747 = extract<23:16>(v14366)
  t748 = extract<15:8>(v14366)
  t749 = extract<31:0>((v14384 + v14366))
  t750 = (extract<31:0>(v14384) & extract<31:0>(v14366))
  t751 = (v14391 - v14394)
  t752 = extract<63:56>(v14415)
  t753 = extract<55:48>(v14415)
  t754 = extract<47:40>(v14415)
  t755 = extract<39:32>(v14415)
  t756 = extract<31:24>(v14415)
  t757 = extract<23:16>(v14415)
  t758 = extract<15:8>(v14415)
  t759 = (v14435 - 0x40)
  t760 = (v14402 + zext<?>(v14444))
  t761 = (extract<31:0>(v15104) >> 0x12)
  t762 = -(v15255)
  t763 = extract<31:0>((v15435 + v15442))
  t764 = (extract<31:0>(v15435) & extract<31:0>(v15442))
  t765 = (v15444 - v15447)
  t766 = (v15466 - v14415)
  t767 = (v15455 + zext<?>(v15475))
  t768 = (v15466 - v15492)
  t769 = (v15481 - zext<?>(v15501))
  t770 = (v15516 - 0x48)
  t771 = (v15507 + zext<?>(v15525))
  t772 = extract<63:56>(v15593)
  t773 = extract<55:48>(v15593)
  t774 = extract<47:40>(v15593)
  t775 = extract<39:32>(v15593)
  t776 = extract<31:24>(v15593)
  t777 = extract<23:16>(v15593)
  t778 = extract<15:8>(v15593)
  t779 = extract<63:56>(v16339)
  t780 = extract<55:48>(v16339)
  t781 = extract<47:40>(v16339)
  t782 = extract<39:32>(v16339)
  t783 = extract<31:24>(v16339)
  t784 = extract<23:16>(v16339)
  t785 = extract<15:8>(v16339)
  t786 = extract<63:56>(v16421)
  t787 = extract<55:48>(v16421)
  t788 = extract<47:40>(v16421)
  t789 = extract<39:32>(v16421)
  t790 = extract<31:24>(v16421)
  t791 = extract<23:16>(v16421)
  t792 = extract<15:8>(v16421)
  t793 = extract<63:56>(v16461)
  t794 = extract<55:48>(v16461)
  t795 = extract<47:40>(v16461)
  t796 = extract<39:32>(v16461)
  t797 = extract<31:24>(v16461)
  t798 = extract<23:16>(v16461)
  t799 = extract<15:8>(v16461)
  t800 = (extract<31:0>(v16556) & 0x1)
  t801 = extract<63:56>(v16559)
  t802 = extract<55:48>(v16559)
  t803 = extract<47:40>(v16559)
  t804 = extract<39:32>(v16559)
  t805 = extract<31:24>(v16558)
  t806 = extract<23:16>(v16558)
  t807 = extract<15:8>(v16558)
  t808 = extract<63:56>(v16730)
  t809 = extract<55:48>(v16730)
  t810 = extract<47:40>(v16730)
  t811 = extract<39:32>(v16730)
  t812 = extract<31:24>(v16730)
  t813 = extract<23:16>(v16730)
  t814 = extract<15:8>(v16730)
  t815 = extract<63:56>(v17212)
  t816 = extract<55:48>(v17212)
  t817 = extract<47:40>(v17212)
  t818 = extract<39:32>(v17212)
  t819 = extract<31:24>(v17212)
  t820 = extract<23:16>(v17212)
  t821 = extract<15:8>(v17212)
  t822 = extract<63:56>(v17497)
  t823 = extract<55:48>(v17497)
  t824 = extract<47:40>(v17497)
  t825 = extract<39:32>(v17497)
  t826 = extract<31:24>(v17497)
  t827 = extract<23:16>(v17497)
  t828 = extract<15:8>(v17497)
  t829 = extract<63:56>(v17575)
  t830 = extract<55:48>(v17575)
  t831 = extract<47:40>(v17575)
  t832 = extract<39:32>(v17575)
  t833 = extract<31:24>(v17575)
  t834 = extract<23:16>(v17575)
  t835 = extract<15:8>(v17575)
  t836 = extract<63:56>(v17658)
  t837 = extract<55:48>(v17658)
  t838 = extract<47:40>(v17658)
  t839 = extract<39:32>(v17658)
  t840 = extract<31:24>(v17658)
  t841 = extract<23:16>(v17658)
  t842 = extract<15:8>(v17658)
  t843 = extract<63:56>(v18547)
  t844 = extract<55:48>(v18547)
  t845 = extract<47:40>(v18547)
  t846 = extract<39:32>(v18547)
  t847 = extract<31:24>(v18547)
  t848 = extract<23:16>(v18547)
  t849 = extract<15:8>(v18547)
  t850 = extract<63:56>(v18014)
  t851 = extract<55:48>(v18014)
  t852 = extract<47:40>(v18014)
  t853 = extract<39:32>(v18014)
  t854 = extract<31:24>(v18014)
  t855 = extract<23:16>(v18014)
  t856 = extract<15:8>(v18014)
  t857 = extract<63:56>(v18363)
  t858 = extract<55:48>(v18363)
  t859 = extract<47:40>(v18363)
  t860 = extract<39:32>(v18363)
  t861 = extract<31:24>(v18363)
  t862 = extract<23:16>(v18363)
  t863 = extract<15:8>(v18363)
  t864 = extract<63:56>(v18500)
  t865 = extract<55:48>(v18500)
  t866 = extract<47:40>(v18500)
  t867 = extract<39:32>(v18500)
  t868 = extract<31:24>(v18500)
  t869 = extract<23:16>(v18500)
  t870 = extract<15:8>(v18500)
  t871 = (((v18543 == 0) ? 0x1 : 0x0) & 0x3a)
  t872 = zext<?>(v18622)
  t873 = extract<63:56>(v18653)
  t874 = extract<55:48>(v18653)
  t875 = extract<47:40>(v18653)
  t876 = extract<39:32>(v18653)
  t877 = extract<31:24>(v18653)
  t878 = extract<23:16>(v18653)
  t879 = extract<15:8>(v18653)
  t880 = extract<63:56>(v18711)
  t881 = extract<55:48>(v18711)
  t882 = extract<47:40>(v18711)
  t883 = extract<39:32>(v18711)
  t884 = extract<31:24>(v18711)
  t885 = extract<23:16>(v18711)
  t886 = extract<15:8>(v18711)
  t887 = extract<63:56>(v19036)
  t888 = extract<55:48>(v19036)
  t889 = extract<47:40>(v19036)
  t890 = extract<39:32>(v19036)
  t891 = extract<31:24>(v19036)
  t892 = extract<23:16>(v19036)
  t893 = extract<15:8>(v19036)
  t894 = extract<63:56>(v19084)
  t895 = extract<55:48>(v19084)
  t896 = extract<47:40>(v19084)
  t897 = extract<39:32>(v19084)
  t898 = extract<31:24>(v19084)
  t899 = extract<23:16>(v19084)
  t900 = extract<15:8>(v19084)
  t901 = extract<63:56>(v19099)
  t902 = extract<55:48>(v19099)
  t903 = extract<47:40>(v19099)
  t904 = extract<39:32>(v19099)
  t905 = extract<31:24>(v19099)
  t906 = extract<23:16>(v19099)
  t907 = extract<15:8>(v19099)
  t908 = extract<63:56>(v19610)
  t909 = extract<55:48>(v19610)
  t910 = extract<47:40>(v19610)
  t911 = extract<39:32>(v19610)
  t912 = extract<31:24>(v19610)
  t913 = extract<23:16>(v19610)
  t914 = extract<15:8>(v19610)
  t915 = extract<63:56>(v19710)
  t916 = extract<55:48>(v19710)
  t917 = extract<47:40>(v19710)
  t918 = extract<39:32>(v19710)
  t919 = extract<31:24>(v19710)
  t920 = extract<23:16>(v19710)
  t921 = extract<15:8>(v19710)
  t922 = extract<63:56>(v19977)
  t923 = extract<55:48>(v19977)
  t924 = extract<47:40>(v19977)
  t925 = extract<39:32>(v19977)
  t926 = extract<31:24>(v19977)
  t927 = extract<23:16>(v19977)
  t928 = extract<15:8>(v19977)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810fadd0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18086c164: mov rbp, rsp
    rbp = v2770;

    // 0x18086c16e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x18086c176: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x18086c185: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18086c1a1: mov rdx, rsi
    rdx = v2792;

    // 0x18086c1a4: sub rdx, r13
    rdx = t1;

    // 0x18086c1a7: add rdx, rcx
    rdx = t2;

    // 0x18086c1b4: add rdi, rdx
    rdi = t3;

    // 0x18086c1c4: mov r11, rax
    r11 = v2848;

    // 0x18086c1c7: xor r11, r10
    r11 = v2850;

    // 0x18086c1ce: mov rcx, r11
    rcx = v2861;

    // 0x18086c1d5: mov r9, r11
    r9 = v2861;

    // 0x18086c1e9: mov r14, rax
    r14 = v2848;

    // 0x18086c1ec: xor r14, rbx
    r14 = v2890;

    // 0x18086c1f3: mov rcx, r14
    rcx = v2901;

    // 0x18086c1fa: mov r8, r14
    r8 = v2901;

    // 0x18086c22c: mov r11, rax
    r11 = v2848;

    // 0x18086c22f: xor r11, r9
    r11 = v2968;

    // 0x18086c236: mov rcx, r11
    rcx = v2979;

    // 0x18086c23d: mov rbx, r11
    rbx = v2979;

    // 0x18086c260: or rcx, r10
    rcx = v2961;

    // 0x18086c270: mov r10, rax
    r10 = v2848;

    // 0x18086c273: xor r10, r9
    r10 = v3051;

    // 0x18086c27a: mov rcx, r10
    rcx = v3062;

    // 0x18086c281: mov r11, r10
    r11 = v3062;

    // 0x18086c288: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x18086c299: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18086c2bc: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18086c2cc: imul r8, rdi
    r8 = v2840;

    // 0x18086c2ed: mov rcx, rdi
    rcx = v3208;

    // 0x18086c2f0: mov r10, rdi
    r10 = v3208;

    // 0x18086c2f6: sub rcx, r8
    rcx = t4;

    // 0x18086c2f9: lea rdi, [r8 + r13]
    rdi = t5;

    // 0x18086c308: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18086c314: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x18086c323: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18086c332: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18086c33e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18086c36b: mov r14, r15
    r14 = v2807;

    // 0x18086c38a: mov rbx, rdx
    rbx = v3387;

    // 0x18086c39e: mov rdi, r9
    rdi = v3286;

    // 0x18086c3b8: or rax, r8
    rax = v3325;

    // 0x18086c3c5: mov r11, rax
    r11 = v3446;

    // 0x18086c3c8: xor r11, rdi
    r11 = v3453;

    // 0x18086c3cf: mov rcx, r11
    rcx = v3464;

    // 0x18086c3d6: mov r10, r11
    r10 = v3464;

    // 0x18086c3f4: add r8, rsi
    r8 = t6;

    // 0x18086c40c: mov r11, rax
    r11 = v3446;

    // 0x18086c40f: xor r11, rdi
    r11 = v3543;

    // 0x18086c416: mov rcx, r11
    rcx = v3554;

    // 0x18086c41d: mov r9, r11
    r9 = v3554;

    // 0x18086c43b: mov r11, rax
    r11 = v3446;

    // 0x18086c43e: mov rsi, rax
    rsi = v3446;

    // 0x18086c445: xor r11, rdi
    r11 = v3601;

    // 0x18086c44c: mov rcx, r11
    rcx = v3625;

    // 0x18086c453: mov r12, r11
    r12 = v3625;

    // 0x18086c47f: sub rbx, r8
    rbx = t7;

    // 0x18086c4a5: mov r11, rsi
    r11 = v3605;

    // 0x18086c4a8: xor r11, r10
    r11 = v3724;

    // 0x18086c4af: mov rcx, r11
    rcx = v3735;

    // 0x18086c4b6: mov r12, r11
    r12 = v3735;

    // 0x18086c4f9: lea rax, [rbx + r13]
    rax = t8;

    // 0x18086c4fd: add rbx, rdi
    rbx = t9;

    // 0x18086c525: imul rax, rsi
    rax = v3840;

    // 0x18086c52d: sub rbx, rax
    rbx = t10;

    // 0x18086c535: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3299;

    // 0x18086c539: mov r12, rsi
    r12 = v3923;

    // 0x18086c53c: shr r12, 0x34
    r12 = t11;

    // 0x18086c550: mov rdx, rcx
    rdx = v3825;

    // 0x18086c581: mov rax, rsi
    rax = v3923;

    // 0x18086c584: mov r15, rsi
    r15 = v3923;

    // 0x18086c587: shr r15, 0x1a
    r15 = t12;

    // 0x18086c591: mov edi, r15d
    rdi = t13;

    // 0x18086c594: and edi, r8d
    rdi = t14;

    // 0x18086c597: mov ecx, eax
    rcx = t15;

    // 0x18086c599: and ecx, r8d
    rcx = t16;

    // 0x18086c59c: sub eax, edx
    rax = t17;

    // 0x18086c59e: and eax, r8d
    rax = t18;

    // 0x18086c5ad: add r15d, ecx
    r15 = t19;

    // 0x18086c5b0: mov r13d, r15d
    r13 = t19;

    // 0x18086c5b3: and r13d, r8d
    r13 = t20;

    // 0x18086c5d0: sete cl
    rcx = t21;

    // 0x18086c5d3: add r15d, ecx
    r15 = t22;

    // 0x18086c5df: sete al
    rax = t23;

    // 0x18086c5e2: and eax, ecx
    rax = t24;

    // 0x18086c5e4: add eax, r12d
    rax = t25;

    // 0x18086c5e7: add eax, edi
    rax = t25;

    // 0x18086c5f3: mov r15, qword ptr [rbp - 0x88]
    r15 = v2807;

    // 0x18086c607: add rcx, qword ptr [rbp - 0x20]
    rcx = t26;

    // 0x18086c60b: add rcx, rdx
    rcx = t27;

    // 0x18086c60e: shr rcx, 0x3f
    rcx = t28;

    // 0x18086c612: mov edx, ecx
    rdx = t29;

    // 0x18086c614: xor dl, r11b
    rdx = t30;

    // 0x18086c61a: add r11d, eax
    r11 = t25;

    // 0x18086c61d: shr r11d, 0xb
    r11 = t31;

    // 0x18086c621: and r11d, 1
    r11 = t32;

    // 0x18086c625: xor cl, r11b
    rcx = t33;

    // 0x18086c628: and cl, dl
    rcx = t34;

    // 0x18086c62a: xor cl, r11b
    rcx = t35;

    // 0x18086c62d: mov rax, qword ptr [rbp - 0x18]
    rax = v3286;

    // 0x18086c631: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3513;

    // 0x18086c635: sub rax, rsi
    rax = t36;

    // 0x18086c638: add rax, qword ptr [rbp - 0x68]
    rax = t37;

    // 0x18086c63c: movzx ecx, cl
    rcx = t38;

    // 0x18086c643: imul r14, rcx
    r14 = t39;

    // 0x18086c651: add rcx, r14
    rcx = t40;

    // 0x18086c654: mov rdx, qword ptr [rbp - 8]
    rdx = v3896;

    // 0x18086c658: sub rax, rdx
    rax = t41;

    // 0x18086c65b: sub rax, rbx
    rax = v4403;

    // 0x18086c65e: add rcx, rax
    rcx = t42;

    // 0x18086c661: add rdx, rsi
    rdx = t43;

    // 0x18086c664: add rdx, rbx
    rdx = v4427;

    // 0x18086c667: mov r12, qword ptr [rbp - 0x58]
    r12 = v3387;

    // 0x18086c66f: add rdx, rcx
    rdx = v4435;

    // 0x18086c680: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3446;

    // 0x18086c684: xor rsi, rax
    rsi = v4468;

    // 0x18086c68b: mov rcx, rsi
    rcx = v4479;

    // 0x18086c692: mov rdx, rsi
    rdx = v4479;

    // 0x18086c6bd: mov r11, qword ptr [rbp - 0x50]
    r11 = v3711;

    // 0x18086c6d2: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3325;

    // 0x18086c6d6: mov rdi, rbx
    rdi = v4575;

    // 0x18086c6d9: xor rdi, rsi
    rdi = v4573;

    // 0x18086c6e0: mov rcx, rdi
    rcx = v4586;

    // 0x18086c6e7: mov rdx, rdi
    rdx = v4586;

    // 0x18086c6fb: mov r9, rbx
    r9 = v4575;

    // 0x18086c6fe: xor r9, r8
    r9 = v4615;

    // 0x18086c705: mov rcx, r9
    rcx = v4626;

    // 0x18086c70c: mov r10, r9
    r10 = v4626;

    // 0x18086c73e: mov r8, rbx
    r8 = v4575;

    // 0x18086c741: xor r8, rsi
    r8 = v4693;

    // 0x18086c748: mov rcx, r8
    rcx = v4704;

    // 0x18086c74f: mov r9, r8
    r9 = v4704;

    // 0x18086c787: mov r8, rbx
    r8 = v4575;

    // 0x18086c78a: xor r8, rdi
    r8 = v4780;

    // 0x18086c791: mov rcx, r8
    rcx = v4791;

    // 0x18086c798: mov r9, r8
    r9 = v4791;

    // 0x18086c7c3: mov rdi, rcx
    rdi = v4852;

    // 0x18086c7d4: mov r9, rbx
    r9 = v4575;

    // 0x18086c7d7: xor r9, rsi
    r9 = v4872;

    // 0x18086c7de: mov rcx, r9
    rcx = v4883;

    // 0x18086c7e5: mov r8, r9
    r8 = v4883;

    // 0x18086c7fd: mov rcx, r8
    rcx = v4923;

    // 0x18086c800: sub rcx, rax
    rcx = v4941;

    // 0x18086c81e: mov r13, qword ptr [rbp - 0x38]
    r13 = v3152;

    // 0x18086c822: mov rdi, r13
    rdi = v4967;

    // 0x18086c825: xor rdi, rsi
    rdi = t44;

    // 0x18086c828: imul rdi, rsi
    rdi = t45;

    // 0x18086c82c: mov rcx, rdi
    rcx = v4978;

    // 0x18086c82f: shr rcx, 0x3c
    rcx = t46;

    // 0x18086c833: mov rdx, rdi
    rdx = v4978;

    // 0x18086c836: shr rdx, 0x20
    rdx = t47;

    // 0x18086c83a: shr rdx, cl
    rdx = t48;

    // 0x18086c83d: add r14, rax
    r14 = v4760;

    // 0x18086c840: xor rdx, rdi
    rdx = t49;

    // 0x18086c843: imul rdx, rsi
    rdx = t50;

    // 0x18086c851: mov rsi, r13
    rsi = v4967;

    // 0x18086c854: xor rsi, rax
    rsi = t51;

    // 0x18086c857: imul rsi, rax
    rsi = t52;

    // 0x18086c85b: mov rcx, rsi
    rcx = v5037;

    // 0x18086c85e: shr rcx, 0x3c
    rcx = t53;

    // 0x18086c862: mov rdi, rsi
    rdi = v5037;

    // 0x18086c865: shr rdi, 0x20
    rdi = t54;

    // 0x18086c869: shr rdi, cl
    rdi = t55;

    // 0x18086c86c: xor rdi, rsi
    rdi = t56;

    // 0x18086c86f: imul rdi, rax
    rdi = t57;

    // 0x18086c873: xor rdi, rdx
    rdi = t58;

    // 0x18086c880: xor rax, rdi
    rax = t59;

    // 0x18086c88d: mov r8, r13
    r8 = v4967;

    // 0x18086c890: xor r8, rdi
    r8 = t60;

    // 0x18086c893: imul r8, rdi
    r8 = t61;

    // 0x18086c897: mov rcx, r8
    rcx = v5104;

    // 0x18086c89a: shr rcx, 0x3c
    rcx = t62;

    // 0x18086c89e: mov rsi, r8
    rsi = v5104;

    // 0x18086c8a1: shr rsi, 0x20
    rsi = t63;

    // 0x18086c8a5: shr rsi, cl
    rsi = t64;

    // 0x18086c8a8: xor rsi, r8
    rsi = t65;

    // 0x18086c8ab: imul rsi, rdi
    rsi = t66;

    // 0x18086c8af: xor rsi, rdx
    rsi = t67;

    // 0x18086c8bc: mov r8, r13
    r8 = v4967;

    // 0x18086c8bf: xor r8, rdi
    r8 = t68;

    // 0x18086c8c2: imul r8, rdi
    r8 = t69;

    // 0x18086c8c6: mov rcx, r8
    rcx = v5162;

    // 0x18086c8c9: shr rcx, 0x3c
    rcx = t70;

    // 0x18086c8cd: mov r9, r8
    r9 = v5162;

    // 0x18086c8d0: shr r9, 0x20
    r9 = t71;

    // 0x18086c8d4: shr r9, cl
    r9 = t72;

    // 0x18086c8e1: xor rcx, rsi
    rcx = t73;

    // 0x18086c8e4: or rcx, rax
    rcx = t74;

    // 0x18086c8e7: xor r9, r8
    r9 = t75;

    // 0x18086c8ea: imul r9, rdi
    r9 = t76;

    // 0x18086c8ee: xor r9, rdx
    r9 = t77;

    // 0x18086c8fb: xor rax, r9
    rax = t78;

    // 0x18086c8fe: mov r10, qword ptr [rbp - 0x10]
    r10 = v3195;

    // 0x18086c905: mov rdi, r15
    rdi = v4255;

    // 0x18086c915: sub rbx, r14
    rbx = v5247;

    // 0x18086c926: or rax, rcx
    rax = t79;

    // 0x18086c929: sete sil
    rsi = t80;

    // 0x18086c92d: mov r8, rsi
    r8 = v5288;

    // 0x18086c93a: mov rsi, r13
    rsi = v4967;

    // 0x18086c93d: xor rsi, rax
    rsi = t81;

    // 0x18086c940: imul rsi, rax
    rsi = t82;

    // 0x18086c944: mov rcx, rsi
    rcx = v5303;

    // 0x18086c947: shr rcx, 0x3c
    rcx = t83;

    // 0x18086c94b: mov r9, rsi
    r9 = v5303;

    // 0x18086c94e: shr r9, 0x20
    r9 = t84;

    // 0x18086c952: shr r9, cl
    r9 = t85;

    // 0x18086c958: mov r15, r8
    r15 = v5332;

    // 0x18086c95f: xor r9, rsi
    r9 = t86;

    // 0x18086c962: imul r9, rax
    r9 = t87;

    // 0x18086c966: xor r9, rdx
    r9 = t88;

    // 0x18086c96d: mov rdx, r9
    rdx = v5363;

    // 0x18086c970: sub rdx, r14
    rdx = v5381;

    // 0x18086c973: sub rdx, rbx
    rdx = v5383;

    // 0x18086c992: mov r9, rax
    r9 = v5408;

    // 0x18086c99c: mov rcx, r9
    rcx = v5423;

    // 0x18086c9a3: mov rsi, r9
    rsi = v5423;

    // 0x18086c9b7: add r11, rdx
    r11 = t89;

    // 0x18086c9cb: mov r9, rax
    r9 = v5408;

    // 0x18086c9d5: mov rcx, r9
    rcx = v5484;

    // 0x18086c9dc: mov rdx, r9
    rdx = v5484;

    // 0x18086ca07: mov r8, rax
    r8 = v5408;

    // 0x18086ca11: mov rcx, r8
    rcx = v5551;

    // 0x18086ca18: mov r10, r8
    r10 = v5551;

    // 0x18086ca40: mov rsi, r12
    rsi = v4443;

    // 0x18086ca58: sub r10, rdi
    r10 = v5626;

    // 0x18086ca78: mov r15, rax
    r15 = v5408;

    // 0x18086ca82: mov rcx, r15
    rcx = v5673;

    // 0x18086ca89: mov r12, r15
    r12 = v5673;

    // 0x18086ca9d: mov r15, rsi
    r15 = v5613;

    // 0x18086caba: mov rsi, qword ptr [rbp - 8]
    rsi = v4449;

    // 0x18086cad1: mov r12, rsi
    r12 = v5751;

    // 0x18086cae5: mov rcx, rax
    rcx = v5769;

    // 0x18086caec: mov rsi, rax
    rsi = v5769;

    // 0x18086cb07: mov rax, rsi
    rax = v5809;

    // 0x18086cb0a: sub rax, r14
    rax = v5827;

    // 0x18086cb0d: sub rax, rbx
    rax = v5829;

    // 0x18086cb10: sub rax, r11
    rax = v5837;

    // 0x18086cb13: sub rax, r10
    rax = v5845;

    // 0x18086cb23: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4374;

    // 0x18086cb27: and dl, r15b
    rdx = t90;

    // 0x18086cb2e: add rdi, r10
    rdi = v5649;

    // 0x18086cb31: add rdi, rcx
    rdi = v5880;

    // 0x18086cb3e: sub rax, rdi
    rax = v5900;

    // 0x18086cb41: add r14, qword ptr [rbp - 0x98]
    r14 = v3084;

    // 0x18086cb48: add r14, r13
    r14 = v5910;

    // 0x18086cb4b: add r14, r10
    r14 = v5918;

    // 0x18086cb4e: add r14, rcx
    r14 = v5926;

    // 0x18086cb65: mov r11, rdx
    r11 = v5952;

    // 0x18086cb68: add rcx, rax
    rcx = v5944;

    // 0x18086cb79: mov r10, qword ptr [rbp - 0x88]
    r10 = v2807;

    // 0x18086cb83: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3286;

    // 0x18086cb8a: mov r9, qword ptr [rbp - 0x38]
    r9 = v3152;

    // 0x18086cb8e: sub r9, rax
    r9 = t91;

    // 0x18086cb9b: add r9, rcx
    r9 = t92;

    // 0x18086cb9e: mov r14, qword ptr [rbp - 0x10]
    r14 = v5332;

    // 0x18086cba2: or r14, qword ptr [rbp - 0x40]
    r14 = v5257;

    // 0x18086cbaa: mov r15, qword ptr [rbp - 0x28]
    r15 = v4852;

    // 0x18086cbae: or r14, r15
    r14 = v6040;

    // 0x18086cbb1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3827;

    // 0x18086cbb8: or rdx, r14
    rdx = v6049;

    // 0x18086cbc2: imul rdx, r9
    rdx = v6012;

    // 0x18086cbc6: mov rsi, r8
    rsi = v5743;

    // 0x18086cbcc: sub rsi, rdx
    rsi = t93;

    // 0x18086cbcf: add rsi, rcx
    rsi = t94;

    // 0x18086cbd2: sub r9, rdx
    r9 = t95;

    // 0x18086cbd5: add rdx, rax
    rdx = t96;

    // 0x18086cbd8: mov r13, qword ptr [rbp - 0x30]
    r13 = v5636;

    // 0x18086cbe0: sub r9, rsi
    r9 = v6099;

    // 0x18086cbe3: add rdx, rsi
    rdx = v6107;

    // 0x18086cbf0: add rax, rdx
    rax = t97;

    // 0x18086cbf3: mov rcx, r11
    rcx = v5958;

    // 0x18086cbf6: or rcx, r12
    rcx = v5758;

    // 0x18086cbfd: add rax, r9
    rax = v6139;

    // 0x18086cc0e: mov rsi, r10
    rsi = v5981;

    // 0x18086cc14: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3247;

    // 0x18086cc18: sub rdx, rdi
    rdx = t98;

    // 0x18086cc1b: sub rdx, rax
    rdx = t99;

    // 0x18086cc1e: mov r9, rdx
    r9 = v6200;

    // 0x18086cc2b: add rdx, r9
    rdx = t100;

    // 0x18086cc30: mov r9, r10
    r9 = v5981;

    // 0x18086cc3b: or rsi, qword ptr [rbp - 0x80]
    rsi = v3357;

    // 0x18086cc3f: or rsi, rcx
    rsi = v6235;

    // 0x18086cc42: imul rsi, rdx
    rsi = v6212;

    // 0x18086cc56: add rcx, rsi
    rcx = t101;

    // 0x18086cc5d: mov rdx, r12
    rdx = v5758;

    // 0x18086cc67: mov rax, r12
    rax = v5758;

    // 0x18086cc6a: mov rcx, r13
    rcx = v6115;

    // 0x18086cc6d: or rax, r13
    rax = v6115;

    // 0x18086cc70: mov rsi, r11
    rsi = v5958;

    // 0x18086cc73: or r11, rax
    r11 = v6307;

    // 0x18086cc76: mov r10, rax
    r10 = v6307;

    // 0x18086cc87: mov rax, qword ptr [rbp - 0xb0]
    rax = v3260;

    // 0x18086cc8e: imul r13, rax
    r13 = t102;

    // 0x18086cc96: add r13, rax
    r13 = v6338;

    // 0x18086cca3: mov rax, qword ptr [rbp - 0xb8]
    rax = v3273;

    // 0x18086ccaa: imul r12, rax
    r12 = t103;

    // 0x18086ccb2: add r12, rax
    r12 = v6358;

    // 0x18086ccb5: mov rax, qword ptr [rbp - 8]
    rax = v6022;

    // 0x18086ccb9: or rax, rcx
    rax = v6305;

    // 0x18086ccbc: or rax, rdx
    rax = v6290;

    // 0x18086ccbf: or rax, r15
    rax = v6040;

    // 0x18086ccc2: or rax, rsi
    rax = v6314;

    // 0x18086ccc5: mov rbx, rsi
    rbx = v6314;

    // 0x18086cccc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4555;

    // 0x18086ccd0: or rax, rdx
    rax = v6419;

    // 0x18086cceb: add rax, rcx
    rax = v6434;

    // 0x18086cd10: or r14, rdx
    r14 = v6419;

    // 0x18086cd13: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3299;

    // 0x18086cd17: lea rdx, [rax + rsi]
    rdx = v6485;

    // 0x18086cd29: imul rdx, rsi
    rdx = t104;

    // 0x18086cd2d: add rax, r8
    rax = v5743;

    // 0x18086cd30: sub rax, r14
    rax = v6499;

    // 0x18086cd33: add r14, rcx
    r14 = v6461;

    // 0x18086cd3a: sub rdx, r14
    rdx = t105;

    // 0x18086cd3d: sub rdx, rax
    rdx = v6527;

    // 0x18086cd4a: add rcx, rdx
    rcx = t106;

    // 0x18086cd4d: add r14, rax
    r14 = v6515;

    // 0x18086cd61: add r15, rcx
    r15 = v6571;

    // 0x18086cd64: mov rax, qword ptr [rbp - 0x48]
    rax = v3312;

    // 0x18086cd7a: add rcx, rax
    rcx = v6583;

    // 0x18086cd8e: add rax, rax
    rax = v6616;

    // 0x18086cd9b: lea rsi, [r8 + rcx]
    rsi = v6631;

    // 0x18086cd9f: mov rdx, rsi
    rdx = v6633;

    // 0x18086cda2: sub rsi, rax
    rsi = v6633;

    // 0x18086cdb2: mov r9, r8
    r9 = v5743;

    // 0x18086cdcb: mov rax, rsi
    rax = v6637;

    // 0x18086cdde: mov r8, r9
    r8 = v6718;

    // 0x18086cded: mov rcx, r8
    rcx = v6735;

    // 0x18086ce01: mov rdx, r10
    rdx = v6767;

    // 0x18086ce19: mov rax, rdi
    rax = v6792;

    // 0x18086ce40: mov r11, rcx
    r11 = v6822;

    // 0x18086ce7e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x18086ce85: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5960;

    // 0x18086ce8c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6160;

    // 0x18086ce94: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6271;

    // 0x18086cead: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6444;

    // 0x18086cec3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6595;

    // 0x18086cece: mov r12, rcx
    r12 = v6927;

    // 0x18086cf12: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2794;

    // 0x18086cf1c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6051;

    // 0x18086cf23: imul rdx, rcx
    rdx = v7137;

    // 0x18086cf27: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3825;

    // 0x18086cf40: add rax, rsi
    rax = v7169;

    // 0x18086cf43: sub rcx, rsi
    rcx = v7175;

    // 0x18086cf46: mov r11, qword ptr [rbp - 0x58]
    r11 = v6314;

    // 0x18086cf4e: add rcx, rax
    rcx = v7183;

    // 0x18086cf74: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3084;

    // 0x18086cf7e: mov r14, qword ptr [rbp - 0x28]
    r14 = v4852;

    // 0x18086cf89: sub rax, rcx
    rax = v7251;

    // 0x18086cf99: mov r9, qword ptr [rbp - 8]
    r9 = v6022;

    // 0x18086cfa1: add rdx, rcx
    rdx = v7247;

    // 0x18086cfa4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5809;

    // 0x18086cfab: sub rcx, rdx
    rcx = v7291;

    // 0x18086cfbb: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5758;

    // 0x18086cfc6: add rax, rdx
    rax = v7283;

    // 0x18086cfd3: sub rcx, rax
    rcx = v7325;

    // 0x18086cfd6: add rax, rdi
    rax = v7235;

    // 0x18086cfea: add rdx, rcx
    rdx = v7345;

    // 0x18086cfff: mov r15, qword ptr [rbp - 0x50]
    r15 = v4555;

    // 0x18086d007: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3111;

    // 0x18086d00e: add rax, rcx
    rax = v7384;

    // 0x18086d011: mov r8, qword ptr [rbp - 0x70]
    r8 = v4923;

    // 0x18086d02a: add rcx, qword ptr [rbp - 0x68]
    rcx = t107;

    // 0x18086d02e: sub rcx, rdx
    rcx = v7418;

    // 0x18086d03b: add rsi, rcx
    rsi = t108;

    // 0x18086d043: mov rcx, r8
    rcx = v7394;

    // 0x18086d049: add rcx, rdx
    rcx = v7450;

    // 0x18086d04c: mov rdx, rcx
    rdx = v7458;

    // 0x18086d05c: add rcx, rsi
    rcx = v7470;

    // 0x18086d07f: add rdx, rcx
    rdx = v7503;

    // 0x18086d086: sub rcx, rdx
    rcx = v7499;

    // 0x18086d093: add rsi, rcx
    rsi = v7525;

    // 0x18086d09a: sub rcx, rsi
    rcx = v7517;

    // 0x18086d0a7: add rdi, rcx
    rdi = v7547;

    // 0x18086d0af: sub rcx, rdi
    rcx = v7539;

    // 0x18086d0bc: add r8, rcx
    r8 = v7569;

    // 0x18086d0c3: sub rcx, r8
    rcx = v7561;

    // 0x18086d0d0: add r9, rcx
    r9 = v7591;

    // 0x18086d0d7: add rax, rdx
    rax = v7386;

    // 0x18086d0da: add rax, rsi
    rax = v7605;

    // 0x18086d0dd: add rax, rdi
    rax = v7613;

    // 0x18086d0e0: add rax, r8
    rax = v7621;

    // 0x18086d0e3: add rax, r9
    rax = v7629;

    // 0x18086d0fd: pop rbp
    rbp = v2057;

    // 0x18115c639: mov rbp, rsp
    rbp = v7676;

    // 0x18115c643: mov r14, qword ptr [r12 + 0xc0]
    r14 = v6990;

    // 0x18115c64b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7357;

    // 0x18115c668: mov r13, r12
    r13 = v7029;

    // 0x18115c675: mov rdx, r8
    rdx = v7704;

    // 0x18115c684: mov rax, r8
    rax = v7704;

    // 0x18115c687: mov r15, r8
    r15 = v7704;

    // 0x18115c6bc: mov r9, rdi
    r9 = v7807;

    // 0x18115c6f9: sub r10, r9
    r10 = v7871;

    // 0x18115c709: add r8, r9
    r8 = v7779;

    // 0x18115c714: add r8, r11
    r8 = v7897;

    // 0x18115c72b: sub rdi, r9
    rdi = v7807;

    // 0x18115c72e: sub rdi, r11
    rdi = v7947;

    // 0x18115c73e: mov r10, qword ptr [r13 + 0x170]
    r10 = v7205;

    // 0x18115c76a: add r10, r11
    r10 = v8013;

    // 0x18115c778: mov r9, qword ptr [r13]
    r9 = v6929;

    // 0x18115c780: mov r9, qword ptr [r13 + 8]
    r9 = v2059;

    // 0x18115c788: mov r9, qword ptr [r13 + 0x38]
    r9 = v2050;

    // 0x18115c793: mov r9, qword ptr [r13 + 0x50]
    r9 = v2234;

    // 0x18115c79e: mov r9, qword ptr [r13 + 0x78]
    r9 = v6942;

    // 0x18115c7a9: mov r9, qword ptr [r13 + 0x80]
    r9 = v6955;

    // 0x18115c7b7: mov r9, qword ptr [r13 + 0xb8]
    r9 = v6368;

    // 0x18115c7c5: mov r9, qword ptr [r13 + 0xf0]
    r9 = v6575;

    // 0x18115c7d3: mov r9, qword ptr [r13 + 0xf8]
    r9 = v7016;

    // 0x18115c7e1: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x18115c7ec: mov r11, qword ptr [r13 + 0x138]
    r11 = v2053;

    // 0x18115c7fa: mov r9, qword ptr [r13 + 0x178]
    r9 = v2057;

    // 0x18115c82b: mov rdi, r9
    rdi = v8248;

    // 0x18115c85b: mov rdi, r9
    rdi = v8248;

    // 0x18115c88b: mov rdi, r9
    rdi = v8248;

    // 0x18115c8b4: mov rdi, r9
    rdi = v8248;

    // 0x18115c8e4: mov r8, r9
    r8 = v8248;

    // 0x18115c914: mov rdi, r9
    rdi = v8248;

    // 0x18115c94b: mov rdi, r9
    rdi = v8248;

    // 0x18115c98e: add r8, r11
    r8 = t109;

    // 0x18115c991: add r8, rcx
    r8 = t110;

    // 0x18115c994: mov rcx, r9
    rcx = v8248;

    // 0x18115c99e: mov rdx, r8
    rdx = v8745;

    // 0x18115c9a1: sub rdx, rax
    rdx = t111;

    // 0x18115c9a4: add rax, rcx
    rax = v8719;

    // 0x18115c9a7: sub rdx, rcx
    rdx = v8769;

    // 0x18115c9b6: sub r8, r9
    r8 = t112;

    // 0x18115c9ce: mov rdx, rdi
    rdx = v8808;

    // 0x18115c9d1: mov r8, rdi
    r8 = v8808;

    // 0x18115c9e6: mov rcx, rdx
    rcx = v8883;

    // 0x18115c9ed: or rax, rcx
    rax = v8837;

    // 0x18115c9f0: mov rcx, r8
    rcx = v8846;

    // 0x18115ca1b: or rcx, r8
    rcx = v8949;

    // 0x18115ca2f: mov rdi, r10
    rdi = v8400;

    // 0x18115ca32: xor rdi, rdx
    rdi = v8981;

    // 0x18115ca39: mov rcx, rdi
    rcx = v8992;

    // 0x18115ca40: mov rax, rdi
    rax = v8992;

    // 0x18115ca57: mov r9, r10
    r9 = v8400;

    // 0x18115ca5a: xor r9, r8
    r9 = v9028;

    // 0x18115ca61: mov rcx, r9
    rcx = v9039;

    // 0x18115ca68: mov rdi, r9
    rdi = v9039;

    // 0x18115ca8a: mov r9, r10
    r9 = v8400;

    // 0x18115ca8d: mov r11, r10
    r11 = v8400;

    // 0x18115ca90: xor r9, r8
    r9 = v9090;

    // 0x18115ca97: mov rcx, r9
    rcx = v9103;

    // 0x18115ca9e: mov r10, r9
    r10 = v9103;

    // 0x18115cad6: mov r9, r11
    r9 = v9094;

    // 0x18115cae0: xor r9, rdi
    r9 = v9169;

    // 0x18115cae7: mov rcx, r9
    rcx = v9191;

    // 0x18115caee: mov r10, r9
    r10 = v9191;

    // 0x18115cb22: mov r9, r11
    r9 = v9094;

    // 0x18115cb25: xor r9, r8
    r9 = v9263;

    // 0x18115cb2c: mov rcx, r9
    rcx = v9274;

    // 0x18115cb33: mov r10, r9
    r10 = v9274;

    // 0x18115cb3a: shr r10, cl
    r10 = v9289;

    // 0x18115cb6c: mov r9, qword ptr [rbp - 0x60]
    r9 = v8157;

    // 0x18115cb70: mov rdi, r9
    rdi = v9353;

    // 0x18115cb73: xor rdi, rdx
    rdi = t113;

    // 0x18115cb76: imul rdi, rdx
    rdi = t114;

    // 0x18115cb7a: mov rcx, rdi
    rcx = v9364;

    // 0x18115cb7d: shr rcx, 0x3c
    rcx = t115;

    // 0x18115cb81: mov rax, rdi
    rax = v9364;

    // 0x18115cb84: shr rax, 0x20
    rax = t116;

    // 0x18115cb88: shr rax, cl
    rax = t117;

    // 0x18115cb95: mov r10, r9
    r10 = v9353;

    // 0x18115cb98: xor r10, r8
    r10 = t118;

    // 0x18115cb9b: imul r10, r8
    r10 = t119;

    // 0x18115cb9f: mov rcx, r10
    rcx = v9404;

    // 0x18115cba2: shr rcx, 0x3c
    rcx = t120;

    // 0x18115cba6: mov r11, r10
    r11 = v9404;

    // 0x18115cba9: shr r11, 0x20
    r11 = t121;

    // 0x18115cbad: shr r11, cl
    r11 = t122;

    // 0x18115cbb0: xor rax, rdi
    rax = t123;

    // 0x18115cbb3: imul rax, rdx
    rax = t124;

    // 0x18115cbb7: xor r11, r10
    r11 = t125;

    // 0x18115cbba: imul r11, r8
    r11 = t126;

    // 0x18115cbbe: xor r11, rax
    r11 = t127;

    // 0x18115cbcb: xor rdx, r11
    rdx = t128;

    // 0x18115cbd8: mov r8, r9
    r8 = v9353;

    // 0x18115cbdb: xor r8, rdi
    r8 = t129;

    // 0x18115cbde: imul r8, rdi
    r8 = t130;

    // 0x18115cbe2: mov rcx, r8
    rcx = v9482;

    // 0x18115cbe5: shr rcx, 0x3c
    rcx = t131;

    // 0x18115cbe9: mov r10, r8
    r10 = v9482;

    // 0x18115cbec: shr r10, 0x20
    r10 = t132;

    // 0x18115cbf0: shr r10, cl
    r10 = t133;

    // 0x18115cbf3: xor r10, r8
    r10 = t134;

    // 0x18115cbf6: imul r10, rdi
    r10 = t135;

    // 0x18115cbfa: xor r10, rax
    r10 = t136;

    // 0x18115cc07: xor rcx, r10
    rcx = t137;

    // 0x18115cc0c: mov r13, rbx
    r13 = v7700;

    // 0x18115cc1c: sub r15, r12
    r15 = v9549;

    // 0x18115cc32: or rcx, rdx
    rcx = t138;

    // 0x18115cc35: sete dl
    rdx = t139;

    // 0x18115cc38: and dl, sil
    rdx = t140;

    // 0x18115cc45: mov rdi, r9
    rdi = v9353;

    // 0x18115cc48: xor rdi, rsi
    rdi = t141;

    // 0x18115cc4b: imul rdi, rsi
    rdi = t142;

    // 0x18115cc4f: mov rcx, rdi
    rcx = v9611;

    // 0x18115cc52: shr rcx, 0x3c
    rcx = t143;

    // 0x18115cc56: mov r10, rdi
    r10 = v9611;

    // 0x18115cc59: shr r10, 0x20
    r10 = t144;

    // 0x18115cc5d: shr r10, cl
    r10 = t145;

    // 0x18115cc60: xor r10, rdi
    r10 = t146;

    // 0x18115cc63: imul r10, rsi
    r10 = t147;

    // 0x18115cc67: xor r10, rax
    r10 = t148;

    // 0x18115cc7c: sete sil
    rsi = t149;

    // 0x18115cc85: mov r10, rsi
    r10 = v9674;

    // 0x18115cc96: mov rsi, r9
    rsi = v9353;

    // 0x18115cc99: xor rsi, rdx
    rsi = t150;

    // 0x18115cc9c: imul rsi, rdx
    rsi = t151;

    // 0x18115cca0: mov rcx, rsi
    rcx = v9705;

    // 0x18115cca3: shr rcx, 0x3c
    rcx = t152;

    // 0x18115cca7: mov rdi, rsi
    rdi = v9705;

    // 0x18115ccaa: shr rdi, 0x20
    rdi = t153;

    // 0x18115ccae: shr rdi, cl
    rdi = t154;

    // 0x18115ccb1: xor rdi, rsi
    rdi = t155;

    // 0x18115ccb4: imul rdi, rdx
    rdi = t156;

    // 0x18115ccb8: xor rdi, rax
    rdi = t157;

    // 0x18115ccc2: mov rax, qword ptr [rbp - 0x70]
    rax = v8040;

    // 0x18115ccc6: add rax, r12
    rax = v9763;

    // 0x18115cccd: add r12, r15
    r12 = v9580;

    // 0x18115ccd0: mov rax, rdi
    rax = v9745;

    // 0x18115ccd3: sub rax, r12
    rax = v9792;

    // 0x18115ccd6: mov rbx, r12
    rbx = v9784;

    // 0x18115cce3: mov r8, qword ptr [rbp - 0x30]
    r8 = v7972;

    // 0x18115cce7: mov rdi, r8
    rdi = v9806;

    // 0x18115ccea: xor rdi, rsi
    rdi = v9804;

    // 0x18115ccf1: mov rcx, rdi
    rcx = v9817;

    // 0x18115ccf8: mov rdx, rdi
    rdx = v9817;

    // 0x18115ccff: shr rdx, cl
    rdx = v9832;

    // 0x18115cd0c: add r12, rax
    r12 = t158;

    // 0x18115cd20: mov rdi, r8
    rdi = v9806;

    // 0x18115cd23: mov rax, r8
    rax = v9806;

    // 0x18115cd26: xor rdi, rsi
    rdi = v9867;

    // 0x18115cd2d: mov rcx, rdi
    rcx = v9880;

    // 0x18115cd34: mov r8, rdi
    r8 = v9880;

    // 0x18115cd55: mov r14, rcx
    r14 = v9929;

    // 0x18115cd69: mov rsi, rax
    rsi = v9871;

    // 0x18115cd6c: mov r11, rax
    r11 = v9871;

    // 0x18115cd6f: xor rsi, rdx
    rsi = v9949;

    // 0x18115cd76: mov rcx, rsi
    rcx = v9962;

    // 0x18115cd7d: mov rdi, rsi
    rdi = v9962;

    // 0x18115cd9e: mov rdx, rax
    rdx = v10011;

    // 0x18115cdba: mov rax, qword ptr [rbp - 0x10]
    rax = v7852;

    // 0x18115cdc0: add rbx, r12
    rbx = v10031;

    // 0x18115cdcd: sub r12, rbx
    r12 = v10076;

    // 0x18115cddb: mov rcx, r14
    rcx = v9936;

    // 0x18115cdee: mov r14, r11
    r14 = v9953;

    // 0x18115cdf1: xor r14, rsi
    r14 = v10114;

    // 0x18115cdf8: mov rcx, r14
    rcx = v10125;

    // 0x18115cdff: mov rdi, r14
    rdi = v10125;

    // 0x18115ce2e: mov r9, rax
    r9 = v10206;

    // 0x18115ce3b: mov rax, r11
    rax = v9953;

    // 0x18115ce3e: xor rax, rdi
    rax = v10210;

    // 0x18115ce45: mov rcx, rax
    rcx = v10221;

    // 0x18115ce4c: mov rsi, rax
    rsi = v10221;

    // 0x18115ce5c: mov r10, r9
    r10 = v10252;

    // 0x18115ce74: sub rsi, rbx
    rsi = v10283;

    // 0x18115ce77: sub rsi, r12
    rsi = v10301;

    // 0x18115ce84: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8808;

    // 0x18115ce88: mov r8, rdx
    r8 = v10319;

    // 0x18115ce8b: xor r8, rax
    r8 = v10317;

    // 0x18115ce92: mov rcx, r8
    rcx = v10330;

    // 0x18115ce99: mov rdi, r8
    rdi = v10330;

    // 0x18115cebf: add rcx, rbx
    rcx = v10068;

    // 0x18115cecc: sub rbx, rcx
    rbx = v10394;

    // 0x18115cee0: mov r11, rdx
    r11 = v10319;

    // 0x18115cee3: mov rsi, rdx
    rsi = v10319;

    // 0x18115cee6: xor r11, r8
    r11 = v10415;

    // 0x18115ceed: mov rcx, r11
    rcx = v10428;

    // 0x18115cef4: mov rdx, r11
    rdx = v10428;

    // 0x18115cf12: mov rax, rsi
    rax = v10419;

    // 0x18115cf15: mov r14, rsi
    r14 = v10419;

    // 0x18115cf18: xor rax, r8
    rax = v10475;

    // 0x18115cf1f: mov rcx, rax
    rcx = v10488;

    // 0x18115cf26: mov r11, rax
    r11 = v10488;

    // 0x18115cf54: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7945;

    // 0x18115cf79: mov r11, r14
    r11 = v10479;

    // 0x18115cf7c: mov rdi, r14
    rdi = v10479;

    // 0x18115cf7f: xor r11, r10
    r11 = v10590;

    // 0x18115cf86: mov rcx, r11
    rcx = v10603;

    // 0x18115cf8d: mov r8, r11
    r8 = v10603;

    // 0x18115cf94: shr r8, cl
    r8 = v10618;

    // 0x18115cf9b: mov r14, qword ptr [rbp - 0x20]
    r14 = v8818;

    // 0x18115cf9f: mov r13, qword ptr [rbp - 0xd0]
    r13 = v8963;

    // 0x18115cfd1: mov rsi, rcx
    rsi = v10690;

    // 0x18115cfde: mov r8, rdi
    r8 = v10594;

    // 0x18115cfe1: xor r8, rax
    r8 = v10699;

    // 0x18115cfe8: mov rcx, r8
    rcx = v10710;

    // 0x18115cfef: mov rdi, r8
    rdi = v10710;

    // 0x18115d003: mov rax, rdi
    rax = v10750;

    // 0x18115d006: sub rax, qword ptr [rbp - 0x80]
    rax = v10757;

    // 0x18115d00a: sub rax, r12
    rax = v10759;

    // 0x18115d00d: sub rax, r9
    rax = v10767;

    // 0x18115d010: sub rax, rbx
    rax = v10775;

    // 0x18115d020: add r15, qword ptr [rbp - 0x68]
    r15 = v9765;

    // 0x18115d024: add r15, qword ptr [rbp - 0x98]
    r15 = v10801;

    // 0x18115d02b: add r15, qword ptr [rbp - 0x88]
    r15 = v10809;

    // 0x18115d032: add r15, rbx
    r15 = v10817;

    // 0x18115d042: mov r10, rsi
    r10 = v10697;

    // 0x18115d04d: add r13, rdx
    r13 = v10835;

    // 0x18115d054: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8053;

    // 0x18115d058: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9094;

    // 0x18115d05f: sub rcx, rdx
    rcx = v10879;

    // 0x18115d062: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9674;

    // 0x18115d066: or rsi, qword ptr [rbp - 0x50]
    rsi = v9567;

    // 0x18115d06a: mov rax, rsi
    rax = v10893;

    // 0x18115d071: mov r8, qword ptr [rbp - 0x30]
    r8 = v7972;

    // 0x18115d075: sub r8, rdx
    r8 = v10906;

    // 0x18115d07c: sub r8, rax
    r8 = v10908;

    // 0x18115d07f: sub rcx, rax
    rcx = v10883;

    // 0x18115d082: mov r14, qword ptr [rbp - 0x90]
    r14 = v10252;

    // 0x18115d089: mov rax, r14
    rax = v10934;

    // 0x18115d08c: mov r11, qword ptr [rbp - 0x40]
    r11 = v10086;

    // 0x18115d090: or rax, r11
    rax = v10938;

    // 0x18115d09b: add r9, r8
    r9 = v10958;

    // 0x18115d09e: mov rax, rcx
    rax = v10926;

    // 0x18115d0a1: sub rax, r8
    rax = v10970;

    // 0x18115d0a4: mov rdx, r10
    rdx = v10843;

    // 0x18115d0a7: or rdx, qword ptr [rbp - 0x10]
    rdx = v10564;

    // 0x18115d0af: add rax, r9
    rax = v10962;

    // 0x18115d0b2: mov r8, rax
    r8 = v10993;

    // 0x18115d0b5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10188;

    // 0x18115d0c3: mov r9, qword ptr [rbp - 0x38]
    r9 = v9540;

    // 0x18115d0cc: mov rax, qword ptr [rbp - 0xf0]
    rax = v8118;

    // 0x18115d0d3: mov r15, qword ptr [rbp - 0xf8]
    r15 = v8066;

    // 0x18115d0da: sub r15, rax
    r15 = t159;

    // 0x18115d0eb: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7719;

    // 0x18115d109: or r8, rdx
    r8 = v11086;

    // 0x18115d10c: mov r13, rdx
    r13 = v10982;

    // 0x18115d10f: mov r10, r15
    r10 = v11022;

    // 0x18115d112: imul r10, r8
    r10 = v11097;

    // 0x18115d116: add r10, rax
    r10 = t160;

    // 0x18115d11e: mov r15, qword ptr [rbp - 0x30]
    r15 = v7972;

    // 0x18115d122: mov r10, qword ptr [rbp - 0x110]
    r10 = v8092;

    // 0x18115d129: sub r10, r15
    r10 = v11124;

    // 0x18115d12c: imul r10, r8
    r10 = v11126;

    // 0x18115d130: add r10, r15
    r10 = v11134;

    // 0x18115d145: mov r9, qword ptr [rbp - 0x118]
    r9 = v8105;

    // 0x18115d14c: sub r9, r10
    r9 = t161;

    // 0x18115d159: add rbx, r9
    rbx = t162;

    // 0x18115d15c: imul rbx, r8
    rbx = v11178;

    // 0x18115d16d: add rbx, r9
    rbx = t163;

    // 0x18115d178: mov r10, rax
    r10 = v11018;

    // 0x18115d17b: mov rax, qword ptr [rbp - 0xd8]
    rax = v8674;

    // 0x18115d182: sub r10, rax
    r10 = v11219;

    // 0x18115d185: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10564;

    // 0x18115d189: mov r8, rcx
    r8 = v11231;

    // 0x18115d18c: or r8, r11
    r8 = v10938;

    // 0x18115d18f: or r8, r14
    r8 = v10934;

    // 0x18115d192: mov r11, r14
    r11 = v10934;

    // 0x18115d195: or r8, rsi
    r8 = v10893;

    // 0x18115d198: mov r14, qword ptr [rbp - 0x18]
    r14 = v10697;

    // 0x18115d19c: or r8, r14
    r8 = v11258;

    // 0x18115d1a3: add r10, rax
    r10 = v11221;

    // 0x18115d1c4: add r10, qword ptr [rbp - 0xe0]
    r10 = v7738;

    // 0x18115d1d3: mov rbx, qword ptr [rbp - 0x130]
    rbx = v8131;

    // 0x18115d1da: mov r10, rbx
    r10 = v11319;

    // 0x18115d1dd: mov rax, qword ptr [rbp - 0x128]
    rax = v8264;

    // 0x18115d1e4: sub r10, rax
    r10 = v11321;

    // 0x18115d1eb: sub r9, rax
    r9 = v11192;

    // 0x18115d1ee: sub r9, rsi
    r9 = v11337;

    // 0x18115d1fa: add rsi, r9
    rsi = v11353;

    // 0x18115d1fd: sub r10, rsi
    r10 = v11325;

    // 0x18115d20e: sub rsi, rdx
    rsi = v11377;

    // 0x18115d211: add rdx, r9
    rdx = v11353;

    // 0x18115d214: sub rsi, r9
    rsi = v11381;

    // 0x18115d21b: add rdx, r10
    rdx = v11405;

    // 0x18115d21e: sub rsi, r10
    rsi = v11397;

    // 0x18115d225: add rsi, rdx
    rsi = v11409;

    // 0x18115d230: mov rdx, qword ptr [rbp - 0x140]
    rdx = v8144;

    // 0x18115d237: mov rax, qword ptr [rbp - 0x108]
    rax = v8527;

    // 0x18115d23e: sub rdx, rax
    rdx = v11448;

    // 0x18115d245: add rdx, rax
    rdx = v11450;

    // 0x18115d250: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8157;

    // 0x18115d254: mov rax, qword ptr [rbp - 0x120]
    rax = v8457;

    // 0x18115d25b: sub rdx, rax
    rdx = v11483;

    // 0x18115d262: add rdx, rax
    rdx = v11485;

    // 0x18115d26d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8170;

    // 0x18115d274: mov rax, qword ptr [rbp - 0x100]
    rax = v8595;

    // 0x18115d27b: sub rdx, rax
    rdx = v11518;

    // 0x18115d282: add rdx, rax
    rdx = v11520;

    // 0x18115d293: mov rsi, r15
    rsi = v11122;

    // 0x18115d296: sub rsi, rdx
    rsi = v11557;

    // 0x18115d29d: add rsi, rdx
    rsi = v11553;

    // 0x18115d2a8: mov rdx, qword ptr [rbp - 0x150]
    rdx = v8183;

    // 0x18115d2af: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8332;

    // 0x18115d2b6: sub rdx, rsi
    rdx = v11590;

    // 0x18115d2bd: add rdx, rsi
    rdx = v11592;

    // 0x18115d2c8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8040;

    // 0x18115d2cc: mov rax, qword ptr [rbp - 0x48]
    rax = v8808;

    // 0x18115d2d0: sub rsi, rax
    rsi = v11625;

    // 0x18115d2e0: mov r9, qword ptr [rbp - 0x50]
    r9 = v9567;

    // 0x18115d2e8: add rax, rdx
    rax = v11649;

    // 0x18115d2eb: sub rsi, rdx
    rsi = v11629;

    // 0x18115d2f8: add rdx, qword ptr [rbp - 0xc0]
    rdx = t164;

    // 0x18115d2ff: add rdx, rsi
    rdx = t165;

    // 0x18115d302: mov r8, qword ptr [rbp - 0x58]
    r8 = v9674;

    // 0x18115d30a: add rax, rdx
    rax = v11689;

    // 0x18115d30d: sub rsi, rdx
    rsi = v11661;

    // 0x18115d324: add rax, rdx
    rax = v11719;

    // 0x18115d327: sub rsi, rdx
    rsi = v11723;

    // 0x18115d33b: add rdx, rax
    rdx = v11731;

    // 0x18115d373: mov r10, qword ptr [rbp - 0x158]
    r10 = v8079;

    // 0x18115d393: mov rsi, r9
    rsi = v11647;

    // 0x18115d3a8: mov rax, rsi
    rax = v11851;

    // 0x18115d3b5: add rsi, rax
    rsi = v11857;

    // 0x18115d3bc: sub rax, rsi
    rax = v11855;

    // 0x18115d3c9: add rdi, rax
    rdi = v11879;

    // 0x18115d3d1: sub rax, rdi
    rax = v11871;

    // 0x18115d3de: add r8, rax
    r8 = v11901;

    // 0x18115d3e5: sub rax, r8
    rax = v11893;

    // 0x18115d3f2: add r9, rax
    r9 = v11923;

    // 0x18115d3f9: add rdx, r10
    rdx = v11812;

    // 0x18115d3fc: add rdx, rsi
    rdx = v11937;

    // 0x18115d3ff: add rdx, rdi
    rdx = v11945;

    // 0x18115d402: add rdx, r8
    rdx = v11953;

    // 0x18115d405: add rdx, r9
    rdx = v11961;

    // 0x18115d420: pop rbp
    rbp = v7671;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11791;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11822;

    // 0x180390c4e: mov rsp, r12
    rsp = v11046;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;

    // 0x180390c85: mov r12, rsp
    r12 = v12810;

    // 0x180baa50a: mov rbp, rsp
    rbp = v12902;

    // 0x180baa532: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v12863;

    // 0x180baa56d: mov rsi, rcx
    rsi = v12989;

    // 0x180baa570: mov rbx, rcx
    rbx = v12989;

    // 0x180baa573: xor rsi, rdx
    rsi = v12991;

    // 0x180baa57a: mov rcx, rsi
    rcx = v13004;

    // 0x180baa581: mov rdi, rsi
    rdi = v13004;

    // 0x180baa58e: mov r9, rdi
    r9 = v13033;

    // 0x180baa59b: mov r8, rbx
    r8 = v12995;

    // 0x180baa59e: mov r14, rbx
    r14 = v12995;

    // 0x180baa5a1: xor r8, rdi
    r8 = v13042;

    // 0x180baa5a8: mov rcx, r8
    rcx = v13055;

    // 0x180baa5af: mov rsi, r8
    rsi = v13055;

    // 0x180baa5c7: mov rbx, r9
    rbx = v13084;

    // 0x180baa5d4: mov r8, r14
    r8 = v13046;

    // 0x180baa5db: xor r8, rdi
    r8 = v13108;

    // 0x180baa5e2: mov rcx, r8
    rcx = v13130;

    // 0x180baa5e9: mov r9, r8
    r9 = v13130;

    // 0x180baa625: mov r8, r14
    r8 = v13046;

    // 0x180baa628: xor r8, rdi
    r8 = v13206;

    // 0x180baa62f: mov rcx, r8
    rcx = v13217;

    // 0x180baa636: mov r9, r8
    r9 = v13217;

    // 0x180baa672: or rsi, rdx
    rsi = v13161;

    // 0x180baa689: imul rax, rdi
    rax = v12981;

    // 0x180baa6b0: mov rsi, rdx
    rsi = v13387;

    // 0x180baa6be: mov rdx, r8
    rdx = v13402;

    // 0x180baa6ca: imul rdx, rsi
    rdx = v13414;

    // 0x180baa6ce: mov rcx, qword ptr [r12]
    rcx = v12842;

    // 0x180baa6e2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v11103;

    // 0x180baa6f7: mov rcx, qword ptr [r12 + 0x78]
    rcx = v11138;

    // 0x180baa703: mov rcx, qword ptr [r12 + 0x80]
    rcx = v11200;

    // 0x180baa70f: mov r15, qword ptr [r12 + 0xa0]
    r15 = v6348;

    // 0x180baa72d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180baa7c1: mov rbx, qword ptr [rbp - 0x120]
    rbx = v12924;

    // 0x180baa7c8: mov rdi, rbx
    rdi = v13680;

    // 0x180baa883: mov rsi, rax
    rsi = v13678;

    // 0x180baa8ab: mov rax, qword ptr [rbp - 0x48]
    rax = v13447;

    // 0x180baa8f9: mov rax, rsi
    rax = v13891;

    // 0x180baa8fc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v13551;

    // 0x180baa954: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v13473;

    // 0x180baa99a: mov r9, rax
    r9 = v14021;

    // 0x180baa9ed: mov r11, r10
    r11 = v12950;

    // 0x180baaa0c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13499;

    // 0x180baaa10: mov r13, rcx
    r13 = v14306;

    // 0x180baaa13: and r13, rdx
    r13 = t171;

    // 0x180baaa16: mov eax, r13d
    rax = t172;

    // 0x180baaa19: shl eax, 5
    rax = t173;

    // 0x180baaa1c: mov r15, rcx
    r15 = v14306;

    // 0x180baaa1f: mov r10, rcx
    r10 = v14306;

    // 0x180baaa22: shr r15, 0x12
    r15 = t174;

    // 0x180baaa26: and r15, rdx
    r15 = t175;

    // 0x180baaa29: mov rcx, r15
    rcx = v14339;

    // 0x180baaa2c: shl rcx, 0x17
    rcx = t176;

    // 0x180baaa30: or rcx, rax
    rcx = t177;

    // 0x180baaa33: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13460;

    // 0x180baaa37: mov rsi, rdx
    rsi = v14362;

    // 0x180baaa3a: shr rsi, 0x25
    rsi = t178;

    // 0x180baaa45: shr rcx, 1
    rcx = t179;

    // 0x180baaa48: lea eax, [rcx + rsi]
    rax = t180;

    // 0x180baaa4b: and ecx, esi
    rcx = t181;

    // 0x180baaa4d: sub eax, ecx
    rax = t182;

    // 0x180baaa59: mov rcx, rdx
    rcx = v14362;

    // 0x180baaa5c: and rcx, rsi
    rcx = t183;

    // 0x180baaa63: lea rcx, [rdx + 0x40]
    rcx = t184;

    // 0x180baaa67: and rcx, rsi
    rcx = t185;

    // 0x180baaa6e: adc eax, 0
    rax = t186;

    // 0x180baaa71: shl rax, 0x25
    rax = t187;

    // 0x180baaa75: sub rcx, r8
    rcx = t188;

    // 0x180baaa78: add rcx, rax
    rcx = t189;

    // 0x180baaa84: mov r9, r8
    r9 = v13402;

    // 0x180baaa91: mov rdx, rcx
    rdx = v14486;

    // 0x180baaa94: mov r8, rcx
    r8 = v14486;

    // 0x180baaa9e: mov rcx, rdx
    rcx = v14503;

    // 0x180baaaa5: mov rsi, rdx
    rsi = v14503;

    // 0x180baaab6: mov rdi, rsi
    rdi = v14539;

    // 0x180baaac3: mov rdx, r8
    rdx = v14494;

    // 0x180baaacd: mov rcx, rdx
    rcx = v14556;

    // 0x180baaad4: mov rsi, rdx
    rsi = v14556;

    // 0x180baaaf6: mov r9, rdi
    r9 = v14543;

    // 0x180baab23: mov rdx, r8
    rdx = v14494;

    // 0x180baab2d: mov rcx, rdx
    rcx = v14678;

    // 0x180baab34: mov rsi, rdx
    rsi = v14678;

    // 0x180baab71: mov rsi, r8
    rsi = v14494;

    // 0x180baab7b: mov rcx, rsi
    rcx = v14786;

    // 0x180baab82: mov rdi, rsi
    rdi = v14786;

    // 0x180baabc6: mov rdi, r8
    rdi = v14494;

    // 0x180baabcd: mov rdx, r8
    rdx = v14494;

    // 0x180baabd7: mov rcx, rdx
    rcx = v14917;

    // 0x180baabde: mov rsi, rdx
    rsi = v14917;

    // 0x180baabfc: mov rcx, rdi
    rcx = v14962;

    // 0x180baac03: mov r8, rdi
    r8 = v14962;

    // 0x180baac4c: mov r8, rdx
    r8 = v15035;

    // 0x180baac52: mov r11, r8
    r11 = v15073;

    // 0x180baac64: mov r12, r10
    r12 = v14330;

    // 0x180baac67: shr r12, 0x24
    r12 = t190;

    // 0x180baac6b: mov r10, r12
    r10 = v15104;

    // 0x180baac6e: and r10, rax
    r10 = t191;

    // 0x180baac75: mov rcx, r11
    rcx = v15084;

    // 0x180baac80: mov rdx, rcx
    rdx = v15130;

    // 0x180baac87: mov rdi, r8
    rdi = v15073;

    // 0x180baac91: mov r9, rdi
    r9 = v15152;

    // 0x180baac94: imul r9, r13
    r9 = t192;

    // 0x180baac98: mov rax, r9
    rax = v15161;

    // 0x180baac9b: shl rax, 0x12
    rax = t193;

    // 0x180baac9f: add rax, r11
    rax = v15167;

    // 0x180baaca2: mov rbx, rax
    rbx = v15174;

    // 0x180baaca5: add rax, rdx
    rax = v15174;

    // 0x180baaca8: mov r14, rdi
    r14 = v15152;

    // 0x180baacab: imul rdi, r12
    rdi = t194;

    // 0x180baacaf: shr r12d, 0x12
    r12 = t195;

    // 0x180baacb3: imul r12, r8
    r12 = t196;

    // 0x180baacb7: mov rdx, r8
    rdx = v15073;

    // 0x180baacbe: mov rsi, rdx
    rsi = v15212;

    // 0x180baacca: imul rsi, r13
    rsi = t197;

    // 0x180baacce: imul r14, r15
    r14 = t198;

    // 0x180baacd2: mov r8, rdx
    r8 = v15212;

    // 0x180baacd5: imul r8, r15
    r8 = t199;

    // 0x180baaceb: and rbx, r13
    rbx = t200;

    // 0x180baacee: and rax, r13
    rax = t201;

    // 0x180baacf1: shr r9, 0x12
    r9 = t202;

    // 0x180baacfc: imul rdx, qword ptr [rbp - 0x40]
    rdx = t203;

    // 0x180baad07: seta r13b
    r13 = t204;

    // 0x180baad0b: add r8, r12
    r8 = t205;

    // 0x180baad0e: add r8, rdi
    r8 = t206;

    // 0x180baad11: add r8, rdx
    r8 = t207;

    // 0x180baad14: add r10, r14
    r10 = v15234;

    // 0x180baad17: add r10, r9
    r10 = t208;

    // 0x180baad1a: add rcx, rsi
    rcx = v15230;

    // 0x180baad1d: add rcx, r10
    rcx = t209;

    // 0x180baad20: shl r8, 0x12
    r8 = t210;

    // 0x180baad27: adc rcx, r13
    rcx = t211;

    // 0x180baad2a: add rcx, r8
    rcx = t212;

    // 0x180baad2d: mov rdx, rcx
    rdx = v15390;

    // 0x180baad30: shl rdx, 0x24
    rdx = t213;

    // 0x180baad34: or rdx, rax
    rdx = t214;

    // 0x180baad37: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13460;

    // 0x180baad3b: lea rax, [rdx + rsi]
    rax = t215;

    // 0x180baad3f: and rdx, rsi
    rdx = t216;

    // 0x180baad42: mov rsi, rax
    rsi = v15416;

    // 0x180baad45: sub rax, rdx
    rax = t217;

    // 0x180baad48: shr rcx, 1
    rcx = t218;

    // 0x180baad4b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14366;

    // 0x180baad52: lea edi, [rcx + rdx]
    rdi = t219;

    // 0x180baad55: and ecx, edx
    rcx = t220;

    // 0x180baad57: sub edi, ecx
    rdi = t221;

    // 0x180baad63: and rsi, rdx
    rsi = t222;

    // 0x180baad6a: adc edi, 0
    rdi = t223;

    // 0x180baad6d: lea rcx, [rax + 0x48]
    rcx = t224;

    // 0x180baad71: and rax, rdx
    rax = t225;

    // 0x180baad77: sbb edi, 0
    rdi = t226;

    // 0x180baad7a: and rcx, rdx
    rcx = t227;

    // 0x180baad81: mov edx, edi
    rdx = t226;

    // 0x180baad83: adc edx, 0
    rdx = t228;

    // 0x180baad86: shl rdx, 0x25
    rdx = t229;

    // 0x180baad91: sub rcx, rbx
    rcx = t230;

    // 0x180baad94: add rcx, rdx
    rcx = t231;

    // 0x180baad9b: add rcx, qword ptr [rbp - 0x80]
    rcx = v14598;

    // 0x180baad9f: shl rdi, 0x25
    rdi = t232;

    // 0x180baada3: or rdi, rax
    rdi = t233;

    // 0x180baada6: mov r8, rdi
    r8 = v15586;

    // 0x180baada9: mov r15, qword ptr [rbp - 0xc0]
    r15 = v14182;

    // 0x180baadc9: mov rdx, rcx
    rdx = v15603;

    // 0x180baadcc: mov rdi, rcx
    rdi = v15603;

    // 0x180baadd6: mov rcx, rdx
    rcx = v15618;

    // 0x180baaddd: mov rsi, rdx
    rsi = v15618;

    // 0x180baadea: mov r9, rsi
    r9 = v15647;

    // 0x180baadf7: mov rsi, rdi
    rsi = v15609;

    // 0x180baadfa: mov r10, rdi
    r10 = v15609;

    // 0x180baae04: mov rcx, rsi
    rcx = v15669;

    // 0x180baae0b: mov rdi, rsi
    rdi = v15669;

    // 0x180baae15: mov rcx, r9
    rcx = v15654;

    // 0x180baae23: mov rax, r8
    rax = v15593;

    // 0x180baae26: mov r9, r8
    r9 = v15593;

    // 0x180baae30: sub rax, r11
    rax = t234;

    // 0x180baae33: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14760;

    // 0x180baae41: mov r11, rcx
    r11 = v15700;

    // 0x180baae6a: mov rdi, r10
    rdi = v15660;

    // 0x180baae7b: mov rcx, rdi
    rcx = v15806;

    // 0x180baae82: mov r8, rdi
    r8 = v15806;

    // 0x180baaeb0: mov r12, rsi
    r12 = v15881;

    // 0x180baaec1: mov rdi, r10
    rdi = v15660;

    // 0x180baaecb: mov rcx, rdi
    rcx = v15907;

    // 0x180baaed2: mov r8, rdi
    r8 = v15907;

    // 0x180baaf0d: or rdx, qword ptr [rbp - 0x88]
    rdx = v15740;

    // 0x180baaf14: or rdx, rcx
    rdx = v15993;

    // 0x180baaf17: mov r10, rbx
    r10 = v15549;

    // 0x180baaf1a: sub r10, r9
    r10 = t235;

    // 0x180baaf27: mov r8, qword ptr [rbp - 0x60]
    r8 = v13046;

    // 0x180baaf2b: xor r8, rsi
    r8 = v16017;

    // 0x180baaf32: mov rcx, r8
    rcx = v16028;

    // 0x180baaf39: mov rdi, r8
    rdi = v16028;

    // 0x180baaf43: mov rcx, r10
    rcx = v16009;

    // 0x180baaf46: imul rcx, rdx
    rcx = v16057;

    // 0x180baaf4a: add rcx, rax
    rcx = t236;

    // 0x180baaf4d: mov r12, rcx
    r12 = v16063;

    // 0x180baaf68: mov rcx, rdi
    rcx = v16084;

    // 0x180baaf72: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13334;

    // 0x180baaf79: imul rax, rdx
    rax = v16093;

    // 0x180baaf8d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v13618;

    // 0x180baaf9f: mov r10, rcx
    r10 = v16154;

    // 0x180baafb0: mov r9, qword ptr [rbp - 0x20]
    r9 = v13538;

    // 0x180baafb4: mov r8, r9
    r8 = v16176;

    // 0x180baafb7: xor r8, rdi
    r8 = t237;

    // 0x180baafba: imul r8, rdi
    r8 = t238;

    // 0x180baafbe: mov rcx, r8
    rcx = v16187;

    // 0x180baafc1: shr rcx, 0x3c
    rcx = t239;

    // 0x180baafc5: mov rdx, r8
    rdx = v16187;

    // 0x180baafc8: shr rdx, 0x20
    rdx = t240;

    // 0x180baafcc: shr rdx, cl
    rdx = t241;

    // 0x180baafd3: add r14, rax
    r14 = v16116;

    // 0x180baafd6: xor rdx, r8
    rdx = t242;

    // 0x180baafd9: imul rdx, rdi
    rdx = t243;

    // 0x180baafe7: mov r8, r9
    r8 = v16176;

    // 0x180baafea: xor r8, rdi
    r8 = t244;

    // 0x180baafed: imul r8, rdi
    r8 = t245;

    // 0x180baaff1: mov rcx, r8
    rcx = v16250;

    // 0x180baaff4: shr rcx, 0x3c
    rcx = t246;

    // 0x180baaff8: mov rax, r8
    rax = v16250;

    // 0x180baaffb: shr rax, 0x20
    rax = t247;

    // 0x180baafff: shr rax, cl
    rax = t248;

    // 0x180bab002: xor rax, r8
    rax = t249;

    // 0x180bab005: imul rax, rdi
    rax = t250;

    // 0x180bab009: xor rdx, rax
    rdx = t251;

    // 0x180bab016: mov r10, r9
    r10 = v16176;

    // 0x180bab019: xor r9, r8
    r9 = t252;

    // 0x180bab01c: imul r9, r8
    r9 = t253;

    // 0x180bab020: mov rcx, r9
    rcx = v16308;

    // 0x180bab023: shr rcx, 0x3c
    rcx = t254;

    // 0x180bab027: mov rdi, r9
    rdi = v16308;

    // 0x180bab02a: shr rdi, 0x20
    rdi = t255;

    // 0x180bab02e: shr rdi, cl
    rdi = t256;

    // 0x180bab03b: xor rcx, rdx
    rcx = t257;

    // 0x180bab03e: mov rsi, rcx
    rsi = v16339;

    // 0x180bab048: xor rdi, r9
    rdi = t258;

    // 0x180bab04b: imul rdi, r8
    rdi = t259;

    // 0x180bab04f: xor rdi, rax
    rdi = t260;

    // 0x180bab05c: mov r8, r10
    r8 = v16299;

    // 0x180bab05f: mov rbx, r10
    rbx = v16299;

    // 0x180bab062: xor r8, rdx
    r8 = t261;

    // 0x180bab065: imul r8, rdx
    r8 = t262;

    // 0x180bab069: mov rcx, r8
    rcx = v16390;

    // 0x180bab06c: shr rcx, 0x3c
    rcx = t263;

    // 0x180bab070: mov r9, r8
    r9 = v16390;

    // 0x180bab073: shr r9, 0x20
    r9 = t264;

    // 0x180bab077: shr r9, cl
    r9 = t265;

    // 0x180bab084: xor rcx, rdi
    rcx = t266;

    // 0x180bab087: mov r11, rcx
    r11 = v16421;

    // 0x180bab091: xor r9, r8
    r9 = t267;

    // 0x180bab094: imul r9, rdx
    r9 = t268;

    // 0x180bab098: xor r9, rax
    r9 = t269;

    // 0x180bab0a5: xor rcx, r9
    rcx = t270;

    // 0x180bab0a8: mov r8, rcx
    r8 = v16461;

    // 0x180bab0b2: mov rdi, r15
    rdi = v15595;

    // 0x180bab0c0: mov r10, qword ptr [rbp - 0xf8]
    r10 = v12950;

    // 0x180bab0ca: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13387;

    // 0x180bab0e4: imul r9, rcx
    r9 = v16524;

    // 0x180bab0e8: mov r12, r9
    r12 = v16532;

    // 0x180bab0eb: mov rcx, r11
    rcx = v16428;

    // 0x180bab0ee: or rcx, rsi
    rcx = t271;

    // 0x180bab0f1: or rcx, r8
    rcx = t272;

    // 0x180bab0f9: sete cl
    rcx = t273;

    // 0x180bab0fc: and ecx, edx
    rcx = t274;

    // 0x180bab0fe: mov r15, rcx
    r15 = v16559;

    // 0x180bab10f: mov r9, rbx
    r9 = v16381;

    // 0x180bab112: xor r9, r8
    r9 = t275;

    // 0x180bab115: imul r9, r8
    r9 = t276;

    // 0x180bab119: mov rcx, r9
    rcx = v16590;

    // 0x180bab11c: shr rcx, 0x3c
    rcx = t277;

    // 0x180bab120: mov rdx, r9
    rdx = v16590;

    // 0x180bab123: shr rdx, 0x20
    rdx = t278;

    // 0x180bab127: shr rdx, cl
    rdx = t279;

    // 0x180bab12a: xor rdx, r9
    rdx = t280;

    // 0x180bab12d: imul rdx, r8
    rdx = t281;

    // 0x180bab131: xor rdx, rax
    rdx = t282;

    // 0x180bab138: sub rdx, r8
    rdx = t283;

    // 0x180bab145: mov rax, qword ptr [rbp - 0x68]
    rax = v14494;

    // 0x180bab150: mov rcx, rax
    rcx = v16658;

    // 0x180bab157: mov r11, rax
    r11 = v16658;

    // 0x180bab16b: add rsi, rdx
    rsi = t284;

    // 0x180bab17d: imul rsi, r15
    rsi = t285;

    // 0x180bab181: add r12, rsi
    r12 = t286;

    // 0x180bab18b: add rsi, r8
    rsi = t287;

    // 0x180bab190: mov rax, rdi
    rax = v16481;

    // 0x180bab196: lea rdx, [r12 + r14]
    rdx = t288;

    // 0x180bab19a: neg rdx
    rdx = t289;

    // 0x180bab1af: add rsi, rdx
    rsi = v16749;

    // 0x180bab1b2: mov r8, r11
    r8 = v16708;

    // 0x180bab1b5: sub r8, rsi
    r8 = t290;

    // 0x180bab1c2: mov r13, qword ptr [rbp - 0x40]
    r13 = v13499;

    // 0x180bab1c6: mov rbx, r13
    rbx = v16826;

    // 0x180bab1c9: xor rbx, r11
    rbx = t291;

    // 0x180bab1cc: imul rbx, r11
    rbx = t292;

    // 0x180bab1d0: mov rcx, rbx
    rcx = v16837;

    // 0x180bab1d3: shr rcx, 0x3c
    rcx = t293;

    // 0x180bab1d7: mov r10, rbx
    r10 = v16837;

    // 0x180bab1da: shr r10, 0x20
    r10 = t294;

    // 0x180bab1de: shr r10, cl
    r10 = t295;

    // 0x180bab1eb: add rdi, r8
    rdi = t296;

    // 0x180bab1ee: xor r10, rbx
    r10 = t297;

    // 0x180bab1f1: imul r10, r11
    r10 = t298;

    // 0x180bab1ff: mov r11, r13
    r11 = v16826;

    // 0x180bab202: xor r11, r8
    r11 = t299;

    // 0x180bab205: imul r11, r8
    r11 = t300;

    // 0x180bab209: mov rcx, r11
    rcx = v16898;

    // 0x180bab20c: shr rcx, 0x3c
    rcx = t301;

    // 0x180bab210: mov rbx, r11
    rbx = v16898;

    // 0x180bab213: shr rbx, 0x20
    rbx = t302;

    // 0x180bab217: shr rbx, cl
    rbx = t303;

    // 0x180bab21a: xor rbx, r11
    rbx = t304;

    // 0x180bab21d: imul rbx, r8
    rbx = t305;

    // 0x180bab221: xor rbx, r10
    rbx = t306;

    // 0x180bab22e: mov r11, r13
    r11 = v16826;

    // 0x180bab231: xor r11, r8
    r11 = t307;

    // 0x180bab234: imul r11, r8
    r11 = t308;

    // 0x180bab238: mov rcx, r11
    rcx = v16956;

    // 0x180bab23b: shr rcx, 0x3c
    rcx = t309;

    // 0x180bab23f: mov r12, r11
    r12 = v16956;

    // 0x180bab242: shr r12, 0x20
    r12 = t310;

    // 0x180bab246: shr r12, cl
    r12 = t311;

    // 0x180bab253: xor rcx, rbx
    rcx = t312;

    // 0x180bab256: xor r12, r11
    r12 = t313;

    // 0x180bab259: imul r12, r8
    r12 = t314;

    // 0x180bab25d: xor r12, r10
    r12 = t315;

    // 0x180bab26a: xor r8, r12
    r8 = t316;

    // 0x180bab26d: or r8, rcx
    r8 = t317;

    // 0x180bab27a: mov rbx, r13
    rbx = v16826;

    // 0x180bab27d: xor rbx, r11
    rbx = t318;

    // 0x180bab280: imul rbx, r11
    rbx = t319;

    // 0x180bab284: mov rcx, rbx
    rcx = v17039;

    // 0x180bab287: shr rcx, 0x3c
    rcx = t320;

    // 0x180bab28b: mov r12, rbx
    r12 = v17039;

    // 0x180bab28e: shr r12, 0x20
    r12 = t321;

    // 0x180bab292: shr r12, cl
    r12 = t322;

    // 0x180bab295: xor r12, rbx
    r12 = t323;

    // 0x180bab298: imul r12, r11
    r12 = t324;

    // 0x180bab29c: xor r12, r10
    r12 = t325;

    // 0x180bab2a9: xor rcx, r12
    rcx = t326;

    // 0x180bab2ac: mov r12, rax
    r12 = v16759;

    // 0x180bab2cb: or rcx, r8
    rcx = t327;

    // 0x180bab2d5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v16483;

    // 0x180bab2e0: sete r11b
    r11 = t328;

    // 0x180bab2ee: xor r13, rdx
    r13 = t329;

    // 0x180bab2f1: imul r13, rdx
    r13 = t330;

    // 0x180bab2f5: mov rcx, r13
    rcx = v17163;

    // 0x180bab2f8: shr rcx, 0x3c
    rcx = t331;

    // 0x180bab2fc: mov rbx, r13
    rbx = v17163;

    // 0x180bab2ff: shr rbx, 0x20
    rbx = t332;

    // 0x180bab303: shr rbx, cl
    rbx = t333;

    // 0x180bab309: mov r12, r11
    r12 = v17192;

    // 0x180bab30c: xor rbx, r13
    rbx = t334;

    // 0x180bab30f: imul rbx, rdx
    rbx = t335;

    // 0x180bab313: xor rbx, r10
    rbx = t336;

    // 0x180bab31d: sub rbx, rsi
    rbx = t337;

    // 0x180bab320: sub rbx, rdi
    rbx = v17230;

    // 0x180bab32d: add r10, rbx
    r10 = t338;

    // 0x180bab339: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15881;

    // 0x180bab345: mov rax, rcx
    rax = v17274;

    // 0x180bab352: mov rbx, qword ptr [rbp - 0x90]
    rbx = v15660;

    // 0x180bab360: mov rcx, rbx
    rcx = v17294;

    // 0x180bab367: mov r15, rbx
    r15 = v17294;

    // 0x180bab374: mov rdx, rax
    rdx = v17323;

    // 0x180bab385: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15035;

    // 0x180bab38c: mov rax, qword ptr [rbp - 0x60]
    rax = v16708;

    // 0x180bab39a: mov rcx, rax
    rcx = v17358;

    // 0x180bab39d: sub rcx, rsi
    rcx = t339;

    // 0x180bab3a4: mov r11, r12
    r11 = v17199;

    // 0x180bab3ab: sub rcx, rdi
    rcx = v17379;

    // 0x180bab3ae: sub rcx, r10
    rcx = v17404;

    // 0x180bab3bb: add rax, rcx
    rax = t340;

    // 0x180bab3c5: add r14, qword ptr [rbp - 0x150]
    r14 = t341;

    // 0x180bab3cc: add r14, qword ptr [rbp - 0x140]
    r14 = v17438;

    // 0x180bab3d3: add r14, rdi
    r14 = v17446;

    // 0x180bab3d6: add r14, r10
    r14 = v17454;

    // 0x180bab3e3: add rcx, r14
    rcx = t342;

    // 0x180bab3ea: mov r15, rdx
    r15 = v17330;

    // 0x180bab3f1: add rcx, rax
    rcx = v17472;

    // 0x180bab3f8: mov r12, qword ptr [rbp - 0x48]
    r12 = v13447;

    // 0x180bab3fc: mov rax, r12
    rax = v17516;

    // 0x180bab414: or rdx, rcx
    rdx = v17529;

    // 0x180bab41d: or rax, rdx
    rax = v17552;

    // 0x180bab420: mov rsi, qword ptr [rbp - 0x28]
    rsi = v16559;

    // 0x180bab424: or rsi, qword ptr [rbp - 0x158]
    rsi = t343;

    // 0x180bab42f: mov rdi, r12
    rdi = v17516;

    // 0x180bab436: mov rcx, rax
    rcx = v17566;

    // 0x180bab44a: or rcx, rdx
    rcx = v17613;

    // 0x180bab44d: sub r12, rcx
    r12 = v17516;

    // 0x180bab450: mov r9, qword ptr [rbp - 0x38]
    r9 = v16778;

    // 0x180bab454: or r9, qword ptr [rbp - 0x118]
    r9 = v13281;

    // 0x180bab45b: or r9, qword ptr [rbp - 0x50]
    r9 = v13321;

    // 0x180bab45f: or r9, rsi
    r9 = v17575;

    // 0x180bab462: or r9, qword ptr [rbp - 0x80]
    r9 = v17651;

    // 0x180bab46a: mov rsi, r9
    rsi = v17658;

    // 0x180bab471: mov r9, qword ptr [rbp - 0x20]
    r9 = v13538;

    // 0x180bab475: sub r9, rcx
    r9 = v17682;

    // 0x180bab478: add rcx, rsi
    rcx = v17678;

    // 0x180bab47b: sub r9, rsi
    r9 = v17684;

    // 0x180bab47e: sub r12, rsi
    r12 = v17627;

    // 0x180bab481: mov r13, qword ptr [rbp - 0x68]
    r13 = v17110;

    // 0x180bab489: add rcx, r9
    rcx = v17718;

    // 0x180bab48c: mov rbx, r12
    rbx = v17708;

    // 0x180bab48f: sub rbx, r9
    rbx = v17730;

    // 0x180bab492: or r15, r11
    r15 = v17391;

    // 0x180bab499: add rbx, rcx
    rbx = v17722;

    // 0x180bab4aa: mov r9, r8
    r9 = v17150;

    // 0x180bab4b7: mov r11, rcx
    r11 = v17789;

    // 0x180bab4ca: mov r10, r8
    r10 = v17150;

    // 0x180bab502: mov rcx, r10
    rcx = v17903;

    // 0x180bab539: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13648;

    // 0x180bab547: or rcx, qword ptr [rbp - 0x78]
    rcx = v17961;

    // 0x180bab552: or rcx, r15
    rcx = v17975;

    // 0x180bab55c: mov r12, qword ptr [rbp - 0x10]
    r12 = v13460;

    // 0x180bab560: sub r12, r8
    r12 = t344;

    // 0x180bab563: imul r12, rcx
    r12 = v18002;

    // 0x180bab567: add r12, r8
    r12 = t345;

    // 0x180bab56a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v13564;

    // 0x180bab578: mov r9, rcx
    r9 = v18024;

    // 0x180bab57b: sub rcx, rdi
    rcx = v18024;

    // 0x180bab58b: add r8, r8
    r8 = v18045;

    // 0x180bab598: add rsi, rcx
    rsi = v18060;

    // 0x180bab59b: mov rdi, rsi
    rdi = v18062;

    // 0x180bab59e: sub rsi, r8
    rsi = v18062;

    // 0x180bab5d4: mov rax, rcx
    rax = v18121;

    // 0x180bab5fe: mov rax, qword ptr [rbp - 0xb0]
    rax = v13486;

    // 0x180bab605: sub rax, rdx
    rax = t346;

    // 0x180bab608: mov rsi, rax
    rsi = v18262;

    // 0x180bab60b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17658;

    // 0x180bab60f: imul rsi, rcx
    rsi = t347;

    // 0x180bab61d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v12950;

    // 0x180bab631: sub rdi, rsi
    rdi = t348;

    // 0x180bab63e: add r9, rdi
    r9 = t349;

    // 0x180bab641: add rdx, rsi
    rdx = t350;

    // 0x180bab644: sub rax, rsi
    rax = t351;

    // 0x180bab64b: add rdx, r9
    rdx = v18323;

    // 0x180bab64e: sub rax, r9
    rax = v18331;

    // 0x180bab655: add rax, rdx
    rax = v18343;

    // 0x180bab658: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v13618;

    // 0x180bab678: add rsi, rdx
    rsi = v18382;

    // 0x180bab67e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13499;

    // 0x180bab682: sub rsi, r10
    rsi = v18407;

    // 0x180bab685: mov rdx, rcx
    rdx = v18272;

    // 0x180bab688: imul rdx, rsi
    rdx = t352;

    // 0x180bab68c: mov rdi, qword ptr [rbp - 0x108]
    rdi = v15035;

    // 0x180bab693: sub rdi, r10
    rdi = v18423;

    // 0x180bab696: sub rdi, rdx
    rdi = t353;

    // 0x180bab699: sub rsi, rdx
    rsi = t354;

    // 0x180bab69c: add rdx, r10
    rdx = v18419;

    // 0x180bab6a3: add rdx, rdi
    rdx = v18449;

    // 0x180bab6a6: sub rsi, rdi
    rsi = v18441;

    // 0x180bab6b4: add rsi, rdx
    rsi = v18461;

    // 0x180bab6b7: mov r11, rsi
    r11 = v18492;

    // 0x180bab6ba: mov rsi, qword ptr [rbp - 0x160]
    rsi = v16461;

    // 0x180bab6c1: or rsi, qword ptr [rbp - 0x168]
    rsi = t355;

    // 0x180bab6cb: mov rbx, r8
    rbx = v18280;

    // 0x180bab6d0: mov r8, qword ptr [rbp - 0x190]
    r8 = v13512;

    // 0x180bab6d7: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v13605;

    // 0x180bab6de: sub r8, r9
    r8 = v18517;

    // 0x180bab6e8: or rsi, qword ptr [rbp - 0x170]
    rsi = t356;

    // 0x180bab6ef: mov rsi, qword ptr [rbp - 0x110]
    rsi = v12819;

    // 0x180bab6f6: mov r14, qword ptr [rbp - 0x58]
    r14 = v17497;

    // 0x180bab6fd: mov r14, qword ptr [rbp - 0x48]
    r14 = v17751;

    // 0x180bab714: setne al
    rax = t357;

    // 0x180bab717: or al, dil
    rax = t357;

    // 0x180bab71a: and al, dl
    rax = t358;

    // 0x180bab71c: movzx eax, al
    rax = t359;

    // 0x180bab71f: mov r11, qword ptr [rbp - 0x38]
    r11 = v16778;

    // 0x180bab723: or rax, r11
    rax = v18624;

    // 0x180bab726: or rax, r13
    rax = v18628;

    // 0x180bab729: or rax, r15
    rax = v18635;

    // 0x180bab72c: imul rax, r8
    rax = t360;

    // 0x180bab730: add rax, r9
    rax = v18649;

    // 0x180bab73a: mov rax, qword ptr [rbp - 0x198]
    rax = v13525;

    // 0x180bab748: sub rax, r10
    rax = v18672;

    // 0x180bab74b: mov r14, qword ptr [rbp - 0x70]
    r14 = v17199;

    // 0x180bab74f: or rcx, r14
    rcx = v18272;

    // 0x180bab752: or rcx, r13
    rcx = v18695;

    // 0x180bab755: mov r12, qword ptr [rbp - 0x30]
    r12 = v17330;

    // 0x180bab759: or rcx, r12
    rcx = v18702;

    // 0x180bab764: add rax, r10
    rax = v18405;

    // 0x180bab76e: mov rcx, rsi
    rcx = v18545;

    // 0x180bab771: mov rdi, qword ptr [rbp - 0x50]
    rdi = v13321;

    // 0x180bab775: or rdi, qword ptr [rbp - 0x118]
    rdi = v13281;

    // 0x180bab78a: mov r10, qword ptr [rbp - 0x120]
    r10 = v12924;

    // 0x180bab791: mov r9, r10
    r9 = v18776;

    // 0x180bab7a4: or rsi, rdi
    rsi = v18793;

    // 0x180bab7ab: mov r8, qword ptr [rbp - 0xa0]
    r8 = v13334;

    // 0x180bab7b5: or r8, qword ptr [rbp - 0x28]
    r8 = t361;

    // 0x180bab7b9: mov rsi, r8
    rsi = v18822;

    // 0x180bab7bc: imul rsi, r10
    rsi = t362;

    // 0x180bab7c4: imul rdx, rsi
    rdx = t363;

    // 0x180bab7d2: imul rsi, rdi
    rsi = t364;

    // 0x180bab7d6: add rsi, r9
    rsi = t365;

    // 0x180bab7e3: add r9, rdx
    r9 = t366;

    // 0x180bab7ea: add rsi, r9
    rsi = v18847;

    // 0x180bab7ed: sub rdx, r9
    rdx = v18837;

    // 0x180bab7f0: mov r9, r13
    r9 = v17716;

    // 0x180bab7f3: or r9, r14
    r9 = v18693;

    // 0x180bab7fa: add rdi, rdx
    rdi = t367;

    // 0x180bab81f: mov r9, r10
    r9 = v18776;

    // 0x180bab836: add rsi, rdi
    rsi = v18869;

    // 0x180bab839: mov r13, r10
    r13 = v18776;

    // 0x180bab858: sub rdx, rdi
    rdx = v18877;

    // 0x180bab85b: add rdx, r15
    rdx = t368;

    // 0x180bab862: add rdx, rsi
    rdx = v18949;

    // 0x180bab879: mov rax, qword ptr [rbp - 0x98]
    rax = v13551;

    // 0x180bab890: imul r8, r13
    r8 = t369;

    // 0x180bab89b: add rcx, r8
    rcx = t370;

    // 0x180bab8a5: mov rax, qword ptr [rbp - 0x1a8]
    rax = v14186;

    // 0x180bab8ac: sub rax, rcx
    rax = t371;

    // 0x180bab8b9: add r11, rax
    r11 = t372;

    // 0x180bab8bc: mov rax, qword ptr [rbp - 0x10]
    rax = v18151;

    // 0x180bab8c4: add rax, qword ptr [rbp - 0x78]
    rax = v18121;

    // 0x180bab8c8: mov rcx, rax
    rcx = v19147;

    // 0x180bab8cb: mov rax, qword ptr [rbp - 0x50]
    rax = v18756;

    // 0x180bab8cf: or rax, qword ptr [rbp - 0x80]
    rax = v16154;

    // 0x180bab8ef: add r14, r9
    r14 = v19183;

    // 0x180bab8f2: imul r14, qword ptr [rbp - 0x28]
    r14 = t373;

    // 0x180bab8f7: mov rax, qword ptr [rbp - 0xa8]
    rax = v13564;

    // 0x180bab8fe: mov rdx, rcx
    rdx = v19155;

    // 0x180bab905: sub rax, rcx
    rax = v19197;

    // 0x180bab90f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17658;

    // 0x180bab913: mov r15, rcx
    r15 = v19231;

    // 0x180bab91a: mov rax, qword ptr [rbp - 0xb0]
    rax = v13486;

    // 0x180bab921: sub rax, rdx
    rax = v19239;

    // 0x180bab924: sub rax, r15
    rax = v19241;

    // 0x180bab927: mov rsi, qword ptr [rbp - 0x68]
    rsi = v17110;

    // 0x180bab936: mov rax, qword ptr [rbp - 0xe0]
    rax = v12937;

    // 0x180bab93d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v13618;

    // 0x180bab944: sub rax, rbx
    rax = v19274;

    // 0x180bab956: add rbx, rcx
    rbx = v19297;

    // 0x180bab959: mov rax, qword ptr [rbp - 0x20]
    rax = v17903;

    // 0x180bab95d: sub rax, rbx
    rax = v19320;

    // 0x180bab968: sub r9, r14
    r9 = t374;

    // 0x180bab975: lea r12, [r9 + rax]
    r12 = t375;

    // 0x180bab979: mov rax, qword ptr [rbp - 0x38]
    rax = v16778;

    // 0x180bab981: sub r9, r12
    r9 = v19345;

    // 0x180bab98e: add r10, r9
    r10 = t376;

    // 0x180bab995: or rsi, rax
    rsi = v19357;

    // 0x180bab9a2: mov rdi, qword ptr [rbp - 0x90]
    rdi = v15660;

    // 0x180bab9a9: mov rdx, rdi
    rdx = v19394;

    // 0x180bab9b3: mov rcx, rdx
    rcx = v19405;

    // 0x180bab9ba: mov rax, rdx
    rax = v19405;

    // 0x180bab9c8: sub r13, qword ptr [rbp - 0xa0]
    r13 = t377;

    // 0x180bab9e7: mov rcx, rdi
    rcx = v19466;

    // 0x180bab9ee: mov rsi, rdi
    rsi = v19466;

    // 0x180baba1d: sub r13, r11
    r13 = v19438;

    // 0x180baba20: mov r8, qword ptr [rbp - 0x70]
    r8 = v17199;

    // 0x180baba28: mov rdx, qword ptr [rbp - 0x98]
    rdx = v19099;

    // 0x180baba2f: sub rcx, rdx
    rcx = t378;

    // 0x180baba32: sub rcx, r11
    rcx = v19544;

    // 0x180baba35: sub rcx, r13
    rcx = v19552;

    // 0x180baba42: add rax, rcx
    rax = t379;

    // 0x180baba45: add r11, rdx
    r11 = v19542;

    // 0x180baba48: add r11, r13
    r11 = v19578;

    // 0x180baba55: add rcx, r11
    rcx = t380;

    // 0x180baba58: mov r11, qword ptr [rbp - 0x30]
    r11 = v17330;

    // 0x180baba60: add rcx, rax
    rcx = v19596;

    // 0x180baba63: mov rsi, qword ptr [rbp - 0x110]
    rsi = v12819;

    // 0x180baba71: mov rax, qword ptr [rbp - 0x10]
    rax = v19155;

    // 0x180baba75: add rax, r15
    rax = v19235;

    // 0x180baba78: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v19212;

    // 0x180baba7f: sub rcx, r15
    rcx = v19641;

    // 0x180baba82: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v19259;

    // 0x180baba89: add rax, rdx
    rax = v19651;

    // 0x180baba8c: sub rcx, rdx
    rcx = v19643;

    // 0x180baba8f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v17740;

    // 0x180baba9a: add rcx, rax
    rcx = v19653;

    // 0x180babaa4: mov rax, qword ptr [rbp - 0x1b8]
    rax = v13577;

    // 0x180babaab: mov rcx, qword ptr [rbp - 0x188]
    rcx = v15593;

    // 0x180babab2: sub rax, rcx
    rax = t381;

    // 0x180babab5: imul rax, qword ptr [rbp - 0xc8]
    rax = v19698;

    // 0x180bababd: add rax, rcx
    rax = t382;

    // 0x180babac7: mov rax, qword ptr [rbp - 0xe0]
    rax = v19278;

    // 0x180babace: sub rax, qword ptr [rbp - 0x18]
    rax = v19729;

    // 0x180babad2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v19330;

    // 0x180babad6: add rbx, rcx
    rbx = v19739;

    // 0x180babad9: sub rax, rcx
    rax = v19731;

    // 0x180babae0: add rax, rbx
    rax = v19741;

    // 0x180babaf0: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v13592;

    // 0x180babaf7: sub rcx, rax
    rcx = v19782;

    // 0x180babaff: add rcx, rax
    rcx = v19780;

    // 0x180babb09: mov rbx, rsi
    rbx = v19618;

    // 0x180babb0c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18795;

    // 0x180babb10: or rcx, qword ptr [rbp - 0x38]
    rcx = v19817;

    // 0x180babb1e: mov rdi, qword ptr [rbp - 0x178]
    rdi = v16084;

    // 0x180babb2c: lea rax, [rdi + rcx]
    rax = v19828;

    // 0x180babb30: mov r15, rcx
    r15 = v19838;

    // 0x180babb36: mov rcx, rax
    rcx = v19846;

    // 0x180babb39: mov rsi, qword ptr [rbp - 0x128]
    rsi = v13434;

    // 0x180babb54: sub rax, rdx
    rax = v19846;

    // 0x180babb68: mov rax, rdi
    rax = v19828;

    // 0x180babb6e: add rax, r15
    rax = v19908;

    // 0x180babb71: add rax, rdx
    rax = v19916;

    // 0x180babb74: mov rdx, rax
    rdx = v19924;

    // 0x180babb88: add rax, rcx
    rax = v19936;

    // 0x180babb9f: add rax, qword ptr [rbp - 0xc0]
    rax = t383;

    // 0x180babbad: sub r9, r10
    r9 = v19363;

    // 0x180babbba: add rax, r9
    rax = t384;

    // 0x180babbc1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v19159;

    // 0x180babbd3: sub r9, rax
    r9 = v19996;

    // 0x180babbd6: add r9, rsi
    r9 = t385;

    // 0x180babbdd: add rcx, qword ptr [rbp - 0xd8]
    rcx = v13473;

    // 0x180babbe4: add rcx, r14
    rcx = t386;

    // 0x180babbe7: add rcx, r12
    rcx = v20054;

    // 0x180babbea: add rcx, r10
    rcx = v20062;

    // 0x180babbed: add rcx, rax
    rcx = v20070;

    // 0x180babbf0: add rcx, r9
    rcx = v20078;

    // 0x180babbf3: add rcx, qword ptr [rbp - 0x58]
    rcx = t387;

    // 0x180babc01: add rax, rcx
    rax = t388;

    // 0x180babc04: mov r12, rbx
    r12 = v19815;

    // 0x180babc0e: pop rbp
    rbp = v12003;

    // 0x1803dfae3: mov rsp, r12
    rsp = v20112;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v18560;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18014;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18363;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18500;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v18653;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v18733;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v19610;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v19675;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v19710;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v19761;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v19796;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803dfaf3: ret
    rsp = 0x7fff001ff230;

    // 0x1803b2065: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1803b206a;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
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
    *(uint8_t*)0x7fff001fee7f = t396;
    *(uint8_t*)0x7fff001fee7e = t397;
    *(uint8_t*)0x7fff001fee7d = t398;
    *(uint8_t*)0x7fff001fee7c = t399;
    *(uint8_t*)0x7fff001fee7b = t400;
    *(uint8_t*)0x7fff001fee7a = t401;
    *(uint8_t*)0x7fff001fee79 = t402;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t410;
    *(uint8_t*)0x7fff001feebe = t411;
    *(uint8_t*)0x7fff001feebd = t412;
    *(uint8_t*)0x7fff001feebc = t413;
    *(uint8_t*)0x7fff001feebb = t414;
    *(uint8_t*)0x7fff001feeba = t415;
    *(uint8_t*)0x7fff001feeb9 = t416;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t417;
    *(uint8_t*)0x7fff001feec6 = t418;
    *(uint8_t*)0x7fff001feec5 = t419;
    *(uint8_t*)0x7fff001feec4 = t420;
    *(uint8_t*)0x7fff001feec3 = t421;
    *(uint8_t*)0x7fff001feec2 = t422;
    *(uint8_t*)0x7fff001feec1 = t423;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t424;
    *(uint8_t*)0x7fff001feee6 = t425;
    *(uint8_t*)0x7fff001feee5 = t426;
    *(uint8_t*)0x7fff001feee4 = t427;
    *(uint8_t*)0x7fff001feee3 = t428;
    *(uint8_t*)0x7fff001feee2 = t429;
    *(uint8_t*)0x7fff001feee1 = t430;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t431;
    *(uint8_t*)0x7fff001feefe = t432;
    *(uint8_t*)0x7fff001feefd = t433;
    *(uint8_t*)0x7fff001feefc = t434;
    *(uint8_t*)0x7fff001feefb = t435;
    *(uint8_t*)0x7fff001feefa = t436;
    *(uint8_t*)0x7fff001feef9 = t437;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t438;
    *(uint8_t*)0x7fff001fef0e = t439;
    *(uint8_t*)0x7fff001fef0d = t440;
    *(uint8_t*)0x7fff001fef0c = t441;
    *(uint8_t*)0x7fff001fef0b = t442;
    *(uint8_t*)0x7fff001fef0a = t443;
    *(uint8_t*)0x7fff001fef09 = t444;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t445;
    *(uint8_t*)0x7fff001fef36 = t446;
    *(uint8_t*)0x7fff001fef35 = t447;
    *(uint8_t*)0x7fff001fef34 = t448;
    *(uint8_t*)0x7fff001fef33 = t449;
    *(uint8_t*)0x7fff001fef32 = t450;
    *(uint8_t*)0x7fff001fef31 = t451;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t459;
    *(uint8_t*)0x7fff001fef7e = t460;
    *(uint8_t*)0x7fff001fef7d = t461;
    *(uint8_t*)0x7fff001fef7c = t462;
    *(uint8_t*)0x7fff001fef7b = t463;
    *(uint8_t*)0x7fff001fef7a = t464;
    *(uint8_t*)0x7fff001fef79 = t465;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t466;
    *(uint8_t*)0x7fff001fefbe = t467;
    *(uint8_t*)0x7fff001fefbd = t468;
    *(uint8_t*)0x7fff001fefbc = t469;
    *(uint8_t*)0x7fff001fefbb = t470;
    *(uint8_t*)0x7fff001fefba = t471;
    *(uint8_t*)0x7fff001fefb9 = t472;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b2074: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810fade1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810fadf2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18086c163: push rbp
    *(uint8_t*)0x7fff001fee37 = t466;
    *(uint8_t*)0x7fff001fee36 = t467;
    *(uint8_t*)0x7fff001fee35 = t468;
    *(uint8_t*)0x7fff001fee34 = t469;
    *(uint8_t*)0x7fff001fee33 = t470;
    *(uint8_t*)0x7fff001fee32 = t471;
    *(uint8_t*)0x7fff001fee31 = t472;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18086c17e: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x18086c28c: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3084;

    // 0x18086c29e: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3111;

    // 0x18086c2b9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18086c2c1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t473;
    *(uint8_t*)0x7fff001fedfe = t474;
    *(uint8_t*)0x7fff001fedfd = t475;
    *(uint8_t*)0x7fff001fedfc = t476;
    *(uint8_t*)0x7fff001fedfb = t477;
    *(uint8_t*)0x7fff001fedfa = t478;
    *(uint8_t*)0x7fff001fedf9 = t479;
    *(uint64_t*)0x7fff001fedf8 = v3152;

    // 0x18086c2dc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb02fa03463f29c80;

    // 0x18086c2e2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3195;

    // 0x18086c301: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x18086c310: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t480;
    *(uint8_t*)0x7fff001fedbe = t481;
    *(uint8_t*)0x7fff001fedbd = t482;
    *(uint8_t*)0x7fff001fedbc = t483;
    *(uint8_t*)0x7fff001fedbb = t484;
    *(uint8_t*)0x7fff001fedba = t485;
    *(uint8_t*)0x7fff001fedb9 = t486;
    *(uint64_t*)0x7fff001fedb8 = v3247;

    // 0x18086c31c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t487;
    *(uint8_t*)0x7fff001fed86 = t488;
    *(uint8_t*)0x7fff001fed85 = t489;
    *(uint8_t*)0x7fff001fed84 = t490;
    *(uint8_t*)0x7fff001fed83 = t491;
    *(uint8_t*)0x7fff001fed82 = t492;
    *(uint8_t*)0x7fff001fed81 = t493;
    *(uint64_t*)0x7fff001fed80 = v3260;

    // 0x18086c32b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t494;
    *(uint8_t*)0x7fff001fed7e = t495;
    *(uint8_t*)0x7fff001fed7d = t496;
    *(uint8_t*)0x7fff001fed7c = t497;
    *(uint8_t*)0x7fff001fed7b = t498;
    *(uint8_t*)0x7fff001fed7a = t499;
    *(uint8_t*)0x7fff001fed79 = t500;
    *(uint64_t*)0x7fff001fed78 = v3273;

    // 0x18086c33a: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3286;

    // 0x18086c346: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t501;
    *(uint8_t*)0x7fff001fee16 = t502;
    *(uint8_t*)0x7fff001fee15 = t503;
    *(uint8_t*)0x7fff001fee14 = t504;
    *(uint8_t*)0x7fff001fee13 = t505;
    *(uint8_t*)0x7fff001fee12 = t506;
    *(uint8_t*)0x7fff001fee11 = t507;
    *(uint64_t*)0x7fff001fee10 = v3299;

    // 0x18086c352: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3312;

    // 0x18086c35b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3325;

    // 0x18086c36e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7e72d3784382c887;

    // 0x18086c374: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3357;

    // 0x18086c384: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7e72d3784382c888;

    // 0x18086c38d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3387;

    // 0x18086c3ed: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x18086c3f7: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t508;
    *(uint8_t*)0x7fff001fedc6 = t509;
    *(uint8_t*)0x7fff001fedc5 = t510;
    *(uint8_t*)0x7fff001fedc4 = t511;
    *(uint8_t*)0x7fff001fedc3 = t512;
    *(uint8_t*)0x7fff001fedc2 = t513;
    *(uint8_t*)0x7fff001fedc1 = t514;
    *(uint64_t*)0x7fff001fedc0 = v3513;

    // 0x18086c441: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3446;

    // 0x18086c497: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3711;

    // 0x18086c4da: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3791;

    // 0x18086c4f2: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3827;

    // 0x18086c50d: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3852;

    // 0x18086c529: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t515;
    *(uint8_t*)0x7fff001fee2e = t516;
    *(uint8_t*)0x7fff001fee2d = t517;
    *(uint8_t*)0x7fff001fee2c = t518;
    *(uint8_t*)0x7fff001fee2b = t519;
    *(uint8_t*)0x7fff001fee2a = t520;
    *(uint8_t*)0x7fff001fee29 = t521;
    *(uint64_t*)0x7fff001fee28 = v3896;

    // 0x18086c553: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3825;

    // 0x18086c55e: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18086c591: mov edi, r15d
    *(bytes<0>*)<sym> = t522;

    // 0x18086c594: and edi, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x18086c597: mov ecx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x18086c599: and ecx, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x18086c59c: sub eax, edx
    *(bytes<0>*)<sym> = t524;

    // 0x18086c59e: and eax, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x18086c5a3: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18086c5ad: add r15d, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x18086c5b3: and r13d, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x18086c5b8: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18086c5c1: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18086c5cd: cmp eax, r8d
    *(bytes<0>*)<sym> = t528;

    // 0x18086c5d3: add r15d, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x18086c5d8: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t530;

    // 0x18086c5e2: and eax, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x18086c5e4: add eax, r12d
    *(bytes<0>*)<sym> = t532;

    // 0x18086c612: mov edx, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x18086c61d: shr r11d, 0xb
    *(bytes<0>*)<sym> = t534;

    // 0x18086c621: and r11d, 1
    *(bytes<0>*)<sym> = t535;

    // 0x18086c63c: movzx ecx, cl
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x18086c63f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t538;
    *(uint8_t*)0x7fff001fedd6 = t539;
    *(uint8_t*)0x7fff001fedd5 = t540;
    *(uint8_t*)0x7fff001fedd4 = t541;
    *(uint8_t*)0x7fff001fedd3 = t542;
    *(uint8_t*)0x7fff001fedd2 = t543;
    *(uint8_t*)0x7fff001fedd1 = t544;
    *(uint64_t*)0x7fff001fedd0 = v4374;

    // 0x18086c672: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t545;
    *(uint8_t*)0x7fff001fee2e = t546;
    *(uint8_t*)0x7fff001fee2d = t547;
    *(uint8_t*)0x7fff001fee2c = t548;
    *(uint8_t*)0x7fff001fee2b = t549;
    *(uint8_t*)0x7fff001fee2a = t550;
    *(uint8_t*)0x7fff001fee29 = t551;
    *(uint64_t*)0x7fff001fee28 = v4449;

    // 0x18086c6b5: cmp qword ptr [rbp - 0x28], 0
    *(bytes<0>*)<sym> = v3791;

    // 0x18086c6c4: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4555;

    // 0x18086c7b6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfd462d4128e60976;

    // 0x18086c7c6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4852;

    // 0x18086c7f9: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4923;

    // 0x18086c91c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5257;

    // 0x18086c95b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5332;

    // 0x18086c969: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t552;
    *(uint8_t*)0x7fff001fedce = t553;
    *(uint8_t*)0x7fff001fedcd = t554;
    *(uint8_t*)0x7fff001fedcc = t555;
    *(uint8_t*)0x7fff001fedcb = t556;
    *(uint8_t*)0x7fff001fedca = t557;
    *(uint8_t*)0x7fff001fedc9 = t558;
    *(uint64_t*)0x7fff001fedc8 = v5363;

    // 0x18086ca5f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5636;

    // 0x18086caad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9810d6d16d53aa42;

    // 0x18086cb00: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5809;

    // 0x18086cb6b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5960;

    // 0x18086cba6: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6022;

    // 0x18086cbbb: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6051;

    // 0x18086cc00: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t559;
    *(uint8_t*)0x7fff001fedfe = t560;
    *(uint8_t*)0x7fff001fedfd = t561;
    *(uint8_t*)0x7fff001fedfc = t562;
    *(uint8_t*)0x7fff001fedfb = t563;
    *(uint8_t*)0x7fff001fedfa = t564;
    *(uint8_t*)0x7fff001fedf9 = t565;
    *(uint64_t*)0x7fff001fedf8 = v6160;

    // 0x18086cc59: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t566;
    *(uint8_t*)0x7fff001fedb6 = t567;
    *(uint8_t*)0x7fff001fedb5 = t568;
    *(uint8_t*)0x7fff001fedb4 = t569;
    *(uint8_t*)0x7fff001fedb3 = t570;
    *(uint8_t*)0x7fff001fedb2 = t571;
    *(uint8_t*)0x7fff001fedb1 = t572;
    *(uint64_t*)0x7fff001fedb0 = v6271;

    // 0x18086cc60: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5758;

    // 0x18086cc79: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6307;

    // 0x18086ccc8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v6314;

    // 0x18086ccf2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6444;

    // 0x18086cd7d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6595;

    // 0x18086cdc4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18086cdd1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18086ce55: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x6871000e;

    // 0x18086ce72: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf7789b72c0000000;

    // 0x18086ce7b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa3e6aa600000000;

    // 0x18086ce89: mov qword ptr [rcx], rbx
    *(uint64_t*)0x7fff001fee40 = v6929;

    // 0x18086ce90: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t573;
    *(uint8_t*)0x7fff001feebe = t574;
    *(uint8_t*)0x7fff001feebd = t575;
    *(uint8_t*)0x7fff001feebc = t576;
    *(uint8_t*)0x7fff001feebb = t577;
    *(uint8_t*)0x7fff001feeba = t578;
    *(uint8_t*)0x7fff001feeb9 = t579;
    *(uint64_t*)0x7fff001feeb8 = v6942;

    // 0x18086ce98: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t580;
    *(uint8_t*)0x7fff001feec6 = t581;
    *(uint8_t*)0x7fff001feec5 = t582;
    *(uint8_t*)0x7fff001feec4 = t583;
    *(uint8_t*)0x7fff001feec3 = t584;
    *(uint8_t*)0x7fff001feec2 = t585;
    *(uint8_t*)0x7fff001feec1 = t586;
    *(uint64_t*)0x7fff001feec0 = v6955;

    // 0x18086ce9f: mov qword ptr [rcx + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t587;
    *(uint8_t*)0x7fff001feee6 = t588;
    *(uint8_t*)0x7fff001feee5 = t589;
    *(uint8_t*)0x7fff001feee4 = t590;
    *(uint8_t*)0x7fff001feee3 = t591;
    *(uint8_t*)0x7fff001feee2 = t592;
    *(uint8_t*)0x7fff001feee1 = t593;
    *(uint64_t*)0x7fff001feee0 = v6348;

    // 0x18086cea6: mov qword ptr [rcx + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t594;
    *(uint8_t*)0x7fff001feefe = t595;
    *(uint8_t*)0x7fff001feefd = t596;
    *(uint8_t*)0x7fff001feefc = t597;
    *(uint8_t*)0x7fff001feefb = t598;
    *(uint8_t*)0x7fff001feefa = t599;
    *(uint8_t*)0x7fff001feef9 = t600;
    *(uint64_t*)0x7fff001feef8 = v6368;

    // 0x18086ceb1: mov qword ptr [rcx + 0xc0], rdx
    *(uint64_t*)0x7fff001fef00 = v6990;

    // 0x18086ceb8: mov qword ptr [rcx + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v6575;

    // 0x18086cec7: mov qword ptr [rcx + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v7016;

    // 0x18086cefe: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfffffffb41feed9c;

    // 0x18086cf51: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7205;

    // 0x18086cfed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7357;

    // 0x18086d05f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7478;

    // 0x18115c638: push rbp
    *(uint8_t*)0x7fff001fee37 = t601;
    *(uint8_t*)0x7fff001fee36 = t602;
    *(uint8_t*)0x7fff001fee35 = t603;
    *(uint8_t*)0x7fff001fee34 = t604;
    *(uint8_t*)0x7fff001fee33 = t605;
    *(uint8_t*)0x7fff001fee32 = t606;
    *(uint8_t*)0x7fff001fee31 = t607;
    *(uint64_t*)0x7fff001fee30 = v7671;

    // 0x18115c661: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0xae;
    *(uint8_t*)0x7fff001fecee = 0x2e;
    *(uint8_t*)0x7fff001feced = 0x6d;
    *(uint8_t*)0x7fff001fecec = 0xcc;
    *(uint8_t*)0x7fff001feceb = 0x85;
    *(uint8_t*)0x7fff001fecea = 0x4b;
    *(uint8_t*)0x7fff001fece9 = 0x90;
    *(uint64_t*)0x7fff001fece8 = v7698;

    // 0x18115c691: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x18115c6ae: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf2197fa571a66714;

    // 0x18115c6cd: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xc37cfe76ca2c5195;

    // 0x18115c6d0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18115c6e0: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xc37cfe76ca2c5196;

    // 0x18115c710: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7852;

    // 0x18115c724: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x68d97d38d5cd4a96;

    // 0x18115c745: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7972;

    // 0x18115c771: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v7719;

    // 0x18115c77c: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x78;
    *(uint8_t*)0x7fff001fedc6 = 0x94;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0x93;
    *(uint8_t*)0x7fff001fedc3 = 0x52;
    *(uint8_t*)0x7fff001fedc2 = 0x6c;
    *(uint8_t*)0x7fff001fedc1 = 0x5d;
    *(uint64_t*)0x7fff001fedc0 = v8040;

    // 0x18115c784: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t608;
    *(uint8_t*)0x7fff001fee0e = t609;
    *(uint8_t*)0x7fff001fee0d = t610;
    *(uint8_t*)0x7fff001fee0c = t611;
    *(uint8_t*)0x7fff001fee0b = t612;
    *(uint8_t*)0x7fff001fee0a = t613;
    *(uint8_t*)0x7fff001fee09 = t614;
    *(uint64_t*)0x7fff001fee08 = v8053;

    // 0x18115c78c: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t615;
    *(uint8_t*)0x7fff001fed3e = t616;
    *(uint8_t*)0x7fff001fed3d = t617;
    *(uint8_t*)0x7fff001fed3c = t618;
    *(uint8_t*)0x7fff001fed3b = t619;
    *(uint8_t*)0x7fff001fed3a = t620;
    *(uint8_t*)0x7fff001fed39 = t621;
    *(uint64_t*)0x7fff001fed38 = v8066;

    // 0x18115c797: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v8079;

    // 0x18115c7a2: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t622;
    *(uint8_t*)0x7fff001fed26 = t623;
    *(uint8_t*)0x7fff001fed25 = t624;
    *(uint8_t*)0x7fff001fed24 = t625;
    *(uint8_t*)0x7fff001fed23 = t626;
    *(uint8_t*)0x7fff001fed22 = t627;
    *(uint8_t*)0x7fff001fed21 = t628;
    *(uint64_t*)0x7fff001fed20 = v8092;

    // 0x18115c7b0: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t629;
    *(uint8_t*)0x7fff001fed1e = t630;
    *(uint8_t*)0x7fff001fed1d = t631;
    *(uint8_t*)0x7fff001fed1c = t632;
    *(uint8_t*)0x7fff001fed1b = t633;
    *(uint8_t*)0x7fff001fed1a = t634;
    *(uint8_t*)0x7fff001fed19 = t635;
    *(uint64_t*)0x7fff001fed18 = v8105;

    // 0x18115c7be: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t636;
    *(uint8_t*)0x7fff001fed46 = t637;
    *(uint8_t*)0x7fff001fed45 = t638;
    *(uint8_t*)0x7fff001fed44 = t639;
    *(uint8_t*)0x7fff001fed43 = t640;
    *(uint8_t*)0x7fff001fed42 = t641;
    *(uint8_t*)0x7fff001fed41 = t642;
    *(uint64_t*)0x7fff001fed40 = v8118;

    // 0x18115c7cc: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8131;

    // 0x18115c7da: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v8144;

    // 0x18115c7e8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t643;
    *(uint8_t*)0x7fff001fedd6 = t644;
    *(uint8_t*)0x7fff001fedd5 = t645;
    *(uint8_t*)0x7fff001fedd4 = t646;
    *(uint8_t*)0x7fff001fedd3 = t647;
    *(uint8_t*)0x7fff001fedd2 = t648;
    *(uint8_t*)0x7fff001fedd1 = t649;
    *(uint64_t*)0x7fff001fedd0 = v8157;

    // 0x18115c7f3: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t650;
    *(uint8_t*)0x7fff001fed4e = t651;
    *(uint8_t*)0x7fff001fed4d = t652;
    *(uint8_t*)0x7fff001fed4c = t653;
    *(uint8_t*)0x7fff001fed4b = t654;
    *(uint8_t*)0x7fff001fed4a = t655;
    *(uint8_t*)0x7fff001fed49 = t656;
    *(uint64_t*)0x7fff001fed48 = v8170;

    // 0x18115c801: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t657;
    *(uint8_t*)0x7fff001fece6 = t658;
    *(uint8_t*)0x7fff001fece5 = t659;
    *(uint8_t*)0x7fff001fece4 = t660;
    *(uint8_t*)0x7fff001fece3 = t661;
    *(uint8_t*)0x7fff001fece2 = t662;
    *(uint8_t*)0x7fff001fece1 = t663;
    *(uint64_t*)0x7fff001fece0 = v8183;

    // 0x18115c808: mov qword ptr [rdi + r8], r10
    *(uint64_t*)0x7fff001ff0c0 = v8017;

    // 0x18115c816: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x1e8;

    // 0x18115c839: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8264;

    // 0x18115c84a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x1f0;

    // 0x18115c869: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8332;

    // 0x18115c87a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x1f8;

    // 0x18115c8a3: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x200;

    // 0x18115c8c2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8457;

    // 0x18115c8d5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x18115c8f2: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8527;

    // 0x18115c903: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x210;

    // 0x18115c922: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8595;

    // 0x18115c930: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v7738;

    // 0x18115c93a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x218;

    // 0x18115c959: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8674;

    // 0x18115c96a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x220;

    // 0x18115c9aa: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7945;

    // 0x18115c9bd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v8818;

    // 0x18115c9d4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8808;

    // 0x18115c9de: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115c9fa: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115ca1e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x1;
    *(uint64_t*)0x7fff001fed60 = v8963;

    // 0x18115cad9: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9094;

    // 0x18115cb54: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9b0df1bc40e7330f;

    // 0x18115cc2a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9567;

    // 0x18115cc74: cmp r10, rcx
    *(bytes<0>*)<sym> = t664;

    // 0x18115cc88: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9674;

    // 0x18115ccbb: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t665;
    *(uint8_t*)0x7fff001fed76 = t666;
    *(uint8_t*)0x7fff001fed75 = t667;
    *(uint8_t*)0x7fff001fed74 = t668;
    *(uint8_t*)0x7fff001fed73 = t669;
    *(uint8_t*)0x7fff001fed72 = t670;
    *(uint8_t*)0x7fff001fed71 = t671;
    *(uint64_t*)0x7fff001fed70 = v9745;

    // 0x18115ccc9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x78;
    *(uint8_t*)0x7fff001fedce = 0x94;
    *(uint8_t*)0x7fff001fedcd = 0xa0;
    *(uint8_t*)0x7fff001fedcc = 0x93;
    *(uint8_t*)0x7fff001fedcb = 0x52;
    *(uint8_t*)0x7fff001fedca = 0x6c;
    *(uint8_t*)0x7fff001fedc9 = 0x5d;
    *(uint64_t*)0x7fff001fedc8 = v9765;

    // 0x18115cd58: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x26;
    *(uint8_t*)0x7fff001fed86 = 0xa7;
    *(uint8_t*)0x7fff001fed85 = 0x95;
    *(uint8_t*)0x7fff001fed84 = 0x66;
    *(uint8_t*)0x7fff001fed83 = 0xf2;
    *(uint8_t*)0x7fff001fed82 = 0x30;
    *(uint8_t*)0x7fff001fed81 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v9929;

    // 0x18115cda1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x77;
    *(uint8_t*)0x7fff001fed8e = 0x15;
    *(uint8_t*)0x7fff001fed8d = 0x1;
    *(uint8_t*)0x7fff001fed8c = 0x9c;
    *(uint8_t*)0x7fff001fed8b = 0xe3;
    *(uint8_t*)0x7fff001fed8a = 0xef;
    *(uint8_t*)0x7fff001fed89 = 0xbe;
    *(uint64_t*)0x7fff001fed88 = v10011;

    // 0x18115cdac: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10031;

    // 0x18115cdb6: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x47;
    *(uint8_t*)0x7fff001fedfe = 0xde;
    *(uint8_t*)0x7fff001fedfd = 0xe0;
    *(uint8_t*)0x7fff001fedfc = 0xfd;
    *(uint8_t*)0x7fff001fedfb = 0xee;
    *(uint8_t*)0x7fff001fedfa = 0x59;
    *(uint8_t*)0x7fff001fedf9 = 0x2a;
    *(uint64_t*)0x7fff001fedf8 = v9540;

    // 0x18115cdd3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10086;

    // 0x18115ce24: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb6;
    *(uint8_t*)0x7fff001fed96 = 0xac;
    *(uint8_t*)0x7fff001fed95 = 0x7;
    *(uint8_t*)0x7fff001fed94 = 0x76;
    *(uint8_t*)0x7fff001fed93 = 0xeb;
    *(uint8_t*)0x7fff001fed92 = 0x41;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v10188;

    // 0x18115ce5f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10252;

    // 0x18115ce70: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10068;

    // 0x18115ceb8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10373;

    // 0x18115cf61: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10564;

    // 0x18115cfa6: mov qword ptr [r14 + rcx], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x1;
    *(uint64_t*)0x7fff001fedb8 = v10636;

    // 0x18115cfc1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa265d8abbbcbd8bd;

    // 0x18115d045: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10697;

    // 0x18115d050: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x6;
    *(uint8_t*)0x7fff001fee16 = 0xc1;
    *(uint8_t*)0x7fff001fee15 = 0xc0;
    *(uint8_t*)0x7fff001fee14 = 0x5;
    *(uint8_t*)0x7fff001fee13 = 0x7f;
    *(uint8_t*)0x7fff001fee12 = 0x98;
    *(uint8_t*)0x7fff001fee11 = 0x2b;
    *(uint64_t*)0x7fff001fee10 = v10860;

    // 0x18115d093: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10940;

    // 0x18115d0f2: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x6;
    *(uint8_t*)0x7fff001fee46 = 0xc1;
    *(uint8_t*)0x7fff001fee45 = 0xc0;
    *(uint8_t*)0x7fff001fee44 = 0x5;
    *(uint8_t*)0x7fff001fee43 = 0x7f;
    *(uint8_t*)0x7fff001fee42 = 0x98;
    *(uint8_t*)0x7fff001fee41 = 0x2b;
    *(uint64_t*)0x7fff001fee40 = v10860;

    // 0x18115d0f6: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11001;

    // 0x18115d119: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t672;
    *(uint8_t*)0x7fff001fee7e = t673;
    *(uint8_t*)0x7fff001fee7d = t674;
    *(uint8_t*)0x7fff001fee7c = t675;
    *(uint8_t*)0x7fff001fee7b = t676;
    *(uint8_t*)0x7fff001fee7a = t677;
    *(uint8_t*)0x7fff001fee79 = t678;
    *(uint64_t*)0x7fff001fee78 = v11103;

    // 0x18115d133: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t679;
    *(uint8_t*)0x7fff001feebe = t680;
    *(uint8_t*)0x7fff001feebd = t681;
    *(uint8_t*)0x7fff001feebc = t682;
    *(uint8_t*)0x7fff001feebb = t683;
    *(uint8_t*)0x7fff001feeba = t684;
    *(uint8_t*)0x7fff001feeb9 = t685;
    *(uint64_t*)0x7fff001feeb8 = v11138;

    // 0x18115d170: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t686;
    *(uint8_t*)0x7fff001feec6 = t687;
    *(uint8_t*)0x7fff001feec5 = t688;
    *(uint8_t*)0x7fff001feec4 = t689;
    *(uint8_t*)0x7fff001feec3 = t690;
    *(uint8_t*)0x7fff001feec2 = t691;
    *(uint8_t*)0x7fff001feec1 = t692;
    *(uint64_t*)0x7fff001feec0 = v11200;

    // 0x18115d1a6: mov qword ptr [r12 + 0xb8], r10
    *(uint64_t*)0x7fff001feef8 = v11271;

    // 0x18115d1cb: mov qword ptr [r12 + 0xc0], r10
    *(uint64_t*)0x7fff001fef00 = v11300;

    // 0x18115d228: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v11429;

    // 0x18115d248: mov qword ptr [r12 + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v11464;

    // 0x18115d265: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v11499;

    // 0x18115d285: mov qword ptr [r12 + 0x138], rdx
    *(uint64_t*)0x7fff001fef78 = v11534;

    // 0x18115d2a0: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v11571;

    // 0x18115d2c0: mov qword ptr [r12 + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v11606;

    // 0x18115d33e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11761;

    // 0x18115d361: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v11791;

    // 0x18115d381: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11822;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v12007;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint128_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;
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
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t693;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff137 = v2415;
    *(uint8_t*)0x7fff001ff136 = v2416;
    *(uint8_t*)0x7fff001ff135 = v2417;
    *(uint8_t*)0x7fff001ff134 = v2418;
    *(uint8_t*)0x7fff001ff133 = v2419;
    *(uint8_t*)0x7fff001ff132 = v2420;
    *(uint8_t*)0x7fff001ff131 = v2421;
    *(uint8_t*)0x7fff001ff130 = v2422;
    *(uint8_t*)0x7fff001ff12f = v11309;
    *(uint8_t*)0x7fff001ff12e = v11310;
    *(uint8_t*)0x7fff001ff12d = v11311;
    *(uint8_t*)0x7fff001ff12c = v11312;
    *(uint8_t*)0x7fff001ff12b = v11313;
    *(uint8_t*)0x7fff001ff12a = v11314;
    *(uint8_t*)0x7fff001ff129 = v11315;
    *(uint128_t*)0x7fff001ff128 = v12423;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t694;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v2365;
    *(uint8_t*)0x7fff001ff116 = v2366;
    *(uint8_t*)0x7fff001ff115 = v2367;
    *(uint8_t*)0x7fff001ff114 = v2368;
    *(uint8_t*)0x7fff001ff113 = v2369;
    *(uint8_t*)0x7fff001ff112 = v2370;
    *(uint8_t*)0x7fff001ff111 = v2371;
    *(uint8_t*)0x7fff001ff110 = v2372;
    *(uint8_t*)0x7fff001ff10f = v6969;
    *(uint8_t*)0x7fff001ff10e = v6970;
    *(uint8_t*)0x7fff001ff10d = v6971;
    *(uint8_t*)0x7fff001ff10c = v6972;
    *(uint8_t*)0x7fff001ff10b = v6973;
    *(uint8_t*)0x7fff001ff10a = v6974;
    *(uint8_t*)0x7fff001ff109 = v6975;
    *(uint128_t*)0x7fff001ff108 = v12484;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0f7 = v2316;
    *(uint8_t*)0x7fff001ff0f6 = v2317;
    *(uint8_t*)0x7fff001ff0f5 = v2318;
    *(uint8_t*)0x7fff001ff0f4 = v2319;
    *(uint8_t*)0x7fff001ff0f3 = v2320;
    *(uint8_t*)0x7fff001ff0f2 = v2321;
    *(uint8_t*)0x7fff001ff0f1 = v2322;
    *(uint8_t*)0x7fff001ff0f0 = v2323;
    *(uint8_t*)0x7fff001ff0ef = v11209;
    *(uint8_t*)0x7fff001ff0ee = v11210;
    *(uint8_t*)0x7fff001ff0ed = v11211;
    *(uint8_t*)0x7fff001ff0ec = v11212;
    *(uint8_t*)0x7fff001ff0eb = v11213;
    *(uint8_t*)0x7fff001ff0ea = v11214;
    *(uint8_t*)0x7fff001ff0e9 = v11215;
    *(uint128_t*)0x7fff001ff0e8 = v12545;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v11147;
    *(uint8_t*)0x7fff001ff0e6 = v11148;
    *(uint8_t*)0x7fff001ff0e5 = v11149;
    *(uint8_t*)0x7fff001ff0e4 = v11150;
    *(uint8_t*)0x7fff001ff0e3 = v11151;
    *(uint8_t*)0x7fff001ff0e2 = v11152;
    *(uint8_t*)0x7fff001ff0e1 = v11153;
    *(uint8_t*)0x7fff001ff0df = v2275;
    *(uint8_t*)0x7fff001ff0de = v2276;
    *(uint8_t*)0x7fff001ff0dd = v2277;
    *(uint8_t*)0x7fff001ff0dc = v2278;
    *(uint8_t*)0x7fff001ff0db = v2279;
    *(uint8_t*)0x7fff001ff0da = v2280;
    *(uint8_t*)0x7fff001ff0d9 = v2281;
    *(uint128_t*)0x7fff001ff0d8 = v12576;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x1;
    *(uint8_t*)0x7fff001ff0bb = 0x7f;
    *(uint8_t*)0x7fff001ff0ba = 0xff;
    *(uint8_t*)0x7fff001ff0b9 = 0xb6;
    *(uint128_t*)0x7fff001ff0b8 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t697;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v11112;
    *(uint8_t*)0x7fff001ff0a6 = v11113;
    *(uint8_t*)0x7fff001ff0a5 = v11114;
    *(uint8_t*)0x7fff001ff0a4 = v11115;
    *(uint8_t*)0x7fff001ff0a3 = v11116;
    *(uint8_t*)0x7fff001ff0a2 = v11117;
    *(uint8_t*)0x7fff001ff0a1 = v11118;
    *(uint8_t*)0x7fff001ff09f = v2146;
    *(uint8_t*)0x7fff001ff09e = v2147;
    *(uint8_t*)0x7fff001ff09d = v2148;
    *(uint8_t*)0x7fff001ff09c = v2149;
    *(uint8_t*)0x7fff001ff09b = v2150;
    *(uint8_t*)0x7fff001ff09a = v2151;
    *(uint8_t*)0x7fff001ff099 = v2152;
    *(uint128_t*)0x7fff001ff098 = v12697;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x2;
    *(uint128_t*)0x7fff001ff068 = 0x6c1c0057f982bfa;

    // 0x180b85ad3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff068 = v12842;

    // 0x180b85ae4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff208 = v12863;

    // 0x180baa509: push rbp
    *(uint8_t*)0x7fff001ff057 = t698;
    *(uint8_t*)0x7fff001ff056 = t699;
    *(uint8_t*)0x7fff001ff055 = t700;
    *(uint8_t*)0x7fff001ff054 = t701;
    *(uint8_t*)0x7fff001ff053 = t702;
    *(uint8_t*)0x7fff001ff052 = t703;
    *(uint8_t*)0x7fff001ff051 = t704;
    *(uint64_t*)0x7fff001ff050 = v12003;

    // 0x180baa51c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v12924;

    // 0x180baa52b: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fef70 = v12937;

    // 0x180baa5d7: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001feff0 = v13046;

    // 0x180baa60a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001ff028 = v13106;

    // 0x180baa656: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180baa65d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v13281;

    // 0x180baa67c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001ff000 = v13321;

    // 0x180baa682: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fefb0 = v13334;

    // 0x180baa697: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x29108fde3e964c31;

    // 0x180baa69a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff04f = 0x0;

    // 0x180baa6aa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x29108fde3e964c32;

    // 0x180baa6b3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001ff018 = v13387;

    // 0x180baa6d2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fef2f = 0x33;
    *(uint8_t*)0x7fff001fef2e = 0x98;
    *(uint8_t*)0x7fff001fef2d = 0x30;
    *(uint8_t*)0x7fff001fef2c = 0x68;
    *(uint8_t*)0x7fff001fef2b = 0x52;
    *(uint8_t*)0x7fff001fef2a = 0x22;
    *(uint8_t*)0x7fff001fef29 = 0x38;
    *(uint64_t*)0x7fff001fef28 = v13434;

    // 0x180baa6de: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001ff008 = v13447;

    // 0x180baa6e7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff047 = t705;
    *(uint8_t*)0x7fff001ff046 = t706;
    *(uint8_t*)0x7fff001ff045 = t707;
    *(uint8_t*)0x7fff001ff044 = t708;
    *(uint8_t*)0x7fff001ff043 = t709;
    *(uint8_t*)0x7fff001ff042 = t710;
    *(uint8_t*)0x7fff001ff041 = t711;
    *(uint64_t*)0x7fff001ff040 = v13460;

    // 0x180baa6f0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xff;
    *(uint8_t*)0x7fff001fef79 = 0xb6;
    *(uint64_t*)0x7fff001fef78 = v13473;

    // 0x180baa6fc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fefa7 = t712;
    *(uint8_t*)0x7fff001fefa6 = t713;
    *(uint8_t*)0x7fff001fefa5 = t714;
    *(uint8_t*)0x7fff001fefa4 = t715;
    *(uint8_t*)0x7fff001fefa3 = t716;
    *(uint8_t*)0x7fff001fefa2 = t717;
    *(uint8_t*)0x7fff001fefa1 = t718;
    *(uint64_t*)0x7fff001fefa0 = v13486;

    // 0x180baa70b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff017 = t719;
    *(uint8_t*)0x7fff001ff016 = t720;
    *(uint8_t*)0x7fff001ff015 = t721;
    *(uint8_t*)0x7fff001ff014 = t722;
    *(uint8_t*)0x7fff001ff013 = t723;
    *(uint8_t*)0x7fff001ff012 = t724;
    *(uint8_t*)0x7fff001ff011 = t725;
    *(uint64_t*)0x7fff001ff010 = v13499;

    // 0x180baa717: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feec7 = t726;
    *(uint8_t*)0x7fff001feec6 = t727;
    *(uint8_t*)0x7fff001feec5 = t728;
    *(uint8_t*)0x7fff001feec4 = t729;
    *(uint8_t*)0x7fff001feec3 = t730;
    *(uint8_t*)0x7fff001feec2 = t731;
    *(uint8_t*)0x7fff001feec1 = t732;
    *(uint64_t*)0x7fff001feec0 = v13512;

    // 0x180baa726: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v13525;

    // 0x180baa735: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff037 = t733;
    *(uint8_t*)0x7fff001ff036 = t734;
    *(uint8_t*)0x7fff001ff035 = t735;
    *(uint8_t*)0x7fff001ff034 = t736;
    *(uint8_t*)0x7fff001ff033 = t737;
    *(uint8_t*)0x7fff001ff032 = t738;
    *(uint8_t*)0x7fff001ff031 = t739;
    *(uint64_t*)0x7fff001ff030 = v13538;

    // 0x180baa741: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fefb8 = v13551;

    // 0x180baa750: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fefa8 = v13564;

    // 0x180baa75f: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v13577;

    // 0x180baa776: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13592;

    // 0x180baa785: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v13605;

    // 0x180baa78f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v13618;

    // 0x180baa7a2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd4369e2a9e66caf7;

    // 0x180baa7a8: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fef88 = v13648;

    // 0x180baa7bb: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd4369e2a9e66caf8;

    // 0x180baa7ef: mov qword ptr [rsi + r8], r15
    *(uint8_t*)0x7fff001fef1f = t726;
    *(uint8_t*)0x7fff001fef1e = t727;
    *(uint8_t*)0x7fff001fef1d = t728;
    *(uint8_t*)0x7fff001fef1c = t729;
    *(uint8_t*)0x7fff001fef1b = t730;
    *(uint8_t*)0x7fff001fef1a = t731;
    *(uint8_t*)0x7fff001fef19 = t732;
    *(uint64_t*)0x7fff001fef18 = v13512;

    // 0x180baa814: mov qword ptr [rsi + r8], r14
    *(uint64_t*)0x7fff001fef18 = v13525;

    // 0x180baa839: mov qword ptr [rsi + r8], rcx
    *(uint64_t*)0x7fff001fef18 = v13590;

    // 0x180baa85e: mov qword ptr [rdx + r8], r9
    *(uint64_t*)0x7fff001fef18 = v13564;

    // 0x180baa886: mov qword ptr [rdx + r8], r11
    *(uint64_t*)0x7fff001fef18 = v13577;

    // 0x180baa8af: mov qword ptr [rdx + r8], rax
    *(uint64_t*)0x7fff001fef18 = v13935;

    // 0x180baa8d4: mov qword ptr [rdx + r8], r13
    *(uint64_t*)0x7fff001fef18 = v13592;

    // 0x180baa903: mov qword ptr [rdx + r8], rcx
    *(uint64_t*)0x7fff001fef18 = v14023;

    // 0x180baa943: mov qword ptr [rdx + r8], rsi
    *(uint64_t*)0x7fff001fef18 = v14066;

    // 0x180baa975: mov qword ptr [rdx + r8], rcx
    *(uint64_t*)0x7fff001fef18 = v14132;

    // 0x180baa9aa: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001feeaf = 0xb3;
    *(uint8_t*)0x7fff001feeae = 0x88;
    *(uint8_t*)0x7fff001feead = 0xc0;
    *(uint8_t*)0x7fff001feeac = 0x8c;
    *(uint8_t*)0x7fff001feeab = 0xbb;
    *(uint8_t*)0x7fff001feeaa = 0x49;
    *(uint8_t*)0x7fff001feea9 = 0xcb;
    *(uint64_t*)0x7fff001feea8 = v14186;

    // 0x180baa9be: mov qword ptr [rdx + r8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x4d;
    *(uint8_t*)0x7fff001fef1e = 0x34;
    *(uint8_t*)0x7fff001fef1d = 0x76;
    *(uint8_t*)0x7fff001fef1c = 0x36;
    *(uint64_t*)0x7fff001fef18 = v14206;

    // 0x180baa9e3: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fef90 = v14182;

    // 0x180baa9f0: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fef5f = 0x79;
    *(uint8_t*)0x7fff001fef5e = 0xcf;
    *(uint8_t*)0x7fff001fef5d = 0xd5;
    *(uint8_t*)0x7fff001fef5c = 0x4;
    *(uint8_t*)0x7fff001fef5b = 0xa;
    *(uint8_t*)0x7fff001fef5a = 0xbd;
    *(uint8_t*)0x7fff001fef59 = 0x32;
    *(uint64_t*)0x7fff001fef58 = v12950;

    // 0x180baaa03: mov dword ptr [rax + r8], ecx
    *(uint8_t*)0x7fff001fef1b = 0x4b;
    *(uint8_t*)0x7fff001fef1a = 0x8b;
    *(uint8_t*)0x7fff001fef19 = 0xfe;
    *(uint32_t*)0x7fff001fef18 = 0x4b8bfee8;

    // 0x180baaa16: mov eax, r13d
    *(bytes<0>*)<sym> = t740;

    // 0x180baaa19: shl eax, 5
    *(bytes<0>*)<sym> = t741;

    // 0x180baaa3e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fefc7 = t742;
    *(uint8_t*)0x7fff001fefc6 = t743;
    *(uint8_t*)0x7fff001fefc5 = t744;
    *(uint8_t*)0x7fff001fefc4 = t745;
    *(uint8_t*)0x7fff001fefc3 = t746;
    *(uint8_t*)0x7fff001fefc2 = t747;
    *(uint8_t*)0x7fff001fefc1 = t748;
    *(uint64_t*)0x7fff001fefc0 = v14366;

    // 0x180baaa48: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t749;

    // 0x180baaa4b: and ecx, esi
    *(bytes<0>*)<sym> = t750;

    // 0x180baaa4d: sub eax, ecx
    *(bytes<0>*)<sym> = t751;

    // 0x180baaa5f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001ff027 = t752;
    *(uint8_t*)0x7fff001ff026 = t753;
    *(uint8_t*)0x7fff001ff025 = t754;
    *(uint8_t*)0x7fff001ff024 = t755;
    *(uint8_t*)0x7fff001ff023 = t756;
    *(uint8_t*)0x7fff001ff022 = t757;
    *(uint8_t*)0x7fff001ff021 = t758;
    *(uint64_t*)0x7fff001ff020 = v14415;

    // 0x180baaa6a: cmp rcx, 0x40
    *(bytes<0>*)<sym> = t759;

    // 0x180baaa6e: adc eax, 0
    *(bytes<0>*)<sym> = t760;

    // 0x180baaaef: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fefd0 = v14598;

    // 0x180baab07: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x33dde75d33f926e5;

    // 0x180baab0d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001fefc8 = v14650;

    // 0x180baab48: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fefe0 = v14543;

    // 0x180baab5a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4754e1cc58dcc0de;

    // 0x180baab60: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fefd8 = v14760;

    // 0x180baab8e: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001ff038 = 0x0;

    // 0x180baaba9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x48b413cbdb0d234d;

    // 0x180baabaf: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v14871;

    // 0x180baabb9: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001feff8 = 0x0;

    // 0x180baabc9: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fefe8 = v14494;

    // 0x180baac1b: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001feed7 = 0x7c;
    *(uint8_t*)0x7fff001feed6 = 0xea;
    *(uint8_t*)0x7fff001feed5 = 0x7d;
    *(uint8_t*)0x7fff001feed4 = 0x79;
    *(uint8_t*)0x7fff001feed3 = 0x79;
    *(uint8_t*)0x7fff001feed2 = 0xa2;
    *(uint8_t*)0x7fff001feed1 = 0xc3;
    *(uint64_t*)0x7fff001feed0 = v15006;

    // 0x180baac3c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x2c;
    *(uint8_t*)0x7fff001fef4e = 0xb4;
    *(uint8_t*)0x7fff001fef4d = 0x86;
    *(uint8_t*)0x7fff001fef4c = 0x45;
    *(uint8_t*)0x7fff001fef4b = 0x93;
    *(uint8_t*)0x7fff001fef4a = 0x7c;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v15035;

    // 0x180baac5d: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v12819;

    // 0x180baacaf: shr r12d, 0x12
    *(bytes<0>*)<sym> = t761;

    // 0x180baad04: cmp r11, rbx
    *(bytes<0>*)<sym> = t762;

    // 0x180baad24: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180baad52: lea edi, [rcx + rdx]
    *(bytes<0>*)<sym> = t763;

    // 0x180baad55: and ecx, edx
    *(bytes<0>*)<sym> = t764;

    // 0x180baad57: sub edi, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x180baad66: cmp rsi, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t766;

    // 0x180baad6a: adc edi, 0
    *(bytes<0>*)<sym> = t767;

    // 0x180baad74: cmp rsi, rax
    *(bytes<0>*)<sym> = t768;

    // 0x180baad77: sbb edi, 0
    *(bytes<0>*)<sym> = t769;

    // 0x180baad7d: cmp rcx, 0x48
    *(bytes<0>*)<sym> = t770;

    // 0x180baad83: adc edx, 0
    *(bytes<0>*)<sym> = t771;

    // 0x180baae29: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001feecf = t772;
    *(uint8_t*)0x7fff001feece = t773;
    *(uint8_t*)0x7fff001feecd = t774;
    *(uint8_t*)0x7fff001feecc = t775;
    *(uint8_t*)0x7fff001feecb = t776;
    *(uint8_t*)0x7fff001feeca = t777;
    *(uint8_t*)0x7fff001feec9 = t778;
    *(uint64_t*)0x7fff001feec8 = v15593;

    // 0x180baae50: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd98398948396699f;

    // 0x180baae5a: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint32_t*)0x7fff001fef68 = 0x0;

    // 0x180baae6d: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fefc7 = 0x4d;
    *(uint8_t*)0x7fff001fefc6 = 0x34;
    *(uint8_t*)0x7fff001fefc5 = 0x76;
    *(uint8_t*)0x7fff001fefc4 = 0x36;
    *(uint8_t*)0x7fff001fefc3 = 0x4b;
    *(uint8_t*)0x7fff001fefc2 = 0x8b;
    *(uint8_t*)0x7fff001fefc1 = 0xfe;
    *(uint64_t*)0x7fff001fefc0 = v15660;

    // 0x180baae96: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fef98 = v15754;

    // 0x180baaea9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd18fcb58d72219f3;

    // 0x180baaeb3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001ff020 = v15881;

    // 0x180baaef6: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x234a1b533309a711;

    // 0x180baaf02: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint32_t*)0x7fff001fef6c = 0x0;

    // 0x180baaf6b: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001feedf = 0x4d;
    *(uint8_t*)0x7fff001feede = 0x2b;
    *(uint8_t*)0x7fff001feedd = 0x63;
    *(uint8_t*)0x7fff001feedc = 0x3a;
    *(uint8_t*)0x7fff001feedb = 0x47;
    *(uint8_t*)0x7fff001feeda = 0xd2;
    *(uint8_t*)0x7fff001feed9 = 0xef;
    *(uint64_t*)0x7fff001feed8 = v16084;

    // 0x180baaf97: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint32_t*)0x7fff001fef64 = 0x0;

    // 0x180baafa2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16154;

    // 0x180bab041: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feeef = t779;
    *(uint8_t*)0x7fff001feeee = t780;
    *(uint8_t*)0x7fff001feeed = t781;
    *(uint8_t*)0x7fff001feeec = t782;
    *(uint8_t*)0x7fff001feeeb = t783;
    *(uint8_t*)0x7fff001feeea = t784;
    *(uint8_t*)0x7fff001feee9 = t785;
    *(uint64_t*)0x7fff001feee8 = v16339;

    // 0x180bab08a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001feee7 = t786;
    *(uint8_t*)0x7fff001feee6 = t787;
    *(uint8_t*)0x7fff001feee5 = t788;
    *(uint8_t*)0x7fff001feee4 = t789;
    *(uint8_t*)0x7fff001feee3 = t790;
    *(uint8_t*)0x7fff001feee2 = t791;
    *(uint8_t*)0x7fff001feee1 = t792;
    *(uint64_t*)0x7fff001feee0 = v16421;

    // 0x180bab0ab: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001feef7 = t793;
    *(uint8_t*)0x7fff001feef6 = t794;
    *(uint8_t*)0x7fff001feef5 = t795;
    *(uint8_t*)0x7fff001feef4 = t796;
    *(uint8_t*)0x7fff001feef3 = t797;
    *(uint8_t*)0x7fff001feef2 = t798;
    *(uint8_t*)0x7fff001feef1 = t799;
    *(uint64_t*)0x7fff001feef0 = v16461;

    // 0x180bab0b9: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v16483;

    // 0x180bab0d0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v16504;

    // 0x180bab0fc: and ecx, edx
    *(bytes<0>*)<sym> = t800;

    // 0x180bab101: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff02f = t801;
    *(uint8_t*)0x7fff001ff02e = t802;
    *(uint8_t*)0x7fff001ff02d = t803;
    *(uint8_t*)0x7fff001ff02c = t804;
    *(uint8_t*)0x7fff001ff02b = t805;
    *(uint8_t*)0x7fff001ff02a = t806;
    *(uint8_t*)0x7fff001ff029 = t807;
    *(uint64_t*)0x7fff001ff028 = v16559;

    // 0x180bab179: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001feff0 = v16708;

    // 0x180bab184: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fef07 = t808;
    *(uint8_t*)0x7fff001fef06 = t809;
    *(uint8_t*)0x7fff001fef05 = t810;
    *(uint8_t*)0x7fff001fef04 = t811;
    *(uint8_t*)0x7fff001fef03 = t812;
    *(uint8_t*)0x7fff001fef02 = t813;
    *(uint8_t*)0x7fff001fef01 = t814;
    *(uint64_t*)0x7fff001fef00 = v16730;

    // 0x180bab1a0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v16778;

    // 0x180bab1a8: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v16791;

    // 0x180bab2c0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v17110;

    // 0x180bab316: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fef97 = t815;
    *(uint8_t*)0x7fff001fef96 = t816;
    *(uint8_t*)0x7fff001fef95 = t817;
    *(uint8_t*)0x7fff001fef94 = t818;
    *(uint8_t*)0x7fff001fef93 = t819;
    *(uint8_t*)0x7fff001fef92 = t820;
    *(uint8_t*)0x7fff001fef91 = t821;
    *(uint64_t*)0x7fff001fef90 = v17212;

    // 0x180bab396: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feff7 = 0x48;
    *(uint8_t*)0x7fff001feff6 = 0x2b;
    *(uint8_t*)0x7fff001feff5 = 0x42;
    *(uint8_t*)0x7fff001feff4 = 0x6e;
    *(uint8_t*)0x7fff001feff3 = 0x44;
    *(uint8_t*)0x7fff001feff2 = 0x73;
    *(uint8_t*)0x7fff001feff1 = 0x95;
    *(uint64_t*)0x7fff001feff0 = v17358;

    // 0x180bab3a7: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v17199;

    // 0x180bab3ed: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v17330;

    // 0x180bab3f4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fefff = t822;
    *(uint8_t*)0x7fff001feffe = t823;
    *(uint8_t*)0x7fff001feffd = t824;
    *(uint8_t*)0x7fff001feffc = t825;
    *(uint8_t*)0x7fff001feffb = t826;
    *(uint8_t*)0x7fff001feffa = t827;
    *(uint8_t*)0x7fff001feff9 = t828;
    *(uint64_t*)0x7fff001feff8 = v17497;

    // 0x180bab42b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001ff02f = t829;
    *(uint8_t*)0x7fff001ff02e = t830;
    *(uint8_t*)0x7fff001ff02d = t831;
    *(uint8_t*)0x7fff001ff02c = t832;
    *(uint8_t*)0x7fff001ff02b = t833;
    *(uint8_t*)0x7fff001ff02a = t834;
    *(uint8_t*)0x7fff001ff029 = t835;
    *(uint64_t*)0x7fff001ff028 = v17575;

    // 0x180bab466: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001ff03f = t836;
    *(uint8_t*)0x7fff001ff03e = t837;
    *(uint8_t*)0x7fff001ff03d = t838;
    *(uint8_t*)0x7fff001ff03c = t839;
    *(uint8_t*)0x7fff001ff03b = t840;
    *(uint8_t*)0x7fff001ff03a = t841;
    *(uint8_t*)0x7fff001ff039 = t842;
    *(uint64_t*)0x7fff001ff038 = v17658;

    // 0x180bab49c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001ff008 = v17751;

    // 0x180bab4e1: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x1b68f9cab0;

    // 0x180bab4ea: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfffffff64b8bfee8;

    // 0x180bab505: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001ff030 = v17903;

    // 0x180bab555: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v17982;

    // 0x180bab5b5: cmp r9, rdx
    *(bytes<0>*)<sym> = v18082;

    // 0x180bab5c0: cmp r9, rcx
    *(bytes<0>*)<sym> = v18082;

    // 0x180bab5cc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001ff040 = v18151;

    // 0x180bab5d0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v18121;

    // 0x180bab5e3: cmp rdi, rcx
    *(bytes<0>*)<sym> = v18089;

    // 0x180bab5ec: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bab6ad: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v17740;

    // 0x180bab6fa: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001ff06f = t843;
    *(uint8_t*)0x7fff001ff06e = t844;
    *(uint8_t*)0x7fff001ff06d = t845;
    *(uint8_t*)0x7fff001ff06c = t846;
    *(uint8_t*)0x7fff001ff06b = t847;
    *(uint8_t*)0x7fff001ff06a = t848;
    *(uint8_t*)0x7fff001ff069 = t849;
    *(uint64_t*)0x7fff001ff068 = v18547;

    // 0x180bab701: mov qword ptr [rsi + 8], r14
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v18560;

    // 0x180bab705: mov qword ptr [rsi + 0x38], r12
    *(uint8_t*)0x7fff001ff0a7 = t850;
    *(uint8_t*)0x7fff001ff0a6 = t851;
    *(uint8_t*)0x7fff001ff0a5 = t852;
    *(uint8_t*)0x7fff001ff0a4 = t853;
    *(uint8_t*)0x7fff001ff0a3 = t854;
    *(uint8_t*)0x7fff001ff0a2 = t855;
    *(uint8_t*)0x7fff001ff0a1 = t856;
    *(uint64_t*)0x7fff001ff0a0 = v18014;

    // 0x180bab709: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001ff0e7 = t857;
    *(uint8_t*)0x7fff001ff0e6 = t858;
    *(uint8_t*)0x7fff001ff0e5 = t859;
    *(uint8_t*)0x7fff001ff0e4 = t860;
    *(uint8_t*)0x7fff001ff0e3 = t861;
    *(uint8_t*)0x7fff001ff0e2 = t862;
    *(uint8_t*)0x7fff001ff0e1 = t863;
    *(uint64_t*)0x7fff001ff0e0 = v18363;

    // 0x180bab70d: mov qword ptr [rsi + 0x80], r11
    *(uint8_t*)0x7fff001ff0ef = t864;
    *(uint8_t*)0x7fff001ff0ee = t865;
    *(uint8_t*)0x7fff001ff0ed = t866;
    *(uint8_t*)0x7fff001ff0ec = t867;
    *(uint8_t*)0x7fff001ff0eb = t868;
    *(uint8_t*)0x7fff001ff0ea = t869;
    *(uint8_t*)0x7fff001ff0e9 = t870;
    *(uint64_t*)0x7fff001ff0e8 = v18500;

    // 0x180bab71c: movzx eax, al
    *(bytes<0>*)<sym> = t871;
    *(bytes<0>*)<sym> = t872;

    // 0x180bab733: mov qword ptr [rsi + 0xa0], rax
    *(uint8_t*)0x7fff001ff10f = t873;
    *(uint8_t*)0x7fff001ff10e = t874;
    *(uint8_t*)0x7fff001ff10d = t875;
    *(uint8_t*)0x7fff001ff10c = t876;
    *(uint8_t*)0x7fff001ff10b = t877;
    *(uint8_t*)0x7fff001ff10a = t878;
    *(uint8_t*)0x7fff001ff109 = t879;
    *(uint64_t*)0x7fff001ff108 = v18653;

    // 0x180bab741: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v18405;

    // 0x180bab75c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001ff00f = t880;
    *(uint8_t*)0x7fff001ff00e = t881;
    *(uint8_t*)0x7fff001ff00d = t882;
    *(uint8_t*)0x7fff001ff00c = t883;
    *(uint8_t*)0x7fff001ff00b = t884;
    *(uint8_t*)0x7fff001ff00a = t885;
    *(uint8_t*)0x7fff001ff009 = t886;
    *(uint64_t*)0x7fff001ff008 = v18711;

    // 0x180bab767: mov qword ptr [rsi + 0xb8], rax
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v18733;

    // 0x180bab77c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001ff000 = v18756;

    // 0x180bab7a7: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v18795;

    // 0x180bab844: cmp r15, r9
    *(bytes<0>*)<sym> = 0xfffffff7247e807c;

    // 0x180bab865: mov qword ptr [rcx + 0xc0], rdx
    *(uint8_t*)0x7fff001ff12f = t887;
    *(uint8_t*)0x7fff001ff12e = t888;
    *(uint8_t*)0x7fff001ff12d = t889;
    *(uint8_t*)0x7fff001ff12c = t890;
    *(uint8_t*)0x7fff001ff12b = t891;
    *(uint8_t*)0x7fff001ff12a = t892;
    *(uint8_t*)0x7fff001ff129 = t893;
    *(uint64_t*)0x7fff001ff128 = v19036;

    // 0x180bab894: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fefb7 = t894;
    *(uint8_t*)0x7fff001fefb6 = t895;
    *(uint8_t*)0x7fff001fefb5 = t896;
    *(uint8_t*)0x7fff001fefb4 = t897;
    *(uint8_t*)0x7fff001fefb3 = t898;
    *(uint8_t*)0x7fff001fefb2 = t899;
    *(uint8_t*)0x7fff001fefb1 = t900;
    *(uint64_t*)0x7fff001fefb0 = v19084;

    // 0x180bab89e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fefbf = t901;
    *(uint8_t*)0x7fff001fefbe = t902;
    *(uint8_t*)0x7fff001fefbd = t903;
    *(uint8_t*)0x7fff001fefbc = t904;
    *(uint8_t*)0x7fff001fefbb = t905;
    *(uint8_t*)0x7fff001fefba = t906;
    *(uint8_t*)0x7fff001fefb9 = t907;
    *(uint64_t*)0x7fff001fefb8 = v19099;

    // 0x180bab8d3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v19159;

    // 0x180bab901: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v19155;

    // 0x180bab908: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v19212;

    // 0x180bab92f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v19259;

    // 0x180bab947: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v19278;

    // 0x180bab952: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v19297;

    // 0x180bab964: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v19330;

    // 0x180baba6a: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001ff15f = t908;
    *(uint8_t*)0x7fff001ff15e = t909;
    *(uint8_t*)0x7fff001ff15d = t910;
    *(uint8_t*)0x7fff001ff15c = t911;
    *(uint8_t*)0x7fff001ff15b = t912;
    *(uint8_t*)0x7fff001ff15a = t913;
    *(uint8_t*)0x7fff001ff159 = t914;
    *(uint64_t*)0x7fff001ff158 = v19610;

    // 0x180baba9d: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint64_t*)0x7fff001ff160 = v19675;

    // 0x180babac0: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001ff18f = t915;
    *(uint8_t*)0x7fff001ff18e = t916;
    *(uint8_t*)0x7fff001ff18d = t917;
    *(uint8_t*)0x7fff001ff18c = t918;
    *(uint8_t*)0x7fff001ff18b = t919;
    *(uint8_t*)0x7fff001ff18a = t920;
    *(uint8_t*)0x7fff001ff189 = t921;
    *(uint64_t*)0x7fff001ff188 = v19710;

    // 0x180babae3: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint64_t*)0x7fff001ff1d8 = v19761;

    // 0x180babb02: mov qword ptr [rsi + 0x178], rcx
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint64_t*)0x7fff001ff1e0 = v19796;

    // 0x180babb8b: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001ff207 = 0x47;
    *(uint8_t*)0x7fff001ff206 = 0xde;
    *(uint8_t*)0x7fff001ff205 = 0xe0;
    *(uint8_t*)0x7fff001ff204 = 0xfd;
    *(uint8_t*)0x7fff001ff203 = 0xee;
    *(uint8_t*)0x7fff001ff202 = 0x59;
    *(uint8_t*)0x7fff001ff201 = 0x2a;
    *(uint64_t*)0x7fff001ff200 = v19948;

    // 0x180babba6: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001ff20f = t922;
    *(uint8_t*)0x7fff001ff20e = t923;
    *(uint8_t*)0x7fff001ff20d = t924;
    *(uint8_t*)0x7fff001ff20c = t925;
    *(uint8_t*)0x7fff001ff20b = t926;
    *(uint8_t*)0x7fff001ff20a = t927;
    *(uint8_t*)0x7fff001ff209 = t928;
    *(uint64_t*)0x7fff001ff208 = v19977;

    // 0x1803dfae6: call 0x180390039
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x1;
    *(uint8_t*)0x7fff001ff063 = 0x80;
    *(uint8_t*)0x7fff001ff062 = 0x3d;
    *(uint8_t*)0x7fff001ff061 = 0xfa;
    *(uint64_t*)0x7fff001ff060 = 0x1803dfaeb;
```
