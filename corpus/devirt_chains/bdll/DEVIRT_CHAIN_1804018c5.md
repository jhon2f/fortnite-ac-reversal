# Devirtualized pseudocode — chain bdll_1804018c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804018c5` |
| seed | `0x1ae993ca263133e7` |
| insns_emulated | `4000` |
| expected_insns | `1055` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efaab0d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2068 |
| raw mem_writes | 6014 |
| stmts after lifting | 4836 |
| constant-only writes before fold | 2425 |
| constant-only writes after fold  | 2425 |
| byte-stores coalesced | 274 |
| stmts killed by DCE | 1857 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.24 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x4
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efaab0f
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2909 ^ v2907)
    t3 = (v2911 * v2907)
    t4 = (v2922 >> 0x3c)
    t5 = (v2931 >> 0x20)
    t6 = (v2933 >> (zext<64>(extract<7:0>(v2924)) & 0x3f))
    t7 = (v2940 ^ v2918)
    t8 = (v2947 * v2907)
    t9 = (v2960 ^ v2958)
   t10 = (v2962 * v2958)
   t11 = (v2973 >> 0x3c)
   t12 = (v2982 >> 0x20)
   t13 = (v2984 >> (zext<64>(extract<7:0>(v2975)) & 0x3f))
   t14 = (v2991 ^ v2969)
   t15 = (v2998 * v2958)
   t16 = (v3005 ^ v2954)
   t17 = (v3016 ^ v3009)
   t18 = (v3027 ^ v3025)
   t19 = (v3029 * v3025)
   t20 = (v3040 >> 0x3c)
   t21 = (v3049 >> 0x20)
   t22 = (v3051 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t23 = (v3058 ^ v3036)
   t24 = (v3065 * v3025)
   t25 = (v3072 ^ v2954)
   t26 = (v3094 ^ v3076)
   t27 = concat(extract<63:8>(v2247), 0x1)
   t28 = (v3096 | v3018)
   t29 = concat(0x0, ((v3128 == 1) ? 0x1 : 0x0))
   t30 = (v3134 ^ v3132)
   t31 = (v3136 * v3132)
   t32 = (v3147 >> 0x3c)
   t33 = (v3156 >> 0x20)
   t34 = (v3158 >> (zext<64>(extract<7:0>(v3149)) & 0x3f))
   t35 = (v3165 ^ v3143)
   t36 = (v3172 * v3132)
   t37 = (v3179 ^ v2954)
   t38 = concat(0x0, ((v3198 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3204)
   t40 = (v3249 - v3234)
   t41 = (v3227 + v3251)
   t42 = (v3267 + v3259)
   t43 = (v3277 * v3212)
   t44 = (v3279 + v2234)
   t45 = (v3466 - v3234)
   t46 = (v3476 - v3462)
   t47 = (v3462 + v3234)
   t48 = (v3515 + v3251)
   t49 = (v3522 - v3532)
   t50 = (v3547 + v3539)
   t51 = (v3468 - v3532)
   t52 = (v3561 - v3557)
   t53 = (v3577 + v3569)
   t54 = (v3532 + v3234)
   t55 = (v3587 + v3557)
   t56 = (v3595 + v3603)
   t57 = (v3849 & v3847)
   t58 = (0x8 + v2889)
   t59 = (v3858 & v3847)
   t60 = (v3867 >> 0x23)
   t61 = zext<?>(v3884)
   t62 = (v3885 << 0x23)
   t63 = (v3893 | v3860)
   t64 = zext<?>(v3911)
   t65 = zext<?>(v3914)
   t66 = zext<?>(v3922)
   t67 = zext<?>(v3927)
   t68 = (v3937 >> 0x1e)
   t69 = zext<?>(v3946)
   t70 = zext<?>(v3949)
   t71 = zext<?>(v3965)
   t72 = (v3966 << 0x1e)
   t73 = (v3928 | v3976)
   t74 = zext<?>(v3990)
   t75 = (v3998 >> 0x3c)
   t76 = concat(extract<63:8>(v4000), (extract<7:0>(v4000) + zext<?>(v4009)))
   t77 = (v4027 & v3983)
   t78 = zext<?>(v4037)
   t79 = (v4038 << 0x3c)
   t80 = (v4029 - v3900)
   t81 = (v4047 + v4040)
   t82 = zext<?>(v4069)
   t83 = (v4088 >> 0x1f)
   t84 = concat(0x0, ((v4106 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4114)
   t86 = (v4123 << 0x1f)
   t87 = (v4070 | v4125)
   t88 = (v3909 >> 0x3e)
   t89 = concat(extract<63:8>(v4115), ((v4151 == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((v4106 == 1) ? 0x1 : 0x0) & ((v4151 == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, ((((v4106 == 1) ? 0x1 : 0x0) & ((v4151 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4139)))
   t92 = (v4170 & v4132)
   t93 = zext<?>(v4180)
   t94 = (v4181 << 0x3e)
   t95 = (v4172 - v3900)
   t96 = (v4190 + v4183)
   t97 = (v4198 - v4065)
   t98 = (v4216 + v4065)
   t99 = (v3900 + v4451)
  t100 = -(v4451)
  t101 = (v4708 ^ v4706)
  t102 = (v4710 * v4706)
  t103 = (v4721 >> 0x3c)
  t104 = (v4730 >> 0x20)
  t105 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
  t106 = (v4739 ^ v4717)
  t107 = (v4746 * v4706)
  t108 = (v4793 ^ v2954)
  t109 = (v4988 + v4804)
  t110 = (v4990 * v3205)
  t111 = (v5015 - v4998)
  t112 = (v5038 + v4998)
  t113 = (v5226 - v5233)
  t114 = (v5249 + v5241)
  t115 = (v5267 ^ v5263)
  t116 = (v5269 * v5263)
  t117 = (v5280 >> 0x3c)
  t118 = (v5289 >> 0x20)
  t119 = (v5291 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
  t120 = (v5298 ^ v5276)
  t121 = (v5313 * v5263)
  t122 = (v5326 ^ v5324)
  t123 = (v5330 * v5324)
  t124 = (v5341 >> 0x3c)
  t125 = (v5350 >> 0x20)
  t126 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
  t127 = (v5359 ^ v5337)
  t128 = (v5366 * v5324)
  t129 = (v5386 - v5305)
  t130 = (v5373 ^ v5320)
  t131 = (v5422 ^ v5415)
  t132 = concat(0x0, ((v5436 == 0) ? 0x1 : 0x0))
  t133 = (v5453 ^ v5451)
  t134 = (v5455 * v5451)
  t135 = (v5466 >> 0x3c)
  t136 = (v5475 >> 0x20)
  t137 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
  t138 = (v5484 ^ v5462)
  t139 = (v5502 * v5451)
  t140 = (v5509 ^ v5320)
  t141 = (v5520 ^ v5513)
  t142 = concat(0x0, ((v5534 == 0) ? 0x1 : 0x0))
  t143 = (v5529 | v5431)
  t144 = concat(0x0, ((v5554 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((v5554 == 1) ? 0x1 : 0x0) & 0x1))
  t146 = (v5567 ^ v5565)
  t147 = (v5569 * v5565)
  t148 = (v5580 >> 0x3c)
  t149 = (v5589 >> 0x20)
  t150 = (v5591 >> (zext<64>(extract<7:0>(v5582)) & 0x3f))
  t151 = (v5598 ^ v5576)
  t152 = (v5605 * v5565)
  t153 = (v5612 ^ v5320)
  t154 = concat(0x0, ((v5638 == 0) ? 0x1 : 0x0))
  t155 = concat(0x0, ((v5638 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5658)
  t157 = zext<?>(v5661)
  t158 = (v5684 ^ v5682)
  t159 = (v5686 * v5682)
  t160 = (v5697 >> 0x3c)
  t161 = (v5706 >> 0x20)
  t162 = (v5708 >> (zext<64>(extract<7:0>(v5699)) & 0x3f))
  t163 = (v5715 ^ v5693)
  t164 = (v5722 * v5682)
  t165 = (v5729 ^ v5320)
  t166 = (v5751 - v5305)
  t167 = (v5753 - v5413)
  t168 = (v5780 + v5772)
  t169 = (v5782 * v5669)
  t170 = (v5413 + v5894)
  t171 = (v5924 + v5305)
  t172 = (v5934 - v5926)
  t173 = (v6242 - v5305)
  t174 = (v6249 - v5413)
  t175 = (v6257 - v5894)
  t176 = (v6281 + v6273)
  t177 = (v5926 + v3302)
  t178 = (v6307 + v6299)
  t179 = (v6355 - v6362)
  t180 = (v6372 + v6364)
  t181 = (v6406 + v6362)
  t182 = (v6418 - v6410)
  t183 = (v6434 - v6410)
  t184 = (v6436 - v6430)
  t185 = (v6444 * v6452)
  t186 = (v6462 - v6410)
  t187 = (v6469 - v6430)
  t188 = (v6477 - v6458)
  t189 = (v6493 + v6485)
  t190 = (v6430 + v6410)
  t191 = (v6503 + v6458)
  t192 = (v6547 | v6540)
  t193 = (v6556 | v6549)
  t194 = -(v6565)
  t195 = (v6577 * v6569)
  t196 = (v6584 + v6565)
  t197 = (v6652 - v6646)
  t198 = (v6611 - v6646)
  t199 = (v6660 * v6452)
  t200 = (v6676 + v6684)
  t201 = (v6668 - v6684)
  t202 = (v6738 ^ v6755)
  t203 = (v6766 - v6757)
  t204 = (v6778 | v6452)
  t205 = (v6838 ^ v6755)
  t206 = (v6768 * v6869)
  t207 = (v6887 + v6757)
  t208 = (v6757 - v6846)
  t209 = (v6907 + v6846)
  t210 = (v6919 - v6911)
  t211 = (v6935 - v6911)
  t212 = (v6937 - v6931)
  t213 = (v6921 - v6931)
  t214 = (v6931 + v6911)
  t215 = (v6945 * v6452)
  t216 = (v6953 - v6969)
  t217 = (v6961 + v6969)
  t218 = (v7268 * v7276)
  t219 = (v7294 * v7276)
  t220 = concat(extract<63:8>(v7372), 0x1)
  t221 = (v7762 * v7276)
  t222 = (v7863 | v6973)
  t223 = (v7935 - v7933)
  t224 = (v7945 + v7937)
  t225 = (v7933 + v3302)
  t226 = (v7965 + v7963)
  t227 = (v7947 * v6973)
  t228 = (v7967 + v7975)
  t229 = (v7998 * v7809)
  t230 = (v8004 + v8000)
  t231 = (v8000 - v8014)
  t232 = (v8026 + v8018)
  t233 = (v8018 - v8036)
  t234 = (v8048 + v8040)
  t235 = (v8050 * v6973)
  t236 = (v8040 - v8058)
  t237 = (v8070 + v8062)
  t238 = (v8092 + v8084)
  t239 = (v8014 + v3283)
  t240 = (v8106 + v8036)
  t241 = (v8114 + v8058)
  t242 = (v8146 + v8138)
  t243 = (v8148 + v6332)
  t244 = (v8382 * v8380)
  t245 = (v8388 >> 0x20)
  t246 = (v8397 >> 0x3c)
  t247 = (v8390 >> (zext<64>(extract<7:0>(v8399)) & 0x3f))
  t248 = concat(extract<63:8>(v8643), 0x0)
  t249 = (v9305 ^ v9303)
  t250 = (v9307 * v9303)
  t251 = (v9318 >> 0x3c)
  t252 = (v9327 >> 0x20)
  t253 = (v9329 >> (zext<64>(extract<7:0>(v9320)) & 0x3f))
  t254 = (v9336 ^ v9314)
  t255 = (v9343 * v9303)
  t256 = (v9356 ^ v9354)
  t257 = (v9358 * v9354)
  t258 = (v9369 >> 0x3c)
  t259 = (v9378 >> 0x20)
  t260 = (v9380 >> (zext<64>(extract<7:0>(v9371)) & 0x3f))
  t261 = (v9387 ^ v9365)
  t262 = (v9394 * v9354)
  t263 = (v9401 ^ v9350)
  t264 = (v9412 ^ v9405)
  t265 = (v9423 ^ v9421)
  t266 = (v9425 * v9421)
  t267 = (v9436 >> 0x3c)
  t268 = (v9445 >> 0x20)
  t269 = (v9447 >> (zext<64>(extract<7:0>(v9438)) & 0x3f))
  t270 = (v9454 ^ v9432)
  t271 = (v9461 * v9421)
  t272 = (v9468 ^ v9350)
  t273 = (v9490 ^ v9472)
  t274 = concat(extract<63:8>(v8643), 0x1)
  t275 = (v9492 | v9414)
  t276 = concat(0x0, ((v9524 == 1) ? 0x1 : 0x0))
  t277 = (v9530 ^ v9528)
  t278 = (v9532 * v9528)
  t279 = (v9543 >> 0x3c)
  t280 = (v9552 >> 0x20)
  t281 = (v9554 >> (zext<64>(extract<7:0>(v9545)) & 0x3f))
  t282 = (v9561 ^ v9539)
  t283 = (v9568 * v9528)
  t284 = (v9575 ^ v9350)
  t285 = concat(0x0, ((v9594 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v9600)
  t287 = (v9645 - v9630)
  t288 = (v9623 + v9647)
  t289 = (v9663 + v9655)
  t290 = (v9673 * v9608)
  t291 = (v9675 + v8630)
  t292 = (v9862 - v9630)
  t293 = (v9872 - v9858)
  t294 = (v9858 + v9630)
  t295 = (v9911 + v9647)
  t296 = (v9918 - v9928)
  t297 = (v9943 + v9935)
  t298 = (v9864 - v9928)
  t299 = (v9957 - v9953)
  t300 = (v9973 + v9965)
  t301 = (v9928 + v9630)
  t302 = (v9983 + v9953)
  t303 = (v9991 + v9999)
  t304 = (v10245 & v10243)
  t305 = (0x8 + v9285)
  t306 = (v10254 & v10243)
  t307 = (v10263 >> 0x23)
  t308 = zext<?>(v10280)
  t309 = (v10281 << 0x23)
  t310 = (v10289 | v10256)
  t311 = zext<?>(v10307)
  t312 = zext<?>(v10310)
  t313 = zext<?>(v10318)
  t314 = zext<?>(v10323)
  t315 = (v10333 >> 0x1e)
  t316 = zext<?>(v10342)
  t317 = zext<?>(v10345)
  t318 = zext<?>(v10361)
  t319 = (v10362 << 0x1e)
  t320 = (v10324 | v10372)
  t321 = zext<?>(v10386)
  t322 = (v10394 >> 0x3c)
  t323 = concat(extract<63:8>(v10396), (extract<7:0>(v10396) + zext<?>(v10405)))
  t324 = (v10423 & v10379)
  t325 = zext<?>(v10433)
  t326 = (v10434 << 0x3c)
  t327 = (v10425 - v10296)
  t328 = (v10443 + v10436)
  t329 = zext<?>(v10465)
  t330 = (v10484 >> 0x1f)
  t331 = concat(0x0, ((v10502 == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v10510)
  t333 = (v10519 << 0x1f)
  t334 = (v10466 | v10521)
  t335 = (v10305 >> 0x3e)
  t336 = concat(extract<63:8>(v10511), ((v10547 == 1) ? 0x1 : 0x0))
  t337 = concat(0x0, (((v10502 == 1) ? 0x1 : 0x0) & ((v10547 == 1) ? 0x1 : 0x0)))
  t338 = concat(0x0, ((((v10502 == 1) ? 0x1 : 0x0) & ((v10547 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10535)))
  t339 = (v10566 & v10528)
  t340 = zext<?>(v10576)
  t341 = (v10577 << 0x3e)
  t342 = (v10568 - v10296)
  t343 = (v10586 + v10579)
  t344 = (v10594 - v10461)
  t345 = (v10612 + v10461)
  t346 = (v10296 + v10847)
  t347 = -(v10847)
  t348 = (v11104 ^ v11102)
  t349 = (v11106 * v11102)
  t350 = (v11117 >> 0x3c)
  t351 = (v11126 >> 0x20)
  t352 = (v11128 >> (zext<64>(extract<7:0>(v11119)) & 0x3f))
  t353 = (v11135 ^ v11113)
  t354 = (v11142 * v11102)
  t355 = (v11189 ^ v9350)
  t356 = (v11384 + v11200)
  t357 = (v11386 * v9601)
  t358 = (v11411 - v11394)
  t359 = (v11434 + v11394)
  t360 = (v11622 - v11629)
  t361 = (v11645 + v11637)
  t362 = (v11663 ^ v11659)
  t363 = (v11665 * v11659)
  t364 = (v11676 >> 0x3c)
  t365 = (v11685 >> 0x20)
  t366 = (v11687 >> (zext<64>(extract<7:0>(v11678)) & 0x3f))
  t367 = (v11694 ^ v11672)
  t368 = (v11709 * v11659)
  t369 = (v11722 ^ v11720)
  t370 = (v11726 * v11720)
  t371 = (v11737 >> 0x3c)
  t372 = (v11746 >> 0x20)
  t373 = (v11748 >> (zext<64>(extract<7:0>(v11739)) & 0x3f))
  t374 = (v11755 ^ v11733)
  t375 = (v11762 * v11720)
  t376 = (v11782 - v11701)
  t377 = (v11769 ^ v11716)
  t378 = (v11818 ^ v11811)
  t379 = concat(0x0, ((v11832 == 0) ? 0x1 : 0x0))
  t380 = (v11849 ^ v11847)
  t381 = (v11851 * v11847)
  t382 = (v11862 >> 0x3c)
  t383 = (v11871 >> 0x20)
  t384 = (v11873 >> (zext<64>(extract<7:0>(v11864)) & 0x3f))
  t385 = (v11880 ^ v11858)
  t386 = (v11898 * v11847)
  t387 = (v11905 ^ v11716)
  t388 = (v11916 ^ v11909)
  t389 = concat(0x0, ((v11930 == 0) ? 0x1 : 0x0))
  t390 = (v11925 | v11827)
  t391 = concat(0x0, ((v11950 == 1) ? 0x1 : 0x0))
  t392 = concat(0x0, (((v11950 == 1) ? 0x1 : 0x0) & 0x1))
  t393 = (v11963 ^ v11961)
  t394 = (v11965 * v11961)
  t395 = (v11976 >> 0x3c)
  t396 = (v11985 >> 0x20)
  t397 = (v11987 >> (zext<64>(extract<7:0>(v11978)) & 0x3f))
  t398 = (v11994 ^ v11972)
  t399 = (v12001 * v11961)
  t400 = (v12008 ^ v11716)
  t401 = concat(0x0, ((v12034 == 0) ? 0x1 : 0x0))
  t402 = concat(0x0, ((v12034 == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v12054)
  t404 = zext<?>(v12057)
  t405 = (v12080 ^ v12078)
  t406 = (v12082 * v12078)
  t407 = (v12093 >> 0x3c)
  t408 = (v12102 >> 0x20)
  t409 = (v12104 >> (zext<64>(extract<7:0>(v12095)) & 0x3f))
  t410 = (v12111 ^ v12089)
  t411 = (v12118 * v12078)
  t412 = (v12125 ^ v11716)
  t413 = (v12147 - v11701)
  t414 = (v12149 - v11809)
  t415 = (v12176 + v12168)
  t416 = (v12178 * v12065)
  t417 = (v11809 + v12290)
  t418 = (v12320 + v11701)
  t419 = (v12330 - v12322)
  t420 = (v12638 - v11701)
  t421 = (v12645 - v11809)
  t422 = (v12653 - v12290)
  t423 = (v12661 - v12353)
  t424 = (v12677 + v12669)
  t425 = (v12322 + v9698)
  t426 = (v12687 + v12353)
  t427 = (v12703 + v12695)
  t428 = (v12751 - v12758)
  t429 = (v12768 + v12760)
  t430 = (v12802 + v12758)
  t431 = (v12814 - v12806)
  t432 = (v12830 - v12806)
  t433 = (v12832 - v12826)
  t434 = (v12840 * v12848)
  t435 = (v12858 - v12806)
  t436 = (v12865 - v12826)
  t437 = (v12873 - v12854)
  t438 = (v12889 + v12881)
  t439 = (v12826 + v12806)
  t440 = (v12899 + v12854)
  t441 = (v12907 + v12922)
  t442 = (v12943 | v12936)
  t443 = (v12952 | v12945)
  t444 = -(v12961)
  t445 = (v12954 | v12915)
  t446 = (v12973 * v12965)
  t447 = (v12980 + v12961)
  t448 = (v13048 - v13042)
  t449 = (v13007 - v13042)
  t450 = (v13056 * v12848)
  t451 = (v13072 + v13080)
  t452 = (v13064 - v13080)
  t453 = (v13100 + v13084)
  t454 = (v13134 ^ v13151)
  t455 = (v13162 - v13153)
  t456 = (v13174 | v12848)
  t457 = (v13234 ^ v13151)
  t458 = (v13164 * v13265)
  t459 = (v13283 + v13153)
  t460 = (v13153 - v13242)
  t461 = (v13303 + v13242)
  t462 = (v13315 - v13307)
  t463 = (v13331 - v13307)
  t464 = (v13333 - v13327)
  t465 = (v13317 - v13327)
  t466 = (v13327 + v13307)
  t467 = (v13341 * v12848)
  t468 = (v13349 - v13365)
  t469 = (v13357 + v13365)
  t470 = (v13379 + v13387)
  t471 = (v13664 * v13672)
  t472 = (v13690 * v13672)
  t473 = concat(extract<63:8>(v13768), 0x1)
  t474 = (v14158 * v13672)
  t475 = (v14259 | v13369)
  t476 = (v14331 - v14329)
  t477 = (v14341 + v14333)
  t478 = (v14329 + v9698)
  t479 = (v14361 + v14359)
  t480 = (v14343 * v13369)
  t481 = (v14363 + v14371)
  t482 = (v14394 * v14205)
  t483 = (v14400 + v14396)
  t484 = (v14396 - v14410)
  t485 = (v14422 + v14414)
  t486 = (v14414 - v14432)
  t487 = (v14444 + v14436)
  t488 = (v14446 * v13369)
  t489 = (v14436 - v14454)
  t490 = (v14466 + v14458)
  t491 = (v14458 - v14476)
  t492 = (v14488 + v14480)
  t493 = (v14410 + v9679)
  t494 = (v14502 + v14432)
  t495 = (v14510 + v14454)
  t496 = (v14518 + v14476)
  t497 = (v14542 + v14534)
  t498 = (v14544 + v12728)
  t499 = (v14778 * v14776)
  t500 = (v14784 >> 0x20)
  t501 = (v14793 >> 0x3c)
  t502 = (v14786 >> (zext<64>(extract<7:0>(v14795)) & 0x3f))
  t503 = (v14780 ^ v14802)
  t504 = (v14842 * v14776)
  t505 = (v14849 ^ v14616)
  t506 = (v14904 * v14853)
  t507 = (v14921 ^ v14906)
  t508 = zext<?>(v14932)
  t509 = (v14942 * v14853)
  t510 = (v14948 ^ v14944)
  t511 = (((v14976 | v14980) == 1) ? v14894 : v14966)
  t512 = (((~(v14997) & ~(v15001)) == 1) ? v14950 : v14993)
  t513 = (v15005 * v14853)
  t514 = (v15011 ^ v14616)
  t515 = (v15024 ^ v15007)
  t516 = (v15038 * v14853)
  t517 = (v15044 - v15040)
  t518 = extract<63:56>(v2059)
  t519 = extract<55:48>(v2059)
  t520 = extract<47:40>(v2059)
  t521 = extract<39:32>(v2059)
  t522 = extract<31:24>(v2059)
  t523 = extract<23:16>(v2059)
  t524 = extract<15:8>(v2059)
  t525 = extract<63:56>(v2050)
  t526 = extract<55:48>(v2050)
  t527 = extract<47:40>(v2050)
  t528 = extract<39:32>(v2050)
  t529 = extract<31:24>(v2050)
  t530 = extract<23:16>(v2050)
  t531 = extract<15:8>(v2050)
  t532 = extract<63:56>(v2056)
  t533 = extract<55:48>(v2056)
  t534 = extract<47:40>(v2056)
  t535 = extract<39:32>(v2056)
  t536 = extract<31:24>(v2056)
  t537 = extract<23:16>(v2056)
  t538 = extract<15:8>(v2056)
  t539 = extract<63:56>(v2048)
  t540 = extract<55:48>(v2048)
  t541 = extract<47:40>(v2048)
  t542 = extract<39:32>(v2048)
  t543 = extract<31:24>(v2048)
  t544 = extract<23:16>(v2048)
  t545 = extract<15:8>(v2048)
  t546 = extract<63:56>(v2049)
  t547 = extract<55:48>(v2049)
  t548 = extract<47:40>(v2049)
  t549 = extract<39:32>(v2049)
  t550 = extract<31:24>(v2049)
  t551 = extract<23:16>(v2049)
  t552 = extract<15:8>(v2049)
  t553 = extract<63:56>(v2055)
  t554 = extract<55:48>(v2055)
  t555 = extract<47:40>(v2055)
  t556 = extract<39:32>(v2055)
  t557 = extract<31:24>(v2055)
  t558 = extract<23:16>(v2055)
  t559 = extract<15:8>(v2055)
  t560 = extract<63:56>(v2054)
  t561 = extract<55:48>(v2054)
  t562 = extract<47:40>(v2054)
  t563 = extract<39:32>(v2054)
  t564 = extract<31:24>(v2054)
  t565 = extract<23:16>(v2054)
  t566 = extract<15:8>(v2054)
  t567 = extract<63:56>(v2051)
  t568 = extract<55:48>(v2051)
  t569 = extract<47:40>(v2051)
  t570 = extract<39:32>(v2051)
  t571 = extract<31:24>(v2051)
  t572 = extract<23:16>(v2051)
  t573 = extract<15:8>(v2051)
  t574 = extract<63:56>(v2247)
  t575 = extract<55:48>(v2247)
  t576 = extract<47:40>(v2247)
  t577 = extract<39:32>(v2247)
  t578 = extract<31:24>(v2247)
  t579 = extract<23:16>(v2247)
  t580 = extract<15:8>(v2247)
  t581 = extract<63:56>(v2058)
  t582 = extract<55:48>(v2058)
  t583 = extract<47:40>(v2058)
  t584 = extract<39:32>(v2058)
  t585 = extract<31:24>(v2058)
  t586 = extract<23:16>(v2058)
  t587 = extract<15:8>(v2058)
  t588 = extract<63:56>(v2053)
  t589 = extract<55:48>(v2053)
  t590 = extract<47:40>(v2053)
  t591 = extract<39:32>(v2053)
  t592 = extract<31:24>(v2053)
  t593 = extract<23:16>(v2053)
  t594 = extract<15:8>(v2053)
  t595 = extract<63:56>(v2057)
  t596 = extract<55:48>(v2057)
  t597 = extract<47:40>(v2057)
  t598 = extract<39:32>(v2057)
  t599 = extract<31:24>(v2057)
  t600 = extract<23:16>(v2057)
  t601 = extract<15:8>(v2057)
  t602 = extract<63:56>(v2954)
  t603 = extract<55:48>(v2954)
  t604 = extract<47:40>(v2954)
  t605 = extract<39:32>(v2954)
  t606 = extract<31:24>(v2954)
  t607 = extract<23:16>(v2954)
  t608 = extract<15:8>(v2954)
  t609 = (v3183 - v3190)
  t610 = (extract<31:0>(v3202) & extract<31:0>(v3130))
  t611 = extract<63:56>(v3205)
  t612 = extract<55:48>(v3205)
  t613 = extract<47:40>(v3205)
  t614 = extract<39:32>(v3205)
  t615 = extract<31:24>(v3204)
  t616 = extract<23:16>(v3204)
  t617 = extract<15:8>(v3204)
  t618 = extract<63:56>(v3283)
  t619 = extract<55:48>(v3283)
  t620 = extract<47:40>(v3283)
  t621 = extract<39:32>(v3283)
  t622 = extract<31:24>(v3283)
  t623 = extract<23:16>(v3283)
  t624 = extract<15:8>(v3283)
  t625 = extract<63:56>(v3315)
  t626 = extract<55:48>(v3315)
  t627 = extract<47:40>(v3315)
  t628 = extract<39:32>(v3315)
  t629 = extract<31:24>(v3315)
  t630 = extract<23:16>(v3315)
  t631 = extract<15:8>(v3315)
  t632 = extract<63:56>(v3328)
  t633 = extract<55:48>(v3328)
  t634 = extract<47:40>(v3328)
  t635 = extract<39:32>(v3328)
  t636 = extract<31:24>(v3328)
  t637 = extract<23:16>(v3328)
  t638 = extract<15:8>(v3328)
  t639 = extract<63:56>(v3341)
  t640 = extract<55:48>(v3341)
  t641 = extract<47:40>(v3341)
  t642 = extract<39:32>(v3341)
  t643 = extract<31:24>(v3341)
  t644 = extract<23:16>(v3341)
  t645 = extract<15:8>(v3341)
  t646 = extract<63:56>(v3354)
  t647 = extract<55:48>(v3354)
  t648 = extract<47:40>(v3354)
  t649 = extract<39:32>(v3354)
  t650 = extract<31:24>(v3354)
  t651 = extract<23:16>(v3354)
  t652 = extract<15:8>(v3354)
  t653 = extract<63:56>(v3367)
  t654 = extract<55:48>(v3367)
  t655 = extract<47:40>(v3367)
  t656 = extract<39:32>(v3367)
  t657 = extract<31:24>(v3367)
  t658 = extract<23:16>(v3367)
  t659 = extract<15:8>(v3367)
  t660 = extract<63:56>(v3382)
  t661 = extract<55:48>(v3382)
  t662 = extract<47:40>(v3382)
  t663 = extract<39:32>(v3382)
  t664 = extract<31:24>(v3382)
  t665 = extract<23:16>(v3382)
  t666 = extract<15:8>(v3382)
  t667 = extract<63:56>(v3395)
  t668 = extract<55:48>(v3395)
  t669 = extract<47:40>(v3395)
  t670 = extract<39:32>(v3395)
  t671 = extract<31:24>(v3395)
  t672 = extract<23:16>(v3395)
  t673 = extract<15:8>(v3395)
  t674 = extract<63:56>(v3408)
  t675 = extract<55:48>(v3408)
  t676 = extract<47:40>(v3408)
  t677 = extract<39:32>(v3408)
  t678 = extract<31:24>(v3408)
  t679 = extract<23:16>(v3408)
  t680 = extract<15:8>(v3408)
  t681 = extract<63:56>(v3421)
  t682 = extract<55:48>(v3421)
  t683 = extract<47:40>(v3421)
  t684 = extract<39:32>(v3421)
  t685 = extract<31:24>(v3421)
  t686 = extract<23:16>(v3421)
  t687 = extract<15:8>(v3421)
  t688 = (v3860 - v3851)
  t689 = (extract<31:0>(v3869) + zext<?>(v3878))
  t690 = extract<31:0>(v3909)
  t691 = (v3911 & 0x3fffffff)
  t692 = extract<31:0>((0x8 + v2889))
  t693 = (v3922 & 0x3fffffff)
  t694 = extract<31:0>(v3939)
  t695 = (v3946 & 0x3fffffff)
  t696 = (v3927 - v3914)
  t697 = (extract<31:0>(v3939) + zext<?>(v3959))
  t698 = (v3965 & 0x3fffffff)
  t699 = (v3990 - v3949)
  t700 = (extract<7:0>(v4000) + zext<?>(v4009))
  t701 = zext<?>(v4036)
  t702 = (v3922 & 0x7fffffff)
  t703 = extract<63:56>(v3909)
  t704 = extract<55:48>(v3909)
  t705 = extract<47:40>(v3909)
  t706 = extract<39:32>(v3909)
  t707 = extract<31:24>(v3909)
  t708 = extract<23:16>(v3909)
  t709 = extract<15:8>(v3909)
  t710 = (v4069 - 0x8)
  t711 = (extract<31:0>(v4090) + extract<31:0>(v4112))
  t712 = (v4114 & 0x7fffffff)
  t713 = ((((v4106 == 1) ? 0x1 : 0x0) & ((v4151 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4139))
  t714 = zext<?>(v4179)
  t715 = extract<63:56>(v4220)
  t716 = extract<55:48>(v4220)
  t717 = extract<47:40>(v4220)
  t718 = extract<39:32>(v4220)
  t719 = extract<31:24>(v4220)
  t720 = extract<23:16>(v4220)
  t721 = extract<15:8>(v4220)
  t722 = extract<63:56>(v4453)
  t723 = extract<55:48>(v4453)
  t724 = extract<47:40>(v4453)
  t725 = extract<39:32>(v4453)
  t726 = extract<31:24>(v4453)
  t727 = extract<23:16>(v4453)
  t728 = extract<15:8>(v4453)
  t729 = extract<63:56>(v4797)
  t730 = extract<55:48>(v4797)
  t731 = extract<47:40>(v4797)
  t732 = extract<39:32>(v4797)
  t733 = extract<31:24>(v4797)
  t734 = extract<23:16>(v4797)
  t735 = extract<15:8>(v4797)
  t736 = (v5616 - v5623)
  t737 = (((v5554 == 1) ? 0x1 : 0x0) & 0x1)
  t738 = zext<?>(v5657)
  t739 = (extract<31:0>(v5655) & v5658)
  t740 = extract<63:56>(v5662)
  t741 = extract<55:48>(v5662)
  t742 = extract<47:40>(v5662)
  t743 = extract<39:32>(v5662)
  t744 = extract<31:24>(v5661)
  t745 = extract<23:16>(v5661)
  t746 = extract<15:8>(v5661)
  t747 = extract<63:56>(v5733)
  t748 = extract<55:48>(v5733)
  t749 = extract<47:40>(v5733)
  t750 = extract<39:32>(v5733)
  t751 = extract<31:24>(v5733)
  t752 = extract<23:16>(v5733)
  t753 = extract<15:8>(v5733)
  t754 = extract<63:56>(v5413)
  t755 = extract<55:48>(v5413)
  t756 = extract<47:40>(v5413)
  t757 = extract<39:32>(v5413)
  t758 = extract<31:24>(v5413)
  t759 = extract<23:16>(v5413)
  t760 = extract<15:8>(v5413)
  t761 = extract<63:56>(v6332)
  t762 = extract<55:48>(v6332)
  t763 = extract<47:40>(v6332)
  t764 = extract<39:32>(v6332)
  t765 = extract<31:24>(v6332)
  t766 = extract<23:16>(v6332)
  t767 = extract<15:8>(v6332)
  t768 = extract<63:56>(v6588)
  t769 = extract<55:48>(v6588)
  t770 = extract<47:40>(v6588)
  t771 = extract<39:32>(v6588)
  t772 = extract<31:24>(v6588)
  t773 = extract<23:16>(v6588)
  t774 = extract<15:8>(v6588)
  t775 = extract<63:56>(v6708)
  t776 = extract<55:48>(v6708)
  t777 = extract<47:40>(v6708)
  t778 = extract<39:32>(v6708)
  t779 = extract<31:24>(v6708)
  t780 = extract<23:16>(v6708)
  t781 = extract<15:8>(v6708)
  t782 = extract<63:56>(v6785)
  t783 = extract<55:48>(v6785)
  t784 = extract<47:40>(v6785)
  t785 = extract<39:32>(v6785)
  t786 = extract<31:24>(v6785)
  t787 = extract<23:16>(v6785)
  t788 = extract<15:8>(v6785)
  t789 = extract<63:56>(v6869)
  t790 = extract<55:48>(v6869)
  t791 = extract<47:40>(v6869)
  t792 = extract<39:32>(v6869)
  t793 = extract<31:24>(v6869)
  t794 = extract<23:16>(v6869)
  t795 = extract<15:8>(v6869)
  t796 = extract<63:56>(v7335)
  t797 = extract<55:48>(v7335)
  t798 = extract<47:40>(v7335)
  t799 = extract<39:32>(v7335)
  t800 = extract<31:24>(v7335)
  t801 = extract<23:16>(v7335)
  t802 = extract<15:8>(v7335)
  t803 = extract<63:56>(v6530)
  t804 = extract<55:48>(v6530)
  t805 = extract<47:40>(v6530)
  t806 = extract<39:32>(v6530)
  t807 = extract<31:24>(v6530)
  t808 = extract<23:16>(v6530)
  t809 = extract<15:8>(v6530)
  t810 = extract<63:56>(v7359)
  t811 = extract<55:48>(v7359)
  t812 = extract<47:40>(v7359)
  t813 = extract<39:32>(v7359)
  t814 = extract<31:24>(v7359)
  t815 = extract<23:16>(v7359)
  t816 = extract<15:8>(v7359)
  t817 = extract<63:56>(v7372)
  t818 = extract<55:48>(v7372)
  t819 = extract<47:40>(v7372)
  t820 = extract<39:32>(v7372)
  t821 = extract<31:24>(v7372)
  t822 = extract<23:16>(v7372)
  t823 = extract<15:8>(v7372)
  t824 = extract<63:56>(v6891)
  t825 = extract<55:48>(v6891)
  t826 = extract<47:40>(v6891)
  t827 = extract<39:32>(v6891)
  t828 = extract<31:24>(v6891)
  t829 = extract<23:16>(v6891)
  t830 = extract<15:8>(v6891)
  t831 = extract<63:56>(v7282)
  t832 = extract<55:48>(v7282)
  t833 = extract<47:40>(v7282)
  t834 = extract<39:32>(v7282)
  t835 = extract<31:24>(v7282)
  t836 = extract<23:16>(v7282)
  t837 = extract<15:8>(v7282)
  t838 = extract<63:56>(v6995)
  t839 = extract<55:48>(v6995)
  t840 = extract<47:40>(v6995)
  t841 = extract<39:32>(v6995)
  t842 = extract<31:24>(v6995)
  t843 = extract<23:16>(v6995)
  t844 = extract<15:8>(v6995)
  t845 = extract<63:56>(v7314)
  t846 = extract<55:48>(v7314)
  t847 = extract<47:40>(v7314)
  t848 = extract<39:32>(v7314)
  t849 = extract<31:24>(v7314)
  t850 = extract<23:16>(v7314)
  t851 = extract<15:8>(v7314)
  t852 = extract<63:56>(v7774)
  t853 = extract<55:48>(v7774)
  t854 = extract<47:40>(v7774)
  t855 = extract<39:32>(v7774)
  t856 = extract<31:24>(v7774)
  t857 = extract<23:16>(v7774)
  t858 = extract<15:8>(v7774)
  t859 = extract<63:56>(v7979)
  t860 = extract<55:48>(v7979)
  t861 = extract<47:40>(v7979)
  t862 = extract<39:32>(v7979)
  t863 = extract<31:24>(v7979)
  t864 = extract<23:16>(v7979)
  t865 = extract<15:8>(v7979)
  t866 = extract<63:56>(v8214)
  t867 = extract<55:48>(v8214)
  t868 = extract<47:40>(v8214)
  t869 = extract<39:32>(v8214)
  t870 = extract<31:24>(v8214)
  t871 = extract<23:16>(v8214)
  t872 = extract<15:8>(v8214)
  t873 = extract<63:56>(v8218)
  t874 = extract<55:48>(v8218)
  t875 = extract<47:40>(v8218)
  t876 = extract<39:32>(v8218)
  t877 = extract<31:24>(v8218)
  t878 = extract<23:16>(v8218)
  t879 = extract<15:8>(v8218)
  t880 = extract<63:56>(v8238)
  t881 = extract<55:48>(v8238)
  t882 = extract<47:40>(v8238)
  t883 = extract<39:32>(v8238)
  t884 = extract<31:24>(v8238)
  t885 = extract<23:16>(v8238)
  t886 = extract<15:8>(v8238)
  t887 = extract<63:56>(v8234)
  t888 = extract<55:48>(v8234)
  t889 = extract<47:40>(v8234)
  t890 = extract<39:32>(v8234)
  t891 = extract<31:24>(v8234)
  t892 = extract<23:16>(v8234)
  t893 = extract<15:8>(v8234)
  t894 = extract<63:56>(v8192)
  t895 = extract<55:48>(v8192)
  t896 = extract<47:40>(v8192)
  t897 = extract<39:32>(v8192)
  t898 = extract<31:24>(v8192)
  t899 = extract<23:16>(v8192)
  t900 = extract<15:8>(v8192)
  t901 = extract<63:56>(v8248)
  t902 = extract<55:48>(v8248)
  t903 = extract<47:40>(v8248)
  t904 = extract<39:32>(v8248)
  t905 = extract<31:24>(v8248)
  t906 = extract<23:16>(v8248)
  t907 = extract<15:8>(v8248)
  t908 = extract<63:56>(v8226)
  t909 = extract<55:48>(v8226)
  t910 = extract<47:40>(v8226)
  t911 = extract<39:32>(v8226)
  t912 = extract<31:24>(v8226)
  t913 = extract<23:16>(v8226)
  t914 = extract<15:8>(v8226)
  t915 = extract<63:56>(v8436)
  t916 = extract<55:48>(v8436)
  t917 = extract<47:40>(v8436)
  t918 = extract<39:32>(v8436)
  t919 = extract<31:24>(v8436)
  t920 = extract<23:16>(v8436)
  t921 = extract<15:8>(v8436)
  t922 = extract<63:56>(v8406)
  t923 = extract<55:48>(v8406)
  t924 = extract<47:40>(v8406)
  t925 = extract<39:32>(v8406)
  t926 = extract<31:24>(v8406)
  t927 = extract<23:16>(v8406)
  t928 = extract<15:8>(v8406)
  t929 = extract<63:56>(v8430)
  t930 = extract<55:48>(v8430)
  t931 = extract<47:40>(v8430)
  t932 = extract<39:32>(v8430)
  t933 = extract<31:24>(v8430)
  t934 = extract<23:16>(v8430)
  t935 = extract<15:8>(v8430)
  t936 = extract<63:56>(v8399)
  t937 = extract<55:48>(v8399)
  t938 = extract<47:40>(v8399)
  t939 = extract<39:32>(v8399)
  t940 = extract<31:24>(v8399)
  t941 = extract<23:16>(v8399)
  t942 = extract<15:8>(v8399)
  t943 = extract<63:56>(v8451)
  t944 = extract<55:48>(v8451)
  t945 = extract<47:40>(v8451)
  t946 = extract<39:32>(v8451)
  t947 = extract<31:24>(v8451)
  t948 = extract<23:16>(v8451)
  t949 = extract<15:8>(v8451)
  t950 = extract<63:56>(v8448)
  t951 = extract<55:48>(v8448)
  t952 = extract<47:40>(v8448)
  t953 = extract<39:32>(v8448)
  t954 = extract<31:24>(v8448)
  t955 = extract<23:16>(v8448)
  t956 = extract<15:8>(v8448)
  t957 = extract<63:56>(v8220)
  t958 = extract<55:48>(v8220)
  t959 = extract<47:40>(v8220)
  t960 = extract<39:32>(v8220)
  t961 = extract<31:24>(v8220)
  t962 = extract<23:16>(v8220)
  t963 = extract<15:8>(v8220)
  t964 = extract<63:56>(v8643)
  t965 = extract<55:48>(v8643)
  t966 = extract<47:40>(v8643)
  t967 = extract<39:32>(v8643)
  t968 = extract<31:24>(v8643)
  t969 = extract<23:16>(v8643)
  t970 = extract<15:8>(v8643)
  t971 = extract<63:56>(v8439)
  t972 = extract<55:48>(v8439)
  t973 = extract<47:40>(v8439)
  t974 = extract<39:32>(v8439)
  t975 = extract<31:24>(v8439)
  t976 = extract<23:16>(v8439)
  t977 = extract<15:8>(v8439)
  t978 = extract<63:56>(v8445)
  t979 = extract<55:48>(v8445)
  t980 = extract<47:40>(v8445)
  t981 = extract<39:32>(v8445)
  t982 = extract<31:24>(v8445)
  t983 = extract<23:16>(v8445)
  t984 = extract<15:8>(v8445)
  t985 = extract<63:56>(v8433)
  t986 = extract<55:48>(v8433)
  t987 = extract<47:40>(v8433)
  t988 = extract<39:32>(v8433)
  t989 = extract<31:24>(v8433)
  t990 = extract<23:16>(v8433)
  t991 = extract<15:8>(v8433)
  t992 = extract<63:56>(v9350)
  t993 = extract<55:48>(v9350)
  t994 = extract<47:40>(v9350)
  t995 = extract<39:32>(v9350)
  t996 = extract<31:24>(v9350)
  t997 = extract<23:16>(v9350)
  t998 = extract<15:8>(v9350)
  t999 = (v9579 - v9586)
  t1000 = (extract<31:0>(v9598) & extract<31:0>(v9526))
  t1001 = extract<63:56>(v9601)
  t1002 = extract<55:48>(v9601)
  t1003 = extract<47:40>(v9601)
  t1004 = extract<39:32>(v9601)
  t1005 = extract<31:24>(v9600)
  t1006 = extract<23:16>(v9600)
  t1007 = extract<15:8>(v9600)
  t1008 = extract<63:56>(v9679)
  t1009 = extract<55:48>(v9679)
  t1010 = extract<47:40>(v9679)
  t1011 = extract<39:32>(v9679)
  t1012 = extract<31:24>(v9679)
  t1013 = extract<23:16>(v9679)
  t1014 = extract<15:8>(v9679)
  t1015 = extract<63:56>(v9711)
  t1016 = extract<55:48>(v9711)
  t1017 = extract<47:40>(v9711)
  t1018 = extract<39:32>(v9711)
  t1019 = extract<31:24>(v9711)
  t1020 = extract<23:16>(v9711)
  t1021 = extract<15:8>(v9711)
  t1022 = extract<63:56>(v9724)
  t1023 = extract<55:48>(v9724)
  t1024 = extract<47:40>(v9724)
  t1025 = extract<39:32>(v9724)
  t1026 = extract<31:24>(v9724)
  t1027 = extract<23:16>(v9724)
  t1028 = extract<15:8>(v9724)
  t1029 = extract<63:56>(v9750)
  t1030 = extract<55:48>(v9750)
  t1031 = extract<47:40>(v9750)
  t1032 = extract<39:32>(v9750)
  t1033 = extract<31:24>(v9750)
  t1034 = extract<23:16>(v9750)
  t1035 = extract<15:8>(v9750)
  t1036 = extract<63:56>(v9763)
  t1037 = extract<55:48>(v9763)
  t1038 = extract<47:40>(v9763)
  t1039 = extract<39:32>(v9763)
  t1040 = extract<31:24>(v9763)
  t1041 = extract<23:16>(v9763)
  t1042 = extract<15:8>(v9763)
  t1043 = extract<63:56>(v9778)
  t1044 = extract<55:48>(v9778)
  t1045 = extract<47:40>(v9778)
  t1046 = extract<39:32>(v9778)
  t1047 = extract<31:24>(v9778)
  t1048 = extract<23:16>(v9778)
  t1049 = extract<15:8>(v9778)
  t1050 = extract<63:56>(v9791)
  t1051 = extract<55:48>(v9791)
  t1052 = extract<47:40>(v9791)
  t1053 = extract<39:32>(v9791)
  t1054 = extract<31:24>(v9791)
  t1055 = extract<23:16>(v9791)
  t1056 = extract<15:8>(v9791)
  t1057 = extract<63:56>(v9804)
  t1058 = extract<55:48>(v9804)
  t1059 = extract<47:40>(v9804)
  t1060 = extract<39:32>(v9804)
  t1061 = extract<31:24>(v9804)
  t1062 = extract<23:16>(v9804)
  t1063 = extract<15:8>(v9804)
  t1064 = extract<63:56>(v9817)
  t1065 = extract<55:48>(v9817)
  t1066 = extract<47:40>(v9817)
  t1067 = extract<39:32>(v9817)
  t1068 = extract<31:24>(v9817)
  t1069 = extract<23:16>(v9817)
  t1070 = extract<15:8>(v9817)
  t1071 = (v10256 - v10247)
  t1072 = (extract<31:0>(v10265) + zext<?>(v10274))
  t1073 = extract<31:0>(v10305)
  t1074 = (v10307 & 0x3fffffff)
  t1075 = extract<31:0>((0x8 + v9285))
  t1076 = (v10318 & 0x3fffffff)
  t1077 = extract<31:0>(v10335)
  t1078 = (v10342 & 0x3fffffff)
  t1079 = (v10323 - v10310)
  t1080 = (extract<31:0>(v10335) + zext<?>(v10355))
  t1081 = (v10361 & 0x3fffffff)
  t1082 = (v10386 - v10345)
  t1083 = (extract<7:0>(v10396) + zext<?>(v10405))
  t1084 = zext<?>(v10432)
  t1085 = (v10318 & 0x7fffffff)
  t1086 = extract<63:56>(v10305)
  t1087 = extract<55:48>(v10305)
  t1088 = extract<47:40>(v10305)
  t1089 = extract<39:32>(v10305)
  t1090 = extract<31:24>(v10305)
  t1091 = extract<23:16>(v10305)
  t1092 = extract<15:8>(v10305)
  t1093 = (v10465 - 0x8)
  t1094 = (extract<31:0>(v10486) + extract<31:0>(v10508))
  t1095 = (v10510 & 0x7fffffff)
  t1096 = ((((v10502 == 1) ? 0x1 : 0x0) & ((v10547 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10535))
  t1097 = zext<?>(v10575)
  t1098 = extract<63:56>(v10616)
  t1099 = extract<55:48>(v10616)
  t1100 = extract<47:40>(v10616)
  t1101 = extract<39:32>(v10616)
  t1102 = extract<31:24>(v10616)
  t1103 = extract<23:16>(v10616)
  t1104 = extract<15:8>(v10616)
  t1105 = extract<63:56>(v10849)
  t1106 = extract<55:48>(v10849)
  t1107 = extract<47:40>(v10849)
  t1108 = extract<39:32>(v10849)
  t1109 = extract<31:24>(v10849)
  t1110 = extract<23:16>(v10849)
  t1111 = extract<15:8>(v10849)
  t1112 = extract<63:56>(v10876)
  t1113 = extract<55:48>(v10876)
  t1114 = extract<47:40>(v10876)
  t1115 = extract<39:32>(v10876)
  t1116 = extract<31:24>(v10876)
  t1117 = extract<23:16>(v10876)
  t1118 = extract<15:8>(v10876)
  t1119 = extract<63:56>(v11193)
  t1120 = extract<55:48>(v11193)
  t1121 = extract<47:40>(v11193)
  t1122 = extract<39:32>(v11193)
  t1123 = extract<31:24>(v11193)
  t1124 = extract<23:16>(v11193)
  t1125 = extract<15:8>(v11193)
  t1126 = (v12012 - v12019)
  t1127 = (((v11950 == 1) ? 0x1 : 0x0) & 0x1)
  t1128 = zext<?>(v12053)
  t1129 = (extract<31:0>(v12051) & v12054)
  t1130 = extract<63:56>(v12058)
  t1131 = extract<55:48>(v12058)
  t1132 = extract<47:40>(v12058)
  t1133 = extract<39:32>(v12058)
  t1134 = extract<31:24>(v12057)
  t1135 = extract<23:16>(v12057)
  t1136 = extract<15:8>(v12057)
  t1137 = extract<63:56>(v12129)
  t1138 = extract<55:48>(v12129)
  t1139 = extract<47:40>(v12129)
  t1140 = extract<39:32>(v12129)
  t1141 = extract<31:24>(v12129)
  t1142 = extract<23:16>(v12129)
  t1143 = extract<15:8>(v12129)
  t1144 = extract<63:56>(v11809)
  t1145 = extract<55:48>(v11809)
  t1146 = extract<47:40>(v11809)
  t1147 = extract<39:32>(v11809)
  t1148 = extract<31:24>(v11809)
  t1149 = extract<23:16>(v11809)
  t1150 = extract<15:8>(v11809)
  t1151 = extract<63:56>(v12728)
  t1152 = extract<55:48>(v12728)
  t1153 = extract<47:40>(v12728)
  t1154 = extract<39:32>(v12728)
  t1155 = extract<31:24>(v12728)
  t1156 = extract<23:16>(v12728)
  t1157 = extract<15:8>(v12728)
  t1158 = extract<63:56>(v12984)
  t1159 = extract<55:48>(v12984)
  t1160 = extract<47:40>(v12984)
  t1161 = extract<39:32>(v12984)
  t1162 = extract<31:24>(v12984)
  t1163 = extract<23:16>(v12984)
  t1164 = extract<15:8>(v12984)
  t1165 = extract<63:56>(v13104)
  t1166 = extract<55:48>(v13104)
  t1167 = extract<47:40>(v13104)
  t1168 = extract<39:32>(v13104)
  t1169 = extract<31:24>(v13104)
  t1170 = extract<23:16>(v13104)
  t1171 = extract<15:8>(v13104)
  t1172 = extract<63:56>(v13181)
  t1173 = extract<55:48>(v13181)
  t1174 = extract<47:40>(v13181)
  t1175 = extract<39:32>(v13181)
  t1176 = extract<31:24>(v13181)
  t1177 = extract<23:16>(v13181)
  t1178 = extract<15:8>(v13181)
  t1179 = extract<63:56>(v13265)
  t1180 = extract<55:48>(v13265)
  t1181 = extract<47:40>(v13265)
  t1182 = extract<39:32>(v13265)
  t1183 = extract<31:24>(v13265)
  t1184 = extract<23:16>(v13265)
  t1185 = extract<15:8>(v13265)
  t1186 = extract<63:56>(v13731)
  t1187 = extract<55:48>(v13731)
  t1188 = extract<47:40>(v13731)
  t1189 = extract<39:32>(v13731)
  t1190 = extract<31:24>(v13731)
  t1191 = extract<23:16>(v13731)
  t1192 = extract<15:8>(v13731)
  t1193 = extract<63:56>(v12926)
  t1194 = extract<55:48>(v12926)
  t1195 = extract<47:40>(v12926)
  t1196 = extract<39:32>(v12926)
  t1197 = extract<31:24>(v12926)
  t1198 = extract<23:16>(v12926)
  t1199 = extract<15:8>(v12926)
  t1200 = extract<63:56>(v13755)
  t1201 = extract<55:48>(v13755)
  t1202 = extract<47:40>(v13755)
  t1203 = extract<39:32>(v13755)
  t1204 = extract<31:24>(v13755)
  t1205 = extract<23:16>(v13755)
  t1206 = extract<15:8>(v13755)
  t1207 = extract<63:56>(v13768)
  t1208 = extract<55:48>(v13768)
  t1209 = extract<47:40>(v13768)
  t1210 = extract<39:32>(v13768)
  t1211 = extract<31:24>(v13768)
  t1212 = extract<23:16>(v13768)
  t1213 = extract<15:8>(v13768)
  t1214 = extract<63:56>(v13287)
  t1215 = extract<55:48>(v13287)
  t1216 = extract<47:40>(v13287)
  t1217 = extract<39:32>(v13287)
  t1218 = extract<31:24>(v13287)
  t1219 = extract<23:16>(v13287)
  t1220 = extract<15:8>(v13287)
  t1221 = extract<63:56>(v13678)
  t1222 = extract<55:48>(v13678)
  t1223 = extract<47:40>(v13678)
  t1224 = extract<39:32>(v13678)
  t1225 = extract<31:24>(v13678)
  t1226 = extract<23:16>(v13678)
  t1227 = extract<15:8>(v13678)
  t1228 = extract<63:56>(v13391)
  t1229 = extract<55:48>(v13391)
  t1230 = extract<47:40>(v13391)
  t1231 = extract<39:32>(v13391)
  t1232 = extract<31:24>(v13391)
  t1233 = extract<23:16>(v13391)
  t1234 = extract<15:8>(v13391)
  t1235 = extract<63:56>(v13710)
  t1236 = extract<55:48>(v13710)
  t1237 = extract<47:40>(v13710)
  t1238 = extract<39:32>(v13710)
  t1239 = extract<31:24>(v13710)
  t1240 = extract<23:16>(v13710)
  t1241 = extract<15:8>(v13710)
  t1242 = extract<63:56>(v14170)
  t1243 = extract<55:48>(v14170)
  t1244 = extract<47:40>(v14170)
  t1245 = extract<39:32>(v14170)
  t1246 = extract<31:24>(v14170)
  t1247 = extract<23:16>(v14170)
  t1248 = extract<15:8>(v14170)
  t1249 = extract<63:56>(v14375)
  t1250 = extract<55:48>(v14375)
  t1251 = extract<47:40>(v14375)
  t1252 = extract<39:32>(v14375)
  t1253 = extract<31:24>(v14375)
  t1254 = extract<23:16>(v14375)
  t1255 = extract<15:8>(v14375)
  t1256 = extract<63:56>(v14610)
  t1257 = extract<55:48>(v14610)
  t1258 = extract<47:40>(v14610)
  t1259 = extract<39:32>(v14610)
  t1260 = extract<31:24>(v14610)
  t1261 = extract<23:16>(v14610)
  t1262 = extract<15:8>(v14610)
  t1263 = extract<63:56>(v14614)
  t1264 = extract<55:48>(v14614)
  t1265 = extract<47:40>(v14614)
  t1266 = extract<39:32>(v14614)
  t1267 = extract<31:24>(v14614)
  t1268 = extract<23:16>(v14614)
  t1269 = extract<15:8>(v14614)
  t1270 = extract<63:56>(v14634)
  t1271 = extract<55:48>(v14634)
  t1272 = extract<47:40>(v14634)
  t1273 = extract<39:32>(v14634)
  t1274 = extract<31:24>(v14634)
  t1275 = extract<23:16>(v14634)
  t1276 = extract<15:8>(v14634)
  t1277 = extract<63:56>(v14630)
  t1278 = extract<55:48>(v14630)
  t1279 = extract<47:40>(v14630)
  t1280 = extract<39:32>(v14630)
  t1281 = extract<31:24>(v14630)
  t1282 = extract<23:16>(v14630)
  t1283 = extract<15:8>(v14630)
  t1284 = extract<63:56>(v14588)
  t1285 = extract<55:48>(v14588)
  t1286 = extract<47:40>(v14588)
  t1287 = extract<39:32>(v14588)
  t1288 = extract<31:24>(v14588)
  t1289 = extract<23:16>(v14588)
  t1290 = extract<15:8>(v14588)
  t1291 = extract<63:56>(v14644)
  t1292 = extract<55:48>(v14644)
  t1293 = extract<47:40>(v14644)
  t1294 = extract<39:32>(v14644)
  t1295 = extract<31:24>(v14644)
  t1296 = extract<23:16>(v14644)
  t1297 = extract<15:8>(v14644)
  t1298 = extract<63:56>(v14622)
  t1299 = extract<55:48>(v14622)
  t1300 = extract<47:40>(v14622)
  t1301 = extract<39:32>(v14622)
  t1302 = extract<31:24>(v14622)
  t1303 = extract<23:16>(v14622)
  t1304 = extract<15:8>(v14622)
  t1305 = extract<63:56>(v14772)
  t1306 = extract<55:48>(v14772)
  t1307 = extract<47:40>(v14772)
  t1308 = extract<39:32>(v14772)
  t1309 = extract<31:24>(v14772)
  t1310 = extract<23:16>(v14772)
  t1311 = extract<15:8>(v14772)
  t1312 = extract<31:0>(v14923)
  t1313 = -(v14894)
  t1314 = extract<63:56>(v14894)
  t1315 = extract<55:48>(v14894)
  t1316 = extract<47:40>(v14894)
  t1317 = extract<39:32>(v14894)
  t1318 = extract<31:24>(v14894)
  t1319 = extract<23:16>(v14894)
  t1320 = extract<15:8>(v14894)
  t1321 = -(v14959)
  t1322 = extract<63:56>(v14616)
  t1323 = extract<55:48>(v14616)
  t1324 = extract<47:40>(v14616)
  t1325 = extract<39:32>(v14616)
  t1326 = extract<31:24>(v14616)
  t1327 = extract<23:16>(v14616)
  t1328 = extract<15:8>(v14616)
  t1329 = extract<7:0>(v15040)
  t1330 = (0x2 * extract<7:0>(v15040))
  t1331 = (0x3 * extract<7:0>(v15040))
  t1332 = (0x4 * extract<7:0>(v15040))
  t1333 = (0x5 * extract<7:0>(v15040))
  t1334 = (0x6 * extract<7:0>(v15040))
  t1335 = (0x7 * extract<7:0>(v15040))
  t1336 = (0x8 * extract<7:0>(v15040))
  t1337 = (0x9 * extract<7:0>(v15040))
  t1338 = (0xa * extract<7:0>(v15040))
  t1339 = (0xb * extract<7:0>(v15040))
  t1340 = (0xc * extract<7:0>(v15040))
  t1341 = (0xd * extract<7:0>(v15040))
  t1342 = (0xe * extract<7:0>(v15040))
  t1343 = (0xf * extract<7:0>(v15040))
  t1344 = (0x10 * extract<7:0>(v15040))
  t1345 = (0x11 * extract<7:0>(v15040))
  t1346 = (0x12 * extract<7:0>(v15040))
  t1347 = (0x13 * extract<7:0>(v15040))
  t1348 = (0x14 * extract<7:0>(v15040))
  t1349 = (0x15 * extract<7:0>(v15040))
  t1350 = (0x16 * extract<7:0>(v15040))
  t1351 = (0x17 * extract<7:0>(v15040))
  t1352 = (0x18 * extract<7:0>(v15040))
  t1353 = (0x19 * extract<7:0>(v15040))
  t1354 = (0x1a * extract<7:0>(v15040))
  t1355 = (0x1b * extract<7:0>(v15040))
  t1356 = (0x1c * extract<7:0>(v15040))
  t1357 = (0x1d * extract<7:0>(v15040))
  t1358 = (0x1e * extract<7:0>(v15040))
  t1359 = (0x1f * extract<7:0>(v15040))
  t1360 = (0x20 * extract<7:0>(v15040))
  t1361 = (0x21 * extract<7:0>(v15040))
  t1362 = (0x22 * extract<7:0>(v15040))
  t1363 = (0x23 * extract<7:0>(v15040))
  t1364 = (0x24 * extract<7:0>(v15040))
  t1365 = (0x25 * extract<7:0>(v15040))
  t1366 = (0x26 * extract<7:0>(v15040))
  t1367 = (0x27 * extract<7:0>(v15040))
  t1368 = (0x28 * extract<7:0>(v15040))
  t1369 = (0x29 * extract<7:0>(v15040))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c1ed26: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d9d952: mov rbp, rsp
    rbp = v2770;

    // 0x180d9d964: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180d9d973: mov rsi, rdx
    rsi = v2796;

    // 0x180d9d9a1: mov r13, rcx
    r13 = v2855;

    // 0x180d9d9ba: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180d9d9cc: setb bl
    rbx = t1;

    // 0x180d9d9dc: mov r8, r14
    r8 = v2889;

    // 0x180d9d9df: xor r8, rdi
    r8 = t2;

    // 0x180d9d9e2: imul r8, rdi
    r8 = t3;

    // 0x180d9d9e6: mov rcx, r8
    rcx = v2918;

    // 0x180d9d9e9: shr rcx, 0x3c
    rcx = t4;

    // 0x180d9d9ed: mov rax, r8
    rax = v2918;

    // 0x180d9d9f0: shr rax, 0x20
    rax = t5;

    // 0x180d9d9f4: shr rax, cl
    rax = t6;

    // 0x180d9d9f7: xor rax, r8
    rax = t7;

    // 0x180d9d9fa: imul rax, rdi
    rax = t8;

    // 0x180d9da08: mov r8, r14
    r8 = v2889;

    // 0x180d9da0b: xor r8, rdi
    r8 = t9;

    // 0x180d9da0e: imul r8, rdi
    r8 = t10;

    // 0x180d9da12: mov rcx, r8
    rcx = v2969;

    // 0x180d9da15: shr rcx, 0x3c
    rcx = t11;

    // 0x180d9da19: mov r9, r8
    r9 = v2969;

    // 0x180d9da1c: shr r9, 0x20
    r9 = t12;

    // 0x180d9da20: shr r9, cl
    r9 = t13;

    // 0x180d9da23: xor r9, r8
    r9 = t14;

    // 0x180d9da26: imul r9, rdi
    r9 = t15;

    // 0x180d9da2a: xor r9, rax
    r9 = t16;

    // 0x180d9da37: xor r8, r9
    r8 = t17;

    // 0x180d9da44: mov r9, r14
    r9 = v2889;

    // 0x180d9da47: xor r9, rdi
    r9 = t18;

    // 0x180d9da4a: imul r9, rdi
    r9 = t19;

    // 0x180d9da4e: mov rcx, r9
    rcx = v3036;

    // 0x180d9da51: shr rcx, 0x3c
    rcx = t20;

    // 0x180d9da55: mov r10, r9
    r10 = v3036;

    // 0x180d9da58: shr r10, 0x20
    r10 = t21;

    // 0x180d9da5c: shr r10, cl
    r10 = t22;

    // 0x180d9da5f: xor r10, r9
    r10 = t23;

    // 0x180d9da62: imul r10, rdi
    r10 = t24;

    // 0x180d9da66: xor r10, rax
    r10 = t25;

    // 0x180d9da77: xor rcx, r10
    rcx = t26;

    // 0x180d9da7a: or bl, r13b
    rbx = t27;

    // 0x180d9da80: imul rsi, rdi
    rsi = v2800;

    // 0x180d9da86: or rcx, r8
    rcx = t28;

    // 0x180d9da89: sete bl
    rbx = t29;

    // 0x180d9da96: mov r9, r14
    r9 = v2889;

    // 0x180d9da99: xor r9, r8
    r9 = t30;

    // 0x180d9da9c: imul r9, r8
    r9 = t31;

    // 0x180d9daa0: mov rcx, r9
    rcx = v3143;

    // 0x180d9daa3: shr rcx, 0x3c
    rcx = t32;

    // 0x180d9daa7: mov r10, r9
    r10 = v3143;

    // 0x180d9daaa: shr r10, 0x20
    r10 = t33;

    // 0x180d9daae: shr r10, cl
    r10 = t34;

    // 0x180d9dab1: xor r10, r9
    r10 = t35;

    // 0x180d9dab4: imul r10, r8
    r10 = t36;

    // 0x180d9dab8: xor r10, rax
    r10 = t37;

    // 0x180d9dacd: sete cl
    rcx = t38;

    // 0x180d9dad0: and ecx, ebx
    rcx = t39;

    // 0x180d9dad2: mov rbx, rcx
    rbx = v3205;

    // 0x180d9dae9: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180d9daf1: mov r10, r11
    r10 = v2792;

    // 0x180d9dafb: mov r9, r11
    r9 = v2792;

    // 0x180d9dafe: sub r9, r8
    r9 = t40;

    // 0x180d9db01: add rcx, r9
    rcx = t41;

    // 0x180d9db0e: add r11, rcx
    r11 = t42;

    // 0x180d9db1b: imul rcx, rbx
    rcx = t43;

    // 0x180d9db1f: add rcx, qword ptr [r12 + 0x50]
    rcx = t44;

    // 0x180d9db2b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180d9db36: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d9db42: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d9db4e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d9db5a: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180d9db69: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180d9db78: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180d9db80: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d9db8f: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x180d9db9e: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d9dbad: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x180d9dbbc: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180d9dbd6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2876;

    // 0x180d9dbda: imul r11, rbx
    r11 = v3269;

    // 0x180d9dbde: mov r10, rdx
    r10 = v2796;

    // 0x180d9dbe1: sub r10, r8
    r10 = t45;

    // 0x180d9dbe4: mov rsi, r10
    rsi = v3468;

    // 0x180d9dbe7: sub rsi, r11
    rsi = t46;

    // 0x180d9dbea: add r11, r8
    r11 = t47;

    // 0x180d9dbed: mov rax, r13
    rax = v2857;

    // 0x180d9dbf4: imul rsi, r13
    rsi = v3478;

    // 0x180d9dc09: add r11, r9
    r11 = t48;

    // 0x180d9dc19: sub r11, rsi
    r11 = t49;

    // 0x180d9dc26: add r9, r11
    r9 = t50;

    // 0x180d9dc29: imul r9, rbx
    r9 = v3549;

    // 0x180d9dc2d: sub r10, rsi
    r10 = t51;

    // 0x180d9dc30: sub r10, r9
    r10 = t52;

    // 0x180d9dc3d: add r11, r10
    r11 = t53;

    // 0x180d9dc40: add rsi, r8
    rsi = t54;

    // 0x180d9dc43: add rsi, r9
    rsi = t55;

    // 0x180d9dc46: imul r11, rax
    r11 = v3579;

    // 0x180d9dc4a: add rsi, r11
    rsi = t56;

    // 0x180d9dc5a: mov r9, rcx
    r9 = v3380;

    // 0x180d9dc74: imul rax, rdi
    rax = v3655;

    // 0x180d9dc78: mov rcx, rax
    rcx = v3663;

    // 0x180d9dc9a: mov rdx, r10
    rdx = v3690;

    // 0x180d9dd00: mov r8, r14
    r8 = v2889;

    // 0x180d9dd03: and r8, rax
    r8 = t57;

    // 0x180d9dd06: lea r9, [r14 + 8]
    r9 = t58;

    // 0x180d9dd0a: and r9, rax
    r9 = t59;

    // 0x180d9dd0d: mov r13, r14
    r13 = v2889;

    // 0x180d9dd10: shr r13, 0x23
    r13 = t60;

    // 0x180d9dd17: adc r13d, 0
    r13 = t61;

    // 0x180d9dd1b: shl r13, 0x23
    r13 = t62;

    // 0x180d9dd1f: or r13, r9
    r13 = t63;

    // 0x180d9dd28: mov rax, r14
    rax = v2889;

    // 0x180d9dd2b: mov ebx, eax
    rbx = t64;

    // 0x180d9dd2d: and ebx, r11d
    rbx = t65;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    r8 = t66;

    // 0x180d9dd34: mov r9d, r8d
    r9 = t66;

    // 0x180d9dd37: and r9d, r11d
    r9 = t67;

    // 0x180d9dd3f: mov r11, r14
    r11 = v2889;

    // 0x180d9dd42: shr r11, 0x1e
    r11 = t68;

    // 0x180d9dd46: mov r14d, r11d
    r14 = t69;

    // 0x180d9dd49: and r14d, edi
    r14 = t70;

    // 0x180d9dd4f: adc r11d, 0
    r11 = t71;

    // 0x180d9dd53: mov ebx, r11d
    rbx = t71;

    // 0x180d9dd56: shl r11, 0x1e
    r11 = t72;

    // 0x180d9dd5a: or r9, r11
    r9 = t73;

    // 0x180d9dd5d: and ebx, edi
    rbx = t74;

    // 0x180d9dd5f: mov r11, rax
    r11 = v3909;

    // 0x180d9dd62: shr r11, 0x3c
    r11 = t75;

    // 0x180d9dd77: adc r11b, 0
    r11 = t76;

    // 0x180d9dd85: and rsi, r9
    rsi = t77;

    // 0x180d9dd88: movzx r9d, r11b
    r9 = t78;

    // 0x180d9dd8c: shl r9, 0x3c
    r9 = t79;

    // 0x180d9dd90: sub rsi, r13
    rsi = t80;

    // 0x180d9dd93: add rsi, r9
    rsi = t81;

    // 0x180d9dd96: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2876;

    // 0x180d9dd9a: imul rsi, rcx
    rsi = v4055;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    r8 = t82;

    // 0x180d9dda9: mov r9, rax
    r9 = v3909;

    // 0x180d9ddac: shr r9, 0x1f
    r9 = t83;

    // 0x180d9ddb6: setb bl
    rbx = t84;

    // 0x180d9ddb9: add r9d, ebx
    r9 = t85;

    // 0x180d9ddbc: mov r11, r9
    r11 = v4115;

    // 0x180d9ddbf: shl r11, 0x1f
    r11 = t86;

    // 0x180d9ddc3: or r8, r11
    r8 = t87;

    // 0x180d9ddc6: shr rax, 0x3e
    rax = t88;

    // 0x180d9ddd1: sete r9b
    r9 = t89;

    // 0x180d9ddd5: and bl, r9b
    rbx = t90;

    // 0x180d9ddd8: add bl, al
    rbx = t91;

    // 0x180d9dde4: and rax, r8
    rax = t92;

    // 0x180d9dde7: movzx r8d, bl
    r8 = t93;

    // 0x180d9ddeb: shl r8, 0x3e
    r8 = t94;

    // 0x180d9ddef: sub rax, r13
    rax = t95;

    // 0x180d9ddf2: add rax, r8
    rax = t96;

    // 0x180d9ddf5: sub rax, rsi
    rax = t97;

    // 0x180d9ddf8: mov r14, qword ptr [rbp - 0x68]
    r14 = v2857;

    // 0x180d9ddfc: imul rax, r14
    rax = v4206;

    // 0x180d9de00: add rax, rsi
    rax = t98;

    // 0x180d9de35: mov rbx, rcx
    rbx = v4063;

    // 0x180d9de38: imul r11, rcx
    r11 = v4278;

    // 0x180d9de5c: imul r8, r14
    r8 = v4319;

    // 0x180d9de80: mov r15, qword ptr [rbp - 0x38]
    r15 = v3380;

    // 0x180d9de8a: mov rax, qword ptr [rbp - 0x58]
    rax = v3686;

    // 0x180d9de92: add r11, r9
    r11 = v4376;

    // 0x180d9de99: mov r9, qword ptr [rbp - 0x80]
    r9 = v3511;

    // 0x180d9de9d: mov r8, r9
    r8 = v4409;

    // 0x180d9deb0: mov r11, rdi
    r11 = v4017;

    // 0x180d9deb3: mov rsi, rdi
    rsi = v4017;

    // 0x180d9deb6: sub rsi, r9
    rsi = v4432;

    // 0x180d9deb9: mov rdi, r9
    rdi = v4409;

    // 0x180d9debf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4220;

    // 0x180d9dec3: add r13, rcx
    r13 = t99;

    // 0x180d9deca: neg rcx
    rcx = t100;

    // 0x180d9ded5: mov r13, rax
    r13 = v4384;

    // 0x180d9ded8: mov rax, r11
    rax = v4430;

    // 0x180d9def6: or rax, rsi
    rax = v4444;

    // 0x180d9def9: mov rsi, rax
    rsi = v4560;

    // 0x180d9df06: sub r10, rax
    r10 = v4580;

    // 0x180d9df1d: sub r12, rsi
    r12 = v3746;

    // 0x180d9df20: imul r12, rbx
    r12 = v4617;

    // 0x180d9df24: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x180d9df2b: sub rcx, rsi
    rcx = v4629;

    // 0x180d9df34: add rsi, r12
    rsi = v4625;

    // 0x180d9df37: imul rcx, r14
    rcx = v4639;

    // 0x180d9df45: add rax, rsi
    rax = v4667;

    // 0x180d9df59: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3909;

    // 0x180d9df5d: xor rdi, rsi
    rdi = t101;

    // 0x180d9df60: imul rdi, rsi
    rdi = t102;

    // 0x180d9df64: mov rcx, rdi
    rcx = v4717;

    // 0x180d9df67: shr rcx, 0x3c
    rcx = t103;

    // 0x180d9df6b: mov rax, rdi
    rax = v4717;

    // 0x180d9df6e: shr rax, 0x20
    rax = t104;

    // 0x180d9df72: shr rax, cl
    rax = t105;

    // 0x180d9df75: xor rax, rdi
    rax = t106;

    // 0x180d9df82: mov r9, r11
    r9 = v4430;

    // 0x180d9df85: xor r9, r8
    r9 = v4753;

    // 0x180d9df8c: mov rcx, r9
    rcx = v4764;

    // 0x180d9df93: mov rdi, r9
    rdi = v4764;

    // 0x180d9df9d: imul rax, rsi
    rax = t107;

    // 0x180d9dfa1: xor rax, qword ptr [rbp - 0x40]
    rax = t108;

    // 0x180d9dfa5: mov r10, rax
    r10 = v4797;

    // 0x180d9dfc0: mov r8, r11
    r8 = v4430;

    // 0x180d9dfc3: xor r8, rsi
    r8 = v4828;

    // 0x180d9dfca: mov rcx, r8
    rcx = v4839;

    // 0x180d9dfd1: mov rax, r8
    rax = v4839;

    // 0x180d9dfef: mov r8, r11
    r8 = v4430;

    // 0x180d9dff2: xor r8, rsi
    r8 = v4886;

    // 0x180d9dff9: mov rcx, r8
    rcx = v4897;

    // 0x180d9e000: mov r9, r8
    r9 = v4897;

    // 0x180d9e017: mov r15, rcx
    r15 = v4928;

    // 0x180d9e038: mov r8, rcx
    r8 = v4968;

    // 0x180d9e04c: add rdi, r10
    rdi = t109;

    // 0x180d9e04f: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t110;

    // 0x180d9e057: mov r9, rbx
    r9 = v4286;

    // 0x180d9e05d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2794;

    // 0x180d9e06d: sub rsi, rdi
    rsi = t111;

    // 0x180d9e077: imul rsi, rcx
    rsi = v5017;

    // 0x180d9e07b: mov rcx, r15
    rcx = v4935;

    // 0x180d9e092: mov r10, r11
    r10 = v4430;

    // 0x180d9e09c: xor r10, r9
    r10 = v5060;

    // 0x180d9e0a3: mov rcx, r10
    rcx = v5082;

    // 0x180d9e0aa: mov r12, r10
    r12 = v5082;

    // 0x180d9e0e3: mov r10, r9
    r10 = v5155;

    // 0x180d9e0f4: mov r9, r11
    r9 = v4430;

    // 0x180d9e0f7: xor r9, r8
    r9 = v5175;

    // 0x180d9e0fe: mov rcx, r9
    rcx = v5186;

    // 0x180d9e105: mov r12, r9
    r12 = v5186;

    // 0x180d9e119: add rsi, rdi
    rsi = t112;

    // 0x180d9e11c: sub r12, rsi
    r12 = t113;

    // 0x180d9e129: add r15, r12
    r15 = t114;

    // 0x180d9e13a: mov r9, qword ptr [rbp - 0x90]
    r9 = v3408;

    // 0x180d9e141: mov r8, r9
    r8 = v5265;

    // 0x180d9e144: xor r8, rdi
    r8 = t115;

    // 0x180d9e147: imul r8, rdi
    r8 = t116;

    // 0x180d9e14b: mov rcx, r8
    rcx = v5276;

    // 0x180d9e14e: shr rcx, 0x3c
    rcx = t117;

    // 0x180d9e152: mov rax, r8
    rax = v5276;

    // 0x180d9e155: shr rax, 0x20
    rax = t118;

    // 0x180d9e159: shr rax, cl
    rax = t119;

    // 0x180d9e15c: add r15, rsi
    r15 = v5233;

    // 0x180d9e15f: xor rax, r8
    rax = t120;

    // 0x180d9e162: imul rax, rdi
    rax = t121;

    // 0x180d9e170: mov rdi, r9
    rdi = v5265;

    // 0x180d9e173: mov r11, r9
    r11 = v5265;

    // 0x180d9e176: xor rdi, rsi
    rdi = t122;

    // 0x180d9e179: imul rdi, rsi
    rdi = t123;

    // 0x180d9e17d: mov rcx, rdi
    rcx = v5337;

    // 0x180d9e180: shr rcx, 0x3c
    rcx = t124;

    // 0x180d9e184: mov r8, rdi
    r8 = v5337;

    // 0x180d9e187: shr r8, 0x20
    r8 = t125;

    // 0x180d9e18b: shr r8, cl
    r8 = t126;

    // 0x180d9e18e: xor r8, rdi
    r8 = t127;

    // 0x180d9e191: imul r8, rsi
    r8 = t128;

    // 0x180d9e1a4: sub rsi, r15
    rsi = t129;

    // 0x180d9e1b1: imul rsi, rcx
    rsi = v5388;

    // 0x180d9e1b5: mov r12, rsi
    r12 = v5409;

    // 0x180d9e1b8: xor r8, rax
    r8 = t130;

    // 0x180d9e1c7: xor rsi, r8
    rsi = t131;

    // 0x180d9e1ca: setne cl
    rcx = t132;

    // 0x180d9e1db: mov r8, r9
    r8 = v5265;

    // 0x180d9e1de: xor r8, rdi
    r8 = t133;

    // 0x180d9e1e1: imul r8, rdi
    r8 = t134;

    // 0x180d9e1e5: mov rcx, r8
    rcx = v5462;

    // 0x180d9e1e8: shr rcx, 0x3c
    rcx = t135;

    // 0x180d9e1ec: mov r9, r8
    r9 = v5462;

    // 0x180d9e1ef: shr r9, 0x20
    r9 = t136;

    // 0x180d9e1f3: shr r9, cl
    r9 = t137;

    // 0x180d9e1f6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3765;

    // 0x180d9e1fa: mov r10, qword ptr [rbp - 0x48]
    r10 = v3780;

    // 0x180d9e202: xor r9, r8
    r9 = t138;

    // 0x180d9e205: imul r9, rdi
    r9 = t139;

    // 0x180d9e209: xor r9, rax
    r9 = t140;

    // 0x180d9e218: xor rcx, r9
    rcx = t141;

    // 0x180d9e21b: setne dl
    rdx = t142;

    // 0x180d9e225: or rcx, rsi
    rcx = t143;

    // 0x180d9e228: sete dl
    rdx = t144;

    // 0x180d9e22b: and dl, r14b
    rdx = t145;

    // 0x180d9e238: mov rdi, r11
    rdi = v5328;

    // 0x180d9e23b: xor rdi, rsi
    rdi = t146;

    // 0x180d9e23e: imul rdi, rsi
    rdi = t147;

    // 0x180d9e242: mov rcx, rdi
    rcx = v5576;

    // 0x180d9e245: shr rcx, 0x3c
    rcx = t148;

    // 0x180d9e249: mov r8, rdi
    r8 = v5576;

    // 0x180d9e24c: shr r8, 0x20
    r8 = t149;

    // 0x180d9e250: shr r8, cl
    r8 = t150;

    // 0x180d9e253: xor r8, rdi
    r8 = t151;

    // 0x180d9e256: imul r8, rsi
    r8 = t152;

    // 0x180d9e25a: xor r8, rax
    r8 = t153;

    // 0x180d9e26c: setne sil
    rsi = t154;

    // 0x180d9e27c: sete sil
    rsi = t155;

    // 0x180d9e280: movzx ecx, dl
    rcx = t156;

    // 0x180d9e283: and esi, ecx
    rsi = t157;

    // 0x180d9e285: mov r9, rsi
    r9 = v5662;

    // 0x180d9e299: mov rsi, r11
    rsi = v5328;

    // 0x180d9e29c: xor rsi, rdx
    rsi = t158;

    // 0x180d9e29f: imul rsi, rdx
    rsi = t159;

    // 0x180d9e2a3: mov rcx, rsi
    rcx = v5693;

    // 0x180d9e2a6: shr rcx, 0x3c
    rcx = t160;

    // 0x180d9e2aa: mov rdi, rsi
    rdi = v5693;

    // 0x180d9e2ad: shr rdi, 0x20
    rdi = t161;

    // 0x180d9e2b1: shr rdi, cl
    rdi = t162;

    // 0x180d9e2b4: xor rdi, rsi
    rdi = t163;

    // 0x180d9e2b7: imul rdi, rdx
    rdi = t164;

    // 0x180d9e2bb: xor rdi, rax
    rdi = t165;

    // 0x180d9e2c2: mov rax, rdi
    rax = v5733;

    // 0x180d9e2c5: sub rax, r15
    rax = t166;

    // 0x180d9e2cf: sub rax, r12
    rax = t167;

    // 0x180d9e2dc: add r11, rax
    r11 = t168;

    // 0x180d9e2e9: mov r14, qword ptr [rbp - 0x98]
    r14 = v3434;

    // 0x180d9e2f0: mov rsi, r14
    rsi = v5792;

    // 0x180d9e2f3: xor rsi, rax
    rsi = v5790;

    // 0x180d9e2fa: mov rcx, rsi
    rcx = v5803;

    // 0x180d9e301: mov rdx, rsi
    rdx = v5803;

    // 0x180d9e318: mov r8, r14
    r8 = v5792;

    // 0x180d9e31b: xor r8, rsi
    r8 = v5839;

    // 0x180d9e322: mov rcx, r8
    rcx = v5850;

    // 0x180d9e329: mov rdi, r8
    rdi = v5850;

    // 0x180d9e33e: imul r11, r9
    r11 = t169;

    // 0x180d9e342: mov rsi, rbx
    rsi = v5006;

    // 0x180d9e34c: mov r10, r13
    r10 = v4495;

    // 0x180d9e355: lea r8, [r12 + r11]
    r8 = t170;

    // 0x180d9e359: add r8, r15
    r8 = t171;

    // 0x180d9e366: sub r9, r8
    r9 = t172;

    // 0x180d9e397: mov rax, r14
    rax = v5792;

    // 0x180d9e39a: xor rax, r10
    rax = v5994;

    // 0x180d9e3a1: mov rcx, rax
    rcx = v6005;

    // 0x180d9e3a8: mov rdi, rax
    rdi = v6005;

    // 0x180d9e3cb: mov rax, qword ptr [rbp - 0x60]
    rax = v4453;

    // 0x180d9e3cf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4480;

    // 0x180d9e3e8: mov rdi, r14
    rdi = v5792;

    // 0x180d9e3eb: mov rax, r14
    rax = v5792;

    // 0x180d9e3ee: xor rax, r10
    rax = v6088;

    // 0x180d9e3f5: mov rcx, rax
    rcx = v6101;

    // 0x180d9e3fc: mov r14, rax
    r14 = v6101;

    // 0x180d9e410: mov r12, qword ptr [rbp - 0x30]
    r12 = v4390;

    // 0x180d9e414: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4687;

    // 0x180d9e450: xor rdi, rax
    rdi = v6193;

    // 0x180d9e457: mov rcx, rdi
    rcx = v6202;

    // 0x180d9e45e: mov r10, rdi
    r10 = v6202;

    // 0x180d9e472: sub r10, r15
    r10 = t173;

    // 0x180d9e475: sub r10, qword ptr [rbp - 0xc0]
    r10 = t174;

    // 0x180d9e47c: sub r10, r11
    r10 = t175;

    // 0x180d9e47f: sub r10, r9
    r10 = v6265;

    // 0x180d9e48c: add rax, r10
    rax = t176;

    // 0x180d9e48f: add r8, qword ptr [rbp - 0xb8]
    r8 = t177;

    // 0x180d9e496: add r8, r9
    r8 = v6291;

    // 0x180d9e4a3: add rcx, r8
    rcx = t178;

    // 0x180d9e4ae: add rcx, rax
    rcx = v6309;

    // 0x180d9e4bf: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x180d9e4c6: mov r9, qword ptr [rbp - 0x50]
    r9 = v3909;

    // 0x180d9e4ca: sub rcx, r9
    rcx = t179;

    // 0x180d9e4d7: add rax, rcx
    rax = t180;

    // 0x180d9e4da: mov r10, qword ptr [rbp - 0x38]
    r10 = v5155;

    // 0x180d9e4de: mov rcx, r10
    rcx = v6382;

    // 0x180d9e4e1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5025;

    // 0x180d9e4e5: or rcx, rsi
    rcx = v6386;

    // 0x180d9e4ec: imul rax, rcx
    rax = v6374;

    // 0x180d9e4f0: add rax, r9
    rax = t181;

    // 0x180d9e4f3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3421;

    // 0x180d9e4fa: sub r14, rax
    r14 = t182;

    // 0x180d9e4fd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5396;

    // 0x180d9e504: imul r14, rdi
    r14 = v6420;

    // 0x180d9e508: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3315;

    // 0x180d9e50f: sub rcx, rax
    rcx = t183;

    // 0x180d9e512: sub rcx, r14
    rcx = t184;

    // 0x180d9e515: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5662;

    // 0x180d9e51c: imul rcx, r11
    rcx = t185;

    // 0x180d9e520: mov rdx, rcx
    rdx = v6454;

    // 0x180d9e530: sub rcx, rax
    rcx = t186;

    // 0x180d9e533: sub rcx, r14
    rcx = t187;

    // 0x180d9e536: sub rcx, rdx
    rcx = t188;

    // 0x180d9e543: add r8, rcx
    r8 = t189;

    // 0x180d9e546: add r14, rax
    r14 = t190;

    // 0x180d9e549: add r14, rdx
    r14 = t191;

    // 0x180d9e54c: or r12, qword ptr [rbp - 0x48]
    r12 = v5944;

    // 0x180d9e554: add r14, r8
    r14 = v6511;

    // 0x180d9e557: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5640;

    // 0x180d9e55e: or rcx, qword ptr [rbp - 0x78]
    rcx = v6538;

    // 0x180d9e562: mov rax, qword ptr [rbp - 0xd8]
    rax = v5536;

    // 0x180d9e569: or rax, rcx
    rax = t192;

    // 0x180d9e56c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5438;

    // 0x180d9e570: or rcx, rax
    rcx = t193;

    // 0x180d9e573: mov rax, qword ptr [rbp - 0x118]
    rax = v3328;

    // 0x180d9e57a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6073;

    // 0x180d9e57e: sub rdx, rax
    rdx = t194;

    // 0x180d9e581: or rcx, r12
    rcx = v6558;

    // 0x180d9e584: imul rcx, rdx
    rcx = t195;

    // 0x180d9e588: add rcx, rax
    rcx = t196;

    // 0x180d9e58f: mov rcx, r9
    rcx = v6362;

    // 0x180d9e592: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3511;

    // 0x180d9e596: sub rcx, rdx
    rcx = v6607;

    // 0x180d9e599: mov rax, r10
    rax = v6382;

    // 0x180d9e59c: or rax, rdi
    rax = v6428;

    // 0x180d9e5a6: imul rax, rcx
    rax = v6611;

    // 0x180d9e5aa: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3341;

    // 0x180d9e5ae: sub rsi, rdx
    rsi = v6650;

    // 0x180d9e5b1: sub rsi, rax
    rsi = t197;

    // 0x180d9e5b4: sub rcx, rax
    rcx = t198;

    // 0x180d9e5b7: add rax, rdx
    rax = v6646;

    // 0x180d9e5ba: imul rsi, r11
    rsi = t199;

    // 0x180d9e5be: add rax, rsi
    rax = t200;

    // 0x180d9e5c1: sub rcx, rsi
    rcx = t201;

    // 0x180d9e5c8: add rcx, rax
    rcx = v6688;

    // 0x180d9e5e9: mov rax, qword ptr [rbp - 0xe8]
    rax = v5131;

    // 0x180d9e5f7: mov r10, qword ptr [rbp - 0x90]
    r10 = v3408;

    // 0x180d9e5fe: xor rcx, r10
    rcx = t202;

    // 0x180d9e601: mov r13, qword ptr [rbp - 0x130]
    r13 = v3354;

    // 0x180d9e608: mov r15, r13
    r15 = v6764;

    // 0x180d9e60b: sub r15, rcx
    r15 = t203;

    // 0x180d9e60e: mov rsi, r12
    rsi = v6519;

    // 0x180d9e611: or rsi, rdi
    rsi = v6428;

    // 0x180d9e614: or rsi, r11
    rsi = t204;

    // 0x180d9e64b: xor r9, r10
    r9 = t205;

    // 0x180d9e655: or rax, rsi
    rax = v6785;

    // 0x180d9e65c: imul r15, rax
    r15 = t206;

    // 0x180d9e660: add r15, rcx
    r15 = t207;

    // 0x180d9e663: sub rcx, r9
    rcx = t208;

    // 0x180d9e666: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6899;

    // 0x180d9e66b: add rcx, r9
    rcx = t209;

    // 0x180d9e66e: mov rax, r13
    rax = v6764;

    // 0x180d9e671: sub rax, rcx
    rax = t210;

    // 0x180d9e674: mov rdx, rax
    rdx = v6921;

    // 0x180d9e677: imul rdx, rdi
    rdx = v6929;

    // 0x180d9e67b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3382;

    // 0x180d9e682: sub rsi, rcx
    rsi = t211;

    // 0x180d9e685: sub rsi, rdx
    rsi = t212;

    // 0x180d9e688: sub rax, rdx
    rax = t213;

    // 0x180d9e68b: add rdx, rcx
    rdx = t214;

    // 0x180d9e68e: imul rsi, r11
    rsi = t215;

    // 0x180d9e692: mov r13, r11
    r13 = v6452;

    // 0x180d9e695: sub rax, rsi
    rax = t216;

    // 0x180d9e698: add rdx, rsi
    rdx = t217;

    // 0x180d9e69f: add rdx, rax
    rdx = v6983;

    // 0x180d9e6ac: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4430;

    // 0x180d9e6b3: mov rbx, rsi
    rbx = v7005;

    // 0x180d9e6b6: xor rbx, r9
    rbx = v7003;

    // 0x180d9e6bd: mov rcx, rbx
    rcx = v7016;

    // 0x180d9e6c4: mov r10, rbx
    r10 = v7016;

    // 0x180d9e6cb: shr r10, cl
    r10 = v7031;

    // 0x180d9e6d8: mov r8, rsi
    r8 = v7005;

    // 0x180d9e6db: xor r8, r11
    r8 = v7045;

    // 0x180d9e6e2: mov rcx, r8
    rcx = v7056;

    // 0x180d9e6e9: mov rax, r8
    rax = v7056;

    // 0x180d9e71b: mov r10, rsi
    r10 = v7005;

    // 0x180d9e71e: xor r10, r8
    r10 = v7123;

    // 0x180d9e725: mov rcx, r10
    rcx = v7134;

    // 0x180d9e72c: mov r11, r10
    r11 = v7134;

    // 0x180d9e757: mov r10, rsi
    r10 = v7005;

    // 0x180d9e75a: xor r10, r8
    r10 = v7190;

    // 0x180d9e761: mov rcx, r10
    rcx = v7201;

    // 0x180d9e768: mov r11, r10
    r11 = v7201;

    // 0x180d9e78c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3367;

    // 0x180d9e793: mov r9, rsi
    r9 = v7005;

    // 0x180d9e796: sub rcx, rsi
    rcx = v7264;

    // 0x180d9e799: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6869;

    // 0x180d9e79d: imul rcx, rdi
    rcx = t218;

    // 0x180d9e7a1: add rcx, rsi
    rcx = v7278;

    // 0x180d9e7a4: mov r11, qword ptr [rbp - 0x148]
    r11 = v3447;

    // 0x180d9e7ab: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3395;

    // 0x180d9e7b2: sub rsi, r11
    rsi = v7292;

    // 0x180d9e7b5: imul rsi, rdi
    rsi = t219;

    // 0x180d9e7b9: add rsi, r11
    rsi = v7302;

    // 0x180d9e7bc: mov r8, rsi
    r8 = v7306;

    // 0x180d9e7bf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x180d9e7c6: sub rsi, r11
    rsi = v7316;

    // 0x180d9e7cc: mov r10, qword ptr [rbp - 0x140]
    r10 = v2673;

    // 0x180d9e7d3: mov rax, qword ptr [rbp - 0x18]
    rax = v6332;

    // 0x180d9e7de: mov rax, qword ptr [rbp - 0x10]
    rax = v6588;

    // 0x180d9e7e6: mov rax, qword ptr [rbp - 0x50]
    rax = v6708;

    // 0x180d9e80d: setne al
    rax = t220;

    // 0x180d9e815: mov rcx, r9
    rcx = v7266;

    // 0x180d9e821: mov r8, r9
    r8 = v7266;

    // 0x180d9e82e: mov r14, rcx
    r14 = v7433;

    // 0x180d9e89f: imul rcx, rsi
    rcx = v7318;

    // 0x180d9e8a3: imul rax, rsi
    rax = v7318;

    // 0x180d9e8af: add r11, rcx
    r11 = v7681;

    // 0x180d9e8b5: add r11, rax
    r11 = v7701;

    // 0x180d9e8b8: sub rsi, rax
    rsi = v7709;

    // 0x180d9e8c0: add rsi, r11
    rsi = v7717;

    // 0x180d9e8ca: mov r8, qword ptr [rbp - 0x80]
    r8 = v3511;

    // 0x180d9e8d1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3421;

    // 0x180d9e8d8: sub rcx, rax
    rcx = v7760;

    // 0x180d9e8db: imul rcx, rdi
    rcx = t221;

    // 0x180d9e8df: add rcx, rax
    rcx = v7770;

    // 0x180d9e8e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3434;

    // 0x180d9e8f0: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4560;

    // 0x180d9e8f7: sub rcx, rsi
    rcx = v7793;

    // 0x180d9e8fa: mov rax, rcx
    rax = v7797;

    // 0x180d9e8fd: mov rdi, rcx
    rdi = v7797;

    // 0x180d9e900: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3205;

    // 0x180d9e90b: mov rcx, r8
    rcx = v7756;

    // 0x180d9e90e: sub rcx, rsi
    rcx = v7815;

    // 0x180d9e911: sub rcx, rax
    rcx = v7817;

    // 0x180d9e919: mov r8, rcx
    r8 = v7833;

    // 0x180d9e91c: add rcx, rax
    rcx = v7811;

    // 0x180d9e91f: add rsi, rcx
    rsi = v7839;

    // 0x180d9e922: sub rdi, rcx
    rdi = v7807;

    // 0x180d9e925: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5396;

    // 0x180d9e92c: or rcx, r13
    rcx = t222;

    // 0x180d9e933: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4598;

    // 0x180d9e93a: sub rcx, rax
    rcx = v7876;

    // 0x180d9e93d: sub rcx, r8
    rcx = v7878;

    // 0x180d9e940: add rsi, rdi
    rsi = v7872;

    // 0x180d9e943: sub rcx, rdi
    rcx = v7886;

    // 0x180d9e94a: add rcx, rsi
    rcx = v7894;

    // 0x180d9e954: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4797;

    // 0x180d9e95b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5733;

    // 0x180d9e95f: sub rsi, rcx
    rsi = t223;

    // 0x180d9e96c: add rax, rsi
    rax = t224;

    // 0x180d9e96f: add rcx, qword ptr [rbp - 0xb8]
    rcx = t225;

    // 0x180d9e976: mov rsi, rcx
    rsi = v7955;

    // 0x180d9e983: add rcx, rsi
    rcx = t226;

    // 0x180d9e986: imul rax, r13
    rax = t227;

    // 0x180d9e98a: add rcx, rax
    rcx = t228;

    // 0x180d9e99e: imul rcx, rdx
    rcx = t229;

    // 0x180d9e9ac: add rax, rcx
    rax = t230;

    // 0x180d9e9af: imul rax, qword ptr [rbp - 0x40]
    rax = v8006;

    // 0x180d9e9b4: sub rcx, rax
    rcx = t231;

    // 0x180d9e9c1: add rdx, rcx
    rdx = t232;

    // 0x180d9e9c4: imul rdx, qword ptr [rbp - 0x78]
    rdx = v8028;

    // 0x180d9e9c9: sub rcx, rdx
    rcx = t233;

    // 0x180d9e9d6: add rsi, rcx
    rsi = t234;

    // 0x180d9e9d9: imul rsi, r13
    rsi = t235;

    // 0x180d9e9dd: sub rcx, rsi
    rcx = t236;

    // 0x180d9e9ea: add rdi, rcx
    rdi = t237;

    // 0x180d9e9f2: sub rcx, rdi
    rcx = v8062;

    // 0x180d9e9ff: add r8, rcx
    r8 = t238;

    // 0x180d9ea07: add rax, qword ptr [rbp - 0x160]
    rax = t239;

    // 0x180d9ea0e: add rax, rdx
    rax = t240;

    // 0x180d9ea11: add rax, rsi
    rax = t241;

    // 0x180d9ea14: add rax, rdi
    rax = v8122;

    // 0x180d9ea17: add rax, r8
    rax = v8130;

    // 0x180d9ea24: add rcx, rax
    rcx = t242;

    // 0x180d9ea27: add rcx, qword ptr [rbp - 0x18]
    rcx = t243;

    // 0x180d9ea2b: mov r12, r10
    r12 = v7333;

    // 0x180d9ea35: pop rbp
    rbp = v2057;

    // 0x18039077d: mov rsp, r12
    rsp = v8164;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6530;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7359;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7372;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6891;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7282;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6995;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7314;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7737;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7774;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7914;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18006d4e4: mov r14, r8
    r14 = v8198;

    // 0x18006d4e7: mov r12, rdx
    r12 = v8208;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v8206;

    // 0x18006d4f7: mov rdi, r9
    rdi = v8220;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t244;

    // 0x18006d4fe: mov r8, rdi
    r8 = v8384;

    // 0x18006d501: shr r8, 0x20
    r8 = t245;

    // 0x18006d505: mov rcx, rdi
    rcx = v8384;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t246;

    // 0x18006d50c: shr r8, cl
    r8 = t247;

    // 0x18006d728: pop rbx
    rbx = v8226;

    // 0x18006d729: pop rbp
    rbp = v8248;

    // 0x18006d72a: pop rdi
    rdi = v8192;

    // 0x18006d72b: pop rsi
    rsi = v8234;

    // 0x18006d72c: pop r12
    r12 = v8228;

    // 0x18006d72e: pop r13
    r13 = v8238;

    // 0x18006d730: pop r14
    r14 = v8218;

    // 0x18006d732: pop r15
    r15 = v8214;

    // 0x180390143: pop rax
    rax = v8246;

    // 0x18039025e: pop rbx
    rbx = v8430;

    // 0x18039025f: pop rax
    rax = v8519;

    // 0x1803901b4: pop rax
    rax = v8646;

    // 0x18006b4e9: mov rax, qword ptr [r12]
    rax = v9073;

    // 0x180d9d952: mov rbp, rsp
    rbp = v9166;

    // 0x180d9d95c: mov r11, qword ptr [r12 + 0xf8]
    r11 = v8442;

    // 0x180d9d964: mov r15, qword ptr [r12 + 0x198]
    r15 = v9127;

    // 0x180d9d973: mov rsi, rdx
    rsi = v9192;

    // 0x180d9d9a1: mov r13, rcx
    r13 = v9251;

    // 0x180d9d9ba: mov r14, qword ptr [r12 + 8]
    r14 = v8436;

    // 0x180d9d9cc: setb bl
    rbx = t248;

    // 0x180d9d9dc: mov r8, r14
    r8 = v9285;

    // 0x180d9d9df: xor r8, rdi
    r8 = t249;

    // 0x180d9d9e2: imul r8, rdi
    r8 = t250;

    // 0x180d9d9e6: mov rcx, r8
    rcx = v9314;

    // 0x180d9d9e9: shr rcx, 0x3c
    rcx = t251;

    // 0x180d9d9ed: mov rax, r8
    rax = v9314;

    // 0x180d9d9f0: shr rax, 0x20
    rax = t252;

    // 0x180d9d9f4: shr rax, cl
    rax = t253;

    // 0x180d9d9f7: xor rax, r8
    rax = t254;

    // 0x180d9d9fa: imul rax, rdi
    rax = t255;

    // 0x180d9da08: mov r8, r14
    r8 = v9285;

    // 0x180d9da0b: xor r8, rdi
    r8 = t256;

    // 0x180d9da0e: imul r8, rdi
    r8 = t257;

    // 0x180d9da12: mov rcx, r8
    rcx = v9365;

    // 0x180d9da15: shr rcx, 0x3c
    rcx = t258;

    // 0x180d9da19: mov r9, r8
    r9 = v9365;

    // 0x180d9da1c: shr r9, 0x20
    r9 = t259;

    // 0x180d9da20: shr r9, cl
    r9 = t260;

    // 0x180d9da23: xor r9, r8
    r9 = t261;

    // 0x180d9da26: imul r9, rdi
    r9 = t262;

    // 0x180d9da2a: xor r9, rax
    r9 = t263;

    // 0x180d9da37: xor r8, r9
    r8 = t264;

    // 0x180d9da44: mov r9, r14
    r9 = v9285;

    // 0x180d9da47: xor r9, rdi
    r9 = t265;

    // 0x180d9da4a: imul r9, rdi
    r9 = t266;

    // 0x180d9da4e: mov rcx, r9
    rcx = v9432;

    // 0x180d9da51: shr rcx, 0x3c
    rcx = t267;

    // 0x180d9da55: mov r10, r9
    r10 = v9432;

    // 0x180d9da58: shr r10, 0x20
    r10 = t268;

    // 0x180d9da5c: shr r10, cl
    r10 = t269;

    // 0x180d9da5f: xor r10, r9
    r10 = t270;

    // 0x180d9da62: imul r10, rdi
    r10 = t271;

    // 0x180d9da66: xor r10, rax
    r10 = t272;

    // 0x180d9da77: xor rcx, r10
    rcx = t273;

    // 0x180d9da7a: or bl, r13b
    rbx = t274;

    // 0x180d9da80: imul rsi, rdi
    rsi = v9196;

    // 0x180d9da86: or rcx, r8
    rcx = t275;

    // 0x180d9da89: sete bl
    rbx = t276;

    // 0x180d9da96: mov r9, r14
    r9 = v9285;

    // 0x180d9da99: xor r9, r8
    r9 = t277;

    // 0x180d9da9c: imul r9, r8
    r9 = t278;

    // 0x180d9daa0: mov rcx, r9
    rcx = v9539;

    // 0x180d9daa3: shr rcx, 0x3c
    rcx = t279;

    // 0x180d9daa7: mov r10, r9
    r10 = v9539;

    // 0x180d9daaa: shr r10, 0x20
    r10 = t280;

    // 0x180d9daae: shr r10, cl
    r10 = t281;

    // 0x180d9dab1: xor r10, r9
    r10 = t282;

    // 0x180d9dab4: imul r10, r8
    r10 = t283;

    // 0x180d9dab8: xor r10, rax
    r10 = t284;

    // 0x180d9dacd: sete cl
    rcx = t285;

    // 0x180d9dad0: and ecx, ebx
    rcx = t286;

    // 0x180d9dad2: mov rbx, rcx
    rbx = v9601;

    // 0x180d9dae9: mov r8, qword ptr [r12 + 0x178]
    r8 = v8433;

    // 0x180d9daf1: mov r10, r11
    r10 = v9188;

    // 0x180d9dafb: mov r9, r11
    r9 = v9188;

    // 0x180d9dafe: sub r9, r8
    r9 = t287;

    // 0x180d9db01: add rcx, r9
    rcx = t288;

    // 0x180d9db0e: add r11, rcx
    r11 = t289;

    // 0x180d9db1b: imul rcx, rbx
    rcx = t290;

    // 0x180d9db1f: add rcx, qword ptr [r12 + 0x50]
    rcx = t291;

    // 0x180d9db2b: mov rcx, qword ptr [r12]
    rcx = v9106;

    // 0x180d9db36: mov rax, qword ptr [r12 + 0x38]
    rax = v8406;

    // 0x180d9db42: mov rax, qword ptr [r12 + 0x78]
    rax = v8399;

    // 0x180d9db4e: mov rax, qword ptr [r12 + 0x80]
    rax = v8380;

    // 0x180d9db5a: mov rax, qword ptr [r12 + 0xa0]
    rax = v8451;

    // 0x180d9db69: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v8448;

    // 0x180d9db78: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v8794;

    // 0x180d9db80: mov rax, qword ptr [r12 + 0xc8]
    rax = v8220;

    // 0x180d9db8f: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v8643;

    // 0x180d9db9e: mov rax, qword ptr [r12 + 0x120]
    rax = v8439;

    // 0x180d9dbad: mov rbx, qword ptr [r12 + 0x138]
    rbx = v8445;

    // 0x180d9dbbc: mov rax, qword ptr [r12 + 0x170]
    rax = v8807;

    // 0x180d9dbd6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9272;

    // 0x180d9dbda: imul r11, rbx
    r11 = v9665;

    // 0x180d9dbde: mov r10, rdx
    r10 = v9192;

    // 0x180d9dbe1: sub r10, r8
    r10 = t292;

    // 0x180d9dbe4: mov rsi, r10
    rsi = v9864;

    // 0x180d9dbe7: sub rsi, r11
    rsi = t293;

    // 0x180d9dbea: add r11, r8
    r11 = t294;

    // 0x180d9dbed: mov rax, r13
    rax = v9253;

    // 0x180d9dbf4: imul rsi, r13
    rsi = v9874;

    // 0x180d9dc09: add r11, r9
    r11 = t295;

    // 0x180d9dc19: sub r11, rsi
    r11 = t296;

    // 0x180d9dc26: add r9, r11
    r9 = t297;

    // 0x180d9dc29: imul r9, rbx
    r9 = v9945;

    // 0x180d9dc2d: sub r10, rsi
    r10 = t298;

    // 0x180d9dc30: sub r10, r9
    r10 = t299;

    // 0x180d9dc3d: add r11, r10
    r11 = t300;

    // 0x180d9dc40: add rsi, r8
    rsi = t301;

    // 0x180d9dc43: add rsi, r9
    rsi = t302;

    // 0x180d9dc46: imul r11, rax
    r11 = v9975;

    // 0x180d9dc4a: add rsi, r11
    rsi = t303;

    // 0x180d9dc5a: mov r9, rcx
    r9 = v9776;

    // 0x180d9dc74: imul rax, rdi
    rax = v10051;

    // 0x180d9dc78: mov rcx, rax
    rcx = v10059;

    // 0x180d9dc9a: mov rdx, r10
    rdx = v10086;

    // 0x180d9dccb: imul rdi, rax
    rdi = v10113;

    // 0x180d9dd00: mov r8, r14
    r8 = v9285;

    // 0x180d9dd03: and r8, rax
    r8 = t304;

    // 0x180d9dd06: lea r9, [r14 + 8]
    r9 = t305;

    // 0x180d9dd0a: and r9, rax
    r9 = t306;

    // 0x180d9dd0d: mov r13, r14
    r13 = v9285;

    // 0x180d9dd10: shr r13, 0x23
    r13 = t307;

    // 0x180d9dd17: adc r13d, 0
    r13 = t308;

    // 0x180d9dd1b: shl r13, 0x23
    r13 = t309;

    // 0x180d9dd1f: or r13, r9
    r13 = t310;

    // 0x180d9dd28: mov rax, r14
    rax = v9285;

    // 0x180d9dd2b: mov ebx, eax
    rbx = t311;

    // 0x180d9dd2d: and ebx, r11d
    rbx = t312;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    r8 = t313;

    // 0x180d9dd34: mov r9d, r8d
    r9 = t313;

    // 0x180d9dd37: and r9d, r11d
    r9 = t314;

    // 0x180d9dd3f: mov r11, r14
    r11 = v9285;

    // 0x180d9dd42: shr r11, 0x1e
    r11 = t315;

    // 0x180d9dd46: mov r14d, r11d
    r14 = t316;

    // 0x180d9dd49: and r14d, edi
    r14 = t317;

    // 0x180d9dd4f: adc r11d, 0
    r11 = t318;

    // 0x180d9dd53: mov ebx, r11d
    rbx = t318;

    // 0x180d9dd56: shl r11, 0x1e
    r11 = t319;

    // 0x180d9dd5a: or r9, r11
    r9 = t320;

    // 0x180d9dd5d: and ebx, edi
    rbx = t321;

    // 0x180d9dd5f: mov r11, rax
    r11 = v10305;

    // 0x180d9dd62: shr r11, 0x3c
    r11 = t322;

    // 0x180d9dd77: adc r11b, 0
    r11 = t323;

    // 0x180d9dd85: and rsi, r9
    rsi = t324;

    // 0x180d9dd88: movzx r9d, r11b
    r9 = t325;

    // 0x180d9dd8c: shl r9, 0x3c
    r9 = t326;

    // 0x180d9dd90: sub rsi, r13
    rsi = t327;

    // 0x180d9dd93: add rsi, r9
    rsi = t328;

    // 0x180d9dd96: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9272;

    // 0x180d9dd9a: imul rsi, rcx
    rsi = v10451;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    r8 = t329;

    // 0x180d9dda9: mov r9, rax
    r9 = v10305;

    // 0x180d9ddac: shr r9, 0x1f
    r9 = t330;

    // 0x180d9ddb6: setb bl
    rbx = t331;

    // 0x180d9ddb9: add r9d, ebx
    r9 = t332;

    // 0x180d9ddbc: mov r11, r9
    r11 = v10511;

    // 0x180d9ddbf: shl r11, 0x1f
    r11 = t333;

    // 0x180d9ddc3: or r8, r11
    r8 = t334;

    // 0x180d9ddc6: shr rax, 0x3e
    rax = t335;

    // 0x180d9ddd1: sete r9b
    r9 = t336;

    // 0x180d9ddd5: and bl, r9b
    rbx = t337;

    // 0x180d9ddd8: add bl, al
    rbx = t338;

    // 0x180d9dde4: and rax, r8
    rax = t339;

    // 0x180d9dde7: movzx r8d, bl
    r8 = t340;

    // 0x180d9ddeb: shl r8, 0x3e
    r8 = t341;

    // 0x180d9ddef: sub rax, r13
    rax = t342;

    // 0x180d9ddf2: add rax, r8
    rax = t343;

    // 0x180d9ddf5: sub rax, rsi
    rax = t344;

    // 0x180d9ddf8: mov r14, qword ptr [rbp - 0x68]
    r14 = v9253;

    // 0x180d9ddfc: imul rax, r14
    rax = v10602;

    // 0x180d9de00: add rax, rsi
    rax = t345;

    // 0x180d9de35: mov rbx, rcx
    rbx = v10459;

    // 0x180d9de38: imul r11, rcx
    r11 = v10674;

    // 0x180d9de5c: imul r8, r14
    r8 = v10715;

    // 0x180d9de80: mov r15, qword ptr [rbp - 0x38]
    r15 = v9776;

    // 0x180d9de8a: mov rax, qword ptr [rbp - 0x58]
    rax = v10082;

    // 0x180d9de8e: imul r9, rax
    r9 = v10754;

    // 0x180d9de99: mov r9, qword ptr [rbp - 0x80]
    r9 = v9907;

    // 0x180d9de9d: mov r8, r9
    r8 = v10805;

    // 0x180d9deb0: mov r11, rdi
    r11 = v10413;

    // 0x180d9deb3: mov rsi, rdi
    rsi = v10413;

    // 0x180d9deb6: sub rsi, r9
    rsi = v10828;

    // 0x180d9deb9: mov rdi, r9
    rdi = v10805;

    // 0x180d9debf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10616;

    // 0x180d9dec3: add r13, rcx
    r13 = t346;

    // 0x180d9deca: neg rcx
    rcx = t347;

    // 0x180d9decd: imul rcx, rax
    rcx = v10868;

    // 0x180d9ded5: mov r13, rax
    r13 = v10780;

    // 0x180d9ded8: mov rax, r11
    rax = v10826;

    // 0x180d9def6: or rax, rsi
    rax = v10840;

    // 0x180d9def9: mov rsi, rax
    rsi = v10956;

    // 0x180d9df06: sub r10, rax
    r10 = v10976;

    // 0x180d9df1d: sub r12, rsi
    r12 = v10142;

    // 0x180d9df20: imul r12, rbx
    r12 = v11013;

    // 0x180d9df24: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9188;

    // 0x180d9df2b: sub rcx, rsi
    rcx = v11025;

    // 0x180d9df34: add rsi, r12
    rsi = v11021;

    // 0x180d9df37: imul rcx, r14
    rcx = v11035;

    // 0x180d9df41: imul rax, r13
    rax = v11071;

    // 0x180d9df59: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10305;

    // 0x180d9df5d: xor rdi, rsi
    rdi = t348;

    // 0x180d9df60: imul rdi, rsi
    rdi = t349;

    // 0x180d9df64: mov rcx, rdi
    rcx = v11113;

    // 0x180d9df67: shr rcx, 0x3c
    rcx = t350;

    // 0x180d9df6b: mov rax, rdi
    rax = v11113;

    // 0x180d9df6e: shr rax, 0x20
    rax = t351;

    // 0x180d9df72: shr rax, cl
    rax = t352;

    // 0x180d9df75: xor rax, rdi
    rax = t353;

    // 0x180d9df82: mov r9, r11
    r9 = v10826;

    // 0x180d9df85: xor r9, r8
    r9 = v11149;

    // 0x180d9df8c: mov rcx, r9
    rcx = v11160;

    // 0x180d9df93: mov rdi, r9
    rdi = v11160;

    // 0x180d9df9d: imul rax, rsi
    rax = t354;

    // 0x180d9dfa1: xor rax, qword ptr [rbp - 0x40]
    rax = t355;

    // 0x180d9dfa5: mov r10, rax
    r10 = v11193;

    // 0x180d9dfc0: mov r8, r11
    r8 = v10826;

    // 0x180d9dfc3: xor r8, rsi
    r8 = v11224;

    // 0x180d9dfca: mov rcx, r8
    rcx = v11235;

    // 0x180d9dfd1: mov rax, r8
    rax = v11235;

    // 0x180d9dfef: mov r8, r11
    r8 = v10826;

    // 0x180d9dff2: xor r8, rsi
    r8 = v11282;

    // 0x180d9dff9: mov rcx, r8
    rcx = v11293;

    // 0x180d9e000: mov r9, r8
    r9 = v11293;

    // 0x180d9e017: mov r15, rcx
    r15 = v11324;

    // 0x180d9e038: mov r8, rcx
    r8 = v11364;

    // 0x180d9e04c: add rdi, r10
    rdi = t356;

    // 0x180d9e04f: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t357;

    // 0x180d9e057: mov r9, rbx
    r9 = v10682;

    // 0x180d9e05d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9190;

    // 0x180d9e06d: sub rsi, rdi
    rsi = t358;

    // 0x180d9e077: imul rsi, rcx
    rsi = v11413;

    // 0x180d9e07b: mov rcx, r15
    rcx = v11331;

    // 0x180d9e092: mov r10, r11
    r10 = v10826;

    // 0x180d9e09c: xor r10, r9
    r10 = v11456;

    // 0x180d9e0a3: mov rcx, r10
    rcx = v11478;

    // 0x180d9e0aa: mov r12, r10
    r12 = v11478;

    // 0x180d9e0e3: mov r10, r9
    r10 = v11551;

    // 0x180d9e0f4: mov r9, r11
    r9 = v10826;

    // 0x180d9e0f7: xor r9, r8
    r9 = v11571;

    // 0x180d9e0fe: mov rcx, r9
    rcx = v11582;

    // 0x180d9e105: mov r12, r9
    r12 = v11582;

    // 0x180d9e119: add rsi, rdi
    rsi = t359;

    // 0x180d9e11c: sub r12, rsi
    r12 = t360;

    // 0x180d9e129: add r15, r12
    r15 = t361;

    // 0x180d9e13a: mov r9, qword ptr [rbp - 0x90]
    r9 = v9804;

    // 0x180d9e141: mov r8, r9
    r8 = v11661;

    // 0x180d9e144: xor r8, rdi
    r8 = t362;

    // 0x180d9e147: imul r8, rdi
    r8 = t363;

    // 0x180d9e14b: mov rcx, r8
    rcx = v11672;

    // 0x180d9e14e: shr rcx, 0x3c
    rcx = t364;

    // 0x180d9e152: mov rax, r8
    rax = v11672;

    // 0x180d9e155: shr rax, 0x20
    rax = t365;

    // 0x180d9e159: shr rax, cl
    rax = t366;

    // 0x180d9e15c: add r15, rsi
    r15 = v11629;

    // 0x180d9e15f: xor rax, r8
    rax = t367;

    // 0x180d9e162: imul rax, rdi
    rax = t368;

    // 0x180d9e170: mov rdi, r9
    rdi = v11661;

    // 0x180d9e173: mov r11, r9
    r11 = v11661;

    // 0x180d9e176: xor rdi, rsi
    rdi = t369;

    // 0x180d9e179: imul rdi, rsi
    rdi = t370;

    // 0x180d9e17d: mov rcx, rdi
    rcx = v11733;

    // 0x180d9e180: shr rcx, 0x3c
    rcx = t371;

    // 0x180d9e184: mov r8, rdi
    r8 = v11733;

    // 0x180d9e187: shr r8, 0x20
    r8 = t372;

    // 0x180d9e18b: shr r8, cl
    r8 = t373;

    // 0x180d9e18e: xor r8, rdi
    r8 = t374;

    // 0x180d9e191: imul r8, rsi
    r8 = t375;

    // 0x180d9e1a4: sub rsi, r15
    rsi = t376;

    // 0x180d9e1b1: imul rsi, rcx
    rsi = v11784;

    // 0x180d9e1b5: mov r12, rsi
    r12 = v11805;

    // 0x180d9e1b8: xor r8, rax
    r8 = t377;

    // 0x180d9e1c7: xor rsi, r8
    rsi = t378;

    // 0x180d9e1ca: setne cl
    rcx = t379;

    // 0x180d9e1db: mov r8, r9
    r8 = v11661;

    // 0x180d9e1de: xor r8, rdi
    r8 = t380;

    // 0x180d9e1e1: imul r8, rdi
    r8 = t381;

    // 0x180d9e1e5: mov rcx, r8
    rcx = v11858;

    // 0x180d9e1e8: shr rcx, 0x3c
    rcx = t382;

    // 0x180d9e1ec: mov r9, r8
    r9 = v11858;

    // 0x180d9e1ef: shr r9, 0x20
    r9 = t383;

    // 0x180d9e1f3: shr r9, cl
    r9 = t384;

    // 0x180d9e1f6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10161;

    // 0x180d9e1fa: mov r10, qword ptr [rbp - 0x48]
    r10 = v10176;

    // 0x180d9e202: xor r9, r8
    r9 = t385;

    // 0x180d9e205: imul r9, rdi
    r9 = t386;

    // 0x180d9e209: xor r9, rax
    r9 = t387;

    // 0x180d9e218: xor rcx, r9
    rcx = t388;

    // 0x180d9e21b: setne dl
    rdx = t389;

    // 0x180d9e225: or rcx, rsi
    rcx = t390;

    // 0x180d9e228: sete dl
    rdx = t391;

    // 0x180d9e22b: and dl, r14b
    rdx = t392;

    // 0x180d9e238: mov rdi, r11
    rdi = v11724;

    // 0x180d9e23b: xor rdi, rsi
    rdi = t393;

    // 0x180d9e23e: imul rdi, rsi
    rdi = t394;

    // 0x180d9e242: mov rcx, rdi
    rcx = v11972;

    // 0x180d9e245: shr rcx, 0x3c
    rcx = t395;

    // 0x180d9e249: mov r8, rdi
    r8 = v11972;

    // 0x180d9e24c: shr r8, 0x20
    r8 = t396;

    // 0x180d9e250: shr r8, cl
    r8 = t397;

    // 0x180d9e253: xor r8, rdi
    r8 = t398;

    // 0x180d9e256: imul r8, rsi
    r8 = t399;

    // 0x180d9e25a: xor r8, rax
    r8 = t400;

    // 0x180d9e26c: setne sil
    rsi = t401;

    // 0x180d9e27c: sete sil
    rsi = t402;

    // 0x180d9e280: movzx ecx, dl
    rcx = t403;

    // 0x180d9e283: and esi, ecx
    rsi = t404;

    // 0x180d9e285: mov r9, rsi
    r9 = v12058;

    // 0x180d9e299: mov rsi, r11
    rsi = v11724;

    // 0x180d9e29c: xor rsi, rdx
    rsi = t405;

    // 0x180d9e29f: imul rsi, rdx
    rsi = t406;

    // 0x180d9e2a3: mov rcx, rsi
    rcx = v12089;

    // 0x180d9e2a6: shr rcx, 0x3c
    rcx = t407;

    // 0x180d9e2aa: mov rdi, rsi
    rdi = v12089;

    // 0x180d9e2ad: shr rdi, 0x20
    rdi = t408;

    // 0x180d9e2b1: shr rdi, cl
    rdi = t409;

    // 0x180d9e2b4: xor rdi, rsi
    rdi = t410;

    // 0x180d9e2b7: imul rdi, rdx
    rdi = t411;

    // 0x180d9e2bb: xor rdi, rax
    rdi = t412;

    // 0x180d9e2c2: mov rax, rdi
    rax = v12129;

    // 0x180d9e2c5: sub rax, r15
    rax = t413;

    // 0x180d9e2cf: sub rax, r12
    rax = t414;

    // 0x180d9e2dc: add r11, rax
    r11 = t415;

    // 0x180d9e2e9: mov r14, qword ptr [rbp - 0x98]
    r14 = v9830;

    // 0x180d9e2f0: mov rsi, r14
    rsi = v12188;

    // 0x180d9e2f3: xor rsi, rax
    rsi = v12186;

    // 0x180d9e2fa: mov rcx, rsi
    rcx = v12199;

    // 0x180d9e301: mov rdx, rsi
    rdx = v12199;

    // 0x180d9e318: mov r8, r14
    r8 = v12188;

    // 0x180d9e31b: xor r8, rsi
    r8 = v12235;

    // 0x180d9e322: mov rcx, r8
    rcx = v12246;

    // 0x180d9e329: mov rdi, r8
    rdi = v12246;

    // 0x180d9e33e: imul r11, r9
    r11 = t416;

    // 0x180d9e342: mov rsi, rbx
    rsi = v11402;

    // 0x180d9e34c: mov r10, r13
    r10 = v10891;

    // 0x180d9e355: lea r8, [r12 + r11]
    r8 = t417;

    // 0x180d9e359: add r8, r15
    r8 = t418;

    // 0x180d9e366: sub r9, r8
    r9 = t419;

    // 0x180d9e370: imul r9, rax
    r9 = v12332;

    // 0x180d9e397: mov rax, r14
    rax = v12188;

    // 0x180d9e39a: xor rax, r10
    rax = v12390;

    // 0x180d9e3a1: mov rcx, rax
    rcx = v12401;

    // 0x180d9e3a8: mov rdi, rax
    rdi = v12401;

    // 0x180d9e3cb: mov rax, qword ptr [rbp - 0x60]
    rax = v10849;

    // 0x180d9e3cf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10876;

    // 0x180d9e3e8: mov rdi, r14
    rdi = v12188;

    // 0x180d9e3eb: mov rax, r14
    rax = v12188;

    // 0x180d9e3ee: xor rax, r10
    rax = v12484;

    // 0x180d9e3f5: mov rcx, rax
    rcx = v12497;

    // 0x180d9e3fc: mov r14, rax
    r14 = v12497;

    // 0x180d9e410: mov r12, qword ptr [rbp - 0x30]
    r12 = v10786;

    // 0x180d9e414: mov r13, qword ptr [rbp - 0xe0]
    r13 = v11083;

    // 0x180d9e450: xor rdi, rax
    rdi = v12589;

    // 0x180d9e457: mov rcx, rdi
    rcx = v12598;

    // 0x180d9e45e: mov r10, rdi
    r10 = v12598;

    // 0x180d9e472: sub r10, r15
    r10 = t420;

    // 0x180d9e475: sub r10, qword ptr [rbp - 0xc0]
    r10 = t421;

    // 0x180d9e47c: sub r10, r11
    r10 = t422;

    // 0x180d9e47f: sub r10, r9
    r10 = t423;

    // 0x180d9e48c: add rax, r10
    rax = t424;

    // 0x180d9e48f: add r8, qword ptr [rbp - 0xb8]
    r8 = t425;

    // 0x180d9e496: add r8, r9
    r8 = t426;

    // 0x180d9e4a3: add rcx, r8
    rcx = t427;

    // 0x180d9e4ae: add rcx, rax
    rcx = v12705;

    // 0x180d9e4bf: mov r15, qword ptr [rbp - 0x20]
    r15 = v9190;

    // 0x180d9e4c6: mov r9, qword ptr [rbp - 0x50]
    r9 = v10305;

    // 0x180d9e4ca: sub rcx, r9
    rcx = t428;

    // 0x180d9e4d7: add rax, rcx
    rax = t429;

    // 0x180d9e4da: mov r10, qword ptr [rbp - 0x38]
    r10 = v11551;

    // 0x180d9e4de: mov rcx, r10
    rcx = v12778;

    // 0x180d9e4e1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11421;

    // 0x180d9e4e5: or rcx, rsi
    rcx = v12782;

    // 0x180d9e4ec: imul rax, rcx
    rax = v12770;

    // 0x180d9e4f0: add rax, r9
    rax = t430;

    // 0x180d9e4f3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v9817;

    // 0x180d9e4fa: sub r14, rax
    r14 = t431;

    // 0x180d9e4fd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11792;

    // 0x180d9e504: imul r14, rdi
    r14 = v12816;

    // 0x180d9e508: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9711;

    // 0x180d9e50f: sub rcx, rax
    rcx = t432;

    // 0x180d9e512: sub rcx, r14
    rcx = t433;

    // 0x180d9e515: mov r11, qword ptr [rbp - 0xc8]
    r11 = v12058;

    // 0x180d9e51c: imul rcx, r11
    rcx = t434;

    // 0x180d9e520: mov rdx, rcx
    rdx = v12850;

    // 0x180d9e530: sub rcx, rax
    rcx = t435;

    // 0x180d9e533: sub rcx, r14
    rcx = t436;

    // 0x180d9e536: sub rcx, rdx
    rcx = t437;

    // 0x180d9e543: add r8, rcx
    r8 = t438;

    // 0x180d9e546: add r14, rax
    r14 = t439;

    // 0x180d9e549: add r14, rdx
    r14 = t440;

    // 0x180d9e54c: or r12, qword ptr [rbp - 0x48]
    r12 = v12340;

    // 0x180d9e550: imul r8, r12
    r8 = v12891;

    // 0x180d9e554: add r14, r8
    r14 = t441;

    // 0x180d9e557: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12036;

    // 0x180d9e55e: or rcx, qword ptr [rbp - 0x78]
    rcx = v12934;

    // 0x180d9e562: mov rax, qword ptr [rbp - 0xd8]
    rax = v11932;

    // 0x180d9e569: or rax, rcx
    rax = t442;

    // 0x180d9e56c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11834;

    // 0x180d9e570: or rcx, rax
    rcx = t443;

    // 0x180d9e573: mov rax, qword ptr [rbp - 0x118]
    rax = v9724;

    // 0x180d9e57a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12469;

    // 0x180d9e57e: sub rdx, rax
    rdx = t444;

    // 0x180d9e581: or rcx, r12
    rcx = t445;

    // 0x180d9e584: imul rcx, rdx
    rcx = t446;

    // 0x180d9e588: add rcx, rax
    rcx = t447;

    // 0x180d9e58f: mov rcx, r9
    rcx = v12758;

    // 0x180d9e592: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9907;

    // 0x180d9e596: sub rcx, rdx
    rcx = v13003;

    // 0x180d9e599: mov rax, r10
    rax = v12778;

    // 0x180d9e59c: or rax, rdi
    rax = v12824;

    // 0x180d9e5a6: imul rax, rcx
    rax = v13007;

    // 0x180d9e5aa: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9737;

    // 0x180d9e5ae: sub rsi, rdx
    rsi = v13046;

    // 0x180d9e5b1: sub rsi, rax
    rsi = t448;

    // 0x180d9e5b4: sub rcx, rax
    rcx = t449;

    // 0x180d9e5b7: add rax, rdx
    rax = v13042;

    // 0x180d9e5ba: imul rsi, r11
    rsi = t450;

    // 0x180d9e5be: add rax, rsi
    rax = t451;

    // 0x180d9e5c1: sub rcx, rsi
    rcx = t452;

    // 0x180d9e5c4: imul rcx, r12
    rcx = v13092;

    // 0x180d9e5c8: add rcx, rax
    rcx = t453;

    // 0x180d9e5e9: mov rax, qword ptr [rbp - 0xe8]
    rax = v11527;

    // 0x180d9e5f7: mov r10, qword ptr [rbp - 0x90]
    r10 = v9804;

    // 0x180d9e5fe: xor rcx, r10
    rcx = t454;

    // 0x180d9e601: mov r13, qword ptr [rbp - 0x130]
    r13 = v9750;

    // 0x180d9e608: mov r15, r13
    r15 = v13160;

    // 0x180d9e60b: sub r15, rcx
    r15 = t455;

    // 0x180d9e60e: mov rsi, r12
    rsi = v12915;

    // 0x180d9e614: or rsi, r11
    rsi = t456;

    // 0x180d9e64b: xor r9, r10
    r9 = t457;

    // 0x180d9e655: or rax, rsi
    rax = v13181;

    // 0x180d9e65c: imul r15, rax
    r15 = t458;

    // 0x180d9e660: add r15, rcx
    r15 = t459;

    // 0x180d9e663: sub rcx, r9
    rcx = t460;

    // 0x180d9e666: imul rcx, qword ptr [rbp - 0x30]
    rcx = v13295;

    // 0x180d9e66b: add rcx, r9
    rcx = t461;

    // 0x180d9e66e: mov rax, r13
    rax = v13160;

    // 0x180d9e671: sub rax, rcx
    rax = t462;

    // 0x180d9e674: mov rdx, rax
    rdx = v13317;

    // 0x180d9e677: imul rdx, rdi
    rdx = v13325;

    // 0x180d9e67b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9778;

    // 0x180d9e682: sub rsi, rcx
    rsi = t463;

    // 0x180d9e685: sub rsi, rdx
    rsi = t464;

    // 0x180d9e688: sub rax, rdx
    rax = t465;

    // 0x180d9e68b: add rdx, rcx
    rdx = t466;

    // 0x180d9e68e: imul rsi, r11
    rsi = t467;

    // 0x180d9e692: mov r13, r11
    r13 = v12848;

    // 0x180d9e695: sub rax, rsi
    rax = t468;

    // 0x180d9e698: add rdx, rsi
    rdx = t469;

    // 0x180d9e69b: imul rax, r12
    rax = v13371;

    // 0x180d9e69f: add rdx, rax
    rdx = t470;

    // 0x180d9e6ac: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10826;

    // 0x180d9e6b3: mov rbx, rsi
    rbx = v13401;

    // 0x180d9e6b6: xor rbx, r9
    rbx = v13399;

    // 0x180d9e6bd: mov rcx, rbx
    rcx = v13412;

    // 0x180d9e6c4: mov r10, rbx
    r10 = v13412;

    // 0x180d9e6cb: shr r10, cl
    r10 = v13427;

    // 0x180d9e6d8: mov r8, rsi
    r8 = v13401;

    // 0x180d9e6db: xor r8, r11
    r8 = v13441;

    // 0x180d9e6e2: mov rcx, r8
    rcx = v13452;

    // 0x180d9e6e9: mov rax, r8
    rax = v13452;

    // 0x180d9e71b: mov r10, rsi
    r10 = v13401;

    // 0x180d9e71e: xor r10, r8
    r10 = v13519;

    // 0x180d9e725: mov rcx, r10
    rcx = v13530;

    // 0x180d9e72c: mov r11, r10
    r11 = v13530;

    // 0x180d9e757: mov r10, rsi
    r10 = v13401;

    // 0x180d9e75a: xor r10, r8
    r10 = v13586;

    // 0x180d9e761: mov rcx, r10
    rcx = v13597;

    // 0x180d9e768: mov r11, r10
    r11 = v13597;

    // 0x180d9e78c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v9763;

    // 0x180d9e793: mov r9, rsi
    r9 = v13401;

    // 0x180d9e796: sub rcx, rsi
    rcx = v13660;

    // 0x180d9e799: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13265;

    // 0x180d9e79d: imul rcx, rdi
    rcx = t471;

    // 0x180d9e7a1: add rcx, rsi
    rcx = v13674;

    // 0x180d9e7a4: mov r11, qword ptr [rbp - 0x148]
    r11 = v9843;

    // 0x180d9e7ab: mov rsi, qword ptr [rbp - 0x158]
    rsi = v9791;

    // 0x180d9e7b2: sub rsi, r11
    rsi = v13688;

    // 0x180d9e7b5: imul rsi, rdi
    rsi = t472;

    // 0x180d9e7b9: add rsi, r11
    rsi = v13698;

    // 0x180d9e7bc: mov r8, rsi
    r8 = v13702;

    // 0x180d9e7bf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9188;

    // 0x180d9e7c6: sub rsi, r11
    rsi = v13712;

    // 0x180d9e7cc: mov r10, qword ptr [rbp - 0x140]
    r10 = v9069;

    // 0x180d9e7d3: mov rax, qword ptr [rbp - 0x18]
    rax = v12728;

    // 0x180d9e7de: mov rax, qword ptr [rbp - 0x10]
    rax = v12984;

    // 0x180d9e7e6: mov rax, qword ptr [rbp - 0x50]
    rax = v13104;

    // 0x180d9e80d: setne al
    rax = t473;

    // 0x180d9e815: mov rcx, r9
    rcx = v13662;

    // 0x180d9e821: mov r8, r9
    r8 = v13662;

    // 0x180d9e82e: mov r14, rcx
    r14 = v13829;

    // 0x180d9e89f: imul rcx, rsi
    rcx = v13714;

    // 0x180d9e8a3: imul rax, rsi
    rax = v13714;

    // 0x180d9e8af: add r11, rcx
    r11 = v14077;

    // 0x180d9e8b5: add r11, rax
    r11 = v14097;

    // 0x180d9e8b8: sub rsi, rax
    rsi = v14105;

    // 0x180d9e8c0: add rsi, r11
    rsi = v14113;

    // 0x180d9e8ca: mov r8, qword ptr [rbp - 0x80]
    r8 = v9907;

    // 0x180d9e8d1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9817;

    // 0x180d9e8d8: sub rcx, rax
    rcx = v14156;

    // 0x180d9e8db: imul rcx, rdi
    rcx = t474;

    // 0x180d9e8df: add rcx, rax
    rcx = v14166;

    // 0x180d9e8e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9830;

    // 0x180d9e8f0: mov rsi, qword ptr [rbp - 0x120]
    rsi = v10956;

    // 0x180d9e8f7: sub rcx, rsi
    rcx = v14189;

    // 0x180d9e8fa: mov rax, rcx
    rax = v14193;

    // 0x180d9e8fd: mov rdi, rcx
    rdi = v14193;

    // 0x180d9e900: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9601;

    // 0x180d9e90b: mov rcx, r8
    rcx = v14152;

    // 0x180d9e90e: sub rcx, rsi
    rcx = v14211;

    // 0x180d9e911: sub rcx, rax
    rcx = v14213;

    // 0x180d9e919: mov r8, rcx
    r8 = v14229;

    // 0x180d9e91c: add rcx, rax
    rcx = v14207;

    // 0x180d9e91f: add rsi, rcx
    rsi = v14235;

    // 0x180d9e922: sub rdi, rcx
    rdi = v14203;

    // 0x180d9e925: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11792;

    // 0x180d9e92c: or rcx, r13
    rcx = t475;

    // 0x180d9e933: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10994;

    // 0x180d9e93a: sub rcx, rax
    rcx = v14272;

    // 0x180d9e93d: sub rcx, r8
    rcx = v14274;

    // 0x180d9e940: add rsi, rdi
    rsi = v14268;

    // 0x180d9e943: sub rcx, rdi
    rcx = v14282;

    // 0x180d9e946: imul rcx, r12
    rcx = v14298;

    // 0x180d9e94a: add rcx, rsi
    rcx = v14306;

    // 0x180d9e954: mov rcx, qword ptr [rbp - 0x108]
    rcx = v11193;

    // 0x180d9e95b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12129;

    // 0x180d9e95f: sub rsi, rcx
    rsi = t476;

    // 0x180d9e96c: add rax, rsi
    rax = t477;

    // 0x180d9e96f: add rcx, qword ptr [rbp - 0xb8]
    rcx = t478;

    // 0x180d9e976: mov rsi, rcx
    rsi = v14351;

    // 0x180d9e983: add rcx, rsi
    rcx = t479;

    // 0x180d9e986: imul rax, r13
    rax = t480;

    // 0x180d9e98a: add rcx, rax
    rcx = t481;

    // 0x180d9e99e: imul rcx, rdx
    rcx = t482;

    // 0x180d9e9ac: add rax, rcx
    rax = t483;

    // 0x180d9e9af: imul rax, qword ptr [rbp - 0x40]
    rax = v14402;

    // 0x180d9e9b4: sub rcx, rax
    rcx = t484;

    // 0x180d9e9c1: add rdx, rcx
    rdx = t485;

    // 0x180d9e9c4: imul rdx, qword ptr [rbp - 0x78]
    rdx = v14424;

    // 0x180d9e9c9: sub rcx, rdx
    rcx = t486;

    // 0x180d9e9d6: add rsi, rcx
    rsi = t487;

    // 0x180d9e9d9: imul rsi, r13
    rsi = t488;

    // 0x180d9e9dd: sub rcx, rsi
    rcx = t489;

    // 0x180d9e9ea: add rdi, rcx
    rdi = t490;

    // 0x180d9e9ed: imul rdi, qword ptr [rbp - 0x48]
    rdi = v14468;

    // 0x180d9e9f2: sub rcx, rdi
    rcx = t491;

    // 0x180d9e9ff: add r8, rcx
    r8 = t492;

    // 0x180d9ea07: add rax, qword ptr [rbp - 0x160]
    rax = t493;

    // 0x180d9ea0e: add rax, rdx
    rax = t494;

    // 0x180d9ea11: add rax, rsi
    rax = t495;

    // 0x180d9ea14: add rax, rdi
    rax = t496;

    // 0x180d9ea17: add rax, r8
    rax = v14526;

    // 0x180d9ea24: add rcx, rax
    rcx = t497;

    // 0x180d9ea27: add rcx, qword ptr [rbp - 0x18]
    rcx = t498;

    // 0x180d9ea2b: mov r12, r10
    r12 = v13729;

    // 0x180d9ea35: pop rbp
    rbp = v8433;

    // 0x1803f64a7: mov rsp, r12
    rsp = v14560;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8436;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12926;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13755;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13768;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8210;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13287;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13678;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13391;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13710;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14133;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8439;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14170;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14310;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8433;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8252;

    // 0x18006d4e4: mov r14, r8
    r14 = v14594;

    // 0x18006d4e7: mov r12, rdx
    r12 = v14604;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v14602;

    // 0x18006d4f7: mov rdi, r9
    rdi = v14616;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t499;

    // 0x18006d4fe: mov r8, rdi
    r8 = v14780;

    // 0x18006d501: shr r8, 0x20
    r8 = t500;

    // 0x18006d505: mov rcx, rdi
    rcx = v14780;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t501;

    // 0x18006d50c: shr r8, cl
    r8 = t502;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v12530;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v14821;

    // 0x18006d52d: sub rcx, r15
    rcx = v14823;

    // 0x18006d539: xor rdi, r8
    rdi = t503;

    // 0x18006d53c: imul rdi, rdx
    rdi = t504;

    // 0x18006d540: xor rdi, r9
    rdi = t505;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v14819;

    // 0x18006d54f: sub rcx, r12
    rcx = v14873;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v14770;

    // 0x18006d55b: sub rax, r12
    rax = v14821;

    // 0x18006d568: imul rcx, rdi
    rcx = t506;

    // 0x18006d57b: xor r13, rcx
    r13 = t507;

    // 0x18006d57e: mov rbp, rax
    rbp = v14896;

    // 0x18006d581: mov ecx, r13d
    rcx = t508;

    // 0x18006d591: imul rcx, rdi
    rcx = t509;

    // 0x18006d59f: xor rdx, rcx
    rdx = t510;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v14950;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v14957;

    // 0x18006d5a8: add rbp, rax
    rbp = v14896;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t511;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t512;

    // 0x18006d5c8: imul rax, rdi
    rax = t513;

    // 0x18006d5db: xor rcx, r9
    rcx = t514;

    // 0x18006d5de: xor rcx, rax
    rcx = t515;

    // 0x18006d5eb: imul rax, rdi
    rax = t516;

    // 0x18006d5f6: sub r8, rax
    r8 = t517;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v15003;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t518;
    *(uint8_t*)0x7fff001fee4e = t519;
    *(uint8_t*)0x7fff001fee4d = t520;
    *(uint8_t*)0x7fff001fee4c = t521;
    *(uint8_t*)0x7fff001fee4b = t522;
    *(uint8_t*)0x7fff001fee4a = t523;
    *(uint8_t*)0x7fff001fee49 = t524;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t525;
    *(uint8_t*)0x7fff001fee7e = t526;
    *(uint8_t*)0x7fff001fee7d = t527;
    *(uint8_t*)0x7fff001fee7c = t528;
    *(uint8_t*)0x7fff001fee7b = t529;
    *(uint8_t*)0x7fff001fee7a = t530;
    *(uint8_t*)0x7fff001fee79 = t531;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t532;
    *(uint8_t*)0x7fff001fee26 = t533;
    *(uint8_t*)0x7fff001fee25 = t534;
    *(uint8_t*)0x7fff001fee24 = t535;
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t539;
    *(uint8_t*)0x7fff001feebe = t540;
    *(uint8_t*)0x7fff001feebd = t541;
    *(uint8_t*)0x7fff001feebc = t542;
    *(uint8_t*)0x7fff001feebb = t543;
    *(uint8_t*)0x7fff001feeba = t544;
    *(uint8_t*)0x7fff001feeb9 = t545;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t546;
    *(uint8_t*)0x7fff001feec6 = t547;
    *(uint8_t*)0x7fff001feec5 = t548;
    *(uint8_t*)0x7fff001feec4 = t549;
    *(uint8_t*)0x7fff001feec3 = t550;
    *(uint8_t*)0x7fff001feec2 = t551;
    *(uint8_t*)0x7fff001feec1 = t552;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t553;
    *(uint8_t*)0x7fff001feee6 = t554;
    *(uint8_t*)0x7fff001feee5 = t555;
    *(uint8_t*)0x7fff001feee4 = t556;
    *(uint8_t*)0x7fff001feee3 = t557;
    *(uint8_t*)0x7fff001feee2 = t558;
    *(uint8_t*)0x7fff001feee1 = t559;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t560;
    *(uint8_t*)0x7fff001feefe = t561;
    *(uint8_t*)0x7fff001feefd = t562;
    *(uint8_t*)0x7fff001feefc = t563;
    *(uint8_t*)0x7fff001feefb = t564;
    *(uint8_t*)0x7fff001feefa = t565;
    *(uint8_t*)0x7fff001feef9 = t566;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t567;
    *(uint8_t*)0x7fff001fef0e = t568;
    *(uint8_t*)0x7fff001fef0d = t569;
    *(uint8_t*)0x7fff001fef0c = t570;
    *(uint8_t*)0x7fff001fef0b = t571;
    *(uint8_t*)0x7fff001fef0a = t572;
    *(uint8_t*)0x7fff001fef09 = t573;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t574;
    *(uint8_t*)0x7fff001fef36 = t575;
    *(uint8_t*)0x7fff001fef35 = t576;
    *(uint8_t*)0x7fff001fef34 = t577;
    *(uint8_t*)0x7fff001fef33 = t578;
    *(uint8_t*)0x7fff001fef32 = t579;
    *(uint8_t*)0x7fff001fef31 = t580;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t581;
    *(uint8_t*)0x7fff001fef66 = t582;
    *(uint8_t*)0x7fff001fef65 = t583;
    *(uint8_t*)0x7fff001fef64 = t584;
    *(uint8_t*)0x7fff001fef63 = t585;
    *(uint8_t*)0x7fff001fef62 = t586;
    *(uint8_t*)0x7fff001fef61 = t587;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t588;
    *(uint8_t*)0x7fff001fef7e = t589;
    *(uint8_t*)0x7fff001fef7d = t590;
    *(uint8_t*)0x7fff001fef7c = t591;
    *(uint8_t*)0x7fff001fef7b = t592;
    *(uint8_t*)0x7fff001fef7a = t593;
    *(uint8_t*)0x7fff001fef79 = t594;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t595;
    *(uint8_t*)0x7fff001fefbe = t596;
    *(uint8_t*)0x7fff001fefbd = t597;
    *(uint8_t*)0x7fff001fefbc = t598;
    *(uint8_t*)0x7fff001fefbb = t599;
    *(uint8_t*)0x7fff001fefba = t600;
    *(uint8_t*)0x7fff001fefb9 = t601;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1804018dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c1ed37: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c1ed48: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d9d951: push rbp
    *(uint8_t*)0x7fff001fee37 = t595;
    *(uint8_t*)0x7fff001fee36 = t596;
    *(uint8_t*)0x7fff001fee35 = t597;
    *(uint8_t*)0x7fff001fee34 = t598;
    *(uint8_t*)0x7fff001fee33 = t599;
    *(uint8_t*)0x7fff001fee32 = t600;
    *(uint8_t*)0x7fff001fee31 = t601;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d9d985: cmp r15, rax
    *(bytes<0>*)<sym> = 0x29fcf0f7464a3b33;

    // 0x180d9d98b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2825;

    // 0x180d9d99b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x29fcf0f7464a3b34;

    // 0x180d9d9b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5022bb3edf98a5a0;

    // 0x180d9d9b6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x180d9d9c9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5022bb3edf98a59f;

    // 0x180d9da69: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t602;
    *(uint8_t*)0x7fff001fedf6 = t603;
    *(uint8_t*)0x7fff001fedf5 = t604;
    *(uint8_t*)0x7fff001fedf4 = t605;
    *(uint8_t*)0x7fff001fedf3 = t606;
    *(uint8_t*)0x7fff001fedf2 = t607;
    *(uint8_t*)0x7fff001fedf1 = t608;
    *(uint64_t*)0x7fff001fedf0 = v2954;

    // 0x180d9dac5: cmp r10, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x180d9dad0: and ecx, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x180d9dad5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t611;
    *(uint8_t*)0x7fff001fed8e = t612;
    *(uint8_t*)0x7fff001fed8d = t613;
    *(uint8_t*)0x7fff001fed8c = t614;
    *(uint8_t*)0x7fff001fed8b = t615;
    *(uint8_t*)0x7fff001fed8a = t616;
    *(uint8_t*)0x7fff001fed89 = t617;
    *(uint64_t*)0x7fff001fed88 = v3205;

    // 0x180d9daf4: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x180d9db24: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t618;
    *(uint8_t*)0x7fff001fecd6 = t619;
    *(uint8_t*)0x7fff001fecd5 = t620;
    *(uint8_t*)0x7fff001fecd4 = t621;
    *(uint8_t*)0x7fff001fecd3 = t622;
    *(uint8_t*)0x7fff001fecd2 = t623;
    *(uint8_t*)0x7fff001fecd1 = t624;
    *(uint64_t*)0x7fff001fecd0 = v3283;

    // 0x180d9db2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3302;

    // 0x180d9db3b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t625;
    *(uint8_t*)0x7fff001fed26 = t626;
    *(uint8_t*)0x7fff001fed25 = t627;
    *(uint8_t*)0x7fff001fed24 = t628;
    *(uint8_t*)0x7fff001fed23 = t629;
    *(uint8_t*)0x7fff001fed22 = t630;
    *(uint8_t*)0x7fff001fed21 = t631;
    *(uint64_t*)0x7fff001fed20 = v3315;

    // 0x180d9db47: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t632;
    *(uint8_t*)0x7fff001fed1e = t633;
    *(uint8_t*)0x7fff001fed1d = t634;
    *(uint8_t*)0x7fff001fed1c = t635;
    *(uint8_t*)0x7fff001fed1b = t636;
    *(uint8_t*)0x7fff001fed1a = t637;
    *(uint8_t*)0x7fff001fed19 = t638;
    *(uint64_t*)0x7fff001fed18 = v3328;

    // 0x180d9db56: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t639;
    *(uint8_t*)0x7fff001fedc6 = t640;
    *(uint8_t*)0x7fff001fedc5 = t641;
    *(uint8_t*)0x7fff001fedc4 = t642;
    *(uint8_t*)0x7fff001fedc3 = t643;
    *(uint8_t*)0x7fff001fedc2 = t644;
    *(uint8_t*)0x7fff001fedc1 = t645;
    *(uint64_t*)0x7fff001fedc0 = v3341;

    // 0x180d9db62: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t646;
    *(uint8_t*)0x7fff001fed06 = t647;
    *(uint8_t*)0x7fff001fed05 = t648;
    *(uint8_t*)0x7fff001fed04 = t649;
    *(uint8_t*)0x7fff001fed03 = t650;
    *(uint8_t*)0x7fff001fed02 = t651;
    *(uint8_t*)0x7fff001fed01 = t652;
    *(uint64_t*)0x7fff001fed00 = v3354;

    // 0x180d9db71: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t653;
    *(uint8_t*)0x7fff001fece6 = t654;
    *(uint8_t*)0x7fff001fece5 = t655;
    *(uint8_t*)0x7fff001fece4 = t656;
    *(uint8_t*)0x7fff001fece3 = t657;
    *(uint8_t*)0x7fff001fece2 = t658;
    *(uint8_t*)0x7fff001fece1 = t659;
    *(uint64_t*)0x7fff001fece0 = v3367;

    // 0x180d9db88: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t660;
    *(uint8_t*)0x7fff001fecfe = t661;
    *(uint8_t*)0x7fff001fecfd = t662;
    *(uint8_t*)0x7fff001fecfc = t663;
    *(uint8_t*)0x7fff001fecfb = t664;
    *(uint8_t*)0x7fff001fecfa = t665;
    *(uint8_t*)0x7fff001fecf9 = t666;
    *(uint64_t*)0x7fff001fecf8 = v3382;

    // 0x180d9db97: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t667;
    *(uint8_t*)0x7fff001fecde = t668;
    *(uint8_t*)0x7fff001fecdd = t669;
    *(uint8_t*)0x7fff001fecdc = t670;
    *(uint8_t*)0x7fff001fecdb = t671;
    *(uint8_t*)0x7fff001fecda = t672;
    *(uint8_t*)0x7fff001fecd9 = t673;
    *(uint64_t*)0x7fff001fecd8 = v3395;

    // 0x180d9dba6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t674;
    *(uint8_t*)0x7fff001feda6 = t675;
    *(uint8_t*)0x7fff001feda5 = t676;
    *(uint8_t*)0x7fff001feda4 = t677;
    *(uint8_t*)0x7fff001feda3 = t678;
    *(uint8_t*)0x7fff001feda2 = t679;
    *(uint8_t*)0x7fff001feda1 = t680;
    *(uint64_t*)0x7fff001feda0 = v3408;

    // 0x180d9dbb5: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t681;
    *(uint8_t*)0x7fff001fed86 = t682;
    *(uint8_t*)0x7fff001fed85 = t683;
    *(uint8_t*)0x7fff001fed84 = t684;
    *(uint8_t*)0x7fff001fed83 = t685;
    *(uint8_t*)0x7fff001fed82 = t686;
    *(uint8_t*)0x7fff001fed81 = t687;
    *(uint64_t*)0x7fff001fed80 = v3421;

    // 0x180d9dbc4: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3434;

    // 0x180d9dbcf: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v3447;

    // 0x180d9dbf0: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2857;

    // 0x180d9dc5d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3380;

    // 0x180d9dc87: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfd429b32b9b44fa6;

    // 0x180d9dcb0: mov qword ptr [rbp - 0x140], r12
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x180d9dcc7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3686;

    // 0x180d9dccf: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3765;

    // 0x180d9dcd6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3780;

    // 0x180d9dce3: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v3511;

    // 0x180d9dd14: cmp r9, r8
    *(bytes<0>*)<sym> = t688;

    // 0x180d9dd17: adc r13d, 0
    *(bytes<0>*)<sym> = t689;

    // 0x180d9dd2b: mov ebx, eax
    *(bytes<0>*)<sym> = t690;

    // 0x180d9dd2d: and ebx, r11d
    *(bytes<0>*)<sym> = t691;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    *(bytes<0>*)<sym> = t692;

    // 0x180d9dd37: and r9d, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x180d9dd46: mov r14d, r11d
    *(bytes<0>*)<sym> = t694;

    // 0x180d9dd49: and r14d, edi
    *(bytes<0>*)<sym> = t695;

    // 0x180d9dd4c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x180d9dd4f: adc r11d, 0
    *(bytes<0>*)<sym> = t697;

    // 0x180d9dd5d: and ebx, edi
    *(bytes<0>*)<sym> = t698;

    // 0x180d9dd66: cmp ebx, r14d
    *(bytes<0>*)<sym> = t699;

    // 0x180d9dd88: movzx r9d, r11b
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t702;

    // 0x180d9dda5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t703;
    *(uint8_t*)0x7fff001fede6 = t704;
    *(uint8_t*)0x7fff001fede5 = t705;
    *(uint8_t*)0x7fff001fede4 = t706;
    *(uint8_t*)0x7fff001fede3 = t707;
    *(uint8_t*)0x7fff001fede2 = t708;
    *(uint8_t*)0x7fff001fede1 = t709;
    *(uint64_t*)0x7fff001fede0 = v3909;

    // 0x180d9ddb2: cmp r8d, 8
    *(bytes<0>*)<sym> = t710;

    // 0x180d9ddb9: add r9d, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x180d9ddca: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t712;

    // 0x180d9dde7: movzx r8d, bl
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x180d9de03: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t715;
    *(uint8_t*)0x7fff001fee1e = t716;
    *(uint8_t*)0x7fff001fee1d = t717;
    *(uint8_t*)0x7fff001fee1c = t718;
    *(uint8_t*)0x7fff001fee1b = t719;
    *(uint8_t*)0x7fff001fee1a = t720;
    *(uint8_t*)0x7fff001fee19 = t721;
    *(uint64_t*)0x7fff001fee18 = v4220;

    // 0x180d9de21: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x180d9de95: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4390;

    // 0x180d9dec6: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t722;
    *(uint8_t*)0x7fff001fedd6 = t723;
    *(uint8_t*)0x7fff001fedd5 = t724;
    *(uint8_t*)0x7fff001fedd4 = t725;
    *(uint8_t*)0x7fff001fedd3 = t726;
    *(uint8_t*)0x7fff001fedd2 = t727;
    *(uint8_t*)0x7fff001fedd1 = t728;
    *(uint64_t*)0x7fff001fedd0 = v4453;

    // 0x180d9ded1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4480;

    // 0x180d9dee3: cmp rsi, r8
    *(bytes<0>*)<sym> = v4444;

    // 0x180d9dee9: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d9defc: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4560;

    // 0x180d9df16: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4598;

    // 0x180d9df48: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4687;

    // 0x180d9dfa8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t729;
    *(uint8_t*)0x7fff001fed2e = t730;
    *(uint8_t*)0x7fff001fed2d = t731;
    *(uint8_t*)0x7fff001fed2c = t732;
    *(uint8_t*)0x7fff001fed2b = t733;
    *(uint8_t*)0x7fff001fed2a = t734;
    *(uint8_t*)0x7fff001fed29 = t735;
    *(uint64_t*)0x7fff001fed28 = v4797;

    // 0x180d9e01a: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4928;

    // 0x180d9e03b: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4968;

    // 0x180d9e073: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5025;

    // 0x180d9e095: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v4430;

    // 0x180d9e0cb: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5131;

    // 0x180d9e0e6: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5155;

    // 0x180d9e1aa: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5396;

    // 0x180d9e1cd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5438;

    // 0x180d9e1fe: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x180d9e21e: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5536;

    // 0x180d9e269: cmp r8, rcx
    *(bytes<0>*)<sym> = t736;

    // 0x180d9e270: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v5640;

    // 0x180d9e280: movzx ecx, dl
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x180d9e283: and esi, ecx
    *(bytes<0>*)<sym> = t739;

    // 0x180d9e288: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t740;
    *(uint8_t*)0x7fff001fed6e = t741;
    *(uint8_t*)0x7fff001fed6d = t742;
    *(uint8_t*)0x7fff001fed6c = t743;
    *(uint8_t*)0x7fff001fed6b = t744;
    *(uint8_t*)0x7fff001fed6a = t745;
    *(uint8_t*)0x7fff001fed69 = t746;
    *(uint64_t*)0x7fff001fed68 = v5662;

    // 0x180d9e2be: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t747;
    *(uint8_t*)0x7fff001fedce = t748;
    *(uint8_t*)0x7fff001fedcd = t749;
    *(uint8_t*)0x7fff001fedcc = t750;
    *(uint8_t*)0x7fff001fedcb = t751;
    *(uint8_t*)0x7fff001fedca = t752;
    *(uint8_t*)0x7fff001fedc9 = t753;
    *(uint64_t*)0x7fff001fedc8 = v5733;

    // 0x180d9e2c8: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t754;
    *(uint8_t*)0x7fff001fed76 = t755;
    *(uint8_t*)0x7fff001fed75 = t756;
    *(uint8_t*)0x7fff001fed74 = t757;
    *(uint8_t*)0x7fff001fed73 = t758;
    *(uint8_t*)0x7fff001fed72 = t759;
    *(uint8_t*)0x7fff001fed71 = t760;
    *(uint64_t*)0x7fff001fed70 = v5413;

    // 0x180d9e36c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5944;

    // 0x180d9e383: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9951470a061120cd;

    // 0x180d9e3c8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcf1a498c5f141a99;

    // 0x180d9e3d7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6073;

    // 0x180d9e41b: mov qword ptr [rcx + r12], r13
    *(uint64_t*)0x7fff001ff020 = v6134;

    // 0x180d9e433: cmp r14, rax
    *(bytes<0>*)<sym> = 0x163071fc0b54f45a;

    // 0x180d9e4a6: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6186;

    // 0x180d9e4b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t761;
    *(uint8_t*)0x7fff001fee1e = t762;
    *(uint8_t*)0x7fff001fee1d = t763;
    *(uint8_t*)0x7fff001fee1c = t764;
    *(uint8_t*)0x7fff001fee1b = t765;
    *(uint8_t*)0x7fff001fee1a = t766;
    *(uint8_t*)0x7fff001fee19 = t767;
    *(uint64_t*)0x7fff001fee18 = v6332;

    // 0x180d9e4e8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6388;

    // 0x180d9e58b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t768;
    *(uint8_t*)0x7fff001fee26 = t769;
    *(uint8_t*)0x7fff001fee25 = t770;
    *(uint8_t*)0x7fff001fee24 = t771;
    *(uint8_t*)0x7fff001fee23 = t772;
    *(uint8_t*)0x7fff001fee22 = t773;
    *(uint8_t*)0x7fff001fee21 = t774;
    *(uint64_t*)0x7fff001fee20 = v6588;

    // 0x180d9e59f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6621;

    // 0x180d9e5cb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t775;
    *(uint8_t*)0x7fff001fede6 = t776;
    *(uint8_t*)0x7fff001fede5 = t777;
    *(uint8_t*)0x7fff001fede4 = t778;
    *(uint8_t*)0x7fff001fede3 = t779;
    *(uint8_t*)0x7fff001fede2 = t780;
    *(uint8_t*)0x7fff001fede1 = t781;
    *(uint64_t*)0x7fff001fede0 = v6708;

    // 0x180d9e617: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t782;
    *(uint8_t*)0x7fff001fedc6 = t783;
    *(uint8_t*)0x7fff001fedc5 = t784;
    *(uint8_t*)0x7fff001fedc4 = t785;
    *(uint8_t*)0x7fff001fedc3 = t786;
    *(uint8_t*)0x7fff001fedc2 = t787;
    *(uint8_t*)0x7fff001fedc1 = t788;
    *(uint64_t*)0x7fff001fedc0 = v6785;

    // 0x180d9e658: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t789;
    *(uint8_t*)0x7fff001fee16 = t790;
    *(uint8_t*)0x7fff001fee15 = t791;
    *(uint8_t*)0x7fff001fee14 = t792;
    *(uint8_t*)0x7fff001fee13 = t793;
    *(uint8_t*)0x7fff001fee12 = t794;
    *(uint8_t*)0x7fff001fee11 = t795;
    *(uint64_t*)0x7fff001fee10 = v6869;

    // 0x180d9e7d7: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t796;
    *(uint8_t*)0x7fff001fee46 = t797;
    *(uint8_t*)0x7fff001fee45 = t798;
    *(uint8_t*)0x7fff001fee44 = t799;
    *(uint8_t*)0x7fff001fee43 = t800;
    *(uint8_t*)0x7fff001fee42 = t801;
    *(uint8_t*)0x7fff001fee41 = t802;
    *(uint64_t*)0x7fff001fee40 = v7335;

    // 0x180d9e7da: mov qword ptr [r10 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t803;
    *(uint8_t*)0x7fff001fee7e = t804;
    *(uint8_t*)0x7fff001fee7d = t805;
    *(uint8_t*)0x7fff001fee7c = t806;
    *(uint8_t*)0x7fff001fee7b = t807;
    *(uint8_t*)0x7fff001fee7a = t808;
    *(uint8_t*)0x7fff001fee79 = t809;
    *(uint64_t*)0x7fff001fee78 = v6530;

    // 0x180d9e7e2: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t810;
    *(uint8_t*)0x7fff001feebe = t811;
    *(uint8_t*)0x7fff001feebd = t812;
    *(uint8_t*)0x7fff001feebc = t813;
    *(uint8_t*)0x7fff001feebb = t814;
    *(uint8_t*)0x7fff001feeba = t815;
    *(uint8_t*)0x7fff001feeb9 = t816;
    *(uint64_t*)0x7fff001feeb8 = v7359;

    // 0x180d9e7ea: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t817;
    *(uint8_t*)0x7fff001feec6 = t818;
    *(uint8_t*)0x7fff001feec5 = t819;
    *(uint8_t*)0x7fff001feec4 = t820;
    *(uint8_t*)0x7fff001feec3 = t821;
    *(uint8_t*)0x7fff001feec2 = t822;
    *(uint8_t*)0x7fff001feec1 = t823;
    *(uint64_t*)0x7fff001feec0 = v7372;

    // 0x180d9e7f1: mov qword ptr [r10 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t824;
    *(uint8_t*)0x7fff001feee6 = t825;
    *(uint8_t*)0x7fff001feee5 = t826;
    *(uint8_t*)0x7fff001feee4 = t827;
    *(uint8_t*)0x7fff001feee3 = t828;
    *(uint8_t*)0x7fff001feee2 = t829;
    *(uint8_t*)0x7fff001feee1 = t830;
    *(uint64_t*)0x7fff001feee0 = v6891;

    // 0x180d9e7f8: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t831;
    *(uint8_t*)0x7fff001feefe = t832;
    *(uint8_t*)0x7fff001feefd = t833;
    *(uint8_t*)0x7fff001feefc = t834;
    *(uint8_t*)0x7fff001feefb = t835;
    *(uint8_t*)0x7fff001feefa = t836;
    *(uint8_t*)0x7fff001feef9 = t837;
    *(uint64_t*)0x7fff001feef8 = v7282;

    // 0x180d9e7ff: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t838;
    *(uint8_t*)0x7fff001fef0e = t839;
    *(uint8_t*)0x7fff001fef0d = t840;
    *(uint8_t*)0x7fff001fef0c = t841;
    *(uint8_t*)0x7fff001fef0b = t842;
    *(uint8_t*)0x7fff001fef0a = t843;
    *(uint8_t*)0x7fff001fef09 = t844;
    *(uint64_t*)0x7fff001fef08 = v6995;

    // 0x180d9e806: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t845;
    *(uint8_t*)0x7fff001fef36 = t846;
    *(uint8_t*)0x7fff001fef35 = t847;
    *(uint8_t*)0x7fff001fef34 = t848;
    *(uint8_t*)0x7fff001fef33 = t849;
    *(uint8_t*)0x7fff001fef32 = t850;
    *(uint8_t*)0x7fff001fef31 = t851;
    *(uint64_t*)0x7fff001fef30 = v7314;

    // 0x180d9e835: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e83d: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e851: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e85c: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e8c3: mov qword ptr [r10 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v7737;

    // 0x180d9e8e2: mov qword ptr [r10 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t852;
    *(uint8_t*)0x7fff001fef7e = t853;
    *(uint8_t*)0x7fff001fef7d = t854;
    *(uint8_t*)0x7fff001fef7c = t855;
    *(uint8_t*)0x7fff001fef7b = t856;
    *(uint8_t*)0x7fff001fef7a = t857;
    *(uint8_t*)0x7fff001fef79 = t858;
    *(uint64_t*)0x7fff001fef78 = v7774;

    // 0x180d9e94d: mov qword ptr [r10 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7914;

    // 0x180d9e98d: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t859;
    *(uint8_t*)0x7fff001fefde = t860;
    *(uint8_t*)0x7fff001fefdd = t861;
    *(uint8_t*)0x7fff001fefdc = t862;
    *(uint8_t*)0x7fff001fefdb = t863;
    *(uint8_t*)0x7fff001fefda = t864;
    *(uint8_t*)0x7fff001fefd9 = t865;
    *(uint64_t*)0x7fff001fefd8 = v7979;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t866;
    *(uint8_t*)0x7fff001feff6 = t867;
    *(uint8_t*)0x7fff001feff5 = t868;
    *(uint8_t*)0x7fff001feff4 = t869;
    *(uint8_t*)0x7fff001feff3 = t870;
    *(uint8_t*)0x7fff001feff2 = t871;
    *(uint8_t*)0x7fff001feff1 = t872;
    *(uint64_t*)0x7fff001feff0 = v8214;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t873;
    *(uint8_t*)0x7fff001fefee = t874;
    *(uint8_t*)0x7fff001fefed = t875;
    *(uint8_t*)0x7fff001fefec = t876;
    *(uint8_t*)0x7fff001fefeb = t877;
    *(uint8_t*)0x7fff001fefea = t878;
    *(uint8_t*)0x7fff001fefe9 = t879;
    *(uint64_t*)0x7fff001fefe8 = v8218;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t880;
    *(uint8_t*)0x7fff001fefe6 = t881;
    *(uint8_t*)0x7fff001fefe5 = t882;
    *(uint8_t*)0x7fff001fefe4 = t883;
    *(uint8_t*)0x7fff001fefe3 = t884;
    *(uint8_t*)0x7fff001fefe2 = t885;
    *(uint8_t*)0x7fff001fefe1 = t886;
    *(uint64_t*)0x7fff001fefe0 = v8238;

    // 0x18006d4da: push r12
    *(uint64_t*)0x7fff001fefd8 = v8228;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t887;
    *(uint8_t*)0x7fff001fefd6 = t888;
    *(uint8_t*)0x7fff001fefd5 = t889;
    *(uint8_t*)0x7fff001fefd4 = t890;
    *(uint8_t*)0x7fff001fefd3 = t891;
    *(uint8_t*)0x7fff001fefd2 = t892;
    *(uint8_t*)0x7fff001fefd1 = t893;
    *(uint64_t*)0x7fff001fefd0 = v8234;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t894;
    *(uint8_t*)0x7fff001fefce = t895;
    *(uint8_t*)0x7fff001fefcd = t896;
    *(uint8_t*)0x7fff001fefcc = t897;
    *(uint8_t*)0x7fff001fefcb = t898;
    *(uint8_t*)0x7fff001fefca = t899;
    *(uint8_t*)0x7fff001fefc9 = t900;
    *(uint64_t*)0x7fff001fefc8 = v8192;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t901;
    *(uint8_t*)0x7fff001fefc6 = t902;
    *(uint8_t*)0x7fff001fefc5 = t903;
    *(uint8_t*)0x7fff001fefc4 = t904;
    *(uint8_t*)0x7fff001fefc3 = t905;
    *(uint8_t*)0x7fff001fefc2 = t906;
    *(uint8_t*)0x7fff001fefc1 = t907;
    *(uint64_t*)0x7fff001fefc0 = v8248;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t908;
    *(uint8_t*)0x7fff001fefbe = t909;
    *(uint8_t*)0x7fff001fefbd = t910;
    *(uint8_t*)0x7fff001fefbc = t911;
    *(uint8_t*)0x7fff001fefbb = t912;
    *(uint8_t*)0x7fff001fefba = t913;
    *(uint8_t*)0x7fff001fefb9 = t914;
    *(uint64_t*)0x7fff001fefb8 = v8226;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v8374;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t915;
    *(uint8_t*)0x7fff001fee4e = t916;
    *(uint8_t*)0x7fff001fee4d = t917;
    *(uint8_t*)0x7fff001fee4c = t918;
    *(uint8_t*)0x7fff001fee4b = t919;
    *(uint8_t*)0x7fff001fee4a = t920;
    *(uint8_t*)0x7fff001fee49 = t921;
    *(uint64_t*)0x7fff001fee48 = v8436;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8246;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8505;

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
    *(uint8_t*)0x7fff001fee7f = t922;
    *(uint8_t*)0x7fff001fee7e = t923;
    *(uint8_t*)0x7fff001fee7d = t924;
    *(uint8_t*)0x7fff001fee7c = t925;
    *(uint8_t*)0x7fff001fee7b = t926;
    *(uint8_t*)0x7fff001fee7a = t927;
    *(uint8_t*)0x7fff001fee79 = t928;
    *(uint64_t*)0x7fff001fee78 = v8406;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8519;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t929;
    *(uint8_t*)0x7fff001fee26 = t930;
    *(uint8_t*)0x7fff001fee25 = t931;
    *(uint8_t*)0x7fff001fee24 = t932;
    *(uint8_t*)0x7fff001fee23 = t933;
    *(uint8_t*)0x7fff001fee22 = t934;
    *(uint8_t*)0x7fff001fee21 = t935;
    *(uint64_t*)0x7fff001fee20 = v8430;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8630;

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
    *(uint8_t*)0x7fff001feebf = t936;
    *(uint8_t*)0x7fff001feebe = t937;
    *(uint8_t*)0x7fff001feebd = t938;
    *(uint8_t*)0x7fff001feebc = t939;
    *(uint8_t*)0x7fff001feebb = t940;
    *(uint8_t*)0x7fff001feeba = t941;
    *(uint8_t*)0x7fff001feeb9 = t942;
    *(uint64_t*)0x7fff001feeb8 = v8399;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8380;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8210;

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
    *(uint8_t*)0x7fff001feee7 = t943;
    *(uint8_t*)0x7fff001feee6 = t944;
    *(uint8_t*)0x7fff001feee5 = t945;
    *(uint8_t*)0x7fff001feee4 = t946;
    *(uint8_t*)0x7fff001feee3 = t947;
    *(uint8_t*)0x7fff001feee2 = t948;
    *(uint8_t*)0x7fff001feee1 = t949;
    *(uint64_t*)0x7fff001feee0 = v8451;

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
    *(uint8_t*)0x7fff001feeff = t950;
    *(uint8_t*)0x7fff001feefe = t951;
    *(uint8_t*)0x7fff001feefd = t952;
    *(uint8_t*)0x7fff001feefc = t953;
    *(uint8_t*)0x7fff001feefb = t954;
    *(uint8_t*)0x7fff001feefa = t955;
    *(uint8_t*)0x7fff001feef9 = t956;
    *(uint64_t*)0x7fff001feef8 = v8448;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8646;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8794;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t957;
    *(uint8_t*)0x7fff001fef0e = t958;
    *(uint8_t*)0x7fff001fef0d = t959;
    *(uint8_t*)0x7fff001fef0c = t960;
    *(uint8_t*)0x7fff001fef0b = t961;
    *(uint8_t*)0x7fff001fef0a = t962;
    *(uint8_t*)0x7fff001fef09 = t963;
    *(uint64_t*)0x7fff001fef08 = v8220;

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
    *(uint8_t*)0x7fff001fef37 = t964;
    *(uint8_t*)0x7fff001fef36 = t965;
    *(uint8_t*)0x7fff001fef35 = t966;
    *(uint8_t*)0x7fff001fef34 = t967;
    *(uint8_t*)0x7fff001fef33 = t968;
    *(uint8_t*)0x7fff001fef32 = t969;
    *(uint8_t*)0x7fff001fef31 = t970;
    *(uint64_t*)0x7fff001fef30 = v8643;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8442;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t971;
    *(uint8_t*)0x7fff001fef66 = t972;
    *(uint8_t*)0x7fff001fef65 = t973;
    *(uint8_t*)0x7fff001fef64 = t974;
    *(uint8_t*)0x7fff001fef63 = t975;
    *(uint8_t*)0x7fff001fef62 = t976;
    *(uint8_t*)0x7fff001fef61 = t977;
    *(uint64_t*)0x7fff001fef60 = v8439;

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
    *(uint8_t*)0x7fff001fef7f = t978;
    *(uint8_t*)0x7fff001fef7e = t979;
    *(uint8_t*)0x7fff001fef7d = t980;
    *(uint8_t*)0x7fff001fef7c = t981;
    *(uint8_t*)0x7fff001fef7b = t982;
    *(uint8_t*)0x7fff001fef7a = t983;
    *(uint8_t*)0x7fff001fef79 = t984;
    *(uint64_t*)0x7fff001fef78 = v8445;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v8807;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t985;
    *(uint8_t*)0x7fff001fefbe = t986;
    *(uint8_t*)0x7fff001fefbd = t987;
    *(uint8_t*)0x7fff001fefbc = t988;
    *(uint8_t*)0x7fff001fefbb = t989;
    *(uint8_t*)0x7fff001fefba = t990;
    *(uint8_t*)0x7fff001fefb9 = t991;
    *(uint64_t*)0x7fff001fefb8 = v8433;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8252;

    // 0x1803907a9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9073;

    // 0x18006b4fa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9106;

    // 0x18006b50b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9127;

    // 0x180d9d951: push rbp
    *(uint8_t*)0x7fff001fee37 = t985;
    *(uint8_t*)0x7fff001fee36 = t986;
    *(uint8_t*)0x7fff001fee35 = t987;
    *(uint8_t*)0x7fff001fee34 = t988;
    *(uint8_t*)0x7fff001fee33 = t989;
    *(uint8_t*)0x7fff001fee32 = t990;
    *(uint8_t*)0x7fff001fee31 = t991;
    *(uint64_t*)0x7fff001fee30 = v8433;

    // 0x180d9d985: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3e28c2069bd56301;

    // 0x180d9d98b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9221;

    // 0x180d9d99b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3e28c2069bd56302;

    // 0x180d9d9b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x644e8c4e3523cd6e;

    // 0x180d9d9b6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9272;

    // 0x180d9d9c9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x644e8c4e3523cd6d;

    // 0x180d9d9cf: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d9da69: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t992;
    *(uint8_t*)0x7fff001fedf6 = t993;
    *(uint8_t*)0x7fff001fedf5 = t994;
    *(uint8_t*)0x7fff001fedf4 = t995;
    *(uint8_t*)0x7fff001fedf3 = t996;
    *(uint8_t*)0x7fff001fedf2 = t997;
    *(uint8_t*)0x7fff001fedf1 = t998;
    *(uint64_t*)0x7fff001fedf0 = v9350;

    // 0x180d9dac5: cmp r10, rcx
    *(bytes<0>*)<sym> = t999;

    // 0x180d9dad0: and ecx, ebx
    *(bytes<0>*)<sym> = t1000;

    // 0x180d9dad5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t1001;
    *(uint8_t*)0x7fff001fed8e = t1002;
    *(uint8_t*)0x7fff001fed8d = t1003;
    *(uint8_t*)0x7fff001fed8c = t1004;
    *(uint8_t*)0x7fff001fed8b = t1005;
    *(uint8_t*)0x7fff001fed8a = t1006;
    *(uint8_t*)0x7fff001fed89 = t1007;
    *(uint64_t*)0x7fff001fed88 = v9601;

    // 0x180d9daf4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v9188;

    // 0x180d9db24: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t1008;
    *(uint8_t*)0x7fff001fecd6 = t1009;
    *(uint8_t*)0x7fff001fecd5 = t1010;
    *(uint8_t*)0x7fff001fecd4 = t1011;
    *(uint8_t*)0x7fff001fecd3 = t1012;
    *(uint8_t*)0x7fff001fecd2 = t1013;
    *(uint8_t*)0x7fff001fecd1 = t1014;
    *(uint64_t*)0x7fff001fecd0 = v9679;

    // 0x180d9db2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x20;
    *(uint8_t*)0x7fff001fed7e = 0x4c;
    *(uint8_t*)0x7fff001fed7d = 0x29;
    *(uint8_t*)0x7fff001fed7c = 0x4;
    *(uint8_t*)0x7fff001fed7b = 0x3c;
    *(uint8_t*)0x7fff001fed7a = 0xea;
    *(uint8_t*)0x7fff001fed79 = 0x80;
    *(uint64_t*)0x7fff001fed78 = v9698;

    // 0x180d9db3b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1015;
    *(uint8_t*)0x7fff001fed26 = t1016;
    *(uint8_t*)0x7fff001fed25 = t1017;
    *(uint8_t*)0x7fff001fed24 = t1018;
    *(uint8_t*)0x7fff001fed23 = t1019;
    *(uint8_t*)0x7fff001fed22 = t1020;
    *(uint8_t*)0x7fff001fed21 = t1021;
    *(uint64_t*)0x7fff001fed20 = v9711;

    // 0x180d9db47: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t1022;
    *(uint8_t*)0x7fff001fed1e = t1023;
    *(uint8_t*)0x7fff001fed1d = t1024;
    *(uint8_t*)0x7fff001fed1c = t1025;
    *(uint8_t*)0x7fff001fed1b = t1026;
    *(uint8_t*)0x7fff001fed1a = t1027;
    *(uint8_t*)0x7fff001fed19 = t1028;
    *(uint64_t*)0x7fff001fed18 = v9724;

    // 0x180d9db56: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9737;

    // 0x180d9db62: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t1029;
    *(uint8_t*)0x7fff001fed06 = t1030;
    *(uint8_t*)0x7fff001fed05 = t1031;
    *(uint8_t*)0x7fff001fed04 = t1032;
    *(uint8_t*)0x7fff001fed03 = t1033;
    *(uint8_t*)0x7fff001fed02 = t1034;
    *(uint8_t*)0x7fff001fed01 = t1035;
    *(uint64_t*)0x7fff001fed00 = v9750;

    // 0x180d9db71: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t1036;
    *(uint8_t*)0x7fff001fece6 = t1037;
    *(uint8_t*)0x7fff001fece5 = t1038;
    *(uint8_t*)0x7fff001fece4 = t1039;
    *(uint8_t*)0x7fff001fece3 = t1040;
    *(uint8_t*)0x7fff001fece2 = t1041;
    *(uint8_t*)0x7fff001fece1 = t1042;
    *(uint64_t*)0x7fff001fece0 = v9763;

    // 0x180d9db88: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t1043;
    *(uint8_t*)0x7fff001fecfe = t1044;
    *(uint8_t*)0x7fff001fecfd = t1045;
    *(uint8_t*)0x7fff001fecfc = t1046;
    *(uint8_t*)0x7fff001fecfb = t1047;
    *(uint8_t*)0x7fff001fecfa = t1048;
    *(uint8_t*)0x7fff001fecf9 = t1049;
    *(uint64_t*)0x7fff001fecf8 = v9778;

    // 0x180d9db97: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t1050;
    *(uint8_t*)0x7fff001fecde = t1051;
    *(uint8_t*)0x7fff001fecdd = t1052;
    *(uint8_t*)0x7fff001fecdc = t1053;
    *(uint8_t*)0x7fff001fecdb = t1054;
    *(uint8_t*)0x7fff001fecda = t1055;
    *(uint8_t*)0x7fff001fecd9 = t1056;
    *(uint64_t*)0x7fff001fecd8 = v9791;

    // 0x180d9dba6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1057;
    *(uint8_t*)0x7fff001feda6 = t1058;
    *(uint8_t*)0x7fff001feda5 = t1059;
    *(uint8_t*)0x7fff001feda4 = t1060;
    *(uint8_t*)0x7fff001feda3 = t1061;
    *(uint8_t*)0x7fff001feda2 = t1062;
    *(uint8_t*)0x7fff001feda1 = t1063;
    *(uint64_t*)0x7fff001feda0 = v9804;

    // 0x180d9dbb5: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t1064;
    *(uint8_t*)0x7fff001fed86 = t1065;
    *(uint8_t*)0x7fff001fed85 = t1066;
    *(uint8_t*)0x7fff001fed84 = t1067;
    *(uint8_t*)0x7fff001fed83 = t1068;
    *(uint8_t*)0x7fff001fed82 = t1069;
    *(uint8_t*)0x7fff001fed81 = t1070;
    *(uint64_t*)0x7fff001fed80 = v9817;

    // 0x180d9dbc4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9830;

    // 0x180d9dbcf: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9843;

    // 0x180d9dbf0: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v9253;

    // 0x180d9dc5d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9776;

    // 0x180d9dc87: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x116e6c420f3f7774;

    // 0x180d9dcb0: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v9069;

    // 0x180d9dcc7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10082;

    // 0x180d9dccf: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3;
    *(uint64_t*)0x7fff001fee08 = v10161;

    // 0x180d9dcd6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10176;

    // 0x180d9dce3: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9907;

    // 0x180d9dd14: cmp r9, r8
    *(bytes<0>*)<sym> = t1071;

    // 0x180d9dd17: adc r13d, 0
    *(bytes<0>*)<sym> = t1072;

    // 0x180d9dd2b: mov ebx, eax
    *(bytes<0>*)<sym> = t1073;

    // 0x180d9dd2d: and ebx, r11d
    *(bytes<0>*)<sym> = t1074;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    *(bytes<0>*)<sym> = t1075;

    // 0x180d9dd37: and r9d, r11d
    *(bytes<0>*)<sym> = t1076;

    // 0x180d9dd46: mov r14d, r11d
    *(bytes<0>*)<sym> = t1077;

    // 0x180d9dd49: and r14d, edi
    *(bytes<0>*)<sym> = t1078;

    // 0x180d9dd4c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t1079;

    // 0x180d9dd4f: adc r11d, 0
    *(bytes<0>*)<sym> = t1080;

    // 0x180d9dd5d: and ebx, edi
    *(bytes<0>*)<sym> = t1081;

    // 0x180d9dd66: cmp ebx, r14d
    *(bytes<0>*)<sym> = t1082;

    // 0x180d9dd88: movzx r9d, r11b
    *(bytes<0>*)<sym> = t1083;
    *(bytes<0>*)<sym> = t1084;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t1085;

    // 0x180d9dda5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1086;
    *(uint8_t*)0x7fff001fede6 = t1087;
    *(uint8_t*)0x7fff001fede5 = t1088;
    *(uint8_t*)0x7fff001fede4 = t1089;
    *(uint8_t*)0x7fff001fede3 = t1090;
    *(uint8_t*)0x7fff001fede2 = t1091;
    *(uint8_t*)0x7fff001fede1 = t1092;
    *(uint64_t*)0x7fff001fede0 = v10305;

    // 0x180d9ddb2: cmp r8d, 8
    *(bytes<0>*)<sym> = t1093;

    // 0x180d9ddb9: add r9d, ebx
    *(bytes<0>*)<sym> = t1094;

    // 0x180d9ddca: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t1095;

    // 0x180d9dde7: movzx r8d, bl
    *(bytes<0>*)<sym> = t1096;
    *(bytes<0>*)<sym> = t1097;

    // 0x180d9de03: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t1098;
    *(uint8_t*)0x7fff001fee1e = t1099;
    *(uint8_t*)0x7fff001fee1d = t1100;
    *(uint8_t*)0x7fff001fee1c = t1101;
    *(uint8_t*)0x7fff001fee1b = t1102;
    *(uint8_t*)0x7fff001fee1a = t1103;
    *(uint8_t*)0x7fff001fee19 = t1104;
    *(uint64_t*)0x7fff001fee18 = v10616;

    // 0x180d9de21: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v9190;

    // 0x180d9de95: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10786;

    // 0x180d9dec6: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t1105;
    *(uint8_t*)0x7fff001fedd6 = t1106;
    *(uint8_t*)0x7fff001fedd5 = t1107;
    *(uint8_t*)0x7fff001fedd4 = t1108;
    *(uint8_t*)0x7fff001fedd3 = t1109;
    *(uint8_t*)0x7fff001fedd2 = t1110;
    *(uint8_t*)0x7fff001fedd1 = t1111;
    *(uint64_t*)0x7fff001fedd0 = v10849;

    // 0x180d9ded1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1112;
    *(uint8_t*)0x7fff001fee1e = t1113;
    *(uint8_t*)0x7fff001fee1d = t1114;
    *(uint8_t*)0x7fff001fee1c = t1115;
    *(uint8_t*)0x7fff001fee1b = t1116;
    *(uint8_t*)0x7fff001fee1a = t1117;
    *(uint8_t*)0x7fff001fee19 = t1118;
    *(uint64_t*)0x7fff001fee18 = v10876;

    // 0x180d9dee3: cmp rsi, r8
    *(bytes<0>*)<sym> = v10840;

    // 0x180d9dee9: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d9defc: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10956;

    // 0x180d9df16: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v10994;

    // 0x180d9df48: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v11083;

    // 0x180d9dfa8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1119;
    *(uint8_t*)0x7fff001fed2e = t1120;
    *(uint8_t*)0x7fff001fed2d = t1121;
    *(uint8_t*)0x7fff001fed2c = t1122;
    *(uint8_t*)0x7fff001fed2b = t1123;
    *(uint8_t*)0x7fff001fed2a = t1124;
    *(uint8_t*)0x7fff001fed29 = t1125;
    *(uint64_t*)0x7fff001fed28 = v11193;

    // 0x180d9e01a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x79;
    *(uint8_t*)0x7fff001fed3e = 0x36;
    *(uint8_t*)0x7fff001fed3d = 0x32;
    *(uint8_t*)0x7fff001fed3c = 0x63;
    *(uint8_t*)0x7fff001fed3b = 0x91;
    *(uint8_t*)0x7fff001fed3a = 0xd;
    *(uint8_t*)0x7fff001fed39 = 0x47;
    *(uint64_t*)0x7fff001fed38 = v11324;

    // 0x180d9e03b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x2;
    *(uint8_t*)0x7fff001fed46 = 0x69;
    *(uint8_t*)0x7fff001fed45 = 0x78;
    *(uint8_t*)0x7fff001fed44 = 0xe1;
    *(uint8_t*)0x7fff001fed43 = 0x5e;
    *(uint8_t*)0x7fff001fed42 = 0x2a;
    *(uint8_t*)0x7fff001fed41 = 0xb1;
    *(uint64_t*)0x7fff001fed40 = v11364;

    // 0x180d9e073: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11421;

    // 0x180d9e095: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10826;

    // 0x180d9e0cb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xa0;
    *(uint8_t*)0x7fff001fed4e = 0xbd;
    *(uint8_t*)0x7fff001fed4d = 0xbd;
    *(uint8_t*)0x7fff001fed4c = 0x2f;
    *(uint8_t*)0x7fff001fed4b = 0x7e;
    *(uint8_t*)0x7fff001fed4a = 0x9f;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v11527;

    // 0x180d9e0e6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11551;

    // 0x180d9e1aa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11792;

    // 0x180d9e1cd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11834;

    // 0x180d9e1fe: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x10;
    *(uint32_t*)0x7fff001ff03c = 0x10;

    // 0x180d9e21e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11932;

    // 0x180d9e269: cmp r8, rcx
    *(bytes<0>*)<sym> = t1126;

    // 0x180d9e270: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12036;

    // 0x180d9e280: movzx ecx, dl
    *(bytes<0>*)<sym> = t1127;
    *(bytes<0>*)<sym> = t1128;

    // 0x180d9e283: and esi, ecx
    *(bytes<0>*)<sym> = t1129;

    // 0x180d9e288: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t1130;
    *(uint8_t*)0x7fff001fed6e = t1131;
    *(uint8_t*)0x7fff001fed6d = t1132;
    *(uint8_t*)0x7fff001fed6c = t1133;
    *(uint8_t*)0x7fff001fed6b = t1134;
    *(uint8_t*)0x7fff001fed6a = t1135;
    *(uint8_t*)0x7fff001fed69 = t1136;
    *(uint64_t*)0x7fff001fed68 = v12058;

    // 0x180d9e2be: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t1137;
    *(uint8_t*)0x7fff001fedce = t1138;
    *(uint8_t*)0x7fff001fedcd = t1139;
    *(uint8_t*)0x7fff001fedcc = t1140;
    *(uint8_t*)0x7fff001fedcb = t1141;
    *(uint8_t*)0x7fff001fedca = t1142;
    *(uint8_t*)0x7fff001fedc9 = t1143;
    *(uint64_t*)0x7fff001fedc8 = v12129;

    // 0x180d9e2c8: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t1144;
    *(uint8_t*)0x7fff001fed76 = t1145;
    *(uint8_t*)0x7fff001fed75 = t1146;
    *(uint8_t*)0x7fff001fed74 = t1147;
    *(uint8_t*)0x7fff001fed73 = t1148;
    *(uint8_t*)0x7fff001fed72 = t1149;
    *(uint8_t*)0x7fff001fed71 = t1150;
    *(uint64_t*)0x7fff001fed70 = v11809;

    // 0x180d9e36c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12340;

    // 0x180d9e383: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9951470a061120cd;

    // 0x180d9e3c8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcf1a498c5f141a99;

    // 0x180d9e3d7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12469;

    // 0x180d9e41b: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v12530;

    // 0x180d9e433: cmp r14, rax
    *(bytes<0>*)<sym> = 0x163071fc0b54f45a;

    // 0x180d9e4a6: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12582;

    // 0x180d9e4b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1151;
    *(uint8_t*)0x7fff001fee1e = t1152;
    *(uint8_t*)0x7fff001fee1d = t1153;
    *(uint8_t*)0x7fff001fee1c = t1154;
    *(uint8_t*)0x7fff001fee1b = t1155;
    *(uint8_t*)0x7fff001fee1a = t1156;
    *(uint8_t*)0x7fff001fee19 = t1157;
    *(uint64_t*)0x7fff001fee18 = v12728;

    // 0x180d9e4e8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12784;

    // 0x180d9e58b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1158;
    *(uint8_t*)0x7fff001fee26 = t1159;
    *(uint8_t*)0x7fff001fee25 = t1160;
    *(uint8_t*)0x7fff001fee24 = t1161;
    *(uint8_t*)0x7fff001fee23 = t1162;
    *(uint8_t*)0x7fff001fee22 = t1163;
    *(uint8_t*)0x7fff001fee21 = t1164;
    *(uint64_t*)0x7fff001fee20 = v12984;

    // 0x180d9e59f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13017;

    // 0x180d9e5cb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1165;
    *(uint8_t*)0x7fff001fede6 = t1166;
    *(uint8_t*)0x7fff001fede5 = t1167;
    *(uint8_t*)0x7fff001fede4 = t1168;
    *(uint8_t*)0x7fff001fede3 = t1169;
    *(uint8_t*)0x7fff001fede2 = t1170;
    *(uint8_t*)0x7fff001fede1 = t1171;
    *(uint64_t*)0x7fff001fede0 = v13104;

    // 0x180d9e617: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t1172;
    *(uint8_t*)0x7fff001fedc6 = t1173;
    *(uint8_t*)0x7fff001fedc5 = t1174;
    *(uint8_t*)0x7fff001fedc4 = t1175;
    *(uint8_t*)0x7fff001fedc3 = t1176;
    *(uint8_t*)0x7fff001fedc2 = t1177;
    *(uint8_t*)0x7fff001fedc1 = t1178;
    *(uint64_t*)0x7fff001fedc0 = v13181;

    // 0x180d9e658: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1179;
    *(uint8_t*)0x7fff001fee16 = t1180;
    *(uint8_t*)0x7fff001fee15 = t1181;
    *(uint8_t*)0x7fff001fee14 = t1182;
    *(uint8_t*)0x7fff001fee13 = t1183;
    *(uint8_t*)0x7fff001fee12 = t1184;
    *(uint8_t*)0x7fff001fee11 = t1185;
    *(uint64_t*)0x7fff001fee10 = v13265;

    // 0x180d9e7d7: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t1186;
    *(uint8_t*)0x7fff001fee46 = t1187;
    *(uint8_t*)0x7fff001fee45 = t1188;
    *(uint8_t*)0x7fff001fee44 = t1189;
    *(uint8_t*)0x7fff001fee43 = t1190;
    *(uint8_t*)0x7fff001fee42 = t1191;
    *(uint8_t*)0x7fff001fee41 = t1192;
    *(uint64_t*)0x7fff001fee40 = v13731;

    // 0x180d9e7da: mov qword ptr [r10 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t1193;
    *(uint8_t*)0x7fff001fee7e = t1194;
    *(uint8_t*)0x7fff001fee7d = t1195;
    *(uint8_t*)0x7fff001fee7c = t1196;
    *(uint8_t*)0x7fff001fee7b = t1197;
    *(uint8_t*)0x7fff001fee7a = t1198;
    *(uint8_t*)0x7fff001fee79 = t1199;
    *(uint64_t*)0x7fff001fee78 = v12926;

    // 0x180d9e7e2: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t1200;
    *(uint8_t*)0x7fff001feebe = t1201;
    *(uint8_t*)0x7fff001feebd = t1202;
    *(uint8_t*)0x7fff001feebc = t1203;
    *(uint8_t*)0x7fff001feebb = t1204;
    *(uint8_t*)0x7fff001feeba = t1205;
    *(uint8_t*)0x7fff001feeb9 = t1206;
    *(uint64_t*)0x7fff001feeb8 = v13755;

    // 0x180d9e7ea: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1207;
    *(uint8_t*)0x7fff001feec6 = t1208;
    *(uint8_t*)0x7fff001feec5 = t1209;
    *(uint8_t*)0x7fff001feec4 = t1210;
    *(uint8_t*)0x7fff001feec3 = t1211;
    *(uint8_t*)0x7fff001feec2 = t1212;
    *(uint8_t*)0x7fff001feec1 = t1213;
    *(uint64_t*)0x7fff001feec0 = v13768;

    // 0x180d9e7f1: mov qword ptr [r10 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t1214;
    *(uint8_t*)0x7fff001feee6 = t1215;
    *(uint8_t*)0x7fff001feee5 = t1216;
    *(uint8_t*)0x7fff001feee4 = t1217;
    *(uint8_t*)0x7fff001feee3 = t1218;
    *(uint8_t*)0x7fff001feee2 = t1219;
    *(uint8_t*)0x7fff001feee1 = t1220;
    *(uint64_t*)0x7fff001feee0 = v13287;

    // 0x180d9e7f8: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t1221;
    *(uint8_t*)0x7fff001feefe = t1222;
    *(uint8_t*)0x7fff001feefd = t1223;
    *(uint8_t*)0x7fff001feefc = t1224;
    *(uint8_t*)0x7fff001feefb = t1225;
    *(uint8_t*)0x7fff001feefa = t1226;
    *(uint8_t*)0x7fff001feef9 = t1227;
    *(uint64_t*)0x7fff001feef8 = v13678;

    // 0x180d9e7ff: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t1228;
    *(uint8_t*)0x7fff001fef0e = t1229;
    *(uint8_t*)0x7fff001fef0d = t1230;
    *(uint8_t*)0x7fff001fef0c = t1231;
    *(uint8_t*)0x7fff001fef0b = t1232;
    *(uint8_t*)0x7fff001fef0a = t1233;
    *(uint8_t*)0x7fff001fef09 = t1234;
    *(uint64_t*)0x7fff001fef08 = v13391;

    // 0x180d9e806: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1235;
    *(uint8_t*)0x7fff001fef36 = t1236;
    *(uint8_t*)0x7fff001fef35 = t1237;
    *(uint8_t*)0x7fff001fef34 = t1238;
    *(uint8_t*)0x7fff001fef33 = t1239;
    *(uint8_t*)0x7fff001fef32 = t1240;
    *(uint8_t*)0x7fff001fef31 = t1241;
    *(uint64_t*)0x7fff001fef30 = v13710;

    // 0x180d9e835: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e83d: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e851: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e85c: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e8c3: mov qword ptr [r10 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v14133;

    // 0x180d9e8e2: mov qword ptr [r10 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t1242;
    *(uint8_t*)0x7fff001fef7e = t1243;
    *(uint8_t*)0x7fff001fef7d = t1244;
    *(uint8_t*)0x7fff001fef7c = t1245;
    *(uint8_t*)0x7fff001fef7b = t1246;
    *(uint8_t*)0x7fff001fef7a = t1247;
    *(uint8_t*)0x7fff001fef79 = t1248;
    *(uint64_t*)0x7fff001fef78 = v14170;

    // 0x180d9e94d: mov qword ptr [r10 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v14310;

    // 0x180d9e98d: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1249;
    *(uint8_t*)0x7fff001fefde = t1250;
    *(uint8_t*)0x7fff001fefdd = t1251;
    *(uint8_t*)0x7fff001fefdc = t1252;
    *(uint8_t*)0x7fff001fefdb = t1253;
    *(uint8_t*)0x7fff001fefda = t1254;
    *(uint8_t*)0x7fff001fefd9 = t1255;
    *(uint64_t*)0x7fff001fefd8 = v14375;

    // 0x1803f64aa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1803f64af;

    // 0x1803f64b7: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1803f64bc;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t1256;
    *(uint8_t*)0x7fff001feff6 = t1257;
    *(uint8_t*)0x7fff001feff5 = t1258;
    *(uint8_t*)0x7fff001feff4 = t1259;
    *(uint8_t*)0x7fff001feff3 = t1260;
    *(uint8_t*)0x7fff001feff2 = t1261;
    *(uint8_t*)0x7fff001feff1 = t1262;
    *(uint64_t*)0x7fff001feff0 = v14610;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t1263;
    *(uint8_t*)0x7fff001fefee = t1264;
    *(uint8_t*)0x7fff001fefed = t1265;
    *(uint8_t*)0x7fff001fefec = t1266;
    *(uint8_t*)0x7fff001fefeb = t1267;
    *(uint8_t*)0x7fff001fefea = t1268;
    *(uint8_t*)0x7fff001fefe9 = t1269;
    *(uint64_t*)0x7fff001fefe8 = v14614;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t1270;
    *(uint8_t*)0x7fff001fefe6 = t1271;
    *(uint8_t*)0x7fff001fefe5 = t1272;
    *(uint8_t*)0x7fff001fefe4 = t1273;
    *(uint8_t*)0x7fff001fefe3 = t1274;
    *(uint8_t*)0x7fff001fefe2 = t1275;
    *(uint8_t*)0x7fff001fefe1 = t1276;
    *(uint64_t*)0x7fff001fefe0 = v14634;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14624;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1277;
    *(uint8_t*)0x7fff001fefd6 = t1278;
    *(uint8_t*)0x7fff001fefd5 = t1279;
    *(uint8_t*)0x7fff001fefd4 = t1280;
    *(uint8_t*)0x7fff001fefd3 = t1281;
    *(uint8_t*)0x7fff001fefd2 = t1282;
    *(uint8_t*)0x7fff001fefd1 = t1283;
    *(uint64_t*)0x7fff001fefd0 = v14630;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t1284;
    *(uint8_t*)0x7fff001fefce = t1285;
    *(uint8_t*)0x7fff001fefcd = t1286;
    *(uint8_t*)0x7fff001fefcc = t1287;
    *(uint8_t*)0x7fff001fefcb = t1288;
    *(uint8_t*)0x7fff001fefca = t1289;
    *(uint8_t*)0x7fff001fefc9 = t1290;
    *(uint64_t*)0x7fff001fefc8 = v14588;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1291;
    *(uint8_t*)0x7fff001fefc6 = t1292;
    *(uint8_t*)0x7fff001fefc5 = t1293;
    *(uint8_t*)0x7fff001fefc4 = t1294;
    *(uint8_t*)0x7fff001fefc3 = t1295;
    *(uint8_t*)0x7fff001fefc2 = t1296;
    *(uint8_t*)0x7fff001fefc1 = t1297;
    *(uint64_t*)0x7fff001fefc0 = v14644;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t1298;
    *(uint8_t*)0x7fff001fefbe = t1299;
    *(uint8_t*)0x7fff001fefbd = t1300;
    *(uint8_t*)0x7fff001fefbc = t1301;
    *(uint8_t*)0x7fff001fefbb = t1302;
    *(uint8_t*)0x7fff001fefba = t1303;
    *(uint8_t*)0x7fff001fefb9 = t1304;
    *(uint64_t*)0x7fff001fefb8 = v14622;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v14770;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v14770;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t1305;
    *(uint8_t*)0x7fff001fefb6 = t1306;
    *(uint8_t*)0x7fff001fefb5 = t1307;
    *(uint8_t*)0x7fff001fefb4 = t1308;
    *(uint8_t*)0x7fff001fefb3 = t1309;
    *(uint8_t*)0x7fff001fefb2 = t1310;
    *(uint8_t*)0x7fff001fefb1 = t1311;
    *(uint64_t*)0x7fff001fefb0 = v14772;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14875;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v14817;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t1312;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t1313;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t1314;
    *(uint8_t*)0x7fff001fefae = t1315;
    *(uint8_t*)0x7fff001fefad = t1316;
    *(uint8_t*)0x7fff001fefac = t1317;
    *(uint8_t*)0x7fff001fefab = t1318;
    *(uint8_t*)0x7fff001fefaa = t1319;
    *(uint8_t*)0x7fff001fefa9 = t1320;
    *(uint64_t*)0x7fff001fefa8 = v14894;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t1321;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1322;
    *(uint8_t*)0x7fff001fefa6 = t1323;
    *(uint8_t*)0x7fff001fefa5 = t1324;
    *(uint8_t*)0x7fff001fefa4 = t1325;
    *(uint8_t*)0x7fff001fefa3 = t1326;
    *(uint8_t*)0x7fff001fefa2 = t1327;
    *(uint8_t*)0x7fff001fefa1 = t1328;
    *(uint64_t*)0x7fff001fefa0 = v14616;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1329;
    *(uint8_t*)0x0 = t1329;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1330;
    *(uint8_t*)0x0 = t1330;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1331;
    *(uint8_t*)0x0 = t1331;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1332;
    *(uint8_t*)0x0 = t1332;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1333;
    *(uint8_t*)0x0 = t1333;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1334;
    *(uint8_t*)0x0 = t1334;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1335;
    *(uint8_t*)0x0 = t1335;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1336;
    *(uint8_t*)0x0 = t1336;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1337;
    *(uint8_t*)0x0 = t1337;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1338;
    *(uint8_t*)0x0 = t1338;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1339;
    *(uint8_t*)0x0 = t1339;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1340;
    *(uint8_t*)0x0 = t1340;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1341;
    *(uint8_t*)0x0 = t1341;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1342;
    *(uint8_t*)0x0 = t1342;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1343;
    *(uint8_t*)0x0 = t1343;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1344;
    *(uint8_t*)0x0 = t1344;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1345;
    *(uint8_t*)0x0 = t1345;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1346;
    *(uint8_t*)0x0 = t1346;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1347;
    *(uint8_t*)0x0 = t1347;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1348;
    *(uint8_t*)0x0 = t1348;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1349;
    *(uint8_t*)0x0 = t1349;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1350;
    *(uint8_t*)0x0 = t1350;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1351;
    *(uint8_t*)0x0 = t1351;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1352;
    *(uint8_t*)0x0 = t1352;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1353;
    *(uint8_t*)0x0 = t1353;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1354;
    *(uint8_t*)0x0 = t1354;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1355;
    *(uint8_t*)0x0 = t1355;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1356;
    *(uint8_t*)0x0 = t1356;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1357;
    *(uint8_t*)0x0 = t1357;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1358;
    *(uint8_t*)0x0 = t1358;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1359;
    *(uint8_t*)0x0 = t1359;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1360;
    *(uint8_t*)0x0 = t1360;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1361;
    *(uint8_t*)0x0 = t1361;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1362;
    *(uint8_t*)0x0 = t1362;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1363;
    *(uint8_t*)0x0 = t1363;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1364;
    *(uint8_t*)0x0 = t1364;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1365;
    *(uint8_t*)0x0 = t1365;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1366;
    *(uint8_t*)0x0 = t1366;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1367;
    *(uint8_t*)0x0 = t1367;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1368;
    *(uint8_t*)0x0 = t1368;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1369;
    *(uint8_t*)0x0 = t1369;
```
