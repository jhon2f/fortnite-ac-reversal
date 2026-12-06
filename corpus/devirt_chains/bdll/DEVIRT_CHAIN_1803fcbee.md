# Devirtualized pseudocode — chain bdll_1803fcbee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fcbee` |
| seed | `0x37d8bf9b801b5950` |
| insns_emulated | `4000` |
| expected_insns | `2455` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb96` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2264 |
| raw mem_writes | 5115 |
| stmts after lifting | 4493 |
| constant-only writes before fold | 2543 |
| constant-only writes after fold  | 2543 |
| byte-stores coalesced | 225 |
| stmts killed by DCE | 1777 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.02 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb98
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
   t95 = (v4867 ^ v4865)
   t96 = (v4869 * v4865)
   t97 = (v4880 >> 0x3c)
   t98 = (v4889 >> 0x20)
   t99 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
  t100 = (v4905 + v4857)
  t101 = (v4898 ^ v4876)
  t102 = (v4915 * v4865)
  t103 = (v4928 ^ v4926)
  t104 = (v4930 * v4926)
  t105 = (v4941 >> 0x3c)
  t106 = (v4950 >> 0x20)
  t107 = (v4952 >> (zext<64>(extract<7:0>(v4943)) & 0x3f))
  t108 = (v4959 ^ v4937)
  t109 = (v4966 * v4926)
  t110 = (v4973 ^ v4922)
  t111 = (v4986 ^ v4984)
  t112 = (v4988 * v4984)
  t113 = (v4999 >> 0x3c)
  t114 = (v5008 >> 0x20)
  t115 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
  t116 = (v5024 ^ v4977)
  t117 = (v5017 ^ v4995)
  t118 = (v5033 * v4984)
  t119 = (v5040 ^ v4922)
  t120 = (v3476 ^ v5051)
  t121 = (v5053 * v5051)
  t122 = (v5064 >> 0x3c)
  t123 = (v5073 >> 0x20)
  t124 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
  t125 = (v5089 ^ v5044)
  t126 = (v5091 | v5026)
  t127 = (v5082 ^ v5060)
  t128 = (v5105 * v5051)
  t129 = (v5112 ^ v4922)
  t130 = (v5123 ^ v5116)
  t131 = (v5125 | v5098)
  t132 = concat(0x0, ((v5148 == 0) ? 0x1 : 0x0))
  t133 = (v5358 - v5350)
  t134 = (v5557 - v4399)
  t135 = (v5591 + v5583)
  t136 = (v5350 + v4148)
  t137 = (v5617 + v5609)
  t138 = (v5674 ^ v3785)
  t139 = (v5691 * v5693)
  t140 = (v5699 * v5695)
  t141 = (v5701 + v5693)
  t142 = (v5682 - v5693)
  t143 = (v5721 * v5695)
  t144 = (v5713 + v5723)
  t145 = (v5798 * v5800)
  t146 = (v5806 * v5802)
  t147 = (v5808 + v5800)
  t148 = -(v5800)
  t149 = (v5830 * v5802)
  t150 = (v5822 + v5832)
  t151 = (v5876 * v5880)
  t152 = (v5886 * v5882)
  t153 = (v5888 + v5880)
  t154 = -(v5880)
  t155 = (v5908 * v5882)
  t156 = (v5900 + v5910)
  t157 = (v5954 - v5956)
  t158 = (v5975 | v5878)
  t159 = (v5984 * v5958)
  t160 = (v5991 + v5956)
  t161 = (v6003 * v6005)
  t162 = (v6015 ^ v6011)
  t163 = (v6017 * v6011)
  t164 = (v6028 >> 0x3c)
  t165 = (v6037 >> 0x20)
  t166 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
  t167 = (v6053 + v6007)
  t168 = (v6065 ^ v6063)
  t169 = (v6067 * v6063)
  t170 = (v6078 >> 0x3c)
  t171 = (v6087 >> 0x20)
  t172 = (v6089 >> (zext<64>(extract<7:0>(v6080)) & 0x3f))
  t173 = (v6046 ^ v6024)
  t174 = (v6103 * v6110)
  t175 = (v6096 ^ v6074)
  t176 = (v6116 * v6063)
  t177 = (v6123 ^ v6112)
  t178 = (v6134 ^ v6127)
  t179 = (v6145 * v6143)
  t180 = (v6151 * v6136)
  t181 = (v6055 * v5973)
  t182 = (v6147 - v6162)
  t183 = (v6166 + v6158)
  t184 = (v6182 + v6174)
  t185 = (v6184 * v6192)
  t186 = (v6194 + v6162)
  t187 = (v6206 + v6198)
  t188 = -(v6198)
  t189 = (v6613 * v6615)
  t190 = (v6615 * v6621)
  t191 = (v6627 + v6623)
  t192 = (v6629 * v6192)
  t193 = (v6623 - v6637)
  t194 = (v6649 + v6641)
  t195 = (v6671 + v6663)
  t196 = (v6685 * v6192)
  t197 = (v6687 + v6693)
  t198 = (v6703 + v6695)
  t199 = (v6727 + v6719)
  t200 = (v6695 + v5539)
  t201 = (v6824 + v6816)
  t202 = (v6834 * v6691)
  t203 = (v6848 + v6840)
  t204 = (v6883 + v4349)
  t205 = (v6891 * v6691)
  t206 = (v6903 + v6899)
  t207 = (v6953 + v6945)
  t208 = (v6617 + v2805)
  t209 = (v6967 + v6637)
  t210 = (v7015 + v7007)
  t211 = (v7017 + v5644)
  t212 = (v7261 + v7242)
  t213 = zext<?>(v8181)
  t214 = zext<?>(v8225)
  t215 = zext<?>(v8233)
  t216 = zext<?>(v8241)
  t217 = zext<?>(v8271)
  t218 = zext<?>(v8281)
  t219 = zext<?>(v8342)
  t220 = zext<?>(v8366)
  t221 = zext<?>(v8374)
  t222 = zext<?>(v8382)
  t223 = zext<?>(v8399)
  t224 = zext<?>(v8564)
  t225 = zext<?>(v8572)
  t226 = zext<?>(v8580)
  t227 = zext<?>(v8599)
  t228 = zext<?>(v8608)
  t229 = zext<?>(v8623)
  t230 = (v10117 * v7347)
  t231 = (v10134 + v10119)
  t232 = (v10142 - v10113)
  t233 = (v10166 + v10176)
  t234 = (v12911 ^ v12907)
  t235 = (v12913 * v12907)
  t236 = (v12924 >> 0x3c)
  t237 = (v12933 >> 0x20)
  t238 = (v12935 >> (zext<64>(extract<7:0>(v12926)) & 0x3f))
  t239 = (v12942 ^ v12920)
  t240 = (v12959 * v12907)
  t241 = (v12972 ^ v12970)
  t242 = (v12974 * v12970)
  t243 = (v12985 >> 0x3c)
  t244 = (v12994 >> 0x20)
  t245 = (v12996 >> (zext<64>(extract<7:0>(v12987)) & 0x3f))
  t246 = (v13003 ^ v12981)
  t247 = (v13010 * v12970)
  t248 = (v13027 + v7070)
  t249 = (v13058 + v13079)
  t250 = (v12966 ^ v13017)
  t251 = (v13116 ^ v13112)
  t252 = (v13118 * v13112)
  t253 = (v13129 >> 0x3c)
  t254 = (v13138 >> 0x20)
  t255 = (v13140 >> (zext<64>(extract<7:0>(v13131)) & 0x3f))
  t256 = (v13147 ^ v13125)
  t257 = (v13154 * v13112)
  t258 = (v13161 ^ v13017)
  t259 = concat(0x2dd5d1c51aa96d, ((v13180 == 1) ? 0x1 : 0x0))
  t260 = (v13190 ^ v13188)
  t261 = (v13192 * v13188)
  t262 = (v13203 >> 0x3c)
  t263 = (v13212 >> 0x20)
  t264 = (v13214 >> (zext<64>(extract<7:0>(v13205)) & 0x3f))
  t265 = (v13221 ^ v13199)
  t266 = (v13228 * v13188)
  t267 = (v13235 ^ v13017)
  t268 = concat(extract<63:8>(v12909), ((v13254 == 1) ? 0x1 : 0x0))
  t269 = (v13114 ^ v13262)
  t270 = (v13264 * v13262)
  t271 = (v13275 >> 0x3c)
  t272 = (v13284 >> 0x20)
  t273 = (v13286 >> (zext<64>(extract<7:0>(v13277)) & 0x3f))
  t274 = (v13293 ^ v13271)
  t275 = (v13317 * v13262)
  t276 = (v13324 ^ v13017)
  t277 = (v13328 - v12450)
  t278 = (v13335 - v12558)
  t279 = (v13351 - v13079)
  t280 = (v13367 + v13359)
  t281 = concat(0x2dd5d1c51aa96d, (((v13180 == 1) ? 0x1 : 0x0) & ((v13106 == 1) ? 0x1 : 0x0)))
  t282 = concat(0x2dd5d1c51aa96d, ((((v13180 == 1) ? 0x1 : 0x0) & ((v13106 == 1) ? 0x1 : 0x0)) & ((v13254 == 1) ? 0x1 : 0x0)))
  t283 = zext<?>(v13392)
  t284 = zext<?>(v13395)
  t285 = (v13369 * v13396)
  t286 = (v13403 + v13083)
  t287 = concat(extract<63:8>(v13396), 0x1)
  t288 = (v13470 - v13468)
  t289 = (v13407 | v13066)
  t290 = (v13516 | v13518)
  t291 = (v13556 * v13549)
  t292 = (v13558 + v13468)
  t293 = (v13608 - v13610)
  t294 = (v13648 * v13549)
  t295 = -(v13610)
  t296 = (v13687 * v13509)
  t297 = (v13705 + v13695)
  t298 = zext<?>(v13747)
  t299 = zext<?>(v13761)
  t300 = zext<?>(v13770)
  t301 = (v13779 * v13771)
  t302 = (v13785 * v13771)
  t303 = (v13791 + v13787)
  t304 = (v13833 + v13825)
  t305 = (v13847 + v13825)
  t306 = (v13849 - v13843)
  t307 = (v13835 - v13843)
  t308 = (v13871 - v13867)
  t309 = (v13897 - v13843)
  t310 = (v13887 + v13843)
  t311 = (v13905 - v13867)
  t312 = (v13913 + v13867)
  t313 = (v13943 * v13703)
  t314 = (v13951 + v13961)
  t315 = (v13984 - v13986)
  t316 = (v14002 + v14000)
  t317 = (v14004 - v13986)
  t318 = (v14020 * v13959)
  t319 = (v14028 + v14036)
  t320 = (v14083 - v14076)
  t321 = (v14093 + v14085)
  t322 = (v14110 * v14095)
  t323 = (v14123 + v14117)
  t324 = (v13610 - v14164)
  t325 = (v14178 - v14164)
  t326 = (v14180 - v14174)
  t327 = (v14188 * v13959)
  t328 = (v14196 + v14174)
  t329 = (v14200 + v14164)
  t330 = (v14231 * v13549)
  t331 = (v14239 + v14229)
  t332 = (v14262 - v14264)
  t333 = (v14266 * v13549)
  t334 = (v14274 + v14264)
  t335 = (v14299 * v13549)
  t336 = concat(0xacd7667919cb1d, ((v13254 == 1) ? 0x1 : 0x0))
  t337 = concat(0xacd7667919cb1d, (((v13254 == 1) ? 0x1 : 0x0) & ((v13180 == 1) ? 0x1 : 0x0)))
  t338 = concat(0xacd7667919cb1d, ((((v13254 == 1) ? 0x1 : 0x0) & ((v13180 == 1) ? 0x1 : 0x0)) & ((v13106 == 1) ? 0x1 : 0x0)))
  t339 = zext<?>(v14383)
  t340 = zext<?>(v14396)
  t341 = zext<?>(v14399)
  t342 = zext<?>(v14416)
  t343 = concat(extract<63:8>(v13959), 0x1)
  t344 = (v14348 * v14483)
  t345 = (v14494 * v14336)
  t346 = extract<127:64>((zext<?>(v14494) * 0x53289986e634e206))
  t347 = (v14497 + v14490)
  t348 = (v14496 + v14332)
  t349 = (v14501 + zext<?>(v14511))
  t350 = -(v14618)
  t351 = zext<?>(v14630)
  t352 = zext<?>(v14633)
  t353 = zext<?>(v14641)
  t354 = (v14620 * v14642)
  t355 = (v14649 + v14618)
  t356 = (v14653 + v14602)
  t357 = (v14661 - v14596)
  t358 = -(v14713)
  t359 = (v14703 + v14713)
  t360 = (v14763 + v14755)
  t361 = (v14747 * v14040)
  t362 = (v14765 + v14773)
  t363 = (v14798 & 0xffffffffffffff00)
  t364 = (v14800 - v14796)
  t365 = (v14807 + v14642)
  t366 = (v14823 - v14796)
  t367 = (v14815 - v14833)
  t368 = (v14847 + v14833)
  t369 = (v14796 + v14851)
  t370 = -(v14851)
  t371 = (v14876 * v14867)
  t372 = (v14884 + v14859)
  t373 = (v14928 * v14483)
  t374 = (v14940 * v14920)
  t375 = extract<127:64>((zext<?>(v14940) * 0x53b86599aa4b1e3a))
  t376 = (v14943 + v14936)
  t377 = (v14942 + v8745)
  t378 = (v14947 + zext<?>(v14957))
  t379 = (v15006 + v15008)
  t380 = (v15010 + v11556)
  t381 = (v15032 + v14618)
  t382 = (v15050 - v15058)
  t383 = (v15134 - v15130)
  t384 = (v15144 + v15136)
  t385 = (v15199 + v15008)
  t386 = (v15289 + v15281)
  t387 = (v15410 * v13396)
  t388 = (v15446 + v15418)
  t389 = (v15462 + v15454)
  t390 = (v15464 + v13420)
  t391 = zext<?>(v15556)
  t392 = zext<?>(v15565)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2056)
  t408 = extract<55:48>(v2056)
  t409 = extract<47:40>(v2056)
  t410 = extract<39:32>(v2056)
  t411 = extract<31:24>(v2056)
  t412 = extract<23:16>(v2056)
  t413 = extract<15:8>(v2056)
  t414 = extract<63:56>(v2048)
  t415 = extract<55:48>(v2048)
  t416 = extract<47:40>(v2048)
  t417 = extract<39:32>(v2048)
  t418 = extract<31:24>(v2048)
  t419 = extract<23:16>(v2048)
  t420 = extract<15:8>(v2048)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v2055)
  t429 = extract<55:48>(v2055)
  t430 = extract<47:40>(v2055)
  t431 = extract<39:32>(v2055)
  t432 = extract<31:24>(v2055)
  t433 = extract<23:16>(v2055)
  t434 = extract<15:8>(v2055)
  t435 = extract<63:56>(v2054)
  t436 = extract<55:48>(v2054)
  t437 = extract<47:40>(v2054)
  t438 = extract<39:32>(v2054)
  t439 = extract<31:24>(v2054)
  t440 = extract<23:16>(v2054)
  t441 = extract<15:8>(v2054)
  t442 = extract<63:56>(v2051)
  t443 = extract<55:48>(v2051)
  t444 = extract<47:40>(v2051)
  t445 = extract<39:32>(v2051)
  t446 = extract<31:24>(v2051)
  t447 = extract<23:16>(v2051)
  t448 = extract<15:8>(v2051)
  t449 = extract<63:56>(v2247)
  t450 = extract<55:48>(v2247)
  t451 = extract<47:40>(v2247)
  t452 = extract<39:32>(v2247)
  t453 = extract<31:24>(v2247)
  t454 = extract<23:16>(v2247)
  t455 = extract<15:8>(v2247)
  t456 = extract<63:56>(v2058)
  t457 = extract<55:48>(v2058)
  t458 = extract<47:40>(v2058)
  t459 = extract<39:32>(v2058)
  t460 = extract<31:24>(v2058)
  t461 = extract<23:16>(v2058)
  t462 = extract<15:8>(v2058)
  t463 = extract<63:56>(v2053)
  t464 = extract<55:48>(v2053)
  t465 = extract<47:40>(v2053)
  t466 = extract<39:32>(v2053)
  t467 = extract<31:24>(v2053)
  t468 = extract<23:16>(v2053)
  t469 = extract<15:8>(v2053)
  t470 = extract<63:56>(v2057)
  t471 = extract<55:48>(v2057)
  t472 = extract<47:40>(v2057)
  t473 = extract<39:32>(v2057)
  t474 = extract<31:24>(v2057)
  t475 = extract<23:16>(v2057)
  t476 = extract<15:8>(v2057)
  t477 = extract<63:56>(v3785)
  t478 = extract<55:48>(v3785)
  t479 = extract<47:40>(v3785)
  t480 = extract<39:32>(v3785)
  t481 = extract<31:24>(v3785)
  t482 = extract<23:16>(v3785)
  t483 = extract<15:8>(v3785)
  t484 = extract<63:56>(v3802)
  t485 = extract<55:48>(v3802)
  t486 = extract<47:40>(v3802)
  t487 = extract<39:32>(v3802)
  t488 = extract<31:24>(v3802)
  t489 = extract<23:16>(v3802)
  t490 = extract<15:8>(v3802)
  t491 = (extract<31:0>(v3753) & 0x1)
  t492 = extract<63:56>(v4011)
  t493 = extract<55:48>(v4011)
  t494 = extract<47:40>(v4011)
  t495 = extract<39:32>(v4011)
  t496 = extract<31:24>(v4010)
  t497 = extract<23:16>(v4010)
  t498 = extract<15:8>(v4010)
  t499 = extract<63:56>(v3827)
  t500 = extract<55:48>(v3827)
  t501 = extract<47:40>(v3827)
  t502 = extract<39:32>(v3827)
  t503 = extract<31:24>(v3827)
  t504 = extract<23:16>(v3827)
  t505 = extract<15:8>(v3827)
  t506 = (v4129 - v4136)
  t507 = extract<63:56>(v4161)
  t508 = extract<55:48>(v4161)
  t509 = extract<47:40>(v4161)
  t510 = extract<39:32>(v4161)
  t511 = extract<31:24>(v4161)
  t512 = extract<23:16>(v4161)
  t513 = extract<15:8>(v4161)
  t514 = extract<63:56>(v4174)
  t515 = extract<55:48>(v4174)
  t516 = extract<47:40>(v4174)
  t517 = extract<39:32>(v4174)
  t518 = extract<31:24>(v4174)
  t519 = extract<23:16>(v4174)
  t520 = extract<15:8>(v4174)
  t521 = extract<63:56>(v4187)
  t522 = extract<55:48>(v4187)
  t523 = extract<47:40>(v4187)
  t524 = extract<39:32>(v4187)
  t525 = extract<31:24>(v4187)
  t526 = extract<23:16>(v4187)
  t527 = extract<15:8>(v4187)
  t528 = extract<63:56>(v4200)
  t529 = extract<55:48>(v4200)
  t530 = extract<47:40>(v4200)
  t531 = extract<39:32>(v4200)
  t532 = extract<31:24>(v4200)
  t533 = extract<23:16>(v4200)
  t534 = extract<15:8>(v4200)
  t535 = extract<63:56>(v4213)
  t536 = extract<55:48>(v4213)
  t537 = extract<47:40>(v4213)
  t538 = extract<39:32>(v4213)
  t539 = extract<31:24>(v4213)
  t540 = extract<23:16>(v4213)
  t541 = extract<15:8>(v4213)
  t542 = (0x1 & ((v4056 == 1) ? 0x1 : 0x0))
  t543 = zext<?>(v4315)
  t544 = (extract<31:0>(v4275) & v4316)
  t545 = extract<63:56>(v4320)
  t546 = extract<55:48>(v4320)
  t547 = extract<47:40>(v4320)
  t548 = extract<39:32>(v4320)
  t549 = extract<31:24>(v4319)
  t550 = extract<23:16>(v4319)
  t551 = extract<15:8>(v4319)
  t552 = extract<63:56>(v4349)
  t553 = extract<55:48>(v4349)
  t554 = extract<47:40>(v4349)
  t555 = extract<39:32>(v4349)
  t556 = extract<31:24>(v4349)
  t557 = extract<23:16>(v4349)
  t558 = extract<15:8>(v4349)
  t559 = extract<63:56>(v5644)
  t560 = extract<55:48>(v5644)
  t561 = extract<47:40>(v5644)
  t562 = extract<39:32>(v5644)
  t563 = extract<31:24>(v5644)
  t564 = extract<23:16>(v5644)
  t565 = extract<15:8>(v5644)
  t566 = extract<63:56>(v6484)
  t567 = extract<55:48>(v6484)
  t568 = extract<47:40>(v6484)
  t569 = extract<39:32>(v6484)
  t570 = extract<31:24>(v6484)
  t571 = extract<23:16>(v6484)
  t572 = extract<15:8>(v6484)
  t573 = extract<63:56>(v5788)
  t574 = extract<55:48>(v5788)
  t575 = extract<47:40>(v5788)
  t576 = extract<39:32>(v5788)
  t577 = extract<31:24>(v5788)
  t578 = extract<23:16>(v5788)
  t579 = extract<15:8>(v5788)
  t580 = extract<63:56>(v5868)
  t581 = extract<55:48>(v5868)
  t582 = extract<47:40>(v5868)
  t583 = extract<39:32>(v5868)
  t584 = extract<31:24>(v5868)
  t585 = extract<23:16>(v5868)
  t586 = extract<15:8>(v5868)
  t587 = extract<63:56>(v5946)
  t588 = extract<55:48>(v5946)
  t589 = extract<47:40>(v5946)
  t590 = extract<39:32>(v5946)
  t591 = extract<31:24>(v5946)
  t592 = extract<23:16>(v5946)
  t593 = extract<15:8>(v5946)
  t594 = extract<63:56>(v5995)
  t595 = extract<55:48>(v5995)
  t596 = extract<47:40>(v5995)
  t597 = extract<39:32>(v5995)
  t598 = extract<31:24>(v5995)
  t599 = extract<23:16>(v5995)
  t600 = extract<15:8>(v5995)
  t601 = extract<63:56>(v6228)
  t602 = extract<55:48>(v6228)
  t603 = extract<47:40>(v6228)
  t604 = extract<39:32>(v6228)
  t605 = extract<31:24>(v6228)
  t606 = extract<23:16>(v6228)
  t607 = extract<15:8>(v6228)
  t608 = extract<63:56>(v6594)
  t609 = extract<55:48>(v6594)
  t610 = extract<47:40>(v6594)
  t611 = extract<39:32>(v6594)
  t612 = extract<31:24>(v6594)
  t613 = extract<23:16>(v6594)
  t614 = extract<15:8>(v6594)
  t615 = extract<63:56>(v6862)
  t616 = extract<55:48>(v6862)
  t617 = extract<47:40>(v6862)
  t618 = extract<39:32>(v6862)
  t619 = extract<31:24>(v6862)
  t620 = extract<23:16>(v6862)
  t621 = extract<15:8>(v6862)
  t622 = extract<63:56>(v6905)
  t623 = extract<55:48>(v6905)
  t624 = extract<47:40>(v6905)
  t625 = extract<39:32>(v6905)
  t626 = extract<31:24>(v6905)
  t627 = extract<23:16>(v6905)
  t628 = extract<15:8>(v6905)
  t629 = extract<63:56>(v7043)
  t630 = extract<55:48>(v7043)
  t631 = extract<47:40>(v7043)
  t632 = extract<39:32>(v7043)
  t633 = extract<31:24>(v7043)
  t634 = extract<23:16>(v7043)
  t635 = extract<15:8>(v7043)
  t636 = extract<63:56>(v7070)
  t637 = extract<55:48>(v7070)
  t638 = extract<47:40>(v7070)
  t639 = extract<39:32>(v7070)
  t640 = extract<31:24>(v7070)
  t641 = extract<23:16>(v7070)
  t642 = extract<15:8>(v7070)
  t643 = extract<63:56>(v7083)
  t644 = extract<55:48>(v7083)
  t645 = extract<47:40>(v7083)
  t646 = extract<39:32>(v7083)
  t647 = extract<31:24>(v7083)
  t648 = extract<23:16>(v7083)
  t649 = extract<15:8>(v7083)
  t650 = extract<63:56>(v7263)
  t651 = extract<55:48>(v7263)
  t652 = extract<47:40>(v7263)
  t653 = extract<39:32>(v7263)
  t654 = extract<31:24>(v7263)
  t655 = extract<23:16>(v7263)
  t656 = extract<15:8>(v7263)
  t657 = extract<63:56>(v7282)
  t658 = extract<55:48>(v7282)
  t659 = extract<47:40>(v7282)
  t660 = extract<39:32>(v7282)
  t661 = extract<31:24>(v7282)
  t662 = extract<23:16>(v7282)
  t663 = extract<15:8>(v7282)
  t664 = extract<63:56>(v7308)
  t665 = extract<55:48>(v7308)
  t666 = extract<47:40>(v7308)
  t667 = extract<39:32>(v7308)
  t668 = extract<31:24>(v7308)
  t669 = extract<23:16>(v7308)
  t670 = extract<15:8>(v7308)
  t671 = extract<63:56>(v7321)
  t672 = extract<55:48>(v7321)
  t673 = extract<47:40>(v7321)
  t674 = extract<39:32>(v7321)
  t675 = extract<31:24>(v7321)
  t676 = extract<23:16>(v7321)
  t677 = extract<15:8>(v7321)
  t678 = extract<63:56>(v7334)
  t679 = extract<55:48>(v7334)
  t680 = extract<47:40>(v7334)
  t681 = extract<39:32>(v7334)
  t682 = extract<31:24>(v7334)
  t683 = extract<23:16>(v7334)
  t684 = extract<15:8>(v7334)
  t685 = extract<63:56>(v7347)
  t686 = extract<55:48>(v7347)
  t687 = extract<47:40>(v7347)
  t688 = extract<39:32>(v7347)
  t689 = extract<31:24>(v7347)
  t690 = extract<23:16>(v7347)
  t691 = extract<15:8>(v7347)
  t692 = extract<63:56>(v7373)
  t693 = extract<55:48>(v7373)
  t694 = extract<47:40>(v7373)
  t695 = extract<39:32>(v7373)
  t696 = extract<31:24>(v7373)
  t697 = extract<23:16>(v7373)
  t698 = extract<15:8>(v7373)
  t699 = extract<63:56>(v7386)
  t700 = extract<55:48>(v7386)
  t701 = extract<47:40>(v7386)
  t702 = extract<39:32>(v7386)
  t703 = extract<31:24>(v7386)
  t704 = extract<23:16>(v7386)
  t705 = extract<15:8>(v7386)
  t706 = extract<63:56>(v7438)
  t707 = extract<55:48>(v7438)
  t708 = extract<47:40>(v7438)
  t709 = extract<39:32>(v7438)
  t710 = extract<31:24>(v7438)
  t711 = extract<23:16>(v7438)
  t712 = extract<15:8>(v7438)
  t713 = extract<63:56>(v7477)
  t714 = extract<55:48>(v7477)
  t715 = extract<47:40>(v7477)
  t716 = extract<39:32>(v7477)
  t717 = extract<31:24>(v7477)
  t718 = extract<23:16>(v7477)
  t719 = extract<15:8>(v7477)
  t720 = extract<63:56>(v7490)
  t721 = extract<55:48>(v7490)
  t722 = extract<47:40>(v7490)
  t723 = extract<39:32>(v7490)
  t724 = extract<31:24>(v7490)
  t725 = extract<23:16>(v7490)
  t726 = extract<15:8>(v7490)
  t727 = (extract<31:0>(v7308) * 0x392c5e6d)
  t728 = (v8181 & 0x7ff)
  t729 = extract<63:56>(v8182)
  t730 = extract<55:48>(v8182)
  t731 = extract<47:40>(v8182)
  t732 = extract<39:32>(v8182)
  t733 = extract<31:24>(v8181)
  t734 = extract<23:16>(v8181)
  t735 = extract<15:8>(v8181)
  t736 = (v8181 >> 0xb)
  t737 = (v8271 & 0x7ff)
  t738 = (0x7ff & v8271)
  t739 = (v8271 << 0xb)
  t740 = (v8374 | v8241)
  t741 = (v8181 >> 0x16)
  t742 = (v8399 << 0x16)
  t743 = (v8382 & 0x3fffff)
  t744 = (v8572 | v8564)
  t745 = (0x89da5bfc - v8580)
  t746 = (v8599 + 0xea04e530)
  t747 = (v8608 + v8580)
  t748 = extract<31:24>(v8623)
  t749 = extract<23:16>(v8623)
  t750 = extract<15:8>(v8623)
  t751 = extract<63:56>(v10119)
  t752 = extract<55:48>(v10119)
  t753 = extract<47:40>(v10119)
  t754 = extract<39:32>(v10119)
  t755 = extract<31:24>(v10119)
  t756 = extract<23:16>(v10119)
  t757 = extract<15:8>(v10119)
  t758 = (v13091 - v13098)
  t759 = (v13165 - v13172)
  t760 = ((v13180 == 1) ? 0x1 : 0x0)
  t761 = (v13239 - v13246)
  t762 = ((v13254 == 1) ? 0x1 : 0x0)
  t763 = ((((v13180 == 1) ? 0x1 : 0x0) & ((v13106 == 1) ? 0x1 : 0x0)) & ((v13254 == 1) ? 0x1 : 0x0))
  t764 = zext<?>(v13391)
  t765 = (v13392 & 0x1)
  t766 = extract<63:56>(v13396)
  t767 = extract<55:48>(v13396)
  t768 = extract<47:40>(v13396)
  t769 = extract<39:32>(v13396)
  t770 = extract<31:24>(v13395)
  t771 = extract<23:16>(v13395)
  t772 = extract<15:8>(v13395)
  t773 = extract<63:56>(v13420)
  t774 = extract<55:48>(v13420)
  t775 = extract<47:40>(v13420)
  t776 = extract<39:32>(v13420)
  t777 = extract<31:24>(v13420)
  t778 = extract<23:16>(v13420)
  t779 = extract<15:8>(v13420)
  t780 = extract<63:56>(v13428)
  t781 = extract<55:48>(v13428)
  t782 = extract<47:40>(v13428)
  t783 = extract<39:32>(v13428)
  t784 = extract<31:24>(v13428)
  t785 = extract<23:16>(v13428)
  t786 = extract<15:8>(v13428)
  t787 = extract<63:56>(v13562)
  t788 = extract<55:48>(v13562)
  t789 = extract<47:40>(v13562)
  t790 = extract<39:32>(v13562)
  t791 = extract<31:24>(v13562)
  t792 = extract<23:16>(v13562)
  t793 = extract<15:8>(v13562)
  t794 = extract<63:56>(v13660)
  t795 = extract<55:48>(v13660)
  t796 = extract<47:40>(v13660)
  t797 = extract<39:32>(v13660)
  t798 = extract<31:24>(v13660)
  t799 = extract<23:16>(v13660)
  t800 = extract<15:8>(v13660)
  t801 = extract<63:56>(v13709)
  t802 = extract<55:48>(v13709)
  t803 = extract<47:40>(v13709)
  t804 = extract<39:32>(v13709)
  t805 = extract<31:24>(v13709)
  t806 = extract<23:16>(v13709)
  t807 = extract<15:8>(v13709)
  t808 = (0xc19212fb * v8181)
  t809 = (v13747 + 0x12eaf8d3)
  t810 = (v13761 + 0xe84c717c)
  t811 = extract<63:56>(v13965)
  t812 = extract<55:48>(v13965)
  t813 = extract<47:40>(v13965)
  t814 = extract<39:32>(v13965)
  t815 = extract<31:24>(v13965)
  t816 = extract<23:16>(v13965)
  t817 = extract<15:8>(v13965)
  t818 = extract<63:56>(v14042)
  t819 = extract<55:48>(v14042)
  t820 = extract<47:40>(v14042)
  t821 = extract<39:32>(v14042)
  t822 = extract<31:24>(v14042)
  t823 = extract<23:16>(v14042)
  t824 = extract<15:8>(v14042)
  t825 = extract<63:56>(v14061)
  t826 = extract<55:48>(v14061)
  t827 = extract<47:40>(v14061)
  t828 = extract<39:32>(v14061)
  t829 = extract<31:24>(v14061)
  t830 = extract<23:16>(v14061)
  t831 = extract<15:8>(v14061)
  t832 = extract<63:56>(v14131)
  t833 = extract<55:48>(v14131)
  t834 = extract<47:40>(v14131)
  t835 = extract<39:32>(v14131)
  t836 = extract<31:24>(v14131)
  t837 = extract<23:16>(v14131)
  t838 = extract<15:8>(v14131)
  t839 = extract<63:56>(v14208)
  t840 = extract<55:48>(v14208)
  t841 = extract<47:40>(v14208)
  t842 = extract<39:32>(v14208)
  t843 = extract<31:24>(v14208)
  t844 = extract<23:16>(v14208)
  t845 = extract<15:8>(v14208)
  t846 = extract<63:56>(v14243)
  t847 = extract<55:48>(v14243)
  t848 = extract<47:40>(v14243)
  t849 = extract<39:32>(v14243)
  t850 = extract<31:24>(v14243)
  t851 = extract<23:16>(v14243)
  t852 = extract<15:8>(v14243)
  t853 = extract<63:56>(v14278)
  t854 = extract<55:48>(v14278)
  t855 = extract<47:40>(v14278)
  t856 = extract<39:32>(v14278)
  t857 = extract<31:24>(v14278)
  t858 = extract<23:16>(v14278)
  t859 = extract<15:8>(v14278)
  t860 = extract<63:56>(v14311)
  t861 = extract<55:48>(v14311)
  t862 = extract<47:40>(v14311)
  t863 = extract<39:32>(v14311)
  t864 = extract<31:24>(v14311)
  t865 = extract<23:16>(v14311)
  t866 = extract<15:8>(v14311)
  t867 = extract<31:0>(v14376)
  t868 = ((((v13254 == 1) ? 0x1 : 0x0) & ((v13180 == 1) ? 0x1 : 0x0)) & ((v13106 == 1) ? 0x1 : 0x0))
  t869 = zext<?>(v14395)
  t870 = (v14396 & 0x1)
  t871 = (v14399 | 0x1)
  t872 = extract<63:56>(v14509)
  t873 = extract<55:48>(v14509)
  t874 = extract<47:40>(v14509)
  t875 = extract<39:32>(v14509)
  t876 = extract<31:24>(v14509)
  t877 = extract<23:16>(v14509)
  t878 = extract<15:8>(v14509)
  t879 = extract<63:56>(v14517)
  t880 = extract<55:48>(v14517)
  t881 = extract<47:40>(v14517)
  t882 = extract<39:32>(v14517)
  t883 = extract<31:24>(v14517)
  t884 = extract<23:16>(v14517)
  t885 = extract<15:8>(v14517)
  t886 = extract<31:0>(v14628)
  t887 = (v14630 >> 0x6)
  t888 = (v14633 & 0x1)
  t889 = extract<63:56>(v14777)
  t890 = extract<55:48>(v14777)
  t891 = extract<47:40>(v14777)
  t892 = extract<39:32>(v14777)
  t893 = extract<31:24>(v14777)
  t894 = extract<23:16>(v14777)
  t895 = extract<15:8>(v14777)
  t896 = extract<63:56>(v14888)
  t897 = extract<55:48>(v14888)
  t898 = extract<47:40>(v14888)
  t899 = extract<39:32>(v14888)
  t900 = extract<31:24>(v14888)
  t901 = extract<23:16>(v14888)
  t902 = extract<15:8>(v14888)
  t903 = extract<63:56>(v14955)
  t904 = extract<55:48>(v14955)
  t905 = extract<47:40>(v14955)
  t906 = extract<39:32>(v14955)
  t907 = extract<31:24>(v14955)
  t908 = extract<23:16>(v14955)
  t909 = extract<15:8>(v14955)
  t910 = extract<63:56>(v14963)
  t911 = extract<55:48>(v14963)
  t912 = extract<47:40>(v14963)
  t913 = extract<39:32>(v14963)
  t914 = extract<31:24>(v14963)
  t915 = extract<23:16>(v14963)
  t916 = extract<15:8>(v14963)
  t917 = extract<63:56>(v15303)
  t918 = extract<55:48>(v15303)
  t919 = extract<47:40>(v15303)
  t920 = extract<39:32>(v15303)
  t921 = extract<31:24>(v15303)
  t922 = extract<23:16>(v15303)
  t923 = extract<15:8>(v15303)
  t924 = concat(v14537, v14538, v14539, v14540, v14541, v14542, v14543, v14544, v14526, v14527, v14528, v14529, v14530, v14531, v14532, v14533)
  t925 = concat(v14994, v14995, v14996, v14997, v14998, v14999, v15000, v15001, v14983, v14984, v14985, v14986, v14987, v14988, v14989, v14990)
  t926 = extract<7:0>(v15561)
  t927 = (0x2 * extract<7:0>(v15561))
  t928 = (0x3 * extract<7:0>(v15561))
  t929 = (0x4 * extract<7:0>(v15561))
  t930 = (0x5 * extract<7:0>(v15561))
  t931 = (0x6 * extract<7:0>(v15561))
  t932 = (0x7 * extract<7:0>(v15561))
  t933 = (0x8 * extract<7:0>(v15561))
  t934 = (0x9 * extract<7:0>(v15561))
  t935 = (0xa * extract<7:0>(v15561))
  t936 = (0xb * extract<7:0>(v15561))
  t937 = (0xc * extract<7:0>(v15561))
  t938 = (0xd * extract<7:0>(v15561))
  t939 = (0xe * extract<7:0>(v15561))
  t940 = (0xf * extract<7:0>(v15561))
  t941 = (0x10 * extract<7:0>(v15561))
  t942 = (0x11 * extract<7:0>(v15561))
  t943 = (0x12 * extract<7:0>(v15561))
  t944 = (0x13 * extract<7:0>(v15561))
  t945 = (0x14 * extract<7:0>(v15561))
  t946 = (0x15 * extract<7:0>(v15561))
  t947 = (0x16 * extract<7:0>(v15561))
  t948 = (0x17 * extract<7:0>(v15561))
  t949 = (0x18 * extract<7:0>(v15561))
  t950 = (0x19 * extract<7:0>(v15561))
  t951 = (0x1a * extract<7:0>(v15561))
  t952 = (0x1b * extract<7:0>(v15561))
  t953 = (0x1c * extract<7:0>(v15561))
  t954 = (0x1d * extract<7:0>(v15561))
  t955 = (0x1e * extract<7:0>(v15561))
  t956 = (0x1f * extract<7:0>(v15561))
  t957 = (0x20 * extract<7:0>(v15561))
  t958 = (0x21 * extract<7:0>(v15561))
  t959 = (0x22 * extract<7:0>(v15561))
  t960 = (0x23 * extract<7:0>(v15561))
  t961 = (0x24 * extract<7:0>(v15561))
  t962 = (0x25 * extract<7:0>(v15561))
  t963 = (0x26 * extract<7:0>(v15561))
  t964 = (0x27 * extract<7:0>(v15561))
  t965 = (0x28 * extract<7:0>(v15561))
  t966 = (0x29 * extract<7:0>(v15561))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a6f273: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806c240e: mov rbp, rsp
    rbp = v2783;

    // 0x1806c2418: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1806c242c: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1806c248f: mov rsi, rcx
    rsi = v2910;

    // 0x1806c24a2: imul rdi, rax
    rdi = v2930;

    // 0x1806c24bd: mov rsi, rcx
    rsi = v2910;

    // 0x1806c24d0: imul rdi, rax
    rdi = v2990;

    // 0x1806c24f7: imul rsi, rax
    rsi = v3037;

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
    r8 = v4849;

    // 0x1806c2b07: mov r10, r12
    r10 = v3476;

    // 0x1806c2b0a: xor r10, rsi
    r10 = t95;

    // 0x1806c2b0d: imul r10, rsi
    r10 = t96;

    // 0x1806c2b11: mov rcx, r10
    rcx = v4876;

    // 0x1806c2b14: shr rcx, 0x3c
    rcx = t97;

    // 0x1806c2b18: mov rdx, r10
    rdx = v4876;

    // 0x1806c2b1b: shr rdx, 0x20
    rdx = t98;

    // 0x1806c2b1f: shr rdx, cl
    rdx = t99;

    // 0x1806c2b2c: add r9, r8
    r9 = t100;

    // 0x1806c2b2f: xor rdx, r10
    rdx = t101;

    // 0x1806c2b32: imul rdx, rsi
    rdx = t102;

    // 0x1806c2b40: mov r10, r12
    r10 = v3476;

    // 0x1806c2b43: xor r10, rsi
    r10 = t103;

    // 0x1806c2b46: imul r10, rsi
    r10 = t104;

    // 0x1806c2b4a: mov rcx, r10
    rcx = v4937;

    // 0x1806c2b4d: shr rcx, 0x3c
    rcx = t105;

    // 0x1806c2b51: mov r8, r10
    r8 = v4937;

    // 0x1806c2b54: shr r8, 0x20
    r8 = t106;

    // 0x1806c2b58: shr r8, cl
    r8 = t107;

    // 0x1806c2b5b: xor r8, r10
    r8 = t108;

    // 0x1806c2b5e: imul r8, rsi
    r8 = t109;

    // 0x1806c2b62: xor r8, rdx
    r8 = t110;

    // 0x1806c2b6f: mov rbx, r12
    rbx = v3476;

    // 0x1806c2b72: xor rbx, r10
    rbx = t111;

    // 0x1806c2b75: imul rbx, r10
    rbx = t112;

    // 0x1806c2b79: mov rcx, rbx
    rcx = v4995;

    // 0x1806c2b7c: shr rcx, 0x3c
    rcx = t113;

    // 0x1806c2b80: mov rsi, rbx
    rsi = v4995;

    // 0x1806c2b83: shr rsi, 0x20
    rsi = t114;

    // 0x1806c2b87: shr rsi, cl
    rsi = t115;

    // 0x1806c2b94: xor r14, r8
    r14 = t116;

    // 0x1806c2b97: xor rsi, rbx
    rsi = t117;

    // 0x1806c2b9a: imul rsi, r10
    rsi = t118;

    // 0x1806c2b9e: xor rsi, rdx
    rsi = t119;

    // 0x1806c2bab: xor r12, r8
    r12 = t120;

    // 0x1806c2bae: imul r12, r8
    r12 = t121;

    // 0x1806c2bb2: mov rcx, r12
    rcx = v5060;

    // 0x1806c2bb5: shr rcx, 0x3c
    rcx = t122;

    // 0x1806c2bb9: mov r10, r12
    r10 = v5060;

    // 0x1806c2bbc: shr r10, 0x20
    r10 = t123;

    // 0x1806c2bc0: shr r10, cl
    r10 = t124;

    // 0x1806c2bcd: xor rcx, rsi
    rcx = t125;

    // 0x1806c2bd0: or rcx, r14
    rcx = t126;

    // 0x1806c2bd3: xor r10, r12
    r10 = t127;

    // 0x1806c2bd6: imul r10, r8
    r10 = t128;

    // 0x1806c2bda: xor r10, rdx
    r10 = t129;

    // 0x1806c2be7: xor rax, r10
    rax = t130;

    // 0x1806c2bf1: or rax, rcx
    rax = t131;

    // 0x1806c2bf4: setne r12b
    r12 = t132;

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

    // 0x1806c2cab: add rbx, r15
    rbx = v4399;

    // 0x1806c2cb8: sub rdx, rbx
    rdx = t133;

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
    rax = t134;

    // 0x1806c2d68: sub rax, r11
    rax = v5559;

    // 0x1806c2d6b: sub rax, r9
    rax = v5567;

    // 0x1806c2d6e: sub rax, rdx
    rax = v5575;

    // 0x1806c2d7b: add rcx, rax
    rcx = t135;

    // 0x1806c2d7e: add rbx, qword ptr [rbp - 0x68]
    rbx = t136;

    // 0x1806c2d82: add rbx, rdx
    rbx = v5601;

    // 0x1806c2d8f: add rax, rbx
    rax = t137;

    // 0x1806c2d92: mov r10, r8
    r10 = v5488;

    // 0x1806c2d9d: add rax, rcx
    rax = v5619;

    // 0x1806c2dbf: xor rcx, qword ptr [rbp - 0x30]
    rcx = t138;

    // 0x1806c2dc3: mov r9, qword ptr [rbp - 0x50]
    r9 = v4320;

    // 0x1806c2dc7: mov rax, r9
    rax = v5689;

    // 0x1806c2dca: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4161;

    // 0x1806c2dce: imul rax, rdi
    rax = t139;

    // 0x1806c2ddc: imul rdx, rax
    rdx = t140;

    // 0x1806c2de0: add rdx, rdi
    rdx = t141;

    // 0x1806c2de3: sub rcx, rdi
    rcx = t142;

    // 0x1806c2df0: imul r8, rax
    r8 = t143;

    // 0x1806c2df4: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4771;

    // 0x1806c2df8: or rdi, qword ptr [rbp - 0x28]
    rdi = v4622;

    // 0x1806c2dfc: add rcx, r8
    rcx = t144;

    // 0x1806c2e03: add rdx, rcx
    rdx = v5705;

    // 0x1806c2e06: sub r8, rcx
    r8 = v5723;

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
    rcx = t145;

    // 0x1806c2e35: imul rdx, rcx
    rdx = t146;

    // 0x1806c2e39: add rdx, r9
    rdx = t147;

    // 0x1806c2e3c: mov r10, qword ptr [rbp - 0x70]
    r10 = v4256;

    // 0x1806c2e40: sub r10, r9
    r10 = t148;

    // 0x1806c2e4d: imul r11, rcx
    r11 = t149;

    // 0x1806c2e51: add r10, r11
    r10 = t150;

    // 0x1806c2e58: add rdx, r10
    rdx = v5812;

    // 0x1806c2e5b: sub r11, r10
    r11 = v5832;

    // 0x1806c2e62: add r11, rdx
    r11 = v5848;

    // 0x1806c2e65: mov rcx, rax
    rcx = v5796;

    // 0x1806c2e68: mov r10, rax
    r10 = v5796;

    // 0x1806c2e6b: mov rax, qword ptr [rbp - 0x90]
    rax = v4187;

    // 0x1806c2e72: imul rcx, rax
    rcx = t151;

    // 0x1806c2e80: imul rdx, rcx
    rdx = t152;

    // 0x1806c2e84: add rdx, rax
    rdx = t153;

    // 0x1806c2e87: sub rsi, rax
    rsi = t154;

    // 0x1806c2e94: imul r9, rcx
    r9 = t155;

    // 0x1806c2e98: add rsi, r9
    rsi = t156;

    // 0x1806c2e9f: add rdx, rsi
    rdx = v5892;

    // 0x1806c2ea2: sub r9, rsi
    r9 = v5910;

    // 0x1806c2ea9: add r9, rdx
    r9 = v5926;

    // 0x1806c2eac: mov rax, qword ptr [rbp - 0xa0]
    rax = v4200;

    // 0x1806c2eb3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4239;

    // 0x1806c2eba: sub rax, rcx
    rax = t157;

    // 0x1806c2ebd: or rdi, rbx
    rdi = v5775;

    // 0x1806c2ec0: mov r14, qword ptr [rbp - 0x60]
    r14 = v4011;

    // 0x1806c2ec4: mov r15, r14
    r15 = v5973;

    // 0x1806c2ec7: or r15, r10
    r15 = t158;

    // 0x1806c2eca: or r15, rdi
    r15 = v5977;

    // 0x1806c2ecd: imul r15, rax
    r15 = t159;

    // 0x1806c2ed1: add r15, rcx
    r15 = t160;

    // 0x1806c2ede: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3802;

    // 0x1806c2ee5: imul rax, rbx
    rax = t161;

    // 0x1806c2ef3: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3827;

    // 0x1806c2efa: mov r10, r12
    r10 = v6013;

    // 0x1806c2efd: xor r10, rcx
    r10 = t162;

    // 0x1806c2f00: imul r10, rcx
    r10 = t163;

    // 0x1806c2f04: mov rcx, r10
    rcx = v6024;

    // 0x1806c2f07: shr rcx, 0x3c
    rcx = t164;

    // 0x1806c2f0b: mov r13, r10
    r13 = v6024;

    // 0x1806c2f0e: shr r13, 0x20
    r13 = t165;

    // 0x1806c2f12: shr r13, cl
    r13 = t166;

    // 0x1806c2f1f: add rsi, rax
    rsi = t167;

    // 0x1806c2f2c: mov rax, r12
    rax = v6013;

    // 0x1806c2f2f: xor rax, rdx
    rax = t168;

    // 0x1806c2f32: imul rax, rdx
    rax = t169;

    // 0x1806c2f36: mov rcx, rax
    rcx = v6074;

    // 0x1806c2f39: shr rcx, 0x3c
    rcx = t170;

    // 0x1806c2f3d: mov r12, rax
    r12 = v6074;

    // 0x1806c2f40: shr r12, 0x20
    r12 = t171;

    // 0x1806c2f44: shr r12, cl
    r12 = t172;

    // 0x1806c2f47: xor r13, r10
    r13 = t173;

    // 0x1806c2f54: imul r13, rcx
    r13 = t174;

    // 0x1806c2f58: xor r12, rax
    r12 = t175;

    // 0x1806c2f5b: imul r12, rdx
    r12 = t176;

    // 0x1806c2f5f: xor r12, r13
    r12 = t177;

    // 0x1806c2f6c: xor rax, r12
    rax = t178;

    // 0x1806c2f79: mov r10, rbx
    r10 = v6005;

    // 0x1806c2f7c: imul r10, rcx
    r10 = t179;

    // 0x1806c2f83: imul rcx, rax
    rcx = t180;

    // 0x1806c2f87: imul rsi, r14
    rsi = t181;

    // 0x1806c2f8b: sub r10, rsi
    r10 = t182;

    // 0x1806c2f8e: add r10, rcx
    r10 = t183;

    // 0x1806c2f9b: add rdx, r10
    rdx = t184;

    // 0x1806c2f9e: mov r14, qword ptr [rbp - 0x50]
    r14 = v4320;

    // 0x1806c2fa2: imul rdx, r14
    rdx = t185;

    // 0x1806c2fa6: add rdx, rsi
    rdx = t186;

    // 0x1806c2fa9: mov rax, rbx
    rax = v6005;

    // 0x1806c2fac: add rax, rdx
    rax = t187;

    // 0x1806c2faf: neg rdx
    rdx = t188;

    // 0x1806c2fb6: add rdx, rax
    rdx = v6208;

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
    rax = v6581;

    // 0x1806c30f6: imul rax, rdi
    rax = v6460;

    // 0x1806c30fa: add rax, r10
    rax = v6590;

    // 0x1806c310f: mov r12, qword ptr [rbp - 0x60]
    r12 = v4011;

    // 0x1806c3113: imul rax, r12
    rax = t189;

    // 0x1806c3121: imul r12, rcx
    r12 = t190;

    // 0x1806c312f: add rcx, r12
    rcx = t191;

    // 0x1806c3132: imul rcx, r14
    rcx = t192;

    // 0x1806c3136: sub r12, rcx
    r12 = t193;

    // 0x1806c3143: add rdx, r12
    rdx = t194;

    // 0x1806c314b: sub r12, rdx
    r12 = v6641;

    // 0x1806c3158: add rsi, r12
    rsi = t195;

    // 0x1806c316a: imul r10, r14
    r10 = t196;

    // 0x1806c316e: mov r13, r14
    r13 = v6192;

    // 0x1806c3171: mov r14, qword ptr [rbp - 0x68]
    r14 = v4148;

    // 0x1806c3175: add r10, r14
    r10 = t197;

    // 0x1806c3182: add r9, r10
    r9 = t198;

    // 0x1806c3185: mov r8, qword ptr [rbp - 0x48]
    r8 = v5341;

    // 0x1806c318d: sub r12, rsi
    r12 = v6663;

    // 0x1806c319a: add rdi, r12
    rdi = t199;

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
    r10 = t200;

    // 0x1806c31f6: sub r10, r9
    r10 = v6808;

    // 0x1806c3203: add r8, r10
    r8 = t201;

    // 0x1806c3210: imul r10, r13
    r10 = t202;

    // 0x1806c3214: add r9, r10
    r9 = v6836;

    // 0x1806c3221: add r10, r9
    r10 = t203;

    // 0x1806c3228: add r10, r8
    r10 = v6850;

    // 0x1806c323f: add r8, qword ptr [rbp - 0xe0]
    r8 = t204;

    // 0x1806c3246: imul r8, r13
    r8 = t205;

    // 0x1806c3254: add r9, r8
    r9 = t206;

    // 0x1806c3272: sub r12, rdi
    r12 = v6719;

    // 0x1806c327f: add r8, r12
    r8 = t207;

    // 0x1806c3286: add rax, qword ptr [rbp - 0xf0]
    rax = t208;

    // 0x1806c328d: add rax, rcx
    rax = t209;

    // 0x1806c3290: add rax, rdx
    rax = v6975;

    // 0x1806c3293: add rax, rsi
    rax = v6983;

    // 0x1806c3296: add rax, rdi
    rax = v6991;

    // 0x1806c3299: add rax, r8
    rax = v6999;

    // 0x1806c32a6: add rcx, rax
    rcx = t210;

    // 0x1806c32a9: add rcx, qword ptr [rbp - 0x18]
    rcx = t211;

    // 0x1806c32ad: mov r12, r11
    r12 = v6795;

    // 0x1806c32b7: pop rbp
    rbp = v2057;

    // 0x1810a1139: mov rbp, rsp
    rbp = v7048;

    // 0x1810a1143: mov rax, qword ptr [r12]
    rax = v6484;

    // 0x1810a114e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810a115a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1810a1162: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v6926;

    // 0x1810a11aa: mov rdx, r13
    rdx = v7155;

    // 0x1810a11c1: imul rax, r15
    rax = v7186;

    // 0x1810a11d9: mov rdi, rdx
    rdi = v7219;

    // 0x1810a11f4: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5946;

    // 0x1810a11fc: add rdx, rcx
    rdx = t212;

    // 0x1810a1206: mov rcx, qword ptr [r12 + 0x38]
    rcx = v5788;

    // 0x1810a1212: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1810a121e: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5868;

    // 0x1810a122a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1810a1239: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1810a1248: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6228;

    // 0x1810a1257: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v6435;

    // 0x1810a1266: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6594;

    // 0x1810a1275: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1810a12a2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6787;

    // 0x1810a12b1: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1810a12de: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6862;

    // 0x1810a12ed: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v6905;

    // 0x1810a1321: mov r10, r9
    r10 = v7503;

    // 0x1810a1328: mov rdx, rdi
    rdx = v7507;

    // 0x1810a134e: or rax, r8
    rax = v7589;

    // 0x1810a1358: mov r8, rdi
    r8 = v7507;

    // 0x1810a1392: or rax, r9
    rax = v7677;

    // 0x1810a139c: mov r9, r11
    r9 = v7700;

    // 0x1810a139f: sub r9, rax
    r9 = v7702;

    // 0x1810a13a2: mov r14, r15
    r14 = v7151;

    // 0x1810a13a5: imul r9, r15
    r9 = v7704;

    // 0x1810a13bb: mov r15, qword ptr [rbp - 0x28]
    r15 = v7098;

    // 0x1810a13e6: imul r10, r14
    r10 = v7752;

    // 0x1810a13ea: mov r13, r14
    r13 = v7712;

    // 0x1810a13f1: mov r14, qword ptr [rbp - 0x18]
    r14 = v7096;

    // 0x1810a1408: mov r9, rax
    r9 = v7802;

    // 0x1810a1422: or rdi, rdx
    rdi = v7865;

    // 0x1810a1458: or rdi, rax
    rdi = v7944;

    // 0x1810a145b: sub r11, rdi
    r11 = v7700;

    // 0x1810a145e: mov rax, r11
    rax = v7967;

    // 0x1810a1461: imul rax, r13
    rax = v7975;

    // 0x1810a1490: mov rsi, rdx
    rsi = v8028;

    // 0x1810a14c2: mov rcx, rdx
    rcx = v8073;

    // 0x1810a14c5: sub rcx, rdi
    rcx = v8092;

    // 0x1810a14cf: lea r12, [rax + rdi]
    r12 = v7977;

    // 0x1810a14d6: imul rcx, rsi
    rcx = v8115;

    // 0x1810a14fa: imul ecx, dword ptr [rbp - 0x100], 0x392c5e6d
    rcx = t213;

    // 0x1810a1504: mov r15, qword ptr [rbp - 0x20]
    r15 = v7718;

    // 0x1810a150e: lea r13d, [r15 + rcx]
    r13 = t213;

    // 0x1810a1512: mov edx, r13d
    rdx = t213;

    // 0x1810a1515: sub r13d, r14d
    r13 = t213;

    // 0x1810a1518: sub r13d, r14d
    r13 = t213;

    // 0x1810a151b: imul r11, rsi
    r11 = v8173;

    // 0x1810a1524: mov r9d, ecx
    r9 = t213;

    // 0x1810a1527: and r9d, ebx
    r9 = t214;

    // 0x1810a152a: and edx, ebx
    rdx = t215;

    // 0x1810a152c: and r13d, ebx
    r13 = t216;

    // 0x1810a1536: mov eax, ecx
    rax = t213;

    // 0x1810a153f: shr eax, 0xb
    rax = t217;

    // 0x1810a1542: lea esi, [r10 + rax]
    rsi = t217;

    // 0x1810a1546: and eax, ebx
    rax = t218;

    // 0x1810a1564: add esi, edi
    rsi = t217;

    // 0x1810a1566: mov edx, esi
    rdx = t217;

    // 0x1810a1568: and edx, ebx
    rdx = t219;

    // 0x1810a156a: sub esi, r8d
    rsi = t217;

    // 0x1810a156d: sub esi, r9d
    rsi = t217;

    // 0x1810a1570: and ebx, esi
    rbx = t220;

    // 0x1810a1572: shl esi, 0xb
    rsi = t221;

    // 0x1810a1575: or esi, r13d
    rsi = t222;

    // 0x1810a157c: mov r13d, ecx
    r13 = t213;

    // 0x1810a157f: shr r13d, 0x16
    r13 = t223;

    // 0x1810a15c4: add r13d, r15d
    r13 = t223;

    // 0x1810a15c7: add r13d, eax
    r13 = t223;

    // 0x1810a15ca: sub r13d, edx
    r13 = t223;

    // 0x1810a15cd: shl r13d, 0x16
    r13 = t224;

    // 0x1810a15d1: and esi, 0x3fffff
    rsi = t225;

    // 0x1810a15d7: or esi, r13d
    rsi = t226;

    // 0x1810a15da: mov r15, qword ptr [rbp - 0x28]
    r15 = v7098;

    // 0x1810a15e6: sub eax, esi
    rax = t227;

    // 0x1810a15e8: add eax, 0xea04e530
    rax = t228;

    // 0x1810a15ed: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8028;

    // 0x1810a15f1: imul eax, edi
    rax = t228;

    // 0x1810a15f4: add eax, esi
    rax = t229;

    // 0x1810a1607: mov r8, qword ptr [rbp - 0x10]
    r8 = v7155;

    // 0x1810a160b: mov rcx, r8
    rcx = v8648;

    // 0x1810a1627: imul rdx, rcx
    rdx = v8662;

    // 0x1810a162b: mov rsi, rcx
    rsi = v8679;

    // 0x1810a1635: mov r13, qword ptr [rbp - 0x18]
    r13 = v7096;

    // 0x1810a169e: mov rcx, r8
    rcx = v8648;

    // 0x1810a16b1: imul rdx, rsi
    rdx = v8831;

    // 0x1810a16de: mov rcx, r13
    rcx = v8698;

    // 0x1810a16e1: mov rbx, r13
    rbx = v8698;

    // 0x1810a16ea: mov rsi, rcx
    rsi = v8895;

    // 0x1810a1716: mov rdx, rcx
    rdx = v8925;

    // 0x1810a1719: mov r10, rcx
    r10 = v8925;

    // 0x1810a171c: xor rdx, rax
    rdx = v8929;

    // 0x1810a1723: mov rcx, rdx
    rcx = v8942;

    // 0x1810a172a: mov r9, rdx
    r9 = v8942;

    // 0x1810a173e: mov r8, r10
    r8 = v8933;

    // 0x1810a1741: xor r8, rdi
    r8 = v8971;

    // 0x1810a1748: mov rcx, r8
    rcx = v8982;

    // 0x1810a174f: mov r11, r8
    r11 = v8982;

    // 0x1810a1785: mov rdi, r10
    rdi = v8933;

    // 0x1810a1788: xor rdi, rax
    rdi = v9049;

    // 0x1810a178f: mov rcx, rdi
    rcx = v9071;

    // 0x1810a1796: mov r8, rdi
    r8 = v9071;

    // 0x1810a17cd: mov rdi, r10
    rdi = v8933;

    // 0x1810a17d0: xor rdi, rdx
    rdi = v9154;

    // 0x1810a17d7: mov rcx, rdi
    rcx = v9165;

    // 0x1810a17de: mov r8, rdi
    r8 = v9165;

    // 0x1810a1840: mov r9, rbx
    r9 = v8893;

    // 0x1810a1866: mov r12, qword ptr [rbp - 0x30]
    r12 = v7712;

    // 0x1810a186a: imul rdi, r12
    rdi = v9290;

    // 0x1810a1879: mov rbx, rsi
    rbx = v8911;

    // 0x1810a187c: sub rsi, r13
    rsi = v8911;

    // 0x1810a1886: imul rdx, r12
    rdx = v9366;

    // 0x1810a1894: mov r10, rsi
    r10 = v9380;

    // 0x1810a189b: sub r10, r13
    r10 = v9388;

    // 0x1810a18a5: mov r11, r10
    r11 = v9401;

    // 0x1810a18ab: lea rcx, [r14 + r13]
    rcx = v8889;

    // 0x1810a18b6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8028;

    // 0x1810a18ba: imul r11, rcx
    r11 = v9422;

    // 0x1810a18cc: mov rdi, r15
    rdi = v8588;

    // 0x1810a18d2: mov r11, qword ptr [rbp - 0x10]
    r11 = v7155;

    // 0x1810a18e6: mov r13, qword ptr [rbp - 0xc8]
    r13 = v8679;

    // 0x1810a18ed: imul r14, r13
    r14 = v9491;

    // 0x1810a1960: sub rbx, rdx
    rbx = v9345;

    // 0x1810a196d: imul r11, r12
    r11 = v9636;

    // 0x1810a1971: sub rsi, rdx
    rsi = v9380;

    // 0x1810a1978: mov r14, rsi
    r14 = v9648;

    // 0x1810a1985: lea r9, [rdx + rsi]
    r9 = v9677;

    // 0x1810a1990: imul r14, rcx
    r14 = v9669;

    // 0x1810a19a5: mov r12, qword ptr [rbp - 0x10]
    r12 = v7155;

    // 0x1810a19a9: mov r11, r12
    r11 = v9724;

    // 0x1810a19bc: imul r14, r13
    r14 = v9738;

    // 0x1810a19c0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7096;

    // 0x1810a19e7: mov r11, r12
    r11 = v9724;

    // 0x1810a19fa: imul r14, r13
    r14 = v9793;

    // 0x1810a1a0e: mov rax, qword ptr [r11 + rax]
    rax = v9322;

    // 0x1810a1a26: mov r11, r12
    r11 = v9724;

    // 0x1810a1a39: imul r14, r13
    r14 = v9857;

    // 0x1810a1a4d: mov rax, qword ptr [r11 + rax]
    rax = v9322;

    // 0x1810a1a65: mov r11, r12
    r11 = v9724;

    // 0x1810a1a78: imul r14, r13
    r14 = v9921;

    // 0x1810a1a8c: mov rax, qword ptr [r11 + rax]
    rax = v9322;

    // 0x1810a1aa4: mov r11, r12
    r11 = v9724;

    // 0x1810a1ab7: imul r14, r13
    r14 = v9985;

    // 0x1810a1acb: mov rax, qword ptr [r11 + rax]
    rax = v9322;

    // 0x1810a1ae3: mov r11, r12
    r11 = v9724;

    // 0x1810a1af6: imul r14, r13
    r14 = v10049;

    // 0x1810a1b0a: mov rax, qword ptr [r11 + rax]
    rax = v9322;

    // 0x1810a1b33: imul r14, r13
    r14 = v10111;

    // 0x1810a1b41: imul rsi, qword ptr [rbp - 0x108]
    rsi = t230;

    // 0x1810a1b53: add r11, rsi
    r11 = t231;

    // 0x1810a1b56: sub r11, r14
    r11 = t232;

    // 0x1810a1b5f: mov r14, qword ptr [rbp - 0x70]
    r14 = v8152;

    // 0x1810a1b63: imul r11, r14
    r11 = v10150;

    // 0x1810a1b67: add rax, r11
    rax = t233;

    // 0x1810a1baa: mov r13, rdi
    r13 = v9470;

    // 0x1810a1bad: mov r8, qword ptr [rbp - 0x120]
    r8 = v7295;

    // 0x1810a1bc1: mov r11, qword ptr [rbp - 0x30]
    r11 = v7712;

    // 0x1810a1bc5: imul rsi, r11
    rsi = v10222;

    // 0x1810a1bc9: mov rax, qword ptr [rbp - 0x48]
    rax = v9430;

    // 0x1810a1bd6: sub r8, qword ptr [rbp - 0xc0]
    r8 = v10285;

    // 0x1810a1bdd: mov rbx, rcx
    rbx = v9451;

    // 0x1810a1be0: imul r10, rcx
    r10 = v10277;

    // 0x1810a1be7: mov rcx, rax
    rcx = v10307;

    // 0x1810a1bfa: imul rax, r14
    rax = v10327;

    // 0x1810a1c16: mov rsi, rdi
    rsi = v10339;

    // 0x1810a1c19: mov r8, rdi
    r8 = v10339;

    // 0x1810a1c37: or rax, rsi
    rax = v10354;

    // 0x1810a1c3d: mov rsi, r8
    rsi = v10365;

    // 0x1810a1c62: add rax, rcx
    rax = v10476;

    // 0x1810a1c65: mov r10, qword ptr [rbp - 0x58]
    r10 = v9226;

    // 0x1810a1c6d: mov r9, qword ptr [rbp - 0x20]
    r9 = v9380;

    // 0x1810a1c71: mov rcx, r9
    rcx = v10498;

    // 0x1810a1c74: sub rcx, rax
    rcx = v10500;

    // 0x1810a1c77: add rax, r12
    rax = v10243;

    // 0x1810a1c7a: mov r8, r11
    r8 = v10261;

    // 0x1810a1c7d: imul rcx, r11
    rcx = v10502;

    // 0x1810a1ca5: imul rsi, r11
    rsi = v10545;

    // 0x1810a1cb3: add rdx, rax
    rdx = v10559;

    // 0x1810a1cb6: mov rax, qword ptr [rbp - 0x60]
    rax = v9648;

    // 0x1810a1cbd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9679;

    // 0x1810a1cc4: imul rax, rbx
    rax = v10577;

    // 0x1810a1cd1: imul r15, r14
    r15 = v10615;

    // 0x1810a1ce7: mov rsi, rdi
    rsi = v10627;

    // 0x1810a1cea: mov r11, rdi
    r11 = v10627;

    // 0x1810a1d07: or rax, rsi
    rax = v10642;

    // 0x1810a1d0a: mov rdx, r11
    rdx = v10651;

    // 0x1810a1d2a: mov r15, r12
    r15 = v10243;

    // 0x1810a1d30: add rax, rdx
    rax = v10762;

    // 0x1810a1d37: mov r12, r10
    r12 = v10492;

    // 0x1810a1d3a: mov rdx, r9
    rdx = v10498;

    // 0x1810a1d3d: sub rdx, rax
    rdx = v10784;

    // 0x1810a1d40: add rax, r15
    rax = v10760;

    // 0x1810a1d43: imul rdx, r8
    rdx = v10786;

    // 0x1810a1d47: mov r10, r8
    r10 = v10518;

    // 0x1810a1dd8: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9345;

    // 0x1810a1e0d: mov r8, r9
    r8 = v10498;

    // 0x1810a1e10: mov rax, r9
    rax = v10498;

    // 0x1810a1e13: sub rax, rcx
    rax = v11076;

    // 0x1810a1e16: add rcx, r15
    rcx = v10760;

    // 0x1810a1e19: imul rax, r10
    rax = v11078;

    // 0x1810a1e2b: mov rdx, r13
    rdx = v10239;

    // 0x1810a1e4f: mov rbx, rdx
    rbx = v11111;

    // 0x1810a1e52: mov rax, qword ptr [rbp - 0x10]
    rax = v7155;

    // 0x1810a1e66: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7998;

    // 0x1810a1e6d: or rdx, qword ptr [rbp - 0x70]
    rdx = v8152;

    // 0x1810a1e71: imul rcx, rdx
    rcx = v11164;

    // 0x1810a1e75: mov r9, qword ptr [rbp - 0x18]
    r9 = v7096;

    // 0x1810a1e7f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7762;

    // 0x1810a1e99: mov r11, qword ptr [rbp - 0x38]
    r11 = v7219;

    // 0x1810a1e9d: mov rdx, r15
    rdx = v10760;

    // 0x1810a1ea3: mov rdi, r12
    rdi = v10782;

    // 0x1810a1eaa: mov r12, r8
    r12 = v11074;

    // 0x1810a1ead: mov rax, r8
    rax = v11074;

    // 0x1810a1eb0: sub rax, r11
    rax = v11250;

    // 0x1810a1eb7: add r11, r15
    r11 = v10760;

    // 0x1810a1ec2: add rdx, rsi
    rdx = v11232;

    // 0x1810a1ec5: mov rax, rdx
    rax = v11294;

    // 0x1810a1ec8: sub r12, rsi
    r12 = v11248;

    // 0x1810a1ecb: sub rcx, rsi
    rcx = v11222;

    // 0x1810a1ece: mov rdx, r12
    rdx = v11304;

    // 0x1810a1ed1: imul rdx, r10
    rdx = v11320;

    // 0x1810a1eeb: mov r15, qword ptr [rbp - 0x68]
    r15 = v8028;

    // 0x1810a1eef: imul rsi, r15
    rsi = v11336;

    // 0x1810a1f0e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7360;

    // 0x1810a1f18: mov rax, qword ptr [rbp - 0xb8]
    rax = v9566;

    // 0x1810a1f33: mov rax, qword ptr [rbp - 0x78]
    rax = v8933;

    // 0x1810a1f37: xor rax, rdi
    rax = v11453;

    // 0x1810a1f3e: mov rcx, rax
    rcx = v11464;

    // 0x1810a1f45: mov rbx, rax
    rbx = v11464;

    // 0x1810a1f6d: mov r12, qword ptr [rbp - 0x90]
    r12 = v10627;

    // 0x1810a1f74: mov r8, r12
    r8 = v11516;

    // 0x1810a1f77: xor r8, rdi
    r8 = v11514;

    // 0x1810a1f7e: mov rcx, r8
    rcx = v11527;

    // 0x1810a1f85: mov rdx, r8
    rdx = v11527;

    // 0x1810a1fab: mov r9, r12
    r9 = v11516;

    // 0x1810a1fae: xor r9, r8
    r9 = v11585;

    // 0x1810a1fb5: mov rcx, r9
    rcx = v11596;

    // 0x1810a1fbc: mov rdi, r9
    rdi = v11596;

    // 0x1810a1fe7: mov r9, r12
    r9 = v11516;

    // 0x1810a1fea: xor r9, rdx
    r9 = v11652;

    // 0x1810a1ff1: mov rcx, r9
    rcx = v11663;

    // 0x1810a1ff8: mov r10, r9
    r10 = v11663;

    // 0x1810a2019: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7712;

    // 0x1810a201d: mov r14, qword ptr [rbp - 0x60]
    r14 = v9648;

    // 0x1810a2021: imul r14, rsi
    r14 = v11721;

    // 0x1810a2025: mov rax, qword ptr [rbp - 0x10]
    rax = v11252;

    // 0x1810a2029: imul rax, rsi
    rax = v11727;

    // 0x1810a2031: mov rax, qword ptr [rbp - 0x20]
    rax = v11385;

    // 0x1810a2035: imul rax, qword ptr [rbp - 0x70]
    rax = v11744;

    // 0x1810a203e: imul r11, r15
    r11 = v11495;

    // 0x1810a2042: mov r15, qword ptr [rbp - 0x18]
    r15 = v11426;

    // 0x1810a206f: mov r9, r12
    r9 = v11516;

    // 0x1810a2072: xor r9, r8
    r9 = v11812;

    // 0x1810a2079: mov rcx, r9
    rcx = v11823;

    // 0x1810a2080: mov r10, r9
    r10 = v11823;

    // 0x1810a20ae: mov r12, rcx
    r12 = v11891;

    // 0x1810a20bf: mov rax, qword ptr [rbp - 0xf8]
    rax = v9823;

    // 0x1810a20c6: mov r9, rax
    r9 = v11913;

    // 0x1810a20d0: mov rcx, r9
    rcx = v11924;

    // 0x1810a20d7: mov rdi, r9
    rdi = v11924;

    // 0x1810a20eb: mov rbx, rax
    rbx = v11913;

    // 0x1810a20f5: mov rcx, rbx
    rcx = v11964;

    // 0x1810a20fc: mov r10, rbx
    r10 = v11964;

    // 0x1810a2118: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7098;

    // 0x1810a2138: sub r9, rdx
    r9 = v12054;

    // 0x1810a213b: imul r9, r8
    r9 = v12056;

    // 0x1810a2160: mov r12, rax
    r12 = v11913;

    // 0x1810a2163: mov r11, rax
    r11 = v11913;

    // 0x1810a216d: mov rcx, r11
    rcx = v12101;

    // 0x1810a2174: mov rbx, r11
    rbx = v12101;

    // 0x1810a21a9: mov r8, rax
    r8 = v11913;

    // 0x1810a21b3: mov rcx, r8
    rcx = v12181;

    // 0x1810a21ba: mov r11, r8
    r11 = v12181;

    // 0x1810a21c4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9679;

    // 0x1810a21c8: mov rax, qword ptr [rbp - 0x48]
    rax = v11122;

    // 0x1810a21d0: mov rax, qword ptr [rbp - 0x10]
    rax = v11729;

    // 0x1810a21d4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11271;

    // 0x1810a2216: mov rsi, rcx
    rsi = v12289;

    // 0x1810a2227: mov r8, r12
    r8 = v12090;

    // 0x1810a2231: mov rcx, r8
    rcx = v12320;

    // 0x1810a2238: mov rdi, r8
    rdi = v12320;

    // 0x1810a2253: add r9, rdx
    r9 = v12064;

    // 0x1810a2256: mov rax, rdi
    rax = v12360;

    // 0x1810a2277: mov r8, r11
    r8 = v12277;

    // 0x1810a2281: mov rcx, r8
    rcx = v12421;

    // 0x1810a2288: mov rax, r8
    rax = v12421;

    // 0x1810a2292: add r13, r9
    r13 = v12378;

    // 0x1810a22a6: mov r8, r11
    r8 = v12277;

    // 0x1810a22b0: mov rcx, r8
    rcx = v12480;

    // 0x1810a22b7: mov r10, r8
    r10 = v12480;

    // 0x1810a22c8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7098;

    // 0x1810a22cc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8028;

    // 0x1810a22e7: imul rdx, rcx
    rdx = v12533;

    // 0x1810a22eb: mov r9, rdx
    r9 = v12554;

    // 0x1810a2315: mov r8, r11
    r8 = v12277;

    // 0x1810a231f: mov rcx, r8
    rcx = v12606;

    // 0x1810a2326: mov r10, r8
    r10 = v12606;

    // 0x1810a2361: mov r10, r11
    r10 = v12277;

    // 0x1810a2364: mov rbx, r11
    rbx = v12277;

    // 0x1810a2375: mov rcx, r10
    rcx = v12712;

    // 0x1810a237c: mov r11, r10
    r11 = v12712;

    // 0x1810a2383: shr r11, cl
    r11 = v12727;

    // 0x1810a23b0: mov rdi, rcx
    rdi = v12782;

    // 0x1810a23c4: mov rcx, rbx
    rcx = v12800;

    // 0x1810a23cb: mov rsi, rbx
    rsi = v12800;

    // 0x1810a23d7: mov rdx, rdi
    rdx = v12829;

    // 0x1810a23ec: mov rax, rsi
    rax = v12860;

    // 0x1810a2406: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7083;

    // 0x1810a240d: mov r14, rdi
    r14 = v12909;

    // 0x1810a2410: xor r14, r11
    r14 = t234;

    // 0x1810a2413: imul r14, r11
    r14 = t235;

    // 0x1810a2417: mov rcx, r14
    rcx = v12920;

    // 0x1810a241a: shr rcx, 0x3c
    rcx = t236;

    // 0x1810a241e: mov rbx, r14
    rbx = v12920;

    // 0x1810a2421: shr rbx, 0x20
    rbx = t237;

    // 0x1810a2425: shr rbx, cl
    rbx = t238;

    // 0x1810a2435: xor rbx, r14
    rbx = t239;

    // 0x1810a2438: imul rbx, r11
    rbx = t240;

    // 0x1810a2446: mov r11, rdi
    r11 = v12909;

    // 0x1810a2449: xor r11, rax
    r11 = t241;

    // 0x1810a244c: imul r11, rax
    r11 = t242;

    // 0x1810a2450: mov rcx, r11
    rcx = v12981;

    // 0x1810a2453: shr rcx, 0x3c
    rcx = t243;

    // 0x1810a2457: mov r15, r11
    r15 = v12981;

    // 0x1810a245a: shr r15, 0x20
    r15 = t244;

    // 0x1810a245e: shr r15, cl
    r15 = t245;

    // 0x1810a2461: xor r15, r11
    r15 = t246;

    // 0x1810a2464: imul r15, rax
    r15 = t247;

    // 0x1810a246c: lea r11, [r9 + rsi]
    r11 = v12558;

    // 0x1810a2473: mov rax, qword ptr [rbp - 0x28]
    rax = v7098;

    // 0x1810a2479: mov r9, qword ptr [rbp - 0x70]
    r9 = v8152;

    // 0x1810a248d: add r11, qword ptr [rbp - 0x128]
    r11 = t248;

    // 0x1810a249b: imul rdx, rax
    rdx = v13050;

    // 0x1810a249f: add r11, rdx
    r11 = t249;

    // 0x1810a24a2: xor rbx, r15
    rbx = t250;

    // 0x1810a24c0: mov rax, rdi
    rax = v12909;

    // 0x1810a24c3: mov r14, rdi
    r14 = v12909;

    // 0x1810a24c6: xor r14, rbx
    r14 = t251;

    // 0x1810a24c9: imul r14, rbx
    r14 = t252;

    // 0x1810a24cd: mov rcx, r14
    rcx = v13125;

    // 0x1810a24d0: shr rcx, 0x3c
    rcx = t253;

    // 0x1810a24d4: mov r12, r14
    r12 = v13125;

    // 0x1810a24d7: shr r12, 0x20
    r12 = t254;

    // 0x1810a24db: shr r12, cl
    r12 = t255;

    // 0x1810a24de: xor r12, r14
    r12 = t256;

    // 0x1810a24e1: imul r12, rbx
    r12 = t257;

    // 0x1810a24e5: xor r12, r15
    r12 = t258;

    // 0x1810a24f5: sete r8b
    r8 = t259;

    // 0x1810a2507: mov r14, rdi
    r14 = v12909;

    // 0x1810a250a: xor r14, rbx
    r14 = t260;

    // 0x1810a250d: imul r14, rbx
    r14 = t261;

    // 0x1810a2511: mov rcx, r14
    rcx = v13199;

    // 0x1810a2514: shr rcx, 0x3c
    rcx = t262;

    // 0x1810a2518: mov r12, r14
    r12 = v13199;

    // 0x1810a251b: shr r12, 0x20
    r12 = t263;

    // 0x1810a251f: shr r12, cl
    r12 = t264;

    // 0x1810a2522: xor r12, r14
    r12 = t265;

    // 0x1810a2525: imul r12, rbx
    r12 = t266;

    // 0x1810a2529: xor r12, r15
    r12 = t267;

    // 0x1810a2539: sete dil
    rdi = t268;

    // 0x1810a254b: xor rax, r14
    rax = t269;

    // 0x1810a254e: imul rax, r14
    rax = t270;

    // 0x1810a2552: mov rcx, rax
    rcx = v13271;

    // 0x1810a2555: shr rcx, 0x3c
    rcx = t271;

    // 0x1810a2559: mov r12, rax
    r12 = v13271;

    // 0x1810a255c: shr r12, 0x20
    r12 = t272;

    // 0x1810a2560: shr r12, cl
    r12 = t273;

    // 0x1810a2563: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11366;

    // 0x1810a2567: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11746;

    // 0x1810a256b: mov r10, qword ptr [rbp - 0xa8]
    r10 = v11767;

    // 0x1810a2576: xor r12, rax
    r12 = t274;

    // 0x1810a2579: imul r12, r14
    r12 = t275;

    // 0x1810a257d: xor r12, r15
    r12 = t276;

    // 0x1810a2580: sub r12, r13
    r12 = t277;

    // 0x1810a2583: sub r12, qword ptr [rbp - 0x130]
    r12 = t278;

    // 0x1810a258a: sub r12, rsi
    r12 = v13343;

    // 0x1810a258d: sub r12, rdx
    r12 = t279;

    // 0x1810a259a: add rcx, r12
    rcx = t280;

    // 0x1810a259d: and r8b, byte ptr [rbp - 0x78]
    r8 = t281;

    // 0x1810a25a1: and r8b, dil
    r8 = t282;

    // 0x1810a25a4: movzx eax, r8b
    rax = t283;

    // 0x1810a25a8: and eax, r9d
    rax = t284;

    // 0x1810a25ab: imul rcx, rax
    rcx = t285;

    // 0x1810a25af: mov r14, rax
    r14 = v13396;

    // 0x1810a25b6: add rcx, r11
    rcx = t286;

    // 0x1810a25b9: mov r9, rcx
    r9 = v13420;

    // 0x1810a25c0: mov al, byte ptr [rbp - 0x30]
    rax = t287;

    // 0x1810a25c3: or al, byte ptr [rbp - 0x80]
    rax = t287;

    // 0x1810a25d3: mov r8, qword ptr [rbp - 0x148]
    r8 = v9951;

    // 0x1810a25da: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7083;

    // 0x1810a25e1: sub rdi, r8
    rdi = t288;

    // 0x1810a25f5: or r14, qword ptr [rbp - 0x50]
    r14 = t289;

    // 0x1810a25f9: mov r13, r14
    r13 = v13509;

    // 0x1810a25fc: mov r15, qword ptr [rbp - 0x18]
    r15 = v12541;

    // 0x1810a2600: or r13, r15
    r13 = t290;

    // 0x1810a2603: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12829;

    // 0x1810a2607: or r13, rsi
    r13 = v13520;

    // 0x1810a2614: or r13, rax
    r13 = v13529;

    // 0x1810a2617: mov rax, rdi
    rax = v13472;

    // 0x1810a261a: imul rax, r13
    rax = t291;

    // 0x1810a261e: add rax, r8
    rax = t292;

    // 0x1810a2621: mov r8, qword ptr [rbp - 0x168]
    r8 = v7033;

    // 0x1810a2632: or rcx, qword ptr [rbp - 0x98]
    rcx = v7998;

    // 0x1810a2639: mov rax, qword ptr [rbp - 0xd0]
    rax = v7282;

    // 0x1810a2640: mov r11, qword ptr [rbp - 0x108]
    r11 = v7347;

    // 0x1810a2647: sub rax, r11
    rax = t293;

    // 0x1810a264a: mov rdx, rcx
    rdx = v13601;

    // 0x1810a264d: or rdx, rsi
    rdx = v13527;

    // 0x1810a265b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7321;

    // 0x1810a2662: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v10339;

    // 0x1810a2669: sub rsi, rdx
    rsi = v13644;

    // 0x1810a266c: imul rsi, r13
    rsi = t294;

    // 0x1810a2670: add rsi, rdx
    rsi = v13656;

    // 0x1810a267a: sub rdx, r11
    rdx = t295;

    // 0x1810a267d: sub rdx, rax
    rdx = v13679;

    // 0x1810a2680: add rax, r11
    rax = v13610;

    // 0x1810a2683: mov rdi, r14
    rdi = v13509;

    // 0x1810a2686: imul rdx, r14
    rdx = t296;

    // 0x1810a268a: add rdx, rax
    rdx = t297;

    // 0x1810a2691: mov r10, qword ptr [rbp - 0x28]
    r10 = v7098;

    // 0x1810a26a4: imul edx, dword ptr [rbp - 0x170]
    rdx = t298;

    // 0x1810a26b5: add edx, r9d
    rdx = t299;

    // 0x1810a26b8: add edx, 0xe84c717c
    rdx = t300;

    // 0x1810a26c8: imul r14, rdx
    r14 = t301;

    // 0x1810a26d6: imul r12, rdx
    r12 = t302;

    // 0x1810a26e4: add rdx, r12
    rdx = t303;

    // 0x1810a26ec: mov r9, qword ptr [rbp - 0x38]
    r9 = v12289;

    // 0x1810a26f0: or r9, qword ptr [rbp - 0x60]
    r9 = v12036;

    // 0x1810a26fb: sub r12, rdx
    r12 = v13787;

    // 0x1810a26fe: mov rax, qword ptr [rbp - 0x100]
    rax = v7308;

    // 0x1810a2705: add rax, r12
    rax = t304;

    // 0x1810a2708: imul r9, rax
    r9 = v13835;

    // 0x1810a270c: mov rbx, qword ptr [rbp - 0x138]
    rbx = v12277;

    // 0x1810a2713: add rbx, r12
    rbx = t305;

    // 0x1810a2716: sub rbx, r9
    rbx = t306;

    // 0x1810a2719: mov rsi, r15
    rsi = v13518;

    // 0x1810a271c: imul rbx, r15
    rbx = v13857;

    // 0x1810a2720: sub rax, r9
    rax = t307;

    // 0x1810a2723: sub rax, rbx
    rax = t308;

    // 0x1810a2726: add rdx, r14
    rdx = v13781;

    // 0x1810a2729: mov r14, qword ptr [rbp - 0x140]
    r14 = v10190;

    // 0x1810a2730: add r12, r14
    r12 = v13825;

    // 0x1810a2733: sub r12, r9
    r12 = t309;

    // 0x1810a2736: add rdx, r9
    rdx = t310;

    // 0x1810a2739: sub r12, rbx
    r12 = t311;

    // 0x1810a273c: add rdx, rbx
    rdx = t312;

    // 0x1810a273f: mov r15, qword ptr [rbp - 0x10]
    r15 = v12829;

    // 0x1810a2747: sub r12, rax
    r12 = v13921;

    // 0x1810a274a: add rdx, rax
    rdx = v13929;

    // 0x1810a274d: mov rbx, rdi
    rbx = v13703;

    // 0x1810a2750: imul r12, rdi
    r12 = t313;

    // 0x1810a2754: add rdx, r12
    rdx = t314;

    // 0x1810a275b: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v7263;

    // 0x1810a2762: mov r9, qword ptr [rbp - 0x178]
    r9 = v8045;

    // 0x1810a2769: sub rdx, r9
    rdx = t315;

    // 0x1810a2774: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v7373;

    // 0x1810a277b: mov rax, qword ptr [rbp - 0x1b0]
    rax = v7242;

    // 0x1810a2782: add rax, rdi
    rax = t316;

    // 0x1810a2785: sub rax, r9
    rax = t317;

    // 0x1810a2788: sub rax, rdx
    rax = v14012;

    // 0x1810a278b: add rdx, qword ptr [rbp - 0x180]
    rdx = v8073;

    // 0x1810a2792: imul rax, rbx
    rax = t318;

    // 0x1810a2796: mov r12, rbx
    r12 = v13959;

    // 0x1810a2799: add rdx, rax
    rdx = t319;

    // 0x1810a27a3: mov rax, qword ptr [rbp - 0xd8]
    rax = v13660;

    // 0x1810a27be: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v7334;

    // 0x1810a27c5: sub r9, rax
    r9 = t320;

    // 0x1810a27d2: add rdx, r9
    rdx = t321;

    // 0x1810a27d5: or rcx, rbx
    rcx = v13959;

    // 0x1810a27d8: or rcx, r15
    rcx = v14103;

    // 0x1810a27db: imul rcx, rdx
    rcx = t322;

    // 0x1810a27ec: add rdx, rcx
    rdx = t323;

    // 0x1810a27f6: or rsi, r15
    rsi = v13865;

    // 0x1810a27f9: or rsi, qword ptr [rbp - 0xa8]
    rsi = v14150;

    // 0x1810a2800: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9823;

    // 0x1810a2807: sub r11, rdx
    r11 = t324;

    // 0x1810a280a: imul rsi, r11
    rsi = v14166;

    // 0x1810a280e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v10119;

    // 0x1810a2815: sub r9, rdx
    r9 = t325;

    // 0x1810a2818: sub r9, rsi
    r9 = t326;

    // 0x1810a281b: imul r9, rbx
    r9 = t327;

    // 0x1810a281f: add r9, rsi
    r9 = t328;

    // 0x1810a2822: add r9, rdx
    r9 = t329;

    // 0x1810a282c: mov rax, qword ptr [rbp - 0x110]
    rax = v7360;

    // 0x1810a2833: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10079;

    // 0x1810a283d: imul rax, r13
    rax = t330;

    // 0x1810a2841: add rax, rcx
    rax = t331;

    // 0x1810a284b: mov rax, rdi
    rax = v14000;

    // 0x1810a284e: mov rcx, qword ptr [rbp - 0x158]
    rcx = v10015;

    // 0x1810a2855: sub rax, rcx
    rax = t332;

    // 0x1810a2858: imul rax, r13
    rax = t333;

    // 0x1810a285c: add rax, rcx
    rax = t334;

    // 0x1810a2866: mov rax, qword ptr [rbp - 0x1c0]
    rax = v7386;

    // 0x1810a286d: sub rax, r14
    rax = v14297;

    // 0x1810a2870: imul rax, r13
    rax = t335;

    // 0x1810a2874: add rax, r14
    rax = v14307;

    // 0x1810a2888: mov r14, qword ptr [rbp - 0x1c8]
    r14 = v7412;

    // 0x1810a2897: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v7399;

    // 0x1810a28a1: mov rax, qword ptr [rbp - 0x68]
    rax = v8028;

    // 0x1810a28ae: mov cl, byte ptr [rbp - 2]
    rcx = t336;

    // 0x1810a28b1: and cl, byte ptr [rbp - 3]
    rcx = t337;

    // 0x1810a28b4: and cl, byte ptr [rbp - 0x78]
    rcx = t338;

    // 0x1810a28b7: mov edx, ecx
    rdx = t339;

    // 0x1810a28b9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8152;

    // 0x1810a28bf: movzx edx, dl
    rdx = t340;

    // 0x1810a28c2: and edx, ecx
    rdx = t341;

    // 0x1810a28ca: or edx, eax
    rdx = t342;

    // 0x1810a28de: mov bl, byte ptr [rbp - 0x88]
    rbx = t343;

    // 0x1810a28e4: or bl, byte ptr [rbp - 0x80]
    rbx = t343;

    // 0x1810a28f8: or rcx, rdx
    rcx = v14417;

    // 0x1810a28fb: or rcx, rax
    rcx = v14476;

    // 0x1810a28fe: imul r9, rcx
    r9 = t344;

    // 0x1810a2902: mov rax, rcx
    rax = v14483;

    // 0x1810a2905: mul r14
    rax = t345;
    rdx = t346;

    // 0x1810a2908: add rdx, r9
    rdx = t347;

    // 0x1810a290b: add rax, rdi
    rax = t348;

    // 0x1810a290e: adc rdx, r15
    rdx = t349;

    // 0x1810a292c: mov r9, qword ptr [rbp - 0x118]
    r9 = v7425;

    // 0x1810a2933: sub rdx, r9
    rdx = v14549;

    // 0x1810a2943: mov r13, qword ptr [rbp - 0x58]
    r13 = v11891;

    // 0x1810a2955: sub rdx, rax
    rdx = v14582;

    // 0x1810a2958: mov r11, rdx
    r11 = v14584;

    // 0x1810a295b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v13807;

    // 0x1810a2962: imul r11, rsi
    r11 = v14592;

    // 0x1810a2966: mov rdi, rdx
    rdi = v14584;

    // 0x1810a2969: sub rdi, r9
    rdi = v14600;

    // 0x1810a296c: add rax, r9
    rax = v14556;

    // 0x1810a296f: mov r15, qword ptr [rbp - 0x1d8]
    r15 = v7477;

    // 0x1810a2976: sub r9, r15
    r9 = t350;

    // 0x1810a2979: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v7490;

    // 0x1810a2980: mov ebx, r14d
    rbx = t351;

    // 0x1810a2983: shr ebx, 6
    rbx = t352;

    // 0x1810a2986: and ebx, 1
    rbx = t353;

    // 0x1810a2989: imul r9, rbx
    r9 = t354;

    // 0x1810a298d: add r9, r15
    r9 = t355;

    // 0x1810a2990: add r9, rdi
    r9 = t356;

    // 0x1810a2993: sub r9, r11
    r9 = t357;

    // 0x1810a2999: mov r10, qword ptr [rbp - 0x90]
    r10 = v10627;

    // 0x1810a29a0: add rdi, r10
    rdi = v14602;

    // 0x1810a29a6: add rax, r11
    rax = v14596;

    // 0x1810a29a9: mov r11, qword ptr [rbp - 0x18]
    r11 = v12541;

    // 0x1810a29ad: imul r9, r11
    r9 = v14669;

    // 0x1810a29b1: sub rdx, r9
    rdx = t358;

    // 0x1810a29b4: sub rdi, r9
    rdi = t358;

    // 0x1810a29b7: add rax, r9
    rax = t359;

    // 0x1810a29ba: mov r9, qword ptr [rbp - 0x10]
    r9 = v12829;

    // 0x1810a29c2: sub rdi, rdx
    rdi = v14725;

    // 0x1810a29c5: add rax, rdx
    rax = v14733;

    // 0x1810a29d2: add rdx, rax
    rdx = t360;

    // 0x1810a29d5: imul rdi, r12
    rdi = t361;

    // 0x1810a29d9: add rdx, rdi
    rdx = t362;

    // 0x1810a29e3: mov rax, qword ptr [rbp - 0x1e8]
    rax = v7438;

    // 0x1810a29ea: mov rdi, rax
    rdi = v14796;

    // 0x1810a29ed: and rdi, 0xffffffffffffff00
    rdi = t363;

    // 0x1810a29f4: sub rdi, rax
    rdi = t364;

    // 0x1810a29f7: add rdi, rbx
    rdi = t365;

    // 0x1810a29fa: mov rdx, qword ptr [rbp - 0x160]
    rdx = v9887;

    // 0x1810a2a01: sub rdx, rax
    rdx = t366;

    // 0x1810a2a04: imul rdx, rsi
    rdx = v14825;

    // 0x1810a2a08: mov rbx, rsi
    rbx = v14594;

    // 0x1810a2a0b: sub rdi, rdx
    rdi = t367;

    // 0x1810a2a0e: imul rdi, r11
    rdi = v14839;

    // 0x1810a2a12: add rdi, rdx
    rdi = t368;

    // 0x1810a2a15: add rax, rdi
    rax = t369;

    // 0x1810a2a18: or r12, r9
    r12 = v14040;

    // 0x1810a2a1b: mov r11, r9
    r11 = v14741;

    // 0x1810a2a1e: neg rdi
    rdi = t370;

    // 0x1810a2a21: imul rdi, r12
    rdi = t371;

    // 0x1810a2a25: add rdi, rax
    rdi = t372;

    // 0x1810a2a28: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v7464;

    // 0x1810a2a40: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v7451;

    // 0x1810a2a5a: imul rsi, rcx
    rsi = t373;

    // 0x1810a2a5e: mov rax, rcx
    rax = v14483;

    // 0x1810a2a61: mul rdx
    rax = t374;
    rdx = t375;

    // 0x1810a2a64: add rdx, rsi
    rdx = t376;

    // 0x1810a2a67: add rax, qword ptr [rbp - 0x190]
    rax = t377;

    // 0x1810a2a6e: adc rdx, qword ptr [rbp - 0x198]
    rdx = t378;

    // 0x1810a2a8a: mov r12, r8
    r12 = v13570;

    // 0x1810a2a97: mov r9, qword ptr [rbp - 0x128]
    r9 = v7070;

    // 0x1810a2a9e: add rax, r9
    rax = t379;

    // 0x1810a2aa1: add rax, qword ptr [rbp - 0xb8]
    rax = t380;

    // 0x1810a2ab6: sub rcx, rax
    rcx = v15030;

    // 0x1810a2ab9: mov rdx, r10
    rdx = v14685;

    // 0x1810a2abc: add rdx, rcx
    rdx = v15032;

    // 0x1810a2abf: add rcx, r15
    rcx = t381;

    // 0x1810a2ac2: imul rdx, rbx
    rdx = v15042;

    // 0x1810a2ac6: sub rcx, rdx
    rcx = t382;

    // 0x1810a2ac9: add rdx, rax
    rdx = v15058;

    // 0x1810a2add: add rax, rcx
    rax = v15088;

    // 0x1810a2b02: imul rcx, rbx
    rcx = v15122;

    // 0x1810a2b06: mov rdx, r14
    rdx = v14628;

    // 0x1810a2b09: sub rdx, rcx
    rdx = t383;

    // 0x1810a2b16: add rax, rdx
    rax = t384;

    // 0x1810a2b2a: add rdx, rax
    rdx = v15156;

    // 0x1810a2b3e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v7295;

    // 0x1810a2b48: imul rcx, qword ptr [rbp - 0x60]
    rcx = v15191;

    // 0x1810a2b5b: add rax, rdx
    rax = v15189;

    // 0x1810a2b88: sub rdx, rsi
    rdx = v15217;

    // 0x1810a2b8e: add rcx, r9
    rcx = t385;

    // 0x1810a2b91: add rcx, rsi
    rcx = v15273;

    // 0x1810a2b9e: add rdx, rcx
    rdx = t386;

    // 0x1810a2ba5: add rdx, rdi
    rdx = v15291;

    // 0x1810a2bc7: lea rsi, [rcx + rdx]
    rsi = v15328;

    // 0x1810a2bcb: imul rsi, rbx
    rsi = v15330;

    // 0x1810a2bdf: imul rdi, qword ptr [rbp - 0x18]
    rdi = v15346;

    // 0x1810a2bee: sub rcx, rdx
    rcx = v15358;

    // 0x1810a2bfe: imul r8, qword ptr [rbp - 0x50]
    r8 = v15388;

    // 0x1810a2c13: imul r9, qword ptr [rbp - 0x40]
    r9 = t387;

    // 0x1810a2c1e: add rax, rdx
    rax = v15430;

    // 0x1810a2c24: add rax, r9
    rax = t388;

    // 0x1810a2c31: add rcx, rax
    rcx = t389;

    // 0x1810a2c34: add rcx, qword ptr [rbp - 0x20]
    rcx = t390;

    // 0x1810a2c3f: pop rbp
    rbp = v7043;

    // 0x1803fcbdb: mov rsp, r12
    rsp = v15004;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13562;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13709;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13965;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14042;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5995;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14061;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14131;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14208;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14243;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14278;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14311;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = t391;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14777;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14888;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t392;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803fcbeb: call qword ptr [rax + 0x20]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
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
    *(uint8_t*)0x7fff001fee7f = t400;
    *(uint8_t*)0x7fff001fee7e = t401;
    *(uint8_t*)0x7fff001fee7d = t402;
    *(uint8_t*)0x7fff001fee7c = t403;
    *(uint8_t*)0x7fff001fee7b = t404;
    *(uint8_t*)0x7fff001fee7a = t405;
    *(uint8_t*)0x7fff001fee79 = t406;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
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
    *(uint8_t*)0x7fff001feebf = t414;
    *(uint8_t*)0x7fff001feebe = t415;
    *(uint8_t*)0x7fff001feebd = t416;
    *(uint8_t*)0x7fff001feebc = t417;
    *(uint8_t*)0x7fff001feebb = t418;
    *(uint8_t*)0x7fff001feeba = t419;
    *(uint8_t*)0x7fff001feeb9 = t420;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t421;
    *(uint8_t*)0x7fff001feec6 = t422;
    *(uint8_t*)0x7fff001feec5 = t423;
    *(uint8_t*)0x7fff001feec4 = t424;
    *(uint8_t*)0x7fff001feec3 = t425;
    *(uint8_t*)0x7fff001feec2 = t426;
    *(uint8_t*)0x7fff001feec1 = t427;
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
    *(uint8_t*)0x7fff001feee7 = t428;
    *(uint8_t*)0x7fff001feee6 = t429;
    *(uint8_t*)0x7fff001feee5 = t430;
    *(uint8_t*)0x7fff001feee4 = t431;
    *(uint8_t*)0x7fff001feee3 = t432;
    *(uint8_t*)0x7fff001feee2 = t433;
    *(uint8_t*)0x7fff001feee1 = t434;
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
    *(uint8_t*)0x7fff001feeff = t435;
    *(uint8_t*)0x7fff001feefe = t436;
    *(uint8_t*)0x7fff001feefd = t437;
    *(uint8_t*)0x7fff001feefc = t438;
    *(uint8_t*)0x7fff001feefb = t439;
    *(uint8_t*)0x7fff001feefa = t440;
    *(uint8_t*)0x7fff001feef9 = t441;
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
    *(uint8_t*)0x7fff001fef0f = t442;
    *(uint8_t*)0x7fff001fef0e = t443;
    *(uint8_t*)0x7fff001fef0d = t444;
    *(uint8_t*)0x7fff001fef0c = t445;
    *(uint8_t*)0x7fff001fef0b = t446;
    *(uint8_t*)0x7fff001fef0a = t447;
    *(uint8_t*)0x7fff001fef09 = t448;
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
    *(uint8_t*)0x7fff001fef37 = t449;
    *(uint8_t*)0x7fff001fef36 = t450;
    *(uint8_t*)0x7fff001fef35 = t451;
    *(uint8_t*)0x7fff001fef34 = t452;
    *(uint8_t*)0x7fff001fef33 = t453;
    *(uint8_t*)0x7fff001fef32 = t454;
    *(uint8_t*)0x7fff001fef31 = t455;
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
    *(uint8_t*)0x7fff001fef67 = t456;
    *(uint8_t*)0x7fff001fef66 = t457;
    *(uint8_t*)0x7fff001fef65 = t458;
    *(uint8_t*)0x7fff001fef64 = t459;
    *(uint8_t*)0x7fff001fef63 = t460;
    *(uint8_t*)0x7fff001fef62 = t461;
    *(uint8_t*)0x7fff001fef61 = t462;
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
    *(uint8_t*)0x7fff001fef7f = t463;
    *(uint8_t*)0x7fff001fef7e = t464;
    *(uint8_t*)0x7fff001fef7d = t465;
    *(uint8_t*)0x7fff001fef7c = t466;
    *(uint8_t*)0x7fff001fef7b = t467;
    *(uint8_t*)0x7fff001fef7a = t468;
    *(uint8_t*)0x7fff001fef79 = t469;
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
    *(uint8_t*)0x7fff001fefbf = t470;
    *(uint8_t*)0x7fff001fefbe = t471;
    *(uint8_t*)0x7fff001fefbd = t472;
    *(uint8_t*)0x7fff001fefbc = t473;
    *(uint8_t*)0x7fff001fefbb = t474;
    *(uint8_t*)0x7fff001fefba = t475;
    *(uint8_t*)0x7fff001fefb9 = t476;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803fcc05: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a6f284: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a6f292: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180a6f2a7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1806c240d: push rbp
    *(uint8_t*)0x7fff001fee37 = t470;
    *(uint8_t*)0x7fff001fee36 = t471;
    *(uint8_t*)0x7fff001fee35 = t472;
    *(uint8_t*)0x7fff001fee34 = t473;
    *(uint8_t*)0x7fff001fee33 = t474;
    *(uint8_t*)0x7fff001fee32 = t475;
    *(uint8_t*)0x7fff001fee31 = t476;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806c241d: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x1806c244d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb20d76f5d3f6fd96;

    // 0x1806c2454: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1806c2463: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeefb415b6a8595cc;

    // 0x1806c2469: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1806c2476: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeefb415b6a8595cb;

    // 0x1806c24ac: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2950;

    // 0x1806c2501: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3057;

    // 0x1806c25b6: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x1806c262e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfba582eb38f14110;

    // 0x1806c2648: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2dd3a158f634a2de;

    // 0x1806c264e: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1806c2762: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3474;

    // 0x1806c276d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t477;
    *(uint8_t*)0x7fff001fee06 = t478;
    *(uint8_t*)0x7fff001fee05 = t479;
    *(uint8_t*)0x7fff001fee04 = t480;
    *(uint8_t*)0x7fff001fee03 = t481;
    *(uint8_t*)0x7fff001fee02 = t482;
    *(uint8_t*)0x7fff001fee01 = t483;
    *(uint64_t*)0x7fff001fee00 = v3785;

    // 0x1806c277c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t484;
    *(uint8_t*)0x7fff001fed66 = t485;
    *(uint8_t*)0x7fff001fed65 = t486;
    *(uint8_t*)0x7fff001fed64 = t487;
    *(uint8_t*)0x7fff001fed63 = t488;
    *(uint8_t*)0x7fff001fed62 = t489;
    *(uint8_t*)0x7fff001fed61 = t490;
    *(uint64_t*)0x7fff001fed60 = v3802;

    // 0x1806c282d: and edx, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1806c282f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t492;
    *(uint8_t*)0x7fff001fedd6 = t493;
    *(uint8_t*)0x7fff001fedd5 = t494;
    *(uint8_t*)0x7fff001fedd4 = t495;
    *(uint8_t*)0x7fff001fedd3 = t496;
    *(uint8_t*)0x7fff001fedd2 = t497;
    *(uint8_t*)0x7fff001fedd1 = t498;
    *(uint64_t*)0x7fff001fedd0 = v4011;

    // 0x1806c285f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t499;
    *(uint8_t*)0x7fff001fed86 = t500;
    *(uint8_t*)0x7fff001fed85 = t501;
    *(uint8_t*)0x7fff001fed84 = t502;
    *(uint8_t*)0x7fff001fed83 = t503;
    *(uint8_t*)0x7fff001fed82 = t504;
    *(uint8_t*)0x7fff001fed81 = t505;
    *(uint64_t*)0x7fff001fed80 = v3827;

    // 0x1806c2895: cmp r13, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x1806c289f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4148;

    // 0x1806c28a7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t507;
    *(uint8_t*)0x7fff001fedb6 = t508;
    *(uint8_t*)0x7fff001fedb5 = t509;
    *(uint8_t*)0x7fff001fedb4 = t510;
    *(uint8_t*)0x7fff001fedb3 = t511;
    *(uint8_t*)0x7fff001fedb2 = t512;
    *(uint8_t*)0x7fff001fedb1 = t513;
    *(uint64_t*)0x7fff001fedb0 = v4161;

    // 0x1806c28af: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t514;
    *(uint8_t*)0x7fff001fedae = t515;
    *(uint8_t*)0x7fff001fedad = t516;
    *(uint8_t*)0x7fff001fedac = t517;
    *(uint8_t*)0x7fff001fedab = t518;
    *(uint8_t*)0x7fff001fedaa = t519;
    *(uint8_t*)0x7fff001feda9 = t520;
    *(uint64_t*)0x7fff001feda8 = v4174;

    // 0x1806c28bd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t521;
    *(uint8_t*)0x7fff001feda6 = t522;
    *(uint8_t*)0x7fff001feda5 = t523;
    *(uint8_t*)0x7fff001feda4 = t524;
    *(uint8_t*)0x7fff001feda3 = t525;
    *(uint8_t*)0x7fff001feda2 = t526;
    *(uint8_t*)0x7fff001feda1 = t527;
    *(uint64_t*)0x7fff001feda0 = v4187;

    // 0x1806c28cb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t528;
    *(uint8_t*)0x7fff001fed96 = t529;
    *(uint8_t*)0x7fff001fed95 = t530;
    *(uint8_t*)0x7fff001fed94 = t531;
    *(uint8_t*)0x7fff001fed93 = t532;
    *(uint8_t*)0x7fff001fed92 = t533;
    *(uint8_t*)0x7fff001fed91 = t534;
    *(uint64_t*)0x7fff001fed90 = v4200;

    // 0x1806c28d9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t535;
    *(uint8_t*)0x7fff001fed5e = t536;
    *(uint8_t*)0x7fff001fed5d = t537;
    *(uint8_t*)0x7fff001fed5c = t538;
    *(uint8_t*)0x7fff001fed5b = t539;
    *(uint8_t*)0x7fff001fed5a = t540;
    *(uint8_t*)0x7fff001fed59 = t541;
    *(uint64_t*)0x7fff001fed58 = v4213;

    // 0x1806c28e7: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4226;

    // 0x1806c28f5: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4239;

    // 0x1806c290e: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4256;

    // 0x1806c294a: movzx ecx, bl
    *(bytes<0>*)<sym> = t542;
    *(bytes<0>*)<sym> = t543;

    // 0x1806c294d: and edx, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x1806c294f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t545;
    *(uint8_t*)0x7fff001fede6 = t546;
    *(uint8_t*)0x7fff001fede5 = t547;
    *(uint8_t*)0x7fff001fede4 = t548;
    *(uint8_t*)0x7fff001fede3 = t549;
    *(uint8_t*)0x7fff001fede2 = t550;
    *(uint8_t*)0x7fff001fede1 = t551;
    *(uint64_t*)0x7fff001fede0 = v4320;

    // 0x1806c295d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t552;
    *(uint8_t*)0x7fff001fed56 = t553;
    *(uint8_t*)0x7fff001fed55 = t554;
    *(uint8_t*)0x7fff001fed54 = t555;
    *(uint8_t*)0x7fff001fed53 = t556;
    *(uint8_t*)0x7fff001fed52 = t557;
    *(uint8_t*)0x7fff001fed51 = t558;
    *(uint64_t*)0x7fff001fed50 = v4349;

    // 0x1806c29ec: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4518;

    // 0x1806c2a32: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v4600;

    // 0x1806c2a44: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4622;

    // 0x1806c2a72: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4542;

    // 0x1806c2aad: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4747;

    // 0x1806c2ac4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4771;

    // 0x1806c2cbf: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v5341;

    // 0x1806c2d09: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdff0485f79c55a1;

    // 0x1806c2d5e: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v5539;

    // 0x1806c2d95: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5488;

    // 0x1806c2da0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t559;
    *(uint8_t*)0x7fff001fee1e = t560;
    *(uint8_t*)0x7fff001fee1d = t561;
    *(uint8_t*)0x7fff001fee1c = t562;
    *(uint8_t*)0x7fff001fee1b = t563;
    *(uint8_t*)0x7fff001fee1a = t564;
    *(uint8_t*)0x7fff001fee19 = t565;
    *(uint64_t*)0x7fff001fee18 = v5644;

    // 0x1806c2e13: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5764;

    // 0x1806c30b9: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t566;
    *(uint8_t*)0x7fff001fee46 = t567;
    *(uint8_t*)0x7fff001fee45 = t568;
    *(uint8_t*)0x7fff001fee44 = t569;
    *(uint8_t*)0x7fff001fee43 = t570;
    *(uint8_t*)0x7fff001fee42 = t571;
    *(uint8_t*)0x7fff001fee41 = t572;
    *(uint64_t*)0x7fff001fee40 = v6484;

    // 0x1806c30bd: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t573;
    *(uint8_t*)0x7fff001fee7e = t574;
    *(uint8_t*)0x7fff001fee7d = t575;
    *(uint8_t*)0x7fff001fee7c = t576;
    *(uint8_t*)0x7fff001fee7b = t577;
    *(uint8_t*)0x7fff001fee7a = t578;
    *(uint8_t*)0x7fff001fee79 = t579;
    *(uint64_t*)0x7fff001fee78 = v5788;

    // 0x1806c30c2: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t580;
    *(uint8_t*)0x7fff001feebe = t581;
    *(uint8_t*)0x7fff001feebd = t582;
    *(uint8_t*)0x7fff001feebc = t583;
    *(uint8_t*)0x7fff001feebb = t584;
    *(uint8_t*)0x7fff001feeba = t585;
    *(uint8_t*)0x7fff001feeb9 = t586;
    *(uint64_t*)0x7fff001feeb8 = v5868;

    // 0x1806c30c7: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t587;
    *(uint8_t*)0x7fff001feec6 = t588;
    *(uint8_t*)0x7fff001feec5 = t589;
    *(uint8_t*)0x7fff001feec4 = t590;
    *(uint8_t*)0x7fff001feec3 = t591;
    *(uint8_t*)0x7fff001feec2 = t592;
    *(uint8_t*)0x7fff001feec1 = t593;
    *(uint64_t*)0x7fff001feec0 = v5946;

    // 0x1806c30cf: mov qword ptr [r12 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t594;
    *(uint8_t*)0x7fff001feee6 = t595;
    *(uint8_t*)0x7fff001feee5 = t596;
    *(uint8_t*)0x7fff001feee4 = t597;
    *(uint8_t*)0x7fff001feee3 = t598;
    *(uint8_t*)0x7fff001feee2 = t599;
    *(uint8_t*)0x7fff001feee1 = t600;
    *(uint64_t*)0x7fff001feee0 = v5995;

    // 0x1806c30d7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t601;
    *(uint8_t*)0x7fff001fef36 = t602;
    *(uint8_t*)0x7fff001fef35 = t603;
    *(uint8_t*)0x7fff001fef34 = t604;
    *(uint8_t*)0x7fff001fef33 = t605;
    *(uint8_t*)0x7fff001fef32 = t606;
    *(uint8_t*)0x7fff001fef31 = t607;
    *(uint64_t*)0x7fff001fef30 = v6228;

    // 0x1806c30df: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v6435;

    // 0x1806c30fd: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t608;
    *(uint8_t*)0x7fff001fef66 = t609;
    *(uint8_t*)0x7fff001fef65 = t610;
    *(uint8_t*)0x7fff001fef64 = t611;
    *(uint8_t*)0x7fff001fef63 = t612;
    *(uint8_t*)0x7fff001fef62 = t613;
    *(uint8_t*)0x7fff001fef61 = t614;
    *(uint64_t*)0x7fff001fef60 = v6594;

    // 0x1806c31eb: mov qword ptr [r11 + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v6787;

    // 0x1806c322b: mov qword ptr [r11 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t615;
    *(uint8_t*)0x7fff001fefde = t616;
    *(uint8_t*)0x7fff001fefdd = t617;
    *(uint8_t*)0x7fff001fefdc = t618;
    *(uint8_t*)0x7fff001fefdb = t619;
    *(uint8_t*)0x7fff001fefda = t620;
    *(uint8_t*)0x7fff001fefd9 = t621;
    *(uint64_t*)0x7fff001fefd8 = v6862;

    // 0x1806c3257: mov qword ptr [r11 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = t622;
    *(uint8_t*)0x7fff001fefe6 = t623;
    *(uint8_t*)0x7fff001fefe5 = t624;
    *(uint8_t*)0x7fff001fefe4 = t625;
    *(uint8_t*)0x7fff001fefe3 = t626;
    *(uint8_t*)0x7fff001fefe2 = t627;
    *(uint8_t*)0x7fff001fefe1 = t628;
    *(uint64_t*)0x7fff001fefe0 = v6905;

    // 0x1806c326b: mov qword ptr [r11 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v6926;

    // 0x1810a1138: push rbp
    *(uint8_t*)0x7fff001fee37 = t629;
    *(uint8_t*)0x7fff001fee36 = t630;
    *(uint8_t*)0x7fff001fee35 = t631;
    *(uint8_t*)0x7fff001fee34 = t632;
    *(uint8_t*)0x7fff001fee33 = t633;
    *(uint8_t*)0x7fff001fee32 = t634;
    *(uint8_t*)0x7fff001fee31 = t635;
    *(uint64_t*)0x7fff001fee30 = v7043;

    // 0x1810a1147: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t636;
    *(uint8_t*)0x7fff001fed0e = t637;
    *(uint8_t*)0x7fff001fed0d = t638;
    *(uint8_t*)0x7fff001fed0c = t639;
    *(uint8_t*)0x7fff001fed0b = t640;
    *(uint8_t*)0x7fff001fed0a = t641;
    *(uint8_t*)0x7fff001fed09 = t642;
    *(uint64_t*)0x7fff001fed08 = v7070;

    // 0x1810a1153: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t643;
    *(uint8_t*)0x7fff001fed96 = t644;
    *(uint8_t*)0x7fff001fed95 = t645;
    *(uint8_t*)0x7fff001fed94 = t646;
    *(uint8_t*)0x7fff001fed93 = t647;
    *(uint8_t*)0x7fff001fed92 = t648;
    *(uint8_t*)0x7fff001fed91 = t649;
    *(uint64_t*)0x7fff001fed90 = v7083;

    // 0x1810a116a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0x98;
    *(uint8_t*)0x7fff001fee0d = 0x9c;
    *(uint8_t*)0x7fff001fee0c = 0x14;
    *(uint8_t*)0x7fff001fee0b = 0x91;
    *(uint8_t*)0x7fff001fee0a = 0x17;
    *(uint8_t*)0x7fff001fee09 = 0x98;
    *(uint64_t*)0x7fff001fee08 = v7098;

    // 0x1810a1185: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8f469dc7f9cd9d2f;

    // 0x1810a1188: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1810a1199: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8f469dc7f9cd9d30;

    // 0x1810a11ad: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v7155;

    // 0x1810a11cf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7096;

    // 0x1810a11dc: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7219;

    // 0x1810a11ed: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xdf;
    *(uint8_t*)0x7fff001fec86 = 0xa4;
    *(uint8_t*)0x7fff001fec85 = 0xc1;
    *(uint8_t*)0x7fff001fec84 = 0x94;
    *(uint8_t*)0x7fff001fec83 = 0xdd;
    *(uint8_t*)0x7fff001fec82 = 0x21;
    *(uint8_t*)0x7fff001fec81 = 0xae;
    *(uint64_t*)0x7fff001fec80 = v7242;

    // 0x1810a11ff: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t650;
    *(uint8_t*)0x7fff001fec8e = t651;
    *(uint8_t*)0x7fff001fec8d = t652;
    *(uint8_t*)0x7fff001fec8c = t653;
    *(uint8_t*)0x7fff001fec8b = t654;
    *(uint8_t*)0x7fff001fec8a = t655;
    *(uint8_t*)0x7fff001fec89 = t656;
    *(uint64_t*)0x7fff001fec88 = v7263;

    // 0x1810a120b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t657;
    *(uint8_t*)0x7fff001fed66 = t658;
    *(uint8_t*)0x7fff001fed65 = t659;
    *(uint8_t*)0x7fff001fed64 = t660;
    *(uint8_t*)0x7fff001fed63 = t661;
    *(uint8_t*)0x7fff001fed62 = t662;
    *(uint8_t*)0x7fff001fed61 = t663;
    *(uint64_t*)0x7fff001fed60 = v7282;

    // 0x1810a1217: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v7295;

    // 0x1810a1223: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t664;
    *(uint8_t*)0x7fff001fed36 = t665;
    *(uint8_t*)0x7fff001fed35 = t666;
    *(uint8_t*)0x7fff001fed34 = t667;
    *(uint8_t*)0x7fff001fed33 = t668;
    *(uint8_t*)0x7fff001fed32 = t669;
    *(uint8_t*)0x7fff001fed31 = t670;
    *(uint64_t*)0x7fff001fed30 = v7308;

    // 0x1810a1232: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t671;
    *(uint8_t*)0x7fff001fed5e = t672;
    *(uint8_t*)0x7fff001fed5d = t673;
    *(uint8_t*)0x7fff001fed5c = t674;
    *(uint8_t*)0x7fff001fed5b = t675;
    *(uint8_t*)0x7fff001fed5a = t676;
    *(uint8_t*)0x7fff001fed59 = t677;
    *(uint64_t*)0x7fff001fed58 = v7321;

    // 0x1810a1241: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t678;
    *(uint8_t*)0x7fff001fec7e = t679;
    *(uint8_t*)0x7fff001fec7d = t680;
    *(uint8_t*)0x7fff001fec7c = t681;
    *(uint8_t*)0x7fff001fec7b = t682;
    *(uint8_t*)0x7fff001fec7a = t683;
    *(uint8_t*)0x7fff001fec79 = t684;
    *(uint64_t*)0x7fff001fec78 = v7334;

    // 0x1810a1250: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t685;
    *(uint8_t*)0x7fff001fed2e = t686;
    *(uint8_t*)0x7fff001fed2d = t687;
    *(uint8_t*)0x7fff001fed2c = t688;
    *(uint8_t*)0x7fff001fed2b = t689;
    *(uint8_t*)0x7fff001fed2a = t690;
    *(uint8_t*)0x7fff001fed29 = t691;
    *(uint64_t*)0x7fff001fed28 = v7347;

    // 0x1810a125f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v7360;

    // 0x1810a126e: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t692;
    *(uint8_t*)0x7fff001fec96 = t693;
    *(uint8_t*)0x7fff001fec95 = t694;
    *(uint8_t*)0x7fff001fec94 = t695;
    *(uint8_t*)0x7fff001fec93 = t696;
    *(uint8_t*)0x7fff001fec92 = t697;
    *(uint8_t*)0x7fff001fec91 = t698;
    *(uint64_t*)0x7fff001fec90 = v7373;

    // 0x1810a127d: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t699;
    *(uint8_t*)0x7fff001fec76 = t700;
    *(uint8_t*)0x7fff001fec75 = t701;
    *(uint8_t*)0x7fff001fec74 = t702;
    *(uint8_t*)0x7fff001fec73 = t703;
    *(uint8_t*)0x7fff001fec72 = t704;
    *(uint8_t*)0x7fff001fec71 = t705;
    *(uint64_t*)0x7fff001fec70 = v7386;

    // 0x1810a128c: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v7399;

    // 0x1810a129b: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7412;

    // 0x1810a12aa: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7425;

    // 0x1810a12b9: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t706;
    *(uint8_t*)0x7fff001fec4e = t707;
    *(uint8_t*)0x7fff001fec4d = t708;
    *(uint8_t*)0x7fff001fec4c = t709;
    *(uint8_t*)0x7fff001fec4b = t710;
    *(uint8_t*)0x7fff001fec4a = t711;
    *(uint8_t*)0x7fff001fec49 = t712;
    *(uint64_t*)0x7fff001fec48 = v7438;

    // 0x1810a12c8: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v7451;

    // 0x1810a12d7: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v7464;

    // 0x1810a12e6: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t713;
    *(uint8_t*)0x7fff001fec5e = t714;
    *(uint8_t*)0x7fff001fec5d = t715;
    *(uint8_t*)0x7fff001fec5c = t716;
    *(uint8_t*)0x7fff001fec5b = t717;
    *(uint8_t*)0x7fff001fec5a = t718;
    *(uint8_t*)0x7fff001fec59 = t719;
    *(uint64_t*)0x7fff001fec58 = v7477;

    // 0x1810a12f5: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t720;
    *(uint8_t*)0x7fff001fec56 = t721;
    *(uint8_t*)0x7fff001fec55 = t722;
    *(uint8_t*)0x7fff001fec54 = t723;
    *(uint8_t*)0x7fff001fec53 = t724;
    *(uint8_t*)0x7fff001fec52 = t725;
    *(uint8_t*)0x7fff001fec51 = t726;
    *(uint64_t*)0x7fff001fec50 = v7490;

    // 0x1810a133b: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1362: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1369: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a13ad: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7718;

    // 0x1810a13df: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xa3;
    *(uint8_t*)0x7fff001fedae = 0xac;
    *(uint8_t*)0x7fff001fedad = 0x6b;
    *(uint8_t*)0x7fff001fedac = 0xc2;
    *(uint8_t*)0x7fff001fedab = 0xfc;
    *(uint8_t*)0x7fff001fedaa = 0xc7;
    *(uint8_t*)0x7fff001feda9 = 0x66;
    *(uint64_t*)0x7fff001feda8 = v7762;

    // 0x1810a13ed: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7712;

    // 0x1810a1411: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a142f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1434: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1471: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1e9b526f68505e49;

    // 0x1810a1477: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v7998;

    // 0x1810a148a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1e9b526f68505e4a;

    // 0x1810a1493: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8028;

    // 0x1810a14a4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xc1;
    *(uint8_t*)0x7fff001fecbe = 0xb3;
    *(uint8_t*)0x7fff001fecbd = 0xa1;
    *(uint8_t*)0x7fff001fecbc = 0x19;
    *(uint8_t*)0x7fff001fecbb = 0x41;
    *(uint8_t*)0x7fff001fecba = 0x60;
    *(uint8_t*)0x7fff001fecb9 = 0xdf;
    *(uint64_t*)0x7fff001fecb8 = v8045;

    // 0x1810a14bb: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xe2;
    *(uint8_t*)0x7fff001fecb6 = 0xe;
    *(uint8_t*)0x7fff001fecb5 = 0xdf;
    *(uint8_t*)0x7fff001fecb4 = 0x84;
    *(uint8_t*)0x7fff001fecb3 = 0x64;
    *(uint8_t*)0x7fff001fecb2 = 0x3f;
    *(uint8_t*)0x7fff001fecb1 = 0x31;
    *(uint64_t*)0x7fff001fecb0 = v8073;

    // 0x1810a14c8: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v7033;

    // 0x1810a14e9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x69ddd109b3ce186;

    // 0x1810a14f0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8152;

    // 0x1810a14fa: imul ecx, dword ptr [rbp - 0x100], 0x392c5e6d
    *(bytes<0>*)<sym> = t727;

    // 0x1810a1527: and r9d, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x1810a152a: and edx, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x1810a152c: and r13d, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x1810a1538: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t729;
    *(uint8_t*)0x7fff001fecc6 = t730;
    *(uint8_t*)0x7fff001fecc5 = t731;
    *(uint8_t*)0x7fff001fecc4 = t732;
    *(uint8_t*)0x7fff001fecc3 = t733;
    *(uint8_t*)0x7fff001fecc2 = t734;
    *(uint8_t*)0x7fff001fecc1 = t735;
    *(uint64_t*)0x7fff001fecc0 = v8182;

    // 0x1810a153f: shr eax, 0xb
    *(bytes<0>*)<sym> = t736;

    // 0x1810a1546: and eax, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x1810a1551: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a155c: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1568: and edx, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x1810a1570: and ebx, esi
    *(bytes<0>*)<sym> = t738;

    // 0x1810a1572: shl esi, 0xb
    *(bytes<0>*)<sym> = t739;

    // 0x1810a1575: or esi, r13d
    *(bytes<0>*)<sym> = t740;

    // 0x1810a157f: shr r13d, 0x16
    *(bytes<0>*)<sym> = t741;

    // 0x1810a1589: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1594: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a15a4: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a15b2: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a15cd: shl r13d, 0x16
    *(bytes<0>*)<sym> = t742;

    // 0x1810a15d1: and esi, 0x3fffff
    *(bytes<0>*)<sym> = t743;

    // 0x1810a15d7: or esi, r13d
    *(bytes<0>*)<sym> = t744;

    // 0x1810a15e6: sub eax, esi
    *(bytes<0>*)<sym> = t745;

    // 0x1810a15e8: add eax, 0xea04e530
    *(bytes<0>*)<sym> = t746;

    // 0x1810a15f4: add eax, esi
    *(bytes<0>*)<sym> = t747;

    // 0x1810a15f6: mov dword ptr [r11 + r12], eax
    *(uint8_t*)0x7fff001fec23 = t748;
    *(uint8_t*)0x7fff001fec22 = t749;
    *(uint8_t*)0x7fff001fec21 = t750;
    *(uint32_t*)0x7fff001fec20 = v8623;

    // 0x1810a162e: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v8679;

    // 0x1810a164c: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xc8;
    *(uint8_t*)0x7fff001fecae = 0x34;
    *(uint8_t*)0x7fff001fecad = 0xe2;
    *(uint8_t*)0x7fff001fecac = 0xa6;
    *(uint8_t*)0x7fff001fecab = 0x2c;
    *(uint8_t*)0x7fff001fecaa = 0xaf;
    *(uint8_t*)0x7fff001feca9 = 0x85;
    *(uint64_t*)0x7fff001feca8 = v8718;

    // 0x1810a1662: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0xac;
    *(uint8_t*)0x7fff001feca6 = 0x47;
    *(uint8_t*)0x7fff001feca5 = 0x9a;
    *(uint8_t*)0x7fff001feca4 = 0x66;
    *(uint8_t*)0x7fff001feca3 = 0x55;
    *(uint8_t*)0x7fff001feca2 = 0xb4;
    *(uint8_t*)0x7fff001feca1 = 0xe1;
    *(uint64_t*)0x7fff001feca0 = v8745;

    // 0x1810a166d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8764;

    // 0x1810a16c5: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint128_t*)0x7fff001fec20 = 0xac479a6655b4e1c6;

    // 0x1810a1781: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8933;

    // 0x1810a17a7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x7c;
    *(uint8_t*)0x7fff001fedb6 = 0x10;
    *(uint8_t*)0x7fff001fedb5 = 0x88;
    *(uint8_t*)0x7fff001fedb4 = 0x29;
    *(uint8_t*)0x7fff001fedb3 = 0xb4;
    *(uint8_t*)0x7fff001fedb2 = 0xaf;
    *(uint8_t*)0x7fff001fedb1 = 0x80;
    *(uint64_t*)0x7fff001fedb0 = v9018;

    // 0x1810a17fc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfb9dae21147ec45d;

    // 0x1810a1871: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v9226;

    // 0x1810a187f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v9347;

    // 0x1810a1897: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9380;

    // 0x1810a189e: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v9341;

    // 0x1810a18af: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9430;

    // 0x1810a18be: mov qword ptr [r11 + rdx], rax
    *(uint64_t*)0x7fff001fec20 = v9322;

    // 0x1810a1912: mov word ptr [r14 + rdx], r11w
    *(uint16_t*)0x7fff001fec20 = 0x1e36;

    // 0x1810a193e: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v9566;

    // 0x1810a1945: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v9345;

    // 0x1810a1963: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v9617;

    // 0x1810a1974: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9648;

    // 0x1810a1989: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v9679;

    // 0x1810a1994: mov qword ptr [r14 + r11], rax
    *(uint64_t*)0x7fff001fec20 = v9322;

    // 0x1810a1a12: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xac;
    *(uint8_t*)0x7fff001fed3e = 0xd7;
    *(uint8_t*)0x7fff001fed3d = 0x66;
    *(uint8_t*)0x7fff001fed3c = 0x79;
    *(uint8_t*)0x7fff001fed3b = 0x19;
    *(uint8_t*)0x7fff001fed3a = 0xcb;
    *(uint8_t*)0x7fff001fed39 = 0x1d;
    *(uint64_t*)0x7fff001fed38 = v9823;

    // 0x1810a1a51: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xac;
    *(uint8_t*)0x7fff001fecd6 = 0xd7;
    *(uint8_t*)0x7fff001fecd5 = 0x66;
    *(uint8_t*)0x7fff001fecd4 = 0x79;
    *(uint8_t*)0x7fff001fecd3 = 0x19;
    *(uint8_t*)0x7fff001fecd2 = 0xcb;
    *(uint8_t*)0x7fff001fecd1 = 0x1d;
    *(uint64_t*)0x7fff001fecd0 = v9887;

    // 0x1810a1a90: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xac;
    *(uint8_t*)0x7fff001fecee = 0xd7;
    *(uint8_t*)0x7fff001feced = 0x66;
    *(uint8_t*)0x7fff001fecec = 0x79;
    *(uint8_t*)0x7fff001feceb = 0x19;
    *(uint8_t*)0x7fff001fecea = 0xcb;
    *(uint8_t*)0x7fff001fece9 = 0x1d;
    *(uint64_t*)0x7fff001fece8 = v9951;

    // 0x1810a1acf: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xac;
    *(uint8_t*)0x7fff001fecde = 0xd7;
    *(uint8_t*)0x7fff001fecdd = 0x66;
    *(uint8_t*)0x7fff001fecdc = 0x79;
    *(uint8_t*)0x7fff001fecdb = 0x19;
    *(uint8_t*)0x7fff001fecda = 0xcb;
    *(uint8_t*)0x7fff001fecd9 = 0x1d;
    *(uint64_t*)0x7fff001fecd8 = v10015;

    // 0x1810a1b0e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xac;
    *(uint8_t*)0x7fff001fece6 = 0xd7;
    *(uint8_t*)0x7fff001fece5 = 0x66;
    *(uint8_t*)0x7fff001fece4 = 0x79;
    *(uint8_t*)0x7fff001fece3 = 0x19;
    *(uint8_t*)0x7fff001fece2 = 0xcb;
    *(uint8_t*)0x7fff001fece1 = 0x1d;
    *(uint64_t*)0x7fff001fece0 = v10079;

    // 0x1810a1b49: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t751;
    *(uint8_t*)0x7fff001fed6e = t752;
    *(uint8_t*)0x7fff001fed6d = t753;
    *(uint8_t*)0x7fff001fed6c = t754;
    *(uint8_t*)0x7fff001fed6b = t755;
    *(uint8_t*)0x7fff001fed6a = t756;
    *(uint8_t*)0x7fff001fed69 = t757;
    *(uint64_t*)0x7fff001fed68 = v10119;

    // 0x1810a1b78: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10190;

    // 0x1810a1c1c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10339;

    // 0x1810a1c2c: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xc;

    // 0x1810a1c44: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1ced: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10627;

    // 0x1810a1cfc: cmp eax, edx
    *(bytes<0>*)<sym> = 0xc;

    // 0x1810a1d11: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1d5e: test sil, 4
    *(bytes<0>*)<sym> = 0x4;

    // 0x1810a1d95: test dil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1810a1da0: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810a1da9: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0x6;

    // 0x1810a1e1d: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fec20 = v11062;

    // 0x1810a1e3e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11122;

    // 0x1810a1eb3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11252;

    // 0x1810a1eba: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v11271;

    // 0x1810a1ef6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11366;

    // 0x1810a1efd: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v11385;

    // 0x1810a1f22: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11426;

    // 0x1810a1f93: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x9;
    *(uint8_t*)0x7fff001fed7e = 0xb8;
    *(uint8_t*)0x7fff001fed7d = 0x8b;
    *(uint8_t*)0x7fff001fed7c = 0x47;
    *(uint8_t*)0x7fff001fed7b = 0xa9;
    *(uint8_t*)0x7fff001fed7a = 0xf7;
    *(uint8_t*)0x7fff001fed79 = 0x1f;
    *(uint64_t*)0x7fff001fed78 = v11556;

    // 0x1810a202d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11729;

    // 0x1810a203a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11746;

    // 0x1810a2049: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v11767;

    // 0x1810a209e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6d63b5e35fe16a7a;

    // 0x1810a20b1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11891;

    // 0x1810a2121: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x2a;

    // 0x1810a212a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12036;

    // 0x1810a21cc: mov qword ptr [r14 + rcx], rax
    *(uint64_t*)0x7fff001fec20 = v12212;

    // 0x1810a21d8: mov qword ptr [rax + rcx], r15
    *(uint64_t*)0x7fff001fec20 = v11765;

    // 0x1810a21f3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc6337c06d1b517a3;

    // 0x1810a2219: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12289;

    // 0x1810a224c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xc2;
    *(uint8_t*)0x7fff001fed86 = 0x8c;
    *(uint8_t*)0x7fff001fed85 = 0x75;
    *(uint8_t*)0x7fff001fed84 = 0x5c;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xa7;
    *(uint8_t*)0x7fff001fed81 = 0xdc;
    *(uint64_t*)0x7fff001fed80 = v12360;

    // 0x1810a22e3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12541;

    // 0x1810a22fd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe962428aa41a19d0;

    // 0x1810a2305: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1810a234a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4b8e2a3775f9fd2d;

    // 0x1810a2351: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1810a2367: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xfc;
    *(uint8_t*)0x7fff001fecfa = 0xf9;
    *(uint8_t*)0x7fff001fecf9 = 0x51;
    *(uint64_t*)0x7fff001fecf8 = v12277;

    // 0x1810a239a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7cdf2ba4d3c43af6;

    // 0x1810a23a6: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1810a23da: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12829;

    // 0x1810a23e8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xa9;
    *(uint8_t*)0x7fff001fedee = 0xf0;
    *(uint8_t*)0x7fff001feded = 0x3f;
    *(uint8_t*)0x7fff001fedec = 0x71;
    *(uint8_t*)0x7fff001fedeb = 0x4b;
    *(uint8_t*)0x7fff001fedea = 0xfe;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v12860;

    // 0x1810a23f2: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xdd;
    *(uint8_t*)0x7fff001fed06 = 0x22;
    *(uint8_t*)0x7fff001fed05 = 0x5c;
    *(uint8_t*)0x7fff001fed04 = 0x5b;
    *(uint8_t*)0x7fff001fed03 = 0x25;
    *(uint8_t*)0x7fff001fed02 = 0x2d;
    *(uint8_t*)0x7fff001fed01 = 0x50;
    *(uint64_t*)0x7fff001fed00 = v12558;

    // 0x1810a2497: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13066;

    // 0x1810a24af: cmp rbx, rcx
    *(bytes<0>*)<sym> = t758;

    // 0x1810a24f2: cmp r12, rcx
    *(bytes<0>*)<sym> = t759;

    // 0x1810a24f9: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t760;
    *(uint8_t*)0x7fff001fee2d = t760;

    // 0x1810a2536: cmp r12, rcx
    *(bytes<0>*)<sym> = t761;

    // 0x1810a253d: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t762;
    *(uint8_t*)0x7fff001fee2e = t762;

    // 0x1810a2572: mov qword ptr [rbx + rcx], r10
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x60;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x4;
    *(uint64_t*)0x7fff001fec20 = v13304;

    // 0x1810a25a4: movzx eax, r8b
    *(bytes<0>*)<sym> = t763;
    *(bytes<0>*)<sym> = t764;

    // 0x1810a25a8: and eax, r9d
    *(bytes<0>*)<sym> = t765;

    // 0x1810a25b2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t766;
    *(uint8_t*)0x7fff001fedf6 = t767;
    *(uint8_t*)0x7fff001fedf5 = t768;
    *(uint8_t*)0x7fff001fedf4 = t769;
    *(uint8_t*)0x7fff001fedf3 = t770;
    *(uint8_t*)0x7fff001fedf2 = t771;
    *(uint8_t*)0x7fff001fedf1 = t772;
    *(uint64_t*)0x7fff001fedf0 = v13396;

    // 0x1810a25bc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t773;
    *(uint8_t*)0x7fff001fee16 = t774;
    *(uint8_t*)0x7fff001fee15 = t775;
    *(uint8_t*)0x7fff001fee14 = t776;
    *(uint8_t*)0x7fff001fee13 = t777;
    *(uint8_t*)0x7fff001fee12 = t778;
    *(uint8_t*)0x7fff001fee11 = t779;
    *(uint64_t*)0x7fff001fee10 = v13420;

    // 0x1810a25ec: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13484;

    // 0x1810a260d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13536;

    // 0x1810a2628: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t780;
    *(uint8_t*)0x7fff001fee46 = t781;
    *(uint8_t*)0x7fff001fee45 = t782;
    *(uint8_t*)0x7fff001fee44 = t783;
    *(uint8_t*)0x7fff001fee43 = t784;
    *(uint8_t*)0x7fff001fee42 = t785;
    *(uint8_t*)0x7fff001fee41 = t786;
    *(uint64_t*)0x7fff001fee40 = v13428;

    // 0x1810a262b: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t787;
    *(uint8_t*)0x7fff001fee4e = t788;
    *(uint8_t*)0x7fff001fee4d = t789;
    *(uint8_t*)0x7fff001fee4c = t790;
    *(uint8_t*)0x7fff001fee4b = t791;
    *(uint8_t*)0x7fff001fee4a = t792;
    *(uint8_t*)0x7fff001fee49 = t793;
    *(uint64_t*)0x7fff001fee48 = v13562;

    // 0x1810a2650: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13622;

    // 0x1810a2673: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t794;
    *(uint8_t*)0x7fff001fed5e = t795;
    *(uint8_t*)0x7fff001fed5d = t796;
    *(uint8_t*)0x7fff001fed5c = t797;
    *(uint8_t*)0x7fff001fed5b = t798;
    *(uint8_t*)0x7fff001fed5a = t799;
    *(uint8_t*)0x7fff001fed59 = t800;
    *(uint64_t*)0x7fff001fed58 = v13660;

    // 0x1810a268d: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t801;
    *(uint8_t*)0x7fff001fee7e = t802;
    *(uint8_t*)0x7fff001fee7d = t803;
    *(uint8_t*)0x7fff001fee7c = t804;
    *(uint8_t*)0x7fff001fee7b = t805;
    *(uint8_t*)0x7fff001fee7a = t806;
    *(uint8_t*)0x7fff001fee79 = t807;
    *(uint64_t*)0x7fff001fee78 = v13709;

    // 0x1810a26a4: imul edx, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t808;

    // 0x1810a26b5: add edx, r9d
    *(bytes<0>*)<sym> = t809;

    // 0x1810a26b8: add edx, 0xe84c717c
    *(bytes<0>*)<sym> = t810;

    // 0x1810a26f4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13807;

    // 0x1810a2757: mov qword ptr [r8 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t811;
    *(uint8_t*)0x7fff001feebe = t812;
    *(uint8_t*)0x7fff001feebd = t813;
    *(uint8_t*)0x7fff001feebc = t814;
    *(uint8_t*)0x7fff001feebb = t815;
    *(uint8_t*)0x7fff001feeba = t816;
    *(uint8_t*)0x7fff001feeb9 = t817;
    *(uint64_t*)0x7fff001feeb8 = v13965;

    // 0x1810a279c: mov qword ptr [r8 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t818;
    *(uint8_t*)0x7fff001feec6 = t819;
    *(uint8_t*)0x7fff001feec5 = t820;
    *(uint8_t*)0x7fff001feec4 = t821;
    *(uint8_t*)0x7fff001feec3 = t822;
    *(uint8_t*)0x7fff001feec2 = t823;
    *(uint8_t*)0x7fff001feec1 = t824;
    *(uint64_t*)0x7fff001feec0 = v14042;

    // 0x1810a27aa: mov qword ptr [r8 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t825;
    *(uint8_t*)0x7fff001feefe = t826;
    *(uint8_t*)0x7fff001feefd = t827;
    *(uint8_t*)0x7fff001feefc = t828;
    *(uint8_t*)0x7fff001feefb = t829;
    *(uint8_t*)0x7fff001feefa = t830;
    *(uint8_t*)0x7fff001feef9 = t831;
    *(uint64_t*)0x7fff001feef8 = v14061;

    // 0x1810a27ef: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t832;
    *(uint8_t*)0x7fff001fef0e = t833;
    *(uint8_t*)0x7fff001fef0d = t834;
    *(uint8_t*)0x7fff001fef0c = t835;
    *(uint8_t*)0x7fff001fef0b = t836;
    *(uint8_t*)0x7fff001fef0a = t837;
    *(uint8_t*)0x7fff001fef09 = t838;
    *(uint64_t*)0x7fff001fef08 = v14131;

    // 0x1810a2825: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t839;
    *(uint8_t*)0x7fff001fef36 = t840;
    *(uint8_t*)0x7fff001fef35 = t841;
    *(uint8_t*)0x7fff001fef34 = t842;
    *(uint8_t*)0x7fff001fef33 = t843;
    *(uint8_t*)0x7fff001fef32 = t844;
    *(uint8_t*)0x7fff001fef31 = t845;
    *(uint64_t*)0x7fff001fef30 = v14208;

    // 0x1810a2844: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t846;
    *(uint8_t*)0x7fff001fef3e = t847;
    *(uint8_t*)0x7fff001fef3d = t848;
    *(uint8_t*)0x7fff001fef3c = t849;
    *(uint8_t*)0x7fff001fef3b = t850;
    *(uint8_t*)0x7fff001fef3a = t851;
    *(uint8_t*)0x7fff001fef39 = t852;
    *(uint64_t*)0x7fff001fef38 = v14243;

    // 0x1810a285f: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t853;
    *(uint8_t*)0x7fff001fef66 = t854;
    *(uint8_t*)0x7fff001fef65 = t855;
    *(uint8_t*)0x7fff001fef64 = t856;
    *(uint8_t*)0x7fff001fef63 = t857;
    *(uint8_t*)0x7fff001fef62 = t858;
    *(uint8_t*)0x7fff001fef61 = t859;
    *(uint64_t*)0x7fff001fef60 = v14278;

    // 0x1810a2877: mov qword ptr [r8 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t860;
    *(uint8_t*)0x7fff001fef7e = t861;
    *(uint8_t*)0x7fff001fef7d = t862;
    *(uint8_t*)0x7fff001fef7c = t863;
    *(uint8_t*)0x7fff001fef7b = t864;
    *(uint8_t*)0x7fff001fef7a = t865;
    *(uint8_t*)0x7fff001fef79 = t866;
    *(uint64_t*)0x7fff001fef78 = v14311;

    // 0x1810a28b7: mov edx, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x1810a28bf: movzx edx, dl
    *(bytes<0>*)<sym> = t868;
    *(bytes<0>*)<sym> = t869;

    // 0x1810a28c2: and edx, ecx
    *(bytes<0>*)<sym> = t870;

    // 0x1810a28ca: or edx, eax
    *(bytes<0>*)<sym> = t871;

    // 0x1810a2911: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t872;
    *(uint8_t*)0x7fff001fef96 = t873;
    *(uint8_t*)0x7fff001fef95 = t874;
    *(uint8_t*)0x7fff001fef94 = t875;
    *(uint8_t*)0x7fff001fef93 = t876;
    *(uint8_t*)0x7fff001fef92 = t877;
    *(uint8_t*)0x7fff001fef91 = t878;
    *(uint64_t*)0x7fff001fef90 = v14509;

    // 0x1810a2918: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t879;
    *(uint8_t*)0x7fff001fef9e = t880;
    *(uint8_t*)0x7fff001fef9d = t881;
    *(uint8_t*)0x7fff001fef9c = t882;
    *(uint8_t*)0x7fff001fef9b = t883;
    *(uint8_t*)0x7fff001fef9a = t884;
    *(uint8_t*)0x7fff001fef99 = t885;
    *(uint64_t*)0x7fff001fef98 = v14517;

    // 0x1810a2980: mov ebx, r14d
    *(bytes<0>*)<sym> = t886;

    // 0x1810a2983: shr ebx, 6
    *(bytes<0>*)<sym> = t887;

    // 0x1810a2986: and ebx, 1
    *(bytes<0>*)<sym> = t888;

    // 0x1810a29dc: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t889;
    *(uint8_t*)0x7fff001fefb6 = t890;
    *(uint8_t*)0x7fff001fefb5 = t891;
    *(uint8_t*)0x7fff001fefb4 = t892;
    *(uint8_t*)0x7fff001fefb3 = t893;
    *(uint8_t*)0x7fff001fefb2 = t894;
    *(uint8_t*)0x7fff001fefb1 = t895;
    *(uint64_t*)0x7fff001fefb0 = v14777;

    // 0x1810a2a75: mov qword ptr [r8 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t896;
    *(uint8_t*)0x7fff001fefbe = t897;
    *(uint8_t*)0x7fff001fefbd = t898;
    *(uint8_t*)0x7fff001fefbc = t899;
    *(uint8_t*)0x7fff001fefbb = t900;
    *(uint8_t*)0x7fff001fefba = t901;
    *(uint8_t*)0x7fff001fefb9 = t902;
    *(uint64_t*)0x7fff001fefb8 = v14888;

    // 0x1810a2a7c: mov qword ptr [r8 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t903;
    *(uint8_t*)0x7fff001fefc6 = t904;
    *(uint8_t*)0x7fff001fefc5 = t905;
    *(uint8_t*)0x7fff001fefc4 = t906;
    *(uint8_t*)0x7fff001fefc3 = t907;
    *(uint8_t*)0x7fff001fefc2 = t908;
    *(uint8_t*)0x7fff001fefc1 = t909;
    *(uint64_t*)0x7fff001fefc0 = v14955;

    // 0x1810a2a83: mov qword ptr [r8 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t910;
    *(uint8_t*)0x7fff001fefce = t911;
    *(uint8_t*)0x7fff001fefcd = t912;
    *(uint8_t*)0x7fff001fefcc = t913;
    *(uint8_t*)0x7fff001fefcb = t914;
    *(uint8_t*)0x7fff001fefca = t915;
    *(uint8_t*)0x7fff001fefc9 = t916;
    *(uint64_t*)0x7fff001fefc8 = v14963;

    // 0x1810a2ae0: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v15092;

    // 0x1810a2b2d: mov qword ptr [r8 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x2c;
    *(uint8_t*)0x7fff001fefe6 = 0x46;
    *(uint8_t*)0x7fff001fefe5 = 0x65;
    *(uint8_t*)0x7fff001fefe4 = 0x99;
    *(uint8_t*)0x7fff001fefe3 = 0x45;
    *(uint8_t*)0x7fff001fefe2 = 0xd4;
    *(uint8_t*)0x7fff001fefe1 = 0xdb;
    *(uint64_t*)0x7fff001fefe0 = v15168;

    // 0x1810a2ba8: mov qword ptr [r8 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t917;
    *(uint8_t*)0x7fff001fefee = t918;
    *(uint8_t*)0x7fff001fefed = t919;
    *(uint8_t*)0x7fff001fefec = t920;
    *(uint8_t*)0x7fff001fefeb = t921;
    *(uint8_t*)0x7fff001fefea = t922;
    *(uint8_t*)0x7fff001fefe9 = t923;
    *(uint64_t*)0x7fff001fefe8 = v15303;

    // 0x1803fcbde: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x1803fcbe3;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t924;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t925;

    // 0x1803fcbeb: call qword ptr [rax + 0x20]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1803fcbee;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;
```
