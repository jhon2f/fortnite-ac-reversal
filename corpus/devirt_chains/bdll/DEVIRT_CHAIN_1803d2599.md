# Devirtualized pseudocode — chain bdll_1803d2599

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d2599` |
| seed | `0xa99ba5afb0b8a043` |
| insns_emulated | `4000` |
| expected_insns | `1045` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x96c4027200b5b439` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2278 |
| raw mem_writes | 5405 |
| stmts after lifting | 7683 |
| constant-only writes before fold | 5653 |
| constant-only writes after fold  | 5653 |
| byte-stores coalesced | 238 |
| stmts killed by DCE | 4958 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x4d993da04326c6f
   rcx = 0x8ae7cb63a3c01312
   rdx = 0x528bd84ffdbd3da9
   r12 = 0x883e7293680fcef1
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x96c4027200b5b43b
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2875)
    t2 = zext<?>(v2880)
    t3 = zext<?>(v2883)
    t4 = zext<?>(v2891)
    t5 = (v2878 >> 0x16)
    t6 = zext<?>(v2906)
    t7 = zext<?>(v2909)
    t8 = zext<?>(v2927)
    t9 = zext<?>(v2930)
   t10 = (v2931 << 0x16)
   t11 = (v2892 | v2941)
   t12 = zext<?>(v2957)
   t13 = (v2955 >> 0x2c)
   t14 = zext<?>(v2995)
   t15 = zext<?>(v2998)
   t16 = (v2999 << 0x2c)
   t17 = (v2948 & v3172)
   t18 = (v3174 | v3165)
   t19 = (v3233 - v3181)
   t20 = (v3258 - v3181)
   t21 = (v3243 + v3181)
   t22 = (v3266 - v3243)
   t23 = (v3284 + v3276)
   t24 = (v3324 - v3085)
   t25 = (v3345 + v3085)
   t26 = zext<?>(v3368)
   t27 = zext<?>(v3373)
   t28 = concat(0x0, ((v3390 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3398)
   t30 = (v3401 << 0x16)
   t31 = (v3374 | v3403)
   t32 = concat(0x0, ((v3429 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3433)
   t34 = zext<?>(v3441)
   t35 = (v3442 << 0x2c)
   t36 = (v3410 & v3457)
   t37 = (v3459 | v3450)
   t38 = (v3473 - v3466)
   t39 = (v3507 - v3466)
   t40 = (v3466 + v3494)
   t41 = (v3515 - v3494)
   t42 = (v3539 + v3531)
   t43 = (v3313 - v3549)
   t44 = (v3559 + v3549)
   t45 = zext<?>(v3599)
   t46 = zext<?>(v3608)
   t47 = concat(0x0, ((v3625 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3633)
   t49 = (v3642 << 0x16)
   t50 = (v3609 | v3644)
   t51 = concat(0x0, ((v3670 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3674)
   t53 = zext<?>(v3682)
   t54 = (v3683 << 0x2c)
   t55 = (v3651 & v3698)
   t56 = (v3700 | v3691)
   t57 = (v3716 - v3707)
   t58 = (v4399 ^ v4395)
   t59 = (v4401 * v4395)
   t60 = (v4412 >> 0x3c)
   t61 = (v4421 >> 0x20)
   t62 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t63 = (v4430 ^ v4408)
   t64 = (v4448 ^ v4446)
   t65 = (v4450 * v4446)
   t66 = (v4461 >> 0x3c)
   t67 = (v4470 >> 0x20)
   t68 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t69 = (v4444 * v4395)
   t70 = (v4479 ^ v4457)
   t71 = (v4490 * v4446)
   t72 = (v4503 ^ v4501)
   t73 = (v4505 * v4501)
   t74 = (v4516 >> 0x3c)
   t75 = (v4525 >> 0x20)
   t76 = (v4527 >> (zext<64>(extract<7:0>(v4518)) & 0x3f))
   t77 = (v4534 ^ v4512)
   t78 = (v4541 * v4501)
   t79 = (v4548 ^ v4497)
   t80 = (v4559 ^ v4552)
   t81 = (v4570 ^ v4568)
   t82 = (v4572 * v4568)
   t83 = (v4583 >> 0x3c)
   t84 = (v4592 >> 0x20)
   t85 = (v4594 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
   t86 = (v4601 ^ v4579)
   t87 = (v4608 * v4568)
   t88 = (v4615 ^ v4497)
   t89 = (v4626 ^ v4619)
   t90 = (v4486 ^ v4497)
   t91 = (v4653 + v4635)
   t92 = (v4628 | v4561)
   t93 = concat(0x0, ((v4675 == 1) ? 0x1 : 0x0))
   t94 = (v4681 ^ v4679)
   t95 = (v4683 * v4679)
   t96 = (v4694 >> 0x3c)
   t97 = (v4703 >> 0x20)
   t98 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
   t99 = (v4712 ^ v4690)
  t100 = (v4719 * v4679)
  t101 = (v4726 ^ v4497)
  t102 = concat(0x0, ((v4745 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4751)
  t104 = (v4774 ^ v4770)
  t105 = (v4776 * v4770)
  t106 = (v4787 >> 0x3c)
  t107 = (v4796 >> 0x20)
  t108 = (v4798 >> (zext<64>(extract<7:0>(v4789)) & 0x3f))
  t109 = (v4805 ^ v4783)
  t110 = (v4821 ^ v4819)
  t111 = (v4823 * v4819)
  t112 = (v4834 >> 0x3c)
  t113 = (v4843 >> 0x20)
  t114 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
  t115 = (v4812 * v4770)
  t116 = (v4852 ^ v4830)
  t117 = (v4863 * v4819)
  t118 = (v4870 ^ v4859)
  t119 = (v4883 ^ v4881)
  t120 = (v4885 * v4881)
  t121 = (v4896 >> 0x3c)
  t122 = (v4905 >> 0x20)
  t123 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
  t124 = (v4921 ^ v4874)
  t125 = (v4914 ^ v4892)
  t126 = (v4930 * v4881)
  t127 = (v4937 ^ v4859)
  t128 = (v4948 ^ v4941)
  t129 = (v4655 * v4752)
  t130 = (v4950 | v4923)
  t131 = concat(0x0, ((v4973 == 1) ? 0x1 : 0x0))
  t132 = (v4979 ^ v4977)
  t133 = (v4981 * v4977)
  t134 = (v4992 >> 0x3c)
  t135 = (v5001 >> 0x20)
  t136 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
  t137 = (v5010 ^ v4988)
  t138 = (v5017 * v4977)
  t139 = (v5024 ^ v4859)
  t140 = concat(0x0, ((v5050 == 1) ? 0x1 : 0x0))
  t141 = (v5064 ^ v5062)
  t142 = (v5066 * v5062)
  t143 = (v5077 >> 0x3c)
  t144 = (v5086 >> 0x20)
  t145 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
  t146 = zext<?>(v5102)
  t147 = (v5095 ^ v5073)
  t148 = (v5121 * v5062)
  t149 = (v5128 ^ v4859)
  t150 = (v5150 - v4957)
  t151 = (v5160 + v5152)
  t152 = (v5162 * v5103)
  t153 = (v5210 + v4957)
  t154 = (v5463 - v5214)
  t155 = (v5214 + v5473)
  t156 = (v5598 - v5596)
  t157 = (v5619 + v5600)
  t158 = (v6064 - v5596)
  t159 = (v6113 + v6098)
  t160 = (v6150 + v6142)
  t161 = (v6164 + v5214)
  t162 = (v6182 - v6174)
  t163 = (v6196 ^ v6192)
  t164 = (v6198 * v6192)
  t165 = (v6209 >> 0x3c)
  t166 = (v6218 >> 0x20)
  t167 = (v6220 >> (zext<64>(extract<7:0>(v6211)) & 0x3f))
  t168 = (v6227 ^ v6205)
  t169 = (v6243 ^ v6241)
  t170 = (v6245 * v6241)
  t171 = (v6256 >> 0x3c)
  t172 = (v6265 >> 0x20)
  t173 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
  t174 = (v6234 * v6192)
  t175 = (v6274 ^ v6252)
  t176 = (v6285 * v6241)
  t177 = (v6292 ^ v6281)
  t178 = (v6305 ^ v6303)
  t179 = (v6307 * v6303)
  t180 = (v6318 >> 0x3c)
  t181 = (v6327 >> 0x20)
  t182 = (v6329 >> (zext<64>(extract<7:0>(v6320)) & 0x3f))
  t183 = (v6343 ^ v6296)
  t184 = (v6336 ^ v6314)
  t185 = (v6352 * v6303)
  t186 = (v6359 ^ v6281)
  t187 = (v6370 ^ v6363)
  t188 = (v6372 | v6345)
  t189 = (v6388 ^ v6386)
  t190 = (v6390 * v6386)
  t191 = (v6401 >> 0x3c)
  t192 = (v6410 >> 0x20)
  t193 = (v6412 >> (zext<64>(extract<7:0>(v6403)) & 0x3f))
  t194 = (v6419 ^ v6397)
  t195 = (v6426 * v6386)
  t196 = (v6433 ^ v6281)
  t197 = (v6444 ^ v6437)
  t198 = (v6446 | v6379)
  t199 = concat(0x0, ((v6497 == 1) ? 0x1 : 0x0))
  t200 = (v6503 ^ v6501)
  t201 = (v6505 * v6501)
  t202 = (v6516 >> 0x3c)
  t203 = (v6525 >> 0x20)
  t204 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
  t205 = zext<?>(v6541)
  t206 = (v6534 ^ v6512)
  t207 = (v6549 * v6501)
  t208 = (v6556 ^ v6281)
  t209 = (v6560 - v5596)
  t210 = (v6583 - v6468)
  t211 = (v6599 + v6591)
  t212 = (v5214 + v2980)
  t213 = (v6609 + v6164)
  t214 = (v6625 + v6468)
  t215 = (v6641 + v6633)
  t216 = (v6601 * v6542)
  t217 = (v6643 + v6664)
  t218 = (v6708 >> 0x34)
  t219 = (v6710 - v6717)
  t220 = (v6651 | v6472)
  t221 = (v6719 * v6727)
  t222 = (v6734 + v6717)
  t223 = (v6746 - v6748)
  t224 = (v6750 * v6727)
  t225 = (v6758 + v6748)
  t226 = (v6770 & v6772)
  t227 = (v6774 - v6781)
  t228 = (v6783 * v6727)
  t229 = (v6791 + v6781)
  t230 = (v6194 - v6772)
  t231 = (v6803 * v6727)
  t232 = (v6811 + v6772)
  t233 = -(v6838)
  t234 = (v6840 * v6727)
  t235 = (v6848 + v6838)
  t236 = concat(extract<63:8>(v6772), 0x1)
  t237 = zext<?>(v6881)
  t238 = concat(extract<63:8>(v6882), 0x1)
  t239 = (v6975 | v6727)
  t240 = (v6977 * v6862)
  t241 = (v7000 * v6992)
  t242 = zext<?>(v7151)
  t243 = zext<?>(v7156)
  t244 = zext<?>(v7164)
  t245 = zext<?>(v7167)
  t246 = (v7175 >> 0x16)
  t247 = zext<?>(v7184)
  t248 = zext<?>(v7187)
  t249 = zext<?>(v7203)
  t250 = zext<?>(v7212)
  t251 = (v7204 << 0x16)
  t252 = (v7168 | v7220)
  t253 = (v7149 >> 0x2c)
  t254 = zext<?>(v7354)
  t255 = (v7227 & v7363)
  t256 = (v7355 << 0x2c)
  t257 = (v7365 | v7372)
  t258 = (v7386 - v7379)
  t259 = (v7388 * v7396)
  t260 = (v7398 + v7379)
  t261 = (v7410 - v7402)
  t262 = (v7412 * v7420)
  t263 = (v7428 - v7402)
  t264 = (v7402 + v7422)
  t265 = (v7430 - v7422)
  t266 = (v7454 + v7446)
  t267 = (v7573 - v7438)
  t268 = (v7587 - v7477)
  t269 = (v7611 - v7438)
  t270 = (v7613 + v6098)
  t271 = (v7621 + v6057)
  t272 = (v7438 + v7477)
  t273 = (v7629 - v7477)
  t274 = (v7669 + v7661)
  t275 = (v7704 + v4635)
  t276 = (v7706 * v7396)
  t277 = (v7720 - v7718)
  t278 = (v7722 - v7714)
  t279 = (v7738 + v7730)
  t280 = (v7740 * v7420)
  t281 = (v7748 + v7714)
  t282 = (v7760 - v7752)
  t283 = (v7770 + v7762)
  t284 = (v7782 + v7752)
  t285 = (v7798 + v7790)
  t286 = (v7831 * v7396)
  t287 = (v7837 * v7396)
  t288 = (v7843 + v7839)
  t289 = (v7845 * v7420)
  t290 = (v7839 - v7853)
  t291 = (v7865 + v7857)
  t292 = (v7857 - v7875)
  t293 = (v7887 + v7879)
  t294 = (v7909 + v7901)
  t295 = (v7931 + v7923)
  t296 = (v7923 - v7941)
  t297 = (v7953 + v7945)
  t298 = (v7955 * v6542)
  t299 = (v7833 + v7718)
  t300 = (v7967 + v7853)
  t301 = (v7975 + v7875)
  t302 = (v7999 + v7941)
  t303 = (v8007 + v7963)
  t304 = (v8015 + v7251)
  t305 = (v8031 + v8023)
  t306 = (v8241 * v8239)
  t307 = (v8247 >> 0x20)
  t308 = (v8256 >> 0x3c)
  t309 = (v8249 >> (zext<64>(extract<7:0>(v8258)) & 0x3f))
  t310 = (v8265 ^ v8243)
  t311 = (v8276 * v8239)
  t312 = (v8283 ^ v8233)
  t313 = (v8229 << 0x34)
  t314 = (v8294 | v8085)
  t315 = (v8308 * v8287)
  t316 = (v8314 ^ v8310)
  t317 = (v8272 * v8287)
  t318 = (v8343 ^ v8235)
  t319 = zext<?>(v8365)
  t320 = zext<?>(v8370)
  t321 = (v8378 << (zext<64>(extract<7:0>(v8370)) & 0x3f))
  t322 = (v9437 + v9654)
  t323 = (v9692 - v9356)
  t324 = (v9821 - v9356)
  t325 = (v9834 + v9814)
  t326 = (v9842 - v9850)
  t327 = (v9862 + v9854)
  t328 = (v9850 + v9356)
  t329 = (v10080 - v10082)
  t330 = (v10092 + v10084)
  t331 = (v10094 - v10073)
  t332 = (v10084 + v10242)
  t333 = (v10244 - v10073)
  t334 = (v10252 - v10238)
  t335 = (v10073 + v10082)
  t336 = (v10268 + v10238)
  t337 = (v10669 & v10667)
  t338 = (0x10 + v9435)
  t339 = (v10678 & v10667)
  t340 = (v9435 >> 0x2a)
  t341 = zext<?>(v10702)
  t342 = (v10703 << 0x2a)
  t343 = (v10711 | v10680)
  t344 = (v10943 - v10718)
  t345 = (v11061 + v10718)
  t346 = (v11081 - v10650)
  t347 = zext<?>(v12254)
  t348 = concat(extract<63:8>(v12257), ~(v5118))
  t349 = zext<?>(v12262)
  t350 = zext<?>(v12265)
  t351 = (v12242 * v12273)
  t352 = (v12337 + v12345)
  t353 = (v12428 * v12273)
  t354 = (v12725 ^ v12721)
  t355 = (v12727 * v12721)
  t356 = (v12738 >> 0x3c)
  t357 = (v12747 >> 0x20)
  t358 = (v12749 >> (zext<64>(extract<7:0>(v12740)) & 0x3f))
  t359 = (v12765 ^ v12763)
  t360 = (v12767 * v12763)
  t361 = (v12778 >> 0x3c)
  t362 = (v12787 >> 0x20)
  t363 = (v12789 >> (zext<64>(extract<7:0>(v12780)) & 0x3f))
  t364 = (v12756 ^ v12734)
  t365 = (v12803 * v12721)
  t366 = (v12796 ^ v12774)
  t367 = (v12814 * v12763)
  t368 = (v12810 ^ v12821)
  t369 = (v12832 ^ v12825)
  t370 = (v12843 ^ v12841)
  t371 = (v12845 * v12841)
  t372 = (v12856 >> 0x3c)
  t373 = (v12865 >> 0x20)
  t374 = (v12867 >> (zext<64>(extract<7:0>(v12858)) & 0x3f))
  t375 = (v12874 ^ v12852)
  t376 = (v12881 * v12841)
  t377 = (v12888 ^ v12821)
  t378 = (v12899 ^ v12892)
  t379 = (v12910 ^ v12908)
  t380 = (v12912 * v12908)
  t381 = (v12923 >> 0x3c)
  t382 = (v12932 >> 0x20)
  t383 = (v12934 >> (zext<64>(extract<7:0>(v12925)) & 0x3f))
  t384 = (v12901 | v12834)
  t385 = (v12941 ^ v12919)
  t386 = (v12955 * v12908)
  t387 = (v12962 ^ v12821)
  t388 = (v12973 ^ v12966)
  t389 = (v12436 - v13012)
  t390 = (v12975 | v12948)
  t391 = concat(0x0, ((v13084 == 1) ? 0x1 : 0x0))
  t392 = (v13109 ^ v13107)
  t393 = (v13111 * v13107)
  t394 = (v13122 >> 0x3c)
  t395 = (v13131 >> 0x20)
  t396 = (v13133 >> (zext<64>(extract<7:0>(v13124)) & 0x3f))
  t397 = (v13140 ^ v13118)
  t398 = (v13154 * v13107)
  t399 = (v13161 ^ v12821)
  t400 = (v12533 + v13165)
  t401 = (v13217 + v13209)
  t402 = (v13398 - v13086)
  t403 = (v13400 - v13323)
  t404 = (v13458 + v9252)
  t405 = (v13460 - v13472)
  t406 = (v13491 - v13472)
  t407 = (v13493 - v13487)
  t408 = (v13513 + v13487)
  t409 = (v13529 + v13521)
  t410 = (v13547 ^ v13545)
  t411 = (v13549 * v13545)
  t412 = (v13560 >> 0x3c)
  t413 = (v13569 >> 0x20)
  t414 = (v13571 >> (zext<64>(extract<7:0>(v13562)) & 0x3f))
  t415 = (v13578 ^ v13556)
  t416 = (v13604 * v13545)
  t417 = (v13617 ^ v13615)
  t418 = (v13621 * v13615)
  t419 = (v13632 >> 0x3c)
  t420 = (v13641 >> 0x20)
  t421 = (v13643 >> (zext<64>(extract<7:0>(v13634)) & 0x3f))
  t422 = (v13650 ^ v13628)
  t423 = (v13657 * v13615)
  t424 = (v13664 ^ v13611)
  t425 = (v13675 ^ v13668)
  t426 = (v13686 ^ v13684)
  t427 = (v13688 * v13684)
  t428 = (v13699 >> 0x3c)
  t429 = (v13708 >> 0x20)
  t430 = (v13710 >> (zext<64>(extract<7:0>(v13701)) & 0x3f))
  t431 = (v13717 ^ v13695)
  t432 = (v13724 * v13684)
  t433 = (v13731 ^ v13611)
  t434 = (v13742 ^ v13735)
  t435 = (v13753 ^ v13751)
  t436 = (v13755 * v13751)
  t437 = (v13766 >> 0x3c)
  t438 = (v13762 >> 0x20)
  t439 = (v13777 >> (zext<64>(extract<7:0>(v13770)) & 0x3f))
  t440 = (v13744 | v13677)
  t441 = (v13784 ^ v13768)
  t442 = (v13798 * v13751)
  t443 = (v13805 ^ v13611)
  t444 = (v13816 ^ v13809)
  t445 = (v13825 - v13827)
  t446 = (v13818 | v13791)
  t447 = concat(0x0, ((v13853 == 0) ? 0x1 : 0x0))
  t448 = (v13992 - v13906)
  t449 = (v13994 - v13930)
  t450 = (v14125 - v14118)
  t451 = (v14127 + v14135)
  t452 = (v14145 + v14118)
  t453 = (v14159 - v14149)
  t454 = (v14174 + v14166)
  t455 = (v14192 - v14149)
  t456 = (v14215 + v14207)
  t457 = (v14249 - v14149)
  t458 = (v14275 + v14135)
  t459 = (v14315 + v14307)
  t460 = (v15283 + v11773)
  t461 = (v15317 - v15315)
  t462 = (v15331 * v15315)
  t463 = (v15378 + v13165)
  t464 = extract<63:56>(v2059)
  t465 = extract<55:48>(v2059)
  t466 = extract<47:40>(v2059)
  t467 = extract<39:32>(v2059)
  t468 = extract<31:24>(v2059)
  t469 = extract<23:16>(v2059)
  t470 = extract<15:8>(v2059)
  t471 = extract<63:56>(v2050)
  t472 = extract<55:48>(v2050)
  t473 = extract<47:40>(v2050)
  t474 = extract<39:32>(v2050)
  t475 = extract<31:24>(v2050)
  t476 = extract<23:16>(v2050)
  t477 = extract<15:8>(v2050)
  t478 = extract<63:56>(v2056)
  t479 = extract<55:48>(v2056)
  t480 = extract<47:40>(v2056)
  t481 = extract<39:32>(v2056)
  t482 = extract<31:24>(v2056)
  t483 = extract<23:16>(v2056)
  t484 = extract<15:8>(v2056)
  t485 = extract<63:56>(v2048)
  t486 = extract<55:48>(v2048)
  t487 = extract<47:40>(v2048)
  t488 = extract<39:32>(v2048)
  t489 = extract<31:24>(v2048)
  t490 = extract<23:16>(v2048)
  t491 = extract<15:8>(v2048)
  t492 = extract<63:56>(v2049)
  t493 = extract<55:48>(v2049)
  t494 = extract<47:40>(v2049)
  t495 = extract<39:32>(v2049)
  t496 = extract<31:24>(v2049)
  t497 = extract<23:16>(v2049)
  t498 = extract<15:8>(v2049)
  t499 = extract<63:56>(v2055)
  t500 = extract<55:48>(v2055)
  t501 = extract<47:40>(v2055)
  t502 = extract<39:32>(v2055)
  t503 = extract<31:24>(v2055)
  t504 = extract<23:16>(v2055)
  t505 = extract<15:8>(v2055)
  t506 = extract<63:56>(v2054)
  t507 = extract<55:48>(v2054)
  t508 = extract<47:40>(v2054)
  t509 = extract<39:32>(v2054)
  t510 = extract<31:24>(v2054)
  t511 = extract<23:16>(v2054)
  t512 = extract<15:8>(v2054)
  t513 = extract<63:56>(v2051)
  t514 = extract<55:48>(v2051)
  t515 = extract<47:40>(v2051)
  t516 = extract<39:32>(v2051)
  t517 = extract<31:24>(v2051)
  t518 = extract<23:16>(v2051)
  t519 = extract<15:8>(v2051)
  t520 = extract<63:56>(v2247)
  t521 = extract<55:48>(v2247)
  t522 = extract<47:40>(v2247)
  t523 = extract<39:32>(v2247)
  t524 = extract<31:24>(v2247)
  t525 = extract<23:16>(v2247)
  t526 = extract<15:8>(v2247)
  t527 = extract<63:56>(v2058)
  t528 = extract<55:48>(v2058)
  t529 = extract<47:40>(v2058)
  t530 = extract<39:32>(v2058)
  t531 = extract<31:24>(v2058)
  t532 = extract<23:16>(v2058)
  t533 = extract<15:8>(v2058)
  t534 = extract<63:56>(v2053)
  t535 = extract<55:48>(v2053)
  t536 = extract<47:40>(v2053)
  t537 = extract<39:32>(v2053)
  t538 = extract<31:24>(v2053)
  t539 = extract<23:16>(v2053)
  t540 = extract<15:8>(v2053)
  t541 = extract<63:56>(v2057)
  t542 = extract<55:48>(v2057)
  t543 = extract<47:40>(v2057)
  t544 = extract<39:32>(v2057)
  t545 = extract<31:24>(v2057)
  t546 = extract<23:16>(v2057)
  t547 = extract<15:8>(v2057)
  t548 = extract<31:0>((0x10 + v2828))
  t549 = extract<31:0>(v2828)
  t550 = (v2880 & 0x3fffff)
  t551 = (v2875 & 0x3fffff)
  t552 = extract<31:0>(v2899)
  t553 = (v2906 & 0x3fffff)
  t554 = (v2891 - v2883)
  t555 = (v2927 + zext<?>(v2921))
  t556 = (v2930 & 0x3fffff)
  t557 = (v2957 - v2909)
  t558 = extract<31:0>(v2965)
  t559 = (v2995 + zext<?>(v2974))
  t560 = extract<63:56>(v3007)
  t561 = extract<55:48>(v3007)
  t562 = extract<47:40>(v3007)
  t563 = extract<39:32>(v3007)
  t564 = extract<31:24>(v3007)
  t565 = extract<23:16>(v3007)
  t566 = extract<15:8>(v3007)
  t567 = extract<63:56>(v3020)
  t568 = extract<55:48>(v3020)
  t569 = extract<47:40>(v3020)
  t570 = extract<39:32>(v3020)
  t571 = extract<31:24>(v3020)
  t572 = extract<23:16>(v3020)
  t573 = extract<15:8>(v3020)
  t574 = extract<63:56>(v3046)
  t575 = extract<55:48>(v3046)
  t576 = extract<47:40>(v3046)
  t577 = extract<39:32>(v3046)
  t578 = extract<31:24>(v3046)
  t579 = extract<23:16>(v3046)
  t580 = extract<15:8>(v3046)
  t581 = extract<63:56>(v3059)
  t582 = extract<55:48>(v3059)
  t583 = extract<47:40>(v3059)
  t584 = extract<39:32>(v3059)
  t585 = extract<31:24>(v3059)
  t586 = extract<23:16>(v3059)
  t587 = extract<15:8>(v3059)
  t588 = extract<63:56>(v3072)
  t589 = extract<55:48>(v3072)
  t590 = extract<47:40>(v3072)
  t591 = extract<39:32>(v3072)
  t592 = extract<31:24>(v3072)
  t593 = extract<23:16>(v3072)
  t594 = extract<15:8>(v3072)
  t595 = extract<63:56>(v3087)
  t596 = extract<55:48>(v3087)
  t597 = extract<47:40>(v3087)
  t598 = extract<39:32>(v3087)
  t599 = extract<31:24>(v3087)
  t600 = extract<23:16>(v3087)
  t601 = extract<15:8>(v3087)
  t602 = extract<63:56>(v3102)
  t603 = extract<55:48>(v3102)
  t604 = extract<47:40>(v3102)
  t605 = extract<39:32>(v3102)
  t606 = extract<31:24>(v3102)
  t607 = extract<23:16>(v3102)
  t608 = extract<15:8>(v3102)
  t609 = extract<63:56>(v3115)
  t610 = extract<55:48>(v3115)
  t611 = extract<47:40>(v3115)
  t612 = extract<39:32>(v3115)
  t613 = extract<31:24>(v3115)
  t614 = extract<23:16>(v3115)
  t615 = extract<15:8>(v3115)
  t616 = extract<63:56>(v3085)
  t617 = extract<55:48>(v3085)
  t618 = extract<47:40>(v3085)
  t619 = extract<39:32>(v3085)
  t620 = extract<31:24>(v3085)
  t621 = extract<23:16>(v3085)
  t622 = extract<15:8>(v3085)
  t623 = extract<63:56>(v3349)
  t624 = extract<55:48>(v3349)
  t625 = extract<47:40>(v3349)
  t626 = extract<39:32>(v3349)
  t627 = extract<31:24>(v3349)
  t628 = extract<23:16>(v3349)
  t629 = extract<15:8>(v3349)
  t630 = extract<31:0>((0x18 + v2828))
  t631 = (v3368 & 0x3fffff)
  t632 = (v3373 - 0x18)
  t633 = extract<31:0>((v3396 + v2899))
  t634 = (v3398 & 0x3fffff)
  t635 = (extract<31:0>(v3431) & extract<31:0>(v3396))
  t636 = (v3433 + extract<31:0>(v2965))
  t637 = extract<63:56>(v3563)
  t638 = extract<55:48>(v3563)
  t639 = extract<47:40>(v3563)
  t640 = extract<39:32>(v3563)
  t641 = extract<31:24>(v3563)
  t642 = extract<23:16>(v3563)
  t643 = extract<15:8>(v3563)
  t644 = (extract<31:0>(v2828) + 0x20)
  t645 = (v3599 & 0x3fffff)
  t646 = (v3608 - 0x20)
  t647 = (extract<31:0>(v2899) + extract<31:0>(v3631))
  t648 = (v3633 & 0x3fffff)
  t649 = (extract<31:0>(v3672) & extract<31:0>(v3631))
  t650 = (v3674 + extract<31:0>(v2965))
  t651 = extract<63:56>(v4635)
  t652 = extract<55:48>(v4635)
  t653 = extract<47:40>(v4635)
  t654 = extract<39:32>(v4635)
  t655 = extract<31:24>(v4635)
  t656 = extract<23:16>(v4635)
  t657 = extract<15:8>(v4635)
  t658 = (v4730 - v4737)
  t659 = (extract<31:0>(v4749) & extract<31:0>(v4677))
  t660 = extract<63:56>(v4752)
  t661 = extract<55:48>(v4752)
  t662 = extract<47:40>(v4752)
  t663 = extract<39:32>(v4752)
  t664 = extract<31:24>(v4751)
  t665 = extract<23:16>(v4751)
  t666 = extract<15:8>(v4751)
  t667 = (v5028 - v5035)
  t668 = (extract<31:0>(v5060) & extract<31:0>(v4975))
  t669 = extract<63:56>(v5103)
  t670 = extract<55:48>(v5103)
  t671 = extract<47:40>(v5103)
  t672 = extract<39:32>(v5103)
  t673 = extract<31:24>(v5102)
  t674 = extract<23:16>(v5102)
  t675 = extract<15:8>(v5102)
  t676 = extract<63:56>(v5132)
  t677 = extract<55:48>(v5132)
  t678 = extract<47:40>(v5132)
  t679 = extract<39:32>(v5132)
  t680 = extract<31:24>(v5132)
  t681 = extract<23:16>(v5132)
  t682 = extract<15:8>(v5132)
  t683 = extract<63:56>(v5596)
  t684 = extract<55:48>(v5596)
  t685 = extract<47:40>(v5596)
  t686 = extract<39:32>(v5596)
  t687 = extract<31:24>(v5596)
  t688 = extract<23:16>(v5596)
  t689 = extract<15:8>(v5596)
  t690 = (extract<31:0>(v6499) & 0x1)
  t691 = extract<63:56>(v6542)
  t692 = extract<55:48>(v6542)
  t693 = extract<47:40>(v6542)
  t694 = extract<39:32>(v6542)
  t695 = extract<31:24>(v6541)
  t696 = extract<23:16>(v6541)
  t697 = extract<15:8>(v6541)
  t698 = extract<63:56>(v6668)
  t699 = extract<55:48>(v6668)
  t700 = extract<47:40>(v6668)
  t701 = extract<39:32>(v6668)
  t702 = extract<31:24>(v6668)
  t703 = extract<23:16>(v6668)
  t704 = extract<15:8>(v6668)
  t705 = extract<63:56>(v6815)
  t706 = extract<55:48>(v6815)
  t707 = extract<47:40>(v6815)
  t708 = extract<39:32>(v6815)
  t709 = extract<31:24>(v6815)
  t710 = extract<23:16>(v6815)
  t711 = extract<15:8>(v6815)
  t712 = extract<31:0>(v6879)
  t713 = extract<31:0>(v7149)
  t714 = (v7151 & 0x3fffff)
  t715 = extract<31:0>((0x8 + v7149))
  t716 = (v7164 & 0x3fffff)
  t717 = extract<31:0>(v7177)
  t718 = (v7184 & 0x3fffff)
  t719 = (v7167 - v7156)
  t720 = (extract<31:0>(v7177) + zext<?>(v7197))
  t721 = (0x3fffff & v7203)
  t722 = (v7212 - v7187)
  t723 = extract<63:56>(v7251)
  t724 = extract<55:48>(v7251)
  t725 = extract<47:40>(v7251)
  t726 = extract<39:32>(v7251)
  t727 = extract<31:24>(v7251)
  t728 = extract<23:16>(v7251)
  t729 = extract<15:8>(v7251)
  t730 = extract<63:56>(v6738)
  t731 = extract<55:48>(v6738)
  t732 = extract<47:40>(v6738)
  t733 = extract<39:32>(v6738)
  t734 = extract<31:24>(v6738)
  t735 = extract<23:16>(v6738)
  t736 = extract<15:8>(v6738)
  t737 = extract<63:56>(v6762)
  t738 = extract<55:48>(v6762)
  t739 = extract<47:40>(v6762)
  t740 = extract<39:32>(v6762)
  t741 = extract<31:24>(v6762)
  t742 = extract<23:16>(v6762)
  t743 = extract<15:8>(v6762)
  t744 = extract<63:56>(v6795)
  t745 = extract<55:48>(v6795)
  t746 = extract<47:40>(v6795)
  t747 = extract<39:32>(v6795)
  t748 = extract<31:24>(v6795)
  t749 = extract<23:16>(v6795)
  t750 = extract<15:8>(v6795)
  t751 = extract<63:56>(v7297)
  t752 = extract<55:48>(v7297)
  t753 = extract<47:40>(v7297)
  t754 = extract<39:32>(v7297)
  t755 = extract<31:24>(v7297)
  t756 = extract<23:16>(v7297)
  t757 = extract<15:8>(v7297)
  t758 = extract<63:56>(v6852)
  t759 = extract<55:48>(v6852)
  t760 = extract<47:40>(v6852)
  t761 = extract<39:32>(v6852)
  t762 = extract<31:24>(v6852)
  t763 = extract<23:16>(v6852)
  t764 = extract<15:8>(v6852)
  t765 = extract<63:56>(v7139)
  t766 = extract<55:48>(v7139)
  t767 = extract<47:40>(v7139)
  t768 = extract<39:32>(v7139)
  t769 = extract<31:24>(v7139)
  t770 = extract<23:16>(v7139)
  t771 = extract<15:8>(v7139)
  t772 = extract<63:56>(v7011)
  t773 = extract<55:48>(v7011)
  t774 = extract<47:40>(v7011)
  t775 = extract<39:32>(v7011)
  t776 = extract<31:24>(v7011)
  t777 = extract<23:16>(v7011)
  t778 = extract<15:8>(v7011)
  t779 = (extract<31:0>(v7234) + zext<?>(v7243))
  t780 = extract<63:56>(v7685)
  t781 = extract<55:48>(v7685)
  t782 = extract<47:40>(v7685)
  t783 = extract<39:32>(v7685)
  t784 = extract<31:24>(v7685)
  t785 = extract<23:16>(v7685)
  t786 = extract<15:8>(v7685)
  t787 = extract<63:56>(v7812)
  t788 = extract<55:48>(v7812)
  t789 = extract<47:40>(v7812)
  t790 = extract<39:32>(v7812)
  t791 = extract<31:24>(v7812)
  t792 = extract<23:16>(v7812)
  t793 = extract<15:8>(v7812)
  t794 = extract<63:56>(v8091)
  t795 = extract<55:48>(v8091)
  t796 = extract<47:40>(v8091)
  t797 = extract<39:32>(v8091)
  t798 = extract<31:24>(v8091)
  t799 = extract<23:16>(v8091)
  t800 = extract<15:8>(v8091)
  t801 = extract<63:56>(v8095)
  t802 = extract<55:48>(v8095)
  t803 = extract<47:40>(v8095)
  t804 = extract<39:32>(v8095)
  t805 = extract<31:24>(v8095)
  t806 = extract<23:16>(v8095)
  t807 = extract<15:8>(v8095)
  t808 = extract<63:56>(v8111)
  t809 = extract<55:48>(v8111)
  t810 = extract<47:40>(v8111)
  t811 = extract<39:32>(v8111)
  t812 = extract<31:24>(v8111)
  t813 = extract<23:16>(v8111)
  t814 = extract<15:8>(v8111)
  t815 = extract<63:56>(v8069)
  t816 = extract<55:48>(v8069)
  t817 = extract<47:40>(v8069)
  t818 = extract<39:32>(v8069)
  t819 = extract<31:24>(v8069)
  t820 = extract<23:16>(v8069)
  t821 = extract<15:8>(v8069)
  t822 = extract<63:56>(v8103)
  t823 = extract<55:48>(v8103)
  t824 = extract<47:40>(v8103)
  t825 = extract<39:32>(v8103)
  t826 = extract<31:24>(v8103)
  t827 = extract<23:16>(v8103)
  t828 = extract<15:8>(v8103)
  t829 = (v8227 - v8316)
  t830 = extract<63:56>(v8227)
  t831 = extract<55:48>(v8227)
  t832 = extract<47:40>(v8227)
  t833 = extract<39:32>(v8227)
  t834 = extract<31:24>(v8227)
  t835 = extract<23:16>(v8227)
  t836 = extract<15:8>(v8227)
  t837 = extract<63:56>(v8347)
  t838 = extract<55:48>(v8347)
  t839 = extract<47:40>(v8347)
  t840 = extract<39:32>(v8347)
  t841 = extract<31:24>(v8347)
  t842 = extract<23:16>(v8347)
  t843 = extract<15:8>(v8347)
  t844 = (extract<31:0>(v8287) * 0x9f683947)
  t845 = (0xc3a8354 ^ v8365)
  t846 = (v8382 - 0xf)
  t847 = extract<63:56>(v8449)
  t848 = extract<55:48>(v8449)
  t849 = extract<47:40>(v8449)
  t850 = extract<39:32>(v8449)
  t851 = extract<31:24>(v8449)
  t852 = extract<23:16>(v8449)
  t853 = extract<15:8>(v8449)
  t854 = extract<63:56>(v8405)
  t855 = extract<55:48>(v8405)
  t856 = extract<47:40>(v8405)
  t857 = extract<39:32>(v8405)
  t858 = extract<31:24>(v8405)
  t859 = extract<23:16>(v8405)
  t860 = extract<15:8>(v8405)
  t861 = extract<63:56>(v8382)
  t862 = extract<55:48>(v8382)
  t863 = extract<47:40>(v8382)
  t864 = extract<39:32>(v8382)
  t865 = extract<31:24>(v8382)
  t866 = extract<23:16>(v8382)
  t867 = extract<15:8>(v8382)
  t868 = extract<63:56>(v8529)
  t869 = extract<55:48>(v8529)
  t870 = extract<47:40>(v8529)
  t871 = extract<39:32>(v8529)
  t872 = extract<31:24>(v8529)
  t873 = extract<23:16>(v8529)
  t874 = extract<15:8>(v8529)
  t875 = extract<63:56>(v8446)
  t876 = extract<55:48>(v8446)
  t877 = extract<47:40>(v8446)
  t878 = extract<39:32>(v8446)
  t879 = extract<31:24>(v8446)
  t880 = extract<23:16>(v8446)
  t881 = extract<15:8>(v8446)
  t882 = extract<63:56>(v8389)
  t883 = extract<55:48>(v8389)
  t884 = extract<47:40>(v8389)
  t885 = extract<39:32>(v8389)
  t886 = extract<31:24>(v8389)
  t887 = extract<23:16>(v8389)
  t888 = extract<15:8>(v8389)
  t889 = extract<63:56>(v8391)
  t890 = extract<55:48>(v8391)
  t891 = extract<47:40>(v8391)
  t892 = extract<39:32>(v8391)
  t893 = extract<31:24>(v8391)
  t894 = extract<23:16>(v8391)
  t895 = extract<15:8>(v8391)
  t896 = extract<63:56>(v8316)
  t897 = extract<55:48>(v8316)
  t898 = extract<47:40>(v8316)
  t899 = extract<39:32>(v8316)
  t900 = extract<31:24>(v8316)
  t901 = extract<23:16>(v8316)
  t902 = extract<15:8>(v8316)
  t903 = extract<63:56>(v8461)
  t904 = extract<55:48>(v8461)
  t905 = extract<47:40>(v8461)
  t906 = extract<39:32>(v8461)
  t907 = extract<31:24>(v8461)
  t908 = extract<23:16>(v8461)
  t909 = extract<15:8>(v8461)
  t910 = extract<63:56>(v8458)
  t911 = extract<55:48>(v8458)
  t912 = extract<47:40>(v8458)
  t913 = extract<39:32>(v8458)
  t914 = extract<31:24>(v8458)
  t915 = extract<23:16>(v8458)
  t916 = extract<15:8>(v8458)
  t917 = extract<63:56>(v8656)
  t918 = extract<55:48>(v8656)
  t919 = extract<47:40>(v8656)
  t920 = extract<39:32>(v8656)
  t921 = extract<31:24>(v8656)
  t922 = extract<23:16>(v8656)
  t923 = extract<15:8>(v8656)
  t924 = extract<63:56>(v8653)
  t925 = extract<55:48>(v8653)
  t926 = extract<47:40>(v8653)
  t927 = extract<39:32>(v8653)
  t928 = extract<31:24>(v8653)
  t929 = extract<23:16>(v8653)
  t930 = extract<15:8>(v8653)
  t931 = extract<63:56>(v8452)
  t932 = extract<55:48>(v8452)
  t933 = extract<47:40>(v8452)
  t934 = extract<39:32>(v8452)
  t935 = extract<31:24>(v8452)
  t936 = extract<23:16>(v8452)
  t937 = extract<15:8>(v8452)
  t938 = extract<63:56>(v8115)
  t939 = extract<55:48>(v8115)
  t940 = extract<47:40>(v8115)
  t941 = extract<39:32>(v8115)
  t942 = extract<31:24>(v8115)
  t943 = extract<23:16>(v8115)
  t944 = extract<15:8>(v8115)
  t945 = extract<63:56>(v8817)
  t946 = extract<55:48>(v8817)
  t947 = extract<47:40>(v8817)
  t948 = extract<39:32>(v8817)
  t949 = extract<31:24>(v8817)
  t950 = extract<23:16>(v8817)
  t951 = extract<15:8>(v8817)
  t952 = extract<63:56>(v8125)
  t953 = extract<55:48>(v8125)
  t954 = extract<47:40>(v8125)
  t955 = extract<39:32>(v8125)
  t956 = extract<31:24>(v8125)
  t957 = extract<23:16>(v8125)
  t958 = extract<15:8>(v8125)
  t959 = extract<63:56>(v9211)
  t960 = extract<55:48>(v9211)
  t961 = extract<47:40>(v9211)
  t962 = extract<39:32>(v9211)
  t963 = extract<31:24>(v9211)
  t964 = extract<23:16>(v9211)
  t965 = extract<15:8>(v9211)
  t966 = extract<63:56>(v9226)
  t967 = extract<55:48>(v9226)
  t968 = extract<47:40>(v9226)
  t969 = extract<39:32>(v9226)
  t970 = extract<31:24>(v9226)
  t971 = extract<23:16>(v9226)
  t972 = extract<15:8>(v9226)
  t973 = extract<63:56>(v9239)
  t974 = extract<55:48>(v9239)
  t975 = extract<47:40>(v9239)
  t976 = extract<39:32>(v9239)
  t977 = extract<31:24>(v9239)
  t978 = extract<23:16>(v9239)
  t979 = extract<15:8>(v9239)
  t980 = extract<63:56>(v9252)
  t981 = extract<55:48>(v9252)
  t982 = extract<47:40>(v9252)
  t983 = extract<39:32>(v9252)
  t984 = extract<31:24>(v9252)
  t985 = extract<23:16>(v9252)
  t986 = extract<15:8>(v9252)
  t987 = extract<63:56>(v9409)
  t988 = extract<55:48>(v9409)
  t989 = extract<47:40>(v9409)
  t990 = extract<39:32>(v9409)
  t991 = extract<31:24>(v9409)
  t992 = extract<23:16>(v9409)
  t993 = extract<15:8>(v9409)
  t994 = extract<63:56>(v9422)
  t995 = extract<55:48>(v9422)
  t996 = extract<47:40>(v9422)
  t997 = extract<39:32>(v9422)
  t998 = extract<31:24>(v9422)
  t999 = extract<23:16>(v9422)
  t1000 = extract<15:8>(v9422)
  t1001 = extract<63:56>(v9673)
  t1002 = extract<55:48>(v9673)
  t1003 = extract<47:40>(v9673)
  t1004 = extract<39:32>(v9673)
  t1005 = extract<31:24>(v9673)
  t1006 = extract<23:16>(v9673)
  t1007 = extract<15:8>(v9673)
  t1008 = extract<63:56>(v9356)
  t1009 = extract<55:48>(v9356)
  t1010 = extract<47:40>(v9356)
  t1011 = extract<39:32>(v9356)
  t1012 = extract<31:24>(v9356)
  t1013 = extract<23:16>(v9356)
  t1014 = extract<15:8>(v9356)
  t1015 = (v10680 - v10671)
  t1016 = (extract<31:0>(v10687) + zext<?>(v10696))
  t1017 = zext<?>(v5118)
  t1018 = ~(v5118)
  t1019 = zext<?>(v12261)
  t1020 = (v12262 & 0x1)
  t1021 = extract<63:56>(v12349)
  t1022 = extract<55:48>(v12349)
  t1023 = extract<47:40>(v12349)
  t1024 = extract<39:32>(v12349)
  t1025 = extract<31:24>(v12349)
  t1026 = extract<23:16>(v12349)
  t1027 = extract<15:8>(v12349)
  t1028 = extract<63:56>(v13165)
  t1029 = extract<55:48>(v13165)
  t1030 = extract<47:40>(v13165)
  t1031 = extract<39:32>(v13165)
  t1032 = extract<31:24>(v13165)
  t1033 = extract<23:16>(v13165)
  t1034 = extract<15:8>(v13165)
  t1035 = extract<63:56>(v13585)
  t1036 = extract<55:48>(v13585)
  t1037 = extract<47:40>(v13585)
  t1038 = extract<39:32>(v13585)
  t1039 = extract<31:24>(v13585)
  t1040 = extract<23:16>(v13585)
  t1041 = extract<15:8>(v13585)
  t1042 = extract<63:56>(v13829)
  t1043 = extract<55:48>(v13829)
  t1044 = extract<47:40>(v13829)
  t1045 = extract<39:32>(v13829)
  t1046 = extract<31:24>(v13829)
  t1047 = extract<23:16>(v13829)
  t1048 = extract<15:8>(v13829)
  t1049 = extract<63:56>(v15161)
  t1050 = extract<55:48>(v15161)
  t1051 = extract<47:40>(v15161)
  t1052 = extract<39:32>(v15161)
  t1053 = extract<31:24>(v15161)
  t1054 = extract<23:16>(v15161)
  t1055 = extract<15:8>(v15161)
  t1056 = extract<63:56>(v14329)
  t1057 = extract<55:48>(v14329)
  t1058 = extract<47:40>(v14329)
  t1059 = extract<39:32>(v14329)
  t1060 = extract<31:24>(v14329)
  t1061 = extract<23:16>(v14329)
  t1062 = extract<15:8>(v14329)
  t1063 = extract<63:56>(v15287)
  t1064 = extract<55:48>(v15287)
  t1065 = extract<47:40>(v15287)
  t1066 = extract<39:32>(v15287)
  t1067 = extract<31:24>(v15287)
  t1068 = extract<23:16>(v15287)
  t1069 = extract<15:8>(v15287)
  t1070 = extract<63:56>(v15357)
  t1071 = extract<55:48>(v15357)
  t1072 = extract<47:40>(v15357)
  t1073 = extract<39:32>(v15357)
  t1074 = extract<31:24>(v15357)
  t1075 = extract<23:16>(v15357)
  t1076 = extract<15:8>(v15357)
  t1077 = extract<63:56>(v15386)
  t1078 = extract<55:48>(v15386)
  t1079 = extract<47:40>(v15386)
  t1080 = extract<39:32>(v15386)
  t1081 = extract<31:24>(v15386)
  t1082 = extract<23:16>(v15386)
  t1083 = extract<15:8>(v15386)
  t1084 = extract<63:56>(v15611)
  t1085 = extract<55:48>(v15611)
  t1086 = extract<47:40>(v15611)
  t1087 = extract<39:32>(v15611)
  t1088 = extract<31:24>(v15611)
  t1089 = extract<23:16>(v15611)
  t1090 = extract<15:8>(v15611)
  t1091 = extract<63:56>(v15615)
  t1092 = extract<55:48>(v15615)
  t1093 = extract<47:40>(v15615)
  t1094 = extract<39:32>(v15615)
  t1095 = extract<31:24>(v15615)
  t1096 = extract<23:16>(v15615)
  t1097 = extract<15:8>(v15615)
  t1098 = extract<63:56>(v15631)
  t1099 = extract<55:48>(v15631)
  t1100 = extract<47:40>(v15631)
  t1101 = extract<39:32>(v15631)
  t1102 = extract<31:24>(v15631)
  t1103 = extract<23:16>(v15631)
  t1104 = extract<15:8>(v15631)
  t1105 = extract<63:56>(v15623)
  t1106 = extract<55:48>(v15623)
  t1107 = extract<47:40>(v15623)
  t1108 = extract<39:32>(v15623)
  t1109 = extract<31:24>(v15623)
  t1110 = extract<23:16>(v15623)
  t1111 = extract<15:8>(v15623)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18157d358: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18102148b: mov rbp, rsp
    rbp = v2783;

    // 0x181021495: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18102149d: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2744;

    // 0x1810214b7: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1810214d3: mov rdi, r15
    rdi = v2805;

    // 0x1810214e9: imul r10, rdx
    r10 = v2861;

    // 0x1810214f3: lea r9d, [rcx + 0x10]
    r9 = t1;

    // 0x1810214f7: mov rsi, rcx
    rsi = v2828;

    // 0x1810214fa: mov edi, ecx
    rdi = t2;

    // 0x1810214fc: and edi, r8d
    rdi = t3;

    // 0x1810214ff: and r9d, r8d
    r9 = t4;

    // 0x181021502: shr rsi, 0x16
    rsi = t5;

    // 0x181021506: mov ebx, esi
    rbx = t6;

    // 0x181021508: and ebx, r8d
    rbx = t7;

    // 0x181021514: mov edi, esi
    rdi = t8;

    // 0x181021516: adc edi, 0
    rdi = t9;

    // 0x181021519: mov r8d, edi
    r8 = t9;

    // 0x18102151c: shl rdi, 0x16
    rdi = t10;

    // 0x181021520: or r9, rdi
    r9 = t11;

    // 0x181021523: mov rdi, rcx
    rdi = v2828;

    // 0x181021526: and r8d, r11d
    r8 = t12;

    // 0x181021529: shr rdi, 0x2c
    rdi = t13;

    // 0x181021530: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x181021544: mov ebx, edi
    rbx = t14;

    // 0x181021546: adc ebx, 0
    rbx = t15;

    // 0x181021549: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x181021552: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x18102155e: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18102156a: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x181021576: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x181021585: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x181021591: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x181021599: mov r11, qword ptr [r12 + 0xc8]
    r11 = v2051;

    // 0x1810215b0: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x1810215bc: mov r14, qword ptr [r12 + 0x138]
    r14 = v2053;

    // 0x1810215c8: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1810215d7: mov r14, qword ptr [r12 + 0x198]
    r14 = v2729;

    // 0x1810215ea: shl rbx, 0x2c
    rbx = t16;

    // 0x1810215f8: and r9, r10
    r9 = t17;

    // 0x1810215fb: or r9, rbx
    r9 = t18;

    // 0x181021625: mov r10, r13
    r10 = v2839;

    // 0x181021628: sub r10, r9
    r10 = t19;

    // 0x18102162b: imul r10, rbx
    r10 = v3235;

    // 0x18102162f: mov r13, rbx
    r13 = v3231;

    // 0x181021642: sub rbx, r9
    rbx = t20;

    // 0x181021645: lea r14, [r10 + r9]
    r14 = t21;

    // 0x181021649: sub rbx, r10
    rbx = t22;

    // 0x181021656: add r10, rbx
    r10 = t23;

    // 0x181021676: imul r10, rdx
    r10 = v3286;

    // 0x18102167a: mov r11, r9
    r11 = v3313;

    // 0x181021684: sub r11, r8
    r11 = t24;

    // 0x181021687: imul r11, rdx
    r11 = v3337;

    // 0x18102168b: add r11, r8
    r11 = t25;

    // 0x181021692: lea r10d, [rcx + 0x18]
    r10 = t26;

    // 0x18102169c: and r10d, r8d
    r10 = t27;

    // 0x1810216a6: setb r11b
    r11 = t28;

    // 0x1810216aa: lea ebx, [r11 + rsi]
    rbx = t29;

    // 0x1810216ae: mov r14, rbx
    r14 = v3399;

    // 0x1810216b1: shl r14, 0x16
    r14 = t30;

    // 0x1810216b5: or r10, r14
    r10 = t31;

    // 0x1810216c1: sete r14b
    r14 = t32;

    // 0x1810216c5: and r14d, r11d
    r14 = t33;

    // 0x1810216c8: add r14d, edi
    r14 = t34;

    // 0x1810216cb: shl r14, 0x2c
    r14 = t35;

    // 0x1810216d9: and r10, r11
    r10 = t36;

    // 0x1810216dc: or r10, r14
    r10 = t37;

    // 0x1810216e6: sub r11, r10
    r11 = t38;

    // 0x1810216ed: imul r11, r13
    r11 = v3475;

    // 0x181021701: sub rbx, r10
    rbx = t39;

    // 0x181021704: add r10, r11
    r10 = t40;

    // 0x181021707: sub rbx, r11
    rbx = t41;

    // 0x181021714: add r11, rbx
    r11 = t42;

    // 0x181021717: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3072;

    // 0x18102171b: sub r9, rbx
    r9 = t43;

    // 0x18102171e: imul r9, rdx
    r9 = v3551;

    // 0x181021722: add r9, rbx
    r9 = t44;

    // 0x181021725: imul r11, rdx
    r11 = v3541;

    // 0x181021729: mov r14, rdx
    r14 = v2826;

    // 0x181021734: add ecx, 0x20
    rcx = t45;

    // 0x181021737: and ecx, r8d
    rcx = t46;

    // 0x18102173f: setb bl
    rbx = t47;

    // 0x181021742: add esi, ebx
    rsi = t48;

    // 0x181021744: mov r8, rsi
    r8 = v3634;

    // 0x181021747: shl r8, 0x16
    r8 = t49;

    // 0x18102174b: or rcx, r8
    rcx = t50;

    // 0x181021757: sete r8b
    r8 = t51;

    // 0x18102175b: and r8d, ebx
    r8 = t52;

    // 0x18102175e: add r8d, edi
    r8 = t53;

    // 0x181021761: shl r8, 0x2c
    r8 = t54;

    // 0x18102176f: and rcx, rdx
    rcx = t55;

    // 0x181021772: or rcx, r8
    rcx = t56;

    // 0x18102177c: mov rsi, rdx
    rsi = v3714;

    // 0x18102177f: sub rsi, rcx
    rsi = t57;

    // 0x181021782: imul rsi, r13
    rsi = v3718;

    // 0x181021797: mov r8, rax
    r8 = v2807;

    // 0x1810217a1: mov rsi, rdx
    rsi = v3714;

    // 0x1810217a4: mov r13, rdx
    r13 = v3714;

    // 0x1810217c3: imul rdi, r9
    rdi = v3793;

    // 0x1810217e6: mov rdi, rdx
    rdi = v3828;

    // 0x181021803: or rcx, rdi
    rcx = v3843;

    // 0x181021808: mov rdi, rdx
    rdi = v3828;

    // 0x181021829: or rcx, rsi
    rcx = v3954;

    // 0x18102182c: mov rsi, r13
    rsi = v3781;

    // 0x181021832: imul rsi, r9
    rsi = v3970;

    // 0x18102185d: mov r11, rax
    r11 = v3982;

    // 0x181021860: xor r11, r10
    r11 = v4011;

    // 0x181021867: mov rcx, r11
    rcx = v4022;

    // 0x18102186e: mov rsi, r11
    rsi = v4022;

    // 0x181021896: mov r10, rax
    r10 = v3982;

    // 0x181021899: xor r10, rdx
    r10 = v4072;

    // 0x1810218a0: mov rcx, r10
    rcx = v4083;

    // 0x1810218a7: mov r11, r10
    r11 = v4083;

    // 0x1810218db: mov r10, rax
    r10 = v3982;

    // 0x1810218e2: xor r10, rsi
    r10 = v4153;

    // 0x1810218e9: mov rcx, r10
    rcx = v4175;

    // 0x1810218f0: mov rbx, r10
    rbx = v4175;

    // 0x18102191e: mov rdi, rsi
    rdi = v4249;

    // 0x18102192b: mov r10, rax
    r10 = v3982;

    // 0x18102192e: xor r10, rsi
    r10 = v4253;

    // 0x181021935: mov rcx, r10
    rcx = v4264;

    // 0x18102193c: mov rbx, r10
    rbx = v4264;

    // 0x18102197d: mov rdi, r13
    rdi = v3781;

    // 0x181021983: sub rdi, r8
    rdi = v4375;

    // 0x181021986: imul rdi, r9
    rdi = v4383;

    // 0x181021994: mov rax, qword ptr [rbp - 0x20]
    rax = v3007;

    // 0x181021998: mov rsi, rax
    rsi = v4397;

    // 0x18102199b: xor rsi, r9
    rsi = t58;

    // 0x18102199e: imul rsi, r9
    rsi = t59;

    // 0x1810219a2: mov rcx, rsi
    rcx = v4408;

    // 0x1810219a5: shr rcx, 0x3c
    rcx = t60;

    // 0x1810219a9: mov r10, rsi
    r10 = v4408;

    // 0x1810219ac: shr r10, 0x20
    r10 = t61;

    // 0x1810219b0: shr r10, cl
    r10 = t62;

    // 0x1810219b3: xor r10, rsi
    r10 = t63;

    // 0x1810219b6: mov r15, r10
    r15 = v4437;

    // 0x1810219c3: mov rbx, rax
    rbx = v4397;

    // 0x1810219c6: xor rbx, r10
    rbx = t64;

    // 0x1810219c9: imul rbx, r10
    rbx = t65;

    // 0x1810219cd: mov rcx, rbx
    rcx = v4457;

    // 0x1810219d0: shr rcx, 0x3c
    rcx = t66;

    // 0x1810219d4: mov rsi, rbx
    rsi = v4457;

    // 0x1810219d7: shr rsi, 0x20
    rsi = t67;

    // 0x1810219db: shr rsi, cl
    rsi = t68;

    // 0x1810219de: imul r15, r9
    r15 = t69;

    // 0x1810219e2: xor rsi, rbx
    rsi = t70;

    // 0x1810219e5: imul rsi, r10
    rsi = t71;

    // 0x1810219f3: mov r10, rax
    r10 = v4397;

    // 0x1810219f6: xor r10, r9
    r10 = t72;

    // 0x1810219f9: imul r10, r9
    r10 = t73;

    // 0x1810219fd: mov rcx, r10
    rcx = v4512;

    // 0x181021a00: shr rcx, 0x3c
    rcx = t74;

    // 0x181021a04: mov rbx, r10
    rbx = v4512;

    // 0x181021a07: shr rbx, 0x20
    rbx = t75;

    // 0x181021a0b: shr rbx, cl
    rbx = t76;

    // 0x181021a0e: xor rbx, r10
    rbx = t77;

    // 0x181021a11: imul rbx, r9
    rbx = t78;

    // 0x181021a15: xor rbx, rsi
    rbx = t79;

    // 0x181021a22: xor r9, rbx
    r9 = t80;

    // 0x181021a2f: mov rbx, rax
    rbx = v4397;

    // 0x181021a32: xor rbx, r10
    rbx = t81;

    // 0x181021a35: imul rbx, r10
    rbx = t82;

    // 0x181021a39: mov rcx, rbx
    rcx = v4579;

    // 0x181021a3c: shr rcx, 0x3c
    rcx = t83;

    // 0x181021a40: mov r14, rbx
    r14 = v4579;

    // 0x181021a43: shr r14, 0x20
    r14 = t84;

    // 0x181021a47: shr r14, cl
    r14 = t85;

    // 0x181021a4a: xor r14, rbx
    r14 = t86;

    // 0x181021a4d: imul r14, r10
    r14 = t87;

    // 0x181021a51: xor r14, rsi
    r14 = t88;

    // 0x181021a5e: xor rcx, r14
    rcx = t89;

    // 0x181021a61: xor r15, rsi
    r15 = t90;

    // 0x181021a75: add r10, r15
    r10 = t91;

    // 0x181021a7a: or rcx, r9
    rcx = t92;

    // 0x181021a7d: sete bl
    rbx = t93;

    // 0x181021a8a: mov r14, rax
    r14 = v4397;

    // 0x181021a8d: xor r14, r9
    r14 = t94;

    // 0x181021a90: imul r14, r9
    r14 = t95;

    // 0x181021a94: mov rcx, r14
    rcx = v4690;

    // 0x181021a97: shr rcx, 0x3c
    rcx = t96;

    // 0x181021a9b: mov r15, r14
    r15 = v4690;

    // 0x181021a9e: shr r15, 0x20
    r15 = t97;

    // 0x181021aa2: shr r15, cl
    r15 = t98;

    // 0x181021aa5: xor r15, r14
    r15 = t99;

    // 0x181021aa8: imul r15, r9
    r15 = t100;

    // 0x181021aac: xor r15, rsi
    r15 = t101;

    // 0x181021ac1: sete al
    rax = t102;

    // 0x181021ac4: and eax, ebx
    rax = t103;

    // 0x181021ad7: mov r13, qword ptr [rbp - 0x48]
    r13 = v3102;

    // 0x181021adb: mov rbx, r13
    rbx = v4772;

    // 0x181021ade: xor rbx, r9
    rbx = t104;

    // 0x181021ae1: imul rbx, r9
    rbx = t105;

    // 0x181021ae5: mov rcx, rbx
    rcx = v4783;

    // 0x181021ae8: shr rcx, 0x3c
    rcx = t106;

    // 0x181021aec: mov rsi, rbx
    rsi = v4783;

    // 0x181021aef: shr rsi, 0x20
    rsi = t107;

    // 0x181021af3: shr rsi, cl
    rsi = t108;

    // 0x181021af6: xor rsi, rbx
    rsi = t109;

    // 0x181021b03: mov r15, r13
    r15 = v4772;

    // 0x181021b06: xor r15, r14
    r15 = t110;

    // 0x181021b09: imul r15, r14
    r15 = t111;

    // 0x181021b0d: mov rcx, r15
    rcx = v4830;

    // 0x181021b10: shr rcx, 0x3c
    rcx = t112;

    // 0x181021b14: mov rbx, r15
    rbx = v4830;

    // 0x181021b17: shr rbx, 0x20
    rbx = t113;

    // 0x181021b1b: shr rbx, cl
    rbx = t114;

    // 0x181021b1e: imul rsi, r9
    rsi = t115;

    // 0x181021b22: xor rbx, r15
    rbx = t116;

    // 0x181021b25: imul rbx, r14
    rbx = t117;

    // 0x181021b29: xor rbx, rsi
    rbx = t118;

    // 0x181021b36: mov r14, r13
    r14 = v4772;

    // 0x181021b39: xor r14, r9
    r14 = t119;

    // 0x181021b3c: imul r14, r9
    r14 = t120;

    // 0x181021b40: mov rcx, r14
    rcx = v4892;

    // 0x181021b43: shr rcx, 0x3c
    rcx = t121;

    // 0x181021b47: mov r15, r14
    r15 = v4892;

    // 0x181021b4a: shr r15, 0x20
    r15 = t122;

    // 0x181021b4e: shr r15, cl
    r15 = t123;

    // 0x181021b5b: xor rcx, rbx
    rcx = t124;

    // 0x181021b5e: xor r15, r14
    r15 = t125;

    // 0x181021b61: imul r15, r9
    r15 = t126;

    // 0x181021b65: xor r15, rsi
    r15 = t127;

    // 0x181021b72: xor r9, r15
    r9 = t128;

    // 0x181021b75: imul r10, rax
    r10 = t129;

    // 0x181021b7b: or r9, rcx
    r9 = t130;

    // 0x181021b7e: sete bl
    rbx = t131;

    // 0x181021b8b: mov r14, r13
    r14 = v4772;

    // 0x181021b8e: xor r14, r9
    r14 = t132;

    // 0x181021b91: imul r14, r9
    r14 = t133;

    // 0x181021b95: mov rcx, r14
    rcx = v4988;

    // 0x181021b98: shr rcx, 0x3c
    rcx = t134;

    // 0x181021b9c: mov r15, r14
    r15 = v4988;

    // 0x181021b9f: shr r15, 0x20
    r15 = t135;

    // 0x181021ba3: shr r15, cl
    r15 = t136;

    // 0x181021ba6: xor r15, r14
    r15 = t137;

    // 0x181021ba9: imul r15, r9
    r15 = t138;

    // 0x181021bad: xor r15, rsi
    r15 = t139;

    // 0x181021bc6: lea rcx, [r8 + rcx]
    rcx = v5052;

    // 0x181021bce: sete al
    rax = t140;

    // 0x181021bd1: mov r8, rax
    r8 = v5058;

    // 0x181021bde: mov rdi, r13
    rdi = v4772;

    // 0x181021be1: xor rdi, rax
    rdi = t141;

    // 0x181021be4: imul rdi, rax
    rdi = t142;

    // 0x181021be8: mov rcx, rdi
    rcx = v5073;

    // 0x181021beb: shr rcx, 0x3c
    rcx = t143;

    // 0x181021bef: mov r9, rdi
    r9 = v5073;

    // 0x181021bf2: shr r9, 0x20
    r9 = t144;

    // 0x181021bf6: shr r9, cl
    r9 = t145;

    // 0x181021bf9: and r8d, ebx
    r8 = t146;

    // 0x181021c03: xor r9, rdi
    r9 = t147;

    // 0x181021c06: imul r9, rax
    r9 = t148;

    // 0x181021c0a: xor r9, rsi
    r9 = t149;

    // 0x181021c14: mov rax, r9
    rax = v5132;

    // 0x181021c17: sub rax, r10
    rax = t150;

    // 0x181021c24: add rbx, rax
    rbx = t151;

    // 0x181021c31: mov rdi, r14
    rdi = v5056;

    // 0x181021c34: xor rdi, rax
    rdi = v5170;

    // 0x181021c3b: mov rcx, rdi
    rcx = v5181;

    // 0x181021c42: mov rsi, rdi
    rsi = v5181;

    // 0x181021c49: shr rsi, cl
    rsi = v5196;

    // 0x181021c4c: imul rbx, r8
    rbx = t152;

    // 0x181021c50: add rbx, r10
    rbx = t153;

    // 0x181021c64: mov r9, r14
    r9 = v5056;

    // 0x181021c67: xor r9, rdi
    r9 = v5233;

    // 0x181021c6e: mov rcx, r9
    rcx = v5244;

    // 0x181021c75: mov rax, r9
    rax = v5244;

    // 0x181021c93: mov r9, r14
    r9 = v5056;

    // 0x181021c96: xor r9, rdi
    r9 = v5291;

    // 0x181021c9d: mov rcx, r9
    rcx = v5302;

    // 0x181021ca4: mov r10, r9
    r10 = v5302;

    // 0x181021cdf: mov r9, r14
    r9 = v5056;

    // 0x181021ce2: xor r9, rdi
    r9 = v5374;

    // 0x181021ce9: mov rcx, r9
    rcx = v5385;

    // 0x181021cf0: mov r10, r9
    r10 = v5385;

    // 0x181021d11: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2807;

    // 0x181021d15: mov r8, qword ptr [rbp - 0x38]
    r8 = v3247;

    // 0x181021d2a: sub r15, rbx
    r15 = t154;

    // 0x181021d2d: imul r15, rcx
    r15 = v5465;

    // 0x181021d50: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3982;

    // 0x181021d54: xor rdx, rax
    rdx = v5516;

    // 0x181021d5b: mov rcx, rdx
    rcx = v5527;

    // 0x181021d69: mov rsi, rdx
    rsi = v5527;

    // 0x181021d81: lea r12, [rbx + r15]
    r12 = t155;

    // 0x181021d85: mov rax, rsi
    rax = v5578;

    // 0x181021d88: sub rax, r12
    rax = t156;

    // 0x181021d99: add r10, rax
    r10 = t157;

    // 0x181021da6: mov rsi, r14
    rsi = v5056;

    // 0x181021da9: xor rsi, rdx
    rsi = v5629;

    // 0x181021db0: mov rcx, rsi
    rcx = v5640;

    // 0x181021db7: mov rax, rsi
    rax = v5640;

    // 0x181021dce: mov rdi, r14
    rdi = v5056;

    // 0x181021dd1: xor rdi, rsi
    rdi = v5676;

    // 0x181021dd8: mov rcx, rdi
    rcx = v5687;

    // 0x181021ddf: mov r9, rdi
    r9 = v5687;

    // 0x181021e22: mov rdi, r14
    rdi = v5056;

    // 0x181021e25: xor rdi, rsi
    rdi = v5783;

    // 0x181021e2c: mov rcx, rdi
    rcx = v5794;

    // 0x181021e33: mov r9, rdi
    r9 = v5794;

    // 0x181021e68: mov r9, r14
    r9 = v5056;

    // 0x181021e72: xor r9, rdi
    r9 = v5864;

    // 0x181021e79: mov rcx, r9
    rcx = v5886;

    // 0x181021e80: mov r11, r9
    r11 = v5886;

    // 0x181021ead: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4293;

    // 0x181021ebb: mov r8, rcx
    r8 = v5986;

    // 0x181021ecc: mov rsi, r14
    rsi = v5056;

    // 0x181021ecf: xor rsi, rdx
    rsi = v6006;

    // 0x181021ed6: mov rcx, rsi
    rcx = v6017;

    // 0x181021edd: mov rdi, rsi
    rdi = v6017;

    // 0x181021ef1: mov rax, rdi
    rax = v6057;

    // 0x181021ef8: mov r11, qword ptr [rbp - 0x70]
    r11 = v2807;

    // 0x181021f08: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5578;

    // 0x181021f13: sub rax, r12
    rax = t158;

    // 0x181021f16: add rax, rdx
    rax = t159;

    // 0x181021f19: mov rcx, r10
    rcx = v5749;

    // 0x181021f23: sub rax, r10
    rax = v6121;

    // 0x181021f30: add r10, rax
    r10 = t160;

    // 0x181021f37: add r15, rcx
    r15 = v5473;

    // 0x181021f3a: lea rax, [r15 + rbx]
    rax = t161;

    // 0x181021f3e: add rax, r10
    rax = v6172;

    // 0x181021f4b: sub r8, rax
    r8 = t162;

    // 0x181021f58: mov r14, qword ptr [rbp - 0x20]
    r14 = v3007;

    // 0x181021f5c: mov rax, r14
    rax = v6194;

    // 0x181021f5f: xor rax, r9
    rax = t163;

    // 0x181021f62: imul rax, r9
    rax = t164;

    // 0x181021f66: mov rcx, rax
    rcx = v6205;

    // 0x181021f69: shr rcx, 0x3c
    rcx = t165;

    // 0x181021f6d: mov rsi, rax
    rsi = v6205;

    // 0x181021f70: shr rsi, 0x20
    rsi = t166;

    // 0x181021f74: shr rsi, cl
    rsi = t167;

    // 0x181021f77: xor rsi, rax
    rsi = t168;

    // 0x181021f84: mov rdx, r14
    rdx = v6194;

    // 0x181021f87: xor rdx, r13
    rdx = t169;

    // 0x181021f8a: imul rdx, r13
    rdx = t170;

    // 0x181021f8e: mov rcx, rdx
    rcx = v6252;

    // 0x181021f91: shr rcx, 0x3c
    rcx = t171;

    // 0x181021f95: mov rax, rdx
    rax = v6252;

    // 0x181021f98: shr rax, 0x20
    rax = t172;

    // 0x181021f9c: shr rax, cl
    rax = t173;

    // 0x181021f9f: imul rsi, r9
    rsi = t174;

    // 0x181021fa3: xor rax, rdx
    rax = t175;

    // 0x181021fa6: imul rax, r13
    rax = t176;

    // 0x181021faa: xor rax, rsi
    rax = t177;

    // 0x181021fb7: mov r9, r14
    r9 = v6194;

    // 0x181021fba: xor r9, rdx
    r9 = t178;

    // 0x181021fbd: imul r9, rdx
    r9 = t179;

    // 0x181021fc1: mov rcx, r9
    rcx = v6314;

    // 0x181021fc4: shr rcx, 0x3c
    rcx = t180;

    // 0x181021fc8: mov r13, r9
    r13 = v6314;

    // 0x181021fcb: shr r13, 0x20
    r13 = t181;

    // 0x181021fcf: shr r13, cl
    r13 = t182;

    // 0x181021fdc: xor rcx, rax
    rcx = t183;

    // 0x181021fdf: xor r13, r9
    r13 = t184;

    // 0x181021fe2: imul r13, rdx
    r13 = t185;

    // 0x181021fe6: xor r13, rsi
    r13 = t186;

    // 0x181021ff3: xor r9, r13
    r9 = t187;

    // 0x181021ff6: or r9, rcx
    r9 = t188;

    // 0x181022003: mov rdx, r14
    rdx = v6194;

    // 0x181022006: xor rdx, rax
    rdx = t189;

    // 0x181022009: imul rdx, rax
    rdx = t190;

    // 0x18102200d: mov rcx, rdx
    rcx = v6397;

    // 0x181022010: shr rcx, 0x3c
    rcx = t191;

    // 0x181022014: mov r13, rdx
    r13 = v6397;

    // 0x181022017: shr r13, 0x20
    r13 = t192;

    // 0x18102201b: shr r13, cl
    r13 = t193;

    // 0x18102201e: xor r13, rdx
    r13 = t194;

    // 0x181022021: imul r13, rax
    r13 = t195;

    // 0x181022025: xor r13, rsi
    r13 = t196;

    // 0x181022032: xor rax, r13
    rax = t197;

    // 0x181022035: mov r13, r11
    r13 = v6077;

    // 0x18102203b: mov r11, qword ptr [rbp - 0x40]
    r11 = v2826;

    // 0x181022045: imul r8, rcx
    r8 = v6184;

    // 0x181022049: mov r12, rcx
    r12 = v6466;

    // 0x181022055: or rax, r9
    rax = t198;

    // 0x181022058: sete dil
    rdi = t199;

    // 0x181022066: mov rdx, r14
    rdx = v6194;

    // 0x181022069: xor rdx, rax
    rdx = t200;

    // 0x18102206c: imul rdx, rax
    rdx = t201;

    // 0x181022070: mov rcx, rdx
    rcx = v6512;

    // 0x181022073: shr rcx, 0x3c
    rcx = t202;

    // 0x181022077: mov r9, rdx
    r9 = v6512;

    // 0x18102207a: shr r9, 0x20
    r9 = t203;

    // 0x18102207e: shr r9, cl
    r9 = t204;

    // 0x181022081: and edi, r11d
    rdi = t205;

    // 0x181022084: xor r9, rdx
    r9 = t206;

    // 0x181022087: imul r9, rax
    r9 = t207;

    // 0x18102208b: xor r9, rsi
    r9 = t208;

    // 0x18102208e: sub r9, qword ptr [rbp - 0x28]
    r9 = t209;

    // 0x181022092: sub r9, qword ptr [rbp - 0x90]
    r9 = v6567;

    // 0x181022099: sub r9, r10
    r9 = v6575;

    // 0x18102209c: sub r9, r8
    r9 = t210;

    // 0x1810220a9: add rax, r9
    rax = t211;

    // 0x1810220ac: add rbx, qword ptr [rbp - 0x88]
    rbx = t212;

    // 0x1810220b3: add rbx, r15
    rbx = t213;

    // 0x1810220b6: add rbx, r10
    rbx = v6617;

    // 0x1810220b9: add rbx, r8
    rbx = t214;

    // 0x1810220c6: add rcx, rbx
    rcx = t215;

    // 0x1810220c9: mov r8, rdi
    r8 = v6542;

    // 0x1810220d0: imul rax, rdi
    rax = t216;

    // 0x1810220d4: add rcx, rax
    rcx = t217;

    // 0x1810220db: mov rcx, r13
    rcx = v6453;

    // 0x1810220e6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3102;

    // 0x1810220ea: mov r9, rdx
    r9 = v6706;

    // 0x1810220ed: shr r9, cl
    r9 = t218;

    // 0x1810220f0: mov rax, qword ptr [rbp - 0xf0]
    rax = v3020;

    // 0x1810220f7: sub r9, rax
    r9 = t219;

    // 0x1810220fa: or r8, r12
    r8 = t220;

    // 0x1810220fd: imul r9, r8
    r9 = t221;

    // 0x181022101: add r9, rax
    r9 = t222;

    // 0x181022104: mov r11, qword ptr [rbp - 0x80]
    r11 = v3115;

    // 0x181022108: mov rax, qword ptr [rbp - 0xf8]
    rax = v3046;

    // 0x18102210f: sub r11, rax
    r11 = t223;

    // 0x181022112: imul r11, r8
    r11 = t224;

    // 0x181022116: add r11, rax
    r11 = t225;

    // 0x181022119: mov rsi, rdx
    rsi = v6706;

    // 0x18102211c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3085;

    // 0x181022123: and rsi, rcx
    rsi = t226;

    // 0x181022126: mov rax, qword ptr [rbp - 0x100]
    rax = v3059;

    // 0x18102212d: sub rsi, rax
    rsi = t227;

    // 0x181022130: imul rsi, r8
    rsi = t228;

    // 0x181022134: add rsi, rax
    rsi = t229;

    // 0x181022137: sub r14, rcx
    r14 = t230;

    // 0x18102213a: imul r14, r8
    r14 = t231;

    // 0x18102213e: add r14, rcx
    r14 = t232;

    // 0x181022145: mov r14, qword ptr [rbp - 0x108]
    r14 = v3128;

    // 0x18102214c: mov r10, r14
    r10 = v6834;

    // 0x18102214f: mov rax, qword ptr [rbp - 0x110]
    rax = v3087;

    // 0x181022156: sub r10, rax
    r10 = t233;

    // 0x181022159: imul r10, r8
    r10 = t234;

    // 0x18102215d: add r10, rax
    r10 = t235;

    // 0x181022160: mov r15, qword ptr [rbp - 0x98]
    r15 = v5056;

    // 0x181022167: sub rdx, r15
    rdx = v6706;

    // 0x18102216a: mov rax, qword ptr [rbp - 0xc8]
    rax = v4331;

    // 0x181022178: setne cl
    rcx = t236;

    // 0x18102217b: mov ebx, ecx
    rbx = t237;

    // 0x181022180: or bl, al
    rbx = t238;

    // 0x18102218c: or cl, r13b
    rcx = t236;

    // 0x18102218f: or cl, byte ptr [rbp - 3]
    rcx = t236;

    // 0x1810221b5: mov rbx, rcx
    rbx = v6950;

    // 0x1810221b8: or rbx, r8
    rbx = t239;

    // 0x1810221bb: imul rbx, rdx
    rbx = t240;

    // 0x1810221bf: mov rax, qword ptr [rbp - 0x80]
    rax = v3115;

    // 0x1810221c3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3828;

    // 0x1810221ca: sub rax, rcx
    rax = v6988;

    // 0x1810221cd: or rdi, r8
    rdi = v6727;

    // 0x1810221d0: imul rdi, rax
    rdi = t241;

    // 0x1810221d4: add rdi, rcx
    rdi = v7007;

    // 0x1810221e1: mov rax, qword ptr [rbp - 0x78]
    rax = v3982;

    // 0x1810221e9: sub rcx, r14
    rcx = v7023;

    // 0x1810221f1: add r14, rcx
    r14 = v7035;

    // 0x1810221f4: mov rdx, r14
    rdx = v7039;

    // 0x181022205: sub rax, rdx
    rax = v7021;

    // 0x18102220d: sub r14, rdx
    r14 = v7051;

    // 0x181022210: add rdx, rax
    rdx = v7063;

    // 0x181022213: sub r14, rax
    r14 = v7067;

    // 0x181022216: add rax, rcx
    rax = v7035;

    // 0x18102221e: add rdx, r14
    rdx = v7099;

    // 0x181022221: add rax, r14
    rax = v7099;

    // 0x18102222b: add rax, rdx
    rax = v7103;

    // 0x18102222e: add rbx, r15
    rbx = v6984;

    // 0x181022231: mov r12, r15
    r12 = v6860;

    // 0x181022234: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3102;

    // 0x181022238: mov edx, ecx
    rdx = t242;

    // 0x181022240: and edx, r13d
    rdx = t243;

    // 0x181022243: lea r8d, [rcx + 8]
    r8 = t244;

    // 0x181022247: and r8d, r13d
    r8 = t245;

    // 0x18102224a: mov r14, rcx
    r14 = v7149;

    // 0x18102224d: shr r14, 0x16
    r14 = t246;

    // 0x181022251: mov r15d, r14d
    r15 = t247;

    // 0x181022254: and r15d, r13d
    r15 = t248;

    // 0x18102225a: adc r14d, 0
    r14 = t249;

    // 0x18102225e: and r13d, r14d
    r13 = t250;

    // 0x181022261: shl r14, 0x16
    r14 = t251;

    // 0x181022265: or r8, r14
    r8 = t252;

    // 0x181022268: shr rcx, 0x2c
    rcx = t253;

    // 0x18102226f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2673;

    // 0x181022276: mov r13, qword ptr [rbp - 0x28]
    r13 = v6668;

    // 0x18102228c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6815;

    // 0x1810222b3: adc ecx, 0
    rcx = t254;

    // 0x1810222c0: and r8, rax
    r8 = t255;

    // 0x1810222c3: shl rcx, 0x2c
    rcx = t256;

    // 0x1810222c7: or r8, rcx
    r8 = t257;

    // 0x1810222ca: mov r9, qword ptr [rbp - 0x118]
    r9 = v3141;

    // 0x1810222d1: sub r9, r8
    r9 = t258;

    // 0x1810222d4: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4752;

    // 0x1810222db: imul r9, r10
    r9 = t259;

    // 0x1810222df: add r9, r8
    r9 = t260;

    // 0x1810222ec: sub rax, r9
    rax = t261;

    // 0x1810222ef: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5103;

    // 0x1810222f6: imul rax, rbx
    rax = t262;

    // 0x1810222fa: mov r8, qword ptr [rbp - 0x88]
    r8 = v2980;

    // 0x181022301: mov rcx, r8
    rcx = v7426;

    // 0x181022304: sub rcx, r9
    rcx = t263;

    // 0x181022307: add r9, rax
    r9 = t264;

    // 0x18102230a: sub rcx, rax
    rcx = t265;

    // 0x181022317: add rax, rcx
    rax = t266;

    // 0x181022326: mov r15, qword ptr [rbp - 0x60]
    r15 = v5445;

    // 0x18102232a: imul rax, r15
    rax = v7456;

    // 0x18102232e: mov rdx, r12
    rdx = v7147;

    // 0x181022331: mov r11, r12
    r11 = v7147;

    // 0x181022343: mov rdi, rdx
    rdi = v7509;

    // 0x18102234a: or rcx, rdi
    rcx = v7468;

    // 0x181022373: sub rcx, r9
    rcx = t267;

    // 0x181022376: sub rcx, rax
    rcx = t268;

    // 0x181022379: add rcx, rdi
    rcx = v7595;

    // 0x18102237c: mov rdx, r8
    rdx = v7426;

    // 0x18102237f: sub rdx, r9
    rdx = t269;

    // 0x181022382: add rdx, qword ptr [rbp - 0x38]
    rdx = t270;

    // 0x181022386: add rdx, qword ptr [rbp - 0x30]
    rdx = t271;

    // 0x18102238a: lea rsi, [r9 + rax]
    rsi = t272;

    // 0x18102238e: sub rdx, rax
    rdx = t273;

    // 0x181022391: mov r9, qword ptr [rbp - 0x58]
    r9 = v5731;

    // 0x181022399: add rsi, rcx
    rsi = v7637;

    // 0x18102239c: sub rdx, rcx
    rdx = v7639;

    // 0x1810223a9: add rax, rdx
    rax = t274;

    // 0x1810223ac: mov r12, qword ptr [rbp - 0x10]
    r12 = v5986;

    // 0x1810223b4: add rax, rsi
    rax = v7653;

    // 0x1810223c8: add rax, qword ptr [rbp - 0xd8]
    rax = t275;

    // 0x1810223cf: imul rax, r10
    rax = t276;

    // 0x1810223d3: mov r11, qword ptr [rbp - 0x120]
    r11 = v3033;

    // 0x1810223da: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5132;

    // 0x1810223e1: sub rdx, r11
    rdx = t277;

    // 0x1810223e4: sub rdx, rax
    rdx = t278;

    // 0x1810223f1: add rcx, rdx
    rcx = t279;

    // 0x1810223f4: imul rcx, rbx
    rcx = t280;

    // 0x1810223f8: add rcx, rax
    rcx = t281;

    // 0x1810223fb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5578;

    // 0x1810223ff: sub rdx, rcx
    rdx = t282;

    // 0x18102240c: add rax, rdx
    rax = t283;

    // 0x18102240f: mov rdx, r8
    rdx = v7426;

    // 0x181022415: add rdx, rcx
    rdx = t284;

    // 0x181022422: add rcx, rdx
    rcx = t285;

    // 0x181022429: add rcx, rax
    rcx = v7800;

    // 0x18102243d: imul rax, r10
    rax = t286;

    // 0x18102244b: imul rdx, r10
    rdx = t287;

    // 0x181022459: add rcx, rdx
    rcx = t288;

    // 0x18102245c: imul rcx, rbx
    rcx = t289;

    // 0x181022460: sub rdx, rcx
    rdx = t290;

    // 0x18102246d: add rsi, rdx
    rsi = t291;

    // 0x181022470: imul rsi, r15
    rsi = v7867;

    // 0x181022474: sub rdx, rsi
    rdx = t292;

    // 0x181022481: add rdi, rdx
    rdi = t293;

    // 0x181022488: sub rdx, rdi
    rdx = v7879;

    // 0x181022495: add r8, rdx
    r8 = t294;

    // 0x18102249c: sub rdx, r8
    rdx = v7901;

    // 0x1810224a9: add r9, rdx
    r9 = t295;

    // 0x1810224ac: imul r9, qword ptr [rbp - 0xa0]
    r9 = v7933;

    // 0x1810224b4: sub rdx, r9
    rdx = t296;

    // 0x1810224c1: add r10, rdx
    r10 = t297;

    // 0x1810224c4: imul r10, qword ptr [rbp - 0x40]
    r10 = t298;

    // 0x1810224c9: add rax, r11
    rax = t299;

    // 0x1810224cc: add rax, rcx
    rax = t300;

    // 0x1810224cf: add rax, rsi
    rax = t301;

    // 0x1810224d2: add rax, rdi
    rax = v7983;

    // 0x1810224d5: add rax, r8
    rax = v7991;

    // 0x1810224d8: add rax, r9
    rax = t302;

    // 0x1810224db: add rax, r10
    rax = t303;

    // 0x1810224de: add rax, r13
    rax = t304;

    // 0x1810224eb: add rcx, rax
    rcx = t305;

    // 0x1810224ee: mov r12, r14
    r12 = v7249;

    // 0x1810224f8: pop rbp
    rbp = v2057;

    // 0x1803bd9c1: mov rsp, r12
    rsp = v8041;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6738;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6762;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6795;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7297;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6852;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7139;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7011;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7131;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800117ed: mov rsi, r9
    rsi = v8097;

    // 0x1800117f0: mov rbx, r8
    rbx = v8075;

    // 0x1800117f3: mov rdi, rcx
    rdi = v8083;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v3563;

    // 0x18001181c: mov r15, rax
    r15 = v8233;

    // 0x18001181f: imul r15, r11
    r15 = t306;

    // 0x180011823: mov r8, r15
    r8 = v8243;

    // 0x180011826: shr r8, 0x20
    r8 = t307;

    // 0x18001182a: mov rcx, r15
    rcx = v8243;

    // 0x18001182d: shr rcx, 0x3c
    rcx = t308;

    // 0x180011831: shr r8, cl
    r8 = t309;

    // 0x180011848: xor r8, r15
    r8 = t310;

    // 0x18001184b: imul r8, r11
    r8 = t311;

    // 0x18001184f: xor r8, rax
    r8 = t312;

    // 0x180011852: shl rbx, 0x34
    rbx = t313;

    // 0x180011856: or rbx, rdx
    rbx = t314;

    // 0x180011863: imul rdx, r8
    rdx = t315;

    // 0x180011871: xor r11, rdx
    r11 = t316;

    // 0x18001187d: imul rcx, r8
    rcx = t317;

    // 0x180011881: xor rcx, r10
    rcx = t318;

    // 0x180011888: imul r8d, r14d
    r8 = t319;

    // 0x18001188c: xor r9d, r8d
    r9 = t320;

    // 0x18001188f: mov r8, rsi
    r8 = v8227;

    // 0x180011892: mov ecx, r9d
    rcx = t320;

    // 0x180011895: shl r8, cl
    r8 = t321;

    // 0x180011898: mov rcx, rbx
    rcx = v8301;

    // 0x18001189b: mov rdx, rdi
    rdx = v8231;

    // 0x180291f30: mov rax, rcx
    rax = v8389;

    // 0x180011976: pop rbx
    rbx = v8103;

    // 0x180011977: pop rdi
    rdi = v8069;

    // 0x180011978: pop rsi
    rsi = v8111;

    // 0x180011979: pop r12
    r12 = v8105;

    // 0x18001197b: pop r14
    r14 = v8095;

    // 0x18001197d: pop r15
    r15 = v8091;

    // 0x180390143: pop rax
    rax = v8405;

    // 0x18039025e: pop rbx
    rbx = v8446;

    // 0x18039025f: pop rax
    rax = v8529;

    // 0x1803901b4: pop rax
    rax = v8656;

    // 0x180d83dc4: mov rax, qword ptr [r12]
    rax = v9083;

    // 0x1807f5d74: mov rbp, rsp
    rbp = v9176;

    // 0x1807f5d7e: mov rax, qword ptr [r12]
    rax = v9116;

    // 0x1807f5d89: mov rax, qword ptr [r12 + 8]
    rax = v8449;

    // 0x1807f5d92: mov r14, qword ptr [r12 + 0x50]
    r14 = v8640;

    // 0x1807f5d97: mov rax, qword ptr [r12 + 0x78]
    rax = v8389;

    // 0x1807f5da3: mov rax, qword ptr [r12 + 0x80]
    rax = v8391;

    // 0x1807f5db2: mov rax, qword ptr [r12 + 0xa0]
    rax = v8461;

    // 0x1807f5dbe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v9137;

    // 0x1807f5e0f: mov r13, qword ptr [r12 + 0xb8]
    r13 = v8458;

    // 0x1807f5e1b: add rsi, rax
    rsi = v9317;

    // 0x1807f5e1e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v8804;

    // 0x1807f5e2a: mov rax, qword ptr [r12 + 0xc8]
    rax = v8421;

    // 0x1807f5e39: mov rax, qword ptr [r12 + 0xf8]
    rax = v8455;

    // 0x1807f5e48: mov rax, qword ptr [r12 + 0x120]
    rax = v8452;

    // 0x1807f5e57: mov rax, qword ptr [r12 + 0x170]
    rax = v8817;

    // 0x1807f5e66: mov r9, qword ptr [r12 + 0x178]
    r9 = v8125;

    // 0x1807f5e6e: mov rbx, qword ptr [r12 + 0x38]
    rbx = v8382;

    // 0x1807f5e8b: mov r8, rax
    r8 = v9441;

    // 0x1807f5e8e: xor r8, rsi
    r8 = v9443;

    // 0x1807f5e95: mov rcx, r8
    rcx = v9454;

    // 0x1807f5e9c: mov rdi, r8
    rdi = v9454;

    // 0x1807f5eb7: mov r10, rax
    r10 = v9441;

    // 0x1807f5eba: xor r10, r8
    r10 = v9494;

    // 0x1807f5ec1: mov rcx, r10
    rcx = v9505;

    // 0x1807f5ec8: mov rsi, r10
    rsi = v9505;

    // 0x1807f5ee6: mov r10, rax
    r10 = v9441;

    // 0x1807f5ee9: xor r10, r8
    r10 = v9552;

    // 0x1807f5ef0: mov rcx, r10
    rcx = v9563;

    // 0x1807f5ef7: mov r11, r10
    r11 = v9563;

    // 0x1807f5f0e: mov r15, rcx
    r15 = v9594;

    // 0x1807f5f4a: add rbx, rdi
    rbx = t322;

    // 0x1807f5f58: sub rdi, r13
    rdi = t323;

    // 0x1807f5f5d: or rcx, r15
    rcx = v9601;

    // 0x1807f5f6d: xor rax, r8
    rax = v9718;

    // 0x1807f5f74: mov rcx, rax
    rcx = v9727;

    // 0x1807f5f7b: mov r10, rax
    r10 = v9727;

    // 0x1807f5fb4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9265;

    // 0x1807f5fbb: mov rsi, r14
    rsi = v9224;

    // 0x1807f5fc5: sub rsi, r13
    rsi = t324;

    // 0x1807f5fc8: add rsi, rcx
    rsi = t325;

    // 0x1807f5fcb: imul rdi, rax
    rdi = v9694;

    // 0x1807f5fcf: sub rsi, rdi
    rsi = t326;

    // 0x1807f5fdc: add rcx, rsi
    rcx = t327;

    // 0x1807f5fdf: add rdi, r13
    rdi = t328;

    // 0x1807f5fe7: mov rdx, qword ptr [rcx + rdi]
    rdx = v6057;

    // 0x1807f5ff5: mov r8, rdx
    r8 = v9884;

    // 0x1807f5fff: mov rcx, r8
    rcx = v9897;

    // 0x1807f6006: mov rsi, r8
    rsi = v9897;

    // 0x1807f601d: mov r11, rdx
    r11 = v9884;

    // 0x1807f6027: mov rcx, r11
    rcx = v9944;

    // 0x1807f602e: mov r8, r11
    r8 = v9944;

    // 0x1807f6050: mov r10, rdx
    r10 = v9884;

    // 0x1807f605a: mov rcx, r10
    rcx = v10006;

    // 0x1807f6061: mov r11, r10
    r11 = v10006;

    // 0x1807f60a6: mov r13, qword ptr [rbp - 0x38]
    r13 = v9252;

    // 0x1807f60aa: sub r8, r13
    r8 = t329;

    // 0x1807f60b1: add r10, r8
    r10 = t330;

    // 0x1807f60b4: sub r10, rdi
    r10 = t331;

    // 0x1807f60d0: mov r14, rdx
    r14 = v9884;

    // 0x1807f60da: mov rcx, r14
    rcx = v10148;

    // 0x1807f60e1: mov r15, r14
    r15 = v10148;

    // 0x1807f6111: or rsi, rax
    rsi = v9803;

    // 0x1807f6114: imul r10, rsi
    r10 = v10102;

    // 0x1807f611f: add r8, rax
    r8 = t332;

    // 0x1807f6122: sub r8, rdi
    r8 = t333;

    // 0x1807f6125: sub r8, r10
    r8 = t334;

    // 0x1807f6128: add rdi, r13
    rdi = t335;

    // 0x1807f612b: add rdi, r10
    rdi = t336;

    // 0x1807f6133: add rdi, r8
    rdi = v10276;

    // 0x1807f614e: mov r8, rdi
    r8 = v10298;

    // 0x1807f6158: mov rcx, r8
    rcx = v10311;

    // 0x1807f615f: mov r11, r8
    r11 = v10311;

    // 0x1807f6173: mov rbx, rdi
    rbx = v10298;

    // 0x1807f617d: mov rcx, rbx
    rcx = v10351;

    // 0x1807f6184: mov r14, rbx
    r14 = v10351;

    // 0x1807f61b6: mov r8, rdi
    r8 = v10298;

    // 0x1807f61c0: mov rcx, r8
    rcx = v10429;

    // 0x1807f61c7: mov r10, r8
    r10 = v10429;

    // 0x1807f61ce: shr r10, cl
    r10 = v10444;

    // 0x1807f61fa: mov r8, r13
    r8 = v10494;

    // 0x1807f6234: mov rcx, rdi
    rcx = v10563;

    // 0x1807f623b: mov r15, rdi
    r15 = v10563;

    // 0x1807f626e: or rcx, rsi
    rcx = v10231;

    // 0x1807f6275: imul rsi, rcx
    rsi = v10648;

    // 0x1807f6279: mov r8, rcx
    r8 = v10641;

    // 0x1807f628a: mov rcx, r9
    rcx = v9435;

    // 0x1807f628d: and rcx, r11
    rcx = t337;

    // 0x1807f6290: lea rdi, [r9 + 0x10]
    rdi = t338;

    // 0x1807f6294: and rdi, r11
    rdi = t339;

    // 0x1807f6297: shr r9, 0x2a
    r9 = t340;

    // 0x1807f629e: adc r9d, 0
    r9 = t341;

    // 0x1807f62a2: shl r9, 0x2a
    r9 = t342;

    // 0x1807f62a6: or r9, rdi
    r9 = t343;

    // 0x1807f62b3: mov rbx, rdx
    rbx = v9884;

    // 0x1807f62bd: mov rcx, rbx
    rcx = v10736;

    // 0x1807f62cb: mov r11, rbx
    r11 = v10736;

    // 0x1807f62e2: mov r15, rdx
    r15 = v9884;

    // 0x1807f62ec: mov rcx, r15
    rcx = v10794;

    // 0x1807f62f3: mov rbx, r15
    rbx = v10794;

    // 0x1807f6315: mov r14, rdx
    r14 = v9884;

    // 0x1807f6323: mov rcx, r14
    rcx = v10867;

    // 0x1807f632a: mov r15, r14
    r15 = v10867;

    // 0x1807f635c: mov rdi, r13
    rdi = v10494;

    // 0x1807f635f: mov r12, r13
    r12 = v10494;

    // 0x1807f6362: sub rdi, r9
    rdi = t344;

    // 0x1807f637e: mov rcx, rdx
    rcx = v10980;

    // 0x1807f6385: mov r13, rdx
    r13 = v10980;

    // 0x1807f63b4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9370;

    // 0x1807f63bb: add r10, r9
    r10 = t345;

    // 0x1807f63c2: add r10, rdi
    r10 = v11069;

    // 0x1807f63c5: sub r10, rsi
    r10 = t346;

    // 0x1807f63ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v9304;

    // 0x1807f63d6: add rax, r10
    rax = v11105;

    // 0x1807f63e3: mov r13, qword ptr [rcx + rax]
    r13 = v6057;

    // 0x1807f63f1: mov rdi, r13
    rdi = v11129;

    // 0x1807f63fb: mov rcx, rdi
    rcx = v11142;

    // 0x1807f6402: mov rax, rdi
    rax = v11142;

    // 0x1807f6416: mov r10, r13
    r10 = v11129;

    // 0x1807f6420: mov rcx, r10
    rcx = v11182;

    // 0x1807f6427: mov rbx, r10
    rbx = v11182;

    // 0x1807f6459: mov r9, r13
    r9 = v11129;

    // 0x1807f6463: mov rcx, r9
    rcx = v11260;

    // 0x1807f646a: mov r10, r9
    r10 = v11260;

    // 0x1807f6495: mov r10, r13
    r10 = v11129;

    // 0x1807f649f: mov rcx, r10
    rcx = v11327;

    // 0x1807f64a6: mov rbx, r10
    rbx = v11327;

    // 0x1807f64eb: mov rdi, r13
    rdi = v11129;

    // 0x1807f64f2: mov r9, r13
    r9 = v11129;

    // 0x1807f6558: mov rdi, r13
    rdi = v11129;

    // 0x1807f6580: or rsi, r8
    rsi = v10654;

    // 0x1807f6583: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10498;

    // 0x1807f658b: imul rsi, rdi
    rsi = v11683;

    // 0x1807f658f: mov r15, r12
    r15 = v10945;

    // 0x1807f6592: mov rdi, r12
    rdi = v10945;

    // 0x1807f6598: mov r8, qword ptr [rbp - 8]
    r8 = v11041;

    // 0x1807f65a0: mov r12, qword ptr [rbp - 0x50]
    r12 = v9370;

    // 0x1807f65aa: add rcx, rdi
    rcx = v11717;

    // 0x1807f65b6: mov r14, r11
    r14 = v11113;

    // 0x1807f65bd: add rax, rcx
    rax = v11749;

    // 0x1807f65ca: mov rdx, qword ptr [rcx + rax]
    rdx = v6057;

    // 0x1807f65ce: mov rax, r13
    rax = v11129;

    // 0x1807f65d8: mov rcx, r13
    rcx = v11129;

    // 0x1807f6607: mov r10, rdx
    r10 = v11773;

    // 0x1807f6611: mov rcx, r10
    rcx = v11849;

    // 0x1807f6618: mov r9, r10
    r9 = v11849;

    // 0x1807f6636: mov rdi, rdx
    rdi = v11773;

    // 0x1807f6640: mov rcx, rdi
    rcx = v11907;

    // 0x1807f6647: mov r11, rdi
    r11 = v11907;

    // 0x1807f6672: mov rdi, rdx
    rdi = v11773;

    // 0x1807f6675: mov rbx, rdx
    rbx = v11773;

    // 0x1807f6686: mov rcx, rdi
    rcx = v11987;

    // 0x1807f668d: mov r11, rdi
    r11 = v11987;

    // 0x1807f66ae: mov rsi, r15
    rsi = v11689;

    // 0x1807f66d1: mov r11, rbx
    r11 = v11967;

    // 0x1807f66db: mov rcx, r11
    rcx = v12090;

    // 0x1807f66e2: mov rbx, r11
    rbx = v12090;

    // 0x1807f671b: add rsi, rax
    rsi = v12055;

    // 0x1807f6728: mov r15, qword ptr [rbp - 0x20]
    r15 = v9265;

    // 0x1807f672f: mov r8, qword ptr [rbp - 0x10]
    r8 = v10498;

    // 0x1807f6733: mov rcx, r8
    rcx = v12199;

    // 0x1807f6746: mov rbx, rdi
    rbx = v12213;

    // 0x1807f676a: movzx r13d, byte ptr [rsi + rdx]
    r13 = t347;

    // 0x1807f676f: mov edx, r13d
    rdx = t347;

    // 0x1807f6772: not dl
    rdx = t348;

    // 0x1807f6774: movzx edx, dl
    rdx = t349;

    // 0x1807f6777: and edx, 1
    rdx = t350;

    // 0x1807f677a: or rdx, r10
    rdx = v12266;

    // 0x1807f677d: mov r8, qword ptr [rbp - 0x40]
    r8 = v10641;

    // 0x1807f6781: imul rbx, r8
    rbx = v12221;

    // 0x1807f6789: mov rsi, r12
    rsi = v11707;

    // 0x1807f678c: mov r10, r12
    r10 = v11707;

    // 0x1807f67ac: imul rcx, rdx
    rcx = t351;

    // 0x1807f67b0: add r11, rcx
    r11 = t352;

    // 0x1807f67d1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v11773;

    // 0x1807f67df: mov rcx, rbx
    rcx = v12397;

    // 0x1807f67e6: mov rax, rbx
    rax = v12397;

    // 0x1807f67fd: imul r11, rdx
    r11 = t353;

    // 0x1807f680b: mov rdi, r14
    rdi = v11757;

    // 0x1807f681d: mov r14, r8
    r14 = v12280;

    // 0x1807f6820: imul r14, rsi
    r14 = v12469;

    // 0x1807f684a: sub r14, rsi
    r14 = v12473;

    // 0x1807f6861: sub rax, rcx
    rax = v12555;

    // 0x1807f6864: mov r8, rcx
    r8 = v12551;

    // 0x1807f6875: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9884;

    // 0x1807f6880: mov rcx, rsi
    rcx = v12595;

    // 0x1807f6887: mov r9, rsi
    r9 = v12595;

    // 0x1807f68a9: mov rax, qword ptr [rbp - 0x48]
    rax = v12151;

    // 0x1807f68ba: sub r9, r8
    r9 = v12676;

    // 0x1807f68bd: sub r9, r13
    r9 = v12684;

    // 0x1807f68db: mov r15, qword ptr [rbp - 0xa0]
    r15 = v9239;

    // 0x1807f68e2: mov r10, r15
    r10 = v12723;

    // 0x1807f68e5: xor r10, rbx
    r10 = t354;

    // 0x1807f68e8: imul r10, rbx
    r10 = t355;

    // 0x1807f68ec: mov rcx, r10
    rcx = v12734;

    // 0x1807f68ef: shr rcx, 0x3c
    rcx = t356;

    // 0x1807f68f3: mov r9, r10
    r9 = v12734;

    // 0x1807f68f6: shr r9, 0x20
    r9 = t357;

    // 0x1807f68fa: shr r9, cl
    r9 = t358;

    // 0x1807f6907: mov rdx, r15
    rdx = v12723;

    // 0x1807f690a: xor rdx, rax
    rdx = t359;

    // 0x1807f690d: imul rdx, rax
    rdx = t360;

    // 0x1807f6911: mov rcx, rdx
    rcx = v12774;

    // 0x1807f6914: shr rcx, 0x3c
    rcx = t361;

    // 0x1807f6918: mov r8, rdx
    r8 = v12774;

    // 0x1807f691b: shr r8, 0x20
    r8 = t362;

    // 0x1807f691f: shr r8, cl
    r8 = t363;

    // 0x1807f6922: xor r9, r10
    r9 = t364;

    // 0x1807f6925: imul r9, rbx
    r9 = t365;

    // 0x1807f6929: xor r8, rdx
    r8 = t366;

    // 0x1807f692c: imul r8, rax
    r8 = t367;

    // 0x1807f6930: xor r9, r8
    r9 = t368;

    // 0x1807f693d: xor rax, r9
    rax = t369;

    // 0x1807f694a: mov r9, r15
    r9 = v12723;

    // 0x1807f694d: xor r9, rdx
    r9 = t370;

    // 0x1807f6950: imul r9, rdx
    r9 = t371;

    // 0x1807f6954: mov rcx, r9
    rcx = v12852;

    // 0x1807f6957: shr rcx, 0x3c
    rcx = t372;

    // 0x1807f695b: mov r10, r9
    r10 = v12852;

    // 0x1807f695e: shr r10, 0x20
    r10 = t373;

    // 0x1807f6962: shr r10, cl
    r10 = t374;

    // 0x1807f6965: xor r10, r9
    r10 = t375;

    // 0x1807f6968: imul r10, rdx
    r10 = t376;

    // 0x1807f696c: xor r10, r8
    r10 = t377;

    // 0x1807f6979: xor r9, r10
    r9 = t378;

    // 0x1807f6986: mov r10, r15
    r10 = v12723;

    // 0x1807f6989: xor r10, rdx
    r10 = t379;

    // 0x1807f698c: imul r10, rdx
    r10 = t380;

    // 0x1807f6990: mov rcx, r10
    rcx = v12919;

    // 0x1807f6993: shr rcx, 0x3c
    rcx = t381;

    // 0x1807f6997: mov rbx, r10
    rbx = v12919;

    // 0x1807f699a: shr rbx, 0x20
    rbx = t382;

    // 0x1807f699e: shr rbx, cl
    rbx = t383;

    // 0x1807f69a1: or r9, rax
    r9 = t384;

    // 0x1807f69a4: xor rbx, r10
    rbx = t385;

    // 0x1807f69a7: imul rbx, rdx
    rbx = t386;

    // 0x1807f69ab: xor rbx, r8
    rbx = t387;

    // 0x1807f69b8: xor rcx, rbx
    rcx = t388;

    // 0x1807f69bb: mov r10, rdi
    r10 = v12458;

    // 0x1807f69be: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12349;

    // 0x1807f69c6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v12282;

    // 0x1807f69d4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10641;

    // 0x1807f69d8: imul r12, rdx
    r12 = v13002;

    // 0x1807f69dc: sub r11, r12
    r11 = t389;

    // 0x1807f69f5: imul rax, rdx
    rax = v13032;

    // 0x1807f69f9: mov rdx, qword ptr [rbp - 8]
    rdx = v11041;

    // 0x1807f6a04: mov rbx, r10
    rbx = v12982;

    // 0x1807f6a07: mov r10, qword ptr [rbp - 0x28]
    r10 = v12702;

    // 0x1807f6a11: or rcx, r9
    rcx = t390;

    // 0x1807f6a14: mov r9, qword ptr [rdi + rsi]
    r9 = v6057;

    // 0x1807f6a20: mov r11, qword ptr [r11 + rcx]
    r11 = v3100;

    // 0x1807f6a2b: sete dl
    rdx = t391;

    // 0x1807f6a38: mov rdi, r15
    rdi = v12723;

    // 0x1807f6a3b: xor rdi, rsi
    rdi = t392;

    // 0x1807f6a3e: imul rdi, rsi
    rdi = t393;

    // 0x1807f6a42: mov rcx, rdi
    rcx = v13118;

    // 0x1807f6a45: shr rcx, 0x3c
    rcx = t394;

    // 0x1807f6a49: mov r15, rdi
    r15 = v13118;

    // 0x1807f6a4c: shr r15, 0x20
    r15 = t395;

    // 0x1807f6a50: shr r15, cl
    r15 = t396;

    // 0x1807f6a55: xor r15, rdi
    r15 = t397;

    // 0x1807f6a58: imul r15, rsi
    r15 = t398;

    // 0x1807f6a5c: xor r15, r8
    r15 = t399;

    // 0x1807f6a63: add r14, r15
    r14 = t400;

    // 0x1807f6a66: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12551;

    // 0x1807f6a6a: sub r14, rsi
    r14 = v13183;

    // 0x1807f6a6d: sub r14, r13
    r14 = v13193;

    // 0x1807f6a70: sub r14, r10
    r14 = v13201;

    // 0x1807f6a7d: add rcx, r14
    rcx = t401;

    // 0x1807f6a87: add rax, qword ptr [rbp - 0x68]
    rax = v13227;

    // 0x1807f6a8b: add rax, rsi
    rax = v13235;

    // 0x1807f6a8e: add rax, r13
    rax = v13243;

    // 0x1807f6a91: add rax, r10
    rax = v13251;

    // 0x1807f6aa9: add rsi, rcx
    rsi = v13269;

    // 0x1807f6ab0: mov rax, r11
    rax = v13092;

    // 0x1807f6ab6: mov r13, qword ptr [rbp - 0x40]
    r13 = v10641;

    // 0x1807f6aba: imul rax, r13
    rax = v13313;

    // 0x1807f6abe: mov r15, qword ptr [rbp - 0x98]
    r15 = v12515;

    // 0x1807f6ac5: mov rdi, r15
    rdi = v13327;

    // 0x1807f6ac8: or rdi, qword ptr [rbp - 0x10]
    rdi = v12487;

    // 0x1807f6ad0: mov rsi, qword ptr [rbp - 8]
    rsi = v13046;

    // 0x1807f6ad4: or rsi, rdx
    rsi = v13147;

    // 0x1807f6adb: or rsi, rdi
    rsi = v13331;

    // 0x1807f6ae2: mov r12, qword ptr [rbp - 0x48]
    r12 = v12654;

    // 0x1807f6ae6: or rsi, r12
    rsi = v13387;

    // 0x1807f6ae9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9211;

    // 0x1807f6aed: mov rdx, rdi
    rdx = v13396;

    // 0x1807f6af0: sub rdx, r9
    rdx = t402;

    // 0x1807f6af3: sub rdx, rax
    rdx = t403;

    // 0x1807f6b04: add rdx, rax
    rdx = v13416;

    // 0x1807f6b0b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9654;

    // 0x1807f6b12: add rdx, qword ptr [rbp - 0x38]
    rdx = t404;

    // 0x1807f6b20: mov r14, qword ptr [rbp - 0x20]
    r14 = v9265;

    // 0x1807f6b27: sub rdx, rax
    rdx = t405;

    // 0x1807f6b2a: imul rdx, r13
    rdx = v13479;

    // 0x1807f6b2e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9673;

    // 0x1807f6b35: sub rcx, rax
    rcx = t406;

    // 0x1807f6b38: sub rcx, rdx
    rcx = t407;

    // 0x1807f6b3b: mov r8, rcx
    r8 = v13501;

    // 0x1807f6b3e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9370;

    // 0x1807f6b45: add rax, rdx
    rax = t408;

    // 0x1807f6b52: add rcx, rax
    rcx = t409;

    // 0x1807f6b55: mov r11, rcx
    r11 = v13531;

    // 0x1807f6b66: mov rsi, rdi
    rsi = v13396;

    // 0x1807f6b69: xor rsi, rdx
    rsi = t410;

    // 0x1807f6b6c: imul rsi, rdx
    rsi = t411;

    // 0x1807f6b70: mov rcx, rsi
    rcx = v13556;

    // 0x1807f6b73: shr rcx, 0x3c
    rcx = t412;

    // 0x1807f6b77: mov rax, rsi
    rax = v13556;

    // 0x1807f6b7a: shr rax, 0x20
    rax = t413;

    // 0x1807f6b7e: shr rax, cl
    rax = t414;

    // 0x1807f6b81: add r11, r8
    r11 = v13539;

    // 0x1807f6b88: xor rax, rsi
    rax = t415;

    // 0x1807f6b8b: imul rax, rdx
    rax = t416;

    // 0x1807f6b99: mov rsi, rdi
    rsi = v13396;

    // 0x1807f6b9c: mov r11, rdi
    r11 = v13396;

    // 0x1807f6b9f: xor rsi, rdx
    rsi = t417;

    // 0x1807f6ba2: imul rsi, rdx
    rsi = t418;

    // 0x1807f6ba6: mov rcx, rsi
    rcx = v13628;

    // 0x1807f6ba9: shr rcx, 0x3c
    rcx = t419;

    // 0x1807f6bad: mov rdi, rsi
    rdi = v13628;

    // 0x1807f6bb0: shr rdi, 0x20
    rdi = t420;

    // 0x1807f6bb4: shr rdi, cl
    rdi = t421;

    // 0x1807f6bb7: xor rdi, rsi
    rdi = t422;

    // 0x1807f6bba: imul rdi, rdx
    rdi = t423;

    // 0x1807f6bbe: xor rdi, rax
    rdi = t424;

    // 0x1807f6bcb: xor rdx, rdi
    rdx = t425;

    // 0x1807f6bd8: mov rdi, r11
    rdi = v13619;

    // 0x1807f6bdb: xor rdi, rsi
    rdi = t426;

    // 0x1807f6bde: imul rdi, rsi
    rdi = t427;

    // 0x1807f6be2: mov rcx, rdi
    rcx = v13695;

    // 0x1807f6be5: shr rcx, 0x3c
    rcx = t428;

    // 0x1807f6be9: mov r8, rdi
    r8 = v13695;

    // 0x1807f6bec: shr r8, 0x20
    r8 = t429;

    // 0x1807f6bf0: shr r8, cl
    r8 = t430;

    // 0x1807f6bf3: xor r8, rdi
    r8 = t431;

    // 0x1807f6bf6: imul r8, rsi
    r8 = t432;

    // 0x1807f6bfa: xor r8, rax
    r8 = t433;

    // 0x1807f6c07: xor rsi, r8
    rsi = t434;

    // 0x1807f6c14: mov r8, r11
    r8 = v13619;

    // 0x1807f6c17: xor r8, rdi
    r8 = t435;

    // 0x1807f6c1a: imul r8, rdi
    r8 = t436;

    // 0x1807f6c1e: mov rcx, r8
    rcx = v13762;

    // 0x1807f6c21: mov r11, r8
    r11 = v13762;

    // 0x1807f6c24: shr rcx, 0x3c
    rcx = t437;

    // 0x1807f6c28: shr r8, 0x20
    r8 = t438;

    // 0x1807f6c2c: shr r8, cl
    r8 = t439;

    // 0x1807f6c2f: or rsi, rdx
    rsi = t440;

    // 0x1807f6c32: xor r8, r11
    r8 = t441;

    // 0x1807f6c35: imul r8, rdi
    r8 = t442;

    // 0x1807f6c39: xor r8, rax
    r8 = t443;

    // 0x1807f6c46: xor rax, r8
    rax = t444;

    // 0x1807f6c49: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9409;

    // 0x1807f6c50: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11773;

    // 0x1807f6c57: sub rcx, rdx
    rcx = t445;

    // 0x1807f6c61: or rax, rsi
    rax = t446;

    // 0x1807f6c69: setne al
    rax = t447;

    // 0x1807f6c72: mov rsi, rax
    rsi = v13859;

    // 0x1807f6c83: mov r11, r14
    r11 = v13470;

    // 0x1807f6c96: mov rax, rsi
    rax = v13866;

    // 0x1807f6c9d: add rax, rdx
    rax = v13827;

    // 0x1807f6ca6: imul r8, r13
    r8 = v13922;

    // 0x1807f6caa: mov r10, qword ptr [rbp - 0xb8]
    r10 = v13092;

    // 0x1807f6cb1: mov rdx, r10
    rdx = v13934;

    // 0x1807f6cba: mov rcx, rdx
    rcx = v13946;

    // 0x1807f6cbd: mov r14, qword ptr [rbp - 0x10]
    r14 = v12487;

    // 0x1807f6cc5: mov rsi, r9
    rsi = v13086;

    // 0x1807f6cce: sub rsi, rcx
    rsi = v13972;

    // 0x1807f6cd5: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9226;

    // 0x1807f6cdc: sub rdi, rax
    rdi = t448;

    // 0x1807f6cdf: sub rdi, r8
    rdi = t449;

    // 0x1807f6ce2: sub rdi, rcx
    rdi = v14002;

    // 0x1807f6ce5: add rcx, rsi
    rcx = v13988;

    // 0x1807f6ce8: sub rdi, rsi
    rdi = v14010;

    // 0x1807f6cee: sub rdx, rcx
    rdx = v13946;

    // 0x1807f6cf1: add r8, rcx
    r8 = v14034;

    // 0x1807f6cf4: mov rax, qword ptr [rbp - 8]
    rax = v13046;

    // 0x1807f6cf8: or rax, r12
    rax = v13387;

    // 0x1807f6cff: mov rbx, rax
    rbx = v14060;

    // 0x1807f6d06: sub rdi, rdx
    rdi = v14026;

    // 0x1807f6d09: add r8, rdx
    r8 = v14050;

    // 0x1807f6d0c: mov r12, qword ptr [rbp - 0x18]
    r12 = v13147;

    // 0x1807f6d14: add r8, rdi
    r8 = v14092;

    // 0x1807f6d21: mov rdi, r11
    rdi = v13881;

    // 0x1807f6d27: mov r11, qword ptr [rbp - 0xe8]
    r11 = v9356;

    // 0x1807f6d2e: sub r11, rcx
    r11 = t450;

    // 0x1807f6d3b: add r11, rax
    r11 = t451;

    // 0x1807f6d3e: imul r11, r13
    r11 = v14137;

    // 0x1807f6d42: add r11, rcx
    r11 = t452;

    // 0x1807f6d52: sub rcx, r11
    rcx = t453;

    // 0x1807f6d5f: add rdx, rcx
    rdx = t454;

    // 0x1807f6d62: mov rsi, rdx
    rsi = v14176;

    // 0x1807f6d76: sub rcx, r11
    rcx = t455;

    // 0x1807f6d79: sub rcx, rsi
    rcx = v14199;

    // 0x1807f6d86: add rdi, rcx
    rdi = t456;

    // 0x1807f6d8d: sub rdx, rsi
    rdx = v14176;

    // 0x1807f6d90: sub rdx, rdi
    rdx = v14229;

    // 0x1807f6d97: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9239;

    // 0x1807f6d9e: sub rcx, r11
    rcx = t457;

    // 0x1807f6da1: sub rcx, rsi
    rcx = v14251;

    // 0x1807f6da4: sub rcx, rdi
    rcx = v14259;

    // 0x1807f6da7: sub rcx, rdx
    rcx = v14267;

    // 0x1807f6daa: add rcx, rax
    rcx = t458;

    // 0x1807f6dad: add rsi, r11
    rsi = v14149;

    // 0x1807f6db0: add rsi, rdi
    rsi = v14291;

    // 0x1807f6db3: add rsi, rdx
    rsi = v14299;

    // 0x1807f6dc0: add r14, rsi
    r14 = t459;

    // 0x1807f6dc7: add r14, rcx
    r14 = v14317;

    // 0x1807f6dee: mov r13, r9
    r13 = v13086;

    // 0x1807f6df5: mov r15, r9
    r15 = v13086;

    // 0x1807f6e40: mov rsi, r9
    rsi = v13086;

    // 0x1807f6ecb: mov rsi, r10
    rsi = v13934;

    // 0x1807f6ed2: mov r15, r10
    r15 = v13934;

    // 0x1807f6f15: mov r9, r10
    r9 = v13934;

    // 0x1807f6f66: mov r10, qword ptr [rbp - 0x40]
    r10 = v10641;

    // 0x1807f6f6a: imul r11, r10
    r11 = v14996;

    // 0x1807f6f6e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v9383;

    // 0x1807f6f7b: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v13389;

    // 0x1807f6f86: add rdx, r11
    rdx = v15006;

    // 0x1807f6f8c: mov rdi, rdx
    rdi = v15042;

    // 0x1807f6f9d: mov rdx, qword ptr [rbp - 0x148]
    rdx = v9396;

    // 0x1807f6fb4: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10204;

    // 0x1807f6fc5: mov rsi, qword ptr [rbp - 0x120]
    rsi = v9783;

    // 0x1807f6fcc: or rsi, qword ptr [rbp - 0x128]
    rsi = v9594;

    // 0x1807f6fd3: or rsi, qword ptr [rbp - 0x130]
    rsi = v9634;

    // 0x1807f6fe3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v10612;

    // 0x1807f6ff1: mov r12, qword ptr [rbp - 0xf0]
    r12 = v9079;

    // 0x1807f6ff8: mov r9, qword ptr [rbp - 0x60]
    r9 = v13292;

    // 0x1807f7000: mov r11, qword ptr [rbp - 0x58]
    r11 = v13439;

    // 0x1807f7009: mov r11, qword ptr [rbp - 0x38]
    r11 = v13585;

    // 0x1807f7030: or rsi, rbx
    rsi = v15028;

    // 0x1807f7044: add rcx, rsi
    rcx = v15231;

    // 0x1807f704f: mov rax, r10
    rax = v15004;

    // 0x1807f7052: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12654;

    // 0x1807f7056: or rax, rcx
    rax = v15258;

    // 0x1807f7059: or rax, qword ptr [rbp - 0x80]
    rax = v15262;

    // 0x1807f705d: or rax, qword ptr [rbp - 0x68]
    rax = v15269;

    // 0x1807f7061: imul rax, qword ptr [rbp - 0x90]
    rax = v13829;

    // 0x1807f7069: add rax, qword ptr [rbp - 0x88]
    rax = t460;

    // 0x1807f7078: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13331;

    // 0x1807f707c: or rdx, rcx
    rdx = v15260;

    // 0x1807f707f: mov rcx, qword ptr [rbp - 0x150]
    rcx = v9422;

    // 0x1807f7086: mov rax, qword ptr [rbp - 0xd0]
    rax = v11129;

    // 0x1807f708d: sub rax, rcx
    rax = t461;

    // 0x1807f709e: imul rax, rcx
    rax = t462;

    // 0x1807f70a2: add rcx, rdx
    rcx = v15315;

    // 0x1807f70a5: sub rax, rdx
    rax = v15333;

    // 0x1807f70ad: add rax, rcx
    rax = v15337;

    // 0x1807f70c9: add rax, qword ptr [rbp - 0x28]
    rax = t463;

    // 0x1807f70e7: mov rax, r10
    rax = v15004;

    // 0x1807f70ea: imul r8, r10
    r8 = v15409;

    // 0x1807f70f8: imul rax, rcx
    rax = v15423;

    // 0x1807f70fc: mov rdi, rax
    rdi = v15425;

    // 0x1807f7112: sub rdi, rcx
    rdi = v15429;

    // 0x1807f712a: sub rdi, rdx
    rdi = v15439;

    // 0x1807f7135: sub rdi, rax
    rdi = v15461;

    // 0x1807f714a: mov rdi, r8
    rdi = v15419;

    // 0x1807f7154: add rdi, rcx
    rdi = v15505;

    // 0x1807f7157: add rdi, rdx
    rdi = v15513;

    // 0x1807f715a: add rdi, rax
    rdi = v15521;

    // 0x1807f715d: add rdi, rsi
    rdi = v15529;

    // 0x1807f7177: pop rbp
    rbp = v8125;

    // 0x1803c9acf: mov rsp, r12
    rsp = v15133;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v15148;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15161;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14106;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14329;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8316;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8461;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8458;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15050;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8653;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15239;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15287;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8115;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15357;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8125;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8407;

    // 0x1800cb36b: mov r14, r9
    r14 = v15617;

    // 0x1800cb36e: mov rbx, r8
    rbx = v15595;

    // 0x1800cb371: mov rdi, rdx
    rdi = v15605;

    // 0x1800cb374: mov rsi, rcx
    rsi = v15603;

    // 0x1800cb381: mov rdx, r9
    rdx = v15617;

    // 0x1800cb388: mov r12, rdx
    r12 = v15759;

    // 0x1800cb38f: mov rcx, rdx
    rcx = v15759;

    // 0x1800cb3a0: xor r12, r9
    r12 = 0x883e7293680fcef1;

    // 0x1800cb3be: xor rcx, rax
    rcx = 0x8ae7cb63a3c01312;

    // 0x1800cb3d9: xor rdx, rax
    rdx = 0x528bd84ffdbd3da9;

    // 0x1800cb3e6: imul rax, r12
    rax = 0x4d993da04326c6f;

    // 0x1800cb3f1: sub r8, rax
    r8 = 0x96c4027200b5a8a9;

    // 0x1800cb3f4: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t471;
    *(uint8_t*)0x7fff001fee7e = t472;
    *(uint8_t*)0x7fff001fee7d = t473;
    *(uint8_t*)0x7fff001fee7c = t474;
    *(uint8_t*)0x7fff001fee7b = t475;
    *(uint8_t*)0x7fff001fee7a = t476;
    *(uint8_t*)0x7fff001fee79 = t477;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t485;
    *(uint8_t*)0x7fff001feebe = t486;
    *(uint8_t*)0x7fff001feebd = t487;
    *(uint8_t*)0x7fff001feebc = t488;
    *(uint8_t*)0x7fff001feebb = t489;
    *(uint8_t*)0x7fff001feeba = t490;
    *(uint8_t*)0x7fff001feeb9 = t491;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t492;
    *(uint8_t*)0x7fff001feec6 = t493;
    *(uint8_t*)0x7fff001feec5 = t494;
    *(uint8_t*)0x7fff001feec4 = t495;
    *(uint8_t*)0x7fff001feec3 = t496;
    *(uint8_t*)0x7fff001feec2 = t497;
    *(uint8_t*)0x7fff001feec1 = t498;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t499;
    *(uint8_t*)0x7fff001feee6 = t500;
    *(uint8_t*)0x7fff001feee5 = t501;
    *(uint8_t*)0x7fff001feee4 = t502;
    *(uint8_t*)0x7fff001feee3 = t503;
    *(uint8_t*)0x7fff001feee2 = t504;
    *(uint8_t*)0x7fff001feee1 = t505;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t506;
    *(uint8_t*)0x7fff001feefe = t507;
    *(uint8_t*)0x7fff001feefd = t508;
    *(uint8_t*)0x7fff001feefc = t509;
    *(uint8_t*)0x7fff001feefb = t510;
    *(uint8_t*)0x7fff001feefa = t511;
    *(uint8_t*)0x7fff001feef9 = t512;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t513;
    *(uint8_t*)0x7fff001fef0e = t514;
    *(uint8_t*)0x7fff001fef0d = t515;
    *(uint8_t*)0x7fff001fef0c = t516;
    *(uint8_t*)0x7fff001fef0b = t517;
    *(uint8_t*)0x7fff001fef0a = t518;
    *(uint8_t*)0x7fff001fef09 = t519;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t520;
    *(uint8_t*)0x7fff001fef36 = t521;
    *(uint8_t*)0x7fff001fef35 = t522;
    *(uint8_t*)0x7fff001fef34 = t523;
    *(uint8_t*)0x7fff001fef33 = t524;
    *(uint8_t*)0x7fff001fef32 = t525;
    *(uint8_t*)0x7fff001fef31 = t526;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t527;
    *(uint8_t*)0x7fff001fef66 = t528;
    *(uint8_t*)0x7fff001fef65 = t529;
    *(uint8_t*)0x7fff001fef64 = t530;
    *(uint8_t*)0x7fff001fef63 = t531;
    *(uint8_t*)0x7fff001fef62 = t532;
    *(uint8_t*)0x7fff001fef61 = t533;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t534;
    *(uint8_t*)0x7fff001fef7e = t535;
    *(uint8_t*)0x7fff001fef7d = t536;
    *(uint8_t*)0x7fff001fef7c = t537;
    *(uint8_t*)0x7fff001fef7b = t538;
    *(uint8_t*)0x7fff001fef7a = t539;
    *(uint8_t*)0x7fff001fef79 = t540;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t541;
    *(uint8_t*)0x7fff001fefbe = t542;
    *(uint8_t*)0x7fff001fefbd = t543;
    *(uint8_t*)0x7fff001fefbc = t544;
    *(uint8_t*)0x7fff001fefbb = t545;
    *(uint8_t*)0x7fff001fefba = t546;
    *(uint8_t*)0x7fff001fefb9 = t547;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d25b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18157d369: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18157d377: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18157d38c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18102148a: push rbp
    *(uint8_t*)0x7fff001fee37 = t541;
    *(uint8_t*)0x7fff001fee36 = t542;
    *(uint8_t*)0x7fff001fee35 = t543;
    *(uint8_t*)0x7fff001fee34 = t544;
    *(uint8_t*)0x7fff001fee33 = t545;
    *(uint8_t*)0x7fff001fee32 = t546;
    *(uint8_t*)0x7fff001fee31 = t547;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810214b1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2d6f115bcd38de9c;

    // 0x1810214f3: lea r9d, [rcx + 0x10]
    *(bytes<0>*)<sym> = t548;

    // 0x1810214fa: mov edi, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1810214fc: and edi, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x1810214ff: and r9d, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x181021506: mov ebx, esi
    *(bytes<0>*)<sym> = t552;

    // 0x181021508: and ebx, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x181021511: cmp r9d, edi
    *(bytes<0>*)<sym> = t554;

    // 0x181021514: mov edi, esi
    *(bytes<0>*)<sym> = t552;

    // 0x181021516: adc edi, 0
    *(bytes<0>*)<sym> = t555;

    // 0x181021526: and r8d, r11d
    *(bytes<0>*)<sym> = t556;

    // 0x18102152d: cmp r8d, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x181021534: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2980;

    // 0x181021544: mov ebx, edi
    *(bytes<0>*)<sym> = t558;

    // 0x181021546: adc ebx, 0
    *(bytes<0>*)<sym> = t559;

    // 0x18102154e: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t560;
    *(uint8_t*)0x7fff001fee16 = t561;
    *(uint8_t*)0x7fff001fee15 = t562;
    *(uint8_t*)0x7fff001fee14 = t563;
    *(uint8_t*)0x7fff001fee13 = t564;
    *(uint8_t*)0x7fff001fee12 = t565;
    *(uint8_t*)0x7fff001fee11 = t566;
    *(uint64_t*)0x7fff001fee10 = v3007;

    // 0x181021557: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t567;
    *(uint8_t*)0x7fff001fed46 = t568;
    *(uint8_t*)0x7fff001fed45 = t569;
    *(uint8_t*)0x7fff001fed44 = t570;
    *(uint8_t*)0x7fff001fed43 = t571;
    *(uint8_t*)0x7fff001fed42 = t572;
    *(uint8_t*)0x7fff001fed41 = t573;
    *(uint64_t*)0x7fff001fed40 = v3020;

    // 0x181021563: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v3033;

    // 0x18102156f: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t574;
    *(uint8_t*)0x7fff001fed3e = t575;
    *(uint8_t*)0x7fff001fed3d = t576;
    *(uint8_t*)0x7fff001fed3c = t577;
    *(uint8_t*)0x7fff001fed3b = t578;
    *(uint8_t*)0x7fff001fed3a = t579;
    *(uint8_t*)0x7fff001fed39 = t580;
    *(uint64_t*)0x7fff001fed38 = v3046;

    // 0x18102157e: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t581;
    *(uint8_t*)0x7fff001fed36 = t582;
    *(uint8_t*)0x7fff001fed35 = t583;
    *(uint8_t*)0x7fff001fed34 = t584;
    *(uint8_t*)0x7fff001fed33 = t585;
    *(uint8_t*)0x7fff001fed32 = t586;
    *(uint8_t*)0x7fff001fed31 = t587;
    *(uint64_t*)0x7fff001fed30 = v3059;

    // 0x18102158d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t588;
    *(uint8_t*)0x7fff001fee26 = t589;
    *(uint8_t*)0x7fff001fee25 = t590;
    *(uint8_t*)0x7fff001fee24 = t591;
    *(uint8_t*)0x7fff001fee23 = t592;
    *(uint8_t*)0x7fff001fee22 = t593;
    *(uint8_t*)0x7fff001fee21 = t594;
    *(uint64_t*)0x7fff001fee20 = v3072;

    // 0x1810215a1: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t595;
    *(uint8_t*)0x7fff001fed26 = t596;
    *(uint8_t*)0x7fff001fed25 = t597;
    *(uint8_t*)0x7fff001fed24 = t598;
    *(uint8_t*)0x7fff001fed23 = t599;
    *(uint8_t*)0x7fff001fed22 = t600;
    *(uint8_t*)0x7fff001fed21 = t601;
    *(uint64_t*)0x7fff001fed20 = v3087;

    // 0x1810215b8: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t602;
    *(uint8_t*)0x7fff001fedee = t603;
    *(uint8_t*)0x7fff001feded = t604;
    *(uint8_t*)0x7fff001fedec = t605;
    *(uint8_t*)0x7fff001fedeb = t606;
    *(uint8_t*)0x7fff001fedea = t607;
    *(uint8_t*)0x7fff001fede9 = t608;
    *(uint64_t*)0x7fff001fede8 = v3102;

    // 0x1810215c4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t609;
    *(uint8_t*)0x7fff001fedb6 = t610;
    *(uint8_t*)0x7fff001fedb5 = t611;
    *(uint8_t*)0x7fff001fedb4 = t612;
    *(uint8_t*)0x7fff001fedb3 = t613;
    *(uint8_t*)0x7fff001fedb2 = t614;
    *(uint8_t*)0x7fff001fedb1 = t615;
    *(uint64_t*)0x7fff001fedb0 = v3115;

    // 0x1810215d0: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v3128;

    // 0x1810215df: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v3141;

    // 0x1810215e6: mov qword ptr [r10 + r13], r11
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x60;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x4;
    *(uint64_t*)0x7fff001ff090 = v3100;

    // 0x18102160a: cmp rax, r10
    *(bytes<0>*)<sym> = 0x3caf8e6398ce2907;

    // 0x181021610: mov dword ptr [rbp - 0x14], ebx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x18102161f: cmp rax, r10
    *(bytes<0>*)<sym> = 0x3caf8e6398ce2908;

    // 0x18102167d: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t616;
    *(uint8_t*)0x7fff001fed4e = t617;
    *(uint8_t*)0x7fff001fed4d = t618;
    *(uint8_t*)0x7fff001fed4c = t619;
    *(uint8_t*)0x7fff001fed4b = t620;
    *(uint8_t*)0x7fff001fed4a = t621;
    *(uint8_t*)0x7fff001fed49 = t622;
    *(uint64_t*)0x7fff001fed48 = v3085;

    // 0x18102168e: mov qword ptr [r10 + r14], r11
    *(uint8_t*)0x7fff001ff0f7 = t623;
    *(uint8_t*)0x7fff001ff0f6 = t624;
    *(uint8_t*)0x7fff001ff0f5 = t625;
    *(uint8_t*)0x7fff001ff0f4 = t626;
    *(uint8_t*)0x7fff001ff0f3 = t627;
    *(uint8_t*)0x7fff001ff0f2 = t628;
    *(uint8_t*)0x7fff001ff0f1 = t629;
    *(uint64_t*)0x7fff001ff0f0 = v3349;

    // 0x181021692: lea r10d, [rcx + 0x18]
    *(bytes<0>*)<sym> = t630;

    // 0x18102169c: and r10d, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x1810216a2: cmp r10d, 0x18
    *(bytes<0>*)<sym> = t632;

    // 0x1810216aa: lea ebx, [r11 + rsi]
    *(bytes<0>*)<sym> = t633;

    // 0x1810216bb: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = t634;

    // 0x1810216c5: and r14d, r11d
    *(bytes<0>*)<sym> = t635;

    // 0x1810216c8: add r14d, edi
    *(bytes<0>*)<sym> = t636;

    // 0x1810216e9: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3247;

    // 0x18102172c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2826;

    // 0x181021730: mov qword ptr [r11 + r10], r9
    *(uint8_t*)0x7fff001ff027 = t637;
    *(uint8_t*)0x7fff001ff026 = t638;
    *(uint8_t*)0x7fff001ff025 = t639;
    *(uint8_t*)0x7fff001ff024 = t640;
    *(uint8_t*)0x7fff001ff023 = t641;
    *(uint8_t*)0x7fff001ff022 = t642;
    *(uint8_t*)0x7fff001ff021 = t643;
    *(uint64_t*)0x7fff001ff020 = v3563;

    // 0x181021734: add ecx, 0x20
    *(bytes<0>*)<sym> = t644;

    // 0x181021737: and ecx, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x18102173c: cmp ecx, 0x20
    *(bytes<0>*)<sym> = t646;

    // 0x181021742: add esi, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x181021751: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t648;

    // 0x18102175b: and r8d, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x18102175e: add r8d, edi
    *(bytes<0>*)<sym> = t650;

    // 0x181021786: movups xmmword ptr [rsi + rcx], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x18102179a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1810217e9: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3828;

    // 0x1810217f8: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x18102180f: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810218c7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb610749c6ca74a8;

    // 0x1810218de: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3982;

    // 0x181021913: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4231;

    // 0x181021948: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4293;

    // 0x181021963: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4331;

    // 0x181021972: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x181021a64: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t651;
    *(uint8_t*)0x7fff001fed5e = t652;
    *(uint8_t*)0x7fff001fed5d = t653;
    *(uint8_t*)0x7fff001fed5c = t654;
    *(uint8_t*)0x7fff001fed5b = t655;
    *(uint8_t*)0x7fff001fed5a = t656;
    *(uint8_t*)0x7fff001fed59 = t657;
    *(uint64_t*)0x7fff001fed58 = v4635;

    // 0x181021ab9: cmp r15, rcx
    *(bytes<0>*)<sym> = t658;

    // 0x181021ac4: and eax, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x181021ac6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t660;
    *(uint8_t*)0x7fff001fed7e = t661;
    *(uint8_t*)0x7fff001fed7d = t662;
    *(uint8_t*)0x7fff001fed7c = t663;
    *(uint8_t*)0x7fff001fed7b = t664;
    *(uint8_t*)0x7fff001fed7a = t665;
    *(uint8_t*)0x7fff001fed79 = t666;
    *(uint64_t*)0x7fff001fed78 = v4752;

    // 0x181021bbc: cmp r15, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x181021bf9: and r8d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x181021bfc: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t669;
    *(uint8_t*)0x7fff001fed86 = t670;
    *(uint8_t*)0x7fff001fed85 = t671;
    *(uint8_t*)0x7fff001fed84 = t672;
    *(uint8_t*)0x7fff001fed83 = t673;
    *(uint8_t*)0x7fff001fed82 = t674;
    *(uint8_t*)0x7fff001fed81 = t675;
    *(uint64_t*)0x7fff001fed80 = v5103;

    // 0x181021c0d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t676;
    *(uint8_t*)0x7fff001fed76 = t677;
    *(uint8_t*)0x7fff001fed75 = t678;
    *(uint8_t*)0x7fff001fed74 = t679;
    *(uint8_t*)0x7fff001fed73 = t680;
    *(uint8_t*)0x7fff001fed72 = t681;
    *(uint8_t*)0x7fff001fed71 = t682;
    *(uint64_t*)0x7fff001fed70 = v5132;

    // 0x181021d1c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5445;

    // 0x181021d40: mov dword ptr [rbp - 0x4c], ecx
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x181021d62: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x181021d7d: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5578;

    // 0x181021d8b: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t683;
    *(uint8_t*)0x7fff001fee0e = t684;
    *(uint8_t*)0x7fff001fee0d = t685;
    *(uint8_t*)0x7fff001fee0c = t686;
    *(uint8_t*)0x7fff001fee0b = t687;
    *(uint8_t*)0x7fff001fee0a = t688;
    *(uint8_t*)0x7fff001fee09 = t689;
    *(uint64_t*)0x7fff001fee08 = v5596;

    // 0x181021df7: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v5731;

    // 0x181021e0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181021e53: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181021e6b: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v5056;

    // 0x181021ea0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181021ebe: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5986;

    // 0x181021ef4: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xb4;
    *(uint8_t*)0x7fff001fee06 = 0xc4;
    *(uint8_t*)0x7fff001fee05 = 0x5;
    *(uint8_t*)0x7fff001fee04 = 0x6b;
    *(uint8_t*)0x7fff001fee03 = 0x96;
    *(uint8_t*)0x7fff001fee02 = 0xf7;
    *(uint8_t*)0x7fff001fee01 = 0x15;
    *(uint64_t*)0x7fff001fee00 = v6057;

    // 0x181021f0f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6098;

    // 0x181021f1c: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v5749;

    // 0x18102204c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v6466;

    // 0x181022081: and edi, r11d
    *(bytes<0>*)<sym> = t690;

    // 0x1810220cc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t691;
    *(uint8_t*)0x7fff001fedf6 = t692;
    *(uint8_t*)0x7fff001fedf5 = t693;
    *(uint8_t*)0x7fff001fedf4 = t694;
    *(uint8_t*)0x7fff001fedf3 = t695;
    *(uint8_t*)0x7fff001fedf2 = t696;
    *(uint8_t*)0x7fff001fedf1 = t697;
    *(uint64_t*)0x7fff001fedf0 = v6542;

    // 0x1810220d7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t698;
    *(uint8_t*)0x7fff001fee0e = t699;
    *(uint8_t*)0x7fff001fee0d = t700;
    *(uint8_t*)0x7fff001fee0c = t701;
    *(uint8_t*)0x7fff001fee0b = t702;
    *(uint8_t*)0x7fff001fee0a = t703;
    *(uint8_t*)0x7fff001fee09 = t704;
    *(uint64_t*)0x7fff001fee08 = v6668;

    // 0x181022141: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t705;
    *(uint8_t*)0x7fff001fee16 = t706;
    *(uint8_t*)0x7fff001fee15 = t707;
    *(uint8_t*)0x7fff001fee14 = t708;
    *(uint8_t*)0x7fff001fee13 = t709;
    *(uint8_t*)0x7fff001fee12 = t710;
    *(uint8_t*)0x7fff001fee11 = t711;
    *(uint64_t*)0x7fff001fee10 = v6815;

    // 0x18102217b: mov ebx, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x181022238: mov edx, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x181022240: and edx, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x181022243: lea r8d, [rcx + 8]
    *(bytes<0>*)<sym> = t715;

    // 0x181022247: and r8d, r13d
    *(bytes<0>*)<sym> = t716;

    // 0x181022251: mov r15d, r14d
    *(bytes<0>*)<sym> = t717;

    // 0x181022254: and r15d, r13d
    *(bytes<0>*)<sym> = t718;

    // 0x181022257: cmp r8d, edx
    *(bytes<0>*)<sym> = t719;

    // 0x18102225a: adc r14d, 0
    *(bytes<0>*)<sym> = t720;

    // 0x18102225e: and r13d, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18102226c: cmp r13d, r15d
    *(bytes<0>*)<sym> = t722;

    // 0x18102227a: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t723;
    *(uint8_t*)0x7fff001fee46 = t724;
    *(uint8_t*)0x7fff001fee45 = t725;
    *(uint8_t*)0x7fff001fee44 = t726;
    *(uint8_t*)0x7fff001fee43 = t727;
    *(uint8_t*)0x7fff001fee42 = t728;
    *(uint8_t*)0x7fff001fee41 = t729;
    *(uint64_t*)0x7fff001fee40 = v7251;

    // 0x18102227d: mov qword ptr [r14 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t730;
    *(uint8_t*)0x7fff001fee7e = t731;
    *(uint8_t*)0x7fff001fee7d = t732;
    *(uint8_t*)0x7fff001fee7c = t733;
    *(uint8_t*)0x7fff001fee7b = t734;
    *(uint8_t*)0x7fff001fee7a = t735;
    *(uint8_t*)0x7fff001fee79 = t736;
    *(uint64_t*)0x7fff001fee78 = v6738;

    // 0x181022281: mov qword ptr [r14 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t737;
    *(uint8_t*)0x7fff001feebe = t738;
    *(uint8_t*)0x7fff001feebd = t739;
    *(uint8_t*)0x7fff001feebc = t740;
    *(uint8_t*)0x7fff001feebb = t741;
    *(uint8_t*)0x7fff001feeba = t742;
    *(uint8_t*)0x7fff001feeb9 = t743;
    *(uint64_t*)0x7fff001feeb8 = v6762;

    // 0x181022285: mov qword ptr [r14 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t744;
    *(uint8_t*)0x7fff001feec6 = t745;
    *(uint8_t*)0x7fff001feec5 = t746;
    *(uint8_t*)0x7fff001feec4 = t747;
    *(uint8_t*)0x7fff001feec3 = t748;
    *(uint8_t*)0x7fff001feec2 = t749;
    *(uint8_t*)0x7fff001feec1 = t750;
    *(uint64_t*)0x7fff001feec0 = v6795;

    // 0x181022290: mov qword ptr [r14 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t751;
    *(uint8_t*)0x7fff001feefe = t752;
    *(uint8_t*)0x7fff001feefd = t753;
    *(uint8_t*)0x7fff001feefc = t754;
    *(uint8_t*)0x7fff001feefb = t755;
    *(uint8_t*)0x7fff001feefa = t756;
    *(uint8_t*)0x7fff001feef9 = t757;
    *(uint64_t*)0x7fff001feef8 = v7297;

    // 0x181022297: mov qword ptr [r14 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t758;
    *(uint8_t*)0x7fff001fef0e = t759;
    *(uint8_t*)0x7fff001fef0d = t760;
    *(uint8_t*)0x7fff001fef0c = t761;
    *(uint8_t*)0x7fff001fef0b = t762;
    *(uint8_t*)0x7fff001fef0a = t763;
    *(uint8_t*)0x7fff001fef09 = t764;
    *(uint64_t*)0x7fff001fef08 = v6852;

    // 0x18102229e: mov qword ptr [r14 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t765;
    *(uint8_t*)0x7fff001fef66 = t766;
    *(uint8_t*)0x7fff001fef65 = t767;
    *(uint8_t*)0x7fff001fef64 = t768;
    *(uint8_t*)0x7fff001fef63 = t769;
    *(uint8_t*)0x7fff001fef62 = t770;
    *(uint8_t*)0x7fff001fef61 = t771;
    *(uint64_t*)0x7fff001fef60 = v7139;

    // 0x1810222a5: mov qword ptr [r14 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t772;
    *(uint8_t*)0x7fff001fef7e = t773;
    *(uint8_t*)0x7fff001fef7d = t774;
    *(uint8_t*)0x7fff001fef7c = t775;
    *(uint8_t*)0x7fff001fef7b = t776;
    *(uint8_t*)0x7fff001fef7a = t777;
    *(uint8_t*)0x7fff001fef79 = t778;
    *(uint64_t*)0x7fff001fef78 = v7011;

    // 0x1810222ac: mov qword ptr [r14 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7131;

    // 0x1810222b3: adc ecx, 0
    *(bytes<0>*)<sym> = t779;

    // 0x18102233a: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181022353: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810223b7: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t780;
    *(uint8_t*)0x7fff001fefde = t781;
    *(uint8_t*)0x7fff001fefdd = t782;
    *(uint8_t*)0x7fff001fefdc = t783;
    *(uint8_t*)0x7fff001fefdb = t784;
    *(uint8_t*)0x7fff001fefda = t785;
    *(uint8_t*)0x7fff001fefd9 = t786;
    *(uint64_t*)0x7fff001fefd8 = v7685;

    // 0x18102242c: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t787;
    *(uint8_t*)0x7fff001fefe6 = t788;
    *(uint8_t*)0x7fff001fefe5 = t789;
    *(uint8_t*)0x7fff001fefe4 = t790;
    *(uint8_t*)0x7fff001fefe3 = t791;
    *(uint8_t*)0x7fff001fefe2 = t792;
    *(uint8_t*)0x7fff001fefe1 = t793;
    *(uint64_t*)0x7fff001fefe0 = v7812;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t794;
    *(uint8_t*)0x7fff001feff6 = t795;
    *(uint8_t*)0x7fff001feff5 = t796;
    *(uint8_t*)0x7fff001feff4 = t797;
    *(uint8_t*)0x7fff001feff3 = t798;
    *(uint8_t*)0x7fff001feff2 = t799;
    *(uint8_t*)0x7fff001feff1 = t800;
    *(uint64_t*)0x7fff001feff0 = v8091;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t801;
    *(uint8_t*)0x7fff001fefee = t802;
    *(uint8_t*)0x7fff001fefed = t803;
    *(uint8_t*)0x7fff001fefec = t804;
    *(uint8_t*)0x7fff001fefeb = t805;
    *(uint8_t*)0x7fff001fefea = t806;
    *(uint8_t*)0x7fff001fefe9 = t807;
    *(uint64_t*)0x7fff001fefe8 = v8095;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v8105;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t808;
    *(uint8_t*)0x7fff001fefde = t809;
    *(uint8_t*)0x7fff001fefdd = t810;
    *(uint8_t*)0x7fff001fefdc = t811;
    *(uint8_t*)0x7fff001fefdb = t812;
    *(uint8_t*)0x7fff001fefda = t813;
    *(uint8_t*)0x7fff001fefd9 = t814;
    *(uint64_t*)0x7fff001fefd8 = v8111;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t815;
    *(uint8_t*)0x7fff001fefd6 = t816;
    *(uint8_t*)0x7fff001fefd5 = t817;
    *(uint8_t*)0x7fff001fefd4 = t818;
    *(uint8_t*)0x7fff001fefd3 = t819;
    *(uint8_t*)0x7fff001fefd2 = t820;
    *(uint8_t*)0x7fff001fefd1 = t821;
    *(uint64_t*)0x7fff001fefd0 = v8069;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t822;
    *(uint8_t*)0x7fff001fefce = t823;
    *(uint8_t*)0x7fff001fefcd = t824;
    *(uint8_t*)0x7fff001fefcc = t825;
    *(uint8_t*)0x7fff001fefcb = t826;
    *(uint8_t*)0x7fff001fefca = t827;
    *(uint8_t*)0x7fff001fefc9 = t828;
    *(uint64_t*)0x7fff001fefc8 = v8103;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = t829;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x17 = t830;
    *(uint8_t*)0x16 = t831;
    *(uint8_t*)0x15 = t832;
    *(uint8_t*)0x14 = t833;
    *(uint8_t*)0x13 = t834;
    *(uint8_t*)0x12 = t835;
    *(uint8_t*)0x11 = t836;
    *(uint64_t*)0x10 = v8227;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x1f = t837;
    *(uint8_t*)0x1e = t838;
    *(uint8_t*)0x1d = t839;
    *(uint8_t*)0x1c = t840;
    *(uint8_t*)0x1b = t841;
    *(uint8_t*)0x1a = t842;
    *(uint8_t*)0x19 = t843;
    *(uint64_t*)0x18 = v8347;

    // 0x180011888: imul r8d, r14d
    *(bytes<0>*)<sym> = t844;

    // 0x18001188c: xor r9d, r8d
    *(bytes<0>*)<sym> = t845;

    // 0x18001189e: call 0x180291f30
    *(uint64_t*)0x7fff001fef98 = 0x1800118a3;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t846;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint16_t*)0x0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t847;
    *(uint8_t*)0x7fff001fee4e = t848;
    *(uint8_t*)0x7fff001fee4d = t849;
    *(uint8_t*)0x7fff001fee4c = t850;
    *(uint8_t*)0x7fff001fee4b = t851;
    *(uint8_t*)0x7fff001fee4a = t852;
    *(uint8_t*)0x7fff001fee49 = t853;
    *(uint64_t*)0x7fff001fee48 = v8449;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t854;
    *(uint8_t*)0x7fff001fee36 = t855;
    *(uint8_t*)0x7fff001fee35 = t856;
    *(uint8_t*)0x7fff001fee34 = t857;
    *(uint8_t*)0x7fff001fee33 = t858;
    *(uint8_t*)0x7fff001fee32 = t859;
    *(uint8_t*)0x7fff001fee31 = t860;
    *(uint64_t*)0x7fff001fee30 = v8405;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8515;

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
    *(uint8_t*)0x7fff001fee7f = t861;
    *(uint8_t*)0x7fff001fee7e = t862;
    *(uint8_t*)0x7fff001fee7d = t863;
    *(uint8_t*)0x7fff001fee7c = t864;
    *(uint8_t*)0x7fff001fee7b = t865;
    *(uint8_t*)0x7fff001fee7a = t866;
    *(uint8_t*)0x7fff001fee79 = t867;
    *(uint64_t*)0x7fff001fee78 = v8382;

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
    *(uint8_t*)0x7fff001fee2f = t868;
    *(uint8_t*)0x7fff001fee2e = t869;
    *(uint8_t*)0x7fff001fee2d = t870;
    *(uint8_t*)0x7fff001fee2c = t871;
    *(uint8_t*)0x7fff001fee2b = t872;
    *(uint8_t*)0x7fff001fee2a = t873;
    *(uint8_t*)0x7fff001fee29 = t874;
    *(uint64_t*)0x7fff001fee28 = v8529;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t875;
    *(uint8_t*)0x7fff001fee26 = t876;
    *(uint8_t*)0x7fff001fee25 = t877;
    *(uint8_t*)0x7fff001fee24 = t878;
    *(uint8_t*)0x7fff001fee23 = t879;
    *(uint8_t*)0x7fff001fee22 = t880;
    *(uint8_t*)0x7fff001fee21 = t881;
    *(uint64_t*)0x7fff001fee20 = v8446;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8640;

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
    *(uint8_t*)0x7fff001feebf = t882;
    *(uint8_t*)0x7fff001feebe = t883;
    *(uint8_t*)0x7fff001feebd = t884;
    *(uint8_t*)0x7fff001feebc = t885;
    *(uint8_t*)0x7fff001feebb = t886;
    *(uint8_t*)0x7fff001feeba = t887;
    *(uint8_t*)0x7fff001feeb9 = t888;
    *(uint64_t*)0x7fff001feeb8 = v8389;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t889;
    *(uint8_t*)0x7fff001feec6 = t890;
    *(uint8_t*)0x7fff001feec5 = t891;
    *(uint8_t*)0x7fff001feec4 = t892;
    *(uint8_t*)0x7fff001feec3 = t893;
    *(uint8_t*)0x7fff001feec2 = t894;
    *(uint8_t*)0x7fff001feec1 = t895;
    *(uint64_t*)0x7fff001feec0 = v8391;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t896;
    *(uint8_t*)0x7fff001feece = t897;
    *(uint8_t*)0x7fff001feecd = t898;
    *(uint8_t*)0x7fff001feecc = t899;
    *(uint8_t*)0x7fff001feecb = t900;
    *(uint8_t*)0x7fff001feeca = t901;
    *(uint8_t*)0x7fff001feec9 = t902;
    *(uint64_t*)0x7fff001feec8 = v8316;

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
    *(uint8_t*)0x7fff001feee7 = t903;
    *(uint8_t*)0x7fff001feee6 = t904;
    *(uint8_t*)0x7fff001feee5 = t905;
    *(uint8_t*)0x7fff001feee4 = t906;
    *(uint8_t*)0x7fff001feee3 = t907;
    *(uint8_t*)0x7fff001feee2 = t908;
    *(uint8_t*)0x7fff001feee1 = t909;
    *(uint64_t*)0x7fff001feee0 = v8461;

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
    *(uint8_t*)0x7fff001feeff = t910;
    *(uint8_t*)0x7fff001feefe = t911;
    *(uint8_t*)0x7fff001feefd = t912;
    *(uint8_t*)0x7fff001feefc = t913;
    *(uint8_t*)0x7fff001feefb = t914;
    *(uint8_t*)0x7fff001feefa = t915;
    *(uint8_t*)0x7fff001feef9 = t916;
    *(uint64_t*)0x7fff001feef8 = v8458;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t917;
    *(uint8_t*)0x7fff001fee36 = t918;
    *(uint8_t*)0x7fff001fee35 = t919;
    *(uint8_t*)0x7fff001fee34 = t920;
    *(uint8_t*)0x7fff001fee33 = t921;
    *(uint8_t*)0x7fff001fee32 = t922;
    *(uint8_t*)0x7fff001fee31 = t923;
    *(uint64_t*)0x7fff001fee30 = v8656;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8804;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v8421;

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
    *(uint8_t*)0x7fff001fef37 = t924;
    *(uint8_t*)0x7fff001fef36 = t925;
    *(uint8_t*)0x7fff001fef35 = t926;
    *(uint8_t*)0x7fff001fef34 = t927;
    *(uint8_t*)0x7fff001fef33 = t928;
    *(uint8_t*)0x7fff001fef32 = t929;
    *(uint8_t*)0x7fff001fef31 = t930;
    *(uint64_t*)0x7fff001fef30 = v8653;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8455;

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
    *(uint8_t*)0x7fff001fef67 = t931;
    *(uint8_t*)0x7fff001fef66 = t932;
    *(uint8_t*)0x7fff001fef65 = t933;
    *(uint8_t*)0x7fff001fef64 = t934;
    *(uint8_t*)0x7fff001fef63 = t935;
    *(uint8_t*)0x7fff001fef62 = t936;
    *(uint8_t*)0x7fff001fef61 = t937;
    *(uint64_t*)0x7fff001fef60 = v8452;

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
    *(uint8_t*)0x7fff001fef7f = t938;
    *(uint8_t*)0x7fff001fef7e = t939;
    *(uint8_t*)0x7fff001fef7d = t940;
    *(uint8_t*)0x7fff001fef7c = t941;
    *(uint8_t*)0x7fff001fef7b = t942;
    *(uint8_t*)0x7fff001fef7a = t943;
    *(uint8_t*)0x7fff001fef79 = t944;
    *(uint64_t*)0x7fff001fef78 = v8115;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefb7 = t945;
    *(uint8_t*)0x7fff001fefb6 = t946;
    *(uint8_t*)0x7fff001fefb5 = t947;
    *(uint8_t*)0x7fff001fefb4 = t948;
    *(uint8_t*)0x7fff001fefb3 = t949;
    *(uint8_t*)0x7fff001fefb2 = t950;
    *(uint8_t*)0x7fff001fefb1 = t951;
    *(uint64_t*)0x7fff001fefb0 = v8817;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t952;
    *(uint8_t*)0x7fff001fefbe = t953;
    *(uint8_t*)0x7fff001fefbd = t954;
    *(uint8_t*)0x7fff001fefbc = t955;
    *(uint8_t*)0x7fff001fefbb = t956;
    *(uint8_t*)0x7fff001fefba = t957;
    *(uint8_t*)0x7fff001fefb9 = t958;
    *(uint64_t*)0x7fff001fefb8 = v8125;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8407;

    // 0x1803bd9ed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9083;

    // 0x180d83dd5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9116;

    // 0x180d83de6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9137;

    // 0x1807f5d73: push rbp
    *(uint8_t*)0x7fff001fee37 = t952;
    *(uint8_t*)0x7fff001fee36 = t953;
    *(uint8_t*)0x7fff001fee35 = t954;
    *(uint8_t*)0x7fff001fee34 = t955;
    *(uint8_t*)0x7fff001fee33 = t956;
    *(uint8_t*)0x7fff001fee32 = t957;
    *(uint8_t*)0x7fff001fee31 = t958;
    *(uint64_t*)0x7fff001fee30 = v8125;

    // 0x1807f5d82: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x10;
    *(uint8_t*)0x7fff001fed8e = 0x61;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x8f;
    *(uint8_t*)0x7fff001fed8b = 0x71;
    *(uint8_t*)0x7fff001fed8a = 0xd;
    *(uint8_t*)0x7fff001fed89 = 0x1b;
    *(uint64_t*)0x7fff001fed88 = v9198;

    // 0x1807f5d8e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t959;
    *(uint8_t*)0x7fff001fedb6 = t960;
    *(uint8_t*)0x7fff001fedb5 = t961;
    *(uint8_t*)0x7fff001fedb4 = t962;
    *(uint8_t*)0x7fff001fedb3 = t963;
    *(uint8_t*)0x7fff001fedb2 = t964;
    *(uint8_t*)0x7fff001fedb1 = t965;
    *(uint64_t*)0x7fff001fedb0 = v9211;

    // 0x1807f5d9c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t966;
    *(uint8_t*)0x7fff001fed2e = t967;
    *(uint8_t*)0x7fff001fed2d = t968;
    *(uint8_t*)0x7fff001fed2c = t969;
    *(uint8_t*)0x7fff001fed2b = t970;
    *(uint8_t*)0x7fff001fed2a = t971;
    *(uint8_t*)0x7fff001fed29 = t972;
    *(uint64_t*)0x7fff001fed28 = v9226;

    // 0x1807f5dab: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t973;
    *(uint8_t*)0x7fff001fed96 = t974;
    *(uint8_t*)0x7fff001fed95 = t975;
    *(uint8_t*)0x7fff001fed94 = t976;
    *(uint8_t*)0x7fff001fed93 = t977;
    *(uint8_t*)0x7fff001fed92 = t978;
    *(uint8_t*)0x7fff001fed91 = t979;
    *(uint64_t*)0x7fff001fed90 = v9239;

    // 0x1807f5dba: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t980;
    *(uint8_t*)0x7fff001fedfe = t981;
    *(uint8_t*)0x7fff001fedfd = t982;
    *(uint8_t*)0x7fff001fedfc = t983;
    *(uint8_t*)0x7fff001fedfb = t984;
    *(uint8_t*)0x7fff001fedfa = t985;
    *(uint8_t*)0x7fff001fedf9 = t986;
    *(uint64_t*)0x7fff001fedf8 = v9252;

    // 0x1807f5dc6: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x5f;
    *(uint8_t*)0x7fff001fee16 = 0xce;
    *(uint8_t*)0x7fff001fee15 = 0x35;
    *(uint8_t*)0x7fff001fee14 = 0xbe;
    *(uint8_t*)0x7fff001fee13 = 0x90;
    *(uint8_t*)0x7fff001fee12 = 0x69;
    *(uint8_t*)0x7fff001fee11 = 0x15;
    *(uint64_t*)0x7fff001fee10 = v9265;

    // 0x1807f5de3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd78e1117a78b7d9a;

    // 0x1807f5dea: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9304;

    // 0x1807f5df1: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v9224;

    // 0x1807f5e26: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v9370;

    // 0x1807f5e32: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x80;
    *(uint8_t*)0x7fff001fecf2 = 0x29;
    *(uint8_t*)0x7fff001fecf1 = 0x1f;
    *(uint64_t*)0x7fff001fecf0 = v9383;

    // 0x1807f5e41: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v9396;

    // 0x1807f5e50: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t987;
    *(uint8_t*)0x7fff001feda6 = t988;
    *(uint8_t*)0x7fff001feda5 = t989;
    *(uint8_t*)0x7fff001feda4 = t990;
    *(uint8_t*)0x7fff001feda3 = t991;
    *(uint8_t*)0x7fff001feda2 = t992;
    *(uint8_t*)0x7fff001feda1 = t993;
    *(uint64_t*)0x7fff001feda0 = v9409;

    // 0x1807f5e5f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t994;
    *(uint8_t*)0x7fff001fece6 = t995;
    *(uint8_t*)0x7fff001fece5 = t996;
    *(uint8_t*)0x7fff001fece4 = t997;
    *(uint8_t*)0x7fff001fece3 = t998;
    *(uint8_t*)0x7fff001fece2 = t999;
    *(uint8_t*)0x7fff001fece1 = t1000;
    *(uint64_t*)0x7fff001fece0 = v9422;

    // 0x1807f5f11: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9594;

    // 0x1807f5f2f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9634;

    // 0x1807f5f43: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x31;
    *(uint8_t*)0x7fff001fed5e = 0xa8;
    *(uint8_t*)0x7fff001fed5d = 0x68;
    *(uint8_t*)0x7fff001fed5c = 0x30;
    *(uint8_t*)0x7fff001fed5b = 0xb3;
    *(uint8_t*)0x7fff001fed5a = 0x65;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v9654;

    // 0x1807f5f4d: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t1001;
    *(uint8_t*)0x7fff001fed56 = t1002;
    *(uint8_t*)0x7fff001fed55 = t1003;
    *(uint8_t*)0x7fff001fed54 = t1004;
    *(uint8_t*)0x7fff001fed53 = t1005;
    *(uint8_t*)0x7fff001fed52 = t1006;
    *(uint8_t*)0x7fff001fed51 = t1007;
    *(uint64_t*)0x7fff001fed50 = v9673;

    // 0x1807f5f9e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9783;

    // 0x1807f5fbe: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t1008;
    *(uint8_t*)0x7fff001fed4e = t1009;
    *(uint8_t*)0x7fff001fed4d = t1010;
    *(uint8_t*)0x7fff001fed4c = t1011;
    *(uint8_t*)0x7fff001fed4b = t1012;
    *(uint8_t*)0x7fff001fed4a = t1013;
    *(uint8_t*)0x7fff001fed49 = t1014;
    *(uint64_t*)0x7fff001fed48 = v9356;

    // 0x1807f60bc: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0xbf;
    *(uint8_t*)0x7fff001fed1e = 0xfd;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xf;
    *(uint8_t*)0x7fff001fed1b = 0xaf;
    *(uint8_t*)0x7fff001fed1a = 0xf5;
    *(uint8_t*)0x7fff001fed19 = 0xdc;
    *(uint64_t*)0x7fff001fed18 = v10117;

    // 0x1807f6104: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x5f;
    *(uint8_t*)0x7fff001fed26 = 0xed;
    *(uint8_t*)0x7fff001fed25 = 0x1b;
    *(uint8_t*)0x7fff001fed24 = 0x5c;
    *(uint8_t*)0x7fff001fed23 = 0xce;
    *(uint8_t*)0x7fff001fed22 = 0xb9;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v10204;

    // 0x1807f6201: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v10498;

    // 0x1807f6218: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x7f;
    *(uint8_t*)0x7fff001fed36 = 0xab;
    *(uint8_t*)0x7fff001fed35 = 0xeb;
    *(uint8_t*)0x7fff001fed34 = 0x35;
    *(uint8_t*)0x7fff001fed33 = 0xf7;
    *(uint8_t*)0x7fff001fed32 = 0xf7;
    *(uint8_t*)0x7fff001fed31 = 0xfe;
    *(uint64_t*)0x7fff001fed30 = v10534;

    // 0x1807f625c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x75;
    *(uint8_t*)0x7fff001fed3e = 0x11;
    *(uint8_t*)0x7fff001fed3d = 0x36;
    *(uint8_t*)0x7fff001fed3c = 0xed;
    *(uint8_t*)0x7fff001fed3b = 0xdb;
    *(uint8_t*)0x7fff001fed3a = 0xc6;
    *(uint8_t*)0x7fff001fed39 = 0x6e;
    *(uint64_t*)0x7fff001fed38 = v10612;

    // 0x1807f627c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10641;

    // 0x1807f629b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t1015;

    // 0x1807f629e: adc r9d, 0
    *(bytes<0>*)<sym> = t1016;

    // 0x1807f62c4: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v9079;

    // 0x1807f6318: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9884;

    // 0x1807f634b: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v10823;

    // 0x1807f63a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf40e7c7dc1449060;

    // 0x1807f63b0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v11041;

    // 0x1807f6525: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1807f6532: test r14d, r14d
    *(bytes<0>*)<sym> = 0x2cefea51;

    // 0x1807f6546: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6579: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11661;

    // 0x1807f65d1: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0xb4;
    *(uint8_t*)0x7fff001fed66 = 0xc4;
    *(uint8_t*)0x7fff001fed65 = 0x5;
    *(uint8_t*)0x7fff001fed64 = 0x6b;
    *(uint8_t*)0x7fff001fed63 = 0x96;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0x15;
    *(uint64_t*)0x7fff001fed60 = v11129;

    // 0x1807f65f3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1807f6678: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xb4;
    *(uint8_t*)0x7fff001fedae = 0xc4;
    *(uint8_t*)0x7fff001fedad = 0x5;
    *(uint8_t*)0x7fff001fedac = 0x6b;
    *(uint8_t*)0x7fff001fedab = 0x96;
    *(uint8_t*)0x7fff001fedaa = 0xf7;
    *(uint8_t*)0x7fff001feda9 = 0x15;
    *(uint64_t*)0x7fff001feda8 = v11773;

    // 0x1807f6700: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1243808a0d1e0752;

    // 0x1807f6710: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v12151;

    // 0x1807f676a: movzx r13d, byte ptr [rsi + rdx]
    *(bytes<0>*)<sym> = t1017;

    // 0x1807f6774: movzx edx, dl
    *(bytes<0>*)<sym> = t1018;
    *(bytes<0>*)<sym> = t1019;

    // 0x1807f6777: and edx, 1
    *(bytes<0>*)<sym> = t1020;

    // 0x1807f6785: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v12282;

    // 0x1807f67b3: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t1021;
    *(uint8_t*)0x7fff001fedde = t1022;
    *(uint8_t*)0x7fff001feddd = t1023;
    *(uint8_t*)0x7fff001feddc = t1024;
    *(uint8_t*)0x7fff001feddb = t1025;
    *(uint8_t*)0x7fff001fedda = t1026;
    *(uint8_t*)0x7fff001fedd9 = t1027;
    *(uint64_t*)0x7fff001fedd8 = v12349;

    // 0x1807f6834: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12487;

    // 0x1807f683c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v12500;

    // 0x1807f6843: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12515;

    // 0x1807f6867: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v12551;

    // 0x1807f68af: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12654;

    // 0x1807f68cd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12702;

    // 0x1807f6a00: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v13046;

    // 0x1807f6a24: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v13092;

    // 0x1807f6a5f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t1028;
    *(uint8_t*)0x7fff001fee0e = t1029;
    *(uint8_t*)0x7fff001fee0d = t1030;
    *(uint8_t*)0x7fff001fee0c = t1031;
    *(uint8_t*)0x7fff001fee0b = t1032;
    *(uint8_t*)0x7fff001fee0a = t1033;
    *(uint8_t*)0x7fff001fee09 = t1034;
    *(uint64_t*)0x7fff001fee08 = v13165;

    // 0x1807f6aa1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13147;

    // 0x1807f6aac: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x38;
    *(uint8_t*)0x7fff001fedd6 = 0xce;
    *(uint8_t*)0x7fff001fedd5 = 0x5c;
    *(uint8_t*)0x7fff001fedd4 = 0x8;
    *(uint8_t*)0x7fff001fedd3 = 0x6b;
    *(uint8_t*)0x7fff001fedd2 = 0x6;
    *(uint8_t*)0x7fff001fedd1 = 0x9a;
    *(uint64_t*)0x7fff001fedd0 = v13292;

    // 0x1807f6acc: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13331;

    // 0x1807f6ad7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13351;

    // 0x1807f6ade: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13369;

    // 0x1807f6afd: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13389;

    // 0x1807f6b07: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v13439;

    // 0x1807f6b84: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t1035;
    *(uint8_t*)0x7fff001fedfe = t1036;
    *(uint8_t*)0x7fff001fedfd = t1037;
    *(uint8_t*)0x7fff001fedfc = t1038;
    *(uint8_t*)0x7fff001fedfb = t1039;
    *(uint8_t*)0x7fff001fedfa = t1040;
    *(uint8_t*)0x7fff001fedf9 = t1041;
    *(uint64_t*)0x7fff001fedf8 = v13585;

    // 0x1807f6c5a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t1042;
    *(uint8_t*)0x7fff001feda6 = t1043;
    *(uint8_t*)0x7fff001feda5 = t1044;
    *(uint8_t*)0x7fff001feda4 = t1045;
    *(uint8_t*)0x7fff001feda3 = t1046;
    *(uint8_t*)0x7fff001feda2 = t1047;
    *(uint8_t*)0x7fff001feda1 = t1048;
    *(uint64_t*)0x7fff001feda0 = v13829;

    // 0x1807f6c75: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13859;

    // 0x1807f6d02: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14060;

    // 0x1807f6e06: cmp edx, eax
    *(bytes<0>*)<sym> = 0x16f7154e;

    // 0x1807f6e0e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfb9dd578;

    // 0x1807f6e4f: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x131015ae;

    // 0x1807f6e5d: cmp eax, edx
    *(bytes<0>*)<sym> = 0xd31015ae;

    // 0x1807f6e65: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x1bdff5bc;

    // 0x1807f6e71: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1bdff5bc;

    // 0x1807f6ee3: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x400;

    // 0x1807f6eed: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x1807f6f24: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1807f6f31: cmp eax, edx
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1807f6f43: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfffe0000;

    // 0x1807f6ffc: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0xce;
    *(uint8_t*)0x7fff001fee45 = 0x5c;
    *(uint8_t*)0x7fff001fee44 = 0x8;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0x6;
    *(uint8_t*)0x7fff001fee41 = 0x9a;
    *(uint64_t*)0x7fff001fee40 = v15135;

    // 0x1807f7004: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v15148;

    // 0x1807f700d: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t1049;
    *(uint8_t*)0x7fff001fee7e = t1050;
    *(uint8_t*)0x7fff001fee7d = t1051;
    *(uint8_t*)0x7fff001fee7c = t1052;
    *(uint8_t*)0x7fff001fee7b = t1053;
    *(uint8_t*)0x7fff001fee7a = t1054;
    *(uint8_t*)0x7fff001fee79 = t1055;
    *(uint64_t*)0x7fff001fee78 = v15161;

    // 0x1807f7012: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v14106;

    // 0x1807f7017: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t1056;
    *(uint8_t*)0x7fff001feec6 = t1057;
    *(uint8_t*)0x7fff001feec5 = t1058;
    *(uint8_t*)0x7fff001feec4 = t1059;
    *(uint8_t*)0x7fff001feec3 = t1060;
    *(uint8_t*)0x7fff001feec2 = t1061;
    *(uint8_t*)0x7fff001feec1 = t1062;
    *(uint64_t*)0x7fff001feec0 = v14329;

    // 0x1807f701f: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x61;
    *(uint8_t*)0x7fff001fef0e = 0x9b;
    *(uint8_t*)0x7fff001fef0d = 0x2c;
    *(uint8_t*)0x7fff001fef0c = 0x91;
    *(uint8_t*)0x7fff001fef0b = 0x67;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0x2a;
    *(uint64_t*)0x7fff001fef08 = v15050;

    // 0x1807f7047: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x61;
    *(uint8_t*)0x7fff001fef3e = 0x9b;
    *(uint8_t*)0x7fff001fef3d = 0x4c;
    *(uint8_t*)0x7fff001fef3c = 0x91;
    *(uint8_t*)0x7fff001fef3b = 0x67;
    *(uint8_t*)0x7fff001fef3a = 0x3f;
    *(uint8_t*)0x7fff001fef39 = 0x2e;
    *(uint64_t*)0x7fff001fef38 = v15239;

    // 0x1807f7070: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1063;
    *(uint8_t*)0x7fff001fef66 = t1064;
    *(uint8_t*)0x7fff001fef65 = t1065;
    *(uint8_t*)0x7fff001fef64 = t1066;
    *(uint8_t*)0x7fff001fef63 = t1067;
    *(uint8_t*)0x7fff001fef62 = t1068;
    *(uint8_t*)0x7fff001fef61 = t1069;
    *(uint64_t*)0x7fff001fef60 = v15287;

    // 0x1807f70b0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1070;
    *(uint8_t*)0x7fff001fefb6 = t1071;
    *(uint8_t*)0x7fff001fefb5 = t1072;
    *(uint8_t*)0x7fff001fefb4 = t1073;
    *(uint8_t*)0x7fff001fefb3 = t1074;
    *(uint8_t*)0x7fff001fefb2 = t1075;
    *(uint8_t*)0x7fff001fefb1 = t1076;
    *(uint64_t*)0x7fff001fefb0 = v15357;

    // 0x1807f70cd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1077;
    *(uint8_t*)0x7fff001fefde = t1078;
    *(uint8_t*)0x7fff001fefdd = t1079;
    *(uint8_t*)0x7fff001fefdc = t1080;
    *(uint8_t*)0x7fff001fefdb = t1081;
    *(uint8_t*)0x7fff001fefda = t1082;
    *(uint8_t*)0x7fff001fefd9 = t1083;
    *(uint64_t*)0x7fff001fefd8 = v15386;

    // 0x1803c9ad2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1803c9ad7;

    // 0x1803c9adf: call 0x1800cb35e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1803c9ae4;

    // 0x1800cb35e: push r15
    *(uint8_t*)0x7fff001feff7 = t1084;
    *(uint8_t*)0x7fff001feff6 = t1085;
    *(uint8_t*)0x7fff001feff5 = t1086;
    *(uint8_t*)0x7fff001feff4 = t1087;
    *(uint8_t*)0x7fff001feff3 = t1088;
    *(uint8_t*)0x7fff001feff2 = t1089;
    *(uint8_t*)0x7fff001feff1 = t1090;
    *(uint64_t*)0x7fff001feff0 = v15611;

    // 0x1800cb360: push r14
    *(uint8_t*)0x7fff001fefef = t1091;
    *(uint8_t*)0x7fff001fefee = t1092;
    *(uint8_t*)0x7fff001fefed = t1093;
    *(uint8_t*)0x7fff001fefec = t1094;
    *(uint8_t*)0x7fff001fefeb = t1095;
    *(uint8_t*)0x7fff001fefea = t1096;
    *(uint8_t*)0x7fff001fefe9 = t1097;
    *(uint64_t*)0x7fff001fefe8 = v15615;

    // 0x1800cb362: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x61;
    *(uint8_t*)0x7fff001fefe6 = 0x9b;
    *(uint8_t*)0x7fff001fefe5 = 0x4c;
    *(uint8_t*)0x7fff001fefe4 = 0x91;
    *(uint8_t*)0x7fff001fefe3 = 0x67;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0x2e;
    *(uint64_t*)0x7fff001fefe0 = v15625;

    // 0x1800cb364: push rsi
    *(uint8_t*)0x7fff001fefdf = t1098;
    *(uint8_t*)0x7fff001fefde = t1099;
    *(uint8_t*)0x7fff001fefdd = t1100;
    *(uint8_t*)0x7fff001fefdc = t1101;
    *(uint8_t*)0x7fff001fefdb = t1102;
    *(uint8_t*)0x7fff001fefda = t1103;
    *(uint8_t*)0x7fff001fefd9 = t1104;
    *(uint64_t*)0x7fff001fefd8 = v15631;

    // 0x1800cb365: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x60;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x4;
    *(uint64_t*)0x7fff001fefd0 = v15589;

    // 0x1800cb366: push rbx
    *(uint8_t*)0x7fff001fefcf = t1105;
    *(uint8_t*)0x7fff001fefce = t1106;
    *(uint8_t*)0x7fff001fefcd = t1107;
    *(uint8_t*)0x7fff001fefcc = t1108;
    *(uint8_t*)0x7fff001fefcb = t1109;
    *(uint8_t*)0x7fff001fefca = t1110;
    *(uint8_t*)0x7fff001fefc9 = t1111;
    *(uint64_t*)0x7fff001fefc8 = v15623;

    // 0x1800cb3f4: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xb3;
    *(uint64_t*)0x7fff001fef88 = 0x1800cb3f7;

    // 0x96c4027200b5b439: add byte ptr [rax], al
    *(uint8_t*)0x4d993da04326c6f = 0x27;
```
