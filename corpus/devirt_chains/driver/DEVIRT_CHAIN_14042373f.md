# Devirtualized pseudocode — chain driver_14042373f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042373f` |
| seed | `0x795658f0b0d703c4` |
| insns_emulated | `3697` |
| expected_insns | `1032` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd13f80f4413b4004` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 961 |
| raw mem_writes | 6449 |
| stmts after lifting | 2288 |
| constant-only writes before fold | 1175 |
| constant-only writes after fold  | 1175 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 589 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.83 |

## Final register state (meta.final_regs)

```
   rax = 0xd13f80f4413b2bae
   rcx = 0x0
   rdx = 0x43495041
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd13f80f4413b4006
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2818)
    t2 = (v3567 ^ v3565)
    t3 = (v3571 * v3565)
    t4 = (v3582 >> 0x3c)
    t5 = (v3591 >> 0x20)
    t6 = (v3593 >> (zext<64>(extract<7:0>(v3584)) & 0x3f))
    t7 = (v3563 ^ v3607)
    t8 = (v3609 * v3607)
    t9 = (v3620 >> 0x3c)
   t10 = (v3629 >> 0x20)
   t11 = (v3631 >> (zext<64>(extract<7:0>(v3622)) & 0x3f))
   t12 = (v3600 ^ v3578)
   t13 = (v3645 * v3565)
   t14 = (v3638 ^ v3616)
   t15 = (v3656 * v3607)
   t16 = (v3663 ^ v3652)
   t17 = concat(extract<63:8>(v3652), ((v3684 == 1) ? 0x1 : 0x0))
   t18 = (v3705 ^ v3707)
   t19 = (v3709 * v3707)
   t20 = (v3720 >> 0x3c)
   t21 = (v3729 >> 0x20)
   t22 = (v3731 >> (zext<64>(extract<7:0>(v3722)) & 0x3f))
   t23 = (v3738 ^ v3716)
   t24 = (v3745 * v3707)
   t25 = (v3752 ^ v3674)
   t26 = concat(extract<63:8>(v3569), ((v3782 == 1) ? 0x1 : 0x0))
   t27 = (v3786 ^ v3788)
   t28 = (v3790 * v3788)
   t29 = (v3801 >> 0x3c)
   t30 = (v3810 >> 0x20)
   t31 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t32 = (v3819 ^ v3797)
   t33 = (v3826 * v3788)
   t34 = (v3833 ^ v3674)
   t35 = concat(extract<63:8>(v3674), ((v3852 == 1) ? 0x1 : 0x0))
   t36 = concat(extract<63:8>(v3797), 0x46)
   t37 = concat(extract<63:8>(v3652), (((v3684 == 1) ? 0x1 : 0x0) & ((v3852 == 1) ? 0x1 : 0x0)))
   t38 = concat(extract<63:8>(v3652), ((((v3684 == 1) ? 0x1 : 0x0) & ((v3852 == 1) ? 0x1 : 0x0)) & ((v3782 == 1) ? 0x1 : 0x0)))
   t39 = zext<?>(v3905)
   t40 = zext<?>(v3910)
   t41 = zext<?>(v3920)
   t42 = (v3948 * v3941)
   t43 = (v3954 * v3941)
   t44 = (v3960 * v3941)
   t45 = (v3966 * v3941)
   t46 = (v3972 + v3968)
   t47 = ((v3993 + v3962) + zext<?>(v3976))
   t48 = (v4014 + v3956)
   t49 = ((v4035 + v3950) + zext<?>(v4018))
   t50 = concat(extract<63:8>(v3569), (((v3782 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)))
   t51 = concat(extract<63:8>(v3569), ((((v3782 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) & ((v3852 == 1) ? 0x1 : 0x0)))
   t52 = zext<?>(v4230)
   t53 = zext<?>(v4233)
   t54 = (v4265 | v4252)
   t55 = (v4285 | v4165)
   t56 = (v4287 | v4089)
   t57 = (v4307 | v4124)
   t58 = (v4328 | v4159)
   t59 = (v4342 * v4335)
   t60 = (v4348 + v4344)
   t61 = (v4358 * v2055)
   t62 = (v4681 ^ v4683)
   t63 = (v4685 * v4683)
   t64 = (v4696 >> 0x3c)
   t65 = (v4705 >> 0x20)
   t66 = (v4707 >> (zext<64>(extract<7:0>(v4698)) & 0x3f))
   t67 = (v4714 ^ v4692)
   t68 = (v4735 * v4683)
   t69 = (v4748 ^ v4750)
   t70 = (v4752 * v4750)
   t71 = (v4763 >> 0x3c)
   t72 = (v4772 >> 0x20)
   t73 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t74 = (v4788 ^ v4790)
   t75 = (v4792 * v4790)
   t76 = (v4803 >> 0x3c)
   t77 = (v4812 >> 0x20)
   t78 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t79 = (v4781 ^ v4759)
   t80 = (v4828 * v4750)
   t81 = (v4821 ^ v4799)
   t82 = (v4839 * v4790)
   t83 = (v4746 ^ v4835)
   t84 = (v4868 + v4850)
   t85 = (v4846 ^ v4835)
   t86 = concat(0x0, ((v4900 == 1) ? 0x1 : 0x0))
   t87 = (v4904 ^ v4906)
   t88 = (v4908 * v4906)
   t89 = (v4919 >> 0x3c)
   t90 = (v4928 >> 0x20)
   t91 = (v4930 >> (zext<64>(extract<7:0>(v4921)) & 0x3f))
   t92 = (v4937 ^ v4915)
   t93 = (v4944 * v4906)
   t94 = (v4951 ^ v4835)
   t95 = concat(0x0, ((v4977 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4981)
   t97 = (v4989 ^ v4991)
   t98 = (v4993 * v4991)
   t99 = (v5004 >> 0x3c)
  t100 = (v5013 >> 0x20)
  t101 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
  t102 = (v5022 ^ v5000)
  t103 = (v5029 * v4991)
  t104 = (v5036 ^ v4835)
  t105 = concat(0x0, ((v5055 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v5061)
  t107 = (v4870 * v5069)
  t108 = (v5155 - v5151)
  t109 = (v5165 + v5157)
  t110 = (v5283 - v5246)
  t111 = (v5297 - v5246)
  t112 = (v5299 - v5293)
  t113 = (v5315 + v5307)
  t114 = (v5325 ^ v5327)
  t115 = (v5329 * v5327)
  t116 = (v5340 >> 0x3c)
  t117 = (v5349 >> 0x20)
  t118 = (v5351 >> (zext<64>(extract<7:0>(v5342)) & 0x3f))
  t119 = (v5371 - v5369)
  t120 = (v5373 - v5246)
  t121 = (v5358 ^ v5336)
  t122 = (v5389 * v5327)
  t123 = (v5396 ^ v3674)
  t124 = (v5400 - v5246)
  t125 = (v5407 - v5293)
  t126 = (v5423 - v5431)
  t127 = (v5443 + v5435)
  t128 = (v5246 + v5455)
  t129 = (v5468 + v5369)
  t130 = (v5476 + v5431)
  t131 = (v5492 + v5484)
  t132 = (v5445 * v4234)
  t133 = (v5494 + v5502)
  t134 = zext<?>(v5525)
  t135 = (v5530 ^ v5528)
  t136 = (v5532 * v5528)
  t137 = (v5543 >> 0x3c)
  t138 = (v5552 >> 0x20)
  t139 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
  t140 = (v5570 ^ v5568)
  t141 = (v5572 * v5568)
  t142 = (v5583 >> 0x3c)
  t143 = (v5592 >> 0x20)
  t144 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
  t145 = (v5561 ^ v5539)
  t146 = (v5608 * v5528)
  t147 = (v5601 ^ v5579)
  t148 = (v5619 * v5568)
  t149 = (v5626 ^ v5615)
  t150 = concat(extract<63:8>(v3674), ((v5645 == 0) ? 0x1 : 0x0))
  t151 = (v5655 ^ v5653)
  t152 = (v5657 * v5653)
  t153 = (v5668 >> 0x3c)
  t154 = (v5677 >> 0x20)
  t155 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
  t156 = (v5686 ^ v5664)
  t157 = (v5693 * v5653)
  t158 = (v5700 ^ v5615)
  t159 = concat(0x74938ceee22273, ((v5719 == 0) ? 0x1 : 0x0))
  t160 = (v5526 ^ v5736)
  t161 = (v5738 * v5736)
  t162 = (v5749 >> 0x3c)
  t163 = (v5758 >> 0x20)
  t164 = (v5760 >> (zext<64>(extract<7:0>(v5751)) & 0x3f))
  t165 = (v5767 ^ v5745)
  t166 = (v5894 * v5736)
  t167 = (v5901 ^ v5615)
  t168 = zext<?>(v5912)
  t169 = concat(extract<63:8>(v5913), (((v5719 == 0) ? 0x1 : 0x0) | ((v5645 == 0) ? 0x1 : 0x0)))
  t170 = concat(0x2, ((v5930 == 0) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v5913), ((((v5719 == 0) ? 0x1 : 0x0) | ((v5645 == 0) ? 0x1 : 0x0)) | ((v5930 == 0) ? 0x1 : 0x0)))
  t172 = (v5947 & v5945)
  t173 = zext<?>(v5957)
  t174 = (v5949 | v5958)
  t175 = (v5969 * v5960)
  t176 = (v5971 - v5774)
  t177 = (v5967 * v5774)
  t178 = (v5989 - v5985)
  t179 = -(v5774)
  t180 = (v6037 - v5985)
  t181 = (v6061 + v6071)
  t182 = (v5774 + v6075)
  t183 = -(v6075)
  t184 = (v6091 * v6099)
  t185 = (v6101 + v6083)
  t186 = (v6139 * v6135)
  t187 = (v6145 * v6135)
  t188 = (v5802 - v6018)
  t189 = (v6159 + v6151)
  t190 = (v6187 * v6161)
  t191 = (v6141 + v6133)
  t192 = -(v6133)
  t193 = (v6214 + v6147)
  t194 = (v6206 + v6230)
  t195 = (v6147 - v6230)
  t196 = (v6242 * v6099)
  t197 = (v6250 + v6234)
  t198 = (v6282 * v6264)
  t199 = (v6288 + v6284)
  t200 = (v6290 * v4371)
  t201 = concat(0x74938ceee22273, (((v5719 == 0) ? 0x1 : 0x0) | ((v5930 == 0) ? 0x1 : 0x0)))
  t202 = concat(0x74938ceee22273, ((((v5719 == 0) ? 0x1 : 0x0) | ((v5930 == 0) ? 0x1 : 0x0)) | ((v5645 == 0) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v6602), 0x0)
  t204 = zext<?>(v6661)
  t205 = concat(extract<63:8>(v6671), extract<7:0>((v6659 + v6577)))
  t206 = concat(extract<63:8>(v6602), (((~(v6683) & ~(v6687)) == 1) ? 0x1 : 0x0))
  t207 = concat(extract<63:8>(v6602), ((((~(v6683) & ~(v6687)) == 1) ? 0x1 : 0x0) << 0x5))
  t208 = concat(extract<63:8>(v6671), (extract<7:0>((v6659 + v6577)) & 0x1f))
  t209 = concat(extract<63:8>(v6671), ((extract<7:0>((v6659 + v6577)) & 0x1f) | ((((~(v6683) & ~(v6687)) == 1) ? 0x1 : 0x0) << 0x5)))
  t210 = zext<?>(v6740)
  t211 = (v6750 * v6743)
  t212 = -(v6782)
  t213 = (v4728 - v6778)
  t214 = (v6834 + v6850)
  t215 = (v6842 + v6850)
  t216 = -(v6854)
  t217 = (v6870 * v6878)
  t218 = (v6862 + v6880)
  t219 = (v6916 * v6264)
  t220 = (v6922 + v6918)
  t221 = (v6924 * v5804)
  t222 = (v7002 + v7000)
  t223 = -(v7004)
  t224 = (v7014 - v5455)
  t225 = (v7024 + v7016)
  t226 = (v7040 * v7042)
  t227 = (v7048 + v7044)
  t228 = (v7088 * v7062)
  t229 = (v7080 + v7102)
  t230 = -(v7102)
  t231 = (v7122 - v7062)
  t232 = (v7145 + v7124)
  t233 = (v7106 + v7161)
  t234 = (v7114 - v7161)
  t235 = (v7173 * v6878)
  t236 = (v7181 + v7165)
  t237 = (v7257 + v5804)
  t238 = (v7259 + v7269)
  t239 = zext<?>(v7304)
  t240 = zext<?>(v7313)
  t241 = zext<?>(v7318)
  t242 = zext<?>(v7329)
  t243 = zext<?>(v7368)
  t244 = zext<?>(v7381)
  t245 = (v7276 >> 0x20)
  t246 = zext<?>(v7413)
  t247 = zext<?>(v7422)
  t248 = zext<?>(v7427)
  t249 = zext<?>(v7438)
  t250 = zext<?>(v7461)
  t251 = zext<?>(v7474)
  t252 = zext<?>(v7522)
  t253 = zext<?>(v7527)
  t254 = zext<?>(v7538)
  t255 = zext<?>(v7561)
  t256 = zext<?>(v7574)
  t257 = zext<?>(v7614)
  t258 = zext<?>(v7619)
  t259 = zext<?>(v7630)
  t260 = zext<?>(v7653)
  t261 = zext<?>(v7666)
  t262 = (v7690 + v7682)
  t263 = (v7682 + v5265)
  t264 = (v7704 - v7700)
  t265 = (v7720 + v7712)
  t266 = (v7734 + v7492)
  t267 = (v7744 + v7700)
  t268 = (v7760 + v7752)
  t269 = (v7831 * v7042)
  t270 = (v7845 + v7837)
  t271 = (v7837 - v7855)
  t272 = (v7867 + v7859)
  t273 = (v7859 - v7877)
  t274 = (v7889 + v7881)
  t275 = (v7891 * v4234)
  t276 = (v7833 + v7002)
  t277 = (v7911 + v7855)
  t278 = (v7919 + v7877)
  t279 = (v7927 + v7899)
  t280 = (v7943 + v7935)
  t281 = (v7945 + v5506)
  t282 = extract<63:56>(v2048)
  t283 = extract<55:48>(v2048)
  t284 = extract<47:40>(v2048)
  t285 = extract<39:32>(v2048)
  t286 = extract<31:24>(v2048)
  t287 = extract<23:16>(v2048)
  t288 = extract<15:8>(v2048)
  t289 = extract<63:56>(v2050)
  t290 = extract<55:48>(v2050)
  t291 = extract<47:40>(v2050)
  t292 = extract<39:32>(v2050)
  t293 = extract<31:24>(v2050)
  t294 = extract<23:16>(v2050)
  t295 = extract<15:8>(v2050)
  t296 = extract<63:56>(v2054)
  t297 = extract<55:48>(v2054)
  t298 = extract<47:40>(v2054)
  t299 = extract<39:32>(v2054)
  t300 = extract<31:24>(v2054)
  t301 = extract<23:16>(v2054)
  t302 = extract<15:8>(v2054)
  t303 = extract<63:56>(v2058)
  t304 = extract<55:48>(v2058)
  t305 = extract<47:40>(v2058)
  t306 = extract<39:32>(v2058)
  t307 = extract<31:24>(v2058)
  t308 = extract<23:16>(v2058)
  t309 = extract<15:8>(v2058)
  t310 = extract<63:56>(v2056)
  t311 = extract<55:48>(v2056)
  t312 = extract<47:40>(v2056)
  t313 = extract<39:32>(v2056)
  t314 = extract<31:24>(v2056)
  t315 = extract<23:16>(v2056)
  t316 = extract<15:8>(v2056)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2053)
  t325 = extract<55:48>(v2053)
  t326 = extract<47:40>(v2053)
  t327 = extract<39:32>(v2053)
  t328 = extract<31:24>(v2053)
  t329 = extract<23:16>(v2053)
  t330 = extract<15:8>(v2053)
  t331 = extract<63:56>(v2055)
  t332 = extract<55:48>(v2055)
  t333 = extract<47:40>(v2055)
  t334 = extract<39:32>(v2055)
  t335 = extract<31:24>(v2055)
  t336 = extract<23:16>(v2055)
  t337 = extract<15:8>(v2055)
  t338 = extract<63:56>(v2057)
  t339 = extract<55:48>(v2057)
  t340 = extract<47:40>(v2057)
  t341 = extract<39:32>(v2057)
  t342 = extract<31:24>(v2057)
  t343 = extract<23:16>(v2057)
  t344 = extract<15:8>(v2057)
  t345 = extract<63:56>(v2403)
  t346 = extract<55:48>(v2403)
  t347 = extract<47:40>(v2403)
  t348 = extract<39:32>(v2403)
  t349 = extract<31:24>(v2403)
  t350 = extract<23:16>(v2403)
  t351 = extract<15:8>(v2403)
  t352 = extract<63:56>(v2059)
  t353 = extract<55:48>(v2059)
  t354 = extract<47:40>(v2059)
  t355 = extract<39:32>(v2059)
  t356 = extract<31:24>(v2059)
  t357 = extract<23:16>(v2059)
  t358 = extract<15:8>(v2059)
  t359 = extract<63:56>(v2049)
  t360 = extract<55:48>(v2049)
  t361 = extract<47:40>(v2049)
  t362 = extract<39:32>(v2049)
  t363 = extract<31:24>(v2049)
  t364 = extract<23:16>(v2049)
  t365 = extract<15:8>(v2049)
  t366 = extract<63:56>(v2818)
  t367 = extract<55:48>(v2818)
  t368 = extract<47:40>(v2818)
  t369 = extract<39:32>(v2818)
  t370 = extract<31:24>(v2818)
  t371 = extract<23:16>(v2818)
  t372 = extract<15:8>(v2818)
  t373 = extract<63:56>(v2955)
  t374 = extract<55:48>(v2955)
  t375 = extract<47:40>(v2955)
  t376 = extract<39:32>(v2955)
  t377 = extract<31:24>(v2955)
  t378 = extract<23:16>(v2955)
  t379 = extract<15:8>(v2955)
  t380 = (v3667 - v3676)
  t381 = extract<63:56>(v3569)
  t382 = extract<55:48>(v3569)
  t383 = extract<47:40>(v3569)
  t384 = extract<39:32>(v3569)
  t385 = extract<31:24>(v3569)
  t386 = extract<23:16>(v3569)
  t387 = extract<15:8>(v3569)
  t388 = extract<63:56>(v3674)
  t389 = extract<55:48>(v3674)
  t390 = extract<47:40>(v3674)
  t391 = extract<39:32>(v3674)
  t392 = extract<31:24>(v3674)
  t393 = extract<23:16>(v3674)
  t394 = extract<15:8>(v3674)
  t395 = (v3756 - v3774)
  t396 = (v3837 - v3844)
  t397 = ((((v3684 == 1) ? 0x1 : 0x0) & ((v3852 == 1) ? 0x1 : 0x0)) & ((v3782 == 1) ? 0x1 : 0x0))
  t398 = zext<?>(v3904)
  t399 = (v3905 | 0xaa645347)
  t400 = (v3910 & 0x1)
  t401 = extract<63:56>(v3974)
  t402 = extract<55:48>(v3974)
  t403 = extract<47:40>(v3974)
  t404 = extract<39:32>(v3974)
  t405 = extract<31:24>(v3974)
  t406 = extract<23:16>(v3974)
  t407 = extract<15:8>(v3974)
  t408 = extract<63:56>(v3995)
  t409 = extract<55:48>(v3995)
  t410 = extract<47:40>(v3995)
  t411 = extract<39:32>(v3995)
  t412 = extract<31:24>(v3995)
  t413 = extract<23:16>(v3995)
  t414 = extract<15:8>(v3995)
  t415 = extract<63:56>(v4016)
  t416 = extract<55:48>(v4016)
  t417 = extract<47:40>(v4016)
  t418 = extract<39:32>(v4016)
  t419 = extract<31:24>(v4016)
  t420 = extract<23:16>(v4016)
  t421 = extract<15:8>(v4016)
  t422 = extract<63:56>(v4037)
  t423 = extract<55:48>(v4037)
  t424 = extract<47:40>(v4037)
  t425 = extract<39:32>(v4037)
  t426 = extract<31:24>(v4037)
  t427 = extract<23:16>(v4037)
  t428 = extract<15:8>(v4037)
  t429 = ((((v3782 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) & ((v3852 == 1) ? 0x1 : 0x0))
  t430 = zext<?>(v4229)
  t431 = (v4230 & 0x1)
  t432 = extract<63:56>(v4234)
  t433 = extract<55:48>(v4234)
  t434 = extract<47:40>(v4234)
  t435 = extract<39:32>(v4234)
  t436 = extract<31:24>(v4233)
  t437 = extract<23:16>(v4233)
  t438 = extract<15:8>(v4233)
  t439 = extract<63:56>(v4267)
  t440 = extract<55:48>(v4267)
  t441 = extract<47:40>(v4267)
  t442 = extract<39:32>(v4267)
  t443 = extract<31:24>(v4267)
  t444 = extract<23:16>(v4267)
  t445 = extract<15:8>(v4267)
  t446 = extract<63:56>(v4451)
  t447 = extract<55:48>(v4451)
  t448 = extract<47:40>(v4451)
  t449 = extract<39:32>(v4451)
  t450 = extract<31:24>(v4451)
  t451 = extract<23:16>(v4451)
  t452 = extract<15:8>(v4451)
  t453 = extract<63:56>(v4850)
  t454 = extract<55:48>(v4850)
  t455 = extract<47:40>(v4850)
  t456 = extract<39:32>(v4850)
  t457 = extract<31:24>(v4850)
  t458 = extract<23:16>(v4850)
  t459 = extract<15:8>(v4850)
  t460 = (v4878 - v4885)
  t461 = (v4955 - v4962)
  t462 = (extract<31:0>(v4902) & extract<31:0>(v4979))
  t463 = (v5040 - v5047)
  t464 = (extract<31:0>(v5059) & v4981)
  t465 = extract<63:56>(v5062)
  t466 = extract<55:48>(v5062)
  t467 = extract<47:40>(v5062)
  t468 = extract<39:32>(v5062)
  t469 = extract<31:24>(v5061)
  t470 = extract<23:16>(v5061)
  t471 = extract<15:8>(v5061)
  t472 = extract<63:56>(v5506)
  t473 = extract<55:48>(v5506)
  t474 = extract<47:40>(v5506)
  t475 = extract<39:32>(v5506)
  t476 = extract<31:24>(v5506)
  t477 = extract<23:16>(v5506)
  t478 = extract<15:8>(v5506)
  t479 = extract<31:0>(v4679)
  t480 = (v5630 - v5637)
  t481 = ((v5645 == 0) ? 0x1 : 0x0)
  t482 = (v5704 - v5711)
  t483 = extract<63:56>(v5776)
  t484 = extract<55:48>(v5776)
  t485 = extract<47:40>(v5776)
  t486 = extract<39:32>(v5776)
  t487 = extract<31:24>(v5776)
  t488 = extract<23:16>(v5776)
  t489 = extract<15:8>(v5776)
  t490 = extract<63:56>(v5804)
  t491 = extract<55:48>(v5804)
  t492 = extract<47:40>(v5804)
  t493 = extract<39:32>(v5804)
  t494 = extract<31:24>(v5804)
  t495 = extract<23:16>(v5804)
  t496 = extract<15:8>(v5804)
  t497 = extract<63:56>(v5830)
  t498 = extract<55:48>(v5830)
  t499 = extract<47:40>(v5830)
  t500 = extract<39:32>(v5830)
  t501 = extract<31:24>(v5830)
  t502 = extract<23:16>(v5830)
  t503 = extract<15:8>(v5830)
  t504 = extract<31:0>(v5723)
  t505 = (v5905 - v5922)
  t506 = ((((v5719 == 0) ? 0x1 : 0x0) | ((v5645 == 0) ? 0x1 : 0x0)) | ((v5930 == 0) ? 0x1 : 0x0))
  t507 = zext<?>(v5956)
  t508 = extract<63:56>(v6264)
  t509 = extract<55:48>(v6264)
  t510 = extract<47:40>(v6264)
  t511 = extract<39:32>(v6264)
  t512 = extract<31:24>(v6264)
  t513 = extract<23:16>(v6264)
  t514 = extract<15:8>(v6264)
  t515 = extract<63:56>(v6602)
  t516 = extract<55:48>(v6602)
  t517 = extract<47:40>(v6602)
  t518 = extract<39:32>(v6602)
  t519 = extract<31:24>(v6602)
  t520 = extract<23:16>(v6602)
  t521 = extract<15:8>(v6602)
  t522 = extract<63:56>(v6105)
  t523 = extract<55:48>(v6105)
  t524 = extract<47:40>(v6105)
  t525 = extract<39:32>(v6105)
  t526 = extract<31:24>(v6105)
  t527 = extract<23:16>(v6105)
  t528 = extract<15:8>(v6105)
  t529 = extract<63:56>(v6254)
  t530 = extract<55:48>(v6254)
  t531 = extract<47:40>(v6254)
  t532 = extract<39:32>(v6254)
  t533 = extract<31:24>(v6254)
  t534 = extract<23:16>(v6254)
  t535 = extract<15:8>(v6254)
  t536 = extract<63:56>(v6298)
  t537 = extract<55:48>(v6298)
  t538 = extract<47:40>(v6298)
  t539 = extract<39:32>(v6298)
  t540 = extract<31:24>(v6298)
  t541 = extract<23:16>(v6298)
  t542 = extract<15:8>(v6298)
  t543 = extract<63:56>(v6198)
  t544 = extract<55:48>(v6198)
  t545 = extract<47:40>(v6198)
  t546 = extract<39:32>(v6198)
  t547 = extract<31:24>(v6198)
  t548 = extract<23:16>(v6198)
  t549 = extract<15:8>(v6198)
  t550 = extract<31:0>((v6659 + v6577))
  t551 = -(extract<7:0>((v6659 + v6577)))
  t552 = ((extract<7:0>((v6659 + v6577)) & 0x1f) | ((((~(v6683) & ~(v6687)) == 1) ? 0x1 : 0x0) << 0x5))
  t553 = zext<?>(v6739)
  t554 = extract<63:56>(v6884)
  t555 = extract<55:48>(v6884)
  t556 = extract<47:40>(v6884)
  t557 = extract<39:32>(v6884)
  t558 = extract<31:24>(v6884)
  t559 = extract<23:16>(v6884)
  t560 = extract<15:8>(v6884)
  t561 = extract<63:56>(v6903)
  t562 = extract<55:48>(v6903)
  t563 = extract<47:40>(v6903)
  t564 = extract<39:32>(v6903)
  t565 = extract<31:24>(v6903)
  t566 = extract<23:16>(v6903)
  t567 = extract<15:8>(v6903)
  t568 = extract<63:56>(v6932)
  t569 = extract<55:48>(v6932)
  t570 = extract<47:40>(v6932)
  t571 = extract<39:32>(v6932)
  t572 = extract<31:24>(v6932)
  t573 = extract<23:16>(v6932)
  t574 = extract<15:8>(v6932)
  t575 = extract<63:56>(v7185)
  t576 = extract<55:48>(v7185)
  t577 = extract<47:40>(v7185)
  t578 = extract<39:32>(v7185)
  t579 = extract<31:24>(v7185)
  t580 = extract<23:16>(v7185)
  t581 = extract<15:8>(v7185)
  t582 = (0xd971681b - extract<31:0>(v7276))
  t583 = (v7304 * v5061)
  t584 = (v7313 + extract<31:0>(v7276))
  t585 = (0x2c7300c5 - v7318)
  t586 = (0x4b344efb - v7318)
  t587 = (v7368 + v7318)
  t588 = extract<31:24>(v7381)
  t589 = extract<23:16>(v7381)
  t590 = extract<15:8>(v7381)
  t591 = (0xf648f48 - extract<31:0>(v7397))
  t592 = (v7413 * v5061)
  t593 = (v7422 + extract<31:0>(v7397))
  t594 = (0xa5f82e1f - v7427)
  t595 = (0xe8a71b62 - v7427)
  t596 = (v7461 + v7427)
  t597 = extract<31:24>(v7474)
  t598 = extract<23:16>(v7474)
  t599 = extract<15:8>(v7474)
  t600 = extract<7:0>(v7474)
  t601 = (0x415b6d2d * v5061)
  t602 = (v7522 + 0x40397614)
  t603 = (0x655dd299 - v7527)
  t604 = (0x3c0016b7 - v7527)
  t605 = (v7561 + v7527)
  t606 = extract<31:24>(v7574)
  t607 = extract<23:16>(v7574)
  t608 = extract<15:8>(v7574)
  t609 = (0xc39ab88f * v5061)
  t610 = (v7614 + 0x1)
  t611 = (0x74011807 - v7619)
  t612 = (0xb603af1b - v7619)
  t613 = (v7653 + v7619)
  t614 = extract<31:24>(v7666)
  t615 = extract<23:16>(v7666)
  t616 = extract<15:8>(v7666)
  t617 = extract<7:0>(v7666)
  t618 = extract<63:56>(v7770)
  t619 = extract<55:48>(v7770)
  t620 = extract<47:40>(v7770)
  t621 = extract<39:32>(v7770)
  t622 = extract<31:24>(v7770)
  t623 = extract<23:16>(v7770)
  t624 = extract<15:8>(v7770)
  t625 = extract<7:0>(v8019)
  t626 = (0x2 * extract<7:0>(v8019))
  t627 = (0x3 * extract<7:0>(v8019))
  t628 = (0x4 * extract<7:0>(v8019))
  t629 = (0x5 * extract<7:0>(v8019))
  t630 = (0x6 * extract<7:0>(v8019))
  t631 = (0x7 * extract<7:0>(v8019))
  t632 = (0x8 * extract<7:0>(v8019))
  t633 = (0x9 * extract<7:0>(v8019))
  t634 = (0xa * extract<7:0>(v8019))
  t635 = (0xb * extract<7:0>(v8019))
  t636 = (0xc * extract<7:0>(v8019))
  t637 = (0xd * extract<7:0>(v8019))
  t638 = (0xe * extract<7:0>(v8019))
  t639 = (0xf * extract<7:0>(v8019))
  t640 = (0x10 * extract<7:0>(v8019))
  t641 = (0x11 * extract<7:0>(v8019))
  t642 = (0x12 * extract<7:0>(v8019))
  t643 = (0x13 * extract<7:0>(v8019))
  t644 = (0x14 * extract<7:0>(v8019))
  t645 = (0x15 * extract<7:0>(v8019))
  t646 = (0x16 * extract<7:0>(v8019))
  t647 = (0x17 * extract<7:0>(v8019))
  t648 = (0x18 * extract<7:0>(v8019))
  t649 = (0x19 * extract<7:0>(v8019))
  t650 = (0x1a * extract<7:0>(v8019))
  t651 = (0x1b * extract<7:0>(v8019))
  t652 = (0x1c * extract<7:0>(v8019))
  t653 = (0x1d * extract<7:0>(v8019))
  t654 = (0x1e * extract<7:0>(v8019))
  t655 = (0x1f * extract<7:0>(v8019))
  t656 = (0x20 * extract<7:0>(v8019))
  t657 = (0x21 * extract<7:0>(v8019))
  t658 = (0x22 * extract<7:0>(v8019))
  t659 = (0x23 * extract<7:0>(v8019))
  t660 = (0x24 * extract<7:0>(v8019))
  t661 = (0x25 * extract<7:0>(v8019))
  t662 = (0x26 * extract<7:0>(v8019))
  t663 = (0x27 * extract<7:0>(v8019))
  t664 = (0x28 * extract<7:0>(v8019))
  t665 = (0x29 * extract<7:0>(v8019))
  t666 = (0x2a * extract<7:0>(v8019))
  t667 = (0x2b * extract<7:0>(v8019))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f5220: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14144755a: mov rbp, rsp
    rbp = v2796;

    // 0x141447564: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141447570: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2742;

    // 0x14144757f: sub rax, rcx
    rax = t1;

    // 0x141447582: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v2757;

    // 0x14144758e: mov r9, r12
    r9 = v2673;

    // 0x1414475b5: mov r8, rsi
    r8 = v2889;

    // 0x1414475eb: imul rcx, rax
    rcx = v2835;

    // 0x1414475fd: mov rdx, rdi
    rdx = v2831;

    // 0x141447607: mov rcx, rdx
    rcx = v2981;

    // 0x14144760e: mov r12, rdx
    r12 = v2981;

    // 0x141447625: mov rsi, rdi
    rsi = v2831;

    // 0x14144762f: mov rcx, rsi
    rcx = v3028;

    // 0x141447636: mov rbx, rsi
    rbx = v3028;

    // 0x141447655: mov rsi, rdi
    rsi = v2831;

    // 0x14144765f: mov rdx, rdi
    rdx = v2831;

    // 0x141447669: mov rcx, rdx
    rcx = v3096;

    // 0x141447670: mov rdi, rdx
    rdi = v3096;

    // 0x141447681: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x14144768f: mov r10, r9
    r10 = v2856;

    // 0x1414476a7: mov r9, rcx
    r9 = v3164;

    // 0x1414476b4: mov rdx, rsi
    rdx = v3074;

    // 0x1414476be: mov rcx, rdx
    rcx = v3181;

    // 0x1414476c5: mov r11, rdx
    r11 = v3181;

    // 0x1414476d9: mov r14, r9
    r14 = v3168;

    // 0x1414476dc: xor r14, r8
    r14 = v3210;

    // 0x1414476e3: mov rcx, r14
    rcx = v3221;

    // 0x1414476ea: mov rsi, r14
    rsi = v3221;

    // 0x14144770c: mov rdx, r9
    rdx = v3168;

    // 0x14144770f: xor rdx, rax
    rdx = v3272;

    // 0x141447716: mov rcx, rdx
    rcx = v3283;

    // 0x14144771d: mov r8, rdx
    r8 = v3283;

    // 0x14144773b: mov r15, r9
    r15 = v3168;

    // 0x141447742: xor r15, r14
    r15 = v3330;

    // 0x141447749: mov rcx, r15
    rcx = v3352;

    // 0x141447750: mov rdx, r15
    rdx = v3352;

    // 0x14144777f: mov r14, r9
    r14 = v3168;

    // 0x141447782: xor r14, r8
    r14 = v3419;

    // 0x141447789: mov rcx, r14
    rcx = v3430;

    // 0x141447790: mov r13, r14
    r13 = v3430;

    // 0x1414477bb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2843;

    // 0x1414477e0: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x1414477f1: mov r8, rax
    r8 = v3563;

    // 0x1414477f4: mov rbx, rax
    rbx = v3563;

    // 0x1414477f7: xor r8, r9
    r8 = t2;

    // 0x1414477fa: imul r8, r9
    r8 = t3;

    // 0x1414477fe: mov rcx, r8
    rcx = v3578;

    // 0x141447801: shr rcx, 0x3c
    rcx = t4;

    // 0x141447805: mov r10, r8
    r10 = v3578;

    // 0x141447808: shr r10, 0x20
    r10 = t5;

    // 0x14144780c: shr r10, cl
    r10 = t6;

    // 0x141447819: xor rax, rdx
    rax = t7;

    // 0x14144781c: imul rax, rdx
    rax = t8;

    // 0x141447820: mov rcx, rax
    rcx = v3616;

    // 0x141447823: shr rcx, 0x3c
    rcx = t9;

    // 0x141447827: mov r14, rax
    r14 = v3616;

    // 0x14144782a: shr r14, 0x20
    r14 = t10;

    // 0x14144782e: shr r14, cl
    r14 = t11;

    // 0x141447831: xor r10, r8
    r10 = t12;

    // 0x141447834: imul r10, r9
    r10 = t13;

    // 0x141447838: xor r14, rax
    r14 = t14;

    // 0x14144783b: imul r14, rdx
    r14 = t15;

    // 0x14144783f: xor r14, r10
    r14 = t16;

    // 0x141447842: mov r13, r10
    r13 = v3652;

    // 0x141447852: sete r10b
    r10 = t17;

    // 0x14144785a: mov r8, rbx
    r8 = v3569;

    // 0x141447861: mov rax, rbx
    rax = v3569;

    // 0x14144786e: xor rax, rdx
    rax = t18;

    // 0x141447871: imul rax, rdx
    rax = t19;

    // 0x141447875: mov rcx, rax
    rcx = v3716;

    // 0x141447878: shr rcx, 0x3c
    rcx = t20;

    // 0x14144787c: mov r9, rax
    r9 = v3716;

    // 0x14144787f: shr r9, 0x20
    r9 = t21;

    // 0x141447883: shr r9, cl
    r9 = t22;

    // 0x141447886: xor r9, rax
    r9 = t23;

    // 0x141447889: imul r9, rdx
    r9 = t24;

    // 0x14144788d: xor r9, r13
    r9 = t25;

    // 0x1414478a1: sete bl
    rbx = t26;

    // 0x1414478a4: mov rdx, r8
    rdx = v3692;

    // 0x1414478b1: xor rdx, r9
    rdx = t27;

    // 0x1414478b4: imul rdx, r9
    rdx = t28;

    // 0x1414478b8: mov rcx, rdx
    rcx = v3797;

    // 0x1414478bb: shr rcx, 0x3c
    rcx = t29;

    // 0x1414478bf: mov r14, rdx
    r14 = v3797;

    // 0x1414478c2: shr r14, 0x20
    r14 = t30;

    // 0x1414478c6: shr r14, cl
    r14 = t31;

    // 0x1414478c9: xor r14, rdx
    r14 = t32;

    // 0x1414478cc: imul r14, r9
    r14 = t33;

    // 0x1414478d0: xor r14, r13
    r14 = t34;

    // 0x1414478e0: sete r13b
    r13 = t35;

    // 0x1414478e4: mov dl, byte ptr [rbp - 1]
    rdx = t36;

    // 0x1414478ea: or dl, al
    rdx = t36;

    // 0x1414478f9: and r10b, r13b
    r10 = t37;

    // 0x1414478fc: and r10b, bl
    r10 = t38;

    // 0x1414478ff: movzx edx, r10b
    rdx = t39;

    // 0x141447903: mov r8, qword ptr [rbp - 0x70]
    r8 = v2843;

    // 0x141447907: or edx, r8d
    rdx = t40;

    // 0x14144790a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2889;

    // 0x14144790e: and edx, ecx
    rdx = t41;

    // 0x14144791b: or edx, eax
    rdx = t41;

    // 0x141447927: imul rsi, rdx
    rsi = t42;

    // 0x141447935: imul r9, rdx
    r9 = t43;

    // 0x141447943: imul r14, rdx
    r14 = t44;

    // 0x141447951: imul rax, rdx
    rax = t45;

    // 0x14144795f: add rdx, rax
    rdx = t46;

    // 0x141447973: adc rax, r14
    rax = t47;

    // 0x141447987: add r14, r9
    r14 = t48;

    // 0x14144799b: adc rax, rsi
    rax = t49;

    // 0x1414479f9: mov r9, r8
    r9 = v3908;

    // 0x141447a15: and bl, byte ptr [rbp - 0x20]
    rbx = t50;

    // 0x141447a18: and bl, r13b
    rbx = t51;

    // 0x141447a1e: mov r15, rcx
    r15 = v3918;

    // 0x141447a24: movzx ecx, bl
    rcx = t52;

    // 0x141447a27: and ecx, r15d
    rcx = t53;

    // 0x141447a35: mov rbx, rcx
    rbx = v4234;

    // 0x141447a38: or rbx, rax
    rbx = t54;

    // 0x141447a42: mov rax, rbx
    rax = v4267;

    // 0x141447a45: or rax, r8
    rax = t55;

    // 0x141447a48: mov rbx, r8
    rbx = v4165;

    // 0x141447a4f: or rax, rdx
    rax = t56;

    // 0x141447a52: or rax, r11
    rax = t57;

    // 0x141447a58: or rax, r10
    rax = v4314;

    // 0x141447a5b: or rax, rsi
    rax = t58;

    // 0x141447a68: imul rcx, rax
    rcx = t59;

    // 0x141447a76: add rax, rcx
    rax = t60;

    // 0x141447a79: mov r11, rax
    r11 = v4350;

    // 0x141447a89: mov r8, qword ptr [rbp - 0x90]
    r8 = v2856;

    // 0x141447a90: mov rcx, qword ptr [r8 + 0xa8]
    rcx = v2315;

    // 0x141447ab8: imul rax, r15
    rax = v4404;

    // 0x141447ac3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3136;

    // 0x141447aca: mov rax, rdi
    rax = v4427;

    // 0x141447ae2: mov rcx, rax
    rcx = v4442;

    // 0x141447ae8: imul r11, qword ptr [r8 + 0x100]
    r11 = t61;

    // 0x141447b39: add rax, rcx
    rax = v4447;

    // 0x141447b48: lea rdi, [rax + rsi]
    rdi = v4532;

    // 0x141447b4f: add rsi, rsi
    rsi = v4536;

    // 0x141447b52: mov rcx, rdi
    rcx = v4534;

    // 0x141447b55: sub rdi, rsi
    rdi = v4534;

    // 0x141447b5b: mov r15, rax
    r15 = v4516;

    // 0x141447b6f: mov rsi, rax
    rsi = v4516;

    // 0x141447b9f: mov r12, qword ptr [rbp - 0x48]
    r12 = v3569;

    // 0x141447ba3: mov rax, r12
    rax = v4679;

    // 0x141447bb0: xor rax, rdx
    rax = t62;

    // 0x141447bb3: imul rax, rdx
    rax = t63;

    // 0x141447bb7: mov rcx, rax
    rcx = v4692;

    // 0x141447bba: shr rcx, 0x3c
    rcx = t64;

    // 0x141447bbe: mov rsi, rax
    rsi = v4692;

    // 0x141447bc1: shr rsi, 0x20
    rsi = t65;

    // 0x141447bc5: shr rsi, cl
    rsi = t66;

    // 0x141447bcf: xor rsi, rax
    rsi = t67;

    // 0x141447bd2: imul rsi, rdx
    rsi = t68;

    // 0x141447bd6: mov r8, rsi
    r8 = v4742;

    // 0x141447bd9: mov rdi, r12
    rdi = v4679;

    // 0x141447be6: xor rdi, rax
    rdi = t69;

    // 0x141447be9: imul rdi, rax
    rdi = t70;

    // 0x141447bed: mov rcx, rdi
    rcx = v4759;

    // 0x141447bf0: shr rcx, 0x3c
    rcx = t71;

    // 0x141447bf4: mov rdx, rdi
    rdx = v4759;

    // 0x141447bf7: shr rdx, 0x20
    rdx = t72;

    // 0x141447bfb: shr rdx, cl
    rdx = t73;

    // 0x141447bfe: mov rsi, r12
    rsi = v4679;

    // 0x141447c0b: xor rsi, r9
    rsi = t74;

    // 0x141447c0e: imul rsi, r9
    rsi = t75;

    // 0x141447c12: mov rcx, rsi
    rcx = v4799;

    // 0x141447c15: shr rcx, 0x3c
    rcx = t76;

    // 0x141447c19: mov r11, rsi
    r11 = v4799;

    // 0x141447c1c: shr r11, 0x20
    r11 = t77;

    // 0x141447c20: shr r11, cl
    r11 = t78;

    // 0x141447c23: xor rdx, rdi
    rdx = t79;

    // 0x141447c26: imul rdx, rax
    rdx = t80;

    // 0x141447c2a: xor r11, rsi
    r11 = t81;

    // 0x141447c2d: imul r11, r9
    r11 = t82;

    // 0x141447c31: xor r8, rdx
    r8 = t83;

    // 0x141447c42: add rax, r8
    rax = t84;

    // 0x141447c45: xor r11, rdx
    r11 = t85;

    // 0x141447c57: sete dil
    rdi = t86;

    // 0x141447c5b: mov rsi, r12
    rsi = v4679;

    // 0x141447c68: xor rsi, r9
    rsi = t87;

    // 0x141447c6b: imul rsi, r9
    rsi = t88;

    // 0x141447c6f: mov rcx, rsi
    rcx = v4915;

    // 0x141447c72: shr rcx, 0x3c
    rcx = t89;

    // 0x141447c76: mov r11, rsi
    r11 = v4915;

    // 0x141447c79: shr r11, 0x20
    r11 = t90;

    // 0x141447c7d: shr r11, cl
    r11 = t91;

    // 0x141447c80: xor r11, rsi
    r11 = t92;

    // 0x141447c83: imul r11, r9
    r11 = t93;

    // 0x141447c87: xor r11, rdx
    r11 = t94;

    // 0x141447c99: sete sil
    rsi = t95;

    // 0x141447c9d: and edi, esi
    rdi = t96;

    // 0x141447c9f: mov rsi, r12
    rsi = v4679;

    // 0x141447cac: xor rsi, r9
    rsi = t97;

    // 0x141447caf: imul rsi, r9
    rsi = t98;

    // 0x141447cb3: mov rcx, rsi
    rcx = v5000;

    // 0x141447cb6: shr rcx, 0x3c
    rcx = t99;

    // 0x141447cba: mov r11, rsi
    r11 = v5000;

    // 0x141447cbd: shr r11, 0x20
    r11 = t100;

    // 0x141447cc1: shr r11, cl
    r11 = t101;

    // 0x141447cc4: xor r11, rsi
    r11 = t102;

    // 0x141447cc7: imul r11, r9
    r11 = t103;

    // 0x141447ccb: xor r11, rdx
    r11 = t104;

    // 0x141447ce0: sete cl
    rcx = t105;

    // 0x141447ce3: and ecx, edi
    rcx = t106;

    // 0x141447ce5: mov r8, rcx
    r8 = v5062;

    // 0x141447cf9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2831;

    // 0x141447d07: mov rcx, rsi
    rcx = v5093;

    // 0x141447d0e: mov rdi, rsi
    rdi = v5093;

    // 0x141447d2a: imul rax, r8
    rax = t107;

    // 0x141447d2e: mov rcx, rdi
    rcx = v5133;

    // 0x141447d31: sub rcx, rax
    rcx = t108;

    // 0x141447d3e: add rdx, rcx
    rdx = t109;

    // 0x141447d5f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3168;

    // 0x141447d63: xor rdi, rsi
    rdi = v5206;

    // 0x141447d6a: mov rcx, rdi
    rcx = v5217;

    // 0x141447d71: mov r8, rdi
    r8 = v5217;

    // 0x141447d7b: add rdx, rax
    rdx = v5151;

    // 0x141447d9a: sub rax, rdx
    rax = t110;

    // 0x141447d9d: imul rax, rbx
    rax = v5285;

    // 0x141447da1: mov rcx, r8
    rcx = v5265;

    // 0x141447da4: sub rcx, rdx
    rcx = t111;

    // 0x141447da7: sub rcx, rax
    rcx = t112;

    // 0x141447db4: add rdi, rcx
    rdi = t113;

    // 0x141447db7: mov rsi, r12
    rsi = v4679;

    // 0x141447dc4: xor rsi, r9
    rsi = t114;

    // 0x141447dc7: imul rsi, r9
    rsi = t115;

    // 0x141447dcb: mov rcx, rsi
    rcx = v5336;

    // 0x141447dce: shr rcx, 0x3c
    rcx = t116;

    // 0x141447dd2: mov r11, rsi
    r11 = v5336;

    // 0x141447dd5: shr r11, 0x20
    r11 = t117;

    // 0x141447dd9: shr r11, cl
    r11 = t118;

    // 0x141447de0: lea rcx, [rax + rdi]
    rcx = v5293;

    // 0x141447dee: sub r14, rcx
    r14 = t119;

    // 0x141447df1: sub r14, rdx
    r14 = t120;

    // 0x141447df4: xor r11, rsi
    r11 = t121;

    // 0x141447df7: imul r11, r9
    r11 = t122;

    // 0x141447dfb: xor r11, qword ptr [rbp - 0x40]
    r11 = t123;

    // 0x141447dff: sub r11, rdx
    r11 = t124;

    // 0x141447e02: sub r11, rax
    r11 = t125;

    // 0x141447e05: sub r11, rdi
    r11 = v5415;

    // 0x141447e08: imul r14, qword ptr [rbp - 0x10]
    r14 = v5381;

    // 0x141447e0d: sub r11, r14
    r11 = t126;

    // 0x141447e1a: add rax, r11
    rax = t127;

    // 0x141447e1d: mov r8, qword ptr [rbp - 0x90]
    r8 = v2856;

    // 0x141447e24: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x141447e2b: add rdx, rsi
    rdx = t128;

    // 0x141447e2e: add rdx, rcx
    rdx = t129;

    // 0x141447e31: add rdx, r14
    rdx = t130;

    // 0x141447e3e: add rcx, rdx
    rcx = t131;

    // 0x141447e41: imul rax, qword ptr [rbp - 0x20]
    rax = t132;

    // 0x141447e46: add rcx, rax
    rcx = t133;

    // 0x141447e4d: mov eax, r12d
    rax = t134;

    // 0x141447e5a: mov rsi, rax
    rsi = v5526;

    // 0x141447e5d: xor rsi, rdx
    rsi = t135;

    // 0x141447e60: imul rsi, rdx
    rsi = t136;

    // 0x141447e64: mov rcx, rsi
    rcx = v5539;

    // 0x141447e67: shr rcx, 0x3c
    rcx = t137;

    // 0x141447e6b: mov rdi, rsi
    rdi = v5539;

    // 0x141447e6e: shr rdi, 0x20
    rdi = t138;

    // 0x141447e72: shr rdi, cl
    rdi = t139;

    // 0x141447e7f: mov r11, rax
    r11 = v5526;

    // 0x141447e82: xor r11, r9
    r11 = t140;

    // 0x141447e85: imul r11, r9
    r11 = t141;

    // 0x141447e89: mov rcx, r11
    rcx = v5579;

    // 0x141447e8c: shr rcx, 0x3c
    rcx = t142;

    // 0x141447e90: mov rbx, r11
    rbx = v5579;

    // 0x141447e93: shr rbx, 0x20
    rbx = t143;

    // 0x141447e97: shr rbx, cl
    rbx = t144;

    // 0x141447e9a: xor rdi, rsi
    rdi = t145;

    // 0x141447e9d: imul rdi, rdx
    rdi = t146;

    // 0x141447ea1: xor rbx, r11
    rbx = t147;

    // 0x141447ea4: imul rbx, r9
    rbx = t148;

    // 0x141447ea8: xor rbx, rdi
    rbx = t149;

    // 0x141447eb8: setne r13b
    r13 = t150;

    // 0x141447eca: mov rsi, rax
    rsi = v5526;

    // 0x141447ecd: xor rsi, rdx
    rsi = t151;

    // 0x141447ed0: imul rsi, rdx
    rsi = t152;

    // 0x141447ed4: mov rcx, rsi
    rcx = v5664;

    // 0x141447ed7: shr rcx, 0x3c
    rcx = t153;

    // 0x141447edb: mov r9, rsi
    r9 = v5664;

    // 0x141447ede: shr r9, 0x20
    r9 = t154;

    // 0x141447ee2: shr r9, cl
    r9 = t155;

    // 0x141447ee5: xor r9, rsi
    r9 = t156;

    // 0x141447ee8: imul r9, rdx
    r9 = t157;

    // 0x141447eec: xor r9, rdi
    r9 = t158;

    // 0x141447efc: mov r12, r8
    r12 = v5453;

    // 0x141447eff: setne dl
    rdx = t159;

    // 0x141447f13: xor rax, rsi
    rax = t160;

    // 0x141447f16: imul rax, rsi
    rax = t161;

    // 0x141447f1a: mov rcx, rax
    rcx = v5745;

    // 0x141447f1d: shr rcx, 0x3c
    rcx = t162;

    // 0x141447f21: mov r9, rax
    r9 = v5745;

    // 0x141447f24: shr r9, 0x20
    r9 = t163;

    // 0x141447f28: shr r9, cl
    r9 = t164;

    // 0x141447f2b: mov r14, qword ptr [r8 + 8]
    r14 = v2048;

    // 0x141447f2f: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x141447f3a: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2390;

    // 0x141447f48: mov rbx, qword ptr [r8 + 0xe8]
    rbx = v2051;

    // 0x141447f4f: mov r8, qword ptr [r8 + 0x120]
    r8 = v2057;

    // 0x141447f69: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141447f87: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141447f93: mov r8, qword ptr [rbp - 0x50]
    r8 = v2818;

    // 0x141447f97: mov r11, qword ptr [rbp - 0x78]
    r11 = v2955;

    // 0x141447f9b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3168;

    // 0x141447faa: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4412;

    // 0x141447fb5: xor r9, rax
    r9 = t165;

    // 0x141447fb8: imul r9, rsi
    r9 = t166;

    // 0x141447fbc: xor r9, rdi
    r9 = t167;

    // 0x141447fbf: mov eax, edx
    rax = t168;

    // 0x141447fc1: or al, r13b
    rax = t169;

    // 0x141447fd1: setne cl
    rcx = t170;

    // 0x141447fd7: or al, cl
    rax = t171;

    // 0x141447fe0: mov rdi, r14
    rdi = v5774;

    // 0x141447fe3: and rdi, rcx
    rdi = t172;

    // 0x141447fe6: movzx eax, al
    rax = t173;

    // 0x141447fe9: or rdi, rax
    rdi = t174;

    // 0x141447ffa: imul rax, rdi
    rax = t175;

    // 0x141447ffe: sub rax, r14
    rax = t176;

    // 0x141448001: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4165;

    // 0x141448005: imul rax, rdx
    rax = v5975;

    // 0x141448009: imul r9, r14
    r9 = t177;

    // 0x14144800d: sub r9, rax
    r9 = t178;

    // 0x141448036: mov r8, rdi
    r8 = v6027;

    // 0x141448039: sub r8, r14
    r8 = t179;

    // 0x14144803c: sub r8, rax
    r8 = t180;

    // 0x14144803f: sub r8, r9
    r8 = v6045;

    // 0x141448042: add r9, rax
    r9 = v5985;

    // 0x141448045: mov r11, qword ptr [rbp - 0x10]
    r11 = v4252;

    // 0x141448049: imul r8, r11
    r8 = v6053;

    // 0x14144804d: add r9, r8
    r9 = t181;

    // 0x141448050: add r14, r9
    r14 = t182;

    // 0x141448053: neg r9
    r9 = t183;

    // 0x141448056: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4234;

    // 0x14144805a: imul r9, rcx
    r9 = t184;

    // 0x14144805e: add r9, r14
    r9 = t185;

    // 0x141448061: or r10, rdx
    r10 = v5983;

    // 0x141448068: mov rax, r10
    rax = v6113;

    // 0x14144806b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5776;

    // 0x141448072: imul rax, rsi
    rax = v6133;

    // 0x141448080: imul r14, rax
    r14 = t186;

    // 0x14144808e: imul r10, rax
    r10 = t187;

    // 0x141448092: sub rbx, r13
    rbx = t188;

    // 0x14144809f: add rax, rbx
    rax = t189;

    // 0x1414480b0: or r8, rcx
    r8 = v6099;

    // 0x1414480b3: imul r8, rax
    r8 = t190;

    // 0x1414480b7: add r8, rdi
    r8 = v6194;

    // 0x1414480ba: add r14, rsi
    r14 = t191;

    // 0x1414480bd: sub rdi, rsi
    rdi = t192;

    // 0x1414480c0: add rdi, r10
    rdi = t193;

    // 0x1414480c3: imul rdi, r11
    rdi = v6222;

    // 0x1414480c7: add r14, rdi
    r14 = t194;

    // 0x1414480ca: sub r10, rdi
    r10 = t195;

    // 0x1414480cd: imul r10, rcx
    r10 = t196;

    // 0x1414480d1: add r10, r14
    r10 = t197;

    // 0x1414480d4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3928;

    // 0x1414480db: or rcx, qword ptr [rbp - 0x108]
    rcx = v4267;

    // 0x1414480f3: imul rax, rcx
    rax = t198;

    // 0x141448101: add r11, rax
    r11 = t199;

    // 0x141448104: imul r11, qword ptr [rbp - 0xf8]
    r11 = t200;

    // 0x14144811a: mov r13, rsi
    r13 = v6302;

    // 0x14144811d: xor r13, rbx
    r13 = v6304;

    // 0x141448124: mov rcx, r13
    rcx = v6315;

    // 0x14144812b: mov rax, r13
    rax = v6315;

    // 0x14144813f: mov rdx, rsi
    rdx = v6302;

    // 0x141448142: xor rdx, rdi
    rdx = v6344;

    // 0x141448149: mov rcx, rdx
    rcx = v6355;

    // 0x141448150: mov r14, rdx
    r14 = v6355;

    // 0x141448182: mov rbx, rsi
    rbx = v6302;

    // 0x141448185: xor rbx, rdi
    rbx = v6422;

    // 0x14144818c: mov rcx, rbx
    rcx = v6433;

    // 0x141448193: mov r14, rbx
    r14 = v6433;

    // 0x1414481c1: xor rsi, rdx
    rsi = v6496;

    // 0x1414481c8: mov rcx, rsi
    rcx = v6505;

    // 0x1414481cf: mov rdi, rsi
    rdi = v6505;

    // 0x1414481f0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5723;

    // 0x1414481f7: or cl, byte ptr [rbp - 0x78]
    rcx = t201;

    // 0x1414481fa: or cl, byte ptr [rbp - 2]
    rcx = t202;

    // 0x1414481fd: mov rdi, rcx
    rdi = v6570;

    // 0x141448200: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5856;

    // 0x141448204: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3136;

    // 0x14144820b: sub rcx, rsi
    rcx = v6579;

    // 0x141448219: mov rax, qword ptr [rbp - 0x60]
    rax = v5506;

    // 0x14144823b: sete al
    rax = t203;

    // 0x14144823e: lea edx, [rax + rdi]
    rdx = t204;

    // 0x141448244: mov ebx, edx
    rbx = t204;

    // 0x141448246: sub bl, dil
    rbx = t205;

    // 0x14144824b: seta al
    rax = t206;

    // 0x141448250: sbb al, 0
    rax = t206;

    // 0x141448252: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3168;

    // 0x141448260: shl al, 5
    rax = t207;

    // 0x141448263: and bl, 0x1f
    rbx = t208;

    // 0x141448266: or bl, al
    rbx = t209;

    // 0x141448268: movzx eax, bl
    rax = t210;

    // 0x14144826b: or rdx, rax
    rdx = v6741;

    // 0x141448278: imul rax, rdx
    rax = t211;

    // 0x14144828a: add rsi, rcx
    rsi = v6591;

    // 0x14144828d: sub rax, rsi
    rax = v6752;

    // 0x141448290: imul rax, qword ptr [rbp - 0x80]
    rax = v6770;

    // 0x141448295: add rcx, rax
    rcx = v6778;

    // 0x141448298: sub rdx, rcx
    rdx = t212;

    // 0x1414482a3: sub r15, rax
    r15 = t213;

    // 0x1414482a6: sub r15, rdx
    r15 = v6802;

    // 0x1414482a9: sub r15, rsi
    r15 = v6810;

    // 0x1414482ac: add rax, rsi
    rax = v6778;

    // 0x1414482af: add rcx, rdx
    rcx = v6782;

    // 0x1414482b2: add rax, rdx
    rax = v6826;

    // 0x1414482b5: imul r15, qword ptr [rbp - 0x10]
    r15 = v6818;

    // 0x1414482ba: add rcx, r15
    rcx = t214;

    // 0x1414482bd: add rax, r15
    rax = t215;

    // 0x1414482c0: neg rcx
    rcx = t216;

    // 0x1414482c3: mov r14, qword ptr [rbp - 0x20]
    r14 = v4234;

    // 0x1414482c7: imul rcx, r14
    rcx = t217;

    // 0x1414482cb: add rax, rcx
    rax = t218;

    // 0x1414482d6: mov rax, qword ptr [rbp - 0x110]
    rax = v4451;

    // 0x1414482ef: imul rax, qword ptr [rbp - 0x88]
    rax = t219;

    // 0x141448301: add rcx, rax
    rcx = t220;

    // 0x141448304: imul rcx, qword ptr [rbp - 0x40]
    rcx = t221;

    // 0x141448311: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4037;

    // 0x141448318: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5817;

    // 0x141448323: mov rax, qword ptr [rbp - 0x118]
    rax = v4016;

    // 0x14144832d: add rdx, rcx
    rdx = v6951;

    // 0x141448330: add rdx, qword ptr [rbp - 0x128]
    rdx = v4468;

    // 0x141448347: mov rax, qword ptr [rbp - 0x58]
    rax = v4850;

    // 0x14144834b: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5789;

    // 0x141448352: lea rcx, [r15 + rax]
    rcx = t222;

    // 0x141448356: neg rcx
    rcx = t223;

    // 0x141448359: mov rax, rcx
    rax = v7006;

    // 0x14144835c: sub rax, qword ptr [rbp - 0x28]
    rax = t224;

    // 0x14144836a: add rsi, rax
    rsi = t225;

    // 0x14144836d: mov rax, qword ptr [rbp - 0x98]
    rax = v5184;

    // 0x141448382: mov r13, qword ptr [rbp - 0x120]
    r13 = v5062;

    // 0x141448389: imul r10, r13
    r10 = t226;

    // 0x141448397: add r8, r10
    r8 = t227;

    // 0x14144839e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5830;

    // 0x1414483c5: add rdx, r9
    rdx = v7062;

    // 0x1414483d2: imul rax, r9
    rax = t228;

    // 0x1414483d6: add rax, rdi
    rax = v7090;

    // 0x1414483d9: imul rax, qword ptr [rbp - 0x50]
    rax = v7094;

    // 0x1414483de: add rdx, rax
    rdx = t229;

    // 0x1414483e1: sub rdi, rax
    rdi = t230;

    // 0x1414483e4: mov rax, rdi
    rax = v7114;

    // 0x1414483e7: sub rax, r9
    rax = t231;

    // 0x1414483f4: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2843;

    // 0x141448408: add r11, rax
    r11 = t232;

    // 0x14144840b: imul r11, qword ptr [rbp - 0x10]
    r11 = v7153;

    // 0x141448410: add rdx, r11
    rdx = t233;

    // 0x141448413: sub rdi, r11
    rdi = t234;

    // 0x141448416: imul rdi, r14
    rdi = t235;

    // 0x14144841a: add rdi, rdx
    rdi = t236;

    // 0x141448425: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3995;

    // 0x14144842c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5843;

    // 0x141448437: mov rax, qword ptr [rbp - 0xb0]
    rax = v3974;

    // 0x141448441: add rdx, rdi
    rdx = v7208;

    // 0x141448444: add rdx, qword ptr [rbp - 0x148]
    rdx = v4485;

    // 0x141448465: add rax, qword ptr [rbp - 0x40]
    rax = t237;

    // 0x141448476: add rax, rdx
    rax = t238;

    // 0x141448485: mov r9, qword ptr [rbp - 0x48]
    r9 = v5856;

    // 0x14144848c: sub edx, eax
    rdx = t239;

    // 0x14144848e: imul edx, r13d
    rdx = t240;

    // 0x141448492: add edx, eax
    rdx = t241;

    // 0x141448499: sub edi, edx
    rdi = t242;

    // 0x14144849f: add edi, edx
    rdi = t241;

    // 0x1414484b1: sub edx, edi
    rdx = t243;

    // 0x1414484b3: imul edx, r11d
    rdx = t243;

    // 0x1414484b7: add edx, edi
    rdx = t244;

    // 0x1414484c1: shr rax, 0x20
    rax = t245;

    // 0x1414484c5: mov rdx, r9
    rdx = v7300;

    // 0x1414484cc: sub edx, eax
    rdx = t246;

    // 0x1414484ce: imul edx, r13d
    rdx = t247;

    // 0x1414484d2: add edx, eax
    rdx = t248;

    // 0x1414484d9: sub eax, edx
    rax = t249;

    // 0x1414484df: add eax, edx
    rax = t248;

    // 0x1414484e6: sub edx, eax
    rdx = t250;

    // 0x1414484e8: imul edx, r11d
    rdx = t250;

    // 0x1414484ec: add edx, eax
    rdx = t251;

    // 0x1414484f6: mov rax, qword ptr [rbp - 0x28]
    rax = v5455;

    // 0x14144850a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2831;

    // 0x141448516: imul edi, r13d
    rdi = t252;

    // 0x14144851a: add edi, edx
    rdi = t253;

    // 0x141448521: sub ebx, edi
    rbx = t254;

    // 0x141448527: add ebx, edi
    rbx = t253;

    // 0x14144852e: sub edi, ebx
    rdi = t255;

    // 0x141448530: imul edi, r11d
    rdi = t255;

    // 0x141448534: add edi, ebx
    rdi = t256;

    // 0x141448542: mov rdi, r9
    rdi = v7510;

    // 0x14144854b: imul edi, r13d
    rdi = t257;

    // 0x14144854f: add edi, edx
    rdi = t258;

    // 0x141448556: sub edx, edi
    rdx = t259;

    // 0x14144855c: add edx, edi
    rdx = t258;

    // 0x141448563: sub edi, edx
    rdi = t260;

    // 0x141448565: imul edi, r11d
    rdi = t260;

    // 0x141448569: add edi, edx
    rdi = t261;

    // 0x141448573: sub rcx, rsi
    rcx = v7006;

    // 0x141448580: add rdx, rcx
    rdx = t262;

    // 0x141448583: imul rdx, qword ptr [rbp - 0x80]
    rdx = v7692;

    // 0x141448588: add rcx, qword ptr [rbp - 0x130]
    rcx = t263;

    // 0x14144858f: sub rcx, rdx
    rcx = t264;

    // 0x14144859c: add rdi, rcx
    rdi = t265;

    // 0x1414485a7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4850;

    // 0x1414485ab: add rcx, rax
    rcx = t266;

    // 0x1414485ae: add rcx, rsi
    rcx = v7736;

    // 0x1414485b1: add rcx, rdx
    rcx = t267;

    // 0x1414485be: add rax, rcx
    rax = t268;

    // 0x1414485c1: add rax, rdi
    rax = v7762;

    // 0x141448605: imul rax, r13
    rax = t269;

    // 0x141448609: sub r10, r8
    r10 = v7044;

    // 0x141448616: add rcx, r10
    rcx = t270;

    // 0x141448619: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7847;

    // 0x14144861e: sub r10, rcx
    r10 = t271;

    // 0x14144862b: add rdx, r10
    rdx = t272;

    // 0x14144862e: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7869;

    // 0x141448633: sub r10, rdx
    r10 = t273;

    // 0x141448640: add rsi, r10
    rsi = t274;

    // 0x141448643: imul rsi, qword ptr [rbp - 0x20]
    rsi = t275;

    // 0x141448648: add rax, r15
    rax = t276;

    // 0x14144864b: add rax, r8
    rax = v7903;

    // 0x14144864e: add rax, rcx
    rax = t277;

    // 0x141448651: add rax, rdx
    rax = t278;

    // 0x141448654: add rax, rsi
    rax = t279;

    // 0x141448661: add rcx, rax
    rcx = t280;

    // 0x141448664: add rcx, qword ptr [rbp - 0x60]
    rcx = t281;

    // 0x14144866f: pop rbp
    rbp = v2057;

    // 0x1403ffef6: mov rsp, r12
    rsp = v5721;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6105;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6254;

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
    r9 = v6198;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6884;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6903;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6932;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7185;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fff06: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t282;
    *(uint8_t*)0x7fff001fee4e = t283;
    *(uint8_t*)0x7fff001fee4d = t284;
    *(uint8_t*)0x7fff001fee4c = t285;
    *(uint8_t*)0x7fff001fee4b = t286;
    *(uint8_t*)0x7fff001fee4a = t287;
    *(uint8_t*)0x7fff001fee49 = t288;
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
    *(uint8_t*)0x7fff001fee77 = t289;
    *(uint8_t*)0x7fff001fee76 = t290;
    *(uint8_t*)0x7fff001fee75 = t291;
    *(uint8_t*)0x7fff001fee74 = t292;
    *(uint8_t*)0x7fff001fee73 = t293;
    *(uint8_t*)0x7fff001fee72 = t294;
    *(uint8_t*)0x7fff001fee71 = t295;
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
    *(uint8_t*)0x7fff001fee97 = t296;
    *(uint8_t*)0x7fff001fee96 = t297;
    *(uint8_t*)0x7fff001fee95 = t298;
    *(uint8_t*)0x7fff001fee94 = t299;
    *(uint8_t*)0x7fff001fee93 = t300;
    *(uint8_t*)0x7fff001fee92 = t301;
    *(uint8_t*)0x7fff001fee91 = t302;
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
    *(uint8_t*)0x7fff001feecf = t303;
    *(uint8_t*)0x7fff001feece = t304;
    *(uint8_t*)0x7fff001feecd = t305;
    *(uint8_t*)0x7fff001feecc = t306;
    *(uint8_t*)0x7fff001feecb = t307;
    *(uint8_t*)0x7fff001feeca = t308;
    *(uint8_t*)0x7fff001feec9 = t309;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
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
    *(uint8_t*)0x7fff001fef2f = t317;
    *(uint8_t*)0x7fff001fef2e = t318;
    *(uint8_t*)0x7fff001fef2d = t319;
    *(uint8_t*)0x7fff001fef2c = t320;
    *(uint8_t*)0x7fff001fef2b = t321;
    *(uint8_t*)0x7fff001fef2a = t322;
    *(uint8_t*)0x7fff001fef29 = t323;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t324;
    *(uint8_t*)0x7fff001fef3e = t325;
    *(uint8_t*)0x7fff001fef3d = t326;
    *(uint8_t*)0x7fff001fef3c = t327;
    *(uint8_t*)0x7fff001fef3b = t328;
    *(uint8_t*)0x7fff001fef3a = t329;
    *(uint8_t*)0x7fff001fef39 = t330;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t331;
    *(uint8_t*)0x7fff001fef46 = t332;
    *(uint8_t*)0x7fff001fef45 = t333;
    *(uint8_t*)0x7fff001fef44 = t334;
    *(uint8_t*)0x7fff001fef43 = t335;
    *(uint8_t*)0x7fff001fef42 = t336;
    *(uint8_t*)0x7fff001fef41 = t337;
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
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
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
    *(uint8_t*)0x7fff001fef97 = t345;
    *(uint8_t*)0x7fff001fef96 = t346;
    *(uint8_t*)0x7fff001fef95 = t347;
    *(uint8_t*)0x7fff001fef94 = t348;
    *(uint8_t*)0x7fff001fef93 = t349;
    *(uint8_t*)0x7fff001fef92 = t350;
    *(uint8_t*)0x7fff001fef91 = t351;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t352;
    *(uint8_t*)0x7fff001fef9e = t353;
    *(uint8_t*)0x7fff001fef9d = t354;
    *(uint8_t*)0x7fff001fef9c = t355;
    *(uint8_t*)0x7fff001fef9b = t356;
    *(uint8_t*)0x7fff001fef9a = t357;
    *(uint8_t*)0x7fff001fef99 = t358;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140423756: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f5231: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f523f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400f5251: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400f5266: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141447559: push rbp
    *(uint8_t*)0x7fff001fee37 = t338;
    *(uint8_t*)0x7fff001fee36 = t339;
    *(uint8_t*)0x7fff001fee35 = t340;
    *(uint8_t*)0x7fff001fee34 = t341;
    *(uint8_t*)0x7fff001fee33 = t342;
    *(uint8_t*)0x7fff001fee32 = t343;
    *(uint8_t*)0x7fff001fee31 = t344;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14144756c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t366;
    *(uint8_t*)0x7fff001fede6 = t367;
    *(uint8_t*)0x7fff001fede5 = t368;
    *(uint8_t*)0x7fff001fede4 = t369;
    *(uint8_t*)0x7fff001fede3 = t370;
    *(uint8_t*)0x7fff001fede2 = t371;
    *(uint8_t*)0x7fff001fede1 = t372;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x14144758a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xee;
    *(uint8_t*)0x7fff001fedc6 = 0xfd;
    *(uint8_t*)0x7fff001fedc5 = 0xc5;
    *(uint8_t*)0x7fff001fedc4 = 0x84;
    *(uint8_t*)0x7fff001fedc3 = 0xaa;
    *(uint8_t*)0x7fff001fedc2 = 0x64;
    *(uint8_t*)0x7fff001fedc1 = 0x53;
    *(uint64_t*)0x7fff001fedc0 = v2843;

    // 0x14144759b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x24b8504ab6803047;

    // 0x14144759e: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1414475ae: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x24b8504ab6803048;

    // 0x1414475b8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2889;

    // 0x1414475c8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5af32a541d55951a;

    // 0x1414475cf: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x1;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1414475dc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5af32a541d559519;

    // 0x1414475ef: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t373;
    *(uint8_t*)0x7fff001fedbe = t374;
    *(uint8_t*)0x7fff001fedbd = t375;
    *(uint8_t*)0x7fff001fedbc = t376;
    *(uint8_t*)0x7fff001fedbb = t377;
    *(uint8_t*)0x7fff001fedba = t378;
    *(uint8_t*)0x7fff001fedb9 = t379;
    *(uint64_t*)0x7fff001fedb8 = v2955;

    // 0x141447658: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xc3;
    *(uint8_t*)0x7fff001fed7e = 0x9a;
    *(uint8_t*)0x7fff001fed7d = 0xb8;
    *(uint8_t*)0x7fff001fed7c = 0x90;
    *(uint8_t*)0x7fff001fed7b = 0x81;
    *(uint8_t*)0x7fff001fed7a = 0x94;
    *(uint8_t*)0x7fff001fed79 = 0xe3;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x141447688: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3136;

    // 0x141447692: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2856;

    // 0x14144773e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3168;

    // 0x141447771: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3268;

    // 0x1414477ae: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3068;

    // 0x1414477c2: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x46;

    // 0x14144784f: cmp r14, rax
    *(bytes<0>*)<sym> = t380;

    // 0x14144785d: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t381;
    *(uint8_t*)0x7fff001fedee = t382;
    *(uint8_t*)0x7fff001feded = t383;
    *(uint8_t*)0x7fff001fedec = t384;
    *(uint8_t*)0x7fff001fedeb = t385;
    *(uint8_t*)0x7fff001fedea = t386;
    *(uint8_t*)0x7fff001fede9 = t387;
    *(uint64_t*)0x7fff001fede8 = v3569;

    // 0x141447890: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t388;
    *(uint8_t*)0x7fff001fedf6 = t389;
    *(uint8_t*)0x7fff001fedf5 = t390;
    *(uint8_t*)0x7fff001fedf4 = t391;
    *(uint8_t*)0x7fff001fedf3 = t392;
    *(uint8_t*)0x7fff001fedf2 = t393;
    *(uint8_t*)0x7fff001fedf1 = t394;
    *(uint64_t*)0x7fff001fedf0 = v3674;

    // 0x14144789e: cmp r9, rax
    *(bytes<0>*)<sym> = t395;

    // 0x1414478dd: cmp r14, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x1414478ff: movzx edx, r10b
    *(bytes<0>*)<sym> = t397;
    *(bytes<0>*)<sym> = t398;

    // 0x141447907: or edx, r8d
    *(bytes<0>*)<sym> = t399;

    // 0x14144790e: and edx, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x141447914: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3928;

    // 0x141447962: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t401;
    *(uint8_t*)0x7fff001fed86 = t402;
    *(uint8_t*)0x7fff001fed85 = t403;
    *(uint8_t*)0x7fff001fed84 = t404;
    *(uint8_t*)0x7fff001fed83 = t405;
    *(uint8_t*)0x7fff001fed82 = t406;
    *(uint8_t*)0x7fff001fed81 = t407;
    *(uint64_t*)0x7fff001fed80 = v3974;

    // 0x141447976: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t408;
    *(uint8_t*)0x7fff001fece6 = t409;
    *(uint8_t*)0x7fff001fece5 = t410;
    *(uint8_t*)0x7fff001fece4 = t411;
    *(uint8_t*)0x7fff001fece3 = t412;
    *(uint8_t*)0x7fff001fece2 = t413;
    *(uint8_t*)0x7fff001fece1 = t414;
    *(uint64_t*)0x7fff001fece0 = v3995;

    // 0x14144798a: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t415;
    *(uint8_t*)0x7fff001fed1e = t416;
    *(uint8_t*)0x7fff001fed1d = t417;
    *(uint8_t*)0x7fff001fed1c = t418;
    *(uint8_t*)0x7fff001fed1b = t419;
    *(uint8_t*)0x7fff001fed1a = t420;
    *(uint8_t*)0x7fff001fed19 = t421;
    *(uint64_t*)0x7fff001fed18 = v4016;

    // 0x14144799e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t422;
    *(uint8_t*)0x7fff001fecfe = t423;
    *(uint8_t*)0x7fff001fecfd = t424;
    *(uint8_t*)0x7fff001fecfc = t425;
    *(uint8_t*)0x7fff001fecfb = t426;
    *(uint8_t*)0x7fff001fecfa = t427;
    *(uint8_t*)0x7fff001fecf9 = t428;
    *(uint64_t*)0x7fff001fecf8 = v4037;

    // 0x1414479b3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x295715f15de63e9a;

    // 0x1414479ba: mov dword ptr [rbp - 0x34], esi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1414479cf: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xda4fa5a08d60eeac;

    // 0x1414479d6: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1414479eb: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4456fc26d4a6138f;

    // 0x1414479f2: mov dword ptr [rbp - 0x2c], edi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x141447a04: test r15, r15
    *(bytes<0>*)<sym> = v3556;

    // 0x141447a11: mov dword ptr [rbp - 0x14], r10d
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x141447a24: movzx ecx, bl
    *(bytes<0>*)<sym> = t429;
    *(bytes<0>*)<sym> = t430;

    // 0x141447a27: and ecx, r15d
    *(bytes<0>*)<sym> = t431;

    // 0x141447a2a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t432;
    *(uint8_t*)0x7fff001fee16 = t433;
    *(uint8_t*)0x7fff001fee15 = t434;
    *(uint8_t*)0x7fff001fee14 = t435;
    *(uint8_t*)0x7fff001fee13 = t436;
    *(uint8_t*)0x7fff001fee12 = t437;
    *(uint8_t*)0x7fff001fee11 = t438;
    *(uint64_t*)0x7fff001fee10 = v4234;

    // 0x141447a31: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4252;

    // 0x141447a3b: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t439;
    *(uint8_t*)0x7fff001fed2e = t440;
    *(uint8_t*)0x7fff001fed2d = t441;
    *(uint8_t*)0x7fff001fed2c = t442;
    *(uint8_t*)0x7fff001fed2b = t443;
    *(uint8_t*)0x7fff001fed2a = t444;
    *(uint8_t*)0x7fff001fed29 = t445;
    *(uint64_t*)0x7fff001fed28 = v4267;

    // 0x141447a4b: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4165;

    // 0x141447a97: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v4371;

    // 0x141447abc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x2;
    *(uint64_t*)0x7fff001fed50 = v4412;

    // 0x141447af0: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t446;
    *(uint8_t*)0x7fff001fed26 = t447;
    *(uint8_t*)0x7fff001fed25 = t448;
    *(uint8_t*)0x7fff001fed24 = t449;
    *(uint8_t*)0x7fff001fed23 = t450;
    *(uint8_t*)0x7fff001fed22 = t451;
    *(uint8_t*)0x7fff001fed21 = t452;
    *(uint64_t*)0x7fff001fed20 = v4451;

    // 0x141447b02: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4468;

    // 0x141447b18: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4485;

    // 0x141447b86: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141447b8e: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4595;

    // 0x141447c34: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t453;
    *(uint8_t*)0x7fff001fedde = t454;
    *(uint8_t*)0x7fff001feddd = t455;
    *(uint8_t*)0x7fff001feddc = t456;
    *(uint8_t*)0x7fff001feddb = t457;
    *(uint8_t*)0x7fff001fedda = t458;
    *(uint8_t*)0x7fff001fedd9 = t459;
    *(uint64_t*)0x7fff001fedd8 = v4850;

    // 0x141447c54: cmp r11, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x141447c96: cmp r11, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x141447c9d: and edi, esi
    *(bytes<0>*)<sym> = t462;

    // 0x141447cd8: cmp r11, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x141447ce3: and ecx, edi
    *(bytes<0>*)<sym> = t464;

    // 0x141447ce8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t465;
    *(uint8_t*)0x7fff001fed16 = t466;
    *(uint8_t*)0x7fff001fed15 = t467;
    *(uint8_t*)0x7fff001fed14 = t468;
    *(uint8_t*)0x7fff001fed13 = t469;
    *(uint8_t*)0x7fff001fed12 = t470;
    *(uint8_t*)0x7fff001fed11 = t471;
    *(uint64_t*)0x7fff001fed10 = v5062;

    // 0x141447d23: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x4d;
    *(uint8_t*)0x7fff001fecf6 = 0xaa;
    *(uint8_t*)0x7fff001fecf5 = 0xe1;
    *(uint8_t*)0x7fff001fecf4 = 0x22;
    *(uint8_t*)0x7fff001fecf3 = 0xd8;
    *(uint8_t*)0x7fff001fecf2 = 0x62;
    *(uint8_t*)0x7fff001fecf1 = 0xf1;
    *(uint64_t*)0x7fff001fecf0 = v5133;

    // 0x141447d4a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5184;

    // 0x141447d89: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x13;
    *(uint8_t*)0x7fff001fed06 = 0x69;
    *(uint8_t*)0x7fff001fed05 = 0x7d;
    *(uint8_t*)0x7fff001fed04 = 0xa1;
    *(uint8_t*)0x7fff001fed03 = 0x7e;
    *(uint8_t*)0x7fff001fed02 = 0xc4;
    *(uint8_t*)0x7fff001fed01 = 0x21;
    *(uint64_t*)0x7fff001fed00 = v5265;

    // 0x141447e27: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x44;
    *(uint8_t*)0x7fff001fee0e = 0xa7;
    *(uint8_t*)0x7fff001fee0d = 0x9c;
    *(uint8_t*)0x7fff001fee0c = 0xb1;
    *(uint8_t*)0x7fff001fee0b = 0x2f;
    *(uint8_t*)0x7fff001fee0a = 0x16;
    *(uint8_t*)0x7fff001fee09 = 0x19;
    *(uint64_t*)0x7fff001fee08 = v5455;

    // 0x141447e49: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t472;
    *(uint8_t*)0x7fff001fedd6 = t473;
    *(uint8_t*)0x7fff001fedd5 = t474;
    *(uint8_t*)0x7fff001fedd4 = t475;
    *(uint8_t*)0x7fff001fedd3 = t476;
    *(uint8_t*)0x7fff001fedd2 = t477;
    *(uint8_t*)0x7fff001fedd1 = t478;
    *(uint64_t*)0x7fff001fedd0 = v5506;

    // 0x141447e4d: mov eax, r12d
    *(bytes<0>*)<sym> = t479;

    // 0x141447eb5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x141447ebc: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t481;
    *(uint8_t*)0x7fff001fee2e = t481;

    // 0x141447ef9: cmp r9, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x141447f02: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x74;
    *(uint8_t*)0x7fff001fed66 = 0x93;
    *(uint8_t*)0x7fff001fed65 = 0x8c;
    *(uint8_t*)0x7fff001fed64 = 0xee;
    *(uint8_t*)0x7fff001fed63 = 0xe2;
    *(uint8_t*)0x7fff001fed62 = 0x22;
    *(uint8_t*)0x7fff001fed61 = 0x73;
    *(uint64_t*)0x7fff001fed60 = v5723;

    // 0x141447f33: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t483;
    *(uint8_t*)0x7fff001fed6e = t484;
    *(uint8_t*)0x7fff001fed6d = t485;
    *(uint8_t*)0x7fff001fed6c = t486;
    *(uint8_t*)0x7fff001fed6b = t487;
    *(uint8_t*)0x7fff001fed6a = t488;
    *(uint8_t*)0x7fff001fed69 = t489;
    *(uint64_t*)0x7fff001fed68 = v5776;

    // 0x141447f41: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v5789;

    // 0x141447f56: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t490;
    *(uint8_t*)0x7fff001fedf6 = t491;
    *(uint8_t*)0x7fff001fedf5 = t492;
    *(uint8_t*)0x7fff001fedf4 = t493;
    *(uint8_t*)0x7fff001fedf3 = t494;
    *(uint8_t*)0x7fff001fedf2 = t495;
    *(uint8_t*)0x7fff001fedf1 = t496;
    *(uint64_t*)0x7fff001fedf0 = v5804;

    // 0x141447f62: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5817;

    // 0x141447f71: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t497;
    *(uint8_t*)0x7fff001fed46 = t498;
    *(uint8_t*)0x7fff001fed45 = t499;
    *(uint8_t*)0x7fff001fed44 = t500;
    *(uint8_t*)0x7fff001fed43 = t501;
    *(uint8_t*)0x7fff001fed42 = t502;
    *(uint8_t*)0x7fff001fed41 = t503;
    *(uint64_t*)0x7fff001fed40 = v5830;

    // 0x141447f80: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5843;

    // 0x141447f8f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xf;
    *(uint8_t*)0x7fff001fedee = 0x64;
    *(uint8_t*)0x7fff001feded = 0x8f;
    *(uint8_t*)0x7fff001fedec = 0x48;
    *(uint8_t*)0x7fff001fedeb = 0xd9;
    *(uint8_t*)0x7fff001fedea = 0x71;
    *(uint8_t*)0x7fff001fede9 = 0x68;
    *(uint64_t*)0x7fff001fede8 = v5856;

    // 0x141447f9f: mov byte ptr [r11 + r8], cl
    *(uint8_t*)0x7fff001fed70 = 0x0;

    // 0x141447fb1: mov qword ptr [rcx + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0xd1;
    *(uint8_t*)0x7fff001ff00e = 0x3f;
    *(uint8_t*)0x7fff001ff00d = 0x80;
    *(uint8_t*)0x7fff001ff00c = 0xf4;
    *(uint8_t*)0x7fff001ff00b = 0x41;
    *(uint8_t*)0x7fff001ff00a = 0x3b;
    *(uint8_t*)0x7fff001ff009 = 0x2b;
    *(uint64_t*)0x7fff001ff008 = v4728;

    // 0x141447fbf: mov eax, edx
    *(bytes<0>*)<sym> = t504;

    // 0x141447fce: cmp r9, rdx
    *(bytes<0>*)<sym> = t505;

    // 0x141447fe6: movzx eax, al
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x141448010: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4321;

    // 0x141448064: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6113;

    // 0x1414480e2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t508;
    *(uint8_t*)0x7fff001fedae = t509;
    *(uint8_t*)0x7fff001fedad = t510;
    *(uint8_t*)0x7fff001fedac = t511;
    *(uint8_t*)0x7fff001fedab = t512;
    *(uint8_t*)0x7fff001fedaa = t513;
    *(uint8_t*)0x7fff001feda9 = t514;
    *(uint64_t*)0x7fff001feda8 = v6264;

    // 0x14144821d: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t515;
    *(uint8_t*)0x7fff001fee46 = t516;
    *(uint8_t*)0x7fff001fee45 = t517;
    *(uint8_t*)0x7fff001fee44 = t518;
    *(uint8_t*)0x7fff001fee43 = t519;
    *(uint8_t*)0x7fff001fee42 = t520;
    *(uint8_t*)0x7fff001fee41 = t521;
    *(uint64_t*)0x7fff001fee40 = v6602;

    // 0x141448221: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t522;
    *(uint8_t*)0x7fff001fee4e = t523;
    *(uint8_t*)0x7fff001fee4d = t524;
    *(uint8_t*)0x7fff001fee4c = t525;
    *(uint8_t*)0x7fff001fee4b = t526;
    *(uint8_t*)0x7fff001fee4a = t527;
    *(uint8_t*)0x7fff001fee49 = t528;
    *(uint64_t*)0x7fff001fee48 = v6105;

    // 0x141448226: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t529;
    *(uint8_t*)0x7fff001fee76 = t530;
    *(uint8_t*)0x7fff001fee75 = t531;
    *(uint8_t*)0x7fff001fee74 = t532;
    *(uint8_t*)0x7fff001fee73 = t533;
    *(uint8_t*)0x7fff001fee72 = t534;
    *(uint8_t*)0x7fff001fee71 = t535;
    *(uint64_t*)0x7fff001fee70 = v6254;

    // 0x14144822b: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t536;
    *(uint8_t*)0x7fff001feeee = t537;
    *(uint8_t*)0x7fff001feeed = t538;
    *(uint8_t*)0x7fff001feeec = t539;
    *(uint8_t*)0x7fff001feeeb = t540;
    *(uint8_t*)0x7fff001feeea = t541;
    *(uint8_t*)0x7fff001feee9 = t542;
    *(uint64_t*)0x7fff001feee8 = v6298;

    // 0x141448233: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t543;
    *(uint8_t*)0x7fff001fef2e = t544;
    *(uint8_t*)0x7fff001fef2d = t545;
    *(uint8_t*)0x7fff001fef2c = t546;
    *(uint8_t*)0x7fff001fef2b = t547;
    *(uint8_t*)0x7fff001fef2a = t548;
    *(uint8_t*)0x7fff001fef29 = t549;
    *(uint64_t*)0x7fff001fef28 = v6198;

    // 0x14144823e: lea edx, [rax + rdi]
    *(bytes<0>*)<sym> = t550;

    // 0x141448249: cmp al, dl
    *(bytes<0>*)<sym> = t551;

    // 0x14144824e: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141448268: movzx eax, bl
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x1414482ce: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t554;
    *(uint8_t*)0x7fff001fef36 = t555;
    *(uint8_t*)0x7fff001fef35 = t556;
    *(uint8_t*)0x7fff001fef34 = t557;
    *(uint8_t*)0x7fff001fef33 = t558;
    *(uint8_t*)0x7fff001fef32 = t559;
    *(uint8_t*)0x7fff001fef31 = t560;
    *(uint64_t*)0x7fff001fef30 = v6884;

    // 0x1414482dd: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t561;
    *(uint8_t*)0x7fff001fef46 = t562;
    *(uint8_t*)0x7fff001fef45 = t563;
    *(uint8_t*)0x7fff001fef44 = t564;
    *(uint8_t*)0x7fff001fef43 = t565;
    *(uint8_t*)0x7fff001fef42 = t566;
    *(uint8_t*)0x7fff001fef41 = t567;
    *(uint64_t*)0x7fff001fef40 = v6903;

    // 0x141448309: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t568;
    *(uint8_t*)0x7fff001fef66 = t569;
    *(uint8_t*)0x7fff001fef65 = t570;
    *(uint8_t*)0x7fff001fef64 = t571;
    *(uint8_t*)0x7fff001fef63 = t572;
    *(uint8_t*)0x7fff001fef62 = t573;
    *(uint8_t*)0x7fff001fef61 = t574;
    *(uint64_t*)0x7fff001fef60 = v6932;

    // 0x141448337: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6957;

    // 0x14144833f: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6970;

    // 0x14144841d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
    *(uint64_t*)0x7fff001fefb0 = v7185;

    // 0x14144844b: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7227;

    // 0x141448453: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7214;

    // 0x14144848c: sub edx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x14144848e: imul edx, r13d
    *(bytes<0>*)<sym> = t583;

    // 0x141448492: add edx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x141448499: sub edi, edx
    *(bytes<0>*)<sym> = t585;

    // 0x1414484b1: sub edx, edi
    *(bytes<0>*)<sym> = t586;

    // 0x1414484b7: add edx, edi
    *(bytes<0>*)<sym> = t587;

    // 0x1414484b9: mov dword ptr [r12 + 0x198], edx
    *(uint8_t*)0x7fff001fefdb = t588;
    *(uint8_t*)0x7fff001fefda = t589;
    *(uint8_t*)0x7fff001fefd9 = t590;
    *(uint32_t*)0x7fff001fefd8 = v7381;

    // 0x1414484cc: sub edx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x1414484ce: imul edx, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x1414484d2: add edx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x1414484d9: sub eax, edx
    *(bytes<0>*)<sym> = t594;

    // 0x1414484e6: sub edx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1414484ec: add edx, eax
    *(bytes<0>*)<sym> = t596;

    // 0x1414484ee: mov dword ptr [r12 + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint32_t*)0x7fff001fefdc = v7474;

    // 0x141448516: imul edi, r13d
    *(bytes<0>*)<sym> = t601;

    // 0x14144851a: add edi, edx
    *(bytes<0>*)<sym> = t602;

    // 0x141448521: sub ebx, edi
    *(bytes<0>*)<sym> = t603;

    // 0x14144852e: sub edi, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x141448534: add edi, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x141448536: mov dword ptr [r12 + 0x1a0], edi
    *(uint8_t*)0x7fff001fefe3 = t606;
    *(uint8_t*)0x7fff001fefe2 = t607;
    *(uint8_t*)0x7fff001fefe1 = t608;
    *(uint32_t*)0x7fff001fefe0 = v7574;

    // 0x14144854b: imul edi, r13d
    *(bytes<0>*)<sym> = t609;

    // 0x14144854f: add edi, edx
    *(bytes<0>*)<sym> = t610;

    // 0x141448556: sub edx, edi
    *(bytes<0>*)<sym> = t611;

    // 0x141448563: sub edi, edx
    *(bytes<0>*)<sym> = t612;

    // 0x141448569: add edi, edx
    *(bytes<0>*)<sym> = t613;

    // 0x14144856b: mov dword ptr [r12 + 0x1a4], edi
    *(uint8_t*)0x7fff001fefe7 = t614;
    *(uint8_t*)0x7fff001fefe6 = t615;
    *(uint8_t*)0x7fff001fefe5 = t616;
    *(uint8_t*)0x7fff001fefe4 = t617;
    *(uint32_t*)0x7fff001fefe4 = v7666;

    // 0x1414485c4: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t618;
    *(uint8_t*)0x7fff001fefee = t619;
    *(uint8_t*)0x7fff001fefed = t620;
    *(uint8_t*)0x7fff001fefec = t621;
    *(uint8_t*)0x7fff001fefeb = t622;
    *(uint8_t*)0x7fff001fefea = t623;
    *(uint8_t*)0x7fff001fefe9 = t624;
    *(uint64_t*)0x7fff001fefe8 = v7770;

    // 0x1414485d6: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xe8;
    *(uint8_t*)0x7fff001feff6 = 0xc8;
    *(uint8_t*)0x7fff001feff5 = 0xc3;
    *(uint8_t*)0x7fff001feff4 = 0x8f;
    *(uint8_t*)0x7fff001feff3 = 0x36;
    *(uint8_t*)0x7fff001feff2 = 0x9f;
    *(uint8_t*)0x7fff001feff1 = 0xeb;
    *(uint64_t*)0x7fff001feff0 = v7789;

    // 0x1414485f3: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v7812;

    // 0x1403ffef9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xfe;
    *(uint64_t*)0x7fff001fee38 = 0x1403ffefe;

    // 0x1403fff06: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x1403fff0a;

    // 0xd13f80f4413b2bae: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t625;
    *(uint8_t*)0xd13f80f4413b2bae = t625;

    // 0xd13f80f4413b2bb0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t626;
    *(uint8_t*)0xd13f80f4413b2bae = t626;

    // 0xd13f80f4413b2bb2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t627;
    *(uint8_t*)0xd13f80f4413b2bae = t627;

    // 0xd13f80f4413b2bb4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t628;
    *(uint8_t*)0xd13f80f4413b2bae = t628;

    // 0xd13f80f4413b2bb6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t629;
    *(uint8_t*)0xd13f80f4413b2bae = t629;

    // 0xd13f80f4413b2bb8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t630;
    *(uint8_t*)0xd13f80f4413b2bae = t630;

    // 0xd13f80f4413b2bba: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t631;
    *(uint8_t*)0xd13f80f4413b2bae = t631;

    // 0xd13f80f4413b2bbc: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t632;
    *(uint8_t*)0xd13f80f4413b2bae = t632;

    // 0xd13f80f4413b2bbe: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t633;
    *(uint8_t*)0xd13f80f4413b2bae = t633;

    // 0xd13f80f4413b2bc0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t634;
    *(uint8_t*)0xd13f80f4413b2bae = t634;

    // 0xd13f80f4413b2bc2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t635;
    *(uint8_t*)0xd13f80f4413b2bae = t635;

    // 0xd13f80f4413b2bc4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t636;
    *(uint8_t*)0xd13f80f4413b2bae = t636;

    // 0xd13f80f4413b2bc6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t637;
    *(uint8_t*)0xd13f80f4413b2bae = t637;

    // 0xd13f80f4413b2bc8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t638;
    *(uint8_t*)0xd13f80f4413b2bae = t638;

    // 0xd13f80f4413b2bca: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t639;
    *(uint8_t*)0xd13f80f4413b2bae = t639;

    // 0xd13f80f4413b2bcc: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t640;
    *(uint8_t*)0xd13f80f4413b2bae = t640;

    // 0xd13f80f4413b2bce: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t641;
    *(uint8_t*)0xd13f80f4413b2bae = t641;

    // 0xd13f80f4413b2bd0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t642;
    *(uint8_t*)0xd13f80f4413b2bae = t642;

    // 0xd13f80f4413b2bd2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t643;
    *(uint8_t*)0xd13f80f4413b2bae = t643;

    // 0xd13f80f4413b2bd4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t644;
    *(uint8_t*)0xd13f80f4413b2bae = t644;

    // 0xd13f80f4413b2bd6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t645;
    *(uint8_t*)0xd13f80f4413b2bae = t645;

    // 0xd13f80f4413b2bd8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t646;
    *(uint8_t*)0xd13f80f4413b2bae = t646;

    // 0xd13f80f4413b2bda: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t647;
    *(uint8_t*)0xd13f80f4413b2bae = t647;

    // 0xd13f80f4413b2bdc: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t648;
    *(uint8_t*)0xd13f80f4413b2bae = t648;

    // 0xd13f80f4413b2bde: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t649;
    *(uint8_t*)0xd13f80f4413b2bae = t649;

    // 0xd13f80f4413b2be0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t650;
    *(uint8_t*)0xd13f80f4413b2bae = t650;

    // 0xd13f80f4413b2be2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t651;
    *(uint8_t*)0xd13f80f4413b2bae = t651;

    // 0xd13f80f4413b2be4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t652;
    *(uint8_t*)0xd13f80f4413b2bae = t652;

    // 0xd13f80f4413b2be6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t653;
    *(uint8_t*)0xd13f80f4413b2bae = t653;

    // 0xd13f80f4413b2be8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t654;
    *(uint8_t*)0xd13f80f4413b2bae = t654;

    // 0xd13f80f4413b2bea: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t655;
    *(uint8_t*)0xd13f80f4413b2bae = t655;

    // 0xd13f80f4413b2bec: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t656;
    *(uint8_t*)0xd13f80f4413b2bae = t656;

    // 0xd13f80f4413b2bee: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t657;
    *(uint8_t*)0xd13f80f4413b2bae = t657;

    // 0xd13f80f4413b2bf0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t658;
    *(uint8_t*)0xd13f80f4413b2bae = t658;

    // 0xd13f80f4413b2bf2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t659;
    *(uint8_t*)0xd13f80f4413b2bae = t659;

    // 0xd13f80f4413b2bf4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t660;
    *(uint8_t*)0xd13f80f4413b2bae = t660;

    // 0xd13f80f4413b2bf6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t661;
    *(uint8_t*)0xd13f80f4413b2bae = t661;

    // 0xd13f80f4413b2bf8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t662;
    *(uint8_t*)0xd13f80f4413b2bae = t662;

    // 0xd13f80f4413b2bfa: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t663;
    *(uint8_t*)0xd13f80f4413b2bae = t663;

    // 0xd13f80f4413b2bfc: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t664;
    *(uint8_t*)0xd13f80f4413b2bae = t664;

    // 0xd13f80f4413b2bfe: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t665;
    *(uint8_t*)0xd13f80f4413b2bae = t665;

    // 0xd13f80f4413b2c00: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t666;
    *(uint8_t*)0xd13f80f4413b2bae = t666;

    // 0xd13f80f4413b2c02: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t667;
    *(uint8_t*)0xd13f80f4413b2bae = t667;
```
