# Devirtualized pseudocode — chain bdll_1803d5647

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d5647` |
| seed | `0x12e0ef693cbe0370` |
| insns_emulated | `4000` |
| expected_insns | `2804` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1802928f5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2770 |
| raw mem_writes | 15066 |
| stmts after lifting | 17836 |
| constant-only writes before fold | 15458 |
| constant-only writes after fold  | 15458 |
| byte-stores coalesced | 1075 |
| stmts killed by DCE | 3093 |
| CSE duplicate RHS avoided | 102 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.41 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001fece8
   rcx = 0x7fff00201970
   rdx = 0x8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fea78
   rip = 0x1802928fc
```

## CSE common sub-expressions

```
    t1 = (v2828 - v2815)
    t2 = (v3378 ^ v3376)
    t3 = (v3382 * v3376)
    t4 = (v3438 >> 0x24)
    t5 = zext<?>(v3449)
    t6 = (v3442 >> (zext<64>(extract<7:0>(v3414)) & 0x3f))
    t7 = (v3452 ^ v3389)
    t8 = (v3479 ^ v3466)
    t9 = (v3481 * v3466)
   t10 = (v3503 >> 0x24)
   t11 = zext<?>(v3514)
   t12 = (v3507 >> (zext<64>(extract<7:0>(v3496)) & 0x3f))
   t13 = (v3459 * v3376)
   t14 = (v3517 ^ v3488)
   t15 = (v3528 * v3466)
   t16 = (v3524 ^ v3535)
   t17 = concat(0x760ad2aae6ec5f, ((v3554 == 1) ? 0x1 : 0x0))
   t18 = (v3575 ^ v3562)
   t19 = (v3577 * v3562)
   t20 = (v3603 >> 0x24)
   t21 = zext<?>(v3618)
   t22 = (v3611 >> (zext<64>(extract<7:0>(v3596)) & 0x3f))
   t23 = (v3621 ^ v3584)
   t24 = (v3628 * v3562)
   t25 = (v3635 ^ v3535)
   t26 = concat(0x0, ((v3672 == 1) ? 0x1 : 0x0))
   t27 = (v3685 ^ v3683)
   t28 = (v3687 * v3683)
   t29 = (v3709 >> 0x24)
   t30 = zext<?>(v3720)
   t31 = (v3713 >> (zext<64>(extract<7:0>(v3702)) & 0x3f))
   t32 = (v3723 ^ v3694)
   t33 = (v3730 * v3683)
   t34 = (v3737 ^ v3535)
   t35 = concat(0x0, ((v3756 == 1) ? 0x1 : 0x0))
   t36 = concat(0x760ad2aae6ec5f, (((v3554 == 1) ? 0x1 : 0x0) & ((v3756 == 1) ? 0x1 : 0x0)))
   t37 = (v4197 & v4195)
   t38 = (v4206 >> 0x27)
   t39 = (0x34 + v3964)
   t40 = (v4215 & v4195)
   t41 = zext<?>(v4232)
   t42 = zext<?>(v4235)
   t43 = (v4236 << 0x27)
   t44 = (v4244 | v4217)
   t45 = (v4260 - v4251)
   t46 = (v3964 + 0x30)
   t47 = (v4278 & v4195)
   t48 = zext<?>(v4301)
   t49 = (v4302 << 0x27)
   t50 = (v4310 | v4286)
   t51 = (v4333 - v4317)
   t52 = (v4335 + v4326)
   t53 = (v4351 - v4317)
   t54 = (v4381 + v4373)
   t55 = (v4748 - v4750)
   t56 = (v4915 - v4750)
   t57 = (v4963 - v4946)
   t58 = (v5055 ^ v5051)
   t59 = (v5057 * v5051)
   t60 = (v5085 >> 0x22)
   t61 = (v5113 >> 0x6)
   t62 = zext<?>(v5124)
   t63 = (v5117 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t64 = (v5127 ^ v5064)
   t65 = (v5134 * v5051)
   t66 = (v5147 ^ v5145)
   t67 = (v5149 * v5145)
   t68 = (v5160 >> 0x22)
   t69 = (v5171 >> 0x6)
   t70 = zext<?>(v5182)
   t71 = (v5175 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
   t72 = (v5185 ^ v5156)
   t73 = (v5192 * v5145)
   t74 = (v5141 ^ v5199)
   t75 = (v5212 ^ v5210)
   t76 = (v5214 * v5210)
   t77 = (v5225 >> 0x22)
   t78 = (v5236 ^ v5203)
   t79 = (v5245 >> 0x6)
   t80 = zext<?>(v5256)
   t81 = (v5249 >> (zext<64>(extract<7:0>(v5229)) & 0x3f))
   t82 = (v5259 ^ v5221)
   t83 = (v5266 * v5210)
   t84 = (v5273 ^ v5199)
   t85 = (v5284 ^ v5277)
   t86 = (v5286 | v5238)
   t87 = concat(0x0, ((v5380 == 1) ? 0x1 : 0x0))
   t88 = (v5386 ^ v5384)
   t89 = (v5388 * v5384)
   t90 = (v5399 >> 0x22)
   t91 = (v5410 >> 0x6)
   t92 = zext<?>(v5421)
   t93 = (v5414 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
   t94 = (v5424 ^ v5395)
   t95 = (v5431 * v5384)
   t96 = (v5438 ^ v5199)
   t97 = concat(0x0, ((v5473 == 1) ? 0x1 : 0x0))
   t98 = (v5053 ^ v5477)
   t99 = (v5479 * v5477)
  t100 = (v5490 >> 0x22)
  t101 = (v5501 >> 0x6)
  t102 = zext<?>(v5512)
  t103 = (v5505 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
  t104 = (v5522 + v5524)
  t105 = (v5515 ^ v5486)
  t106 = (v5547 * v5477)
  t107 = (v5554 ^ v5199)
  t108 = (v5685 + v5565)
  t109 = (v5687 + v5677)
  t110 = zext<?>(v5837)
  t111 = concat(extract<63:8>(v5838), (((v3672 == 1) ? 0x1 : 0x0) & ((v3554 == 1) ? 0x1 : 0x0)))
  t112 = concat(extract<63:8>(v5838), 0x0)
  t113 = (v5869 ^ v5867)
  t114 = (v5871 * v5867)
  t115 = concat(extract<63:8>(v5838), 0x40)
  t116 = concat(extract<63:8>(v5838), 0x24)
  t117 = (v5893 >> 0x24)
  t118 = zext<?>(v5904)
  t119 = (v5897 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
  t120 = (v5907 ^ v5878)
  t121 = (v5923 * v5867)
  t122 = (v5930 ^ v3535)
  t123 = (v5720 + v5934)
  t124 = (v6003 + v5995)
  t125 = (v6230 - v6223)
  t126 = (v6240 + v6232)
  t127 = (v7013 + v5558)
  t128 = (v7275 + v7267)
  t129 = (v7861 ^ v7859)
  t130 = (v7865 * v7859)
  t131 = (v7885 >> 0xa)
  t132 = (v7913 >> 0x32)
  t133 = zext<?>(v7924)
  t134 = (v7917 >> (zext<64>(extract<7:0>(v7889)) & 0x3f))
  t135 = (v7927 ^ v7872)
  t136 = (v7934 * v7859)
  t137 = (v7947 ^ v7945)
  t138 = (v7949 * v7945)
  t139 = (v7960 >> 0xa)
  t140 = (v7971 >> 0x32)
  t141 = zext<?>(v7982)
  t142 = (v7975 >> (zext<64>(extract<7:0>(v7964)) & 0x3f))
  t143 = (v7985 ^ v7956)
  t144 = (v7992 * v7945)
  t145 = (v7941 ^ v7999)
  t146 = (v8080 ^ v8067)
  t147 = (v8082 * v8067)
  t148 = (v8093 >> 0xa)
  t149 = (v8108 >> 0x32)
  t150 = zext<?>(v8123)
  t151 = (v8116 >> (zext<64>(extract<7:0>(v8101)) & 0x3f))
  t152 = (v8126 ^ v8089)
  t153 = (v8133 * v8067)
  t154 = (v8140 ^ v8051)
  t155 = concat(0x0, ((v8177 == 1) ? 0x1 : 0x0))
  t156 = (v8190 ^ v8188)
  t157 = (v8192 * v8188)
  t158 = (v8203 >> 0xa)
  t159 = (v8214 >> 0x32)
  t160 = zext<?>(v8225)
  t161 = (v8218 >> (zext<64>(extract<7:0>(v8207)) & 0x3f))
  t162 = (v8228 ^ v8199)
  t163 = (v8235 * v8188)
  t164 = (v8242 ^ v8051)
  t165 = concat(0x0, ((v8268 == 1) ? 0x1 : 0x0))
  t166 = (v8693 ^ v8691)
  t167 = (v8695 * v8691)
  t168 = (v8723 >> 0x4)
  t169 = (v8751 >> 0x28)
  t170 = zext<?>(v8762)
  t171 = (v8755 >> (zext<64>(extract<7:0>(v8727)) & 0x3f))
  t172 = (v8765 ^ v8702)
  t173 = (v8781 ^ v8779)
  t174 = (v8783 * v8779)
  t175 = (v8794 >> 0x4)
  t176 = (v8805 >> 0x28)
  t177 = zext<?>(v8816)
  t178 = (v8809 >> (zext<64>(extract<7:0>(v8798)) & 0x3f))
  t179 = (v8772 * v8691)
  t180 = (v8819 ^ v8790)
  t181 = (v8830 * v8779)
  t182 = (v8826 ^ v8837)
  t183 = (v8848 ^ v8841)
  t184 = (v8859 ^ v8857)
  t185 = (v8872 * v8857)
  t186 = (v8883 >> 0x4)
  t187 = (v8898 >> 0x28)
  t188 = zext<?>(v8913)
  t189 = (v8906 >> (zext<64>(extract<7:0>(v8891)) & 0x3f))
  t190 = (v8916 ^ v8879)
  t191 = (v8923 * v8857)
  t192 = (v8930 ^ v8837)
  t193 = (v8952 ^ v8945)
  t194 = (v8954 | v8850)
  t195 = concat(extract<63:8>(v8879), ((v8966 == 1) ? 0x1 : 0x0))
  t196 = (v8689 ^ v8970)
  t197 = (v8972 * v8970)
  t198 = (v8983 >> 0x4)
  t199 = (v8994 >> 0x28)
  t200 = zext<?>(v9005)
  t201 = (v8998 >> (zext<64>(extract<7:0>(v8987)) & 0x3f))
  t202 = (v9008 ^ v8979)
  t203 = (v9015 * v8970)
  t204 = concat(extract<63:8>(v8879), 0x0)
  t205 = (v9022 ^ v8837)
  t206 = concat(0x0, ((v9057 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, (((v8268 == 1) ? 0x1 : 0x0) & 0x1))
  t208 = concat(0x0, ((((v8268 == 1) ? 0x1 : 0x0) & 0x1) & ((v8061 == 1) ? 0x1 : 0x0)))
  t209 = zext<?>(v9109)
  t210 = zext<?>(v9112)
  t211 = zext<?>(v9120)
  t212 = (v9184 * v9177)
  t213 = (v9177 * v9190)
  t214 = extract<127:64>((zext<?>(v9177) * 0xe24909b01d7b2fd4))
  t215 = (v9193 + v9186)
  t216 = (v9197 + v9207)
  t217 = ((v9228 + v9199) + zext<?>(v9211))
  t218 = (v10999 ^ v10995)
  t219 = (v11001 * v10995)
  t220 = (v11029 >> 0x2c)
  t221 = (v11055 >> 0x10)
  t222 = zext<?>(v11066)
  t223 = (v11059 >> (zext<64>(extract<7:0>(v11033)) & 0x3f))
  t224 = (v11069 ^ v11008)
  t225 = (v11076 * v10995)
  t226 = (v11089 ^ v11087)
  t227 = (v11091 * v11087)
  t228 = (v11102 >> 0x2c)
  t229 = (v11113 >> 0x10)
  t230 = zext<?>(v11124)
  t231 = (v11117 >> (zext<64>(extract<7:0>(v11106)) & 0x3f))
  t232 = (v11127 ^ v11098)
  t233 = (v11134 * v11087)
  t234 = (v11147 ^ v11145)
  t235 = (v11149 * v11145)
  t236 = (v11160 >> 0x2c)
  t237 = (v11171 >> 0x10)
  t238 = zext<?>(v11182)
  t239 = (v11175 >> (zext<64>(extract<7:0>(v11164)) & 0x3f))
  t240 = (v11185 ^ v11156)
  t241 = (v11192 * v11145)
  t242 = (v11199 ^ v11141)
  t243 = (v11212 ^ v11210)
  t244 = (v11214 * v11210)
  t245 = (v11225 >> 0x2c)
  t246 = (v11236 ^ v11203)
  t247 = (v11245 >> 0x10)
  t248 = zext<?>(v11256)
  t249 = (v11249 >> (zext<64>(extract<7:0>(v11229)) & 0x3f))
  t250 = (v11259 ^ v11221)
  t251 = (v11266 * v11210)
  t252 = (v11273 ^ v11141)
  t253 = (v11284 ^ v11277)
  t254 = (v11083 ^ v11141)
  t255 = (v11349 + v11331)
  t256 = (v11286 | v11238)
  t257 = concat(0x0, ((v11371 == 1) ? 0x1 : 0x0))
  t258 = (v10997 ^ v11375)
  t259 = (v11377 * v11375)
  t260 = (v11388 >> 0x2c)
  t261 = (v11399 >> 0x10)
  t262 = zext<?>(v11410)
  t263 = (v11403 >> (zext<64>(extract<7:0>(v11392)) & 0x3f))
  t264 = (v11413 ^ v11384)
  t265 = (v11435 * v11375)
  t266 = (v11442 ^ v11141)
  t267 = concat(0x0, ((v11461 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v11467)
  t269 = zext<?>(v11475)
  t270 = concat(extract<63:8>(v11476), (((v8177 == 1) ? 0x1 : 0x0) & ((v8061 == 1) ? 0x1 : 0x0)))
  t271 = concat(extract<63:8>(v11476), ((((v8177 == 1) ? 0x1 : 0x0) & ((v8061 == 1) ? 0x1 : 0x0)) & 0x1))
  t272 = zext<?>(v11493)
  t273 = zext<?>(v11498)
  t274 = (v11508 ^ v11506)
  t275 = (v11510 * v11506)
  t276 = concat(extract<63:8>(v11494), 0xca)
  t277 = (v11521 >> 0xa)
  t278 = concat(extract<63:8>(v11494), 0x32)
  t279 = (v11532 >> 0x32)
  t280 = zext<?>(v11543)
  t281 = (v11536 >> (zext<64>(extract<7:0>(v11525)) & 0x3f))
  t282 = (v11546 ^ v11517)
  t283 = (v11553 * v11506)
  t284 = (v11560 ^ v8051)
  t285 = (v11351 * v11468)
  t286 = (v11588 - v11584)
  t287 = (v11600 + v11584)
  t288 = (v11571 - v11604)
  t289 = (v11620 + v11612)
  t290 = concat(extract<63:8>(v11612), 0x3c)
  t291 = (v11622 * v11499)
  t292 = (v11656 + v11604)
  t293 = concat(extract<63:8>(v11612), 0x20)
  t294 = (v11752 - v11671)
  t295 = (v11710 - v11671)
  t296 = (v11766 - v11762)
  t297 = (v11784 ^ v11782)
  t298 = (v11786 * v11782)
  t299 = (v11797 >> 0x4)
  t300 = (v11808 >> 0x28)
  t301 = zext<?>(v11819)
  t302 = (v11812 >> (zext<64>(extract<7:0>(v11801)) & 0x3f))
  t303 = (v11829 + v11774)
  t304 = (v11822 ^ v11793)
  t305 = (v11839 * v11782)
  t306 = (v11846 ^ v8837)
  t307 = (v11863 + v11671)
  t308 = (v11850 - v11671)
  t309 = (v11873 - v11762)
  t310 = (v11908 - v11865)
  t311 = (v11941 + v11933)
  t312 = (v11865 + v9251)
  t313 = (v11967 + v11959)
  t314 = (v11499 | v11598)
  t315 = (v12065 | v12069)
  t316 = (v12050 * v12114)
  t317 = (v12223 - v9344)
  t318 = concat(extract<63:8>(v12138), 0x0)
  t319 = (v12358 * v12343)
  t320 = (v12377 - v12360)
  t321 = (v12397 * v12341)
  t322 = (v12403 - v12360)
  t323 = (v12360 + v12393)
  t324 = (v12411 - v12393)
  t325 = (v12343 - v12419)
  t326 = (v12540 * v12542)
  t327 = (v12550 & v12552)
  t328 = (v12561 * v12554)
  t329 = (v12591 * v12548)
  t330 = (v12567 - v12593)
  t331 = (v12575 - v12593)
  t332 = (v12583 - v12593)
  t333 = (v12593 + v12605)
  t334 = (v12611 - v12605)
  t335 = (v12619 - v12605)
  t336 = (v12548 - v12627)
  t337 = (v12799 * v12552)
  t338 = (v12815 * v12817)
  t339 = (v12807 - v12819)
  t340 = (v12805 - v12819)
  t341 = (v12957 * v12938)
  t342 = (v12975 * v12963)
  t343 = (v12965 - v12993)
  t344 = (v12963 - v12993)
  t345 = -(v13098)
  t346 = (v13112 - v13108)
  t347 = (v13098 + v13132)
  t348 = -(v13132)
  t349 = (v15218 * v15222)
  t350 = (v15210 - v15224)
  t351 = (v15236 + v15228)
  t352 = (v15220 - v15224)
  t353 = concat(extract<63:8>(v15664), 0x0)
  t354 = (v15794 * v15796)
  t355 = (v15222 * v15802)
  t356 = (v15810 - v15818)
  t357 = (v15802 - v15818)
  t358 = (v15913 * v15756)
  t359 = (v15925 * v15756)
  t360 = (v15931 * v15756)
  t361 = (v15973 * v12114)
  t362 = (v16216 & 0xffffffffffffff00)
  t363 = (v16225 | v16218)
  t364 = (v16234 * v16227)
  t365 = (v16240 * v16227)
  t366 = (v16242 + v16214)
  t367 = concat(extract<63:8>(v16227), 0x4e)
  t368 = concat(extract<63:8>(v16227), 0x4f)
  t369 = (v16279 + v16236)
  t370 = (v16316 - v15921)
  t371 = (v16326 + v16318)
  t372 = (v16338 + v16328)
  t373 = (v16328 + v16336)
  t374 = (v16348 - v16358)
  t375 = (v16362 * v16370)
  t376 = (v16318 - v16358)
  t377 = (v16376 - v16372)
  t378 = (v16392 + v16384)
  t379 = (v16414 + v16406)
  t380 = (v15921 + v16306)
  t381 = (v16424 + v16358)
  t382 = (v16432 + v16372)
  t383 = (v16456 + v16448)
  t384 = (v16308 - v16491)
  t385 = (v16501 + v16493)
  t386 = (v16525 + v15933)
  t387 = (v16547 * v16370)
  t388 = (v16583 - v16579)
  t389 = (v16569 + v16585)
  t390 = (v16615 + v16613)
  t391 = (v16579 + v16541)
  t392 = (v16633 + v16641)
  t393 = (v16491 + v16521)
  t394 = (v16678 - v16676)
  t395 = (v16688 + v16680)
  t396 = (v16690 * v16577)
  t397 = (v16676 + v16698)
  t398 = (v16710 - v16702)
  t399 = (v16491 + v16555)
  t400 = (v16722 + v16521)
  t401 = (v16730 + v16698)
  t402 = (v16746 + v16738)
  t403 = (v15933 - v16535)
  t404 = (v16829 + v16821)
  t405 = (v16831 * v16577)
  t406 = (v16821 - v16839)
  t407 = (v16851 + v16843)
  t408 = (v16843 - v16861)
  t409 = (v16873 + v16865)
  t410 = (v16895 + v16887)
  t411 = (v16917 + v16909)
  t412 = (v15927 + v16779)
  t413 = (v16931 + v16535)
  t414 = (v16939 + v16839)
  t415 = (v16947 + v16861)
  t416 = (v16987 + v16979)
  t417 = (v16989 + v11983)
  t418 = (v17365 * v17363)
  t419 = (v17371 >> 0x20)
  t420 = (v17380 >> 0x3c)
  t421 = (v17373 >> (zext<64>(extract<7:0>(v17382)) & 0x3f))
  t422 = (v17389 ^ v17367)
  t423 = (v17396 * v17363)
  t424 = (v17403 ^ v17361)
  t425 = (v17427 * v17418)
  t426 = (v17433 ^ v17429)
  t427 = (v17435 + v17545)
  t428 = (v17569 - 0x80)
  t429 = (v17747 - 0x80)
  t430 = (v17924 - 0x80)
  t431 = (v18101 - 0x80)
  t432 = (v18278 - 0x80)
  t433 = (v18455 - 0x80)
  t434 = (v18632 - 0x80)
  t435 = (v18809 - 0x80)
  t436 = (v18986 - 0x80)
  t437 = (v19163 - 0x80)
  t438 = (v19340 - 0x80)
  t439 = (v19517 - 0x80)
  t440 = (v19694 - 0x80)
  t441 = (v19871 - 0x80)
  t442 = (v20048 - 0x80)
  t443 = (v20225 - 0x80)
  t444 = (v20402 - 0x80)
  t445 = (v20579 - 0x80)
  t446 = (v20756 - 0x80)
  t447 = (v20933 - 0x80)
  t448 = (v21110 - 0x80)
  t449 = (v21287 - 0x80)
  t450 = (v21464 - 0x80)
  t451 = (v21641 - 0x80)
  t452 = (v21818 - 0x80)
  t453 = (v21995 - 0x80)
  t454 = (v22172 - 0x80)
  t455 = (v22349 - 0x80)
  t456 = (v22526 - 0x80)
  t457 = (v22703 - 0x80)
  t458 = (v22880 - 0x80)
  t459 = (v23057 - 0x80)
  t460 = (v23234 - 0x80)
  t461 = (v23411 - 0x80)
  t462 = (v23588 - 0x80)
  t463 = (v23765 - 0x80)
  t464 = (v23942 - 0x80)
  t465 = (v24119 - 0x80)
  t466 = (v24296 - 0x80)
  t467 = (v24473 - 0x80)
  t468 = (v24650 - 0x80)
  t469 = (v24827 - 0x80)
  t470 = (v25004 - 0x80)
  t471 = (v25181 - 0x80)
  t472 = (v25358 - 0x80)
  t473 = (v25535 - 0x80)
  t474 = (v25712 - 0x80)
  t475 = (v25889 - 0x80)
  t476 = (v26066 - 0x80)
  t477 = (v26243 - 0x80)
  t478 = (v26420 - 0x80)
  t479 = (v26597 - 0x80)
  t480 = (v26774 - 0x80)
  t481 = (v26951 - 0x80)
  t482 = (v27128 - 0x80)
  t483 = (v27305 - 0x80)
  t484 = (v27482 - 0x80)
  t485 = (v27659 - 0x80)
  t486 = (v27836 - 0x80)
  t487 = (v28013 - 0x80)
  t488 = (v28190 - 0x80)
  t489 = (v28367 - 0x80)
  t490 = (v28544 - 0x80)
  t491 = (v28721 - 0x80)
  t492 = (v28898 - 0x80)
  t493 = (v29075 - 0x80)
  t494 = (v29252 - 0x80)
  t495 = (v29429 - 0x80)
  t496 = (v29606 - 0x80)
  t497 = (v29783 - 0x80)
  t498 = (v29960 - 0x80)
  t499 = (v30137 - 0x80)
  t500 = (v30314 - 0x80)
  t501 = (v30491 - 0x80)
  t502 = (v30668 - 0x80)
  t503 = (v30845 - 0x80)
  t504 = (v31022 - 0x80)
  t505 = (v31199 - 0x80)
  t506 = (v31376 - 0x80)
  t507 = (v31553 - 0x80)
  t508 = (v31730 - 0x80)
  t509 = (v31907 - 0x80)
  t510 = (v32084 - 0x80)
  t511 = (v32261 - 0x80)
  t512 = (v32438 - 0x80)
  t513 = (v32615 - 0x80)
  t514 = (v32792 - 0x80)
  t515 = (v32969 - 0x80)
  t516 = (v33146 - 0x80)
  t517 = extract<63:56>(v2059)
  t518 = extract<55:48>(v2059)
  t519 = extract<47:40>(v2059)
  t520 = extract<39:32>(v2059)
  t521 = extract<31:24>(v2059)
  t522 = extract<23:16>(v2059)
  t523 = extract<15:8>(v2059)
  t524 = extract<63:56>(v2050)
  t525 = extract<55:48>(v2050)
  t526 = extract<47:40>(v2050)
  t527 = extract<39:32>(v2050)
  t528 = extract<31:24>(v2050)
  t529 = extract<23:16>(v2050)
  t530 = extract<15:8>(v2050)
  t531 = extract<63:56>(v2056)
  t532 = extract<55:48>(v2056)
  t533 = extract<47:40>(v2056)
  t534 = extract<39:32>(v2056)
  t535 = extract<31:24>(v2056)
  t536 = extract<23:16>(v2056)
  t537 = extract<15:8>(v2056)
  t538 = extract<63:56>(v2048)
  t539 = extract<55:48>(v2048)
  t540 = extract<47:40>(v2048)
  t541 = extract<39:32>(v2048)
  t542 = extract<31:24>(v2048)
  t543 = extract<23:16>(v2048)
  t544 = extract<15:8>(v2048)
  t545 = extract<63:56>(v2049)
  t546 = extract<55:48>(v2049)
  t547 = extract<47:40>(v2049)
  t548 = extract<39:32>(v2049)
  t549 = extract<31:24>(v2049)
  t550 = extract<23:16>(v2049)
  t551 = extract<15:8>(v2049)
  t552 = extract<63:56>(v2055)
  t553 = extract<55:48>(v2055)
  t554 = extract<47:40>(v2055)
  t555 = extract<39:32>(v2055)
  t556 = extract<31:24>(v2055)
  t557 = extract<23:16>(v2055)
  t558 = extract<15:8>(v2055)
  t559 = extract<63:56>(v2054)
  t560 = extract<55:48>(v2054)
  t561 = extract<47:40>(v2054)
  t562 = extract<39:32>(v2054)
  t563 = extract<31:24>(v2054)
  t564 = extract<23:16>(v2054)
  t565 = extract<15:8>(v2054)
  t566 = extract<63:56>(v2051)
  t567 = extract<55:48>(v2051)
  t568 = extract<47:40>(v2051)
  t569 = extract<39:32>(v2051)
  t570 = extract<31:24>(v2051)
  t571 = extract<23:16>(v2051)
  t572 = extract<15:8>(v2051)
  t573 = extract<63:56>(v2247)
  t574 = extract<55:48>(v2247)
  t575 = extract<47:40>(v2247)
  t576 = extract<39:32>(v2247)
  t577 = extract<31:24>(v2247)
  t578 = extract<23:16>(v2247)
  t579 = extract<15:8>(v2247)
  t580 = extract<63:56>(v2058)
  t581 = extract<55:48>(v2058)
  t582 = extract<47:40>(v2058)
  t583 = extract<39:32>(v2058)
  t584 = extract<31:24>(v2058)
  t585 = extract<23:16>(v2058)
  t586 = extract<15:8>(v2058)
  t587 = extract<63:56>(v2053)
  t588 = extract<55:48>(v2053)
  t589 = extract<47:40>(v2053)
  t590 = extract<39:32>(v2053)
  t591 = extract<31:24>(v2053)
  t592 = extract<23:16>(v2053)
  t593 = extract<15:8>(v2053)
  t594 = extract<63:56>(v2057)
  t595 = extract<55:48>(v2057)
  t596 = extract<47:40>(v2057)
  t597 = extract<39:32>(v2057)
  t598 = extract<31:24>(v2057)
  t599 = extract<23:16>(v2057)
  t600 = extract<15:8>(v2057)
  t601 = extract<63:56>(v2815)
  t602 = extract<55:48>(v2815)
  t603 = extract<47:40>(v2815)
  t604 = extract<39:32>(v2815)
  t605 = extract<31:24>(v2815)
  t606 = extract<23:16>(v2815)
  t607 = extract<15:8>(v2815)
  t608 = extract<31:0>(v3414)
  t609 = extract<31:0>(v3496)
  t610 = (v3539 - v3546)
  t611 = ((v3554 == 1) ? 0x1 : 0x0)
  t612 = extract<63:56>(v3380)
  t613 = extract<55:48>(v3380)
  t614 = extract<47:40>(v3380)
  t615 = extract<39:32>(v3380)
  t616 = extract<31:24>(v3380)
  t617 = extract<23:16>(v3380)
  t618 = extract<15:8>(v3380)
  t619 = extract<31:0>(v3596)
  t620 = extract<63:56>(v3535)
  t621 = extract<55:48>(v3535)
  t622 = extract<47:40>(v3535)
  t623 = extract<39:32>(v3535)
  t624 = extract<31:24>(v3535)
  t625 = extract<23:16>(v3535)
  t626 = extract<15:8>(v3535)
  t627 = (v3639 - v3657)
  t628 = ((v3672 == 1) ? 0x1 : 0x0)
  t629 = extract<31:0>(v3674)
  t630 = extract<31:0>(v3702)
  t631 = (v3741 - v3748)
  t632 = extract<63:56>(v3979)
  t633 = extract<55:48>(v3979)
  t634 = extract<47:40>(v3979)
  t635 = extract<39:32>(v3979)
  t636 = extract<31:24>(v3979)
  t637 = extract<23:16>(v3979)
  t638 = extract<15:8>(v3979)
  t639 = extract<63:56>(v4005)
  t640 = extract<55:48>(v4005)
  t641 = extract<47:40>(v4005)
  t642 = extract<39:32>(v4005)
  t643 = extract<31:24>(v4005)
  t644 = extract<23:16>(v4005)
  t645 = extract<15:8>(v4005)
  t646 = extract<63:56>(v4018)
  t647 = extract<55:48>(v4018)
  t648 = extract<47:40>(v4018)
  t649 = extract<39:32>(v4018)
  t650 = extract<31:24>(v4018)
  t651 = extract<23:16>(v4018)
  t652 = extract<15:8>(v4018)
  t653 = extract<63:56>(v4044)
  t654 = extract<55:48>(v4044)
  t655 = extract<47:40>(v4044)
  t656 = extract<39:32>(v4044)
  t657 = extract<31:24>(v4044)
  t658 = extract<23:16>(v4044)
  t659 = extract<15:8>(v4044)
  t660 = extract<63:56>(v4057)
  t661 = extract<55:48>(v4057)
  t662 = extract<47:40>(v4057)
  t663 = extract<39:32>(v4057)
  t664 = extract<31:24>(v4057)
  t665 = extract<23:16>(v4057)
  t666 = extract<15:8>(v4057)
  t667 = (v4217 - 0x34)
  t668 = extract<31:0>(v4208)
  t669 = (v4232 + zext<?>(v4226))
  t670 = (v4286 - v4199)
  t671 = (extract<31:0>(v4208) + zext<?>(v4295))
  t672 = extract<63:56>(v4946)
  t673 = extract<55:48>(v4946)
  t674 = extract<47:40>(v4946)
  t675 = extract<39:32>(v4946)
  t676 = extract<31:24>(v4946)
  t677 = extract<23:16>(v4946)
  t678 = extract<15:8>(v4946)
  t679 = extract<31:0>(v5089)
  t680 = extract<31:0>(v5164)
  t681 = extract<31:0>(v5229)
  t682 = extract<31:0>(v5403)
  t683 = (v5451 - v5458)
  t684 = extract<31:0>(v5494)
  t685 = extract<63:56>(v5558)
  t686 = extract<55:48>(v5558)
  t687 = extract<47:40>(v5558)
  t688 = extract<39:32>(v5558)
  t689 = extract<31:24>(v5558)
  t690 = extract<23:16>(v5558)
  t691 = extract<15:8>(v5558)
  t692 = extract<31:0>(v5886)
  t693 = extract<63:56>(v5934)
  t694 = extract<55:48>(v5934)
  t695 = extract<47:40>(v5934)
  t696 = extract<39:32>(v5934)
  t697 = extract<31:24>(v5934)
  t698 = extract<23:16>(v5934)
  t699 = extract<15:8>(v5934)
  t700 = extract<63:56>(v6363)
  t701 = extract<55:48>(v6363)
  t702 = extract<47:40>(v6363)
  t703 = extract<39:32>(v6363)
  t704 = extract<31:24>(v6363)
  t705 = extract<23:16>(v6363)
  t706 = extract<15:8>(v6363)
  t707 = extract<63:56>(v6398)
  t708 = extract<55:48>(v6398)
  t709 = extract<47:40>(v6398)
  t710 = extract<39:32>(v6398)
  t711 = extract<31:24>(v6398)
  t712 = extract<23:16>(v6398)
  t713 = extract<15:8>(v6398)
  t714 = extract<63:56>(v6443)
  t715 = extract<55:48>(v6443)
  t716 = extract<47:40>(v6443)
  t717 = extract<39:32>(v6443)
  t718 = extract<31:24>(v6443)
  t719 = extract<23:16>(v6443)
  t720 = extract<15:8>(v6443)
  t721 = extract<63:56>(v7651)
  t722 = extract<55:48>(v7651)
  t723 = extract<47:40>(v7651)
  t724 = extract<39:32>(v7651)
  t725 = extract<31:24>(v7651)
  t726 = extract<23:16>(v7651)
  t727 = extract<15:8>(v7651)
  t728 = extract<31:0>(v7889)
  t729 = extract<31:0>(v7964)
  t730 = (v8044 - v8053)
  t731 = extract<63:56>(v7863)
  t732 = extract<55:48>(v7863)
  t733 = extract<47:40>(v7863)
  t734 = extract<39:32>(v7863)
  t735 = extract<31:24>(v7863)
  t736 = extract<23:16>(v7863)
  t737 = extract<15:8>(v7863)
  t738 = extract<31:0>(v8101)
  t739 = extract<63:56>(v8051)
  t740 = extract<55:48>(v8051)
  t741 = extract<47:40>(v8051)
  t742 = extract<39:32>(v8051)
  t743 = extract<31:24>(v8051)
  t744 = extract<23:16>(v8051)
  t745 = extract<15:8>(v8051)
  t746 = (v8155 - v8162)
  t747 = extract<31:0>(v8179)
  t748 = extract<31:0>(v8207)
  t749 = (v8246 - v8253)
  t750 = extract<31:0>(v8727)
  t751 = extract<31:0>(v8798)
  t752 = extract<63:56>(v8689)
  t753 = extract<55:48>(v8689)
  t754 = extract<47:40>(v8689)
  t755 = extract<39:32>(v8689)
  t756 = extract<31:24>(v8689)
  t757 = extract<23:16>(v8689)
  t758 = extract<15:8>(v8689)
  t759 = extract<31:0>(v8891)
  t760 = extract<63:56>(v8837)
  t761 = extract<55:48>(v8837)
  t762 = extract<47:40>(v8837)
  t763 = extract<39:32>(v8837)
  t764 = extract<31:24>(v8837)
  t765 = extract<23:16>(v8837)
  t766 = extract<15:8>(v8837)
  t767 = extract<31:0>(v8987)
  t768 = (v9035 - v9042)
  t769 = ((((v8268 == 1) ? 0x1 : 0x0) & 0x1) & ((v8061 == 1) ? 0x1 : 0x0))
  t770 = zext<?>(v9108)
  t771 = (v9109 & extract<31:0>(v8179))
  t772 = (v9112 | 0x1)
  t773 = extract<63:56>(v9209)
  t774 = extract<55:48>(v9209)
  t775 = extract<47:40>(v9209)
  t776 = extract<39:32>(v9209)
  t777 = extract<31:24>(v9209)
  t778 = extract<23:16>(v9209)
  t779 = extract<15:8>(v9209)
  t780 = extract<63:56>(v9230)
  t781 = extract<55:48>(v9230)
  t782 = extract<47:40>(v9230)
  t783 = extract<39:32>(v9230)
  t784 = extract<31:24>(v9230)
  t785 = extract<23:16>(v9230)
  t786 = extract<15:8>(v9230)
  t787 = extract<63:56>(v9264)
  t788 = extract<55:48>(v9264)
  t789 = extract<47:40>(v9264)
  t790 = extract<39:32>(v9264)
  t791 = extract<31:24>(v9264)
  t792 = extract<23:16>(v9264)
  t793 = extract<15:8>(v9264)
  t794 = extract<63:56>(v9290)
  t795 = extract<55:48>(v9290)
  t796 = extract<47:40>(v9290)
  t797 = extract<39:32>(v9290)
  t798 = extract<31:24>(v9290)
  t799 = extract<23:16>(v9290)
  t800 = extract<15:8>(v9290)
  t801 = extract<63:56>(v9305)
  t802 = extract<55:48>(v9305)
  t803 = extract<47:40>(v9305)
  t804 = extract<39:32>(v9305)
  t805 = extract<31:24>(v9305)
  t806 = extract<23:16>(v9305)
  t807 = extract<15:8>(v9305)
  t808 = extract<63:56>(v9318)
  t809 = extract<55:48>(v9318)
  t810 = extract<47:40>(v9318)
  t811 = extract<39:32>(v9318)
  t812 = extract<31:24>(v9318)
  t813 = extract<23:16>(v9318)
  t814 = extract<15:8>(v9318)
  t815 = extract<63:56>(v9331)
  t816 = extract<55:48>(v9331)
  t817 = extract<47:40>(v9331)
  t818 = extract<39:32>(v9331)
  t819 = extract<31:24>(v9331)
  t820 = extract<23:16>(v9331)
  t821 = extract<15:8>(v9331)
  t822 = extract<63:56>(v9344)
  t823 = extract<55:48>(v9344)
  t824 = extract<47:40>(v9344)
  t825 = extract<39:32>(v9344)
  t826 = extract<31:24>(v9344)
  t827 = extract<23:16>(v9344)
  t828 = extract<15:8>(v9344)
  t829 = extract<63:56>(v9357)
  t830 = extract<55:48>(v9357)
  t831 = extract<47:40>(v9357)
  t832 = extract<39:32>(v9357)
  t833 = extract<31:24>(v9357)
  t834 = extract<23:16>(v9357)
  t835 = extract<15:8>(v9357)
  t836 = extract<63:56>(v9383)
  t837 = extract<55:48>(v9383)
  t838 = extract<47:40>(v9383)
  t839 = extract<39:32>(v9383)
  t840 = extract<31:24>(v9383)
  t841 = extract<23:16>(v9383)
  t842 = extract<15:8>(v9383)
  t843 = extract<63:56>(v9396)
  t844 = extract<55:48>(v9396)
  t845 = extract<47:40>(v9396)
  t846 = extract<39:32>(v9396)
  t847 = extract<31:24>(v9396)
  t848 = extract<23:16>(v9396)
  t849 = extract<15:8>(v9396)
  t850 = extract<63:56>(v10635)
  t851 = extract<55:48>(v10635)
  t852 = extract<47:40>(v10635)
  t853 = extract<39:32>(v10635)
  t854 = extract<31:24>(v10635)
  t855 = extract<23:16>(v10635)
  t856 = extract<15:8>(v10635)
  t857 = extract<31:0>(v11033)
  t858 = extract<31:0>(v11106)
  t859 = extract<31:0>(v11164)
  t860 = extract<31:0>(v11229)
  t861 = extract<63:56>(v11331)
  t862 = extract<55:48>(v11331)
  t863 = extract<47:40>(v11331)
  t864 = extract<39:32>(v11331)
  t865 = extract<31:24>(v11331)
  t866 = extract<23:16>(v11331)
  t867 = extract<15:8>(v11331)
  t868 = extract<31:0>(v11392)
  t869 = extract<63:56>(v11422)
  t870 = extract<55:48>(v11422)
  t871 = extract<47:40>(v11422)
  t872 = extract<39:32>(v11422)
  t873 = extract<31:24>(v11422)
  t874 = extract<23:16>(v11422)
  t875 = extract<15:8>(v11422)
  t876 = (v11446 - v11453)
  t877 = (extract<31:0>(v11465) & extract<31:0>(v11373))
  t878 = ((((v8177 == 1) ? 0x1 : 0x0) & ((v8061 == 1) ? 0x1 : 0x0)) & 0x1)
  t879 = zext<?>(v11492)
  t880 = (extract<31:0>(v11496) & v11493)
  t881 = extract<31:0>(v11525)
  t882 = extract<63:56>(v11564)
  t883 = extract<55:48>(v11564)
  t884 = extract<47:40>(v11564)
  t885 = extract<39:32>(v11564)
  t886 = extract<31:24>(v11564)
  t887 = extract<23:16>(v11564)
  t888 = extract<15:8>(v11564)
  t889 = extract<63:56>(v11499)
  t890 = extract<55:48>(v11499)
  t891 = extract<47:40>(v11499)
  t892 = extract<39:32>(v11499)
  t893 = extract<31:24>(v11498)
  t894 = extract<23:16>(v11498)
  t895 = extract<15:8>(v11498)
  t896 = extract<31:0>(v11801)
  t897 = extract<63:56>(v11983)
  t898 = extract<55:48>(v11983)
  t899 = extract<47:40>(v11983)
  t900 = extract<39:32>(v11983)
  t901 = extract<31:24>(v11983)
  t902 = extract<23:16>(v11983)
  t903 = extract<15:8>(v11983)
  t904 = extract<63:56>(v12071)
  t905 = extract<55:48>(v12071)
  t906 = extract<47:40>(v12071)
  t907 = extract<39:32>(v12071)
  t908 = extract<31:24>(v12071)
  t909 = extract<23:16>(v12071)
  t910 = extract<15:8>(v12071)
  t911 = extract<63:56>(v12114)
  t912 = extract<55:48>(v12114)
  t913 = extract<47:40>(v12114)
  t914 = extract<39:32>(v12114)
  t915 = extract<31:24>(v12114)
  t916 = extract<23:16>(v12114)
  t917 = extract<15:8>(v12114)
  t918 = extract<63:56>(v12138)
  t919 = extract<55:48>(v12138)
  t920 = extract<47:40>(v12138)
  t921 = extract<39:32>(v12138)
  t922 = extract<31:24>(v12138)
  t923 = extract<23:16>(v12138)
  t924 = extract<15:8>(v12138)
  t925 = extract<63:56>(v12067)
  t926 = extract<55:48>(v12067)
  t927 = extract<47:40>(v12067)
  t928 = extract<39:32>(v12067)
  t929 = extract<31:24>(v12067)
  t930 = extract<23:16>(v12067)
  t931 = extract<15:8>(v12067)
  t932 = extract<63:56>(v12473)
  t933 = extract<55:48>(v12473)
  t934 = extract<47:40>(v12473)
  t935 = extract<39:32>(v12473)
  t936 = extract<31:24>(v12473)
  t937 = extract<23:16>(v12473)
  t938 = extract<15:8>(v12473)
  t939 = extract<63:56>(v12721)
  t940 = extract<55:48>(v12721)
  t941 = extract<47:40>(v12721)
  t942 = extract<39:32>(v12721)
  t943 = extract<31:24>(v12721)
  t944 = extract<23:16>(v12721)
  t945 = extract<15:8>(v12721)
  t946 = extract<63:56>(v12301)
  t947 = extract<55:48>(v12301)
  t948 = extract<47:40>(v12301)
  t949 = extract<39:32>(v12301)
  t950 = extract<31:24>(v11467)
  t951 = extract<23:16>(v11467)
  t952 = extract<15:8>(v11467)
  t953 = extract<63:56>(v12873)
  t954 = extract<55:48>(v12873)
  t955 = extract<47:40>(v12873)
  t956 = extract<39:32>(v12873)
  t957 = extract<31:24>(v12873)
  t958 = extract<23:16>(v12873)
  t959 = extract<15:8>(v12873)
  t960 = extract<63:56>(v12938)
  t961 = extract<55:48>(v12938)
  t962 = extract<47:40>(v12938)
  t963 = extract<39:32>(v12938)
  t964 = extract<31:24>(v12938)
  t965 = extract<23:16>(v12938)
  t966 = extract<15:8>(v12938)
  t967 = extract<63:56>(v12975)
  t968 = extract<55:48>(v12975)
  t969 = extract<47:40>(v12975)
  t970 = extract<39:32>(v12975)
  t971 = extract<31:24>(v12975)
  t972 = extract<23:16>(v12975)
  t973 = extract<15:8>(v12975)
  t974 = extract<63:56>(v13045)
  t975 = extract<55:48>(v13045)
  t976 = extract<47:40>(v13045)
  t977 = extract<39:32>(v13045)
  t978 = extract<31:24>(v13045)
  t979 = extract<23:16>(v13045)
  t980 = extract<15:8>(v13045)
  t981 = extract<63:56>(v13160)
  t982 = extract<55:48>(v13160)
  t983 = extract<47:40>(v13160)
  t984 = extract<39:32>(v13160)
  t985 = extract<31:24>(v13160)
  t986 = extract<23:16>(v13160)
  t987 = extract<15:8>(v13160)
  t988 = extract<63:56>(v15547)
  t989 = extract<55:48>(v15547)
  t990 = extract<47:40>(v15547)
  t991 = extract<39:32>(v15547)
  t992 = extract<31:24>(v15547)
  t993 = extract<23:16>(v15547)
  t994 = extract<15:8>(v15547)
  t995 = extract<63:56>(v15560)
  t996 = extract<55:48>(v15560)
  t997 = extract<47:40>(v15560)
  t998 = extract<39:32>(v15560)
  t999 = extract<31:24>(v15560)
  t1000 = extract<23:16>(v15560)
  t1001 = extract<15:8>(v15560)
  t1002 = extract<63:56>(v15599)
  t1003 = extract<55:48>(v15599)
  t1004 = extract<47:40>(v15599)
  t1005 = extract<39:32>(v15599)
  t1006 = extract<31:24>(v15599)
  t1007 = extract<23:16>(v15599)
  t1008 = extract<15:8>(v15599)
  t1009 = extract<63:56>(v15612)
  t1010 = extract<55:48>(v15612)
  t1011 = extract<47:40>(v15612)
  t1012 = extract<39:32>(v15612)
  t1013 = extract<31:24>(v15612)
  t1014 = extract<23:16>(v15612)
  t1015 = extract<15:8>(v15612)
  t1016 = extract<63:56>(v15625)
  t1017 = extract<55:48>(v15625)
  t1018 = extract<47:40>(v15625)
  t1019 = extract<39:32>(v15625)
  t1020 = extract<31:24>(v15625)
  t1021 = extract<23:16>(v15625)
  t1022 = extract<15:8>(v15625)
  t1023 = extract<63:56>(v15638)
  t1024 = extract<55:48>(v15638)
  t1025 = extract<47:40>(v15638)
  t1026 = extract<39:32>(v15638)
  t1027 = extract<31:24>(v15638)
  t1028 = extract<23:16>(v15638)
  t1029 = extract<15:8>(v15638)
  t1030 = extract<63:56>(v15651)
  t1031 = extract<55:48>(v15651)
  t1032 = extract<47:40>(v15651)
  t1033 = extract<39:32>(v15651)
  t1034 = extract<31:24>(v15651)
  t1035 = extract<23:16>(v15651)
  t1036 = extract<15:8>(v15651)
  t1037 = extract<63:56>(v15664)
  t1038 = extract<55:48>(v15664)
  t1039 = extract<47:40>(v15664)
  t1040 = extract<39:32>(v15664)
  t1041 = extract<31:24>(v15664)
  t1042 = extract<23:16>(v15664)
  t1043 = extract<15:8>(v15664)
  t1044 = extract<63:56>(v15290)
  t1045 = extract<55:48>(v15290)
  t1046 = extract<47:40>(v15290)
  t1047 = extract<39:32>(v15290)
  t1048 = extract<31:24>(v15290)
  t1049 = extract<23:16>(v15290)
  t1050 = extract<15:8>(v15290)
  t1051 = extract<63:56>(v15872)
  t1052 = extract<55:48>(v15872)
  t1053 = extract<47:40>(v15872)
  t1054 = extract<39:32>(v15872)
  t1055 = extract<31:24>(v15872)
  t1056 = extract<23:16>(v15872)
  t1057 = extract<15:8>(v15872)
  t1058 = extract<63:56>(v15985)
  t1059 = extract<55:48>(v15985)
  t1060 = extract<47:40>(v15985)
  t1061 = extract<39:32>(v15985)
  t1062 = extract<31:24>(v15985)
  t1063 = extract<23:16>(v15985)
  t1064 = extract<15:8>(v15985)
  t1065 = extract<63:56>(v16283)
  t1066 = extract<55:48>(v16283)
  t1067 = extract<47:40>(v16283)
  t1068 = extract<39:32>(v16283)
  t1069 = extract<31:24>(v16283)
  t1070 = extract<23:16>(v16283)
  t1071 = extract<15:8>(v16283)
  t1072 = extract<63:56>(v16472)
  t1073 = extract<55:48>(v16472)
  t1074 = extract<47:40>(v16472)
  t1075 = extract<39:32>(v16472)
  t1076 = extract<31:24>(v16472)
  t1077 = extract<23:16>(v16472)
  t1078 = extract<15:8>(v16472)
  t1079 = extract<63:56>(v16655)
  t1080 = extract<55:48>(v16655)
  t1081 = extract<47:40>(v16655)
  t1082 = extract<39:32>(v16655)
  t1083 = extract<31:24>(v16655)
  t1084 = extract<23:16>(v16655)
  t1085 = extract<15:8>(v16655)
  t1086 = extract<63:56>(v16760)
  t1087 = extract<55:48>(v16760)
  t1088 = extract<47:40>(v16760)
  t1089 = extract<39:32>(v16760)
  t1090 = extract<31:24>(v16760)
  t1091 = extract<23:16>(v16760)
  t1092 = extract<15:8>(v16760)
  t1093 = extract<63:56>(v17053)
  t1094 = extract<55:48>(v17053)
  t1095 = extract<47:40>(v17053)
  t1096 = extract<39:32>(v17053)
  t1097 = extract<31:24>(v17053)
  t1098 = extract<23:16>(v17053)
  t1099 = extract<15:8>(v17053)
  t1100 = extract<63:56>(v17057)
  t1101 = extract<55:48>(v17057)
  t1102 = extract<47:40>(v17057)
  t1103 = extract<39:32>(v17057)
  t1104 = extract<31:24>(v17057)
  t1105 = extract<23:16>(v17057)
  t1106 = extract<15:8>(v17057)
  t1107 = extract<63:56>(v17077)
  t1108 = extract<55:48>(v17077)
  t1109 = extract<47:40>(v17077)
  t1110 = extract<39:32>(v17077)
  t1111 = extract<31:24>(v17077)
  t1112 = extract<23:16>(v17077)
  t1113 = extract<15:8>(v17077)
  t1114 = extract<63:56>(v17073)
  t1115 = extract<55:48>(v17073)
  t1116 = extract<47:40>(v17073)
  t1117 = extract<39:32>(v17073)
  t1118 = extract<31:24>(v17073)
  t1119 = extract<23:16>(v17073)
  t1120 = extract<15:8>(v17073)
  t1121 = extract<63:56>(v17031)
  t1122 = extract<55:48>(v17031)
  t1123 = extract<47:40>(v17031)
  t1124 = extract<39:32>(v17031)
  t1125 = extract<31:24>(v17031)
  t1126 = extract<23:16>(v17031)
  t1127 = extract<15:8>(v17031)
  t1128 = extract<63:56>(v17087)
  t1129 = extract<55:48>(v17087)
  t1130 = extract<47:40>(v17087)
  t1131 = extract<39:32>(v17087)
  t1132 = extract<31:24>(v17087)
  t1133 = extract<23:16>(v17087)
  t1134 = extract<15:8>(v17087)
  t1135 = extract<63:56>(v17065)
  t1136 = extract<55:48>(v17065)
  t1137 = extract<47:40>(v17065)
  t1138 = extract<39:32>(v17065)
  t1139 = extract<31:24>(v17065)
  t1140 = extract<23:16>(v17065)
  t1141 = extract<15:8>(v17065)
  t1142 = extract<63:56>(v17047)
  t1143 = extract<55:48>(v17047)
  t1144 = extract<47:40>(v17047)
  t1145 = extract<39:32>(v17047)
  t1146 = extract<31:24>(v17047)
  t1147 = extract<23:16>(v17047)
  t1148 = extract<15:8>(v17047)
  t1149 = extract<63:56>(v17361)
  t1150 = extract<55:48>(v17361)
  t1151 = extract<47:40>(v17361)
  t1152 = extract<39:32>(v17361)
  t1153 = extract<31:24>(v17361)
  t1154 = extract<23:16>(v17361)
  t1155 = extract<15:8>(v17361)
  t1156 = extract<63:56>(v17435)
  t1157 = extract<55:48>(v17435)
  t1158 = extract<47:40>(v17435)
  t1159 = extract<39:32>(v17435)
  t1160 = extract<31:24>(v17435)
  t1161 = extract<23:16>(v17435)
  t1162 = extract<15:8>(v17435)
  t1163 = (v17435 - 0xf)
  t1164 = (v17435 - 0x20)
  t1165 = (v17435 - 0x80000)
  t1166 = (v33323 - 0x80)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18161cdb8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805ad792: mov rbp, rsp
    rbp = v2791;

    // 0x1805ad79c: mov r11, qword ptr [r12 + 0x10]
    r11 = v2109;

    // 0x1805ad7a1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1805ad7b4: sub rax, rcx
    rax = t1;

    // 0x1805ad7b7: mov rsi, rax
    rsi = v2830;

    // 0x1805ad7ba: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x1805ad816: mov r8, r11
    r8 = v2813;

    // 0x1805ad819: mov rsi, r11
    rsi = v2813;

    // 0x1805ad82e: mov rax, r8
    rax = v2960;

    // 0x1805ad83f: mov rdx, r8
    rdx = v2960;

    // 0x1805ad85a: mov r8, rsi
    r8 = v2951;

    // 0x1805ad864: mov rax, r8
    rax = v3047;

    // 0x1805ad86c: mov r14, r8
    r14 = v3047;

    // 0x1805ad87e: xor r14, r8
    r14 = v3047;

    // 0x1805ad88b: mov rbx, rsi
    rbx = v2951;

    // 0x1805ad88e: mov r9, rsi
    r9 = v2951;

    // 0x1805ad89c: mov rax, rbx
    rax = v3117;

    // 0x1805ad8aa: mov r8, rbx
    r8 = v3117;

    // 0x1805ad8c3: xor r8, rbx
    r8 = v3117;

    // 0x1805ad8d7: mov rax, r9
    rax = v3184;

    // 0x1805ad8df: mov r15, r9
    r15 = v3184;

    // 0x1805ad8f0: xor r15, r9
    r15 = v3184;

    // 0x1805ad95c: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1805ad96e: mov r15, rcx
    r15 = v3374;

    // 0x1805ad971: mov rdi, rcx
    rdi = v3374;

    // 0x1805ad974: xor r15, r11
    r15 = t2;

    // 0x1805ad977: imul r15, r11
    r15 = t3;

    // 0x1805ad986: mov rdx, r15
    rdx = v3389;

    // 0x1805ad98c: shr rdx, cl
    rdx = v3410;

    // 0x1805ad998: mov rbx, r15
    rbx = v3389;

    // 0x1805ad99e: shr rbx, cl
    rbx = t4;

    // 0x1805ad9a1: mov ecx, edx
    rcx = t5;

    // 0x1805ad9a3: shr rbx, cl
    rbx = t6;

    // 0x1805ad9a6: xor rbx, r15
    rbx = t7;

    // 0x1805ad9ba: mov rdx, rdi
    rdx = v3380;

    // 0x1805ad9bd: xor rdx, rsi
    rdx = t8;

    // 0x1805ad9c0: imul rdx, rsi
    rdx = t9;

    // 0x1805ad9c4: mov r15, rdx
    r15 = v3488;

    // 0x1805ad9ca: shr r15, cl
    r15 = v3492;

    // 0x1805ad9cd: mov r12, rdx
    r12 = v3488;

    // 0x1805ad9d3: shr r12, cl
    r12 = t10;

    // 0x1805ad9d6: mov ecx, r15d
    rcx = t11;

    // 0x1805ad9d9: shr r12, cl
    r12 = t12;

    // 0x1805ad9dc: imul rbx, r11
    rbx = t13;

    // 0x1805ad9e0: xor r12, rdx
    r12 = t14;

    // 0x1805ad9e3: imul r12, rsi
    r12 = t15;

    // 0x1805ad9e7: xor rbx, r12
    rbx = t16;

    // 0x1805ad9f7: sete r8b
    r8 = t17;

    // 0x1805ada10: mov rbx, rdi
    rbx = v3380;

    // 0x1805ada13: xor rbx, r11
    rbx = t18;

    // 0x1805ada16: imul rbx, r11
    rbx = t19;

    // 0x1805ada1a: mov rdx, rbx
    rdx = v3584;

    // 0x1805ada24: shr rdx, cl
    rdx = v3588;

    // 0x1805ada27: mov r15, rbx
    r15 = v3584;

    // 0x1805ada31: shr r15, cl
    r15 = t20;

    // 0x1805ada34: mov ecx, edx
    rcx = t21;

    // 0x1805ada36: shr r15, cl
    r15 = t22;

    // 0x1805ada39: xor r15, rbx
    r15 = t23;

    // 0x1805ada3c: imul r15, r11
    r15 = t24;

    // 0x1805ada40: xor r15, r12
    r15 = t25;

    // 0x1805ada59: sete sil
    rsi = t26;

    // 0x1805ada6d: mov rbx, rdi
    rbx = v3380;

    // 0x1805ada70: xor rbx, r11
    rbx = t27;

    // 0x1805ada73: imul rbx, r11
    rbx = t28;

    // 0x1805ada77: mov rdx, rbx
    rdx = v3694;

    // 0x1805ada7d: shr rdx, cl
    rdx = v3698;

    // 0x1805ada80: mov r15, rbx
    r15 = v3694;

    // 0x1805ada86: shr r15, cl
    r15 = t29;

    // 0x1805ada89: mov ecx, edx
    rcx = t30;

    // 0x1805ada8b: shr r15, cl
    r15 = t31;

    // 0x1805ada8e: xor r15, rbx
    r15 = t32;

    // 0x1805ada91: imul r15, r11
    r15 = t33;

    // 0x1805ada95: xor r15, r12
    r15 = t34;

    // 0x1805adaab: sete r9b
    r9 = t35;

    // 0x1805adab6: mov r12, r13
    r12 = v2840;

    // 0x1805adac5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2904;

    // 0x1805adacb: and r8b, r9b
    r8 = t36;

    // 0x1805adad1: mov r15, rdi
    r15 = v3791;

    // 0x1805adae3: or r14, qword ptr [rbp - 0x40]
    r14 = v3338;

    // 0x1805adaea: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2934;

    // 0x1805adaee: or rcx, rdx
    rcx = v3857;

    // 0x1805adb05: imul rcx, rax
    rcx = v3884;

    // 0x1805adb13: mul rdx
    rax = v3890;

    // 0x1805adb16: add rdx, rcx
    rdx = v3886;

    // 0x1805adb26: mov rsi, rax
    rsi = v3907;

    // 0x1805adb44: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x1805adb4b: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1805adb53: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x1805adb62: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x1805adb6d: mov r11, qword ptr [r13 + 0x50]
    r11 = v2234;

    // 0x1805adb78: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x1805adb83: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x1805adb9f: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x1805adbaa: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x1805adbc3: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2411;

    // 0x1805adc1b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2815;

    // 0x1805adc1f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2872;

    // 0x1805adc42: mov rsi, rax
    rsi = v3964;

    // 0x1805adc45: and rsi, rdx
    rsi = t37;

    // 0x1805adc48: mov rcx, rax
    rcx = v3964;

    // 0x1805adc4b: shr rcx, 0x27
    rcx = t38;

    // 0x1805adc4f: lea r8, [rax + 0x34]
    r8 = t39;

    // 0x1805adc53: and r8, rdx
    r8 = t40;

    // 0x1805adc5a: mov r9d, ecx
    r9 = t41;

    // 0x1805adc5d: adc r9d, 0
    r9 = t42;

    // 0x1805adc61: shl r9, 0x27
    r9 = t43;

    // 0x1805adc65: or r9, r8
    r9 = t44;

    // 0x1805adc6f: mov r8, rbx
    r8 = v4258;

    // 0x1805adc72: sub r8, r9
    r8 = t45;

    // 0x1805adc75: mov r10, qword ptr [rbp - 0x38]
    r10 = v2859;

    // 0x1805adc81: add rax, 0x30
    rax = t46;

    // 0x1805adc85: and rax, rdx
    rax = t47;

    // 0x1805adc8b: adc ecx, 0
    rcx = t48;

    // 0x1805adc8e: shl rcx, 0x27
    rcx = t49;

    // 0x1805adc92: or rcx, rax
    rcx = t50;

    // 0x1805adca2: mov rdx, r11
    rdx = v3992;

    // 0x1805adca5: sub rdx, rcx
    rdx = t51;

    // 0x1805adca8: add rdx, rax
    rdx = t52;

    // 0x1805adcab: mov rax, rbx
    rax = v4258;

    // 0x1805adcae: sub rax, rcx
    rax = t53;

    // 0x1805adcb5: add rcx, rax
    rcx = v4317;

    // 0x1805adcb8: sub rdx, rax
    rdx = v4343;

    // 0x1805adcc5: add rax, rdx
    rax = t54;

    // 0x1805adcdb: mov rsi, r8
    rsi = v4276;

    // 0x1805adcde: mov rcx, r8
    rcx = v4276;

    // 0x1805adcfb: add rsi, rcx
    rsi = v4441;

    // 0x1805add02: add rsi, rax
    rsi = v4428;

    // 0x1805add07: mov r15, rsi
    r15 = v4471;

    // 0x1805add14: mov r8, rcx
    r8 = v4479;

    // 0x1805add17: mov r14, rcx
    r14 = v4479;

    // 0x1805add1a: xor r8, rax
    r8 = v4483;

    // 0x1805add21: mov rsi, r12
    rsi = v3773;

    // 0x1805add33: mov r10, r8
    r10 = v4496;

    // 0x1805add46: mov rsi, r8
    rsi = v4496;

    // 0x1805add66: mov r11, r14
    r11 = v4487;

    // 0x1805add69: xor r11, r8
    r11 = v4589;

    // 0x1805add70: mov r10, r11
    r10 = v4600;

    // 0x1805add78: mov rax, r11
    rax = v4600;

    // 0x1805add9b: mov r11, r14
    r11 = v4487;

    // 0x1805add9e: mov r13, r14
    r13 = v4487;

    // 0x1805adda8: xor r11, r8
    r11 = v4653;

    // 0x1805addaf: mov r10, r11
    r10 = v4677;

    // 0x1805addc4: mov rsi, r11
    rsi = v4677;

    // 0x1805addf1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4044;

    // 0x1805addf5: sub rdi, rbx
    rdi = t55;

    // 0x1805addf8: mov r14, r15
    r14 = v4481;

    // 0x1805ade08: or rcx, r12
    rcx = v4694;

    // 0x1805ade19: mov r11, r13
    r11 = v4657;

    // 0x1805ade1c: xor r11, r8
    r11 = v4796;

    // 0x1805ade23: mov r10, r11
    r10 = v4807;

    // 0x1805ade2b: mov rdx, r11
    rdx = v4807;

    // 0x1805ade5b: mov rsi, rax
    rsi = v4874;

    // 0x1805ade6f: mov r9, qword ptr [rbp - 0x88]
    r9 = v3773;

    // 0x1805ade87: mov r15, rcx
    r15 = v4913;

    // 0x1805ade8d: mov rdx, rcx
    rdx = v4917;

    // 0x1805ade9d: mov rdx, rsi
    rdx = v4881;

    // 0x1805adea0: or rdx, r14
    rdx = v4937;

    // 0x1805adea3: imul rdi, rdx
    rdi = v4752;

    // 0x1805adeab: mov r8, rdx
    r8 = v4939;

    // 0x1805adeae: sub r15, rbx
    r15 = t56;

    // 0x1805adeb1: sub r15, rdi
    r15 = t57;

    // 0x1805adeb4: mov r13, qword ptr [rbp - 0x38]
    r13 = v2859;

    // 0x1805adecb: mov r14, r9
    r14 = v4896;

    // 0x1805aded6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2934;

    // 0x1805adee0: imul rdx, rcx
    rdx = v4929;

    // 0x1805adef8: mov r12, qword ptr [rbp - 0x50]
    r12 = v4057;

    // 0x1805adefc: mov rdi, r12
    rdi = v5053;

    // 0x1805adeff: xor rdi, rsi
    rdi = t58;

    // 0x1805adf02: imul rdi, rsi
    rdi = t59;

    // 0x1805adf0f: mov r10, rdi
    r10 = v5064;

    // 0x1805adf14: shr r10, cl
    r10 = t60;

    // 0x1805adf17: mov rbx, r9
    rbx = v4896;

    // 0x1805adf22: mov rax, rdi
    rax = v5064;

    // 0x1805adf28: shr rax, cl
    rax = t61;

    // 0x1805adf2b: mov ecx, r10d
    rcx = t62;

    // 0x1805adf2e: shr rax, cl
    rax = t63;

    // 0x1805adf31: xor rax, rdi
    rax = t64;

    // 0x1805adf34: imul rax, rsi
    rax = t65;

    // 0x1805adf42: mov r11, r12
    r11 = v5053;

    // 0x1805adf45: xor r11, rdi
    r11 = t66;

    // 0x1805adf48: imul r11, rdi
    r11 = t67;

    // 0x1805adf4c: mov r10, r11
    r10 = v5156;

    // 0x1805adf51: shr r10, cl
    r10 = t68;

    // 0x1805adf54: mov rsi, r11
    rsi = v5156;

    // 0x1805adf5a: shr rsi, cl
    rsi = t69;

    // 0x1805adf5d: mov ecx, r10d
    rcx = t70;

    // 0x1805adf60: shr rsi, cl
    rsi = t71;

    // 0x1805adf63: xor rsi, r11
    rsi = t72;

    // 0x1805adf66: imul rsi, rdi
    rsi = t73;

    // 0x1805adf6a: xor rax, rsi
    rax = t74;

    // 0x1805adf77: mov r14, r12
    r14 = v5053;

    // 0x1805adf7a: xor r14, r11
    r14 = t75;

    // 0x1805adf7d: imul r14, r11
    r14 = t76;

    // 0x1805adf81: mov r10, r14
    r10 = v5221;

    // 0x1805adf86: shr r10, cl
    r10 = t77;

    // 0x1805adf93: xor rdi, rax
    rdi = t78;

    // 0x1805adf96: mov rax, r14
    rax = v5221;

    // 0x1805adf9c: shr rax, cl
    rax = t79;

    // 0x1805adf9f: mov ecx, r10d
    rcx = t80;

    // 0x1805adfa2: shr rax, cl
    rax = t81;

    // 0x1805adfa5: xor rax, r14
    rax = t82;

    // 0x1805adfa8: imul rax, r11
    rax = t83;

    // 0x1805adfac: xor rax, rsi
    rax = t84;

    // 0x1805adfb9: xor rcx, rax
    rcx = t85;

    // 0x1805adfcf: mov r14, r8
    r14 = v4961;

    // 0x1805adfd6: imul rax, r8
    rax = v5297;

    // 0x1805adfdd: mov rbx, r13
    rbx = v4979;

    // 0x1805adff1: imul r14, r8
    r14 = v5344;

    // 0x1805ae00a: or rcx, rdi
    rcx = t86;

    // 0x1805ae00d: sete r8b
    r8 = t87;

    // 0x1805ae01b: mov r10, r12
    r10 = v5053;

    // 0x1805ae01e: xor r10, rdi
    r10 = t88;

    // 0x1805ae021: imul r10, rdi
    r10 = t89;

    // 0x1805ae025: mov r11, r10
    r11 = v5395;

    // 0x1805ae02a: shr r11, cl
    r11 = t90;

    // 0x1805ae02d: mov r13, r10
    r13 = v5395;

    // 0x1805ae033: shr r13, cl
    r13 = t91;

    // 0x1805ae036: mov ecx, r11d
    rcx = t92;

    // 0x1805ae039: shr r13, cl
    r13 = t93;

    // 0x1805ae03c: xor r13, r10
    r13 = t94;

    // 0x1805ae03f: imul r13, rdi
    r13 = t95;

    // 0x1805ae048: xor r13, rsi
    r13 = t96;

    // 0x1805ae05b: sete r8b
    r8 = t97;

    // 0x1805ae069: xor r12, r11
    r12 = t98;

    // 0x1805ae06c: imul r12, r11
    r12 = t99;

    // 0x1805ae070: mov r10, r12
    r10 = v5486;

    // 0x1805ae075: shr r10, cl
    r10 = t100;

    // 0x1805ae078: mov rdx, r12
    rdx = v5486;

    // 0x1805ae07e: shr rdx, cl
    rdx = t101;

    // 0x1805ae081: mov ecx, r10d
    rcx = t102;

    // 0x1805ae084: shr rdx, cl
    rdx = t103;

    // 0x1805ae087: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4044;

    // 0x1805ae08b: mov r9, qword ptr [rbp - 0x70]
    r9 = v4946;

    // 0x1805ae08f: add rcx, r9
    rcx = t104;

    // 0x1805ae09d: xor rdx, r12
    rdx = t105;

    // 0x1805ae0a0: imul rdx, r11
    rdx = t106;

    // 0x1805ae0a4: xor rdx, rsi
    rdx = t107;

    // 0x1805ae0a7: mov r10, rdx
    r10 = v5558;

    // 0x1805ae0b2: mov r9, r8
    r9 = v5475;

    // 0x1805ae0c6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2951;

    // 0x1805ae0d1: mov rdx, rdi
    rdx = v5611;

    // 0x1805ae0da: mov r8, rdi
    r8 = v5611;

    // 0x1805ae0e8: xor r8, rdi
    r8 = v5611;

    // 0x1805ae0f6: mov rsi, r8
    rsi = v5657;

    // 0x1805ae0fd: sub r14, qword ptr [rbp - 0x58]
    r14 = v5346;

    // 0x1805ae10b: add r8, r10
    r8 = t108;

    // 0x1805ae10e: add r8, r14
    r8 = t109;

    // 0x1805ae115: mov r9, qword ptr [rbp - 0x88]
    r9 = v3773;

    // 0x1805ae11f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5004;

    // 0x1805ae125: sub r14, r8
    r14 = v5677;

    // 0x1805ae144: sub rcx, rbx
    rcx = v5755;

    // 0x1805ae16e: mov rcx, r14
    rcx = v5720;

    // 0x1805ae171: sub rcx, r12
    rcx = v5817;

    // 0x1805ae181: mov ecx, dword ptr [rbp - 0xa4]
    rcx = t110;

    // 0x1805ae187: and cl, byte ptr [rbp - 2]
    rcx = t111;

    // 0x1805ae18d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2904;

    // 0x1805ae194: and cl, dl
    rcx = t112;

    // 0x1805ae1a4: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3380;

    // 0x1805ae1ab: xor r9, rsi
    r9 = t113;

    // 0x1805ae1ae: imul r9, rsi
    r9 = t114;

    // 0x1805ae1b2: mov rdx, r9
    rdx = v5878;

    // 0x1805ae1b5: mov cl, byte ptr [rbp - 3]
    rcx = t115;

    // 0x1805ae1b8: shr rdx, cl
    rdx = v5882;

    // 0x1805ae1bb: mov r13, r9
    r13 = v5878;

    // 0x1805ae1be: mov cl, byte ptr [rbp - 4]
    rcx = t116;

    // 0x1805ae1c1: shr r13, cl
    r13 = t117;

    // 0x1805ae1c4: mov ecx, edx
    rcx = t118;

    // 0x1805ae1c6: shr r13, cl
    r13 = t119;

    // 0x1805ae1c9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3760;

    // 0x1805ae1d3: xor r13, r9
    r13 = t120;

    // 0x1805ae1d6: imul r13, rsi
    r13 = t121;

    // 0x1805ae1da: xor r13, qword ptr [rbp - 0x100]
    r13 = t122;

    // 0x1805ae1e5: add r14, r13
    r14 = t123;

    // 0x1805ae1e8: sub r14, rbx
    r14 = v5952;

    // 0x1805ae1eb: sub r14, rdi
    r14 = v5960;

    // 0x1805ae1f6: mov rbx, rcx
    rbx = v5976;

    // 0x1805ae1fd: sub r14, r11
    r14 = v5968;

    // 0x1805ae20a: add rcx, r14
    rcx = t124;

    // 0x1805ae211: add rax, qword ptr [rbp - 0x58]
    rax = v6013;

    // 0x1805ae215: add rax, r8
    rax = v6021;

    // 0x1805ae218: add rax, r12
    rax = v6029;

    // 0x1805ae21b: add rax, r11
    rax = v6037;

    // 0x1805ae22f: mov r11, rdx
    r11 = v5916;

    // 0x1805ae239: add rsi, rcx
    rsi = v6055;

    // 0x1805ae23c: mov r10, rsi
    r10 = v6080;

    // 0x1805ae24d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4150;

    // 0x1805ae257: sub rax, r9
    rax = v6105;

    // 0x1805ae25a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3966;

    // 0x1805ae261: mov rcx, rsi
    rcx = v6120;

    // 0x1805ae264: sbb rcx, rsi
    rcx = v6122;

    // 0x1805ae267: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4135;

    // 0x1805ae271: add rax, r8
    rax = v6134;

    // 0x1805ae282: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5032;

    // 0x1805ae28f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3825;

    // 0x1805ae29e: add rax, r9
    rax = v6103;

    // 0x1805ae2a4: mov r9, qword ptr [rbp - 0x90]
    r9 = v2673;

    // 0x1805ae2c0: mov r13, qword ptr [rbp - 0x88]
    r13 = v3773;

    // 0x1805ae2ca: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3979;

    // 0x1805ae2d1: sub rdx, rcx
    rdx = t125;

    // 0x1805ae2de: add rax, rdx
    rax = t126;

    // 0x1805ae2e1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5326;

    // 0x1805ae2e5: or rsi, qword ptr [rbp - 0x60]
    rsi = v5738;

    // 0x1805ae2e9: or rsi, rbx
    rsi = v5982;

    // 0x1805ae2ec: mov r12, qword ptr [rbp - 0x50]
    r12 = v5582;

    // 0x1805ae2f0: or rsi, r12
    rsi = v6266;

    // 0x1805ae2f3: mov rdx, r11
    rdx = v6067;

    // 0x1805ae2f6: or rdx, qword ptr [rbp - 0x28]
    rdx = v5793;

    // 0x1805ae2fa: or rdx, rsi
    rdx = v6268;

    // 0x1805ae314: mov r10, qword ptr [rbp - 0x118]
    r10 = v4167;

    // 0x1805ae31f: add rsi, qword ptr [rbp - 0x120]
    rsi = v4083;

    // 0x1805ae326: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4961;

    // 0x1805ae33c: add r11, rsi
    r11 = v6309;

    // 0x1805ae343: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4762;

    // 0x1805ae34a: or rdx, r14
    rdx = v6341;

    // 0x1805ae34d: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4874;

    // 0x1805ae354: or rdx, r15
    rdx = v6350;

    // 0x1805ae357: imul rax, rdx
    rax = v6242;

    // 0x1805ae35b: add rbx, rax
    rbx = v6359;

    // 0x1805ae362: mov rax, qword ptr [rbp - 0x130]
    rax = v4005;

    // 0x1805ae369: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5534;

    // 0x1805ae370: sub rax, rsi
    rax = v6382;

    // 0x1805ae373: imul rax, rdx
    rax = v6386;

    // 0x1805ae377: add rax, rsi
    rax = v6394;

    // 0x1805ae388: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4487;

    // 0x1805ae3a1: add rsi, qword ptr [rbp - 0x148]
    rsi = v4018;

    // 0x1805ae3a8: imul rsi, rdx
    rsi = v6431;

    // 0x1805ae3ac: add rsi, rax
    rsi = v6439;

    // 0x1805ae3b6: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3930;

    // 0x1805ae3bd: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4070;

    // 0x1805ae3c8: mov rax, qword ptr [rbp - 0x128]
    rax = v3907;

    // 0x1805ae3d2: add rdx, rsi
    rdx = v6466;

    // 0x1805ae3d5: add rdx, qword ptr [rbp - 0x138]
    rdx = v4180;

    // 0x1805ae3ff: add rsi, rdx
    rsi = v6506;

    // 0x1805ae402: add r11, rsi
    r11 = v6516;

    // 0x1805ae405: mov r10, qword ptr [rbp - 0x158]
    r10 = v4109;

    // 0x1805ae40f: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4122;

    // 0x1805ae416: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4096;

    // 0x1805ae433: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3325;

    // 0x1805ae448: mov rax, rdx
    rax = v6585;

    // 0x1805ae44b: or rax, rcx
    rax = v6609;

    // 0x1805ae44e: or rax, qword ptr [rbp - 0x170]
    rax = v3859;

    // 0x1805ae455: mov rcx, rbx
    rcx = v6546;

    // 0x1805ae458: imul rcx, rax
    rcx = v6632;

    // 0x1805ae45c: mul r10
    rax = v6534;

    // 0x1805ae45f: mov r13, rax
    r13 = v6638;

    // 0x1805ae462: add rdx, rcx
    rdx = v6634;

    // 0x1805ae46b: mov rax, r15
    rax = v6350;

    // 0x1805ae47b: imul rbx, rax
    rbx = v6678;

    // 0x1805ae489: imul r14, rax
    r14 = v6684;

    // 0x1805ae497: imul rcx, rax
    rcx = v6690;

    // 0x1805ae4a5: imul rsi, rax
    rsi = v6696;

    // 0x1805ae4a9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2859;

    // 0x1805ae4b8: mov r10, rdi
    r10 = v6713;

    // 0x1805ae4d8: mov rdi, r12
    rdi = v6734;

    // 0x1805ae4db: adc rdi, 0
    rdi = v6750;

    // 0x1805ae4e7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5004;

    // 0x1805ae4f0: mov rax, rcx
    rax = v6777;

    // 0x1805ae4fd: add rcx, r15
    rcx = v6724;

    // 0x1805ae505: adc r10, r12
    r10 = v6734;

    // 0x1805ae508: sub rcx, r8
    rcx = v6790;

    // 0x1805ae50b: sbb r10, rdi
    r10 = v6800;

    // 0x1805ae516: add r15, qword ptr [rbp - 0x178]
    r15 = v6724;

    // 0x1805ae51d: adc r12, 0
    r12 = v6734;

    // 0x1805ae528: sub r15, r8
    r15 = v6832;

    // 0x1805ae52b: sbb r12, rdi
    r12 = v6840;

    // 0x1805ae52e: sub r15, rcx
    r15 = v6859;

    // 0x1805ae531: sbb r12, r10
    r12 = v6867;

    // 0x1805ae534: mov rax, qword ptr [rbp - 0xb8]
    rax = v3825;

    // 0x1805ae543: add r8, r14
    r8 = v6686;

    // 0x1805ae546: adc rdi, rbx
    rdi = v6680;

    // 0x1805ae550: add r8, rcx
    r8 = v6901;

    // 0x1805ae553: adc rdi, r10
    rdi = v6909;

    // 0x1805ae556: add r8, r15
    r8 = v6928;

    // 0x1805ae559: adc rdi, r12
    rdi = v6936;

    // 0x1805ae595: add rax, qword ptr [rbp - 0x70]
    rax = t127;

    // 0x1805ae599: mov r9, rax
    r9 = v7015;

    // 0x1805ae5b8: mov rax, qword ptr [rbp - 0x68]
    rax = v4961;

    // 0x1805ae5bc: imul r8, rax
    r8 = v7037;

    // 0x1805ae5ca: imul rbx, rax
    rbx = v7045;

    // 0x1805ae5ce: imul rcx, rax
    rcx = v7029;

    // 0x1805ae5e0: imul rax, rcx
    rax = v7066;

    // 0x1805ae5e4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5582;

    // 0x1805ae5f9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5326;

    // 0x1805ae605: sub rax, rsi
    rax = v7068;

    // 0x1805ae619: or rcx, rdx
    rcx = v7088;

    // 0x1805ae631: add r14, rdi
    r14 = v7138;

    // 0x1805ae63b: sub rbx, r14
    rbx = v7047;

    // 0x1805ae652: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5738;

    // 0x1805ae65a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5657;

    // 0x1805ae661: sub rdx, r15
    rdx = v7200;

    // 0x1805ae664: mov rsi, rdx
    rsi = v7208;

    // 0x1805ae67b: mov r11, r9
    r11 = v7074;

    // 0x1805ae682: sub r10, r9
    r10 = v7228;

    // 0x1805ae685: mov r9, qword ptr [rbp - 0x18]
    r9 = v5976;

    // 0x1805ae68d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5934;

    // 0x1805ae691: sub rsi, r11
    rsi = v7257;

    // 0x1805ae694: sub rsi, r10
    rsi = v7259;

    // 0x1805ae6a1: add r12, rsi
    r12 = t128;

    // 0x1805ae6a4: sub rax, r13
    rax = v7105;

    // 0x1805ae6b8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5793;

    // 0x1805ae6c0: sub rax, r11
    rax = v7285;

    // 0x1805ae6d4: sub rax, rsi
    rax = v7313;

    // 0x1805ae6e8: sub rax, rcx
    rax = v7335;

    // 0x1805ae6f8: mov rax, qword ptr [rbp - 0x98]
    rax = v5916;

    // 0x1805ae707: or rax, qword ptr [rbp - 0x18]
    rax = v5976;

    // 0x1805ae70b: add rdi, qword ptr [rbp - 0x180]
    rdi = v7138;

    // 0x1805ae715: sub rdi, r15
    rdi = v7400;

    // 0x1805ae718: sub rdi, rdx
    rdi = v7408;

    // 0x1805ae71f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3951;

    // 0x1805ae726: add r8, r14
    r8 = v7430;

    // 0x1805ae729: add r8, r15
    r8 = v7438;

    // 0x1805ae72c: add r8, rdx
    r8 = v7446;

    // 0x1805ae73c: add rax, rdi
    rax = v7464;

    // 0x1805ae73f: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x1805ae74d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3992;

    // 0x1805ae754: mov rax, rbx
    rax = v7428;

    // 0x1805ae75a: add rax, qword ptr [rbp - 0x10]
    rax = v7497;

    // 0x1805ae75e: add rax, r10
    rax = v7505;

    // 0x1805ae761: mov rdi, rax
    rdi = v7513;

    // 0x1805ae771: add rax, r12
    rax = v7525;

    // 0x1805ae786: mov r12, r8
    r12 = v7480;

    // 0x1805ae789: mov rax, qword ptr [rbp - 0x20]
    rax = v7051;

    // 0x1805ae790: add rax, qword ptr [rbp - 0x38]
    rax = v7567;

    // 0x1805ae794: add rax, r13
    rax = v7575;

    // 0x1805ae797: add rax, r11
    rax = v7583;

    // 0x1805ae79a: add rax, rsi
    rax = v7591;

    // 0x1805ae79d: add rax, rcx
    rax = v7599;

    // 0x1805ae7a0: add rax, r9
    rax = v7607;

    // 0x1805ae7a3: mov rcx, rax
    rcx = v7615;

    // 0x1805ae7be: pop rbp
    rbp = v2057;

    // 0x18118be2b: mov rbp, rsp
    rbp = v7656;

    // 0x18118be3c: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18118be44: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v7472;

    // 0x18118be4c: mov rdi, r12
    rdi = v7563;

    // 0x18118be78: mov rax, r12
    rax = v7725;

    // 0x18118be8b: imul rcx, rbx
    rcx = v7745;

    // 0x18118bec9: mov rax, qword ptr [rdi + 0xf0]
    rax = v2247;

    // 0x18118bed0: mov r13, rdi
    r13 = v7693;

    // 0x18118bedd: mov r8, rax
    r8 = v7855;

    // 0x18118bee0: mov rsi, rax
    rsi = v7855;

    // 0x18118bee3: xor r8, rdi
    r8 = t129;

    // 0x18118bee6: imul r8, rdi
    r8 = t130;

    // 0x18118bef1: mov rax, r8
    rax = v7872;

    // 0x18118bef7: shr rax, cl
    rax = t131;

    // 0x18118bf05: mov rdx, r8
    rdx = v7872;

    // 0x18118bf0b: shr rdx, cl
    rdx = t132;

    // 0x18118bf0e: mov ecx, eax
    rcx = t133;

    // 0x18118bf10: shr rdx, cl
    rdx = t134;

    // 0x18118bf13: xor rdx, r8
    rdx = t135;

    // 0x18118bf16: imul rdx, rdi
    rdx = t136;

    // 0x18118bf24: mov r8, rsi
    r8 = v7863;

    // 0x18118bf27: xor r8, rdi
    r8 = t137;

    // 0x18118bf2a: imul r8, rdi
    r8 = t138;

    // 0x18118bf2e: mov rax, r8
    rax = v7956;

    // 0x18118bf34: shr rax, cl
    rax = t139;

    // 0x18118bf37: mov r9, r8
    r9 = v7956;

    // 0x18118bf3d: shr r9, cl
    r9 = t140;

    // 0x18118bf40: mov ecx, eax
    rcx = t141;

    // 0x18118bf42: shr r9, cl
    r9 = t142;

    // 0x18118bf45: xor r9, r8
    r9 = t143;

    // 0x18118bf48: imul r9, rdi
    r9 = t144;

    // 0x18118bf4c: mov rax, qword ptr [r13 + 0x170]
    rax = v6524;

    // 0x18118bf68: mov r8, rcx
    r8 = v8018;

    // 0x18118bf77: xor rdx, r9
    rdx = t145;

    // 0x18118bf7a: mov r13, r9
    r13 = v7999;

    // 0x18118bf9f: mov rdi, rsi
    rdi = v7863;

    // 0x18118bfa2: xor rdi, rdx
    rdi = t146;

    // 0x18118bfa5: imul rdi, rdx
    rdi = t147;

    // 0x18118bfa9: mov rax, rdi
    rax = v8089;

    // 0x18118bfb6: shr rax, cl
    rax = t148;

    // 0x18118bfb9: mov r9, rdi
    r9 = v8089;

    // 0x18118bfc6: shr r9, cl
    r9 = t149;

    // 0x18118bfc9: mov ecx, eax
    rcx = t150;

    // 0x18118bfcb: shr r9, cl
    r9 = t151;

    // 0x18118bfce: xor r9, rdi
    r9 = t152;

    // 0x18118bfd1: imul r9, rdx
    r9 = t153;

    // 0x18118bfdc: xor r9, r13
    r9 = t154;

    // 0x18118bfee: sete cl
    rcx = t155;

    // 0x18118bffe: mov rdi, rsi
    rdi = v7863;

    // 0x18118c001: xor rdi, rdx
    rdi = t156;

    // 0x18118c004: imul rdi, rdx
    rdi = t157;

    // 0x18118c008: mov rax, rdi
    rax = v8199;

    // 0x18118c00e: shr rax, cl
    rax = t158;

    // 0x18118c011: mov r9, rdi
    r9 = v8199;

    // 0x18118c017: shr r9, cl
    r9 = t159;

    // 0x18118c01a: mov ecx, eax
    rcx = t160;

    // 0x18118c01c: shr r9, cl
    r9 = t161;

    // 0x18118c01f: xor r9, rdi
    r9 = t162;

    // 0x18118c022: imul r9, rdx
    r9 = t163;

    // 0x18118c026: xor r9, r13
    r9 = t164;

    // 0x18118c038: sete cl
    rcx = t165;

    // 0x18118c04c: mov r9, r8
    r9 = v8022;

    // 0x18118c04f: xor r9, rdx
    r9 = v8283;

    // 0x18118c061: mov rax, r9
    rax = v8294;

    // 0x18118c072: mov rdi, r9
    rdi = v8294;

    // 0x18118c08d: mov r10, r8
    r10 = v8022;

    // 0x18118c090: mov r13, r8
    r13 = v8022;

    // 0x18118c093: xor r10, r9
    r10 = v8370;

    // 0x18118c09a: mov rax, r10
    rax = v8383;

    // 0x18118c0a2: mov r8, r10
    r8 = v8383;

    // 0x18118c0ad: shr r8, cl
    r8 = v8402;

    // 0x18118c0d5: mov r9, r13
    r9 = v8374;

    // 0x18118c0dc: xor r9, rdi
    r9 = v8449;

    // 0x18118c0e3: mov rax, r9
    rax = v8471;

    // 0x18118c0f2: mov r10, r9
    r10 = v8471;

    // 0x18118c13c: mov r9, r13
    r9 = v8374;

    // 0x18118c13f: xor r9, rdi
    r9 = v8572;

    // 0x18118c146: mov rax, r9
    rax = v8583;

    // 0x18118c14e: mov r10, r9
    r10 = v8583;

    // 0x18118c189: mov rax, qword ptr [rbp - 0xc8]
    rax = v7563;

    // 0x18118c190: mov r13, qword ptr [rax + 0x120]
    r13 = v2058;

    // 0x18118c1a1: mov rdi, r13
    rdi = v8689;

    // 0x18118c1a4: xor rdi, r9
    rdi = t166;

    // 0x18118c1a7: imul rdi, r9
    rdi = t167;

    // 0x18118c1b4: mov rax, rdi
    rax = v8702;

    // 0x18118c1b9: shr rax, cl
    rax = t168;

    // 0x18118c1c5: mov r10, rdi
    r10 = v8702;

    // 0x18118c1cb: shr r10, cl
    r10 = t169;

    // 0x18118c1ce: mov ecx, eax
    rcx = t170;

    // 0x18118c1d0: shr r10, cl
    r10 = t171;

    // 0x18118c1d3: xor r10, rdi
    r10 = t172;

    // 0x18118c1e0: mov r14, r13
    r14 = v8689;

    // 0x18118c1e3: xor r14, rbx
    r14 = t173;

    // 0x18118c1e6: imul r14, rbx
    r14 = t174;

    // 0x18118c1ea: mov rax, r14
    rax = v8790;

    // 0x18118c1ef: shr rax, cl
    rax = t175;

    // 0x18118c1f2: mov rdi, r14
    rdi = v8790;

    // 0x18118c1f8: shr rdi, cl
    rdi = t176;

    // 0x18118c1fb: mov ecx, eax
    rcx = t177;

    // 0x18118c1fd: shr rdi, cl
    rdi = t178;

    // 0x18118c200: imul r10, r9
    r10 = t179;

    // 0x18118c204: xor rdi, r14
    rdi = t180;

    // 0x18118c207: imul rdi, rbx
    rdi = t181;

    // 0x18118c20b: xor r10, rdi
    r10 = t182;

    // 0x18118c218: xor r9, r10
    r9 = t183;

    // 0x18118c225: mov rbx, r13
    rbx = v8689;

    // 0x18118c22f: xor rbx, r10
    rbx = t184;

    // 0x18118c232: imul rbx, r10
    rbx = t185;

    // 0x18118c236: mov rax, rbx
    rax = v8879;

    // 0x18118c241: shr rax, cl
    rax = t186;

    // 0x18118c244: mov r14, rbx
    r14 = v8879;

    // 0x18118c251: shr r14, cl
    r14 = t187;

    // 0x18118c254: mov ecx, eax
    rcx = t188;

    // 0x18118c256: shr r14, cl
    r14 = t189;

    // 0x18118c259: xor r14, rbx
    r14 = t190;

    // 0x18118c25c: imul r14, r10
    r14 = t191;

    // 0x18118c267: xor r14, rdi
    r14 = t192;

    // 0x18118c274: xor rax, r14
    rax = t193;

    // 0x18118c277: or rax, r9
    rax = t194;

    // 0x18118c27a: sete bl
    rbx = t195;

    // 0x18118c287: xor r13, r9
    r13 = t196;

    // 0x18118c28a: imul r13, r9
    r13 = t197;

    // 0x18118c28e: mov rax, r13
    rax = v8979;

    // 0x18118c293: shr rax, cl
    rax = t198;

    // 0x18118c296: mov r14, r13
    r14 = v8979;

    // 0x18118c29c: shr r14, cl
    r14 = t199;

    // 0x18118c29f: mov ecx, eax
    rcx = t200;

    // 0x18118c2a1: shr r14, cl
    r14 = t201;

    // 0x18118c2a4: xor r14, r13
    r14 = t202;

    // 0x18118c2a7: imul r14, r9
    r14 = t203;

    // 0x18118c2ab: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7842;

    // 0x18118c2af: and bl, dl
    rbx = t204;

    // 0x18118c2b1: xor r14, rdi
    r14 = t205;

    // 0x18118c2c3: sete cl
    rcx = t206;

    // 0x18118c2c6: mov rsi, rcx
    rsi = v9059;

    // 0x18118c2cb: mov r13, qword ptr [rbp - 0x60]
    r13 = v7721;

    // 0x18118c2d2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7812;

    // 0x18118c2df: mov rax, qword ptr [rbp - 0xd0]
    rax = v8270;

    // 0x18118c2e6: and al, r13b
    rax = t207;

    // 0x18118c2e9: and al, byte ptr [rbp - 0x50]
    rax = t208;

    // 0x18118c2ec: movzx eax, al
    rax = t209;

    // 0x18118c2ef: and eax, dword ptr [rbp - 0x40]
    rax = t210;

    // 0x18118c2f2: or eax, ecx
    rax = t211;

    // 0x18118c2f8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8674;

    // 0x18118c30e: or eax, esi
    rax = t211;

    // 0x18118c310: or eax, edx
    rax = t211;

    // 0x18118c31c: imul rcx, rax
    rcx = t212;

    // 0x18118c32a: mul rdx
    rax = t213;
    rdx = t214;

    // 0x18118c32d: mov r14, rax
    r14 = v9192;

    // 0x18118c330: add rdx, rcx
    rdx = t215;

    // 0x18118c33d: add r14, rcx
    r14 = t216;

    // 0x18118c351: adc rax, rdx
    rax = t217;

    // 0x18118c35b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7563;

    // 0x18118c362: mov rcx, qword ptr [rdx]
    rcx = v6088;

    // 0x18118c36c: mov rax, qword ptr [rdx + 8]
    rax = v2059;

    // 0x18118c377: mov rax, qword ptr [rdx + 0x18]
    rax = v6168;

    // 0x18118c382: mov rax, qword ptr [rdx + 0x38]
    rax = v6363;

    // 0x18118c38d: mov rbx, qword ptr [rdx + 0x50]
    rbx = v2234;

    // 0x18118c391: mov rax, qword ptr [rdx + 0x78]
    rax = v6398;

    // 0x18118c39c: mov rax, qword ptr [rdx + 0x80]
    rax = v6443;

    // 0x18118c3a7: mov rax, qword ptr [rdx + 0xa0]
    rax = v2055;

    // 0x18118c3b5: mov rax, qword ptr [rdx + 0xb8]
    rax = v2054;

    // 0x18118c3c0: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x18118c3dc: mov rcx, qword ptr [rdx + 0x138]
    rcx = v2053;

    // 0x18118c3ea: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x18118c3f8: mov r9, qword ptr [rdx + 0x20]
    r9 = v6176;

    // 0x18118c3fc: mov rcx, qword ptr [rdx + 0x198]
    rcx = v6962;

    // 0x18118c40a: mov r10, qword ptr [rdx + 0x1a0]
    r10 = v6972;

    // 0x18118c41b: mov rax, qword ptr [rbp - 0x28]
    rax = v7776;

    // 0x18118c436: mov rdx, r12
    rdx = v7725;

    // 0x18118c449: imul rsi, r13
    rsi = v9464;

    // 0x18118c474: mov rdx, r12
    rdx = v7725;

    // 0x18118c487: imul rsi, r13
    rsi = v9528;

    // 0x18118c4b2: mov rdx, r12
    rdx = v7725;

    // 0x18118c4c5: imul rsi, r13
    rsi = v9592;

    // 0x18118c4f0: mov rdx, r12
    rdx = v7725;

    // 0x18118c503: imul rsi, r13
    rsi = v9656;

    // 0x18118c52e: mov rdx, r12
    rdx = v7725;

    // 0x18118c541: imul rsi, r13
    rsi = v9720;

    // 0x18118c56c: mov rdx, r12
    rdx = v7725;

    // 0x18118c57f: imul rsi, r13
    rsi = v9784;

    // 0x18118c5a7: mov rdx, r12
    rdx = v7725;

    // 0x18118c5ba: imul rsi, r13
    rsi = v9848;

    // 0x18118c5e2: mov rdx, r12
    rdx = v7725;

    // 0x18118c5f5: imul rsi, r13
    rsi = v9912;

    // 0x18118c620: mov rdx, r12
    rdx = v7725;

    // 0x18118c633: imul rsi, r13
    rsi = v9976;

    // 0x18118c65b: mov rdx, r12
    rdx = v7725;

    // 0x18118c66e: imul rsi, r13
    rsi = v10040;

    // 0x18118c699: mov rdx, r12
    rdx = v7725;

    // 0x18118c6ac: imul rsi, r13
    rsi = v10104;

    // 0x18118c6d4: mov rdx, r12
    rdx = v7725;

    // 0x18118c6e7: imul rsi, r13
    rsi = v10168;

    // 0x18118c712: mov rdx, r12
    rdx = v7725;

    // 0x18118c725: imul rsi, r13
    rsi = v10232;

    // 0x18118c750: mov rdx, r12
    rdx = v7725;

    // 0x18118c763: imul rsi, r13
    rsi = v10296;

    // 0x18118c78e: mov rdx, rbx
    rdx = v9303;

    // 0x18118c7d0: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v8026;

    // 0x18118c7d7: imul r9, rdx
    r9 = v10419;

    // 0x18118c7ec: imul rsi, r13
    rsi = v10396;

    // 0x18118c805: mov rdx, r12
    rdx = v7725;

    // 0x18118c821: imul r9, rdi
    r9 = v10497;

    // 0x18118c849: mov rdx, r12
    rdx = v7725;

    // 0x18118c88e: mov rdx, qword ptr [rbp - 0x198]
    rdx = v8689;

    // 0x18118c8a6: mov rsi, r12
    rsi = v7725;

    // 0x18118c8c0: add rdx, r9
    rdx = v10681;

    // 0x18118c8cd: mov rax, qword ptr [rbp - 0x38]
    rax = v8374;

    // 0x18118c8e1: mov rsi, r12
    rsi = v7725;

    // 0x18118c8fb: add rdx, r9
    rdx = v10741;

    // 0x18118c933: mov rdx, r12
    rdx = v7725;

    // 0x18118c94d: add rdi, r9
    rdi = v10822;

    // 0x18118c97b: add rax, rdx
    rax = v10880;

    // 0x18118c9bd: mov rdx, rbx
    rdx = v9303;

    // 0x18118c9e4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9318;

    // 0x18118c9e8: mov r10, rsi
    r10 = v10997;

    // 0x18118c9eb: xor r10, r9
    r10 = t218;

    // 0x18118c9ee: imul r10, r9
    r10 = t219;

    // 0x18118c9fb: mov r14, r10
    r14 = v11008;

    // 0x18118ca00: shr r14, cl
    r14 = t220;

    // 0x18118ca0b: mov rax, r10
    rax = v11008;

    // 0x18118ca11: shr rax, cl
    rax = t221;

    // 0x18118ca14: mov ecx, r14d
    rcx = t222;

    // 0x18118ca17: shr rax, cl
    rax = t223;

    // 0x18118ca1a: xor rax, r10
    rax = t224;

    // 0x18118ca1d: imul rax, r9
    rax = t225;

    // 0x18118ca2b: mov rbx, rsi
    rbx = v10997;

    // 0x18118ca2e: xor rbx, r10
    rbx = t226;

    // 0x18118ca31: imul rbx, r10
    rbx = t227;

    // 0x18118ca35: mov r14, rbx
    r14 = v11098;

    // 0x18118ca3a: shr r14, cl
    r14 = t228;

    // 0x18118ca3d: mov r9, rbx
    r9 = v11098;

    // 0x18118ca43: shr r9, cl
    r9 = t229;

    // 0x18118ca46: mov ecx, r14d
    rcx = t230;

    // 0x18118ca49: shr r9, cl
    r9 = t231;

    // 0x18118ca4c: xor r9, rbx
    r9 = t232;

    // 0x18118ca4f: imul r9, r10
    r9 = t233;

    // 0x18118ca5d: mov rbx, rsi
    rbx = v10997;

    // 0x18118ca60: xor rbx, r10
    rbx = t234;

    // 0x18118ca63: imul rbx, r10
    rbx = t235;

    // 0x18118ca67: mov r14, rbx
    r14 = v11156;

    // 0x18118ca6c: shr r14, cl
    r14 = t236;

    // 0x18118ca6f: mov r15, rbx
    r15 = v11156;

    // 0x18118ca75: shr r15, cl
    r15 = t237;

    // 0x18118ca78: mov ecx, r14d
    rcx = t238;

    // 0x18118ca7b: shr r15, cl
    r15 = t239;

    // 0x18118ca7e: xor r15, rbx
    r15 = t240;

    // 0x18118ca81: imul r15, r10
    r15 = t241;

    // 0x18118ca85: xor r15, r9
    r15 = t242;

    // 0x18118ca92: mov rbx, rsi
    rbx = v10997;

    // 0x18118ca95: xor rbx, r10
    rbx = t243;

    // 0x18118ca98: imul rbx, r10
    rbx = t244;

    // 0x18118ca9c: mov r14, rbx
    r14 = v11221;

    // 0x18118caa1: shr r14, cl
    r14 = t245;

    // 0x18118caae: xor r12, r15
    r12 = t246;

    // 0x18118cab1: mov r15, rbx
    r15 = v11221;

    // 0x18118cab7: shr r15, cl
    r15 = t247;

    // 0x18118caba: mov ecx, r14d
    rcx = t248;

    // 0x18118cabd: shr r15, cl
    r15 = t249;

    // 0x18118cac0: xor r15, rbx
    r15 = t250;

    // 0x18118cac3: imul r15, r10
    r15 = t251;

    // 0x18118cac7: xor r15, r9
    r15 = t252;

    // 0x18118cad4: xor rcx, r15
    rcx = t253;

    // 0x18118cae3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7691;

    // 0x18118caf6: xor rax, r9
    rax = t254;

    // 0x18118cb0a: add r10, rax
    r10 = t255;

    // 0x18118cb0f: or rcx, r12
    rcx = t256;

    // 0x18118cb12: sete bl
    rbx = t257;

    // 0x18118cb1f: xor rsi, r15
    rsi = t258;

    // 0x18118cb22: imul rsi, r15
    rsi = t259;

    // 0x18118cb26: mov r14, rsi
    r14 = v11384;

    // 0x18118cb2b: shr r14, cl
    r14 = t260;

    // 0x18118cb2e: mov rdx, rsi
    rdx = v11384;

    // 0x18118cb34: shr rdx, cl
    rdx = t261;

    // 0x18118cb37: mov ecx, r14d
    rcx = t262;

    // 0x18118cb3a: shr rdx, cl
    rdx = t263;

    // 0x18118cb47: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v9383;

    // 0x18118cb52: xor rdx, rsi
    rdx = t264;

    // 0x18118cb55: imul rdx, r15
    rdx = t265;

    // 0x18118cb59: xor rdx, r9
    rdx = t266;

    // 0x18118cb6f: sete r12b
    r12 = t267;

    // 0x18118cb73: and r12d, ebx
    r12 = t268;

    // 0x18118cb76: mov eax, dword ptr [rbp - 0x40]
    rax = t269;

    // 0x18118cb79: and al, byte ptr [rbp - 0x50]
    rax = t270;

    // 0x18118cb7c: and al, r13b
    rax = t271;

    // 0x18118cb7f: movzx ecx, al
    rcx = t272;

    // 0x18118cb82: mov r15, qword ptr [rbp - 0xd0]
    r15 = v8270;

    // 0x18118cb89: and r15d, ecx
    r15 = t273;

    // 0x18118cb96: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v7863;

    // 0x18118cb9d: xor r9, rsi
    r9 = t274;

    // 0x18118cba0: imul r9, rsi
    r9 = t275;

    // 0x18118cba4: mov rdx, r9
    rdx = v11517;

    // 0x18118cba7: mov cl, byte ptr [rbp - 0x180]
    rcx = t276;

    // 0x18118cbad: shr rdx, cl
    rdx = t277;

    // 0x18118cbb0: mov rax, r9
    rax = v11517;

    // 0x18118cbb3: mov cl, byte ptr [rbp - 0xb0]
    rcx = t278;

    // 0x18118cbb9: shr rax, cl
    rax = t279;

    // 0x18118cbbc: mov ecx, edx
    rcx = t280;

    // 0x18118cbbe: shr rax, cl
    rax = t281;

    // 0x18118cbc1: xor rax, r9
    rax = t282;

    // 0x18118cbc4: imul rax, rsi
    rax = t283;

    // 0x18118cbc8: xor rax, qword ptr [rbp - 0xa8]
    rax = t284;

    // 0x18118cbcf: mov rcx, rax
    rcx = v11564;

    // 0x18118cbd9: imul r10, r12
    r10 = t285;

    // 0x18118cbe7: sub r9, r10
    r9 = t286;

    // 0x18118cbea: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v8026;

    // 0x18118cbf1: imul r9, r14
    r9 = v11590;

    // 0x18118cbf5: add r9, r10
    r9 = t287;

    // 0x18118cbf8: sub rcx, r9
    rcx = t288;

    // 0x18118cc05: add rsi, rcx
    rsi = t289;

    // 0x18118cc12: mov rax, qword ptr [rbp - 0x38]
    rax = v8374;

    // 0x18118cc16: xor rax, r10
    rax = v11630;

    // 0x18118cc1d: mov rdx, rax
    rdx = v11641;

    // 0x18118cc20: mov cl, byte ptr [rbp - 0x168]
    rcx = t290;

    // 0x18118cc29: imul rsi, r15
    rsi = t291;

    // 0x18118cc34: add rsi, r9
    rsi = t292;

    // 0x18118cc37: mov r9, rax
    r9 = v11641;

    // 0x18118cc3a: mov cl, byte ptr [rbp - 0x178]
    rcx = t293;

    // 0x18118cc5d: mov r13, r8
    r13 = v11308;

    // 0x18118cc60: mov rax, qword ptr [rbp - 0x18]
    rax = v7812;

    // 0x18118cc78: sub r8, rsi
    r8 = t294;

    // 0x18118cc7b: imul r8, rax
    r8 = v11754;

    // 0x18118cc7f: sub r9, rsi
    r9 = t295;

    // 0x18118cc82: sub r9, r8
    r9 = t296;

    // 0x18118cc8f: mov rbx, qword ptr [rbp - 0x198]
    rbx = v8689;

    // 0x18118cc96: xor rbx, r11
    rbx = t297;

    // 0x18118cc99: imul rbx, r11
    rbx = t298;

    // 0x18118cc9d: mov rdx, rbx
    rdx = v11793;

    // 0x18118cca6: shr rdx, cl
    rdx = t299;

    // 0x18118cca9: mov r10, rbx
    r10 = v11793;

    // 0x18118ccb2: shr r10, cl
    r10 = t300;

    // 0x18118ccb5: mov ecx, edx
    rcx = t301;

    // 0x18118ccb7: shr r10, cl
    r10 = t302;

    // 0x18118ccc4: add rcx, r9
    rcx = t303;

    // 0x18118ccc7: xor r10, rbx
    r10 = t304;

    // 0x18118ccca: imul r10, r11
    r10 = t305;

    // 0x18118ccce: xor r10, qword ptr [rbp - 0x160]
    r10 = t306;

    // 0x18118ccd5: mov r9, qword ptr [rbp - 0x58]
    r9 = v9132;

    // 0x18118ccdd: lea rdx, [r8 + rcx]
    rdx = v11762;

    // 0x18118cce1: add rdx, rsi
    rdx = t307;

    // 0x18118cce4: sub r10, rsi
    r10 = t308;

    // 0x18118cce7: sub r10, r8
    r10 = t309;

    // 0x18118ccea: sub r10, rcx
    r10 = v11881;

    // 0x18118cced: mov rax, qword ptr [rbp - 0x10]
    rax = v7842;

    // 0x18118cd02: sub rcx, rdx
    rcx = t310;

    // 0x18118cd0d: sub r10, rcx
    r10 = v11889;

    // 0x18118cd1a: add rsi, r10
    rsi = t311;

    // 0x18118cd1d: add rdx, qword ptr [rbp - 0x1d8]
    rdx = t312;

    // 0x18118cd24: add rdx, rcx
    rdx = v11951;

    // 0x18118cd31: add rax, rdx
    rax = t313;

    // 0x18118cd34: mov r8, qword ptr [rbp - 0xc0]
    r8 = v9152;

    // 0x18118cd3f: add rax, rsi
    rax = v11969;

    // 0x18118cd57: mov rax, qword ptr [rbp - 0x188]
    rax = v9430;

    // 0x18118cd62: mov rbx, r12
    rbx = v11468;

    // 0x18118cd7b: add rdi, rdx
    rdi = v12008;

    // 0x18118cd82: add rsi, qword ptr [rbp - 0xe8]
    rsi = v9264;

    // 0x18118cd8d: add rbx, rsi
    rbx = v12038;

    // 0x18118cd90: or r15, r14
    r15 = t314;

    // 0x18118cd93: mov rcx, r15
    rcx = v12058;

    // 0x18118cd96: mov r14, r15
    r14 = v12058;

    // 0x18118cd99: mov r15, qword ptr [rbp - 0x18]
    r15 = v11739;

    // 0x18118cd9d: or rcx, r15
    rcx = t315;

    // 0x18118cda4: or r11, r8
    r11 = v11977;

    // 0x18118cda7: or rcx, r11
    rcx = v12071;

    // 0x18118cdb1: or rcx, r9
    rcx = v12096;

    // 0x18118cdb4: mov r10, r9
    r10 = v11857;

    // 0x18118cdbe: imul rbx, rcx
    rbx = t316;

    // 0x18118cdc2: add rbx, rdi
    rbx = v12134;

    // 0x18118cdcc: mov rax, qword ptr [rbp - 0xd8]
    rax = v9209;

    // 0x18118cdd3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9277;

    // 0x18118cde4: mov rax, qword ptr [rbp - 0x120]
    rax = v9230;

    // 0x18118cdef: add rdx, rax
    rdx = v12179;

    // 0x18118cdf2: add rdx, qword ptr [rbp - 0xe0]
    rdx = v10404;

    // 0x18118ce0b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9290;

    // 0x18118ce12: sub rdx, qword ptr [rbp - 0x48]
    rdx = t317;

    // 0x18118ce16: mov bl, byte ptr [rbp - 0x2c]
    rbx = t318;

    // 0x18118ce1b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8656;

    // 0x18118ce33: or rax, r11
    rax = v12089;

    // 0x18118ce4f: mov r9, qword ptr [rbp - 0x190]
    r9 = v9494;

    // 0x18118ce5a: mov r13, r12
    r13 = v11468;

    // 0x18118ce5d: mov rcx, r12
    rcx = v11468;

    // 0x18118ce76: add rax, rsi
    rax = v12297;

    // 0x18118ce81: add rcx, rdi
    rcx = v12329;

    // 0x18118ce84: mov rbx, qword ptr [rbp - 0x108]
    rbx = v9305;

    // 0x18118ce8b: lea rdi, [rcx + rbx]
    rdi = v12341;

    // 0x18118ce8f: mov r11, r14
    r11 = v12067;

    // 0x18118ce99: mov rdx, r14
    rdx = v12067;

    // 0x18118ce9c: imul rdx, rdi
    rdx = t319;

    // 0x18118cea0: mov rsi, r10
    rsi = v12121;

    // 0x18118cea3: mov r14, r10
    r14 = v12121;

    // 0x18118cea6: or rsi, r15
    rsi = v12069;

    // 0x18118cea9: mov r9, qword ptr [rbp - 0x110]
    r9 = v9370;

    // 0x18118ceb0: add r9, rcx
    r9 = v12375;

    // 0x18118ceb3: sub r9, rdx
    r9 = t320;

    // 0x18118ceb6: imul r9, rsi
    r9 = v12385;

    // 0x18118cec4: imul rsi, rbx
    rsi = t321;

    // 0x18118cec8: add rsi, rcx
    rsi = v12399;

    // 0x18118cecb: sub rsi, rdx
    rsi = t322;

    // 0x18118cece: lea rcx, [rdx + r9]
    rcx = t323;

    // 0x18118ced2: sub rsi, r9
    rsi = t324;

    // 0x18118ced5: add rax, rcx
    rax = v12419;

    // 0x18118ced8: sub rdi, rcx
    rdi = t325;

    // 0x18118cedb: mov r10, qword ptr [rbp - 0x10]
    r10 = v11906;

    // 0x18118cee3: add rax, rsi
    rax = v12429;

    // 0x18118cee6: sub rdi, rsi
    rdi = v12437;

    // 0x18118cee9: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9152;

    // 0x18118cef4: add rdi, rax
    rdi = v12451;

    // 0x18118cf0c: mov r12, qword ptr [rbp - 0x78]
    r12 = v9814;

    // 0x18118cf14: mov rcx, r13
    rcx = v12301;

    // 0x18118cf2d: add rax, rsi
    rax = v12498;

    // 0x18118cf38: add rcx, rdi
    rcx = v12528;

    // 0x18118cf45: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9318;

    // 0x18118cf49: imul rdx, rsi
    rdx = t326;

    // 0x18118cf4d: lea r8, [rcx + rsi]
    r8 = v12542;

    // 0x18118cf51: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10601;

    // 0x18118cf55: mov rbx, qword ptr [rbp - 0x118]
    rbx = v9331;

    // 0x18118cf5c: and rdi, rbx
    rdi = t327;

    // 0x18118cf69: imul rsi, rdi
    rsi = t328;

    // 0x18118cf6d: add rdi, rcx
    rdi = v12554;

    // 0x18118cf70: add rsi, rcx
    rsi = v12563;

    // 0x18118cf73: add rdx, rcx
    rdx = v12544;

    // 0x18118cf76: mov rcx, r11
    rcx = v12345;

    // 0x18118cf79: imul rcx, r8
    rcx = t329;

    // 0x18118cf7d: sub rdi, rcx
    rdi = t330;

    // 0x18118cf80: imul rdi, r15
    rdi = v12597;

    // 0x18118cf84: mov r12, r15
    r12 = v12069;

    // 0x18118cf87: sub rsi, rcx
    rsi = t331;

    // 0x18118cf8a: sub rdx, rcx
    rdx = t332;

    // 0x18118cf8d: add rcx, rdi
    rcx = t333;

    // 0x18118cf90: sub rsi, rdi
    rsi = t334;

    // 0x18118cf93: sub rdx, rdi
    rdx = t335;

    // 0x18118cf96: add rax, rcx
    rax = v12627;

    // 0x18118cf99: sub r8, rcx
    r8 = t336;

    // 0x18118cf9c: mov r11, r14
    r11 = v12366;

    // 0x18118cfa3: add rax, rsi
    rax = v12651;

    // 0x18118cfa6: sub rdx, rsi
    rdx = v12643;

    // 0x18118cfa9: sub r8, rsi
    r8 = v12659;

    // 0x18118cfb0: add rax, rdx
    rax = v12673;

    // 0x18118cfb3: sub r8, rdx
    r8 = v12689;

    // 0x18118cfba: add r8, rax
    r8 = v12701;

    // 0x18118cfd2: mov r15, qword ptr [rbp - 0x100]
    r15 = v9942;

    // 0x18118cfe4: mov rsi, r13
    rsi = v12301;

    // 0x18118cffd: add rax, rdx
    rax = v12746;

    // 0x18118d008: add rsi, rdi
    rsi = v12787;

    // 0x18118d015: imul rcx, rbx
    rcx = t337;

    // 0x18118d019: lea rdx, [rsi + rbx]
    rdx = v12552;

    // 0x18118d01d: add rcx, rsi
    rcx = v12801;

    // 0x18118d020: mov rsi, rdx
    rsi = v12805;

    // 0x18118d023: mov r14, qword ptr [rbp - 0x50]
    r14 = v12071;

    // 0x18118d027: imul rsi, r14
    rsi = t338;

    // 0x18118d02b: sub rcx, rsi
    rcx = t339;

    // 0x18118d02e: sub rdx, rsi
    rdx = t340;

    // 0x18118d031: add rsi, rax
    rsi = v12819;

    // 0x18118d038: sub rdx, rcx
    rdx = v12831;

    // 0x18118d03b: add rsi, rcx
    rsi = v12839;

    // 0x18118d03e: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v12089;

    // 0x18118d049: add rsi, rdx
    rsi = v12859;

    // 0x18118d061: mov r8, qword ptr [rbp - 0x88]
    r8 = v9686;

    // 0x18118d082: add rax, rdx
    rax = v12898;

    // 0x18118d08d: add r13, rdi
    r13 = v12926;

    // 0x18118d090: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9344;

    // 0x18118d0a5: imul rcx, rdx
    rcx = t341;

    // 0x18118d0a9: lea rdi, [rdx + r13]
    rdi = v12938;

    // 0x18118d0ad: add rcx, r13
    rcx = v12959;

    // 0x18118d0b0: mov rdx, r14
    rdx = v12817;

    // 0x18118d0b3: or rdx, r11
    rdx = v12973;

    // 0x18118d0ba: imul rdx, rdi
    rdx = t342;

    // 0x18118d0be: add rax, rdx
    rax = v12993;

    // 0x18118d0c1: sub rcx, rdx
    rcx = t343;

    // 0x18118d0c4: sub rdi, rdx
    rdi = t344;

    // 0x18118d0cb: add rax, rcx
    rax = v12997;

    // 0x18118d0ce: sub rdi, rcx
    rdi = v13013;

    // 0x18118d0d5: add rdi, rax
    rdi = v13025;

    // 0x18118d0df: mov rax, qword ptr [rbp - 0xb8]
    rax = v7691;

    // 0x18118d0ee: mov rax, qword ptr [rbp - 0x70]
    rax = v10601;

    // 0x18118d103: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9357;

    // 0x18118d10a: sub rax, rcx
    rax = t345;

    // 0x18118d10d: imul rax, r12
    rax = v13100;

    // 0x18118d111: sub rdx, rcx
    rdx = t345;

    // 0x18118d114: sub rdx, rax
    rdx = t346;

    // 0x18118d11b: add rdx, rax
    rdx = v13108;

    // 0x18118d11e: add rcx, rdx
    rcx = t347;

    // 0x18118d121: neg rdx
    rdx = t348;

    // 0x18118d128: add rdx, rcx
    rdx = v13140;

    // 0x18118d132: mov rcx, qword ptr [rbp - 0x150]
    rcx = v9558;

    // 0x18118d13e: mov rdx, qword ptr [rbp - 0x188]
    rdx = v9430;

    // 0x18118d15b: add r11, rax
    r11 = v13192;

    // 0x18118d178: add r11, rcx
    r11 = v13255;

    // 0x18118d17b: mov rdx, qword ptr [rbp - 0x158]
    rdx = v9622;

    // 0x18118d187: mov rsi, qword ptr [rbp - 0x190]
    rsi = v9494;

    // 0x18118d1a2: add rdi, rcx
    rdi = v13287;

    // 0x18118d1a5: mov rcx, rdx
    rcx = v13274;

    // 0x18118d1bd: add rdi, rcx
    rdi = v13350;

    // 0x18118d1c0: mov r10, rdi
    r10 = v13361;

    // 0x18118d1c9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10006;

    // 0x18118d1d1: mov rdx, rdi
    rdx = v13380;

    // 0x18118d1e5: add rdi, rcx
    rdi = v13382;

    // 0x18118d1ec: add rdi, rdx
    rdi = v13413;

    // 0x18118d1ef: mov rbx, rdi
    rbx = v13432;

    // 0x18118d1f2: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v10198;

    // 0x18118d1f9: mov rcx, rsi
    rcx = v13442;

    // 0x18118d1ff: mov rdi, qword ptr [rbp - 0x128]
    rdi = v10262;

    // 0x18118d206: mov rdx, rdi
    rdx = v13453;

    // 0x18118d217: mov rcx, rdi
    rcx = v13453;

    // 0x18118d225: add r9, rcx
    r9 = v13490;

    // 0x18118d22c: add r9, rdx
    r9 = v13464;

    // 0x18118d22f: mov r12, r9
    r12 = v13509;

    // 0x18118d232: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v10070;

    // 0x18118d239: mov rcx, rsi
    rcx = v13519;

    // 0x18118d23f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10134;

    // 0x18118d243: mov rdx, rdi
    rdx = v13530;

    // 0x18118d25d: add rdi, rcx
    rdi = v13554;

    // 0x18118d264: add rdi, rdx
    rdi = v13541;

    // 0x18118d267: mov r15, rdi
    r15 = v13584;

    // 0x18118d26a: mov rdi, r8
    rdi = v12896;

    // 0x18118d26d: mov rcx, r8
    rcx = v12896;

    // 0x18118d273: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9750;

    // 0x18118d291: add rdi, rdx
    rdi = v13616;

    // 0x18118d298: add rdi, rsi
    rdi = v13638;

    // 0x18118d29b: mov r8, rdi
    r8 = v13657;

    // 0x18118d29e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9814;

    // 0x18118d2a2: mov rcx, rsi
    rcx = v13667;

    // 0x18118d2a8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9878;

    // 0x18118d2c3: add rdx, rcx
    rdx = v13700;

    // 0x18118d2ca: add rdx, rax
    rdx = v13687;

    // 0x18118d2cd: mov rsi, r10
    rsi = v13369;

    // 0x18118d2d0: mov rdi, rbx
    rdi = v13440;

    // 0x18118d2f0: mov r10, rdx
    r10 = v13730;

    // 0x18118d30e: mov r13, rsi
    r13 = v13738;

    // 0x18118d348: mov rcx, rdi
    rcx = v13740;

    // 0x18118d380: mov rdi, r10
    rdi = v13787;

    // 0x18118d399: mov r12, r15
    r12 = v13592;

    // 0x18118d3c1: mov rcx, r12
    rcx = v14073;

    // 0x18118d3e7: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v10926;

    // 0x18118d3ee: mov r12, qword ptr [rbp - 0x130]
    r12 = v10888;

    // 0x18118d3f9: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v13742;

    // 0x18118d419: mov rbx, rdi
    rbx = v14035;

    // 0x18118d460: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14039;

    // 0x18118d469: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13923;

    // 0x18118d46d: mov r11, qword ptr [rbp - 0x98]
    r11 = v13988;

    // 0x18118d47e: mov r11, qword ptr [rbp - 0x90]
    r11 = v14157;

    // 0x18118d4a3: mov rax, rbx
    rax = v14219;

    // 0x18118d4b1: mov rax, qword ptr [rbp - 0x20]
    rax = v13740;

    // 0x18118d4c0: mov rax, qword ptr [rbp - 0x40]
    rax = v13517;

    // 0x18118d4cf: mov rax, qword ptr [rbp - 0x48]
    rax = v13738;

    // 0x18118d4de: mov rax, qword ptr [rbp - 0x38]
    rax = v13266;

    // 0x18118d4ed: mov rax, qword ptr [rbp - 0x28]
    rax = v14073;

    // 0x18118d4fc: mov rax, qword ptr [rbp - 0x88]
    rax = v13665;

    // 0x18118d564: mov rbx, qword ptr [rbp - 0x68]
    rbx = v14039;

    // 0x18118d5b2: mov r11, qword ptr [rbp - 0x200]
    r11 = v11293;

    // 0x18118d5c1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13923;

    // 0x18118d623: mov r9, qword ptr [rbp - 0x38]
    r9 = v14557;

    // 0x18118d62b: mov r8, qword ptr [rbp - 0x88]
    r8 = v14611;

    // 0x18118d639: mov r11, r8
    r11 = v15036;

    // 0x18118d63c: mov r8, qword ptr [rbp - 0x28]
    r8 = v14584;

    // 0x18118d67e: mov rdi, rcx
    rdi = v15138;

    // 0x18118d69b: add rax, rsi
    rax = v15149;

    // 0x18118d6a6: add rdi, rcx
    rdi = v15175;

    // 0x18118d6a9: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v7863;

    // 0x18118d6b0: add rsi, rdi
    rsi = v15191;

    // 0x18118d6c4: add rcx, rdi
    rcx = v15203;

    // 0x18118d6c7: mov rdx, rsi
    rdx = v15193;

    // 0x18118d6ca: mov r11, rsi
    r11 = v15193;

    // 0x18118d6cd: mov r12, qword ptr [rbp - 0x50]
    r12 = v12975;

    // 0x18118d6d1: imul rdx, r12
    rdx = t349;

    // 0x18118d6d5: sub rcx, rdx
    rcx = t350;

    // 0x18118d6e2: add rsi, rcx
    rsi = t351;

    // 0x18118d6e5: add rax, rdx
    rax = v15224;

    // 0x18118d6e8: sub r11, rdx
    r11 = t352;

    // 0x18118d6eb: mov r15, qword ptr [rbp - 0x10]
    r15 = v11906;

    // 0x18118d6f3: add rax, rsi
    rax = v15246;

    // 0x18118d6f6: sub r11, rsi
    r11 = v15254;

    // 0x18118d6f9: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v9152;

    // 0x18118d704: add r11, rax
    r11 = v15268;

    // 0x18118d70c: mov rdx, qword ptr [rbp - 0x208]
    rdx = v10326;

    // 0x18118d717: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v13230;

    // 0x18118d721: mov rcx, rdx
    rcx = v15300;

    // 0x18118d724: mov r9, qword ptr [rbp - 0xf0]
    r9 = v13198;

    // 0x18118d743: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v10535;

    // 0x18118d74c: mov rdx, qword ptr [rbp - 0x158]
    rdx = v13332;

    // 0x18118d762: mov rax, qword ptr [rbp - 0x150]
    rax = v13293;

    // 0x18118d7b5: mov r13, qword ptr [rbp - 0xc8]
    r13 = v7563;

    // 0x18118d7bc: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11983;

    // 0x18118d7c7: mov rdx, qword ptr [rbp - 0x140]
    rdx = v12138;

    // 0x18118d7d2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12191;

    // 0x18118d7dd: mov rdx, qword ptr [rbp - 0x138]
    rdx = v12161;

    // 0x18118d7e8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12938;

    // 0x18118d7f3: mov rdx, qword ptr [rbp - 0x148]
    rdx = v12473;

    // 0x18118d7fe: mov rdx, qword ptr [rbp - 0x110]
    rdx = v12721;

    // 0x18118d80c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12873;

    // 0x18118d81a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v13045;

    // 0x18118d828: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v13160;

    // 0x18118d83d: seta dl
    rdx = t353;

    // 0x18118d874: mov rdi, rax
    rdi = v15739;

    // 0x18118d877: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v12301;

    // 0x18118d894: add rcx, rsi
    rcx = v15750;

    // 0x18118d89f: add rdi, rax
    rdi = v15778;

    // 0x18118d8ac: mov rdx, qword ptr [rbp - 0x198]
    rdx = v8689;

    // 0x18118d8b3: imul rax, rdx
    rax = t354;

    // 0x18118d8b7: add rdx, rdi
    rdx = v15796;

    // 0x18118d8ba: add rax, rdi
    rax = v15798;

    // 0x18118d8bd: imul r12, rdx
    r12 = t355;

    // 0x18118d8c1: add rcx, r12
    rcx = v15818;

    // 0x18118d8c4: sub rax, r12
    rax = t356;

    // 0x18118d8c7: sub rdx, r12
    rdx = t357;

    // 0x18118d8ce: add rcx, rax
    rcx = v15822;

    // 0x18118d8d1: sub rdx, rax
    rdx = v15838;

    // 0x18118d8d8: mov r12, rbx
    r12 = v15284;

    // 0x18118d8db: add rdx, rcx
    rdx = v15850;

    // 0x18118d8f3: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v10070;

    // 0x18118d8fe: mov r15, qword ptr [rbp - 0x1b8]
    r15 = v10198;

    // 0x18118d905: mov rdx, r15
    rdx = v15901;

    // 0x18118d916: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v9251;

    // 0x18118d920: imul rsi, r9
    rsi = t358;

    // 0x18118d92e: imul rdi, r9
    rdi = t359;

    // 0x18118d93c: imul r8, r9
    r8 = t360;

    // 0x18118d956: add r11, rcx
    r11 = v15897;

    // 0x18118d95d: add r14, qword ptr [rbp - 0x1e8]
    r14 = v9383;

    // 0x18118d968: add r9, r14
    r9 = v15961;

    // 0x18118d96b: imul r9, qword ptr [rbp - 0x168]
    r9 = t361;

    // 0x18118d973: add r9, r11
    r9 = v15981;

    // 0x18118d98b: mov r11, r15
    r11 = v15901;

    // 0x18118d9a4: add r10, rcx
    r10 = v16010;

    // 0x18118d9af: add rdx, r11
    rdx = v16030;

    // 0x18118d9c4: mov r9, qword ptr [rbp - 0x248]
    r9 = v8003;

    // 0x18118d9cb: add r9, rdx
    r9 = v16038;

    // 0x18118d9ce: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v10926;

    // 0x18118d9d5: add r11, rdx
    r11 = v16062;

    // 0x18118d9d8: add rax, rdx
    rax = v16048;

    // 0x18118d9db: mov rcx, qword ptr [rbp - 0x160]
    rcx = v12067;

    // 0x18118d9e6: sub r11, rcx
    r11 = v16064;

    // 0x18118d9e9: imul r11, qword ptr [rbp - 0x18]
    r11 = v16086;

    // 0x18118d9ee: sub rax, rcx
    rax = v16072;

    // 0x18118d9f1: add rcx, r11
    rcx = v16094;

    // 0x18118da04: add r10, rcx
    r10 = v16106;

    // 0x18118da07: mov rax, r9
    rax = v16054;

    // 0x18118da0d: mov r11, qword ptr [rbp - 0x58]
    r11 = v9132;

    // 0x18118da15: add r10, rdx
    r10 = v16132;

    // 0x18118da18: sub rax, rdx
    rax = v16142;

    // 0x18118da23: add rax, r10
    rax = v16156;

    // 0x18118da2d: mov rax, qword ptr [rbp - 0xb8]
    rax = v7691;

    // 0x18118da38: mov rcx, rax
    rcx = v16204;

    // 0x18118da3b: mov r9, qword ptr [rbp - 0x238]
    r9 = v9396;

    // 0x18118da42: mov rax, r9
    rax = v16214;

    // 0x18118da45: and rax, 0xffffffffffffff00
    rax = t362;

    // 0x18118da4e: or rcx, rax
    rcx = t363;

    // 0x18118da5b: imul rax, rcx
    rax = t364;

    // 0x18118da69: imul rdx, rcx
    rdx = t365;

    // 0x18118da6d: add rdx, r9
    rdx = t366;

    // 0x18118da70: mov cl, byte ptr [rbp - 0x170]
    rcx = t367;

    // 0x18118da76: or cl, byte ptr [rbp - 2]
    rcx = t368;

    // 0x18118da7f: or rcx, r12
    rcx = v16265;

    // 0x18118da82: imul rcx, rdx
    rcx = v16246;

    // 0x18118da86: add rcx, rax
    rcx = t369;

    // 0x18118da90: mov r15, r13
    r15 = v15545;

    // 0x18118da93: mov rax, rbx
    rax = v15911;

    // 0x18118da96: mov r12, rbx
    r12 = v15911;

    // 0x18118da9c: mov rcx, rax
    rcx = v16308;

    // 0x18118da9f: sub rcx, rsi
    rcx = t370;

    // 0x18118daac: add rdx, rcx
    rdx = t371;

    // 0x18118daaf: mov r10, qword ptr [rbp - 0x240]
    r10 = v9411;

    // 0x18118dab9: add r9, rdx
    r9 = t372;

    // 0x18118dabc: add rdx, r10
    rdx = t373;

    // 0x18118dabf: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v8026;

    // 0x18118dac6: imul r9, rbx
    r9 = v16340;

    // 0x18118daca: sub rdx, r9
    rdx = t374;

    // 0x18118dacd: mov r14, qword ptr [rbp - 0xd0]
    r14 = v11499;

    // 0x18118dad4: imul rdx, r14
    rdx = t375;

    // 0x18118dad8: sub rcx, r9
    rcx = t376;

    // 0x18118dadb: sub rcx, rdx
    rcx = t377;

    // 0x18118dae8: add r10, rcx
    r10 = t378;

    // 0x18118daef: sub rcx, r10
    rcx = v16384;

    // 0x18118dafc: add r11, rcx
    r11 = t379;

    // 0x18118daff: add rsi, r12
    rsi = t380;

    // 0x18118db02: add rsi, r9
    rsi = t381;

    // 0x18118db05: add rsi, rdx
    rsi = t382;

    // 0x18118db08: add rsi, r10
    rsi = v16440;

    // 0x18118db15: add rcx, rsi
    rcx = t383;

    // 0x18118db18: mov r13, qword ptr [rbp - 0x10]
    r13 = v11906;

    // 0x18118db20: add rcx, r11
    rcx = v16458;

    // 0x18118db2a: mov r15, qword ptr [rbp - 0x210]
    r15 = v11331;

    // 0x18118db31: sub rax, r15
    rax = t384;

    // 0x18118db3e: add rcx, rax
    rcx = t385;

    // 0x18118db41: add rcx, qword ptr [rbp - 0x1c8]
    rcx = v16503;

    // 0x18118db48: mov rdx, rbx
    rdx = v16356;

    // 0x18118db4b: imul rcx, rbx
    rcx = v16511;

    // 0x18118db59: add rax, r8
    rax = t386;

    // 0x18118db5c: imul rax, rbx
    rax = v16527;

    // 0x18118db6a: imul rdx, rsi
    rdx = v16539;

    // 0x18118db6e: mov rbx, qword ptr [rbp - 0x228]
    rbx = v10438;

    // 0x18118db78: mov r11, r12
    r11 = v16306;

    // 0x18118db7b: mov r9, qword ptr [rbp - 0x178]
    r9 = v11710;

    // 0x18118db92: mov r10, r14
    r10 = v16370;

    // 0x18118db95: imul rbx, r14
    rbx = t387;

    // 0x18118db99: mov r9, qword ptr [rbp - 0x230]
    r9 = v10423;

    // 0x18118dba0: sub r9, rbx
    r9 = t388;

    // 0x18118dba3: add rsi, r9
    rsi = t389;

    // 0x18118dbab: sub r9, rsi
    r9 = v16585;

    // 0x18118dbae: mov r14, r9
    r14 = v16605;

    // 0x18118dbbb: add r9, r14
    r9 = t390;

    // 0x18118dbbe: add rbx, rdx
    rbx = t391;

    // 0x18118dbc1: add rbx, rsi
    rbx = v16625;

    // 0x18118dbce: add rbx, rdx
    rbx = t392;

    // 0x18118dbd5: add rbx, r9
    rbx = v16643;

    // 0x18118dbd8: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7563;

    // 0x18118dbe7: lea rdx, [r15 + rcx]
    rdx = t393;

    // 0x18118dbeb: mov r9, qword ptr [rbp - 0x180]
    r9 = v11564;

    // 0x18118dbf2: sub r9, rdx
    r9 = t394;

    // 0x18118dbff: add rsi, r9
    rsi = t395;

    // 0x18118dc02: imul rsi, r10
    rsi = t396;

    // 0x18118dc06: add rdx, rsi
    rdx = t397;

    // 0x18118dc13: sub r9, rdx
    r9 = t398;

    // 0x18118dc16: mov rdx, r11
    rdx = v16555;

    // 0x18118dc19: add r15, r11
    r15 = t399;

    // 0x18118dc1c: add r15, rcx
    r15 = t400;

    // 0x18118dc1f: add r15, rsi
    r15 = t401;

    // 0x18118dc2c: add rcx, r15
    rcx = t402;

    // 0x18118dc33: add rcx, r9
    rcx = v16748;

    // 0x18118dc3e: mov r11, qword ptr [rbp - 0x220]
    r11 = v9303;

    // 0x18118dc69: sub r8, rax
    r8 = t403;

    // 0x18118dc76: add rcx, r8
    rcx = t404;

    // 0x18118dc79: imul rcx, r10
    rcx = t405;

    // 0x18118dc7d: sub r8, rcx
    r8 = t406;

    // 0x18118dc8a: add rdx, r8
    rdx = t407;

    // 0x18118dc8d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v16853;

    // 0x18118dc92: sub r8, rdx
    r8 = t408;

    // 0x18118dc9f: add rsi, r8
    rsi = t409;

    // 0x18118dca7: sub r8, rsi
    r8 = v16865;

    // 0x18118dcb4: add r9, r8
    r9 = t410;

    // 0x18118dcbb: sub r8, r9
    r8 = v16887;

    // 0x18118dcc8: add r10, r8
    r10 = t411;

    // 0x18118dcd3: add rdi, r11
    rdi = t412;

    // 0x18118dcd6: add rdi, rax
    rdi = t413;

    // 0x18118dcd9: add rdi, rcx
    rdi = t414;

    // 0x18118dcdc: add rdi, rdx
    rdi = t415;

    // 0x18118dcdf: add rdi, rsi
    rdi = v16955;

    // 0x18118dce2: add rdi, r9
    rdi = v16963;

    // 0x18118dce5: add rdi, r10
    rdi = v16971;

    // 0x18118dcf2: add rax, rdi
    rax = t416;

    // 0x18118dcf5: add rax, qword ptr [rbp - 0xb0]
    rax = t417;

    // 0x18118dd03: pop rbp
    rbp = v7651;

    // 0x1803da202: mov rsp, r12
    rsp = v16663;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v15560;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15599;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15612;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15625;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15638;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15651;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15664;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15290;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15872;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15985;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16176;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v16283;

    // 0x18017cb56: mov r14, r9
    r14 = v17059;

    // 0x18017cb59: mov rsi, r8
    rsi = v17037;

    // 0x18017cb64: mov r8, rcx
    r8 = v17045;

    // 0x18017cb71: mov rdx, rcx
    rdx = v17045;

    // 0x18017cb74: imul rdx, rax
    rdx = t418;

    // 0x18017cb78: mov rdi, rdx
    rdi = v17367;

    // 0x18017cb7b: shr rdi, 0x20
    rdi = t419;

    // 0x18017cb7f: mov rcx, rdx
    rcx = v17367;

    // 0x18017cb82: shr rcx, 0x3c
    rcx = t420;

    // 0x18017cb86: shr rdi, cl
    rdi = t421;

    // 0x18017cb89: xor rdi, rdx
    rdi = t422;

    // 0x18017cb8c: imul rdi, rax
    rdi = t423;

    // 0x18017cb98: xor rdi, r8
    rdi = t424;

    // 0x18017cb9b: lea rbx, [rsp + 0x268]
    rbx = 0x7fff001fece8;

    // 0x18017cbad: imul rax, rdi
    rax = t425;

    // 0x18017cbbb: xor r8, rax
    r8 = t426;

    // 0x18017cbc6: mov rcx, rbx
    rcx = v17425;

    // 0x18017cbcb: call 0x1802925d0
    rsp = 0x7fff001fea78;

    // 0x1802925d0: mov rax, rcx
    rax = v17453;

    // 0x1802925d3: mov r9, rcx
    r9 = v17453;

    // 0x1802925d6: lea r10, [rip - 0x2925dd]
    r10 = 0x180000000;

    // 0x1802925ea: imul r11, rdx
    r11 = 0x0;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = 0x0;

    // 0x180292896: mov r9, rcx
    r9 = v17453;

    // 0x18029289d: sub r9, 0x10
    r9 = 0xfffffffffffffff8;

    // 0x1802928a4: sub rdx, r9
    rdx = 0x8;

    // 0x1802928a7: add r8, r9
    r8 = t427;

    // 0x1802928ee: sub r8, 0x80
    r8 = t428;
    r8 = t429;
    r8 = t430;
    r8 = t431;
    r8 = t432;
    r8 = t433;
    r8 = t434;
    r8 = t435;
    r8 = t436;
    r8 = t437;
    r8 = t438;
    r8 = t439;
    r8 = t440;
    r8 = t441;
    r8 = t442;
    r8 = t443;
    r8 = t444;
    r8 = t445;
    r8 = t446;
    r8 = t447;
    r8 = t448;
    r8 = t449;
    r8 = t450;
    r8 = t451;
    r8 = t452;
    r8 = t453;
    r8 = t454;
    r8 = t455;
    r8 = t456;
    r8 = t457;
    r8 = t458;
    r8 = t459;
    r8 = t460;
    r8 = t461;
    r8 = t462;
    r8 = t463;
    r8 = t464;
    r8 = t465;
    r8 = t466;
    r8 = t467;
    r8 = t468;
    r8 = t469;
    r8 = t470;
    r8 = t471;
    r8 = t472;
    r8 = t473;
    r8 = t474;
    r8 = t475;
    r8 = t476;
    r8 = t477;
    r8 = t478;
    r8 = t479;
    r8 = t480;
    r8 = t481;
    r8 = t482;
    r8 = t483;
    r8 = t484;
    r8 = t485;
    r8 = t486;
    r8 = t487;
    r8 = t488;
    r8 = t489;
    r8 = t490;
    r8 = t491;
    r8 = t492;
    r8 = t493;
    r8 = t494;
    r8 = t495;
    r8 = t496;
    r8 = t497;
    r8 = t498;
    r8 = t499;
    r8 = t500;
    r8 = t501;
    r8 = t502;
    r8 = t503;
    r8 = t504;
    r8 = t505;
    r8 = t506;
    r8 = t507;
    r8 = t508;
    r8 = t509;
    r8 = t510;
    r8 = t511;
    r8 = t512;
    r8 = t513;
    r8 = t514;
    r8 = t515;

    // 0x1802928e7: add rcx, 0x80
    rcx = 0x7fff00201970;

    // 0x1802928ee: sub r8, 0x80
    r8 = t516;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t517;
    *(uint8_t*)0x7fff001fee4e = t518;
    *(uint8_t*)0x7fff001fee4d = t519;
    *(uint8_t*)0x7fff001fee4c = t520;
    *(uint8_t*)0x7fff001fee4b = t521;
    *(uint8_t*)0x7fff001fee4a = t522;
    *(uint8_t*)0x7fff001fee49 = t523;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t524;
    *(uint8_t*)0x7fff001fee7e = t525;
    *(uint8_t*)0x7fff001fee7d = t526;
    *(uint8_t*)0x7fff001fee7c = t527;
    *(uint8_t*)0x7fff001fee7b = t528;
    *(uint8_t*)0x7fff001fee7a = t529;
    *(uint8_t*)0x7fff001fee79 = t530;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t538;
    *(uint8_t*)0x7fff001feebe = t539;
    *(uint8_t*)0x7fff001feebd = t540;
    *(uint8_t*)0x7fff001feebc = t541;
    *(uint8_t*)0x7fff001feebb = t542;
    *(uint8_t*)0x7fff001feeba = t543;
    *(uint8_t*)0x7fff001feeb9 = t544;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t545;
    *(uint8_t*)0x7fff001feec6 = t546;
    *(uint8_t*)0x7fff001feec5 = t547;
    *(uint8_t*)0x7fff001feec4 = t548;
    *(uint8_t*)0x7fff001feec3 = t549;
    *(uint8_t*)0x7fff001feec2 = t550;
    *(uint8_t*)0x7fff001feec1 = t551;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t552;
    *(uint8_t*)0x7fff001feee6 = t553;
    *(uint8_t*)0x7fff001feee5 = t554;
    *(uint8_t*)0x7fff001feee4 = t555;
    *(uint8_t*)0x7fff001feee3 = t556;
    *(uint8_t*)0x7fff001feee2 = t557;
    *(uint8_t*)0x7fff001feee1 = t558;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t559;
    *(uint8_t*)0x7fff001feefe = t560;
    *(uint8_t*)0x7fff001feefd = t561;
    *(uint8_t*)0x7fff001feefc = t562;
    *(uint8_t*)0x7fff001feefb = t563;
    *(uint8_t*)0x7fff001feefa = t564;
    *(uint8_t*)0x7fff001feef9 = t565;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t566;
    *(uint8_t*)0x7fff001fef0e = t567;
    *(uint8_t*)0x7fff001fef0d = t568;
    *(uint8_t*)0x7fff001fef0c = t569;
    *(uint8_t*)0x7fff001fef0b = t570;
    *(uint8_t*)0x7fff001fef0a = t571;
    *(uint8_t*)0x7fff001fef09 = t572;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t573;
    *(uint8_t*)0x7fff001fef36 = t574;
    *(uint8_t*)0x7fff001fef35 = t575;
    *(uint8_t*)0x7fff001fef34 = t576;
    *(uint8_t*)0x7fff001fef33 = t577;
    *(uint8_t*)0x7fff001fef32 = t578;
    *(uint8_t*)0x7fff001fef31 = t579;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t580;
    *(uint8_t*)0x7fff001fef66 = t581;
    *(uint8_t*)0x7fff001fef65 = t582;
    *(uint8_t*)0x7fff001fef64 = t583;
    *(uint8_t*)0x7fff001fef63 = t584;
    *(uint8_t*)0x7fff001fef62 = t585;
    *(uint8_t*)0x7fff001fef61 = t586;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t587;
    *(uint8_t*)0x7fff001fef7e = t588;
    *(uint8_t*)0x7fff001fef7d = t589;
    *(uint8_t*)0x7fff001fef7c = t590;
    *(uint8_t*)0x7fff001fef7b = t591;
    *(uint8_t*)0x7fff001fef7a = t592;
    *(uint8_t*)0x7fff001fef79 = t593;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t594;
    *(uint8_t*)0x7fff001fefbe = t595;
    *(uint8_t*)0x7fff001fefbd = t596;
    *(uint8_t*)0x7fff001fefbc = t597;
    *(uint8_t*)0x7fff001fefbb = t598;
    *(uint8_t*)0x7fff001fefba = t599;
    *(uint8_t*)0x7fff001fefb9 = t600;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d565e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18161cdc9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18161cdd4: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x73f9ac55dc9c1ff8bf584d8caeb1bcc1;

    // 0x18161cdea: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1805ad791: push rbp
    *(uint8_t*)0x7fff001fee37 = t594;
    *(uint8_t*)0x7fff001fee36 = t595;
    *(uint8_t*)0x7fff001fee35 = t596;
    *(uint8_t*)0x7fff001fee34 = t597;
    *(uint8_t*)0x7fff001fee33 = t598;
    *(uint8_t*)0x7fff001fee32 = t599;
    *(uint8_t*)0x7fff001fee31 = t600;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ad7a9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t601;
    *(uint8_t*)0x7fff001fee26 = t602;
    *(uint8_t*)0x7fff001fee25 = t603;
    *(uint8_t*)0x7fff001fee24 = t604;
    *(uint8_t*)0x7fff001fee23 = t605;
    *(uint8_t*)0x7fff001fee22 = t606;
    *(uint8_t*)0x7fff001fee21 = t607;
    *(uint64_t*)0x7fff001fee20 = v2815;

    // 0x1805ad7ce: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfafbe3d2af9d3466;

    // 0x1805ad7d4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2859;

    // 0x1805ad7dc: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2872;

    // 0x1805ad7ec: cmp r13, rax
    *(bytes<0>*)<sym> = 0x72074a7ab86ef81a;

    // 0x1805ad7f2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2904;

    // 0x1805ad802: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe39ccc8b8b5a907b;

    // 0x1805ad808: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2934;

    // 0x1805ad891: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2951;

    // 0x1805ad8f7: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v3164;

    // 0x1805ad915: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4e59870d6a3ed77e;

    // 0x1805ad91c: mov dword ptr [rbp - 0x44], esi
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1805ad932: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x99b138249ddb7198;

    // 0x1805ad939: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3325;

    // 0x1805ad94d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa7b6234a839a47c2;

    // 0x1805ad954: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3357;

    // 0x1805ad9a1: mov ecx, edx
    *(bytes<0>*)<sym> = t608;

    // 0x1805ad9b3: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1805ad9d6: mov ecx, r15d
    *(bytes<0>*)<sym> = t609;

    // 0x1805ad9f4: cmp rbx, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x1805ad9fb: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t611;
    *(uint8_t*)0x7fff001fee2e = t611;

    // 0x1805ada09: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t612;
    *(uint8_t*)0x7fff001fed3e = t613;
    *(uint8_t*)0x7fff001fed3d = t614;
    *(uint8_t*)0x7fff001fed3c = t615;
    *(uint8_t*)0x7fff001fed3b = t616;
    *(uint8_t*)0x7fff001fed3a = t617;
    *(uint8_t*)0x7fff001fed39 = t618;
    *(uint64_t*)0x7fff001fed38 = v3380;

    // 0x1805ada34: mov ecx, edx
    *(bytes<0>*)<sym> = t619;

    // 0x1805ada43: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t620;
    *(uint8_t*)0x7fff001fed36 = t621;
    *(uint8_t*)0x7fff001fed35 = t622;
    *(uint8_t*)0x7fff001fed34 = t623;
    *(uint8_t*)0x7fff001fed33 = t624;
    *(uint8_t*)0x7fff001fed32 = t625;
    *(uint8_t*)0x7fff001fed31 = t626;
    *(uint64_t*)0x7fff001fed30 = v3535;

    // 0x1805ada56: cmp r15, rcx
    *(bytes<0>*)<sym> = t627;

    // 0x1805ada5d: mov dword ptr [rbp - 0xa4], esi
    *(uint8_t*)0x7fff001fed8c = t628;
    *(uint32_t*)0x7fff001fed8c = t629;

    // 0x1805ada89: mov ecx, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1805adaa2: cmp r15, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x1805adaaf: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3760;

    // 0x1805adabf: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1805adadc: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3825;

    // 0x1805adaf1: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3859;

    // 0x1805adb29: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3907;

    // 0x1805adb3d: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3930;

    // 0x1805adb4f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3951;

    // 0x1805adb5b: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3966;

    // 0x1805adb66: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t632;
    *(uint8_t*)0x7fff001fed2e = t633;
    *(uint8_t*)0x7fff001fed2d = t634;
    *(uint8_t*)0x7fff001fed2c = t635;
    *(uint8_t*)0x7fff001fed2b = t636;
    *(uint8_t*)0x7fff001fed2a = t637;
    *(uint8_t*)0x7fff001fed29 = t638;
    *(uint64_t*)0x7fff001fed28 = v3979;

    // 0x1805adb71: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3992;

    // 0x1805adb7c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t639;
    *(uint8_t*)0x7fff001fed06 = t640;
    *(uint8_t*)0x7fff001fed05 = t641;
    *(uint8_t*)0x7fff001fed04 = t642;
    *(uint8_t*)0x7fff001fed03 = t643;
    *(uint8_t*)0x7fff001fed02 = t644;
    *(uint8_t*)0x7fff001fed01 = t645;
    *(uint64_t*)0x7fff001fed00 = v4005;

    // 0x1805adb8a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t646;
    *(uint8_t*)0x7fff001fecee = t647;
    *(uint8_t*)0x7fff001feced = t648;
    *(uint8_t*)0x7fff001fecec = t649;
    *(uint8_t*)0x7fff001feceb = t650;
    *(uint8_t*)0x7fff001fecea = t651;
    *(uint8_t*)0x7fff001fece9 = t652;
    *(uint64_t*)0x7fff001fece8 = v4018;

    // 0x1805adb98: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v4031;

    // 0x1805adba6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t653;
    *(uint8_t*)0x7fff001fee0e = t654;
    *(uint8_t*)0x7fff001fee0d = t655;
    *(uint8_t*)0x7fff001fee0c = t656;
    *(uint8_t*)0x7fff001fee0b = t657;
    *(uint8_t*)0x7fff001fee0a = t658;
    *(uint8_t*)0x7fff001fee09 = t659;
    *(uint64_t*)0x7fff001fee08 = v4044;

    // 0x1805adbb1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t660;
    *(uint8_t*)0x7fff001fede6 = t661;
    *(uint8_t*)0x7fff001fede5 = t662;
    *(uint8_t*)0x7fff001fede4 = t663;
    *(uint8_t*)0x7fff001fede3 = t664;
    *(uint8_t*)0x7fff001fede2 = t665;
    *(uint8_t*)0x7fff001fede1 = t666;
    *(uint64_t*)0x7fff001fede0 = v4057;

    // 0x1805adbbc: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4070;

    // 0x1805adbca: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4083;

    // 0x1805adbd8: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v4096;

    // 0x1805adbe6: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v4109;

    // 0x1805adbf4: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v4122;

    // 0x1805adc02: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4135;

    // 0x1805adc14: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4150;

    // 0x1805adc26: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v4167;

    // 0x1805adc31: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4180;

    // 0x1805adc56: cmp r8, 0x34
    *(bytes<0>*)<sym> = t667;

    // 0x1805adc5a: mov r9d, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x1805adc5d: adc r9d, 0
    *(bytes<0>*)<sym> = t669;

    // 0x1805adc88: cmp rax, rsi
    *(bytes<0>*)<sym> = t670;

    // 0x1805adc8b: adc ecx, 0
    *(bytes<0>*)<sym> = t671;

    // 0x1805adccf: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v4395;

    // 0x1805add24: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3773;

    // 0x1805adda1: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v4487;

    // 0x1805addff: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v4762;

    // 0x1805ade4e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ade5e: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4874;

    // 0x1805adea7: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t672;
    *(uint8_t*)0x7fff001fedc6 = t673;
    *(uint8_t*)0x7fff001fedc5 = t674;
    *(uint8_t*)0x7fff001fedc4 = t675;
    *(uint8_t*)0x7fff001fedc3 = t676;
    *(uint8_t*)0x7fff001fedc2 = t677;
    *(uint8_t*)0x7fff001fedc1 = t678;
    *(uint64_t*)0x7fff001fedc0 = v4946;

    // 0x1805adec8: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe39ccc8b8b5a907c;

    // 0x1805aded2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5004;

    // 0x1805adee7: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5032;

    // 0x1805adf2b: mov ecx, r10d
    *(bytes<0>*)<sym> = t679;

    // 0x1805adf5d: mov ecx, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x1805adf9f: mov ecx, r10d
    *(bytes<0>*)<sym> = t681;

    // 0x1805adfd2: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4961;

    // 0x1805adfe3: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5326;

    // 0x1805ae006: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5360;

    // 0x1805ae036: mov ecx, r11d
    *(bytes<0>*)<sym> = t682;

    // 0x1805ae058: cmp r13, rcx
    *(bytes<0>*)<sym> = t683;

    // 0x1805ae081: mov ecx, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x1805ae096: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5534;

    // 0x1805ae0aa: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t685;
    *(uint8_t*)0x7fff001fedc6 = t686;
    *(uint8_t*)0x7fff001fedc5 = t687;
    *(uint8_t*)0x7fff001fedc4 = t688;
    *(uint8_t*)0x7fff001fedc3 = t689;
    *(uint8_t*)0x7fff001fedc2 = t690;
    *(uint8_t*)0x7fff001fedc1 = t691;
    *(uint64_t*)0x7fff001fedc0 = v5558;

    // 0x1805ae0b8: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v5582;

    // 0x1805ae0f9: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5657;

    // 0x1805ae138: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5738;

    // 0x1805ae162: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5793;

    // 0x1805ae181: mov ecx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t629;

    // 0x1805ae1c4: mov ecx, edx
    *(bytes<0>*)<sym> = t692;

    // 0x1805ae1e1: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t693;
    *(uint8_t*)0x7fff001fedbe = t694;
    *(uint8_t*)0x7fff001fedbd = t695;
    *(uint8_t*)0x7fff001fedbc = t696;
    *(uint8_t*)0x7fff001fedbb = t697;
    *(uint8_t*)0x7fff001fedba = t698;
    *(uint8_t*)0x7fff001fedb9 = t699;
    *(uint64_t*)0x7fff001fedb8 = v5934;

    // 0x1805ae1f9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5976;

    // 0x1805ae232: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5916;

    // 0x1805ae23f: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v6080;

    // 0x1805ae2ab: mov qword ptr [r9], r10
    *(uint64_t*)0x7fff001fee40 = v6088;

    // 0x1805ae2ae: mov qword ptr [r9 + 0x20], rcx
    *(uint64_t*)0x7fff001fee60 = v6176;

    // 0x1805ae2b2: mov qword ptr [r9 + 0x18], rax
    *(uint64_t*)0x7fff001fee58 = v6168;

    // 0x1805ae35e: mov qword ptr [r9 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t700;
    *(uint8_t*)0x7fff001fee7e = t701;
    *(uint8_t*)0x7fff001fee7d = t702;
    *(uint8_t*)0x7fff001fee7c = t703;
    *(uint8_t*)0x7fff001fee7b = t704;
    *(uint8_t*)0x7fff001fee7a = t705;
    *(uint8_t*)0x7fff001fee79 = t706;
    *(uint64_t*)0x7fff001fee78 = v6363;

    // 0x1805ae37a: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t707;
    *(uint8_t*)0x7fff001feebe = t708;
    *(uint8_t*)0x7fff001feebd = t709;
    *(uint8_t*)0x7fff001feebc = t710;
    *(uint8_t*)0x7fff001feebb = t711;
    *(uint8_t*)0x7fff001feeba = t712;
    *(uint8_t*)0x7fff001feeb9 = t713;
    *(uint64_t*)0x7fff001feeb8 = v6398;

    // 0x1805ae3af: mov qword ptr [r9 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t714;
    *(uint8_t*)0x7fff001feec6 = t715;
    *(uint8_t*)0x7fff001feec5 = t716;
    *(uint8_t*)0x7fff001feec4 = t717;
    *(uint8_t*)0x7fff001feec3 = t718;
    *(uint8_t*)0x7fff001feec2 = t719;
    *(uint8_t*)0x7fff001feec1 = t720;
    *(uint64_t*)0x7fff001feec0 = v6443;

    // 0x1805ae3dc: mov qword ptr [r9 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v6485;

    // 0x1805ae420: mov qword ptr [r9 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v6472;

    // 0x1805ae439: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6585;

    // 0x1805ae521: mov qword ptr [r9 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v6524;

    // 0x1805ae549: mov qword ptr [r9 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6661;

    // 0x1805ae576: mov qword ptr [r9 + 0x180], r13
    *(uint64_t*)0x7fff001fefc0 = v6653;

    // 0x1805ae57d: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6962;

    // 0x1805ae584: mov qword ptr [r9 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6972;

    // 0x1805ae5d2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7051;

    // 0x1805ae601: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7090;

    // 0x1805ae67e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7074;

    // 0x1805ae746: mov qword ptr [r8 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7472;

    // 0x1805ae77f: mov qword ptr [r8 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v7533;

    // 0x18118be2a: push rbp
    *(uint8_t*)0x7fff001fee37 = t721;
    *(uint8_t*)0x7fff001fee36 = t722;
    *(uint8_t*)0x7fff001fee35 = t723;
    *(uint8_t*)0x7fff001fee34 = t724;
    *(uint8_t*)0x7fff001fee33 = t725;
    *(uint8_t*)0x7fff001fee32 = t726;
    *(uint8_t*)0x7fff001fee31 = t727;
    *(uint64_t*)0x7fff001fee30 = v7651;

    // 0x18118be35: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v7563;

    // 0x18118be68: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7f3cc5fafb763f3a;

    // 0x18118be8f: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v7721;

    // 0x18118be99: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7776;

    // 0x18118bea9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x10881fd3294cb236;

    // 0x18118beaf: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7812;

    // 0x18118bebf: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf9cc43b09ec8340e;

    // 0x18118bec5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7842;

    // 0x18118bf0e: mov ecx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x18118bf40: mov ecx, eax
    *(bytes<0>*)<sym> = t729;

    // 0x18118bf53: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v8003;

    // 0x18118bf70: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8026;

    // 0x18118bf87: cmp rdx, rax
    *(bytes<0>*)<sym> = t730;

    // 0x18118bf98: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t731;
    *(uint8_t*)0x7fff001fec56 = t732;
    *(uint8_t*)0x7fff001fec55 = t733;
    *(uint8_t*)0x7fff001fec54 = t734;
    *(uint8_t*)0x7fff001fec53 = t735;
    *(uint8_t*)0x7fff001fec52 = t736;
    *(uint8_t*)0x7fff001fec51 = t737;
    *(uint64_t*)0x7fff001fec50 = v7863;

    // 0x18118bfc9: mov ecx, eax
    *(bytes<0>*)<sym> = t738;

    // 0x18118bfd5: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t739;
    *(uint8_t*)0x7fff001fed8e = t740;
    *(uint8_t*)0x7fff001fed8d = t741;
    *(uint8_t*)0x7fff001fed8c = t742;
    *(uint8_t*)0x7fff001fed8b = t743;
    *(uint8_t*)0x7fff001fed8a = t744;
    *(uint8_t*)0x7fff001fed89 = t745;
    *(uint64_t*)0x7fff001fed88 = v8051;

    // 0x18118bfeb: cmp r9, rax
    *(bytes<0>*)<sym> = t746;

    // 0x18118bff1: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = t747;

    // 0x18118c01a: mov ecx, eax
    *(bytes<0>*)<sym> = t748;

    // 0x18118c035: cmp r9, rax
    *(bytes<0>*)<sym> = t749;

    // 0x18118c03b: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8270;

    // 0x18118c0d8: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v8374;

    // 0x18118c10e: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0xf2;
    *(uint8_t*)0x7fff001fecc6 = 0x7f;
    *(uint8_t*)0x7fff001fecc5 = 0x30;
    *(uint8_t*)0x7fff001fecc4 = 0xc5;
    *(uint8_t*)0x7fff001fecc3 = 0xa8;
    *(uint8_t*)0x7fff001fecc2 = 0x67;
    *(uint8_t*)0x7fff001fecc1 = 0xfa;
    *(uint64_t*)0x7fff001fecc0 = v8429;

    // 0x18118c128: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8552;

    // 0x18118c17b: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v8656;

    // 0x18118c185: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8674;

    // 0x18118c1ce: mov ecx, eax
    *(bytes<0>*)<sym> = t750;

    // 0x18118c1fb: mov ecx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x18118c228: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t752;
    *(uint8_t*)0x7fff001fec9e = t753;
    *(uint8_t*)0x7fff001fec9d = t754;
    *(uint8_t*)0x7fff001fec9c = t755;
    *(uint8_t*)0x7fff001fec9b = t756;
    *(uint8_t*)0x7fff001fec9a = t757;
    *(uint8_t*)0x7fff001fec99 = t758;
    *(uint64_t*)0x7fff001fec98 = v8689;

    // 0x18118c254: mov ecx, eax
    *(bytes<0>*)<sym> = t759;

    // 0x18118c260: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t760;
    *(uint8_t*)0x7fff001fecd6 = t761;
    *(uint8_t*)0x7fff001fecd5 = t762;
    *(uint8_t*)0x7fff001fecd4 = t763;
    *(uint8_t*)0x7fff001fecd3 = t764;
    *(uint8_t*)0x7fff001fecd2 = t765;
    *(uint8_t*)0x7fff001fecd1 = t766;
    *(uint64_t*)0x7fff001fecd0 = v8837;

    // 0x18118c29f: mov ecx, eax
    *(bytes<0>*)<sym> = t767;

    // 0x18118c2c0: cmp r14, rax
    *(bytes<0>*)<sym> = t768;

    // 0x18118c2ec: movzx eax, al
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x18118c2ef: and eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t771;

    // 0x18118c2f2: or eax, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x18118c2fe: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9132;

    // 0x18118c307: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v9152;

    // 0x18118c340: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t773;
    *(uint8_t*)0x7fff001fed5e = t774;
    *(uint8_t*)0x7fff001fed5d = t775;
    *(uint8_t*)0x7fff001fed5c = t776;
    *(uint8_t*)0x7fff001fed5b = t777;
    *(uint8_t*)0x7fff001fed5a = t778;
    *(uint8_t*)0x7fff001fed59 = t779;
    *(uint64_t*)0x7fff001fed58 = v9209;

    // 0x18118c354: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t780;
    *(uint8_t*)0x7fff001fed16 = t781;
    *(uint8_t*)0x7fff001fed15 = t782;
    *(uint8_t*)0x7fff001fed14 = t783;
    *(uint8_t*)0x7fff001fed13 = t784;
    *(uint8_t*)0x7fff001fed12 = t785;
    *(uint8_t*)0x7fff001fed11 = t786;
    *(uint64_t*)0x7fff001fed10 = v9230;

    // 0x18118c365: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x68;
    *(uint8_t*)0x7fff001fec5e = 0x31;
    *(uint8_t*)0x7fff001fec5d = 0x5c;
    *(uint8_t*)0x7fff001fec5c = 0x2;
    *(uint8_t*)0x7fff001fec5b = 0xb5;
    *(uint8_t*)0x7fff001fec5a = 0x4a;
    *(uint8_t*)0x7fff001fec59 = 0x7f;
    *(uint64_t*)0x7fff001fec58 = v9251;

    // 0x18118c370: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t787;
    *(uint8_t*)0x7fff001fed4e = t788;
    *(uint8_t*)0x7fff001fed4d = t789;
    *(uint8_t*)0x7fff001fed4c = t790;
    *(uint8_t*)0x7fff001fed4b = t791;
    *(uint8_t*)0x7fff001fed4a = t792;
    *(uint8_t*)0x7fff001fed49 = t793;
    *(uint64_t*)0x7fff001fed48 = v9264;

    // 0x18118c37b: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v9277;

    // 0x18118c386: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t794;
    *(uint8_t*)0x7fff001fed3e = t795;
    *(uint8_t*)0x7fff001fed3d = t796;
    *(uint8_t*)0x7fff001fed3c = t797;
    *(uint8_t*)0x7fff001fed3b = t798;
    *(uint8_t*)0x7fff001fed3a = t799;
    *(uint8_t*)0x7fff001fed39 = t800;
    *(uint64_t*)0x7fff001fed38 = v9290;

    // 0x18118c395: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t801;
    *(uint8_t*)0x7fff001fed2e = t802;
    *(uint8_t*)0x7fff001fed2d = t803;
    *(uint8_t*)0x7fff001fed2c = t804;
    *(uint8_t*)0x7fff001fed2b = t805;
    *(uint8_t*)0x7fff001fed2a = t806;
    *(uint8_t*)0x7fff001fed29 = t807;
    *(uint64_t*)0x7fff001fed28 = v9305;

    // 0x18118c3a3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t808;
    *(uint8_t*)0x7fff001fedce = t809;
    *(uint8_t*)0x7fff001fedcd = t810;
    *(uint8_t*)0x7fff001fedcc = t811;
    *(uint8_t*)0x7fff001fedcb = t812;
    *(uint8_t*)0x7fff001fedca = t813;
    *(uint8_t*)0x7fff001fedc9 = t814;
    *(uint64_t*)0x7fff001fedc8 = v9318;

    // 0x18118c3ae: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t815;
    *(uint8_t*)0x7fff001fed1e = t816;
    *(uint8_t*)0x7fff001fed1d = t817;
    *(uint8_t*)0x7fff001fed1c = t818;
    *(uint8_t*)0x7fff001fed1b = t819;
    *(uint8_t*)0x7fff001fed1a = t820;
    *(uint8_t*)0x7fff001fed19 = t821;
    *(uint64_t*)0x7fff001fed18 = v9331;

    // 0x18118c3bc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t822;
    *(uint8_t*)0x7fff001fedee = t823;
    *(uint8_t*)0x7fff001feded = t824;
    *(uint8_t*)0x7fff001fedec = t825;
    *(uint8_t*)0x7fff001fedeb = t826;
    *(uint8_t*)0x7fff001fedea = t827;
    *(uint8_t*)0x7fff001fede9 = t828;
    *(uint64_t*)0x7fff001fede8 = v9344;

    // 0x18118c3c7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t829;
    *(uint8_t*)0x7fff001feda6 = t830;
    *(uint8_t*)0x7fff001feda5 = t831;
    *(uint8_t*)0x7fff001feda4 = t832;
    *(uint8_t*)0x7fff001feda3 = t833;
    *(uint8_t*)0x7fff001feda2 = t834;
    *(uint8_t*)0x7fff001feda1 = t835;
    *(uint64_t*)0x7fff001feda0 = v9357;

    // 0x18118c3d5: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v9370;

    // 0x18118c3e3: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t836;
    *(uint8_t*)0x7fff001fec4e = t837;
    *(uint8_t*)0x7fff001fec4d = t838;
    *(uint8_t*)0x7fff001fec4c = t839;
    *(uint8_t*)0x7fff001fec4b = t840;
    *(uint8_t*)0x7fff001fec4a = t841;
    *(uint8_t*)0x7fff001fec49 = t842;
    *(uint64_t*)0x7fff001fec48 = v9383;

    // 0x18118c3f1: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t843;
    *(uint8_t*)0x7fff001febfe = t844;
    *(uint8_t*)0x7fff001febfd = t845;
    *(uint8_t*)0x7fff001febfc = t846;
    *(uint8_t*)0x7fff001febfb = t847;
    *(uint8_t*)0x7fff001febfa = t848;
    *(uint8_t*)0x7fff001febf9 = t849;
    *(uint64_t*)0x7fff001febf8 = v9396;

    // 0x18118c403: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x76;
    *(uint8_t*)0x7fff001febf6 = 0x47;
    *(uint8_t*)0x7fff001febf5 = 0x13;
    *(uint8_t*)0x7fff001febf4 = 0x7b;
    *(uint8_t*)0x7fff001febf3 = 0xd5;
    *(uint8_t*)0x7fff001febf2 = 0x8c;
    *(uint8_t*)0x7fff001febf1 = 0xee;
    *(uint64_t*)0x7fff001febf0 = v9411;

    // 0x18118c422: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9430;

    // 0x18118c460: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9494;

    // 0x18118c49e: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v9558;

    // 0x18118c4dc: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v9622;

    // 0x18118c51a: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v9686;

    // 0x18118c558: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v9750;

    // 0x18118c596: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9814;

    // 0x18118c5d1: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v9878;

    // 0x18118c60c: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v9942;

    // 0x18118c64a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10006;

    // 0x18118c685: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v10070;

    // 0x18118c6c3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10134;

    // 0x18118c6fe: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v10198;

    // 0x18118c73c: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v10262;

    // 0x18118c77a: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v10326;

    // 0x18118c791: mov qword ptr [rbp - 0x220], rbx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x1;
    *(uint8_t*)0x7fff001fec13 = 0x7f;
    *(uint8_t*)0x7fff001fec12 = 0xff;
    *(uint8_t*)0x7fff001fec11 = 0xb6;
    *(uint64_t*)0x7fff001fec10 = v9303;

    // 0x18118c7bf: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v10404;

    // 0x18118c7db: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0xca;
    *(uint8_t*)0x7fff001fec06 = 0x9e;
    *(uint8_t*)0x7fff001fec05 = 0xba;
    *(uint8_t*)0x7fff001fec04 = 0x9a;
    *(uint8_t*)0x7fff001fec03 = 0x39;
    *(uint8_t*)0x7fff001fec02 = 0xd;
    *(uint8_t*)0x7fff001fec01 = 0x28;
    *(uint64_t*)0x7fff001fec00 = v10423;

    // 0x18118c7e5: mov qword ptr [rbp - 0x228], r10
    *(uint8_t*)0x7fff001fec0f = 0x95;
    *(uint8_t*)0x7fff001fec0e = 0x92;
    *(uint8_t*)0x7fff001fec0d = 0xc9;
    *(uint8_t*)0x7fff001fec0c = 0xd3;
    *(uint8_t*)0x7fff001fec0b = 0xe7;
    *(uint8_t*)0x7fff001fec0a = 0x23;
    *(uint8_t*)0x7fff001fec09 = 0xad;
    *(uint64_t*)0x7fff001fec08 = v10438;

    // 0x18118c7fa: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x10881fd3294cb235;

    // 0x18118c835: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v10535;

    // 0x18118c866: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf9cc43b09ec8340d;

    // 0x18118c87d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10601;

    // 0x18118c895: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff18f = t850;
    *(uint8_t*)0x7fff001ff18e = t851;
    *(uint8_t*)0x7fff001ff18d = t852;
    *(uint8_t*)0x7fff001ff18c = t853;
    *(uint8_t*)0x7fff001ff18b = t854;
    *(uint8_t*)0x7fff001ff18a = t855;
    *(uint8_t*)0x7fff001ff189 = t856;
    *(uint64_t*)0x7fff001ff188 = v10635;

    // 0x18118c8d1: mov dword ptr [rsi + rdx], eax
    *(uint32_t*)0x7fff001ff190 = 0x0;

    // 0x18118c922: mov qword ptr [rsi + rdx], r9
    *(uint64_t*)0x7fff001ff194 = v10768;

    // 0x18118c971: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xf0;
    *(uint64_t*)0x7fff001fec18 = v7689;

    // 0x18118c97e: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v10888;

    // 0x18118c9a2: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xf1;
    *(uint64_t*)0x7fff001fec60 = v10926;

    // 0x18118c9b6: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v7691;

    // 0x18118ca14: mov ecx, r14d
    *(bytes<0>*)<sym> = t857;

    // 0x18118ca46: mov ecx, r14d
    *(bytes<0>*)<sym> = t858;

    // 0x18118ca78: mov ecx, r14d
    *(bytes<0>*)<sym> = t859;

    // 0x18118caba: mov ecx, r14d
    *(bytes<0>*)<sym> = t860;

    // 0x18118cadc: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v11293;

    // 0x18118caf9: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t861;
    *(uint8_t*)0x7fff001fec26 = t862;
    *(uint8_t*)0x7fff001fec25 = t863;
    *(uint8_t*)0x7fff001fec24 = t864;
    *(uint8_t*)0x7fff001fec23 = t865;
    *(uint8_t*)0x7fff001fec22 = t866;
    *(uint8_t*)0x7fff001fec21 = t867;
    *(uint64_t*)0x7fff001fec20 = v11331;

    // 0x18118cb37: mov ecx, r14d
    *(bytes<0>*)<sym> = t868;

    // 0x18118cb4e: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001ff02f = t869;
    *(uint8_t*)0x7fff001ff02e = t870;
    *(uint8_t*)0x7fff001ff02d = t871;
    *(uint8_t*)0x7fff001ff02c = t872;
    *(uint8_t*)0x7fff001ff02b = t873;
    *(uint8_t*)0x7fff001ff02a = t874;
    *(uint8_t*)0x7fff001ff029 = t875;
    *(uint64_t*)0x7fff001ff028 = v11422;

    // 0x18118cb66: cmp rdx, rcx
    *(bytes<0>*)<sym> = t876;

    // 0x18118cb73: and r12d, ebx
    *(bytes<0>*)<sym> = t877;

    // 0x18118cb76: mov eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t747;

    // 0x18118cb7f: movzx ecx, al
    *(bytes<0>*)<sym> = t878;
    *(bytes<0>*)<sym> = t879;

    // 0x18118cb89: and r15d, ecx
    *(bytes<0>*)<sym> = t880;

    // 0x18118cbbc: mov ecx, edx
    *(bytes<0>*)<sym> = t881;

    // 0x18118cbd2: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t882;
    *(uint8_t*)0x7fff001fecb6 = t883;
    *(uint8_t*)0x7fff001fecb5 = t884;
    *(uint8_t*)0x7fff001fecb4 = t885;
    *(uint8_t*)0x7fff001fecb3 = t886;
    *(uint8_t*)0x7fff001fecb2 = t887;
    *(uint8_t*)0x7fff001fecb1 = t888;
    *(uint64_t*)0x7fff001fecb0 = v11564;

    // 0x18118cc2d: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t889;
    *(uint8_t*)0x7fff001fed66 = t890;
    *(uint8_t*)0x7fff001fed65 = t891;
    *(uint8_t*)0x7fff001fed64 = t892;
    *(uint8_t*)0x7fff001fed63 = t893;
    *(uint8_t*)0x7fff001fed62 = t894;
    *(uint8_t*)0x7fff001fed61 = t895;
    *(uint64_t*)0x7fff001fed60 = v11499;

    // 0x18118cc56: mov qword ptr [rbp - 0x178], r9
    *(uint64_t*)0x7fff001fecb8 = v11710;

    // 0x18118cc6a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11739;

    // 0x18118ccb5: mov ecx, edx
    *(bytes<0>*)<sym> = t896;

    // 0x18118cd09: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v11906;

    // 0x18118cd42: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t897;
    *(uint8_t*)0x7fff001fed86 = t898;
    *(uint8_t*)0x7fff001fed85 = t899;
    *(uint8_t*)0x7fff001fed84 = t900;
    *(uint8_t*)0x7fff001fed83 = t901;
    *(uint8_t*)0x7fff001fed82 = t902;
    *(uint8_t*)0x7fff001fed81 = t903;
    *(uint64_t*)0x7fff001fed80 = v11983;

    // 0x18118cda0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t904;
    *(uint8_t*)0x7fff001fede6 = t905;
    *(uint8_t*)0x7fff001fede5 = t906;
    *(uint8_t*)0x7fff001fede4 = t907;
    *(uint8_t*)0x7fff001fede3 = t908;
    *(uint8_t*)0x7fff001fede2 = t909;
    *(uint8_t*)0x7fff001fede1 = t910;
    *(uint64_t*)0x7fff001fede0 = v12071;

    // 0x18118cdaa: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v12089;

    // 0x18118cdb7: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t911;
    *(uint8_t*)0x7fff001fecce = t912;
    *(uint8_t*)0x7fff001feccd = t913;
    *(uint8_t*)0x7fff001feccc = t914;
    *(uint8_t*)0x7fff001feccb = t915;
    *(uint8_t*)0x7fff001fecca = t916;
    *(uint8_t*)0x7fff001fecc9 = t917;
    *(uint64_t*)0x7fff001fecc8 = v12114;

    // 0x18118cdc5: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t918;
    *(uint8_t*)0x7fff001fecf6 = t919;
    *(uint8_t*)0x7fff001fecf5 = t920;
    *(uint8_t*)0x7fff001fecf4 = t921;
    *(uint8_t*)0x7fff001fecf3 = t922;
    *(uint8_t*)0x7fff001fecf2 = t923;
    *(uint8_t*)0x7fff001fecf1 = t924;
    *(uint64_t*)0x7fff001fecf0 = v12138;

    // 0x18118cddd: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v12161;

    // 0x18118cdf9: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v12191;

    // 0x18118ce3a: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v12276;

    // 0x18118ce92: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t925;
    *(uint8_t*)0x7fff001fecd6 = t926;
    *(uint8_t*)0x7fff001fecd5 = t927;
    *(uint8_t*)0x7fff001fecd4 = t928;
    *(uint8_t*)0x7fff001fecd3 = t929;
    *(uint8_t*)0x7fff001fecd2 = t930;
    *(uint8_t*)0x7fff001fecd1 = t931;
    *(uint64_t*)0x7fff001fecd0 = v12067;

    // 0x18118cef7: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t932;
    *(uint8_t*)0x7fff001fecee = t933;
    *(uint8_t*)0x7fff001feced = t934;
    *(uint8_t*)0x7fff001fecec = t935;
    *(uint8_t*)0x7fff001feceb = t936;
    *(uint8_t*)0x7fff001fecea = t937;
    *(uint8_t*)0x7fff001fece9 = t938;
    *(uint64_t*)0x7fff001fece8 = v12473;

    // 0x18118cfbd: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t939;
    *(uint8_t*)0x7fff001fed26 = t940;
    *(uint8_t*)0x7fff001fed25 = t941;
    *(uint8_t*)0x7fff001fed24 = t942;
    *(uint8_t*)0x7fff001fed23 = t943;
    *(uint8_t*)0x7fff001fed22 = t944;
    *(uint8_t*)0x7fff001fed21 = t945;
    *(uint64_t*)0x7fff001fed20 = v12721;

    // 0x18118cfdd: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = t946;
    *(uint8_t*)0x7fff001fec86 = t947;
    *(uint8_t*)0x7fff001fec85 = t948;
    *(uint8_t*)0x7fff001fec84 = t949;
    *(uint8_t*)0x7fff001fec83 = t950;
    *(uint8_t*)0x7fff001fec82 = t951;
    *(uint8_t*)0x7fff001fec81 = t952;
    *(uint64_t*)0x7fff001fec80 = v12301;

    // 0x18118d04c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t953;
    *(uint8_t*)0x7fff001fed1e = t954;
    *(uint8_t*)0x7fff001fed1d = t955;
    *(uint8_t*)0x7fff001fed1c = t956;
    *(uint8_t*)0x7fff001fed1b = t957;
    *(uint8_t*)0x7fff001fed1a = t958;
    *(uint8_t*)0x7fff001fed19 = t959;
    *(uint64_t*)0x7fff001fed18 = v12873;

    // 0x18118d094: add qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t960;
    *(uint8_t*)0x7fff001fed96 = t961;
    *(uint8_t*)0x7fff001fed95 = t962;
    *(uint8_t*)0x7fff001fed94 = t963;
    *(uint8_t*)0x7fff001fed93 = t964;
    *(uint8_t*)0x7fff001fed92 = t965;
    *(uint8_t*)0x7fff001fed91 = t966;
    *(uint64_t*)0x7fff001fed90 = v12938;

    // 0x18118d0b6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t967;
    *(uint8_t*)0x7fff001fede6 = t968;
    *(uint8_t*)0x7fff001fede5 = t969;
    *(uint8_t*)0x7fff001fede4 = t970;
    *(uint8_t*)0x7fff001fede3 = t971;
    *(uint8_t*)0x7fff001fede2 = t972;
    *(uint8_t*)0x7fff001fede1 = t973;
    *(uint64_t*)0x7fff001fede0 = v12975;

    // 0x18118d0d8: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t974;
    *(uint8_t*)0x7fff001fed2e = t975;
    *(uint8_t*)0x7fff001fed2d = t976;
    *(uint8_t*)0x7fff001fed2c = t977;
    *(uint8_t*)0x7fff001fed2b = t978;
    *(uint8_t*)0x7fff001fed2a = t979;
    *(uint8_t*)0x7fff001fed29 = t980;
    *(uint64_t*)0x7fff001fed28 = v13045;

    // 0x18118d12b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t981;
    *(uint8_t*)0x7fff001fed3e = t982;
    *(uint8_t*)0x7fff001fed3d = t983;
    *(uint8_t*)0x7fff001fed3c = t984;
    *(uint8_t*)0x7fff001fed3b = t985;
    *(uint8_t*)0x7fff001fed3a = t986;
    *(uint8_t*)0x7fff001fed39 = t987;
    *(uint64_t*)0x7fff001fed38 = v13160;

    // 0x18118d150: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v13198;

    // 0x18118d166: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v13230;

    // 0x18118d197: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v13293;

    // 0x18118d1ae: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13332;

    // 0x18118d2d7: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v13742;

    // 0x18118d2e1: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v13665;

    // 0x18118d2ec: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v13774;

    // 0x18118d301: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v13266;

    // 0x18118d308: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18118d311: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v13738;

    // 0x18118d321: mov dword ptr [rbp - 0x1a4], ecx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x18118d32c: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x18118d332: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v13517;

    // 0x18118d342: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v13923;

    // 0x18118d34b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v13740;

    // 0x18118d357: mov dword ptr [rbp - 0x2c], edx
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x18118d364: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v13988;

    // 0x18118d36e: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v14001;

    // 0x18118d37c: mov dword ptr [rbp - 0x78], r8d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18118d388: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v14039;

    // 0x18118d392: mov dword ptr [rbp - 0x100], r8d
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18118d3ac: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v14086;

    // 0x18118d3b6: mov dword ptr [rbp - 0x128], r15d
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x18118d3c4: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v14073;

    // 0x18118d3ce: cmp bx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d3d6: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v14157;

    // 0x18118d3f5: mov qword ptr [rbx + r12], r15
    *(uint64_t*)0x7fff001ff020 = v14172;

    // 0x18118d40d: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d422: cmp word ptr [rbp - 0x1a4], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d438: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d449: cmp word ptr [rbp - 0x80], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d453: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d45a: mov dword ptr [rbp - 0x130], edi
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x18118d4a0: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18118d4ad: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v14449;

    // 0x18118d4bc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14476;

    // 0x18118d4cb: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14503;

    // 0x18118d4da: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14530;

    // 0x18118d4e9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v14557;

    // 0x18118d4f8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14584;

    // 0x18118d50a: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v14611;

    // 0x18118d51c: cmp word ptr [rbp - 0x2c], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d523: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d542: cmp word ptr [rbp - 0xe0], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d54f: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d56e: cmp word ptr [rbp - 0x100], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d579: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d5a5: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d5bd: mov byte ptr [r11 + rdx], r15b
    *(uint8_t*)0x7fff001fec40 = 0x5c;

    // 0x18118d5c8: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d5da: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d5f1: cmp word ptr [rbp - 0x128], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d60c: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d618: cmp r8w, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d792: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d7b1: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d7c3: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t988;
    *(uint8_t*)0x7fff001fee46 = t989;
    *(uint8_t*)0x7fff001fee45 = t990;
    *(uint8_t*)0x7fff001fee44 = t991;
    *(uint8_t*)0x7fff001fee43 = t992;
    *(uint8_t*)0x7fff001fee42 = t993;
    *(uint8_t*)0x7fff001fee41 = t994;
    *(uint64_t*)0x7fff001fee40 = v15547;

    // 0x18118d7ce: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t995;
    *(uint8_t*)0x7fff001fee4e = t996;
    *(uint8_t*)0x7fff001fee4d = t997;
    *(uint8_t*)0x7fff001fee4c = t998;
    *(uint8_t*)0x7fff001fee4b = t999;
    *(uint8_t*)0x7fff001fee4a = t1000;
    *(uint8_t*)0x7fff001fee49 = t1001;
    *(uint64_t*)0x7fff001fee48 = v15560;

    // 0x18118d7d9: mov qword ptr [r13 + 0x20], rdx
    *(uint64_t*)0x7fff001fee60 = v15573;

    // 0x18118d7e4: mov qword ptr [r13 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v15586;

    // 0x18118d7ef: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t1002;
    *(uint8_t*)0x7fff001fee7e = t1003;
    *(uint8_t*)0x7fff001fee7d = t1004;
    *(uint8_t*)0x7fff001fee7c = t1005;
    *(uint8_t*)0x7fff001fee7b = t1006;
    *(uint8_t*)0x7fff001fee7a = t1007;
    *(uint8_t*)0x7fff001fee79 = t1008;
    *(uint64_t*)0x7fff001fee78 = v15599;

    // 0x18118d7fa: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t1009;
    *(uint8_t*)0x7fff001feebe = t1010;
    *(uint8_t*)0x7fff001feebd = t1011;
    *(uint8_t*)0x7fff001feebc = t1012;
    *(uint8_t*)0x7fff001feebb = t1013;
    *(uint8_t*)0x7fff001feeba = t1014;
    *(uint8_t*)0x7fff001feeb9 = t1015;
    *(uint64_t*)0x7fff001feeb8 = v15612;

    // 0x18118d805: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t1016;
    *(uint8_t*)0x7fff001feec6 = t1017;
    *(uint8_t*)0x7fff001feec5 = t1018;
    *(uint8_t*)0x7fff001feec4 = t1019;
    *(uint8_t*)0x7fff001feec3 = t1020;
    *(uint8_t*)0x7fff001feec2 = t1021;
    *(uint8_t*)0x7fff001feec1 = t1022;
    *(uint64_t*)0x7fff001feec0 = v15625;

    // 0x18118d813: mov qword ptr [r13 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t1023;
    *(uint8_t*)0x7fff001feee6 = t1024;
    *(uint8_t*)0x7fff001feee5 = t1025;
    *(uint8_t*)0x7fff001feee4 = t1026;
    *(uint8_t*)0x7fff001feee3 = t1027;
    *(uint8_t*)0x7fff001feee2 = t1028;
    *(uint8_t*)0x7fff001feee1 = t1029;
    *(uint64_t*)0x7fff001feee0 = v15638;

    // 0x18118d821: mov qword ptr [r13 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t1030;
    *(uint8_t*)0x7fff001feefe = t1031;
    *(uint8_t*)0x7fff001feefd = t1032;
    *(uint8_t*)0x7fff001feefc = t1033;
    *(uint8_t*)0x7fff001feefb = t1034;
    *(uint8_t*)0x7fff001feefa = t1035;
    *(uint8_t*)0x7fff001feef9 = t1036;
    *(uint64_t*)0x7fff001feef8 = v15651;

    // 0x18118d82f: mov qword ptr [r13 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t1037;
    *(uint8_t*)0x7fff001fef0e = t1038;
    *(uint8_t*)0x7fff001fef0d = t1039;
    *(uint8_t*)0x7fff001fef0c = t1040;
    *(uint8_t*)0x7fff001fef0b = t1041;
    *(uint8_t*)0x7fff001fef0a = t1042;
    *(uint8_t*)0x7fff001fef09 = t1043;
    *(uint64_t*)0x7fff001fef08 = v15664;

    // 0x18118d836: mov qword ptr [r13 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t1044;
    *(uint8_t*)0x7fff001fef36 = t1045;
    *(uint8_t*)0x7fff001fef35 = t1046;
    *(uint8_t*)0x7fff001fef34 = t1047;
    *(uint8_t*)0x7fff001fef33 = t1048;
    *(uint8_t*)0x7fff001fef32 = t1049;
    *(uint8_t*)0x7fff001fef31 = t1050;
    *(uint64_t*)0x7fff001fef30 = v15290;

    // 0x18118d840: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118d8de: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t1051;
    *(uint8_t*)0x7fff001fef66 = t1052;
    *(uint8_t*)0x7fff001fef65 = t1053;
    *(uint8_t*)0x7fff001fef64 = t1054;
    *(uint8_t*)0x7fff001fef63 = t1055;
    *(uint8_t*)0x7fff001fef62 = t1056;
    *(uint8_t*)0x7fff001fef61 = t1057;
    *(uint64_t*)0x7fff001fef60 = v15872;

    // 0x18118d976: mov qword ptr [r13 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t1058;
    *(uint8_t*)0x7fff001fef7e = t1059;
    *(uint8_t*)0x7fff001fef7d = t1060;
    *(uint8_t*)0x7fff001fef7c = t1061;
    *(uint8_t*)0x7fff001fef7b = t1062;
    *(uint8_t*)0x7fff001fef7a = t1063;
    *(uint8_t*)0x7fff001fef79 = t1064;
    *(uint64_t*)0x7fff001fef78 = v15985;

    // 0x18118da26: mov qword ptr [r13 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v16176;

    // 0x18118da89: mov qword ptr [r13 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1065;
    *(uint8_t*)0x7fff001fefbe = t1066;
    *(uint8_t*)0x7fff001fefbd = t1067;
    *(uint8_t*)0x7fff001fefbc = t1068;
    *(uint8_t*)0x7fff001fefbb = t1069;
    *(uint8_t*)0x7fff001fefba = t1070;
    *(uint8_t*)0x7fff001fefb9 = t1071;
    *(uint64_t*)0x7fff001fefb8 = v16283;

    // 0x18118db23: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1072;
    *(uint8_t*)0x7fff001fefde = t1073;
    *(uint8_t*)0x7fff001fefdd = t1074;
    *(uint8_t*)0x7fff001fefdc = t1075;
    *(uint8_t*)0x7fff001fefdb = t1076;
    *(uint8_t*)0x7fff001fefda = t1077;
    *(uint8_t*)0x7fff001fefd9 = t1078;
    *(uint64_t*)0x7fff001fefd8 = v16472;

    // 0x18118dbdf: mov qword ptr [r12 + 0x1a0], rbx
    *(uint8_t*)0x7fff001fefe7 = t1079;
    *(uint8_t*)0x7fff001fefe6 = t1080;
    *(uint8_t*)0x7fff001fefe5 = t1081;
    *(uint8_t*)0x7fff001fefe4 = t1082;
    *(uint8_t*)0x7fff001fefe3 = t1083;
    *(uint8_t*)0x7fff001fefe2 = t1084;
    *(uint8_t*)0x7fff001fefe1 = t1085;
    *(uint64_t*)0x7fff001fefe0 = v16655;

    // 0x18118dc36: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t1086;
    *(uint8_t*)0x7fff001fefee = t1087;
    *(uint8_t*)0x7fff001fefed = t1088;
    *(uint8_t*)0x7fff001fefec = t1089;
    *(uint8_t*)0x7fff001fefeb = t1090;
    *(uint8_t*)0x7fff001fefea = t1091;
    *(uint8_t*)0x7fff001fefe9 = t1092;
    *(uint64_t*)0x7fff001fefe8 = v16760;

    // 0x18118dc61: mov qword ptr [r12 + 0x1b8], rcx
    *(uint64_t*)0x7fff001feff8 = v16791;

    // 0x1803da205: call 0x180390039
    *(uint64_t*)0x7fff001fee38 = 0x1803da20a;

    // 0x1803da212: call 0x18017cb02
    *(uint64_t*)0x7fff001feff8 = 0x1803da217;

    // 0x18017cb02: push r15
    *(uint8_t*)0x7fff001feff7 = t1093;
    *(uint8_t*)0x7fff001feff6 = t1094;
    *(uint8_t*)0x7fff001feff5 = t1095;
    *(uint8_t*)0x7fff001feff4 = t1096;
    *(uint8_t*)0x7fff001feff3 = t1097;
    *(uint8_t*)0x7fff001feff2 = t1098;
    *(uint8_t*)0x7fff001feff1 = t1099;
    *(uint64_t*)0x7fff001feff0 = v17053;

    // 0x18017cb04: push r14
    *(uint8_t*)0x7fff001fefef = t1100;
    *(uint8_t*)0x7fff001fefee = t1101;
    *(uint8_t*)0x7fff001fefed = t1102;
    *(uint8_t*)0x7fff001fefec = t1103;
    *(uint8_t*)0x7fff001fefeb = t1104;
    *(uint8_t*)0x7fff001fefea = t1105;
    *(uint8_t*)0x7fff001fefe9 = t1106;
    *(uint64_t*)0x7fff001fefe8 = v17057;

    // 0x18017cb06: push r13
    *(uint8_t*)0x7fff001fefe7 = t1107;
    *(uint8_t*)0x7fff001fefe6 = t1108;
    *(uint8_t*)0x7fff001fefe5 = t1109;
    *(uint8_t*)0x7fff001fefe4 = t1110;
    *(uint8_t*)0x7fff001fefe3 = t1111;
    *(uint8_t*)0x7fff001fefe2 = t1112;
    *(uint8_t*)0x7fff001fefe1 = t1113;
    *(uint64_t*)0x7fff001fefe0 = v17077;

    // 0x18017cb08: push r12
    *(uint64_t*)0x7fff001fefd8 = v17067;

    // 0x18017cb0a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1114;
    *(uint8_t*)0x7fff001fefd6 = t1115;
    *(uint8_t*)0x7fff001fefd5 = t1116;
    *(uint8_t*)0x7fff001fefd4 = t1117;
    *(uint8_t*)0x7fff001fefd3 = t1118;
    *(uint8_t*)0x7fff001fefd2 = t1119;
    *(uint8_t*)0x7fff001fefd1 = t1120;
    *(uint64_t*)0x7fff001fefd0 = v17073;

    // 0x18017cb0b: push rdi
    *(uint8_t*)0x7fff001fefcf = t1121;
    *(uint8_t*)0x7fff001fefce = t1122;
    *(uint8_t*)0x7fff001fefcd = t1123;
    *(uint8_t*)0x7fff001fefcc = t1124;
    *(uint8_t*)0x7fff001fefcb = t1125;
    *(uint8_t*)0x7fff001fefca = t1126;
    *(uint8_t*)0x7fff001fefc9 = t1127;
    *(uint64_t*)0x7fff001fefc8 = v17031;

    // 0x18017cb0c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1128;
    *(uint8_t*)0x7fff001fefc6 = t1129;
    *(uint8_t*)0x7fff001fefc5 = t1130;
    *(uint8_t*)0x7fff001fefc4 = t1131;
    *(uint8_t*)0x7fff001fefc3 = t1132;
    *(uint8_t*)0x7fff001fefc2 = t1133;
    *(uint8_t*)0x7fff001fefc1 = t1134;
    *(uint64_t*)0x7fff001fefc0 = v17087;

    // 0x18017cb0d: push rbx
    *(uint8_t*)0x7fff001fefbf = t1135;
    *(uint8_t*)0x7fff001fefbe = t1136;
    *(uint8_t*)0x7fff001fefbd = t1137;
    *(uint8_t*)0x7fff001fefbc = t1138;
    *(uint8_t*)0x7fff001fefbb = t1139;
    *(uint8_t*)0x7fff001fefba = t1140;
    *(uint8_t*)0x7fff001fefb9 = t1141;
    *(uint64_t*)0x7fff001fefb8 = v17065;

    // 0x18017cb5c: mov qword ptr [rsp + 0x238], rdx
    *(uint8_t*)0x7fff001fecbf = t1142;
    *(uint8_t*)0x7fff001fecbe = t1143;
    *(uint8_t*)0x7fff001fecbd = t1144;
    *(uint8_t*)0x7fff001fecbc = t1145;
    *(uint8_t*)0x7fff001fecbb = t1146;
    *(uint8_t*)0x7fff001fecba = t1147;
    *(uint8_t*)0x7fff001fecb9 = t1148;
    *(uint64_t*)0x7fff001fecb8 = v17047;

    // 0x18017cb90: mov qword ptr [rsp + 0xa8], r8
    *(uint8_t*)0x7fff001feb2f = t1149;
    *(uint8_t*)0x7fff001feb2e = t1150;
    *(uint8_t*)0x7fff001feb2d = t1151;
    *(uint8_t*)0x7fff001feb2c = t1152;
    *(uint8_t*)0x7fff001feb2b = t1153;
    *(uint8_t*)0x7fff001feb2a = t1154;
    *(uint8_t*)0x7fff001feb29 = t1155;
    *(uint64_t*)0x7fff001feb28 = v17361;

    // 0x18017cbbe: mov qword ptr [rsp + 0x250], r8
    *(uint8_t*)0x7fff001fecd7 = t1156;
    *(uint8_t*)0x7fff001fecd6 = t1157;
    *(uint8_t*)0x7fff001fecd5 = t1158;
    *(uint8_t*)0x7fff001fecd4 = t1159;
    *(uint8_t*)0x7fff001fecd3 = t1160;
    *(uint8_t*)0x7fff001fecd2 = t1161;
    *(uint8_t*)0x7fff001fecd1 = t1162;
    *(uint64_t*)0x7fff001fecd0 = v17435;

    // 0x18017cbcb: call 0x1802925d0
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x1;
    *(uint8_t*)0x7fff001fea7b = 0x80;
    *(uint8_t*)0x7fff001fea7a = 0x17;
    *(uint8_t*)0x7fff001fea79 = 0xcb;
    *(uint64_t*)0x7fff001fea78 = 0x18017cbd0;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t1163;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = t1164;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = t1165;

    // 0x180292889: test byte ptr [rip + 0x77944], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = t428;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t429;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t430;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t431;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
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

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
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

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t432;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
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

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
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

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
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

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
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

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t433;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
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

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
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

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint128_t*)0x7fff001fefd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint128_t*)0x7fff001fefe0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t434;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint128_t*)0x7fff001feff0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint8_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint128_t*)0x7fff001ff000 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint8_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint128_t*)0x7fff001ff010 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint128_t*)0x7fff001ff040 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t435;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t436;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint128_t*)0x7fff001ff0f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint128_t*)0x7fff001ff110 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint128_t*)0x7fff001ff120 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint128_t*)0x7fff001ff130 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint8_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint128_t*)0x7fff001ff160 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t437;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint8_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint128_t*)0x7fff001ff170 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint128_t*)0x7fff001ff180 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint8_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint128_t*)0x7fff001ff190 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint8_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint128_t*)0x7fff001ff1a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint8_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint128_t*)0x7fff001ff1b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint8_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint128_t*)0x7fff001ff1c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint8_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint128_t*)0x7fff001ff1d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint8_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint128_t*)0x7fff001ff1e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t438;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint8_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint128_t*)0x7fff001ff1f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint8_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint128_t*)0x7fff001ff200 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint8_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint128_t*)0x7fff001ff210 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint8_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint128_t*)0x7fff001ff220 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint8_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint128_t*)0x7fff001ff230 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint8_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint128_t*)0x7fff001ff240 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint8_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint128_t*)0x7fff001ff250 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint8_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint128_t*)0x7fff001ff260 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t439;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint8_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint128_t*)0x7fff001ff270 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint8_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint128_t*)0x7fff001ff280 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint8_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint128_t*)0x7fff001ff290 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint8_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint128_t*)0x7fff001ff2a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint8_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint128_t*)0x7fff001ff2b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint8_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint128_t*)0x7fff001ff2c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint8_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint128_t*)0x7fff001ff2d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint8_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint128_t*)0x7fff001ff2e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t440;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint8_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint128_t*)0x7fff001ff2f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint8_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint128_t*)0x7fff001ff300 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint8_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint128_t*)0x7fff001ff310 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint8_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint128_t*)0x7fff001ff320 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint8_t*)0x7fff001ff338 = 0x0;
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint128_t*)0x7fff001ff330 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint8_t*)0x7fff001ff348 = 0x0;
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint128_t*)0x7fff001ff340 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff35f = 0x0;
    *(uint8_t*)0x7fff001ff35e = 0x0;
    *(uint8_t*)0x7fff001ff35d = 0x0;
    *(uint8_t*)0x7fff001ff35c = 0x0;
    *(uint8_t*)0x7fff001ff35b = 0x0;
    *(uint8_t*)0x7fff001ff35a = 0x0;
    *(uint8_t*)0x7fff001ff359 = 0x0;
    *(uint8_t*)0x7fff001ff358 = 0x0;
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint128_t*)0x7fff001ff350 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint8_t*)0x7fff001ff368 = 0x0;
    *(uint8_t*)0x7fff001ff367 = 0x0;
    *(uint8_t*)0x7fff001ff366 = 0x0;
    *(uint8_t*)0x7fff001ff365 = 0x0;
    *(uint8_t*)0x7fff001ff364 = 0x0;
    *(uint8_t*)0x7fff001ff363 = 0x0;
    *(uint8_t*)0x7fff001ff362 = 0x0;
    *(uint8_t*)0x7fff001ff361 = 0x0;
    *(uint128_t*)0x7fff001ff360 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t441;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff37f = 0x0;
    *(uint8_t*)0x7fff001ff37e = 0x0;
    *(uint8_t*)0x7fff001ff37d = 0x0;
    *(uint8_t*)0x7fff001ff37c = 0x0;
    *(uint8_t*)0x7fff001ff37b = 0x0;
    *(uint8_t*)0x7fff001ff37a = 0x0;
    *(uint8_t*)0x7fff001ff379 = 0x0;
    *(uint8_t*)0x7fff001ff378 = 0x0;
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x0;
    *(uint8_t*)0x7fff001ff373 = 0x0;
    *(uint8_t*)0x7fff001ff372 = 0x0;
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint128_t*)0x7fff001ff370 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff38f = 0x0;
    *(uint8_t*)0x7fff001ff38e = 0x0;
    *(uint8_t*)0x7fff001ff38d = 0x0;
    *(uint8_t*)0x7fff001ff38c = 0x0;
    *(uint8_t*)0x7fff001ff38b = 0x0;
    *(uint8_t*)0x7fff001ff38a = 0x0;
    *(uint8_t*)0x7fff001ff389 = 0x0;
    *(uint8_t*)0x7fff001ff388 = 0x0;
    *(uint8_t*)0x7fff001ff387 = 0x0;
    *(uint8_t*)0x7fff001ff386 = 0x0;
    *(uint8_t*)0x7fff001ff385 = 0x0;
    *(uint8_t*)0x7fff001ff384 = 0x0;
    *(uint8_t*)0x7fff001ff383 = 0x0;
    *(uint8_t*)0x7fff001ff382 = 0x0;
    *(uint8_t*)0x7fff001ff381 = 0x0;
    *(uint128_t*)0x7fff001ff380 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff39f = 0x0;
    *(uint8_t*)0x7fff001ff39e = 0x0;
    *(uint8_t*)0x7fff001ff39d = 0x0;
    *(uint8_t*)0x7fff001ff39c = 0x0;
    *(uint8_t*)0x7fff001ff39b = 0x0;
    *(uint8_t*)0x7fff001ff39a = 0x0;
    *(uint8_t*)0x7fff001ff399 = 0x0;
    *(uint8_t*)0x7fff001ff398 = 0x0;
    *(uint8_t*)0x7fff001ff397 = 0x0;
    *(uint8_t*)0x7fff001ff396 = 0x0;
    *(uint8_t*)0x7fff001ff395 = 0x0;
    *(uint8_t*)0x7fff001ff394 = 0x0;
    *(uint8_t*)0x7fff001ff393 = 0x0;
    *(uint8_t*)0x7fff001ff392 = 0x0;
    *(uint8_t*)0x7fff001ff391 = 0x0;
    *(uint128_t*)0x7fff001ff390 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff3af = 0x0;
    *(uint8_t*)0x7fff001ff3ae = 0x0;
    *(uint8_t*)0x7fff001ff3ad = 0x0;
    *(uint8_t*)0x7fff001ff3ac = 0x0;
    *(uint8_t*)0x7fff001ff3ab = 0x0;
    *(uint8_t*)0x7fff001ff3aa = 0x0;
    *(uint8_t*)0x7fff001ff3a9 = 0x0;
    *(uint8_t*)0x7fff001ff3a8 = 0x0;
    *(uint8_t*)0x7fff001ff3a7 = 0x0;
    *(uint8_t*)0x7fff001ff3a6 = 0x0;
    *(uint8_t*)0x7fff001ff3a5 = 0x0;
    *(uint8_t*)0x7fff001ff3a4 = 0x0;
    *(uint8_t*)0x7fff001ff3a3 = 0x0;
    *(uint8_t*)0x7fff001ff3a2 = 0x0;
    *(uint8_t*)0x7fff001ff3a1 = 0x0;
    *(uint128_t*)0x7fff001ff3a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff3bf = 0x0;
    *(uint8_t*)0x7fff001ff3be = 0x0;
    *(uint8_t*)0x7fff001ff3bd = 0x0;
    *(uint8_t*)0x7fff001ff3bc = 0x0;
    *(uint8_t*)0x7fff001ff3bb = 0x0;
    *(uint8_t*)0x7fff001ff3ba = 0x0;
    *(uint8_t*)0x7fff001ff3b9 = 0x0;
    *(uint8_t*)0x7fff001ff3b8 = 0x0;
    *(uint8_t*)0x7fff001ff3b7 = 0x0;
    *(uint8_t*)0x7fff001ff3b6 = 0x0;
    *(uint8_t*)0x7fff001ff3b5 = 0x0;
    *(uint8_t*)0x7fff001ff3b4 = 0x0;
    *(uint8_t*)0x7fff001ff3b3 = 0x0;
    *(uint8_t*)0x7fff001ff3b2 = 0x0;
    *(uint8_t*)0x7fff001ff3b1 = 0x0;
    *(uint128_t*)0x7fff001ff3b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff3cf = 0x0;
    *(uint8_t*)0x7fff001ff3ce = 0x0;
    *(uint8_t*)0x7fff001ff3cd = 0x0;
    *(uint8_t*)0x7fff001ff3cc = 0x0;
    *(uint8_t*)0x7fff001ff3cb = 0x0;
    *(uint8_t*)0x7fff001ff3ca = 0x0;
    *(uint8_t*)0x7fff001ff3c9 = 0x0;
    *(uint8_t*)0x7fff001ff3c8 = 0x0;
    *(uint8_t*)0x7fff001ff3c7 = 0x0;
    *(uint8_t*)0x7fff001ff3c6 = 0x0;
    *(uint8_t*)0x7fff001ff3c5 = 0x0;
    *(uint8_t*)0x7fff001ff3c4 = 0x0;
    *(uint8_t*)0x7fff001ff3c3 = 0x0;
    *(uint8_t*)0x7fff001ff3c2 = 0x0;
    *(uint8_t*)0x7fff001ff3c1 = 0x0;
    *(uint128_t*)0x7fff001ff3c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff3df = 0x0;
    *(uint8_t*)0x7fff001ff3de = 0x0;
    *(uint8_t*)0x7fff001ff3dd = 0x0;
    *(uint8_t*)0x7fff001ff3dc = 0x0;
    *(uint8_t*)0x7fff001ff3db = 0x0;
    *(uint8_t*)0x7fff001ff3da = 0x0;
    *(uint8_t*)0x7fff001ff3d9 = 0x0;
    *(uint8_t*)0x7fff001ff3d8 = 0x0;
    *(uint8_t*)0x7fff001ff3d7 = 0x0;
    *(uint8_t*)0x7fff001ff3d6 = 0x0;
    *(uint8_t*)0x7fff001ff3d5 = 0x0;
    *(uint8_t*)0x7fff001ff3d4 = 0x0;
    *(uint8_t*)0x7fff001ff3d3 = 0x0;
    *(uint8_t*)0x7fff001ff3d2 = 0x0;
    *(uint8_t*)0x7fff001ff3d1 = 0x0;
    *(uint128_t*)0x7fff001ff3d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff3ef = 0x0;
    *(uint8_t*)0x7fff001ff3ee = 0x0;
    *(uint8_t*)0x7fff001ff3ed = 0x0;
    *(uint8_t*)0x7fff001ff3ec = 0x0;
    *(uint8_t*)0x7fff001ff3eb = 0x0;
    *(uint8_t*)0x7fff001ff3ea = 0x0;
    *(uint8_t*)0x7fff001ff3e9 = 0x0;
    *(uint8_t*)0x7fff001ff3e8 = 0x0;
    *(uint8_t*)0x7fff001ff3e7 = 0x0;
    *(uint8_t*)0x7fff001ff3e6 = 0x0;
    *(uint8_t*)0x7fff001ff3e5 = 0x0;
    *(uint8_t*)0x7fff001ff3e4 = 0x0;
    *(uint8_t*)0x7fff001ff3e3 = 0x0;
    *(uint8_t*)0x7fff001ff3e2 = 0x0;
    *(uint8_t*)0x7fff001ff3e1 = 0x0;
    *(uint128_t*)0x7fff001ff3e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t442;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff3ff = 0x0;
    *(uint8_t*)0x7fff001ff3fe = 0x0;
    *(uint8_t*)0x7fff001ff3fd = 0x0;
    *(uint8_t*)0x7fff001ff3fc = 0x0;
    *(uint8_t*)0x7fff001ff3fb = 0x0;
    *(uint8_t*)0x7fff001ff3fa = 0x0;
    *(uint8_t*)0x7fff001ff3f9 = 0x0;
    *(uint8_t*)0x7fff001ff3f8 = 0x0;
    *(uint8_t*)0x7fff001ff3f7 = 0x0;
    *(uint8_t*)0x7fff001ff3f6 = 0x0;
    *(uint8_t*)0x7fff001ff3f5 = 0x0;
    *(uint8_t*)0x7fff001ff3f4 = 0x0;
    *(uint8_t*)0x7fff001ff3f3 = 0x0;
    *(uint8_t*)0x7fff001ff3f2 = 0x0;
    *(uint8_t*)0x7fff001ff3f1 = 0x0;
    *(uint128_t*)0x7fff001ff3f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff40f = 0x0;
    *(uint8_t*)0x7fff001ff40e = 0x0;
    *(uint8_t*)0x7fff001ff40d = 0x0;
    *(uint8_t*)0x7fff001ff40c = 0x0;
    *(uint8_t*)0x7fff001ff40b = 0x0;
    *(uint8_t*)0x7fff001ff40a = 0x0;
    *(uint8_t*)0x7fff001ff409 = 0x0;
    *(uint8_t*)0x7fff001ff408 = 0x0;
    *(uint8_t*)0x7fff001ff407 = 0x0;
    *(uint8_t*)0x7fff001ff406 = 0x0;
    *(uint8_t*)0x7fff001ff405 = 0x0;
    *(uint8_t*)0x7fff001ff404 = 0x0;
    *(uint8_t*)0x7fff001ff403 = 0x0;
    *(uint8_t*)0x7fff001ff402 = 0x0;
    *(uint8_t*)0x7fff001ff401 = 0x0;
    *(uint128_t*)0x7fff001ff400 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff41f = 0x0;
    *(uint8_t*)0x7fff001ff41e = 0x0;
    *(uint8_t*)0x7fff001ff41d = 0x0;
    *(uint8_t*)0x7fff001ff41c = 0x0;
    *(uint8_t*)0x7fff001ff41b = 0x0;
    *(uint8_t*)0x7fff001ff41a = 0x0;
    *(uint8_t*)0x7fff001ff419 = 0x0;
    *(uint8_t*)0x7fff001ff418 = 0x0;
    *(uint8_t*)0x7fff001ff417 = 0x0;
    *(uint8_t*)0x7fff001ff416 = 0x0;
    *(uint8_t*)0x7fff001ff415 = 0x0;
    *(uint8_t*)0x7fff001ff414 = 0x0;
    *(uint8_t*)0x7fff001ff413 = 0x0;
    *(uint8_t*)0x7fff001ff412 = 0x0;
    *(uint8_t*)0x7fff001ff411 = 0x0;
    *(uint128_t*)0x7fff001ff410 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff42f = 0x0;
    *(uint8_t*)0x7fff001ff42e = 0x0;
    *(uint8_t*)0x7fff001ff42d = 0x0;
    *(uint8_t*)0x7fff001ff42c = 0x0;
    *(uint8_t*)0x7fff001ff42b = 0x0;
    *(uint8_t*)0x7fff001ff42a = 0x0;
    *(uint8_t*)0x7fff001ff429 = 0x0;
    *(uint8_t*)0x7fff001ff428 = 0x0;
    *(uint8_t*)0x7fff001ff427 = 0x0;
    *(uint8_t*)0x7fff001ff426 = 0x0;
    *(uint8_t*)0x7fff001ff425 = 0x0;
    *(uint8_t*)0x7fff001ff424 = 0x0;
    *(uint8_t*)0x7fff001ff423 = 0x0;
    *(uint8_t*)0x7fff001ff422 = 0x0;
    *(uint8_t*)0x7fff001ff421 = 0x0;
    *(uint128_t*)0x7fff001ff420 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff43f = 0x0;
    *(uint8_t*)0x7fff001ff43e = 0x0;
    *(uint8_t*)0x7fff001ff43d = 0x0;
    *(uint8_t*)0x7fff001ff43c = 0x0;
    *(uint8_t*)0x7fff001ff43b = 0x0;
    *(uint8_t*)0x7fff001ff43a = 0x0;
    *(uint8_t*)0x7fff001ff439 = 0x0;
    *(uint8_t*)0x7fff001ff438 = 0x0;
    *(uint8_t*)0x7fff001ff437 = 0x0;
    *(uint8_t*)0x7fff001ff436 = 0x0;
    *(uint8_t*)0x7fff001ff435 = 0x0;
    *(uint8_t*)0x7fff001ff434 = 0x0;
    *(uint8_t*)0x7fff001ff433 = 0x0;
    *(uint8_t*)0x7fff001ff432 = 0x0;
    *(uint8_t*)0x7fff001ff431 = 0x0;
    *(uint128_t*)0x7fff001ff430 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff44f = 0x0;
    *(uint8_t*)0x7fff001ff44e = 0x0;
    *(uint8_t*)0x7fff001ff44d = 0x0;
    *(uint8_t*)0x7fff001ff44c = 0x0;
    *(uint8_t*)0x7fff001ff44b = 0x0;
    *(uint8_t*)0x7fff001ff44a = 0x0;
    *(uint8_t*)0x7fff001ff449 = 0x0;
    *(uint8_t*)0x7fff001ff448 = 0x0;
    *(uint8_t*)0x7fff001ff447 = 0x0;
    *(uint8_t*)0x7fff001ff446 = 0x0;
    *(uint8_t*)0x7fff001ff445 = 0x0;
    *(uint8_t*)0x7fff001ff444 = 0x0;
    *(uint8_t*)0x7fff001ff443 = 0x0;
    *(uint8_t*)0x7fff001ff442 = 0x0;
    *(uint8_t*)0x7fff001ff441 = 0x0;
    *(uint128_t*)0x7fff001ff440 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff45f = 0x0;
    *(uint8_t*)0x7fff001ff45e = 0x0;
    *(uint8_t*)0x7fff001ff45d = 0x0;
    *(uint8_t*)0x7fff001ff45c = 0x0;
    *(uint8_t*)0x7fff001ff45b = 0x0;
    *(uint8_t*)0x7fff001ff45a = 0x0;
    *(uint8_t*)0x7fff001ff459 = 0x0;
    *(uint8_t*)0x7fff001ff458 = 0x0;
    *(uint8_t*)0x7fff001ff457 = 0x0;
    *(uint8_t*)0x7fff001ff456 = 0x0;
    *(uint8_t*)0x7fff001ff455 = 0x0;
    *(uint8_t*)0x7fff001ff454 = 0x0;
    *(uint8_t*)0x7fff001ff453 = 0x0;
    *(uint8_t*)0x7fff001ff452 = 0x0;
    *(uint8_t*)0x7fff001ff451 = 0x0;
    *(uint128_t*)0x7fff001ff450 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff46f = 0x0;
    *(uint8_t*)0x7fff001ff46e = 0x0;
    *(uint8_t*)0x7fff001ff46d = 0x0;
    *(uint8_t*)0x7fff001ff46c = 0x0;
    *(uint8_t*)0x7fff001ff46b = 0x0;
    *(uint8_t*)0x7fff001ff46a = 0x0;
    *(uint8_t*)0x7fff001ff469 = 0x0;
    *(uint8_t*)0x7fff001ff468 = 0x0;
    *(uint8_t*)0x7fff001ff467 = 0x0;
    *(uint8_t*)0x7fff001ff466 = 0x0;
    *(uint8_t*)0x7fff001ff465 = 0x0;
    *(uint8_t*)0x7fff001ff464 = 0x0;
    *(uint8_t*)0x7fff001ff463 = 0x0;
    *(uint8_t*)0x7fff001ff462 = 0x0;
    *(uint8_t*)0x7fff001ff461 = 0x0;
    *(uint128_t*)0x7fff001ff460 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t443;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff47f = 0x0;
    *(uint8_t*)0x7fff001ff47e = 0x0;
    *(uint8_t*)0x7fff001ff47d = 0x0;
    *(uint8_t*)0x7fff001ff47c = 0x0;
    *(uint8_t*)0x7fff001ff47b = 0x0;
    *(uint8_t*)0x7fff001ff47a = 0x0;
    *(uint8_t*)0x7fff001ff479 = 0x0;
    *(uint8_t*)0x7fff001ff478 = 0x0;
    *(uint8_t*)0x7fff001ff477 = 0x0;
    *(uint8_t*)0x7fff001ff476 = 0x0;
    *(uint8_t*)0x7fff001ff475 = 0x0;
    *(uint8_t*)0x7fff001ff474 = 0x0;
    *(uint8_t*)0x7fff001ff473 = 0x0;
    *(uint8_t*)0x7fff001ff472 = 0x0;
    *(uint8_t*)0x7fff001ff471 = 0x0;
    *(uint128_t*)0x7fff001ff470 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff48f = 0x0;
    *(uint8_t*)0x7fff001ff48e = 0x0;
    *(uint8_t*)0x7fff001ff48d = 0x0;
    *(uint8_t*)0x7fff001ff48c = 0x0;
    *(uint8_t*)0x7fff001ff48b = 0x0;
    *(uint8_t*)0x7fff001ff48a = 0x0;
    *(uint8_t*)0x7fff001ff489 = 0x0;
    *(uint8_t*)0x7fff001ff488 = 0x0;
    *(uint8_t*)0x7fff001ff487 = 0x0;
    *(uint8_t*)0x7fff001ff486 = 0x0;
    *(uint8_t*)0x7fff001ff485 = 0x0;
    *(uint8_t*)0x7fff001ff484 = 0x0;
    *(uint8_t*)0x7fff001ff483 = 0x0;
    *(uint8_t*)0x7fff001ff482 = 0x0;
    *(uint8_t*)0x7fff001ff481 = 0x0;
    *(uint128_t*)0x7fff001ff480 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff49f = 0x0;
    *(uint8_t*)0x7fff001ff49e = 0x0;
    *(uint8_t*)0x7fff001ff49d = 0x0;
    *(uint8_t*)0x7fff001ff49c = 0x0;
    *(uint8_t*)0x7fff001ff49b = 0x0;
    *(uint8_t*)0x7fff001ff49a = 0x0;
    *(uint8_t*)0x7fff001ff499 = 0x0;
    *(uint8_t*)0x7fff001ff498 = 0x0;
    *(uint8_t*)0x7fff001ff497 = 0x0;
    *(uint8_t*)0x7fff001ff496 = 0x0;
    *(uint8_t*)0x7fff001ff495 = 0x0;
    *(uint8_t*)0x7fff001ff494 = 0x0;
    *(uint8_t*)0x7fff001ff493 = 0x0;
    *(uint8_t*)0x7fff001ff492 = 0x0;
    *(uint8_t*)0x7fff001ff491 = 0x0;
    *(uint128_t*)0x7fff001ff490 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff4af = 0x0;
    *(uint8_t*)0x7fff001ff4ae = 0x0;
    *(uint8_t*)0x7fff001ff4ad = 0x0;
    *(uint8_t*)0x7fff001ff4ac = 0x0;
    *(uint8_t*)0x7fff001ff4ab = 0x0;
    *(uint8_t*)0x7fff001ff4aa = 0x0;
    *(uint8_t*)0x7fff001ff4a9 = 0x0;
    *(uint8_t*)0x7fff001ff4a8 = 0x0;
    *(uint8_t*)0x7fff001ff4a7 = 0x0;
    *(uint8_t*)0x7fff001ff4a6 = 0x0;
    *(uint8_t*)0x7fff001ff4a5 = 0x0;
    *(uint8_t*)0x7fff001ff4a4 = 0x0;
    *(uint8_t*)0x7fff001ff4a3 = 0x0;
    *(uint8_t*)0x7fff001ff4a2 = 0x0;
    *(uint8_t*)0x7fff001ff4a1 = 0x0;
    *(uint128_t*)0x7fff001ff4a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff4bf = 0x0;
    *(uint8_t*)0x7fff001ff4be = 0x0;
    *(uint8_t*)0x7fff001ff4bd = 0x0;
    *(uint8_t*)0x7fff001ff4bc = 0x0;
    *(uint8_t*)0x7fff001ff4bb = 0x0;
    *(uint8_t*)0x7fff001ff4ba = 0x0;
    *(uint8_t*)0x7fff001ff4b9 = 0x0;
    *(uint8_t*)0x7fff001ff4b8 = 0x0;
    *(uint8_t*)0x7fff001ff4b7 = 0x0;
    *(uint8_t*)0x7fff001ff4b6 = 0x0;
    *(uint8_t*)0x7fff001ff4b5 = 0x0;
    *(uint8_t*)0x7fff001ff4b4 = 0x0;
    *(uint8_t*)0x7fff001ff4b3 = 0x0;
    *(uint8_t*)0x7fff001ff4b2 = 0x0;
    *(uint8_t*)0x7fff001ff4b1 = 0x0;
    *(uint128_t*)0x7fff001ff4b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff4cf = 0x0;
    *(uint8_t*)0x7fff001ff4ce = 0x0;
    *(uint8_t*)0x7fff001ff4cd = 0x0;
    *(uint8_t*)0x7fff001ff4cc = 0x0;
    *(uint8_t*)0x7fff001ff4cb = 0x0;
    *(uint8_t*)0x7fff001ff4ca = 0x0;
    *(uint8_t*)0x7fff001ff4c9 = 0x0;
    *(uint8_t*)0x7fff001ff4c8 = 0x0;
    *(uint8_t*)0x7fff001ff4c7 = 0x0;
    *(uint8_t*)0x7fff001ff4c6 = 0x0;
    *(uint8_t*)0x7fff001ff4c5 = 0x0;
    *(uint8_t*)0x7fff001ff4c4 = 0x0;
    *(uint8_t*)0x7fff001ff4c3 = 0x0;
    *(uint8_t*)0x7fff001ff4c2 = 0x0;
    *(uint8_t*)0x7fff001ff4c1 = 0x0;
    *(uint128_t*)0x7fff001ff4c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff4df = 0x0;
    *(uint8_t*)0x7fff001ff4de = 0x0;
    *(uint8_t*)0x7fff001ff4dd = 0x0;
    *(uint8_t*)0x7fff001ff4dc = 0x0;
    *(uint8_t*)0x7fff001ff4db = 0x0;
    *(uint8_t*)0x7fff001ff4da = 0x0;
    *(uint8_t*)0x7fff001ff4d9 = 0x0;
    *(uint8_t*)0x7fff001ff4d8 = 0x0;
    *(uint8_t*)0x7fff001ff4d7 = 0x0;
    *(uint8_t*)0x7fff001ff4d6 = 0x0;
    *(uint8_t*)0x7fff001ff4d5 = 0x0;
    *(uint8_t*)0x7fff001ff4d4 = 0x0;
    *(uint8_t*)0x7fff001ff4d3 = 0x0;
    *(uint8_t*)0x7fff001ff4d2 = 0x0;
    *(uint8_t*)0x7fff001ff4d1 = 0x0;
    *(uint128_t*)0x7fff001ff4d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff4ef = 0x0;
    *(uint8_t*)0x7fff001ff4ee = 0x0;
    *(uint8_t*)0x7fff001ff4ed = 0x0;
    *(uint8_t*)0x7fff001ff4ec = 0x0;
    *(uint8_t*)0x7fff001ff4eb = 0x0;
    *(uint8_t*)0x7fff001ff4ea = 0x0;
    *(uint8_t*)0x7fff001ff4e9 = 0x0;
    *(uint8_t*)0x7fff001ff4e8 = 0x0;
    *(uint8_t*)0x7fff001ff4e7 = 0x0;
    *(uint8_t*)0x7fff001ff4e6 = 0x0;
    *(uint8_t*)0x7fff001ff4e5 = 0x0;
    *(uint8_t*)0x7fff001ff4e4 = 0x0;
    *(uint8_t*)0x7fff001ff4e3 = 0x0;
    *(uint8_t*)0x7fff001ff4e2 = 0x0;
    *(uint8_t*)0x7fff001ff4e1 = 0x0;
    *(uint128_t*)0x7fff001ff4e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t444;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff4ff = 0x0;
    *(uint8_t*)0x7fff001ff4fe = 0x0;
    *(uint8_t*)0x7fff001ff4fd = 0x0;
    *(uint8_t*)0x7fff001ff4fc = 0x0;
    *(uint8_t*)0x7fff001ff4fb = 0x0;
    *(uint8_t*)0x7fff001ff4fa = 0x0;
    *(uint8_t*)0x7fff001ff4f9 = 0x0;
    *(uint8_t*)0x7fff001ff4f8 = 0x0;
    *(uint8_t*)0x7fff001ff4f7 = 0x0;
    *(uint8_t*)0x7fff001ff4f6 = 0x0;
    *(uint8_t*)0x7fff001ff4f5 = 0x0;
    *(uint8_t*)0x7fff001ff4f4 = 0x0;
    *(uint8_t*)0x7fff001ff4f3 = 0x0;
    *(uint8_t*)0x7fff001ff4f2 = 0x0;
    *(uint8_t*)0x7fff001ff4f1 = 0x0;
    *(uint128_t*)0x7fff001ff4f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff50f = 0x0;
    *(uint8_t*)0x7fff001ff50e = 0x0;
    *(uint8_t*)0x7fff001ff50d = 0x0;
    *(uint8_t*)0x7fff001ff50c = 0x0;
    *(uint8_t*)0x7fff001ff50b = 0x0;
    *(uint8_t*)0x7fff001ff50a = 0x0;
    *(uint8_t*)0x7fff001ff509 = 0x0;
    *(uint8_t*)0x7fff001ff508 = 0x0;
    *(uint8_t*)0x7fff001ff507 = 0x0;
    *(uint8_t*)0x7fff001ff506 = 0x0;
    *(uint8_t*)0x7fff001ff505 = 0x0;
    *(uint8_t*)0x7fff001ff504 = 0x0;
    *(uint8_t*)0x7fff001ff503 = 0x0;
    *(uint8_t*)0x7fff001ff502 = 0x0;
    *(uint8_t*)0x7fff001ff501 = 0x0;
    *(uint128_t*)0x7fff001ff500 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff51f = 0x0;
    *(uint8_t*)0x7fff001ff51e = 0x0;
    *(uint8_t*)0x7fff001ff51d = 0x0;
    *(uint8_t*)0x7fff001ff51c = 0x0;
    *(uint8_t*)0x7fff001ff51b = 0x0;
    *(uint8_t*)0x7fff001ff51a = 0x0;
    *(uint8_t*)0x7fff001ff519 = 0x0;
    *(uint8_t*)0x7fff001ff518 = 0x0;
    *(uint8_t*)0x7fff001ff517 = 0x0;
    *(uint8_t*)0x7fff001ff516 = 0x0;
    *(uint8_t*)0x7fff001ff515 = 0x0;
    *(uint8_t*)0x7fff001ff514 = 0x0;
    *(uint8_t*)0x7fff001ff513 = 0x0;
    *(uint8_t*)0x7fff001ff512 = 0x0;
    *(uint8_t*)0x7fff001ff511 = 0x0;
    *(uint128_t*)0x7fff001ff510 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff52f = 0x0;
    *(uint8_t*)0x7fff001ff52e = 0x0;
    *(uint8_t*)0x7fff001ff52d = 0x0;
    *(uint8_t*)0x7fff001ff52c = 0x0;
    *(uint8_t*)0x7fff001ff52b = 0x0;
    *(uint8_t*)0x7fff001ff52a = 0x0;
    *(uint8_t*)0x7fff001ff529 = 0x0;
    *(uint8_t*)0x7fff001ff528 = 0x0;
    *(uint8_t*)0x7fff001ff527 = 0x0;
    *(uint8_t*)0x7fff001ff526 = 0x0;
    *(uint8_t*)0x7fff001ff525 = 0x0;
    *(uint8_t*)0x7fff001ff524 = 0x0;
    *(uint8_t*)0x7fff001ff523 = 0x0;
    *(uint8_t*)0x7fff001ff522 = 0x0;
    *(uint8_t*)0x7fff001ff521 = 0x0;
    *(uint128_t*)0x7fff001ff520 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff53f = 0x0;
    *(uint8_t*)0x7fff001ff53e = 0x0;
    *(uint8_t*)0x7fff001ff53d = 0x0;
    *(uint8_t*)0x7fff001ff53c = 0x0;
    *(uint8_t*)0x7fff001ff53b = 0x0;
    *(uint8_t*)0x7fff001ff53a = 0x0;
    *(uint8_t*)0x7fff001ff539 = 0x0;
    *(uint8_t*)0x7fff001ff538 = 0x0;
    *(uint8_t*)0x7fff001ff537 = 0x0;
    *(uint8_t*)0x7fff001ff536 = 0x0;
    *(uint8_t*)0x7fff001ff535 = 0x0;
    *(uint8_t*)0x7fff001ff534 = 0x0;
    *(uint8_t*)0x7fff001ff533 = 0x0;
    *(uint8_t*)0x7fff001ff532 = 0x0;
    *(uint8_t*)0x7fff001ff531 = 0x0;
    *(uint128_t*)0x7fff001ff530 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff54f = 0x0;
    *(uint8_t*)0x7fff001ff54e = 0x0;
    *(uint8_t*)0x7fff001ff54d = 0x0;
    *(uint8_t*)0x7fff001ff54c = 0x0;
    *(uint8_t*)0x7fff001ff54b = 0x0;
    *(uint8_t*)0x7fff001ff54a = 0x0;
    *(uint8_t*)0x7fff001ff549 = 0x0;
    *(uint8_t*)0x7fff001ff548 = 0x0;
    *(uint8_t*)0x7fff001ff547 = 0x0;
    *(uint8_t*)0x7fff001ff546 = 0x0;
    *(uint8_t*)0x7fff001ff545 = 0x0;
    *(uint8_t*)0x7fff001ff544 = 0x0;
    *(uint8_t*)0x7fff001ff543 = 0x0;
    *(uint8_t*)0x7fff001ff542 = 0x0;
    *(uint8_t*)0x7fff001ff541 = 0x0;
    *(uint128_t*)0x7fff001ff540 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff55f = 0x0;
    *(uint8_t*)0x7fff001ff55e = 0x0;
    *(uint8_t*)0x7fff001ff55d = 0x0;
    *(uint8_t*)0x7fff001ff55c = 0x0;
    *(uint8_t*)0x7fff001ff55b = 0x0;
    *(uint8_t*)0x7fff001ff55a = 0x0;
    *(uint8_t*)0x7fff001ff559 = 0x0;
    *(uint8_t*)0x7fff001ff558 = 0x0;
    *(uint8_t*)0x7fff001ff557 = 0x0;
    *(uint8_t*)0x7fff001ff556 = 0x0;
    *(uint8_t*)0x7fff001ff555 = 0x0;
    *(uint8_t*)0x7fff001ff554 = 0x0;
    *(uint8_t*)0x7fff001ff553 = 0x0;
    *(uint8_t*)0x7fff001ff552 = 0x0;
    *(uint8_t*)0x7fff001ff551 = 0x0;
    *(uint128_t*)0x7fff001ff550 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff56f = 0x0;
    *(uint8_t*)0x7fff001ff56e = 0x0;
    *(uint8_t*)0x7fff001ff56d = 0x0;
    *(uint8_t*)0x7fff001ff56c = 0x0;
    *(uint8_t*)0x7fff001ff56b = 0x0;
    *(uint8_t*)0x7fff001ff56a = 0x0;
    *(uint8_t*)0x7fff001ff569 = 0x0;
    *(uint8_t*)0x7fff001ff568 = 0x0;
    *(uint8_t*)0x7fff001ff567 = 0x0;
    *(uint8_t*)0x7fff001ff566 = 0x0;
    *(uint8_t*)0x7fff001ff565 = 0x0;
    *(uint8_t*)0x7fff001ff564 = 0x0;
    *(uint8_t*)0x7fff001ff563 = 0x0;
    *(uint8_t*)0x7fff001ff562 = 0x0;
    *(uint8_t*)0x7fff001ff561 = 0x0;
    *(uint128_t*)0x7fff001ff560 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t445;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff57f = 0x0;
    *(uint8_t*)0x7fff001ff57e = 0x0;
    *(uint8_t*)0x7fff001ff57d = 0x0;
    *(uint8_t*)0x7fff001ff57c = 0x0;
    *(uint8_t*)0x7fff001ff57b = 0x0;
    *(uint8_t*)0x7fff001ff57a = 0x0;
    *(uint8_t*)0x7fff001ff579 = 0x0;
    *(uint8_t*)0x7fff001ff578 = 0x0;
    *(uint8_t*)0x7fff001ff577 = 0x0;
    *(uint8_t*)0x7fff001ff576 = 0x0;
    *(uint8_t*)0x7fff001ff575 = 0x0;
    *(uint8_t*)0x7fff001ff574 = 0x0;
    *(uint8_t*)0x7fff001ff573 = 0x0;
    *(uint8_t*)0x7fff001ff572 = 0x0;
    *(uint8_t*)0x7fff001ff571 = 0x0;
    *(uint128_t*)0x7fff001ff570 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff58f = 0x0;
    *(uint8_t*)0x7fff001ff58e = 0x0;
    *(uint8_t*)0x7fff001ff58d = 0x0;
    *(uint8_t*)0x7fff001ff58c = 0x0;
    *(uint8_t*)0x7fff001ff58b = 0x0;
    *(uint8_t*)0x7fff001ff58a = 0x0;
    *(uint8_t*)0x7fff001ff589 = 0x0;
    *(uint8_t*)0x7fff001ff588 = 0x0;
    *(uint8_t*)0x7fff001ff587 = 0x0;
    *(uint8_t*)0x7fff001ff586 = 0x0;
    *(uint8_t*)0x7fff001ff585 = 0x0;
    *(uint8_t*)0x7fff001ff584 = 0x0;
    *(uint8_t*)0x7fff001ff583 = 0x0;
    *(uint8_t*)0x7fff001ff582 = 0x0;
    *(uint8_t*)0x7fff001ff581 = 0x0;
    *(uint128_t*)0x7fff001ff580 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff59f = 0x0;
    *(uint8_t*)0x7fff001ff59e = 0x0;
    *(uint8_t*)0x7fff001ff59d = 0x0;
    *(uint8_t*)0x7fff001ff59c = 0x0;
    *(uint8_t*)0x7fff001ff59b = 0x0;
    *(uint8_t*)0x7fff001ff59a = 0x0;
    *(uint8_t*)0x7fff001ff599 = 0x0;
    *(uint8_t*)0x7fff001ff598 = 0x0;
    *(uint8_t*)0x7fff001ff597 = 0x0;
    *(uint8_t*)0x7fff001ff596 = 0x0;
    *(uint8_t*)0x7fff001ff595 = 0x0;
    *(uint8_t*)0x7fff001ff594 = 0x0;
    *(uint8_t*)0x7fff001ff593 = 0x0;
    *(uint8_t*)0x7fff001ff592 = 0x0;
    *(uint8_t*)0x7fff001ff591 = 0x0;
    *(uint128_t*)0x7fff001ff590 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff5af = 0x0;
    *(uint8_t*)0x7fff001ff5ae = 0x0;
    *(uint8_t*)0x7fff001ff5ad = 0x0;
    *(uint8_t*)0x7fff001ff5ac = 0x0;
    *(uint8_t*)0x7fff001ff5ab = 0x0;
    *(uint8_t*)0x7fff001ff5aa = 0x0;
    *(uint8_t*)0x7fff001ff5a9 = 0x0;
    *(uint8_t*)0x7fff001ff5a8 = 0x0;
    *(uint8_t*)0x7fff001ff5a7 = 0x0;
    *(uint8_t*)0x7fff001ff5a6 = 0x0;
    *(uint8_t*)0x7fff001ff5a5 = 0x0;
    *(uint8_t*)0x7fff001ff5a4 = 0x0;
    *(uint8_t*)0x7fff001ff5a3 = 0x0;
    *(uint8_t*)0x7fff001ff5a2 = 0x0;
    *(uint8_t*)0x7fff001ff5a1 = 0x0;
    *(uint128_t*)0x7fff001ff5a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff5bf = 0x0;
    *(uint8_t*)0x7fff001ff5be = 0x0;
    *(uint8_t*)0x7fff001ff5bd = 0x0;
    *(uint8_t*)0x7fff001ff5bc = 0x0;
    *(uint8_t*)0x7fff001ff5bb = 0x0;
    *(uint8_t*)0x7fff001ff5ba = 0x0;
    *(uint8_t*)0x7fff001ff5b9 = 0x0;
    *(uint8_t*)0x7fff001ff5b8 = 0x0;
    *(uint8_t*)0x7fff001ff5b7 = 0x0;
    *(uint8_t*)0x7fff001ff5b6 = 0x0;
    *(uint8_t*)0x7fff001ff5b5 = 0x0;
    *(uint8_t*)0x7fff001ff5b4 = 0x0;
    *(uint8_t*)0x7fff001ff5b3 = 0x0;
    *(uint8_t*)0x7fff001ff5b2 = 0x0;
    *(uint8_t*)0x7fff001ff5b1 = 0x0;
    *(uint128_t*)0x7fff001ff5b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff5cf = 0x0;
    *(uint8_t*)0x7fff001ff5ce = 0x0;
    *(uint8_t*)0x7fff001ff5cd = 0x0;
    *(uint8_t*)0x7fff001ff5cc = 0x0;
    *(uint8_t*)0x7fff001ff5cb = 0x0;
    *(uint8_t*)0x7fff001ff5ca = 0x0;
    *(uint8_t*)0x7fff001ff5c9 = 0x0;
    *(uint8_t*)0x7fff001ff5c8 = 0x0;
    *(uint8_t*)0x7fff001ff5c7 = 0x0;
    *(uint8_t*)0x7fff001ff5c6 = 0x0;
    *(uint8_t*)0x7fff001ff5c5 = 0x0;
    *(uint8_t*)0x7fff001ff5c4 = 0x0;
    *(uint8_t*)0x7fff001ff5c3 = 0x0;
    *(uint8_t*)0x7fff001ff5c2 = 0x0;
    *(uint8_t*)0x7fff001ff5c1 = 0x0;
    *(uint128_t*)0x7fff001ff5c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff5df = 0x0;
    *(uint8_t*)0x7fff001ff5de = 0x0;
    *(uint8_t*)0x7fff001ff5dd = 0x0;
    *(uint8_t*)0x7fff001ff5dc = 0x0;
    *(uint8_t*)0x7fff001ff5db = 0x0;
    *(uint8_t*)0x7fff001ff5da = 0x0;
    *(uint8_t*)0x7fff001ff5d9 = 0x0;
    *(uint8_t*)0x7fff001ff5d8 = 0x0;
    *(uint8_t*)0x7fff001ff5d7 = 0x0;
    *(uint8_t*)0x7fff001ff5d6 = 0x0;
    *(uint8_t*)0x7fff001ff5d5 = 0x0;
    *(uint8_t*)0x7fff001ff5d4 = 0x0;
    *(uint8_t*)0x7fff001ff5d3 = 0x0;
    *(uint8_t*)0x7fff001ff5d2 = 0x0;
    *(uint8_t*)0x7fff001ff5d1 = 0x0;
    *(uint128_t*)0x7fff001ff5d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff5ef = 0x0;
    *(uint8_t*)0x7fff001ff5ee = 0x0;
    *(uint8_t*)0x7fff001ff5ed = 0x0;
    *(uint8_t*)0x7fff001ff5ec = 0x0;
    *(uint8_t*)0x7fff001ff5eb = 0x0;
    *(uint8_t*)0x7fff001ff5ea = 0x0;
    *(uint8_t*)0x7fff001ff5e9 = 0x0;
    *(uint8_t*)0x7fff001ff5e8 = 0x0;
    *(uint8_t*)0x7fff001ff5e7 = 0x0;
    *(uint8_t*)0x7fff001ff5e6 = 0x0;
    *(uint8_t*)0x7fff001ff5e5 = 0x0;
    *(uint8_t*)0x7fff001ff5e4 = 0x0;
    *(uint8_t*)0x7fff001ff5e3 = 0x0;
    *(uint8_t*)0x7fff001ff5e2 = 0x0;
    *(uint8_t*)0x7fff001ff5e1 = 0x0;
    *(uint128_t*)0x7fff001ff5e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t446;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff5ff = 0x0;
    *(uint8_t*)0x7fff001ff5fe = 0x0;
    *(uint8_t*)0x7fff001ff5fd = 0x0;
    *(uint8_t*)0x7fff001ff5fc = 0x0;
    *(uint8_t*)0x7fff001ff5fb = 0x0;
    *(uint8_t*)0x7fff001ff5fa = 0x0;
    *(uint8_t*)0x7fff001ff5f9 = 0x0;
    *(uint8_t*)0x7fff001ff5f8 = 0x0;
    *(uint8_t*)0x7fff001ff5f7 = 0x0;
    *(uint8_t*)0x7fff001ff5f6 = 0x0;
    *(uint8_t*)0x7fff001ff5f5 = 0x0;
    *(uint8_t*)0x7fff001ff5f4 = 0x0;
    *(uint8_t*)0x7fff001ff5f3 = 0x0;
    *(uint8_t*)0x7fff001ff5f2 = 0x0;
    *(uint8_t*)0x7fff001ff5f1 = 0x0;
    *(uint128_t*)0x7fff001ff5f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff60f = 0x0;
    *(uint8_t*)0x7fff001ff60e = 0x0;
    *(uint8_t*)0x7fff001ff60d = 0x0;
    *(uint8_t*)0x7fff001ff60c = 0x0;
    *(uint8_t*)0x7fff001ff60b = 0x0;
    *(uint8_t*)0x7fff001ff60a = 0x0;
    *(uint8_t*)0x7fff001ff609 = 0x0;
    *(uint8_t*)0x7fff001ff608 = 0x0;
    *(uint8_t*)0x7fff001ff607 = 0x0;
    *(uint8_t*)0x7fff001ff606 = 0x0;
    *(uint8_t*)0x7fff001ff605 = 0x0;
    *(uint8_t*)0x7fff001ff604 = 0x0;
    *(uint8_t*)0x7fff001ff603 = 0x0;
    *(uint8_t*)0x7fff001ff602 = 0x0;
    *(uint8_t*)0x7fff001ff601 = 0x0;
    *(uint128_t*)0x7fff001ff600 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff61f = 0x0;
    *(uint8_t*)0x7fff001ff61e = 0x0;
    *(uint8_t*)0x7fff001ff61d = 0x0;
    *(uint8_t*)0x7fff001ff61c = 0x0;
    *(uint8_t*)0x7fff001ff61b = 0x0;
    *(uint8_t*)0x7fff001ff61a = 0x0;
    *(uint8_t*)0x7fff001ff619 = 0x0;
    *(uint8_t*)0x7fff001ff618 = 0x0;
    *(uint8_t*)0x7fff001ff617 = 0x0;
    *(uint8_t*)0x7fff001ff616 = 0x0;
    *(uint8_t*)0x7fff001ff615 = 0x0;
    *(uint8_t*)0x7fff001ff614 = 0x0;
    *(uint8_t*)0x7fff001ff613 = 0x0;
    *(uint8_t*)0x7fff001ff612 = 0x0;
    *(uint8_t*)0x7fff001ff611 = 0x0;
    *(uint128_t*)0x7fff001ff610 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff62f = 0x0;
    *(uint8_t*)0x7fff001ff62e = 0x0;
    *(uint8_t*)0x7fff001ff62d = 0x0;
    *(uint8_t*)0x7fff001ff62c = 0x0;
    *(uint8_t*)0x7fff001ff62b = 0x0;
    *(uint8_t*)0x7fff001ff62a = 0x0;
    *(uint8_t*)0x7fff001ff629 = 0x0;
    *(uint8_t*)0x7fff001ff628 = 0x0;
    *(uint8_t*)0x7fff001ff627 = 0x0;
    *(uint8_t*)0x7fff001ff626 = 0x0;
    *(uint8_t*)0x7fff001ff625 = 0x0;
    *(uint8_t*)0x7fff001ff624 = 0x0;
    *(uint8_t*)0x7fff001ff623 = 0x0;
    *(uint8_t*)0x7fff001ff622 = 0x0;
    *(uint8_t*)0x7fff001ff621 = 0x0;
    *(uint128_t*)0x7fff001ff620 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff63f = 0x0;
    *(uint8_t*)0x7fff001ff63e = 0x0;
    *(uint8_t*)0x7fff001ff63d = 0x0;
    *(uint8_t*)0x7fff001ff63c = 0x0;
    *(uint8_t*)0x7fff001ff63b = 0x0;
    *(uint8_t*)0x7fff001ff63a = 0x0;
    *(uint8_t*)0x7fff001ff639 = 0x0;
    *(uint8_t*)0x7fff001ff638 = 0x0;
    *(uint8_t*)0x7fff001ff637 = 0x0;
    *(uint8_t*)0x7fff001ff636 = 0x0;
    *(uint8_t*)0x7fff001ff635 = 0x0;
    *(uint8_t*)0x7fff001ff634 = 0x0;
    *(uint8_t*)0x7fff001ff633 = 0x0;
    *(uint8_t*)0x7fff001ff632 = 0x0;
    *(uint8_t*)0x7fff001ff631 = 0x0;
    *(uint128_t*)0x7fff001ff630 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff64f = 0x0;
    *(uint8_t*)0x7fff001ff64e = 0x0;
    *(uint8_t*)0x7fff001ff64d = 0x0;
    *(uint8_t*)0x7fff001ff64c = 0x0;
    *(uint8_t*)0x7fff001ff64b = 0x0;
    *(uint8_t*)0x7fff001ff64a = 0x0;
    *(uint8_t*)0x7fff001ff649 = 0x0;
    *(uint8_t*)0x7fff001ff648 = 0x0;
    *(uint8_t*)0x7fff001ff647 = 0x0;
    *(uint8_t*)0x7fff001ff646 = 0x0;
    *(uint8_t*)0x7fff001ff645 = 0x0;
    *(uint8_t*)0x7fff001ff644 = 0x0;
    *(uint8_t*)0x7fff001ff643 = 0x0;
    *(uint8_t*)0x7fff001ff642 = 0x0;
    *(uint8_t*)0x7fff001ff641 = 0x0;
    *(uint128_t*)0x7fff001ff640 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff65f = 0x0;
    *(uint8_t*)0x7fff001ff65e = 0x0;
    *(uint8_t*)0x7fff001ff65d = 0x0;
    *(uint8_t*)0x7fff001ff65c = 0x0;
    *(uint8_t*)0x7fff001ff65b = 0x0;
    *(uint8_t*)0x7fff001ff65a = 0x0;
    *(uint8_t*)0x7fff001ff659 = 0x0;
    *(uint8_t*)0x7fff001ff658 = 0x0;
    *(uint8_t*)0x7fff001ff657 = 0x0;
    *(uint8_t*)0x7fff001ff656 = 0x0;
    *(uint8_t*)0x7fff001ff655 = 0x0;
    *(uint8_t*)0x7fff001ff654 = 0x0;
    *(uint8_t*)0x7fff001ff653 = 0x0;
    *(uint8_t*)0x7fff001ff652 = 0x0;
    *(uint8_t*)0x7fff001ff651 = 0x0;
    *(uint128_t*)0x7fff001ff650 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff66f = 0x0;
    *(uint8_t*)0x7fff001ff66e = 0x0;
    *(uint8_t*)0x7fff001ff66d = 0x0;
    *(uint8_t*)0x7fff001ff66c = 0x0;
    *(uint8_t*)0x7fff001ff66b = 0x0;
    *(uint8_t*)0x7fff001ff66a = 0x0;
    *(uint8_t*)0x7fff001ff669 = 0x0;
    *(uint8_t*)0x7fff001ff668 = 0x0;
    *(uint8_t*)0x7fff001ff667 = 0x0;
    *(uint8_t*)0x7fff001ff666 = 0x0;
    *(uint8_t*)0x7fff001ff665 = 0x0;
    *(uint8_t*)0x7fff001ff664 = 0x0;
    *(uint8_t*)0x7fff001ff663 = 0x0;
    *(uint8_t*)0x7fff001ff662 = 0x0;
    *(uint8_t*)0x7fff001ff661 = 0x0;
    *(uint128_t*)0x7fff001ff660 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t447;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff67f = 0x0;
    *(uint8_t*)0x7fff001ff67e = 0x0;
    *(uint8_t*)0x7fff001ff67d = 0x0;
    *(uint8_t*)0x7fff001ff67c = 0x0;
    *(uint8_t*)0x7fff001ff67b = 0x0;
    *(uint8_t*)0x7fff001ff67a = 0x0;
    *(uint8_t*)0x7fff001ff679 = 0x0;
    *(uint8_t*)0x7fff001ff678 = 0x0;
    *(uint8_t*)0x7fff001ff677 = 0x0;
    *(uint8_t*)0x7fff001ff676 = 0x0;
    *(uint8_t*)0x7fff001ff675 = 0x0;
    *(uint8_t*)0x7fff001ff674 = 0x0;
    *(uint8_t*)0x7fff001ff673 = 0x0;
    *(uint8_t*)0x7fff001ff672 = 0x0;
    *(uint8_t*)0x7fff001ff671 = 0x0;
    *(uint128_t*)0x7fff001ff670 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff68f = 0x0;
    *(uint8_t*)0x7fff001ff68e = 0x0;
    *(uint8_t*)0x7fff001ff68d = 0x0;
    *(uint8_t*)0x7fff001ff68c = 0x0;
    *(uint8_t*)0x7fff001ff68b = 0x0;
    *(uint8_t*)0x7fff001ff68a = 0x0;
    *(uint8_t*)0x7fff001ff689 = 0x0;
    *(uint8_t*)0x7fff001ff688 = 0x0;
    *(uint8_t*)0x7fff001ff687 = 0x0;
    *(uint8_t*)0x7fff001ff686 = 0x0;
    *(uint8_t*)0x7fff001ff685 = 0x0;
    *(uint8_t*)0x7fff001ff684 = 0x0;
    *(uint8_t*)0x7fff001ff683 = 0x0;
    *(uint8_t*)0x7fff001ff682 = 0x0;
    *(uint8_t*)0x7fff001ff681 = 0x0;
    *(uint128_t*)0x7fff001ff680 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff69f = 0x0;
    *(uint8_t*)0x7fff001ff69e = 0x0;
    *(uint8_t*)0x7fff001ff69d = 0x0;
    *(uint8_t*)0x7fff001ff69c = 0x0;
    *(uint8_t*)0x7fff001ff69b = 0x0;
    *(uint8_t*)0x7fff001ff69a = 0x0;
    *(uint8_t*)0x7fff001ff699 = 0x0;
    *(uint8_t*)0x7fff001ff698 = 0x0;
    *(uint8_t*)0x7fff001ff697 = 0x0;
    *(uint8_t*)0x7fff001ff696 = 0x0;
    *(uint8_t*)0x7fff001ff695 = 0x0;
    *(uint8_t*)0x7fff001ff694 = 0x0;
    *(uint8_t*)0x7fff001ff693 = 0x0;
    *(uint8_t*)0x7fff001ff692 = 0x0;
    *(uint8_t*)0x7fff001ff691 = 0x0;
    *(uint128_t*)0x7fff001ff690 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff6af = 0x0;
    *(uint8_t*)0x7fff001ff6ae = 0x0;
    *(uint8_t*)0x7fff001ff6ad = 0x0;
    *(uint8_t*)0x7fff001ff6ac = 0x0;
    *(uint8_t*)0x7fff001ff6ab = 0x0;
    *(uint8_t*)0x7fff001ff6aa = 0x0;
    *(uint8_t*)0x7fff001ff6a9 = 0x0;
    *(uint8_t*)0x7fff001ff6a8 = 0x0;
    *(uint8_t*)0x7fff001ff6a7 = 0x0;
    *(uint8_t*)0x7fff001ff6a6 = 0x0;
    *(uint8_t*)0x7fff001ff6a5 = 0x0;
    *(uint8_t*)0x7fff001ff6a4 = 0x0;
    *(uint8_t*)0x7fff001ff6a3 = 0x0;
    *(uint8_t*)0x7fff001ff6a2 = 0x0;
    *(uint8_t*)0x7fff001ff6a1 = 0x0;
    *(uint128_t*)0x7fff001ff6a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff6bf = 0x0;
    *(uint8_t*)0x7fff001ff6be = 0x0;
    *(uint8_t*)0x7fff001ff6bd = 0x0;
    *(uint8_t*)0x7fff001ff6bc = 0x0;
    *(uint8_t*)0x7fff001ff6bb = 0x0;
    *(uint8_t*)0x7fff001ff6ba = 0x0;
    *(uint8_t*)0x7fff001ff6b9 = 0x0;
    *(uint8_t*)0x7fff001ff6b8 = 0x0;
    *(uint8_t*)0x7fff001ff6b7 = 0x0;
    *(uint8_t*)0x7fff001ff6b6 = 0x0;
    *(uint8_t*)0x7fff001ff6b5 = 0x0;
    *(uint8_t*)0x7fff001ff6b4 = 0x0;
    *(uint8_t*)0x7fff001ff6b3 = 0x0;
    *(uint8_t*)0x7fff001ff6b2 = 0x0;
    *(uint8_t*)0x7fff001ff6b1 = 0x0;
    *(uint128_t*)0x7fff001ff6b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff6cf = 0x0;
    *(uint8_t*)0x7fff001ff6ce = 0x0;
    *(uint8_t*)0x7fff001ff6cd = 0x0;
    *(uint8_t*)0x7fff001ff6cc = 0x0;
    *(uint8_t*)0x7fff001ff6cb = 0x0;
    *(uint8_t*)0x7fff001ff6ca = 0x0;
    *(uint8_t*)0x7fff001ff6c9 = 0x0;
    *(uint8_t*)0x7fff001ff6c8 = 0x0;
    *(uint8_t*)0x7fff001ff6c7 = 0x0;
    *(uint8_t*)0x7fff001ff6c6 = 0x0;
    *(uint8_t*)0x7fff001ff6c5 = 0x0;
    *(uint8_t*)0x7fff001ff6c4 = 0x0;
    *(uint8_t*)0x7fff001ff6c3 = 0x0;
    *(uint8_t*)0x7fff001ff6c2 = 0x0;
    *(uint8_t*)0x7fff001ff6c1 = 0x0;
    *(uint128_t*)0x7fff001ff6c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff6df = 0x0;
    *(uint8_t*)0x7fff001ff6de = 0x0;
    *(uint8_t*)0x7fff001ff6dd = 0x0;
    *(uint8_t*)0x7fff001ff6dc = 0x0;
    *(uint8_t*)0x7fff001ff6db = 0x0;
    *(uint8_t*)0x7fff001ff6da = 0x0;
    *(uint8_t*)0x7fff001ff6d9 = 0x0;
    *(uint8_t*)0x7fff001ff6d8 = 0x0;
    *(uint8_t*)0x7fff001ff6d7 = 0x0;
    *(uint8_t*)0x7fff001ff6d6 = 0x0;
    *(uint8_t*)0x7fff001ff6d5 = 0x0;
    *(uint8_t*)0x7fff001ff6d4 = 0x0;
    *(uint8_t*)0x7fff001ff6d3 = 0x0;
    *(uint8_t*)0x7fff001ff6d2 = 0x0;
    *(uint8_t*)0x7fff001ff6d1 = 0x0;
    *(uint128_t*)0x7fff001ff6d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff6ef = 0x0;
    *(uint8_t*)0x7fff001ff6ee = 0x0;
    *(uint8_t*)0x7fff001ff6ed = 0x0;
    *(uint8_t*)0x7fff001ff6ec = 0x0;
    *(uint8_t*)0x7fff001ff6eb = 0x0;
    *(uint8_t*)0x7fff001ff6ea = 0x0;
    *(uint8_t*)0x7fff001ff6e9 = 0x0;
    *(uint8_t*)0x7fff001ff6e8 = 0x0;
    *(uint8_t*)0x7fff001ff6e7 = 0x0;
    *(uint8_t*)0x7fff001ff6e6 = 0x0;
    *(uint8_t*)0x7fff001ff6e5 = 0x0;
    *(uint8_t*)0x7fff001ff6e4 = 0x0;
    *(uint8_t*)0x7fff001ff6e3 = 0x0;
    *(uint8_t*)0x7fff001ff6e2 = 0x0;
    *(uint8_t*)0x7fff001ff6e1 = 0x0;
    *(uint128_t*)0x7fff001ff6e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t448;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff6ff = 0x0;
    *(uint8_t*)0x7fff001ff6fe = 0x0;
    *(uint8_t*)0x7fff001ff6fd = 0x0;
    *(uint8_t*)0x7fff001ff6fc = 0x0;
    *(uint8_t*)0x7fff001ff6fb = 0x0;
    *(uint8_t*)0x7fff001ff6fa = 0x0;
    *(uint8_t*)0x7fff001ff6f9 = 0x0;
    *(uint8_t*)0x7fff001ff6f8 = 0x0;
    *(uint8_t*)0x7fff001ff6f7 = 0x0;
    *(uint8_t*)0x7fff001ff6f6 = 0x0;
    *(uint8_t*)0x7fff001ff6f5 = 0x0;
    *(uint8_t*)0x7fff001ff6f4 = 0x0;
    *(uint8_t*)0x7fff001ff6f3 = 0x0;
    *(uint8_t*)0x7fff001ff6f2 = 0x0;
    *(uint8_t*)0x7fff001ff6f1 = 0x0;
    *(uint128_t*)0x7fff001ff6f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff70f = 0x0;
    *(uint8_t*)0x7fff001ff70e = 0x0;
    *(uint8_t*)0x7fff001ff70d = 0x0;
    *(uint8_t*)0x7fff001ff70c = 0x0;
    *(uint8_t*)0x7fff001ff70b = 0x0;
    *(uint8_t*)0x7fff001ff70a = 0x0;
    *(uint8_t*)0x7fff001ff709 = 0x0;
    *(uint8_t*)0x7fff001ff708 = 0x0;
    *(uint8_t*)0x7fff001ff707 = 0x0;
    *(uint8_t*)0x7fff001ff706 = 0x0;
    *(uint8_t*)0x7fff001ff705 = 0x0;
    *(uint8_t*)0x7fff001ff704 = 0x0;
    *(uint8_t*)0x7fff001ff703 = 0x0;
    *(uint8_t*)0x7fff001ff702 = 0x0;
    *(uint8_t*)0x7fff001ff701 = 0x0;
    *(uint128_t*)0x7fff001ff700 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff71f = 0x0;
    *(uint8_t*)0x7fff001ff71e = 0x0;
    *(uint8_t*)0x7fff001ff71d = 0x0;
    *(uint8_t*)0x7fff001ff71c = 0x0;
    *(uint8_t*)0x7fff001ff71b = 0x0;
    *(uint8_t*)0x7fff001ff71a = 0x0;
    *(uint8_t*)0x7fff001ff719 = 0x0;
    *(uint8_t*)0x7fff001ff718 = 0x0;
    *(uint8_t*)0x7fff001ff717 = 0x0;
    *(uint8_t*)0x7fff001ff716 = 0x0;
    *(uint8_t*)0x7fff001ff715 = 0x0;
    *(uint8_t*)0x7fff001ff714 = 0x0;
    *(uint8_t*)0x7fff001ff713 = 0x0;
    *(uint8_t*)0x7fff001ff712 = 0x0;
    *(uint8_t*)0x7fff001ff711 = 0x0;
    *(uint128_t*)0x7fff001ff710 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff72f = 0x0;
    *(uint8_t*)0x7fff001ff72e = 0x0;
    *(uint8_t*)0x7fff001ff72d = 0x0;
    *(uint8_t*)0x7fff001ff72c = 0x0;
    *(uint8_t*)0x7fff001ff72b = 0x0;
    *(uint8_t*)0x7fff001ff72a = 0x0;
    *(uint8_t*)0x7fff001ff729 = 0x0;
    *(uint8_t*)0x7fff001ff728 = 0x0;
    *(uint8_t*)0x7fff001ff727 = 0x0;
    *(uint8_t*)0x7fff001ff726 = 0x0;
    *(uint8_t*)0x7fff001ff725 = 0x0;
    *(uint8_t*)0x7fff001ff724 = 0x0;
    *(uint8_t*)0x7fff001ff723 = 0x0;
    *(uint8_t*)0x7fff001ff722 = 0x0;
    *(uint8_t*)0x7fff001ff721 = 0x0;
    *(uint128_t*)0x7fff001ff720 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff73f = 0x0;
    *(uint8_t*)0x7fff001ff73e = 0x0;
    *(uint8_t*)0x7fff001ff73d = 0x0;
    *(uint8_t*)0x7fff001ff73c = 0x0;
    *(uint8_t*)0x7fff001ff73b = 0x0;
    *(uint8_t*)0x7fff001ff73a = 0x0;
    *(uint8_t*)0x7fff001ff739 = 0x0;
    *(uint8_t*)0x7fff001ff738 = 0x0;
    *(uint8_t*)0x7fff001ff737 = 0x0;
    *(uint8_t*)0x7fff001ff736 = 0x0;
    *(uint8_t*)0x7fff001ff735 = 0x0;
    *(uint8_t*)0x7fff001ff734 = 0x0;
    *(uint8_t*)0x7fff001ff733 = 0x0;
    *(uint8_t*)0x7fff001ff732 = 0x0;
    *(uint8_t*)0x7fff001ff731 = 0x0;
    *(uint128_t*)0x7fff001ff730 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff74f = 0x0;
    *(uint8_t*)0x7fff001ff74e = 0x0;
    *(uint8_t*)0x7fff001ff74d = 0x0;
    *(uint8_t*)0x7fff001ff74c = 0x0;
    *(uint8_t*)0x7fff001ff74b = 0x0;
    *(uint8_t*)0x7fff001ff74a = 0x0;
    *(uint8_t*)0x7fff001ff749 = 0x0;
    *(uint8_t*)0x7fff001ff748 = 0x0;
    *(uint8_t*)0x7fff001ff747 = 0x0;
    *(uint8_t*)0x7fff001ff746 = 0x0;
    *(uint8_t*)0x7fff001ff745 = 0x0;
    *(uint8_t*)0x7fff001ff744 = 0x0;
    *(uint8_t*)0x7fff001ff743 = 0x0;
    *(uint8_t*)0x7fff001ff742 = 0x0;
    *(uint8_t*)0x7fff001ff741 = 0x0;
    *(uint128_t*)0x7fff001ff740 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff75f = 0x0;
    *(uint8_t*)0x7fff001ff75e = 0x0;
    *(uint8_t*)0x7fff001ff75d = 0x0;
    *(uint8_t*)0x7fff001ff75c = 0x0;
    *(uint8_t*)0x7fff001ff75b = 0x0;
    *(uint8_t*)0x7fff001ff75a = 0x0;
    *(uint8_t*)0x7fff001ff759 = 0x0;
    *(uint8_t*)0x7fff001ff758 = 0x0;
    *(uint8_t*)0x7fff001ff757 = 0x0;
    *(uint8_t*)0x7fff001ff756 = 0x0;
    *(uint8_t*)0x7fff001ff755 = 0x0;
    *(uint8_t*)0x7fff001ff754 = 0x0;
    *(uint8_t*)0x7fff001ff753 = 0x0;
    *(uint8_t*)0x7fff001ff752 = 0x0;
    *(uint8_t*)0x7fff001ff751 = 0x0;
    *(uint128_t*)0x7fff001ff750 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff76f = 0x0;
    *(uint8_t*)0x7fff001ff76e = 0x0;
    *(uint8_t*)0x7fff001ff76d = 0x0;
    *(uint8_t*)0x7fff001ff76c = 0x0;
    *(uint8_t*)0x7fff001ff76b = 0x0;
    *(uint8_t*)0x7fff001ff76a = 0x0;
    *(uint8_t*)0x7fff001ff769 = 0x0;
    *(uint8_t*)0x7fff001ff768 = 0x0;
    *(uint8_t*)0x7fff001ff767 = 0x0;
    *(uint8_t*)0x7fff001ff766 = 0x0;
    *(uint8_t*)0x7fff001ff765 = 0x0;
    *(uint8_t*)0x7fff001ff764 = 0x0;
    *(uint8_t*)0x7fff001ff763 = 0x0;
    *(uint8_t*)0x7fff001ff762 = 0x0;
    *(uint8_t*)0x7fff001ff761 = 0x0;
    *(uint128_t*)0x7fff001ff760 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t449;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff77f = 0x0;
    *(uint8_t*)0x7fff001ff77e = 0x0;
    *(uint8_t*)0x7fff001ff77d = 0x0;
    *(uint8_t*)0x7fff001ff77c = 0x0;
    *(uint8_t*)0x7fff001ff77b = 0x0;
    *(uint8_t*)0x7fff001ff77a = 0x0;
    *(uint8_t*)0x7fff001ff779 = 0x0;
    *(uint8_t*)0x7fff001ff778 = 0x0;
    *(uint8_t*)0x7fff001ff777 = 0x0;
    *(uint8_t*)0x7fff001ff776 = 0x0;
    *(uint8_t*)0x7fff001ff775 = 0x0;
    *(uint8_t*)0x7fff001ff774 = 0x0;
    *(uint8_t*)0x7fff001ff773 = 0x0;
    *(uint8_t*)0x7fff001ff772 = 0x0;
    *(uint8_t*)0x7fff001ff771 = 0x0;
    *(uint128_t*)0x7fff001ff770 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff78f = 0x0;
    *(uint8_t*)0x7fff001ff78e = 0x0;
    *(uint8_t*)0x7fff001ff78d = 0x0;
    *(uint8_t*)0x7fff001ff78c = 0x0;
    *(uint8_t*)0x7fff001ff78b = 0x0;
    *(uint8_t*)0x7fff001ff78a = 0x0;
    *(uint8_t*)0x7fff001ff789 = 0x0;
    *(uint8_t*)0x7fff001ff788 = 0x0;
    *(uint8_t*)0x7fff001ff787 = 0x0;
    *(uint8_t*)0x7fff001ff786 = 0x0;
    *(uint8_t*)0x7fff001ff785 = 0x0;
    *(uint8_t*)0x7fff001ff784 = 0x0;
    *(uint8_t*)0x7fff001ff783 = 0x0;
    *(uint8_t*)0x7fff001ff782 = 0x0;
    *(uint8_t*)0x7fff001ff781 = 0x0;
    *(uint128_t*)0x7fff001ff780 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff79f = 0x0;
    *(uint8_t*)0x7fff001ff79e = 0x0;
    *(uint8_t*)0x7fff001ff79d = 0x0;
    *(uint8_t*)0x7fff001ff79c = 0x0;
    *(uint8_t*)0x7fff001ff79b = 0x0;
    *(uint8_t*)0x7fff001ff79a = 0x0;
    *(uint8_t*)0x7fff001ff799 = 0x0;
    *(uint8_t*)0x7fff001ff798 = 0x0;
    *(uint8_t*)0x7fff001ff797 = 0x0;
    *(uint8_t*)0x7fff001ff796 = 0x0;
    *(uint8_t*)0x7fff001ff795 = 0x0;
    *(uint8_t*)0x7fff001ff794 = 0x0;
    *(uint8_t*)0x7fff001ff793 = 0x0;
    *(uint8_t*)0x7fff001ff792 = 0x0;
    *(uint8_t*)0x7fff001ff791 = 0x0;
    *(uint128_t*)0x7fff001ff790 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff7af = 0x0;
    *(uint8_t*)0x7fff001ff7ae = 0x0;
    *(uint8_t*)0x7fff001ff7ad = 0x0;
    *(uint8_t*)0x7fff001ff7ac = 0x0;
    *(uint8_t*)0x7fff001ff7ab = 0x0;
    *(uint8_t*)0x7fff001ff7aa = 0x0;
    *(uint8_t*)0x7fff001ff7a9 = 0x0;
    *(uint8_t*)0x7fff001ff7a8 = 0x0;
    *(uint8_t*)0x7fff001ff7a7 = 0x0;
    *(uint8_t*)0x7fff001ff7a6 = 0x0;
    *(uint8_t*)0x7fff001ff7a5 = 0x0;
    *(uint8_t*)0x7fff001ff7a4 = 0x0;
    *(uint8_t*)0x7fff001ff7a3 = 0x0;
    *(uint8_t*)0x7fff001ff7a2 = 0x0;
    *(uint8_t*)0x7fff001ff7a1 = 0x0;
    *(uint128_t*)0x7fff001ff7a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff7bf = 0x0;
    *(uint8_t*)0x7fff001ff7be = 0x0;
    *(uint8_t*)0x7fff001ff7bd = 0x0;
    *(uint8_t*)0x7fff001ff7bc = 0x0;
    *(uint8_t*)0x7fff001ff7bb = 0x0;
    *(uint8_t*)0x7fff001ff7ba = 0x0;
    *(uint8_t*)0x7fff001ff7b9 = 0x0;
    *(uint8_t*)0x7fff001ff7b8 = 0x0;
    *(uint8_t*)0x7fff001ff7b7 = 0x0;
    *(uint8_t*)0x7fff001ff7b6 = 0x0;
    *(uint8_t*)0x7fff001ff7b5 = 0x0;
    *(uint8_t*)0x7fff001ff7b4 = 0x0;
    *(uint8_t*)0x7fff001ff7b3 = 0x0;
    *(uint8_t*)0x7fff001ff7b2 = 0x0;
    *(uint8_t*)0x7fff001ff7b1 = 0x0;
    *(uint128_t*)0x7fff001ff7b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff7cf = 0x0;
    *(uint8_t*)0x7fff001ff7ce = 0x0;
    *(uint8_t*)0x7fff001ff7cd = 0x0;
    *(uint8_t*)0x7fff001ff7cc = 0x0;
    *(uint8_t*)0x7fff001ff7cb = 0x0;
    *(uint8_t*)0x7fff001ff7ca = 0x0;
    *(uint8_t*)0x7fff001ff7c9 = 0x0;
    *(uint8_t*)0x7fff001ff7c8 = 0x0;
    *(uint8_t*)0x7fff001ff7c7 = 0x0;
    *(uint8_t*)0x7fff001ff7c6 = 0x0;
    *(uint8_t*)0x7fff001ff7c5 = 0x0;
    *(uint8_t*)0x7fff001ff7c4 = 0x0;
    *(uint8_t*)0x7fff001ff7c3 = 0x0;
    *(uint8_t*)0x7fff001ff7c2 = 0x0;
    *(uint8_t*)0x7fff001ff7c1 = 0x0;
    *(uint128_t*)0x7fff001ff7c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff7df = 0x0;
    *(uint8_t*)0x7fff001ff7de = 0x0;
    *(uint8_t*)0x7fff001ff7dd = 0x0;
    *(uint8_t*)0x7fff001ff7dc = 0x0;
    *(uint8_t*)0x7fff001ff7db = 0x0;
    *(uint8_t*)0x7fff001ff7da = 0x0;
    *(uint8_t*)0x7fff001ff7d9 = 0x0;
    *(uint8_t*)0x7fff001ff7d8 = 0x0;
    *(uint8_t*)0x7fff001ff7d7 = 0x0;
    *(uint8_t*)0x7fff001ff7d6 = 0x0;
    *(uint8_t*)0x7fff001ff7d5 = 0x0;
    *(uint8_t*)0x7fff001ff7d4 = 0x0;
    *(uint8_t*)0x7fff001ff7d3 = 0x0;
    *(uint8_t*)0x7fff001ff7d2 = 0x0;
    *(uint8_t*)0x7fff001ff7d1 = 0x0;
    *(uint128_t*)0x7fff001ff7d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff7ef = 0x0;
    *(uint8_t*)0x7fff001ff7ee = 0x0;
    *(uint8_t*)0x7fff001ff7ed = 0x0;
    *(uint8_t*)0x7fff001ff7ec = 0x0;
    *(uint8_t*)0x7fff001ff7eb = 0x0;
    *(uint8_t*)0x7fff001ff7ea = 0x0;
    *(uint8_t*)0x7fff001ff7e9 = 0x0;
    *(uint8_t*)0x7fff001ff7e8 = 0x0;
    *(uint8_t*)0x7fff001ff7e7 = 0x0;
    *(uint8_t*)0x7fff001ff7e6 = 0x0;
    *(uint8_t*)0x7fff001ff7e5 = 0x0;
    *(uint8_t*)0x7fff001ff7e4 = 0x0;
    *(uint8_t*)0x7fff001ff7e3 = 0x0;
    *(uint8_t*)0x7fff001ff7e2 = 0x0;
    *(uint8_t*)0x7fff001ff7e1 = 0x0;
    *(uint128_t*)0x7fff001ff7e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t450;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff7ff = 0x0;
    *(uint8_t*)0x7fff001ff7fe = 0x0;
    *(uint8_t*)0x7fff001ff7fd = 0x0;
    *(uint8_t*)0x7fff001ff7fc = 0x0;
    *(uint8_t*)0x7fff001ff7fb = 0x0;
    *(uint8_t*)0x7fff001ff7fa = 0x0;
    *(uint8_t*)0x7fff001ff7f9 = 0x0;
    *(uint8_t*)0x7fff001ff7f8 = 0x0;
    *(uint8_t*)0x7fff001ff7f7 = 0x0;
    *(uint8_t*)0x7fff001ff7f6 = 0x0;
    *(uint8_t*)0x7fff001ff7f5 = 0x0;
    *(uint8_t*)0x7fff001ff7f4 = 0x0;
    *(uint8_t*)0x7fff001ff7f3 = 0x0;
    *(uint8_t*)0x7fff001ff7f2 = 0x0;
    *(uint8_t*)0x7fff001ff7f1 = 0x0;
    *(uint128_t*)0x7fff001ff7f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff80f = 0x0;
    *(uint8_t*)0x7fff001ff80e = 0x0;
    *(uint8_t*)0x7fff001ff80d = 0x0;
    *(uint8_t*)0x7fff001ff80c = 0x0;
    *(uint8_t*)0x7fff001ff80b = 0x0;
    *(uint8_t*)0x7fff001ff80a = 0x0;
    *(uint8_t*)0x7fff001ff809 = 0x0;
    *(uint8_t*)0x7fff001ff808 = 0x0;
    *(uint8_t*)0x7fff001ff807 = 0x0;
    *(uint8_t*)0x7fff001ff806 = 0x0;
    *(uint8_t*)0x7fff001ff805 = 0x0;
    *(uint8_t*)0x7fff001ff804 = 0x0;
    *(uint8_t*)0x7fff001ff803 = 0x0;
    *(uint8_t*)0x7fff001ff802 = 0x0;
    *(uint8_t*)0x7fff001ff801 = 0x0;
    *(uint128_t*)0x7fff001ff800 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff81f = 0x0;
    *(uint8_t*)0x7fff001ff81e = 0x0;
    *(uint8_t*)0x7fff001ff81d = 0x0;
    *(uint8_t*)0x7fff001ff81c = 0x0;
    *(uint8_t*)0x7fff001ff81b = 0x0;
    *(uint8_t*)0x7fff001ff81a = 0x0;
    *(uint8_t*)0x7fff001ff819 = 0x0;
    *(uint8_t*)0x7fff001ff818 = 0x0;
    *(uint8_t*)0x7fff001ff817 = 0x0;
    *(uint8_t*)0x7fff001ff816 = 0x0;
    *(uint8_t*)0x7fff001ff815 = 0x0;
    *(uint8_t*)0x7fff001ff814 = 0x0;
    *(uint8_t*)0x7fff001ff813 = 0x0;
    *(uint8_t*)0x7fff001ff812 = 0x0;
    *(uint8_t*)0x7fff001ff811 = 0x0;
    *(uint128_t*)0x7fff001ff810 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff82f = 0x0;
    *(uint8_t*)0x7fff001ff82e = 0x0;
    *(uint8_t*)0x7fff001ff82d = 0x0;
    *(uint8_t*)0x7fff001ff82c = 0x0;
    *(uint8_t*)0x7fff001ff82b = 0x0;
    *(uint8_t*)0x7fff001ff82a = 0x0;
    *(uint8_t*)0x7fff001ff829 = 0x0;
    *(uint8_t*)0x7fff001ff828 = 0x0;
    *(uint8_t*)0x7fff001ff827 = 0x0;
    *(uint8_t*)0x7fff001ff826 = 0x0;
    *(uint8_t*)0x7fff001ff825 = 0x0;
    *(uint8_t*)0x7fff001ff824 = 0x0;
    *(uint8_t*)0x7fff001ff823 = 0x0;
    *(uint8_t*)0x7fff001ff822 = 0x0;
    *(uint8_t*)0x7fff001ff821 = 0x0;
    *(uint128_t*)0x7fff001ff820 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff83f = 0x0;
    *(uint8_t*)0x7fff001ff83e = 0x0;
    *(uint8_t*)0x7fff001ff83d = 0x0;
    *(uint8_t*)0x7fff001ff83c = 0x0;
    *(uint8_t*)0x7fff001ff83b = 0x0;
    *(uint8_t*)0x7fff001ff83a = 0x0;
    *(uint8_t*)0x7fff001ff839 = 0x0;
    *(uint8_t*)0x7fff001ff838 = 0x0;
    *(uint8_t*)0x7fff001ff837 = 0x0;
    *(uint8_t*)0x7fff001ff836 = 0x0;
    *(uint8_t*)0x7fff001ff835 = 0x0;
    *(uint8_t*)0x7fff001ff834 = 0x0;
    *(uint8_t*)0x7fff001ff833 = 0x0;
    *(uint8_t*)0x7fff001ff832 = 0x0;
    *(uint8_t*)0x7fff001ff831 = 0x0;
    *(uint128_t*)0x7fff001ff830 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff84f = 0x0;
    *(uint8_t*)0x7fff001ff84e = 0x0;
    *(uint8_t*)0x7fff001ff84d = 0x0;
    *(uint8_t*)0x7fff001ff84c = 0x0;
    *(uint8_t*)0x7fff001ff84b = 0x0;
    *(uint8_t*)0x7fff001ff84a = 0x0;
    *(uint8_t*)0x7fff001ff849 = 0x0;
    *(uint8_t*)0x7fff001ff848 = 0x0;
    *(uint8_t*)0x7fff001ff847 = 0x0;
    *(uint8_t*)0x7fff001ff846 = 0x0;
    *(uint8_t*)0x7fff001ff845 = 0x0;
    *(uint8_t*)0x7fff001ff844 = 0x0;
    *(uint8_t*)0x7fff001ff843 = 0x0;
    *(uint8_t*)0x7fff001ff842 = 0x0;
    *(uint8_t*)0x7fff001ff841 = 0x0;
    *(uint128_t*)0x7fff001ff840 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff85f = 0x0;
    *(uint8_t*)0x7fff001ff85e = 0x0;
    *(uint8_t*)0x7fff001ff85d = 0x0;
    *(uint8_t*)0x7fff001ff85c = 0x0;
    *(uint8_t*)0x7fff001ff85b = 0x0;
    *(uint8_t*)0x7fff001ff85a = 0x0;
    *(uint8_t*)0x7fff001ff859 = 0x0;
    *(uint8_t*)0x7fff001ff858 = 0x0;
    *(uint8_t*)0x7fff001ff857 = 0x0;
    *(uint8_t*)0x7fff001ff856 = 0x0;
    *(uint8_t*)0x7fff001ff855 = 0x0;
    *(uint8_t*)0x7fff001ff854 = 0x0;
    *(uint8_t*)0x7fff001ff853 = 0x0;
    *(uint8_t*)0x7fff001ff852 = 0x0;
    *(uint8_t*)0x7fff001ff851 = 0x0;
    *(uint128_t*)0x7fff001ff850 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff86f = 0x0;
    *(uint8_t*)0x7fff001ff86e = 0x0;
    *(uint8_t*)0x7fff001ff86d = 0x0;
    *(uint8_t*)0x7fff001ff86c = 0x0;
    *(uint8_t*)0x7fff001ff86b = 0x0;
    *(uint8_t*)0x7fff001ff86a = 0x0;
    *(uint8_t*)0x7fff001ff869 = 0x0;
    *(uint8_t*)0x7fff001ff868 = 0x0;
    *(uint8_t*)0x7fff001ff867 = 0x0;
    *(uint8_t*)0x7fff001ff866 = 0x0;
    *(uint8_t*)0x7fff001ff865 = 0x0;
    *(uint8_t*)0x7fff001ff864 = 0x0;
    *(uint8_t*)0x7fff001ff863 = 0x0;
    *(uint8_t*)0x7fff001ff862 = 0x0;
    *(uint8_t*)0x7fff001ff861 = 0x0;
    *(uint128_t*)0x7fff001ff860 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t451;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff87f = 0x0;
    *(uint8_t*)0x7fff001ff87e = 0x0;
    *(uint8_t*)0x7fff001ff87d = 0x0;
    *(uint8_t*)0x7fff001ff87c = 0x0;
    *(uint8_t*)0x7fff001ff87b = 0x0;
    *(uint8_t*)0x7fff001ff87a = 0x0;
    *(uint8_t*)0x7fff001ff879 = 0x0;
    *(uint8_t*)0x7fff001ff878 = 0x0;
    *(uint8_t*)0x7fff001ff877 = 0x0;
    *(uint8_t*)0x7fff001ff876 = 0x0;
    *(uint8_t*)0x7fff001ff875 = 0x0;
    *(uint8_t*)0x7fff001ff874 = 0x0;
    *(uint8_t*)0x7fff001ff873 = 0x0;
    *(uint8_t*)0x7fff001ff872 = 0x0;
    *(uint8_t*)0x7fff001ff871 = 0x0;
    *(uint128_t*)0x7fff001ff870 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff88f = 0x0;
    *(uint8_t*)0x7fff001ff88e = 0x0;
    *(uint8_t*)0x7fff001ff88d = 0x0;
    *(uint8_t*)0x7fff001ff88c = 0x0;
    *(uint8_t*)0x7fff001ff88b = 0x0;
    *(uint8_t*)0x7fff001ff88a = 0x0;
    *(uint8_t*)0x7fff001ff889 = 0x0;
    *(uint8_t*)0x7fff001ff888 = 0x0;
    *(uint8_t*)0x7fff001ff887 = 0x0;
    *(uint8_t*)0x7fff001ff886 = 0x0;
    *(uint8_t*)0x7fff001ff885 = 0x0;
    *(uint8_t*)0x7fff001ff884 = 0x0;
    *(uint8_t*)0x7fff001ff883 = 0x0;
    *(uint8_t*)0x7fff001ff882 = 0x0;
    *(uint8_t*)0x7fff001ff881 = 0x0;
    *(uint128_t*)0x7fff001ff880 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff89f = 0x0;
    *(uint8_t*)0x7fff001ff89e = 0x0;
    *(uint8_t*)0x7fff001ff89d = 0x0;
    *(uint8_t*)0x7fff001ff89c = 0x0;
    *(uint8_t*)0x7fff001ff89b = 0x0;
    *(uint8_t*)0x7fff001ff89a = 0x0;
    *(uint8_t*)0x7fff001ff899 = 0x0;
    *(uint8_t*)0x7fff001ff898 = 0x0;
    *(uint8_t*)0x7fff001ff897 = 0x0;
    *(uint8_t*)0x7fff001ff896 = 0x0;
    *(uint8_t*)0x7fff001ff895 = 0x0;
    *(uint8_t*)0x7fff001ff894 = 0x0;
    *(uint8_t*)0x7fff001ff893 = 0x0;
    *(uint8_t*)0x7fff001ff892 = 0x0;
    *(uint8_t*)0x7fff001ff891 = 0x0;
    *(uint128_t*)0x7fff001ff890 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff8af = 0x0;
    *(uint8_t*)0x7fff001ff8ae = 0x0;
    *(uint8_t*)0x7fff001ff8ad = 0x0;
    *(uint8_t*)0x7fff001ff8ac = 0x0;
    *(uint8_t*)0x7fff001ff8ab = 0x0;
    *(uint8_t*)0x7fff001ff8aa = 0x0;
    *(uint8_t*)0x7fff001ff8a9 = 0x0;
    *(uint8_t*)0x7fff001ff8a8 = 0x0;
    *(uint8_t*)0x7fff001ff8a7 = 0x0;
    *(uint8_t*)0x7fff001ff8a6 = 0x0;
    *(uint8_t*)0x7fff001ff8a5 = 0x0;
    *(uint8_t*)0x7fff001ff8a4 = 0x0;
    *(uint8_t*)0x7fff001ff8a3 = 0x0;
    *(uint8_t*)0x7fff001ff8a2 = 0x0;
    *(uint8_t*)0x7fff001ff8a1 = 0x0;
    *(uint128_t*)0x7fff001ff8a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff8bf = 0x0;
    *(uint8_t*)0x7fff001ff8be = 0x0;
    *(uint8_t*)0x7fff001ff8bd = 0x0;
    *(uint8_t*)0x7fff001ff8bc = 0x0;
    *(uint8_t*)0x7fff001ff8bb = 0x0;
    *(uint8_t*)0x7fff001ff8ba = 0x0;
    *(uint8_t*)0x7fff001ff8b9 = 0x0;
    *(uint8_t*)0x7fff001ff8b8 = 0x0;
    *(uint8_t*)0x7fff001ff8b7 = 0x0;
    *(uint8_t*)0x7fff001ff8b6 = 0x0;
    *(uint8_t*)0x7fff001ff8b5 = 0x0;
    *(uint8_t*)0x7fff001ff8b4 = 0x0;
    *(uint8_t*)0x7fff001ff8b3 = 0x0;
    *(uint8_t*)0x7fff001ff8b2 = 0x0;
    *(uint8_t*)0x7fff001ff8b1 = 0x0;
    *(uint128_t*)0x7fff001ff8b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff8cf = 0x0;
    *(uint8_t*)0x7fff001ff8ce = 0x0;
    *(uint8_t*)0x7fff001ff8cd = 0x0;
    *(uint8_t*)0x7fff001ff8cc = 0x0;
    *(uint8_t*)0x7fff001ff8cb = 0x0;
    *(uint8_t*)0x7fff001ff8ca = 0x0;
    *(uint8_t*)0x7fff001ff8c9 = 0x0;
    *(uint8_t*)0x7fff001ff8c8 = 0x0;
    *(uint8_t*)0x7fff001ff8c7 = 0x0;
    *(uint8_t*)0x7fff001ff8c6 = 0x0;
    *(uint8_t*)0x7fff001ff8c5 = 0x0;
    *(uint8_t*)0x7fff001ff8c4 = 0x0;
    *(uint8_t*)0x7fff001ff8c3 = 0x0;
    *(uint8_t*)0x7fff001ff8c2 = 0x0;
    *(uint8_t*)0x7fff001ff8c1 = 0x0;
    *(uint128_t*)0x7fff001ff8c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff8df = 0x0;
    *(uint8_t*)0x7fff001ff8de = 0x0;
    *(uint8_t*)0x7fff001ff8dd = 0x0;
    *(uint8_t*)0x7fff001ff8dc = 0x0;
    *(uint8_t*)0x7fff001ff8db = 0x0;
    *(uint8_t*)0x7fff001ff8da = 0x0;
    *(uint8_t*)0x7fff001ff8d9 = 0x0;
    *(uint8_t*)0x7fff001ff8d8 = 0x0;
    *(uint8_t*)0x7fff001ff8d7 = 0x0;
    *(uint8_t*)0x7fff001ff8d6 = 0x0;
    *(uint8_t*)0x7fff001ff8d5 = 0x0;
    *(uint8_t*)0x7fff001ff8d4 = 0x0;
    *(uint8_t*)0x7fff001ff8d3 = 0x0;
    *(uint8_t*)0x7fff001ff8d2 = 0x0;
    *(uint8_t*)0x7fff001ff8d1 = 0x0;
    *(uint128_t*)0x7fff001ff8d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff8ef = 0x0;
    *(uint8_t*)0x7fff001ff8ee = 0x0;
    *(uint8_t*)0x7fff001ff8ed = 0x0;
    *(uint8_t*)0x7fff001ff8ec = 0x0;
    *(uint8_t*)0x7fff001ff8eb = 0x0;
    *(uint8_t*)0x7fff001ff8ea = 0x0;
    *(uint8_t*)0x7fff001ff8e9 = 0x0;
    *(uint8_t*)0x7fff001ff8e8 = 0x0;
    *(uint8_t*)0x7fff001ff8e7 = 0x0;
    *(uint8_t*)0x7fff001ff8e6 = 0x0;
    *(uint8_t*)0x7fff001ff8e5 = 0x0;
    *(uint8_t*)0x7fff001ff8e4 = 0x0;
    *(uint8_t*)0x7fff001ff8e3 = 0x0;
    *(uint8_t*)0x7fff001ff8e2 = 0x0;
    *(uint8_t*)0x7fff001ff8e1 = 0x0;
    *(uint128_t*)0x7fff001ff8e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t452;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff8ff = 0x0;
    *(uint8_t*)0x7fff001ff8fe = 0x0;
    *(uint8_t*)0x7fff001ff8fd = 0x0;
    *(uint8_t*)0x7fff001ff8fc = 0x0;
    *(uint8_t*)0x7fff001ff8fb = 0x0;
    *(uint8_t*)0x7fff001ff8fa = 0x0;
    *(uint8_t*)0x7fff001ff8f9 = 0x0;
    *(uint8_t*)0x7fff001ff8f8 = 0x0;
    *(uint8_t*)0x7fff001ff8f7 = 0x0;
    *(uint8_t*)0x7fff001ff8f6 = 0x0;
    *(uint8_t*)0x7fff001ff8f5 = 0x0;
    *(uint8_t*)0x7fff001ff8f4 = 0x0;
    *(uint8_t*)0x7fff001ff8f3 = 0x0;
    *(uint8_t*)0x7fff001ff8f2 = 0x0;
    *(uint8_t*)0x7fff001ff8f1 = 0x0;
    *(uint128_t*)0x7fff001ff8f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff90f = 0x0;
    *(uint8_t*)0x7fff001ff90e = 0x0;
    *(uint8_t*)0x7fff001ff90d = 0x0;
    *(uint8_t*)0x7fff001ff90c = 0x0;
    *(uint8_t*)0x7fff001ff90b = 0x0;
    *(uint8_t*)0x7fff001ff90a = 0x0;
    *(uint8_t*)0x7fff001ff909 = 0x0;
    *(uint8_t*)0x7fff001ff908 = 0x0;
    *(uint8_t*)0x7fff001ff907 = 0x0;
    *(uint8_t*)0x7fff001ff906 = 0x0;
    *(uint8_t*)0x7fff001ff905 = 0x0;
    *(uint8_t*)0x7fff001ff904 = 0x0;
    *(uint8_t*)0x7fff001ff903 = 0x0;
    *(uint8_t*)0x7fff001ff902 = 0x0;
    *(uint8_t*)0x7fff001ff901 = 0x0;
    *(uint128_t*)0x7fff001ff900 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff91f = 0x0;
    *(uint8_t*)0x7fff001ff91e = 0x0;
    *(uint8_t*)0x7fff001ff91d = 0x0;
    *(uint8_t*)0x7fff001ff91c = 0x0;
    *(uint8_t*)0x7fff001ff91b = 0x0;
    *(uint8_t*)0x7fff001ff91a = 0x0;
    *(uint8_t*)0x7fff001ff919 = 0x0;
    *(uint8_t*)0x7fff001ff918 = 0x0;
    *(uint8_t*)0x7fff001ff917 = 0x0;
    *(uint8_t*)0x7fff001ff916 = 0x0;
    *(uint8_t*)0x7fff001ff915 = 0x0;
    *(uint8_t*)0x7fff001ff914 = 0x0;
    *(uint8_t*)0x7fff001ff913 = 0x0;
    *(uint8_t*)0x7fff001ff912 = 0x0;
    *(uint8_t*)0x7fff001ff911 = 0x0;
    *(uint128_t*)0x7fff001ff910 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff92f = 0x0;
    *(uint8_t*)0x7fff001ff92e = 0x0;
    *(uint8_t*)0x7fff001ff92d = 0x0;
    *(uint8_t*)0x7fff001ff92c = 0x0;
    *(uint8_t*)0x7fff001ff92b = 0x0;
    *(uint8_t*)0x7fff001ff92a = 0x0;
    *(uint8_t*)0x7fff001ff929 = 0x0;
    *(uint8_t*)0x7fff001ff928 = 0x0;
    *(uint8_t*)0x7fff001ff927 = 0x0;
    *(uint8_t*)0x7fff001ff926 = 0x0;
    *(uint8_t*)0x7fff001ff925 = 0x0;
    *(uint8_t*)0x7fff001ff924 = 0x0;
    *(uint8_t*)0x7fff001ff923 = 0x0;
    *(uint8_t*)0x7fff001ff922 = 0x0;
    *(uint8_t*)0x7fff001ff921 = 0x0;
    *(uint128_t*)0x7fff001ff920 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff93f = 0x0;
    *(uint8_t*)0x7fff001ff93e = 0x0;
    *(uint8_t*)0x7fff001ff93d = 0x0;
    *(uint8_t*)0x7fff001ff93c = 0x0;
    *(uint8_t*)0x7fff001ff93b = 0x0;
    *(uint8_t*)0x7fff001ff93a = 0x0;
    *(uint8_t*)0x7fff001ff939 = 0x0;
    *(uint8_t*)0x7fff001ff938 = 0x0;
    *(uint8_t*)0x7fff001ff937 = 0x0;
    *(uint8_t*)0x7fff001ff936 = 0x0;
    *(uint8_t*)0x7fff001ff935 = 0x0;
    *(uint8_t*)0x7fff001ff934 = 0x0;
    *(uint8_t*)0x7fff001ff933 = 0x0;
    *(uint8_t*)0x7fff001ff932 = 0x0;
    *(uint8_t*)0x7fff001ff931 = 0x0;
    *(uint128_t*)0x7fff001ff930 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff94f = 0x0;
    *(uint8_t*)0x7fff001ff94e = 0x0;
    *(uint8_t*)0x7fff001ff94d = 0x0;
    *(uint8_t*)0x7fff001ff94c = 0x0;
    *(uint8_t*)0x7fff001ff94b = 0x0;
    *(uint8_t*)0x7fff001ff94a = 0x0;
    *(uint8_t*)0x7fff001ff949 = 0x0;
    *(uint8_t*)0x7fff001ff948 = 0x0;
    *(uint8_t*)0x7fff001ff947 = 0x0;
    *(uint8_t*)0x7fff001ff946 = 0x0;
    *(uint8_t*)0x7fff001ff945 = 0x0;
    *(uint8_t*)0x7fff001ff944 = 0x0;
    *(uint8_t*)0x7fff001ff943 = 0x0;
    *(uint8_t*)0x7fff001ff942 = 0x0;
    *(uint8_t*)0x7fff001ff941 = 0x0;
    *(uint128_t*)0x7fff001ff940 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff95f = 0x0;
    *(uint8_t*)0x7fff001ff95e = 0x0;
    *(uint8_t*)0x7fff001ff95d = 0x0;
    *(uint8_t*)0x7fff001ff95c = 0x0;
    *(uint8_t*)0x7fff001ff95b = 0x0;
    *(uint8_t*)0x7fff001ff95a = 0x0;
    *(uint8_t*)0x7fff001ff959 = 0x0;
    *(uint8_t*)0x7fff001ff958 = 0x0;
    *(uint8_t*)0x7fff001ff957 = 0x0;
    *(uint8_t*)0x7fff001ff956 = 0x0;
    *(uint8_t*)0x7fff001ff955 = 0x0;
    *(uint8_t*)0x7fff001ff954 = 0x0;
    *(uint8_t*)0x7fff001ff953 = 0x0;
    *(uint8_t*)0x7fff001ff952 = 0x0;
    *(uint8_t*)0x7fff001ff951 = 0x0;
    *(uint128_t*)0x7fff001ff950 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff96f = 0x0;
    *(uint8_t*)0x7fff001ff96e = 0x0;
    *(uint8_t*)0x7fff001ff96d = 0x0;
    *(uint8_t*)0x7fff001ff96c = 0x0;
    *(uint8_t*)0x7fff001ff96b = 0x0;
    *(uint8_t*)0x7fff001ff96a = 0x0;
    *(uint8_t*)0x7fff001ff969 = 0x0;
    *(uint8_t*)0x7fff001ff968 = 0x0;
    *(uint8_t*)0x7fff001ff967 = 0x0;
    *(uint8_t*)0x7fff001ff966 = 0x0;
    *(uint8_t*)0x7fff001ff965 = 0x0;
    *(uint8_t*)0x7fff001ff964 = 0x0;
    *(uint8_t*)0x7fff001ff963 = 0x0;
    *(uint8_t*)0x7fff001ff962 = 0x0;
    *(uint8_t*)0x7fff001ff961 = 0x0;
    *(uint128_t*)0x7fff001ff960 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t453;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff97f = 0x0;
    *(uint8_t*)0x7fff001ff97e = 0x0;
    *(uint8_t*)0x7fff001ff97d = 0x0;
    *(uint8_t*)0x7fff001ff97c = 0x0;
    *(uint8_t*)0x7fff001ff97b = 0x0;
    *(uint8_t*)0x7fff001ff97a = 0x0;
    *(uint8_t*)0x7fff001ff979 = 0x0;
    *(uint8_t*)0x7fff001ff978 = 0x0;
    *(uint8_t*)0x7fff001ff977 = 0x0;
    *(uint8_t*)0x7fff001ff976 = 0x0;
    *(uint8_t*)0x7fff001ff975 = 0x0;
    *(uint8_t*)0x7fff001ff974 = 0x0;
    *(uint8_t*)0x7fff001ff973 = 0x0;
    *(uint8_t*)0x7fff001ff972 = 0x0;
    *(uint8_t*)0x7fff001ff971 = 0x0;
    *(uint128_t*)0x7fff001ff970 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff98f = 0x0;
    *(uint8_t*)0x7fff001ff98e = 0x0;
    *(uint8_t*)0x7fff001ff98d = 0x0;
    *(uint8_t*)0x7fff001ff98c = 0x0;
    *(uint8_t*)0x7fff001ff98b = 0x0;
    *(uint8_t*)0x7fff001ff98a = 0x0;
    *(uint8_t*)0x7fff001ff989 = 0x0;
    *(uint8_t*)0x7fff001ff988 = 0x0;
    *(uint8_t*)0x7fff001ff987 = 0x0;
    *(uint8_t*)0x7fff001ff986 = 0x0;
    *(uint8_t*)0x7fff001ff985 = 0x0;
    *(uint8_t*)0x7fff001ff984 = 0x0;
    *(uint8_t*)0x7fff001ff983 = 0x0;
    *(uint8_t*)0x7fff001ff982 = 0x0;
    *(uint8_t*)0x7fff001ff981 = 0x0;
    *(uint128_t*)0x7fff001ff980 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff99f = 0x0;
    *(uint8_t*)0x7fff001ff99e = 0x0;
    *(uint8_t*)0x7fff001ff99d = 0x0;
    *(uint8_t*)0x7fff001ff99c = 0x0;
    *(uint8_t*)0x7fff001ff99b = 0x0;
    *(uint8_t*)0x7fff001ff99a = 0x0;
    *(uint8_t*)0x7fff001ff999 = 0x0;
    *(uint8_t*)0x7fff001ff998 = 0x0;
    *(uint8_t*)0x7fff001ff997 = 0x0;
    *(uint8_t*)0x7fff001ff996 = 0x0;
    *(uint8_t*)0x7fff001ff995 = 0x0;
    *(uint8_t*)0x7fff001ff994 = 0x0;
    *(uint8_t*)0x7fff001ff993 = 0x0;
    *(uint8_t*)0x7fff001ff992 = 0x0;
    *(uint8_t*)0x7fff001ff991 = 0x0;
    *(uint128_t*)0x7fff001ff990 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff9af = 0x0;
    *(uint8_t*)0x7fff001ff9ae = 0x0;
    *(uint8_t*)0x7fff001ff9ad = 0x0;
    *(uint8_t*)0x7fff001ff9ac = 0x0;
    *(uint8_t*)0x7fff001ff9ab = 0x0;
    *(uint8_t*)0x7fff001ff9aa = 0x0;
    *(uint8_t*)0x7fff001ff9a9 = 0x0;
    *(uint8_t*)0x7fff001ff9a8 = 0x0;
    *(uint8_t*)0x7fff001ff9a7 = 0x0;
    *(uint8_t*)0x7fff001ff9a6 = 0x0;
    *(uint8_t*)0x7fff001ff9a5 = 0x0;
    *(uint8_t*)0x7fff001ff9a4 = 0x0;
    *(uint8_t*)0x7fff001ff9a3 = 0x0;
    *(uint8_t*)0x7fff001ff9a2 = 0x0;
    *(uint8_t*)0x7fff001ff9a1 = 0x0;
    *(uint128_t*)0x7fff001ff9a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff9bf = 0x0;
    *(uint8_t*)0x7fff001ff9be = 0x0;
    *(uint8_t*)0x7fff001ff9bd = 0x0;
    *(uint8_t*)0x7fff001ff9bc = 0x0;
    *(uint8_t*)0x7fff001ff9bb = 0x0;
    *(uint8_t*)0x7fff001ff9ba = 0x0;
    *(uint8_t*)0x7fff001ff9b9 = 0x0;
    *(uint8_t*)0x7fff001ff9b8 = 0x0;
    *(uint8_t*)0x7fff001ff9b7 = 0x0;
    *(uint8_t*)0x7fff001ff9b6 = 0x0;
    *(uint8_t*)0x7fff001ff9b5 = 0x0;
    *(uint8_t*)0x7fff001ff9b4 = 0x0;
    *(uint8_t*)0x7fff001ff9b3 = 0x0;
    *(uint8_t*)0x7fff001ff9b2 = 0x0;
    *(uint8_t*)0x7fff001ff9b1 = 0x0;
    *(uint128_t*)0x7fff001ff9b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff9cf = 0x0;
    *(uint8_t*)0x7fff001ff9ce = 0x0;
    *(uint8_t*)0x7fff001ff9cd = 0x0;
    *(uint8_t*)0x7fff001ff9cc = 0x0;
    *(uint8_t*)0x7fff001ff9cb = 0x0;
    *(uint8_t*)0x7fff001ff9ca = 0x0;
    *(uint8_t*)0x7fff001ff9c9 = 0x0;
    *(uint8_t*)0x7fff001ff9c8 = 0x0;
    *(uint8_t*)0x7fff001ff9c7 = 0x0;
    *(uint8_t*)0x7fff001ff9c6 = 0x0;
    *(uint8_t*)0x7fff001ff9c5 = 0x0;
    *(uint8_t*)0x7fff001ff9c4 = 0x0;
    *(uint8_t*)0x7fff001ff9c3 = 0x0;
    *(uint8_t*)0x7fff001ff9c2 = 0x0;
    *(uint8_t*)0x7fff001ff9c1 = 0x0;
    *(uint128_t*)0x7fff001ff9c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff9df = 0x0;
    *(uint8_t*)0x7fff001ff9de = 0x0;
    *(uint8_t*)0x7fff001ff9dd = 0x0;
    *(uint8_t*)0x7fff001ff9dc = 0x0;
    *(uint8_t*)0x7fff001ff9db = 0x0;
    *(uint8_t*)0x7fff001ff9da = 0x0;
    *(uint8_t*)0x7fff001ff9d9 = 0x0;
    *(uint8_t*)0x7fff001ff9d8 = 0x0;
    *(uint8_t*)0x7fff001ff9d7 = 0x0;
    *(uint8_t*)0x7fff001ff9d6 = 0x0;
    *(uint8_t*)0x7fff001ff9d5 = 0x0;
    *(uint8_t*)0x7fff001ff9d4 = 0x0;
    *(uint8_t*)0x7fff001ff9d3 = 0x0;
    *(uint8_t*)0x7fff001ff9d2 = 0x0;
    *(uint8_t*)0x7fff001ff9d1 = 0x0;
    *(uint128_t*)0x7fff001ff9d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff9ef = 0x0;
    *(uint8_t*)0x7fff001ff9ee = 0x0;
    *(uint8_t*)0x7fff001ff9ed = 0x0;
    *(uint8_t*)0x7fff001ff9ec = 0x0;
    *(uint8_t*)0x7fff001ff9eb = 0x0;
    *(uint8_t*)0x7fff001ff9ea = 0x0;
    *(uint8_t*)0x7fff001ff9e9 = 0x0;
    *(uint8_t*)0x7fff001ff9e8 = 0x0;
    *(uint8_t*)0x7fff001ff9e7 = 0x0;
    *(uint8_t*)0x7fff001ff9e6 = 0x0;
    *(uint8_t*)0x7fff001ff9e5 = 0x0;
    *(uint8_t*)0x7fff001ff9e4 = 0x0;
    *(uint8_t*)0x7fff001ff9e3 = 0x0;
    *(uint8_t*)0x7fff001ff9e2 = 0x0;
    *(uint8_t*)0x7fff001ff9e1 = 0x0;
    *(uint128_t*)0x7fff001ff9e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t454;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff9ff = 0x0;
    *(uint8_t*)0x7fff001ff9fe = 0x0;
    *(uint8_t*)0x7fff001ff9fd = 0x0;
    *(uint8_t*)0x7fff001ff9fc = 0x0;
    *(uint8_t*)0x7fff001ff9fb = 0x0;
    *(uint8_t*)0x7fff001ff9fa = 0x0;
    *(uint8_t*)0x7fff001ff9f9 = 0x0;
    *(uint8_t*)0x7fff001ff9f8 = 0x0;
    *(uint8_t*)0x7fff001ff9f7 = 0x0;
    *(uint8_t*)0x7fff001ff9f6 = 0x0;
    *(uint8_t*)0x7fff001ff9f5 = 0x0;
    *(uint8_t*)0x7fff001ff9f4 = 0x0;
    *(uint8_t*)0x7fff001ff9f3 = 0x0;
    *(uint8_t*)0x7fff001ff9f2 = 0x0;
    *(uint8_t*)0x7fff001ff9f1 = 0x0;
    *(uint128_t*)0x7fff001ff9f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffa0f = 0x0;
    *(uint8_t*)0x7fff001ffa0e = 0x0;
    *(uint8_t*)0x7fff001ffa0d = 0x0;
    *(uint8_t*)0x7fff001ffa0c = 0x0;
    *(uint8_t*)0x7fff001ffa0b = 0x0;
    *(uint8_t*)0x7fff001ffa0a = 0x0;
    *(uint8_t*)0x7fff001ffa09 = 0x0;
    *(uint8_t*)0x7fff001ffa08 = 0x0;
    *(uint8_t*)0x7fff001ffa07 = 0x0;
    *(uint8_t*)0x7fff001ffa06 = 0x0;
    *(uint8_t*)0x7fff001ffa05 = 0x0;
    *(uint8_t*)0x7fff001ffa04 = 0x0;
    *(uint8_t*)0x7fff001ffa03 = 0x0;
    *(uint8_t*)0x7fff001ffa02 = 0x0;
    *(uint8_t*)0x7fff001ffa01 = 0x0;
    *(uint128_t*)0x7fff001ffa00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffa1f = 0x0;
    *(uint8_t*)0x7fff001ffa1e = 0x0;
    *(uint8_t*)0x7fff001ffa1d = 0x0;
    *(uint8_t*)0x7fff001ffa1c = 0x0;
    *(uint8_t*)0x7fff001ffa1b = 0x0;
    *(uint8_t*)0x7fff001ffa1a = 0x0;
    *(uint8_t*)0x7fff001ffa19 = 0x0;
    *(uint8_t*)0x7fff001ffa18 = 0x0;
    *(uint8_t*)0x7fff001ffa17 = 0x0;
    *(uint8_t*)0x7fff001ffa16 = 0x0;
    *(uint8_t*)0x7fff001ffa15 = 0x0;
    *(uint8_t*)0x7fff001ffa14 = 0x0;
    *(uint8_t*)0x7fff001ffa13 = 0x0;
    *(uint8_t*)0x7fff001ffa12 = 0x0;
    *(uint8_t*)0x7fff001ffa11 = 0x0;
    *(uint128_t*)0x7fff001ffa10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffa2f = 0x0;
    *(uint8_t*)0x7fff001ffa2e = 0x0;
    *(uint8_t*)0x7fff001ffa2d = 0x0;
    *(uint8_t*)0x7fff001ffa2c = 0x0;
    *(uint8_t*)0x7fff001ffa2b = 0x0;
    *(uint8_t*)0x7fff001ffa2a = 0x0;
    *(uint8_t*)0x7fff001ffa29 = 0x0;
    *(uint8_t*)0x7fff001ffa28 = 0x0;
    *(uint8_t*)0x7fff001ffa27 = 0x0;
    *(uint8_t*)0x7fff001ffa26 = 0x0;
    *(uint8_t*)0x7fff001ffa25 = 0x0;
    *(uint8_t*)0x7fff001ffa24 = 0x0;
    *(uint8_t*)0x7fff001ffa23 = 0x0;
    *(uint8_t*)0x7fff001ffa22 = 0x0;
    *(uint8_t*)0x7fff001ffa21 = 0x0;
    *(uint128_t*)0x7fff001ffa20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffa3f = 0x0;
    *(uint8_t*)0x7fff001ffa3e = 0x0;
    *(uint8_t*)0x7fff001ffa3d = 0x0;
    *(uint8_t*)0x7fff001ffa3c = 0x0;
    *(uint8_t*)0x7fff001ffa3b = 0x0;
    *(uint8_t*)0x7fff001ffa3a = 0x0;
    *(uint8_t*)0x7fff001ffa39 = 0x0;
    *(uint8_t*)0x7fff001ffa38 = 0x0;
    *(uint8_t*)0x7fff001ffa37 = 0x0;
    *(uint8_t*)0x7fff001ffa36 = 0x0;
    *(uint8_t*)0x7fff001ffa35 = 0x0;
    *(uint8_t*)0x7fff001ffa34 = 0x0;
    *(uint8_t*)0x7fff001ffa33 = 0x0;
    *(uint8_t*)0x7fff001ffa32 = 0x0;
    *(uint8_t*)0x7fff001ffa31 = 0x0;
    *(uint128_t*)0x7fff001ffa30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffa4f = 0x0;
    *(uint8_t*)0x7fff001ffa4e = 0x0;
    *(uint8_t*)0x7fff001ffa4d = 0x0;
    *(uint8_t*)0x7fff001ffa4c = 0x0;
    *(uint8_t*)0x7fff001ffa4b = 0x0;
    *(uint8_t*)0x7fff001ffa4a = 0x0;
    *(uint8_t*)0x7fff001ffa49 = 0x0;
    *(uint8_t*)0x7fff001ffa48 = 0x0;
    *(uint8_t*)0x7fff001ffa47 = 0x0;
    *(uint8_t*)0x7fff001ffa46 = 0x0;
    *(uint8_t*)0x7fff001ffa45 = 0x0;
    *(uint8_t*)0x7fff001ffa44 = 0x0;
    *(uint8_t*)0x7fff001ffa43 = 0x0;
    *(uint8_t*)0x7fff001ffa42 = 0x0;
    *(uint8_t*)0x7fff001ffa41 = 0x0;
    *(uint128_t*)0x7fff001ffa40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffa5f = 0x0;
    *(uint8_t*)0x7fff001ffa5e = 0x0;
    *(uint8_t*)0x7fff001ffa5d = 0x0;
    *(uint8_t*)0x7fff001ffa5c = 0x0;
    *(uint8_t*)0x7fff001ffa5b = 0x0;
    *(uint8_t*)0x7fff001ffa5a = 0x0;
    *(uint8_t*)0x7fff001ffa59 = 0x0;
    *(uint8_t*)0x7fff001ffa58 = 0x0;
    *(uint8_t*)0x7fff001ffa57 = 0x0;
    *(uint8_t*)0x7fff001ffa56 = 0x0;
    *(uint8_t*)0x7fff001ffa55 = 0x0;
    *(uint8_t*)0x7fff001ffa54 = 0x0;
    *(uint8_t*)0x7fff001ffa53 = 0x0;
    *(uint8_t*)0x7fff001ffa52 = 0x0;
    *(uint8_t*)0x7fff001ffa51 = 0x0;
    *(uint128_t*)0x7fff001ffa50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffa6f = 0x0;
    *(uint8_t*)0x7fff001ffa6e = 0x0;
    *(uint8_t*)0x7fff001ffa6d = 0x0;
    *(uint8_t*)0x7fff001ffa6c = 0x0;
    *(uint8_t*)0x7fff001ffa6b = 0x0;
    *(uint8_t*)0x7fff001ffa6a = 0x0;
    *(uint8_t*)0x7fff001ffa69 = 0x0;
    *(uint8_t*)0x7fff001ffa68 = 0x0;
    *(uint8_t*)0x7fff001ffa67 = 0x0;
    *(uint8_t*)0x7fff001ffa66 = 0x0;
    *(uint8_t*)0x7fff001ffa65 = 0x0;
    *(uint8_t*)0x7fff001ffa64 = 0x0;
    *(uint8_t*)0x7fff001ffa63 = 0x0;
    *(uint8_t*)0x7fff001ffa62 = 0x0;
    *(uint8_t*)0x7fff001ffa61 = 0x0;
    *(uint128_t*)0x7fff001ffa60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t455;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffa7f = 0x0;
    *(uint8_t*)0x7fff001ffa7e = 0x0;
    *(uint8_t*)0x7fff001ffa7d = 0x0;
    *(uint8_t*)0x7fff001ffa7c = 0x0;
    *(uint8_t*)0x7fff001ffa7b = 0x0;
    *(uint8_t*)0x7fff001ffa7a = 0x0;
    *(uint8_t*)0x7fff001ffa79 = 0x0;
    *(uint8_t*)0x7fff001ffa78 = 0x0;
    *(uint8_t*)0x7fff001ffa77 = 0x0;
    *(uint8_t*)0x7fff001ffa76 = 0x0;
    *(uint8_t*)0x7fff001ffa75 = 0x0;
    *(uint8_t*)0x7fff001ffa74 = 0x0;
    *(uint8_t*)0x7fff001ffa73 = 0x0;
    *(uint8_t*)0x7fff001ffa72 = 0x0;
    *(uint8_t*)0x7fff001ffa71 = 0x0;
    *(uint128_t*)0x7fff001ffa70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffa8f = 0x0;
    *(uint8_t*)0x7fff001ffa8e = 0x0;
    *(uint8_t*)0x7fff001ffa8d = 0x0;
    *(uint8_t*)0x7fff001ffa8c = 0x0;
    *(uint8_t*)0x7fff001ffa8b = 0x0;
    *(uint8_t*)0x7fff001ffa8a = 0x0;
    *(uint8_t*)0x7fff001ffa89 = 0x0;
    *(uint8_t*)0x7fff001ffa88 = 0x0;
    *(uint8_t*)0x7fff001ffa87 = 0x0;
    *(uint8_t*)0x7fff001ffa86 = 0x0;
    *(uint8_t*)0x7fff001ffa85 = 0x0;
    *(uint8_t*)0x7fff001ffa84 = 0x0;
    *(uint8_t*)0x7fff001ffa83 = 0x0;
    *(uint8_t*)0x7fff001ffa82 = 0x0;
    *(uint8_t*)0x7fff001ffa81 = 0x0;
    *(uint128_t*)0x7fff001ffa80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffa9f = 0x0;
    *(uint8_t*)0x7fff001ffa9e = 0x0;
    *(uint8_t*)0x7fff001ffa9d = 0x0;
    *(uint8_t*)0x7fff001ffa9c = 0x0;
    *(uint8_t*)0x7fff001ffa9b = 0x0;
    *(uint8_t*)0x7fff001ffa9a = 0x0;
    *(uint8_t*)0x7fff001ffa99 = 0x0;
    *(uint8_t*)0x7fff001ffa98 = 0x0;
    *(uint8_t*)0x7fff001ffa97 = 0x0;
    *(uint8_t*)0x7fff001ffa96 = 0x0;
    *(uint8_t*)0x7fff001ffa95 = 0x0;
    *(uint8_t*)0x7fff001ffa94 = 0x0;
    *(uint8_t*)0x7fff001ffa93 = 0x0;
    *(uint8_t*)0x7fff001ffa92 = 0x0;
    *(uint8_t*)0x7fff001ffa91 = 0x0;
    *(uint128_t*)0x7fff001ffa90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffaaf = 0x0;
    *(uint8_t*)0x7fff001ffaae = 0x0;
    *(uint8_t*)0x7fff001ffaad = 0x0;
    *(uint8_t*)0x7fff001ffaac = 0x0;
    *(uint8_t*)0x7fff001ffaab = 0x0;
    *(uint8_t*)0x7fff001ffaaa = 0x0;
    *(uint8_t*)0x7fff001ffaa9 = 0x0;
    *(uint8_t*)0x7fff001ffaa8 = 0x0;
    *(uint8_t*)0x7fff001ffaa7 = 0x0;
    *(uint8_t*)0x7fff001ffaa6 = 0x0;
    *(uint8_t*)0x7fff001ffaa5 = 0x0;
    *(uint8_t*)0x7fff001ffaa4 = 0x0;
    *(uint8_t*)0x7fff001ffaa3 = 0x0;
    *(uint8_t*)0x7fff001ffaa2 = 0x0;
    *(uint8_t*)0x7fff001ffaa1 = 0x0;
    *(uint128_t*)0x7fff001ffaa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffabf = 0x0;
    *(uint8_t*)0x7fff001ffabe = 0x0;
    *(uint8_t*)0x7fff001ffabd = 0x0;
    *(uint8_t*)0x7fff001ffabc = 0x0;
    *(uint8_t*)0x7fff001ffabb = 0x0;
    *(uint8_t*)0x7fff001ffaba = 0x0;
    *(uint8_t*)0x7fff001ffab9 = 0x0;
    *(uint8_t*)0x7fff001ffab8 = 0x0;
    *(uint8_t*)0x7fff001ffab7 = 0x0;
    *(uint8_t*)0x7fff001ffab6 = 0x0;
    *(uint8_t*)0x7fff001ffab5 = 0x0;
    *(uint8_t*)0x7fff001ffab4 = 0x0;
    *(uint8_t*)0x7fff001ffab3 = 0x0;
    *(uint8_t*)0x7fff001ffab2 = 0x0;
    *(uint8_t*)0x7fff001ffab1 = 0x0;
    *(uint128_t*)0x7fff001ffab0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffacf = 0x0;
    *(uint8_t*)0x7fff001fface = 0x0;
    *(uint8_t*)0x7fff001ffacd = 0x0;
    *(uint8_t*)0x7fff001ffacc = 0x0;
    *(uint8_t*)0x7fff001ffacb = 0x0;
    *(uint8_t*)0x7fff001ffaca = 0x0;
    *(uint8_t*)0x7fff001ffac9 = 0x0;
    *(uint8_t*)0x7fff001ffac8 = 0x0;
    *(uint8_t*)0x7fff001ffac7 = 0x0;
    *(uint8_t*)0x7fff001ffac6 = 0x0;
    *(uint8_t*)0x7fff001ffac5 = 0x0;
    *(uint8_t*)0x7fff001ffac4 = 0x0;
    *(uint8_t*)0x7fff001ffac3 = 0x0;
    *(uint8_t*)0x7fff001ffac2 = 0x0;
    *(uint8_t*)0x7fff001ffac1 = 0x0;
    *(uint128_t*)0x7fff001ffac0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffadf = 0x0;
    *(uint8_t*)0x7fff001ffade = 0x0;
    *(uint8_t*)0x7fff001ffadd = 0x0;
    *(uint8_t*)0x7fff001ffadc = 0x0;
    *(uint8_t*)0x7fff001ffadb = 0x0;
    *(uint8_t*)0x7fff001ffada = 0x0;
    *(uint8_t*)0x7fff001ffad9 = 0x0;
    *(uint8_t*)0x7fff001ffad8 = 0x0;
    *(uint8_t*)0x7fff001ffad7 = 0x0;
    *(uint8_t*)0x7fff001ffad6 = 0x0;
    *(uint8_t*)0x7fff001ffad5 = 0x0;
    *(uint8_t*)0x7fff001ffad4 = 0x0;
    *(uint8_t*)0x7fff001ffad3 = 0x0;
    *(uint8_t*)0x7fff001ffad2 = 0x0;
    *(uint8_t*)0x7fff001ffad1 = 0x0;
    *(uint128_t*)0x7fff001ffad0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffaef = 0x0;
    *(uint8_t*)0x7fff001ffaee = 0x0;
    *(uint8_t*)0x7fff001ffaed = 0x0;
    *(uint8_t*)0x7fff001ffaec = 0x0;
    *(uint8_t*)0x7fff001ffaeb = 0x0;
    *(uint8_t*)0x7fff001ffaea = 0x0;
    *(uint8_t*)0x7fff001ffae9 = 0x0;
    *(uint8_t*)0x7fff001ffae8 = 0x0;
    *(uint8_t*)0x7fff001ffae7 = 0x0;
    *(uint8_t*)0x7fff001ffae6 = 0x0;
    *(uint8_t*)0x7fff001ffae5 = 0x0;
    *(uint8_t*)0x7fff001ffae4 = 0x0;
    *(uint8_t*)0x7fff001ffae3 = 0x0;
    *(uint8_t*)0x7fff001ffae2 = 0x0;
    *(uint8_t*)0x7fff001ffae1 = 0x0;
    *(uint128_t*)0x7fff001ffae0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t456;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffaff = 0x0;
    *(uint8_t*)0x7fff001ffafe = 0x0;
    *(uint8_t*)0x7fff001ffafd = 0x0;
    *(uint8_t*)0x7fff001ffafc = 0x0;
    *(uint8_t*)0x7fff001ffafb = 0x0;
    *(uint8_t*)0x7fff001ffafa = 0x0;
    *(uint8_t*)0x7fff001ffaf9 = 0x0;
    *(uint8_t*)0x7fff001ffaf8 = 0x0;
    *(uint8_t*)0x7fff001ffaf7 = 0x0;
    *(uint8_t*)0x7fff001ffaf6 = 0x0;
    *(uint8_t*)0x7fff001ffaf5 = 0x0;
    *(uint8_t*)0x7fff001ffaf4 = 0x0;
    *(uint8_t*)0x7fff001ffaf3 = 0x0;
    *(uint8_t*)0x7fff001ffaf2 = 0x0;
    *(uint8_t*)0x7fff001ffaf1 = 0x0;
    *(uint128_t*)0x7fff001ffaf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffb0f = 0x0;
    *(uint8_t*)0x7fff001ffb0e = 0x0;
    *(uint8_t*)0x7fff001ffb0d = 0x0;
    *(uint8_t*)0x7fff001ffb0c = 0x0;
    *(uint8_t*)0x7fff001ffb0b = 0x0;
    *(uint8_t*)0x7fff001ffb0a = 0x0;
    *(uint8_t*)0x7fff001ffb09 = 0x0;
    *(uint8_t*)0x7fff001ffb08 = 0x0;
    *(uint8_t*)0x7fff001ffb07 = 0x0;
    *(uint8_t*)0x7fff001ffb06 = 0x0;
    *(uint8_t*)0x7fff001ffb05 = 0x0;
    *(uint8_t*)0x7fff001ffb04 = 0x0;
    *(uint8_t*)0x7fff001ffb03 = 0x0;
    *(uint8_t*)0x7fff001ffb02 = 0x0;
    *(uint8_t*)0x7fff001ffb01 = 0x0;
    *(uint128_t*)0x7fff001ffb00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffb1f = 0x0;
    *(uint8_t*)0x7fff001ffb1e = 0x0;
    *(uint8_t*)0x7fff001ffb1d = 0x0;
    *(uint8_t*)0x7fff001ffb1c = 0x0;
    *(uint8_t*)0x7fff001ffb1b = 0x0;
    *(uint8_t*)0x7fff001ffb1a = 0x0;
    *(uint8_t*)0x7fff001ffb19 = 0x0;
    *(uint8_t*)0x7fff001ffb18 = 0x0;
    *(uint8_t*)0x7fff001ffb17 = 0x0;
    *(uint8_t*)0x7fff001ffb16 = 0x0;
    *(uint8_t*)0x7fff001ffb15 = 0x0;
    *(uint8_t*)0x7fff001ffb14 = 0x0;
    *(uint8_t*)0x7fff001ffb13 = 0x0;
    *(uint8_t*)0x7fff001ffb12 = 0x0;
    *(uint8_t*)0x7fff001ffb11 = 0x0;
    *(uint128_t*)0x7fff001ffb10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffb2f = 0x0;
    *(uint8_t*)0x7fff001ffb2e = 0x0;
    *(uint8_t*)0x7fff001ffb2d = 0x0;
    *(uint8_t*)0x7fff001ffb2c = 0x0;
    *(uint8_t*)0x7fff001ffb2b = 0x0;
    *(uint8_t*)0x7fff001ffb2a = 0x0;
    *(uint8_t*)0x7fff001ffb29 = 0x0;
    *(uint8_t*)0x7fff001ffb28 = 0x0;
    *(uint8_t*)0x7fff001ffb27 = 0x0;
    *(uint8_t*)0x7fff001ffb26 = 0x0;
    *(uint8_t*)0x7fff001ffb25 = 0x0;
    *(uint8_t*)0x7fff001ffb24 = 0x0;
    *(uint8_t*)0x7fff001ffb23 = 0x0;
    *(uint8_t*)0x7fff001ffb22 = 0x0;
    *(uint8_t*)0x7fff001ffb21 = 0x0;
    *(uint128_t*)0x7fff001ffb20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffb3f = 0x0;
    *(uint8_t*)0x7fff001ffb3e = 0x0;
    *(uint8_t*)0x7fff001ffb3d = 0x0;
    *(uint8_t*)0x7fff001ffb3c = 0x0;
    *(uint8_t*)0x7fff001ffb3b = 0x0;
    *(uint8_t*)0x7fff001ffb3a = 0x0;
    *(uint8_t*)0x7fff001ffb39 = 0x0;
    *(uint8_t*)0x7fff001ffb38 = 0x0;
    *(uint8_t*)0x7fff001ffb37 = 0x0;
    *(uint8_t*)0x7fff001ffb36 = 0x0;
    *(uint8_t*)0x7fff001ffb35 = 0x0;
    *(uint8_t*)0x7fff001ffb34 = 0x0;
    *(uint8_t*)0x7fff001ffb33 = 0x0;
    *(uint8_t*)0x7fff001ffb32 = 0x0;
    *(uint8_t*)0x7fff001ffb31 = 0x0;
    *(uint128_t*)0x7fff001ffb30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffb4f = 0x0;
    *(uint8_t*)0x7fff001ffb4e = 0x0;
    *(uint8_t*)0x7fff001ffb4d = 0x0;
    *(uint8_t*)0x7fff001ffb4c = 0x0;
    *(uint8_t*)0x7fff001ffb4b = 0x0;
    *(uint8_t*)0x7fff001ffb4a = 0x0;
    *(uint8_t*)0x7fff001ffb49 = 0x0;
    *(uint8_t*)0x7fff001ffb48 = 0x0;
    *(uint8_t*)0x7fff001ffb47 = 0x0;
    *(uint8_t*)0x7fff001ffb46 = 0x0;
    *(uint8_t*)0x7fff001ffb45 = 0x0;
    *(uint8_t*)0x7fff001ffb44 = 0x0;
    *(uint8_t*)0x7fff001ffb43 = 0x0;
    *(uint8_t*)0x7fff001ffb42 = 0x0;
    *(uint8_t*)0x7fff001ffb41 = 0x0;
    *(uint128_t*)0x7fff001ffb40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffb5f = 0x0;
    *(uint8_t*)0x7fff001ffb5e = 0x0;
    *(uint8_t*)0x7fff001ffb5d = 0x0;
    *(uint8_t*)0x7fff001ffb5c = 0x0;
    *(uint8_t*)0x7fff001ffb5b = 0x0;
    *(uint8_t*)0x7fff001ffb5a = 0x0;
    *(uint8_t*)0x7fff001ffb59 = 0x0;
    *(uint8_t*)0x7fff001ffb58 = 0x0;
    *(uint8_t*)0x7fff001ffb57 = 0x0;
    *(uint8_t*)0x7fff001ffb56 = 0x0;
    *(uint8_t*)0x7fff001ffb55 = 0x0;
    *(uint8_t*)0x7fff001ffb54 = 0x0;
    *(uint8_t*)0x7fff001ffb53 = 0x0;
    *(uint8_t*)0x7fff001ffb52 = 0x0;
    *(uint8_t*)0x7fff001ffb51 = 0x0;
    *(uint128_t*)0x7fff001ffb50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffb6f = 0x0;
    *(uint8_t*)0x7fff001ffb6e = 0x0;
    *(uint8_t*)0x7fff001ffb6d = 0x0;
    *(uint8_t*)0x7fff001ffb6c = 0x0;
    *(uint8_t*)0x7fff001ffb6b = 0x0;
    *(uint8_t*)0x7fff001ffb6a = 0x0;
    *(uint8_t*)0x7fff001ffb69 = 0x0;
    *(uint8_t*)0x7fff001ffb68 = 0x0;
    *(uint8_t*)0x7fff001ffb67 = 0x0;
    *(uint8_t*)0x7fff001ffb66 = 0x0;
    *(uint8_t*)0x7fff001ffb65 = 0x0;
    *(uint8_t*)0x7fff001ffb64 = 0x0;
    *(uint8_t*)0x7fff001ffb63 = 0x0;
    *(uint8_t*)0x7fff001ffb62 = 0x0;
    *(uint8_t*)0x7fff001ffb61 = 0x0;
    *(uint128_t*)0x7fff001ffb60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t457;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffb7f = 0x0;
    *(uint8_t*)0x7fff001ffb7e = 0x0;
    *(uint8_t*)0x7fff001ffb7d = 0x0;
    *(uint8_t*)0x7fff001ffb7c = 0x0;
    *(uint8_t*)0x7fff001ffb7b = 0x0;
    *(uint8_t*)0x7fff001ffb7a = 0x0;
    *(uint8_t*)0x7fff001ffb79 = 0x0;
    *(uint8_t*)0x7fff001ffb78 = 0x0;
    *(uint8_t*)0x7fff001ffb77 = 0x0;
    *(uint8_t*)0x7fff001ffb76 = 0x0;
    *(uint8_t*)0x7fff001ffb75 = 0x0;
    *(uint8_t*)0x7fff001ffb74 = 0x0;
    *(uint8_t*)0x7fff001ffb73 = 0x0;
    *(uint8_t*)0x7fff001ffb72 = 0x0;
    *(uint8_t*)0x7fff001ffb71 = 0x0;
    *(uint128_t*)0x7fff001ffb70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffb8f = 0x0;
    *(uint8_t*)0x7fff001ffb8e = 0x0;
    *(uint8_t*)0x7fff001ffb8d = 0x0;
    *(uint8_t*)0x7fff001ffb8c = 0x0;
    *(uint8_t*)0x7fff001ffb8b = 0x0;
    *(uint8_t*)0x7fff001ffb8a = 0x0;
    *(uint8_t*)0x7fff001ffb89 = 0x0;
    *(uint8_t*)0x7fff001ffb88 = 0x0;
    *(uint8_t*)0x7fff001ffb87 = 0x0;
    *(uint8_t*)0x7fff001ffb86 = 0x0;
    *(uint8_t*)0x7fff001ffb85 = 0x0;
    *(uint8_t*)0x7fff001ffb84 = 0x0;
    *(uint8_t*)0x7fff001ffb83 = 0x0;
    *(uint8_t*)0x7fff001ffb82 = 0x0;
    *(uint8_t*)0x7fff001ffb81 = 0x0;
    *(uint128_t*)0x7fff001ffb80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffb9f = 0x0;
    *(uint8_t*)0x7fff001ffb9e = 0x0;
    *(uint8_t*)0x7fff001ffb9d = 0x0;
    *(uint8_t*)0x7fff001ffb9c = 0x0;
    *(uint8_t*)0x7fff001ffb9b = 0x0;
    *(uint8_t*)0x7fff001ffb9a = 0x0;
    *(uint8_t*)0x7fff001ffb99 = 0x0;
    *(uint8_t*)0x7fff001ffb98 = 0x0;
    *(uint8_t*)0x7fff001ffb97 = 0x0;
    *(uint8_t*)0x7fff001ffb96 = 0x0;
    *(uint8_t*)0x7fff001ffb95 = 0x0;
    *(uint8_t*)0x7fff001ffb94 = 0x0;
    *(uint8_t*)0x7fff001ffb93 = 0x0;
    *(uint8_t*)0x7fff001ffb92 = 0x0;
    *(uint8_t*)0x7fff001ffb91 = 0x0;
    *(uint128_t*)0x7fff001ffb90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffbaf = 0x0;
    *(uint8_t*)0x7fff001ffbae = 0x0;
    *(uint8_t*)0x7fff001ffbad = 0x0;
    *(uint8_t*)0x7fff001ffbac = 0x0;
    *(uint8_t*)0x7fff001ffbab = 0x0;
    *(uint8_t*)0x7fff001ffbaa = 0x0;
    *(uint8_t*)0x7fff001ffba9 = 0x0;
    *(uint8_t*)0x7fff001ffba8 = 0x0;
    *(uint8_t*)0x7fff001ffba7 = 0x0;
    *(uint8_t*)0x7fff001ffba6 = 0x0;
    *(uint8_t*)0x7fff001ffba5 = 0x0;
    *(uint8_t*)0x7fff001ffba4 = 0x0;
    *(uint8_t*)0x7fff001ffba3 = 0x0;
    *(uint8_t*)0x7fff001ffba2 = 0x0;
    *(uint8_t*)0x7fff001ffba1 = 0x0;
    *(uint128_t*)0x7fff001ffba0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffbbf = 0x0;
    *(uint8_t*)0x7fff001ffbbe = 0x0;
    *(uint8_t*)0x7fff001ffbbd = 0x0;
    *(uint8_t*)0x7fff001ffbbc = 0x0;
    *(uint8_t*)0x7fff001ffbbb = 0x0;
    *(uint8_t*)0x7fff001ffbba = 0x0;
    *(uint8_t*)0x7fff001ffbb9 = 0x0;
    *(uint8_t*)0x7fff001ffbb8 = 0x0;
    *(uint8_t*)0x7fff001ffbb7 = 0x0;
    *(uint8_t*)0x7fff001ffbb6 = 0x0;
    *(uint8_t*)0x7fff001ffbb5 = 0x0;
    *(uint8_t*)0x7fff001ffbb4 = 0x0;
    *(uint8_t*)0x7fff001ffbb3 = 0x0;
    *(uint8_t*)0x7fff001ffbb2 = 0x0;
    *(uint8_t*)0x7fff001ffbb1 = 0x0;
    *(uint128_t*)0x7fff001ffbb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffbcf = 0x0;
    *(uint8_t*)0x7fff001ffbce = 0x0;
    *(uint8_t*)0x7fff001ffbcd = 0x0;
    *(uint8_t*)0x7fff001ffbcc = 0x0;
    *(uint8_t*)0x7fff001ffbcb = 0x0;
    *(uint8_t*)0x7fff001ffbca = 0x0;
    *(uint8_t*)0x7fff001ffbc9 = 0x0;
    *(uint8_t*)0x7fff001ffbc8 = 0x0;
    *(uint8_t*)0x7fff001ffbc7 = 0x0;
    *(uint8_t*)0x7fff001ffbc6 = 0x0;
    *(uint8_t*)0x7fff001ffbc5 = 0x0;
    *(uint8_t*)0x7fff001ffbc4 = 0x0;
    *(uint8_t*)0x7fff001ffbc3 = 0x0;
    *(uint8_t*)0x7fff001ffbc2 = 0x0;
    *(uint8_t*)0x7fff001ffbc1 = 0x0;
    *(uint128_t*)0x7fff001ffbc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffbdf = 0x0;
    *(uint8_t*)0x7fff001ffbde = 0x0;
    *(uint8_t*)0x7fff001ffbdd = 0x0;
    *(uint8_t*)0x7fff001ffbdc = 0x0;
    *(uint8_t*)0x7fff001ffbdb = 0x0;
    *(uint8_t*)0x7fff001ffbda = 0x0;
    *(uint8_t*)0x7fff001ffbd9 = 0x0;
    *(uint8_t*)0x7fff001ffbd8 = 0x0;
    *(uint8_t*)0x7fff001ffbd7 = 0x0;
    *(uint8_t*)0x7fff001ffbd6 = 0x0;
    *(uint8_t*)0x7fff001ffbd5 = 0x0;
    *(uint8_t*)0x7fff001ffbd4 = 0x0;
    *(uint8_t*)0x7fff001ffbd3 = 0x0;
    *(uint8_t*)0x7fff001ffbd2 = 0x0;
    *(uint8_t*)0x7fff001ffbd1 = 0x0;
    *(uint128_t*)0x7fff001ffbd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffbef = 0x0;
    *(uint8_t*)0x7fff001ffbee = 0x0;
    *(uint8_t*)0x7fff001ffbed = 0x0;
    *(uint8_t*)0x7fff001ffbec = 0x0;
    *(uint8_t*)0x7fff001ffbeb = 0x0;
    *(uint8_t*)0x7fff001ffbea = 0x0;
    *(uint8_t*)0x7fff001ffbe9 = 0x0;
    *(uint8_t*)0x7fff001ffbe8 = 0x0;
    *(uint8_t*)0x7fff001ffbe7 = 0x0;
    *(uint8_t*)0x7fff001ffbe6 = 0x0;
    *(uint8_t*)0x7fff001ffbe5 = 0x0;
    *(uint8_t*)0x7fff001ffbe4 = 0x0;
    *(uint8_t*)0x7fff001ffbe3 = 0x0;
    *(uint8_t*)0x7fff001ffbe2 = 0x0;
    *(uint8_t*)0x7fff001ffbe1 = 0x0;
    *(uint128_t*)0x7fff001ffbe0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t458;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffbff = 0x0;
    *(uint8_t*)0x7fff001ffbfe = 0x0;
    *(uint8_t*)0x7fff001ffbfd = 0x0;
    *(uint8_t*)0x7fff001ffbfc = 0x0;
    *(uint8_t*)0x7fff001ffbfb = 0x0;
    *(uint8_t*)0x7fff001ffbfa = 0x0;
    *(uint8_t*)0x7fff001ffbf9 = 0x0;
    *(uint8_t*)0x7fff001ffbf8 = 0x0;
    *(uint8_t*)0x7fff001ffbf7 = 0x0;
    *(uint8_t*)0x7fff001ffbf6 = 0x0;
    *(uint8_t*)0x7fff001ffbf5 = 0x0;
    *(uint8_t*)0x7fff001ffbf4 = 0x0;
    *(uint8_t*)0x7fff001ffbf3 = 0x0;
    *(uint8_t*)0x7fff001ffbf2 = 0x0;
    *(uint8_t*)0x7fff001ffbf1 = 0x0;
    *(uint128_t*)0x7fff001ffbf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffc0f = 0x0;
    *(uint8_t*)0x7fff001ffc0e = 0x0;
    *(uint8_t*)0x7fff001ffc0d = 0x0;
    *(uint8_t*)0x7fff001ffc0c = 0x0;
    *(uint8_t*)0x7fff001ffc0b = 0x0;
    *(uint8_t*)0x7fff001ffc0a = 0x0;
    *(uint8_t*)0x7fff001ffc09 = 0x0;
    *(uint8_t*)0x7fff001ffc08 = 0x0;
    *(uint8_t*)0x7fff001ffc07 = 0x0;
    *(uint8_t*)0x7fff001ffc06 = 0x0;
    *(uint8_t*)0x7fff001ffc05 = 0x0;
    *(uint8_t*)0x7fff001ffc04 = 0x0;
    *(uint8_t*)0x7fff001ffc03 = 0x0;
    *(uint8_t*)0x7fff001ffc02 = 0x0;
    *(uint8_t*)0x7fff001ffc01 = 0x0;
    *(uint128_t*)0x7fff001ffc00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffc1f = 0x0;
    *(uint8_t*)0x7fff001ffc1e = 0x0;
    *(uint8_t*)0x7fff001ffc1d = 0x0;
    *(uint8_t*)0x7fff001ffc1c = 0x0;
    *(uint8_t*)0x7fff001ffc1b = 0x0;
    *(uint8_t*)0x7fff001ffc1a = 0x0;
    *(uint8_t*)0x7fff001ffc19 = 0x0;
    *(uint8_t*)0x7fff001ffc18 = 0x0;
    *(uint8_t*)0x7fff001ffc17 = 0x0;
    *(uint8_t*)0x7fff001ffc16 = 0x0;
    *(uint8_t*)0x7fff001ffc15 = 0x0;
    *(uint8_t*)0x7fff001ffc14 = 0x0;
    *(uint8_t*)0x7fff001ffc13 = 0x0;
    *(uint8_t*)0x7fff001ffc12 = 0x0;
    *(uint8_t*)0x7fff001ffc11 = 0x0;
    *(uint128_t*)0x7fff001ffc10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffc2f = 0x0;
    *(uint8_t*)0x7fff001ffc2e = 0x0;
    *(uint8_t*)0x7fff001ffc2d = 0x0;
    *(uint8_t*)0x7fff001ffc2c = 0x0;
    *(uint8_t*)0x7fff001ffc2b = 0x0;
    *(uint8_t*)0x7fff001ffc2a = 0x0;
    *(uint8_t*)0x7fff001ffc29 = 0x0;
    *(uint8_t*)0x7fff001ffc28 = 0x0;
    *(uint8_t*)0x7fff001ffc27 = 0x0;
    *(uint8_t*)0x7fff001ffc26 = 0x0;
    *(uint8_t*)0x7fff001ffc25 = 0x0;
    *(uint8_t*)0x7fff001ffc24 = 0x0;
    *(uint8_t*)0x7fff001ffc23 = 0x0;
    *(uint8_t*)0x7fff001ffc22 = 0x0;
    *(uint8_t*)0x7fff001ffc21 = 0x0;
    *(uint128_t*)0x7fff001ffc20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffc3f = 0x0;
    *(uint8_t*)0x7fff001ffc3e = 0x0;
    *(uint8_t*)0x7fff001ffc3d = 0x0;
    *(uint8_t*)0x7fff001ffc3c = 0x0;
    *(uint8_t*)0x7fff001ffc3b = 0x0;
    *(uint8_t*)0x7fff001ffc3a = 0x0;
    *(uint8_t*)0x7fff001ffc39 = 0x0;
    *(uint8_t*)0x7fff001ffc38 = 0x0;
    *(uint8_t*)0x7fff001ffc37 = 0x0;
    *(uint8_t*)0x7fff001ffc36 = 0x0;
    *(uint8_t*)0x7fff001ffc35 = 0x0;
    *(uint8_t*)0x7fff001ffc34 = 0x0;
    *(uint8_t*)0x7fff001ffc33 = 0x0;
    *(uint8_t*)0x7fff001ffc32 = 0x0;
    *(uint8_t*)0x7fff001ffc31 = 0x0;
    *(uint128_t*)0x7fff001ffc30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffc4f = 0x0;
    *(uint8_t*)0x7fff001ffc4e = 0x0;
    *(uint8_t*)0x7fff001ffc4d = 0x0;
    *(uint8_t*)0x7fff001ffc4c = 0x0;
    *(uint8_t*)0x7fff001ffc4b = 0x0;
    *(uint8_t*)0x7fff001ffc4a = 0x0;
    *(uint8_t*)0x7fff001ffc49 = 0x0;
    *(uint8_t*)0x7fff001ffc48 = 0x0;
    *(uint8_t*)0x7fff001ffc47 = 0x0;
    *(uint8_t*)0x7fff001ffc46 = 0x0;
    *(uint8_t*)0x7fff001ffc45 = 0x0;
    *(uint8_t*)0x7fff001ffc44 = 0x0;
    *(uint8_t*)0x7fff001ffc43 = 0x0;
    *(uint8_t*)0x7fff001ffc42 = 0x0;
    *(uint8_t*)0x7fff001ffc41 = 0x0;
    *(uint128_t*)0x7fff001ffc40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffc5f = 0x0;
    *(uint8_t*)0x7fff001ffc5e = 0x0;
    *(uint8_t*)0x7fff001ffc5d = 0x0;
    *(uint8_t*)0x7fff001ffc5c = 0x0;
    *(uint8_t*)0x7fff001ffc5b = 0x0;
    *(uint8_t*)0x7fff001ffc5a = 0x0;
    *(uint8_t*)0x7fff001ffc59 = 0x0;
    *(uint8_t*)0x7fff001ffc58 = 0x0;
    *(uint8_t*)0x7fff001ffc57 = 0x0;
    *(uint8_t*)0x7fff001ffc56 = 0x0;
    *(uint8_t*)0x7fff001ffc55 = 0x0;
    *(uint8_t*)0x7fff001ffc54 = 0x0;
    *(uint8_t*)0x7fff001ffc53 = 0x0;
    *(uint8_t*)0x7fff001ffc52 = 0x0;
    *(uint8_t*)0x7fff001ffc51 = 0x0;
    *(uint128_t*)0x7fff001ffc50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffc6f = 0x0;
    *(uint8_t*)0x7fff001ffc6e = 0x0;
    *(uint8_t*)0x7fff001ffc6d = 0x0;
    *(uint8_t*)0x7fff001ffc6c = 0x0;
    *(uint8_t*)0x7fff001ffc6b = 0x0;
    *(uint8_t*)0x7fff001ffc6a = 0x0;
    *(uint8_t*)0x7fff001ffc69 = 0x0;
    *(uint8_t*)0x7fff001ffc68 = 0x0;
    *(uint8_t*)0x7fff001ffc67 = 0x0;
    *(uint8_t*)0x7fff001ffc66 = 0x0;
    *(uint8_t*)0x7fff001ffc65 = 0x0;
    *(uint8_t*)0x7fff001ffc64 = 0x0;
    *(uint8_t*)0x7fff001ffc63 = 0x0;
    *(uint8_t*)0x7fff001ffc62 = 0x0;
    *(uint8_t*)0x7fff001ffc61 = 0x0;
    *(uint128_t*)0x7fff001ffc60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t459;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffc7f = 0x0;
    *(uint8_t*)0x7fff001ffc7e = 0x0;
    *(uint8_t*)0x7fff001ffc7d = 0x0;
    *(uint8_t*)0x7fff001ffc7c = 0x0;
    *(uint8_t*)0x7fff001ffc7b = 0x0;
    *(uint8_t*)0x7fff001ffc7a = 0x0;
    *(uint8_t*)0x7fff001ffc79 = 0x0;
    *(uint8_t*)0x7fff001ffc78 = 0x0;
    *(uint8_t*)0x7fff001ffc77 = 0x0;
    *(uint8_t*)0x7fff001ffc76 = 0x0;
    *(uint8_t*)0x7fff001ffc75 = 0x0;
    *(uint8_t*)0x7fff001ffc74 = 0x0;
    *(uint8_t*)0x7fff001ffc73 = 0x0;
    *(uint8_t*)0x7fff001ffc72 = 0x0;
    *(uint8_t*)0x7fff001ffc71 = 0x0;
    *(uint128_t*)0x7fff001ffc70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffc8f = 0x0;
    *(uint8_t*)0x7fff001ffc8e = 0x0;
    *(uint8_t*)0x7fff001ffc8d = 0x0;
    *(uint8_t*)0x7fff001ffc8c = 0x0;
    *(uint8_t*)0x7fff001ffc8b = 0x0;
    *(uint8_t*)0x7fff001ffc8a = 0x0;
    *(uint8_t*)0x7fff001ffc89 = 0x0;
    *(uint8_t*)0x7fff001ffc88 = 0x0;
    *(uint8_t*)0x7fff001ffc87 = 0x0;
    *(uint8_t*)0x7fff001ffc86 = 0x0;
    *(uint8_t*)0x7fff001ffc85 = 0x0;
    *(uint8_t*)0x7fff001ffc84 = 0x0;
    *(uint8_t*)0x7fff001ffc83 = 0x0;
    *(uint8_t*)0x7fff001ffc82 = 0x0;
    *(uint8_t*)0x7fff001ffc81 = 0x0;
    *(uint128_t*)0x7fff001ffc80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffc9f = 0x0;
    *(uint8_t*)0x7fff001ffc9e = 0x0;
    *(uint8_t*)0x7fff001ffc9d = 0x0;
    *(uint8_t*)0x7fff001ffc9c = 0x0;
    *(uint8_t*)0x7fff001ffc9b = 0x0;
    *(uint8_t*)0x7fff001ffc9a = 0x0;
    *(uint8_t*)0x7fff001ffc99 = 0x0;
    *(uint8_t*)0x7fff001ffc98 = 0x0;
    *(uint8_t*)0x7fff001ffc97 = 0x0;
    *(uint8_t*)0x7fff001ffc96 = 0x0;
    *(uint8_t*)0x7fff001ffc95 = 0x0;
    *(uint8_t*)0x7fff001ffc94 = 0x0;
    *(uint8_t*)0x7fff001ffc93 = 0x0;
    *(uint8_t*)0x7fff001ffc92 = 0x0;
    *(uint8_t*)0x7fff001ffc91 = 0x0;
    *(uint128_t*)0x7fff001ffc90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffcaf = 0x0;
    *(uint8_t*)0x7fff001ffcae = 0x0;
    *(uint8_t*)0x7fff001ffcad = 0x0;
    *(uint8_t*)0x7fff001ffcac = 0x0;
    *(uint8_t*)0x7fff001ffcab = 0x0;
    *(uint8_t*)0x7fff001ffcaa = 0x0;
    *(uint8_t*)0x7fff001ffca9 = 0x0;
    *(uint8_t*)0x7fff001ffca8 = 0x0;
    *(uint8_t*)0x7fff001ffca7 = 0x0;
    *(uint8_t*)0x7fff001ffca6 = 0x0;
    *(uint8_t*)0x7fff001ffca5 = 0x0;
    *(uint8_t*)0x7fff001ffca4 = 0x0;
    *(uint8_t*)0x7fff001ffca3 = 0x0;
    *(uint8_t*)0x7fff001ffca2 = 0x0;
    *(uint8_t*)0x7fff001ffca1 = 0x0;
    *(uint128_t*)0x7fff001ffca0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffcbf = 0x0;
    *(uint8_t*)0x7fff001ffcbe = 0x0;
    *(uint8_t*)0x7fff001ffcbd = 0x0;
    *(uint8_t*)0x7fff001ffcbc = 0x0;
    *(uint8_t*)0x7fff001ffcbb = 0x0;
    *(uint8_t*)0x7fff001ffcba = 0x0;
    *(uint8_t*)0x7fff001ffcb9 = 0x0;
    *(uint8_t*)0x7fff001ffcb8 = 0x0;
    *(uint8_t*)0x7fff001ffcb7 = 0x0;
    *(uint8_t*)0x7fff001ffcb6 = 0x0;
    *(uint8_t*)0x7fff001ffcb5 = 0x0;
    *(uint8_t*)0x7fff001ffcb4 = 0x0;
    *(uint8_t*)0x7fff001ffcb3 = 0x0;
    *(uint8_t*)0x7fff001ffcb2 = 0x0;
    *(uint8_t*)0x7fff001ffcb1 = 0x0;
    *(uint128_t*)0x7fff001ffcb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffccf = 0x0;
    *(uint8_t*)0x7fff001ffcce = 0x0;
    *(uint8_t*)0x7fff001ffccd = 0x0;
    *(uint8_t*)0x7fff001ffccc = 0x0;
    *(uint8_t*)0x7fff001ffccb = 0x0;
    *(uint8_t*)0x7fff001ffcca = 0x0;
    *(uint8_t*)0x7fff001ffcc9 = 0x0;
    *(uint8_t*)0x7fff001ffcc8 = 0x0;
    *(uint8_t*)0x7fff001ffcc7 = 0x0;
    *(uint8_t*)0x7fff001ffcc6 = 0x0;
    *(uint8_t*)0x7fff001ffcc5 = 0x0;
    *(uint8_t*)0x7fff001ffcc4 = 0x0;
    *(uint8_t*)0x7fff001ffcc3 = 0x0;
    *(uint8_t*)0x7fff001ffcc2 = 0x0;
    *(uint8_t*)0x7fff001ffcc1 = 0x0;
    *(uint128_t*)0x7fff001ffcc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffcdf = 0x0;
    *(uint8_t*)0x7fff001ffcde = 0x0;
    *(uint8_t*)0x7fff001ffcdd = 0x0;
    *(uint8_t*)0x7fff001ffcdc = 0x0;
    *(uint8_t*)0x7fff001ffcdb = 0x0;
    *(uint8_t*)0x7fff001ffcda = 0x0;
    *(uint8_t*)0x7fff001ffcd9 = 0x0;
    *(uint8_t*)0x7fff001ffcd8 = 0x0;
    *(uint8_t*)0x7fff001ffcd7 = 0x0;
    *(uint8_t*)0x7fff001ffcd6 = 0x0;
    *(uint8_t*)0x7fff001ffcd5 = 0x0;
    *(uint8_t*)0x7fff001ffcd4 = 0x0;
    *(uint8_t*)0x7fff001ffcd3 = 0x0;
    *(uint8_t*)0x7fff001ffcd2 = 0x0;
    *(uint8_t*)0x7fff001ffcd1 = 0x0;
    *(uint128_t*)0x7fff001ffcd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffcef = 0x0;
    *(uint8_t*)0x7fff001ffcee = 0x0;
    *(uint8_t*)0x7fff001ffced = 0x0;
    *(uint8_t*)0x7fff001ffcec = 0x0;
    *(uint8_t*)0x7fff001ffceb = 0x0;
    *(uint8_t*)0x7fff001ffcea = 0x0;
    *(uint8_t*)0x7fff001ffce9 = 0x0;
    *(uint8_t*)0x7fff001ffce8 = 0x0;
    *(uint8_t*)0x7fff001ffce7 = 0x0;
    *(uint8_t*)0x7fff001ffce6 = 0x0;
    *(uint8_t*)0x7fff001ffce5 = 0x0;
    *(uint8_t*)0x7fff001ffce4 = 0x0;
    *(uint8_t*)0x7fff001ffce3 = 0x0;
    *(uint8_t*)0x7fff001ffce2 = 0x0;
    *(uint8_t*)0x7fff001ffce1 = 0x0;
    *(uint128_t*)0x7fff001ffce0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t460;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffcff = 0x0;
    *(uint8_t*)0x7fff001ffcfe = 0x0;
    *(uint8_t*)0x7fff001ffcfd = 0x0;
    *(uint8_t*)0x7fff001ffcfc = 0x0;
    *(uint8_t*)0x7fff001ffcfb = 0x0;
    *(uint8_t*)0x7fff001ffcfa = 0x0;
    *(uint8_t*)0x7fff001ffcf9 = 0x0;
    *(uint8_t*)0x7fff001ffcf8 = 0x0;
    *(uint8_t*)0x7fff001ffcf7 = 0x0;
    *(uint8_t*)0x7fff001ffcf6 = 0x0;
    *(uint8_t*)0x7fff001ffcf5 = 0x0;
    *(uint8_t*)0x7fff001ffcf4 = 0x0;
    *(uint8_t*)0x7fff001ffcf3 = 0x0;
    *(uint8_t*)0x7fff001ffcf2 = 0x0;
    *(uint8_t*)0x7fff001ffcf1 = 0x0;
    *(uint128_t*)0x7fff001ffcf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffd0f = 0x0;
    *(uint8_t*)0x7fff001ffd0e = 0x0;
    *(uint8_t*)0x7fff001ffd0d = 0x0;
    *(uint8_t*)0x7fff001ffd0c = 0x0;
    *(uint8_t*)0x7fff001ffd0b = 0x0;
    *(uint8_t*)0x7fff001ffd0a = 0x0;
    *(uint8_t*)0x7fff001ffd09 = 0x0;
    *(uint8_t*)0x7fff001ffd08 = 0x0;
    *(uint8_t*)0x7fff001ffd07 = 0x0;
    *(uint8_t*)0x7fff001ffd06 = 0x0;
    *(uint8_t*)0x7fff001ffd05 = 0x0;
    *(uint8_t*)0x7fff001ffd04 = 0x0;
    *(uint8_t*)0x7fff001ffd03 = 0x0;
    *(uint8_t*)0x7fff001ffd02 = 0x0;
    *(uint8_t*)0x7fff001ffd01 = 0x0;
    *(uint128_t*)0x7fff001ffd00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffd1f = 0x0;
    *(uint8_t*)0x7fff001ffd1e = 0x0;
    *(uint8_t*)0x7fff001ffd1d = 0x0;
    *(uint8_t*)0x7fff001ffd1c = 0x0;
    *(uint8_t*)0x7fff001ffd1b = 0x0;
    *(uint8_t*)0x7fff001ffd1a = 0x0;
    *(uint8_t*)0x7fff001ffd19 = 0x0;
    *(uint8_t*)0x7fff001ffd18 = 0x0;
    *(uint8_t*)0x7fff001ffd17 = 0x0;
    *(uint8_t*)0x7fff001ffd16 = 0x0;
    *(uint8_t*)0x7fff001ffd15 = 0x0;
    *(uint8_t*)0x7fff001ffd14 = 0x0;
    *(uint8_t*)0x7fff001ffd13 = 0x0;
    *(uint8_t*)0x7fff001ffd12 = 0x0;
    *(uint8_t*)0x7fff001ffd11 = 0x0;
    *(uint128_t*)0x7fff001ffd10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffd2f = 0x0;
    *(uint8_t*)0x7fff001ffd2e = 0x0;
    *(uint8_t*)0x7fff001ffd2d = 0x0;
    *(uint8_t*)0x7fff001ffd2c = 0x0;
    *(uint8_t*)0x7fff001ffd2b = 0x0;
    *(uint8_t*)0x7fff001ffd2a = 0x0;
    *(uint8_t*)0x7fff001ffd29 = 0x0;
    *(uint8_t*)0x7fff001ffd28 = 0x0;
    *(uint8_t*)0x7fff001ffd27 = 0x0;
    *(uint8_t*)0x7fff001ffd26 = 0x0;
    *(uint8_t*)0x7fff001ffd25 = 0x0;
    *(uint8_t*)0x7fff001ffd24 = 0x0;
    *(uint8_t*)0x7fff001ffd23 = 0x0;
    *(uint8_t*)0x7fff001ffd22 = 0x0;
    *(uint8_t*)0x7fff001ffd21 = 0x0;
    *(uint128_t*)0x7fff001ffd20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffd3f = 0x0;
    *(uint8_t*)0x7fff001ffd3e = 0x0;
    *(uint8_t*)0x7fff001ffd3d = 0x0;
    *(uint8_t*)0x7fff001ffd3c = 0x0;
    *(uint8_t*)0x7fff001ffd3b = 0x0;
    *(uint8_t*)0x7fff001ffd3a = 0x0;
    *(uint8_t*)0x7fff001ffd39 = 0x0;
    *(uint8_t*)0x7fff001ffd38 = 0x0;
    *(uint8_t*)0x7fff001ffd37 = 0x0;
    *(uint8_t*)0x7fff001ffd36 = 0x0;
    *(uint8_t*)0x7fff001ffd35 = 0x0;
    *(uint8_t*)0x7fff001ffd34 = 0x0;
    *(uint8_t*)0x7fff001ffd33 = 0x0;
    *(uint8_t*)0x7fff001ffd32 = 0x0;
    *(uint8_t*)0x7fff001ffd31 = 0x0;
    *(uint128_t*)0x7fff001ffd30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffd4f = 0x0;
    *(uint8_t*)0x7fff001ffd4e = 0x0;
    *(uint8_t*)0x7fff001ffd4d = 0x0;
    *(uint8_t*)0x7fff001ffd4c = 0x0;
    *(uint8_t*)0x7fff001ffd4b = 0x0;
    *(uint8_t*)0x7fff001ffd4a = 0x0;
    *(uint8_t*)0x7fff001ffd49 = 0x0;
    *(uint8_t*)0x7fff001ffd48 = 0x0;
    *(uint8_t*)0x7fff001ffd47 = 0x0;
    *(uint8_t*)0x7fff001ffd46 = 0x0;
    *(uint8_t*)0x7fff001ffd45 = 0x0;
    *(uint8_t*)0x7fff001ffd44 = 0x0;
    *(uint8_t*)0x7fff001ffd43 = 0x0;
    *(uint8_t*)0x7fff001ffd42 = 0x0;
    *(uint8_t*)0x7fff001ffd41 = 0x0;
    *(uint128_t*)0x7fff001ffd40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffd5f = 0x0;
    *(uint8_t*)0x7fff001ffd5e = 0x0;
    *(uint8_t*)0x7fff001ffd5d = 0x0;
    *(uint8_t*)0x7fff001ffd5c = 0x0;
    *(uint8_t*)0x7fff001ffd5b = 0x0;
    *(uint8_t*)0x7fff001ffd5a = 0x0;
    *(uint8_t*)0x7fff001ffd59 = 0x0;
    *(uint8_t*)0x7fff001ffd58 = 0x0;
    *(uint8_t*)0x7fff001ffd57 = 0x0;
    *(uint8_t*)0x7fff001ffd56 = 0x0;
    *(uint8_t*)0x7fff001ffd55 = 0x0;
    *(uint8_t*)0x7fff001ffd54 = 0x0;
    *(uint8_t*)0x7fff001ffd53 = 0x0;
    *(uint8_t*)0x7fff001ffd52 = 0x0;
    *(uint8_t*)0x7fff001ffd51 = 0x0;
    *(uint128_t*)0x7fff001ffd50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffd6f = 0x0;
    *(uint8_t*)0x7fff001ffd6e = 0x0;
    *(uint8_t*)0x7fff001ffd6d = 0x0;
    *(uint8_t*)0x7fff001ffd6c = 0x0;
    *(uint8_t*)0x7fff001ffd6b = 0x0;
    *(uint8_t*)0x7fff001ffd6a = 0x0;
    *(uint8_t*)0x7fff001ffd69 = 0x0;
    *(uint8_t*)0x7fff001ffd68 = 0x0;
    *(uint8_t*)0x7fff001ffd67 = 0x0;
    *(uint8_t*)0x7fff001ffd66 = 0x0;
    *(uint8_t*)0x7fff001ffd65 = 0x0;
    *(uint8_t*)0x7fff001ffd64 = 0x0;
    *(uint8_t*)0x7fff001ffd63 = 0x0;
    *(uint8_t*)0x7fff001ffd62 = 0x0;
    *(uint8_t*)0x7fff001ffd61 = 0x0;
    *(uint128_t*)0x7fff001ffd60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t461;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffd7f = 0x0;
    *(uint8_t*)0x7fff001ffd7e = 0x0;
    *(uint8_t*)0x7fff001ffd7d = 0x0;
    *(uint8_t*)0x7fff001ffd7c = 0x0;
    *(uint8_t*)0x7fff001ffd7b = 0x0;
    *(uint8_t*)0x7fff001ffd7a = 0x0;
    *(uint8_t*)0x7fff001ffd79 = 0x0;
    *(uint8_t*)0x7fff001ffd78 = 0x0;
    *(uint8_t*)0x7fff001ffd77 = 0x0;
    *(uint8_t*)0x7fff001ffd76 = 0x0;
    *(uint8_t*)0x7fff001ffd75 = 0x0;
    *(uint8_t*)0x7fff001ffd74 = 0x0;
    *(uint8_t*)0x7fff001ffd73 = 0x0;
    *(uint8_t*)0x7fff001ffd72 = 0x0;
    *(uint8_t*)0x7fff001ffd71 = 0x0;
    *(uint128_t*)0x7fff001ffd70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffd8f = 0x0;
    *(uint8_t*)0x7fff001ffd8e = 0x0;
    *(uint8_t*)0x7fff001ffd8d = 0x0;
    *(uint8_t*)0x7fff001ffd8c = 0x0;
    *(uint8_t*)0x7fff001ffd8b = 0x0;
    *(uint8_t*)0x7fff001ffd8a = 0x0;
    *(uint8_t*)0x7fff001ffd89 = 0x0;
    *(uint8_t*)0x7fff001ffd88 = 0x0;
    *(uint8_t*)0x7fff001ffd87 = 0x0;
    *(uint8_t*)0x7fff001ffd86 = 0x0;
    *(uint8_t*)0x7fff001ffd85 = 0x0;
    *(uint8_t*)0x7fff001ffd84 = 0x0;
    *(uint8_t*)0x7fff001ffd83 = 0x0;
    *(uint8_t*)0x7fff001ffd82 = 0x0;
    *(uint8_t*)0x7fff001ffd81 = 0x0;
    *(uint128_t*)0x7fff001ffd80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffd9f = 0x0;
    *(uint8_t*)0x7fff001ffd9e = 0x0;
    *(uint8_t*)0x7fff001ffd9d = 0x0;
    *(uint8_t*)0x7fff001ffd9c = 0x0;
    *(uint8_t*)0x7fff001ffd9b = 0x0;
    *(uint8_t*)0x7fff001ffd9a = 0x0;
    *(uint8_t*)0x7fff001ffd99 = 0x0;
    *(uint8_t*)0x7fff001ffd98 = 0x0;
    *(uint8_t*)0x7fff001ffd97 = 0x0;
    *(uint8_t*)0x7fff001ffd96 = 0x0;
    *(uint8_t*)0x7fff001ffd95 = 0x0;
    *(uint8_t*)0x7fff001ffd94 = 0x0;
    *(uint8_t*)0x7fff001ffd93 = 0x0;
    *(uint8_t*)0x7fff001ffd92 = 0x0;
    *(uint8_t*)0x7fff001ffd91 = 0x0;
    *(uint128_t*)0x7fff001ffd90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffdaf = 0x0;
    *(uint8_t*)0x7fff001ffdae = 0x0;
    *(uint8_t*)0x7fff001ffdad = 0x0;
    *(uint8_t*)0x7fff001ffdac = 0x0;
    *(uint8_t*)0x7fff001ffdab = 0x0;
    *(uint8_t*)0x7fff001ffdaa = 0x0;
    *(uint8_t*)0x7fff001ffda9 = 0x0;
    *(uint8_t*)0x7fff001ffda8 = 0x0;
    *(uint8_t*)0x7fff001ffda7 = 0x0;
    *(uint8_t*)0x7fff001ffda6 = 0x0;
    *(uint8_t*)0x7fff001ffda5 = 0x0;
    *(uint8_t*)0x7fff001ffda4 = 0x0;
    *(uint8_t*)0x7fff001ffda3 = 0x0;
    *(uint8_t*)0x7fff001ffda2 = 0x0;
    *(uint8_t*)0x7fff001ffda1 = 0x0;
    *(uint128_t*)0x7fff001ffda0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffdbf = 0x0;
    *(uint8_t*)0x7fff001ffdbe = 0x0;
    *(uint8_t*)0x7fff001ffdbd = 0x0;
    *(uint8_t*)0x7fff001ffdbc = 0x0;
    *(uint8_t*)0x7fff001ffdbb = 0x0;
    *(uint8_t*)0x7fff001ffdba = 0x0;
    *(uint8_t*)0x7fff001ffdb9 = 0x0;
    *(uint8_t*)0x7fff001ffdb8 = 0x0;
    *(uint8_t*)0x7fff001ffdb7 = 0x0;
    *(uint8_t*)0x7fff001ffdb6 = 0x0;
    *(uint8_t*)0x7fff001ffdb5 = 0x0;
    *(uint8_t*)0x7fff001ffdb4 = 0x0;
    *(uint8_t*)0x7fff001ffdb3 = 0x0;
    *(uint8_t*)0x7fff001ffdb2 = 0x0;
    *(uint8_t*)0x7fff001ffdb1 = 0x0;
    *(uint128_t*)0x7fff001ffdb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffdcf = 0x0;
    *(uint8_t*)0x7fff001ffdce = 0x0;
    *(uint8_t*)0x7fff001ffdcd = 0x0;
    *(uint8_t*)0x7fff001ffdcc = 0x0;
    *(uint8_t*)0x7fff001ffdcb = 0x0;
    *(uint8_t*)0x7fff001ffdca = 0x0;
    *(uint8_t*)0x7fff001ffdc9 = 0x0;
    *(uint8_t*)0x7fff001ffdc8 = 0x0;
    *(uint8_t*)0x7fff001ffdc7 = 0x0;
    *(uint8_t*)0x7fff001ffdc6 = 0x0;
    *(uint8_t*)0x7fff001ffdc5 = 0x0;
    *(uint8_t*)0x7fff001ffdc4 = 0x0;
    *(uint8_t*)0x7fff001ffdc3 = 0x0;
    *(uint8_t*)0x7fff001ffdc2 = 0x0;
    *(uint8_t*)0x7fff001ffdc1 = 0x0;
    *(uint128_t*)0x7fff001ffdc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffddf = 0x0;
    *(uint8_t*)0x7fff001ffdde = 0x0;
    *(uint8_t*)0x7fff001ffddd = 0x0;
    *(uint8_t*)0x7fff001ffddc = 0x0;
    *(uint8_t*)0x7fff001ffddb = 0x0;
    *(uint8_t*)0x7fff001ffdda = 0x0;
    *(uint8_t*)0x7fff001ffdd9 = 0x0;
    *(uint8_t*)0x7fff001ffdd8 = 0x0;
    *(uint8_t*)0x7fff001ffdd7 = 0x0;
    *(uint8_t*)0x7fff001ffdd6 = 0x0;
    *(uint8_t*)0x7fff001ffdd5 = 0x0;
    *(uint8_t*)0x7fff001ffdd4 = 0x0;
    *(uint8_t*)0x7fff001ffdd3 = 0x0;
    *(uint8_t*)0x7fff001ffdd2 = 0x0;
    *(uint8_t*)0x7fff001ffdd1 = 0x0;
    *(uint128_t*)0x7fff001ffdd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffdef = 0x0;
    *(uint8_t*)0x7fff001ffdee = 0x0;
    *(uint8_t*)0x7fff001ffded = 0x0;
    *(uint8_t*)0x7fff001ffdec = 0x0;
    *(uint8_t*)0x7fff001ffdeb = 0x0;
    *(uint8_t*)0x7fff001ffdea = 0x0;
    *(uint8_t*)0x7fff001ffde9 = 0x0;
    *(uint8_t*)0x7fff001ffde8 = 0x0;
    *(uint8_t*)0x7fff001ffde7 = 0x0;
    *(uint8_t*)0x7fff001ffde6 = 0x0;
    *(uint8_t*)0x7fff001ffde5 = 0x0;
    *(uint8_t*)0x7fff001ffde4 = 0x0;
    *(uint8_t*)0x7fff001ffde3 = 0x0;
    *(uint8_t*)0x7fff001ffde2 = 0x0;
    *(uint8_t*)0x7fff001ffde1 = 0x0;
    *(uint128_t*)0x7fff001ffde0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t462;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffdff = 0x0;
    *(uint8_t*)0x7fff001ffdfe = 0x0;
    *(uint8_t*)0x7fff001ffdfd = 0x0;
    *(uint8_t*)0x7fff001ffdfc = 0x0;
    *(uint8_t*)0x7fff001ffdfb = 0x0;
    *(uint8_t*)0x7fff001ffdfa = 0x0;
    *(uint8_t*)0x7fff001ffdf9 = 0x0;
    *(uint8_t*)0x7fff001ffdf8 = 0x0;
    *(uint8_t*)0x7fff001ffdf7 = 0x0;
    *(uint8_t*)0x7fff001ffdf6 = 0x0;
    *(uint8_t*)0x7fff001ffdf5 = 0x0;
    *(uint8_t*)0x7fff001ffdf4 = 0x0;
    *(uint8_t*)0x7fff001ffdf3 = 0x0;
    *(uint8_t*)0x7fff001ffdf2 = 0x0;
    *(uint8_t*)0x7fff001ffdf1 = 0x0;
    *(uint128_t*)0x7fff001ffdf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffe0f = 0x0;
    *(uint8_t*)0x7fff001ffe0e = 0x0;
    *(uint8_t*)0x7fff001ffe0d = 0x0;
    *(uint8_t*)0x7fff001ffe0c = 0x0;
    *(uint8_t*)0x7fff001ffe0b = 0x0;
    *(uint8_t*)0x7fff001ffe0a = 0x0;
    *(uint8_t*)0x7fff001ffe09 = 0x0;
    *(uint8_t*)0x7fff001ffe08 = 0x0;
    *(uint8_t*)0x7fff001ffe07 = 0x0;
    *(uint8_t*)0x7fff001ffe06 = 0x0;
    *(uint8_t*)0x7fff001ffe05 = 0x0;
    *(uint8_t*)0x7fff001ffe04 = 0x0;
    *(uint8_t*)0x7fff001ffe03 = 0x0;
    *(uint8_t*)0x7fff001ffe02 = 0x0;
    *(uint8_t*)0x7fff001ffe01 = 0x0;
    *(uint128_t*)0x7fff001ffe00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffe1f = 0x0;
    *(uint8_t*)0x7fff001ffe1e = 0x0;
    *(uint8_t*)0x7fff001ffe1d = 0x0;
    *(uint8_t*)0x7fff001ffe1c = 0x0;
    *(uint8_t*)0x7fff001ffe1b = 0x0;
    *(uint8_t*)0x7fff001ffe1a = 0x0;
    *(uint8_t*)0x7fff001ffe19 = 0x0;
    *(uint8_t*)0x7fff001ffe18 = 0x0;
    *(uint8_t*)0x7fff001ffe17 = 0x0;
    *(uint8_t*)0x7fff001ffe16 = 0x0;
    *(uint8_t*)0x7fff001ffe15 = 0x0;
    *(uint8_t*)0x7fff001ffe14 = 0x0;
    *(uint8_t*)0x7fff001ffe13 = 0x0;
    *(uint8_t*)0x7fff001ffe12 = 0x0;
    *(uint8_t*)0x7fff001ffe11 = 0x0;
    *(uint128_t*)0x7fff001ffe10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffe2f = 0x0;
    *(uint8_t*)0x7fff001ffe2e = 0x0;
    *(uint8_t*)0x7fff001ffe2d = 0x0;
    *(uint8_t*)0x7fff001ffe2c = 0x0;
    *(uint8_t*)0x7fff001ffe2b = 0x0;
    *(uint8_t*)0x7fff001ffe2a = 0x0;
    *(uint8_t*)0x7fff001ffe29 = 0x0;
    *(uint8_t*)0x7fff001ffe28 = 0x0;
    *(uint8_t*)0x7fff001ffe27 = 0x0;
    *(uint8_t*)0x7fff001ffe26 = 0x0;
    *(uint8_t*)0x7fff001ffe25 = 0x0;
    *(uint8_t*)0x7fff001ffe24 = 0x0;
    *(uint8_t*)0x7fff001ffe23 = 0x0;
    *(uint8_t*)0x7fff001ffe22 = 0x0;
    *(uint8_t*)0x7fff001ffe21 = 0x0;
    *(uint128_t*)0x7fff001ffe20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffe3f = 0x0;
    *(uint8_t*)0x7fff001ffe3e = 0x0;
    *(uint8_t*)0x7fff001ffe3d = 0x0;
    *(uint8_t*)0x7fff001ffe3c = 0x0;
    *(uint8_t*)0x7fff001ffe3b = 0x0;
    *(uint8_t*)0x7fff001ffe3a = 0x0;
    *(uint8_t*)0x7fff001ffe39 = 0x0;
    *(uint8_t*)0x7fff001ffe38 = 0x0;
    *(uint8_t*)0x7fff001ffe37 = 0x0;
    *(uint8_t*)0x7fff001ffe36 = 0x0;
    *(uint8_t*)0x7fff001ffe35 = 0x0;
    *(uint8_t*)0x7fff001ffe34 = 0x0;
    *(uint8_t*)0x7fff001ffe33 = 0x0;
    *(uint8_t*)0x7fff001ffe32 = 0x0;
    *(uint8_t*)0x7fff001ffe31 = 0x0;
    *(uint128_t*)0x7fff001ffe30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffe4f = 0x0;
    *(uint8_t*)0x7fff001ffe4e = 0x0;
    *(uint8_t*)0x7fff001ffe4d = 0x0;
    *(uint8_t*)0x7fff001ffe4c = 0x0;
    *(uint8_t*)0x7fff001ffe4b = 0x0;
    *(uint8_t*)0x7fff001ffe4a = 0x0;
    *(uint8_t*)0x7fff001ffe49 = 0x0;
    *(uint8_t*)0x7fff001ffe48 = 0x0;
    *(uint8_t*)0x7fff001ffe47 = 0x0;
    *(uint8_t*)0x7fff001ffe46 = 0x0;
    *(uint8_t*)0x7fff001ffe45 = 0x0;
    *(uint8_t*)0x7fff001ffe44 = 0x0;
    *(uint8_t*)0x7fff001ffe43 = 0x0;
    *(uint8_t*)0x7fff001ffe42 = 0x0;
    *(uint8_t*)0x7fff001ffe41 = 0x0;
    *(uint128_t*)0x7fff001ffe40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffe5f = 0x0;
    *(uint8_t*)0x7fff001ffe5e = 0x0;
    *(uint8_t*)0x7fff001ffe5d = 0x0;
    *(uint8_t*)0x7fff001ffe5c = 0x0;
    *(uint8_t*)0x7fff001ffe5b = 0x0;
    *(uint8_t*)0x7fff001ffe5a = 0x0;
    *(uint8_t*)0x7fff001ffe59 = 0x0;
    *(uint8_t*)0x7fff001ffe58 = 0x0;
    *(uint8_t*)0x7fff001ffe57 = 0x0;
    *(uint8_t*)0x7fff001ffe56 = 0x0;
    *(uint8_t*)0x7fff001ffe55 = 0x0;
    *(uint8_t*)0x7fff001ffe54 = 0x0;
    *(uint8_t*)0x7fff001ffe53 = 0x0;
    *(uint8_t*)0x7fff001ffe52 = 0x0;
    *(uint8_t*)0x7fff001ffe51 = 0x0;
    *(uint128_t*)0x7fff001ffe50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffe6f = 0x0;
    *(uint8_t*)0x7fff001ffe6e = 0x0;
    *(uint8_t*)0x7fff001ffe6d = 0x0;
    *(uint8_t*)0x7fff001ffe6c = 0x0;
    *(uint8_t*)0x7fff001ffe6b = 0x0;
    *(uint8_t*)0x7fff001ffe6a = 0x0;
    *(uint8_t*)0x7fff001ffe69 = 0x0;
    *(uint8_t*)0x7fff001ffe68 = 0x0;
    *(uint8_t*)0x7fff001ffe67 = 0x0;
    *(uint8_t*)0x7fff001ffe66 = 0x0;
    *(uint8_t*)0x7fff001ffe65 = 0x0;
    *(uint8_t*)0x7fff001ffe64 = 0x0;
    *(uint8_t*)0x7fff001ffe63 = 0x0;
    *(uint8_t*)0x7fff001ffe62 = 0x0;
    *(uint8_t*)0x7fff001ffe61 = 0x0;
    *(uint128_t*)0x7fff001ffe60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t463;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffe7f = 0x0;
    *(uint8_t*)0x7fff001ffe7e = 0x0;
    *(uint8_t*)0x7fff001ffe7d = 0x0;
    *(uint8_t*)0x7fff001ffe7c = 0x0;
    *(uint8_t*)0x7fff001ffe7b = 0x0;
    *(uint8_t*)0x7fff001ffe7a = 0x0;
    *(uint8_t*)0x7fff001ffe79 = 0x0;
    *(uint8_t*)0x7fff001ffe78 = 0x0;
    *(uint8_t*)0x7fff001ffe77 = 0x0;
    *(uint8_t*)0x7fff001ffe76 = 0x0;
    *(uint8_t*)0x7fff001ffe75 = 0x0;
    *(uint8_t*)0x7fff001ffe74 = 0x0;
    *(uint8_t*)0x7fff001ffe73 = 0x0;
    *(uint8_t*)0x7fff001ffe72 = 0x0;
    *(uint8_t*)0x7fff001ffe71 = 0x0;
    *(uint128_t*)0x7fff001ffe70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffe8f = 0x0;
    *(uint8_t*)0x7fff001ffe8e = 0x0;
    *(uint8_t*)0x7fff001ffe8d = 0x0;
    *(uint8_t*)0x7fff001ffe8c = 0x0;
    *(uint8_t*)0x7fff001ffe8b = 0x0;
    *(uint8_t*)0x7fff001ffe8a = 0x0;
    *(uint8_t*)0x7fff001ffe89 = 0x0;
    *(uint8_t*)0x7fff001ffe88 = 0x0;
    *(uint8_t*)0x7fff001ffe87 = 0x0;
    *(uint8_t*)0x7fff001ffe86 = 0x0;
    *(uint8_t*)0x7fff001ffe85 = 0x0;
    *(uint8_t*)0x7fff001ffe84 = 0x0;
    *(uint8_t*)0x7fff001ffe83 = 0x0;
    *(uint8_t*)0x7fff001ffe82 = 0x0;
    *(uint8_t*)0x7fff001ffe81 = 0x0;
    *(uint128_t*)0x7fff001ffe80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffe9f = 0x0;
    *(uint8_t*)0x7fff001ffe9e = 0x0;
    *(uint8_t*)0x7fff001ffe9d = 0x0;
    *(uint8_t*)0x7fff001ffe9c = 0x0;
    *(uint8_t*)0x7fff001ffe9b = 0x0;
    *(uint8_t*)0x7fff001ffe9a = 0x0;
    *(uint8_t*)0x7fff001ffe99 = 0x0;
    *(uint8_t*)0x7fff001ffe98 = 0x0;
    *(uint8_t*)0x7fff001ffe97 = 0x0;
    *(uint8_t*)0x7fff001ffe96 = 0x0;
    *(uint8_t*)0x7fff001ffe95 = 0x0;
    *(uint8_t*)0x7fff001ffe94 = 0x0;
    *(uint8_t*)0x7fff001ffe93 = 0x0;
    *(uint8_t*)0x7fff001ffe92 = 0x0;
    *(uint8_t*)0x7fff001ffe91 = 0x0;
    *(uint128_t*)0x7fff001ffe90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffeaf = 0x0;
    *(uint8_t*)0x7fff001ffeae = 0x0;
    *(uint8_t*)0x7fff001ffead = 0x0;
    *(uint8_t*)0x7fff001ffeac = 0x0;
    *(uint8_t*)0x7fff001ffeab = 0x0;
    *(uint8_t*)0x7fff001ffeaa = 0x0;
    *(uint8_t*)0x7fff001ffea9 = 0x0;
    *(uint8_t*)0x7fff001ffea8 = 0x0;
    *(uint8_t*)0x7fff001ffea7 = 0x0;
    *(uint8_t*)0x7fff001ffea6 = 0x0;
    *(uint8_t*)0x7fff001ffea5 = 0x0;
    *(uint8_t*)0x7fff001ffea4 = 0x0;
    *(uint8_t*)0x7fff001ffea3 = 0x0;
    *(uint8_t*)0x7fff001ffea2 = 0x0;
    *(uint8_t*)0x7fff001ffea1 = 0x0;
    *(uint128_t*)0x7fff001ffea0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffebf = 0x0;
    *(uint8_t*)0x7fff001ffebe = 0x0;
    *(uint8_t*)0x7fff001ffebd = 0x0;
    *(uint8_t*)0x7fff001ffebc = 0x0;
    *(uint8_t*)0x7fff001ffebb = 0x0;
    *(uint8_t*)0x7fff001ffeba = 0x0;
    *(uint8_t*)0x7fff001ffeb9 = 0x0;
    *(uint8_t*)0x7fff001ffeb8 = 0x0;
    *(uint8_t*)0x7fff001ffeb7 = 0x0;
    *(uint8_t*)0x7fff001ffeb6 = 0x0;
    *(uint8_t*)0x7fff001ffeb5 = 0x0;
    *(uint8_t*)0x7fff001ffeb4 = 0x0;
    *(uint8_t*)0x7fff001ffeb3 = 0x0;
    *(uint8_t*)0x7fff001ffeb2 = 0x0;
    *(uint8_t*)0x7fff001ffeb1 = 0x0;
    *(uint128_t*)0x7fff001ffeb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffecf = 0x0;
    *(uint8_t*)0x7fff001ffece = 0x0;
    *(uint8_t*)0x7fff001ffecd = 0x0;
    *(uint8_t*)0x7fff001ffecc = 0x0;
    *(uint8_t*)0x7fff001ffecb = 0x0;
    *(uint8_t*)0x7fff001ffeca = 0x0;
    *(uint8_t*)0x7fff001ffec9 = 0x0;
    *(uint8_t*)0x7fff001ffec8 = 0x0;
    *(uint8_t*)0x7fff001ffec7 = 0x0;
    *(uint8_t*)0x7fff001ffec6 = 0x0;
    *(uint8_t*)0x7fff001ffec5 = 0x0;
    *(uint8_t*)0x7fff001ffec4 = 0x0;
    *(uint8_t*)0x7fff001ffec3 = 0x0;
    *(uint8_t*)0x7fff001ffec2 = 0x0;
    *(uint8_t*)0x7fff001ffec1 = 0x0;
    *(uint128_t*)0x7fff001ffec0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffedf = 0x0;
    *(uint8_t*)0x7fff001ffede = 0x0;
    *(uint8_t*)0x7fff001ffedd = 0x0;
    *(uint8_t*)0x7fff001ffedc = 0x0;
    *(uint8_t*)0x7fff001ffedb = 0x0;
    *(uint8_t*)0x7fff001ffeda = 0x0;
    *(uint8_t*)0x7fff001ffed9 = 0x0;
    *(uint8_t*)0x7fff001ffed8 = 0x0;
    *(uint8_t*)0x7fff001ffed7 = 0x0;
    *(uint8_t*)0x7fff001ffed6 = 0x0;
    *(uint8_t*)0x7fff001ffed5 = 0x0;
    *(uint8_t*)0x7fff001ffed4 = 0x0;
    *(uint8_t*)0x7fff001ffed3 = 0x0;
    *(uint8_t*)0x7fff001ffed2 = 0x0;
    *(uint8_t*)0x7fff001ffed1 = 0x0;
    *(uint128_t*)0x7fff001ffed0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffeef = 0x0;
    *(uint8_t*)0x7fff001ffeee = 0x0;
    *(uint8_t*)0x7fff001ffeed = 0x0;
    *(uint8_t*)0x7fff001ffeec = 0x0;
    *(uint8_t*)0x7fff001ffeeb = 0x0;
    *(uint8_t*)0x7fff001ffeea = 0x0;
    *(uint8_t*)0x7fff001ffee9 = 0x0;
    *(uint8_t*)0x7fff001ffee8 = 0x0;
    *(uint8_t*)0x7fff001ffee7 = 0x0;
    *(uint8_t*)0x7fff001ffee6 = 0x0;
    *(uint8_t*)0x7fff001ffee5 = 0x0;
    *(uint8_t*)0x7fff001ffee4 = 0x0;
    *(uint8_t*)0x7fff001ffee3 = 0x0;
    *(uint8_t*)0x7fff001ffee2 = 0x0;
    *(uint8_t*)0x7fff001ffee1 = 0x0;
    *(uint128_t*)0x7fff001ffee0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t464;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffeff = 0x0;
    *(uint8_t*)0x7fff001ffefe = 0x0;
    *(uint8_t*)0x7fff001ffefd = 0x0;
    *(uint8_t*)0x7fff001ffefc = 0x0;
    *(uint8_t*)0x7fff001ffefb = 0x0;
    *(uint8_t*)0x7fff001ffefa = 0x0;
    *(uint8_t*)0x7fff001ffef9 = 0x0;
    *(uint8_t*)0x7fff001ffef8 = 0x0;
    *(uint8_t*)0x7fff001ffef7 = 0x0;
    *(uint8_t*)0x7fff001ffef6 = 0x0;
    *(uint8_t*)0x7fff001ffef5 = 0x0;
    *(uint8_t*)0x7fff001ffef4 = 0x0;
    *(uint8_t*)0x7fff001ffef3 = 0x0;
    *(uint8_t*)0x7fff001ffef2 = 0x0;
    *(uint8_t*)0x7fff001ffef1 = 0x0;
    *(uint128_t*)0x7fff001ffef0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fff0f = 0x0;
    *(uint8_t*)0x7fff001fff0e = 0x0;
    *(uint8_t*)0x7fff001fff0d = 0x0;
    *(uint8_t*)0x7fff001fff0c = 0x0;
    *(uint8_t*)0x7fff001fff0b = 0x0;
    *(uint8_t*)0x7fff001fff0a = 0x0;
    *(uint8_t*)0x7fff001fff09 = 0x0;
    *(uint8_t*)0x7fff001fff08 = 0x0;
    *(uint8_t*)0x7fff001fff07 = 0x0;
    *(uint8_t*)0x7fff001fff06 = 0x0;
    *(uint8_t*)0x7fff001fff05 = 0x0;
    *(uint8_t*)0x7fff001fff04 = 0x0;
    *(uint8_t*)0x7fff001fff03 = 0x0;
    *(uint8_t*)0x7fff001fff02 = 0x0;
    *(uint8_t*)0x7fff001fff01 = 0x0;
    *(uint128_t*)0x7fff001fff00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fff1f = 0x0;
    *(uint8_t*)0x7fff001fff1e = 0x0;
    *(uint8_t*)0x7fff001fff1d = 0x0;
    *(uint8_t*)0x7fff001fff1c = 0x0;
    *(uint8_t*)0x7fff001fff1b = 0x0;
    *(uint8_t*)0x7fff001fff1a = 0x0;
    *(uint8_t*)0x7fff001fff19 = 0x0;
    *(uint8_t*)0x7fff001fff18 = 0x0;
    *(uint8_t*)0x7fff001fff17 = 0x0;
    *(uint8_t*)0x7fff001fff16 = 0x0;
    *(uint8_t*)0x7fff001fff15 = 0x0;
    *(uint8_t*)0x7fff001fff14 = 0x0;
    *(uint8_t*)0x7fff001fff13 = 0x0;
    *(uint8_t*)0x7fff001fff12 = 0x0;
    *(uint8_t*)0x7fff001fff11 = 0x0;
    *(uint128_t*)0x7fff001fff10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fff2f = 0x0;
    *(uint8_t*)0x7fff001fff2e = 0x0;
    *(uint8_t*)0x7fff001fff2d = 0x0;
    *(uint8_t*)0x7fff001fff2c = 0x0;
    *(uint8_t*)0x7fff001fff2b = 0x0;
    *(uint8_t*)0x7fff001fff2a = 0x0;
    *(uint8_t*)0x7fff001fff29 = 0x0;
    *(uint8_t*)0x7fff001fff28 = 0x0;
    *(uint8_t*)0x7fff001fff27 = 0x0;
    *(uint8_t*)0x7fff001fff26 = 0x0;
    *(uint8_t*)0x7fff001fff25 = 0x0;
    *(uint8_t*)0x7fff001fff24 = 0x0;
    *(uint8_t*)0x7fff001fff23 = 0x0;
    *(uint8_t*)0x7fff001fff22 = 0x0;
    *(uint8_t*)0x7fff001fff21 = 0x0;
    *(uint128_t*)0x7fff001fff20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fff3f = 0x0;
    *(uint8_t*)0x7fff001fff3e = 0x0;
    *(uint8_t*)0x7fff001fff3d = 0x0;
    *(uint8_t*)0x7fff001fff3c = 0x0;
    *(uint8_t*)0x7fff001fff3b = 0x0;
    *(uint8_t*)0x7fff001fff3a = 0x0;
    *(uint8_t*)0x7fff001fff39 = 0x0;
    *(uint8_t*)0x7fff001fff38 = 0x0;
    *(uint8_t*)0x7fff001fff37 = 0x0;
    *(uint8_t*)0x7fff001fff36 = 0x0;
    *(uint8_t*)0x7fff001fff35 = 0x0;
    *(uint8_t*)0x7fff001fff34 = 0x0;
    *(uint8_t*)0x7fff001fff33 = 0x0;
    *(uint8_t*)0x7fff001fff32 = 0x0;
    *(uint8_t*)0x7fff001fff31 = 0x0;
    *(uint128_t*)0x7fff001fff30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fff4f = 0x0;
    *(uint8_t*)0x7fff001fff4e = 0x0;
    *(uint8_t*)0x7fff001fff4d = 0x0;
    *(uint8_t*)0x7fff001fff4c = 0x0;
    *(uint8_t*)0x7fff001fff4b = 0x0;
    *(uint8_t*)0x7fff001fff4a = 0x0;
    *(uint8_t*)0x7fff001fff49 = 0x0;
    *(uint8_t*)0x7fff001fff48 = 0x0;
    *(uint8_t*)0x7fff001fff47 = 0x0;
    *(uint8_t*)0x7fff001fff46 = 0x0;
    *(uint8_t*)0x7fff001fff45 = 0x0;
    *(uint8_t*)0x7fff001fff44 = 0x0;
    *(uint8_t*)0x7fff001fff43 = 0x0;
    *(uint8_t*)0x7fff001fff42 = 0x0;
    *(uint8_t*)0x7fff001fff41 = 0x0;
    *(uint128_t*)0x7fff001fff40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fff5f = 0x0;
    *(uint8_t*)0x7fff001fff5e = 0x0;
    *(uint8_t*)0x7fff001fff5d = 0x0;
    *(uint8_t*)0x7fff001fff5c = 0x0;
    *(uint8_t*)0x7fff001fff5b = 0x0;
    *(uint8_t*)0x7fff001fff5a = 0x0;
    *(uint8_t*)0x7fff001fff59 = 0x0;
    *(uint8_t*)0x7fff001fff58 = 0x0;
    *(uint8_t*)0x7fff001fff57 = 0x0;
    *(uint8_t*)0x7fff001fff56 = 0x0;
    *(uint8_t*)0x7fff001fff55 = 0x0;
    *(uint8_t*)0x7fff001fff54 = 0x0;
    *(uint8_t*)0x7fff001fff53 = 0x0;
    *(uint8_t*)0x7fff001fff52 = 0x0;
    *(uint8_t*)0x7fff001fff51 = 0x0;
    *(uint128_t*)0x7fff001fff50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fff6f = 0x0;
    *(uint8_t*)0x7fff001fff6e = 0x0;
    *(uint8_t*)0x7fff001fff6d = 0x0;
    *(uint8_t*)0x7fff001fff6c = 0x0;
    *(uint8_t*)0x7fff001fff6b = 0x0;
    *(uint8_t*)0x7fff001fff6a = 0x0;
    *(uint8_t*)0x7fff001fff69 = 0x0;
    *(uint8_t*)0x7fff001fff68 = 0x0;
    *(uint8_t*)0x7fff001fff67 = 0x0;
    *(uint8_t*)0x7fff001fff66 = 0x0;
    *(uint8_t*)0x7fff001fff65 = 0x0;
    *(uint8_t*)0x7fff001fff64 = 0x0;
    *(uint8_t*)0x7fff001fff63 = 0x0;
    *(uint8_t*)0x7fff001fff62 = 0x0;
    *(uint8_t*)0x7fff001fff61 = 0x0;
    *(uint128_t*)0x7fff001fff60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t465;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fff7f = 0x0;
    *(uint8_t*)0x7fff001fff7e = 0x0;
    *(uint8_t*)0x7fff001fff7d = 0x0;
    *(uint8_t*)0x7fff001fff7c = 0x0;
    *(uint8_t*)0x7fff001fff7b = 0x0;
    *(uint8_t*)0x7fff001fff7a = 0x0;
    *(uint8_t*)0x7fff001fff79 = 0x0;
    *(uint8_t*)0x7fff001fff78 = 0x0;
    *(uint8_t*)0x7fff001fff77 = 0x0;
    *(uint8_t*)0x7fff001fff76 = 0x0;
    *(uint8_t*)0x7fff001fff75 = 0x0;
    *(uint8_t*)0x7fff001fff74 = 0x0;
    *(uint8_t*)0x7fff001fff73 = 0x0;
    *(uint8_t*)0x7fff001fff72 = 0x0;
    *(uint8_t*)0x7fff001fff71 = 0x0;
    *(uint128_t*)0x7fff001fff70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fff8f = 0x0;
    *(uint8_t*)0x7fff001fff8e = 0x0;
    *(uint8_t*)0x7fff001fff8d = 0x0;
    *(uint8_t*)0x7fff001fff8c = 0x0;
    *(uint8_t*)0x7fff001fff8b = 0x0;
    *(uint8_t*)0x7fff001fff8a = 0x0;
    *(uint8_t*)0x7fff001fff89 = 0x0;
    *(uint8_t*)0x7fff001fff88 = 0x0;
    *(uint8_t*)0x7fff001fff87 = 0x0;
    *(uint8_t*)0x7fff001fff86 = 0x0;
    *(uint8_t*)0x7fff001fff85 = 0x0;
    *(uint8_t*)0x7fff001fff84 = 0x0;
    *(uint8_t*)0x7fff001fff83 = 0x0;
    *(uint8_t*)0x7fff001fff82 = 0x0;
    *(uint8_t*)0x7fff001fff81 = 0x0;
    *(uint128_t*)0x7fff001fff80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fff9f = 0x0;
    *(uint8_t*)0x7fff001fff9e = 0x0;
    *(uint8_t*)0x7fff001fff9d = 0x0;
    *(uint8_t*)0x7fff001fff9c = 0x0;
    *(uint8_t*)0x7fff001fff9b = 0x0;
    *(uint8_t*)0x7fff001fff9a = 0x0;
    *(uint8_t*)0x7fff001fff99 = 0x0;
    *(uint8_t*)0x7fff001fff98 = 0x0;
    *(uint8_t*)0x7fff001fff97 = 0x0;
    *(uint8_t*)0x7fff001fff96 = 0x0;
    *(uint8_t*)0x7fff001fff95 = 0x0;
    *(uint8_t*)0x7fff001fff94 = 0x0;
    *(uint8_t*)0x7fff001fff93 = 0x0;
    *(uint8_t*)0x7fff001fff92 = 0x0;
    *(uint8_t*)0x7fff001fff91 = 0x0;
    *(uint128_t*)0x7fff001fff90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fffaf = 0x0;
    *(uint8_t*)0x7fff001fffae = 0x0;
    *(uint8_t*)0x7fff001fffad = 0x0;
    *(uint8_t*)0x7fff001fffac = 0x0;
    *(uint8_t*)0x7fff001fffab = 0x0;
    *(uint8_t*)0x7fff001fffaa = 0x0;
    *(uint8_t*)0x7fff001fffa9 = 0x0;
    *(uint8_t*)0x7fff001fffa8 = 0x0;
    *(uint8_t*)0x7fff001fffa7 = 0x0;
    *(uint8_t*)0x7fff001fffa6 = 0x0;
    *(uint8_t*)0x7fff001fffa5 = 0x0;
    *(uint8_t*)0x7fff001fffa4 = 0x0;
    *(uint8_t*)0x7fff001fffa3 = 0x0;
    *(uint8_t*)0x7fff001fffa2 = 0x0;
    *(uint8_t*)0x7fff001fffa1 = 0x0;
    *(uint128_t*)0x7fff001fffa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fffbf = 0x0;
    *(uint8_t*)0x7fff001fffbe = 0x0;
    *(uint8_t*)0x7fff001fffbd = 0x0;
    *(uint8_t*)0x7fff001fffbc = 0x0;
    *(uint8_t*)0x7fff001fffbb = 0x0;
    *(uint8_t*)0x7fff001fffba = 0x0;
    *(uint8_t*)0x7fff001fffb9 = 0x0;
    *(uint8_t*)0x7fff001fffb8 = 0x0;
    *(uint8_t*)0x7fff001fffb7 = 0x0;
    *(uint8_t*)0x7fff001fffb6 = 0x0;
    *(uint8_t*)0x7fff001fffb5 = 0x0;
    *(uint8_t*)0x7fff001fffb4 = 0x0;
    *(uint8_t*)0x7fff001fffb3 = 0x0;
    *(uint8_t*)0x7fff001fffb2 = 0x0;
    *(uint8_t*)0x7fff001fffb1 = 0x0;
    *(uint128_t*)0x7fff001fffb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fffcf = 0x0;
    *(uint8_t*)0x7fff001fffce = 0x0;
    *(uint8_t*)0x7fff001fffcd = 0x0;
    *(uint8_t*)0x7fff001fffcc = 0x0;
    *(uint8_t*)0x7fff001fffcb = 0x0;
    *(uint8_t*)0x7fff001fffca = 0x0;
    *(uint8_t*)0x7fff001fffc9 = 0x0;
    *(uint8_t*)0x7fff001fffc8 = 0x0;
    *(uint8_t*)0x7fff001fffc7 = 0x0;
    *(uint8_t*)0x7fff001fffc6 = 0x0;
    *(uint8_t*)0x7fff001fffc5 = 0x0;
    *(uint8_t*)0x7fff001fffc4 = 0x0;
    *(uint8_t*)0x7fff001fffc3 = 0x0;
    *(uint8_t*)0x7fff001fffc2 = 0x0;
    *(uint8_t*)0x7fff001fffc1 = 0x0;
    *(uint128_t*)0x7fff001fffc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fffdf = 0x0;
    *(uint8_t*)0x7fff001fffde = 0x0;
    *(uint8_t*)0x7fff001fffdd = 0x0;
    *(uint8_t*)0x7fff001fffdc = 0x0;
    *(uint8_t*)0x7fff001fffdb = 0x0;
    *(uint8_t*)0x7fff001fffda = 0x0;
    *(uint8_t*)0x7fff001fffd9 = 0x0;
    *(uint8_t*)0x7fff001fffd8 = 0x0;
    *(uint8_t*)0x7fff001fffd7 = 0x0;
    *(uint8_t*)0x7fff001fffd6 = 0x0;
    *(uint8_t*)0x7fff001fffd5 = 0x0;
    *(uint8_t*)0x7fff001fffd4 = 0x0;
    *(uint8_t*)0x7fff001fffd3 = 0x0;
    *(uint8_t*)0x7fff001fffd2 = 0x0;
    *(uint8_t*)0x7fff001fffd1 = 0x0;
    *(uint128_t*)0x7fff001fffd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fffef = 0x0;
    *(uint8_t*)0x7fff001fffee = 0x0;
    *(uint8_t*)0x7fff001fffed = 0x0;
    *(uint8_t*)0x7fff001fffec = 0x0;
    *(uint8_t*)0x7fff001fffeb = 0x0;
    *(uint8_t*)0x7fff001fffea = 0x0;
    *(uint8_t*)0x7fff001fffe9 = 0x0;
    *(uint8_t*)0x7fff001fffe8 = 0x0;
    *(uint8_t*)0x7fff001fffe7 = 0x0;
    *(uint8_t*)0x7fff001fffe6 = 0x0;
    *(uint8_t*)0x7fff001fffe5 = 0x0;
    *(uint8_t*)0x7fff001fffe4 = 0x0;
    *(uint8_t*)0x7fff001fffe3 = 0x0;
    *(uint8_t*)0x7fff001fffe2 = 0x0;
    *(uint8_t*)0x7fff001fffe1 = 0x0;
    *(uint128_t*)0x7fff001fffe0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t466;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fffff = 0x0;
    *(uint8_t*)0x7fff001ffffe = 0x0;
    *(uint8_t*)0x7fff001ffffd = 0x0;
    *(uint8_t*)0x7fff001ffffc = 0x0;
    *(uint8_t*)0x7fff001ffffb = 0x0;
    *(uint8_t*)0x7fff001ffffa = 0x0;
    *(uint8_t*)0x7fff001ffff9 = 0x0;
    *(uint8_t*)0x7fff001ffff8 = 0x0;
    *(uint8_t*)0x7fff001ffff7 = 0x0;
    *(uint8_t*)0x7fff001ffff6 = 0x0;
    *(uint8_t*)0x7fff001ffff5 = 0x0;
    *(uint8_t*)0x7fff001ffff4 = 0x0;
    *(uint8_t*)0x7fff001ffff3 = 0x0;
    *(uint8_t*)0x7fff001ffff2 = 0x0;
    *(uint8_t*)0x7fff001ffff1 = 0x0;
    *(uint128_t*)0x7fff001ffff0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020000f = 0x0;
    *(uint8_t*)0x7fff0020000e = 0x0;
    *(uint8_t*)0x7fff0020000d = 0x0;
    *(uint8_t*)0x7fff0020000c = 0x0;
    *(uint8_t*)0x7fff0020000b = 0x0;
    *(uint8_t*)0x7fff0020000a = 0x0;
    *(uint8_t*)0x7fff00200009 = 0x0;
    *(uint8_t*)0x7fff00200008 = 0x0;
    *(uint8_t*)0x7fff00200007 = 0x0;
    *(uint8_t*)0x7fff00200006 = 0x0;
    *(uint8_t*)0x7fff00200005 = 0x0;
    *(uint8_t*)0x7fff00200004 = 0x0;
    *(uint8_t*)0x7fff00200003 = 0x0;
    *(uint8_t*)0x7fff00200002 = 0x0;
    *(uint8_t*)0x7fff00200001 = 0x0;
    *(uint128_t*)0x7fff00200000 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020001f = 0x0;
    *(uint8_t*)0x7fff0020001e = 0x0;
    *(uint8_t*)0x7fff0020001d = 0x0;
    *(uint8_t*)0x7fff0020001c = 0x0;
    *(uint8_t*)0x7fff0020001b = 0x0;
    *(uint8_t*)0x7fff0020001a = 0x0;
    *(uint8_t*)0x7fff00200019 = 0x0;
    *(uint8_t*)0x7fff00200018 = 0x0;
    *(uint8_t*)0x7fff00200017 = 0x0;
    *(uint8_t*)0x7fff00200016 = 0x0;
    *(uint8_t*)0x7fff00200015 = 0x0;
    *(uint8_t*)0x7fff00200014 = 0x0;
    *(uint8_t*)0x7fff00200013 = 0x0;
    *(uint8_t*)0x7fff00200012 = 0x0;
    *(uint8_t*)0x7fff00200011 = 0x0;
    *(uint128_t*)0x7fff00200010 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020002f = 0x0;
    *(uint8_t*)0x7fff0020002e = 0x0;
    *(uint8_t*)0x7fff0020002d = 0x0;
    *(uint8_t*)0x7fff0020002c = 0x0;
    *(uint8_t*)0x7fff0020002b = 0x0;
    *(uint8_t*)0x7fff0020002a = 0x0;
    *(uint8_t*)0x7fff00200029 = 0x0;
    *(uint8_t*)0x7fff00200028 = 0x0;
    *(uint8_t*)0x7fff00200027 = 0x0;
    *(uint8_t*)0x7fff00200026 = 0x0;
    *(uint8_t*)0x7fff00200025 = 0x0;
    *(uint8_t*)0x7fff00200024 = 0x0;
    *(uint8_t*)0x7fff00200023 = 0x0;
    *(uint8_t*)0x7fff00200022 = 0x0;
    *(uint8_t*)0x7fff00200021 = 0x0;
    *(uint128_t*)0x7fff00200020 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020003f = 0x0;
    *(uint8_t*)0x7fff0020003e = 0x0;
    *(uint8_t*)0x7fff0020003d = 0x0;
    *(uint8_t*)0x7fff0020003c = 0x0;
    *(uint8_t*)0x7fff0020003b = 0x0;
    *(uint8_t*)0x7fff0020003a = 0x0;
    *(uint8_t*)0x7fff00200039 = 0x0;
    *(uint8_t*)0x7fff00200038 = 0x0;
    *(uint8_t*)0x7fff00200037 = 0x0;
    *(uint8_t*)0x7fff00200036 = 0x0;
    *(uint8_t*)0x7fff00200035 = 0x0;
    *(uint8_t*)0x7fff00200034 = 0x0;
    *(uint8_t*)0x7fff00200033 = 0x0;
    *(uint8_t*)0x7fff00200032 = 0x0;
    *(uint8_t*)0x7fff00200031 = 0x0;
    *(uint128_t*)0x7fff00200030 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020004f = 0x0;
    *(uint8_t*)0x7fff0020004e = 0x0;
    *(uint8_t*)0x7fff0020004d = 0x0;
    *(uint8_t*)0x7fff0020004c = 0x0;
    *(uint8_t*)0x7fff0020004b = 0x0;
    *(uint8_t*)0x7fff0020004a = 0x0;
    *(uint8_t*)0x7fff00200049 = 0x0;
    *(uint8_t*)0x7fff00200048 = 0x0;
    *(uint8_t*)0x7fff00200047 = 0x0;
    *(uint8_t*)0x7fff00200046 = 0x0;
    *(uint8_t*)0x7fff00200045 = 0x0;
    *(uint8_t*)0x7fff00200044 = 0x0;
    *(uint8_t*)0x7fff00200043 = 0x0;
    *(uint8_t*)0x7fff00200042 = 0x0;
    *(uint8_t*)0x7fff00200041 = 0x0;
    *(uint128_t*)0x7fff00200040 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020005f = 0x0;
    *(uint8_t*)0x7fff0020005e = 0x0;
    *(uint8_t*)0x7fff0020005d = 0x0;
    *(uint8_t*)0x7fff0020005c = 0x0;
    *(uint8_t*)0x7fff0020005b = 0x0;
    *(uint8_t*)0x7fff0020005a = 0x0;
    *(uint8_t*)0x7fff00200059 = 0x0;
    *(uint8_t*)0x7fff00200058 = 0x0;
    *(uint8_t*)0x7fff00200057 = 0x0;
    *(uint8_t*)0x7fff00200056 = 0x0;
    *(uint8_t*)0x7fff00200055 = 0x0;
    *(uint8_t*)0x7fff00200054 = 0x0;
    *(uint8_t*)0x7fff00200053 = 0x0;
    *(uint8_t*)0x7fff00200052 = 0x0;
    *(uint8_t*)0x7fff00200051 = 0x0;
    *(uint128_t*)0x7fff00200050 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020006f = 0x0;
    *(uint8_t*)0x7fff0020006e = 0x0;
    *(uint8_t*)0x7fff0020006d = 0x0;
    *(uint8_t*)0x7fff0020006c = 0x0;
    *(uint8_t*)0x7fff0020006b = 0x0;
    *(uint8_t*)0x7fff0020006a = 0x0;
    *(uint8_t*)0x7fff00200069 = 0x0;
    *(uint8_t*)0x7fff00200068 = 0x0;
    *(uint8_t*)0x7fff00200067 = 0x0;
    *(uint8_t*)0x7fff00200066 = 0x0;
    *(uint8_t*)0x7fff00200065 = 0x0;
    *(uint8_t*)0x7fff00200064 = 0x0;
    *(uint8_t*)0x7fff00200063 = 0x0;
    *(uint8_t*)0x7fff00200062 = 0x0;
    *(uint8_t*)0x7fff00200061 = 0x0;
    *(uint128_t*)0x7fff00200060 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t467;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020007f = 0x0;
    *(uint8_t*)0x7fff0020007e = 0x0;
    *(uint8_t*)0x7fff0020007d = 0x0;
    *(uint8_t*)0x7fff0020007c = 0x0;
    *(uint8_t*)0x7fff0020007b = 0x0;
    *(uint8_t*)0x7fff0020007a = 0x0;
    *(uint8_t*)0x7fff00200079 = 0x0;
    *(uint8_t*)0x7fff00200078 = 0x0;
    *(uint8_t*)0x7fff00200077 = 0x0;
    *(uint8_t*)0x7fff00200076 = 0x0;
    *(uint8_t*)0x7fff00200075 = 0x0;
    *(uint8_t*)0x7fff00200074 = 0x0;
    *(uint8_t*)0x7fff00200073 = 0x0;
    *(uint8_t*)0x7fff00200072 = 0x0;
    *(uint8_t*)0x7fff00200071 = 0x0;
    *(uint128_t*)0x7fff00200070 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020008f = 0x0;
    *(uint8_t*)0x7fff0020008e = 0x0;
    *(uint8_t*)0x7fff0020008d = 0x0;
    *(uint8_t*)0x7fff0020008c = 0x0;
    *(uint8_t*)0x7fff0020008b = 0x0;
    *(uint8_t*)0x7fff0020008a = 0x0;
    *(uint8_t*)0x7fff00200089 = 0x0;
    *(uint8_t*)0x7fff00200088 = 0x0;
    *(uint8_t*)0x7fff00200087 = 0x0;
    *(uint8_t*)0x7fff00200086 = 0x0;
    *(uint8_t*)0x7fff00200085 = 0x0;
    *(uint8_t*)0x7fff00200084 = 0x0;
    *(uint8_t*)0x7fff00200083 = 0x0;
    *(uint8_t*)0x7fff00200082 = 0x0;
    *(uint8_t*)0x7fff00200081 = 0x0;
    *(uint128_t*)0x7fff00200080 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020009f = 0x0;
    *(uint8_t*)0x7fff0020009e = 0x0;
    *(uint8_t*)0x7fff0020009d = 0x0;
    *(uint8_t*)0x7fff0020009c = 0x0;
    *(uint8_t*)0x7fff0020009b = 0x0;
    *(uint8_t*)0x7fff0020009a = 0x0;
    *(uint8_t*)0x7fff00200099 = 0x0;
    *(uint8_t*)0x7fff00200098 = 0x0;
    *(uint8_t*)0x7fff00200097 = 0x0;
    *(uint8_t*)0x7fff00200096 = 0x0;
    *(uint8_t*)0x7fff00200095 = 0x0;
    *(uint8_t*)0x7fff00200094 = 0x0;
    *(uint8_t*)0x7fff00200093 = 0x0;
    *(uint8_t*)0x7fff00200092 = 0x0;
    *(uint8_t*)0x7fff00200091 = 0x0;
    *(uint128_t*)0x7fff00200090 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002000af = 0x0;
    *(uint8_t*)0x7fff002000ae = 0x0;
    *(uint8_t*)0x7fff002000ad = 0x0;
    *(uint8_t*)0x7fff002000ac = 0x0;
    *(uint8_t*)0x7fff002000ab = 0x0;
    *(uint8_t*)0x7fff002000aa = 0x0;
    *(uint8_t*)0x7fff002000a9 = 0x0;
    *(uint8_t*)0x7fff002000a8 = 0x0;
    *(uint8_t*)0x7fff002000a7 = 0x0;
    *(uint8_t*)0x7fff002000a6 = 0x0;
    *(uint8_t*)0x7fff002000a5 = 0x0;
    *(uint8_t*)0x7fff002000a4 = 0x0;
    *(uint8_t*)0x7fff002000a3 = 0x0;
    *(uint8_t*)0x7fff002000a2 = 0x0;
    *(uint8_t*)0x7fff002000a1 = 0x0;
    *(uint128_t*)0x7fff002000a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002000bf = 0x0;
    *(uint8_t*)0x7fff002000be = 0x0;
    *(uint8_t*)0x7fff002000bd = 0x0;
    *(uint8_t*)0x7fff002000bc = 0x0;
    *(uint8_t*)0x7fff002000bb = 0x0;
    *(uint8_t*)0x7fff002000ba = 0x0;
    *(uint8_t*)0x7fff002000b9 = 0x0;
    *(uint8_t*)0x7fff002000b8 = 0x0;
    *(uint8_t*)0x7fff002000b7 = 0x0;
    *(uint8_t*)0x7fff002000b6 = 0x0;
    *(uint8_t*)0x7fff002000b5 = 0x0;
    *(uint8_t*)0x7fff002000b4 = 0x0;
    *(uint8_t*)0x7fff002000b3 = 0x0;
    *(uint8_t*)0x7fff002000b2 = 0x0;
    *(uint8_t*)0x7fff002000b1 = 0x0;
    *(uint128_t*)0x7fff002000b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002000cf = 0x0;
    *(uint8_t*)0x7fff002000ce = 0x0;
    *(uint8_t*)0x7fff002000cd = 0x0;
    *(uint8_t*)0x7fff002000cc = 0x0;
    *(uint8_t*)0x7fff002000cb = 0x0;
    *(uint8_t*)0x7fff002000ca = 0x0;
    *(uint8_t*)0x7fff002000c9 = 0x0;
    *(uint8_t*)0x7fff002000c8 = 0x0;
    *(uint8_t*)0x7fff002000c7 = 0x0;
    *(uint8_t*)0x7fff002000c6 = 0x0;
    *(uint8_t*)0x7fff002000c5 = 0x0;
    *(uint8_t*)0x7fff002000c4 = 0x0;
    *(uint8_t*)0x7fff002000c3 = 0x0;
    *(uint8_t*)0x7fff002000c2 = 0x0;
    *(uint8_t*)0x7fff002000c1 = 0x0;
    *(uint128_t*)0x7fff002000c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002000df = 0x0;
    *(uint8_t*)0x7fff002000de = 0x0;
    *(uint8_t*)0x7fff002000dd = 0x0;
    *(uint8_t*)0x7fff002000dc = 0x0;
    *(uint8_t*)0x7fff002000db = 0x0;
    *(uint8_t*)0x7fff002000da = 0x0;
    *(uint8_t*)0x7fff002000d9 = 0x0;
    *(uint8_t*)0x7fff002000d8 = 0x0;
    *(uint8_t*)0x7fff002000d7 = 0x0;
    *(uint8_t*)0x7fff002000d6 = 0x0;
    *(uint8_t*)0x7fff002000d5 = 0x0;
    *(uint8_t*)0x7fff002000d4 = 0x0;
    *(uint8_t*)0x7fff002000d3 = 0x0;
    *(uint8_t*)0x7fff002000d2 = 0x0;
    *(uint8_t*)0x7fff002000d1 = 0x0;
    *(uint128_t*)0x7fff002000d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002000ef = 0x0;
    *(uint8_t*)0x7fff002000ee = 0x0;
    *(uint8_t*)0x7fff002000ed = 0x0;
    *(uint8_t*)0x7fff002000ec = 0x0;
    *(uint8_t*)0x7fff002000eb = 0x0;
    *(uint8_t*)0x7fff002000ea = 0x0;
    *(uint8_t*)0x7fff002000e9 = 0x0;
    *(uint8_t*)0x7fff002000e8 = 0x0;
    *(uint8_t*)0x7fff002000e7 = 0x0;
    *(uint8_t*)0x7fff002000e6 = 0x0;
    *(uint8_t*)0x7fff002000e5 = 0x0;
    *(uint8_t*)0x7fff002000e4 = 0x0;
    *(uint8_t*)0x7fff002000e3 = 0x0;
    *(uint8_t*)0x7fff002000e2 = 0x0;
    *(uint8_t*)0x7fff002000e1 = 0x0;
    *(uint128_t*)0x7fff002000e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t468;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002000ff = 0x0;
    *(uint8_t*)0x7fff002000fe = 0x0;
    *(uint8_t*)0x7fff002000fd = 0x0;
    *(uint8_t*)0x7fff002000fc = 0x0;
    *(uint8_t*)0x7fff002000fb = 0x0;
    *(uint8_t*)0x7fff002000fa = 0x0;
    *(uint8_t*)0x7fff002000f9 = 0x0;
    *(uint8_t*)0x7fff002000f8 = 0x0;
    *(uint8_t*)0x7fff002000f7 = 0x0;
    *(uint8_t*)0x7fff002000f6 = 0x0;
    *(uint8_t*)0x7fff002000f5 = 0x0;
    *(uint8_t*)0x7fff002000f4 = 0x0;
    *(uint8_t*)0x7fff002000f3 = 0x0;
    *(uint8_t*)0x7fff002000f2 = 0x0;
    *(uint8_t*)0x7fff002000f1 = 0x0;
    *(uint128_t*)0x7fff002000f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020010f = 0x0;
    *(uint8_t*)0x7fff0020010e = 0x0;
    *(uint8_t*)0x7fff0020010d = 0x0;
    *(uint8_t*)0x7fff0020010c = 0x0;
    *(uint8_t*)0x7fff0020010b = 0x0;
    *(uint8_t*)0x7fff0020010a = 0x0;
    *(uint8_t*)0x7fff00200109 = 0x0;
    *(uint8_t*)0x7fff00200108 = 0x0;
    *(uint8_t*)0x7fff00200107 = 0x0;
    *(uint8_t*)0x7fff00200106 = 0x0;
    *(uint8_t*)0x7fff00200105 = 0x0;
    *(uint8_t*)0x7fff00200104 = 0x0;
    *(uint8_t*)0x7fff00200103 = 0x0;
    *(uint8_t*)0x7fff00200102 = 0x0;
    *(uint8_t*)0x7fff00200101 = 0x0;
    *(uint128_t*)0x7fff00200100 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020011f = 0x0;
    *(uint8_t*)0x7fff0020011e = 0x0;
    *(uint8_t*)0x7fff0020011d = 0x0;
    *(uint8_t*)0x7fff0020011c = 0x0;
    *(uint8_t*)0x7fff0020011b = 0x0;
    *(uint8_t*)0x7fff0020011a = 0x0;
    *(uint8_t*)0x7fff00200119 = 0x0;
    *(uint8_t*)0x7fff00200118 = 0x0;
    *(uint8_t*)0x7fff00200117 = 0x0;
    *(uint8_t*)0x7fff00200116 = 0x0;
    *(uint8_t*)0x7fff00200115 = 0x0;
    *(uint8_t*)0x7fff00200114 = 0x0;
    *(uint8_t*)0x7fff00200113 = 0x0;
    *(uint8_t*)0x7fff00200112 = 0x0;
    *(uint8_t*)0x7fff00200111 = 0x0;
    *(uint128_t*)0x7fff00200110 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020012f = 0x0;
    *(uint8_t*)0x7fff0020012e = 0x0;
    *(uint8_t*)0x7fff0020012d = 0x0;
    *(uint8_t*)0x7fff0020012c = 0x0;
    *(uint8_t*)0x7fff0020012b = 0x0;
    *(uint8_t*)0x7fff0020012a = 0x0;
    *(uint8_t*)0x7fff00200129 = 0x0;
    *(uint8_t*)0x7fff00200128 = 0x0;
    *(uint8_t*)0x7fff00200127 = 0x0;
    *(uint8_t*)0x7fff00200126 = 0x0;
    *(uint8_t*)0x7fff00200125 = 0x0;
    *(uint8_t*)0x7fff00200124 = 0x0;
    *(uint8_t*)0x7fff00200123 = 0x0;
    *(uint8_t*)0x7fff00200122 = 0x0;
    *(uint8_t*)0x7fff00200121 = 0x0;
    *(uint128_t*)0x7fff00200120 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020013f = 0x0;
    *(uint8_t*)0x7fff0020013e = 0x0;
    *(uint8_t*)0x7fff0020013d = 0x0;
    *(uint8_t*)0x7fff0020013c = 0x0;
    *(uint8_t*)0x7fff0020013b = 0x0;
    *(uint8_t*)0x7fff0020013a = 0x0;
    *(uint8_t*)0x7fff00200139 = 0x0;
    *(uint8_t*)0x7fff00200138 = 0x0;
    *(uint8_t*)0x7fff00200137 = 0x0;
    *(uint8_t*)0x7fff00200136 = 0x0;
    *(uint8_t*)0x7fff00200135 = 0x0;
    *(uint8_t*)0x7fff00200134 = 0x0;
    *(uint8_t*)0x7fff00200133 = 0x0;
    *(uint8_t*)0x7fff00200132 = 0x0;
    *(uint8_t*)0x7fff00200131 = 0x0;
    *(uint128_t*)0x7fff00200130 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020014f = 0x0;
    *(uint8_t*)0x7fff0020014e = 0x0;
    *(uint8_t*)0x7fff0020014d = 0x0;
    *(uint8_t*)0x7fff0020014c = 0x0;
    *(uint8_t*)0x7fff0020014b = 0x0;
    *(uint8_t*)0x7fff0020014a = 0x0;
    *(uint8_t*)0x7fff00200149 = 0x0;
    *(uint8_t*)0x7fff00200148 = 0x0;
    *(uint8_t*)0x7fff00200147 = 0x0;
    *(uint8_t*)0x7fff00200146 = 0x0;
    *(uint8_t*)0x7fff00200145 = 0x0;
    *(uint8_t*)0x7fff00200144 = 0x0;
    *(uint8_t*)0x7fff00200143 = 0x0;
    *(uint8_t*)0x7fff00200142 = 0x0;
    *(uint8_t*)0x7fff00200141 = 0x0;
    *(uint128_t*)0x7fff00200140 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020015f = 0x0;
    *(uint8_t*)0x7fff0020015e = 0x0;
    *(uint8_t*)0x7fff0020015d = 0x0;
    *(uint8_t*)0x7fff0020015c = 0x0;
    *(uint8_t*)0x7fff0020015b = 0x0;
    *(uint8_t*)0x7fff0020015a = 0x0;
    *(uint8_t*)0x7fff00200159 = 0x0;
    *(uint8_t*)0x7fff00200158 = 0x0;
    *(uint8_t*)0x7fff00200157 = 0x0;
    *(uint8_t*)0x7fff00200156 = 0x0;
    *(uint8_t*)0x7fff00200155 = 0x0;
    *(uint8_t*)0x7fff00200154 = 0x0;
    *(uint8_t*)0x7fff00200153 = 0x0;
    *(uint8_t*)0x7fff00200152 = 0x0;
    *(uint8_t*)0x7fff00200151 = 0x0;
    *(uint128_t*)0x7fff00200150 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020016f = 0x0;
    *(uint8_t*)0x7fff0020016e = 0x0;
    *(uint8_t*)0x7fff0020016d = 0x0;
    *(uint8_t*)0x7fff0020016c = 0x0;
    *(uint8_t*)0x7fff0020016b = 0x0;
    *(uint8_t*)0x7fff0020016a = 0x0;
    *(uint8_t*)0x7fff00200169 = 0x0;
    *(uint8_t*)0x7fff00200168 = 0x0;
    *(uint8_t*)0x7fff00200167 = 0x0;
    *(uint8_t*)0x7fff00200166 = 0x0;
    *(uint8_t*)0x7fff00200165 = 0x0;
    *(uint8_t*)0x7fff00200164 = 0x0;
    *(uint8_t*)0x7fff00200163 = 0x0;
    *(uint8_t*)0x7fff00200162 = 0x0;
    *(uint8_t*)0x7fff00200161 = 0x0;
    *(uint128_t*)0x7fff00200160 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t469;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020017f = 0x0;
    *(uint8_t*)0x7fff0020017e = 0x0;
    *(uint8_t*)0x7fff0020017d = 0x0;
    *(uint8_t*)0x7fff0020017c = 0x0;
    *(uint8_t*)0x7fff0020017b = 0x0;
    *(uint8_t*)0x7fff0020017a = 0x0;
    *(uint8_t*)0x7fff00200179 = 0x0;
    *(uint8_t*)0x7fff00200178 = 0x0;
    *(uint8_t*)0x7fff00200177 = 0x0;
    *(uint8_t*)0x7fff00200176 = 0x0;
    *(uint8_t*)0x7fff00200175 = 0x0;
    *(uint8_t*)0x7fff00200174 = 0x0;
    *(uint8_t*)0x7fff00200173 = 0x0;
    *(uint8_t*)0x7fff00200172 = 0x0;
    *(uint8_t*)0x7fff00200171 = 0x0;
    *(uint128_t*)0x7fff00200170 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020018f = 0x0;
    *(uint8_t*)0x7fff0020018e = 0x0;
    *(uint8_t*)0x7fff0020018d = 0x0;
    *(uint8_t*)0x7fff0020018c = 0x0;
    *(uint8_t*)0x7fff0020018b = 0x0;
    *(uint8_t*)0x7fff0020018a = 0x0;
    *(uint8_t*)0x7fff00200189 = 0x0;
    *(uint8_t*)0x7fff00200188 = 0x0;
    *(uint8_t*)0x7fff00200187 = 0x0;
    *(uint8_t*)0x7fff00200186 = 0x0;
    *(uint8_t*)0x7fff00200185 = 0x0;
    *(uint8_t*)0x7fff00200184 = 0x0;
    *(uint8_t*)0x7fff00200183 = 0x0;
    *(uint8_t*)0x7fff00200182 = 0x0;
    *(uint8_t*)0x7fff00200181 = 0x0;
    *(uint128_t*)0x7fff00200180 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020019f = 0x0;
    *(uint8_t*)0x7fff0020019e = 0x0;
    *(uint8_t*)0x7fff0020019d = 0x0;
    *(uint8_t*)0x7fff0020019c = 0x0;
    *(uint8_t*)0x7fff0020019b = 0x0;
    *(uint8_t*)0x7fff0020019a = 0x0;
    *(uint8_t*)0x7fff00200199 = 0x0;
    *(uint8_t*)0x7fff00200198 = 0x0;
    *(uint8_t*)0x7fff00200197 = 0x0;
    *(uint8_t*)0x7fff00200196 = 0x0;
    *(uint8_t*)0x7fff00200195 = 0x0;
    *(uint8_t*)0x7fff00200194 = 0x0;
    *(uint8_t*)0x7fff00200193 = 0x0;
    *(uint8_t*)0x7fff00200192 = 0x0;
    *(uint8_t*)0x7fff00200191 = 0x0;
    *(uint128_t*)0x7fff00200190 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002001af = 0x0;
    *(uint8_t*)0x7fff002001ae = 0x0;
    *(uint8_t*)0x7fff002001ad = 0x0;
    *(uint8_t*)0x7fff002001ac = 0x0;
    *(uint8_t*)0x7fff002001ab = 0x0;
    *(uint8_t*)0x7fff002001aa = 0x0;
    *(uint8_t*)0x7fff002001a9 = 0x0;
    *(uint8_t*)0x7fff002001a8 = 0x0;
    *(uint8_t*)0x7fff002001a7 = 0x0;
    *(uint8_t*)0x7fff002001a6 = 0x0;
    *(uint8_t*)0x7fff002001a5 = 0x0;
    *(uint8_t*)0x7fff002001a4 = 0x0;
    *(uint8_t*)0x7fff002001a3 = 0x0;
    *(uint8_t*)0x7fff002001a2 = 0x0;
    *(uint8_t*)0x7fff002001a1 = 0x0;
    *(uint128_t*)0x7fff002001a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002001bf = 0x0;
    *(uint8_t*)0x7fff002001be = 0x0;
    *(uint8_t*)0x7fff002001bd = 0x0;
    *(uint8_t*)0x7fff002001bc = 0x0;
    *(uint8_t*)0x7fff002001bb = 0x0;
    *(uint8_t*)0x7fff002001ba = 0x0;
    *(uint8_t*)0x7fff002001b9 = 0x0;
    *(uint8_t*)0x7fff002001b8 = 0x0;
    *(uint8_t*)0x7fff002001b7 = 0x0;
    *(uint8_t*)0x7fff002001b6 = 0x0;
    *(uint8_t*)0x7fff002001b5 = 0x0;
    *(uint8_t*)0x7fff002001b4 = 0x0;
    *(uint8_t*)0x7fff002001b3 = 0x0;
    *(uint8_t*)0x7fff002001b2 = 0x0;
    *(uint8_t*)0x7fff002001b1 = 0x0;
    *(uint128_t*)0x7fff002001b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002001cf = 0x0;
    *(uint8_t*)0x7fff002001ce = 0x0;
    *(uint8_t*)0x7fff002001cd = 0x0;
    *(uint8_t*)0x7fff002001cc = 0x0;
    *(uint8_t*)0x7fff002001cb = 0x0;
    *(uint8_t*)0x7fff002001ca = 0x0;
    *(uint8_t*)0x7fff002001c9 = 0x0;
    *(uint8_t*)0x7fff002001c8 = 0x0;
    *(uint8_t*)0x7fff002001c7 = 0x0;
    *(uint8_t*)0x7fff002001c6 = 0x0;
    *(uint8_t*)0x7fff002001c5 = 0x0;
    *(uint8_t*)0x7fff002001c4 = 0x0;
    *(uint8_t*)0x7fff002001c3 = 0x0;
    *(uint8_t*)0x7fff002001c2 = 0x0;
    *(uint8_t*)0x7fff002001c1 = 0x0;
    *(uint128_t*)0x7fff002001c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002001df = 0x0;
    *(uint8_t*)0x7fff002001de = 0x0;
    *(uint8_t*)0x7fff002001dd = 0x0;
    *(uint8_t*)0x7fff002001dc = 0x0;
    *(uint8_t*)0x7fff002001db = 0x0;
    *(uint8_t*)0x7fff002001da = 0x0;
    *(uint8_t*)0x7fff002001d9 = 0x0;
    *(uint8_t*)0x7fff002001d8 = 0x0;
    *(uint8_t*)0x7fff002001d7 = 0x0;
    *(uint8_t*)0x7fff002001d6 = 0x0;
    *(uint8_t*)0x7fff002001d5 = 0x0;
    *(uint8_t*)0x7fff002001d4 = 0x0;
    *(uint8_t*)0x7fff002001d3 = 0x0;
    *(uint8_t*)0x7fff002001d2 = 0x0;
    *(uint8_t*)0x7fff002001d1 = 0x0;
    *(uint128_t*)0x7fff002001d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002001ef = 0x0;
    *(uint8_t*)0x7fff002001ee = 0x0;
    *(uint8_t*)0x7fff002001ed = 0x0;
    *(uint8_t*)0x7fff002001ec = 0x0;
    *(uint8_t*)0x7fff002001eb = 0x0;
    *(uint8_t*)0x7fff002001ea = 0x0;
    *(uint8_t*)0x7fff002001e9 = 0x0;
    *(uint8_t*)0x7fff002001e8 = 0x0;
    *(uint8_t*)0x7fff002001e7 = 0x0;
    *(uint8_t*)0x7fff002001e6 = 0x0;
    *(uint8_t*)0x7fff002001e5 = 0x0;
    *(uint8_t*)0x7fff002001e4 = 0x0;
    *(uint8_t*)0x7fff002001e3 = 0x0;
    *(uint8_t*)0x7fff002001e2 = 0x0;
    *(uint8_t*)0x7fff002001e1 = 0x0;
    *(uint128_t*)0x7fff002001e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t470;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002001ff = 0x0;
    *(uint8_t*)0x7fff002001fe = 0x0;
    *(uint8_t*)0x7fff002001fd = 0x0;
    *(uint8_t*)0x7fff002001fc = 0x0;
    *(uint8_t*)0x7fff002001fb = 0x0;
    *(uint8_t*)0x7fff002001fa = 0x0;
    *(uint8_t*)0x7fff002001f9 = 0x0;
    *(uint8_t*)0x7fff002001f8 = 0x0;
    *(uint8_t*)0x7fff002001f7 = 0x0;
    *(uint8_t*)0x7fff002001f6 = 0x0;
    *(uint8_t*)0x7fff002001f5 = 0x0;
    *(uint8_t*)0x7fff002001f4 = 0x0;
    *(uint8_t*)0x7fff002001f3 = 0x0;
    *(uint8_t*)0x7fff002001f2 = 0x0;
    *(uint8_t*)0x7fff002001f1 = 0x0;
    *(uint128_t*)0x7fff002001f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020020f = 0x0;
    *(uint8_t*)0x7fff0020020e = 0x0;
    *(uint8_t*)0x7fff0020020d = 0x0;
    *(uint8_t*)0x7fff0020020c = 0x0;
    *(uint8_t*)0x7fff0020020b = 0x0;
    *(uint8_t*)0x7fff0020020a = 0x0;
    *(uint8_t*)0x7fff00200209 = 0x0;
    *(uint8_t*)0x7fff00200208 = 0x0;
    *(uint8_t*)0x7fff00200207 = 0x0;
    *(uint8_t*)0x7fff00200206 = 0x0;
    *(uint8_t*)0x7fff00200205 = 0x0;
    *(uint8_t*)0x7fff00200204 = 0x0;
    *(uint8_t*)0x7fff00200203 = 0x0;
    *(uint8_t*)0x7fff00200202 = 0x0;
    *(uint8_t*)0x7fff00200201 = 0x0;
    *(uint128_t*)0x7fff00200200 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020021f = 0x0;
    *(uint8_t*)0x7fff0020021e = 0x0;
    *(uint8_t*)0x7fff0020021d = 0x0;
    *(uint8_t*)0x7fff0020021c = 0x0;
    *(uint8_t*)0x7fff0020021b = 0x0;
    *(uint8_t*)0x7fff0020021a = 0x0;
    *(uint8_t*)0x7fff00200219 = 0x0;
    *(uint8_t*)0x7fff00200218 = 0x0;
    *(uint8_t*)0x7fff00200217 = 0x0;
    *(uint8_t*)0x7fff00200216 = 0x0;
    *(uint8_t*)0x7fff00200215 = 0x0;
    *(uint8_t*)0x7fff00200214 = 0x0;
    *(uint8_t*)0x7fff00200213 = 0x0;
    *(uint8_t*)0x7fff00200212 = 0x0;
    *(uint8_t*)0x7fff00200211 = 0x0;
    *(uint128_t*)0x7fff00200210 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020022f = 0x0;
    *(uint8_t*)0x7fff0020022e = 0x0;
    *(uint8_t*)0x7fff0020022d = 0x0;
    *(uint8_t*)0x7fff0020022c = 0x0;
    *(uint8_t*)0x7fff0020022b = 0x0;
    *(uint8_t*)0x7fff0020022a = 0x0;
    *(uint8_t*)0x7fff00200229 = 0x0;
    *(uint8_t*)0x7fff00200228 = 0x0;
    *(uint8_t*)0x7fff00200227 = 0x0;
    *(uint8_t*)0x7fff00200226 = 0x0;
    *(uint8_t*)0x7fff00200225 = 0x0;
    *(uint8_t*)0x7fff00200224 = 0x0;
    *(uint8_t*)0x7fff00200223 = 0x0;
    *(uint8_t*)0x7fff00200222 = 0x0;
    *(uint8_t*)0x7fff00200221 = 0x0;
    *(uint128_t*)0x7fff00200220 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020023f = 0x0;
    *(uint8_t*)0x7fff0020023e = 0x0;
    *(uint8_t*)0x7fff0020023d = 0x0;
    *(uint8_t*)0x7fff0020023c = 0x0;
    *(uint8_t*)0x7fff0020023b = 0x0;
    *(uint8_t*)0x7fff0020023a = 0x0;
    *(uint8_t*)0x7fff00200239 = 0x0;
    *(uint8_t*)0x7fff00200238 = 0x0;
    *(uint8_t*)0x7fff00200237 = 0x0;
    *(uint8_t*)0x7fff00200236 = 0x0;
    *(uint8_t*)0x7fff00200235 = 0x0;
    *(uint8_t*)0x7fff00200234 = 0x0;
    *(uint8_t*)0x7fff00200233 = 0x0;
    *(uint8_t*)0x7fff00200232 = 0x0;
    *(uint8_t*)0x7fff00200231 = 0x0;
    *(uint128_t*)0x7fff00200230 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020024f = 0x0;
    *(uint8_t*)0x7fff0020024e = 0x0;
    *(uint8_t*)0x7fff0020024d = 0x0;
    *(uint8_t*)0x7fff0020024c = 0x0;
    *(uint8_t*)0x7fff0020024b = 0x0;
    *(uint8_t*)0x7fff0020024a = 0x0;
    *(uint8_t*)0x7fff00200249 = 0x0;
    *(uint8_t*)0x7fff00200248 = 0x0;
    *(uint8_t*)0x7fff00200247 = 0x0;
    *(uint8_t*)0x7fff00200246 = 0x0;
    *(uint8_t*)0x7fff00200245 = 0x0;
    *(uint8_t*)0x7fff00200244 = 0x0;
    *(uint8_t*)0x7fff00200243 = 0x0;
    *(uint8_t*)0x7fff00200242 = 0x0;
    *(uint8_t*)0x7fff00200241 = 0x0;
    *(uint128_t*)0x7fff00200240 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020025f = 0x0;
    *(uint8_t*)0x7fff0020025e = 0x0;
    *(uint8_t*)0x7fff0020025d = 0x0;
    *(uint8_t*)0x7fff0020025c = 0x0;
    *(uint8_t*)0x7fff0020025b = 0x0;
    *(uint8_t*)0x7fff0020025a = 0x0;
    *(uint8_t*)0x7fff00200259 = 0x0;
    *(uint8_t*)0x7fff00200258 = 0x0;
    *(uint8_t*)0x7fff00200257 = 0x0;
    *(uint8_t*)0x7fff00200256 = 0x0;
    *(uint8_t*)0x7fff00200255 = 0x0;
    *(uint8_t*)0x7fff00200254 = 0x0;
    *(uint8_t*)0x7fff00200253 = 0x0;
    *(uint8_t*)0x7fff00200252 = 0x0;
    *(uint8_t*)0x7fff00200251 = 0x0;
    *(uint128_t*)0x7fff00200250 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020026f = 0x0;
    *(uint8_t*)0x7fff0020026e = 0x0;
    *(uint8_t*)0x7fff0020026d = 0x0;
    *(uint8_t*)0x7fff0020026c = 0x0;
    *(uint8_t*)0x7fff0020026b = 0x0;
    *(uint8_t*)0x7fff0020026a = 0x0;
    *(uint8_t*)0x7fff00200269 = 0x0;
    *(uint8_t*)0x7fff00200268 = 0x0;
    *(uint8_t*)0x7fff00200267 = 0x0;
    *(uint8_t*)0x7fff00200266 = 0x0;
    *(uint8_t*)0x7fff00200265 = 0x0;
    *(uint8_t*)0x7fff00200264 = 0x0;
    *(uint8_t*)0x7fff00200263 = 0x0;
    *(uint8_t*)0x7fff00200262 = 0x0;
    *(uint8_t*)0x7fff00200261 = 0x0;
    *(uint128_t*)0x7fff00200260 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t471;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020027f = 0x0;
    *(uint8_t*)0x7fff0020027e = 0x0;
    *(uint8_t*)0x7fff0020027d = 0x0;
    *(uint8_t*)0x7fff0020027c = 0x0;
    *(uint8_t*)0x7fff0020027b = 0x0;
    *(uint8_t*)0x7fff0020027a = 0x0;
    *(uint8_t*)0x7fff00200279 = 0x0;
    *(uint8_t*)0x7fff00200278 = 0x0;
    *(uint8_t*)0x7fff00200277 = 0x0;
    *(uint8_t*)0x7fff00200276 = 0x0;
    *(uint8_t*)0x7fff00200275 = 0x0;
    *(uint8_t*)0x7fff00200274 = 0x0;
    *(uint8_t*)0x7fff00200273 = 0x0;
    *(uint8_t*)0x7fff00200272 = 0x0;
    *(uint8_t*)0x7fff00200271 = 0x0;
    *(uint128_t*)0x7fff00200270 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020028f = 0x0;
    *(uint8_t*)0x7fff0020028e = 0x0;
    *(uint8_t*)0x7fff0020028d = 0x0;
    *(uint8_t*)0x7fff0020028c = 0x0;
    *(uint8_t*)0x7fff0020028b = 0x0;
    *(uint8_t*)0x7fff0020028a = 0x0;
    *(uint8_t*)0x7fff00200289 = 0x0;
    *(uint8_t*)0x7fff00200288 = 0x0;
    *(uint8_t*)0x7fff00200287 = 0x0;
    *(uint8_t*)0x7fff00200286 = 0x0;
    *(uint8_t*)0x7fff00200285 = 0x0;
    *(uint8_t*)0x7fff00200284 = 0x0;
    *(uint8_t*)0x7fff00200283 = 0x0;
    *(uint8_t*)0x7fff00200282 = 0x0;
    *(uint8_t*)0x7fff00200281 = 0x0;
    *(uint128_t*)0x7fff00200280 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020029f = 0x0;
    *(uint8_t*)0x7fff0020029e = 0x0;
    *(uint8_t*)0x7fff0020029d = 0x0;
    *(uint8_t*)0x7fff0020029c = 0x0;
    *(uint8_t*)0x7fff0020029b = 0x0;
    *(uint8_t*)0x7fff0020029a = 0x0;
    *(uint8_t*)0x7fff00200299 = 0x0;
    *(uint8_t*)0x7fff00200298 = 0x0;
    *(uint8_t*)0x7fff00200297 = 0x0;
    *(uint8_t*)0x7fff00200296 = 0x0;
    *(uint8_t*)0x7fff00200295 = 0x0;
    *(uint8_t*)0x7fff00200294 = 0x0;
    *(uint8_t*)0x7fff00200293 = 0x0;
    *(uint8_t*)0x7fff00200292 = 0x0;
    *(uint8_t*)0x7fff00200291 = 0x0;
    *(uint128_t*)0x7fff00200290 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002002af = 0x0;
    *(uint8_t*)0x7fff002002ae = 0x0;
    *(uint8_t*)0x7fff002002ad = 0x0;
    *(uint8_t*)0x7fff002002ac = 0x0;
    *(uint8_t*)0x7fff002002ab = 0x0;
    *(uint8_t*)0x7fff002002aa = 0x0;
    *(uint8_t*)0x7fff002002a9 = 0x0;
    *(uint8_t*)0x7fff002002a8 = 0x0;
    *(uint8_t*)0x7fff002002a7 = 0x0;
    *(uint8_t*)0x7fff002002a6 = 0x0;
    *(uint8_t*)0x7fff002002a5 = 0x0;
    *(uint8_t*)0x7fff002002a4 = 0x0;
    *(uint8_t*)0x7fff002002a3 = 0x0;
    *(uint8_t*)0x7fff002002a2 = 0x0;
    *(uint8_t*)0x7fff002002a1 = 0x0;
    *(uint128_t*)0x7fff002002a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002002bf = 0x0;
    *(uint8_t*)0x7fff002002be = 0x0;
    *(uint8_t*)0x7fff002002bd = 0x0;
    *(uint8_t*)0x7fff002002bc = 0x0;
    *(uint8_t*)0x7fff002002bb = 0x0;
    *(uint8_t*)0x7fff002002ba = 0x0;
    *(uint8_t*)0x7fff002002b9 = 0x0;
    *(uint8_t*)0x7fff002002b8 = 0x0;
    *(uint8_t*)0x7fff002002b7 = 0x0;
    *(uint8_t*)0x7fff002002b6 = 0x0;
    *(uint8_t*)0x7fff002002b5 = 0x0;
    *(uint8_t*)0x7fff002002b4 = 0x0;
    *(uint8_t*)0x7fff002002b3 = 0x0;
    *(uint8_t*)0x7fff002002b2 = 0x0;
    *(uint8_t*)0x7fff002002b1 = 0x0;
    *(uint128_t*)0x7fff002002b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002002cf = 0x0;
    *(uint8_t*)0x7fff002002ce = 0x0;
    *(uint8_t*)0x7fff002002cd = 0x0;
    *(uint8_t*)0x7fff002002cc = 0x0;
    *(uint8_t*)0x7fff002002cb = 0x0;
    *(uint8_t*)0x7fff002002ca = 0x0;
    *(uint8_t*)0x7fff002002c9 = 0x0;
    *(uint8_t*)0x7fff002002c8 = 0x0;
    *(uint8_t*)0x7fff002002c7 = 0x0;
    *(uint8_t*)0x7fff002002c6 = 0x0;
    *(uint8_t*)0x7fff002002c5 = 0x0;
    *(uint8_t*)0x7fff002002c4 = 0x0;
    *(uint8_t*)0x7fff002002c3 = 0x0;
    *(uint8_t*)0x7fff002002c2 = 0x0;
    *(uint8_t*)0x7fff002002c1 = 0x0;
    *(uint128_t*)0x7fff002002c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002002df = 0x0;
    *(uint8_t*)0x7fff002002de = 0x0;
    *(uint8_t*)0x7fff002002dd = 0x0;
    *(uint8_t*)0x7fff002002dc = 0x0;
    *(uint8_t*)0x7fff002002db = 0x0;
    *(uint8_t*)0x7fff002002da = 0x0;
    *(uint8_t*)0x7fff002002d9 = 0x0;
    *(uint8_t*)0x7fff002002d8 = 0x0;
    *(uint8_t*)0x7fff002002d7 = 0x0;
    *(uint8_t*)0x7fff002002d6 = 0x0;
    *(uint8_t*)0x7fff002002d5 = 0x0;
    *(uint8_t*)0x7fff002002d4 = 0x0;
    *(uint8_t*)0x7fff002002d3 = 0x0;
    *(uint8_t*)0x7fff002002d2 = 0x0;
    *(uint8_t*)0x7fff002002d1 = 0x0;
    *(uint128_t*)0x7fff002002d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002002ef = 0x0;
    *(uint8_t*)0x7fff002002ee = 0x0;
    *(uint8_t*)0x7fff002002ed = 0x0;
    *(uint8_t*)0x7fff002002ec = 0x0;
    *(uint8_t*)0x7fff002002eb = 0x0;
    *(uint8_t*)0x7fff002002ea = 0x0;
    *(uint8_t*)0x7fff002002e9 = 0x0;
    *(uint8_t*)0x7fff002002e8 = 0x0;
    *(uint8_t*)0x7fff002002e7 = 0x0;
    *(uint8_t*)0x7fff002002e6 = 0x0;
    *(uint8_t*)0x7fff002002e5 = 0x0;
    *(uint8_t*)0x7fff002002e4 = 0x0;
    *(uint8_t*)0x7fff002002e3 = 0x0;
    *(uint8_t*)0x7fff002002e2 = 0x0;
    *(uint8_t*)0x7fff002002e1 = 0x0;
    *(uint128_t*)0x7fff002002e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t472;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002002ff = 0x0;
    *(uint8_t*)0x7fff002002fe = 0x0;
    *(uint8_t*)0x7fff002002fd = 0x0;
    *(uint8_t*)0x7fff002002fc = 0x0;
    *(uint8_t*)0x7fff002002fb = 0x0;
    *(uint8_t*)0x7fff002002fa = 0x0;
    *(uint8_t*)0x7fff002002f9 = 0x0;
    *(uint8_t*)0x7fff002002f8 = 0x0;
    *(uint8_t*)0x7fff002002f7 = 0x0;
    *(uint8_t*)0x7fff002002f6 = 0x0;
    *(uint8_t*)0x7fff002002f5 = 0x0;
    *(uint8_t*)0x7fff002002f4 = 0x0;
    *(uint8_t*)0x7fff002002f3 = 0x0;
    *(uint8_t*)0x7fff002002f2 = 0x0;
    *(uint8_t*)0x7fff002002f1 = 0x0;
    *(uint128_t*)0x7fff002002f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020030f = 0x0;
    *(uint8_t*)0x7fff0020030e = 0x0;
    *(uint8_t*)0x7fff0020030d = 0x0;
    *(uint8_t*)0x7fff0020030c = 0x0;
    *(uint8_t*)0x7fff0020030b = 0x0;
    *(uint8_t*)0x7fff0020030a = 0x0;
    *(uint8_t*)0x7fff00200309 = 0x0;
    *(uint8_t*)0x7fff00200308 = 0x0;
    *(uint8_t*)0x7fff00200307 = 0x0;
    *(uint8_t*)0x7fff00200306 = 0x0;
    *(uint8_t*)0x7fff00200305 = 0x0;
    *(uint8_t*)0x7fff00200304 = 0x0;
    *(uint8_t*)0x7fff00200303 = 0x0;
    *(uint8_t*)0x7fff00200302 = 0x0;
    *(uint8_t*)0x7fff00200301 = 0x0;
    *(uint128_t*)0x7fff00200300 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020031f = 0x0;
    *(uint8_t*)0x7fff0020031e = 0x0;
    *(uint8_t*)0x7fff0020031d = 0x0;
    *(uint8_t*)0x7fff0020031c = 0x0;
    *(uint8_t*)0x7fff0020031b = 0x0;
    *(uint8_t*)0x7fff0020031a = 0x0;
    *(uint8_t*)0x7fff00200319 = 0x0;
    *(uint8_t*)0x7fff00200318 = 0x0;
    *(uint8_t*)0x7fff00200317 = 0x0;
    *(uint8_t*)0x7fff00200316 = 0x0;
    *(uint8_t*)0x7fff00200315 = 0x0;
    *(uint8_t*)0x7fff00200314 = 0x0;
    *(uint8_t*)0x7fff00200313 = 0x0;
    *(uint8_t*)0x7fff00200312 = 0x0;
    *(uint8_t*)0x7fff00200311 = 0x0;
    *(uint128_t*)0x7fff00200310 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020032f = 0x0;
    *(uint8_t*)0x7fff0020032e = 0x0;
    *(uint8_t*)0x7fff0020032d = 0x0;
    *(uint8_t*)0x7fff0020032c = 0x0;
    *(uint8_t*)0x7fff0020032b = 0x0;
    *(uint8_t*)0x7fff0020032a = 0x0;
    *(uint8_t*)0x7fff00200329 = 0x0;
    *(uint8_t*)0x7fff00200328 = 0x0;
    *(uint8_t*)0x7fff00200327 = 0x0;
    *(uint8_t*)0x7fff00200326 = 0x0;
    *(uint8_t*)0x7fff00200325 = 0x0;
    *(uint8_t*)0x7fff00200324 = 0x0;
    *(uint8_t*)0x7fff00200323 = 0x0;
    *(uint8_t*)0x7fff00200322 = 0x0;
    *(uint8_t*)0x7fff00200321 = 0x0;
    *(uint128_t*)0x7fff00200320 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020033f = 0x0;
    *(uint8_t*)0x7fff0020033e = 0x0;
    *(uint8_t*)0x7fff0020033d = 0x0;
    *(uint8_t*)0x7fff0020033c = 0x0;
    *(uint8_t*)0x7fff0020033b = 0x0;
    *(uint8_t*)0x7fff0020033a = 0x0;
    *(uint8_t*)0x7fff00200339 = 0x0;
    *(uint8_t*)0x7fff00200338 = 0x0;
    *(uint8_t*)0x7fff00200337 = 0x0;
    *(uint8_t*)0x7fff00200336 = 0x0;
    *(uint8_t*)0x7fff00200335 = 0x0;
    *(uint8_t*)0x7fff00200334 = 0x0;
    *(uint8_t*)0x7fff00200333 = 0x0;
    *(uint8_t*)0x7fff00200332 = 0x0;
    *(uint8_t*)0x7fff00200331 = 0x0;
    *(uint128_t*)0x7fff00200330 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020034f = 0x0;
    *(uint8_t*)0x7fff0020034e = 0x0;
    *(uint8_t*)0x7fff0020034d = 0x0;
    *(uint8_t*)0x7fff0020034c = 0x0;
    *(uint8_t*)0x7fff0020034b = 0x0;
    *(uint8_t*)0x7fff0020034a = 0x0;
    *(uint8_t*)0x7fff00200349 = 0x0;
    *(uint8_t*)0x7fff00200348 = 0x0;
    *(uint8_t*)0x7fff00200347 = 0x0;
    *(uint8_t*)0x7fff00200346 = 0x0;
    *(uint8_t*)0x7fff00200345 = 0x0;
    *(uint8_t*)0x7fff00200344 = 0x0;
    *(uint8_t*)0x7fff00200343 = 0x0;
    *(uint8_t*)0x7fff00200342 = 0x0;
    *(uint8_t*)0x7fff00200341 = 0x0;
    *(uint128_t*)0x7fff00200340 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020035f = 0x0;
    *(uint8_t*)0x7fff0020035e = 0x0;
    *(uint8_t*)0x7fff0020035d = 0x0;
    *(uint8_t*)0x7fff0020035c = 0x0;
    *(uint8_t*)0x7fff0020035b = 0x0;
    *(uint8_t*)0x7fff0020035a = 0x0;
    *(uint8_t*)0x7fff00200359 = 0x0;
    *(uint8_t*)0x7fff00200358 = 0x0;
    *(uint8_t*)0x7fff00200357 = 0x0;
    *(uint8_t*)0x7fff00200356 = 0x0;
    *(uint8_t*)0x7fff00200355 = 0x0;
    *(uint8_t*)0x7fff00200354 = 0x0;
    *(uint8_t*)0x7fff00200353 = 0x0;
    *(uint8_t*)0x7fff00200352 = 0x0;
    *(uint8_t*)0x7fff00200351 = 0x0;
    *(uint128_t*)0x7fff00200350 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020036f = 0x0;
    *(uint8_t*)0x7fff0020036e = 0x0;
    *(uint8_t*)0x7fff0020036d = 0x0;
    *(uint8_t*)0x7fff0020036c = 0x0;
    *(uint8_t*)0x7fff0020036b = 0x0;
    *(uint8_t*)0x7fff0020036a = 0x0;
    *(uint8_t*)0x7fff00200369 = 0x0;
    *(uint8_t*)0x7fff00200368 = 0x0;
    *(uint8_t*)0x7fff00200367 = 0x0;
    *(uint8_t*)0x7fff00200366 = 0x0;
    *(uint8_t*)0x7fff00200365 = 0x0;
    *(uint8_t*)0x7fff00200364 = 0x0;
    *(uint8_t*)0x7fff00200363 = 0x0;
    *(uint8_t*)0x7fff00200362 = 0x0;
    *(uint8_t*)0x7fff00200361 = 0x0;
    *(uint128_t*)0x7fff00200360 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t473;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020037f = 0x0;
    *(uint8_t*)0x7fff0020037e = 0x0;
    *(uint8_t*)0x7fff0020037d = 0x0;
    *(uint8_t*)0x7fff0020037c = 0x0;
    *(uint8_t*)0x7fff0020037b = 0x0;
    *(uint8_t*)0x7fff0020037a = 0x0;
    *(uint8_t*)0x7fff00200379 = 0x0;
    *(uint8_t*)0x7fff00200378 = 0x0;
    *(uint8_t*)0x7fff00200377 = 0x0;
    *(uint8_t*)0x7fff00200376 = 0x0;
    *(uint8_t*)0x7fff00200375 = 0x0;
    *(uint8_t*)0x7fff00200374 = 0x0;
    *(uint8_t*)0x7fff00200373 = 0x0;
    *(uint8_t*)0x7fff00200372 = 0x0;
    *(uint8_t*)0x7fff00200371 = 0x0;
    *(uint128_t*)0x7fff00200370 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020038f = 0x0;
    *(uint8_t*)0x7fff0020038e = 0x0;
    *(uint8_t*)0x7fff0020038d = 0x0;
    *(uint8_t*)0x7fff0020038c = 0x0;
    *(uint8_t*)0x7fff0020038b = 0x0;
    *(uint8_t*)0x7fff0020038a = 0x0;
    *(uint8_t*)0x7fff00200389 = 0x0;
    *(uint8_t*)0x7fff00200388 = 0x0;
    *(uint8_t*)0x7fff00200387 = 0x0;
    *(uint8_t*)0x7fff00200386 = 0x0;
    *(uint8_t*)0x7fff00200385 = 0x0;
    *(uint8_t*)0x7fff00200384 = 0x0;
    *(uint8_t*)0x7fff00200383 = 0x0;
    *(uint8_t*)0x7fff00200382 = 0x0;
    *(uint8_t*)0x7fff00200381 = 0x0;
    *(uint128_t*)0x7fff00200380 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020039f = 0x0;
    *(uint8_t*)0x7fff0020039e = 0x0;
    *(uint8_t*)0x7fff0020039d = 0x0;
    *(uint8_t*)0x7fff0020039c = 0x0;
    *(uint8_t*)0x7fff0020039b = 0x0;
    *(uint8_t*)0x7fff0020039a = 0x0;
    *(uint8_t*)0x7fff00200399 = 0x0;
    *(uint8_t*)0x7fff00200398 = 0x0;
    *(uint8_t*)0x7fff00200397 = 0x0;
    *(uint8_t*)0x7fff00200396 = 0x0;
    *(uint8_t*)0x7fff00200395 = 0x0;
    *(uint8_t*)0x7fff00200394 = 0x0;
    *(uint8_t*)0x7fff00200393 = 0x0;
    *(uint8_t*)0x7fff00200392 = 0x0;
    *(uint8_t*)0x7fff00200391 = 0x0;
    *(uint128_t*)0x7fff00200390 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002003af = 0x0;
    *(uint8_t*)0x7fff002003ae = 0x0;
    *(uint8_t*)0x7fff002003ad = 0x0;
    *(uint8_t*)0x7fff002003ac = 0x0;
    *(uint8_t*)0x7fff002003ab = 0x0;
    *(uint8_t*)0x7fff002003aa = 0x0;
    *(uint8_t*)0x7fff002003a9 = 0x0;
    *(uint8_t*)0x7fff002003a8 = 0x0;
    *(uint8_t*)0x7fff002003a7 = 0x0;
    *(uint8_t*)0x7fff002003a6 = 0x0;
    *(uint8_t*)0x7fff002003a5 = 0x0;
    *(uint8_t*)0x7fff002003a4 = 0x0;
    *(uint8_t*)0x7fff002003a3 = 0x0;
    *(uint8_t*)0x7fff002003a2 = 0x0;
    *(uint8_t*)0x7fff002003a1 = 0x0;
    *(uint128_t*)0x7fff002003a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002003bf = 0x0;
    *(uint8_t*)0x7fff002003be = 0x0;
    *(uint8_t*)0x7fff002003bd = 0x0;
    *(uint8_t*)0x7fff002003bc = 0x0;
    *(uint8_t*)0x7fff002003bb = 0x0;
    *(uint8_t*)0x7fff002003ba = 0x0;
    *(uint8_t*)0x7fff002003b9 = 0x0;
    *(uint8_t*)0x7fff002003b8 = 0x0;
    *(uint8_t*)0x7fff002003b7 = 0x0;
    *(uint8_t*)0x7fff002003b6 = 0x0;
    *(uint8_t*)0x7fff002003b5 = 0x0;
    *(uint8_t*)0x7fff002003b4 = 0x0;
    *(uint8_t*)0x7fff002003b3 = 0x0;
    *(uint8_t*)0x7fff002003b2 = 0x0;
    *(uint8_t*)0x7fff002003b1 = 0x0;
    *(uint128_t*)0x7fff002003b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002003cf = 0x0;
    *(uint8_t*)0x7fff002003ce = 0x0;
    *(uint8_t*)0x7fff002003cd = 0x0;
    *(uint8_t*)0x7fff002003cc = 0x0;
    *(uint8_t*)0x7fff002003cb = 0x0;
    *(uint8_t*)0x7fff002003ca = 0x0;
    *(uint8_t*)0x7fff002003c9 = 0x0;
    *(uint8_t*)0x7fff002003c8 = 0x0;
    *(uint8_t*)0x7fff002003c7 = 0x0;
    *(uint8_t*)0x7fff002003c6 = 0x0;
    *(uint8_t*)0x7fff002003c5 = 0x0;
    *(uint8_t*)0x7fff002003c4 = 0x0;
    *(uint8_t*)0x7fff002003c3 = 0x0;
    *(uint8_t*)0x7fff002003c2 = 0x0;
    *(uint8_t*)0x7fff002003c1 = 0x0;
    *(uint128_t*)0x7fff002003c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002003df = 0x0;
    *(uint8_t*)0x7fff002003de = 0x0;
    *(uint8_t*)0x7fff002003dd = 0x0;
    *(uint8_t*)0x7fff002003dc = 0x0;
    *(uint8_t*)0x7fff002003db = 0x0;
    *(uint8_t*)0x7fff002003da = 0x0;
    *(uint8_t*)0x7fff002003d9 = 0x0;
    *(uint8_t*)0x7fff002003d8 = 0x0;
    *(uint8_t*)0x7fff002003d7 = 0x0;
    *(uint8_t*)0x7fff002003d6 = 0x0;
    *(uint8_t*)0x7fff002003d5 = 0x0;
    *(uint8_t*)0x7fff002003d4 = 0x0;
    *(uint8_t*)0x7fff002003d3 = 0x0;
    *(uint8_t*)0x7fff002003d2 = 0x0;
    *(uint8_t*)0x7fff002003d1 = 0x0;
    *(uint128_t*)0x7fff002003d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002003ef = 0x0;
    *(uint8_t*)0x7fff002003ee = 0x0;
    *(uint8_t*)0x7fff002003ed = 0x0;
    *(uint8_t*)0x7fff002003ec = 0x0;
    *(uint8_t*)0x7fff002003eb = 0x0;
    *(uint8_t*)0x7fff002003ea = 0x0;
    *(uint8_t*)0x7fff002003e9 = 0x0;
    *(uint8_t*)0x7fff002003e8 = 0x0;
    *(uint8_t*)0x7fff002003e7 = 0x0;
    *(uint8_t*)0x7fff002003e6 = 0x0;
    *(uint8_t*)0x7fff002003e5 = 0x0;
    *(uint8_t*)0x7fff002003e4 = 0x0;
    *(uint8_t*)0x7fff002003e3 = 0x0;
    *(uint8_t*)0x7fff002003e2 = 0x0;
    *(uint8_t*)0x7fff002003e1 = 0x0;
    *(uint128_t*)0x7fff002003e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t474;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002003ff = 0x0;
    *(uint8_t*)0x7fff002003fe = 0x0;
    *(uint8_t*)0x7fff002003fd = 0x0;
    *(uint8_t*)0x7fff002003fc = 0x0;
    *(uint8_t*)0x7fff002003fb = 0x0;
    *(uint8_t*)0x7fff002003fa = 0x0;
    *(uint8_t*)0x7fff002003f9 = 0x0;
    *(uint8_t*)0x7fff002003f8 = 0x0;
    *(uint8_t*)0x7fff002003f7 = 0x0;
    *(uint8_t*)0x7fff002003f6 = 0x0;
    *(uint8_t*)0x7fff002003f5 = 0x0;
    *(uint8_t*)0x7fff002003f4 = 0x0;
    *(uint8_t*)0x7fff002003f3 = 0x0;
    *(uint8_t*)0x7fff002003f2 = 0x0;
    *(uint8_t*)0x7fff002003f1 = 0x0;
    *(uint128_t*)0x7fff002003f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020040f = 0x0;
    *(uint8_t*)0x7fff0020040e = 0x0;
    *(uint8_t*)0x7fff0020040d = 0x0;
    *(uint8_t*)0x7fff0020040c = 0x0;
    *(uint8_t*)0x7fff0020040b = 0x0;
    *(uint8_t*)0x7fff0020040a = 0x0;
    *(uint8_t*)0x7fff00200409 = 0x0;
    *(uint8_t*)0x7fff00200408 = 0x0;
    *(uint8_t*)0x7fff00200407 = 0x0;
    *(uint8_t*)0x7fff00200406 = 0x0;
    *(uint8_t*)0x7fff00200405 = 0x0;
    *(uint8_t*)0x7fff00200404 = 0x0;
    *(uint8_t*)0x7fff00200403 = 0x0;
    *(uint8_t*)0x7fff00200402 = 0x0;
    *(uint8_t*)0x7fff00200401 = 0x0;
    *(uint128_t*)0x7fff00200400 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020041f = 0x0;
    *(uint8_t*)0x7fff0020041e = 0x0;
    *(uint8_t*)0x7fff0020041d = 0x0;
    *(uint8_t*)0x7fff0020041c = 0x0;
    *(uint8_t*)0x7fff0020041b = 0x0;
    *(uint8_t*)0x7fff0020041a = 0x0;
    *(uint8_t*)0x7fff00200419 = 0x0;
    *(uint8_t*)0x7fff00200418 = 0x0;
    *(uint8_t*)0x7fff00200417 = 0x0;
    *(uint8_t*)0x7fff00200416 = 0x0;
    *(uint8_t*)0x7fff00200415 = 0x0;
    *(uint8_t*)0x7fff00200414 = 0x0;
    *(uint8_t*)0x7fff00200413 = 0x0;
    *(uint8_t*)0x7fff00200412 = 0x0;
    *(uint8_t*)0x7fff00200411 = 0x0;
    *(uint128_t*)0x7fff00200410 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020042f = 0x0;
    *(uint8_t*)0x7fff0020042e = 0x0;
    *(uint8_t*)0x7fff0020042d = 0x0;
    *(uint8_t*)0x7fff0020042c = 0x0;
    *(uint8_t*)0x7fff0020042b = 0x0;
    *(uint8_t*)0x7fff0020042a = 0x0;
    *(uint8_t*)0x7fff00200429 = 0x0;
    *(uint8_t*)0x7fff00200428 = 0x0;
    *(uint8_t*)0x7fff00200427 = 0x0;
    *(uint8_t*)0x7fff00200426 = 0x0;
    *(uint8_t*)0x7fff00200425 = 0x0;
    *(uint8_t*)0x7fff00200424 = 0x0;
    *(uint8_t*)0x7fff00200423 = 0x0;
    *(uint8_t*)0x7fff00200422 = 0x0;
    *(uint8_t*)0x7fff00200421 = 0x0;
    *(uint128_t*)0x7fff00200420 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020043f = 0x0;
    *(uint8_t*)0x7fff0020043e = 0x0;
    *(uint8_t*)0x7fff0020043d = 0x0;
    *(uint8_t*)0x7fff0020043c = 0x0;
    *(uint8_t*)0x7fff0020043b = 0x0;
    *(uint8_t*)0x7fff0020043a = 0x0;
    *(uint8_t*)0x7fff00200439 = 0x0;
    *(uint8_t*)0x7fff00200438 = 0x0;
    *(uint8_t*)0x7fff00200437 = 0x0;
    *(uint8_t*)0x7fff00200436 = 0x0;
    *(uint8_t*)0x7fff00200435 = 0x0;
    *(uint8_t*)0x7fff00200434 = 0x0;
    *(uint8_t*)0x7fff00200433 = 0x0;
    *(uint8_t*)0x7fff00200432 = 0x0;
    *(uint8_t*)0x7fff00200431 = 0x0;
    *(uint128_t*)0x7fff00200430 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020044f = 0x0;
    *(uint8_t*)0x7fff0020044e = 0x0;
    *(uint8_t*)0x7fff0020044d = 0x0;
    *(uint8_t*)0x7fff0020044c = 0x0;
    *(uint8_t*)0x7fff0020044b = 0x0;
    *(uint8_t*)0x7fff0020044a = 0x0;
    *(uint8_t*)0x7fff00200449 = 0x0;
    *(uint8_t*)0x7fff00200448 = 0x0;
    *(uint8_t*)0x7fff00200447 = 0x0;
    *(uint8_t*)0x7fff00200446 = 0x0;
    *(uint8_t*)0x7fff00200445 = 0x0;
    *(uint8_t*)0x7fff00200444 = 0x0;
    *(uint8_t*)0x7fff00200443 = 0x0;
    *(uint8_t*)0x7fff00200442 = 0x0;
    *(uint8_t*)0x7fff00200441 = 0x0;
    *(uint128_t*)0x7fff00200440 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020045f = 0x0;
    *(uint8_t*)0x7fff0020045e = 0x0;
    *(uint8_t*)0x7fff0020045d = 0x0;
    *(uint8_t*)0x7fff0020045c = 0x0;
    *(uint8_t*)0x7fff0020045b = 0x0;
    *(uint8_t*)0x7fff0020045a = 0x0;
    *(uint8_t*)0x7fff00200459 = 0x0;
    *(uint8_t*)0x7fff00200458 = 0x0;
    *(uint8_t*)0x7fff00200457 = 0x0;
    *(uint8_t*)0x7fff00200456 = 0x0;
    *(uint8_t*)0x7fff00200455 = 0x0;
    *(uint8_t*)0x7fff00200454 = 0x0;
    *(uint8_t*)0x7fff00200453 = 0x0;
    *(uint8_t*)0x7fff00200452 = 0x0;
    *(uint8_t*)0x7fff00200451 = 0x0;
    *(uint128_t*)0x7fff00200450 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020046f = 0x0;
    *(uint8_t*)0x7fff0020046e = 0x0;
    *(uint8_t*)0x7fff0020046d = 0x0;
    *(uint8_t*)0x7fff0020046c = 0x0;
    *(uint8_t*)0x7fff0020046b = 0x0;
    *(uint8_t*)0x7fff0020046a = 0x0;
    *(uint8_t*)0x7fff00200469 = 0x0;
    *(uint8_t*)0x7fff00200468 = 0x0;
    *(uint8_t*)0x7fff00200467 = 0x0;
    *(uint8_t*)0x7fff00200466 = 0x0;
    *(uint8_t*)0x7fff00200465 = 0x0;
    *(uint8_t*)0x7fff00200464 = 0x0;
    *(uint8_t*)0x7fff00200463 = 0x0;
    *(uint8_t*)0x7fff00200462 = 0x0;
    *(uint8_t*)0x7fff00200461 = 0x0;
    *(uint128_t*)0x7fff00200460 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t475;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020047f = 0x0;
    *(uint8_t*)0x7fff0020047e = 0x0;
    *(uint8_t*)0x7fff0020047d = 0x0;
    *(uint8_t*)0x7fff0020047c = 0x0;
    *(uint8_t*)0x7fff0020047b = 0x0;
    *(uint8_t*)0x7fff0020047a = 0x0;
    *(uint8_t*)0x7fff00200479 = 0x0;
    *(uint8_t*)0x7fff00200478 = 0x0;
    *(uint8_t*)0x7fff00200477 = 0x0;
    *(uint8_t*)0x7fff00200476 = 0x0;
    *(uint8_t*)0x7fff00200475 = 0x0;
    *(uint8_t*)0x7fff00200474 = 0x0;
    *(uint8_t*)0x7fff00200473 = 0x0;
    *(uint8_t*)0x7fff00200472 = 0x0;
    *(uint8_t*)0x7fff00200471 = 0x0;
    *(uint128_t*)0x7fff00200470 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020048f = 0x0;
    *(uint8_t*)0x7fff0020048e = 0x0;
    *(uint8_t*)0x7fff0020048d = 0x0;
    *(uint8_t*)0x7fff0020048c = 0x0;
    *(uint8_t*)0x7fff0020048b = 0x0;
    *(uint8_t*)0x7fff0020048a = 0x0;
    *(uint8_t*)0x7fff00200489 = 0x0;
    *(uint8_t*)0x7fff00200488 = 0x0;
    *(uint8_t*)0x7fff00200487 = 0x0;
    *(uint8_t*)0x7fff00200486 = 0x0;
    *(uint8_t*)0x7fff00200485 = 0x0;
    *(uint8_t*)0x7fff00200484 = 0x0;
    *(uint8_t*)0x7fff00200483 = 0x0;
    *(uint8_t*)0x7fff00200482 = 0x0;
    *(uint8_t*)0x7fff00200481 = 0x0;
    *(uint128_t*)0x7fff00200480 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020049f = 0x0;
    *(uint8_t*)0x7fff0020049e = 0x0;
    *(uint8_t*)0x7fff0020049d = 0x0;
    *(uint8_t*)0x7fff0020049c = 0x0;
    *(uint8_t*)0x7fff0020049b = 0x0;
    *(uint8_t*)0x7fff0020049a = 0x0;
    *(uint8_t*)0x7fff00200499 = 0x0;
    *(uint8_t*)0x7fff00200498 = 0x0;
    *(uint8_t*)0x7fff00200497 = 0x0;
    *(uint8_t*)0x7fff00200496 = 0x0;
    *(uint8_t*)0x7fff00200495 = 0x0;
    *(uint8_t*)0x7fff00200494 = 0x0;
    *(uint8_t*)0x7fff00200493 = 0x0;
    *(uint8_t*)0x7fff00200492 = 0x0;
    *(uint8_t*)0x7fff00200491 = 0x0;
    *(uint128_t*)0x7fff00200490 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002004af = 0x0;
    *(uint8_t*)0x7fff002004ae = 0x0;
    *(uint8_t*)0x7fff002004ad = 0x0;
    *(uint8_t*)0x7fff002004ac = 0x0;
    *(uint8_t*)0x7fff002004ab = 0x0;
    *(uint8_t*)0x7fff002004aa = 0x0;
    *(uint8_t*)0x7fff002004a9 = 0x0;
    *(uint8_t*)0x7fff002004a8 = 0x0;
    *(uint8_t*)0x7fff002004a7 = 0x0;
    *(uint8_t*)0x7fff002004a6 = 0x0;
    *(uint8_t*)0x7fff002004a5 = 0x0;
    *(uint8_t*)0x7fff002004a4 = 0x0;
    *(uint8_t*)0x7fff002004a3 = 0x0;
    *(uint8_t*)0x7fff002004a2 = 0x0;
    *(uint8_t*)0x7fff002004a1 = 0x0;
    *(uint128_t*)0x7fff002004a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002004bf = 0x0;
    *(uint8_t*)0x7fff002004be = 0x0;
    *(uint8_t*)0x7fff002004bd = 0x0;
    *(uint8_t*)0x7fff002004bc = 0x0;
    *(uint8_t*)0x7fff002004bb = 0x0;
    *(uint8_t*)0x7fff002004ba = 0x0;
    *(uint8_t*)0x7fff002004b9 = 0x0;
    *(uint8_t*)0x7fff002004b8 = 0x0;
    *(uint8_t*)0x7fff002004b7 = 0x0;
    *(uint8_t*)0x7fff002004b6 = 0x0;
    *(uint8_t*)0x7fff002004b5 = 0x0;
    *(uint8_t*)0x7fff002004b4 = 0x0;
    *(uint8_t*)0x7fff002004b3 = 0x0;
    *(uint8_t*)0x7fff002004b2 = 0x0;
    *(uint8_t*)0x7fff002004b1 = 0x0;
    *(uint128_t*)0x7fff002004b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002004cf = 0x0;
    *(uint8_t*)0x7fff002004ce = 0x0;
    *(uint8_t*)0x7fff002004cd = 0x0;
    *(uint8_t*)0x7fff002004cc = 0x0;
    *(uint8_t*)0x7fff002004cb = 0x0;
    *(uint8_t*)0x7fff002004ca = 0x0;
    *(uint8_t*)0x7fff002004c9 = 0x0;
    *(uint8_t*)0x7fff002004c8 = 0x0;
    *(uint8_t*)0x7fff002004c7 = 0x0;
    *(uint8_t*)0x7fff002004c6 = 0x0;
    *(uint8_t*)0x7fff002004c5 = 0x0;
    *(uint8_t*)0x7fff002004c4 = 0x0;
    *(uint8_t*)0x7fff002004c3 = 0x0;
    *(uint8_t*)0x7fff002004c2 = 0x0;
    *(uint8_t*)0x7fff002004c1 = 0x0;
    *(uint128_t*)0x7fff002004c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002004df = 0x0;
    *(uint8_t*)0x7fff002004de = 0x0;
    *(uint8_t*)0x7fff002004dd = 0x0;
    *(uint8_t*)0x7fff002004dc = 0x0;
    *(uint8_t*)0x7fff002004db = 0x0;
    *(uint8_t*)0x7fff002004da = 0x0;
    *(uint8_t*)0x7fff002004d9 = 0x0;
    *(uint8_t*)0x7fff002004d8 = 0x0;
    *(uint8_t*)0x7fff002004d7 = 0x0;
    *(uint8_t*)0x7fff002004d6 = 0x0;
    *(uint8_t*)0x7fff002004d5 = 0x0;
    *(uint8_t*)0x7fff002004d4 = 0x0;
    *(uint8_t*)0x7fff002004d3 = 0x0;
    *(uint8_t*)0x7fff002004d2 = 0x0;
    *(uint8_t*)0x7fff002004d1 = 0x0;
    *(uint128_t*)0x7fff002004d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002004ef = 0x0;
    *(uint8_t*)0x7fff002004ee = 0x0;
    *(uint8_t*)0x7fff002004ed = 0x0;
    *(uint8_t*)0x7fff002004ec = 0x0;
    *(uint8_t*)0x7fff002004eb = 0x0;
    *(uint8_t*)0x7fff002004ea = 0x0;
    *(uint8_t*)0x7fff002004e9 = 0x0;
    *(uint8_t*)0x7fff002004e8 = 0x0;
    *(uint8_t*)0x7fff002004e7 = 0x0;
    *(uint8_t*)0x7fff002004e6 = 0x0;
    *(uint8_t*)0x7fff002004e5 = 0x0;
    *(uint8_t*)0x7fff002004e4 = 0x0;
    *(uint8_t*)0x7fff002004e3 = 0x0;
    *(uint8_t*)0x7fff002004e2 = 0x0;
    *(uint8_t*)0x7fff002004e1 = 0x0;
    *(uint128_t*)0x7fff002004e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t476;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002004ff = 0x0;
    *(uint8_t*)0x7fff002004fe = 0x0;
    *(uint8_t*)0x7fff002004fd = 0x0;
    *(uint8_t*)0x7fff002004fc = 0x0;
    *(uint8_t*)0x7fff002004fb = 0x0;
    *(uint8_t*)0x7fff002004fa = 0x0;
    *(uint8_t*)0x7fff002004f9 = 0x0;
    *(uint8_t*)0x7fff002004f8 = 0x0;
    *(uint8_t*)0x7fff002004f7 = 0x0;
    *(uint8_t*)0x7fff002004f6 = 0x0;
    *(uint8_t*)0x7fff002004f5 = 0x0;
    *(uint8_t*)0x7fff002004f4 = 0x0;
    *(uint8_t*)0x7fff002004f3 = 0x0;
    *(uint8_t*)0x7fff002004f2 = 0x0;
    *(uint8_t*)0x7fff002004f1 = 0x0;
    *(uint128_t*)0x7fff002004f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020050f = 0x0;
    *(uint8_t*)0x7fff0020050e = 0x0;
    *(uint8_t*)0x7fff0020050d = 0x0;
    *(uint8_t*)0x7fff0020050c = 0x0;
    *(uint8_t*)0x7fff0020050b = 0x0;
    *(uint8_t*)0x7fff0020050a = 0x0;
    *(uint8_t*)0x7fff00200509 = 0x0;
    *(uint8_t*)0x7fff00200508 = 0x0;
    *(uint8_t*)0x7fff00200507 = 0x0;
    *(uint8_t*)0x7fff00200506 = 0x0;
    *(uint8_t*)0x7fff00200505 = 0x0;
    *(uint8_t*)0x7fff00200504 = 0x0;
    *(uint8_t*)0x7fff00200503 = 0x0;
    *(uint8_t*)0x7fff00200502 = 0x0;
    *(uint8_t*)0x7fff00200501 = 0x0;
    *(uint128_t*)0x7fff00200500 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020051f = 0x0;
    *(uint8_t*)0x7fff0020051e = 0x0;
    *(uint8_t*)0x7fff0020051d = 0x0;
    *(uint8_t*)0x7fff0020051c = 0x0;
    *(uint8_t*)0x7fff0020051b = 0x0;
    *(uint8_t*)0x7fff0020051a = 0x0;
    *(uint8_t*)0x7fff00200519 = 0x0;
    *(uint8_t*)0x7fff00200518 = 0x0;
    *(uint8_t*)0x7fff00200517 = 0x0;
    *(uint8_t*)0x7fff00200516 = 0x0;
    *(uint8_t*)0x7fff00200515 = 0x0;
    *(uint8_t*)0x7fff00200514 = 0x0;
    *(uint8_t*)0x7fff00200513 = 0x0;
    *(uint8_t*)0x7fff00200512 = 0x0;
    *(uint8_t*)0x7fff00200511 = 0x0;
    *(uint128_t*)0x7fff00200510 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020052f = 0x0;
    *(uint8_t*)0x7fff0020052e = 0x0;
    *(uint8_t*)0x7fff0020052d = 0x0;
    *(uint8_t*)0x7fff0020052c = 0x0;
    *(uint8_t*)0x7fff0020052b = 0x0;
    *(uint8_t*)0x7fff0020052a = 0x0;
    *(uint8_t*)0x7fff00200529 = 0x0;
    *(uint8_t*)0x7fff00200528 = 0x0;
    *(uint8_t*)0x7fff00200527 = 0x0;
    *(uint8_t*)0x7fff00200526 = 0x0;
    *(uint8_t*)0x7fff00200525 = 0x0;
    *(uint8_t*)0x7fff00200524 = 0x0;
    *(uint8_t*)0x7fff00200523 = 0x0;
    *(uint8_t*)0x7fff00200522 = 0x0;
    *(uint8_t*)0x7fff00200521 = 0x0;
    *(uint128_t*)0x7fff00200520 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020053f = 0x0;
    *(uint8_t*)0x7fff0020053e = 0x0;
    *(uint8_t*)0x7fff0020053d = 0x0;
    *(uint8_t*)0x7fff0020053c = 0x0;
    *(uint8_t*)0x7fff0020053b = 0x0;
    *(uint8_t*)0x7fff0020053a = 0x0;
    *(uint8_t*)0x7fff00200539 = 0x0;
    *(uint8_t*)0x7fff00200538 = 0x0;
    *(uint8_t*)0x7fff00200537 = 0x0;
    *(uint8_t*)0x7fff00200536 = 0x0;
    *(uint8_t*)0x7fff00200535 = 0x0;
    *(uint8_t*)0x7fff00200534 = 0x0;
    *(uint8_t*)0x7fff00200533 = 0x0;
    *(uint8_t*)0x7fff00200532 = 0x0;
    *(uint8_t*)0x7fff00200531 = 0x0;
    *(uint128_t*)0x7fff00200530 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020054f = 0x0;
    *(uint8_t*)0x7fff0020054e = 0x0;
    *(uint8_t*)0x7fff0020054d = 0x0;
    *(uint8_t*)0x7fff0020054c = 0x0;
    *(uint8_t*)0x7fff0020054b = 0x0;
    *(uint8_t*)0x7fff0020054a = 0x0;
    *(uint8_t*)0x7fff00200549 = 0x0;
    *(uint8_t*)0x7fff00200548 = 0x0;
    *(uint8_t*)0x7fff00200547 = 0x0;
    *(uint8_t*)0x7fff00200546 = 0x0;
    *(uint8_t*)0x7fff00200545 = 0x0;
    *(uint8_t*)0x7fff00200544 = 0x0;
    *(uint8_t*)0x7fff00200543 = 0x0;
    *(uint8_t*)0x7fff00200542 = 0x0;
    *(uint8_t*)0x7fff00200541 = 0x0;
    *(uint128_t*)0x7fff00200540 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020055f = 0x0;
    *(uint8_t*)0x7fff0020055e = 0x0;
    *(uint8_t*)0x7fff0020055d = 0x0;
    *(uint8_t*)0x7fff0020055c = 0x0;
    *(uint8_t*)0x7fff0020055b = 0x0;
    *(uint8_t*)0x7fff0020055a = 0x0;
    *(uint8_t*)0x7fff00200559 = 0x0;
    *(uint8_t*)0x7fff00200558 = 0x0;
    *(uint8_t*)0x7fff00200557 = 0x0;
    *(uint8_t*)0x7fff00200556 = 0x0;
    *(uint8_t*)0x7fff00200555 = 0x0;
    *(uint8_t*)0x7fff00200554 = 0x0;
    *(uint8_t*)0x7fff00200553 = 0x0;
    *(uint8_t*)0x7fff00200552 = 0x0;
    *(uint8_t*)0x7fff00200551 = 0x0;
    *(uint128_t*)0x7fff00200550 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020056f = 0x0;
    *(uint8_t*)0x7fff0020056e = 0x0;
    *(uint8_t*)0x7fff0020056d = 0x0;
    *(uint8_t*)0x7fff0020056c = 0x0;
    *(uint8_t*)0x7fff0020056b = 0x0;
    *(uint8_t*)0x7fff0020056a = 0x0;
    *(uint8_t*)0x7fff00200569 = 0x0;
    *(uint8_t*)0x7fff00200568 = 0x0;
    *(uint8_t*)0x7fff00200567 = 0x0;
    *(uint8_t*)0x7fff00200566 = 0x0;
    *(uint8_t*)0x7fff00200565 = 0x0;
    *(uint8_t*)0x7fff00200564 = 0x0;
    *(uint8_t*)0x7fff00200563 = 0x0;
    *(uint8_t*)0x7fff00200562 = 0x0;
    *(uint8_t*)0x7fff00200561 = 0x0;
    *(uint128_t*)0x7fff00200560 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t477;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020057f = 0x0;
    *(uint8_t*)0x7fff0020057e = 0x0;
    *(uint8_t*)0x7fff0020057d = 0x0;
    *(uint8_t*)0x7fff0020057c = 0x0;
    *(uint8_t*)0x7fff0020057b = 0x0;
    *(uint8_t*)0x7fff0020057a = 0x0;
    *(uint8_t*)0x7fff00200579 = 0x0;
    *(uint8_t*)0x7fff00200578 = 0x0;
    *(uint8_t*)0x7fff00200577 = 0x0;
    *(uint8_t*)0x7fff00200576 = 0x0;
    *(uint8_t*)0x7fff00200575 = 0x0;
    *(uint8_t*)0x7fff00200574 = 0x0;
    *(uint8_t*)0x7fff00200573 = 0x0;
    *(uint8_t*)0x7fff00200572 = 0x0;
    *(uint8_t*)0x7fff00200571 = 0x0;
    *(uint128_t*)0x7fff00200570 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020058f = 0x0;
    *(uint8_t*)0x7fff0020058e = 0x0;
    *(uint8_t*)0x7fff0020058d = 0x0;
    *(uint8_t*)0x7fff0020058c = 0x0;
    *(uint8_t*)0x7fff0020058b = 0x0;
    *(uint8_t*)0x7fff0020058a = 0x0;
    *(uint8_t*)0x7fff00200589 = 0x0;
    *(uint8_t*)0x7fff00200588 = 0x0;
    *(uint8_t*)0x7fff00200587 = 0x0;
    *(uint8_t*)0x7fff00200586 = 0x0;
    *(uint8_t*)0x7fff00200585 = 0x0;
    *(uint8_t*)0x7fff00200584 = 0x0;
    *(uint8_t*)0x7fff00200583 = 0x0;
    *(uint8_t*)0x7fff00200582 = 0x0;
    *(uint8_t*)0x7fff00200581 = 0x0;
    *(uint128_t*)0x7fff00200580 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020059f = 0x0;
    *(uint8_t*)0x7fff0020059e = 0x0;
    *(uint8_t*)0x7fff0020059d = 0x0;
    *(uint8_t*)0x7fff0020059c = 0x0;
    *(uint8_t*)0x7fff0020059b = 0x0;
    *(uint8_t*)0x7fff0020059a = 0x0;
    *(uint8_t*)0x7fff00200599 = 0x0;
    *(uint8_t*)0x7fff00200598 = 0x0;
    *(uint8_t*)0x7fff00200597 = 0x0;
    *(uint8_t*)0x7fff00200596 = 0x0;
    *(uint8_t*)0x7fff00200595 = 0x0;
    *(uint8_t*)0x7fff00200594 = 0x0;
    *(uint8_t*)0x7fff00200593 = 0x0;
    *(uint8_t*)0x7fff00200592 = 0x0;
    *(uint8_t*)0x7fff00200591 = 0x0;
    *(uint128_t*)0x7fff00200590 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002005af = 0x0;
    *(uint8_t*)0x7fff002005ae = 0x0;
    *(uint8_t*)0x7fff002005ad = 0x0;
    *(uint8_t*)0x7fff002005ac = 0x0;
    *(uint8_t*)0x7fff002005ab = 0x0;
    *(uint8_t*)0x7fff002005aa = 0x0;
    *(uint8_t*)0x7fff002005a9 = 0x0;
    *(uint8_t*)0x7fff002005a8 = 0x0;
    *(uint8_t*)0x7fff002005a7 = 0x0;
    *(uint8_t*)0x7fff002005a6 = 0x0;
    *(uint8_t*)0x7fff002005a5 = 0x0;
    *(uint8_t*)0x7fff002005a4 = 0x0;
    *(uint8_t*)0x7fff002005a3 = 0x0;
    *(uint8_t*)0x7fff002005a2 = 0x0;
    *(uint8_t*)0x7fff002005a1 = 0x0;
    *(uint128_t*)0x7fff002005a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002005bf = 0x0;
    *(uint8_t*)0x7fff002005be = 0x0;
    *(uint8_t*)0x7fff002005bd = 0x0;
    *(uint8_t*)0x7fff002005bc = 0x0;
    *(uint8_t*)0x7fff002005bb = 0x0;
    *(uint8_t*)0x7fff002005ba = 0x0;
    *(uint8_t*)0x7fff002005b9 = 0x0;
    *(uint8_t*)0x7fff002005b8 = 0x0;
    *(uint8_t*)0x7fff002005b7 = 0x0;
    *(uint8_t*)0x7fff002005b6 = 0x0;
    *(uint8_t*)0x7fff002005b5 = 0x0;
    *(uint8_t*)0x7fff002005b4 = 0x0;
    *(uint8_t*)0x7fff002005b3 = 0x0;
    *(uint8_t*)0x7fff002005b2 = 0x0;
    *(uint8_t*)0x7fff002005b1 = 0x0;
    *(uint128_t*)0x7fff002005b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002005cf = 0x0;
    *(uint8_t*)0x7fff002005ce = 0x0;
    *(uint8_t*)0x7fff002005cd = 0x0;
    *(uint8_t*)0x7fff002005cc = 0x0;
    *(uint8_t*)0x7fff002005cb = 0x0;
    *(uint8_t*)0x7fff002005ca = 0x0;
    *(uint8_t*)0x7fff002005c9 = 0x0;
    *(uint8_t*)0x7fff002005c8 = 0x0;
    *(uint8_t*)0x7fff002005c7 = 0x0;
    *(uint8_t*)0x7fff002005c6 = 0x0;
    *(uint8_t*)0x7fff002005c5 = 0x0;
    *(uint8_t*)0x7fff002005c4 = 0x0;
    *(uint8_t*)0x7fff002005c3 = 0x0;
    *(uint8_t*)0x7fff002005c2 = 0x0;
    *(uint8_t*)0x7fff002005c1 = 0x0;
    *(uint128_t*)0x7fff002005c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002005df = 0x0;
    *(uint8_t*)0x7fff002005de = 0x0;
    *(uint8_t*)0x7fff002005dd = 0x0;
    *(uint8_t*)0x7fff002005dc = 0x0;
    *(uint8_t*)0x7fff002005db = 0x0;
    *(uint8_t*)0x7fff002005da = 0x0;
    *(uint8_t*)0x7fff002005d9 = 0x0;
    *(uint8_t*)0x7fff002005d8 = 0x0;
    *(uint8_t*)0x7fff002005d7 = 0x0;
    *(uint8_t*)0x7fff002005d6 = 0x0;
    *(uint8_t*)0x7fff002005d5 = 0x0;
    *(uint8_t*)0x7fff002005d4 = 0x0;
    *(uint8_t*)0x7fff002005d3 = 0x0;
    *(uint8_t*)0x7fff002005d2 = 0x0;
    *(uint8_t*)0x7fff002005d1 = 0x0;
    *(uint128_t*)0x7fff002005d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002005ef = 0x0;
    *(uint8_t*)0x7fff002005ee = 0x0;
    *(uint8_t*)0x7fff002005ed = 0x0;
    *(uint8_t*)0x7fff002005ec = 0x0;
    *(uint8_t*)0x7fff002005eb = 0x0;
    *(uint8_t*)0x7fff002005ea = 0x0;
    *(uint8_t*)0x7fff002005e9 = 0x0;
    *(uint8_t*)0x7fff002005e8 = 0x0;
    *(uint8_t*)0x7fff002005e7 = 0x0;
    *(uint8_t*)0x7fff002005e6 = 0x0;
    *(uint8_t*)0x7fff002005e5 = 0x0;
    *(uint8_t*)0x7fff002005e4 = 0x0;
    *(uint8_t*)0x7fff002005e3 = 0x0;
    *(uint8_t*)0x7fff002005e2 = 0x0;
    *(uint8_t*)0x7fff002005e1 = 0x0;
    *(uint128_t*)0x7fff002005e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t478;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002005ff = 0x0;
    *(uint8_t*)0x7fff002005fe = 0x0;
    *(uint8_t*)0x7fff002005fd = 0x0;
    *(uint8_t*)0x7fff002005fc = 0x0;
    *(uint8_t*)0x7fff002005fb = 0x0;
    *(uint8_t*)0x7fff002005fa = 0x0;
    *(uint8_t*)0x7fff002005f9 = 0x0;
    *(uint8_t*)0x7fff002005f8 = 0x0;
    *(uint8_t*)0x7fff002005f7 = 0x0;
    *(uint8_t*)0x7fff002005f6 = 0x0;
    *(uint8_t*)0x7fff002005f5 = 0x0;
    *(uint8_t*)0x7fff002005f4 = 0x0;
    *(uint8_t*)0x7fff002005f3 = 0x0;
    *(uint8_t*)0x7fff002005f2 = 0x0;
    *(uint8_t*)0x7fff002005f1 = 0x0;
    *(uint128_t*)0x7fff002005f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020060f = 0x0;
    *(uint8_t*)0x7fff0020060e = 0x0;
    *(uint8_t*)0x7fff0020060d = 0x0;
    *(uint8_t*)0x7fff0020060c = 0x0;
    *(uint8_t*)0x7fff0020060b = 0x0;
    *(uint8_t*)0x7fff0020060a = 0x0;
    *(uint8_t*)0x7fff00200609 = 0x0;
    *(uint8_t*)0x7fff00200608 = 0x0;
    *(uint8_t*)0x7fff00200607 = 0x0;
    *(uint8_t*)0x7fff00200606 = 0x0;
    *(uint8_t*)0x7fff00200605 = 0x0;
    *(uint8_t*)0x7fff00200604 = 0x0;
    *(uint8_t*)0x7fff00200603 = 0x0;
    *(uint8_t*)0x7fff00200602 = 0x0;
    *(uint8_t*)0x7fff00200601 = 0x0;
    *(uint128_t*)0x7fff00200600 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020061f = 0x0;
    *(uint8_t*)0x7fff0020061e = 0x0;
    *(uint8_t*)0x7fff0020061d = 0x0;
    *(uint8_t*)0x7fff0020061c = 0x0;
    *(uint8_t*)0x7fff0020061b = 0x0;
    *(uint8_t*)0x7fff0020061a = 0x0;
    *(uint8_t*)0x7fff00200619 = 0x0;
    *(uint8_t*)0x7fff00200618 = 0x0;
    *(uint8_t*)0x7fff00200617 = 0x0;
    *(uint8_t*)0x7fff00200616 = 0x0;
    *(uint8_t*)0x7fff00200615 = 0x0;
    *(uint8_t*)0x7fff00200614 = 0x0;
    *(uint8_t*)0x7fff00200613 = 0x0;
    *(uint8_t*)0x7fff00200612 = 0x0;
    *(uint8_t*)0x7fff00200611 = 0x0;
    *(uint128_t*)0x7fff00200610 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020062f = 0x0;
    *(uint8_t*)0x7fff0020062e = 0x0;
    *(uint8_t*)0x7fff0020062d = 0x0;
    *(uint8_t*)0x7fff0020062c = 0x0;
    *(uint8_t*)0x7fff0020062b = 0x0;
    *(uint8_t*)0x7fff0020062a = 0x0;
    *(uint8_t*)0x7fff00200629 = 0x0;
    *(uint8_t*)0x7fff00200628 = 0x0;
    *(uint8_t*)0x7fff00200627 = 0x0;
    *(uint8_t*)0x7fff00200626 = 0x0;
    *(uint8_t*)0x7fff00200625 = 0x0;
    *(uint8_t*)0x7fff00200624 = 0x0;
    *(uint8_t*)0x7fff00200623 = 0x0;
    *(uint8_t*)0x7fff00200622 = 0x0;
    *(uint8_t*)0x7fff00200621 = 0x0;
    *(uint128_t*)0x7fff00200620 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020063f = 0x0;
    *(uint8_t*)0x7fff0020063e = 0x0;
    *(uint8_t*)0x7fff0020063d = 0x0;
    *(uint8_t*)0x7fff0020063c = 0x0;
    *(uint8_t*)0x7fff0020063b = 0x0;
    *(uint8_t*)0x7fff0020063a = 0x0;
    *(uint8_t*)0x7fff00200639 = 0x0;
    *(uint8_t*)0x7fff00200638 = 0x0;
    *(uint8_t*)0x7fff00200637 = 0x0;
    *(uint8_t*)0x7fff00200636 = 0x0;
    *(uint8_t*)0x7fff00200635 = 0x0;
    *(uint8_t*)0x7fff00200634 = 0x0;
    *(uint8_t*)0x7fff00200633 = 0x0;
    *(uint8_t*)0x7fff00200632 = 0x0;
    *(uint8_t*)0x7fff00200631 = 0x0;
    *(uint128_t*)0x7fff00200630 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020064f = 0x0;
    *(uint8_t*)0x7fff0020064e = 0x0;
    *(uint8_t*)0x7fff0020064d = 0x0;
    *(uint8_t*)0x7fff0020064c = 0x0;
    *(uint8_t*)0x7fff0020064b = 0x0;
    *(uint8_t*)0x7fff0020064a = 0x0;
    *(uint8_t*)0x7fff00200649 = 0x0;
    *(uint8_t*)0x7fff00200648 = 0x0;
    *(uint8_t*)0x7fff00200647 = 0x0;
    *(uint8_t*)0x7fff00200646 = 0x0;
    *(uint8_t*)0x7fff00200645 = 0x0;
    *(uint8_t*)0x7fff00200644 = 0x0;
    *(uint8_t*)0x7fff00200643 = 0x0;
    *(uint8_t*)0x7fff00200642 = 0x0;
    *(uint8_t*)0x7fff00200641 = 0x0;
    *(uint128_t*)0x7fff00200640 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020065f = 0x0;
    *(uint8_t*)0x7fff0020065e = 0x0;
    *(uint8_t*)0x7fff0020065d = 0x0;
    *(uint8_t*)0x7fff0020065c = 0x0;
    *(uint8_t*)0x7fff0020065b = 0x0;
    *(uint8_t*)0x7fff0020065a = 0x0;
    *(uint8_t*)0x7fff00200659 = 0x0;
    *(uint8_t*)0x7fff00200658 = 0x0;
    *(uint8_t*)0x7fff00200657 = 0x0;
    *(uint8_t*)0x7fff00200656 = 0x0;
    *(uint8_t*)0x7fff00200655 = 0x0;
    *(uint8_t*)0x7fff00200654 = 0x0;
    *(uint8_t*)0x7fff00200653 = 0x0;
    *(uint8_t*)0x7fff00200652 = 0x0;
    *(uint8_t*)0x7fff00200651 = 0x0;
    *(uint128_t*)0x7fff00200650 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020066f = 0x0;
    *(uint8_t*)0x7fff0020066e = 0x0;
    *(uint8_t*)0x7fff0020066d = 0x0;
    *(uint8_t*)0x7fff0020066c = 0x0;
    *(uint8_t*)0x7fff0020066b = 0x0;
    *(uint8_t*)0x7fff0020066a = 0x0;
    *(uint8_t*)0x7fff00200669 = 0x0;
    *(uint8_t*)0x7fff00200668 = 0x0;
    *(uint8_t*)0x7fff00200667 = 0x0;
    *(uint8_t*)0x7fff00200666 = 0x0;
    *(uint8_t*)0x7fff00200665 = 0x0;
    *(uint8_t*)0x7fff00200664 = 0x0;
    *(uint8_t*)0x7fff00200663 = 0x0;
    *(uint8_t*)0x7fff00200662 = 0x0;
    *(uint8_t*)0x7fff00200661 = 0x0;
    *(uint128_t*)0x7fff00200660 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t479;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020067f = 0x0;
    *(uint8_t*)0x7fff0020067e = 0x0;
    *(uint8_t*)0x7fff0020067d = 0x0;
    *(uint8_t*)0x7fff0020067c = 0x0;
    *(uint8_t*)0x7fff0020067b = 0x0;
    *(uint8_t*)0x7fff0020067a = 0x0;
    *(uint8_t*)0x7fff00200679 = 0x0;
    *(uint8_t*)0x7fff00200678 = 0x0;
    *(uint8_t*)0x7fff00200677 = 0x0;
    *(uint8_t*)0x7fff00200676 = 0x0;
    *(uint8_t*)0x7fff00200675 = 0x0;
    *(uint8_t*)0x7fff00200674 = 0x0;
    *(uint8_t*)0x7fff00200673 = 0x0;
    *(uint8_t*)0x7fff00200672 = 0x0;
    *(uint8_t*)0x7fff00200671 = 0x0;
    *(uint128_t*)0x7fff00200670 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020068f = 0x0;
    *(uint8_t*)0x7fff0020068e = 0x0;
    *(uint8_t*)0x7fff0020068d = 0x0;
    *(uint8_t*)0x7fff0020068c = 0x0;
    *(uint8_t*)0x7fff0020068b = 0x0;
    *(uint8_t*)0x7fff0020068a = 0x0;
    *(uint8_t*)0x7fff00200689 = 0x0;
    *(uint8_t*)0x7fff00200688 = 0x0;
    *(uint8_t*)0x7fff00200687 = 0x0;
    *(uint8_t*)0x7fff00200686 = 0x0;
    *(uint8_t*)0x7fff00200685 = 0x0;
    *(uint8_t*)0x7fff00200684 = 0x0;
    *(uint8_t*)0x7fff00200683 = 0x0;
    *(uint8_t*)0x7fff00200682 = 0x0;
    *(uint8_t*)0x7fff00200681 = 0x0;
    *(uint128_t*)0x7fff00200680 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020069f = 0x0;
    *(uint8_t*)0x7fff0020069e = 0x0;
    *(uint8_t*)0x7fff0020069d = 0x0;
    *(uint8_t*)0x7fff0020069c = 0x0;
    *(uint8_t*)0x7fff0020069b = 0x0;
    *(uint8_t*)0x7fff0020069a = 0x0;
    *(uint8_t*)0x7fff00200699 = 0x0;
    *(uint8_t*)0x7fff00200698 = 0x0;
    *(uint8_t*)0x7fff00200697 = 0x0;
    *(uint8_t*)0x7fff00200696 = 0x0;
    *(uint8_t*)0x7fff00200695 = 0x0;
    *(uint8_t*)0x7fff00200694 = 0x0;
    *(uint8_t*)0x7fff00200693 = 0x0;
    *(uint8_t*)0x7fff00200692 = 0x0;
    *(uint8_t*)0x7fff00200691 = 0x0;
    *(uint128_t*)0x7fff00200690 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002006af = 0x0;
    *(uint8_t*)0x7fff002006ae = 0x0;
    *(uint8_t*)0x7fff002006ad = 0x0;
    *(uint8_t*)0x7fff002006ac = 0x0;
    *(uint8_t*)0x7fff002006ab = 0x0;
    *(uint8_t*)0x7fff002006aa = 0x0;
    *(uint8_t*)0x7fff002006a9 = 0x0;
    *(uint8_t*)0x7fff002006a8 = 0x0;
    *(uint8_t*)0x7fff002006a7 = 0x0;
    *(uint8_t*)0x7fff002006a6 = 0x0;
    *(uint8_t*)0x7fff002006a5 = 0x0;
    *(uint8_t*)0x7fff002006a4 = 0x0;
    *(uint8_t*)0x7fff002006a3 = 0x0;
    *(uint8_t*)0x7fff002006a2 = 0x0;
    *(uint8_t*)0x7fff002006a1 = 0x0;
    *(uint128_t*)0x7fff002006a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002006bf = 0x0;
    *(uint8_t*)0x7fff002006be = 0x0;
    *(uint8_t*)0x7fff002006bd = 0x0;
    *(uint8_t*)0x7fff002006bc = 0x0;
    *(uint8_t*)0x7fff002006bb = 0x0;
    *(uint8_t*)0x7fff002006ba = 0x0;
    *(uint8_t*)0x7fff002006b9 = 0x0;
    *(uint8_t*)0x7fff002006b8 = 0x0;
    *(uint8_t*)0x7fff002006b7 = 0x0;
    *(uint8_t*)0x7fff002006b6 = 0x0;
    *(uint8_t*)0x7fff002006b5 = 0x0;
    *(uint8_t*)0x7fff002006b4 = 0x0;
    *(uint8_t*)0x7fff002006b3 = 0x0;
    *(uint8_t*)0x7fff002006b2 = 0x0;
    *(uint8_t*)0x7fff002006b1 = 0x0;
    *(uint128_t*)0x7fff002006b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002006cf = 0x0;
    *(uint8_t*)0x7fff002006ce = 0x0;
    *(uint8_t*)0x7fff002006cd = 0x0;
    *(uint8_t*)0x7fff002006cc = 0x0;
    *(uint8_t*)0x7fff002006cb = 0x0;
    *(uint8_t*)0x7fff002006ca = 0x0;
    *(uint8_t*)0x7fff002006c9 = 0x0;
    *(uint8_t*)0x7fff002006c8 = 0x0;
    *(uint8_t*)0x7fff002006c7 = 0x0;
    *(uint8_t*)0x7fff002006c6 = 0x0;
    *(uint8_t*)0x7fff002006c5 = 0x0;
    *(uint8_t*)0x7fff002006c4 = 0x0;
    *(uint8_t*)0x7fff002006c3 = 0x0;
    *(uint8_t*)0x7fff002006c2 = 0x0;
    *(uint8_t*)0x7fff002006c1 = 0x0;
    *(uint128_t*)0x7fff002006c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002006df = 0x0;
    *(uint8_t*)0x7fff002006de = 0x0;
    *(uint8_t*)0x7fff002006dd = 0x0;
    *(uint8_t*)0x7fff002006dc = 0x0;
    *(uint8_t*)0x7fff002006db = 0x0;
    *(uint8_t*)0x7fff002006da = 0x0;
    *(uint8_t*)0x7fff002006d9 = 0x0;
    *(uint8_t*)0x7fff002006d8 = 0x0;
    *(uint8_t*)0x7fff002006d7 = 0x0;
    *(uint8_t*)0x7fff002006d6 = 0x0;
    *(uint8_t*)0x7fff002006d5 = 0x0;
    *(uint8_t*)0x7fff002006d4 = 0x0;
    *(uint8_t*)0x7fff002006d3 = 0x0;
    *(uint8_t*)0x7fff002006d2 = 0x0;
    *(uint8_t*)0x7fff002006d1 = 0x0;
    *(uint128_t*)0x7fff002006d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002006ef = 0x0;
    *(uint8_t*)0x7fff002006ee = 0x0;
    *(uint8_t*)0x7fff002006ed = 0x0;
    *(uint8_t*)0x7fff002006ec = 0x0;
    *(uint8_t*)0x7fff002006eb = 0x0;
    *(uint8_t*)0x7fff002006ea = 0x0;
    *(uint8_t*)0x7fff002006e9 = 0x0;
    *(uint8_t*)0x7fff002006e8 = 0x0;
    *(uint8_t*)0x7fff002006e7 = 0x0;
    *(uint8_t*)0x7fff002006e6 = 0x0;
    *(uint8_t*)0x7fff002006e5 = 0x0;
    *(uint8_t*)0x7fff002006e4 = 0x0;
    *(uint8_t*)0x7fff002006e3 = 0x0;
    *(uint8_t*)0x7fff002006e2 = 0x0;
    *(uint8_t*)0x7fff002006e1 = 0x0;
    *(uint128_t*)0x7fff002006e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t480;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002006ff = 0x0;
    *(uint8_t*)0x7fff002006fe = 0x0;
    *(uint8_t*)0x7fff002006fd = 0x0;
    *(uint8_t*)0x7fff002006fc = 0x0;
    *(uint8_t*)0x7fff002006fb = 0x0;
    *(uint8_t*)0x7fff002006fa = 0x0;
    *(uint8_t*)0x7fff002006f9 = 0x0;
    *(uint8_t*)0x7fff002006f8 = 0x0;
    *(uint8_t*)0x7fff002006f7 = 0x0;
    *(uint8_t*)0x7fff002006f6 = 0x0;
    *(uint8_t*)0x7fff002006f5 = 0x0;
    *(uint8_t*)0x7fff002006f4 = 0x0;
    *(uint8_t*)0x7fff002006f3 = 0x0;
    *(uint8_t*)0x7fff002006f2 = 0x0;
    *(uint8_t*)0x7fff002006f1 = 0x0;
    *(uint128_t*)0x7fff002006f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020070f = 0x0;
    *(uint8_t*)0x7fff0020070e = 0x0;
    *(uint8_t*)0x7fff0020070d = 0x0;
    *(uint8_t*)0x7fff0020070c = 0x0;
    *(uint8_t*)0x7fff0020070b = 0x0;
    *(uint8_t*)0x7fff0020070a = 0x0;
    *(uint8_t*)0x7fff00200709 = 0x0;
    *(uint8_t*)0x7fff00200708 = 0x0;
    *(uint8_t*)0x7fff00200707 = 0x0;
    *(uint8_t*)0x7fff00200706 = 0x0;
    *(uint8_t*)0x7fff00200705 = 0x0;
    *(uint8_t*)0x7fff00200704 = 0x0;
    *(uint8_t*)0x7fff00200703 = 0x0;
    *(uint8_t*)0x7fff00200702 = 0x0;
    *(uint8_t*)0x7fff00200701 = 0x0;
    *(uint128_t*)0x7fff00200700 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020071f = 0x0;
    *(uint8_t*)0x7fff0020071e = 0x0;
    *(uint8_t*)0x7fff0020071d = 0x0;
    *(uint8_t*)0x7fff0020071c = 0x0;
    *(uint8_t*)0x7fff0020071b = 0x0;
    *(uint8_t*)0x7fff0020071a = 0x0;
    *(uint8_t*)0x7fff00200719 = 0x0;
    *(uint8_t*)0x7fff00200718 = 0x0;
    *(uint8_t*)0x7fff00200717 = 0x0;
    *(uint8_t*)0x7fff00200716 = 0x0;
    *(uint8_t*)0x7fff00200715 = 0x0;
    *(uint8_t*)0x7fff00200714 = 0x0;
    *(uint8_t*)0x7fff00200713 = 0x0;
    *(uint8_t*)0x7fff00200712 = 0x0;
    *(uint8_t*)0x7fff00200711 = 0x0;
    *(uint128_t*)0x7fff00200710 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020072f = 0x0;
    *(uint8_t*)0x7fff0020072e = 0x0;
    *(uint8_t*)0x7fff0020072d = 0x0;
    *(uint8_t*)0x7fff0020072c = 0x0;
    *(uint8_t*)0x7fff0020072b = 0x0;
    *(uint8_t*)0x7fff0020072a = 0x0;
    *(uint8_t*)0x7fff00200729 = 0x0;
    *(uint8_t*)0x7fff00200728 = 0x0;
    *(uint8_t*)0x7fff00200727 = 0x0;
    *(uint8_t*)0x7fff00200726 = 0x0;
    *(uint8_t*)0x7fff00200725 = 0x0;
    *(uint8_t*)0x7fff00200724 = 0x0;
    *(uint8_t*)0x7fff00200723 = 0x0;
    *(uint8_t*)0x7fff00200722 = 0x0;
    *(uint8_t*)0x7fff00200721 = 0x0;
    *(uint128_t*)0x7fff00200720 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020073f = 0x0;
    *(uint8_t*)0x7fff0020073e = 0x0;
    *(uint8_t*)0x7fff0020073d = 0x0;
    *(uint8_t*)0x7fff0020073c = 0x0;
    *(uint8_t*)0x7fff0020073b = 0x0;
    *(uint8_t*)0x7fff0020073a = 0x0;
    *(uint8_t*)0x7fff00200739 = 0x0;
    *(uint8_t*)0x7fff00200738 = 0x0;
    *(uint8_t*)0x7fff00200737 = 0x0;
    *(uint8_t*)0x7fff00200736 = 0x0;
    *(uint8_t*)0x7fff00200735 = 0x0;
    *(uint8_t*)0x7fff00200734 = 0x0;
    *(uint8_t*)0x7fff00200733 = 0x0;
    *(uint8_t*)0x7fff00200732 = 0x0;
    *(uint8_t*)0x7fff00200731 = 0x0;
    *(uint128_t*)0x7fff00200730 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020074f = 0x0;
    *(uint8_t*)0x7fff0020074e = 0x0;
    *(uint8_t*)0x7fff0020074d = 0x0;
    *(uint8_t*)0x7fff0020074c = 0x0;
    *(uint8_t*)0x7fff0020074b = 0x0;
    *(uint8_t*)0x7fff0020074a = 0x0;
    *(uint8_t*)0x7fff00200749 = 0x0;
    *(uint8_t*)0x7fff00200748 = 0x0;
    *(uint8_t*)0x7fff00200747 = 0x0;
    *(uint8_t*)0x7fff00200746 = 0x0;
    *(uint8_t*)0x7fff00200745 = 0x0;
    *(uint8_t*)0x7fff00200744 = 0x0;
    *(uint8_t*)0x7fff00200743 = 0x0;
    *(uint8_t*)0x7fff00200742 = 0x0;
    *(uint8_t*)0x7fff00200741 = 0x0;
    *(uint128_t*)0x7fff00200740 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020075f = 0x0;
    *(uint8_t*)0x7fff0020075e = 0x0;
    *(uint8_t*)0x7fff0020075d = 0x0;
    *(uint8_t*)0x7fff0020075c = 0x0;
    *(uint8_t*)0x7fff0020075b = 0x0;
    *(uint8_t*)0x7fff0020075a = 0x0;
    *(uint8_t*)0x7fff00200759 = 0x0;
    *(uint8_t*)0x7fff00200758 = 0x0;
    *(uint8_t*)0x7fff00200757 = 0x0;
    *(uint8_t*)0x7fff00200756 = 0x0;
    *(uint8_t*)0x7fff00200755 = 0x0;
    *(uint8_t*)0x7fff00200754 = 0x0;
    *(uint8_t*)0x7fff00200753 = 0x0;
    *(uint8_t*)0x7fff00200752 = 0x0;
    *(uint8_t*)0x7fff00200751 = 0x0;
    *(uint128_t*)0x7fff00200750 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020076f = 0x0;
    *(uint8_t*)0x7fff0020076e = 0x0;
    *(uint8_t*)0x7fff0020076d = 0x0;
    *(uint8_t*)0x7fff0020076c = 0x0;
    *(uint8_t*)0x7fff0020076b = 0x0;
    *(uint8_t*)0x7fff0020076a = 0x0;
    *(uint8_t*)0x7fff00200769 = 0x0;
    *(uint8_t*)0x7fff00200768 = 0x0;
    *(uint8_t*)0x7fff00200767 = 0x0;
    *(uint8_t*)0x7fff00200766 = 0x0;
    *(uint8_t*)0x7fff00200765 = 0x0;
    *(uint8_t*)0x7fff00200764 = 0x0;
    *(uint8_t*)0x7fff00200763 = 0x0;
    *(uint8_t*)0x7fff00200762 = 0x0;
    *(uint8_t*)0x7fff00200761 = 0x0;
    *(uint128_t*)0x7fff00200760 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t481;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020077f = 0x0;
    *(uint8_t*)0x7fff0020077e = 0x0;
    *(uint8_t*)0x7fff0020077d = 0x0;
    *(uint8_t*)0x7fff0020077c = 0x0;
    *(uint8_t*)0x7fff0020077b = 0x0;
    *(uint8_t*)0x7fff0020077a = 0x0;
    *(uint8_t*)0x7fff00200779 = 0x0;
    *(uint8_t*)0x7fff00200778 = 0x0;
    *(uint8_t*)0x7fff00200777 = 0x0;
    *(uint8_t*)0x7fff00200776 = 0x0;
    *(uint8_t*)0x7fff00200775 = 0x0;
    *(uint8_t*)0x7fff00200774 = 0x0;
    *(uint8_t*)0x7fff00200773 = 0x0;
    *(uint8_t*)0x7fff00200772 = 0x0;
    *(uint8_t*)0x7fff00200771 = 0x0;
    *(uint128_t*)0x7fff00200770 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020078f = 0x0;
    *(uint8_t*)0x7fff0020078e = 0x0;
    *(uint8_t*)0x7fff0020078d = 0x0;
    *(uint8_t*)0x7fff0020078c = 0x0;
    *(uint8_t*)0x7fff0020078b = 0x0;
    *(uint8_t*)0x7fff0020078a = 0x0;
    *(uint8_t*)0x7fff00200789 = 0x0;
    *(uint8_t*)0x7fff00200788 = 0x0;
    *(uint8_t*)0x7fff00200787 = 0x0;
    *(uint8_t*)0x7fff00200786 = 0x0;
    *(uint8_t*)0x7fff00200785 = 0x0;
    *(uint8_t*)0x7fff00200784 = 0x0;
    *(uint8_t*)0x7fff00200783 = 0x0;
    *(uint8_t*)0x7fff00200782 = 0x0;
    *(uint8_t*)0x7fff00200781 = 0x0;
    *(uint128_t*)0x7fff00200780 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020079f = 0x0;
    *(uint8_t*)0x7fff0020079e = 0x0;
    *(uint8_t*)0x7fff0020079d = 0x0;
    *(uint8_t*)0x7fff0020079c = 0x0;
    *(uint8_t*)0x7fff0020079b = 0x0;
    *(uint8_t*)0x7fff0020079a = 0x0;
    *(uint8_t*)0x7fff00200799 = 0x0;
    *(uint8_t*)0x7fff00200798 = 0x0;
    *(uint8_t*)0x7fff00200797 = 0x0;
    *(uint8_t*)0x7fff00200796 = 0x0;
    *(uint8_t*)0x7fff00200795 = 0x0;
    *(uint8_t*)0x7fff00200794 = 0x0;
    *(uint8_t*)0x7fff00200793 = 0x0;
    *(uint8_t*)0x7fff00200792 = 0x0;
    *(uint8_t*)0x7fff00200791 = 0x0;
    *(uint128_t*)0x7fff00200790 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002007af = 0x0;
    *(uint8_t*)0x7fff002007ae = 0x0;
    *(uint8_t*)0x7fff002007ad = 0x0;
    *(uint8_t*)0x7fff002007ac = 0x0;
    *(uint8_t*)0x7fff002007ab = 0x0;
    *(uint8_t*)0x7fff002007aa = 0x0;
    *(uint8_t*)0x7fff002007a9 = 0x0;
    *(uint8_t*)0x7fff002007a8 = 0x0;
    *(uint8_t*)0x7fff002007a7 = 0x0;
    *(uint8_t*)0x7fff002007a6 = 0x0;
    *(uint8_t*)0x7fff002007a5 = 0x0;
    *(uint8_t*)0x7fff002007a4 = 0x0;
    *(uint8_t*)0x7fff002007a3 = 0x0;
    *(uint8_t*)0x7fff002007a2 = 0x0;
    *(uint8_t*)0x7fff002007a1 = 0x0;
    *(uint128_t*)0x7fff002007a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002007bf = 0x0;
    *(uint8_t*)0x7fff002007be = 0x0;
    *(uint8_t*)0x7fff002007bd = 0x0;
    *(uint8_t*)0x7fff002007bc = 0x0;
    *(uint8_t*)0x7fff002007bb = 0x0;
    *(uint8_t*)0x7fff002007ba = 0x0;
    *(uint8_t*)0x7fff002007b9 = 0x0;
    *(uint8_t*)0x7fff002007b8 = 0x0;
    *(uint8_t*)0x7fff002007b7 = 0x0;
    *(uint8_t*)0x7fff002007b6 = 0x0;
    *(uint8_t*)0x7fff002007b5 = 0x0;
    *(uint8_t*)0x7fff002007b4 = 0x0;
    *(uint8_t*)0x7fff002007b3 = 0x0;
    *(uint8_t*)0x7fff002007b2 = 0x0;
    *(uint8_t*)0x7fff002007b1 = 0x0;
    *(uint128_t*)0x7fff002007b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002007cf = 0x0;
    *(uint8_t*)0x7fff002007ce = 0x0;
    *(uint8_t*)0x7fff002007cd = 0x0;
    *(uint8_t*)0x7fff002007cc = 0x0;
    *(uint8_t*)0x7fff002007cb = 0x0;
    *(uint8_t*)0x7fff002007ca = 0x0;
    *(uint8_t*)0x7fff002007c9 = 0x0;
    *(uint8_t*)0x7fff002007c8 = 0x0;
    *(uint8_t*)0x7fff002007c7 = 0x0;
    *(uint8_t*)0x7fff002007c6 = 0x0;
    *(uint8_t*)0x7fff002007c5 = 0x0;
    *(uint8_t*)0x7fff002007c4 = 0x0;
    *(uint8_t*)0x7fff002007c3 = 0x0;
    *(uint8_t*)0x7fff002007c2 = 0x0;
    *(uint8_t*)0x7fff002007c1 = 0x0;
    *(uint128_t*)0x7fff002007c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002007df = 0x0;
    *(uint8_t*)0x7fff002007de = 0x0;
    *(uint8_t*)0x7fff002007dd = 0x0;
    *(uint8_t*)0x7fff002007dc = 0x0;
    *(uint8_t*)0x7fff002007db = 0x0;
    *(uint8_t*)0x7fff002007da = 0x0;
    *(uint8_t*)0x7fff002007d9 = 0x0;
    *(uint8_t*)0x7fff002007d8 = 0x0;
    *(uint8_t*)0x7fff002007d7 = 0x0;
    *(uint8_t*)0x7fff002007d6 = 0x0;
    *(uint8_t*)0x7fff002007d5 = 0x0;
    *(uint8_t*)0x7fff002007d4 = 0x0;
    *(uint8_t*)0x7fff002007d3 = 0x0;
    *(uint8_t*)0x7fff002007d2 = 0x0;
    *(uint8_t*)0x7fff002007d1 = 0x0;
    *(uint128_t*)0x7fff002007d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002007ef = 0x0;
    *(uint8_t*)0x7fff002007ee = 0x0;
    *(uint8_t*)0x7fff002007ed = 0x0;
    *(uint8_t*)0x7fff002007ec = 0x0;
    *(uint8_t*)0x7fff002007eb = 0x0;
    *(uint8_t*)0x7fff002007ea = 0x0;
    *(uint8_t*)0x7fff002007e9 = 0x0;
    *(uint8_t*)0x7fff002007e8 = 0x0;
    *(uint8_t*)0x7fff002007e7 = 0x0;
    *(uint8_t*)0x7fff002007e6 = 0x0;
    *(uint8_t*)0x7fff002007e5 = 0x0;
    *(uint8_t*)0x7fff002007e4 = 0x0;
    *(uint8_t*)0x7fff002007e3 = 0x0;
    *(uint8_t*)0x7fff002007e2 = 0x0;
    *(uint8_t*)0x7fff002007e1 = 0x0;
    *(uint128_t*)0x7fff002007e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t482;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002007ff = 0x0;
    *(uint8_t*)0x7fff002007fe = 0x0;
    *(uint8_t*)0x7fff002007fd = 0x0;
    *(uint8_t*)0x7fff002007fc = 0x0;
    *(uint8_t*)0x7fff002007fb = 0x0;
    *(uint8_t*)0x7fff002007fa = 0x0;
    *(uint8_t*)0x7fff002007f9 = 0x0;
    *(uint8_t*)0x7fff002007f8 = 0x0;
    *(uint8_t*)0x7fff002007f7 = 0x0;
    *(uint8_t*)0x7fff002007f6 = 0x0;
    *(uint8_t*)0x7fff002007f5 = 0x0;
    *(uint8_t*)0x7fff002007f4 = 0x0;
    *(uint8_t*)0x7fff002007f3 = 0x0;
    *(uint8_t*)0x7fff002007f2 = 0x0;
    *(uint8_t*)0x7fff002007f1 = 0x0;
    *(uint128_t*)0x7fff002007f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020080f = 0x0;
    *(uint8_t*)0x7fff0020080e = 0x0;
    *(uint8_t*)0x7fff0020080d = 0x0;
    *(uint8_t*)0x7fff0020080c = 0x0;
    *(uint8_t*)0x7fff0020080b = 0x0;
    *(uint8_t*)0x7fff0020080a = 0x0;
    *(uint8_t*)0x7fff00200809 = 0x0;
    *(uint8_t*)0x7fff00200808 = 0x0;
    *(uint8_t*)0x7fff00200807 = 0x0;
    *(uint8_t*)0x7fff00200806 = 0x0;
    *(uint8_t*)0x7fff00200805 = 0x0;
    *(uint8_t*)0x7fff00200804 = 0x0;
    *(uint8_t*)0x7fff00200803 = 0x0;
    *(uint8_t*)0x7fff00200802 = 0x0;
    *(uint8_t*)0x7fff00200801 = 0x0;
    *(uint128_t*)0x7fff00200800 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020081f = 0x0;
    *(uint8_t*)0x7fff0020081e = 0x0;
    *(uint8_t*)0x7fff0020081d = 0x0;
    *(uint8_t*)0x7fff0020081c = 0x0;
    *(uint8_t*)0x7fff0020081b = 0x0;
    *(uint8_t*)0x7fff0020081a = 0x0;
    *(uint8_t*)0x7fff00200819 = 0x0;
    *(uint8_t*)0x7fff00200818 = 0x0;
    *(uint8_t*)0x7fff00200817 = 0x0;
    *(uint8_t*)0x7fff00200816 = 0x0;
    *(uint8_t*)0x7fff00200815 = 0x0;
    *(uint8_t*)0x7fff00200814 = 0x0;
    *(uint8_t*)0x7fff00200813 = 0x0;
    *(uint8_t*)0x7fff00200812 = 0x0;
    *(uint8_t*)0x7fff00200811 = 0x0;
    *(uint128_t*)0x7fff00200810 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020082f = 0x0;
    *(uint8_t*)0x7fff0020082e = 0x0;
    *(uint8_t*)0x7fff0020082d = 0x0;
    *(uint8_t*)0x7fff0020082c = 0x0;
    *(uint8_t*)0x7fff0020082b = 0x0;
    *(uint8_t*)0x7fff0020082a = 0x0;
    *(uint8_t*)0x7fff00200829 = 0x0;
    *(uint8_t*)0x7fff00200828 = 0x0;
    *(uint8_t*)0x7fff00200827 = 0x0;
    *(uint8_t*)0x7fff00200826 = 0x0;
    *(uint8_t*)0x7fff00200825 = 0x0;
    *(uint8_t*)0x7fff00200824 = 0x0;
    *(uint8_t*)0x7fff00200823 = 0x0;
    *(uint8_t*)0x7fff00200822 = 0x0;
    *(uint8_t*)0x7fff00200821 = 0x0;
    *(uint128_t*)0x7fff00200820 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020083f = 0x0;
    *(uint8_t*)0x7fff0020083e = 0x0;
    *(uint8_t*)0x7fff0020083d = 0x0;
    *(uint8_t*)0x7fff0020083c = 0x0;
    *(uint8_t*)0x7fff0020083b = 0x0;
    *(uint8_t*)0x7fff0020083a = 0x0;
    *(uint8_t*)0x7fff00200839 = 0x0;
    *(uint8_t*)0x7fff00200838 = 0x0;
    *(uint8_t*)0x7fff00200837 = 0x0;
    *(uint8_t*)0x7fff00200836 = 0x0;
    *(uint8_t*)0x7fff00200835 = 0x0;
    *(uint8_t*)0x7fff00200834 = 0x0;
    *(uint8_t*)0x7fff00200833 = 0x0;
    *(uint8_t*)0x7fff00200832 = 0x0;
    *(uint8_t*)0x7fff00200831 = 0x0;
    *(uint128_t*)0x7fff00200830 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020084f = 0x0;
    *(uint8_t*)0x7fff0020084e = 0x0;
    *(uint8_t*)0x7fff0020084d = 0x0;
    *(uint8_t*)0x7fff0020084c = 0x0;
    *(uint8_t*)0x7fff0020084b = 0x0;
    *(uint8_t*)0x7fff0020084a = 0x0;
    *(uint8_t*)0x7fff00200849 = 0x0;
    *(uint8_t*)0x7fff00200848 = 0x0;
    *(uint8_t*)0x7fff00200847 = 0x0;
    *(uint8_t*)0x7fff00200846 = 0x0;
    *(uint8_t*)0x7fff00200845 = 0x0;
    *(uint8_t*)0x7fff00200844 = 0x0;
    *(uint8_t*)0x7fff00200843 = 0x0;
    *(uint8_t*)0x7fff00200842 = 0x0;
    *(uint8_t*)0x7fff00200841 = 0x0;
    *(uint128_t*)0x7fff00200840 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020085f = 0x0;
    *(uint8_t*)0x7fff0020085e = 0x0;
    *(uint8_t*)0x7fff0020085d = 0x0;
    *(uint8_t*)0x7fff0020085c = 0x0;
    *(uint8_t*)0x7fff0020085b = 0x0;
    *(uint8_t*)0x7fff0020085a = 0x0;
    *(uint8_t*)0x7fff00200859 = 0x0;
    *(uint8_t*)0x7fff00200858 = 0x0;
    *(uint8_t*)0x7fff00200857 = 0x0;
    *(uint8_t*)0x7fff00200856 = 0x0;
    *(uint8_t*)0x7fff00200855 = 0x0;
    *(uint8_t*)0x7fff00200854 = 0x0;
    *(uint8_t*)0x7fff00200853 = 0x0;
    *(uint8_t*)0x7fff00200852 = 0x0;
    *(uint8_t*)0x7fff00200851 = 0x0;
    *(uint128_t*)0x7fff00200850 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020086f = 0x0;
    *(uint8_t*)0x7fff0020086e = 0x0;
    *(uint8_t*)0x7fff0020086d = 0x0;
    *(uint8_t*)0x7fff0020086c = 0x0;
    *(uint8_t*)0x7fff0020086b = 0x0;
    *(uint8_t*)0x7fff0020086a = 0x0;
    *(uint8_t*)0x7fff00200869 = 0x0;
    *(uint8_t*)0x7fff00200868 = 0x0;
    *(uint8_t*)0x7fff00200867 = 0x0;
    *(uint8_t*)0x7fff00200866 = 0x0;
    *(uint8_t*)0x7fff00200865 = 0x0;
    *(uint8_t*)0x7fff00200864 = 0x0;
    *(uint8_t*)0x7fff00200863 = 0x0;
    *(uint8_t*)0x7fff00200862 = 0x0;
    *(uint8_t*)0x7fff00200861 = 0x0;
    *(uint128_t*)0x7fff00200860 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t483;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020087f = 0x0;
    *(uint8_t*)0x7fff0020087e = 0x0;
    *(uint8_t*)0x7fff0020087d = 0x0;
    *(uint8_t*)0x7fff0020087c = 0x0;
    *(uint8_t*)0x7fff0020087b = 0x0;
    *(uint8_t*)0x7fff0020087a = 0x0;
    *(uint8_t*)0x7fff00200879 = 0x0;
    *(uint8_t*)0x7fff00200878 = 0x0;
    *(uint8_t*)0x7fff00200877 = 0x0;
    *(uint8_t*)0x7fff00200876 = 0x0;
    *(uint8_t*)0x7fff00200875 = 0x0;
    *(uint8_t*)0x7fff00200874 = 0x0;
    *(uint8_t*)0x7fff00200873 = 0x0;
    *(uint8_t*)0x7fff00200872 = 0x0;
    *(uint8_t*)0x7fff00200871 = 0x0;
    *(uint128_t*)0x7fff00200870 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020088f = 0x0;
    *(uint8_t*)0x7fff0020088e = 0x0;
    *(uint8_t*)0x7fff0020088d = 0x0;
    *(uint8_t*)0x7fff0020088c = 0x0;
    *(uint8_t*)0x7fff0020088b = 0x0;
    *(uint8_t*)0x7fff0020088a = 0x0;
    *(uint8_t*)0x7fff00200889 = 0x0;
    *(uint8_t*)0x7fff00200888 = 0x0;
    *(uint8_t*)0x7fff00200887 = 0x0;
    *(uint8_t*)0x7fff00200886 = 0x0;
    *(uint8_t*)0x7fff00200885 = 0x0;
    *(uint8_t*)0x7fff00200884 = 0x0;
    *(uint8_t*)0x7fff00200883 = 0x0;
    *(uint8_t*)0x7fff00200882 = 0x0;
    *(uint8_t*)0x7fff00200881 = 0x0;
    *(uint128_t*)0x7fff00200880 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020089f = 0x0;
    *(uint8_t*)0x7fff0020089e = 0x0;
    *(uint8_t*)0x7fff0020089d = 0x0;
    *(uint8_t*)0x7fff0020089c = 0x0;
    *(uint8_t*)0x7fff0020089b = 0x0;
    *(uint8_t*)0x7fff0020089a = 0x0;
    *(uint8_t*)0x7fff00200899 = 0x0;
    *(uint8_t*)0x7fff00200898 = 0x0;
    *(uint8_t*)0x7fff00200897 = 0x0;
    *(uint8_t*)0x7fff00200896 = 0x0;
    *(uint8_t*)0x7fff00200895 = 0x0;
    *(uint8_t*)0x7fff00200894 = 0x0;
    *(uint8_t*)0x7fff00200893 = 0x0;
    *(uint8_t*)0x7fff00200892 = 0x0;
    *(uint8_t*)0x7fff00200891 = 0x0;
    *(uint128_t*)0x7fff00200890 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002008af = 0x0;
    *(uint8_t*)0x7fff002008ae = 0x0;
    *(uint8_t*)0x7fff002008ad = 0x0;
    *(uint8_t*)0x7fff002008ac = 0x0;
    *(uint8_t*)0x7fff002008ab = 0x0;
    *(uint8_t*)0x7fff002008aa = 0x0;
    *(uint8_t*)0x7fff002008a9 = 0x0;
    *(uint8_t*)0x7fff002008a8 = 0x0;
    *(uint8_t*)0x7fff002008a7 = 0x0;
    *(uint8_t*)0x7fff002008a6 = 0x0;
    *(uint8_t*)0x7fff002008a5 = 0x0;
    *(uint8_t*)0x7fff002008a4 = 0x0;
    *(uint8_t*)0x7fff002008a3 = 0x0;
    *(uint8_t*)0x7fff002008a2 = 0x0;
    *(uint8_t*)0x7fff002008a1 = 0x0;
    *(uint128_t*)0x7fff002008a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002008bf = 0x0;
    *(uint8_t*)0x7fff002008be = 0x0;
    *(uint8_t*)0x7fff002008bd = 0x0;
    *(uint8_t*)0x7fff002008bc = 0x0;
    *(uint8_t*)0x7fff002008bb = 0x0;
    *(uint8_t*)0x7fff002008ba = 0x0;
    *(uint8_t*)0x7fff002008b9 = 0x0;
    *(uint8_t*)0x7fff002008b8 = 0x0;
    *(uint8_t*)0x7fff002008b7 = 0x0;
    *(uint8_t*)0x7fff002008b6 = 0x0;
    *(uint8_t*)0x7fff002008b5 = 0x0;
    *(uint8_t*)0x7fff002008b4 = 0x0;
    *(uint8_t*)0x7fff002008b3 = 0x0;
    *(uint8_t*)0x7fff002008b2 = 0x0;
    *(uint8_t*)0x7fff002008b1 = 0x0;
    *(uint128_t*)0x7fff002008b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002008cf = 0x0;
    *(uint8_t*)0x7fff002008ce = 0x0;
    *(uint8_t*)0x7fff002008cd = 0x0;
    *(uint8_t*)0x7fff002008cc = 0x0;
    *(uint8_t*)0x7fff002008cb = 0x0;
    *(uint8_t*)0x7fff002008ca = 0x0;
    *(uint8_t*)0x7fff002008c9 = 0x0;
    *(uint8_t*)0x7fff002008c8 = 0x0;
    *(uint8_t*)0x7fff002008c7 = 0x0;
    *(uint8_t*)0x7fff002008c6 = 0x0;
    *(uint8_t*)0x7fff002008c5 = 0x0;
    *(uint8_t*)0x7fff002008c4 = 0x0;
    *(uint8_t*)0x7fff002008c3 = 0x0;
    *(uint8_t*)0x7fff002008c2 = 0x0;
    *(uint8_t*)0x7fff002008c1 = 0x0;
    *(uint128_t*)0x7fff002008c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002008df = 0x0;
    *(uint8_t*)0x7fff002008de = 0x0;
    *(uint8_t*)0x7fff002008dd = 0x0;
    *(uint8_t*)0x7fff002008dc = 0x0;
    *(uint8_t*)0x7fff002008db = 0x0;
    *(uint8_t*)0x7fff002008da = 0x0;
    *(uint8_t*)0x7fff002008d9 = 0x0;
    *(uint8_t*)0x7fff002008d8 = 0x0;
    *(uint8_t*)0x7fff002008d7 = 0x0;
    *(uint8_t*)0x7fff002008d6 = 0x0;
    *(uint8_t*)0x7fff002008d5 = 0x0;
    *(uint8_t*)0x7fff002008d4 = 0x0;
    *(uint8_t*)0x7fff002008d3 = 0x0;
    *(uint8_t*)0x7fff002008d2 = 0x0;
    *(uint8_t*)0x7fff002008d1 = 0x0;
    *(uint128_t*)0x7fff002008d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002008ef = 0x0;
    *(uint8_t*)0x7fff002008ee = 0x0;
    *(uint8_t*)0x7fff002008ed = 0x0;
    *(uint8_t*)0x7fff002008ec = 0x0;
    *(uint8_t*)0x7fff002008eb = 0x0;
    *(uint8_t*)0x7fff002008ea = 0x0;
    *(uint8_t*)0x7fff002008e9 = 0x0;
    *(uint8_t*)0x7fff002008e8 = 0x0;
    *(uint8_t*)0x7fff002008e7 = 0x0;
    *(uint8_t*)0x7fff002008e6 = 0x0;
    *(uint8_t*)0x7fff002008e5 = 0x0;
    *(uint8_t*)0x7fff002008e4 = 0x0;
    *(uint8_t*)0x7fff002008e3 = 0x0;
    *(uint8_t*)0x7fff002008e2 = 0x0;
    *(uint8_t*)0x7fff002008e1 = 0x0;
    *(uint128_t*)0x7fff002008e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t484;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002008ff = 0x0;
    *(uint8_t*)0x7fff002008fe = 0x0;
    *(uint8_t*)0x7fff002008fd = 0x0;
    *(uint8_t*)0x7fff002008fc = 0x0;
    *(uint8_t*)0x7fff002008fb = 0x0;
    *(uint8_t*)0x7fff002008fa = 0x0;
    *(uint8_t*)0x7fff002008f9 = 0x0;
    *(uint8_t*)0x7fff002008f8 = 0x0;
    *(uint8_t*)0x7fff002008f7 = 0x0;
    *(uint8_t*)0x7fff002008f6 = 0x0;
    *(uint8_t*)0x7fff002008f5 = 0x0;
    *(uint8_t*)0x7fff002008f4 = 0x0;
    *(uint8_t*)0x7fff002008f3 = 0x0;
    *(uint8_t*)0x7fff002008f2 = 0x0;
    *(uint8_t*)0x7fff002008f1 = 0x0;
    *(uint128_t*)0x7fff002008f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020090f = 0x0;
    *(uint8_t*)0x7fff0020090e = 0x0;
    *(uint8_t*)0x7fff0020090d = 0x0;
    *(uint8_t*)0x7fff0020090c = 0x0;
    *(uint8_t*)0x7fff0020090b = 0x0;
    *(uint8_t*)0x7fff0020090a = 0x0;
    *(uint8_t*)0x7fff00200909 = 0x0;
    *(uint8_t*)0x7fff00200908 = 0x0;
    *(uint8_t*)0x7fff00200907 = 0x0;
    *(uint8_t*)0x7fff00200906 = 0x0;
    *(uint8_t*)0x7fff00200905 = 0x0;
    *(uint8_t*)0x7fff00200904 = 0x0;
    *(uint8_t*)0x7fff00200903 = 0x0;
    *(uint8_t*)0x7fff00200902 = 0x0;
    *(uint8_t*)0x7fff00200901 = 0x0;
    *(uint128_t*)0x7fff00200900 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020091f = 0x0;
    *(uint8_t*)0x7fff0020091e = 0x0;
    *(uint8_t*)0x7fff0020091d = 0x0;
    *(uint8_t*)0x7fff0020091c = 0x0;
    *(uint8_t*)0x7fff0020091b = 0x0;
    *(uint8_t*)0x7fff0020091a = 0x0;
    *(uint8_t*)0x7fff00200919 = 0x0;
    *(uint8_t*)0x7fff00200918 = 0x0;
    *(uint8_t*)0x7fff00200917 = 0x0;
    *(uint8_t*)0x7fff00200916 = 0x0;
    *(uint8_t*)0x7fff00200915 = 0x0;
    *(uint8_t*)0x7fff00200914 = 0x0;
    *(uint8_t*)0x7fff00200913 = 0x0;
    *(uint8_t*)0x7fff00200912 = 0x0;
    *(uint8_t*)0x7fff00200911 = 0x0;
    *(uint128_t*)0x7fff00200910 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020092f = 0x0;
    *(uint8_t*)0x7fff0020092e = 0x0;
    *(uint8_t*)0x7fff0020092d = 0x0;
    *(uint8_t*)0x7fff0020092c = 0x0;
    *(uint8_t*)0x7fff0020092b = 0x0;
    *(uint8_t*)0x7fff0020092a = 0x0;
    *(uint8_t*)0x7fff00200929 = 0x0;
    *(uint8_t*)0x7fff00200928 = 0x0;
    *(uint8_t*)0x7fff00200927 = 0x0;
    *(uint8_t*)0x7fff00200926 = 0x0;
    *(uint8_t*)0x7fff00200925 = 0x0;
    *(uint8_t*)0x7fff00200924 = 0x0;
    *(uint8_t*)0x7fff00200923 = 0x0;
    *(uint8_t*)0x7fff00200922 = 0x0;
    *(uint8_t*)0x7fff00200921 = 0x0;
    *(uint128_t*)0x7fff00200920 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020093f = 0x0;
    *(uint8_t*)0x7fff0020093e = 0x0;
    *(uint8_t*)0x7fff0020093d = 0x0;
    *(uint8_t*)0x7fff0020093c = 0x0;
    *(uint8_t*)0x7fff0020093b = 0x0;
    *(uint8_t*)0x7fff0020093a = 0x0;
    *(uint8_t*)0x7fff00200939 = 0x0;
    *(uint8_t*)0x7fff00200938 = 0x0;
    *(uint8_t*)0x7fff00200937 = 0x0;
    *(uint8_t*)0x7fff00200936 = 0x0;
    *(uint8_t*)0x7fff00200935 = 0x0;
    *(uint8_t*)0x7fff00200934 = 0x0;
    *(uint8_t*)0x7fff00200933 = 0x0;
    *(uint8_t*)0x7fff00200932 = 0x0;
    *(uint8_t*)0x7fff00200931 = 0x0;
    *(uint128_t*)0x7fff00200930 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020094f = 0x0;
    *(uint8_t*)0x7fff0020094e = 0x0;
    *(uint8_t*)0x7fff0020094d = 0x0;
    *(uint8_t*)0x7fff0020094c = 0x0;
    *(uint8_t*)0x7fff0020094b = 0x0;
    *(uint8_t*)0x7fff0020094a = 0x0;
    *(uint8_t*)0x7fff00200949 = 0x0;
    *(uint8_t*)0x7fff00200948 = 0x0;
    *(uint8_t*)0x7fff00200947 = 0x0;
    *(uint8_t*)0x7fff00200946 = 0x0;
    *(uint8_t*)0x7fff00200945 = 0x0;
    *(uint8_t*)0x7fff00200944 = 0x0;
    *(uint8_t*)0x7fff00200943 = 0x0;
    *(uint8_t*)0x7fff00200942 = 0x0;
    *(uint8_t*)0x7fff00200941 = 0x0;
    *(uint128_t*)0x7fff00200940 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020095f = 0x0;
    *(uint8_t*)0x7fff0020095e = 0x0;
    *(uint8_t*)0x7fff0020095d = 0x0;
    *(uint8_t*)0x7fff0020095c = 0x0;
    *(uint8_t*)0x7fff0020095b = 0x0;
    *(uint8_t*)0x7fff0020095a = 0x0;
    *(uint8_t*)0x7fff00200959 = 0x0;
    *(uint8_t*)0x7fff00200958 = 0x0;
    *(uint8_t*)0x7fff00200957 = 0x0;
    *(uint8_t*)0x7fff00200956 = 0x0;
    *(uint8_t*)0x7fff00200955 = 0x0;
    *(uint8_t*)0x7fff00200954 = 0x0;
    *(uint8_t*)0x7fff00200953 = 0x0;
    *(uint8_t*)0x7fff00200952 = 0x0;
    *(uint8_t*)0x7fff00200951 = 0x0;
    *(uint128_t*)0x7fff00200950 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020096f = 0x0;
    *(uint8_t*)0x7fff0020096e = 0x0;
    *(uint8_t*)0x7fff0020096d = 0x0;
    *(uint8_t*)0x7fff0020096c = 0x0;
    *(uint8_t*)0x7fff0020096b = 0x0;
    *(uint8_t*)0x7fff0020096a = 0x0;
    *(uint8_t*)0x7fff00200969 = 0x0;
    *(uint8_t*)0x7fff00200968 = 0x0;
    *(uint8_t*)0x7fff00200967 = 0x0;
    *(uint8_t*)0x7fff00200966 = 0x0;
    *(uint8_t*)0x7fff00200965 = 0x0;
    *(uint8_t*)0x7fff00200964 = 0x0;
    *(uint8_t*)0x7fff00200963 = 0x0;
    *(uint8_t*)0x7fff00200962 = 0x0;
    *(uint8_t*)0x7fff00200961 = 0x0;
    *(uint128_t*)0x7fff00200960 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t485;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020097f = 0x0;
    *(uint8_t*)0x7fff0020097e = 0x0;
    *(uint8_t*)0x7fff0020097d = 0x0;
    *(uint8_t*)0x7fff0020097c = 0x0;
    *(uint8_t*)0x7fff0020097b = 0x0;
    *(uint8_t*)0x7fff0020097a = 0x0;
    *(uint8_t*)0x7fff00200979 = 0x0;
    *(uint8_t*)0x7fff00200978 = 0x0;
    *(uint8_t*)0x7fff00200977 = 0x0;
    *(uint8_t*)0x7fff00200976 = 0x0;
    *(uint8_t*)0x7fff00200975 = 0x0;
    *(uint8_t*)0x7fff00200974 = 0x0;
    *(uint8_t*)0x7fff00200973 = 0x0;
    *(uint8_t*)0x7fff00200972 = 0x0;
    *(uint8_t*)0x7fff00200971 = 0x0;
    *(uint128_t*)0x7fff00200970 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020098f = 0x0;
    *(uint8_t*)0x7fff0020098e = 0x0;
    *(uint8_t*)0x7fff0020098d = 0x0;
    *(uint8_t*)0x7fff0020098c = 0x0;
    *(uint8_t*)0x7fff0020098b = 0x0;
    *(uint8_t*)0x7fff0020098a = 0x0;
    *(uint8_t*)0x7fff00200989 = 0x0;
    *(uint8_t*)0x7fff00200988 = 0x0;
    *(uint8_t*)0x7fff00200987 = 0x0;
    *(uint8_t*)0x7fff00200986 = 0x0;
    *(uint8_t*)0x7fff00200985 = 0x0;
    *(uint8_t*)0x7fff00200984 = 0x0;
    *(uint8_t*)0x7fff00200983 = 0x0;
    *(uint8_t*)0x7fff00200982 = 0x0;
    *(uint8_t*)0x7fff00200981 = 0x0;
    *(uint128_t*)0x7fff00200980 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020099f = 0x0;
    *(uint8_t*)0x7fff0020099e = 0x0;
    *(uint8_t*)0x7fff0020099d = 0x0;
    *(uint8_t*)0x7fff0020099c = 0x0;
    *(uint8_t*)0x7fff0020099b = 0x0;
    *(uint8_t*)0x7fff0020099a = 0x0;
    *(uint8_t*)0x7fff00200999 = 0x0;
    *(uint8_t*)0x7fff00200998 = 0x0;
    *(uint8_t*)0x7fff00200997 = 0x0;
    *(uint8_t*)0x7fff00200996 = 0x0;
    *(uint8_t*)0x7fff00200995 = 0x0;
    *(uint8_t*)0x7fff00200994 = 0x0;
    *(uint8_t*)0x7fff00200993 = 0x0;
    *(uint8_t*)0x7fff00200992 = 0x0;
    *(uint8_t*)0x7fff00200991 = 0x0;
    *(uint128_t*)0x7fff00200990 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002009af = 0x0;
    *(uint8_t*)0x7fff002009ae = 0x0;
    *(uint8_t*)0x7fff002009ad = 0x0;
    *(uint8_t*)0x7fff002009ac = 0x0;
    *(uint8_t*)0x7fff002009ab = 0x0;
    *(uint8_t*)0x7fff002009aa = 0x0;
    *(uint8_t*)0x7fff002009a9 = 0x0;
    *(uint8_t*)0x7fff002009a8 = 0x0;
    *(uint8_t*)0x7fff002009a7 = 0x0;
    *(uint8_t*)0x7fff002009a6 = 0x0;
    *(uint8_t*)0x7fff002009a5 = 0x0;
    *(uint8_t*)0x7fff002009a4 = 0x0;
    *(uint8_t*)0x7fff002009a3 = 0x0;
    *(uint8_t*)0x7fff002009a2 = 0x0;
    *(uint8_t*)0x7fff002009a1 = 0x0;
    *(uint128_t*)0x7fff002009a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002009bf = 0x0;
    *(uint8_t*)0x7fff002009be = 0x0;
    *(uint8_t*)0x7fff002009bd = 0x0;
    *(uint8_t*)0x7fff002009bc = 0x0;
    *(uint8_t*)0x7fff002009bb = 0x0;
    *(uint8_t*)0x7fff002009ba = 0x0;
    *(uint8_t*)0x7fff002009b9 = 0x0;
    *(uint8_t*)0x7fff002009b8 = 0x0;
    *(uint8_t*)0x7fff002009b7 = 0x0;
    *(uint8_t*)0x7fff002009b6 = 0x0;
    *(uint8_t*)0x7fff002009b5 = 0x0;
    *(uint8_t*)0x7fff002009b4 = 0x0;
    *(uint8_t*)0x7fff002009b3 = 0x0;
    *(uint8_t*)0x7fff002009b2 = 0x0;
    *(uint8_t*)0x7fff002009b1 = 0x0;
    *(uint128_t*)0x7fff002009b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002009cf = 0x0;
    *(uint8_t*)0x7fff002009ce = 0x0;
    *(uint8_t*)0x7fff002009cd = 0x0;
    *(uint8_t*)0x7fff002009cc = 0x0;
    *(uint8_t*)0x7fff002009cb = 0x0;
    *(uint8_t*)0x7fff002009ca = 0x0;
    *(uint8_t*)0x7fff002009c9 = 0x0;
    *(uint8_t*)0x7fff002009c8 = 0x0;
    *(uint8_t*)0x7fff002009c7 = 0x0;
    *(uint8_t*)0x7fff002009c6 = 0x0;
    *(uint8_t*)0x7fff002009c5 = 0x0;
    *(uint8_t*)0x7fff002009c4 = 0x0;
    *(uint8_t*)0x7fff002009c3 = 0x0;
    *(uint8_t*)0x7fff002009c2 = 0x0;
    *(uint8_t*)0x7fff002009c1 = 0x0;
    *(uint128_t*)0x7fff002009c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002009df = 0x0;
    *(uint8_t*)0x7fff002009de = 0x0;
    *(uint8_t*)0x7fff002009dd = 0x0;
    *(uint8_t*)0x7fff002009dc = 0x0;
    *(uint8_t*)0x7fff002009db = 0x0;
    *(uint8_t*)0x7fff002009da = 0x0;
    *(uint8_t*)0x7fff002009d9 = 0x0;
    *(uint8_t*)0x7fff002009d8 = 0x0;
    *(uint8_t*)0x7fff002009d7 = 0x0;
    *(uint8_t*)0x7fff002009d6 = 0x0;
    *(uint8_t*)0x7fff002009d5 = 0x0;
    *(uint8_t*)0x7fff002009d4 = 0x0;
    *(uint8_t*)0x7fff002009d3 = 0x0;
    *(uint8_t*)0x7fff002009d2 = 0x0;
    *(uint8_t*)0x7fff002009d1 = 0x0;
    *(uint128_t*)0x7fff002009d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002009ef = 0x0;
    *(uint8_t*)0x7fff002009ee = 0x0;
    *(uint8_t*)0x7fff002009ed = 0x0;
    *(uint8_t*)0x7fff002009ec = 0x0;
    *(uint8_t*)0x7fff002009eb = 0x0;
    *(uint8_t*)0x7fff002009ea = 0x0;
    *(uint8_t*)0x7fff002009e9 = 0x0;
    *(uint8_t*)0x7fff002009e8 = 0x0;
    *(uint8_t*)0x7fff002009e7 = 0x0;
    *(uint8_t*)0x7fff002009e6 = 0x0;
    *(uint8_t*)0x7fff002009e5 = 0x0;
    *(uint8_t*)0x7fff002009e4 = 0x0;
    *(uint8_t*)0x7fff002009e3 = 0x0;
    *(uint8_t*)0x7fff002009e2 = 0x0;
    *(uint8_t*)0x7fff002009e1 = 0x0;
    *(uint128_t*)0x7fff002009e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t486;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002009ff = 0x0;
    *(uint8_t*)0x7fff002009fe = 0x0;
    *(uint8_t*)0x7fff002009fd = 0x0;
    *(uint8_t*)0x7fff002009fc = 0x0;
    *(uint8_t*)0x7fff002009fb = 0x0;
    *(uint8_t*)0x7fff002009fa = 0x0;
    *(uint8_t*)0x7fff002009f9 = 0x0;
    *(uint8_t*)0x7fff002009f8 = 0x0;
    *(uint8_t*)0x7fff002009f7 = 0x0;
    *(uint8_t*)0x7fff002009f6 = 0x0;
    *(uint8_t*)0x7fff002009f5 = 0x0;
    *(uint8_t*)0x7fff002009f4 = 0x0;
    *(uint8_t*)0x7fff002009f3 = 0x0;
    *(uint8_t*)0x7fff002009f2 = 0x0;
    *(uint8_t*)0x7fff002009f1 = 0x0;
    *(uint128_t*)0x7fff002009f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200a0f = 0x0;
    *(uint8_t*)0x7fff00200a0e = 0x0;
    *(uint8_t*)0x7fff00200a0d = 0x0;
    *(uint8_t*)0x7fff00200a0c = 0x0;
    *(uint8_t*)0x7fff00200a0b = 0x0;
    *(uint8_t*)0x7fff00200a0a = 0x0;
    *(uint8_t*)0x7fff00200a09 = 0x0;
    *(uint8_t*)0x7fff00200a08 = 0x0;
    *(uint8_t*)0x7fff00200a07 = 0x0;
    *(uint8_t*)0x7fff00200a06 = 0x0;
    *(uint8_t*)0x7fff00200a05 = 0x0;
    *(uint8_t*)0x7fff00200a04 = 0x0;
    *(uint8_t*)0x7fff00200a03 = 0x0;
    *(uint8_t*)0x7fff00200a02 = 0x0;
    *(uint8_t*)0x7fff00200a01 = 0x0;
    *(uint128_t*)0x7fff00200a00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200a1f = 0x0;
    *(uint8_t*)0x7fff00200a1e = 0x0;
    *(uint8_t*)0x7fff00200a1d = 0x0;
    *(uint8_t*)0x7fff00200a1c = 0x0;
    *(uint8_t*)0x7fff00200a1b = 0x0;
    *(uint8_t*)0x7fff00200a1a = 0x0;
    *(uint8_t*)0x7fff00200a19 = 0x0;
    *(uint8_t*)0x7fff00200a18 = 0x0;
    *(uint8_t*)0x7fff00200a17 = 0x0;
    *(uint8_t*)0x7fff00200a16 = 0x0;
    *(uint8_t*)0x7fff00200a15 = 0x0;
    *(uint8_t*)0x7fff00200a14 = 0x0;
    *(uint8_t*)0x7fff00200a13 = 0x0;
    *(uint8_t*)0x7fff00200a12 = 0x0;
    *(uint8_t*)0x7fff00200a11 = 0x0;
    *(uint128_t*)0x7fff00200a10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200a2f = 0x0;
    *(uint8_t*)0x7fff00200a2e = 0x0;
    *(uint8_t*)0x7fff00200a2d = 0x0;
    *(uint8_t*)0x7fff00200a2c = 0x0;
    *(uint8_t*)0x7fff00200a2b = 0x0;
    *(uint8_t*)0x7fff00200a2a = 0x0;
    *(uint8_t*)0x7fff00200a29 = 0x0;
    *(uint8_t*)0x7fff00200a28 = 0x0;
    *(uint8_t*)0x7fff00200a27 = 0x0;
    *(uint8_t*)0x7fff00200a26 = 0x0;
    *(uint8_t*)0x7fff00200a25 = 0x0;
    *(uint8_t*)0x7fff00200a24 = 0x0;
    *(uint8_t*)0x7fff00200a23 = 0x0;
    *(uint8_t*)0x7fff00200a22 = 0x0;
    *(uint8_t*)0x7fff00200a21 = 0x0;
    *(uint128_t*)0x7fff00200a20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200a3f = 0x0;
    *(uint8_t*)0x7fff00200a3e = 0x0;
    *(uint8_t*)0x7fff00200a3d = 0x0;
    *(uint8_t*)0x7fff00200a3c = 0x0;
    *(uint8_t*)0x7fff00200a3b = 0x0;
    *(uint8_t*)0x7fff00200a3a = 0x0;
    *(uint8_t*)0x7fff00200a39 = 0x0;
    *(uint8_t*)0x7fff00200a38 = 0x0;
    *(uint8_t*)0x7fff00200a37 = 0x0;
    *(uint8_t*)0x7fff00200a36 = 0x0;
    *(uint8_t*)0x7fff00200a35 = 0x0;
    *(uint8_t*)0x7fff00200a34 = 0x0;
    *(uint8_t*)0x7fff00200a33 = 0x0;
    *(uint8_t*)0x7fff00200a32 = 0x0;
    *(uint8_t*)0x7fff00200a31 = 0x0;
    *(uint128_t*)0x7fff00200a30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200a4f = 0x0;
    *(uint8_t*)0x7fff00200a4e = 0x0;
    *(uint8_t*)0x7fff00200a4d = 0x0;
    *(uint8_t*)0x7fff00200a4c = 0x0;
    *(uint8_t*)0x7fff00200a4b = 0x0;
    *(uint8_t*)0x7fff00200a4a = 0x0;
    *(uint8_t*)0x7fff00200a49 = 0x0;
    *(uint8_t*)0x7fff00200a48 = 0x0;
    *(uint8_t*)0x7fff00200a47 = 0x0;
    *(uint8_t*)0x7fff00200a46 = 0x0;
    *(uint8_t*)0x7fff00200a45 = 0x0;
    *(uint8_t*)0x7fff00200a44 = 0x0;
    *(uint8_t*)0x7fff00200a43 = 0x0;
    *(uint8_t*)0x7fff00200a42 = 0x0;
    *(uint8_t*)0x7fff00200a41 = 0x0;
    *(uint128_t*)0x7fff00200a40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200a5f = 0x0;
    *(uint8_t*)0x7fff00200a5e = 0x0;
    *(uint8_t*)0x7fff00200a5d = 0x0;
    *(uint8_t*)0x7fff00200a5c = 0x0;
    *(uint8_t*)0x7fff00200a5b = 0x0;
    *(uint8_t*)0x7fff00200a5a = 0x0;
    *(uint8_t*)0x7fff00200a59 = 0x0;
    *(uint8_t*)0x7fff00200a58 = 0x0;
    *(uint8_t*)0x7fff00200a57 = 0x0;
    *(uint8_t*)0x7fff00200a56 = 0x0;
    *(uint8_t*)0x7fff00200a55 = 0x0;
    *(uint8_t*)0x7fff00200a54 = 0x0;
    *(uint8_t*)0x7fff00200a53 = 0x0;
    *(uint8_t*)0x7fff00200a52 = 0x0;
    *(uint8_t*)0x7fff00200a51 = 0x0;
    *(uint128_t*)0x7fff00200a50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200a6f = 0x0;
    *(uint8_t*)0x7fff00200a6e = 0x0;
    *(uint8_t*)0x7fff00200a6d = 0x0;
    *(uint8_t*)0x7fff00200a6c = 0x0;
    *(uint8_t*)0x7fff00200a6b = 0x0;
    *(uint8_t*)0x7fff00200a6a = 0x0;
    *(uint8_t*)0x7fff00200a69 = 0x0;
    *(uint8_t*)0x7fff00200a68 = 0x0;
    *(uint8_t*)0x7fff00200a67 = 0x0;
    *(uint8_t*)0x7fff00200a66 = 0x0;
    *(uint8_t*)0x7fff00200a65 = 0x0;
    *(uint8_t*)0x7fff00200a64 = 0x0;
    *(uint8_t*)0x7fff00200a63 = 0x0;
    *(uint8_t*)0x7fff00200a62 = 0x0;
    *(uint8_t*)0x7fff00200a61 = 0x0;
    *(uint128_t*)0x7fff00200a60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t487;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200a7f = 0x0;
    *(uint8_t*)0x7fff00200a7e = 0x0;
    *(uint8_t*)0x7fff00200a7d = 0x0;
    *(uint8_t*)0x7fff00200a7c = 0x0;
    *(uint8_t*)0x7fff00200a7b = 0x0;
    *(uint8_t*)0x7fff00200a7a = 0x0;
    *(uint8_t*)0x7fff00200a79 = 0x0;
    *(uint8_t*)0x7fff00200a78 = 0x0;
    *(uint8_t*)0x7fff00200a77 = 0x0;
    *(uint8_t*)0x7fff00200a76 = 0x0;
    *(uint8_t*)0x7fff00200a75 = 0x0;
    *(uint8_t*)0x7fff00200a74 = 0x0;
    *(uint8_t*)0x7fff00200a73 = 0x0;
    *(uint8_t*)0x7fff00200a72 = 0x0;
    *(uint8_t*)0x7fff00200a71 = 0x0;
    *(uint128_t*)0x7fff00200a70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200a8f = 0x0;
    *(uint8_t*)0x7fff00200a8e = 0x0;
    *(uint8_t*)0x7fff00200a8d = 0x0;
    *(uint8_t*)0x7fff00200a8c = 0x0;
    *(uint8_t*)0x7fff00200a8b = 0x0;
    *(uint8_t*)0x7fff00200a8a = 0x0;
    *(uint8_t*)0x7fff00200a89 = 0x0;
    *(uint8_t*)0x7fff00200a88 = 0x0;
    *(uint8_t*)0x7fff00200a87 = 0x0;
    *(uint8_t*)0x7fff00200a86 = 0x0;
    *(uint8_t*)0x7fff00200a85 = 0x0;
    *(uint8_t*)0x7fff00200a84 = 0x0;
    *(uint8_t*)0x7fff00200a83 = 0x0;
    *(uint8_t*)0x7fff00200a82 = 0x0;
    *(uint8_t*)0x7fff00200a81 = 0x0;
    *(uint128_t*)0x7fff00200a80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200a9f = 0x0;
    *(uint8_t*)0x7fff00200a9e = 0x0;
    *(uint8_t*)0x7fff00200a9d = 0x0;
    *(uint8_t*)0x7fff00200a9c = 0x0;
    *(uint8_t*)0x7fff00200a9b = 0x0;
    *(uint8_t*)0x7fff00200a9a = 0x0;
    *(uint8_t*)0x7fff00200a99 = 0x0;
    *(uint8_t*)0x7fff00200a98 = 0x0;
    *(uint8_t*)0x7fff00200a97 = 0x0;
    *(uint8_t*)0x7fff00200a96 = 0x0;
    *(uint8_t*)0x7fff00200a95 = 0x0;
    *(uint8_t*)0x7fff00200a94 = 0x0;
    *(uint8_t*)0x7fff00200a93 = 0x0;
    *(uint8_t*)0x7fff00200a92 = 0x0;
    *(uint8_t*)0x7fff00200a91 = 0x0;
    *(uint128_t*)0x7fff00200a90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200aaf = 0x0;
    *(uint8_t*)0x7fff00200aae = 0x0;
    *(uint8_t*)0x7fff00200aad = 0x0;
    *(uint8_t*)0x7fff00200aac = 0x0;
    *(uint8_t*)0x7fff00200aab = 0x0;
    *(uint8_t*)0x7fff00200aaa = 0x0;
    *(uint8_t*)0x7fff00200aa9 = 0x0;
    *(uint8_t*)0x7fff00200aa8 = 0x0;
    *(uint8_t*)0x7fff00200aa7 = 0x0;
    *(uint8_t*)0x7fff00200aa6 = 0x0;
    *(uint8_t*)0x7fff00200aa5 = 0x0;
    *(uint8_t*)0x7fff00200aa4 = 0x0;
    *(uint8_t*)0x7fff00200aa3 = 0x0;
    *(uint8_t*)0x7fff00200aa2 = 0x0;
    *(uint8_t*)0x7fff00200aa1 = 0x0;
    *(uint128_t*)0x7fff00200aa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200abf = 0x0;
    *(uint8_t*)0x7fff00200abe = 0x0;
    *(uint8_t*)0x7fff00200abd = 0x0;
    *(uint8_t*)0x7fff00200abc = 0x0;
    *(uint8_t*)0x7fff00200abb = 0x0;
    *(uint8_t*)0x7fff00200aba = 0x0;
    *(uint8_t*)0x7fff00200ab9 = 0x0;
    *(uint8_t*)0x7fff00200ab8 = 0x0;
    *(uint8_t*)0x7fff00200ab7 = 0x0;
    *(uint8_t*)0x7fff00200ab6 = 0x0;
    *(uint8_t*)0x7fff00200ab5 = 0x0;
    *(uint8_t*)0x7fff00200ab4 = 0x0;
    *(uint8_t*)0x7fff00200ab3 = 0x0;
    *(uint8_t*)0x7fff00200ab2 = 0x0;
    *(uint8_t*)0x7fff00200ab1 = 0x0;
    *(uint128_t*)0x7fff00200ab0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200acf = 0x0;
    *(uint8_t*)0x7fff00200ace = 0x0;
    *(uint8_t*)0x7fff00200acd = 0x0;
    *(uint8_t*)0x7fff00200acc = 0x0;
    *(uint8_t*)0x7fff00200acb = 0x0;
    *(uint8_t*)0x7fff00200aca = 0x0;
    *(uint8_t*)0x7fff00200ac9 = 0x0;
    *(uint8_t*)0x7fff00200ac8 = 0x0;
    *(uint8_t*)0x7fff00200ac7 = 0x0;
    *(uint8_t*)0x7fff00200ac6 = 0x0;
    *(uint8_t*)0x7fff00200ac5 = 0x0;
    *(uint8_t*)0x7fff00200ac4 = 0x0;
    *(uint8_t*)0x7fff00200ac3 = 0x0;
    *(uint8_t*)0x7fff00200ac2 = 0x0;
    *(uint8_t*)0x7fff00200ac1 = 0x0;
    *(uint128_t*)0x7fff00200ac0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200adf = 0x0;
    *(uint8_t*)0x7fff00200ade = 0x0;
    *(uint8_t*)0x7fff00200add = 0x0;
    *(uint8_t*)0x7fff00200adc = 0x0;
    *(uint8_t*)0x7fff00200adb = 0x0;
    *(uint8_t*)0x7fff00200ada = 0x0;
    *(uint8_t*)0x7fff00200ad9 = 0x0;
    *(uint8_t*)0x7fff00200ad8 = 0x0;
    *(uint8_t*)0x7fff00200ad7 = 0x0;
    *(uint8_t*)0x7fff00200ad6 = 0x0;
    *(uint8_t*)0x7fff00200ad5 = 0x0;
    *(uint8_t*)0x7fff00200ad4 = 0x0;
    *(uint8_t*)0x7fff00200ad3 = 0x0;
    *(uint8_t*)0x7fff00200ad2 = 0x0;
    *(uint8_t*)0x7fff00200ad1 = 0x0;
    *(uint128_t*)0x7fff00200ad0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200aef = 0x0;
    *(uint8_t*)0x7fff00200aee = 0x0;
    *(uint8_t*)0x7fff00200aed = 0x0;
    *(uint8_t*)0x7fff00200aec = 0x0;
    *(uint8_t*)0x7fff00200aeb = 0x0;
    *(uint8_t*)0x7fff00200aea = 0x0;
    *(uint8_t*)0x7fff00200ae9 = 0x0;
    *(uint8_t*)0x7fff00200ae8 = 0x0;
    *(uint8_t*)0x7fff00200ae7 = 0x0;
    *(uint8_t*)0x7fff00200ae6 = 0x0;
    *(uint8_t*)0x7fff00200ae5 = 0x0;
    *(uint8_t*)0x7fff00200ae4 = 0x0;
    *(uint8_t*)0x7fff00200ae3 = 0x0;
    *(uint8_t*)0x7fff00200ae2 = 0x0;
    *(uint8_t*)0x7fff00200ae1 = 0x0;
    *(uint128_t*)0x7fff00200ae0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t488;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200aff = 0x0;
    *(uint8_t*)0x7fff00200afe = 0x0;
    *(uint8_t*)0x7fff00200afd = 0x0;
    *(uint8_t*)0x7fff00200afc = 0x0;
    *(uint8_t*)0x7fff00200afb = 0x0;
    *(uint8_t*)0x7fff00200afa = 0x0;
    *(uint8_t*)0x7fff00200af9 = 0x0;
    *(uint8_t*)0x7fff00200af8 = 0x0;
    *(uint8_t*)0x7fff00200af7 = 0x0;
    *(uint8_t*)0x7fff00200af6 = 0x0;
    *(uint8_t*)0x7fff00200af5 = 0x0;
    *(uint8_t*)0x7fff00200af4 = 0x0;
    *(uint8_t*)0x7fff00200af3 = 0x0;
    *(uint8_t*)0x7fff00200af2 = 0x0;
    *(uint8_t*)0x7fff00200af1 = 0x0;
    *(uint128_t*)0x7fff00200af0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200b0f = 0x0;
    *(uint8_t*)0x7fff00200b0e = 0x0;
    *(uint8_t*)0x7fff00200b0d = 0x0;
    *(uint8_t*)0x7fff00200b0c = 0x0;
    *(uint8_t*)0x7fff00200b0b = 0x0;
    *(uint8_t*)0x7fff00200b0a = 0x0;
    *(uint8_t*)0x7fff00200b09 = 0x0;
    *(uint8_t*)0x7fff00200b08 = 0x0;
    *(uint8_t*)0x7fff00200b07 = 0x0;
    *(uint8_t*)0x7fff00200b06 = 0x0;
    *(uint8_t*)0x7fff00200b05 = 0x0;
    *(uint8_t*)0x7fff00200b04 = 0x0;
    *(uint8_t*)0x7fff00200b03 = 0x0;
    *(uint8_t*)0x7fff00200b02 = 0x0;
    *(uint8_t*)0x7fff00200b01 = 0x0;
    *(uint128_t*)0x7fff00200b00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200b1f = 0x0;
    *(uint8_t*)0x7fff00200b1e = 0x0;
    *(uint8_t*)0x7fff00200b1d = 0x0;
    *(uint8_t*)0x7fff00200b1c = 0x0;
    *(uint8_t*)0x7fff00200b1b = 0x0;
    *(uint8_t*)0x7fff00200b1a = 0x0;
    *(uint8_t*)0x7fff00200b19 = 0x0;
    *(uint8_t*)0x7fff00200b18 = 0x0;
    *(uint8_t*)0x7fff00200b17 = 0x0;
    *(uint8_t*)0x7fff00200b16 = 0x0;
    *(uint8_t*)0x7fff00200b15 = 0x0;
    *(uint8_t*)0x7fff00200b14 = 0x0;
    *(uint8_t*)0x7fff00200b13 = 0x0;
    *(uint8_t*)0x7fff00200b12 = 0x0;
    *(uint8_t*)0x7fff00200b11 = 0x0;
    *(uint128_t*)0x7fff00200b10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200b2f = 0x0;
    *(uint8_t*)0x7fff00200b2e = 0x0;
    *(uint8_t*)0x7fff00200b2d = 0x0;
    *(uint8_t*)0x7fff00200b2c = 0x0;
    *(uint8_t*)0x7fff00200b2b = 0x0;
    *(uint8_t*)0x7fff00200b2a = 0x0;
    *(uint8_t*)0x7fff00200b29 = 0x0;
    *(uint8_t*)0x7fff00200b28 = 0x0;
    *(uint8_t*)0x7fff00200b27 = 0x0;
    *(uint8_t*)0x7fff00200b26 = 0x0;
    *(uint8_t*)0x7fff00200b25 = 0x0;
    *(uint8_t*)0x7fff00200b24 = 0x0;
    *(uint8_t*)0x7fff00200b23 = 0x0;
    *(uint8_t*)0x7fff00200b22 = 0x0;
    *(uint8_t*)0x7fff00200b21 = 0x0;
    *(uint128_t*)0x7fff00200b20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200b3f = 0x0;
    *(uint8_t*)0x7fff00200b3e = 0x0;
    *(uint8_t*)0x7fff00200b3d = 0x0;
    *(uint8_t*)0x7fff00200b3c = 0x0;
    *(uint8_t*)0x7fff00200b3b = 0x0;
    *(uint8_t*)0x7fff00200b3a = 0x0;
    *(uint8_t*)0x7fff00200b39 = 0x0;
    *(uint8_t*)0x7fff00200b38 = 0x0;
    *(uint8_t*)0x7fff00200b37 = 0x0;
    *(uint8_t*)0x7fff00200b36 = 0x0;
    *(uint8_t*)0x7fff00200b35 = 0x0;
    *(uint8_t*)0x7fff00200b34 = 0x0;
    *(uint8_t*)0x7fff00200b33 = 0x0;
    *(uint8_t*)0x7fff00200b32 = 0x0;
    *(uint8_t*)0x7fff00200b31 = 0x0;
    *(uint128_t*)0x7fff00200b30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200b4f = 0x0;
    *(uint8_t*)0x7fff00200b4e = 0x0;
    *(uint8_t*)0x7fff00200b4d = 0x0;
    *(uint8_t*)0x7fff00200b4c = 0x0;
    *(uint8_t*)0x7fff00200b4b = 0x0;
    *(uint8_t*)0x7fff00200b4a = 0x0;
    *(uint8_t*)0x7fff00200b49 = 0x0;
    *(uint8_t*)0x7fff00200b48 = 0x0;
    *(uint8_t*)0x7fff00200b47 = 0x0;
    *(uint8_t*)0x7fff00200b46 = 0x0;
    *(uint8_t*)0x7fff00200b45 = 0x0;
    *(uint8_t*)0x7fff00200b44 = 0x0;
    *(uint8_t*)0x7fff00200b43 = 0x0;
    *(uint8_t*)0x7fff00200b42 = 0x0;
    *(uint8_t*)0x7fff00200b41 = 0x0;
    *(uint128_t*)0x7fff00200b40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200b5f = 0x0;
    *(uint8_t*)0x7fff00200b5e = 0x0;
    *(uint8_t*)0x7fff00200b5d = 0x0;
    *(uint8_t*)0x7fff00200b5c = 0x0;
    *(uint8_t*)0x7fff00200b5b = 0x0;
    *(uint8_t*)0x7fff00200b5a = 0x0;
    *(uint8_t*)0x7fff00200b59 = 0x0;
    *(uint8_t*)0x7fff00200b58 = 0x0;
    *(uint8_t*)0x7fff00200b57 = 0x0;
    *(uint8_t*)0x7fff00200b56 = 0x0;
    *(uint8_t*)0x7fff00200b55 = 0x0;
    *(uint8_t*)0x7fff00200b54 = 0x0;
    *(uint8_t*)0x7fff00200b53 = 0x0;
    *(uint8_t*)0x7fff00200b52 = 0x0;
    *(uint8_t*)0x7fff00200b51 = 0x0;
    *(uint128_t*)0x7fff00200b50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200b6f = 0x0;
    *(uint8_t*)0x7fff00200b6e = 0x0;
    *(uint8_t*)0x7fff00200b6d = 0x0;
    *(uint8_t*)0x7fff00200b6c = 0x0;
    *(uint8_t*)0x7fff00200b6b = 0x0;
    *(uint8_t*)0x7fff00200b6a = 0x0;
    *(uint8_t*)0x7fff00200b69 = 0x0;
    *(uint8_t*)0x7fff00200b68 = 0x0;
    *(uint8_t*)0x7fff00200b67 = 0x0;
    *(uint8_t*)0x7fff00200b66 = 0x0;
    *(uint8_t*)0x7fff00200b65 = 0x0;
    *(uint8_t*)0x7fff00200b64 = 0x0;
    *(uint8_t*)0x7fff00200b63 = 0x0;
    *(uint8_t*)0x7fff00200b62 = 0x0;
    *(uint8_t*)0x7fff00200b61 = 0x0;
    *(uint128_t*)0x7fff00200b60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t489;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200b7f = 0x0;
    *(uint8_t*)0x7fff00200b7e = 0x0;
    *(uint8_t*)0x7fff00200b7d = 0x0;
    *(uint8_t*)0x7fff00200b7c = 0x0;
    *(uint8_t*)0x7fff00200b7b = 0x0;
    *(uint8_t*)0x7fff00200b7a = 0x0;
    *(uint8_t*)0x7fff00200b79 = 0x0;
    *(uint8_t*)0x7fff00200b78 = 0x0;
    *(uint8_t*)0x7fff00200b77 = 0x0;
    *(uint8_t*)0x7fff00200b76 = 0x0;
    *(uint8_t*)0x7fff00200b75 = 0x0;
    *(uint8_t*)0x7fff00200b74 = 0x0;
    *(uint8_t*)0x7fff00200b73 = 0x0;
    *(uint8_t*)0x7fff00200b72 = 0x0;
    *(uint8_t*)0x7fff00200b71 = 0x0;
    *(uint128_t*)0x7fff00200b70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200b8f = 0x0;
    *(uint8_t*)0x7fff00200b8e = 0x0;
    *(uint8_t*)0x7fff00200b8d = 0x0;
    *(uint8_t*)0x7fff00200b8c = 0x0;
    *(uint8_t*)0x7fff00200b8b = 0x0;
    *(uint8_t*)0x7fff00200b8a = 0x0;
    *(uint8_t*)0x7fff00200b89 = 0x0;
    *(uint8_t*)0x7fff00200b88 = 0x0;
    *(uint8_t*)0x7fff00200b87 = 0x0;
    *(uint8_t*)0x7fff00200b86 = 0x0;
    *(uint8_t*)0x7fff00200b85 = 0x0;
    *(uint8_t*)0x7fff00200b84 = 0x0;
    *(uint8_t*)0x7fff00200b83 = 0x0;
    *(uint8_t*)0x7fff00200b82 = 0x0;
    *(uint8_t*)0x7fff00200b81 = 0x0;
    *(uint128_t*)0x7fff00200b80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200b9f = 0x0;
    *(uint8_t*)0x7fff00200b9e = 0x0;
    *(uint8_t*)0x7fff00200b9d = 0x0;
    *(uint8_t*)0x7fff00200b9c = 0x0;
    *(uint8_t*)0x7fff00200b9b = 0x0;
    *(uint8_t*)0x7fff00200b9a = 0x0;
    *(uint8_t*)0x7fff00200b99 = 0x0;
    *(uint8_t*)0x7fff00200b98 = 0x0;
    *(uint8_t*)0x7fff00200b97 = 0x0;
    *(uint8_t*)0x7fff00200b96 = 0x0;
    *(uint8_t*)0x7fff00200b95 = 0x0;
    *(uint8_t*)0x7fff00200b94 = 0x0;
    *(uint8_t*)0x7fff00200b93 = 0x0;
    *(uint8_t*)0x7fff00200b92 = 0x0;
    *(uint8_t*)0x7fff00200b91 = 0x0;
    *(uint128_t*)0x7fff00200b90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200baf = 0x0;
    *(uint8_t*)0x7fff00200bae = 0x0;
    *(uint8_t*)0x7fff00200bad = 0x0;
    *(uint8_t*)0x7fff00200bac = 0x0;
    *(uint8_t*)0x7fff00200bab = 0x0;
    *(uint8_t*)0x7fff00200baa = 0x0;
    *(uint8_t*)0x7fff00200ba9 = 0x0;
    *(uint8_t*)0x7fff00200ba8 = 0x0;
    *(uint8_t*)0x7fff00200ba7 = 0x0;
    *(uint8_t*)0x7fff00200ba6 = 0x0;
    *(uint8_t*)0x7fff00200ba5 = 0x0;
    *(uint8_t*)0x7fff00200ba4 = 0x0;
    *(uint8_t*)0x7fff00200ba3 = 0x0;
    *(uint8_t*)0x7fff00200ba2 = 0x0;
    *(uint8_t*)0x7fff00200ba1 = 0x0;
    *(uint128_t*)0x7fff00200ba0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200bbf = 0x0;
    *(uint8_t*)0x7fff00200bbe = 0x0;
    *(uint8_t*)0x7fff00200bbd = 0x0;
    *(uint8_t*)0x7fff00200bbc = 0x0;
    *(uint8_t*)0x7fff00200bbb = 0x0;
    *(uint8_t*)0x7fff00200bba = 0x0;
    *(uint8_t*)0x7fff00200bb9 = 0x0;
    *(uint8_t*)0x7fff00200bb8 = 0x0;
    *(uint8_t*)0x7fff00200bb7 = 0x0;
    *(uint8_t*)0x7fff00200bb6 = 0x0;
    *(uint8_t*)0x7fff00200bb5 = 0x0;
    *(uint8_t*)0x7fff00200bb4 = 0x0;
    *(uint8_t*)0x7fff00200bb3 = 0x0;
    *(uint8_t*)0x7fff00200bb2 = 0x0;
    *(uint8_t*)0x7fff00200bb1 = 0x0;
    *(uint128_t*)0x7fff00200bb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200bcf = 0x0;
    *(uint8_t*)0x7fff00200bce = 0x0;
    *(uint8_t*)0x7fff00200bcd = 0x0;
    *(uint8_t*)0x7fff00200bcc = 0x0;
    *(uint8_t*)0x7fff00200bcb = 0x0;
    *(uint8_t*)0x7fff00200bca = 0x0;
    *(uint8_t*)0x7fff00200bc9 = 0x0;
    *(uint8_t*)0x7fff00200bc8 = 0x0;
    *(uint8_t*)0x7fff00200bc7 = 0x0;
    *(uint8_t*)0x7fff00200bc6 = 0x0;
    *(uint8_t*)0x7fff00200bc5 = 0x0;
    *(uint8_t*)0x7fff00200bc4 = 0x0;
    *(uint8_t*)0x7fff00200bc3 = 0x0;
    *(uint8_t*)0x7fff00200bc2 = 0x0;
    *(uint8_t*)0x7fff00200bc1 = 0x0;
    *(uint128_t*)0x7fff00200bc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200bdf = 0x0;
    *(uint8_t*)0x7fff00200bde = 0x0;
    *(uint8_t*)0x7fff00200bdd = 0x0;
    *(uint8_t*)0x7fff00200bdc = 0x0;
    *(uint8_t*)0x7fff00200bdb = 0x0;
    *(uint8_t*)0x7fff00200bda = 0x0;
    *(uint8_t*)0x7fff00200bd9 = 0x0;
    *(uint8_t*)0x7fff00200bd8 = 0x0;
    *(uint8_t*)0x7fff00200bd7 = 0x0;
    *(uint8_t*)0x7fff00200bd6 = 0x0;
    *(uint8_t*)0x7fff00200bd5 = 0x0;
    *(uint8_t*)0x7fff00200bd4 = 0x0;
    *(uint8_t*)0x7fff00200bd3 = 0x0;
    *(uint8_t*)0x7fff00200bd2 = 0x0;
    *(uint8_t*)0x7fff00200bd1 = 0x0;
    *(uint128_t*)0x7fff00200bd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200bef = 0x0;
    *(uint8_t*)0x7fff00200bee = 0x0;
    *(uint8_t*)0x7fff00200bed = 0x0;
    *(uint8_t*)0x7fff00200bec = 0x0;
    *(uint8_t*)0x7fff00200beb = 0x0;
    *(uint8_t*)0x7fff00200bea = 0x0;
    *(uint8_t*)0x7fff00200be9 = 0x0;
    *(uint8_t*)0x7fff00200be8 = 0x0;
    *(uint8_t*)0x7fff00200be7 = 0x0;
    *(uint8_t*)0x7fff00200be6 = 0x0;
    *(uint8_t*)0x7fff00200be5 = 0x0;
    *(uint8_t*)0x7fff00200be4 = 0x0;
    *(uint8_t*)0x7fff00200be3 = 0x0;
    *(uint8_t*)0x7fff00200be2 = 0x0;
    *(uint8_t*)0x7fff00200be1 = 0x0;
    *(uint128_t*)0x7fff00200be0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t490;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200bff = 0x0;
    *(uint8_t*)0x7fff00200bfe = 0x0;
    *(uint8_t*)0x7fff00200bfd = 0x0;
    *(uint8_t*)0x7fff00200bfc = 0x0;
    *(uint8_t*)0x7fff00200bfb = 0x0;
    *(uint8_t*)0x7fff00200bfa = 0x0;
    *(uint8_t*)0x7fff00200bf9 = 0x0;
    *(uint8_t*)0x7fff00200bf8 = 0x0;
    *(uint8_t*)0x7fff00200bf7 = 0x0;
    *(uint8_t*)0x7fff00200bf6 = 0x0;
    *(uint8_t*)0x7fff00200bf5 = 0x0;
    *(uint8_t*)0x7fff00200bf4 = 0x0;
    *(uint8_t*)0x7fff00200bf3 = 0x0;
    *(uint8_t*)0x7fff00200bf2 = 0x0;
    *(uint8_t*)0x7fff00200bf1 = 0x0;
    *(uint128_t*)0x7fff00200bf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200c0f = 0x0;
    *(uint8_t*)0x7fff00200c0e = 0x0;
    *(uint8_t*)0x7fff00200c0d = 0x0;
    *(uint8_t*)0x7fff00200c0c = 0x0;
    *(uint8_t*)0x7fff00200c0b = 0x0;
    *(uint8_t*)0x7fff00200c0a = 0x0;
    *(uint8_t*)0x7fff00200c09 = 0x0;
    *(uint8_t*)0x7fff00200c08 = 0x0;
    *(uint8_t*)0x7fff00200c07 = 0x0;
    *(uint8_t*)0x7fff00200c06 = 0x0;
    *(uint8_t*)0x7fff00200c05 = 0x0;
    *(uint8_t*)0x7fff00200c04 = 0x0;
    *(uint8_t*)0x7fff00200c03 = 0x0;
    *(uint8_t*)0x7fff00200c02 = 0x0;
    *(uint8_t*)0x7fff00200c01 = 0x0;
    *(uint128_t*)0x7fff00200c00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200c1f = 0x0;
    *(uint8_t*)0x7fff00200c1e = 0x0;
    *(uint8_t*)0x7fff00200c1d = 0x0;
    *(uint8_t*)0x7fff00200c1c = 0x0;
    *(uint8_t*)0x7fff00200c1b = 0x0;
    *(uint8_t*)0x7fff00200c1a = 0x0;
    *(uint8_t*)0x7fff00200c19 = 0x0;
    *(uint8_t*)0x7fff00200c18 = 0x0;
    *(uint8_t*)0x7fff00200c17 = 0x0;
    *(uint8_t*)0x7fff00200c16 = 0x0;
    *(uint8_t*)0x7fff00200c15 = 0x0;
    *(uint8_t*)0x7fff00200c14 = 0x0;
    *(uint8_t*)0x7fff00200c13 = 0x0;
    *(uint8_t*)0x7fff00200c12 = 0x0;
    *(uint8_t*)0x7fff00200c11 = 0x0;
    *(uint128_t*)0x7fff00200c10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200c2f = 0x0;
    *(uint8_t*)0x7fff00200c2e = 0x0;
    *(uint8_t*)0x7fff00200c2d = 0x0;
    *(uint8_t*)0x7fff00200c2c = 0x0;
    *(uint8_t*)0x7fff00200c2b = 0x0;
    *(uint8_t*)0x7fff00200c2a = 0x0;
    *(uint8_t*)0x7fff00200c29 = 0x0;
    *(uint8_t*)0x7fff00200c28 = 0x0;
    *(uint8_t*)0x7fff00200c27 = 0x0;
    *(uint8_t*)0x7fff00200c26 = 0x0;
    *(uint8_t*)0x7fff00200c25 = 0x0;
    *(uint8_t*)0x7fff00200c24 = 0x0;
    *(uint8_t*)0x7fff00200c23 = 0x0;
    *(uint8_t*)0x7fff00200c22 = 0x0;
    *(uint8_t*)0x7fff00200c21 = 0x0;
    *(uint128_t*)0x7fff00200c20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200c3f = 0x0;
    *(uint8_t*)0x7fff00200c3e = 0x0;
    *(uint8_t*)0x7fff00200c3d = 0x0;
    *(uint8_t*)0x7fff00200c3c = 0x0;
    *(uint8_t*)0x7fff00200c3b = 0x0;
    *(uint8_t*)0x7fff00200c3a = 0x0;
    *(uint8_t*)0x7fff00200c39 = 0x0;
    *(uint8_t*)0x7fff00200c38 = 0x0;
    *(uint8_t*)0x7fff00200c37 = 0x0;
    *(uint8_t*)0x7fff00200c36 = 0x0;
    *(uint8_t*)0x7fff00200c35 = 0x0;
    *(uint8_t*)0x7fff00200c34 = 0x0;
    *(uint8_t*)0x7fff00200c33 = 0x0;
    *(uint8_t*)0x7fff00200c32 = 0x0;
    *(uint8_t*)0x7fff00200c31 = 0x0;
    *(uint128_t*)0x7fff00200c30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200c4f = 0x0;
    *(uint8_t*)0x7fff00200c4e = 0x0;
    *(uint8_t*)0x7fff00200c4d = 0x0;
    *(uint8_t*)0x7fff00200c4c = 0x0;
    *(uint8_t*)0x7fff00200c4b = 0x0;
    *(uint8_t*)0x7fff00200c4a = 0x0;
    *(uint8_t*)0x7fff00200c49 = 0x0;
    *(uint8_t*)0x7fff00200c48 = 0x0;
    *(uint8_t*)0x7fff00200c47 = 0x0;
    *(uint8_t*)0x7fff00200c46 = 0x0;
    *(uint8_t*)0x7fff00200c45 = 0x0;
    *(uint8_t*)0x7fff00200c44 = 0x0;
    *(uint8_t*)0x7fff00200c43 = 0x0;
    *(uint8_t*)0x7fff00200c42 = 0x0;
    *(uint8_t*)0x7fff00200c41 = 0x0;
    *(uint128_t*)0x7fff00200c40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200c5f = 0x0;
    *(uint8_t*)0x7fff00200c5e = 0x0;
    *(uint8_t*)0x7fff00200c5d = 0x0;
    *(uint8_t*)0x7fff00200c5c = 0x0;
    *(uint8_t*)0x7fff00200c5b = 0x0;
    *(uint8_t*)0x7fff00200c5a = 0x0;
    *(uint8_t*)0x7fff00200c59 = 0x0;
    *(uint8_t*)0x7fff00200c58 = 0x0;
    *(uint8_t*)0x7fff00200c57 = 0x0;
    *(uint8_t*)0x7fff00200c56 = 0x0;
    *(uint8_t*)0x7fff00200c55 = 0x0;
    *(uint8_t*)0x7fff00200c54 = 0x0;
    *(uint8_t*)0x7fff00200c53 = 0x0;
    *(uint8_t*)0x7fff00200c52 = 0x0;
    *(uint8_t*)0x7fff00200c51 = 0x0;
    *(uint128_t*)0x7fff00200c50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200c6f = 0x0;
    *(uint8_t*)0x7fff00200c6e = 0x0;
    *(uint8_t*)0x7fff00200c6d = 0x0;
    *(uint8_t*)0x7fff00200c6c = 0x0;
    *(uint8_t*)0x7fff00200c6b = 0x0;
    *(uint8_t*)0x7fff00200c6a = 0x0;
    *(uint8_t*)0x7fff00200c69 = 0x0;
    *(uint8_t*)0x7fff00200c68 = 0x0;
    *(uint8_t*)0x7fff00200c67 = 0x0;
    *(uint8_t*)0x7fff00200c66 = 0x0;
    *(uint8_t*)0x7fff00200c65 = 0x0;
    *(uint8_t*)0x7fff00200c64 = 0x0;
    *(uint8_t*)0x7fff00200c63 = 0x0;
    *(uint8_t*)0x7fff00200c62 = 0x0;
    *(uint8_t*)0x7fff00200c61 = 0x0;
    *(uint128_t*)0x7fff00200c60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t491;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200c7f = 0x0;
    *(uint8_t*)0x7fff00200c7e = 0x0;
    *(uint8_t*)0x7fff00200c7d = 0x0;
    *(uint8_t*)0x7fff00200c7c = 0x0;
    *(uint8_t*)0x7fff00200c7b = 0x0;
    *(uint8_t*)0x7fff00200c7a = 0x0;
    *(uint8_t*)0x7fff00200c79 = 0x0;
    *(uint8_t*)0x7fff00200c78 = 0x0;
    *(uint8_t*)0x7fff00200c77 = 0x0;
    *(uint8_t*)0x7fff00200c76 = 0x0;
    *(uint8_t*)0x7fff00200c75 = 0x0;
    *(uint8_t*)0x7fff00200c74 = 0x0;
    *(uint8_t*)0x7fff00200c73 = 0x0;
    *(uint8_t*)0x7fff00200c72 = 0x0;
    *(uint8_t*)0x7fff00200c71 = 0x0;
    *(uint128_t*)0x7fff00200c70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200c8f = 0x0;
    *(uint8_t*)0x7fff00200c8e = 0x0;
    *(uint8_t*)0x7fff00200c8d = 0x0;
    *(uint8_t*)0x7fff00200c8c = 0x0;
    *(uint8_t*)0x7fff00200c8b = 0x0;
    *(uint8_t*)0x7fff00200c8a = 0x0;
    *(uint8_t*)0x7fff00200c89 = 0x0;
    *(uint8_t*)0x7fff00200c88 = 0x0;
    *(uint8_t*)0x7fff00200c87 = 0x0;
    *(uint8_t*)0x7fff00200c86 = 0x0;
    *(uint8_t*)0x7fff00200c85 = 0x0;
    *(uint8_t*)0x7fff00200c84 = 0x0;
    *(uint8_t*)0x7fff00200c83 = 0x0;
    *(uint8_t*)0x7fff00200c82 = 0x0;
    *(uint8_t*)0x7fff00200c81 = 0x0;
    *(uint128_t*)0x7fff00200c80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200c9f = 0x0;
    *(uint8_t*)0x7fff00200c9e = 0x0;
    *(uint8_t*)0x7fff00200c9d = 0x0;
    *(uint8_t*)0x7fff00200c9c = 0x0;
    *(uint8_t*)0x7fff00200c9b = 0x0;
    *(uint8_t*)0x7fff00200c9a = 0x0;
    *(uint8_t*)0x7fff00200c99 = 0x0;
    *(uint8_t*)0x7fff00200c98 = 0x0;
    *(uint8_t*)0x7fff00200c97 = 0x0;
    *(uint8_t*)0x7fff00200c96 = 0x0;
    *(uint8_t*)0x7fff00200c95 = 0x0;
    *(uint8_t*)0x7fff00200c94 = 0x0;
    *(uint8_t*)0x7fff00200c93 = 0x0;
    *(uint8_t*)0x7fff00200c92 = 0x0;
    *(uint8_t*)0x7fff00200c91 = 0x0;
    *(uint128_t*)0x7fff00200c90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200caf = 0x0;
    *(uint8_t*)0x7fff00200cae = 0x0;
    *(uint8_t*)0x7fff00200cad = 0x0;
    *(uint8_t*)0x7fff00200cac = 0x0;
    *(uint8_t*)0x7fff00200cab = 0x0;
    *(uint8_t*)0x7fff00200caa = 0x0;
    *(uint8_t*)0x7fff00200ca9 = 0x0;
    *(uint8_t*)0x7fff00200ca8 = 0x0;
    *(uint8_t*)0x7fff00200ca7 = 0x0;
    *(uint8_t*)0x7fff00200ca6 = 0x0;
    *(uint8_t*)0x7fff00200ca5 = 0x0;
    *(uint8_t*)0x7fff00200ca4 = 0x0;
    *(uint8_t*)0x7fff00200ca3 = 0x0;
    *(uint8_t*)0x7fff00200ca2 = 0x0;
    *(uint8_t*)0x7fff00200ca1 = 0x0;
    *(uint128_t*)0x7fff00200ca0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200cbf = 0x0;
    *(uint8_t*)0x7fff00200cbe = 0x0;
    *(uint8_t*)0x7fff00200cbd = 0x0;
    *(uint8_t*)0x7fff00200cbc = 0x0;
    *(uint8_t*)0x7fff00200cbb = 0x0;
    *(uint8_t*)0x7fff00200cba = 0x0;
    *(uint8_t*)0x7fff00200cb9 = 0x0;
    *(uint8_t*)0x7fff00200cb8 = 0x0;
    *(uint8_t*)0x7fff00200cb7 = 0x0;
    *(uint8_t*)0x7fff00200cb6 = 0x0;
    *(uint8_t*)0x7fff00200cb5 = 0x0;
    *(uint8_t*)0x7fff00200cb4 = 0x0;
    *(uint8_t*)0x7fff00200cb3 = 0x0;
    *(uint8_t*)0x7fff00200cb2 = 0x0;
    *(uint8_t*)0x7fff00200cb1 = 0x0;
    *(uint128_t*)0x7fff00200cb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200ccf = 0x0;
    *(uint8_t*)0x7fff00200cce = 0x0;
    *(uint8_t*)0x7fff00200ccd = 0x0;
    *(uint8_t*)0x7fff00200ccc = 0x0;
    *(uint8_t*)0x7fff00200ccb = 0x0;
    *(uint8_t*)0x7fff00200cca = 0x0;
    *(uint8_t*)0x7fff00200cc9 = 0x0;
    *(uint8_t*)0x7fff00200cc8 = 0x0;
    *(uint8_t*)0x7fff00200cc7 = 0x0;
    *(uint8_t*)0x7fff00200cc6 = 0x0;
    *(uint8_t*)0x7fff00200cc5 = 0x0;
    *(uint8_t*)0x7fff00200cc4 = 0x0;
    *(uint8_t*)0x7fff00200cc3 = 0x0;
    *(uint8_t*)0x7fff00200cc2 = 0x0;
    *(uint8_t*)0x7fff00200cc1 = 0x0;
    *(uint128_t*)0x7fff00200cc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200cdf = 0x0;
    *(uint8_t*)0x7fff00200cde = 0x0;
    *(uint8_t*)0x7fff00200cdd = 0x0;
    *(uint8_t*)0x7fff00200cdc = 0x0;
    *(uint8_t*)0x7fff00200cdb = 0x0;
    *(uint8_t*)0x7fff00200cda = 0x0;
    *(uint8_t*)0x7fff00200cd9 = 0x0;
    *(uint8_t*)0x7fff00200cd8 = 0x0;
    *(uint8_t*)0x7fff00200cd7 = 0x0;
    *(uint8_t*)0x7fff00200cd6 = 0x0;
    *(uint8_t*)0x7fff00200cd5 = 0x0;
    *(uint8_t*)0x7fff00200cd4 = 0x0;
    *(uint8_t*)0x7fff00200cd3 = 0x0;
    *(uint8_t*)0x7fff00200cd2 = 0x0;
    *(uint8_t*)0x7fff00200cd1 = 0x0;
    *(uint128_t*)0x7fff00200cd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200cef = 0x0;
    *(uint8_t*)0x7fff00200cee = 0x0;
    *(uint8_t*)0x7fff00200ced = 0x0;
    *(uint8_t*)0x7fff00200cec = 0x0;
    *(uint8_t*)0x7fff00200ceb = 0x0;
    *(uint8_t*)0x7fff00200cea = 0x0;
    *(uint8_t*)0x7fff00200ce9 = 0x0;
    *(uint8_t*)0x7fff00200ce8 = 0x0;
    *(uint8_t*)0x7fff00200ce7 = 0x0;
    *(uint8_t*)0x7fff00200ce6 = 0x0;
    *(uint8_t*)0x7fff00200ce5 = 0x0;
    *(uint8_t*)0x7fff00200ce4 = 0x0;
    *(uint8_t*)0x7fff00200ce3 = 0x0;
    *(uint8_t*)0x7fff00200ce2 = 0x0;
    *(uint8_t*)0x7fff00200ce1 = 0x0;
    *(uint128_t*)0x7fff00200ce0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t492;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200cff = 0x0;
    *(uint8_t*)0x7fff00200cfe = 0x0;
    *(uint8_t*)0x7fff00200cfd = 0x0;
    *(uint8_t*)0x7fff00200cfc = 0x0;
    *(uint8_t*)0x7fff00200cfb = 0x0;
    *(uint8_t*)0x7fff00200cfa = 0x0;
    *(uint8_t*)0x7fff00200cf9 = 0x0;
    *(uint8_t*)0x7fff00200cf8 = 0x0;
    *(uint8_t*)0x7fff00200cf7 = 0x0;
    *(uint8_t*)0x7fff00200cf6 = 0x0;
    *(uint8_t*)0x7fff00200cf5 = 0x0;
    *(uint8_t*)0x7fff00200cf4 = 0x0;
    *(uint8_t*)0x7fff00200cf3 = 0x0;
    *(uint8_t*)0x7fff00200cf2 = 0x0;
    *(uint8_t*)0x7fff00200cf1 = 0x0;
    *(uint128_t*)0x7fff00200cf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200d0f = 0x0;
    *(uint8_t*)0x7fff00200d0e = 0x0;
    *(uint8_t*)0x7fff00200d0d = 0x0;
    *(uint8_t*)0x7fff00200d0c = 0x0;
    *(uint8_t*)0x7fff00200d0b = 0x0;
    *(uint8_t*)0x7fff00200d0a = 0x0;
    *(uint8_t*)0x7fff00200d09 = 0x0;
    *(uint8_t*)0x7fff00200d08 = 0x0;
    *(uint8_t*)0x7fff00200d07 = 0x0;
    *(uint8_t*)0x7fff00200d06 = 0x0;
    *(uint8_t*)0x7fff00200d05 = 0x0;
    *(uint8_t*)0x7fff00200d04 = 0x0;
    *(uint8_t*)0x7fff00200d03 = 0x0;
    *(uint8_t*)0x7fff00200d02 = 0x0;
    *(uint8_t*)0x7fff00200d01 = 0x0;
    *(uint128_t*)0x7fff00200d00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200d1f = 0x0;
    *(uint8_t*)0x7fff00200d1e = 0x0;
    *(uint8_t*)0x7fff00200d1d = 0x0;
    *(uint8_t*)0x7fff00200d1c = 0x0;
    *(uint8_t*)0x7fff00200d1b = 0x0;
    *(uint8_t*)0x7fff00200d1a = 0x0;
    *(uint8_t*)0x7fff00200d19 = 0x0;
    *(uint8_t*)0x7fff00200d18 = 0x0;
    *(uint8_t*)0x7fff00200d17 = 0x0;
    *(uint8_t*)0x7fff00200d16 = 0x0;
    *(uint8_t*)0x7fff00200d15 = 0x0;
    *(uint8_t*)0x7fff00200d14 = 0x0;
    *(uint8_t*)0x7fff00200d13 = 0x0;
    *(uint8_t*)0x7fff00200d12 = 0x0;
    *(uint8_t*)0x7fff00200d11 = 0x0;
    *(uint128_t*)0x7fff00200d10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200d2f = 0x0;
    *(uint8_t*)0x7fff00200d2e = 0x0;
    *(uint8_t*)0x7fff00200d2d = 0x0;
    *(uint8_t*)0x7fff00200d2c = 0x0;
    *(uint8_t*)0x7fff00200d2b = 0x0;
    *(uint8_t*)0x7fff00200d2a = 0x0;
    *(uint8_t*)0x7fff00200d29 = 0x0;
    *(uint8_t*)0x7fff00200d28 = 0x0;
    *(uint8_t*)0x7fff00200d27 = 0x0;
    *(uint8_t*)0x7fff00200d26 = 0x0;
    *(uint8_t*)0x7fff00200d25 = 0x0;
    *(uint8_t*)0x7fff00200d24 = 0x0;
    *(uint8_t*)0x7fff00200d23 = 0x0;
    *(uint8_t*)0x7fff00200d22 = 0x0;
    *(uint8_t*)0x7fff00200d21 = 0x0;
    *(uint128_t*)0x7fff00200d20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200d3f = 0x0;
    *(uint8_t*)0x7fff00200d3e = 0x0;
    *(uint8_t*)0x7fff00200d3d = 0x0;
    *(uint8_t*)0x7fff00200d3c = 0x0;
    *(uint8_t*)0x7fff00200d3b = 0x0;
    *(uint8_t*)0x7fff00200d3a = 0x0;
    *(uint8_t*)0x7fff00200d39 = 0x0;
    *(uint8_t*)0x7fff00200d38 = 0x0;
    *(uint8_t*)0x7fff00200d37 = 0x0;
    *(uint8_t*)0x7fff00200d36 = 0x0;
    *(uint8_t*)0x7fff00200d35 = 0x0;
    *(uint8_t*)0x7fff00200d34 = 0x0;
    *(uint8_t*)0x7fff00200d33 = 0x0;
    *(uint8_t*)0x7fff00200d32 = 0x0;
    *(uint8_t*)0x7fff00200d31 = 0x0;
    *(uint128_t*)0x7fff00200d30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200d4f = 0x0;
    *(uint8_t*)0x7fff00200d4e = 0x0;
    *(uint8_t*)0x7fff00200d4d = 0x0;
    *(uint8_t*)0x7fff00200d4c = 0x0;
    *(uint8_t*)0x7fff00200d4b = 0x0;
    *(uint8_t*)0x7fff00200d4a = 0x0;
    *(uint8_t*)0x7fff00200d49 = 0x0;
    *(uint8_t*)0x7fff00200d48 = 0x0;
    *(uint8_t*)0x7fff00200d47 = 0x0;
    *(uint8_t*)0x7fff00200d46 = 0x0;
    *(uint8_t*)0x7fff00200d45 = 0x0;
    *(uint8_t*)0x7fff00200d44 = 0x0;
    *(uint8_t*)0x7fff00200d43 = 0x0;
    *(uint8_t*)0x7fff00200d42 = 0x0;
    *(uint8_t*)0x7fff00200d41 = 0x0;
    *(uint128_t*)0x7fff00200d40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200d5f = 0x0;
    *(uint8_t*)0x7fff00200d5e = 0x0;
    *(uint8_t*)0x7fff00200d5d = 0x0;
    *(uint8_t*)0x7fff00200d5c = 0x0;
    *(uint8_t*)0x7fff00200d5b = 0x0;
    *(uint8_t*)0x7fff00200d5a = 0x0;
    *(uint8_t*)0x7fff00200d59 = 0x0;
    *(uint8_t*)0x7fff00200d58 = 0x0;
    *(uint8_t*)0x7fff00200d57 = 0x0;
    *(uint8_t*)0x7fff00200d56 = 0x0;
    *(uint8_t*)0x7fff00200d55 = 0x0;
    *(uint8_t*)0x7fff00200d54 = 0x0;
    *(uint8_t*)0x7fff00200d53 = 0x0;
    *(uint8_t*)0x7fff00200d52 = 0x0;
    *(uint8_t*)0x7fff00200d51 = 0x0;
    *(uint128_t*)0x7fff00200d50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200d6f = 0x0;
    *(uint8_t*)0x7fff00200d6e = 0x0;
    *(uint8_t*)0x7fff00200d6d = 0x0;
    *(uint8_t*)0x7fff00200d6c = 0x0;
    *(uint8_t*)0x7fff00200d6b = 0x0;
    *(uint8_t*)0x7fff00200d6a = 0x0;
    *(uint8_t*)0x7fff00200d69 = 0x0;
    *(uint8_t*)0x7fff00200d68 = 0x0;
    *(uint8_t*)0x7fff00200d67 = 0x0;
    *(uint8_t*)0x7fff00200d66 = 0x0;
    *(uint8_t*)0x7fff00200d65 = 0x0;
    *(uint8_t*)0x7fff00200d64 = 0x0;
    *(uint8_t*)0x7fff00200d63 = 0x0;
    *(uint8_t*)0x7fff00200d62 = 0x0;
    *(uint8_t*)0x7fff00200d61 = 0x0;
    *(uint128_t*)0x7fff00200d60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t493;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200d7f = 0x0;
    *(uint8_t*)0x7fff00200d7e = 0x0;
    *(uint8_t*)0x7fff00200d7d = 0x0;
    *(uint8_t*)0x7fff00200d7c = 0x0;
    *(uint8_t*)0x7fff00200d7b = 0x0;
    *(uint8_t*)0x7fff00200d7a = 0x0;
    *(uint8_t*)0x7fff00200d79 = 0x0;
    *(uint8_t*)0x7fff00200d78 = 0x0;
    *(uint8_t*)0x7fff00200d77 = 0x0;
    *(uint8_t*)0x7fff00200d76 = 0x0;
    *(uint8_t*)0x7fff00200d75 = 0x0;
    *(uint8_t*)0x7fff00200d74 = 0x0;
    *(uint8_t*)0x7fff00200d73 = 0x0;
    *(uint8_t*)0x7fff00200d72 = 0x0;
    *(uint8_t*)0x7fff00200d71 = 0x0;
    *(uint128_t*)0x7fff00200d70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200d8f = 0x0;
    *(uint8_t*)0x7fff00200d8e = 0x0;
    *(uint8_t*)0x7fff00200d8d = 0x0;
    *(uint8_t*)0x7fff00200d8c = 0x0;
    *(uint8_t*)0x7fff00200d8b = 0x0;
    *(uint8_t*)0x7fff00200d8a = 0x0;
    *(uint8_t*)0x7fff00200d89 = 0x0;
    *(uint8_t*)0x7fff00200d88 = 0x0;
    *(uint8_t*)0x7fff00200d87 = 0x0;
    *(uint8_t*)0x7fff00200d86 = 0x0;
    *(uint8_t*)0x7fff00200d85 = 0x0;
    *(uint8_t*)0x7fff00200d84 = 0x0;
    *(uint8_t*)0x7fff00200d83 = 0x0;
    *(uint8_t*)0x7fff00200d82 = 0x0;
    *(uint8_t*)0x7fff00200d81 = 0x0;
    *(uint128_t*)0x7fff00200d80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200d9f = 0x0;
    *(uint8_t*)0x7fff00200d9e = 0x0;
    *(uint8_t*)0x7fff00200d9d = 0x0;
    *(uint8_t*)0x7fff00200d9c = 0x0;
    *(uint8_t*)0x7fff00200d9b = 0x0;
    *(uint8_t*)0x7fff00200d9a = 0x0;
    *(uint8_t*)0x7fff00200d99 = 0x0;
    *(uint8_t*)0x7fff00200d98 = 0x0;
    *(uint8_t*)0x7fff00200d97 = 0x0;
    *(uint8_t*)0x7fff00200d96 = 0x0;
    *(uint8_t*)0x7fff00200d95 = 0x0;
    *(uint8_t*)0x7fff00200d94 = 0x0;
    *(uint8_t*)0x7fff00200d93 = 0x0;
    *(uint8_t*)0x7fff00200d92 = 0x0;
    *(uint8_t*)0x7fff00200d91 = 0x0;
    *(uint128_t*)0x7fff00200d90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200daf = 0x0;
    *(uint8_t*)0x7fff00200dae = 0x0;
    *(uint8_t*)0x7fff00200dad = 0x0;
    *(uint8_t*)0x7fff00200dac = 0x0;
    *(uint8_t*)0x7fff00200dab = 0x0;
    *(uint8_t*)0x7fff00200daa = 0x0;
    *(uint8_t*)0x7fff00200da9 = 0x0;
    *(uint8_t*)0x7fff00200da8 = 0x0;
    *(uint8_t*)0x7fff00200da7 = 0x0;
    *(uint8_t*)0x7fff00200da6 = 0x0;
    *(uint8_t*)0x7fff00200da5 = 0x0;
    *(uint8_t*)0x7fff00200da4 = 0x0;
    *(uint8_t*)0x7fff00200da3 = 0x0;
    *(uint8_t*)0x7fff00200da2 = 0x0;
    *(uint8_t*)0x7fff00200da1 = 0x0;
    *(uint128_t*)0x7fff00200da0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200dbf = 0x0;
    *(uint8_t*)0x7fff00200dbe = 0x0;
    *(uint8_t*)0x7fff00200dbd = 0x0;
    *(uint8_t*)0x7fff00200dbc = 0x0;
    *(uint8_t*)0x7fff00200dbb = 0x0;
    *(uint8_t*)0x7fff00200dba = 0x0;
    *(uint8_t*)0x7fff00200db9 = 0x0;
    *(uint8_t*)0x7fff00200db8 = 0x0;
    *(uint8_t*)0x7fff00200db7 = 0x0;
    *(uint8_t*)0x7fff00200db6 = 0x0;
    *(uint8_t*)0x7fff00200db5 = 0x0;
    *(uint8_t*)0x7fff00200db4 = 0x0;
    *(uint8_t*)0x7fff00200db3 = 0x0;
    *(uint8_t*)0x7fff00200db2 = 0x0;
    *(uint8_t*)0x7fff00200db1 = 0x0;
    *(uint128_t*)0x7fff00200db0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200dcf = 0x0;
    *(uint8_t*)0x7fff00200dce = 0x0;
    *(uint8_t*)0x7fff00200dcd = 0x0;
    *(uint8_t*)0x7fff00200dcc = 0x0;
    *(uint8_t*)0x7fff00200dcb = 0x0;
    *(uint8_t*)0x7fff00200dca = 0x0;
    *(uint8_t*)0x7fff00200dc9 = 0x0;
    *(uint8_t*)0x7fff00200dc8 = 0x0;
    *(uint8_t*)0x7fff00200dc7 = 0x0;
    *(uint8_t*)0x7fff00200dc6 = 0x0;
    *(uint8_t*)0x7fff00200dc5 = 0x0;
    *(uint8_t*)0x7fff00200dc4 = 0x0;
    *(uint8_t*)0x7fff00200dc3 = 0x0;
    *(uint8_t*)0x7fff00200dc2 = 0x0;
    *(uint8_t*)0x7fff00200dc1 = 0x0;
    *(uint128_t*)0x7fff00200dc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200ddf = 0x0;
    *(uint8_t*)0x7fff00200dde = 0x0;
    *(uint8_t*)0x7fff00200ddd = 0x0;
    *(uint8_t*)0x7fff00200ddc = 0x0;
    *(uint8_t*)0x7fff00200ddb = 0x0;
    *(uint8_t*)0x7fff00200dda = 0x0;
    *(uint8_t*)0x7fff00200dd9 = 0x0;
    *(uint8_t*)0x7fff00200dd8 = 0x0;
    *(uint8_t*)0x7fff00200dd7 = 0x0;
    *(uint8_t*)0x7fff00200dd6 = 0x0;
    *(uint8_t*)0x7fff00200dd5 = 0x0;
    *(uint8_t*)0x7fff00200dd4 = 0x0;
    *(uint8_t*)0x7fff00200dd3 = 0x0;
    *(uint8_t*)0x7fff00200dd2 = 0x0;
    *(uint8_t*)0x7fff00200dd1 = 0x0;
    *(uint128_t*)0x7fff00200dd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200def = 0x0;
    *(uint8_t*)0x7fff00200dee = 0x0;
    *(uint8_t*)0x7fff00200ded = 0x0;
    *(uint8_t*)0x7fff00200dec = 0x0;
    *(uint8_t*)0x7fff00200deb = 0x0;
    *(uint8_t*)0x7fff00200dea = 0x0;
    *(uint8_t*)0x7fff00200de9 = 0x0;
    *(uint8_t*)0x7fff00200de8 = 0x0;
    *(uint8_t*)0x7fff00200de7 = 0x0;
    *(uint8_t*)0x7fff00200de6 = 0x0;
    *(uint8_t*)0x7fff00200de5 = 0x0;
    *(uint8_t*)0x7fff00200de4 = 0x0;
    *(uint8_t*)0x7fff00200de3 = 0x0;
    *(uint8_t*)0x7fff00200de2 = 0x0;
    *(uint8_t*)0x7fff00200de1 = 0x0;
    *(uint128_t*)0x7fff00200de0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t494;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200dff = 0x0;
    *(uint8_t*)0x7fff00200dfe = 0x0;
    *(uint8_t*)0x7fff00200dfd = 0x0;
    *(uint8_t*)0x7fff00200dfc = 0x0;
    *(uint8_t*)0x7fff00200dfb = 0x0;
    *(uint8_t*)0x7fff00200dfa = 0x0;
    *(uint8_t*)0x7fff00200df9 = 0x0;
    *(uint8_t*)0x7fff00200df8 = 0x0;
    *(uint8_t*)0x7fff00200df7 = 0x0;
    *(uint8_t*)0x7fff00200df6 = 0x0;
    *(uint8_t*)0x7fff00200df5 = 0x0;
    *(uint8_t*)0x7fff00200df4 = 0x0;
    *(uint8_t*)0x7fff00200df3 = 0x0;
    *(uint8_t*)0x7fff00200df2 = 0x0;
    *(uint8_t*)0x7fff00200df1 = 0x0;
    *(uint128_t*)0x7fff00200df0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200e0f = 0x0;
    *(uint8_t*)0x7fff00200e0e = 0x0;
    *(uint8_t*)0x7fff00200e0d = 0x0;
    *(uint8_t*)0x7fff00200e0c = 0x0;
    *(uint8_t*)0x7fff00200e0b = 0x0;
    *(uint8_t*)0x7fff00200e0a = 0x0;
    *(uint8_t*)0x7fff00200e09 = 0x0;
    *(uint8_t*)0x7fff00200e08 = 0x0;
    *(uint8_t*)0x7fff00200e07 = 0x0;
    *(uint8_t*)0x7fff00200e06 = 0x0;
    *(uint8_t*)0x7fff00200e05 = 0x0;
    *(uint8_t*)0x7fff00200e04 = 0x0;
    *(uint8_t*)0x7fff00200e03 = 0x0;
    *(uint8_t*)0x7fff00200e02 = 0x0;
    *(uint8_t*)0x7fff00200e01 = 0x0;
    *(uint128_t*)0x7fff00200e00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200e1f = 0x0;
    *(uint8_t*)0x7fff00200e1e = 0x0;
    *(uint8_t*)0x7fff00200e1d = 0x0;
    *(uint8_t*)0x7fff00200e1c = 0x0;
    *(uint8_t*)0x7fff00200e1b = 0x0;
    *(uint8_t*)0x7fff00200e1a = 0x0;
    *(uint8_t*)0x7fff00200e19 = 0x0;
    *(uint8_t*)0x7fff00200e18 = 0x0;
    *(uint8_t*)0x7fff00200e17 = 0x0;
    *(uint8_t*)0x7fff00200e16 = 0x0;
    *(uint8_t*)0x7fff00200e15 = 0x0;
    *(uint8_t*)0x7fff00200e14 = 0x0;
    *(uint8_t*)0x7fff00200e13 = 0x0;
    *(uint8_t*)0x7fff00200e12 = 0x0;
    *(uint8_t*)0x7fff00200e11 = 0x0;
    *(uint128_t*)0x7fff00200e10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200e2f = 0x0;
    *(uint8_t*)0x7fff00200e2e = 0x0;
    *(uint8_t*)0x7fff00200e2d = 0x0;
    *(uint8_t*)0x7fff00200e2c = 0x0;
    *(uint8_t*)0x7fff00200e2b = 0x0;
    *(uint8_t*)0x7fff00200e2a = 0x0;
    *(uint8_t*)0x7fff00200e29 = 0x0;
    *(uint8_t*)0x7fff00200e28 = 0x0;
    *(uint8_t*)0x7fff00200e27 = 0x0;
    *(uint8_t*)0x7fff00200e26 = 0x0;
    *(uint8_t*)0x7fff00200e25 = 0x0;
    *(uint8_t*)0x7fff00200e24 = 0x0;
    *(uint8_t*)0x7fff00200e23 = 0x0;
    *(uint8_t*)0x7fff00200e22 = 0x0;
    *(uint8_t*)0x7fff00200e21 = 0x0;
    *(uint128_t*)0x7fff00200e20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200e3f = 0x0;
    *(uint8_t*)0x7fff00200e3e = 0x0;
    *(uint8_t*)0x7fff00200e3d = 0x0;
    *(uint8_t*)0x7fff00200e3c = 0x0;
    *(uint8_t*)0x7fff00200e3b = 0x0;
    *(uint8_t*)0x7fff00200e3a = 0x0;
    *(uint8_t*)0x7fff00200e39 = 0x0;
    *(uint8_t*)0x7fff00200e38 = 0x0;
    *(uint8_t*)0x7fff00200e37 = 0x0;
    *(uint8_t*)0x7fff00200e36 = 0x0;
    *(uint8_t*)0x7fff00200e35 = 0x0;
    *(uint8_t*)0x7fff00200e34 = 0x0;
    *(uint8_t*)0x7fff00200e33 = 0x0;
    *(uint8_t*)0x7fff00200e32 = 0x0;
    *(uint8_t*)0x7fff00200e31 = 0x0;
    *(uint128_t*)0x7fff00200e30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200e4f = 0x0;
    *(uint8_t*)0x7fff00200e4e = 0x0;
    *(uint8_t*)0x7fff00200e4d = 0x0;
    *(uint8_t*)0x7fff00200e4c = 0x0;
    *(uint8_t*)0x7fff00200e4b = 0x0;
    *(uint8_t*)0x7fff00200e4a = 0x0;
    *(uint8_t*)0x7fff00200e49 = 0x0;
    *(uint8_t*)0x7fff00200e48 = 0x0;
    *(uint8_t*)0x7fff00200e47 = 0x0;
    *(uint8_t*)0x7fff00200e46 = 0x0;
    *(uint8_t*)0x7fff00200e45 = 0x0;
    *(uint8_t*)0x7fff00200e44 = 0x0;
    *(uint8_t*)0x7fff00200e43 = 0x0;
    *(uint8_t*)0x7fff00200e42 = 0x0;
    *(uint8_t*)0x7fff00200e41 = 0x0;
    *(uint128_t*)0x7fff00200e40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200e5f = 0x0;
    *(uint8_t*)0x7fff00200e5e = 0x0;
    *(uint8_t*)0x7fff00200e5d = 0x0;
    *(uint8_t*)0x7fff00200e5c = 0x0;
    *(uint8_t*)0x7fff00200e5b = 0x0;
    *(uint8_t*)0x7fff00200e5a = 0x0;
    *(uint8_t*)0x7fff00200e59 = 0x0;
    *(uint8_t*)0x7fff00200e58 = 0x0;
    *(uint8_t*)0x7fff00200e57 = 0x0;
    *(uint8_t*)0x7fff00200e56 = 0x0;
    *(uint8_t*)0x7fff00200e55 = 0x0;
    *(uint8_t*)0x7fff00200e54 = 0x0;
    *(uint8_t*)0x7fff00200e53 = 0x0;
    *(uint8_t*)0x7fff00200e52 = 0x0;
    *(uint8_t*)0x7fff00200e51 = 0x0;
    *(uint128_t*)0x7fff00200e50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200e6f = 0x0;
    *(uint8_t*)0x7fff00200e6e = 0x0;
    *(uint8_t*)0x7fff00200e6d = 0x0;
    *(uint8_t*)0x7fff00200e6c = 0x0;
    *(uint8_t*)0x7fff00200e6b = 0x0;
    *(uint8_t*)0x7fff00200e6a = 0x0;
    *(uint8_t*)0x7fff00200e69 = 0x0;
    *(uint8_t*)0x7fff00200e68 = 0x0;
    *(uint8_t*)0x7fff00200e67 = 0x0;
    *(uint8_t*)0x7fff00200e66 = 0x0;
    *(uint8_t*)0x7fff00200e65 = 0x0;
    *(uint8_t*)0x7fff00200e64 = 0x0;
    *(uint8_t*)0x7fff00200e63 = 0x0;
    *(uint8_t*)0x7fff00200e62 = 0x0;
    *(uint8_t*)0x7fff00200e61 = 0x0;
    *(uint128_t*)0x7fff00200e60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t495;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200e7f = 0x0;
    *(uint8_t*)0x7fff00200e7e = 0x0;
    *(uint8_t*)0x7fff00200e7d = 0x0;
    *(uint8_t*)0x7fff00200e7c = 0x0;
    *(uint8_t*)0x7fff00200e7b = 0x0;
    *(uint8_t*)0x7fff00200e7a = 0x0;
    *(uint8_t*)0x7fff00200e79 = 0x0;
    *(uint8_t*)0x7fff00200e78 = 0x0;
    *(uint8_t*)0x7fff00200e77 = 0x0;
    *(uint8_t*)0x7fff00200e76 = 0x0;
    *(uint8_t*)0x7fff00200e75 = 0x0;
    *(uint8_t*)0x7fff00200e74 = 0x0;
    *(uint8_t*)0x7fff00200e73 = 0x0;
    *(uint8_t*)0x7fff00200e72 = 0x0;
    *(uint8_t*)0x7fff00200e71 = 0x0;
    *(uint128_t*)0x7fff00200e70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200e8f = 0x0;
    *(uint8_t*)0x7fff00200e8e = 0x0;
    *(uint8_t*)0x7fff00200e8d = 0x0;
    *(uint8_t*)0x7fff00200e8c = 0x0;
    *(uint8_t*)0x7fff00200e8b = 0x0;
    *(uint8_t*)0x7fff00200e8a = 0x0;
    *(uint8_t*)0x7fff00200e89 = 0x0;
    *(uint8_t*)0x7fff00200e88 = 0x0;
    *(uint8_t*)0x7fff00200e87 = 0x0;
    *(uint8_t*)0x7fff00200e86 = 0x0;
    *(uint8_t*)0x7fff00200e85 = 0x0;
    *(uint8_t*)0x7fff00200e84 = 0x0;
    *(uint8_t*)0x7fff00200e83 = 0x0;
    *(uint8_t*)0x7fff00200e82 = 0x0;
    *(uint8_t*)0x7fff00200e81 = 0x0;
    *(uint128_t*)0x7fff00200e80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200e9f = 0x0;
    *(uint8_t*)0x7fff00200e9e = 0x0;
    *(uint8_t*)0x7fff00200e9d = 0x0;
    *(uint8_t*)0x7fff00200e9c = 0x0;
    *(uint8_t*)0x7fff00200e9b = 0x0;
    *(uint8_t*)0x7fff00200e9a = 0x0;
    *(uint8_t*)0x7fff00200e99 = 0x0;
    *(uint8_t*)0x7fff00200e98 = 0x0;
    *(uint8_t*)0x7fff00200e97 = 0x0;
    *(uint8_t*)0x7fff00200e96 = 0x0;
    *(uint8_t*)0x7fff00200e95 = 0x0;
    *(uint8_t*)0x7fff00200e94 = 0x0;
    *(uint8_t*)0x7fff00200e93 = 0x0;
    *(uint8_t*)0x7fff00200e92 = 0x0;
    *(uint8_t*)0x7fff00200e91 = 0x0;
    *(uint128_t*)0x7fff00200e90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200eaf = 0x0;
    *(uint8_t*)0x7fff00200eae = 0x0;
    *(uint8_t*)0x7fff00200ead = 0x0;
    *(uint8_t*)0x7fff00200eac = 0x0;
    *(uint8_t*)0x7fff00200eab = 0x0;
    *(uint8_t*)0x7fff00200eaa = 0x0;
    *(uint8_t*)0x7fff00200ea9 = 0x0;
    *(uint8_t*)0x7fff00200ea8 = 0x0;
    *(uint8_t*)0x7fff00200ea7 = 0x0;
    *(uint8_t*)0x7fff00200ea6 = 0x0;
    *(uint8_t*)0x7fff00200ea5 = 0x0;
    *(uint8_t*)0x7fff00200ea4 = 0x0;
    *(uint8_t*)0x7fff00200ea3 = 0x0;
    *(uint8_t*)0x7fff00200ea2 = 0x0;
    *(uint8_t*)0x7fff00200ea1 = 0x0;
    *(uint128_t*)0x7fff00200ea0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200ebf = 0x0;
    *(uint8_t*)0x7fff00200ebe = 0x0;
    *(uint8_t*)0x7fff00200ebd = 0x0;
    *(uint8_t*)0x7fff00200ebc = 0x0;
    *(uint8_t*)0x7fff00200ebb = 0x0;
    *(uint8_t*)0x7fff00200eba = 0x0;
    *(uint8_t*)0x7fff00200eb9 = 0x0;
    *(uint8_t*)0x7fff00200eb8 = 0x0;
    *(uint8_t*)0x7fff00200eb7 = 0x0;
    *(uint8_t*)0x7fff00200eb6 = 0x0;
    *(uint8_t*)0x7fff00200eb5 = 0x0;
    *(uint8_t*)0x7fff00200eb4 = 0x0;
    *(uint8_t*)0x7fff00200eb3 = 0x0;
    *(uint8_t*)0x7fff00200eb2 = 0x0;
    *(uint8_t*)0x7fff00200eb1 = 0x0;
    *(uint128_t*)0x7fff00200eb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200ecf = 0x0;
    *(uint8_t*)0x7fff00200ece = 0x0;
    *(uint8_t*)0x7fff00200ecd = 0x0;
    *(uint8_t*)0x7fff00200ecc = 0x0;
    *(uint8_t*)0x7fff00200ecb = 0x0;
    *(uint8_t*)0x7fff00200eca = 0x0;
    *(uint8_t*)0x7fff00200ec9 = 0x0;
    *(uint8_t*)0x7fff00200ec8 = 0x0;
    *(uint8_t*)0x7fff00200ec7 = 0x0;
    *(uint8_t*)0x7fff00200ec6 = 0x0;
    *(uint8_t*)0x7fff00200ec5 = 0x0;
    *(uint8_t*)0x7fff00200ec4 = 0x0;
    *(uint8_t*)0x7fff00200ec3 = 0x0;
    *(uint8_t*)0x7fff00200ec2 = 0x0;
    *(uint8_t*)0x7fff00200ec1 = 0x0;
    *(uint128_t*)0x7fff00200ec0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200edf = 0x0;
    *(uint8_t*)0x7fff00200ede = 0x0;
    *(uint8_t*)0x7fff00200edd = 0x0;
    *(uint8_t*)0x7fff00200edc = 0x0;
    *(uint8_t*)0x7fff00200edb = 0x0;
    *(uint8_t*)0x7fff00200eda = 0x0;
    *(uint8_t*)0x7fff00200ed9 = 0x0;
    *(uint8_t*)0x7fff00200ed8 = 0x0;
    *(uint8_t*)0x7fff00200ed7 = 0x0;
    *(uint8_t*)0x7fff00200ed6 = 0x0;
    *(uint8_t*)0x7fff00200ed5 = 0x0;
    *(uint8_t*)0x7fff00200ed4 = 0x0;
    *(uint8_t*)0x7fff00200ed3 = 0x0;
    *(uint8_t*)0x7fff00200ed2 = 0x0;
    *(uint8_t*)0x7fff00200ed1 = 0x0;
    *(uint128_t*)0x7fff00200ed0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200eef = 0x0;
    *(uint8_t*)0x7fff00200eee = 0x0;
    *(uint8_t*)0x7fff00200eed = 0x0;
    *(uint8_t*)0x7fff00200eec = 0x0;
    *(uint8_t*)0x7fff00200eeb = 0x0;
    *(uint8_t*)0x7fff00200eea = 0x0;
    *(uint8_t*)0x7fff00200ee9 = 0x0;
    *(uint8_t*)0x7fff00200ee8 = 0x0;
    *(uint8_t*)0x7fff00200ee7 = 0x0;
    *(uint8_t*)0x7fff00200ee6 = 0x0;
    *(uint8_t*)0x7fff00200ee5 = 0x0;
    *(uint8_t*)0x7fff00200ee4 = 0x0;
    *(uint8_t*)0x7fff00200ee3 = 0x0;
    *(uint8_t*)0x7fff00200ee2 = 0x0;
    *(uint8_t*)0x7fff00200ee1 = 0x0;
    *(uint128_t*)0x7fff00200ee0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t496;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200eff = 0x0;
    *(uint8_t*)0x7fff00200efe = 0x0;
    *(uint8_t*)0x7fff00200efd = 0x0;
    *(uint8_t*)0x7fff00200efc = 0x0;
    *(uint8_t*)0x7fff00200efb = 0x0;
    *(uint8_t*)0x7fff00200efa = 0x0;
    *(uint8_t*)0x7fff00200ef9 = 0x0;
    *(uint8_t*)0x7fff00200ef8 = 0x0;
    *(uint8_t*)0x7fff00200ef7 = 0x0;
    *(uint8_t*)0x7fff00200ef6 = 0x0;
    *(uint8_t*)0x7fff00200ef5 = 0x0;
    *(uint8_t*)0x7fff00200ef4 = 0x0;
    *(uint8_t*)0x7fff00200ef3 = 0x0;
    *(uint8_t*)0x7fff00200ef2 = 0x0;
    *(uint8_t*)0x7fff00200ef1 = 0x0;
    *(uint128_t*)0x7fff00200ef0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200f0f = 0x0;
    *(uint8_t*)0x7fff00200f0e = 0x0;
    *(uint8_t*)0x7fff00200f0d = 0x0;
    *(uint8_t*)0x7fff00200f0c = 0x0;
    *(uint8_t*)0x7fff00200f0b = 0x0;
    *(uint8_t*)0x7fff00200f0a = 0x0;
    *(uint8_t*)0x7fff00200f09 = 0x0;
    *(uint8_t*)0x7fff00200f08 = 0x0;
    *(uint8_t*)0x7fff00200f07 = 0x0;
    *(uint8_t*)0x7fff00200f06 = 0x0;
    *(uint8_t*)0x7fff00200f05 = 0x0;
    *(uint8_t*)0x7fff00200f04 = 0x0;
    *(uint8_t*)0x7fff00200f03 = 0x0;
    *(uint8_t*)0x7fff00200f02 = 0x0;
    *(uint8_t*)0x7fff00200f01 = 0x0;
    *(uint128_t*)0x7fff00200f00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200f1f = 0x0;
    *(uint8_t*)0x7fff00200f1e = 0x0;
    *(uint8_t*)0x7fff00200f1d = 0x0;
    *(uint8_t*)0x7fff00200f1c = 0x0;
    *(uint8_t*)0x7fff00200f1b = 0x0;
    *(uint8_t*)0x7fff00200f1a = 0x0;
    *(uint8_t*)0x7fff00200f19 = 0x0;
    *(uint8_t*)0x7fff00200f18 = 0x0;
    *(uint8_t*)0x7fff00200f17 = 0x0;
    *(uint8_t*)0x7fff00200f16 = 0x0;
    *(uint8_t*)0x7fff00200f15 = 0x0;
    *(uint8_t*)0x7fff00200f14 = 0x0;
    *(uint8_t*)0x7fff00200f13 = 0x0;
    *(uint8_t*)0x7fff00200f12 = 0x0;
    *(uint8_t*)0x7fff00200f11 = 0x0;
    *(uint128_t*)0x7fff00200f10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200f2f = 0x0;
    *(uint8_t*)0x7fff00200f2e = 0x0;
    *(uint8_t*)0x7fff00200f2d = 0x0;
    *(uint8_t*)0x7fff00200f2c = 0x0;
    *(uint8_t*)0x7fff00200f2b = 0x0;
    *(uint8_t*)0x7fff00200f2a = 0x0;
    *(uint8_t*)0x7fff00200f29 = 0x0;
    *(uint8_t*)0x7fff00200f28 = 0x0;
    *(uint8_t*)0x7fff00200f27 = 0x0;
    *(uint8_t*)0x7fff00200f26 = 0x0;
    *(uint8_t*)0x7fff00200f25 = 0x0;
    *(uint8_t*)0x7fff00200f24 = 0x0;
    *(uint8_t*)0x7fff00200f23 = 0x0;
    *(uint8_t*)0x7fff00200f22 = 0x0;
    *(uint8_t*)0x7fff00200f21 = 0x0;
    *(uint128_t*)0x7fff00200f20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200f3f = 0x0;
    *(uint8_t*)0x7fff00200f3e = 0x0;
    *(uint8_t*)0x7fff00200f3d = 0x0;
    *(uint8_t*)0x7fff00200f3c = 0x0;
    *(uint8_t*)0x7fff00200f3b = 0x0;
    *(uint8_t*)0x7fff00200f3a = 0x0;
    *(uint8_t*)0x7fff00200f39 = 0x0;
    *(uint8_t*)0x7fff00200f38 = 0x0;
    *(uint8_t*)0x7fff00200f37 = 0x0;
    *(uint8_t*)0x7fff00200f36 = 0x0;
    *(uint8_t*)0x7fff00200f35 = 0x0;
    *(uint8_t*)0x7fff00200f34 = 0x0;
    *(uint8_t*)0x7fff00200f33 = 0x0;
    *(uint8_t*)0x7fff00200f32 = 0x0;
    *(uint8_t*)0x7fff00200f31 = 0x0;
    *(uint128_t*)0x7fff00200f30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200f4f = 0x0;
    *(uint8_t*)0x7fff00200f4e = 0x0;
    *(uint8_t*)0x7fff00200f4d = 0x0;
    *(uint8_t*)0x7fff00200f4c = 0x0;
    *(uint8_t*)0x7fff00200f4b = 0x0;
    *(uint8_t*)0x7fff00200f4a = 0x0;
    *(uint8_t*)0x7fff00200f49 = 0x0;
    *(uint8_t*)0x7fff00200f48 = 0x0;
    *(uint8_t*)0x7fff00200f47 = 0x0;
    *(uint8_t*)0x7fff00200f46 = 0x0;
    *(uint8_t*)0x7fff00200f45 = 0x0;
    *(uint8_t*)0x7fff00200f44 = 0x0;
    *(uint8_t*)0x7fff00200f43 = 0x0;
    *(uint8_t*)0x7fff00200f42 = 0x0;
    *(uint8_t*)0x7fff00200f41 = 0x0;
    *(uint128_t*)0x7fff00200f40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200f5f = 0x0;
    *(uint8_t*)0x7fff00200f5e = 0x0;
    *(uint8_t*)0x7fff00200f5d = 0x0;
    *(uint8_t*)0x7fff00200f5c = 0x0;
    *(uint8_t*)0x7fff00200f5b = 0x0;
    *(uint8_t*)0x7fff00200f5a = 0x0;
    *(uint8_t*)0x7fff00200f59 = 0x0;
    *(uint8_t*)0x7fff00200f58 = 0x0;
    *(uint8_t*)0x7fff00200f57 = 0x0;
    *(uint8_t*)0x7fff00200f56 = 0x0;
    *(uint8_t*)0x7fff00200f55 = 0x0;
    *(uint8_t*)0x7fff00200f54 = 0x0;
    *(uint8_t*)0x7fff00200f53 = 0x0;
    *(uint8_t*)0x7fff00200f52 = 0x0;
    *(uint8_t*)0x7fff00200f51 = 0x0;
    *(uint128_t*)0x7fff00200f50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200f6f = 0x0;
    *(uint8_t*)0x7fff00200f6e = 0x0;
    *(uint8_t*)0x7fff00200f6d = 0x0;
    *(uint8_t*)0x7fff00200f6c = 0x0;
    *(uint8_t*)0x7fff00200f6b = 0x0;
    *(uint8_t*)0x7fff00200f6a = 0x0;
    *(uint8_t*)0x7fff00200f69 = 0x0;
    *(uint8_t*)0x7fff00200f68 = 0x0;
    *(uint8_t*)0x7fff00200f67 = 0x0;
    *(uint8_t*)0x7fff00200f66 = 0x0;
    *(uint8_t*)0x7fff00200f65 = 0x0;
    *(uint8_t*)0x7fff00200f64 = 0x0;
    *(uint8_t*)0x7fff00200f63 = 0x0;
    *(uint8_t*)0x7fff00200f62 = 0x0;
    *(uint8_t*)0x7fff00200f61 = 0x0;
    *(uint128_t*)0x7fff00200f60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t497;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200f7f = 0x0;
    *(uint8_t*)0x7fff00200f7e = 0x0;
    *(uint8_t*)0x7fff00200f7d = 0x0;
    *(uint8_t*)0x7fff00200f7c = 0x0;
    *(uint8_t*)0x7fff00200f7b = 0x0;
    *(uint8_t*)0x7fff00200f7a = 0x0;
    *(uint8_t*)0x7fff00200f79 = 0x0;
    *(uint8_t*)0x7fff00200f78 = 0x0;
    *(uint8_t*)0x7fff00200f77 = 0x0;
    *(uint8_t*)0x7fff00200f76 = 0x0;
    *(uint8_t*)0x7fff00200f75 = 0x0;
    *(uint8_t*)0x7fff00200f74 = 0x0;
    *(uint8_t*)0x7fff00200f73 = 0x0;
    *(uint8_t*)0x7fff00200f72 = 0x0;
    *(uint8_t*)0x7fff00200f71 = 0x0;
    *(uint128_t*)0x7fff00200f70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200f8f = 0x0;
    *(uint8_t*)0x7fff00200f8e = 0x0;
    *(uint8_t*)0x7fff00200f8d = 0x0;
    *(uint8_t*)0x7fff00200f8c = 0x0;
    *(uint8_t*)0x7fff00200f8b = 0x0;
    *(uint8_t*)0x7fff00200f8a = 0x0;
    *(uint8_t*)0x7fff00200f89 = 0x0;
    *(uint8_t*)0x7fff00200f88 = 0x0;
    *(uint8_t*)0x7fff00200f87 = 0x0;
    *(uint8_t*)0x7fff00200f86 = 0x0;
    *(uint8_t*)0x7fff00200f85 = 0x0;
    *(uint8_t*)0x7fff00200f84 = 0x0;
    *(uint8_t*)0x7fff00200f83 = 0x0;
    *(uint8_t*)0x7fff00200f82 = 0x0;
    *(uint8_t*)0x7fff00200f81 = 0x0;
    *(uint128_t*)0x7fff00200f80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200f9f = 0x0;
    *(uint8_t*)0x7fff00200f9e = 0x0;
    *(uint8_t*)0x7fff00200f9d = 0x0;
    *(uint8_t*)0x7fff00200f9c = 0x0;
    *(uint8_t*)0x7fff00200f9b = 0x0;
    *(uint8_t*)0x7fff00200f9a = 0x0;
    *(uint8_t*)0x7fff00200f99 = 0x0;
    *(uint8_t*)0x7fff00200f98 = 0x0;
    *(uint8_t*)0x7fff00200f97 = 0x0;
    *(uint8_t*)0x7fff00200f96 = 0x0;
    *(uint8_t*)0x7fff00200f95 = 0x0;
    *(uint8_t*)0x7fff00200f94 = 0x0;
    *(uint8_t*)0x7fff00200f93 = 0x0;
    *(uint8_t*)0x7fff00200f92 = 0x0;
    *(uint8_t*)0x7fff00200f91 = 0x0;
    *(uint128_t*)0x7fff00200f90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200faf = 0x0;
    *(uint8_t*)0x7fff00200fae = 0x0;
    *(uint8_t*)0x7fff00200fad = 0x0;
    *(uint8_t*)0x7fff00200fac = 0x0;
    *(uint8_t*)0x7fff00200fab = 0x0;
    *(uint8_t*)0x7fff00200faa = 0x0;
    *(uint8_t*)0x7fff00200fa9 = 0x0;
    *(uint8_t*)0x7fff00200fa8 = 0x0;
    *(uint8_t*)0x7fff00200fa7 = 0x0;
    *(uint8_t*)0x7fff00200fa6 = 0x0;
    *(uint8_t*)0x7fff00200fa5 = 0x0;
    *(uint8_t*)0x7fff00200fa4 = 0x0;
    *(uint8_t*)0x7fff00200fa3 = 0x0;
    *(uint8_t*)0x7fff00200fa2 = 0x0;
    *(uint8_t*)0x7fff00200fa1 = 0x0;
    *(uint128_t*)0x7fff00200fa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200fbf = 0x0;
    *(uint8_t*)0x7fff00200fbe = 0x0;
    *(uint8_t*)0x7fff00200fbd = 0x0;
    *(uint8_t*)0x7fff00200fbc = 0x0;
    *(uint8_t*)0x7fff00200fbb = 0x0;
    *(uint8_t*)0x7fff00200fba = 0x0;
    *(uint8_t*)0x7fff00200fb9 = 0x0;
    *(uint8_t*)0x7fff00200fb8 = 0x0;
    *(uint8_t*)0x7fff00200fb7 = 0x0;
    *(uint8_t*)0x7fff00200fb6 = 0x0;
    *(uint8_t*)0x7fff00200fb5 = 0x0;
    *(uint8_t*)0x7fff00200fb4 = 0x0;
    *(uint8_t*)0x7fff00200fb3 = 0x0;
    *(uint8_t*)0x7fff00200fb2 = 0x0;
    *(uint8_t*)0x7fff00200fb1 = 0x0;
    *(uint128_t*)0x7fff00200fb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200fcf = 0x0;
    *(uint8_t*)0x7fff00200fce = 0x0;
    *(uint8_t*)0x7fff00200fcd = 0x0;
    *(uint8_t*)0x7fff00200fcc = 0x0;
    *(uint8_t*)0x7fff00200fcb = 0x0;
    *(uint8_t*)0x7fff00200fca = 0x0;
    *(uint8_t*)0x7fff00200fc9 = 0x0;
    *(uint8_t*)0x7fff00200fc8 = 0x0;
    *(uint8_t*)0x7fff00200fc7 = 0x0;
    *(uint8_t*)0x7fff00200fc6 = 0x0;
    *(uint8_t*)0x7fff00200fc5 = 0x0;
    *(uint8_t*)0x7fff00200fc4 = 0x0;
    *(uint8_t*)0x7fff00200fc3 = 0x0;
    *(uint8_t*)0x7fff00200fc2 = 0x0;
    *(uint8_t*)0x7fff00200fc1 = 0x0;
    *(uint128_t*)0x7fff00200fc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200fdf = 0x0;
    *(uint8_t*)0x7fff00200fde = 0x0;
    *(uint8_t*)0x7fff00200fdd = 0x0;
    *(uint8_t*)0x7fff00200fdc = 0x0;
    *(uint8_t*)0x7fff00200fdb = 0x0;
    *(uint8_t*)0x7fff00200fda = 0x0;
    *(uint8_t*)0x7fff00200fd9 = 0x0;
    *(uint8_t*)0x7fff00200fd8 = 0x0;
    *(uint8_t*)0x7fff00200fd7 = 0x0;
    *(uint8_t*)0x7fff00200fd6 = 0x0;
    *(uint8_t*)0x7fff00200fd5 = 0x0;
    *(uint8_t*)0x7fff00200fd4 = 0x0;
    *(uint8_t*)0x7fff00200fd3 = 0x0;
    *(uint8_t*)0x7fff00200fd2 = 0x0;
    *(uint8_t*)0x7fff00200fd1 = 0x0;
    *(uint128_t*)0x7fff00200fd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200fef = 0x0;
    *(uint8_t*)0x7fff00200fee = 0x0;
    *(uint8_t*)0x7fff00200fed = 0x0;
    *(uint8_t*)0x7fff00200fec = 0x0;
    *(uint8_t*)0x7fff00200feb = 0x0;
    *(uint8_t*)0x7fff00200fea = 0x0;
    *(uint8_t*)0x7fff00200fe9 = 0x0;
    *(uint8_t*)0x7fff00200fe8 = 0x0;
    *(uint8_t*)0x7fff00200fe7 = 0x0;
    *(uint8_t*)0x7fff00200fe6 = 0x0;
    *(uint8_t*)0x7fff00200fe5 = 0x0;
    *(uint8_t*)0x7fff00200fe4 = 0x0;
    *(uint8_t*)0x7fff00200fe3 = 0x0;
    *(uint8_t*)0x7fff00200fe2 = 0x0;
    *(uint8_t*)0x7fff00200fe1 = 0x0;
    *(uint128_t*)0x7fff00200fe0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t498;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200fff = 0x0;
    *(uint8_t*)0x7fff00200ffe = 0x0;
    *(uint8_t*)0x7fff00200ffd = 0x0;
    *(uint8_t*)0x7fff00200ffc = 0x0;
    *(uint8_t*)0x7fff00200ffb = 0x0;
    *(uint8_t*)0x7fff00200ffa = 0x0;
    *(uint8_t*)0x7fff00200ff9 = 0x0;
    *(uint8_t*)0x7fff00200ff8 = 0x0;
    *(uint8_t*)0x7fff00200ff7 = 0x0;
    *(uint8_t*)0x7fff00200ff6 = 0x0;
    *(uint8_t*)0x7fff00200ff5 = 0x0;
    *(uint8_t*)0x7fff00200ff4 = 0x0;
    *(uint8_t*)0x7fff00200ff3 = 0x0;
    *(uint8_t*)0x7fff00200ff2 = 0x0;
    *(uint8_t*)0x7fff00200ff1 = 0x0;
    *(uint128_t*)0x7fff00200ff0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020100f = 0x0;
    *(uint8_t*)0x7fff0020100e = 0x0;
    *(uint8_t*)0x7fff0020100d = 0x0;
    *(uint8_t*)0x7fff0020100c = 0x0;
    *(uint8_t*)0x7fff0020100b = 0x0;
    *(uint8_t*)0x7fff0020100a = 0x0;
    *(uint8_t*)0x7fff00201009 = 0x0;
    *(uint8_t*)0x7fff00201008 = 0x0;
    *(uint8_t*)0x7fff00201007 = 0x0;
    *(uint8_t*)0x7fff00201006 = 0x0;
    *(uint8_t*)0x7fff00201005 = 0x0;
    *(uint8_t*)0x7fff00201004 = 0x0;
    *(uint8_t*)0x7fff00201003 = 0x0;
    *(uint8_t*)0x7fff00201002 = 0x0;
    *(uint8_t*)0x7fff00201001 = 0x0;
    *(uint128_t*)0x7fff00201000 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020101f = 0x0;
    *(uint8_t*)0x7fff0020101e = 0x0;
    *(uint8_t*)0x7fff0020101d = 0x0;
    *(uint8_t*)0x7fff0020101c = 0x0;
    *(uint8_t*)0x7fff0020101b = 0x0;
    *(uint8_t*)0x7fff0020101a = 0x0;
    *(uint8_t*)0x7fff00201019 = 0x0;
    *(uint8_t*)0x7fff00201018 = 0x0;
    *(uint8_t*)0x7fff00201017 = 0x0;
    *(uint8_t*)0x7fff00201016 = 0x0;
    *(uint8_t*)0x7fff00201015 = 0x0;
    *(uint8_t*)0x7fff00201014 = 0x0;
    *(uint8_t*)0x7fff00201013 = 0x0;
    *(uint8_t*)0x7fff00201012 = 0x0;
    *(uint8_t*)0x7fff00201011 = 0x0;
    *(uint128_t*)0x7fff00201010 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020102f = 0x0;
    *(uint8_t*)0x7fff0020102e = 0x0;
    *(uint8_t*)0x7fff0020102d = 0x0;
    *(uint8_t*)0x7fff0020102c = 0x0;
    *(uint8_t*)0x7fff0020102b = 0x0;
    *(uint8_t*)0x7fff0020102a = 0x0;
    *(uint8_t*)0x7fff00201029 = 0x0;
    *(uint8_t*)0x7fff00201028 = 0x0;
    *(uint8_t*)0x7fff00201027 = 0x0;
    *(uint8_t*)0x7fff00201026 = 0x0;
    *(uint8_t*)0x7fff00201025 = 0x0;
    *(uint8_t*)0x7fff00201024 = 0x0;
    *(uint8_t*)0x7fff00201023 = 0x0;
    *(uint8_t*)0x7fff00201022 = 0x0;
    *(uint8_t*)0x7fff00201021 = 0x0;
    *(uint128_t*)0x7fff00201020 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020103f = 0x0;
    *(uint8_t*)0x7fff0020103e = 0x0;
    *(uint8_t*)0x7fff0020103d = 0x0;
    *(uint8_t*)0x7fff0020103c = 0x0;
    *(uint8_t*)0x7fff0020103b = 0x0;
    *(uint8_t*)0x7fff0020103a = 0x0;
    *(uint8_t*)0x7fff00201039 = 0x0;
    *(uint8_t*)0x7fff00201038 = 0x0;
    *(uint8_t*)0x7fff00201037 = 0x0;
    *(uint8_t*)0x7fff00201036 = 0x0;
    *(uint8_t*)0x7fff00201035 = 0x0;
    *(uint8_t*)0x7fff00201034 = 0x0;
    *(uint8_t*)0x7fff00201033 = 0x0;
    *(uint8_t*)0x7fff00201032 = 0x0;
    *(uint8_t*)0x7fff00201031 = 0x0;
    *(uint128_t*)0x7fff00201030 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020104f = 0x0;
    *(uint8_t*)0x7fff0020104e = 0x0;
    *(uint8_t*)0x7fff0020104d = 0x0;
    *(uint8_t*)0x7fff0020104c = 0x0;
    *(uint8_t*)0x7fff0020104b = 0x0;
    *(uint8_t*)0x7fff0020104a = 0x0;
    *(uint8_t*)0x7fff00201049 = 0x0;
    *(uint8_t*)0x7fff00201048 = 0x0;
    *(uint8_t*)0x7fff00201047 = 0x0;
    *(uint8_t*)0x7fff00201046 = 0x0;
    *(uint8_t*)0x7fff00201045 = 0x0;
    *(uint8_t*)0x7fff00201044 = 0x0;
    *(uint8_t*)0x7fff00201043 = 0x0;
    *(uint8_t*)0x7fff00201042 = 0x0;
    *(uint8_t*)0x7fff00201041 = 0x0;
    *(uint128_t*)0x7fff00201040 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020105f = 0x0;
    *(uint8_t*)0x7fff0020105e = 0x0;
    *(uint8_t*)0x7fff0020105d = 0x0;
    *(uint8_t*)0x7fff0020105c = 0x0;
    *(uint8_t*)0x7fff0020105b = 0x0;
    *(uint8_t*)0x7fff0020105a = 0x0;
    *(uint8_t*)0x7fff00201059 = 0x0;
    *(uint8_t*)0x7fff00201058 = 0x0;
    *(uint8_t*)0x7fff00201057 = 0x0;
    *(uint8_t*)0x7fff00201056 = 0x0;
    *(uint8_t*)0x7fff00201055 = 0x0;
    *(uint8_t*)0x7fff00201054 = 0x0;
    *(uint8_t*)0x7fff00201053 = 0x0;
    *(uint8_t*)0x7fff00201052 = 0x0;
    *(uint8_t*)0x7fff00201051 = 0x0;
    *(uint128_t*)0x7fff00201050 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020106f = 0x0;
    *(uint8_t*)0x7fff0020106e = 0x0;
    *(uint8_t*)0x7fff0020106d = 0x0;
    *(uint8_t*)0x7fff0020106c = 0x0;
    *(uint8_t*)0x7fff0020106b = 0x0;
    *(uint8_t*)0x7fff0020106a = 0x0;
    *(uint8_t*)0x7fff00201069 = 0x0;
    *(uint8_t*)0x7fff00201068 = 0x0;
    *(uint8_t*)0x7fff00201067 = 0x0;
    *(uint8_t*)0x7fff00201066 = 0x0;
    *(uint8_t*)0x7fff00201065 = 0x0;
    *(uint8_t*)0x7fff00201064 = 0x0;
    *(uint8_t*)0x7fff00201063 = 0x0;
    *(uint8_t*)0x7fff00201062 = 0x0;
    *(uint8_t*)0x7fff00201061 = 0x0;
    *(uint128_t*)0x7fff00201060 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t499;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020107f = 0x0;
    *(uint8_t*)0x7fff0020107e = 0x0;
    *(uint8_t*)0x7fff0020107d = 0x0;
    *(uint8_t*)0x7fff0020107c = 0x0;
    *(uint8_t*)0x7fff0020107b = 0x0;
    *(uint8_t*)0x7fff0020107a = 0x0;
    *(uint8_t*)0x7fff00201079 = 0x0;
    *(uint8_t*)0x7fff00201078 = 0x0;
    *(uint8_t*)0x7fff00201077 = 0x0;
    *(uint8_t*)0x7fff00201076 = 0x0;
    *(uint8_t*)0x7fff00201075 = 0x0;
    *(uint8_t*)0x7fff00201074 = 0x0;
    *(uint8_t*)0x7fff00201073 = 0x0;
    *(uint8_t*)0x7fff00201072 = 0x0;
    *(uint8_t*)0x7fff00201071 = 0x0;
    *(uint128_t*)0x7fff00201070 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020108f = 0x0;
    *(uint8_t*)0x7fff0020108e = 0x0;
    *(uint8_t*)0x7fff0020108d = 0x0;
    *(uint8_t*)0x7fff0020108c = 0x0;
    *(uint8_t*)0x7fff0020108b = 0x0;
    *(uint8_t*)0x7fff0020108a = 0x0;
    *(uint8_t*)0x7fff00201089 = 0x0;
    *(uint8_t*)0x7fff00201088 = 0x0;
    *(uint8_t*)0x7fff00201087 = 0x0;
    *(uint8_t*)0x7fff00201086 = 0x0;
    *(uint8_t*)0x7fff00201085 = 0x0;
    *(uint8_t*)0x7fff00201084 = 0x0;
    *(uint8_t*)0x7fff00201083 = 0x0;
    *(uint8_t*)0x7fff00201082 = 0x0;
    *(uint8_t*)0x7fff00201081 = 0x0;
    *(uint128_t*)0x7fff00201080 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020109f = 0x0;
    *(uint8_t*)0x7fff0020109e = 0x0;
    *(uint8_t*)0x7fff0020109d = 0x0;
    *(uint8_t*)0x7fff0020109c = 0x0;
    *(uint8_t*)0x7fff0020109b = 0x0;
    *(uint8_t*)0x7fff0020109a = 0x0;
    *(uint8_t*)0x7fff00201099 = 0x0;
    *(uint8_t*)0x7fff00201098 = 0x0;
    *(uint8_t*)0x7fff00201097 = 0x0;
    *(uint8_t*)0x7fff00201096 = 0x0;
    *(uint8_t*)0x7fff00201095 = 0x0;
    *(uint8_t*)0x7fff00201094 = 0x0;
    *(uint8_t*)0x7fff00201093 = 0x0;
    *(uint8_t*)0x7fff00201092 = 0x0;
    *(uint8_t*)0x7fff00201091 = 0x0;
    *(uint128_t*)0x7fff00201090 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002010af = 0x0;
    *(uint8_t*)0x7fff002010ae = 0x0;
    *(uint8_t*)0x7fff002010ad = 0x0;
    *(uint8_t*)0x7fff002010ac = 0x0;
    *(uint8_t*)0x7fff002010ab = 0x0;
    *(uint8_t*)0x7fff002010aa = 0x0;
    *(uint8_t*)0x7fff002010a9 = 0x0;
    *(uint8_t*)0x7fff002010a8 = 0x0;
    *(uint8_t*)0x7fff002010a7 = 0x0;
    *(uint8_t*)0x7fff002010a6 = 0x0;
    *(uint8_t*)0x7fff002010a5 = 0x0;
    *(uint8_t*)0x7fff002010a4 = 0x0;
    *(uint8_t*)0x7fff002010a3 = 0x0;
    *(uint8_t*)0x7fff002010a2 = 0x0;
    *(uint8_t*)0x7fff002010a1 = 0x0;
    *(uint128_t*)0x7fff002010a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002010bf = 0x0;
    *(uint8_t*)0x7fff002010be = 0x0;
    *(uint8_t*)0x7fff002010bd = 0x0;
    *(uint8_t*)0x7fff002010bc = 0x0;
    *(uint8_t*)0x7fff002010bb = 0x0;
    *(uint8_t*)0x7fff002010ba = 0x0;
    *(uint8_t*)0x7fff002010b9 = 0x0;
    *(uint8_t*)0x7fff002010b8 = 0x0;
    *(uint8_t*)0x7fff002010b7 = 0x0;
    *(uint8_t*)0x7fff002010b6 = 0x0;
    *(uint8_t*)0x7fff002010b5 = 0x0;
    *(uint8_t*)0x7fff002010b4 = 0x0;
    *(uint8_t*)0x7fff002010b3 = 0x0;
    *(uint8_t*)0x7fff002010b2 = 0x0;
    *(uint8_t*)0x7fff002010b1 = 0x0;
    *(uint128_t*)0x7fff002010b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002010cf = 0x0;
    *(uint8_t*)0x7fff002010ce = 0x0;
    *(uint8_t*)0x7fff002010cd = 0x0;
    *(uint8_t*)0x7fff002010cc = 0x0;
    *(uint8_t*)0x7fff002010cb = 0x0;
    *(uint8_t*)0x7fff002010ca = 0x0;
    *(uint8_t*)0x7fff002010c9 = 0x0;
    *(uint8_t*)0x7fff002010c8 = 0x0;
    *(uint8_t*)0x7fff002010c7 = 0x0;
    *(uint8_t*)0x7fff002010c6 = 0x0;
    *(uint8_t*)0x7fff002010c5 = 0x0;
    *(uint8_t*)0x7fff002010c4 = 0x0;
    *(uint8_t*)0x7fff002010c3 = 0x0;
    *(uint8_t*)0x7fff002010c2 = 0x0;
    *(uint8_t*)0x7fff002010c1 = 0x0;
    *(uint128_t*)0x7fff002010c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002010df = 0x0;
    *(uint8_t*)0x7fff002010de = 0x0;
    *(uint8_t*)0x7fff002010dd = 0x0;
    *(uint8_t*)0x7fff002010dc = 0x0;
    *(uint8_t*)0x7fff002010db = 0x0;
    *(uint8_t*)0x7fff002010da = 0x0;
    *(uint8_t*)0x7fff002010d9 = 0x0;
    *(uint8_t*)0x7fff002010d8 = 0x0;
    *(uint8_t*)0x7fff002010d7 = 0x0;
    *(uint8_t*)0x7fff002010d6 = 0x0;
    *(uint8_t*)0x7fff002010d5 = 0x0;
    *(uint8_t*)0x7fff002010d4 = 0x0;
    *(uint8_t*)0x7fff002010d3 = 0x0;
    *(uint8_t*)0x7fff002010d2 = 0x0;
    *(uint8_t*)0x7fff002010d1 = 0x0;
    *(uint128_t*)0x7fff002010d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002010ef = 0x0;
    *(uint8_t*)0x7fff002010ee = 0x0;
    *(uint8_t*)0x7fff002010ed = 0x0;
    *(uint8_t*)0x7fff002010ec = 0x0;
    *(uint8_t*)0x7fff002010eb = 0x0;
    *(uint8_t*)0x7fff002010ea = 0x0;
    *(uint8_t*)0x7fff002010e9 = 0x0;
    *(uint8_t*)0x7fff002010e8 = 0x0;
    *(uint8_t*)0x7fff002010e7 = 0x0;
    *(uint8_t*)0x7fff002010e6 = 0x0;
    *(uint8_t*)0x7fff002010e5 = 0x0;
    *(uint8_t*)0x7fff002010e4 = 0x0;
    *(uint8_t*)0x7fff002010e3 = 0x0;
    *(uint8_t*)0x7fff002010e2 = 0x0;
    *(uint8_t*)0x7fff002010e1 = 0x0;
    *(uint128_t*)0x7fff002010e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t500;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002010ff = 0x0;
    *(uint8_t*)0x7fff002010fe = 0x0;
    *(uint8_t*)0x7fff002010fd = 0x0;
    *(uint8_t*)0x7fff002010fc = 0x0;
    *(uint8_t*)0x7fff002010fb = 0x0;
    *(uint8_t*)0x7fff002010fa = 0x0;
    *(uint8_t*)0x7fff002010f9 = 0x0;
    *(uint8_t*)0x7fff002010f8 = 0x0;
    *(uint8_t*)0x7fff002010f7 = 0x0;
    *(uint8_t*)0x7fff002010f6 = 0x0;
    *(uint8_t*)0x7fff002010f5 = 0x0;
    *(uint8_t*)0x7fff002010f4 = 0x0;
    *(uint8_t*)0x7fff002010f3 = 0x0;
    *(uint8_t*)0x7fff002010f2 = 0x0;
    *(uint8_t*)0x7fff002010f1 = 0x0;
    *(uint128_t*)0x7fff002010f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020110f = 0x0;
    *(uint8_t*)0x7fff0020110e = 0x0;
    *(uint8_t*)0x7fff0020110d = 0x0;
    *(uint8_t*)0x7fff0020110c = 0x0;
    *(uint8_t*)0x7fff0020110b = 0x0;
    *(uint8_t*)0x7fff0020110a = 0x0;
    *(uint8_t*)0x7fff00201109 = 0x0;
    *(uint8_t*)0x7fff00201108 = 0x0;
    *(uint8_t*)0x7fff00201107 = 0x0;
    *(uint8_t*)0x7fff00201106 = 0x0;
    *(uint8_t*)0x7fff00201105 = 0x0;
    *(uint8_t*)0x7fff00201104 = 0x0;
    *(uint8_t*)0x7fff00201103 = 0x0;
    *(uint8_t*)0x7fff00201102 = 0x0;
    *(uint8_t*)0x7fff00201101 = 0x0;
    *(uint128_t*)0x7fff00201100 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020111f = 0x0;
    *(uint8_t*)0x7fff0020111e = 0x0;
    *(uint8_t*)0x7fff0020111d = 0x0;
    *(uint8_t*)0x7fff0020111c = 0x0;
    *(uint8_t*)0x7fff0020111b = 0x0;
    *(uint8_t*)0x7fff0020111a = 0x0;
    *(uint8_t*)0x7fff00201119 = 0x0;
    *(uint8_t*)0x7fff00201118 = 0x0;
    *(uint8_t*)0x7fff00201117 = 0x0;
    *(uint8_t*)0x7fff00201116 = 0x0;
    *(uint8_t*)0x7fff00201115 = 0x0;
    *(uint8_t*)0x7fff00201114 = 0x0;
    *(uint8_t*)0x7fff00201113 = 0x0;
    *(uint8_t*)0x7fff00201112 = 0x0;
    *(uint8_t*)0x7fff00201111 = 0x0;
    *(uint128_t*)0x7fff00201110 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020112f = 0x0;
    *(uint8_t*)0x7fff0020112e = 0x0;
    *(uint8_t*)0x7fff0020112d = 0x0;
    *(uint8_t*)0x7fff0020112c = 0x0;
    *(uint8_t*)0x7fff0020112b = 0x0;
    *(uint8_t*)0x7fff0020112a = 0x0;
    *(uint8_t*)0x7fff00201129 = 0x0;
    *(uint8_t*)0x7fff00201128 = 0x0;
    *(uint8_t*)0x7fff00201127 = 0x0;
    *(uint8_t*)0x7fff00201126 = 0x0;
    *(uint8_t*)0x7fff00201125 = 0x0;
    *(uint8_t*)0x7fff00201124 = 0x0;
    *(uint8_t*)0x7fff00201123 = 0x0;
    *(uint8_t*)0x7fff00201122 = 0x0;
    *(uint8_t*)0x7fff00201121 = 0x0;
    *(uint128_t*)0x7fff00201120 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020113f = 0x0;
    *(uint8_t*)0x7fff0020113e = 0x0;
    *(uint8_t*)0x7fff0020113d = 0x0;
    *(uint8_t*)0x7fff0020113c = 0x0;
    *(uint8_t*)0x7fff0020113b = 0x0;
    *(uint8_t*)0x7fff0020113a = 0x0;
    *(uint8_t*)0x7fff00201139 = 0x0;
    *(uint8_t*)0x7fff00201138 = 0x0;
    *(uint8_t*)0x7fff00201137 = 0x0;
    *(uint8_t*)0x7fff00201136 = 0x0;
    *(uint8_t*)0x7fff00201135 = 0x0;
    *(uint8_t*)0x7fff00201134 = 0x0;
    *(uint8_t*)0x7fff00201133 = 0x0;
    *(uint8_t*)0x7fff00201132 = 0x0;
    *(uint8_t*)0x7fff00201131 = 0x0;
    *(uint128_t*)0x7fff00201130 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020114f = 0x0;
    *(uint8_t*)0x7fff0020114e = 0x0;
    *(uint8_t*)0x7fff0020114d = 0x0;
    *(uint8_t*)0x7fff0020114c = 0x0;
    *(uint8_t*)0x7fff0020114b = 0x0;
    *(uint8_t*)0x7fff0020114a = 0x0;
    *(uint8_t*)0x7fff00201149 = 0x0;
    *(uint8_t*)0x7fff00201148 = 0x0;
    *(uint8_t*)0x7fff00201147 = 0x0;
    *(uint8_t*)0x7fff00201146 = 0x0;
    *(uint8_t*)0x7fff00201145 = 0x0;
    *(uint8_t*)0x7fff00201144 = 0x0;
    *(uint8_t*)0x7fff00201143 = 0x0;
    *(uint8_t*)0x7fff00201142 = 0x0;
    *(uint8_t*)0x7fff00201141 = 0x0;
    *(uint128_t*)0x7fff00201140 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020115f = 0x0;
    *(uint8_t*)0x7fff0020115e = 0x0;
    *(uint8_t*)0x7fff0020115d = 0x0;
    *(uint8_t*)0x7fff0020115c = 0x0;
    *(uint8_t*)0x7fff0020115b = 0x0;
    *(uint8_t*)0x7fff0020115a = 0x0;
    *(uint8_t*)0x7fff00201159 = 0x0;
    *(uint8_t*)0x7fff00201158 = 0x0;
    *(uint8_t*)0x7fff00201157 = 0x0;
    *(uint8_t*)0x7fff00201156 = 0x0;
    *(uint8_t*)0x7fff00201155 = 0x0;
    *(uint8_t*)0x7fff00201154 = 0x0;
    *(uint8_t*)0x7fff00201153 = 0x0;
    *(uint8_t*)0x7fff00201152 = 0x0;
    *(uint8_t*)0x7fff00201151 = 0x0;
    *(uint128_t*)0x7fff00201150 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020116f = 0x0;
    *(uint8_t*)0x7fff0020116e = 0x0;
    *(uint8_t*)0x7fff0020116d = 0x0;
    *(uint8_t*)0x7fff0020116c = 0x0;
    *(uint8_t*)0x7fff0020116b = 0x0;
    *(uint8_t*)0x7fff0020116a = 0x0;
    *(uint8_t*)0x7fff00201169 = 0x0;
    *(uint8_t*)0x7fff00201168 = 0x0;
    *(uint8_t*)0x7fff00201167 = 0x0;
    *(uint8_t*)0x7fff00201166 = 0x0;
    *(uint8_t*)0x7fff00201165 = 0x0;
    *(uint8_t*)0x7fff00201164 = 0x0;
    *(uint8_t*)0x7fff00201163 = 0x0;
    *(uint8_t*)0x7fff00201162 = 0x0;
    *(uint8_t*)0x7fff00201161 = 0x0;
    *(uint128_t*)0x7fff00201160 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t501;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020117f = 0x0;
    *(uint8_t*)0x7fff0020117e = 0x0;
    *(uint8_t*)0x7fff0020117d = 0x0;
    *(uint8_t*)0x7fff0020117c = 0x0;
    *(uint8_t*)0x7fff0020117b = 0x0;
    *(uint8_t*)0x7fff0020117a = 0x0;
    *(uint8_t*)0x7fff00201179 = 0x0;
    *(uint8_t*)0x7fff00201178 = 0x0;
    *(uint8_t*)0x7fff00201177 = 0x0;
    *(uint8_t*)0x7fff00201176 = 0x0;
    *(uint8_t*)0x7fff00201175 = 0x0;
    *(uint8_t*)0x7fff00201174 = 0x0;
    *(uint8_t*)0x7fff00201173 = 0x0;
    *(uint8_t*)0x7fff00201172 = 0x0;
    *(uint8_t*)0x7fff00201171 = 0x0;
    *(uint128_t*)0x7fff00201170 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020118f = 0x0;
    *(uint8_t*)0x7fff0020118e = 0x0;
    *(uint8_t*)0x7fff0020118d = 0x0;
    *(uint8_t*)0x7fff0020118c = 0x0;
    *(uint8_t*)0x7fff0020118b = 0x0;
    *(uint8_t*)0x7fff0020118a = 0x0;
    *(uint8_t*)0x7fff00201189 = 0x0;
    *(uint8_t*)0x7fff00201188 = 0x0;
    *(uint8_t*)0x7fff00201187 = 0x0;
    *(uint8_t*)0x7fff00201186 = 0x0;
    *(uint8_t*)0x7fff00201185 = 0x0;
    *(uint8_t*)0x7fff00201184 = 0x0;
    *(uint8_t*)0x7fff00201183 = 0x0;
    *(uint8_t*)0x7fff00201182 = 0x0;
    *(uint8_t*)0x7fff00201181 = 0x0;
    *(uint128_t*)0x7fff00201180 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020119f = 0x0;
    *(uint8_t*)0x7fff0020119e = 0x0;
    *(uint8_t*)0x7fff0020119d = 0x0;
    *(uint8_t*)0x7fff0020119c = 0x0;
    *(uint8_t*)0x7fff0020119b = 0x0;
    *(uint8_t*)0x7fff0020119a = 0x0;
    *(uint8_t*)0x7fff00201199 = 0x0;
    *(uint8_t*)0x7fff00201198 = 0x0;
    *(uint8_t*)0x7fff00201197 = 0x0;
    *(uint8_t*)0x7fff00201196 = 0x0;
    *(uint8_t*)0x7fff00201195 = 0x0;
    *(uint8_t*)0x7fff00201194 = 0x0;
    *(uint8_t*)0x7fff00201193 = 0x0;
    *(uint8_t*)0x7fff00201192 = 0x0;
    *(uint8_t*)0x7fff00201191 = 0x0;
    *(uint128_t*)0x7fff00201190 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002011af = 0x0;
    *(uint8_t*)0x7fff002011ae = 0x0;
    *(uint8_t*)0x7fff002011ad = 0x0;
    *(uint8_t*)0x7fff002011ac = 0x0;
    *(uint8_t*)0x7fff002011ab = 0x0;
    *(uint8_t*)0x7fff002011aa = 0x0;
    *(uint8_t*)0x7fff002011a9 = 0x0;
    *(uint8_t*)0x7fff002011a8 = 0x0;
    *(uint8_t*)0x7fff002011a7 = 0x0;
    *(uint8_t*)0x7fff002011a6 = 0x0;
    *(uint8_t*)0x7fff002011a5 = 0x0;
    *(uint8_t*)0x7fff002011a4 = 0x0;
    *(uint8_t*)0x7fff002011a3 = 0x0;
    *(uint8_t*)0x7fff002011a2 = 0x0;
    *(uint8_t*)0x7fff002011a1 = 0x0;
    *(uint128_t*)0x7fff002011a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002011bf = 0x0;
    *(uint8_t*)0x7fff002011be = 0x0;
    *(uint8_t*)0x7fff002011bd = 0x0;
    *(uint8_t*)0x7fff002011bc = 0x0;
    *(uint8_t*)0x7fff002011bb = 0x0;
    *(uint8_t*)0x7fff002011ba = 0x0;
    *(uint8_t*)0x7fff002011b9 = 0x0;
    *(uint8_t*)0x7fff002011b8 = 0x0;
    *(uint8_t*)0x7fff002011b7 = 0x0;
    *(uint8_t*)0x7fff002011b6 = 0x0;
    *(uint8_t*)0x7fff002011b5 = 0x0;
    *(uint8_t*)0x7fff002011b4 = 0x0;
    *(uint8_t*)0x7fff002011b3 = 0x0;
    *(uint8_t*)0x7fff002011b2 = 0x0;
    *(uint8_t*)0x7fff002011b1 = 0x0;
    *(uint128_t*)0x7fff002011b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002011cf = 0x0;
    *(uint8_t*)0x7fff002011ce = 0x0;
    *(uint8_t*)0x7fff002011cd = 0x0;
    *(uint8_t*)0x7fff002011cc = 0x0;
    *(uint8_t*)0x7fff002011cb = 0x0;
    *(uint8_t*)0x7fff002011ca = 0x0;
    *(uint8_t*)0x7fff002011c9 = 0x0;
    *(uint8_t*)0x7fff002011c8 = 0x0;
    *(uint8_t*)0x7fff002011c7 = 0x0;
    *(uint8_t*)0x7fff002011c6 = 0x0;
    *(uint8_t*)0x7fff002011c5 = 0x0;
    *(uint8_t*)0x7fff002011c4 = 0x0;
    *(uint8_t*)0x7fff002011c3 = 0x0;
    *(uint8_t*)0x7fff002011c2 = 0x0;
    *(uint8_t*)0x7fff002011c1 = 0x0;
    *(uint128_t*)0x7fff002011c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002011df = 0x0;
    *(uint8_t*)0x7fff002011de = 0x0;
    *(uint8_t*)0x7fff002011dd = 0x0;
    *(uint8_t*)0x7fff002011dc = 0x0;
    *(uint8_t*)0x7fff002011db = 0x0;
    *(uint8_t*)0x7fff002011da = 0x0;
    *(uint8_t*)0x7fff002011d9 = 0x0;
    *(uint8_t*)0x7fff002011d8 = 0x0;
    *(uint8_t*)0x7fff002011d7 = 0x0;
    *(uint8_t*)0x7fff002011d6 = 0x0;
    *(uint8_t*)0x7fff002011d5 = 0x0;
    *(uint8_t*)0x7fff002011d4 = 0x0;
    *(uint8_t*)0x7fff002011d3 = 0x0;
    *(uint8_t*)0x7fff002011d2 = 0x0;
    *(uint8_t*)0x7fff002011d1 = 0x0;
    *(uint128_t*)0x7fff002011d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002011ef = 0x0;
    *(uint8_t*)0x7fff002011ee = 0x0;
    *(uint8_t*)0x7fff002011ed = 0x0;
    *(uint8_t*)0x7fff002011ec = 0x0;
    *(uint8_t*)0x7fff002011eb = 0x0;
    *(uint8_t*)0x7fff002011ea = 0x0;
    *(uint8_t*)0x7fff002011e9 = 0x0;
    *(uint8_t*)0x7fff002011e8 = 0x0;
    *(uint8_t*)0x7fff002011e7 = 0x0;
    *(uint8_t*)0x7fff002011e6 = 0x0;
    *(uint8_t*)0x7fff002011e5 = 0x0;
    *(uint8_t*)0x7fff002011e4 = 0x0;
    *(uint8_t*)0x7fff002011e3 = 0x0;
    *(uint8_t*)0x7fff002011e2 = 0x0;
    *(uint8_t*)0x7fff002011e1 = 0x0;
    *(uint128_t*)0x7fff002011e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t502;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002011ff = 0x0;
    *(uint8_t*)0x7fff002011fe = 0x0;
    *(uint8_t*)0x7fff002011fd = 0x0;
    *(uint8_t*)0x7fff002011fc = 0x0;
    *(uint8_t*)0x7fff002011fb = 0x0;
    *(uint8_t*)0x7fff002011fa = 0x0;
    *(uint8_t*)0x7fff002011f9 = 0x0;
    *(uint8_t*)0x7fff002011f8 = 0x0;
    *(uint8_t*)0x7fff002011f7 = 0x0;
    *(uint8_t*)0x7fff002011f6 = 0x0;
    *(uint8_t*)0x7fff002011f5 = 0x0;
    *(uint8_t*)0x7fff002011f4 = 0x0;
    *(uint8_t*)0x7fff002011f3 = 0x0;
    *(uint8_t*)0x7fff002011f2 = 0x0;
    *(uint8_t*)0x7fff002011f1 = 0x0;
    *(uint128_t*)0x7fff002011f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020120f = 0x0;
    *(uint8_t*)0x7fff0020120e = 0x0;
    *(uint8_t*)0x7fff0020120d = 0x0;
    *(uint8_t*)0x7fff0020120c = 0x0;
    *(uint8_t*)0x7fff0020120b = 0x0;
    *(uint8_t*)0x7fff0020120a = 0x0;
    *(uint8_t*)0x7fff00201209 = 0x0;
    *(uint8_t*)0x7fff00201208 = 0x0;
    *(uint8_t*)0x7fff00201207 = 0x0;
    *(uint8_t*)0x7fff00201206 = 0x0;
    *(uint8_t*)0x7fff00201205 = 0x0;
    *(uint8_t*)0x7fff00201204 = 0x0;
    *(uint8_t*)0x7fff00201203 = 0x0;
    *(uint8_t*)0x7fff00201202 = 0x0;
    *(uint8_t*)0x7fff00201201 = 0x0;
    *(uint128_t*)0x7fff00201200 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020121f = 0x0;
    *(uint8_t*)0x7fff0020121e = 0x0;
    *(uint8_t*)0x7fff0020121d = 0x0;
    *(uint8_t*)0x7fff0020121c = 0x0;
    *(uint8_t*)0x7fff0020121b = 0x0;
    *(uint8_t*)0x7fff0020121a = 0x0;
    *(uint8_t*)0x7fff00201219 = 0x0;
    *(uint8_t*)0x7fff00201218 = 0x0;
    *(uint8_t*)0x7fff00201217 = 0x0;
    *(uint8_t*)0x7fff00201216 = 0x0;
    *(uint8_t*)0x7fff00201215 = 0x0;
    *(uint8_t*)0x7fff00201214 = 0x0;
    *(uint8_t*)0x7fff00201213 = 0x0;
    *(uint8_t*)0x7fff00201212 = 0x0;
    *(uint8_t*)0x7fff00201211 = 0x0;
    *(uint128_t*)0x7fff00201210 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020122f = 0x0;
    *(uint8_t*)0x7fff0020122e = 0x0;
    *(uint8_t*)0x7fff0020122d = 0x0;
    *(uint8_t*)0x7fff0020122c = 0x0;
    *(uint8_t*)0x7fff0020122b = 0x0;
    *(uint8_t*)0x7fff0020122a = 0x0;
    *(uint8_t*)0x7fff00201229 = 0x0;
    *(uint8_t*)0x7fff00201228 = 0x0;
    *(uint8_t*)0x7fff00201227 = 0x0;
    *(uint8_t*)0x7fff00201226 = 0x0;
    *(uint8_t*)0x7fff00201225 = 0x0;
    *(uint8_t*)0x7fff00201224 = 0x0;
    *(uint8_t*)0x7fff00201223 = 0x0;
    *(uint8_t*)0x7fff00201222 = 0x0;
    *(uint8_t*)0x7fff00201221 = 0x0;
    *(uint128_t*)0x7fff00201220 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020123f = 0x0;
    *(uint8_t*)0x7fff0020123e = 0x0;
    *(uint8_t*)0x7fff0020123d = 0x0;
    *(uint8_t*)0x7fff0020123c = 0x0;
    *(uint8_t*)0x7fff0020123b = 0x0;
    *(uint8_t*)0x7fff0020123a = 0x0;
    *(uint8_t*)0x7fff00201239 = 0x0;
    *(uint8_t*)0x7fff00201238 = 0x0;
    *(uint8_t*)0x7fff00201237 = 0x0;
    *(uint8_t*)0x7fff00201236 = 0x0;
    *(uint8_t*)0x7fff00201235 = 0x0;
    *(uint8_t*)0x7fff00201234 = 0x0;
    *(uint8_t*)0x7fff00201233 = 0x0;
    *(uint8_t*)0x7fff00201232 = 0x0;
    *(uint8_t*)0x7fff00201231 = 0x0;
    *(uint128_t*)0x7fff00201230 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020124f = 0x0;
    *(uint8_t*)0x7fff0020124e = 0x0;
    *(uint8_t*)0x7fff0020124d = 0x0;
    *(uint8_t*)0x7fff0020124c = 0x0;
    *(uint8_t*)0x7fff0020124b = 0x0;
    *(uint8_t*)0x7fff0020124a = 0x0;
    *(uint8_t*)0x7fff00201249 = 0x0;
    *(uint8_t*)0x7fff00201248 = 0x0;
    *(uint8_t*)0x7fff00201247 = 0x0;
    *(uint8_t*)0x7fff00201246 = 0x0;
    *(uint8_t*)0x7fff00201245 = 0x0;
    *(uint8_t*)0x7fff00201244 = 0x0;
    *(uint8_t*)0x7fff00201243 = 0x0;
    *(uint8_t*)0x7fff00201242 = 0x0;
    *(uint8_t*)0x7fff00201241 = 0x0;
    *(uint128_t*)0x7fff00201240 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020125f = 0x0;
    *(uint8_t*)0x7fff0020125e = 0x0;
    *(uint8_t*)0x7fff0020125d = 0x0;
    *(uint8_t*)0x7fff0020125c = 0x0;
    *(uint8_t*)0x7fff0020125b = 0x0;
    *(uint8_t*)0x7fff0020125a = 0x0;
    *(uint8_t*)0x7fff00201259 = 0x0;
    *(uint8_t*)0x7fff00201258 = 0x0;
    *(uint8_t*)0x7fff00201257 = 0x0;
    *(uint8_t*)0x7fff00201256 = 0x0;
    *(uint8_t*)0x7fff00201255 = 0x0;
    *(uint8_t*)0x7fff00201254 = 0x0;
    *(uint8_t*)0x7fff00201253 = 0x0;
    *(uint8_t*)0x7fff00201252 = 0x0;
    *(uint8_t*)0x7fff00201251 = 0x0;
    *(uint128_t*)0x7fff00201250 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020126f = 0x0;
    *(uint8_t*)0x7fff0020126e = 0x0;
    *(uint8_t*)0x7fff0020126d = 0x0;
    *(uint8_t*)0x7fff0020126c = 0x0;
    *(uint8_t*)0x7fff0020126b = 0x0;
    *(uint8_t*)0x7fff0020126a = 0x0;
    *(uint8_t*)0x7fff00201269 = 0x0;
    *(uint8_t*)0x7fff00201268 = 0x0;
    *(uint8_t*)0x7fff00201267 = 0x0;
    *(uint8_t*)0x7fff00201266 = 0x0;
    *(uint8_t*)0x7fff00201265 = 0x0;
    *(uint8_t*)0x7fff00201264 = 0x0;
    *(uint8_t*)0x7fff00201263 = 0x0;
    *(uint8_t*)0x7fff00201262 = 0x0;
    *(uint8_t*)0x7fff00201261 = 0x0;
    *(uint128_t*)0x7fff00201260 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t503;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020127f = 0x0;
    *(uint8_t*)0x7fff0020127e = 0x0;
    *(uint8_t*)0x7fff0020127d = 0x0;
    *(uint8_t*)0x7fff0020127c = 0x0;
    *(uint8_t*)0x7fff0020127b = 0x0;
    *(uint8_t*)0x7fff0020127a = 0x0;
    *(uint8_t*)0x7fff00201279 = 0x0;
    *(uint8_t*)0x7fff00201278 = 0x0;
    *(uint8_t*)0x7fff00201277 = 0x0;
    *(uint8_t*)0x7fff00201276 = 0x0;
    *(uint8_t*)0x7fff00201275 = 0x0;
    *(uint8_t*)0x7fff00201274 = 0x0;
    *(uint8_t*)0x7fff00201273 = 0x0;
    *(uint8_t*)0x7fff00201272 = 0x0;
    *(uint8_t*)0x7fff00201271 = 0x0;
    *(uint128_t*)0x7fff00201270 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020128f = 0x0;
    *(uint8_t*)0x7fff0020128e = 0x0;
    *(uint8_t*)0x7fff0020128d = 0x0;
    *(uint8_t*)0x7fff0020128c = 0x0;
    *(uint8_t*)0x7fff0020128b = 0x0;
    *(uint8_t*)0x7fff0020128a = 0x0;
    *(uint8_t*)0x7fff00201289 = 0x0;
    *(uint8_t*)0x7fff00201288 = 0x0;
    *(uint8_t*)0x7fff00201287 = 0x0;
    *(uint8_t*)0x7fff00201286 = 0x0;
    *(uint8_t*)0x7fff00201285 = 0x0;
    *(uint8_t*)0x7fff00201284 = 0x0;
    *(uint8_t*)0x7fff00201283 = 0x0;
    *(uint8_t*)0x7fff00201282 = 0x0;
    *(uint8_t*)0x7fff00201281 = 0x0;
    *(uint128_t*)0x7fff00201280 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020129f = 0x0;
    *(uint8_t*)0x7fff0020129e = 0x0;
    *(uint8_t*)0x7fff0020129d = 0x0;
    *(uint8_t*)0x7fff0020129c = 0x0;
    *(uint8_t*)0x7fff0020129b = 0x0;
    *(uint8_t*)0x7fff0020129a = 0x0;
    *(uint8_t*)0x7fff00201299 = 0x0;
    *(uint8_t*)0x7fff00201298 = 0x0;
    *(uint8_t*)0x7fff00201297 = 0x0;
    *(uint8_t*)0x7fff00201296 = 0x0;
    *(uint8_t*)0x7fff00201295 = 0x0;
    *(uint8_t*)0x7fff00201294 = 0x0;
    *(uint8_t*)0x7fff00201293 = 0x0;
    *(uint8_t*)0x7fff00201292 = 0x0;
    *(uint8_t*)0x7fff00201291 = 0x0;
    *(uint128_t*)0x7fff00201290 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002012af = 0x0;
    *(uint8_t*)0x7fff002012ae = 0x0;
    *(uint8_t*)0x7fff002012ad = 0x0;
    *(uint8_t*)0x7fff002012ac = 0x0;
    *(uint8_t*)0x7fff002012ab = 0x0;
    *(uint8_t*)0x7fff002012aa = 0x0;
    *(uint8_t*)0x7fff002012a9 = 0x0;
    *(uint8_t*)0x7fff002012a8 = 0x0;
    *(uint8_t*)0x7fff002012a7 = 0x0;
    *(uint8_t*)0x7fff002012a6 = 0x0;
    *(uint8_t*)0x7fff002012a5 = 0x0;
    *(uint8_t*)0x7fff002012a4 = 0x0;
    *(uint8_t*)0x7fff002012a3 = 0x0;
    *(uint8_t*)0x7fff002012a2 = 0x0;
    *(uint8_t*)0x7fff002012a1 = 0x0;
    *(uint128_t*)0x7fff002012a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002012bf = 0x0;
    *(uint8_t*)0x7fff002012be = 0x0;
    *(uint8_t*)0x7fff002012bd = 0x0;
    *(uint8_t*)0x7fff002012bc = 0x0;
    *(uint8_t*)0x7fff002012bb = 0x0;
    *(uint8_t*)0x7fff002012ba = 0x0;
    *(uint8_t*)0x7fff002012b9 = 0x0;
    *(uint8_t*)0x7fff002012b8 = 0x0;
    *(uint8_t*)0x7fff002012b7 = 0x0;
    *(uint8_t*)0x7fff002012b6 = 0x0;
    *(uint8_t*)0x7fff002012b5 = 0x0;
    *(uint8_t*)0x7fff002012b4 = 0x0;
    *(uint8_t*)0x7fff002012b3 = 0x0;
    *(uint8_t*)0x7fff002012b2 = 0x0;
    *(uint8_t*)0x7fff002012b1 = 0x0;
    *(uint128_t*)0x7fff002012b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002012cf = 0x0;
    *(uint8_t*)0x7fff002012ce = 0x0;
    *(uint8_t*)0x7fff002012cd = 0x0;
    *(uint8_t*)0x7fff002012cc = 0x0;
    *(uint8_t*)0x7fff002012cb = 0x0;
    *(uint8_t*)0x7fff002012ca = 0x0;
    *(uint8_t*)0x7fff002012c9 = 0x0;
    *(uint8_t*)0x7fff002012c8 = 0x0;
    *(uint8_t*)0x7fff002012c7 = 0x0;
    *(uint8_t*)0x7fff002012c6 = 0x0;
    *(uint8_t*)0x7fff002012c5 = 0x0;
    *(uint8_t*)0x7fff002012c4 = 0x0;
    *(uint8_t*)0x7fff002012c3 = 0x0;
    *(uint8_t*)0x7fff002012c2 = 0x0;
    *(uint8_t*)0x7fff002012c1 = 0x0;
    *(uint128_t*)0x7fff002012c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002012df = 0x0;
    *(uint8_t*)0x7fff002012de = 0x0;
    *(uint8_t*)0x7fff002012dd = 0x0;
    *(uint8_t*)0x7fff002012dc = 0x0;
    *(uint8_t*)0x7fff002012db = 0x0;
    *(uint8_t*)0x7fff002012da = 0x0;
    *(uint8_t*)0x7fff002012d9 = 0x0;
    *(uint8_t*)0x7fff002012d8 = 0x0;
    *(uint8_t*)0x7fff002012d7 = 0x0;
    *(uint8_t*)0x7fff002012d6 = 0x0;
    *(uint8_t*)0x7fff002012d5 = 0x0;
    *(uint8_t*)0x7fff002012d4 = 0x0;
    *(uint8_t*)0x7fff002012d3 = 0x0;
    *(uint8_t*)0x7fff002012d2 = 0x0;
    *(uint8_t*)0x7fff002012d1 = 0x0;
    *(uint128_t*)0x7fff002012d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002012ef = 0x0;
    *(uint8_t*)0x7fff002012ee = 0x0;
    *(uint8_t*)0x7fff002012ed = 0x0;
    *(uint8_t*)0x7fff002012ec = 0x0;
    *(uint8_t*)0x7fff002012eb = 0x0;
    *(uint8_t*)0x7fff002012ea = 0x0;
    *(uint8_t*)0x7fff002012e9 = 0x0;
    *(uint8_t*)0x7fff002012e8 = 0x0;
    *(uint8_t*)0x7fff002012e7 = 0x0;
    *(uint8_t*)0x7fff002012e6 = 0x0;
    *(uint8_t*)0x7fff002012e5 = 0x0;
    *(uint8_t*)0x7fff002012e4 = 0x0;
    *(uint8_t*)0x7fff002012e3 = 0x0;
    *(uint8_t*)0x7fff002012e2 = 0x0;
    *(uint8_t*)0x7fff002012e1 = 0x0;
    *(uint128_t*)0x7fff002012e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t504;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002012ff = 0x0;
    *(uint8_t*)0x7fff002012fe = 0x0;
    *(uint8_t*)0x7fff002012fd = 0x0;
    *(uint8_t*)0x7fff002012fc = 0x0;
    *(uint8_t*)0x7fff002012fb = 0x0;
    *(uint8_t*)0x7fff002012fa = 0x0;
    *(uint8_t*)0x7fff002012f9 = 0x0;
    *(uint8_t*)0x7fff002012f8 = 0x0;
    *(uint8_t*)0x7fff002012f7 = 0x0;
    *(uint8_t*)0x7fff002012f6 = 0x0;
    *(uint8_t*)0x7fff002012f5 = 0x0;
    *(uint8_t*)0x7fff002012f4 = 0x0;
    *(uint8_t*)0x7fff002012f3 = 0x0;
    *(uint8_t*)0x7fff002012f2 = 0x0;
    *(uint8_t*)0x7fff002012f1 = 0x0;
    *(uint128_t*)0x7fff002012f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020130f = 0x0;
    *(uint8_t*)0x7fff0020130e = 0x0;
    *(uint8_t*)0x7fff0020130d = 0x0;
    *(uint8_t*)0x7fff0020130c = 0x0;
    *(uint8_t*)0x7fff0020130b = 0x0;
    *(uint8_t*)0x7fff0020130a = 0x0;
    *(uint8_t*)0x7fff00201309 = 0x0;
    *(uint8_t*)0x7fff00201308 = 0x0;
    *(uint8_t*)0x7fff00201307 = 0x0;
    *(uint8_t*)0x7fff00201306 = 0x0;
    *(uint8_t*)0x7fff00201305 = 0x0;
    *(uint8_t*)0x7fff00201304 = 0x0;
    *(uint8_t*)0x7fff00201303 = 0x0;
    *(uint8_t*)0x7fff00201302 = 0x0;
    *(uint8_t*)0x7fff00201301 = 0x0;
    *(uint128_t*)0x7fff00201300 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020131f = 0x0;
    *(uint8_t*)0x7fff0020131e = 0x0;
    *(uint8_t*)0x7fff0020131d = 0x0;
    *(uint8_t*)0x7fff0020131c = 0x0;
    *(uint8_t*)0x7fff0020131b = 0x0;
    *(uint8_t*)0x7fff0020131a = 0x0;
    *(uint8_t*)0x7fff00201319 = 0x0;
    *(uint8_t*)0x7fff00201318 = 0x0;
    *(uint8_t*)0x7fff00201317 = 0x0;
    *(uint8_t*)0x7fff00201316 = 0x0;
    *(uint8_t*)0x7fff00201315 = 0x0;
    *(uint8_t*)0x7fff00201314 = 0x0;
    *(uint8_t*)0x7fff00201313 = 0x0;
    *(uint8_t*)0x7fff00201312 = 0x0;
    *(uint8_t*)0x7fff00201311 = 0x0;
    *(uint128_t*)0x7fff00201310 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020132f = 0x0;
    *(uint8_t*)0x7fff0020132e = 0x0;
    *(uint8_t*)0x7fff0020132d = 0x0;
    *(uint8_t*)0x7fff0020132c = 0x0;
    *(uint8_t*)0x7fff0020132b = 0x0;
    *(uint8_t*)0x7fff0020132a = 0x0;
    *(uint8_t*)0x7fff00201329 = 0x0;
    *(uint8_t*)0x7fff00201328 = 0x0;
    *(uint8_t*)0x7fff00201327 = 0x0;
    *(uint8_t*)0x7fff00201326 = 0x0;
    *(uint8_t*)0x7fff00201325 = 0x0;
    *(uint8_t*)0x7fff00201324 = 0x0;
    *(uint8_t*)0x7fff00201323 = 0x0;
    *(uint8_t*)0x7fff00201322 = 0x0;
    *(uint8_t*)0x7fff00201321 = 0x0;
    *(uint128_t*)0x7fff00201320 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020133f = 0x0;
    *(uint8_t*)0x7fff0020133e = 0x0;
    *(uint8_t*)0x7fff0020133d = 0x0;
    *(uint8_t*)0x7fff0020133c = 0x0;
    *(uint8_t*)0x7fff0020133b = 0x0;
    *(uint8_t*)0x7fff0020133a = 0x0;
    *(uint8_t*)0x7fff00201339 = 0x0;
    *(uint8_t*)0x7fff00201338 = 0x0;
    *(uint8_t*)0x7fff00201337 = 0x0;
    *(uint8_t*)0x7fff00201336 = 0x0;
    *(uint8_t*)0x7fff00201335 = 0x0;
    *(uint8_t*)0x7fff00201334 = 0x0;
    *(uint8_t*)0x7fff00201333 = 0x0;
    *(uint8_t*)0x7fff00201332 = 0x0;
    *(uint8_t*)0x7fff00201331 = 0x0;
    *(uint128_t*)0x7fff00201330 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020134f = 0x0;
    *(uint8_t*)0x7fff0020134e = 0x0;
    *(uint8_t*)0x7fff0020134d = 0x0;
    *(uint8_t*)0x7fff0020134c = 0x0;
    *(uint8_t*)0x7fff0020134b = 0x0;
    *(uint8_t*)0x7fff0020134a = 0x0;
    *(uint8_t*)0x7fff00201349 = 0x0;
    *(uint8_t*)0x7fff00201348 = 0x0;
    *(uint8_t*)0x7fff00201347 = 0x0;
    *(uint8_t*)0x7fff00201346 = 0x0;
    *(uint8_t*)0x7fff00201345 = 0x0;
    *(uint8_t*)0x7fff00201344 = 0x0;
    *(uint8_t*)0x7fff00201343 = 0x0;
    *(uint8_t*)0x7fff00201342 = 0x0;
    *(uint8_t*)0x7fff00201341 = 0x0;
    *(uint128_t*)0x7fff00201340 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020135f = 0x0;
    *(uint8_t*)0x7fff0020135e = 0x0;
    *(uint8_t*)0x7fff0020135d = 0x0;
    *(uint8_t*)0x7fff0020135c = 0x0;
    *(uint8_t*)0x7fff0020135b = 0x0;
    *(uint8_t*)0x7fff0020135a = 0x0;
    *(uint8_t*)0x7fff00201359 = 0x0;
    *(uint8_t*)0x7fff00201358 = 0x0;
    *(uint8_t*)0x7fff00201357 = 0x0;
    *(uint8_t*)0x7fff00201356 = 0x0;
    *(uint8_t*)0x7fff00201355 = 0x0;
    *(uint8_t*)0x7fff00201354 = 0x0;
    *(uint8_t*)0x7fff00201353 = 0x0;
    *(uint8_t*)0x7fff00201352 = 0x0;
    *(uint8_t*)0x7fff00201351 = 0x0;
    *(uint128_t*)0x7fff00201350 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020136f = 0x0;
    *(uint8_t*)0x7fff0020136e = 0x0;
    *(uint8_t*)0x7fff0020136d = 0x0;
    *(uint8_t*)0x7fff0020136c = 0x0;
    *(uint8_t*)0x7fff0020136b = 0x0;
    *(uint8_t*)0x7fff0020136a = 0x0;
    *(uint8_t*)0x7fff00201369 = 0x0;
    *(uint8_t*)0x7fff00201368 = 0x0;
    *(uint8_t*)0x7fff00201367 = 0x0;
    *(uint8_t*)0x7fff00201366 = 0x0;
    *(uint8_t*)0x7fff00201365 = 0x0;
    *(uint8_t*)0x7fff00201364 = 0x0;
    *(uint8_t*)0x7fff00201363 = 0x0;
    *(uint8_t*)0x7fff00201362 = 0x0;
    *(uint8_t*)0x7fff00201361 = 0x0;
    *(uint128_t*)0x7fff00201360 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t505;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020137f = 0x0;
    *(uint8_t*)0x7fff0020137e = 0x0;
    *(uint8_t*)0x7fff0020137d = 0x0;
    *(uint8_t*)0x7fff0020137c = 0x0;
    *(uint8_t*)0x7fff0020137b = 0x0;
    *(uint8_t*)0x7fff0020137a = 0x0;
    *(uint8_t*)0x7fff00201379 = 0x0;
    *(uint8_t*)0x7fff00201378 = 0x0;
    *(uint8_t*)0x7fff00201377 = 0x0;
    *(uint8_t*)0x7fff00201376 = 0x0;
    *(uint8_t*)0x7fff00201375 = 0x0;
    *(uint8_t*)0x7fff00201374 = 0x0;
    *(uint8_t*)0x7fff00201373 = 0x0;
    *(uint8_t*)0x7fff00201372 = 0x0;
    *(uint8_t*)0x7fff00201371 = 0x0;
    *(uint128_t*)0x7fff00201370 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020138f = 0x0;
    *(uint8_t*)0x7fff0020138e = 0x0;
    *(uint8_t*)0x7fff0020138d = 0x0;
    *(uint8_t*)0x7fff0020138c = 0x0;
    *(uint8_t*)0x7fff0020138b = 0x0;
    *(uint8_t*)0x7fff0020138a = 0x0;
    *(uint8_t*)0x7fff00201389 = 0x0;
    *(uint8_t*)0x7fff00201388 = 0x0;
    *(uint8_t*)0x7fff00201387 = 0x0;
    *(uint8_t*)0x7fff00201386 = 0x0;
    *(uint8_t*)0x7fff00201385 = 0x0;
    *(uint8_t*)0x7fff00201384 = 0x0;
    *(uint8_t*)0x7fff00201383 = 0x0;
    *(uint8_t*)0x7fff00201382 = 0x0;
    *(uint8_t*)0x7fff00201381 = 0x0;
    *(uint128_t*)0x7fff00201380 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020139f = 0x0;
    *(uint8_t*)0x7fff0020139e = 0x0;
    *(uint8_t*)0x7fff0020139d = 0x0;
    *(uint8_t*)0x7fff0020139c = 0x0;
    *(uint8_t*)0x7fff0020139b = 0x0;
    *(uint8_t*)0x7fff0020139a = 0x0;
    *(uint8_t*)0x7fff00201399 = 0x0;
    *(uint8_t*)0x7fff00201398 = 0x0;
    *(uint8_t*)0x7fff00201397 = 0x0;
    *(uint8_t*)0x7fff00201396 = 0x0;
    *(uint8_t*)0x7fff00201395 = 0x0;
    *(uint8_t*)0x7fff00201394 = 0x0;
    *(uint8_t*)0x7fff00201393 = 0x0;
    *(uint8_t*)0x7fff00201392 = 0x0;
    *(uint8_t*)0x7fff00201391 = 0x0;
    *(uint128_t*)0x7fff00201390 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002013af = 0x0;
    *(uint8_t*)0x7fff002013ae = 0x0;
    *(uint8_t*)0x7fff002013ad = 0x0;
    *(uint8_t*)0x7fff002013ac = 0x0;
    *(uint8_t*)0x7fff002013ab = 0x0;
    *(uint8_t*)0x7fff002013aa = 0x0;
    *(uint8_t*)0x7fff002013a9 = 0x0;
    *(uint8_t*)0x7fff002013a8 = 0x0;
    *(uint8_t*)0x7fff002013a7 = 0x0;
    *(uint8_t*)0x7fff002013a6 = 0x0;
    *(uint8_t*)0x7fff002013a5 = 0x0;
    *(uint8_t*)0x7fff002013a4 = 0x0;
    *(uint8_t*)0x7fff002013a3 = 0x0;
    *(uint8_t*)0x7fff002013a2 = 0x0;
    *(uint8_t*)0x7fff002013a1 = 0x0;
    *(uint128_t*)0x7fff002013a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002013bf = 0x0;
    *(uint8_t*)0x7fff002013be = 0x0;
    *(uint8_t*)0x7fff002013bd = 0x0;
    *(uint8_t*)0x7fff002013bc = 0x0;
    *(uint8_t*)0x7fff002013bb = 0x0;
    *(uint8_t*)0x7fff002013ba = 0x0;
    *(uint8_t*)0x7fff002013b9 = 0x0;
    *(uint8_t*)0x7fff002013b8 = 0x0;
    *(uint8_t*)0x7fff002013b7 = 0x0;
    *(uint8_t*)0x7fff002013b6 = 0x0;
    *(uint8_t*)0x7fff002013b5 = 0x0;
    *(uint8_t*)0x7fff002013b4 = 0x0;
    *(uint8_t*)0x7fff002013b3 = 0x0;
    *(uint8_t*)0x7fff002013b2 = 0x0;
    *(uint8_t*)0x7fff002013b1 = 0x0;
    *(uint128_t*)0x7fff002013b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002013cf = 0x0;
    *(uint8_t*)0x7fff002013ce = 0x0;
    *(uint8_t*)0x7fff002013cd = 0x0;
    *(uint8_t*)0x7fff002013cc = 0x0;
    *(uint8_t*)0x7fff002013cb = 0x0;
    *(uint8_t*)0x7fff002013ca = 0x0;
    *(uint8_t*)0x7fff002013c9 = 0x0;
    *(uint8_t*)0x7fff002013c8 = 0x0;
    *(uint8_t*)0x7fff002013c7 = 0x0;
    *(uint8_t*)0x7fff002013c6 = 0x0;
    *(uint8_t*)0x7fff002013c5 = 0x0;
    *(uint8_t*)0x7fff002013c4 = 0x0;
    *(uint8_t*)0x7fff002013c3 = 0x0;
    *(uint8_t*)0x7fff002013c2 = 0x0;
    *(uint8_t*)0x7fff002013c1 = 0x0;
    *(uint128_t*)0x7fff002013c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002013df = 0x0;
    *(uint8_t*)0x7fff002013de = 0x0;
    *(uint8_t*)0x7fff002013dd = 0x0;
    *(uint8_t*)0x7fff002013dc = 0x0;
    *(uint8_t*)0x7fff002013db = 0x0;
    *(uint8_t*)0x7fff002013da = 0x0;
    *(uint8_t*)0x7fff002013d9 = 0x0;
    *(uint8_t*)0x7fff002013d8 = 0x0;
    *(uint8_t*)0x7fff002013d7 = 0x0;
    *(uint8_t*)0x7fff002013d6 = 0x0;
    *(uint8_t*)0x7fff002013d5 = 0x0;
    *(uint8_t*)0x7fff002013d4 = 0x0;
    *(uint8_t*)0x7fff002013d3 = 0x0;
    *(uint8_t*)0x7fff002013d2 = 0x0;
    *(uint8_t*)0x7fff002013d1 = 0x0;
    *(uint128_t*)0x7fff002013d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002013ef = 0x0;
    *(uint8_t*)0x7fff002013ee = 0x0;
    *(uint8_t*)0x7fff002013ed = 0x0;
    *(uint8_t*)0x7fff002013ec = 0x0;
    *(uint8_t*)0x7fff002013eb = 0x0;
    *(uint8_t*)0x7fff002013ea = 0x0;
    *(uint8_t*)0x7fff002013e9 = 0x0;
    *(uint8_t*)0x7fff002013e8 = 0x0;
    *(uint8_t*)0x7fff002013e7 = 0x0;
    *(uint8_t*)0x7fff002013e6 = 0x0;
    *(uint8_t*)0x7fff002013e5 = 0x0;
    *(uint8_t*)0x7fff002013e4 = 0x0;
    *(uint8_t*)0x7fff002013e3 = 0x0;
    *(uint8_t*)0x7fff002013e2 = 0x0;
    *(uint8_t*)0x7fff002013e1 = 0x0;
    *(uint128_t*)0x7fff002013e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t506;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002013ff = 0x0;
    *(uint8_t*)0x7fff002013fe = 0x0;
    *(uint8_t*)0x7fff002013fd = 0x0;
    *(uint8_t*)0x7fff002013fc = 0x0;
    *(uint8_t*)0x7fff002013fb = 0x0;
    *(uint8_t*)0x7fff002013fa = 0x0;
    *(uint8_t*)0x7fff002013f9 = 0x0;
    *(uint8_t*)0x7fff002013f8 = 0x0;
    *(uint8_t*)0x7fff002013f7 = 0x0;
    *(uint8_t*)0x7fff002013f6 = 0x0;
    *(uint8_t*)0x7fff002013f5 = 0x0;
    *(uint8_t*)0x7fff002013f4 = 0x0;
    *(uint8_t*)0x7fff002013f3 = 0x0;
    *(uint8_t*)0x7fff002013f2 = 0x0;
    *(uint8_t*)0x7fff002013f1 = 0x0;
    *(uint128_t*)0x7fff002013f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020140f = 0x0;
    *(uint8_t*)0x7fff0020140e = 0x0;
    *(uint8_t*)0x7fff0020140d = 0x0;
    *(uint8_t*)0x7fff0020140c = 0x0;
    *(uint8_t*)0x7fff0020140b = 0x0;
    *(uint8_t*)0x7fff0020140a = 0x0;
    *(uint8_t*)0x7fff00201409 = 0x0;
    *(uint8_t*)0x7fff00201408 = 0x0;
    *(uint8_t*)0x7fff00201407 = 0x0;
    *(uint8_t*)0x7fff00201406 = 0x0;
    *(uint8_t*)0x7fff00201405 = 0x0;
    *(uint8_t*)0x7fff00201404 = 0x0;
    *(uint8_t*)0x7fff00201403 = 0x0;
    *(uint8_t*)0x7fff00201402 = 0x0;
    *(uint8_t*)0x7fff00201401 = 0x0;
    *(uint128_t*)0x7fff00201400 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020141f = 0x0;
    *(uint8_t*)0x7fff0020141e = 0x0;
    *(uint8_t*)0x7fff0020141d = 0x0;
    *(uint8_t*)0x7fff0020141c = 0x0;
    *(uint8_t*)0x7fff0020141b = 0x0;
    *(uint8_t*)0x7fff0020141a = 0x0;
    *(uint8_t*)0x7fff00201419 = 0x0;
    *(uint8_t*)0x7fff00201418 = 0x0;
    *(uint8_t*)0x7fff00201417 = 0x0;
    *(uint8_t*)0x7fff00201416 = 0x0;
    *(uint8_t*)0x7fff00201415 = 0x0;
    *(uint8_t*)0x7fff00201414 = 0x0;
    *(uint8_t*)0x7fff00201413 = 0x0;
    *(uint8_t*)0x7fff00201412 = 0x0;
    *(uint8_t*)0x7fff00201411 = 0x0;
    *(uint128_t*)0x7fff00201410 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020142f = 0x0;
    *(uint8_t*)0x7fff0020142e = 0x0;
    *(uint8_t*)0x7fff0020142d = 0x0;
    *(uint8_t*)0x7fff0020142c = 0x0;
    *(uint8_t*)0x7fff0020142b = 0x0;
    *(uint8_t*)0x7fff0020142a = 0x0;
    *(uint8_t*)0x7fff00201429 = 0x0;
    *(uint8_t*)0x7fff00201428 = 0x0;
    *(uint8_t*)0x7fff00201427 = 0x0;
    *(uint8_t*)0x7fff00201426 = 0x0;
    *(uint8_t*)0x7fff00201425 = 0x0;
    *(uint8_t*)0x7fff00201424 = 0x0;
    *(uint8_t*)0x7fff00201423 = 0x0;
    *(uint8_t*)0x7fff00201422 = 0x0;
    *(uint8_t*)0x7fff00201421 = 0x0;
    *(uint128_t*)0x7fff00201420 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020143f = 0x0;
    *(uint8_t*)0x7fff0020143e = 0x0;
    *(uint8_t*)0x7fff0020143d = 0x0;
    *(uint8_t*)0x7fff0020143c = 0x0;
    *(uint8_t*)0x7fff0020143b = 0x0;
    *(uint8_t*)0x7fff0020143a = 0x0;
    *(uint8_t*)0x7fff00201439 = 0x0;
    *(uint8_t*)0x7fff00201438 = 0x0;
    *(uint8_t*)0x7fff00201437 = 0x0;
    *(uint8_t*)0x7fff00201436 = 0x0;
    *(uint8_t*)0x7fff00201435 = 0x0;
    *(uint8_t*)0x7fff00201434 = 0x0;
    *(uint8_t*)0x7fff00201433 = 0x0;
    *(uint8_t*)0x7fff00201432 = 0x0;
    *(uint8_t*)0x7fff00201431 = 0x0;
    *(uint128_t*)0x7fff00201430 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020144f = 0x0;
    *(uint8_t*)0x7fff0020144e = 0x0;
    *(uint8_t*)0x7fff0020144d = 0x0;
    *(uint8_t*)0x7fff0020144c = 0x0;
    *(uint8_t*)0x7fff0020144b = 0x0;
    *(uint8_t*)0x7fff0020144a = 0x0;
    *(uint8_t*)0x7fff00201449 = 0x0;
    *(uint8_t*)0x7fff00201448 = 0x0;
    *(uint8_t*)0x7fff00201447 = 0x0;
    *(uint8_t*)0x7fff00201446 = 0x0;
    *(uint8_t*)0x7fff00201445 = 0x0;
    *(uint8_t*)0x7fff00201444 = 0x0;
    *(uint8_t*)0x7fff00201443 = 0x0;
    *(uint8_t*)0x7fff00201442 = 0x0;
    *(uint8_t*)0x7fff00201441 = 0x0;
    *(uint128_t*)0x7fff00201440 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020145f = 0x0;
    *(uint8_t*)0x7fff0020145e = 0x0;
    *(uint8_t*)0x7fff0020145d = 0x0;
    *(uint8_t*)0x7fff0020145c = 0x0;
    *(uint8_t*)0x7fff0020145b = 0x0;
    *(uint8_t*)0x7fff0020145a = 0x0;
    *(uint8_t*)0x7fff00201459 = 0x0;
    *(uint8_t*)0x7fff00201458 = 0x0;
    *(uint8_t*)0x7fff00201457 = 0x0;
    *(uint8_t*)0x7fff00201456 = 0x0;
    *(uint8_t*)0x7fff00201455 = 0x0;
    *(uint8_t*)0x7fff00201454 = 0x0;
    *(uint8_t*)0x7fff00201453 = 0x0;
    *(uint8_t*)0x7fff00201452 = 0x0;
    *(uint8_t*)0x7fff00201451 = 0x0;
    *(uint128_t*)0x7fff00201450 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020146f = 0x0;
    *(uint8_t*)0x7fff0020146e = 0x0;
    *(uint8_t*)0x7fff0020146d = 0x0;
    *(uint8_t*)0x7fff0020146c = 0x0;
    *(uint8_t*)0x7fff0020146b = 0x0;
    *(uint8_t*)0x7fff0020146a = 0x0;
    *(uint8_t*)0x7fff00201469 = 0x0;
    *(uint8_t*)0x7fff00201468 = 0x0;
    *(uint8_t*)0x7fff00201467 = 0x0;
    *(uint8_t*)0x7fff00201466 = 0x0;
    *(uint8_t*)0x7fff00201465 = 0x0;
    *(uint8_t*)0x7fff00201464 = 0x0;
    *(uint8_t*)0x7fff00201463 = 0x0;
    *(uint8_t*)0x7fff00201462 = 0x0;
    *(uint8_t*)0x7fff00201461 = 0x0;
    *(uint128_t*)0x7fff00201460 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t507;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020147f = 0x0;
    *(uint8_t*)0x7fff0020147e = 0x0;
    *(uint8_t*)0x7fff0020147d = 0x0;
    *(uint8_t*)0x7fff0020147c = 0x0;
    *(uint8_t*)0x7fff0020147b = 0x0;
    *(uint8_t*)0x7fff0020147a = 0x0;
    *(uint8_t*)0x7fff00201479 = 0x0;
    *(uint8_t*)0x7fff00201478 = 0x0;
    *(uint8_t*)0x7fff00201477 = 0x0;
    *(uint8_t*)0x7fff00201476 = 0x0;
    *(uint8_t*)0x7fff00201475 = 0x0;
    *(uint8_t*)0x7fff00201474 = 0x0;
    *(uint8_t*)0x7fff00201473 = 0x0;
    *(uint8_t*)0x7fff00201472 = 0x0;
    *(uint8_t*)0x7fff00201471 = 0x0;
    *(uint128_t*)0x7fff00201470 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020148f = 0x0;
    *(uint8_t*)0x7fff0020148e = 0x0;
    *(uint8_t*)0x7fff0020148d = 0x0;
    *(uint8_t*)0x7fff0020148c = 0x0;
    *(uint8_t*)0x7fff0020148b = 0x0;
    *(uint8_t*)0x7fff0020148a = 0x0;
    *(uint8_t*)0x7fff00201489 = 0x0;
    *(uint8_t*)0x7fff00201488 = 0x0;
    *(uint8_t*)0x7fff00201487 = 0x0;
    *(uint8_t*)0x7fff00201486 = 0x0;
    *(uint8_t*)0x7fff00201485 = 0x0;
    *(uint8_t*)0x7fff00201484 = 0x0;
    *(uint8_t*)0x7fff00201483 = 0x0;
    *(uint8_t*)0x7fff00201482 = 0x0;
    *(uint8_t*)0x7fff00201481 = 0x0;
    *(uint128_t*)0x7fff00201480 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020149f = 0x0;
    *(uint8_t*)0x7fff0020149e = 0x0;
    *(uint8_t*)0x7fff0020149d = 0x0;
    *(uint8_t*)0x7fff0020149c = 0x0;
    *(uint8_t*)0x7fff0020149b = 0x0;
    *(uint8_t*)0x7fff0020149a = 0x0;
    *(uint8_t*)0x7fff00201499 = 0x0;
    *(uint8_t*)0x7fff00201498 = 0x0;
    *(uint8_t*)0x7fff00201497 = 0x0;
    *(uint8_t*)0x7fff00201496 = 0x0;
    *(uint8_t*)0x7fff00201495 = 0x0;
    *(uint8_t*)0x7fff00201494 = 0x0;
    *(uint8_t*)0x7fff00201493 = 0x0;
    *(uint8_t*)0x7fff00201492 = 0x0;
    *(uint8_t*)0x7fff00201491 = 0x0;
    *(uint128_t*)0x7fff00201490 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002014af = 0x0;
    *(uint8_t*)0x7fff002014ae = 0x0;
    *(uint8_t*)0x7fff002014ad = 0x0;
    *(uint8_t*)0x7fff002014ac = 0x0;
    *(uint8_t*)0x7fff002014ab = 0x0;
    *(uint8_t*)0x7fff002014aa = 0x0;
    *(uint8_t*)0x7fff002014a9 = 0x0;
    *(uint8_t*)0x7fff002014a8 = 0x0;
    *(uint8_t*)0x7fff002014a7 = 0x0;
    *(uint8_t*)0x7fff002014a6 = 0x0;
    *(uint8_t*)0x7fff002014a5 = 0x0;
    *(uint8_t*)0x7fff002014a4 = 0x0;
    *(uint8_t*)0x7fff002014a3 = 0x0;
    *(uint8_t*)0x7fff002014a2 = 0x0;
    *(uint8_t*)0x7fff002014a1 = 0x0;
    *(uint128_t*)0x7fff002014a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002014bf = 0x0;
    *(uint8_t*)0x7fff002014be = 0x0;
    *(uint8_t*)0x7fff002014bd = 0x0;
    *(uint8_t*)0x7fff002014bc = 0x0;
    *(uint8_t*)0x7fff002014bb = 0x0;
    *(uint8_t*)0x7fff002014ba = 0x0;
    *(uint8_t*)0x7fff002014b9 = 0x0;
    *(uint8_t*)0x7fff002014b8 = 0x0;
    *(uint8_t*)0x7fff002014b7 = 0x0;
    *(uint8_t*)0x7fff002014b6 = 0x0;
    *(uint8_t*)0x7fff002014b5 = 0x0;
    *(uint8_t*)0x7fff002014b4 = 0x0;
    *(uint8_t*)0x7fff002014b3 = 0x0;
    *(uint8_t*)0x7fff002014b2 = 0x0;
    *(uint8_t*)0x7fff002014b1 = 0x0;
    *(uint128_t*)0x7fff002014b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002014cf = 0x0;
    *(uint8_t*)0x7fff002014ce = 0x0;
    *(uint8_t*)0x7fff002014cd = 0x0;
    *(uint8_t*)0x7fff002014cc = 0x0;
    *(uint8_t*)0x7fff002014cb = 0x0;
    *(uint8_t*)0x7fff002014ca = 0x0;
    *(uint8_t*)0x7fff002014c9 = 0x0;
    *(uint8_t*)0x7fff002014c8 = 0x0;
    *(uint8_t*)0x7fff002014c7 = 0x0;
    *(uint8_t*)0x7fff002014c6 = 0x0;
    *(uint8_t*)0x7fff002014c5 = 0x0;
    *(uint8_t*)0x7fff002014c4 = 0x0;
    *(uint8_t*)0x7fff002014c3 = 0x0;
    *(uint8_t*)0x7fff002014c2 = 0x0;
    *(uint8_t*)0x7fff002014c1 = 0x0;
    *(uint128_t*)0x7fff002014c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002014df = 0x0;
    *(uint8_t*)0x7fff002014de = 0x0;
    *(uint8_t*)0x7fff002014dd = 0x0;
    *(uint8_t*)0x7fff002014dc = 0x0;
    *(uint8_t*)0x7fff002014db = 0x0;
    *(uint8_t*)0x7fff002014da = 0x0;
    *(uint8_t*)0x7fff002014d9 = 0x0;
    *(uint8_t*)0x7fff002014d8 = 0x0;
    *(uint8_t*)0x7fff002014d7 = 0x0;
    *(uint8_t*)0x7fff002014d6 = 0x0;
    *(uint8_t*)0x7fff002014d5 = 0x0;
    *(uint8_t*)0x7fff002014d4 = 0x0;
    *(uint8_t*)0x7fff002014d3 = 0x0;
    *(uint8_t*)0x7fff002014d2 = 0x0;
    *(uint8_t*)0x7fff002014d1 = 0x0;
    *(uint128_t*)0x7fff002014d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002014ef = 0x0;
    *(uint8_t*)0x7fff002014ee = 0x0;
    *(uint8_t*)0x7fff002014ed = 0x0;
    *(uint8_t*)0x7fff002014ec = 0x0;
    *(uint8_t*)0x7fff002014eb = 0x0;
    *(uint8_t*)0x7fff002014ea = 0x0;
    *(uint8_t*)0x7fff002014e9 = 0x0;
    *(uint8_t*)0x7fff002014e8 = 0x0;
    *(uint8_t*)0x7fff002014e7 = 0x0;
    *(uint8_t*)0x7fff002014e6 = 0x0;
    *(uint8_t*)0x7fff002014e5 = 0x0;
    *(uint8_t*)0x7fff002014e4 = 0x0;
    *(uint8_t*)0x7fff002014e3 = 0x0;
    *(uint8_t*)0x7fff002014e2 = 0x0;
    *(uint8_t*)0x7fff002014e1 = 0x0;
    *(uint128_t*)0x7fff002014e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t508;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002014ff = 0x0;
    *(uint8_t*)0x7fff002014fe = 0x0;
    *(uint8_t*)0x7fff002014fd = 0x0;
    *(uint8_t*)0x7fff002014fc = 0x0;
    *(uint8_t*)0x7fff002014fb = 0x0;
    *(uint8_t*)0x7fff002014fa = 0x0;
    *(uint8_t*)0x7fff002014f9 = 0x0;
    *(uint8_t*)0x7fff002014f8 = 0x0;
    *(uint8_t*)0x7fff002014f7 = 0x0;
    *(uint8_t*)0x7fff002014f6 = 0x0;
    *(uint8_t*)0x7fff002014f5 = 0x0;
    *(uint8_t*)0x7fff002014f4 = 0x0;
    *(uint8_t*)0x7fff002014f3 = 0x0;
    *(uint8_t*)0x7fff002014f2 = 0x0;
    *(uint8_t*)0x7fff002014f1 = 0x0;
    *(uint128_t*)0x7fff002014f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020150f = 0x0;
    *(uint8_t*)0x7fff0020150e = 0x0;
    *(uint8_t*)0x7fff0020150d = 0x0;
    *(uint8_t*)0x7fff0020150c = 0x0;
    *(uint8_t*)0x7fff0020150b = 0x0;
    *(uint8_t*)0x7fff0020150a = 0x0;
    *(uint8_t*)0x7fff00201509 = 0x0;
    *(uint8_t*)0x7fff00201508 = 0x0;
    *(uint8_t*)0x7fff00201507 = 0x0;
    *(uint8_t*)0x7fff00201506 = 0x0;
    *(uint8_t*)0x7fff00201505 = 0x0;
    *(uint8_t*)0x7fff00201504 = 0x0;
    *(uint8_t*)0x7fff00201503 = 0x0;
    *(uint8_t*)0x7fff00201502 = 0x0;
    *(uint8_t*)0x7fff00201501 = 0x0;
    *(uint128_t*)0x7fff00201500 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020151f = 0x0;
    *(uint8_t*)0x7fff0020151e = 0x0;
    *(uint8_t*)0x7fff0020151d = 0x0;
    *(uint8_t*)0x7fff0020151c = 0x0;
    *(uint8_t*)0x7fff0020151b = 0x0;
    *(uint8_t*)0x7fff0020151a = 0x0;
    *(uint8_t*)0x7fff00201519 = 0x0;
    *(uint8_t*)0x7fff00201518 = 0x0;
    *(uint8_t*)0x7fff00201517 = 0x0;
    *(uint8_t*)0x7fff00201516 = 0x0;
    *(uint8_t*)0x7fff00201515 = 0x0;
    *(uint8_t*)0x7fff00201514 = 0x0;
    *(uint8_t*)0x7fff00201513 = 0x0;
    *(uint8_t*)0x7fff00201512 = 0x0;
    *(uint8_t*)0x7fff00201511 = 0x0;
    *(uint128_t*)0x7fff00201510 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020152f = 0x0;
    *(uint8_t*)0x7fff0020152e = 0x0;
    *(uint8_t*)0x7fff0020152d = 0x0;
    *(uint8_t*)0x7fff0020152c = 0x0;
    *(uint8_t*)0x7fff0020152b = 0x0;
    *(uint8_t*)0x7fff0020152a = 0x0;
    *(uint8_t*)0x7fff00201529 = 0x0;
    *(uint8_t*)0x7fff00201528 = 0x0;
    *(uint8_t*)0x7fff00201527 = 0x0;
    *(uint8_t*)0x7fff00201526 = 0x0;
    *(uint8_t*)0x7fff00201525 = 0x0;
    *(uint8_t*)0x7fff00201524 = 0x0;
    *(uint8_t*)0x7fff00201523 = 0x0;
    *(uint8_t*)0x7fff00201522 = 0x0;
    *(uint8_t*)0x7fff00201521 = 0x0;
    *(uint128_t*)0x7fff00201520 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020153f = 0x0;
    *(uint8_t*)0x7fff0020153e = 0x0;
    *(uint8_t*)0x7fff0020153d = 0x0;
    *(uint8_t*)0x7fff0020153c = 0x0;
    *(uint8_t*)0x7fff0020153b = 0x0;
    *(uint8_t*)0x7fff0020153a = 0x0;
    *(uint8_t*)0x7fff00201539 = 0x0;
    *(uint8_t*)0x7fff00201538 = 0x0;
    *(uint8_t*)0x7fff00201537 = 0x0;
    *(uint8_t*)0x7fff00201536 = 0x0;
    *(uint8_t*)0x7fff00201535 = 0x0;
    *(uint8_t*)0x7fff00201534 = 0x0;
    *(uint8_t*)0x7fff00201533 = 0x0;
    *(uint8_t*)0x7fff00201532 = 0x0;
    *(uint8_t*)0x7fff00201531 = 0x0;
    *(uint128_t*)0x7fff00201530 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020154f = 0x0;
    *(uint8_t*)0x7fff0020154e = 0x0;
    *(uint8_t*)0x7fff0020154d = 0x0;
    *(uint8_t*)0x7fff0020154c = 0x0;
    *(uint8_t*)0x7fff0020154b = 0x0;
    *(uint8_t*)0x7fff0020154a = 0x0;
    *(uint8_t*)0x7fff00201549 = 0x0;
    *(uint8_t*)0x7fff00201548 = 0x0;
    *(uint8_t*)0x7fff00201547 = 0x0;
    *(uint8_t*)0x7fff00201546 = 0x0;
    *(uint8_t*)0x7fff00201545 = 0x0;
    *(uint8_t*)0x7fff00201544 = 0x0;
    *(uint8_t*)0x7fff00201543 = 0x0;
    *(uint8_t*)0x7fff00201542 = 0x0;
    *(uint8_t*)0x7fff00201541 = 0x0;
    *(uint128_t*)0x7fff00201540 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020155f = 0x0;
    *(uint8_t*)0x7fff0020155e = 0x0;
    *(uint8_t*)0x7fff0020155d = 0x0;
    *(uint8_t*)0x7fff0020155c = 0x0;
    *(uint8_t*)0x7fff0020155b = 0x0;
    *(uint8_t*)0x7fff0020155a = 0x0;
    *(uint8_t*)0x7fff00201559 = 0x0;
    *(uint8_t*)0x7fff00201558 = 0x0;
    *(uint8_t*)0x7fff00201557 = 0x0;
    *(uint8_t*)0x7fff00201556 = 0x0;
    *(uint8_t*)0x7fff00201555 = 0x0;
    *(uint8_t*)0x7fff00201554 = 0x0;
    *(uint8_t*)0x7fff00201553 = 0x0;
    *(uint8_t*)0x7fff00201552 = 0x0;
    *(uint8_t*)0x7fff00201551 = 0x0;
    *(uint128_t*)0x7fff00201550 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020156f = 0x0;
    *(uint8_t*)0x7fff0020156e = 0x0;
    *(uint8_t*)0x7fff0020156d = 0x0;
    *(uint8_t*)0x7fff0020156c = 0x0;
    *(uint8_t*)0x7fff0020156b = 0x0;
    *(uint8_t*)0x7fff0020156a = 0x0;
    *(uint8_t*)0x7fff00201569 = 0x0;
    *(uint8_t*)0x7fff00201568 = 0x0;
    *(uint8_t*)0x7fff00201567 = 0x0;
    *(uint8_t*)0x7fff00201566 = 0x0;
    *(uint8_t*)0x7fff00201565 = 0x0;
    *(uint8_t*)0x7fff00201564 = 0x0;
    *(uint8_t*)0x7fff00201563 = 0x0;
    *(uint8_t*)0x7fff00201562 = 0x0;
    *(uint8_t*)0x7fff00201561 = 0x0;
    *(uint128_t*)0x7fff00201560 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t509;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020157f = 0x0;
    *(uint8_t*)0x7fff0020157e = 0x0;
    *(uint8_t*)0x7fff0020157d = 0x0;
    *(uint8_t*)0x7fff0020157c = 0x0;
    *(uint8_t*)0x7fff0020157b = 0x0;
    *(uint8_t*)0x7fff0020157a = 0x0;
    *(uint8_t*)0x7fff00201579 = 0x0;
    *(uint8_t*)0x7fff00201578 = 0x0;
    *(uint8_t*)0x7fff00201577 = 0x0;
    *(uint8_t*)0x7fff00201576 = 0x0;
    *(uint8_t*)0x7fff00201575 = 0x0;
    *(uint8_t*)0x7fff00201574 = 0x0;
    *(uint8_t*)0x7fff00201573 = 0x0;
    *(uint8_t*)0x7fff00201572 = 0x0;
    *(uint8_t*)0x7fff00201571 = 0x0;
    *(uint128_t*)0x7fff00201570 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020158f = 0x0;
    *(uint8_t*)0x7fff0020158e = 0x0;
    *(uint8_t*)0x7fff0020158d = 0x0;
    *(uint8_t*)0x7fff0020158c = 0x0;
    *(uint8_t*)0x7fff0020158b = 0x0;
    *(uint8_t*)0x7fff0020158a = 0x0;
    *(uint8_t*)0x7fff00201589 = 0x0;
    *(uint8_t*)0x7fff00201588 = 0x0;
    *(uint8_t*)0x7fff00201587 = 0x0;
    *(uint8_t*)0x7fff00201586 = 0x0;
    *(uint8_t*)0x7fff00201585 = 0x0;
    *(uint8_t*)0x7fff00201584 = 0x0;
    *(uint8_t*)0x7fff00201583 = 0x0;
    *(uint8_t*)0x7fff00201582 = 0x0;
    *(uint8_t*)0x7fff00201581 = 0x0;
    *(uint128_t*)0x7fff00201580 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020159f = 0x0;
    *(uint8_t*)0x7fff0020159e = 0x0;
    *(uint8_t*)0x7fff0020159d = 0x0;
    *(uint8_t*)0x7fff0020159c = 0x0;
    *(uint8_t*)0x7fff0020159b = 0x0;
    *(uint8_t*)0x7fff0020159a = 0x0;
    *(uint8_t*)0x7fff00201599 = 0x0;
    *(uint8_t*)0x7fff00201598 = 0x0;
    *(uint8_t*)0x7fff00201597 = 0x0;
    *(uint8_t*)0x7fff00201596 = 0x0;
    *(uint8_t*)0x7fff00201595 = 0x0;
    *(uint8_t*)0x7fff00201594 = 0x0;
    *(uint8_t*)0x7fff00201593 = 0x0;
    *(uint8_t*)0x7fff00201592 = 0x0;
    *(uint8_t*)0x7fff00201591 = 0x0;
    *(uint128_t*)0x7fff00201590 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002015af = 0x0;
    *(uint8_t*)0x7fff002015ae = 0x0;
    *(uint8_t*)0x7fff002015ad = 0x0;
    *(uint8_t*)0x7fff002015ac = 0x0;
    *(uint8_t*)0x7fff002015ab = 0x0;
    *(uint8_t*)0x7fff002015aa = 0x0;
    *(uint8_t*)0x7fff002015a9 = 0x0;
    *(uint8_t*)0x7fff002015a8 = 0x0;
    *(uint8_t*)0x7fff002015a7 = 0x0;
    *(uint8_t*)0x7fff002015a6 = 0x0;
    *(uint8_t*)0x7fff002015a5 = 0x0;
    *(uint8_t*)0x7fff002015a4 = 0x0;
    *(uint8_t*)0x7fff002015a3 = 0x0;
    *(uint8_t*)0x7fff002015a2 = 0x0;
    *(uint8_t*)0x7fff002015a1 = 0x0;
    *(uint128_t*)0x7fff002015a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002015bf = 0x0;
    *(uint8_t*)0x7fff002015be = 0x0;
    *(uint8_t*)0x7fff002015bd = 0x0;
    *(uint8_t*)0x7fff002015bc = 0x0;
    *(uint8_t*)0x7fff002015bb = 0x0;
    *(uint8_t*)0x7fff002015ba = 0x0;
    *(uint8_t*)0x7fff002015b9 = 0x0;
    *(uint8_t*)0x7fff002015b8 = 0x0;
    *(uint8_t*)0x7fff002015b7 = 0x0;
    *(uint8_t*)0x7fff002015b6 = 0x0;
    *(uint8_t*)0x7fff002015b5 = 0x0;
    *(uint8_t*)0x7fff002015b4 = 0x0;
    *(uint8_t*)0x7fff002015b3 = 0x0;
    *(uint8_t*)0x7fff002015b2 = 0x0;
    *(uint8_t*)0x7fff002015b1 = 0x0;
    *(uint128_t*)0x7fff002015b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002015cf = 0x0;
    *(uint8_t*)0x7fff002015ce = 0x0;
    *(uint8_t*)0x7fff002015cd = 0x0;
    *(uint8_t*)0x7fff002015cc = 0x0;
    *(uint8_t*)0x7fff002015cb = 0x0;
    *(uint8_t*)0x7fff002015ca = 0x0;
    *(uint8_t*)0x7fff002015c9 = 0x0;
    *(uint8_t*)0x7fff002015c8 = 0x0;
    *(uint8_t*)0x7fff002015c7 = 0x0;
    *(uint8_t*)0x7fff002015c6 = 0x0;
    *(uint8_t*)0x7fff002015c5 = 0x0;
    *(uint8_t*)0x7fff002015c4 = 0x0;
    *(uint8_t*)0x7fff002015c3 = 0x0;
    *(uint8_t*)0x7fff002015c2 = 0x0;
    *(uint8_t*)0x7fff002015c1 = 0x0;
    *(uint128_t*)0x7fff002015c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002015df = 0x0;
    *(uint8_t*)0x7fff002015de = 0x0;
    *(uint8_t*)0x7fff002015dd = 0x0;
    *(uint8_t*)0x7fff002015dc = 0x0;
    *(uint8_t*)0x7fff002015db = 0x0;
    *(uint8_t*)0x7fff002015da = 0x0;
    *(uint8_t*)0x7fff002015d9 = 0x0;
    *(uint8_t*)0x7fff002015d8 = 0x0;
    *(uint8_t*)0x7fff002015d7 = 0x0;
    *(uint8_t*)0x7fff002015d6 = 0x0;
    *(uint8_t*)0x7fff002015d5 = 0x0;
    *(uint8_t*)0x7fff002015d4 = 0x0;
    *(uint8_t*)0x7fff002015d3 = 0x0;
    *(uint8_t*)0x7fff002015d2 = 0x0;
    *(uint8_t*)0x7fff002015d1 = 0x0;
    *(uint128_t*)0x7fff002015d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002015ef = 0x0;
    *(uint8_t*)0x7fff002015ee = 0x0;
    *(uint8_t*)0x7fff002015ed = 0x0;
    *(uint8_t*)0x7fff002015ec = 0x0;
    *(uint8_t*)0x7fff002015eb = 0x0;
    *(uint8_t*)0x7fff002015ea = 0x0;
    *(uint8_t*)0x7fff002015e9 = 0x0;
    *(uint8_t*)0x7fff002015e8 = 0x0;
    *(uint8_t*)0x7fff002015e7 = 0x0;
    *(uint8_t*)0x7fff002015e6 = 0x0;
    *(uint8_t*)0x7fff002015e5 = 0x0;
    *(uint8_t*)0x7fff002015e4 = 0x0;
    *(uint8_t*)0x7fff002015e3 = 0x0;
    *(uint8_t*)0x7fff002015e2 = 0x0;
    *(uint8_t*)0x7fff002015e1 = 0x0;
    *(uint128_t*)0x7fff002015e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t510;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002015ff = 0x0;
    *(uint8_t*)0x7fff002015fe = 0x0;
    *(uint8_t*)0x7fff002015fd = 0x0;
    *(uint8_t*)0x7fff002015fc = 0x0;
    *(uint8_t*)0x7fff002015fb = 0x0;
    *(uint8_t*)0x7fff002015fa = 0x0;
    *(uint8_t*)0x7fff002015f9 = 0x0;
    *(uint8_t*)0x7fff002015f8 = 0x0;
    *(uint8_t*)0x7fff002015f7 = 0x0;
    *(uint8_t*)0x7fff002015f6 = 0x0;
    *(uint8_t*)0x7fff002015f5 = 0x0;
    *(uint8_t*)0x7fff002015f4 = 0x0;
    *(uint8_t*)0x7fff002015f3 = 0x0;
    *(uint8_t*)0x7fff002015f2 = 0x0;
    *(uint8_t*)0x7fff002015f1 = 0x0;
    *(uint128_t*)0x7fff002015f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020160f = 0x0;
    *(uint8_t*)0x7fff0020160e = 0x0;
    *(uint8_t*)0x7fff0020160d = 0x0;
    *(uint8_t*)0x7fff0020160c = 0x0;
    *(uint8_t*)0x7fff0020160b = 0x0;
    *(uint8_t*)0x7fff0020160a = 0x0;
    *(uint8_t*)0x7fff00201609 = 0x0;
    *(uint8_t*)0x7fff00201608 = 0x0;
    *(uint8_t*)0x7fff00201607 = 0x0;
    *(uint8_t*)0x7fff00201606 = 0x0;
    *(uint8_t*)0x7fff00201605 = 0x0;
    *(uint8_t*)0x7fff00201604 = 0x0;
    *(uint8_t*)0x7fff00201603 = 0x0;
    *(uint8_t*)0x7fff00201602 = 0x0;
    *(uint8_t*)0x7fff00201601 = 0x0;
    *(uint128_t*)0x7fff00201600 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020161f = 0x0;
    *(uint8_t*)0x7fff0020161e = 0x0;
    *(uint8_t*)0x7fff0020161d = 0x0;
    *(uint8_t*)0x7fff0020161c = 0x0;
    *(uint8_t*)0x7fff0020161b = 0x0;
    *(uint8_t*)0x7fff0020161a = 0x0;
    *(uint8_t*)0x7fff00201619 = 0x0;
    *(uint8_t*)0x7fff00201618 = 0x0;
    *(uint8_t*)0x7fff00201617 = 0x0;
    *(uint8_t*)0x7fff00201616 = 0x0;
    *(uint8_t*)0x7fff00201615 = 0x0;
    *(uint8_t*)0x7fff00201614 = 0x0;
    *(uint8_t*)0x7fff00201613 = 0x0;
    *(uint8_t*)0x7fff00201612 = 0x0;
    *(uint8_t*)0x7fff00201611 = 0x0;
    *(uint128_t*)0x7fff00201610 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020162f = 0x0;
    *(uint8_t*)0x7fff0020162e = 0x0;
    *(uint8_t*)0x7fff0020162d = 0x0;
    *(uint8_t*)0x7fff0020162c = 0x0;
    *(uint8_t*)0x7fff0020162b = 0x0;
    *(uint8_t*)0x7fff0020162a = 0x0;
    *(uint8_t*)0x7fff00201629 = 0x0;
    *(uint8_t*)0x7fff00201628 = 0x0;
    *(uint8_t*)0x7fff00201627 = 0x0;
    *(uint8_t*)0x7fff00201626 = 0x0;
    *(uint8_t*)0x7fff00201625 = 0x0;
    *(uint8_t*)0x7fff00201624 = 0x0;
    *(uint8_t*)0x7fff00201623 = 0x0;
    *(uint8_t*)0x7fff00201622 = 0x0;
    *(uint8_t*)0x7fff00201621 = 0x0;
    *(uint128_t*)0x7fff00201620 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020163f = 0x0;
    *(uint8_t*)0x7fff0020163e = 0x0;
    *(uint8_t*)0x7fff0020163d = 0x0;
    *(uint8_t*)0x7fff0020163c = 0x0;
    *(uint8_t*)0x7fff0020163b = 0x0;
    *(uint8_t*)0x7fff0020163a = 0x0;
    *(uint8_t*)0x7fff00201639 = 0x0;
    *(uint8_t*)0x7fff00201638 = 0x0;
    *(uint8_t*)0x7fff00201637 = 0x0;
    *(uint8_t*)0x7fff00201636 = 0x0;
    *(uint8_t*)0x7fff00201635 = 0x0;
    *(uint8_t*)0x7fff00201634 = 0x0;
    *(uint8_t*)0x7fff00201633 = 0x0;
    *(uint8_t*)0x7fff00201632 = 0x0;
    *(uint8_t*)0x7fff00201631 = 0x0;
    *(uint128_t*)0x7fff00201630 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020164f = 0x0;
    *(uint8_t*)0x7fff0020164e = 0x0;
    *(uint8_t*)0x7fff0020164d = 0x0;
    *(uint8_t*)0x7fff0020164c = 0x0;
    *(uint8_t*)0x7fff0020164b = 0x0;
    *(uint8_t*)0x7fff0020164a = 0x0;
    *(uint8_t*)0x7fff00201649 = 0x0;
    *(uint8_t*)0x7fff00201648 = 0x0;
    *(uint8_t*)0x7fff00201647 = 0x0;
    *(uint8_t*)0x7fff00201646 = 0x0;
    *(uint8_t*)0x7fff00201645 = 0x0;
    *(uint8_t*)0x7fff00201644 = 0x0;
    *(uint8_t*)0x7fff00201643 = 0x0;
    *(uint8_t*)0x7fff00201642 = 0x0;
    *(uint8_t*)0x7fff00201641 = 0x0;
    *(uint128_t*)0x7fff00201640 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020165f = 0x0;
    *(uint8_t*)0x7fff0020165e = 0x0;
    *(uint8_t*)0x7fff0020165d = 0x0;
    *(uint8_t*)0x7fff0020165c = 0x0;
    *(uint8_t*)0x7fff0020165b = 0x0;
    *(uint8_t*)0x7fff0020165a = 0x0;
    *(uint8_t*)0x7fff00201659 = 0x0;
    *(uint8_t*)0x7fff00201658 = 0x0;
    *(uint8_t*)0x7fff00201657 = 0x0;
    *(uint8_t*)0x7fff00201656 = 0x0;
    *(uint8_t*)0x7fff00201655 = 0x0;
    *(uint8_t*)0x7fff00201654 = 0x0;
    *(uint8_t*)0x7fff00201653 = 0x0;
    *(uint8_t*)0x7fff00201652 = 0x0;
    *(uint8_t*)0x7fff00201651 = 0x0;
    *(uint128_t*)0x7fff00201650 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020166f = 0x0;
    *(uint8_t*)0x7fff0020166e = 0x0;
    *(uint8_t*)0x7fff0020166d = 0x0;
    *(uint8_t*)0x7fff0020166c = 0x0;
    *(uint8_t*)0x7fff0020166b = 0x0;
    *(uint8_t*)0x7fff0020166a = 0x0;
    *(uint8_t*)0x7fff00201669 = 0x0;
    *(uint8_t*)0x7fff00201668 = 0x0;
    *(uint8_t*)0x7fff00201667 = 0x0;
    *(uint8_t*)0x7fff00201666 = 0x0;
    *(uint8_t*)0x7fff00201665 = 0x0;
    *(uint8_t*)0x7fff00201664 = 0x0;
    *(uint8_t*)0x7fff00201663 = 0x0;
    *(uint8_t*)0x7fff00201662 = 0x0;
    *(uint8_t*)0x7fff00201661 = 0x0;
    *(uint128_t*)0x7fff00201660 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t511;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020167f = 0x0;
    *(uint8_t*)0x7fff0020167e = 0x0;
    *(uint8_t*)0x7fff0020167d = 0x0;
    *(uint8_t*)0x7fff0020167c = 0x0;
    *(uint8_t*)0x7fff0020167b = 0x0;
    *(uint8_t*)0x7fff0020167a = 0x0;
    *(uint8_t*)0x7fff00201679 = 0x0;
    *(uint8_t*)0x7fff00201678 = 0x0;
    *(uint8_t*)0x7fff00201677 = 0x0;
    *(uint8_t*)0x7fff00201676 = 0x0;
    *(uint8_t*)0x7fff00201675 = 0x0;
    *(uint8_t*)0x7fff00201674 = 0x0;
    *(uint8_t*)0x7fff00201673 = 0x0;
    *(uint8_t*)0x7fff00201672 = 0x0;
    *(uint8_t*)0x7fff00201671 = 0x0;
    *(uint128_t*)0x7fff00201670 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020168f = 0x0;
    *(uint8_t*)0x7fff0020168e = 0x0;
    *(uint8_t*)0x7fff0020168d = 0x0;
    *(uint8_t*)0x7fff0020168c = 0x0;
    *(uint8_t*)0x7fff0020168b = 0x0;
    *(uint8_t*)0x7fff0020168a = 0x0;
    *(uint8_t*)0x7fff00201689 = 0x0;
    *(uint8_t*)0x7fff00201688 = 0x0;
    *(uint8_t*)0x7fff00201687 = 0x0;
    *(uint8_t*)0x7fff00201686 = 0x0;
    *(uint8_t*)0x7fff00201685 = 0x0;
    *(uint8_t*)0x7fff00201684 = 0x0;
    *(uint8_t*)0x7fff00201683 = 0x0;
    *(uint8_t*)0x7fff00201682 = 0x0;
    *(uint8_t*)0x7fff00201681 = 0x0;
    *(uint128_t*)0x7fff00201680 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020169f = 0x0;
    *(uint8_t*)0x7fff0020169e = 0x0;
    *(uint8_t*)0x7fff0020169d = 0x0;
    *(uint8_t*)0x7fff0020169c = 0x0;
    *(uint8_t*)0x7fff0020169b = 0x0;
    *(uint8_t*)0x7fff0020169a = 0x0;
    *(uint8_t*)0x7fff00201699 = 0x0;
    *(uint8_t*)0x7fff00201698 = 0x0;
    *(uint8_t*)0x7fff00201697 = 0x0;
    *(uint8_t*)0x7fff00201696 = 0x0;
    *(uint8_t*)0x7fff00201695 = 0x0;
    *(uint8_t*)0x7fff00201694 = 0x0;
    *(uint8_t*)0x7fff00201693 = 0x0;
    *(uint8_t*)0x7fff00201692 = 0x0;
    *(uint8_t*)0x7fff00201691 = 0x0;
    *(uint128_t*)0x7fff00201690 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002016af = 0x0;
    *(uint8_t*)0x7fff002016ae = 0x0;
    *(uint8_t*)0x7fff002016ad = 0x0;
    *(uint8_t*)0x7fff002016ac = 0x0;
    *(uint8_t*)0x7fff002016ab = 0x0;
    *(uint8_t*)0x7fff002016aa = 0x0;
    *(uint8_t*)0x7fff002016a9 = 0x0;
    *(uint8_t*)0x7fff002016a8 = 0x0;
    *(uint8_t*)0x7fff002016a7 = 0x0;
    *(uint8_t*)0x7fff002016a6 = 0x0;
    *(uint8_t*)0x7fff002016a5 = 0x0;
    *(uint8_t*)0x7fff002016a4 = 0x0;
    *(uint8_t*)0x7fff002016a3 = 0x0;
    *(uint8_t*)0x7fff002016a2 = 0x0;
    *(uint8_t*)0x7fff002016a1 = 0x0;
    *(uint128_t*)0x7fff002016a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002016bf = 0x0;
    *(uint8_t*)0x7fff002016be = 0x0;
    *(uint8_t*)0x7fff002016bd = 0x0;
    *(uint8_t*)0x7fff002016bc = 0x0;
    *(uint8_t*)0x7fff002016bb = 0x0;
    *(uint8_t*)0x7fff002016ba = 0x0;
    *(uint8_t*)0x7fff002016b9 = 0x0;
    *(uint8_t*)0x7fff002016b8 = 0x0;
    *(uint8_t*)0x7fff002016b7 = 0x0;
    *(uint8_t*)0x7fff002016b6 = 0x0;
    *(uint8_t*)0x7fff002016b5 = 0x0;
    *(uint8_t*)0x7fff002016b4 = 0x0;
    *(uint8_t*)0x7fff002016b3 = 0x0;
    *(uint8_t*)0x7fff002016b2 = 0x0;
    *(uint8_t*)0x7fff002016b1 = 0x0;
    *(uint128_t*)0x7fff002016b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002016cf = 0x0;
    *(uint8_t*)0x7fff002016ce = 0x0;
    *(uint8_t*)0x7fff002016cd = 0x0;
    *(uint8_t*)0x7fff002016cc = 0x0;
    *(uint8_t*)0x7fff002016cb = 0x0;
    *(uint8_t*)0x7fff002016ca = 0x0;
    *(uint8_t*)0x7fff002016c9 = 0x0;
    *(uint8_t*)0x7fff002016c8 = 0x0;
    *(uint8_t*)0x7fff002016c7 = 0x0;
    *(uint8_t*)0x7fff002016c6 = 0x0;
    *(uint8_t*)0x7fff002016c5 = 0x0;
    *(uint8_t*)0x7fff002016c4 = 0x0;
    *(uint8_t*)0x7fff002016c3 = 0x0;
    *(uint8_t*)0x7fff002016c2 = 0x0;
    *(uint8_t*)0x7fff002016c1 = 0x0;
    *(uint128_t*)0x7fff002016c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002016df = 0x0;
    *(uint8_t*)0x7fff002016de = 0x0;
    *(uint8_t*)0x7fff002016dd = 0x0;
    *(uint8_t*)0x7fff002016dc = 0x0;
    *(uint8_t*)0x7fff002016db = 0x0;
    *(uint8_t*)0x7fff002016da = 0x0;
    *(uint8_t*)0x7fff002016d9 = 0x0;
    *(uint8_t*)0x7fff002016d8 = 0x0;
    *(uint8_t*)0x7fff002016d7 = 0x0;
    *(uint8_t*)0x7fff002016d6 = 0x0;
    *(uint8_t*)0x7fff002016d5 = 0x0;
    *(uint8_t*)0x7fff002016d4 = 0x0;
    *(uint8_t*)0x7fff002016d3 = 0x0;
    *(uint8_t*)0x7fff002016d2 = 0x0;
    *(uint8_t*)0x7fff002016d1 = 0x0;
    *(uint128_t*)0x7fff002016d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002016ef = 0x0;
    *(uint8_t*)0x7fff002016ee = 0x0;
    *(uint8_t*)0x7fff002016ed = 0x0;
    *(uint8_t*)0x7fff002016ec = 0x0;
    *(uint8_t*)0x7fff002016eb = 0x0;
    *(uint8_t*)0x7fff002016ea = 0x0;
    *(uint8_t*)0x7fff002016e9 = 0x0;
    *(uint8_t*)0x7fff002016e8 = 0x0;
    *(uint8_t*)0x7fff002016e7 = 0x0;
    *(uint8_t*)0x7fff002016e6 = 0x0;
    *(uint8_t*)0x7fff002016e5 = 0x0;
    *(uint8_t*)0x7fff002016e4 = 0x0;
    *(uint8_t*)0x7fff002016e3 = 0x0;
    *(uint8_t*)0x7fff002016e2 = 0x0;
    *(uint8_t*)0x7fff002016e1 = 0x0;
    *(uint128_t*)0x7fff002016e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t512;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002016ff = 0x0;
    *(uint8_t*)0x7fff002016fe = 0x0;
    *(uint8_t*)0x7fff002016fd = 0x0;
    *(uint8_t*)0x7fff002016fc = 0x0;
    *(uint8_t*)0x7fff002016fb = 0x0;
    *(uint8_t*)0x7fff002016fa = 0x0;
    *(uint8_t*)0x7fff002016f9 = 0x0;
    *(uint8_t*)0x7fff002016f8 = 0x0;
    *(uint8_t*)0x7fff002016f7 = 0x0;
    *(uint8_t*)0x7fff002016f6 = 0x0;
    *(uint8_t*)0x7fff002016f5 = 0x0;
    *(uint8_t*)0x7fff002016f4 = 0x0;
    *(uint8_t*)0x7fff002016f3 = 0x0;
    *(uint8_t*)0x7fff002016f2 = 0x0;
    *(uint8_t*)0x7fff002016f1 = 0x0;
    *(uint128_t*)0x7fff002016f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020170f = 0x0;
    *(uint8_t*)0x7fff0020170e = 0x0;
    *(uint8_t*)0x7fff0020170d = 0x0;
    *(uint8_t*)0x7fff0020170c = 0x0;
    *(uint8_t*)0x7fff0020170b = 0x0;
    *(uint8_t*)0x7fff0020170a = 0x0;
    *(uint8_t*)0x7fff00201709 = 0x0;
    *(uint8_t*)0x7fff00201708 = 0x0;
    *(uint8_t*)0x7fff00201707 = 0x0;
    *(uint8_t*)0x7fff00201706 = 0x0;
    *(uint8_t*)0x7fff00201705 = 0x0;
    *(uint8_t*)0x7fff00201704 = 0x0;
    *(uint8_t*)0x7fff00201703 = 0x0;
    *(uint8_t*)0x7fff00201702 = 0x0;
    *(uint8_t*)0x7fff00201701 = 0x0;
    *(uint128_t*)0x7fff00201700 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020171f = 0x0;
    *(uint8_t*)0x7fff0020171e = 0x0;
    *(uint8_t*)0x7fff0020171d = 0x0;
    *(uint8_t*)0x7fff0020171c = 0x0;
    *(uint8_t*)0x7fff0020171b = 0x0;
    *(uint8_t*)0x7fff0020171a = 0x0;
    *(uint8_t*)0x7fff00201719 = 0x0;
    *(uint8_t*)0x7fff00201718 = 0x0;
    *(uint8_t*)0x7fff00201717 = 0x0;
    *(uint8_t*)0x7fff00201716 = 0x0;
    *(uint8_t*)0x7fff00201715 = 0x0;
    *(uint8_t*)0x7fff00201714 = 0x0;
    *(uint8_t*)0x7fff00201713 = 0x0;
    *(uint8_t*)0x7fff00201712 = 0x0;
    *(uint8_t*)0x7fff00201711 = 0x0;
    *(uint128_t*)0x7fff00201710 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020172f = 0x0;
    *(uint8_t*)0x7fff0020172e = 0x0;
    *(uint8_t*)0x7fff0020172d = 0x0;
    *(uint8_t*)0x7fff0020172c = 0x0;
    *(uint8_t*)0x7fff0020172b = 0x0;
    *(uint8_t*)0x7fff0020172a = 0x0;
    *(uint8_t*)0x7fff00201729 = 0x0;
    *(uint8_t*)0x7fff00201728 = 0x0;
    *(uint8_t*)0x7fff00201727 = 0x0;
    *(uint8_t*)0x7fff00201726 = 0x0;
    *(uint8_t*)0x7fff00201725 = 0x0;
    *(uint8_t*)0x7fff00201724 = 0x0;
    *(uint8_t*)0x7fff00201723 = 0x0;
    *(uint8_t*)0x7fff00201722 = 0x0;
    *(uint8_t*)0x7fff00201721 = 0x0;
    *(uint128_t*)0x7fff00201720 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020173f = 0x0;
    *(uint8_t*)0x7fff0020173e = 0x0;
    *(uint8_t*)0x7fff0020173d = 0x0;
    *(uint8_t*)0x7fff0020173c = 0x0;
    *(uint8_t*)0x7fff0020173b = 0x0;
    *(uint8_t*)0x7fff0020173a = 0x0;
    *(uint8_t*)0x7fff00201739 = 0x0;
    *(uint8_t*)0x7fff00201738 = 0x0;
    *(uint8_t*)0x7fff00201737 = 0x0;
    *(uint8_t*)0x7fff00201736 = 0x0;
    *(uint8_t*)0x7fff00201735 = 0x0;
    *(uint8_t*)0x7fff00201734 = 0x0;
    *(uint8_t*)0x7fff00201733 = 0x0;
    *(uint8_t*)0x7fff00201732 = 0x0;
    *(uint8_t*)0x7fff00201731 = 0x0;
    *(uint128_t*)0x7fff00201730 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020174f = 0x0;
    *(uint8_t*)0x7fff0020174e = 0x0;
    *(uint8_t*)0x7fff0020174d = 0x0;
    *(uint8_t*)0x7fff0020174c = 0x0;
    *(uint8_t*)0x7fff0020174b = 0x0;
    *(uint8_t*)0x7fff0020174a = 0x0;
    *(uint8_t*)0x7fff00201749 = 0x0;
    *(uint8_t*)0x7fff00201748 = 0x0;
    *(uint8_t*)0x7fff00201747 = 0x0;
    *(uint8_t*)0x7fff00201746 = 0x0;
    *(uint8_t*)0x7fff00201745 = 0x0;
    *(uint8_t*)0x7fff00201744 = 0x0;
    *(uint8_t*)0x7fff00201743 = 0x0;
    *(uint8_t*)0x7fff00201742 = 0x0;
    *(uint8_t*)0x7fff00201741 = 0x0;
    *(uint128_t*)0x7fff00201740 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020175f = 0x0;
    *(uint8_t*)0x7fff0020175e = 0x0;
    *(uint8_t*)0x7fff0020175d = 0x0;
    *(uint8_t*)0x7fff0020175c = 0x0;
    *(uint8_t*)0x7fff0020175b = 0x0;
    *(uint8_t*)0x7fff0020175a = 0x0;
    *(uint8_t*)0x7fff00201759 = 0x0;
    *(uint8_t*)0x7fff00201758 = 0x0;
    *(uint8_t*)0x7fff00201757 = 0x0;
    *(uint8_t*)0x7fff00201756 = 0x0;
    *(uint8_t*)0x7fff00201755 = 0x0;
    *(uint8_t*)0x7fff00201754 = 0x0;
    *(uint8_t*)0x7fff00201753 = 0x0;
    *(uint8_t*)0x7fff00201752 = 0x0;
    *(uint8_t*)0x7fff00201751 = 0x0;
    *(uint128_t*)0x7fff00201750 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020176f = 0x0;
    *(uint8_t*)0x7fff0020176e = 0x0;
    *(uint8_t*)0x7fff0020176d = 0x0;
    *(uint8_t*)0x7fff0020176c = 0x0;
    *(uint8_t*)0x7fff0020176b = 0x0;
    *(uint8_t*)0x7fff0020176a = 0x0;
    *(uint8_t*)0x7fff00201769 = 0x0;
    *(uint8_t*)0x7fff00201768 = 0x0;
    *(uint8_t*)0x7fff00201767 = 0x0;
    *(uint8_t*)0x7fff00201766 = 0x0;
    *(uint8_t*)0x7fff00201765 = 0x0;
    *(uint8_t*)0x7fff00201764 = 0x0;
    *(uint8_t*)0x7fff00201763 = 0x0;
    *(uint8_t*)0x7fff00201762 = 0x0;
    *(uint8_t*)0x7fff00201761 = 0x0;
    *(uint128_t*)0x7fff00201760 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t513;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020177f = 0x0;
    *(uint8_t*)0x7fff0020177e = 0x0;
    *(uint8_t*)0x7fff0020177d = 0x0;
    *(uint8_t*)0x7fff0020177c = 0x0;
    *(uint8_t*)0x7fff0020177b = 0x0;
    *(uint8_t*)0x7fff0020177a = 0x0;
    *(uint8_t*)0x7fff00201779 = 0x0;
    *(uint8_t*)0x7fff00201778 = 0x0;
    *(uint8_t*)0x7fff00201777 = 0x0;
    *(uint8_t*)0x7fff00201776 = 0x0;
    *(uint8_t*)0x7fff00201775 = 0x0;
    *(uint8_t*)0x7fff00201774 = 0x0;
    *(uint8_t*)0x7fff00201773 = 0x0;
    *(uint8_t*)0x7fff00201772 = 0x0;
    *(uint8_t*)0x7fff00201771 = 0x0;
    *(uint128_t*)0x7fff00201770 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020178f = 0x0;
    *(uint8_t*)0x7fff0020178e = 0x0;
    *(uint8_t*)0x7fff0020178d = 0x0;
    *(uint8_t*)0x7fff0020178c = 0x0;
    *(uint8_t*)0x7fff0020178b = 0x0;
    *(uint8_t*)0x7fff0020178a = 0x0;
    *(uint8_t*)0x7fff00201789 = 0x0;
    *(uint8_t*)0x7fff00201788 = 0x0;
    *(uint8_t*)0x7fff00201787 = 0x0;
    *(uint8_t*)0x7fff00201786 = 0x0;
    *(uint8_t*)0x7fff00201785 = 0x0;
    *(uint8_t*)0x7fff00201784 = 0x0;
    *(uint8_t*)0x7fff00201783 = 0x0;
    *(uint8_t*)0x7fff00201782 = 0x0;
    *(uint8_t*)0x7fff00201781 = 0x0;
    *(uint128_t*)0x7fff00201780 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020179f = 0x0;
    *(uint8_t*)0x7fff0020179e = 0x0;
    *(uint8_t*)0x7fff0020179d = 0x0;
    *(uint8_t*)0x7fff0020179c = 0x0;
    *(uint8_t*)0x7fff0020179b = 0x0;
    *(uint8_t*)0x7fff0020179a = 0x0;
    *(uint8_t*)0x7fff00201799 = 0x0;
    *(uint8_t*)0x7fff00201798 = 0x0;
    *(uint8_t*)0x7fff00201797 = 0x0;
    *(uint8_t*)0x7fff00201796 = 0x0;
    *(uint8_t*)0x7fff00201795 = 0x0;
    *(uint8_t*)0x7fff00201794 = 0x0;
    *(uint8_t*)0x7fff00201793 = 0x0;
    *(uint8_t*)0x7fff00201792 = 0x0;
    *(uint8_t*)0x7fff00201791 = 0x0;
    *(uint128_t*)0x7fff00201790 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002017af = 0x0;
    *(uint8_t*)0x7fff002017ae = 0x0;
    *(uint8_t*)0x7fff002017ad = 0x0;
    *(uint8_t*)0x7fff002017ac = 0x0;
    *(uint8_t*)0x7fff002017ab = 0x0;
    *(uint8_t*)0x7fff002017aa = 0x0;
    *(uint8_t*)0x7fff002017a9 = 0x0;
    *(uint8_t*)0x7fff002017a8 = 0x0;
    *(uint8_t*)0x7fff002017a7 = 0x0;
    *(uint8_t*)0x7fff002017a6 = 0x0;
    *(uint8_t*)0x7fff002017a5 = 0x0;
    *(uint8_t*)0x7fff002017a4 = 0x0;
    *(uint8_t*)0x7fff002017a3 = 0x0;
    *(uint8_t*)0x7fff002017a2 = 0x0;
    *(uint8_t*)0x7fff002017a1 = 0x0;
    *(uint128_t*)0x7fff002017a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002017bf = 0x0;
    *(uint8_t*)0x7fff002017be = 0x0;
    *(uint8_t*)0x7fff002017bd = 0x0;
    *(uint8_t*)0x7fff002017bc = 0x0;
    *(uint8_t*)0x7fff002017bb = 0x0;
    *(uint8_t*)0x7fff002017ba = 0x0;
    *(uint8_t*)0x7fff002017b9 = 0x0;
    *(uint8_t*)0x7fff002017b8 = 0x0;
    *(uint8_t*)0x7fff002017b7 = 0x0;
    *(uint8_t*)0x7fff002017b6 = 0x0;
    *(uint8_t*)0x7fff002017b5 = 0x0;
    *(uint8_t*)0x7fff002017b4 = 0x0;
    *(uint8_t*)0x7fff002017b3 = 0x0;
    *(uint8_t*)0x7fff002017b2 = 0x0;
    *(uint8_t*)0x7fff002017b1 = 0x0;
    *(uint128_t*)0x7fff002017b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002017cf = 0x0;
    *(uint8_t*)0x7fff002017ce = 0x0;
    *(uint8_t*)0x7fff002017cd = 0x0;
    *(uint8_t*)0x7fff002017cc = 0x0;
    *(uint8_t*)0x7fff002017cb = 0x0;
    *(uint8_t*)0x7fff002017ca = 0x0;
    *(uint8_t*)0x7fff002017c9 = 0x0;
    *(uint8_t*)0x7fff002017c8 = 0x0;
    *(uint8_t*)0x7fff002017c7 = 0x0;
    *(uint8_t*)0x7fff002017c6 = 0x0;
    *(uint8_t*)0x7fff002017c5 = 0x0;
    *(uint8_t*)0x7fff002017c4 = 0x0;
    *(uint8_t*)0x7fff002017c3 = 0x0;
    *(uint8_t*)0x7fff002017c2 = 0x0;
    *(uint8_t*)0x7fff002017c1 = 0x0;
    *(uint128_t*)0x7fff002017c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002017df = 0x0;
    *(uint8_t*)0x7fff002017de = 0x0;
    *(uint8_t*)0x7fff002017dd = 0x0;
    *(uint8_t*)0x7fff002017dc = 0x0;
    *(uint8_t*)0x7fff002017db = 0x0;
    *(uint8_t*)0x7fff002017da = 0x0;
    *(uint8_t*)0x7fff002017d9 = 0x0;
    *(uint8_t*)0x7fff002017d8 = 0x0;
    *(uint8_t*)0x7fff002017d7 = 0x0;
    *(uint8_t*)0x7fff002017d6 = 0x0;
    *(uint8_t*)0x7fff002017d5 = 0x0;
    *(uint8_t*)0x7fff002017d4 = 0x0;
    *(uint8_t*)0x7fff002017d3 = 0x0;
    *(uint8_t*)0x7fff002017d2 = 0x0;
    *(uint8_t*)0x7fff002017d1 = 0x0;
    *(uint128_t*)0x7fff002017d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002017ef = 0x0;
    *(uint8_t*)0x7fff002017ee = 0x0;
    *(uint8_t*)0x7fff002017ed = 0x0;
    *(uint8_t*)0x7fff002017ec = 0x0;
    *(uint8_t*)0x7fff002017eb = 0x0;
    *(uint8_t*)0x7fff002017ea = 0x0;
    *(uint8_t*)0x7fff002017e9 = 0x0;
    *(uint8_t*)0x7fff002017e8 = 0x0;
    *(uint8_t*)0x7fff002017e7 = 0x0;
    *(uint8_t*)0x7fff002017e6 = 0x0;
    *(uint8_t*)0x7fff002017e5 = 0x0;
    *(uint8_t*)0x7fff002017e4 = 0x0;
    *(uint8_t*)0x7fff002017e3 = 0x0;
    *(uint8_t*)0x7fff002017e2 = 0x0;
    *(uint8_t*)0x7fff002017e1 = 0x0;
    *(uint128_t*)0x7fff002017e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t514;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002017ff = 0x0;
    *(uint8_t*)0x7fff002017fe = 0x0;
    *(uint8_t*)0x7fff002017fd = 0x0;
    *(uint8_t*)0x7fff002017fc = 0x0;
    *(uint8_t*)0x7fff002017fb = 0x0;
    *(uint8_t*)0x7fff002017fa = 0x0;
    *(uint8_t*)0x7fff002017f9 = 0x0;
    *(uint8_t*)0x7fff002017f8 = 0x0;
    *(uint8_t*)0x7fff002017f7 = 0x0;
    *(uint8_t*)0x7fff002017f6 = 0x0;
    *(uint8_t*)0x7fff002017f5 = 0x0;
    *(uint8_t*)0x7fff002017f4 = 0x0;
    *(uint8_t*)0x7fff002017f3 = 0x0;
    *(uint8_t*)0x7fff002017f2 = 0x0;
    *(uint8_t*)0x7fff002017f1 = 0x0;
    *(uint128_t*)0x7fff002017f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020180f = 0x0;
    *(uint8_t*)0x7fff0020180e = 0x0;
    *(uint8_t*)0x7fff0020180d = 0x0;
    *(uint8_t*)0x7fff0020180c = 0x0;
    *(uint8_t*)0x7fff0020180b = 0x0;
    *(uint8_t*)0x7fff0020180a = 0x0;
    *(uint8_t*)0x7fff00201809 = 0x0;
    *(uint8_t*)0x7fff00201808 = 0x0;
    *(uint8_t*)0x7fff00201807 = 0x0;
    *(uint8_t*)0x7fff00201806 = 0x0;
    *(uint8_t*)0x7fff00201805 = 0x0;
    *(uint8_t*)0x7fff00201804 = 0x0;
    *(uint8_t*)0x7fff00201803 = 0x0;
    *(uint8_t*)0x7fff00201802 = 0x0;
    *(uint8_t*)0x7fff00201801 = 0x0;
    *(uint128_t*)0x7fff00201800 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020181f = 0x0;
    *(uint8_t*)0x7fff0020181e = 0x0;
    *(uint8_t*)0x7fff0020181d = 0x0;
    *(uint8_t*)0x7fff0020181c = 0x0;
    *(uint8_t*)0x7fff0020181b = 0x0;
    *(uint8_t*)0x7fff0020181a = 0x0;
    *(uint8_t*)0x7fff00201819 = 0x0;
    *(uint8_t*)0x7fff00201818 = 0x0;
    *(uint8_t*)0x7fff00201817 = 0x0;
    *(uint8_t*)0x7fff00201816 = 0x0;
    *(uint8_t*)0x7fff00201815 = 0x0;
    *(uint8_t*)0x7fff00201814 = 0x0;
    *(uint8_t*)0x7fff00201813 = 0x0;
    *(uint8_t*)0x7fff00201812 = 0x0;
    *(uint8_t*)0x7fff00201811 = 0x0;
    *(uint128_t*)0x7fff00201810 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020182f = 0x0;
    *(uint8_t*)0x7fff0020182e = 0x0;
    *(uint8_t*)0x7fff0020182d = 0x0;
    *(uint8_t*)0x7fff0020182c = 0x0;
    *(uint8_t*)0x7fff0020182b = 0x0;
    *(uint8_t*)0x7fff0020182a = 0x0;
    *(uint8_t*)0x7fff00201829 = 0x0;
    *(uint8_t*)0x7fff00201828 = 0x0;
    *(uint8_t*)0x7fff00201827 = 0x0;
    *(uint8_t*)0x7fff00201826 = 0x0;
    *(uint8_t*)0x7fff00201825 = 0x0;
    *(uint8_t*)0x7fff00201824 = 0x0;
    *(uint8_t*)0x7fff00201823 = 0x0;
    *(uint8_t*)0x7fff00201822 = 0x0;
    *(uint8_t*)0x7fff00201821 = 0x0;
    *(uint128_t*)0x7fff00201820 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020183f = 0x0;
    *(uint8_t*)0x7fff0020183e = 0x0;
    *(uint8_t*)0x7fff0020183d = 0x0;
    *(uint8_t*)0x7fff0020183c = 0x0;
    *(uint8_t*)0x7fff0020183b = 0x0;
    *(uint8_t*)0x7fff0020183a = 0x0;
    *(uint8_t*)0x7fff00201839 = 0x0;
    *(uint8_t*)0x7fff00201838 = 0x0;
    *(uint8_t*)0x7fff00201837 = 0x0;
    *(uint8_t*)0x7fff00201836 = 0x0;
    *(uint8_t*)0x7fff00201835 = 0x0;
    *(uint8_t*)0x7fff00201834 = 0x0;
    *(uint8_t*)0x7fff00201833 = 0x0;
    *(uint8_t*)0x7fff00201832 = 0x0;
    *(uint8_t*)0x7fff00201831 = 0x0;
    *(uint128_t*)0x7fff00201830 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020184f = 0x0;
    *(uint8_t*)0x7fff0020184e = 0x0;
    *(uint8_t*)0x7fff0020184d = 0x0;
    *(uint8_t*)0x7fff0020184c = 0x0;
    *(uint8_t*)0x7fff0020184b = 0x0;
    *(uint8_t*)0x7fff0020184a = 0x0;
    *(uint8_t*)0x7fff00201849 = 0x0;
    *(uint8_t*)0x7fff00201848 = 0x0;
    *(uint8_t*)0x7fff00201847 = 0x0;
    *(uint8_t*)0x7fff00201846 = 0x0;
    *(uint8_t*)0x7fff00201845 = 0x0;
    *(uint8_t*)0x7fff00201844 = 0x0;
    *(uint8_t*)0x7fff00201843 = 0x0;
    *(uint8_t*)0x7fff00201842 = 0x0;
    *(uint8_t*)0x7fff00201841 = 0x0;
    *(uint128_t*)0x7fff00201840 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020185f = 0x0;
    *(uint8_t*)0x7fff0020185e = 0x0;
    *(uint8_t*)0x7fff0020185d = 0x0;
    *(uint8_t*)0x7fff0020185c = 0x0;
    *(uint8_t*)0x7fff0020185b = 0x0;
    *(uint8_t*)0x7fff0020185a = 0x0;
    *(uint8_t*)0x7fff00201859 = 0x0;
    *(uint8_t*)0x7fff00201858 = 0x0;
    *(uint8_t*)0x7fff00201857 = 0x0;
    *(uint8_t*)0x7fff00201856 = 0x0;
    *(uint8_t*)0x7fff00201855 = 0x0;
    *(uint8_t*)0x7fff00201854 = 0x0;
    *(uint8_t*)0x7fff00201853 = 0x0;
    *(uint8_t*)0x7fff00201852 = 0x0;
    *(uint8_t*)0x7fff00201851 = 0x0;
    *(uint128_t*)0x7fff00201850 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020186f = 0x0;
    *(uint8_t*)0x7fff0020186e = 0x0;
    *(uint8_t*)0x7fff0020186d = 0x0;
    *(uint8_t*)0x7fff0020186c = 0x0;
    *(uint8_t*)0x7fff0020186b = 0x0;
    *(uint8_t*)0x7fff0020186a = 0x0;
    *(uint8_t*)0x7fff00201869 = 0x0;
    *(uint8_t*)0x7fff00201868 = 0x0;
    *(uint8_t*)0x7fff00201867 = 0x0;
    *(uint8_t*)0x7fff00201866 = 0x0;
    *(uint8_t*)0x7fff00201865 = 0x0;
    *(uint8_t*)0x7fff00201864 = 0x0;
    *(uint8_t*)0x7fff00201863 = 0x0;
    *(uint8_t*)0x7fff00201862 = 0x0;
    *(uint8_t*)0x7fff00201861 = 0x0;
    *(uint128_t*)0x7fff00201860 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t515;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020187f = 0x0;
    *(uint8_t*)0x7fff0020187e = 0x0;
    *(uint8_t*)0x7fff0020187d = 0x0;
    *(uint8_t*)0x7fff0020187c = 0x0;
    *(uint8_t*)0x7fff0020187b = 0x0;
    *(uint8_t*)0x7fff0020187a = 0x0;
    *(uint8_t*)0x7fff00201879 = 0x0;
    *(uint8_t*)0x7fff00201878 = 0x0;
    *(uint8_t*)0x7fff00201877 = 0x0;
    *(uint8_t*)0x7fff00201876 = 0x0;
    *(uint8_t*)0x7fff00201875 = 0x0;
    *(uint8_t*)0x7fff00201874 = 0x0;
    *(uint8_t*)0x7fff00201873 = 0x0;
    *(uint8_t*)0x7fff00201872 = 0x0;
    *(uint8_t*)0x7fff00201871 = 0x0;
    *(uint128_t*)0x7fff00201870 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020188f = 0x0;
    *(uint8_t*)0x7fff0020188e = 0x0;
    *(uint8_t*)0x7fff0020188d = 0x0;
    *(uint8_t*)0x7fff0020188c = 0x0;
    *(uint8_t*)0x7fff0020188b = 0x0;
    *(uint8_t*)0x7fff0020188a = 0x0;
    *(uint8_t*)0x7fff00201889 = 0x0;
    *(uint8_t*)0x7fff00201888 = 0x0;
    *(uint8_t*)0x7fff00201887 = 0x0;
    *(uint8_t*)0x7fff00201886 = 0x0;
    *(uint8_t*)0x7fff00201885 = 0x0;
    *(uint8_t*)0x7fff00201884 = 0x0;
    *(uint8_t*)0x7fff00201883 = 0x0;
    *(uint8_t*)0x7fff00201882 = 0x0;
    *(uint8_t*)0x7fff00201881 = 0x0;
    *(uint128_t*)0x7fff00201880 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020189f = 0x0;
    *(uint8_t*)0x7fff0020189e = 0x0;
    *(uint8_t*)0x7fff0020189d = 0x0;
    *(uint8_t*)0x7fff0020189c = 0x0;
    *(uint8_t*)0x7fff0020189b = 0x0;
    *(uint8_t*)0x7fff0020189a = 0x0;
    *(uint8_t*)0x7fff00201899 = 0x0;
    *(uint8_t*)0x7fff00201898 = 0x0;
    *(uint8_t*)0x7fff00201897 = 0x0;
    *(uint8_t*)0x7fff00201896 = 0x0;
    *(uint8_t*)0x7fff00201895 = 0x0;
    *(uint8_t*)0x7fff00201894 = 0x0;
    *(uint8_t*)0x7fff00201893 = 0x0;
    *(uint8_t*)0x7fff00201892 = 0x0;
    *(uint8_t*)0x7fff00201891 = 0x0;
    *(uint128_t*)0x7fff00201890 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002018af = 0x0;
    *(uint8_t*)0x7fff002018ae = 0x0;
    *(uint8_t*)0x7fff002018ad = 0x0;
    *(uint8_t*)0x7fff002018ac = 0x0;
    *(uint8_t*)0x7fff002018ab = 0x0;
    *(uint8_t*)0x7fff002018aa = 0x0;
    *(uint8_t*)0x7fff002018a9 = 0x0;
    *(uint8_t*)0x7fff002018a8 = 0x0;
    *(uint8_t*)0x7fff002018a7 = 0x0;
    *(uint8_t*)0x7fff002018a6 = 0x0;
    *(uint8_t*)0x7fff002018a5 = 0x0;
    *(uint8_t*)0x7fff002018a4 = 0x0;
    *(uint8_t*)0x7fff002018a3 = 0x0;
    *(uint8_t*)0x7fff002018a2 = 0x0;
    *(uint8_t*)0x7fff002018a1 = 0x0;
    *(uint128_t*)0x7fff002018a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002018bf = 0x0;
    *(uint8_t*)0x7fff002018be = 0x0;
    *(uint8_t*)0x7fff002018bd = 0x0;
    *(uint8_t*)0x7fff002018bc = 0x0;
    *(uint8_t*)0x7fff002018bb = 0x0;
    *(uint8_t*)0x7fff002018ba = 0x0;
    *(uint8_t*)0x7fff002018b9 = 0x0;
    *(uint8_t*)0x7fff002018b8 = 0x0;
    *(uint8_t*)0x7fff002018b7 = 0x0;
    *(uint8_t*)0x7fff002018b6 = 0x0;
    *(uint8_t*)0x7fff002018b5 = 0x0;
    *(uint8_t*)0x7fff002018b4 = 0x0;
    *(uint8_t*)0x7fff002018b3 = 0x0;
    *(uint8_t*)0x7fff002018b2 = 0x0;
    *(uint8_t*)0x7fff002018b1 = 0x0;
    *(uint128_t*)0x7fff002018b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002018cf = 0x0;
    *(uint8_t*)0x7fff002018ce = 0x0;
    *(uint8_t*)0x7fff002018cd = 0x0;
    *(uint8_t*)0x7fff002018cc = 0x0;
    *(uint8_t*)0x7fff002018cb = 0x0;
    *(uint8_t*)0x7fff002018ca = 0x0;
    *(uint8_t*)0x7fff002018c9 = 0x0;
    *(uint8_t*)0x7fff002018c8 = 0x0;
    *(uint8_t*)0x7fff002018c7 = 0x0;
    *(uint8_t*)0x7fff002018c6 = 0x0;
    *(uint8_t*)0x7fff002018c5 = 0x0;
    *(uint8_t*)0x7fff002018c4 = 0x0;
    *(uint8_t*)0x7fff002018c3 = 0x0;
    *(uint8_t*)0x7fff002018c2 = 0x0;
    *(uint8_t*)0x7fff002018c1 = 0x0;
    *(uint128_t*)0x7fff002018c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002018df = 0x0;
    *(uint8_t*)0x7fff002018de = 0x0;
    *(uint8_t*)0x7fff002018dd = 0x0;
    *(uint8_t*)0x7fff002018dc = 0x0;
    *(uint8_t*)0x7fff002018db = 0x0;
    *(uint8_t*)0x7fff002018da = 0x0;
    *(uint8_t*)0x7fff002018d9 = 0x0;
    *(uint8_t*)0x7fff002018d8 = 0x0;
    *(uint8_t*)0x7fff002018d7 = 0x0;
    *(uint8_t*)0x7fff002018d6 = 0x0;
    *(uint8_t*)0x7fff002018d5 = 0x0;
    *(uint8_t*)0x7fff002018d4 = 0x0;
    *(uint8_t*)0x7fff002018d3 = 0x0;
    *(uint8_t*)0x7fff002018d2 = 0x0;
    *(uint8_t*)0x7fff002018d1 = 0x0;
    *(uint128_t*)0x7fff002018d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002018ef = 0x0;
    *(uint8_t*)0x7fff002018ee = 0x0;
    *(uint8_t*)0x7fff002018ed = 0x0;
    *(uint8_t*)0x7fff002018ec = 0x0;
    *(uint8_t*)0x7fff002018eb = 0x0;
    *(uint8_t*)0x7fff002018ea = 0x0;
    *(uint8_t*)0x7fff002018e9 = 0x0;
    *(uint8_t*)0x7fff002018e8 = 0x0;
    *(uint8_t*)0x7fff002018e7 = 0x0;
    *(uint8_t*)0x7fff002018e6 = 0x0;
    *(uint8_t*)0x7fff002018e5 = 0x0;
    *(uint8_t*)0x7fff002018e4 = 0x0;
    *(uint8_t*)0x7fff002018e3 = 0x0;
    *(uint8_t*)0x7fff002018e2 = 0x0;
    *(uint8_t*)0x7fff002018e1 = 0x0;
    *(uint128_t*)0x7fff002018e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t516;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002018ff = 0x0;
    *(uint8_t*)0x7fff002018fe = 0x0;
    *(uint8_t*)0x7fff002018fd = 0x0;
    *(uint8_t*)0x7fff002018fc = 0x0;
    *(uint8_t*)0x7fff002018fb = 0x0;
    *(uint8_t*)0x7fff002018fa = 0x0;
    *(uint8_t*)0x7fff002018f9 = 0x0;
    *(uint8_t*)0x7fff002018f8 = 0x0;
    *(uint8_t*)0x7fff002018f7 = 0x0;
    *(uint8_t*)0x7fff002018f6 = 0x0;
    *(uint8_t*)0x7fff002018f5 = 0x0;
    *(uint8_t*)0x7fff002018f4 = 0x0;
    *(uint8_t*)0x7fff002018f3 = 0x0;
    *(uint8_t*)0x7fff002018f2 = 0x0;
    *(uint8_t*)0x7fff002018f1 = 0x0;
    *(uint128_t*)0x7fff002018f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020190f = 0x0;
    *(uint8_t*)0x7fff0020190e = 0x0;
    *(uint8_t*)0x7fff0020190d = 0x0;
    *(uint8_t*)0x7fff0020190c = 0x0;
    *(uint8_t*)0x7fff0020190b = 0x0;
    *(uint8_t*)0x7fff0020190a = 0x0;
    *(uint8_t*)0x7fff00201909 = 0x0;
    *(uint8_t*)0x7fff00201908 = 0x0;
    *(uint8_t*)0x7fff00201907 = 0x0;
    *(uint8_t*)0x7fff00201906 = 0x0;
    *(uint8_t*)0x7fff00201905 = 0x0;
    *(uint8_t*)0x7fff00201904 = 0x0;
    *(uint8_t*)0x7fff00201903 = 0x0;
    *(uint8_t*)0x7fff00201902 = 0x0;
    *(uint8_t*)0x7fff00201901 = 0x0;
    *(uint128_t*)0x7fff00201900 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020191f = 0x0;
    *(uint8_t*)0x7fff0020191e = 0x0;
    *(uint8_t*)0x7fff0020191d = 0x0;
    *(uint8_t*)0x7fff0020191c = 0x0;
    *(uint8_t*)0x7fff0020191b = 0x0;
    *(uint8_t*)0x7fff0020191a = 0x0;
    *(uint8_t*)0x7fff00201919 = 0x0;
    *(uint8_t*)0x7fff00201918 = 0x0;
    *(uint8_t*)0x7fff00201917 = 0x0;
    *(uint8_t*)0x7fff00201916 = 0x0;
    *(uint8_t*)0x7fff00201915 = 0x0;
    *(uint8_t*)0x7fff00201914 = 0x0;
    *(uint8_t*)0x7fff00201913 = 0x0;
    *(uint8_t*)0x7fff00201912 = 0x0;
    *(uint8_t*)0x7fff00201911 = 0x0;
    *(uint128_t*)0x7fff00201910 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020192f = 0x0;
    *(uint8_t*)0x7fff0020192e = 0x0;
    *(uint8_t*)0x7fff0020192d = 0x0;
    *(uint8_t*)0x7fff0020192c = 0x0;
    *(uint8_t*)0x7fff0020192b = 0x0;
    *(uint8_t*)0x7fff0020192a = 0x0;
    *(uint8_t*)0x7fff00201929 = 0x0;
    *(uint8_t*)0x7fff00201928 = 0x0;
    *(uint8_t*)0x7fff00201927 = 0x0;
    *(uint8_t*)0x7fff00201926 = 0x0;
    *(uint8_t*)0x7fff00201925 = 0x0;
    *(uint8_t*)0x7fff00201924 = 0x0;
    *(uint8_t*)0x7fff00201923 = 0x0;
    *(uint8_t*)0x7fff00201922 = 0x0;
    *(uint8_t*)0x7fff00201921 = 0x0;
    *(uint128_t*)0x7fff00201920 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020193f = 0x0;
    *(uint8_t*)0x7fff0020193e = 0x0;
    *(uint8_t*)0x7fff0020193d = 0x0;
    *(uint8_t*)0x7fff0020193c = 0x0;
    *(uint8_t*)0x7fff0020193b = 0x0;
    *(uint8_t*)0x7fff0020193a = 0x0;
    *(uint8_t*)0x7fff00201939 = 0x0;
    *(uint8_t*)0x7fff00201938 = 0x0;
    *(uint8_t*)0x7fff00201937 = 0x0;
    *(uint8_t*)0x7fff00201936 = 0x0;
    *(uint8_t*)0x7fff00201935 = 0x0;
    *(uint8_t*)0x7fff00201934 = 0x0;
    *(uint8_t*)0x7fff00201933 = 0x0;
    *(uint8_t*)0x7fff00201932 = 0x0;
    *(uint8_t*)0x7fff00201931 = 0x0;
    *(uint128_t*)0x7fff00201930 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020194f = 0x0;
    *(uint8_t*)0x7fff0020194e = 0x0;
    *(uint8_t*)0x7fff0020194d = 0x0;
    *(uint8_t*)0x7fff0020194c = 0x0;
    *(uint8_t*)0x7fff0020194b = 0x0;
    *(uint8_t*)0x7fff0020194a = 0x0;
    *(uint8_t*)0x7fff00201949 = 0x0;
    *(uint8_t*)0x7fff00201948 = 0x0;
    *(uint8_t*)0x7fff00201947 = 0x0;
    *(uint8_t*)0x7fff00201946 = 0x0;
    *(uint8_t*)0x7fff00201945 = 0x0;
    *(uint8_t*)0x7fff00201944 = 0x0;
    *(uint8_t*)0x7fff00201943 = 0x0;
    *(uint8_t*)0x7fff00201942 = 0x0;
    *(uint8_t*)0x7fff00201941 = 0x0;
    *(uint128_t*)0x7fff00201940 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020195f = 0x0;
    *(uint8_t*)0x7fff0020195e = 0x0;
    *(uint8_t*)0x7fff0020195d = 0x0;
    *(uint8_t*)0x7fff0020195c = 0x0;
    *(uint8_t*)0x7fff0020195b = 0x0;
    *(uint8_t*)0x7fff0020195a = 0x0;
    *(uint8_t*)0x7fff00201959 = 0x0;
    *(uint8_t*)0x7fff00201958 = 0x0;
    *(uint8_t*)0x7fff00201957 = 0x0;
    *(uint8_t*)0x7fff00201956 = 0x0;
    *(uint8_t*)0x7fff00201955 = 0x0;
    *(uint8_t*)0x7fff00201954 = 0x0;
    *(uint8_t*)0x7fff00201953 = 0x0;
    *(uint8_t*)0x7fff00201952 = 0x0;
    *(uint8_t*)0x7fff00201951 = 0x0;
    *(uint128_t*)0x7fff00201950 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020196f = 0x0;
    *(uint8_t*)0x7fff0020196e = 0x0;
    *(uint8_t*)0x7fff0020196d = 0x0;
    *(uint8_t*)0x7fff0020196c = 0x0;
    *(uint8_t*)0x7fff0020196b = 0x0;
    *(uint8_t*)0x7fff0020196a = 0x0;
    *(uint8_t*)0x7fff00201969 = 0x0;
    *(uint8_t*)0x7fff00201968 = 0x0;
    *(uint8_t*)0x7fff00201967 = 0x0;
    *(uint8_t*)0x7fff00201966 = 0x0;
    *(uint8_t*)0x7fff00201965 = 0x0;
    *(uint8_t*)0x7fff00201964 = 0x0;
    *(uint8_t*)0x7fff00201963 = 0x0;
    *(uint8_t*)0x7fff00201962 = 0x0;
    *(uint8_t*)0x7fff00201961 = 0x0;
    *(uint128_t*)0x7fff00201960 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t1166;
```
