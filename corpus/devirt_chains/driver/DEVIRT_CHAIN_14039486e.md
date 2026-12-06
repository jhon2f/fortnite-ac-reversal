# Devirtualized pseudocode — chain driver_14039486e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039486e` |
| seed | `0xa5066b690d6cdceb` |
| insns_emulated | `1334` |
| expected_insns | `1147` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1207 |
| raw mem_writes | 1413 |
| stmts after lifting | 2620 |
| constant-only writes before fold | 1047 |
| constant-only writes after fold  | 1047 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v3270)
    t3 = concat(extract<63:8>(v3271), 0x1)
    t4 = (v3290 ^ v3288)
    t5 = (v3294 * v3288)
    t6 = (v3305 >> 0x3c)
    t7 = (v3314 >> 0x20)
    t8 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
    t9 = (v3323 ^ v3301)
   t10 = (v3357 * v3288)
   t11 = (v3370 ^ v3368)
   t12 = (v3372 * v3368)
   t13 = (v3383 >> 0x3c)
   t14 = (v3392 >> 0x20)
   t15 = (v3394 >> (zext<64>(extract<7:0>(v3385)) & 0x3f))
   t16 = (v3410 ^ v3408)
   t17 = (v3412 * v3408)
   t18 = (v3423 >> 0x3c)
   t19 = (v3432 >> 0x20)
   t20 = (v3434 >> (zext<64>(extract<7:0>(v3425)) & 0x3f))
   t21 = (v3401 ^ v3379)
   t22 = (v3448 * v3368)
   t23 = (v3441 ^ v3419)
   t24 = (v3461 * v3408)
   t25 = (v3468 ^ v3364)
   t26 = (v3479 ^ v3472)
   t27 = (v3490 ^ v3488)
   t28 = (v3492 * v3488)
   t29 = (v3503 >> 0x3c)
   t30 = (v3512 >> 0x20)
   t31 = (v3514 >> (zext<64>(extract<7:0>(v3505)) & 0x3f))
   t32 = (v3521 ^ v3499)
   t33 = (v3528 * v3488)
   t34 = (v3535 ^ v3364)
   t35 = (v3546 ^ v3539)
   t36 = (v3609 + v3590)
   t37 = (v3459 ^ v3364)
   t38 = (v3648 + v3630)
   t39 = (v3548 | v3481)
   t40 = concat(0x0, ((v3670 == 1) ? 0x1 : 0x0))
   t41 = (v3676 ^ v3674)
   t42 = (v3678 * v3674)
   t43 = (v3689 >> 0x3c)
   t44 = (v3698 >> 0x20)
   t45 = (v3700 >> (zext<64>(extract<7:0>(v3691)) & 0x3f))
   t46 = (v3707 ^ v3685)
   t47 = (v3714 * v3674)
   t48 = (v3721 ^ v3364)
   t49 = concat(0x0, ((v3747 == 1) ? 0x1 : 0x0))
   t50 = (v3755 ^ v3753)
   t51 = (v3757 * v3753)
   t52 = (v3768 >> 0x3c)
   t53 = (v3777 >> 0x20)
   t54 = (v3779 >> (zext<64>(extract<7:0>(v3770)) & 0x3f))
   t55 = zext<?>(v3793)
   t56 = (v3786 ^ v3764)
   t57 = (v3812 * v3753)
   t58 = (v3825 ^ v3823)
   t59 = (v3827 * v3823)
   t60 = (v3838 >> 0x3c)
   t61 = (v3847 >> 0x20)
   t62 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t63 = (v3856 ^ v3834)
   t64 = (v3863 * v3823)
   t65 = (v3819 ^ v3870)
   t66 = (v3883 ^ v3881)
   t67 = (v3887 * v3881)
   t68 = (v3898 >> 0x3c)
   t69 = (v3907 >> 0x20)
   t70 = (v3909 >> (zext<64>(extract<7:0>(v3900)) & 0x3f))
   t71 = (v3923 ^ v3874)
   t72 = (v3916 ^ v3894)
   t73 = (v3932 * v3881)
   t74 = (v3939 ^ v3870)
   t75 = (v3950 ^ v3943)
   t76 = (v3650 * v3794)
   t77 = (v3985 - v3959)
   t78 = (v3987 + 0x6f31a)
   t79 = (v3952 | v3925)
   t80 = concat(extract<63:8>(v3894), ((v4012 == 1) ? 0x1 : 0x0))
   t81 = (v4018 ^ v4016)
   t82 = (v4020 * v4016)
   t83 = (v4031 >> 0x3c)
   t84 = (v4040 >> 0x20)
   t85 = (v4042 >> (zext<64>(extract<7:0>(v4033)) & 0x3f))
   t86 = (v4049 ^ v4027)
   t87 = (v4110 * v4016)
   t88 = concat(0x0, (0x1 & ((v4012 == 1) ? 0x1 : 0x0)))
   t89 = (v4117 ^ v3870)
   t90 = concat(0x0, ((v4143 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4150)
   t92 = zext<?>(v4153)
   t93 = (v4176 ^ v4174)
   t94 = (v4180 * v4174)
   t95 = (v4191 >> 0x3c)
   t96 = (v4200 >> 0x20)
   t97 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t98 = (v4209 ^ v4187)
   t99 = (v4216 * v4174)
  t100 = (v4223 ^ v3870)
  t101 = (v4003 + v3959)
  t102 = (v4227 - v4234)
  t103 = (v4250 + v4242)
  t104 = (v4252 * v4161)
  t105 = (v4260 + v4234)
  t106 = (v4274 ^ v4272)
  t107 = (v4276 * v4272)
  t108 = (v4287 >> 0x3c)
  t109 = (v4296 >> 0x20)
  t110 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
  t111 = (v4314 ^ v4312)
  t112 = (v4316 * v4312)
  t113 = (v4327 >> 0x3c)
  t114 = (v4336 >> 0x20)
  t115 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
  t116 = (v4305 ^ v4283)
  t117 = (v4352 * v4272)
  t118 = (v4345 ^ v4323)
  t119 = (v4363 * v4312)
  t120 = (v4359 ^ v4370)
  t121 = (v4381 ^ v4374)
  t122 = (v4405 ^ v4403)
  t123 = (v4407 * v4403)
  t124 = (v4418 >> 0x3c)
  t125 = (v4427 >> 0x20)
  t126 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
  t127 = (v4436 ^ v4414)
  t128 = (v4443 * v4403)
  t129 = (v4450 ^ v4370)
  t130 = (v4461 ^ v4454)
  t131 = (v4496 - v4264)
  t132 = (v4525 | v4470)
  t133 = concat(extract<63:8>(v4323), ((v4532 == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v4323), 0x0)
  t135 = (v4545 ^ v4543)
  t136 = (v4547 * v4543)
  t137 = (v4558 >> 0x3c)
  t138 = (v4567 >> 0x20)
  t139 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
  t140 = (v4576 ^ v4554)
  t141 = (v4583 * v4543)
  t142 = (v4590 ^ v4370)
  t143 = (v4601 ^ v4594)
  t144 = concat(0x0, ((v4608 == 1) ? 0x1 : 0x0))
  t145 = (v4080 ^ v4647)
  t146 = (v4649 * v4647)
  t147 = (v4660 >> 0x3c)
  t148 = (v4669 >> 0x20)
  t149 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
  t150 = (v4678 ^ v4656)
  t151 = (v4685 * v4647)
  t152 = (v4692 ^ v4370)
  t153 = (v4703 - v4264)
  t154 = (v4721 + v4713)
  t155 = (v4733 ^ v4731)
  t156 = (v4735 * v4731)
  t157 = (v4746 >> 0x3c)
  t158 = (v4755 >> 0x20)
  t159 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
  t160 = (v4764 ^ v4742)
  t161 = (v4780 ^ v4778)
  t162 = (v4782 * v4778)
  t163 = (v4793 >> 0x3c)
  t164 = (v4802 >> 0x20)
  t165 = (v4804 >> (zext<64>(extract<7:0>(v4795)) & 0x3f))
  t166 = (v4771 * v4731)
  t167 = (v4811 ^ v4789)
  t168 = (v4822 * v4778)
  t169 = (v4818 ^ v4829)
  t170 = (v4842 ^ v4840)
  t171 = (v4844 * v4840)
  t172 = (v4855 >> 0x3c)
  t173 = (v4864 >> 0x20)
  t174 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
  t175 = (v4880 ^ v4833)
  t176 = (v4873 ^ v4851)
  t177 = (v4889 * v4840)
  t178 = (v4896 ^ v4829)
  t179 = (v4907 ^ v4900)
  t180 = (v4909 | v4882)
  t181 = concat(extract<63:8>(v4900), ((v4962 == 1) ? 0x1 : 0x0))
  t182 = (v4968 ^ v4966)
  t183 = (v4970 * v4966)
  t184 = (v4981 >> 0x3c)
  t185 = (v4990 >> 0x20)
  t186 = (v4992 >> (zext<64>(extract<7:0>(v4983)) & 0x3f))
  t187 = concat(extract<63:8>(v4900), 0x0)
  t188 = (v4999 ^ v4977)
  t189 = (v5013 * v4966)
  t190 = (v5020 ^ v4829)
  t191 = concat(0x0, ((v5046 == 1) ? 0x1 : 0x0))
  t192 = (v5054 ^ v5052)
  t193 = (v5056 * v5052)
  t194 = (v5067 >> 0x3c)
  t195 = (v5076 >> 0x20)
  t196 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
  t197 = (v5085 ^ v5063)
  t198 = (v5101 * v5052)
  t199 = (v5108 ^ v4829)
  t200 = (v5130 - v4264)
  t201 = (v5164 + v5156)
  t202 = (v4264 + v4067)
  t203 = (v5236 | v5238)
  t204 = (v5247 * v5262)
  t205 = (v5226 - v5264)
  t206 = (v5282 - v5264)
  t207 = (v5262 - v5298)
  t208 = (v5322 + v5298)
  t209 = (v5395 + v5387)
  t210 = (v5428 | v4463)
  t211 = (v5430 | v4383)
  t212 = (0x11d54 + (v5464 + v5210))
  t213 = concat(extract<63:8>(v5420), ((v5462 == 0) ? 0x1 : 0x0))
  t214 = concat(extract<63:8>(v5420), (((v5462 == 0) ? 0x1 : 0x0) | 0x1))
  t215 = concat(extract<63:8>(v5420), ((((v5462 == 0) ? 0x1 : 0x0) | 0x1) & 0x63))
  t216 = zext<?>(v5518)
  t217 = (v5530 * v5521)
  t218 = (v5536 + v5532)
  t219 = (v5538 * v2792)
  t220 = (v5596 - v5598)
  t221 = (v5608 + v5598)
  t222 = (v5620 - v5612)
  t223 = (v4696 - v5612)
  t224 = (v5665 + v5657)
  t225 = (v5675 | v5238)
  t226 = (v5684 * v5677)
  t227 = (v5677 * v5690)
  t228 = (v5696 + v5692)
  t229 = (v5698 * v4154)
  t230 = (v5692 - v5706)
  t231 = (v5716 + v5724)
  t232 = (v5751 + v5743)
  t233 = (v5879 * v5881)
  t234 = (v5881 - v5872)
  t235 = (v5887 + v5895)
  t236 = (v5905 * v5897)
  t237 = (v5883 - v5907)
  t238 = (v5911 - v5872)
  t239 = (v5919 + v5895)
  t240 = (v5897 - v5907)
  t241 = (v5907 + v5872)
  t242 = (v5973 + v5971)
  t243 = (v6030 - v5612)
  t244 = (v6066 + v6064)
  t245 = (v5612 + v4067)
  t246 = (v6112 + v6104)
  t247 = (v6143 + v6151)
  t248 = (v5686 + v2830)
  t249 = (v6165 + v5706)
  t250 = (v6205 + v6197)
  t251 = (v6207 + v5466)
  t252 = (v6318 ^ v6316)
  t253 = concat(0x0, (((~(v6352) & ~(v6356)) == 1) ? 0x1 : 0x0))
  t254 = (v6364 - v6301)
  t255 = (v6366 - v6320)
  t256 = (v6382 + v6374)
  t257 = (v6384 * v6360)
  t258 = (v6320 + v6301)
  t259 = (v6398 + v6392)
  t260 = (v6414 ^ v6316)
  t261 = (v6423 + v6416)
  t262 = (v6502 ^ v6500)
  t263 = (v6504 * v6500)
  t264 = (v6515 >> 0x3c)
  t265 = (v6524 >> 0x20)
  t266 = (v6526 >> (zext<64>(extract<7:0>(v6517)) & 0x3f))
  t267 = (v6542 ^ v6540)
  t268 = (v6544 * v6540)
  t269 = (v6555 >> 0x3c)
  t270 = (v6564 >> 0x20)
  t271 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t272 = (v6533 ^ v6511)
  t273 = (v6580 * v6500)
  t274 = (v6573 ^ v6551)
  t275 = (v6591 * v6540)
  t276 = (v6587 ^ v6598)
  t277 = (v6609 + v6602)
  t278 = (v6621 ^ v6619)
  t279 = (v6623 * v6619)
  t280 = (v6634 >> 0x3c)
  t281 = (v6643 >> 0x20)
  t282 = (v6645 >> (zext<64>(extract<7:0>(v6636)) & 0x3f))
  t283 = (v6652 ^ v6630)
  t284 = (v6659 * v6619)
  t285 = (v6666 ^ v6598)
  t286 = (v6677 ^ v6670)
  t287 = (v6688 ^ v6686)
  t288 = (v6690 * v6686)
  t289 = (v6701 >> 0x3c)
  t290 = (v6710 >> 0x20)
  t291 = (v6712 >> (zext<64>(extract<7:0>(v6703)) & 0x3f))
  t292 = (v6719 ^ v6697)
  t293 = (v6726 * v6686)
  t294 = (v6733 ^ v6598)
  t295 = (v6744 ^ v6737)
  t296 = (v6746 | v6679)
  t297 = concat(0x0, ((v6765 == 1) ? 0x1 : 0x0))
  t298 = (v6459 ^ v6769)
  t299 = (v6771 * v6769)
  t300 = (v6782 >> 0x3c)
  t301 = (v6791 >> 0x20)
  t302 = (v6793 >> (zext<64>(extract<7:0>(v6784)) & 0x3f))
  t303 = (v6800 ^ v6778)
  t304 = (v6807 * v6769)
  t305 = (v6814 ^ v6598)
  t306 = concat(0x0, ((v6833 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v6839)
  t308 = (v6840 * v6611)
  t309 = (v6864 ^ v6316)
  t310 = (v6873 - v6301)
  t311 = (v6875 + v6866)
  t312 = (v6891 ^ v6316)
  t313 = (v6883 - v6893)
  t314 = (v6908 + v6900)
  t315 = (v6910 * v6396)
  t316 = (v6893 + v6301)
  t317 = (v6924 + v6920)
  t318 = (v6485 + v6851)
  t319 = zext<?>(v6961)
  t320 = zext<?>(v6964)
  t321 = zext<?>(v6972)
  t322 = zext<?>(v6975)
  t323 = (v6983 >> 0x1f)
  t324 = zext<?>(v6992)
  t325 = zext<?>(v6995)
  t326 = zext<?>(v7011)
  t327 = zext<?>(v7014)
  t328 = (v7015 << 0x1f)
  t329 = (v6976 | v7040)
  t330 = zext<?>(v7054)
  t331 = (v7062 >> 0x3e)
  t332 = zext<?>(v7079)
  t333 = concat(extract<63:8>(v7080), (extract<7:0>(v7064) + zext<?>(v7073)))
  t334 = zext<?>(v7091)
  t335 = (v7092 << 0x3e)
  t336 = (v7047 & v7101)
  t337 = (v7103 - v6362)
  t338 = (v7110 + v7094)
  t339 = (v7126 ^ v6316)
  t340 = (v7135 + v7128)
  t341 = (v7118 * v6918)
  t342 = zext<?>(v7151)
  t343 = zext<?>(v7154)
  t344 = zext<?>(v7170)
  t345 = zext<?>(v7173)
  t346 = (v7174 << 0x1f)
  t347 = (v7155 | v7184)
  t348 = zext<?>(v7198)
  t349 = zext<?>(v7214)
  t350 = concat(extract<63:8>(v7215), (extract<7:0>(v7064) + zext<?>(v7208)))
  t351 = zext<?>(v7237)
  t352 = (v7238 << 0x3e)
  t353 = (v7191 & v7247)
  t354 = (v7249 - v6362)
  t355 = (v7256 + v7240)
  t356 = (v7264 * v7145)
  t357 = (v7276 ^ v6316)
  t358 = (v7296 + v7278)
  t359 = zext<?>(v7330)
  t360 = zext<?>(v7333)
  t361 = concat(0x0, ((v7350 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v7358)
  t363 = (v7361 << 0x1f)
  t364 = (v7334 | v7363)
  t365 = concat(extract<63:8>(v7359), ((v7382 == 1) ? 0x1 : 0x0))
  t366 = concat(0x0, (((v7350 == 1) ? 0x1 : 0x0) & ((v7382 == 1) ? 0x1 : 0x0)))
  t367 = concat(0x0, ((((v7350 == 1) ? 0x1 : 0x0) & ((v7382 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7064)))
  t368 = zext<?>(v7402)
  t369 = (v7403 << 0x3e)
  t370 = (v7370 & v7247)
  t371 = (v7412 - v7419)
  t372 = (v7421 + v7405)
  t373 = (v7429 * v7145)
  t374 = zext<?>(v7452)
  t375 = zext<?>(v7455)
  t376 = concat(0x0, ((v7472 == 1) ? 0x1 : 0x0))
  t377 = zext<?>(v7480)
  t378 = (v7483 << 0x1f)
  t379 = (v7456 | v7485)
  t380 = concat(extract<63:8>(v7481), ((v7504 == 1) ? 0x1 : 0x0))
  t381 = concat(0x0, (((v7472 == 1) ? 0x1 : 0x0) & ((v7504 == 1) ? 0x1 : 0x0)))
  t382 = concat(0x0, ((((v7472 == 1) ? 0x1 : 0x0) & ((v7504 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7064)))
  t383 = zext<?>(v7524)
  t384 = (v7525 << 0x3e)
  t385 = (v7492 & v7534)
  t386 = (v7536 - v7419)
  t387 = (v7543 + v7527)
  t388 = (v7551 * v7145)
  t389 = zext<?>(v7563)
  t390 = zext<?>(v7566)
  t391 = zext<?>(v7574)
  t392 = zext<?>(v7590)
  t393 = zext<?>(v7593)
  t394 = zext<?>(v7609)
  t395 = zext<?>(v7618)
  t396 = (v7610 << 0x1f)
  t397 = (v7594 | v7626)
  t398 = concat(extract<63:8>(v7064), (extract<7:0>(v7064) + zext<?>(v7642)))
  t399 = (v7633 & v7534)
  t400 = zext<?>(v7664)
  t401 = (v7665 << 0x3e)
  t402 = (v7656 - v7419)
  t403 = (v7674 + v7667)
  t404 = (v7690 ^ v6316)
  t405 = (v7701 + v7692)
  t406 = (v7721 ^ v7717)
  t407 = (v7723 * v7717)
  t408 = (v7734 >> 0x3c)
  t409 = (v7743 >> 0x20)
  t410 = (v7745 >> (zext<64>(extract<7:0>(v7736)) & 0x3f))
  t411 = (v7682 * v7145)
  t412 = (v7752 ^ v7730)
  t413 = (v7774 * v7717)
  t414 = (v7787 ^ v7785)
  t415 = (v7789 * v7785)
  t416 = (v7800 >> 0x3c)
  t417 = (v7809 >> 0x20)
  t418 = (v7811 >> (zext<64>(extract<7:0>(v7802)) & 0x3f))
  t419 = (v7818 ^ v7796)
  t420 = (v7825 * v7785)
  t421 = (v7832 ^ v7781)
  t422 = (v7845 ^ v7843)
  t423 = (v7847 * v7843)
  t424 = (v7858 >> 0x3c)
  t425 = (v7867 >> 0x20)
  t426 = (v7869 >> (zext<64>(extract<7:0>(v7860)) & 0x3f))
  t427 = (v7883 ^ v7836)
  t428 = (v7876 ^ v7854)
  t429 = (v7892 * v7843)
  t430 = (v7899 ^ v7781)
  t431 = (v7910 ^ v7903)
  t432 = zext<?>(v7919)
  t433 = concat(extract<63:8>(v7920), ((((~(v6352) & ~(v6356)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6316)))
  t434 = (v7929 - v7931)
  t435 = zext<?>(v7942)
  t436 = (v7933 * v7943)
  t437 = (v7912 | v7885)
  t438 = concat(extract<63:8>(v7920), ((v7965 == 1) ? 0x1 : 0x0))
  t439 = concat(extract<63:8>(v7920), (((v7965 == 1) ? 0x1 : 0x0) & (((~(v6352) & ~(v6356)) == 1) ? 0x1 : 0x0)))
  t440 = (v7978 ^ v7976)
  t441 = (v7980 * v7976)
  t442 = (v7991 >> 0x3c)
  t443 = (v8000 >> 0x20)
  t444 = (v8002 >> (zext<64>(extract<7:0>(v7993)) & 0x3f))
  t445 = (v8009 ^ v7987)
  t446 = (v8016 * v7976)
  t447 = (v8023 ^ v7781)
  t448 = concat(0x0, ((v8049 == 1) ? 0x1 : 0x0))
  t449 = zext<?>(v8054)
  t450 = zext<?>(v8057)
  t451 = (v8065 ^ v6316)
  t452 = (v8074 ^ v6316)
  t453 = (v8083 ^ v6316)
  t454 = zext<?>(v8092)
  t455 = concat(extract<63:8>(v8093), ~(extract<7:0>(v6316)))
  t456 = concat(extract<63:8>(v8093), (~(extract<7:0>(v6316)) | ((v6331 == 1) ? 0x1 : 0x0)))
  t457 = zext<?>(v8105)
  t458 = zext<?>(v8108)
  t459 = (v8109 | v8058)
  t460 = (v8123 - v7719)
  t461 = (v8127 * v8116)
  t462 = (v8135 + v7719)
  t463 = (v8125 ^ v8147)
  t464 = (v8149 * v8147)
  t465 = (v8160 >> 0x3c)
  t466 = (v8169 >> 0x20)
  t467 = (v8171 >> (zext<64>(extract<7:0>(v8162)) & 0x3f))
  t468 = (v8178 ^ v8156)
  t469 = (v8185 * v8147)
  t470 = (v8192 ^ v7781)
  t471 = (v8196 - v7931)
  t472 = (v8203 - v7956)
  t473 = (v8219 + v8211)
  t474 = (v7956 + v8229)
  t475 = (v8239 + v8231)
  t476 = (v8221 * v8058)
  t477 = (v8241 + v8249)
  t478 = (v8278 * v8116)
  t479 = (v8067 + v8309)
  t480 = (v8319 - v8311)
  t481 = (v8329 + v8321)
  t482 = (v8339 + v8311)
  t483 = (v8331 * v8116)
  t484 = (v8341 + v8349)
  t485 = (v8372 - v8076)
  t486 = (v8382 + v8374)
  t487 = (v8392 + v8076)
  t488 = (v8384 * v8116)
  t489 = (v8394 + v8402)
  t490 = -(v7278)
  t491 = (v8435 + v8427)
  t492 = (v8437 * v8116)
  t493 = (v8445 + v7298)
  t494 = (v8490 + v8085)
  t495 = (v8513 + v8229)
  t496 = (v8058 | v7943)
  t497 = (v8547 * v8540)
  t498 = (v8549 + v8309)
  t499 = (v8561 + v8553)
  t500 = (v8563 + v8253)
  t501 = (v8814 * v8812)
  t502 = (v8820 >> 0x20)
  t503 = (v8829 >> 0x3c)
  t504 = (v8822 >> (zext<64>(extract<7:0>(v8831)) & 0x3f))
  t505 = (v8838 ^ v8816)
  t506 = (v8845 * v8812)
  t507 = (v8852 ^ v8806)
  t508 = (v8863 * v8856)
  t509 = (v8869 ^ v8865)
  t510 = (v8871 * v8804)
  t511 = (v8882 * v8856)
  t512 = -(v8884)
  t513 = (v8900 * v8856)
  t514 = -(v8902)
  t515 = (v8918 * v8856)
  t516 = (v8924 ^ v8806)
  t517 = (v8926 ^ v8920)
  t518 = (v8808 * v8856)
  t519 = (v8960 - v8956)
  t520 = (v9046 * v9044)
  t521 = (v9052 >> 0x20)
  t522 = (v9061 >> 0x3c)
  t523 = (v9054 >> (zext<64>(extract<7:0>(v9063)) & 0x3f))
  t524 = (v9070 ^ v9048)
  t525 = (v9079 * v9044)
  t526 = (v9086 ^ v9040)
  t527 = (v9111 * v9090)
  t528 = -(v9113)
  t529 = (v9129 * v9090)
  t530 = (v9135 ^ v9040)
  t531 = (v9137 ^ v9131)
  t532 = (v9151 * v9090)
  t533 = (v9157 - v9153)
  t534 = (v9223 * v9221)
  t535 = (v9229 >> 0x20)
  t536 = (v9238 >> 0x3c)
  t537 = (v9231 >> (zext<64>(extract<7:0>(v9240)) & 0x3f))
  t538 = (v9247 ^ v9225)
  t539 = (v9254 * v9221)
  t540 = (v9261 ^ v9219)
  t541 = (v9272 * v9265)
  t542 = (v9278 ^ v9274)
  t543 = (v9287 * v9265)
  t544 = (v9293 ^ v9289)
  t545 = (v9302 * v9265)
  t546 = (v9308 ^ v9304)
  t547 = extract<63:56>(v2048)
  t548 = extract<55:48>(v2048)
  t549 = extract<47:40>(v2048)
  t550 = extract<39:32>(v2048)
  t551 = extract<31:24>(v2048)
  t552 = extract<23:16>(v2048)
  t553 = extract<15:8>(v2048)
  t554 = extract<63:56>(v2050)
  t555 = extract<55:48>(v2050)
  t556 = extract<47:40>(v2050)
  t557 = extract<39:32>(v2050)
  t558 = extract<31:24>(v2050)
  t559 = extract<23:16>(v2050)
  t560 = extract<15:8>(v2050)
  t561 = extract<63:56>(v2054)
  t562 = extract<55:48>(v2054)
  t563 = extract<47:40>(v2054)
  t564 = extract<39:32>(v2054)
  t565 = extract<31:24>(v2054)
  t566 = extract<23:16>(v2054)
  t567 = extract<15:8>(v2054)
  t568 = extract<63:56>(v2058)
  t569 = extract<55:48>(v2058)
  t570 = extract<47:40>(v2058)
  t571 = extract<39:32>(v2058)
  t572 = extract<31:24>(v2058)
  t573 = extract<23:16>(v2058)
  t574 = extract<15:8>(v2058)
  t575 = extract<63:56>(v2056)
  t576 = extract<55:48>(v2056)
  t577 = extract<47:40>(v2056)
  t578 = extract<39:32>(v2056)
  t579 = extract<31:24>(v2056)
  t580 = extract<23:16>(v2056)
  t581 = extract<15:8>(v2056)
  t582 = extract<63:56>(v2051)
  t583 = extract<55:48>(v2051)
  t584 = extract<47:40>(v2051)
  t585 = extract<39:32>(v2051)
  t586 = extract<31:24>(v2051)
  t587 = extract<23:16>(v2051)
  t588 = extract<15:8>(v2051)
  t589 = extract<63:56>(v2053)
  t590 = extract<55:48>(v2053)
  t591 = extract<47:40>(v2053)
  t592 = extract<39:32>(v2053)
  t593 = extract<31:24>(v2053)
  t594 = extract<23:16>(v2053)
  t595 = extract<15:8>(v2053)
  t596 = extract<63:56>(v2055)
  t597 = extract<55:48>(v2055)
  t598 = extract<47:40>(v2055)
  t599 = extract<39:32>(v2055)
  t600 = extract<31:24>(v2055)
  t601 = extract<23:16>(v2055)
  t602 = extract<15:8>(v2055)
  t603 = extract<63:56>(v2057)
  t604 = extract<55:48>(v2057)
  t605 = extract<47:40>(v2057)
  t606 = extract<39:32>(v2057)
  t607 = extract<31:24>(v2057)
  t608 = extract<23:16>(v2057)
  t609 = extract<15:8>(v2057)
  t610 = extract<63:56>(v2403)
  t611 = extract<55:48>(v2403)
  t612 = extract<47:40>(v2403)
  t613 = extract<39:32>(v2403)
  t614 = extract<31:24>(v2403)
  t615 = extract<23:16>(v2403)
  t616 = extract<15:8>(v2403)
  t617 = extract<63:56>(v2059)
  t618 = extract<55:48>(v2059)
  t619 = extract<47:40>(v2059)
  t620 = extract<39:32>(v2059)
  t621 = extract<31:24>(v2059)
  t622 = extract<23:16>(v2059)
  t623 = extract<15:8>(v2059)
  t624 = extract<63:56>(v2049)
  t625 = extract<55:48>(v2049)
  t626 = extract<47:40>(v2049)
  t627 = extract<39:32>(v2049)
  t628 = extract<31:24>(v2049)
  t629 = extract<23:16>(v2049)
  t630 = extract<15:8>(v2049)
  t631 = extract<31:0>(v2902)
  t632 = extract<63:56>(v3611)
  t633 = extract<55:48>(v3611)
  t634 = extract<47:40>(v3611)
  t635 = extract<39:32>(v3611)
  t636 = extract<31:24>(v3611)
  t637 = extract<23:16>(v3611)
  t638 = extract<15:8>(v3611)
  t639 = extract<63:56>(v3630)
  t640 = extract<55:48>(v3630)
  t641 = extract<47:40>(v3630)
  t642 = extract<39:32>(v3630)
  t643 = extract<31:24>(v3630)
  t644 = extract<23:16>(v3630)
  t645 = extract<15:8>(v3630)
  t646 = (v3725 - v3732)
  t647 = (extract<31:0>(v3751) & extract<31:0>(v3672))
  t648 = extract<63:56>(v3794)
  t649 = extract<55:48>(v3794)
  t650 = extract<47:40>(v3794)
  t651 = extract<39:32>(v3794)
  t652 = extract<31:24>(v3793)
  t653 = extract<23:16>(v3793)
  t654 = extract<15:8>(v3793)
  t655 = extract<63:56>(v4082)
  t656 = extract<55:48>(v4082)
  t657 = extract<47:40>(v4082)
  t658 = extract<39:32>(v4082)
  t659 = extract<31:24>(v4082)
  t660 = extract<23:16>(v4082)
  t661 = extract<15:8>(v4082)
  t662 = (v4128 - v4135)
  t663 = (0x1 & ((v4012 == 1) ? 0x1 : 0x0))
  t664 = zext<?>(v4149)
  t665 = (extract<31:0>(v4147) & v4150)
  t666 = extract<63:56>(v4154)
  t667 = extract<55:48>(v4154)
  t668 = extract<47:40>(v4154)
  t669 = extract<39:32>(v4154)
  t670 = extract<31:24>(v4153)
  t671 = extract<23:16>(v4153)
  t672 = extract<15:8>(v4153)
  t673 = extract<63:56>(v4383)
  t674 = extract<55:48>(v4383)
  t675 = extract<47:40>(v4383)
  t676 = extract<39:32>(v4383)
  t677 = extract<31:24>(v4383)
  t678 = extract<23:16>(v4383)
  t679 = extract<15:8>(v4383)
  t680 = extract<63:56>(v4463)
  t681 = extract<55:48>(v4463)
  t682 = extract<47:40>(v4463)
  t683 = extract<39:32>(v4463)
  t684 = extract<31:24>(v4463)
  t685 = extract<23:16>(v4463)
  t686 = extract<15:8>(v4463)
  t687 = extract<63:56>(v4603)
  t688 = extract<55:48>(v4603)
  t689 = extract<47:40>(v4603)
  t690 = extract<39:32>(v4603)
  t691 = extract<31:24>(v4603)
  t692 = extract<23:16>(v4603)
  t693 = extract<15:8>(v4603)
  t694 = (v5024 - v5031)
  t695 = extract<63:56>(v5112)
  t696 = extract<55:48>(v5112)
  t697 = extract<47:40>(v5112)
  t698 = extract<39:32>(v5112)
  t699 = extract<31:24>(v5112)
  t700 = extract<23:16>(v5112)
  t701 = extract<15:8>(v5112)
  t702 = extract<63:56>(v5240)
  t703 = extract<55:48>(v5240)
  t704 = extract<47:40>(v5240)
  t705 = extract<39:32>(v5240)
  t706 = extract<31:24>(v5240)
  t707 = extract<23:16>(v5240)
  t708 = extract<15:8>(v5240)
  t709 = extract<63:56>(v5466)
  t710 = extract<55:48>(v5466)
  t711 = extract<47:40>(v5466)
  t712 = extract<39:32>(v5466)
  t713 = extract<31:24>(v5466)
  t714 = extract<23:16>(v5466)
  t715 = extract<15:8>(v5466)
  t716 = extract<63:56>(v5420)
  t717 = extract<55:48>(v5420)
  t718 = extract<47:40>(v5420)
  t719 = extract<39:32>(v5420)
  t720 = extract<31:24>(v5420)
  t721 = extract<23:16>(v5420)
  t722 = extract<15:8>(v5420)
  t723 = ((((v5462 == 0) ? 0x1 : 0x0) | 0x1) & 0x63)
  t724 = zext<?>(v5517)
  t725 = extract<63:56>(v5546)
  t726 = extract<55:48>(v5546)
  t727 = extract<47:40>(v5546)
  t728 = extract<39:32>(v5546)
  t729 = extract<31:24>(v5546)
  t730 = extract<23:16>(v5546)
  t731 = extract<15:8>(v5546)
  t732 = extract<63:56>(v5989)
  t733 = extract<55:48>(v5989)
  t734 = extract<47:40>(v5989)
  t735 = extract<39:32>(v5989)
  t736 = extract<31:24>(v5989)
  t737 = extract<23:16>(v5989)
  t738 = extract<15:8>(v5989)
  t739 = extract<63:56>(v6122)
  t740 = extract<55:48>(v6122)
  t741 = extract<47:40>(v6122)
  t742 = extract<39:32>(v6122)
  t743 = extract<31:24>(v6122)
  t744 = extract<23:16>(v6122)
  t745 = extract<15:8>(v6122)
  t746 = extract<63:56>(v6233)
  t747 = extract<55:48>(v6233)
  t748 = extract<47:40>(v6233)
  t749 = extract<39:32>(v6233)
  t750 = extract<31:24>(v6233)
  t751 = extract<23:16>(v6233)
  t752 = extract<15:8>(v6233)
  t753 = extract<63:56>(v6260)
  t754 = extract<55:48>(v6260)
  t755 = extract<47:40>(v6260)
  t756 = extract<39:32>(v6260)
  t757 = extract<31:24>(v6260)
  t758 = extract<23:16>(v6260)
  t759 = extract<15:8>(v6260)
  t760 = extract<63:56>(v6273)
  t761 = extract<55:48>(v6273)
  t762 = extract<47:40>(v6273)
  t763 = extract<39:32>(v6273)
  t764 = extract<31:24>(v6273)
  t765 = extract<23:16>(v6273)
  t766 = extract<15:8>(v6273)
  t767 = extract<63:56>(v6286)
  t768 = extract<55:48>(v6286)
  t769 = extract<47:40>(v6286)
  t770 = extract<39:32>(v6286)
  t771 = extract<31:24>(v6286)
  t772 = extract<23:16>(v6286)
  t773 = extract<15:8>(v6286)
  t774 = (v6316 - v6327)
  t775 = ((v6331 == 1) ? 0x1 : 0x0)
  t776 = (v6316 - v6341)
  t777 = extract<63:56>(v6433)
  t778 = extract<55:48>(v6433)
  t779 = extract<47:40>(v6433)
  t780 = extract<39:32>(v6433)
  t781 = extract<31:24>(v6433)
  t782 = extract<23:16>(v6433)
  t783 = extract<15:8>(v6433)
  t784 = extract<63:56>(v6461)
  t785 = extract<55:48>(v6461)
  t786 = extract<47:40>(v6461)
  t787 = extract<39:32>(v6461)
  t788 = extract<31:24>(v6461)
  t789 = extract<23:16>(v6461)
  t790 = extract<15:8>(v6461)
  t791 = extract<63:56>(v6425)
  t792 = extract<55:48>(v6425)
  t793 = extract<47:40>(v6425)
  t794 = extract<39:32>(v6425)
  t795 = extract<31:24>(v6425)
  t796 = extract<23:16>(v6425)
  t797 = extract<15:8>(v6425)
  t798 = (v6818 - v6825)
  t799 = (extract<31:0>(v6837) & extract<31:0>(v6767))
  t800 = extract<63:56>(v6847)
  t801 = extract<55:48>(v6847)
  t802 = extract<47:40>(v6847)
  t803 = extract<39:32>(v6847)
  t804 = extract<31:24>(v6847)
  t805 = extract<23:16>(v6847)
  t806 = extract<15:8>(v6847)
  t807 = extract<63:56>(v6940)
  t808 = extract<55:48>(v6940)
  t809 = extract<47:40>(v6940)
  t810 = extract<39:32>(v6940)
  t811 = extract<31:24>(v6940)
  t812 = extract<23:16>(v6940)
  t813 = extract<15:8>(v6940)
  t814 = extract<31:0>(v6301)
  t815 = (v6961 & 0x7fffffff)
  t816 = extract<31:0>((0x38 + v6301))
  t817 = (v6972 & 0x7fffffff)
  t818 = extract<31:0>(v6985)
  t819 = (v6992 & 0x7fffffff)
  t820 = (v6975 - v6964)
  t821 = (v7011 + zext<?>(v7005))
  t822 = (v7014 & 0x7fffffff)
  t823 = (v7054 - v6995)
  t824 = extract<31:0>(v7064)
  t825 = (extract<7:0>(v7064) + zext<?>(v7073))
  t826 = zext<?>(v7090)
  t827 = extract<31:0>((0x28 + v6301))
  t828 = (v7151 & 0x7fffffff)
  t829 = (v7154 - v6964)
  t830 = (v7170 + zext<?>(v7164))
  t831 = (v7173 & 0x7fffffff)
  t832 = (v7198 - v6995)
  t833 = extract<63:56>(v7137)
  t834 = extract<55:48>(v7137)
  t835 = extract<47:40>(v7137)
  t836 = extract<39:32>(v7137)
  t837 = extract<31:24>(v7137)
  t838 = extract<23:16>(v7137)
  t839 = extract<15:8>(v7137)
  t840 = (extract<7:0>(v7064) + zext<?>(v7208))
  t841 = zext<?>(v7236)
  t842 = extract<63:56>(v7278)
  t843 = extract<55:48>(v7278)
  t844 = extract<47:40>(v7278)
  t845 = extract<39:32>(v7278)
  t846 = extract<31:24>(v7278)
  t847 = extract<23:16>(v7278)
  t848 = extract<15:8>(v7278)
  t849 = extract<63:56>(v7298)
  t850 = extract<55:48>(v7298)
  t851 = extract<47:40>(v7298)
  t852 = extract<39:32>(v7298)
  t853 = extract<31:24>(v7298)
  t854 = extract<23:16>(v7298)
  t855 = extract<15:8>(v7298)
  t856 = extract<31:0>((0x30 + v6301))
  t857 = (v7330 & 0x7fffffff)
  t858 = (v7333 - 0x30)
  t859 = extract<31:0>((v7356 + v6985))
  t860 = (v7358 & 0x7fffffff)
  t861 = ((((v7350 == 1) ? 0x1 : 0x0) & ((v7382 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7064))
  t862 = zext<?>(v7401)
  t863 = extract<63:56>(v7317)
  t864 = extract<55:48>(v7317)
  t865 = extract<47:40>(v7317)
  t866 = extract<39:32>(v7317)
  t867 = extract<31:24>(v7317)
  t868 = extract<23:16>(v7317)
  t869 = extract<15:8>(v7317)
  t870 = extract<31:0>((0x20 + v6301))
  t871 = (v7452 & 0x7fffffff)
  t872 = (v7455 - 0x20)
  t873 = extract<31:0>((v7478 + v6985))
  t874 = (v7480 & 0x7fffffff)
  t875 = ((((v7472 == 1) ? 0x1 : 0x0) & ((v7504 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7064))
  t876 = zext<?>(v7523)
  t877 = extract<31:0>(v6316)
  t878 = (v7563 ^ 0xfeb70cb3)
  t879 = (v7566 + 0x34004a92)
  t880 = extract<31:24>(v7574)
  t881 = extract<23:16>(v7574)
  t882 = extract<15:8>(v7574)
  t883 = extract<7:0>(v7574)
  t884 = extract<31:0>((0x8 + v6301))
  t885 = (v7590 & 0x7fffffff)
  t886 = (v7593 - v6964)
  t887 = (extract<31:0>(v6985) + zext<?>(v7603))
  t888 = (0x7fffffff & v7609)
  t889 = (v7618 - v6995)
  t890 = (extract<7:0>(v7064) + zext<?>(v7642))
  t891 = zext<?>(v7663)
  t892 = extract<63:56>(v7709)
  t893 = extract<55:48>(v7709)
  t894 = extract<47:40>(v7709)
  t895 = extract<39:32>(v7709)
  t896 = extract<31:24>(v7709)
  t897 = extract<23:16>(v7709)
  t898 = extract<15:8>(v7709)
  t899 = extract<31:0>(v7145)
  t900 = ((((~(v6352) & ~(v6356)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6316))
  t901 = zext<?>(v7941)
  t902 = extract<63:56>(v7943)
  t903 = extract<55:48>(v7943)
  t904 = extract<47:40>(v7943)
  t905 = extract<39:32>(v7943)
  t906 = extract<31:24>(v7942)
  t907 = extract<23:16>(v7942)
  t908 = extract<15:8>(v7942)
  t909 = (v8027 - v8034)
  t910 = (((v7965 == 1) ? 0x1 : 0x0) & (((~(v6352) & ~(v6356)) == 1) ? 0x1 : 0x0))
  t911 = zext<?>(v8053)
  t912 = (extract<31:0>(v8051) & v8054)
  t913 = (~(extract<7:0>(v6316)) | ((v6331 == 1) ? 0x1 : 0x0))
  t914 = zext<?>(v8104)
  t915 = (v8105 & 0x1)
  t916 = extract<63:56>(v8253)
  t917 = extract<55:48>(v8253)
  t918 = extract<47:40>(v8253)
  t919 = extract<39:32>(v8253)
  t920 = extract<31:24>(v8253)
  t921 = extract<23:16>(v8253)
  t922 = extract<15:8>(v8253)
  t923 = extract<63:56>(v8290)
  t924 = extract<55:48>(v8290)
  t925 = extract<47:40>(v8290)
  t926 = extract<39:32>(v8290)
  t927 = extract<31:24>(v8290)
  t928 = extract<23:16>(v8290)
  t929 = extract<15:8>(v8290)
  t930 = extract<63:56>(v8353)
  t931 = extract<55:48>(v8353)
  t932 = extract<47:40>(v8353)
  t933 = extract<39:32>(v8353)
  t934 = extract<31:24>(v8353)
  t935 = extract<23:16>(v8353)
  t936 = extract<15:8>(v8353)
  t937 = extract<63:56>(v8406)
  t938 = extract<55:48>(v8406)
  t939 = extract<47:40>(v8406)
  t940 = extract<39:32>(v8406)
  t941 = extract<31:24>(v8406)
  t942 = extract<23:16>(v8406)
  t943 = extract<15:8>(v8406)
  t944 = extract<63:56>(v8449)
  t945 = extract<55:48>(v8449)
  t946 = extract<47:40>(v8449)
  t947 = extract<39:32>(v8449)
  t948 = extract<31:24>(v8449)
  t949 = extract<23:16>(v8449)
  t950 = extract<15:8>(v8449)
  t951 = extract<63:56>(v8139)
  t952 = extract<55:48>(v8139)
  t953 = extract<47:40>(v8139)
  t954 = extract<39:32>(v8139)
  t955 = extract<31:24>(v8139)
  t956 = extract<23:16>(v8139)
  t957 = extract<15:8>(v8139)
  t958 = extract<63:56>(v8492)
  t959 = extract<55:48>(v8492)
  t960 = extract<47:40>(v8492)
  t961 = extract<39:32>(v8492)
  t962 = extract<31:24>(v8492)
  t963 = extract<23:16>(v8492)
  t964 = extract<15:8>(v8492)
  t965 = extract<63:56>(v8521)
  t966 = extract<55:48>(v8521)
  t967 = extract<47:40>(v8521)
  t968 = extract<39:32>(v8521)
  t969 = extract<31:24>(v8521)
  t970 = extract<23:16>(v8521)
  t971 = extract<15:8>(v8521)
  t972 = extract<63:56>(v8641)
  t973 = extract<55:48>(v8641)
  t974 = extract<47:40>(v8641)
  t975 = extract<39:32>(v8641)
  t976 = extract<31:24>(v8641)
  t977 = extract<23:16>(v8641)
  t978 = extract<15:8>(v8641)
  t979 = extract<63:56>(v8617)
  t980 = extract<55:48>(v8617)
  t981 = extract<47:40>(v8617)
  t982 = extract<39:32>(v8617)
  t983 = extract<31:24>(v8617)
  t984 = extract<23:16>(v8617)
  t985 = extract<15:8>(v8617)
  t986 = extract<63:56>(v8639)
  t987 = extract<55:48>(v8639)
  t988 = extract<47:40>(v8639)
  t989 = extract<39:32>(v8639)
  t990 = extract<31:24>(v8639)
  t991 = extract<23:16>(v8639)
  t992 = extract<15:8>(v8639)
  t993 = extract<63:56>(v8625)
  t994 = extract<55:48>(v8625)
  t995 = extract<47:40>(v8625)
  t996 = extract<39:32>(v8625)
  t997 = extract<31:24>(v8625)
  t998 = extract<23:16>(v8625)
  t999 = extract<15:8>(v8625)
  t1000 = extract<63:56>(v8657)
  t1001 = extract<55:48>(v8657)
  t1002 = extract<47:40>(v8657)
  t1003 = extract<39:32>(v8657)
  t1004 = extract<31:24>(v8657)
  t1005 = extract<23:16>(v8657)
  t1006 = extract<15:8>(v8657)
  t1007 = extract<63:56>(v8647)
  t1008 = extract<55:48>(v8647)
  t1009 = extract<47:40>(v8647)
  t1010 = extract<39:32>(v8647)
  t1011 = extract<31:24>(v8647)
  t1012 = extract<23:16>(v8647)
  t1013 = extract<15:8>(v8647)
  t1014 = extract<63:56>(v8655)
  t1015 = extract<55:48>(v8655)
  t1016 = extract<47:40>(v8655)
  t1017 = extract<39:32>(v8655)
  t1018 = extract<31:24>(v8655)
  t1019 = extract<23:16>(v8655)
  t1020 = extract<15:8>(v8655)
  t1021 = extract<63:56>(v8661)
  t1022 = extract<55:48>(v8661)
  t1023 = extract<47:40>(v8661)
  t1024 = extract<39:32>(v8661)
  t1025 = extract<31:24>(v8661)
  t1026 = extract<23:16>(v8661)
  t1027 = extract<15:8>(v8661)
  t1028 = extract<63:56>(v8878)
  t1029 = extract<55:48>(v8878)
  t1030 = extract<47:40>(v8878)
  t1031 = extract<39:32>(v8878)
  t1032 = extract<31:24>(v8878)
  t1033 = extract<23:16>(v8878)
  t1034 = extract<15:8>(v8878)
  t1035 = extract<63:56>(v8789)
  t1036 = extract<55:48>(v8789)
  t1037 = extract<47:40>(v8789)
  t1038 = extract<39:32>(v8789)
  t1039 = extract<31:24>(v8789)
  t1040 = extract<23:16>(v8789)
  t1041 = extract<15:8>(v8789)
  t1042 = extract<63:56>(v8787)
  t1043 = extract<55:48>(v8787)
  t1044 = extract<47:40>(v8787)
  t1045 = extract<39:32>(v8787)
  t1046 = extract<31:24>(v8787)
  t1047 = extract<23:16>(v8787)
  t1048 = extract<15:8>(v8787)
  t1049 = extract<63:56>(v8806)
  t1050 = extract<55:48>(v8806)
  t1051 = extract<47:40>(v8806)
  t1052 = extract<39:32>(v8806)
  t1053 = extract<31:24>(v8806)
  t1054 = extract<23:16>(v8806)
  t1055 = extract<15:8>(v8806)
  t1056 = extract<63:56>(v9040)
  t1057 = extract<55:48>(v9040)
  t1058 = extract<47:40>(v9040)
  t1059 = extract<39:32>(v9040)
  t1060 = extract<31:24>(v9040)
  t1061 = extract<23:16>(v9040)
  t1062 = extract<15:8>(v9040)
  t1063 = extract<63:56>(v9090)
  t1064 = extract<55:48>(v9090)
  t1065 = extract<47:40>(v9090)
  t1066 = extract<39:32>(v9090)
  t1067 = extract<31:24>(v9090)
  t1068 = extract<23:16>(v9090)
  t1069 = extract<15:8>(v9090)
  t1070 = (v9295 & v9280)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b1878: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14184314a: mov rbp, rsp
    rbp = v2770;

    // 0x141843154: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14184315c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141843164: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14184318b: mov r8, rdx
    r8 = v2824;

    // 0x14184318e: mov rdx, rsi
    rdx = v2794;

    // 0x141843191: mov r9, rsi
    r9 = v2794;

    // 0x1418431b7: imul rsi, r8
    rsi = v2867;

    // 0x1418431bb: mov r15, r8
    r15 = v2826;

    // 0x1418431cf: setb bl
    rbx = t1;

    // 0x1418431e9: mov r14, r8
    r14 = v2925;

    // 0x1418431fa: mov r8, rcx
    r8 = v2948;

    // 0x14184323f: sub r8, rdi
    r8 = v3029;

    // 0x141843256: add rax, rdi
    rax = v3059;

    // 0x141843259: add rax, rdx
    rax = v3067;

    // 0x141843289: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141843295: imul rdi, r15
    rdi = v3119;

    // 0x1418432c4: add rdx, r8
    rdx = v3199;

    // 0x1418432d8: mov r15, r10
    r15 = v2796;

    // 0x1418432f5: mov ecx, ebx
    rcx = t2;

    // 0x1418432f7: or cl, r14b
    rcx = t3;

    // 0x1418432fe: imul r8, rsi
    r8 = v3262;

    // 0x141843302: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141843314: mov r10, rcx
    r10 = v3286;

    // 0x141843317: mov rdx, rcx
    rdx = v3286;

    // 0x14184331a: xor r10, rsi
    r10 = t4;

    // 0x14184331d: imul r10, rsi
    r10 = t5;

    // 0x141843321: mov rcx, r10
    rcx = v3301;

    // 0x141843324: shr rcx, 0x3c
    rcx = t6;

    // 0x141843328: mov rdi, r10
    rdi = v3301;

    // 0x14184332b: shr rdi, 0x20
    rdi = t7;

    // 0x14184332f: shr rdi, cl
    rdi = t8;

    // 0x14184333c: xor rdi, r10
    rdi = t9;

    // 0x14184333f: imul rdi, rsi
    rdi = t10;

    // 0x14184334d: mov r8, rdx
    r8 = v3292;

    // 0x141843350: xor r8, rsi
    r8 = t11;

    // 0x141843353: imul r8, rsi
    r8 = t12;

    // 0x141843357: mov rcx, r8
    rcx = v3379;

    // 0x14184335a: shr rcx, 0x3c
    rcx = t13;

    // 0x14184335e: mov r9, r8
    r9 = v3379;

    // 0x141843361: shr r9, 0x20
    r9 = t14;

    // 0x141843365: shr r9, cl
    r9 = t15;

    // 0x141843372: mov r11, rdx
    r11 = v3292;

    // 0x141843375: xor r11, r10
    r11 = t16;

    // 0x141843378: imul r11, r10
    r11 = t17;

    // 0x14184337c: mov rcx, r11
    rcx = v3419;

    // 0x14184337f: shr rcx, 0x3c
    rcx = t18;

    // 0x141843383: mov rbx, r11
    rbx = v3419;

    // 0x141843386: shr rbx, 0x20
    rbx = t19;

    // 0x14184338a: shr rbx, cl
    rbx = t20;

    // 0x14184338d: xor r9, r8
    r9 = t21;

    // 0x141843390: imul r9, rsi
    r9 = t22;

    // 0x141843394: mov r13, r9
    r13 = v3455;

    // 0x141843397: xor rbx, r11
    rbx = t23;

    // 0x14184339a: imul rbx, r10
    rbx = t24;

    // 0x14184339e: xor rbx, rdi
    rbx = t25;

    // 0x1418433ab: xor r8, rbx
    r8 = t26;

    // 0x1418433b8: mov r10, rdx
    r10 = v3292;

    // 0x1418433bb: xor r10, rsi
    r10 = t27;

    // 0x1418433be: imul r10, rsi
    r10 = t28;

    // 0x1418433c2: mov rcx, r10
    rcx = v3499;

    // 0x1418433c5: shr rcx, 0x3c
    rcx = t29;

    // 0x1418433c9: mov r11, r10
    r11 = v3499;

    // 0x1418433cc: shr r11, 0x20
    r11 = t30;

    // 0x1418433d0: shr r11, cl
    r11 = t31;

    // 0x1418433d3: xor r11, r10
    r11 = t32;

    // 0x1418433d6: imul r11, rsi
    r11 = t33;

    // 0x1418433da: xor r11, rdi
    r11 = t34;

    // 0x1418433e7: xor rcx, r11
    rcx = t35;

    // 0x1418433f4: mov r9, r15
    r9 = v3231;

    // 0x141843419: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14184341e: add rsi, r10
    rsi = t36;

    // 0x141843428: xor r13, rdi
    r13 = t37;

    // 0x14184343c: add rsi, r13
    rsi = t38;

    // 0x141843441: or rcx, r8
    rcx = t39;

    // 0x141843444: sete bl
    rbx = t40;

    // 0x141843451: mov r11, rdx
    r11 = v3292;

    // 0x141843454: xor r11, r8
    r11 = t41;

    // 0x141843457: imul r11, r8
    r11 = t42;

    // 0x14184345b: mov rcx, r11
    rcx = v3685;

    // 0x14184345e: shr rcx, 0x3c
    rcx = t43;

    // 0x141843462: mov r15, r11
    r15 = v3685;

    // 0x141843465: shr r15, 0x20
    r15 = t44;

    // 0x141843469: shr r15, cl
    r15 = t45;

    // 0x14184346c: xor r15, r11
    r15 = t46;

    // 0x14184346f: imul r15, r8
    r15 = t47;

    // 0x141843473: xor r15, rdi
    r15 = t48;

    // 0x141843485: sete dil
    rdi = t49;

    // 0x141843489: mov r10, rdi
    r10 = v3749;

    // 0x141843496: mov r11, rdx
    r11 = v3292;

    // 0x141843499: xor r11, rdi
    r11 = t50;

    // 0x14184349c: imul r11, rdi
    r11 = t51;

    // 0x1418434a0: mov rcx, r11
    rcx = v3764;

    // 0x1418434a3: shr rcx, 0x3c
    rcx = t52;

    // 0x1418434a7: mov r8, r11
    r8 = v3764;

    // 0x1418434aa: shr r8, 0x20
    r8 = t53;

    // 0x1418434ae: shr r8, cl
    r8 = t54;

    // 0x1418434b1: and r10d, ebx
    r10 = t55;

    // 0x1418434bb: xor r8, r11
    r8 = t56;

    // 0x1418434be: imul r8, rdi
    r8 = t57;

    // 0x1418434cc: mov rbx, rdx
    rbx = v3292;

    // 0x1418434cf: xor rbx, r11
    rbx = t58;

    // 0x1418434d2: imul rbx, r11
    rbx = t59;

    // 0x1418434d6: mov rcx, rbx
    rcx = v3834;

    // 0x1418434d9: shr rcx, 0x3c
    rcx = t60;

    // 0x1418434dd: mov rdi, rbx
    rdi = v3834;

    // 0x1418434e0: shr rdi, 0x20
    rdi = t61;

    // 0x1418434e4: shr rdi, cl
    rdi = t62;

    // 0x1418434e7: xor rdi, rbx
    rdi = t63;

    // 0x1418434ea: imul rdi, r11
    rdi = t64;

    // 0x1418434ee: xor r8, rdi
    r8 = t65;

    // 0x1418434fb: mov rbx, rdx
    rbx = v3292;

    // 0x1418434fe: mov r14, rdx
    r14 = v3292;

    // 0x141843501: xor rbx, r11
    rbx = t66;

    // 0x141843504: imul rbx, r11
    rbx = t67;

    // 0x141843508: mov rcx, rbx
    rcx = v3894;

    // 0x14184350b: shr rcx, 0x3c
    rcx = t68;

    // 0x14184350f: mov r15, rbx
    r15 = v3894;

    // 0x141843512: shr r15, 0x20
    r15 = t69;

    // 0x141843516: shr r15, cl
    r15 = t70;

    // 0x141843523: xor rcx, r8
    rcx = t71;

    // 0x141843526: xor r15, rbx
    r15 = t72;

    // 0x141843529: imul r15, r11
    r15 = t73;

    // 0x14184352d: xor r15, rdi
    r15 = t74;

    // 0x14184353a: xor r11, r15
    r11 = t75;

    // 0x14184353d: imul rsi, r10
    rsi = t76;

    // 0x141843544: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2826;

    // 0x14184355c: sub r8, rsi
    r8 = t77;

    // 0x14184355f: add r8, 0x6f31a
    r8 = t78;

    // 0x141843566: imul r8, r10
    r8 = v3995;

    // 0x14184356a: or r11, rcx
    r11 = t79;

    // 0x14184356d: sete bl
    rbx = t80;

    // 0x14184357a: mov r9, r14
    r9 = v3885;

    // 0x14184357d: xor r9, r15
    r9 = t81;

    // 0x141843580: imul r9, r15
    r9 = t82;

    // 0x141843584: mov rcx, r9
    rcx = v4027;

    // 0x141843587: shr rcx, 0x3c
    rcx = t83;

    // 0x14184358b: mov r13, r9
    r13 = v4027;

    // 0x14184358e: shr r13, 0x20
    r13 = t84;

    // 0x141843592: shr r13, cl
    r13 = t85;

    // 0x141843599: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1418435a1: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1418435a9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1418435c2: mov r10, qword ptr [rbp - 8]
    r10 = v3203;

    // 0x1418435ca: xor r13, r9
    r13 = t86;

    // 0x1418435cd: imul r13, r15
    r13 = t87;

    // 0x1418435d1: and dl, bl
    rdx = t88;

    // 0x1418435d3: xor r13, rdi
    r13 = t89;

    // 0x1418435e8: sete cl
    rcx = t90;

    // 0x1418435eb: movzx eax, dl
    rax = t91;

    // 0x1418435ee: and ecx, eax
    rcx = t92;

    // 0x1418435f0: mov rbx, rcx
    rbx = v4154;

    // 0x141843601: mov rdx, r14
    rdx = v3885;

    // 0x141843604: mov r10, r14
    r10 = v3885;

    // 0x141843607: xor rdx, rax
    rdx = t93;

    // 0x14184360a: imul rdx, rax
    rdx = t94;

    // 0x14184360e: mov rcx, rdx
    rcx = v4187;

    // 0x141843611: shr rcx, 0x3c
    rcx = t95;

    // 0x141843615: mov r9, rdx
    r9 = v4187;

    // 0x141843618: shr r9, 0x20
    r9 = t96;

    // 0x14184361c: shr r9, cl
    r9 = t97;

    // 0x14184361f: xor r9, rdx
    r9 = t98;

    // 0x141843622: imul r9, rax
    r9 = t99;

    // 0x141843626: xor r9, rdi
    r9 = t100;

    // 0x141843629: add r8, rsi
    r8 = t101;

    // 0x14184362c: sub r9, r8
    r9 = t102;

    // 0x141843639: add r14, r9
    r14 = t103;

    // 0x14184363c: imul r14, rbx
    r14 = t104;

    // 0x141843640: add r14, r8
    r14 = t105;

    // 0x14184364d: mov r8, r11
    r8 = v4080;

    // 0x141843650: xor r8, rdi
    r8 = t106;

    // 0x141843653: imul r8, rdi
    r8 = t107;

    // 0x141843657: mov rcx, r8
    rcx = v4283;

    // 0x14184365a: shr rcx, 0x3c
    rcx = t108;

    // 0x14184365e: mov rdx, r8
    rdx = v4283;

    // 0x141843661: shr rdx, 0x20
    rdx = t109;

    // 0x141843665: shr rdx, cl
    rdx = t110;

    // 0x141843672: mov rbx, r11
    rbx = v4080;

    // 0x141843675: xor rbx, r9
    rbx = t111;

    // 0x141843678: imul rbx, r9
    rbx = t112;

    // 0x14184367c: mov rcx, rbx
    rcx = v4323;

    // 0x14184367f: shr rcx, 0x3c
    rcx = t113;

    // 0x141843683: mov rsi, rbx
    rsi = v4323;

    // 0x141843686: shr rsi, 0x20
    rsi = t114;

    // 0x14184368a: shr rsi, cl
    rsi = t115;

    // 0x14184368d: xor rdx, r8
    rdx = t116;

    // 0x141843690: imul rdx, rdi
    rdx = t117;

    // 0x141843694: xor rsi, rbx
    rsi = t118;

    // 0x141843697: imul rsi, r9
    rsi = t119;

    // 0x14184369b: xor rdx, rsi
    rdx = t120;

    // 0x1418436a8: xor rax, rdx
    rax = t121;

    // 0x1418436ab: mov r9, rax
    r9 = v4383;

    // 0x1418436bf: mov rdi, r11
    rdi = v4080;

    // 0x1418436c2: xor rdi, rdx
    rdi = t122;

    // 0x1418436c5: imul rdi, rdx
    rdi = t123;

    // 0x1418436c9: mov rcx, rdi
    rcx = v4414;

    // 0x1418436cc: shr rcx, 0x3c
    rcx = t124;

    // 0x1418436d0: mov r8, rdi
    r8 = v4414;

    // 0x1418436d3: shr r8, 0x20
    r8 = t125;

    // 0x1418436d7: shr r8, cl
    r8 = t126;

    // 0x1418436da: xor r8, rdi
    r8 = t127;

    // 0x1418436dd: imul r8, rdx
    r8 = t128;

    // 0x1418436e1: xor r8, rsi
    r8 = t129;

    // 0x1418436ee: xor rax, r8
    rax = t130;

    // 0x1418436f1: mov rdi, rax
    rdi = v4463;

    // 0x1418436f8: mov rax, qword ptr [rbp - 0x20]
    rax = v3231;

    // 0x1418436fe: mov rax, qword ptr [rbp - 0x10]
    rax = v2925;

    // 0x14184370e: sub rdx, r14
    rdx = t131;

    // 0x141843718: mov r13, rdx
    r13 = v4498;

    // 0x14184371f: mov rcx, r9
    rcx = v4390;

    // 0x141843722: or rcx, rdi
    rcx = t132;

    // 0x141843725: sete bl
    rbx = t133;

    // 0x141843728: and bl, al
    rbx = t134;

    // 0x141843734: mov r8, r11
    r8 = v4080;

    // 0x141843737: xor r8, rdi
    r8 = t135;

    // 0x14184373a: imul r8, rdi
    r8 = t136;

    // 0x14184373e: mov rcx, r8
    rcx = v4554;

    // 0x141843741: shr rcx, 0x3c
    rcx = t137;

    // 0x141843745: mov r9, r8
    r9 = v4554;

    // 0x141843748: shr r9, 0x20
    r9 = t138;

    // 0x14184374c: shr r9, cl
    r9 = t139;

    // 0x14184374f: xor r9, r8
    r9 = t140;

    // 0x141843752: imul r9, rdi
    r9 = t141;

    // 0x141843756: xor r9, rsi
    r9 = t142;

    // 0x141843763: xor rax, r9
    rax = t143;

    // 0x14184376f: sete al
    rax = t144;

    // 0x141843777: mov rdi, rax
    rdi = v4627;

    // 0x141843788: xor r11, r9
    r11 = t145;

    // 0x14184378b: imul r11, r9
    r11 = t146;

    // 0x14184378f: mov rcx, r11
    rcx = v4656;

    // 0x141843792: shr rcx, 0x3c
    rcx = t147;

    // 0x141843796: mov r8, r11
    r8 = v4656;

    // 0x141843799: shr r8, 0x20
    r8 = t148;

    // 0x14184379d: shr r8, cl
    r8 = t149;

    // 0x1418437a0: xor r8, r11
    r8 = t150;

    // 0x1418437a3: imul r8, r9
    r8 = t151;

    // 0x1418437a7: xor r8, rsi
    r8 = t152;

    // 0x1418437aa: mov rcx, r8
    rcx = v4696;

    // 0x1418437ad: sub rcx, r14
    rcx = t153;

    // 0x1418437b0: sub rcx, r13
    rcx = v4705;

    // 0x1418437bd: add r12, rcx
    r12 = t154;

    // 0x1418437ca: mov r9, r10
    r9 = v4178;

    // 0x1418437cd: xor r9, r15
    r9 = t155;

    // 0x1418437d0: imul r9, r15
    r9 = t156;

    // 0x1418437d4: mov rcx, r9
    rcx = v4742;

    // 0x1418437d7: shr rcx, 0x3c
    rcx = t157;

    // 0x1418437db: mov rsi, r9
    rsi = v4742;

    // 0x1418437de: shr rsi, 0x20
    rsi = t158;

    // 0x1418437e2: shr rsi, cl
    rsi = t159;

    // 0x1418437e5: xor rsi, r9
    rsi = t160;

    // 0x1418437f2: mov rbx, r10
    rbx = v4178;

    // 0x1418437f5: xor rbx, r9
    rbx = t161;

    // 0x1418437f8: imul rbx, r9
    rbx = t162;

    // 0x1418437fc: mov rcx, rbx
    rcx = v4789;

    // 0x1418437ff: shr rcx, 0x3c
    rcx = t163;

    // 0x141843803: mov rax, rbx
    rax = v4789;

    // 0x141843806: shr rax, 0x20
    rax = t164;

    // 0x14184380a: shr rax, cl
    rax = t165;

    // 0x14184380d: imul rsi, r15
    rsi = t166;

    // 0x141843811: xor rax, rbx
    rax = t167;

    // 0x141843814: imul rax, r9
    rax = t168;

    // 0x141843818: xor rsi, rax
    rsi = t169;

    // 0x141843825: mov rbx, r10
    rbx = v4178;

    // 0x141843828: xor rbx, r9
    rbx = t170;

    // 0x14184382b: imul rbx, r9
    rbx = t171;

    // 0x14184382f: mov rcx, rbx
    rcx = v4851;

    // 0x141843832: shr rcx, 0x3c
    rcx = t172;

    // 0x141843836: mov r15, rbx
    r15 = v4851;

    // 0x141843839: shr r15, 0x20
    r15 = t173;

    // 0x14184383d: shr r15, cl
    r15 = t174;

    // 0x14184384a: xor rcx, rsi
    rcx = t175;

    // 0x14184384d: xor r15, rbx
    r15 = t176;

    // 0x141843850: imul r15, r9
    r15 = t177;

    // 0x141843854: xor r15, rax
    r15 = t178;

    // 0x141843861: xor rsi, r15
    rsi = t179;

    // 0x141843868: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3231;

    // 0x14184386e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3010;

    // 0x141843875: sub rdx, r13
    rdx = v4498;

    // 0x141843878: sub rdx, r12
    rdx = v4933;

    // 0x141843883: mov r11, r9
    r11 = v4949;

    // 0x141843886: or rsi, rcx
    rsi = t180;

    // 0x141843889: sete r15b
    r15 = t181;

    // 0x141843897: mov r9, r10
    r9 = v4178;

    // 0x14184389a: xor r9, rsi
    r9 = t182;

    // 0x14184389d: imul r9, rsi
    r9 = t183;

    // 0x1418438a1: mov rcx, r9
    rcx = v4977;

    // 0x1418438a4: shr rcx, 0x3c
    rcx = t184;

    // 0x1418438a8: mov rbx, r9
    rbx = v4977;

    // 0x1418438ab: shr rbx, 0x20
    rbx = t185;

    // 0x1418438af: shr rbx, cl
    rbx = t186;

    // 0x1418438b2: and r15b, dil
    r15 = t187;

    // 0x1418438b5: xor rbx, r9
    rbx = t188;

    // 0x1418438b8: imul rbx, rsi
    rbx = t189;

    // 0x1418438bc: xor rbx, rax
    rbx = t190;

    // 0x1418438ce: sete sil
    rsi = t191;

    // 0x1418438d2: mov rbx, rsi
    rbx = v5048;

    // 0x1418438df: mov rsi, r10
    rsi = v4178;

    // 0x1418438e2: xor rsi, r9
    rsi = t192;

    // 0x1418438e5: imul rsi, r9
    rsi = t193;

    // 0x1418438e9: mov rcx, rsi
    rcx = v5063;

    // 0x1418438ec: shr rcx, 0x3c
    rcx = t194;

    // 0x1418438f0: mov rdi, rsi
    rdi = v5063;

    // 0x1418438f3: shr rdi, 0x20
    rdi = t195;

    // 0x1418438f7: shr rdi, cl
    rdi = t196;

    // 0x141843900: xor rdi, rsi
    rdi = t197;

    // 0x141843903: imul rdi, r9
    rdi = t198;

    // 0x141843907: xor rdi, rax
    rdi = t199;

    // 0x14184390e: mov rax, rdi
    rax = v5112;

    // 0x141843911: sub rax, r14
    rax = t200;

    // 0x141843914: sub rax, r13
    rax = v5132;

    // 0x141843917: sub rax, r12
    rax = v5140;

    // 0x14184391a: sub rax, rdx
    rax = v5148;

    // 0x141843927: add rcx, rax
    rcx = t201;

    // 0x14184392a: add r14, qword ptr [rbp - 0x50]
    r14 = t202;

    // 0x14184392e: add r14, r13
    r14 = v5174;

    // 0x141843931: add r14, r12
    r14 = v5182;

    // 0x141843934: add r14, rdx
    r14 = v5190;

    // 0x14184393b: add r14, rcx
    r14 = v5198;

    // 0x141843948: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3338;

    // 0x141843950: mov r9, qword ptr [rbp - 0x98]
    r9 = v3590;

    // 0x141843957: add rax, r9
    rax = v5224;

    // 0x14184395a: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x14184395e: mov rdx, qword ptr [rbp - 8]
    rdx = v4154;

    // 0x141843962: mov r10, qword ptr [rbp - 0x90]
    r10 = v3967;

    // 0x141843969: or rdx, r10
    rdx = t203;

    // 0x14184396c: mov rcx, rdx
    rcx = v5240;

    // 0x14184396f: mov r13, rdx
    r13 = v5240;

    // 0x141843976: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3611;

    // 0x14184397d: imul rcx, rdx
    rcx = t204;

    // 0x141843981: sub rax, rcx
    rax = t205;

    // 0x141843989: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3127;

    // 0x14184398d: add r9, rdi
    r9 = v5224;

    // 0x141843990: sub r9, rcx
    r9 = t206;

    // 0x141843993: add rcx, rax
    rcx = v5264;

    // 0x141843996: sub r9, rax
    r9 = v5290;

    // 0x141843999: sub rdx, rcx
    rdx = t207;

    // 0x14184399c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3570;

    // 0x1418439a3: add rsi, rcx
    rsi = t208;

    // 0x1418439a6: mov rax, rdx
    rax = v5314;

    // 0x1418439ae: sub r9, rax
    r9 = v5306;

    // 0x1418439b1: sub rdx, rax
    rdx = v5314;

    // 0x1418439b4: add rsi, rax
    rsi = v5324;

    // 0x1418439b7: mov rax, r9
    rax = v5338;

    // 0x1418439c2: sub rdx, rax
    rdx = v5346;

    // 0x1418439c5: add rsi, rax
    rsi = v5354;

    // 0x1418439d2: add rax, rsi
    rax = t209;

    // 0x1418439dd: add rax, rdx
    rax = v5397;

    // 0x1418439e0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4603;

    // 0x1418439e4: or rsi, qword ptr [rbp - 0x80]
    rsi = t210;

    // 0x1418439e8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3231;

    // 0x1418439ee: or rbx, r11
    rbx = v4955;

    // 0x1418439f6: or rsi, qword ptr [rbp - 0x88]
    rsi = t211;

    // 0x141843a07: lea rsi, [rsi + r14 + 0x11d54]
    rsi = t212;

    // 0x141843a1a: setne al
    rax = t213;

    // 0x141843a1d: or al, dl
    rax = t214;

    // 0x141843a1f: and al, cl
    rax = t215;

    // 0x141843a21: movzx eax, al
    rax = t216;

    // 0x141843a24: or rax, rbx
    rax = v5519;

    // 0x141843a27: mov r11, rbx
    r11 = v5441;

    // 0x141843a34: imul rcx, rax
    rcx = t217;

    // 0x141843a42: add rax, rcx
    rax = t218;

    // 0x141843a45: imul rax, qword ptr [rbp - 0x40]
    rax = t219;

    // 0x141843a62: mov r14, r13
    r14 = v5249;

    // 0x141843a73: mov r15, r14
    r15 = v5576;

    // 0x141843a7a: add r15, rax
    r15 = v5570;

    // 0x141843a87: mov rax, qword ptr [rbp - 0xc0]
    rax = v3630;

    // 0x141843a8e: sub r13, rax
    r13 = t220;

    // 0x141843a91: imul r13, r10
    r13 = v5600;

    // 0x141843a95: add r13, rax
    r13 = t221;

    // 0x141843aa2: sub r9, r13
    r9 = t222;

    // 0x141843aa5: mov rax, r9
    rax = v5622;

    // 0x141843aa8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4506;

    // 0x141843ab4: sub r8, r13
    r8 = t223;

    // 0x141843ab7: sub r8, rax
    r8 = v5649;

    // 0x141843ac4: add r12, r8
    r12 = t224;

    // 0x141843ac7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3794;

    // 0x141843ace: or rdx, r10
    rdx = t225;

    // 0x141843adb: imul r8, rdx
    r8 = t226;

    // 0x141843ae9: imul rdx, rax
    rdx = t227;

    // 0x141843af7: add rdi, rdx
    rdi = t228;

    // 0x141843afa: imul rdi, qword ptr [rbp - 8]
    rdi = t229;

    // 0x141843aff: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4627;

    // 0x141843b07: sub rdx, rdi
    rdx = t230;

    // 0x141843b14: lea rsi, [rdx + rax]
    rsi = t231;

    // 0x141843b20: sub rdx, rsi
    rdx = v5716;

    // 0x141843b2d: add r10, rdx
    r10 = t232;

    // 0x141843b30: mov rsi, rdx
    rsi = v5743;

    // 0x141843b3b: mov rdx, rcx
    rdx = v5710;

    // 0x141843b3e: or rdx, rbx
    rdx = v5632;

    // 0x141843b59: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3127;

    // 0x141843b6f: add rax, r14
    rax = v5789;

    // 0x141843b72: add rbx, r14
    rbx = v5789;

    // 0x141843b79: add r15, rax
    r15 = v5823;

    // 0x141843b7c: sub rbx, rax
    rbx = v5815;

    // 0x141843b7f: mov r10, r11
    r10 = v5528;

    // 0x141843b86: add rbx, r15
    rbx = v5827;

    // 0x141843b89: mov r11, qword ptr [rbp - 0x48]
    r11 = v2673;

    // 0x141843bac: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4082;

    // 0x141843bb3: imul r14, r15
    r14 = t233;

    // 0x141843bb7: sub r15, rcx
    r15 = t234;

    // 0x141843bc4: add r15, rbx
    r15 = t235;

    // 0x141843bc7: mov rax, qword ptr [rbp - 0x60]
    rax = v5240;

    // 0x141843bcb: imul rax, r15
    rax = t236;

    // 0x141843bcf: sub r14, rax
    r14 = t237;

    // 0x141843bd2: sub r14, rcx
    r14 = t238;

    // 0x141843bd5: add r14, rbx
    r14 = t239;

    // 0x141843bdc: sub r15, rax
    r15 = t240;

    // 0x141843bdf: add rax, rcx
    rax = t241;

    // 0x141843be2: sub r15, r14
    r15 = v5939;

    // 0x141843be5: add rax, r14
    rax = v5947;

    // 0x141843be8: mov rcx, rax
    rcx = v5963;

    // 0x141843bf5: add rax, rcx
    rax = t242;

    // 0x141843bf8: mov rbx, r10
    rbx = v5843;

    // 0x141843bff: add rax, r15
    rax = v5975;

    // 0x141843c09: mov r10, qword ptr [rbp - 0x40]
    r10 = v5634;

    // 0x141843c0d: sub r9, r10
    r9 = v5622;

    // 0x141843c10: sub r9, r12
    r9 = v6010;

    // 0x141843c18: mov rax, qword ptr [rbp - 0x68]
    rax = v5112;

    // 0x141843c1c: sub rax, r13
    rax = t243;

    // 0x141843c1f: sub rax, r10
    rax = v6032;

    // 0x141843c22: sub rax, r12
    rax = v6040;

    // 0x141843c25: sub rax, r9
    rax = v6048;

    // 0x141843c28: mov rcx, rax
    rcx = v6056;

    // 0x141843c35: add rax, rcx
    rax = t244;

    // 0x141843c3d: add r13, qword ptr [rbp - 0x50]
    r13 = t245;

    // 0x141843c41: add r13, r10
    r13 = v6080;

    // 0x141843c44: add r13, r12
    r13 = v6088;

    // 0x141843c47: add r13, r9
    r13 = v6096;

    // 0x141843c54: add rcx, r13
    rcx = t246;

    // 0x141843c57: add rcx, rax
    rcx = v6114;

    // 0x141843c61: mov rax, qword ptr [rbp - 0x38]
    rax = v5763;

    // 0x141843c65: sub rsi, rax
    rsi = v5761;

    // 0x141843c72: add rsi, rdx
    rsi = t247;

    // 0x141843c79: add r8, qword ptr [rbp - 0xc8]
    r8 = t248;

    // 0x141843c80: add r8, rdi
    r8 = t249;

    // 0x141843c83: add r8, qword ptr [rbp - 8]
    r8 = v6173;

    // 0x141843c87: add r8, rax
    r8 = v6181;

    // 0x141843c8a: add r8, rsi
    r8 = v6189;

    // 0x141843c97: add rax, r8
    rax = t250;

    // 0x141843c9a: add rax, qword ptr [rbp - 0x30]
    rax = t251;

    // 0x141843c9e: mov r12, r11
    r12 = v5857;

    // 0x141843ca8: pop rbp
    rbp = v2057;

    // 0x142be9f4a: mov rbp, rsp
    rbp = v6238;

    // 0x142be9f54: mov rax, qword ptr [r12 + 8]
    rax = v5420;

    // 0x142be9f5d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142be9f66: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142be9f72: mov rdi, r12
    rdi = v6223;

    // 0x142be9f75: mov r12, qword ptr [r12 + 0xa8]
    r12 = v5546;

    // 0x142be9f7d: mov r11, qword ptr [rdi + 0xc0]
    r11 = v2390;

    // 0x142be9f88: mov r13, qword ptr [rdi + 0x198]
    r13 = v6122;

    // 0x142be9f99: xor rax, r13
    rax = t252;

    // 0x142be9fbc: seta dl
    rdx = t253;

    // 0x142be9fbf: mov rsi, rdx
    rsi = v6358;

    // 0x142be9fc6: mov rcx, r8
    rcx = v6362;

    // 0x142be9fc9: sub rcx, r12
    rcx = t254;

    // 0x142be9fcc: sub rcx, rax
    rcx = t255;

    // 0x142be9fd9: add rdx, rcx
    rdx = t256;

    // 0x142be9fdc: imul rdx, rsi
    rdx = t257;

    // 0x142be9fe0: mov r15, rsi
    r15 = v6360;

    // 0x142be9fe3: add rax, r12
    rax = t258;

    // 0x142be9fe6: add rax, rdx
    rax = t259;

    // 0x142be9ff3: xor rdx, r13
    rdx = t260;

    // 0x142bea000: add rcx, rdx
    rcx = t261;

    // 0x142bea003: mov rdx, qword ptr [rdi + 0xe8]
    rdx = v2051;

    // 0x142bea00e: mov rdx, qword ptr [rdi + 0xf0]
    rdx = v5849;

    // 0x142bea019: mov rdx, qword ptr [rdi + 0x158]
    rdx = v2059;

    // 0x142bea020: mov rsi, qword ptr [rdi + 0x170]
    rsi = v5989;

    // 0x142bea02f: mov r14, qword ptr [rdi]
    r14 = v5466;

    // 0x142bea04a: mov rdi, rdx
    rdi = v6459;

    // 0x142bea04d: xor rdi, rsi
    rdi = t262;

    // 0x142bea050: imul rdi, rsi
    rdi = t263;

    // 0x142bea054: mov rcx, rdi
    rcx = v6511;

    // 0x142bea057: shr rcx, 0x3c
    rcx = t264;

    // 0x142bea05b: mov r9, rdi
    r9 = v6511;

    // 0x142bea05e: shr r9, 0x20
    r9 = t265;

    // 0x142bea062: shr r9, cl
    r9 = t266;

    // 0x142bea06f: mov rbx, rdx
    rbx = v6459;

    // 0x142bea072: xor rbx, r10
    rbx = t267;

    // 0x142bea075: imul rbx, r10
    rbx = t268;

    // 0x142bea079: mov rcx, rbx
    rcx = v6551;

    // 0x142bea07c: shr rcx, 0x3c
    rcx = t269;

    // 0x142bea080: mov rax, rbx
    rax = v6551;

    // 0x142bea083: shr rax, 0x20
    rax = t270;

    // 0x142bea087: shr rax, cl
    rax = t271;

    // 0x142bea08a: xor r9, rdi
    r9 = t272;

    // 0x142bea08d: imul r9, rsi
    r9 = t273;

    // 0x142bea091: xor rax, rbx
    rax = t274;

    // 0x142bea094: imul rax, r10
    rax = t275;

    // 0x142bea098: xor r9, rax
    r9 = t276;

    // 0x142bea0a5: add rsi, r9
    rsi = t277;

    // 0x142bea0b2: mov r9, rdx
    r9 = v6459;

    // 0x142bea0b5: xor r9, rdi
    r9 = t278;

    // 0x142bea0b8: imul r9, rdi
    r9 = t279;

    // 0x142bea0bc: mov rcx, r9
    rcx = v6630;

    // 0x142bea0bf: shr rcx, 0x3c
    rcx = t280;

    // 0x142bea0c3: mov r10, r9
    r10 = v6630;

    // 0x142bea0c6: shr r10, 0x20
    r10 = t281;

    // 0x142bea0ca: shr r10, cl
    r10 = t282;

    // 0x142bea0cd: xor r10, r9
    r10 = t283;

    // 0x142bea0d0: imul r10, rdi
    r10 = t284;

    // 0x142bea0d4: xor r10, rax
    r10 = t285;

    // 0x142bea0e1: xor rdi, r10
    rdi = t286;

    // 0x142bea0ee: mov r10, rdx
    r10 = v6459;

    // 0x142bea0f1: xor r10, r9
    r10 = t287;

    // 0x142bea0f4: imul r10, r9
    r10 = t288;

    // 0x142bea0f8: mov rcx, r10
    rcx = v6697;

    // 0x142bea0fb: shr rcx, 0x3c
    rcx = t289;

    // 0x142bea0ff: mov rbx, r10
    rbx = v6697;

    // 0x142bea102: shr rbx, 0x20
    rbx = t290;

    // 0x142bea106: shr rbx, cl
    rbx = t291;

    // 0x142bea109: xor rbx, r10
    rbx = t292;

    // 0x142bea10c: imul rbx, r9
    rbx = t293;

    // 0x142bea110: xor rbx, rax
    rbx = t294;

    // 0x142bea11d: xor rcx, rbx
    rcx = t295;

    // 0x142bea122: or rcx, rdi
    rcx = t296;

    // 0x142bea125: sete bl
    rbx = t297;

    // 0x142bea132: xor rdx, rdi
    rdx = t298;

    // 0x142bea135: imul rdx, rdi
    rdx = t299;

    // 0x142bea139: mov rcx, rdx
    rcx = v6778;

    // 0x142bea13c: shr rcx, 0x3c
    rcx = t300;

    // 0x142bea140: mov r9, rdx
    r9 = v6778;

    // 0x142bea143: shr r9, 0x20
    r9 = t301;

    // 0x142bea147: shr r9, cl
    r9 = t302;

    // 0x142bea14a: xor r9, rdx
    r9 = t303;

    // 0x142bea14d: imul r9, rdi
    r9 = t304;

    // 0x142bea151: xor r9, rax
    r9 = t305;

    // 0x142bea166: sete al
    rax = t306;

    // 0x142bea169: and eax, ebx
    rax = t307;

    // 0x142bea16b: imul rax, rsi
    rax = t308;

    // 0x142bea16f: mov rsi, rax
    rsi = v6847;

    // 0x142bea180: xor rax, r13
    rax = t309;

    // 0x142bea183: mov rcx, r11
    rcx = v6303;

    // 0x142bea186: sub rcx, r12
    rcx = t310;

    // 0x142bea189: add rcx, rax
    rcx = t311;

    // 0x142bea196: xor rax, r13
    rax = t312;

    // 0x142bea199: sub rcx, rax
    rcx = t313;

    // 0x142bea1a6: add rdx, rcx
    rdx = t314;

    // 0x142bea1a9: mov rcx, r15
    rcx = v6396;

    // 0x142bea1ac: imul rdx, r15
    rdx = t315;

    // 0x142bea1b0: add rax, r12
    rax = t316;

    // 0x142bea1b3: add rax, rdx
    rax = t317;

    // 0x142bea1b6: add r14, rsi
    r14 = t318;

    // 0x142bea1c2: mov r14d, r12d
    r14 = t319;

    // 0x142bea1c5: and r14d, ebx
    r14 = t320;

    // 0x142bea1c8: lea r10d, [r12 + 0x38]
    r10 = t321;

    // 0x142bea1cd: and r10d, ebx
    r10 = t322;

    // 0x142bea1d0: mov r11, r12
    r11 = v6301;

    // 0x142bea1d3: shr r11, 0x1f
    r11 = t323;

    // 0x142bea1d7: mov r15d, r11d
    r15 = t324;

    // 0x142bea1da: and r15d, ebx
    r15 = t325;

    // 0x142bea1e0: mov edi, r11d
    rdi = t326;

    // 0x142bea1e3: adc edi, 0
    rdi = t327;

    // 0x142bea1f8: mov eax, edi
    rax = t327;

    // 0x142bea1fa: shl rdi, 0x1f
    rdi = t328;

    // 0x142bea1fe: or r10, rdi
    r10 = t329;

    // 0x142bea201: and eax, ebx
    rax = t330;

    // 0x142bea203: mov rdi, r12
    rdi = v6301;

    // 0x142bea206: shr rdi, 0x3e
    rdi = t331;

    // 0x142bea20d: mov eax, edi
    rax = t332;

    // 0x142bea20f: adc al, 0
    rax = t333;

    // 0x142bea211: movzx eax, al
    rax = t334;

    // 0x142bea214: shl rax, 0x3e
    rax = t335;

    // 0x142bea222: and r10, rdx
    r10 = t336;

    // 0x142bea225: sub r10, r8
    r10 = t337;

    // 0x142bea228: add r10, rax
    r10 = t338;

    // 0x142bea235: xor rax, r13
    rax = t339;

    // 0x142bea242: add rsi, rax
    rsi = t340;

    // 0x142bea245: mov r9, rcx
    r9 = v6918;

    // 0x142bea248: imul r10, rcx
    r10 = t341;

    // 0x142bea24c: lea eax, [r12 + 0x28]
    rax = t342;

    // 0x142bea251: and eax, ebx
    rax = t343;

    // 0x142bea256: mov edx, r11d
    rdx = t344;

    // 0x142bea259: adc edx, 0
    rdx = t345;

    // 0x142bea25c: mov ecx, edx
    rcx = t345;

    // 0x142bea25e: shl rdx, 0x1f
    rdx = t346;

    // 0x142bea262: or rax, rdx
    rax = t347;

    // 0x142bea265: and ecx, ebx
    rcx = t348;

    // 0x142bea26a: mov ecx, edi
    rcx = t349;

    // 0x142bea26c: adc cl, 0
    rcx = t350;

    // 0x142bea273: movzx ecx, cl
    rcx = t351;

    // 0x142bea276: shl rcx, 0x3e
    rcx = t352;

    // 0x142bea284: and rax, r10
    rax = t353;

    // 0x142bea287: sub rax, r8
    rax = t354;

    // 0x142bea28a: add rax, rcx
    rax = t355;

    // 0x142bea28d: imul rax, r9
    rax = t356;

    // 0x142bea29b: xor rdx, r13
    rdx = t357;

    // 0x142bea2ac: add rcx, rdx
    rcx = t358;

    // 0x142bea2b3: mov r8, rcx
    r8 = v7298;

    // 0x142bea2ba: lea eax, [r12 + 0x30]
    rax = t359;

    // 0x142bea2bf: and eax, ebx
    rax = t360;

    // 0x142bea2c6: setb cl
    rcx = t361;

    // 0x142bea2c9: lea edx, [rcx + r11]
    rdx = t362;

    // 0x142bea2cd: mov rsi, rdx
    rsi = v7359;

    // 0x142bea2d0: shl rsi, 0x1f
    rsi = t363;

    // 0x142bea2d4: or rax, rsi
    rax = t364;

    // 0x142bea2dd: sete dl
    rdx = t365;

    // 0x142bea2e0: and cl, dl
    rcx = t366;

    // 0x142bea2e2: add cl, dil
    rcx = t367;

    // 0x142bea2e5: movzx ecx, cl
    rcx = t368;

    // 0x142bea2e8: shl rcx, 0x3e
    rcx = t369;

    // 0x142bea2ec: and rax, r10
    rax = t370;

    // 0x142bea2f3: sub rax, r10
    rax = t371;

    // 0x142bea2f6: add rax, rcx
    rax = t372;

    // 0x142bea2f9: imul rax, r9
    rax = t373;

    // 0x142bea301: lea eax, [r12 + 0x20]
    rax = t374;

    // 0x142bea306: and eax, ebx
    rax = t375;

    // 0x142bea30d: setb cl
    rcx = t376;

    // 0x142bea310: lea edx, [rcx + r11]
    rdx = t377;

    // 0x142bea314: mov rsi, rdx
    rsi = v7481;

    // 0x142bea317: shl rsi, 0x1f
    rsi = t378;

    // 0x142bea31b: or rax, rsi
    rax = t379;

    // 0x142bea324: sete dl
    rdx = t380;

    // 0x142bea327: and cl, dl
    rcx = t381;

    // 0x142bea329: add cl, dil
    rcx = t382;

    // 0x142bea32c: movzx ecx, cl
    rcx = t383;

    // 0x142bea32f: shl rcx, 0x3e
    rcx = t384;

    // 0x142bea33d: and rax, rdx
    rax = t385;

    // 0x142bea340: sub rax, r10
    rax = t386;

    // 0x142bea343: add rax, rcx
    rax = t387;

    // 0x142bea346: imul rax, r9
    rax = t388;

    // 0x142bea34a: mov ecx, r13d
    rcx = t389;

    // 0x142bea34d: xor ecx, 0xfeb70cb3
    rcx = t390;

    // 0x142bea353: add ecx, 0x34004a92
    rcx = t391;

    // 0x142bea35d: lea r8d, [r12 + 8]
    r8 = t392;

    // 0x142bea362: and r8d, ebx
    r8 = t393;

    // 0x142bea368: adc r11d, 0
    r11 = t394;

    // 0x142bea36c: and ebx, r11d
    rbx = t395;

    // 0x142bea36f: shl r11, 0x1f
    r11 = t396;

    // 0x142bea373: or r8, r11
    r8 = t397;

    // 0x142bea379: adc dil, 0
    rdi = t398;

    // 0x142bea37d: and r8, rdx
    r8 = t399;

    // 0x142bea380: movzx eax, dil
    rax = t400;

    // 0x142bea384: shl rax, 0x3e
    rax = t401;

    // 0x142bea388: sub r8, r10
    r8 = t402;

    // 0x142bea38b: add r8, rax
    r8 = t403;

    // 0x142bea398: xor rax, r13
    rax = t404;

    // 0x142bea3a9: add rdx, rax
    rdx = t405;

    // 0x142bea3b6: mov r14, qword ptr [rbp - 0x50]
    r14 = v6286;

    // 0x142bea3ba: mov rdi, r14
    rdi = v7719;

    // 0x142bea3bd: xor rdi, rsi
    rdi = t406;

    // 0x142bea3c0: imul rdi, rsi
    rdi = t407;

    // 0x142bea3c4: mov rcx, rdi
    rcx = v7730;

    // 0x142bea3c7: shr rcx, 0x3c
    rcx = t408;

    // 0x142bea3cb: mov rax, rdi
    rax = v7730;

    // 0x142bea3ce: shr rax, 0x20
    rax = t409;

    // 0x142bea3d2: shr rax, cl
    rax = t410;

    // 0x142bea3d5: imul r8, r9
    r8 = t411;

    // 0x142bea3dd: xor rax, rdi
    rax = t412;

    // 0x142bea3e0: imul rax, rsi
    rax = t413;

    // 0x142bea3ee: mov rdi, r14
    rdi = v7719;

    // 0x142bea3f1: xor rdi, rsi
    rdi = t414;

    // 0x142bea3f4: imul rdi, rsi
    rdi = t415;

    // 0x142bea3f8: mov rcx, rdi
    rcx = v7796;

    // 0x142bea3fb: shr rcx, 0x3c
    rcx = t416;

    // 0x142bea3ff: mov rdx, rdi
    rdx = v7796;

    // 0x142bea402: shr rdx, 0x20
    rdx = t417;

    // 0x142bea406: shr rdx, cl
    rdx = t418;

    // 0x142bea409: xor rdx, rdi
    rdx = t419;

    // 0x142bea40c: imul rdx, rsi
    rdx = t420;

    // 0x142bea410: xor rdx, rax
    rdx = t421;

    // 0x142bea41d: mov rdi, r14
    rdi = v7719;

    // 0x142bea420: xor rdi, rsi
    rdi = t422;

    // 0x142bea423: imul rdi, rsi
    rdi = t423;

    // 0x142bea427: mov rcx, rdi
    rcx = v7854;

    // 0x142bea42a: shr rcx, 0x3c
    rcx = t424;

    // 0x142bea42e: mov r8, rdi
    r8 = v7854;

    // 0x142bea431: shr r8, 0x20
    r8 = t425;

    // 0x142bea435: shr r8, cl
    r8 = t426;

    // 0x142bea442: xor rcx, rdx
    rcx = t427;

    // 0x142bea445: xor r8, rdi
    r8 = t428;

    // 0x142bea448: imul r8, rsi
    r8 = t429;

    // 0x142bea44c: xor r8, rax
    r8 = t430;

    // 0x142bea459: xor rdi, r8
    rdi = t431;

    // 0x142bea45c: mov ebx, r9d
    rbx = t432;

    // 0x142bea45f: and bl, r13b
    rbx = t433;

    // 0x142bea46c: mov r10, qword ptr [rbp - 0x20]
    r10 = v6847;

    // 0x142bea470: sub rdx, r10
    rdx = t434;

    // 0x142bea473: movzx r8d, bl
    r8 = t435;

    // 0x142bea47b: imul rdx, r8
    rdx = t436;

    // 0x142bea47f: or rdi, rcx
    rdi = t437;

    // 0x142bea482: sete bl
    rbx = t438;

    // 0x142bea485: and bl, r9b
    rbx = t439;

    // 0x142bea492: mov r8, r14
    r8 = v7719;

    // 0x142bea495: xor r8, rdi
    r8 = t440;

    // 0x142bea498: imul r8, rdi
    r8 = t441;

    // 0x142bea49c: mov rcx, r8
    rcx = v7987;

    // 0x142bea49f: shr rcx, 0x3c
    rcx = t442;

    // 0x142bea4a3: mov r9, r8
    r9 = v7987;

    // 0x142bea4a6: shr r9, 0x20
    r9 = t443;

    // 0x142bea4aa: shr r9, cl
    r9 = t444;

    // 0x142bea4ad: xor r9, r8
    r9 = t445;

    // 0x142bea4b0: imul r9, rdi
    r9 = t446;

    // 0x142bea4b4: xor r9, rax
    r9 = t447;

    // 0x142bea4c7: sete r15b
    r15 = t448;

    // 0x142bea4cb: movzx ecx, bl
    rcx = t449;

    // 0x142bea4ce: and r15d, ecx
    r15 = t450;

    // 0x142bea4db: xor rdi, r13
    rdi = t451;

    // 0x142bea4e8: xor r8, r13
    r8 = t452;

    // 0x142bea4f5: xor r9, r13
    r9 = t453;

    // 0x142bea4f8: mov ecx, r13d
    rcx = t454;

    // 0x142bea4fb: not cl
    rcx = t455;

    // 0x142bea4fd: or cl, byte ptr [rbp - 1]
    rcx = t456;

    // 0x142bea500: movzx r11d, cl
    r11 = t457;

    // 0x142bea504: and r11d, 1
    r11 = t458;

    // 0x142bea508: or r11, r15
    r11 = t459;

    // 0x142bea50b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6461;

    // 0x142bea50f: mov rbx, r14
    rbx = v7719;

    // 0x142bea512: sub rsi, r14
    rsi = t460;

    // 0x142bea515: imul rsi, r11
    rsi = t461;

    // 0x142bea519: add rsi, r14
    rsi = t462;

    // 0x142bea526: xor rbx, r14
    rbx = t463;

    // 0x142bea529: imul rbx, r14
    rbx = t464;

    // 0x142bea52d: mov rcx, rbx
    rcx = v8156;

    // 0x142bea530: shr rcx, 0x3c
    rcx = t465;

    // 0x142bea534: mov r13, rbx
    r13 = v8156;

    // 0x142bea537: shr r13, 0x20
    r13 = t466;

    // 0x142bea53b: shr r13, cl
    r13 = t467;

    // 0x142bea53e: xor r13, rbx
    r13 = t468;

    // 0x142bea541: imul r13, r14
    r13 = t469;

    // 0x142bea545: xor r13, rax
    r13 = t470;

    // 0x142bea548: sub r13, r10
    r13 = t471;

    // 0x142bea54b: sub r13, rdx
    r13 = t472;

    // 0x142bea558: add rcx, r13
    rcx = t473;

    // 0x142bea55b: mov r14, qword ptr [rbp - 0x48]
    r14 = v6940;

    // 0x142bea55f: add rdx, r14
    rdx = t474;

    // 0x142bea56c: add rax, rdx
    rax = t475;

    // 0x142bea56f: imul rcx, r15
    rcx = t476;

    // 0x142bea573: add rax, rcx
    rax = t477;

    // 0x142bea576: mov r12, qword ptr [rbp - 0x38]
    r12 = v6299;

    // 0x142bea57e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6260;

    // 0x142bea582: mov r10, qword ptr [rbp - 0x40]
    r10 = v7025;

    // 0x142bea586: sub rcx, r10
    rcx = v8274;

    // 0x142bea589: imul rcx, r11
    rcx = t478;

    // 0x142bea58d: add rcx, r10
    rcx = v8286;

    // 0x142bea595: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6303;

    // 0x142bea599: add rdi, rbx
    rdi = t479;

    // 0x142bea59c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6273;

    // 0x142bea5a0: sub rdx, rdi
    rdx = t480;

    // 0x142bea5ad: add rcx, rdx
    rcx = t481;

    // 0x142bea5ba: add rdx, rdi
    rdx = t482;

    // 0x142bea5bd: imul rcx, r11
    rcx = t483;

    // 0x142bea5c1: add rdx, rcx
    rdx = t484;

    // 0x142bea5c9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6433;

    // 0x142bea5cd: sub rdx, r8
    rdx = t485;

    // 0x142bea5da: add rcx, rdx
    rcx = t486;

    // 0x142bea5e7: add rdx, r8
    rdx = t487;

    // 0x142bea5ea: imul rcx, r11
    rcx = t488;

    // 0x142bea5ee: add rdx, rcx
    rdx = t489;

    // 0x142bea5f9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6446;

    // 0x142bea5fd: sub rdx, qword ptr [rbp - 0x30]
    rdx = t490;

    // 0x142bea60b: add rcx, rdx
    rcx = t491;

    // 0x142bea60e: imul rcx, r11
    rcx = t492;

    // 0x142bea612: add rcx, qword ptr [rbp - 0x28]
    rcx = t493;

    // 0x142bea638: add rcx, r9
    rcx = t494;

    // 0x142bea650: add rcx, r14
    rcx = t495;

    // 0x142bea65b: or r15, qword ptr [rbp - 0x18]
    r15 = t496;

    // 0x142bea669: imul rcx, r15
    rcx = t497;

    // 0x142bea66d: add rcx, rbx
    rcx = t498;

    // 0x142bea67a: add rdx, rcx
    rdx = t499;

    // 0x142bea67d: add rdx, rax
    rdx = t500;

    // 0x142bea687: pop rbp
    rbp = v6233;

    // 0x1404324a4: mov rsp, r12
    rsp = v8261;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8290;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8353;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v8406;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8449;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v8139;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8635;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8611;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8605;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t391;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7137;

    // 0x1401c0824: mov r8, rbx
    r8 = v8806;

    // 0x1401c0827: imul r8, rdx
    r8 = t501;

    // 0x1401c082b: mov r13, r8
    r13 = v8816;

    // 0x1401c082e: shr r13, 0x20
    r13 = t502;

    // 0x1401c0832: mov rcx, r8
    rcx = v8816;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t503;

    // 0x1401c0839: shr r13, cl
    r13 = t504;

    // 0x1401c083c: xor r13, r8
    r13 = t505;

    // 0x1401c083f: imul r13, rdx
    r13 = t506;

    // 0x1401c0843: xor r13, rbx
    r13 = t507;

    // 0x1401c0850: imul rcx, r13
    rcx = t508;

    // 0x1401c085e: xor r14, rcx
    r14 = t509;

    // 0x1401c0861: imul r14, rax
    r14 = t510;

    // 0x1401c086f: imul rax, r13
    rax = t511;

    // 0x1401c087a: neg rax
    rax = t512;

    // 0x1401c088b: imul rax, r13
    rax = t513;

    // 0x1401c0896: neg rax
    rax = t514;

    // 0x1401c08a7: imul rax, r13
    rax = t515;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t516;

    // 0x1401c08b8: xor rbp, rax
    rbp = t517;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8898;

    // 0x1401c08c5: imul r12, r13
    r12 = t518;

    // 0x1401c08d0: sub rax, r12
    rax = t519;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8933;

    // 0x14014ff78: mov rsi, r8
    rsi = v8970;

    // 0x14014ff7b: mov rax, rcx
    rax = v8949;

    // 0x14014ff88: mov r10, rsi
    r10 = v9040;

    // 0x14014ff8b: imul r10, r8
    r10 = t520;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9048;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t521;

    // 0x14014ff96: mov rcx, r10
    rcx = v9048;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t522;

    // 0x14014ff9d: shr rbx, cl
    rbx = t523;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8916;

    // 0x14014ffa3: xor rbx, r10
    rbx = t524;

    // 0x14014ffa6: imul rbx, r8
    rbx = t525;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t526;

    // 0x14014ffb1: or rax, r9
    rax = v8942;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t527;

    // 0x14014ffc9: neg rcx
    rcx = t528;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t529;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t530;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t531;

    // 0x14014fff8: imul rdx, rbx
    rdx = t532;

    // 0x140150003: sub r9, rdx
    r9 = t533;

    // 0x140150006: mov rdx, rax
    rdx = v9104;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v9167;

    // 0x140097d94: mov rax, rcx
    rax = v9144;

    // 0x140097da1: mov r10, rcx
    r10 = v9144;

    // 0x140097da4: imul r10, rdx
    r10 = t534;

    // 0x140097da8: mov rsi, r10
    rsi = v9225;

    // 0x140097dab: shr rsi, 0x20
    rsi = t535;

    // 0x140097daf: mov rcx, r10
    rcx = v9225;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t536;

    // 0x140097db6: shr rsi, cl
    rsi = t537;

    // 0x140097db9: xor rsi, r10
    rsi = t538;

    // 0x140097dbc: imul rsi, rdx
    rsi = t539;

    // 0x140097dc0: xor rsi, rax
    rsi = t540;

    // 0x140097dcd: imul rax, rsi
    rax = t541;

    // 0x140097ddb: xor rcx, rax
    rcx = t542;

    // 0x140097de8: imul rax, rsi
    rax = t543;

    // 0x140097df6: xor r11, rax
    r11 = t544;

    // 0x140097e03: imul rax, rsi
    rax = t545;

    // 0x140097e11: xor rsi, rax
    rsi = t546;

    // 0x140097e14: mov r10, rcx
    r10 = v9280;

    // 0x140097e1c: mov rax, r10
    rax = v9317;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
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
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t561;
    *(uint8_t*)0x7fff001fee96 = t562;
    *(uint8_t*)0x7fff001fee95 = t563;
    *(uint8_t*)0x7fff001fee94 = t564;
    *(uint8_t*)0x7fff001fee93 = t565;
    *(uint8_t*)0x7fff001fee92 = t566;
    *(uint8_t*)0x7fff001fee91 = t567;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t568;
    *(uint8_t*)0x7fff001feece = t569;
    *(uint8_t*)0x7fff001feecd = t570;
    *(uint8_t*)0x7fff001feecc = t571;
    *(uint8_t*)0x7fff001feecb = t572;
    *(uint8_t*)0x7fff001feeca = t573;
    *(uint8_t*)0x7fff001feec9 = t574;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint8_t*)0x7fff001fee23 = t579;
    *(uint8_t*)0x7fff001fee22 = t580;
    *(uint8_t*)0x7fff001fee21 = t581;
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
    *(uint8_t*)0x7fff001fef2f = t582;
    *(uint8_t*)0x7fff001fef2e = t583;
    *(uint8_t*)0x7fff001fef2d = t584;
    *(uint8_t*)0x7fff001fef2c = t585;
    *(uint8_t*)0x7fff001fef2b = t586;
    *(uint8_t*)0x7fff001fef2a = t587;
    *(uint8_t*)0x7fff001fef29 = t588;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t589;
    *(uint8_t*)0x7fff001fef3e = t590;
    *(uint8_t*)0x7fff001fef3d = t591;
    *(uint8_t*)0x7fff001fef3c = t592;
    *(uint8_t*)0x7fff001fef3b = t593;
    *(uint8_t*)0x7fff001fef3a = t594;
    *(uint8_t*)0x7fff001fef39 = t595;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t596;
    *(uint8_t*)0x7fff001fef46 = t597;
    *(uint8_t*)0x7fff001fef45 = t598;
    *(uint8_t*)0x7fff001fef44 = t599;
    *(uint8_t*)0x7fff001fef43 = t600;
    *(uint8_t*)0x7fff001fef42 = t601;
    *(uint8_t*)0x7fff001fef41 = t602;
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
    *(uint8_t*)0x7fff001fef67 = t603;
    *(uint8_t*)0x7fff001fef66 = t604;
    *(uint8_t*)0x7fff001fef65 = t605;
    *(uint8_t*)0x7fff001fef64 = t606;
    *(uint8_t*)0x7fff001fef63 = t607;
    *(uint8_t*)0x7fff001fef62 = t608;
    *(uint8_t*)0x7fff001fef61 = t609;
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
    *(uint8_t*)0x7fff001fef97 = t610;
    *(uint8_t*)0x7fff001fef96 = t611;
    *(uint8_t*)0x7fff001fef95 = t612;
    *(uint8_t*)0x7fff001fef94 = t613;
    *(uint8_t*)0x7fff001fef93 = t614;
    *(uint8_t*)0x7fff001fef92 = t615;
    *(uint8_t*)0x7fff001fef91 = t616;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t617;
    *(uint8_t*)0x7fff001fef9e = t618;
    *(uint8_t*)0x7fff001fef9d = t619;
    *(uint8_t*)0x7fff001fef9c = t620;
    *(uint8_t*)0x7fff001fef9b = t621;
    *(uint8_t*)0x7fff001fef9a = t622;
    *(uint8_t*)0x7fff001fef99 = t623;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t624;
    *(uint8_t*)0x7fff001fefb6 = t625;
    *(uint8_t*)0x7fff001fefb5 = t626;
    *(uint8_t*)0x7fff001fefb4 = t627;
    *(uint8_t*)0x7fff001fefb3 = t628;
    *(uint8_t*)0x7fff001fefb2 = t629;
    *(uint8_t*)0x7fff001fefb1 = t630;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140394885: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b1889: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b189a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141843149: push rbp
    *(uint8_t*)0x7fff001fee37 = t603;
    *(uint8_t*)0x7fff001fee36 = t604;
    *(uint8_t*)0x7fff001fee35 = t605;
    *(uint8_t*)0x7fff001fee34 = t606;
    *(uint8_t*)0x7fff001fee33 = t607;
    *(uint8_t*)0x7fff001fee32 = t608;
    *(uint8_t*)0x7fff001fee31 = t609;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141843185: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1a877139889c3e2c;

    // 0x1418431be: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x1418431cc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf5c7b59f877074cd;

    // 0x1418431e2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf5c7b59f877074ce;

    // 0x1418431ec: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2925;

    // 0x141843203: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x141843225: cmp r10, r8
    *(bytes<0>*)<sym> = 0xdf4ce1e3ab762f70;

    // 0x141843291: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3127;

    // 0x1418432bc: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3010;

    // 0x1418432c7: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3203;

    // 0x1418432db: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2830;

    // 0x1418432f5: mov ecx, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x141843338: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3338;

    // 0x1418433f7: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3231;

    // 0x1418433fe: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xd6;
    *(uint8_t*)0x7fff001fed8e = 0xe2;
    *(uint8_t*)0x7fff001fed8d = 0x5;
    *(uint8_t*)0x7fff001fed8c = 0x24;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0x6c;
    *(uint8_t*)0x7fff001fed89 = 0x72;
    *(uint64_t*)0x7fff001fed88 = v3570;

    // 0x141843412: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x3f;
    *(uint8_t*)0x7fff001fed9e = 0xd9;
    *(uint8_t*)0x7fff001fed9d = 0x9a;
    *(uint8_t*)0x7fff001fed9c = 0x70;
    *(uint8_t*)0x7fff001fed9b = 0x6c;
    *(uint8_t*)0x7fff001fed9a = 0x54;
    *(uint8_t*)0x7fff001fed99 = 0x55;
    *(uint64_t*)0x7fff001fed98 = v3590;

    // 0x141843421: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t632;
    *(uint8_t*)0x7fff001fed96 = t633;
    *(uint8_t*)0x7fff001fed95 = t634;
    *(uint8_t*)0x7fff001fed94 = t635;
    *(uint8_t*)0x7fff001fed93 = t636;
    *(uint8_t*)0x7fff001fed92 = t637;
    *(uint8_t*)0x7fff001fed91 = t638;
    *(uint64_t*)0x7fff001fed90 = v3611;

    // 0x14184342b: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t639;
    *(uint8_t*)0x7fff001fed76 = t640;
    *(uint8_t*)0x7fff001fed75 = t641;
    *(uint8_t*)0x7fff001fed74 = t642;
    *(uint8_t*)0x7fff001fed73 = t643;
    *(uint8_t*)0x7fff001fed72 = t644;
    *(uint8_t*)0x7fff001fed71 = t645;
    *(uint64_t*)0x7fff001fed70 = v3630;

    // 0x141843482: cmp r15, rcx
    *(bytes<0>*)<sym> = t646;

    // 0x1418434b1: and r10d, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x1418434b4: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t648;
    *(uint8_t*)0x7fff001fed86 = t649;
    *(uint8_t*)0x7fff001fed85 = t650;
    *(uint8_t*)0x7fff001fed84 = t651;
    *(uint8_t*)0x7fff001fed83 = t652;
    *(uint8_t*)0x7fff001fed82 = t653;
    *(uint8_t*)0x7fff001fed81 = t654;
    *(uint64_t*)0x7fff001fed80 = v3794;

    // 0x14184354b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3967;

    // 0x141843595: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x14184359d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4067;

    // 0x1418435b1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t655;
    *(uint8_t*)0x7fff001fed7e = t656;
    *(uint8_t*)0x7fff001fed7d = t657;
    *(uint8_t*)0x7fff001fed7c = t658;
    *(uint8_t*)0x7fff001fed7b = t659;
    *(uint8_t*)0x7fff001fed7a = t660;
    *(uint8_t*)0x7fff001fed79 = t661;
    *(uint64_t*)0x7fff001fed78 = v4082;

    // 0x1418435c6: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x140331ef7 = 0x0;
    *(uint8_t*)0x140331ef6 = 0x0;
    *(uint8_t*)0x140331ef5 = 0x0;
    *(uint8_t*)0x140331ef4 = 0x0;
    *(uint8_t*)0x140331ef3 = 0x0;
    *(uint8_t*)0x140331ef2 = 0x0;
    *(uint8_t*)0x140331ef1 = 0x0;
    *(uint64_t*)0x140331ef0 = v4097;

    // 0x1418435e0: cmp r13, rax
    *(bytes<0>*)<sym> = t662;

    // 0x1418435eb: movzx eax, dl
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x1418435ee: and ecx, eax
    *(bytes<0>*)<sym> = t665;

    // 0x1418435f3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t666;
    *(uint8_t*)0x7fff001fee2e = t667;
    *(uint8_t*)0x7fff001fee2d = t668;
    *(uint8_t*)0x7fff001fee2c = t669;
    *(uint8_t*)0x7fff001fee2b = t670;
    *(uint8_t*)0x7fff001fee2a = t671;
    *(uint8_t*)0x7fff001fee29 = t672;
    *(uint64_t*)0x7fff001fee28 = v4154;

    // 0x1418436ae: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t673;
    *(uint8_t*)0x7fff001fedae = t674;
    *(uint8_t*)0x7fff001fedad = t675;
    *(uint8_t*)0x7fff001fedac = t676;
    *(uint8_t*)0x7fff001fedab = t677;
    *(uint8_t*)0x7fff001fedaa = t678;
    *(uint8_t*)0x7fff001feda9 = t679;
    *(uint64_t*)0x7fff001feda8 = v4383;

    // 0x1418436f4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t680;
    *(uint8_t*)0x7fff001fedb6 = t681;
    *(uint8_t*)0x7fff001fedb5 = t682;
    *(uint8_t*)0x7fff001fedb4 = t683;
    *(uint8_t*)0x7fff001fedb3 = t684;
    *(uint8_t*)0x7fff001fedb2 = t685;
    *(uint8_t*)0x7fff001fedb1 = t686;
    *(uint64_t*)0x7fff001fedb0 = v4463;

    // 0x141843714: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4506;

    // 0x141843766: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t687;
    *(uint8_t*)0x7fff001fedbe = t688;
    *(uint8_t*)0x7fff001fedbd = t689;
    *(uint8_t*)0x7fff001fedbc = t690;
    *(uint8_t*)0x7fff001fedbb = t691;
    *(uint8_t*)0x7fff001fedba = t692;
    *(uint8_t*)0x7fff001fedb9 = t693;
    *(uint64_t*)0x7fff001fedb8 = v4603;

    // 0x14184377a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4627;

    // 0x1418438cb: cmp rbx, rcx
    *(bytes<0>*)<sym> = t694;

    // 0x14184390a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t695;
    *(uint8_t*)0x7fff001fedce = t696;
    *(uint8_t*)0x7fff001fedcd = t697;
    *(uint8_t*)0x7fff001fedcc = t698;
    *(uint8_t*)0x7fff001fedcb = t699;
    *(uint8_t*)0x7fff001fedca = t700;
    *(uint8_t*)0x7fff001fedc9 = t701;
    *(uint64_t*)0x7fff001fedc8 = v5112;

    // 0x141843972: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t702;
    *(uint8_t*)0x7fff001fedd6 = t703;
    *(uint8_t*)0x7fff001fedd5 = t704;
    *(uint8_t*)0x7fff001fedd4 = t705;
    *(uint8_t*)0x7fff001fedd3 = t706;
    *(uint8_t*)0x7fff001fedd2 = t707;
    *(uint8_t*)0x7fff001fedd1 = t708;
    *(uint64_t*)0x7fff001fedd0 = v5240;

    // 0x1418439ba: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4955;

    // 0x1418439d5: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5094;

    // 0x141843a0f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t709;
    *(uint8_t*)0x7fff001fee06 = t710;
    *(uint8_t*)0x7fff001fee05 = t711;
    *(uint8_t*)0x7fff001fee04 = t712;
    *(uint8_t*)0x7fff001fee03 = t713;
    *(uint8_t*)0x7fff001fee02 = t714;
    *(uint8_t*)0x7fff001fee01 = t715;
    *(uint64_t*)0x7fff001fee00 = v5466;

    // 0x141843a13: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v5466;

    // 0x141843a16: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t716;
    *(uint8_t*)0x7fff001fee4e = t717;
    *(uint8_t*)0x7fff001fee4d = t718;
    *(uint8_t*)0x7fff001fee4c = t719;
    *(uint8_t*)0x7fff001fee4b = t720;
    *(uint8_t*)0x7fff001fee4a = t721;
    *(uint8_t*)0x7fff001fee49 = t722;
    *(uint64_t*)0x7fff001fee48 = v5420;

    // 0x141843a21: movzx eax, al
    *(bytes<0>*)<sym> = t723;
    *(bytes<0>*)<sym> = t724;

    // 0x141843a4a: mov qword ptr [r15 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t725;
    *(uint8_t*)0x7fff001feeee = t726;
    *(uint8_t*)0x7fff001feeed = t727;
    *(uint8_t*)0x7fff001feeec = t728;
    *(uint8_t*)0x7fff001feeeb = t729;
    *(uint8_t*)0x7fff001feeea = t730;
    *(uint8_t*)0x7fff001feee9 = t731;
    *(uint64_t*)0x7fff001feee8 = v5546;

    // 0x141843ab0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5634;

    // 0x141843b1c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5728;

    // 0x141843b37: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5763;

    // 0x141843b8d: mov qword ptr [r11 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v5849;

    // 0x141843c02: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v5989;

    // 0x141843c5a: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t739;
    *(uint8_t*)0x7fff001fefde = t740;
    *(uint8_t*)0x7fff001fefdd = t741;
    *(uint8_t*)0x7fff001fefdc = t742;
    *(uint8_t*)0x7fff001fefdb = t743;
    *(uint8_t*)0x7fff001fefda = t744;
    *(uint8_t*)0x7fff001fefd9 = t745;
    *(uint64_t*)0x7fff001fefd8 = v6122;

    // 0x142be9f49: push rbp
    *(uint8_t*)0x7fff001fee37 = t746;
    *(uint8_t*)0x7fff001fee36 = t747;
    *(uint8_t*)0x7fff001fee35 = t748;
    *(uint8_t*)0x7fff001fee34 = t749;
    *(uint8_t*)0x7fff001fee33 = t750;
    *(uint8_t*)0x7fff001fee32 = t751;
    *(uint8_t*)0x7fff001fee31 = t752;
    *(uint64_t*)0x7fff001fee30 = v6233;

    // 0x142be9f59: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t753;
    *(uint8_t*)0x7fff001fedc6 = t754;
    *(uint8_t*)0x7fff001fedc5 = t755;
    *(uint8_t*)0x7fff001fedc4 = t756;
    *(uint8_t*)0x7fff001fedc3 = t757;
    *(uint8_t*)0x7fff001fedc2 = t758;
    *(uint8_t*)0x7fff001fedc1 = t759;
    *(uint64_t*)0x7fff001fedc0 = v6260;

    // 0x142be9f62: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t760;
    *(uint8_t*)0x7fff001fedbe = t761;
    *(uint8_t*)0x7fff001fedbd = t762;
    *(uint8_t*)0x7fff001fedbc = t763;
    *(uint8_t*)0x7fff001fedbb = t764;
    *(uint8_t*)0x7fff001fedba = t765;
    *(uint8_t*)0x7fff001fedb9 = t766;
    *(uint64_t*)0x7fff001fedb8 = v6273;

    // 0x142be9f6e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t767;
    *(uint8_t*)0x7fff001fede6 = t768;
    *(uint8_t*)0x7fff001fede5 = t769;
    *(uint8_t*)0x7fff001fede4 = t770;
    *(uint8_t*)0x7fff001fede3 = t771;
    *(uint8_t*)0x7fff001fede2 = t772;
    *(uint8_t*)0x7fff001fede1 = t773;
    *(uint64_t*)0x7fff001fede0 = v6286;

    // 0x142be9f84: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v6303;

    // 0x142be9fa6: cmp r13, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x142be9fa9: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t775;
    *(uint8_t*)0x7fff001fee2f = t775;

    // 0x142be9fb9: cmp r13, rcx
    *(bytes<0>*)<sym> = t776;

    // 0x142bea00a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t777;
    *(uint8_t*)0x7fff001fedd6 = t778;
    *(uint8_t*)0x7fff001fedd5 = t779;
    *(uint8_t*)0x7fff001fedd4 = t780;
    *(uint8_t*)0x7fff001fedd3 = t781;
    *(uint8_t*)0x7fff001fedd2 = t782;
    *(uint8_t*)0x7fff001fedd1 = t783;
    *(uint64_t*)0x7fff001fedd0 = v6433;

    // 0x142bea015: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6446;

    // 0x142bea027: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v6299;

    // 0x142bea02b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t784;
    *(uint8_t*)0x7fff001fedde = t785;
    *(uint8_t*)0x7fff001feddd = t786;
    *(uint8_t*)0x7fff001feddc = t787;
    *(uint8_t*)0x7fff001feddb = t788;
    *(uint8_t*)0x7fff001fedda = t789;
    *(uint8_t*)0x7fff001fedd9 = t790;
    *(uint64_t*)0x7fff001fedd8 = v6461;

    // 0x142bea03c: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fedb7 = t791;
    *(uint8_t*)0x7fff001fedb6 = t792;
    *(uint8_t*)0x7fff001fedb5 = t793;
    *(uint8_t*)0x7fff001fedb4 = t794;
    *(uint8_t*)0x7fff001fedb3 = t795;
    *(uint8_t*)0x7fff001fedb2 = t796;
    *(uint8_t*)0x7fff001fedb1 = t797;
    *(uint64_t*)0x7fff001fedb0 = v6425;

    // 0x142bea15e: cmp r9, rax
    *(bytes<0>*)<sym> = t798;

    // 0x142bea169: and eax, ebx
    *(bytes<0>*)<sym> = t799;

    // 0x142bea172: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t800;
    *(uint8_t*)0x7fff001fee16 = t801;
    *(uint8_t*)0x7fff001fee15 = t802;
    *(uint8_t*)0x7fff001fee14 = t803;
    *(uint8_t*)0x7fff001fee13 = t804;
    *(uint8_t*)0x7fff001fee12 = t805;
    *(uint8_t*)0x7fff001fee11 = t806;
    *(uint64_t*)0x7fff001fee10 = v6847;

    // 0x142bea1b9: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t807;
    *(uint8_t*)0x7fff001fedee = t808;
    *(uint8_t*)0x7fff001feded = t809;
    *(uint8_t*)0x7fff001fedec = t810;
    *(uint8_t*)0x7fff001fedeb = t811;
    *(uint8_t*)0x7fff001fedea = t812;
    *(uint8_t*)0x7fff001fede9 = t813;
    *(uint64_t*)0x7fff001fede8 = v6940;

    // 0x142bea1c2: mov r14d, r12d
    *(bytes<0>*)<sym> = t814;

    // 0x142bea1c5: and r14d, ebx
    *(bytes<0>*)<sym> = t815;

    // 0x142bea1c8: lea r10d, [r12 + 0x38]
    *(bytes<0>*)<sym> = t816;

    // 0x142bea1cd: and r10d, ebx
    *(bytes<0>*)<sym> = t817;

    // 0x142bea1d7: mov r15d, r11d
    *(bytes<0>*)<sym> = t818;

    // 0x142bea1da: and r15d, ebx
    *(bytes<0>*)<sym> = t819;

    // 0x142bea1dd: cmp r10d, r14d
    *(bytes<0>*)<sym> = t820;

    // 0x142bea1e0: mov edi, r11d
    *(bytes<0>*)<sym> = t818;

    // 0x142bea1e3: adc edi, 0
    *(bytes<0>*)<sym> = t821;

    // 0x142bea1f4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7025;

    // 0x142bea201: and eax, ebx
    *(bytes<0>*)<sym> = t822;

    // 0x142bea20a: cmp eax, r15d
    *(bytes<0>*)<sym> = t823;

    // 0x142bea20d: mov eax, edi
    *(bytes<0>*)<sym> = t824;

    // 0x142bea211: movzx eax, al
    *(bytes<0>*)<sym> = t825;
    *(bytes<0>*)<sym> = t826;

    // 0x142bea24c: lea eax, [r12 + 0x28]
    *(bytes<0>*)<sym> = t827;

    // 0x142bea251: and eax, ebx
    *(bytes<0>*)<sym> = t828;

    // 0x142bea253: cmp eax, r14d
    *(bytes<0>*)<sym> = t829;

    // 0x142bea256: mov edx, r11d
    *(bytes<0>*)<sym> = t818;

    // 0x142bea259: adc edx, 0
    *(bytes<0>*)<sym> = t830;

    // 0x142bea265: and ecx, ebx
    *(bytes<0>*)<sym> = t831;

    // 0x142bea267: cmp ecx, r15d
    *(bytes<0>*)<sym> = t832;

    // 0x142bea26a: mov ecx, edi
    *(bytes<0>*)<sym> = t824;

    // 0x142bea26f: mov qword ptr [r10 + r8], rsi
    *(uint8_t*)0x7fff001ff03f = t833;
    *(uint8_t*)0x7fff001ff03e = t834;
    *(uint8_t*)0x7fff001ff03d = t835;
    *(uint8_t*)0x7fff001ff03c = t836;
    *(uint8_t*)0x7fff001ff03b = t837;
    *(uint8_t*)0x7fff001ff03a = t838;
    *(uint8_t*)0x7fff001ff039 = t839;
    *(uint64_t*)0x7fff001ff038 = v7137;

    // 0x142bea273: movzx ecx, cl
    *(bytes<0>*)<sym> = t840;
    *(bytes<0>*)<sym> = t841;

    // 0x142bea29e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t842;
    *(uint8_t*)0x7fff001fee06 = t843;
    *(uint8_t*)0x7fff001fee05 = t844;
    *(uint8_t*)0x7fff001fee04 = t845;
    *(uint8_t*)0x7fff001fee03 = t846;
    *(uint8_t*)0x7fff001fee02 = t847;
    *(uint8_t*)0x7fff001fee01 = t848;
    *(uint64_t*)0x7fff001fee00 = v7278;

    // 0x142bea2af: mov qword ptr [rax + r8], rcx
    *(uint8_t*)0x7fff001ff02f = t849;
    *(uint8_t*)0x7fff001ff02e = t850;
    *(uint8_t*)0x7fff001ff02d = t851;
    *(uint8_t*)0x7fff001ff02c = t852;
    *(uint8_t*)0x7fff001ff02b = t853;
    *(uint8_t*)0x7fff001ff02a = t854;
    *(uint8_t*)0x7fff001ff029 = t855;
    *(uint64_t*)0x7fff001ff028 = v7298;

    // 0x142bea2b6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t849;
    *(uint8_t*)0x7fff001fee0e = t850;
    *(uint8_t*)0x7fff001fee0d = t851;
    *(uint8_t*)0x7fff001fee0c = t852;
    *(uint8_t*)0x7fff001fee0b = t853;
    *(uint8_t*)0x7fff001fee0a = t854;
    *(uint8_t*)0x7fff001fee09 = t855;
    *(uint64_t*)0x7fff001fee08 = v7298;

    // 0x142bea2ba: lea eax, [r12 + 0x30]
    *(bytes<0>*)<sym> = t856;

    // 0x142bea2bf: and eax, ebx
    *(bytes<0>*)<sym> = t857;

    // 0x142bea2c3: cmp eax, 0x30
    *(bytes<0>*)<sym> = t858;

    // 0x142bea2c9: lea edx, [rcx + r11]
    *(bytes<0>*)<sym> = t859;

    // 0x142bea2d7: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t860;

    // 0x142bea2e5: movzx ecx, cl
    *(bytes<0>*)<sym> = t861;
    *(bytes<0>*)<sym> = t862;

    // 0x142bea2fd: mov qword ptr [rax + r10], r8
    *(uint8_t*)0x7fff001ff037 = t863;
    *(uint8_t*)0x7fff001ff036 = t864;
    *(uint8_t*)0x7fff001ff035 = t865;
    *(uint8_t*)0x7fff001ff034 = t866;
    *(uint8_t*)0x7fff001ff033 = t867;
    *(uint8_t*)0x7fff001ff032 = t868;
    *(uint8_t*)0x7fff001ff031 = t869;
    *(uint64_t*)0x7fff001ff030 = v7317;

    // 0x142bea301: lea eax, [r12 + 0x20]
    *(bytes<0>*)<sym> = t870;

    // 0x142bea306: and eax, ebx
    *(bytes<0>*)<sym> = t871;

    // 0x142bea30a: cmp eax, 0x20
    *(bytes<0>*)<sym> = t872;

    // 0x142bea310: lea edx, [rcx + r11]
    *(bytes<0>*)<sym> = t873;

    // 0x142bea31e: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t874;

    // 0x142bea32c: movzx ecx, cl
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x142bea34a: mov ecx, r13d
    *(bytes<0>*)<sym> = t877;

    // 0x142bea34d: xor ecx, 0xfeb70cb3
    *(bytes<0>*)<sym> = t878;

    // 0x142bea353: add ecx, 0x34004a92
    *(bytes<0>*)<sym> = t879;

    // 0x142bea359: mov dword ptr [rax + r10], ecx
    *(uint8_t*)0x7fff001ff023 = t880;
    *(uint8_t*)0x7fff001ff022 = t881;
    *(uint8_t*)0x7fff001ff021 = t882;
    *(uint8_t*)0x7fff001ff020 = t883;
    *(uint32_t*)0x7fff001ff020 = v7574;

    // 0x142bea35d: lea r8d, [r12 + 8]
    *(bytes<0>*)<sym> = t884;

    // 0x142bea362: and r8d, ebx
    *(bytes<0>*)<sym> = t885;

    // 0x142bea365: cmp r8d, r14d
    *(bytes<0>*)<sym> = t886;

    // 0x142bea368: adc r11d, 0
    *(bytes<0>*)<sym> = t887;

    // 0x142bea36c: and ebx, r11d
    *(bytes<0>*)<sym> = t888;

    // 0x142bea376: cmp ebx, r15d
    *(bytes<0>*)<sym> = t889;

    // 0x142bea380: movzx eax, dil
    *(bytes<0>*)<sym> = t890;
    *(bytes<0>*)<sym> = t891;

    // 0x142bea3d9: mov qword ptr [r8 + r10], rdx
    *(uint8_t*)0x7fff001ff00f = t892;
    *(uint8_t*)0x7fff001ff00e = t893;
    *(uint8_t*)0x7fff001ff00d = t894;
    *(uint8_t*)0x7fff001ff00c = t895;
    *(uint8_t*)0x7fff001ff00b = t896;
    *(uint8_t*)0x7fff001ff00a = t897;
    *(uint8_t*)0x7fff001ff009 = t898;
    *(uint64_t*)0x7fff001ff008 = v7709;

    // 0x142bea45c: mov ebx, r9d
    *(bytes<0>*)<sym> = t899;

    // 0x142bea473: movzx r8d, bl
    *(bytes<0>*)<sym> = t900;
    *(bytes<0>*)<sym> = t901;

    // 0x142bea477: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t902;
    *(uint8_t*)0x7fff001fee1e = t903;
    *(uint8_t*)0x7fff001fee1d = t904;
    *(uint8_t*)0x7fff001fee1c = t905;
    *(uint8_t*)0x7fff001fee1b = t906;
    *(uint8_t*)0x7fff001fee1a = t907;
    *(uint8_t*)0x7fff001fee19 = t908;
    *(uint64_t*)0x7fff001fee18 = v7943;

    // 0x142bea4c4: cmp r9, rcx
    *(bytes<0>*)<sym> = t909;

    // 0x142bea4cb: movzx ecx, bl
    *(bytes<0>*)<sym> = t910;
    *(bytes<0>*)<sym> = t911;

    // 0x142bea4ce: and r15d, ecx
    *(bytes<0>*)<sym> = t912;

    // 0x142bea4f8: mov ecx, r13d
    *(bytes<0>*)<sym> = t877;

    // 0x142bea500: movzx r11d, cl
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x142bea504: and r11d, 1
    *(bytes<0>*)<sym> = t915;

    // 0x142bea57a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t916;
    *(uint8_t*)0x7fff001fee46 = t917;
    *(uint8_t*)0x7fff001fee45 = t918;
    *(uint8_t*)0x7fff001fee44 = t919;
    *(uint8_t*)0x7fff001fee43 = t920;
    *(uint8_t*)0x7fff001fee42 = t921;
    *(uint8_t*)0x7fff001fee41 = t922;
    *(uint64_t*)0x7fff001fee40 = v8253;

    // 0x142bea590: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t923;
    *(uint8_t*)0x7fff001fee4e = t924;
    *(uint8_t*)0x7fff001fee4d = t925;
    *(uint8_t*)0x7fff001fee4c = t926;
    *(uint8_t*)0x7fff001fee4b = t927;
    *(uint8_t*)0x7fff001fee4a = t928;
    *(uint8_t*)0x7fff001fee49 = t929;
    *(uint64_t*)0x7fff001fee48 = v8290;

    // 0x142bea5c4: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t930;
    *(uint8_t*)0x7fff001fee76 = t931;
    *(uint8_t*)0x7fff001fee75 = t932;
    *(uint8_t*)0x7fff001fee74 = t933;
    *(uint8_t*)0x7fff001fee73 = t934;
    *(uint8_t*)0x7fff001fee72 = t935;
    *(uint8_t*)0x7fff001fee71 = t936;
    *(uint64_t*)0x7fff001fee70 = v8353;

    // 0x142bea5f1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t937;
    *(uint8_t*)0x7fff001fef2e = t938;
    *(uint8_t*)0x7fff001fef2d = t939;
    *(uint8_t*)0x7fff001fef2c = t940;
    *(uint8_t*)0x7fff001fef2b = t941;
    *(uint8_t*)0x7fff001fef2a = t942;
    *(uint8_t*)0x7fff001fef29 = t943;
    *(uint64_t*)0x7fff001fef28 = v8406;

    // 0x142bea616: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t944;
    *(uint8_t*)0x7fff001fef36 = t945;
    *(uint8_t*)0x7fff001fef35 = t946;
    *(uint8_t*)0x7fff001fef34 = t947;
    *(uint8_t*)0x7fff001fef33 = t948;
    *(uint8_t*)0x7fff001fef32 = t949;
    *(uint8_t*)0x7fff001fef31 = t950;
    *(uint64_t*)0x7fff001fef30 = v8449;

    // 0x142bea61e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t951;
    *(uint8_t*)0x7fff001fefb6 = t952;
    *(uint8_t*)0x7fff001fefb5 = t953;
    *(uint8_t*)0x7fff001fefb4 = t954;
    *(uint8_t*)0x7fff001fefb3 = t955;
    *(uint8_t*)0x7fff001fefb2 = t956;
    *(uint8_t*)0x7fff001fefb1 = t957;
    *(uint64_t*)0x7fff001fefb0 = v8139;

    // 0x142bea626: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v8276;

    // 0x142bea63b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t958;
    *(uint8_t*)0x7fff001fefe6 = t959;
    *(uint8_t*)0x7fff001fefe5 = t960;
    *(uint8_t*)0x7fff001fefe4 = t961;
    *(uint8_t*)0x7fff001fefe3 = t962;
    *(uint8_t*)0x7fff001fefe2 = t963;
    *(uint8_t*)0x7fff001fefe1 = t964;
    *(uint64_t*)0x7fff001fefe0 = v8492;

    // 0x142bea653: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t965;
    *(uint8_t*)0x7fff001fefee = t966;
    *(uint8_t*)0x7fff001fefed = t967;
    *(uint8_t*)0x7fff001fefec = t968;
    *(uint8_t*)0x7fff001fefeb = t969;
    *(uint8_t*)0x7fff001fefea = t970;
    *(uint8_t*)0x7fff001fefe9 = t971;
    *(uint64_t*)0x7fff001fefe8 = v8521;

    // 0x1404324a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1404324ac;

    // 0x1404324b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1404324b8;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t972;
    *(uint8_t*)0x7fff001feff6 = t973;
    *(uint8_t*)0x7fff001feff5 = t974;
    *(uint8_t*)0x7fff001feff4 = t975;
    *(uint8_t*)0x7fff001feff3 = t976;
    *(uint8_t*)0x7fff001feff2 = t977;
    *(uint8_t*)0x7fff001feff1 = t978;
    *(uint64_t*)0x7fff001feff0 = v8641;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t979;
    *(uint8_t*)0x7fff001fefee = t980;
    *(uint8_t*)0x7fff001fefed = t981;
    *(uint8_t*)0x7fff001fefec = t982;
    *(uint8_t*)0x7fff001fefeb = t983;
    *(uint8_t*)0x7fff001fefea = t984;
    *(uint8_t*)0x7fff001fefe9 = t985;
    *(uint64_t*)0x7fff001fefe8 = v8617;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t986;
    *(uint8_t*)0x7fff001fefe6 = t987;
    *(uint8_t*)0x7fff001fefe5 = t988;
    *(uint8_t*)0x7fff001fefe4 = t989;
    *(uint8_t*)0x7fff001fefe3 = t990;
    *(uint8_t*)0x7fff001fefe2 = t991;
    *(uint8_t*)0x7fff001fefe1 = t992;
    *(uint64_t*)0x7fff001fefe0 = v8639;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8615;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t993;
    *(uint8_t*)0x7fff001fefd6 = t994;
    *(uint8_t*)0x7fff001fefd5 = t995;
    *(uint8_t*)0x7fff001fefd4 = t996;
    *(uint8_t*)0x7fff001fefd3 = t997;
    *(uint8_t*)0x7fff001fefd2 = t998;
    *(uint8_t*)0x7fff001fefd1 = t999;
    *(uint64_t*)0x7fff001fefd0 = v8625;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t1000;
    *(uint8_t*)0x7fff001fefce = t1001;
    *(uint8_t*)0x7fff001fefcd = t1002;
    *(uint8_t*)0x7fff001fefcc = t1003;
    *(uint8_t*)0x7fff001fefcb = t1004;
    *(uint8_t*)0x7fff001fefca = t1005;
    *(uint8_t*)0x7fff001fefc9 = t1006;
    *(uint64_t*)0x7fff001fefc8 = v8657;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1007;
    *(uint8_t*)0x7fff001fefc6 = t1008;
    *(uint8_t*)0x7fff001fefc5 = t1009;
    *(uint8_t*)0x7fff001fefc4 = t1010;
    *(uint8_t*)0x7fff001fefc3 = t1011;
    *(uint8_t*)0x7fff001fefc2 = t1012;
    *(uint8_t*)0x7fff001fefc1 = t1013;
    *(uint64_t*)0x7fff001fefc0 = v8647;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t1014;
    *(uint8_t*)0x7fff001fefbe = t1015;
    *(uint8_t*)0x7fff001fefbd = t1016;
    *(uint8_t*)0x7fff001fefbc = t1017;
    *(uint8_t*)0x7fff001fefbb = t1018;
    *(uint8_t*)0x7fff001fefba = t1019;
    *(uint8_t*)0x7fff001fefb9 = t1020;
    *(uint64_t*)0x7fff001fefb8 = v8655;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t1021;
    *(uint8_t*)0x7fff001fef16 = t1022;
    *(uint8_t*)0x7fff001fef15 = t1023;
    *(uint8_t*)0x7fff001fef14 = t1024;
    *(uint8_t*)0x7fff001fef13 = t1025;
    *(uint8_t*)0x7fff001fef12 = t1026;
    *(uint8_t*)0x7fff001fef11 = t1027;
    *(uint64_t*)0x7fff001fef10 = v8661;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = t1028;
    *(uint8_t*)0x7fff001feed6 = t1029;
    *(uint8_t*)0x7fff001feed5 = t1030;
    *(uint8_t*)0x7fff001feed4 = t1031;
    *(uint8_t*)0x7fff001feed3 = t1032;
    *(uint8_t*)0x7fff001feed2 = t1033;
    *(uint8_t*)0x7fff001feed1 = t1034;
    *(uint64_t*)0x7fff001feed0 = v8878;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t1035;
    *(uint8_t*)0x7fff001feece = t1036;
    *(uint8_t*)0x7fff001feecd = t1037;
    *(uint8_t*)0x7fff001feecc = t1038;
    *(uint8_t*)0x7fff001feecb = t1039;
    *(uint8_t*)0x7fff001feeca = t1040;
    *(uint8_t*)0x7fff001feec9 = t1041;
    *(uint64_t*)0x7fff001feec8 = v8789;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t1042;
    *(uint8_t*)0x7fff001feec6 = t1043;
    *(uint8_t*)0x7fff001feec5 = t1044;
    *(uint8_t*)0x7fff001feec4 = t1045;
    *(uint8_t*)0x7fff001feec3 = t1046;
    *(uint8_t*)0x7fff001feec2 = t1047;
    *(uint8_t*)0x7fff001feec1 = t1048;
    *(uint64_t*)0x7fff001feec0 = v8787;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = t1049;
    *(uint8_t*)0x7fff001feebe = t1050;
    *(uint8_t*)0x7fff001feebd = t1051;
    *(uint8_t*)0x7fff001feebc = t1052;
    *(uint8_t*)0x7fff001feebb = t1053;
    *(uint8_t*)0x7fff001feeba = t1054;
    *(uint8_t*)0x7fff001feeb9 = t1055;
    *(uint64_t*)0x7fff001feeb8 = v8806;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = t1056;
    *(uint8_t*)0x7fff001fee86 = t1057;
    *(uint8_t*)0x7fff001fee85 = t1058;
    *(uint8_t*)0x7fff001fee84 = t1059;
    *(uint8_t*)0x7fff001fee83 = t1060;
    *(uint8_t*)0x7fff001fee82 = t1061;
    *(uint8_t*)0x7fff001fee81 = t1062;
    *(uint64_t*)0x7fff001fee80 = v9040;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9077;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = t1063;
    *(uint8_t*)0x7fff001fee76 = t1064;
    *(uint8_t*)0x7fff001fee75 = t1065;
    *(uint8_t*)0x7fff001fee74 = t1066;
    *(uint8_t*)0x7fff001fee73 = t1067;
    *(uint8_t*)0x7fff001fee72 = t1068;
    *(uint8_t*)0x7fff001fee71 = t1069;
    *(uint64_t*)0x7fff001fee70 = v9090;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1070;
```
