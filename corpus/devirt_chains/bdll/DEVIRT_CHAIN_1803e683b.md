# Devirtualized pseudocode — chain bdll_1803e683b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e683b` |
| seed | `0xa368ca9a1c34641e` |
| insns_emulated | `4000` |
| expected_insns | `1435` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa885160234278309` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1367 |
| raw mem_writes | 6610 |
| stmts after lifting | 3131 |
| constant-only writes before fold | 1404 |
| constant-only writes after fold  | 1404 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 900 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa88516023427830b
```

## CSE common sub-expressions

```
    t1 = (v3049 + v3551)
    t2 = (v3591 >> 0x23)
    t3 = (v3589 + 0xc)
    t4 = (v3600 & v3608)
    t5 = zext<?>(v3625)
    t6 = (v3626 << 0x23)
    t7 = (v3634 | v3610)
    t8 = (v2891 - v3641)
    t9 = zext<?>(v3828)
   t10 = zext<?>(v3831)
   t11 = (v3839 >> 0x1b)
   t12 = concat(0x0, ((v3859 == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3867)
   t14 = (v3876 << 0x1b)
   t15 = (v3832 | v3878)
   t16 = (v3892 >> 0x36)
   t17 = concat(0x0, ((v3913 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3917)
   t19 = zext<?>(v3925)
   t20 = (v3934 & v3885)
   t21 = (v3955 + v3936)
   t22 = (v3926 << 0x36)
   t23 = (v3963 + v3971)
   t24 = (v4036 - v3986)
   t25 = (v4044 + v3986)
   t26 = (v4072 ^ v4068)
   t27 = (v4074 * v4068)
   t28 = (v4085 >> 0x3c)
   t29 = (v4094 >> 0x20)
   t30 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t31 = (v4103 ^ v4081)
   t32 = (v4133 * v4068)
   t33 = (v4146 ^ v4144)
   t34 = (v4150 * v4144)
   t35 = (v4161 >> 0x3c)
   t36 = (v4170 >> 0x20)
   t37 = (v4172 >> (zext<64>(extract<7:0>(v4163)) & 0x3f))
   t38 = (v4179 ^ v4157)
   t39 = (v4186 * v4144)
   t40 = (v4140 ^ v4193)
   t41 = (v4070 ^ v4204)
   t42 = (v4206 * v4204)
   t43 = (v4217 >> 0x3c)
   t44 = (v4226 >> 0x20)
   t45 = (v4228 >> (zext<64>(extract<7:0>(v4219)) & 0x3f))
   t46 = (v4242 + v4197)
   t47 = (v4235 ^ v4213)
   t48 = (v4252 * v4204)
   t49 = (v4259 ^ v4193)
   t50 = (v4272 ^ v4270)
   t51 = (v4274 * v4270)
   t52 = (v4285 >> 0x3c)
   t53 = (v4294 >> 0x20)
   t54 = (v4296 >> (zext<64>(extract<7:0>(v4287)) & 0x3f))
   t55 = (v4310 ^ v4263)
   t56 = (v4303 ^ v4281)
   t57 = (v4319 * v4270)
   t58 = (v4326 ^ v4193)
   t59 = (v4337 ^ v4330)
   t60 = concat(extract<63:8>(v4357), (extract<7:0>(v4357) - 0x28))
   t61 = concat(extract<63:8>(v4357), ((extract<7:0>(v4357) - 0x28) + 0x9e))
   t62 = concat(extract<63:16>(v4357), zext<16>(((extract<7:0>(v4357) - 0x28) + 0x9e)))
   t63 = concat(extract<63:8>(v4375), (((extract<7:0>(v4357) - 0x28) + 0x9e) + 0x28))
   t64 = concat(extract<63:8>(v4375), ((((extract<7:0>(v4357) - 0x28) + 0x9e) + 0x28) + 0x62))
   t65 = (v4339 | v4312)
   t66 = concat(0x0, ((v4411 == 1) ? 0x1 : 0x0))
   t67 = (v4417 ^ v4415)
   t68 = (v4419 * v4415)
   t69 = (v4430 >> 0x3c)
   t70 = (v4439 >> 0x20)
   t71 = (v4441 >> (zext<64>(extract<7:0>(v4432)) & 0x3f))
   t72 = (v4448 ^ v4426)
   t73 = (v4455 * v4415)
   t74 = (v4462 ^ v4193)
   t75 = concat(0x0, ((v4488 == 1) ? 0x1 : 0x0))
   t76 = (v4494 ^ v4492)
   t77 = (v4496 * v4492)
   t78 = (v4507 >> 0x3c)
   t79 = (v4516 >> 0x20)
   t80 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
   t81 = zext<?>(v4532)
   t82 = (v4525 ^ v4503)
   t83 = (v4551 * v4492)
   t84 = (v4564 ^ v4562)
   t85 = (v4566 * v4562)
   t86 = (v4577 >> 0x3c)
   t87 = (v4586 >> 0x20)
   t88 = (v4588 >> (zext<64>(extract<7:0>(v4579)) & 0x3f))
   t89 = (v4595 ^ v4573)
   t90 = (v4602 * v4562)
   t91 = (v4558 ^ v4609)
   t92 = (v4620 ^ v4613)
   t93 = (v4631 ^ v4629)
   t94 = (v4633 * v4629)
   t95 = (v4644 >> 0x3c)
   t96 = (v4653 >> 0x20)
   t97 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
   t98 = (v4662 ^ v4640)
   t99 = (v4669 * v4629)
  t100 = (v4676 ^ v4609)
  t101 = (v4689 ^ v4687)
  t102 = (v4702 * v4687)
  t103 = (v4713 >> 0x3c)
  t104 = (v4722 >> 0x20)
  t105 = (v4724 >> (zext<64>(extract<7:0>(v4715)) & 0x3f))
  t106 = (v4738 ^ v4680)
  t107 = (v4740 | v4622)
  t108 = (v4731 ^ v4709)
  t109 = (v4754 * v4687)
  t110 = (v4761 ^ v4609)
  t111 = (v4772 ^ v4765)
  t112 = (v4244 * v4533)
  t113 = (v4805 - v4781)
  t114 = (v4774 | v4747)
  t115 = concat(0x0, ((v4831 == 1) ? 0x1 : 0x0))
  t116 = (v4837 ^ v4835)
  t117 = (v4839 * v4835)
  t118 = (v4850 >> 0x3c)
  t119 = (v4859 >> 0x20)
  t120 = (v4861 >> (zext<64>(extract<7:0>(v4852)) & 0x3f))
  t121 = zext<?>(v4875)
  t122 = (v4868 ^ v4846)
  t123 = (v4894 * v4835)
  t124 = (v4901 ^ v4609)
  t125 = (v4815 + v4781)
  t126 = (v4905 - v4912)
  t127 = (v4928 + v4920)
  t128 = (v4930 * v4876)
  t129 = (v4938 + v4912)
  t130 = (v4954 ^ v4950)
  t131 = (v4956 * v4950)
  t132 = (v4967 >> 0x3c)
  t133 = (v4976 >> 0x20)
  t134 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
  t135 = (v4985 ^ v4963)
  t136 = (v5001 ^ v4999)
  t137 = (v5003 * v4999)
  t138 = (v5014 >> 0x3c)
  t139 = (v5023 >> 0x20)
  t140 = (v5025 >> (zext<64>(extract<7:0>(v5016)) & 0x3f))
  t141 = (v4992 * v4950)
  t142 = (v5032 ^ v5010)
  t143 = (v5043 * v4999)
  t144 = (v5039 ^ v5050)
  t145 = (v5063 ^ v5061)
  t146 = (v5065 * v5061)
  t147 = (v5076 >> 0x3c)
  t148 = (v5085 >> 0x20)
  t149 = (v5087 >> (zext<64>(extract<7:0>(v5078)) & 0x3f))
  t150 = (v5101 ^ v5054)
  t151 = (v5094 ^ v5072)
  t152 = (v5123 * v5061)
  t153 = (v5130 ^ v5050)
  t154 = (v5141 ^ v5134)
  t155 = (v5172 - v4942)
  t156 = (v5212 | v5143)
  t157 = concat(extract<63:8>(v5110), ((v5219 == 1) ? 0x1 : 0x0))
  t158 = (v5225 ^ v5223)
  t159 = (v5227 * v5223)
  t160 = (v5238 >> 0x3c)
  t161 = (v5247 >> 0x20)
  t162 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
  t163 = concat(extract<63:8>(v5110), 0x0)
  t164 = (v5256 ^ v5234)
  t165 = (v5270 * v5223)
  t166 = (v5277 ^ v5050)
  t167 = (v5288 ^ v5281)
  t168 = concat(0x0, ((v5295 == 1) ? 0x1 : 0x0))
  t169 = (v5336 ^ v5334)
  t170 = (v5338 * v5334)
  t171 = (v5349 >> 0x3c)
  t172 = (v5358 >> 0x20)
  t173 = (v5360 >> (zext<64>(extract<7:0>(v5351)) & 0x3f))
  t174 = (v5367 ^ v5345)
  t175 = (v5374 * v5334)
  t176 = (v5381 ^ v5050)
  t177 = (v5385 - v4942)
  t178 = (v5408 + v5400)
  t179 = (v5672 - v5664)
  t180 = concat(0x5735cdd65b90e0, ((((extract<7:0>(v4357) - 0x28) + 0x9e) + 0x28) + 0x62))
  t181 = (v5862 - v4942)
  t182 = (v5901 + v5893)
  t183 = (v5664 + v2807)
  t184 = (v5927 + v5919)
  t185 = (v5984 - v5977)
  t186 = (v5994 + v5986)
  t187 = (v6016 | v4533)
  t188 = (v6023 | v4876)
  t189 = (v5996 * v6057)
  t190 = (v6006 + v6064)
  t191 = (v6086 * v6057)
  t192 = (v6088 + v6078)
  t193 = (v6214 - v6207)
  t194 = (v6224 * v6037)
  t195 = (v6232 - v6207)
  t196 = (v6226 + v6207)
  t197 = (v6234 - v6226)
  t198 = (v6216 - v6226)
  t199 = (v6305 - v6298)
  t200 = (v6315 + v6307)
  t201 = (v6037 * v6317)
  t202 = (v6338 - v6325)
  t203 = (v6354 + v6346)
  t204 = (v6317 - v6325)
  t205 = (v6325 + v6298)
  t206 = (v6400 + v6392)
  t207 = (v6422 | v5103)
  t208 = (v6437 - v6435)
  t209 = (v6424 | v5143)
  t210 = concat(extract<63:8>(v6465), ((v6461 == 0) ? 0x1 : 0x0))
  t211 = concat(extract<63:8>(v6465), (((v6461 == 0) ? 0x1 : 0x0) | 0x1))
  t212 = concat(extract<63:8>(v6465), ((((v6461 == 0) ? 0x1 : 0x0) | 0x1) & 0xf1))
  t213 = zext<?>(v6541)
  t214 = (v6544 * v6439)
  t215 = (v6551 + v6435)
  t216 = (v6574 - v6576)
  t217 = (v6578 * v6057)
  t218 = (v6586 + v6576)
  t219 = (v6609 - v6611)
  t220 = (v6613 * v6057)
  t221 = (v6621 + v6611)
  t222 = (v6644 - v6611)
  t223 = (v6646 * v6057)
  t224 = (v6654 + v6611)
  t225 = (v6677 + v2997)
  t226 = (v6679 * v6057)
  t227 = (v6687 + v6078)
  t228 = (v6714 * v6057)
  t229 = (v6722 + v6712)
  t230 = (v6766 * v6768)
  t231 = (v6774 * v6768)
  t232 = (v6780 + v6776)
  t233 = (v6776 - v6790)
  t234 = (v6794 + v6802)
  t235 = (v6804 * v4876)
  t236 = (v6794 - v6806)
  t237 = (v6827 + v6819)
  t238 = (v6849 + v6841)
  t239 = (v6863 + v6802)
  t240 = (v6770 + v2833)
  t241 = (v6883 + v6790)
  t242 = (v6891 + v6806)
  t243 = (v6931 + v6923)
  t244 = (v6933 + v5954)
  t245 = (v7737 ^ v7735)
  t246 = (v7739 * v7735)
  t247 = (v7750 >> 0x3c)
  t248 = (v7759 >> 0x20)
  t249 = (v7761 >> (zext<64>(extract<7:0>(v7752)) & 0x3f))
  t250 = (v7768 ^ v7746)
  t251 = (v7785 * v7735)
  t252 = (v7800 ^ v7798)
  t253 = (v7802 * v7798)
  t254 = (v7813 >> 0x3c)
  t255 = (v7822 >> 0x20)
  t256 = (v7824 >> (zext<64>(extract<7:0>(v7815)) & 0x3f))
  t257 = (v7831 ^ v7809)
  t258 = (v7847 ^ v7845)
  t259 = (v7849 * v7845)
  t260 = (v7860 >> 0x3c)
  t261 = (v7869 >> 0x20)
  t262 = (v7871 >> (zext<64>(extract<7:0>(v7862)) & 0x3f))
  t263 = (v7838 * v7798)
  t264 = (v7878 ^ v7856)
  t265 = (v7889 * v7845)
  t266 = (v7896 ^ v7885)
  t267 = (v7202 ^ v7907)
  t268 = (v7922 * v7907)
  t269 = (v7933 >> 0x3c)
  t270 = (v7942 >> 0x20)
  t271 = (v7944 >> (zext<64>(extract<7:0>(v7935)) & 0x3f))
  t272 = (v7958 ^ v7900)
  t273 = (v7951 ^ v7929)
  t274 = (v7967 * v7907)
  t275 = (v7974 ^ v7885)
  t276 = (v7985 ^ v7978)
  t277 = (v7796 ^ v7885)
  t278 = (v8097 + v8079)
  t279 = (v7987 | v7960)
  t280 = concat(0x0, ((v8119 == 1) ? 0x1 : 0x0))
  t281 = (v8125 ^ v8123)
  t282 = (v8127 * v8123)
  t283 = (v8138 >> 0x3c)
  t284 = (v8147 >> 0x20)
  t285 = (v8149 >> (zext<64>(extract<7:0>(v8140)) & 0x3f))
  t286 = (v8156 ^ v8134)
  t287 = (v8163 * v8123)
  t288 = (v8170 ^ v7885)
  t289 = concat(0x0, ((v8189 == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v8195)
  t291 = (v8220 ^ v8216)
  t292 = (v8222 * v8216)
  t293 = (v8233 >> 0x3c)
  t294 = (v8242 >> 0x20)
  t295 = (v8244 >> (zext<64>(extract<7:0>(v8235)) & 0x3f))
  t296 = (v8251 ^ v8229)
  t297 = (v8267 ^ v8265)
  t298 = (v8269 * v8265)
  t299 = (v8280 >> 0x3c)
  t300 = (v8289 >> 0x20)
  t301 = (v8291 >> (zext<64>(extract<7:0>(v8282)) & 0x3f))
  t302 = (v8258 * v8216)
  t303 = (v8298 ^ v8276)
  t304 = (v8309 * v8265)
  t305 = (v8305 ^ v8316)
  t306 = (v8329 ^ v8327)
  t307 = (v8331 * v8327)
  t308 = (v8342 >> 0x3c)
  t309 = (v8351 >> 0x20)
  t310 = (v8353 >> (zext<64>(extract<7:0>(v8344)) & 0x3f))
  t311 = (v8367 ^ v8320)
  t312 = (v8360 ^ v8338)
  t313 = (v8376 * v8327)
  t314 = (v8383 ^ v8316)
  t315 = (v8394 ^ v8387)
  t316 = (v8396 | v8369)
  t317 = (v8412 ^ v8410)
  t318 = (v8414 * v8410)
  t319 = (v8425 >> 0x3c)
  t320 = (v8434 >> 0x20)
  t321 = (v8436 >> (zext<64>(extract<7:0>(v8427)) & 0x3f))
  t322 = (v8443 ^ v8421)
  t323 = (v8450 * v8410)
  t324 = (v8457 ^ v8316)
  t325 = (v8468 ^ v8461)
  t326 = (v8099 * v8203)
  t327 = (v8516 - v8477)
  t328 = (v8470 | v8403)
  t329 = concat(0x0, ((v8535 == 1) ? 0x1 : 0x0))
  t330 = (v8563 ^ v8561)
  t331 = (v8565 * v8561)
  t332 = (v8576 >> 0x3c)
  t333 = (v8585 >> 0x20)
  t334 = (v8587 >> (zext<64>(extract<7:0>(v8578)) & 0x3f))
  t335 = (v8594 ^ v8572)
  t336 = (v8601 * v8561)
  t337 = (v8608 ^ v8316)
  t338 = (v8638 - v8630)
  t339 = (v8648 + v8640)
  t340 = (v8662 - v8630)
  t341 = (v9141 - v8630)
  t342 = (v9167 + v9159)
  t343 = (v8630 + v9177)
  t344 = (v9195 + v9207)
  t345 = (v9240 & v9250)
  t346 = (v9275 >> 0x29)
  t347 = zext<?>(v9286)
  t348 = zext<?>(v9302)
  t349 = zext<?>(v9326)
  t350 = (v9327 << 0x29)
  t351 = (v9362 + v9177)
  t352 = (v9355 - v9364)
  t353 = (v9391 + v9383)
  t354 = (v9229 - v9342)
  t355 = (v9422 * v9424)
  t356 = (v9430 + v9426)
  t357 = (v9401 * v9444)
  t358 = (v9466 - v9349)
  t359 = (v9468 - v9451)
  t360 = (v9451 + v9349)
  t361 = (v9528 - v9530)
  t362 = (v9532 * v9547)
  t363 = (v9554 + v9530)
  t364 = (v9577 - v9349)
  t365 = (v9579 * v9547)
  t366 = (v9587 + v9349)
  t367 = (v9619 - v9612)
  t368 = (v9629 + v9621)
  t369 = (v9631 * v9547)
  t370 = (v9641 + v9649)
  t371 = (v9674 - v9672)
  t372 = zext<?>(v9709)
  t373 = (v9712 - v9710)
  t374 = (v9714 * v9547)
  t375 = (v9722 + v9710)
  t376 = (v9745 - v9707)
  t377 = (v9778 - v9530)
  t378 = (v9815 * v9444)
  t379 = zext<?>(v9829)
  t380 = (v9832 - v9823)
  t381 = (v9879 - v9827)
  t382 = (v9920 - v9912)
  t383 = (v9930 + v9922)
  t384 = (v9940 + v9912)
  t385 = (v9973 + v8612)
  t386 = (v9996 + v9998)
  t387 = (v9989 - v10000)
  t388 = (v10024 + v10016)
  t389 = (v10046 + v10054)
  t390 = (v10056 + 0x8da4)
  t391 = (v10000 + v10054)
  t392 = (v10124 * v8196)
  t393 = (v10144 + v10136)
  t394 = (v10132 + v9998)
  t395 = (v10182 + v10174)
  t396 = (v10184 + v9217)
  t397 = concat(extract<63:8>(v10260), 0x1)
  t398 = (v10232 * v10418)
  t399 = (v10424 >> 0x20)
  t400 = (v10433 >> 0x3c)
  t401 = (v10426 >> (zext<64>(extract<7:0>(v10435)) & 0x3f))
  t402 = (v10442 ^ v10420)
  t403 = (v10449 * v10418)
  t404 = (v10456 ^ v10408)
  t405 = (0x23e0 + v10474)
  t406 = (v10497 * v10460)
  t407 = (v10503 ^ v10408)
  t408 = (v10505 ^ v10499)
  t409 = (v10519 * v10460)
  t410 = (v10525 - v10521)
  t411 = extract<63:56>(v2059)
  t412 = extract<55:48>(v2059)
  t413 = extract<47:40>(v2059)
  t414 = extract<39:32>(v2059)
  t415 = extract<31:24>(v2059)
  t416 = extract<23:16>(v2059)
  t417 = extract<15:8>(v2059)
  t418 = extract<63:56>(v2050)
  t419 = extract<55:48>(v2050)
  t420 = extract<47:40>(v2050)
  t421 = extract<39:32>(v2050)
  t422 = extract<31:24>(v2050)
  t423 = extract<23:16>(v2050)
  t424 = extract<15:8>(v2050)
  t425 = extract<63:56>(v2056)
  t426 = extract<55:48>(v2056)
  t427 = extract<47:40>(v2056)
  t428 = extract<39:32>(v2056)
  t429 = extract<31:24>(v2056)
  t430 = extract<23:16>(v2056)
  t431 = extract<15:8>(v2056)
  t432 = extract<63:56>(v2048)
  t433 = extract<55:48>(v2048)
  t434 = extract<47:40>(v2048)
  t435 = extract<39:32>(v2048)
  t436 = extract<31:24>(v2048)
  t437 = extract<23:16>(v2048)
  t438 = extract<15:8>(v2048)
  t439 = extract<63:56>(v2049)
  t440 = extract<55:48>(v2049)
  t441 = extract<47:40>(v2049)
  t442 = extract<39:32>(v2049)
  t443 = extract<31:24>(v2049)
  t444 = extract<23:16>(v2049)
  t445 = extract<15:8>(v2049)
  t446 = extract<63:56>(v2055)
  t447 = extract<55:48>(v2055)
  t448 = extract<47:40>(v2055)
  t449 = extract<39:32>(v2055)
  t450 = extract<31:24>(v2055)
  t451 = extract<23:16>(v2055)
  t452 = extract<15:8>(v2055)
  t453 = extract<63:56>(v2054)
  t454 = extract<55:48>(v2054)
  t455 = extract<47:40>(v2054)
  t456 = extract<39:32>(v2054)
  t457 = extract<31:24>(v2054)
  t458 = extract<23:16>(v2054)
  t459 = extract<15:8>(v2054)
  t460 = extract<63:56>(v2051)
  t461 = extract<55:48>(v2051)
  t462 = extract<47:40>(v2051)
  t463 = extract<39:32>(v2051)
  t464 = extract<31:24>(v2051)
  t465 = extract<23:16>(v2051)
  t466 = extract<15:8>(v2051)
  t467 = extract<63:56>(v2247)
  t468 = extract<55:48>(v2247)
  t469 = extract<47:40>(v2247)
  t470 = extract<39:32>(v2247)
  t471 = extract<31:24>(v2247)
  t472 = extract<23:16>(v2247)
  t473 = extract<15:8>(v2247)
  t474 = extract<63:56>(v2058)
  t475 = extract<55:48>(v2058)
  t476 = extract<47:40>(v2058)
  t477 = extract<39:32>(v2058)
  t478 = extract<31:24>(v2058)
  t479 = extract<23:16>(v2058)
  t480 = extract<15:8>(v2058)
  t481 = extract<63:56>(v2053)
  t482 = extract<55:48>(v2053)
  t483 = extract<47:40>(v2053)
  t484 = extract<39:32>(v2053)
  t485 = extract<31:24>(v2053)
  t486 = extract<23:16>(v2053)
  t487 = extract<15:8>(v2053)
  t488 = extract<63:56>(v2057)
  t489 = extract<55:48>(v2057)
  t490 = extract<47:40>(v2057)
  t491 = extract<39:32>(v2057)
  t492 = extract<31:24>(v2057)
  t493 = extract<23:16>(v2057)
  t494 = extract<15:8>(v2057)
  t495 = extract<63:56>(v2820)
  t496 = extract<55:48>(v2820)
  t497 = extract<47:40>(v2820)
  t498 = extract<39:32>(v2820)
  t499 = extract<31:24>(v2820)
  t500 = extract<23:16>(v2820)
  t501 = extract<15:8>(v2820)
  t502 = extract<63:56>(v2846)
  t503 = extract<55:48>(v2846)
  t504 = extract<47:40>(v2846)
  t505 = extract<39:32>(v2846)
  t506 = extract<31:24>(v2846)
  t507 = extract<23:16>(v2846)
  t508 = extract<15:8>(v2846)
  t509 = extract<63:56>(v2923)
  t510 = extract<55:48>(v2923)
  t511 = extract<47:40>(v2923)
  t512 = extract<39:32>(v2923)
  t513 = extract<31:24>(v2923)
  t514 = extract<23:16>(v2923)
  t515 = extract<15:8>(v2923)
  t516 = extract<63:56>(v2956)
  t517 = extract<55:48>(v2956)
  t518 = extract<47:40>(v2956)
  t519 = extract<39:32>(v2956)
  t520 = extract<31:24>(v2956)
  t521 = extract<23:16>(v2956)
  t522 = extract<15:8>(v2956)
  t523 = extract<63:56>(v2971)
  t524 = extract<55:48>(v2971)
  t525 = extract<47:40>(v2971)
  t526 = extract<39:32>(v2971)
  t527 = extract<31:24>(v2971)
  t528 = extract<23:16>(v2971)
  t529 = extract<15:8>(v2971)
  t530 = extract<63:56>(v2984)
  t531 = extract<55:48>(v2984)
  t532 = extract<47:40>(v2984)
  t533 = extract<39:32>(v2984)
  t534 = extract<31:24>(v2984)
  t535 = extract<23:16>(v2984)
  t536 = extract<15:8>(v2984)
  t537 = extract<63:56>(v2997)
  t538 = extract<55:48>(v2997)
  t539 = extract<47:40>(v2997)
  t540 = extract<39:32>(v2997)
  t541 = extract<31:24>(v2997)
  t542 = extract<23:16>(v2997)
  t543 = extract<15:8>(v2997)
  t544 = extract<63:56>(v2969)
  t545 = extract<55:48>(v2969)
  t546 = extract<47:40>(v2969)
  t547 = extract<39:32>(v2969)
  t548 = extract<31:24>(v2969)
  t549 = extract<23:16>(v2969)
  t550 = extract<15:8>(v2969)
  t551 = extract<63:56>(v3023)
  t552 = extract<55:48>(v3023)
  t553 = extract<47:40>(v3023)
  t554 = extract<39:32>(v3023)
  t555 = extract<31:24>(v3023)
  t556 = extract<23:16>(v3023)
  t557 = extract<15:8>(v3023)
  t558 = extract<63:56>(v3570)
  t559 = extract<55:48>(v3570)
  t560 = extract<47:40>(v3570)
  t561 = extract<39:32>(v3570)
  t562 = extract<31:24>(v3570)
  t563 = extract<23:16>(v3570)
  t564 = extract<15:8>(v3570)
  t565 = (v3610 - 0xc)
  t566 = (extract<31:0>(v3593) + zext<?>(v3619))
  t567 = extract<31:0>((0x10 + v2969))
  t568 = (v3828 & 0x7ffffff)
  t569 = (v3831 - 0x10)
  t570 = (extract<31:0>(v3843) + extract<31:0>(v3865))
  t571 = (v3867 & 0x7ffffff)
  t572 = (extract<31:0>(v3915) & extract<31:0>(v3865))
  t573 = (v3917 + extract<31:0>(v3894))
  t574 = extract<63:56>(v4114)
  t575 = extract<55:48>(v4114)
  t576 = extract<47:40>(v4114)
  t577 = extract<39:32>(v4114)
  t578 = extract<31:24>(v4114)
  t579 = extract<23:16>(v4114)
  t580 = extract<15:8>(v4114)
  t581 = ((((extract<7:0>(v4357) - 0x28) + 0x9e) + 0x28) + 0x62)
  t582 = (v4466 - v4473)
  t583 = (extract<31:0>(v4490) & extract<31:0>(v4413))
  t584 = extract<63:56>(v4533)
  t585 = extract<55:48>(v4533)
  t586 = extract<47:40>(v4533)
  t587 = extract<39:32>(v4533)
  t588 = extract<31:24>(v4532)
  t589 = extract<23:16>(v4532)
  t590 = extract<15:8>(v4532)
  t591 = extract<63:56>(v3841)
  t592 = extract<55:48>(v3841)
  t593 = extract<47:40>(v3841)
  t594 = extract<39:32>(v3841)
  t595 = extract<31:24>(v3841)
  t596 = extract<23:16>(v3841)
  t597 = extract<15:8>(v3841)
  t598 = (extract<31:0>(v4833) & 0x1)
  t599 = extract<63:56>(v4876)
  t600 = extract<55:48>(v4876)
  t601 = extract<47:40>(v4876)
  t602 = extract<39:32>(v4876)
  t603 = extract<31:24>(v4875)
  t604 = extract<23:16>(v4875)
  t605 = extract<15:8>(v4875)
  t606 = extract<63:56>(v5103)
  t607 = extract<55:48>(v5103)
  t608 = extract<47:40>(v5103)
  t609 = extract<39:32>(v5103)
  t610 = extract<31:24>(v5103)
  t611 = extract<23:16>(v5103)
  t612 = extract<15:8>(v5103)
  t613 = extract<63:56>(v5143)
  t614 = extract<55:48>(v5143)
  t615 = extract<47:40>(v5143)
  t616 = extract<39:32>(v5143)
  t617 = extract<31:24>(v5143)
  t618 = extract<23:16>(v5143)
  t619 = extract<15:8>(v5143)
  t620 = extract<63:56>(v5290)
  t621 = extract<55:48>(v5290)
  t622 = extract<47:40>(v5290)
  t623 = extract<39:32>(v5290)
  t624 = extract<31:24>(v5290)
  t625 = extract<23:16>(v5290)
  t626 = extract<15:8>(v5290)
  t627 = extract<63:56>(v5954)
  t628 = extract<55:48>(v5954)
  t629 = extract<47:40>(v5954)
  t630 = extract<39:32>(v5954)
  t631 = extract<31:24>(v5954)
  t632 = extract<23:16>(v5954)
  t633 = extract<15:8>(v5954)
  t634 = extract<63:56>(v6092)
  t635 = extract<55:48>(v6092)
  t636 = extract<47:40>(v6092)
  t637 = extract<39:32>(v6092)
  t638 = extract<31:24>(v6092)
  t639 = extract<23:16>(v6092)
  t640 = extract<15:8>(v6092)
  t641 = extract<63:56>(v6465)
  t642 = extract<55:48>(v6465)
  t643 = extract<47:40>(v6465)
  t644 = extract<39:32>(v6465)
  t645 = extract<31:24>(v6465)
  t646 = extract<23:16>(v6465)
  t647 = extract<15:8>(v6465)
  t648 = extract<63:56>(v6068)
  t649 = extract<55:48>(v6068)
  t650 = extract<47:40>(v6068)
  t651 = extract<39:32>(v6068)
  t652 = extract<31:24>(v6068)
  t653 = extract<23:16>(v6068)
  t654 = extract<15:8>(v6068)
  t655 = extract<63:56>(v6489)
  t656 = extract<55:48>(v6489)
  t657 = extract<47:40>(v6489)
  t658 = extract<39:32>(v6489)
  t659 = extract<31:24>(v6489)
  t660 = extract<23:16>(v6489)
  t661 = extract<15:8>(v6489)
  t662 = extract<63:56>(v6288)
  t663 = extract<55:48>(v6288)
  t664 = extract<47:40>(v6288)
  t665 = extract<39:32>(v6288)
  t666 = extract<31:24>(v6288)
  t667 = extract<23:16>(v6288)
  t668 = extract<15:8>(v6288)
  t669 = extract<63:56>(v6414)
  t670 = extract<55:48>(v6414)
  t671 = extract<47:40>(v6414)
  t672 = extract<39:32>(v6414)
  t673 = extract<31:24>(v6414)
  t674 = extract<23:16>(v6414)
  t675 = extract<15:8>(v6414)
  t676 = ((((v6461 == 0) ? 0x1 : 0x0) | 0x1) & 0xf1)
  t677 = zext<?>(v6540)
  t678 = extract<63:56>(v6555)
  t679 = extract<55:48>(v6555)
  t680 = extract<47:40>(v6555)
  t681 = extract<39:32>(v6555)
  t682 = extract<31:24>(v6555)
  t683 = extract<23:16>(v6555)
  t684 = extract<15:8>(v6555)
  t685 = extract<63:56>(v6590)
  t686 = extract<55:48>(v6590)
  t687 = extract<47:40>(v6590)
  t688 = extract<39:32>(v6590)
  t689 = extract<31:24>(v6590)
  t690 = extract<23:16>(v6590)
  t691 = extract<15:8>(v6590)
  t692 = extract<63:56>(v6625)
  t693 = extract<55:48>(v6625)
  t694 = extract<47:40>(v6625)
  t695 = extract<39:32>(v6625)
  t696 = extract<31:24>(v6625)
  t697 = extract<23:16>(v6625)
  t698 = extract<15:8>(v6625)
  t699 = extract<63:56>(v6658)
  t700 = extract<55:48>(v6658)
  t701 = extract<47:40>(v6658)
  t702 = extract<39:32>(v6658)
  t703 = extract<31:24>(v6658)
  t704 = extract<23:16>(v6658)
  t705 = extract<15:8>(v6658)
  t706 = extract<63:56>(v6691)
  t707 = extract<55:48>(v6691)
  t708 = extract<47:40>(v6691)
  t709 = extract<39:32>(v6691)
  t710 = extract<31:24>(v6691)
  t711 = extract<23:16>(v6691)
  t712 = extract<15:8>(v6691)
  t713 = extract<63:56>(v6726)
  t714 = extract<55:48>(v6726)
  t715 = extract<47:40>(v6726)
  t716 = extract<39:32>(v6726)
  t717 = extract<31:24>(v6726)
  t718 = extract<23:16>(v6726)
  t719 = extract<15:8>(v6726)
  t720 = extract<63:56>(v6957)
  t721 = extract<55:48>(v6957)
  t722 = extract<47:40>(v6957)
  t723 = extract<39:32>(v6957)
  t724 = extract<31:24>(v6957)
  t725 = extract<23:16>(v6957)
  t726 = extract<15:8>(v6957)
  t727 = extract<63:56>(v6984)
  t728 = extract<55:48>(v6984)
  t729 = extract<47:40>(v6984)
  t730 = extract<39:32>(v6984)
  t731 = extract<31:24>(v6984)
  t732 = extract<23:16>(v6984)
  t733 = extract<15:8>(v6984)
  t734 = extract<63:56>(v6997)
  t735 = extract<55:48>(v6997)
  t736 = extract<47:40>(v6997)
  t737 = extract<39:32>(v6997)
  t738 = extract<31:24>(v6997)
  t739 = extract<23:16>(v6997)
  t740 = extract<15:8>(v6997)
  t741 = extract<63:56>(v7010)
  t742 = extract<55:48>(v7010)
  t743 = extract<47:40>(v7010)
  t744 = extract<39:32>(v7010)
  t745 = extract<31:24>(v7010)
  t746 = extract<23:16>(v7010)
  t747 = extract<15:8>(v7010)
  t748 = extract<63:56>(v7036)
  t749 = extract<55:48>(v7036)
  t750 = extract<47:40>(v7036)
  t751 = extract<39:32>(v7036)
  t752 = extract<31:24>(v7036)
  t753 = extract<23:16>(v7036)
  t754 = extract<15:8>(v7036)
  t755 = extract<63:56>(v7049)
  t756 = extract<55:48>(v7049)
  t757 = extract<47:40>(v7049)
  t758 = extract<39:32>(v7049)
  t759 = extract<31:24>(v7049)
  t760 = extract<23:16>(v7049)
  t761 = extract<15:8>(v7049)
  t762 = extract<63:56>(v7126)
  t763 = extract<55:48>(v7126)
  t764 = extract<47:40>(v7126)
  t765 = extract<39:32>(v7126)
  t766 = extract<31:24>(v7126)
  t767 = extract<23:16>(v7126)
  t768 = extract<15:8>(v7126)
  t769 = extract<63:56>(v7163)
  t770 = extract<55:48>(v7163)
  t771 = extract<47:40>(v7163)
  t772 = extract<39:32>(v7163)
  t773 = extract<31:24>(v7163)
  t774 = extract<23:16>(v7163)
  t775 = extract<15:8>(v7163)
  t776 = extract<63:56>(v7176)
  t777 = extract<55:48>(v7176)
  t778 = extract<47:40>(v7176)
  t779 = extract<39:32>(v7176)
  t780 = extract<31:24>(v7176)
  t781 = extract<23:16>(v7176)
  t782 = extract<15:8>(v7176)
  t783 = extract<63:56>(v7189)
  t784 = extract<55:48>(v7189)
  t785 = extract<47:40>(v7189)
  t786 = extract<39:32>(v7189)
  t787 = extract<31:24>(v7189)
  t788 = extract<23:16>(v7189)
  t789 = extract<15:8>(v7189)
  t790 = extract<63:56>(v7204)
  t791 = extract<55:48>(v7204)
  t792 = extract<47:40>(v7204)
  t793 = extract<39:32>(v7204)
  t794 = extract<31:24>(v7204)
  t795 = extract<23:16>(v7204)
  t796 = extract<15:8>(v7204)
  t797 = extract<63:56>(v7202)
  t798 = extract<55:48>(v7202)
  t799 = extract<47:40>(v7202)
  t800 = extract<39:32>(v7202)
  t801 = extract<31:24>(v7202)
  t802 = extract<23:16>(v7202)
  t803 = extract<15:8>(v7202)
  t804 = extract<63:56>(v8079)
  t805 = extract<55:48>(v8079)
  t806 = extract<47:40>(v8079)
  t807 = extract<39:32>(v8079)
  t808 = extract<31:24>(v8079)
  t809 = extract<23:16>(v8079)
  t810 = extract<15:8>(v8079)
  t811 = (v8174 - v8181)
  t812 = (extract<31:0>(v8193) & extract<31:0>(v8121))
  t813 = extract<63:56>(v8196)
  t814 = extract<55:48>(v8196)
  t815 = extract<47:40>(v8196)
  t816 = extract<39:32>(v8196)
  t817 = extract<31:24>(v8195)
  t818 = extract<23:16>(v8195)
  t819 = extract<15:8>(v8195)
  t820 = extract<63:56>(v8612)
  t821 = extract<55:48>(v8612)
  t822 = extract<47:40>(v8612)
  t823 = extract<39:32>(v8612)
  t824 = extract<31:24>(v8612)
  t825 = extract<23:16>(v8612)
  t826 = extract<15:8>(v8612)
  t827 = extract<31:0>(v9277)
  t828 = (extract<31:0>(v9277) + zext<?>(v9296))
  t829 = (v9302 - (v9286 + zext<?>(v9320)))
  t830 = extract<63:56>(v9364)
  t831 = extract<55:48>(v9364)
  t832 = extract<47:40>(v9364)
  t833 = extract<39:32>(v9364)
  t834 = extract<31:24>(v9364)
  t835 = extract<23:16>(v9364)
  t836 = extract<15:8>(v9364)
  t837 = extract<63:56>(v9217)
  t838 = extract<55:48>(v9217)
  t839 = extract<47:40>(v9217)
  t840 = extract<39:32>(v9217)
  t841 = extract<31:24>(v9217)
  t842 = extract<23:16>(v9217)
  t843 = extract<15:8>(v9217)
  t844 = extract<63:56>(v9496)
  t845 = extract<55:48>(v9496)
  t846 = extract<47:40>(v9496)
  t847 = extract<39:32>(v9496)
  t848 = extract<31:24>(v9496)
  t849 = extract<23:16>(v9496)
  t850 = extract<15:8>(v9496)
  t851 = extract<63:56>(v9558)
  t852 = extract<55:48>(v9558)
  t853 = extract<47:40>(v9558)
  t854 = extract<39:32>(v9558)
  t855 = extract<31:24>(v9558)
  t856 = extract<23:16>(v9558)
  t857 = extract<15:8>(v9558)
  t858 = extract<63:56>(v9591)
  t859 = extract<55:48>(v9591)
  t860 = extract<47:40>(v9591)
  t861 = extract<39:32>(v9591)
  t862 = extract<31:24>(v9591)
  t863 = extract<23:16>(v9591)
  t864 = extract<15:8>(v9591)
  t865 = extract<63:56>(v9653)
  t866 = extract<55:48>(v9653)
  t867 = extract<47:40>(v9653)
  t868 = extract<39:32>(v9653)
  t869 = extract<31:24>(v9653)
  t870 = extract<23:16>(v9653)
  t871 = extract<15:8>(v9653)
  t872 = extract<63:56>(v9688)
  t873 = extract<55:48>(v9688)
  t874 = extract<47:40>(v9688)
  t875 = extract<39:32>(v9688)
  t876 = extract<31:24>(v9688)
  t877 = extract<23:16>(v9688)
  t878 = extract<15:8>(v9688)
  t879 = extract<31:0>(v9707)
  t880 = extract<63:56>(v9726)
  t881 = extract<55:48>(v9726)
  t882 = extract<47:40>(v9726)
  t883 = extract<39:32>(v9726)
  t884 = extract<31:24>(v9726)
  t885 = extract<23:16>(v9726)
  t886 = extract<15:8>(v9726)
  t887 = extract<63:56>(v9759)
  t888 = extract<55:48>(v9759)
  t889 = extract<47:40>(v9759)
  t890 = extract<39:32>(v9759)
  t891 = extract<31:24>(v9759)
  t892 = extract<23:16>(v9759)
  t893 = extract<15:8>(v9759)
  t894 = extract<63:56>(v9792)
  t895 = extract<55:48>(v9792)
  t896 = extract<47:40>(v9792)
  t897 = extract<39:32>(v9792)
  t898 = extract<31:24>(v9792)
  t899 = extract<23:16>(v9792)
  t900 = extract<15:8>(v9792)
  t901 = extract<31:0>(v9827)
  t902 = extract<63:56>(v9860)
  t903 = extract<55:48>(v9860)
  t904 = extract<47:40>(v9860)
  t905 = extract<39:32>(v9860)
  t906 = extract<31:24>(v9860)
  t907 = extract<23:16>(v9860)
  t908 = extract<15:8>(v9860)
  t909 = extract<63:56>(v9893)
  t910 = extract<55:48>(v9893)
  t911 = extract<47:40>(v9893)
  t912 = extract<39:32>(v9893)
  t913 = extract<31:24>(v9893)
  t914 = extract<23:16>(v9893)
  t915 = extract<15:8>(v9893)
  t916 = extract<63:56>(v9954)
  t917 = extract<55:48>(v9954)
  t918 = extract<47:40>(v9954)
  t919 = extract<39:32>(v9954)
  t920 = extract<31:24>(v9954)
  t921 = extract<23:16>(v9954)
  t922 = extract<15:8>(v9954)
  t923 = extract<63:56>(v10064)
  t924 = extract<55:48>(v10064)
  t925 = extract<47:40>(v10064)
  t926 = extract<39:32>(v10064)
  t927 = extract<31:24>(v10064)
  t928 = extract<23:16>(v10064)
  t929 = extract<15:8>(v10064)
  t930 = extract<63:56>(v10105)
  t931 = extract<55:48>(v10105)
  t932 = extract<47:40>(v10105)
  t933 = extract<39:32>(v10105)
  t934 = extract<31:24>(v10105)
  t935 = extract<23:16>(v10105)
  t936 = extract<15:8>(v10105)
  t937 = extract<63:56>(v10248)
  t938 = extract<55:48>(v10248)
  t939 = extract<47:40>(v10248)
  t940 = extract<39:32>(v10248)
  t941 = extract<31:24>(v10248)
  t942 = extract<23:16>(v10248)
  t943 = extract<15:8>(v10248)
  t944 = extract<63:56>(v10252)
  t945 = extract<55:48>(v10252)
  t946 = extract<47:40>(v10252)
  t947 = extract<39:32>(v10252)
  t948 = extract<31:24>(v10252)
  t949 = extract<23:16>(v10252)
  t950 = extract<15:8>(v10252)
  t951 = extract<63:56>(v10272)
  t952 = extract<55:48>(v10272)
  t953 = extract<47:40>(v10272)
  t954 = extract<39:32>(v10272)
  t955 = extract<31:24>(v10272)
  t956 = extract<23:16>(v10272)
  t957 = extract<15:8>(v10272)
  t958 = extract<63:56>(v10268)
  t959 = extract<55:48>(v10268)
  t960 = extract<47:40>(v10268)
  t961 = extract<39:32>(v10268)
  t962 = extract<31:24>(v10268)
  t963 = extract<23:16>(v10268)
  t964 = extract<15:8>(v10268)
  t965 = extract<63:56>(v10226)
  t966 = extract<55:48>(v10226)
  t967 = extract<47:40>(v10226)
  t968 = extract<39:32>(v10226)
  t969 = extract<31:24>(v10226)
  t970 = extract<23:16>(v10226)
  t971 = extract<15:8>(v10226)
  t972 = extract<63:56>(v10282)
  t973 = extract<55:48>(v10282)
  t974 = extract<47:40>(v10282)
  t975 = extract<39:32>(v10282)
  t976 = extract<31:24>(v10282)
  t977 = extract<23:16>(v10282)
  t978 = extract<15:8>(v10282)
  t979 = extract<63:56>(v10260)
  t980 = extract<55:48>(v10260)
  t981 = extract<47:40>(v10260)
  t982 = extract<39:32>(v10260)
  t983 = extract<31:24>(v10260)
  t984 = extract<23:16>(v10260)
  t985 = extract<15:8>(v10260)
  t986 = extract<31:24>(v10254)
  t987 = extract<23:16>(v10254)
  t988 = extract<15:8>(v10254)
  t989 = extract<31:0>(v10254)
  t990 = extract<7:0>(v10254)
  t991 = extract<7:0>(v10521)
  t992 = (0x2 * extract<7:0>(v10521))
  t993 = (0x3 * extract<7:0>(v10521))
  t994 = (0x4 * extract<7:0>(v10521))
  t995 = (0x5 * extract<7:0>(v10521))
  t996 = (0x6 * extract<7:0>(v10521))
  t997 = (0x7 * extract<7:0>(v10521))
  t998 = (0x8 * extract<7:0>(v10521))
  t999 = (0x9 * extract<7:0>(v10521))
  t1000 = (0xa * extract<7:0>(v10521))
  t1001 = (0xb * extract<7:0>(v10521))
  t1002 = (0xc * extract<7:0>(v10521))
  t1003 = (0xd * extract<7:0>(v10521))
  t1004 = (0xe * extract<7:0>(v10521))
  t1005 = (0xf * extract<7:0>(v10521))
  t1006 = (0x10 * extract<7:0>(v10521))
  t1007 = (0x11 * extract<7:0>(v10521))
  t1008 = (0x12 * extract<7:0>(v10521))
  t1009 = (0x13 * extract<7:0>(v10521))
  t1010 = (0x14 * extract<7:0>(v10521))
  t1011 = (0x15 * extract<7:0>(v10521))
  t1012 = (0x16 * extract<7:0>(v10521))
  t1013 = (0x17 * extract<7:0>(v10521))
  t1014 = (0x18 * extract<7:0>(v10521))
  t1015 = (0x19 * extract<7:0>(v10521))
  t1016 = (0x1a * extract<7:0>(v10521))
  t1017 = (0x1b * extract<7:0>(v10521))
  t1018 = (0x1c * extract<7:0>(v10521))
  t1019 = (0x1d * extract<7:0>(v10521))
  t1020 = (0x1e * extract<7:0>(v10521))
  t1021 = (0x1f * extract<7:0>(v10521))
  t1022 = (0x20 * extract<7:0>(v10521))
  t1023 = (0x21 * extract<7:0>(v10521))
  t1024 = (0x22 * extract<7:0>(v10521))
  t1025 = (0x23 * extract<7:0>(v10521))
  t1026 = (0x24 * extract<7:0>(v10521))
  t1027 = (0x25 * extract<7:0>(v10521))
  t1028 = (0x26 * extract<7:0>(v10521))
  t1029 = (0x27 * extract<7:0>(v10521))
  t1030 = (0x28 * extract<7:0>(v10521))
  t1031 = (0x29 * extract<7:0>(v10521))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c8d99: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b9d350: mov rbp, rsp
    rbp = v2783;

    // 0x180b9d35a: mov r14, r12
    r14 = v2673;

    // 0x180b9d35d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b9d368: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180b9d374: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b9d37d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b9d386: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180b9d38e: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x180b9d3be: mov r9, rcx
    r9 = v2891;

    // 0x180b9d3c4: mov rsi, r9
    rsi = v2895;

    // 0x180b9d3d7: mov rsi, qword ptr [r14 + 0x80]
    rsi = v2049;

    // 0x180b9d3e5: imul r8, r13
    r8 = v2915;

    // 0x180b9d3ef: mov r10, qword ptr [r14 + 0xa0]
    r10 = v2055;

    // 0x180b9d3fd: mov rax, qword ptr [r14 + 0xb8]
    rax = v2054;

    // 0x180b9d404: mov rdx, qword ptr [r14 + 0xc8]
    rdx = v2051;

    // 0x180b9d40f: mov rbx, qword ptr [r14 + 0xf0]
    rbx = v2247;

    // 0x180b9d41d: mov rdx, qword ptr [r14 + 0x120]
    rdx = v2058;

    // 0x180b9d428: mov rsi, qword ptr [r14 + 0x170]
    rsi = v2411;

    // 0x180b9d433: mov rsi, qword ptr [r14 + 0x178]
    rsi = v2057;

    // 0x180b9d43a: mov r8, qword ptr [r14 + 0x198]
    r8 = v2729;

    // 0x180b9d44f: mov r14, qword ptr [r14 + 0x38]
    r14 = v2050;

    // 0x180b9d46e: mov r8, r9
    r8 = v2895;

    // 0x180b9d481: imul r10, r13
    r10 = v3085;

    // 0x180b9d4a6: mov r8, r9
    r8 = v2895;

    // 0x180b9d4b9: imul r10, r13
    r10 = v3147;

    // 0x180b9d4de: mov r8, r9
    r8 = v2895;

    // 0x180b9d4f1: imul r10, r13
    r10 = v3209;

    // 0x180b9d516: mov r8, r9
    r8 = v2895;

    // 0x180b9d529: imul r10, r13
    r10 = v3271;

    // 0x180b9d54e: mov rdi, r9
    rdi = v2895;

    // 0x180b9d561: imul r8, r13
    r8 = v3333;

    // 0x180b9d586: mov rdi, r9
    rdi = v2895;

    // 0x180b9d5c3: imul r8, r13
    r8 = v3395;

    // 0x180b9d5d8: mov rsi, rcx
    rsi = v2891;

    // 0x180b9d5db: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2833;

    // 0x180b9d5e2: mov r10, rsi
    r10 = v3468;

    // 0x180b9d5f5: imul r11, r13
    r11 = v3488;

    // 0x180b9d635: add r14, rdi
    r14 = t1;

    // 0x180b9d63c: mov r8, qword ptr [rbp - 0x30]
    r8 = v2846;

    // 0x180b9d640: mov rdi, r8
    rdi = v3589;

    // 0x180b9d643: shr rdi, 0x23
    rdi = t2;

    // 0x180b9d647: add r8, 0xc
    r8 = t3;

    // 0x180b9d655: and r8, r10
    r8 = t4;

    // 0x180b9d65c: adc edi, 0
    rdi = t5;

    // 0x180b9d65f: shl rdi, 0x23
    rdi = t6;

    // 0x180b9d663: or rdi, r8
    rdi = t7;

    // 0x180b9d666: sub rcx, rdi
    rcx = t8;

    // 0x180b9d669: imul rcx, r13
    rcx = v3648;

    // 0x180b9d694: imul rdi, r13
    rdi = v3692;

    // 0x180b9d6a8: mov rdx, qword ptr [rsi + rcx]
    rdx = v3413;

    // 0x180b9d6c0: mov rcx, r9
    rcx = v2895;

    // 0x180b9d6d3: imul rsi, r13
    rsi = v3756;

    // 0x180b9d6fa: lea ecx, [rax + 0x10]
    rcx = t9;

    // 0x180b9d6fd: and ecx, 0x7ffffff
    rcx = t10;

    // 0x180b9d703: mov rsi, rax
    rsi = v2969;

    // 0x180b9d706: mov r11, rax
    r11 = v2969;

    // 0x180b9d709: shr rsi, 0x1b
    rsi = t11;

    // 0x180b9d712: setb dil
    rdi = t12;

    // 0x180b9d716: add esi, edi
    rsi = t13;

    // 0x180b9d718: mov r8, rsi
    r8 = v3868;

    // 0x180b9d71b: shl r8, 0x1b
    r8 = t14;

    // 0x180b9d71f: or rcx, r8
    rcx = t15;

    // 0x180b9d722: mov r8, rax
    r8 = v2969;

    // 0x180b9d725: shr r8, 0x36
    r8 = t16;

    // 0x180b9d732: sete r10b
    r10 = t17;

    // 0x180b9d736: and r10d, edi
    r10 = t18;

    // 0x180b9d739: add r10d, r8d
    r10 = t19;

    // 0x180b9d746: and rdi, rcx
    rdi = t20;

    // 0x180b9d756: mov rcx, rsi
    rcx = v3945;

    // 0x180b9d75c: add rcx, rdi
    rcx = t21;

    // 0x180b9d75f: shl r10, 0x36
    r10 = t22;

    // 0x180b9d763: add rcx, r10
    rcx = t23;

    // 0x180b9d766: imul rcx, r13
    rcx = v3978;

    // 0x180b9d78d: mov r10, rax
    r10 = v4021;

    // 0x180b9d79a: sub rsi, rcx
    rsi = t24;

    // 0x180b9d79d: add rdx, rcx
    rdx = t25;

    // 0x180b9d7aa: mov r9, qword ptr [rbp - 0x70]
    r9 = v2971;

    // 0x180b9d7ae: mov r8, r9
    r8 = v4070;

    // 0x180b9d7b1: xor r8, rdi
    r8 = t26;

    // 0x180b9d7b4: imul r8, rdi
    r8 = t27;

    // 0x180b9d7b8: mov rcx, r8
    rcx = v4081;

    // 0x180b9d7bb: shr rcx, 0x3c
    rcx = t28;

    // 0x180b9d7bf: mov rax, r8
    rax = v4081;

    // 0x180b9d7c2: shr rax, 0x20
    rax = t29;

    // 0x180b9d7c6: shr rax, cl
    rax = t30;

    // 0x180b9d7cd: add rdx, rsi
    rdx = v4060;

    // 0x180b9d7d4: xor rax, r8
    rax = t31;

    // 0x180b9d7d7: imul rax, rdi
    rax = t32;

    // 0x180b9d7e5: mov r8, r9
    r8 = v4070;

    // 0x180b9d7e8: mov r10, r9
    r10 = v4070;

    // 0x180b9d7eb: xor r8, rdi
    r8 = t33;

    // 0x180b9d7ee: imul r8, rdi
    r8 = t34;

    // 0x180b9d7f2: mov rcx, r8
    rcx = v4157;

    // 0x180b9d7f5: shr rcx, 0x3c
    rcx = t35;

    // 0x180b9d7f9: mov rsi, r8
    rsi = v4157;

    // 0x180b9d7fc: shr rsi, 0x20
    rsi = t36;

    // 0x180b9d800: shr rsi, cl
    rsi = t37;

    // 0x180b9d803: xor rsi, r8
    rsi = t38;

    // 0x180b9d806: imul rsi, rdi
    rsi = t39;

    // 0x180b9d80a: xor rax, rsi
    rax = t40;

    // 0x180b9d817: xor r9, r8
    r9 = t41;

    // 0x180b9d81a: imul r9, r8
    r9 = t42;

    // 0x180b9d81e: mov rcx, r9
    rcx = v4213;

    // 0x180b9d821: shr rcx, 0x3c
    rcx = t43;

    // 0x180b9d825: mov rdi, r9
    rdi = v4213;

    // 0x180b9d828: shr rdi, 0x20
    rdi = t44;

    // 0x180b9d82c: shr rdi, cl
    rdi = t45;

    // 0x180b9d839: add rbx, rax
    rbx = t46;

    // 0x180b9d83c: xor rdi, r9
    rdi = t47;

    // 0x180b9d83f: imul rdi, r8
    rdi = t48;

    // 0x180b9d843: xor rdi, rsi
    rdi = t49;

    // 0x180b9d850: mov r8, r10
    r8 = v4148;

    // 0x180b9d853: xor r8, rax
    r8 = t50;

    // 0x180b9d856: imul r8, rax
    r8 = t51;

    // 0x180b9d85a: mov rcx, r8
    rcx = v4281;

    // 0x180b9d85d: shr rcx, 0x3c
    rcx = t52;

    // 0x180b9d861: mov r9, r8
    r9 = v4281;

    // 0x180b9d864: shr r9, 0x20
    r9 = t53;

    // 0x180b9d868: shr r9, cl
    r9 = t54;

    // 0x180b9d875: xor rcx, rdi
    rcx = t55;

    // 0x180b9d878: xor r9, r8
    r9 = t56;

    // 0x180b9d87b: imul r9, rax
    r9 = t57;

    // 0x180b9d87f: xor r9, rsi
    r9 = t58;

    // 0x180b9d88c: xor rdi, r9
    rdi = t59;

    // 0x180b9d88f: mov r15, r12
    r15 = v2861;

    // 0x180b9d899: mov rax, qword ptr [rbp - 0x88]
    rax = v2956;

    // 0x180b9d8a0: sub al, r8b
    rax = t60;

    // 0x180b9d8a3: add al, 0x9e
    rax = t61;

    // 0x180b9d8a5: mul r13b
    rax = t62;

    // 0x180b9d8a8: add al, r8b
    rax = t63;

    // 0x180b9d8ab: add al, 0x62
    rax = t64;

    // 0x180b9d8b2: or rdi, rcx
    rdi = t65;

    // 0x180b9d8b5: sete al
    rax = t66;

    // 0x180b9d8c2: mov r8, r10
    r8 = v4148;

    // 0x180b9d8c5: xor r8, rdi
    r8 = t67;

    // 0x180b9d8c8: imul r8, rdi
    r8 = t68;

    // 0x180b9d8cc: mov rcx, r8
    rcx = v4426;

    // 0x180b9d8cf: shr rcx, 0x3c
    rcx = t69;

    // 0x180b9d8d3: mov r9, r8
    r9 = v4426;

    // 0x180b9d8d6: shr r9, 0x20
    r9 = t70;

    // 0x180b9d8da: shr r9, cl
    r9 = t71;

    // 0x180b9d8dd: xor r9, r8
    r9 = t72;

    // 0x180b9d8e0: imul r9, rdi
    r9 = t73;

    // 0x180b9d8e4: xor r9, rsi
    r9 = t74;

    // 0x180b9d8f6: sete dl
    rdx = t75;

    // 0x180b9d903: mov r8, r11
    r8 = v3841;

    // 0x180b9d906: xor r8, rsi
    r8 = t76;

    // 0x180b9d909: imul r8, rsi
    r8 = t77;

    // 0x180b9d90d: mov rcx, r8
    rcx = v4503;

    // 0x180b9d910: shr rcx, 0x3c
    rcx = t78;

    // 0x180b9d914: mov rdi, r8
    rdi = v4503;

    // 0x180b9d917: shr rdi, 0x20
    rdi = t79;

    // 0x180b9d91b: shr rdi, cl
    rdi = t80;

    // 0x180b9d91e: and edx, eax
    rdx = t81;

    // 0x180b9d924: xor rdi, r8
    rdi = t82;

    // 0x180b9d927: imul rdi, rsi
    rdi = t83;

    // 0x180b9d935: mov r8, r11
    r8 = v3841;

    // 0x180b9d938: xor r8, rsi
    r8 = t84;

    // 0x180b9d93b: imul r8, rsi
    r8 = t85;

    // 0x180b9d93f: mov rcx, r8
    rcx = v4573;

    // 0x180b9d942: shr rcx, 0x3c
    rcx = t86;

    // 0x180b9d946: mov rax, r8
    rax = v4573;

    // 0x180b9d949: shr rax, 0x20
    rax = t87;

    // 0x180b9d94d: shr rax, cl
    rax = t88;

    // 0x180b9d950: xor rax, r8
    rax = t89;

    // 0x180b9d953: imul rax, rsi
    rax = t90;

    // 0x180b9d957: xor rdi, rax
    rdi = t91;

    // 0x180b9d964: xor rsi, rdi
    rsi = t92;

    // 0x180b9d971: mov r9, r11
    r9 = v3841;

    // 0x180b9d974: xor r9, r8
    r9 = t93;

    // 0x180b9d977: imul r9, r8
    r9 = t94;

    // 0x180b9d97b: mov rcx, r9
    rcx = v4640;

    // 0x180b9d97e: shr rcx, 0x3c
    rcx = t95;

    // 0x180b9d982: mov rdi, r9
    rdi = v4640;

    // 0x180b9d985: shr rdi, 0x20
    rdi = t96;

    // 0x180b9d989: shr rdi, cl
    rdi = t97;

    // 0x180b9d98c: xor rdi, r9
    rdi = t98;

    // 0x180b9d98f: imul rdi, r8
    rdi = t99;

    // 0x180b9d993: xor rdi, rax
    rdi = t100;

    // 0x180b9d9a0: mov r9, r11
    r9 = v3841;

    // 0x180b9d9aa: xor r9, r8
    r9 = t101;

    // 0x180b9d9ad: imul r9, r8
    r9 = t102;

    // 0x180b9d9b1: mov rcx, r9
    rcx = v4709;

    // 0x180b9d9b4: shr rcx, 0x3c
    rcx = t103;

    // 0x180b9d9b8: mov r10, r9
    r10 = v4709;

    // 0x180b9d9bb: shr r10, 0x20
    r10 = t104;

    // 0x180b9d9bf: shr r10, cl
    r10 = t105;

    // 0x180b9d9cc: xor rcx, rdi
    rcx = t106;

    // 0x180b9d9cf: or rcx, rsi
    rcx = t107;

    // 0x180b9d9d2: xor r10, r9
    r10 = t108;

    // 0x180b9d9d5: imul r10, r8
    r10 = t109;

    // 0x180b9d9d9: xor r10, rax
    r10 = t110;

    // 0x180b9d9e6: xor rdi, r10
    rdi = t111;

    // 0x180b9d9e9: imul rbx, rdx
    rbx = t112;

    // 0x180b9da01: sub rsi, rbx
    rsi = t113;

    // 0x180b9da04: imul rsi, rdx
    rsi = v4807;

    // 0x180b9da0a: or rdi, rcx
    rdi = t114;

    // 0x180b9da0d: sete dl
    rdx = t115;

    // 0x180b9da1a: mov r8, r11
    r8 = v3841;

    // 0x180b9da1d: xor r8, rdi
    r8 = t116;

    // 0x180b9da20: imul r8, rdi
    r8 = t117;

    // 0x180b9da24: mov rcx, r8
    rcx = v4846;

    // 0x180b9da27: shr rcx, 0x3c
    rcx = t118;

    // 0x180b9da2b: mov r9, r8
    r9 = v4846;

    // 0x180b9da2e: shr r9, 0x20
    r9 = t119;

    // 0x180b9da32: shr r9, cl
    r9 = t120;

    // 0x180b9da35: and edx, r13d
    rdx = t121;

    // 0x180b9da3c: xor r9, r8
    r9 = t122;

    // 0x180b9da3f: imul r9, rdi
    r9 = t123;

    // 0x180b9da43: xor r9, rax
    r9 = t124;

    // 0x180b9da46: add rsi, rbx
    rsi = t125;

    // 0x180b9da49: sub r9, rsi
    r9 = t126;

    // 0x180b9da56: add r12, r9
    r12 = t127;

    // 0x180b9da59: imul r12, rdx
    r12 = t128;

    // 0x180b9da5d: add r12, rsi
    r12 = t129;

    // 0x180b9da6a: mov r8, qword ptr [rbp - 0x50]
    r8 = v2997;

    // 0x180b9da6e: mov rax, r8
    rax = v4952;

    // 0x180b9da71: xor rax, rsi
    rax = t130;

    // 0x180b9da74: imul rax, rsi
    rax = t131;

    // 0x180b9da78: mov rcx, rax
    rcx = v4963;

    // 0x180b9da7b: shr rcx, 0x3c
    rcx = t132;

    // 0x180b9da7f: mov rdx, rax
    rdx = v4963;

    // 0x180b9da82: shr rdx, 0x20
    rdx = t133;

    // 0x180b9da86: shr rdx, cl
    rdx = t134;

    // 0x180b9da89: xor rdx, rax
    rdx = t135;

    // 0x180b9da96: mov r9, r8
    r9 = v4952;

    // 0x180b9da99: xor r9, rdi
    r9 = t136;

    // 0x180b9da9c: imul r9, rdi
    r9 = t137;

    // 0x180b9daa0: mov rcx, r9
    rcx = v5010;

    // 0x180b9daa3: shr rcx, 0x3c
    rcx = t138;

    // 0x180b9daa7: mov rax, r9
    rax = v5010;

    // 0x180b9daaa: shr rax, 0x20
    rax = t139;

    // 0x180b9daae: shr rax, cl
    rax = t140;

    // 0x180b9dab1: imul rdx, rsi
    rdx = t141;

    // 0x180b9dab5: xor rax, r9
    rax = t142;

    // 0x180b9dab8: imul rax, rdi
    rax = t143;

    // 0x180b9dabc: xor rdx, rax
    rdx = t144;

    // 0x180b9dac9: mov rdi, r8
    rdi = v4952;

    // 0x180b9dacc: xor rdi, rsi
    rdi = t145;

    // 0x180b9dacf: imul rdi, rsi
    rdi = t146;

    // 0x180b9dad3: mov rcx, rdi
    rcx = v5072;

    // 0x180b9dad6: shr rcx, 0x3c
    rcx = t147;

    // 0x180b9dada: mov r9, rdi
    r9 = v5072;

    // 0x180b9dadd: shr r9, 0x20
    r9 = t148;

    // 0x180b9dae1: shr r9, cl
    r9 = t149;

    // 0x180b9daee: xor rcx, rdx
    rcx = t150;

    // 0x180b9daf1: mov rdx, rcx
    rdx = v5103;

    // 0x180b9dafb: xor r9, rdi
    r9 = t151;

    // 0x180b9dafe: imul r9, rsi
    r9 = t152;

    // 0x180b9db02: xor r9, rax
    r9 = t153;

    // 0x180b9db0f: xor rsi, r9
    rsi = t154;

    // 0x180b9db1c: mov r9, qword ptr [rbp - 0x20]
    r9 = v4021;

    // 0x180b9db2d: sub rdi, r12
    rdi = t155;

    // 0x180b9db3b: mov r11, rdi
    r11 = v5195;

    // 0x180b9db42: mov rcx, rdx
    rcx = v5110;

    // 0x180b9db45: or rcx, rsi
    rcx = t156;

    // 0x180b9db48: sete dl
    rdx = t157;

    // 0x180b9db55: mov r10, r8
    r10 = v4952;

    // 0x180b9db58: xor r10, rsi
    r10 = t158;

    // 0x180b9db5b: imul r10, rsi
    r10 = t159;

    // 0x180b9db5f: mov rcx, r10
    rcx = v5234;

    // 0x180b9db62: shr rcx, 0x3c
    rcx = t160;

    // 0x180b9db66: mov rdi, r10
    rdi = v5234;

    // 0x180b9db69: shr rdi, 0x20
    rdi = t161;

    // 0x180b9db6d: shr rdi, cl
    rdi = t162;

    // 0x180b9db70: and dl, r9b
    rdx = t163;

    // 0x180b9db73: xor rdi, r10
    rdi = t164;

    // 0x180b9db76: imul rdi, rsi
    rdi = t165;

    // 0x180b9db7a: xor rdi, rax
    rdi = t166;

    // 0x180b9db87: xor rcx, rdi
    rcx = t167;

    // 0x180b9db96: sete sil
    rsi = t168;

    // 0x180b9db9f: mov rdi, rsi
    rdi = v5314;

    // 0x180b9dbb0: mov rsi, r8
    rsi = v4952;

    // 0x180b9dbb3: xor rsi, rdx
    rsi = t169;

    // 0x180b9dbb6: imul rsi, rdx
    rsi = t170;

    // 0x180b9dbba: mov rcx, rsi
    rcx = v5345;

    // 0x180b9dbbd: shr rcx, 0x3c
    rcx = t171;

    // 0x180b9dbc1: mov rbx, rsi
    rbx = v5345;

    // 0x180b9dbc4: shr rbx, 0x20
    rbx = t172;

    // 0x180b9dbc8: shr rbx, cl
    rbx = t173;

    // 0x180b9dbcb: xor rbx, rsi
    rbx = t174;

    // 0x180b9dbce: imul rbx, rdx
    rbx = t175;

    // 0x180b9dbd2: xor rbx, rax
    rbx = t176;

    // 0x180b9dbd5: sub rbx, r12
    rbx = t177;

    // 0x180b9dbd8: sub rbx, r11
    rbx = v5392;

    // 0x180b9dbe5: add r9, rbx
    r9 = t178;

    // 0x180b9dc0e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3010;

    // 0x180b9dc12: mov rsi, rdx
    rsi = v5447;

    // 0x180b9dc15: xor rsi, rax
    rsi = v5445;

    // 0x180b9dc1c: mov rcx, rsi
    rcx = v5458;

    // 0x180b9dc23: mov rdi, rsi
    rdi = v5458;

    // 0x180b9dc37: mov r10, qword ptr [rbp - 0x68]
    r10 = v3785;

    // 0x180b9dc50: mov rsi, rdx
    rsi = v5447;

    // 0x180b9dc53: mov rbx, rdx
    rbx = v5447;

    // 0x180b9dc56: xor rsi, rax
    rsi = v5513;

    // 0x180b9dc5d: mov rcx, rsi
    rcx = v5526;

    // 0x180b9dc64: mov r13, rsi
    r13 = v5526;

    // 0x180b9dc6b: shr r13, cl
    r13 = v5541;

    // 0x180b9dc8f: mov rax, rbx
    rax = v5517;

    // 0x180b9dc92: mov r14, rbx
    r14 = v5517;

    // 0x180b9dc95: xor rax, r10
    rax = v5582;

    // 0x180b9dc9c: mov rcx, rax
    rcx = v5595;

    // 0x180b9dca3: mov r13, rax
    r13 = v5595;

    // 0x180b9dcca: mov rax, qword ptr [rbp - 0x10]
    rax = v5195;

    // 0x180b9dcd2: add rsi, r12
    rsi = v4942;

    // 0x180b9dcdf: sub r13, rsi
    r13 = t179;

    // 0x180b9dcfe: mov rdx, r14
    rdx = v5586;

    // 0x180b9dd01: mov r8, r14
    r8 = v5586;

    // 0x180b9dd04: xor rdx, r10
    rdx = v5708;

    // 0x180b9dd0b: mov rcx, rdx
    rcx = v5721;

    // 0x180b9dd12: mov rax, rdx
    rax = v5721;

    // 0x180b9dd26: mov r14, qword ptr [rbp - 0x18]
    r14 = v4114;

    // 0x180b9dd2a: mov r15b, byte ptr [rbp - 1]
    r15 = t180;

    // 0x180b9dd60: xor r8, rax
    r8 = v5813;

    // 0x180b9dd67: mov rcx, r8
    rcx = v5822;

    // 0x180b9dd6e: mov rbx, r8
    rbx = v5822;

    // 0x180b9dd82: sub rbx, r12
    rbx = t181;

    // 0x180b9dd85: sub rbx, qword ptr [rbp - 0x10]
    rbx = v5869;

    // 0x180b9dd89: sub rbx, r9
    rbx = v5877;

    // 0x180b9dd8c: sub rbx, r13
    rbx = v5885;

    // 0x180b9dd99: add rcx, rbx
    rcx = t182;

    // 0x180b9dd9c: add rsi, qword ptr [rbp - 0x90]
    rsi = t183;

    // 0x180b9dda3: add rsi, r13
    rsi = v5911;

    // 0x180b9ddb0: add rax, rsi
    rax = t184;

    // 0x180b9ddb3: mov r8, rdx
    r8 = v5806;

    // 0x180b9ddbe: add rax, rcx
    rax = v5929;

    // 0x180b9ddcf: mov r12, qword ptr [rbp - 0x98]
    r12 = v4346;

    // 0x180b9ddd9: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2820;

    // 0x180b9dde0: sub rsi, rcx
    rsi = t185;

    // 0x180b9dded: add rdx, rsi
    rdx = t186;

    // 0x180b9ddfd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4787;

    // 0x180b9de01: or rdi, qword ptr [rbp - 0x40]
    rdi = v6014;

    // 0x180b9de05: or rdi, qword ptr [rbp - 0x58]
    rdi = t187;

    // 0x180b9de09: or rdi, qword ptr [rbp - 0x48]
    rdi = t188;

    // 0x180b9de0d: or rdi, qword ptr [rbp - 0x20]
    rdi = v6030;

    // 0x180b9de11: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5682;

    // 0x180b9de15: mov r10, rsi
    r10 = v6044;

    // 0x180b9de18: or r10, r8
    r10 = v5937;

    // 0x180b9de1b: mov rcx, rdi
    rcx = v6037;

    // 0x180b9de1e: or rcx, r10
    rcx = v6055;

    // 0x180b9de21: imul rdx, rcx
    rdx = t189;

    // 0x180b9de25: add r13, rdx
    r13 = t190;

    // 0x180b9de39: mov rax, qword ptr [rbp - 0x28]
    rax = v3570;

    // 0x180b9de3d: imul rax, rcx
    rax = t191;

    // 0x180b9de41: add rax, rdx
    rax = t192;

    // 0x180b9de48: mov rax, qword ptr [rbp - 0xc0]
    rax = v3722;

    // 0x180b9de4f: mov r8, rax
    r8 = v6111;

    // 0x180b9de92: mov r8, qword ptr [rbp - 0x30]
    r8 = v2846;

    // 0x180b9de96: sub r8, r15
    r8 = t193;

    // 0x180b9de99: mov r9, r8
    r9 = v6216;

    // 0x180b9de9c: imul r9, rdi
    r9 = t194;

    // 0x180b9dea0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3841;

    // 0x180b9dea7: mov r11, rax
    r11 = v6230;

    // 0x180b9deaa: sub r11, r15
    r11 = t195;

    // 0x180b9dead: lea rbx, [r9 + r15]
    rbx = t196;

    // 0x180b9deb1: sub r11, r9
    r11 = t197;

    // 0x180b9deb4: sub r8, r9
    r8 = t198;

    // 0x180b9deb7: mov r14, rsi
    r14 = v6044;

    // 0x180b9debe: add rbx, r11
    rbx = v6242;

    // 0x180b9dec1: sub r8, r11
    r8 = v6252;

    // 0x180b9dec4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5806;

    // 0x180b9decc: add r8, rbx
    r8 = v6266;

    // 0x180b9dedc: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2923;

    // 0x180b9dee3: sub r11, rbx
    r11 = t199;

    // 0x180b9def0: add r9, r11
    r9 = t200;

    // 0x180b9def3: imul rdi, r9
    rdi = t201;

    // 0x180b9df07: sub r11, rdi
    r11 = t202;

    // 0x180b9df14: add r15, r11
    r15 = t203;

    // 0x180b9df17: sub r9, rdi
    r9 = t204;

    // 0x180b9df1a: add rdi, rbx
    rdi = t205;

    // 0x180b9df21: sub r9, r15
    r9 = v6364;

    // 0x180b9df24: add rdi, r15
    rdi = v6372;

    // 0x180b9df31: add r11, rdi
    r11 = t206;

    // 0x180b9df38: add r11, r9
    r11 = v6402;

    // 0x180b9df3b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5290;

    // 0x180b9df42: or rdi, qword ptr [rbp - 0xa8]
    rdi = t207;

    // 0x180b9df4e: mov r9, qword ptr [rbp - 0x100]
    r9 = v3025;

    // 0x180b9df55: mov r14, qword ptr [rbp - 0x88]
    r14 = v2956;

    // 0x180b9df5c: sub r14, r9
    r14 = t208;

    // 0x180b9df66: or rdi, qword ptr [rbp - 0xb0]
    rdi = t209;

    // 0x180b9df6d: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2805;

    // 0x180b9df74: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5954;

    // 0x180b9df81: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6092;

    // 0x180b9df97: setne dil
    rdi = t210;

    // 0x180b9df9b: or dil, r15b
    rdi = t211;

    // 0x180b9df9e: and dil, bl
    rdi = t212;

    // 0x180b9dfa1: movzx edi, dil
    rdi = t213;

    // 0x180b9dfa5: or rdi, r10
    rdi = v6542;

    // 0x180b9dfa8: imul rdi, r14
    rdi = t214;

    // 0x180b9dfac: add rdi, r9
    rdi = t215;

    // 0x180b9dfb7: mov rsi, rax
    rsi = v6230;

    // 0x180b9dfba: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2846;

    // 0x180b9dfbe: sub rsi, rdi
    rsi = t216;

    // 0x180b9dfc1: imul rsi, rcx
    rsi = t217;

    // 0x180b9dfc5: add rsi, rdi
    rsi = t218;

    // 0x180b9dfd0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2971;

    // 0x180b9dfd4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3660;

    // 0x180b9dfdb: sub rsi, rdi
    rsi = t219;

    // 0x180b9dfde: imul rsi, rcx
    rsi = t220;

    // 0x180b9dfe2: add rsi, rdi
    rsi = t221;

    // 0x180b9dfed: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2984;

    // 0x180b9dff4: sub rsi, rdi
    rsi = t222;

    // 0x180b9dff7: imul rsi, rcx
    rsi = t223;

    // 0x180b9dffb: add rsi, rdi
    rsi = t224;

    // 0x180b9e006: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3551;

    // 0x180b9e00d: add rsi, qword ptr [rbp - 0x50]
    rsi = t225;

    // 0x180b9e011: imul rsi, rcx
    rsi = t226;

    // 0x180b9e015: add rsi, rdx
    rsi = t227;

    // 0x180b9e020: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3010;

    // 0x180b9e024: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3785;

    // 0x180b9e02b: imul rdx, rcx
    rdx = t228;

    // 0x180b9e02f: add rdx, rsi
    rdx = t229;

    // 0x180b9e05d: mov rax, qword ptr [rbp - 0x58]
    rax = v4533;

    // 0x180b9e061: imul rcx, rax
    rcx = t230;

    // 0x180b9e06f: imul rdx, rax
    rdx = t231;

    // 0x180b9e07d: add rsi, rdx
    rsi = t232;

    // 0x180b9e080: imul rsi, qword ptr [rbp - 0x60]
    rsi = v6782;

    // 0x180b9e085: sub rdx, rsi
    rdx = t233;

    // 0x180b9e092: lea rdi, [rdx + r8]
    rdi = t234;

    // 0x180b9e096: imul rdi, qword ptr [rbp - 0x48]
    rdi = t235;

    // 0x180b9e09b: mov rax, qword ptr [rbp - 0x20]
    rax = v5314;

    // 0x180b9e09f: or rax, qword ptr [rbp - 0x40]
    rax = v5182;

    // 0x180b9e0a3: sub rdx, rdi
    rdx = t236;

    // 0x180b9e0b0: add r9, rdx
    r9 = t237;

    // 0x180b9e0b7: sub rdx, r9
    rdx = v6819;

    // 0x180b9e0c4: add r11, rdx
    r11 = t238;

    // 0x180b9e0cc: sub rdx, r11
    rdx = v6841;

    // 0x180b9e0cf: add rdx, r8
    rdx = t239;

    // 0x180b9e0d7: add rcx, qword ptr [rbp - 0x80]
    rcx = t240;

    // 0x180b9e0db: add rcx, rsi
    rcx = t241;

    // 0x180b9e0de: add rcx, rdi
    rcx = t242;

    // 0x180b9e0e1: add rcx, r9
    rcx = v6899;

    // 0x180b9e0e4: add rcx, r11
    rcx = v6907;

    // 0x180b9e0e7: add rcx, rdx
    rcx = v6915;

    // 0x180b9e0f4: add rdx, rcx
    rdx = t243;

    // 0x180b9e0f7: add rdx, qword ptr [rbp - 0x10]
    rdx = t244;

    // 0x180b9e102: pop rbp
    rbp = v2057;

    // 0x1815939e2: mov rbp, rsp
    rbp = v6962;

    // 0x1815939ec: mov rax, qword ptr [r12]
    rax = v6465;

    // 0x1815939f4: mov rax, qword ptr [r12 + 8]
    rax = v6068;

    // 0x181593a00: mov rax, qword ptr [r12 + 0x38]
    rax = v6489;

    // 0x181593a09: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181593a15: mov rax, qword ptr [r12 + 0x78]
    rax = v6288;

    // 0x181593a21: mov rax, qword ptr [r12 + 0x80]
    rax = v6414;

    // 0x181593a30: mov r11, qword ptr [r12 + 0x198]
    r11 = v6747;

    // 0x181593a57: mov r9, rdx
    r9 = v7090;

    // 0x181593a61: mov rax, rdx
    rax = v7094;

    // 0x181593a64: mov r8, rdx
    r8 = v7094;

    // 0x181593a7a: mov rax, qword ptr [r12 + 0xb8]
    rax = v6590;

    // 0x181593a8d: mov r10, r9
    r10 = v7092;

    // 0x181593a93: add rcx, rsi
    rcx = v7145;

    // 0x181593a96: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181593a9e: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v6625;

    // 0x181593aad: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6658;

    // 0x181593abc: mov rsi, qword ptr [r12 + 0x120]
    rsi = v6691;

    // 0x181593acb: mov r14, qword ptr [r12 + 0x170]
    r14 = v6726;

    // 0x181593ad3: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x181593b04: mov rsi, r8
    rsi = v7098;

    // 0x181593b0a: mov rcx, rsi
    rcx = v7243;

    // 0x181593b21: mov r15, r10
    r15 = v7143;

    // 0x181593b4a: sub rcx, r9
    rcx = v7316;

    // 0x181593b5d: add rdi, r9
    rdi = v7342;

    // 0x181593b64: add rdi, r10
    rdi = v7350;

    // 0x181593b70: mov r10, rdx
    r10 = v7219;

    // 0x181593b8a: sub rcx, r10
    rcx = v7409;

    // 0x181593b9e: add r9, r10
    r9 = v7389;

    // 0x181593bd3: add rcx, rdi
    rcx = v7490;

    // 0x181593c20: mov rdi, r11
    rdi = v7062;

    // 0x181593cb0: mov rdi, r14
    rdi = v7202;

    // 0x181593cb3: xor rdi, rax
    rdi = t245;

    // 0x181593cb6: imul rdi, rax
    rdi = t246;

    // 0x181593cba: mov rcx, rdi
    rcx = v7746;

    // 0x181593cbd: shr rcx, 0x3c
    rcx = t247;

    // 0x181593cc1: mov r15, rdi
    r15 = v7746;

    // 0x181593cc4: shr r15, 0x20
    r15 = t248;

    // 0x181593cc8: shr r15, cl
    r15 = t249;

    // 0x181593cd8: xor r15, rdi
    r15 = t250;

    // 0x181593cdb: imul r15, rax
    r15 = t251;

    // 0x181593cdf: mov r13, r15
    r13 = v7792;

    // 0x181593cec: mov rdi, r14
    rdi = v7202;

    // 0x181593cef: xor rdi, r8
    rdi = t252;

    // 0x181593cf2: imul rdi, r8
    rdi = t253;

    // 0x181593cf6: mov rcx, rdi
    rcx = v7809;

    // 0x181593cf9: shr rcx, 0x3c
    rcx = t254;

    // 0x181593cfd: mov rsi, rdi
    rsi = v7809;

    // 0x181593d00: shr rsi, 0x20
    rsi = t255;

    // 0x181593d04: shr rsi, cl
    rsi = t256;

    // 0x181593d07: xor rsi, rdi
    rsi = t257;

    // 0x181593d14: mov r15, r14
    r15 = v7202;

    // 0x181593d17: xor r15, rdx
    r15 = t258;

    // 0x181593d1a: imul r15, rdx
    r15 = t259;

    // 0x181593d1e: mov rcx, r15
    rcx = v7856;

    // 0x181593d21: shr rcx, 0x3c
    rcx = t260;

    // 0x181593d25: mov rdi, r15
    rdi = v7856;

    // 0x181593d28: shr rdi, 0x20
    rdi = t261;

    // 0x181593d2c: shr rdi, cl
    rdi = t262;

    // 0x181593d2f: imul rsi, r8
    rsi = t263;

    // 0x181593d33: xor rdi, r15
    rdi = t264;

    // 0x181593d36: imul rdi, rdx
    rdi = t265;

    // 0x181593d3a: xor rdi, rsi
    rdi = t266;

    // 0x181593d47: mov r8, r14
    r8 = v7202;

    // 0x181593d51: xor r14, rdx
    r14 = t267;

    // 0x181593d54: imul r14, rdx
    r14 = t268;

    // 0x181593d58: mov rcx, r14
    rcx = v7929;

    // 0x181593d5b: shr rcx, 0x3c
    rcx = t269;

    // 0x181593d5f: mov r15, r14
    r15 = v7929;

    // 0x181593d62: shr r15, 0x20
    r15 = t270;

    // 0x181593d66: shr r15, cl
    r15 = t271;

    // 0x181593d73: xor rcx, rdi
    rcx = t272;

    // 0x181593d76: xor r15, r14
    r15 = t273;

    // 0x181593d79: imul r15, rdx
    r15 = t274;

    // 0x181593d7d: xor r15, rsi
    r15 = t275;

    // 0x181593d8a: xor r14, r15
    r14 = t276;

    // 0x181593d91: mov rax, qword ptr [rbp - 8]
    rax = v7556;

    // 0x181593da5: mov r11, qword ptr [rbp - 0x10]
    r11 = v7634;

    // 0x181593db5: mov r10, qword ptr [rbp - 0x20]
    r10 = v7699;

    // 0x181593dc5: xor r13, rsi
    r13 = t277;

    // 0x181593dd6: add rax, r13
    rax = t278;

    // 0x181593ddb: or r14, rcx
    r14 = t279;

    // 0x181593dde: sete dil
    rdi = t280;

    // 0x181593dec: mov r15, r8
    r15 = v7909;

    // 0x181593def: xor r15, r14
    r15 = t281;

    // 0x181593df2: imul r15, r14
    r15 = t282;

    // 0x181593df6: mov rcx, r15
    rcx = v8134;

    // 0x181593df9: shr rcx, 0x3c
    rcx = t283;

    // 0x181593dfd: mov r13, r15
    r13 = v8134;

    // 0x181593e00: shr r13, 0x20
    r13 = t284;

    // 0x181593e04: shr r13, cl
    r13 = t285;

    // 0x181593e07: xor r13, r15
    r13 = t286;

    // 0x181593e0a: imul r13, r14
    r13 = t287;

    // 0x181593e0e: xor r13, rsi
    r13 = t288;

    // 0x181593e23: sete cl
    rcx = t289;

    // 0x181593e26: and ecx, edi
    rcx = t290;

    // 0x181593e28: mov rdx, rcx
    rdx = v8196;

    // 0x181593e39: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7010;

    // 0x181593e3d: mov rsi, rbx
    rsi = v8218;

    // 0x181593e40: xor rsi, r14
    rsi = t291;

    // 0x181593e43: imul rsi, r14
    rsi = t292;

    // 0x181593e47: mov rcx, rsi
    rcx = v8229;

    // 0x181593e4a: shr rcx, 0x3c
    rcx = t293;

    // 0x181593e4e: mov rdi, rsi
    rdi = v8229;

    // 0x181593e51: shr rdi, 0x20
    rdi = t294;

    // 0x181593e55: shr rdi, cl
    rdi = t295;

    // 0x181593e58: xor rdi, rsi
    rdi = t296;

    // 0x181593e65: mov r13, rbx
    r13 = v8218;

    // 0x181593e68: xor r13, r15
    r13 = t297;

    // 0x181593e6b: imul r13, r15
    r13 = t298;

    // 0x181593e6f: mov rcx, r13
    rcx = v8276;

    // 0x181593e72: shr rcx, 0x3c
    rcx = t299;

    // 0x181593e76: mov rsi, r13
    rsi = v8276;

    // 0x181593e79: shr rsi, 0x20
    rsi = t300;

    // 0x181593e7d: shr rsi, cl
    rsi = t301;

    // 0x181593e80: imul rdi, r14
    rdi = t302;

    // 0x181593e84: xor rsi, r13
    rsi = t303;

    // 0x181593e87: imul rsi, r15
    rsi = t304;

    // 0x181593e8b: xor rdi, rsi
    rdi = t305;

    // 0x181593e98: mov r15, rbx
    r15 = v8218;

    // 0x181593e9b: xor r15, r14
    r15 = t306;

    // 0x181593e9e: imul r15, r14
    r15 = t307;

    // 0x181593ea2: mov rcx, r15
    rcx = v8338;

    // 0x181593ea5: shr rcx, 0x3c
    rcx = t308;

    // 0x181593ea9: mov r13, r15
    r13 = v8338;

    // 0x181593eac: shr r13, 0x20
    r13 = t309;

    // 0x181593eb0: shr r13, cl
    r13 = t310;

    // 0x181593ebd: xor rcx, rdi
    rcx = t311;

    // 0x181593ec0: xor r13, r15
    r13 = t312;

    // 0x181593ec3: imul r13, r14
    r13 = t313;

    // 0x181593ec7: xor r13, rsi
    r13 = t314;

    // 0x181593ed4: xor r14, r13
    r14 = t315;

    // 0x181593ed7: or r14, rcx
    r14 = t316;

    // 0x181593ee4: mov r15, rbx
    r15 = v8218;

    // 0x181593ee7: xor r15, rdi
    r15 = t317;

    // 0x181593eea: imul r15, rdi
    r15 = t318;

    // 0x181593eee: mov rcx, r15
    rcx = v8421;

    // 0x181593ef1: shr rcx, 0x3c
    rcx = t319;

    // 0x181593ef5: mov r13, r15
    r13 = v8421;

    // 0x181593ef8: shr r13, 0x20
    r13 = t320;

    // 0x181593efc: shr r13, cl
    r13 = t321;

    // 0x181593eff: xor r13, r15
    r13 = t322;

    // 0x181593f02: imul r13, rdi
    r13 = t323;

    // 0x181593f06: xor r13, rsi
    r13 = t324;

    // 0x181593f13: xor rcx, r13
    rcx = t325;

    // 0x181593f16: imul rax, rdx
    rax = t326;

    // 0x181593f1a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7062;

    // 0x181593f20: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7143;

    // 0x181593f38: sub r13, rax
    r13 = t327;

    // 0x181593f3f: or rcx, r14
    rcx = t328;

    // 0x181593f47: sete cl
    rcx = t329;

    // 0x181593f4c: mov rdi, rcx
    rdi = v8541;

    // 0x181593f5d: mov r15, rbx
    r15 = v8218;

    // 0x181593f60: xor r15, rdx
    r15 = t330;

    // 0x181593f63: imul r15, rdx
    r15 = t331;

    // 0x181593f67: mov rcx, r15
    rcx = v8572;

    // 0x181593f6a: shr rcx, 0x3c
    rcx = t332;

    // 0x181593f6e: mov rbx, r15
    rbx = v8572;

    // 0x181593f71: shr rbx, 0x20
    rbx = t333;

    // 0x181593f75: shr rbx, cl
    rbx = t334;

    // 0x181593f78: xor rbx, r15
    rbx = t335;

    // 0x181593f7b: imul rbx, rdx
    rbx = t336;

    // 0x181593f7f: xor rbx, rsi
    rbx = t337;

    // 0x181593f86: add r13, rax
    r13 = v8477;

    // 0x181593f89: mov rax, rbx
    rax = v8612;

    // 0x181593f8c: sub rax, r13
    rax = t338;

    // 0x181593f99: add rdx, rax
    rdx = t339;

    // 0x181593faa: sub rsi, r13
    rsi = t340;

    // 0x181593fad: sub rsi, rdx
    rsi = v8664;

    // 0x181593fb7: mov rax, qword ptr [rbp - 8]
    rax = v8007;

    // 0x181593fbb: mov rax, qword ptr [rax + r14]
    rax = v3551;

    // 0x181593fc3: mov rax, qword ptr [rbp - 0x48]
    rax = v8022;

    // 0x181593fc7: mov rax, qword ptr [rax + r14]
    rax = v3551;

    // 0x181593fcf: mov rax, qword ptr [r11 + r14]
    rax = v3551;

    // 0x181593fd7: mov rax, qword ptr [rbp - 0x30]
    rax = v8043;

    // 0x181593fdb: mov rax, qword ptr [rax + r14]
    rax = v3551;

    // 0x181593fe3: mov rdi, qword ptr [r10 + r14]
    rdi = v3551;

    // 0x181593ff1: mov r11, rdi
    r11 = v8740;

    // 0x181593ffb: mov rcx, r11
    rcx = v8753;

    // 0x181594002: mov rax, r11
    rax = v8753;

    // 0x181594009: shr rax, cl
    rax = v8768;

    // 0x181594016: mov rbx, rdi
    rbx = v8740;

    // 0x181594020: mov rcx, rbx
    rcx = v8793;

    // 0x181594027: mov r10, rbx
    r10 = v8793;

    // 0x181594059: mov r11, rdi
    r11 = v8740;

    // 0x181594063: mov rcx, r11
    rcx = v8871;

    // 0x18159406a: mov rbx, r11
    rbx = v8871;

    // 0x18159408b: mov r8, qword ptr [rbp - 0x38]
    r8 = v7305;

    // 0x1815940b5: mov r9, rdi
    r9 = v8740;

    // 0x1815940bf: mov rcx, r9
    rcx = v8982;

    // 0x1815940c6: mov r10, r9
    r10 = v8982;

    // 0x1815940ea: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8064;

    // 0x1815940ee: mov rcx, qword ptr [rcx + r14]
    rcx = v3551;

    // 0x181594104: mov r10, rdi
    r10 = v8740;

    // 0x18159410e: mov rcx, r10
    rcx = v9074;

    // 0x181594115: mov rdi, r10
    rdi = v9074;

    // 0x18159411c: shr rdi, cl
    rdi = v9089;

    // 0x181594134: mov rax, rdi
    rax = v9123;

    // 0x181594137: sub rax, r13
    rax = t341;

    // 0x18159413a: sub rax, rdx
    rax = v9143;

    // 0x18159413d: sub rax, rsi
    rax = v9151;

    // 0x18159414a: add rcx, rax
    rcx = t342;

    // 0x18159414d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6984;

    // 0x181594151: add r13, rdi
    r13 = t343;

    // 0x181594154: add r13, rdx
    r13 = v9179;

    // 0x181594157: add r13, rsi
    r13 = v9187;

    // 0x181594168: add r13, r14
    r13 = t344;

    // 0x18159416b: add r13, rcx
    r13 = v9209;

    // 0x18159416e: mov r15, qword ptr [rbp - 0x88]
    r15 = v7219;

    // 0x181594175: mov rax, r15
    rax = v9225;

    // 0x181594178: mov r8, qword ptr [rbp - 0x98]
    r8 = v6997;

    // 0x18159417f: or rax, r8
    rax = v9229;

    // 0x181594182: lea rcx, [r15 + r8]
    rcx = v9229;

    // 0x181594186: mov rdx, rcx
    rdx = v9238;

    // 0x181594196: mov rsi, r15
    rsi = v9225;

    // 0x18159419c: and rdx, rax
    rdx = t345;

    // 0x1815941a3: mov r10, r8
    r10 = v9229;

    // 0x1815941a6: shr r10, 0x29
    r10 = t346;

    // 0x1815941ad: or ebx, r10d
    rbx = t347;

    // 0x1815941b3: adc r15d, r10d
    r15 = t348;

    // 0x1815941bc: sbb r15d, ebx
    r15 = t349;

    // 0x1815941bf: shl r15, 0x29
    r15 = t350;

    // 0x1815941c3: or r15, rcx
    r15 = v9335;

    // 0x1815941c6: mov r10, r15
    r10 = v9342;

    // 0x1815941d3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7062;

    // 0x1815941da: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8079;

    // 0x1815941de: add rcx, rdi
    rcx = t351;

    // 0x1815941e5: sub rax, rcx
    rax = t352;

    // 0x1815941f2: add rdx, rax
    rdx = t353;

    // 0x1815941f5: sub r8, r15
    r8 = t354;

    // 0x1815941f8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8487;

    // 0x1815941fc: or rcx, qword ptr [rbp - 0x18]
    rcx = v8541;

    // 0x18159420e: mov rax, qword ptr [rbp - 0x20]
    rax = v8196;

    // 0x181594212: imul rdi, rax
    rdi = t355;

    // 0x181594220: add r9, rdi
    r9 = t356;

    // 0x181594227: or rcx, rax
    rcx = v9424;

    // 0x18159422a: imul r8, rcx
    r8 = t357;

    // 0x18159422e: mov r15, r12
    r15 = v9105;

    // 0x181594231: mov rsi, r12
    rsi = v9105;

    // 0x181594234: or rsi, r11
    rsi = v8938;

    // 0x181594237: mov rax, qword ptr [rbp - 0x68]
    rax = v8712;

    // 0x18159423b: sub rax, r10
    rax = t358;

    // 0x18159423e: sub rax, r8
    rax = t359;

    // 0x181594241: add r8, r10
    r8 = t360;

    // 0x181594248: add rax, r8
    rax = v9484;

    // 0x18159424b: mov r12, qword ptr [rbp - 0x78]
    r12 = v6463;

    // 0x181594258: mov rax, qword ptr [rbp - 0x50]
    rax = v7010;

    // 0x18159425c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7189;

    // 0x181594263: sub rax, r8
    rax = t361;

    // 0x181594266: or r11, rcx
    r11 = v9444;

    // 0x181594269: or r11, r15
    r11 = v9540;

    // 0x18159426c: imul rax, r11
    rax = t362;

    // 0x181594270: add rax, r8
    rax = t363;

    // 0x181594278: mov rax, qword ptr [rbp - 0xd0]
    rax = v7036;

    // 0x18159427f: sub rax, r10
    rax = t364;

    // 0x181594282: imul rax, r11
    rax = t365;

    // 0x181594286: add rax, r10
    rax = t366;

    // 0x18159429b: mov rax, qword ptr [rbp - 0xd8]
    rax = v7049;

    // 0x1815942a2: sub rax, r10
    rax = t367;

    // 0x1815942af: add rbx, rax
    rbx = t368;

    // 0x1815942bf: imul rbx, r11
    rbx = t369;

    // 0x1815942c3: add rax, rbx
    rax = t370;

    // 0x1815942ce: mov rax, qword ptr [rbp - 0xc0]
    rax = v7126;

    // 0x1815942d5: mov r10, qword ptr [rbp - 0x30]
    r10 = v8740;

    // 0x1815942d9: sub r10, rax
    r10 = t371;

    // 0x1815942e0: add r10, rax
    r10 = v9672;

    // 0x1815942eb: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7176;

    // 0x1815942f2: mov eax, r10d
    rax = t372;

    // 0x1815942f5: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7163;

    // 0x1815942fc: sub rbx, rax
    rbx = t373;

    // 0x1815942ff: imul rbx, r11
    rbx = t374;

    // 0x181594303: add rbx, rax
    rbx = t375;

    // 0x18159430e: mov rax, qword ptr [rbp - 0x70]
    rax = v8684;

    // 0x181594312: sub rax, r10
    rax = t376;

    // 0x181594319: add rax, r10
    rax = v9707;

    // 0x181594324: mov rax, qword ptr [rbp - 0x48]
    rax = v8727;

    // 0x181594328: sub rax, r8
    rax = t377;

    // 0x18159432f: add rax, r8
    rax = v9530;

    // 0x18159433a: mov r11, qword ptr [rbp - 0x90]
    r11 = v7202;

    // 0x181594341: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7389;

    // 0x181594348: sub r11, r8
    r11 = v9811;

    // 0x18159434b: imul r11, rcx
    r11 = t378;

    // 0x18159434f: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7204;

    // 0x181594356: mov eax, r10d
    rax = t379;

    // 0x181594359: sub rax, r8
    rax = v9830;

    // 0x18159435c: sub rax, r11
    rax = t380;

    // 0x181594363: add rax, r11
    rax = v9823;

    // 0x181594366: add rax, r8
    rax = v9852;

    // 0x181594371: mov rax, qword ptr [rbp - 8]
    rax = v8699;

    // 0x181594375: sub rax, r10
    rax = t381;

    // 0x18159437c: add rax, r10
    rax = v9827;

    // 0x181594387: add rdx, qword ptr [rbp - 0x10]
    rdx = v9364;

    // 0x18159438b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9048;

    // 0x18159438f: sub rcx, rdx
    rcx = t382;

    // 0x18159439c: add rax, rcx
    rax = t383;

    // 0x1815943a9: add rcx, rdx
    rcx = t384;

    // 0x1815943b0: add rcx, rax
    rcx = v9942;

    // 0x1815943c5: add rax, qword ptr [rbp - 0x80]
    rax = t385;

    // 0x1815943dc: mov r10, qword ptr [rbp - 0x58]
    r10 = v6984;

    // 0x1815943e0: mov r11, qword ptr [rbp - 0xe0]
    r11 = v7023;

    // 0x1815943e7: add r10, r11
    r10 = t386;

    // 0x1815943ea: sub rcx, r10
    rcx = t387;

    // 0x1815943ed: sub rcx, rax
    rcx = v10008;

    // 0x1815943fa: add rdx, rcx
    rdx = t388;

    // 0x181594401: add rax, r10
    rax = v10000;

    // 0x181594404: add rax, rdx
    rax = v10038;

    // 0x181594411: add rax, rcx
    rax = t389;

    // 0x181594414: add rax, 0x8da4
    rax = t390;

    // 0x181594434: add r10, rcx
    r10 = t391;

    // 0x181594437: add r10, rax
    r10 = v10097;

    // 0x181594449: imul r14, qword ptr [rbp - 0x20]
    r14 = t392;

    // 0x18159444e: sub rdi, r9
    rdi = v9426;

    // 0x18159445b: add rax, rdi
    rax = t393;

    // 0x181594462: add r14, r11
    r14 = t394;

    // 0x181594465: add r14, r9
    r14 = v10158;

    // 0x181594468: add r14, rax
    r14 = v10166;

    // 0x181594475: add rax, r14
    rax = t395;

    // 0x181594478: add rax, r13
    rax = t396;

    // 0x181594482: pop rbp
    rbp = v6957;

    // 0x1803ea7f8: mov rsp, r12
    rsp = v9504;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9496;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9558;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9591;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9653;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6555;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9688;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9726;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9759;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9792;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9860;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9893;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801ddadf: mov r15, r8
    r15 = v10232;

    // 0x1801ddae2: mov r14, rdx
    r14 = v10242;

    // 0x1801ddae5: mov rax, rcx
    rax = v10240;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t397;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v7438;

    // 0x1801ddb01: imul r8, rdx
    r8 = t398;

    // 0x1801ddb05: mov rdi, r8
    rdi = v10420;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t399;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v10420;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t400;

    // 0x1801ddb13: shr rdi, cl
    rdi = t401;

    // 0x1801ddb16: xor rdi, r8
    rdi = t402;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t403;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t404;

    // 0x1801ddb24: or rsi, rax
    rsi = v10412;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t405;

    // 0x1801ddb42: imul rax, rdi
    rax = t406;

    // 0x1801ddb50: xor rcx, r15
    rcx = t407;

    // 0x1801ddb53: xor rcx, rax
    rcx = t408;

    // 0x1801ddb60: imul rax, rdi
    rax = t409;

    // 0x1801ddb6b: sub r8, rax
    r8 = t410;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v10495;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t411;
    *(uint8_t*)0x7fff001fee4e = t412;
    *(uint8_t*)0x7fff001fee4d = t413;
    *(uint8_t*)0x7fff001fee4c = t414;
    *(uint8_t*)0x7fff001fee4b = t415;
    *(uint8_t*)0x7fff001fee4a = t416;
    *(uint8_t*)0x7fff001fee49 = t417;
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
    *(uint8_t*)0x7fff001fee7f = t418;
    *(uint8_t*)0x7fff001fee7e = t419;
    *(uint8_t*)0x7fff001fee7d = t420;
    *(uint8_t*)0x7fff001fee7c = t421;
    *(uint8_t*)0x7fff001fee7b = t422;
    *(uint8_t*)0x7fff001fee7a = t423;
    *(uint8_t*)0x7fff001fee79 = t424;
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
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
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
    *(uint8_t*)0x7fff001feebf = t432;
    *(uint8_t*)0x7fff001feebe = t433;
    *(uint8_t*)0x7fff001feebd = t434;
    *(uint8_t*)0x7fff001feebc = t435;
    *(uint8_t*)0x7fff001feebb = t436;
    *(uint8_t*)0x7fff001feeba = t437;
    *(uint8_t*)0x7fff001feeb9 = t438;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t439;
    *(uint8_t*)0x7fff001feec6 = t440;
    *(uint8_t*)0x7fff001feec5 = t441;
    *(uint8_t*)0x7fff001feec4 = t442;
    *(uint8_t*)0x7fff001feec3 = t443;
    *(uint8_t*)0x7fff001feec2 = t444;
    *(uint8_t*)0x7fff001feec1 = t445;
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
    *(uint8_t*)0x7fff001feee7 = t446;
    *(uint8_t*)0x7fff001feee6 = t447;
    *(uint8_t*)0x7fff001feee5 = t448;
    *(uint8_t*)0x7fff001feee4 = t449;
    *(uint8_t*)0x7fff001feee3 = t450;
    *(uint8_t*)0x7fff001feee2 = t451;
    *(uint8_t*)0x7fff001feee1 = t452;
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
    *(uint8_t*)0x7fff001feeff = t453;
    *(uint8_t*)0x7fff001feefe = t454;
    *(uint8_t*)0x7fff001feefd = t455;
    *(uint8_t*)0x7fff001feefc = t456;
    *(uint8_t*)0x7fff001feefb = t457;
    *(uint8_t*)0x7fff001feefa = t458;
    *(uint8_t*)0x7fff001feef9 = t459;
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
    *(uint8_t*)0x7fff001fef0f = t460;
    *(uint8_t*)0x7fff001fef0e = t461;
    *(uint8_t*)0x7fff001fef0d = t462;
    *(uint8_t*)0x7fff001fef0c = t463;
    *(uint8_t*)0x7fff001fef0b = t464;
    *(uint8_t*)0x7fff001fef0a = t465;
    *(uint8_t*)0x7fff001fef09 = t466;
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
    *(uint8_t*)0x7fff001fef37 = t467;
    *(uint8_t*)0x7fff001fef36 = t468;
    *(uint8_t*)0x7fff001fef35 = t469;
    *(uint8_t*)0x7fff001fef34 = t470;
    *(uint8_t*)0x7fff001fef33 = t471;
    *(uint8_t*)0x7fff001fef32 = t472;
    *(uint8_t*)0x7fff001fef31 = t473;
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
    *(uint8_t*)0x7fff001fef67 = t474;
    *(uint8_t*)0x7fff001fef66 = t475;
    *(uint8_t*)0x7fff001fef65 = t476;
    *(uint8_t*)0x7fff001fef64 = t477;
    *(uint8_t*)0x7fff001fef63 = t478;
    *(uint8_t*)0x7fff001fef62 = t479;
    *(uint8_t*)0x7fff001fef61 = t480;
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
    *(uint8_t*)0x7fff001fef7f = t481;
    *(uint8_t*)0x7fff001fef7e = t482;
    *(uint8_t*)0x7fff001fef7d = t483;
    *(uint8_t*)0x7fff001fef7c = t484;
    *(uint8_t*)0x7fff001fef7b = t485;
    *(uint8_t*)0x7fff001fef7a = t486;
    *(uint8_t*)0x7fff001fef79 = t487;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t488;
    *(uint8_t*)0x7fff001fefbe = t489;
    *(uint8_t*)0x7fff001fefbd = t490;
    *(uint8_t*)0x7fff001fefbc = t491;
    *(uint8_t*)0x7fff001fefbb = t492;
    *(uint8_t*)0x7fff001fefba = t493;
    *(uint8_t*)0x7fff001fefb9 = t494;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e6852: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c8daa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c8db8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801c8dcd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180b9d34f: push rbp
    *(uint8_t*)0x7fff001fee37 = t488;
    *(uint8_t*)0x7fff001fee36 = t489;
    *(uint8_t*)0x7fff001fee35 = t490;
    *(uint8_t*)0x7fff001fee34 = t491;
    *(uint8_t*)0x7fff001fee33 = t492;
    *(uint8_t*)0x7fff001fee32 = t493;
    *(uint8_t*)0x7fff001fee31 = t494;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b9d361: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x180b9d36d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t495;
    *(uint8_t*)0x7fff001fed66 = t496;
    *(uint8_t*)0x7fff001fed65 = t497;
    *(uint8_t*)0x7fff001fed64 = t498;
    *(uint8_t*)0x7fff001fed63 = t499;
    *(uint8_t*)0x7fff001fed62 = t500;
    *(uint8_t*)0x7fff001fed61 = t501;
    *(uint64_t*)0x7fff001fed60 = v2820;

    // 0x180b9d379: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2833;

    // 0x180b9d382: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t502;
    *(uint8_t*)0x7fff001fee06 = t503;
    *(uint8_t*)0x7fff001fee05 = t504;
    *(uint8_t*)0x7fff001fee04 = t505;
    *(uint8_t*)0x7fff001fee03 = t506;
    *(uint8_t*)0x7fff001fee02 = t507;
    *(uint8_t*)0x7fff001fee01 = t508;
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x180b9d3b0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x372d43dca03c9942;

    // 0x180b9d3de: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t509;
    *(uint8_t*)0x7fff001fed3e = t510;
    *(uint8_t*)0x7fff001fed3d = t511;
    *(uint8_t*)0x7fff001fed3c = t512;
    *(uint8_t*)0x7fff001fed3b = t513;
    *(uint8_t*)0x7fff001fed3a = t514;
    *(uint8_t*)0x7fff001fed39 = t515;
    *(uint64_t*)0x7fff001fed38 = v2923;

    // 0x180b9d3f6: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t516;
    *(uint8_t*)0x7fff001fedae = t517;
    *(uint8_t*)0x7fff001fedad = t518;
    *(uint8_t*)0x7fff001fedac = t519;
    *(uint8_t*)0x7fff001fedab = t520;
    *(uint8_t*)0x7fff001fedaa = t521;
    *(uint8_t*)0x7fff001feda9 = t522;
    *(uint64_t*)0x7fff001feda8 = v2956;

    // 0x180b9d40b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t523;
    *(uint8_t*)0x7fff001fedc6 = t524;
    *(uint8_t*)0x7fff001fedc5 = t525;
    *(uint8_t*)0x7fff001fedc4 = t526;
    *(uint8_t*)0x7fff001fedc3 = t527;
    *(uint8_t*)0x7fff001fedc2 = t528;
    *(uint8_t*)0x7fff001fedc1 = t529;
    *(uint64_t*)0x7fff001fedc0 = v2971;

    // 0x180b9d416: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t530;
    *(uint8_t*)0x7fff001fed46 = t531;
    *(uint8_t*)0x7fff001fed45 = t532;
    *(uint8_t*)0x7fff001fed44 = t533;
    *(uint8_t*)0x7fff001fed43 = t534;
    *(uint8_t*)0x7fff001fed42 = t535;
    *(uint8_t*)0x7fff001fed41 = t536;
    *(uint64_t*)0x7fff001fed40 = v2984;

    // 0x180b9d424: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t537;
    *(uint8_t*)0x7fff001fede6 = t538;
    *(uint8_t*)0x7fff001fede5 = t539;
    *(uint8_t*)0x7fff001fede4 = t540;
    *(uint8_t*)0x7fff001fede3 = t541;
    *(uint8_t*)0x7fff001fede2 = t542;
    *(uint8_t*)0x7fff001fede1 = t543;
    *(uint64_t*)0x7fff001fede0 = v2997;

    // 0x180b9d42f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3010;

    // 0x180b9d441: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x180b9d448: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xd1;
    *(uint8_t*)0x7fff001fed36 = 0x68;
    *(uint8_t*)0x7fff001fed35 = 0xef;
    *(uint8_t*)0x7fff001fed34 = 0x7c;
    *(uint8_t*)0x7fff001fed33 = 0x35;
    *(uint8_t*)0x7fff001fed32 = 0x52;
    *(uint8_t*)0x7fff001fed31 = 0x53;
    *(uint64_t*)0x7fff001fed30 = v3025;

    // 0x180b9d45d: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001fed2f = t516;
    *(uint8_t*)0x7fff001fed2e = t517;
    *(uint8_t*)0x7fff001fed2d = t518;
    *(uint8_t*)0x7fff001fed2c = t519;
    *(uint8_t*)0x7fff001fed2b = t520;
    *(uint8_t*)0x7fff001fed2a = t521;
    *(uint8_t*)0x7fff001fed29 = t522;
    *(uint64_t*)0x7fff001fed28 = v2956;

    // 0x180b9d495: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fed2f = t544;
    *(uint8_t*)0x7fff001fed2e = t545;
    *(uint8_t*)0x7fff001fed2d = t546;
    *(uint8_t*)0x7fff001fed2c = t547;
    *(uint8_t*)0x7fff001fed2b = t548;
    *(uint8_t*)0x7fff001fed2a = t549;
    *(uint8_t*)0x7fff001fed29 = t550;
    *(uint64_t*)0x7fff001fed28 = v2969;

    // 0x180b9d4cd: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fed2f = t537;
    *(uint8_t*)0x7fff001fed2e = t538;
    *(uint8_t*)0x7fff001fed2d = t539;
    *(uint8_t*)0x7fff001fed2c = t540;
    *(uint8_t*)0x7fff001fed2b = t541;
    *(uint8_t*)0x7fff001fed2a = t542;
    *(uint8_t*)0x7fff001fed29 = t543;
    *(uint64_t*)0x7fff001fed28 = v2997;

    // 0x180b9d505: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x7fff001fed2f = t495;
    *(uint8_t*)0x7fff001fed2e = t496;
    *(uint8_t*)0x7fff001fed2d = t497;
    *(uint8_t*)0x7fff001fed2c = t498;
    *(uint8_t*)0x7fff001fed2b = t499;
    *(uint8_t*)0x7fff001fed2a = t500;
    *(uint8_t*)0x7fff001fed29 = t501;
    *(uint64_t*)0x7fff001fed28 = v2820;

    // 0x180b9d53d: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fed2f = t551;
    *(uint8_t*)0x7fff001fed2e = t552;
    *(uint8_t*)0x7fff001fed2d = t553;
    *(uint8_t*)0x7fff001fed2c = t554;
    *(uint8_t*)0x7fff001fed2b = t555;
    *(uint8_t*)0x7fff001fed2a = t556;
    *(uint8_t*)0x7fff001fed29 = t557;
    *(uint64_t*)0x7fff001fed28 = v3023;

    // 0x180b9d575: mov qword ptr [rdi + rsi], rbx
    *(uint8_t*)0x7fff001fed2f = t530;
    *(uint8_t*)0x7fff001fed2e = t531;
    *(uint8_t*)0x7fff001fed2d = t532;
    *(uint8_t*)0x7fff001fed2c = t533;
    *(uint8_t*)0x7fff001fed2b = t534;
    *(uint8_t*)0x7fff001fed2a = t535;
    *(uint8_t*)0x7fff001fed29 = t536;
    *(uint64_t*)0x7fff001fed28 = v2984;

    // 0x180b9d5c7: mov qword ptr [r8 + rdi], r10
    *(uint64_t*)0x7fff001fed28 = v3432;

    // 0x180b9d609: mov qword ptr [r10 + r8], rdi
    *(uint64_t*)0x7fff001fed28 = v3413;

    // 0x180b9d61a: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3531;

    // 0x180b9d62e: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x65;
    *(uint8_t*)0x7fff001fed4e = 0xdc;
    *(uint8_t*)0x7fff001fed4d = 0x32;
    *(uint8_t*)0x7fff001fed4c = 0x63;
    *(uint8_t*)0x7fff001fed4b = 0x18;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0xc6;
    *(uint64_t*)0x7fff001fed48 = v3551;

    // 0x180b9d638: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t558;
    *(uint8_t*)0x7fff001fee0e = t559;
    *(uint8_t*)0x7fff001fee0d = t560;
    *(uint8_t*)0x7fff001fee0c = t561;
    *(uint8_t*)0x7fff001fee0b = t562;
    *(uint8_t*)0x7fff001fee0a = t563;
    *(uint8_t*)0x7fff001fee09 = t564;
    *(uint64_t*)0x7fff001fee08 = v3570;

    // 0x180b9d658: cmp r8, 0xc
    *(bytes<0>*)<sym> = t565;

    // 0x180b9d65c: adc edi, 0
    *(bytes<0>*)<sym> = t566;

    // 0x180b9d670: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3660;

    // 0x180b9d6ac: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3722;

    // 0x180b9d6e3: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3785;

    // 0x180b9d6fa: lea ecx, [rax + 0x10]
    *(bytes<0>*)<sym> = t567;

    // 0x180b9d6fd: and ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t568;

    // 0x180b9d70f: cmp ecx, 0x10
    *(bytes<0>*)<sym> = t569;

    // 0x180b9d716: add esi, edi
    *(bytes<0>*)<sym> = t570;

    // 0x180b9d72c: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t571;

    // 0x180b9d736: and r10d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x180b9d739: add r10d, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x180b9d774: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xed45fa9e4e0347a7;

    // 0x180b9d787: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xed45fa9e4e0347a8;

    // 0x180b9d790: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4021;

    // 0x180b9d7d0: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t574;
    *(uint8_t*)0x7fff001fee1e = t575;
    *(uint8_t*)0x7fff001fee1d = t576;
    *(uint8_t*)0x7fff001fee1c = t577;
    *(uint8_t*)0x7fff001fee1b = t578;
    *(uint8_t*)0x7fff001fee1a = t579;
    *(uint8_t*)0x7fff001fee19 = t580;
    *(uint64_t*)0x7fff001fee18 = v4114;

    // 0x180b9d8ad: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t581;
    *(uint8_t*)0x7fff001fee2f = t581;

    // 0x180b9d8f3: cmp r9, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x180b9d91e: and edx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x180b9d920: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t584;
    *(uint8_t*)0x7fff001fedde = t585;
    *(uint8_t*)0x7fff001feddd = t586;
    *(uint8_t*)0x7fff001feddc = t587;
    *(uint8_t*)0x7fff001feddb = t588;
    *(uint8_t*)0x7fff001fedda = t589;
    *(uint8_t*)0x7fff001fedd9 = t590;
    *(uint64_t*)0x7fff001fedd8 = v4533;

    // 0x180b9d9a3: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t591;
    *(uint8_t*)0x7fff001fed7e = t592;
    *(uint8_t*)0x7fff001fed7d = t593;
    *(uint8_t*)0x7fff001fed7c = t594;
    *(uint8_t*)0x7fff001fed7b = t595;
    *(uint8_t*)0x7fff001fed7a = t596;
    *(uint8_t*)0x7fff001fed79 = t597;
    *(uint64_t*)0x7fff001fed78 = v3841;

    // 0x180b9d9f3: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4787;

    // 0x180b9da35: and edx, r13d
    *(bytes<0>*)<sym> = t598;

    // 0x180b9da38: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t599;
    *(uint8_t*)0x7fff001fedee = t600;
    *(uint8_t*)0x7fff001feded = t601;
    *(uint8_t*)0x7fff001fedec = t602;
    *(uint8_t*)0x7fff001fedeb = t603;
    *(uint8_t*)0x7fff001fedea = t604;
    *(uint8_t*)0x7fff001fede9 = t605;
    *(uint64_t*)0x7fff001fede8 = v4876;

    // 0x180b9daf4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t606;
    *(uint8_t*)0x7fff001fed8e = t607;
    *(uint8_t*)0x7fff001fed8d = t608;
    *(uint8_t*)0x7fff001fed8c = t609;
    *(uint8_t*)0x7fff001fed8b = t610;
    *(uint8_t*)0x7fff001fed8a = t611;
    *(uint8_t*)0x7fff001fed89 = t612;
    *(uint64_t*)0x7fff001fed88 = v5103;

    // 0x180b9db12: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t613;
    *(uint8_t*)0x7fff001fed86 = t614;
    *(uint8_t*)0x7fff001fed85 = t615;
    *(uint8_t*)0x7fff001fed84 = t616;
    *(uint8_t*)0x7fff001fed83 = t617;
    *(uint8_t*)0x7fff001fed82 = t618;
    *(uint8_t*)0x7fff001fed81 = t619;
    *(uint64_t*)0x7fff001fed80 = v5143;

    // 0x180b9db33: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5182;

    // 0x180b9db3e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5195;

    // 0x180b9db8a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t620;
    *(uint8_t*)0x7fff001fed96 = t621;
    *(uint8_t*)0x7fff001fed95 = t622;
    *(uint8_t*)0x7fff001fed94 = t623;
    *(uint8_t*)0x7fff001fed93 = t624;
    *(uint8_t*)0x7fff001fed92 = t625;
    *(uint8_t*)0x7fff001fed91 = t626;
    *(uint64_t*)0x7fff001fed90 = v5290;

    // 0x180b9dba2: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5314;

    // 0x180b9dbf6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbd6bc30d1aa5a0be;

    // 0x180b9dbf9: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v4346;

    // 0x180b9dc3b: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0xc6;
    *(uint64_t*)0x7fff001fed28 = v5489;

    // 0x180b9dce6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5682;

    // 0x180b9dd2e: mov byte ptr [rcx + r14], r15b
    *(uint8_t*)0x10 = t581;
    *(uint8_t*)0x10 = t581;

    // 0x180b9dd4b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xcab0789df0a1edfe;

    // 0x180b9ddb6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5806;

    // 0x180b9ddc1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t627;
    *(uint8_t*)0x7fff001fee26 = t628;
    *(uint8_t*)0x7fff001fee25 = t629;
    *(uint8_t*)0x7fff001fee24 = t630;
    *(uint8_t*)0x7fff001fee23 = t631;
    *(uint8_t*)0x7fff001fee22 = t632;
    *(uint8_t*)0x7fff001fee21 = t633;
    *(uint64_t*)0x7fff001fee20 = v5954;

    // 0x180b9de44: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t634;
    *(uint8_t*)0x7fff001fee0e = t635;
    *(uint8_t*)0x7fff001fee0d = t636;
    *(uint8_t*)0x7fff001fee0c = t637;
    *(uint8_t*)0x7fff001fee0b = t638;
    *(uint8_t*)0x7fff001fee0a = t639;
    *(uint8_t*)0x7fff001fee09 = t640;
    *(uint64_t*)0x7fff001fee08 = v6092;

    // 0x180b9de75: cmp r11, r14
    *(bytes<0>*)<sym> = 0xffffffff1e07e8ca;

    // 0x180b9de82: cmp r11, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180b9df78: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t641;
    *(uint8_t*)0x7fff001fee46 = t642;
    *(uint8_t*)0x7fff001fee45 = t643;
    *(uint8_t*)0x7fff001fee44 = t644;
    *(uint8_t*)0x7fff001fee43 = t645;
    *(uint8_t*)0x7fff001fee42 = t646;
    *(uint8_t*)0x7fff001fee41 = t647;
    *(uint64_t*)0x7fff001fee40 = v6465;

    // 0x180b9df7c: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t648;
    *(uint8_t*)0x7fff001fee4e = t649;
    *(uint8_t*)0x7fff001fee4d = t650;
    *(uint8_t*)0x7fff001fee4c = t651;
    *(uint8_t*)0x7fff001fee4b = t652;
    *(uint8_t*)0x7fff001fee4a = t653;
    *(uint8_t*)0x7fff001fee49 = t654;
    *(uint64_t*)0x7fff001fee48 = v6068;

    // 0x180b9df85: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t655;
    *(uint8_t*)0x7fff001fee7e = t656;
    *(uint8_t*)0x7fff001fee7d = t657;
    *(uint8_t*)0x7fff001fee7c = t658;
    *(uint8_t*)0x7fff001fee7b = t659;
    *(uint8_t*)0x7fff001fee7a = t660;
    *(uint8_t*)0x7fff001fee79 = t661;
    *(uint64_t*)0x7fff001fee78 = v6489;

    // 0x180b9df8a: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t662;
    *(uint8_t*)0x7fff001feebe = t663;
    *(uint8_t*)0x7fff001feebd = t664;
    *(uint8_t*)0x7fff001feebc = t665;
    *(uint8_t*)0x7fff001feebb = t666;
    *(uint8_t*)0x7fff001feeba = t667;
    *(uint8_t*)0x7fff001feeb9 = t668;
    *(uint64_t*)0x7fff001feeb8 = v6288;

    // 0x180b9df8f: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t669;
    *(uint8_t*)0x7fff001feec6 = t670;
    *(uint8_t*)0x7fff001feec5 = t671;
    *(uint8_t*)0x7fff001feec4 = t672;
    *(uint8_t*)0x7fff001feec3 = t673;
    *(uint8_t*)0x7fff001feec2 = t674;
    *(uint8_t*)0x7fff001feec1 = t675;
    *(uint64_t*)0x7fff001feec0 = v6414;

    // 0x180b9dfa1: movzx edi, dil
    *(bytes<0>*)<sym> = t676;
    *(bytes<0>*)<sym> = t677;

    // 0x180b9dfaf: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t678;
    *(uint8_t*)0x7fff001feee6 = t679;
    *(uint8_t*)0x7fff001feee5 = t680;
    *(uint8_t*)0x7fff001feee4 = t681;
    *(uint8_t*)0x7fff001feee3 = t682;
    *(uint8_t*)0x7fff001feee2 = t683;
    *(uint8_t*)0x7fff001feee1 = t684;
    *(uint64_t*)0x7fff001feee0 = v6555;

    // 0x180b9dfc8: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t685;
    *(uint8_t*)0x7fff001feefe = t686;
    *(uint8_t*)0x7fff001feefd = t687;
    *(uint8_t*)0x7fff001feefc = t688;
    *(uint8_t*)0x7fff001feefb = t689;
    *(uint8_t*)0x7fff001feefa = t690;
    *(uint8_t*)0x7fff001feef9 = t691;
    *(uint64_t*)0x7fff001feef8 = v6590;

    // 0x180b9dfe5: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t692;
    *(uint8_t*)0x7fff001fef0e = t693;
    *(uint8_t*)0x7fff001fef0d = t694;
    *(uint8_t*)0x7fff001fef0c = t695;
    *(uint8_t*)0x7fff001fef0b = t696;
    *(uint8_t*)0x7fff001fef0a = t697;
    *(uint8_t*)0x7fff001fef09 = t698;
    *(uint64_t*)0x7fff001fef08 = v6625;

    // 0x180b9dffe: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t699;
    *(uint8_t*)0x7fff001fef36 = t700;
    *(uint8_t*)0x7fff001fef35 = t701;
    *(uint8_t*)0x7fff001fef34 = t702;
    *(uint8_t*)0x7fff001fef33 = t703;
    *(uint8_t*)0x7fff001fef32 = t704;
    *(uint8_t*)0x7fff001fef31 = t705;
    *(uint64_t*)0x7fff001fef30 = v6658;

    // 0x180b9e018: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t706;
    *(uint8_t*)0x7fff001fef66 = t707;
    *(uint8_t*)0x7fff001fef65 = t708;
    *(uint8_t*)0x7fff001fef64 = t709;
    *(uint8_t*)0x7fff001fef63 = t710;
    *(uint8_t*)0x7fff001fef62 = t711;
    *(uint8_t*)0x7fff001fef61 = t712;
    *(uint64_t*)0x7fff001fef60 = v6691;

    // 0x180b9e032: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t713;
    *(uint8_t*)0x7fff001fefb6 = t714;
    *(uint8_t*)0x7fff001fefb5 = t715;
    *(uint8_t*)0x7fff001fefb4 = t716;
    *(uint8_t*)0x7fff001fefb3 = t717;
    *(uint8_t*)0x7fff001fefb2 = t718;
    *(uint8_t*)0x7fff001fefb1 = t719;
    *(uint64_t*)0x7fff001fefb0 = v6726;

    // 0x180b9e04b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6747;

    // 0x1815939e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t720;
    *(uint8_t*)0x7fff001fee36 = t721;
    *(uint8_t*)0x7fff001fee35 = t722;
    *(uint8_t*)0x7fff001fee34 = t723;
    *(uint8_t*)0x7fff001fee33 = t724;
    *(uint8_t*)0x7fff001fee32 = t725;
    *(uint8_t*)0x7fff001fee31 = t726;
    *(uint64_t*)0x7fff001fee30 = v6957;

    // 0x1815939f0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t727;
    *(uint8_t*)0x7fff001fedde = t728;
    *(uint8_t*)0x7fff001feddd = t729;
    *(uint8_t*)0x7fff001feddc = t730;
    *(uint8_t*)0x7fff001feddb = t731;
    *(uint8_t*)0x7fff001fedda = t732;
    *(uint8_t*)0x7fff001fedd9 = t733;
    *(uint64_t*)0x7fff001fedd8 = v6984;

    // 0x1815939f9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t734;
    *(uint8_t*)0x7fff001fed9e = t735;
    *(uint8_t*)0x7fff001fed9d = t736;
    *(uint8_t*)0x7fff001fed9c = t737;
    *(uint8_t*)0x7fff001fed9b = t738;
    *(uint8_t*)0x7fff001fed9a = t739;
    *(uint8_t*)0x7fff001fed99 = t740;
    *(uint64_t*)0x7fff001fed98 = v6997;

    // 0x181593a05: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t741;
    *(uint8_t*)0x7fff001fede6 = t742;
    *(uint8_t*)0x7fff001fede5 = t743;
    *(uint8_t*)0x7fff001fede4 = t744;
    *(uint8_t*)0x7fff001fede3 = t745;
    *(uint8_t*)0x7fff001fede2 = t746;
    *(uint8_t*)0x7fff001fede1 = t747;
    *(uint64_t*)0x7fff001fede0 = v7010;

    // 0x181593a0e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v7023;

    // 0x181593a1a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t748;
    *(uint8_t*)0x7fff001fed66 = t749;
    *(uint8_t*)0x7fff001fed65 = t750;
    *(uint8_t*)0x7fff001fed64 = t751;
    *(uint8_t*)0x7fff001fed63 = t752;
    *(uint8_t*)0x7fff001fed62 = t753;
    *(uint8_t*)0x7fff001fed61 = t754;
    *(uint64_t*)0x7fff001fed60 = v7036;

    // 0x181593a29: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t755;
    *(uint8_t*)0x7fff001fed5e = t756;
    *(uint8_t*)0x7fff001fed5d = t757;
    *(uint8_t*)0x7fff001fed5c = t758;
    *(uint8_t*)0x7fff001fed5b = t759;
    *(uint8_t*)0x7fff001fed5a = t760;
    *(uint8_t*)0x7fff001fed59 = t761;
    *(uint64_t*)0x7fff001fed58 = v7049;

    // 0x181593a51: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd0fbb2c714141c8e;

    // 0x181593a82: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t762;
    *(uint8_t*)0x7fff001fed76 = t763;
    *(uint8_t*)0x7fff001fed75 = t764;
    *(uint8_t*)0x7fff001fed74 = t765;
    *(uint8_t*)0x7fff001fed73 = t766;
    *(uint8_t*)0x7fff001fed72 = t767;
    *(uint8_t*)0x7fff001fed71 = t768;
    *(uint64_t*)0x7fff001fed70 = v7126;

    // 0x181593aa6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t769;
    *(uint8_t*)0x7fff001fed7e = t770;
    *(uint8_t*)0x7fff001fed7d = t771;
    *(uint8_t*)0x7fff001fed7c = t772;
    *(uint8_t*)0x7fff001fed7b = t773;
    *(uint8_t*)0x7fff001fed7a = t774;
    *(uint8_t*)0x7fff001fed79 = t775;
    *(uint64_t*)0x7fff001fed78 = v7163;

    // 0x181593ab5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t776;
    *(uint8_t*)0x7fff001fed86 = t777;
    *(uint8_t*)0x7fff001fed85 = t778;
    *(uint8_t*)0x7fff001fed84 = t779;
    *(uint8_t*)0x7fff001fed83 = t780;
    *(uint8_t*)0x7fff001fed82 = t781;
    *(uint8_t*)0x7fff001fed81 = t782;
    *(uint64_t*)0x7fff001fed80 = v7176;

    // 0x181593ac4: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t783;
    *(uint8_t*)0x7fff001fed8e = t784;
    *(uint8_t*)0x7fff001fed8d = t785;
    *(uint8_t*)0x7fff001fed8c = t786;
    *(uint8_t*)0x7fff001fed8b = t787;
    *(uint8_t*)0x7fff001fed8a = t788;
    *(uint8_t*)0x7fff001fed89 = t789;
    *(uint64_t*)0x7fff001fed88 = v7189;

    // 0x181593adb: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t790;
    *(uint8_t*)0x7fff001fed6e = t791;
    *(uint8_t*)0x7fff001fed6d = t792;
    *(uint8_t*)0x7fff001fed6c = t793;
    *(uint8_t*)0x7fff001fed6b = t794;
    *(uint8_t*)0x7fff001fed6a = t795;
    *(uint8_t*)0x7fff001fed69 = t796;
    *(uint64_t*)0x7fff001fed68 = v7204;

    // 0x181593af0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7219;

    // 0x181593b24: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7143;

    // 0x181593b34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7bc27e5cb80ba282;

    // 0x181593b76: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7389;

    // 0x181593bab: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7438;

    // 0x181593beb: mov byte ptr [rdi + rcx], sil
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x181593c0f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7556;

    // 0x181593c23: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x21;
    *(uint8_t*)0x7fff001fee0e = 0xa5;
    *(uint8_t*)0x7fff001fee0d = 0x1;
    *(uint8_t*)0x7fff001fee0c = 0x80;
    *(uint8_t*)0x7fff001fee0b = 0x4;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0xfc;
    *(uint64_t*)0x7fff001fee08 = v7062;

    // 0x181593c54: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7634;

    // 0x181593c92: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7699;

    // 0x181593d4a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t797;
    *(uint8_t*)0x7fff001feda6 = t798;
    *(uint8_t*)0x7fff001feda5 = t799;
    *(uint8_t*)0x7fff001feda4 = t800;
    *(uint8_t*)0x7fff001feda3 = t801;
    *(uint8_t*)0x7fff001feda2 = t802;
    *(uint8_t*)0x7fff001feda1 = t803;
    *(uint64_t*)0x7fff001feda0 = v7202;

    // 0x181593d8d: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7305;

    // 0x181593d99: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8007;

    // 0x181593da1: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8022;

    // 0x181593db1: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v8043;

    // 0x181593dc1: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8064;

    // 0x181593dc8: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t804;
    *(uint8_t*)0x7fff001fee26 = t805;
    *(uint8_t*)0x7fff001fee25 = t806;
    *(uint8_t*)0x7fff001fee24 = t807;
    *(uint8_t*)0x7fff001fee23 = t808;
    *(uint8_t*)0x7fff001fee22 = t809;
    *(uint8_t*)0x7fff001fee21 = t810;
    *(uint64_t*)0x7fff001fee20 = v8079;

    // 0x181593e1b: cmp r13, rcx
    *(bytes<0>*)<sym> = t811;

    // 0x181593e26: and ecx, edi
    *(bytes<0>*)<sym> = t812;

    // 0x181593e2b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t813;
    *(uint8_t*)0x7fff001fee16 = t814;
    *(uint8_t*)0x7fff001fee15 = t815;
    *(uint8_t*)0x7fff001fee14 = t816;
    *(uint8_t*)0x7fff001fee13 = t817;
    *(uint8_t*)0x7fff001fee12 = t818;
    *(uint8_t*)0x7fff001fee11 = t819;
    *(uint64_t*)0x7fff001fee10 = v8196;

    // 0x181593f26: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8487;

    // 0x181593f2a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v6463;

    // 0x181593f4f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8541;

    // 0x181593f82: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t820;
    *(uint8_t*)0x7fff001fedb6 = t821;
    *(uint8_t*)0x7fff001fedb5 = t822;
    *(uint8_t*)0x7fff001fedb4 = t823;
    *(uint8_t*)0x7fff001fedb3 = t824;
    *(uint8_t*)0x7fff001fedb2 = t825;
    *(uint8_t*)0x7fff001fedb1 = t826;
    *(uint64_t*)0x7fff001fedb0 = v8612;

    // 0x181593fbf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x65;
    *(uint8_t*)0x7fff001fedc6 = 0xdc;
    *(uint8_t*)0x7fff001fedc5 = 0x32;
    *(uint8_t*)0x7fff001fedc4 = 0x63;
    *(uint8_t*)0x7fff001fedc3 = 0x18;
    *(uint8_t*)0x7fff001fedc2 = 0x30;
    *(uint8_t*)0x7fff001fedc1 = 0xc6;
    *(uint64_t*)0x7fff001fedc0 = v8684;

    // 0x181593fcb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x65;
    *(uint8_t*)0x7fff001fee2e = 0xdc;
    *(uint8_t*)0x7fff001fee2d = 0x32;
    *(uint8_t*)0x7fff001fee2c = 0x63;
    *(uint8_t*)0x7fff001fee2b = 0x18;
    *(uint8_t*)0x7fff001fee2a = 0x30;
    *(uint8_t*)0x7fff001fee29 = 0xc6;
    *(uint64_t*)0x7fff001fee28 = v8699;

    // 0x181593fd3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x65;
    *(uint8_t*)0x7fff001fedce = 0xdc;
    *(uint8_t*)0x7fff001fedcd = 0x32;
    *(uint8_t*)0x7fff001fedcc = 0x63;
    *(uint8_t*)0x7fff001fedcb = 0x18;
    *(uint8_t*)0x7fff001fedca = 0x30;
    *(uint8_t*)0x7fff001fedc9 = 0xc6;
    *(uint64_t*)0x7fff001fedc8 = v8712;

    // 0x181593fdf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x65;
    *(uint8_t*)0x7fff001fedee = 0xdc;
    *(uint8_t*)0x7fff001feded = 0x32;
    *(uint8_t*)0x7fff001fedec = 0x63;
    *(uint8_t*)0x7fff001fedeb = 0x18;
    *(uint8_t*)0x7fff001fedea = 0x30;
    *(uint8_t*)0x7fff001fede9 = 0xc6;
    *(uint64_t*)0x7fff001fede8 = v8727;

    // 0x1815940b1: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x65;
    *(uint8_t*)0x7fff001fee06 = 0xdc;
    *(uint8_t*)0x7fff001fee05 = 0x32;
    *(uint8_t*)0x7fff001fee04 = 0x63;
    *(uint8_t*)0x7fff001fee03 = 0x18;
    *(uint8_t*)0x7fff001fee02 = 0x30;
    *(uint8_t*)0x7fff001fee01 = 0xc6;
    *(uint64_t*)0x7fff001fee00 = v8740;

    // 0x1815940e7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaae68881cecd36eb;

    // 0x1815940f2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x65;
    *(uint8_t*)0x7fff001fedf6 = 0xdc;
    *(uint8_t*)0x7fff001fedf5 = 0x32;
    *(uint8_t*)0x7fff001fedf4 = 0x63;
    *(uint8_t*)0x7fff001fedf3 = 0x18;
    *(uint8_t*)0x7fff001fedf2 = 0x30;
    *(uint8_t*)0x7fff001fedf1 = 0xc6;
    *(uint64_t*)0x7fff001fedf0 = v9048;

    // 0x181594130: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x69;
    *(uint8_t*)0x7fff001fedfe = 0xd;
    *(uint8_t*)0x7fff001fedfd = 0xb5;
    *(uint8_t*)0x7fff001fedfc = 0x7c;
    *(uint8_t*)0x7fff001fedfb = 0xce;
    *(uint8_t*)0x7fff001fedfa = 0x9e;
    *(uint8_t*)0x7fff001fedf9 = 0x96;
    *(uint64_t*)0x7fff001fedf8 = v9123;

    // 0x1815941ad: or ebx, r10d
    *(bytes<0>*)<sym> = t827;

    // 0x1815941b0: cmp rdx, rsi
    *(bytes<0>*)<sym> = v9261;

    // 0x1815941b3: adc r15d, r10d
    *(bytes<0>*)<sym> = t828;

    // 0x1815941b9: cmp rdx, rcx
    *(bytes<0>*)<sym> = v9261;

    // 0x1815941bc: sbb r15d, ebx
    *(bytes<0>*)<sym> = t829;

    // 0x1815941e1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t830;
    *(uint8_t*)0x7fff001fee26 = t831;
    *(uint8_t*)0x7fff001fee25 = t832;
    *(uint8_t*)0x7fff001fee24 = t833;
    *(uint8_t*)0x7fff001fee23 = t834;
    *(uint8_t*)0x7fff001fee22 = t835;
    *(uint8_t*)0x7fff001fee21 = t836;
    *(uint64_t*)0x7fff001fee20 = v9364;

    // 0x18159424f: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t837;
    *(uint8_t*)0x7fff001fee46 = t838;
    *(uint8_t*)0x7fff001fee45 = t839;
    *(uint8_t*)0x7fff001fee44 = t840;
    *(uint8_t*)0x7fff001fee43 = t841;
    *(uint8_t*)0x7fff001fee42 = t842;
    *(uint8_t*)0x7fff001fee41 = t843;
    *(uint64_t*)0x7fff001fee40 = v9217;

    // 0x181594253: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t844;
    *(uint8_t*)0x7fff001fee4e = t845;
    *(uint8_t*)0x7fff001fee4d = t846;
    *(uint8_t*)0x7fff001fee4c = t847;
    *(uint8_t*)0x7fff001fee4b = t848;
    *(uint8_t*)0x7fff001fee4a = t849;
    *(uint8_t*)0x7fff001fee49 = t850;
    *(uint64_t*)0x7fff001fee48 = v9496;

    // 0x181594273: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t851;
    *(uint8_t*)0x7fff001fee7e = t852;
    *(uint8_t*)0x7fff001fee7d = t853;
    *(uint8_t*)0x7fff001fee7c = t854;
    *(uint8_t*)0x7fff001fee7b = t855;
    *(uint8_t*)0x7fff001fee7a = t856;
    *(uint8_t*)0x7fff001fee79 = t857;
    *(uint64_t*)0x7fff001fee78 = v9558;

    // 0x181594289: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t858;
    *(uint8_t*)0x7fff001feebe = t859;
    *(uint8_t*)0x7fff001feebd = t860;
    *(uint8_t*)0x7fff001feebc = t861;
    *(uint8_t*)0x7fff001feebb = t862;
    *(uint8_t*)0x7fff001feeba = t863;
    *(uint8_t*)0x7fff001feeb9 = t864;
    *(uint64_t*)0x7fff001feeb8 = v9591;

    // 0x1815942c6: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t865;
    *(uint8_t*)0x7fff001feec6 = t866;
    *(uint8_t*)0x7fff001feec5 = t867;
    *(uint8_t*)0x7fff001feec4 = t868;
    *(uint8_t*)0x7fff001feec3 = t869;
    *(uint8_t*)0x7fff001feec2 = t870;
    *(uint8_t*)0x7fff001feec1 = t871;
    *(uint64_t*)0x7fff001feec0 = v9653;

    // 0x1815942e3: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t872;
    *(uint8_t*)0x7fff001feefe = t873;
    *(uint8_t*)0x7fff001feefd = t874;
    *(uint8_t*)0x7fff001feefc = t875;
    *(uint8_t*)0x7fff001feefb = t876;
    *(uint8_t*)0x7fff001feefa = t877;
    *(uint8_t*)0x7fff001feef9 = t878;
    *(uint64_t*)0x7fff001feef8 = v9688;

    // 0x1815942f2: mov eax, r10d
    *(bytes<0>*)<sym> = t879;

    // 0x181594306: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t880;
    *(uint8_t*)0x7fff001fef0e = t881;
    *(uint8_t*)0x7fff001fef0d = t882;
    *(uint8_t*)0x7fff001fef0c = t883;
    *(uint8_t*)0x7fff001fef0b = t884;
    *(uint8_t*)0x7fff001fef0a = t885;
    *(uint8_t*)0x7fff001fef09 = t886;
    *(uint64_t*)0x7fff001fef08 = v9726;

    // 0x18159431c: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t887;
    *(uint8_t*)0x7fff001fef36 = t888;
    *(uint8_t*)0x7fff001fef35 = t889;
    *(uint8_t*)0x7fff001fef34 = t890;
    *(uint8_t*)0x7fff001fef33 = t891;
    *(uint8_t*)0x7fff001fef32 = t892;
    *(uint8_t*)0x7fff001fef31 = t893;
    *(uint64_t*)0x7fff001fef30 = v9759;

    // 0x181594332: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t894;
    *(uint8_t*)0x7fff001fef66 = t895;
    *(uint8_t*)0x7fff001fef65 = t896;
    *(uint8_t*)0x7fff001fef64 = t897;
    *(uint8_t*)0x7fff001fef63 = t898;
    *(uint8_t*)0x7fff001fef62 = t899;
    *(uint8_t*)0x7fff001fef61 = t900;
    *(uint64_t*)0x7fff001fef60 = v9792;

    // 0x181594356: mov eax, r10d
    *(bytes<0>*)<sym> = t901;

    // 0x181594369: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t902;
    *(uint8_t*)0x7fff001fefb6 = t903;
    *(uint8_t*)0x7fff001fefb5 = t904;
    *(uint8_t*)0x7fff001fefb4 = t905;
    *(uint8_t*)0x7fff001fefb3 = t906;
    *(uint8_t*)0x7fff001fefb2 = t907;
    *(uint8_t*)0x7fff001fefb1 = t908;
    *(uint64_t*)0x7fff001fefb0 = v9860;

    // 0x18159437f: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t909;
    *(uint8_t*)0x7fff001fefbe = t910;
    *(uint8_t*)0x7fff001fefbd = t911;
    *(uint8_t*)0x7fff001fefbc = t912;
    *(uint8_t*)0x7fff001fefbb = t913;
    *(uint8_t*)0x7fff001fefba = t914;
    *(uint8_t*)0x7fff001fefb9 = t915;
    *(uint64_t*)0x7fff001fefb8 = v9893;

    // 0x1815943b3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t916;
    *(uint8_t*)0x7fff001fefde = t917;
    *(uint8_t*)0x7fff001fefdd = t918;
    *(uint8_t*)0x7fff001fefdc = t919;
    *(uint8_t*)0x7fff001fefdb = t920;
    *(uint8_t*)0x7fff001fefda = t921;
    *(uint8_t*)0x7fff001fefd9 = t922;
    *(uint64_t*)0x7fff001fefd8 = v9954;

    // 0x18159441a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t923;
    *(uint8_t*)0x7fff001fefe6 = t924;
    *(uint8_t*)0x7fff001fefe5 = t925;
    *(uint8_t*)0x7fff001fefe4 = t926;
    *(uint8_t*)0x7fff001fefe3 = t927;
    *(uint8_t*)0x7fff001fefe2 = t928;
    *(uint8_t*)0x7fff001fefe1 = t929;
    *(uint64_t*)0x7fff001fefe0 = v10064;

    // 0x18159443a: mov qword ptr [r12 + 0x1a8], r10
    *(uint8_t*)0x7fff001fefef = t930;
    *(uint8_t*)0x7fff001fefee = t931;
    *(uint8_t*)0x7fff001fefed = t932;
    *(uint8_t*)0x7fff001fefec = t933;
    *(uint8_t*)0x7fff001fefeb = t934;
    *(uint8_t*)0x7fff001fefea = t935;
    *(uint8_t*)0x7fff001fefe9 = t936;
    *(uint64_t*)0x7fff001fefe8 = v10105;

    // 0x1803ea7fb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x1803ea800;

    // 0x1803ea808: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1803ea80d;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t937;
    *(uint8_t*)0x7fff001feff6 = t938;
    *(uint8_t*)0x7fff001feff5 = t939;
    *(uint8_t*)0x7fff001feff4 = t940;
    *(uint8_t*)0x7fff001feff3 = t941;
    *(uint8_t*)0x7fff001feff2 = t942;
    *(uint8_t*)0x7fff001feff1 = t943;
    *(uint64_t*)0x7fff001feff0 = v10248;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t944;
    *(uint8_t*)0x7fff001fefee = t945;
    *(uint8_t*)0x7fff001fefed = t946;
    *(uint8_t*)0x7fff001fefec = t947;
    *(uint8_t*)0x7fff001fefeb = t948;
    *(uint8_t*)0x7fff001fefea = t949;
    *(uint8_t*)0x7fff001fefe9 = t950;
    *(uint64_t*)0x7fff001fefe8 = v10252;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t951;
    *(uint8_t*)0x7fff001fefe6 = t952;
    *(uint8_t*)0x7fff001fefe5 = t953;
    *(uint8_t*)0x7fff001fefe4 = t954;
    *(uint8_t*)0x7fff001fefe3 = t955;
    *(uint8_t*)0x7fff001fefe2 = t956;
    *(uint8_t*)0x7fff001fefe1 = t957;
    *(uint64_t*)0x7fff001fefe0 = v10272;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10262;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t958;
    *(uint8_t*)0x7fff001fefd6 = t959;
    *(uint8_t*)0x7fff001fefd5 = t960;
    *(uint8_t*)0x7fff001fefd4 = t961;
    *(uint8_t*)0x7fff001fefd3 = t962;
    *(uint8_t*)0x7fff001fefd2 = t963;
    *(uint8_t*)0x7fff001fefd1 = t964;
    *(uint64_t*)0x7fff001fefd0 = v10268;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t965;
    *(uint8_t*)0x7fff001fefce = t966;
    *(uint8_t*)0x7fff001fefcd = t967;
    *(uint8_t*)0x7fff001fefcc = t968;
    *(uint8_t*)0x7fff001fefcb = t969;
    *(uint8_t*)0x7fff001fefca = t970;
    *(uint8_t*)0x7fff001fefc9 = t971;
    *(uint64_t*)0x7fff001fefc8 = v10226;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t972;
    *(uint8_t*)0x7fff001fefc6 = t973;
    *(uint8_t*)0x7fff001fefc5 = t974;
    *(uint8_t*)0x7fff001fefc4 = t975;
    *(uint8_t*)0x7fff001fefc3 = t976;
    *(uint8_t*)0x7fff001fefc2 = t977;
    *(uint8_t*)0x7fff001fefc1 = t978;
    *(uint64_t*)0x7fff001fefc0 = v10282;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t979;
    *(uint8_t*)0x7fff001fefbe = t980;
    *(uint8_t*)0x7fff001fefbd = t981;
    *(uint8_t*)0x7fff001fefbc = t982;
    *(uint8_t*)0x7fff001fefbb = t983;
    *(uint8_t*)0x7fff001fefba = t984;
    *(uint8_t*)0x7fff001fefb9 = t985;
    *(uint64_t*)0x7fff001fefb8 = v10260;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t986;
    *(uint8_t*)0x7fff001fef42 = t987;
    *(uint8_t*)0x7fff001fef41 = t988;
    *(uint32_t*)0x7fff001fef40 = t989;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t986;
    *(uint8_t*)0x7fff001fef7e = t987;
    *(uint8_t*)0x7fff001fef7d = t988;
    *(uint8_t*)0x7fff001fef7c = t990;
    *(uint32_t*)0x7fff001fef7c = t989;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234276fcb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xa885160234276fcd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xa885160234276fcf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xa885160234276fd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xa885160234276fd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0xa885160234276fd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0xa885160234276fd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0xa885160234276fd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0xa885160234276fdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0xa885160234276fdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0xa885160234276fdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0xa885160234276fe1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0xa885160234276fe3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0xa885160234276fe5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0xa885160234276fe7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0xa885160234276fe9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0xa885160234276feb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0xa885160234276fed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0xa885160234276fef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0xa885160234276ff1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0xa885160234276ff3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0xa885160234276ff5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0xa885160234276ff7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0xa885160234276ff9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0xa885160234276ffb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0xa885160234276ffd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0xa885160234276fff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0xa885160234277001: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0xa885160234277003: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0xa885160234277005: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0xa885160234277007: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0xa885160234277009: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0xa88516023427700b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0xa88516023427700d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0xa88516023427700f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0xa885160234277011: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0xa885160234277013: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0xa885160234277015: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0xa885160234277017: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0xa885160234277019: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0xa88516023427701b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;
```
