# Devirtualized pseudocode — chain bdll_1803b43d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b43d5` |
| seed | `0x5069ac53e18b8f6` |
| insns_emulated | `983` |
| expected_insns | `889` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 894 |
| raw mem_writes | 1007 |
| stmts after lifting | 1901 |
| constant-only writes before fold | 1070 |
| constant-only writes after fold  | 1070 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1166e9bd7d7bf7a2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3482 ^ v3480)
    t2 = (v3484 * v3480)
    t3 = (v3495 >> 0x3c)
    t4 = (v3504 >> 0x20)
    t5 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
    t6 = (v3513 ^ v3491)
    t7 = (v3529 ^ v3527)
    t8 = (v3531 * v3527)
    t9 = (v3542 >> 0x3c)
   t10 = (v3551 >> 0x20)
   t11 = (v3553 >> (zext<64>(extract<7:0>(v3544)) & 0x3f))
   t12 = (v3520 * v3480)
   t13 = (v3560 ^ v3538)
   t14 = (v3571 * v3527)
   t15 = (v3567 ^ v3578)
   t16 = (v3591 ^ v3589)
   t17 = (v3593 * v3589)
   t18 = (v3604 >> 0x3c)
   t19 = (v3613 >> 0x20)
   t20 = (v3615 >> (zext<64>(extract<7:0>(v3606)) & 0x3f))
   t21 = (v3629 ^ v3582)
   t22 = (v3622 ^ v3600)
   t23 = (v3638 * v3589)
   t24 = (v3645 ^ v3578)
   t25 = (v3656 ^ v3649)
   t26 = (v3658 | v3631)
   t27 = (v3674 ^ v3672)
   t28 = (v3676 * v3672)
   t29 = (v3687 >> 0x3c)
   t30 = (v3696 >> 0x20)
   t31 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
   t32 = (v3705 ^ v3683)
   t33 = (v3712 * v3672)
   t34 = (v3719 ^ v3578)
   t35 = (v3730 ^ v3723)
   t36 = (v3732 | v3665)
   t37 = concat(0x0, ((v3751 == 0) ? 0x1 : 0x0))
   t38 = (v3766 * v3785)
   t39 = (v3798 + v3802)
   t40 = (v3825 ^ v3823)
   t41 = (v3829 * v3823)
   t42 = (v3840 >> 0x3c)
   t43 = (v3849 >> 0x20)
   t44 = (v3851 >> (zext<64>(extract<7:0>(v3842)) & 0x3f))
   t45 = (v3867 ^ v3865)
   t46 = (v3869 * v3865)
   t47 = (v3880 >> 0x3c)
   t48 = (v3889 >> 0x20)
   t49 = (v3891 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
   t50 = (v3858 ^ v3836)
   t51 = (v3905 * v3823)
   t52 = (v3898 ^ v3876)
   t53 = (v3916 * v3865)
   t54 = (v3923 ^ v3912)
   t55 = (v3934 ^ v3927)
   t56 = (v3945 ^ v3943)
   t57 = (v3947 * v3943)
   t58 = (v3958 >> 0x3c)
   t59 = (v3967 >> 0x20)
   t60 = (v3969 >> (zext<64>(extract<7:0>(v3960)) & 0x3f))
   t61 = (v3976 ^ v3954)
   t62 = (v3983 * v3943)
   t63 = (v3990 ^ v3912)
   t64 = (v4001 ^ v3994)
   t65 = zext<?>(v4010)
   t66 = (v4039 * v4011)
   t67 = (v4003 | v3936)
   t68 = concat(0x339d176d126234, ((v4056 == 1) ? 0x1 : 0x0))
   t69 = (v4062 ^ v4060)
   t70 = (v4075 * v4060)
   t71 = (v4086 >> 0x3c)
   t72 = (v4095 >> 0x20)
   t73 = (v4097 >> (zext<64>(extract<7:0>(v4088)) & 0x3f))
   t74 = (v4104 ^ v4082)
   t75 = (v4111 * v4060)
   t76 = concat(0x0, (0x1 & ((v4056 == 1) ? 0x1 : 0x0)))
   t77 = (v4118 ^ v3912)
   t78 = concat(0x0, ((v4144 == 1) ? 0x1 : 0x0))
   t79 = (v3827 ^ v4277)
   t80 = (v4279 * v4277)
   t81 = (v4290 >> 0x3c)
   t82 = (v4299 >> 0x20)
   t83 = (v4301 >> (zext<64>(extract<7:0>(v4292)) & 0x3f))
   t84 = zext<?>(v4316)
   t85 = zext<?>(v4319)
   t86 = (v4308 ^ v4286)
   t87 = (v4338 * v4277)
   t88 = (v4345 ^ v3912)
   t89 = (v4375 - v4367)
   t90 = (v4385 + v4377)
   t91 = (v4387 * v4320)
   t92 = (v4395 + v4367)
   t93 = (v4640 - v4399)
   t94 = (v4842 - v4399)
   t95 = (v4849 - v4650)
   t96 = (v4867 ^ v4865)
   t97 = (v4869 * v4865)
   t98 = (v4880 >> 0x3c)
   t99 = (v4889 >> 0x20)
  t100 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
  t101 = (v4905 + v4857)
  t102 = (v4898 ^ v4876)
  t103 = (v4915 * v4865)
  t104 = (v4928 ^ v4926)
  t105 = (v4930 * v4926)
  t106 = (v4941 >> 0x3c)
  t107 = (v4950 >> 0x20)
  t108 = (v4952 >> (zext<64>(extract<7:0>(v4943)) & 0x3f))
  t109 = (v4959 ^ v4937)
  t110 = (v4966 * v4926)
  t111 = (v4973 ^ v4922)
  t112 = (v4986 ^ v4984)
  t113 = (v4988 * v4984)
  t114 = (v4999 >> 0x3c)
  t115 = (v5008 >> 0x20)
  t116 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
  t117 = (v5024 ^ v4977)
  t118 = (v5017 ^ v4995)
  t119 = (v5033 * v4984)
  t120 = (v5040 ^ v4922)
  t121 = (v3476 ^ v5051)
  t122 = (v5053 * v5051)
  t123 = (v5064 >> 0x3c)
  t124 = (v5073 >> 0x20)
  t125 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
  t126 = (v5089 ^ v5044)
  t127 = (v5091 | v5026)
  t128 = (v5082 ^ v5060)
  t129 = (v5105 * v5051)
  t130 = (v5112 ^ v4922)
  t131 = (v5123 ^ v5116)
  t132 = (v5125 | v5098)
  t133 = concat(0x0, ((v5148 == 0) ? 0x1 : 0x0))
  t134 = (v5348 + v4399)
  t135 = (v5358 - v5350)
  t136 = (v5557 - v4399)
  t137 = (v5559 - v4650)
  t138 = (v5591 + v5583)
  t139 = (v5350 + v4148)
  t140 = (v5617 + v5609)
  t141 = (v5674 ^ v3785)
  t142 = (v5691 * v5693)
  t143 = (v5699 * v5695)
  t144 = (v5701 + v5693)
  t145 = (v5682 - v5693)
  t146 = (v5721 * v5695)
  t147 = (v5713 + v5723)
  t148 = (v5705 + v5744)
  t149 = (v5723 - v5744)
  t150 = (v5798 * v5800)
  t151 = (v5806 * v5802)
  t152 = (v5808 + v5800)
  t153 = -(v5800)
  t154 = (v5830 * v5802)
  t155 = (v5822 + v5832)
  t156 = (v5812 + v5844)
  t157 = (v5832 - v5844)
  t158 = (v5876 * v5880)
  t159 = (v5886 * v5882)
  t160 = (v5888 + v5880)
  t161 = -(v5880)
  t162 = (v5908 * v5882)
  t163 = (v5900 + v5910)
  t164 = (v5892 + v5922)
  t165 = (v5910 - v5922)
  t166 = (v5954 - v5956)
  t167 = (v5975 | v5878)
  t168 = (v5977 | v5966)
  t169 = (v5984 * v5958)
  t170 = (v5991 + v5956)
  t171 = (v6003 * v6005)
  t172 = (v6015 ^ v6011)
  t173 = (v6017 * v6011)
  t174 = (v6028 >> 0x3c)
  t175 = (v6037 >> 0x20)
  t176 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
  t177 = (v6053 + v6007)
  t178 = (v6065 ^ v6063)
  t179 = (v6067 * v6063)
  t180 = (v6078 >> 0x3c)
  t181 = (v6087 >> 0x20)
  t182 = (v6089 >> (zext<64>(extract<7:0>(v6080)) & 0x3f))
  t183 = (v6046 ^ v6024)
  t184 = (v6103 * v6110)
  t185 = (v6096 ^ v6074)
  t186 = (v6116 * v6063)
  t187 = (v6123 ^ v6112)
  t188 = (v6134 ^ v6127)
  t189 = (v6145 * v6143)
  t190 = (v6151 * v6136)
  t191 = (v6055 * v5973)
  t192 = (v6147 - v6162)
  t193 = (v6166 + v6158)
  t194 = (v6182 + v6174)
  t195 = (v6184 * v6192)
  t196 = (v6194 + v6162)
  t197 = (v6206 + v6198)
  t198 = -(v6198)
  t199 = (v6224 + v6208)
  t200 = (v6613 * v6615)
  t201 = (v6615 * v6621)
  t202 = (v6627 + v6623)
  t203 = (v6629 * v6192)
  t204 = (v6623 - v6637)
  t205 = (v6649 + v6641)
  t206 = (v6641 - v6659)
  t207 = (v6671 + v6663)
  t208 = (v6685 * v6192)
  t209 = (v6687 + v6693)
  t210 = (v6703 + v6695)
  t211 = (v6727 + v6719)
  t212 = (v6695 + v5539)
  t213 = (v6824 + v6816)
  t214 = (v6834 * v6691)
  t215 = (v6848 + v6840)
  t216 = (v6883 + v4349)
  t217 = (v6891 * v6691)
  t218 = (v6903 + v6899)
  t219 = (v6953 + v6945)
  t220 = (v6617 + v2805)
  t221 = (v6967 + v6637)
  t222 = (v6975 + v6659)
  t223 = (v7015 + v7007)
  t224 = (v7017 + v5644)
  t225 = (v7181 * v7179)
  t226 = (v7187 >> 0x20)
  t227 = (v7196 >> 0x3c)
  t228 = (v7189 >> (zext<64>(extract<7:0>(v7198)) & 0x3f))
  t229 = (v7205 ^ v7183)
  t230 = (v7212 * v7179)
  t231 = (v7219 ^ v7067)
  t232 = (v7230 * v7223)
  t233 = (v7236 ^ v7232)
  t234 = (v7245 * v7223)
  t235 = (v7251 ^ v7247)
  t236 = (v7260 * v7223)
  t237 = (v7266 ^ v7262)
  t238 = (v7285 * v7177)
  t239 = extract<127:64>((zext<?>(v7285) * zext<?>(v7177)))
  t240 = extract<63:0>(bvudiv(concat(v7288, v7287), zext<?>(v7175)))
  t241 = extract<63:0>(bvurem(concat(v7288, v7287), zext<?>(v7175)))
  t242 = extract<63:56>(v2059)
  t243 = extract<55:48>(v2059)
  t244 = extract<47:40>(v2059)
  t245 = extract<39:32>(v2059)
  t246 = extract<31:24>(v2059)
  t247 = extract<23:16>(v2059)
  t248 = extract<15:8>(v2059)
  t249 = extract<63:56>(v2050)
  t250 = extract<55:48>(v2050)
  t251 = extract<47:40>(v2050)
  t252 = extract<39:32>(v2050)
  t253 = extract<31:24>(v2050)
  t254 = extract<23:16>(v2050)
  t255 = extract<15:8>(v2050)
  t256 = extract<63:56>(v2056)
  t257 = extract<55:48>(v2056)
  t258 = extract<47:40>(v2056)
  t259 = extract<39:32>(v2056)
  t260 = extract<31:24>(v2056)
  t261 = extract<23:16>(v2056)
  t262 = extract<15:8>(v2056)
  t263 = extract<63:56>(v2048)
  t264 = extract<55:48>(v2048)
  t265 = extract<47:40>(v2048)
  t266 = extract<39:32>(v2048)
  t267 = extract<31:24>(v2048)
  t268 = extract<23:16>(v2048)
  t269 = extract<15:8>(v2048)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2055)
  t278 = extract<55:48>(v2055)
  t279 = extract<47:40>(v2055)
  t280 = extract<39:32>(v2055)
  t281 = extract<31:24>(v2055)
  t282 = extract<23:16>(v2055)
  t283 = extract<15:8>(v2055)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2247)
  t299 = extract<55:48>(v2247)
  t300 = extract<47:40>(v2247)
  t301 = extract<39:32>(v2247)
  t302 = extract<31:24>(v2247)
  t303 = extract<23:16>(v2247)
  t304 = extract<15:8>(v2247)
  t305 = extract<63:56>(v2058)
  t306 = extract<55:48>(v2058)
  t307 = extract<47:40>(v2058)
  t308 = extract<39:32>(v2058)
  t309 = extract<31:24>(v2058)
  t310 = extract<23:16>(v2058)
  t311 = extract<15:8>(v2058)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2057)
  t320 = extract<55:48>(v2057)
  t321 = extract<47:40>(v2057)
  t322 = extract<39:32>(v2057)
  t323 = extract<31:24>(v2057)
  t324 = extract<23:16>(v2057)
  t325 = extract<15:8>(v2057)
  t326 = extract<63:56>(v3785)
  t327 = extract<55:48>(v3785)
  t328 = extract<47:40>(v3785)
  t329 = extract<39:32>(v3785)
  t330 = extract<31:24>(v3785)
  t331 = extract<23:16>(v3785)
  t332 = extract<15:8>(v3785)
  t333 = extract<63:56>(v3802)
  t334 = extract<55:48>(v3802)
  t335 = extract<47:40>(v3802)
  t336 = extract<39:32>(v3802)
  t337 = extract<31:24>(v3802)
  t338 = extract<23:16>(v3802)
  t339 = extract<15:8>(v3802)
  t340 = (extract<31:0>(v3753) & 0x1)
  t341 = extract<63:56>(v4011)
  t342 = extract<55:48>(v4011)
  t343 = extract<47:40>(v4011)
  t344 = extract<39:32>(v4011)
  t345 = extract<31:24>(v4010)
  t346 = extract<23:16>(v4010)
  t347 = extract<15:8>(v4010)
  t348 = extract<63:56>(v3827)
  t349 = extract<55:48>(v3827)
  t350 = extract<47:40>(v3827)
  t351 = extract<39:32>(v3827)
  t352 = extract<31:24>(v3827)
  t353 = extract<23:16>(v3827)
  t354 = extract<15:8>(v3827)
  t355 = (v4129 - v4136)
  t356 = extract<63:56>(v4161)
  t357 = extract<55:48>(v4161)
  t358 = extract<47:40>(v4161)
  t359 = extract<39:32>(v4161)
  t360 = extract<31:24>(v4161)
  t361 = extract<23:16>(v4161)
  t362 = extract<15:8>(v4161)
  t363 = extract<63:56>(v4174)
  t364 = extract<55:48>(v4174)
  t365 = extract<47:40>(v4174)
  t366 = extract<39:32>(v4174)
  t367 = extract<31:24>(v4174)
  t368 = extract<23:16>(v4174)
  t369 = extract<15:8>(v4174)
  t370 = extract<63:56>(v4187)
  t371 = extract<55:48>(v4187)
  t372 = extract<47:40>(v4187)
  t373 = extract<39:32>(v4187)
  t374 = extract<31:24>(v4187)
  t375 = extract<23:16>(v4187)
  t376 = extract<15:8>(v4187)
  t377 = extract<63:56>(v4200)
  t378 = extract<55:48>(v4200)
  t379 = extract<47:40>(v4200)
  t380 = extract<39:32>(v4200)
  t381 = extract<31:24>(v4200)
  t382 = extract<23:16>(v4200)
  t383 = extract<15:8>(v4200)
  t384 = extract<63:56>(v4213)
  t385 = extract<55:48>(v4213)
  t386 = extract<47:40>(v4213)
  t387 = extract<39:32>(v4213)
  t388 = extract<31:24>(v4213)
  t389 = extract<23:16>(v4213)
  t390 = extract<15:8>(v4213)
  t391 = (0x1 & ((v4056 == 1) ? 0x1 : 0x0))
  t392 = zext<?>(v4315)
  t393 = (extract<31:0>(v4275) & v4316)
  t394 = extract<63:56>(v4320)
  t395 = extract<55:48>(v4320)
  t396 = extract<47:40>(v4320)
  t397 = extract<39:32>(v4320)
  t398 = extract<31:24>(v4319)
  t399 = extract<23:16>(v4319)
  t400 = extract<15:8>(v4319)
  t401 = extract<63:56>(v4349)
  t402 = extract<55:48>(v4349)
  t403 = extract<47:40>(v4349)
  t404 = extract<39:32>(v4349)
  t405 = extract<31:24>(v4349)
  t406 = extract<23:16>(v4349)
  t407 = extract<15:8>(v4349)
  t408 = extract<63:56>(v5644)
  t409 = extract<55:48>(v5644)
  t410 = extract<47:40>(v5644)
  t411 = extract<39:32>(v5644)
  t412 = extract<31:24>(v5644)
  t413 = extract<23:16>(v5644)
  t414 = extract<15:8>(v5644)
  t415 = extract<63:56>(v6484)
  t416 = extract<55:48>(v6484)
  t417 = extract<47:40>(v6484)
  t418 = extract<39:32>(v6484)
  t419 = extract<31:24>(v6484)
  t420 = extract<23:16>(v6484)
  t421 = extract<15:8>(v6484)
  t422 = extract<63:56>(v5788)
  t423 = extract<55:48>(v5788)
  t424 = extract<47:40>(v5788)
  t425 = extract<39:32>(v5788)
  t426 = extract<31:24>(v5788)
  t427 = extract<23:16>(v5788)
  t428 = extract<15:8>(v5788)
  t429 = extract<63:56>(v5868)
  t430 = extract<55:48>(v5868)
  t431 = extract<47:40>(v5868)
  t432 = extract<39:32>(v5868)
  t433 = extract<31:24>(v5868)
  t434 = extract<23:16>(v5868)
  t435 = extract<15:8>(v5868)
  t436 = extract<63:56>(v5946)
  t437 = extract<55:48>(v5946)
  t438 = extract<47:40>(v5946)
  t439 = extract<39:32>(v5946)
  t440 = extract<31:24>(v5946)
  t441 = extract<23:16>(v5946)
  t442 = extract<15:8>(v5946)
  t443 = extract<63:56>(v5995)
  t444 = extract<55:48>(v5995)
  t445 = extract<47:40>(v5995)
  t446 = extract<39:32>(v5995)
  t447 = extract<31:24>(v5995)
  t448 = extract<23:16>(v5995)
  t449 = extract<15:8>(v5995)
  t450 = extract<63:56>(v6228)
  t451 = extract<55:48>(v6228)
  t452 = extract<47:40>(v6228)
  t453 = extract<39:32>(v6228)
  t454 = extract<31:24>(v6228)
  t455 = extract<23:16>(v6228)
  t456 = extract<15:8>(v6228)
  t457 = extract<63:56>(v6862)
  t458 = extract<55:48>(v6862)
  t459 = extract<47:40>(v6862)
  t460 = extract<39:32>(v6862)
  t461 = extract<31:24>(v6862)
  t462 = extract<23:16>(v6862)
  t463 = extract<15:8>(v6862)
  t464 = extract<63:56>(v6905)
  t465 = extract<55:48>(v6905)
  t466 = extract<47:40>(v6905)
  t467 = extract<39:32>(v6905)
  t468 = extract<31:24>(v6905)
  t469 = extract<23:16>(v6905)
  t470 = extract<15:8>(v6905)
  t471 = extract<63:56>(v7061)
  t472 = extract<55:48>(v7061)
  t473 = extract<47:40>(v7061)
  t474 = extract<39:32>(v7061)
  t475 = extract<31:24>(v7061)
  t476 = extract<23:16>(v7061)
  t477 = extract<15:8>(v7061)
  t478 = extract<63:56>(v7095)
  t479 = extract<55:48>(v7095)
  t480 = extract<47:40>(v7095)
  t481 = extract<39:32>(v7095)
  t482 = extract<31:24>(v7095)
  t483 = extract<23:16>(v7095)
  t484 = extract<15:8>(v7095)
  t485 = (v7253 & v7238)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18144f4bf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806c240e: mov rbp, rsp
    rbp = v2783;

    // 0x1806c2418: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1806c242c: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1806c248f: mov rsi, rcx
    rsi = v2910;

    // 0x1806c24a9: add r9, rdi
    r9 = v2942;

    // 0x1806c24bd: mov rsi, rcx
    rsi = v2910;

    // 0x1806c24d7: add r9, rdi
    r9 = v3002;

    // 0x1806c24fe: add rdi, rsi
    rdi = v3049;

    // 0x1806c250f: mov rdi, r15
    rdi = v2818;

    // 0x1806c2519: mov rcx, rdi
    rcx = v3087;

    // 0x1806c2520: mov rax, rdi
    rax = v3087;

    // 0x1806c2534: mov r10, r15
    r10 = v2818;

    // 0x1806c253e: mov rcx, r10
    rcx = v3127;

    // 0x1806c2545: mov r11, r10
    r11 = v3127;

    // 0x1806c2577: mov r8, r15
    r8 = v2818;

    // 0x1806c2581: mov rcx, r8
    rcx = v3206;

    // 0x1806c2588: mov r10, r8
    r10 = v3206;

    // 0x1806c25b3: mov r10, r15
    r10 = v2818;

    // 0x1806c25c1: mov rcx, r10
    rcx = v3284;

    // 0x1806c25c8: mov r11, r10
    r11 = v3284;

    // 0x1806c25fd: mov r10, r15
    r10 = v2818;

    // 0x1806c2607: mov rcx, r10
    rcx = v3367;

    // 0x1806c260e: mov r11, r10
    r11 = v3367;

    // 0x1806c264b: mov r13, r14
    r13 = v2820;

    // 0x1806c2652: mov rsi, r12
    rsi = v2673;

    // 0x1806c2655: mov r12, qword ptr [r12 + 8]
    r12 = v2059;

    // 0x1806c2667: mov r8, r12
    r8 = v3476;

    // 0x1806c266a: xor r8, r11
    r8 = t1;

    // 0x1806c266d: imul r8, r11
    r8 = t2;

    // 0x1806c2671: mov rcx, r8
    rcx = v3491;

    // 0x1806c2674: shr rcx, 0x3c
    rcx = t3;

    // 0x1806c2678: mov r10, r8
    r10 = v3491;

    // 0x1806c267b: shr r10, 0x20
    r10 = t4;

    // 0x1806c267f: shr r10, cl
    r10 = t5;

    // 0x1806c2682: xor r10, r8
    r10 = t6;

    // 0x1806c268f: mov r15, r12
    r15 = v3476;

    // 0x1806c2692: xor r15, r14
    r15 = t7;

    // 0x1806c2695: imul r15, r14
    r15 = t8;

    // 0x1806c2699: mov rcx, r15
    rcx = v3538;

    // 0x1806c269c: shr rcx, 0x3c
    rcx = t9;

    // 0x1806c26a0: mov r8, r15
    r8 = v3538;

    // 0x1806c26a3: shr r8, 0x20
    r8 = t10;

    // 0x1806c26a7: shr r8, cl
    r8 = t11;

    // 0x1806c26aa: imul r10, r11
    r10 = t12;

    // 0x1806c26ae: xor r8, r15
    r8 = t13;

    // 0x1806c26b1: imul r8, r14
    r8 = t14;

    // 0x1806c26b5: xor r10, r8
    r10 = t15;

    // 0x1806c26c2: mov r14, r12
    r14 = v3476;

    // 0x1806c26c5: xor r14, r11
    r14 = t16;

    // 0x1806c26c8: imul r14, r11
    r14 = t17;

    // 0x1806c26cc: mov rcx, r14
    rcx = v3600;

    // 0x1806c26cf: shr rcx, 0x3c
    rcx = t18;

    // 0x1806c26d3: mov r15, r14
    r15 = v3600;

    // 0x1806c26d6: shr r15, 0x20
    r15 = t19;

    // 0x1806c26da: shr r15, cl
    r15 = t20;

    // 0x1806c26e7: xor rcx, r10
    rcx = t21;

    // 0x1806c26ea: xor r15, r14
    r15 = t22;

    // 0x1806c26ed: imul r15, r11
    r15 = t23;

    // 0x1806c26f1: xor r15, r8
    r15 = t24;

    // 0x1806c26fe: xor r10, r15
    r10 = t25;

    // 0x1806c2701: or r10, rcx
    r10 = t26;

    // 0x1806c270e: mov r14, r12
    r14 = v3476;

    // 0x1806c2711: xor r14, r11
    r14 = t27;

    // 0x1806c2714: imul r14, r11
    r14 = t28;

    // 0x1806c2718: mov rcx, r14
    rcx = v3683;

    // 0x1806c271b: shr rcx, 0x3c
    rcx = t29;

    // 0x1806c271f: mov r15, r14
    r15 = v3683;

    // 0x1806c2722: shr r15, 0x20
    r15 = t30;

    // 0x1806c2726: shr r15, cl
    r15 = t31;

    // 0x1806c2729: xor r15, r14
    r15 = t32;

    // 0x1806c272c: imul r15, r11
    r15 = t33;

    // 0x1806c2730: xor r15, r8
    r15 = t34;

    // 0x1806c273d: xor rcx, r15
    rcx = t35;

    // 0x1806c2742: or rcx, r10
    rcx = t36;

    // 0x1806c2745: setne dl
    rdx = t37;

    // 0x1806c2766: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x1806c2771: imul r8, rax
    r8 = t38;

    // 0x1806c2775: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2247;

    // 0x1806c2783: add r8, rcx
    r8 = t39;

    // 0x1806c2790: mov r10, r8
    r10 = v3815;

    // 0x1806c2793: mov rsi, r8
    rsi = v3815;

    // 0x1806c2796: xor r10, r11
    r10 = t40;

    // 0x1806c2799: imul r10, r11
    r10 = t41;

    // 0x1806c279d: mov rcx, r10
    rcx = v3836;

    // 0x1806c27a0: shr rcx, 0x3c
    rcx = t42;

    // 0x1806c27a4: mov r8, r10
    r8 = v3836;

    // 0x1806c27a7: shr r8, 0x20
    r8 = t43;

    // 0x1806c27ab: shr r8, cl
    r8 = t44;

    // 0x1806c27b8: mov r15, rsi
    r15 = v3827;

    // 0x1806c27bb: xor r15, r14
    r15 = t45;

    // 0x1806c27be: imul r15, r14
    r15 = t46;

    // 0x1806c27c2: mov rcx, r15
    rcx = v3876;

    // 0x1806c27c5: shr rcx, 0x3c
    rcx = t47;

    // 0x1806c27c9: mov r13, r15
    r13 = v3876;

    // 0x1806c27cc: shr r13, 0x20
    r13 = t48;

    // 0x1806c27d0: shr r13, cl
    r13 = t49;

    // 0x1806c27d3: xor r8, r10
    r8 = t50;

    // 0x1806c27d6: imul r8, r11
    r8 = t51;

    // 0x1806c27da: xor r13, r15
    r13 = t52;

    // 0x1806c27dd: imul r13, r14
    r13 = t53;

    // 0x1806c27e1: xor r13, r8
    r13 = t54;

    // 0x1806c27ee: xor r11, r13
    r11 = t55;

    // 0x1806c27fb: mov r14, rsi
    r14 = v3827;

    // 0x1806c27fe: xor r14, r10
    r14 = t56;

    // 0x1806c2801: imul r14, r10
    r14 = t57;

    // 0x1806c2805: mov rcx, r14
    rcx = v3954;

    // 0x1806c2808: shr rcx, 0x3c
    rcx = t58;

    // 0x1806c280c: mov r15, r14
    r15 = v3954;

    // 0x1806c280f: shr r15, 0x20
    r15 = t59;

    // 0x1806c2813: shr r15, cl
    r15 = t60;

    // 0x1806c2816: xor r15, r14
    r15 = t61;

    // 0x1806c2819: imul r15, r10
    r15 = t62;

    // 0x1806c281d: xor r15, r8
    r15 = t63;

    // 0x1806c282a: xor rcx, r15
    rcx = t64;

    // 0x1806c282d: and edx, ebx
    rdx = t65;

    // 0x1806c283d: sub r14, rdi
    r14 = v4029;

    // 0x1806c2847: imul r14, rdx
    r14 = t66;

    // 0x1806c284b: or rcx, r11
    rcx = t67;

    // 0x1806c284e: sete r10b
    r10 = t68;

    // 0x1806c285c: mov r15, rsi
    r15 = v3827;

    // 0x1806c2866: xor r15, r11
    r15 = t69;

    // 0x1806c2869: imul r15, r11
    r15 = t70;

    // 0x1806c286d: mov rcx, r15
    rcx = v4082;

    // 0x1806c2870: shr rcx, 0x3c
    rcx = t71;

    // 0x1806c2874: mov r13, r15
    r13 = v4082;

    // 0x1806c2877: shr r13, 0x20
    r13 = t72;

    // 0x1806c287b: shr r13, cl
    r13 = t73;

    // 0x1806c287e: xor r13, r15
    r13 = t74;

    // 0x1806c2881: imul r13, r11
    r13 = t75;

    // 0x1806c2885: and bl, r10b
    rbx = t76;

    // 0x1806c2888: xor r13, r8
    r13 = t77;

    // 0x1806c2898: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3474;

    // 0x1806c289c: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1806c28a3: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1806c28ab: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x1806c28b6: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x1806c28c4: mov rax, qword ptr [rcx + 0xa0]
    rax = v2055;

    // 0x1806c28d2: mov rax, qword ptr [rcx + 0x120]
    rax = v2058;

    // 0x1806c28e0: mov rax, qword ptr [rcx + 0x170]
    rax = v2411;

    // 0x1806c28ee: mov rax, qword ptr [rcx + 0x198]
    rax = v2729;

    // 0x1806c2906: mov rax, qword ptr [rbp - 0x28]
    rax = v2950;

    // 0x1806c2925: sete dl
    rdx = t78;

    // 0x1806c2932: xor rsi, r9
    rsi = t79;

    // 0x1806c2935: imul rsi, r9
    rsi = t80;

    // 0x1806c2939: mov rcx, rsi
    rcx = v4286;

    // 0x1806c293c: shr rcx, 0x3c
    rcx = t81;

    // 0x1806c2940: mov rax, rsi
    rax = v4286;

    // 0x1806c2943: shr rax, 0x20
    rax = t82;

    // 0x1806c2947: shr rax, cl
    rax = t83;

    // 0x1806c294a: movzx ecx, bl
    rcx = t84;

    // 0x1806c294d: and edx, ecx
    rdx = t85;

    // 0x1806c2953: xor rax, rsi
    rax = t86;

    // 0x1806c2956: imul rax, r9
    rax = t87;

    // 0x1806c295a: xor rax, r8
    rax = t88;

    // 0x1806c2964: add r14, rdi
    r14 = v4047;

    // 0x1806c2967: mov rcx, rax
    rcx = v4349;

    // 0x1806c296a: sub rcx, r14
    rcx = t89;

    // 0x1806c2977: add r15, rcx
    r15 = t90;

    // 0x1806c297a: imul r15, rdx
    r15 = t91;

    // 0x1806c297e: add r15, r14
    r15 = t92;

    // 0x1806c298b: mov rax, r11
    rax = v4271;

    // 0x1806c298e: mov r8, r11
    r8 = v4271;

    // 0x1806c2991: xor r8, rdi
    r8 = v4407;

    // 0x1806c2998: mov rcx, r8
    rcx = v4420;

    // 0x1806c299f: mov rsi, r8
    rsi = v4420;

    // 0x1806c29b3: xor r11, r10
    r11 = v4449;

    // 0x1806c29ba: mov rcx, r11
    rcx = v4458;

    // 0x1806c29c1: mov rbx, r11
    rbx = v4458;

    // 0x1806c29e9: mov rbx, rcx
    rbx = v4518;

    // 0x1806c29fd: mov r8, rax
    r8 = v4409;

    // 0x1806c2a00: mov rdx, rax
    rdx = v4409;

    // 0x1806c2a03: xor r8, rdi
    r8 = v4538;

    // 0x1806c2a0a: mov rcx, r8
    rcx = v4551;

    // 0x1806c2a11: mov r10, r8
    r10 = v4551;

    // 0x1806c2a39: mov rax, qword ptr [rbp - 0x40]
    rax = v2820;

    // 0x1806c2a52: sub r11, r15
    r11 = t93;

    // 0x1806c2a55: imul r11, rax
    r11 = v4642;

    // 0x1806c2a59: mov rcx, rbx
    rcx = v4525;

    // 0x1806c2a6c: mov r8, rdx
    r8 = v4542;

    // 0x1806c2a6f: mov r14, rdx
    r14 = v4542;

    // 0x1806c2a79: xor r8, rdi
    r8 = v4665;

    // 0x1806c2a80: mov rcx, r8
    rcx = v4689;

    // 0x1806c2a87: mov r10, r8
    r10 = v4689;

    // 0x1806c2ac1: mov r13, rax
    r13 = v4771;

    // 0x1806c2ad2: mov rdi, r14
    rdi = v4669;

    // 0x1806c2ad5: xor rdi, rdx
    rdi = v4791;

    // 0x1806c2adc: mov rcx, rdi
    rcx = v4802;

    // 0x1806c2ae3: mov r8, rdi
    r8 = v4802;

    // 0x1806c2af7: sub r8, r15
    r8 = t94;

    // 0x1806c2afa: sub r8, r11
    r8 = t95;

    // 0x1806c2b07: mov r10, r12
    r10 = v3476;

    // 0x1806c2b0a: xor r10, rsi
    r10 = t96;

    // 0x1806c2b0d: imul r10, rsi
    r10 = t97;

    // 0x1806c2b11: mov rcx, r10
    rcx = v4876;

    // 0x1806c2b14: shr rcx, 0x3c
    rcx = t98;

    // 0x1806c2b18: mov rdx, r10
    rdx = v4876;

    // 0x1806c2b1b: shr rdx, 0x20
    rdx = t99;

    // 0x1806c2b1f: shr rdx, cl
    rdx = t100;

    // 0x1806c2b2c: add r9, r8
    r9 = t101;

    // 0x1806c2b2f: xor rdx, r10
    rdx = t102;

    // 0x1806c2b32: imul rdx, rsi
    rdx = t103;

    // 0x1806c2b40: mov r10, r12
    r10 = v3476;

    // 0x1806c2b43: xor r10, rsi
    r10 = t104;

    // 0x1806c2b46: imul r10, rsi
    r10 = t105;

    // 0x1806c2b4a: mov rcx, r10
    rcx = v4937;

    // 0x1806c2b4d: shr rcx, 0x3c
    rcx = t106;

    // 0x1806c2b51: mov r8, r10
    r8 = v4937;

    // 0x1806c2b54: shr r8, 0x20
    r8 = t107;

    // 0x1806c2b58: shr r8, cl
    r8 = t108;

    // 0x1806c2b5b: xor r8, r10
    r8 = t109;

    // 0x1806c2b5e: imul r8, rsi
    r8 = t110;

    // 0x1806c2b62: xor r8, rdx
    r8 = t111;

    // 0x1806c2b6f: mov rbx, r12
    rbx = v3476;

    // 0x1806c2b72: xor rbx, r10
    rbx = t112;

    // 0x1806c2b75: imul rbx, r10
    rbx = t113;

    // 0x1806c2b79: mov rcx, rbx
    rcx = v4995;

    // 0x1806c2b7c: shr rcx, 0x3c
    rcx = t114;

    // 0x1806c2b80: mov rsi, rbx
    rsi = v4995;

    // 0x1806c2b83: shr rsi, 0x20
    rsi = t115;

    // 0x1806c2b87: shr rsi, cl
    rsi = t116;

    // 0x1806c2b94: xor r14, r8
    r14 = t117;

    // 0x1806c2b97: xor rsi, rbx
    rsi = t118;

    // 0x1806c2b9a: imul rsi, r10
    rsi = t119;

    // 0x1806c2b9e: xor rsi, rdx
    rsi = t120;

    // 0x1806c2bab: xor r12, r8
    r12 = t121;

    // 0x1806c2bae: imul r12, r8
    r12 = t122;

    // 0x1806c2bb2: mov rcx, r12
    rcx = v5060;

    // 0x1806c2bb5: shr rcx, 0x3c
    rcx = t123;

    // 0x1806c2bb9: mov r10, r12
    r10 = v5060;

    // 0x1806c2bbc: shr r10, 0x20
    r10 = t124;

    // 0x1806c2bc0: shr r10, cl
    r10 = t125;

    // 0x1806c2bcd: xor rcx, rsi
    rcx = t126;

    // 0x1806c2bd0: or rcx, r14
    rcx = t127;

    // 0x1806c2bd3: xor r10, r12
    r10 = t128;

    // 0x1806c2bd6: imul r10, r8
    r10 = t129;

    // 0x1806c2bda: xor r10, rdx
    r10 = t130;

    // 0x1806c2be7: xor rax, r10
    rax = t131;

    // 0x1806c2bf1: or rax, rcx
    rax = t132;

    // 0x1806c2bf4: setne r12b
    r12 = t133;

    // 0x1806c2c02: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2818;

    // 0x1806c2c06: mov rax, rdi
    rax = v5154;

    // 0x1806c2c10: mov rcx, rax
    rcx = v5165;

    // 0x1806c2c17: mov rdx, rax
    rdx = v5165;

    // 0x1806c2c2e: mov r10, rdi
    r10 = v5154;

    // 0x1806c2c38: mov rcx, r10
    rcx = v5212;

    // 0x1806c2c3f: mov rax, r10
    rax = v5212;

    // 0x1806c2c61: mov r8, rdi
    r8 = v5154;

    // 0x1806c2c6b: mov rcx, r8
    rcx = v5274;

    // 0x1806c2c72: mov r10, r8
    r10 = v5274;

    // 0x1806c2ca7: lea rbx, [r11 + r9]
    rbx = v4650;

    // 0x1806c2cab: add rbx, r15
    rbx = t134;

    // 0x1806c2cb8: sub rdx, rbx
    rdx = t135;

    // 0x1806c2cd4: mov r10, rdi
    r10 = v5154;

    // 0x1806c2cde: mov rcx, r10
    rcx = v5403;

    // 0x1806c2ce5: mov r13, r10
    r13 = v5403;

    // 0x1806c2d16: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3057;

    // 0x1806c2d2f: mov r8, r10
    r8 = v5481;

    // 0x1806c2d43: mov rcx, rdi
    rcx = v5499;

    // 0x1806c2d4a: mov r14, rdi
    r14 = v5499;

    // 0x1806c2d62: mov rax, r14
    rax = v5539;

    // 0x1806c2d65: sub rax, r15
    rax = t136;

    // 0x1806c2d68: sub rax, r11
    rax = t137;

    // 0x1806c2d6b: sub rax, r9
    rax = v5567;

    // 0x1806c2d6e: sub rax, rdx
    rax = v5575;

    // 0x1806c2d7b: add rcx, rax
    rcx = t138;

    // 0x1806c2d7e: add rbx, qword ptr [rbp - 0x68]
    rbx = t139;

    // 0x1806c2d82: add rbx, rdx
    rbx = v5601;

    // 0x1806c2d8f: add rax, rbx
    rax = t140;

    // 0x1806c2d92: mov r10, r8
    r10 = v5488;

    // 0x1806c2d9d: add rax, rcx
    rax = v5619;

    // 0x1806c2dbf: xor rcx, qword ptr [rbp - 0x30]
    rcx = t141;

    // 0x1806c2dc3: mov r9, qword ptr [rbp - 0x50]
    r9 = v4320;

    // 0x1806c2dc7: mov rax, r9
    rax = v5689;

    // 0x1806c2dca: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4161;

    // 0x1806c2dce: imul rax, rdi
    rax = t142;

    // 0x1806c2ddc: imul rdx, rax
    rdx = t143;

    // 0x1806c2de0: add rdx, rdi
    rdx = t144;

    // 0x1806c2de3: sub rcx, rdi
    rcx = t145;

    // 0x1806c2df0: imul r8, rax
    r8 = t146;

    // 0x1806c2df4: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4771;

    // 0x1806c2df8: or rdi, qword ptr [rbp - 0x28]
    rdi = v4622;

    // 0x1806c2dfc: add rcx, r8
    rcx = t147;

    // 0x1806c2dff: imul rcx, rdi
    rcx = v5736;

    // 0x1806c2e03: add rdx, rcx
    rdx = t148;

    // 0x1806c2e06: sub r8, rcx
    r8 = t149;

    // 0x1806c2e09: or r10, r12
    r10 = v5341;

    // 0x1806c2e10: mov rbx, r10
    rbx = v5764;

    // 0x1806c2e17: add r8, rdx
    r8 = v5748;

    // 0x1806c2e1a: mov rax, r9
    rax = v5689;

    // 0x1806c2e1d: mov rcx, r9
    rcx = v5689;

    // 0x1806c2e20: mov r9, qword ptr [rbp - 0x88]
    r9 = v4174;

    // 0x1806c2e27: imul rcx, r9
    rcx = t150;

    // 0x1806c2e35: imul rdx, rcx
    rdx = t151;

    // 0x1806c2e39: add rdx, r9
    rdx = t152;

    // 0x1806c2e3c: mov r10, qword ptr [rbp - 0x70]
    r10 = v4256;

    // 0x1806c2e40: sub r10, r9
    r10 = t153;

    // 0x1806c2e4d: imul r11, rcx
    r11 = t154;

    // 0x1806c2e51: add r10, r11
    r10 = t155;

    // 0x1806c2e54: imul r10, rdi
    r10 = v5836;

    // 0x1806c2e58: add rdx, r10
    rdx = t156;

    // 0x1806c2e5b: sub r11, r10
    r11 = t157;

    // 0x1806c2e62: add r11, rdx
    r11 = v5848;

    // 0x1806c2e65: mov rcx, rax
    rcx = v5796;

    // 0x1806c2e68: mov r10, rax
    r10 = v5796;

    // 0x1806c2e6b: mov rax, qword ptr [rbp - 0x90]
    rax = v4187;

    // 0x1806c2e72: imul rcx, rax
    rcx = t158;

    // 0x1806c2e80: imul rdx, rcx
    rdx = t159;

    // 0x1806c2e84: add rdx, rax
    rdx = t160;

    // 0x1806c2e87: sub rsi, rax
    rsi = t161;

    // 0x1806c2e94: imul r9, rcx
    r9 = t162;

    // 0x1806c2e98: add rsi, r9
    rsi = t163;

    // 0x1806c2e9b: imul rsi, rdi
    rsi = v5914;

    // 0x1806c2e9f: add rdx, rsi
    rdx = t164;

    // 0x1806c2ea2: sub r9, rsi
    r9 = t165;

    // 0x1806c2ea9: add r9, rdx
    r9 = v5926;

    // 0x1806c2eac: mov rax, qword ptr [rbp - 0xa0]
    rax = v4200;

    // 0x1806c2eb3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4239;

    // 0x1806c2eba: sub rax, rcx
    rax = t166;

    // 0x1806c2ebd: or rdi, rbx
    rdi = v5729;

    // 0x1806c2ec0: mov r14, qword ptr [rbp - 0x60]
    r14 = v4011;

    // 0x1806c2ec4: mov r15, r14
    r15 = v5973;

    // 0x1806c2ec7: or r15, r10
    r15 = t167;

    // 0x1806c2eca: or r15, rdi
    r15 = t168;

    // 0x1806c2ecd: imul r15, rax
    r15 = t169;

    // 0x1806c2ed1: add r15, rcx
    r15 = t170;

    // 0x1806c2ede: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3802;

    // 0x1806c2ee5: imul rax, rbx
    rax = t171;

    // 0x1806c2ef3: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3827;

    // 0x1806c2efa: mov r10, r12
    r10 = v6013;

    // 0x1806c2efd: xor r10, rcx
    r10 = t172;

    // 0x1806c2f00: imul r10, rcx
    r10 = t173;

    // 0x1806c2f04: mov rcx, r10
    rcx = v6024;

    // 0x1806c2f07: shr rcx, 0x3c
    rcx = t174;

    // 0x1806c2f0b: mov r13, r10
    r13 = v6024;

    // 0x1806c2f0e: shr r13, 0x20
    r13 = t175;

    // 0x1806c2f12: shr r13, cl
    r13 = t176;

    // 0x1806c2f1f: add rsi, rax
    rsi = t177;

    // 0x1806c2f2c: mov rax, r12
    rax = v6013;

    // 0x1806c2f2f: xor rax, rdx
    rax = t178;

    // 0x1806c2f32: imul rax, rdx
    rax = t179;

    // 0x1806c2f36: mov rcx, rax
    rcx = v6074;

    // 0x1806c2f39: shr rcx, 0x3c
    rcx = t180;

    // 0x1806c2f3d: mov r12, rax
    r12 = v6074;

    // 0x1806c2f40: shr r12, 0x20
    r12 = t181;

    // 0x1806c2f44: shr r12, cl
    r12 = t182;

    // 0x1806c2f47: xor r13, r10
    r13 = t183;

    // 0x1806c2f54: imul r13, rcx
    r13 = t184;

    // 0x1806c2f58: xor r12, rax
    r12 = t185;

    // 0x1806c2f5b: imul r12, rdx
    r12 = t186;

    // 0x1806c2f5f: xor r12, r13
    r12 = t187;

    // 0x1806c2f6c: xor rax, r12
    rax = t188;

    // 0x1806c2f79: mov r10, rbx
    r10 = v6005;

    // 0x1806c2f7c: imul r10, rcx
    r10 = t189;

    // 0x1806c2f83: imul rcx, rax
    rcx = t190;

    // 0x1806c2f87: imul rsi, r14
    rsi = t191;

    // 0x1806c2f8b: sub r10, rsi
    r10 = t192;

    // 0x1806c2f8e: add r10, rcx
    r10 = t193;

    // 0x1806c2f9b: add rdx, r10
    rdx = t194;

    // 0x1806c2f9e: mov r14, qword ptr [rbp - 0x50]
    r14 = v4320;

    // 0x1806c2fa2: imul rdx, r14
    rdx = t195;

    // 0x1806c2fa6: add rdx, rsi
    rdx = t196;

    // 0x1806c2fa9: mov rax, rbx
    rax = v6005;

    // 0x1806c2fac: add rax, rdx
    rax = t197;

    // 0x1806c2faf: neg rdx
    rdx = t198;

    // 0x1806c2fb2: imul rdx, rdi
    rdx = v6216;

    // 0x1806c2fb6: add rdx, rax
    rdx = t199;

    // 0x1806c2fc3: mov r10, qword ptr [rbp - 0x58]
    r10 = v2818;

    // 0x1806c2fe2: mov rdi, r10
    rdi = v6238;

    // 0x1806c2fe5: mov rbx, r10
    rbx = v6238;

    // 0x1806c2fef: mov rcx, rdi
    rcx = v6267;

    // 0x1806c2ff6: mov r10, rdi
    r10 = v6267;

    // 0x1806c300c: mov rax, rbx
    rax = v6258;

    // 0x1806c300f: add rbx, rsi
    rbx = v6258;

    // 0x1806c3012: mov r12, rax
    r12 = v6311;

    // 0x1806c3026: mov rcx, rax
    rcx = v6332;

    // 0x1806c302d: mov r13, rax
    r13 = v6332;

    // 0x1806c3066: sub rdi, rsi
    rdi = v6405;

    // 0x1806c307b: add rax, rbx
    rax = v6313;

    // 0x1806c307e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4747;

    // 0x1806c308c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2820;

    // 0x1806c3092: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4213;

    // 0x1806c3099: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4542;

    // 0x1806c30a0: sub rdi, r10
    rdi = v6456;

    // 0x1806c30b1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5644;

    // 0x1806c30b5: mov r12, qword ptr [rbp - 0x38]
    r12 = v3474;

    // 0x1806c30f2: or rax, qword ptr [rbp - 0x30]
    rax = v5764;

    // 0x1806c30fa: add rax, r10
    rax = v6458;

    // 0x1806c310f: mov r12, qword ptr [rbp - 0x60]
    r12 = v4011;

    // 0x1806c3113: imul rax, r12
    rax = t200;

    // 0x1806c3121: imul r12, rcx
    r12 = t201;

    // 0x1806c312f: add rcx, r12
    rcx = t202;

    // 0x1806c3132: imul rcx, r14
    rcx = t203;

    // 0x1806c3136: sub r12, rcx
    r12 = t204;

    // 0x1806c3143: add rdx, r12
    rdx = t205;

    // 0x1806c3146: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6651;

    // 0x1806c314b: sub r12, rdx
    r12 = t206;

    // 0x1806c3158: add rsi, r12
    rsi = t207;

    // 0x1806c316a: imul r10, r14
    r10 = t208;

    // 0x1806c316e: mov r13, r14
    r13 = v6192;

    // 0x1806c3171: mov r14, qword ptr [rbp - 0x68]
    r14 = v4148;

    // 0x1806c3175: add r10, r14
    r10 = t209;

    // 0x1806c3182: add r9, r10
    r9 = t210;

    // 0x1806c3185: mov r8, qword ptr [rbp - 0x48]
    r8 = v5341;

    // 0x1806c318d: sub r12, rsi
    r12 = v6663;

    // 0x1806c319a: add rdi, r12
    rdi = t211;

    // 0x1806c31a1: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4226;

    // 0x1806c31ba: add r11, r15
    r11 = v6741;

    // 0x1806c31d9: add r15, rbx
    r15 = v6763;

    // 0x1806c31dc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5488;

    // 0x1806c31e4: add r15, r11
    r15 = v6753;

    // 0x1806c31e7: mov r11, qword ptr [rbp - 0x38]
    r11 = v3474;

    // 0x1806c31f2: add r10, qword ptr [rbp - 0x78]
    r10 = t212;

    // 0x1806c31f6: sub r10, r9
    r10 = v6808;

    // 0x1806c3203: add r8, r10
    r8 = t213;

    // 0x1806c3210: imul r10, r13
    r10 = t214;

    // 0x1806c3214: add r9, r10
    r9 = v6836;

    // 0x1806c3221: add r10, r9
    r10 = t215;

    // 0x1806c3228: add r10, r8
    r10 = v6850;

    // 0x1806c323f: add r8, qword ptr [rbp - 0xe0]
    r8 = t216;

    // 0x1806c3246: imul r8, r13
    r8 = t217;

    // 0x1806c3254: add r9, r8
    r9 = t218;

    // 0x1806c3272: sub r12, rdi
    r12 = v6719;

    // 0x1806c327f: add r8, r12
    r8 = t219;

    // 0x1806c3286: add rax, qword ptr [rbp - 0xf0]
    rax = t220;

    // 0x1806c328d: add rax, rcx
    rax = t221;

    // 0x1806c3290: add rax, rdx
    rax = t222;

    // 0x1806c3293: add rax, rsi
    rax = v6983;

    // 0x1806c3296: add rax, rdi
    rax = v6991;

    // 0x1806c3299: add rax, r8
    rax = v6999;

    // 0x1806c32a6: add rcx, rax
    rcx = t223;

    // 0x1806c32a9: add rcx, qword ptr [rbp - 0x18]
    rcx = t224;

    // 0x1806c32ad: mov r12, r11
    r12 = v6795;

    // 0x1806c32b7: pop rbp
    rbp = v2057;

    // 0x1803d485d: mov rsp, r12
    rsp = v7033;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5788;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5868;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5946;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5995;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6228;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6435;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6594;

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
    rax = v6787;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v7077;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7075;

    // 0x18000fb89: mov rdx, r8
    rdx = v7067;

    // 0x18000fb8c: imul rdx, rax
    rdx = t225;

    // 0x18000fb90: mov r10, rdx
    r10 = v7183;

    // 0x18000fb93: shr r10, 0x20
    r10 = t226;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7183;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t227;

    // 0x18000fb9e: shr r10, cl
    r10 = t228;

    // 0x18000fba1: xor r10, rdx
    r10 = t229;

    // 0x18000fba4: imul r10, rax
    r10 = t230;

    // 0x18000fba8: xor r10, r8
    r10 = t231;

    // 0x18000fbb5: imul rax, r10
    rax = t232;

    // 0x18000fbc3: xor rcx, rax
    rcx = t233;

    // 0x18000fbd0: imul rax, r10
    rax = t234;

    // 0x18000fbde: xor r8, rax
    r8 = t235;

    // 0x18000fbeb: imul rax, r10
    rax = t236;

    // 0x18000fbf9: xor rsi, rax
    rsi = t237;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7238;

    // 0x18000fc04: mov rax, r10
    rax = v7275;

    // 0x18000fc07: mul r9
    rax = t238;
    rdx = t239;

    // 0x18000fc0a: div r11
    rax = t240;
    rdx = t241;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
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
    *(uint8_t*)0x7fff001fee7f = t249;
    *(uint8_t*)0x7fff001fee7e = t250;
    *(uint8_t*)0x7fff001fee7d = t251;
    *(uint8_t*)0x7fff001fee7c = t252;
    *(uint8_t*)0x7fff001fee7b = t253;
    *(uint8_t*)0x7fff001fee7a = t254;
    *(uint8_t*)0x7fff001fee79 = t255;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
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
    *(uint8_t*)0x7fff001feebf = t263;
    *(uint8_t*)0x7fff001feebe = t264;
    *(uint8_t*)0x7fff001feebd = t265;
    *(uint8_t*)0x7fff001feebc = t266;
    *(uint8_t*)0x7fff001feebb = t267;
    *(uint8_t*)0x7fff001feeba = t268;
    *(uint8_t*)0x7fff001feeb9 = t269;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t270;
    *(uint8_t*)0x7fff001feec6 = t271;
    *(uint8_t*)0x7fff001feec5 = t272;
    *(uint8_t*)0x7fff001feec4 = t273;
    *(uint8_t*)0x7fff001feec3 = t274;
    *(uint8_t*)0x7fff001feec2 = t275;
    *(uint8_t*)0x7fff001feec1 = t276;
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
    *(uint8_t*)0x7fff001feee7 = t277;
    *(uint8_t*)0x7fff001feee6 = t278;
    *(uint8_t*)0x7fff001feee5 = t279;
    *(uint8_t*)0x7fff001feee4 = t280;
    *(uint8_t*)0x7fff001feee3 = t281;
    *(uint8_t*)0x7fff001feee2 = t282;
    *(uint8_t*)0x7fff001feee1 = t283;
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
    *(uint8_t*)0x7fff001feeff = t284;
    *(uint8_t*)0x7fff001feefe = t285;
    *(uint8_t*)0x7fff001feefd = t286;
    *(uint8_t*)0x7fff001feefc = t287;
    *(uint8_t*)0x7fff001feefb = t288;
    *(uint8_t*)0x7fff001feefa = t289;
    *(uint8_t*)0x7fff001feef9 = t290;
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
    *(uint8_t*)0x7fff001fef0f = t291;
    *(uint8_t*)0x7fff001fef0e = t292;
    *(uint8_t*)0x7fff001fef0d = t293;
    *(uint8_t*)0x7fff001fef0c = t294;
    *(uint8_t*)0x7fff001fef0b = t295;
    *(uint8_t*)0x7fff001fef0a = t296;
    *(uint8_t*)0x7fff001fef09 = t297;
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
    *(uint8_t*)0x7fff001fef37 = t298;
    *(uint8_t*)0x7fff001fef36 = t299;
    *(uint8_t*)0x7fff001fef35 = t300;
    *(uint8_t*)0x7fff001fef34 = t301;
    *(uint8_t*)0x7fff001fef33 = t302;
    *(uint8_t*)0x7fff001fef32 = t303;
    *(uint8_t*)0x7fff001fef31 = t304;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t305;
    *(uint8_t*)0x7fff001fef66 = t306;
    *(uint8_t*)0x7fff001fef65 = t307;
    *(uint8_t*)0x7fff001fef64 = t308;
    *(uint8_t*)0x7fff001fef63 = t309;
    *(uint8_t*)0x7fff001fef62 = t310;
    *(uint8_t*)0x7fff001fef61 = t311;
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
    *(uint8_t*)0x7fff001fef7f = t312;
    *(uint8_t*)0x7fff001fef7e = t313;
    *(uint8_t*)0x7fff001fef7d = t314;
    *(uint8_t*)0x7fff001fef7c = t315;
    *(uint8_t*)0x7fff001fef7b = t316;
    *(uint8_t*)0x7fff001fef7a = t317;
    *(uint8_t*)0x7fff001fef79 = t318;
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
    *(uint8_t*)0x7fff001fefbf = t319;
    *(uint8_t*)0x7fff001fefbe = t320;
    *(uint8_t*)0x7fff001fefbd = t321;
    *(uint8_t*)0x7fff001fefbc = t322;
    *(uint8_t*)0x7fff001fefbb = t323;
    *(uint8_t*)0x7fff001fefba = t324;
    *(uint8_t*)0x7fff001fefb9 = t325;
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

    // 0x1803b43ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18144f4d0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18144f4de: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18144f4f3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1806c240d: push rbp
    *(uint8_t*)0x7fff001fee37 = t319;
    *(uint8_t*)0x7fff001fee36 = t320;
    *(uint8_t*)0x7fff001fee35 = t321;
    *(uint8_t*)0x7fff001fee34 = t322;
    *(uint8_t*)0x7fff001fee33 = t323;
    *(uint8_t*)0x7fff001fee32 = t324;
    *(uint8_t*)0x7fff001fee31 = t325;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806c241d: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x1806c244d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xef685e9be4950206;

    // 0x1806c2454: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1806c2463: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2c5629017b239a3c;

    // 0x1806c2469: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1806c2476: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2c5629017b239a3b;

    // 0x1806c247c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1806c24ac: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2950;

    // 0x1806c2501: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3057;

    // 0x1806c25b6: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x1806c262e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfba582eb38f14110;

    // 0x1806c2648: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6b2e88ff06d2a74e;

    // 0x1806c264e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0xb9;
    *(uint8_t*)0x7fff001fedf6 = 0x2e;
    *(uint8_t*)0x7fff001fedf5 = 0x7a;
    *(uint8_t*)0x7fff001fedf4 = 0x78;
    *(uint8_t*)0x7fff001fedf3 = 0x32;
    *(uint8_t*)0x7fff001fedf2 = 0x46;
    *(uint8_t*)0x7fff001fedf1 = 0xbc;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1806c2762: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v3474;

    // 0x1806c276d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t326;
    *(uint8_t*)0x7fff001fee06 = t327;
    *(uint8_t*)0x7fff001fee05 = t328;
    *(uint8_t*)0x7fff001fee04 = t329;
    *(uint8_t*)0x7fff001fee03 = t330;
    *(uint8_t*)0x7fff001fee02 = t331;
    *(uint8_t*)0x7fff001fee01 = t332;
    *(uint64_t*)0x7fff001fee00 = v3785;

    // 0x1806c277c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t333;
    *(uint8_t*)0x7fff001fed66 = t334;
    *(uint8_t*)0x7fff001fed65 = t335;
    *(uint8_t*)0x7fff001fed64 = t336;
    *(uint8_t*)0x7fff001fed63 = t337;
    *(uint8_t*)0x7fff001fed62 = t338;
    *(uint8_t*)0x7fff001fed61 = t339;
    *(uint64_t*)0x7fff001fed60 = v3802;

    // 0x1806c282d: and edx, ebx
    *(bytes<0>*)<sym> = t340;

    // 0x1806c282f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t341;
    *(uint8_t*)0x7fff001fedd6 = t342;
    *(uint8_t*)0x7fff001fedd5 = t343;
    *(uint8_t*)0x7fff001fedd4 = t344;
    *(uint8_t*)0x7fff001fedd3 = t345;
    *(uint8_t*)0x7fff001fedd2 = t346;
    *(uint8_t*)0x7fff001fedd1 = t347;
    *(uint64_t*)0x7fff001fedd0 = v4011;

    // 0x1806c285f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t348;
    *(uint8_t*)0x7fff001fed86 = t349;
    *(uint8_t*)0x7fff001fed85 = t350;
    *(uint8_t*)0x7fff001fed84 = t351;
    *(uint8_t*)0x7fff001fed83 = t352;
    *(uint8_t*)0x7fff001fed82 = t353;
    *(uint8_t*)0x7fff001fed81 = t354;
    *(uint64_t*)0x7fff001fed80 = v3827;

    // 0x1806c2895: cmp r13, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x1806c289f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x87;
    *(uint8_t*)0x7fff001fedce = 0xec;
    *(uint8_t*)0x7fff001fedcd = 0xce;
    *(uint8_t*)0x7fff001fedcc = 0x5a;
    *(uint8_t*)0x7fff001fedcb = 0x81;
    *(uint8_t*)0x7fff001fedca = 0x7e;
    *(uint8_t*)0x7fff001fedc9 = 0x54;
    *(uint64_t*)0x7fff001fedc8 = v4148;

    // 0x1806c28a7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t356;
    *(uint8_t*)0x7fff001fedb6 = t357;
    *(uint8_t*)0x7fff001fedb5 = t358;
    *(uint8_t*)0x7fff001fedb4 = t359;
    *(uint8_t*)0x7fff001fedb3 = t360;
    *(uint8_t*)0x7fff001fedb2 = t361;
    *(uint8_t*)0x7fff001fedb1 = t362;
    *(uint64_t*)0x7fff001fedb0 = v4161;

    // 0x1806c28af: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t363;
    *(uint8_t*)0x7fff001fedae = t364;
    *(uint8_t*)0x7fff001fedad = t365;
    *(uint8_t*)0x7fff001fedac = t366;
    *(uint8_t*)0x7fff001fedab = t367;
    *(uint8_t*)0x7fff001fedaa = t368;
    *(uint8_t*)0x7fff001feda9 = t369;
    *(uint64_t*)0x7fff001feda8 = v4174;

    // 0x1806c28bd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t370;
    *(uint8_t*)0x7fff001feda6 = t371;
    *(uint8_t*)0x7fff001feda5 = t372;
    *(uint8_t*)0x7fff001feda4 = t373;
    *(uint8_t*)0x7fff001feda3 = t374;
    *(uint8_t*)0x7fff001feda2 = t375;
    *(uint8_t*)0x7fff001feda1 = t376;
    *(uint64_t*)0x7fff001feda0 = v4187;

    // 0x1806c28cb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t377;
    *(uint8_t*)0x7fff001fed96 = t378;
    *(uint8_t*)0x7fff001fed95 = t379;
    *(uint8_t*)0x7fff001fed94 = t380;
    *(uint8_t*)0x7fff001fed93 = t381;
    *(uint8_t*)0x7fff001fed92 = t382;
    *(uint8_t*)0x7fff001fed91 = t383;
    *(uint64_t*)0x7fff001fed90 = v4200;

    // 0x1806c28d9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t384;
    *(uint8_t*)0x7fff001fed5e = t385;
    *(uint8_t*)0x7fff001fed5d = t386;
    *(uint8_t*)0x7fff001fed5c = t387;
    *(uint8_t*)0x7fff001fed5b = t388;
    *(uint8_t*)0x7fff001fed5a = t389;
    *(uint8_t*)0x7fff001fed59 = t390;
    *(uint64_t*)0x7fff001fed58 = v4213;

    // 0x1806c28e7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4226;

    // 0x1806c28f5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xc5;
    *(uint8_t*)0x7fff001fed9e = 0x4e;
    *(uint8_t*)0x7fff001fed9d = 0x4c;
    *(uint8_t*)0x7fff001fed9c = 0xb8;
    *(uint8_t*)0x7fff001fed9b = 0x77;
    *(uint8_t*)0x7fff001fed9a = 0xb2;
    *(uint8_t*)0x7fff001fed99 = 0x57;
    *(uint64_t*)0x7fff001fed98 = v4239;

    // 0x1806c290e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4256;

    // 0x1806c294a: movzx ecx, bl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x1806c294d: and edx, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x1806c294f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t394;
    *(uint8_t*)0x7fff001fede6 = t395;
    *(uint8_t*)0x7fff001fede5 = t396;
    *(uint8_t*)0x7fff001fede4 = t397;
    *(uint8_t*)0x7fff001fede3 = t398;
    *(uint8_t*)0x7fff001fede2 = t399;
    *(uint8_t*)0x7fff001fede1 = t400;
    *(uint64_t*)0x7fff001fede0 = v4320;

    // 0x1806c295d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t401;
    *(uint8_t*)0x7fff001fed56 = t402;
    *(uint8_t*)0x7fff001fed55 = t403;
    *(uint8_t*)0x7fff001fed54 = t404;
    *(uint8_t*)0x7fff001fed53 = t405;
    *(uint8_t*)0x7fff001fed52 = t406;
    *(uint8_t*)0x7fff001fed51 = t407;
    *(uint64_t*)0x7fff001fed50 = v4349;

    // 0x1806c29ec: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x85;
    *(uint8_t*)0x7fff001fed76 = 0xf5;
    *(uint8_t*)0x7fff001fed75 = 0x9b;
    *(uint8_t*)0x7fff001fed74 = 0xb7;
    *(uint8_t*)0x7fff001fed73 = 0x1;
    *(uint8_t*)0x7fff001fed72 = 0x55;
    *(uint8_t*)0x7fff001fed71 = 0x5b;
    *(uint64_t*)0x7fff001fed70 = v4518;

    // 0x1806c2a32: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x97;
    *(uint8_t*)0x7fff001fed6e = 0xf6;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0x88;
    *(uint8_t*)0x7fff001fed6b = 0xba;
    *(uint8_t*)0x7fff001fed6a = 0xe4;
    *(uint8_t*)0x7fff001fed69 = 0x5b;
    *(uint64_t*)0x7fff001fed68 = v4600;

    // 0x1806c2a44: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4622;

    // 0x1806c2a72: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4542;

    // 0x1806c2aad: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xb;
    *(uint8_t*)0x7fff001fed7e = 0x89;
    *(uint8_t*)0x7fff001fed7d = 0x32;
    *(uint8_t*)0x7fff001fed7c = 0x39;
    *(uint8_t*)0x7fff001fed7b = 0x83;
    *(uint8_t*)0x7fff001fed7a = 0xa2;
    *(uint8_t*)0x7fff001fed79 = 0x4c;
    *(uint64_t*)0x7fff001fed78 = v4747;

    // 0x1806c2ac4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4771;

    // 0x1806c2cbf: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5341;

    // 0x1806c2d09: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdff0485f79c55a1;

    // 0x1806c2d5e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xa3;
    *(uint8_t*)0x7fff001fedbe = 0x24;
    *(uint8_t*)0x7fff001fedbd = 0x5b;
    *(uint8_t*)0x7fff001fedbc = 0x44;
    *(uint8_t*)0x7fff001fedbb = 0x6;
    *(uint8_t*)0x7fff001fedba = 0x60;
    *(uint8_t*)0x7fff001fedb9 = 0xfc;
    *(uint64_t*)0x7fff001fedb8 = v5539;

    // 0x1806c2d95: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5488;

    // 0x1806c2da0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t408;
    *(uint8_t*)0x7fff001fee1e = t409;
    *(uint8_t*)0x7fff001fee1d = t410;
    *(uint8_t*)0x7fff001fee1c = t411;
    *(uint8_t*)0x7fff001fee1b = t412;
    *(uint8_t*)0x7fff001fee1a = t413;
    *(uint8_t*)0x7fff001fee19 = t414;
    *(uint64_t*)0x7fff001fee18 = v5644;

    // 0x1806c2e13: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5764;

    // 0x1806c30b9: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t415;
    *(uint8_t*)0x7fff001fee46 = t416;
    *(uint8_t*)0x7fff001fee45 = t417;
    *(uint8_t*)0x7fff001fee44 = t418;
    *(uint8_t*)0x7fff001fee43 = t419;
    *(uint8_t*)0x7fff001fee42 = t420;
    *(uint8_t*)0x7fff001fee41 = t421;
    *(uint64_t*)0x7fff001fee40 = v6484;

    // 0x1806c30bd: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t422;
    *(uint8_t*)0x7fff001fee7e = t423;
    *(uint8_t*)0x7fff001fee7d = t424;
    *(uint8_t*)0x7fff001fee7c = t425;
    *(uint8_t*)0x7fff001fee7b = t426;
    *(uint8_t*)0x7fff001fee7a = t427;
    *(uint8_t*)0x7fff001fee79 = t428;
    *(uint64_t*)0x7fff001fee78 = v5788;

    // 0x1806c30c2: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t429;
    *(uint8_t*)0x7fff001feebe = t430;
    *(uint8_t*)0x7fff001feebd = t431;
    *(uint8_t*)0x7fff001feebc = t432;
    *(uint8_t*)0x7fff001feebb = t433;
    *(uint8_t*)0x7fff001feeba = t434;
    *(uint8_t*)0x7fff001feeb9 = t435;
    *(uint64_t*)0x7fff001feeb8 = v5868;

    // 0x1806c30c7: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t436;
    *(uint8_t*)0x7fff001feec6 = t437;
    *(uint8_t*)0x7fff001feec5 = t438;
    *(uint8_t*)0x7fff001feec4 = t439;
    *(uint8_t*)0x7fff001feec3 = t440;
    *(uint8_t*)0x7fff001feec2 = t441;
    *(uint8_t*)0x7fff001feec1 = t442;
    *(uint64_t*)0x7fff001feec0 = v5946;

    // 0x1806c30cf: mov qword ptr [r12 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t443;
    *(uint8_t*)0x7fff001feee6 = t444;
    *(uint8_t*)0x7fff001feee5 = t445;
    *(uint8_t*)0x7fff001feee4 = t446;
    *(uint8_t*)0x7fff001feee3 = t447;
    *(uint8_t*)0x7fff001feee2 = t448;
    *(uint8_t*)0x7fff001feee1 = t449;
    *(uint64_t*)0x7fff001feee0 = v5995;

    // 0x1806c30d7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t450;
    *(uint8_t*)0x7fff001fef36 = t451;
    *(uint8_t*)0x7fff001fef35 = t452;
    *(uint8_t*)0x7fff001fef34 = t453;
    *(uint8_t*)0x7fff001fef33 = t454;
    *(uint8_t*)0x7fff001fef32 = t455;
    *(uint8_t*)0x7fff001fef31 = t456;
    *(uint64_t*)0x7fff001fef30 = v6228;

    // 0x1806c30df: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6435;

    // 0x1806c30fd: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6594;

    // 0x1806c31eb: mov qword ptr [r11 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6787;

    // 0x1806c322b: mov qword ptr [r11 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v6862;

    // 0x1806c3257: mov qword ptr [r11 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = t464;
    *(uint8_t*)0x7fff001fefe6 = t465;
    *(uint8_t*)0x7fff001fefe5 = t466;
    *(uint8_t*)0x7fff001fefe4 = t467;
    *(uint8_t*)0x7fff001fefe3 = t468;
    *(uint8_t*)0x7fff001fefe2 = t469;
    *(uint8_t*)0x7fff001fefe1 = t470;
    *(uint64_t*)0x7fff001fefe0 = v6905;

    // 0x1806c326b: mov qword ptr [r11 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v6926;

    // 0x1803d4860: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x1803d4865;

    // 0x1803d486d: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x48;
    *(uint64_t*)0x7fff001feff8 = 0x1803d4872;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v7103;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t471;
    *(uint8_t*)0x7fff001fefee = t472;
    *(uint8_t*)0x7fff001fefed = t473;
    *(uint8_t*)0x7fff001fefec = t474;
    *(uint8_t*)0x7fff001fefeb = t475;
    *(uint8_t*)0x7fff001fefea = t476;
    *(uint8_t*)0x7fff001fefe9 = t477;
    *(uint64_t*)0x7fff001fefe8 = v7061;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t478;
    *(uint8_t*)0x7fff001fefe6 = t479;
    *(uint8_t*)0x7fff001fefe5 = t480;
    *(uint8_t*)0x7fff001fefe4 = t481;
    *(uint8_t*)0x7fff001fefe3 = t482;
    *(uint8_t*)0x7fff001fefe2 = t483;
    *(uint8_t*)0x7fff001fefe1 = t484;
    *(uint64_t*)0x7fff001fefe0 = v7095;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t485;
```
