# Devirtualized pseudocode — chain driver_1403fe327

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fe327` |
| seed | `0xdd11ec069d2e068e` |
| insns_emulated | `4000` |
| expected_insns | `1947` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25556` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1859 |
| raw mem_writes | 5656 |
| stmts after lifting | 3687 |
| constant-only writes before fold | 1645 |
| constant-only writes after fold  | 1645 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1206 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.94 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25558
```

## CSE common sub-expressions

```
    t1 = (v5357 ^ v5353)
    t2 = (v5359 * v5353)
    t3 = (v5370 >> 0x3c)
    t4 = (v5379 >> 0x20)
    t5 = (v5381 >> (zext<64>(extract<7:0>(v5372)) & 0x3f))
    t6 = (v5388 ^ v5366)
    t7 = (v5404 ^ v5402)
    t8 = (v5406 * v5402)
    t9 = (v5417 >> 0x3c)
   t10 = (v5426 >> 0x20)
   t11 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t12 = (v5395 * v5353)
   t13 = (v5435 ^ v5413)
   t14 = (v5446 * v5402)
   t15 = (v5442 ^ v5453)
   t16 = (v5466 ^ v5464)
   t17 = (v5468 * v5464)
   t18 = (v5479 >> 0x3c)
   t19 = (v5488 >> 0x20)
   t20 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
   t21 = (v5504 ^ v5457)
   t22 = (v5497 ^ v5475)
   t23 = (v5513 * v5464)
   t24 = (v5520 ^ v5453)
   t25 = (v5531 ^ v5524)
   t26 = (v5533 | v5506)
   t27 = (v5549 ^ v5547)
   t28 = (v5551 * v5547)
   t29 = (v5562 >> 0x3c)
   t30 = (v5571 >> 0x20)
   t31 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
   t32 = (v5580 ^ v5558)
   t33 = (v5587 * v5547)
   t34 = (v5594 ^ v5453)
   t35 = (v5605 ^ v5598)
   t36 = (v5607 | v5540)
   t37 = concat(0x0, ((v5633 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5639)
   t39 = (v5651 ^ v5649)
   t40 = (v5653 * v5649)
   t41 = (v5664 >> 0x3c)
   t42 = (v5673 >> 0x20)
   t43 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
   t44 = (v5682 ^ v5660)
   t45 = (v5689 * v5649)
   t46 = (v5696 ^ v5453)
   t47 = (v5707 - v4856)
   t48 = (v5717 - v5115)
   t49 = (v5725 - v5616)
   t50 = (v5741 + v5733)
   t51 = (v5743 * v5647)
   t52 = (v5762 + v5620)
   t53 = -(v5825)
   t54 = (v5839 - v5835)
   t55 = (v5825 + v5859)
   t56 = (v5875 | v5647)
   t57 = (v5877 | v5077)
   t58 = -(v5859)
   t59 = (v5902 * v5895)
   t60 = (v5910 + v5867)
   t61 = (v5946 - v5355)
   t62 = concat(extract<63:8>(v5914), 0x1)
   t63 = concat(extract<63:8>(v5914), 0x0)
   t64 = (v5948 * v6027)
   t65 = (v6034 + v5355)
   t66 = (v6246 * v5895)
   t67 = (v6264 + v6272)
   t68 = (v6302 | v5895)
   t69 = (v6316 * v6309)
   t70 = (v6322 + v6318)
   t71 = (v6324 * v3017)
   t72 = (v6372 & v6374)
   t73 = (v6362 & v6374)
   t74 = (v6351 >> 0x22)
   t75 = zext<?>(v6406)
   t76 = zext<?>(v6422)
   t77 = zext<?>(v6446)
   t78 = (v6447 << 0x22)
   t79 = (v6471 * v6462)
   t80 = (v6469 - v6477)
   t81 = (v6473 - v6477)
   t82 = (v6493 - v6489)
   t83 = (v6477 + v6515)
   t84 = -(v6515)
   t85 = (v6531 * v5895)
   t86 = (v6539 + v6523)
   t87 = (v6813 * v6806)
   t88 = (v6819 + v6815)
   t89 = (v6821 * v3056)
   t90 = (v6846 * v6027)
   t91 = (v5700 - v6907)
   t92 = (v6939 - v6935)
   t93 = (v6955 + v6947)
   t94 = (v6957 * v6759)
   t95 = (v6987 + v6965)
   t96 = (v7060 * v6804)
   t97 = (v7088 + v7068)
   t98 = (v7104 + v7096)
   t99 = (v7106 + v5766)
  t100 = (v7165 ^ v7163)
  t101 = concat(0x0, (((~(v7185) & ~(v7189)) == 1) ? 0x1 : 0x0))
  t102 = (v7207 - v7167)
  t103 = (v7217 + v7209)
  t104 = (v7219 * v7193)
  t105 = (v7167 + v7161)
  t106 = (v7233 + v7227)
  t107 = (v7262 ^ v7163)
  t108 = (v7264 + v7159)
  t109 = (v7195 - v7271)
  t110 = (v7287 + v7279)
  t111 = concat(0x0, (((~(v7308) & ~(v7312)) == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, (((~(v7327) & ~(v7331)) == 1) ? 0x1 : 0x0))
  t113 = concat(0x7fff001fee, ((v7341 == 1) ? 0x1 : 0x0))
  t114 = concat(0x7fff001fee, (((v7341 == 1) ? 0x1 : 0x0) | (((~(v7308) & ~(v7312)) == 1) ? 0x1 : 0x0)))
  t115 = zext<?>(v7359)
  t116 = (v7360 * v7289)
  t117 = (v7377 + v7271)
  t118 = (v7398 ^ v7163)
  t119 = (v7407 + v7400)
  t120 = (v7428 ^ v7163)
  t121 = (v7437 - v7430)
  t122 = (v7447 + v7439)
  t123 = (v7457 * v7231)
  t124 = (v7463 ^ v7163)
  t125 = (v7465 - v7430)
  t126 = (v7472 - v7459)
  t127 = (v7488 + v7480)
  t128 = (v7449 - v7459)
  t129 = (v7430 + v7241)
  t130 = (v7517 + v7459)
  t131 = (v7490 * v7335)
  t132 = (v7498 - v7533)
  t133 = (v7525 + v7533)
  t134 = (v7537 * v7356)
  t135 = (v7545 + v7555)
  t136 = (v7578 ^ v7163)
  t137 = (v7199 - v7580)
  t138 = (v7595 + v7587)
  t139 = (v7605 * v7231)
  t140 = (v7611 ^ v7163)
  t141 = (v7613 - v7580)
  t142 = (v7620 - v7607)
  t143 = (v7636 + v7628)
  t144 = (v7597 - v7607)
  t145 = (v7654 + v7241)
  t146 = (v7656 + v7607)
  t147 = (v7638 * v7335)
  t148 = (v7646 - v7683)
  t149 = (v7664 + v7683)
  t150 = (v7687 * v7553)
  t151 = (v7695 + v7703)
  t152 = (v7737 ^ v7163)
  t153 = (v7746 ^ v7163)
  t154 = (v7748 - v7739)
  t155 = (v7763 + v7755)
  t156 = (v7765 * v7231)
  t157 = (v7773 + v7739)
  t158 = (v7798 ^ v7163)
  t159 = (v7800 - v7790)
  t160 = (v7815 + v7807)
  t161 = (v7817 * v7335)
  t162 = (v7829 ^ v7163)
  t163 = (v7831 - v7790)
  t164 = (v7838 - v7825)
  t165 = (v7854 + v7846)
  t166 = (v7790 + v7159)
  t167 = (v7864 + v7825)
  t168 = (v7856 * v7553)
  t169 = (v7872 + v7880)
  t170 = (v7905 >> 0x25)
  t171 = (v7943 ^ v7163)
  t172 = (v7969 & v7967)
  t173 = (v7980 & v7978)
  t174 = (v8085 >> 0x26)
  t175 = (v8052 & v7967)
  t176 = (v8115 >> 0x27)
  t177 = zext<?>(v8132)
  t178 = (v8054 & v7967)
  t179 = (v8156 << 0x27)
  t180 = (v8164 | v8141)
  t181 = (v8189 ^ v7952)
  t182 = (v8191 - v7945)
  t183 = (v8206 + v7945)
  t184 = (v8227 - v8208)
  t185 = (v8229 + v8171)
  t186 = (v8248 * v7777)
  t187 = (v8198 - v8256)
  t188 = (v8279 + v8271)
  t189 = (v8306 & v8291)
  t190 = (v8293 >> 0x16)
  t191 = (v8337 & v8291)
  t192 = zext<?>(v8468)
  t193 = (v8289 * v7335)
  t194 = zext<?>(v8524)
  t195 = zext<?>(v8527)
  t196 = zext<?>(v8535)
  t197 = zext<?>(v8543)
  t198 = (v8551 >> 0x1e)
  t199 = zext<?>(v8560)
  t200 = zext<?>(v8563)
  t201 = zext<?>(v8595)
  t202 = (v8625 >> 0x2c)
  t203 = (v8933 >> 0x1d)
  t204 = (v8967 << 0x1e)
  t205 = (v8544 | v8977)
  t206 = (v8991 >> 0x3b)
  t207 = zext<?>(v9020)
  t208 = zext<?>(v9036)
  t209 = (v8931 >> 0x3c)
  t210 = concat(0x0, extract<7:0>(v9044))
  t211 = (v9170 & v8984)
  t212 = zext<?>(v9180)
  t213 = (v9181 << 0x3c)
  t214 = (v9172 | v9183)
  t215 = (v9208 - v9210)
  t216 = (v9210 + v8208)
  t217 = (v9212 - v9228)
  t218 = (v9220 + v9228)
  t219 = (v9248 + v9246)
  t220 = (v9230 + v9190)
  t221 = (v9258 * v7553)
  t222 = (v9250 + v9266)
  t223 = (v9654 ^ v9650)
  t224 = (v9656 * v9650)
  t225 = (v9667 >> 0x3c)
  t226 = (v9676 >> 0x20)
  t227 = (v9678 >> (zext<64>(extract<7:0>(v9669)) & 0x3f))
  t228 = (v9685 ^ v9663)
  t229 = (v9701 ^ v9699)
  t230 = (v9703 * v9699)
  t231 = (v9714 >> 0x3c)
  t232 = (v9723 >> 0x20)
  t233 = (v9725 >> (zext<64>(extract<7:0>(v9716)) & 0x3f))
  t234 = (v9692 * v9650)
  t235 = (v9732 ^ v9710)
  t236 = (v9743 * v9699)
  t237 = (v9739 ^ v9750)
  t238 = (v9763 ^ v9761)
  t239 = (v9767 * v9761)
  t240 = (v9778 >> 0x3c)
  t241 = (v9787 >> 0x20)
  t242 = (v9789 >> (zext<64>(extract<7:0>(v9780)) & 0x3f))
  t243 = (v9803 ^ v9754)
  t244 = (v9796 ^ v9774)
  t245 = (v9812 * v9761)
  t246 = (v9819 ^ v9750)
  t247 = (v9830 ^ v9823)
  t248 = zext<?>(v9845)
  t249 = zext<?>(v9850)
  t250 = (v9871 * v9851)
  t251 = (v9832 | v9805)
  t252 = concat(0x0, ((v9888 == 1) ? 0x1 : 0x0))
  t253 = (v9894 ^ v9892)
  t254 = (v9898 * v9892)
  t255 = (v9909 >> 0x3c)
  t256 = (v9918 >> 0x20)
  t257 = (v9920 >> (zext<64>(extract<7:0>(v9911)) & 0x3f))
  t258 = (v9927 ^ v9905)
  t259 = (v9934 * v9892)
  t260 = concat(0x0, ((((~(v7185) & ~(v7189)) == 1) ? 0x1 : 0x0) & ((v9888 == 1) ? 0x1 : 0x0)))
  t261 = (v9941 ^ v9750)
  t262 = concat(0x0, ((v9976 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v9983)
  t264 = (v9988 ^ v9986)
  t265 = (v9990 * v9986)
  t266 = (v10001 >> 0x3c)
  t267 = (v10010 >> 0x20)
  t268 = (v10012 >> (zext<64>(extract<7:0>(v10003)) & 0x3f))
  t269 = zext<?>(v10026)
  t270 = (v10019 ^ v9997)
  t271 = (v10045 * v9986)
  t272 = (v10052 ^ v9750)
  t273 = (v10082 - v10074)
  t274 = (v10092 + v10084)
  t275 = (v10094 * v10027)
  t276 = (v10102 + v10074)
  t277 = zext<?>(v10299)
  t278 = concat(extract<63:8>(v10300), (extract<7:0>(v9843) & (((~(v7327) & ~(v7331)) == 1) ? 0x1 : 0x0)))
  t279 = (v10311 - v10106)
  t280 = zext<?>(v10322)
  t281 = (v10313 * v10323)
  t282 = concat(extract<63:8>(v10300), 0x0)
  t283 = (v10504 - v10106)
  t284 = (v10511 - v10336)
  t285 = (v10527 + v10519)
  t286 = zext<?>(v10730)
  t287 = concat(extract<63:8>(v10731), ((((~(v7308) & ~(v7312)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9843)))
  t288 = (v10740 + v10106)
  t289 = (v10750 - v10742)
  t290 = zext<?>(v10761)
  t291 = (v10752 * v10762)
  t292 = concat(extract<63:8>(v10762), 0x0)
  t293 = (v10944 - v10106)
  t294 = (v10951 - v10336)
  t295 = (v10967 - v10775)
  t296 = (v10983 + v10975)
  t297 = (v10742 + v8706)
  t298 = (v10993 + v10775)
  t299 = (v11009 + v11001)
  t300 = zext<?>(v11021)
  t301 = concat(extract<63:8>(v11022), (extract<7:0>(v9843) ^ 0xd7))
  t302 = concat(extract<63:8>(v11022), ((extract<7:0>(v9843) ^ 0xd7) + 0xe6))
  t303 = (v11108 ^ v9843)
  t304 = (v11130 ^ v9843)
  t305 = zext<?>(v11152)
  t306 = (v11157 | v11159)
  t307 = (v11168 + v11176)
  t308 = (v11178 * v11161)
  t309 = concat(extract<63:8>(v11153), (extract<7:0>(v9843) ^ 0x71))
  t310 = concat(extract<63:8>(v11153), ((extract<7:0>(v9843) ^ 0x71) + 0x94))
  t311 = -(v11186)
  t312 = (v11243 - v11186)
  t313 = (v11233 * v11269)
  t314 = (v11251 - v11276)
  t315 = (v11259 + v11276)
  t316 = (v11293 + v11316)
  t317 = (v11318 * v11309)
  t318 = (v11301 + v11326)
  t319 = (v11349 - v11351)
  t320 = (v11365 - v11351)
  t321 = (v11383 * v11161)
  t322 = (v11375 - v11385)
  t323 = (v11405 + v11389)
  t324 = -(v11389)
  t325 = (v11415 * v11280)
  t326 = (v11407 + v11423)
  t327 = (v11397 - v11423)
  t328 = (v11435 * v11309)
  t329 = (v11443 + v11427)
  t330 = (v11480 & v11478)
  t331 = (v11468 & v11478)
  t332 = (v11496 >> 0x2a)
  t333 = zext<?>(v11516)
  t334 = zext<?>(v11532)
  t335 = zext<?>(v11556)
  t336 = (v11557 << 0x2a)
  t337 = zext<?>(v11611)
  t338 = zext<?>(v11619)
  t339 = (v11640 - v11589)
  t340 = (v11661 | v11155)
  t341 = (v11679 * v11642)
  t342 = zext<?>(v11712)
  t343 = (v11727 >> 0x1a)
  t344 = zext<?>(v11758)
  t345 = zext<?>(v11761)
  t346 = concat(0x0, (((~(v11778) & ~(v11782)) == 1) ? 0x1 : 0x0))
  t347 = concat(0x0, (((~(v11795) & ~(v11799)) == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v11803)
  t349 = zext<?>(v11814)
  t350 = zext<?>(v11822)
  t351 = zext<?>(v11831)
  t352 = zext<?>(v11840)
  t353 = (v11832 << 0x1a)
  t354 = (v11869 >> 0x34)
  t355 = zext<?>(v11880)
  t356 = concat(0x0, (((~(v11897) & ~(v11901)) == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v11905)
  t358 = concat(0x0, ((v11926 == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v11930)
  t360 = zext<?>(v11938)
  t361 = concat(0x0, (((~(v11955) & ~(v11959)) == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v12002)
  t363 = zext<?>(v12011)
  t364 = concat(0x0, ((v12032 == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v12036)
  t366 = zext<?>(v12044)
  t367 = zext<?>(v12052)
  t368 = zext<?>(v12061)
  t369 = zext<?>(v12070)
  t370 = zext<?>(v12079)
  t371 = (v12088 & v11855)
  t372 = (v12080 << 0x34)
  t373 = (v12090 - v12104)
  t374 = (v12106 - v12114)
  t375 = (v12116 + v12097)
  t376 = (v12132 - v12114)
  t377 = (v12114 + v12104)
  t378 = (v12124 * v12144)
  t379 = (v12142 + v12146)
  t380 = (v12134 - v12146)
  t381 = (v12158 * v12166)
  t382 = (v12168 + v12150)
  t383 = (v12191 * v12193)
  t384 = (v12201 * v12209)
  t385 = (v12195 - v12221)
  t386 = (v12229 * v12237)
  t387 = (v12221 + v12239)
  t388 = (v12239 + v12211)
  t389 = -(v12251)
  t390 = (v12259 * v12144)
  t391 = (v12267 + v12243)
  t392 = (v12279 - v12271)
  t393 = (v12281 * v12166)
  t394 = (v12289 + v12271)
  t395 = (v12312 * v12314)
  t396 = (v12314 - v12320)
  t397 = (v12330 * v12322)
  t398 = (v12336 - v12320)
  t399 = (v12320 + v12332)
  t400 = (v12316 - v12346)
  t401 = (v12354 * v12237)
  t402 = (v12338 - v12362)
  t403 = (v12366 - v12332)
  t404 = (v12332 + v12362)
  t405 = (v12322 - v12382)
  t406 = (v12362 + v12346)
  t407 = (v12374 * v12144)
  t408 = (v12390 - v12406)
  t409 = (v12398 + v12406)
  t410 = (v12410 * v12166)
  t411 = (v12418 + v12426)
  t412 = (v12459 * v12209)
  t413 = -(v12469)
  t414 = (v12481 + v12473)
  t415 = (v12483 * v12237)
  t416 = (v12473 - v12491)
  t417 = (v12503 + v12495)
  t418 = (v12505 * v12513)
  t419 = (v12513 | v12467)
  t420 = (v12519 | v12237)
  t421 = (v12533 - v12104)
  t422 = (v12526 | v12166)
  t423 = (v12559 * v12535)
  t424 = (v12566 + v12104)
  t425 = (v12615 + v12623)
  t426 = (v12625 * v11161)
  t427 = -(v12637)
  t428 = (v12645 * v12144)
  t429 = (v12667 - v12639)
  t430 = (v12643 + v12653)
  t431 = (v12675 - v12653)
  t432 = (v12691 + v12699)
  t433 = (v12701 * v12166)
  t434 = (v12709 + v12683)
  t435 = (v12732 + v8706)
  t436 = (v12734 + v10056)
  t437 = (v12495 - v12515)
  t438 = (v12769 + v12761)
  t439 = (v12791 + v12783)
  t440 = (v12793 * v10762)
  t441 = (v12783 - v12801)
  t442 = (v12811 + v12805)
  t443 = (v12831 + v12469)
  t444 = (v12839 + v12491)
  t445 = (v12847 + v12515)
  t446 = (v12863 + v12801)
  t447 = (v12887 + v12879)
  t448 = (v12889 + v11063)
  t449 = (v13073 * v13071)
  t450 = (v13079 >> 0x20)
  t451 = (v13088 >> 0x3c)
  t452 = (v13081 >> (zext<64>(extract<7:0>(v13090)) & 0x3f))
  t453 = (v13097 ^ v13075)
  t454 = (v13106 * v13071)
  t455 = (v13113 ^ v13067)
  t456 = (v13069 << 0x30)
  t457 = (v13124 | v12963)
  t458 = (v13138 * v13117)
  t459 = -(v13140)
  t460 = (v13156 * v13117)
  t461 = (v13162 ^ v13067)
  t462 = (v13164 ^ v13158)
  t463 = (v13178 * v13117)
  t464 = (v13184 - v13180)
  t465 = extract<63:56>(v2048)
  t466 = extract<55:48>(v2048)
  t467 = extract<47:40>(v2048)
  t468 = extract<39:32>(v2048)
  t469 = extract<31:24>(v2048)
  t470 = extract<23:16>(v2048)
  t471 = extract<15:8>(v2048)
  t472 = extract<63:56>(v2050)
  t473 = extract<55:48>(v2050)
  t474 = extract<47:40>(v2050)
  t475 = extract<39:32>(v2050)
  t476 = extract<31:24>(v2050)
  t477 = extract<23:16>(v2050)
  t478 = extract<15:8>(v2050)
  t479 = extract<63:56>(v2054)
  t480 = extract<55:48>(v2054)
  t481 = extract<47:40>(v2054)
  t482 = extract<39:32>(v2054)
  t483 = extract<31:24>(v2054)
  t484 = extract<23:16>(v2054)
  t485 = extract<15:8>(v2054)
  t486 = extract<63:56>(v2058)
  t487 = extract<55:48>(v2058)
  t488 = extract<47:40>(v2058)
  t489 = extract<39:32>(v2058)
  t490 = extract<31:24>(v2058)
  t491 = extract<23:16>(v2058)
  t492 = extract<15:8>(v2058)
  t493 = extract<63:56>(v2056)
  t494 = extract<55:48>(v2056)
  t495 = extract<47:40>(v2056)
  t496 = extract<39:32>(v2056)
  t497 = extract<31:24>(v2056)
  t498 = extract<23:16>(v2056)
  t499 = extract<15:8>(v2056)
  t500 = extract<63:56>(v2051)
  t501 = extract<55:48>(v2051)
  t502 = extract<47:40>(v2051)
  t503 = extract<39:32>(v2051)
  t504 = extract<31:24>(v2051)
  t505 = extract<23:16>(v2051)
  t506 = extract<15:8>(v2051)
  t507 = extract<63:56>(v2053)
  t508 = extract<55:48>(v2053)
  t509 = extract<47:40>(v2053)
  t510 = extract<39:32>(v2053)
  t511 = extract<31:24>(v2053)
  t512 = extract<23:16>(v2053)
  t513 = extract<15:8>(v2053)
  t514 = extract<63:56>(v2055)
  t515 = extract<55:48>(v2055)
  t516 = extract<47:40>(v2055)
  t517 = extract<39:32>(v2055)
  t518 = extract<31:24>(v2055)
  t519 = extract<23:16>(v2055)
  t520 = extract<15:8>(v2055)
  t521 = extract<63:56>(v2057)
  t522 = extract<55:48>(v2057)
  t523 = extract<47:40>(v2057)
  t524 = extract<39:32>(v2057)
  t525 = extract<31:24>(v2057)
  t526 = extract<23:16>(v2057)
  t527 = extract<15:8>(v2057)
  t528 = extract<63:56>(v2403)
  t529 = extract<55:48>(v2403)
  t530 = extract<47:40>(v2403)
  t531 = extract<39:32>(v2403)
  t532 = extract<31:24>(v2403)
  t533 = extract<23:16>(v2403)
  t534 = extract<15:8>(v2403)
  t535 = extract<63:56>(v2059)
  t536 = extract<55:48>(v2059)
  t537 = extract<47:40>(v2059)
  t538 = extract<39:32>(v2059)
  t539 = extract<31:24>(v2059)
  t540 = extract<23:16>(v2059)
  t541 = extract<15:8>(v2059)
  t542 = extract<63:56>(v2049)
  t543 = extract<55:48>(v2049)
  t544 = extract<47:40>(v2049)
  t545 = extract<39:32>(v2049)
  t546 = extract<31:24>(v2049)
  t547 = extract<23:16>(v2049)
  t548 = extract<15:8>(v2049)
  t549 = extract<63:56>(v2978)
  t550 = extract<55:48>(v2978)
  t551 = extract<47:40>(v2978)
  t552 = extract<39:32>(v2978)
  t553 = extract<31:24>(v2978)
  t554 = extract<23:16>(v2978)
  t555 = extract<15:8>(v2978)
  t556 = extract<63:56>(v2991)
  t557 = extract<55:48>(v2991)
  t558 = extract<47:40>(v2991)
  t559 = extract<39:32>(v2991)
  t560 = extract<31:24>(v2991)
  t561 = extract<23:16>(v2991)
  t562 = extract<15:8>(v2991)
  t563 = extract<63:56>(v3004)
  t564 = extract<55:48>(v3004)
  t565 = extract<47:40>(v3004)
  t566 = extract<39:32>(v3004)
  t567 = extract<31:24>(v3004)
  t568 = extract<23:16>(v3004)
  t569 = extract<15:8>(v3004)
  t570 = extract<63:56>(v3043)
  t571 = extract<55:48>(v3043)
  t572 = extract<47:40>(v3043)
  t573 = extract<39:32>(v3043)
  t574 = extract<31:24>(v3043)
  t575 = extract<23:16>(v3043)
  t576 = extract<15:8>(v3043)
  t577 = extract<63:56>(v3056)
  t578 = extract<55:48>(v3056)
  t579 = extract<47:40>(v3056)
  t580 = extract<39:32>(v3056)
  t581 = extract<31:24>(v3056)
  t582 = extract<23:16>(v3056)
  t583 = extract<15:8>(v3056)
  t584 = extract<63:56>(v3069)
  t585 = extract<55:48>(v3069)
  t586 = extract<47:40>(v3069)
  t587 = extract<39:32>(v3069)
  t588 = extract<31:24>(v3069)
  t589 = extract<23:16>(v3069)
  t590 = extract<15:8>(v3069)
  t591 = extract<63:56>(v3082)
  t592 = extract<55:48>(v3082)
  t593 = extract<47:40>(v3082)
  t594 = extract<39:32>(v3082)
  t595 = extract<31:24>(v3082)
  t596 = extract<23:16>(v3082)
  t597 = extract<15:8>(v3082)
  t598 = (extract<31:0>(v5637) & 0x1)
  t599 = extract<63:56>(v5647)
  t600 = extract<55:48>(v5647)
  t601 = extract<47:40>(v5647)
  t602 = extract<39:32>(v5647)
  t603 = extract<31:24>(v5639)
  t604 = extract<23:16>(v5639)
  t605 = extract<15:8>(v5639)
  t606 = extract<63:56>(v5766)
  t607 = extract<55:48>(v5766)
  t608 = extract<47:40>(v5766)
  t609 = extract<39:32>(v5766)
  t610 = extract<31:24>(v5766)
  t611 = extract<23:16>(v5766)
  t612 = extract<15:8>(v5766)
  t613 = extract<63:56>(v5877)
  t614 = extract<55:48>(v5877)
  t615 = extract<47:40>(v5877)
  t616 = extract<39:32>(v5877)
  t617 = extract<31:24>(v5877)
  t618 = extract<23:16>(v5877)
  t619 = extract<15:8>(v5877)
  t620 = extract<63:56>(v5774)
  t621 = extract<55:48>(v5774)
  t622 = extract<47:40>(v5774)
  t623 = extract<39:32>(v5774)
  t624 = extract<31:24>(v5774)
  t625 = extract<23:16>(v5774)
  t626 = extract<15:8>(v5774)
  t627 = extract<63:56>(v5914)
  t628 = extract<55:48>(v5914)
  t629 = extract<47:40>(v5914)
  t630 = extract<39:32>(v5914)
  t631 = extract<31:24>(v5914)
  t632 = extract<23:16>(v5914)
  t633 = extract<15:8>(v5914)
  t634 = extract<63:56>(v6038)
  t635 = extract<55:48>(v6038)
  t636 = extract<47:40>(v6038)
  t637 = extract<39:32>(v6038)
  t638 = extract<31:24>(v6038)
  t639 = extract<23:16>(v6038)
  t640 = extract<15:8>(v6038)
  t641 = extract<63:56>(v6276)
  t642 = extract<55:48>(v6276)
  t643 = extract<47:40>(v6276)
  t644 = extract<39:32>(v6276)
  t645 = extract<31:24>(v6276)
  t646 = extract<23:16>(v6276)
  t647 = extract<15:8>(v6276)
  t648 = extract<63:56>(v6332)
  t649 = extract<55:48>(v6332)
  t650 = extract<47:40>(v6332)
  t651 = extract<39:32>(v6332)
  t652 = extract<31:24>(v6332)
  t653 = extract<23:16>(v6332)
  t654 = extract<15:8>(v6332)
  t655 = extract<31:0>(v6397)
  t656 = (v6383 - v6376)
  t657 = (extract<31:0>(v6397) + zext<?>(v6416))
  t658 = (v6422 - (v6406 + zext<?>(v6440)))
  t659 = extract<63:56>(v6543)
  t660 = extract<55:48>(v6543)
  t661 = extract<47:40>(v6543)
  t662 = extract<39:32>(v6543)
  t663 = extract<31:24>(v6543)
  t664 = extract<23:16>(v6543)
  t665 = extract<15:8>(v6543)
  t666 = extract<63:56>(v6829)
  t667 = extract<55:48>(v6829)
  t668 = extract<47:40>(v6829)
  t669 = extract<39:32>(v6829)
  t670 = extract<31:24>(v6829)
  t671 = extract<23:16>(v6829)
  t672 = extract<15:8>(v6829)
  t673 = extract<63:56>(v6858)
  t674 = extract<55:48>(v6858)
  t675 = extract<47:40>(v6858)
  t676 = extract<39:32>(v6858)
  t677 = extract<31:24>(v6858)
  t678 = extract<23:16>(v6858)
  t679 = extract<15:8>(v6858)
  t680 = extract<63:56>(v6995)
  t681 = extract<55:48>(v6995)
  t682 = extract<47:40>(v6995)
  t683 = extract<39:32>(v6995)
  t684 = extract<31:24>(v6995)
  t685 = extract<23:16>(v6995)
  t686 = extract<15:8>(v6995)
  t687 = extract<63:56>(v7132)
  t688 = extract<55:48>(v7132)
  t689 = extract<47:40>(v7132)
  t690 = extract<39:32>(v7132)
  t691 = extract<31:24>(v7132)
  t692 = extract<23:16>(v7132)
  t693 = extract<15:8>(v7132)
  t694 = (v7163 - v7174)
  t695 = extract<63:56>(v7243)
  t696 = extract<55:48>(v7243)
  t697 = extract<47:40>(v7243)
  t698 = extract<39:32>(v7243)
  t699 = extract<31:24>(v7243)
  t700 = extract<23:16>(v7243)
  t701 = extract<15:8>(v7243)
  t702 = (v7163 - v7297)
  t703 = (v7163 - v7316)
  t704 = (v7163 - v7337)
  t705 = (((v7341 == 1) ? 0x1 : 0x0) | (((~(v7308) & ~(v7312)) == 1) ? 0x1 : 0x0))
  t706 = zext<?>(v7358)
  t707 = extract<63:56>(v7362)
  t708 = extract<55:48>(v7362)
  t709 = extract<47:40>(v7362)
  t710 = extract<39:32>(v7362)
  t711 = extract<31:24>(v7362)
  t712 = extract<23:16>(v7362)
  t713 = extract<15:8>(v7362)
  t714 = extract<63:56>(v7379)
  t715 = extract<55:48>(v7379)
  t716 = extract<47:40>(v7379)
  t717 = extract<39:32>(v7379)
  t718 = extract<31:24>(v7379)
  t719 = extract<23:16>(v7379)
  t720 = extract<15:8>(v7379)
  t721 = extract<63:56>(v7409)
  t722 = extract<55:48>(v7409)
  t723 = extract<47:40>(v7409)
  t724 = extract<39:32>(v7409)
  t725 = extract<31:24>(v7409)
  t726 = extract<23:16>(v7409)
  t727 = extract<15:8>(v7409)
  t728 = extract<63:56>(v7559)
  t729 = extract<55:48>(v7559)
  t730 = extract<47:40>(v7559)
  t731 = extract<39:32>(v7559)
  t732 = extract<31:24>(v7559)
  t733 = extract<23:16>(v7559)
  t734 = extract<15:8>(v7559)
  t735 = extract<63:56>(v7718)
  t736 = extract<55:48>(v7718)
  t737 = extract<47:40>(v7718)
  t738 = extract<39:32>(v7718)
  t739 = extract<31:24>(v7718)
  t740 = extract<23:16>(v7718)
  t741 = extract<15:8>(v7718)
  t742 = extract<63:56>(v7884)
  t743 = extract<55:48>(v7884)
  t744 = extract<47:40>(v7884)
  t745 = extract<39:32>(v7884)
  t746 = extract<31:24>(v7884)
  t747 = extract<23:16>(v7884)
  t748 = extract<15:8>(v7884)
  t749 = extract<63:56>(v7163)
  t750 = extract<55:48>(v7163)
  t751 = extract<47:40>(v7163)
  t752 = extract<39:32>(v7163)
  t753 = extract<31:24>(v7163)
  t754 = extract<23:16>(v7163)
  t755 = extract<15:8>(v7163)
  t756 = (v8108 - v7971)
  t757 = (extract<31:0>(v8117) + zext<?>(v8126))
  t758 = extract<63:56>(v8171)
  t759 = extract<55:48>(v8171)
  t760 = extract<47:40>(v8171)
  t761 = extract<39:32>(v8171)
  t762 = extract<31:24>(v8171)
  t763 = extract<23:16>(v8171)
  t764 = extract<15:8>(v8171)
  t765 = extract<63:56>(v8208)
  t766 = extract<55:48>(v8208)
  t767 = extract<47:40>(v8208)
  t768 = extract<39:32>(v8208)
  t769 = extract<31:24>(v8208)
  t770 = extract<23:16>(v8208)
  t771 = extract<15:8>(v8208)
  t772 = extract<63:56>(v8229)
  t773 = extract<55:48>(v8229)
  t774 = extract<47:40>(v8229)
  t775 = extract<39:32>(v8229)
  t776 = extract<31:24>(v8229)
  t777 = extract<23:16>(v8229)
  t778 = extract<15:8>(v8229)
  t779 = extract<63:56>(v8256)
  t780 = extract<55:48>(v8256)
  t781 = extract<47:40>(v8256)
  t782 = extract<39:32>(v8256)
  t783 = extract<31:24>(v8256)
  t784 = extract<23:16>(v8256)
  t785 = extract<15:8>(v8256)
  t786 = extract<63:56>(v7903)
  t787 = extract<55:48>(v7903)
  t788 = extract<47:40>(v7903)
  t789 = extract<39:32>(v7903)
  t790 = extract<31:24>(v7903)
  t791 = extract<23:16>(v7903)
  t792 = extract<15:8>(v7903)
  t793 = extract<31:0>(v7965)
  t794 = extract<63:56>(v7965)
  t795 = extract<55:48>(v7965)
  t796 = extract<47:40>(v7965)
  t797 = extract<39:32>(v7965)
  t798 = extract<31:24>(v7965)
  t799 = extract<23:16>(v7965)
  t800 = extract<15:8>(v7965)
  t801 = extract<63:56>(v8507)
  t802 = extract<55:48>(v8507)
  t803 = extract<47:40>(v8507)
  t804 = extract<39:32>(v8507)
  t805 = extract<31:24>(v8507)
  t806 = extract<23:16>(v8507)
  t807 = extract<15:8>(v8507)
  t808 = (v8524 & 0x3fffffff)
  t809 = (v8468 & 0x3fffffff)
  t810 = extract<31:0>(v8553)
  t811 = (v8560 & 0x3fffffff)
  t812 = extract<31:24>(v8563)
  t813 = extract<23:16>(v8563)
  t814 = extract<15:8>(v8563)
  t815 = extract<63:56>(v8706)
  t816 = extract<55:48>(v8706)
  t817 = extract<47:40>(v8706)
  t818 = extract<39:32>(v8706)
  t819 = extract<31:24>(v8706)
  t820 = extract<23:16>(v8706)
  t821 = extract<15:8>(v8706)
  t822 = extract<63:56>(v8719)
  t823 = extract<55:48>(v8719)
  t824 = extract<47:40>(v8719)
  t825 = extract<39:32>(v8719)
  t826 = extract<31:24>(v8719)
  t827 = extract<23:16>(v8719)
  t828 = extract<15:8>(v8719)
  t829 = extract<63:56>(v8732)
  t830 = extract<55:48>(v8732)
  t831 = extract<47:40>(v8732)
  t832 = extract<39:32>(v8732)
  t833 = extract<31:24>(v8732)
  t834 = extract<23:16>(v8732)
  t835 = extract<15:8>(v8732)
  t836 = extract<63:56>(v8745)
  t837 = extract<55:48>(v8745)
  t838 = extract<47:40>(v8745)
  t839 = extract<39:32>(v8745)
  t840 = extract<31:24>(v8745)
  t841 = extract<23:16>(v8745)
  t842 = extract<15:8>(v8745)
  t843 = extract<63:56>(v8758)
  t844 = extract<55:48>(v8758)
  t845 = extract<47:40>(v8758)
  t846 = extract<39:32>(v8758)
  t847 = extract<31:24>(v8758)
  t848 = extract<23:16>(v8758)
  t849 = extract<15:8>(v8758)
  t850 = extract<63:56>(v8771)
  t851 = extract<55:48>(v8771)
  t852 = extract<47:40>(v8771)
  t853 = extract<39:32>(v8771)
  t854 = extract<31:24>(v8771)
  t855 = extract<23:16>(v8771)
  t856 = extract<15:8>(v8771)
  t857 = extract<63:56>(v8784)
  t858 = extract<55:48>(v8784)
  t859 = extract<47:40>(v8784)
  t860 = extract<39:32>(v8784)
  t861 = extract<31:24>(v8784)
  t862 = extract<23:16>(v8784)
  t863 = extract<15:8>(v8784)
  t864 = extract<63:56>(v8797)
  t865 = extract<55:48>(v8797)
  t866 = extract<47:40>(v8797)
  t867 = extract<39:32>(v8797)
  t868 = extract<31:24>(v8797)
  t869 = extract<23:16>(v8797)
  t870 = extract<15:8>(v8797)
  t871 = extract<63:56>(v8814)
  t872 = extract<55:48>(v8814)
  t873 = extract<47:40>(v8814)
  t874 = extract<39:32>(v8814)
  t875 = extract<31:24>(v8814)
  t876 = extract<23:16>(v8814)
  t877 = extract<15:8>(v8814)
  t878 = extract<63:56>(v8879)
  t879 = extract<55:48>(v8879)
  t880 = extract<47:40>(v8879)
  t881 = extract<39:32>(v8879)
  t882 = extract<31:24>(v8879)
  t883 = extract<23:16>(v8879)
  t884 = extract<15:8>(v8879)
  t885 = (v8595 & 0x3fffffff)
  t886 = extract<7:0>(v9044)
  t887 = zext<?>(v9179)
  t888 = extract<63:56>(v9190)
  t889 = extract<55:48>(v9190)
  t890 = extract<47:40>(v9190)
  t891 = extract<39:32>(v9190)
  t892 = extract<31:24>(v9190)
  t893 = extract<23:16>(v9190)
  t894 = extract<15:8>(v9190)
  t895 = extract<63:56>(v9270)
  t896 = extract<55:48>(v9270)
  t897 = extract<47:40>(v9270)
  t898 = extract<39:32>(v9270)
  t899 = extract<31:24>(v9270)
  t900 = extract<23:16>(v9270)
  t901 = extract<15:8>(v9270)
  t902 = extract<31:0>(v9843)
  t903 = (v9845 & extract<31:0>(v9848))
  t904 = extract<63:56>(v9851)
  t905 = extract<55:48>(v9851)
  t906 = extract<47:40>(v9851)
  t907 = extract<39:32>(v9851)
  t908 = extract<31:24>(v9850)
  t909 = extract<23:16>(v9850)
  t910 = extract<15:8>(v9850)
  t911 = (v9954 - v9961)
  t912 = ((((~(v7185) & ~(v7189)) == 1) ? 0x1 : 0x0) & ((v9888 == 1) ? 0x1 : 0x0))
  t913 = zext<?>(v9982)
  t914 = (extract<31:0>(v9980) & v9983)
  t915 = extract<63:56>(v10027)
  t916 = extract<55:48>(v10027)
  t917 = extract<47:40>(v10027)
  t918 = extract<39:32>(v10027)
  t919 = extract<31:24>(v10026)
  t920 = extract<23:16>(v10026)
  t921 = extract<15:8>(v10026)
  t922 = extract<63:56>(v10056)
  t923 = extract<55:48>(v10056)
  t924 = extract<47:40>(v10056)
  t925 = extract<39:32>(v10056)
  t926 = extract<31:24>(v10056)
  t927 = extract<23:16>(v10056)
  t928 = extract<15:8>(v10056)
  t929 = (extract<7:0>(v9843) & (((~(v7327) & ~(v7331)) == 1) ? 0x1 : 0x0))
  t930 = zext<?>(v10321)
  t931 = extract<63:56>(v10323)
  t932 = extract<55:48>(v10323)
  t933 = extract<47:40>(v10323)
  t934 = extract<39:32>(v10323)
  t935 = extract<31:24>(v10322)
  t936 = extract<23:16>(v10322)
  t937 = extract<15:8>(v10322)
  t938 = extract<31:0>(v10728)
  t939 = ((((~(v7308) & ~(v7312)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9843))
  t940 = zext<?>(v10760)
  t941 = extract<63:56>(v10762)
  t942 = extract<55:48>(v10762)
  t943 = extract<47:40>(v10762)
  t944 = extract<39:32>(v10762)
  t945 = extract<31:24>(v10761)
  t946 = extract<23:16>(v10761)
  t947 = extract<15:8>(v10761)
  t948 = extract<63:56>(v11063)
  t949 = extract<55:48>(v11063)
  t950 = extract<47:40>(v11063)
  t951 = extract<39:32>(v11063)
  t952 = extract<31:24>(v11063)
  t953 = extract<23:16>(v11063)
  t954 = extract<15:8>(v11063)
  t955 = extract<63:56>(v11110)
  t956 = extract<55:48>(v11110)
  t957 = extract<47:40>(v11110)
  t958 = extract<39:32>(v11110)
  t959 = extract<31:24>(v11110)
  t960 = extract<23:16>(v11110)
  t961 = extract<15:8>(v11110)
  t962 = extract<63:56>(v11132)
  t963 = extract<55:48>(v11132)
  t964 = extract<47:40>(v11132)
  t965 = extract<39:32>(v11132)
  t966 = extract<31:24>(v11132)
  t967 = extract<23:16>(v11132)
  t968 = extract<15:8>(v11132)
  t969 = extract<63:56>(v11161)
  t970 = extract<55:48>(v11161)
  t971 = extract<47:40>(v11161)
  t972 = extract<39:32>(v11161)
  t973 = extract<31:24>(v11161)
  t974 = extract<23:16>(v11161)
  t975 = extract<15:8>(v11161)
  t976 = extract<63:56>(v11269)
  t977 = extract<55:48>(v11269)
  t978 = extract<47:40>(v11269)
  t979 = extract<39:32>(v11269)
  t980 = extract<63:56>(v11309)
  t981 = extract<55:48>(v11309)
  t982 = extract<47:40>(v11309)
  t983 = extract<39:32>(v11309)
  t984 = extract<31:0>(v11498)
  t985 = (v11489 - v11482)
  t986 = (extract<31:0>(v11498) + zext<?>(v11526))
  t987 = (v11532 - (v11516 + zext<?>(v11550)))
  t988 = extract<63:56>(v11569)
  t989 = extract<55:48>(v11569)
  t990 = extract<47:40>(v11569)
  t991 = extract<39:32>(v11569)
  t992 = extract<31:24>(v11569)
  t993 = extract<23:16>(v11569)
  t994 = extract<15:8>(v11569)
  t995 = extract<63:56>(v11589)
  t996 = extract<55:48>(v11589)
  t997 = extract<47:40>(v11589)
  t998 = extract<39:32>(v11589)
  t999 = extract<31:24>(v11589)
  t1000 = extract<23:16>(v11589)
  t1001 = extract<15:8>(v11589)
  t1002 = extract<31:0>(v11457)
  t1003 = extract<63:56>(v11642)
  t1004 = extract<55:48>(v11642)
  t1005 = extract<47:40>(v11642)
  t1006 = extract<39:32>(v11642)
  t1007 = extract<31:24>(v11642)
  t1008 = extract<23:16>(v11642)
  t1009 = extract<15:8>(v11642)
  t1010 = extract<63:56>(v11661)
  t1011 = extract<55:48>(v11661)
  t1012 = extract<47:40>(v11661)
  t1013 = extract<39:32>(v11661)
  t1014 = extract<63:56>(v11686)
  t1015 = extract<55:48>(v11686)
  t1016 = extract<47:40>(v11686)
  t1017 = extract<39:32>(v11686)
  t1018 = extract<31:24>(v11686)
  t1019 = extract<23:16>(v11686)
  t1020 = extract<15:8>(v11686)
  t1021 = (v11619 & 0x3ffffff)
  t1022 = extract<31:0>(v11731)
  t1023 = -(v11712)
  t1024 = (v11758 + extract<31:0>(v11784))
  t1025 = (v11803 & 0x3ffffff)
  t1026 = (v11803 - v11761)
  t1027 = (v11822 - extract<31:0>(v11801))
  t1028 = (0x3ffffff & v11831)
  t1029 = extract<31:0>(v11871)
  t1030 = -(v11814)
  t1031 = (extract<31:0>(v11731) + extract<31:0>(v11784))
  t1032 = (v11905 & 0x3ffffff)
  t1033 = (extract<31:0>(v11928) & extract<31:0>(v11784))
  t1034 = (v11930 | extract<31:0>(v11903))
  t1035 = (v11840 - v11814)
  t1036 = extract<63:56>(v11963)
  t1037 = extract<55:48>(v11963)
  t1038 = extract<47:40>(v11963)
  t1039 = extract<39:32>(v11963)
  t1040 = extract<31:24>(v11963)
  t1041 = extract<23:16>(v11963)
  t1042 = extract<15:8>(v11963)
  t1043 = extract<63:56>(v11341)
  t1044 = extract<55:48>(v11341)
  t1045 = extract<47:40>(v11341)
  t1046 = extract<39:32>(v11341)
  t1047 = extract<31:24>(v11341)
  t1048 = extract<23:16>(v11341)
  t1049 = extract<15:8>(v11341)
  t1050 = extract<63:56>(v11447)
  t1051 = extract<55:48>(v11447)
  t1052 = extract<47:40>(v11447)
  t1053 = extract<39:32>(v11447)
  t1054 = extract<31:24>(v11447)
  t1055 = extract<23:16>(v11447)
  t1056 = extract<15:8>(v11447)
  t1057 = (v11761 + extract<31:0>(v11801))
  t1058 = -(v12002)
  t1059 = (v12011 & 0x3ffffff)
  t1060 = (extract<31:0>(v12034) & extract<31:0>(v11801))
  t1061 = (v12036 | extract<31:0>(v11987))
  t1062 = (v12044 + v11880)
  t1063 = (v12061 + v11938)
  t1064 = (v12070 - v12052)
  t1065 = extract<63:56>(v12172)
  t1066 = extract<55:48>(v12172)
  t1067 = extract<47:40>(v12172)
  t1068 = extract<39:32>(v12172)
  t1069 = extract<31:24>(v12172)
  t1070 = extract<23:16>(v12172)
  t1071 = extract<15:8>(v12172)
  t1072 = extract<63:56>(v12293)
  t1073 = extract<55:48>(v12293)
  t1074 = extract<47:40>(v12293)
  t1075 = extract<39:32>(v12293)
  t1076 = extract<31:24>(v12293)
  t1077 = extract<23:16>(v12293)
  t1078 = extract<15:8>(v12293)
  t1079 = extract<63:56>(v12430)
  t1080 = extract<55:48>(v12430)
  t1081 = extract<47:40>(v12430)
  t1082 = extract<39:32>(v12430)
  t1083 = extract<31:24>(v12430)
  t1084 = extract<23:16>(v12430)
  t1085 = extract<15:8>(v12430)
  t1086 = extract<63:56>(v12570)
  t1087 = extract<55:48>(v12570)
  t1088 = extract<47:40>(v12570)
  t1089 = extract<39:32>(v12570)
  t1090 = extract<31:24>(v12570)
  t1091 = extract<23:16>(v12570)
  t1092 = extract<15:8>(v12570)
  t1093 = extract<63:56>(v12713)
  t1094 = extract<55:48>(v12713)
  t1095 = extract<47:40>(v12713)
  t1096 = extract<39:32>(v12713)
  t1097 = extract<31:24>(v12713)
  t1098 = extract<23:16>(v12713)
  t1099 = extract<15:8>(v12713)
  t1100 = extract<63:56>(v12742)
  t1101 = extract<55:48>(v12742)
  t1102 = extract<47:40>(v12742)
  t1103 = extract<39:32>(v12742)
  t1104 = extract<31:24>(v12742)
  t1105 = extract<23:16>(v12742)
  t1106 = extract<15:8>(v12742)
  t1107 = extract<63:56>(v12945)
  t1108 = extract<55:48>(v12945)
  t1109 = extract<47:40>(v12945)
  t1110 = extract<39:32>(v12945)
  t1111 = extract<31:24>(v12945)
  t1112 = extract<23:16>(v12945)
  t1113 = extract<15:8>(v12945)
  t1114 = extract<63:56>(v12953)
  t1115 = extract<55:48>(v12953)
  t1116 = extract<47:40>(v12953)
  t1117 = extract<39:32>(v12953)
  t1118 = extract<31:24>(v12953)
  t1119 = extract<23:16>(v12953)
  t1120 = extract<15:8>(v12953)
  t1121 = extract<63:56>(v12985)
  t1122 = extract<55:48>(v12985)
  t1123 = extract<47:40>(v12985)
  t1124 = extract<39:32>(v12985)
  t1125 = extract<31:24>(v12985)
  t1126 = extract<23:16>(v12985)
  t1127 = extract<15:8>(v12985)
  t1128 = extract<63:56>(v12983)
  t1129 = extract<55:48>(v12983)
  t1130 = extract<47:40>(v12983)
  t1131 = extract<39:32>(v12983)
  t1132 = extract<31:24>(v12983)
  t1133 = extract<23:16>(v12983)
  t1134 = extract<15:8>(v12983)
  t1135 = extract<7:0>(v13131)
  t1136 = (0x2 * extract<7:0>(v13131))
  t1137 = (0x3 * extract<7:0>(v13131))
  t1138 = (0x4 * extract<7:0>(v13131))
  t1139 = (0x5 * extract<7:0>(v13131))
  t1140 = (0x6 * extract<7:0>(v13131))
  t1141 = (0x7 * extract<7:0>(v13131))
  t1142 = (0x8 * extract<7:0>(v13131))
  t1143 = (0x9 * extract<7:0>(v13131))
  t1144 = (0xa * extract<7:0>(v13131))
  t1145 = (0xb * extract<7:0>(v13131))
  t1146 = (0xc * extract<7:0>(v13131))
  t1147 = (0xd * extract<7:0>(v13131))
  t1148 = (0xe * extract<7:0>(v13131))
  t1149 = (0xf * extract<7:0>(v13131))
  t1150 = (0x10 * extract<7:0>(v13131))
  t1151 = (0x11 * extract<7:0>(v13131))
  t1152 = (0x12 * extract<7:0>(v13131))
  t1153 = (0x13 * extract<7:0>(v13131))
  t1154 = (0x14 * extract<7:0>(v13131))
  t1155 = (0x15 * extract<7:0>(v13131))
  t1156 = (0x16 * extract<7:0>(v13131))
  t1157 = (0x17 * extract<7:0>(v13131))
  t1158 = (0x18 * extract<7:0>(v13131))
  t1159 = (0x19 * extract<7:0>(v13131))
  t1160 = (0x1a * extract<7:0>(v13131))
  t1161 = (0x1b * extract<7:0>(v13131))
  t1162 = (0x1c * extract<7:0>(v13131))
  t1163 = (0x1d * extract<7:0>(v13131))
  t1164 = (0x1e * extract<7:0>(v13131))
  t1165 = (0x1f * extract<7:0>(v13131))
  t1166 = (0x20 * extract<7:0>(v13131))
  t1167 = (0x21 * extract<7:0>(v13131))
  t1168 = (0x22 * extract<7:0>(v13131))
  t1169 = (0x23 * extract<7:0>(v13131))
  t1170 = (0x24 * extract<7:0>(v13131))
  t1171 = (0x25 * extract<7:0>(v13131))
  t1172 = (0x26 * extract<7:0>(v13131))
  t1173 = (0x27 * extract<7:0>(v13131))
  t1174 = (0x28 * extract<7:0>(v13131))
  t1175 = (0x29 * extract<7:0>(v13131))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427b460b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14281a7c3: mov rbp, rsp
    rbp = v2770;

    // 0x14281a7d2: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14281a7da: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14281a816: add rax, rcx
    rax = v2831;

    // 0x14281a844: mov r9, rdx
    r9 = v2912;

    // 0x14281a855: mov rcx, rsi
    rcx = v2794;

    // 0x14281a86a: add r8, rcx
    r8 = v2937;

    // 0x14281a875: mov rcx, r9
    rcx = v2914;

    // 0x14281a878: imul rcx, rsi
    rcx = v2951;

    // 0x14281a87c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14281a884: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14281a890: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14281a89c: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14281a8ab: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14281a8b7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14281a8c3: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14281a8d2: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14281a8e1: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14281a8f0: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14281a914: mov rdx, r11
    rdx = v3106;

    // 0x14281a917: xor rdx, r10
    rdx = v3108;

    // 0x14281a91e: mov rcx, rdx
    rcx = v3119;

    // 0x14281a925: mov r9, rdx
    r9 = v3119;

    // 0x14281a93c: mov rbx, r11
    rbx = v3106;

    // 0x14281a93f: xor rbx, rdx
    rbx = v3155;

    // 0x14281a946: mov rcx, rbx
    rcx = v3166;

    // 0x14281a94d: mov r13, rbx
    r13 = v3166;

    // 0x14281a96f: mov r10, r11
    r10 = v3106;

    // 0x14281a972: xor r10, rdx
    r10 = v3217;

    // 0x14281a979: mov rcx, r10
    rcx = v3228;

    // 0x14281a980: mov rbx, r10
    rbx = v3228;

    // 0x14281a9bb: mov r9, r14
    r9 = v2796;

    // 0x14281a9df: or rdx, rcx
    rdx = v3259;

    // 0x14281a9f7: mov r14, r11
    r14 = v3106;

    // 0x14281a9fa: xor r14, rdx
    r14 = v3376;

    // 0x14281aa01: mov rcx, r14
    rcx = v3387;

    // 0x14281aa08: mov r15, r14
    r15 = v3387;

    // 0x14281aa3b: imul r8, rcx
    r8 = v3341;

    // 0x14281aa3f: mov rdi, rcx
    rdi = v3458;

    // 0x14281aa55: mov r8, qword ptr [rbp - 0x10]
    r8 = v2912;

    // 0x14281aa59: imul rsi, r8
    rsi = v3498;

    // 0x14281aa64: mov rcx, r11
    rcx = v3106;

    // 0x14281aa87: or rcx, rdx
    rcx = v3560;

    // 0x14281aa91: mov rdx, rsi
    rdx = v3597;

    // 0x14281aa97: imul rdx, rdi
    rdx = v3601;

    // 0x14281aab6: imul r10, r8
    r10 = v3631;

    // 0x14281aabe: mov r15, qword ptr [rbp - 0x38]
    r15 = v3030;

    // 0x14281aac5: mov rdi, rsi
    rdi = v3597;

    // 0x14281aaef: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2831;

    // 0x14281aaf3: mov rax, rsi
    rax = v3699;

    // 0x14281aafd: mov rcx, rax
    rcx = v3710;

    // 0x14281ab04: mov r9, rax
    r9 = v3710;

    // 0x14281ab1b: mov rdx, rsi
    rdx = v3699;

    // 0x14281ab25: mov rcx, rdx
    rcx = v3757;

    // 0x14281ab2c: mov rax, rdx
    rax = v3757;

    // 0x14281ab33: shr rax, cl
    rax = v3772;

    // 0x14281ab4e: mov r8, rsi
    r8 = v3699;

    // 0x14281ab58: mov rcx, r8
    rcx = v3819;

    // 0x14281ab5f: mov r14, r8
    r14 = v3819;

    // 0x14281abb6: mov rcx, rsi
    rcx = v3931;

    // 0x14281abbd: mov r8, rsi
    r8 = v3931;

    // 0x14281abf4: mov rax, qword ptr [rbp - 0x30]
    rax = v3458;

    // 0x14281abf8: or rax, rcx
    rax = v4020;

    // 0x14281abfb: imul r10, rax
    r10 = v3689;

    // 0x14281abff: mov rdx, rax
    rdx = v4022;

    // 0x14281ac02: mov r14, rdi
    r14 = v3668;

    // 0x14281ac0c: mov rax, rdi
    rax = v4039;

    // 0x14281ac15: mov r8, qword ptr [rbp - 0x10]
    r8 = v2912;

    // 0x14281ac19: imul rax, r8
    rax = v4049;

    // 0x14281ac1d: mov rax, qword ptr [rax + r10]
    rax = v3641;

    // 0x14281ac2f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2796;

    // 0x14281ac56: mov rsi, rdx
    rsi = v4033;

    // 0x14281ac5d: imul rcx, rdx
    rcx = v4105;

    // 0x14281ac74: imul rdx, r8
    rdx = v4157;

    // 0x14281ac8a: imul r11, rsi
    r11 = v4206;

    // 0x14281ac94: mov r11, rdi
    r11 = v4226;

    // 0x14281acae: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2831;

    // 0x14281acb9: mov rcx, rdi
    rcx = v4256;

    // 0x14281acc0: mov rbx, rdi
    rbx = v4256;

    // 0x14281acef: mov rax, qword ptr [rbp - 0x20]
    rax = v3106;

    // 0x14281acf3: xor rax, rdx
    rax = v4321;

    // 0x14281acfa: mov rcx, rax
    rcx = v4332;

    // 0x14281ad01: mov r10, rax
    r10 = v4332;

    // 0x14281ad04: mov rsi, rax
    rsi = v4332;

    // 0x14281ad2a: sub r10, rax
    r10 = v4384;

    // 0x14281ad37: mov rsi, r12
    rsi = v3641;

    // 0x14281ad3a: xor rsi, rdx
    rsi = v4403;

    // 0x14281ad41: mov rcx, rsi
    rcx = v4414;

    // 0x14281ad48: mov rdi, rsi
    rdi = v4414;

    // 0x14281ad70: mov r8, r12
    r8 = v3641;

    // 0x14281ad73: xor r8, rsi
    r8 = v4464;

    // 0x14281ad7a: mov rcx, r8
    rcx = v4475;

    // 0x14281ad81: mov rdx, r8
    rdx = v4475;

    // 0x14281ad92: mov r13, qword ptr [rbp - 0x10]
    r13 = v2912;

    // 0x14281ad96: mov r9, r11
    r9 = v4234;

    // 0x14281ad99: imul r9, r13
    r9 = v4517;

    // 0x14281ad9d: imul rbx, qword ptr [rbp - 0x30]
    rbx = v4445;

    // 0x14281adc8: mov rdi, r12
    rdi = v3641;

    // 0x14281adcb: xor rdi, rsi
    rdi = v4563;

    // 0x14281add2: mov rcx, rdi
    rcx = v4574;

    // 0x14281add9: mov r8, rdi
    r8 = v4574;

    // 0x14281ae1e: mov r8, r12
    r8 = v3641;

    // 0x14281ae21: xor r8, rdi
    r8 = v4677;

    // 0x14281ae28: mov rcx, r8
    rcx = v4688;

    // 0x14281ae2f: mov r10, r8
    r10 = v4688;

    // 0x14281ae67: mov r15, rcx
    r15 = v4769;

    // 0x14281ae78: xor r12, rsi
    r12 = v4789;

    // 0x14281ae7f: mov rcx, r12
    rcx = v4798;

    // 0x14281ae86: mov rdi, r12
    rdi = v4798;

    // 0x14281aea1: add rbx, rax
    rbx = v4523;

    // 0x14281aea4: mov rax, rdi
    rax = v4838;

    // 0x14281aec1: mov r9, qword ptr [rbp - 0x50]
    r9 = v4177;

    // 0x14281aec5: mov rsi, r9
    rsi = v4886;

    // 0x14281aec8: xor rsi, rdx
    rsi = v4884;

    // 0x14281aecf: mov rcx, rsi
    rcx = v4897;

    // 0x14281aed6: mov rax, rsi
    rax = v4897;

    // 0x14281aeea: mov r8, r9
    r8 = v4886;

    // 0x14281aeed: xor r8, rdi
    r8 = v4926;

    // 0x14281aef4: mov rcx, r8
    rcx = v4937;

    // 0x14281aefb: mov r10, r8
    r10 = v4937;

    // 0x14281af2d: mov rdi, r9
    rdi = v4886;

    // 0x14281af30: xor rdi, rsi
    rdi = v5004;

    // 0x14281af37: mov rcx, rdi
    rcx = v5015;

    // 0x14281af3e: mov r8, rdi
    r8 = v5015;

    // 0x14281af63: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2796;

    // 0x14281af6e: lea rsi, [rbx + r11]
    rsi = v4856;

    // 0x14281af83: imul r8, rdi
    r8 = v5099;

    // 0x14281af8a: or rcx, rdx
    rcx = v4997;

    // 0x14281af9a: mov r10, r9
    r10 = v4886;

    // 0x14281af9d: mov r12, r9
    r12 = v4886;

    // 0x14281afa0: xor r10, rdi
    r10 = v5136;

    // 0x14281afa7: mov rcx, r10
    rcx = v5149;

    // 0x14281afae: mov r15, r10
    r15 = v5149;

    // 0x14281afc2: mov r14, r13
    r14 = v4515;

    // 0x14281afdd: mov r9, rdx
    r9 = v5224;

    // 0x14281afea: mov r15, r12
    r15 = v5140;

    // 0x14281afed: xor r15, rdx
    r15 = v5228;

    // 0x14281aff4: mov rcx, r15
    rcx = v5239;

    // 0x14281affb: mov r10, r15
    r10 = v5239;

    // 0x14281b002: shr r10, cl
    r10 = v5254;

    // 0x14281b021: mov rax, r10
    rax = v5299;

    // 0x14281b027: sub rax, r11
    rax = v5319;

    // 0x14281b044: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3004;

    // 0x14281b04b: mov rax, r9
    rax = v5355;

    // 0x14281b04e: xor rax, r15
    rax = t1;

    // 0x14281b051: imul rax, r15
    rax = t2;

    // 0x14281b055: mov rcx, rax
    rcx = v5366;

    // 0x14281b058: shr rcx, 0x3c
    rcx = t3;

    // 0x14281b05c: mov rdi, rax
    rdi = v5366;

    // 0x14281b05f: shr rdi, 0x20
    rdi = t4;

    // 0x14281b063: shr rdi, cl
    rdi = t5;

    // 0x14281b066: xor rdi, rax
    rdi = t6;

    // 0x14281b073: mov r13, r9
    r13 = v5355;

    // 0x14281b076: xor r13, r12
    r13 = t7;

    // 0x14281b079: imul r13, r12
    r13 = t8;

    // 0x14281b07d: mov rcx, r13
    rcx = v5413;

    // 0x14281b080: shr rcx, 0x3c
    rcx = t9;

    // 0x14281b084: mov rax, r13
    rax = v5413;

    // 0x14281b087: shr rax, 0x20
    rax = t10;

    // 0x14281b08b: shr rax, cl
    rax = t11;

    // 0x14281b08e: imul rdi, r15
    rdi = t12;

    // 0x14281b092: xor rax, r13
    rax = t13;

    // 0x14281b095: imul rax, r12
    rax = t14;

    // 0x14281b099: xor rdi, rax
    rdi = t15;

    // 0x14281b0a6: mov r12, r9
    r12 = v5355;

    // 0x14281b0a9: xor r12, r15
    r12 = t16;

    // 0x14281b0ac: imul r12, r15
    r12 = t17;

    // 0x14281b0b0: mov rcx, r12
    rcx = v5475;

    // 0x14281b0b3: shr rcx, 0x3c
    rcx = t18;

    // 0x14281b0b7: mov r13, r12
    r13 = v5475;

    // 0x14281b0ba: shr r13, 0x20
    r13 = t19;

    // 0x14281b0be: shr r13, cl
    r13 = t20;

    // 0x14281b0cb: xor rcx, rdi
    rcx = t21;

    // 0x14281b0ce: xor r13, r12
    r13 = t22;

    // 0x14281b0d1: imul r13, r15
    r13 = t23;

    // 0x14281b0d5: xor r13, rax
    r13 = t24;

    // 0x14281b0e2: xor rdi, r13
    rdi = t25;

    // 0x14281b0e5: or rdi, rcx
    rdi = t26;

    // 0x14281b0f2: mov r12, r9
    r12 = v5355;

    // 0x14281b0f5: xor r12, r15
    r12 = t27;

    // 0x14281b0f8: imul r12, r15
    r12 = t28;

    // 0x14281b0fc: mov rcx, r12
    rcx = v5558;

    // 0x14281b0ff: shr rcx, 0x3c
    rcx = t29;

    // 0x14281b103: mov r13, r12
    r13 = v5558;

    // 0x14281b106: shr r13, 0x20
    r13 = t30;

    // 0x14281b10a: shr r13, cl
    r13 = t31;

    // 0x14281b10d: xor r13, r12
    r13 = t32;

    // 0x14281b110: imul r13, r15
    r13 = t33;

    // 0x14281b114: xor r13, rax
    r13 = t34;

    // 0x14281b121: xor rcx, r13
    rcx = t35;

    // 0x14281b124: mov r10, qword ptr [rbp - 0x48]
    r10 = v5270;

    // 0x14281b128: imul rdx, r10
    rdx = v5345;

    // 0x14281b12f: or rcx, rdi
    rcx = t36;

    // 0x14281b137: sete cl
    rcx = t37;

    // 0x14281b13a: and ecx, r14d
    rcx = t38;

    // 0x14281b13d: mov rdi, rcx
    rdi = v5640;

    // 0x14281b14a: mov r13, r9
    r13 = v5355;

    // 0x14281b14d: xor r13, r12
    r13 = t39;

    // 0x14281b150: imul r13, r12
    r13 = t40;

    // 0x14281b154: mov rcx, r13
    rcx = v5660;

    // 0x14281b157: shr rcx, 0x3c
    rcx = t41;

    // 0x14281b15b: mov r15, r13
    r15 = v5660;

    // 0x14281b15e: shr r15, 0x20
    r15 = t42;

    // 0x14281b162: shr r15, cl
    r15 = t43;

    // 0x14281b165: xor r15, r13
    r15 = t44;

    // 0x14281b168: imul r15, r12
    r15 = t45;

    // 0x14281b16c: xor r15, rax
    r15 = t46;

    // 0x14281b16f: mov rax, r15
    rax = v5700;

    // 0x14281b172: sub rax, rbx
    rax = t47;

    // 0x14281b175: sub rax, r11
    rax = v5709;

    // 0x14281b178: sub rax, r8
    rax = t48;

    // 0x14281b17b: sub rax, rdx
    rax = t49;

    // 0x14281b188: add rcx, rax
    rcx = t50;

    // 0x14281b192: imul rcx, rdi
    rcx = t51;

    // 0x14281b196: add rcx, rsi
    rcx = t52;

    // 0x14281b199: mov r12, rcx
    r12 = v5766;

    // 0x14281b1a0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2796;

    // 0x14281b1ad: mov r14, qword ptr [rbp - 0x80]
    r14 = v4071;

    // 0x14281b1b1: mov rax, r14
    rax = v5808;

    // 0x14281b1c5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2978;

    // 0x14281b1cc: sub rax, rdx
    rax = t53;

    // 0x14281b1cf: imul rax, qword ptr [rbp - 0x60]
    rax = v5827;

    // 0x14281b1d4: sub rcx, rdx
    rcx = t53;

    // 0x14281b1d7: sub rcx, rax
    rcx = t54;

    // 0x14281b1df: add rcx, rax
    rcx = v5835;

    // 0x14281b1e2: add rdx, rcx
    rdx = t55;

    // 0x14281b1e5: mov r13, r10
    r13 = v5614;

    // 0x14281b1e8: or r13, rdi
    r13 = t56;

    // 0x14281b1ef: or r13, qword ptr [rbp - 0x20]
    r13 = t57;

    // 0x14281b1f3: neg rcx
    rcx = t58;

    // 0x14281b1f6: imul rcx, r13
    rcx = t59;

    // 0x14281b1fa: add rcx, rdx
    rcx = t60;

    // 0x14281b1fd: mov r10, qword ptr [rbp - 0x98]
    r10 = v4648;

    // 0x14281b207: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4752;

    // 0x14281b211: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4550;

    // 0x14281b21e: mov rax, qword ptr [rbp - 0xf0]
    rax = v2991;

    // 0x14281b225: sub rax, r9
    rax = t61;

    // 0x14281b228: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3436;

    // 0x14281b22f: or rdx, qword ptr [rbp - 0xe0]
    rdx = v3356;

    // 0x14281b239: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3980;

    // 0x14281b24e: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2673;

    // 0x14281b25c: setne cl
    rcx = t62;

    // 0x14281b25f: and cl, dl
    rcx = t63;

    // 0x14281b26c: or r8, r13
    r8 = v5895;

    // 0x14281b26f: imul rax, r8
    rax = t64;

    // 0x14281b273: add rax, r9
    rax = t65;

    // 0x14281b284: mov rax, qword ptr [rbp - 0x28]
    rax = v2831;

    // 0x14281b288: mov r9, rax
    r9 = v6059;

    // 0x14281b292: mov rcx, r9
    rcx = v6070;

    // 0x14281b299: mov rsi, r9
    rsi = v6070;

    // 0x14281b2b7: mov rcx, rax
    rcx = v6115;

    // 0x14281b2be: mov r12, rax
    r12 = v6115;

    // 0x14281b2ed: mov r9, qword ptr [rbp - 0x100]
    r9 = v2792;

    // 0x14281b30d: mov rax, qword ptr [rbp - 0x30]
    rax = v3458;

    // 0x14281b311: mov r12, qword ptr [rbp - 0x40]
    r12 = v4769;

    // 0x14281b315: or rax, r12
    rax = v6205;

    // 0x14281b322: sub rcx, rdx
    rcx = v6216;

    // 0x14281b328: imul rsi, rax
    rsi = v6226;

    // 0x14281b32c: add rdx, r9
    rdx = v6177;

    // 0x14281b342: imul rcx, r13
    rcx = t66;

    // 0x14281b346: add rsi, rcx
    rsi = t67;

    // 0x14281b34d: or r10, rdi
    r10 = v5922;

    // 0x14281b353: or r10, r13
    r10 = t68;

    // 0x14281b360: imul rcx, r10
    rcx = t69;

    // 0x14281b36e: add rdx, rcx
    rdx = t70;

    // 0x14281b371: imul rdx, qword ptr [rbp - 0x68]
    rdx = t71;

    // 0x14281b37d: mov rdi, r14
    rdi = v5808;

    // 0x14281b380: mov rcx, r14
    rcx = v5808;

    // 0x14281b383: mov r11, qword ptr [rbp - 0x108]
    r11 = v3069;

    // 0x14281b38a: or rcx, r11
    rcx = v6351;

    // 0x14281b38d: lea rdx, [r14 + r11]
    rdx = v6351;

    // 0x14281b391: mov rsi, rdx
    rsi = v6360;

    // 0x14281b397: mov rcx, r11
    rcx = v6351;

    // 0x14281b3a4: and rcx, rax
    rcx = t72;

    // 0x14281b3a7: and rsi, rax
    rsi = t73;

    // 0x14281b3ae: shr r11, 0x22
    r11 = t74;

    // 0x14281b3b5: or r9d, r11d
    r9 = t75;

    // 0x14281b3bb: adc edi, r11d
    rdi = t76;

    // 0x14281b3c4: sbb edi, r9d
    rdi = t77;

    // 0x14281b3c7: shl rdi, 0x22
    rdi = t78;

    // 0x14281b3cb: or rdi, rdx
    rdi = v6455;

    // 0x14281b3ce: mov r14, rdi
    r14 = v6462;

    // 0x14281b3db: imul rcx, rdi
    rcx = t79;

    // 0x14281b3df: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3043;

    // 0x14281b3e6: sub r14, rdx
    r14 = t80;

    // 0x14281b3e9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4033;

    // 0x14281b3ed: imul r14, rsi
    r14 = v6479;

    // 0x14281b3f1: sub rcx, rdx
    rcx = t81;

    // 0x14281b3f4: sub rcx, r14
    rcx = t82;

    // 0x14281b3fb: mov rax, r12
    rax = v6207;

    // 0x14281b3fe: add rcx, r14
    rcx = v6489;

    // 0x14281b401: add rdx, rcx
    rdx = t83;

    // 0x14281b404: neg rcx
    rcx = t84;

    // 0x14281b407: imul rcx, r13
    rcx = t85;

    // 0x14281b40b: add rcx, rdx
    rcx = t86;

    // 0x14281b41f: imul rcx, rsi
    rcx = v6562;

    // 0x14281b42d: imul rdx, rsi
    rdx = v6568;

    // 0x14281b431: mov r11, qword ptr [rbp - 0x118]
    r11 = v2794;

    // 0x14281b45b: add r9, r11
    r9 = v6574;

    // 0x14281b46c: add rsi, r12
    rsi = v6595;

    // 0x14281b46f: sub r12, r11
    r12 = v6595;

    // 0x14281b472: mov r13, rax
    r13 = v6513;

    // 0x14281b479: add r9, rsi
    r9 = v6631;

    // 0x14281b47c: mov r14, r9
    r14 = v6635;

    // 0x14281b489: mov rax, qword ptr [rbp - 0x50]
    rax = v4177;

    // 0x14281b491: add r9, r12
    r9 = v6621;

    // 0x14281b494: sub r9, rsi
    r9 = v6653;

    // 0x14281b4a5: add r11, r12
    r11 = v6621;

    // 0x14281b4a8: sub r11, rsi
    r11 = v6675;

    // 0x14281b4ab: add r12, rax
    r12 = v6647;

    // 0x14281b4ae: sub r12, rsi
    r12 = v6691;

    // 0x14281b4b1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5077;

    // 0x14281b4b9: add r14, r9
    r14 = v6709;

    // 0x14281b4bc: sub r11, r9
    r11 = v6683;

    // 0x14281b4bf: sub r12, r9
    r12 = v6699;

    // 0x14281b4c2: mov r10, qword ptr [rbp - 0x48]
    r10 = v5270;

    // 0x14281b4ca: add r14, r11
    r14 = v6739;

    // 0x14281b4cd: sub r12, r11
    r12 = v6729;

    // 0x14281b4d0: mov r11, qword ptr [rbp - 0x88]
    r11 = v5647;

    // 0x14281b4db: add r12, r14
    r12 = v6743;

    // 0x14281b4f3: or rsi, qword ptr [rbp - 0x130]
    rsi = v2882;

    // 0x14281b4fa: mov r14, qword ptr [rbp - 0x18]
    r14 = v5877;

    // 0x14281b4fe: or rsi, r14
    rsi = v6804;

    // 0x14281b50b: imul r9, rsi
    r9 = t87;

    // 0x14281b519: add rsi, r9
    rsi = t88;

    // 0x14281b51c: imul rsi, qword ptr [rbp - 0x128]
    rsi = t89;

    // 0x14281b52b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3082;

    // 0x14281b532: sub rsi, rax
    rsi = v6844;

    // 0x14281b535: imul rsi, r8
    rsi = t90;

    // 0x14281b539: add rsi, rax
    rsi = v6854;

    // 0x14281b562: sub r8, rsi
    r8 = v6891;

    // 0x14281b565: mov rax, rdi
    rax = v6707;

    // 0x14281b568: imul r8, rdi
    r8 = v6893;

    // 0x14281b56c: add r8, rsi
    r8 = v6903;

    // 0x14281b56f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5299;

    // 0x14281b586: imul rsi, r10
    rsi = v6927;

    // 0x14281b58a: sub r15, r8
    r15 = t91;

    // 0x14281b58d: sub r15, rsi
    r15 = t92;

    // 0x14281b59a: add r9, r15
    r9 = t93;

    // 0x14281b59d: imul r9, r11
    r9 = t94;

    // 0x14281b5b5: add rsi, r9
    rsi = t95;

    // 0x14281b5d0: sub rdx, rsi
    rdx = v6570;

    // 0x14281b5e0: imul rdi, rax
    rdi = v7038;

    // 0x14281b5f4: imul r8, r14
    r8 = t96;

    // 0x14281b5fc: add rcx, rsi
    rcx = v7072;

    // 0x14281b602: add rcx, r8
    rcx = t97;

    // 0x14281b60f: add rax, rcx
    rax = t98;

    // 0x14281b612: add rax, qword ptr [rbp - 0x10]
    rax = t99;

    // 0x14281b616: mov r12, rbx
    r12 = v5983;

    // 0x14281b620: pop rbp
    rbp = v2057;

    // 0x141c96abf: mov rbp, rsp
    rbp = v7137;

    // 0x141c96ac9: mov rax, qword ptr [r12 + 0xa8]
    rax = v6332;

    // 0x141c96ad1: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141c96ad9: mov r11, qword ptr [r12 + 0x198]
    r11 = v6995;

    // 0x141c96aeb: xor r10, r11
    r10 = t100;

    // 0x141c96afd: seta dl
    rdx = t101;

    // 0x141c96b00: mov r9, rdx
    r9 = v7191;

    // 0x141c96b0a: mov rcx, rsi
    rcx = v7195;

    // 0x141c96b10: mov rdx, rcx
    rdx = v7199;

    // 0x141c96b13: sub rdx, r10
    rdx = t102;

    // 0x141c96b20: add rdi, rdx
    rdi = t103;

    // 0x141c96b23: imul rdi, r9
    rdi = t104;

    // 0x141c96b27: mov r15, r9
    r15 = v7193;

    // 0x141c96b2a: add r10, r8
    r10 = t105;

    // 0x141c96b2d: mov r9, r8
    r9 = v7161;

    // 0x141c96b30: add r10, rdi
    r10 = t106;

    // 0x141c96b41: xor rdx, r11
    rdx = t107;

    // 0x141c96b44: add rdx, rax
    rdx = t108;

    // 0x141c96b47: sub rsi, rdx
    rsi = t109;

    // 0x141c96b54: add rdi, rsi
    rdi = t110;

    // 0x141c96b67: seta r8b
    r8 = t111;

    // 0x141c96b7b: seta r10b
    r10 = t112;

    // 0x141c96b7f: mov r14, r10
    r14 = v7333;

    // 0x141c96b8f: setb bl
    rbx = t113;

    // 0x141c96b92: or bl, r8b
    rbx = t114;

    // 0x141c96b95: mov r10, r8
    r10 = v7314;

    // 0x141c96b98: movzx esi, bl
    rsi = t115;

    // 0x141c96b9b: imul rsi, rdi
    rsi = t116;

    // 0x141c96bad: add rsi, rdx
    rsi = t117;

    // 0x141c96bc1: xor rdx, r11
    rdx = t118;

    // 0x141c96bce: add rsi, rdx
    rsi = t119;

    // 0x141c96be2: xor rbx, r11
    rbx = t120;

    // 0x141c96be5: mov rsi, rcx
    rsi = v7199;

    // 0x141c96be8: sub rsi, rbx
    rsi = t121;

    // 0x141c96bf5: add rdx, rsi
    rdx = t122;

    // 0x141c96bf8: mov rsi, rdx
    rsi = v7449;

    // 0x141c96bfb: imul rsi, r15
    rsi = t123;

    // 0x141c96c09: xor rdi, r11
    rdi = t124;

    // 0x141c96c0c: sub rdi, rbx
    rdi = t125;

    // 0x141c96c0f: sub rdi, rsi
    rdi = t126;

    // 0x141c96c1c: add r8, rdi
    r8 = t127;

    // 0x141c96c1f: sub rdx, rsi
    rdx = t128;

    // 0x141c96c29: add rbx, r9
    rbx = t129;

    // 0x141c96c2c: add rbx, rsi
    rbx = t130;

    // 0x141c96c2f: imul r8, r14
    r8 = t131;

    // 0x141c96c33: sub rdx, r8
    rdx = t132;

    // 0x141c96c36: add rbx, r8
    rbx = t133;

    // 0x141c96c39: mov r8, r10
    r8 = v7356;

    // 0x141c96c3c: imul rdx, r10
    rdx = t134;

    // 0x141c96c40: add rbx, rdx
    rbx = t135;

    // 0x141c96c51: xor r10, r11
    r10 = t136;

    // 0x141c96c54: sub rcx, r10
    rcx = t137;

    // 0x141c96c61: add rdx, rcx
    rdx = t138;

    // 0x141c96c64: mov rcx, rdx
    rcx = v7597;

    // 0x141c96c67: imul rcx, r15
    rcx = t139;

    // 0x141c96c75: xor rsi, r11
    rsi = t140;

    // 0x141c96c78: sub rsi, r10
    rsi = t141;

    // 0x141c96c7b: sub rsi, rcx
    rsi = t142;

    // 0x141c96c88: add rdi, rsi
    rdi = t143;

    // 0x141c96c8b: sub rdx, rcx
    rdx = t144;

    // 0x141c96c8e: mov rsi, r10
    rsi = v7580;

    // 0x141c96c91: add rsi, r9
    rsi = t145;

    // 0x141c96c94: add rsi, rcx
    rsi = t146;

    // 0x141c96c9b: imul rdi, r14
    rdi = t147;

    // 0x141c96c9f: sub rdx, rdi
    rdx = t148;

    // 0x141c96ca2: add rsi, rdi
    rsi = t149;

    // 0x141c96ca5: imul rdx, r8
    rdx = t150;

    // 0x141c96cad: add rsi, rdx
    rsi = t151;

    // 0x141c96cc1: xor rcx, r11
    rcx = t152;

    // 0x141c96cce: xor rdx, r11
    rdx = t153;

    // 0x141c96cd1: sub rdx, rcx
    rdx = t154;

    // 0x141c96cde: add rdi, rdx
    rdi = t155;

    // 0x141c96ce1: imul rdi, r15
    rdi = t156;

    // 0x141c96ce5: mov r13, r15
    r13 = v7231;

    // 0x141c96cec: add rdi, rcx
    rdi = t157;

    // 0x141c96cf9: xor rcx, r11
    rcx = t158;

    // 0x141c96cfc: sub rcx, rdi
    rcx = t159;

    // 0x141c96d09: add rdx, rcx
    rdx = t160;

    // 0x141c96d0c: imul rdx, r14
    rdx = t161;

    // 0x141c96d1a: xor rcx, r11
    rcx = t162;

    // 0x141c96d1d: sub rcx, rdi
    rcx = t163;

    // 0x141c96d20: sub rcx, rdx
    rcx = t164;

    // 0x141c96d2d: add rsi, rcx
    rsi = t165;

    // 0x141c96d30: add rdi, rax
    rdi = t166;

    // 0x141c96d33: add rdi, rdx
    rdi = t167;

    // 0x141c96d36: imul rsi, r8
    rsi = t168;

    // 0x141c96d3a: add rdi, rsi
    rdi = t169;

    // 0x141c96d44: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141c96d4c: mov rax, rdi
    rax = v7903;

    // 0x141c96d4f: shr rax, 0x25
    rax = t170;

    // 0x141c96d53: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6765;

    // 0x141c96d5f: mov rsi, rcx
    rsi = v7914;

    // 0x141c96d62: mov r14, rcx
    r14 = v7914;

    // 0x141c96d6d: add rsi, rax
    rsi = v7916;

    // 0x141c96d7a: xor rcx, r11
    rcx = t171;

    // 0x141c96d7d: mov rbx, r11
    rbx = v7163;

    // 0x141c96d84: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x141c96d93: mov r8, r15
    r8 = v7965;

    // 0x141c96d96: and r8, r10
    r8 = t172;

    // 0x141c96da3: mov rax, rdi
    rax = v7903;

    // 0x141c96da6: and rax, rdx
    rax = t173;

    // 0x141c96daf: mov r9, rsi
    r9 = v7935;

    // 0x141c96dba: add rsi, rax
    rsi = v7996;

    // 0x141c96dc0: mov r11, rsi
    r11 = v8017;

    // 0x141c96dc6: add r11, r11
    r11 = v8035;

    // 0x141c96dc9: lea rax, [rsi + r15]
    rax = v7965;

    // 0x141c96dcd: mov rdx, rax
    rdx = v8050;

    // 0x141c96dd0: sub rax, r11
    rax = v8050;

    // 0x141c96dd7: mov r11, rsi
    r11 = v8017;

    // 0x141c96de1: mov r9, r15
    r9 = v7965;

    // 0x141c96de4: shr r9, 0x26
    r9 = t174;

    // 0x141c96def: and rdx, r10
    rdx = t175;

    // 0x141c96df2: mov r9, r15
    r9 = v7965;

    // 0x141c96df5: shr r9, 0x27
    r9 = t176;

    // 0x141c96dfc: adc r11d, r9d
    r11 = t177;

    // 0x141c96dff: and rax, r10
    rax = t178;

    // 0x141c96e05: sbb r11d, esi
    r11 = t177;

    // 0x141c96e08: shl r11, 0x27
    r11 = t179;

    // 0x141c96e0c: or r11, rax
    r11 = t180;

    // 0x141c96e20: xor rax, rbx
    rax = t181;

    // 0x141c96e23: sub rax, rcx
    rax = t182;

    // 0x141c96e26: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7241;

    // 0x141c96e2d: add rdx, rcx
    rdx = t183;

    // 0x141c96e41: sub rcx, rdx
    rcx = t184;

    // 0x141c96e48: add rcx, r11
    rcx = t185;

    // 0x141c96e4b: imul rcx, r13
    rcx = t186;

    // 0x141c96e53: sub rax, rcx
    rax = t187;

    // 0x141c96e60: add rcx, rax
    rcx = t188;

    // 0x141c96e63: mov r10, rcx
    r10 = v8281;

    // 0x141c96e6b: mov r11, rdi
    r11 = v7903;

    // 0x141c96e72: mov rbx, rdi
    rbx = v7903;

    // 0x141c96e75: and rbx, rax
    rbx = t189;

    // 0x141c96e78: mov rcx, r14
    rcx = v7922;

    // 0x141c96e82: mov rdi, r14
    rdi = v7922;

    // 0x141c96e88: shr r11, 0x16
    r11 = t190;

    // 0x141c96e8c: and r11, rax
    r11 = t191;

    // 0x141c96e9d: mov rax, rbx
    rax = v8308;

    // 0x141c96ea8: mov r9, r11
    r9 = v8344;

    // 0x141c96eaf: mov rdx, r9
    rdx = v8395;

    // 0x141c96eb6: mov r8, rbx
    r8 = v8308;

    // 0x141c96ebd: mov rsi, r8
    rsi = v8410;

    // 0x141c96ec4: add rsi, rax
    rsi = v8378;

    // 0x141c96ec7: mov rax, rsi
    rax = v8423;

    // 0x141c96eca: add rsi, rdx
    rsi = v8401;

    // 0x141c96ee4: lea r14d, [rsi + r15]
    r14 = t192;

    // 0x141c96ef1: mov eax, r14d
    rax = t192;

    // 0x141c96ef4: sub r14d, esi
    r14 = t192;

    // 0x141c96ef7: imul r10, qword ptr [rbp - 0x18]
    r10 = t193;

    // 0x141c96f06: mov edx, r15d
    rdx = t194;

    // 0x141c96f09: and edx, r10d
    rdx = t195;

    // 0x141c96f0c: and eax, r10d
    rax = t196;

    // 0x141c96f0f: and r14d, r10d
    r14 = t197;

    // 0x141c96f12: mov rsi, r15
    rsi = v7965;

    // 0x141c96f15: shr rsi, 0x1e
    rsi = t198;

    // 0x141c96f19: mov r12d, esi
    r12 = t199;

    // 0x141c96f1c: and r12d, r10d
    r12 = t200;

    // 0x141c96f2c: add esi, r15d
    rsi = t201;

    // 0x141c96f3b: mov rax, qword ptr [rbp - 8]
    rax = v7903;

    // 0x141c96f3f: shr rax, 0x2c
    rax = t202;

    // 0x141c96f4a: mov rax, qword ptr [rbp - 0xb8]
    rax = v7922;

    // 0x141c96f58: mov rbx, r13
    rbx = v8461;

    // 0x141c96f69: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8443;

    // 0x141c96f78: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7122;

    // 0x141c96f7f: mov r12, qword ptr [rcx]
    r12 = v5774;

    // 0x141c96f89: mov r12, qword ptr [rcx + 8]
    r12 = v5914;

    // 0x141c96f91: mov r12, qword ptr [rcx + 0x30]
    r12 = v6038;

    // 0x141c96f9c: mov r12, qword ptr [rcx + 0x88]
    r12 = v2058;

    // 0x141c96fa7: mov r12, qword ptr [rcx + 0xe8]
    r12 = v6543;

    // 0x141c96fb2: mov r12, qword ptr [rcx + 0x150]
    r12 = v6829;

    // 0x141c96fc0: mov r12, qword ptr [rcx + 0x158]
    r12 = v2059;

    // 0x141c96fce: mov r12, qword ptr [rcx + 0x170]
    r12 = v6858;

    // 0x141c96fe6: mov r12, qword ptr [rbp - 0x30]
    r12 = v7243;

    // 0x141c96fea: mov rcx, qword ptr [rcx + r12]
    rcx = v3069;

    // 0x141c97007: mov rax, qword ptr [rbp - 0xe0]
    rax = v7379;

    // 0x141c9700e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7362;

    // 0x141c97012: mov r8, qword ptr [rbp - 0x98]
    r8 = v7409;

    // 0x141c97030: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7965;

    // 0x141c97034: mov rax, rcx
    rax = v8931;

    // 0x141c97037: shr rax, 0x1d
    rax = t203;

    // 0x141c97041: mov eax, esi
    rax = t201;

    // 0x141c97043: sub eax, r13d
    rax = t201;

    // 0x141c97046: add eax, ebx
    rax = t201;

    // 0x141c97048: mov r9d, eax
    r9 = t201;

    // 0x141c9704b: shl rax, 0x1e
    rax = t204;

    // 0x141c9704f: or r14, rax
    r14 = t205;

    // 0x141c97052: mov rax, rcx
    rax = v8931;

    // 0x141c97055: shr rax, 0x3b
    rax = t206;

    // 0x141c97059: mov r10, rax
    r10 = v8993;

    // 0x141c97069: and r9d, edi
    r9 = t207;

    // 0x141c9706c: add esi, ebx
    rsi = t201;

    // 0x141c9706e: and esi, edi
    rsi = t208;

    // 0x141c97070: shr rcx, 0x3c
    rcx = t209;

    // 0x141c970a0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7559;

    // 0x141c970bb: add al, cl
    rax = t210;

    // 0x141c970bd: add al, r15b
    rax = t210;

    // 0x141c970c0: sub al, dl
    rax = t210;

    // 0x141c970cc: and rcx, r14
    rcx = t211;

    // 0x141c970cf: movzx eax, al
    rax = t212;

    // 0x141c970d2: shl rax, 0x3c
    rax = t213;

    // 0x141c970d6: or rcx, rax
    rcx = t214;

    // 0x141c970e0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8229;

    // 0x141c970e4: mov rax, qword ptr [rbp - 0x60]
    rax = v8256;

    // 0x141c970e8: sub rdx, rax
    rdx = t215;

    // 0x141c970eb: add rax, qword ptr [rbp - 0x90]
    rax = t216;

    // 0x141c970f2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8507;

    // 0x141c970f6: sub rdx, rsi
    rdx = t217;

    // 0x141c970f9: add rax, rsi
    rax = t218;

    // 0x141c970fc: mov rsi, rax
    rsi = v9238;

    // 0x141c97109: add rax, rsi
    rax = t219;

    // 0x141c9710c: add rdx, rcx
    rdx = t220;

    // 0x141c9710f: imul rdx, qword ptr [rbp - 0x10]
    rdx = t221;

    // 0x141c97114: add rax, rdx
    rax = t222;

    // 0x141c97125: mov rsi, r12
    rsi = v9113;

    // 0x141c97128: xor rsi, rax
    rsi = v9289;

    // 0x141c9712f: mov rcx, rsi
    rcx = v9300;

    // 0x141c97136: mov rdx, rsi
    rdx = v9300;

    // 0x141c9714d: mov r8, r12
    r8 = v9113;

    // 0x141c97150: xor r8, rdi
    r8 = v9336;

    // 0x141c97157: mov rcx, r8
    rcx = v9347;

    // 0x141c9715e: mov rsi, r8
    rsi = v9347;

    // 0x141c97180: mov r8, r12
    r8 = v9113;

    // 0x141c97183: xor r8, rdi
    r8 = v9398;

    // 0x141c9718a: mov rcx, r8
    rcx = v9409;

    // 0x141c97191: mov r9, r8
    r9 = v9409;

    // 0x141c971c9: mov r8, r12
    r8 = v9113;

    // 0x141c971cc: xor r8, rsi
    r8 = v9475;

    // 0x141c971d3: mov rcx, r8
    rcx = v9486;

    // 0x141c971da: mov r9, r8
    r9 = v9486;

    // 0x141c9720e: mov r8, r12
    r8 = v9113;

    // 0x141c97211: xor r8, rdi
    r8 = v9558;

    // 0x141c97218: mov rcx, r8
    rcx = v9569;

    // 0x141c9721f: mov r9, r8
    r9 = v9569;

    // 0x141c9724a: mov rbx, rcx
    rbx = v9630;

    // 0x141c9725b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8784;

    // 0x141c97262: mov rdx, r10
    rdx = v9652;

    // 0x141c97265: xor rdx, rdi
    rdx = t223;

    // 0x141c97268: imul rdx, rdi
    rdx = t224;

    // 0x141c9726c: mov rcx, rdx
    rcx = v9663;

    // 0x141c9726f: shr rcx, 0x3c
    rcx = t225;

    // 0x141c97273: mov rsi, rdx
    rsi = v9663;

    // 0x141c97276: shr rsi, 0x20
    rsi = t226;

    // 0x141c9727a: shr rsi, cl
    rsi = t227;

    // 0x141c9727d: xor rsi, rdx
    rsi = t228;

    // 0x141c9728a: mov r9, r10
    r9 = v9652;

    // 0x141c9728d: xor r9, r8
    r9 = t229;

    // 0x141c97290: imul r9, r8
    r9 = t230;

    // 0x141c97294: mov rcx, r9
    rcx = v9710;

    // 0x141c97297: shr rcx, 0x3c
    rcx = t231;

    // 0x141c9729b: mov rdx, r9
    rdx = v9710;

    // 0x141c9729e: shr rdx, 0x20
    rdx = t232;

    // 0x141c972a2: shr rdx, cl
    rdx = t233;

    // 0x141c972a5: imul rsi, rdi
    rsi = t234;

    // 0x141c972a9: xor rdx, r9
    rdx = t235;

    // 0x141c972ac: imul rdx, r8
    rdx = t236;

    // 0x141c972b0: xor rsi, rdx
    rsi = t237;

    // 0x141c972bd: mov r8, r10
    r8 = v9652;

    // 0x141c972c0: mov r11, r10
    r11 = v9652;

    // 0x141c972c3: xor r8, rdi
    r8 = t238;

    // 0x141c972c6: imul r8, rdi
    r8 = t239;

    // 0x141c972ca: mov rcx, r8
    rcx = v9774;

    // 0x141c972cd: shr rcx, 0x3c
    rcx = t240;

    // 0x141c972d1: mov r9, r8
    r9 = v9774;

    // 0x141c972d4: shr r9, 0x20
    r9 = t241;

    // 0x141c972d8: shr r9, cl
    r9 = t242;

    // 0x141c972e5: xor rcx, rsi
    rcx = t243;

    // 0x141c972e8: xor r9, r8
    r9 = t244;

    // 0x141c972eb: imul r9, rdi
    r9 = t245;

    // 0x141c972ef: xor r9, rdx
    r9 = t246;

    // 0x141c972fc: xor rdi, r9
    rdi = t247;

    // 0x141c97303: mov r13, qword ptr [rbp - 0x68]
    r13 = v7163;

    // 0x141c97307: mov r8d, r13d
    r8 = t248;

    // 0x141c9730a: mov r10, qword ptr [rbp - 0x40]
    r10 = v7231;

    // 0x141c9730e: and r8d, r10d
    r8 = t249;

    // 0x141c9731f: sub rsi, rax
    rsi = v9869;

    // 0x141c97322: imul rsi, r8
    rsi = t250;

    // 0x141c97326: or rdi, rcx
    rdi = t251;

    // 0x141c97329: sete bl
    rbx = t252;

    // 0x141c97336: mov r8, r11
    r8 = v9765;

    // 0x141c97339: mov r14, r11
    r14 = v9765;

    // 0x141c9733c: xor r8, rdi
    r8 = t253;

    // 0x141c9733f: imul r8, rdi
    r8 = t254;

    // 0x141c97343: mov rcx, r8
    rcx = v9905;

    // 0x141c97346: shr rcx, 0x3c
    rcx = t255;

    // 0x141c9734a: mov r9, r8
    r9 = v9905;

    // 0x141c9734d: shr r9, 0x20
    r9 = t256;

    // 0x141c97351: shr r9, cl
    r9 = t257;

    // 0x141c97354: xor r9, r8
    r9 = t258;

    // 0x141c97357: imul r9, rdi
    r9 = t259;

    // 0x141c9735b: mov r8, r10
    r8 = v9848;

    // 0x141c9735e: and r8b, bl
    r8 = t260;

    // 0x141c97361: xor r9, rdx
    r9 = t261;

    // 0x141c97373: sete dil
    rdi = t262;

    // 0x141c97377: mov r11, rdi
    r11 = v9978;

    // 0x141c9737a: movzx edi, r8b
    rdi = t263;

    // 0x141c97388: mov r9, r14
    r9 = v9896;

    // 0x141c9738b: xor r9, r8
    r9 = t264;

    // 0x141c9738e: imul r9, r8
    r9 = t265;

    // 0x141c97392: mov rcx, r9
    rcx = v9997;

    // 0x141c97395: shr rcx, 0x3c
    rcx = t266;

    // 0x141c97399: mov r10, r9
    r10 = v9997;

    // 0x141c9739c: shr r10, 0x20
    r10 = t267;

    // 0x141c973a0: shr r10, cl
    r10 = t268;

    // 0x141c973a3: and r11d, edi
    r11 = t269;

    // 0x141c973aa: xor r10, r9
    r10 = t270;

    // 0x141c973ad: imul r10, r8
    r10 = t271;

    // 0x141c973b1: xor r10, rdx
    r10 = t272;

    // 0x141c973bb: add rsi, rax
    rsi = v9879;

    // 0x141c973be: mov rcx, r10
    rcx = v10056;

    // 0x141c973c1: sub rcx, rsi
    rcx = t273;

    // 0x141c973ce: add r15, rcx
    r15 = t274;

    // 0x141c973d1: imul r15, r11
    r15 = t275;

    // 0x141c973d5: add r15, rsi
    r15 = t276;

    // 0x141c973e2: mov rdx, r12
    rdx = v9113;

    // 0x141c973e5: xor rdx, rdi
    rdx = v10114;

    // 0x141c973ec: mov rcx, rdx
    rcx = v10125;

    // 0x141c973f3: mov rsi, rdx
    rsi = v10125;

    // 0x141c9740a: mov r9, r12
    r9 = v9113;

    // 0x141c9740d: xor r9, r8
    r9 = v10161;

    // 0x141c97414: mov rcx, r9
    rcx = v10172;

    // 0x141c9741b: mov rdx, r9
    rdx = v10172;

    // 0x141c9743d: mov r8, r12
    r8 = v9113;

    // 0x141c97440: xor r8, rdi
    r8 = v10223;

    // 0x141c97447: mov rcx, r8
    rcx = v10234;

    // 0x141c9744e: mov r9, r8
    r9 = v10234;

    // 0x141c9747c: mov ebx, r13d
    rbx = t277;

    // 0x141c9747f: mov r8, qword ptr [rbp - 0x18]
    r8 = v7335;

    // 0x141c97483: and bl, r8b
    rbx = t278;

    // 0x141c97490: sub rsi, r15
    rsi = t279;

    // 0x141c97493: movzx r9d, bl
    r9 = t280;

    // 0x141c9749b: imul rsi, r9
    rsi = t281;

    // 0x141c974a2: sete bl
    rbx = t282;

    // 0x141c974a5: and bl, r8b
    rbx = t282;

    // 0x141c974b2: mov r8, r12
    r8 = v9113;

    // 0x141c974b5: xor r8, rdi
    r8 = v10356;

    // 0x141c974bc: mov rcx, r8
    rcx = v10367;

    // 0x141c974c3: mov r9, r8
    r9 = v10367;

    // 0x141c974f5: mov r8, r12
    r8 = v9113;

    // 0x141c974f8: xor r8, rdi
    r8 = v10433;

    // 0x141c974ff: mov rcx, r8
    rcx = v10444;

    // 0x141c97506: mov r9, r8
    r9 = v10444;

    // 0x141c97524: sub r9, r15
    r9 = t283;

    // 0x141c97527: sub r9, rsi
    r9 = t284;

    // 0x141c97534: add rdx, r9
    rdx = t285;

    // 0x141c97541: mov rax, qword ptr [rbp - 0xb8]
    rax = v7922;

    // 0x141c97548: mov r10, rax
    r10 = v10539;

    // 0x141c9754b: xor r10, r8
    r10 = v10537;

    // 0x141c97552: mov rcx, r10
    rcx = v10550;

    // 0x141c97559: mov r9, r10
    r9 = v10550;

    // 0x141c9756d: mov rbx, rax
    rbx = v10539;

    // 0x141c97570: xor rbx, r11
    rbx = v10579;

    // 0x141c97577: mov rcx, rbx
    rcx = v10590;

    // 0x141c9757e: mov rdi, rbx
    rdi = v10590;

    // 0x141c975b0: mov r10, rax
    r10 = v10539;

    // 0x141c975b3: xor r10, r9
    r10 = v10657;

    // 0x141c975ba: mov rcx, r10
    rcx = v10668;

    // 0x141c975c1: mov r11, r10
    r11 = v10668;

    // 0x141c975e6: mov r11, qword ptr [rbp - 0x10]
    r11 = v7553;

    // 0x141c975ea: mov ebx, r11d
    rbx = t286;

    // 0x141c975ed: and bl, r13b
    rbx = t287;

    // 0x141c975f0: lea r9, [rsi + rdx]
    r9 = v10336;

    // 0x141c975f4: add r9, r15
    r9 = t288;

    // 0x141c97601: sub r10, r9
    r10 = t289;

    // 0x141c97604: movzx ebx, bl
    rbx = t290;

    // 0x141c9760b: imul r10, rbx
    r10 = t291;

    // 0x141c97612: sete bl
    rbx = t292;

    // 0x141c97615: and bl, r11b
    rbx = t292;

    // 0x141c97622: mov r11, rax
    r11 = v10539;

    // 0x141c97625: xor r11, r8
    r11 = v10795;

    // 0x141c9762c: mov rcx, r11
    rcx = v10806;

    // 0x141c97633: mov r14, r11
    r14 = v10806;

    // 0x141c9765e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7718;

    // 0x141c97680: mov r14, r8
    r14 = v10886;

    // 0x141c9768d: xor rax, r8
    rax = v10895;

    // 0x141c97694: mov rcx, rax
    rcx = v10904;

    // 0x141c9769b: mov rbx, rax
    rbx = v10904;

    // 0x141c976af: sub rbx, r15
    rbx = t293;

    // 0x141c976b2: sub rbx, rsi
    rbx = t294;

    // 0x141c976b5: sub rbx, rdx
    rbx = v10959;

    // 0x141c976b8: sub rbx, r10
    rbx = t295;

    // 0x141c976c5: add rax, rbx
    rax = t296;

    // 0x141c976c8: add r9, qword ptr [rbp - 0xd0]
    r9 = t297;

    // 0x141c976cf: add r9, r10
    r9 = t298;

    // 0x141c976dc: add rcx, r9
    rcx = t299;

    // 0x141c976df: mov rdi, rcx
    rdi = v11011;

    // 0x141c976e2: mov ecx, r13d
    rcx = t300;

    // 0x141c976e5: xor cl, 0xd7
    rcx = t301;

    // 0x141c976e8: add cl, 0xe6
    rcx = t302;

    // 0x141c976eb: mov rdx, r12
    rdx = v9113;

    // 0x141c976f9: add rdi, rax
    rdi = v11019;

    // 0x141c97700: mov rax, qword ptr [rbp - 0x70]
    rax = v8719;

    // 0x141c97704: sub rax, rdx
    rax = v11082;

    // 0x141c97707: mov r11, qword ptr [rbp - 0x30]
    r11 = v9630;

    // 0x141c9770f: add rax, rdx
    rax = v11041;

    // 0x141c97712: mov rdx, rax
    rdx = v11098;

    // 0x141c9771f: xor rax, r13
    rax = t303;

    // 0x141c97722: mov r15, rax
    r15 = v11110;

    // 0x141c97733: xor rcx, r13
    rcx = t304;

    // 0x141c97736: mov r8, rcx
    r8 = v11132;

    // 0x141c9773d: mov ecx, r13d
    rcx = t305;

    // 0x141c97740: mov r10, qword ptr [rbp - 0x28]
    r10 = v10027;

    // 0x141c97744: mov rsi, r10
    rsi = v11155;

    // 0x141c97747: mov r13, qword ptr [rbp - 0x38]
    r13 = v9851;

    // 0x141c9774b: or rsi, r13
    rsi = t306;

    // 0x141c9774e: sub r15, rdx
    r15 = v11117;

    // 0x141c9775b: add r15, rax
    r15 = t307;

    // 0x141c9775e: imul r15, rsi
    r15 = t308;

    // 0x141c97766: xor cl, 0x71
    rcx = t309;

    // 0x141c97769: add cl, 0x94
    rcx = t310;

    // 0x141c9776c: mov rax, r12
    rax = v9113;

    // 0x141c97772: sub rax, rdx
    rax = v11218;

    // 0x141c97775: sub rax, r15
    rax = t311;

    // 0x141c97778: mov rcx, r8
    rcx = v11139;

    // 0x141c9777b: sub rcx, rdx
    rcx = v11241;

    // 0x141c9777e: sub rcx, r15
    rcx = t312;

    // 0x141c97781: add r15, rdx
    r15 = v11186;

    // 0x141c97784: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10475;

    // 0x141c97788: or rdx, qword ptr [rbp - 8]
    rdx = v10323;

    // 0x141c9778c: imul rax, rdx
    rax = t313;

    // 0x141c97790: mov r8, rdx
    r8 = v11269;

    // 0x141c97797: sub rcx, rax
    rcx = t314;

    // 0x141c9779a: add r15, rax
    r15 = t315;

    // 0x141c9779d: or r14, qword ptr [rbp - 0x18]
    r14 = v10762;

    // 0x141c977ab: add rcx, rax
    rcx = t316;

    // 0x141c977ae: imul rcx, r14
    rcx = t317;

    // 0x141c977b6: add r15, rcx
    r15 = t318;

    // 0x141c977b9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8732;

    // 0x141c977c0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8745;

    // 0x141c977c4: sub rcx, rdx
    rcx = t319;

    // 0x141c977cb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v8771;

    // 0x141c977d2: sub r9, rdx
    r9 = t320;

    // 0x141c977d5: sub r9, rcx
    r9 = v11367;

    // 0x141c977d8: mov rax, r9
    rax = v11375;

    // 0x141c977db: imul rax, rsi
    rax = t321;

    // 0x141c977df: add rcx, rax
    rcx = v11385;

    // 0x141c977e2: sub r9, rax
    r9 = t322;

    // 0x141c977e5: mov rax, rdx
    rax = v11351;

    // 0x141c977e8: add rax, rcx
    rax = t323;

    // 0x141c977eb: neg rcx
    rcx = t324;

    // 0x141c977ee: imul rcx, r8
    rcx = t325;

    // 0x141c977f2: add rax, rcx
    rax = t326;

    // 0x141c977f5: sub r9, rcx
    r9 = t327;

    // 0x141c977f8: imul r9, r14
    r9 = t328;

    // 0x141c977fc: add r9, rax
    r9 = t329;

    // 0x141c977ff: mov rcx, r12
    rcx = v9113;

    // 0x141c97802: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8784;

    // 0x141c97809: or rcx, rdi
    rcx = v11457;

    // 0x141c9780c: lea rax, [r12 + rdi]
    rax = v11457;

    // 0x141c97810: mov rdx, rax
    rdx = v11466;

    // 0x141c97820: mov rsi, rdi
    rsi = v11457;

    // 0x141c97823: and rsi, rcx
    rsi = t330;

    // 0x141c97826: and rdx, rcx
    rdx = t331;

    // 0x141c97829: mov r8, rdi
    r8 = v11457;

    // 0x141c9782c: shr r8, 0x2a
    r8 = t332;

    // 0x141c97830: mov r14, r12
    r14 = v9113;

    // 0x141c9783a: or ebx, r8d
    rbx = t333;

    // 0x141c97840: adc r14d, r8d
    r14 = t334;

    // 0x141c97849: sbb r14d, ebx
    r14 = t335;

    // 0x141c97856: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7884;

    // 0x141c9785d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9270;

    // 0x141c97865: shl r14, 0x2a
    r14 = t336;

    // 0x141c97869: or r14, rax
    r14 = v11582;

    // 0x141c97873: mov rcx, r12
    rcx = v9113;

    // 0x141c97878: or eax, edi
    rax = t337;

    // 0x141c9787a: add r12d, edi
    r12 = t338;

    // 0x141c9787d: mov r8, rcx
    r8 = v11607;

    // 0x141c97880: mov esi, r12d
    rsi = t338;

    // 0x141c97886: mov rax, qword ptr [rbp - 0x20]
    rax = v8758;

    // 0x141c9788a: sub rax, r14
    rax = t339;

    // 0x141c97891: or r11, r13
    r11 = v11159;

    // 0x141c9789b: or r11, r10
    r11 = t340;

    // 0x141c9789e: imul r11, rax
    r11 = t341;

    // 0x141c978b0: and esi, edx
    rsi = t342;

    // 0x141c978b5: mov rax, rdi
    rax = v11457;

    // 0x141c978b8: mov rcx, rdi
    rcx = v11457;

    // 0x141c978bb: shr rax, 0x1a
    rax = t343;

    // 0x141c978bf: mov r11, r8
    r11 = v11628;

    // 0x141c978c2: mov r14, r8
    r14 = v11628;

    // 0x141c978cf: lea r8d, [r11 + rax]
    r8 = t344;

    // 0x141c978d3: or r11d, eax
    r11 = t345;

    // 0x141c978da: seta dil
    rdi = t346;

    // 0x141c978e3: seta bl
    rbx = t347;

    // 0x141c978e6: add r8d, edi
    r8 = t348;

    // 0x141c978e9: mov esi, r8d
    rsi = t348;

    // 0x141c978ec: and esi, edx
    rsi = t349;

    // 0x141c978ee: sub r8d, r11d
    r8 = t350;

    // 0x141c978f1: sub r8d, ebx
    r8 = t351;

    // 0x141c978f4: and edx, r8d
    rdx = t352;

    // 0x141c978f7: shl r8, 0x1a
    r8 = t353;

    // 0x141c978fb: or r12, r8
    r12 = v11848;

    // 0x141c97902: mov r8, rcx
    r8 = v11729;

    // 0x141c97905: shr r8, 0x34
    r8 = t354;

    // 0x141c9790c: or r13d, r8d
    r13 = t355;

    // 0x141c97914: seta cl
    rcx = t356;

    // 0x141c97917: add eax, edi
    rax = t357;

    // 0x141c97921: sete r10b
    r10 = t358;

    // 0x141c97925: and r10d, edi
    r10 = t359;

    // 0x141c97928: or r10d, ecx
    r10 = t360;

    // 0x141c9792f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7122;

    // 0x141c97936: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11063;

    // 0x141c97941: seta al
    rax = t361;

    // 0x141c97948: mov r15, rcx
    r15 = v11961;

    // 0x141c9794b: add r11d, ebx
    r11 = t362;

    // 0x141c9794e: neg r11d
    r11 = t363;

    // 0x141c9795a: sete cl
    rcx = t364;

    // 0x141c9795d: and ecx, ebx
    rcx = t365;

    // 0x141c9795f: or ecx, eax
    rcx = t366;

    // 0x141c97961: add ecx, r13d
    rcx = t367;

    // 0x141c97964: add r14d, r8d
    r14 = t368;

    // 0x141c97967: add r14d, r10d
    r14 = t369;

    // 0x141c9796a: sub r14d, ecx
    r14 = t370;

    // 0x141c97977: and rax, r12
    rax = t371;

    // 0x141c9797a: shl r14, 0x34
    r14 = t372;

    // 0x141c9797e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v11589;

    // 0x141c97985: sub rax, rbx
    rax = t373;

    // 0x141c97988: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11686;

    // 0x141c9798c: sub rax, rsi
    rax = t374;

    // 0x141c9798f: add rax, r14
    rax = t375;

    // 0x141c97992: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11642;

    // 0x141c97996: sub rdx, rsi
    rdx = t376;

    // 0x141c97999: lea rcx, [rsi + rbx]
    rcx = t377;

    // 0x141c9799d: mov r12, qword ptr [rbp - 0x50]
    r12 = v11269;

    // 0x141c979a1: imul rax, r12
    rax = t378;

    // 0x141c979a5: add rcx, rax
    rcx = t379;

    // 0x141c979a8: sub rdx, rax
    rdx = t380;

    // 0x141c979ab: mov r13, qword ptr [rbp - 0x48]
    r13 = v11309;

    // 0x141c979af: imul rdx, r13
    rdx = t381;

    // 0x141c979b3: add rdx, rcx
    rdx = t382;

    // 0x141c979c7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8171;

    // 0x141c979ce: imul rax, rcx
    rax = t383;

    // 0x141c979d2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7922;

    // 0x141c979d9: sub rcx, rsi
    rcx = v12193;

    // 0x141c979dc: mov r10, qword ptr [rbp - 0x38]
    r10 = v9851;

    // 0x141c979e0: imul rcx, r10
    rcx = t384;

    // 0x141c979f2: add rsi, rcx
    rsi = v12211;

    // 0x141c979f5: sub rax, rsi
    rax = t385;

    // 0x141c979f8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10027;

    // 0x141c979fc: imul rax, rdi
    rax = t386;

    // 0x141c97a00: add rsi, rax
    rsi = t387;

    // 0x141c97a03: add rax, rcx
    rax = t388;

    // 0x141c97a06: sub rdx, rax
    rdx = t389;

    // 0x141c97a09: imul rdx, r12
    rdx = t390;

    // 0x141c97a0d: add rdx, rsi
    rdx = t391;

    // 0x141c97a10: mov rax, qword ptr [rbp - 0x98]
    rax = v9190;

    // 0x141c97a17: sub rax, rdx
    rax = t392;

    // 0x141c97a1a: imul rax, r13
    rax = t393;

    // 0x141c97a1e: add rax, rdx
    rax = t394;

    // 0x141c97a32: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8771;

    // 0x141c97a39: imul rax, rcx
    rax = t395;

    // 0x141c97a3d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8814;

    // 0x141c97a44: sub rcx, rdx
    rcx = t396;

    // 0x141c97a47: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11661;

    // 0x141c97a4e: imul r8, rcx
    r8 = t397;

    // 0x141c97a52: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7379;

    // 0x141c97a59: sub rsi, rdx
    rsi = t398;

    // 0x141c97a5c: add rdx, r8
    rdx = t399;

    // 0x141c97a5f: sub rax, rdx
    rax = t400;

    // 0x141c97a62: imul rax, rdi
    rax = t401;

    // 0x141c97a66: sub rsi, rax
    rsi = t402;

    // 0x141c97a69: sub rsi, r8
    rsi = t403;

    // 0x141c97a6c: add r8, rax
    r8 = t404;

    // 0x141c97a6f: sub rcx, r8
    rcx = t405;

    // 0x141c97a72: add rax, rdx
    rax = t406;

    // 0x141c97a75: imul rsi, r12
    rsi = t407;

    // 0x141c97a79: sub rcx, rsi
    rcx = t408;

    // 0x141c97a7c: add rax, rsi
    rax = t409;

    // 0x141c97a7f: imul rcx, r13
    rcx = t410;

    // 0x141c97a83: add rax, rcx
    rax = t411;

    // 0x141c97a97: mov r8, qword ptr [rbp - 0x30]
    r8 = v9630;

    // 0x141c97aa9: add r9, rax
    r9 = v12457;

    // 0x141c97aac: mov rsi, r10
    rsi = v12209;

    // 0x141c97aaf: imul r9, r10
    r9 = t412;

    // 0x141c97ab3: sub rax, r9
    rax = t413;

    // 0x141c97ac0: add r10, rax
    r10 = t414;

    // 0x141c97ac3: imul r10, rdi
    r10 = t415;

    // 0x141c97ac7: sub rax, r10
    rax = t416;

    // 0x141c97ad4: add rcx, rax
    rcx = t417;

    // 0x141c97ad7: mov rdx, qword ptr [rbp - 8]
    rdx = v10323;

    // 0x141c97adb: imul rcx, rdx
    rcx = t418;

    // 0x141c97adf: or rdx, rsi
    rdx = t419;

    // 0x141c97ae2: or rdx, rdi
    rdx = t420;

    // 0x141c97ae5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8784;

    // 0x141c97aec: sub rsi, rbx
    rsi = t421;

    // 0x141c97aef: or rdx, r13
    rdx = t422;

    // 0x141c97af2: or rdx, r8
    rdx = v12543;

    // 0x141c97af5: mov r11, qword ptr [rbp - 0x40]
    r11 = v10475;

    // 0x141c97af9: or rdx, r11
    rdx = v12550;

    // 0x141c97afc: imul rdx, rsi
    rdx = t423;

    // 0x141c97b00: add rdx, rbx
    rdx = t424;

    // 0x141c97b0a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8797;

    // 0x141c97b11: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v10867;

    // 0x141c97b18: sub rsi, rbx
    rsi = v12589;

    // 0x141c97b1f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11110;

    // 0x141c97b23: sub rdi, rbx
    rdi = v12605;

    // 0x141c97b26: sub rdi, rsi
    rdi = v12607;

    // 0x141c97b33: add rdi, rdx
    rdi = t425;

    // 0x141c97b36: imul rdi, qword ptr [rbp - 0x68]
    rdi = t426;

    // 0x141c97b3b: lea rdx, [rsi + rdi]
    rdx = v12633;

    // 0x141c97b3f: mov r14, rdi
    r14 = v12633;

    // 0x141c97b42: mov rdi, rsi
    rdi = v12601;

    // 0x141c97b45: lea rsi, [rdx + rbx]
    rsi = v12637;

    // 0x141c97b49: neg rdx
    rdx = t427;

    // 0x141c97b4c: imul rdx, r12
    rdx = t428;

    // 0x141c97b50: mov r12, qword ptr [rbp - 0x58]
    r12 = v11132;

    // 0x141c97b54: sub r12, rbx
    r12 = v12657;

    // 0x141c97b57: sub r12, rdi
    r12 = v12659;

    // 0x141c97b5a: sub r12, r14
    r12 = t429;

    // 0x141c97b5d: add rsi, rdx
    rsi = t430;

    // 0x141c97b60: sub r12, rdx
    r12 = t431;

    // 0x141c97b6d: add r12, rdx
    r12 = t432;

    // 0x141c97b70: imul r12, r13
    r12 = t433;

    // 0x141c97b74: add r12, rsi
    r12 = t434;

    // 0x141c97b88: add rdx, qword ptr [rbp - 0xd0]
    rdx = t435;

    // 0x141c97b8f: add rdx, qword ptr [rbp - 0x90]
    rdx = t436;

    // 0x141c97b9d: sub rax, rcx
    rax = t437;

    // 0x141c97baa: add rdx, rax
    rdx = t438;

    // 0x141c97bb1: sub rax, rdx
    rax = v12761;

    // 0x141c97bbe: add rsi, rax
    rsi = t439;

    // 0x141c97bc1: imul rsi, qword ptr [rbp - 0x18]
    rsi = t440;

    // 0x141c97bd4: sub rax, rsi
    rax = t441;

    // 0x141c97bd7: add rax, rdi
    rax = t442;

    // 0x141c97bdf: add r8, qword ptr [rbp - 0xd8]
    r8 = v7241;

    // 0x141c97be6: add r8, r9
    r8 = t443;

    // 0x141c97be9: add r8, r10
    r8 = t444;

    // 0x141c97bec: add r8, rcx
    r8 = t445;

    // 0x141c97bef: add r8, rdx
    r8 = v12855;

    // 0x141c97bf2: add r8, rsi
    r8 = t446;

    // 0x141c97bf5: add r8, rax
    r8 = v12871;

    // 0x141c97c02: add rax, r8
    rax = t447;

    // 0x141c97c05: add rax, qword ptr [rbp - 0x10]
    rax = t448;

    // 0x141c97c09: mov r12, r15
    r12 = v12000;

    // 0x141c97c13: pop rbp
    rbp = v7132;

    // 0x140472908: mov rsp, r12
    rsp = v12905;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11341;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11447;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6276;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v12172;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12293;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12430;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12570;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12713;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12939;

    // 0x14014ff7b: mov rax, rcx
    rax = v12933;

    // 0x14014ff88: mov r10, rsi
    r10 = v13067;

    // 0x14014ff8b: imul r10, r8
    r10 = t449;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13075;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t450;

    // 0x14014ff96: mov rcx, r10
    rcx = v13075;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t451;

    // 0x14014ff9d: shr rbx, cl
    rbx = t452;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12989;

    // 0x14014ffa3: xor rbx, r10
    rbx = t453;

    // 0x14014ffa6: imul rbx, r8
    rbx = t454;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t455;

    // 0x14014ffad: shl rax, 0x30
    rax = t456;

    // 0x14014ffb1: or rax, r9
    rax = t457;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t458;

    // 0x14014ffc9: neg rcx
    rcx = t459;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t460;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t461;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t462;

    // 0x14014fff8: imul rdx, rbx
    rdx = t463;

    // 0x140150003: sub r9, rdx
    r9 = t464;

    // 0x140150006: mov rdx, rax
    rdx = v13131;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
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
    *(uint8_t*)0x7fff001fee77 = t472;
    *(uint8_t*)0x7fff001fee76 = t473;
    *(uint8_t*)0x7fff001fee75 = t474;
    *(uint8_t*)0x7fff001fee74 = t475;
    *(uint8_t*)0x7fff001fee73 = t476;
    *(uint8_t*)0x7fff001fee72 = t477;
    *(uint8_t*)0x7fff001fee71 = t478;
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
    *(uint8_t*)0x7fff001fee97 = t479;
    *(uint8_t*)0x7fff001fee96 = t480;
    *(uint8_t*)0x7fff001fee95 = t481;
    *(uint8_t*)0x7fff001fee94 = t482;
    *(uint8_t*)0x7fff001fee93 = t483;
    *(uint8_t*)0x7fff001fee92 = t484;
    *(uint8_t*)0x7fff001fee91 = t485;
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
    *(uint8_t*)0x7fff001feecf = t486;
    *(uint8_t*)0x7fff001feece = t487;
    *(uint8_t*)0x7fff001feecd = t488;
    *(uint8_t*)0x7fff001feecc = t489;
    *(uint8_t*)0x7fff001feecb = t490;
    *(uint8_t*)0x7fff001feeca = t491;
    *(uint8_t*)0x7fff001feec9 = t492;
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
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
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
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t514;
    *(uint8_t*)0x7fff001fef46 = t515;
    *(uint8_t*)0x7fff001fef45 = t516;
    *(uint8_t*)0x7fff001fef44 = t517;
    *(uint8_t*)0x7fff001fef43 = t518;
    *(uint8_t*)0x7fff001fef42 = t519;
    *(uint8_t*)0x7fff001fef41 = t520;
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
    *(uint8_t*)0x7fff001fef67 = t521;
    *(uint8_t*)0x7fff001fef66 = t522;
    *(uint8_t*)0x7fff001fef65 = t523;
    *(uint8_t*)0x7fff001fef64 = t524;
    *(uint8_t*)0x7fff001fef63 = t525;
    *(uint8_t*)0x7fff001fef62 = t526;
    *(uint8_t*)0x7fff001fef61 = t527;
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
    *(uint8_t*)0x7fff001fef97 = t528;
    *(uint8_t*)0x7fff001fef96 = t529;
    *(uint8_t*)0x7fff001fef95 = t530;
    *(uint8_t*)0x7fff001fef94 = t531;
    *(uint8_t*)0x7fff001fef93 = t532;
    *(uint8_t*)0x7fff001fef92 = t533;
    *(uint8_t*)0x7fff001fef91 = t534;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t535;
    *(uint8_t*)0x7fff001fef9e = t536;
    *(uint8_t*)0x7fff001fef9d = t537;
    *(uint8_t*)0x7fff001fef9c = t538;
    *(uint8_t*)0x7fff001fef9b = t539;
    *(uint8_t*)0x7fff001fef9a = t540;
    *(uint8_t*)0x7fff001fef99 = t541;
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
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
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

    // 0x1403fe33e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427b461c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427b462d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14281a7c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14281a7f3: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2794;

    // 0x14281a80b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x14281a80f: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x14281a825: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2a94e3e279403675;

    // 0x14281a82b: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2882;

    // 0x14281a83e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2a94e3e279403676;

    // 0x14281a847: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2912;

    // 0x14281a880: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2965;

    // 0x14281a889: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t549;
    *(uint8_t*)0x7fff001fed4e = t550;
    *(uint8_t*)0x7fff001fed4d = t551;
    *(uint8_t*)0x7fff001fed4c = t552;
    *(uint8_t*)0x7fff001fed4b = t553;
    *(uint8_t*)0x7fff001fed4a = t554;
    *(uint8_t*)0x7fff001fed49 = t555;
    *(uint64_t*)0x7fff001fed48 = v2978;

    // 0x14281a895: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t556;
    *(uint8_t*)0x7fff001fed46 = t557;
    *(uint8_t*)0x7fff001fed45 = t558;
    *(uint8_t*)0x7fff001fed44 = t559;
    *(uint8_t*)0x7fff001fed43 = t560;
    *(uint8_t*)0x7fff001fed42 = t561;
    *(uint8_t*)0x7fff001fed41 = t562;
    *(uint64_t*)0x7fff001fed40 = v2991;

    // 0x14281a8a4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t563;
    *(uint8_t*)0x7fff001fed6e = t564;
    *(uint8_t*)0x7fff001fed6d = t565;
    *(uint8_t*)0x7fff001fed6c = t566;
    *(uint8_t*)0x7fff001fed6b = t567;
    *(uint8_t*)0x7fff001fed6a = t568;
    *(uint8_t*)0x7fff001fed69 = t569;
    *(uint64_t*)0x7fff001fed68 = v3004;

    // 0x14281a8b3: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3017;

    // 0x14281a8bf: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3030;

    // 0x14281a8cb: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t570;
    *(uint8_t*)0x7fff001fed26 = t571;
    *(uint8_t*)0x7fff001fed25 = t572;
    *(uint8_t*)0x7fff001fed24 = t573;
    *(uint8_t*)0x7fff001fed23 = t574;
    *(uint8_t*)0x7fff001fed22 = t575;
    *(uint8_t*)0x7fff001fed21 = t576;
    *(uint64_t*)0x7fff001fed20 = v3043;

    // 0x14281a8da: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t577;
    *(uint8_t*)0x7fff001fed0e = t578;
    *(uint8_t*)0x7fff001fed0d = t579;
    *(uint8_t*)0x7fff001fed0c = t580;
    *(uint8_t*)0x7fff001fed0b = t581;
    *(uint8_t*)0x7fff001fed0a = t582;
    *(uint8_t*)0x7fff001fed09 = t583;
    *(uint64_t*)0x7fff001fed08 = v3056;

    // 0x14281a8e9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t584;
    *(uint8_t*)0x7fff001fed2e = t585;
    *(uint8_t*)0x7fff001fed2d = t586;
    *(uint8_t*)0x7fff001fed2c = t587;
    *(uint8_t*)0x7fff001fed2b = t588;
    *(uint8_t*)0x7fff001fed2a = t589;
    *(uint8_t*)0x7fff001fed29 = t590;
    *(uint64_t*)0x7fff001fed28 = v3069;

    // 0x14281a8f8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t591;
    *(uint8_t*)0x7fff001fed16 = t592;
    *(uint8_t*)0x7fff001fed15 = t593;
    *(uint8_t*)0x7fff001fed14 = t594;
    *(uint8_t*)0x7fff001fed13 = t595;
    *(uint8_t*)0x7fff001fed12 = t596;
    *(uint8_t*)0x7fff001fed11 = t597;
    *(uint64_t*)0x7fff001fed10 = v3082;

    // 0x14281a8ff: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14281a9be: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x14281a9e2: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3356;

    // 0x14281aa29: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3436;

    // 0x14281aa42: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3458;

    // 0x14281aa60: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3106;

    // 0x14281aa7c: cmp rdx, 0x70
    *(bytes<0>*)<sym> = 0x0;

    // 0x14281aaba: mov qword ptr [r10 + rcx], r12
    *(uint64_t*)0x7fff001fedb8 = v3641;

    // 0x14281ab76: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3850;

    // 0x14281ab94: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3888;

    // 0x14281abde: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3980;

    // 0x14281abf0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4002;

    // 0x14281ac21: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4071;

    // 0x14281ac59: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4033;

    // 0x14281ac7c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4177;

    // 0x14281adb7: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4550;

    // 0x14281ade3: mov qword ptr [r9 + r14], r15
    *(uint64_t*)0x7fff001fedb8 = v4295;

    // 0x14281ae04: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4648;

    // 0x14281ae4f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa297fdf2eb92ade4;

    // 0x14281ae56: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4752;

    // 0x14281ae6a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4769;

    // 0x14281ae9a: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v4838;

    // 0x14281af6a: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5077;

    // 0x14281afd7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14281b00c: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5270;

    // 0x14281b01a: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v5299;

    // 0x14281b13a: and ecx, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x14281b18b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t599;
    *(uint8_t*)0x7fff001fedae = t600;
    *(uint8_t*)0x7fff001fedad = t601;
    *(uint8_t*)0x7fff001fedac = t602;
    *(uint8_t*)0x7fff001fedab = t603;
    *(uint8_t*)0x7fff001fedaa = t604;
    *(uint8_t*)0x7fff001feda9 = t605;
    *(uint64_t*)0x7fff001feda8 = v5647;

    // 0x14281b19c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t606;
    *(uint8_t*)0x7fff001fee26 = t607;
    *(uint8_t*)0x7fff001fee25 = t608;
    *(uint8_t*)0x7fff001fee24 = t609;
    *(uint8_t*)0x7fff001fee23 = t610;
    *(uint8_t*)0x7fff001fee22 = t611;
    *(uint8_t*)0x7fff001fee21 = t612;
    *(uint64_t*)0x7fff001fee20 = v5766;

    // 0x14281b1eb: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t613;
    *(uint8_t*)0x7fff001fee1e = t614;
    *(uint8_t*)0x7fff001fee1d = t615;
    *(uint8_t*)0x7fff001fee1c = t616;
    *(uint8_t*)0x7fff001fee1b = t617;
    *(uint8_t*)0x7fff001fee1a = t618;
    *(uint8_t*)0x7fff001fee19 = t619;
    *(uint64_t*)0x7fff001fee18 = v5877;

    // 0x14281b255: mov qword ptr [rbx], r12
    *(uint8_t*)0x7fff001fee47 = t620;
    *(uint8_t*)0x7fff001fee46 = t621;
    *(uint8_t*)0x7fff001fee45 = t622;
    *(uint8_t*)0x7fff001fee44 = t623;
    *(uint8_t*)0x7fff001fee43 = t624;
    *(uint8_t*)0x7fff001fee42 = t625;
    *(uint8_t*)0x7fff001fee41 = t626;
    *(uint64_t*)0x7fff001fee40 = v5774;

    // 0x14281b258: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t627;
    *(uint8_t*)0x7fff001fee4e = t628;
    *(uint8_t*)0x7fff001fee4d = t629;
    *(uint8_t*)0x7fff001fee4c = t630;
    *(uint8_t*)0x7fff001fee4b = t631;
    *(uint8_t*)0x7fff001fee4a = t632;
    *(uint8_t*)0x7fff001fee49 = t633;
    *(uint64_t*)0x7fff001fee48 = v5914;

    // 0x14281b276: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t634;
    *(uint8_t*)0x7fff001fee76 = t635;
    *(uint8_t*)0x7fff001fee75 = t636;
    *(uint8_t*)0x7fff001fee74 = t637;
    *(uint8_t*)0x7fff001fee73 = t638;
    *(uint8_t*)0x7fff001fee72 = t639;
    *(uint8_t*)0x7fff001fee71 = t640;
    *(uint64_t*)0x7fff001fee70 = v6038;

    // 0x14281b349: mov qword ptr [rbx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t641;
    *(uint8_t*)0x7fff001fee8e = t642;
    *(uint8_t*)0x7fff001fee8d = t643;
    *(uint8_t*)0x7fff001fee8c = t644;
    *(uint8_t*)0x7fff001fee8b = t645;
    *(uint8_t*)0x7fff001fee8a = t646;
    *(uint8_t*)0x7fff001fee89 = t647;
    *(uint64_t*)0x7fff001fee88 = v6276;

    // 0x14281b376: mov qword ptr [rbx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t648;
    *(uint8_t*)0x7fff001feeee = t649;
    *(uint8_t*)0x7fff001feeed = t650;
    *(uint8_t*)0x7fff001feeec = t651;
    *(uint8_t*)0x7fff001feeeb = t652;
    *(uint8_t*)0x7fff001feeea = t653;
    *(uint8_t*)0x7fff001feee9 = t654;
    *(uint64_t*)0x7fff001feee8 = v6332;

    // 0x14281b3b5: or r9d, r11d
    *(bytes<0>*)<sym> = t655;

    // 0x14281b3b8: cmp rsi, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x14281b3bb: adc edi, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x14281b3c1: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6383;

    // 0x14281b3c4: sbb edi, r9d
    *(bytes<0>*)<sym> = t658;

    // 0x14281b40e: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t659;
    *(uint8_t*)0x7fff001fef2e = t660;
    *(uint8_t*)0x7fff001fef2d = t661;
    *(uint8_t*)0x7fff001fef2c = t662;
    *(uint8_t*)0x7fff001fef2b = t663;
    *(uint8_t*)0x7fff001fef2a = t664;
    *(uint8_t*)0x7fff001fef29 = t665;
    *(uint64_t*)0x7fff001fef28 = v6543;

    // 0x14281b4de: mov qword ptr [rbx + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v6765;

    // 0x14281b524: mov qword ptr [rbx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t666;
    *(uint8_t*)0x7fff001fef96 = t667;
    *(uint8_t*)0x7fff001fef95 = t668;
    *(uint8_t*)0x7fff001fef94 = t669;
    *(uint8_t*)0x7fff001fef93 = t670;
    *(uint8_t*)0x7fff001fef92 = t671;
    *(uint8_t*)0x7fff001fef91 = t672;
    *(uint64_t*)0x7fff001fef90 = v6829;

    // 0x14281b53c: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v6858;

    // 0x14281b5b8: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t680;
    *(uint8_t*)0x7fff001fefde = t681;
    *(uint8_t*)0x7fff001fefdd = t682;
    *(uint8_t*)0x7fff001fefdc = t683;
    *(uint8_t*)0x7fff001fefdb = t684;
    *(uint8_t*)0x7fff001fefda = t685;
    *(uint8_t*)0x7fff001fefd9 = t686;
    *(uint64_t*)0x7fff001fefd8 = v6995;

    // 0x141c96abe: push rbp
    *(uint8_t*)0x7fff001fee37 = t687;
    *(uint8_t*)0x7fff001fee36 = t688;
    *(uint8_t*)0x7fff001fee35 = t689;
    *(uint8_t*)0x7fff001fee34 = t690;
    *(uint8_t*)0x7fff001fee33 = t691;
    *(uint8_t*)0x7fff001fee32 = t692;
    *(uint8_t*)0x7fff001fee31 = t693;
    *(uint64_t*)0x7fff001fee30 = v7132;

    // 0x141c96afa: cmp r11, rcx
    *(bytes<0>*)<sym> = t694;

    // 0x141c96b33: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t695;
    *(uint8_t*)0x7fff001fee06 = t696;
    *(uint8_t*)0x7fff001fee05 = t697;
    *(uint8_t*)0x7fff001fee04 = t698;
    *(uint8_t*)0x7fff001fee03 = t699;
    *(uint8_t*)0x7fff001fee02 = t700;
    *(uint8_t*)0x7fff001fee01 = t701;
    *(uint64_t*)0x7fff001fee00 = v7243;

    // 0x141c96b64: cmp r11, rsi
    *(bytes<0>*)<sym> = t702;

    // 0x141c96b78: cmp r11, rsi
    *(bytes<0>*)<sym> = t703;

    // 0x141c96b8c: cmp r11, rsi
    *(bytes<0>*)<sym> = t704;

    // 0x141c96b98: movzx esi, bl
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x141c96b9f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t707;
    *(uint8_t*)0x7fff001fee0e = t708;
    *(uint8_t*)0x7fff001fee0d = t709;
    *(uint8_t*)0x7fff001fee0c = t710;
    *(uint8_t*)0x7fff001fee0b = t711;
    *(uint8_t*)0x7fff001fee0a = t712;
    *(uint8_t*)0x7fff001fee09 = t713;
    *(uint64_t*)0x7fff001fee08 = v7362;

    // 0x141c96bb0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t714;
    *(uint8_t*)0x7fff001fed56 = t715;
    *(uint8_t*)0x7fff001fed55 = t716;
    *(uint8_t*)0x7fff001fed54 = t717;
    *(uint8_t*)0x7fff001fed53 = t718;
    *(uint8_t*)0x7fff001fed52 = t719;
    *(uint8_t*)0x7fff001fed51 = t720;
    *(uint64_t*)0x7fff001fed50 = v7379;

    // 0x141c96bd1: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t721;
    *(uint8_t*)0x7fff001fed9e = t722;
    *(uint8_t*)0x7fff001fed9d = t723;
    *(uint8_t*)0x7fff001fed9c = t724;
    *(uint8_t*)0x7fff001fed9b = t725;
    *(uint8_t*)0x7fff001fed9a = t726;
    *(uint8_t*)0x7fff001fed99 = t727;
    *(uint64_t*)0x7fff001fed98 = v7409;

    // 0x141c96c22: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v7241;

    // 0x141c96c43: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t728;
    *(uint8_t*)0x7fff001fedfe = t729;
    *(uint8_t*)0x7fff001fedfd = t730;
    *(uint8_t*)0x7fff001fedfc = t731;
    *(uint8_t*)0x7fff001fedfb = t732;
    *(uint8_t*)0x7fff001fedfa = t733;
    *(uint8_t*)0x7fff001fedf9 = t734;
    *(uint64_t*)0x7fff001fedf8 = v7559;

    // 0x141c96c97: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7335;

    // 0x141c96ca9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7553;

    // 0x141c96cb0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t735;
    *(uint8_t*)0x7fff001fed96 = t736;
    *(uint8_t*)0x7fff001fed95 = t737;
    *(uint8_t*)0x7fff001fed94 = t738;
    *(uint8_t*)0x7fff001fed93 = t739;
    *(uint8_t*)0x7fff001fed92 = t740;
    *(uint8_t*)0x7fff001fed91 = t741;
    *(uint64_t*)0x7fff001fed90 = v7718;

    // 0x141c96ce8: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7231;

    // 0x141c96d3d: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t742;
    *(uint8_t*)0x7fff001fed8e = t743;
    *(uint8_t*)0x7fff001fed8d = t744;
    *(uint8_t*)0x7fff001fed8c = t745;
    *(uint8_t*)0x7fff001fed8b = t746;
    *(uint8_t*)0x7fff001fed8a = t747;
    *(uint8_t*)0x7fff001fed89 = t748;
    *(uint64_t*)0x7fff001fed88 = v7884;

    // 0x141c96d80: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t749;
    *(uint8_t*)0x7fff001fedce = t750;
    *(uint8_t*)0x7fff001fedcd = t751;
    *(uint8_t*)0x7fff001fedcc = t752;
    *(uint8_t*)0x7fff001fedcb = t753;
    *(uint8_t*)0x7fff001fedca = t754;
    *(uint8_t*)0x7fff001fedc9 = t755;
    *(uint64_t*)0x7fff001fedc8 = v7163;

    // 0x141c96df9: cmp rdx, r8
    *(bytes<0>*)<sym> = t756;

    // 0x141c96dfc: adc r11d, r9d
    *(bytes<0>*)<sym> = t757;

    // 0x141c96e02: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96e0f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t758;
    *(uint8_t*)0x7fff001fed3e = t759;
    *(uint8_t*)0x7fff001fed3d = t760;
    *(uint8_t*)0x7fff001fed3c = t761;
    *(uint8_t*)0x7fff001fed3b = t762;
    *(uint8_t*)0x7fff001fed3a = t763;
    *(uint8_t*)0x7fff001fed39 = t764;
    *(uint64_t*)0x7fff001fed38 = v8171;

    // 0x141c96e30: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t765;
    *(uint8_t*)0x7fff001feda6 = t766;
    *(uint8_t*)0x7fff001feda5 = t767;
    *(uint8_t*)0x7fff001feda4 = t768;
    *(uint8_t*)0x7fff001feda3 = t769;
    *(uint8_t*)0x7fff001feda2 = t770;
    *(uint8_t*)0x7fff001feda1 = t771;
    *(uint64_t*)0x7fff001feda0 = v8208;

    // 0x141c96e44: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t772;
    *(uint8_t*)0x7fff001fedbe = t773;
    *(uint8_t*)0x7fff001fedbd = t774;
    *(uint8_t*)0x7fff001fedbc = t775;
    *(uint8_t*)0x7fff001fedbb = t776;
    *(uint8_t*)0x7fff001fedba = t777;
    *(uint8_t*)0x7fff001fedb9 = t778;
    *(uint64_t*)0x7fff001fedb8 = v8229;

    // 0x141c96e4f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t779;
    *(uint8_t*)0x7fff001fedd6 = t780;
    *(uint8_t*)0x7fff001fedd5 = t781;
    *(uint8_t*)0x7fff001fedd4 = t782;
    *(uint8_t*)0x7fff001fedd3 = t783;
    *(uint8_t*)0x7fff001fedd2 = t784;
    *(uint8_t*)0x7fff001fedd1 = t785;
    *(uint64_t*)0x7fff001fedd0 = v8256;

    // 0x141c96e6e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t786;
    *(uint8_t*)0x7fff001fee2e = t787;
    *(uint8_t*)0x7fff001fee2d = t788;
    *(uint8_t*)0x7fff001fee2c = t789;
    *(uint8_t*)0x7fff001fee2b = t790;
    *(uint8_t*)0x7fff001fee2a = t791;
    *(uint8_t*)0x7fff001fee29 = t792;
    *(uint64_t*)0x7fff001fee28 = v7903;

    // 0x141c96e7b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7922;

    // 0x141c96e96: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v7122;

    // 0x141c96ea4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8378;

    // 0x141c96eda: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8443;

    // 0x141c96ee4: lea r14d, [rsi + r15]
    *(bytes<0>*)<sym> = t793;

    // 0x141c96eeb: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t794;
    *(uint8_t*)0x7fff001fedee = t795;
    *(uint8_t*)0x7fff001feded = t796;
    *(uint8_t*)0x7fff001fedec = t797;
    *(uint8_t*)0x7fff001fedeb = t798;
    *(uint8_t*)0x7fff001fedea = t799;
    *(uint8_t*)0x7fff001fede9 = t800;
    *(uint64_t*)0x7fff001fede8 = v7965;

    // 0x141c96efc: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t801;
    *(uint8_t*)0x7fff001fedde = t802;
    *(uint8_t*)0x7fff001feddd = t803;
    *(uint8_t*)0x7fff001feddc = t804;
    *(uint8_t*)0x7fff001feddb = t805;
    *(uint8_t*)0x7fff001fedda = t806;
    *(uint8_t*)0x7fff001fedd9 = t807;
    *(uint64_t*)0x7fff001fedd8 = v8507;

    // 0x141c96f06: mov edx, r15d
    *(bytes<0>*)<sym> = t793;

    // 0x141c96f09: and edx, r10d
    *(bytes<0>*)<sym> = t808;

    // 0x141c96f0c: and eax, r10d
    *(bytes<0>*)<sym> = t809;

    // 0x141c96f0f: and r14d, r10d
    *(bytes<0>*)<sym> = t809;

    // 0x141c96f19: mov r12d, esi
    *(bytes<0>*)<sym> = t810;

    // 0x141c96f1c: and r12d, r10d
    *(bytes<0>*)<sym> = t811;

    // 0x141c96f1f: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = t812;
    *(uint8_t*)0x7fff001fede2 = t813;
    *(uint8_t*)0x7fff001fede1 = t814;
    *(uint32_t*)0x7fff001fede0 = v8563;

    // 0x141c96f26: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96f2c: add esi, r15d
    *(bytes<0>*)<sym> = t810;

    // 0x141c96f31: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96f46: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8634;

    // 0x141c96f70: cmp qword ptr [rbp - 0x20], r10
    *(bytes<0>*)<sym> = v8378;

    // 0x141c96f82: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t815;
    *(uint8_t*)0x7fff001fed66 = t816;
    *(uint8_t*)0x7fff001fed65 = t817;
    *(uint8_t*)0x7fff001fed64 = t818;
    *(uint8_t*)0x7fff001fed63 = t819;
    *(uint8_t*)0x7fff001fed62 = t820;
    *(uint8_t*)0x7fff001fed61 = t821;
    *(uint64_t*)0x7fff001fed60 = v8706;

    // 0x141c96f8d: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t822;
    *(uint8_t*)0x7fff001fedc6 = t823;
    *(uint8_t*)0x7fff001fedc5 = t824;
    *(uint8_t*)0x7fff001fedc4 = t825;
    *(uint8_t*)0x7fff001fedc3 = t826;
    *(uint8_t*)0x7fff001fedc2 = t827;
    *(uint8_t*)0x7fff001fedc1 = t828;
    *(uint64_t*)0x7fff001fedc0 = v8719;

    // 0x141c96f95: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t829;
    *(uint8_t*)0x7fff001fedae = t830;
    *(uint8_t*)0x7fff001fedad = t831;
    *(uint8_t*)0x7fff001fedac = t832;
    *(uint8_t*)0x7fff001fedab = t833;
    *(uint8_t*)0x7fff001fedaa = t834;
    *(uint8_t*)0x7fff001feda9 = t835;
    *(uint64_t*)0x7fff001feda8 = v8732;

    // 0x141c96fa3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t836;
    *(uint8_t*)0x7fff001fedb6 = t837;
    *(uint8_t*)0x7fff001fedb5 = t838;
    *(uint8_t*)0x7fff001fedb4 = t839;
    *(uint8_t*)0x7fff001fedb3 = t840;
    *(uint8_t*)0x7fff001fedb2 = t841;
    *(uint8_t*)0x7fff001fedb1 = t842;
    *(uint64_t*)0x7fff001fedb0 = v8745;

    // 0x141c96fae: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t843;
    *(uint8_t*)0x7fff001fee16 = t844;
    *(uint8_t*)0x7fff001fee15 = t845;
    *(uint8_t*)0x7fff001fee14 = t846;
    *(uint8_t*)0x7fff001fee13 = t847;
    *(uint8_t*)0x7fff001fee12 = t848;
    *(uint8_t*)0x7fff001fee11 = t849;
    *(uint64_t*)0x7fff001fee10 = v8758;

    // 0x141c96fb9: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t850;
    *(uint8_t*)0x7fff001fed6e = t851;
    *(uint8_t*)0x7fff001fed6d = t852;
    *(uint8_t*)0x7fff001fed6c = t853;
    *(uint8_t*)0x7fff001fed6b = t854;
    *(uint8_t*)0x7fff001fed6a = t855;
    *(uint8_t*)0x7fff001fed69 = t856;
    *(uint64_t*)0x7fff001fed68 = v8771;

    // 0x141c96fc7: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t857;
    *(uint8_t*)0x7fff001fed86 = t858;
    *(uint8_t*)0x7fff001fed85 = t859;
    *(uint8_t*)0x7fff001fed84 = t860;
    *(uint8_t*)0x7fff001fed83 = t861;
    *(uint8_t*)0x7fff001fed82 = t862;
    *(uint8_t*)0x7fff001fed81 = t863;
    *(uint64_t*)0x7fff001fed80 = v8784;

    // 0x141c96fd5: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t864;
    *(uint8_t*)0x7fff001fed36 = t865;
    *(uint8_t*)0x7fff001fed35 = t866;
    *(uint8_t*)0x7fff001fed34 = t867;
    *(uint8_t*)0x7fff001fed33 = t868;
    *(uint8_t*)0x7fff001fed32 = t869;
    *(uint8_t*)0x7fff001fed31 = t870;
    *(uint64_t*)0x7fff001fed30 = v8797;

    // 0x141c96fee: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t871;
    *(uint8_t*)0x7fff001fed46 = t872;
    *(uint8_t*)0x7fff001fed45 = t873;
    *(uint8_t*)0x7fff001fed44 = t874;
    *(uint8_t*)0x7fff001fed43 = t875;
    *(uint8_t*)0x7fff001fed42 = t876;
    *(uint8_t*)0x7fff001fed41 = t877;
    *(uint64_t*)0x7fff001fed40 = v8814;

    // 0x141c97001: cmp r13, r10
    *(bytes<0>*)<sym> = v8461;

    // 0x141c97019: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001ff02f = t878;
    *(uint8_t*)0x7fff001ff02e = t879;
    *(uint8_t*)0x7fff001ff02d = t880;
    *(uint8_t*)0x7fff001ff02c = t881;
    *(uint8_t*)0x7fff001ff02b = t882;
    *(uint8_t*)0x7fff001ff02a = t883;
    *(uint8_t*)0x7fff001ff029 = t884;
    *(uint64_t*)0x7fff001ff028 = v8879;

    // 0x141c97069: and r9d, edi
    *(bytes<0>*)<sym> = t885;

    // 0x141c9706e: and esi, edi
    *(bytes<0>*)<sym> = t885;

    // 0x141c97077: cmp dword ptr [rbp - 0x50], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97081: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97090: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970a8: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970cf: movzx eax, al
    *(bytes<0>*)<sym> = t886;
    *(bytes<0>*)<sym> = t887;

    // 0x141c970d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t888;
    *(uint8_t*)0x7fff001fed9e = t889;
    *(uint8_t*)0x7fff001fed9d = t890;
    *(uint8_t*)0x7fff001fed9c = t891;
    *(uint8_t*)0x7fff001fed9b = t892;
    *(uint8_t*)0x7fff001fed9a = t893;
    *(uint8_t*)0x7fff001fed99 = t894;
    *(uint64_t*)0x7fff001fed98 = v9190;

    // 0x141c97117: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t895;
    *(uint8_t*)0x7fff001fedbe = t896;
    *(uint8_t*)0x7fff001fedbd = t897;
    *(uint8_t*)0x7fff001fedbc = t898;
    *(uint8_t*)0x7fff001fedbb = t899;
    *(uint8_t*)0x7fff001fedba = t900;
    *(uint8_t*)0x7fff001fedb9 = t901;
    *(uint64_t*)0x7fff001fedb8 = v9270;

    // 0x141c9723d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8c843a93de44c8fa;

    // 0x141c9724d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9630;

    // 0x141c97307: mov r8d, r13d
    *(bytes<0>*)<sym> = t902;

    // 0x141c9730e: and r8d, r10d
    *(bytes<0>*)<sym> = t903;

    // 0x141c97311: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t904;
    *(uint8_t*)0x7fff001fedfe = t905;
    *(uint8_t*)0x7fff001fedfd = t906;
    *(uint8_t*)0x7fff001fedfc = t907;
    *(uint8_t*)0x7fff001fedfb = t908;
    *(uint8_t*)0x7fff001fedfa = t909;
    *(uint8_t*)0x7fff001fedf9 = t910;
    *(uint64_t*)0x7fff001fedf8 = v9851;

    // 0x141c97370: cmp r9, rcx
    *(bytes<0>*)<sym> = t911;

    // 0x141c9737a: movzx edi, r8b
    *(bytes<0>*)<sym> = t912;
    *(bytes<0>*)<sym> = t913;

    // 0x141c973a3: and r11d, edi
    *(bytes<0>*)<sym> = t914;

    // 0x141c973a6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t915;
    *(uint8_t*)0x7fff001fee0e = t916;
    *(uint8_t*)0x7fff001fee0d = t917;
    *(uint8_t*)0x7fff001fee0c = t918;
    *(uint8_t*)0x7fff001fee0b = t919;
    *(uint8_t*)0x7fff001fee0a = t920;
    *(uint8_t*)0x7fff001fee09 = t921;
    *(uint64_t*)0x7fff001fee08 = v10027;

    // 0x141c973b4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t922;
    *(uint8_t*)0x7fff001feda6 = t923;
    *(uint8_t*)0x7fff001feda5 = t924;
    *(uint8_t*)0x7fff001feda4 = t925;
    *(uint8_t*)0x7fff001feda3 = t926;
    *(uint8_t*)0x7fff001feda2 = t927;
    *(uint8_t*)0x7fff001feda1 = t928;
    *(uint64_t*)0x7fff001feda0 = v10056;

    // 0x141c9747c: mov ebx, r13d
    *(bytes<0>*)<sym> = t902;

    // 0x141c97493: movzx r9d, bl
    *(bytes<0>*)<sym> = t929;
    *(bytes<0>*)<sym> = t930;

    // 0x141c97497: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t931;
    *(uint8_t*)0x7fff001fee2e = t932;
    *(uint8_t*)0x7fff001fee2d = t933;
    *(uint8_t*)0x7fff001fee2c = t934;
    *(uint8_t*)0x7fff001fee2b = t935;
    *(uint8_t*)0x7fff001fee2a = t936;
    *(uint8_t*)0x7fff001fee29 = t937;
    *(uint64_t*)0x7fff001fee28 = v10323;

    // 0x141c974e4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x853864279fca2f3d;

    // 0x141c97516: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10475;

    // 0x141c975ea: mov ebx, r11d
    *(bytes<0>*)<sym> = t938;

    // 0x141c97604: movzx ebx, bl
    *(bytes<0>*)<sym> = t939;
    *(bytes<0>*)<sym> = t940;

    // 0x141c97607: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t941;
    *(uint8_t*)0x7fff001fee1e = t942;
    *(uint8_t*)0x7fff001fee1d = t943;
    *(uint8_t*)0x7fff001fee1c = t944;
    *(uint8_t*)0x7fff001fee1b = t945;
    *(uint8_t*)0x7fff001fee1a = t946;
    *(uint8_t*)0x7fff001fee19 = t947;
    *(uint64_t*)0x7fff001fee18 = v10762;

    // 0x141c97651: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8ce0a8e94207ddea;

    // 0x141c97669: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10867;

    // 0x141c976e2: mov ecx, r13d
    *(bytes<0>*)<sym> = t902;

    // 0x141c976f5: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10893;

    // 0x141c976fc: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t948;
    *(uint8_t*)0x7fff001fee26 = t949;
    *(uint8_t*)0x7fff001fee25 = t950;
    *(uint8_t*)0x7fff001fee24 = t951;
    *(uint8_t*)0x7fff001fee23 = t952;
    *(uint8_t*)0x7fff001fee22 = t953;
    *(uint8_t*)0x7fff001fee21 = t954;
    *(uint64_t*)0x7fff001fee20 = v11063;

    // 0x141c97725: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t955;
    *(uint8_t*)0x7fff001fedc6 = t956;
    *(uint8_t*)0x7fff001fedc5 = t957;
    *(uint8_t*)0x7fff001fedc4 = t958;
    *(uint8_t*)0x7fff001fedc3 = t959;
    *(uint8_t*)0x7fff001fedc2 = t960;
    *(uint8_t*)0x7fff001fedc1 = t961;
    *(uint64_t*)0x7fff001fedc0 = v11110;

    // 0x141c97739: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t962;
    *(uint8_t*)0x7fff001fedde = t963;
    *(uint8_t*)0x7fff001feddd = t964;
    *(uint8_t*)0x7fff001feddc = t965;
    *(uint8_t*)0x7fff001feddb = t966;
    *(uint8_t*)0x7fff001fedda = t967;
    *(uint8_t*)0x7fff001fedd9 = t968;
    *(uint64_t*)0x7fff001fedd8 = v11132;

    // 0x141c9773d: mov ecx, r13d
    *(bytes<0>*)<sym> = t902;

    // 0x141c97762: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t969;
    *(uint8_t*)0x7fff001fedce = t970;
    *(uint8_t*)0x7fff001fedcd = t971;
    *(uint8_t*)0x7fff001fedcc = t972;
    *(uint8_t*)0x7fff001fedcb = t973;
    *(uint8_t*)0x7fff001fedca = t974;
    *(uint8_t*)0x7fff001fedc9 = t975;
    *(uint64_t*)0x7fff001fedc8 = v11161;

    // 0x141c97793: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t976;
    *(uint8_t*)0x7fff001fede6 = t977;
    *(uint8_t*)0x7fff001fede5 = t978;
    *(uint8_t*)0x7fff001fede4 = t979;
    *(uint8_t*)0x7fff001fede3 = t935;
    *(uint8_t*)0x7fff001fede2 = t936;
    *(uint8_t*)0x7fff001fede1 = t937;
    *(uint64_t*)0x7fff001fede0 = v11269;

    // 0x141c977b2: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t980;
    *(uint8_t*)0x7fff001fedee = t981;
    *(uint8_t*)0x7fff001feded = t982;
    *(uint8_t*)0x7fff001fedec = t983;
    *(uint8_t*)0x7fff001fedeb = t945;
    *(uint8_t*)0x7fff001fedea = t946;
    *(uint8_t*)0x7fff001fede9 = t947;
    *(uint64_t*)0x7fff001fede8 = v11309;

    // 0x141c9783a: or ebx, r8d
    *(bytes<0>*)<sym> = t984;

    // 0x141c9783d: cmp rdx, rsi
    *(bytes<0>*)<sym> = t985;

    // 0x141c97840: adc r14d, r8d
    *(bytes<0>*)<sym> = t986;

    // 0x141c97846: cmp rdx, rax
    *(bytes<0>*)<sym> = v11489;

    // 0x141c97849: sbb r14d, ebx
    *(bytes<0>*)<sym> = t987;

    // 0x141c97861: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = t988;
    *(uint8_t*)0x7fff001ff00e = t989;
    *(uint8_t*)0x7fff001ff00d = t990;
    *(uint8_t*)0x7fff001ff00c = t991;
    *(uint8_t*)0x7fff001ff00b = t992;
    *(uint8_t*)0x7fff001ff00a = t993;
    *(uint8_t*)0x7fff001ff009 = t994;
    *(uint64_t*)0x7fff001ff008 = v11569;

    // 0x141c9786c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t995;
    *(uint8_t*)0x7fff001fedae = t996;
    *(uint8_t*)0x7fff001fedad = t997;
    *(uint8_t*)0x7fff001fedac = t998;
    *(uint8_t*)0x7fff001fedab = t999;
    *(uint8_t*)0x7fff001fedaa = t1000;
    *(uint8_t*)0x7fff001feda9 = t1001;
    *(uint64_t*)0x7fff001feda8 = v11589;

    // 0x141c97878: or eax, edi
    *(bytes<0>*)<sym> = t1002;

    // 0x141c9787a: add r12d, edi
    *(bytes<0>*)<sym> = t1002;

    // 0x141c9788d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1003;
    *(uint8_t*)0x7fff001fee16 = t1004;
    *(uint8_t*)0x7fff001fee15 = t1005;
    *(uint8_t*)0x7fff001fee14 = t1006;
    *(uint8_t*)0x7fff001fee13 = t1007;
    *(uint8_t*)0x7fff001fee12 = t1008;
    *(uint8_t*)0x7fff001fee11 = t1009;
    *(uint64_t*)0x7fff001fee10 = v11642;

    // 0x141c97894: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t1010;
    *(uint8_t*)0x7fff001fed8e = t1011;
    *(uint8_t*)0x7fff001fed8d = t1012;
    *(uint8_t*)0x7fff001fed8c = t1013;
    *(uint8_t*)0x7fff001fed8b = t908;
    *(uint8_t*)0x7fff001fed8a = t909;
    *(uint8_t*)0x7fff001fed89 = t910;
    *(uint64_t*)0x7fff001fed88 = v11661;

    // 0x141c978a2: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t1014;
    *(uint8_t*)0x7fff001fedb6 = t1015;
    *(uint8_t*)0x7fff001fedb5 = t1016;
    *(uint8_t*)0x7fff001fedb4 = t1017;
    *(uint8_t*)0x7fff001fedb3 = t1018;
    *(uint8_t*)0x7fff001fedb2 = t1019;
    *(uint8_t*)0x7fff001fedb1 = t1020;
    *(uint64_t*)0x7fff001fedb0 = v11686;

    // 0x141c978b0: and esi, edx
    *(bytes<0>*)<sym> = t1021;

    // 0x141c978cf: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t1022;

    // 0x141c978d3: or r11d, eax
    *(bytes<0>*)<sym> = t1022;

    // 0x141c978d8: cmp ebx, esi
    *(bytes<0>*)<sym> = t1023;

    // 0x141c978e0: cmp r12d, esi
    *(bytes<0>*)<sym> = t1023;

    // 0x141c978e6: add r8d, edi
    *(bytes<0>*)<sym> = t1024;

    // 0x141c978ec: and esi, edx
    *(bytes<0>*)<sym> = t1025;

    // 0x141c978ee: sub r8d, r11d
    *(bytes<0>*)<sym> = t1026;

    // 0x141c978f1: sub r8d, ebx
    *(bytes<0>*)<sym> = t1027;

    // 0x141c978f4: and edx, r8d
    *(bytes<0>*)<sym> = t1028;

    // 0x141c9790c: or r13d, r8d
    *(bytes<0>*)<sym> = t1029;

    // 0x141c97911: cmp r10d, esi
    *(bytes<0>*)<sym> = t1030;

    // 0x141c97917: add eax, edi
    *(bytes<0>*)<sym> = t1031;

    // 0x141c9791c: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t1032;

    // 0x141c97925: and r10d, edi
    *(bytes<0>*)<sym> = t1033;

    // 0x141c97928: or r10d, ecx
    *(bytes<0>*)<sym> = t1034;

    // 0x141c9792d: cmp edx, esi
    *(bytes<0>*)<sym> = t1035;

    // 0x141c9793a: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t1036;
    *(uint8_t*)0x7fff001fee46 = t1037;
    *(uint8_t*)0x7fff001fee45 = t1038;
    *(uint8_t*)0x7fff001fee44 = t1039;
    *(uint8_t*)0x7fff001fee43 = t1040;
    *(uint8_t*)0x7fff001fee42 = t1041;
    *(uint8_t*)0x7fff001fee41 = t1042;
    *(uint64_t*)0x7fff001fee40 = v11963;

    // 0x141c9793d: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t1043;
    *(uint8_t*)0x7fff001fee4e = t1044;
    *(uint8_t*)0x7fff001fee4d = t1045;
    *(uint8_t*)0x7fff001fee4c = t1046;
    *(uint8_t*)0x7fff001fee4b = t1047;
    *(uint8_t*)0x7fff001fee4a = t1048;
    *(uint8_t*)0x7fff001fee49 = t1049;
    *(uint64_t*)0x7fff001fee48 = v11341;

    // 0x141c97944: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t1050;
    *(uint8_t*)0x7fff001fee76 = t1051;
    *(uint8_t*)0x7fff001fee75 = t1052;
    *(uint8_t*)0x7fff001fee74 = t1053;
    *(uint8_t*)0x7fff001fee73 = t1054;
    *(uint8_t*)0x7fff001fee72 = t1055;
    *(uint8_t*)0x7fff001fee71 = t1056;
    *(uint64_t*)0x7fff001fee70 = v11447;

    // 0x141c9794b: add r11d, ebx
    *(bytes<0>*)<sym> = t1057;

    // 0x141c9794e: neg r11d
    *(bytes<0>*)<sym> = t1058;

    // 0x141c97953: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t1059;

    // 0x141c9795d: and ecx, ebx
    *(bytes<0>*)<sym> = t1060;

    // 0x141c9795f: or ecx, eax
    *(bytes<0>*)<sym> = t1061;

    // 0x141c97961: add ecx, r13d
    *(bytes<0>*)<sym> = t1062;

    // 0x141c97964: add r14d, r8d
    *(bytes<0>*)<sym> = t1029;

    // 0x141c97967: add r14d, r10d
    *(bytes<0>*)<sym> = t1063;

    // 0x141c9796a: sub r14d, ecx
    *(bytes<0>*)<sym> = t1064;

    // 0x141c979b6: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1065;
    *(uint8_t*)0x7fff001fef2e = t1066;
    *(uint8_t*)0x7fff001fef2d = t1067;
    *(uint8_t*)0x7fff001fef2c = t1068;
    *(uint8_t*)0x7fff001fef2b = t1069;
    *(uint8_t*)0x7fff001fef2a = t1070;
    *(uint8_t*)0x7fff001fef29 = t1071;
    *(uint64_t*)0x7fff001fef28 = v12172;

    // 0x141c97a21: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1072;
    *(uint8_t*)0x7fff001fef36 = t1073;
    *(uint8_t*)0x7fff001fef35 = t1074;
    *(uint8_t*)0x7fff001fef34 = t1075;
    *(uint8_t*)0x7fff001fef33 = t1076;
    *(uint8_t*)0x7fff001fef32 = t1077;
    *(uint8_t*)0x7fff001fef31 = t1078;
    *(uint64_t*)0x7fff001fef30 = v12293;

    // 0x141c97a86: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1079;
    *(uint8_t*)0x7fff001fef96 = t1080;
    *(uint8_t*)0x7fff001fef95 = t1081;
    *(uint8_t*)0x7fff001fef94 = t1082;
    *(uint8_t*)0x7fff001fef93 = t1083;
    *(uint8_t*)0x7fff001fef92 = t1084;
    *(uint8_t*)0x7fff001fef91 = t1085;
    *(uint64_t*)0x7fff001fef90 = v12430;

    // 0x141c97b03: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t1086;
    *(uint8_t*)0x7fff001fef9e = t1087;
    *(uint8_t*)0x7fff001fef9d = t1088;
    *(uint8_t*)0x7fff001fef9c = t1089;
    *(uint8_t*)0x7fff001fef9b = t1090;
    *(uint8_t*)0x7fff001fef9a = t1091;
    *(uint8_t*)0x7fff001fef99 = t1092;
    *(uint64_t*)0x7fff001fef98 = v12570;

    // 0x141c97b77: mov qword ptr [r15 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t1093;
    *(uint8_t*)0x7fff001fefb6 = t1094;
    *(uint8_t*)0x7fff001fefb5 = t1095;
    *(uint8_t*)0x7fff001fefb4 = t1096;
    *(uint8_t*)0x7fff001fefb3 = t1097;
    *(uint8_t*)0x7fff001fefb2 = t1098;
    *(uint8_t*)0x7fff001fefb1 = t1099;
    *(uint64_t*)0x7fff001fefb0 = v12713;

    // 0x141c97b96: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1100;
    *(uint8_t*)0x7fff001fefde = t1101;
    *(uint8_t*)0x7fff001fefdd = t1102;
    *(uint8_t*)0x7fff001fefdc = t1103;
    *(uint8_t*)0x7fff001fefdb = t1104;
    *(uint8_t*)0x7fff001fefda = t1105;
    *(uint8_t*)0x7fff001fefd9 = t1106;
    *(uint64_t*)0x7fff001fefd8 = v12742;

    // 0x14047290b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x140472910;

    // 0x140472918: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x14047291c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1107;
    *(uint8_t*)0x7fff001feff6 = t1108;
    *(uint8_t*)0x7fff001feff5 = t1109;
    *(uint8_t*)0x7fff001feff4 = t1110;
    *(uint8_t*)0x7fff001feff3 = t1111;
    *(uint8_t*)0x7fff001feff2 = t1112;
    *(uint8_t*)0x7fff001feff1 = t1113;
    *(uint64_t*)0x7fff001feff0 = v12945;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1114;
    *(uint8_t*)0x7fff001fefee = t1115;
    *(uint8_t*)0x7fff001fefed = t1116;
    *(uint8_t*)0x7fff001fefec = t1117;
    *(uint8_t*)0x7fff001fefeb = t1118;
    *(uint8_t*)0x7fff001fefea = t1119;
    *(uint8_t*)0x7fff001fefe9 = t1120;
    *(uint64_t*)0x7fff001fefe8 = v12953;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1121;
    *(uint8_t*)0x7fff001fefe6 = t1122;
    *(uint8_t*)0x7fff001fefe5 = t1123;
    *(uint8_t*)0x7fff001fefe4 = t1124;
    *(uint8_t*)0x7fff001fefe3 = t1125;
    *(uint8_t*)0x7fff001fefe2 = t1126;
    *(uint8_t*)0x7fff001fefe1 = t1127;
    *(uint64_t*)0x7fff001fefe0 = v12985;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1128;
    *(uint8_t*)0x7fff001fefde = t1129;
    *(uint8_t*)0x7fff001fefdd = t1130;
    *(uint8_t*)0x7fff001fefdc = t1131;
    *(uint8_t*)0x7fff001fefdb = t1132;
    *(uint8_t*)0x7fff001fefda = t1133;
    *(uint8_t*)0x7fff001fefd9 = t1134;
    *(uint64_t*)0x7fff001fefd8 = v12983;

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
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;
```
