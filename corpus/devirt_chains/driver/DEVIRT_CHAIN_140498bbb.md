# Devirtualized pseudocode — chain driver_140498bbb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140498bbb` |
| seed | `0x8d56ff1deff7c904` |
| insns_emulated | `2517` |
| expected_insns | `2456` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403bf305` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2238 |
| raw mem_writes | 2301 |
| stmts after lifting | 4539 |
| constant-only writes before fold | 2746 |
| constant-only writes after fold  | 2746 |
| byte-stores coalesced | 237 |
| stmts killed by DCE | 2122 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4392 ^ v4388)
    t2 = (v4394 * v4388)
    t3 = (v4405 >> 0x3c)
    t4 = (v4414 >> 0x20)
    t5 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
    t6 = (v4432 ^ v4430)
    t7 = (v4434 * v4430)
    t8 = (v4445 >> 0x3c)
    t9 = (v4454 >> 0x20)
   t10 = (v4456 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
   t11 = (v4423 ^ v4401)
   t12 = (v4470 * v4388)
   t13 = (v4463 ^ v4441)
   t14 = (v4481 * v4430)
   t15 = (v4488 ^ v4477)
   t16 = (v4499 ^ v4492)
   t17 = (v4510 ^ v4508)
   t18 = (v4512 * v4508)
   t19 = (v4523 >> 0x3c)
   t20 = (v4532 >> 0x20)
   t21 = (v4534 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t22 = (v4541 ^ v4519)
   t23 = (v4548 * v4508)
   t24 = (v4555 ^ v4477)
   t25 = (v4566 ^ v4559)
   t26 = concat(extract<63:8>(v4559), 0x0)
   t27 = (v4568 | v4501)
   t28 = concat(extract<63:8>(v4501), ((v4618 == 1) ? 0x1 : 0x0))
   t29 = (v4624 ^ v4622)
   t30 = (v4626 * v4622)
   t31 = (v4637 >> 0x3c)
   t32 = (v4646 >> 0x20)
   t33 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
   t34 = (v4655 ^ v4633)
   t35 = (v4662 * v4622)
   t36 = concat(extract<63:8>(v4501), 0x0)
   t37 = (v4669 ^ v4477)
   t38 = concat(0x0, ((v4702 == 1) ? 0x1 : 0x0))
   t39 = (v4710 ^ v4708)
   t40 = (v4712 * v4708)
   t41 = (v4723 >> 0x3c)
   t42 = (v4732 >> 0x20)
   t43 = (v4734 >> (zext<64>(extract<7:0>(v4725)) & 0x3f))
   t44 = (v4741 ^ v4719)
   t45 = (v4768 * v4708)
   t46 = (v4775 ^ v4477)
   t47 = (v4823 + v4815)
   t48 = (v4898 ^ v4894)
   t49 = (v4900 * v4894)
   t50 = (v4911 >> 0x3c)
   t51 = (v4920 >> 0x20)
   t52 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t53 = (v4929 ^ v4907)
   t54 = (v4946 * v4894)
   t55 = (v4959 ^ v4957)
   t56 = (v4961 * v4957)
   t57 = (v4972 >> 0x3c)
   t58 = (v4981 >> 0x20)
   t59 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t60 = (v4990 ^ v4968)
   t61 = (v4997 * v4957)
   t62 = (v4953 ^ v5004)
   t63 = (v5015 ^ v5008)
   t64 = (v5026 ^ v5024)
   t65 = (v5028 * v5024)
   t66 = (v5039 >> 0x3c)
   t67 = (v5048 >> 0x20)
   t68 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
   t69 = (v5057 ^ v5035)
   t70 = (v5064 * v5024)
   t71 = (v5071 ^ v5004)
   t72 = (v5082 ^ v5075)
   t73 = (v5084 | v5017)
   t74 = concat(0x6c8b34a765928a, ((v5130 == 1) ? 0x1 : 0x0))
   t75 = (v5136 ^ v5134)
   t76 = (v5138 * v5134)
   t77 = (v5149 >> 0x3c)
   t78 = (v5158 >> 0x20)
   t79 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
   t80 = (v5167 ^ v5145)
   t81 = (v5174 * v5134)
   t82 = (v5181 ^ v5004)
   t83 = concat(0x0, ((v5214 == 1) ? 0x1 : 0x0))
   t84 = (v5220 ^ v5218)
   t85 = (v5222 * v5218)
   t86 = (v5233 >> 0x3c)
   t87 = (v5242 >> 0x20)
   t88 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t89 = (v5251 ^ v5229)
   t90 = (v5267 * v5218)
   t91 = (v5274 ^ v5004)
   t92 = (v5317 + v5309)
   t93 = (v5462 + v5278)
   t94 = (v5502 + v5494)
   t95 = (v5688 - v5686)
   t96 = (v5702 * v5686)
   t97 = (v5833 + v5825)
   t98 = (v7783 ^ v7779)
   t99 = (v7785 * v7779)
  t100 = (v7796 >> 0x3c)
  t101 = (v7805 >> 0x20)
  t102 = (v7807 >> (zext<64>(extract<7:0>(v7798)) & 0x3f))
  t103 = (v7823 ^ v7821)
  t104 = (v7825 * v7821)
  t105 = (v7836 >> 0x3c)
  t106 = (v7845 >> 0x20)
  t107 = (v7847 >> (zext<64>(extract<7:0>(v7838)) & 0x3f))
  t108 = (v7814 ^ v7792)
  t109 = (v7861 * v7779)
  t110 = (v7854 ^ v7832)
  t111 = (v7872 * v7821)
  t112 = (v7879 ^ v7868)
  t113 = (v7890 ^ v7883)
  t114 = (v7901 ^ v7899)
  t115 = (v7903 * v7899)
  t116 = (v7914 >> 0x3c)
  t117 = (v7923 >> 0x20)
  t118 = (v7925 >> (zext<64>(extract<7:0>(v7916)) & 0x3f))
  t119 = (v7932 ^ v7910)
  t120 = (v7939 * v7899)
  t121 = (v7946 ^ v7868)
  t122 = (v7957 ^ v7950)
  t123 = concat(extract<63:8>(v7950), 0x0)
  t124 = (v7959 | v7892)
  t125 = concat(extract<63:8>(v7892), ((v8009 == 1) ? 0x1 : 0x0))
  t126 = (v8015 ^ v8013)
  t127 = (v8017 * v8013)
  t128 = (v8028 >> 0x3c)
  t129 = (v8037 >> 0x20)
  t130 = (v8039 >> (zext<64>(extract<7:0>(v8030)) & 0x3f))
  t131 = (v8046 ^ v8024)
  t132 = (v8053 * v8013)
  t133 = concat(extract<63:8>(v7892), 0x0)
  t134 = (v8060 ^ v7868)
  t135 = concat(0x0, ((v8093 == 1) ? 0x1 : 0x0))
  t136 = (v8101 ^ v8099)
  t137 = (v8103 * v8099)
  t138 = (v8114 >> 0x3c)
  t139 = (v8123 >> 0x20)
  t140 = (v8125 >> (zext<64>(extract<7:0>(v8116)) & 0x3f))
  t141 = (v8132 ^ v8110)
  t142 = (v8159 * v8099)
  t143 = (v8166 ^ v7868)
  t144 = (v8196 - v7763)
  t145 = (v8214 + v8206)
  t146 = (v8289 ^ v8285)
  t147 = (v8291 * v8285)
  t148 = (v8302 >> 0x3c)
  t149 = (v8311 >> 0x20)
  t150 = (v8313 >> (zext<64>(extract<7:0>(v8304)) & 0x3f))
  t151 = (v8320 ^ v8298)
  t152 = (v8337 * v8285)
  t153 = (v8350 ^ v8348)
  t154 = (v8352 * v8348)
  t155 = (v8363 >> 0x3c)
  t156 = (v8372 >> 0x20)
  t157 = (v8374 >> (zext<64>(extract<7:0>(v8365)) & 0x3f))
  t158 = (v8381 ^ v8359)
  t159 = (v8388 * v8348)
  t160 = (v8344 ^ v8395)
  t161 = (v8406 ^ v8399)
  t162 = (v8417 ^ v8415)
  t163 = (v8419 * v8415)
  t164 = (v8430 >> 0x3c)
  t165 = (v8439 >> 0x20)
  t166 = (v8441 >> (zext<64>(extract<7:0>(v8432)) & 0x3f))
  t167 = (v8448 ^ v8426)
  t168 = (v8455 * v8415)
  t169 = (v8462 ^ v8395)
  t170 = (v8473 ^ v8466)
  t171 = (v8475 | v8408)
  t172 = concat(0x6c8b34a765928a, ((v8521 == 1) ? 0x1 : 0x0))
  t173 = (v8527 ^ v8525)
  t174 = (v8529 * v8525)
  t175 = (v8540 >> 0x3c)
  t176 = (v8549 >> 0x20)
  t177 = (v8551 >> (zext<64>(extract<7:0>(v8542)) & 0x3f))
  t178 = (v8558 ^ v8536)
  t179 = (v8565 * v8525)
  t180 = (v8572 ^ v8395)
  t181 = concat(0x0, ((v8605 == 1) ? 0x1 : 0x0))
  t182 = (v8611 ^ v8609)
  t183 = (v8613 * v8609)
  t184 = (v8624 >> 0x3c)
  t185 = (v8633 >> 0x20)
  t186 = (v8635 >> (zext<64>(extract<7:0>(v8626)) & 0x3f))
  t187 = (v8642 ^ v8620)
  t188 = (v8658 * v8609)
  t189 = (v8665 ^ v8395)
  t190 = (v7771 + v8669)
  t191 = (v8708 + v8700)
  t192 = (v8853 + v8669)
  t193 = (v8893 + v8885)
  t194 = -(v9077)
  t195 = (v9093 * v9077)
  t196 = (v9095 - v9089)
  t197 = (v9077 + v9111)
  t198 = -(v9111)
  t199 = (v9214 - v9212)
  t200 = (v9224 + v9216)
  t201 = zext<?>(v9637)
  t202 = zext<?>(v9698)
  t203 = zext<?>(v9789)
  t204 = zext<?>(v9850)
  t205 = zext<?>(v9881)
  t206 = zext<?>(v9912)
  t207 = zext<?>(v10093)
  t208 = zext<?>(v10184)
  t209 = zext<?>(v10245)
  t210 = zext<?>(v10336)
  t211 = (v12007 ^ v12003)
  t212 = (v12009 * v12003)
  t213 = (v12020 >> 0x3c)
  t214 = (v12029 >> 0x20)
  t215 = (v12031 >> (zext<64>(extract<7:0>(v12022)) & 0x3f))
  t216 = (v12038 ^ v12016)
  t217 = (v12064 * v12003)
  t218 = (v12077 ^ v12075)
  t219 = (v12079 * v12075)
  t220 = (v12090 >> 0x3c)
  t221 = (v12099 >> 0x20)
  t222 = (v12101 >> (zext<64>(extract<7:0>(v12092)) & 0x3f))
  t223 = (v12108 ^ v12086)
  t224 = (v12115 * v12075)
  t225 = (v12122 ^ v12071)
  t226 = (v12133 + v12126)
  t227 = (v12145 ^ v12143)
  t228 = (v12147 * v12143)
  t229 = (v12158 >> 0x3c)
  t230 = (v12167 >> 0x20)
  t231 = (v12169 >> (zext<64>(extract<7:0>(v12160)) & 0x3f))
  t232 = (v12176 ^ v12154)
  t233 = (v12183 * v12143)
  t234 = (v12190 ^ v12071)
  t235 = (v12203 ^ v12201)
  t236 = (v12205 * v12201)
  t237 = (v12216 >> 0x3c)
  t238 = (v12236 >> 0x20)
  t239 = (v12238 >> (zext<64>(extract<7:0>(v12218)) & 0x3f))
  t240 = (v12252 ^ v12194)
  t241 = (v12245 ^ v12212)
  t242 = (v12261 * v12201)
  t243 = (v12268 ^ v12071)
  t244 = (v12279 ^ v12272)
  t245 = (v12281 | v12254)
  t246 = concat(0x0, ((v12323 == 1) ? 0x1 : 0x0))
  t247 = (v12329 ^ v12327)
  t248 = (v12331 * v12327)
  t249 = (v12342 >> 0x3c)
  t250 = (v12351 >> 0x20)
  t251 = (v12353 >> (zext<64>(extract<7:0>(v12344)) & 0x3f))
  t252 = (v12360 ^ v12338)
  t253 = (v12367 * v12327)
  t254 = (v12374 ^ v12071)
  t255 = concat(0x0, ((v12400 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v12404)
  t257 = (v12405 * v12135)
  t258 = (v12418 ^ v12416)
  t259 = (v12420 * v12416)
  t260 = (v12431 >> 0x3c)
  t261 = (v12440 >> 0x20)
  t262 = (v12442 >> (zext<64>(extract<7:0>(v12433)) & 0x3f))
  t263 = (v12458 ^ v12456)
  t264 = (v12460 * v12456)
  t265 = (v12471 >> 0x3c)
  t266 = (v12480 >> 0x20)
  t267 = (v12482 >> (zext<64>(extract<7:0>(v12473)) & 0x3f))
  t268 = (v12449 ^ v12427)
  t269 = (v12496 * v12416)
  t270 = (v12489 ^ v12467)
  t271 = (v12507 * v12456)
  t272 = (v12503 ^ v12514)
  t273 = (v12525 ^ v12518)
  t274 = (v12549 ^ v12547)
  t275 = (v12551 * v12547)
  t276 = (v12562 >> 0x3c)
  t277 = (v12571 >> 0x20)
  t278 = (v12573 >> (zext<64>(extract<7:0>(v12564)) & 0x3f))
  t279 = (v12580 ^ v12558)
  t280 = (v12587 * v12547)
  t281 = (v12594 ^ v12514)
  t282 = (v12605 ^ v12598)
  t283 = (v10642 ^ v12627)
  t284 = (v12629 * v12627)
  t285 = (v12640 >> 0x3c)
  t286 = (v12649 >> 0x20)
  t287 = (v12651 >> (zext<64>(extract<7:0>(v12642)) & 0x3f))
  t288 = (v12658 ^ v12636)
  t289 = (v12665 * v12627)
  t290 = (v12672 ^ v12514)
  t291 = (v12683 ^ v12676)
  t292 = (v12716 - v12412)
  t293 = (v12730 | v12534)
  t294 = (v12732 | v12685)
  t295 = concat(0x0, ((v12744 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v12750)
  t297 = (v12855 - v12847)
  t298 = (v12869 ^ v12865)
  t299 = (v12871 * v12865)
  t300 = (v12882 >> 0x3c)
  t301 = (v12891 >> 0x20)
  t302 = (v12893 >> (zext<64>(extract<7:0>(v12884)) & 0x3f))
  t303 = (v12907 + v12857)
  t304 = (v12921 - v12847)
  t305 = (v12900 ^ v12878)
  t306 = (v12939 * v12865)
  t307 = (v12952 ^ v12950)
  t308 = (v12954 * v12950)
  t309 = (v12965 >> 0x3c)
  t310 = (v12974 >> 0x20)
  t311 = (v12976 >> (zext<64>(extract<7:0>(v12967)) & 0x3f))
  t312 = (v12983 ^ v12961)
  t313 = (v12990 * v12950)
  t314 = (v12946 ^ v12997)
  t315 = (v13008 ^ v13001)
  t316 = (v13019 ^ v13017)
  t317 = (v13021 * v13017)
  t318 = (v13032 >> 0x3c)
  t319 = (v13041 >> 0x20)
  t320 = (v13043 >> (zext<64>(extract<7:0>(v13034)) & 0x3f))
  t321 = (v13050 ^ v13028)
  t322 = (v13057 * v13017)
  t323 = (v13064 ^ v12997)
  t324 = (v13075 ^ v13068)
  t325 = (v12867 ^ v13084)
  t326 = (v13086 * v13084)
  t327 = (v13097 >> 0x3c)
  t328 = (v13106 >> 0x20)
  t329 = (v13108 >> (zext<64>(extract<7:0>(v13099)) & 0x3f))
  t330 = (v13077 | v13010)
  t331 = (v13115 ^ v13093)
  t332 = (v13129 * v13084)
  t333 = (v13136 ^ v12997)
  t334 = (v13147 ^ v13140)
  t335 = (v13149 | v13122)
  t336 = concat(0x0, ((v13191 == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v13197)
  t338 = (v13285 - v12847)
  t339 = (v13311 + v13303)
  t340 = (v12847 + v10473)
  t341 = (v13337 + v13360)
  t342 = (v12685 | v12527)
  t343 = (v13396 - v13398)
  t344 = (v13389 | v12607)
  t345 = concat(0x0, ((v13431 == 0) ? 0x1 : 0x0))
  t346 = concat(0xffbdfefffeefd6, (0x1 & ((v13431 == 0) ? 0x1 : 0x0)))
  t347 = concat(0xffbdfefffeefd6, ((0x1 & ((v13431 == 0) ? 0x1 : 0x0)) | 0x1))
  t348 = zext<?>(v13468)
  t349 = (v13530 * v10685)
  t350 = zext<?>(v13536)
  t351 = zext<?>(v13541)
  t352 = zext<?>(v13549)
  t353 = zext<?>(v13558)
  t354 = zext<?>(v13563)
  t355 = (v13572 >> 0x15)
  t356 = (v13581 >> 0x15)
  t357 = zext<?>(v13590)
  t358 = zext<?>(v13617)
  t359 = zext<?>(v13622)
  t360 = zext<?>(v13630)
  t361 = zext<?>(v13638)
  t362 = (v13646 >> 0x16)
  t363 = (v13655 >> 0x16)
  t364 = zext<?>(v13664)
  t365 = zext<?>(v13667)
  t366 = concat(0x0, (((~(v13686) & ~(v13690)) == 1) ? 0x1 : 0x0))
  t367 = concat(0x0, (((~(v13703) & ~(v13707)) == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v13711)
  t369 = zext<?>(v13722)
  t370 = zext<?>(v13730)
  t371 = zext<?>(v13739)
  t372 = zext<?>(v13748)
  t373 = (v13740 << 0x16)
  t374 = (v13639 | v13756)
  t375 = (v13770 >> 0x2b)
  t376 = (v13532 >> 0x2b)
  t377 = zext<?>(v13788)
  t378 = (v13796 >> 0x2c)
  t379 = (v13779 >> 0x2c)
  t380 = concat(0x0, (((~(v13821) & ~(v13825)) == 1) ? 0x1 : 0x0))
  t381 = zext<?>(v13829)
  t382 = concat(0x0, ((v13850 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v13854)
  t384 = zext<?>(v13862)
  t385 = concat(0x0, (((~(v13879) & ~(v13883)) == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v13887)
  t387 = zext<?>(v13896)
  t388 = concat(0x0, ((v13917 == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v13921)
  t390 = zext<?>(v13929)
  t391 = zext<?>(v13937)
  t392 = zext<?>(v13946)
  t393 = zext<?>(v13955)
  t394 = zext<?>(v13964)
  t395 = (v13763 & v13973)
  t396 = (v13965 << 0x2c)
  t397 = (v13975 | v13982)
  t398 = (v14751 - v14758)
  t399 = (v14768 + v14760)
  t400 = (v14789 - v14797)
  t401 = (v14807 + v14799)
  t402 = (v14758 * v14817)
  t403 = zext<?>(v14876)
  t404 = zext<?>(v14879)
  t405 = zext<?>(v14889)
  t406 = zext<?>(v14892)
  t407 = zext<?>(v14900)
  t408 = zext<?>(v14909)
  t409 = zext<?>(v14918)
  t410 = zext<?>(v14926)
  t411 = zext<?>(v14935)
  t412 = zext<?>(v14944)
  t413 = zext<?>(v14953)
  t414 = (v14961 >> 0x18)
  t415 = zext<?>(v14970)
  t416 = zext<?>(v14973)
  t417 = (v14981 >> 0x17)
  t418 = zext<?>(v14990)
  t419 = concat(0x0, (((~(v15007) & ~(v15011)) == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v15029)
  t421 = zext<?>(v15040)
  t422 = zext<?>(v15049)
  t423 = (v15050 << 0x18)
  t424 = (v14954 | v15060)
  t425 = zext<?>(v15074)
  t426 = zext<?>(v15082)
  t427 = (v15090 >> 0x30)
  t428 = (v14874 >> 0x2f)
  t429 = zext<?>(v15106)
  t430 = zext<?>(v15114)
  t431 = zext<?>(v15122)
  t432 = concat(0x0, ((v15143 == 1) ? 0x1 : 0x0))
  t433 = zext<?>(v15147)
  t434 = concat(0x0, (((~(v15164) & ~(v15168)) == 1) ? 0x1 : 0x0))
  t435 = zext<?>(v15187)
  t436 = zext<?>(v15195)
  t437 = concat(extract<63:16>(v15092), (extract<15:0>(v15092) + zext<?>(v15206)))
  t438 = zext<?>(v15298)
  t439 = (v15067 & v15307)
  t440 = zext<?>(v15316)
  t441 = (v15317 << 0x30)
  t442 = (v15309 | v15325)
  t443 = (v15368 - v15332)
  t444 = (v13989 - v15332)
  t445 = (v15378 + v15332)
  t446 = (v15382 - v15378)
  t447 = (v15370 - v15378)
  t448 = (v15643 + v15214)
  t449 = (v15659 + v15651)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2050)
  t458 = extract<55:48>(v2050)
  t459 = extract<47:40>(v2050)
  t460 = extract<39:32>(v2050)
  t461 = extract<31:24>(v2050)
  t462 = extract<23:16>(v2050)
  t463 = extract<15:8>(v2050)
  t464 = extract<63:56>(v2054)
  t465 = extract<55:48>(v2054)
  t466 = extract<47:40>(v2054)
  t467 = extract<39:32>(v2054)
  t468 = extract<31:24>(v2054)
  t469 = extract<23:16>(v2054)
  t470 = extract<15:8>(v2054)
  t471 = extract<63:56>(v2058)
  t472 = extract<55:48>(v2058)
  t473 = extract<47:40>(v2058)
  t474 = extract<39:32>(v2058)
  t475 = extract<31:24>(v2058)
  t476 = extract<23:16>(v2058)
  t477 = extract<15:8>(v2058)
  t478 = extract<63:56>(v2056)
  t479 = extract<55:48>(v2056)
  t480 = extract<47:40>(v2056)
  t481 = extract<39:32>(v2056)
  t482 = extract<31:24>(v2056)
  t483 = extract<23:16>(v2056)
  t484 = extract<15:8>(v2056)
  t485 = extract<63:56>(v2051)
  t486 = extract<55:48>(v2051)
  t487 = extract<47:40>(v2051)
  t488 = extract<39:32>(v2051)
  t489 = extract<31:24>(v2051)
  t490 = extract<23:16>(v2051)
  t491 = extract<15:8>(v2051)
  t492 = extract<63:56>(v2053)
  t493 = extract<55:48>(v2053)
  t494 = extract<47:40>(v2053)
  t495 = extract<39:32>(v2053)
  t496 = extract<31:24>(v2053)
  t497 = extract<23:16>(v2053)
  t498 = extract<15:8>(v2053)
  t499 = extract<63:56>(v2055)
  t500 = extract<55:48>(v2055)
  t501 = extract<47:40>(v2055)
  t502 = extract<39:32>(v2055)
  t503 = extract<31:24>(v2055)
  t504 = extract<23:16>(v2055)
  t505 = extract<15:8>(v2055)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v2403)
  t514 = extract<55:48>(v2403)
  t515 = extract<47:40>(v2403)
  t516 = extract<39:32>(v2403)
  t517 = extract<31:24>(v2403)
  t518 = extract<23:16>(v2403)
  t519 = extract<15:8>(v2403)
  t520 = extract<63:56>(v2059)
  t521 = extract<55:48>(v2059)
  t522 = extract<47:40>(v2059)
  t523 = extract<39:32>(v2059)
  t524 = extract<31:24>(v2059)
  t525 = extract<23:16>(v2059)
  t526 = extract<15:8>(v2059)
  t527 = extract<63:56>(v2049)
  t528 = extract<55:48>(v2049)
  t529 = extract<47:40>(v2049)
  t530 = extract<39:32>(v2049)
  t531 = extract<31:24>(v2049)
  t532 = extract<23:16>(v2049)
  t533 = extract<15:8>(v2049)
  t534 = extract<63:56>(v2980)
  t535 = extract<55:48>(v2980)
  t536 = extract<47:40>(v2980)
  t537 = extract<39:32>(v2980)
  t538 = extract<31:24>(v2980)
  t539 = extract<23:16>(v2980)
  t540 = extract<15:8>(v2980)
  t541 = extract<63:56>(v3008)
  t542 = extract<55:48>(v3008)
  t543 = extract<47:40>(v3008)
  t544 = extract<39:32>(v3008)
  t545 = extract<31:24>(v3008)
  t546 = extract<23:16>(v3008)
  t547 = extract<15:8>(v3008)
  t548 = (v4680 - v4687)
  t549 = extract<63:56>(v4786)
  t550 = extract<55:48>(v4786)
  t551 = extract<47:40>(v4786)
  t552 = extract<39:32>(v4786)
  t553 = extract<31:24>(v4786)
  t554 = extract<23:16>(v4786)
  t555 = extract<15:8>(v4786)
  t556 = (v5192 - v5199)
  t557 = extract<63:56>(v5748)
  t558 = extract<55:48>(v5748)
  t559 = extract<47:40>(v5748)
  t560 = extract<39:32>(v5748)
  t561 = extract<31:24>(v5748)
  t562 = extract<23:16>(v5748)
  t563 = extract<15:8>(v5748)
  t564 = extract<63:56>(v6156)
  t565 = extract<55:48>(v6156)
  t566 = extract<47:40>(v6156)
  t567 = extract<39:32>(v6156)
  t568 = extract<31:24>(v6156)
  t569 = extract<23:16>(v6156)
  t570 = extract<15:8>(v6156)
  t571 = extract<63:56>(v6371)
  t572 = extract<55:48>(v6371)
  t573 = extract<47:40>(v6371)
  t574 = extract<39:32>(v6371)
  t575 = extract<31:24>(v6371)
  t576 = extract<23:16>(v6371)
  t577 = extract<15:8>(v6371)
  t578 = extract<63:56>(v6399)
  t579 = extract<55:48>(v6399)
  t580 = extract<47:40>(v6399)
  t581 = extract<39:32>(v6399)
  t582 = extract<31:24>(v6399)
  t583 = extract<23:16>(v6399)
  t584 = extract<15:8>(v6399)
  t585 = (v8071 - v8078)
  t586 = extract<63:56>(v8177)
  t587 = extract<55:48>(v8177)
  t588 = extract<47:40>(v8177)
  t589 = extract<39:32>(v8177)
  t590 = extract<31:24>(v8177)
  t591 = extract<23:16>(v8177)
  t592 = extract<15:8>(v8177)
  t593 = (v8583 - v8590)
  t594 = extract<63:56>(v9139)
  t595 = extract<55:48>(v9139)
  t596 = extract<47:40>(v9139)
  t597 = extract<39:32>(v9139)
  t598 = extract<31:24>(v9139)
  t599 = extract<23:16>(v9139)
  t600 = extract<15:8>(v9139)
  t601 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t602 = concat(v9148, v9149, v9150, v9151, v9152, v9153, v9154, v9155, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t603 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t604 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t605 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v9067, v9068, v9069, v9070, v9071, v9072, v9073, v9074)
  t606 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t607 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t608 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t609 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t610 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v8953, v8954, v8955, v8956, v8957, v8958, v8959, v8960)
  t611 = extract<63:56>(v9547)
  t612 = extract<55:48>(v9547)
  t613 = extract<47:40>(v9547)
  t614 = extract<39:32>(v9547)
  t615 = extract<31:24>(v9547)
  t616 = extract<23:16>(v9547)
  t617 = extract<15:8>(v9547)
  t618 = extract<63:56>(v10486)
  t619 = extract<55:48>(v10486)
  t620 = extract<47:40>(v10486)
  t621 = extract<39:32>(v10486)
  t622 = extract<31:24>(v10486)
  t623 = extract<23:16>(v10486)
  t624 = extract<15:8>(v10486)
  t625 = extract<63:56>(v10644)
  t626 = extract<55:48>(v10644)
  t627 = extract<47:40>(v10644)
  t628 = extract<39:32>(v10644)
  t629 = extract<31:24>(v10644)
  t630 = extract<23:16>(v10644)
  t631 = extract<15:8>(v10644)
  t632 = extract<63:56>(v10659)
  t633 = extract<55:48>(v10659)
  t634 = extract<47:40>(v10659)
  t635 = extract<39:32>(v10659)
  t636 = extract<31:24>(v10659)
  t637 = extract<23:16>(v10659)
  t638 = extract<15:8>(v10659)
  t639 = extract<63:56>(v10685)
  t640 = extract<55:48>(v10685)
  t641 = extract<47:40>(v10685)
  t642 = extract<39:32>(v10685)
  t643 = extract<31:24>(v10685)
  t644 = extract<23:16>(v10685)
  t645 = extract<15:8>(v10685)
  t646 = extract<63:56>(v10698)
  t647 = extract<55:48>(v10698)
  t648 = extract<47:40>(v10698)
  t649 = extract<39:32>(v10698)
  t650 = extract<31:24>(v10698)
  t651 = extract<23:16>(v10698)
  t652 = extract<15:8>(v10698)
  t653 = (v12378 - v12385)
  t654 = (extract<31:0>(v12402) & extract<31:0>(v12325))
  t655 = extract<63:56>(v12527)
  t656 = extract<55:48>(v12527)
  t657 = extract<47:40>(v12527)
  t658 = extract<39:32>(v12527)
  t659 = extract<31:24>(v12527)
  t660 = extract<23:16>(v12527)
  t661 = extract<15:8>(v12527)
  t662 = extract<63:56>(v12607)
  t663 = extract<55:48>(v12607)
  t664 = extract<47:40>(v12607)
  t665 = extract<39:32>(v12607)
  t666 = extract<31:24>(v12607)
  t667 = extract<23:16>(v12607)
  t668 = extract<15:8>(v12607)
  t669 = extract<31:0>(v12748)
  t670 = extract<31:0>(v13195)
  t671 = extract<63:56>(v13370)
  t672 = extract<55:48>(v13370)
  t673 = extract<47:40>(v13370)
  t674 = extract<39:32>(v13370)
  t675 = extract<31:24>(v13370)
  t676 = extract<23:16>(v13370)
  t677 = extract<15:8>(v13370)
  t678 = ((0x1 & ((v13431 == 0) ? 0x1 : 0x0)) | 0x1)
  t679 = zext<?>(v13467)
  t680 = extract<31:0>(v13532)
  t681 = (v13536 & extract<31:0>(v13539))
  t682 = (v13541 + v13541)
  t683 = extract<31:0>((v13532 + v13539))
  t684 = (v13558 - v13549)
  t685 = (extract<31:0>(v13574) & extract<31:0>(v13583))
  t686 = extract<63:56>(v13598)
  t687 = extract<55:48>(v13598)
  t688 = extract<47:40>(v13598)
  t689 = extract<39:32>(v13598)
  t690 = extract<31:24>(v13598)
  t691 = extract<23:16>(v13598)
  t692 = extract<15:8>(v13598)
  t693 = extract<31:0>(v13539)
  t694 = (v13617 & 0x3fffff)
  t695 = (v13558 & 0x3fffff)
  t696 = (v13563 & 0x3fffff)
  t697 = extract<31:0>((v13657 + v13648))
  t698 = (extract<31:0>(v13648) & 0x3fffff)
  t699 = (v13622 - v13630)
  t700 = (v13638 - v13630)
  t701 = (v13664 + extract<31:0>(v13692))
  t702 = (v13711 & 0x3fffff)
  t703 = (v13711 - v13590)
  t704 = (v13730 - extract<31:0>(v13709))
  t705 = (0x3fffff & v13739)
  t706 = (extract<31:0>(v13772) & extract<31:0>(v13781))
  t707 = (v13667 - v13722)
  t708 = (extract<31:0>(v13657) + extract<31:0>(v13692))
  t709 = (v13829 & 0x3fffff)
  t710 = (extract<31:0>(v13852) & extract<31:0>(v13692))
  t711 = (v13854 | extract<31:0>(v13827))
  t712 = (v13748 - v13722)
  t713 = (v13590 + extract<31:0>(v13709))
  t714 = -(v13887)
  t715 = (v13896 & 0x3fffff)
  t716 = (extract<31:0>(v13919) & extract<31:0>(v13709))
  t717 = (v13921 | extract<31:0>(v13885))
  t718 = (v13929 + v13788)
  t719 = (extract<31:0>(v13805) + extract<31:0>(v13798))
  t720 = (v13946 + v13862)
  t721 = (v13955 - v13937)
  t722 = extract<63:56>(v14855)
  t723 = extract<55:48>(v14855)
  t724 = extract<47:40>(v14855)
  t725 = extract<39:32>(v14855)
  t726 = extract<31:24>(v14855)
  t727 = extract<23:16>(v14855)
  t728 = extract<15:8>(v14855)
  t729 = extract<31:0>(v14874)
  t730 = (v14876 & 0xffffff)
  t731 = (v14889 & 0x556c03)
  t732 = (v14892 + v14892)
  t733 = (0x556c03 + extract<31:0>(v14874))
  t734 = (v14909 & 0xffffff)
  t735 = -(v14900)
  t736 = (v14926 + extract<31:0>(v14874))
  t737 = (v14935 + 0x556c03)
  t738 = (v14944 & 0xffffff)
  t739 = extract<31:0>(v14963)
  t740 = (v14970 & 0xffffff)
  t741 = (extract<31:0>(v14983) & 0xffcd421c)
  t742 = (v14953 - v14918)
  t743 = (v14918 - v14879)
  t744 = ((extract<31:0>(v14963) + 0xffe6a10e) + zext<?>(v15017))
  t745 = (v15029 - v14990)
  t746 = (v15040 - extract<31:0>(v15013))
  t747 = (v15049 & 0xffffff)
  t748 = (v15029 & 0xffffff)
  t749 = (extract<31:0>(v15099) & 0x3311)
  t750 = (v14990 | extract<31:0>(v15013))
  t751 = -(v15114)
  t752 = (v15122 & 0xffffff)
  t753 = (extract<31:0>(v15145) & extract<31:0>(v15013))
  t754 = (v15074 - v15082)
  t755 = (extract<31:0>(v15170) | v15147)
  t756 = (v15187 + v15106)
  t757 = (v15082 - v14973)
  t758 = extract<63:56>(v15214)
  t759 = extract<55:48>(v15214)
  t760 = extract<47:40>(v15214)
  t761 = extract<39:32>(v15214)
  t762 = extract<31:24>(v15214)
  t763 = extract<23:16>(v15214)
  t764 = extract<15:8>(v15214)
  t765 = extract<63:56>(v15227)
  t766 = extract<55:48>(v15227)
  t767 = extract<47:40>(v15227)
  t768 = extract<39:32>(v15227)
  t769 = extract<31:24>(v15227)
  t770 = extract<23:16>(v15227)
  t771 = extract<15:8>(v15227)
  t772 = extract<63:56>(v15277)
  t773 = extract<55:48>(v15277)
  t774 = extract<47:40>(v15277)
  t775 = extract<39:32>(v15277)
  t776 = extract<31:24>(v15277)
  t777 = extract<23:16>(v15277)
  t778 = extract<15:8>(v15277)
  t779 = (extract<31:0>(v15290) - v15195)
  t780 = (v15298 + 0x1988)
  t781 = extract<63:56>(v15436)
  t782 = extract<55:48>(v15436)
  t783 = extract<47:40>(v15436)
  t784 = extract<39:32>(v15436)
  t785 = extract<31:24>(v15436)
  t786 = extract<23:16>(v15436)
  t787 = extract<15:8>(v15436)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142082731: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14223d638: mov rbp, rsp
    rbp = v2770;

    // 0x14223d642: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14223d64a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14223d652: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14223d671: mov rax, rdi
    rax = v2820;

    // 0x14223d6da: imul r8, rcx
    r8 = v2840;

    // 0x14223d6fe: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x14223d707: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14223d70f: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14223d71b: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14223d742: mov r8, rdi
    r8 = v2820;

    // 0x14223d755: imul r9, rcx
    r9 = v3055;

    // 0x14223d77e: mov rsi, rdi
    rsi = v2820;

    // 0x14223d791: imul r8, rcx
    r8 = v3128;

    // 0x14223d7c0: imul r8, rcx
    r8 = v3197;

    // 0x14223d7e4: mov rax, r13
    rax = v2993;

    // 0x14223d7e7: mov r14, r13
    r14 = v2993;

    // 0x14223d7ed: mov rdi, r13
    rdi = v2993;

    // 0x14223d814: mov rdx, rsi
    rdx = v3312;

    // 0x14223d81a: imul rdx, rcx
    rdx = v3316;

    // 0x14223d85e: mov r10, rsi
    r10 = v3312;

    // 0x14223d861: mov r11, rsi
    r11 = v3312;

    // 0x14223d867: imul r11, rcx
    r11 = v3428;

    // 0x14223d87b: imul r10, rcx
    r10 = v3470;

    // 0x14223d88d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2995;

    // 0x14223d891: mov r12, rdx
    r12 = v3495;

    // 0x14223d894: xor r12, r15
    r12 = v3493;

    // 0x14223d89b: mov rcx, r12
    rcx = v3506;

    // 0x14223d8a2: mov r14, r12
    r14 = v3506;

    // 0x14223d8b9: mov rax, rdx
    rax = v3495;

    // 0x14223d8bc: xor rax, r12
    rax = v3542;

    // 0x14223d8c3: mov rcx, rax
    rcx = v3553;

    // 0x14223d8ca: mov r13, rax
    r13 = v3553;

    // 0x14223d8ec: mov rax, rdx
    rax = v3495;

    // 0x14223d8ef: xor rax, rsi
    rax = v3604;

    // 0x14223d8f6: mov rcx, rax
    rcx = v3615;

    // 0x14223d8fd: mov r15, rax
    r15 = v3615;

    // 0x14223d935: mov r15, rdx
    r15 = v3495;

    // 0x14223d938: xor r15, r10
    r15 = v3681;

    // 0x14223d93f: mov rcx, r15
    rcx = v3692;

    // 0x14223d946: mov r13, r15
    r13 = v3692;

    // 0x14223d97b: xor rdx, rax
    rdx = v3764;

    // 0x14223d982: mov rcx, rdx
    rcx = v3773;

    // 0x14223d989: mov r13, rdx
    r13 = v3773;

    // 0x14223d9a3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2972;

    // 0x14223d9a7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3324;

    // 0x14223d9c9: mov rax, qword ptr [r11 + r9]
    rax = v3813;

    // 0x14223d9d1: mov rax, qword ptr [rbp - 0x20]
    rax = v3478;

    // 0x14223d9d5: mov r8, qword ptr [rax + rdi]
    r8 = v3813;

    // 0x14223d9ea: mov rdx, r8
    rdx = v3878;

    // 0x14223d9f4: mov rcx, rdx
    rcx = v3900;

    // 0x14223d9fb: mov rdi, rdx
    rdi = v3900;

    // 0x14223da1a: mov rsi, r8
    rsi = v3878;

    // 0x14223da24: mov rcx, rsi
    rcx = v3955;

    // 0x14223da2b: mov rdx, rsi
    rdx = v3955;

    // 0x14223da56: mov rdi, r8
    rdi = v3878;

    // 0x14223da59: mov r9, r8
    r9 = v3878;

    // 0x14223da63: mov rcx, rdi
    rcx = v4024;

    // 0x14223da6a: mov r8, rdi
    r8 = v4024;

    // 0x14223da8b: mov r12, qword ptr [rbp - 0x70]
    r12 = v2807;

    // 0x14223da9e: mov rcx, r14
    rcx = v3929;

    // 0x14223daa4: mov r10, rcx
    r10 = v4106;

    // 0x14223dab5: sub r13, r14
    r13 = v4127;

    // 0x14223dacc: mov rdi, r9
    rdi = v4015;

    // 0x14223dadd: mov rcx, rdi
    rcx = v4172;

    // 0x14223dae4: mov r8, rdi
    r8 = v4172;

    // 0x14223db0f: mov r8, rcx
    r8 = v4245;

    // 0x14223db20: mov rdi, r9
    rdi = v4015;

    // 0x14223db2a: mov rcx, rdi
    rcx = v4262;

    // 0x14223db31: mov r9, rdi
    r9 = v4262;

    // 0x14223db3b: mov rcx, r8
    rcx = v4247;

    // 0x14223db52: mov r8, r10
    r8 = v4114;

    // 0x14223db55: sub r8, r13
    r8 = v4340;

    // 0x14223db62: add rax, r8
    rax = v4350;

    // 0x14223db6c: add r13, rax
    r13 = v4368;

    // 0x14223db6f: sub r8, rax
    r8 = v4342;

    // 0x14223db7c: mov r10, qword ptr [rbp - 0x38]
    r10 = v3008;

    // 0x14223db80: mov rsi, r10
    rsi = v4390;

    // 0x14223db83: xor rsi, rdx
    rsi = t1;

    // 0x14223db86: imul rsi, rdx
    rsi = t2;

    // 0x14223db8a: mov rcx, rsi
    rcx = v4401;

    // 0x14223db8d: shr rcx, 0x3c
    rcx = t3;

    // 0x14223db91: mov rax, rsi
    rax = v4401;

    // 0x14223db94: shr rax, 0x20
    rax = t4;

    // 0x14223db98: shr rax, cl
    rax = t5;

    // 0x14223dba5: mov r9, r10
    r9 = v4390;

    // 0x14223dba8: xor r9, rdi
    r9 = t6;

    // 0x14223dbab: imul r9, rdi
    r9 = t7;

    // 0x14223dbaf: mov rcx, r9
    rcx = v4441;

    // 0x14223dbb2: shr rcx, 0x3c
    rcx = t8;

    // 0x14223dbb6: mov r11, r9
    r11 = v4441;

    // 0x14223dbb9: shr r11, 0x20
    r11 = t9;

    // 0x14223dbbd: shr r11, cl
    r11 = t10;

    // 0x14223dbc0: xor rax, rsi
    rax = t11;

    // 0x14223dbc3: imul rax, rdx
    rax = t12;

    // 0x14223dbc7: xor r11, r9
    r11 = t13;

    // 0x14223dbca: imul r11, rdi
    r11 = t14;

    // 0x14223dbce: xor r11, rax
    r11 = t15;

    // 0x14223dbdb: xor rdx, r11
    rdx = t16;

    // 0x14223dbe8: mov rdi, r10
    rdi = v4390;

    // 0x14223dbeb: xor rdi, rsi
    rdi = t17;

    // 0x14223dbee: imul rdi, rsi
    rdi = t18;

    // 0x14223dbf2: mov rcx, rdi
    rcx = v4519;

    // 0x14223dbf5: shr rcx, 0x3c
    rcx = t19;

    // 0x14223dbf9: mov r9, rdi
    r9 = v4519;

    // 0x14223dbfc: shr r9, 0x20
    r9 = t20;

    // 0x14223dc00: shr r9, cl
    r9 = t21;

    // 0x14223dc03: xor r9, rdi
    r9 = t22;

    // 0x14223dc06: imul r9, rsi
    r9 = t23;

    // 0x14223dc0a: xor r9, rax
    r9 = t24;

    // 0x14223dc17: xor rcx, r9
    rcx = t25;

    // 0x14223dc1d: mov r9b, byte ptr [rbp - 8]
    r9 = t26;

    // 0x14223dc2e: add r15, r8
    r15 = v4586;

    // 0x14223dc3c: or rcx, rdx
    rcx = t27;

    // 0x14223dc3f: sete dl
    rdx = t28;

    // 0x14223dc4c: mov rdi, r10
    rdi = v4390;

    // 0x14223dc4f: xor rdi, rsi
    rdi = t29;

    // 0x14223dc52: imul rdi, rsi
    rdi = t30;

    // 0x14223dc56: mov rcx, rdi
    rcx = v4633;

    // 0x14223dc59: shr rcx, 0x3c
    rcx = t31;

    // 0x14223dc5d: mov r11, rdi
    r11 = v4633;

    // 0x14223dc60: shr r11, 0x20
    r11 = t32;

    // 0x14223dc64: shr r11, cl
    r11 = t33;

    // 0x14223dc67: xor r11, rdi
    r11 = t34;

    // 0x14223dc6a: imul r11, rsi
    r11 = t35;

    // 0x14223dc6e: and dl, r9b
    rdx = t36;

    // 0x14223dc71: xor r11, rax
    r11 = t37;

    // 0x14223dc83: sete sil
    rsi = t38;

    // 0x14223dc87: mov r9, rsi
    r9 = v4704;

    // 0x14223dc94: mov rdi, r10
    rdi = v4390;

    // 0x14223dc97: xor rdi, rsi
    rdi = t39;

    // 0x14223dc9a: imul rdi, rsi
    rdi = t40;

    // 0x14223dc9e: mov rcx, rdi
    rcx = v4719;

    // 0x14223dca1: shr rcx, 0x3c
    rcx = t41;

    // 0x14223dca5: mov r10, rdi
    r10 = v4719;

    // 0x14223dca8: shr r10, 0x20
    r10 = t42;

    // 0x14223dcac: shr r10, cl
    r10 = t43;

    // 0x14223dcb9: xor r10, rdi
    r10 = t44;

    // 0x14223dcbc: imul r10, rsi
    r10 = t45;

    // 0x14223dcc0: xor r10, rax
    r10 = t46;

    // 0x14223dcc3: sub r10, r14
    r10 = v4779;

    // 0x14223dcca: mov rax, r10
    rax = v4786;

    // 0x14223dccd: sub rax, r13
    rax = v4805;

    // 0x14223dcd0: sub rax, r15
    rax = v4807;

    // 0x14223dcdd: add r10, rax
    r10 = t47;

    // 0x14223dce0: mov rax, qword ptr [rbp - 0x50]
    rax = v2792;

    // 0x14223dce4: add rax, r14
    rax = v4833;

    // 0x14223dcee: lea r14, [rax + r13]
    r14 = v4835;

    // 0x14223dcfa: add r14, rax
    r14 = v4854;

    // 0x14223dd0a: mov r11, r12
    r11 = v4080;

    // 0x14223dd11: mov r13, r8
    r13 = v4380;

    // 0x14223dd14: sub r13, rax
    r13 = v4884;

    // 0x14223dd21: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2980;

    // 0x14223dd25: mov rax, rbx
    rax = v4896;

    // 0x14223dd28: xor rax, rdi
    rax = t48;

    // 0x14223dd2b: imul rax, rdi
    rax = t49;

    // 0x14223dd2f: mov rcx, rax
    rcx = v4907;

    // 0x14223dd32: shr rcx, 0x3c
    rcx = t50;

    // 0x14223dd36: mov rdx, rax
    rdx = v4907;

    // 0x14223dd39: shr rdx, 0x20
    rdx = t51;

    // 0x14223dd3d: shr rdx, cl
    rdx = t52;

    // 0x14223dd4a: add r9, r13
    r9 = v4936;

    // 0x14223dd4d: xor rdx, rax
    rdx = t53;

    // 0x14223dd50: imul rdx, rdi
    rdx = t54;

    // 0x14223dd5e: mov r13, rbx
    r13 = v4896;

    // 0x14223dd61: xor r13, rdi
    r13 = t55;

    // 0x14223dd64: imul r13, rdi
    r13 = t56;

    // 0x14223dd68: mov rcx, r13
    rcx = v4968;

    // 0x14223dd6b: shr rcx, 0x3c
    rcx = t57;

    // 0x14223dd6f: mov rsi, r13
    rsi = v4968;

    // 0x14223dd72: shr rsi, 0x20
    rsi = t58;

    // 0x14223dd76: shr rsi, cl
    rsi = t59;

    // 0x14223dd79: xor rsi, r13
    rsi = t60;

    // 0x14223dd7c: imul rsi, rdi
    rsi = t61;

    // 0x14223dd80: xor rdx, rsi
    rdx = t62;

    // 0x14223dd8d: xor r13, rdx
    r13 = t63;

    // 0x14223dd9a: mov rax, rbx
    rax = v4896;

    // 0x14223dd9d: xor rax, rdx
    rax = t64;

    // 0x14223dda0: imul rax, rdx
    rax = t65;

    // 0x14223dda4: mov rcx, rax
    rcx = v5035;

    // 0x14223dda7: shr rcx, 0x3c
    rcx = t66;

    // 0x14223ddab: mov rdi, rax
    rdi = v5035;

    // 0x14223ddae: shr rdi, 0x20
    rdi = t67;

    // 0x14223ddb2: shr rdi, cl
    rdi = t68;

    // 0x14223ddb5: xor rdi, rax
    rdi = t69;

    // 0x14223ddb8: imul rdi, rdx
    rdi = t70;

    // 0x14223ddbc: xor rdi, rsi
    rdi = t71;

    // 0x14223ddc9: xor rax, rdi
    rax = t72;

    // 0x14223dddd: add r14, r9
    r14 = v4862;

    // 0x14223dde0: or rax, r13
    rax = t73;

    // 0x14223dde3: sete dl
    rdx = t74;

    // 0x14223ddf0: mov r13, rbx
    r13 = v4896;

    // 0x14223ddf3: xor r13, rax
    r13 = t75;

    // 0x14223ddf6: imul r13, rax
    r13 = t76;

    // 0x14223ddfa: mov rcx, r13
    rcx = v5145;

    // 0x14223ddfd: shr rcx, 0x3c
    rcx = t77;

    // 0x14223de01: mov rdi, r13
    rdi = v5145;

    // 0x14223de04: shr rdi, 0x20
    rdi = t78;

    // 0x14223de08: shr rdi, cl
    rdi = t79;

    // 0x14223de0b: xor rdi, r13
    rdi = t80;

    // 0x14223de0e: imul rdi, rax
    rdi = t81;

    // 0x14223de15: xor rdi, rsi
    rdi = t82;

    // 0x14223de28: sete r13b
    r13 = t83;

    // 0x14223de36: mov rdi, rbx
    rdi = v4896;

    // 0x14223de39: xor rdi, rax
    rdi = t84;

    // 0x14223de3c: imul rdi, rax
    rdi = t85;

    // 0x14223de40: mov rcx, rdi
    rcx = v5229;

    // 0x14223de43: shr rcx, 0x3c
    rcx = t86;

    // 0x14223de47: mov rbx, rdi
    rbx = v5229;

    // 0x14223de4a: shr rbx, 0x20
    rbx = t87;

    // 0x14223de4e: shr rbx, cl
    rbx = t88;

    // 0x14223de57: xor rbx, rdi
    rbx = t89;

    // 0x14223de5a: imul rbx, rax
    rbx = t90;

    // 0x14223de5e: xor rbx, rsi
    rbx = t91;

    // 0x14223de61: add r8, rbx
    r8 = v5278;

    // 0x14223de64: sub r8, r15
    r8 = v5285;

    // 0x14223de67: sub r8, r10
    r8 = v5293;

    // 0x14223de6a: sub r8, r9
    r8 = v5301;

    // 0x14223de77: add rax, r8
    rax = t92;

    // 0x14223de7e: add rax, r14
    rax = v5117;

    // 0x14223de81: mov rcx, rax
    rcx = v5331;

    // 0x14223dead: or rsi, qword ptr [rbp - 0xb0]
    rsi = v2865;

    // 0x14223deb4: mov r8, qword ptr [rbp - 0x50]
    r8 = v2792;

    // 0x14223debc: mov rax, qword ptr [rbp - 0x58]
    rax = v2805;

    // 0x14223dec4: mov rax, r9
    rax = v5363;

    // 0x14223dece: mov r9, r8
    r9 = v5426;

    // 0x14223dede: mov r15, qword ptr [rbp - 0x78]
    r15 = v4596;

    // 0x14223dee6: mov r14, rdi
    r14 = v5411;

    // 0x14223deec: sub r14, r8
    r14 = v5454;

    // 0x14223defc: add r14, rbx
    r14 = t93;

    // 0x14223deff: mov rax, qword ptr [rbp - 0x68]
    rax = v5100;

    // 0x14223df07: sub r14, r9
    r14 = v5480;

    // 0x14223df14: add r10, r14
    r10 = t94;

    // 0x14223df1b: or r13, rax
    r13 = v5488;

    // 0x14223df1e: mov rax, qword ptr [rbp - 8]
    rax = v4750;

    // 0x14223df22: or rsi, rax
    rsi = v5383;

    // 0x14223df25: or rsi, r13
    rsi = v5525;

    // 0x14223df32: imul rbx, rsi
    rbx = v5539;

    // 0x14223df43: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v2993;

    // 0x14223df4b: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14223df5e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2995;

    // 0x14223df62: mov r14, qword ptr [rbp - 0x48]
    r14 = v2972;

    // 0x14223df66: sub r14, rbx
    r14 = v5585;

    // 0x14223df69: mov r11, qword ptr [rbp - 0x98]
    r11 = v4086;

    // 0x14223df70: or r11, qword ptr [rbp - 0x18]
    r11 = v4293;

    // 0x14223df86: sub rsi, r14
    rsi = v5610;

    // 0x14223df8d: mov rcx, r15
    rcx = v5446;

    // 0x14223df90: add rsi, r14
    rsi = v5604;

    // 0x14223df93: add rbx, rsi
    rbx = v5628;

    // 0x14223df96: mov r14, rbx
    r14 = v5636;

    // 0x14223df99: mov rbx, r13
    rbx = v5516;

    // 0x14223df9c: or rbx, rax
    rbx = v5523;

    // 0x14223dfa6: add rsi, r14
    rsi = v5644;

    // 0x14223dfb1: mov r14, qword ptr [rbp - 0x38]
    r14 = v3008;

    // 0x14223dfb5: mov r15, qword ptr [rbp - 0x30]
    r15 = v3863;

    // 0x14223dfb9: sub r15, r14
    r15 = t95;

    // 0x14223dfca: imul rsi, r14
    rsi = t96;

    // 0x14223dfce: sub rsi, r15
    rsi = v5704;

    // 0x14223dfd5: add rsi, r15
    rsi = v5698;

    // 0x14223dfd8: add r14, rsi
    r14 = v5686;

    // 0x14223dfe2: add rsi, r14
    rsi = v5728;

    // 0x14223e00c: sub rbx, rsi
    rbx = v5777;

    // 0x14223e024: mov rax, qword ptr [rbp - 0x80]
    rax = v4786;

    // 0x14223e028: sub rax, rbx
    rax = v5823;

    // 0x14223e035: add r15, rax
    r15 = t97;

    // 0x14223e038: sub rdx, rsi
    rdx = v5791;

    // 0x14223e03b: sub rdx, r14
    rdx = v5843;

    // 0x14223e03e: mov r14, qword ptr [rbp - 8]
    r14 = v4750;

    // 0x14223e046: sub rdx, r15
    rdx = v5851;

    // 0x14223e056: add rbx, qword ptr [rbp - 0x88]
    rbx = v4835;

    // 0x14223e05d: add rbx, r15
    rbx = v5883;

    // 0x14223e071: add rdx, rsi
    rdx = v5901;

    // 0x14223e07c: add r8, qword ptr [rbp - 0x60]
    r8 = v5363;

    // 0x14223e080: add r8, r9
    r8 = v5932;

    // 0x14223e090: add rdx, r10
    rdx = v5950;

    // 0x14223e0bb: add rdi, rsi
    rdi = v5993;

    // 0x14223e0f3: add rsi, rdi
    rsi = v6040;

    // 0x14223e0fa: sub rdi, rsi
    rdi = v6036;

    // 0x14223e0fd: mov rcx, r14
    rcx = v5859;

    // 0x14223e104: sub rdi, rcx
    rdi = v6054;

    // 0x14223e107: mov r8, rdi
    r8 = v6068;

    // 0x14223e114: add rdi, r8
    rdi = v6078;

    // 0x14223e11b: add rax, qword ptr [rbp - 0x58]
    rax = v2805;

    // 0x14223e11f: add rax, rsi
    rax = v6092;

    // 0x14223e122: add rax, rcx
    rax = v6100;

    // 0x14223e125: add rax, rdi
    rax = v6108;

    // 0x14223e13c: pop rbp
    rbp = v2057;

    // 0x14223d638: mov rbp, rsp
    rbp = v6161;

    // 0x14223d642: mov rax, qword ptr [r12]
    rax = v5339;

    // 0x14223d64a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14223d652: mov r14, qword ptr [r12 + 0x198]
    r14 = v5913;

    // 0x14223d671: mov rax, rdi
    rax = v6211;

    // 0x14223d6e1: add rsi, r8
    rsi = v6336;

    // 0x14223d6fe: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x14223d707: mov r13, qword ptr [r12 + 0xa8]
    r13 = v5555;

    // 0x14223d70f: mov r8, qword ptr [r12 + 0xf0]
    r8 = v5667;

    // 0x14223d71b: mov r8, qword ptr [r12 + 0x158]
    r8 = v5748;

    // 0x14223d742: mov r8, rdi
    r8 = v6211;

    // 0x14223d75c: add rsi, r9
    rsi = v6458;

    // 0x14223d77e: mov rsi, rdi
    rsi = v6211;

    // 0x14223d79c: add r11, r8
    r11 = v6542;

    // 0x14223d7c7: add rbx, r8
    rbx = v6600;

    // 0x14223d7e4: mov rax, r13
    rax = v6384;

    // 0x14223d7e7: mov r14, r13
    r14 = v6384;

    // 0x14223d7ed: mov rdi, r13
    rdi = v6384;

    // 0x14223d814: mov rdx, rsi
    rdx = v6703;

    // 0x14223d85e: mov r10, rsi
    r10 = v6703;

    // 0x14223d861: mov r11, rsi
    r11 = v6703;

    // 0x14223d88d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6386;

    // 0x14223d891: mov r12, rdx
    r12 = v6886;

    // 0x14223d894: xor r12, r15
    r12 = v6884;

    // 0x14223d89b: mov rcx, r12
    rcx = v6897;

    // 0x14223d8a2: mov r14, r12
    r14 = v6897;

    // 0x14223d8b9: mov rax, rdx
    rax = v6886;

    // 0x14223d8bc: xor rax, r12
    rax = v6933;

    // 0x14223d8c3: mov rcx, rax
    rcx = v6944;

    // 0x14223d8ca: mov r13, rax
    r13 = v6944;

    // 0x14223d8ec: mov rax, rdx
    rax = v6886;

    // 0x14223d8ef: xor rax, rsi
    rax = v6995;

    // 0x14223d8f6: mov rcx, rax
    rcx = v7006;

    // 0x14223d8fd: mov r15, rax
    r15 = v7006;

    // 0x14223d935: mov r15, rdx
    r15 = v6886;

    // 0x14223d938: xor r15, r10
    r15 = v7072;

    // 0x14223d93f: mov rcx, r15
    rcx = v7083;

    // 0x14223d946: mov r13, r15
    r13 = v7083;

    // 0x14223d97b: xor rdx, rax
    rdx = v7155;

    // 0x14223d982: mov rcx, rdx
    rcx = v7164;

    // 0x14223d989: mov r13, rdx
    r13 = v7164;

    // 0x14223d9a3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6363;

    // 0x14223d9a7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6715;

    // 0x14223d9d1: mov rax, qword ptr [rbp - 0x20]
    rax = v6869;

    // 0x14223d9ea: mov rdx, r8
    rdx = v7269;

    // 0x14223d9ed: xor rdx, rax
    rdx = v7280;

    // 0x14223d9f4: mov rcx, rdx
    rcx = v7291;

    // 0x14223d9fb: mov rdi, rdx
    rdi = v7291;

    // 0x14223da1a: mov rsi, r8
    rsi = v7269;

    // 0x14223da1d: xor rsi, rax
    rsi = v7335;

    // 0x14223da24: mov rcx, rsi
    rcx = v7346;

    // 0x14223da2b: mov rdx, rsi
    rdx = v7346;

    // 0x14223da56: mov rdi, r8
    rdi = v7269;

    // 0x14223da59: mov r9, r8
    r9 = v7269;

    // 0x14223da5c: xor rdi, rax
    rdi = v7402;

    // 0x14223da63: mov rcx, rdi
    rcx = v7415;

    // 0x14223da6a: mov r8, rdi
    r8 = v7415;

    // 0x14223da8b: mov r12, qword ptr [rbp - 0x70]
    r12 = v6198;

    // 0x14223da9e: mov rcx, r14
    rcx = v7320;

    // 0x14223daa4: mov r10, rcx
    r10 = v7497;

    // 0x14223dab5: sub r13, r14
    r13 = v7518;

    // 0x14223dab8: imul r13, rdi
    r13 = v7520;

    // 0x14223dacc: mov rdi, r9
    rdi = v7406;

    // 0x14223dad6: xor rdi, rsi
    rdi = v7541;

    // 0x14223dadd: mov rcx, rdi
    rcx = v7563;

    // 0x14223dae4: mov r8, rdi
    r8 = v7563;

    // 0x14223db0f: mov r8, rcx
    r8 = v7636;

    // 0x14223db20: mov rdi, r9
    rdi = v7406;

    // 0x14223db23: xor rdi, rsi
    rdi = v7642;

    // 0x14223db2a: mov rcx, rdi
    rcx = v7653;

    // 0x14223db31: mov r9, rdi
    r9 = v7653;

    // 0x14223db3b: mov rcx, r8
    rcx = v7638;

    // 0x14223db52: mov r8, r10
    r8 = v7505;

    // 0x14223db6c: add r13, rax
    r13 = v7528;

    // 0x14223db6f: sub r8, rax
    r8 = v7733;

    // 0x14223db7c: mov r10, qword ptr [rbp - 0x38]
    r10 = v6399;

    // 0x14223db80: mov rsi, r10
    rsi = v7781;

    // 0x14223db83: xor rsi, rdx
    rsi = t98;

    // 0x14223db86: imul rsi, rdx
    rsi = t99;

    // 0x14223db8a: mov rcx, rsi
    rcx = v7792;

    // 0x14223db8d: shr rcx, 0x3c
    rcx = t100;

    // 0x14223db91: mov rax, rsi
    rax = v7792;

    // 0x14223db94: shr rax, 0x20
    rax = t101;

    // 0x14223db98: shr rax, cl
    rax = t102;

    // 0x14223dba5: mov r9, r10
    r9 = v7781;

    // 0x14223dba8: xor r9, rdi
    r9 = t103;

    // 0x14223dbab: imul r9, rdi
    r9 = t104;

    // 0x14223dbaf: mov rcx, r9
    rcx = v7832;

    // 0x14223dbb2: shr rcx, 0x3c
    rcx = t105;

    // 0x14223dbb6: mov r11, r9
    r11 = v7832;

    // 0x14223dbb9: shr r11, 0x20
    r11 = t106;

    // 0x14223dbbd: shr r11, cl
    r11 = t107;

    // 0x14223dbc0: xor rax, rsi
    rax = t108;

    // 0x14223dbc3: imul rax, rdx
    rax = t109;

    // 0x14223dbc7: xor r11, r9
    r11 = t110;

    // 0x14223dbca: imul r11, rdi
    r11 = t111;

    // 0x14223dbce: xor r11, rax
    r11 = t112;

    // 0x14223dbdb: xor rdx, r11
    rdx = t113;

    // 0x14223dbe8: mov rdi, r10
    rdi = v7781;

    // 0x14223dbeb: xor rdi, rsi
    rdi = t114;

    // 0x14223dbee: imul rdi, rsi
    rdi = t115;

    // 0x14223dbf2: mov rcx, rdi
    rcx = v7910;

    // 0x14223dbf5: shr rcx, 0x3c
    rcx = t116;

    // 0x14223dbf9: mov r9, rdi
    r9 = v7910;

    // 0x14223dbfc: shr r9, 0x20
    r9 = t117;

    // 0x14223dc00: shr r9, cl
    r9 = t118;

    // 0x14223dc03: xor r9, rdi
    r9 = t119;

    // 0x14223dc06: imul r9, rsi
    r9 = t120;

    // 0x14223dc0a: xor r9, rax
    r9 = t121;

    // 0x14223dc17: xor rcx, r9
    rcx = t122;

    // 0x14223dc1d: mov r9b, byte ptr [rbp - 8]
    r9 = t123;

    // 0x14223dc3c: or rcx, rdx
    rcx = t124;

    // 0x14223dc3f: sete dl
    rdx = t125;

    // 0x14223dc4c: mov rdi, r10
    rdi = v7781;

    // 0x14223dc4f: xor rdi, rsi
    rdi = t126;

    // 0x14223dc52: imul rdi, rsi
    rdi = t127;

    // 0x14223dc56: mov rcx, rdi
    rcx = v8024;

    // 0x14223dc59: shr rcx, 0x3c
    rcx = t128;

    // 0x14223dc5d: mov r11, rdi
    r11 = v8024;

    // 0x14223dc60: shr r11, 0x20
    r11 = t129;

    // 0x14223dc64: shr r11, cl
    r11 = t130;

    // 0x14223dc67: xor r11, rdi
    r11 = t131;

    // 0x14223dc6a: imul r11, rsi
    r11 = t132;

    // 0x14223dc6e: and dl, r9b
    rdx = t133;

    // 0x14223dc71: xor r11, rax
    r11 = t134;

    // 0x14223dc83: sete sil
    rsi = t135;

    // 0x14223dc87: mov r9, rsi
    r9 = v8095;

    // 0x14223dc94: mov rdi, r10
    rdi = v7781;

    // 0x14223dc97: xor rdi, rsi
    rdi = t136;

    // 0x14223dc9a: imul rdi, rsi
    rdi = t137;

    // 0x14223dc9e: mov rcx, rdi
    rcx = v8110;

    // 0x14223dca1: shr rcx, 0x3c
    rcx = t138;

    // 0x14223dca5: mov r10, rdi
    r10 = v8110;

    // 0x14223dca8: shr r10, 0x20
    r10 = t139;

    // 0x14223dcac: shr r10, cl
    r10 = t140;

    // 0x14223dcb9: xor r10, rdi
    r10 = t141;

    // 0x14223dcbc: imul r10, rsi
    r10 = t142;

    // 0x14223dcc0: xor r10, rax
    r10 = t143;

    // 0x14223dcc3: sub r10, r14
    r10 = v8170;

    // 0x14223dcca: mov rax, r10
    rax = v8177;

    // 0x14223dccd: sub rax, r13
    rax = t144;

    // 0x14223dcd0: sub rax, r15
    rax = v8198;

    // 0x14223dcdd: add r10, rax
    r10 = t145;

    // 0x14223dce0: mov rax, qword ptr [rbp - 0x50]
    rax = v6183;

    // 0x14223dce4: add rax, r14
    rax = v8224;

    // 0x14223dcfa: add r14, rax
    r14 = v8245;

    // 0x14223dd0a: mov r11, r12
    r11 = v7471;

    // 0x14223dd11: mov r13, r8
    r13 = v7771;

    // 0x14223dd14: sub r13, rax
    r13 = v8275;

    // 0x14223dd21: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6371;

    // 0x14223dd25: mov rax, rbx
    rax = v8287;

    // 0x14223dd28: xor rax, rdi
    rax = t146;

    // 0x14223dd2b: imul rax, rdi
    rax = t147;

    // 0x14223dd2f: mov rcx, rax
    rcx = v8298;

    // 0x14223dd32: shr rcx, 0x3c
    rcx = t148;

    // 0x14223dd36: mov rdx, rax
    rdx = v8298;

    // 0x14223dd39: shr rdx, 0x20
    rdx = t149;

    // 0x14223dd3d: shr rdx, cl
    rdx = t150;

    // 0x14223dd4d: xor rdx, rax
    rdx = t151;

    // 0x14223dd50: imul rdx, rdi
    rdx = t152;

    // 0x14223dd5e: mov r13, rbx
    r13 = v8287;

    // 0x14223dd61: xor r13, rdi
    r13 = t153;

    // 0x14223dd64: imul r13, rdi
    r13 = t154;

    // 0x14223dd68: mov rcx, r13
    rcx = v8359;

    // 0x14223dd6b: shr rcx, 0x3c
    rcx = t155;

    // 0x14223dd6f: mov rsi, r13
    rsi = v8359;

    // 0x14223dd72: shr rsi, 0x20
    rsi = t156;

    // 0x14223dd76: shr rsi, cl
    rsi = t157;

    // 0x14223dd79: xor rsi, r13
    rsi = t158;

    // 0x14223dd7c: imul rsi, rdi
    rsi = t159;

    // 0x14223dd80: xor rdx, rsi
    rdx = t160;

    // 0x14223dd8d: xor r13, rdx
    r13 = t161;

    // 0x14223dd9a: mov rax, rbx
    rax = v8287;

    // 0x14223dd9d: xor rax, rdx
    rax = t162;

    // 0x14223dda0: imul rax, rdx
    rax = t163;

    // 0x14223dda4: mov rcx, rax
    rcx = v8426;

    // 0x14223dda7: shr rcx, 0x3c
    rcx = t164;

    // 0x14223ddab: mov rdi, rax
    rdi = v8426;

    // 0x14223ddae: shr rdi, 0x20
    rdi = t165;

    // 0x14223ddb2: shr rdi, cl
    rdi = t166;

    // 0x14223ddb5: xor rdi, rax
    rdi = t167;

    // 0x14223ddb8: imul rdi, rdx
    rdi = t168;

    // 0x14223ddbc: xor rdi, rsi
    rdi = t169;

    // 0x14223ddc9: xor rax, rdi
    rax = t170;

    // 0x14223dddd: add r14, r9
    r14 = v8253;

    // 0x14223dde0: or rax, r13
    rax = t171;

    // 0x14223dde3: sete dl
    rdx = t172;

    // 0x14223ddf0: mov r13, rbx
    r13 = v8287;

    // 0x14223ddf3: xor r13, rax
    r13 = t173;

    // 0x14223ddf6: imul r13, rax
    r13 = t174;

    // 0x14223ddfa: mov rcx, r13
    rcx = v8536;

    // 0x14223ddfd: shr rcx, 0x3c
    rcx = t175;

    // 0x14223de01: mov rdi, r13
    rdi = v8536;

    // 0x14223de04: shr rdi, 0x20
    rdi = t176;

    // 0x14223de08: shr rdi, cl
    rdi = t177;

    // 0x14223de0b: xor rdi, r13
    rdi = t178;

    // 0x14223de0e: imul rdi, rax
    rdi = t179;

    // 0x14223de15: xor rdi, rsi
    rdi = t180;

    // 0x14223de28: sete r13b
    r13 = t181;

    // 0x14223de36: mov rdi, rbx
    rdi = v8287;

    // 0x14223de39: xor rdi, rax
    rdi = t182;

    // 0x14223de3c: imul rdi, rax
    rdi = t183;

    // 0x14223de40: mov rcx, rdi
    rcx = v8620;

    // 0x14223de43: shr rcx, 0x3c
    rcx = t184;

    // 0x14223de47: mov rbx, rdi
    rbx = v8620;

    // 0x14223de4a: shr rbx, 0x20
    rbx = t185;

    // 0x14223de4e: shr rbx, cl
    rbx = t186;

    // 0x14223de57: xor rbx, rdi
    rbx = t187;

    // 0x14223de5a: imul rbx, rax
    rbx = t188;

    // 0x14223de5e: xor rbx, rsi
    rbx = t189;

    // 0x14223de61: add r8, rbx
    r8 = t190;

    // 0x14223de64: sub r8, r15
    r8 = v8676;

    // 0x14223de67: sub r8, r10
    r8 = v8684;

    // 0x14223de6a: sub r8, r9
    r8 = v8692;

    // 0x14223de77: add rax, r8
    rax = t191;

    // 0x14223de7e: add rax, r14
    rax = v8508;

    // 0x14223de81: mov rcx, rax
    rcx = v8722;

    // 0x14223dead: or rsi, qword ptr [rbp - 0xb0]
    rsi = v6256;

    // 0x14223deb4: mov r8, qword ptr [rbp - 0x50]
    r8 = v6183;

    // 0x14223debc: mov rax, qword ptr [rbp - 0x58]
    rax = v6196;

    // 0x14223dec4: mov rax, r9
    rax = v8754;

    // 0x14223dece: mov r9, r8
    r9 = v8817;

    // 0x14223dede: mov r15, qword ptr [rbp - 0x78]
    r15 = v7987;

    // 0x14223dee6: mov r14, rdi
    r14 = v8802;

    // 0x14223deec: sub r14, r8
    r14 = v8845;

    // 0x14223defc: add r14, rbx
    r14 = t192;

    // 0x14223deff: mov rax, qword ptr [rbp - 0x68]
    rax = v8491;

    // 0x14223df07: sub r14, r9
    r14 = v8871;

    // 0x14223df14: add r10, r14
    r10 = t193;

    // 0x14223df1b: or r13, rax
    r13 = v8879;

    // 0x14223df1e: mov rax, qword ptr [rbp - 8]
    rax = v8141;

    // 0x14223df22: or rsi, rax
    rsi = v8774;

    // 0x14223df25: or rsi, r13
    rsi = v8916;

    // 0x14223df32: imul rbx, rsi
    rbx = v8930;

    // 0x14223df43: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v6384;

    // 0x14223df4b: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5559;

    // 0x14223df5e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6386;

    // 0x14223df62: mov r14, qword ptr [rbp - 0x48]
    r14 = v6363;

    // 0x14223df66: sub r14, rbx
    r14 = v8976;

    // 0x14223df69: mov r11, qword ptr [rbp - 0x98]
    r11 = v7477;

    // 0x14223df70: or r11, qword ptr [rbp - 0x18]
    r11 = v8986;

    // 0x14223df86: sub rsi, r14
    rsi = v9001;

    // 0x14223df8d: mov rcx, r15
    rcx = v8837;

    // 0x14223df90: add rsi, r14
    rsi = v8995;

    // 0x14223df93: add rbx, rsi
    rbx = v9019;

    // 0x14223df96: mov r14, rbx
    r14 = v9027;

    // 0x14223df99: mov rbx, r13
    rbx = v8907;

    // 0x14223df9c: or rbx, rax
    rbx = v8914;

    // 0x14223dfa6: add rsi, r14
    rsi = v9035;

    // 0x14223dfb1: mov r14, qword ptr [rbp - 0x38]
    r14 = v6399;

    // 0x14223dfb5: mov r15, qword ptr [rbp - 0x30]
    r15 = v7254;

    // 0x14223dfb9: sub r15, r14
    r15 = t194;

    // 0x14223dfbc: imul r15, r11
    r15 = v9081;

    // 0x14223dfca: imul rsi, r14
    rsi = t195;

    // 0x14223dfce: sub rsi, r15
    rsi = t196;

    // 0x14223dfd5: add rsi, r15
    rsi = v9089;

    // 0x14223dfd8: add r14, rsi
    r14 = t197;

    // 0x14223dfdb: neg rsi
    rsi = t198;

    // 0x14223dfe2: add rsi, r14
    rsi = v9119;

    // 0x14223dff7: add rsi, qword ptr [rbp - 0x90]
    rsi = v9158;

    // 0x14223e005: imul rsi, r11
    rsi = v9170;

    // 0x14223e020: lea rbx, [rsi + r14]
    rbx = v9178;

    // 0x14223e024: mov rax, qword ptr [rbp - 0x80]
    rax = v8177;

    // 0x14223e028: sub rax, rbx
    rax = t199;

    // 0x14223e035: add r15, rax
    r15 = t200;

    // 0x14223e03b: sub rdx, r14
    rdx = v9234;

    // 0x14223e03e: mov r14, qword ptr [rbp - 8]
    r14 = v8141;

    // 0x14223e046: sub rdx, r15
    rdx = v9242;

    // 0x14223e05d: add rbx, r15
    rbx = v9274;

    // 0x14223e071: add rdx, rsi
    rdx = v9300;

    // 0x14223e07c: add r8, qword ptr [rbp - 0x60]
    r8 = v8754;

    // 0x14223e080: add r8, r9
    r8 = v9323;

    // 0x14223e090: add rdx, r10
    rdx = v9341;

    // 0x14223e0bb: add rdi, rsi
    rdi = v9384;

    // 0x14223e0d0: imul rax, r11
    rax = v9411;

    // 0x14223e0e5: imul rdi, r11
    rdi = v9419;

    // 0x14223e0fa: sub rdi, rsi
    rdi = v9427;

    // 0x14223e0fd: mov rcx, r14
    rcx = v9250;

    // 0x14223e104: sub rdi, rcx
    rdi = v9445;

    // 0x14223e107: mov r8, rdi
    r8 = v9459;

    // 0x14223e11f: add rax, rsi
    rax = v9483;

    // 0x14223e122: add rax, rcx
    rax = v9491;

    // 0x14223e125: add rax, rdi
    rax = v9499;

    // 0x14223e13c: pop rbp
    rbp = v6156;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9349;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9392;

    // 0x14038d65a: mov rsp, r12
    rsp = v8950;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t201;
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;
    zmm0 = t205;
    zmm0 = t206;
    zmm0 = t207;
    zmm0 = t208;
    zmm0 = t209;
    zmm0 = t210;

    // 0x14038d691: mov r12, rsp
    r12 = v10359;

    // 0x141c51c59: mov rbp, rsp
    rbp = v10451;

    // 0x141c51c63: mov rax, qword ptr [r12]
    rax = v10391;

    // 0x141c51c6b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c51c74: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v10412;

    // 0x141c51cce: mov r14, rsi
    r14 = v10527;

    // 0x141c51cd9: mov rdx, rsi
    rdx = v10586;

    // 0x141c51cdc: mov r9, rsi
    r9 = v10586;

    // 0x141c51ce2: mov rsi, rdx
    rsi = v10592;

    // 0x141c51cf8: imul rdi, rax
    rdi = v10612;

    // 0x141c51d02: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x141c51d07: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141c51d1b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141c51d36: mov r15, qword ptr [r12 + 0x158]
    r15 = v9139;

    // 0x141c51d42: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141c51d78: mov rsi, rdx
    rsi = v10592;

    // 0x141c51d8b: imul rdi, rax
    rdi = v10758;

    // 0x141c51dea: imul rsi, rax
    rsi = v10818;

    // 0x141c51e0d: mov rdx, r9
    rdx = v10590;

    // 0x141c51e20: imul rsi, rax
    rsi = v10929;

    // 0x141c51e35: mov rax, r8
    rax = v10657;

    // 0x141c51e70: sub rcx, rdx
    rcx = v11008;

    // 0x141c51e80: add rdx, r9
    rdx = v10590;

    // 0x141c51e87: mov rax, qword ptr [rax + rdx]
    rax = v10836;

    // 0x141c51e95: mov rdi, rax
    rdi = v11061;

    // 0x141c51e98: mov r14, rax
    r14 = v11061;

    // 0x141c51ea2: mov rcx, rdi
    rcx = v11076;

    // 0x141c51ea9: mov rax, rdi
    rax = v11076;

    // 0x141c51ebd: mov r9, r14
    r9 = v11067;

    // 0x141c51ec7: mov rcx, r9
    rcx = v11116;

    // 0x141c51ece: mov rsi, r9
    rsi = v11116;

    // 0x141c51ef6: mov r8, rcx
    r8 = v11176;

    // 0x141c51f0a: mov rdx, r14
    rdx = v11067;

    // 0x141c51f14: mov rcx, rdx
    rcx = v11207;

    // 0x141c51f1b: mov rdi, rdx
    rdi = v11207;

    // 0x141c51f63: mov r8, r14
    r8 = v11067;

    // 0x141c51f6d: mov rcx, r8
    rcx = v11319;

    // 0x141c51f74: mov r9, r8
    r9 = v11319;

    // 0x141c51faa: mov rdx, rbx
    rdx = v10548;

    // 0x141c51fb4: mov rcx, rbx
    rcx = v10548;

    // 0x141c51fbe: add rax, rcx
    rax = v11423;

    // 0x141c51fe9: mov rdx, rcx
    rdx = v11466;

    // 0x141c51ffb: mov r8, rdx
    r8 = v11507;

    // 0x141c5203a: mov r8, r14
    r8 = v11067;

    // 0x141c52044: mov rcx, r8
    rcx = v11603;

    // 0x141c5204b: mov rdx, r8
    rdx = v11603;

    // 0x141c52062: mov r8, r14
    r8 = v11067;

    // 0x141c52065: mov r11, r14
    r11 = v11067;

    // 0x141c5206f: mov rcx, r11
    rcx = v11652;

    // 0x141c52076: mov r14, r11
    r14 = v11652;

    // 0x141c52098: mov r9, r8
    r9 = v11641;

    // 0x141c520a6: mov rcx, r9
    rcx = v11725;

    // 0x141c520ad: mov r11, r9
    r11 = v11725;

    // 0x141c520db: mov rdx, rax
    rdx = v11585;

    // 0x141c520f4: mov r11, r8
    r11 = v11641;

    // 0x141c520fe: mov rcx, r11
    rcx = v11827;

    // 0x141c52105: mov rbx, r11
    rbx = v11827;

    // 0x141c5210c: shr rbx, cl
    rbx = v11842;

    // 0x141c52145: add rcx, rdx
    rcx = v11792;

    // 0x141c52148: mov r9, rcx
    r9 = v11920;

    // 0x141c5218a: mov rbx, rcx
    rbx = v11987;

    // 0x141c5218d: mov r13, qword ptr [rbp - 0x18]
    r13 = v10527;

    // 0x141c5219f: mov r8, qword ptr [rbp - 0x28]
    r8 = v10685;

    // 0x141c521a3: mov r11, r8
    r11 = v12005;

    // 0x141c521a6: xor r11, rdi
    r11 = t211;

    // 0x141c521a9: imul r11, rdi
    r11 = t212;

    // 0x141c521ad: mov rcx, r11
    rcx = v12016;

    // 0x141c521b0: shr rcx, 0x3c
    rcx = t213;

    // 0x141c521b4: mov rax, r11
    rax = v12016;

    // 0x141c521b7: shr rax, 0x20
    rax = t214;

    // 0x141c521bb: shr rax, cl
    rax = t215;

    // 0x141c521be: add rbx, rdx
    rbx = v11995;

    // 0x141c521c8: xor rax, r11
    rax = t216;

    // 0x141c521cb: imul rax, rdi
    rax = t217;

    // 0x141c521d9: mov rdi, r8
    rdi = v12005;

    // 0x141c521dc: xor rdi, rdx
    rdi = t218;

    // 0x141c521df: imul rdi, rdx
    rdi = t219;

    // 0x141c521e3: mov rcx, rdi
    rcx = v12086;

    // 0x141c521e6: shr rcx, 0x3c
    rcx = t220;

    // 0x141c521ea: mov r11, rdi
    r11 = v12086;

    // 0x141c521ed: shr r11, 0x20
    r11 = t221;

    // 0x141c521f1: shr r11, cl
    r11 = t222;

    // 0x141c521f4: xor r11, rdi
    r11 = t223;

    // 0x141c521f7: imul r11, rdx
    r11 = t224;

    // 0x141c521fb: xor r11, rax
    r11 = t225;

    // 0x141c52208: add rdx, r11
    rdx = t226;

    // 0x141c52215: mov rbx, r8
    rbx = v12005;

    // 0x141c52218: xor rbx, r11
    rbx = t227;

    // 0x141c5221b: imul rbx, r11
    rbx = t228;

    // 0x141c5221f: mov rcx, rbx
    rcx = v12154;

    // 0x141c52222: shr rcx, 0x3c
    rcx = t229;

    // 0x141c52226: mov rdi, rbx
    rdi = v12154;

    // 0x141c52229: shr rdi, 0x20
    rdi = t230;

    // 0x141c5222d: shr rdi, cl
    rdi = t231;

    // 0x141c52230: xor rdi, rbx
    rdi = t232;

    // 0x141c52233: imul rdi, r11
    rdi = t233;

    // 0x141c52237: xor rdi, rax
    rdi = t234;

    // 0x141c52244: mov rbx, r8
    rbx = v12005;

    // 0x141c52247: xor rbx, r11
    rbx = t235;

    // 0x141c5224a: imul rbx, r11
    rbx = t236;

    // 0x141c5224e: mov rcx, rbx
    rcx = v12212;

    // 0x141c52251: shr rcx, 0x3c
    rcx = t237;

    // 0x141c5225c: mov r12, rbx
    r12 = v12212;

    // 0x141c5225f: shr r12, 0x20
    r12 = t238;

    // 0x141c52263: shr r12, cl
    r12 = t239;

    // 0x141c52270: xor rcx, rdi
    rcx = t240;

    // 0x141c52273: xor r12, rbx
    r12 = t241;

    // 0x141c52276: imul r12, r11
    r12 = t242;

    // 0x141c5227a: xor r12, rax
    r12 = t243;

    // 0x141c52287: xor r11, r12
    r11 = t244;

    // 0x141c5228a: sub r9, qword ptr [rbp - 0x68]
    r9 = v11928;

    // 0x141c5229b: or r11, rcx
    r11 = t245;

    // 0x141c5229e: sete dil
    rdi = t246;

    // 0x141c522ac: mov rbx, r8
    rbx = v12005;

    // 0x141c522af: xor rbx, r11
    rbx = t247;

    // 0x141c522b2: imul rbx, r11
    rbx = t248;

    // 0x141c522b6: mov rcx, rbx
    rcx = v12338;

    // 0x141c522b9: shr rcx, 0x3c
    rcx = t249;

    // 0x141c522bd: mov r12, rbx
    r12 = v12338;

    // 0x141c522c0: shr r12, 0x20
    r12 = t250;

    // 0x141c522c4: shr r12, cl
    r12 = t251;

    // 0x141c522c7: xor r12, rbx
    r12 = t252;

    // 0x141c522ca: imul r12, r11
    r12 = t253;

    // 0x141c522ce: xor r12, rax
    r12 = t254;

    // 0x141c522e0: sete al
    rax = t255;

    // 0x141c522e3: and eax, edi
    rax = t256;

    // 0x141c522e5: imul rax, rdx
    rax = t257;

    // 0x141c522f3: mov rbx, r10
    rbx = v10642;

    // 0x141c522f6: xor rbx, r11
    rbx = t258;

    // 0x141c522f9: imul rbx, r11
    rbx = t259;

    // 0x141c522fd: mov rcx, rbx
    rcx = v12427;

    // 0x141c52300: shr rcx, 0x3c
    rcx = t260;

    // 0x141c52304: mov rdi, rbx
    rdi = v12427;

    // 0x141c52307: shr rdi, 0x20
    rdi = t261;

    // 0x141c5230b: shr rdi, cl
    rdi = t262;

    // 0x141c52318: mov r13, r10
    r13 = v10642;

    // 0x141c5231b: xor r13, r12
    r13 = t263;

    // 0x141c5231e: imul r13, r12
    r13 = t264;

    // 0x141c52322: mov rcx, r13
    rcx = v12467;

    // 0x141c52325: shr rcx, 0x3c
    rcx = t265;

    // 0x141c52329: mov rdx, r13
    rdx = v12467;

    // 0x141c5232c: shr rdx, 0x20
    rdx = t266;

    // 0x141c52330: shr rdx, cl
    rdx = t267;

    // 0x141c52333: xor rdi, rbx
    rdi = t268;

    // 0x141c52336: imul rdi, r11
    rdi = t269;

    // 0x141c5233a: xor rdx, r13
    rdx = t270;

    // 0x141c5233d: imul rdx, r12
    rdx = t271;

    // 0x141c52341: xor rdi, rdx
    rdi = t272;

    // 0x141c5234e: xor rcx, rdi
    rcx = t273;

    // 0x141c52351: mov r9, rcx
    r9 = v12527;

    // 0x141c52365: mov r11, r10
    r11 = v10642;

    // 0x141c52368: xor r11, rdi
    r11 = t274;

    // 0x141c5236b: imul r11, rdi
    r11 = t275;

    // 0x141c5236f: mov rcx, r11
    rcx = v12558;

    // 0x141c52372: shr rcx, 0x3c
    rcx = t276;

    // 0x141c52376: mov r12, r11
    r12 = v12558;

    // 0x141c52379: shr r12, 0x20
    r12 = t277;

    // 0x141c5237d: shr r12, cl
    r12 = t278;

    // 0x141c52380: xor r12, r11
    r12 = t279;

    // 0x141c52383: imul r12, rdi
    r12 = t280;

    // 0x141c52387: xor r12, rdx
    r12 = t281;

    // 0x141c52394: xor rcx, r12
    rcx = t282;

    // 0x141c52397: mov r12, rcx
    r12 = v12607;

    // 0x141c523ab: xor r10, rdi
    r10 = t283;

    // 0x141c523ae: imul r10, rdi
    r10 = t284;

    // 0x141c523b2: mov rcx, r10
    rcx = v12636;

    // 0x141c523b5: shr rcx, 0x3c
    rcx = t285;

    // 0x141c523b9: mov r11, r10
    r11 = v12636;

    // 0x141c523bc: shr r11, 0x20
    r11 = t286;

    // 0x141c523c0: shr r11, cl
    r11 = t287;

    // 0x141c523c3: xor r11, r10
    r11 = t288;

    // 0x141c523c6: imul r11, rdi
    r11 = t289;

    // 0x141c523ca: xor r11, rdx
    r11 = t290;

    // 0x141c523d7: xor rbx, r11
    rbx = t291;

    // 0x141c523da: mov r13, qword ptr [rbp - 0x50]
    r13 = v10499;

    // 0x141c523e1: mov r8, qword ptr [rbp - 0x10]
    r8 = v10546;

    // 0x141c523f6: sub r11, rax
    r11 = t292;

    // 0x141c523fd: mov rcx, r12
    rcx = v12614;

    // 0x141c52400: or rcx, r9
    rcx = t293;

    // 0x141c52403: or rcx, rbx
    rcx = t294;

    // 0x141c5240b: sete cl
    rcx = t295;

    // 0x141c5240e: or ecx, r15d
    rcx = t296;

    // 0x141c52411: mov rdi, rcx
    rdi = v12751;

    // 0x141c5241e: mov r10, qword ptr [rbp - 0x20]
    r10 = v11641;

    // 0x141c52429: mov rcx, r10
    rcx = v12771;

    // 0x141c52430: mov r15, r10
    r15 = v12771;

    // 0x141c52437: shr r15, cl
    r15 = v12786;

    // 0x141c52452: add r11, rax
    r11 = v12412;

    // 0x141c52455: mov rax, r15
    rax = v12829;

    // 0x141c52458: sub rax, r11
    rax = t297;

    // 0x141c52465: mov r9, qword ptr [rbp - 0x38]
    r9 = v10659;

    // 0x141c52469: mov r12, r9
    r12 = v12867;

    // 0x141c5246c: xor r12, r10
    r12 = t298;

    // 0x141c5246f: imul r12, r10
    r12 = t299;

    // 0x141c52473: mov rcx, r12
    rcx = v12878;

    // 0x141c52476: shr rcx, 0x3c
    rcx = t300;

    // 0x141c5247a: mov r15, r12
    r15 = v12878;

    // 0x141c5247d: shr r15, 0x20
    r15 = t301;

    // 0x141c52481: shr r15, cl
    r15 = t302;

    // 0x141c5248e: add rsi, rax
    rsi = t303;

    // 0x141c5249f: sub r8, r11
    r8 = t304;

    // 0x141c524a2: sub r8, rsi
    r8 = v12923;

    // 0x141c524a5: xor r15, r12
    r15 = t305;

    // 0x141c524a8: imul r15, r10
    r15 = t306;

    // 0x141c524b6: mov r12, r9
    r12 = v12867;

    // 0x141c524b9: xor r12, r10
    r12 = t307;

    // 0x141c524bc: imul r12, r10
    r12 = t308;

    // 0x141c524c0: mov rcx, r12
    rcx = v12961;

    // 0x141c524c3: shr rcx, 0x3c
    rcx = t309;

    // 0x141c524c7: mov rdx, r12
    rdx = v12961;

    // 0x141c524ca: shr rdx, 0x20
    rdx = t310;

    // 0x141c524ce: shr rdx, cl
    rdx = t311;

    // 0x141c524d1: xor rdx, r12
    rdx = t312;

    // 0x141c524d4: imul rdx, r10
    rdx = t313;

    // 0x141c524d8: xor r15, rdx
    r15 = t314;

    // 0x141c524e5: xor r10, r15
    r10 = t315;

    // 0x141c524f2: mov rax, r9
    rax = v12867;

    // 0x141c524f5: xor rax, r15
    rax = t316;

    // 0x141c524f8: imul rax, r15
    rax = t317;

    // 0x141c524fc: mov rcx, rax
    rcx = v13028;

    // 0x141c524ff: shr rcx, 0x3c
    rcx = t318;

    // 0x141c52503: mov r12, rax
    r12 = v13028;

    // 0x141c52506: shr r12, 0x20
    r12 = t319;

    // 0x141c5250a: shr r12, cl
    r12 = t320;

    // 0x141c5250d: xor r12, rax
    r12 = t321;

    // 0x141c52510: imul r12, r15
    r12 = t322;

    // 0x141c52514: xor r12, rdx
    r12 = t323;

    // 0x141c52521: xor r15, r12
    r15 = t324;

    // 0x141c5252e: xor r9, rdi
    r9 = t325;

    // 0x141c52531: imul r9, rdi
    r9 = t326;

    // 0x141c52535: mov rcx, r9
    rcx = v13093;

    // 0x141c52538: shr rcx, 0x3c
    rcx = t327;

    // 0x141c5253c: mov r12, r9
    r12 = v13093;

    // 0x141c5253f: shr r12, 0x20
    r12 = t328;

    // 0x141c52543: shr r12, cl
    r12 = t329;

    // 0x141c52546: or r15, r10
    r15 = t330;

    // 0x141c52549: xor r12, r9
    r12 = t331;

    // 0x141c5254c: imul r12, rdi
    r12 = t332;

    // 0x141c52550: xor r12, rdx
    r12 = t333;

    // 0x141c5255d: xor rax, r12
    rax = t334;

    // 0x141c52563: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10527;

    // 0x141c52570: mov r9, rcx
    r9 = v13167;

    // 0x141c52577: or rax, r15
    rax = t335;

    // 0x141c5257f: sete al
    rax = t336;

    // 0x141c52582: or eax, dword ptr [rbp - 0x30]
    rax = t337;

    // 0x141c52587: mov r15, rax
    r15 = v13205;

    // 0x141c52594: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11641;

    // 0x141c52598: mov rdx, rdi
    rdx = v13216;

    // 0x141c525a2: mov rcx, rdx
    rcx = v13227;

    // 0x141c525a9: mov r10, rdx
    r10 = v13227;

    // 0x141c525c4: mov rax, r10
    rax = v13267;

    // 0x141c525c7: sub rax, r11
    rax = t338;

    // 0x141c525ca: sub rax, rsi
    rax = v13287;

    // 0x141c525cd: sub rax, r8
    rax = v13295;

    // 0x141c525da: add rcx, rax
    rcx = t339;

    // 0x141c525dd: add r11, qword ptr [rbp - 0x78]
    r11 = t340;

    // 0x141c525e1: add r11, rsi
    r11 = v13321;

    // 0x141c525e4: add r11, r8
    r11 = v13329;

    // 0x141c525f9: add r11, rax
    r11 = t341;

    // 0x141c525fc: add r11, rcx
    r11 = v13362;

    // 0x141c52606: or rbx, qword ptr [rbp - 0x88]
    rbx = t342;

    // 0x141c5260d: mov rax, rdi
    rax = v13216;

    // 0x141c52610: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10486;

    // 0x141c52614: sub rax, rsi
    rax = t343;

    // 0x141c52617: or r15, r9
    r15 = v13173;

    // 0x141c5261e: or rbx, qword ptr [rbp - 0x90]
    rbx = t344;

    // 0x141c52625: setne cl
    rcx = t345;

    // 0x141c52628: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v11375;

    // 0x141c52640: and dl, cl
    rdx = t346;

    // 0x141c52642: or dl, byte ptr [rbp - 1]
    rdx = t347;

    // 0x141c52645: movzx ecx, dl
    rcx = t348;

    // 0x141c52648: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12698;

    // 0x141c5264e: or rcx, r15
    rcx = v13408;

    // 0x141c52655: mov r8, rcx
    r8 = v13487;

    // 0x141c52658: mov rax, rsi
    rax = v13398;

    // 0x141c5265b: mov r9, rsi
    r9 = v13398;

    // 0x141c5265e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10711;

    // 0x141c52662: sub rax, rcx
    rax = v13493;

    // 0x141c52665: mov r12, qword ptr [rbp - 0x10]
    r12 = v12800;

    // 0x141c52669: or r12, rdx
    r12 = v13471;

    // 0x141c52670: add r12, rcx
    r12 = v13497;

    // 0x141c52681: imul rsi, qword ptr [rbp - 0x28]
    rsi = t349;

    // 0x141c52686: mov eax, esi
    rax = t350;

    // 0x141c52688: mov r15, qword ptr [rbp - 0x58]
    r15 = v10644;

    // 0x141c5268c: and eax, r15d
    rax = t351;

    // 0x141c5268f: add eax, eax
    rax = t352;

    // 0x141c52691: lea r11d, [rsi + r15]
    r11 = t353;

    // 0x141c52695: mov edi, r11d
    rdi = t353;

    // 0x141c52698: sub r11d, eax
    r11 = t354;

    // 0x141c5269b: mov rdx, r15
    rdx = v13539;

    // 0x141c5269e: shr rdx, 0x15
    rdx = t355;

    // 0x141c526a2: mov rax, rsi
    rax = v13532;

    // 0x141c526a5: shr rax, 0x15
    rax = t356;

    // 0x141c526a9: and edx, eax
    rdx = t357;

    // 0x141c526ab: add r8, r9
    r8 = v13495;

    // 0x141c526b2: mov r8d, r15d
    r8 = t358;

    // 0x141c526ba: and r8d, ebx
    r8 = t359;

    // 0x141c526bd: and edi, ebx
    rdi = t360;

    // 0x141c526bf: and r11d, ebx
    r11 = t361;

    // 0x141c526c2: mov rax, r15
    rax = v13539;

    // 0x141c526c5: shr rax, 0x16
    rax = t362;

    // 0x141c526c9: mov rcx, rsi
    rcx = v13532;

    // 0x141c526cc: shr rcx, 0x16
    rcx = t363;

    // 0x141c526d0: lea r14d, [rcx + rax]
    r14 = t364;

    // 0x141c526d4: and eax, ebx
    rax = t365;

    // 0x141c526e1: seta bl
    rbx = t366;

    // 0x141c526ea: seta r9b
    r9 = t367;

    // 0x141c526ee: add r14d, ebx
    r14 = t368;

    // 0x141c526f1: mov r8d, r14d
    r8 = t368;

    // 0x141c526f4: and r8d, r10d
    r8 = t369;

    // 0x141c526f7: sub r14d, edx
    r14 = t370;

    // 0x141c526fa: sub r14d, r9d
    r14 = t371;

    // 0x141c526fd: and r10d, r14d
    r10 = t372;

    // 0x141c52700: shl r14, 0x16
    r14 = t373;

    // 0x141c52704: or r11, r14
    r11 = t374;

    // 0x141c52707: mov rdi, r15
    rdi = v13539;

    // 0x141c5270a: shr rdi, 0x2b
    rdi = t375;

    // 0x141c5270e: mov r13, rsi
    r13 = v13532;

    // 0x141c52711: shr rsi, 0x2b
    rsi = t376;

    // 0x141c52715: and edi, esi
    rdi = t377;

    // 0x141c52717: mov rsi, r15
    rsi = v13539;

    // 0x141c5271a: shr rsi, 0x2c
    rsi = t378;

    // 0x141c5271e: shr r13, 0x2c
    r13 = t379;

    // 0x141c52728: seta r14b
    r14 = t380;

    // 0x141c5272c: add ecx, ebx
    rcx = t381;

    // 0x141c52736: sete al
    rax = t382;

    // 0x141c52739: and eax, ebx
    rax = t383;

    // 0x141c5273b: or eax, r14d
    rax = t384;

    // 0x141c52743: seta cl
    rcx = t385;

    // 0x141c52746: add edx, r9d
    rdx = t386;

    // 0x141c52749: neg edx
    rdx = t387;

    // 0x141c52753: sete bl
    rbx = t388;

    // 0x141c52756: and ebx, r9d
    rbx = t389;

    // 0x141c52759: or ebx, ecx
    rbx = t390;

    // 0x141c5275b: add ebx, edi
    rbx = t391;

    // 0x141c5275d: add r13d, esi
    r13 = t392;

    // 0x141c52760: add r13d, eax
    r13 = t393;

    // 0x141c52763: sub r13d, ebx
    r13 = t394;

    // 0x141c52770: and r11, rax
    r11 = t395;

    // 0x141c52773: shl r13, 0x2c
    r13 = t396;

    // 0x141c52777: or r11, r13
    r11 = t397;

    // 0x141c5277a: mov rax, r11
    rax = v13989;

    // 0x141c5277d: sub rax, r12
    rax = v13996;

    // 0x141c52785: mov rcx, r15
    rcx = v13539;

    // 0x141c52788: sub rcx, r12
    rcx = v14010;

    // 0x141c5278b: add r12, rax
    r12 = v14006;

    // 0x141c5278e: sub rcx, rax
    rcx = v14012;

    // 0x141c52796: add rcx, r12
    rcx = v14020;

    // 0x141c527a7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11641;

    // 0x141c527ab: mov rdx, rdi
    rdx = v14061;

    // 0x141c527b5: mov rcx, rdx
    rcx = v14072;

    // 0x141c527bc: mov rsi, rdx
    rsi = v14072;

    // 0x141c527d7: mov rdx, rdi
    rdx = v14061;

    // 0x141c527e1: mov rcx, rdx
    rcx = v14123;

    // 0x141c527e8: mov r8, rdx
    r8 = v14123;

    // 0x141c52821: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10548;

    // 0x141c5282f: mov r9, rcx
    r9 = v14200;

    // 0x141c52836: mov rbx, rdx
    rbx = v14181;

    // 0x141c5285e: mov rsi, rcx
    rsi = v14200;

    // 0x141c528be: sub rdx, rax
    rdx = v14410;

    // 0x141c528c1: add rax, rcx
    rax = v14200;

    // 0x141c528c4: mov rbx, rcx
    rbx = v14200;

    // 0x141c528cc: add rdx, rax
    rdx = v14422;

    // 0x141c528ed: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10672;

    // 0x141c528f4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10836;

    // 0x141c528fb: sub rcx, rdx
    rcx = v14476;

    // 0x141c528fe: mov r10, qword ptr [rbp - 0x48]
    r10 = v12698;

    // 0x141c52912: mov r14, r13
    r14 = v14466;

    // 0x141c52991: sub r9, rcx
    r9 = v14691;

    // 0x141c52994: sub rax, rsi
    rax = v14685;

    // 0x141c52997: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12800;

    // 0x141c5299f: add rsi, rax
    rsi = v14715;

    // 0x141c529a2: sub r9, rax
    r9 = v14697;

    // 0x141c529a5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13408;

    // 0x141c529ad: add r9, rsi
    r9 = v14719;

    // 0x141c529be: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10685;

    // 0x141c529c2: sub rax, rdx
    rax = t398;

    // 0x141c529cf: add rsi, rax
    rsi = t399;

    // 0x141c529f1: lea rax, [rsi + rdx]
    rax = v14758;

    // 0x141c529f5: sub rdi, rax
    rdi = t400;

    // 0x141c52a02: add r8, rdi
    r8 = t401;

    // 0x141c52a0f: imul rdx, rdi
    rdx = t402;

    // 0x141c52a13: sub rdx, rsi
    rdx = v14819;

    // 0x141c52a1a: add rax, r8
    rax = v14797;

    // 0x141c52a1d: sub rdx, r8
    rdx = v14823;

    // 0x141c52a24: add rdx, rax
    rdx = v14835;

    // 0x141c52a2b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10486;

    // 0x141c52a2f: mov eax, edx
    rax = t403;

    // 0x141c52a31: and eax, r15d
    rax = t404;

    // 0x141c52a39: mov esi, edx
    rsi = t405;

    // 0x141c52a3b: and esi, edi
    rsi = t406;

    // 0x141c52a3d: add esi, esi
    rsi = t407;

    // 0x141c52a3f: add edi, edx
    rdi = t408;

    // 0x141c52a41: and edi, r15d
    rdi = t409;

    // 0x141c52a44: neg esi
    rsi = t410;

    // 0x141c52a46: add esi, edx
    rsi = t411;

    // 0x141c52a48: add esi, 0x556c03
    rsi = t412;

    // 0x141c52a4e: and esi, r15d
    rsi = t413;

    // 0x141c52a51: mov r8, rdx
    r8 = v14874;

    // 0x141c52a54: shr r8, 0x18
    r8 = t414;

    // 0x141c52a58: mov r13d, r8d
    r13 = t415;

    // 0x141c52a5b: and r13d, r15d
    r13 = t416;

    // 0x141c52a5e: mov rbx, rdx
    rbx = v14874;

    // 0x141c52a61: shr rbx, 0x17
    rbx = t417;

    // 0x141c52a65: and ebx, 0xffcd421c
    rbx = t418;

    // 0x141c52a70: seta r14b
    r14 = t419;

    // 0x141c52a76: mov rax, qword ptr [rbp - 0x68]
    rax = v11447;

    // 0x141c52a7e: lea rdi, [rax + rcx]
    rdi = v15025;

    // 0x141c52a82: adc r8d, 0xffe6a10e
    r8 = t420;

    // 0x141c52a89: mov eax, r8d
    rax = t420;

    // 0x141c52a8c: sub eax, ebx
    rax = t421;

    // 0x141c52a8e: sub eax, r14d
    rax = t422;

    // 0x141c52a91: mov r12d, eax
    r12 = t422;

    // 0x141c52a94: shl rax, 0x18
    rax = t423;

    // 0x141c52a98: or rsi, rax
    rsi = t424;

    // 0x141c52a9b: and r12d, r15d
    r12 = t425;

    // 0x141c52a9e: and r8d, r15d
    r8 = t426;

    // 0x141c52aa1: mov rax, rdx
    rax = v14874;

    // 0x141c52aa4: shr rax, 0x30
    rax = t427;

    // 0x141c52aa8: shr rdx, 0x2f
    rdx = t428;

    // 0x141c52aac: and edx, 0x3311
    rdx = t429;

    // 0x141c52ab2: or ebx, r14d
    rbx = t430;

    // 0x141c52ab5: neg ebx
    rbx = t431;

    // 0x141c52abf: sete cl
    rcx = t432;

    // 0x141c52ac2: and ecx, r14d
    rcx = t433;

    // 0x141c52aca: seta bl
    rbx = t434;

    // 0x141c52acd: mov r14, qword ptr [rbp - 0xe0]
    r14 = v12045;

    // 0x141c52ad4: mov r15, qword ptr [rbp - 0xd0]
    r15 = v12296;

    // 0x141c52adf: or ebx, ecx
    rbx = t435;

    // 0x141c52ae1: add ebx, edx
    rbx = t436;

    // 0x141c52ae6: mov r12, qword ptr [rbp - 0xd8]
    r12 = v10368;

    // 0x141c52aed: mov r10, qword ptr [rbp - 0x98]
    r10 = v13370;

    // 0x141c52af8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13598;

    // 0x141c52b01: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14040;

    // 0x141c52b0d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14436;

    // 0x141c52b21: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14855;

    // 0x141c52b2d: adc ax, 0
    rax = t437;

    // 0x141c52b31: sub eax, ebx
    rax = t438;

    // 0x141c52b3d: and rsi, rcx
    rsi = t439;

    // 0x141c52b40: add eax, 0x1988
    rax = t440;

    // 0x141c52b45: shl rax, 0x30
    rax = t441;

    // 0x141c52b49: or rsi, rax
    rsi = t442;

    // 0x141c52b4c: mov rax, qword ptr [rbp - 0x50]
    rax = v10499;

    // 0x141c52b5b: mov r9, qword ptr [rbp - 0x10]
    r9 = v12800;

    // 0x141c52b5f: or rax, r9
    rax = v15352;

    // 0x141c52b62: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10698;

    // 0x141c52b69: sub rdx, rsi
    rdx = t443;

    // 0x141c52b6c: imul rax, rdx
    rax = v15370;

    // 0x141c52b70: sub r11, rsi
    r11 = t444;

    // 0x141c52b73: lea rcx, [rax + rsi]
    rcx = t445;

    // 0x141c52b77: sub r11, rax
    r11 = t446;

    // 0x141c52b7a: sub rdx, rax
    rdx = t447;

    // 0x141c52b7d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v13167;

    // 0x141c52b85: add rcx, r11
    rcx = v15390;

    // 0x141c52b88: sub rdx, r11
    rdx = v15400;

    // 0x141c52b8b: mov r8, qword ptr [rbp - 0x18]
    r8 = v13212;

    // 0x141c52b93: add rdx, rcx
    rdx = v15414;

    // 0x141c52ba8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10473;

    // 0x141c52bc4: add rcx, rax
    rcx = v15479;

    // 0x141c52bf5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12698;

    // 0x141c52c1c: add rcx, rsi
    rcx = v15551;

    // 0x141c52c2a: sub rsi, rcx
    rsi = v15547;

    // 0x141c52c37: add rdx, rsi
    rdx = v15581;

    // 0x141c52c3e: sub rsi, rdx
    rsi = v15573;

    // 0x141c52c41: mov rdi, rsi
    rdi = v15595;

    // 0x141c52c4e: add rsi, rdi
    rsi = v15605;

    // 0x141c52c55: add rax, qword ptr [rbp - 0x70]
    rax = v10657;

    // 0x141c52c59: add rax, rcx
    rax = v15619;

    // 0x141c52c5c: add rax, rdx
    rax = v15627;

    // 0x141c52c5f: add rax, rsi
    rax = v15635;

    // 0x141c52c62: add rax, r10
    rax = t448;

    // 0x141c52c6f: add rcx, rax
    rcx = t449;

    // 0x141c52c79: pop rbp
    rbp = v9547;

    // 0x1403bf2f5: mov rsp, r12
    rsp = v15212;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15227;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v15240;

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
    rax = v14741;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15277;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15436;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bf305: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t464;
    *(uint8_t*)0x7fff001fee96 = t465;
    *(uint8_t*)0x7fff001fee95 = t466;
    *(uint8_t*)0x7fff001fee94 = t467;
    *(uint8_t*)0x7fff001fee93 = t468;
    *(uint8_t*)0x7fff001fee92 = t469;
    *(uint8_t*)0x7fff001fee91 = t470;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t485;
    *(uint8_t*)0x7fff001fef2e = t486;
    *(uint8_t*)0x7fff001fef2d = t487;
    *(uint8_t*)0x7fff001fef2c = t488;
    *(uint8_t*)0x7fff001fef2b = t489;
    *(uint8_t*)0x7fff001fef2a = t490;
    *(uint8_t*)0x7fff001fef29 = t491;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t492;
    *(uint8_t*)0x7fff001fef3e = t493;
    *(uint8_t*)0x7fff001fef3d = t494;
    *(uint8_t*)0x7fff001fef3c = t495;
    *(uint8_t*)0x7fff001fef3b = t496;
    *(uint8_t*)0x7fff001fef3a = t497;
    *(uint8_t*)0x7fff001fef39 = t498;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t499;
    *(uint8_t*)0x7fff001fef46 = t500;
    *(uint8_t*)0x7fff001fef45 = t501;
    *(uint8_t*)0x7fff001fef44 = t502;
    *(uint8_t*)0x7fff001fef43 = t503;
    *(uint8_t*)0x7fff001fef42 = t504;
    *(uint8_t*)0x7fff001fef41 = t505;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t513;
    *(uint8_t*)0x7fff001fef96 = t514;
    *(uint8_t*)0x7fff001fef95 = t515;
    *(uint8_t*)0x7fff001fef94 = t516;
    *(uint8_t*)0x7fff001fef93 = t517;
    *(uint8_t*)0x7fff001fef92 = t518;
    *(uint8_t*)0x7fff001fef91 = t519;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t520;
    *(uint8_t*)0x7fff001fef9e = t521;
    *(uint8_t*)0x7fff001fef9d = t522;
    *(uint8_t*)0x7fff001fef9c = t523;
    *(uint8_t*)0x7fff001fef9b = t524;
    *(uint8_t*)0x7fff001fef9a = t525;
    *(uint8_t*)0x7fff001fef99 = t526;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140498bd2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142082742: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142082753: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14223d637: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14223d646: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14223d690: cmp r14, rax
    *(bytes<0>*)<sym> = 0x970adfe601e78eb7;

    // 0x14223d696: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2865;

    // 0x14223d6a7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x970adfe601e78eb8;

    // 0x14223d6bc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xce3ab711baa7512e;

    // 0x14223d6cf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xce3ab711baa7512d;

    // 0x14223d703: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t534;
    *(uint8_t*)0x7fff001fee0e = t535;
    *(uint8_t*)0x7fff001fee0d = t536;
    *(uint8_t*)0x7fff001fee0c = t537;
    *(uint8_t*)0x7fff001fee0b = t538;
    *(uint8_t*)0x7fff001fee0a = t539;
    *(uint8_t*)0x7fff001fee09 = t540;
    *(uint64_t*)0x7fff001fee08 = v2980;

    // 0x14223d717: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2995;

    // 0x14223d723: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t541;
    *(uint8_t*)0x7fff001fedfe = t542;
    *(uint8_t*)0x7fff001fedfd = t543;
    *(uint8_t*)0x7fff001fedfc = t544;
    *(uint8_t*)0x7fff001fedfb = t545;
    *(uint8_t*)0x7fff001fedfa = t546;
    *(uint8_t*)0x7fff001fedf9 = t547;
    *(uint64_t*)0x7fff001fedf8 = v3008;

    // 0x14223d731: mov qword ptr [r8 + rsi], r10
    *(uint64_t*)0x7fff001fed78 = v2972;

    // 0x14223d769: mov qword ptr [r8 + rsi], r10
    *(uint64_t*)0x7fff001fed78 = v2972;

    // 0x14223d76d: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2972;

    // 0x14223d795: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14223d7ac: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x14223d7fb: cmp r9, 0x40
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x14223d81e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3324;

    // 0x14223d822: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14223d82d: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v2993;

    // 0x14223d837: cmp r12, r14
    *(bytes<0>*)<sym> = 0x48;

    // 0x14223d84b: mov qword ptr [r13 + r11], r10
    *(uint64_t*)0x7fff001fed78 = v2972;

    // 0x14223d86b: cmp r12, r14
    *(bytes<0>*)<sym> = 0x50;

    // 0x14223d87f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3478;

    // 0x14223d9a0: mov dword ptr [rcx + rbx], esi
    *(uint32_t*)0x7fff001fed78 = 0xdbfdf762;

    // 0x14223d9ab: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xdc;
    *(uint8_t*)0x7fff001fed7e = 0x85;
    *(uint8_t*)0x7fff001fed7d = 0x65;
    *(uint8_t*)0x7fff001fed7c = 0x4b;
    *(uint8_t*)0x7fff001fed7b = 0xec;
    *(uint8_t*)0x7fff001fed7a = 0x5;
    *(uint8_t*)0x7fff001fed79 = 0xf8;
    *(uint64_t*)0x7fff001fed78 = v3813;

    // 0x14223d9c6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7a3b35dab0cf61a9;

    // 0x14223d9cd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3863;

    // 0x14223da97: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4086;

    // 0x14223daa7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4106;

    // 0x14223dacf: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4015;

    // 0x14223db09: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfd4f69ab9fb3a801;

    // 0x14223db40: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4293;

    // 0x14223db4e: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4322;

    // 0x14223dc34: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4596;

    // 0x14223dc80: cmp r11, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x14223dcb5: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4750;

    // 0x14223dcc6: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t549;
    *(uint8_t*)0x7fff001fedb6 = t550;
    *(uint8_t*)0x7fff001fedb5 = t551;
    *(uint8_t*)0x7fff001fedb4 = t552;
    *(uint8_t*)0x7fff001fedb3 = t553;
    *(uint8_t*)0x7fff001fedb2 = t554;
    *(uint8_t*)0x7fff001fedb1 = t555;
    *(uint64_t*)0x7fff001fedb0 = v4786;

    // 0x14223dce7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4835;

    // 0x14223dd07: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8b5e01865a6f6a4c;

    // 0x14223ddd5: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5100;

    // 0x14223de25: cmp rdi, rax
    *(bytes<0>*)<sym> = t556;

    // 0x14223de84: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5331;

    // 0x14223dec7: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v5363;

    // 0x14223df52: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v5339;

    // 0x14223df56: mov qword ptr [r12 + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v5555;

    // 0x14223dfa9: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v5667;

    // 0x14223dfe5: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t557;
    *(uint8_t*)0x7fff001fef9e = t558;
    *(uint8_t*)0x7fff001fef9d = t559;
    *(uint8_t*)0x7fff001fef9c = t560;
    *(uint8_t*)0x7fff001fef9b = t561;
    *(uint8_t*)0x7fff001fef9a = t562;
    *(uint8_t*)0x7fff001fef99 = t563;
    *(uint64_t*)0x7fff001fef98 = v5748;

    // 0x14223e074: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5913;

    // 0x14223e093: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5958;

    // 0x14223e0be: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v6001;

    // 0x14223d637: push rbp
    *(uint8_t*)0x7fff001fee37 = t564;
    *(uint8_t*)0x7fff001fee36 = t565;
    *(uint8_t*)0x7fff001fee35 = t566;
    *(uint8_t*)0x7fff001fee34 = t567;
    *(uint8_t*)0x7fff001fee33 = t568;
    *(uint8_t*)0x7fff001fee32 = t569;
    *(uint8_t*)0x7fff001fee31 = t570;
    *(uint64_t*)0x7fff001fee30 = v6156;

    // 0x14223d646: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6183;

    // 0x14223d690: cmp r14, rax
    *(bytes<0>*)<sym> = 0xda873b4a25dd862d;

    // 0x14223d696: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6256;

    // 0x14223d6a7: cmp r14, rax
    *(bytes<0>*)<sym> = 0xda873b4a25dd862e;

    // 0x14223d6bc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x11b71275de9d48a4;

    // 0x14223d6c2: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x14223d6cf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x11b71275de9d48a3;

    // 0x14223d703: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t571;
    *(uint8_t*)0x7fff001fee0e = t572;
    *(uint8_t*)0x7fff001fee0d = t573;
    *(uint8_t*)0x7fff001fee0c = t574;
    *(uint8_t*)0x7fff001fee0b = t575;
    *(uint8_t*)0x7fff001fee0a = t576;
    *(uint8_t*)0x7fff001fee09 = t577;
    *(uint64_t*)0x7fff001fee08 = v6371;

    // 0x14223d717: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v6386;

    // 0x14223d723: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t578;
    *(uint8_t*)0x7fff001fedfe = t579;
    *(uint8_t*)0x7fff001fedfd = t580;
    *(uint8_t*)0x7fff001fedfc = t581;
    *(uint8_t*)0x7fff001fedfb = t582;
    *(uint8_t*)0x7fff001fedfa = t583;
    *(uint8_t*)0x7fff001fedf9 = t584;
    *(uint64_t*)0x7fff001fedf8 = v6399;

    // 0x14223d731: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x14032ba0f = 0x0;
    *(uint8_t*)0x14032ba0e = 0x0;
    *(uint8_t*)0x14032ba0d = 0x0;
    *(uint8_t*)0x14032ba0c = 0x0;
    *(uint8_t*)0x14032ba0b = 0x0;
    *(uint8_t*)0x14032ba0a = 0x0;
    *(uint8_t*)0x14032ba09 = 0x0;
    *(uint64_t*)0x14032ba08 = v6363;

    // 0x14223d769: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x14032ba17 = 0x0;
    *(uint8_t*)0x14032ba16 = 0x0;
    *(uint8_t*)0x14032ba15 = 0x0;
    *(uint8_t*)0x14032ba14 = 0x0;
    *(uint8_t*)0x14032ba13 = 0x0;
    *(uint8_t*)0x14032ba12 = 0x0;
    *(uint8_t*)0x14032ba11 = 0x0;
    *(uint64_t*)0x14032ba10 = v6363;

    // 0x14223d76d: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6363;

    // 0x14223d795: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6196;

    // 0x14223d7ac: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v6198;

    // 0x14223d7d7: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14223d7fb: cmp r9, 0x40
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x14223d81e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6715;

    // 0x14223d822: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v5559;

    // 0x14223d82d: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v6384;

    // 0x14223d837: cmp r12, r14
    *(bytes<0>*)<sym> = 0x48;

    // 0x14223d84b: mov qword ptr [r13 + r11], r10
    *(uint8_t*)0x14032b9ff = 0x0;
    *(uint8_t*)0x14032b9fe = 0x0;
    *(uint8_t*)0x14032b9fd = 0x0;
    *(uint8_t*)0x14032b9fc = 0x0;
    *(uint8_t*)0x14032b9fb = 0x0;
    *(uint8_t*)0x14032b9fa = 0x0;
    *(uint8_t*)0x14032b9f9 = 0x0;
    *(uint64_t*)0x14032b9f8 = v6363;

    // 0x14223d86b: cmp r12, r14
    *(bytes<0>*)<sym> = 0x50;

    // 0x14223d87f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6869;

    // 0x14223d9a0: mov dword ptr [rcx + rbx], esi
    *(uint8_t*)0x14032ba03 = 0x0;
    *(uint8_t*)0x14032ba02 = 0x0;
    *(uint8_t*)0x14032ba01 = 0x0;
    *(uint8_t*)0x14032ba00 = 0x0;
    *(uint32_t*)0x14032ba00 = 0x0;

    // 0x14223d9ab: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v7204;

    // 0x14223d9c6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7a3b35dab0cf61a9;

    // 0x14223d9cd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7254;

    // 0x14223da97: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v7477;

    // 0x14223daa7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7497;

    // 0x14223dacf: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v7406;

    // 0x14223db09: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe50ca9070fe0c602;

    // 0x14223db40: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7684;

    // 0x14223db4e: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7713;

    // 0x14223dc34: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7987;

    // 0x14223dc80: cmp r11, rcx
    *(bytes<0>*)<sym> = t585;

    // 0x14223dcb5: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v8141;

    // 0x14223dcc6: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t586;
    *(uint8_t*)0x7fff001fedb6 = t587;
    *(uint8_t*)0x7fff001fedb5 = t588;
    *(uint8_t*)0x7fff001fedb4 = t589;
    *(uint8_t*)0x7fff001fedb3 = t590;
    *(uint8_t*)0x7fff001fedb2 = t591;
    *(uint8_t*)0x7fff001fedb1 = t592;
    *(uint64_t*)0x7fff001fedb0 = v8177;

    // 0x14223dce7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8226;

    // 0x14223dd07: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xceda5cea7e6561c2;

    // 0x14223ddd5: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8491;

    // 0x14223de25: cmp rdi, rax
    *(bytes<0>*)<sym> = t593;

    // 0x14223de84: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8722;

    // 0x14223dec7: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v8754;

    // 0x14223df52: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8730;

    // 0x14223df56: mov qword ptr [r12 + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v8946;

    // 0x14223dfa9: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v9058;

    // 0x14223dfe5: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t594;
    *(uint8_t*)0x7fff001fef9e = t595;
    *(uint8_t*)0x7fff001fef9d = t596;
    *(uint8_t*)0x7fff001fef9c = t597;
    *(uint8_t*)0x7fff001fef9b = t598;
    *(uint8_t*)0x7fff001fef9a = t599;
    *(uint8_t*)0x7fff001fef99 = t600;
    *(uint64_t*)0x7fff001fef98 = v9139;

    // 0x14223e074: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9304;

    // 0x14223e093: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9349;

    // 0x14223e0be: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v9392;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v9551;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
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
    *(bytes<0>*)<sym> = t601;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v2625;
    *(uint8_t*)0x7fff001ff00e = v2626;
    *(uint8_t*)0x7fff001ff00d = v2627;
    *(uint8_t*)0x7fff001ff00c = v2628;
    *(uint8_t*)0x7fff001ff00b = v2629;
    *(uint8_t*)0x7fff001ff00a = v2630;
    *(uint8_t*)0x7fff001ff009 = v2631;
    *(uint128_t*)0x7fff001ff008 = v9637;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v9148;
    *(uint8_t*)0x7fff001feff6 = v9149;
    *(uint8_t*)0x7fff001feff5 = v9150;
    *(uint8_t*)0x7fff001feff4 = v9151;
    *(uint8_t*)0x7fff001feff3 = v9152;
    *(uint8_t*)0x7fff001feff2 = v9153;
    *(uint8_t*)0x7fff001feff1 = v9154;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v9698;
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
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t603;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v9789;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t604;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v9850;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t605;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v9067;
    *(uint8_t*)0x7fff001fef8e = v9068;
    *(uint8_t*)0x7fff001fef8d = v9069;
    *(uint8_t*)0x7fff001fef8c = v9070;
    *(uint8_t*)0x7fff001fef8b = v9071;
    *(uint8_t*)0x7fff001fef8a = v9072;
    *(uint8_t*)0x7fff001fef89 = v9073;
    *(uint128_t*)0x7fff001fef88 = v9881;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t606;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v9912;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t607;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2233;
    *(uint8_t*)0x7fff001fef26 = v2234;
    *(uint8_t*)0x7fff001fef25 = v2235;
    *(uint8_t*)0x7fff001fef24 = v2236;
    *(uint8_t*)0x7fff001fef23 = v2237;
    *(uint8_t*)0x7fff001fef22 = v2238;
    *(uint8_t*)0x7fff001fef21 = v2239;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v10093;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t608;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v10184;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t609;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v10245;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t610;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2075;
    *(uint8_t*)0x7fff001feea6 = v2076;
    *(uint8_t*)0x7fff001feea5 = v2077;
    *(uint8_t*)0x7fff001feea4 = v2078;
    *(uint8_t*)0x7fff001feea3 = v2079;
    *(uint8_t*)0x7fff001feea2 = v2080;
    *(uint8_t*)0x7fff001feea1 = v2081;
    *(uint8_t*)0x7fff001fee9f = v8953;
    *(uint8_t*)0x7fff001fee9e = v8954;
    *(uint8_t*)0x7fff001fee9d = v8955;
    *(uint8_t*)0x7fff001fee9c = v8956;
    *(uint8_t*)0x7fff001fee9b = v8957;
    *(uint8_t*)0x7fff001fee9a = v8958;
    *(uint8_t*)0x7fff001fee99 = v8959;
    *(uint128_t*)0x7fff001fee98 = v10336;

    // 0x14223b21c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v10391;

    // 0x14223b22d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff038 = v10412;

    // 0x141c51c58: push rbp
    *(uint8_t*)0x7fff001fee87 = t611;
    *(uint8_t*)0x7fff001fee86 = t612;
    *(uint8_t*)0x7fff001fee85 = t613;
    *(uint8_t*)0x7fff001fee84 = t614;
    *(uint8_t*)0x7fff001fee83 = t615;
    *(uint8_t*)0x7fff001fee82 = t616;
    *(uint8_t*)0x7fff001fee81 = t617;
    *(uint64_t*)0x7fff001fee80 = v9547;

    // 0x141c51c67: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee0f = 0x58;
    *(uint8_t*)0x7fff001fee0e = 0x6e;
    *(uint8_t*)0x7fff001fee0d = 0xe1;
    *(uint8_t*)0x7fff001fee0c = 0x5a;
    *(uint8_t*)0x7fff001fee0b = 0x76;
    *(uint8_t*)0x7fff001fee0a = 0x63;
    *(uint8_t*)0x7fff001fee09 = 0x9e;
    *(uint64_t*)0x7fff001fee08 = v10473;

    // 0x141c51c70: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee27 = t618;
    *(uint8_t*)0x7fff001fee26 = t619;
    *(uint8_t*)0x7fff001fee25 = t620;
    *(uint8_t*)0x7fff001fee24 = t621;
    *(uint8_t*)0x7fff001fee23 = t622;
    *(uint8_t*)0x7fff001fee22 = t623;
    *(uint8_t*)0x7fff001fee21 = t624;
    *(uint64_t*)0x7fff001fee20 = v10486;

    // 0x141c51c95: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5aa840b22891f9ba;

    // 0x141c51ca9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcf3e00918a3df2a4;

    // 0x141c51cc2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcf3e00918a3df2a3;

    // 0x141c51cc8: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee7f = 0x1;

    // 0x141c51cd1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee68 = v10527;

    // 0x141c51d0f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fee2f = t625;
    *(uint8_t*)0x7fff001fee2e = t626;
    *(uint8_t*)0x7fff001fee2d = t627;
    *(uint8_t*)0x7fff001fee2c = t628;
    *(uint8_t*)0x7fff001fee2b = t629;
    *(uint8_t*)0x7fff001fee2a = t630;
    *(uint8_t*)0x7fff001fee29 = t631;
    *(uint64_t*)0x7fff001fee28 = v10644;

    // 0x141c51d23: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fee4f = t632;
    *(uint8_t*)0x7fff001fee4e = t633;
    *(uint8_t*)0x7fff001fee4d = t634;
    *(uint8_t*)0x7fff001fee4c = t635;
    *(uint8_t*)0x7fff001fee4b = t636;
    *(uint8_t*)0x7fff001fee4a = t637;
    *(uint8_t*)0x7fff001fee49 = t638;
    *(uint64_t*)0x7fff001fee48 = v10659;

    // 0x141c51d2f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10672;

    // 0x141c51d3e: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee5f = t639;
    *(uint8_t*)0x7fff001fee5e = t640;
    *(uint8_t*)0x7fff001fee5d = t641;
    *(uint8_t*)0x7fff001fee5c = t642;
    *(uint8_t*)0x7fff001fee5b = t643;
    *(uint8_t*)0x7fff001fee5a = t644;
    *(uint8_t*)0x7fff001fee59 = t645;
    *(uint64_t*)0x7fff001fee58 = v10685;

    // 0x141c51d4a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed8f = t646;
    *(uint8_t*)0x7fff001fed8e = t647;
    *(uint8_t*)0x7fff001fed8d = t648;
    *(uint8_t*)0x7fff001fed8c = t649;
    *(uint8_t*)0x7fff001fed8b = t650;
    *(uint8_t*)0x7fff001fed8a = t651;
    *(uint8_t*)0x7fff001fed89 = t652;
    *(uint64_t*)0x7fff001fed88 = v10698;

    // 0x141c51d59: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fee40 = v10711;

    // 0x141c51d67: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fee07 = t625;
    *(uint8_t*)0x7fff001fee06 = t626;
    *(uint8_t*)0x7fff001fee05 = t627;
    *(uint8_t*)0x7fff001fee04 = t628;
    *(uint8_t*)0x7fff001fee03 = t629;
    *(uint8_t*)0x7fff001fee02 = t630;
    *(uint8_t*)0x7fff001fee01 = t631;
    *(uint64_t*)0x7fff001fee00 = v10644;

    // 0x141c51d9f: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fee07 = t639;
    *(uint8_t*)0x7fff001fee06 = t640;
    *(uint8_t*)0x7fff001fee05 = t641;
    *(uint8_t*)0x7fff001fee04 = t642;
    *(uint8_t*)0x7fff001fee03 = t643;
    *(uint8_t*)0x7fff001fee02 = t644;
    *(uint8_t*)0x7fff001fee01 = t645;
    *(uint64_t*)0x7fff001fee00 = v10685;

    // 0x141c51dee: mov qword ptr [rsi + rdi], rdx
    *(uint64_t*)0x7fff001fee00 = v10855;

    // 0x141c51df2: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed9f = 0x82;
    *(uint8_t*)0x7fff001fed9e = 0x7a;
    *(uint8_t*)0x7fff001fed9d = 0x5e;
    *(uint8_t*)0x7fff001fed9c = 0x4f;
    *(uint8_t*)0x7fff001fed9b = 0x5;
    *(uint8_t*)0x7fff001fed9a = 0x60;
    *(uint8_t*)0x7fff001fed99 = 0x5a;
    *(uint64_t*)0x7fff001fed98 = v10836;

    // 0x141c51e06: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v10657;

    // 0x141c51e31: mov qword ptr [rax + rsi], rdi
    *(uint64_t*)0x7fff001fee00 = v10836;

    // 0x141c51e6c: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee70 = v10546;

    // 0x141c51ef9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x6f;
    *(uint8_t*)0x7fff001fedd6 = 0x5;
    *(uint8_t*)0x7fff001fedd5 = 0xbe;
    *(uint8_t*)0x7fff001fedd4 = 0x14;
    *(uint8_t*)0x7fff001fedd3 = 0x4a;
    *(uint8_t*)0x7fff001fedd2 = 0x2b;
    *(uint8_t*)0x7fff001fedd1 = 0x92;
    *(uint64_t*)0x7fff001fedd0 = v11176;

    // 0x141c51f3c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fedcf = 0x17;
    *(uint8_t*)0x7fff001fedce = 0x3c;
    *(uint8_t*)0x7fff001fedcd = 0x28;
    *(uint8_t*)0x7fff001fedcc = 0xe9;
    *(uint8_t*)0x7fff001fedcb = 0xb6;
    *(uint8_t*)0x7fff001fedca = 0x8f;
    *(uint8_t*)0x7fff001fedc9 = 0x12;
    *(uint64_t*)0x7fff001fedc8 = v11256;

    // 0x141c51f98: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fede7 = 0xb2;
    *(uint8_t*)0x7fff001fede6 = 0xa9;
    *(uint8_t*)0x7fff001fede5 = 0x6e;
    *(uint8_t*)0x7fff001fede4 = 0x5f;
    *(uint8_t*)0x7fff001fede3 = 0x22;
    *(uint8_t*)0x7fff001fede2 = 0x40;
    *(uint8_t*)0x7fff001fede1 = 0xd6;
    *(uint64_t*)0x7fff001fede0 = v11375;

    // 0x141c51fad: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v10548;

    // 0x141c51fc9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11447;

    // 0x141c51ff2: cmp eax, 8
    *(bytes<0>*)<sym> = 0x1e7000;

    // 0x141c5200c: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0xacbe0;

    // 0x141c5209b: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee60 = v11641;

    // 0x141c52123: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x38778c40201e8f60;

    // 0x141c52133: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee50 = v11888;

    // 0x141c52155: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fee37 = 0x30;
    *(uint8_t*)0x7fff001fee36 = 0xfc;
    *(uint8_t*)0x7fff001fee35 = 0xcd;
    *(uint8_t*)0x7fff001fee34 = 0xb2;
    *(uint8_t*)0x7fff001fee33 = 0xe2;
    *(uint8_t*)0x7fff001fee32 = 0xb5;
    *(uint8_t*)0x7fff001fee31 = 0xb9;
    *(uint64_t*)0x7fff001fee30 = v10499;

    // 0x141c521c1: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001feda7 = 0x79;
    *(uint8_t*)0x7fff001feda6 = 0x85;
    *(uint8_t*)0x7fff001feda5 = 0x1a;
    *(uint8_t*)0x7fff001feda4 = 0x31;
    *(uint8_t*)0x7fff001feda3 = 0x42;
    *(uint8_t*)0x7fff001feda2 = 0xde;
    *(uint8_t*)0x7fff001feda1 = 0x27;
    *(uint64_t*)0x7fff001feda0 = v12045;

    // 0x141c52255: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v10368;

    // 0x141c52292: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12296;

    // 0x141c522dd: cmp r12, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x141c522e3: and eax, edi
    *(bytes<0>*)<sym> = t654;

    // 0x141c52354: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedff = t655;
    *(uint8_t*)0x7fff001fedfe = t656;
    *(uint8_t*)0x7fff001fedfd = t657;
    *(uint8_t*)0x7fff001fedfc = t658;
    *(uint8_t*)0x7fff001fedfb = t659;
    *(uint8_t*)0x7fff001fedfa = t660;
    *(uint8_t*)0x7fff001fedf9 = t661;
    *(uint64_t*)0x7fff001fedf8 = v12527;

    // 0x141c5239a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedf7 = t662;
    *(uint8_t*)0x7fff001fedf6 = t663;
    *(uint8_t*)0x7fff001fedf5 = t664;
    *(uint8_t*)0x7fff001fedf4 = t665;
    *(uint8_t*)0x7fff001fedf3 = t666;
    *(uint8_t*)0x7fff001fedf2 = t667;
    *(uint8_t*)0x7fff001fedf1 = t668;
    *(uint64_t*)0x7fff001fedf0 = v12607;

    // 0x141c523e8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v12698;

    // 0x141c5240e: or ecx, r15d
    *(bytes<0>*)<sym> = t669;

    // 0x141c5243d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v12800;

    // 0x141c5244b: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fedc7 = 0x3b;
    *(uint8_t*)0x7fff001fedc6 = 0x80;
    *(uint8_t*)0x7fff001fedc5 = 0xd1;
    *(uint8_t*)0x7fff001fedc4 = 0x2a;
    *(uint8_t*)0x7fff001fedc3 = 0xbf;
    *(uint8_t*)0x7fff001fedc2 = 0x13;
    *(uint8_t*)0x7fff001fedc1 = 0xa6;
    *(uint64_t*)0x7fff001fedc0 = v12829;

    // 0x141c52573: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13167;

    // 0x141c52582: or eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t670;

    // 0x141c525bd: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001feddf = 0x8b;
    *(uint8_t*)0x7fff001fedde = 0xe9;
    *(uint8_t*)0x7fff001feddd = 0xe0;
    *(uint8_t*)0x7fff001feddc = 0x75;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x1a;
    *(uint8_t*)0x7fff001fedd9 = 0xd8;
    *(uint64_t*)0x7fff001fedd8 = v13267;

    // 0x141c525e7: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v13212;

    // 0x141c525ff: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fedef = t671;
    *(uint8_t*)0x7fff001fedee = t672;
    *(uint8_t*)0x7fff001feded = t673;
    *(uint8_t*)0x7fff001fedec = t674;
    *(uint8_t*)0x7fff001fedeb = t675;
    *(uint8_t*)0x7fff001fedea = t676;
    *(uint8_t*)0x7fff001fede9 = t677;
    *(uint64_t*)0x7fff001fede8 = v13370;

    // 0x141c5261a: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v13408;

    // 0x141c52645: movzx ecx, dl
    *(bytes<0>*)<sym> = t678;
    *(bytes<0>*)<sym> = t679;

    // 0x141c52686: mov eax, esi
    *(bytes<0>*)<sym> = t680;

    // 0x141c5268c: and eax, r15d
    *(bytes<0>*)<sym> = t681;

    // 0x141c5268f: add eax, eax
    *(bytes<0>*)<sym> = t682;

    // 0x141c52691: lea r11d, [rsi + r15]
    *(bytes<0>*)<sym> = t683;

    // 0x141c52698: sub r11d, eax
    *(bytes<0>*)<sym> = t684;

    // 0x141c526a9: and edx, eax
    *(bytes<0>*)<sym> = t685;

    // 0x141c526ae: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fee47 = t686;
    *(uint8_t*)0x7fff001fee46 = t687;
    *(uint8_t*)0x7fff001fee45 = t688;
    *(uint8_t*)0x7fff001fee44 = t689;
    *(uint8_t*)0x7fff001fee43 = t690;
    *(uint8_t*)0x7fff001fee42 = t691;
    *(uint8_t*)0x7fff001fee41 = t692;
    *(uint64_t*)0x7fff001fee40 = v13598;

    // 0x141c526b2: mov r8d, r15d
    *(bytes<0>*)<sym> = t693;

    // 0x141c526ba: and r8d, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x141c526bd: and edi, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x141c526bf: and r11d, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x141c526d0: lea r14d, [rcx + rax]
    *(bytes<0>*)<sym> = t697;

    // 0x141c526d4: and eax, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x141c526de: cmp r8d, edi
    *(bytes<0>*)<sym> = t699;

    // 0x141c526e7: cmp r11d, edi
    *(bytes<0>*)<sym> = t700;

    // 0x141c526ee: add r14d, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x141c526f4: and r8d, r10d
    *(bytes<0>*)<sym> = t702;

    // 0x141c526f7: sub r14d, edx
    *(bytes<0>*)<sym> = t703;

    // 0x141c526fa: sub r14d, r9d
    *(bytes<0>*)<sym> = t704;

    // 0x141c526fd: and r10d, r14d
    *(bytes<0>*)<sym> = t705;

    // 0x141c52715: and edi, esi
    *(bytes<0>*)<sym> = t706;

    // 0x141c52725: cmp eax, r8d
    *(bytes<0>*)<sym> = t707;

    // 0x141c5272c: add ecx, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x141c52730: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t709;

    // 0x141c52739: and eax, ebx
    *(bytes<0>*)<sym> = t710;

    // 0x141c5273b: or eax, r14d
    *(bytes<0>*)<sym> = t711;

    // 0x141c52740: cmp r10d, r8d
    *(bytes<0>*)<sym> = t712;

    // 0x141c52746: add edx, r9d
    *(bytes<0>*)<sym> = t713;

    // 0x141c52749: neg edx
    *(bytes<0>*)<sym> = t714;

    // 0x141c5274d: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t715;

    // 0x141c52756: and ebx, r9d
    *(bytes<0>*)<sym> = t716;

    // 0x141c52759: or ebx, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x141c5275b: add ebx, edi
    *(bytes<0>*)<sym> = t718;

    // 0x141c5275d: add r13d, esi
    *(bytes<0>*)<sym> = t719;

    // 0x141c52760: add r13d, eax
    *(bytes<0>*)<sym> = t720;

    // 0x141c52763: sub r13d, ebx
    *(bytes<0>*)<sym> = t721;

    // 0x141c52799: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14040;

    // 0x141c52844: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141c5286d: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xff800100;

    // 0x141c52875: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x141c528cf: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xf0;
    *(uint64_t*)0x7fff001fee60 = v14436;

    // 0x141c52921: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xe01000;

    // 0x141c52942: cmp r12d, edi
    *(bytes<0>*)<sym> = 0xff8000ff;

    // 0x141c5294b: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff01;

    // 0x141c52a27: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee5f = t722;
    *(uint8_t*)0x7fff001fee5e = t723;
    *(uint8_t*)0x7fff001fee5d = t724;
    *(uint8_t*)0x7fff001fee5c = t725;
    *(uint8_t*)0x7fff001fee5b = t726;
    *(uint8_t*)0x7fff001fee5a = t727;
    *(uint8_t*)0x7fff001fee59 = t728;
    *(uint64_t*)0x7fff001fee58 = v14855;

    // 0x141c52a2f: mov eax, edx
    *(bytes<0>*)<sym> = t729;

    // 0x141c52a31: and eax, r15d
    *(bytes<0>*)<sym> = t730;

    // 0x141c52a39: mov esi, edx
    *(bytes<0>*)<sym> = t729;

    // 0x141c52a3b: and esi, edi
    *(bytes<0>*)<sym> = t731;

    // 0x141c52a3d: add esi, esi
    *(bytes<0>*)<sym> = t732;

    // 0x141c52a3f: add edi, edx
    *(bytes<0>*)<sym> = t733;

    // 0x141c52a41: and edi, r15d
    *(bytes<0>*)<sym> = t734;

    // 0x141c52a44: neg esi
    *(bytes<0>*)<sym> = t735;

    // 0x141c52a46: add esi, edx
    *(bytes<0>*)<sym> = t736;

    // 0x141c52a48: add esi, 0x556c03
    *(bytes<0>*)<sym> = t737;

    // 0x141c52a4e: and esi, r15d
    *(bytes<0>*)<sym> = t738;

    // 0x141c52a58: mov r13d, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x141c52a5b: and r13d, r15d
    *(bytes<0>*)<sym> = t740;

    // 0x141c52a65: and ebx, 0xffcd421c
    *(bytes<0>*)<sym> = t741;

    // 0x141c52a6e: cmp esi, edi
    *(bytes<0>*)<sym> = t742;

    // 0x141c52a74: cmp edi, eax
    *(bytes<0>*)<sym> = t743;

    // 0x141c52a82: adc r8d, 0xffe6a10e
    *(bytes<0>*)<sym> = t744;

    // 0x141c52a8c: sub eax, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x141c52a8e: sub eax, r14d
    *(bytes<0>*)<sym> = t746;

    // 0x141c52a9b: and r12d, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x141c52a9e: and r8d, r15d
    *(bytes<0>*)<sym> = t748;

    // 0x141c52aac: and edx, 0x3311
    *(bytes<0>*)<sym> = t749;

    // 0x141c52ab2: or ebx, r14d
    *(bytes<0>*)<sym> = t750;

    // 0x141c52ab5: neg ebx
    *(bytes<0>*)<sym> = t751;

    // 0x141c52ab9: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t752;

    // 0x141c52ac2: and ecx, r14d
    *(bytes<0>*)<sym> = t753;

    // 0x141c52ac7: cmp r12d, r8d
    *(bytes<0>*)<sym> = t754;

    // 0x141c52adb: mov qword ptr [r15 + rdi], r14
    *(uint8_t*)0x7fff001fee07 = 0x79;
    *(uint8_t*)0x7fff001fee06 = 0x85;
    *(uint8_t*)0x7fff001fee05 = 0x1a;
    *(uint8_t*)0x7fff001fee04 = 0x31;
    *(uint8_t*)0x7fff001fee03 = 0x42;
    *(uint8_t*)0x7fff001fee02 = 0xde;
    *(uint8_t*)0x7fff001fee01 = 0x27;
    *(uint64_t*)0x7fff001fee00 = v15172;

    // 0x141c52adf: or ebx, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x141c52ae1: add ebx, edx
    *(bytes<0>*)<sym> = t756;

    // 0x141c52ae3: cmp r8d, r13d
    *(bytes<0>*)<sym> = t757;

    // 0x141c52af4: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee9f = t758;
    *(uint8_t*)0x7fff001fee9e = t759;
    *(uint8_t*)0x7fff001fee9d = t760;
    *(uint8_t*)0x7fff001fee9c = t761;
    *(uint8_t*)0x7fff001fee9b = t762;
    *(uint8_t*)0x7fff001fee9a = t763;
    *(uint8_t*)0x7fff001fee99 = t764;
    *(uint64_t*)0x7fff001fee98 = v15214;

    // 0x141c52afc: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001feea7 = t765;
    *(uint8_t*)0x7fff001feea6 = t766;
    *(uint8_t*)0x7fff001feea5 = t767;
    *(uint8_t*)0x7fff001feea4 = t768;
    *(uint8_t*)0x7fff001feea3 = t769;
    *(uint8_t*)0x7fff001feea2 = t770;
    *(uint8_t*)0x7fff001feea1 = t771;
    *(uint64_t*)0x7fff001feea0 = v15227;

    // 0x141c52b05: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v15240;

    // 0x141c52b11: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v15253;

    // 0x141c52b19: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v14741;

    // 0x141c52b25: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001feff7 = t772;
    *(uint8_t*)0x7fff001feff6 = t773;
    *(uint8_t*)0x7fff001feff5 = t774;
    *(uint8_t*)0x7fff001feff4 = t775;
    *(uint8_t*)0x7fff001feff3 = t776;
    *(uint8_t*)0x7fff001feff2 = t777;
    *(uint8_t*)0x7fff001feff1 = t778;
    *(uint64_t*)0x7fff001feff0 = v15277;

    // 0x141c52b31: sub eax, ebx
    *(bytes<0>*)<sym> = t779;

    // 0x141c52b40: add eax, 0x1988
    *(bytes<0>*)<sym> = t780;

    // 0x141c52b96: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001ff00f = t781;
    *(uint8_t*)0x7fff001ff00e = t782;
    *(uint8_t*)0x7fff001ff00d = t783;
    *(uint8_t*)0x7fff001ff00c = t784;
    *(uint8_t*)0x7fff001ff00b = t785;
    *(uint8_t*)0x7fff001ff00a = t786;
    *(uint8_t*)0x7fff001ff009 = t787;
    *(uint64_t*)0x7fff001ff008 = v15436;

    // 0x141c52bc7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff037 = 0x22;
    *(uint8_t*)0x7fff001ff036 = 0xb8;
    *(uint8_t*)0x7fff001ff035 = 0xf;
    *(uint8_t*)0x7fff001ff034 = 0xc3;
    *(uint8_t*)0x7fff001ff033 = 0xef;
    *(uint8_t*)0x7fff001ff032 = 0xc6;
    *(uint8_t*)0x7fff001ff031 = 0xdd;
    *(uint64_t*)0x7fff001ff030 = v15481;

    // 0x141c52be3: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff03f = 0x79;
    *(uint8_t*)0x7fff001ff03e = 0x1e;
    *(uint8_t*)0x7fff001ff03d = 0xdc;
    *(uint8_t*)0x7fff001ff03c = 0x7d;
    *(uint8_t*)0x7fff001ff03b = 0x44;
    *(uint8_t*)0x7fff001ff03a = 0x38;
    *(uint8_t*)0x7fff001ff039 = 0xcb;
    *(uint64_t*)0x7fff001ff038 = v15510;

    // 0x1403bf2f8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x3b;
    *(uint8_t*)0x7fff001fee91 = 0xf2;
    *(uint64_t*)0x7fff001fee90 = 0x1403bf2fd;
```
