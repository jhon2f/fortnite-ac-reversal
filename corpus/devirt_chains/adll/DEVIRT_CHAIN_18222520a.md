# Devirtualized pseudocode — chain adll_18222520a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18222520a` |
| seed | `0x26daa92fc2a93cd1` |
| insns_emulated | `1309` |
| expected_insns | `1218` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1161 |
| raw mem_writes | 1417 |
| stmts after lifting | 2578 |
| constant-only writes before fold | 1165 |
| constant-only writes after fold  | 1165 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 601 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xd6e5bf1a63867bba
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2820)
    t2 = (v3067 + v3048)
    t3 = (v3717 - v2820)
    t4 = (v4007 - v3999)
    t5 = (v4009 - v3840)
    t6 = (v4036 + v4028)
    t7 = (v4061 - v4048)
    t8 = (v4077 + v4069)
    t9 = (v4087 + v4048)
   t10 = (v4095 + v4103)
   t11 = (v4274 - v2820)
   t12 = (v2820 - v4272)
   t13 = (v4321 - v4314)
   t14 = (v4339 + v4331)
   t15 = (v4362 - v4349)
   t16 = (v4378 + v4370)
   t17 = (v4314 + v4329)
   t18 = (v4388 + v4349)
   t19 = (v4396 + v4404)
   t20 = (v4431 ^ v4427)
   t21 = (v4433 * v4427)
   t22 = (v4444 >> 0x3c)
   t23 = (v4453 >> 0x20)
   t24 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t25 = (v4462 ^ v4440)
   t26 = (v4480 ^ v4478)
   t27 = (v4484 * v4478)
   t28 = (v4495 >> 0x3c)
   t29 = (v4504 >> 0x20)
   t30 = (v4506 >> (zext<64>(extract<7:0>(v4497)) & 0x3f))
   t31 = (v4476 * v4427)
   t32 = (v4513 ^ v4491)
   t33 = (v4524 * v4478)
   t34 = (v4537 ^ v4535)
   t35 = (v4539 * v4535)
   t36 = (v4550 >> 0x3c)
   t37 = (v4559 >> 0x20)
   t38 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t39 = (v4568 ^ v4546)
   t40 = (v4575 * v4535)
   t41 = (v4582 ^ v4531)
   t42 = (v4593 ^ v4586)
   t43 = (v4604 ^ v4602)
   t44 = (v4606 * v4602)
   t45 = (v4617 >> 0x3c)
   t46 = (v4626 >> 0x20)
   t47 = (v4628 >> (zext<64>(extract<7:0>(v4619)) & 0x3f))
   t48 = (v4635 ^ v4613)
   t49 = (v4642 * v4602)
   t50 = (v4649 ^ v4531)
   t51 = (v4660 ^ v4653)
   t52 = (v4669 ^ v4531)
   t53 = (v4689 + v4671)
   t54 = (v4662 | v4595)
   t55 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t56 = (v4717 ^ v4715)
   t57 = (v4719 * v4715)
   t58 = (v4730 >> 0x3c)
   t59 = (v4739 >> 0x20)
   t60 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t61 = (v4748 ^ v4726)
   t62 = (v4755 * v4715)
   t63 = (v4762 ^ v4531)
   t64 = concat(0x0, ((v4781 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4787)
   t66 = (v4691 * v4788)
   t67 = (v5095 - v5067)
   t68 = (v5105 + v5067)
   t69 = (v5215 - v5207)
   t70 = (v5225 + v5217)
   t71 = (v5243 ^ v5239)
   t72 = (v5245 * v5239)
   t73 = (v5256 >> 0x3c)
   t74 = (v5265 >> 0x20)
   t75 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
   t76 = (v5274 ^ v5252)
   t77 = (v5289 * v5239)
   t78 = (v5302 ^ v5300)
   t79 = (v5304 * v5300)
   t80 = (v5315 >> 0x3c)
   t81 = (v5324 >> 0x20)
   t82 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
   t83 = (v5333 ^ v5311)
   t84 = (v5340 * v5300)
   t85 = (v5362 - v5281)
   t86 = (v5296 ^ v5347)
   t87 = (v5396 ^ v5389)
   t88 = concat(0x0, ((v5410 == 0) ? 0x1 : 0x0))
   t89 = (v5427 ^ v5425)
   t90 = (v5429 * v5425)
   t91 = (v5440 >> 0x3c)
   t92 = (v5449 >> 0x20)
   t93 = (v5451 >> (zext<64>(extract<7:0>(v5442)) & 0x3f))
   t94 = (v5458 ^ v5436)
   t95 = (v5465 * v5425)
   t96 = (v5472 ^ v5347)
   t97 = (v5483 ^ v5476)
   t98 = concat(0x0, ((v5497 == 0) ? 0x1 : 0x0))
   t99 = (v5492 | v5405)
  t100 = concat(extract<63:8>(v5207), ((v5517 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v5207), (((v5517 == 1) ? 0x1 : 0x0) & 0x1))
  t102 = (v5530 ^ v5528)
  t103 = (v5532 * v5528)
  t104 = (v5543 >> 0x3c)
  t105 = (v5552 >> 0x20)
  t106 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
  t107 = (v5561 ^ v5539)
  t108 = (v5568 * v5528)
  t109 = (v5575 ^ v5347)
  t110 = concat(0x0, ((v5608 == 0) ? 0x1 : 0x0))
  t111 = concat(0x0, ((v5608 == 1) ? 0x1 : 0x0))
  t112 = (v5241 ^ v5627)
  t113 = (v5629 * v5627)
  t114 = (v5640 >> 0x3c)
  t115 = (v5649 >> 0x20)
  t116 = (v5653 >> (zext<64>(extract<7:0>(v5642)) & 0x3f))
  t117 = zext<?>(v5668)
  t118 = zext<?>(v5671)
  t119 = (v5660 ^ v5651)
  t120 = (v5692 * v5627)
  t121 = (v5699 ^ v5347)
  t122 = (v5721 - v5281)
  t123 = (v5723 - v5385)
  t124 = (v5741 ^ v5739)
  t125 = (v5743 * v5739)
  t126 = (v5754 >> 0x3c)
  t127 = (v5763 >> 0x20)
  t128 = (v5765 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
  t129 = (v5779 + v5731)
  t130 = (v5772 ^ v5750)
  t131 = (v5789 * v5739)
  t132 = (v5802 ^ v5800)
  t133 = (v5804 * v5800)
  t134 = (v5815 >> 0x3c)
  t135 = (v5824 >> 0x20)
  t136 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
  t137 = (v5833 ^ v5811)
  t138 = (v5840 * v5800)
  t139 = (v5796 ^ v5847)
  t140 = (v5858 ^ v5851)
  t141 = (v5869 ^ v5867)
  t142 = (v5871 * v5867)
  t143 = (v5882 >> 0x3c)
  t144 = (v5891 >> 0x20)
  t145 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
  t146 = (v5900 ^ v5878)
  t147 = (v5907 * v5867)
  t148 = (v5914 ^ v5847)
  t149 = (v5925 ^ v5918)
  t150 = (v5781 * v5679)
  t151 = (v5385 + v5934)
  t152 = (v5949 + v5281)
  t153 = (v5959 - v5951)
  t154 = (v5927 | v5860)
  t155 = concat(extract<63:8>(v5860), ((v5991 == 1) ? 0x1 : 0x0))
  t156 = (v5997 ^ v5995)
  t157 = (v5999 * v5995)
  t158 = (v6010 >> 0x3c)
  t159 = (v6019 >> 0x20)
  t160 = (v6021 >> (zext<64>(extract<7:0>(v6012)) & 0x3f))
  t161 = concat(extract<63:8>(v5860), (((v5991 == 1) ? 0x1 : 0x0) & 0x1))
  t162 = (v6028 ^ v6006)
  t163 = (v6042 * v5995)
  t164 = (v6049 ^ v5847)
  t165 = concat(0x0, ((v6075 == 1) ? 0x1 : 0x0))
  t166 = (v6108 ^ v6106)
  t167 = (v6110 * v6106)
  t168 = (v6121 >> 0x3c)
  t169 = (v6130 >> 0x20)
  t170 = (v6132 >> (zext<64>(extract<7:0>(v6123)) & 0x3f))
  t171 = zext<?>(v6147)
  t172 = zext<?>(v6152)
  t173 = (v6139 ^ v6117)
  t174 = (v6171 * v6106)
  t175 = (v6178 ^ v5847)
  t176 = (v6182 - v5281)
  t177 = (v6189 - v5385)
  t178 = (v6197 - v5934)
  t179 = (v6205 - v5982)
  t180 = (v6221 + v6213)
  t181 = (v5951 + v3088)
  t182 = (v6231 + v5982)
  t183 = (v6247 + v6239)
  t184 = (v6223 * v6153)
  t185 = (v6249 + v6257)
  t186 = (v6362 * v6364)
  t187 = (v6370 * v6364)
  t188 = (v6354 + v6364)
  t189 = (v6376 + v6378)
  t190 = (v6380 * v4788)
  t191 = (v6388 - v6382)
  t192 = (v6396 + v6378)
  t193 = (v6372 + v6412)
  t194 = (v6412 + v6366)
  t195 = (v6428 - v6382)
  t196 = (v6420 - v6382)
  t197 = (v6382 + v6408)
  t198 = (v6376 - v6452)
  t199 = (v6454 + v6378)
  t200 = (v6436 - v6408)
  t201 = (v6444 - v6408)
  t202 = (v6396 + v6486)
  t203 = (v6494 - v6408)
  t204 = (v6486 + v6454)
  t205 = (v6520 + v6452)
  t206 = (v6544 - v6562)
  t207 = (v6502 - v6562)
  t208 = (v6510 - v6562)
  t209 = (v6552 + v6562)
  t210 = (v6566 * v6598)
  t211 = (v6574 - v6600)
  t212 = (v6582 - v6600)
  t213 = (v6590 + v6600)
  t214 = (v6612 - v6630)
  t215 = (v6620 + v6630)
  t216 = (v6650 + v6642)
  t217 = (v6634 * v6660)
  t218 = (v6652 + v6662)
  t219 = (v6706 + v6687)
  t220 = (v6742 | v6751)
  t221 = (v6753 | v6598)
  t222 = (v6760 | v6722)
  t223 = (v6767 | v6660)
  t224 = (v6708 * v6774)
  t225 = (v6787 + v6789)
  t226 = (v6791 * v6774)
  t227 = (v6751 * v6821)
  t228 = (v6827 - v6823)
  t229 = (v6829 + v6837)
  t230 = (v6821 - v6823)
  t231 = (v6853 - v6849)
  t232 = (v6785 + v6326)
  t233 = (v6799 + v6813)
  t234 = zext<?>(v6915)
  t235 = zext<?>(v6918)
  t236 = zext<?>(v6933)
  t237 = zext<?>(v6943)
  t238 = (v6951 >> 0x1a)
  t239 = zext<?>(v6960)
  t240 = zext<?>(v6963)
  t241 = zext<?>(v6986)
  t242 = zext<?>(v6989)
  t243 = zext<?>(v7009)
  t244 = zext<?>(v7017)
  t245 = (v7018 + v6789)
  t246 = (v7025 - v6823)
  t247 = (v7041 - v6849)
  t248 = (v7061 - v7057)
  t249 = (v6823 + v6813)
  t250 = (v7077 + v6849)
  t251 = (v7119 * v5672)
  t252 = -(v7121)
  t253 = (v7125 - v7057)
  t254 = (v7111 + v7057)
  t255 = (v7149 - v7121)
  t256 = (v7141 + v7121)
  t257 = (v7151 - v7169)
  t258 = (v7159 + v7169)
  t259 = (v7173 * v7189)
  t260 = (v7181 + v7191)
  t261 = (v7205 | v5499)
  t262 = (v7212 | v5412)
  t263 = (v7219 | v5610)
  t264 = (v7226 | v7189)
  t265 = (v7242 * v7240)
  t266 = (v7248 + v7244)
  t267 = (v7250 * v2805)
  t268 = (v7275 + v7273)
  t269 = (v7279 * v7277)
  t270 = (v7298 - v7281)
  t271 = (v7314 + v7306)
  t272 = zext<?>(v7326)
  t273 = zext<?>(v7340)
  t274 = zext<?>(v7348)
  t275 = zext<?>(v7351)
  t276 = zext<?>(v7360)
  t277 = zext<?>(v7365)
  t278 = zext<?>(v7376)
  t279 = zext<?>(v7384)
  t280 = zext<?>(v7394)
  t281 = (v7418 + v7403)
  t282 = (v7277 - v7420)
  t283 = zext<?>(v7466)
  t284 = zext<?>(v7474)
  t285 = zext<?>(v7482)
  t286 = zext<?>(v7490)
  t287 = (v7324 >> 0x1a)
  t288 = zext<?>(v7505)
  t289 = zext<?>(v7508)
  t290 = concat(0x0, (((~(v7536) & ~(v7540)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v7544)
  t292 = zext<?>(v7555)
  t293 = zext<?>(v7570)
  t294 = concat(0x0, (((~(v7588) & ~(v7592)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v7598)
  t296 = concat(0x0, (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v7623)
  t298 = zext<?>(v7639)
  t299 = zext<?>(v7642)
  t300 = zext<?>(v7653)
  t301 = zext<?>(v7661)
  t302 = zext<?>(v7674)
  t303 = zext<?>(v7682)
  t304 = concat(0x0, (((~(v7701) & ~(v7705)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v7716)
  t306 = zext<?>(v7725)
  t307 = zext<?>(v7734)
  t308 = (v7726 << 0x1a)
  t309 = (v7491 | v7749)
  t310 = (v7763 >> 0x34)
  t311 = (v7772 >> 0x34)
  t312 = zext<?>(v7792)
  t313 = zext<?>(v7795)
  t314 = concat(0x0, (((~(v7821) & ~(v7825)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v7829)
  t316 = concat(0x0, ((v7850 == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v7854)
  t318 = zext<?>(v7862)
  t319 = concat(0x0, ((v7883 == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v7887)
  t321 = concat(0x0, (((~(v7904) & ~(v7908)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v7912)
  t323 = concat(0x0, (((~(v7929) & ~(v7933)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v7939)
  t325 = zext<?>(v7948)
  t326 = concat(0x0, ((v7971 == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v7975)
  t328 = zext<?>(v7983)
  t329 = concat(0x0, (((~(v8000) & ~(v8004)) == 1) ? 0x1 : 0x0))
  t330 = concat(0x0, ((v8100 == 1) ? 0x1 : 0x0))
  t331 = zext<?>(v8104)
  t332 = zext<?>(v8112)
  t333 = zext<?>(v8120)
  t334 = zext<?>(v8129)
  t335 = zext<?>(v8138)
  t336 = zext<?>(v8147)
  t337 = zext<?>(v8156)
  t338 = zext<?>(v8165)
  t339 = (v8174 & v7756)
  t340 = (v8166 << 0x34)
  t341 = (v8176 + v8183)
  t342 = (v8198 * v3179)
  t343 = (v8204 - v8206)
  t344 = (v8208 - v8216)
  t345 = (v8190 + v8228)
  t346 = (v8200 + v8228)
  t347 = (v8254 - v8206)
  t348 = (v8262 - v8216)
  t349 = (v8244 - v8280)
  t350 = (v8284 * v8292)
  t351 = (v8298 - v8280)
  t352 = (v8306 - v8294)
  t353 = (v8324 + v8322)
  t354 = (v8334 + v7420)
  t355 = (v8344 - v8280)
  t356 = (v8352 + v8280)
  t357 = (v8360 - v8294)
  t358 = (v8368 + v8294)
  t359 = (v8376 - v8394)
  t360 = (v8384 + v8394)
  t361 = (v8398 * v8414)
  t362 = (v8406 + v8416)
  t363 = (v8441 - v8439)
  t364 = (v8451 * v8453)
  t365 = (v8459 * v8453)
  t366 = (v8453 * v8443)
  t367 = (v8469 - v8439)
  t368 = (v8465 + v8439)
  t369 = (v8471 - v8465)
  t370 = (v8443 - v8465)
  t371 = (v8479 + v8501)
  t372 = (v8489 - v8501)
  t373 = (v8481 - v8501)
  t374 = (v8531 - v4671)
  t375 = (v8541 + v8533)
  t376 = (v8551 + v8461)
  t377 = (v8461 - v8561)
  t378 = (v8590 + v8582)
  t379 = (v8604 | v8292)
  t380 = (v8611 * v8513)
  t381 = (v8505 + v8620)
  t382 = (v8529 - v8620)
  t383 = (v8618 - v8620)
  t384 = (v8624 + v8652)
  t385 = (v8648 - v8652)
  t386 = (v8664 * v8414)
  t387 = (v8672 + v8656)
  t388 = (v8838 * v8846)
  t389 = (v8848 + v8830)
  t390 = (v8880 + v8884)
  t391 = (v8882 + v8884)
  t392 = (v8455 + v8896)
  t393 = (v8896 - v8894)
  t394 = (v8924 + v8914)
  t395 = (v8940 - v8882)
  t396 = (v8942 - v8950)
  t397 = (v8964 + v8962)
  t398 = (v8976 + v8950)
  t399 = (v8992 + v8984)
  t400 = (v8966 * v9002)
  t401 = (v8994 + v9004)
  t402 = (v9056 + v9048)
  t403 = (v9048 - v9066)
  t404 = (v9078 + v9070)
  t405 = (v9080 * v9002)
  t406 = (v9070 - v9088)
  t407 = (v9100 + v9092)
  t408 = (v9092 - v9110)
  t409 = (v9122 + v9114)
  t410 = (v9124 * v8846)
  t411 = (v8906 + v8561)
  t412 = (v9144 + v9066)
  t413 = (v9152 + v9088)
  t414 = (v9160 + v9110)
  t415 = (v9168 + v9132)
  t416 = (v9184 + v9176)
  t417 = (v9186 + v6261)
  t418 = (v9348 * v9346)
  t419 = (v9354 >> 0x20)
  t420 = (v9363 >> 0x3c)
  t421 = (v9356 >> (zext<64>(extract<7:0>(v9365)) & 0x3f))
  t422 = (v9372 ^ v9350)
  t423 = (v9379 * v9346)
  t424 = (v9386 ^ v9238)
  t425 = (v9397 * v9390)
  t426 = (v9403 ^ v9399)
  t427 = (v9390 * v9420)
  t428 = (v9426 ^ v9422)
  t429 = (v9445 * v9344)
  t430 = extract<127:64>((zext<?>(v9445) * zext<?>(v9344)))
  t431 = extract<63:0>(bvudiv(concat(v9448, v9447), zext<?>(v9248)))
  t432 = extract<63:0>(bvurem(concat(v9448, v9447), zext<?>(v9248)))
  t433 = extract<63:56>(v2056)
  t434 = extract<55:48>(v2056)
  t435 = extract<47:40>(v2056)
  t436 = extract<39:32>(v2056)
  t437 = extract<31:24>(v2056)
  t438 = extract<23:16>(v2056)
  t439 = extract<15:8>(v2056)
  t440 = extract<63:56>(v2055)
  t441 = extract<55:48>(v2055)
  t442 = extract<47:40>(v2055)
  t443 = extract<39:32>(v2055)
  t444 = extract<31:24>(v2055)
  t445 = extract<23:16>(v2055)
  t446 = extract<15:8>(v2055)
  t447 = extract<63:56>(v2049)
  t448 = extract<55:48>(v2049)
  t449 = extract<47:40>(v2049)
  t450 = extract<39:32>(v2049)
  t451 = extract<31:24>(v2049)
  t452 = extract<23:16>(v2049)
  t453 = extract<15:8>(v2049)
  t454 = extract<63:56>(v2053)
  t455 = extract<55:48>(v2053)
  t456 = extract<47:40>(v2053)
  t457 = extract<39:32>(v2053)
  t458 = extract<31:24>(v2053)
  t459 = extract<23:16>(v2053)
  t460 = extract<15:8>(v2053)
  t461 = extract<63:56>(v2054)
  t462 = extract<55:48>(v2054)
  t463 = extract<47:40>(v2054)
  t464 = extract<39:32>(v2054)
  t465 = extract<31:24>(v2054)
  t466 = extract<23:16>(v2054)
  t467 = extract<15:8>(v2054)
  t468 = extract<63:56>(v2050)
  t469 = extract<55:48>(v2050)
  t470 = extract<47:40>(v2050)
  t471 = extract<39:32>(v2050)
  t472 = extract<31:24>(v2050)
  t473 = extract<23:16>(v2050)
  t474 = extract<15:8>(v2050)
  t475 = extract<63:56>(v2059)
  t476 = extract<55:48>(v2059)
  t477 = extract<47:40>(v2059)
  t478 = extract<39:32>(v2059)
  t479 = extract<31:24>(v2059)
  t480 = extract<23:16>(v2059)
  t481 = extract<15:8>(v2059)
  t482 = extract<63:56>(v2058)
  t483 = extract<55:48>(v2058)
  t484 = extract<47:40>(v2058)
  t485 = extract<39:32>(v2058)
  t486 = extract<31:24>(v2058)
  t487 = extract<23:16>(v2058)
  t488 = extract<15:8>(v2058)
  t489 = extract<63:56>(v2057)
  t490 = extract<55:48>(v2057)
  t491 = extract<47:40>(v2057)
  t492 = extract<39:32>(v2057)
  t493 = extract<31:24>(v2057)
  t494 = extract<23:16>(v2057)
  t495 = extract<15:8>(v2057)
  t496 = extract<63:56>(v2048)
  t497 = extract<55:48>(v2048)
  t498 = extract<47:40>(v2048)
  t499 = extract<39:32>(v2048)
  t500 = extract<31:24>(v2048)
  t501 = extract<23:16>(v2048)
  t502 = extract<15:8>(v2048)
  t503 = extract<63:56>(v2051)
  t504 = extract<55:48>(v2051)
  t505 = extract<47:40>(v2051)
  t506 = extract<39:32>(v2051)
  t507 = extract<31:24>(v2051)
  t508 = extract<23:16>(v2051)
  t509 = extract<15:8>(v2051)
  t510 = extract<63:56>(v2792)
  t511 = extract<55:48>(v2792)
  t512 = extract<47:40>(v2792)
  t513 = extract<39:32>(v2792)
  t514 = extract<31:24>(v2792)
  t515 = extract<23:16>(v2792)
  t516 = extract<15:8>(v2792)
  t517 = extract<63:56>(v3069)
  t518 = extract<55:48>(v3069)
  t519 = extract<47:40>(v3069)
  t520 = extract<39:32>(v3069)
  t521 = extract<31:24>(v3069)
  t522 = extract<23:16>(v3069)
  t523 = extract<15:8>(v3069)
  t524 = extract<63:56>(v3101)
  t525 = extract<55:48>(v3101)
  t526 = extract<47:40>(v3101)
  t527 = extract<39:32>(v3101)
  t528 = extract<31:24>(v3101)
  t529 = extract<23:16>(v3101)
  t530 = extract<15:8>(v3101)
  t531 = extract<63:56>(v3127)
  t532 = extract<55:48>(v3127)
  t533 = extract<47:40>(v3127)
  t534 = extract<39:32>(v3127)
  t535 = extract<31:24>(v3127)
  t536 = extract<23:16>(v3127)
  t537 = extract<15:8>(v3127)
  t538 = extract<63:56>(v3140)
  t539 = extract<55:48>(v3140)
  t540 = extract<47:40>(v3140)
  t541 = extract<39:32>(v3140)
  t542 = extract<31:24>(v3140)
  t543 = extract<23:16>(v3140)
  t544 = extract<15:8>(v3140)
  t545 = extract<63:56>(v3153)
  t546 = extract<55:48>(v3153)
  t547 = extract<47:40>(v3153)
  t548 = extract<39:32>(v3153)
  t549 = extract<31:24>(v3153)
  t550 = extract<23:16>(v3153)
  t551 = extract<15:8>(v3153)
  t552 = extract<63:56>(v3166)
  t553 = extract<55:48>(v3166)
  t554 = extract<47:40>(v3166)
  t555 = extract<39:32>(v3166)
  t556 = extract<31:24>(v3166)
  t557 = extract<23:16>(v3166)
  t558 = extract<15:8>(v3166)
  t559 = extract<63:56>(v3179)
  t560 = extract<55:48>(v3179)
  t561 = extract<47:40>(v3179)
  t562 = extract<39:32>(v3179)
  t563 = extract<31:24>(v3179)
  t564 = extract<23:16>(v3179)
  t565 = extract<15:8>(v3179)
  t566 = extract<63:56>(v3192)
  t567 = extract<55:48>(v3192)
  t568 = extract<47:40>(v3192)
  t569 = extract<39:32>(v3192)
  t570 = extract<31:24>(v3192)
  t571 = extract<23:16>(v3192)
  t572 = extract<15:8>(v3192)
  t573 = extract<63:56>(v4408)
  t574 = extract<55:48>(v4408)
  t575 = extract<47:40>(v4408)
  t576 = extract<39:32>(v4408)
  t577 = extract<31:24>(v4408)
  t578 = extract<23:16>(v4408)
  t579 = extract<15:8>(v4408)
  t580 = extract<63:56>(v4671)
  t581 = extract<55:48>(v4671)
  t582 = extract<47:40>(v4671)
  t583 = extract<39:32>(v4671)
  t584 = extract<31:24>(v4671)
  t585 = extract<23:16>(v4671)
  t586 = extract<15:8>(v4671)
  t587 = (v4766 - v4773)
  t588 = (extract<31:0>(v4785) & extract<31:0>(v4713))
  t589 = extract<63:56>(v4788)
  t590 = extract<55:48>(v4788)
  t591 = extract<47:40>(v4788)
  t592 = extract<39:32>(v4788)
  t593 = extract<31:24>(v4787)
  t594 = extract<23:16>(v4787)
  t595 = extract<15:8>(v4787)
  t596 = (v5579 - v5586)
  t597 = (((v5517 == 1) ? 0x1 : 0x0) & 0x1)
  t598 = zext<?>(v5667)
  t599 = (extract<31:0>(v5625) & v5668)
  t600 = extract<63:56>(v5672)
  t601 = extract<55:48>(v5672)
  t602 = extract<47:40>(v5672)
  t603 = extract<39:32>(v5672)
  t604 = extract<31:24>(v5671)
  t605 = extract<23:16>(v5671)
  t606 = extract<15:8>(v5671)
  t607 = extract<63:56>(v5703)
  t608 = extract<55:48>(v5703)
  t609 = extract<47:40>(v5703)
  t610 = extract<39:32>(v5703)
  t611 = extract<31:24>(v5703)
  t612 = extract<23:16>(v5703)
  t613 = extract<15:8>(v5703)
  t614 = (v6053 - v6060)
  t615 = (((v5991 == 1) ? 0x1 : 0x0) & 0x1)
  t616 = zext<?>(v6146)
  t617 = (extract<31:0>(v6150) & v6147)
  t618 = extract<63:56>(v6153)
  t619 = extract<55:48>(v6153)
  t620 = extract<47:40>(v6153)
  t621 = extract<39:32>(v6153)
  t622 = extract<31:24>(v6152)
  t623 = extract<23:16>(v6152)
  t624 = extract<15:8>(v6152)
  t625 = extract<63:56>(v6261)
  t626 = extract<55:48>(v6261)
  t627 = extract<47:40>(v6261)
  t628 = extract<39:32>(v6261)
  t629 = extract<31:24>(v6261)
  t630 = extract<23:16>(v6261)
  t631 = extract<15:8>(v6261)
  t632 = extract<63:56>(v6666)
  t633 = extract<55:48>(v6666)
  t634 = extract<47:40>(v6666)
  t635 = extract<39:32>(v6666)
  t636 = extract<31:24>(v6666)
  t637 = extract<23:16>(v6666)
  t638 = extract<15:8>(v6666)
  t639 = extract<63:56>(v6869)
  t640 = extract<55:48>(v6869)
  t641 = extract<47:40>(v6869)
  t642 = extract<39:32>(v6869)
  t643 = extract<31:24>(v6869)
  t644 = extract<23:16>(v6869)
  t645 = extract<15:8>(v6869)
  t646 = extract<63:56>(v6888)
  t647 = extract<55:48>(v6888)
  t648 = extract<47:40>(v6888)
  t649 = extract<39:32>(v6888)
  t650 = extract<31:24>(v6888)
  t651 = extract<23:16>(v6888)
  t652 = extract<15:8>(v6888)
  t653 = extract<31:0>(v6366)
  t654 = (v6915 & 0x3ffffff)
  t655 = extract<31:24>(v6918)
  t656 = extract<23:16>(v6918)
  t657 = extract<15:8>(v6918)
  t658 = extract<7:0>(v6918)
  t659 = extract<31:0>((0x1 + v6366))
  t660 = extract<31:24>((0x1 + v6366))
  t661 = extract<23:16>((0x1 + v6366))
  t662 = extract<15:8>((0x1 + v6366))
  t663 = extract<7:0>((0x1 + v6366))
  t664 = (v6933 & 0x3ffffff)
  t665 = extract<31:0>(v6953)
  t666 = (v6960 & 0x3ffffff)
  t667 = extract<31:24>(v6963)
  t668 = extract<23:16>(v6963)
  t669 = extract<15:8>(v6963)
  t670 = (v6943 - v6918)
  t671 = (v6986 + zext<?>(v6980))
  t672 = extract<63:56>(v6990)
  t673 = extract<55:48>(v6990)
  t674 = extract<47:40>(v6990)
  t675 = extract<39:32>(v6990)
  t676 = extract<31:24>(v6989)
  t677 = extract<23:16>(v6989)
  t678 = extract<15:8>(v6989)
  t679 = (v6989 << 0x1a)
  t680 = (v7009 | v6943)
  t681 = extract<63:56>(v7258)
  t682 = extract<55:48>(v7258)
  t683 = extract<47:40>(v7258)
  t684 = extract<39:32>(v7258)
  t685 = extract<31:24>(v7258)
  t686 = extract<23:16>(v7258)
  t687 = extract<15:8>(v7258)
  t688 = extract<63:56>(v7281)
  t689 = extract<55:48>(v7281)
  t690 = extract<47:40>(v7281)
  t691 = extract<39:32>(v7281)
  t692 = extract<31:24>(v7281)
  t693 = extract<23:16>(v7281)
  t694 = extract<15:8>(v7281)
  t695 = extract<31:0>(v7324)
  t696 = extract<63:56>(v6366)
  t697 = extract<55:48>(v6366)
  t698 = extract<47:40>(v6366)
  t699 = extract<39:32>(v6366)
  t700 = extract<31:24>(v6366)
  t701 = extract<23:16>(v6366)
  t702 = extract<15:8>(v6366)
  t703 = (v7326 | extract<31:0>(v6366))
  t704 = extract<31:0>((v7324 + (v6366 * 0x2)))
  t705 = (v7348 - v7340)
  t706 = extract<31:0>((v7324 + v6366))
  t707 = (v7360 - v7340)
  t708 = (v7365 & v6933)
  t709 = (v7351 + 0x1)
  t710 = (v7384 - v7376)
  t711 = extract<63:56>(v7403)
  t712 = extract<55:48>(v7403)
  t713 = extract<47:40>(v7403)
  t714 = extract<39:32>(v7403)
  t715 = extract<31:24>(v7403)
  t716 = extract<23:16>(v7403)
  t717 = extract<15:8>(v7403)
  t718 = extract<63:56>(v7420)
  t719 = extract<55:48>(v7420)
  t720 = extract<47:40>(v7420)
  t721 = extract<39:32>(v7420)
  t722 = extract<31:24>(v7420)
  t723 = extract<23:16>(v7420)
  t724 = extract<15:8>(v7420)
  t725 = (v7360 & 0x3ffffff)
  t726 = (v7365 & 0x3ffffff)
  t727 = (v7384 & 0x3ffffff)
  t728 = (v7394 & 0x3ffffff)
  t729 = extract<31:0>((v7498 + v6953))
  t730 = (extract<31:0>(v6953) | extract<31:0>(v7498))
  t731 = extract<63:56>(v7509)
  t732 = extract<55:48>(v7509)
  t733 = extract<47:40>(v7509)
  t734 = extract<39:32>(v7509)
  t735 = extract<31:24>(v7508)
  t736 = extract<23:16>(v7508)
  t737 = extract<15:8>(v7508)
  t738 = (v6918 - v7466)
  t739 = (v7505 + extract<31:0>(v7542))
  t740 = (v7544 & 0x3ffffff)
  t741 = extract<31:24>(v7555)
  t742 = extract<23:16>(v7555)
  t743 = extract<15:8>(v7555)
  t744 = extract<7:0>(v7555)
  t745 = (v7544 - v7508)
  t746 = (v7474 - v7482)
  t747 = (v6989 & 0x3f)
  t748 = (v7474 - v7466)
  t749 = extract<31:0>((v7594 + v7599))
  t750 = extract<63:56>(v7624)
  t751 = extract<55:48>(v7624)
  t752 = extract<47:40>(v7624)
  t753 = extract<39:32>(v7624)
  t754 = extract<31:24>((v7594 + v7599))
  t755 = extract<23:16>((v7594 + v7599))
  t756 = extract<15:8>((v7594 + v7599))
  t757 = extract<31:0>((v7624 + v7571))
  t758 = (v7570 - extract<31:0>(v7621))
  t759 = (v7642 & v7598)
  t760 = (v7639 - extract<31:0>(v7621))
  t761 = (v7661 & 0x3ffffff)
  t762 = (v7642 & 0x3ffffff)
  t763 = (v7490 - v7482)
  t764 = extract<31:0>(v7707)
  t765 = (v7653 + extract<31:0>(v7707))
  t766 = (v7661 - v7716)
  t767 = (0x3ffffff & v7725)
  t768 = extract<31:24>(v7734)
  t769 = extract<23:16>(v7734)
  t770 = extract<15:8>(v7734)
  t771 = extract<63:56>(v7774)
  t772 = extract<55:48>(v7774)
  t773 = extract<47:40>(v7774)
  t774 = extract<39:32>(v7774)
  t775 = extract<31:24>(v7774)
  t776 = extract<23:16>(v7774)
  t777 = extract<15:8>(v7774)
  t778 = extract<31:0>(v7765)
  t779 = (v7792 | extract<31:0>(v7774))
  t780 = extract<31:24>(v7795)
  t781 = extract<23:16>(v7795)
  t782 = extract<15:8>(v7795)
  t783 = (v6963 - v7555)
  t784 = (extract<31:0>(v7498) + extract<31:0>(v7542))
  t785 = (v7829 & 0x3ffffff)
  t786 = (extract<31:0>(v7852) & extract<31:0>(v7542))
  t787 = (v7854 | extract<31:0>(v7827))
  t788 = (extract<31:0>(v7885) & extract<31:0>(v7594))
  t789 = (v7682 - v7674)
  t790 = (extract<31:0>(v7910) | v7887)
  t791 = (v7682 - v7555)
  t792 = (v7508 + extract<31:0>(v7621))
  t793 = -(v7939)
  t794 = (v7948 & 0x3ffffff)
  t795 = (extract<31:0>(v7973) & extract<31:0>(v7621))
  t796 = (v7975 | extract<31:0>(v7935))
  t797 = (v7734 - v7674)
  t798 = extract<63:56>(v8008)
  t799 = extract<55:48>(v8008)
  t800 = extract<47:40>(v8008)
  t801 = extract<39:32>(v8008)
  t802 = extract<31:24>(v8008)
  t803 = extract<23:16>(v8008)
  t804 = extract<15:8>(v8008)
  t805 = extract<63:56>(v8021)
  t806 = extract<55:48>(v8021)
  t807 = extract<47:40>(v8021)
  t808 = extract<39:32>(v8021)
  t809 = extract<31:24>(v8021)
  t810 = extract<23:16>(v8021)
  t811 = extract<15:8>(v8021)
  t812 = extract<63:56>(v8034)
  t813 = extract<55:48>(v8034)
  t814 = extract<47:40>(v8034)
  t815 = extract<39:32>(v8034)
  t816 = extract<31:24>(v8034)
  t817 = extract<23:16>(v8034)
  t818 = extract<15:8>(v8034)
  t819 = extract<63:56>(v8047)
  t820 = extract<55:48>(v8047)
  t821 = extract<47:40>(v8047)
  t822 = extract<39:32>(v8047)
  t823 = extract<31:24>(v8047)
  t824 = extract<23:16>(v8047)
  t825 = extract<15:8>(v8047)
  t826 = extract<63:56>(v7195)
  t827 = extract<55:48>(v7195)
  t828 = extract<47:40>(v7195)
  t829 = extract<39:32>(v7195)
  t830 = extract<31:24>(v7195)
  t831 = extract<23:16>(v7195)
  t832 = extract<15:8>(v7195)
  t833 = extract<63:56>(v8071)
  t834 = extract<55:48>(v8071)
  t835 = extract<47:40>(v8071)
  t836 = extract<39:32>(v8071)
  t837 = extract<31:24>(v8071)
  t838 = extract<23:16>(v8071)
  t839 = extract<15:8>(v8071)
  t840 = (extract<31:0>(v8102) & extract<31:0>(v7707))
  t841 = (v8104 | extract<31:0>(v8086))
  t842 = (v7983 + v7795)
  t843 = (v8120 + v8112)
  t844 = (extract<31:0>(v7765) + extract<31:0>(v7774))
  t845 = (v8138 + v7862)
  t846 = (v8147 + v7912)
  t847 = (v8156 - v8129)
  t848 = extract<63:56>(v8420)
  t849 = extract<55:48>(v8420)
  t850 = extract<47:40>(v8420)
  t851 = extract<39:32>(v8420)
  t852 = extract<31:24>(v8420)
  t853 = extract<23:16>(v8420)
  t854 = extract<15:8>(v8420)
  t855 = extract<63:56>(v8561)
  t856 = extract<55:48>(v8561)
  t857 = extract<47:40>(v8561)
  t858 = extract<39:32>(v8561)
  t859 = extract<31:24>(v8561)
  t860 = extract<23:16>(v8561)
  t861 = extract<15:8>(v8561)
  t862 = extract<63:56>(v8676)
  t863 = extract<55:48>(v8676)
  t864 = extract<47:40>(v8676)
  t865 = extract<39:32>(v8676)
  t866 = extract<31:24>(v8676)
  t867 = extract<23:16>(v8676)
  t868 = extract<15:8>(v8676)
  t869 = extract<63:56>(v8852)
  t870 = extract<55:48>(v8852)
  t871 = extract<47:40>(v8852)
  t872 = extract<39:32>(v8852)
  t873 = extract<31:24>(v8852)
  t874 = extract<23:16>(v8852)
  t875 = extract<15:8>(v8852)
  t876 = extract<63:56>(v9008)
  t877 = extract<55:48>(v9008)
  t878 = extract<47:40>(v9008)
  t879 = extract<39:32>(v9008)
  t880 = extract<31:24>(v9008)
  t881 = extract<23:16>(v9008)
  t882 = extract<15:8>(v9008)
  t883 = extract<63:56>(v9274)
  t884 = extract<55:48>(v9274)
  t885 = extract<47:40>(v9274)
  t886 = extract<39:32>(v9274)
  t887 = extract<31:24>(v9274)
  t888 = extract<23:16>(v9274)
  t889 = extract<15:8>(v9274)
  t890 = extract<63:56>(v9264)
  t891 = extract<55:48>(v9264)
  t892 = extract<47:40>(v9264)
  t893 = extract<39:32>(v9264)
  t894 = extract<31:24>(v9264)
  t895 = extract<23:16>(v9264)
  t896 = extract<15:8>(v9264)
  t897 = extract<63:56>(v9230)
  t898 = extract<55:48>(v9230)
  t899 = extract<47:40>(v9230)
  t900 = extract<39:32>(v9230)
  t901 = extract<31:24>(v9230)
  t902 = extract<23:16>(v9230)
  t903 = extract<15:8>(v9230)
  t904 = (v9286 & v9405)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18224bcb8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18229d257: mov rbp, rsp
    rbp = v2770;

    // 0x18229d261: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x18229d26d: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x18229d279: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18229d288: sub r14, r8
    r14 = t1;

    // 0x18229d2c2: mov rsi, rcx
    rsi = v2878;

    // 0x18229d309: imul r14, rax
    r14 = v2822;

    // 0x18229d328: mov rcx, rdx
    rcx = v2986;

    // 0x18229d346: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x18229d34b: add rcx, rax
    rcx = t2;

    // 0x18229d355: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18229d360: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x18229d372: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18229d37e: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x18229d387: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x18229d393: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x18229d3a2: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x18229d3b1: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x18229d3c0: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x18229d3cf: mov rbx, qword ptr [r12 + 0x190]
    rbx = v2652;

    // 0x18229d3f7: mov r15, rdx
    r15 = v3220;

    // 0x18229d412: or r14, r15
    r14 = v3248;

    // 0x18229d418: mov r15, rdx
    r15 = v3220;

    // 0x18229d440: or r12, r15
    r12 = v3348;

    // 0x18229d443: mov rax, rdx
    rax = v3220;

    // 0x18229d459: btr r12, 0x3f
    r12 = v3369;

    // 0x18229d45e: or r12, rax
    r12 = v3412;

    // 0x18229d464: mov r13, r8
    r13 = v2820;

    // 0x18229d46e: imul r13, r10
    r13 = v3430;

    // 0x18229d478: mov rax, rdx
    rax = v3220;

    // 0x18229d48c: mov rcx, rax
    rcx = v3477;

    // 0x18229d493: or rsi, rcx
    rsi = v3444;

    // 0x18229d4bd: or r15, rax
    r15 = v3534;

    // 0x18229d504: imul rsi, r11
    rsi = v3603;

    // 0x18229d50b: imul r15, r11
    r15 = v3567;

    // 0x18229d50f: mov r9, r11
    r9 = v2847;

    // 0x18229d554: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3101;

    // 0x18229d558: mov rax, rsi
    rax = v3715;

    // 0x18229d55b: sub rax, r8
    rax = t3;

    // 0x18229d55e: mov r15, qword ptr [rbp - 8]
    r15 = v2969;

    // 0x18229d562: imul rax, r15
    rax = v3719;

    // 0x18229d566: imul rdx, r11
    rdx = v3686;

    // 0x18229d57e: mov rax, r8
    rax = v2820;

    // 0x18229d594: imul rcx, r10
    rcx = v3785;

    // 0x18229d5bb: mov r11, rbx
    r11 = v3218;

    // 0x18229d5c1: imul rdx, r9
    rdx = v3824;

    // 0x18229d600: imul rcx, r9
    rcx = v3912;

    // 0x18229d604: mov r12, r9
    r12 = v3645;

    // 0x18229d64f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2878;

    // 0x18229d653: imul r14, rbx
    r14 = v3985;

    // 0x18229d65a: mov rax, rsi
    rax = v3715;

    // 0x18229d65d: sub rax, r14
    rax = t4;

    // 0x18229d667: sub rax, r11
    rax = t5;

    // 0x18229d674: add rcx, rax
    rcx = t6;

    // 0x18229d677: mov r9, qword ptr [rbp - 0x10]
    r9 = v2910;

    // 0x18229d67b: imul rcx, r9
    rcx = v4038;

    // 0x18229d68f: sub rax, rcx
    rax = t7;

    // 0x18229d69c: add rdx, rax
    rdx = t8;

    // 0x18229d6a2: add r14, rcx
    r14 = t9;

    // 0x18229d6a5: imul rdx, r12
    rdx = v4079;

    // 0x18229d6a9: add r14, rdx
    r14 = t10;

    // 0x18229d6b9: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3205;

    // 0x18229d6c0: sub rax, rsi
    rax = v4117;

    // 0x18229d6d0: imul rcx, rbx
    rcx = v4136;

    // 0x18229d6f9: sub rdx, rsi
    rdx = v4175;

    // 0x18229d6ff: add rcx, rsi
    rcx = v4144;

    // 0x18229d702: imul rax, r9
    rax = v4165;

    // 0x18229d719: imul rax, r12
    rax = v4228;

    // 0x18229d721: add rax, rcx
    rax = v4236;

    // 0x18229d732: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3140;

    // 0x18229d736: mov rax, rcx
    rax = v4272;

    // 0x18229d739: sub rax, r8
    rax = t11;

    // 0x18229d73c: imul rax, r15
    rax = v4276;

    // 0x18229d740: mov rax, qword ptr [rax + r8]
    rax = v3737;

    // 0x18229d75f: sub r8, rcx
    r8 = t12;

    // 0x18229d762: mov r9, rcx
    r9 = v4272;

    // 0x18229d765: sub r8, rsi
    r8 = t13;

    // 0x18229d772: add rax, r8
    rax = t14;

    // 0x18229d775: imul rax, r10
    rax = v4341;

    // 0x18229d789: sub rcx, rax
    rcx = t15;

    // 0x18229d796: add rdx, rcx
    rdx = t16;

    // 0x18229d799: add rsi, r9
    rsi = t17;

    // 0x18229d79c: add rsi, rax
    rsi = t18;

    // 0x18229d79f: imul rdx, r12
    rdx = v4380;

    // 0x18229d7a3: add rsi, rdx
    rsi = t19;

    // 0x18229d7b4: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3166;

    // 0x18229d7bb: mov rdx, rdi
    rdx = v4429;

    // 0x18229d7be: xor rdx, rax
    rdx = t20;

    // 0x18229d7c1: imul rdx, rax
    rdx = t21;

    // 0x18229d7c5: mov rcx, rdx
    rcx = v4440;

    // 0x18229d7c8: shr rcx, 0x3c
    rcx = t22;

    // 0x18229d7cc: mov rsi, rdx
    rsi = v4440;

    // 0x18229d7cf: shr rsi, 0x20
    rsi = t23;

    // 0x18229d7d3: shr rsi, cl
    rsi = t24;

    // 0x18229d7d6: xor rsi, rdx
    rsi = t25;

    // 0x18229d7d9: mov r10, rsi
    r10 = v4469;

    // 0x18229d7e6: mov rsi, rdi
    rsi = v4429;

    // 0x18229d7e9: mov r13, rdi
    r13 = v4429;

    // 0x18229d7ec: xor rsi, rdx
    rsi = t26;

    // 0x18229d7ef: imul rsi, rdx
    rsi = t27;

    // 0x18229d7f3: mov rcx, rsi
    rcx = v4491;

    // 0x18229d7f6: shr rcx, 0x3c
    rcx = t28;

    // 0x18229d7fa: mov r11, rsi
    r11 = v4491;

    // 0x18229d7fd: shr r11, 0x20
    r11 = t29;

    // 0x18229d801: shr r11, cl
    r11 = t30;

    // 0x18229d804: imul r10, rax
    r10 = t31;

    // 0x18229d808: xor r11, rsi
    r11 = t32;

    // 0x18229d80b: imul r11, rdx
    r11 = t33;

    // 0x18229d819: mov rdx, rdi
    rdx = v4429;

    // 0x18229d81c: xor rdx, rax
    rdx = t34;

    // 0x18229d81f: imul rdx, rax
    rdx = t35;

    // 0x18229d823: mov rcx, rdx
    rcx = v4546;

    // 0x18229d826: shr rcx, 0x3c
    rcx = t36;

    // 0x18229d82a: mov rsi, rdx
    rsi = v4546;

    // 0x18229d82d: shr rsi, 0x20
    rsi = t37;

    // 0x18229d831: shr rsi, cl
    rsi = t38;

    // 0x18229d834: xor rsi, rdx
    rsi = t39;

    // 0x18229d837: imul rsi, rax
    rsi = t40;

    // 0x18229d83b: xor rsi, r11
    rsi = t41;

    // 0x18229d848: xor r14, rsi
    r14 = t42;

    // 0x18229d855: mov rdx, rdi
    rdx = v4429;

    // 0x18229d858: xor rdx, rax
    rdx = t43;

    // 0x18229d85b: imul rdx, rax
    rdx = t44;

    // 0x18229d85f: mov rcx, rdx
    rcx = v4613;

    // 0x18229d862: shr rcx, 0x3c
    rcx = t45;

    // 0x18229d866: mov rsi, rdx
    rsi = v4613;

    // 0x18229d869: shr rsi, 0x20
    rsi = t46;

    // 0x18229d86d: shr rsi, cl
    rsi = t47;

    // 0x18229d870: xor rsi, rdx
    rsi = t48;

    // 0x18229d873: imul rsi, rax
    rsi = t49;

    // 0x18229d877: xor rsi, r11
    rsi = t50;

    // 0x18229d884: xor rcx, rsi
    rcx = t51;

    // 0x18229d887: mov rax, r10
    rax = v4520;

    // 0x18229d88a: xor rax, r11
    rax = t52;

    // 0x18229d89e: add r10, rax
    r10 = t53;

    // 0x18229d8a3: or rcx, r14
    rcx = t54;

    // 0x18229d8a6: sete al
    rax = t55;

    // 0x18229d8b3: mov rsi, rdi
    rsi = v4429;

    // 0x18229d8b6: xor rsi, rdx
    rsi = t56;

    // 0x18229d8b9: imul rsi, rdx
    rsi = t57;

    // 0x18229d8bd: mov rcx, rsi
    rcx = v4726;

    // 0x18229d8c0: shr rcx, 0x3c
    rcx = t58;

    // 0x18229d8c4: mov rdi, rsi
    rdi = v4726;

    // 0x18229d8c7: shr rdi, 0x20
    rdi = t59;

    // 0x18229d8cb: shr rdi, cl
    rdi = t60;

    // 0x18229d8ce: xor rdi, rsi
    rdi = t61;

    // 0x18229d8d1: imul rdi, rdx
    rdi = t62;

    // 0x18229d8d5: xor rdi, r11
    rdi = t63;

    // 0x18229d8eb: sete r9b
    r9 = t64;

    // 0x18229d8ef: and r9d, eax
    r9 = t65;

    // 0x18229d900: mov r8, qword ptr [rbp - 0x40]
    r8 = v3114;

    // 0x18229d904: mov rdx, r8
    rdx = v4808;

    // 0x18229d90e: mov rcx, rdx
    rcx = v4819;

    // 0x18229d915: mov r14, rdx
    r14 = v4819;

    // 0x18229d92c: mov rsi, r8
    rsi = v4808;

    // 0x18229d936: mov rcx, rsi
    rcx = v4866;

    // 0x18229d93d: mov r11, rsi
    r11 = v4866;

    // 0x18229d95f: mov rdx, r8
    rdx = v4808;

    // 0x18229d969: mov rcx, rdx
    rcx = v4928;

    // 0x18229d970: mov rsi, rdx
    rsi = v4928;

    // 0x18229d9ab: mov rdx, r8
    rdx = v4808;

    // 0x18229d9b5: mov rcx, rdx
    rcx = v5011;

    // 0x18229d9bc: mov rsi, rdx
    rsi = v5011;

    // 0x18229d9dd: imul r10, r9
    r10 = t66;

    // 0x18229d9e1: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2818;

    // 0x18229d9eb: mov rdx, rbx
    rdx = v3993;

    // 0x18229da01: sub r14, r10
    r14 = t67;

    // 0x18229da04: imul r14, rcx
    r14 = v5097;

    // 0x18229da15: mov rdi, rax
    rdi = v5120;

    // 0x18229da2d: mov rcx, r8
    rcx = v5149;

    // 0x18229da34: mov rsi, r8
    rsi = v5149;

    // 0x18229da3b: shr rsi, cl
    rsi = v5164;

    // 0x18229da4f: add r14, r10
    r14 = t68;

    // 0x18229da52: mov rcx, rsi
    rcx = v5189;

    // 0x18229da55: sub rcx, r14
    rcx = t69;

    // 0x18229da62: add r8, rcx
    r8 = t70;

    // 0x18229da73: mov rax, qword ptr [rbp - 0x28]
    rax = v3153;

    // 0x18229da77: mov rsi, rax
    rsi = v5241;

    // 0x18229da7a: xor rsi, rdx
    rsi = t71;

    // 0x18229da7d: imul rsi, rdx
    rsi = t72;

    // 0x18229da81: mov rcx, rsi
    rcx = v5252;

    // 0x18229da84: shr rcx, 0x3c
    rcx = t73;

    // 0x18229da88: mov r15, rsi
    r15 = v5252;

    // 0x18229da8b: shr r15, 0x20
    r15 = t74;

    // 0x18229da8f: shr r15, cl
    r15 = t75;

    // 0x18229da92: add r8, r14
    r8 = v5207;

    // 0x18229da95: xor r15, rsi
    r15 = t76;

    // 0x18229da98: imul r15, rdx
    r15 = t77;

    // 0x18229daa6: mov rsi, rax
    rsi = v5241;

    // 0x18229daa9: xor rsi, rdx
    rsi = t78;

    // 0x18229daac: imul rsi, rdx
    rsi = t79;

    // 0x18229dab0: mov rcx, rsi
    rcx = v5311;

    // 0x18229dab3: shr rcx, 0x3c
    rcx = t80;

    // 0x18229dab7: mov r11, rsi
    r11 = v5311;

    // 0x18229daba: shr r11, 0x20
    r11 = t81;

    // 0x18229dabe: shr r11, cl
    r11 = t82;

    // 0x18229dac1: xor r11, rsi
    r11 = t83;

    // 0x18229dac4: imul r11, rdx
    r11 = t84;

    // 0x18229dacb: mov r9, qword ptr [rbp - 0x10]
    r9 = v2910;

    // 0x18229dadc: sub r10, r8
    r10 = t85;

    // 0x18229dae9: imul r10, rcx
    r10 = v5364;

    // 0x18229daed: xor r15, r11
    r15 = t86;

    // 0x18229dafc: xor rbx, r15
    rbx = t87;

    // 0x18229daff: setne cl
    rcx = t88;

    // 0x18229db10: mov rsi, rax
    rsi = v5241;

    // 0x18229db13: xor rsi, rdx
    rsi = t89;

    // 0x18229db16: imul rsi, rdx
    rsi = t90;

    // 0x18229db1a: mov rcx, rsi
    rcx = v5436;

    // 0x18229db1d: shr rcx, 0x3c
    rcx = t91;

    // 0x18229db21: mov rdi, rsi
    rdi = v5436;

    // 0x18229db24: shr rdi, 0x20
    rdi = t92;

    // 0x18229db28: shr rdi, cl
    rdi = t93;

    // 0x18229db2b: xor rdi, rsi
    rdi = t94;

    // 0x18229db2e: imul rdi, rdx
    rdi = t95;

    // 0x18229db32: xor rdi, r11
    rdi = t96;

    // 0x18229db41: xor rcx, rdi
    rcx = t97;

    // 0x18229db44: setne dl
    rdx = t98;

    // 0x18229db4b: or rcx, rbx
    rcx = t99;

    // 0x18229db4e: sete r14b
    r14 = t100;

    // 0x18229db52: and r14b, r9b
    r14 = t101;

    // 0x18229db5f: mov rsi, rax
    rsi = v5241;

    // 0x18229db62: xor rsi, rdx
    rsi = t102;

    // 0x18229db65: imul rsi, rdx
    rsi = t103;

    // 0x18229db69: mov rcx, rsi
    rcx = v5539;

    // 0x18229db6c: shr rcx, 0x3c
    rcx = t104;

    // 0x18229db70: mov rdi, rsi
    rdi = v5539;

    // 0x18229db73: shr rdi, 0x20
    rdi = t105;

    // 0x18229db77: shr rdi, cl
    rdi = t106;

    // 0x18229db7a: xor rdi, rsi
    rdi = t107;

    // 0x18229db7d: imul rdi, rdx
    rdi = t108;

    // 0x18229db81: xor rdi, r11
    rdi = t109;

    // 0x18229db95: setne sil
    rsi = t110;

    // 0x18229db9d: sete dl
    rdx = t111;

    // 0x18229dba0: mov r9, rdx
    r9 = v5623;

    // 0x18229dbad: xor rax, rdx
    rax = t112;

    // 0x18229dbb0: imul rax, rdx
    rax = t113;

    // 0x18229dbb4: mov rcx, rax
    rcx = v5636;

    // 0x18229dbb7: shr rcx, 0x3c
    rcx = t114;

    // 0x18229dbbb: mov rsi, rax
    rsi = v5636;

    // 0x18229dbbe: mov rdi, rax
    rdi = v5636;

    // 0x18229dbc1: shr rsi, 0x20
    rsi = t115;

    // 0x18229dbc5: shr rsi, cl
    rsi = t116;

    // 0x18229dbc8: movzx ecx, r14b
    rcx = t117;

    // 0x18229dbcc: and r9d, ecx
    r9 = t118;

    // 0x18229dbcf: mov rax, r9
    rax = v5672;

    // 0x18229dbd6: xor rsi, rdi
    rsi = t119;

    // 0x18229dbd9: imul rsi, rdx
    rsi = t120;

    // 0x18229dbdd: xor rsi, r11
    rsi = t121;

    // 0x18229dbe7: mov r11, rsi
    r11 = v5703;

    // 0x18229dbea: sub r11, r8
    r11 = t122;

    // 0x18229dbed: sub r11, r10
    r11 = t123;

    // 0x18229dbfa: mov rsi, r13
    rsi = v4482;

    // 0x18229dbfd: xor rsi, rdx
    rsi = t124;

    // 0x18229dc00: imul rsi, rdx
    rsi = t125;

    // 0x18229dc04: mov rcx, rsi
    rcx = v5750;

    // 0x18229dc07: shr rcx, 0x3c
    rcx = t126;

    // 0x18229dc0b: mov rbx, rsi
    rbx = v5750;

    // 0x18229dc0e: shr rbx, 0x20
    rbx = t127;

    // 0x18229dc12: shr rbx, cl
    rbx = t128;

    // 0x18229dc1f: add rdi, r11
    rdi = t129;

    // 0x18229dc22: xor rbx, rsi
    rbx = t130;

    // 0x18229dc25: imul rbx, rdx
    rbx = t131;

    // 0x18229dc33: mov rsi, r13
    rsi = v4482;

    // 0x18229dc36: xor rsi, rdx
    rsi = t132;

    // 0x18229dc39: imul rsi, rdx
    rsi = t133;

    // 0x18229dc3d: mov rcx, rsi
    rcx = v5811;

    // 0x18229dc40: shr rcx, 0x3c
    rcx = t134;

    // 0x18229dc44: mov r11, rsi
    r11 = v5811;

    // 0x18229dc47: shr r11, 0x20
    r11 = t135;

    // 0x18229dc4b: shr r11, cl
    r11 = t136;

    // 0x18229dc4e: xor r11, rsi
    r11 = t137;

    // 0x18229dc51: imul r11, rdx
    r11 = t138;

    // 0x18229dc55: xor rbx, r11
    rbx = t139;

    // 0x18229dc62: xor r15, rbx
    r15 = t140;

    // 0x18229dc6f: mov rsi, r13
    rsi = v4482;

    // 0x18229dc72: xor rsi, rdx
    rsi = t141;

    // 0x18229dc75: imul rsi, rdx
    rsi = t142;

    // 0x18229dc79: mov rcx, rsi
    rcx = v5878;

    // 0x18229dc7c: shr rcx, 0x3c
    rcx = t143;

    // 0x18229dc80: mov r9, rsi
    r9 = v5878;

    // 0x18229dc83: shr r9, 0x20
    r9 = t144;

    // 0x18229dc87: shr r9, cl
    r9 = t145;

    // 0x18229dc8a: xor r9, rsi
    r9 = t146;

    // 0x18229dc8d: imul r9, rdx
    r9 = t147;

    // 0x18229dc91: xor r9, r11
    r9 = t148;

    // 0x18229dc9e: xor rcx, r9
    rcx = t149;

    // 0x18229dca1: imul rdi, rax
    rdi = t150;

    // 0x18229dca8: mov rax, qword ptr [rbp - 0x50]
    rax = v3924;

    // 0x18229dcae: lea rbx, [r10 + rdi]
    rbx = t151;

    // 0x18229dcb2: add rbx, r8
    rbx = t152;

    // 0x18229dcbf: sub r14, rbx
    r14 = t153;

    // 0x18229dcc9: imul r14, rdx
    r14 = v5961;

    // 0x18229dccd: or rcx, r15
    rcx = t154;

    // 0x18229dcd0: sete r15b
    r15 = t155;

    // 0x18229dcde: mov rsi, r13
    rsi = v4482;

    // 0x18229dce1: xor rsi, rdx
    rsi = t156;

    // 0x18229dce4: imul rsi, rdx
    rsi = t157;

    // 0x18229dce8: mov rcx, rsi
    rcx = v6006;

    // 0x18229dceb: shr rcx, 0x3c
    rcx = t158;

    // 0x18229dcef: mov r9, rsi
    r9 = v6006;

    // 0x18229dcf2: shr r9, 0x20
    r9 = t159;

    // 0x18229dcf6: shr r9, cl
    r9 = t160;

    // 0x18229dcf9: and r15b, al
    r15 = t161;

    // 0x18229dcfc: xor r9, rsi
    r9 = t162;

    // 0x18229dcff: imul r9, rdx
    r9 = t163;

    // 0x18229dd03: xor r9, r11
    r9 = t164;

    // 0x18229dd15: sete dl
    rdx = t165;

    // 0x18229dd18: mov rax, rdx
    rax = v6077;

    // 0x18229dd25: mov rdx, qword ptr [rbp - 8]
    rdx = v4408;

    // 0x18229dd29: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3027;

    // 0x18229dd2d: add rsi, qword ptr [rcx + rdx]
    rsi = v6085;

    // 0x18229dd3f: mov rsi, r13
    rsi = v4482;

    // 0x18229dd42: xor rsi, rdx
    rsi = t166;

    // 0x18229dd45: imul rsi, rdx
    rsi = t167;

    // 0x18229dd49: mov rcx, rsi
    rcx = v6117;

    // 0x18229dd4c: shr rcx, 0x3c
    rcx = t168;

    // 0x18229dd50: mov r9, rsi
    r9 = v6117;

    // 0x18229dd53: shr r9, 0x20
    r9 = t169;

    // 0x18229dd57: shr r9, cl
    r9 = t170;

    // 0x18229dd5a: movzx ecx, r15b
    rcx = t171;

    // 0x18229dd5e: mov r15, rax
    r15 = v6079;

    // 0x18229dd61: and r15d, ecx
    r15 = t172;

    // 0x18229dd68: xor r9, rsi
    r9 = t173;

    // 0x18229dd6b: imul r9, rdx
    r9 = t174;

    // 0x18229dd6f: xor r9, r11
    r9 = t175;

    // 0x18229dd72: sub r9, r8
    r9 = t176;

    // 0x18229dd75: sub r9, r10
    r9 = t177;

    // 0x18229dd78: sub r9, rdi
    r9 = t178;

    // 0x18229dd7b: sub r9, r14
    r9 = t179;

    // 0x18229dd88: add rax, r9
    rax = t180;

    // 0x18229dd8b: add rbx, qword ptr [rbp - 0x120]
    rbx = t181;

    // 0x18229dd92: add rbx, r14
    rbx = t182;

    // 0x18229dd9f: add rcx, rbx
    rcx = t183;

    // 0x18229dda2: imul rax, r15
    rax = t184;

    // 0x18229dda6: add rcx, rax
    rcx = t185;

    // 0x18229ddba: mov r8, r12
    r8 = v5071;

    // 0x18229ddc0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2986;

    // 0x18229ddc4: mov rcx, rdi
    rcx = v6291;

    // 0x18229ddd8: mov r12, qword ptr [rbp - 0x60]
    r12 = v2805;

    // 0x18229de03: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3127;

    // 0x18229de0a: imul r13, rcx
    r13 = t186;

    // 0x18229de18: imul rdx, rcx
    rdx = t187;

    // 0x18229de1c: lea r9, [rdi + rcx]
    r9 = t188;

    // 0x18229de2a: lea rsi, [r9 + rcx]
    rsi = t189;

    // 0x18229de2e: imul rsi, qword ptr [rbp - 0x30]
    rsi = t190;

    // 0x18229de33: mov r8, qword ptr [rbp - 0x40]
    r8 = v3114;

    // 0x18229de3a: sub r8, rsi
    r8 = t191;

    // 0x18229de3d: lea rbx, [r8 + rcx]
    rbx = t192;

    // 0x18229de41: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5077;

    // 0x18229de48: imul rbx, r15
    rbx = v6404;

    // 0x18229de4f: add rdx, rdi
    rdx = t193;

    // 0x18229de52: add rdi, r13
    rdi = t194;

    // 0x18229de55: sub rdi, rsi
    rdi = t195;

    // 0x18229de58: sub rdx, rsi
    rdx = t196;

    // 0x18229de5b: lea r11, [rsi + rbx]
    r11 = t197;

    // 0x18229de5f: sub r9, r11
    r9 = t198;

    // 0x18229de62: lea r10, [r9 + rcx]
    r10 = t199;

    // 0x18229de66: mov r14, qword ptr [rbp - 0x58]
    r14 = v5120;

    // 0x18229de6e: sub rdi, rbx
    rdi = t200;

    // 0x18229de71: sub rdx, rbx
    rdx = t201;

    // 0x18229de74: sub rcx, r10
    rcx = v6378;

    // 0x18229de77: add r8, rcx
    r8 = t202;

    // 0x18229de7a: sub r8, rbx
    r8 = t203;

    // 0x18229de7d: add rcx, r9
    rcx = t204;

    // 0x18229de80: mov rsi, r12
    rsi = v6316;

    // 0x18229de86: add rax, r11
    rax = t205;

    // 0x18229de89: sub rdi, r10
    rdi = v6470;

    // 0x18229de8c: sub rdx, r10
    rdx = v6478;

    // 0x18229de8f: add rax, r10
    rax = v6528;

    // 0x18229de92: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5372;

    // 0x18229de99: imul rdi, r9
    rdi = v6536;

    // 0x18229de9d: sub rdx, rdi
    rdx = t206;

    // 0x18229dea0: sub r8, rdi
    r8 = t207;

    // 0x18229dea3: sub rcx, rdi
    rcx = t208;

    // 0x18229dea6: add rax, rdi
    rax = t209;

    // 0x18229dea9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5672;

    // 0x18229dead: imul rdx, rdi
    rdx = t210;

    // 0x18229deb1: sub r8, rdx
    r8 = t211;

    // 0x18229deb4: sub rcx, rdx
    rcx = t212;

    // 0x18229deb7: add rax, rdx
    rax = t213;

    // 0x18229deba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5969;

    // 0x18229debe: imul r8, rdx
    r8 = v6604;

    // 0x18229dec2: sub rcx, r8
    rcx = t214;

    // 0x18229dec5: add rax, r8
    rax = t215;

    // 0x18229ded2: add r8, rax
    r8 = t216;

    // 0x18229ded5: mov r12, qword ptr [rbp - 8]
    r12 = v6153;

    // 0x18229ded9: imul rcx, r12
    rcx = t217;

    // 0x18229dedd: add r8, rcx
    r8 = t218;

    // 0x18229def9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3101;

    // 0x18229defd: add rcx, rax
    rcx = t219;

    // 0x18229df00: mov r10, r14
    r10 = v6464;

    // 0x18229df03: mov r8, r14
    r8 = v6464;

    // 0x18229df06: mov rbx, r15
    rbx = v6406;

    // 0x18229df09: or r8, r15
    r8 = v6406;

    // 0x18229df13: mov rax, rdx
    rax = v6628;

    // 0x18229df19: mov r15, r9
    r15 = v6560;

    // 0x18229df1c: mov r11, qword ptr [rbp - 0x30]
    r11 = v4788;

    // 0x18229df20: or rax, r11
    rax = t220;

    // 0x18229df23: or rax, rdi
    rax = t221;

    // 0x18229df26: or rax, r8
    rax = t222;

    // 0x18229df29: or rax, r12
    rax = t223;

    // 0x18229df2c: imul rcx, rax
    rcx = t224;

    // 0x18229df30: mov r12, rcx
    r12 = v6781;

    // 0x18229df33: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x18229df3a: mov r8, qword ptr [rbp - 0x98]
    r8 = v3048;

    // 0x18229df41: add rcx, r8
    rcx = t225;

    // 0x18229df44: imul rcx, rax
    rcx = t226;

    // 0x18229df5c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3069;

    // 0x18229df63: imul r11, r9
    r11 = t227;

    // 0x18229df67: mov r14, qword ptr [rbp - 0x20]
    r14 = v6087;

    // 0x18229df6b: sub r14, r11
    r14 = t228;

    // 0x18229df78: add r14, rax
    r14 = t229;

    // 0x18229df7b: mov rdx, r14
    rdx = v6839;

    // 0x18229df7e: imul rdx, rbx
    rdx = v6847;

    // 0x18229df82: sub r9, r11
    r9 = t230;

    // 0x18229df85: sub r9, rdx
    r9 = t231;

    // 0x18229df88: add r12, qword ptr [rbp - 0xe0]
    r12 = t232;

    // 0x18229df93: add rcx, rdi
    rcx = t233;

    // 0x18229df9d: mov rsi, r9
    rsi = v6861;

    // 0x18229dfa9: mov eax, r13d
    rax = t234;

    // 0x18229dfac: and eax, ecx
    rax = t235;

    // 0x18229dfb1: lea ebx, [r13 + 1]
    rbx = t236;

    // 0x18229dfbb: and ebx, ecx
    rbx = t237;

    // 0x18229dfbd: mov r12, r13
    r12 = v6366;

    // 0x18229dfc0: shr r12, 0x1a
    r12 = t238;

    // 0x18229dfc4: mov r10d, r12d
    r10 = t239;

    // 0x18229dfc7: and r10d, ecx
    r10 = t240;

    // 0x18229dfd3: mov r10d, r12d
    r10 = t241;

    // 0x18229dfd6: adc r10d, 0
    r10 = t242;

    // 0x18229dfde: shl r10d, 0x1a
    r10 = t243;

    // 0x18229dfe2: or r10d, ebx
    r10 = t244;

    // 0x18229dfe5: add r10, r8
    r10 = t245;

    // 0x18229dfe8: sub r10, r11
    r10 = t246;

    // 0x18229dfeb: sub r10, rsi
    r10 = v7033;

    // 0x18229dfee: sub r10, rdx
    r10 = t247;

    // 0x18229dff1: imul r10, r15
    r10 = v7049;

    // 0x18229dff5: sub r9, rsi
    r9 = v6861;

    // 0x18229dff8: sub r9, r10
    r9 = t248;

    // 0x18229dffb: add r11, rdi
    r11 = t249;

    // 0x18229dffe: mov r8, r14
    r8 = v6839;

    // 0x18229e001: sub r8, rsi
    r8 = v7085;

    // 0x18229e007: add r11, rdx
    r11 = t250;

    // 0x18229e00a: add r11, rsi
    r11 = v7103;

    // 0x18229e00d: mov rcx, r9
    rcx = v7069;

    // 0x18229e010: imul rcx, qword ptr [rbp - 0x10]
    rcx = t251;

    // 0x18229e015: sub r8, rcx
    r8 = t252;

    // 0x18229e018: sub r8, r10
    r8 = t253;

    // 0x18229e01b: add r11, r10
    r11 = t254;

    // 0x18229e01e: mov rdx, r9
    rdx = v7069;

    // 0x18229e021: sub rdx, rcx
    rdx = t255;

    // 0x18229e024: add r11, rcx
    r11 = t256;

    // 0x18229e027: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5969;

    // 0x18229e02b: imul r8, rsi
    r8 = v7133;

    // 0x18229e02f: sub rdx, r8
    rdx = t257;

    // 0x18229e032: add r11, r8
    r11 = t258;

    // 0x18229e035: mov rdi, qword ptr [rbp - 8]
    rdi = v6153;

    // 0x18229e039: imul rdx, rdi
    rdx = t259;

    // 0x18229e03d: add r11, rdx
    r11 = t260;

    // 0x18229e040: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2940;

    // 0x18229e047: or rcx, rsi
    rcx = v7167;

    // 0x18229e04a: or rcx, qword ptr [rbp - 0x78]
    rcx = t261;

    // 0x18229e04e: or rcx, qword ptr [rbp - 0x80]
    rcx = t262;

    // 0x18229e052: or rcx, qword ptr [rbp - 0x70]
    rcx = t263;

    // 0x18229e056: or rcx, rdi
    rcx = t264;

    // 0x18229e059: mov rdx, rcx
    rdx = v7233;

    // 0x18229e066: imul rcx, rdx
    rcx = t265;

    // 0x18229e074: add rdx, rcx
    rdx = t266;

    // 0x18229e077: imul rdx, qword ptr [rbp - 0x60]
    rdx = t267;

    // 0x18229e083: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3179;

    // 0x18229e08a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6687;

    // 0x18229e08e: lea r15, [rdx + rcx]
    r15 = t268;

    // 0x18229e092: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4788;

    // 0x18229e096: imul rdx, r15
    rdx = t269;

    // 0x18229e09e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3864;

    // 0x18229e0a9: sub rcx, rdx
    rcx = t270;

    // 0x18229e0b6: add rbx, rcx
    rbx = t271;

    // 0x18229e0b9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3192;

    // 0x18229e0c0: mov ecx, esi
    rcx = t272;

    // 0x18229e0c6: or ecx, r13d
    rcx = t273;

    // 0x18229e0c9: lea edi, [rsi + r13*2]
    rdi = t274;

    // 0x18229e0cd: sub edi, ecx
    rdi = t275;

    // 0x18229e0cf: lea edx, [rsi + r13]
    rdx = t276;

    // 0x18229e0d3: mov r10d, edx
    r10 = t276;

    // 0x18229e0d6: sub edx, ecx
    rdx = t277;

    // 0x18229e0d8: mov r14d, edx
    r14 = t277;

    // 0x18229e0db: and edx, dword ptr [rbp - 0xcc]
    rdx = t278;

    // 0x18229e0e1: inc edi
    rdi = t279;

    // 0x18229e0e3: mov r9d, edi
    r9 = t279;

    // 0x18229e0e6: sub edi, edx
    rdi = t280;

    // 0x18229e0e8: imul rbx, qword ptr [rbp - 0xb8]
    rbx = v7316;

    // 0x18229e0f7: mov rax, qword ptr [rbp - 0x20]
    rax = v7281;

    // 0x18229e0fb: add rax, rbx
    rax = t281;

    // 0x18229e102: sub r15, rax
    r15 = t282;

    // 0x18229e105: mov rax, r15
    rax = v7439;

    // 0x18229e119: and r10d, eax
    r10 = t283;

    // 0x18229e11c: and r14d, eax
    r14 = t284;

    // 0x18229e11f: and r9d, eax
    r9 = t285;

    // 0x18229e122: and edi, eax
    rdi = t286;

    // 0x18229e124: shr rsi, 0x1a
    rsi = t287;

    // 0x18229e128: lea ecx, [rsi + r12]
    rcx = t288;

    // 0x18229e12c: or r12d, esi
    r12 = t289;

    // 0x18229e13d: seta r8b
    r8 = t290;

    // 0x18229e141: add ecx, r8d
    rcx = t291;

    // 0x18229e144: mov edx, ecx
    rdx = t291;

    // 0x18229e146: and edx, eax
    rdx = t292;

    // 0x18229e14b: sub ecx, r12d
    rcx = t293;

    // 0x18229e154: seta r13b
    r13 = t294;

    // 0x18229e158: mov rax, qword ptr [rbp - 0x68]
    rax = v6990;

    // 0x18229e15c: and eax, 0x3f
    rax = t295;

    // 0x18229e164: seta bl
    rbx = t296;

    // 0x18229e167: lea edx, [r13 + rax]
    rdx = t297;

    // 0x18229e170: mov r14, rax
    r14 = v7599;

    // 0x18229e173: lea eax, [rdx + rcx]
    rax = t298;

    // 0x18229e176: sub ecx, ebx
    rcx = t299;

    // 0x18229e178: mov r10d, ecx
    r10 = t299;

    // 0x18229e17b: and ecx, r14d
    rcx = t300;

    // 0x18229e17e: sub eax, ebx
    rax = t301;

    // 0x18229e180: mov r12d, eax
    r12 = t301;

    // 0x18229e188: and r12d, edx
    r12 = t302;

    // 0x18229e18b: and r10d, edx
    r10 = t303;

    // 0x18229e199: seta dl
    rdx = t304;

    // 0x18229e19f: add ecx, edx
    rcx = t305;

    // 0x18229e1a1: sub eax, ecx
    rax = t306;

    // 0x18229e1a3: and r14d, eax
    r14 = t307;

    // 0x18229e1aa: shl rax, 0x1a
    rax = t308;

    // 0x18229e1ae: or rdi, rax
    rdi = t309;

    // 0x18229e1b1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3192;

    // 0x18229e1b8: shr r9, 0x34
    r9 = t310;

    // 0x18229e1bc: mov rax, qword ptr [rbp - 0x48]
    rax = v6366;

    // 0x18229e1c0: shr rax, 0x34
    rax = t311;

    // 0x18229e1c8: mov edx, r9d
    rdx = t312;

    // 0x18229e1cb: or edx, eax
    rdx = t313;

    // 0x18229e1d2: mov r14d, dword ptr [rbp - 0x14]
    r14 = t292;

    // 0x18229e1dd: seta al
    rax = t314;

    // 0x18229e1e0: add esi, r8d
    rsi = t315;

    // 0x18229e1eb: sete dl
    rdx = t316;

    // 0x18229e1ee: and edx, r8d
    rdx = t317;

    // 0x18229e1f1: or edx, eax
    rdx = t318;

    // 0x18229e1f9: sete sil
    rsi = t319;

    // 0x18229e1fd: and esi, r13d
    rsi = t320;

    // 0x18229e205: seta al
    rax = t321;

    // 0x18229e208: or eax, esi
    rax = t322;

    // 0x18229e20f: seta sil
    rsi = t323;

    // 0x18229e213: mov r8, qword ptr [rbp - 0x90]
    r8 = v7509;

    // 0x18229e21a: add r8d, ebx
    r8 = t324;

    // 0x18229e21d: neg r8d
    r8 = t325;

    // 0x18229e220: mov r10, r8
    r10 = v7949;

    // 0x18229e22d: sete r8b
    r8 = t326;

    // 0x18229e231: and r8d, ebx
    r8 = t327;

    // 0x18229e234: or r8d, esi
    r8 = t328;

    // 0x18229e23d: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x18229e244: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6261;

    // 0x18229e24f: mov r10, qword ptr [rbp - 0x38]
    r10 = v6869;

    // 0x18229e258: mov r10, qword ptr [rbp - 0x128]
    r10 = v6666;

    // 0x18229e264: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6888;

    // 0x18229e275: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7258;

    // 0x18229e284: mov r10, r12
    r10 = v8006;

    // 0x18229e287: seta sil
    rsi = t329;

    // 0x18229e28f: sete bl
    rbx = t330;

    // 0x18229e292: and ebx, dword ptr [rbp - 0x80]
    rbx = t331;

    // 0x18229e295: or ebx, esi
    rbx = t332;

    // 0x18229e297: add r8d, dword ptr [rbp - 0x78]
    r8 = t333;

    // 0x18229e29b: add r8d, ebx
    r8 = t334;

    // 0x18229e29e: add r9d, dword ptr [rbp - 0x48]
    r9 = t335;

    // 0x18229e2a2: add r9d, edx
    r9 = t336;

    // 0x18229e2a5: add r9d, eax
    r9 = t337;

    // 0x18229e2a8: sub r9d, r8d
    r9 = t338;

    // 0x18229e2b5: and rax, rdi
    rax = t339;

    // 0x18229e2b8: shl r9, 0x34
    r9 = t340;

    // 0x18229e2bc: add rax, r9
    rax = t341;

    // 0x18229e2c9: imul rcx, qword ptr [rbp - 0x118]
    rcx = t342;

    // 0x18229e2d1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6687;

    // 0x18229e2d5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7281;

    // 0x18229e2d9: sub rdx, rsi
    rdx = t343;

    // 0x18229e2dc: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7403;

    // 0x18229e2e3: sub rdx, r8
    rdx = t344;

    // 0x18229e2e6: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7449;

    // 0x18229e2ed: sub rdx, rdi
    rdx = v8218;

    // 0x18229e2f0: add rax, rdx
    rax = t345;

    // 0x18229e2f3: add rcx, rdx
    rcx = t346;

    // 0x18229e2f6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6295;

    // 0x18229e301: sub rdx, rsi
    rdx = t347;

    // 0x18229e304: sub rdx, r8
    rdx = t348;

    // 0x18229e307: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5372;

    // 0x18229e30e: imul rax, r13
    rax = v8236;

    // 0x18229e312: sub rcx, rax
    rcx = t349;

    // 0x18229e315: mov r12, qword ptr [rbp - 0x10]
    r12 = v5672;

    // 0x18229e319: imul rcx, r12
    rcx = t350;

    // 0x18229e31d: sub rdx, rdi
    rdx = v8270;

    // 0x18229e320: sub rdx, rax
    rdx = t351;

    // 0x18229e323: sub rdx, rcx
    rdx = t352;

    // 0x18229e326: mov rsi, rdx
    rsi = v8314;

    // 0x18229e333: add rdx, rsi
    rdx = t353;

    // 0x18229e336: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6326;

    // 0x18229e33d: add rsi, qword ptr [rbp - 0x60]
    rsi = t354;

    // 0x18229e341: sub r15, rdi
    r15 = v7439;

    // 0x18229e344: add rsi, rdi
    rsi = v8336;

    // 0x18229e347: sub r15, rax
    r15 = t355;

    // 0x18229e34a: add rsi, rax
    rsi = t356;

    // 0x18229e34d: sub r15, rcx
    r15 = t357;

    // 0x18229e350: add rsi, rcx
    rsi = t358;

    // 0x18229e353: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5969;

    // 0x18229e357: imul rdx, rbx
    rdx = v8326;

    // 0x18229e35b: sub r15, rdx
    r15 = t359;

    // 0x18229e35e: add rsi, rdx
    rsi = t360;

    // 0x18229e361: mov r11, qword ptr [rbp - 8]
    r11 = v6153;

    // 0x18229e365: imul r15, r11
    r15 = t361;

    // 0x18229e369: add rsi, r15
    rsi = t362;

    // 0x18229e373: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3166;

    // 0x18229e37a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3192;

    // 0x18229e381: sub r14, rdi
    r14 = t363;

    // 0x18229e38e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4788;

    // 0x18229e392: imul rax, rdx
    rax = t364;

    // 0x18229e3a0: imul rcx, rdx
    rcx = t365;

    // 0x18229e3a4: imul rdx, r14
    rdx = t366;

    // 0x18229e3a8: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4288;

    // 0x18229e3af: sub rsi, rdi
    rsi = t367;

    // 0x18229e3b2: lea r8, [rdx + rdi]
    r8 = t368;

    // 0x18229e3b6: sub rsi, rdx
    rsi = t369;

    // 0x18229e3b9: sub r14, rdx
    r14 = t370;

    // 0x18229e3bc: mov rdx, rsi
    rdx = v8481;

    // 0x18229e3bf: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5077;

    // 0x18229e3c6: imul rdx, r9
    rdx = v8497;

    // 0x18229e3ca: add r8, rdx
    r8 = t371;

    // 0x18229e3cd: sub r14, rdx
    r14 = t372;

    // 0x18229e3d0: sub rsi, rdx
    rsi = t373;

    // 0x18229e3d3: mov r10, rsi
    r10 = v8521;

    // 0x18229e3d6: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5189;

    // 0x18229e3dd: sub rdx, qword ptr [rbp - 0x100]
    rdx = t374;

    // 0x18229e3ee: add rdi, rdx
    rdi = t375;

    // 0x18229e3fb: add rdx, rcx
    rdx = t376;

    // 0x18229e3fe: imul rdx, r9
    rdx = v8553;

    // 0x18229e406: mov r9, qword ptr [rbp - 0x58]
    r9 = v5120;

    // 0x18229e40e: sub rcx, rdx
    rcx = t377;

    // 0x18229e41b: add r15, rcx
    r15 = t378;

    // 0x18229e422: or r9, r13
    r9 = v8278;

    // 0x18229e425: or r9, r12
    r9 = t379;

    // 0x18229e428: mov rdx, r14
    rdx = v8513;

    // 0x18229e42b: imul r9, r14
    r9 = t380;

    // 0x18229e42f: add r8, r9
    r8 = t381;

    // 0x18229e432: sub r10, r9
    r10 = t382;

    // 0x18229e435: sub rdx, r9
    rdx = t383;

    // 0x18229e438: mov r9, rdx
    r9 = v8640;

    // 0x18229e43b: mov rdx, rbx
    rdx = v8392;

    // 0x18229e43e: imul r10, rbx
    r10 = v8632;

    // 0x18229e442: add r8, r10
    r8 = t384;

    // 0x18229e445: sub r9, r10
    r9 = t385;

    // 0x18229e448: imul r9, r11
    r9 = t386;

    // 0x18229e44c: add r9, r8
    r9 = t387;

    // 0x18229e44f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2673;

    // 0x18229e45d: mov r11, qword ptr [rbp - 0x110]
    r11 = v3205;

    // 0x18229e464: mov r8, qword ptr [rbp - 0x160]
    r8 = v3696;

    // 0x18229e46b: sub r8, r11
    r8 = v8699;

    // 0x18229e46e: imul r8, qword ptr [rbp - 0x88]
    r8 = v8701;

    // 0x18229e476: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4150;

    // 0x18229e480: imul rbx, r13
    rbx = v8715;

    // 0x18229e495: sub r8, rbx
    r8 = v8737;

    // 0x18229e49f: mov r10, rbx
    r10 = v8751;

    // 0x18229e4a2: sub r10, r11
    r10 = v8759;

    // 0x18229e4af: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2818;

    // 0x18229e4b9: add r10, r11
    r10 = v8773;

    // 0x18229e4c0: sub r10, r8
    r10 = v8780;

    // 0x18229e4d0: add r9, r8
    r9 = v8788;

    // 0x18229e4d3: sub rbx, r8
    rbx = v8751;

    // 0x18229e4d6: imul r11, rdx
    r11 = v8802;

    // 0x18229e4da: add r9, r11
    r9 = v8826;

    // 0x18229e4e0: mov rdx, qword ptr [rbp - 8]
    rdx = v6153;

    // 0x18229e4e4: imul rbx, rdx
    rbx = t388;

    // 0x18229e4e8: add rbx, r9
    rbx = t389;

    // 0x18229e4ff: mov r14, qword ptr [rbp - 0x100]
    r14 = v4671;

    // 0x18229e506: lea r9, [r14 + rdi]
    r9 = v8880;

    // 0x18229e50a: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3088;

    // 0x18229e511: add r14, rbx
    r14 = t390;

    // 0x18229e514: lea r10, [r9 + rbx]
    r10 = t391;

    // 0x18229e518: mov r11, qword ptr [rbp - 0x158]
    r11 = v3840;

    // 0x18229e522: add rax, r11
    rax = t392;

    // 0x18229e525: sub r11, r10
    r11 = t393;

    // 0x18229e535: add r10, r11
    r10 = t394;

    // 0x18229e538: mov r8, qword ptr [rbp - 0x130]
    r8 = v5703;

    // 0x18229e53f: sub r8, r9
    r8 = t395;

    // 0x18229e542: imul r10, r13
    r10 = v8932;

    // 0x18229e546: sub r8, r10
    r8 = t396;

    // 0x18229e549: mov r9, r8
    r9 = v8954;

    // 0x18229e556: add r8, r9
    r8 = t397;

    // 0x18229e559: mov r9, r14
    r9 = v8886;

    // 0x18229e55c: add r9, rdi
    r9 = v8974;

    // 0x18229e55f: add r9, r10
    r9 = t398;

    // 0x18229e56c: add rdi, r9
    rdi = t399;

    // 0x18229e56f: mov r9, qword ptr [rbp - 0x10]
    r9 = v5672;

    // 0x18229e573: imul r8, r9
    r8 = t400;

    // 0x18229e577: add rdi, r8
    rdi = t401;

    // 0x18229e595: sub rcx, r15
    rcx = v8582;

    // 0x18229e5a2: add rdi, rcx
    rdi = t402;

    // 0x18229e5a5: imul rdi, r13
    rdi = v9058;

    // 0x18229e5a9: sub rcx, rdi
    rcx = t403;

    // 0x18229e5b6: add r8, rcx
    r8 = t404;

    // 0x18229e5b9: imul r8, r9
    r8 = t405;

    // 0x18229e5bd: sub rcx, r8
    rcx = t406;

    // 0x18229e5ca: add r9, rcx
    r9 = t407;

    // 0x18229e5cd: imul r9, qword ptr [rbp - 0x28]
    r9 = v9102;

    // 0x18229e5d2: sub rcx, r9
    rcx = t408;

    // 0x18229e5df: add r10, rcx
    r10 = t409;

    // 0x18229e5e2: imul r10, rdx
    r10 = t410;

    // 0x18229e5e6: add rax, qword ptr [rbp - 0x38]
    rax = t411;

    // 0x18229e5ea: add rax, r15
    rax = v9136;

    // 0x18229e5ed: add rax, rdi
    rax = t412;

    // 0x18229e5f0: add rax, r8
    rax = t413;

    // 0x18229e5f3: add rax, r9
    rax = t414;

    // 0x18229e5f6: add rax, r10
    rax = t415;

    // 0x18229e603: add rcx, rax
    rcx = t416;

    // 0x18229e606: add rcx, qword ptr [rbp - 0xf8]
    rcx = t417;

    // 0x18229e60d: mov r12, rsi
    r12 = v8684;

    // 0x18229e617: pop rbp
    rbp = v2057;

    // 0x182223ba5: mov rsp, r12
    rsp = v9202;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v8021;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v8034;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v8047;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7195;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v8420;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v8676;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v8852;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v9284;

    // 0x18005c632: mov rsi, rdx
    rsi = v9238;

    // 0x18005c635: imul rsi, r11
    rsi = t418;

    // 0x18005c639: mov rax, rsi
    rax = v9350;

    // 0x18005c63c: shr rax, 0x20
    rax = t419;

    // 0x18005c640: mov rcx, rsi
    rcx = v9350;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t420;

    // 0x18005c647: shr rax, cl
    rax = t421;

    // 0x18005c64a: xor rax, rsi
    rax = t422;

    // 0x18005c64d: imul rax, r11
    rax = t423;

    // 0x18005c651: xor rax, rdx
    rax = t424;

    // 0x18005c65e: imul rdx, rax
    rdx = t425;

    // 0x18005c66c: xor rcx, rdx
    rcx = t426;

    // 0x18005c67e: imul rax, rdx
    rax = t427;

    // 0x18005c68c: xor rsi, rax
    rsi = t428;

    // 0x18005c68f: mov r11, rcx
    r11 = v9405;

    // 0x18005c697: mov rax, r11
    rax = v9435;

    // 0x18005c69a: mul r10
    rax = t429;
    rdx = t430;

    // 0x18005c69d: div r8
    rax = t431;
    rdx = t432;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t433;
    *(uint8_t*)0x7fff001fee4e = t434;
    *(uint8_t*)0x7fff001fee4d = t435;
    *(uint8_t*)0x7fff001fee4c = t436;
    *(uint8_t*)0x7fff001fee4b = t437;
    *(uint8_t*)0x7fff001fee4a = t438;
    *(uint8_t*)0x7fff001fee49 = t439;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t440;
    *(uint8_t*)0x7fff001fee6e = t441;
    *(uint8_t*)0x7fff001fee6d = t442;
    *(uint8_t*)0x7fff001fee6c = t443;
    *(uint8_t*)0x7fff001fee6b = t444;
    *(uint8_t*)0x7fff001fee6a = t445;
    *(uint8_t*)0x7fff001fee69 = t446;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t454;
    *(uint8_t*)0x7fff001fee7e = t455;
    *(uint8_t*)0x7fff001fee7d = t456;
    *(uint8_t*)0x7fff001fee7c = t457;
    *(uint8_t*)0x7fff001fee7b = t458;
    *(uint8_t*)0x7fff001fee7a = t459;
    *(uint8_t*)0x7fff001fee79 = t460;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t468;
    *(uint8_t*)0x7fff001feeae = t469;
    *(uint8_t*)0x7fff001feead = t470;
    *(uint8_t*)0x7fff001feeac = t471;
    *(uint8_t*)0x7fff001feeab = t472;
    *(uint8_t*)0x7fff001feeaa = t473;
    *(uint8_t*)0x7fff001feea9 = t474;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t475;
    *(uint8_t*)0x7fff001fef1e = t476;
    *(uint8_t*)0x7fff001fef1d = t477;
    *(uint8_t*)0x7fff001fef1c = t478;
    *(uint8_t*)0x7fff001fef1b = t479;
    *(uint8_t*)0x7fff001fef1a = t480;
    *(uint8_t*)0x7fff001fef19 = t481;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t482;
    *(uint8_t*)0x7fff001fef5e = t483;
    *(uint8_t*)0x7fff001fef5d = t484;
    *(uint8_t*)0x7fff001fef5c = t485;
    *(uint8_t*)0x7fff001fef5b = t486;
    *(uint8_t*)0x7fff001fef5a = t487;
    *(uint8_t*)0x7fff001fef59 = t488;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t489;
    *(uint8_t*)0x7fff001fef76 = t490;
    *(uint8_t*)0x7fff001fef75 = t491;
    *(uint8_t*)0x7fff001fef74 = t492;
    *(uint8_t*)0x7fff001fef73 = t493;
    *(uint8_t*)0x7fff001fef72 = t494;
    *(uint8_t*)0x7fff001fef71 = t495;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t496;
    *(uint8_t*)0x7fff001fefa6 = t497;
    *(uint8_t*)0x7fff001fefa5 = t498;
    *(uint8_t*)0x7fff001fefa4 = t499;
    *(uint8_t*)0x7fff001fefa3 = t500;
    *(uint8_t*)0x7fff001fefa2 = t501;
    *(uint8_t*)0x7fff001fefa1 = t502;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t503;
    *(uint8_t*)0x7fff001fefae = t504;
    *(uint8_t*)0x7fff001fefad = t505;
    *(uint8_t*)0x7fff001fefac = t506;
    *(uint8_t*)0x7fff001fefab = t507;
    *(uint8_t*)0x7fff001fefaa = t508;
    *(uint8_t*)0x7fff001fefa9 = t509;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182225221: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18224bcc9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18224bcda: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18229d256: push rbp
    *(uint8_t*)0x7fff001fee37 = t489;
    *(uint8_t*)0x7fff001fee36 = t490;
    *(uint8_t*)0x7fff001fee35 = t491;
    *(uint8_t*)0x7fff001fee34 = t492;
    *(uint8_t*)0x7fff001fee33 = t493;
    *(uint8_t*)0x7fff001fee32 = t494;
    *(uint8_t*)0x7fff001fee31 = t495;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18229d266: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t510;
    *(uint8_t*)0x7fff001fed76 = t511;
    *(uint8_t*)0x7fff001fed75 = t512;
    *(uint8_t*)0x7fff001fed74 = t513;
    *(uint8_t*)0x7fff001fed73 = t514;
    *(uint8_t*)0x7fff001fed72 = t515;
    *(uint8_t*)0x7fff001fed71 = t516;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x18229d275: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x18229d298: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1953c41ca786ddb0;

    // 0x18229d2a9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7bf35a680c3d725b;

    // 0x18229d2bc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7bf35a680c3d725c;

    // 0x18229d2c5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2878;

    // 0x18229d2d6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6117ee9a937c3cf6;

    // 0x18229d2dd: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x18229d2ed: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6117ee9a937c3cf5;

    // 0x18229d2f3: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2940;

    // 0x18229d305: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2969;

    // 0x18229d310: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2986;

    // 0x18229d321: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x32;
    *(uint8_t*)0x7fff001fed8e = 0x5e;
    *(uint8_t*)0x7fff001fed8d = 0x65;
    *(uint8_t*)0x7fff001fed8c = 0x28;
    *(uint64_t*)0x7fff001fed88 = v3007;

    // 0x18229d32e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3027;

    // 0x18229d33f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3048;

    // 0x18229d34e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t517;
    *(uint8_t*)0x7fff001fed96 = t518;
    *(uint8_t*)0x7fff001fed95 = t519;
    *(uint8_t*)0x7fff001fed94 = t520;
    *(uint8_t*)0x7fff001fed93 = t521;
    *(uint8_t*)0x7fff001fed92 = t522;
    *(uint8_t*)0x7fff001fed91 = t523;
    *(uint64_t*)0x7fff001fed90 = v3069;

    // 0x18229d359: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xe3;
    *(uint8_t*)0x7fff001fed16 = 0x7;
    *(uint8_t*)0x7fff001fed15 = 0x32;
    *(uint8_t*)0x7fff001fed14 = 0x7b;
    *(uint8_t*)0x7fff001fed13 = 0x41;
    *(uint8_t*)0x7fff001fed12 = 0xa4;
    *(uint8_t*)0x7fff001fed11 = 0xcb;
    *(uint64_t*)0x7fff001fed10 = v3088;

    // 0x18229d365: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t524;
    *(uint8_t*)0x7fff001fedfe = t525;
    *(uint8_t*)0x7fff001fedfd = t526;
    *(uint8_t*)0x7fff001fedfc = t527;
    *(uint8_t*)0x7fff001fedfb = t528;
    *(uint8_t*)0x7fff001fedfa = t529;
    *(uint8_t*)0x7fff001fedf9 = t530;
    *(uint64_t*)0x7fff001fedf8 = v3101;

    // 0x18229d36e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3114;

    // 0x18229d377: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t531;
    *(uint8_t*)0x7fff001fedae = t532;
    *(uint8_t*)0x7fff001fedad = t533;
    *(uint8_t*)0x7fff001fedac = t534;
    *(uint8_t*)0x7fff001fedab = t535;
    *(uint8_t*)0x7fff001fedaa = t536;
    *(uint8_t*)0x7fff001feda9 = t537;
    *(uint64_t*)0x7fff001feda8 = v3127;

    // 0x18229d383: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t538;
    *(uint8_t*)0x7fff001fee06 = t539;
    *(uint8_t*)0x7fff001fee05 = t540;
    *(uint8_t*)0x7fff001fee04 = t541;
    *(uint8_t*)0x7fff001fee03 = t542;
    *(uint8_t*)0x7fff001fee02 = t543;
    *(uint8_t*)0x7fff001fee01 = t544;
    *(uint64_t*)0x7fff001fee00 = v3140;

    // 0x18229d38f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t545;
    *(uint8_t*)0x7fff001fee0e = t546;
    *(uint8_t*)0x7fff001fee0d = t547;
    *(uint8_t*)0x7fff001fee0c = t548;
    *(uint8_t*)0x7fff001fee0b = t549;
    *(uint8_t*)0x7fff001fee0a = t550;
    *(uint8_t*)0x7fff001fee09 = t551;
    *(uint64_t*)0x7fff001fee08 = v3153;

    // 0x18229d39b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t552;
    *(uint8_t*)0x7fff001fed4e = t553;
    *(uint8_t*)0x7fff001fed4d = t554;
    *(uint8_t*)0x7fff001fed4c = t555;
    *(uint8_t*)0x7fff001fed4b = t556;
    *(uint8_t*)0x7fff001fed4a = t557;
    *(uint8_t*)0x7fff001fed49 = t558;
    *(uint64_t*)0x7fff001fed48 = v3166;

    // 0x18229d3aa: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t559;
    *(uint8_t*)0x7fff001fed1e = t560;
    *(uint8_t*)0x7fff001fed1d = t561;
    *(uint8_t*)0x7fff001fed1c = t562;
    *(uint8_t*)0x7fff001fed1b = t563;
    *(uint8_t*)0x7fff001fed1a = t564;
    *(uint8_t*)0x7fff001fed19 = t565;
    *(uint64_t*)0x7fff001fed18 = v3179;

    // 0x18229d3b9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t566;
    *(uint8_t*)0x7fff001fed6e = t567;
    *(uint8_t*)0x7fff001fed6d = t568;
    *(uint8_t*)0x7fff001fed6c = t569;
    *(uint8_t*)0x7fff001fed6b = t570;
    *(uint8_t*)0x7fff001fed6a = t571;
    *(uint8_t*)0x7fff001fed69 = t572;
    *(uint64_t*)0x7fff001fed68 = v3192;

    // 0x18229d3c8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3205;

    // 0x18229d3e1: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x18229d404: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x18;

    // 0x18229d425: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229d44a: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229d482: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229d49a: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229d512: mov qword ptr [r15 + rax], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x39;
    *(uint64_t*)0x18 = v3633;

    // 0x18229d54d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xbe;
    *(uint8_t*)0x7fff001fecd6 = 0xe6;
    *(uint8_t*)0x7fff001fecd5 = 0x12;
    *(uint8_t*)0x7fff001fecd4 = 0xc1;
    *(uint8_t*)0x7fff001fecd3 = 0x29;
    *(uint8_t*)0x7fff001fecd2 = 0x2e;
    *(uint8_t*)0x7fff001fecd1 = 0x35;
    *(uint64_t*)0x7fff001fecd0 = v3696;

    // 0x18229d56d: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7 = 0x4a;
    *(uint8_t*)0x6 = 0x3a;
    *(uint8_t*)0x5 = 0x1c;
    *(uint8_t*)0x4 = 0x46;
    *(uint8_t*)0x3 = 0x1;
    *(uint8_t*)0x2 = 0x48;
    *(uint8_t*)0x1 = 0xff;
    *(uint64_t*)0x0 = v3737;

    // 0x18229d5d5: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3864;

    // 0x18229d5e9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xdb;
    *(uint8_t*)0x7fff001fecf6 = 0x19;
    *(uint8_t*)0x7fff001fecf5 = 0xdc;
    *(uint8_t*)0x7fff001fecf4 = 0xd8;
    *(uint8_t*)0x7fff001fecf3 = 0x28;
    *(uint8_t*)0x7fff001fecf2 = 0xe4;
    *(uint8_t*)0x7fff001fecf1 = 0xe7;
    *(uint64_t*)0x7fff001fecf0 = v3884;

    // 0x18229d621: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x1821d39c7 = 0x0;
    *(uint8_t*)0x1821d39c6 = 0x0;
    *(uint8_t*)0x1821d39c5 = 0x0;
    *(uint8_t*)0x1821d39c4 = 0x0;
    *(uint8_t*)0x1821d39c3 = 0xff;
    *(uint8_t*)0x1821d39c2 = 0x5a;
    *(uint8_t*)0x1821d39c1 = 0xdc;
    *(uint64_t*)0x1821d39c0 = v3936;

    // 0x18229d660: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xbd;
    *(uint64_t*)0x7fff001fecd8 = v3840;

    // 0x18229d6e2: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4150;

    // 0x18229d71d: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3924;

    // 0x18229d72e: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x1821d39cf = 0x0;
    *(uint8_t*)0x1821d39ce = 0x0;
    *(uint8_t*)0x1821d39cd = 0x0;
    *(uint8_t*)0x1821d39cc = 0x0;
    *(uint8_t*)0x1821d39cb = 0x57;
    *(uint8_t*)0x1821d39ca = 0x74;
    *(uint8_t*)0x1821d39c9 = 0x72;
    *(uint64_t*)0x1821d39c8 = v4251;

    // 0x18229d744: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x4a;
    *(uint8_t*)0x7fff001fecee = 0x3a;
    *(uint8_t*)0x7fff001feced = 0x1c;
    *(uint8_t*)0x7fff001fecec = 0x46;
    *(uint8_t*)0x7fff001feceb = 0x1;
    *(uint8_t*)0x7fff001fecea = 0x48;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v4288;

    // 0x18229d755: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xda;
    *(uint8_t*)0x7fff001fed46 = 0xb7;
    *(uint8_t*)0x7fff001fed45 = 0x65;
    *(uint8_t*)0x7fff001fed44 = 0xc3;
    *(uint8_t*)0x7fff001fed43 = 0xcb;
    *(uint8_t*)0x7fff001fed42 = 0x15;
    *(uint8_t*)0x7fff001fed41 = 0x1d;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x18229d7a6: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t573;
    *(uint8_t*)0x7fff001fee2e = t574;
    *(uint8_t*)0x7fff001fee2d = t575;
    *(uint8_t*)0x7fff001fee2c = t576;
    *(uint8_t*)0x7fff001fee2b = t577;
    *(uint8_t*)0x7fff001fee2a = t578;
    *(uint8_t*)0x7fff001fee29 = t579;
    *(uint64_t*)0x7fff001fee28 = v4408;

    // 0x18229d88d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t580;
    *(uint8_t*)0x7fff001fed36 = t581;
    *(uint8_t*)0x7fff001fed35 = t582;
    *(uint8_t*)0x7fff001fed34 = t583;
    *(uint8_t*)0x7fff001fed33 = t584;
    *(uint8_t*)0x7fff001fed32 = t585;
    *(uint8_t*)0x7fff001fed31 = t586;
    *(uint64_t*)0x7fff001fed30 = v4671;

    // 0x18229d8e2: cmp rdi, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x18229d8ef: and r9d, eax
    *(bytes<0>*)<sym> = t588;

    // 0x18229d8f2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t589;
    *(uint8_t*)0x7fff001fee06 = t590;
    *(uint8_t*)0x7fff001fee05 = t591;
    *(uint8_t*)0x7fff001fee04 = t592;
    *(uint8_t*)0x7fff001fee03 = t593;
    *(uint8_t*)0x7fff001fee02 = t594;
    *(uint8_t*)0x7fff001fee01 = t595;
    *(uint64_t*)0x7fff001fee00 = v4788;

    // 0x18229d9f0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5077;

    // 0x18229da18: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5120;

    // 0x18229da48: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x8d;
    *(uint8_t*)0x7fff001fecfe = 0x50;
    *(uint8_t*)0x7fff001fecfd = 0xd1;
    *(uint8_t*)0x7fff001fecfc = 0x30;
    *(uint8_t*)0x7fff001fecfb = 0x7;
    *(uint8_t*)0x7fff001fecfa = 0x40;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v5189;

    // 0x18229dae2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5372;

    // 0x18229db02: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5412;

    // 0x18229db47: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5499;

    // 0x18229db92: cmp rdi, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x18229db99: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5610;

    // 0x18229dbc8: movzx ecx, r14b
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x18229dbcc: and r9d, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x18229dbd2: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t600;
    *(uint8_t*)0x7fff001fee26 = t601;
    *(uint8_t*)0x7fff001fee25 = t602;
    *(uint8_t*)0x7fff001fee24 = t603;
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint64_t*)0x7fff001fee20 = v5672;

    // 0x18229dbe0: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t607;
    *(uint8_t*)0x7fff001fed06 = t608;
    *(uint8_t*)0x7fff001fed05 = t609;
    *(uint8_t*)0x7fff001fed04 = t610;
    *(uint8_t*)0x7fff001fed03 = t611;
    *(uint8_t*)0x7fff001fed02 = t612;
    *(uint8_t*)0x7fff001fed01 = t613;
    *(uint64_t*)0x7fff001fed00 = v5703;

    // 0x18229dcc5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5969;

    // 0x18229dd12: cmp r9, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x18229dd31: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6087;

    // 0x18229dd5a: movzx ecx, r15b
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x18229dd61: and r15d, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x18229dd64: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t618;
    *(uint8_t*)0x7fff001fee2e = t619;
    *(uint8_t*)0x7fff001fee2d = t620;
    *(uint8_t*)0x7fff001fee2c = t621;
    *(uint8_t*)0x7fff001fee2b = t622;
    *(uint8_t*)0x7fff001fee2a = t623;
    *(uint8_t*)0x7fff001fee29 = t624;
    *(uint64_t*)0x7fff001fee28 = v6153;

    // 0x18229dda9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t625;
    *(uint8_t*)0x7fff001fed3e = t626;
    *(uint8_t*)0x7fff001fed3d = t627;
    *(uint8_t*)0x7fff001fed3c = t628;
    *(uint8_t*)0x7fff001fed3b = t629;
    *(uint8_t*)0x7fff001fed3a = t630;
    *(uint8_t*)0x7fff001fed39 = t631;
    *(uint64_t*)0x7fff001fed38 = v6261;

    // 0x18229ddca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xe;
    *(uint8_t*)0x7fff001fede6 = 0x6d;
    *(uint8_t*)0x7fff001fede5 = 0x5e;
    *(uint8_t*)0x7fff001fede4 = 0xd;
    *(uint8_t*)0x7fff001fede3 = 0x7b;
    *(uint8_t*)0x7fff001fede2 = 0x81;
    *(uint8_t*)0x7fff001fede1 = 0x1f;
    *(uint64_t*)0x7fff001fede0 = v6295;

    // 0x18229dde2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x7f;
    *(uint8_t*)0x7fff001fed56 = 0xc6;
    *(uint8_t*)0x7fff001fed55 = 0x30;
    *(uint8_t*)0x7fff001fed54 = 0x6d;
    *(uint8_t*)0x7fff001fed53 = 0x44;
    *(uint8_t*)0x7fff001fed52 = 0x6c;
    *(uint8_t*)0x7fff001fed51 = 0xb4;
    *(uint64_t*)0x7fff001fed50 = v6326;

    // 0x18229dee0: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t632;
    *(uint8_t*)0x7fff001fed0e = t633;
    *(uint8_t*)0x7fff001fed0d = t634;
    *(uint8_t*)0x7fff001fed0c = t635;
    *(uint8_t*)0x7fff001fed0b = t636;
    *(uint8_t*)0x7fff001fed0a = t637;
    *(uint8_t*)0x7fff001fed09 = t638;
    *(uint64_t*)0x7fff001fed08 = v6666;

    // 0x18229def5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x80;
    *(uint8_t*)0x7fff001fedf6 = 0x39;
    *(uint8_t*)0x7fff001fedf5 = 0xcf;
    *(uint8_t*)0x7fff001fedf4 = 0x92;
    *(uint8_t*)0x7fff001fedf3 = 0xbb;
    *(uint8_t*)0x7fff001fedf2 = 0x93;
    *(uint8_t*)0x7fff001fedf1 = 0x4b;
    *(uint64_t*)0x7fff001fedf0 = v6687;

    // 0x18229df0c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6722;

    // 0x18229df8f: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t639;
    *(uint8_t*)0x7fff001fedfe = t640;
    *(uint8_t*)0x7fff001fedfd = t641;
    *(uint8_t*)0x7fff001fedfc = t642;
    *(uint8_t*)0x7fff001fedfb = t643;
    *(uint8_t*)0x7fff001fedfa = t644;
    *(uint8_t*)0x7fff001fedf9 = t645;
    *(uint64_t*)0x7fff001fedf8 = v6869;

    // 0x18229df96: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t646;
    *(uint8_t*)0x7fff001fed76 = t647;
    *(uint8_t*)0x7fff001fed75 = t648;
    *(uint8_t*)0x7fff001fed74 = t649;
    *(uint8_t*)0x7fff001fed73 = t650;
    *(uint8_t*)0x7fff001fed72 = t651;
    *(uint8_t*)0x7fff001fed71 = t652;
    *(uint64_t*)0x7fff001fed70 = v6888;

    // 0x18229dfa9: mov eax, r13d
    *(bytes<0>*)<sym> = t653;

    // 0x18229dfac: and eax, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x18229dfae: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t655;
    *(uint8_t*)0x7fff001fee1e = t656;
    *(uint8_t*)0x7fff001fee1d = t657;
    *(uint8_t*)0x7fff001fee1c = t658;
    *(uint32_t*)0x7fff001fee1c = v6918;

    // 0x18229dfb1: lea ebx, [r13 + 1]
    *(bytes<0>*)<sym> = t659;

    // 0x18229dfb5: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001fed67 = t660;
    *(uint8_t*)0x7fff001fed66 = t661;
    *(uint8_t*)0x7fff001fed65 = t662;
    *(uint8_t*)0x7fff001fed64 = t663;
    *(uint32_t*)0x7fff001fed64 = v6933;

    // 0x18229dfbb: and ebx, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x18229dfc4: mov r10d, r12d
    *(bytes<0>*)<sym> = t665;

    // 0x18229dfc7: and r10d, ecx
    *(bytes<0>*)<sym> = t666;

    // 0x18229dfca: mov dword ptr [rbp - 0xa8], r10d
    *(uint8_t*)0x7fff001fed8b = t667;
    *(uint8_t*)0x7fff001fed8a = t668;
    *(uint8_t*)0x7fff001fed89 = t669;
    *(uint32_t*)0x7fff001fed88 = v6963;

    // 0x18229dfd1: cmp ebx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x18229dfd3: mov r10d, r12d
    *(bytes<0>*)<sym> = t665;

    // 0x18229dfd6: adc r10d, 0
    *(bytes<0>*)<sym> = t671;

    // 0x18229dfda: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t672;
    *(uint8_t*)0x7fff001fedce = t673;
    *(uint8_t*)0x7fff001fedcd = t674;
    *(uint8_t*)0x7fff001fedcc = t675;
    *(uint8_t*)0x7fff001fedcb = t676;
    *(uint8_t*)0x7fff001fedca = t677;
    *(uint8_t*)0x7fff001fedc9 = t678;
    *(uint64_t*)0x7fff001fedc8 = v6990;

    // 0x18229dfde: shl r10d, 0x1a
    *(bytes<0>*)<sym> = t679;

    // 0x18229dfe2: or r10d, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x18229e07c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t681;
    *(uint8_t*)0x7fff001fed96 = t682;
    *(uint8_t*)0x7fff001fed95 = t683;
    *(uint8_t*)0x7fff001fed94 = t684;
    *(uint8_t*)0x7fff001fed93 = t685;
    *(uint8_t*)0x7fff001fed92 = t686;
    *(uint8_t*)0x7fff001fed91 = t687;
    *(uint64_t*)0x7fff001fed90 = v7258;

    // 0x18229e09a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t688;
    *(uint8_t*)0x7fff001fee16 = t689;
    *(uint8_t*)0x7fff001fee15 = t690;
    *(uint8_t*)0x7fff001fee14 = t691;
    *(uint8_t*)0x7fff001fee13 = t692;
    *(uint8_t*)0x7fff001fee12 = t693;
    *(uint8_t*)0x7fff001fee11 = t694;
    *(uint64_t*)0x7fff001fee10 = v7281;

    // 0x18229e0c0: mov ecx, esi
    *(bytes<0>*)<sym> = t695;

    // 0x18229e0c2: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t696;
    *(uint8_t*)0x7fff001fedee = t697;
    *(uint8_t*)0x7fff001feded = t698;
    *(uint8_t*)0x7fff001fedec = t699;
    *(uint8_t*)0x7fff001fedeb = t700;
    *(uint8_t*)0x7fff001fedea = t701;
    *(uint8_t*)0x7fff001fede9 = t702;
    *(uint64_t*)0x7fff001fede8 = v6366;

    // 0x18229e0c6: or ecx, r13d
    *(bytes<0>*)<sym> = t703;

    // 0x18229e0c9: lea edi, [rsi + r13*2]
    *(bytes<0>*)<sym> = t704;

    // 0x18229e0cd: sub edi, ecx
    *(bytes<0>*)<sym> = t705;

    // 0x18229e0cf: lea edx, [rsi + r13]
    *(bytes<0>*)<sym> = t706;

    // 0x18229e0d6: sub edx, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x18229e0db: and edx, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t708;

    // 0x18229e0e1: inc edi
    *(bytes<0>*)<sym> = t709;

    // 0x18229e0e6: sub edi, edx
    *(bytes<0>*)<sym> = t710;

    // 0x18229e0f0: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t711;
    *(uint8_t*)0x7fff001fed86 = t712;
    *(uint8_t*)0x7fff001fed85 = t713;
    *(uint8_t*)0x7fff001fed84 = t714;
    *(uint8_t*)0x7fff001fed83 = t715;
    *(uint8_t*)0x7fff001fed82 = t716;
    *(uint8_t*)0x7fff001fed81 = t717;
    *(uint64_t*)0x7fff001fed80 = v7403;

    // 0x18229e0fe: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t718;
    *(uint8_t*)0x7fff001fedd6 = t719;
    *(uint8_t*)0x7fff001fedd5 = t720;
    *(uint8_t*)0x7fff001fedd4 = t721;
    *(uint8_t*)0x7fff001fedd3 = t722;
    *(uint8_t*)0x7fff001fedd2 = t723;
    *(uint8_t*)0x7fff001fedd1 = t724;
    *(uint64_t*)0x7fff001fedd0 = v7420;

    // 0x18229e10d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7449;

    // 0x18229e119: and r10d, eax
    *(bytes<0>*)<sym> = t725;

    // 0x18229e11c: and r14d, eax
    *(bytes<0>*)<sym> = t726;

    // 0x18229e11f: and r9d, eax
    *(bytes<0>*)<sym> = t727;

    // 0x18229e122: and edi, eax
    *(bytes<0>*)<sym> = t728;

    // 0x18229e128: lea ecx, [rsi + r12]
    *(bytes<0>*)<sym> = t729;

    // 0x18229e12c: or r12d, esi
    *(bytes<0>*)<sym> = t730;

    // 0x18229e12f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t731;
    *(uint8_t*)0x7fff001feda6 = t732;
    *(uint8_t*)0x7fff001feda5 = t733;
    *(uint8_t*)0x7fff001feda4 = t734;
    *(uint8_t*)0x7fff001feda3 = t735;
    *(uint8_t*)0x7fff001feda2 = t736;
    *(uint8_t*)0x7fff001feda1 = t737;
    *(uint64_t*)0x7fff001feda0 = v7509;

    // 0x18229e139: cmp dword ptr [rbp - 0x14], r10d
    *(bytes<0>*)<sym> = t738;

    // 0x18229e141: add ecx, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x18229e146: and edx, eax
    *(bytes<0>*)<sym> = t740;

    // 0x18229e148: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = t741;
    *(uint8_t*)0x7fff001fee1e = t742;
    *(uint8_t*)0x7fff001fee1d = t743;
    *(uint8_t*)0x7fff001fee1c = t744;
    *(uint32_t*)0x7fff001fee1c = v7555;

    // 0x18229e14b: sub ecx, r12d
    *(bytes<0>*)<sym> = t745;

    // 0x18229e151: cmp r14d, r9d
    *(bytes<0>*)<sym> = t746;

    // 0x18229e15c: and eax, 0x3f
    *(bytes<0>*)<sym> = t747;

    // 0x18229e161: cmp r14d, r10d
    *(bytes<0>*)<sym> = t748;

    // 0x18229e167: lea edx, [r13 + rax]
    *(bytes<0>*)<sym> = t749;

    // 0x18229e16c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t750;
    *(uint8_t*)0x7fff001fedce = t751;
    *(uint8_t*)0x7fff001fedcd = t752;
    *(uint8_t*)0x7fff001fedcc = t753;
    *(uint8_t*)0x7fff001fedcb = t754;
    *(uint8_t*)0x7fff001fedca = t755;
    *(uint8_t*)0x7fff001fedc9 = t756;
    *(uint64_t*)0x7fff001fedc8 = v7624;

    // 0x18229e173: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t757;

    // 0x18229e176: sub ecx, ebx
    *(bytes<0>*)<sym> = t758;

    // 0x18229e17b: and ecx, r14d
    *(bytes<0>*)<sym> = t759;

    // 0x18229e17e: sub eax, ebx
    *(bytes<0>*)<sym> = t760;

    // 0x18229e188: and r12d, edx
    *(bytes<0>*)<sym> = t761;

    // 0x18229e18b: and r10d, edx
    *(bytes<0>*)<sym> = t762;

    // 0x18229e196: cmp edi, r9d
    *(bytes<0>*)<sym> = t763;

    // 0x18229e19c: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t764;

    // 0x18229e19f: add ecx, edx
    *(bytes<0>*)<sym> = t765;

    // 0x18229e1a1: sub eax, ecx
    *(bytes<0>*)<sym> = t766;

    // 0x18229e1a3: and r14d, eax
    *(bytes<0>*)<sym> = t767;

    // 0x18229e1a6: mov dword ptr [rbp - 0x70], r14d
    *(uint8_t*)0x7fff001fedc3 = t768;
    *(uint8_t*)0x7fff001fedc2 = t769;
    *(uint8_t*)0x7fff001fedc1 = t770;
    *(uint32_t*)0x7fff001fedc0 = v7734;

    // 0x18229e1c4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t771;
    *(uint8_t*)0x7fff001fedee = t772;
    *(uint8_t*)0x7fff001feded = t773;
    *(uint8_t*)0x7fff001fedec = t774;
    *(uint8_t*)0x7fff001fedeb = t775;
    *(uint8_t*)0x7fff001fedea = t776;
    *(uint8_t*)0x7fff001fede9 = t777;
    *(uint64_t*)0x7fff001fede8 = v7774;

    // 0x18229e1c8: mov edx, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x18229e1cb: or edx, eax
    *(bytes<0>*)<sym> = t779;

    // 0x18229e1cd: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = t780;
    *(uint8_t*)0x7fff001fedba = t781;
    *(uint8_t*)0x7fff001fedb9 = t782;
    *(uint32_t*)0x7fff001fedb8 = v7795;

    // 0x18229e1d6: cmp dword ptr [rbp - 0xa8], r14d
    *(bytes<0>*)<sym> = t783;

    // 0x18229e1e0: add esi, r8d
    *(bytes<0>*)<sym> = t784;

    // 0x18229e1e5: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t785;

    // 0x18229e1ee: and edx, r8d
    *(bytes<0>*)<sym> = t786;

    // 0x18229e1f1: or edx, eax
    *(bytes<0>*)<sym> = t787;

    // 0x18229e1f5: cmp dword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = t749;

    // 0x18229e1fd: and esi, r13d
    *(bytes<0>*)<sym> = t788;

    // 0x18229e202: cmp r10d, r12d
    *(bytes<0>*)<sym> = t789;

    // 0x18229e208: or eax, esi
    *(bytes<0>*)<sym> = t790;

    // 0x18229e20c: cmp r10d, r14d
    *(bytes<0>*)<sym> = t791;

    // 0x18229e21a: add r8d, ebx
    *(bytes<0>*)<sym> = t792;

    // 0x18229e21d: neg r8d
    *(bytes<0>*)<sym> = t793;

    // 0x18229e226: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t794;

    // 0x18229e231: and r8d, ebx
    *(bytes<0>*)<sym> = t795;

    // 0x18229e234: or r8d, esi
    *(bytes<0>*)<sym> = t796;

    // 0x18229e239: cmp dword ptr [rbp - 0x70], r12d
    *(bytes<0>*)<sym> = t797;

    // 0x18229e24b: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t798;
    *(uint8_t*)0x7fff001fee46 = t799;
    *(uint8_t*)0x7fff001fee45 = t800;
    *(uint8_t*)0x7fff001fee44 = t801;
    *(uint8_t*)0x7fff001fee43 = t802;
    *(uint8_t*)0x7fff001fee42 = t803;
    *(uint8_t*)0x7fff001fee41 = t804;
    *(uint64_t*)0x7fff001fee40 = v8008;

    // 0x18229e253: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t805;
    *(uint8_t*)0x7fff001fee4e = t806;
    *(uint8_t*)0x7fff001fee4d = t807;
    *(uint8_t*)0x7fff001fee4c = t808;
    *(uint8_t*)0x7fff001fee4b = t809;
    *(uint8_t*)0x7fff001fee4a = t810;
    *(uint8_t*)0x7fff001fee49 = t811;
    *(uint64_t*)0x7fff001fee48 = v8021;

    // 0x18229e25f: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t812;
    *(uint8_t*)0x7fff001fee76 = t813;
    *(uint8_t*)0x7fff001fee75 = t814;
    *(uint8_t*)0x7fff001fee74 = t815;
    *(uint8_t*)0x7fff001fee73 = t816;
    *(uint8_t*)0x7fff001fee72 = t817;
    *(uint8_t*)0x7fff001fee71 = t818;
    *(uint64_t*)0x7fff001fee70 = v8034;

    // 0x18229e26b: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t819;
    *(uint8_t*)0x7fff001fee96 = t820;
    *(uint8_t*)0x7fff001fee95 = t821;
    *(uint8_t*)0x7fff001fee94 = t822;
    *(uint8_t*)0x7fff001fee93 = t823;
    *(uint8_t*)0x7fff001fee92 = t824;
    *(uint8_t*)0x7fff001fee91 = t825;
    *(uint64_t*)0x7fff001fee90 = v8047;

    // 0x18229e270: mov qword ptr [r12 + 0x68], r11
    *(uint8_t*)0x7fff001feeaf = t826;
    *(uint8_t*)0x7fff001feeae = t827;
    *(uint8_t*)0x7fff001feead = t828;
    *(uint8_t*)0x7fff001feeac = t829;
    *(uint8_t*)0x7fff001feeab = t830;
    *(uint8_t*)0x7fff001feeaa = t831;
    *(uint8_t*)0x7fff001feea9 = t832;
    *(uint64_t*)0x7fff001feea8 = v7195;

    // 0x18229e27c: mov qword ptr [r12 + 0x148], r10
    *(uint8_t*)0x7fff001fef8f = t833;
    *(uint8_t*)0x7fff001fef8e = t834;
    *(uint8_t*)0x7fff001fef8d = t835;
    *(uint8_t*)0x7fff001fef8c = t836;
    *(uint8_t*)0x7fff001fef8b = t837;
    *(uint8_t*)0x7fff001fef8a = t838;
    *(uint8_t*)0x7fff001fef89 = t839;
    *(uint64_t*)0x7fff001fef88 = v8071;

    // 0x18229e28d: test ecx, ecx
    *(bytes<0>*)<sym> = v7716;

    // 0x18229e292: and ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t840;

    // 0x18229e295: or ebx, esi
    *(bytes<0>*)<sym> = t841;

    // 0x18229e297: add r8d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t842;

    // 0x18229e29b: add r8d, ebx
    *(bytes<0>*)<sym> = t843;

    // 0x18229e29e: add r9d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t844;

    // 0x18229e2a2: add r9d, edx
    *(bytes<0>*)<sym> = t845;

    // 0x18229e2a5: add r9d, eax
    *(bytes<0>*)<sym> = t846;

    // 0x18229e2a8: sub r9d, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x18229e36c: mov qword ptr [r10 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = t848;
    *(uint8_t*)0x7fff001fefa6 = t849;
    *(uint8_t*)0x7fff001fefa5 = t850;
    *(uint8_t*)0x7fff001fefa4 = t851;
    *(uint8_t*)0x7fff001fefa3 = t852;
    *(uint8_t*)0x7fff001fefa2 = t853;
    *(uint8_t*)0x7fff001fefa1 = t854;
    *(uint64_t*)0x7fff001fefa0 = v8420;

    // 0x18229e402: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t855;
    *(uint8_t*)0x7fff001fedfe = t856;
    *(uint8_t*)0x7fff001fedfd = t857;
    *(uint8_t*)0x7fff001fedfc = t858;
    *(uint8_t*)0x7fff001fedfb = t859;
    *(uint8_t*)0x7fff001fedfa = t860;
    *(uint8_t*)0x7fff001fedf9 = t861;
    *(uint64_t*)0x7fff001fedf8 = v8561;

    // 0x18229e456: mov qword ptr [rsi + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t862;
    *(uint8_t*)0x7fff001fefae = t863;
    *(uint8_t*)0x7fff001fefad = t864;
    *(uint8_t*)0x7fff001fefac = t865;
    *(uint8_t*)0x7fff001fefab = t866;
    *(uint8_t*)0x7fff001fefaa = t867;
    *(uint8_t*)0x7fff001fefa9 = t868;
    *(uint64_t*)0x7fff001fefa8 = v8676;

    // 0x18229e4eb: mov qword ptr [rsi + 0x188], rbx
    *(uint8_t*)0x7fff001fefcf = t869;
    *(uint8_t*)0x7fff001fefce = t870;
    *(uint8_t*)0x7fff001fefcd = t871;
    *(uint8_t*)0x7fff001fefcc = t872;
    *(uint8_t*)0x7fff001fefcb = t873;
    *(uint8_t*)0x7fff001fefca = t874;
    *(uint8_t*)0x7fff001fefc9 = t875;
    *(uint64_t*)0x7fff001fefc8 = v8852;

    // 0x18229e57a: mov qword ptr [rsi + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t876;
    *(uint8_t*)0x7fff001fefde = t877;
    *(uint8_t*)0x7fff001fefdd = t878;
    *(uint8_t*)0x7fff001fefdc = t879;
    *(uint8_t*)0x7fff001fefdb = t880;
    *(uint8_t*)0x7fff001fefda = t881;
    *(uint8_t*)0x7fff001fefd9 = t882;
    *(uint64_t*)0x7fff001fefd8 = v9008;

    // 0x18229e58e: mov qword ptr [rsi + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v9029;

    // 0x182223ba8: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x182223bad;

    // 0x182223bb5: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x182223bba;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t883;
    *(uint8_t*)0x7fff001feff6 = t884;
    *(uint8_t*)0x7fff001feff5 = t885;
    *(uint8_t*)0x7fff001feff4 = t886;
    *(uint8_t*)0x7fff001feff3 = t887;
    *(uint8_t*)0x7fff001feff2 = t888;
    *(uint8_t*)0x7fff001feff1 = t889;
    *(uint64_t*)0x7fff001feff0 = v9274;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t890;
    *(uint8_t*)0x7fff001fefee = t891;
    *(uint8_t*)0x7fff001fefed = t892;
    *(uint8_t*)0x7fff001fefec = t893;
    *(uint8_t*)0x7fff001fefeb = t894;
    *(uint8_t*)0x7fff001fefea = t895;
    *(uint8_t*)0x7fff001fefe9 = t896;
    *(uint64_t*)0x7fff001fefe8 = v9264;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t897;
    *(uint8_t*)0x7fff001fefe6 = t898;
    *(uint8_t*)0x7fff001fefe5 = t899;
    *(uint8_t*)0x7fff001fefe4 = t900;
    *(uint8_t*)0x7fff001fefe3 = t901;
    *(uint8_t*)0x7fff001fefe2 = t902;
    *(uint8_t*)0x7fff001fefe1 = t903;
    *(uint64_t*)0x7fff001fefe0 = v9230;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v9286;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t904;
```
