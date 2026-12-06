# Devirtualized pseudocode — chain driver_14047b529

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047b529` |
| seed | `0xa00db99d7f836ebb` |
| insns_emulated | `3853` |
| expected_insns | `1144` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a76` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1130 |
| raw mem_writes | 6369 |
| stmts after lifting | 2363 |
| constant-only writes before fold | 1092 |
| constant-only writes after fold  | 1092 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 568 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a78
```

## CSE common sub-expressions

```
    t1 = (v3509 & v3507)
    t2 = (0x6 + v3494)
    t3 = (v3518 & v3507)
    t4 = (v3494 >> 0x23)
    t5 = zext<?>(v3542)
    t6 = (v3543 << 0x23)
    t7 = (v3551 | v3520)
    t8 = (v3578 ^ v3576)
    t9 = (v3582 * v3576)
   t10 = (v3593 >> 0x3c)
   t11 = (v3604 >> 0x20)
   t12 = (v3606 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t13 = (v3620 - v3558)
   t14 = (v3613 ^ v3589)
   t15 = (v3645 * v3576)
   t16 = (v3658 ^ v3656)
   t17 = (v3662 * v3656)
   t18 = (v3673 >> 0x3c)
   t19 = (v3682 >> 0x20)
   t20 = (v3684 >> (zext<64>(extract<7:0>(v3675)) & 0x3f))
   t21 = (v3691 ^ v3669)
   t22 = (v3698 * v3656)
   t23 = (v3652 ^ v3705)
   t24 = (v3718 ^ v3716)
   t25 = (v3722 * v3716)
   t26 = (v3733 >> 0x3c)
   t27 = (v3742 >> 0x20)
   t28 = (v3744 >> (zext<64>(extract<7:0>(v3735)) & 0x3f))
   t29 = (v3758 + v3709)
   t30 = (v3751 ^ v3729)
   t31 = (v3768 * v3716)
   t32 = (v3775 ^ v3705)
   t33 = (v3788 ^ v3786)
   t34 = (v3801 * v3786)
   t35 = (v3812 >> 0x3c)
   t36 = (v3821 >> 0x20)
   t37 = (v3823 >> (zext<64>(extract<7:0>(v3814)) & 0x3f))
   t38 = (v3837 ^ v3779)
   t39 = (v3830 ^ v3808)
   t40 = (v3846 * v3786)
   t41 = (v3853 ^ v3705)
   t42 = (v3864 ^ v3857)
   t43 = (v3866 | v3839)
   t44 = concat(0x0, ((v3885 == 1) ? 0x1 : 0x0))
   t45 = (v3720 ^ v4036)
   t46 = (v4038 * v4036)
   t47 = (v4049 >> 0x3c)
   t48 = (v4058 >> 0x20)
   t49 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t50 = (v4067 ^ v4045)
   t51 = (v4087 * v4036)
   t52 = (v4094 ^ v3705)
   t53 = concat(0x0, ((v4113 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4134)
   t55 = (v3760 * v4135)
   t56 = (v4170 - v4153)
   t57 = (v4184 ^ v4180)
   t58 = (v4186 * v4180)
   t59 = (v4197 >> 0x3c)
   t60 = (v4206 >> 0x20)
   t61 = (v4208 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
   t62 = (v4235 + v4153)
   t63 = (v4215 ^ v4193)
   t64 = (v4247 * v4180)
   t65 = (v4260 ^ v4258)
   t66 = (v4264 * v4258)
   t67 = (v4275 >> 0x3c)
   t68 = (v4284 >> 0x20)
   t69 = (v4286 >> (zext<64>(extract<7:0>(v4277)) & 0x3f))
   t70 = (v4293 ^ v4271)
   t71 = (v4300 * v4258)
   t72 = (v4307 ^ v4254)
   t73 = (v4320 ^ v4318)
   t74 = (v4324 * v4318)
   t75 = (v4335 >> 0x3c)
   t76 = (v4344 >> 0x20)
   t77 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t78 = (v4360 ^ v4311)
   t79 = (v4353 ^ v4331)
   t80 = (v4382 * v4318)
   t81 = (v4389 ^ v4254)
   t82 = (v4402 ^ v4400)
   t83 = (v4404 * v4400)
   t84 = (v4415 >> 0x3c)
   t85 = (v4424 >> 0x20)
   t86 = (v4426 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
   t87 = (v4440 ^ v4393)
   t88 = (v4433 ^ v4411)
   t89 = (v4460 * v4400)
   t90 = (v4467 ^ v4254)
   t91 = (v4478 ^ v4471)
   t92 = (v4498 - v4239)
   t93 = (v4519 | v4369)
   t94 = (v4521 | v4480)
   t95 = concat(extract<63:8>(v4322), ((v4533 == 0) ? 0x1 : 0x0))
   t96 = concat(extract<63:8>(v4322), (((v4533 == 0) ? 0x1 : 0x0) & 0x1))
   t97 = (v4555 * v3924)
   t98 = (v4578 >> 0x23)
   t99 = (v4574 & v4589)
  t100 = (v4587 & v4589)
  t101 = zext<?>(v4613)
  t102 = zext<?>(v4632)
  t103 = (v4652 + v3924)
  t104 = (v4654 + v4643)
  t105 = (v4614 << 0x23)
  t106 = (v4670 | v4598)
  t107 = zext<?>(v4684)
  t108 = zext<?>(v4692)
  t109 = zext<?>(v4700)
  t110 = (v4662 >> 0x3f)
  t111 = zext<?>(v4715)
  t112 = concat(extract<63:8>(v4716), (extract<7:0>(v4708) & extract<7:0>(v4700)))
  t113 = (v4727 ^ v4725)
  t114 = (v4729 * v4725)
  t115 = (v4740 >> 0x3c)
  t116 = (v4749 >> 0x20)
  t117 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
  t118 = concat(extract<63:8>(v4716), ((extract<7:0>(v4708) & extract<7:0>(v4700)) ^ extract<7:0>(v4700)))
  t119 = (v4758 ^ v4736)
  t120 = (v4772 * v4725)
  t121 = (v4785 ^ v4783)
  t122 = (v4787 * v4783)
  t123 = (v4798 >> 0x3c)
  t124 = (v4807 >> 0x20)
  t125 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
  t126 = (v4816 ^ v4794)
  t127 = (v4823 * v4783)
  t128 = (v4779 ^ v4830)
  t129 = (v4841 ^ v4834)
  t130 = (v4852 ^ v4850)
  t131 = (v4854 * v4850)
  t132 = (v4865 >> 0x3c)
  t133 = (v4874 >> 0x20)
  t134 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
  t135 = (v4883 ^ v4861)
  t136 = (v4890 * v4850)
  t137 = (v4897 ^ v4830)
  t138 = (v4908 ^ v4901)
  t139 = (v4677 ^ v4917)
  t140 = (v4919 * v4917)
  t141 = (v4930 >> 0x3c)
  t142 = (v4939 >> 0x20)
  t143 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t144 = (v4910 | v4843)
  t145 = (v4948 ^ v4926)
  t146 = (v4962 * v4917)
  t147 = (v4969 ^ v4830)
  t148 = (v4980 ^ v4973)
  t149 = (v4982 | v4955)
  t150 = concat(extract<63:8>(v4830), ((v4994 == 0) ? 0x1 : 0x0))
  t151 = concat(extract<63:8>(v4716), ~(((extract<7:0>(v4708) & extract<7:0>(v4700)) ^ extract<7:0>(v4700))))
  t152 = concat(extract<63:8>(v4830), (((v4994 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4708) & extract<7:0>(v4700)) ^ extract<7:0>(v4700)))))
  t153 = concat(extract<63:8>(v4708), (extract<7:0>(v4708) & (((v4994 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4708) & extract<7:0>(v4700)) ^ extract<7:0>(v4700))))))
  t154 = concat(extract<63:8>(v4708), ((extract<7:0>(v4708) & (((v4994 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4708) & extract<7:0>(v4700)) ^ extract<7:0>(v4700))))) ^ (((v4994 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4708) & extract<7:0>(v4700)) ^ extract<7:0>(v4700))))))
  t155 = zext<?>(v5211)
  t156 = zext<?>(v5222)
  t157 = zext<?>(v5225)
  t158 = (v5244 * v5226)
  t159 = (v4239 + v5246)
  t160 = (v5291 - v5276)
  t161 = -(v5276)
  t162 = (v5512 - v4239)
  t163 = (v5514 - v5278)
  t164 = (v5522 - v5322)
  t165 = (v5538 + v5530)
  t166 = (v5301 - v5552)
  t167 = (v5573 + v5565)
  t168 = (v5950 - v4239)
  t169 = (v5957 - v5965)
  t170 = (v5967 - v5322)
  t171 = (v5999 + v5991)
  t172 = (v4239 + v3898)
  t173 = (v6009 + v5965)
  t174 = (v6017 + v5552)
  t175 = (v6041 + v6033)
  t176 = (v6102 * v6104)
  t177 = (v6118 | v4135)
  t178 = (v6127 * v6120)
  t179 = (v6106 - v6135)
  t180 = (v6143 * v6151)
  t181 = (v6129 + v6153)
  t182 = (v6110 - v6157)
  t183 = -(v6135)
  t184 = (v6135 + v6153)
  t185 = (v6199 - v6153)
  t186 = (v6235 - v6153)
  t187 = (v6243 + v6269)
  t188 = (v6165 - v6269)
  t189 = (v6259 - v6269)
  t190 = (v6383 * v6385)
  t191 = (v6385 - v6376)
  t192 = (v6391 + v6399)
  t193 = (v6401 * v6133)
  t194 = (v6376 + v6403)
  t195 = (v6387 - v6420)
  t196 = (v6428 + v6399)
  t197 = (v6436 * v6151)
  t198 = (v6403 + v6444)
  t199 = (v6391 - v6450)
  t200 = (v6466 - v6420)
  t201 = (v6468 - v6444)
  t202 = (v6476 + v6399)
  t203 = (v6458 - v6494)
  t204 = (v6500 + v6399)
  t205 = (v6444 + v6420)
  t206 = (v6484 - v6494)
  t207 = (v6516 + v6494)
  t208 = (v6594 + v6586)
  t209 = zext<?>(v6642)
  t210 = zext<?>(v6645)
  t211 = zext<?>(v6653)
  t212 = zext<?>(v6656)
  t213 = (v6664 >> 0x1e)
  t214 = zext<?>(v6673)
  t215 = zext<?>(v6676)
  t216 = zext<?>(v6692)
  t217 = (v6693 << 0x1e)
  t218 = (v6657 | v6703)
  t219 = zext<?>(v6717)
  t220 = (v6725 >> 0x3c)
  t221 = concat(extract<63:8>(v6727), (extract<7:0>(v6727) + zext<?>(v6736)))
  t222 = zext<?>(v6751)
  t223 = (v6752 << 0x3c)
  t224 = (v6710 & v6761)
  t225 = (v6763 | v6754)
  t226 = (v6640 - v6770)
  t227 = (v6407 | v6498)
  t228 = (v6819 | v6448)
  t229 = (v6828 * v6777)
  t230 = (v6835 + v6770)
  t231 = (v7089 * v4135)
  t232 = (v7105 * v7103)
  t233 = (v7107 - v7095)
  t234 = (v7111 + v7103)
  t235 = (v7077 * v7131)
  t236 = (v7133 - v7095)
  t237 = (v7137 - v7127)
  t238 = (v7145 + v7131)
  t239 = (v7153 * v6826)
  t240 = (v7095 + v7127)
  t241 = (v7188 + v7184)
  t242 = (v7174 & v7198)
  t243 = (v7163 >> 0x29)
  t244 = zext<?>(v7234)
  t245 = zext<?>(v7250)
  t246 = zext<?>(v7274)
  t247 = (v7275 << 0x29)
  t248 = -(v7095)
  t249 = (v7290 + v7283)
  t250 = (v7091 + v7127)
  t251 = (v7081 - v7306)
  t252 = (v7298 - v7127)
  t253 = (v7322 - v7184)
  t254 = (v7190 + v7338)
  t255 = (v7314 - v7184)
  t256 = (v7350 - v7338)
  t257 = (v7484 - v7127)
  t258 = (v7492 - v7184)
  t259 = (v7500 - v7338)
  t260 = (v7612 | v4135)
  t261 = (v7614 | v7621)
  t262 = (v7632 | v7639)
  t263 = (v7641 * v7593)
  t264 = (v7652 - v7648)
  t265 = (v7668 + v7660)
  t266 = (v7593 - v7648)
  t267 = (v7648 + v7572)
  t268 = (v7714 + v7706)
  t269 = (v7736 | v7621)
  t270 = (v7738 * v7745)
  t271 = (v7751 * v7747)
  t272 = (v7753 + v7745)
  t273 = -(v7745)
  t274 = (v7775 * v7747)
  t275 = (v7767 + v7777)
  t276 = (v7757 + v7789)
  t277 = (v7777 - v7789)
  t278 = (v7845 | v7639)
  t279 = (v7912 | v4442)
  t280 = (v7914 | v4362)
  t281 = concat(extract<63:8>(v7978), ((v7935 == 1) ? 0x1 : 0x0))
  t282 = concat(extract<63:8>(v8046), ~(v5210))
  t283 = concat(extract<63:8>(v8046), (~(v5210) | ((v7935 == 1) ? 0x1 : 0x0)))
  t284 = concat(extract<63:8>(v8046), ((~(v5210) | ((v7935 == 1) ? 0x1 : 0x0)) & 0xb4))
  t285 = zext<?>(v8065)
  t286 = zext<?>(v8068)
  t287 = (v8076 | v8069)
  t288 = (v8090 * v8083)
  t289 = (v8096 + v8092)
  t290 = (v8098 * v3978)
  t291 = (v8121 * v8123)
  t292 = (v8139 * v8131)
  t293 = (v8145 - v8141)
  t294 = (v8153 * v7639)
  t295 = (v8161 + v8141)
  t296 = (v8131 - v8165)
  t297 = -(v8165)
  t298 = (v8173 + v8199)
  t299 = (v8181 - v8199)
  t300 = (v8189 - v8199)
  t301 = (v8308 * v7639)
  t302 = (v8320 - v8316)
  t303 = (v8330 + v8322)
  t304 = (v8316 + v8306)
  t305 = (v8350 + v8340)
  t306 = (v8404 * v8406)
  t307 = (v8412 * v8406)
  t308 = (v8418 + v8414)
  t309 = (v8414 - v8428)
  t310 = (v8440 + v8432)
  t311 = (v8442 * v7639)
  t312 = (v8432 - v8450)
  t313 = (v8462 + v8454)
  t314 = (v8454 - v8472)
  t315 = (v8484 + v8476)
  t316 = (v8506 + v8498)
  t317 = (v8528 + v8520)
  t318 = (v8408 + v2870)
  t319 = (v8542 + v8428)
  t320 = (v8550 + v8450)
  t321 = (v8558 + v8472)
  t322 = (v8598 + v8590)
  t323 = (v8600 + v7939)
  t324 = (v8782 * v8780)
  t325 = (v8788 >> 0x20)
  t326 = (v8797 >> 0x3c)
  t327 = (v8790 >> (zext<64>(extract<7:0>(v8799)) & 0x3f))
  t328 = (v8806 ^ v8784)
  t329 = (v8815 * v8780)
  t330 = (v8822 ^ v8776)
  t331 = (v8778 << 0x30)
  t332 = (v8833 | v8672)
  t333 = (v8847 * v8826)
  t334 = -(v8849)
  t335 = (v8865 * v8826)
  t336 = (v8871 ^ v8776)
  t337 = (v8873 ^ v8867)
  t338 = (v8887 * v8826)
  t339 = (v8893 - v8889)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2054)
  t355 = extract<55:48>(v2054)
  t356 = extract<47:40>(v2054)
  t357 = extract<39:32>(v2054)
  t358 = extract<31:24>(v2054)
  t359 = extract<23:16>(v2054)
  t360 = extract<15:8>(v2054)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2056)
  t369 = extract<55:48>(v2056)
  t370 = extract<47:40>(v2056)
  t371 = extract<39:32>(v2056)
  t372 = extract<31:24>(v2056)
  t373 = extract<23:16>(v2056)
  t374 = extract<15:8>(v2056)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2053)
  t383 = extract<55:48>(v2053)
  t384 = extract<47:40>(v2053)
  t385 = extract<39:32>(v2053)
  t386 = extract<31:24>(v2053)
  t387 = extract<23:16>(v2053)
  t388 = extract<15:8>(v2053)
  t389 = extract<63:56>(v2055)
  t390 = extract<55:48>(v2055)
  t391 = extract<47:40>(v2055)
  t392 = extract<39:32>(v2055)
  t393 = extract<31:24>(v2055)
  t394 = extract<23:16>(v2055)
  t395 = extract<15:8>(v2055)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v2403)
  t404 = extract<55:48>(v2403)
  t405 = extract<47:40>(v2403)
  t406 = extract<39:32>(v2403)
  t407 = extract<31:24>(v2403)
  t408 = extract<23:16>(v2403)
  t409 = extract<15:8>(v2403)
  t410 = extract<63:56>(v2059)
  t411 = extract<55:48>(v2059)
  t412 = extract<47:40>(v2059)
  t413 = extract<39:32>(v2059)
  t414 = extract<31:24>(v2059)
  t415 = extract<23:16>(v2059)
  t416 = extract<15:8>(v2059)
  t417 = extract<63:56>(v2049)
  t418 = extract<55:48>(v2049)
  t419 = extract<47:40>(v2049)
  t420 = extract<39:32>(v2049)
  t421 = extract<31:24>(v2049)
  t422 = extract<23:16>(v2049)
  t423 = extract<15:8>(v2049)
  t424 = extract<63:56>(v3494)
  t425 = extract<55:48>(v3494)
  t426 = extract<47:40>(v3494)
  t427 = extract<39:32>(v3494)
  t428 = extract<31:24>(v3494)
  t429 = extract<23:16>(v3494)
  t430 = extract<15:8>(v3494)
  t431 = (v3520 - v3511)
  t432 = (extract<31:0>(v3527) + zext<?>(v3536))
  t433 = extract<63:56>(v3630)
  t434 = extract<55:48>(v3630)
  t435 = extract<47:40>(v3630)
  t436 = extract<39:32>(v3630)
  t437 = extract<31:24>(v3630)
  t438 = extract<23:16>(v3630)
  t439 = extract<15:8>(v3630)
  t440 = extract<63:56>(v3720)
  t441 = extract<55:48>(v3720)
  t442 = extract<47:40>(v3720)
  t443 = extract<39:32>(v3720)
  t444 = extract<31:24>(v3720)
  t445 = extract<23:16>(v3720)
  t446 = extract<15:8>(v3720)
  t447 = extract<63:56>(v3911)
  t448 = extract<55:48>(v3911)
  t449 = extract<47:40>(v3911)
  t450 = extract<39:32>(v3911)
  t451 = extract<31:24>(v3911)
  t452 = extract<23:16>(v3911)
  t453 = extract<15:8>(v3911)
  t454 = extract<63:56>(v3939)
  t455 = extract<55:48>(v3939)
  t456 = extract<47:40>(v3939)
  t457 = extract<39:32>(v3939)
  t458 = extract<31:24>(v3939)
  t459 = extract<23:16>(v3939)
  t460 = extract<15:8>(v3939)
  t461 = extract<63:56>(v3952)
  t462 = extract<55:48>(v3952)
  t463 = extract<47:40>(v3952)
  t464 = extract<39:32>(v3952)
  t465 = extract<31:24>(v3952)
  t466 = extract<23:16>(v3952)
  t467 = extract<15:8>(v3952)
  t468 = extract<63:56>(v3978)
  t469 = extract<55:48>(v3978)
  t470 = extract<47:40>(v3978)
  t471 = extract<39:32>(v3978)
  t472 = extract<31:24>(v3978)
  t473 = extract<23:16>(v3978)
  t474 = extract<15:8>(v3978)
  t475 = extract<63:56>(v3991)
  t476 = extract<55:48>(v3991)
  t477 = extract<47:40>(v3991)
  t478 = extract<39:32>(v3991)
  t479 = extract<31:24>(v3991)
  t480 = extract<23:16>(v3991)
  t481 = extract<15:8>(v3991)
  t482 = (v4098 - v4105)
  t483 = (extract<31:0>(v4132) & extract<31:0>(v4034))
  t484 = extract<63:56>(v4135)
  t485 = extract<55:48>(v4135)
  t486 = extract<47:40>(v4135)
  t487 = extract<39:32>(v4135)
  t488 = extract<31:24>(v4134)
  t489 = extract<23:16>(v4134)
  t490 = extract<15:8>(v4134)
  t491 = extract<63:56>(v4362)
  t492 = extract<55:48>(v4362)
  t493 = extract<47:40>(v4362)
  t494 = extract<39:32>(v4362)
  t495 = extract<31:24>(v4362)
  t496 = extract<23:16>(v4362)
  t497 = extract<15:8>(v4362)
  t498 = extract<63:56>(v4442)
  t499 = extract<55:48>(v4442)
  t500 = extract<47:40>(v4442)
  t501 = extract<39:32>(v4442)
  t502 = extract<31:24>(v4442)
  t503 = extract<23:16>(v4442)
  t504 = extract<15:8>(v4442)
  t505 = extract<63:56>(v4480)
  t506 = extract<55:48>(v4480)
  t507 = extract<47:40>(v4480)
  t508 = extract<39:32>(v4480)
  t509 = extract<31:24>(v4480)
  t510 = extract<23:16>(v4480)
  t511 = extract<15:8>(v4480)
  t512 = extract<63:56>(v4500)
  t513 = extract<55:48>(v4500)
  t514 = extract<47:40>(v4500)
  t515 = extract<39:32>(v4500)
  t516 = extract<31:24>(v4500)
  t517 = extract<23:16>(v4500)
  t518 = extract<15:8>(v4500)
  t519 = extract<63:56>(v3924)
  t520 = extract<55:48>(v3924)
  t521 = extract<47:40>(v3924)
  t522 = extract<39:32>(v3924)
  t523 = extract<31:24>(v3924)
  t524 = extract<23:16>(v3924)
  t525 = extract<15:8>(v3924)
  t526 = (v4598 - v4591)
  t527 = (extract<31:0>(v4580) + zext<?>(v4607))
  t528 = (v4598 - 0x1)
  t529 = (v4613 - (0xffffffff + zext<?>(v4624)))
  t530 = (v4632 - 0x1)
  t531 = (v4684 >> 0x1c)
  t532 = (v4692 & 0x1)
  t533 = extract<31:0>(v4708)
  t534 = ((extract<7:0>(v4708) & (((v4994 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4708) & extract<7:0>(v4700)) ^ extract<7:0>(v4700))))) ^ (((v4994 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4708) & extract<7:0>(v4700)) ^ extract<7:0>(v4700)))))
  t535 = zext<?>(v5210)
  t536 = extract<31:24>(v5211)
  t537 = extract<23:16>(v5211)
  t538 = extract<15:8>(v5211)
  t539 = (((v4533 == 0) ? 0x1 : 0x0) & 0x1)
  t540 = zext<?>(v5221)
  t541 = (v5222 & v5211)
  t542 = extract<63:56>(v5226)
  t543 = extract<55:48>(v5226)
  t544 = extract<47:40>(v5226)
  t545 = extract<39:32>(v5226)
  t546 = extract<31:24>(v5225)
  t547 = extract<23:16>(v5225)
  t548 = extract<15:8>(v5225)
  t549 = extract<63:56>(v5246)
  t550 = extract<55:48>(v5246)
  t551 = extract<47:40>(v5246)
  t552 = extract<39:32>(v5246)
  t553 = extract<31:24>(v5246)
  t554 = extract<23:16>(v5246)
  t555 = extract<15:8>(v5246)
  t556 = extract<63:56>(v5552)
  t557 = extract<55:48>(v5552)
  t558 = extract<47:40>(v5552)
  t559 = extract<39:32>(v5552)
  t560 = extract<31:24>(v5552)
  t561 = extract<23:16>(v5552)
  t562 = extract<15:8>(v5552)
  t563 = extract<63:56>(v6083)
  t564 = extract<55:48>(v6083)
  t565 = extract<47:40>(v6083)
  t566 = extract<39:32>(v6083)
  t567 = extract<31:24>(v6083)
  t568 = extract<23:16>(v6083)
  t569 = extract<15:8>(v6083)
  t570 = extract<63:56>(v6355)
  t571 = extract<55:48>(v6355)
  t572 = extract<47:40>(v6355)
  t573 = extract<39:32>(v6355)
  t574 = extract<31:24>(v6355)
  t575 = extract<23:16>(v6355)
  t576 = extract<15:8>(v6355)
  t577 = extract<63:56>(v6133)
  t578 = extract<55:48>(v6133)
  t579 = extract<47:40>(v6133)
  t580 = extract<39:32>(v6133)
  t581 = extract<31:24>(v6133)
  t582 = extract<23:16>(v6133)
  t583 = extract<15:8>(v6133)
  t584 = extract<63:56>(v6619)
  t585 = extract<55:48>(v6619)
  t586 = extract<47:40>(v6619)
  t587 = extract<39:32>(v6619)
  t588 = extract<31:24>(v6619)
  t589 = extract<23:16>(v6619)
  t590 = extract<15:8>(v6619)
  t591 = extract<31:0>(v6640)
  t592 = (v6642 & 0x3fffffff)
  t593 = extract<31:0>((0x18 + v6640))
  t594 = (v6653 & 0x3fffffff)
  t595 = extract<31:0>(v6666)
  t596 = (v6673 & 0x3fffffff)
  t597 = (v6656 - v6645)
  t598 = (extract<31:0>(v6666) + zext<?>(v6686))
  t599 = (v6692 & 0x3fffffff)
  t600 = (v6717 - v6676)
  t601 = (extract<7:0>(v6727) + zext<?>(v6736))
  t602 = zext<?>(v6750)
  t603 = extract<63:56>(v6839)
  t604 = extract<55:48>(v6839)
  t605 = extract<47:40>(v6839)
  t606 = extract<39:32>(v6839)
  t607 = extract<31:24>(v6839)
  t608 = extract<23:16>(v6839)
  t609 = extract<15:8>(v6839)
  t610 = extract<31:0>(v7225)
  t611 = (extract<31:0>(v7225) + zext<?>(v7244))
  t612 = (v7250 - (v7234 + zext<?>(v7268)))
  t613 = extract<63:56>(v7939)
  t614 = extract<55:48>(v7939)
  t615 = extract<47:40>(v7939)
  t616 = extract<39:32>(v7939)
  t617 = extract<31:24>(v7939)
  t618 = extract<23:16>(v7939)
  t619 = extract<15:8>(v7939)
  t620 = extract<63:56>(v7952)
  t621 = extract<55:48>(v7952)
  t622 = extract<47:40>(v7952)
  t623 = extract<39:32>(v7952)
  t624 = extract<31:24>(v7952)
  t625 = extract<23:16>(v7952)
  t626 = extract<15:8>(v7952)
  t627 = extract<63:56>(v7965)
  t628 = extract<55:48>(v7965)
  t629 = extract<47:40>(v7965)
  t630 = extract<39:32>(v7965)
  t631 = extract<31:24>(v7965)
  t632 = extract<23:16>(v7965)
  t633 = extract<15:8>(v7965)
  t634 = extract<63:56>(v7978)
  t635 = extract<55:48>(v7978)
  t636 = extract<47:40>(v7978)
  t637 = extract<39:32>(v7978)
  t638 = extract<31:24>(v7978)
  t639 = extract<23:16>(v7978)
  t640 = extract<15:8>(v7978)
  t641 = extract<63:56>(v7560)
  t642 = extract<55:48>(v7560)
  t643 = extract<47:40>(v7560)
  t644 = extract<39:32>(v7560)
  t645 = extract<31:24>(v7560)
  t646 = extract<23:16>(v7560)
  t647 = extract<15:8>(v7560)
  t648 = extract<63:56>(v7728)
  t649 = extract<55:48>(v7728)
  t650 = extract<47:40>(v7728)
  t651 = extract<39:32>(v7728)
  t652 = extract<31:24>(v7728)
  t653 = extract<23:16>(v7728)
  t654 = extract<15:8>(v7728)
  t655 = extract<63:56>(v7863)
  t656 = extract<55:48>(v7863)
  t657 = extract<47:40>(v7863)
  t658 = extract<39:32>(v7863)
  t659 = extract<31:24>(v7863)
  t660 = extract<23:16>(v7863)
  t661 = extract<15:8>(v7863)
  t662 = ((~(v5210) | ((v7935 == 1) ? 0x1 : 0x0)) & 0xb4)
  t663 = zext<?>(v8064)
  t664 = (v8065 & 0x1)
  t665 = extract<63:56>(v8106)
  t666 = extract<55:48>(v8106)
  t667 = extract<47:40>(v8106)
  t668 = extract<39:32>(v8106)
  t669 = extract<31:24>(v8106)
  t670 = extract<23:16>(v8106)
  t671 = extract<15:8>(v8106)
  t672 = extract<63:56>(v8285)
  t673 = extract<55:48>(v8285)
  t674 = extract<47:40>(v8285)
  t675 = extract<39:32>(v8285)
  t676 = extract<31:24>(v8285)
  t677 = extract<23:16>(v8285)
  t678 = extract<15:8>(v8285)
  t679 = extract<63:56>(v8364)
  t680 = extract<55:48>(v8364)
  t681 = extract<47:40>(v8364)
  t682 = extract<39:32>(v8364)
  t683 = extract<31:24>(v8364)
  t684 = extract<23:16>(v8364)
  t685 = extract<15:8>(v8364)
  t686 = extract<63:56>(v8654)
  t687 = extract<55:48>(v8654)
  t688 = extract<47:40>(v8654)
  t689 = extract<39:32>(v8654)
  t690 = extract<31:24>(v8654)
  t691 = extract<23:16>(v8654)
  t692 = extract<15:8>(v8654)
  t693 = extract<63:56>(v8662)
  t694 = extract<55:48>(v8662)
  t695 = extract<47:40>(v8662)
  t696 = extract<39:32>(v8662)
  t697 = extract<31:24>(v8662)
  t698 = extract<23:16>(v8662)
  t699 = extract<15:8>(v8662)
  t700 = extract<63:56>(v8694)
  t701 = extract<55:48>(v8694)
  t702 = extract<47:40>(v8694)
  t703 = extract<39:32>(v8694)
  t704 = extract<31:24>(v8694)
  t705 = extract<23:16>(v8694)
  t706 = extract<15:8>(v8694)
  t707 = extract<63:56>(v8692)
  t708 = extract<55:48>(v8692)
  t709 = extract<47:40>(v8692)
  t710 = extract<39:32>(v8692)
  t711 = extract<31:24>(v8692)
  t712 = extract<23:16>(v8692)
  t713 = extract<15:8>(v8692)
  t714 = extract<7:0>(v8840)
  t715 = (0x2 * extract<7:0>(v8840))
  t716 = (0x3 * extract<7:0>(v8840))
  t717 = (0x4 * extract<7:0>(v8840))
  t718 = (0x5 * extract<7:0>(v8840))
  t719 = (0x6 * extract<7:0>(v8840))
  t720 = (0x7 * extract<7:0>(v8840))
  t721 = (0x8 * extract<7:0>(v8840))
  t722 = (0x9 * extract<7:0>(v8840))
  t723 = (0xa * extract<7:0>(v8840))
  t724 = (0xb * extract<7:0>(v8840))
  t725 = (0xc * extract<7:0>(v8840))
  t726 = (0xd * extract<7:0>(v8840))
  t727 = (0xe * extract<7:0>(v8840))
  t728 = (0xf * extract<7:0>(v8840))
  t729 = (0x10 * extract<7:0>(v8840))
  t730 = (0x11 * extract<7:0>(v8840))
  t731 = (0x12 * extract<7:0>(v8840))
  t732 = (0x13 * extract<7:0>(v8840))
  t733 = (0x14 * extract<7:0>(v8840))
  t734 = (0x15 * extract<7:0>(v8840))
  t735 = (0x16 * extract<7:0>(v8840))
  t736 = (0x17 * extract<7:0>(v8840))
  t737 = (0x18 * extract<7:0>(v8840))
  t738 = (0x19 * extract<7:0>(v8840))
  t739 = (0x1a * extract<7:0>(v8840))
  t740 = (0x1b * extract<7:0>(v8840))
  t741 = (0x1c * extract<7:0>(v8840))
  t742 = (0x1d * extract<7:0>(v8840))
  t743 = (0x1e * extract<7:0>(v8840))
  t744 = (0x1f * extract<7:0>(v8840))
  t745 = (0x20 * extract<7:0>(v8840))
  t746 = (0x21 * extract<7:0>(v8840))
  t747 = (0x22 * extract<7:0>(v8840))
  t748 = (0x23 * extract<7:0>(v8840))
  t749 = (0x24 * extract<7:0>(v8840))
  t750 = (0x25 * extract<7:0>(v8840))
  t751 = (0x26 * extract<7:0>(v8840))
  t752 = (0x27 * extract<7:0>(v8840))
  t753 = (0x28 * extract<7:0>(v8840))
  t754 = (0x29 * extract<7:0>(v8840))
  t755 = (0x2a * extract<7:0>(v8840))
  t756 = (0x2b * extract<7:0>(v8840))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14293b770: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f3882a: mov rbp, rsp
    rbp = v2770;

    // 0x141f38834: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141f3883c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141f38864: mov r11, rsi
    r11 = v2822;

    // 0x141f38888: mov rax, rdi
    rax = v2856;

    // 0x141f3888b: mov r13, rdi
    r13 = v2856;

    // 0x141f38891: mov rdi, rdx
    rdi = v2792;

    // 0x141f38894: mov rdx, rax
    rdx = v2862;

    // 0x141f388a7: imul r9, rsi
    r9 = v2884;

    // 0x141f388ab: mov r15, rsi
    r15 = v2854;

    // 0x141f388e1: imul rcx, rsi
    rcx = v2944;

    // 0x141f388e5: mov rbx, rsi
    rbx = v2915;

    // 0x141f388fb: mov r8, rsi
    r8 = v2975;

    // 0x141f38922: mov r10, r8
    r10 = v2977;

    // 0x141f3892b: add r9, rsi
    r9 = v3028;

    // 0x141f3894b: imul r8, r15
    r8 = v3063;

    // 0x141f38973: mov rsi, rbx
    rsi = v2956;

    // 0x141f38976: imul rcx, rbx
    rcx = v3113;

    // 0x141f3899a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141f389b3: add r8, rdx
    r8 = v3187;

    // 0x141f389c3: mov rdx, r13
    rdx = v2860;

    // 0x141f389d9: imul rbx, r15
    rbx = v3232;

    // 0x141f389fd: imul rdx, rsi
    rdx = v3271;

    // 0x141f38a01: mov r15, rsi
    r15 = v3121;

    // 0x141f38a32: add rbx, rsi
    rbx = v3343;

    // 0x141f38a63: imul rdx, r15
    rdx = v3398;

    // 0x141f38aa2: add r13, rsi
    r13 = v3474;

    // 0x141f38aa5: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x141f38ab8: mov rax, r14
    rax = v3494;

    // 0x141f38abb: and rax, rsi
    rax = t1;

    // 0x141f38abe: lea rcx, [r14 + 6]
    rcx = t2;

    // 0x141f38ac2: and rcx, rsi
    rcx = t3;

    // 0x141f38ac5: shr r14, 0x23
    r14 = t4;

    // 0x141f38acc: adc r14d, 0
    r14 = t5;

    // 0x141f38ad0: shl r14, 0x23
    r14 = t6;

    // 0x141f38ad4: or r14, rcx
    r14 = t7;

    // 0x141f38ad7: mov rax, r11
    rax = v2824;

    // 0x141f38ada: or rax, r15
    rax = v3283;

    // 0x141f38add: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141f38aec: mov rsi, rcx
    rsi = v3574;

    // 0x141f38aef: mov rdi, rcx
    rdi = v3574;

    // 0x141f38af2: xor rsi, rdx
    rsi = t8;

    // 0x141f38af5: imul rsi, rdx
    rsi = t9;

    // 0x141f38af9: mov rcx, rsi
    rcx = v3589;

    // 0x141f38afc: shr rcx, 0x3c
    rcx = t10;

    // 0x141f38b00: mov r15, r12
    r15 = v2673;

    // 0x141f38b03: mov r12, rsi
    r12 = v3589;

    // 0x141f38b06: shr r12, 0x20
    r12 = t11;

    // 0x141f38b0a: shr r12, cl
    r12 = t12;

    // 0x141f38b14: sub rcx, r14
    rcx = t13;

    // 0x141f38b17: imul rcx, rax
    rcx = v3622;

    // 0x141f38b1f: xor r12, rsi
    r12 = t14;

    // 0x141f38b22: imul r12, rdx
    r12 = t15;

    // 0x141f38b30: mov rsi, rdi
    rsi = v3580;

    // 0x141f38b33: mov rax, rdi
    rax = v3580;

    // 0x141f38b36: xor rsi, rdx
    rsi = t16;

    // 0x141f38b39: imul rsi, rdx
    rsi = t17;

    // 0x141f38b3d: mov rcx, rsi
    rcx = v3669;

    // 0x141f38b40: shr rcx, 0x3c
    rcx = t18;

    // 0x141f38b44: mov rdi, rsi
    rdi = v3669;

    // 0x141f38b47: shr rdi, 0x20
    rdi = t19;

    // 0x141f38b4b: shr rdi, cl
    rdi = t20;

    // 0x141f38b4e: xor rdi, rsi
    rdi = t21;

    // 0x141f38b51: imul rdi, rdx
    rdi = t22;

    // 0x141f38b55: xor r12, rdi
    r12 = t23;

    // 0x141f38b62: mov rdx, rax
    rdx = v3660;

    // 0x141f38b65: mov rsi, rax
    rsi = v3660;

    // 0x141f38b68: xor rdx, r11
    rdx = t24;

    // 0x141f38b6b: imul rdx, r11
    rdx = t25;

    // 0x141f38b6f: mov rcx, rdx
    rcx = v3729;

    // 0x141f38b72: shr rcx, 0x3c
    rcx = t26;

    // 0x141f38b76: mov rax, rdx
    rax = v3729;

    // 0x141f38b79: shr rax, 0x20
    rax = t27;

    // 0x141f38b7d: shr rax, cl
    rax = t28;

    // 0x141f38b8a: add r10, r12
    r10 = t29;

    // 0x141f38b8d: xor rax, rdx
    rax = t30;

    // 0x141f38b90: imul rax, r11
    rax = t31;

    // 0x141f38b94: xor rax, rdi
    rax = t32;

    // 0x141f38ba1: mov r11, rsi
    r11 = v3720;

    // 0x141f38ba8: xor r11, rdx
    r11 = t33;

    // 0x141f38bab: imul r11, rdx
    r11 = t34;

    // 0x141f38baf: mov rcx, r11
    rcx = v3808;

    // 0x141f38bb2: shr rcx, 0x3c
    rcx = t35;

    // 0x141f38bb6: mov r12, r11
    r12 = v3808;

    // 0x141f38bb9: shr r12, 0x20
    r12 = t36;

    // 0x141f38bbd: shr r12, cl
    r12 = t37;

    // 0x141f38bca: xor rcx, rax
    rcx = t38;

    // 0x141f38bcd: xor r12, r11
    r12 = t39;

    // 0x141f38bd0: imul r12, rdx
    r12 = t40;

    // 0x141f38bd4: xor r12, rdi
    r12 = t41;

    // 0x141f38be1: xor rax, r12
    rax = t42;

    // 0x141f38be7: or rax, rcx
    rax = t43;

    // 0x141f38bf1: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x141f38bf8: mov rax, qword ptr [r15 + 0x30]
    rax = v2050;

    // 0x141f38c00: mov r11, qword ptr [r15 + 0xe8]
    r11 = v2051;

    // 0x141f38c07: mov rax, qword ptr [r15 + 0xf0]
    rax = v2406;

    // 0x141f38c15: mov rax, qword ptr [r15 + 0x100]
    rax = v2055;

    // 0x141f38c23: mov rax, qword ptr [r15 + 0x120]
    rax = v2057;

    // 0x141f38c3f: mov rax, qword ptr [r15 + 0x150]
    rax = v2403;

    // 0x141f38c4d: mov rax, qword ptr [r15 + 0x170]
    rax = v2049;

    // 0x141f38c85: sete r12b
    r12 = t44;

    // 0x141f38c93: xor rsi, rax
    rsi = t45;

    // 0x141f38c96: imul rsi, rax
    rsi = t46;

    // 0x141f38c9a: mov rcx, rsi
    rcx = v4045;

    // 0x141f38c9d: shr rcx, 0x3c
    rcx = t47;

    // 0x141f38ca1: mov r8, rsi
    r8 = v4045;

    // 0x141f38ca4: shr r8, 0x20
    r8 = t48;

    // 0x141f38ca8: shr r8, cl
    r8 = t49;

    // 0x141f38cb9: xor r8, rsi
    r8 = t50;

    // 0x141f38cbc: imul r8, rax
    r8 = t51;

    // 0x141f38cc0: xor r8, rdi
    r8 = t52;

    // 0x141f38cd0: mov rax, qword ptr [rbp - 0x10]
    rax = v3630;

    // 0x141f38ce5: sete al
    rax = t53;

    // 0x141f38ce8: and eax, r12d
    rax = t54;

    // 0x141f38cef: imul r10, rax
    r10 = t55;

    // 0x141f38cf3: mov r14, qword ptr [rbp - 0x28]
    r14 = v2896;

    // 0x141f38cfa: mov r12, qword ptr [rbp - 0x68]
    r12 = v2794;

    // 0x141f38d0b: sub r15, r10
    r15 = t56;

    // 0x141f38d18: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3494;

    // 0x141f38d1c: mov r9, rsi
    r9 = v4182;

    // 0x141f38d1f: xor r9, r8
    r9 = t57;

    // 0x141f38d22: imul r9, r8
    r9 = t58;

    // 0x141f38d26: mov rcx, r9
    rcx = v4193;

    // 0x141f38d29: shr rcx, 0x3c
    rcx = t59;

    // 0x141f38d2d: mov rax, r9
    rax = v4193;

    // 0x141f38d30: shr rax, 0x20
    rax = t60;

    // 0x141f38d34: shr rax, cl
    rax = t61;

    // 0x141f38d3e: imul r15, rcx
    r15 = v4172;

    // 0x141f38d42: add r15, r10
    r15 = t62;

    // 0x141f38d45: xor rax, r9
    rax = t63;

    // 0x141f38d48: imul rax, r8
    rax = t64;

    // 0x141f38d56: mov r8, rsi
    r8 = v4182;

    // 0x141f38d59: mov r10, rsi
    r10 = v4182;

    // 0x141f38d5c: xor r8, rdx
    r8 = t65;

    // 0x141f38d5f: imul r8, rdx
    r8 = t66;

    // 0x141f38d63: mov rcx, r8
    rcx = v4271;

    // 0x141f38d66: shr rcx, 0x3c
    rcx = t67;

    // 0x141f38d6a: mov rsi, r8
    rsi = v4271;

    // 0x141f38d6d: shr rsi, 0x20
    rsi = t68;

    // 0x141f38d71: shr rsi, cl
    rsi = t69;

    // 0x141f38d74: xor rsi, r8
    rsi = t70;

    // 0x141f38d77: imul rsi, rdx
    rsi = t71;

    // 0x141f38d7b: xor rsi, rax
    rsi = t72;

    // 0x141f38d88: mov r9, r10
    r9 = v4262;

    // 0x141f38d8b: mov rbx, r10
    rbx = v4262;

    // 0x141f38d8e: xor r9, r8
    r9 = t73;

    // 0x141f38d91: imul r9, r8
    r9 = t74;

    // 0x141f38d95: mov rcx, r9
    rcx = v4331;

    // 0x141f38d98: shr rcx, 0x3c
    rcx = t75;

    // 0x141f38d9c: mov rdx, r9
    rdx = v4331;

    // 0x141f38d9f: shr rdx, 0x20
    rdx = t76;

    // 0x141f38da3: shr rdx, cl
    rdx = t77;

    // 0x141f38db0: xor rcx, rsi
    rcx = t78;

    // 0x141f38db3: mov r10, rcx
    r10 = v4362;

    // 0x141f38dbd: xor rdx, r9
    rdx = t79;

    // 0x141f38dc0: imul rdx, r8
    rdx = t80;

    // 0x141f38dc4: xor rdx, rax
    rdx = t81;

    // 0x141f38dd1: mov r8, rbx
    r8 = v4322;

    // 0x141f38dd4: xor r8, rsi
    r8 = t82;

    // 0x141f38dd7: imul r8, rsi
    r8 = t83;

    // 0x141f38ddb: mov rcx, r8
    rcx = v4411;

    // 0x141f38dde: shr rcx, 0x3c
    rcx = t84;

    // 0x141f38de2: mov r9, r8
    r9 = v4411;

    // 0x141f38de5: shr r9, 0x20
    r9 = t85;

    // 0x141f38de9: shr r9, cl
    r9 = t86;

    // 0x141f38df6: xor rcx, rdx
    rcx = t87;

    // 0x141f38e00: xor r9, r8
    r9 = t88;

    // 0x141f38e03: imul r9, rsi
    r9 = t89;

    // 0x141f38e07: xor r9, rax
    r9 = t90;

    // 0x141f38e14: xor rdx, r9
    rdx = t91;

    // 0x141f38e28: sub rax, r15
    rax = t92;

    // 0x141f38e2f: mov rax, rcx
    rax = v4442;

    // 0x141f38e32: or rax, r10
    rax = t93;

    // 0x141f38e35: or rax, rdx
    rax = t94;

    // 0x141f38e38: setne bl
    rbx = t95;

    // 0x141f38e3b: and bl, r14b
    rbx = t96;

    // 0x141f38e5f: imul rdx, r11
    rdx = t97;

    // 0x141f38e63: mov rax, rdx
    rax = v4574;

    // 0x141f38e66: shr rax, 0x23
    rax = t98;

    // 0x141f38e6a: lea rcx, [rdi + rdx]
    rcx = v4574;

    // 0x141f38e78: and rdx, rsi
    rdx = t99;

    // 0x141f38e7b: and rcx, rsi
    rcx = t100;

    // 0x141f38e81: adc eax, 0
    rax = t101;

    // 0x141f38e88: mov edx, eax
    rdx = t101;

    // 0x141f38e8a: sbb edx, -1
    rdx = t102;

    // 0x141f38e9a: mov rdi, r12
    rdi = v4161;

    // 0x141f38ea7: add r10, r11
    r10 = t103;

    // 0x141f38eaa: add r10, r8
    r10 = t104;

    // 0x141f38ead: shl rax, 0x23
    rax = t105;

    // 0x141f38eb1: or rax, rcx
    rax = t106;

    // 0x141f38eb4: dec edx
    rdx = t107;

    // 0x141f38eb6: shr edx, 0x1c
    rdx = t108;

    // 0x141f38eb9: and edx, 1
    rdx = t109;

    // 0x141f38ebc: shr r10, 0x3f
    r10 = t110;

    // 0x141f38ec0: mov esi, r10d
    rsi = t111;

    // 0x141f38ec3: and sil, dl
    rsi = t112;

    // 0x141f38ed0: mov r9, rax
    r9 = v4677;

    // 0x141f38ed3: xor r9, r8
    r9 = t113;

    // 0x141f38ed6: imul r9, r8
    r9 = t114;

    // 0x141f38eda: mov rcx, r9
    rcx = v4736;

    // 0x141f38edd: shr rcx, 0x3c
    rcx = t115;

    // 0x141f38ee1: mov r12, r9
    r12 = v4736;

    // 0x141f38ee4: shr r12, 0x20
    r12 = t116;

    // 0x141f38ee8: shr r12, cl
    r12 = t117;

    // 0x141f38eeb: xor sil, dl
    rsi = t118;

    // 0x141f38eee: xor r12, r9
    r12 = t119;

    // 0x141f38ef1: imul r12, r8
    r12 = t120;

    // 0x141f38eff: mov r9, rax
    r9 = v4677;

    // 0x141f38f02: xor r9, r8
    r9 = t121;

    // 0x141f38f05: imul r9, r8
    r9 = t122;

    // 0x141f38f09: mov rcx, r9
    rcx = v4794;

    // 0x141f38f0c: shr rcx, 0x3c
    rcx = t123;

    // 0x141f38f10: mov rdx, r9
    rdx = v4794;

    // 0x141f38f13: shr rdx, 0x20
    rdx = t124;

    // 0x141f38f17: shr rdx, cl
    rdx = t125;

    // 0x141f38f1a: xor rdx, r9
    rdx = t126;

    // 0x141f38f1d: imul rdx, r8
    rdx = t127;

    // 0x141f38f21: xor r12, rdx
    r12 = t128;

    // 0x141f38f2e: xor r14, r12
    r14 = t129;

    // 0x141f38f3b: mov r9, rax
    r9 = v4677;

    // 0x141f38f3e: xor r9, r8
    r9 = t130;

    // 0x141f38f41: imul r9, r8
    r9 = t131;

    // 0x141f38f45: mov rcx, r9
    rcx = v4861;

    // 0x141f38f48: shr rcx, 0x3c
    rcx = t132;

    // 0x141f38f4c: mov r12, r9
    r12 = v4861;

    // 0x141f38f4f: shr r12, 0x20
    r12 = t133;

    // 0x141f38f53: shr r12, cl
    r12 = t134;

    // 0x141f38f56: xor r12, r9
    r12 = t135;

    // 0x141f38f59: imul r12, r8
    r12 = t136;

    // 0x141f38f5d: xor r12, rdx
    r12 = t137;

    // 0x141f38f6a: xor r9, r12
    r9 = t138;

    // 0x141f38f77: xor rax, r8
    rax = t139;

    // 0x141f38f7a: imul rax, r8
    rax = t140;

    // 0x141f38f7e: mov rcx, rax
    rcx = v4926;

    // 0x141f38f81: shr rcx, 0x3c
    rcx = t141;

    // 0x141f38f85: mov r12, rax
    r12 = v4926;

    // 0x141f38f88: shr r12, 0x20
    r12 = t142;

    // 0x141f38f8c: shr r12, cl
    r12 = t143;

    // 0x141f38f8f: or r9, r14
    r9 = t144;

    // 0x141f38f92: xor r12, rax
    r12 = t145;

    // 0x141f38f95: imul r12, r8
    r12 = t146;

    // 0x141f38f99: xor r12, rdx
    r12 = t147;

    // 0x141f38fa6: xor rax, r12
    rax = t148;

    // 0x141f38fa9: or rax, r9
    rax = t149;

    // 0x141f38fac: setne dl
    rdx = t150;

    // 0x141f38fb9: mov rax, qword ptr [rbp - 0x90]
    rax = v4006;

    // 0x141f38fc0: mov r14, rax
    r14 = v5000;

    // 0x141f38fc3: xor r14, r9
    r14 = v4998;

    // 0x141f38fca: mov rcx, r14
    rcx = v5011;

    // 0x141f38fd1: mov r12, r14
    r12 = v5011;

    // 0x141f38fe5: mov r13, rax
    r13 = v5000;

    // 0x141f38fe8: mov r11, rax
    r11 = v5000;

    // 0x141f38feb: xor r13, r8
    r13 = v5040;

    // 0x141f38ff2: mov rcx, r13
    rcx = v5053;

    // 0x141f38ff9: mov rax, r13
    rax = v5053;

    // 0x141f3902b: mov r9, r11
    r9 = v5044;

    // 0x141f3902e: xor r9, r8
    r9 = v5120;

    // 0x141f39035: mov rcx, r9
    rcx = v5131;

    // 0x141f3903c: mov r12, r9
    r12 = v5131;

    // 0x141f3905d: not sil
    rsi = t151;

    // 0x141f39060: and dl, sil
    rdx = t152;

    // 0x141f39063: and r10b, dl
    r10 = t153;

    // 0x141f39066: xor r10b, dl
    r10 = t154;

    // 0x141f39069: movzx esi, r10b
    rsi = t155;

    // 0x141f39070: movzx edx, bl
    rdx = t156;

    // 0x141f39073: and edx, esi
    rdx = t157;

    // 0x141f39079: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4500;

    // 0x141f3907d: imul rsi, rdx
    rsi = t158;

    // 0x141f39081: mov rdx, rdi
    rdx = v4650;

    // 0x141f3908f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3283;

    // 0x141f39096: lea rdx, [r15 + rsi]
    rdx = t159;

    // 0x141f3909a: mov r12, rsi
    r12 = v5246;

    // 0x141f390ab: sub rbx, rdx
    rbx = t160;

    // 0x141f390ae: neg rdx
    rdx = t161;

    // 0x141f390b9: imul rbx, rsi
    rbx = v5293;

    // 0x141f390ce: mov r9, r11
    r9 = v5044;

    // 0x141f390d1: xor r9, r8
    r9 = v5335;

    // 0x141f390d8: mov rcx, r9
    rcx = v5346;

    // 0x141f390df: mov r10, r9
    r10 = v5346;

    // 0x141f39109: mov rdi, rsi
    rdi = v5417;

    // 0x141f39116: mov r9, r11
    r9 = v5044;

    // 0x141f39119: xor r9, r8
    r9 = v5421;

    // 0x141f39120: mov rcx, r9
    rcx = v5432;

    // 0x141f39127: mov rsi, r9
    rsi = v5432;

    // 0x141f39137: mov r10, rdi
    r10 = v5463;

    // 0x141f3914f: mov rcx, rsi
    rcx = v5494;

    // 0x141f39152: sub rcx, r15
    rcx = t162;

    // 0x141f39155: sub rcx, r12
    rcx = t163;

    // 0x141f39158: sub rcx, rbx
    rcx = t164;

    // 0x141f39165: add rdi, rcx
    rdi = t165;

    // 0x141f3916c: lea rax, [rbx + rdi]
    rax = v5322;

    // 0x141f39174: sub rdx, rax
    rdx = t166;

    // 0x141f39181: add r14, rdx
    r14 = t167;

    // 0x141f3918e: mov r10, r11
    r10 = v5044;

    // 0x141f39191: mov r8, r11
    r8 = v5044;

    // 0x141f39194: xor r8, r13
    r8 = v5583;

    // 0x141f3919b: mov rcx, r8
    rcx = v5596;

    // 0x141f391a2: mov r12, r8
    r12 = v5596;

    // 0x141f391b6: mov rdx, r11
    rdx = v5044;

    // 0x141f391b9: xor rdx, rsi
    rdx = v5625;

    // 0x141f391c0: mov rcx, rdx
    rcx = v5636;

    // 0x141f391c7: mov rax, rdx
    rax = v5636;

    // 0x141f391f9: mov rsi, r11
    rsi = v5044;

    // 0x141f391fc: xor rsi, rdx
    rsi = v5703;

    // 0x141f39203: mov rcx, rsi
    rcx = v5714;

    // 0x141f3920a: mov r8, rsi
    r8 = v5714;

    // 0x141f3922b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3018;

    // 0x141f39231: mov r9, qword ptr [rbp - 0x68]
    r9 = v2794;

    // 0x141f39256: mov r8, r11
    r8 = v5044;

    // 0x141f39259: xor r8, rsi
    r8 = v5816;

    // 0x141f39260: mov rcx, r8
    rcx = v5827;

    // 0x141f39267: mov r12, r8
    r12 = v5827;

    // 0x141f39296: mov r11, rsi
    r11 = v5890;

    // 0x141f392a3: mov rsi, r10
    rsi = v5585;

    // 0x141f392a6: xor rsi, rdx
    rsi = v5899;

    // 0x141f392ad: mov rcx, rsi
    rcx = v5910;

    // 0x141f392b4: mov r8, rsi
    r8 = v5910;

    // 0x141f392c8: sub r8, r15
    r8 = t168;

    // 0x141f392cb: mov rax, qword ptr [rbp - 0x18]
    rax = v5246;

    // 0x141f392cf: sub r8, rax
    r8 = t169;

    // 0x141f392d2: sub r8, rbx
    r8 = t170;

    // 0x141f392d5: sub r8, rdi
    r8 = v5975;

    // 0x141f392d8: sub r8, r14
    r8 = v5983;

    // 0x141f392e5: add rdx, r8
    rdx = t171;

    // 0x141f392e8: add r15, qword ptr [rbp - 0x80]
    r15 = t172;

    // 0x141f392ec: add r15, rax
    r15 = t173;

    // 0x141f392ef: add r15, qword ptr [rbp - 0x48]
    r15 = t174;

    // 0x141f392f3: add r15, r14
    r15 = v6025;

    // 0x141f39300: add rax, r15
    rax = t175;

    // 0x141f39303: mov rsi, rax
    rsi = v6043;

    // 0x141f3930f: mov rax, r10
    rax = v5585;

    // 0x141f39319: add rsi, rdx
    rsi = v6051;

    // 0x141f3932a: mov r15, qword ptr [rbp - 0x38]
    r15 = v3494;

    // 0x141f3932e: imul rdx, r15
    rdx = t176;

    // 0x141f39332: sub r15, rax
    r15 = v6104;

    // 0x141f39335: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4222;

    // 0x141f39339: or rsi, qword ptr [rbp - 0x10]
    rsi = t177;

    // 0x141f3933d: mov rcx, r15
    rcx = v6110;

    // 0x141f39340: imul rcx, rsi
    rcx = t178;

    // 0x141f39344: mov r13, rsi
    r13 = v6120;

    // 0x141f39347: add rax, rcx
    rax = v6129;

    // 0x141f3934a: sub rdx, rax
    rdx = t179;

    // 0x141f3934d: mov r8, qword ptr [rbp - 0x78]
    r8 = v5226;

    // 0x141f39351: imul rdx, r8
    rdx = t180;

    // 0x141f39355: add rcx, rdx
    rcx = t181;

    // 0x141f39358: sub r15, rcx
    r15 = t182;

    // 0x141f39364: mov rsi, r10
    rsi = v5585;

    // 0x141f3936a: sub rsi, rax
    rsi = t183;

    // 0x141f39370: mov r12, r9
    r12 = v5774;

    // 0x141f39379: mov rdi, r10
    rdi = v5585;

    // 0x141f3937f: sub rdi, rax
    rdi = t183;

    // 0x141f39382: add rax, rdx
    rax = t184;

    // 0x141f39385: sub rsi, rdx
    rsi = t185;

    // 0x141f39388: sub rdi, rdx
    rdi = t186;

    // 0x141f3938b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5309;

    // 0x141f3938f: imul rsi, rbx
    rsi = v6251;

    // 0x141f39393: add rax, rsi
    rax = t187;

    // 0x141f39396: sub r15, rsi
    r15 = t188;

    // 0x141f39399: sub rdi, rsi
    rdi = t189;

    // 0x141f3939c: mov rcx, r15
    rcx = v6281;

    // 0x141f3939f: mov r9, qword ptr [rbp - 0x20]
    r9 = v5463;

    // 0x141f393a7: add rax, rcx
    rax = v6273;

    // 0x141f393aa: sub rdi, rcx
    rdi = v6289;

    // 0x141f393ad: sub r15, rcx
    r15 = v6281;

    // 0x141f393b0: mov r14, qword ptr [rbp - 0x60]
    r14 = v5783;

    // 0x141f393b8: add rax, rdi
    rax = v6305;

    // 0x141f393bb: sub r15, rdi
    r15 = v6321;

    // 0x141f393c2: add r15, rax
    r15 = v6335;

    // 0x141f393e0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3911;

    // 0x141f393e4: imul rax, rcx
    rax = t190;

    // 0x141f393e8: sub rcx, rdx
    rcx = t191;

    // 0x141f393f5: lea rsi, [rcx + rdi]
    rsi = t192;

    // 0x141f393f9: imul rsi, r13
    rsi = t193;

    // 0x141f393fd: mov r15, r13
    r15 = v6133;

    // 0x141f39404: add rdx, rsi
    rdx = t194;

    // 0x141f39407: sub rax, rdx
    rax = t195;

    // 0x141f3940a: add rax, rdi
    rax = t196;

    // 0x141f3940d: imul rax, r8
    rax = t197;

    // 0x141f39411: mov r12, r8
    r12 = v6151;

    // 0x141f39414: add rsi, rax
    rsi = t198;

    // 0x141f39417: sub rcx, rsi
    rcx = t199;

    // 0x141f3941a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3978;

    // 0x141f39421: sub rsi, rdx
    rsi = t200;

    // 0x141f39424: sub rsi, rax
    rsi = t201;

    // 0x141f39427: add rsi, rdi
    rsi = t202;

    // 0x141f3942a: mov r8, rsi
    r8 = v6484;

    // 0x141f3942d: imul r8, rbx
    r8 = v6492;

    // 0x141f39431: mov r13, rbx
    r13 = v6267;

    // 0x141f39434: sub rcx, r8
    rcx = t203;

    // 0x141f39437: add rcx, rdi
    rcx = t204;

    // 0x141f3943a: add rax, rdx
    rax = t205;

    // 0x141f3943d: sub rsi, r8
    rsi = t206;

    // 0x141f39440: add rax, r8
    rax = t207;

    // 0x141f39443: mov rdx, rcx
    rdx = v6508;

    // 0x141f39446: mov r8, r9
    r8 = v6299;

    // 0x141f3944d: sub rsi, rdx
    rsi = v6524;

    // 0x141f39450: sub rcx, rdx
    rcx = v6508;

    // 0x141f39453: add rax, rdx
    rax = v6532;

    // 0x141f39456: mov r9, r14
    r9 = v6329;

    // 0x141f3945d: sub rcx, rsi
    rcx = v6556;

    // 0x141f39460: add rax, rsi
    rax = v6564;

    // 0x141f3946d: add rdx, rax
    rdx = t208;

    // 0x141f39478: add rdx, rcx
    rdx = v6596;

    // 0x141f39484: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3720;

    // 0x141f39488: mov edx, ecx
    rdx = t209;

    // 0x141f3948a: and edx, ebx
    rdx = t210;

    // 0x141f3948c: lea eax, [rcx + 0x18]
    rax = t211;

    // 0x141f3948f: and eax, ebx
    rax = t212;

    // 0x141f39491: mov rsi, rcx
    rsi = v6640;

    // 0x141f39494: shr rsi, 0x1e
    rsi = t213;

    // 0x141f39498: mov edi, esi
    rdi = t214;

    // 0x141f3949a: and edi, ebx
    rdi = t215;

    // 0x141f3949e: adc esi, 0
    rsi = t216;

    // 0x141f394a1: mov edx, esi
    rdx = t216;

    // 0x141f394a3: shl rsi, 0x1e
    rsi = t217;

    // 0x141f394a7: or rax, rsi
    rax = t218;

    // 0x141f394aa: and edx, ebx
    rdx = t219;

    // 0x141f394ac: mov rsi, rcx
    rsi = v6640;

    // 0x141f394af: shr rsi, 0x3c
    rsi = t220;

    // 0x141f394b5: adc sil, 0
    rsi = t221;

    // 0x141f394b9: movzx esi, sil
    rsi = t222;

    // 0x141f394bd: shl rsi, 0x3c
    rsi = t223;

    // 0x141f394cb: and rax, r14
    rax = t224;

    // 0x141f394ce: or rax, rsi
    rax = t225;

    // 0x141f394d1: sub rcx, rax
    rcx = t226;

    // 0x141f394d4: mov rdx, r11
    rdx = v5897;

    // 0x141f394d7: or rdx, r9
    rdx = v6572;

    // 0x141f394e1: or r15, r13
    r15 = t227;

    // 0x141f394e4: or r15, r8
    r15 = v6805;

    // 0x141f394e7: or r15, rdx
    r15 = v6812;

    // 0x141f394ea: mov rdi, r12
    rdi = v6448;

    // 0x141f394ed: or r15, r12
    r15 = t228;

    // 0x141f394f0: imul r15, rcx
    r15 = t229;

    // 0x141f394f4: add r15, rax
    r15 = t230;

    // 0x141f394fb: mov rsi, r10
    rsi = v5585;

    // 0x141f39525: or r11, r8
    r11 = v6896;

    // 0x141f39539: mov r9, r10
    r9 = v5585;

    // 0x141f39579: or r11, rax
    r11 = v7063;

    // 0x141f3957c: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3924;

    // 0x141f39583: mov r12, r10
    r12 = v7077;

    // 0x141f39586: sub r12, r11
    r12 = v7079;

    // 0x141f39589: mov r13, r12
    r13 = v7081;

    // 0x141f3958c: imul r13, qword ptr [rbp - 0x10]
    r13 = t231;

    // 0x141f39591: add r11, r13
    r11 = v7091;

    // 0x141f3959e: mov rsi, r10
    rsi = v7077;

    // 0x141f395a1: imul rsi, rax
    rsi = t232;

    // 0x141f395a5: sub rsi, r11
    rsi = t233;

    // 0x141f395a8: add rsi, rax
    rsi = t234;

    // 0x141f395ab: imul rsi, qword ptr [rbp - 0x40]
    rsi = v7119;

    // 0x141f395ba: imul r10, rax
    r10 = t235;

    // 0x141f395be: sub r10, r11
    r10 = t236;

    // 0x141f395c1: sub r10, rsi
    r10 = t237;

    // 0x141f395c4: add r10, rax
    r10 = t238;

    // 0x141f395c7: mov rax, r9
    rax = v6946;

    // 0x141f395ca: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3939;

    // 0x141f395d1: or rax, rcx
    rax = v7163;

    // 0x141f395d4: lea rdx, [r9 + rcx]
    rdx = v7163;

    // 0x141f395d8: mov r8, rdx
    r8 = v7172;

    // 0x141f395de: imul r10, rdi
    r10 = t239;

    // 0x141f395e2: lea rdi, [r11 + rsi]
    rdi = t240;

    // 0x141f395e6: add rdi, r10
    rdi = t241;

    // 0x141f395f3: mov rbx, r9
    rbx = v6946;

    // 0x141f395f9: and r8, r14
    r8 = t242;

    // 0x141f395fc: mov r15, r9
    r15 = v6946;

    // 0x141f39603: shr rcx, 0x29
    rcx = t243;

    // 0x141f3960a: or eax, ecx
    rax = t244;

    // 0x141f3960f: adc r15d, ecx
    r15 = t245;

    // 0x141f39618: sbb r15d, eax
    r15 = t246;

    // 0x141f3961b: shl r15, 0x29
    r15 = t247;

    // 0x141f3961f: sub rdx, r11
    rdx = t248;

    // 0x141f39622: add rdx, r15
    rdx = t249;

    // 0x141f39625: add r13, rsi
    r13 = t250;

    // 0x141f39628: sub r12, r13
    r12 = t251;

    // 0x141f3962b: sub rdx, rsi
    rdx = t252;

    // 0x141f3962e: sub rdx, r10
    rdx = t253;

    // 0x141f39631: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7330;

    // 0x141f39636: add rdi, rdx
    rdi = t254;

    // 0x141f39639: sub r12, r10
    r12 = t255;

    // 0x141f3963c: sub r12, rdx
    r12 = t256;

    // 0x141f3963f: mov r13, r12
    r13 = v7358;

    // 0x141f39647: add rdi, r13
    rdi = v7342;

    // 0x141f3964a: mov rax, r9
    rax = v6946;

    // 0x141f39668: and r8, r14
    r8 = v7402;

    // 0x141f39678: mov rax, r9
    rax = v6946;

    // 0x141f39687: sub rax, r11
    rax = t248;

    // 0x141f3968e: add rax, r15
    rax = v7469;

    // 0x141f39691: sub rax, rsi
    rax = t257;

    // 0x141f39694: sub rax, r10
    rax = t258;

    // 0x141f39697: sub rax, rdx
    rax = t259;

    // 0x141f3969a: sub rax, r13
    rax = v7508;

    // 0x141f3969d: sub r12, r13
    r12 = v7358;

    // 0x141f396a0: mov r9, qword ptr [rbp - 0x60]
    r9 = v5783;

    // 0x141f396a8: add rdi, rax
    rdi = v7372;

    // 0x141f396ab: sub r12, rax
    r12 = v7524;

    // 0x141f396ae: mov r11, qword ptr [rbp - 0x30]
    r11 = v5897;

    // 0x141f396b6: add r12, rdi
    r12 = v7538;

    // 0x141f396c3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2794;

    // 0x141f396ca: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3926;

    // 0x141f396d1: mov rdx, r8
    rdx = v7579;

    // 0x141f396f1: mov r14, qword ptr [rbp - 0x28]
    r14 = v5309;

    // 0x141f396f5: mov rdx, r14
    rdx = v7610;

    // 0x141f396f8: or rdx, qword ptr [rbp - 0x10]
    rdx = t260;

    // 0x141f396fc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4222;

    // 0x141f39700: or rdx, rbx
    rdx = t261;

    // 0x141f39703: mov r15, qword ptr [rbp - 0x20]
    r15 = v5463;

    // 0x141f39707: or rdx, r15
    rdx = v7623;

    // 0x141f3970a: mov r10, qword ptr [rbp - 0x78]
    r10 = v5226;

    // 0x141f3970e: or rdx, r10
    rdx = t262;

    // 0x141f39711: imul rdx, rcx
    rdx = t263;

    // 0x141f39718: sub rsi, rdx
    rsi = t264;

    // 0x141f39725: add rdi, rsi
    rdi = t265;

    // 0x141f39728: sub rcx, rdx
    rcx = t266;

    // 0x141f3972b: add rdx, rax
    rdx = t267;

    // 0x141f39732: sub rcx, rdi
    rcx = v7678;

    // 0x141f39735: add rdx, rdi
    rdx = v7686;

    // 0x141f39742: add r9, rdx
    r9 = t268;

    // 0x141f39749: add r9, rcx
    r9 = v7716;

    // 0x141f3974c: mov rdx, r10
    rdx = v7639;

    // 0x141f3974f: or rdx, rbx
    rdx = t269;

    // 0x141f39752: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3952;

    // 0x141f39759: imul rdx, rcx
    rdx = t270;

    // 0x141f39767: imul rsi, rdx
    rsi = t271;

    // 0x141f3976b: add rsi, rcx
    rsi = t272;

    // 0x141f3976e: mov rax, r8
    rax = v7579;

    // 0x141f39771: sub rax, rcx
    rax = t273;

    // 0x141f3977e: imul rcx, rdx
    rcx = t274;

    // 0x141f39782: add rax, rcx
    rax = t275;

    // 0x141f39785: imul rax, r14
    rax = v7781;

    // 0x141f39789: add rsi, rax
    rsi = t276;

    // 0x141f3978c: sub rcx, rax
    rcx = t277;

    // 0x141f3979a: mov rbx, qword ptr [rbp - 0x108]
    rbx = v2822;

    // 0x141f397a1: or r8, rbx
    r8 = v7820;

    // 0x141f397a4: or r8, r14
    r8 = v7610;

    // 0x141f397a7: or r8, r15
    r8 = v7829;

    // 0x141f397aa: mov r11, qword ptr [rbp - 0x98]
    r11 = v6787;

    // 0x141f397b1: or r8, r11
    r8 = v7836;

    // 0x141f397b4: or r11, r15
    r11 = v7630;

    // 0x141f397bb: add rcx, rsi
    rcx = v7793;

    // 0x141f397c8: mov rax, qword ptr [rbp - 0xb8]
    rax = v4117;

    // 0x141f397e1: add rdi, qword ptr [rbp - 0xe8]
    rdi = v3965;

    // 0x141f397e8: or r8, r10
    r8 = t278;

    // 0x141f397ef: add r8, rsi
    r8 = v7875;

    // 0x141f397f2: mov rax, qword ptr [rbp - 0xc0]
    rax = v4480;

    // 0x141f397f9: or rax, qword ptr [rbp - 0xc8]
    rax = t279;

    // 0x141f39800: mov rsi, rbx
    rsi = v7820;

    // 0x141f39806: or rax, qword ptr [rbp - 0xd0]
    rax = t280;

    // 0x141f3980d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3602;

    // 0x141f39814: mov r13, qword ptr [rbp - 0x18]
    r13 = v6083;

    // 0x141f3981b: mov rax, qword ptr [rbp - 0x38]
    rax = v6355;

    // 0x141f39823: mov rax, qword ptr [rbp - 0x50]
    rax = v6619;

    // 0x141f3982b: mov rax, qword ptr [rbp - 0x58]
    rax = v6839;

    // 0x141f3984f: mov r12, rdi
    r12 = v7937;

    // 0x141f39852: sete al
    rax = t281;

    // 0x141f39855: or al, sil
    rax = t281;

    // 0x141f39858: mov ecx, dword ptr [rbp - 0x6c]
    rcx = t155;

    // 0x141f3985b: not cl
    rcx = t282;

    // 0x141f3985d: or cl, al
    rcx = t283;

    // 0x141f3985f: and cl, dl
    rcx = t284;

    // 0x141f39861: movzx eax, cl
    rax = t285;

    // 0x141f39864: and eax, 1
    rax = t286;

    // 0x141f39867: or r11, r14
    r11 = v7610;

    // 0x141f3986a: or r11, rax
    r11 = t287;

    // 0x141f39877: imul rax, r11
    rax = t288;

    // 0x141f39885: add rcx, rax
    rcx = t289;

    // 0x141f39888: imul rcx, qword ptr [rbp - 0x88]
    rcx = t290;

    // 0x141f398a1: mov rax, qword ptr [rbp - 0x100]
    rax = v3991;

    // 0x141f398a8: imul rcx, rax
    rcx = t291;

    // 0x141f398ac: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4021;

    // 0x141f398b3: sub rax, rsi
    rax = v8123;

    // 0x141f398b6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6133;

    // 0x141f398ba: imul rdx, rax
    rdx = t292;

    // 0x141f398be: sub rcx, rsi
    rcx = v8125;

    // 0x141f398c1: sub rcx, rdx
    rcx = t293;

    // 0x141f398c4: imul rcx, r10
    rcx = t294;

    // 0x141f398c8: add rcx, rdx
    rcx = t295;

    // 0x141f398cb: add rsi, rcx
    rsi = v8165;

    // 0x141f398ce: sub rax, rcx
    rax = t296;

    // 0x141f398d1: neg rcx
    rcx = t297;

    // 0x141f398d4: mov rdx, rcx
    rdx = v8189;

    // 0x141f398d7: imul rdx, r14
    rdx = v8197;

    // 0x141f398db: add rsi, rdx
    rsi = t298;

    // 0x141f398de: sub rax, rdx
    rax = t299;

    // 0x141f398e1: sub rcx, rdx
    rcx = t300;

    // 0x141f398e4: mov rdx, rax
    rdx = v8211;

    // 0x141f398eb: add rsi, rdx
    rsi = v8203;

    // 0x141f398ee: sub rcx, rdx
    rcx = v8219;

    // 0x141f398f1: sub rax, rdx
    rax = v8211;

    // 0x141f398f4: mov r11, qword ptr [rbp - 0x60]
    r11 = v5783;

    // 0x141f398fc: add rsi, rcx
    rsi = v8233;

    // 0x141f398ff: sub rax, rcx
    rax = v8249;

    // 0x141f39902: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5897;

    // 0x141f3990a: add rax, rsi
    rax = v8263;

    // 0x141f3991e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3898;

    // 0x141f39925: imul rax, r10
    rax = t301;

    // 0x141f39929: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5494;

    // 0x141f39930: sub rsi, rax
    rsi = t302;

    // 0x141f3993d: add rcx, rsi
    rcx = t303;

    // 0x141f39940: add rax, rdx
    rax = t304;

    // 0x141f39943: mov rsi, rdx
    rsi = v8306;

    // 0x141f39950: add rdx, rax
    rdx = t305;

    // 0x141f39957: add rdx, rcx
    rdx = v8352;

    // 0x141f3997f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4135;

    // 0x141f39983: imul rax, rcx
    rax = t306;

    // 0x141f39991: imul rdx, rcx
    rdx = t307;

    // 0x141f3999f: add rcx, rdx
    rcx = t308;

    // 0x141f399a2: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8420;

    // 0x141f399a7: sub rdx, rcx
    rdx = t309;

    // 0x141f399b4: add rsi, rdx
    rsi = t310;

    // 0x141f399b7: imul rsi, r10
    rsi = t311;

    // 0x141f399bb: sub rdx, rsi
    rdx = t312;

    // 0x141f399c8: add rdi, rdx
    rdi = t313;

    // 0x141f399cb: imul rdi, r14
    rdi = v8464;

    // 0x141f399cf: sub rdx, rdi
    rdx = t314;

    // 0x141f399dc: add r8, rdx
    r8 = t315;

    // 0x141f399e3: sub rdx, r8
    rdx = v8476;

    // 0x141f399f0: add r9, rdx
    r9 = t316;

    // 0x141f399f7: sub rdx, r9
    rdx = v8498;

    // 0x141f39a04: add r10, rdx
    r10 = t317;

    // 0x141f39a0b: add rax, qword ptr [rbp - 0x110]
    rax = t318;

    // 0x141f39a12: add rax, rcx
    rax = t319;

    // 0x141f39a15: add rax, rsi
    rax = t320;

    // 0x141f39a18: add rax, rdi
    rax = t321;

    // 0x141f39a1b: add rax, r8
    rax = v8566;

    // 0x141f39a1e: add rax, r9
    rax = v8574;

    // 0x141f39a21: add rax, r10
    rax = v8582;

    // 0x141f39a2e: add rcx, rax
    rcx = t322;

    // 0x141f39a31: add rcx, r13
    rcx = t323;

    // 0x141f39a3b: pop rbp
    rbp = v2057;

    // 0x14039285f: mov rsp, r12
    rsp = v8035;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7952;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7965;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7978;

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
    r9 = v7560;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7728;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7863;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7904;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8106;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8285;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8648;

    // 0x14014ff7b: mov rax, rcx
    rax = v8642;

    // 0x14014ff88: mov r10, rsi
    r10 = v8776;

    // 0x14014ff8b: imul r10, r8
    r10 = t324;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8784;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t325;

    // 0x14014ff96: mov rcx, r10
    rcx = v8784;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t326;

    // 0x14014ff9d: shr rbx, cl
    rbx = t327;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8698;

    // 0x14014ffa3: xor rbx, r10
    rbx = t328;

    // 0x14014ffa6: imul rbx, r8
    rbx = t329;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t330;

    // 0x14014ffad: shl rax, 0x30
    rax = t331;

    // 0x14014ffb1: or rax, r9
    rax = t332;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t333;

    // 0x14014ffc9: neg rcx
    rcx = t334;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t335;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t336;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t337;

    // 0x14014fff8: imul rdx, rbx
    rdx = t338;

    // 0x140150003: sub r9, rdx
    r9 = t339;

    // 0x140150006: mov rdx, rax
    rdx = v8840;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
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
    *(uint8_t*)0x7fff001fee97 = t354;
    *(uint8_t*)0x7fff001fee96 = t355;
    *(uint8_t*)0x7fff001fee95 = t356;
    *(uint8_t*)0x7fff001fee94 = t357;
    *(uint8_t*)0x7fff001fee93 = t358;
    *(uint8_t*)0x7fff001fee92 = t359;
    *(uint8_t*)0x7fff001fee91 = t360;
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
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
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
    *(uint8_t*)0x7fff001fef2f = t375;
    *(uint8_t*)0x7fff001fef2e = t376;
    *(uint8_t*)0x7fff001fef2d = t377;
    *(uint8_t*)0x7fff001fef2c = t378;
    *(uint8_t*)0x7fff001fef2b = t379;
    *(uint8_t*)0x7fff001fef2a = t380;
    *(uint8_t*)0x7fff001fef29 = t381;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t382;
    *(uint8_t*)0x7fff001fef3e = t383;
    *(uint8_t*)0x7fff001fef3d = t384;
    *(uint8_t*)0x7fff001fef3c = t385;
    *(uint8_t*)0x7fff001fef3b = t386;
    *(uint8_t*)0x7fff001fef3a = t387;
    *(uint8_t*)0x7fff001fef39 = t388;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t389;
    *(uint8_t*)0x7fff001fef46 = t390;
    *(uint8_t*)0x7fff001fef45 = t391;
    *(uint8_t*)0x7fff001fef44 = t392;
    *(uint8_t*)0x7fff001fef43 = t393;
    *(uint8_t*)0x7fff001fef42 = t394;
    *(uint8_t*)0x7fff001fef41 = t395;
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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t403;
    *(uint8_t*)0x7fff001fef96 = t404;
    *(uint8_t*)0x7fff001fef95 = t405;
    *(uint8_t*)0x7fff001fef94 = t406;
    *(uint8_t*)0x7fff001fef93 = t407;
    *(uint8_t*)0x7fff001fef92 = t408;
    *(uint8_t*)0x7fff001fef91 = t409;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t410;
    *(uint8_t*)0x7fff001fef9e = t411;
    *(uint8_t*)0x7fff001fef9d = t412;
    *(uint8_t*)0x7fff001fef9c = t413;
    *(uint8_t*)0x7fff001fef9b = t414;
    *(uint8_t*)0x7fff001fef9a = t415;
    *(uint8_t*)0x7fff001fef99 = t416;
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
    *(uint8_t*)0x7fff001fefb7 = t417;
    *(uint8_t*)0x7fff001fefb6 = t418;
    *(uint8_t*)0x7fff001fefb5 = t419;
    *(uint8_t*)0x7fff001fefb4 = t420;
    *(uint8_t*)0x7fff001fefb3 = t421;
    *(uint8_t*)0x7fff001fefb2 = t422;
    *(uint8_t*)0x7fff001fefb1 = t423;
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

    // 0x14047b540: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14293b781: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14293b792: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f38829: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f3885d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x86fb18c7ad025a53;

    // 0x141f38867: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2822;

    // 0x141f3887a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x86fb18c7ad025a54;

    // 0x141f388ba: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x51a6c187b60424c2;

    // 0x141f388f4: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xe8f9210a730afb72;

    // 0x141f3894f: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2896;

    // 0x141f389a9: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v2870;

    // 0x141f38a2b: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3018;

    // 0x141f38a4f: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0xde;
    *(uint8_t*)0x7fff001fedce = 0x6a;
    *(uint8_t*)0x7fff001fedcd = 0x85;
    *(uint8_t*)0x7fff001fedcc = 0xec;
    *(uint8_t*)0x7fff001fedcb = 0x1b;
    *(uint8_t*)0x7fff001fedca = 0x30;
    *(uint8_t*)0x7fff001fedc9 = 0xd2;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x141f38a67: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3283;

    // 0x141f38aaa: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t424;
    *(uint8_t*)0x7fff001fedfe = t425;
    *(uint8_t*)0x7fff001fedfd = t426;
    *(uint8_t*)0x7fff001fedfc = t427;
    *(uint8_t*)0x7fff001fedfb = t428;
    *(uint8_t*)0x7fff001fedfa = t429;
    *(uint8_t*)0x7fff001fedf9 = t430;
    *(uint64_t*)0x7fff001fedf8 = v3494;

    // 0x141f38ac9: cmp rcx, rax
    *(bytes<0>*)<sym> = t431;

    // 0x141f38acc: adc r14d, 0
    *(bytes<0>*)<sym> = t432;

    // 0x141f38b1b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
    *(uint64_t*)0x7fff001fee20 = v3630;

    // 0x141f38ba4: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t440;
    *(uint8_t*)0x7fff001fedde = t441;
    *(uint8_t*)0x7fff001feddd = t442;
    *(uint8_t*)0x7fff001feddc = t443;
    *(uint8_t*)0x7fff001feddb = t444;
    *(uint8_t*)0x7fff001fedda = t445;
    *(uint8_t*)0x7fff001fedd9 = t446;
    *(uint64_t*)0x7fff001fedd8 = v3720;

    // 0x141f38bea: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3602;

    // 0x141f38bf4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0xe5;
    *(uint8_t*)0x7fff001fedb5 = 0xda;
    *(uint8_t*)0x7fff001fedb4 = 0x64;
    *(uint8_t*)0x7fff001fedb3 = 0x4d;
    *(uint8_t*)0x7fff001fedb2 = 0x49;
    *(uint8_t*)0x7fff001fedb1 = 0x4c;
    *(uint64_t*)0x7fff001fedb0 = v3898;

    // 0x141f38bfc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t447;
    *(uint8_t*)0x7fff001fede6 = t448;
    *(uint8_t*)0x7fff001fede5 = t449;
    *(uint8_t*)0x7fff001fede4 = t450;
    *(uint8_t*)0x7fff001fede3 = t451;
    *(uint8_t*)0x7fff001fede2 = t452;
    *(uint8_t*)0x7fff001fede1 = t453;
    *(uint64_t*)0x7fff001fede0 = v3911;

    // 0x141f38c0e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3926;

    // 0x141f38c1c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t454;
    *(uint8_t*)0x7fff001fed86 = t455;
    *(uint8_t*)0x7fff001fed85 = t456;
    *(uint8_t*)0x7fff001fed84 = t457;
    *(uint8_t*)0x7fff001fed83 = t458;
    *(uint8_t*)0x7fff001fed82 = t459;
    *(uint8_t*)0x7fff001fed81 = t460;
    *(uint64_t*)0x7fff001fed80 = v3939;

    // 0x141f38c2a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t461;
    *(uint8_t*)0x7fff001fed56 = t462;
    *(uint8_t*)0x7fff001fed55 = t463;
    *(uint8_t*)0x7fff001fed54 = t464;
    *(uint8_t*)0x7fff001fed53 = t465;
    *(uint8_t*)0x7fff001fed52 = t466;
    *(uint8_t*)0x7fff001fed51 = t467;
    *(uint64_t*)0x7fff001fed50 = v3952;

    // 0x141f38c38: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3965;

    // 0x141f38c46: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t468;
    *(uint8_t*)0x7fff001fedae = t469;
    *(uint8_t*)0x7fff001fedad = t470;
    *(uint8_t*)0x7fff001fedac = t471;
    *(uint8_t*)0x7fff001fedab = t472;
    *(uint8_t*)0x7fff001fedaa = t473;
    *(uint8_t*)0x7fff001feda9 = t474;
    *(uint64_t*)0x7fff001feda8 = v3978;

    // 0x141f38c54: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t475;
    *(uint8_t*)0x7fff001fed36 = t476;
    *(uint8_t*)0x7fff001fed35 = t477;
    *(uint8_t*)0x7fff001fed34 = t478;
    *(uint8_t*)0x7fff001fed33 = t479;
    *(uint8_t*)0x7fff001fed32 = t480;
    *(uint8_t*)0x7fff001fed31 = t481;
    *(uint64_t*)0x7fff001fed30 = v3991;

    // 0x141f38c69: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4006;

    // 0x141f38c7e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4021;

    // 0x141f38cb5: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3486;

    // 0x141f38ccd: cmp r8, rax
    *(bytes<0>*)<sym> = t482;

    // 0x141f38cd9: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4117;

    // 0x141f38ce8: and eax, r12d
    *(bytes<0>*)<sym> = t483;

    // 0x141f38ceb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t484;
    *(uint8_t*)0x7fff001fee26 = t485;
    *(uint8_t*)0x7fff001fee25 = t486;
    *(uint8_t*)0x7fff001fee24 = t487;
    *(uint8_t*)0x7fff001fee23 = t488;
    *(uint8_t*)0x7fff001fee22 = t489;
    *(uint8_t*)0x7fff001fee21 = t490;
    *(uint64_t*)0x7fff001fee20 = v4135;

    // 0x141f38d3a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4222;

    // 0x141f38db6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t491;
    *(uint8_t*)0x7fff001fed66 = t492;
    *(uint8_t*)0x7fff001fed65 = t493;
    *(uint8_t*)0x7fff001fed64 = t494;
    *(uint8_t*)0x7fff001fed63 = t495;
    *(uint8_t*)0x7fff001fed62 = t496;
    *(uint8_t*)0x7fff001fed61 = t497;
    *(uint64_t*)0x7fff001fed60 = v4362;

    // 0x141f38df9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t498;
    *(uint8_t*)0x7fff001fed6e = t499;
    *(uint8_t*)0x7fff001fed6d = t500;
    *(uint8_t*)0x7fff001fed6c = t501;
    *(uint8_t*)0x7fff001fed6b = t502;
    *(uint8_t*)0x7fff001fed6a = t503;
    *(uint8_t*)0x7fff001fed69 = t504;
    *(uint64_t*)0x7fff001fed68 = v4442;

    // 0x141f38e17: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t505;
    *(uint8_t*)0x7fff001fed76 = t506;
    *(uint8_t*)0x7fff001fed75 = t507;
    *(uint8_t*)0x7fff001fed74 = t508;
    *(uint8_t*)0x7fff001fed73 = t509;
    *(uint8_t*)0x7fff001fed72 = t510;
    *(uint8_t*)0x7fff001fed71 = t511;
    *(uint64_t*)0x7fff001fed70 = v4480;

    // 0x141f38e2b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t512;
    *(uint8_t*)0x7fff001fee1e = t513;
    *(uint8_t*)0x7fff001fee1d = t514;
    *(uint8_t*)0x7fff001fee1c = t515;
    *(uint8_t*)0x7fff001fee1b = t516;
    *(uint8_t*)0x7fff001fee1a = t517;
    *(uint8_t*)0x7fff001fee19 = t518;
    *(uint64_t*)0x7fff001fee18 = v4500;

    // 0x141f38e58: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t519;
    *(uint8_t*)0x7fff001fed96 = t520;
    *(uint8_t*)0x7fff001fed95 = t521;
    *(uint8_t*)0x7fff001fed94 = t522;
    *(uint8_t*)0x7fff001fed93 = t523;
    *(uint8_t*)0x7fff001fed92 = t524;
    *(uint8_t*)0x7fff001fed91 = t525;
    *(uint64_t*)0x7fff001fed90 = v3924;

    // 0x141f38e7e: cmp rcx, rdx
    *(bytes<0>*)<sym> = t526;

    // 0x141f38e81: adc eax, 0
    *(bytes<0>*)<sym> = t527;

    // 0x141f38e84: cmp rcx, 1
    *(bytes<0>*)<sym> = t528;

    // 0x141f38e8a: sbb edx, -1
    *(bytes<0>*)<sym> = t529;

    // 0x141f38eb4: dec edx
    *(bytes<0>*)<sym> = t530;

    // 0x141f38eb6: shr edx, 0x1c
    *(bytes<0>*)<sym> = t531;

    // 0x141f38eb9: and edx, 1
    *(bytes<0>*)<sym> = t532;

    // 0x141f38ec0: mov esi, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x141f39069: movzx esi, r10b
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x141f3906d: mov dword ptr [rbp - 0x6c], esi
    *(uint8_t*)0x7fff001fedc7 = t536;
    *(uint8_t*)0x7fff001fedc6 = t537;
    *(uint8_t*)0x7fff001fedc5 = t538;
    *(uint8_t*)0x7fff001fedc4 = v5210;
    *(uint32_t*)0x7fff001fedc4 = v5211;

    // 0x141f39070: movzx edx, bl
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x141f39073: and edx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x141f39075: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t542;
    *(uint8_t*)0x7fff001fedbe = t543;
    *(uint8_t*)0x7fff001fedbd = t544;
    *(uint8_t*)0x7fff001fedbc = t545;
    *(uint8_t*)0x7fff001fedbb = t546;
    *(uint8_t*)0x7fff001fedba = t547;
    *(uint8_t*)0x7fff001fedb9 = t548;
    *(uint64_t*)0x7fff001fedb8 = v5226;

    // 0x141f39089: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xb4;

    // 0x141f3909d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t549;
    *(uint8_t*)0x7fff001fee1e = t550;
    *(uint8_t*)0x7fff001fee1d = t551;
    *(uint8_t*)0x7fff001fee1c = t552;
    *(uint8_t*)0x7fff001fee1b = t553;
    *(uint8_t*)0x7fff001fee1a = t554;
    *(uint8_t*)0x7fff001fee19 = t555;
    *(uint64_t*)0x7fff001fee18 = v5246;

    // 0x141f390b5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5309;

    // 0x141f39102: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6fb5e414364869f4;

    // 0x141f3913a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5463;

    // 0x141f39148: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x4c;
    *(uint8_t*)0x7fff001fed8e = 0x20;
    *(uint8_t*)0x7fff001fed8d = 0x4a;
    *(uint8_t*)0x7fff001fed8c = 0xd8;
    *(uint8_t*)0x7fff001fed8b = 0xc0;
    *(uint8_t*)0x7fff001fed8a = 0xe8;
    *(uint8_t*)0x7fff001fed89 = 0xf2;
    *(uint64_t*)0x7fff001fed88 = v5494;

    // 0x141f39170: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t556;
    *(uint8_t*)0x7fff001fedee = t557;
    *(uint8_t*)0x7fff001feded = t558;
    *(uint8_t*)0x7fff001fedec = t559;
    *(uint8_t*)0x7fff001fedeb = t560;
    *(uint8_t*)0x7fff001fedea = t561;
    *(uint8_t*)0x7fff001fede9 = t562;
    *(uint64_t*)0x7fff001fede8 = v5552;

    // 0x141f3923b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5783;

    // 0x141f39285: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x94d06943bbd5b7af;

    // 0x141f3931c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t563;
    *(uint8_t*)0x7fff001fee1e = t564;
    *(uint8_t*)0x7fff001fee1d = t565;
    *(uint8_t*)0x7fff001fee1c = t566;
    *(uint8_t*)0x7fff001fee1b = t567;
    *(uint8_t*)0x7fff001fee1a = t568;
    *(uint8_t*)0x7fff001fee19 = t569;
    *(uint64_t*)0x7fff001fee18 = v6083;

    // 0x141f393c5: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t570;
    *(uint8_t*)0x7fff001fedfe = t571;
    *(uint8_t*)0x7fff001fedfd = t572;
    *(uint8_t*)0x7fff001fedfc = t573;
    *(uint8_t*)0x7fff001fedfb = t574;
    *(uint8_t*)0x7fff001fedfa = t575;
    *(uint8_t*)0x7fff001fedf9 = t576;
    *(uint64_t*)0x7fff001fedf8 = v6355;

    // 0x141f39400: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t577;
    *(uint8_t*)0x7fff001fedee = t578;
    *(uint8_t*)0x7fff001feded = t579;
    *(uint8_t*)0x7fff001fedec = t580;
    *(uint8_t*)0x7fff001fedeb = t581;
    *(uint8_t*)0x7fff001fedea = t582;
    *(uint8_t*)0x7fff001fede9 = t583;
    *(uint64_t*)0x7fff001fede8 = v6133;

    // 0x141f39470: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5897;

    // 0x141f3947b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t584;
    *(uint8_t*)0x7fff001fede6 = t585;
    *(uint8_t*)0x7fff001fede5 = t586;
    *(uint8_t*)0x7fff001fede4 = t587;
    *(uint8_t*)0x7fff001fede3 = t588;
    *(uint8_t*)0x7fff001fede2 = t589;
    *(uint8_t*)0x7fff001fede1 = t590;
    *(uint64_t*)0x7fff001fede0 = v6619;

    // 0x141f39488: mov edx, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x141f3948a: and edx, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x141f3948c: lea eax, [rcx + 0x18]
    *(bytes<0>*)<sym> = t593;

    // 0x141f3948f: and eax, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x141f39498: mov edi, esi
    *(bytes<0>*)<sym> = t595;

    // 0x141f3949a: and edi, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x141f3949c: cmp eax, edx
    *(bytes<0>*)<sym> = t597;

    // 0x141f3949e: adc esi, 0
    *(bytes<0>*)<sym> = t598;

    // 0x141f394aa: and edx, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x141f394b3: cmp edx, edi
    *(bytes<0>*)<sym> = t600;

    // 0x141f394b9: movzx esi, sil
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x141f394da: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6787;

    // 0x141f394f7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t603;
    *(uint8_t*)0x7fff001fedde = t604;
    *(uint8_t*)0x7fff001feddd = t605;
    *(uint8_t*)0x7fff001feddc = t606;
    *(uint8_t*)0x7fff001feddb = t607;
    *(uint8_t*)0x7fff001fedda = t608;
    *(uint8_t*)0x7fff001fedd9 = t609;
    *(uint64_t*)0x7fff001fedd8 = v6839;

    // 0x141f39540: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141f39554: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x141f39560: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141f39568: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x141f3960a: or eax, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x141f3960c: cmp r8, rbx
    *(bytes<0>*)<sym> = v7209;

    // 0x141f3960f: adc r15d, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x141f39615: cmp r8, rdx
    *(bytes<0>*)<sym> = v7209;

    // 0x141f39618: sbb r15d, eax
    *(bytes<0>*)<sym> = t612;

    // 0x141f3966e: cmp r8, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3967e: cmp r8, rax
    *(bytes<0>*)<sym> = v7404;

    // 0x141f39818: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v7939;

    // 0x141f3981f: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v7952;

    // 0x141f39827: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t627;
    *(uint8_t*)0x7fff001fee76 = t628;
    *(uint8_t*)0x7fff001fee75 = t629;
    *(uint8_t*)0x7fff001fee74 = t630;
    *(uint8_t*)0x7fff001fee73 = t631;
    *(uint8_t*)0x7fff001fee72 = t632;
    *(uint8_t*)0x7fff001fee71 = t633;
    *(uint64_t*)0x7fff001fee70 = v7965;

    // 0x141f3982f: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t634;
    *(uint8_t*)0x7fff001fee96 = t635;
    *(uint8_t*)0x7fff001fee95 = t636;
    *(uint8_t*)0x7fff001fee94 = t637;
    *(uint8_t*)0x7fff001fee93 = t638;
    *(uint8_t*)0x7fff001fee92 = t639;
    *(uint8_t*)0x7fff001fee91 = t640;
    *(uint64_t*)0x7fff001fee90 = v7978;

    // 0x141f39833: mov qword ptr [rdi + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t641;
    *(uint8_t*)0x7fff001fef2e = t642;
    *(uint8_t*)0x7fff001fef2d = t643;
    *(uint8_t*)0x7fff001fef2c = t644;
    *(uint8_t*)0x7fff001fef2b = t645;
    *(uint8_t*)0x7fff001fef2a = t646;
    *(uint8_t*)0x7fff001fef29 = t647;
    *(uint64_t*)0x7fff001fef28 = v7560;

    // 0x141f3983a: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t648;
    *(uint8_t*)0x7fff001fef36 = t649;
    *(uint8_t*)0x7fff001fef35 = t650;
    *(uint8_t*)0x7fff001fef34 = t651;
    *(uint8_t*)0x7fff001fef33 = t652;
    *(uint8_t*)0x7fff001fef32 = t653;
    *(uint8_t*)0x7fff001fef31 = t654;
    *(uint64_t*)0x7fff001fef30 = v7728;

    // 0x141f39841: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t655;
    *(uint8_t*)0x7fff001fef66 = t656;
    *(uint8_t*)0x7fff001fef65 = t657;
    *(uint8_t*)0x7fff001fef64 = t658;
    *(uint8_t*)0x7fff001fef63 = t659;
    *(uint8_t*)0x7fff001fef62 = t660;
    *(uint8_t*)0x7fff001fef61 = t661;
    *(uint64_t*)0x7fff001fef60 = v7863;

    // 0x141f39848: mov qword ptr [rdi + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7904;

    // 0x141f39861: movzx eax, cl
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x141f39864: and eax, 1
    *(bytes<0>*)<sym> = t664;

    // 0x141f39890: mov qword ptr [rdi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t665;
    *(uint8_t*)0x7fff001fef96 = t666;
    *(uint8_t*)0x7fff001fef95 = t667;
    *(uint8_t*)0x7fff001fef94 = t668;
    *(uint8_t*)0x7fff001fef93 = t669;
    *(uint8_t*)0x7fff001fef92 = t670;
    *(uint8_t*)0x7fff001fef91 = t671;
    *(uint64_t*)0x7fff001fef90 = v8106;

    // 0x141f3990d: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t672;
    *(uint8_t*)0x7fff001fefb6 = t673;
    *(uint8_t*)0x7fff001fefb5 = t674;
    *(uint8_t*)0x7fff001fefb4 = t675;
    *(uint8_t*)0x7fff001fefb3 = t676;
    *(uint8_t*)0x7fff001fefb2 = t677;
    *(uint8_t*)0x7fff001fefb1 = t678;
    *(uint64_t*)0x7fff001fefb0 = v8285;

    // 0x141f3995a: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v8364;

    // 0x141f3996e: mov qword ptr [rdi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8385;

    // 0x140392862: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x140392867;

    // 0x14039286f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x140392873;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t686;
    *(uint8_t*)0x7fff001feff6 = t687;
    *(uint8_t*)0x7fff001feff5 = t688;
    *(uint8_t*)0x7fff001feff4 = t689;
    *(uint8_t*)0x7fff001feff3 = t690;
    *(uint8_t*)0x7fff001feff2 = t691;
    *(uint8_t*)0x7fff001feff1 = t692;
    *(uint64_t*)0x7fff001feff0 = v8654;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t693;
    *(uint8_t*)0x7fff001fefee = t694;
    *(uint8_t*)0x7fff001fefed = t695;
    *(uint8_t*)0x7fff001fefec = t696;
    *(uint8_t*)0x7fff001fefeb = t697;
    *(uint8_t*)0x7fff001fefea = t698;
    *(uint8_t*)0x7fff001fefe9 = t699;
    *(uint64_t*)0x7fff001fefe8 = v8662;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t700;
    *(uint8_t*)0x7fff001fefe6 = t701;
    *(uint8_t*)0x7fff001fefe5 = t702;
    *(uint8_t*)0x7fff001fefe4 = t703;
    *(uint8_t*)0x7fff001fefe3 = t704;
    *(uint8_t*)0x7fff001fefe2 = t705;
    *(uint8_t*)0x7fff001fefe1 = t706;
    *(uint64_t*)0x7fff001fefe0 = v8694;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t707;
    *(uint8_t*)0x7fff001fefde = t708;
    *(uint8_t*)0x7fff001fefdd = t709;
    *(uint8_t*)0x7fff001fefdc = t710;
    *(uint8_t*)0x7fff001fefdb = t711;
    *(uint8_t*)0x7fff001fefda = t712;
    *(uint8_t*)0x7fff001fefd9 = t713;
    *(uint64_t*)0x7fff001fefd8 = v8692;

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
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;
```
