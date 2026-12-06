# Devirtualized pseudocode — chain bdll_1803c8861

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c8861` |
| seed | `0xa7c7b2e88fd88c9e` |
| insns_emulated | `4000` |
| expected_insns | `5618` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1811d6582` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3688 |
| raw mem_writes | 2333 |
| stmts after lifting | 6021 |
| constant-only writes before fold | 3918 |
| constant-only writes after fold  | 3918 |
| byte-stores coalesced | 233 |
| stmts killed by DCE | 2850 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x4d87546343723318
   rcx = 0x8
   rdx = 0xd3171c8b935763b9
   r12 = 0x1
   r13 = 0x1
   rsp = 0x7fff001feb50
   rip = 0x1811d6585
```

## CSE common sub-expressions

```
    t1 = (v2884 - v2807)
    t2 = (v2886 - v2831)
    t3 = (v2902 + v2894)
    t4 = (v2831 + v2807)
    t5 = (v2945 ^ v2943)
    t6 = (v2947 * v2943)
    t7 = (v2958 >> 0x3c)
    t8 = (v2967 >> 0x20)
    t9 = (v2969 >> (zext<64>(extract<7:0>(v2960)) & 0x3f))
   t10 = (v2924 + v2912)
   t11 = (v2976 ^ v2954)
   t12 = (v3002 * v2943)
   t13 = (v3015 ^ v3013)
   t14 = (v3017 * v3013)
   t15 = (v3028 >> 0x3c)
   t16 = (v3037 >> 0x20)
   t17 = (v3039 >> (zext<64>(extract<7:0>(v3030)) & 0x3f))
   t18 = (v3046 ^ v3024)
   t19 = (v3053 * v3013)
   t20 = (v3060 ^ v3009)
   t21 = (v3071 ^ v3064)
   t22 = (v3082 ^ v3080)
   t23 = (v3086 * v3080)
   t24 = (v3097 >> 0x3c)
   t25 = (v3106 >> 0x20)
   t26 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t27 = (v3115 ^ v3093)
   t28 = (v3122 * v3080)
   t29 = (v3129 ^ v3009)
   t30 = (v3140 ^ v3133)
   t31 = (v3142 | v3073)
   t32 = concat(0x0, ((v3161 == 1) ? 0x1 : 0x0))
   t33 = (v3167 ^ v3165)
   t34 = (v3180 * v3165)
   t35 = (v3191 >> 0x3c)
   t36 = (v3200 >> 0x20)
   t37 = (v3202 >> (zext<64>(extract<7:0>(v3193)) & 0x3f))
   t38 = (v3209 ^ v3187)
   t39 = (v3216 * v3165)
   t40 = (v3223 ^ v3009)
   t41 = concat(0x0, ((v3249 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3253)
   t43 = (v3313 ^ v3311)
   t44 = (v3315 * v3311)
   t45 = (v3326 >> 0x3c)
   t46 = (v3335 >> 0x20)
   t47 = (v3337 >> (zext<64>(extract<7:0>(v3328)) & 0x3f))
   t48 = (v3344 ^ v3322)
   t49 = (v3372 * v3311)
   t50 = (v3379 ^ v3009)
   t51 = (v3392 + v3385)
   t52 = (v3587 * v3254)
   t53 = (v3600 + v2234)
   t54 = (v3394 * v3254)
   t55 = (v3647 - v3623)
   t56 = (v3657 + v3623)
   t57 = (v3837 - v3829)
   t58 = (v3847 + v3839)
   t59 = (v4099 - v3890)
   t60 = (v4413 - v3890)
   t61 = (v4426 - v4109)
   t62 = (v4455 + v4447)
   t63 = (v4496 ^ v4494)
   t64 = (v4498 * v4494)
   t65 = (v4509 >> 0x3c)
   t66 = (v4529 >> 0x20)
   t67 = (v4531 >> (zext<64>(extract<7:0>(v4511)) & 0x3f))
   t68 = (v4538 ^ v4505)
   t69 = (v4562 * v4494)
   t70 = (v4575 ^ v4573)
   t71 = (v4577 * v4573)
   t72 = (v4588 >> 0x3c)
   t73 = (v4597 >> 0x20)
   t74 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t75 = (v4606 ^ v4584)
   t76 = (v4613 * v4573)
   t77 = (v4620 ^ v4569)
   t78 = (v4633 ^ v4631)
   t79 = (v4635 * v4631)
   t80 = (v4646 >> 0x3c)
   t81 = (v4655 >> 0x20)
   t82 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t83 = (v4671 ^ v4624)
   t84 = (v4664 ^ v4642)
   t85 = (v4680 * v4631)
   t86 = (v4687 ^ v4569)
   t87 = (v4698 ^ v4691)
   t88 = (v4718 + v3890)
   t89 = (v4728 - v4720)
   t90 = (v4700 | v4673)
   t91 = concat(extract<63:8>(v4755), ((v4760 == 1) ? 0x1 : 0x0))
   t92 = (v4766 ^ v4764)
   t93 = (v4768 * v4764)
   t94 = (v4779 >> 0x3c)
   t95 = (v4788 >> 0x20)
   t96 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
   t97 = (v4797 ^ v4775)
   t98 = (v4804 * v4764)
   t99 = concat(extract<63:8>(v4755), 0x0)
  t100 = (v4811 ^ v4569)
  t101 = concat(0x0, ((v4844 == 1) ? 0x1 : 0x0))
  t102 = (v4288 ^ v4981)
  t103 = (v4983 * v4981)
  t104 = (v4994 >> 0x3c)
  t105 = (v5003 >> 0x20)
  t106 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
  t107 = (v5019 * v5021)
  t108 = (v5027 + v5023)
  t109 = (v5023 - v5039)
  t110 = (v5051 + v5043)
  t111 = (v5012 ^ v4990)
  t112 = (v5076 * v4981)
  t113 = (v5083 ^ v4569)
  t114 = (v5087 - v3890)
  t115 = (v5094 - v4109)
  t116 = (v5126 + v5118)
  t117 = (v4720 + v4197)
  t118 = (v5152 + v5144)
  t119 = (v5178 - v5176)
  t120 = (v5217 * v5219)
  t121 = (v5235 * v5021)
  t122 = (v5021 | v5037)
  t123 = (v5241 | v5210)
  t124 = (v5180 * v5264)
  t125 = (v5271 + v5176)
  t126 = (v5307 - v5237)
  t127 = (v5227 - v5237)
  t128 = (v5341 + v5323)
  t129 = (v5343 - v5323)
  t130 = (v5367 + v5351)
  t131 = (v5392 - v5394)
  t132 = (v5396 * v5264)
  t133 = (v5404 + v5394)
  t134 = (v5429 - v5427)
  t135 = (v5466 - v5464)
  t136 = (v5468 * v5264)
  t137 = (v5476 + v5464)
  t138 = (v5621 + v5613)
  t139 = (v5613 - v5631)
  t140 = (v5643 + v5635)
  t141 = (v5665 + v5657)
  t142 = (v5039 + v3604)
  t143 = (v5687 + v5631)
  t144 = (v5719 + v5711)
  t145 = (v5721 + v5168)
  t146 = zext<?>(v6670)
  t147 = zext<?>(v6673)
  t148 = zext<?>(v6681)
  t149 = zext<?>(v6684)
  t150 = (v6692 >> 0x1b)
  t151 = zext<?>(v6712)
  t152 = zext<?>(v6715)
  t153 = zext<?>(v6731)
  t154 = (v6732 << 0x1b)
  t155 = (v6685 | v6742)
  t156 = zext<?>(v6756)
  t157 = (v6764 >> 0x36)
  t158 = concat(extract<63:16>(v6766), (extract<15:0>(v6766) + zext<?>(v6775)))
  t159 = zext<?>(v6790)
  t160 = (v6791 << 0x36)
  t161 = (v6749 & v6800)
  t162 = (v6802 | v6793)
  t163 = (v6831 - v6809)
  t164 = (v11394 - v11396)
  t165 = (v11690 * v6322)
  t166 = (v11696 & v11692)
  t167 = (v11716 & v11679)
  t168 = (v11732 >> 0x26)
  t169 = zext<?>(v11760)
  t170 = (v11761 << 0x26)
  t171 = (v11769 + v11718)
  t172 = (v11776 + v11792)
  t173 = (v12343 & v12351)
  t174 = zext<?>(v12439)
  t175 = (v12440 << 0x26)
  t176 = (v12448 | v12353)
  t177 = (v12387 - v12455)
  t178 = zext<?>(v12524)
  t179 = zext<?>(v12529)
  t180 = zext<?>(v12534)
  t181 = zext<?>(v12537)
  t182 = zext<?>(v12546)
  t183 = zext<?>(v12563)
  t184 = zext<?>(v12614)
  t185 = zext<?>(v12622)
  t186 = zext<?>(v12630)
  t187 = zext<?>(v12647)
  t188 = concat(extract<63:16>(v12648), (extract<15:0>(v12647) + zext<?>(v12680)))
  t189 = zext<?>(v12694)
  t190 = zext<?>(v12703)
  t191 = zext<?>(v12711)
  t192 = (v12815 + v6244)
  t193 = (v12975 + v12929)
  t194 = concat(extract<63:8>(v13223), 0x1)
  t195 = (v13439 * v6322)
  t196 = (v13447 ^ v13445)
  t197 = (v13449 * v13445)
  t198 = (v13460 >> 0x3c)
  t199 = (v13469 >> 0x20)
  t200 = (v13471 >> (zext<64>(extract<7:0>(v13462)) & 0x3f))
  t201 = (v13478 ^ v13456)
  t202 = (v13485 * v13445)
  t203 = (v13498 ^ v13496)
  t204 = (v13500 * v13496)
  t205 = (v13511 >> 0x3c)
  t206 = (v13520 >> 0x20)
  t207 = (v13522 >> (zext<64>(extract<7:0>(v13513)) & 0x3f))
  t208 = (v13529 ^ v13507)
  t209 = (v13536 * v13496)
  t210 = (v13492 ^ v13601)
  t211 = concat(0x0, ((v13627 == 0) ? 0x1 : 0x0))
  t212 = (v13648 ^ v13646)
  t213 = (v13650 * v13646)
  t214 = (v13661 >> 0x3c)
  t215 = (v13670 >> 0x20)
  t216 = (v13672 >> (zext<64>(extract<7:0>(v13663)) & 0x3f))
  t217 = (v13679 ^ v13657)
  t218 = (v13686 * v13646)
  t219 = (v13693 ^ v13601)
  t220 = concat(0x0, ((v13719 == 0) ? 0x1 : 0x0))
  t221 = concat(0xe9c593698b8aa8, ((v13719 == 1) ? 0x1 : 0x0))
  t222 = (v13742 ^ v13740)
  t223 = (v13744 * v13740)
  t224 = (v13755 >> 0x3c)
  t225 = (v13764 >> 0x20)
  t226 = (v13766 >> (zext<64>(extract<7:0>(v13757)) & 0x3f))
  t227 = (v13773 ^ v13751)
  t228 = (v13780 * v13740)
  t229 = (v13787 ^ v13601)
  t230 = concat(0x0, ((v13813 == 0) ? 0x1 : 0x0))
  t231 = concat(0x0, ((v13813 == 1) ? 0x1 : 0x0))
  t232 = (v13836 ^ v13834)
  t233 = (v13838 * v13834)
  t234 = (v13849 >> 0x3c)
  t235 = (v13858 >> 0x20)
  t236 = (v13860 >> (zext<64>(extract<7:0>(v13851)) & 0x3f))
  t237 = (v13867 ^ v13845)
  t238 = (v13874 * v13834)
  t239 = (v13881 ^ v13601)
  t240 = (v13885 - v12973)
  t241 = (v13934 + v13926)
  t242 = concat(0xe9c593698b8aa8, (((v13719 == 1) ? 0x1 : 0x0) & ((v13627 == 1) ? 0x1 : 0x0)))
  t243 = concat(0xe9c593698b8aa8, ((((v13719 == 1) ? 0x1 : 0x0) & ((v13627 == 1) ? 0x1 : 0x0)) & ((v13813 == 1) ? 0x1 : 0x0)))
  t244 = zext<?>(v13959)
  t245 = (v14502 + v14494)
  t246 = (v14546 ^ v14544)
  t247 = (v14548 * v14544)
  t248 = (v14559 >> 0x3c)
  t249 = (v14568 >> 0x20)
  t250 = (v14570 >> (zext<64>(extract<7:0>(v14561)) & 0x3f))
  t251 = (v14577 ^ v14555)
  t252 = (v13441 ^ v14591)
  t253 = (v14593 * v14591)
  t254 = (v14604 >> 0x3c)
  t255 = (v14613 >> 0x20)
  t256 = (v14615 >> (zext<64>(extract<7:0>(v14606)) & 0x3f))
  t257 = (v14584 * v14544)
  t258 = (v14622 ^ v14600)
  t259 = (v14633 * v14591)
  t260 = (v14640 ^ v14629)
  t261 = (v14662 ^ v14644)
  t262 = (v14671 - v14664)
  t263 = (v14681 + v14673)
  t264 = (v14691 | v13629)
  t265 = (v14718 | v11531)
  t266 = (v14720 | v14711)
  t267 = (v14747 + v14664)
  t268 = (v14683 * v14734)
  t269 = (v15048 + v14749)
  t270 = concat(0x0, (((v13813 == 1) ? 0x1 : 0x0) & ((v13719 == 1) ? 0x1 : 0x0)))
  t271 = concat(0x0, ((((v13813 == 1) ? 0x1 : 0x0) & ((v13719 == 1) ? 0x1 : 0x0)) & ((v13627 == 1) ? 0x1 : 0x0)))
  t272 = zext<?>(v16235)
  t273 = zext<?>(v16257)
  t274 = (v16438 * v16440)
  t275 = (v16472 * v16440)
  t276 = (v16506 * v16452)
  t277 = (v16512 * v16440)
  t278 = (v14749 + v16531)
  t279 = (v16660 * v12538)
  t280 = (v16662 - v16675)
  t281 = (v16699 - v16689)
  t282 = (v16701 + v16668)
  t283 = -(v16689)
  t284 = (v16739 + v16731)
  t285 = -(v16822)
  t286 = (v16884 * v16886)
  t287 = (v16888 + v16697)
  t288 = (v16900 ^ v14644)
  t289 = (v16697 + v16902)
  t290 = (v16909 + v16917)
  t291 = (v16919 + v16874)
  t292 = (v16874 + v6387)
  t293 = (v17096 * v6335)
  t294 = (v17121 * v16886)
  t295 = (v16892 + v16902)
  t296 = (v17156 + v16917)
  t297 = (v16882 * v16886)
  t298 = (v17204 * v16886)
  t299 = (v17269 ^ v14644)
  t300 = (v17278 + v17271)
  t301 = (v17280 ^ v17288)
  t302 = (v17297 - v17290)
  t303 = (v17299 * v14727)
  t304 = (v17307 + v17290)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2048)
  t327 = extract<55:48>(v2048)
  t328 = extract<47:40>(v2048)
  t329 = extract<39:32>(v2048)
  t330 = extract<31:24>(v2048)
  t331 = extract<23:16>(v2048)
  t332 = extract<15:8>(v2048)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2247)
  t362 = extract<55:48>(v2247)
  t363 = extract<47:40>(v2247)
  t364 = extract<39:32>(v2247)
  t365 = extract<31:24>(v2247)
  t366 = extract<23:16>(v2247)
  t367 = extract<15:8>(v2247)
  t368 = extract<63:56>(v2058)
  t369 = extract<55:48>(v2058)
  t370 = extract<47:40>(v2058)
  t371 = extract<39:32>(v2058)
  t372 = extract<31:24>(v2058)
  t373 = extract<23:16>(v2058)
  t374 = extract<15:8>(v2058)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2057)
  t383 = extract<55:48>(v2057)
  t384 = extract<47:40>(v2057)
  t385 = extract<39:32>(v2057)
  t386 = extract<31:24>(v2057)
  t387 = extract<23:16>(v2057)
  t388 = extract<15:8>(v2057)
  t389 = extract<63:56>(v2807)
  t390 = extract<55:48>(v2807)
  t391 = extract<47:40>(v2807)
  t392 = extract<39:32>(v2807)
  t393 = extract<31:24>(v2807)
  t394 = extract<23:16>(v2807)
  t395 = extract<15:8>(v2807)
  t396 = extract<63:56>(v2983)
  t397 = extract<55:48>(v2983)
  t398 = extract<47:40>(v2983)
  t399 = extract<39:32>(v2983)
  t400 = extract<31:24>(v2983)
  t401 = extract<23:16>(v2983)
  t402 = extract<15:8>(v2983)
  t403 = extract<63:56>(v3084)
  t404 = extract<55:48>(v3084)
  t405 = extract<47:40>(v3084)
  t406 = extract<39:32>(v3084)
  t407 = extract<31:24>(v3084)
  t408 = extract<23:16>(v3084)
  t409 = extract<15:8>(v3084)
  t410 = (v3227 - v3234)
  t411 = (extract<31:0>(v3251) & extract<31:0>(v3163))
  t412 = extract<63:56>(v3254)
  t413 = extract<55:48>(v3254)
  t414 = extract<47:40>(v3254)
  t415 = extract<39:32>(v3254)
  t416 = extract<31:24>(v3253)
  t417 = extract<23:16>(v3253)
  t418 = extract<15:8>(v3253)
  t419 = extract<63:56>(v3604)
  t420 = extract<55:48>(v3604)
  t421 = extract<47:40>(v3604)
  t422 = extract<39:32>(v3604)
  t423 = extract<31:24>(v3604)
  t424 = extract<23:16>(v3604)
  t425 = extract<15:8>(v3604)
  t426 = extract<63:56>(v4210)
  t427 = extract<55:48>(v4210)
  t428 = extract<47:40>(v4210)
  t429 = extract<39:32>(v4210)
  t430 = extract<31:24>(v4210)
  t431 = extract<23:16>(v4210)
  t432 = extract<15:8>(v4210)
  t433 = extract<63:56>(v4223)
  t434 = extract<55:48>(v4223)
  t435 = extract<47:40>(v4223)
  t436 = extract<39:32>(v4223)
  t437 = extract<31:24>(v4223)
  t438 = extract<23:16>(v4223)
  t439 = extract<15:8>(v4223)
  t440 = extract<63:56>(v4236)
  t441 = extract<55:48>(v4236)
  t442 = extract<47:40>(v4236)
  t443 = extract<39:32>(v4236)
  t444 = extract<31:24>(v4236)
  t445 = extract<23:16>(v4236)
  t446 = extract<15:8>(v4236)
  t447 = extract<63:56>(v4249)
  t448 = extract<55:48>(v4249)
  t449 = extract<47:40>(v4249)
  t450 = extract<39:32>(v4249)
  t451 = extract<31:24>(v4249)
  t452 = extract<23:16>(v4249)
  t453 = extract<15:8>(v4249)
  t454 = extract<63:56>(v4262)
  t455 = extract<55:48>(v4262)
  t456 = extract<47:40>(v4262)
  t457 = extract<39:32>(v4262)
  t458 = extract<31:24>(v4262)
  t459 = extract<23:16>(v4262)
  t460 = extract<15:8>(v4262)
  t461 = extract<63:56>(v4275)
  t462 = extract<55:48>(v4275)
  t463 = extract<47:40>(v4275)
  t464 = extract<39:32>(v4275)
  t465 = extract<31:24>(v4275)
  t466 = extract<23:16>(v4275)
  t467 = extract<15:8>(v4275)
  t468 = extract<63:56>(v3890)
  t469 = extract<55:48>(v3890)
  t470 = extract<47:40>(v3890)
  t471 = extract<39:32>(v3890)
  t472 = extract<31:24>(v3890)
  t473 = extract<23:16>(v3890)
  t474 = extract<15:8>(v3890)
  t475 = extract<63:56>(v4109)
  t476 = extract<55:48>(v4109)
  t477 = extract<47:40>(v4109)
  t478 = extract<39:32>(v4109)
  t479 = extract<31:24>(v4109)
  t480 = extract<23:16>(v4109)
  t481 = extract<15:8>(v4109)
  t482 = (v4822 - v4829)
  t483 = extract<63:56>(v4966)
  t484 = extract<55:48>(v4966)
  t485 = extract<47:40>(v4966)
  t486 = extract<39:32>(v4966)
  t487 = extract<31:24>(v4966)
  t488 = extract<23:16>(v4966)
  t489 = extract<15:8>(v4966)
  t490 = extract<63:56>(v5168)
  t491 = extract<55:48>(v5168)
  t492 = extract<47:40>(v5168)
  t493 = extract<39:32>(v5168)
  t494 = extract<31:24>(v5168)
  t495 = extract<23:16>(v5168)
  t496 = extract<15:8>(v5168)
  t497 = extract<63:56>(v5275)
  t498 = extract<55:48>(v5275)
  t499 = extract<47:40>(v5275)
  t500 = extract<39:32>(v5275)
  t501 = extract<31:24>(v5275)
  t502 = extract<23:16>(v5275)
  t503 = extract<15:8>(v5275)
  t504 = extract<63:56>(v5371)
  t505 = extract<55:48>(v5371)
  t506 = extract<47:40>(v5371)
  t507 = extract<39:32>(v5371)
  t508 = extract<31:24>(v5371)
  t509 = extract<23:16>(v5371)
  t510 = extract<15:8>(v5371)
  t511 = extract<63:56>(v5408)
  t512 = extract<55:48>(v5408)
  t513 = extract<47:40>(v5408)
  t514 = extract<39:32>(v5408)
  t515 = extract<31:24>(v5408)
  t516 = extract<23:16>(v5408)
  t517 = extract<15:8>(v5408)
  t518 = extract<63:56>(v5445)
  t519 = extract<55:48>(v5445)
  t520 = extract<47:40>(v5445)
  t521 = extract<39:32>(v5445)
  t522 = extract<31:24>(v5445)
  t523 = extract<23:16>(v5445)
  t524 = extract<15:8>(v5445)
  t525 = extract<63:56>(v5480)
  t526 = extract<55:48>(v5480)
  t527 = extract<47:40>(v5480)
  t528 = extract<39:32>(v5480)
  t529 = extract<31:24>(v5480)
  t530 = extract<23:16>(v5480)
  t531 = extract<15:8>(v5480)
  t532 = extract<63:56>(v5499)
  t533 = extract<55:48>(v5499)
  t534 = extract<47:40>(v5499)
  t535 = extract<39:32>(v5499)
  t536 = extract<31:24>(v5499)
  t537 = extract<23:16>(v5499)
  t538 = extract<15:8>(v5499)
  t539 = extract<63:56>(v5747)
  t540 = extract<55:48>(v5747)
  t541 = extract<47:40>(v5747)
  t542 = extract<39:32>(v5747)
  t543 = extract<31:24>(v5747)
  t544 = extract<23:16>(v5747)
  t545 = extract<15:8>(v5747)
  t546 = extract<63:56>(v6244)
  t547 = extract<55:48>(v6244)
  t548 = extract<47:40>(v6244)
  t549 = extract<39:32>(v6244)
  t550 = extract<31:24>(v6244)
  t551 = extract<23:16>(v6244)
  t552 = extract<15:8>(v6244)
  t553 = extract<63:56>(v6257)
  t554 = extract<55:48>(v6257)
  t555 = extract<47:40>(v6257)
  t556 = extract<39:32>(v6257)
  t557 = extract<31:24>(v6257)
  t558 = extract<23:16>(v6257)
  t559 = extract<15:8>(v6257)
  t560 = extract<63:56>(v6296)
  t561 = extract<55:48>(v6296)
  t562 = extract<47:40>(v6296)
  t563 = extract<39:32>(v6296)
  t564 = extract<31:24>(v6296)
  t565 = extract<23:16>(v6296)
  t566 = extract<15:8>(v6296)
  t567 = extract<63:56>(v6309)
  t568 = extract<55:48>(v6309)
  t569 = extract<47:40>(v6309)
  t570 = extract<39:32>(v6309)
  t571 = extract<31:24>(v6309)
  t572 = extract<23:16>(v6309)
  t573 = extract<15:8>(v6309)
  t574 = extract<63:56>(v6322)
  t575 = extract<55:48>(v6322)
  t576 = extract<47:40>(v6322)
  t577 = extract<39:32>(v6322)
  t578 = extract<31:24>(v6322)
  t579 = extract<23:16>(v6322)
  t580 = extract<15:8>(v6322)
  t581 = extract<63:56>(v6335)
  t582 = extract<55:48>(v6335)
  t583 = extract<47:40>(v6335)
  t584 = extract<39:32>(v6335)
  t585 = extract<31:24>(v6335)
  t586 = extract<23:16>(v6335)
  t587 = extract<15:8>(v6335)
  t588 = extract<63:56>(v6348)
  t589 = extract<55:48>(v6348)
  t590 = extract<47:40>(v6348)
  t591 = extract<39:32>(v6348)
  t592 = extract<31:24>(v6348)
  t593 = extract<23:16>(v6348)
  t594 = extract<15:8>(v6348)
  t595 = extract<63:56>(v6361)
  t596 = extract<55:48>(v6361)
  t597 = extract<47:40>(v6361)
  t598 = extract<39:32>(v6361)
  t599 = extract<31:24>(v6361)
  t600 = extract<23:16>(v6361)
  t601 = extract<15:8>(v6361)
  t602 = extract<31:0>(v6668)
  t603 = (v6670 & 0x7ffffff)
  t604 = extract<31:0>((0x10 + v6387))
  t605 = (v6681 & 0x7ffffff)
  t606 = extract<63:56>(v6387)
  t607 = extract<55:48>(v6387)
  t608 = extract<47:40>(v6387)
  t609 = extract<39:32>(v6387)
  t610 = extract<31:24>(v6387)
  t611 = extract<23:16>(v6387)
  t612 = extract<15:8>(v6387)
  t613 = extract<31:0>(v6705)
  t614 = (v6712 & 0x7ffffff)
  t615 = (v6684 - v6673)
  t616 = (extract<31:0>(v6705) + zext<?>(v6725))
  t617 = (v6731 & 0x7ffffff)
  t618 = (v6756 - v6715)
  t619 = (extract<15:0>(v6766) + zext<?>(v6775))
  t620 = zext<?>(v6789)
  t621 = extract<63:56>(v6809)
  t622 = extract<55:48>(v6809)
  t623 = extract<47:40>(v6809)
  t624 = extract<39:32>(v6809)
  t625 = extract<31:24>(v6809)
  t626 = extract<23:16>(v6809)
  t627 = extract<15:8>(v6809)
  t628 = extract<63:56>(v6833)
  t629 = extract<55:48>(v6833)
  t630 = extract<47:40>(v6833)
  t631 = extract<39:32>(v6833)
  t632 = extract<31:24>(v6833)
  t633 = extract<23:16>(v6833)
  t634 = extract<15:8>(v6833)
  t635 = extract<63:56>(v11698)
  t636 = extract<55:48>(v11698)
  t637 = extract<47:40>(v11698)
  t638 = extract<39:32>(v11698)
  t639 = extract<31:24>(v11698)
  t640 = extract<23:16>(v11698)
  t641 = extract<15:8>(v11698)
  t642 = extract<63:56>(v11734)
  t643 = extract<55:48>(v11734)
  t644 = extract<47:40>(v11734)
  t645 = extract<39:32>(v11734)
  t646 = extract<31:24>(v11734)
  t647 = extract<23:16>(v11734)
  t648 = extract<15:8>(v11734)
  t649 = (extract<31:0>(v11734) + zext<?>(v11754))
  t650 = (v12353 - v11698)
  t651 = (extract<31:0>(v11734) + zext<?>(v12433))
  t652 = extract<63:56>(v12455)
  t653 = extract<55:48>(v12455)
  t654 = extract<47:40>(v12455)
  t655 = extract<39:32>(v12455)
  t656 = extract<31:24>(v12455)
  t657 = extract<23:16>(v12455)
  t658 = extract<15:8>(v12455)
  t659 = extract<63:56>(v12481)
  t660 = extract<55:48>(v12481)
  t661 = extract<47:40>(v12481)
  t662 = extract<39:32>(v12481)
  t663 = extract<31:24>(v12481)
  t664 = extract<23:16>(v12481)
  t665 = extract<15:8>(v12481)
  t666 = (0x5fe5f1eb * extract<31:0>(v6309))
  t667 = (v12524 * 0xf70d7b0d)
  t668 = extract<31:0>((v12498 + v12530))
  t669 = (v12534 + 0xfe867d28)
  t670 = (0xe149ba0c + v12529)
  t671 = (v12546 + 0xfe867d28)
  t672 = extract<63:56>(v12538)
  t673 = extract<55:48>(v12538)
  t674 = extract<47:40>(v12538)
  t675 = extract<39:32>(v12538)
  t676 = extract<31:24>(v12537)
  t677 = extract<23:16>(v12537)
  t678 = extract<15:8>(v12537)
  t679 = (v12537 & 0xfffff)
  t680 = (v12563 & 0xfffff)
  t681 = (v12537 >> 0x14)
  t682 = (v12622 - v12614)
  t683 = extract<31:0>(v12686)
  t684 = (v12694 << 0x14)
  t685 = (v12703 | v12630)
  t686 = extract<31:24>(v12711)
  t687 = extract<23:16>(v12711)
  t688 = extract<15:8>(v12711)
  t689 = extract<63:56>(v13223)
  t690 = extract<55:48>(v13223)
  t691 = extract<47:40>(v13223)
  t692 = extract<39:32>(v13223)
  t693 = extract<31:24>(v13223)
  t694 = extract<23:16>(v13223)
  t695 = extract<15:8>(v13223)
  t696 = (v13605 - v13612)
  t697 = (v13697 - v13704)
  t698 = ((v13719 == 1) ? 0x1 : 0x0)
  t699 = (v13791 - v13798)
  t700 = ((v13813 == 1) ? 0x1 : 0x0)
  t701 = ((((v13719 == 1) ? 0x1 : 0x0) & ((v13627 == 1) ? 0x1 : 0x0)) & ((v13813 == 1) ? 0x1 : 0x0))
  t702 = zext<?>(v13958)
  t703 = extract<63:56>(v14525)
  t704 = extract<55:48>(v14525)
  t705 = extract<47:40>(v14525)
  t706 = extract<39:32>(v14525)
  t707 = extract<31:24>(v14525)
  t708 = extract<23:16>(v14525)
  t709 = extract<15:8>(v14525)
  t710 = extract<63:56>(v14644)
  t711 = extract<55:48>(v14644)
  t712 = extract<47:40>(v14644)
  t713 = extract<39:32>(v14644)
  t714 = extract<31:24>(v14644)
  t715 = extract<23:16>(v14644)
  t716 = extract<15:8>(v14644)
  t717 = extract<63:56>(v14727)
  t718 = extract<55:48>(v14727)
  t719 = extract<47:40>(v14727)
  t720 = extract<39:32>(v14727)
  t721 = extract<31:24>(v14727)
  t722 = extract<23:16>(v14727)
  t723 = extract<15:8>(v14727)
  t724 = extract<63:56>(v15052)
  t725 = extract<55:48>(v15052)
  t726 = extract<47:40>(v15052)
  t727 = extract<39:32>(v15052)
  t728 = extract<31:24>(v15052)
  t729 = extract<23:16>(v15052)
  t730 = extract<15:8>(v15052)
  t731 = extract<31:0>(v16228)
  t732 = ((((v13813 == 1) ? 0x1 : 0x0) & ((v13719 == 1) ? 0x1 : 0x0)) & ((v13627 == 1) ? 0x1 : 0x0))
  t733 = zext<?>(v16256)
  t734 = extract<63:56>(v16641)
  t735 = extract<55:48>(v16641)
  t736 = extract<47:40>(v16641)
  t737 = extract<39:32>(v16641)
  t738 = extract<31:24>(v16641)
  t739 = extract<23:16>(v16641)
  t740 = extract<15:8>(v16641)
  t741 = extract<63:56>(v16801)
  t742 = extract<55:48>(v16801)
  t743 = extract<47:40>(v16801)
  t744 = extract<39:32>(v16801)
  t745 = extract<31:24>(v16801)
  t746 = extract<23:16>(v16801)
  t747 = extract<15:8>(v16801)
  t748 = extract<63:56>(v17005)
  t749 = extract<55:48>(v17005)
  t750 = extract<47:40>(v17005)
  t751 = extract<39:32>(v17005)
  t752 = extract<31:24>(v17005)
  t753 = extract<23:16>(v17005)
  t754 = extract<15:8>(v17005)
  t755 = extract<63:56>(v17104)
  t756 = extract<55:48>(v17104)
  t757 = extract<47:40>(v17104)
  t758 = extract<39:32>(v17104)
  t759 = extract<31:24>(v17104)
  t760 = extract<23:16>(v17104)
  t761 = extract<15:8>(v17104)
  t762 = extract<63:56>(v17250)
  t763 = extract<55:48>(v17250)
  t764 = extract<47:40>(v17250)
  t765 = extract<39:32>(v17250)
  t766 = extract<31:24>(v17250)
  t767 = extract<23:16>(v17250)
  t768 = extract<15:8>(v17250)
  t769 = extract<63:56>(v17311)
  t770 = extract<55:48>(v17311)
  t771 = extract<47:40>(v17311)
  t772 = extract<39:32>(v17311)
  t773 = extract<31:24>(v17311)
  t774 = extract<23:16>(v17311)
  t775 = extract<15:8>(v17311)
  t776 = extract<7:0>(v12711)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815c7f5b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e230f6: mov rbp, rsp
    rbp = v2783;

    // 0x180e23100: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x180e23105: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180e23114: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x180e23129: mov rsi, rax
    rsi = v2824;

    // 0x180e2315d: mov rcx, rdi
    rcx = v2882;

    // 0x180e23160: sub rcx, rdx
    rcx = t1;

    // 0x180e23163: sub rcx, rsi
    rcx = t2;

    // 0x180e23170: add r8, rcx
    r8 = t3;

    // 0x180e23173: imul r8, r10
    r8 = v2904;

    // 0x180e23177: add rsi, rdx
    rsi = t4;

    // 0x180e2317a: mov rax, rsi
    rax = v2916;

    // 0x180e2319c: mov r11, rbx
    r11 = v2805;

    // 0x180e2319f: xor r11, r9
    r11 = t5;

    // 0x180e231a2: imul r11, r9
    r11 = t6;

    // 0x180e231a6: mov rcx, r11
    rcx = v2954;

    // 0x180e231a9: shr rcx, 0x3c
    rcx = t7;

    // 0x180e231ad: mov rsi, r11
    rsi = v2954;

    // 0x180e231b0: shr rsi, 0x20
    rsi = t8;

    // 0x180e231b4: shr rsi, cl
    rsi = t9;

    // 0x180e231b7: add rax, r8
    rax = t10;

    // 0x180e231be: xor rsi, r11
    rsi = t11;

    // 0x180e231c1: imul rsi, r9
    rsi = t12;

    // 0x180e231cf: mov r9, rbx
    r9 = v2805;

    // 0x180e231d2: xor r9, r8
    r9 = t13;

    // 0x180e231d5: imul r9, r8
    r9 = t14;

    // 0x180e231d9: mov rcx, r9
    rcx = v3024;

    // 0x180e231dc: shr rcx, 0x3c
    rcx = t15;

    // 0x180e231e0: mov r11, r9
    r11 = v3024;

    // 0x180e231e3: shr r11, 0x20
    r11 = t16;

    // 0x180e231e7: shr r11, cl
    r11 = t17;

    // 0x180e231ea: xor r11, r9
    r11 = t18;

    // 0x180e231ed: imul r11, r8
    r11 = t19;

    // 0x180e231f1: xor r11, rsi
    r11 = t20;

    // 0x180e231fe: xor r8, r11
    r8 = t21;

    // 0x180e2320b: mov r11, rbx
    r11 = v2805;

    // 0x180e2320e: mov r14, rbx
    r14 = v2805;

    // 0x180e23211: xor r11, r9
    r11 = t22;

    // 0x180e23214: imul r11, r9
    r11 = t23;

    // 0x180e23218: mov rcx, r11
    rcx = v3093;

    // 0x180e2321b: shr rcx, 0x3c
    rcx = t24;

    // 0x180e2321f: mov rbx, r11
    rbx = v3093;

    // 0x180e23222: shr rbx, 0x20
    rbx = t25;

    // 0x180e23226: shr rbx, cl
    rbx = t26;

    // 0x180e23229: xor rbx, r11
    rbx = t27;

    // 0x180e2322c: imul rbx, r9
    rbx = t28;

    // 0x180e23230: xor rbx, rsi
    rbx = t29;

    // 0x180e2323d: xor rcx, rbx
    rcx = t30;

    // 0x180e23242: or rcx, r8
    rcx = t31;

    // 0x180e23245: sete bl
    rbx = t32;

    // 0x180e23252: mov r9, r14
    r9 = v3084;

    // 0x180e2325c: xor r9, r8
    r9 = t33;

    // 0x180e2325f: imul r9, r8
    r9 = t34;

    // 0x180e23263: mov rcx, r9
    rcx = v3187;

    // 0x180e23266: shr rcx, 0x3c
    rcx = t35;

    // 0x180e2326a: mov r11, r9
    r11 = v3187;

    // 0x180e2326d: shr r11, 0x20
    r11 = t36;

    // 0x180e23271: shr r11, cl
    r11 = t37;

    // 0x180e23274: xor r11, r9
    r11 = t38;

    // 0x180e23277: imul r11, r8
    r11 = t39;

    // 0x180e2327b: xor r11, rsi
    r11 = t40;

    // 0x180e2328d: sete al
    rax = t41;

    // 0x180e23290: and eax, ebx
    rax = t42;

    // 0x180e232a2: imul rcx, r10
    rcx = v3271;

    // 0x180e232c4: mov r8, r14
    r8 = v3084;

    // 0x180e232c7: xor r8, rdi
    r8 = t43;

    // 0x180e232ca: imul r8, rdi
    r8 = t44;

    // 0x180e232ce: mov rcx, r8
    rcx = v3322;

    // 0x180e232d1: shr rcx, 0x3c
    rcx = t45;

    // 0x180e232d5: mov r9, r8
    r9 = v3322;

    // 0x180e232d8: shr r9, 0x20
    r9 = t46;

    // 0x180e232dc: shr r9, cl
    r9 = t47;

    // 0x180e232f0: xor r9, r8
    r9 = t48;

    // 0x180e232f3: imul r9, rdi
    r9 = t49;

    // 0x180e232f7: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180e232ff: xor r9, rsi
    r9 = t50;

    // 0x180e2330c: add r8, r9
    r8 = t51;

    // 0x180e23319: mov r9, rdi
    r9 = v3383;

    // 0x180e2331c: xor r9, rsi
    r9 = v3402;

    // 0x180e23323: mov rcx, r9
    rcx = v3413;

    // 0x180e2332a: mov rdx, r9
    rdx = v3413;

    // 0x180e2333e: mov r14, rdi
    r14 = v3383;

    // 0x180e23341: xor r14, r11
    r14 = v3442;

    // 0x180e23348: mov rcx, r14
    rcx = v3453;

    // 0x180e2334f: mov r15, r14
    r15 = v3453;

    // 0x180e23381: mov r11, rdi
    r11 = v3383;

    // 0x180e23384: xor r11, rsi
    r11 = v3520;

    // 0x180e2338b: mov rcx, r11
    rcx = v3531;

    // 0x180e23392: mov r14, r11
    r14 = v3531;

    // 0x180e233c4: imul rsi, rax
    rsi = t52;

    // 0x180e233c8: add rsi, qword ptr [r12 + 0x50]
    rsi = t53;

    // 0x180e233d4: imul r8, rax
    r8 = t54;

    // 0x180e233ef: sub rsi, r8
    rsi = t55;

    // 0x180e233f2: imul rsi, rax
    rsi = v3649;

    // 0x180e23407: mov r14, rdi
    r14 = v3383;

    // 0x180e2340a: xor r14, r11
    r14 = v3670;

    // 0x180e23411: mov rcx, r14
    rcx = v3681;

    // 0x180e23418: mov r15, r14
    r15 = v3681;

    // 0x180e2344a: mov r10, rcx
    r10 = v3751;

    // 0x180e2345b: mov r11, rdi
    r11 = v3383;

    // 0x180e2345e: xor r11, rax
    r11 = v3771;

    // 0x180e23465: mov rcx, r11
    rcx = v3782;

    // 0x180e2346c: mov r9, r11
    r9 = v3782;

    // 0x180e23480: add rsi, r8
    rsi = t56;

    // 0x180e23483: mov rax, r9
    rax = v3822;

    // 0x180e23486: sub rax, rsi
    rax = t57;

    // 0x180e23493: add rcx, rax
    rcx = t58;

    // 0x180e2349a: mov rdx, rcx
    rdx = v3857;

    // 0x180e234af: add rdx, rsi
    rdx = v3829;

    // 0x180e234b2: mov r10, rdx
    r10 = v3882;

    // 0x180e234bf: mov rsi, rdi
    rsi = v3383;

    // 0x180e234c2: xor rsi, rdx
    rsi = v3892;

    // 0x180e234c9: mov rcx, rsi
    rcx = v3903;

    // 0x180e234d0: mov r11, rsi
    r11 = v3903;

    // 0x180e234e7: mov r14, rdi
    r14 = v3383;

    // 0x180e234ea: xor r14, r8
    r14 = v3939;

    // 0x180e234f1: mov rcx, r14
    rcx = v3950;

    // 0x180e234f8: mov rsi, r14
    rsi = v3950;

    // 0x180e2351a: mov r8, rdi
    r8 = v3383;

    // 0x180e2351d: xor r8, rdx
    r8 = v4001;

    // 0x180e23524: mov rcx, r8
    rcx = v4012;

    // 0x180e2352b: mov r14, r8
    r14 = v4012;

    // 0x180e23570: sub rbx, r10
    rbx = t59;

    // 0x180e23573: imul rbx, rsi
    rbx = v4101;

    // 0x180e23587: mov r8, rdi
    r8 = v3383;

    // 0x180e2358a: xor r8, rsi
    r8 = v4122;

    // 0x180e23591: mov rcx, r8
    rcx = v4133;

    // 0x180e23598: mov r14, r8
    r14 = v4133;

    // 0x180e235bb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180e235c3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180e235cc: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e235d5: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180e235e4: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180e235f3: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180e23602: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180e23611: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x180e23619: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180e23632: mov rdx, qword ptr [rbp - 8]
    rdx = v2983;

    // 0x180e2364b: mov rdx, rcx
    rdx = v4326;

    // 0x180e2365c: xor rdi, rax
    rdi = v4346;

    // 0x180e23663: mov rcx, rdi
    rcx = v4355;

    // 0x180e2366a: mov rsi, rdi
    rsi = v4355;

    // 0x180e23682: mov rax, rsi
    rax = v4395;

    // 0x180e23689: sub rax, r10
    rax = t60;

    // 0x180e2368c: mov rsi, rbx
    rsi = v4109;

    // 0x180e23693: sub rax, rbx
    rax = t61;

    // 0x180e236a0: add rcx, rax
    rcx = t62;

    // 0x180e236a7: mov r14, rcx
    r14 = v4465;

    // 0x180e236c8: mov rdi, r15
    rdi = v4288;

    // 0x180e236cb: xor rdi, rdx
    rdi = t63;

    // 0x180e236ce: imul rdi, rdx
    rdi = t64;

    // 0x180e236d2: mov rcx, rdi
    rcx = v4505;

    // 0x180e236d5: shr rcx, 0x3c
    rcx = t65;

    // 0x180e236dd: mov rbx, rdi
    rbx = v4505;

    // 0x180e236e0: shr rbx, 0x20
    rbx = t66;

    // 0x180e236e4: shr rbx, cl
    rbx = t67;

    // 0x180e236f1: mov r8, qword ptr [rbp - 0x18]
    r8 = v3283;

    // 0x180e236f5: mov r11, qword ptr [rbp - 0x10]
    r11 = v3353;

    // 0x180e236fd: xor rbx, rdi
    rbx = t68;

    // 0x180e23700: imul rbx, rdx
    rbx = t69;

    // 0x180e2370e: mov r8, r15
    r8 = v4288;

    // 0x180e23711: xor r8, rdi
    r8 = t70;

    // 0x180e23714: imul r8, rdi
    r8 = t71;

    // 0x180e23718: mov rcx, r8
    rcx = v4584;

    // 0x180e2371b: shr rcx, 0x3c
    rcx = t72;

    // 0x180e2371f: mov rdx, r8
    rdx = v4584;

    // 0x180e23722: shr rdx, 0x20
    rdx = t73;

    // 0x180e23726: shr rdx, cl
    rdx = t74;

    // 0x180e23729: xor rdx, r8
    rdx = t75;

    // 0x180e2372c: imul rdx, rdi
    rdx = t76;

    // 0x180e23730: xor rdx, rbx
    rdx = t77;

    // 0x180e2373d: mov r8, r15
    r8 = v4288;

    // 0x180e23740: xor r8, rdi
    r8 = t78;

    // 0x180e23743: imul r8, rdi
    r8 = t79;

    // 0x180e23747: mov rcx, r8
    rcx = v4642;

    // 0x180e2374a: shr rcx, 0x3c
    rcx = t80;

    // 0x180e2374e: mov r11, r8
    r11 = v4642;

    // 0x180e23751: shr r11, 0x20
    r11 = t81;

    // 0x180e23755: shr r11, cl
    r11 = t82;

    // 0x180e23762: xor rcx, rdx
    rcx = t83;

    // 0x180e23765: xor r11, r8
    r11 = t84;

    // 0x180e23768: imul r11, rdi
    r11 = t85;

    // 0x180e2376c: xor r11, rbx
    r11 = t86;

    // 0x180e23779: xor rdx, r11
    rdx = t87;

    // 0x180e23786: lea r8, [rsi + r14]
    r8 = v4434;

    // 0x180e2378a: add r8, r10
    r8 = t88;

    // 0x180e23797: sub r11, r8
    r11 = t89;

    // 0x180e2379e: mov r13, rdi
    r13 = v4716;

    // 0x180e237a5: or rdx, rcx
    rdx = t90;

    // 0x180e237a8: sete dl
    rdx = t91;

    // 0x180e237b5: mov r10, r15
    r10 = v4288;

    // 0x180e237b8: xor r10, rdi
    r10 = t92;

    // 0x180e237bb: imul r10, rdi
    r10 = t93;

    // 0x180e237bf: mov rcx, r10
    rcx = v4775;

    // 0x180e237c2: shr rcx, 0x3c
    rcx = t94;

    // 0x180e237c6: mov r14, r10
    r14 = v4775;

    // 0x180e237c9: shr r14, 0x20
    r14 = t95;

    // 0x180e237cd: shr r14, cl
    r14 = t96;

    // 0x180e237d0: xor r14, r10
    r14 = t97;

    // 0x180e237d3: imul r14, rdi
    r14 = t98;

    // 0x180e237d7: and dl, al
    rdx = t99;

    // 0x180e237d9: xor r14, rbx
    r14 = t100;

    // 0x180e237eb: sete sil
    rsi = t101;

    // 0x180e237fe: or rax, qword ptr [rbp - 0x30]
    rax = v2850;

    // 0x180e23802: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3751;

    // 0x180e23806: mov rcx, rdx
    rcx = v4875;

    // 0x180e23809: or rcx, qword ptr [rbp - 8]
    rcx = v4326;

    // 0x180e23811: or rax, qword ptr [rbp - 0x38]
    rax = v4086;

    // 0x180e23815: or rax, r13
    rax = v4897;

    // 0x180e23818: or rax, rsi
    rax = v4904;

    // 0x180e2381b: or rax, rcx
    rax = v4911;

    // 0x180e23828: imul rcx, rax
    rcx = v4925;

    // 0x180e2384e: imul rax, r15
    rax = v4288;

    // 0x180e23860: xor r15, r14
    r15 = t102;

    // 0x180e23863: imul r15, r14
    r15 = t103;

    // 0x180e23867: mov rcx, r15
    rcx = v4990;

    // 0x180e2386a: shr rcx, 0x3c
    rcx = t104;

    // 0x180e2386e: mov rax, r15
    rax = v4990;

    // 0x180e23871: shr rax, 0x20
    rax = t105;

    // 0x180e23875: shr rax, cl
    rax = t106;

    // 0x180e23882: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3254;

    // 0x180e23889: imul r9, rcx
    r9 = t107;

    // 0x180e23897: add rdi, r9
    rdi = t108;

    // 0x180e2389a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3629;

    // 0x180e238a1: imul rdi, r10
    rdi = v5029;

    // 0x180e238a5: sub r9, rdi
    r9 = t109;

    // 0x180e238b2: add r13, r9
    r13 = t110;

    // 0x180e238bd: xor rax, r15
    rax = t111;

    // 0x180e238c0: imul rax, r14
    rax = t112;

    // 0x180e238c4: xor rax, rbx
    rax = t113;

    // 0x180e238c7: sub rax, qword ptr [rbp - 0x50]
    rax = t114;

    // 0x180e238cb: sub rax, qword ptr [rbp - 0x58]
    rax = t115;

    // 0x180e238cf: sub rax, qword ptr [rbp - 0x60]
    rax = v5102;

    // 0x180e238d3: sub rax, r11
    rax = v5110;

    // 0x180e238e0: add r14, rax
    r14 = t116;

    // 0x180e238e3: add r8, qword ptr [rbp - 0x40]
    r8 = t117;

    // 0x180e238e7: add r8, r11
    r8 = v5136;

    // 0x180e238f4: add r13, r8
    r13 = t118;

    // 0x180e238f7: mov r8, rsi
    r8 = v4850;

    // 0x180e238fe: add r13, r14
    r13 = v5154;

    // 0x180e23901: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2807;

    // 0x180e23908: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4210;

    // 0x180e2390c: sub rdx, r11
    rdx = t119;

    // 0x180e2390f: mov rax, rsi
    rax = v4850;

    // 0x180e23912: mov r14, qword ptr [rbp - 0x10]
    r14 = v4716;

    // 0x180e23916: or rax, r14
    rax = v5190;

    // 0x180e2391d: or r14, qword ptr [rbp - 0x38]
    r14 = v4086;

    // 0x180e2392b: mov rax, qword ptr [rbp - 0x78]
    rax = v4223;

    // 0x180e2392f: imul r15, rax
    r15 = t120;

    // 0x180e23933: mov r12, qword ptr [rbp - 0x70]
    r12 = v4307;

    // 0x180e23937: sub rax, r12
    rax = v5219;

    // 0x180e2393a: mov rsi, rax
    rsi = v5227;

    // 0x180e2393d: imul rsi, rcx
    rsi = t121;

    // 0x180e23941: or rcx, r10
    rcx = t122;

    // 0x180e23944: or rcx, r14
    rcx = t123;

    // 0x180e23947: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4879;

    // 0x180e2394b: or rcx, rbx
    rcx = v5248;

    // 0x180e2394e: or rcx, r8
    rcx = v5257;

    // 0x180e23951: imul rdx, rcx
    rdx = t124;

    // 0x180e23955: add rdx, r11
    rdx = t125;

    // 0x180e23958: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x180e23963: sub r15, r12
    r15 = v5221;

    // 0x180e23966: sub r15, rsi
    r15 = t126;

    // 0x180e23969: imul r15, r10
    r15 = v5315;

    // 0x180e2396d: or r14, r8
    r14 = v5210;

    // 0x180e23970: or r14, rbx
    r14 = v5327;

    // 0x180e23973: lea r10, [rsi + r12]
    r10 = v5237;

    // 0x180e23977: sub rax, rsi
    rax = t127;

    // 0x180e2397a: add r10, r15
    r10 = t128;

    // 0x180e2397d: sub rax, r15
    rax = t129;

    // 0x180e23980: imul rax, r14
    rax = v5359;

    // 0x180e23984: add rax, r10
    rax = t130;

    // 0x180e23987: mov r8, r11
    r8 = v5283;

    // 0x180e2398e: mov rax, qword ptr [rbp - 0x98]
    rax = v4236;

    // 0x180e23995: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4275;

    // 0x180e2399c: sub rax, rdx
    rax = t131;

    // 0x180e2399f: imul rax, rcx
    rax = t132;

    // 0x180e239a3: add rax, rdx
    rax = t133;

    // 0x180e239ad: mov rax, qword ptr [rbp - 0xa0]
    rax = v4249;

    // 0x180e239b4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4290;

    // 0x180e239bb: sub rdx, rax
    rdx = t134;

    // 0x180e239be: mov r11, qword ptr [rbp - 0x20]
    r11 = v5192;

    // 0x180e239c6: add rdx, rax
    rdx = v5427;

    // 0x180e239d0: mov rax, qword ptr [rbp - 0xc8]
    rax = v3084;

    // 0x180e239d7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4262;

    // 0x180e239de: sub rdx, rax
    rdx = t135;

    // 0x180e239e1: imul rdx, rcx
    rdx = t136;

    // 0x180e239e5: add rdx, rax
    rdx = t137;

    // 0x180e239ef: mov rax, qword ptr [rbp - 0x30]
    rax = v4966;

    // 0x180e23a04: mov r10, qword ptr [rbp - 0x48]
    r10 = v4951;

    // 0x180e23a08: sub rax, r10
    rax = v5512;

    // 0x180e23a0b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4086;

    // 0x180e23a0f: imul rax, rdx
    rax = v5516;

    // 0x180e23a13: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4395;

    // 0x180e23a17: sub rcx, r10
    rcx = v5530;

    // 0x180e23a1d: mov rsi, rcx
    rsi = v5540;

    // 0x180e23a2d: add r10, qword ptr [rbp - 0x40]
    r10 = v4197;

    // 0x180e23a41: mov rsi, qword ptr [rbp - 8]
    rsi = v4326;

    // 0x180e23a49: add rax, rcx
    rax = v5578;

    // 0x180e23a53: mov r10, qword ptr [rbp - 0x28]
    r10 = v5061;

    // 0x180e23a57: sub r9, r10
    r9 = v5043;

    // 0x180e23a64: add rax, r9
    rax = t138;

    // 0x180e23a67: imul rax, rdx
    rax = v5623;

    // 0x180e23a6b: sub r9, rax
    r9 = t139;

    // 0x180e23a78: add rcx, r9
    rcx = t140;

    // 0x180e23a7f: sub r9, rcx
    r9 = v5635;

    // 0x180e23a8c: add rdx, r9
    rdx = t141;

    // 0x180e23a93: add rdi, qword ptr [rbp - 0xc0]
    rdi = t142;

    // 0x180e23a9a: add rdi, r10
    rdi = v5679;

    // 0x180e23a9d: add rdi, rax
    rdi = t143;

    // 0x180e23aa0: add rdi, rcx
    rdi = v5695;

    // 0x180e23aa3: add rdi, rdx
    rdi = v5703;

    // 0x180e23ab0: add rax, rdi
    rax = t144;

    // 0x180e23ab3: add rax, r13
    rax = t145;

    // 0x180e23ab6: mov r12, r8
    r12 = v5379;

    // 0x180e23ac0: pop rbp
    rbp = v2057;

    // 0x1811d2f1f: mov rbp, rsp
    rbp = v5752;

    // 0x1811d2f22: sub rsp, 0x2e0
    rsp = 0x7fff001feb50;

    // 0x1811d2f29: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1811d2f31: mov r13, qword ptr [r12 + 0x198]
    r13 = v5592;

    // 0x1811d2f58: mov r9, rdx
    r9 = v5804;

    // 0x1811d2f5b: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1811d2f6d: mov rcx, rdx
    rcx = v5812;

    // 0x1811d2f70: mov r14, rdx
    r14 = v5812;

    // 0x1811d2f8a: add rax, rdx
    rax = v5846;

    // 0x1811d2f97: mov rsi, r10
    rsi = v5808;

    // 0x1811d2f9a: xor rsi, rdx
    rsi = v5862;

    // 0x1811d2fa1: mov rcx, rsi
    rcx = v5873;

    // 0x1811d2fa8: mov rdi, rsi
    rdi = v5873;

    // 0x1811d2fb5: mov r11, rdi
    r11 = v5902;

    // 0x1811d2fc2: mov r8, r10
    r8 = v5808;

    // 0x1811d2fc5: xor r8, rdi
    r8 = v5911;

    // 0x1811d2fcc: mov rcx, r8
    rcx = v5922;

    // 0x1811d2fd3: mov rsi, r8
    rsi = v5922;

    // 0x1811d2ff5: mov rdx, r10
    rdx = v5808;

    // 0x1811d2ffc: xor rdx, rdi
    rdx = v5973;

    // 0x1811d3003: mov rcx, rdx
    rcx = v5995;

    // 0x1811d300a: mov r8, rdx
    r8 = v5995;

    // 0x1811d3058: mov rdi, r10
    rdi = v5808;

    // 0x1811d305b: xor rdi, rsi
    rdi = v6096;

    // 0x1811d3062: mov rcx, rdi
    rcx = v6107;

    // 0x1811d3069: mov r8, rdi
    r8 = v6107;

    // 0x1811d30a8: or rdx, rdi
    rdx = v6164;

    // 0x1811d30c0: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1811d30cc: mov rcx, qword ptr [r12]
    rcx = v5168;

    // 0x1811d30d7: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1811d30fb: mov rcx, qword ptr [r12 + 0x38]
    rcx = v5275;

    // 0x1811d3107: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5371;

    // 0x1811d3113: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5408;

    // 0x1811d311f: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v5445;

    // 0x1811d312e: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1811d313d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v5480;

    // 0x1811d315b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1811d31a9: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x1811d31bb: mov rcx, r14
    rcx = v5822;

    // 0x1811d31d5: add rax, rdx
    rax = v6478;

    // 0x1811d31fa: mov rcx, r14
    rcx = v5822;

    // 0x1811d3223: add rax, rdx
    rax = v6586;

    // 0x1811d3243: mov rcx, r14
    rcx = v5822;

    // 0x1811d325d: add rax, rdx
    rax = v6646;

    // 0x1811d326a: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x1811d3274: mov rdx, rsi
    rdx = v6387;

    // 0x1811d3277: mov eax, edx
    rax = t146;

    // 0x1811d3279: and eax, edi
    rax = t147;

    // 0x1811d327b: lea r8d, [rsi + 0x10]
    r8 = t148;

    // 0x1811d327f: and r8d, edi
    r8 = t149;

    // 0x1811d3282: mov rcx, rsi
    rcx = v6387;

    // 0x1811d328c: shr rcx, 0x1b
    rcx = t150;

    // 0x1811d3290: mov edx, ecx
    rdx = t151;

    // 0x1811d3292: and edx, edi
    rdx = t152;

    // 0x1811d3297: adc ecx, 0
    rcx = t153;

    // 0x1811d329a: mov eax, ecx
    rax = t153;

    // 0x1811d329c: shl rcx, 0x1b
    rcx = t154;

    // 0x1811d32a0: or r8, rcx
    r8 = t155;

    // 0x1811d32a3: and eax, edi
    rax = t156;

    // 0x1811d32a5: mov rcx, rsi
    rcx = v6387;

    // 0x1811d32a8: shr rcx, 0x36
    rcx = t157;

    // 0x1811d32ae: adc cx, 0
    rcx = t158;

    // 0x1811d32b2: movzx eax, cx
    rax = t159;

    // 0x1811d32b5: shl rax, 0x36
    rax = t160;

    // 0x1811d32c3: and r8, rcx
    r8 = t161;

    // 0x1811d32c6: or r8, rax
    r8 = t162;

    // 0x1811d32cd: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1811d32d2: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1811d32de: sub rax, r8
    rax = t163;

    // 0x1811d32ef: mov r8, rax
    r8 = v6852;

    // 0x1811d331f: mov r9, rsi
    r9 = v6903;

    // 0x1811d338b: mov rax, r8
    rax = v6856;

    // 0x1811d33b6: mov rcx, r8
    rcx = v7163;

    // 0x1811d33c4: mov r8, r9
    r8 = v6907;

    // 0x1811d33d2: mov r12, rax
    r12 = v7103;

    // 0x1811d33d9: mov r9, r15
    r9 = v6872;

    // 0x1811d342a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6496;

    // 0x1811d34f3: mov rsi, r13
    rsi = v7551;

    // 0x1811d3509: mov rdi, rsi
    rdi = v7663;

    // 0x1811d350c: mov r12, rsi
    r12 = v7663;

    // 0x1811d350f: xor rdi, rax
    rdi = v7670;

    // 0x1811d3516: mov rcx, rdi
    rcx = v7683;

    // 0x1811d351d: mov rsi, rdi
    rsi = v7683;

    // 0x1811d3531: mov r9, r12
    r9 = v7674;

    // 0x1811d3534: xor r9, r8
    r9 = v7712;

    // 0x1811d353b: mov rcx, r9
    rcx = v7723;

    // 0x1811d3542: mov r13, r9
    r13 = v7723;

    // 0x1811d3578: mov rdi, r12
    rdi = v7674;

    // 0x1811d357b: xor rdi, rsi
    rdi = v7790;

    // 0x1811d3582: mov rcx, rdi
    rcx = v7812;

    // 0x1811d3589: mov r8, rdi
    r8 = v7812;

    // 0x1811d35bb: mov rdi, r12
    rdi = v7674;

    // 0x1811d35be: xor rdi, r9
    rdi = v7879;

    // 0x1811d35c5: mov rcx, rdi
    rcx = v7890;

    // 0x1811d35cc: mov r8, rdi
    r8 = v7890;

    // 0x1811d35d6: or rsi, rax
    rsi = v7783;

    // 0x1811d35f0: or rax, rsi
    rax = v7919;

    // 0x1811d35f7: mov r11, qword ptr [rbp - 0x150]
    r11 = v6885;

    // 0x1811d35fe: mov rax, r11
    rax = v7971;

    // 0x1811d3609: mov rbx, qword ptr [rbp - 0x158]
    rbx = v6907;

    // 0x1811d3610: mov rax, rbx
    rax = v7993;

    // 0x1811d361d: mov r10, qword ptr [rbp - 0x20]
    r10 = v6856;

    // 0x1811d3621: mov rcx, r10
    rcx = v8013;

    // 0x1811d362f: mov rdi, r15
    rdi = v6872;

    // 0x1811d3640: mov rcx, r11
    rcx = v7971;

    // 0x1811d364b: mov rcx, rbx
    rcx = v7993;

    // 0x1811d3652: mov r8, r10
    r8 = v8013;

    // 0x1811d3660: mov r8, r15
    r8 = v6872;

    // 0x1811d36ee: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6496;

    // 0x1811d3717: mov r9, rsi
    r9 = v8371;

    // 0x1811d37ca: mov rcx, rsi
    rcx = v8728;

    // 0x1811d37d1: or r13, rcx
    r13 = v8732;

    // 0x1811d3816: or r13, rax
    r13 = v8841;

    // 0x1811d3819: mov rcx, rbx
    rcx = v7993;

    // 0x1811d3820: mov rax, r15
    rax = v6872;

    // 0x1811d382c: mov rcx, rdx
    rcx = v8890;

    // 0x1811d382f: mov r8, rdx
    r8 = v8890;

    // 0x1811d3843: or r13, rcx
    r13 = v8896;

    // 0x1811d3846: mov r12, r11
    r12 = v7971;

    // 0x1811d3849: mov r14, r11
    r14 = v7971;

    // 0x1811d3850: mov rcx, r10
    rcx = v8013;

    // 0x1811d385b: mov rsi, r11
    rsi = v7971;

    // 0x1811d3863: mov rdx, r11
    rdx = v7971;

    // 0x1811d386a: mov rdi, r15
    rdi = v6872;

    // 0x1811d3871: mov r11, r10
    r11 = v8013;

    // 0x1811d38b3: or r13, rax
    r13 = v9063;

    // 0x1811d38b6: mov rdi, r12
    rdi = v8919;

    // 0x1811d38bd: mov rax, r10
    rax = v8013;

    // 0x1811d38cd: mov rdi, r9
    rdi = v9114;

    // 0x1811d38e1: or r13, rdi
    r13 = v9118;

    // 0x1811d38ec: mov rdi, r12
    rdi = v8919;

    // 0x1811d38f3: mov r8, r10
    r8 = v8013;

    // 0x1811d3931: or r13, rax
    r13 = v9252;

    // 0x1811d393e: mov rsi, r8
    rsi = v9285;

    // 0x1811d3952: or r13, rsi
    r13 = v9289;

    // 0x1811d3991: or r13, rax
    r13 = v9405;

    // 0x1811d399e: mov rdx, r13
    rdx = v9421;

    // 0x1811d39a1: xor rdx, rax
    rdx = v9428;

    // 0x1811d39a8: mov rcx, rdx
    rcx = v9439;

    // 0x1811d39af: mov rsi, rdx
    rsi = v9439;

    // 0x1811d39c0: mov rdi, rsi
    rdi = v9475;

    // 0x1811d39cd: mov rsi, r13
    rsi = v9421;

    // 0x1811d39d0: xor rsi, rdx
    rsi = v9481;

    // 0x1811d39d7: mov rcx, rsi
    rcx = v9492;

    // 0x1811d39de: mov rax, rsi
    rax = v9492;

    // 0x1811d39f2: mov r8, rdi
    r8 = v9479;

    // 0x1811d3a03: mov rsi, r13
    rsi = v9421;

    // 0x1811d3a06: xor rsi, rdx
    rsi = v9552;

    // 0x1811d3a0d: mov rcx, rsi
    rcx = v9563;

    // 0x1811d3a14: mov rdi, rsi
    rdi = v9563;

    // 0x1811d3a59: mov r8, rbx
    r8 = v7993;

    // 0x1811d3a9f: mov rdx, r8
    rdx = v9668;

    // 0x1811d3aa6: mov rsi, r15
    rsi = v6872;

    // 0x1811d3ace: mov rax, r8
    rax = v9668;

    // 0x1811d3ad5: mov rdx, r15
    rdx = v6872;

    // 0x1811d3b09: mov rax, r15
    rax = v6872;

    // 0x1811d3b10: mov rdx, r8
    rdx = v9668;

    // 0x1811d3b2c: mov rcx, r10
    rcx = v8013;

    // 0x1811d3b33: mov rdi, r12
    rdi = v8919;

    // 0x1811d3b43: mov r14, r15
    r14 = v6872;

    // 0x1811d3b4a: mov r11, r12
    r11 = v8919;

    // 0x1811d3b51: mov rax, r8
    rax = v9668;

    // 0x1811d3b8b: mov rax, qword ptr [rbp - 0x28]
    rax = v7975;

    // 0x1811d3b8f: mov r14, qword ptr [rbp - 0x170]
    r14 = v8017;

    // 0x1811d3bac: mov rax, r14
    rax = v10184;

    // 0x1811d3bc0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8069;

    // 0x1811d3bf1: mov rax, rcx
    rax = v10336;

    // 0x1811d3bf8: or r9, rax
    r9 = v10340;

    // 0x1811d3c3c: or r9, rax
    r9 = v10447;

    // 0x1811d3c50: mov rcx, rdx
    rcx = v10496;

    // 0x1811d3c53: mov rsi, rdx
    rsi = v10496;

    // 0x1811d3c6e: or r9, rcx
    r9 = v10513;

    // 0x1811d3cb3: or r9, rax
    r9 = v10631;

    // 0x1811d3cc0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6496;

    // 0x1811d3cce: mov rcx, rdi
    rcx = v10684;

    // 0x1811d3ce2: or r9, rcx
    r9 = v10688;

    // 0x1811d3d27: or r9, rax
    r9 = v10815;

    // 0x1811d3d2a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6856;

    // 0x1811d3d36: mov rcx, rsi
    rcx = v10850;

    // 0x1811d3d4a: or r9, rcx
    r9 = v10854;

    // 0x1811d3d8f: or r9, rax
    r9 = v10979;

    // 0x1811d3d9c: mov rdx, r9
    rdx = v10986;

    // 0x1811d3d9f: xor rdx, rax
    rdx = v10993;

    // 0x1811d3da6: mov rcx, rdx
    rcx = v11004;

    // 0x1811d3dad: mov rsi, rdx
    rsi = v11004;

    // 0x1811d3dbe: mov rdi, rsi
    rdi = v11040;

    // 0x1811d3dcb: mov rsi, r9
    rsi = v10986;

    // 0x1811d3dce: xor rsi, rax
    rsi = v11046;

    // 0x1811d3dd5: mov rcx, rsi
    rcx = v11057;

    // 0x1811d3ddc: mov rdx, rsi
    rdx = v11057;

    // 0x1811d3df0: mov r8, rdi
    r8 = v11044;

    // 0x1811d3dfd: mov rdi, r9
    rdi = v10986;

    // 0x1811d3e00: xor rdi, rsi
    rdi = v11106;

    // 0x1811d3e07: mov rcx, rdi
    rcx = v11117;

    // 0x1811d3e0e: mov rbx, rdi
    rbx = v11117;

    // 0x1811d3e25: or rax, qword ptr [rbp - 0x38]
    rax = v7953;

    // 0x1811d3e4e: mov rdi, r9
    rdi = v10986;

    // 0x1811d3e51: xor rdi, rsi
    rdi = v11200;

    // 0x1811d3e58: mov rcx, rdi
    rcx = v11211;

    // 0x1811d3e5f: mov rbx, rdi
    rbx = v11211;

    // 0x1811d3e8a: mov rbx, r13
    rbx = v9421;

    // 0x1811d3e8d: xor rbx, rdi
    rbx = v11267;

    // 0x1811d3e94: mov rcx, rbx
    rcx = v11278;

    // 0x1811d3e9b: mov r14, rbx
    r14 = v11278;

    // 0x1811d3ea5: or rsi, rdx
    rsi = v11193;

    // 0x1811d3ea8: or rsi, rax
    rsi = v11155;

    // 0x1811d3ec3: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9632;

    // 0x1811d3eca: or rcx, qword ptr [rbp - 0x80]
    rcx = v9594;

    // 0x1811d3ece: or rcx, rsi
    rcx = v11314;

    // 0x1811d3ed1: or rcx, rax
    rcx = v11341;

    // 0x1811d3edc: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6833;

    // 0x1811d3ee7: mov r11, rax
    r11 = v11373;

    // 0x1811d3ef5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6809;

    // 0x1811d3ef9: sub rax, rcx
    rax = t164;

    // 0x1811d3efc: add rcx, rdx
    rcx = v11396;

    // 0x1811d3eff: sub rax, rdx
    rax = v11398;

    // 0x1811d3f02: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5806;

    // 0x1811d3f1f: mov r10, qword ptr [rbp - 0x60]
    r10 = v5776;

    // 0x1811d3f39: mov r8, rdi
    r8 = v11469;

    // 0x1811d3f6a: mov rdi, rsi
    rdi = v11531;

    // 0x1811d3f74: mov r12, qword ptr [rbp - 0x68]
    r12 = v5822;

    // 0x1811d3f78: mov rcx, r12
    rcx = v11546;

    // 0x1811d3f8b: or rdi, r8
    rdi = v11533;

    // 0x1811d3f92: imul rdx, rdi
    rdx = v11560;

    // 0x1811d3f96: mov r14, qword ptr [rbp - 0x88]
    r14 = v5774;

    // 0x1811d3fd2: mov rcx, rdx
    rcx = v11631;

    // 0x1811d3fe3: sub r12, r10
    r12 = v11649;

    // 0x1811d3fe9: mov r8, r12
    r8 = v11665;

    // 0x1811d3ffa: mov rsi, rdi
    rsi = v11610;

    // 0x1811d400a: imul rbx, qword ptr [rbp - 0x70]
    rbx = t165;

    // 0x1811d4019: and rdx, rbx
    rdx = t166;

    // 0x1811d4020: lea rdx, [rdi + rbx]
    rdx = v11692;

    // 0x1811d4024: and rdx, r11
    rdx = t167;

    // 0x1811d402b: mov r11, rbx
    r11 = v11692;

    // 0x1811d402e: shr r11, 0x26
    r11 = t168;

    // 0x1811d4039: adc edi, r11d
    rdi = t169;

    // 0x1811d403c: shl rdi, 0x26
    rdi = t170;

    // 0x1811d4040: add rdi, rdx
    rdi = t171;

    // 0x1811d4046: sub rcx, r8
    rcx = v11784;

    // 0x1811d4049: add rdi, rcx
    rdi = t172;

    // 0x1811d404c: sub rdi, r10
    rdi = v11800;

    // 0x1811d4052: add rax, r10
    rax = v11816;

    // 0x1811d4055: sub r12, r8
    r12 = v11665;

    // 0x1811d4058: add rax, r8
    rax = v11824;

    // 0x1811d405b: mov r10, qword ptr [rbp - 0x20]
    r10 = v11501;

    // 0x1811d4063: sub r12, rdi
    r12 = v11832;

    // 0x1811d4066: add rax, rdi
    rax = v11840;

    // 0x1811d4069: mov r11, qword ptr [rbp - 0x40]
    r11 = v11469;

    // 0x1811d4071: add rax, r12
    rax = v11862;

    // 0x1811d408c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5776;

    // 0x1811d40a8: lea rdx, [rax + r15]
    rdx = v11892;

    // 0x1811d40ac: mov r8, qword ptr [rbp - 0x68]
    r8 = v5822;

    // 0x1811d40cb: sub rcx, r8
    rcx = v11954;

    // 0x1811d40ef: sub rcx, r8
    rcx = v11989;

    // 0x1811d40f2: sub rcx, rsi
    rcx = v12001;

    // 0x1811d4105: add rax, r15
    rax = v12027;

    // 0x1811d4108: add rax, r8
    rax = v12035;

    // 0x1811d410b: add rax, rsi
    rax = v12043;

    // 0x1811d4112: add rax, rdx
    rax = v12051;

    // 0x1811d4160: mov r10, rcx
    r10 = v12163;

    // 0x1811d4163: mov rcx, r15
    rcx = v12073;

    // 0x1811d4187: mov rsi, r15
    rsi = v12073;

    // 0x1811d41bb: or r10, rax
    r10 = v12318;

    // 0x1811d41c5: add rbx, r15
    rbx = v11692;

    // 0x1811d41d2: and rbx, rax
    rbx = t173;

    // 0x1811d41df: mov r14, qword ptr [rbp - 0x50]
    r14 = v11373;

    // 0x1811d41f5: mov rdx, rax
    rdx = v12387;

    // 0x1811d41fb: sub rdx, rcx
    rdx = v12391;

    // 0x1811d420a: mov rcx, r15
    rcx = v12073;

    // 0x1811d4215: adc ecx, dword ptr [rbp - 0x80]
    rcx = t174;

    // 0x1811d4218: shl rcx, 0x26
    rcx = t175;

    // 0x1811d421c: or rcx, rbx
    rcx = t176;

    // 0x1811d4226: sub rax, rcx
    rax = t177;

    // 0x1811d4229: imul rax, qword ptr [rbp - 0x38]
    rax = v12473;

    // 0x1811d423e: mov r10, rdi
    r10 = v11890;

    // 0x1811d424d: imul ecx, dword ptr [rbp - 0x90]
    rcx = t178;

    // 0x1811d4254: imul ecx, ecx, 0xf70d7b0d
    rcx = t179;

    // 0x1811d425a: lea r8d, [rax + rcx]
    r8 = t180;

    // 0x1811d425e: add r8d, 0xfe867d28
    r8 = t181;

    // 0x1811d4265: add eax, ecx
    rax = t182;

    // 0x1811d4267: add eax, r12d
    rax = t182;

    // 0x1811d426a: add eax, 0xfe867d28
    rax = t183;

    // 0x1811d4275: mov edx, eax
    rdx = t183;

    // 0x1811d4277: sub eax, ecx
    rax = t183;

    // 0x1811d4279: sub eax, ecx
    rax = t183;

    // 0x1811d4280: mov ebx, r8d
    rbx = t181;

    // 0x1811d428a: and ebx, esi
    rbx = t184;

    // 0x1811d428c: and edx, esi
    rdx = t185;

    // 0x1811d428e: and eax, esi
    rax = t186;

    // 0x1811d4294: mov esi, r8d
    rsi = t181;

    // 0x1811d4297: shr esi, 0x14
    rsi = t187;

    // 0x1811d42a5: adc si, r12w
    rsi = t188;

    // 0x1811d42a9: sub esi, ecx
    rsi = t189;

    // 0x1811d42ab: shl esi, 0x14
    rsi = t190;

    // 0x1811d42ae: or esi, eax
    rsi = t191;

    // 0x1811d42c0: xor r13, rax
    r13 = v12726;

    // 0x1811d42c7: mov rcx, r13
    rcx = v12735;

    // 0x1811d42ce: mov r8, r13
    r8 = v12735;

    // 0x1811d42e5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7674;

    // 0x1811d42e9: xor rdi, rsi
    rdi = v12771;

    // 0x1811d42f0: mov rcx, rdi
    rcx = v12782;

    // 0x1811d42f7: mov rdx, rdi
    rdx = v12782;

    // 0x1811d4333: xor r9, rdi
    r9 = v12863;

    // 0x1811d433a: mov rcx, r9
    rcx = v12872;

    // 0x1811d4341: mov rsi, r9
    rsi = v12872;

    // 0x1811d4368: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5808;

    // 0x1811d436c: xor rdx, rax
    rdx = v12933;

    // 0x1811d4373: mov rcx, rdx
    rcx = v12944;

    // 0x1811d437a: mov rdi, rdx
    rdi = v12944;

    // 0x1811d4388: add r8, qword ptr [rbp - 0xa0]
    r8 = t192;

    // 0x1811d438f: add r8, rsi
    r8 = t193;

    // 0x1811d4392: mov r10, r8
    r10 = v12983;

    // 0x1811d43b8: lea r14, [rcx + rax]
    r14 = v12973;

    // 0x1811d43bc: mov rsi, rax
    rsi = v13032;

    // 0x1811d43de: sub rdi, rsi
    rdi = v13065;

    // 0x1811d43e1: mov rbx, rsi
    rbx = v13038;

    // 0x1811d43ec: mov rdx, rdi
    rdx = v13073;

    // 0x1811d43ef: sub rdx, rax
    rdx = v13105;

    // 0x1811d43fc: mov rdi, r15
    rdi = v12073;

    // 0x1811d43ff: xor rdi, r9
    rdi = v13115;

    // 0x1811d4406: mov rcx, rdi
    rcx = v13126;

    // 0x1811d440d: mov rsi, rdi
    rsi = v13126;

    // 0x1811d4431: mov r8, r15
    r8 = v12073;

    // 0x1811d4434: xor r8, rdi
    r8 = v13172;

    // 0x1811d443b: mov rcx, r8
    rcx = v13183;

    // 0x1811d4442: mov rdx, r8
    rdx = v13183;

    // 0x1811d4453: add r10, rbx
    r10 = v12991;

    // 0x1811d4479: setne r10b
    r10 = t194;

    // 0x1811d448b: mov rdi, r15
    rdi = v12073;

    // 0x1811d4495: xor rdi, rsi
    rdi = v13273;

    // 0x1811d449c: mov rcx, rdi
    rcx = v13295;

    // 0x1811d44a3: mov r8, rdi
    r8 = v13295;

    // 0x1811d44d4: mov rdi, r15
    rdi = v12073;

    // 0x1811d44d7: xor rdi, rsi
    rdi = v13358;

    // 0x1811d44de: mov rcx, rdi
    rcx = v13369;

    // 0x1811d44e5: mov r8, rdi
    r8 = v13369;

    // 0x1811d4509: setne r10b
    r10 = t194;

    // 0x1811d451b: imul r9, qword ptr [rbp - 0x70]
    r9 = t195;

    // 0x1811d452a: mov rdi, r9
    rdi = v13441;

    // 0x1811d452d: xor rdi, rdx
    rdi = t196;

    // 0x1811d4530: imul rdi, rdx
    rdi = t197;

    // 0x1811d4534: mov rcx, rdi
    rcx = v13456;

    // 0x1811d4537: shr rcx, 0x3c
    rcx = t198;

    // 0x1811d453b: mov rsi, rdi
    rsi = v13456;

    // 0x1811d453e: shr rsi, 0x20
    rsi = t199;

    // 0x1811d4542: shr rsi, cl
    rsi = t200;

    // 0x1811d4545: xor rsi, rdi
    rsi = t201;

    // 0x1811d4548: imul rsi, rdx
    rsi = t202;

    // 0x1811d4556: mov rdi, r9
    rdi = v13441;

    // 0x1811d4559: xor rdi, r8
    rdi = t203;

    // 0x1811d455c: imul rdi, r8
    rdi = t204;

    // 0x1811d4560: mov rcx, rdi
    rcx = v13507;

    // 0x1811d4563: shr rcx, 0x3c
    rcx = t205;

    // 0x1811d4567: mov rdx, rdi
    rdx = v13507;

    // 0x1811d456a: shr rdx, 0x20
    rdx = t206;

    // 0x1811d456e: shr rdx, cl
    rdx = t207;

    // 0x1811d4571: xor rdx, rdi
    rdx = t208;

    // 0x1811d457a: mov r10, qword ptr [rbp - 0x20]
    r10 = v11501;

    // 0x1811d458c: lea r15, [r12 + r14]
    r15 = v13036;

    // 0x1811d45a5: imul rdx, r8
    rdx = t209;

    // 0x1811d45a9: xor rsi, rdx
    rsi = t210;

    // 0x1811d45bb: setne dil
    rdi = t211;

    // 0x1811d45d4: mov rdi, r9
    rdi = v13441;

    // 0x1811d45d7: xor rdi, rsi
    rdi = t212;

    // 0x1811d45da: imul rdi, rsi
    rdi = t213;

    // 0x1811d45de: mov rcx, rdi
    rcx = v13657;

    // 0x1811d45e1: shr rcx, 0x3c
    rcx = t214;

    // 0x1811d45e5: mov r14, rdi
    r14 = v13657;

    // 0x1811d45e8: shr r14, 0x20
    r14 = t215;

    // 0x1811d45ec: shr r14, cl
    r14 = t216;

    // 0x1811d45ef: xor r14, rdi
    r14 = t217;

    // 0x1811d45f2: imul r14, rsi
    r14 = t218;

    // 0x1811d45f6: xor r14, rdx
    r14 = t219;

    // 0x1811d4608: setne sil
    rsi = t220;

    // 0x1811d4610: sete r8b
    r8 = t221;

    // 0x1811d4622: mov rdi, r9
    rdi = v13441;

    // 0x1811d4625: xor rdi, rsi
    rdi = t222;

    // 0x1811d4628: imul rdi, rsi
    rdi = t223;

    // 0x1811d462c: mov rcx, rdi
    rcx = v13751;

    // 0x1811d462f: shr rcx, 0x3c
    rcx = t224;

    // 0x1811d4633: mov r13, rdi
    r13 = v13751;

    // 0x1811d4636: shr r13, 0x20
    r13 = t225;

    // 0x1811d463a: shr r13, cl
    r13 = t226;

    // 0x1811d463d: xor r13, rdi
    r13 = t227;

    // 0x1811d4640: imul r13, rsi
    r13 = t228;

    // 0x1811d4644: xor r13, rdx
    r13 = t229;

    // 0x1811d4656: setne sil
    rsi = t230;

    // 0x1811d4661: sete bl
    rbx = t231;

    // 0x1811d4671: mov rdi, r9
    rdi = v13441;

    // 0x1811d4674: xor rdi, rsi
    rdi = t232;

    // 0x1811d4677: imul rdi, rsi
    rdi = t233;

    // 0x1811d467b: mov rcx, rdi
    rcx = v13845;

    // 0x1811d467e: shr rcx, 0x3c
    rcx = t234;

    // 0x1811d4682: mov r13, rdi
    r13 = v13845;

    // 0x1811d4685: shr r13, 0x20
    r13 = t235;

    // 0x1811d4689: shr r13, cl
    r13 = t236;

    // 0x1811d468c: xor r13, rdi
    r13 = t237;

    // 0x1811d468f: imul r13, rsi
    r13 = t238;

    // 0x1811d4693: xor r13, rdx
    r13 = t239;

    // 0x1811d4696: sub r13, qword ptr [rbp - 0x18]
    r13 = t240;

    // 0x1811d469a: sub r13, qword ptr [rbp - 0x30]
    r13 = v13892;

    // 0x1811d469e: sub r13, rax
    r13 = v13900;

    // 0x1811d46a1: sub r13, r11
    r13 = v13908;

    // 0x1811d46a4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13586;

    // 0x1811d46a8: sub r13, rcx
    r13 = v13916;

    // 0x1811d46b5: add r14, r13
    r14 = t241;

    // 0x1811d46b8: and r8b, byte ptr [rbp - 0x38]
    r8 = t242;

    // 0x1811d46bc: and r8b, bl
    r8 = t243;

    // 0x1811d46bf: movzx eax, r8b
    rax = t244;

    // 0x1811d46d9: add r15, rax
    r15 = v13574;

    // 0x1811d46f3: mov rax, qword ptr [rbp - 0x78]
    rax = v5808;

    // 0x1811d46f7: mov r15, rax
    r15 = v14017;

    // 0x1811d46fa: xor r15, r10
    r15 = v14015;

    // 0x1811d4701: mov rcx, r15
    rcx = v14028;

    // 0x1811d4708: mov rsi, r15
    rsi = v14028;

    // 0x1811d471c: mov rdx, rax
    rdx = v14017;

    // 0x1811d471f: mov rbx, rax
    rbx = v14017;

    // 0x1811d4722: xor rdx, r13
    rdx = v14057;

    // 0x1811d4729: mov rcx, rdx
    rcx = v14070;

    // 0x1811d4730: mov rax, rdx
    rax = v14070;

    // 0x1811d4748: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5776;

    // 0x1811d474c: mov r13, qword ptr [rbp - 0x40]
    r13 = v11469;

    // 0x1811d4783: mov rax, rbx
    rax = v14061;

    // 0x1811d4786: xor rax, rdi
    rax = v14172;

    // 0x1811d478d: mov rcx, rax
    rcx = v14183;

    // 0x1811d4794: mov rdx, rax
    rdx = v14183;

    // 0x1811d47cc: mov rdx, rbx
    rdx = v14061;

    // 0x1811d47cf: mov rdi, rbx
    rdi = v14061;

    // 0x1811d47d2: xor rdx, r8
    rdx = v14258;

    // 0x1811d47d9: mov rcx, rdx
    rcx = v14271;

    // 0x1811d47e0: mov r10, rdx
    r10 = v14271;

    // 0x1811d481a: xor rdi, rdx
    rdi = v14353;

    // 0x1811d4821: mov rcx, rdi
    rcx = v14362;

    // 0x1811d4828: mov r10, rdi
    r10 = v14362;

    // 0x1811d4840: sub r10, qword ptr [rbp - 0x30]
    r10 = v14409;

    // 0x1811d4848: sub r10, r12
    r10 = v14417;

    // 0x1811d484b: sub r10, qword ptr [rbp - 0x28]
    r10 = v14436;

    // 0x1811d484f: sub r10, r14
    r10 = v14444;

    // 0x1811d4852: sub r10, r11
    r10 = v14452;

    // 0x1811d4862: add r12, qword ptr [rbp - 0xb0]
    r12 = v13223;

    // 0x1811d4869: add r12, qword ptr [rbp - 0xf0]
    r12 = v14478;

    // 0x1811d4870: add r12, r11
    r12 = v14486;

    // 0x1811d487d: add rcx, r12
    rcx = t245;

    // 0x1811d488b: add rcx, rdx
    rcx = v14504;

    // 0x1811d489c: mov rsi, r9
    rsi = v13441;

    // 0x1811d489f: xor rsi, rax
    rsi = t246;

    // 0x1811d48a2: imul rsi, rax
    rsi = t247;

    // 0x1811d48a6: mov rcx, rsi
    rcx = v14555;

    // 0x1811d48a9: shr rcx, 0x3c
    rcx = t248;

    // 0x1811d48ad: mov rdx, rsi
    rdx = v14555;

    // 0x1811d48b0: shr rdx, 0x20
    rdx = t249;

    // 0x1811d48b4: shr rdx, cl
    rdx = t250;

    // 0x1811d48b7: xor rdx, rsi
    rdx = t251;

    // 0x1811d48c4: xor r9, rsi
    r9 = t252;

    // 0x1811d48c7: imul r9, rsi
    r9 = t253;

    // 0x1811d48cb: mov rcx, r9
    rcx = v14600;

    // 0x1811d48ce: shr rcx, 0x3c
    rcx = t254;

    // 0x1811d48d2: mov rdi, r9
    rdi = v14600;

    // 0x1811d48d5: shr rdi, 0x20
    rdi = t255;

    // 0x1811d48d9: shr rdi, cl
    rdi = t256;

    // 0x1811d48dc: imul rdx, rax
    rdx = t257;

    // 0x1811d48e0: xor rdi, r9
    rdi = t258;

    // 0x1811d48e3: imul rdi, rsi
    rdi = t259;

    // 0x1811d48e7: xor rdi, rdx
    rdi = t260;

    // 0x1811d48f8: xor rax, rdi
    rax = t261;

    // 0x1811d48fb: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6257;

    // 0x1811d4902: sub rcx, rax
    rcx = t262;

    // 0x1811d490f: add r11, rcx
    r11 = t263;

    // 0x1811d4912: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v13815;

    // 0x1811d4919: or rdx, qword ptr [rbp - 0x1f8]
    rdx = t264;

    // 0x1811d4920: mov rcx, r13
    rcx = v14514;

    // 0x1811d4923: mov r12, qword ptr [rbp - 0xa0]
    r12 = v14132;

    // 0x1811d492a: or rcx, r12
    rcx = v14702;

    // 0x1811d492d: or rcx, rdx
    rcx = v14693;

    // 0x1811d4930: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13721;

    // 0x1811d4934: or rdx, qword ptr [rbp - 0x200]
    rdx = t265;

    // 0x1811d493b: or rdx, rcx
    rdx = t266;

    // 0x1811d493e: mov r14, rdx
    r14 = v14727;

    // 0x1811d494f: add rsi, rax
    rsi = t267;

    // 0x1811d496e: mov rdi, rax
    rdi = v14774;

    // 0x1811d4971: mov rbx, rax
    rbx = v14774;

    // 0x1811d4974: xor rdi, rdx
    rdi = v14776;

    // 0x1811d497b: mov rcx, rdi
    rcx = v14789;

    // 0x1811d4982: mov rax, rdi
    rax = v14789;

    // 0x1811d4996: mov r9, rbx
    r9 = v14780;

    // 0x1811d4999: xor r9, r8
    r9 = v14818;

    // 0x1811d49a0: mov rcx, r9
    rcx = v14829;

    // 0x1811d49a7: mov r10, r9
    r10 = v14829;

    // 0x1811d49e0: mov r8, rbx
    r8 = v14780;

    // 0x1811d49e3: xor r8, rdx
    r8 = v14896;

    // 0x1811d49ea: mov rcx, r8
    rcx = v14918;

    // 0x1811d49f1: mov r9, r8
    r9 = v14918;

    // 0x1811d4a12: or rdx, rdi
    rdx = v14889;

    // 0x1811d4a15: mov rdi, rbx
    rdi = v14780;

    // 0x1811d4a22: xor rdi, r9
    rdi = v14983;

    // 0x1811d4a29: mov rcx, rdi
    rcx = v14992;

    // 0x1811d4a30: mov r8, rdi
    r8 = v14992;

    // 0x1811d4a51: imul r11, r14
    r11 = t268;

    // 0x1811d4a55: add r11, rsi
    r11 = t269;

    // 0x1811d4a5f: or rax, rdx
    rax = v14974;

    // 0x1811d4a81: mov r8, rcx
    r8 = v15097;

    // 0x1811d4a84: mov r9, rcx
    r9 = v15097;

    // 0x1811d4a87: xor r8, rdi
    r8 = v15099;

    // 0x1811d4a8e: mov rcx, r8
    rcx = v15112;

    // 0x1811d4a95: mov rdx, r8
    rdx = v15112;

    // 0x1811d4ab0: mov r8, r9
    r8 = v15103;

    // 0x1811d4ab3: mov r11, r9
    r11 = v15103;

    // 0x1811d4ab6: xor r8, rdi
    r8 = v15152;

    // 0x1811d4abd: mov rcx, r8
    rcx = v15165;

    // 0x1811d4ac4: mov r9, r8
    r9 = v15165;

    // 0x1811d4aef: mov r10, r11
    r10 = v15156;

    // 0x1811d4af9: xor r10, r9
    r10 = v15221;

    // 0x1811d4b00: mov rcx, r10
    rcx = v15243;

    // 0x1811d4b07: mov r8, r10
    r8 = v15243;

    // 0x1811d4b25: mov r10, r11
    r10 = v15156;

    // 0x1811d4b28: xor r10, r9
    r10 = v15290;

    // 0x1811d4b2f: mov rcx, r10
    rcx = v15301;

    // 0x1811d4b36: mov r11, r10
    r11 = v15301;

    // 0x1811d4b4d: or rcx, rdi
    rcx = v15214;

    // 0x1811d4b6b: or rdx, rcx
    rdx = v15339;

    // 0x1811d4b8e: mov rdx, rax
    rdx = v15431;

    // 0x1811d4b91: mov r9, rax
    r9 = v15431;

    // 0x1811d4b9e: xor rdx, rbx
    rdx = v15437;

    // 0x1811d4ba5: mov rcx, rdx
    rcx = v15446;

    // 0x1811d4bac: mov rax, rdx
    rax = v15446;

    // 0x1811d4bc0: mov r8, r9
    r8 = v15435;

    // 0x1811d4bc3: mov r10, r9
    r10 = v15435;

    // 0x1811d4bc6: xor r8, rdi
    r8 = v15475;

    // 0x1811d4bcd: mov rcx, r8
    rcx = v15488;

    // 0x1811d4bd4: mov r9, r8
    r9 = v15488;

    // 0x1811d4c06: mov r8, r10
    r8 = v15479;

    // 0x1811d4c10: xor r8, rdi
    r8 = v15555;

    // 0x1811d4c17: mov rcx, r8
    rcx = v15577;

    // 0x1811d4c1e: mov r9, r8
    r9 = v15577;

    // 0x1811d4c49: mov r9, r10
    r9 = v15479;

    // 0x1811d4c4c: xor r9, r8
    r9 = v15633;

    // 0x1811d4c53: mov rcx, r9
    rcx = v15644;

    // 0x1811d4c5a: mov r10, r9
    r10 = v15644;

    // 0x1811d4c64: or rdi, rdx
    rdi = v15548;

    // 0x1811d4c80: or rax, rdi
    rax = v15673;

    // 0x1811d4c94: mov rax, qword ptr [rbp - 0x218]
    rax = v10802;

    // 0x1811d4cb1: mov rdi, rax
    rdi = v15764;

    // 0x1811d4cb4: mov r10, rax
    r10 = v15764;

    // 0x1811d4cb7: xor rdi, rdx
    rdi = v15766;

    // 0x1811d4cbe: mov rcx, rdi
    rcx = v15779;

    // 0x1811d4cc5: mov rax, rdi
    rax = v15779;

    // 0x1811d4cdc: mov r9, r10
    r9 = v15770;

    // 0x1811d4cdf: xor r9, r8
    r9 = v15815;

    // 0x1811d4ce6: mov rcx, r9
    rcx = v15826;

    // 0x1811d4ced: mov rdi, r9
    rdi = v15826;

    // 0x1811d4d0f: mov r8, r10
    r8 = v15770;

    // 0x1811d4d19: xor r8, rdx
    r8 = v15877;

    // 0x1811d4d20: mov rcx, r8
    rcx = v15899;

    // 0x1811d4d27: mov r9, r8
    r9 = v15899;

    // 0x1811d4d55: or rdx, rcx
    rdx = v15930;

    // 0x1811d4d62: mov r8, r10
    r8 = v15770;

    // 0x1811d4d65: xor r8, rdi
    r8 = v15971;

    // 0x1811d4d6c: mov rcx, r8
    rcx = v15982;

    // 0x1811d4d73: mov r9, r8
    r9 = v15982;

    // 0x1811d4d96: or rax, rdx
    rax = v15964;

    // 0x1811d4dbb: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5776;

    // 0x1811d4deb: mov rax, r8
    rax = v16139;

    // 0x1811d4df1: mov rcx, rax
    rcx = v16150;

    // 0x1811d4e10: mov r10, qword ptr [rbp - 0x58]
    r10 = v5806;

    // 0x1811d4e14: mov rax, qword ptr [rbp - 0x40]
    rax = v11469;

    // 0x1811d4e2c: mov al, byte ptr [rbp - 2]
    rax = t231;

    // 0x1811d4e2f: and al, byte ptr [rbp - 3]
    rax = t270;

    // 0x1811d4e32: and al, byte ptr [rbp - 0x38]
    rax = t271;

    // 0x1811d4e35: mov r11d, eax
    r11 = t272;

    // 0x1811d4e43: movzx eax, r11b
    rax = t273;

    // 0x1811d4e47: mov r11, qword ptr [rbp - 0x20]
    r11 = v11501;

    // 0x1811d4e5b: mov r11, qword ptr [rbp - 0x188]
    r11 = v6183;

    // 0x1811d4e6e: mov r14, r10
    r14 = v16310;

    // 0x1811d4e8d: mov rax, r8
    rax = v16139;

    // 0x1811d4e99: add rax, qword ptr [rbp - 0xf8]
    rax = v16333;

    // 0x1811d4ea0: adc rdi, qword ptr [rbp - 0x100]
    rdi = v16346;

    // 0x1811d4eb2: add rdx, rdi
    rdx = v16381;

    // 0x1811d4eb5: add rax, rcx
    rax = v16155;

    // 0x1811d4ebc: adc rdx, r9
    rdx = v16175;

    // 0x1811d4ed4: mov r9, qword ptr [rbp - 0x108]
    r9 = v6296;

    // 0x1811d4edb: imul r8, r9
    r8 = t274;

    // 0x1811d4edf: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6164;

    // 0x1811d4ef4: mov rax, rdx
    rax = v16448;

    // 0x1811d4efb: add rax, r8
    rax = v16442;

    // 0x1811d4f0c: imul rdi, r9
    rdi = t275;

    // 0x1811d4f10: add rdi, rdx
    rdi = v16474;

    // 0x1811d4f17: add rax, rdi
    rax = v16460;

    // 0x1811d4f1a: sub rdx, rdi
    rdx = v16468;

    // 0x1811d4f1d: mov rdi, r9
    rdi = v16440;

    // 0x1811d4f20: imul rdi, rcx
    rdi = t276;

    // 0x1811d4f27: imul rcx, r9
    rcx = t277;

    // 0x1811d4f2b: add rdi, rdx
    rdi = v16508;

    // 0x1811d4f2e: add rcx, rdx
    rcx = v16519;

    // 0x1811d4f31: add rsi, rcx
    rsi = t278;

    // 0x1811d4f34: add rcx, qword ptr [rbp - 0x208]
    rcx = v16531;

    // 0x1811d4f3b: mov r14, qword ptr [rbp - 0x98]
    r14 = v13554;

    // 0x1811d4f42: mov rdx, r14
    rdx = v16555;

    // 0x1811d4f49: sub rsi, rdx
    rsi = v16539;

    // 0x1811d4f4c: mov r8, qword ptr [rbp - 0x68]
    r8 = v13962;

    // 0x1811d4f54: sub rcx, rdx
    rcx = v16547;

    // 0x1811d4f57: add rdx, rsi
    rdx = v16573;

    // 0x1811d4f5a: sub rcx, rsi
    rcx = v16577;

    // 0x1811d4f5d: add rax, rdx
    rax = v16490;

    // 0x1811d4f60: sub rdi, rdx
    rdi = v16523;

    // 0x1811d4f67: add rax, rcx
    rax = v16601;

    // 0x1811d4f6a: sub rdi, rcx
    rdi = v16609;

    // 0x1811d4f71: add rdi, rax
    rdi = v16621;

    // 0x1811d4f85: imul rax, qword ptr [rbp - 0x210]
    rax = t279;

    // 0x1811d4f9a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6309;

    // 0x1811d4fa1: sub rax, rsi
    rax = t280;

    // 0x1811d4fa8: add rsi, rax
    rsi = v16675;

    // 0x1811d4fab: mov r10, qword ptr [rbp - 0x88]
    r10 = v5774;

    // 0x1811d4fb2: mov rdx, r10
    rdx = v16697;

    // 0x1811d4fb5: sub rdx, rsi
    rdx = t281;

    // 0x1811d4fb8: add rdx, rcx
    rdx = t282;

    // 0x1811d4fbb: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5808;

    // 0x1811d4fbf: sub rdi, rsi
    rdi = t283;

    // 0x1811d4fc6: sub rdx, rdi
    rdx = v16709;

    // 0x1811d4fd3: add rcx, rdx
    rcx = t284;

    // 0x1811d4fd6: add rax, rdi
    rax = v16727;

    // 0x1811d4fd9: add rdi, rsi
    rdi = v16689;

    // 0x1811d4fe0: mov rbx, r12
    rbx = v14702;

    // 0x1811d4fe3: add rax, rcx
    rax = v16765;

    // 0x1811d4fe6: add rdi, rcx
    rdi = v16757;

    // 0x1811d4ff0: mov r12, r13
    r12 = v14514;

    // 0x1811d4ff3: add rdi, rax
    rdi = v16779;

    // 0x1811d4ffd: mov rdx, r11
    rdx = v16287;

    // 0x1811d5000: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6322;

    // 0x1811d5024: add rcx, rsi
    rcx = v16822;

    // 0x1811d5031: add rdx, rax
    rdx = v16848;

    // 0x1811d5038: sub rax, rdx
    rax = v16836;

    // 0x1811d503b: mov r9, rdx
    r9 = v16858;

    // 0x1811d503e: mov rdx, rax
    rdx = v16862;

    // 0x1811d5041: sub rdx, rsi
    rdx = t285;

    // 0x1811d5052: mov r15, qword ptr [rbp - 0x118]
    r15 = v6348;

    // 0x1811d5059: imul rdi, r15
    rdi = t286;

    // 0x1811d505d: add rdi, r10
    rdi = t287;

    // 0x1811d506a: xor r8, qword ptr [rbp - 0x18]
    r8 = t288;

    // 0x1811d506e: add r10, r8
    r10 = t289;

    // 0x1811d507b: add r10, r13
    r10 = t290;

    // 0x1811d507e: add r10, rdx
    r10 = t291;

    // 0x1811d5081: add rdx, qword ptr [rbp - 0x110]
    rdx = t292;

    // 0x1811d5088: add r9, rcx
    r9 = v16840;

    // 0x1811d508b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v13962;

    // 0x1811d5093: sub rdx, r10
    rdx = v16935;

    // 0x1811d5096: sub rax, r10
    rax = v16862;

    // 0x1811d5099: add r9, r10
    r9 = v16943;

    // 0x1811d50a0: sub rax, rdx
    rax = v16965;

    // 0x1811d50a3: add r9, rdx
    r9 = v16973;

    // 0x1811d50aa: add r9, rax
    r9 = v16993;

    // 0x1811d50b4: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v6201;

    // 0x1811d50bb: mov rdx, r11
    rdx = v17024;

    // 0x1811d50be: or rdx, rbx
    rdx = v16769;

    // 0x1811d50c1: mov r9, rbx
    r9 = v16769;

    // 0x1811d50c4: or rdx, r12
    rdx = v16799;

    // 0x1811d50c7: mov rbx, r12
    rbx = v16799;

    // 0x1811d50d1: or rdx, rcx
    rdx = v16951;

    // 0x1811d50d4: mov r12, rcx
    r12 = v16951;

    // 0x1811d50d7: mov rcx, r14
    rcx = v16555;

    // 0x1811d50da: or rdx, r14
    rdx = v16555;

    // 0x1811d50eb: mov r14, rdx
    r14 = v17068;

    // 0x1811d50ff: add rdx, rax
    rdx = v17094;

    // 0x1811d5102: imul rdx, qword ptr [rbp - 0x120]
    rdx = t293;

    // 0x1811d511f: imul r10, r15
    r10 = t294;

    // 0x1811d5123: or rcx, r11
    rcx = v17024;

    // 0x1811d512a: mov rax, rcx
    rax = v17134;

    // 0x1811d5131: add rax, r10
    rax = v17123;

    // 0x1811d5138: add rdi, r8
    rdi = t295;

    // 0x1811d513b: add rdi, r13
    rdi = t296;

    // 0x1811d513e: add rdi, rcx
    rdi = v17164;

    // 0x1811d5145: add rax, rdi
    rax = v17144;

    // 0x1811d5148: sub rcx, rdi
    rcx = v17152;

    // 0x1811d514b: imul rsi, r15
    rsi = t297;

    // 0x1811d5159: imul rdx, r15
    rdx = t298;

    // 0x1811d515d: add rsi, rcx
    rsi = v17200;

    // 0x1811d5160: add rdx, rcx
    rdx = v17206;

    // 0x1811d5167: add rax, rsi
    rax = v17184;

    // 0x1811d516a: sub rdx, rsi
    rdx = v17218;

    // 0x1811d5171: add rdx, rax
    rdx = v17230;

    // 0x1811d5185: xor rax, qword ptr [rbp - 0x18]
    rax = t299;

    // 0x1811d5193: add rcx, rax
    rcx = t300;

    // 0x1811d5196: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6374;

    // 0x1811d519d: xor rcx, rdx
    rcx = t301;

    // 0x1811d51a0: mov rax, qword ptr [rbp - 0x190]
    rax = v6361;

    // 0x1811d51a7: sub rax, rcx
    rax = t302;

    // 0x1811d51aa: imul rax, qword ptr [rbp - 0x10]
    rax = t303;

    // 0x1811d51af: add rax, rcx
    rax = t304;

    // 0x1811d51d1: add rcx, rax
    rcx = v17336;

    // 0x1811d51e9: mov r8, qword ptr [rbp - 0x48]
    r8 = v6496;

    // 0x1811d51fb: mov rax, r8
    rax = v17363;

    // 0x1811d5201: mov r10, rax
    r10 = v17373;

    // 0x1811d5204: mov rcx, rdx
    rcx = v17374;

    // 0x1811d5207: add rcx, rsi
    rcx = v17365;

    // 0x1811d5222: mov rax, r8
    rax = v17363;

    // 0x1811d5228: mov rsi, rax
    rsi = v17400;

    // 0x1811d522b: mov r11, rdx
    r11 = v17401;

    // 0x1811d522e: add r11, rdi
    r11 = v17392;

    // 0x1811d5231: add rsi, qword ptr [rbp - 0x130]
    rsi = v6402;

    // 0x1811d523f: mov rax, qword ptr [rbp - 0x58]
    rax = v16317;

    // 0x1811d524a: add rdx, r11
    rdx = v17435;

    // 0x1811d524d: add rax, r10
    rax = v17378;

    // 0x1811d5261: mov rax, qword ptr [rbp - 0x228]
    rax = v10966;

    // 0x1811d527e: mov rdi, rax
    rdi = v17507;

    // 0x1811d5281: xor rdi, rsi
    rdi = v17509;

    // 0x1811d5288: mov rcx, rdi
    rcx = v17520;

    // 0x1811d528f: mov rdx, rdi
    rdx = v17520;

    // 0x1811d52aa: mov rdi, rax
    rdi = v17507;

    // 0x1811d52ad: xor rdi, rsi
    rdi = v17560;

    // 0x1811d52b4: mov rcx, rdi
    rcx = v17571;

    // 0x1811d52bb: mov r8, rdi
    r8 = v17571;

    // 0x1811d52e6: mov r8, rax
    r8 = v17507;

    // 0x1811d52e9: xor r8, rdi
    r8 = v17627;

    // 0x1811d52f0: mov rcx, r8
    rcx = v17638;

    // 0x1811d52f7: mov r9, r8
    r9 = v17638;

    // 0x1811d5322: xor rax, r8
    rax = v17694;

    // 0x1811d5329: mov rcx, rax
    rcx = v17703;

    // 0x1811d5330: mov r9, rax
    r9 = v17703;

    // 0x1811d533a: or rdi, rsi
    rdi = v17620;

    // 0x1811d5356: or rax, rdi
    rax = v17732;

    // 0x1811d537d: mov rdi, rax
    rdi = v17808;

    // 0x1811d5380: xor rdi, rsi
    rdi = v17810;

    // 0x1811d5387: mov rcx, rdi
    rcx = v17821;

    // 0x1811d538e: mov rdx, rdi
    rdx = v17821;

    // 0x1811d53a9: mov rdi, rax
    rdi = v17808;

    // 0x1811d53ac: xor rdi, rsi
    rdi = v17861;

    // 0x1811d53b3: mov rcx, rdi
    rcx = v17872;

    // 0x1811d53ba: mov r8, rdi
    r8 = v17872;

    // 0x1811d53e5: mov r8, rax
    r8 = v17808;

    // 0x1811d53e8: xor r8, rdi
    r8 = v17928;

    // 0x1811d53ef: mov rcx, r8
    rcx = v17939;

    // 0x1811d53f6: mov r9, r8
    r9 = v17939;

    // 0x1811d5421: xor rax, r8
    rax = v17995;

    // 0x1811d5428: mov rcx, rax
    rcx = v18004;

    // 0x1811d542f: mov r9, rax
    r9 = v18004;

    // 0x1811d5439: or rdi, rsi
    rdi = v17921;

    // 0x1811d5455: or rax, rdi
    rax = v18033;

    // 0x1811d545b: mov r11, rcx
    r11 = v18081;

    // 0x1811d5462: mov rax, qword ptr [rbp - 0x248]
    rax = v8828;

    // 0x1811d547f: mov rdi, rax
    rdi = v18113;

    // 0x1811d5482: xor rdi, rsi
    rdi = v18115;

    // 0x1811d5489: mov rcx, rdi
    rcx = v18126;

    // 0x1811d5490: mov rdx, rdi
    rdx = v18126;

    // 0x1811d54ab: mov r8, rax
    r8 = v18113;

    // 0x1811d54ae: xor r8, rsi
    r8 = v18166;

    // 0x1811d54b5: mov rcx, r8
    rcx = v18177;

    // 0x1811d54bc: mov rdi, r8
    rdi = v18177;

    // 0x1811d54da: mov r9, rax
    r9 = v18113;

    // 0x1811d54dd: xor r9, r8
    r9 = v18224;

    // 0x1811d54e4: mov rcx, r9
    rcx = v18235;

    // 0x1811d54eb: mov rsi, r9
    rsi = v18235;

    // 0x1811d5516: xor rax, rdi
    rax = v18291;

    // 0x1811d551d: mov rcx, rax
    rcx = v18300;

    // 0x1811d5524: mov r8, rax
    r8 = v18300;

    // 0x1811d553b: or rcx, r10
    rcx = v18266;

    // 0x1811d555e: or rax, rcx
    rax = v18338;

    // 0x1811d5584: mov r9, rax
    r9 = v18425;

    // 0x1811d5587: xor r9, r8
    r9 = v18427;

    // 0x1811d558e: mov rcx, r9
    rcx = v18438;

    // 0x1811d5595: mov rsi, r9
    rsi = v18438;

    // 0x1811d55ba: mov r8, rax
    r8 = v18425;

    // 0x1811d55bd: xor r8, rdi
    r8 = v18487;

    // 0x1811d55c4: mov rcx, r8
    rcx = v18498;

    // 0x1811d55cb: mov r9, r8
    r9 = v18498;

    // 0x1811d55f6: mov r9, rax
    r9 = v18425;

    // 0x1811d55f9: xor r9, r8
    r9 = v18554;

    // 0x1811d5600: mov rcx, r9
    rcx = v18565;

    // 0x1811d5607: mov r10, r9
    r10 = v18565;

    // 0x1811d5632: xor rax, r9
    rax = v18621;

    // 0x1811d5639: mov rcx, rax
    rcx = v18630;

    // 0x1811d5640: mov r10, rax
    r10 = v18630;

    // 0x1811d564a: or r8, rdi
    r8 = v18547;

    // 0x1811d5666: or rax, r8
    rax = v18659;

    // 0x1811d566c: mov rdi, rcx
    rdi = v18707;

    // 0x1811d568f: mov r9, rsi
    r9 = v18739;

    // 0x1811d5692: xor r9, rax
    r9 = v18741;

    // 0x1811d5699: mov rcx, r9
    rcx = v18752;

    // 0x1811d56a0: mov r8, r9
    r8 = v18752;

    // 0x1811d56c1: mov r10, rsi
    r10 = v18739;

    // 0x1811d56c4: xor r10, rdx
    r10 = v18797;

    // 0x1811d56cb: mov rcx, r10
    rcx = v18808;

    // 0x1811d56d2: mov r9, r10
    r9 = v18808;

    // 0x1811d56f4: mov r11, rsi
    r11 = v18739;

    // 0x1811d56f7: xor r11, r10
    r11 = v18859;

    // 0x1811d56fe: mov rcx, r11
    rcx = v18870;

    // 0x1811d5705: mov rdx, r11
    rdx = v18870;

    // 0x1811d5730: xor rsi, r9
    rsi = v18926;

    // 0x1811d5737: mov rcx, rsi
    rcx = v18935;

    // 0x1811d573e: mov r10, rsi
    r10 = v18935;

    // 0x1811d5755: or rcx, rbx
    rcx = v18901;

    // 0x1811d576f: or rdx, rcx
    rdx = v18973;

    // 0x1811d5786: mov rcx, qword ptr [rbp - 0x258]
    rcx = v9239;

    // 0x1811d57a3: mov r8, rdx
    r8 = v19062;

    // 0x1811d57a6: xor r8, rdi
    r8 = v19064;

    // 0x1811d57ad: mov rcx, r8
    rcx = v19075;

    // 0x1811d57b4: mov rsi, r8
    rsi = v19075;

    // 0x1811d57c8: mov r10, rdx
    r10 = v19062;

    // 0x1811d57cb: xor r10, r9
    r10 = v19104;

    // 0x1811d57d2: mov rcx, r10
    rcx = v19115;

    // 0x1811d57d9: mov r11, r10
    r11 = v19115;

    // 0x1811d580b: mov r9, rdx
    r9 = v19062;

    // 0x1811d580e: xor r9, rdi
    r9 = v19182;

    // 0x1811d5815: mov rcx, r9
    rcx = v19193;

    // 0x1811d581c: mov r10, r9
    r10 = v19193;

    // 0x1811d583d: or rdi, r8
    rdi = v19175;

    // 0x1811d584a: xor rdx, r8
    rdx = v19256;

    // 0x1811d5851: mov rcx, rdx
    rcx = v19265;

    // 0x1811d5858: mov r9, rdx
    r9 = v19265;

    // 0x1811d587b: or rcx, rdi
    rcx = v19249;

    // 0x1811d5881: mov r14, rdx
    r14 = v19335;

    // 0x1811d588b: mov rcx, qword ptr [rbp - 0x238]
    rcx = v10434;

    // 0x1811d58a8: mov r8, rdx
    r8 = v19367;

    // 0x1811d58ab: xor r8, rdi
    r8 = v19369;

    // 0x1811d58b2: mov rcx, r8
    rcx = v19380;

    // 0x1811d58b9: mov rsi, r8
    rsi = v19380;

    // 0x1811d58ca: mov rdi, rdx
    rdi = v19367;

    // 0x1811d58d7: xor rdi, r9
    rdi = v19422;

    // 0x1811d58de: mov rcx, rdi
    rcx = v19431;

    // 0x1811d58e5: mov r8, rdi
    r8 = v19431;

    // 0x1811d5903: mov r10, rdx
    r10 = v19367;

    // 0x1811d5906: xor r10, r9
    r10 = v19478;

    // 0x1811d590d: mov rcx, r10
    rcx = v19489;

    // 0x1811d5914: mov rdi, r10
    rdi = v19489;

    // 0x1811d593f: xor rdx, r8
    rdx = v19545;

    // 0x1811d5946: mov rcx, rdx
    rcx = v19554;

    // 0x1811d594d: mov r9, rdx
    r9 = v19554;

    // 0x1811d5954: shr r9, cl
    r9 = v19569;

    // 0x1811d5964: or rcx, r11
    rcx = v19520;

    // 0x1811d5988: or rsi, rcx
    rsi = v19592;

    // 0x1811d5998: mov rcx, qword ptr [rbp - 0x270]
    rcx = v9392;

    // 0x1811d59b5: mov r9, rsi
    r9 = v19684;

    // 0x1811d59b8: xor r9, r8
    r9 = v19686;

    // 0x1811d59bf: mov rcx, r9
    rcx = v19697;

    // 0x1811d59c6: mov rdi, r9
    rdi = v19697;

    // 0x1811d59e1: mov r10, rsi
    r10 = v19684;

    // 0x1811d59e4: xor r10, r8
    r10 = v19737;

    // 0x1811d59eb: mov rcx, r10
    rcx = v19748;

    // 0x1811d59f2: mov r9, r10
    r9 = v19748;

    // 0x1811d5a10: mov r11, rsi
    r11 = v19684;

    // 0x1811d5a13: xor r11, r10
    r11 = v19795;

    // 0x1811d5a1a: mov rcx, r11
    rcx = v19806;

    // 0x1811d5a21: mov r8, r11
    r8 = v19806;

    // 0x1811d5a28: shr r8, cl
    r8 = v19821;

    // 0x1811d5a4c: xor rsi, r9
    rsi = v19862;

    // 0x1811d5a53: mov rcx, rsi
    rcx = v19871;

    // 0x1811d5a5a: mov r10, rsi
    r10 = v19871;

    // 0x1811d5a71: or rcx, rbx
    rcx = v19837;

    // 0x1811d5a93: or rsi, rcx
    rsi = v19909;

    // 0x1811d5ad1: mov r9, rsi
    r9 = v20021;

    // 0x1811d5ad4: xor r9, r8
    r9 = v20028;

    // 0x1811d5adb: mov rcx, r9
    rcx = v20039;

    // 0x1811d5ae2: mov rdi, r9
    rdi = v20039;

    // 0x1811d5afd: mov r10, rsi
    r10 = v20021;

    // 0x1811d5b00: xor r10, r8
    r10 = v20079;

    // 0x1811d5b07: mov rcx, r10
    rcx = v20090;

    // 0x1811d5b0e: mov r9, r10
    r9 = v20090;

    // 0x1811d5b2c: mov r11, rsi
    r11 = v20021;

    // 0x1811d5b2f: xor r11, r10
    r11 = v20137;

    // 0x1811d5b36: mov rcx, r11
    rcx = v20148;

    // 0x1811d5b3d: mov r8, r11
    r8 = v20148;

    // 0x1811d5b68: xor rsi, r9
    rsi = v20204;

    // 0x1811d5b6f: mov rcx, rsi
    rcx = v20213;

    // 0x1811d5b76: mov r10, rsi
    r10 = v20213;

    // 0x1811d5b8d: or rcx, r14
    rcx = v20179;

    // 0x1811d5bbc: add r14, qword ptr [rbp - 0xa8]
    r14 = v20310;

    // 0x1811d5bea: or rsi, rcx
    rsi = v20251;

    // 0x1811d5bf0: mov rbx, qword ptr [rbp - 0x268]
    rbx = v10496;

    // 0x1811d5c00: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10618;

    // 0x1811d5c28: mov rdi, rbx
    rdi = v20412;

    // 0x1811d5c2b: xor rdi, rsi
    rdi = v20419;

    // 0x1811d5c32: mov rcx, rdi
    rcx = v20430;

    // 0x1811d5c39: mov r8, rdi
    r8 = v20430;

    // 0x1811d5c54: mov r9, rbx
    r9 = v20412;

    // 0x1811d5c57: xor r9, rdi
    r9 = v20470;

    // 0x1811d5c5e: mov rcx, r9
    rcx = v20481;

    // 0x1811d5c65: mov rsi, r9
    rsi = v20481;

    // 0x1811d5c90: mov r9, rbx
    r9 = v20412;

    // 0x1811d5c93: xor r9, r8
    r9 = v20537;

    // 0x1811d5c9a: mov rcx, r9
    rcx = v20548;

    // 0x1811d5ca1: mov r10, r9
    r10 = v20548;

    // 0x1811d5ccc: xor rbx, r9
    rbx = v20604;

    // 0x1811d5cd3: mov rcx, rbx
    rcx = v20613;

    // 0x1811d5cda: mov r10, rbx
    r10 = v20613;

    // 0x1811d5ce4: or r8, rdi
    r8 = v20530;

    // 0x1811d5cfe: or rcx, r8
    rcx = v20642;

    // 0x1811d5d2c: mov rsi, rdi
    rsi = v20727;

    // 0x1811d5d2f: xor rsi, rax
    rsi = v18741;

    // 0x1811d5d36: mov rcx, rsi
    rcx = v20743;

    // 0x1811d5d3d: mov r8, rsi
    r8 = v20743;

    // 0x1811d5d54: mov r10, rdi
    r10 = v20727;

    // 0x1811d5d57: xor r10, r9
    r10 = v20779;

    // 0x1811d5d5e: mov rcx, r10
    rcx = v20790;

    // 0x1811d5d65: mov rsi, r10
    rsi = v20790;

    // 0x1811d5d87: mov rax, rdi
    rax = v20727;

    // 0x1811d5d8a: xor rax, r10
    rax = v20841;

    // 0x1811d5d91: mov rcx, rax
    rcx = v20852;

    // 0x1811d5d98: mov r9, rax
    r9 = v20852;

    // 0x1811d5dc6: or rax, rcx
    rax = v20883;

    // 0x1811d5dd3: xor rdi, r8
    rdi = v20924;

    // 0x1811d5dda: mov rcx, rdi
    rcx = v20933;

    // 0x1811d5de1: mov r9, rdi
    r9 = v20933;

    // 0x1811d5e06: or rcx, rax
    rcx = v20917;

    // 0x1811d5e0c: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v7163;

    // 0x1811d5e31: mov rdi, r11
    rdi = v21038;

    // 0x1811d5e34: xor rdi, rsi
    rdi = v21045;

    // 0x1811d5e3b: mov rcx, rdi
    rcx = v21056;

    // 0x1811d5e42: mov rdx, rdi
    rdx = v21056;

    // 0x1811d5e49: shr rdx, cl
    rdx = v21071;

    // 0x1811d5e5d: mov r8, r11
    r8 = v21038;

    // 0x1811d5e60: xor r8, rsi
    r8 = v21096;

    // 0x1811d5e67: mov rcx, r8
    rcx = v21107;

    // 0x1811d5e6e: mov rdi, r8
    rdi = v21107;

    // 0x1811d5e8c: mov r9, r11
    r9 = v21038;

    // 0x1811d5e8f: xor r9, r8
    r9 = v21154;

    // 0x1811d5e96: mov rcx, r9
    rcx = v21165;

    // 0x1811d5e9d: mov rsi, r9
    rsi = v21165;

    // 0x1811d5ec8: xor r11, rdi
    r11 = v21221;

    // 0x1811d5ecf: mov rcx, r11
    rcx = v21230;

    // 0x1811d5ed6: mov r8, r11
    r8 = v21230;

    // 0x1811d5eed: or rcx, r10
    rcx = v21196;

    // 0x1811d5f0c: or rdx, rcx
    rdx = v21268;

    // 0x1811d5f1c: mov r11, qword ptr [rbp - 0x298]
    r11 = v8247;

    // 0x1811d5f23: mov rsi, r11
    rsi = v21327;

    // 0x1811d5f26: xor rsi, r8
    rsi = v21325;

    // 0x1811d5f2d: mov rcx, rsi
    rcx = v21338;

    // 0x1811d5f34: mov rdi, rsi
    rdi = v21338;

    // 0x1811d5f4b: mov r10, r11
    r10 = v21327;

    // 0x1811d5f4e: xor r10, r9
    r10 = v21374;

    // 0x1811d5f55: mov rcx, r10
    rcx = v21385;

    // 0x1811d5f5c: mov rsi, r10
    rsi = v21385;

    // 0x1811d5f7e: mov r9, r11
    r9 = v21327;

    // 0x1811d5f81: xor r9, r8
    r9 = v21436;

    // 0x1811d5f88: mov rcx, r9
    rcx = v21447;

    // 0x1811d5f8f: mov r10, r9
    r10 = v21447;

    // 0x1811d5fbd: or rdi, rcx
    rdi = v21478;

    // 0x1811d5fca: mov r10, r11
    r10 = v21327;

    // 0x1811d5fcd: xor r10, r8
    r10 = v21519;

    // 0x1811d5fd4: mov rcx, r10
    rcx = v21530;

    // 0x1811d5fdb: mov r9, r10
    r9 = v21530;

    // 0x1811d6004: or rcx, rdi
    rcx = v21512;

    // 0x1811d6007: sete r13b
    r13 = 0x1;

    // 0x1811d6027: mov r8, rsi
    r8 = v21633;

    // 0x1811d602a: xor r8, rdi
    r8 = v21635;

    // 0x1811d6031: mov rcx, r8
    rcx = v21646;

    // 0x1811d6038: mov rax, r8
    rax = v21646;

    // 0x1811d6053: mov r9, rsi
    r9 = v21633;

    // 0x1811d6056: xor r9, r8
    r9 = v21686;

    // 0x1811d605d: mov rcx, r9
    rcx = v21697;

    // 0x1811d6064: mov rdi, r9
    rdi = v21697;

    // 0x1811d606b: shr rdi, cl
    rdi = v21712;

    // 0x1811d608f: mov r9, rsi
    r9 = v21633;

    // 0x1811d6092: xor r9, r11
    r9 = v21753;

    // 0x1811d6099: mov rcx, r9
    rcx = v21764;

    // 0x1811d60a0: mov r15, r9
    r15 = v21764;

    // 0x1811d60cb: xor rsi, r9
    rsi = v21820;

    // 0x1811d60d2: mov rcx, rsi
    rcx = v21829;

    // 0x1811d60d9: mov r15, rsi
    r15 = v21829;

    // 0x1811d60e3: or r10, r8
    r10 = v21746;

    // 0x1811d610a: or rcx, r10
    rcx = v21858;

    // 0x1811d610d: sete r12b
    r12 = 0x1;

    // 0x1811d612d: mov r9, rdx
    r9 = v21941;

    // 0x1811d6130: xor r9, r8
    r9 = v21943;

    // 0x1811d6137: mov rcx, r9
    rcx = v21954;

    // 0x1811d613e: mov rsi, r9
    rsi = v21954;

    // 0x1811d6155: mov r15, rdx
    r15 = v21941;

    // 0x1811d6158: xor r15, r10
    r15 = v21990;

    // 0x1811d615f: mov rcx, r15
    rcx = v22001;

    // 0x1811d6166: mov r9, r15
    r9 = v22001;

    // 0x1811d6188: mov r15, rdx
    r15 = v21941;

    // 0x1811d618b: xor r15, r10
    r15 = v22052;

    // 0x1811d6192: mov rcx, r15
    rcx = v22063;

    // 0x1811d6199: mov r8, r15
    r8 = v22063;

    // 0x1811d61ba: xor rdx, r11
    rdx = v21753;

    // 0x1811d61c1: mov rcx, rdx
    rcx = v22126;

    // 0x1811d61c8: mov r9, rdx
    r9 = v22126;

    // 0x1811d61df: or rcx, rax
    rcx = v22094;

    // 0x1811d6205: or rdx, rcx
    rdx = v22164;

    // 0x1811d6208: sete r14b
    r14 = 0x1;

    // 0x1811d620c: mov rcx, qword ptr [rbp - 0x178]
    rcx = v9050;

    // 0x1811d6229: mov r8, rdi
    r8 = v22247;

    // 0x1811d622c: xor r8, rsi
    r8 = v22249;

    // 0x1811d6233: mov rcx, r8
    rcx = v22260;

    // 0x1811d623a: mov rdx, r8
    rdx = v22260;

    // 0x1811d6244: mov rcx, qword ptr [rbp - 0x290]
    rcx = v12325;

    // 0x1811d624b: mov r9, qword ptr [rbp - 0x288]
    r9 = v12372;

    // 0x1811d6252: add rcx, r9
    rcx = v22289;

    // 0x1811d6255: mov r9, qword ptr [rbp - 0xa8]
    r9 = v11428;

    // 0x1811d625c: mov r10, qword ptr [rbp - 0x280]
    r10 = v12407;

    // 0x1811d6278: mov r10, rdi
    r10 = v22247;

    // 0x1811d627b: xor r10, rsi
    r10 = v22320;

    // 0x1811d6282: mov rcx, r10
    rcx = v22331;

    // 0x1811d6289: mov r8, r10
    r8 = v22331;

    // 0x1811d62a7: mov r11, rdi
    r11 = v22247;

    // 0x1811d62aa: xor r11, r10
    r11 = v22378;

    // 0x1811d62b1: mov rcx, r11
    rcx = v22389;

    // 0x1811d62b8: mov rsi, r11
    rsi = v22389;

    // 0x1811d62e3: xor rdi, r8
    rdi = v22445;

    // 0x1811d62ea: mov rcx, rdi
    rcx = v22454;

    // 0x1811d62f1: mov r10, rdi
    r10 = v22454;

    // 0x1811d6308: or rcx, r15
    rcx = v22420;

    // 0x1811d632c: or rdx, rcx
    rdx = v22492;

    // 0x1811d632f: sete r15b
    r15 = 0x1;

    // 0x1811d6349: mov rcx, qword ptr [rbp - 0x60]
    rcx = v18081;

    // 0x1811d6350: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18395;

    // 0x1811d6359: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18707;

    // 0x1811d6362: mov rdx, qword ptr [rbp - 0x40]
    rdx = v19016;

    // 0x1811d636b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v19335;

    // 0x1811d63a1: mov rax, qword ptr [rbp - 0x48]
    rax = v20327;

    // 0x1811d63ad: add rax, qword ptr [rbp - 0x78]
    rax = v22719;

    // 0x1811d63b1: mov rdx, qword ptr [rbp - 0x148]
    rdx = v20344;

    // 0x1811d63b8: add rdx, rcx
    rdx = v22741;

    // 0x1811d63bb: sub rax, rcx
    rax = v22733;

    // 0x1811d63c6: add rax, rdx
    rax = v22743;

    // 0x1811d63d7: or r11, qword ptr [rbp - 0xe8]
    r11 = 0x7ffffffffffffff;

    // 0x1811d63e8: mov r9, qword ptr [rbp - 0x2a0]
    r9 = v9852;

    // 0x1811d63ef: mov rdi, r9
    rdi = v22793;

    // 0x1811d63f2: xor rdi, rdx
    rdi = v22791;

    // 0x1811d63f9: mov rcx, rdi
    rcx = v22804;

    // 0x1811d6400: mov rax, rdi
    rax = v22804;

    // 0x1811d6414: mov r10, r9
    r10 = v22793;

    // 0x1811d6417: xor r10, r8
    r10 = v22833;

    // 0x1811d641a: imul r10, r8
    r10 = 0xf8b0e16ecc3b96f9;

    // 0x1811d641e: mov rcx, r10
    rcx = v22844;

    // 0x1811d6425: mov rsi, r10
    rsi = v22844;

    // 0x1811d6440: mov rdx, r9
    rdx = v22793;

    // 0x1811d644d: xor rdx, r8
    rdx = v22904;

    // 0x1811d6454: mov rcx, rdx
    rcx = v22913;

    // 0x1811d645b: mov rdi, rdx
    rdi = v22913;

    // 0x1811d6489: or rdx, rcx
    rdx = v22944;

    // 0x1811d6496: mov rdi, r9
    rdi = v22793;

    // 0x1811d6499: xor rdi, rsi
    rdi = v22985;

    // 0x1811d64a0: mov rcx, rdi
    rcx = v22996;

    // 0x1811d64a3: mov r8, rdi
    r8 = v22996;

    // 0x1811d64d2: mov rcx, r11
    rcx = v22784;

    // 0x1811d64dc: or rax, rdx
    rax = v22978;

    // 0x1811d64df: sete bl
    rbx = 0x764808078a9b4301;

    // 0x1811d64e2: mov rax, qword ptr [rbp - 0xb8]
    rax = v10618;

    // 0x1811d64f2: movzx r9d, al
    r9 = 0x0;

    // 0x1811d6500: mov rdi, r9
    rdi = v23100;

    // 0x1811d6503: xor rdi, rsi
    rdi = v23102;

    // 0x1811d650a: mov rcx, rdi
    rcx = v23113;

    // 0x1811d6511: mov r8, rdi
    r8 = v23113;

    // 0x1811d651b: mov rax, qword ptr [rbp - 0x160]
    rax = v12455;

    // 0x1811d6522: mov rcx, qword ptr [rbp - 0x158]
    rcx = v12481;

    // 0x1811d6529: mov edx, dword ptr [rbp - 0x150]
    rdx = t191;

    // 0x1811d6543: mov rsi, r9
    rsi = v23100;

    // 0x1811d6546: xor rsi, rdi
    rsi = v23166;

    // 0x1811d654d: mov rcx, rsi
    rcx = v23177;

    // 0x1811d6550: shr rcx, 0x3c
    rcx = 0x8;

    // 0x1811d6554: mov rax, rsi
    rax = v23177;

    // 0x1811d6561: imul rax, rdi
    rax = 0x4d87546343723318;

    // 0x1811d6565: xor r8, rax
    r8 = 0xda05cc33c5a9f50d;

    // 0x1811d6572: xor rdi, r8
    rdi = 0x0;

    // 0x1811d6575: movabs rsi, 0xd3171c8b935763b9
    rsi = 0xd3171c8b935763b9;

    // 0x1811d657f: mov rdx, r9
    rdx = v23100;

    // 0x1811d6582: xor rdx, rsi
    rdx = v23233;

    // 0x1803c8869: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x1803c886e;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee7f = t312;
    *(uint8_t*)0x7fff001fee7e = t313;
    *(uint8_t*)0x7fff001fee7d = t314;
    *(uint8_t*)0x7fff001fee7c = t315;
    *(uint8_t*)0x7fff001fee7b = t316;
    *(uint8_t*)0x7fff001fee7a = t317;
    *(uint8_t*)0x7fff001fee79 = t318;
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
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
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
    *(uint8_t*)0x7fff001feebf = t326;
    *(uint8_t*)0x7fff001feebe = t327;
    *(uint8_t*)0x7fff001feebd = t328;
    *(uint8_t*)0x7fff001feebc = t329;
    *(uint8_t*)0x7fff001feebb = t330;
    *(uint8_t*)0x7fff001feeba = t331;
    *(uint8_t*)0x7fff001feeb9 = t332;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t333;
    *(uint8_t*)0x7fff001feec6 = t334;
    *(uint8_t*)0x7fff001feec5 = t335;
    *(uint8_t*)0x7fff001feec4 = t336;
    *(uint8_t*)0x7fff001feec3 = t337;
    *(uint8_t*)0x7fff001feec2 = t338;
    *(uint8_t*)0x7fff001feec1 = t339;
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
    *(uint8_t*)0x7fff001feee7 = t340;
    *(uint8_t*)0x7fff001feee6 = t341;
    *(uint8_t*)0x7fff001feee5 = t342;
    *(uint8_t*)0x7fff001feee4 = t343;
    *(uint8_t*)0x7fff001feee3 = t344;
    *(uint8_t*)0x7fff001feee2 = t345;
    *(uint8_t*)0x7fff001feee1 = t346;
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
    *(uint8_t*)0x7fff001feeff = t347;
    *(uint8_t*)0x7fff001feefe = t348;
    *(uint8_t*)0x7fff001feefd = t349;
    *(uint8_t*)0x7fff001feefc = t350;
    *(uint8_t*)0x7fff001feefb = t351;
    *(uint8_t*)0x7fff001feefa = t352;
    *(uint8_t*)0x7fff001feef9 = t353;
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
    *(uint8_t*)0x7fff001fef0f = t354;
    *(uint8_t*)0x7fff001fef0e = t355;
    *(uint8_t*)0x7fff001fef0d = t356;
    *(uint8_t*)0x7fff001fef0c = t357;
    *(uint8_t*)0x7fff001fef0b = t358;
    *(uint8_t*)0x7fff001fef0a = t359;
    *(uint8_t*)0x7fff001fef09 = t360;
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
    *(uint8_t*)0x7fff001fef37 = t361;
    *(uint8_t*)0x7fff001fef36 = t362;
    *(uint8_t*)0x7fff001fef35 = t363;
    *(uint8_t*)0x7fff001fef34 = t364;
    *(uint8_t*)0x7fff001fef33 = t365;
    *(uint8_t*)0x7fff001fef32 = t366;
    *(uint8_t*)0x7fff001fef31 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef7f = t375;
    *(uint8_t*)0x7fff001fef7e = t376;
    *(uint8_t*)0x7fff001fef7d = t377;
    *(uint8_t*)0x7fff001fef7c = t378;
    *(uint8_t*)0x7fff001fef7b = t379;
    *(uint8_t*)0x7fff001fef7a = t380;
    *(uint8_t*)0x7fff001fef79 = t381;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t382;
    *(uint8_t*)0x7fff001fefbe = t383;
    *(uint8_t*)0x7fff001fefbd = t384;
    *(uint8_t*)0x7fff001fefbc = t385;
    *(uint8_t*)0x7fff001fefbb = t386;
    *(uint8_t*)0x7fff001fefba = t387;
    *(uint8_t*)0x7fff001fefb9 = t388;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c8878: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815c7f6c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815c7f7a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1815c7f8f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa6;
    *(uint8_t*)0x7fff001fefe6 = 0x3e;
    *(uint8_t*)0x7fff001fefe5 = 0x50;
    *(uint8_t*)0x7fff001fefe4 = 0x2f;
    *(uint8_t*)0x7fff001fefe3 = 0xaf;
    *(uint8_t*)0x7fff001fefe2 = 0xf9;
    *(uint8_t*)0x7fff001fefe1 = 0xac;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180e230f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e2310d: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t389;
    *(uint8_t*)0x7fff001fed66 = t390;
    *(uint8_t*)0x7fff001fed65 = t391;
    *(uint8_t*)0x7fff001fed64 = t392;
    *(uint8_t*)0x7fff001fed63 = t393;
    *(uint8_t*)0x7fff001fed62 = t394;
    *(uint8_t*)0x7fff001fed61 = t395;
    *(uint64_t*)0x7fff001fed60 = v2807;

    // 0x180e23138: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1d336642289cd9d9;

    // 0x180e2313e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2850;

    // 0x180e2314f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1d336642289cd9da;

    // 0x180e231ba: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t396;
    *(uint8_t*)0x7fff001fee2e = t397;
    *(uint8_t*)0x7fff001fee2d = t398;
    *(uint8_t*)0x7fff001fee2c = t399;
    *(uint8_t*)0x7fff001fee2b = t400;
    *(uint8_t*)0x7fff001fee2a = t401;
    *(uint8_t*)0x7fff001fee29 = t402;
    *(uint64_t*)0x7fff001fee28 = v2983;

    // 0x180e23255: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t403;
    *(uint8_t*)0x7fff001fed6e = t404;
    *(uint8_t*)0x7fff001fed6d = t405;
    *(uint8_t*)0x7fff001fed6c = t406;
    *(uint8_t*)0x7fff001fed6b = t407;
    *(uint8_t*)0x7fff001fed6a = t408;
    *(uint8_t*)0x7fff001fed69 = t409;
    *(uint64_t*)0x7fff001fed68 = v3084;

    // 0x180e2328a: cmp r11, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x180e23290: and eax, ebx
    *(bytes<0>*)<sym> = t411;

    // 0x180e232a9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3283;

    // 0x180e232ec: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3353;

    // 0x180e233bd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t412;
    *(uint8_t*)0x7fff001fed7e = t413;
    *(uint8_t*)0x7fff001fed7d = t414;
    *(uint8_t*)0x7fff001fed7c = t415;
    *(uint8_t*)0x7fff001fed7b = t416;
    *(uint8_t*)0x7fff001fed7a = t417;
    *(uint8_t*)0x7fff001fed79 = t418;
    *(uint64_t*)0x7fff001fed78 = v3254;

    // 0x180e233cd: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t419;
    *(uint8_t*)0x7fff001fed76 = t420;
    *(uint8_t*)0x7fff001fed75 = t421;
    *(uint8_t*)0x7fff001fed74 = t422;
    *(uint8_t*)0x7fff001fed73 = t423;
    *(uint8_t*)0x7fff001fed72 = t424;
    *(uint8_t*)0x7fff001fed71 = t425;
    *(uint64_t*)0x7fff001fed70 = v3604;

    // 0x180e233de: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3629;

    // 0x180e23439: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9cd1dc7684bb7f5e;

    // 0x180e2344d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3751;

    // 0x180e234a9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x74331a9f7576c8;

    // 0x180e23562: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4086;

    // 0x180e235b8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x64f86a12c0a6bfeb;

    // 0x180e235bf: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4197;

    // 0x180e235c8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t426;
    *(uint8_t*)0x7fff001fee16 = t427;
    *(uint8_t*)0x7fff001fee15 = t428;
    *(uint8_t*)0x7fff001fee14 = t429;
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint64_t*)0x7fff001fee10 = v4210;

    // 0x180e235d1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t433;
    *(uint8_t*)0x7fff001fedbe = t434;
    *(uint8_t*)0x7fff001fedbd = t435;
    *(uint8_t*)0x7fff001fedbc = t436;
    *(uint8_t*)0x7fff001fedbb = t437;
    *(uint8_t*)0x7fff001fedba = t438;
    *(uint8_t*)0x7fff001fedb9 = t439;
    *(uint64_t*)0x7fff001fedb8 = v4223;

    // 0x180e235dd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t440;
    *(uint8_t*)0x7fff001fed9e = t441;
    *(uint8_t*)0x7fff001fed9d = t442;
    *(uint8_t*)0x7fff001fed9c = t443;
    *(uint8_t*)0x7fff001fed9b = t444;
    *(uint8_t*)0x7fff001fed9a = t445;
    *(uint8_t*)0x7fff001fed99 = t446;
    *(uint64_t*)0x7fff001fed98 = v4236;

    // 0x180e235ec: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t447;
    *(uint8_t*)0x7fff001fed96 = t448;
    *(uint8_t*)0x7fff001fed95 = t449;
    *(uint8_t*)0x7fff001fed94 = t450;
    *(uint8_t*)0x7fff001fed93 = t451;
    *(uint8_t*)0x7fff001fed92 = t452;
    *(uint8_t*)0x7fff001fed91 = t453;
    *(uint64_t*)0x7fff001fed90 = v4249;

    // 0x180e235fb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t454;
    *(uint8_t*)0x7fff001fed8e = t455;
    *(uint8_t*)0x7fff001fed8d = t456;
    *(uint8_t*)0x7fff001fed8c = t457;
    *(uint8_t*)0x7fff001fed8b = t458;
    *(uint8_t*)0x7fff001fed8a = t459;
    *(uint8_t*)0x7fff001fed89 = t460;
    *(uint64_t*)0x7fff001fed88 = v4262;

    // 0x180e2360a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t461;
    *(uint8_t*)0x7fff001fedae = t462;
    *(uint8_t*)0x7fff001fedad = t463;
    *(uint8_t*)0x7fff001fedac = t464;
    *(uint8_t*)0x7fff001fedab = t465;
    *(uint8_t*)0x7fff001fedaa = t466;
    *(uint8_t*)0x7fff001feda9 = t467;
    *(uint64_t*)0x7fff001feda8 = v4275;

    // 0x180e23621: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4290;

    // 0x180e2363a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4307;

    // 0x180e2364e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4326;

    // 0x180e2367e: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4395;

    // 0x180e23685: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t468;
    *(uint8_t*)0x7fff001fede6 = t469;
    *(uint8_t*)0x7fff001fede5 = t470;
    *(uint8_t*)0x7fff001fede4 = t471;
    *(uint8_t*)0x7fff001fede3 = t472;
    *(uint8_t*)0x7fff001fede2 = t473;
    *(uint8_t*)0x7fff001fede1 = t474;
    *(uint64_t*)0x7fff001fede0 = v3890;

    // 0x180e2368f: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t475;
    *(uint8_t*)0x7fff001fedde = t476;
    *(uint8_t*)0x7fff001feddd = t477;
    *(uint8_t*)0x7fff001feddc = t478;
    *(uint8_t*)0x7fff001feddb = t479;
    *(uint8_t*)0x7fff001fedda = t480;
    *(uint8_t*)0x7fff001fedd9 = t481;
    *(uint64_t*)0x7fff001fedd8 = v4109;

    // 0x180e236aa: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4465;

    // 0x180e236b8: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe51adf59b5da6962;

    // 0x180e236d9: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180e236f9: mov qword ptr [rcx + r8], r11
    *(uint64_t*)0x7fff001fed58 = v4549;

    // 0x180e237a1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4716;

    // 0x180e237e8: cmp r14, rax
    *(bytes<0>*)<sym> = t482;

    // 0x180e2380d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4879;

    // 0x180e2384a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4951;

    // 0x180e23852: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t483;
    *(uint8_t*)0x7fff001fee06 = t484;
    *(uint8_t*)0x7fff001fee05 = t485;
    *(uint8_t*)0x7fff001fee04 = t486;
    *(uint8_t*)0x7fff001fee03 = t487;
    *(uint8_t*)0x7fff001fee02 = t488;
    *(uint8_t*)0x7fff001fee01 = t489;
    *(uint64_t*)0x7fff001fee00 = v4966;

    // 0x180e238b9: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5061;

    // 0x180e23919: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5192;

    // 0x180e2395c: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t490;
    *(uint8_t*)0x7fff001fee46 = t491;
    *(uint8_t*)0x7fff001fee45 = t492;
    *(uint8_t*)0x7fff001fee44 = t493;
    *(uint8_t*)0x7fff001fee43 = t494;
    *(uint8_t*)0x7fff001fee42 = t495;
    *(uint8_t*)0x7fff001fee41 = t496;
    *(uint64_t*)0x7fff001fee40 = v5168;

    // 0x180e2395f: mov qword ptr [r11 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t497;
    *(uint8_t*)0x7fff001fee7e = t498;
    *(uint8_t*)0x7fff001fee7d = t499;
    *(uint8_t*)0x7fff001fee7c = t500;
    *(uint8_t*)0x7fff001fee7b = t501;
    *(uint8_t*)0x7fff001fee7a = t502;
    *(uint8_t*)0x7fff001fee79 = t503;
    *(uint64_t*)0x7fff001fee78 = v5275;

    // 0x180e2398a: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t504;
    *(uint8_t*)0x7fff001feebe = t505;
    *(uint8_t*)0x7fff001feebd = t506;
    *(uint8_t*)0x7fff001feebc = t507;
    *(uint8_t*)0x7fff001feebb = t508;
    *(uint8_t*)0x7fff001feeba = t509;
    *(uint8_t*)0x7fff001feeb9 = t510;
    *(uint64_t*)0x7fff001feeb8 = v5371;

    // 0x180e239a6: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t511;
    *(uint8_t*)0x7fff001feec6 = t512;
    *(uint8_t*)0x7fff001feec5 = t513;
    *(uint8_t*)0x7fff001feec4 = t514;
    *(uint8_t*)0x7fff001feec3 = t515;
    *(uint8_t*)0x7fff001feec2 = t516;
    *(uint8_t*)0x7fff001feec1 = t517;
    *(uint64_t*)0x7fff001feec0 = v5408;

    // 0x180e239c9: mov qword ptr [r8 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t518;
    *(uint8_t*)0x7fff001feee6 = t519;
    *(uint8_t*)0x7fff001feee5 = t520;
    *(uint8_t*)0x7fff001feee4 = t521;
    *(uint8_t*)0x7fff001feee3 = t522;
    *(uint8_t*)0x7fff001feee2 = t523;
    *(uint8_t*)0x7fff001feee1 = t524;
    *(uint64_t*)0x7fff001feee0 = v5445;

    // 0x180e239e8: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t525;
    *(uint8_t*)0x7fff001fef0e = t526;
    *(uint8_t*)0x7fff001fef0d = t527;
    *(uint8_t*)0x7fff001fef0c = t528;
    *(uint8_t*)0x7fff001fef0b = t529;
    *(uint8_t*)0x7fff001fef0a = t530;
    *(uint8_t*)0x7fff001fef09 = t531;
    *(uint64_t*)0x7fff001fef08 = v5480;

    // 0x180e239f3: mov qword ptr [r8 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t532;
    *(uint8_t*)0x7fff001fefbe = t533;
    *(uint8_t*)0x7fff001fefbd = t534;
    *(uint8_t*)0x7fff001fefbc = t535;
    *(uint8_t*)0x7fff001fefbb = t536;
    *(uint8_t*)0x7fff001fefba = t537;
    *(uint8_t*)0x7fff001fefb9 = t538;
    *(uint64_t*)0x7fff001fefb8 = v5499;

    // 0x180e23a4c: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x18;
    *(uint8_t*)0x7fff001fefde = 0x44;
    *(uint8_t*)0x7fff001fefdd = 0x36;
    *(uint8_t*)0x7fff001fefdc = 0xa1;
    *(uint8_t*)0x7fff001fefdb = 0x8e;
    *(uint8_t*)0x7fff001fefda = 0x3f;
    *(uint8_t*)0x7fff001fefd9 = 0xea;
    *(uint64_t*)0x7fff001fefd8 = v5592;

    // 0x1811d2f1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t539;
    *(uint8_t*)0x7fff001fee36 = t540;
    *(uint8_t*)0x7fff001fee35 = t541;
    *(uint8_t*)0x7fff001fee34 = t542;
    *(uint8_t*)0x7fff001fee33 = t543;
    *(uint8_t*)0x7fff001fee32 = t544;
    *(uint8_t*)0x7fff001fee31 = t545;
    *(uint64_t*)0x7fff001fee30 = v5747;

    // 0x1811d2f52: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbfaff59c4829a22e;

    // 0x1811d2ff8: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5808;

    // 0x1811d3031: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v5951;

    // 0x1811d3087: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x96e5680d740a68f;

    // 0x1811d308d: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6164;

    // 0x1811d30a1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6183;

    // 0x1811d30ab: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6201;

    // 0x1811d30c5: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x1;
    *(uint8_t*)0x7fff001feb63 = 0x7f;
    *(uint8_t*)0x7fff001feb62 = 0xff;
    *(uint8_t*)0x7fff001feb61 = 0xb6;
    *(uint64_t*)0x7fff001feb60 = v6225;

    // 0x1811d30d0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t546;
    *(uint8_t*)0x7fff001fed96 = t547;
    *(uint8_t*)0x7fff001fed95 = t548;
    *(uint8_t*)0x7fff001fed94 = t549;
    *(uint8_t*)0x7fff001fed93 = t550;
    *(uint8_t*)0x7fff001fed92 = t551;
    *(uint8_t*)0x7fff001fed91 = t552;
    *(uint64_t*)0x7fff001fed90 = v6244;

    // 0x1811d30dc: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t553;
    *(uint8_t*)0x7fff001fecf6 = t554;
    *(uint8_t*)0x7fff001fecf5 = t555;
    *(uint8_t*)0x7fff001fecf4 = t556;
    *(uint8_t*)0x7fff001fecf3 = t557;
    *(uint8_t*)0x7fff001fecf2 = t558;
    *(uint8_t*)0x7fff001fecf1 = t559;
    *(uint64_t*)0x7fff001fecf0 = v6257;

    // 0x1811d30e8: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6270;

    // 0x1811d30f4: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v6283;

    // 0x1811d3100: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t560;
    *(uint8_t*)0x7fff001fed2e = t561;
    *(uint8_t*)0x7fff001fed2d = t562;
    *(uint8_t*)0x7fff001fed2c = t563;
    *(uint8_t*)0x7fff001fed2b = t564;
    *(uint8_t*)0x7fff001fed2a = t565;
    *(uint8_t*)0x7fff001fed29 = t566;
    *(uint64_t*)0x7fff001fed28 = v6296;

    // 0x1811d310c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t567;
    *(uint8_t*)0x7fff001feda6 = t568;
    *(uint8_t*)0x7fff001feda5 = t569;
    *(uint8_t*)0x7fff001feda4 = t570;
    *(uint8_t*)0x7fff001feda3 = t571;
    *(uint8_t*)0x7fff001feda2 = t572;
    *(uint8_t*)0x7fff001feda1 = t573;
    *(uint64_t*)0x7fff001feda0 = v6309;

    // 0x1811d311b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t574;
    *(uint8_t*)0x7fff001fedc6 = t575;
    *(uint8_t*)0x7fff001fedc5 = t576;
    *(uint8_t*)0x7fff001fedc4 = t577;
    *(uint8_t*)0x7fff001fedc3 = t578;
    *(uint8_t*)0x7fff001fedc2 = t579;
    *(uint8_t*)0x7fff001fedc1 = t580;
    *(uint64_t*)0x7fff001fedc0 = v6322;

    // 0x1811d3127: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t581;
    *(uint8_t*)0x7fff001fed16 = t582;
    *(uint8_t*)0x7fff001fed15 = t583;
    *(uint8_t*)0x7fff001fed14 = t584;
    *(uint8_t*)0x7fff001fed13 = t585;
    *(uint8_t*)0x7fff001fed12 = t586;
    *(uint8_t*)0x7fff001fed11 = t587;
    *(uint64_t*)0x7fff001fed10 = v6335;

    // 0x1811d3136: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t588;
    *(uint8_t*)0x7fff001fed1e = t589;
    *(uint8_t*)0x7fff001fed1d = t590;
    *(uint8_t*)0x7fff001fed1c = t591;
    *(uint8_t*)0x7fff001fed1b = t592;
    *(uint8_t*)0x7fff001fed1a = t593;
    *(uint8_t*)0x7fff001fed19 = t594;
    *(uint64_t*)0x7fff001fed18 = v6348;

    // 0x1811d3145: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t595;
    *(uint8_t*)0x7fff001feca6 = t596;
    *(uint8_t*)0x7fff001feca5 = t597;
    *(uint8_t*)0x7fff001feca4 = t598;
    *(uint8_t*)0x7fff001feca3 = t599;
    *(uint8_t*)0x7fff001feca2 = t600;
    *(uint8_t*)0x7fff001feca1 = t601;
    *(uint64_t*)0x7fff001feca0 = v6361;

    // 0x1811d3154: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v6374;

    // 0x1811d316b: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v6389;

    // 0x1811d317a: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v6402;

    // 0x1811d3189: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6415;

    // 0x1811d3198: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6428;

    // 0x1811d31e5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6496;

    // 0x1811d31f6: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v5776;

    // 0x1811d31fd: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v5822;

    // 0x1811d3215: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5806;

    // 0x1811d3219: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint64_t*)0x7fff001feda8 = v5774;

    // 0x1811d3233: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1811d3277: mov eax, edx
    *(bytes<0>*)<sym> = t602;

    // 0x1811d3279: and eax, edi
    *(bytes<0>*)<sym> = t603;

    // 0x1811d327b: lea r8d, [rsi + 0x10]
    *(bytes<0>*)<sym> = t604;

    // 0x1811d327f: and r8d, edi
    *(bytes<0>*)<sym> = t605;

    // 0x1811d3285: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t606;
    *(uint8_t*)0x7fff001fed26 = t607;
    *(uint8_t*)0x7fff001fed25 = t608;
    *(uint8_t*)0x7fff001fed24 = t609;
    *(uint8_t*)0x7fff001fed23 = t610;
    *(uint8_t*)0x7fff001fed22 = t611;
    *(uint8_t*)0x7fff001fed21 = t612;
    *(uint64_t*)0x7fff001fed20 = v6387;

    // 0x1811d3290: mov edx, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x1811d3292: and edx, edi
    *(bytes<0>*)<sym> = t614;

    // 0x1811d3294: cmp r8d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x1811d3297: adc ecx, 0
    *(bytes<0>*)<sym> = t616;

    // 0x1811d32a3: and eax, edi
    *(bytes<0>*)<sym> = t617;

    // 0x1811d32ac: cmp eax, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1811d32b2: movzx eax, cx
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1811d32c9: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t621;
    *(uint8_t*)0x7fff001fedf6 = t622;
    *(uint8_t*)0x7fff001fedf5 = t623;
    *(uint8_t*)0x7fff001fedf4 = t624;
    *(uint8_t*)0x7fff001fedf3 = t625;
    *(uint8_t*)0x7fff001fedf2 = t626;
    *(uint8_t*)0x7fff001fedf1 = t627;
    *(uint64_t*)0x7fff001fedf0 = v6809;

    // 0x1811d32e1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t628;
    *(uint8_t*)0x7fff001fed8e = t629;
    *(uint8_t*)0x7fff001fed8d = t630;
    *(uint8_t*)0x7fff001fed8c = t631;
    *(uint8_t*)0x7fff001fed8b = t632;
    *(uint8_t*)0x7fff001fed8a = t633;
    *(uint8_t*)0x7fff001fed89 = t634;
    *(uint64_t*)0x7fff001fed88 = v6833;

    // 0x1811d32f5: mov dword ptr [rbp - 0x180], ecx
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1811d3312: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1811d3329: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1811d3339: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1811d334f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d335d: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3363: mov dword ptr [rbp - 0x1cc], edi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1811d3374: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6885;

    // 0x1811d3381: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v6907;

    // 0x1811d338e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6856;

    // 0x1811d33b9: mov qword ptr [rbp - 0x2a8], r8
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v7163;

    // 0x1811d33cb: mov qword ptr [rbp - 0x2b8], r12
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x7f;
    *(uint8_t*)0x7fff001feb7c = 0xff;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x1f;
    *(uint8_t*)0x7fff001feb79 = 0xee;
    *(uint64_t*)0x7fff001feb78 = v5737;

    // 0x1811d33e4: mov dword ptr [rbp - 0x1d8], r10d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1811d33eb: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d33f2: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3401: mov dword ptr [rbp - 0x1d4], edi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1811d340a: mov dword ptr [rbp - 0x1d0], edi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1811d3414: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v7305;

    // 0x1811d3471: mov dword ptr [rbp - 0xe8], r10d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1811d3478: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d347f: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d348e: mov dword ptr [rbp - 0xe0], esi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1811d34cb: mov dword ptr [rbp - 0x148], r8d
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1811d34d2: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d34d8: cmp r11b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d34e5: mov dword ptr [rbp - 0x1b4], eax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x1811d3574: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v7674;

    // 0x1811d359d: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v7770;

    // 0x1811d35f3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7953;

    // 0x1811d3605: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7975;

    // 0x1811d3628: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8017;

    // 0x1811d3647: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8069;

    // 0x1811d3659: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v8098;

    // 0x1811d3669: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d366f: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d36a6: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8247;

    // 0x1811d36bc: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d36ca: mov dword ptr [rbp - 0x1ac], r8d
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x1811d36d1: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d36da: mov dword ptr [rbp - 0x1a8], eax
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1811d3727: mov dword ptr [rbp - 0xc8], edi
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1811d372d: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3733: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d373e: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1811d3790: mov dword ptr [rbp - 0xd8], r8d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1811d3797: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d379d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d37a8: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1811d37e1: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v8770;

    // 0x1811d37e8: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d37ef: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d37fe: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v8828;

    // 0x1811d387c: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8990;

    // 0x1811d3883: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d388a: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d389b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9050;

    // 0x1811d38fe: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v9181;

    // 0x1811d3905: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d390c: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3919: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v9239;

    // 0x1811d3960: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v9334;

    // 0x1811d3967: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d396d: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3979: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v9392;

    // 0x1811d39f5: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v9479;

    // 0x1811d3a2b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9594;

    // 0x1811d3a46: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v9632;

    // 0x1811d3a54: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1811d3a72: mov dword ptr [rbp - 0x160], edx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1811d3a7e: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3a8c: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3a92: mov dword ptr [rbp - 0x1b0], esi
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1811d3ac4: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v9852;

    // 0x1811d3adf: mov dword ptr [rbp - 0x1bc], ecx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x1811d3ae5: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3aea: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3af5: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1811d3b58: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3b66: mov dword ptr [rbp - 0x1c4], esi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x1811d3b6c: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3b77: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1811d3bb7: mov dword ptr [rbp - 0x1a4], esi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1811d3bbd: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3bc7: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3bd5: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1811d3c05: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3c13: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10400;

    // 0x1811d3c1a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3c24: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v10434;

    // 0x1811d3c56: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v10496;

    // 0x1811d3c7d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3c91: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3c9b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10618;

    // 0x1811d3cf8: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10744;

    // 0x1811d3cff: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3d05: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3d0f: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v10802;

    // 0x1811d3d56: cmp r12b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3d67: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10923;

    // 0x1811d3d6e: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3d84: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10966;

    // 0x1811d3e33: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v11104;

    // 0x1811d3eea: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11373;

    // 0x1811d3f0e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11428;

    // 0x1811d3f32: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3a745681278371c2;

    // 0x1811d3f3c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v11469;

    // 0x1811d3f4c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x73444fe6ecaad008;

    // 0x1811d3f53: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11501;

    // 0x1811d3f63: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x73444fe6ecaad007;

    // 0x1811d3f6d: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v11531;

    // 0x1811d3f8e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v11568;

    // 0x1811d401c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t635;
    *(uint8_t*)0x7fff001fee0e = t636;
    *(uint8_t*)0x7fff001fee0d = t637;
    *(uint8_t*)0x7fff001fee0c = t638;
    *(uint8_t*)0x7fff001fee0b = t639;
    *(uint8_t*)0x7fff001fee0a = t640;
    *(uint8_t*)0x7fff001fee09 = t641;
    *(uint64_t*)0x7fff001fee08 = v11698;

    // 0x1811d4032: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t642;
    *(uint8_t*)0x7fff001fedb6 = t643;
    *(uint8_t*)0x7fff001fedb5 = t644;
    *(uint8_t*)0x7fff001fedb4 = t645;
    *(uint8_t*)0x7fff001fedb3 = t646;
    *(uint8_t*)0x7fff001fedb2 = t647;
    *(uint8_t*)0x7fff001fedb1 = t648;
    *(uint64_t*)0x7fff001fedb0 = v11734;

    // 0x1811d4036: cmp rdx, rsi
    *(bytes<0>*)<sym> = v11718;

    // 0x1811d4039: adc edi, r11d
    *(bytes<0>*)<sym> = t649;

    // 0x1811d413a: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x1811d4172: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d4191: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d419a: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d41be: mov qword ptr [rbp - 0x290], r10
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0xff;
    *(uint8_t*)0x7fff001feba2 = 0xff;
    *(uint8_t*)0x7fff001feba1 = 0xff;
    *(uint64_t*)0x7fff001feba0 = v12325;

    // 0x1811d41e7: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12372;

    // 0x1811d4203: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v12407;

    // 0x1811d4211: cmp rbx, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t650;

    // 0x1811d4215: adc ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t651;

    // 0x1811d421f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t652;
    *(uint8_t*)0x7fff001fecd6 = t653;
    *(uint8_t*)0x7fff001fecd5 = t654;
    *(uint8_t*)0x7fff001fecd4 = t655;
    *(uint8_t*)0x7fff001fecd3 = t656;
    *(uint8_t*)0x7fff001fecd2 = t657;
    *(uint8_t*)0x7fff001fecd1 = t658;
    *(uint64_t*)0x7fff001fecd0 = v12455;

    // 0x1811d422e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t659;
    *(uint8_t*)0x7fff001fecde = t660;
    *(uint8_t*)0x7fff001fecdd = t661;
    *(uint8_t*)0x7fff001fecdc = t662;
    *(uint8_t*)0x7fff001fecdb = t663;
    *(uint8_t*)0x7fff001fecda = t664;
    *(uint8_t*)0x7fff001fecd9 = t665;
    *(uint64_t*)0x7fff001fecd8 = v12481;

    // 0x1811d424d: imul ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t666;

    // 0x1811d4254: imul ecx, ecx, 0xf70d7b0d
    *(bytes<0>*)<sym> = t667;

    // 0x1811d425a: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x1811d425e: add r8d, 0xfe867d28
    *(bytes<0>*)<sym> = t669;

    // 0x1811d4265: add eax, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x1811d426a: add eax, 0xfe867d28
    *(bytes<0>*)<sym> = t671;

    // 0x1811d4283: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = t672;
    *(uint8_t*)0x7fff001fec26 = t673;
    *(uint8_t*)0x7fff001fec25 = t674;
    *(uint8_t*)0x7fff001fec24 = t675;
    *(uint8_t*)0x7fff001fec23 = t676;
    *(uint8_t*)0x7fff001fec22 = t677;
    *(uint8_t*)0x7fff001fec21 = t678;
    *(uint64_t*)0x7fff001fec20 = v12538;

    // 0x1811d428a: and ebx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x1811d428c: and edx, esi
    *(bytes<0>*)<sym> = t680;

    // 0x1811d428e: and eax, esi
    *(bytes<0>*)<sym> = t680;

    // 0x1811d4297: shr esi, 0x14
    *(bytes<0>*)<sym> = t681;

    // 0x1811d429d: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d42a3: cmp edx, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x1811d42a9: sub esi, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x1811d42ab: shl esi, 0x14
    *(bytes<0>*)<sym> = t684;

    // 0x1811d42ae: or esi, eax
    *(bytes<0>*)<sym> = t685;

    // 0x1811d42b0: mov dword ptr [rbp - 0x150], esi
    *(uint8_t*)0x7fff001fece3 = t686;
    *(uint8_t*)0x7fff001fece2 = t687;
    *(uint8_t*)0x7fff001fece1 = t688;
    *(uint32_t*)0x7fff001fece0 = v12711;

    // 0x1811d43ad: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12973;

    // 0x1811d43cc: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x38;
    *(uint8_t*)0x7fff001fecce = 0xb6;
    *(uint8_t*)0x7fff001feccd = 0x1c;
    *(uint8_t*)0x7fff001feccc = 0xfa;
    *(uint8_t*)0x7fff001feccb = 0x6a;
    *(uint8_t*)0x7fff001fecca = 0x10;
    *(uint8_t*)0x7fff001fecc9 = 0x27;
    *(uint64_t*)0x7fff001fecc8 = v13036;

    // 0x1811d43e4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v13038;

    // 0x1811d43e8: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x95;
    *(uint8_t*)0x7fff001fedb6 = 0xca;
    *(uint8_t*)0x7fff001fedb5 = 0xa2;
    *(uint8_t*)0x7fff001fedb4 = 0x26;
    *(uint8_t*)0x7fff001fedb3 = 0x7d;
    *(uint8_t*)0x7fff001fedb2 = 0xf2;
    *(uint8_t*)0x7fff001fedb1 = 0x91;
    *(uint64_t*)0x7fff001fedb0 = v13073;

    // 0x1811d4456: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t689;
    *(uint8_t*)0x7fff001fed86 = t690;
    *(uint8_t*)0x7fff001fed85 = t691;
    *(uint8_t*)0x7fff001fed84 = t692;
    *(uint8_t*)0x7fff001fed83 = t693;
    *(uint8_t*)0x7fff001fed82 = t694;
    *(uint8_t*)0x7fff001fed81 = t695;
    *(uint64_t*)0x7fff001fed80 = v13223;

    // 0x1811d4476: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3f467ed743b87710;

    // 0x1811d447d: mov byte ptr [rbp - 6], r10b
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1811d448e: mov qword ptr [rbp - 0x208], r15
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v12073;

    // 0x1811d44c1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1a63a0103b603846;

    // 0x1811d44c7: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1811d4506: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x869fa6bea4d9a537;

    // 0x1811d450d: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1811d4581: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13554;

    // 0x1811d45a1: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v13586;

    // 0x1811d45b8: cmp rsi, rcx
    *(bytes<0>*)<sym> = t696;

    // 0x1811d45bf: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v13629;

    // 0x1811d4605: cmp r14, rcx
    *(bytes<0>*)<sym> = t697;

    // 0x1811d460c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13721;

    // 0x1811d4614: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t698;
    *(uint8_t*)0x7fff001fee2d = t698;

    // 0x1811d4653: cmp r13, rcx
    *(bytes<0>*)<sym> = t699;

    // 0x1811d465a: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13815;

    // 0x1811d4664: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t700;
    *(uint8_t*)0x7fff001fee2e = t700;

    // 0x1811d46bf: movzx eax, r8b
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x1811d46c6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13962;

    // 0x1811d46d2: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v13984;

    // 0x1811d4756: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14132;

    // 0x1811d476e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x44500d6dc8a510cd;

    // 0x1811d4775: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1811d47b4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdfb7b5ad3fe8b6c6;

    // 0x1811d47bc: mov dword ptr [rbp - 0x19c], ecx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1811d4809: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe5340e5315d3eee7;

    // 0x1811d4844: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x9c;
    *(uint8_t*)0x7fff001fee06 = 0x58;
    *(uint8_t*)0x7fff001fee05 = 0x80;
    *(uint8_t*)0x7fff001fee04 = 0x3f;
    *(uint8_t*)0x7fff001fee03 = 0x36;
    *(uint8_t*)0x7fff001fee02 = 0x51;
    *(uint8_t*)0x7fff001fee01 = 0xe5;
    *(uint64_t*)0x7fff001fee00 = v14417;

    // 0x1811d488e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t703;
    *(uint8_t*)0x7fff001fee0e = t704;
    *(uint8_t*)0x7fff001fee0d = t705;
    *(uint8_t*)0x7fff001fee0c = t706;
    *(uint8_t*)0x7fff001fee0b = t707;
    *(uint8_t*)0x7fff001fee0a = t708;
    *(uint8_t*)0x7fff001fee09 = t709;
    *(uint64_t*)0x7fff001fee08 = v14525;

    // 0x1811d48ea: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t710;
    *(uint8_t*)0x7fff001fee1e = t711;
    *(uint8_t*)0x7fff001fee1d = t712;
    *(uint8_t*)0x7fff001fee1c = t713;
    *(uint8_t*)0x7fff001fee1b = t714;
    *(uint8_t*)0x7fff001fee1a = t715;
    *(uint8_t*)0x7fff001fee19 = t716;
    *(uint64_t*)0x7fff001fee18 = v14644;

    // 0x1811d4941: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t717;
    *(uint8_t*)0x7fff001fee26 = t718;
    *(uint8_t*)0x7fff001fee25 = t719;
    *(uint8_t*)0x7fff001fee24 = t720;
    *(uint8_t*)0x7fff001fee23 = t721;
    *(uint8_t*)0x7fff001fee22 = t722;
    *(uint8_t*)0x7fff001fee21 = t723;
    *(uint64_t*)0x7fff001fee20 = v14727;

    // 0x1811d49d9: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14780;

    // 0x1811d4a58: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t724;
    *(uint8_t*)0x7fff001fecf6 = t725;
    *(uint8_t*)0x7fff001fecf5 = t726;
    *(uint8_t*)0x7fff001fecf4 = t727;
    *(uint8_t*)0x7fff001fecf3 = t728;
    *(uint8_t*)0x7fff001fecf2 = t729;
    *(uint8_t*)0x7fff001fecf1 = t730;
    *(uint64_t*)0x7fff001fecf0 = v15052;

    // 0x1811d4af2: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15156;

    // 0x1811d4c09: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v15479;

    // 0x1811d4d12: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v15770;

    // 0x1811d4daa: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v16070;

    // 0x1811d4e35: mov r11d, eax
    *(bytes<0>*)<sym> = t731;

    // 0x1811d4e43: movzx eax, r11b
    *(bytes<0>*)<sym> = t732;
    *(bytes<0>*)<sym> = t733;

    // 0x1811d4ea7: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v16317;

    // 0x1811d4eb8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x95;
    *(uint8_t*)0x7fff001fedfe = 0x2b;
    *(uint8_t*)0x7fff001fedfd = 0x54;
    *(uint8_t*)0x7fff001fedfc = 0xac;
    *(uint8_t*)0x7fff001fedfb = 0x97;
    *(uint8_t*)0x7fff001fedfa = 0xc2;
    *(uint8_t*)0x7fff001fedf9 = 0x8f;
    *(uint64_t*)0x7fff001fedf8 = v16398;

    // 0x1811d4ebf: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xd6;
    *(uint8_t*)0x7fff001fed36 = 0x14;
    *(uint8_t*)0x7fff001fed35 = 0x9c;
    *(uint8_t*)0x7fff001fed34 = 0x5a;
    *(uint8_t*)0x7fff001fed33 = 0xa2;
    *(uint8_t*)0x7fff001fed32 = 0x59;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v16417;

    // 0x1811d4f74: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t734;
    *(uint8_t*)0x7fff001fed2e = t735;
    *(uint8_t*)0x7fff001fed2d = t736;
    *(uint8_t*)0x7fff001fed2c = t737;
    *(uint8_t*)0x7fff001fed2b = t738;
    *(uint8_t*)0x7fff001fed2a = t739;
    *(uint8_t*)0x7fff001fed29 = t740;
    *(uint64_t*)0x7fff001fed28 = v16641;

    // 0x1811d4ff6: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t741;
    *(uint8_t*)0x7fff001fed3e = t742;
    *(uint8_t*)0x7fff001fed3d = t743;
    *(uint8_t*)0x7fff001fed3c = t744;
    *(uint8_t*)0x7fff001fed3b = t745;
    *(uint8_t*)0x7fff001fed3a = t746;
    *(uint8_t*)0x7fff001fed39 = t747;
    *(uint64_t*)0x7fff001fed38 = v16801;

    // 0x1811d50ad: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t748;
    *(uint8_t*)0x7fff001fed26 = t749;
    *(uint8_t*)0x7fff001fed25 = t750;
    *(uint8_t*)0x7fff001fed24 = t751;
    *(uint8_t*)0x7fff001fed23 = t752;
    *(uint8_t*)0x7fff001fed22 = t753;
    *(uint8_t*)0x7fff001fed21 = t754;
    *(uint64_t*)0x7fff001fed20 = v17005;

    // 0x1811d50ca: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v16799;

    // 0x1811d50ee: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v17068;

    // 0x1811d510a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t755;
    *(uint8_t*)0x7fff001fed16 = t756;
    *(uint8_t*)0x7fff001fed15 = t757;
    *(uint8_t*)0x7fff001fed14 = t758;
    *(uint8_t*)0x7fff001fed13 = t759;
    *(uint8_t*)0x7fff001fed12 = t760;
    *(uint8_t*)0x7fff001fed11 = t761;
    *(uint64_t*)0x7fff001fed10 = v17104;

    // 0x1811d5174: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t762;
    *(uint8_t*)0x7fff001fed1e = t763;
    *(uint8_t*)0x7fff001fed1d = t764;
    *(uint8_t*)0x7fff001fed1c = t765;
    *(uint8_t*)0x7fff001fed1b = t766;
    *(uint8_t*)0x7fff001fed1a = t767;
    *(uint8_t*)0x7fff001fed19 = t768;
    *(uint64_t*)0x7fff001fed18 = v17250;

    // 0x1811d51b2: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t769;
    *(uint8_t*)0x7fff001feca6 = t770;
    *(uint8_t*)0x7fff001feca5 = t771;
    *(uint8_t*)0x7fff001feca4 = t772;
    *(uint8_t*)0x7fff001feca3 = t773;
    *(uint8_t*)0x7fff001feca2 = t774;
    *(uint8_t*)0x7fff001feca1 = t775;
    *(uint64_t*)0x7fff001feca0 = v17311;

    // 0x1811d51d8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xfb;
    *(uint8_t*)0x7fff001fed0e = 0x6a;
    *(uint8_t*)0x7fff001fed0d = 0x92;
    *(uint8_t*)0x7fff001fed0c = 0x5;
    *(uint8_t*)0x7fff001fed0b = 0x95;
    *(uint8_t*)0x7fff001fed0a = 0xe1;
    *(uint8_t*)0x7fff001fed09 = 0xdc;
    *(uint64_t*)0x7fff001fed08 = v17346;

    // 0x1811d5250: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17452;

    // 0x1811d525a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17471;

    // 0x1811d535e: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1811d545e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18081;

    // 0x1811d5564: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v18395;

    // 0x1811d566f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18707;

    // 0x1811d577a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19016;

    // 0x1811d5884: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19335;

    // 0x1811d5992: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x1811d5a9d: mov dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1811d5bd1: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v20327;

    // 0x1811d5be3: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0xf3;
    *(uint8_t*)0x7fff001fecee = 0x58;
    *(uint8_t*)0x7fff001feced = 0x4b;
    *(uint8_t*)0x7fff001fecec = 0xa2;
    *(uint8_t*)0x7fff001feceb = 0x99;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x83;
    *(uint64_t*)0x7fff001fece8 = v20344;

    // 0x1811d6263: mov byte ptr [r10 + rcx], r9b
    *(uint8_t*)0xffffffff = 0x0;

    // 0x1811d63c9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xf3;
    *(uint8_t*)0x7fff001fedee = 0x58;
    *(uint8_t*)0x7fff001feded = 0x4b;
    *(uint8_t*)0x7fff001fedec = 0xa2;
    *(uint8_t*)0x7fff001fedeb = 0x99;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x83;
    *(uint64_t*)0x7fff001fede8 = v22763;

    // 0x1811d64d8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x7;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v23056;

    // 0x1811d652f: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001feb53 = t686;
    *(uint8_t*)0x7fff001feb52 = t687;
    *(uint8_t*)0x7fff001feb51 = t688;
    *(uint8_t*)0x7fff001feb50 = t776;
    *(uint32_t*)0x7fff001feb50 = v12711;
```
