# Devirtualized pseudocode — chain driver_14041a285

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041a285` |
| seed | `0xc550d9538f74b7cd` |
| insns_emulated | `4000` |
| expected_insns | `1637` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1573 |
| raw mem_writes | 6077 |
| stmts after lifting | 3202 |
| constant-only writes before fold | 1468 |
| constant-only writes after fold  | 1468 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 985 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257c4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v2940 ^ v2938)
    t4 = (v2942 * v2938)
    t5 = (v2953 >> 0x3c)
    t6 = (v2962 >> 0x20)
    t7 = (v2964 >> (zext<64>(extract<7:0>(v2955)) & 0x3f))
    t8 = (v2971 ^ v2949)
    t9 = (v3005 * v2938)
   t10 = (v3018 ^ v3016)
   t11 = (v3020 * v3016)
   t12 = (v3031 >> 0x3c)
   t13 = (v3040 >> 0x20)
   t14 = (v3042 >> (zext<64>(extract<7:0>(v3033)) & 0x3f))
   t15 = (v3049 ^ v3027)
   t16 = (v3056 * v3016)
   t17 = (v3063 ^ v3012)
   t18 = (v3078 ^ v3076)
   t19 = (v3080 * v3076)
   t20 = (v3091 >> 0x3c)
   t21 = (v3100 >> 0x20)
   t22 = (v3102 >> (zext<64>(extract<7:0>(v3093)) & 0x3f))
   t23 = (v3116 ^ v3067)
   t24 = (v3109 ^ v3087)
   t25 = (v3136 * v3076)
   t26 = (v3143 ^ v3074)
   t27 = (v3167 ^ v3165)
   t28 = (v3169 * v3165)
   t29 = (v3180 >> 0x3c)
   t30 = (v3189 >> 0x20)
   t31 = (v3191 >> (zext<64>(extract<7:0>(v3182)) & 0x3f))
   t32 = (v3205 ^ v3147)
   t33 = (v3198 ^ v3176)
   t34 = (v3225 * v3165)
   t35 = (v3232 ^ v3074)
   t36 = (v3256 ^ v3236)
   t37 = concat(0x0, ((v3270 == 1) ? 0x1 : 0x0))
   t38 = (v3265 | v3207)
   t39 = (v3661 | v3118)
   t40 = concat(0x0, ((v3673 == 0) ? 0x1 : 0x0))
   t41 = concat(0x0, (((v3673 == 0) ? 0x1 : 0x0) & 0xd8))
   t42 = zext<?>(v3692)
   t43 = (v3693 | v3639)
   t44 = (v3713 * v3695)
   t45 = (v3719 + v3715)
   t46 = (v3735 ^ v3733)
   t47 = (v3737 * v3733)
   t48 = (v3748 >> 0x3c)
   t49 = (v3757 >> 0x20)
   t50 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t51 = (v3766 ^ v3744)
   t52 = (v3782 ^ v3780)
   t53 = (v3784 * v3780)
   t54 = (v3795 >> 0x3c)
   t55 = (v3804 >> 0x20)
   t56 = (v3806 >> (zext<64>(extract<7:0>(v3797)) & 0x3f))
   t57 = (v3773 * v3733)
   t58 = (v3813 ^ v3791)
   t59 = (v3824 * v3780)
   t60 = (v3831 ^ v3820)
   t61 = (v3844 ^ v3842)
   t62 = (v3846 * v3842)
   t63 = (v3857 >> 0x3c)
   t64 = (v3866 >> 0x20)
   t65 = (v3868 >> (zext<64>(extract<7:0>(v3859)) & 0x3f))
   t66 = (v3882 + v3835)
   t67 = (v3875 ^ v3853)
   t68 = (v3892 * v3842)
   t69 = (v3899 ^ v3820)
   t70 = (v3910 ^ v3903)
   t71 = (v3921 ^ v3919)
   t72 = (v3923 * v3919)
   t73 = (v3934 >> 0x3c)
   t74 = (v3943 >> 0x20)
   t75 = (v3945 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t76 = (v3952 ^ v3930)
   t77 = (v3959 * v3919)
   t78 = (v3966 ^ v3820)
   t79 = (v3977 ^ v3970)
   t80 = (v3729 * v2054)
   t81 = (v3979 | v3912)
   t82 = concat(0x0, ((v4013 == 1) ? 0x1 : 0x0))
   t83 = (v3731 ^ v4017)
   t84 = (v4019 * v4017)
   t85 = (v4030 >> 0x3c)
   t86 = (v4039 >> 0x20)
   t87 = (v4041 >> (zext<64>(extract<7:0>(v4032)) & 0x3f))
   t88 = (v4048 ^ v4026)
   t89 = (v4055 * v4017)
   t90 = (v4062 ^ v3820)
   t91 = concat(0x0, ((v4081 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4087)
   t93 = (v4088 * v3884)
   t94 = (v4122 ^ v4120)
   t95 = (v4124 * v4120)
   t96 = (v4135 >> 0x3c)
   t97 = (v4144 >> 0x20)
   t98 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t99 = (v4162 ^ v4160)
  t100 = (v4164 * v4160)
  t101 = (v4175 >> 0x3c)
  t102 = (v4184 >> 0x20)
  t103 = (v4186 >> (zext<64>(extract<7:0>(v4177)) & 0x3f))
  t104 = (v4153 ^ v4131)
  t105 = (v4200 * v4120)
  t106 = (v4193 ^ v4171)
  t107 = (v4211 * v4160)
  t108 = (v4207 ^ v4218)
  t109 = (v4229 ^ v4222)
  t110 = (v4240 ^ v4238)
  t111 = (v4242 * v4238)
  t112 = (v4253 >> 0x3c)
  t113 = (v4262 >> 0x20)
  t114 = (v4264 >> (zext<64>(extract<7:0>(v4255)) & 0x3f))
  t115 = (v4271 ^ v4249)
  t116 = (v4278 * v4238)
  t117 = (v4285 ^ v4218)
  t118 = (v4296 ^ v4289)
  t119 = -(v4349)
  t120 = (v4370 - v4099)
  t121 = (v4372 + 0xb6f38)
  t122 = (v4298 | v4231)
  t123 = concat(extract<63:8>(v4231), ((v4397 == 1) ? 0x1 : 0x0))
  t124 = (v4403 ^ v4401)
  t125 = (v4405 * v4401)
  t126 = (v4416 >> 0x3c)
  t127 = (v4425 >> 0x20)
  t128 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
  t129 = (v4434 ^ v4412)
  t130 = (v4543 * v4401)
  t131 = concat(0x0, (0x1 & ((v4397 == 1) ? 0x1 : 0x0)))
  t132 = (v4550 ^ v4218)
  t133 = concat(0x0, ((v4576 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v4583)
  t135 = zext<?>(v4586)
  t136 = (v4609 ^ v4607)
  t137 = (v4611 * v4607)
  t138 = (v4622 >> 0x3c)
  t139 = (v4631 >> 0x20)
  t140 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
  t141 = (v4640 ^ v4618)
  t142 = (v4647 * v4607)
  t143 = (v4654 ^ v4218)
  t144 = (v4351 - v4388)
  t145 = (v4673 + v4658)
  t146 = (v4675 + v4665)
  t147 = (v4683 * v4594)
  t148 = concat(extract<63:8>(v4618), 0x1)
  t149 = (v4665 - v4691)
  t150 = (v4714 + v4706)
  t151 = (v4741 | v3118)
  t152 = concat(extract<63:8>(v4743), ((v4748 == 1) ? 0x1 : 0x0))
  t153 = concat(extract<63:8>(v4743), (((v4748 == 1) ? 0x1 : 0x0) & 0x1))
  t154 = zext<?>(v4760)
  t155 = zext<?>(v4765)
  t156 = (v2907 ^ v4784)
  t157 = (v4786 * v4784)
  t158 = (v4797 >> 0x3c)
  t159 = (v4806 >> 0x20)
  t160 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
  t161 = (v4815 ^ v4793)
  t162 = (v4822 * v4784)
  t163 = (v4829 ^ v3074)
  t164 = (v4833 + v4706)
  t165 = (v4840 - v4737)
  t166 = (v4850 + v4842)
  t167 = (v4852 * v4766)
  t168 = (v4737 + v4860)
  t169 = (v4877 - v4864)
  t170 = (v4983 + v4879)
  t171 = (v4706 + v5004)
  t172 = (v5022 - v4737)
  t173 = (v5030 - v4860)
  t174 = (v5038 - v5046)
  t175 = (v5058 + v5050)
  t176 = (v5068 + v5070)
  t177 = (v4388 + v5072)
  t178 = (v5080 + v4691)
  t179 = (v5088 + v4864)
  t180 = (v5096 + v5046)
  t181 = (v5112 + v5104)
  t182 = (v5205 * v4766)
  t183 = (v5213 + v5177)
  t184 = (v5155 + v5217)
  t185 = -(v5217)
  t186 = (v5241 + v5225)
  t187 = (v5301 - v5294)
  t188 = (v5311 + v5303)
  t189 = (v5313 * v5331)
  t190 = (v5323 + v5333)
  t191 = (v5365 * v5331)
  t192 = (v5369 + v2809)
  t193 = (v5465 + v4658)
  t194 = (v5473 * v5481)
  t195 = (v5455 - v5483)
  t196 = (v5505 + v5497)
  t197 = (v5517 + v5483)
  t198 = (v4833 - v5521)
  t199 = (v5489 + v5529)
  t200 = (v5577 * v5567)
  t201 = (v5537 * v5600)
  t202 = (v5553 - v5585)
  t203 = (v5614 + v5606)
  t204 = (v5606 - v5624)
  t205 = (v5636 + v5628)
  t206 = (v5638 * v5600)
  t207 = (v5600 | v5515)
  t208 = (v5732 - v5739)
  t209 = (v5749 + v5741)
  t210 = (v5751 * v5650)
  t211 = (v5763 * v5739)
  t212 = (v5765 - v5759)
  t213 = (v5779 + v5759)
  t214 = (v5739 + v5783)
  t215 = -(v5783)
  t216 = (v5843 - v5836)
  t217 = (v5853 + v5845)
  t218 = (v5855 * v3695)
  t219 = (v5869 + v5863)
  t220 = (v5900 + v5521)
  t221 = (v5922 - v5521)
  t222 = (v5924 - v5896)
  t223 = (v5932 + v5004)
  t224 = (v5940 - v5898)
  t225 = (v5902 + v5602)
  t226 = (v5948 - v5602)
  t227 = (v5972 - v5956)
  t228 = (v5964 - v5982)
  t229 = (v5994 + v5986)
  t230 = (v5982 + v5956)
  t231 = (v6012 + v6004)
  t232 = (v6047 - v5910)
  t233 = (v6057 + v6049)
  t234 = (v5914 + v4099)
  t235 = (v6075 + v6067)
  t236 = (v6077 + v6085)
  t237 = (v5628 - v5646)
  t238 = (v6116 + v6108)
  t239 = (v6108 - v6126)
  t240 = (v6138 + v6130)
  t241 = (v6152 + v5585)
  t242 = (v6160 + v5624)
  t243 = (v6168 + v5646)
  t244 = (v6176 + v6126)
  t245 = (v6200 + v6192)
  t246 = (v6202 + v5126)
  t247 = (v6272 ^ v6270)
  t248 = concat(0x0, (((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0))
  t249 = (v6302 - v6255)
  t250 = (v6312 - v6274)
  t251 = (v6322 + v6314)
  t252 = (v6324 * v6298)
  t253 = (v6274 + v6255)
  t254 = (v6336 + v6332)
  t255 = (v6352 ^ v6270)
  t256 = (v6361 + v6354)
  t257 = (v6382 ^ v6270)
  t258 = (v6399 - v6384)
  t259 = (v6409 + v6401)
  t260 = (v6419 * v6298)
  t261 = concat(0x0, (((~(v6450) & ~(v6454)) == 1) ? 0x1 : 0x0))
  t262 = (v6458 ^ v6270)
  t263 = (v6460 - v6384)
  t264 = (v6467 - v6421)
  t265 = (v6483 + v6475)
  t266 = (v6485 * v6456)
  t267 = concat(0x0, (((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0))
  t268 = (v6411 - v6421)
  t269 = (v6384 + v6268)
  t270 = (v6524 + v6421)
  t271 = (v6516 - v6493)
  t272 = (v6532 + v6493)
  t273 = (v6540 * v6514)
  t274 = (v6548 + v6556)
  t275 = (v6570 ^ v6270)
  t276 = (v6579 - v6572)
  t277 = (v6391 + v6581)
  t278 = (v6589 * v6298)
  t279 = (v6612 ^ v6270)
  t280 = (v6572 + v6608)
  t281 = (v6614 - v6621)
  t282 = (v6637 + v6629)
  t283 = (v6581 - v6268)
  t284 = (v6679 - v6608)
  t285 = (v6639 * v6456)
  t286 = (v6687 - v6706)
  t287 = (v6621 + v6268)
  t288 = (v6718 + v6706)
  t289 = (v6710 * v6560)
  t290 = (v6726 + v6747)
  t291 = (v6759 ^ v6270)
  t292 = (v6768 ^ v6270)
  t293 = (v6770 - v6761)
  t294 = (v6785 + v6777)
  t295 = (v6787 * v6298)
  t296 = (v6795 + v6761)
  t297 = (v6807 ^ v6270)
  t298 = (v6809 - v6799)
  t299 = (v6835 + v6827)
  t300 = (v6837 * v6456)
  t301 = (v6304 - v6799)
  t302 = (v6849 - v6845)
  t303 = (v6865 + v6857)
  t304 = (v6799 + v6255)
  t305 = (v6875 + v6845)
  t306 = (v6867 * v6734)
  t307 = (v6891 + v6893)
  t308 = (v6959 ^ v6270)
  t309 = (v7499 + v6961)
  t310 = (v7481 - v7501)
  t311 = (v7517 + v7509)
  t312 = (v7527 ^ v7529)
  t313 = (v7531 - v6961)
  t314 = (v7519 * v7546)
  t315 = (v7538 - v7548)
  t316 = (v7560 + v7552)
  t317 = (v7548 + v7501)
  t318 = (v7578 + v7570)
  t319 = (v7562 * v6456)
  t320 = (v7580 + v7588)
  t321 = zext<?>(v8176)
  t322 = zext<?>(v8179)
  t323 = (v8200 * v8180)
  t324 = (v8399 - v8391)
  t325 = (v8409 + v8401)
  t326 = zext<?>(v8616)
  t327 = concat(extract<63:8>(v8617), (extract<7:0>(v7529) & (((~(v6450) & ~(v6454)) == 1) ? 0x1 : 0x0)))
  t328 = (v8628 - v8463)
  t329 = zext<?>(v8639)
  t330 = (v8630 * v8640)
  t331 = concat(extract<63:8>(v8640), 0x0)
  t332 = (v8839 - v8463)
  t333 = (v8846 - v8653)
  t334 = (v8862 + v8854)
  t335 = zext<?>(v9063)
  t336 = concat(extract<63:8>(v9064), (extract<7:0>(v7529) & (((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0)))
  t337 = (v9075 + v8463)
  t338 = (v9085 - v9077)
  t339 = zext<?>(v9096)
  t340 = (v9087 * v9097)
  t341 = (v9295 - v8463)
  t342 = (v9297 - v8653)
  t343 = (v9313 - v9110)
  t344 = (v9329 + v9321)
  t345 = (v9077 + v7013)
  t346 = (v9339 + v9110)
  t347 = (v9355 + v9347)
  t348 = (v9388 ^ v7529)
  t349 = (v9397 + v9390)
  t350 = zext<?>(v9407)
  t351 = concat(extract<63:8>(v9408), (extract<7:0>(v7529) ^ 0x3d))
  t352 = concat(extract<63:8>(v9408), ((extract<7:0>(v7529) ^ 0x3d) + 0xf4))
  t353 = (v9399 + v9462)
  t354 = (v9470 * v9478)
  t355 = zext<?>(v9484)
  t356 = concat(extract<63:8>(v9485), (extract<7:0>(v7529) ^ 0x3))
  t357 = concat(extract<63:8>(v9485), ((extract<7:0>(v7529) ^ 0x3) + 0x2a))
  t358 = (v9436 - v9511)
  t359 = -(v9480)
  t360 = (v9559 * v9583)
  t361 = (v9567 - v9585)
  t362 = (v9575 + v9585)
  t363 = (v9589 * v9640)
  t364 = (v9597 + v9647)
  t365 = (v9670 - v9672)
  t366 = (v9689 | v9618)
  t367 = (v9691 | v9682)
  t368 = (v9712 * v9674)
  t369 = (v9672 * v9718)
  t370 = (v9722 - v9714)
  t371 = (v9674 - v9714)
  t372 = (v9714 + v9720)
  t373 = (v9726 * v9583)
  t374 = (v9742 + v9750)
  t375 = (v9734 - v9750)
  t376 = (v9762 * v9640)
  t377 = (v9770 + v9754)
  t378 = (v9807 * v9800)
  t379 = (v9813 + v9809)
  t380 = (v9815 * v7041)
  t381 = (v10068 * v10049)
  t382 = -(v10070)
  t383 = (v10248 - v10070)
  t384 = (v10240 * v10258)
  t385 = (v10238 + v10260)
  t386 = (v10250 - v10260)
  t387 = (v10272 * v9640)
  t388 = (v10280 + v10264)
  t389 = (v10315 * v8180)
  t390 = -(v10323)
  t391 = (v10359 ^ v10361)
  t392 = (v10363 + v10343)
  t393 = (v10386 + v10378)
  t394 = (v10388 * v10258)
  t395 = (v10327 + v10400)
  t396 = (v10335 - v10400)
  t397 = (v10428 - v10396)
  t398 = (v10460 * v10476)
  t399 = (v10452 + v10478)
  t400 = (v10468 - v10478)
  t401 = concat(extract<63:8>(v10512), ~(extract<7:0>(v10512)))
  t402 = concat(extract<63:8>(v10396), ((v6429 == 1) ? 0x1 : 0x0))
  t403 = concat(extract<63:8>(v10512), (~(extract<7:0>(v10512)) | ((v6429 == 1) ? 0x1 : 0x0)))
  t404 = concat(extract<63:8>(v10575), 0x1)
  t405 = concat(extract<63:8>(v10575), (0x1 | ((v6429 == 1) ? 0x1 : 0x0)))
  t406 = zext<?>(v10620)
  t407 = zext<?>(v10623)
  t408 = zext<?>(v10632)
  t409 = zext<?>(v10635)
  t410 = (v10636 | v9620)
  t411 = (v10650 * v10643)
  t412 = (v10656 + v10652)
  t413 = (v10658 + 0x1)
  t414 = (v10666 * v7067)
  t415 = zext<?>(v10688)
  t416 = (v10696 * v10698)
  t417 = (v10712 * v10704)
  t418 = (v10725 - v10721)
  t419 = (v10704 - v10721)
  t420 = (v10735 * v10476)
  t421 = (v10733 + v10751)
  t422 = (v10743 - v10751)
  t423 = (v10832 * v10476)
  t424 = (v10846 - v10822)
  t425 = (v10848 - v10840)
  t426 = (v10858 - v10856)
  t427 = (v10874 + v10866)
  t428 = (v10822 + v10856)
  t429 = (v10884 + v10840)
  t430 = (v10900 + v10892)
  t431 = (v10933 + v10856)
  t432 = (v10935 + v9277)
  t433 = (v10978 * v8180)
  t434 = -(v10980)
  t435 = (v10992 + v10984)
  t436 = (v11014 + v11006)
  t437 = (v11016 * v8640)
  t438 = (v11006 - v11024)
  t439 = (v10976 + v11028)
  t440 = (v11056 + v11048)
  t441 = (v11058 * v10844)
  t442 = (v11048 - v11066)
  t443 = (v11078 + v11070)
  t444 = (v11092 + v10980)
  t445 = (v11108 + v11024)
  t446 = (v11124 + v11066)
  t447 = (v11148 + v11140)
  t448 = (v11150 + v9369)
  t449 = (v11332 * v11330)
  t450 = (v11338 >> 0x20)
  t451 = (v11347 >> 0x3c)
  t452 = (v11340 >> (zext<64>(extract<7:0>(v11349)) & 0x3f))
  t453 = (v11356 ^ v11334)
  t454 = (v11365 * v11330)
  t455 = (v11372 ^ v11326)
  t456 = (v11328 << 0x30)
  t457 = (v11383 | v11222)
  t458 = (v11397 * v11376)
  t459 = -(v11399)
  t460 = (v11415 * v11376)
  t461 = (v11421 ^ v11326)
  t462 = (v11423 ^ v11417)
  t463 = (v11437 * v11376)
  t464 = (v11443 - v11439)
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
  t549 = extract<63:56>(v3118)
  t550 = extract<55:48>(v3118)
  t551 = extract<47:40>(v3118)
  t552 = extract<39:32>(v3118)
  t553 = extract<31:24>(v3118)
  t554 = extract<23:16>(v3118)
  t555 = extract<15:8>(v3118)
  t556 = extract<63:56>(v3074)
  t557 = extract<55:48>(v3074)
  t558 = extract<47:40>(v3074)
  t559 = extract<39:32>(v3074)
  t560 = extract<31:24>(v3074)
  t561 = extract<23:16>(v3074)
  t562 = extract<15:8>(v3074)
  t563 = extract<63:56>(v3207)
  t564 = extract<55:48>(v3207)
  t565 = extract<47:40>(v3207)
  t566 = extract<39:32>(v3207)
  t567 = extract<31:24>(v3207)
  t568 = extract<23:16>(v3207)
  t569 = extract<15:8>(v3207)
  t570 = (((v3673 == 0) ? 0x1 : 0x0) & 0xd8)
  t571 = zext<?>(v3691)
  t572 = extract<63:56>(v3695)
  t573 = extract<55:48>(v3695)
  t574 = extract<47:40>(v3695)
  t575 = extract<39:32>(v3695)
  t576 = extract<31:24>(v3695)
  t577 = extract<23:16>(v3695)
  t578 = extract<15:8>(v3695)
  t579 = extract<63:56>(v3986)
  t580 = extract<55:48>(v3986)
  t581 = extract<47:40>(v3986)
  t582 = extract<39:32>(v3986)
  t583 = extract<31:24>(v3986)
  t584 = extract<23:16>(v3986)
  t585 = extract<15:8>(v3986)
  t586 = (v4066 - v4073)
  t587 = (extract<31:0>(v4085) & extract<31:0>(v4015))
  t588 = extract<63:56>(v4099)
  t589 = extract<55:48>(v4099)
  t590 = extract<47:40>(v4099)
  t591 = extract<39:32>(v4099)
  t592 = extract<31:24>(v4099)
  t593 = extract<23:16>(v4099)
  t594 = extract<15:8>(v4099)
  t595 = extract<63:56>(v4351)
  t596 = extract<55:48>(v4351)
  t597 = extract<47:40>(v4351)
  t598 = extract<39:32>(v4351)
  t599 = extract<31:24>(v4351)
  t600 = extract<23:16>(v4351)
  t601 = extract<15:8>(v4351)
  t602 = extract<63:56>(v4478)
  t603 = extract<55:48>(v4478)
  t604 = extract<47:40>(v4478)
  t605 = extract<39:32>(v4478)
  t606 = extract<31:24>(v4478)
  t607 = extract<23:16>(v4478)
  t608 = extract<15:8>(v4478)
  t609 = extract<63:56>(v4504)
  t610 = extract<55:48>(v4504)
  t611 = extract<47:40>(v4504)
  t612 = extract<39:32>(v4504)
  t613 = extract<31:24>(v4504)
  t614 = extract<23:16>(v4504)
  t615 = extract<15:8>(v4504)
  t616 = extract<63:56>(v4517)
  t617 = extract<55:48>(v4517)
  t618 = extract<47:40>(v4517)
  t619 = extract<39:32>(v4517)
  t620 = extract<31:24>(v4517)
  t621 = extract<23:16>(v4517)
  t622 = extract<15:8>(v4517)
  t623 = (v4561 - v4568)
  t624 = (0x1 & ((v4397 == 1) ? 0x1 : 0x0))
  t625 = zext<?>(v4582)
  t626 = (extract<31:0>(v4580) & v4583)
  t627 = extract<63:56>(v4587)
  t628 = extract<55:48>(v4587)
  t629 = extract<47:40>(v4587)
  t630 = extract<39:32>(v4587)
  t631 = extract<31:24>(v4586)
  t632 = extract<23:16>(v4586)
  t633 = extract<15:8>(v4586)
  t634 = (((v4748 == 1) ? 0x1 : 0x0) & 0x1)
  t635 = zext<?>(v4759)
  t636 = (extract<31:0>(v4763) & v4760)
  t637 = extract<63:56>(v4766)
  t638 = extract<55:48>(v4766)
  t639 = extract<47:40>(v4766)
  t640 = extract<39:32>(v4766)
  t641 = extract<31:24>(v4765)
  t642 = extract<23:16>(v4765)
  t643 = extract<15:8>(v4765)
  t644 = extract<63:56>(v4864)
  t645 = extract<55:48>(v4864)
  t646 = extract<47:40>(v4864)
  t647 = extract<39:32>(v4864)
  t648 = extract<31:24>(v4864)
  t649 = extract<23:16>(v4864)
  t650 = extract<15:8>(v4864)
  t651 = extract<63:56>(v5126)
  t652 = extract<55:48>(v5126)
  t653 = extract<47:40>(v5126)
  t654 = extract<39:32>(v5126)
  t655 = extract<31:24>(v5126)
  t656 = extract<23:16>(v5126)
  t657 = extract<15:8>(v5126)
  t658 = extract<63:56>(v5134)
  t659 = extract<55:48>(v5134)
  t660 = extract<47:40>(v5134)
  t661 = extract<39:32>(v5134)
  t662 = extract<31:24>(v5134)
  t663 = extract<23:16>(v5134)
  t664 = extract<15:8>(v5134)
  t665 = extract<63:56>(v5245)
  t666 = extract<55:48>(v5245)
  t667 = extract<47:40>(v5245)
  t668 = extract<39:32>(v5245)
  t669 = extract<31:24>(v5245)
  t670 = extract<23:16>(v5245)
  t671 = extract<15:8>(v5245)
  t672 = extract<63:56>(v5277)
  t673 = extract<55:48>(v5277)
  t674 = extract<47:40>(v5277)
  t675 = extract<39:32>(v5277)
  t676 = extract<31:24>(v5277)
  t677 = extract<23:16>(v5277)
  t678 = extract<15:8>(v5277)
  t679 = extract<63:56>(v5337)
  t680 = extract<55:48>(v5337)
  t681 = extract<47:40>(v5337)
  t682 = extract<39:32>(v5337)
  t683 = extract<31:24>(v5337)
  t684 = extract<23:16>(v5337)
  t685 = extract<15:8>(v5337)
  t686 = extract<63:56>(v5373)
  t687 = extract<55:48>(v5373)
  t688 = extract<47:40>(v5373)
  t689 = extract<39:32>(v5373)
  t690 = extract<31:24>(v5373)
  t691 = extract<23:16>(v5373)
  t692 = extract<15:8>(v5373)
  t693 = extract<63:56>(v5585)
  t694 = extract<55:48>(v5585)
  t695 = extract<47:40>(v5585)
  t696 = extract<39:32>(v5585)
  t697 = extract<31:24>(v5585)
  t698 = extract<23:16>(v5585)
  t699 = extract<15:8>(v5585)
  t700 = extract<63:56>(v5815)
  t701 = extract<55:48>(v5815)
  t702 = extract<47:40>(v5815)
  t703 = extract<39:32>(v5815)
  t704 = extract<31:24>(v5815)
  t705 = extract<23:16>(v5815)
  t706 = extract<15:8>(v5815)
  t707 = extract<63:56>(v5877)
  t708 = extract<55:48>(v5877)
  t709 = extract<47:40>(v5877)
  t710 = extract<39:32>(v5877)
  t711 = extract<31:24>(v5877)
  t712 = extract<23:16>(v5877)
  t713 = extract<15:8>(v5877)
  t714 = extract<63:56>(v6026)
  t715 = extract<55:48>(v6026)
  t716 = extract<47:40>(v6026)
  t717 = extract<39:32>(v6026)
  t718 = extract<31:24>(v6026)
  t719 = extract<23:16>(v6026)
  t720 = extract<15:8>(v6026)
  t721 = extract<63:56>(v6089)
  t722 = extract<55:48>(v6089)
  t723 = extract<47:40>(v6089)
  t724 = extract<39:32>(v6089)
  t725 = extract<31:24>(v6089)
  t726 = extract<23:16>(v6089)
  t727 = extract<15:8>(v6089)
  t728 = extract<63:56>(v6228)
  t729 = extract<55:48>(v6228)
  t730 = extract<47:40>(v6228)
  t731 = extract<39:32>(v6228)
  t732 = extract<31:24>(v6228)
  t733 = extract<23:16>(v6228)
  t734 = extract<15:8>(v6228)
  t735 = extract<63:56>(v6255)
  t736 = extract<55:48>(v6255)
  t737 = extract<47:40>(v6255)
  t738 = extract<39:32>(v6255)
  t739 = extract<31:24>(v6255)
  t740 = extract<23:16>(v6255)
  t741 = extract<15:8>(v6255)
  t742 = (v6270 - v6281)
  t743 = extract<63:56>(v6363)
  t744 = extract<55:48>(v6363)
  t745 = extract<47:40>(v6363)
  t746 = extract<39:32>(v6363)
  t747 = extract<31:24>(v6363)
  t748 = extract<23:16>(v6363)
  t749 = extract<15:8>(v6363)
  t750 = (v6270 - v6425)
  t751 = ((v6429 == 1) ? 0x1 : 0x0)
  t752 = (v6270 - v6439)
  t753 = (v6270 - v6497)
  t754 = extract<63:56>(v6270)
  t755 = extract<55:48>(v6270)
  t756 = extract<47:40>(v6270)
  t757 = extract<39:32>(v6270)
  t758 = extract<31:24>(v6270)
  t759 = extract<23:16>(v6270)
  t760 = extract<15:8>(v6270)
  t761 = extract<63:56>(v6921)
  t762 = extract<55:48>(v6921)
  t763 = extract<47:40>(v6921)
  t764 = extract<39:32>(v6921)
  t765 = extract<31:24>(v6921)
  t766 = extract<23:16>(v6921)
  t767 = extract<15:8>(v6921)
  t768 = extract<63:56>(v7013)
  t769 = extract<55:48>(v7013)
  t770 = extract<47:40>(v7013)
  t771 = extract<39:32>(v7013)
  t772 = extract<31:24>(v7013)
  t773 = extract<23:16>(v7013)
  t774 = extract<15:8>(v7013)
  t775 = extract<63:56>(v7028)
  t776 = extract<55:48>(v7028)
  t777 = extract<47:40>(v7028)
  t778 = extract<39:32>(v7028)
  t779 = extract<31:24>(v7028)
  t780 = extract<23:16>(v7028)
  t781 = extract<15:8>(v7028)
  t782 = extract<63:56>(v7041)
  t783 = extract<55:48>(v7041)
  t784 = extract<47:40>(v7041)
  t785 = extract<39:32>(v7041)
  t786 = extract<31:24>(v7041)
  t787 = extract<23:16>(v7041)
  t788 = extract<15:8>(v7041)
  t789 = extract<63:56>(v7054)
  t790 = extract<55:48>(v7054)
  t791 = extract<47:40>(v7054)
  t792 = extract<39:32>(v7054)
  t793 = extract<31:24>(v7054)
  t794 = extract<23:16>(v7054)
  t795 = extract<15:8>(v7054)
  t796 = extract<63:56>(v7067)
  t797 = extract<55:48>(v7067)
  t798 = extract<47:40>(v7067)
  t799 = extract<39:32>(v7067)
  t800 = extract<31:24>(v7067)
  t801 = extract<23:16>(v7067)
  t802 = extract<15:8>(v7067)
  t803 = extract<63:56>(v7080)
  t804 = extract<55:48>(v7080)
  t805 = extract<47:40>(v7080)
  t806 = extract<39:32>(v7080)
  t807 = extract<31:24>(v7080)
  t808 = extract<23:16>(v7080)
  t809 = extract<15:8>(v7080)
  t810 = extract<63:56>(v7093)
  t811 = extract<55:48>(v7093)
  t812 = extract<47:40>(v7093)
  t813 = extract<39:32>(v7093)
  t814 = extract<31:24>(v7093)
  t815 = extract<23:16>(v7093)
  t816 = extract<15:8>(v7093)
  t817 = extract<63:56>(v7108)
  t818 = extract<55:48>(v7108)
  t819 = extract<47:40>(v7108)
  t820 = extract<39:32>(v7108)
  t821 = extract<31:24>(v7108)
  t822 = extract<23:16>(v7108)
  t823 = extract<15:8>(v7108)
  t824 = extract<63:56>(v7592)
  t825 = extract<55:48>(v7592)
  t826 = extract<47:40>(v7592)
  t827 = extract<39:32>(v7592)
  t828 = extract<31:24>(v7592)
  t829 = extract<23:16>(v7592)
  t830 = extract<15:8>(v7592)
  t831 = extract<31:0>(v7529)
  t832 = (v8176 & extract<31:0>(v7546))
  t833 = extract<63:56>(v8180)
  t834 = extract<55:48>(v8180)
  t835 = extract<47:40>(v8180)
  t836 = extract<39:32>(v8180)
  t837 = extract<31:24>(v8179)
  t838 = extract<23:16>(v8179)
  t839 = extract<15:8>(v8179)
  t840 = (extract<7:0>(v7529) & (((~(v6450) & ~(v6454)) == 1) ? 0x1 : 0x0))
  t841 = zext<?>(v8638)
  t842 = extract<63:56>(v8640)
  t843 = extract<55:48>(v8640)
  t844 = extract<47:40>(v8640)
  t845 = extract<39:32>(v8640)
  t846 = extract<31:24>(v8639)
  t847 = extract<23:16>(v8639)
  t848 = extract<15:8>(v8639)
  t849 = (extract<7:0>(v7529) & (((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0))
  t850 = zext<?>(v9095)
  t851 = extract<63:56>(v9097)
  t852 = extract<55:48>(v9097)
  t853 = extract<47:40>(v9097)
  t854 = extract<39:32>(v9097)
  t855 = extract<31:24>(v9096)
  t856 = extract<23:16>(v9096)
  t857 = extract<15:8>(v9096)
  t858 = extract<63:56>(v9369)
  t859 = extract<55:48>(v9369)
  t860 = extract<47:40>(v9369)
  t861 = extract<39:32>(v9369)
  t862 = extract<31:24>(v9369)
  t863 = extract<23:16>(v9369)
  t864 = extract<15:8>(v9369)
  t865 = extract<63:56>(v9620)
  t866 = extract<55:48>(v9620)
  t867 = extract<47:40>(v9620)
  t868 = extract<39:32>(v9620)
  t869 = extract<63:56>(v9640)
  t870 = extract<55:48>(v9640)
  t871 = extract<47:40>(v9640)
  t872 = extract<39:32>(v9640)
  t873 = extract<63:56>(v9774)
  t874 = extract<55:48>(v9774)
  t875 = extract<47:40>(v9774)
  t876 = extract<39:32>(v9774)
  t877 = extract<31:24>(v9774)
  t878 = extract<23:16>(v9774)
  t879 = extract<15:8>(v9774)
  t880 = extract<63:56>(v9823)
  t881 = extract<55:48>(v9823)
  t882 = extract<47:40>(v9823)
  t883 = extract<39:32>(v9823)
  t884 = extract<31:24>(v9823)
  t885 = extract<23:16>(v9823)
  t886 = extract<15:8>(v9823)
  t887 = extract<63:56>(v9955)
  t888 = extract<55:48>(v9955)
  t889 = extract<47:40>(v9955)
  t890 = extract<39:32>(v9955)
  t891 = extract<31:24>(v9955)
  t892 = extract<23:16>(v9955)
  t893 = extract<15:8>(v9955)
  t894 = extract<63:56>(v10049)
  t895 = extract<55:48>(v10049)
  t896 = extract<47:40>(v10049)
  t897 = extract<39:32>(v10049)
  t898 = extract<31:24>(v10049)
  t899 = extract<23:16>(v10049)
  t900 = extract<15:8>(v10049)
  t901 = extract<63:56>(v10538)
  t902 = extract<55:48>(v10538)
  t903 = extract<47:40>(v10538)
  t904 = extract<39:32>(v10538)
  t905 = extract<31:24>(v10538)
  t906 = extract<23:16>(v10538)
  t907 = extract<15:8>(v10538)
  t908 = extract<63:56>(v9662)
  t909 = extract<55:48>(v9662)
  t910 = extract<47:40>(v9662)
  t911 = extract<39:32>(v9662)
  t912 = extract<31:24>(v9662)
  t913 = extract<23:16>(v9662)
  t914 = extract<15:8>(v9662)
  t915 = extract<63:56>(v10562)
  t916 = extract<55:48>(v10562)
  t917 = extract<47:40>(v10562)
  t918 = extract<39:32>(v10562)
  t919 = extract<31:24>(v10562)
  t920 = extract<23:16>(v10562)
  t921 = extract<15:8>(v10562)
  t922 = extract<63:56>(v10575)
  t923 = extract<55:48>(v10575)
  t924 = extract<47:40>(v10575)
  t925 = extract<39:32>(v10575)
  t926 = extract<31:24>(v10575)
  t927 = extract<23:16>(v10575)
  t928 = extract<15:8>(v10575)
  t929 = extract<63:56>(v10284)
  t930 = extract<55:48>(v10284)
  t931 = extract<47:40>(v10284)
  t932 = extract<39:32>(v10284)
  t933 = extract<31:24>(v10284)
  t934 = extract<23:16>(v10284)
  t935 = extract<15:8>(v10284)
  t936 = extract<63:56>(v10504)
  t937 = extract<55:48>(v10504)
  t938 = extract<47:40>(v10504)
  t939 = extract<39:32>(v10504)
  t940 = extract<31:24>(v10504)
  t941 = extract<23:16>(v10504)
  t942 = extract<15:8>(v10504)
  t943 = (~(extract<7:0>(v10512)) | ((v6429 == 1) ? 0x1 : 0x0))
  t944 = zext<?>(v10619)
  t945 = (v10620 & 0x1)
  t946 = (0x1 | ((v6429 == 1) ? 0x1 : 0x0))
  t947 = zext<?>(v10631)
  t948 = (v10632 & v10623)
  t949 = extract<63:56>(v10673)
  t950 = extract<55:48>(v10673)
  t951 = extract<47:40>(v10673)
  t952 = extract<39:32>(v10673)
  t953 = extract<31:24>(v10673)
  t954 = extract<23:16>(v10673)
  t955 = extract<15:8>(v10673)
  t956 = (v8179 & v10623)
  t957 = extract<63:56>(v10777)
  t958 = extract<55:48>(v10777)
  t959 = extract<47:40>(v10777)
  t960 = extract<39:32>(v10777)
  t961 = extract<31:24>(v10777)
  t962 = extract<23:16>(v10777)
  t963 = extract<15:8>(v10777)
  t964 = extract<63:56>(v10914)
  t965 = extract<55:48>(v10914)
  t966 = extract<47:40>(v10914)
  t967 = extract<39:32>(v10914)
  t968 = extract<31:24>(v10914)
  t969 = extract<23:16>(v10914)
  t970 = extract<15:8>(v10914)
  t971 = extract<63:56>(v10943)
  t972 = extract<55:48>(v10943)
  t973 = extract<47:40>(v10943)
  t974 = extract<39:32>(v10943)
  t975 = extract<31:24>(v10943)
  t976 = extract<23:16>(v10943)
  t977 = extract<15:8>(v10943)
  t978 = extract<63:56>(v11204)
  t979 = extract<55:48>(v11204)
  t980 = extract<47:40>(v11204)
  t981 = extract<39:32>(v11204)
  t982 = extract<31:24>(v11204)
  t983 = extract<23:16>(v11204)
  t984 = extract<15:8>(v11204)
  t985 = extract<63:56>(v11212)
  t986 = extract<55:48>(v11212)
  t987 = extract<47:40>(v11212)
  t988 = extract<39:32>(v11212)
  t989 = extract<31:24>(v11212)
  t990 = extract<23:16>(v11212)
  t991 = extract<15:8>(v11212)
  t992 = extract<63:56>(v11244)
  t993 = extract<55:48>(v11244)
  t994 = extract<47:40>(v11244)
  t995 = extract<39:32>(v11244)
  t996 = extract<31:24>(v11244)
  t997 = extract<23:16>(v11244)
  t998 = extract<15:8>(v11244)
  t999 = extract<63:56>(v11242)
  t1000 = extract<55:48>(v11242)
  t1001 = extract<47:40>(v11242)
  t1002 = extract<39:32>(v11242)
  t1003 = extract<31:24>(v11242)
  t1004 = extract<23:16>(v11242)
  t1005 = extract<15:8>(v11242)
  t1006 = extract<7:0>(v11390)
  t1007 = (0x2 * extract<7:0>(v11390))
  t1008 = (0x3 * extract<7:0>(v11390))
  t1009 = (0x4 * extract<7:0>(v11390))
  t1010 = (0x5 * extract<7:0>(v11390))
  t1011 = (0x6 * extract<7:0>(v11390))
  t1012 = (0x7 * extract<7:0>(v11390))
  t1013 = (0x8 * extract<7:0>(v11390))
  t1014 = (0x9 * extract<7:0>(v11390))
  t1015 = (0xa * extract<7:0>(v11390))
  t1016 = (0xb * extract<7:0>(v11390))
  t1017 = (0xc * extract<7:0>(v11390))
  t1018 = (0xd * extract<7:0>(v11390))
  t1019 = (0xe * extract<7:0>(v11390))
  t1020 = (0xf * extract<7:0>(v11390))
  t1021 = (0x10 * extract<7:0>(v11390))
  t1022 = (0x11 * extract<7:0>(v11390))
  t1023 = (0x12 * extract<7:0>(v11390))
  t1024 = (0x13 * extract<7:0>(v11390))
  t1025 = (0x14 * extract<7:0>(v11390))
  t1026 = (0x15 * extract<7:0>(v11390))
  t1027 = (0x16 * extract<7:0>(v11390))
  t1028 = (0x17 * extract<7:0>(v11390))
  t1029 = (0x18 * extract<7:0>(v11390))
  t1030 = (0x19 * extract<7:0>(v11390))
  t1031 = (0x1a * extract<7:0>(v11390))
  t1032 = (0x1b * extract<7:0>(v11390))
  t1033 = (0x1c * extract<7:0>(v11390))
  t1034 = (0x1d * extract<7:0>(v11390))
  t1035 = (0x1e * extract<7:0>(v11390))
  t1036 = (0x1f * extract<7:0>(v11390))
  t1037 = (0x20 * extract<7:0>(v11390))
  t1038 = (0x21 * extract<7:0>(v11390))
  t1039 = (0x22 * extract<7:0>(v11390))
  t1040 = (0x23 * extract<7:0>(v11390))
  t1041 = (0x24 * extract<7:0>(v11390))
  t1042 = (0x25 * extract<7:0>(v11390))
  t1043 = (0x26 * extract<7:0>(v11390))
  t1044 = (0x27 * extract<7:0>(v11390))
  t1045 = (0x28 * extract<7:0>(v11390))
  t1046 = (0x29 * extract<7:0>(v11390))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142867ee4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a43732: mov rbp, rsp
    rbp = v2770;

    // 0x142a4373c: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142a43748: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142a4375e: mov r11, rax
    r11 = v2809;

    // 0x142a4377c: mov rax, rdx
    rax = v2792;

    // 0x142a437c0: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142a437d5: setb bl
    rbx = t1;

    // 0x142a437db: or bl, dl
    rbx = t2;

    // 0x142a437e0: imul rsi, rcx
    rsi = v2869;

    // 0x142a437ee: mov r10, r8
    r10 = v2907;

    // 0x142a437f1: xor r10, r9
    r10 = t3;

    // 0x142a437f4: imul r10, r9
    r10 = t4;

    // 0x142a437f8: mov rcx, r10
    rcx = v2949;

    // 0x142a437fb: shr rcx, 0x3c
    rcx = t5;

    // 0x142a437ff: mov rax, r10
    rax = v2949;

    // 0x142a43802: shr rax, 0x20
    rax = t6;

    // 0x142a43806: shr rax, cl
    rax = t7;

    // 0x142a43813: xor rax, r10
    rax = t8;

    // 0x142a43816: imul rax, r9
    rax = t9;

    // 0x142a43824: mov r10, r8
    r10 = v2907;

    // 0x142a43827: xor r10, rsi
    r10 = t10;

    // 0x142a4382a: imul r10, rsi
    r10 = t11;

    // 0x142a4382e: mov rcx, r10
    rcx = v3027;

    // 0x142a43831: shr rcx, 0x3c
    rcx = t12;

    // 0x142a43835: mov r9, r10
    r9 = v3027;

    // 0x142a43838: shr r9, 0x20
    r9 = t13;

    // 0x142a4383c: shr r9, cl
    r9 = t14;

    // 0x142a4383f: xor r9, r10
    r9 = t15;

    // 0x142a43842: imul r9, rsi
    r9 = t16;

    // 0x142a43846: xor r9, rax
    r9 = t17;

    // 0x142a43849: mov rdx, rax
    rdx = v3012;

    // 0x142a43856: mov r11, r8
    r11 = v2907;

    // 0x142a43859: xor r11, r10
    r11 = t18;

    // 0x142a4385c: imul r11, r10
    r11 = t19;

    // 0x142a43860: mov rcx, r11
    rcx = v3087;

    // 0x142a43863: shr rcx, 0x3c
    rcx = t20;

    // 0x142a43867: mov rsi, r11
    rsi = v3087;

    // 0x142a4386a: shr rsi, 0x20
    rsi = t21;

    // 0x142a4386e: shr rsi, cl
    rsi = t22;

    // 0x142a4387b: xor rax, r9
    rax = t23;

    // 0x142a43882: xor rsi, r11
    rsi = t24;

    // 0x142a43885: imul rsi, r10
    rsi = t25;

    // 0x142a43889: xor rsi, rdx
    rsi = t26;

    // 0x142a4389d: mov r10, r8
    r10 = v2907;

    // 0x142a438a0: xor r10, r9
    r10 = t27;

    // 0x142a438a3: imul r10, r9
    r10 = t28;

    // 0x142a438a7: mov rcx, r10
    rcx = v3176;

    // 0x142a438aa: shr rcx, 0x3c
    rcx = t29;

    // 0x142a438ae: mov r11, r10
    r11 = v3176;

    // 0x142a438b1: shr r11, 0x20
    r11 = t30;

    // 0x142a438b5: shr r11, cl
    r11 = t31;

    // 0x142a438c2: xor rdi, rsi
    rdi = t32;

    // 0x142a438c9: xor r11, r10
    r11 = t33;

    // 0x142a438cc: imul r11, r9
    r11 = t34;

    // 0x142a438d0: xor r11, rdx
    r11 = t35;

    // 0x142a438d3: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142a438f0: xor r9, r11
    r9 = t36;

    // 0x142a438f3: sete al
    rax = t37;

    // 0x142a43904: mov r11, rdx
    r11 = v3243;

    // 0x142a43907: xor r11, r10
    r11 = v3285;

    // 0x142a4390e: mov rcx, r11
    rcx = v3296;

    // 0x142a43915: mov rsi, r11
    rsi = v3296;

    // 0x142a4392c: mov r15, rdx
    r15 = v3243;

    // 0x142a4392f: xor r15, r14
    r15 = v3332;

    // 0x142a43936: mov rcx, r15
    rcx = v3343;

    // 0x142a4393d: mov r11, r15
    r11 = v3343;

    // 0x142a4395f: mov r14, rdx
    r14 = v3243;

    // 0x142a43969: xor r14, r10
    r14 = v3394;

    // 0x142a43970: mov rcx, r14
    rcx = v3416;

    // 0x142a43977: mov r15, r14
    r15 = v3416;

    // 0x142a43998: mov rax, rsi
    rax = v3372;

    // 0x142a439b2: mov bl, byte ptr [rbp - 0x20]
    rbx = t2;

    // 0x142a439c9: xor rdx, r14
    rdx = v3514;

    // 0x142a439d0: mov rcx, rdx
    rcx = v3523;

    // 0x142a439d7: mov rsi, r12
    rsi = v2673;

    // 0x142a439da: mov r12, rdx
    r12 = v3523;

    // 0x142a43a13: mov rbx, r13
    rbx = v2805;

    // 0x142a43a20: or rdx, r10
    rdx = v3619;

    // 0x142a43a23: mov r10, rdx
    r10 = v3632;

    // 0x142a43a2f: or r9, rdi
    r9 = t38;

    // 0x142a43a32: or r9, qword ptr [rbp - 8]
    r9 = t39;

    // 0x142a43a36: setne dl
    rdx = t40;

    // 0x142a43a39: or dl, al
    rdx = t40;

    // 0x142a43a3b: and dl, cl
    rdx = t41;

    // 0x142a43a3d: movzx ecx, dl
    rcx = t42;

    // 0x142a43a40: or rcx, r10
    rcx = t43;

    // 0x142a43a51: imul rax, rcx
    rax = t44;

    // 0x142a43a5f: add rcx, rax
    rcx = t45;

    // 0x142a43a62: mov rdi, rcx
    rdi = v3721;

    // 0x142a43a65: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x142a43a73: mov r10, rax
    r10 = v3731;

    // 0x142a43a76: xor r10, r9
    r10 = t46;

    // 0x142a43a79: imul r10, r9
    r10 = t47;

    // 0x142a43a7d: mov rcx, r10
    rcx = v3744;

    // 0x142a43a80: shr rcx, 0x3c
    rcx = t48;

    // 0x142a43a84: mov rdx, r10
    rdx = v3744;

    // 0x142a43a87: shr rdx, 0x20
    rdx = t49;

    // 0x142a43a8b: shr rdx, cl
    rdx = t50;

    // 0x142a43a8e: xor rdx, r10
    rdx = t51;

    // 0x142a43a9b: mov r14, rax
    r14 = v3731;

    // 0x142a43a9e: xor r14, r11
    r14 = t52;

    // 0x142a43aa1: imul r14, r11
    r14 = t53;

    // 0x142a43aa5: mov rcx, r14
    rcx = v3791;

    // 0x142a43aa8: shr rcx, 0x3c
    rcx = t54;

    // 0x142a43aac: mov r10, r14
    r10 = v3791;

    // 0x142a43aaf: shr r10, 0x20
    r10 = t55;

    // 0x142a43ab3: shr r10, cl
    r10 = t56;

    // 0x142a43ab6: imul rdx, r9
    rdx = t57;

    // 0x142a43aba: xor r10, r14
    r10 = t58;

    // 0x142a43abd: imul r10, r11
    r10 = t59;

    // 0x142a43ac1: xor r10, rdx
    r10 = t60;

    // 0x142a43ace: mov r14, rax
    r14 = v3731;

    // 0x142a43ad1: xor r14, r11
    r14 = t61;

    // 0x142a43ad4: imul r14, r11
    r14 = t62;

    // 0x142a43ad8: mov rcx, r14
    rcx = v3853;

    // 0x142a43adb: shr rcx, 0x3c
    rcx = t63;

    // 0x142a43adf: mov r15, r14
    r15 = v3853;

    // 0x142a43ae2: shr r15, 0x20
    r15 = t64;

    // 0x142a43ae6: shr r15, cl
    r15 = t65;

    // 0x142a43af3: add r9, r10
    r9 = t66;

    // 0x142a43af6: xor r15, r14
    r15 = t67;

    // 0x142a43af9: imul r15, r11
    r15 = t68;

    // 0x142a43afd: xor r15, rdx
    r15 = t69;

    // 0x142a43b0a: xor r11, r15
    r11 = t70;

    // 0x142a43b17: mov r14, rax
    r14 = v3731;

    // 0x142a43b1a: xor r14, r10
    r14 = t71;

    // 0x142a43b1d: imul r14, r10
    r14 = t72;

    // 0x142a43b21: mov rcx, r14
    rcx = v3930;

    // 0x142a43b24: shr rcx, 0x3c
    rcx = t73;

    // 0x142a43b28: mov r15, r14
    r15 = v3930;

    // 0x142a43b2b: shr r15, 0x20
    r15 = t74;

    // 0x142a43b2f: shr r15, cl
    r15 = t75;

    // 0x142a43b32: xor r15, r14
    r15 = t76;

    // 0x142a43b35: imul r15, r10
    r15 = t77;

    // 0x142a43b39: xor r15, rdx
    r15 = t78;

    // 0x142a43b46: xor rcx, r15
    rcx = t79;

    // 0x142a43b49: imul rdi, qword ptr [rsi + 0x50]
    rdi = t80;

    // 0x142a43b58: or rcx, r11
    rcx = t81;

    // 0x142a43b5b: sete r10b
    r10 = t82;

    // 0x142a43b69: xor rax, r11
    rax = t83;

    // 0x142a43b6c: imul rax, r11
    rax = t84;

    // 0x142a43b70: mov rcx, rax
    rcx = v4026;

    // 0x142a43b73: shr rcx, 0x3c
    rcx = t85;

    // 0x142a43b77: mov r14, rax
    r14 = v4026;

    // 0x142a43b7a: shr r14, 0x20
    r14 = t86;

    // 0x142a43b7e: shr r14, cl
    r14 = t87;

    // 0x142a43b81: xor r14, rax
    r14 = t88;

    // 0x142a43b84: imul r14, r11
    r14 = t89;

    // 0x142a43b88: xor r14, rdx
    r14 = t90;

    // 0x142a43b9d: sete al
    rax = t91;

    // 0x142a43ba0: and eax, r10d
    rax = t92;

    // 0x142a43ba3: imul rax, r9
    rax = t93;

    // 0x142a43ba7: mov r12, rax
    r12 = v4095;

    // 0x142a43bc6: mov r11, r8
    r11 = v2907;

    // 0x142a43bc9: xor r11, r10
    r11 = t94;

    // 0x142a43bcc: imul r11, r10
    r11 = t95;

    // 0x142a43bd0: mov rcx, r11
    rcx = v4131;

    // 0x142a43bd3: shr rcx, 0x3c
    rcx = t96;

    // 0x142a43bd7: mov rdx, r11
    rdx = v4131;

    // 0x142a43bda: shr rdx, 0x20
    rdx = t97;

    // 0x142a43bde: shr rdx, cl
    rdx = t98;

    // 0x142a43beb: mov r15, r8
    r15 = v2907;

    // 0x142a43bee: xor r15, r14
    r15 = t99;

    // 0x142a43bf1: imul r15, r14
    r15 = t100;

    // 0x142a43bf5: mov rcx, r15
    rcx = v4171;

    // 0x142a43bf8: shr rcx, 0x3c
    rcx = t101;

    // 0x142a43bfc: mov r9, r15
    r9 = v4171;

    // 0x142a43bff: shr r9, 0x20
    r9 = t102;

    // 0x142a43c03: shr r9, cl
    r9 = t103;

    // 0x142a43c06: xor rdx, r11
    rdx = t104;

    // 0x142a43c09: imul rdx, r10
    rdx = t105;

    // 0x142a43c0d: xor r9, r15
    r9 = t106;

    // 0x142a43c10: imul r9, r14
    r9 = t107;

    // 0x142a43c14: xor rdx, r9
    rdx = t108;

    // 0x142a43c21: xor r10, rdx
    r10 = t109;

    // 0x142a43c2e: mov r11, r8
    r11 = v2907;

    // 0x142a43c31: xor r11, rdx
    r11 = t110;

    // 0x142a43c34: imul r11, rdx
    r11 = t111;

    // 0x142a43c38: mov rcx, r11
    rcx = v4249;

    // 0x142a43c3b: shr rcx, 0x3c
    rcx = t112;

    // 0x142a43c3f: mov r14, r11
    r14 = v4249;

    // 0x142a43c42: shr r14, 0x20
    r14 = t113;

    // 0x142a43c46: shr r14, cl
    r14 = t114;

    // 0x142a43c49: xor r14, r11
    r14 = t115;

    // 0x142a43c4c: imul r14, rdx
    r14 = t116;

    // 0x142a43c50: xor r14, r9
    r14 = t117;

    // 0x142a43c5d: xor rcx, r14
    rcx = t118;

    // 0x142a43c77: mov r13, r12
    r13 = v4099;

    // 0x142a43c7a: neg r13
    r13 = t119;

    // 0x142a43c8e: sub rdx, r12
    rdx = t120;

    // 0x142a43c91: add rdx, 0xb6f38
    rdx = t121;

    // 0x142a43c98: imul rdx, r11
    rdx = v4380;

    // 0x142a43c9c: or rcx, r10
    rcx = t122;

    // 0x142a43c9f: sete r10b
    r10 = t123;

    // 0x142a43cad: mov r14, r8
    r14 = v2907;

    // 0x142a43cb0: xor r14, r11
    r14 = t124;

    // 0x142a43cb3: imul r14, r11
    r14 = t125;

    // 0x142a43cb7: mov rcx, r14
    rcx = v4412;

    // 0x142a43cba: shr rcx, 0x3c
    rcx = t126;

    // 0x142a43cbe: mov r12, r14
    r12 = v4412;

    // 0x142a43cc1: shr r12, 0x20
    r12 = t127;

    // 0x142a43cc5: shr r12, cl
    r12 = t128;

    // 0x142a43ccc: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x142a43cde: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x142a43cec: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x142a43cfa: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x142a43d08: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x142a43d20: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2986;

    // 0x142a43d2c: xor r12, r14
    r12 = t129;

    // 0x142a43d2f: imul r12, r11
    r12 = t130;

    // 0x142a43d33: and al, r10b
    rax = t131;

    // 0x142a43d36: xor r12, r9
    r12 = t132;

    // 0x142a43d4b: sete cl
    rcx = t133;

    // 0x142a43d4e: movzx eax, al
    rax = t134;

    // 0x142a43d51: and ecx, eax
    rcx = t135;

    // 0x142a43d53: mov r10, rcx
    r10 = v4587;

    // 0x142a43d64: mov rsi, r8
    rsi = v2907;

    // 0x142a43d67: xor rsi, rax
    rsi = t136;

    // 0x142a43d6a: imul rsi, rax
    rsi = t137;

    // 0x142a43d6e: mov rcx, rsi
    rcx = v4618;

    // 0x142a43d71: shr rcx, 0x3c
    rcx = t138;

    // 0x142a43d75: mov r15, rsi
    r15 = v4618;

    // 0x142a43d78: shr r15, 0x20
    r15 = t139;

    // 0x142a43d7c: shr r15, cl
    r15 = t140;

    // 0x142a43d7f: xor r15, rsi
    r15 = t141;

    // 0x142a43d82: imul r15, rax
    r15 = t142;

    // 0x142a43d86: xor r15, r9
    r15 = t143;

    // 0x142a43d89: sub r13, rdx
    r13 = t144;

    // 0x142a43d96: add r9, r15
    r9 = t145;

    // 0x142a43d99: add r9, r13
    r9 = t146;

    // 0x142a43d9c: imul r9, r10
    r9 = t147;

    // 0x142a43da2: mov sil, byte ptr [rbp - 0x48]
    rsi = t148;

    // 0x142a43da9: sub r13, r9
    r13 = t149;

    // 0x142a43db6: add r10, r13
    r10 = t150;

    // 0x142a43dc3: imul r10, rax
    r10 = v4716;

    // 0x142a43dc7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3207;

    // 0x142a43dcb: or rcx, qword ptr [rbp - 8]
    rcx = t151;

    // 0x142a43dcf: sete cl
    rcx = t152;

    // 0x142a43dd2: and cl, sil
    rcx = t153;

    // 0x142a43dd5: movzx ecx, cl
    rcx = t154;

    // 0x142a43dd8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3272;

    // 0x142a43ddc: and esi, ecx
    rsi = t155;

    // 0x142a43dec: xor r8, rdi
    r8 = t156;

    // 0x142a43def: imul r8, rdi
    r8 = t157;

    // 0x142a43df3: mov rcx, r8
    rcx = v4793;

    // 0x142a43df6: shr rcx, 0x3c
    rcx = t158;

    // 0x142a43dfa: mov r11, r8
    r11 = v4793;

    // 0x142a43dfd: shr r11, 0x20
    r11 = t159;

    // 0x142a43e01: shr r11, cl
    r11 = t160;

    // 0x142a43e04: xor r11, r8
    r11 = t161;

    // 0x142a43e07: imul r11, rdi
    r11 = t162;

    // 0x142a43e0b: xor r11, qword ptr [rbp - 0xa0]
    r11 = t163;

    // 0x142a43e12: lea rcx, [r11 + r13]
    rcx = t164;

    // 0x142a43e16: sub rcx, r10
    rcx = t165;

    // 0x142a43e23: add rdi, rcx
    rdi = t166;

    // 0x142a43e26: imul rdi, rsi
    rdi = t167;

    // 0x142a43e2a: lea rax, [r10 + rdi]
    rax = t168;

    // 0x142a43e32: mov rbx, r13
    rbx = v4706;

    // 0x142a43e35: sub rbx, rax
    rbx = t169;

    // 0x142a43e38: mov r14, qword ptr [rbp - 0x10]
    r14 = v4325;

    // 0x142a43e3c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3243;

    // 0x142a43e55: add r12, r8
    r12 = v4889;

    // 0x142a43e7c: mov rax, r8
    rax = v4889;

    // 0x142a43e89: xor rax, rsi
    rax = v4945;

    // 0x142a43e90: mov rcx, rax
    rcx = v4954;

    // 0x142a43e97: mov r8, rax
    r8 = v4954;

    // 0x142a43eab: add rcx, rbx
    rcx = t170;

    // 0x142a43ec0: add r13, r8
    r13 = t171;

    // 0x142a43ec3: sub r13, r10
    r13 = t172;

    // 0x142a43ec6: sub r13, rdi
    r13 = t173;

    // 0x142a43ec9: imul rcx, qword ptr [rbp - 0x80]
    rcx = v4985;

    // 0x142a43ece: sub r13, rcx
    r13 = t174;

    // 0x142a43edb: add rsi, r13
    rsi = t175;

    // 0x142a43ede: mov rax, qword ptr [rbp - 0x18]
    rax = v4099;

    // 0x142a43ee2: mov r8, qword ptr [rbp - 0x68]
    r8 = v4452;

    // 0x142a43ee6: add rax, r8
    rax = t176;

    // 0x142a43ee9: add rdx, rax
    rdx = t177;

    // 0x142a43eec: add rdx, r9
    rdx = t178;

    // 0x142a43eef: add rdx, qword ptr [rbp - 8]
    rdx = t179;

    // 0x142a43ef3: add rdx, rcx
    rdx = t180;

    // 0x142a43f00: add rax, rdx
    rax = t181;

    // 0x142a43f08: add rax, rsi
    rax = v5114;

    // 0x142a43f0b: mov rdi, rax
    rdi = v5126;

    // 0x142a43f1c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2792;

    // 0x142a43f24: mov r9, qword ptr [rbp - 0x98]
    r9 = v4465;

    // 0x142a43f3b: mov r13, qword ptr [rbp - 0x88]
    r13 = v4724;

    // 0x142a43f42: imul rcx, r13
    rcx = v5167;

    // 0x142a43f67: imul rdx, qword ptr [rbp - 0x28]
    rdx = t182;

    // 0x142a43f6c: add rdx, rcx
    rdx = t183;

    // 0x142a43f6f: add r9, rdx
    r9 = t184;

    // 0x142a43f72: neg rdx
    rdx = t185;

    // 0x142a43f75: imul rdx, qword ptr [rbp - 0x78]
    rdx = v5233;

    // 0x142a43f7a: add rdx, r9
    rdx = t186;

    // 0x142a43f7d: mov r10, qword ptr [rbp - 0x60]
    r10 = v3536;

    // 0x142a43f88: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3986;

    // 0x142a43f9d: mov r9, qword ptr [rbp - 0x90]
    r9 = v2805;

    // 0x142a43fa7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4478;

    // 0x142a43fae: sub rdx, rax
    rdx = t187;

    // 0x142a43fbb: add rcx, rdx
    rcx = t188;

    // 0x142a43fcb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3695;

    // 0x142a43fcf: imul rcx, rdi
    rcx = t189;

    // 0x142a43fd3: add rdx, rcx
    rdx = t190;

    // 0x142a43fee: imul rax, rdi
    rax = t191;

    // 0x142a43ff2: add rax, qword ptr [rbp - 0x50]
    rax = t192;

    // 0x142a4401c: mov rcx, r8
    rcx = v5070;

    // 0x142a4402f: mov r10, qword ptr [rbp - 0x10]
    r10 = v4325;

    // 0x142a44033: imul rdx, r10
    rdx = v5430;

    // 0x142a4404b: add rsi, r15
    rsi = t193;

    // 0x142a4404e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4587;

    // 0x142a44052: imul rsi, rdx
    rsi = t194;

    // 0x142a44063: sub rcx, rsi
    rcx = t195;

    // 0x142a44070: add rdi, rcx
    rdi = t196;

    // 0x142a44073: mov r14, r13
    r14 = v5175;

    // 0x142a44076: imul rdi, r13
    rdi = v5507;

    // 0x142a4407a: add rdi, rsi
    rdi = t197;

    // 0x142a4407d: sub r11, rdi
    r11 = t198;

    // 0x142a44080: add rbx, r11
    rbx = t199;

    // 0x142a4408d: imul rsi, r10
    rsi = v5545;

    // 0x142a4409b: imul r10, r8
    r10 = v5551;

    // 0x142a4409f: mov r11, qword ptr [rbp - 0x30]
    r11 = v4911;

    // 0x142a440a3: add r11, rax
    r11 = v5394;

    // 0x142a440a6: mov r8, rdx
    r8 = v5481;

    // 0x142a440ad: mov r15, r11
    r15 = v5569;

    // 0x142a440bd: imul rdx, r8
    rdx = t200;

    // 0x142a440c5: mov r8, qword ptr [rbp - 0x28]
    r8 = v4766;

    // 0x142a440c9: imul rbx, r8
    rbx = t201;

    // 0x142a440cd: sub r10, rdx
    r10 = t202;

    // 0x142a440da: add r13, r10
    r13 = t203;

    // 0x142a440dd: imul r13, r14
    r13 = v5616;

    // 0x142a440e1: sub r10, r13
    r10 = t204;

    // 0x142a440ee: add r11, r10
    r11 = t205;

    // 0x142a440f1: imul r11, r8
    r11 = t206;

    // 0x142a440f5: or r8, r14
    r8 = t207;

    // 0x142a440f8: add r12, r15
    r12 = v5573;

    // 0x142a440fb: sub rax, r15
    rax = v5394;

    // 0x142a440fe: mov r14, qword ptr [rbp - 0x38]
    r14 = v4928;

    // 0x142a44102: add r14, rax
    r14 = v5665;

    // 0x142a44109: add r12, r14
    r12 = v5683;

    // 0x142a4410c: sub rax, r14
    rax = v5665;

    // 0x142a44114: add rax, r12
    rax = v5687;

    // 0x142a44117: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3536;

    // 0x142a4412c: mov r15, r9
    r15 = v5292;

    // 0x142a44132: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4504;

    // 0x142a44139: sub rax, r12
    rax = t208;

    // 0x142a44146: add r14, rax
    r14 = t209;

    // 0x142a44149: imul r14, r8
    r14 = t210;

    // 0x142a44157: imul rax, r12
    rax = t211;

    // 0x142a4415b: sub rax, r14
    rax = t212;

    // 0x142a4415e: mov r9, qword ptr [rbp - 0x80]
    r9 = v3619;

    // 0x142a44162: imul rax, r9
    rax = v5769;

    // 0x142a44166: add rax, r14
    rax = t213;

    // 0x142a44169: add r12, rax
    r12 = t214;

    // 0x142a4416c: mov r8, r12
    r8 = v5791;

    // 0x142a4416f: neg rax
    rax = t215;

    // 0x142a44172: mov r12, qword ptr [rbp - 0x20]
    r12 = v3595;

    // 0x142a4417a: add rax, r8
    rax = v5799;

    // 0x142a44191: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4517;

    // 0x142a44198: sub r14, rax
    r14 = t216;

    // 0x142a441a5: add r8, r14
    r8 = t217;

    // 0x142a441a8: imul r8, qword ptr [rbp - 0x70]
    r8 = t218;

    // 0x142a441ba: add r14, r8
    r14 = t219;

    // 0x142a441c4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5400;

    // 0x142a441c8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5440;

    // 0x142a441d0: add rax, rdi
    rax = t220;

    // 0x142a441d3: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4491;

    // 0x142a441da: mov r15, qword ptr [rbp - 0x68]
    r15 = v4452;

    // 0x142a441e1: mov r8, r15
    r8 = v5914;

    // 0x142a441e4: sub r8, rdi
    r8 = t221;

    // 0x142a441e7: sub r8, rcx
    r8 = t222;

    // 0x142a441ea: add r8, qword ptr [rbp - 0x48]
    r8 = t223;

    // 0x142a441ee: sub r8, rdx
    r8 = t224;

    // 0x142a441f1: add rax, rbx
    rax = t225;

    // 0x142a441f4: sub r8, rbx
    r8 = t226;

    // 0x142a44201: sub rdx, rax
    rdx = t227;

    // 0x142a44204: imul rdx, r9
    rdx = v5974;

    // 0x142a44208: sub r8, rdx
    r8 = t228;

    // 0x142a44215: add rdi, r8
    rdi = t229;

    // 0x142a44218: add rdx, rax
    rdx = t230;

    // 0x142a44225: add rax, rdx
    rax = t231;

    // 0x142a4422c: add rax, rdi
    rax = v6014;

    // 0x142a4422f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3536;

    // 0x142a4423a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4351;

    // 0x142a44241: sub rdx, r14
    rdx = t232;

    // 0x142a4424e: add rax, rdx
    rax = t233;

    // 0x142a44251: add r15, qword ptr [rbp - 0x18]
    r15 = t234;

    // 0x142a4425f: add rdx, r15
    rdx = t235;

    // 0x142a44262: imul rax, r9
    rax = v6059;

    // 0x142a44266: add rdx, rax
    rdx = t236;

    // 0x142a44270: sub r10, r11
    r10 = t237;

    // 0x142a4427d: add rax, r10
    rax = t238;

    // 0x142a44280: imul rax, r9
    rax = v6118;

    // 0x142a44284: sub r10, rax
    r10 = t239;

    // 0x142a44291: add rdx, r10
    rdx = t240;

    // 0x142a4429b: add rsi, qword ptr [rbp - 0x10]
    rsi = t241;

    // 0x142a4429f: add rsi, r13
    rsi = t242;

    // 0x142a442a2: add rsi, r11
    rsi = t243;

    // 0x142a442a5: add rsi, rax
    rsi = t244;

    // 0x142a442a8: add rsi, rdx
    rsi = v6184;

    // 0x142a442b5: add rax, rsi
    rax = t245;

    // 0x142a442b8: add rax, qword ptr [rbp - 8]
    rax = t246;

    // 0x142a442bc: mov r12, rdi
    r12 = v6034;

    // 0x142a442c6: pop rbp
    rbp = v2057;

    // 0x141837c5b: mov rbp, rsp
    rbp = v6233;

    // 0x141837c65: mov r8, qword ptr [r12 + 0xa8]
    r8 = v5373;

    // 0x141837c71: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141837c79: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v6089;

    // 0x141837c8b: xor rbx, r13
    rbx = t247;

    // 0x141837c9e: seta r10b
    r10 = t248;

    // 0x141837ca9: mov rcx, rdx
    rcx = v6300;

    // 0x141837cac: sub rcx, r8
    rcx = t249;

    // 0x141837caf: mov rsi, rcx
    rsi = v6304;

    // 0x141837cb2: sub rsi, rbx
    rsi = t250;

    // 0x141837cbf: add rdi, rsi
    rdi = t251;

    // 0x141837cc2: imul rdi, r10
    rdi = t252;

    // 0x141837cc6: add rbx, r8
    rbx = t253;

    // 0x141837cc9: add rbx, rdi
    rbx = t254;

    // 0x141837cd6: xor rsi, r13
    rsi = t255;

    // 0x141837ce3: add rdi, rsi
    rdi = t256;

    // 0x141837cf4: xor r14, r13
    r14 = t257;

    // 0x141837cfa: mov rdi, rdx
    rdi = v6391;

    // 0x141837cfd: sub rdi, r14
    rdi = t258;

    // 0x141837d0a: add rsi, rdi
    rsi = t259;

    // 0x141837d0d: mov rdi, rsi
    rdi = v6411;

    // 0x141837d10: imul rdi, r10
    rdi = t260;

    // 0x141837d34: seta al
    rax = t261;

    // 0x141837d41: xor r8, r13
    r8 = t262;

    // 0x141837d44: sub r8, r14
    r8 = t263;

    // 0x141837d47: sub r8, rdi
    r8 = t264;

    // 0x141837d54: add r9, r8
    r9 = t265;

    // 0x141837d57: imul r9, rax
    r9 = t266;

    // 0x141837d6b: seta r15b
    r15 = t267;

    // 0x141837d6f: sub rsi, rdi
    rsi = t268;

    // 0x141837d72: add r14, r11
    r14 = t269;

    // 0x141837d75: add r14, rdi
    r14 = t270;

    // 0x141837d78: sub rsi, r9
    rsi = t271;

    // 0x141837d7b: add r14, r9
    r14 = t272;

    // 0x141837d7e: imul rsi, r15
    rsi = t273;

    // 0x141837d82: mov r9, r15
    r9 = v6514;

    // 0x141837d85: add r14, rsi
    r14 = t274;

    // 0x141837d92: xor r15, r13
    r15 = t275;

    // 0x141837d9f: sub rsi, r15
    rsi = t276;

    // 0x141837da2: add rdx, rsi
    rdx = t277;

    // 0x141837da9: imul rdx, r10
    rdx = t278;

    // 0x141837db7: xor rdi, r13
    rdi = t279;

    // 0x141837dba: add r15, rdx
    r15 = t280;

    // 0x141837dbd: sub rdi, r15
    rdi = t281;

    // 0x141837dca: add r8, rdi
    r8 = t282;

    // 0x141837dd1: sub rsi, r11
    rsi = t283;

    // 0x141837dd4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v5707;

    // 0x141837de0: add rsi, rdi
    rsi = v6658;

    // 0x141837de3: sub rsi, rdx
    rsi = t284;

    // 0x141837dea: imul r8, rax
    r8 = t285;

    // 0x141837dee: sub rsi, r8
    rsi = t286;

    // 0x141837df1: add r15, r11
    r15 = t287;

    // 0x141837df4: add r15, r8
    r15 = t288;

    // 0x141837df7: mov r11, r9
    r11 = v6560;

    // 0x141837dfe: imul rsi, r9
    rsi = t289;

    // 0x141837e02: add r15, rsi
    r15 = t290;

    // 0x141837e0f: xor rdx, r13
    rdx = t291;

    // 0x141837e1c: xor rsi, r13
    rsi = t292;

    // 0x141837e1f: sub rsi, rdx
    rsi = t293;

    // 0x141837e2c: add rdi, rsi
    rdi = t294;

    // 0x141837e2f: imul rdi, r10
    rdi = t295;

    // 0x141837e33: add rdi, rdx
    rdi = t296;

    // 0x141837e40: xor rdx, r13
    rdx = t297;

    // 0x141837e47: sub rdx, rdi
    rdx = t298;

    // 0x141837e54: add rsi, rdx
    rsi = t299;

    // 0x141837e57: imul rsi, rax
    rsi = t300;

    // 0x141837e5b: sub rcx, rdi
    rcx = t301;

    // 0x141837e5e: sub rcx, rsi
    rcx = t302;

    // 0x141837e6b: add r8, rcx
    r8 = t303;

    // 0x141837e6e: add rdi, qword ptr [rbp - 0x28]
    rdi = t304;

    // 0x141837e72: add rdi, rsi
    rdi = t305;

    // 0x141837e75: mov r9, rdi
    r9 = v6883;

    // 0x141837e78: imul r8, r11
    r8 = t306;

    // 0x141837e7c: mov r10, qword ptr [rbp - 0x30]
    r10 = v6666;

    // 0x141837e80: mov rdi, r10
    rdi = v6897;

    // 0x141837e91: mov rax, rdi
    rax = v6901;

    // 0x141837e97: mov rsi, rax
    rsi = v6912;

    // 0x141837e9a: mov r11, rdx
    r11 = v6913;

    // 0x141837e9d: add r9, r8
    r9 = t307;

    // 0x141837eb1: mov r8, r12
    r8 = v6218;

    // 0x141837ebe: xor r12, r13
    r12 = t308;

    // 0x141837edb: mov rdi, rax
    rdi = v6979;

    // 0x141837ede: add rdi, rsi
    rdi = v6917;

    // 0x141837eeb: mov rax, qword ptr [r8]
    rax = v5134;

    // 0x141837ef5: mov r11, qword ptr [r8 + 8]
    r11 = v2048;

    // 0x141837ef9: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x141837f01: mov rax, qword ptr [r8 + 0x50]
    rax = v5277;

    // 0x141837f09: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x141837f14: mov rax, qword ptr [r8 + 0x150]
    rax = v5815;

    // 0x141837f22: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x141837f30: mov rax, qword ptr [r8 + 0x198]
    rax = v6026;

    // 0x141837f48: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6363;

    // 0x141837f7c: mov rsi, rdi
    rsi = v6986;

    // 0x141837f88: mov rcx, rdi
    rcx = v6986;

    // 0x141837fbc: mov rax, rdi
    rax = v6986;

    // 0x141838044: mov rax, qword ptr [rbp - 0x48]
    rax = v6268;

    // 0x141838048: add rax, r12
    rax = t309;

    // 0x14183804b: sub rcx, rax
    rcx = t310;

    // 0x141838058: add rdx, rcx
    rdx = t311;

    // 0x141838065: mov r15, qword ptr [rbp - 0x68]
    r15 = v6270;

    // 0x141838069: xor rcx, r15
    rcx = t312;

    // 0x14183806c: sub rcx, r12
    rcx = t313;

    // 0x14183806f: mov r13, qword ptr [rbp - 0x18]
    r13 = v6298;

    // 0x141838073: imul rdx, r13
    rdx = t314;

    // 0x141838077: sub rcx, rdx
    rcx = t315;

    // 0x141838084: add rsi, rcx
    rsi = t316;

    // 0x141838087: add rdx, rax
    rdx = t317;

    // 0x141838094: add rax, rdx
    rax = t318;

    // 0x141838097: imul rsi, qword ptr [rbp - 0x10]
    rsi = t319;

    // 0x14183809c: add rax, rsi
    rax = t320;

    // 0x1418380b0: mov rsi, r14
    rsi = v7447;

    // 0x1418380b3: xor rsi, rax
    rsi = v7611;

    // 0x1418380ba: mov rcx, rsi
    rcx = v7622;

    // 0x1418380c1: mov r9, rsi
    r9 = v7622;

    // 0x1418380d5: mov r8, r14
    r8 = v7447;

    // 0x1418380d8: xor r8, rdi
    r8 = v7651;

    // 0x1418380df: mov rcx, r8
    rcx = v7662;

    // 0x1418380e6: mov rdx, r8
    rdx = v7662;

    // 0x141838108: mov rdi, r14
    rdi = v7447;

    // 0x14183810b: xor rdi, rsi
    rdi = v7713;

    // 0x141838112: mov rcx, rdi
    rcx = v7724;

    // 0x141838119: mov rax, rdi
    rax = v7724;

    // 0x141838137: mov rdi, r14
    rdi = v7447;

    // 0x14183813a: xor rdi, rsi
    rdi = v7771;

    // 0x141838141: mov rcx, rdi
    rcx = v7782;

    // 0x141838148: mov r8, rdi
    r8 = v7782;

    // 0x1418381a0: mov r8, r14
    r8 = v7447;

    // 0x1418381a3: xor r8, rdi
    r8 = v7891;

    // 0x1418381aa: mov rcx, r8
    rcx = v7902;

    // 0x1418381b1: mov r9, r8
    r9 = v7902;

    // 0x1418381dc: mov rbx, rcx
    rbx = v7963;

    // 0x1418381ed: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6666;

    // 0x1418381f1: mov r8, rdx
    r8 = v7985;

    // 0x1418381f4: xor r8, rdi
    r8 = v7983;

    // 0x1418381fb: mov rcx, r8
    rcx = v7996;

    // 0x141838202: mov rsi, r8
    rsi = v7996;

    // 0x141838216: mov r10, rdx
    r10 = v7985;

    // 0x141838219: mov r12, rdx
    r12 = v7985;

    // 0x14183821c: xor r10, r9
    r10 = v8025;

    // 0x141838223: mov rcx, r10
    rcx = v8038;

    // 0x14183822a: mov rdx, r10
    rdx = v8038;

    // 0x14183825c: mov r8, r12
    r8 = v8029;

    // 0x14183825f: xor r8, rsi
    r8 = v8105;

    // 0x141838266: mov rcx, r8
    rcx = v8116;

    // 0x14183826d: mov r9, r8
    r9 = v8116;

    // 0x141838292: mov esi, r15d
    rsi = t321;

    // 0x141838295: and esi, r13d
    rsi = t322;

    // 0x1418382a6: sub r10, rax
    r10 = v8198;

    // 0x1418382a9: imul r10, rsi
    r10 = t323;

    // 0x1418382bd: mov rdi, r12
    rdi = v8029;

    // 0x1418382c0: xor rdi, rsi
    rdi = v8221;

    // 0x1418382c7: mov rcx, rdi
    rcx = v8232;

    // 0x1418382ce: mov r8, rdi
    r8 = v8232;

    // 0x141838301: mov r9, rsi
    r9 = v8302;

    // 0x141838312: mov rdi, r12
    rdi = v8029;

    // 0x141838315: xor rdi, rsi
    rdi = v8322;

    // 0x14183831c: mov rcx, rdi
    rcx = v8333;

    // 0x141838323: mov r8, rdi
    r8 = v8333;

    // 0x14183833e: add r10, rax
    r10 = v8208;

    // 0x141838341: mov rax, r8
    rax = v8373;

    // 0x141838344: sub rax, r10
    rax = t324;

    // 0x141838351: add rdx, rax
    rdx = t325;

    // 0x14183835e: mov rdi, r12
    rdi = v8029;

    // 0x141838361: xor rdi, rax
    rdi = v8419;

    // 0x141838368: mov rcx, rdi
    rcx = v8430;

    // 0x14183836f: mov rsi, rdi
    rsi = v8430;

    // 0x14183837d: add rdx, r10
    rdx = v8391;

    // 0x141838391: mov r8, r12
    r8 = v8029;

    // 0x141838394: xor r8, rdi
    r8 = v8482;

    // 0x14183839b: mov rcx, r8
    rcx = v8493;

    // 0x1418383a2: mov rax, r8
    rax = v8493;

    // 0x1418383c0: mov r8, r12
    r8 = v8029;

    // 0x1418383c3: xor r8, rdi
    r8 = v8540;

    // 0x1418383ca: mov rcx, r8
    rcx = v8551;

    // 0x1418383d1: mov r9, r8
    r9 = v8551;

    // 0x1418383ff: mov eax, r15d
    rax = t326;

    // 0x141838402: mov r8, qword ptr [rbp - 0x10]
    r8 = v6456;

    // 0x141838406: and al, r8b
    rax = t327;

    // 0x141838413: sub rdi, rdx
    rdi = t328;

    // 0x141838416: movzx eax, al
    rax = t329;

    // 0x14183841d: imul rdi, rax
    rdi = t330;

    // 0x14183842b: sete al
    rax = t331;

    // 0x14183842e: and al, r8b
    rax = t331;

    // 0x14183843b: mov r9, r12
    r9 = v8029;

    // 0x14183843e: xor r9, r8
    r9 = v8684;

    // 0x141838445: mov rcx, r9
    rcx = v8695;

    // 0x14183844c: mov r10, r9
    r10 = v8695;

    // 0x141838453: shr r10, cl
    r10 = v8710;

    // 0x141838481: mov r13, rcx
    r13 = v8768;

    // 0x141838492: mov r8, r12
    r8 = v8029;

    // 0x141838495: xor r8, rax
    r8 = v8788;

    // 0x14183849c: mov rcx, r8
    rcx = v8799;

    // 0x1418384a3: mov r9, r8
    r9 = v8799;

    // 0x1418384b7: sub r9, rdx
    r9 = t332;

    // 0x1418384ba: sub r9, rdi
    r9 = t333;

    // 0x1418384c7: add r10, r9
    r10 = t334;

    // 0x1418384d4: mov r8, r14
    r8 = v7447;

    // 0x1418384d7: xor r8, rsi
    r8 = v8872;

    // 0x1418384de: mov rcx, r8
    rcx = v8883;

    // 0x1418384e5: mov rax, r8
    rax = v8883;

    // 0x1418384fc: mov r9, r14
    r9 = v7447;

    // 0x1418384ff: xor r9, r8
    r9 = v8919;

    // 0x141838506: mov rcx, r9
    rcx = v8930;

    // 0x14183850d: mov rbx, r9
    rbx = v8930;

    // 0x14183852f: mov r8, r14
    r8 = v7447;

    // 0x141838532: mov r12, r14
    r12 = v7447;

    // 0x141838535: xor r8, rsi
    r8 = v8981;

    // 0x14183853c: mov rcx, r8
    rcx = v8994;

    // 0x141838543: mov r9, r8
    r9 = v8994;

    // 0x141838575: mov r8d, r15d
    r8 = t335;

    // 0x141838578: mov r9, qword ptr [rbp - 0x38]
    r9 = v6560;

    // 0x14183857c: and r8b, r9b
    r8 = t336;

    // 0x14183857f: lea r14, [rdi + r10]
    r14 = v8653;

    // 0x141838583: add r14, rdx
    r14 = t337;

    // 0x141838590: sub rax, r14
    rax = t338;

    // 0x141838593: movzx r8d, r8b
    r8 = t339;

    // 0x14183859b: imul rax, r8
    rax = t340;

    // 0x1418385b3: mov r9, r12
    r9 = v8985;

    // 0x1418385b6: mov r13, r12
    r13 = v8985;

    // 0x1418385c0: xor r9, r8
    r9 = v9130;

    // 0x1418385c7: mov rcx, r9
    rcx = v9154;

    // 0x1418385ce: mov r12, r9
    r12 = v9154;

    // 0x141838600: mov r12, r8
    r12 = v9217;

    // 0x14183860d: mov r8, r13
    r8 = v9134;

    // 0x141838610: xor r8, rsi
    r8 = v9226;

    // 0x141838617: mov rcx, r8
    rcx = v9237;

    // 0x14183861e: mov r9, r8
    r9 = v9237;

    // 0x141838636: mov rcx, r9
    rcx = v9277;

    // 0x141838639: sub rcx, rdx
    rcx = t341;

    // 0x14183863c: sub rcx, rdi
    rcx = t342;

    // 0x14183863f: sub rcx, r10
    rcx = v9305;

    // 0x141838642: sub rcx, rax
    rcx = t343;

    // 0x14183864f: add rdx, rcx
    rdx = t344;

    // 0x141838652: add r14, qword ptr [rbp - 0x90]
    r14 = t345;

    // 0x141838659: add r14, rax
    r14 = t346;

    // 0x141838666: add rax, r14
    rax = t347;

    // 0x14183866d: add rax, rdx
    rax = v9357;

    // 0x14183867e: xor rax, r15
    rax = t348;

    // 0x14183868b: add r14, rax
    r14 = t349;

    // 0x14183868e: mov ecx, r15d
    rcx = t350;

    // 0x141838691: xor cl, 0x3d
    rcx = t351;

    // 0x141838694: add cl, 0xf4
    rcx = t352;

    // 0x141838697: mov r8, qword ptr [rbp - 0x80]
    r8 = v7424;

    // 0x14183869b: mov rax, r8
    rax = v9425;

    // 0x1418386a1: sub r11, rax
    r11 = v7026;

    // 0x1418386a4: mov r13, qword ptr [rbp - 0x78]
    r13 = v7963;

    // 0x1418386a8: mov rdx, r13
    rdx = v9444;

    // 0x1418386af: add rax, rdx
    rax = v9448;

    // 0x1418386b2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6268;

    // 0x1418386b6: sub rcx, rax
    rcx = v9460;

    // 0x1418386b9: add r14, rcx
    r14 = t353;

    // 0x1418386bc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8180;

    // 0x1418386c0: imul r14, rsi
    r14 = t354;

    // 0x1418386c4: mov ecx, r15d
    rcx = t355;

    // 0x1418386c7: xor cl, 3
    rcx = t356;

    // 0x1418386ca: add cl, 0x2a
    rcx = t357;

    // 0x1418386cd: mov rdi, r8
    rdi = v9425;

    // 0x1418386d3: add rdx, r14
    rdx = v9480;

    // 0x1418386d6: sub r11, rdx
    r11 = t358;

    // 0x1418386d9: sub rdi, rax
    rdi = v9504;

    // 0x1418386dc: sub rdi, r14
    rdi = t359;

    // 0x1418386df: add r14, rax
    r14 = v9480;

    // 0x1418386e2: mov rax, r11
    rax = v9519;

    // 0x1418386e5: mov r15, qword ptr [rbp - 0x70]
    r15 = v8302;

    // 0x1418386ed: sub rdi, rax
    rdi = v9535;

    // 0x1418386f0: sub r11, rax
    r11 = v9519;

    // 0x1418386f3: add r14, rax
    r14 = v9543;

    // 0x1418386f6: mov r9, qword ptr [rbp - 0x18]
    r9 = v8640;

    // 0x1418386fa: imul rdi, r9
    rdi = t360;

    // 0x1418386fe: sub r11, rdi
    r11 = t361;

    // 0x141838701: add r14, rdi
    r14 = t362;

    // 0x14183870b: mov r8, r12
    r8 = v9224;

    // 0x14183870e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9097;

    // 0x141838712: or r8, rcx
    r8 = v9618;

    // 0x14183871c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8768;

    // 0x141838720: or r8, rbx
    r8 = v9620;

    // 0x141838723: imul r11, r8
    r11 = t363;

    // 0x14183872e: add r14, r11
    r14 = t364;

    // 0x141838731: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7028;

    // 0x141838735: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7067;

    // 0x14183873c: sub rdi, rdx
    rdi = t365;

    // 0x14183873f: or r15, rsi
    r15 = v9478;

    // 0x141838742: mov rax, r9
    rax = v9583;

    // 0x141838745: or rax, rcx
    rax = t366;

    // 0x141838748: or rax, r15
    rax = t367;

    // 0x14183874b: or r15, r13
    r15 = v9682;

    // 0x14183874e: mov rcx, r15
    rcx = v9705;

    // 0x141838751: imul rcx, rdi
    rcx = t368;

    // 0x14183875f: mov rsi, rdx
    rsi = v9672;

    // 0x141838762: imul rdx, r10
    rdx = t369;

    // 0x141838766: sub rdx, rcx
    rdx = t370;

    // 0x141838769: sub rdi, rcx
    rdi = t371;

    // 0x14183876c: add rcx, rsi
    rcx = t372;

    // 0x14183876f: imul rdx, r9
    rdx = t373;

    // 0x141838773: add rcx, rdx
    rcx = t374;

    // 0x141838776: sub rdi, rdx
    rdi = t375;

    // 0x141838779: imul rdi, r8
    rdi = t376;

    // 0x14183877d: add rdi, rcx
    rdi = t377;

    // 0x141838784: or rax, rbx
    rax = v9698;

    // 0x141838787: or rax, r12
    rax = v9793;

    // 0x141838794: imul rcx, rax
    rcx = t378;

    // 0x1418387a2: add rax, rcx
    rax = t379;

    // 0x1418387a5: imul rax, qword ptr [rbp - 0x40]
    rax = t380;

    // 0x1418387bd: mov r10, qword ptr [rbp - 0x80]
    r10 = v7424;

    // 0x1418387c1: mov rcx, r10
    rcx = v9844;

    // 0x1418387c4: or rcx, r9
    rcx = v9840;

    // 0x1418387cb: mov rdx, rax
    rdx = v9855;

    // 0x1418387ce: sub rax, rcx
    rax = v9855;

    // 0x1418387d1: mov rcx, r10
    rcx = v9844;

    // 0x1418387e4: mov r11, r10
    r11 = v9844;

    // 0x1418387eb: mov r12, r9
    r12 = v9840;

    // 0x141838811: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6921;

    // 0x141838818: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7592;

    // 0x141838827: or r11, rax
    r11 = v9928;

    // 0x14183882a: mov rdx, r10
    rdx = v9844;

    // 0x141838852: or r12, rax
    r12 = v10020;

    // 0x14183885c: mov rax, qword ptr [rbp - 0x28]
    rax = v7054;

    // 0x141838860: sub rax, r11
    rax = v10047;

    // 0x141838867: mov r10, r15
    r10 = v9705;

    // 0x14183886a: imul r10, rax
    r10 = t381;

    // 0x1418388c1: or rcx, rax
    rcx = v10216;

    // 0x1418388c4: sub rcx, r11
    rcx = v10223;

    // 0x1418388c7: lea rax, [r10 + r11]
    rax = v10070;

    // 0x1418388cb: sub rcx, r10
    rcx = t382;

    // 0x1418388ce: mov r13, qword ptr [rbp - 0x28]
    r13 = v10049;

    // 0x1418388d2: sub r13, r10
    r13 = t383;

    // 0x1418388d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v8640;

    // 0x1418388d9: imul rcx, r8
    rcx = t384;

    // 0x1418388dd: add rax, rcx
    rax = t385;

    // 0x1418388e0: sub r13, rcx
    r13 = t386;

    // 0x1418388e3: imul r13, qword ptr [rbp - 0x98]
    r13 = t387;

    // 0x1418388eb: add r13, rax
    r13 = t388;

    // 0x1418388f8: mov rax, qword ptr [rbp - 0x30]
    rax = v6666;

    // 0x1418388fc: mov rdi, rax
    rdi = v10294;

    // 0x14183890a: mov rax, qword ptr [rbp - 0xd8]
    rax = v7481;

    // 0x141838911: add rax, rdi
    rax = v10313;

    // 0x141838914: imul rax, qword ptr [rbp - 0x20]
    rax = t389;

    // 0x141838919: add r9, rax
    r9 = v10323;

    // 0x14183891c: sub r11, rax
    r11 = t390;

    // 0x14183891f: sub rdi, rax
    rdi = t390;

    // 0x141838922: mov rax, r11
    rax = v10335;

    // 0x141838925: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8302;

    // 0x141838937: mov r12, qword ptr [rbp - 0x68]
    r12 = v6270;

    // 0x14183893b: xor rcx, r12
    rcx = t391;

    // 0x14183893e: add rcx, rdi
    rcx = t392;

    // 0x141838941: sub rcx, rax
    rcx = v10370;

    // 0x14183894e: add rdx, rcx
    rdx = t393;

    // 0x141838951: imul rdx, r8
    rdx = t394;

    // 0x141838955: lea rcx, [rax + rdx]
    rcx = v10396;

    // 0x141838959: add r9, rcx
    r9 = t395;

    // 0x14183895c: sub r11, rcx
    r11 = t396;

    // 0x14183895f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8985;

    // 0x141838966: add rdi, r8
    rdi = v10343;

    // 0x141838969: sub rdi, rax
    rdi = v10420;

    // 0x14183896c: sub rdi, rdx
    rdi = t397;

    // 0x14183896f: mov rax, r11
    rax = v10410;

    // 0x141838972: mov r10, qword ptr [rbp - 0x58]
    r10 = v8768;

    // 0x14183897a: add r9, rax
    r9 = v10402;

    // 0x14183897d: sub rdi, rax
    rdi = v10436;

    // 0x141838980: sub r11, rax
    r11 = v10410;

    // 0x141838983: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9097;

    // 0x141838987: imul rdi, rsi
    rdi = t398;

    // 0x14183898b: add r9, rdi
    r9 = t399;

    // 0x14183898e: sub r11, rdi
    r11 = t400;

    // 0x141838991: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9224;

    // 0x14183899c: add r11, r9
    r11 = v10482;

    // 0x14183899f: mov rax, r12
    rax = v10361;

    // 0x1418389a2: not al
    rax = t401;

    // 0x1418389a4: mov dl, byte ptr [rbp - 1]
    rdx = t402;

    // 0x1418389a7: or al, dl
    rax = t403;

    // 0x1418389a9: mov rcx, rax
    rcx = v10518;

    // 0x1418389ac: mov rax, qword ptr [rbp - 0xb8]
    rax = v8744;

    // 0x1418389ba: mov r12, qword ptr [rbp - 0xf0]
    r12 = v6957;

    // 0x1418389c1: mov rax, qword ptr [rbp - 0x10]
    rax = v9369;

    // 0x1418389ce: mov rax, qword ptr [rbp - 0x50]
    rax = v9774;

    // 0x1418389d7: mov rax, qword ptr [rbp - 0x40]
    rax = v9823;

    // 0x1418389f0: setne al
    rax = t404;

    // 0x1418389f3: or al, dl
    rax = t405;

    // 0x1418389f5: movzx ecx, cl
    rcx = t406;

    // 0x1418389f8: and ecx, 1
    rcx = t407;

    // 0x1418389fb: movzx eax, al
    rax = t408;

    // 0x1418389fe: and eax, ecx
    rax = t409;

    // 0x141838a00: or rax, qword ptr [rbp - 0xa8]
    rax = t410;

    // 0x141838a11: imul rdx, rax
    rdx = t411;

    // 0x141838a1f: add rax, rdx
    rax = t412;

    // 0x141838a22: inc rax
    rax = t413;

    // 0x141838a25: imul rax, qword ptr [rbp - 0x88]
    rax = t414;

    // 0x141838a35: and r15d, ecx
    r15 = t415;

    // 0x141838a42: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7080;

    // 0x141838a49: imul rax, rcx
    rax = t416;

    // 0x141838a4d: sub rcx, r8
    rcx = v10698;

    // 0x141838a50: or r15d, r10d
    r15 = t415;

    // 0x141838a53: mov r9, r10
    r9 = v10446;

    // 0x141838a56: imul r15, rcx
    r15 = t417;

    // 0x141838a5a: sub rax, r8
    rax = v10700;

    // 0x141838a5d: lea rdx, [r15 + r8]
    rdx = v10721;

    // 0x141838a61: sub rax, r15
    rax = t418;

    // 0x141838a64: sub rcx, r15
    rcx = t419;

    // 0x141838a67: imul rax, rsi
    rax = t420;

    // 0x141838a6b: add rdx, rax
    rdx = t421;

    // 0x141838a6e: sub rcx, rax
    rcx = t422;

    // 0x141838a71: mov r11, rdi
    r11 = v10498;

    // 0x141838a78: add rcx, rdx
    rcx = v10755;

    // 0x141838a83: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7847;

    // 0x141838a8a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8373;

    // 0x141838aa5: add rax, rcx
    rax = v10796;

    // 0x141838ab5: imul rcx, rsi
    rcx = t423;

    // 0x141838ab9: mov r10, rsi
    r10 = v10476;

    // 0x141838abc: mov rdi, qword ptr [rbp - 0x100]
    rdi = v7093;

    // 0x141838ac3: sub rdi, rax
    rdi = t424;

    // 0x141838ac6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7013;

    // 0x141838acd: sub rdi, rcx
    rdi = t425;

    // 0x141838ad0: sub rdi, rsi
    rdi = t426;

    // 0x141838add: add rdx, rdi
    rdx = t427;

    // 0x141838ae0: add rax, rsi
    rax = t428;

    // 0x141838ae3: add rax, rcx
    rax = t429;

    // 0x141838af0: add rcx, rax
    rcx = t430;

    // 0x141838af7: add rcx, rdx
    rcx = v10902;

    // 0x141838b0c: add rax, rsi
    rax = t431;

    // 0x141838b0f: add rax, qword ptr [rbp - 0x38]
    rax = t432;

    // 0x141838b25: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7963;

    // 0x141838b45: lea rdx, [rsi + rcx]
    rdx = v10976;

    // 0x141838b49: imul rdx, qword ptr [rbp - 0x20]
    rdx = t433;

    // 0x141838b4e: sub rsi, rdx
    rsi = t434;

    // 0x141838b5b: add rdi, rsi
    rdi = t435;

    // 0x141838b62: sub rsi, rdi
    rsi = v10984;

    // 0x141838b6f: add r8, rsi
    r8 = t436;

    // 0x141838b72: imul r8, qword ptr [rbp - 0x18]
    r8 = t437;

    // 0x141838b77: sub rsi, r8
    rsi = t438;

    // 0x141838b7a: add rcx, rsi
    rcx = t439;

    // 0x141838b81: sub rsi, rcx
    rsi = v11028;

    // 0x141838b8e: add r9, rsi
    r9 = t440;

    // 0x141838b91: imul r9, r10
    r9 = t441;

    // 0x141838b95: sub rsi, r9
    rsi = t442;

    // 0x141838ba2: add r10, rsi
    r10 = t443;

    // 0x141838ba9: add rax, qword ptr [rbp - 0x48]
    rax = v6268;

    // 0x141838bad: add rax, rdx
    rax = t444;

    // 0x141838bb0: add rax, rdi
    rax = v11100;

    // 0x141838bb3: add rax, r8
    rax = t445;

    // 0x141838bb6: add rax, rcx
    rax = v11116;

    // 0x141838bb9: add rax, r9
    rax = t446;

    // 0x141838bbc: add rax, r10
    rax = v11132;

    // 0x141838bc9: add rcx, rax
    rcx = t447;

    // 0x141838bcc: add rcx, qword ptr [rbp - 0x10]
    rcx = t448;

    // 0x141838bd7: pop rbp
    rbp = v6228;

    // 0x14044ac9b: mov rsp, r12
    rsp = v10536;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9662;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10562;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5245;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10575;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5337;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10284;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10504;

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
    rbx = v10673;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5877;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10777;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11198;

    // 0x14014ff7b: mov rax, rcx
    rax = v11192;

    // 0x14014ff88: mov r10, rsi
    r10 = v11326;

    // 0x14014ff8b: imul r10, r8
    r10 = t449;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11334;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t450;

    // 0x14014ff96: mov rcx, r10
    rcx = v11334;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t451;

    // 0x14014ff9d: shr rbx, cl
    rbx = t452;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11248;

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
    rdx = v11390;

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

    // 0x14041a29c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142867ef5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142867f06: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a43731: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a43744: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x142a43761: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x142a437a6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8f57f3a75ebc27a;

    // 0x142a437b9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x618ea8464a4b4da0;

    // 0x142a437d2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x618ea8464a4b4d9f;

    // 0x142a4380f: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2986;

    // 0x142a4387e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t549;
    *(uint8_t*)0x7fff001fee2e = t550;
    *(uint8_t*)0x7fff001fee2d = t551;
    *(uint8_t*)0x7fff001fee2c = t552;
    *(uint8_t*)0x7fff001fee2b = t553;
    *(uint8_t*)0x7fff001fee2a = t554;
    *(uint8_t*)0x7fff001fee29 = t555;
    *(uint64_t*)0x7fff001fee28 = v3118;

    // 0x142a4388c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t556;
    *(uint8_t*)0x7fff001fed96 = t557;
    *(uint8_t*)0x7fff001fed95 = t558;
    *(uint8_t*)0x7fff001fed94 = t559;
    *(uint8_t*)0x7fff001fed93 = t560;
    *(uint8_t*)0x7fff001fed92 = t561;
    *(uint8_t*)0x7fff001fed91 = t562;
    *(uint64_t*)0x7fff001fed90 = v3074;

    // 0x142a438c5: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t563;
    *(uint8_t*)0x7fff001fee06 = t564;
    *(uint8_t*)0x7fff001fee05 = t565;
    *(uint8_t*)0x7fff001fee04 = t566;
    *(uint8_t*)0x7fff001fee03 = t567;
    *(uint8_t*)0x7fff001fee02 = t568;
    *(uint8_t*)0x7fff001fee01 = t569;
    *(uint64_t*)0x7fff001fee00 = v3207;

    // 0x142a438e1: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142a438f6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3272;

    // 0x142a43962: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3243;

    // 0x142a4399b: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3372;

    // 0x142a439fb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5f65fb6bf4ebc32e;

    // 0x142a43a0c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3595;

    // 0x142a43a1c: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3619;

    // 0x142a43a26: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3632;

    // 0x142a43a3d: movzx ecx, dl
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x142a43a43: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t572;
    *(uint8_t*)0x7fff001fedc6 = t573;
    *(uint8_t*)0x7fff001fedc5 = t574;
    *(uint8_t*)0x7fff001fedc4 = t575;
    *(uint8_t*)0x7fff001fedc3 = t576;
    *(uint8_t*)0x7fff001fedc2 = t577;
    *(uint8_t*)0x7fff001fedc1 = t578;
    *(uint64_t*)0x7fff001fedc0 = v3695;

    // 0x142a43b4e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t579;
    *(uint8_t*)0x7fff001fed86 = t580;
    *(uint8_t*)0x7fff001fed85 = t581;
    *(uint8_t*)0x7fff001fed84 = t582;
    *(uint8_t*)0x7fff001fed83 = t583;
    *(uint8_t*)0x7fff001fed82 = t584;
    *(uint8_t*)0x7fff001fed81 = t585;
    *(uint64_t*)0x7fff001fed80 = v3986;

    // 0x142a43b95: cmp r14, rax
    *(bytes<0>*)<sym> = t586;

    // 0x142a43ba0: and eax, r10d
    *(bytes<0>*)<sym> = t587;

    // 0x142a43bb6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7e4e04b773e303fa;

    // 0x142a43c62: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x142a43c6f: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4325;

    // 0x142a43c73: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t588;
    *(uint8_t*)0x7fff001fee1e = t589;
    *(uint8_t*)0x7fff001fee1d = t590;
    *(uint8_t*)0x7fff001fee1c = t591;
    *(uint8_t*)0x7fff001fee1b = t592;
    *(uint8_t*)0x7fff001fee1a = t593;
    *(uint8_t*)0x7fff001fee19 = t594;
    *(uint64_t*)0x7fff001fee18 = v4099;

    // 0x142a43c7d: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t595;
    *(uint8_t*)0x7fff001fed76 = t596;
    *(uint8_t*)0x7fff001fed75 = t597;
    *(uint8_t*)0x7fff001fed74 = t598;
    *(uint8_t*)0x7fff001fed73 = t599;
    *(uint8_t*)0x7fff001fed72 = t600;
    *(uint8_t*)0x7fff001fed71 = t601;
    *(uint64_t*)0x7fff001fed70 = v4351;

    // 0x142a43cc8: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3536;

    // 0x142a43ccf: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4452;

    // 0x142a43cd7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4465;

    // 0x142a43ce5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t602;
    *(uint8_t*)0x7fff001fed8e = t603;
    *(uint8_t*)0x7fff001fed8d = t604;
    *(uint8_t*)0x7fff001fed8c = t605;
    *(uint8_t*)0x7fff001fed8b = t606;
    *(uint8_t*)0x7fff001fed8a = t607;
    *(uint8_t*)0x7fff001fed89 = t608;
    *(uint64_t*)0x7fff001fed88 = v4478;

    // 0x142a43cf3: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4491;

    // 0x142a43d01: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t609;
    *(uint8_t*)0x7fff001fed7e = t610;
    *(uint8_t*)0x7fff001fed7d = t611;
    *(uint8_t*)0x7fff001fed7c = t612;
    *(uint8_t*)0x7fff001fed7b = t613;
    *(uint8_t*)0x7fff001fed7a = t614;
    *(uint8_t*)0x7fff001fed79 = t615;
    *(uint64_t*)0x7fff001fed78 = v4504;

    // 0x142a43d0f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t616;
    *(uint8_t*)0x7fff001fed66 = t617;
    *(uint8_t*)0x7fff001fed65 = t618;
    *(uint8_t*)0x7fff001fed64 = t619;
    *(uint8_t*)0x7fff001fed63 = t620;
    *(uint8_t*)0x7fff001fed62 = t621;
    *(uint8_t*)0x7fff001fed61 = t622;
    *(uint64_t*)0x7fff001fed60 = v4517;

    // 0x142a43d28: mov dword ptr [rcx + rsi], r15d
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x142a43d43: cmp r12, rcx
    *(bytes<0>*)<sym> = t623;

    // 0x142a43d4e: movzx eax, al
    *(bytes<0>*)<sym> = t624;
    *(bytes<0>*)<sym> = t625;

    // 0x142a43d51: and ecx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x142a43d56: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t627;
    *(uint8_t*)0x7fff001fedf6 = t628;
    *(uint8_t*)0x7fff001fedf5 = t629;
    *(uint8_t*)0x7fff001fedf4 = t630;
    *(uint8_t*)0x7fff001fedf3 = t631;
    *(uint8_t*)0x7fff001fedf2 = t632;
    *(uint8_t*)0x7fff001fedf1 = t633;
    *(uint64_t*)0x7fff001fedf0 = v4587;

    // 0x142a43dbc: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4724;

    // 0x142a43dd5: movzx ecx, cl
    *(bytes<0>*)<sym> = t634;
    *(bytes<0>*)<sym> = t635;

    // 0x142a43ddc: and esi, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x142a43dde: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t637;
    *(uint8_t*)0x7fff001fee0e = t638;
    *(uint8_t*)0x7fff001fee0d = t639;
    *(uint8_t*)0x7fff001fee0c = t640;
    *(uint8_t*)0x7fff001fee0b = t641;
    *(uint8_t*)0x7fff001fee0a = t642;
    *(uint8_t*)0x7fff001fee09 = t643;
    *(uint64_t*)0x7fff001fee08 = v4766;

    // 0x142a43e2e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t644;
    *(uint8_t*)0x7fff001fee2e = t645;
    *(uint8_t*)0x7fff001fee2d = t646;
    *(uint8_t*)0x7fff001fee2c = t647;
    *(uint8_t*)0x7fff001fee2b = t648;
    *(uint8_t*)0x7fff001fee2a = t649;
    *(uint8_t*)0x7fff001fee29 = t650;
    *(uint64_t*)0x7fff001fee28 = v4864;

    // 0x142a43e66: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4911;

    // 0x142a43e78: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4928;

    // 0x142a43ebc: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5004;

    // 0x142a43f0e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t651;
    *(uint8_t*)0x7fff001fee2e = t652;
    *(uint8_t*)0x7fff001fee2d = t653;
    *(uint8_t*)0x7fff001fee2c = t654;
    *(uint8_t*)0x7fff001fee2b = t655;
    *(uint8_t*)0x7fff001fee2a = t656;
    *(uint8_t*)0x7fff001fee29 = t657;
    *(uint64_t*)0x7fff001fee28 = v5126;

    // 0x142a43f81: mov qword ptr [r10], rdi
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v5134;

    // 0x142a43f84: mov qword ptr [r10 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t665;
    *(uint8_t*)0x7fff001fee8e = t666;
    *(uint8_t*)0x7fff001fee8d = t667;
    *(uint8_t*)0x7fff001fee8c = t668;
    *(uint8_t*)0x7fff001fee8b = t669;
    *(uint8_t*)0x7fff001fee8a = t670;
    *(uint8_t*)0x7fff001fee89 = t671;
    *(uint64_t*)0x7fff001fee88 = v5245;

    // 0x142a43f8f: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t672;
    *(uint8_t*)0x7fff001fee96 = t673;
    *(uint8_t*)0x7fff001fee95 = t674;
    *(uint8_t*)0x7fff001fee94 = t675;
    *(uint8_t*)0x7fff001fee93 = t676;
    *(uint8_t*)0x7fff001fee92 = t677;
    *(uint8_t*)0x7fff001fee91 = t678;
    *(uint64_t*)0x7fff001fee90 = v5277;

    // 0x142a43fd6: mov qword ptr [r10 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t679;
    *(uint8_t*)0x7fff001feece = t680;
    *(uint8_t*)0x7fff001feecd = t681;
    *(uint8_t*)0x7fff001feecc = t682;
    *(uint8_t*)0x7fff001feecb = t683;
    *(uint8_t*)0x7fff001feeca = t684;
    *(uint8_t*)0x7fff001feec9 = t685;
    *(uint64_t*)0x7fff001feec8 = v5337;

    // 0x142a43ff6: mov qword ptr [r10 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t686;
    *(uint8_t*)0x7fff001feeee = t687;
    *(uint8_t*)0x7fff001feeed = t688;
    *(uint8_t*)0x7fff001feeec = t689;
    *(uint8_t*)0x7fff001feeeb = t690;
    *(uint8_t*)0x7fff001feeea = t691;
    *(uint8_t*)0x7fff001feee9 = t692;
    *(uint64_t*)0x7fff001feee8 = v5373;

    // 0x142a44018: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5400;

    // 0x142a44037: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5440;

    // 0x142a440c1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t693;
    *(uint8_t*)0x7fff001fee26 = t694;
    *(uint8_t*)0x7fff001fee25 = t695;
    *(uint8_t*)0x7fff001fee24 = t696;
    *(uint8_t*)0x7fff001fee23 = t697;
    *(uint8_t*)0x7fff001fee22 = t698;
    *(uint8_t*)0x7fff001fee21 = t699;
    *(uint64_t*)0x7fff001fee20 = v5585;

    // 0x142a4411b: mov qword ptr [rcx + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5707;

    // 0x142a4417d: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t700;
    *(uint8_t*)0x7fff001fef96 = t701;
    *(uint8_t*)0x7fff001fef95 = t702;
    *(uint8_t*)0x7fff001fef94 = t703;
    *(uint8_t*)0x7fff001fef93 = t704;
    *(uint8_t*)0x7fff001fef92 = t705;
    *(uint8_t*)0x7fff001fef91 = t706;
    *(uint64_t*)0x7fff001fef90 = v5815;

    // 0x142a441bd: mov qword ptr [rcx + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t707;
    *(uint8_t*)0x7fff001fef9e = t708;
    *(uint8_t*)0x7fff001fef9d = t709;
    *(uint8_t*)0x7fff001fef9c = t710;
    *(uint8_t*)0x7fff001fef9b = t711;
    *(uint8_t*)0x7fff001fef9a = t712;
    *(uint8_t*)0x7fff001fef99 = t713;
    *(uint64_t*)0x7fff001fef98 = v5877;

    // 0x142a44233: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t714;
    *(uint8_t*)0x7fff001fefde = t715;
    *(uint8_t*)0x7fff001fefdd = t716;
    *(uint8_t*)0x7fff001fefdc = t717;
    *(uint8_t*)0x7fff001fefdb = t718;
    *(uint8_t*)0x7fff001fefda = t719;
    *(uint8_t*)0x7fff001fefd9 = t720;
    *(uint64_t*)0x7fff001fefd8 = v6026;

    // 0x142a44269: mov qword ptr [rdi + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t721;
    *(uint8_t*)0x7fff001fefe6 = t722;
    *(uint8_t*)0x7fff001fefe5 = t723;
    *(uint8_t*)0x7fff001fefe4 = t724;
    *(uint8_t*)0x7fff001fefe3 = t725;
    *(uint8_t*)0x7fff001fefe2 = t726;
    *(uint8_t*)0x7fff001fefe1 = t727;
    *(uint64_t*)0x7fff001fefe0 = v6089;

    // 0x141837c5a: push rbp
    *(uint8_t*)0x7fff001fee37 = t728;
    *(uint8_t*)0x7fff001fee36 = t729;
    *(uint8_t*)0x7fff001fee35 = t730;
    *(uint8_t*)0x7fff001fee34 = t731;
    *(uint8_t*)0x7fff001fee33 = t732;
    *(uint8_t*)0x7fff001fee32 = t733;
    *(uint8_t*)0x7fff001fee31 = t734;
    *(uint64_t*)0x7fff001fee30 = v6228;

    // 0x141837c6d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t735;
    *(uint8_t*)0x7fff001fee0e = t736;
    *(uint8_t*)0x7fff001fee0d = t737;
    *(uint8_t*)0x7fff001fee0c = t738;
    *(uint8_t*)0x7fff001fee0b = t739;
    *(uint8_t*)0x7fff001fee0a = t740;
    *(uint8_t*)0x7fff001fee09 = t741;
    *(uint64_t*)0x7fff001fee08 = v6255;

    // 0x141837c9b: cmp r13, rcx
    *(bytes<0>*)<sym> = t742;

    // 0x141837ce6: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t743;
    *(uint8_t*)0x7fff001fee16 = t744;
    *(uint8_t*)0x7fff001fee15 = t745;
    *(uint8_t*)0x7fff001fee14 = t746;
    *(uint8_t*)0x7fff001fee13 = t747;
    *(uint8_t*)0x7fff001fee12 = t748;
    *(uint8_t*)0x7fff001fee11 = t749;
    *(uint64_t*)0x7fff001fee10 = v6363;

    // 0x141837d1e: cmp r13, r8
    *(bytes<0>*)<sym> = t750;

    // 0x141837d21: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t751;
    *(uint8_t*)0x7fff001fee2f = t751;

    // 0x141837d31: cmp r13, r8
    *(bytes<0>*)<sym> = t752;

    // 0x141837d68: cmp r13, r8
    *(bytes<0>*)<sym> = t753;

    // 0x141837da5: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6298;

    // 0x141837dcd: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v6268;

    // 0x141837ddc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6666;

    // 0x141837de6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6456;

    // 0x141837dfa: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6560;

    // 0x141837e43: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t754;
    *(uint8_t*)0x7fff001fedce = t755;
    *(uint8_t*)0x7fff001fedcd = t756;
    *(uint8_t*)0x7fff001fedcc = t757;
    *(uint8_t*)0x7fff001fedcb = t758;
    *(uint8_t*)0x7fff001fedca = t759;
    *(uint8_t*)0x7fff001fedc9 = t760;
    *(uint64_t*)0x7fff001fedc8 = v6270;

    // 0x141837ea0: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t761;
    *(uint8_t*)0x7fff001fed4e = t762;
    *(uint8_t*)0x7fff001fed4d = t763;
    *(uint8_t*)0x7fff001fed4c = t764;
    *(uint8_t*)0x7fff001fed4b = t765;
    *(uint8_t*)0x7fff001fed4a = t766;
    *(uint8_t*)0x7fff001fed49 = t767;
    *(uint64_t*)0x7fff001fed48 = v6921;

    // 0x141837ee4: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v6957;

    // 0x141837eee: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t768;
    *(uint8_t*)0x7fff001feda6 = t769;
    *(uint8_t*)0x7fff001feda5 = t770;
    *(uint8_t*)0x7fff001feda4 = t771;
    *(uint8_t*)0x7fff001feda3 = t772;
    *(uint8_t*)0x7fff001feda2 = t773;
    *(uint8_t*)0x7fff001feda1 = t774;
    *(uint64_t*)0x7fff001feda0 = v7013;

    // 0x141837efd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t775;
    *(uint8_t*)0x7fff001fede6 = t776;
    *(uint8_t*)0x7fff001fede5 = t777;
    *(uint8_t*)0x7fff001fede4 = t778;
    *(uint8_t*)0x7fff001fede3 = t779;
    *(uint8_t*)0x7fff001fede2 = t780;
    *(uint8_t*)0x7fff001fede1 = t781;
    *(uint64_t*)0x7fff001fede0 = v7028;

    // 0x141837f05: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t782;
    *(uint8_t*)0x7fff001fedf6 = t783;
    *(uint8_t*)0x7fff001fedf5 = t784;
    *(uint8_t*)0x7fff001fedf4 = t785;
    *(uint8_t*)0x7fff001fedf3 = t786;
    *(uint8_t*)0x7fff001fedf2 = t787;
    *(uint8_t*)0x7fff001fedf1 = t788;
    *(uint64_t*)0x7fff001fedf0 = v7041;

    // 0x141837f10: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t789;
    *(uint8_t*)0x7fff001fee0e = t790;
    *(uint8_t*)0x7fff001fee0d = t791;
    *(uint8_t*)0x7fff001fee0c = t792;
    *(uint8_t*)0x7fff001fee0b = t793;
    *(uint8_t*)0x7fff001fee0a = t794;
    *(uint8_t*)0x7fff001fee09 = t795;
    *(uint64_t*)0x7fff001fee08 = v7054;

    // 0x141837f1b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t796;
    *(uint8_t*)0x7fff001fedae = t797;
    *(uint8_t*)0x7fff001fedad = t798;
    *(uint8_t*)0x7fff001fedac = t799;
    *(uint8_t*)0x7fff001fedab = t800;
    *(uint8_t*)0x7fff001fedaa = t801;
    *(uint8_t*)0x7fff001feda9 = t802;
    *(uint64_t*)0x7fff001feda8 = v7067;

    // 0x141837f29: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t803;
    *(uint8_t*)0x7fff001fed3e = t804;
    *(uint8_t*)0x7fff001fed3d = t805;
    *(uint8_t*)0x7fff001fed3c = t806;
    *(uint8_t*)0x7fff001fed3b = t807;
    *(uint8_t*)0x7fff001fed3a = t808;
    *(uint8_t*)0x7fff001fed39 = t809;
    *(uint64_t*)0x7fff001fed38 = v7080;

    // 0x141837f37: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t810;
    *(uint8_t*)0x7fff001fed36 = t811;
    *(uint8_t*)0x7fff001fed35 = t812;
    *(uint8_t*)0x7fff001fed34 = t813;
    *(uint8_t*)0x7fff001fed33 = t814;
    *(uint8_t*)0x7fff001fed32 = t815;
    *(uint8_t*)0x7fff001fed31 = t816;
    *(uint64_t*)0x7fff001fed30 = v7093;

    // 0x141837f4c: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001fed2f = t817;
    *(uint8_t*)0x7fff001fed2e = t818;
    *(uint8_t*)0x7fff001fed2d = t819;
    *(uint8_t*)0x7fff001fed2c = t820;
    *(uint8_t*)0x7fff001fed2b = t821;
    *(uint8_t*)0x7fff001fed2a = t822;
    *(uint8_t*)0x7fff001fed29 = t823;
    *(uint64_t*)0x7fff001fed28 = v7108;

    // 0x141837f98: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141837f9f: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x141837fda: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141837fe8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141837ffb: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x11a12c;

    // 0x14183800b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7424;

    // 0x14183803d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0x5a;
    *(uint8_t*)0x7fff001fed5d = 0x8;
    *(uint8_t*)0x7fff001fed5c = 0xd0;
    *(uint8_t*)0x7fff001fed5b = 0x96;
    *(uint8_t*)0x7fff001fed5a = 0x27;
    *(uint8_t*)0x7fff001fed59 = 0xa3;
    *(uint64_t*)0x7fff001fed58 = v7481;

    // 0x14183809f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t824;
    *(uint8_t*)0x7fff001fed66 = t825;
    *(uint8_t*)0x7fff001fed65 = t826;
    *(uint8_t*)0x7fff001fed64 = t827;
    *(uint8_t*)0x7fff001fed63 = t828;
    *(uint8_t*)0x7fff001fed62 = t829;
    *(uint8_t*)0x7fff001fed61 = t830;
    *(uint64_t*)0x7fff001fed60 = v7592;

    // 0x141838179: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xb2;
    *(uint8_t*)0x7fff001fed56 = 0xef;
    *(uint8_t*)0x7fff001fed55 = 0x8e;
    *(uint8_t*)0x7fff001fed54 = 0x6e;
    *(uint8_t*)0x7fff001fed53 = 0xf1;
    *(uint8_t*)0x7fff001fed52 = 0x8;
    *(uint8_t*)0x7fff001fed51 = 0x6e;
    *(uint64_t*)0x7fff001fed50 = v7847;

    // 0x1418381cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd7ea7231dcb0c14c;

    // 0x1418381df: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7963;

    // 0x141838292: mov esi, r15d
    *(bytes<0>*)<sym> = t831;

    // 0x141838295: and esi, r13d
    *(bytes<0>*)<sym> = t832;

    // 0x141838298: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t833;
    *(uint8_t*)0x7fff001fee16 = t834;
    *(uint8_t*)0x7fff001fee15 = t835;
    *(uint8_t*)0x7fff001fee14 = t836;
    *(uint8_t*)0x7fff001fee13 = t837;
    *(uint8_t*)0x7fff001fee12 = t838;
    *(uint8_t*)0x7fff001fee11 = t839;
    *(uint64_t*)0x7fff001fee10 = v8180;

    // 0x1418382ef: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9dc5a13dd4c1b03d;

    // 0x141838304: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8302;

    // 0x141838337: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xa9;
    *(uint8_t*)0x7fff001fed6e = 0xf2;
    *(uint8_t*)0x7fff001fed6d = 0xa;
    *(uint8_t*)0x7fff001fed6c = 0x8;
    *(uint8_t*)0x7fff001fed6b = 0x8e;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xc1;
    *(uint64_t*)0x7fff001fed68 = v8373;

    // 0x1418383ff: mov eax, r15d
    *(bytes<0>*)<sym> = t831;

    // 0x141838416: movzx eax, al
    *(bytes<0>*)<sym> = t840;
    *(bytes<0>*)<sym> = t841;

    // 0x141838419: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t842;
    *(uint8_t*)0x7fff001fee1e = t843;
    *(uint8_t*)0x7fff001fee1d = t844;
    *(uint8_t*)0x7fff001fee1c = t845;
    *(uint8_t*)0x7fff001fee1b = t846;
    *(uint8_t*)0x7fff001fee1a = t847;
    *(uint8_t*)0x7fff001fee19 = t848;
    *(uint64_t*)0x7fff001fee18 = v8640;

    // 0x141838424: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xf7;
    *(uint8_t*)0x7fff001fed76 = 0x69;
    *(uint8_t*)0x7fff001fed75 = 0xf6;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0x93;
    *(uint8_t*)0x7fff001fed72 = 0xfc;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v8657;

    // 0x14183846d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xcd;
    *(uint8_t*)0x7fff001fed7e = 0x8c;
    *(uint8_t*)0x7fff001fed7d = 0xab;
    *(uint8_t*)0x7fff001fed7c = 0x5f;
    *(uint8_t*)0x7fff001fed7b = 0x65;
    *(uint8_t*)0x7fff001fed7a = 0xd8;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v8744;

    // 0x141838484: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8768;

    // 0x141838575: mov r8d, r15d
    *(bytes<0>*)<sym> = t831;

    // 0x141838593: movzx r8d, r8b
    *(bytes<0>*)<sym> = t849;
    *(bytes<0>*)<sym> = t850;

    // 0x141838597: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t851;
    *(uint8_t*)0x7fff001fedd6 = t852;
    *(uint8_t*)0x7fff001fedd5 = t853;
    *(uint8_t*)0x7fff001fedd4 = t854;
    *(uint8_t*)0x7fff001fedd3 = t855;
    *(uint8_t*)0x7fff001fedd2 = t856;
    *(uint8_t*)0x7fff001fedd1 = t857;
    *(uint64_t*)0x7fff001fedd0 = v9097;

    // 0x1418385b9: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8985;

    // 0x1418385ec: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe51ab373af567f13;

    // 0x141838632: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x8f;
    *(uint8_t*)0x7fff001fedfe = 0xa8;
    *(uint8_t*)0x7fff001fedfd = 0xbd;
    *(uint8_t*)0x7fff001fedfc = 0x2f;
    *(uint8_t*)0x7fff001fedfb = 0x80;
    *(uint8_t*)0x7fff001fedfa = 0x3a;
    *(uint8_t*)0x7fff001fedf9 = 0xf7;
    *(uint64_t*)0x7fff001fedf8 = v9277;

    // 0x141838670: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t858;
    *(uint8_t*)0x7fff001fee26 = t859;
    *(uint8_t*)0x7fff001fee25 = t860;
    *(uint8_t*)0x7fff001fee24 = t861;
    *(uint8_t*)0x7fff001fee23 = t862;
    *(uint8_t*)0x7fff001fee22 = t863;
    *(uint8_t*)0x7fff001fee21 = t864;
    *(uint64_t*)0x7fff001fee20 = v9369;

    // 0x14183868e: mov ecx, r15d
    *(bytes<0>*)<sym> = t831;

    // 0x1418386c4: mov ecx, r15d
    *(bytes<0>*)<sym> = t831;

    // 0x141838704: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9224;

    // 0x141838715: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t865;
    *(uint8_t*)0x7fff001fed8e = t866;
    *(uint8_t*)0x7fff001fed8d = t867;
    *(uint8_t*)0x7fff001fed8c = t868;
    *(uint8_t*)0x7fff001fed8b = t855;
    *(uint8_t*)0x7fff001fed8a = t856;
    *(uint8_t*)0x7fff001fed89 = t857;
    *(uint64_t*)0x7fff001fed88 = v9620;

    // 0x141838727: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t869;
    *(uint8_t*)0x7fff001fed9e = t870;
    *(uint8_t*)0x7fff001fed9d = t871;
    *(uint8_t*)0x7fff001fed9c = t872;
    *(uint8_t*)0x7fff001fed9b = t855;
    *(uint8_t*)0x7fff001fed9a = t856;
    *(uint8_t*)0x7fff001fed99 = t857;
    *(uint64_t*)0x7fff001fed98 = v9640;

    // 0x141838780: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t873;
    *(uint8_t*)0x7fff001fede6 = t874;
    *(uint8_t*)0x7fff001fede5 = t875;
    *(uint8_t*)0x7fff001fede4 = t876;
    *(uint8_t*)0x7fff001fede3 = t877;
    *(uint8_t*)0x7fff001fede2 = t878;
    *(uint8_t*)0x7fff001fede1 = t879;
    *(uint64_t*)0x7fff001fede0 = v9774;

    // 0x1418387aa: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t880;
    *(uint8_t*)0x7fff001fedf6 = t881;
    *(uint8_t*)0x7fff001fedf5 = t882;
    *(uint8_t*)0x7fff001fedf4 = t883;
    *(uint8_t*)0x7fff001fedf3 = t884;
    *(uint8_t*)0x7fff001fedf2 = t885;
    *(uint8_t*)0x7fff001fedf1 = t886;
    *(uint64_t*)0x7fff001fedf0 = v9823;

    // 0x1418387f8: cmp rdx, rcx
    *(bytes<0>*)<sym> = v9878;

    // 0x141838801: cmp rdx, rax
    *(bytes<0>*)<sym> = v9878;

    // 0x14183881f: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = t887;
    *(uint8_t*)0x7fff001ff00e = t888;
    *(uint8_t*)0x7fff001ff00d = t889;
    *(uint8_t*)0x7fff001ff00c = t890;
    *(uint8_t*)0x7fff001ff00b = t891;
    *(uint8_t*)0x7fff001ff00a = t892;
    *(uint8_t*)0x7fff001ff009 = t893;
    *(uint64_t*)0x7fff001ff008 = v9955;

    // 0x141838863: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t894;
    *(uint8_t*)0x7fff001fee0e = t895;
    *(uint8_t*)0x7fff001fee0d = t896;
    *(uint8_t*)0x7fff001fee0c = t897;
    *(uint8_t*)0x7fff001fee0b = t898;
    *(uint8_t*)0x7fff001fee0a = t899;
    *(uint8_t*)0x7fff001fee09 = t900;
    *(uint64_t*)0x7fff001fee08 = v10049;

    // 0x141838880: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141838890: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141838899: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x1418388a7: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x1418389c5: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t901;
    *(uint8_t*)0x7fff001fee46 = t902;
    *(uint8_t*)0x7fff001fee45 = t903;
    *(uint8_t*)0x7fff001fee44 = t904;
    *(uint8_t*)0x7fff001fee43 = t905;
    *(uint8_t*)0x7fff001fee42 = t906;
    *(uint8_t*)0x7fff001fee41 = t907;
    *(uint64_t*)0x7fff001fee40 = v10538;

    // 0x1418389c9: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t908;
    *(uint8_t*)0x7fff001fee4e = t909;
    *(uint8_t*)0x7fff001fee4d = t910;
    *(uint8_t*)0x7fff001fee4c = t911;
    *(uint8_t*)0x7fff001fee4b = t912;
    *(uint8_t*)0x7fff001fee4a = t913;
    *(uint8_t*)0x7fff001fee49 = t914;
    *(uint64_t*)0x7fff001fee48 = v9662;

    // 0x1418389d2: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t915;
    *(uint8_t*)0x7fff001fee76 = t916;
    *(uint8_t*)0x7fff001fee75 = t917;
    *(uint8_t*)0x7fff001fee74 = t918;
    *(uint8_t*)0x7fff001fee73 = t919;
    *(uint8_t*)0x7fff001fee72 = t920;
    *(uint8_t*)0x7fff001fee71 = t921;
    *(uint64_t*)0x7fff001fee70 = v10562;

    // 0x1418389db: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t922;
    *(uint8_t*)0x7fff001fee96 = t923;
    *(uint8_t*)0x7fff001fee95 = t924;
    *(uint8_t*)0x7fff001fee94 = t925;
    *(uint8_t*)0x7fff001fee93 = t926;
    *(uint8_t*)0x7fff001fee92 = t927;
    *(uint8_t*)0x7fff001fee91 = t928;
    *(uint64_t*)0x7fff001fee90 = v10575;

    // 0x1418389e0: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t929;
    *(uint8_t*)0x7fff001fef2e = t930;
    *(uint8_t*)0x7fff001fef2d = t931;
    *(uint8_t*)0x7fff001fef2c = t932;
    *(uint8_t*)0x7fff001fef2b = t933;
    *(uint8_t*)0x7fff001fef2a = t934;
    *(uint8_t*)0x7fff001fef29 = t935;
    *(uint64_t*)0x7fff001fef28 = v10284;

    // 0x1418389e8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t936;
    *(uint8_t*)0x7fff001fef36 = t937;
    *(uint8_t*)0x7fff001fef35 = t938;
    *(uint8_t*)0x7fff001fef34 = t939;
    *(uint8_t*)0x7fff001fef33 = t940;
    *(uint8_t*)0x7fff001fef32 = t941;
    *(uint8_t*)0x7fff001fef31 = t942;
    *(uint64_t*)0x7fff001fef30 = v10504;

    // 0x1418389f5: movzx ecx, cl
    *(bytes<0>*)<sym> = t943;
    *(bytes<0>*)<sym> = t944;

    // 0x1418389f8: and ecx, 1
    *(bytes<0>*)<sym> = t945;

    // 0x1418389fb: movzx eax, al
    *(bytes<0>*)<sym> = t946;
    *(bytes<0>*)<sym> = t947;

    // 0x1418389fe: and eax, ecx
    *(bytes<0>*)<sym> = t948;

    // 0x141838a2d: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t949;
    *(uint8_t*)0x7fff001fef96 = t950;
    *(uint8_t*)0x7fff001fef95 = t951;
    *(uint8_t*)0x7fff001fef94 = t952;
    *(uint8_t*)0x7fff001fef93 = t953;
    *(uint8_t*)0x7fff001fef92 = t954;
    *(uint8_t*)0x7fff001fef91 = t955;
    *(uint64_t*)0x7fff001fef90 = v10673;

    // 0x141838a35: and r15d, ecx
    *(bytes<0>*)<sym> = t956;

    // 0x141838a7b: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t957;
    *(uint8_t*)0x7fff001fefb6 = t958;
    *(uint8_t*)0x7fff001fefb5 = t959;
    *(uint8_t*)0x7fff001fefb4 = t960;
    *(uint8_t*)0x7fff001fefb3 = t961;
    *(uint8_t*)0x7fff001fefb2 = t962;
    *(uint8_t*)0x7fff001fefb1 = t963;
    *(uint64_t*)0x7fff001fefb0 = v10777;

    // 0x141838afa: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t964;
    *(uint8_t*)0x7fff001fefde = t965;
    *(uint8_t*)0x7fff001fefdd = t966;
    *(uint8_t*)0x7fff001fefdc = t967;
    *(uint8_t*)0x7fff001fefdb = t968;
    *(uint8_t*)0x7fff001fefda = t969;
    *(uint8_t*)0x7fff001fefd9 = t970;
    *(uint64_t*)0x7fff001fefd8 = v10914;

    // 0x141838b13: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t971;
    *(uint8_t*)0x7fff001fefe6 = t972;
    *(uint8_t*)0x7fff001fefe5 = t973;
    *(uint8_t*)0x7fff001fefe4 = t974;
    *(uint8_t*)0x7fff001fefe3 = t975;
    *(uint8_t*)0x7fff001fefe2 = t976;
    *(uint8_t*)0x7fff001fefe1 = t977;
    *(uint64_t*)0x7fff001fefe0 = v10943;

    // 0x14044ac9e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x14044aca3;

    // 0x14044acab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x14044acaf;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t978;
    *(uint8_t*)0x7fff001feff6 = t979;
    *(uint8_t*)0x7fff001feff5 = t980;
    *(uint8_t*)0x7fff001feff4 = t981;
    *(uint8_t*)0x7fff001feff3 = t982;
    *(uint8_t*)0x7fff001feff2 = t983;
    *(uint8_t*)0x7fff001feff1 = t984;
    *(uint64_t*)0x7fff001feff0 = v11204;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t985;
    *(uint8_t*)0x7fff001fefee = t986;
    *(uint8_t*)0x7fff001fefed = t987;
    *(uint8_t*)0x7fff001fefec = t988;
    *(uint8_t*)0x7fff001fefeb = t989;
    *(uint8_t*)0x7fff001fefea = t990;
    *(uint8_t*)0x7fff001fefe9 = t991;
    *(uint64_t*)0x7fff001fefe8 = v11212;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t992;
    *(uint8_t*)0x7fff001fefe6 = t993;
    *(uint8_t*)0x7fff001fefe5 = t994;
    *(uint8_t*)0x7fff001fefe4 = t995;
    *(uint8_t*)0x7fff001fefe3 = t996;
    *(uint8_t*)0x7fff001fefe2 = t997;
    *(uint8_t*)0x7fff001fefe1 = t998;
    *(uint64_t*)0x7fff001fefe0 = v11244;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t999;
    *(uint8_t*)0x7fff001fefde = t1000;
    *(uint8_t*)0x7fff001fefdd = t1001;
    *(uint8_t*)0x7fff001fefdc = t1002;
    *(uint8_t*)0x7fff001fefdb = t1003;
    *(uint8_t*)0x7fff001fefda = t1004;
    *(uint8_t*)0x7fff001fefd9 = t1005;
    *(uint64_t*)0x7fff001fefd8 = v11242;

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
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;
```
