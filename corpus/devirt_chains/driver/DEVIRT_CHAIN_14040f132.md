# Devirtualized pseudocode — chain driver_14040f132

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040f132` |
| seed | `0xb410a5248a589838` |
| insns_emulated | `2316` |
| expected_insns | `2255` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140484c3b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2041 |
| raw mem_writes | 2391 |
| stmts after lifting | 4432 |
| constant-only writes before fold | 2441 |
| constant-only writes after fold  | 2441 |
| byte-stores coalesced | 240 |
| stmts killed by DCE | 1808 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff0d0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4392 ^ v4388)
    t2 = (v4394 * v4388)
    t3 = (v4405 >> 0x3c)
    t4 = (v4414 >> 0x20)
    t5 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
    t6 = (v4423 ^ v4401)
    t7 = (v4439 ^ v4437)
    t8 = (v4441 * v4437)
    t9 = (v4452 >> 0x3c)
   t10 = (v4461 >> 0x20)
   t11 = (v4463 >> (zext<64>(extract<7:0>(v4454)) & 0x3f))
   t12 = (v4430 * v4388)
   t13 = (v4470 ^ v4448)
   t14 = (v4481 * v4437)
   t15 = (v4488 ^ v4477)
   t16 = (v4501 ^ v4499)
   t17 = (v4503 * v4499)
   t18 = (v4514 >> 0x3c)
   t19 = (v4523 >> 0x20)
   t20 = (v4525 >> (zext<64>(extract<7:0>(v4516)) & 0x3f))
   t21 = (v4539 ^ v4492)
   t22 = (v4532 ^ v4510)
   t23 = (v4548 * v4499)
   t24 = (v4555 ^ v4477)
   t25 = (v4566 ^ v4559)
   t26 = (v4568 | v4541)
   t27 = (v4584 ^ v4582)
   t28 = (v4586 * v4582)
   t29 = (v4597 >> 0x3c)
   t30 = (v4606 >> 0x20)
   t31 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
   t32 = (v4615 ^ v4593)
   t33 = (v4622 * v4582)
   t34 = (v4629 ^ v4477)
   t35 = (v4640 ^ v4633)
   t36 = (v4642 | v4575)
   t37 = concat(0x0, ((v4716 == 1) ? 0x1 : 0x0))
   t38 = (v4390 ^ v4724)
   t39 = (v4726 * v4724)
   t40 = (v4737 >> 0x3c)
   t41 = (v4746 >> 0x20)
   t42 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t43 = (v4755 ^ v4733)
   t44 = (v4780 * v4724)
   t45 = (v4787 ^ v4477)
   t46 = (v4791 - v4669)
   t47 = (v4816 ^ v4814)
   t48 = (v4818 * v4814)
   t49 = (v4829 >> 0x3c)
   t50 = (v4838 >> 0x20)
   t51 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
   t52 = (v4854 + v4806)
   t53 = (v4847 ^ v4825)
   t54 = (v4899 * v4814)
   t55 = (v4912 ^ v4910)
   t56 = (v4914 * v4910)
   t57 = (v4925 >> 0x3c)
   t58 = (v4934 >> 0x20)
   t59 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
   t60 = (v4943 ^ v4921)
   t61 = (v4950 * v4910)
   t62 = (v4957 ^ v4906)
   t63 = (v4970 ^ v4968)
   t64 = (v4972 * v4968)
   t65 = (v4983 >> 0x3c)
   t66 = (v4992 >> 0x20)
   t67 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
   t68 = (v5008 ^ v4961)
   t69 = (v5001 ^ v4979)
   t70 = (v5017 * v4968)
   t71 = (v5024 ^ v4906)
   t72 = (v5035 ^ v5028)
   t73 = (v5037 | v5010)
   t74 = (v5053 ^ v5051)
   t75 = (v5055 * v5051)
   t76 = (v5066 >> 0x3c)
   t77 = (v5075 >> 0x20)
   t78 = (v5077 >> (zext<64>(extract<7:0>(v5068)) & 0x3f))
   t79 = (v5084 ^ v5062)
   t80 = (v5091 * v5051)
   t81 = (v5098 ^ v4906)
   t82 = (v5109 ^ v5102)
   t83 = (v5111 | v5044)
   t84 = concat(0x0, ((v5147 == 1) ? 0x1 : 0x0))
   t85 = (v5160 ^ v5158)
   t86 = (v5162 * v5158)
   t87 = (v5173 >> 0x3c)
   t88 = (v5182 >> 0x20)
   t89 = (v5184 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
   t90 = (v5191 ^ v5169)
   t91 = (v5198 * v5158)
   t92 = (v5205 ^ v4906)
   t93 = (v5209 - v4669)
   t94 = (v5248 + v5240)
   t95 = zext<?>(v5336)
   t96 = zext<?>(v5339)
   t97 = zext<?>(v5347)
   t98 = zext<?>(v5350)
   t99 = zext<?>(v5358)
  t100 = zext<?>(v5367)
  t101 = zext<?>(v5370)
  t102 = zext<?>(v5378)
  t103 = zext<?>(v5387)
  t104 = zext<?>(v5390)
  t105 = zext<?>(v5399)
  t106 = (v5407 >> 0x1b)
  t107 = zext<?>(v5416)
  t108 = zext<?>(v5419)
  t109 = (v5427 >> 0x1a)
  t110 = zext<?>(v5436)
  t111 = concat(0x0, (((~(v5453) & ~(v5457)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5469)
  t113 = zext<?>(v5480)
  t114 = zext<?>(v5489)
  t115 = (v5490 << 0x1b)
  t116 = (v5500 | v5400)
  t117 = zext<?>(v5514)
  t118 = zext<?>(v5522)
  t119 = (v5530 >> 0x36)
  t120 = (v5539 >> 0x35)
  t121 = zext<?>(v5548)
  t122 = concat(0x0, (((~(v5565) & ~(v5569)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5573)
  t124 = zext<?>(v5582)
  t125 = concat(0x0, ((v5603 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5607)
  t127 = zext<?>(v5615)
  t128 = zext<?>(v5623)
  t129 = concat(extract<63:16>(v5532), (extract<15:0>(v5532) + zext<?>(v5633)))
  t130 = zext<?>(v5664)
  t131 = (v5673 & v5507)
  t132 = zext<?>(v5682)
  t133 = (v5683 << 0x36)
  t134 = (v5675 - v5698)
  t135 = (v5700 + v5691)
  t136 = (v5830 * v5832)
  t137 = (v5844 * v5840)
  t138 = (v5846 + v5834)
  t139 = (v5878 * v5832)
  t140 = (v5884 * v5840)
  t141 = (v5886 + v5880)
  t142 = concat(0x613e144e923e91, ((v4716 == 0) ? 0x1 : 0x0))
  t143 = concat(0x613e144e923e91, (((v4716 == 0) ? 0x1 : 0x0) | 0x1))
  t144 = concat(0x613e144e923e91, ((((v4716 == 0) ? 0x1 : 0x0) | 0x1) & 0x85))
  t145 = (v5961 - v5963)
  t146 = zext<?>(v5974)
  t147 = (v5977 * v5965)
  t148 = (v5984 + v5963)
  t149 = (v3156 - v6029)
  t150 = (v6050 + v6029)
  t151 = zext<?>(v6108)
  t152 = -(v6109)
  t153 = (v6121 + v6109)
  t154 = (v6144 - v6146)
  t155 = (v6156 + v6146)
  t156 = (v6106 - v6179)
  t157 = (v6189 + v6179)
  t158 = (v6212 - v6214)
  t159 = (v7527 ^ v7525)
  t160 = (v7529 * v7525)
  t161 = (v7540 >> 0x3c)
  t162 = (v7549 >> 0x20)
  t163 = (v7551 >> (zext<64>(extract<7:0>(v7542)) & 0x3f))
  t164 = (v6838 ^ v7565)
  t165 = (v7569 * v7565)
  t166 = (v7580 >> 0x3c)
  t167 = (v7589 >> 0x20)
  t168 = (v7591 >> (zext<64>(extract<7:0>(v7582)) & 0x3f))
  t169 = (v7558 ^ v7536)
  t170 = (v7605 * v7525)
  t171 = (v7598 ^ v7576)
  t172 = (v7616 * v7565)
  t173 = (v7612 ^ v7623)
  t174 = (v7634 ^ v7627)
  t175 = (v7645 ^ v7643)
  t176 = (v7647 * v7643)
  t177 = (v7658 >> 0x3c)
  t178 = (v7667 >> 0x20)
  t179 = (v7669 >> (zext<64>(extract<7:0>(v7660)) & 0x3f))
  t180 = (v7676 ^ v7654)
  t181 = (v7683 * v7643)
  t182 = (v7690 ^ v7623)
  t183 = (v7701 ^ v7694)
  t184 = (v7703 | v7636)
  t185 = concat(extract<63:8>(v7636), ((v7785 == 1) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v7636), 0x0)
  t187 = (v7809 ^ v7796)
  t188 = (v7811 * v7796)
  t189 = (v7822 >> 0x3c)
  t190 = (v7831 >> 0x20)
  t191 = (v7833 >> (zext<64>(extract<7:0>(v7824)) & 0x3f))
  t192 = (v7840 ^ v7818)
  t193 = (v7847 * v7796)
  t194 = (v7854 ^ v7623)
  t195 = concat(0x0, ((v7880 == 1) ? 0x1 : 0x0))
  t196 = (v7888 ^ v7886)
  t197 = (v7890 * v7886)
  t198 = (v7901 >> 0x3c)
  t199 = (v7910 >> 0x20)
  t200 = (v7912 >> (zext<64>(extract<7:0>(v7903)) & 0x3f))
  t201 = (v7919 ^ v7897)
  t202 = (v7946 * v7886)
  t203 = (v7953 ^ v7623)
  t204 = (v8006 + v7998)
  t205 = (v8072 ^ v8068)
  t206 = (v8074 * v8068)
  t207 = (v8085 >> 0x3c)
  t208 = (v8094 >> 0x20)
  t209 = (v8096 >> (zext<64>(extract<7:0>(v8087)) & 0x3f))
  t210 = (v8103 ^ v8081)
  t211 = (v8119 ^ v8117)
  t212 = (v8121 * v8117)
  t213 = (v8132 >> 0x3c)
  t214 = (v8141 >> 0x20)
  t215 = (v8143 >> (zext<64>(extract<7:0>(v8134)) & 0x3f))
  t216 = (v8110 * v8068)
  t217 = (v8150 ^ v8128)
  t218 = (v8161 * v8117)
  t219 = (v8168 ^ v8157)
  t220 = (v8181 ^ v8179)
  t221 = (v8183 * v8179)
  t222 = (v8194 >> 0x3c)
  t223 = (v8203 >> 0x20)
  t224 = (v8205 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t225 = (v8219 ^ v8172)
  t226 = (v8212 ^ v8190)
  t227 = (v8228 * v8179)
  t228 = (v8235 ^ v8157)
  t229 = (v8246 ^ v8239)
  t230 = (v8248 | v8221)
  t231 = (v8264 ^ v8262)
  t232 = (v8266 * v8262)
  t233 = (v8277 >> 0x3c)
  t234 = (v8286 >> 0x20)
  t235 = (v8288 >> (zext<64>(extract<7:0>(v8279)) & 0x3f))
  t236 = (v8295 ^ v8273)
  t237 = (v8302 * v8262)
  t238 = (v8309 ^ v8157)
  t239 = (v8320 ^ v8313)
  t240 = (v8322 | v8255)
  t241 = concat(0x0, ((v8396 == 1) ? 0x1 : 0x0))
  t242 = (v8070 ^ v8404)
  t243 = (v8406 * v8404)
  t244 = (v8417 >> 0x3c)
  t245 = (v8426 >> 0x20)
  t246 = (v8428 >> (zext<64>(extract<7:0>(v8419)) & 0x3f))
  t247 = (v8435 ^ v8413)
  t248 = (v8460 * v8404)
  t249 = (v8467 ^ v8157)
  t250 = (v8496 ^ v8494)
  t251 = (v8498 * v8494)
  t252 = (v8509 >> 0x3c)
  t253 = (v8518 >> 0x20)
  t254 = (v8520 >> (zext<64>(extract<7:0>(v8511)) & 0x3f))
  t255 = (v8534 + v8486)
  t256 = (v8527 ^ v8505)
  t257 = (v8579 * v8494)
  t258 = (v8592 ^ v8590)
  t259 = (v8594 * v8590)
  t260 = (v8605 >> 0x3c)
  t261 = (v8614 >> 0x20)
  t262 = (v8616 >> (zext<64>(extract<7:0>(v8607)) & 0x3f))
  t263 = (v8623 ^ v8601)
  t264 = (v8630 * v8590)
  t265 = (v8637 ^ v8586)
  t266 = (v8650 ^ v8648)
  t267 = (v8652 * v8648)
  t268 = (v8663 >> 0x3c)
  t269 = (v8672 >> 0x20)
  t270 = (v8674 >> (zext<64>(extract<7:0>(v8665)) & 0x3f))
  t271 = (v8688 ^ v8641)
  t272 = (v8681 ^ v8659)
  t273 = (v8697 * v8648)
  t274 = (v8704 ^ v8586)
  t275 = (v8715 ^ v8708)
  t276 = (v8717 | v8690)
  t277 = (v8733 ^ v8731)
  t278 = (v8735 * v8731)
  t279 = (v8746 >> 0x3c)
  t280 = (v8755 >> 0x20)
  t281 = (v8757 >> (zext<64>(extract<7:0>(v8748)) & 0x3f))
  t282 = (v8764 ^ v8742)
  t283 = (v8771 * v8731)
  t284 = (v8778 ^ v8586)
  t285 = (v8789 ^ v8782)
  t286 = (v8791 | v8724)
  t287 = concat(0x0, ((v8827 == 1) ? 0x1 : 0x0))
  t288 = (v8840 ^ v8838)
  t289 = (v8842 * v8838)
  t290 = (v8853 >> 0x3c)
  t291 = (v8862 >> 0x20)
  t292 = (v8864 >> (zext<64>(extract<7:0>(v8855)) & 0x3f))
  t293 = (v8871 ^ v8849)
  t294 = (v8878 * v8838)
  t295 = (v8885 ^ v8586)
  t296 = (v8928 + v8920)
  t297 = zext<?>(v9016)
  t298 = zext<?>(v9019)
  t299 = zext<?>(v9027)
  t300 = zext<?>(v9030)
  t301 = zext<?>(v9038)
  t302 = zext<?>(v9047)
  t303 = zext<?>(v9050)
  t304 = zext<?>(v9058)
  t305 = zext<?>(v9067)
  t306 = zext<?>(v9070)
  t307 = zext<?>(v9079)
  t308 = (v9087 >> 0x1b)
  t309 = zext<?>(v9096)
  t310 = zext<?>(v9099)
  t311 = (v9107 >> 0x1a)
  t312 = zext<?>(v9116)
  t313 = concat(0x0, (((~(v9133) & ~(v9137)) == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v9149)
  t315 = zext<?>(v9160)
  t316 = zext<?>(v9169)
  t317 = (v9170 << 0x1b)
  t318 = (v9180 | v9080)
  t319 = zext<?>(v9194)
  t320 = zext<?>(v9202)
  t321 = (v9210 >> 0x36)
  t322 = (v9219 >> 0x35)
  t323 = zext<?>(v9228)
  t324 = concat(0x0, (((~(v9245) & ~(v9249)) == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v9253)
  t326 = zext<?>(v9262)
  t327 = concat(0x0, ((v9283 == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v9287)
  t329 = zext<?>(v9295)
  t330 = zext<?>(v9303)
  t331 = concat(extract<63:16>(v9212), (extract<15:0>(v9212) + zext<?>(v9313)))
  t332 = zext<?>(v9344)
  t333 = (v9353 & v9187)
  t334 = zext<?>(v9362)
  t335 = (v9363 << 0x36)
  t336 = (v9355 - v9378)
  t337 = (v9380 + v9371)
  t338 = (v9447 + v7957)
  t339 = (v9487 + v9479)
  t340 = (v9510 * v9512)
  t341 = (v9558 * v9512)
  t342 = concat(0x2b16aecea0834f, ((v8396 == 0) ? 0x1 : 0x0))
  t343 = concat(0x2b16aecea0834f, (((v8396 == 0) ? 0x1 : 0x0) | 0x1))
  t344 = concat(0x2b16aecea0834f, ((((v8396 == 0) ? 0x1 : 0x0) | 0x1) & 0x41))
  t345 = (v9641 - v9643)
  t346 = zext<?>(v9654)
  t347 = (v9657 * v9645)
  t348 = (v9664 + v9643)
  t349 = zext<?>(v9788)
  t350 = (v9791 - v9789)
  t351 = (v9892 - v9894)
  t352 = zext<?>(v10228)
  t353 = zext<?>(v10379)
  t354 = zext<?>(v10440)
  t355 = zext<?>(v10471)
  t356 = zext<?>(v10502)
  t357 = zext<?>(v10773)
  t358 = zext<?>(v10834)
  t359 = zext<?>(v10925)
  t360 = concat(v10483, v10484, v10485, v10486, v10487, v10488, v10489, v10490)
  t361 = (v12104 ^ v12102)
  t362 = (v12106 * v12102)
  t363 = (v12117 >> 0x3c)
  t364 = (v12126 >> 0x20)
  t365 = (v12128 >> (zext<64>(extract<7:0>(v12119)) & 0x3f))
  t366 = (v11415 ^ v12142)
  t367 = (v12146 * v12142)
  t368 = (v12157 >> 0x3c)
  t369 = (v12166 >> 0x20)
  t370 = (v12168 >> (zext<64>(extract<7:0>(v12159)) & 0x3f))
  t371 = (v12135 ^ v12113)
  t372 = (v12182 * v12102)
  t373 = (v12175 ^ v12153)
  t374 = (v12193 * v12142)
  t375 = (v12189 ^ v12200)
  t376 = (v12211 ^ v12204)
  t377 = (v12222 ^ v12220)
  t378 = (v12224 * v12220)
  t379 = (v12235 >> 0x3c)
  t380 = (v12244 >> 0x20)
  t381 = (v12246 >> (zext<64>(extract<7:0>(v12237)) & 0x3f))
  t382 = (v12253 ^ v12231)
  t383 = (v12260 * v12220)
  t384 = (v12267 ^ v12200)
  t385 = (v12278 ^ v12271)
  t386 = (v12280 | v12213)
  t387 = concat(extract<63:8>(v12213), ((v12362 == 1) ? 0x1 : 0x0))
  t388 = concat(extract<63:8>(v12213), (((v12362 == 1) ? 0x1 : 0x0) & 0x1))
  t389 = (v12386 ^ v12373)
  t390 = (v12388 * v12373)
  t391 = (v12399 >> 0x3c)
  t392 = (v12408 >> 0x20)
  t393 = (v12410 >> (zext<64>(extract<7:0>(v12401)) & 0x3f))
  t394 = (v12417 ^ v12395)
  t395 = (v12424 * v12373)
  t396 = (v12431 ^ v12200)
  t397 = concat(0x0, ((v12457 == 1) ? 0x1 : 0x0))
  t398 = (v12465 ^ v12463)
  t399 = (v12467 * v12463)
  t400 = (v12478 >> 0x3c)
  t401 = (v12487 >> 0x20)
  t402 = (v12489 >> (zext<64>(extract<7:0>(v12480)) & 0x3f))
  t403 = zext<?>(v12504)
  t404 = zext<?>(v12507)
  t405 = (v12496 ^ v12474)
  t406 = (v12526 * v12463)
  t407 = (v12533 ^ v12200)
  t408 = (v12576 - v12568)
  t409 = (v12586 + v12578)
  t410 = (v12588 * v12508)
  t411 = (v12652 ^ v12648)
  t412 = (v12654 * v12648)
  t413 = (v12665 >> 0x3c)
  t414 = (v12674 >> 0x20)
  t415 = (v12676 >> (zext<64>(extract<7:0>(v12667)) & 0x3f))
  t416 = (v12683 ^ v12661)
  t417 = (v12699 ^ v12697)
  t418 = (v12701 * v12697)
  t419 = (v12712 >> 0x3c)
  t420 = (v12721 >> 0x20)
  t421 = (v12723 >> (zext<64>(extract<7:0>(v12714)) & 0x3f))
  t422 = (v12690 * v12648)
  t423 = (v12730 ^ v12708)
  t424 = (v12741 * v12697)
  t425 = (v12748 ^ v12737)
  t426 = (v12761 ^ v12759)
  t427 = (v12763 * v12759)
  t428 = (v12774 >> 0x3c)
  t429 = (v12783 >> 0x20)
  t430 = (v12785 >> (zext<64>(extract<7:0>(v12776)) & 0x3f))
  t431 = (v12799 ^ v12752)
  t432 = (v12792 ^ v12770)
  t433 = (v12808 * v12759)
  t434 = (v12815 ^ v12737)
  t435 = (v12826 ^ v12819)
  t436 = (v12828 | v12801)
  t437 = (v12844 ^ v12842)
  t438 = (v12846 * v12842)
  t439 = (v12857 >> 0x3c)
  t440 = (v12866 >> 0x20)
  t441 = (v12868 >> (zext<64>(extract<7:0>(v12859)) & 0x3f))
  t442 = (v12875 ^ v12853)
  t443 = (v12882 * v12842)
  t444 = (v12889 ^ v12737)
  t445 = (v12900 ^ v12893)
  t446 = (v12568 + v12600)
  t447 = (v12937 - v12929)
  t448 = (v12902 | v12835)
  t449 = concat(0x0, ((v12976 == 1) ? 0x1 : 0x0))
  t450 = (v12650 ^ v12984)
  t451 = (v12986 * v12984)
  t452 = (v12997 >> 0x3c)
  t453 = (v13006 >> 0x20)
  t454 = (v13008 >> (zext<64>(extract<7:0>(v12999)) & 0x3f))
  t455 = zext<?>(v13022)
  t456 = (v13015 ^ v12993)
  t457 = (v13041 * v12984)
  t458 = (v13048 ^ v12737)
  t459 = (v13052 - v12929)
  t460 = (v13059 - v12960)
  t461 = (v13115 + v13067)
  t462 = (v13117 * v13023)
  t463 = (v12960 + v13125)
  t464 = (v13129 + v12929)
  t465 = (v13150 - v13142)
  t466 = (v13470 - v12929)
  t467 = (v13477 - v12960)
  t468 = (v13485 - v13125)
  t469 = (v13509 + v13501)
  t470 = (v13521 + v12596)
  t471 = (v13529 + v13129)
  t472 = (v13545 + v13557)
  t473 = (v13910 - v13932)
  t474 = (v13934 + v13925)
  t475 = (v14001 + v12537)
  t476 = (v14019 - v14029)
  t477 = (v14041 + v14033)
  t478 = (v14043 * v14051)
  t479 = (v14051 | v14027)
  t480 = (v14064 * v14066)
  t481 = (v14072 * v14066)
  t482 = (v14078 * v14074)
  t483 = (v14080 + v14068)
  t484 = (v14092 | v13023)
  t485 = (v14112 * v14066)
  t486 = (v14118 * v14074)
  t487 = (v14120 + v14114)
  t488 = (v14124 * v14134)
  t489 = (v14141 + v14084)
  t490 = concat(extract<63:8>(v14094), 0x0)
  t491 = concat(0x8ea516bb5b0761, ((v12976 == 0) ? 0x1 : 0x0))
  t492 = concat(0x8ea516bb5b0761, (((v12976 == 0) ? 0x1 : 0x0) & 0xe))
  t493 = zext<?>(v14208)
  t494 = (v14211 * v14199)
  t495 = (v14241 * v14057)
  t496 = (v14247 * v14243)
  t497 = (v14249 + v11205)
  t498 = (v14255 * v14134)
  t499 = (v14134 | v14057)
  t500 = (v14265 * v14277)
  t501 = (v14284 + v14263)
  t502 = (v14307 * v14253)
  t503 = (v14309 + v11072)
  t504 = (v14273 + v14313)
  t505 = (v14346 * v14277)
  t506 = (v14381 * v14277)
  t507 = (v14389 + v14379)
  t508 = (v14414 * v14277)
  t509 = (v14422 + v14412)
  t510 = (v14445 - v14447)
  t511 = (v14484 * v14057)
  t512 = (v14492 + v14482)
  t513 = (v14525 + v14053)
  t514 = (v14585 * v14057)
  t515 = (v14057 * v14597)
  t516 = (v14603 + v14599)
  t517 = (v14605 * v14094)
  t518 = (v14599 - v14613)
  t519 = (v14625 + v14617)
  t520 = (v14593 + v14554)
  t521 = (v14639 + v14613)
  t522 = (v14663 + v14655)
  t523 = (v14665 + v13567)
  t524 = extract<63:56>(v2048)
  t525 = extract<55:48>(v2048)
  t526 = extract<47:40>(v2048)
  t527 = extract<39:32>(v2048)
  t528 = extract<31:24>(v2048)
  t529 = extract<23:16>(v2048)
  t530 = extract<15:8>(v2048)
  t531 = extract<63:56>(v2050)
  t532 = extract<55:48>(v2050)
  t533 = extract<47:40>(v2050)
  t534 = extract<39:32>(v2050)
  t535 = extract<31:24>(v2050)
  t536 = extract<23:16>(v2050)
  t537 = extract<15:8>(v2050)
  t538 = extract<63:56>(v2054)
  t539 = extract<55:48>(v2054)
  t540 = extract<47:40>(v2054)
  t541 = extract<39:32>(v2054)
  t542 = extract<31:24>(v2054)
  t543 = extract<23:16>(v2054)
  t544 = extract<15:8>(v2054)
  t545 = extract<63:56>(v2058)
  t546 = extract<55:48>(v2058)
  t547 = extract<47:40>(v2058)
  t548 = extract<39:32>(v2058)
  t549 = extract<31:24>(v2058)
  t550 = extract<23:16>(v2058)
  t551 = extract<15:8>(v2058)
  t552 = extract<63:56>(v2056)
  t553 = extract<55:48>(v2056)
  t554 = extract<47:40>(v2056)
  t555 = extract<39:32>(v2056)
  t556 = extract<31:24>(v2056)
  t557 = extract<23:16>(v2056)
  t558 = extract<15:8>(v2056)
  t559 = extract<63:56>(v2051)
  t560 = extract<55:48>(v2051)
  t561 = extract<47:40>(v2051)
  t562 = extract<39:32>(v2051)
  t563 = extract<31:24>(v2051)
  t564 = extract<23:16>(v2051)
  t565 = extract<15:8>(v2051)
  t566 = extract<63:56>(v2053)
  t567 = extract<55:48>(v2053)
  t568 = extract<47:40>(v2053)
  t569 = extract<39:32>(v2053)
  t570 = extract<31:24>(v2053)
  t571 = extract<23:16>(v2053)
  t572 = extract<15:8>(v2053)
  t573 = extract<63:56>(v2055)
  t574 = extract<55:48>(v2055)
  t575 = extract<47:40>(v2055)
  t576 = extract<39:32>(v2055)
  t577 = extract<31:24>(v2055)
  t578 = extract<23:16>(v2055)
  t579 = extract<15:8>(v2055)
  t580 = extract<63:56>(v2057)
  t581 = extract<55:48>(v2057)
  t582 = extract<47:40>(v2057)
  t583 = extract<39:32>(v2057)
  t584 = extract<31:24>(v2057)
  t585 = extract<23:16>(v2057)
  t586 = extract<15:8>(v2057)
  t587 = extract<63:56>(v2403)
  t588 = extract<55:48>(v2403)
  t589 = extract<47:40>(v2403)
  t590 = extract<39:32>(v2403)
  t591 = extract<31:24>(v2403)
  t592 = extract<23:16>(v2403)
  t593 = extract<15:8>(v2403)
  t594 = extract<63:56>(v2059)
  t595 = extract<55:48>(v2059)
  t596 = extract<47:40>(v2059)
  t597 = extract<39:32>(v2059)
  t598 = extract<31:24>(v2059)
  t599 = extract<23:16>(v2059)
  t600 = extract<15:8>(v2059)
  t601 = extract<63:56>(v2049)
  t602 = extract<55:48>(v2049)
  t603 = extract<47:40>(v2049)
  t604 = extract<39:32>(v2049)
  t605 = extract<31:24>(v2049)
  t606 = extract<23:16>(v2049)
  t607 = extract<15:8>(v2049)
  t608 = extract<63:56>(v3117)
  t609 = extract<55:48>(v3117)
  t610 = extract<47:40>(v3117)
  t611 = extract<39:32>(v3117)
  t612 = extract<31:24>(v3117)
  t613 = extract<23:16>(v3117)
  t614 = extract<15:8>(v3117)
  t615 = extract<63:56>(v3130)
  t616 = extract<55:48>(v3130)
  t617 = extract<47:40>(v3130)
  t618 = extract<39:32>(v3130)
  t619 = extract<31:24>(v3130)
  t620 = extract<23:16>(v3130)
  t621 = extract<15:8>(v3130)
  t622 = extract<63:56>(v3143)
  t623 = extract<55:48>(v3143)
  t624 = extract<47:40>(v3143)
  t625 = extract<39:32>(v3143)
  t626 = extract<31:24>(v3143)
  t627 = extract<23:16>(v3143)
  t628 = extract<15:8>(v3143)
  t629 = extract<63:56>(v3160)
  t630 = extract<55:48>(v3160)
  t631 = extract<47:40>(v3160)
  t632 = extract<39:32>(v3160)
  t633 = extract<31:24>(v3160)
  t634 = extract<23:16>(v3160)
  t635 = extract<15:8>(v3160)
  t636 = extract<63:56>(v3173)
  t637 = extract<55:48>(v3173)
  t638 = extract<47:40>(v3173)
  t639 = extract<39:32>(v3173)
  t640 = extract<31:24>(v3173)
  t641 = extract<23:16>(v3173)
  t642 = extract<15:8>(v3173)
  t643 = extract<63:56>(v3186)
  t644 = extract<55:48>(v3186)
  t645 = extract<47:40>(v3186)
  t646 = extract<39:32>(v3186)
  t647 = extract<31:24>(v3186)
  t648 = extract<23:16>(v3186)
  t649 = extract<15:8>(v3186)
  t650 = ((v4716 == 0) ? 0x1 : 0x0)
  t651 = extract<31:0>(v3156)
  t652 = (v5336 & 0x7ffffff)
  t653 = (v5347 & 0x1415e8f)
  t654 = (v5350 + v5350)
  t655 = extract<31:0>((0x5415e8f + v3156))
  t656 = (v5367 & 0x7ffffff)
  t657 = -(v5358)
  t658 = extract<31:0>((v5379 + v3156))
  t659 = (v5387 + 0x5415e8f)
  t660 = (v5390 & 0x7ffffff)
  t661 = extract<31:0>(v5409)
  t662 = (v5416 & 0x7ffffff)
  t663 = (extract<31:0>(v5429) & 0x5ab3a99)
  t664 = (v5399 - v5370)
  t665 = (v5370 - v5339)
  t666 = ((extract<31:0>(v5409) + 0x2d59d4c) + zext<?>(v5463))
  t667 = (v5469 - v5436)
  t668 = (v5480 - extract<31:0>(v5459))
  t669 = (v5489 & 0x7ffffff)
  t670 = (v5469 & 0x7ffffff)
  t671 = (extract<31:0>(v5541) & 0x366)
  t672 = (v5514 - v5522)
  t673 = (v5436 + extract<31:0>(v5459))
  t674 = -(v5573)
  t675 = (v5582 & 0x7ffffff)
  t676 = (extract<31:0>(v5605) & extract<31:0>(v5459))
  t677 = (v5607 | extract<31:0>(v5571))
  t678 = (v5615 | v5548)
  t679 = (v5522 - v5419)
  t680 = (extract<31:0>(v5656) - v5623)
  t681 = (v5664 + 0x3b3)
  t682 = extract<63:56>(v5720)
  t683 = extract<55:48>(v5720)
  t684 = extract<47:40>(v5720)
  t685 = extract<39:32>(v5720)
  t686 = extract<31:24>(v5720)
  t687 = extract<23:16>(v5720)
  t688 = extract<15:8>(v5720)
  t689 = extract<63:56>(v5911)
  t690 = extract<55:48>(v5911)
  t691 = extract<47:40>(v5911)
  t692 = extract<39:32>(v5911)
  t693 = extract<31:24>(v5911)
  t694 = extract<23:16>(v5911)
  t695 = extract<15:8>(v5911)
  t696 = ((((v4716 == 0) ? 0x1 : 0x0) | 0x1) & 0x85)
  t697 = zext<?>(v5973)
  t698 = extract<63:56>(v5988)
  t699 = extract<55:48>(v5988)
  t700 = extract<47:40>(v5988)
  t701 = extract<39:32>(v5988)
  t702 = extract<31:24>(v5988)
  t703 = extract<23:16>(v5988)
  t704 = extract<15:8>(v5988)
  t705 = extract<63:56>(v6054)
  t706 = extract<55:48>(v6054)
  t707 = extract<47:40>(v6054)
  t708 = extract<39:32>(v6054)
  t709 = extract<31:24>(v6054)
  t710 = extract<23:16>(v6054)
  t711 = extract<15:8>(v6054)
  t712 = extract<31:0>(v6106)
  t713 = extract<63:56>(v6125)
  t714 = extract<55:48>(v6125)
  t715 = extract<47:40>(v6125)
  t716 = extract<39:32>(v6125)
  t717 = extract<31:24>(v6125)
  t718 = extract<23:16>(v6125)
  t719 = extract<15:8>(v6125)
  t720 = extract<63:56>(v6160)
  t721 = extract<55:48>(v6160)
  t722 = extract<47:40>(v6160)
  t723 = extract<39:32>(v6160)
  t724 = extract<31:24>(v6160)
  t725 = extract<23:16>(v6160)
  t726 = extract<15:8>(v6160)
  t727 = extract<63:56>(v6193)
  t728 = extract<55:48>(v6193)
  t729 = extract<47:40>(v6193)
  t730 = extract<39:32>(v6193)
  t731 = extract<31:24>(v6193)
  t732 = extract<23:16>(v6193)
  t733 = extract<15:8>(v6193)
  t734 = extract<63:56>(v6228)
  t735 = extract<55:48>(v6228)
  t736 = extract<47:40>(v6228)
  t737 = extract<39:32>(v6228)
  t738 = extract<31:24>(v6228)
  t739 = extract<23:16>(v6228)
  t740 = extract<15:8>(v6228)
  t741 = extract<63:56>(v6458)
  t742 = extract<55:48>(v6458)
  t743 = extract<47:40>(v6458)
  t744 = extract<39:32>(v6458)
  t745 = extract<31:24>(v6458)
  t746 = extract<23:16>(v6458)
  t747 = extract<15:8>(v6458)
  t748 = extract<63:56>(v6797)
  t749 = extract<55:48>(v6797)
  t750 = extract<47:40>(v6797)
  t751 = extract<39:32>(v6797)
  t752 = extract<31:24>(v6797)
  t753 = extract<23:16>(v6797)
  t754 = extract<15:8>(v6797)
  t755 = extract<63:56>(v6810)
  t756 = extract<55:48>(v6810)
  t757 = extract<47:40>(v6810)
  t758 = extract<39:32>(v6810)
  t759 = extract<31:24>(v6810)
  t760 = extract<23:16>(v6810)
  t761 = extract<15:8>(v6810)
  t762 = extract<63:56>(v6823)
  t763 = extract<55:48>(v6823)
  t764 = extract<47:40>(v6823)
  t765 = extract<39:32>(v6823)
  t766 = extract<31:24>(v6823)
  t767 = extract<23:16>(v6823)
  t768 = extract<15:8>(v6823)
  t769 = extract<63:56>(v6840)
  t770 = extract<55:48>(v6840)
  t771 = extract<47:40>(v6840)
  t772 = extract<39:32>(v6840)
  t773 = extract<31:24>(v6840)
  t774 = extract<23:16>(v6840)
  t775 = extract<15:8>(v6840)
  t776 = extract<63:56>(v6853)
  t777 = extract<55:48>(v6853)
  t778 = extract<47:40>(v6853)
  t779 = extract<39:32>(v6853)
  t780 = extract<31:24>(v6853)
  t781 = extract<23:16>(v6853)
  t782 = extract<15:8>(v6853)
  t783 = extract<63:56>(v6866)
  t784 = extract<55:48>(v6866)
  t785 = extract<47:40>(v6866)
  t786 = extract<39:32>(v6866)
  t787 = extract<31:24>(v6866)
  t788 = extract<23:16>(v6866)
  t789 = extract<15:8>(v6866)
  t790 = extract<63:56>(v7567)
  t791 = extract<55:48>(v7567)
  t792 = extract<47:40>(v7567)
  t793 = extract<39:32>(v7567)
  t794 = extract<31:24>(v7567)
  t795 = extract<23:16>(v7567)
  t796 = extract<15:8>(v7567)
  t797 = (v7858 - v7865)
  t798 = extract<63:56>(v7957)
  t799 = extract<55:48>(v7957)
  t800 = extract<47:40>(v7957)
  t801 = extract<39:32>(v7957)
  t802 = extract<31:24>(v7957)
  t803 = extract<23:16>(v7957)
  t804 = extract<15:8>(v7957)
  t805 = ((v8396 == 0) ? 0x1 : 0x0)
  t806 = extract<31:0>(v6836)
  t807 = (v9016 & 0x7ffffff)
  t808 = (v9027 & 0x1415e8f)
  t809 = (v9030 + v9030)
  t810 = extract<31:0>((0x5415e8f + v6836))
  t811 = (v9047 & 0x7ffffff)
  t812 = -(v9038)
  t813 = extract<31:0>((v9059 + v6836))
  t814 = (v9067 + 0x5415e8f)
  t815 = (v9070 & 0x7ffffff)
  t816 = extract<31:0>(v9089)
  t817 = (v9096 & 0x7ffffff)
  t818 = (extract<31:0>(v9109) & 0x5ab3a99)
  t819 = (v9079 - v9050)
  t820 = (v9050 - v9019)
  t821 = ((extract<31:0>(v9089) + 0x2d59d4c) + zext<?>(v9143))
  t822 = (v9149 - v9116)
  t823 = (v9160 - extract<31:0>(v9139))
  t824 = (v9169 & 0x7ffffff)
  t825 = (v9149 & 0x7ffffff)
  t826 = (extract<31:0>(v9221) & 0x366)
  t827 = (v9194 - v9202)
  t828 = (v9116 + extract<31:0>(v9139))
  t829 = -(v9253)
  t830 = (v9262 & 0x7ffffff)
  t831 = (extract<31:0>(v9285) & extract<31:0>(v9139))
  t832 = (v9287 | extract<31:0>(v9251))
  t833 = (v9295 | v9228)
  t834 = (v9202 - v9099)
  t835 = (extract<31:0>(v9336) - v9303)
  t836 = (v9344 + 0x3b3)
  t837 = extract<63:56>(v9400)
  t838 = extract<55:48>(v9400)
  t839 = extract<47:40>(v9400)
  t840 = extract<39:32>(v9400)
  t841 = extract<31:24>(v9400)
  t842 = extract<23:16>(v9400)
  t843 = extract<15:8>(v9400)
  t844 = extract<63:56>(v9591)
  t845 = extract<55:48>(v9591)
  t846 = extract<47:40>(v9591)
  t847 = extract<39:32>(v9591)
  t848 = extract<31:24>(v9591)
  t849 = extract<23:16>(v9591)
  t850 = extract<15:8>(v9591)
  t851 = ((((v8396 == 0) ? 0x1 : 0x0) | 0x1) & 0x41)
  t852 = zext<?>(v9653)
  t853 = extract<63:56>(v9668)
  t854 = extract<55:48>(v9668)
  t855 = extract<47:40>(v9668)
  t856 = extract<39:32>(v9668)
  t857 = extract<31:24>(v9668)
  t858 = extract<23:16>(v9668)
  t859 = extract<15:8>(v9668)
  t860 = extract<31:0>(v9786)
  t861 = extract<63:56>(v9805)
  t862 = extract<55:48>(v9805)
  t863 = extract<47:40>(v9805)
  t864 = extract<39:32>(v9805)
  t865 = extract<31:24>(v9786)
  t866 = extract<23:16>(v9786)
  t867 = extract<15:8>(v9786)
  t868 = extract<63:56>(v9908)
  t869 = extract<55:48>(v9908)
  t870 = extract<47:40>(v9908)
  t871 = extract<39:32>(v9908)
  t872 = extract<31:24>(v9908)
  t873 = extract<23:16>(v9908)
  t874 = extract<15:8>(v9908)
  t875 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v9917, v9918, v9919, v9920, v9921, v9922, v9923, v9924)
  t876 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t877 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t878 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v9814, v9815, v9816, v9817, v9818, v9819, v9820, v9821)
  t879 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t880 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v9677, v9678, v9679, v9680, v9681, v9682, v9683, v9684)
  t881 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v9600, v9601, v9602, v9603, v9604, v9605, v9606, v9607)
  t882 = concat(v9422, v9423, v9424, v9425, v9426, v9427, v9428, v9429, v9411, v9412, v9413, v9414, v9415, v9416, v9417, v9418)
  t883 = extract<63:56>(v10138)
  t884 = extract<55:48>(v10138)
  t885 = extract<47:40>(v10138)
  t886 = extract<39:32>(v10138)
  t887 = extract<31:24>(v10138)
  t888 = extract<23:16>(v10138)
  t889 = extract<15:8>(v10138)
  t890 = extract<63:56>(v11374)
  t891 = extract<55:48>(v11374)
  t892 = extract<47:40>(v11374)
  t893 = extract<39:32>(v11374)
  t894 = extract<31:24>(v11374)
  t895 = extract<23:16>(v11374)
  t896 = extract<15:8>(v11374)
  t897 = extract<63:56>(v11387)
  t898 = extract<55:48>(v11387)
  t899 = extract<47:40>(v11387)
  t900 = extract<39:32>(v11387)
  t901 = extract<31:24>(v11387)
  t902 = extract<23:16>(v11387)
  t903 = extract<15:8>(v11387)
  t904 = extract<63:56>(v11400)
  t905 = extract<55:48>(v11400)
  t906 = extract<47:40>(v11400)
  t907 = extract<39:32>(v11400)
  t908 = extract<31:24>(v11400)
  t909 = extract<23:16>(v11400)
  t910 = extract<15:8>(v11400)
  t911 = extract<63:56>(v11443)
  t912 = extract<55:48>(v11443)
  t913 = extract<47:40>(v11443)
  t914 = extract<39:32>(v11443)
  t915 = extract<31:24>(v11443)
  t916 = extract<23:16>(v11443)
  t917 = extract<15:8>(v11443)
  t918 = (v12435 - v12442)
  t919 = (((v12362 == 1) ? 0x1 : 0x0) & 0x1)
  t920 = zext<?>(v12503)
  t921 = (extract<31:0>(v12461) & v12504)
  t922 = extract<63:56>(v12508)
  t923 = extract<55:48>(v12508)
  t924 = extract<47:40>(v12508)
  t925 = extract<39:32>(v12508)
  t926 = extract<31:24>(v12507)
  t927 = extract<23:16>(v12507)
  t928 = extract<15:8>(v12507)
  t929 = extract<63:56>(v12537)
  t930 = extract<55:48>(v12537)
  t931 = extract<47:40>(v12537)
  t932 = extract<39:32>(v12537)
  t933 = extract<31:24>(v12537)
  t934 = extract<23:16>(v12537)
  t935 = extract<15:8>(v12537)
  t936 = extract<63:56>(v12596)
  t937 = extract<55:48>(v12596)
  t938 = extract<47:40>(v12596)
  t939 = extract<39:32>(v12596)
  t940 = extract<31:24>(v12596)
  t941 = extract<23:16>(v12596)
  t942 = extract<15:8>(v12596)
  t943 = ((v12976 == 0) ? 0x1 : 0x0)
  t944 = (0x1 & extract<31:0>(v12978))
  t945 = extract<63:56>(v13023)
  t946 = extract<55:48>(v13023)
  t947 = extract<47:40>(v13023)
  t948 = extract<39:32>(v13023)
  t949 = extract<31:24>(v13022)
  t950 = extract<23:16>(v13022)
  t951 = extract<15:8>(v13022)
  t952 = extract<63:56>(v13129)
  t953 = extract<55:48>(v13129)
  t954 = extract<47:40>(v13129)
  t955 = extract<39:32>(v13129)
  t956 = extract<31:24>(v13129)
  t957 = extract<23:16>(v13129)
  t958 = extract<15:8>(v13129)
  t959 = extract<63:56>(v13567)
  t960 = extract<55:48>(v13567)
  t961 = extract<47:40>(v13567)
  t962 = extract<39:32>(v13567)
  t963 = extract<31:24>(v13567)
  t964 = extract<23:16>(v13567)
  t965 = extract<15:8>(v13567)
  t966 = extract<63:56>(v13575)
  t967 = extract<55:48>(v13575)
  t968 = extract<47:40>(v13575)
  t969 = extract<39:32>(v13575)
  t970 = extract<31:24>(v13575)
  t971 = extract<23:16>(v13575)
  t972 = extract<15:8>(v13575)
  t973 = extract<63:56>(v13954)
  t974 = extract<55:48>(v13954)
  t975 = extract<47:40>(v13954)
  t976 = extract<39:32>(v13954)
  t977 = extract<31:24>(v13954)
  t978 = extract<23:16>(v13954)
  t979 = extract<15:8>(v13954)
  t980 = extract<63:56>(v14094)
  t981 = extract<55:48>(v14094)
  t982 = extract<47:40>(v14094)
  t983 = extract<39:32>(v14094)
  t984 = extract<31:24>(v14094)
  t985 = extract<23:16>(v14094)
  t986 = extract<15:8>(v14094)
  t987 = extract<63:56>(v14145)
  t988 = extract<55:48>(v14145)
  t989 = extract<47:40>(v14145)
  t990 = extract<39:32>(v14145)
  t991 = extract<31:24>(v14145)
  t992 = extract<23:16>(v14145)
  t993 = extract<15:8>(v14145)
  t994 = (((v12976 == 0) ? 0x1 : 0x0) & 0xe)
  t995 = zext<?>(v14207)
  t996 = extract<63:56>(v14222)
  t997 = extract<55:48>(v14222)
  t998 = extract<47:40>(v14222)
  t999 = extract<39:32>(v14222)
  t1000 = extract<31:24>(v14222)
  t1001 = extract<23:16>(v14222)
  t1002 = extract<15:8>(v14222)
  t1003 = extract<63:56>(v14288)
  t1004 = extract<55:48>(v14288)
  t1005 = extract<47:40>(v14288)
  t1006 = extract<39:32>(v14288)
  t1007 = extract<31:24>(v14288)
  t1008 = extract<23:16>(v14288)
  t1009 = extract<15:8>(v14288)
  t1010 = extract<63:56>(v14321)
  t1011 = extract<55:48>(v14321)
  t1012 = extract<47:40>(v14321)
  t1013 = extract<39:32>(v14321)
  t1014 = extract<31:24>(v14321)
  t1015 = extract<23:16>(v14321)
  t1016 = extract<15:8>(v14321)
  t1017 = extract<63:56>(v14358)
  t1018 = extract<55:48>(v14358)
  t1019 = extract<47:40>(v14358)
  t1020 = extract<39:32>(v14358)
  t1021 = extract<31:24>(v14358)
  t1022 = extract<23:16>(v14358)
  t1023 = extract<15:8>(v14358)
  t1024 = extract<63:56>(v14393)
  t1025 = extract<55:48>(v14393)
  t1026 = extract<47:40>(v14393)
  t1027 = extract<39:32>(v14393)
  t1028 = extract<31:24>(v14393)
  t1029 = extract<23:16>(v14393)
  t1030 = extract<15:8>(v14393)
  t1031 = extract<63:56>(v14426)
  t1032 = extract<55:48>(v14426)
  t1033 = extract<47:40>(v14426)
  t1034 = extract<39:32>(v14426)
  t1035 = extract<31:24>(v14426)
  t1036 = extract<23:16>(v14426)
  t1037 = extract<15:8>(v14426)
  t1038 = extract<63:56>(v14461)
  t1039 = extract<55:48>(v14461)
  t1040 = extract<47:40>(v14461)
  t1041 = extract<39:32>(v14461)
  t1042 = extract<31:24>(v14461)
  t1043 = extract<23:16>(v14461)
  t1044 = extract<15:8>(v14461)
  t1045 = extract<63:56>(v14496)
  t1046 = extract<55:48>(v14496)
  t1047 = extract<47:40>(v14496)
  t1048 = extract<39:32>(v14496)
  t1049 = extract<31:24>(v14496)
  t1050 = extract<23:16>(v14496)
  t1051 = extract<15:8>(v14496)
  t1052 = extract<63:56>(v14533)
  t1053 = extract<55:48>(v14533)
  t1054 = extract<47:40>(v14533)
  t1055 = extract<39:32>(v14533)
  t1056 = extract<31:24>(v14533)
  t1057 = extract<23:16>(v14533)
  t1058 = extract<15:8>(v14533)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411067c5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fdd6df: mov rbp, rsp
    rbp = v2783;

    // 0x140fdd6e9: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140fdd6f1: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x140fdd707: mov r10, rax
    r10 = v2811;

    // 0x140fdd733: mov rcx, rsi
    rcx = v2805;

    // 0x140fdd736: mov rbx, rsi
    rbx = v2805;

    // 0x140fdd74e: mov rdi, rcx
    rdi = v2868;

    // 0x140fdd761: imul rsi, rax
    rsi = v2888;

    // 0x140fdd779: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140fdd7c7: add rdx, r8
    rdx = v3020;

    // 0x140fdd7e4: mov rbx, r11
    rbx = v2807;

    // 0x140fdd807: mov r14, qword ptr [r12]
    r14 = v2710;

    // 0x140fdd813: add rdi, r8
    rdi = v3084;

    // 0x140fdd816: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140fdd81f: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140fdd82b: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140fdd837: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x140fdd83f: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140fdd847: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140fdd856: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140fdd865: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140fdd874: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x140fdd89e: mov rsi, rcx
    rsi = v2868;

    // 0x140fdd8b1: imul rdi, rax
    rdi = v3246;

    // 0x140fdd8c5: mov rdx, qword ptr [rsi + rdx]
    rdx = v3109;

    // 0x140fdd8dd: mov rsi, rcx
    rsi = v2868;

    // 0x140fdd8f0: imul rdi, rax
    rdi = v3310;

    // 0x140fdd904: mov rdx, qword ptr [rsi + rdx]
    rdx = v3109;

    // 0x140fdd91c: mov rsi, rcx
    rsi = v2868;

    // 0x140fdd92f: imul rdi, rax
    rdi = v3374;

    // 0x140fdd94a: mov rdi, qword ptr [rsi + rdx]
    rdi = v3109;

    // 0x140fdd96b: imul rdx, rax
    rdx = v3436;

    // 0x140fdd983: mov r10, rdi
    r10 = v3415;

    // 0x140fdd98d: mov rcx, rdi
    rcx = v3486;

    // 0x140fdd994: mov rdx, rdi
    rdx = v3486;

    // 0x140fdd9ab: mov r9, r10
    r9 = v3477;

    // 0x140fdd9b5: mov rcx, r9
    rcx = v3533;

    // 0x140fdd9bc: mov rdi, r9
    rdi = v3533;

    // 0x140fdd9de: mov r9, r10
    r9 = v3477;

    // 0x140fdd9e1: mov r15, r10
    r15 = v3477;

    // 0x140fdd9eb: mov rcx, r9
    rcx = v3597;

    // 0x140fdd9f2: mov r10, r9
    r10 = v3597;

    // 0x140fdda2a: mov r9, r15
    r9 = v3588;

    // 0x140fdda3b: mov rcx, r9
    rcx = v3685;

    // 0x140fdda42: mov r10, r9
    r10 = v3685;

    // 0x140fdda76: mov r9, r15
    r9 = v3588;

    // 0x140fdda80: mov rcx, r9
    rcx = v3768;

    // 0x140fdda87: mov r10, r9
    r10 = v3768;

    // 0x140fddac0: mov r8, r11
    r8 = v3158;

    // 0x140fddac3: xor r8, rsi
    r8 = v3845;

    // 0x140fddaca: mov rcx, r8
    rcx = v3856;

    // 0x140fddad1: mov rdi, r8
    rdi = v3856;

    // 0x140fddae5: mov r15, r11
    r15 = v3158;

    // 0x140fddae8: xor r11, r10
    r11 = v3885;

    // 0x140fddaef: mov rcx, r11
    rcx = v3896;

    // 0x140fddaf6: mov rdx, r11
    rdx = v3896;

    // 0x140fddb28: mov r8, r15
    r8 = v3887;

    // 0x140fddb2b: xor r8, rdi
    r8 = v3963;

    // 0x140fddb32: mov rcx, r8
    rcx = v3974;

    // 0x140fddb39: mov r10, r8
    r10 = v3974;

    // 0x140fddb6d: sub r10, r9
    r10 = v4039;

    // 0x140fddb81: imul r10, rdi
    r10 = v4062;

    // 0x140fddb85: mov r11, r10
    r11 = v4083;

    // 0x140fddba7: mov rdi, r15
    rdi = v3887;

    // 0x140fddbaa: xor rdi, rax
    rdi = v4116;

    // 0x140fddbb1: mov rcx, rdi
    rcx = v4138;

    // 0x140fddbb8: mov r8, rdi
    r8 = v4138;

    // 0x140fddbde: mov r8, rcx
    r8 = v4202;

    // 0x140fddbeb: mov rdi, r15
    rdi = v3887;

    // 0x140fddbee: xor rdi, rax
    rdi = v4206;

    // 0x140fddbf5: mov rcx, rdi
    rcx = v4217;

    // 0x140fddbfc: mov r10, rdi
    r10 = v4217;

    // 0x140fddc1f: lea rax, [r9 + r14]
    rax = v3092;

    // 0x140fddc27: add r9, r11
    r9 = v4087;

    // 0x140fddc2a: mov rax, r10
    rax = v4277;

    // 0x140fddc41: mov r14, rcx
    r14 = v4336;

    // 0x140fddc6b: mov r11, rcx
    r11 = v4384;

    // 0x140fddc78: mov r10, qword ptr [rbp - 0x28]
    r10 = v3117;

    // 0x140fddc7c: mov rsi, r10
    rsi = v4390;

    // 0x140fddc7f: xor rsi, rdx
    rsi = t1;

    // 0x140fddc82: imul rsi, rdx
    rsi = t2;

    // 0x140fddc86: mov rcx, rsi
    rcx = v4401;

    // 0x140fddc89: shr rcx, 0x3c
    rcx = t3;

    // 0x140fddc8d: mov rax, rsi
    rax = v4401;

    // 0x140fddc90: shr rax, 0x20
    rax = t4;

    // 0x140fddc94: shr rax, cl
    rax = t5;

    // 0x140fddc97: xor rax, rsi
    rax = t6;

    // 0x140fddca4: mov r8, r10
    r8 = v4390;

    // 0x140fddca7: xor r8, rdi
    r8 = t7;

    // 0x140fddcaa: imul r8, rdi
    r8 = t8;

    // 0x140fddcae: mov rcx, r8
    rcx = v4448;

    // 0x140fddcb1: shr rcx, 0x3c
    rcx = t9;

    // 0x140fddcb5: mov rsi, r8
    rsi = v4448;

    // 0x140fddcb8: shr rsi, 0x20
    rsi = t10;

    // 0x140fddcbc: shr rsi, cl
    rsi = t11;

    // 0x140fddcbf: imul rax, rdx
    rax = t12;

    // 0x140fddcc3: xor rsi, r8
    rsi = t13;

    // 0x140fddcc6: imul rsi, rdi
    rsi = t14;

    // 0x140fddcca: xor rsi, rax
    rsi = t15;

    // 0x140fddcd7: mov rdi, r10
    rdi = v4390;

    // 0x140fddcda: xor rdi, rdx
    rdi = t16;

    // 0x140fddcdd: imul rdi, rdx
    rdi = t17;

    // 0x140fddce1: mov rcx, rdi
    rcx = v4510;

    // 0x140fddce4: shr rcx, 0x3c
    rcx = t18;

    // 0x140fddce8: mov r8, rdi
    r8 = v4510;

    // 0x140fddceb: shr r8, 0x20
    r8 = t19;

    // 0x140fddcef: shr r8, cl
    r8 = t20;

    // 0x140fddcfc: xor rcx, rsi
    rcx = t21;

    // 0x140fddcff: xor r8, rdi
    r8 = t22;

    // 0x140fddd02: imul r8, rdx
    r8 = t23;

    // 0x140fddd06: xor r8, rax
    r8 = t24;

    // 0x140fddd13: xor rdx, r8
    rdx = t25;

    // 0x140fddd16: or rdx, rcx
    rdx = t26;

    // 0x140fddd23: mov rdi, r10
    rdi = v4390;

    // 0x140fddd26: xor rdi, rsi
    rdi = t27;

    // 0x140fddd29: imul rdi, rsi
    rdi = t28;

    // 0x140fddd2d: mov rcx, rdi
    rcx = v4593;

    // 0x140fddd30: shr rcx, 0x3c
    rcx = t29;

    // 0x140fddd34: mov r8, rdi
    r8 = v4593;

    // 0x140fddd37: shr r8, 0x20
    r8 = t30;

    // 0x140fddd3b: shr r8, cl
    r8 = t31;

    // 0x140fddd3e: xor r8, rdi
    r8 = t32;

    // 0x140fddd41: imul r8, rsi
    r8 = t33;

    // 0x140fddd45: xor r8, rax
    r8 = t34;

    // 0x140fddd52: xor rcx, r8
    rcx = t35;

    // 0x140fddd5e: add r9, r14
    r9 = v4308;

    // 0x140fddd7c: or rcx, rdx
    rcx = t36;

    // 0x140fddd7f: sete dil
    rdi = t37;

    // 0x140fddd91: xor r10, rdx
    r10 = t38;

    // 0x140fddd94: imul r10, rdx
    r10 = t39;

    // 0x140fddd98: mov rcx, r10
    rcx = v4733;

    // 0x140fddd9b: shr rcx, 0x3c
    rcx = t40;

    // 0x140fddd9f: mov rsi, r10
    rsi = v4733;

    // 0x140fddda2: shr rsi, 0x20
    rsi = t41;

    // 0x140fddda6: shr rsi, cl
    rsi = t42;

    // 0x140fdddb0: xor rsi, r10
    rsi = t43;

    // 0x140fdddb3: imul rsi, rdx
    rsi = t44;

    // 0x140fdddb7: xor rsi, rax
    rsi = t45;

    // 0x140fdddba: sub rsi, r9
    rsi = t46;

    // 0x140fdddbd: sub rsi, r8
    rsi = v4798;

    // 0x140fdddca: mov r10, r13
    r10 = v3156;

    // 0x140fdddcd: xor r10, rax
    r10 = t47;

    // 0x140fdddd0: imul r10, rax
    r10 = t48;

    // 0x140fdddd4: mov rcx, r10
    rcx = v4825;

    // 0x140fdddd7: shr rcx, 0x3c
    rcx = t49;

    // 0x140fddddb: mov rdx, r10
    rdx = v4825;

    // 0x140fdddde: shr rdx, 0x20
    rdx = t50;

    // 0x140fddde2: shr rdx, cl
    rdx = t51;

    // 0x140fdddef: add rdi, rsi
    rdi = t52;

    // 0x140fdddfe: add rcx, r9
    rcx = v4669;

    // 0x140fdde0e: xor rdx, r10
    rdx = t53;

    // 0x140fdde11: imul rdx, rax
    rdx = t54;

    // 0x140fdde1f: mov r10, r13
    r10 = v3156;

    // 0x140fdde22: xor r10, rax
    r10 = t55;

    // 0x140fdde25: imul r10, rax
    r10 = t56;

    // 0x140fdde29: mov rcx, r10
    rcx = v4921;

    // 0x140fdde2c: shr rcx, 0x3c
    rcx = t57;

    // 0x140fdde30: mov r11, r10
    r11 = v4921;

    // 0x140fdde33: shr r11, 0x20
    r11 = t58;

    // 0x140fdde37: shr r11, cl
    r11 = t59;

    // 0x140fdde3a: xor r11, r10
    r11 = t60;

    // 0x140fdde3d: imul r11, rax
    r11 = t61;

    // 0x140fdde41: xor r11, rdx
    r11 = t62;

    // 0x140fdde4e: mov r15, r13
    r15 = v3156;

    // 0x140fdde51: xor r15, rax
    r15 = t63;

    // 0x140fdde54: imul r15, rax
    r15 = t64;

    // 0x140fdde58: mov rcx, r15
    rcx = v4979;

    // 0x140fdde5b: shr rcx, 0x3c
    rcx = t65;

    // 0x140fdde5f: mov r10, r15
    r10 = v4979;

    // 0x140fdde62: shr r10, 0x20
    r10 = t66;

    // 0x140fdde66: shr r10, cl
    r10 = t67;

    // 0x140fdde73: xor rcx, r11
    rcx = t68;

    // 0x140fdde76: xor r10, r15
    r10 = t69;

    // 0x140fdde79: imul r10, rax
    r10 = t70;

    // 0x140fdde7d: xor r10, rdx
    r10 = t71;

    // 0x140fdde8a: xor rax, r10
    rax = t72;

    // 0x140fdde8d: or rax, rcx
    rax = t73;

    // 0x140fdde9a: mov r11, r13
    r11 = v3156;

    // 0x140fdde9d: xor r11, r10
    r11 = t74;

    // 0x140fddea0: imul r11, r10
    r11 = t75;

    // 0x140fddea4: mov rcx, r11
    rcx = v5062;

    // 0x140fddea7: shr rcx, 0x3c
    rcx = t76;

    // 0x140fddeab: mov r15, r11
    r15 = v5062;

    // 0x140fddeae: shr r15, 0x20
    r15 = t77;

    // 0x140fddeb2: shr r15, cl
    r15 = t78;

    // 0x140fddeb5: xor r15, r11
    r15 = t79;

    // 0x140fddeb8: imul r15, r10
    r15 = t80;

    // 0x140fddebc: xor r15, rdx
    r15 = t81;

    // 0x140fddec9: xor rcx, r15
    rcx = t82;

    // 0x140fddecc: mov r11, qword ptr [rbp - 0x78]
    r11 = v2917;

    // 0x140fddee1: or rcx, rax
    rcx = t83;

    // 0x140fddee4: sete r12b
    r12 = t84;

    // 0x140fddef5: mov r14, r13
    r14 = v3156;

    // 0x140fddef8: xor r14, rax
    r14 = t85;

    // 0x140fddefb: imul r14, rax
    r14 = t86;

    // 0x140fddeff: mov rcx, r14
    rcx = v5169;

    // 0x140fddf02: shr rcx, 0x3c
    rcx = t87;

    // 0x140fddf06: mov r15, r14
    r15 = v5169;

    // 0x140fddf09: shr r15, 0x20
    r15 = t88;

    // 0x140fddf0d: shr r15, cl
    r15 = t89;

    // 0x140fddf10: xor r15, r14
    r15 = t90;

    // 0x140fddf13: imul r15, rax
    r15 = t91;

    // 0x140fddf17: xor r15, rdx
    r15 = t92;

    // 0x140fddf1a: sub r15, r9
    r15 = t93;

    // 0x140fddf1d: sub r15, r8
    r15 = v5216;

    // 0x140fddf20: sub r15, rdi
    r15 = v5224;

    // 0x140fddf23: sub r15, rsi
    r15 = v5232;

    // 0x140fddf30: add rcx, r15
    rcx = t94;

    // 0x140fddf33: mov rax, qword ptr [rbp - 0x18]
    rax = v4083;

    // 0x140fddf3b: add rax, qword ptr [rbp - 0x40]
    rax = v5260;

    // 0x140fddf3f: add rax, qword ptr [rbp - 0x38]
    rax = v5268;

    // 0x140fddf43: add rax, rsi
    rax = v5276;

    // 0x140fddf57: add rax, rcx
    rax = v5298;

    // 0x140fddf5a: mov rbx, rax
    rbx = v5306;

    // 0x140fddf61: or r12, r10
    r12 = v5129;

    // 0x140fddf69: mov esi, r13d
    rsi = t95;

    // 0x140fddf6c: and esi, edi
    rsi = t96;

    // 0x140fddf6e: mov ecx, r13d
    rcx = t97;

    // 0x140fddf71: and ecx, 0x1415e8f
    rcx = t98;

    // 0x140fddf77: add ecx, ecx
    rcx = t99;

    // 0x140fddf79: lea r14d, [r13 + 0x5415e8f]
    r14 = t100;

    // 0x140fddf80: and r14d, edi
    r14 = t101;

    // 0x140fddf83: neg ecx
    rcx = t102;

    // 0x140fddf85: lea r10d, [rcx + r13]
    r10 = t103;

    // 0x140fddf89: add r10d, 0x5415e8f
    r10 = t104;

    // 0x140fddf90: and r10d, edi
    r10 = t105;

    // 0x140fddf93: mov rcx, r13
    rcx = v3156;

    // 0x140fddf96: shr rcx, 0x1b
    rcx = t106;

    // 0x140fddf9a: mov edx, ecx
    rdx = t107;

    // 0x140fddf9c: and edx, edi
    rdx = t108;

    // 0x140fddf9e: mov r8, r13
    r8 = v3156;

    // 0x140fddfa1: shr r8, 0x1a
    r8 = t109;

    // 0x140fddfa5: and r8d, 0x5ab3a99
    r8 = t110;

    // 0x140fddfb2: seta r9b
    r9 = t111;

    // 0x140fddfb9: adc ecx, 0x2d59d4c
    rcx = t112;

    // 0x140fddfbf: mov esi, ecx
    rsi = t112;

    // 0x140fddfc1: sub esi, r8d
    rsi = t113;

    // 0x140fddfc4: sub esi, r9d
    rsi = t114;

    // 0x140fddfc7: mov r14d, esi
    r14 = t114;

    // 0x140fddfca: shl rsi, 0x1b
    rsi = t115;

    // 0x140fddfce: or rsi, r10
    rsi = t116;

    // 0x140fddfd1: and r14d, edi
    r14 = t117;

    // 0x140fddfd4: and ecx, edi
    rcx = t118;

    // 0x140fddfd6: mov rdi, r13
    rdi = v3156;

    // 0x140fddfd9: shr rdi, 0x36
    rdi = t119;

    // 0x140fddfdd: mov r10, r13
    r10 = v3156;

    // 0x140fddfe0: shr r10, 0x35
    r10 = t120;

    // 0x140fddfe4: and r10d, 0x366
    r10 = t121;

    // 0x140fddff1: seta r15b
    r15 = t122;

    // 0x140fddff5: add r8d, r9d
    r8 = t123;

    // 0x140fddff8: neg r8d
    r8 = t124;

    // 0x140fde005: sete r14b
    r14 = t125;

    // 0x140fde009: and r14d, r9d
    r14 = t126;

    // 0x140fde00c: or r14d, r15d
    r14 = t127;

    // 0x140fde00f: or r14d, r10d
    r14 = t128;

    // 0x140fde01e: mov rax, qword ptr [rbp - 0x10]
    rax = v3456;

    // 0x140fde022: mov rax, qword ptr [rcx + rax]
    rax = v3109;

    // 0x140fde02a: adc di, 0
    rdi = t129;

    // 0x140fde02e: sub edi, r14d
    rdi = t130;

    // 0x140fde03b: and rdx, rsi
    rdx = t131;

    // 0x140fde03e: add edi, 0x3b3
    rdi = t132;

    // 0x140fde044: shl rdi, 0x36
    rdi = t133;

    // 0x140fde048: mov rax, qword ptr [rbp - 0x28]
    rax = v3117;

    // 0x140fde04c: sub rdx, rax
    rdx = t134;

    // 0x140fde04f: add rdx, rdi
    rdx = t135;

    // 0x140fde056: add rdx, rax
    rdx = v5698;

    // 0x140fde059: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x140fde064: mov rbx, rcx
    rbx = v5728;

    // 0x140fde071: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3054;

    // 0x140fde078: mov rax, qword ptr [rbp - 0x60]
    rax = v3092;

    // 0x140fde090: mov r9, qword ptr [rbp - 0x80]
    r9 = v4070;

    // 0x140fde094: imul rdi, r9
    rdi = v5777;

    // 0x140fde0a8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4248;

    // 0x140fde0b0: or rdx, r9
    rdx = v5793;

    // 0x140fde0bd: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3130;

    // 0x140fde0c4: imul r9, r15
    r9 = t136;

    // 0x140fde0c8: mov r10, rdx
    r10 = v5823;

    // 0x140fde0cb: imul r10, r15
    r10 = v5832;

    // 0x140fde0d9: imul r14, r10
    r14 = t137;

    // 0x140fde0dd: add r14, r9
    r14 = t138;

    // 0x140fde0e0: mov rax, qword ptr [rbp - 0x20]
    rax = v4687;

    // 0x140fde0e4: or rax, qword ptr [rbp - 0x50]
    rax = v4762;

    // 0x140fde0f6: imul r9, r15
    r9 = t139;

    // 0x140fde104: imul r15, r10
    r15 = t140;

    // 0x140fde108: add r15, r9
    r15 = t141;

    // 0x140fde10b: mov r9, r12
    r9 = v5327;

    // 0x140fde10e: or r9, rax
    r9 = v5860;

    // 0x140fde115: add r15, r14
    r15 = v5850;

    // 0x140fde128: mov cl, byte ptr [rbp - 1]
    rcx = t142;

    // 0x140fde12b: or cl, al
    rcx = t143;

    // 0x140fde12d: and cl, r10b
    rcx = t144;

    // 0x140fde130: mov rax, qword ptr [rbp - 0xb8]
    rax = v3143;

    // 0x140fde137: mov r10, rax
    r10 = v5959;

    // 0x140fde13a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3199;

    // 0x140fde141: sub r10, r15
    r10 = t145;

    // 0x140fde144: movzx r14d, cl
    r14 = t146;

    // 0x140fde148: or r14, r12
    r14 = v5975;

    // 0x140fde14b: imul r14, r10
    r14 = t147;

    // 0x140fde14f: add r14, r15
    r14 = t148;

    // 0x140fde156: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2805;

    // 0x140fde15d: imul r14, rdx
    r14 = v6007;

    // 0x140fde16f: mov r15, r14
    r15 = v6009;

    // 0x140fde179: mov r14, qword ptr [rbp - 0x90]
    r14 = v3588;

    // 0x140fde180: sub r13, r14
    r13 = t149;

    // 0x140fde187: or r9, rdx
    r9 = v5823;

    // 0x140fde18a: imul r13, r9
    r13 = v6031;

    // 0x140fde18e: add r13, r14
    r13 = t150;

    // 0x140fde1ad: add r10, r14
    r10 = v6079;

    // 0x140fde1b7: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3173;

    // 0x140fde1be: mov r10d, r14d
    r10 = t151;

    // 0x140fde1c1: mov r15, qword ptr [rbp - 0x88]
    r15 = v3887;

    // 0x140fde1c8: sub r15, r10
    r15 = t152;

    // 0x140fde1cb: imul r15, r9
    r15 = v6113;

    // 0x140fde1cf: add r15, r10
    r15 = t153;

    // 0x140fde1d9: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3160;

    // 0x140fde1e0: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3276;

    // 0x140fde1e7: sub r10, r15
    r10 = t154;

    // 0x140fde1ea: imul r10, r9
    r10 = v6148;

    // 0x140fde1ee: add r10, r15
    r10 = t155;

    // 0x140fde1f8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3340;

    // 0x140fde1ff: sub r14, r10
    r14 = t156;

    // 0x140fde202: imul r14, r9
    r14 = v6181;

    // 0x140fde206: add r14, r10
    r14 = t157;

    // 0x140fde210: mov r9, rax
    r9 = v5959;

    // 0x140fde213: mov rax, qword ptr [rbp - 0xd8]
    rax = v3186;

    // 0x140fde21a: sub r9, rax
    r9 = t158;

    // 0x140fde221: add r9, rax
    r9 = v6214;

    // 0x140fde235: mov rax, qword ptr [rbp - 0x10]
    rax = v5643;

    // 0x140fde23c: imul r9, rdx
    r9 = v6251;

    // 0x140fde25a: add rcx, r8
    rcx = v6292;

    // 0x140fde26e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2919;

    // 0x140fde28b: imul r11, rdx
    r11 = v6352;

    // 0x140fde299: imul rdx, rcx
    rdx = v6364;

    // 0x140fde2af: sub rdx, rcx
    rdx = v6366;

    // 0x140fde2c6: add r11, rcx
    r11 = v6406;

    // 0x140fde2c9: add r11, rsi
    r11 = v6414;

    // 0x140fde2dd: mov r12, rbx
    r12 = v5752;

    // 0x140fde2e7: pop rbp
    rbp = v2057;

    // 0x140fdd6df: mov rbp, rsp
    rbp = v6463;

    // 0x140fdd6e9: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v6087;

    // 0x140fdd6f1: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v6300;

    // 0x140fdd707: mov r10, rax
    r10 = v6491;

    // 0x140fdd733: mov rcx, rsi
    rcx = v6485;

    // 0x140fdd736: mov rbx, rsi
    rbx = v6485;

    // 0x140fdd74e: mov rdi, rcx
    rdi = v6548;

    // 0x140fdd779: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140fdd7a9: sub rdi, rsi
    rdi = v6651;

    // 0x140fdd7c4: add rdx, rsi
    rdx = v6692;

    // 0x140fdd7c7: add rdx, r8
    rdx = v6700;

    // 0x140fdd7e4: mov rbx, r11
    rbx = v6487;

    // 0x140fdd807: mov r14, qword ptr [r12]
    r14 = v5314;

    // 0x140fdd813: add rdi, r8
    rdi = v6785;

    // 0x140fdd816: mov rsi, qword ptr [r12 + 8]
    rsi = v5720;

    // 0x140fdd81f: mov rsi, qword ptr [r12 + 0x30]
    rsi = v5911;

    // 0x140fdd82b: mov rsi, qword ptr [r12 + 0x50]
    rsi = v5988;

    // 0x140fdd837: mov r13, qword ptr [r12 + 0x88]
    r13 = v6054;

    // 0x140fdd83f: mov r11, qword ptr [r12 + 0xf0]
    r11 = v6125;

    // 0x140fdd847: mov rsi, qword ptr [r12 + 0x150]
    rsi = v6160;

    // 0x140fdd856: mov rsi, qword ptr [r12 + 0x158]
    rsi = v6193;

    // 0x140fdd865: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6228;

    // 0x140fdd874: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6263;

    // 0x140fdd89e: mov rsi, rcx
    rsi = v6548;

    // 0x140fdd8b8: add rdx, rdi
    rdx = v6938;

    // 0x140fdd8dd: mov rsi, rcx
    rsi = v6548;

    // 0x140fdd8f7: add rdx, rdi
    rdx = v7002;

    // 0x140fdd91c: mov rsi, rcx
    rsi = v6548;

    // 0x140fdd93d: add rdx, rdi
    rdx = v7066;

    // 0x140fdd972: add rsi, rdx
    rsi = v7128;

    // 0x140fdd983: mov r10, rdi
    r10 = v7095;

    // 0x140fdd986: xor rdi, rsi
    rdi = v7155;

    // 0x140fdd98d: mov rcx, rdi
    rcx = v7166;

    // 0x140fdd994: mov rdx, rdi
    rdx = v7166;

    // 0x140fdd9ab: mov r9, r10
    r9 = v7157;

    // 0x140fdd9ae: xor r9, r8
    r9 = v7202;

    // 0x140fdd9b5: mov rcx, r9
    rcx = v7213;

    // 0x140fdd9bc: mov rdi, r9
    rdi = v7213;

    // 0x140fdd9de: mov r9, r10
    r9 = v7157;

    // 0x140fdd9e1: mov r15, r10
    r15 = v7157;

    // 0x140fdd9e4: xor r9, r8
    r9 = v7264;

    // 0x140fdd9eb: mov rcx, r9
    rcx = v7277;

    // 0x140fdd9f2: mov r10, r9
    r10 = v7277;

    // 0x140fdda2a: mov r9, r15
    r9 = v7268;

    // 0x140fdda34: xor r9, rdi
    r9 = v7343;

    // 0x140fdda3b: mov rcx, r9
    rcx = v7365;

    // 0x140fdda42: mov r10, r9
    r10 = v7365;

    // 0x140fdda76: mov r9, r15
    r9 = v7268;

    // 0x140fdda79: xor r9, r8
    r9 = v7437;

    // 0x140fdda80: mov rcx, r9
    rcx = v7448;

    // 0x140fdda87: mov r10, r9
    r10 = v7448;

    // 0x140fddac0: mov r8, r11
    r8 = v6838;

    // 0x140fddac3: xor r8, rsi
    r8 = t159;

    // 0x140fddac6: imul r8, rsi
    r8 = t160;

    // 0x140fddaca: mov rcx, r8
    rcx = v7536;

    // 0x140fddacd: shr rcx, 0x3c
    rcx = t161;

    // 0x140fddad1: mov rdi, r8
    rdi = v7536;

    // 0x140fddad4: shr rdi, 0x20
    rdi = t162;

    // 0x140fddad8: shr rdi, cl
    rdi = t163;

    // 0x140fddae5: mov r15, r11
    r15 = v6838;

    // 0x140fddae8: xor r11, r10
    r11 = t164;

    // 0x140fddaeb: imul r11, r10
    r11 = t165;

    // 0x140fddaef: mov rcx, r11
    rcx = v7576;

    // 0x140fddaf2: shr rcx, 0x3c
    rcx = t166;

    // 0x140fddaf6: mov rdx, r11
    rdx = v7576;

    // 0x140fddaf9: shr rdx, 0x20
    rdx = t167;

    // 0x140fddafd: shr rdx, cl
    rdx = t168;

    // 0x140fddb00: xor rdi, r8
    rdi = t169;

    // 0x140fddb03: imul rdi, rsi
    rdi = t170;

    // 0x140fddb07: xor rdx, r11
    rdx = t171;

    // 0x140fddb0a: imul rdx, r10
    rdx = t172;

    // 0x140fddb0e: xor rdi, rdx
    rdi = t173;

    // 0x140fddb1b: xor rsi, rdi
    rsi = t174;

    // 0x140fddb28: mov r8, r15
    r8 = v7567;

    // 0x140fddb2b: xor r8, rdi
    r8 = t175;

    // 0x140fddb2e: imul r8, rdi
    r8 = t176;

    // 0x140fddb32: mov rcx, r8
    rcx = v7654;

    // 0x140fddb35: shr rcx, 0x3c
    rcx = t177;

    // 0x140fddb39: mov r10, r8
    r10 = v7654;

    // 0x140fddb3c: shr r10, 0x20
    r10 = t178;

    // 0x140fddb40: shr r10, cl
    r10 = t179;

    // 0x140fddb43: xor r10, r8
    r10 = t180;

    // 0x140fddb46: imul r10, rdi
    r10 = t181;

    // 0x140fddb4a: xor r10, rdx
    r10 = t182;

    // 0x140fddb57: xor rcx, r10
    rcx = t183;

    // 0x140fddb6d: sub r10, r9
    r10 = v7719;

    // 0x140fddb85: mov r11, r10
    r11 = v7763;

    // 0x140fddb8c: or rcx, rsi
    rcx = t184;

    // 0x140fddb8f: sete sil
    rsi = t185;

    // 0x140fddb93: and sil, al
    rsi = t186;

    // 0x140fddba7: mov rdi, r15
    rdi = v7567;

    // 0x140fddbaa: xor rdi, rax
    rdi = t187;

    // 0x140fddbad: imul rdi, rax
    rdi = t188;

    // 0x140fddbb1: mov rcx, rdi
    rcx = v7818;

    // 0x140fddbb4: shr rcx, 0x3c
    rcx = t189;

    // 0x140fddbb8: mov r8, rdi
    r8 = v7818;

    // 0x140fddbbb: shr r8, 0x20
    r8 = t190;

    // 0x140fddbbf: shr r8, cl
    r8 = t191;

    // 0x140fddbc2: xor r8, rdi
    r8 = t192;

    // 0x140fddbc5: imul r8, rax
    r8 = t193;

    // 0x140fddbc9: xor r8, rdx
    r8 = t194;

    // 0x140fddbdb: sete cl
    rcx = t195;

    // 0x140fddbde: mov r8, rcx
    r8 = v7882;

    // 0x140fddbeb: mov rdi, r15
    rdi = v7567;

    // 0x140fddbee: xor rdi, rax
    rdi = t196;

    // 0x140fddbf1: imul rdi, rax
    rdi = t197;

    // 0x140fddbf5: mov rcx, rdi
    rcx = v7897;

    // 0x140fddbf8: shr rcx, 0x3c
    rcx = t198;

    // 0x140fddbfc: mov r10, rdi
    r10 = v7897;

    // 0x140fddbff: shr r10, 0x20
    r10 = t199;

    // 0x140fddc03: shr r10, cl
    r10 = t200;

    // 0x140fddc11: xor r10, rdi
    r10 = t201;

    // 0x140fddc14: imul r10, rax
    r10 = t202;

    // 0x140fddc18: xor r10, rdx
    r10 = t203;

    // 0x140fddc1f: lea rax, [r9 + r14]
    rax = v6772;

    // 0x140fddc27: add r9, r11
    r9 = v7767;

    // 0x140fddc2a: mov rax, r10
    rax = v7957;

    // 0x140fddc2d: sub rax, r9
    rax = v7996;

    // 0x140fddc3a: add rcx, rax
    rcx = t204;

    // 0x140fddc41: mov r14, rcx
    r14 = v8016;

    // 0x140fddc6b: mov r11, rcx
    r11 = v8064;

    // 0x140fddc78: mov r10, qword ptr [rbp - 0x28]
    r10 = v6797;

    // 0x140fddc7c: mov rsi, r10
    rsi = v8070;

    // 0x140fddc7f: xor rsi, rdx
    rsi = t205;

    // 0x140fddc82: imul rsi, rdx
    rsi = t206;

    // 0x140fddc86: mov rcx, rsi
    rcx = v8081;

    // 0x140fddc89: shr rcx, 0x3c
    rcx = t207;

    // 0x140fddc8d: mov rax, rsi
    rax = v8081;

    // 0x140fddc90: shr rax, 0x20
    rax = t208;

    // 0x140fddc94: shr rax, cl
    rax = t209;

    // 0x140fddc97: xor rax, rsi
    rax = t210;

    // 0x140fddca4: mov r8, r10
    r8 = v8070;

    // 0x140fddca7: xor r8, rdi
    r8 = t211;

    // 0x140fddcaa: imul r8, rdi
    r8 = t212;

    // 0x140fddcae: mov rcx, r8
    rcx = v8128;

    // 0x140fddcb1: shr rcx, 0x3c
    rcx = t213;

    // 0x140fddcb5: mov rsi, r8
    rsi = v8128;

    // 0x140fddcb8: shr rsi, 0x20
    rsi = t214;

    // 0x140fddcbc: shr rsi, cl
    rsi = t215;

    // 0x140fddcbf: imul rax, rdx
    rax = t216;

    // 0x140fddcc3: xor rsi, r8
    rsi = t217;

    // 0x140fddcc6: imul rsi, rdi
    rsi = t218;

    // 0x140fddcca: xor rsi, rax
    rsi = t219;

    // 0x140fddcd7: mov rdi, r10
    rdi = v8070;

    // 0x140fddcda: xor rdi, rdx
    rdi = t220;

    // 0x140fddcdd: imul rdi, rdx
    rdi = t221;

    // 0x140fddce1: mov rcx, rdi
    rcx = v8190;

    // 0x140fddce4: shr rcx, 0x3c
    rcx = t222;

    // 0x140fddce8: mov r8, rdi
    r8 = v8190;

    // 0x140fddceb: shr r8, 0x20
    r8 = t223;

    // 0x140fddcef: shr r8, cl
    r8 = t224;

    // 0x140fddcfc: xor rcx, rsi
    rcx = t225;

    // 0x140fddcff: xor r8, rdi
    r8 = t226;

    // 0x140fddd02: imul r8, rdx
    r8 = t227;

    // 0x140fddd06: xor r8, rax
    r8 = t228;

    // 0x140fddd13: xor rdx, r8
    rdx = t229;

    // 0x140fddd16: or rdx, rcx
    rdx = t230;

    // 0x140fddd23: mov rdi, r10
    rdi = v8070;

    // 0x140fddd26: xor rdi, rsi
    rdi = t231;

    // 0x140fddd29: imul rdi, rsi
    rdi = t232;

    // 0x140fddd2d: mov rcx, rdi
    rcx = v8273;

    // 0x140fddd30: shr rcx, 0x3c
    rcx = t233;

    // 0x140fddd34: mov r8, rdi
    r8 = v8273;

    // 0x140fddd37: shr r8, 0x20
    r8 = t234;

    // 0x140fddd3b: shr r8, cl
    r8 = t235;

    // 0x140fddd3e: xor r8, rdi
    r8 = t236;

    // 0x140fddd41: imul r8, rsi
    r8 = t237;

    // 0x140fddd45: xor r8, rax
    r8 = t238;

    // 0x140fddd52: xor rcx, r8
    rcx = t239;

    // 0x140fddd5e: add r9, r14
    r9 = v8020;

    // 0x140fddd6b: sub r8, r9
    r8 = v8357;

    // 0x140fddd7c: or rcx, rdx
    rcx = t240;

    // 0x140fddd7f: sete dil
    rdi = t241;

    // 0x140fddd91: xor r10, rdx
    r10 = t242;

    // 0x140fddd94: imul r10, rdx
    r10 = t243;

    // 0x140fddd98: mov rcx, r10
    rcx = v8413;

    // 0x140fddd9b: shr rcx, 0x3c
    rcx = t244;

    // 0x140fddd9f: mov rsi, r10
    rsi = v8413;

    // 0x140fddda2: shr rsi, 0x20
    rsi = t245;

    // 0x140fddda6: shr rsi, cl
    rsi = t246;

    // 0x140fdddb0: xor rsi, r10
    rsi = t247;

    // 0x140fdddb3: imul rsi, rdx
    rsi = t248;

    // 0x140fdddb7: xor rsi, rax
    rsi = t249;

    // 0x140fdddba: sub rsi, r9
    rsi = v8471;

    // 0x140fdddbd: sub rsi, r8
    rsi = v8478;

    // 0x140fdddca: mov r10, r13
    r10 = v6836;

    // 0x140fdddcd: xor r10, rax
    r10 = t250;

    // 0x140fdddd0: imul r10, rax
    r10 = t251;

    // 0x140fdddd4: mov rcx, r10
    rcx = v8505;

    // 0x140fdddd7: shr rcx, 0x3c
    rcx = t252;

    // 0x140fddddb: mov rdx, r10
    rdx = v8505;

    // 0x140fdddde: shr rdx, 0x20
    rdx = t253;

    // 0x140fddde2: shr rdx, cl
    rdx = t254;

    // 0x140fdddef: add rdi, rsi
    rdi = t255;

    // 0x140fdddfe: add rcx, r9
    rcx = v8349;

    // 0x140fdde0b: sub rsi, rcx
    rsi = v8569;

    // 0x140fdde0e: xor rdx, r10
    rdx = t256;

    // 0x140fdde11: imul rdx, rax
    rdx = t257;

    // 0x140fdde1f: mov r10, r13
    r10 = v6836;

    // 0x140fdde22: xor r10, rax
    r10 = t258;

    // 0x140fdde25: imul r10, rax
    r10 = t259;

    // 0x140fdde29: mov rcx, r10
    rcx = v8601;

    // 0x140fdde2c: shr rcx, 0x3c
    rcx = t260;

    // 0x140fdde30: mov r11, r10
    r11 = v8601;

    // 0x140fdde33: shr r11, 0x20
    r11 = t261;

    // 0x140fdde37: shr r11, cl
    r11 = t262;

    // 0x140fdde3a: xor r11, r10
    r11 = t263;

    // 0x140fdde3d: imul r11, rax
    r11 = t264;

    // 0x140fdde41: xor r11, rdx
    r11 = t265;

    // 0x140fdde4e: mov r15, r13
    r15 = v6836;

    // 0x140fdde51: xor r15, rax
    r15 = t266;

    // 0x140fdde54: imul r15, rax
    r15 = t267;

    // 0x140fdde58: mov rcx, r15
    rcx = v8659;

    // 0x140fdde5b: shr rcx, 0x3c
    rcx = t268;

    // 0x140fdde5f: mov r10, r15
    r10 = v8659;

    // 0x140fdde62: shr r10, 0x20
    r10 = t269;

    // 0x140fdde66: shr r10, cl
    r10 = t270;

    // 0x140fdde73: xor rcx, r11
    rcx = t271;

    // 0x140fdde76: xor r10, r15
    r10 = t272;

    // 0x140fdde79: imul r10, rax
    r10 = t273;

    // 0x140fdde7d: xor r10, rdx
    r10 = t274;

    // 0x140fdde8a: xor rax, r10
    rax = t275;

    // 0x140fdde8d: or rax, rcx
    rax = t276;

    // 0x140fdde9a: mov r11, r13
    r11 = v6836;

    // 0x140fdde9d: xor r11, r10
    r11 = t277;

    // 0x140fddea0: imul r11, r10
    r11 = t278;

    // 0x140fddea4: mov rcx, r11
    rcx = v8742;

    // 0x140fddea7: shr rcx, 0x3c
    rcx = t279;

    // 0x140fddeab: mov r15, r11
    r15 = v8742;

    // 0x140fddeae: shr r15, 0x20
    r15 = t280;

    // 0x140fddeb2: shr r15, cl
    r15 = t281;

    // 0x140fddeb5: xor r15, r11
    r15 = t282;

    // 0x140fddeb8: imul r15, r10
    r15 = t283;

    // 0x140fddebc: xor r15, rdx
    r15 = t284;

    // 0x140fddec9: xor rcx, r15
    rcx = t285;

    // 0x140fddecc: mov r11, qword ptr [rbp - 0x78]
    r11 = v6597;

    // 0x140fddee1: or rcx, rax
    rcx = t286;

    // 0x140fddee4: sete r12b
    r12 = t287;

    // 0x140fddef5: mov r14, r13
    r14 = v6836;

    // 0x140fddef8: xor r14, rax
    r14 = t288;

    // 0x140fddefb: imul r14, rax
    r14 = t289;

    // 0x140fddeff: mov rcx, r14
    rcx = v8849;

    // 0x140fddf02: shr rcx, 0x3c
    rcx = t290;

    // 0x140fddf06: mov r15, r14
    r15 = v8849;

    // 0x140fddf09: shr r15, 0x20
    r15 = t291;

    // 0x140fddf0d: shr r15, cl
    r15 = t292;

    // 0x140fddf10: xor r15, r14
    r15 = t293;

    // 0x140fddf13: imul r15, rax
    r15 = t294;

    // 0x140fddf17: xor r15, rdx
    r15 = t295;

    // 0x140fddf1a: sub r15, r9
    r15 = v8889;

    // 0x140fddf1d: sub r15, r8
    r15 = v8896;

    // 0x140fddf20: sub r15, rdi
    r15 = v8904;

    // 0x140fddf23: sub r15, rsi
    r15 = v8912;

    // 0x140fddf30: add rcx, r15
    rcx = t296;

    // 0x140fddf33: mov rax, qword ptr [rbp - 0x18]
    rax = v7763;

    // 0x140fddf37: add rax, qword ptr [rbp - 0x30]
    rax = v7975;

    // 0x140fddf3b: add rax, qword ptr [rbp - 0x40]
    rax = v8940;

    // 0x140fddf3f: add rax, qword ptr [rbp - 0x38]
    rax = v8948;

    // 0x140fddf43: add rax, rsi
    rax = v8956;

    // 0x140fddf57: add rax, rcx
    rax = v8978;

    // 0x140fddf5a: mov rbx, rax
    rbx = v8986;

    // 0x140fddf61: or r12, r10
    r12 = v8809;

    // 0x140fddf69: mov esi, r13d
    rsi = t297;

    // 0x140fddf6c: and esi, edi
    rsi = t298;

    // 0x140fddf6e: mov ecx, r13d
    rcx = t299;

    // 0x140fddf71: and ecx, 0x1415e8f
    rcx = t300;

    // 0x140fddf77: add ecx, ecx
    rcx = t301;

    // 0x140fddf79: lea r14d, [r13 + 0x5415e8f]
    r14 = t302;

    // 0x140fddf80: and r14d, edi
    r14 = t303;

    // 0x140fddf83: neg ecx
    rcx = t304;

    // 0x140fddf85: lea r10d, [rcx + r13]
    r10 = t305;

    // 0x140fddf89: add r10d, 0x5415e8f
    r10 = t306;

    // 0x140fddf90: and r10d, edi
    r10 = t307;

    // 0x140fddf93: mov rcx, r13
    rcx = v6836;

    // 0x140fddf96: shr rcx, 0x1b
    rcx = t308;

    // 0x140fddf9a: mov edx, ecx
    rdx = t309;

    // 0x140fddf9c: and edx, edi
    rdx = t310;

    // 0x140fddf9e: mov r8, r13
    r8 = v6836;

    // 0x140fddfa1: shr r8, 0x1a
    r8 = t311;

    // 0x140fddfa5: and r8d, 0x5ab3a99
    r8 = t312;

    // 0x140fddfb2: seta r9b
    r9 = t313;

    // 0x140fddfb9: adc ecx, 0x2d59d4c
    rcx = t314;

    // 0x140fddfbf: mov esi, ecx
    rsi = t314;

    // 0x140fddfc1: sub esi, r8d
    rsi = t315;

    // 0x140fddfc4: sub esi, r9d
    rsi = t316;

    // 0x140fddfc7: mov r14d, esi
    r14 = t316;

    // 0x140fddfca: shl rsi, 0x1b
    rsi = t317;

    // 0x140fddfce: or rsi, r10
    rsi = t318;

    // 0x140fddfd1: and r14d, edi
    r14 = t319;

    // 0x140fddfd4: and ecx, edi
    rcx = t320;

    // 0x140fddfd6: mov rdi, r13
    rdi = v6836;

    // 0x140fddfd9: shr rdi, 0x36
    rdi = t321;

    // 0x140fddfdd: mov r10, r13
    r10 = v6836;

    // 0x140fddfe0: shr r10, 0x35
    r10 = t322;

    // 0x140fddfe4: and r10d, 0x366
    r10 = t323;

    // 0x140fddff1: seta r15b
    r15 = t324;

    // 0x140fddff5: add r8d, r9d
    r8 = t325;

    // 0x140fddff8: neg r8d
    r8 = t326;

    // 0x140fde005: sete r14b
    r14 = t327;

    // 0x140fde009: and r14d, r9d
    r14 = t328;

    // 0x140fde00c: or r14d, r15d
    r14 = t329;

    // 0x140fde00f: or r14d, r10d
    r14 = t330;

    // 0x140fde01e: mov rax, qword ptr [rbp - 0x10]
    rax = v7136;

    // 0x140fde02a: adc di, 0
    rdi = t331;

    // 0x140fde02e: sub edi, r14d
    rdi = t332;

    // 0x140fde03b: and rdx, rsi
    rdx = t333;

    // 0x140fde03e: add edi, 0x3b3
    rdi = t334;

    // 0x140fde044: shl rdi, 0x36
    rdi = t335;

    // 0x140fde048: mov rax, qword ptr [rbp - 0x28]
    rax = v6797;

    // 0x140fde04c: sub rdx, rax
    rdx = t336;

    // 0x140fde04f: add rdx, rdi
    rdx = t337;

    // 0x140fde056: add rdx, rax
    rdx = v9378;

    // 0x140fde059: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6448;

    // 0x140fde064: mov rbx, rcx
    rbx = v9408;

    // 0x140fde071: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6734;

    // 0x140fde078: mov rax, qword ptr [rbp - 0x60]
    rax = v6772;

    // 0x140fde08c: add rax, qword ptr [rbp - 0x68]
    rax = t338;

    // 0x140fde090: mov r9, qword ptr [rbp - 0x80]
    r9 = v7750;

    // 0x140fde098: sub rax, rdi
    rax = v9465;

    // 0x140fde0a5: add r8, rax
    r8 = t339;

    // 0x140fde0a8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7928;

    // 0x140fde0b0: or rdx, r9
    rdx = v9473;

    // 0x140fde0bd: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6810;

    // 0x140fde0c4: imul r9, r15
    r9 = t340;

    // 0x140fde0c8: mov r10, rdx
    r10 = v9503;

    // 0x140fde0dd: add r14, r9
    r14 = v9514;

    // 0x140fde0e0: mov rax, qword ptr [rbp - 0x20]
    rax = v8367;

    // 0x140fde0e4: or rax, qword ptr [rbp - 0x50]
    rax = v8442;

    // 0x140fde0f6: imul r9, r15
    r9 = t341;

    // 0x140fde108: add r15, r9
    r15 = v9560;

    // 0x140fde10b: mov r9, r12
    r9 = v9007;

    // 0x140fde10e: or r9, rax
    r9 = v9540;

    // 0x140fde115: add r15, r14
    r15 = v9530;

    // 0x140fde128: mov cl, byte ptr [rbp - 1]
    rcx = t342;

    // 0x140fde12b: or cl, al
    rcx = t343;

    // 0x140fde12d: and cl, r10b
    rcx = t344;

    // 0x140fde130: mov rax, qword ptr [rbp - 0xb8]
    rax = v6823;

    // 0x140fde137: mov r10, rax
    r10 = v9639;

    // 0x140fde13a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6879;

    // 0x140fde141: sub r10, r15
    r10 = t345;

    // 0x140fde144: movzx r14d, cl
    r14 = t346;

    // 0x140fde148: or r14, r12
    r14 = v9655;

    // 0x140fde14b: imul r14, r10
    r14 = t347;

    // 0x140fde14f: add r14, r15
    r14 = t348;

    // 0x140fde156: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6485;

    // 0x140fde16f: mov r15, r14
    r15 = v9689;

    // 0x140fde172: add r10, qword ptr [rbp - 0xe8]
    r10 = v6628;

    // 0x140fde179: mov r14, qword ptr [rbp - 0x90]
    r14 = v7268;

    // 0x140fde180: sub r13, r14
    r13 = v6836;

    // 0x140fde187: or r9, rdx
    r9 = v9503;

    // 0x140fde18e: add r13, r14
    r13 = v9709;

    // 0x140fde1a6: add r14, qword ptr [rbp - 0x98]
    r14 = v6495;

    // 0x140fde1ad: add r10, r14
    r10 = v9759;

    // 0x140fde1b7: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6853;

    // 0x140fde1be: mov r10d, r14d
    r10 = t349;

    // 0x140fde1c1: mov r15, qword ptr [rbp - 0x88]
    r15 = v7567;

    // 0x140fde1c8: sub r15, r10
    r15 = t350;

    // 0x140fde1cf: add r15, r10
    r15 = v9789;

    // 0x140fde1d9: mov r10, qword ptr [rbp - 0xd0]
    r10 = v6840;

    // 0x140fde1e0: mov r15, qword ptr [rbp - 0xc0]
    r15 = v6956;

    // 0x140fde1e7: sub r10, r15
    r10 = v9824;

    // 0x140fde1ee: add r10, r15
    r10 = v9826;

    // 0x140fde1f8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7020;

    // 0x140fde1ff: sub r14, r10
    r14 = v9786;

    // 0x140fde206: add r14, r10
    r14 = v9859;

    // 0x140fde210: mov r9, rax
    r9 = v9639;

    // 0x140fde213: mov rax, qword ptr [rbp - 0xd8]
    rax = v6866;

    // 0x140fde21a: sub r9, rax
    r9 = t351;

    // 0x140fde221: add r9, rax
    r9 = v9894;

    // 0x140fde235: mov rax, qword ptr [rbp - 0x10]
    rax = v9323;

    // 0x140fde239: sub r9, rax
    r9 = v9927;

    // 0x140fde240: add r9, rax
    r9 = v9929;

    // 0x140fde24a: add rdi, rsi
    rdi = v9438;

    // 0x140fde25a: add rcx, r8
    rcx = v9972;

    // 0x140fde26e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6599;

    // 0x140fde2a7: add rcx, rdx
    rcx = v10050;

    // 0x140fde2af: sub rdx, rcx
    rdx = v10046;

    // 0x140fde2bc: add rsi, rdx
    rsi = v10072;

    // 0x140fde2c3: add r11, rdi
    r11 = v10001;

    // 0x140fde2c6: add r11, rcx
    r11 = v10086;

    // 0x140fde2c9: add r11, rsi
    r11 = v10094;

    // 0x140fde2dd: mov r12, rbx
    r12 = v9432;

    // 0x140fde2e7: pop rbp
    rbp = v6458;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9980;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10011;

    // 0x14038d65a: mov rsp, r12
    rsp = v10128;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t352;
    zmm0 = t353;
    zmm0 = t354;
    zmm0 = t355;
    zmm0 = t356;
    zmm0 = t357;
    zmm0 = t358;
    zmm0 = t359;

    // 0x14038d691: mov r12, rsp
    r12 = v10948;

    // 0x140fdd6df: mov rbp, rsp
    rbp = v11040;

    // 0x140fdd6f1: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v11001;

    // 0x140fdd707: mov r10, rax
    r10 = v11068;

    // 0x140fdd733: mov rcx, rsi
    rcx = v11062;

    // 0x140fdd736: mov rbx, rsi
    rbx = v11062;

    // 0x140fdd74e: mov rdi, rcx
    rdi = v11125;

    // 0x140fdd761: imul rsi, rax
    rsi = v11145;

    // 0x140fdd7c7: add rdx, r8
    rdx = v11277;

    // 0x140fdd7e4: mov rbx, r11
    rbx = v11064;

    // 0x140fdd807: mov r14, qword ptr [r12]
    r14 = v10980;

    // 0x140fdd813: add rdi, r8
    rdi = v11341;

    // 0x140fdd816: mov rsi, qword ptr [r12 + 8]
    rsi = v9400;

    // 0x140fdd81f: mov rsi, qword ptr [r12 + 0x30]
    rsi = v9591;

    // 0x140fdd82b: mov rsi, qword ptr [r12 + 0x50]
    rsi = v9668;

    // 0x140fdd83f: mov r11, qword ptr [r12 + 0xf0]
    r11 = t360;

    // 0x140fdd865: mov rsi, qword ptr [r12 + 0x170]
    rsi = v9908;

    // 0x140fdd89e: mov rsi, rcx
    rsi = v11125;

    // 0x140fdd8b1: imul rdi, rax
    rdi = v11503;

    // 0x140fdd8c5: mov rdx, qword ptr [rsi + rdx]
    rdx = v11366;

    // 0x140fdd8dd: mov rsi, rcx
    rsi = v11125;

    // 0x140fdd8f0: imul rdi, rax
    rdi = v11567;

    // 0x140fdd904: mov rdx, qword ptr [rsi + rdx]
    rdx = v11366;

    // 0x140fdd91c: mov rsi, rcx
    rsi = v11125;

    // 0x140fdd92f: imul rdi, rax
    rdi = v11631;

    // 0x140fdd94a: mov rdi, qword ptr [rsi + rdx]
    rdi = v11366;

    // 0x140fdd96b: imul rdx, rax
    rdx = v11693;

    // 0x140fdd983: mov r10, rdi
    r10 = v11672;

    // 0x140fdd98d: mov rcx, rdi
    rcx = v11743;

    // 0x140fdd994: mov rdx, rdi
    rdx = v11743;

    // 0x140fdd9ab: mov r9, r10
    r9 = v11734;

    // 0x140fdd9b5: mov rcx, r9
    rcx = v11790;

    // 0x140fdd9bc: mov rdi, r9
    rdi = v11790;

    // 0x140fdd9de: mov r9, r10
    r9 = v11734;

    // 0x140fdd9e1: mov r15, r10
    r15 = v11734;

    // 0x140fdd9eb: mov rcx, r9
    rcx = v11854;

    // 0x140fdd9f2: mov r10, r9
    r10 = v11854;

    // 0x140fdda2a: mov r9, r15
    r9 = v11845;

    // 0x140fdda3b: mov rcx, r9
    rcx = v11942;

    // 0x140fdda42: mov r10, r9
    r10 = v11942;

    // 0x140fdda76: mov r9, r15
    r9 = v11845;

    // 0x140fdda80: mov rcx, r9
    rcx = v12025;

    // 0x140fdda87: mov r10, r9
    r10 = v12025;

    // 0x140fddac0: mov r8, r11
    r8 = v11415;

    // 0x140fddac3: xor r8, rsi
    r8 = t361;

    // 0x140fddac6: imul r8, rsi
    r8 = t362;

    // 0x140fddaca: mov rcx, r8
    rcx = v12113;

    // 0x140fddacd: shr rcx, 0x3c
    rcx = t363;

    // 0x140fddad1: mov rdi, r8
    rdi = v12113;

    // 0x140fddad4: shr rdi, 0x20
    rdi = t364;

    // 0x140fddad8: shr rdi, cl
    rdi = t365;

    // 0x140fddae5: mov r15, r11
    r15 = v11415;

    // 0x140fddae8: xor r11, r10
    r11 = t366;

    // 0x140fddaeb: imul r11, r10
    r11 = t367;

    // 0x140fddaef: mov rcx, r11
    rcx = v12153;

    // 0x140fddaf2: shr rcx, 0x3c
    rcx = t368;

    // 0x140fddaf6: mov rdx, r11
    rdx = v12153;

    // 0x140fddaf9: shr rdx, 0x20
    rdx = t369;

    // 0x140fddafd: shr rdx, cl
    rdx = t370;

    // 0x140fddb00: xor rdi, r8
    rdi = t371;

    // 0x140fddb03: imul rdi, rsi
    rdi = t372;

    // 0x140fddb07: xor rdx, r11
    rdx = t373;

    // 0x140fddb0a: imul rdx, r10
    rdx = t374;

    // 0x140fddb0e: xor rdi, rdx
    rdi = t375;

    // 0x140fddb1b: xor rsi, rdi
    rsi = t376;

    // 0x140fddb28: mov r8, r15
    r8 = v12144;

    // 0x140fddb2b: xor r8, rdi
    r8 = t377;

    // 0x140fddb2e: imul r8, rdi
    r8 = t378;

    // 0x140fddb32: mov rcx, r8
    rcx = v12231;

    // 0x140fddb35: shr rcx, 0x3c
    rcx = t379;

    // 0x140fddb39: mov r10, r8
    r10 = v12231;

    // 0x140fddb3c: shr r10, 0x20
    r10 = t380;

    // 0x140fddb40: shr r10, cl
    r10 = t381;

    // 0x140fddb43: xor r10, r8
    r10 = t382;

    // 0x140fddb46: imul r10, rdi
    r10 = t383;

    // 0x140fddb4a: xor r10, rdx
    r10 = t384;

    // 0x140fddb57: xor rcx, r10
    rcx = t385;

    // 0x140fddb6d: sub r10, r9
    r10 = v12296;

    // 0x140fddb81: imul r10, rdi
    r10 = v12319;

    // 0x140fddb85: mov r11, r10
    r11 = v12340;

    // 0x140fddb8c: or rcx, rsi
    rcx = t386;

    // 0x140fddb8f: sete sil
    rsi = t387;

    // 0x140fddb93: and sil, al
    rsi = t388;

    // 0x140fddba7: mov rdi, r15
    rdi = v12144;

    // 0x140fddbaa: xor rdi, rax
    rdi = t389;

    // 0x140fddbad: imul rdi, rax
    rdi = t390;

    // 0x140fddbb1: mov rcx, rdi
    rcx = v12395;

    // 0x140fddbb4: shr rcx, 0x3c
    rcx = t391;

    // 0x140fddbb8: mov r8, rdi
    r8 = v12395;

    // 0x140fddbbb: shr r8, 0x20
    r8 = t392;

    // 0x140fddbbf: shr r8, cl
    r8 = t393;

    // 0x140fddbc2: xor r8, rdi
    r8 = t394;

    // 0x140fddbc5: imul r8, rax
    r8 = t395;

    // 0x140fddbc9: xor r8, rdx
    r8 = t396;

    // 0x140fddbdb: sete cl
    rcx = t397;

    // 0x140fddbde: mov r8, rcx
    r8 = v12459;

    // 0x140fddbeb: mov rdi, r15
    rdi = v12144;

    // 0x140fddbee: xor rdi, rax
    rdi = t398;

    // 0x140fddbf1: imul rdi, rax
    rdi = t399;

    // 0x140fddbf5: mov rcx, rdi
    rcx = v12474;

    // 0x140fddbf8: shr rcx, 0x3c
    rcx = t400;

    // 0x140fddbfc: mov r10, rdi
    r10 = v12474;

    // 0x140fddbff: shr r10, 0x20
    r10 = t401;

    // 0x140fddc03: shr r10, cl
    r10 = t402;

    // 0x140fddc06: movzx ecx, sil
    rcx = t403;

    // 0x140fddc0a: and r8d, ecx
    r8 = t404;

    // 0x140fddc11: xor r10, rdi
    r10 = t405;

    // 0x140fddc14: imul r10, rax
    r10 = t406;

    // 0x140fddc18: xor r10, rdx
    r10 = t407;

    // 0x140fddc1f: lea rax, [r9 + r14]
    rax = v11349;

    // 0x140fddc27: add r9, r11
    r9 = v12344;

    // 0x140fddc2a: mov rax, r10
    rax = v12537;

    // 0x140fddc2d: sub rax, r9
    rax = t408;

    // 0x140fddc3a: add rcx, rax
    rcx = t409;

    // 0x140fddc3d: imul rcx, r8
    rcx = t410;

    // 0x140fddc41: mov r14, rcx
    r14 = v12596;

    // 0x140fddc6b: mov r11, rcx
    r11 = v12644;

    // 0x140fddc78: mov r10, qword ptr [rbp - 0x28]
    r10 = v11374;

    // 0x140fddc7c: mov rsi, r10
    rsi = v12650;

    // 0x140fddc7f: xor rsi, rdx
    rsi = t411;

    // 0x140fddc82: imul rsi, rdx
    rsi = t412;

    // 0x140fddc86: mov rcx, rsi
    rcx = v12661;

    // 0x140fddc89: shr rcx, 0x3c
    rcx = t413;

    // 0x140fddc8d: mov rax, rsi
    rax = v12661;

    // 0x140fddc90: shr rax, 0x20
    rax = t414;

    // 0x140fddc94: shr rax, cl
    rax = t415;

    // 0x140fddc97: xor rax, rsi
    rax = t416;

    // 0x140fddca4: mov r8, r10
    r8 = v12650;

    // 0x140fddca7: xor r8, rdi
    r8 = t417;

    // 0x140fddcaa: imul r8, rdi
    r8 = t418;

    // 0x140fddcae: mov rcx, r8
    rcx = v12708;

    // 0x140fddcb1: shr rcx, 0x3c
    rcx = t419;

    // 0x140fddcb5: mov rsi, r8
    rsi = v12708;

    // 0x140fddcb8: shr rsi, 0x20
    rsi = t420;

    // 0x140fddcbc: shr rsi, cl
    rsi = t421;

    // 0x140fddcbf: imul rax, rdx
    rax = t422;

    // 0x140fddcc3: xor rsi, r8
    rsi = t423;

    // 0x140fddcc6: imul rsi, rdi
    rsi = t424;

    // 0x140fddcca: xor rsi, rax
    rsi = t425;

    // 0x140fddcd7: mov rdi, r10
    rdi = v12650;

    // 0x140fddcda: xor rdi, rdx
    rdi = t426;

    // 0x140fddcdd: imul rdi, rdx
    rdi = t427;

    // 0x140fddce1: mov rcx, rdi
    rcx = v12770;

    // 0x140fddce4: shr rcx, 0x3c
    rcx = t428;

    // 0x140fddce8: mov r8, rdi
    r8 = v12770;

    // 0x140fddceb: shr r8, 0x20
    r8 = t429;

    // 0x140fddcef: shr r8, cl
    r8 = t430;

    // 0x140fddcfc: xor rcx, rsi
    rcx = t431;

    // 0x140fddcff: xor r8, rdi
    r8 = t432;

    // 0x140fddd02: imul r8, rdx
    r8 = t433;

    // 0x140fddd06: xor r8, rax
    r8 = t434;

    // 0x140fddd13: xor rdx, r8
    rdx = t435;

    // 0x140fddd16: or rdx, rcx
    rdx = t436;

    // 0x140fddd23: mov rdi, r10
    rdi = v12650;

    // 0x140fddd26: xor rdi, rsi
    rdi = t437;

    // 0x140fddd29: imul rdi, rsi
    rdi = t438;

    // 0x140fddd2d: mov rcx, rdi
    rcx = v12853;

    // 0x140fddd30: shr rcx, 0x3c
    rcx = t439;

    // 0x140fddd34: mov r8, rdi
    r8 = v12853;

    // 0x140fddd37: shr r8, 0x20
    r8 = t440;

    // 0x140fddd3b: shr r8, cl
    r8 = t441;

    // 0x140fddd3e: xor r8, rdi
    r8 = t442;

    // 0x140fddd41: imul r8, rsi
    r8 = t443;

    // 0x140fddd45: xor r8, rax
    r8 = t444;

    // 0x140fddd52: xor rcx, r8
    rcx = t445;

    // 0x140fddd5e: add r9, r14
    r9 = t446;

    // 0x140fddd6b: sub r8, r9
    r8 = t447;

    // 0x140fddd76: imul r8, rsi
    r8 = v12939;

    // 0x140fddd7c: or rcx, rdx
    rcx = t448;

    // 0x140fddd7f: sete dil
    rdi = t449;

    // 0x140fddd91: xor r10, rdx
    r10 = t450;

    // 0x140fddd94: imul r10, rdx
    r10 = t451;

    // 0x140fddd98: mov rcx, r10
    rcx = v12993;

    // 0x140fddd9b: shr rcx, 0x3c
    rcx = t452;

    // 0x140fddd9f: mov rsi, r10
    rsi = v12993;

    // 0x140fddda2: shr rsi, 0x20
    rsi = t453;

    // 0x140fddda6: shr rsi, cl
    rsi = t454;

    // 0x140fddda9: and r11d, edi
    r11 = t455;

    // 0x140fdddb0: xor rsi, r10
    rsi = t456;

    // 0x140fdddb3: imul rsi, rdx
    rsi = t457;

    // 0x140fdddb7: xor rsi, rax
    rsi = t458;

    // 0x140fdddba: sub rsi, r9
    rsi = t459;

    // 0x140fdddbd: sub rsi, r8
    rsi = t460;

    // 0x140fdddca: mov r10, r13
    r10 = v11413;

    // 0x140fdddcd: xor r10, rax
    r10 = v13075;

    // 0x140fdddd4: mov rcx, r10
    rcx = v13086;

    // 0x140fddddb: mov rdx, r10
    rdx = v13086;

    // 0x140fdddef: add rdi, rsi
    rdi = t461;

    // 0x140fdddf2: imul rdi, r11
    rdi = t462;

    // 0x140fdddf6: lea rcx, [r8 + rdi]
    rcx = t463;

    // 0x140fdddfe: add rcx, r9
    rcx = t464;

    // 0x140fdde0b: sub rsi, rcx
    rsi = t465;

    // 0x140fdde1f: mov r10, r13
    r10 = v11413;

    // 0x140fdde22: xor r10, rax
    r10 = v13171;

    // 0x140fdde29: mov rcx, r10
    rcx = v13182;

    // 0x140fdde30: mov r11, r10
    r11 = v13182;

    // 0x140fdde4e: mov r15, r13
    r15 = v11413;

    // 0x140fdde51: xor r15, rax
    r15 = v13229;

    // 0x140fdde58: mov rcx, r15
    rcx = v13240;

    // 0x140fdde5f: mov r10, r15
    r10 = v13240;

    // 0x140fdde66: shr r10, cl
    r10 = v13255;

    // 0x140fdde9a: mov r11, r13
    r11 = v11413;

    // 0x140fdde9d: xor r11, r10
    r11 = v13312;

    // 0x140fddea4: mov rcx, r11
    rcx = v13323;

    // 0x140fddeab: mov r15, r11
    r15 = v13323;

    // 0x140fddecc: mov r11, qword ptr [rbp - 0x78]
    r11 = v11174;

    // 0x140fddef5: mov r14, r13
    r14 = v11413;

    // 0x140fddef8: xor r14, rax
    r14 = v13419;

    // 0x140fddeff: mov rcx, r14
    rcx = v13430;

    // 0x140fddf06: mov r15, r14
    r15 = v13430;

    // 0x140fddf0d: shr r15, cl
    r15 = v13445;

    // 0x140fddf1a: sub r15, r9
    r15 = t466;

    // 0x140fddf1d: sub r15, r8
    r15 = t467;

    // 0x140fddf20: sub r15, rdi
    r15 = t468;

    // 0x140fddf23: sub r15, rsi
    r15 = v13493;

    // 0x140fddf30: add rcx, r15
    rcx = t469;

    // 0x140fddf33: mov rax, qword ptr [rbp - 0x18]
    rax = v12340;

    // 0x140fddf3b: add rax, qword ptr [rbp - 0x40]
    rax = t470;

    // 0x140fddf3f: add rax, qword ptr [rbp - 0x38]
    rax = t471;

    // 0x140fddf43: add rax, rsi
    rax = v13537;

    // 0x140fddf54: add rax, r11
    rax = t472;

    // 0x140fddf57: add rax, rcx
    rax = v13559;

    // 0x140fddf5a: mov rbx, rax
    rbx = v13567;

    // 0x140fddf61: or r12, r10
    r12 = v13390;

    // 0x140fddf93: mov rcx, r13
    rcx = v11413;

    // 0x140fddf9e: mov r8, r13
    r8 = v11413;

    // 0x140fddfd6: mov rdi, r13
    rdi = v11413;

    // 0x140fddfdd: mov r10, r13
    r10 = v11413;

    // 0x140fde01e: mov rax, qword ptr [rbp - 0x10]
    rax = v11713;

    // 0x140fde022: mov rax, qword ptr [rcx + rax]
    rax = v11366;

    // 0x140fde048: mov rax, qword ptr [rbp - 0x28]
    rax = v11374;

    // 0x140fde04c: sub rdx, rax
    rdx = t473;

    // 0x140fde04f: add rdx, rdi
    rdx = t474;

    // 0x140fde056: add rdx, rax
    rdx = v13932;

    // 0x140fde059: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10957;

    // 0x140fde064: mov rbx, rcx
    rbx = v13962;

    // 0x140fde071: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11311;

    // 0x140fde078: mov rax, qword ptr [rbp - 0x60]
    rax = v11349;

    // 0x140fde08c: add rax, qword ptr [rbp - 0x68]
    rax = t475;

    // 0x140fde090: mov r9, qword ptr [rbp - 0x80]
    r9 = v12327;

    // 0x140fde094: imul rdi, r9
    rdi = v14011;

    // 0x140fde098: sub rax, rdi
    rax = t476;

    // 0x140fde0a5: add r8, rax
    r8 = t477;

    // 0x140fde0a8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12508;

    // 0x140fde0ac: imul r8, rdx
    r8 = t478;

    // 0x140fde0b0: or rdx, r9
    rdx = t479;

    // 0x140fde0bd: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11387;

    // 0x140fde0c4: imul r9, r15
    r9 = t480;

    // 0x140fde0c8: mov r10, rdx
    r10 = v14057;

    // 0x140fde0cb: imul r10, r15
    r10 = t481;

    // 0x140fde0d9: imul r14, r10
    r14 = t482;

    // 0x140fde0dd: add r14, r9
    r14 = t483;

    // 0x140fde0e0: mov rax, qword ptr [rbp - 0x20]
    rax = v12947;

    // 0x140fde0e4: or rax, qword ptr [rbp - 0x50]
    rax = t484;

    // 0x140fde0f6: imul r9, r15
    r9 = t485;

    // 0x140fde104: imul r15, r10
    r15 = t486;

    // 0x140fde108: add r15, r9
    r15 = t487;

    // 0x140fde10b: mov r9, r12
    r9 = v13588;

    // 0x140fde10e: or r9, rax
    r9 = v14094;

    // 0x140fde111: imul r15, r9
    r15 = t488;

    // 0x140fde115: add r15, r14
    r15 = t489;

    // 0x140fde122: mov al, byte ptr [rbp - 2]
    rax = t490;

    // 0x140fde128: mov cl, byte ptr [rbp - 1]
    rcx = t491;

    // 0x140fde12b: or cl, al
    rcx = t491;

    // 0x140fde12d: and cl, r10b
    rcx = t492;

    // 0x140fde130: mov rax, qword ptr [rbp - 0xb8]
    rax = v11400;

    // 0x140fde137: mov r10, rax
    r10 = v14193;

    // 0x140fde13a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v11456;

    // 0x140fde141: sub r10, r15
    r10 = v14195;

    // 0x140fde144: movzx r14d, cl
    r14 = t493;

    // 0x140fde148: or r14, r12
    r14 = v14209;

    // 0x140fde14b: imul r14, r10
    r14 = t494;

    // 0x140fde14f: add r14, r15
    r14 = v14218;

    // 0x140fde156: mov r14, qword ptr [rbp - 0xe0]
    r14 = v11062;

    // 0x140fde15d: imul r14, rdx
    r14 = t495;

    // 0x140fde16b: imul r10, r14
    r10 = t496;

    // 0x140fde16f: mov r15, r14
    r15 = v14243;

    // 0x140fde172: add r10, qword ptr [rbp - 0xe8]
    r10 = t497;

    // 0x140fde179: mov r14, qword ptr [rbp - 0x90]
    r14 = v11845;

    // 0x140fde183: imul r10, r9
    r10 = t498;

    // 0x140fde187: or r9, rdx
    r9 = t499;

    // 0x140fde18a: imul r13, r9
    r13 = t500;

    // 0x140fde18e: add r13, r14
    r13 = t501;

    // 0x140fde1a2: imul r14, r15
    r14 = t502;

    // 0x140fde1a6: add r14, qword ptr [rbp - 0x98]
    r14 = t503;

    // 0x140fde1ad: add r10, r14
    r10 = t504;

    // 0x140fde1b7: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11430;

    // 0x140fde1c1: mov r15, qword ptr [rbp - 0x88]
    r15 = v12144;

    // 0x140fde1c8: sub r15, r10
    r15 = v14344;

    // 0x140fde1cb: imul r15, r9
    r15 = t505;

    // 0x140fde1cf: add r15, r10
    r15 = v14354;

    // 0x140fde1d9: mov r10, qword ptr [rbp - 0xd0]
    r10 = v11417;

    // 0x140fde1e0: mov r15, qword ptr [rbp - 0xc0]
    r15 = v11533;

    // 0x140fde1ea: imul r10, r9
    r10 = t506;

    // 0x140fde1ee: add r10, r15
    r10 = t507;

    // 0x140fde1f8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v11597;

    // 0x140fde202: imul r14, r9
    r14 = t508;

    // 0x140fde206: add r14, r10
    r14 = t509;

    // 0x140fde210: mov r9, rax
    r9 = v14193;

    // 0x140fde213: mov rax, qword ptr [rbp - 0xd8]
    rax = v11443;

    // 0x140fde21a: sub r9, rax
    r9 = t510;

    // 0x140fde221: add r9, rax
    r9 = v14447;

    // 0x140fde235: mov rax, qword ptr [rbp - 0x10]
    rax = v13879;

    // 0x140fde23c: imul r9, rdx
    r9 = t511;

    // 0x140fde240: add r9, rax
    r9 = t512;

    // 0x140fde25a: add rcx, r8
    rcx = t513;

    // 0x140fde26e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v11176;

    // 0x140fde28b: imul r11, rdx
    r11 = t514;

    // 0x140fde299: imul rdx, rcx
    rdx = t515;

    // 0x140fde2a7: add rcx, rdx
    rcx = t516;

    // 0x140fde2aa: imul rcx, qword ptr [rbp - 0x20]
    rcx = t517;

    // 0x140fde2af: sub rdx, rcx
    rdx = t518;

    // 0x140fde2bc: add rsi, rdx
    rsi = t519;

    // 0x140fde2c3: add r11, rdi
    r11 = t520;

    // 0x140fde2c6: add r11, rcx
    r11 = t521;

    // 0x140fde2c9: add r11, rsi
    r11 = v14647;

    // 0x140fde2d6: add rcx, r11
    rcx = t522;

    // 0x140fde2d9: add rcx, qword ptr [rbp - 0x18]
    rcx = t523;

    // 0x140fde2dd: mov r12, rbx
    r12 = v13986;

    // 0x140fde2e7: pop rbp
    rbp = v10138;

    // 0x140484c2b: mov rsp, r12
    rsp = v14681;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13954;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14145;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14222;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14288;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14358;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14393;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14426;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14461;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140484c3b: ret
    rsp = 0x7fff001ff0d0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t524;
    *(uint8_t*)0x7fff001fee4e = t525;
    *(uint8_t*)0x7fff001fee4d = t526;
    *(uint8_t*)0x7fff001fee4c = t527;
    *(uint8_t*)0x7fff001fee4b = t528;
    *(uint8_t*)0x7fff001fee4a = t529;
    *(uint8_t*)0x7fff001fee49 = t530;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t531;
    *(uint8_t*)0x7fff001fee76 = t532;
    *(uint8_t*)0x7fff001fee75 = t533;
    *(uint8_t*)0x7fff001fee74 = t534;
    *(uint8_t*)0x7fff001fee73 = t535;
    *(uint8_t*)0x7fff001fee72 = t536;
    *(uint8_t*)0x7fff001fee71 = t537;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t538;
    *(uint8_t*)0x7fff001fee96 = t539;
    *(uint8_t*)0x7fff001fee95 = t540;
    *(uint8_t*)0x7fff001fee94 = t541;
    *(uint8_t*)0x7fff001fee93 = t542;
    *(uint8_t*)0x7fff001fee92 = t543;
    *(uint8_t*)0x7fff001fee91 = t544;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t545;
    *(uint8_t*)0x7fff001feece = t546;
    *(uint8_t*)0x7fff001feecd = t547;
    *(uint8_t*)0x7fff001feecc = t548;
    *(uint8_t*)0x7fff001feecb = t549;
    *(uint8_t*)0x7fff001feeca = t550;
    *(uint8_t*)0x7fff001feec9 = t551;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t552;
    *(uint8_t*)0x7fff001fee26 = t553;
    *(uint8_t*)0x7fff001fee25 = t554;
    *(uint8_t*)0x7fff001fee24 = t555;
    *(uint8_t*)0x7fff001fee23 = t556;
    *(uint8_t*)0x7fff001fee22 = t557;
    *(uint8_t*)0x7fff001fee21 = t558;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t559;
    *(uint8_t*)0x7fff001fef2e = t560;
    *(uint8_t*)0x7fff001fef2d = t561;
    *(uint8_t*)0x7fff001fef2c = t562;
    *(uint8_t*)0x7fff001fef2b = t563;
    *(uint8_t*)0x7fff001fef2a = t564;
    *(uint8_t*)0x7fff001fef29 = t565;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t566;
    *(uint8_t*)0x7fff001fef3e = t567;
    *(uint8_t*)0x7fff001fef3d = t568;
    *(uint8_t*)0x7fff001fef3c = t569;
    *(uint8_t*)0x7fff001fef3b = t570;
    *(uint8_t*)0x7fff001fef3a = t571;
    *(uint8_t*)0x7fff001fef39 = t572;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t573;
    *(uint8_t*)0x7fff001fef46 = t574;
    *(uint8_t*)0x7fff001fef45 = t575;
    *(uint8_t*)0x7fff001fef44 = t576;
    *(uint8_t*)0x7fff001fef43 = t577;
    *(uint8_t*)0x7fff001fef42 = t578;
    *(uint8_t*)0x7fff001fef41 = t579;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t580;
    *(uint8_t*)0x7fff001fef66 = t581;
    *(uint8_t*)0x7fff001fef65 = t582;
    *(uint8_t*)0x7fff001fef64 = t583;
    *(uint8_t*)0x7fff001fef63 = t584;
    *(uint8_t*)0x7fff001fef62 = t585;
    *(uint8_t*)0x7fff001fef61 = t586;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t587;
    *(uint8_t*)0x7fff001fef96 = t588;
    *(uint8_t*)0x7fff001fef95 = t589;
    *(uint8_t*)0x7fff001fef94 = t590;
    *(uint8_t*)0x7fff001fef93 = t591;
    *(uint8_t*)0x7fff001fef92 = t592;
    *(uint8_t*)0x7fff001fef91 = t593;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t594;
    *(uint8_t*)0x7fff001fef9e = t595;
    *(uint8_t*)0x7fff001fef9d = t596;
    *(uint8_t*)0x7fff001fef9c = t597;
    *(uint8_t*)0x7fff001fef9b = t598;
    *(uint8_t*)0x7fff001fef9a = t599;
    *(uint8_t*)0x7fff001fef99 = t600;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14040f149: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411067d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411067e4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1411067f9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140fdd6de: push rbp
    *(uint8_t*)0x7fff001fee37 = t580;
    *(uint8_t*)0x7fff001fee36 = t581;
    *(uint8_t*)0x7fff001fee35 = t582;
    *(uint8_t*)0x7fff001fee34 = t583;
    *(uint8_t*)0x7fff001fee33 = t584;
    *(uint8_t*)0x7fff001fee32 = t585;
    *(uint8_t*)0x7fff001fee31 = t586;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fdd723: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x20f38b4fcbdd1ca6;

    // 0x140fdd739: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x140fdd772: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xcc0144d1cdd45d0e;

    // 0x140fdd781: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v2919;

    // 0x140fdd79c: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v2948;

    // 0x140fdd7bd: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2917;

    // 0x140fdd80b: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3092;

    // 0x140fdd81b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t608;
    *(uint8_t*)0x7fff001fee0e = t609;
    *(uint8_t*)0x7fff001fee0d = t610;
    *(uint8_t*)0x7fff001fee0c = t611;
    *(uint8_t*)0x7fff001fee0b = t612;
    *(uint8_t*)0x7fff001fee0a = t613;
    *(uint8_t*)0x7fff001fee09 = t614;
    *(uint64_t*)0x7fff001fee08 = v3117;

    // 0x140fdd824: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t615;
    *(uint8_t*)0x7fff001fed96 = t616;
    *(uint8_t*)0x7fff001fed95 = t617;
    *(uint8_t*)0x7fff001fed94 = t618;
    *(uint8_t*)0x7fff001fed93 = t619;
    *(uint8_t*)0x7fff001fed92 = t620;
    *(uint8_t*)0x7fff001fed91 = t621;
    *(uint64_t*)0x7fff001fed90 = v3130;

    // 0x140fdd830: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t622;
    *(uint8_t*)0x7fff001fed7e = t623;
    *(uint8_t*)0x7fff001fed7d = t624;
    *(uint8_t*)0x7fff001fed7c = t625;
    *(uint8_t*)0x7fff001fed7b = t626;
    *(uint8_t*)0x7fff001fed7a = t627;
    *(uint8_t*)0x7fff001fed79 = t628;
    *(uint64_t*)0x7fff001fed78 = v3143;

    // 0x140fdd84f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t629;
    *(uint8_t*)0x7fff001fed66 = t630;
    *(uint8_t*)0x7fff001fed65 = t631;
    *(uint8_t*)0x7fff001fed64 = t632;
    *(uint8_t*)0x7fff001fed63 = t633;
    *(uint8_t*)0x7fff001fed62 = t634;
    *(uint8_t*)0x7fff001fed61 = t635;
    *(uint64_t*)0x7fff001fed60 = v3160;

    // 0x140fdd85e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t636;
    *(uint8_t*)0x7fff001fed6e = t637;
    *(uint8_t*)0x7fff001fed6d = t638;
    *(uint8_t*)0x7fff001fed6c = t639;
    *(uint8_t*)0x7fff001fed6b = t640;
    *(uint8_t*)0x7fff001fed6a = t641;
    *(uint8_t*)0x7fff001fed69 = t642;
    *(uint64_t*)0x7fff001fed68 = v3173;

    // 0x140fdd86d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t643;
    *(uint8_t*)0x7fff001fed5e = t644;
    *(uint8_t*)0x7fff001fed5d = t645;
    *(uint8_t*)0x7fff001fed5c = t646;
    *(uint8_t*)0x7fff001fed5b = t647;
    *(uint8_t*)0x7fff001fed5a = t648;
    *(uint8_t*)0x7fff001fed59 = t649;
    *(uint64_t*)0x7fff001fed58 = v3186;

    // 0x140fdd87c: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3199;

    // 0x140fdd88d: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fed3f = 0xb6;
    *(uint8_t*)0x7fff001fed3e = 0x18;
    *(uint8_t*)0x7fff001fed3d = 0x49;
    *(uint8_t*)0x7fff001fed3c = 0x7f;
    *(uint8_t*)0x7fff001fed3b = 0xf1;
    *(uint8_t*)0x7fff001fed3a = 0x4c;
    *(uint8_t*)0x7fff001fed39 = 0xca;
    *(uint64_t*)0x7fff001fed38 = v3109;

    // 0x140fdd8c9: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3276;

    // 0x140fdd908: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3340;

    // 0x140fdd936: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v2815;

    // 0x140fdd975: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3456;

    // 0x140fdda2d: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v3588;

    // 0x140fddaa8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfa5b531cdbbc3282;

    // 0x140fddb69: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140fddb7d: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4070;

    // 0x140fddb88: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4083;

    // 0x140fddba0: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v3887;

    // 0x140fddbd8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x10869e6578ea7cbe;

    // 0x140fddc0d: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4248;

    // 0x140fddc1b: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4277;

    // 0x140fddc23: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4295;

    // 0x140fddc44: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4336;

    // 0x140fddc52: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdbb1d484b497bd13;

    // 0x140fddc65: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdbb1d484b497bd14;

    // 0x140fddd57: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x140fddd72: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4687;

    // 0x140fddd83: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t650;
    *(uint8_t*)0x7fff001fee2f = t650;

    // 0x140fdddac: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4762;

    // 0x140fdddfa: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4868;

    // 0x140fddf5d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5306;

    // 0x140fddf69: mov esi, r13d
    *(bytes<0>*)<sym> = t651;

    // 0x140fddf6c: and esi, edi
    *(bytes<0>*)<sym> = t652;

    // 0x140fddf6e: mov ecx, r13d
    *(bytes<0>*)<sym> = t651;

    // 0x140fddf71: and ecx, 0x1415e8f
    *(bytes<0>*)<sym> = t653;

    // 0x140fddf77: add ecx, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x140fddf79: lea r14d, [r13 + 0x5415e8f]
    *(bytes<0>*)<sym> = t655;

    // 0x140fddf80: and r14d, edi
    *(bytes<0>*)<sym> = t656;

    // 0x140fddf83: neg ecx
    *(bytes<0>*)<sym> = t657;

    // 0x140fddf85: lea r10d, [rcx + r13]
    *(bytes<0>*)<sym> = t658;

    // 0x140fddf89: add r10d, 0x5415e8f
    *(bytes<0>*)<sym> = t659;

    // 0x140fddf90: and r10d, edi
    *(bytes<0>*)<sym> = t660;

    // 0x140fddf9a: mov edx, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x140fddf9c: and edx, edi
    *(bytes<0>*)<sym> = t662;

    // 0x140fddfa5: and r8d, 0x5ab3a99
    *(bytes<0>*)<sym> = t663;

    // 0x140fddfaf: cmp r10d, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x140fddfb6: cmp r14d, esi
    *(bytes<0>*)<sym> = t665;

    // 0x140fddfb9: adc ecx, 0x2d59d4c
    *(bytes<0>*)<sym> = t666;

    // 0x140fddfc1: sub esi, r8d
    *(bytes<0>*)<sym> = t667;

    // 0x140fddfc4: sub esi, r9d
    *(bytes<0>*)<sym> = t668;

    // 0x140fddfd1: and r14d, edi
    *(bytes<0>*)<sym> = t669;

    // 0x140fddfd4: and ecx, edi
    *(bytes<0>*)<sym> = t670;

    // 0x140fddfe4: and r10d, 0x366
    *(bytes<0>*)<sym> = t671;

    // 0x140fddfee: cmp r14d, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x140fddff5: add r8d, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x140fddff8: neg r8d
    *(bytes<0>*)<sym> = t674;

    // 0x140fddffe: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t675;

    // 0x140fde009: and r14d, r9d
    *(bytes<0>*)<sym> = t676;

    // 0x140fde00c: or r14d, r15d
    *(bytes<0>*)<sym> = t677;

    // 0x140fde00f: or r14d, r10d
    *(bytes<0>*)<sym> = t678;

    // 0x140fde012: cmp ecx, edx
    *(bytes<0>*)<sym> = t679;

    // 0x140fde026: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5643;

    // 0x140fde02e: sub edi, r14d
    *(bytes<0>*)<sym> = t680;

    // 0x140fde03e: add edi, 0x3b3
    *(bytes<0>*)<sym> = t681;

    // 0x140fde05d: mov qword ptr [rcx], rbx
    *(uint64_t*)0x7fff001fee40 = v5314;

    // 0x140fde060: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v5720;

    // 0x140fde0e8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5860;

    // 0x140fde118: mov qword ptr [rbx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t689;
    *(uint8_t*)0x7fff001fee76 = t690;
    *(uint8_t*)0x7fff001fee75 = t691;
    *(uint8_t*)0x7fff001fee74 = t692;
    *(uint8_t*)0x7fff001fee73 = t693;
    *(uint8_t*)0x7fff001fee72 = t694;
    *(uint8_t*)0x7fff001fee71 = t695;
    *(uint64_t*)0x7fff001fee70 = v5911;

    // 0x140fde144: movzx r14d, cl
    *(bytes<0>*)<sym> = t696;
    *(bytes<0>*)<sym> = t697;

    // 0x140fde152: mov qword ptr [rbx + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t698;
    *(uint8_t*)0x7fff001fee96 = t699;
    *(uint8_t*)0x7fff001fee95 = t700;
    *(uint8_t*)0x7fff001fee94 = t701;
    *(uint8_t*)0x7fff001fee93 = t702;
    *(uint8_t*)0x7fff001fee92 = t703;
    *(uint8_t*)0x7fff001fee91 = t704;
    *(uint64_t*)0x7fff001fee90 = v5988;

    // 0x140fde191: mov qword ptr [rbx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t705;
    *(uint8_t*)0x7fff001feece = t706;
    *(uint8_t*)0x7fff001feecd = t707;
    *(uint8_t*)0x7fff001feecc = t708;
    *(uint8_t*)0x7fff001feecb = t709;
    *(uint8_t*)0x7fff001feeca = t710;
    *(uint8_t*)0x7fff001feec9 = t711;
    *(uint64_t*)0x7fff001feec8 = v6054;

    // 0x140fde1b0: mov qword ptr [rbx + 0xa8], r10
    *(uint64_t*)0x7fff001feee8 = v6087;

    // 0x140fde1be: mov r10d, r14d
    *(bytes<0>*)<sym> = t712;

    // 0x140fde1d2: mov qword ptr [rbx + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t713;
    *(uint8_t*)0x7fff001fef36 = t714;
    *(uint8_t*)0x7fff001fef35 = t715;
    *(uint8_t*)0x7fff001fef34 = t716;
    *(uint8_t*)0x7fff001fef33 = t717;
    *(uint8_t*)0x7fff001fef32 = t718;
    *(uint8_t*)0x7fff001fef31 = t719;
    *(uint64_t*)0x7fff001fef30 = v6125;

    // 0x140fde1f1: mov qword ptr [rbx + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t720;
    *(uint8_t*)0x7fff001fef96 = t721;
    *(uint8_t*)0x7fff001fef95 = t722;
    *(uint8_t*)0x7fff001fef94 = t723;
    *(uint8_t*)0x7fff001fef93 = t724;
    *(uint8_t*)0x7fff001fef92 = t725;
    *(uint8_t*)0x7fff001fef91 = t726;
    *(uint64_t*)0x7fff001fef90 = v6160;

    // 0x140fde209: mov qword ptr [rbx + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t727;
    *(uint8_t*)0x7fff001fef9e = t728;
    *(uint8_t*)0x7fff001fef9d = t729;
    *(uint8_t*)0x7fff001fef9c = t730;
    *(uint8_t*)0x7fff001fef9b = t731;
    *(uint8_t*)0x7fff001fef9a = t732;
    *(uint8_t*)0x7fff001fef99 = t733;
    *(uint64_t*)0x7fff001fef98 = v6193;

    // 0x140fde224: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t734;
    *(uint8_t*)0x7fff001fefb6 = t735;
    *(uint8_t*)0x7fff001fefb5 = t736;
    *(uint8_t*)0x7fff001fefb4 = t737;
    *(uint8_t*)0x7fff001fefb3 = t738;
    *(uint8_t*)0x7fff001fefb2 = t739;
    *(uint8_t*)0x7fff001fefb1 = t740;
    *(uint64_t*)0x7fff001fefb0 = v6228;

    // 0x140fde243: mov qword ptr [rbx + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v6263;

    // 0x140fde25d: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6300;

    // 0x140fde27c: mov qword ptr [rbx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6331;

    // 0x140fdd6de: push rbp
    *(uint8_t*)0x7fff001fee37 = t741;
    *(uint8_t*)0x7fff001fee36 = t742;
    *(uint8_t*)0x7fff001fee35 = t743;
    *(uint8_t*)0x7fff001fee34 = t744;
    *(uint8_t*)0x7fff001fee33 = t745;
    *(uint8_t*)0x7fff001fee32 = t746;
    *(uint8_t*)0x7fff001fee31 = t747;
    *(uint64_t*)0x7fff001fee30 = v6458;

    // 0x140fdd723: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeacc25cfda21daea;

    // 0x140fdd739: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xd2;
    *(uint8_t*)0x7fff001fed56 = 0x42;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0xf1;
    *(uint8_t*)0x7fff001fed53 = 0x9c;
    *(uint8_t*)0x7fff001fed52 = 0x98;
    *(uint8_t*)0x7fff001fed51 = 0x70;
    *(uint64_t*)0x7fff001fed50 = v6485;

    // 0x140fdd772: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x95d9df51dc191b52;

    // 0x140fdd781: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v6599;

    // 0x140fdd79c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xd2;
    *(uint8_t*)0x7fff001fed4e = 0x41;
    *(uint8_t*)0x7fff001fed4d = 0x80;
    *(uint8_t*)0x7fff001fed4c = 0xf2;
    *(uint8_t*)0x7fff001fed4b = 0x9c;
    *(uint8_t*)0x7fff001fed4a = 0x78;
    *(uint8_t*)0x7fff001fed49 = 0x80;
    *(uint64_t*)0x7fff001fed48 = v6628;

    // 0x140fdd7bd: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6597;

    // 0x140fdd80b: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0xee;
    *(uint8_t*)0x7fff001fedd6 = 0x8e;
    *(uint8_t*)0x7fff001fedd5 = 0x77;
    *(uint8_t*)0x7fff001fedd4 = 0x3c;
    *(uint8_t*)0x7fff001fedd3 = 0x60;
    *(uint8_t*)0x7fff001fedd2 = 0x28;
    *(uint8_t*)0x7fff001fedd1 = 0xa8;
    *(uint64_t*)0x7fff001fedd0 = v6772;

    // 0x140fdd81b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t748;
    *(uint8_t*)0x7fff001fee0e = t749;
    *(uint8_t*)0x7fff001fee0d = t750;
    *(uint8_t*)0x7fff001fee0c = t751;
    *(uint8_t*)0x7fff001fee0b = t752;
    *(uint8_t*)0x7fff001fee0a = t753;
    *(uint8_t*)0x7fff001fee09 = t754;
    *(uint64_t*)0x7fff001fee08 = v6797;

    // 0x140fdd824: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t755;
    *(uint8_t*)0x7fff001fed96 = t756;
    *(uint8_t*)0x7fff001fed95 = t757;
    *(uint8_t*)0x7fff001fed94 = t758;
    *(uint8_t*)0x7fff001fed93 = t759;
    *(uint8_t*)0x7fff001fed92 = t760;
    *(uint8_t*)0x7fff001fed91 = t761;
    *(uint64_t*)0x7fff001fed90 = v6810;

    // 0x140fdd830: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t762;
    *(uint8_t*)0x7fff001fed7e = t763;
    *(uint8_t*)0x7fff001fed7d = t764;
    *(uint8_t*)0x7fff001fed7c = t765;
    *(uint8_t*)0x7fff001fed7b = t766;
    *(uint8_t*)0x7fff001fed7a = t767;
    *(uint8_t*)0x7fff001fed79 = t768;
    *(uint64_t*)0x7fff001fed78 = v6823;

    // 0x140fdd84f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t769;
    *(uint8_t*)0x7fff001fed66 = t770;
    *(uint8_t*)0x7fff001fed65 = t771;
    *(uint8_t*)0x7fff001fed64 = t772;
    *(uint8_t*)0x7fff001fed63 = t773;
    *(uint8_t*)0x7fff001fed62 = t774;
    *(uint8_t*)0x7fff001fed61 = t775;
    *(uint64_t*)0x7fff001fed60 = v6840;

    // 0x140fdd85e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t776;
    *(uint8_t*)0x7fff001fed6e = t777;
    *(uint8_t*)0x7fff001fed6d = t778;
    *(uint8_t*)0x7fff001fed6c = t779;
    *(uint8_t*)0x7fff001fed6b = t780;
    *(uint8_t*)0x7fff001fed6a = t781;
    *(uint8_t*)0x7fff001fed69 = t782;
    *(uint64_t*)0x7fff001fed68 = v6853;

    // 0x140fdd86d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t783;
    *(uint8_t*)0x7fff001fed5e = t784;
    *(uint8_t*)0x7fff001fed5d = t785;
    *(uint8_t*)0x7fff001fed5c = t786;
    *(uint8_t*)0x7fff001fed5b = t787;
    *(uint8_t*)0x7fff001fed5a = t788;
    *(uint8_t*)0x7fff001fed59 = t789;
    *(uint64_t*)0x7fff001fed58 = v6866;

    // 0x140fdd87c: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xa9;
    *(uint8_t*)0x7fff001fed86 = 0x91;
    *(uint8_t*)0x7fff001fed85 = 0xf9;
    *(uint8_t*)0x7fff001fed84 = 0xe;
    *(uint8_t*)0x7fff001fed83 = 0x85;
    *(uint8_t*)0x7fff001fed82 = 0x46;
    *(uint8_t*)0x7fff001fed81 = 0x9f;
    *(uint64_t*)0x7fff001fed80 = v6879;

    // 0x140fdd88d: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001ff078 = v6789;

    // 0x140fdd8c9: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6956;

    // 0x140fdd908: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7020;

    // 0x140fdd936: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v6495;

    // 0x140fdd975: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7136;

    // 0x140fdda2d: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7268;

    // 0x140fddaa8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa17cfc299f04333c;

    // 0x140fddb69: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v6448;

    // 0x140fddb7d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7750;

    // 0x140fddb88: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7763;

    // 0x140fddba0: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t790;
    *(uint8_t*)0x7fff001fedae = t791;
    *(uint8_t*)0x7fff001fedad = t792;
    *(uint8_t*)0x7fff001fedac = t793;
    *(uint8_t*)0x7fff001fedab = t794;
    *(uint8_t*)0x7fff001fedaa = t795;
    *(uint8_t*)0x7fff001feda9 = t796;
    *(uint64_t*)0x7fff001feda8 = v7567;

    // 0x140fddbd8: cmp r8, rax
    *(bytes<0>*)<sym> = t797;

    // 0x140fddc0d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7928;

    // 0x140fddc1b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t798;
    *(uint8_t*)0x7fff001fedce = t799;
    *(uint8_t*)0x7fff001fedcd = t800;
    *(uint8_t*)0x7fff001fedcc = t801;
    *(uint8_t*)0x7fff001fedcb = t802;
    *(uint8_t*)0x7fff001fedca = t803;
    *(uint8_t*)0x7fff001fedc9 = t804;
    *(uint64_t*)0x7fff001fedc8 = v7957;

    // 0x140fddc23: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7975;

    // 0x140fddc44: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8016;

    // 0x140fddc52: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa58a6f04c2dc7b57;

    // 0x140fddc65: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa58a6f04c2dc7b58;

    // 0x140fddd57: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x2b;
    *(uint8_t*)0x7fff001fedee = 0x16;
    *(uint8_t*)0x7fff001feded = 0xae;
    *(uint8_t*)0x7fff001fedec = 0xce;
    *(uint8_t*)0x7fff001fedeb = 0xa0;
    *(uint8_t*)0x7fff001fedea = 0x83;
    *(uint8_t*)0x7fff001fede9 = 0x4f;
    *(uint64_t*)0x7fff001fede8 = v6734;

    // 0x140fddd72: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8367;

    // 0x140fddd83: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t805;
    *(uint8_t*)0x7fff001fee2f = t805;

    // 0x140fdddac: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8442;

    // 0x140fdddfa: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8548;

    // 0x140fddf5d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8986;

    // 0x140fddf69: mov esi, r13d
    *(bytes<0>*)<sym> = t806;

    // 0x140fddf6c: and esi, edi
    *(bytes<0>*)<sym> = t807;

    // 0x140fddf6e: mov ecx, r13d
    *(bytes<0>*)<sym> = t806;

    // 0x140fddf71: and ecx, 0x1415e8f
    *(bytes<0>*)<sym> = t808;

    // 0x140fddf77: add ecx, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x140fddf79: lea r14d, [r13 + 0x5415e8f]
    *(bytes<0>*)<sym> = t810;

    // 0x140fddf80: and r14d, edi
    *(bytes<0>*)<sym> = t811;

    // 0x140fddf83: neg ecx
    *(bytes<0>*)<sym> = t812;

    // 0x140fddf85: lea r10d, [rcx + r13]
    *(bytes<0>*)<sym> = t813;

    // 0x140fddf89: add r10d, 0x5415e8f
    *(bytes<0>*)<sym> = t814;

    // 0x140fddf90: and r10d, edi
    *(bytes<0>*)<sym> = t815;

    // 0x140fddf9a: mov edx, ecx
    *(bytes<0>*)<sym> = t816;

    // 0x140fddf9c: and edx, edi
    *(bytes<0>*)<sym> = t817;

    // 0x140fddfa5: and r8d, 0x5ab3a99
    *(bytes<0>*)<sym> = t818;

    // 0x140fddfaf: cmp r10d, r14d
    *(bytes<0>*)<sym> = t819;

    // 0x140fddfb6: cmp r14d, esi
    *(bytes<0>*)<sym> = t820;

    // 0x140fddfb9: adc ecx, 0x2d59d4c
    *(bytes<0>*)<sym> = t821;

    // 0x140fddfc1: sub esi, r8d
    *(bytes<0>*)<sym> = t822;

    // 0x140fddfc4: sub esi, r9d
    *(bytes<0>*)<sym> = t823;

    // 0x140fddfd1: and r14d, edi
    *(bytes<0>*)<sym> = t824;

    // 0x140fddfd4: and ecx, edi
    *(bytes<0>*)<sym> = t825;

    // 0x140fddfe4: and r10d, 0x366
    *(bytes<0>*)<sym> = t826;

    // 0x140fddfee: cmp r14d, ecx
    *(bytes<0>*)<sym> = t827;

    // 0x140fddff5: add r8d, r9d
    *(bytes<0>*)<sym> = t828;

    // 0x140fddff8: neg r8d
    *(bytes<0>*)<sym> = t829;

    // 0x140fddffe: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t830;

    // 0x140fde009: and r14d, r9d
    *(bytes<0>*)<sym> = t831;

    // 0x140fde00c: or r14d, r15d
    *(bytes<0>*)<sym> = t832;

    // 0x140fde00f: or r14d, r10d
    *(bytes<0>*)<sym> = t833;

    // 0x140fde012: cmp ecx, edx
    *(bytes<0>*)<sym> = t834;

    // 0x140fde026: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9323;

    // 0x140fde02e: sub edi, r14d
    *(bytes<0>*)<sym> = t835;

    // 0x140fde03e: add edi, 0x3b3
    *(bytes<0>*)<sym> = t836;

    // 0x140fde05d: mov qword ptr [rcx], rbx
    *(uint64_t*)0x7fff001fee40 = v8994;

    // 0x140fde060: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t837;
    *(uint8_t*)0x7fff001fee4e = t838;
    *(uint8_t*)0x7fff001fee4d = t839;
    *(uint8_t*)0x7fff001fee4c = t840;
    *(uint8_t*)0x7fff001fee4b = t841;
    *(uint8_t*)0x7fff001fee4a = t842;
    *(uint8_t*)0x7fff001fee49 = t843;
    *(uint64_t*)0x7fff001fee48 = v9400;

    // 0x140fde0e8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9540;

    // 0x140fde118: mov qword ptr [rbx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t844;
    *(uint8_t*)0x7fff001fee76 = t845;
    *(uint8_t*)0x7fff001fee75 = t846;
    *(uint8_t*)0x7fff001fee74 = t847;
    *(uint8_t*)0x7fff001fee73 = t848;
    *(uint8_t*)0x7fff001fee72 = t849;
    *(uint8_t*)0x7fff001fee71 = t850;
    *(uint64_t*)0x7fff001fee70 = v9591;

    // 0x140fde144: movzx r14d, cl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x140fde152: mov qword ptr [rbx + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t853;
    *(uint8_t*)0x7fff001fee96 = t854;
    *(uint8_t*)0x7fff001fee95 = t855;
    *(uint8_t*)0x7fff001fee94 = t856;
    *(uint8_t*)0x7fff001fee93 = t857;
    *(uint8_t*)0x7fff001fee92 = t858;
    *(uint8_t*)0x7fff001fee91 = t859;
    *(uint64_t*)0x7fff001fee90 = v9668;

    // 0x140fde191: mov qword ptr [rbx + 0x88], r13
    *(uint64_t*)0x7fff001feec8 = v9734;

    // 0x140fde1b0: mov qword ptr [rbx + 0xa8], r10
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9767;

    // 0x140fde1be: mov r10d, r14d
    *(bytes<0>*)<sym> = t860;

    // 0x140fde1d2: mov qword ptr [rbx + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t861;
    *(uint8_t*)0x7fff001fef36 = t862;
    *(uint8_t*)0x7fff001fef35 = t863;
    *(uint8_t*)0x7fff001fef34 = t864;
    *(uint8_t*)0x7fff001fef33 = t865;
    *(uint8_t*)0x7fff001fef32 = t866;
    *(uint8_t*)0x7fff001fef31 = t867;
    *(uint64_t*)0x7fff001fef30 = v9805;

    // 0x140fde1f1: mov qword ptr [rbx + 0x150], r10
    *(uint64_t*)0x7fff001fef90 = v9840;

    // 0x140fde209: mov qword ptr [rbx + 0x158], r14
    *(uint64_t*)0x7fff001fef98 = v9873;

    // 0x140fde224: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t868;
    *(uint8_t*)0x7fff001fefb6 = t869;
    *(uint8_t*)0x7fff001fefb5 = t870;
    *(uint8_t*)0x7fff001fefb4 = t871;
    *(uint8_t*)0x7fff001fefb3 = t872;
    *(uint8_t*)0x7fff001fefb2 = t873;
    *(uint8_t*)0x7fff001fefb1 = t874;
    *(uint64_t*)0x7fff001fefb0 = v9908;

    // 0x140fde243: mov qword ptr [rbx + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v9943;

    // 0x140fde25d: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9980;

    // 0x140fde27c: mov qword ptr [rbx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10011;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10142;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t875;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2644;
    *(uint8_t*)0x7fff001ff086 = v2645;
    *(uint8_t*)0x7fff001ff085 = v2646;
    *(uint8_t*)0x7fff001ff084 = v2647;
    *(uint8_t*)0x7fff001ff083 = v2648;
    *(uint8_t*)0x7fff001ff082 = v2649;
    *(uint8_t*)0x7fff001ff081 = v2650;
    *(uint8_t*)0x7fff001ff080 = v2651;
    *(uint8_t*)0x7fff001ff07f = v9917;
    *(uint8_t*)0x7fff001ff07e = v9918;
    *(uint8_t*)0x7fff001ff07d = v9919;
    *(uint8_t*)0x7fff001ff07c = v9920;
    *(uint8_t*)0x7fff001ff07b = v9921;
    *(uint8_t*)0x7fff001ff07a = v9922;
    *(uint8_t*)0x7fff001ff079 = v9923;
    *(uint128_t*)0x7fff001ff078 = v10228;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t876;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2535;
    *(uint8_t*)0x7fff001ff036 = v2536;
    *(uint8_t*)0x7fff001ff035 = v2537;
    *(uint8_t*)0x7fff001ff034 = v2538;
    *(uint8_t*)0x7fff001ff033 = v2539;
    *(uint8_t*)0x7fff001ff032 = v2540;
    *(uint8_t*)0x7fff001ff031 = v2541;
    *(uint8_t*)0x7fff001ff030 = v2542;
    *(uint8_t*)0x7fff001ff02f = v2524;
    *(uint8_t*)0x7fff001ff02e = v2525;
    *(uint8_t*)0x7fff001ff02d = v2526;
    *(uint8_t*)0x7fff001ff02c = v2527;
    *(uint8_t*)0x7fff001ff02b = v2528;
    *(uint8_t*)0x7fff001ff02a = v2529;
    *(uint8_t*)0x7fff001ff029 = v2530;
    *(uint128_t*)0x7fff001ff028 = v10379;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t877;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2494;
    *(uint8_t*)0x7fff001ff016 = v2495;
    *(uint8_t*)0x7fff001ff015 = v2496;
    *(uint8_t*)0x7fff001ff014 = v2497;
    *(uint8_t*)0x7fff001ff013 = v2498;
    *(uint8_t*)0x7fff001ff012 = v2499;
    *(uint8_t*)0x7fff001ff011 = v2500;
    *(uint8_t*)0x7fff001ff010 = v2501;
    *(uint8_t*)0x7fff001ff00f = v2483;
    *(uint8_t*)0x7fff001ff00e = v2484;
    *(uint8_t*)0x7fff001ff00d = v2485;
    *(uint8_t*)0x7fff001ff00c = v2486;
    *(uint8_t*)0x7fff001ff00b = v2487;
    *(uint8_t*)0x7fff001ff00a = v2488;
    *(uint8_t*)0x7fff001ff009 = v2489;
    *(uint128_t*)0x7fff001ff008 = v10440;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t878;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2472;
    *(uint8_t*)0x7fff001ff006 = v2473;
    *(uint8_t*)0x7fff001ff005 = v2474;
    *(uint8_t*)0x7fff001ff004 = v2475;
    *(uint8_t*)0x7fff001ff003 = v2476;
    *(uint8_t*)0x7fff001ff002 = v2477;
    *(uint8_t*)0x7fff001ff001 = v2478;
    *(uint8_t*)0x7fff001ff000 = v2479;
    *(uint8_t*)0x7fff001fefff = v9814;
    *(uint8_t*)0x7fff001feffe = v9815;
    *(uint8_t*)0x7fff001feffd = v9816;
    *(uint8_t*)0x7fff001feffc = v9817;
    *(uint8_t*)0x7fff001feffb = v9818;
    *(uint8_t*)0x7fff001feffa = v9819;
    *(uint8_t*)0x7fff001feff9 = v9820;
    *(uint128_t*)0x7fff001feff8 = v10471;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t879;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2450;
    *(uint8_t*)0x7fff001feff6 = v2451;
    *(uint8_t*)0x7fff001feff5 = v2452;
    *(uint8_t*)0x7fff001feff4 = v2453;
    *(uint8_t*)0x7fff001feff3 = v2454;
    *(uint8_t*)0x7fff001feff2 = v2455;
    *(uint8_t*)0x7fff001feff1 = v2456;
    *(uint8_t*)0x7fff001feff0 = v2457;
    *(uint8_t*)0x7fff001fefef = v2431;
    *(uint8_t*)0x7fff001fefee = v2432;
    *(uint8_t*)0x7fff001fefed = v2433;
    *(uint8_t*)0x7fff001fefec = v2434;
    *(uint8_t*)0x7fff001fefeb = v2435;
    *(uint8_t*)0x7fff001fefea = v2436;
    *(uint8_t*)0x7fff001fefe9 = v2437;
    *(uint128_t*)0x7fff001fefe8 = v10502;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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
    *(uint8_t*)0x7fff001fefcc = 0x1;
    *(uint8_t*)0x7fff001fefcb = 0x40;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x3d;
    *(uint128_t*)0x7fff001fefc8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x2;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t880;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2184;
    *(uint8_t*)0x7fff001fef66 = v2185;
    *(uint8_t*)0x7fff001fef65 = v2186;
    *(uint8_t*)0x7fff001fef64 = v2187;
    *(uint8_t*)0x7fff001fef63 = v2188;
    *(uint8_t*)0x7fff001fef62 = v2189;
    *(uint8_t*)0x7fff001fef61 = v2190;
    *(uint8_t*)0x7fff001fef5f = v9677;
    *(uint8_t*)0x7fff001fef5e = v9678;
    *(uint8_t*)0x7fff001fef5d = v9679;
    *(uint8_t*)0x7fff001fef5c = v9680;
    *(uint8_t*)0x7fff001fef5b = v9681;
    *(uint8_t*)0x7fff001fef5a = v9682;
    *(uint8_t*)0x7fff001fef59 = v9683;
    *(uint128_t*)0x7fff001fef58 = v10773;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x60;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x4;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t881;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2143;
    *(uint8_t*)0x7fff001fef46 = v2144;
    *(uint8_t*)0x7fff001fef45 = v2145;
    *(uint8_t*)0x7fff001fef44 = v2146;
    *(uint8_t*)0x7fff001fef43 = v2147;
    *(uint8_t*)0x7fff001fef42 = v2148;
    *(uint8_t*)0x7fff001fef41 = v2149;
    *(uint8_t*)0x7fff001fef3f = v9600;
    *(uint8_t*)0x7fff001fef3e = v9601;
    *(uint8_t*)0x7fff001fef3d = v9602;
    *(uint8_t*)0x7fff001fef3c = v9603;
    *(uint8_t*)0x7fff001fef3b = v9604;
    *(uint8_t*)0x7fff001fef3a = v9605;
    *(uint8_t*)0x7fff001fef39 = v9606;
    *(uint128_t*)0x7fff001fef38 = v10834;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t882;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v9422;
    *(uint8_t*)0x7fff001fef16 = v9423;
    *(uint8_t*)0x7fff001fef15 = v9424;
    *(uint8_t*)0x7fff001fef14 = v9425;
    *(uint8_t*)0x7fff001fef13 = v9426;
    *(uint8_t*)0x7fff001fef12 = v9427;
    *(uint8_t*)0x7fff001fef11 = v9428;
    *(uint8_t*)0x7fff001fef0f = v9411;
    *(uint8_t*)0x7fff001fef0e = v9412;
    *(uint8_t*)0x7fff001fef0d = v9413;
    *(uint8_t*)0x7fff001fef0c = v9414;
    *(uint8_t*)0x7fff001fef0b = v9415;
    *(uint8_t*)0x7fff001fef0a = v9416;
    *(uint8_t*)0x7fff001fef09 = v9417;
    *(uint128_t*)0x7fff001fef08 = v10925;

    // 0x1412a2f6d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef08 = v10980;

    // 0x1412a2f7e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff0a8 = v11001;

    // 0x140fdd6de: push rbp
    *(uint8_t*)0x7fff001feef7 = t883;
    *(uint8_t*)0x7fff001feef6 = t884;
    *(uint8_t*)0x7fff001feef5 = t885;
    *(uint8_t*)0x7fff001feef4 = t886;
    *(uint8_t*)0x7fff001feef3 = t887;
    *(uint8_t*)0x7fff001feef2 = t888;
    *(uint8_t*)0x7fff001feef1 = t889;
    *(uint64_t*)0x7fff001feef0 = v10138;

    // 0x140fdd723: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4e5a8dbc94a5ed1c;

    // 0x140fdd739: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v11062;

    // 0x140fdd772: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xf968473e969d2d84;

    // 0x140fdd781: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v11176;

    // 0x140fdd79c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fee0f = 0x8c;
    *(uint8_t*)0x7fff001fee0e = 0x8d;
    *(uint8_t*)0x7fff001fee0d = 0xcb;
    *(uint8_t*)0x7fff001fee0c = 0x5a;
    *(uint8_t*)0x7fff001fee0b = 0xb3;
    *(uint8_t*)0x7fff001fee0a = 0x1c;
    *(uint8_t*)0x7fff001fee09 = 0x80;
    *(uint64_t*)0x7fff001fee08 = v11205;

    // 0x140fdd7bd: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v11174;

    // 0x140fdd80b: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fee97 = 0xee;
    *(uint8_t*)0x7fff001fee96 = 0x8e;
    *(uint8_t*)0x7fff001fee95 = 0x77;
    *(uint8_t*)0x7fff001fee94 = 0x3c;
    *(uint8_t*)0x7fff001fee93 = 0x60;
    *(uint8_t*)0x7fff001fee92 = 0x28;
    *(uint8_t*)0x7fff001fee91 = 0xa8;
    *(uint64_t*)0x7fff001fee90 = v11349;

    // 0x140fdd81b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001feecf = t890;
    *(uint8_t*)0x7fff001feece = t891;
    *(uint8_t*)0x7fff001feecd = t892;
    *(uint8_t*)0x7fff001feecc = t893;
    *(uint8_t*)0x7fff001feecb = t894;
    *(uint8_t*)0x7fff001feeca = t895;
    *(uint8_t*)0x7fff001feec9 = t896;
    *(uint64_t*)0x7fff001feec8 = v11374;

    // 0x140fdd824: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fee57 = t897;
    *(uint8_t*)0x7fff001fee56 = t898;
    *(uint8_t*)0x7fff001fee55 = t899;
    *(uint8_t*)0x7fff001fee54 = t900;
    *(uint8_t*)0x7fff001fee53 = t901;
    *(uint8_t*)0x7fff001fee52 = t902;
    *(uint8_t*)0x7fff001fee51 = t903;
    *(uint64_t*)0x7fff001fee50 = v11387;

    // 0x140fdd830: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fee3f = t904;
    *(uint8_t*)0x7fff001fee3e = t905;
    *(uint8_t*)0x7fff001fee3d = t906;
    *(uint8_t*)0x7fff001fee3c = t907;
    *(uint8_t*)0x7fff001fee3b = t908;
    *(uint8_t*)0x7fff001fee3a = t909;
    *(uint8_t*)0x7fff001fee39 = t910;
    *(uint64_t*)0x7fff001fee38 = v11400;

    // 0x140fdd84f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11417;

    // 0x140fdd85e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11430;

    // 0x140fdd86d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fee1f = t911;
    *(uint8_t*)0x7fff001fee1e = t912;
    *(uint8_t*)0x7fff001fee1d = t913;
    *(uint8_t*)0x7fff001fee1c = t914;
    *(uint8_t*)0x7fff001fee1b = t915;
    *(uint8_t*)0x7fff001fee1a = t916;
    *(uint8_t*)0x7fff001fee19 = t917;
    *(uint64_t*)0x7fff001fee18 = v11443;

    // 0x140fdd87c: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v11456;

    // 0x140fdd88d: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fedff = 0x5d;
    *(uint8_t*)0x7fff001fedfe = 0xb1;
    *(uint8_t*)0x7fff001fedfd = 0x48;
    *(uint8_t*)0x7fff001fedfc = 0x6c;
    *(uint8_t*)0x7fff001fedfb = 0xa8;
    *(uint8_t*)0x7fff001fedfa = 0x83;
    *(uint8_t*)0x7fff001fedf9 = 0xd9;
    *(uint64_t*)0x7fff001fedf8 = v11366;

    // 0x140fdd8c9: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fee37 = 0x5d;
    *(uint8_t*)0x7fff001fee36 = 0xb1;
    *(uint8_t*)0x7fff001fee35 = 0x48;
    *(uint8_t*)0x7fff001fee34 = 0x6c;
    *(uint8_t*)0x7fff001fee33 = 0xa8;
    *(uint8_t*)0x7fff001fee32 = 0x83;
    *(uint8_t*)0x7fff001fee31 = 0xd9;
    *(uint64_t*)0x7fff001fee30 = v11533;

    // 0x140fdd908: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x5d;
    *(uint8_t*)0x7fff001fee4e = 0xb1;
    *(uint8_t*)0x7fff001fee4d = 0x48;
    *(uint8_t*)0x7fff001fee4c = 0x6c;
    *(uint8_t*)0x7fff001fee4b = 0xa8;
    *(uint8_t*)0x7fff001fee4a = 0x83;
    *(uint8_t*)0x7fff001fee49 = 0xd9;
    *(uint64_t*)0x7fff001fee48 = v11597;

    // 0x140fdd936: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fee5f = 0x73;
    *(uint8_t*)0x7fff001fee5e = 0x72;
    *(uint8_t*)0x7fff001fee5d = 0xb4;
    *(uint8_t*)0x7fff001fee5c = 0xa4;
    *(uint8_t*)0x7fff001fee5b = 0x4d;
    *(uint8_t*)0x7fff001fee5a = 0x3;
    *(uint8_t*)0x7fff001fee59 = 0x70;
    *(uint64_t*)0x7fff001fee58 = v11072;

    // 0x140fdd975: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001feee0 = v11713;

    // 0x140fdda2d: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001fee67 = 0x5d;
    *(uint8_t*)0x7fff001fee66 = 0xb1;
    *(uint8_t*)0x7fff001fee65 = 0x48;
    *(uint8_t*)0x7fff001fee64 = 0x6c;
    *(uint8_t*)0x7fff001fee63 = 0xa8;
    *(uint8_t*)0x7fff001fee62 = 0x83;
    *(uint8_t*)0x7fff001fee61 = 0xd9;
    *(uint64_t*)0x7fff001fee60 = v11845;

    // 0x140fddaa8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x948ea4c8bd995e52;

    // 0x140fddb69: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x7f;
    *(uint8_t*)0x7fff001fee9c = 0xff;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x1f;
    *(uint8_t*)0x7fff001fee99 = 0xef;
    *(uint64_t*)0x7fff001fee98 = v10957;

    // 0x140fddb7d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v12327;

    // 0x140fddb88: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001feed8 = v12340;

    // 0x140fddba0: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fee6f = v10483;
    *(uint8_t*)0x7fff001fee6e = v10484;
    *(uint8_t*)0x7fff001fee6d = v10485;
    *(uint8_t*)0x7fff001fee6c = v10486;
    *(uint8_t*)0x7fff001fee6b = v10487;
    *(uint8_t*)0x7fff001fee6a = v10488;
    *(uint8_t*)0x7fff001fee69 = v10489;
    *(uint64_t*)0x7fff001fee68 = v12144;

    // 0x140fddbd8: cmp r8, rax
    *(bytes<0>*)<sym> = t918;

    // 0x140fddc06: movzx ecx, sil
    *(bytes<0>*)<sym> = t919;
    *(bytes<0>*)<sym> = t920;

    // 0x140fddc0a: and r8d, ecx
    *(bytes<0>*)<sym> = t921;

    // 0x140fddc0d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fee87 = t922;
    *(uint8_t*)0x7fff001fee86 = t923;
    *(uint8_t*)0x7fff001fee85 = t924;
    *(uint8_t*)0x7fff001fee84 = t925;
    *(uint8_t*)0x7fff001fee83 = t926;
    *(uint8_t*)0x7fff001fee82 = t927;
    *(uint8_t*)0x7fff001fee81 = t928;
    *(uint64_t*)0x7fff001fee80 = v12508;

    // 0x140fddc1b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fee8f = t929;
    *(uint8_t*)0x7fff001fee8e = t930;
    *(uint8_t*)0x7fff001fee8d = t931;
    *(uint8_t*)0x7fff001fee8c = t932;
    *(uint8_t*)0x7fff001fee8b = t933;
    *(uint8_t*)0x7fff001fee8a = t934;
    *(uint8_t*)0x7fff001fee89 = t935;
    *(uint64_t*)0x7fff001fee88 = v12537;

    // 0x140fddc23: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001feec7 = 0xee;
    *(uint8_t*)0x7fff001feec6 = 0x8e;
    *(uint8_t*)0x7fff001feec5 = 0x77;
    *(uint8_t*)0x7fff001feec4 = 0x3c;
    *(uint8_t*)0x7fff001feec3 = 0x60;
    *(uint8_t*)0x7fff001feec2 = 0x28;
    *(uint8_t*)0x7fff001feec1 = 0xa8;
    *(uint64_t*)0x7fff001feec0 = v12555;

    // 0x140fddc44: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001feeb7 = t936;
    *(uint8_t*)0x7fff001feeb6 = t937;
    *(uint8_t*)0x7fff001feeb5 = t938;
    *(uint8_t*)0x7fff001feeb4 = t939;
    *(uint8_t*)0x7fff001feeb3 = t940;
    *(uint8_t*)0x7fff001feeb2 = t941;
    *(uint8_t*)0x7fff001feeb1 = t942;
    *(uint64_t*)0x7fff001feeb0 = v12596;

    // 0x140fddc52: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x918d6f17d608d89;

    // 0x140fddc55: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001feeee = 0x0;

    // 0x140fddc65: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x918d6f17d608d8a;

    // 0x140fddd57: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001feeaf = 0x8e;
    *(uint8_t*)0x7fff001feeae = 0xa5;
    *(uint8_t*)0x7fff001feead = 0x16;
    *(uint8_t*)0x7fff001feeac = 0xbb;
    *(uint8_t*)0x7fff001feeab = 0x5b;
    *(uint8_t*)0x7fff001feeaa = 0x7;
    *(uint8_t*)0x7fff001feea9 = 0x61;
    *(uint64_t*)0x7fff001feea8 = v11311;

    // 0x140fddd72: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001feed0 = v12947;

    // 0x140fddd83: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001feeef = t943;
    *(uint8_t*)0x7fff001feeef = t943;

    // 0x140fddda9: and r11d, edi
    *(bytes<0>*)<sym> = t944;

    // 0x140fdddac: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001feea7 = t945;
    *(uint8_t*)0x7fff001feea6 = t946;
    *(uint8_t*)0x7fff001feea5 = t947;
    *(uint8_t*)0x7fff001feea4 = t948;
    *(uint8_t*)0x7fff001feea3 = t949;
    *(uint8_t*)0x7fff001feea2 = t950;
    *(uint8_t*)0x7fff001feea1 = t951;
    *(uint64_t*)0x7fff001feea0 = v13023;

    // 0x140fdddfa: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001feebf = t952;
    *(uint8_t*)0x7fff001feebe = t953;
    *(uint8_t*)0x7fff001feebd = t954;
    *(uint8_t*)0x7fff001feebc = t955;
    *(uint8_t*)0x7fff001feebb = t956;
    *(uint8_t*)0x7fff001feeba = t957;
    *(uint8_t*)0x7fff001feeb9 = t958;
    *(uint64_t*)0x7fff001feeb8 = v13129;

    // 0x140fddf5d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001feedf = t959;
    *(uint8_t*)0x7fff001feede = t960;
    *(uint8_t*)0x7fff001feedd = t961;
    *(uint8_t*)0x7fff001feedc = t962;
    *(uint8_t*)0x7fff001feedb = t963;
    *(uint8_t*)0x7fff001feeda = t964;
    *(uint8_t*)0x7fff001feed9 = t965;
    *(uint64_t*)0x7fff001feed8 = v13567;

    // 0x140fddfaf: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fddfb6: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x5415e8f;

    // 0x140fddfee: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fddffe: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fde012: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x2d59d4c;

    // 0x140fde026: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feee7 = 0x5d;
    *(uint8_t*)0x7fff001feee6 = 0xb1;
    *(uint8_t*)0x7fff001feee5 = 0x48;
    *(uint8_t*)0x7fff001feee4 = 0x6c;
    *(uint8_t*)0x7fff001feee3 = 0xa8;
    *(uint8_t*)0x7fff001feee2 = 0x83;
    *(uint8_t*)0x7fff001feee1 = 0xd9;
    *(uint64_t*)0x7fff001feee0 = v13879;

    // 0x140fde05d: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fef0f = t966;
    *(uint8_t*)0x7fff001fef0e = t967;
    *(uint8_t*)0x7fff001fef0d = t968;
    *(uint8_t*)0x7fff001fef0c = t969;
    *(uint8_t*)0x7fff001fef0b = t970;
    *(uint8_t*)0x7fff001fef0a = t971;
    *(uint8_t*)0x7fff001fef09 = t972;
    *(uint64_t*)0x7fff001fef08 = v13575;

    // 0x140fde060: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fef17 = t973;
    *(uint8_t*)0x7fff001fef16 = t974;
    *(uint8_t*)0x7fff001fef15 = t975;
    *(uint8_t*)0x7fff001fef14 = t976;
    *(uint8_t*)0x7fff001fef13 = t977;
    *(uint8_t*)0x7fff001fef12 = t978;
    *(uint8_t*)0x7fff001fef11 = t979;
    *(uint64_t*)0x7fff001fef10 = v13954;

    // 0x140fde0e8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feed7 = t980;
    *(uint8_t*)0x7fff001feed6 = t981;
    *(uint8_t*)0x7fff001feed5 = t982;
    *(uint8_t*)0x7fff001feed4 = t983;
    *(uint8_t*)0x7fff001feed3 = t984;
    *(uint8_t*)0x7fff001feed2 = t985;
    *(uint8_t*)0x7fff001feed1 = t986;
    *(uint64_t*)0x7fff001feed0 = v14094;

    // 0x140fde118: mov qword ptr [rbx + 0x30], r15
    *(uint8_t*)0x7fff001fef3f = t987;
    *(uint8_t*)0x7fff001fef3e = t988;
    *(uint8_t*)0x7fff001fef3d = t989;
    *(uint8_t*)0x7fff001fef3c = t990;
    *(uint8_t*)0x7fff001fef3b = t991;
    *(uint8_t*)0x7fff001fef3a = t992;
    *(uint8_t*)0x7fff001fef39 = t993;
    *(uint64_t*)0x7fff001fef38 = v14145;

    // 0x140fde144: movzx r14d, cl
    *(bytes<0>*)<sym> = t994;
    *(bytes<0>*)<sym> = t995;

    // 0x140fde152: mov qword ptr [rbx + 0x50], r14
    *(uint8_t*)0x7fff001fef5f = t996;
    *(uint8_t*)0x7fff001fef5e = t997;
    *(uint8_t*)0x7fff001fef5d = t998;
    *(uint8_t*)0x7fff001fef5c = t999;
    *(uint8_t*)0x7fff001fef5b = t1000;
    *(uint8_t*)0x7fff001fef5a = t1001;
    *(uint8_t*)0x7fff001fef59 = t1002;
    *(uint64_t*)0x7fff001fef58 = v14222;

    // 0x140fde191: mov qword ptr [rbx + 0x88], r13
    *(uint8_t*)0x7fff001fef97 = t1003;
    *(uint8_t*)0x7fff001fef96 = t1004;
    *(uint8_t*)0x7fff001fef95 = t1005;
    *(uint8_t*)0x7fff001fef94 = t1006;
    *(uint8_t*)0x7fff001fef93 = t1007;
    *(uint8_t*)0x7fff001fef92 = t1008;
    *(uint8_t*)0x7fff001fef91 = t1009;
    *(uint64_t*)0x7fff001fef90 = v14288;

    // 0x140fde1b0: mov qword ptr [rbx + 0xa8], r10
    *(uint8_t*)0x7fff001fefb7 = t1010;
    *(uint8_t*)0x7fff001fefb6 = t1011;
    *(uint8_t*)0x7fff001fefb5 = t1012;
    *(uint8_t*)0x7fff001fefb4 = t1013;
    *(uint8_t*)0x7fff001fefb3 = t1014;
    *(uint8_t*)0x7fff001fefb2 = t1015;
    *(uint8_t*)0x7fff001fefb1 = t1016;
    *(uint64_t*)0x7fff001fefb0 = v14321;

    // 0x140fde1d2: mov qword ptr [rbx + 0xf0], r15
    *(uint8_t*)0x7fff001fefff = t1017;
    *(uint8_t*)0x7fff001feffe = t1018;
    *(uint8_t*)0x7fff001feffd = t1019;
    *(uint8_t*)0x7fff001feffc = t1020;
    *(uint8_t*)0x7fff001feffb = t1021;
    *(uint8_t*)0x7fff001feffa = t1022;
    *(uint8_t*)0x7fff001feff9 = t1023;
    *(uint64_t*)0x7fff001feff8 = v14358;

    // 0x140fde1f1: mov qword ptr [rbx + 0x150], r10
    *(uint8_t*)0x7fff001ff05f = t1024;
    *(uint8_t*)0x7fff001ff05e = t1025;
    *(uint8_t*)0x7fff001ff05d = t1026;
    *(uint8_t*)0x7fff001ff05c = t1027;
    *(uint8_t*)0x7fff001ff05b = t1028;
    *(uint8_t*)0x7fff001ff05a = t1029;
    *(uint8_t*)0x7fff001ff059 = t1030;
    *(uint64_t*)0x7fff001ff058 = v14393;

    // 0x140fde209: mov qword ptr [rbx + 0x158], r14
    *(uint8_t*)0x7fff001ff067 = t1031;
    *(uint8_t*)0x7fff001ff066 = t1032;
    *(uint8_t*)0x7fff001ff065 = t1033;
    *(uint8_t*)0x7fff001ff064 = t1034;
    *(uint8_t*)0x7fff001ff063 = t1035;
    *(uint8_t*)0x7fff001ff062 = t1036;
    *(uint8_t*)0x7fff001ff061 = t1037;
    *(uint64_t*)0x7fff001ff060 = v14426;

    // 0x140fde224: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001ff07f = t1038;
    *(uint8_t*)0x7fff001ff07e = t1039;
    *(uint8_t*)0x7fff001ff07d = t1040;
    *(uint8_t*)0x7fff001ff07c = t1041;
    *(uint8_t*)0x7fff001ff07b = t1042;
    *(uint8_t*)0x7fff001ff07a = t1043;
    *(uint8_t*)0x7fff001ff079 = t1044;
    *(uint64_t*)0x7fff001ff078 = v14461;

    // 0x140fde243: mov qword ptr [rbx + 0x198], r9
    *(uint8_t*)0x7fff001ff0a7 = t1045;
    *(uint8_t*)0x7fff001ff0a6 = t1046;
    *(uint8_t*)0x7fff001ff0a5 = t1047;
    *(uint8_t*)0x7fff001ff0a4 = t1048;
    *(uint8_t*)0x7fff001ff0a3 = t1049;
    *(uint8_t*)0x7fff001ff0a2 = t1050;
    *(uint8_t*)0x7fff001ff0a1 = t1051;
    *(uint64_t*)0x7fff001ff0a0 = v14496;

    // 0x140fde25d: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff0af = t1052;
    *(uint8_t*)0x7fff001ff0ae = t1053;
    *(uint8_t*)0x7fff001ff0ad = t1054;
    *(uint8_t*)0x7fff001ff0ac = t1055;
    *(uint8_t*)0x7fff001ff0ab = t1056;
    *(uint8_t*)0x7fff001ff0aa = t1057;
    *(uint8_t*)0x7fff001ff0a9 = t1058;
    *(uint64_t*)0x7fff001ff0a8 = v14533;

    // 0x140fde27c: mov qword ptr [rbx + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x1;
    *(uint8_t*)0x7fff001ff0b3 = 0x40;
    *(uint8_t*)0x7fff001ff0b2 = 0x3f;
    *(uint8_t*)0x7fff001ff0b1 = 0x64;
    *(uint64_t*)0x7fff001ff0b0 = v14564;

    // 0x140484c2e: call 0x14038d18e
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x48;
    *(uint8_t*)0x7fff001fef01 = 0x4c;
    *(uint64_t*)0x7fff001fef00 = 0x140484c33;
```
