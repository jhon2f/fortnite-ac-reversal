# Devirtualized pseudocode — chain driver_140496398

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140496398` |
| seed | `0x3ab8d4588de21158` |
| insns_emulated | `4000` |
| expected_insns | `1219` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25b06` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1187 |
| raw mem_writes | 6754 |
| stmts after lifting | 2660 |
| constant-only writes before fold | 1149 |
| constant-only writes after fold  | 1149 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 596 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.99 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25b08
```

## CSE common sub-expressions

```
    t1 = (v2969 >> 0x2a)
    t2 = (v3002 * v2989)
    t3 = (v3008 >> 0x2a)
    t4 = (v3140 >> 0x29)
    t5 = (v3176 & v3174)
    t6 = (v3130 & v3174)
    t7 = (v3205 & v3174)
    t8 = (v3225 & v3174)
    t9 = (v3132 + v3010)
   t10 = (v3234 & v3174)
   t11 = concat(0x0, (((~(v3263) & ~(v3267)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3271)
   t13 = zext<?>(v3296)
   t14 = zext<?>(v3315)
   t15 = (v3324 + 0x20)
   t16 = (v3326 & v3174)
   t17 = zext<?>(v3351)
   t18 = zext<?>(v3354)
   t19 = zext<?>(v3357)
   t20 = zext<?>(v3366)
   t21 = zext<?>(v3374)
   t22 = (v3382 >> 0x3f)
   t23 = (0x20 + v3132)
   t24 = (v3391 & v3174)
   t25 = zext<?>(v3421)
   t26 = zext<?>(v3443)
   t27 = zext<?>(v3451)
   t28 = zext<?>(v3459)
   t29 = concat(extract<63:8>(v3460), (extract<7:0>(v3384) ^ extract<7:0>(v3451)))
   t30 = concat(extract<63:8>(v3469), (extract<7:0>(v3451) ^ extract<7:0>(v3374)))
   t31 = concat(extract<63:8>(v3469), ((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))))
   t32 = concat(extract<63:8>(v3469), (((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ extract<7:0>(v3374)))
   t33 = (v3355 << 0x2a)
   t34 = (v3492 | v3247)
   t35 = (v3508 ^ v3506)
   t36 = (v3510 * v3506)
   t37 = (v3521 >> 0x3c)
   t38 = (v3530 >> 0x20)
   t39 = (v3532 >> (zext<64>(extract<7:0>(v3523)) & 0x3f))
   t40 = (v3539 ^ v3517)
   t41 = (v3566 ^ v3553)
   t42 = (v3568 * v3553)
   t43 = (v3579 >> 0x3c)
   t44 = (v3588 >> 0x20)
   t45 = (v3590 >> (zext<64>(extract<7:0>(v3581)) & 0x3f))
   t46 = (v3546 * v3506)
   t47 = (v3597 ^ v3575)
   t48 = (v3608 * v3553)
   t49 = (v3604 ^ v3615)
   t50 = (v3628 ^ v3626)
   t51 = (v3630 * v3626)
   t52 = (v3641 >> 0x3c)
   t53 = (v3650 >> 0x20)
   t54 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t55 = (v3666 ^ v3619)
   t56 = (v3659 ^ v3637)
   t57 = (v3675 * v3626)
   t58 = (v3682 ^ v3615)
   t59 = (v3693 ^ v3686)
   t60 = (v3695 | v3668)
   t61 = (v3499 ^ v3709)
   t62 = (v3711 * v3709)
   t63 = (v3722 >> 0x3c)
   t64 = (v3731 >> 0x20)
   t65 = (v3733 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t66 = (v3740 ^ v3718)
   t67 = (v3747 * v3709)
   t68 = (v3754 ^ v3615)
   t69 = (v3765 ^ v3758)
   t70 = (v3767 | v3702)
   t71 = concat(extract<63:8>(v3469), ~((((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ extract<7:0>(v3374))))
   t72 = concat(extract<63:8>(v3702), ((v3779 == 0) ? 0x1 : 0x0))
   t73 = concat(extract<63:8>(v3702), (((v3779 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ extract<7:0>(v3374)))))
   t74 = concat(extract<63:8>(v3452), (extract<7:0>(v3451) ^ (((v3779 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ extract<7:0>(v3374))))))
   t75 = concat(extract<63:8>(v3452), ((extract<7:0>(v3451) ^ (((v3779 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ extract<7:0>(v3374))))) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))))
   t76 = concat(extract<63:8>(v3452), (((extract<7:0>(v3451) ^ (((v3779 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ extract<7:0>(v3374))))) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ (((v3779 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ extract<7:0>(v3374))))))
   t77 = zext<?>(v3814)
   t78 = (v3815 * v2862)
   t79 = (v3832 * v2403)
   t80 = (v3132 + v3836)
   t81 = (v3840 & v3848)
   t82 = (v3836 >> 0x2a)
   t83 = zext<?>(v3872)
   t84 = (v3873 << 0x2a)
   t85 = (v3881 | v3850)
   t86 = (v3897 ^ v3895)
   t87 = (v3901 * v3895)
   t88 = (v3912 >> 0x3c)
   t89 = (v3921 >> 0x20)
   t90 = (v3923 >> (zext<64>(extract<7:0>(v3914)) & 0x3f))
   t91 = (v3939 ^ v3937)
   t92 = (v3941 * v3937)
   t93 = (v3952 >> 0x3c)
   t94 = (v3961 >> 0x20)
   t95 = (v3963 >> (zext<64>(extract<7:0>(v3954)) & 0x3f))
   t96 = (v3930 ^ v3908)
   t97 = (v3977 * v3895)
   t98 = (v3970 ^ v3948)
   t99 = (v3988 * v3937)
  t100 = (v3984 ^ v3995)
  t101 = (v4006 ^ v3999)
  t102 = (v4030 ^ v4028)
  t103 = (v4032 * v4028)
  t104 = (v4043 >> 0x3c)
  t105 = (v4052 >> 0x20)
  t106 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
  t107 = (v4061 ^ v4039)
  t108 = (v4068 * v4028)
  t109 = (v4075 ^ v3995)
  t110 = (v4097 ^ v4079)
  t111 = (v4099 | v4015)
  t112 = concat(0x0, ((v4129 == 1) ? 0x1 : 0x0))
  t113 = (v4135 ^ v4133)
  t114 = (v4137 * v4133)
  t115 = (v4148 >> 0x3c)
  t116 = (v4157 >> 0x20)
  t117 = (v4159 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
  t118 = (v4166 ^ v4144)
  t119 = (v4173 * v4133)
  t120 = (v4180 ^ v3995)
  t121 = (v4191 ^ v4184)
  t122 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v4215)
  t124 = (v4236 ^ v4234)
  t125 = (v4238 * v4234)
  t126 = (v4249 >> 0x3c)
  t127 = (v4258 >> 0x20)
  t128 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
  t129 = (v4276 ^ v4274)
  t130 = (v4278 * v4274)
  t131 = (v4289 >> 0x3c)
  t132 = (v4298 >> 0x20)
  t133 = (v4300 >> (zext<64>(extract<7:0>(v4291)) & 0x3f))
  t134 = (v4267 ^ v4245)
  t135 = (v4314 * v4234)
  t136 = (v4307 ^ v4285)
  t137 = (v4325 * v4274)
  t138 = (v4332 ^ v4321)
  t139 = (v4354 ^ v4336)
  t140 = (v4374 + v4356)
  t141 = (v4384 >> 0x2a)
  t142 = (v4393 + v4376)
  t143 = (v4395 & v3848)
  t144 = zext<?>(v4420)
  t145 = zext<?>(v4431)
  t146 = zext<?>(v4439)
  t147 = (v4376 >> 0x3f)
  t148 = concat(extract<63:8>(v4454), (extract<7:0>(v4454) ^ extract<7:0>(v4447)))
  t149 = zext<?>(v4463)
  t150 = concat(extract<63:8>(v4464), (extract<7:0>(v4447) ^ extract<7:0>(v4439)))
  t151 = concat(extract<63:8>(v4464), ((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))))
  t152 = concat(extract<63:8>(v4464), (((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ extract<7:0>(v4439)))
  t153 = (v4421 << 0x2a)
  t154 = (v4487 | v4418)
  t155 = (v4503 ^ v4501)
  t156 = (v4505 * v4501)
  t157 = (v4516 >> 0x3c)
  t158 = (v4525 >> 0x20)
  t159 = (v4527 >> (zext<64>(extract<7:0>(v4518)) & 0x3f))
  t160 = (v4543 ^ v4541)
  t161 = (v4545 * v4541)
  t162 = (v4556 >> 0x3c)
  t163 = (v4565 >> 0x20)
  t164 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
  t165 = (v4534 ^ v4512)
  t166 = (v4581 * v4501)
  t167 = (v4574 ^ v4552)
  t168 = (v4592 * v4541)
  t169 = (v4599 ^ v4588)
  t170 = (v4610 ^ v4603)
  t171 = (v4621 ^ v4619)
  t172 = (v4623 * v4619)
  t173 = (v4634 >> 0x3c)
  t174 = (v4643 >> 0x20)
  t175 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
  t176 = (v4652 ^ v4630)
  t177 = (v4659 * v4619)
  t178 = (v4666 ^ v4588)
  t179 = (v4677 ^ v4670)
  t180 = (v4679 | v4612)
  t181 = (v4494 ^ v4693)
  t182 = (v4695 * v4693)
  t183 = (v4706 >> 0x3c)
  t184 = (v4715 >> 0x20)
  t185 = (v4717 >> (zext<64>(extract<7:0>(v4708)) & 0x3f))
  t186 = (v4724 ^ v4702)
  t187 = (v4731 * v4693)
  t188 = (v4738 ^ v4588)
  t189 = (v4749 ^ v4742)
  t190 = (v4751 | v4686)
  t191 = concat(extract<63:8>(v4464), ~((((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ extract<7:0>(v4439))))
  t192 = concat(extract<63:8>(v4758), ((v4763 == 0) ? 0x1 : 0x0))
  t193 = concat(extract<63:8>(v4758), (((v4763 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ extract<7:0>(v4439)))))
  t194 = concat(extract<63:8>(v4447), (extract<7:0>(v4447) ^ (((v4763 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ extract<7:0>(v4439))))))
  t195 = concat(extract<63:8>(v4447), ((extract<7:0>(v4447) ^ (((v4763 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ extract<7:0>(v4439))))) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))))
  t196 = concat(extract<63:8>(v4447), (((extract<7:0>(v4447) ^ (((v4763 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ extract<7:0>(v4439))))) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ (((v4763 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ extract<7:0>(v4439))))))
  t197 = zext<?>(v4798)
  t198 = (v4812 * v4799)
  t199 = (v4814 - v3828)
  t200 = (v4818 * v4216)
  t201 = (v3828 + v4830)
  t202 = (v4832 + v4826)
  t203 = (v4893 - v3828)
  t204 = (v4903 - v4853)
  t205 = (v5617 + v5499)
  t206 = (v5619 * v5627)
  t207 = (v5637 - v5629)
  t208 = (v5652 + v5644)
  t209 = (v5846 * v5789)
  t210 = (v5854 + v5850)
  t211 = (v5789 * v5864)
  t212 = (v5866 - v5850)
  t213 = (v5838 - v5850)
  t214 = (v5870 * v5886)
  t215 = (v5856 + v5888)
  t216 = (v5878 - v5888)
  t217 = (v5919 + v5911)
  t218 = (v3899 ^ v6086)
  t219 = (v6088 * v6086)
  t220 = (v6099 >> 0x3c)
  t221 = (v6108 >> 0x20)
  t222 = (v6110 >> (zext<64>(extract<7:0>(v6101)) & 0x3f))
  t223 = (v6117 ^ v6095)
  t224 = (v6124 * v6086)
  t225 = (v6131 ^ v3995)
  t226 = (v6155 * v5848)
  t227 = (v6163 + v6157)
  t228 = (v6183 + v6135)
  t229 = (v6191 + v6193)
  t230 = (v6195 * v5886)
  t231 = (v6191 - v6199)
  t232 = (v6211 + v6203)
  t233 = zext<?>(v6273)
  t234 = (v6441 - v5679)
  t235 = (v6519 * v3815)
  t236 = (v6213 * v6281)
  t237 = (v6183 - v6199)
  t238 = (v6549 - v6525)
  t239 = (v6565 + v6557)
  t240 = (v6557 - v6575)
  t241 = (v6782 + v6772)
  t242 = (v6810 + v6802)
  t243 = (v6521 + v5447)
  t244 = (v6828 + v6199)
  t245 = (v6836 + v6525)
  t246 = (v6844 + v6575)
  t247 = (v6860 + v6885)
  t248 = (v6914 << 0x2a)
  t249 = (v6916 + v3393)
  t250 = (v6933 * v6931)
  t251 = (v6937 + v6941)
  t252 = (v6947 * v6943)
  t253 = (v6953 * v6935)
  t254 = (v6960 - v6949)
  t255 = (v6999 * v6997)
  t256 = (v7005 + v7001)
  t257 = (v6964 * v6997)
  t258 = -(v6989)
  t259 = (v7049 + v6937)
  t260 = (v6997 * v7065)
  t261 = (v7067 - v6989)
  t262 = (v7071 + v6937)
  t263 = (v7065 - v6989)
  t264 = (v7087 + v6937)
  t265 = (v6937 - v6989)
  t266 = (v7007 + v7103)
  t267 = (v7015 + v6989)
  t268 = (v6943 - v6989)
  t269 = (v7111 * v7135)
  t270 = (v7119 + v7137)
  t271 = (v7127 - v7137)
  t272 = (v7057 - v7137)
  t273 = (v7079 - v7137)
  t274 = (v7095 - v7137)
  t275 = (v7149 * v7181)
  t276 = (v7141 + v7183)
  t277 = (v7157 - v7183)
  t278 = (v7165 - v7183)
  t279 = (v7173 - v7183)
  t280 = (v7187 + v7221)
  t281 = (v7203 - v7221)
  t282 = (v7211 - v7221)
  t283 = (v7296 - v7303)
  t284 = (v7313 + v7305)
  t285 = (v7359 | v4008)
  t286 = (v7361 | v4099)
  t287 = concat(extract<63:8>(v7368), ((v7373 == 0) ? 0x1 : 0x0))
  t288 = concat(0x0, (0x1 & ((v7373 == 0) ? 0x1 : 0x0)))
  t289 = zext<?>(v7385)
  t290 = zext<?>(v7388)
  t291 = zext<?>(v7396)
  t292 = (v7315 * v7397)
  t293 = (v7423 - v7303)
  t294 = (v7427 - v7406)
  t295 = (v7443 + v7406)
  t296 = (v7425 + v7447)
  t297 = -(v7447)
  t298 = -(v7527)
  t299 = (v7529 * v7135)
  t300 = (v7541 * v6941)
  t301 = (v7543 - v7525)
  t302 = (v7549 - v7537)
  t303 = (v7557 + v7565)
  t304 = (v7545 + v6443)
  t305 = (v7583 - v7537)
  t306 = (v7575 - v7537)
  t307 = (v7537 + v7525)
  t308 = (v7609 * v7567)
  t309 = (v7585 - v7611)
  t310 = (v7593 - v7611)
  t311 = (v7567 - v7611)
  t312 = (v7601 + v7611)
  t313 = (v7623 - v7649)
  t314 = (v7631 - v7649)
  t315 = (v7639 + v7649)
  t316 = (v7697 + v7689)
  t317 = (v7788 - v7790)
  t318 = (v7792 * v7410)
  t319 = -(v7790)
  t320 = (v8055 - v7800)
  t321 = (v8073 + v7800)
  t322 = (v7790 + v8077)
  t323 = -(v8077)
  t324 = (v8130 * v8126)
  t325 = (v8140 * v8128)
  t326 = (v8153 * v8147)
  t327 = (v8155 + v8132)
  t328 = (v8128 * v8151)
  t329 = (v8171 * v8147)
  t330 = (v8173 + v8167)
  t331 = (v8185 ^ v4336)
  t332 = (v8201 + v8187)
  t333 = (0xffffffffffffffff + zext<?>(v8205))
  t334 = zext<?>(v8220)
  t335 = (v8223 & v8203)
  t336 = (v8315 & v8362)
  t337 = zext<?>(v8379)
  t338 = (v8317 & v8362)
  t339 = (v8403 << 0x2a)
  t340 = (v8411 | v8388)
  t341 = (v8425 * v8126)
  t342 = (v8427 + v8177)
  t343 = (v8418 + v8177)
  t344 = (v8439 * v8463)
  t345 = (v8159 + v8465)
  t346 = (v8447 - v8465)
  t347 = (v8433 - v8465)
  t348 = (v8455 - v8465)
  t349 = (v8477 * v8501)
  t350 = (v8469 + v8503)
  t351 = (v8485 - v8503)
  t352 = (v8493 - v8503)
  t353 = (v8507 + v8533)
  t354 = (v8523 - v8533)
  t355 = (v8515 - v8533)
  t356 = (v8608 - v8610)
  t357 = (v8612 * v7397)
  t358 = -(v8610)
  t359 = (v8624 - v8620)
  t360 = (v8640 + v8620)
  t361 = (v8610 + v8646)
  t362 = -(v8646)
  t363 = (v8711 | v8463)
  t364 = (v8718 * v8701)
  t365 = (v8695 + v8725)
  t366 = (v8737 - v8729)
  t367 = (v8725 + v8697)
  t368 = (v8755 + v8747)
  t369 = (v8790 + v6135)
  t370 = (v8792 * v8463)
  t371 = (v8804 - v8800)
  t372 = (v8806 + v8814)
  t373 = (v8800 + v8693)
  t374 = (v8834 + v8832)
  t375 = (v8869 * v8136)
  t376 = (v8875 + v8871)
  t377 = (v8877 + 0x89b32)
  t378 = (v8905 * v8463)
  t379 = (v8867 * v8911)
  t380 = (v8897 - v8907)
  t381 = (v8911 + v8917)
  t382 = (v8925 * v8501)
  t383 = (v8917 - v8933)
  t384 = (v8947 + v8937)
  t385 = (v8937 - v8957)
  t386 = (v8983 + v8981)
  t387 = (v8913 + v5057)
  t388 = (v9005 + v8907)
  t389 = (v9013 + v8945)
  t390 = (v9021 + v8957)
  t391 = (v9053 + v9045)
  t392 = (v9055 + v6895)
  t393 = (v9239 * v9237)
  t394 = (v9245 >> 0x20)
  t395 = (v9254 >> 0x3c)
  t396 = (v9247 >> (zext<64>(extract<7:0>(v9256)) & 0x3f))
  t397 = (v9263 ^ v9241)
  t398 = (v9272 * v9237)
  t399 = (v9279 ^ v9233)
  t400 = (v9235 << 0x30)
  t401 = (v9290 | v9129)
  t402 = (v9304 * v9283)
  t403 = -(v9306)
  t404 = (v9322 * v9283)
  t405 = (v9328 ^ v9233)
  t406 = (v9330 ^ v9324)
  t407 = (v9344 * v9283)
  t408 = (v9350 - v9346)
  t409 = extract<63:56>(v2048)
  t410 = extract<55:48>(v2048)
  t411 = extract<47:40>(v2048)
  t412 = extract<39:32>(v2048)
  t413 = extract<31:24>(v2048)
  t414 = extract<23:16>(v2048)
  t415 = extract<15:8>(v2048)
  t416 = extract<63:56>(v2050)
  t417 = extract<55:48>(v2050)
  t418 = extract<47:40>(v2050)
  t419 = extract<39:32>(v2050)
  t420 = extract<31:24>(v2050)
  t421 = extract<23:16>(v2050)
  t422 = extract<15:8>(v2050)
  t423 = extract<63:56>(v2054)
  t424 = extract<55:48>(v2054)
  t425 = extract<47:40>(v2054)
  t426 = extract<39:32>(v2054)
  t427 = extract<31:24>(v2054)
  t428 = extract<23:16>(v2054)
  t429 = extract<15:8>(v2054)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2056)
  t438 = extract<55:48>(v2056)
  t439 = extract<47:40>(v2056)
  t440 = extract<39:32>(v2056)
  t441 = extract<31:24>(v2056)
  t442 = extract<23:16>(v2056)
  t443 = extract<15:8>(v2056)
  t444 = extract<63:56>(v2051)
  t445 = extract<55:48>(v2051)
  t446 = extract<47:40>(v2051)
  t447 = extract<39:32>(v2051)
  t448 = extract<31:24>(v2051)
  t449 = extract<23:16>(v2051)
  t450 = extract<15:8>(v2051)
  t451 = extract<63:56>(v2053)
  t452 = extract<55:48>(v2053)
  t453 = extract<47:40>(v2053)
  t454 = extract<39:32>(v2053)
  t455 = extract<31:24>(v2053)
  t456 = extract<23:16>(v2053)
  t457 = extract<15:8>(v2053)
  t458 = extract<63:56>(v2055)
  t459 = extract<55:48>(v2055)
  t460 = extract<47:40>(v2055)
  t461 = extract<39:32>(v2055)
  t462 = extract<31:24>(v2055)
  t463 = extract<23:16>(v2055)
  t464 = extract<15:8>(v2055)
  t465 = extract<63:56>(v2057)
  t466 = extract<55:48>(v2057)
  t467 = extract<47:40>(v2057)
  t468 = extract<39:32>(v2057)
  t469 = extract<31:24>(v2057)
  t470 = extract<23:16>(v2057)
  t471 = extract<15:8>(v2057)
  t472 = extract<63:56>(v2403)
  t473 = extract<55:48>(v2403)
  t474 = extract<47:40>(v2403)
  t475 = extract<39:32>(v2403)
  t476 = extract<31:24>(v2403)
  t477 = extract<23:16>(v2403)
  t478 = extract<15:8>(v2403)
  t479 = extract<63:56>(v2059)
  t480 = extract<55:48>(v2059)
  t481 = extract<47:40>(v2059)
  t482 = extract<39:32>(v2059)
  t483 = extract<31:24>(v2059)
  t484 = extract<23:16>(v2059)
  t485 = extract<15:8>(v2059)
  t486 = extract<63:56>(v2049)
  t487 = extract<55:48>(v2049)
  t488 = extract<47:40>(v2049)
  t489 = extract<39:32>(v2049)
  t490 = extract<31:24>(v2049)
  t491 = extract<23:16>(v2049)
  t492 = extract<15:8>(v2049)
  t493 = extract<63:56>(v2971)
  t494 = extract<55:48>(v2971)
  t495 = extract<47:40>(v2971)
  t496 = extract<39:32>(v2971)
  t497 = extract<31:24>(v2971)
  t498 = extract<23:16>(v2971)
  t499 = extract<15:8>(v2971)
  t500 = extract<63:56>(v2989)
  t501 = extract<55:48>(v2989)
  t502 = extract<47:40>(v2989)
  t503 = extract<39:32>(v2989)
  t504 = extract<31:24>(v2989)
  t505 = extract<23:16>(v2989)
  t506 = extract<15:8>(v2989)
  t507 = extract<63:56>(v3012)
  t508 = extract<55:48>(v3012)
  t509 = extract<47:40>(v3012)
  t510 = extract<39:32>(v3012)
  t511 = extract<31:24>(v3012)
  t512 = extract<23:16>(v3012)
  t513 = extract<15:8>(v3012)
  t514 = extract<63:56>(v2807)
  t515 = extract<55:48>(v2807)
  t516 = extract<47:40>(v2807)
  t517 = extract<39:32>(v2807)
  t518 = extract<31:24>(v2807)
  t519 = extract<23:16>(v2807)
  t520 = extract<15:8>(v2807)
  t521 = extract<63:56>(v3142)
  t522 = extract<55:48>(v3142)
  t523 = extract<47:40>(v3142)
  t524 = extract<39:32>(v3142)
  t525 = extract<31:24>(v3142)
  t526 = extract<23:16>(v3142)
  t527 = extract<15:8>(v3142)
  t528 = extract<63:56>(v3178)
  t529 = extract<55:48>(v3178)
  t530 = extract<47:40>(v3178)
  t531 = extract<39:32>(v3178)
  t532 = extract<31:24>(v3178)
  t533 = extract<23:16>(v3178)
  t534 = extract<15:8>(v3178)
  t535 = extract<63:56>(v3207)
  t536 = extract<55:48>(v3207)
  t537 = extract<47:40>(v3207)
  t538 = extract<39:32>(v3207)
  t539 = extract<31:24>(v3207)
  t540 = extract<23:16>(v3207)
  t541 = extract<15:8>(v3207)
  t542 = extract<63:56>(v3010)
  t543 = extract<55:48>(v3010)
  t544 = extract<47:40>(v3010)
  t545 = extract<39:32>(v3010)
  t546 = extract<31:24>(v3010)
  t547 = extract<23:16>(v3010)
  t548 = extract<15:8>(v3010)
  t549 = (v3207 - v3247)
  t550 = extract<31:0>(v2971)
  t551 = (v3198 - v3185)
  t552 = (v3271 + zext<?>(v3290))
  t553 = (v3198 - v3227)
  t554 = (v3296 - zext<?>(v3309))
  t555 = (v3334 - 0x20)
  t556 = extract<31:0>((v3316 + v3349))
  t557 = extract<31:0>((v3352 + v3269))
  t558 = ((v3351 + extract<31:0>(v3269)) + zext<?>(v3343))
  t559 = (v3357 >> 0x15)
  t560 = (v3366 & 0x1)
  t561 = extract<63:56>(v3393)
  t562 = extract<55:48>(v3393)
  t563 = extract<47:40>(v3393)
  t564 = extract<39:32>(v3393)
  t565 = extract<31:24>(v3393)
  t566 = extract<23:16>(v3393)
  t567 = extract<15:8>(v3393)
  t568 = (v3393 - v3305)
  t569 = (v3315 + zext<?>(v3413))
  t570 = extract<63:56>(v3422)
  t571 = extract<55:48>(v3422)
  t572 = extract<47:40>(v3422)
  t573 = extract<39:32>(v3422)
  t574 = extract<31:24>(v3421)
  t575 = extract<23:16>(v3421)
  t576 = extract<15:8>(v3421)
  t577 = (v3421 >> 0x15)
  t578 = (v3443 & 0x1)
  t579 = extract<31:0>(v3384)
  t580 = (((extract<7:0>(v3451) ^ (((v3779 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ extract<7:0>(v3374))))) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ (((v3779 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3451) ^ extract<7:0>(v3374)) & (extract<7:0>(v3384) ^ extract<7:0>(v3451))) ^ extract<7:0>(v3374)))))
  t581 = zext<?>(v3813)
  t582 = extract<63:56>(v3815)
  t583 = extract<55:48>(v3815)
  t584 = extract<47:40>(v3815)
  t585 = extract<39:32>(v3815)
  t586 = extract<31:24>(v3814)
  t587 = extract<23:16>(v3814)
  t588 = extract<15:8>(v3814)
  t589 = (v3850 - v3305)
  t590 = ((extract<31:0>(v3857) + v3315) + zext<?>(v3866))
  t591 = extract<63:56>(v4008)
  t592 = extract<55:48>(v4008)
  t593 = extract<47:40>(v4008)
  t594 = extract<39:32>(v4008)
  t595 = extract<31:24>(v4008)
  t596 = extract<23:16>(v4008)
  t597 = extract<15:8>(v4008)
  t598 = extract<63:56>(v3995)
  t599 = extract<55:48>(v3995)
  t600 = extract<47:40>(v3995)
  t601 = extract<39:32>(v3995)
  t602 = extract<31:24>(v3995)
  t603 = extract<23:16>(v3995)
  t604 = extract<15:8>(v3995)
  t605 = extract<63:56>(v4099)
  t606 = extract<55:48>(v4099)
  t607 = extract<47:40>(v4099)
  t608 = extract<39:32>(v4099)
  t609 = extract<31:24>(v4099)
  t610 = extract<23:16>(v4099)
  t611 = extract<15:8>(v4099)
  t612 = extract<63:56>(v4193)
  t613 = extract<55:48>(v4193)
  t614 = extract<47:40>(v4193)
  t615 = extract<39:32>(v4193)
  t616 = extract<31:24>(v4193)
  t617 = extract<23:16>(v4193)
  t618 = extract<15:8>(v4193)
  t619 = (extract<31:0>(v4213) & extract<31:0>(v4131))
  t620 = extract<63:56>(v4216)
  t621 = extract<55:48>(v4216)
  t622 = extract<47:40>(v4216)
  t623 = extract<39:32>(v4216)
  t624 = extract<31:24>(v4215)
  t625 = extract<23:16>(v4215)
  t626 = extract<15:8>(v4215)
  t627 = extract<63:56>(v4336)
  t628 = extract<55:48>(v4336)
  t629 = extract<47:40>(v4336)
  t630 = extract<39:32>(v4336)
  t631 = extract<31:24>(v4336)
  t632 = extract<23:16>(v4336)
  t633 = extract<15:8>(v4336)
  t634 = extract<63:56>(v4356)
  t635 = extract<55:48>(v4356)
  t636 = extract<47:40>(v4356)
  t637 = extract<39:32>(v4356)
  t638 = extract<31:24>(v4356)
  t639 = extract<23:16>(v4356)
  t640 = extract<15:8>(v4356)
  t641 = (v4403 - v3207)
  t642 = ((extract<31:0>(v4386) + extract<31:0>(v3012)) + zext<?>(v4412))
  t643 = (v4420 >> 0x15)
  t644 = (v4431 & 0x1)
  t645 = extract<31:0>(v4447)
  t646 = (((extract<7:0>(v4447) ^ (((v4763 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ extract<7:0>(v4439))))) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ (((v4763 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4447) ^ extract<7:0>(v4439)) & (extract<7:0>(v4454) ^ extract<7:0>(v4447))) ^ extract<7:0>(v4439)))))
  t647 = zext<?>(v4797)
  t648 = extract<63:56>(v4799)
  t649 = extract<55:48>(v4799)
  t650 = extract<47:40>(v4799)
  t651 = extract<39:32>(v4799)
  t652 = extract<31:24>(v4798)
  t653 = extract<23:16>(v4798)
  t654 = extract<15:8>(v4798)
  t655 = extract<63:56>(v4834)
  t656 = extract<55:48>(v4834)
  t657 = extract<47:40>(v4834)
  t658 = extract<39:32>(v4834)
  t659 = extract<31:24>(v4834)
  t660 = extract<23:16>(v4834)
  t661 = extract<15:8>(v4834)
  t662 = extract<63:56>(v5460)
  t663 = extract<55:48>(v5460)
  t664 = extract<47:40>(v5460)
  t665 = extract<39:32>(v5460)
  t666 = extract<31:24>(v5460)
  t667 = extract<23:16>(v5460)
  t668 = extract<15:8>(v5460)
  t669 = extract<63:56>(v5473)
  t670 = extract<55:48>(v5473)
  t671 = extract<47:40>(v5473)
  t672 = extract<39:32>(v5473)
  t673 = extract<31:24>(v5473)
  t674 = extract<23:16>(v5473)
  t675 = extract<15:8>(v5473)
  t676 = extract<63:56>(v5499)
  t677 = extract<55:48>(v5499)
  t678 = extract<47:40>(v5499)
  t679 = extract<39:32>(v5499)
  t680 = extract<31:24>(v5499)
  t681 = extract<23:16>(v5499)
  t682 = extract<15:8>(v5499)
  t683 = extract<63:56>(v5512)
  t684 = extract<55:48>(v5512)
  t685 = extract<47:40>(v5512)
  t686 = extract<39:32>(v5512)
  t687 = extract<31:24>(v5512)
  t688 = extract<23:16>(v5512)
  t689 = extract<15:8>(v5512)
  t690 = extract<63:56>(v5527)
  t691 = extract<55:48>(v5527)
  t692 = extract<47:40>(v5527)
  t693 = extract<39:32>(v5527)
  t694 = extract<31:24>(v5527)
  t695 = extract<23:16>(v5527)
  t696 = extract<15:8>(v5527)
  t697 = extract<63:56>(v5540)
  t698 = extract<55:48>(v5540)
  t699 = extract<47:40>(v5540)
  t700 = extract<39:32>(v5540)
  t701 = extract<31:24>(v5540)
  t702 = extract<23:16>(v5540)
  t703 = extract<15:8>(v5540)
  t704 = extract<63:56>(v5525)
  t705 = extract<55:48>(v5525)
  t706 = extract<47:40>(v5525)
  t707 = extract<39:32>(v5525)
  t708 = extract<31:24>(v5525)
  t709 = extract<23:16>(v5525)
  t710 = extract<15:8>(v5525)
  t711 = extract<63:56>(v5679)
  t712 = extract<55:48>(v5679)
  t713 = extract<47:40>(v5679)
  t714 = extract<39:32>(v5679)
  t715 = extract<31:24>(v5679)
  t716 = extract<23:16>(v5679)
  t717 = extract<15:8>(v5679)
  t718 = extract<63:56>(v5892)
  t719 = extract<55:48>(v5892)
  t720 = extract<47:40>(v5892)
  t721 = extract<39:32>(v5892)
  t722 = extract<31:24>(v5892)
  t723 = extract<23:16>(v5892)
  t724 = extract<15:8>(v5892)
  t725 = extract<63:56>(v5921)
  t726 = extract<55:48>(v5921)
  t727 = extract<47:40>(v5921)
  t728 = extract<39:32>(v5921)
  t729 = extract<31:24>(v5921)
  t730 = extract<23:16>(v5921)
  t731 = extract<15:8>(v5921)
  t732 = extract<63:56>(v6135)
  t733 = extract<55:48>(v6135)
  t734 = extract<47:40>(v6135)
  t735 = extract<39:32>(v6135)
  t736 = extract<31:24>(v6135)
  t737 = extract<23:16>(v6135)
  t738 = extract<15:8>(v6135)
  t739 = (v4215 & v4798)
  t740 = extract<63:56>(v6274)
  t741 = extract<55:48>(v6274)
  t742 = extract<47:40>(v6274)
  t743 = extract<39:32>(v6274)
  t744 = extract<31:24>(v6273)
  t745 = extract<23:16>(v6273)
  t746 = extract<15:8>(v6273)
  t747 = extract<63:56>(v6443)
  t748 = extract<55:48>(v6443)
  t749 = extract<47:40>(v6443)
  t750 = extract<39:32>(v6443)
  t751 = extract<31:24>(v6443)
  t752 = extract<23:16>(v6443)
  t753 = extract<15:8>(v6443)
  t754 = extract<63:56>(v6462)
  t755 = extract<55:48>(v6462)
  t756 = extract<47:40>(v6462)
  t757 = extract<39:32>(v6462)
  t758 = extract<31:24>(v6462)
  t759 = extract<23:16>(v6462)
  t760 = extract<15:8>(v6462)
  t761 = extract<63:56>(v6502)
  t762 = extract<55:48>(v6502)
  t763 = extract<47:40>(v6502)
  t764 = extract<39:32>(v6502)
  t765 = extract<31:24>(v6502)
  t766 = extract<23:16>(v6502)
  t767 = extract<15:8>(v6502)
  t768 = extract<63:56>(v6895)
  t769 = extract<55:48>(v6895)
  t770 = extract<47:40>(v6895)
  t771 = extract<39:32>(v6895)
  t772 = extract<31:24>(v6895)
  t773 = extract<23:16>(v6895)
  t774 = extract<15:8>(v6895)
  t775 = extract<63:56>(v6935)
  t776 = extract<55:48>(v6935)
  t777 = extract<47:40>(v6935)
  t778 = extract<39:32>(v6935)
  t779 = extract<31:24>(v6935)
  t780 = extract<23:16>(v6935)
  t781 = extract<15:8>(v6935)
  t782 = extract<63:56>(v7275)
  t783 = extract<55:48>(v7275)
  t784 = extract<47:40>(v7275)
  t785 = extract<39:32>(v7275)
  t786 = extract<31:24>(v7275)
  t787 = extract<23:16>(v7275)
  t788 = extract<15:8>(v7275)
  t789 = (0x1 & ((v7373 == 0) ? 0x1 : 0x0))
  t790 = zext<?>(v7384)
  t791 = (v7385 & v3814)
  t792 = (v7388 | v6273)
  t793 = extract<63:56>(v7397)
  t794 = extract<55:48>(v7397)
  t795 = extract<47:40>(v7397)
  t796 = extract<39:32>(v7397)
  t797 = extract<31:24>(v7396)
  t798 = extract<23:16>(v7396)
  t799 = extract<15:8>(v7396)
  t800 = extract<63:56>(v7506)
  t801 = extract<55:48>(v7506)
  t802 = extract<47:40>(v7506)
  t803 = extract<39:32>(v7506)
  t804 = extract<31:24>(v7506)
  t805 = extract<23:16>(v7506)
  t806 = extract<15:8>(v7506)
  t807 = extract<63:56>(v7971)
  t808 = extract<55:48>(v7971)
  t809 = extract<47:40>(v7971)
  t810 = extract<39:32>(v7971)
  t811 = extract<31:24>(v7971)
  t812 = extract<23:16>(v7971)
  t813 = extract<15:8>(v7971)
  t814 = extract<63:56>(v7984)
  t815 = extract<55:48>(v7984)
  t816 = extract<47:40>(v7984)
  t817 = extract<39:32>(v7984)
  t818 = extract<31:24>(v7984)
  t819 = extract<23:16>(v7984)
  t820 = extract<15:8>(v7984)
  t821 = extract<63:56>(v7997)
  t822 = extract<55:48>(v7997)
  t823 = extract<47:40>(v7997)
  t824 = extract<39:32>(v7997)
  t825 = extract<31:24>(v7997)
  t826 = extract<23:16>(v7997)
  t827 = extract<15:8>(v7997)
  t828 = extract<63:56>(v7711)
  t829 = extract<55:48>(v7711)
  t830 = extract<47:40>(v7711)
  t831 = extract<39:32>(v7711)
  t832 = extract<31:24>(v7711)
  t833 = extract<23:16>(v7711)
  t834 = extract<15:8>(v7711)
  t835 = extract<63:56>(v8107)
  t836 = extract<55:48>(v8107)
  t837 = extract<47:40>(v8107)
  t838 = extract<39:32>(v8107)
  t839 = extract<31:24>(v8107)
  t840 = extract<23:16>(v8107)
  t841 = extract<15:8>(v8107)
  t842 = extract<15:0>(v8211)
  t843 = zext<?>(v8219)
  t844 = (v8364 - v3178)
  t845 = (extract<31:0>(v2971) + zext<?>(v8373))
  t846 = extract<63:56>(v8589)
  t847 = extract<55:48>(v8589)
  t848 = extract<47:40>(v8589)
  t849 = extract<39:32>(v8589)
  t850 = extract<31:24>(v8589)
  t851 = extract<23:16>(v8589)
  t852 = extract<15:8>(v8589)
  t853 = extract<63:56>(v8674)
  t854 = extract<55:48>(v8674)
  t855 = extract<47:40>(v8674)
  t856 = extract<39:32>(v8674)
  t857 = extract<31:24>(v8674)
  t858 = extract<23:16>(v8674)
  t859 = extract<15:8>(v8674)
  t860 = extract<63:56>(v8771)
  t861 = extract<55:48>(v8771)
  t862 = extract<47:40>(v8771)
  t863 = extract<39:32>(v8771)
  t864 = extract<31:24>(v8771)
  t865 = extract<23:16>(v8771)
  t866 = extract<15:8>(v8771)
  t867 = extract<63:56>(v8848)
  t868 = extract<55:48>(v8848)
  t869 = extract<47:40>(v8848)
  t870 = extract<39:32>(v8848)
  t871 = extract<31:24>(v8848)
  t872 = extract<23:16>(v8848)
  t873 = extract<15:8>(v8848)
  t874 = extract<63:56>(v9111)
  t875 = extract<55:48>(v9111)
  t876 = extract<47:40>(v9111)
  t877 = extract<39:32>(v9111)
  t878 = extract<31:24>(v9111)
  t879 = extract<23:16>(v9111)
  t880 = extract<15:8>(v9111)
  t881 = extract<63:56>(v9119)
  t882 = extract<55:48>(v9119)
  t883 = extract<47:40>(v9119)
  t884 = extract<39:32>(v9119)
  t885 = extract<31:24>(v9119)
  t886 = extract<23:16>(v9119)
  t887 = extract<15:8>(v9119)
  t888 = extract<63:56>(v9151)
  t889 = extract<55:48>(v9151)
  t890 = extract<47:40>(v9151)
  t891 = extract<39:32>(v9151)
  t892 = extract<31:24>(v9151)
  t893 = extract<23:16>(v9151)
  t894 = extract<15:8>(v9151)
  t895 = extract<63:56>(v9149)
  t896 = extract<55:48>(v9149)
  t897 = extract<47:40>(v9149)
  t898 = extract<39:32>(v9149)
  t899 = extract<31:24>(v9149)
  t900 = extract<23:16>(v9149)
  t901 = extract<15:8>(v9149)
  t902 = extract<7:0>(v9297)
  t903 = (0x2 * extract<7:0>(v9297))
  t904 = (0x3 * extract<7:0>(v9297))
  t905 = (0x4 * extract<7:0>(v9297))
  t906 = (0x5 * extract<7:0>(v9297))
  t907 = (0x6 * extract<7:0>(v9297))
  t908 = (0x7 * extract<7:0>(v9297))
  t909 = (0x8 * extract<7:0>(v9297))
  t910 = (0x9 * extract<7:0>(v9297))
  t911 = (0xa * extract<7:0>(v9297))
  t912 = (0xb * extract<7:0>(v9297))
  t913 = (0xc * extract<7:0>(v9297))
  t914 = (0xd * extract<7:0>(v9297))
  t915 = (0xe * extract<7:0>(v9297))
  t916 = (0xf * extract<7:0>(v9297))
  t917 = (0x10 * extract<7:0>(v9297))
  t918 = (0x11 * extract<7:0>(v9297))
  t919 = (0x12 * extract<7:0>(v9297))
  t920 = (0x13 * extract<7:0>(v9297))
  t921 = (0x14 * extract<7:0>(v9297))
  t922 = (0x15 * extract<7:0>(v9297))
  t923 = (0x16 * extract<7:0>(v9297))
  t924 = (0x17 * extract<7:0>(v9297))
  t925 = (0x18 * extract<7:0>(v9297))
  t926 = (0x19 * extract<7:0>(v9297))
  t927 = (0x1a * extract<7:0>(v9297))
  t928 = (0x1b * extract<7:0>(v9297))
  t929 = (0x1c * extract<7:0>(v9297))
  t930 = (0x1d * extract<7:0>(v9297))
  t931 = (0x1e * extract<7:0>(v9297))
  t932 = (0x1f * extract<7:0>(v9297))
  t933 = (0x20 * extract<7:0>(v9297))
  t934 = (0x21 * extract<7:0>(v9297))
  t935 = (0x22 * extract<7:0>(v9297))
  t936 = (0x23 * extract<7:0>(v9297))
  t937 = (0x24 * extract<7:0>(v9297))
  t938 = (0x25 * extract<7:0>(v9297))
  t939 = (0x26 * extract<7:0>(v9297))
  t940 = (0x27 * extract<7:0>(v9297))
  t941 = (0x28 * extract<7:0>(v9297))
  t942 = (0x29 * extract<7:0>(v9297))
  t943 = (0x2a * extract<7:0>(v9297))
  t944 = (0x2b * extract<7:0>(v9297))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b66300: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142377945: mov rbp, rsp
    rbp = v2770;

    // 0x14237794f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14237795b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142377963: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14237796b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1423779c0: mov rdi, rcx
    rdi = v2892;

    // 0x1423779c7: mov rax, rsi
    rax = v2805;

    // 0x1423779ca: mov r8, rsi
    r8 = v2805;

    // 0x1423779e2: mov rsi, rax
    rsi = v2928;

    // 0x1423779ef: mov rcx, rax
    rcx = v2950;

    // 0x1423779fa: mov r15, r9
    r15 = v2807;

    // 0x1423779fd: shr r15, 0x2a
    r15 = t1;

    // 0x142377a08: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142377a17: mov rdx, rdi
    rdx = v2900;

    // 0x142377a1a: imul rdx, rax
    rdx = t2;

    // 0x142377a1e: mov rax, rdx
    rax = v3004;

    // 0x142377a21: mov rdi, rdx
    rdi = v3004;

    // 0x142377a24: shr rax, 0x2a
    rax = t3;

    // 0x142377a36: mov rax, r8
    rax = v2915;

    // 0x142377a50: mov r8, rdx
    r8 = v3055;

    // 0x142377a53: add rax, rcx
    rax = v2955;

    // 0x142377a59: mov rcx, rax
    rcx = v3061;

    // 0x142377a67: mov rdx, rax
    rdx = v3061;

    // 0x142377a71: lea r14, [rax + r9]
    r14 = v2807;

    // 0x142377a78: add rax, rax
    rax = v3115;

    // 0x142377a7b: mov rsi, r14
    rsi = v3113;

    // 0x142377a7e: sub r14, rax
    r14 = v3113;

    // 0x142377a81: mov rax, r9
    rax = v2807;

    // 0x142377a84: shr rax, 0x29
    rax = t4;

    // 0x142377a9f: mov rcx, r9
    rcx = v2807;

    // 0x142377aa2: and rcx, r13
    rcx = t5;

    // 0x142377aa5: mov rbx, rcx
    rbx = v3178;

    // 0x142377aaf: and rsi, r13
    rsi = t6;

    // 0x142377ab2: mov rcx, rdi
    rcx = v3010;

    // 0x142377ab5: and rcx, r13
    rcx = t7;

    // 0x142377abc: mov r11, r14
    r11 = v3132;

    // 0x142377abf: and r11, r13
    r11 = t8;

    // 0x142377ac2: lea r10, [r14 + rdi]
    r10 = t9;

    // 0x142377aca: and r10, r13
    r10 = t10;

    // 0x142377ad3: seta r9b
    r9 = t11;

    // 0x142377ad7: add r8d, r15d
    r8 = t12;

    // 0x142377ada: sub r8d, edx
    r8 = t12;

    // 0x142377ae0: adc r8d, 0
    r8 = t13;

    // 0x142377ae4: mov r15, r11
    r15 = v3227;

    // 0x142377aea: sbb r8d, 0
    r8 = t14;

    // 0x142377aee: lea rax, [r14 + rdi]
    rax = t9;

    // 0x142377af2: add rax, 0x20
    rax = t15;

    // 0x142377af6: and rax, r13
    rax = t16;

    // 0x142377afd: mov rax, qword ptr [rbp - 0x10]
    rax = v3012;

    // 0x142377b01: lea eax, [r8 + rax]
    rax = t17;

    // 0x142377b05: lea esi, [rax + r9]
    rsi = t18;

    // 0x142377b09: adc eax, r9d
    rax = t19;

    // 0x142377b0c: shr eax, 0x15
    rax = t20;

    // 0x142377b0f: and eax, 1
    rax = t21;

    // 0x142377b12: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2989;

    // 0x142377b19: shr r11, 0x3f
    r11 = t22;

    // 0x142377b1d: lea rdx, [r14 + 0x20]
    rdx = t23;

    // 0x142377b21: and rdx, r13
    rdx = t24;

    // 0x142377b2e: mov edx, r8d
    rdx = t14;

    // 0x142377b31: adc edx, 0
    rdx = t25;

    // 0x142377b3b: mov ebx, edx
    rbx = t25;

    // 0x142377b3d: shr ebx, 0x15
    rbx = t26;

    // 0x142377b40: and ebx, 1
    rbx = t27;

    // 0x142377b43: mov r13d, r11d
    r13 = t28;

    // 0x142377b46: xor r13b, bl
    r13 = t29;

    // 0x142377b49: mov edi, ebx
    rdi = t27;

    // 0x142377b4b: xor dil, al
    rdi = t30;

    // 0x142377b4e: and dil, r13b
    rdi = t31;

    // 0x142377b51: xor dil, al
    rdi = t32;

    // 0x142377b54: shl rsi, 0x2a
    rsi = t33;

    // 0x142377b58: or rsi, r10
    rsi = t34;

    // 0x142377b65: mov rdx, rsi
    rdx = v3499;

    // 0x142377b68: xor rdx, r10
    rdx = t35;

    // 0x142377b6b: imul rdx, r10
    rdx = t36;

    // 0x142377b6f: mov rcx, rdx
    rcx = v3517;

    // 0x142377b72: shr rcx, 0x3c
    rcx = t37;

    // 0x142377b76: mov rax, rdx
    rax = v3517;

    // 0x142377b79: shr rax, 0x20
    rax = t38;

    // 0x142377b7d: shr rax, cl
    rax = t39;

    // 0x142377b80: xor rax, rdx
    rax = t40;

    // 0x142377b91: mov r12, rsi
    r12 = v3499;

    // 0x142377b94: xor r12, r9
    r12 = t41;

    // 0x142377b97: imul r12, r9
    r12 = t42;

    // 0x142377b9b: mov rcx, r12
    rcx = v3575;

    // 0x142377b9e: shr rcx, 0x3c
    rcx = t43;

    // 0x142377ba2: mov rdx, r12
    rdx = v3575;

    // 0x142377ba5: shr rdx, 0x20
    rdx = t44;

    // 0x142377ba9: shr rdx, cl
    rdx = t45;

    // 0x142377bac: imul rax, r10
    rax = t46;

    // 0x142377bb0: xor rdx, r12
    rdx = t47;

    // 0x142377bb3: imul rdx, r9
    rdx = t48;

    // 0x142377bb7: xor rax, rdx
    rax = t49;

    // 0x142377bc4: mov r10, rsi
    r10 = v3499;

    // 0x142377bc7: xor r10, r9
    r10 = t50;

    // 0x142377bca: imul r10, r9
    r10 = t51;

    // 0x142377bce: mov rcx, r10
    rcx = v3637;

    // 0x142377bd1: shr rcx, 0x3c
    rcx = t52;

    // 0x142377bd5: mov r12, r10
    r12 = v3637;

    // 0x142377bd8: shr r12, 0x20
    r12 = t53;

    // 0x142377bdc: shr r12, cl
    r12 = t54;

    // 0x142377be9: xor rcx, rax
    rcx = t55;

    // 0x142377bec: xor r12, r10
    r12 = t56;

    // 0x142377bef: imul r12, r9
    r12 = t57;

    // 0x142377bf3: xor r12, rdx
    r12 = t58;

    // 0x142377c00: xor rax, r12
    rax = t59;

    // 0x142377c03: or rax, rcx
    rax = t60;

    // 0x142377c10: xor rsi, r9
    rsi = t61;

    // 0x142377c13: imul rsi, r9
    rsi = t62;

    // 0x142377c17: mov rcx, rsi
    rcx = v3718;

    // 0x142377c1a: shr rcx, 0x3c
    rcx = t63;

    // 0x142377c1e: mov r10, rsi
    r10 = v3718;

    // 0x142377c21: shr r10, 0x20
    r10 = t64;

    // 0x142377c25: shr r10, cl
    r10 = t65;

    // 0x142377c28: xor r10, rsi
    r10 = t66;

    // 0x142377c2b: imul r10, r9
    r10 = t67;

    // 0x142377c2f: xor r10, rdx
    r10 = t68;

    // 0x142377c3c: xor rcx, r10
    rcx = t69;

    // 0x142377c3f: or rcx, rax
    rcx = t70;

    // 0x142377c42: not dil
    rdi = t71;

    // 0x142377c45: setne al
    rax = t72;

    // 0x142377c48: and al, dil
    rax = t73;

    // 0x142377c4b: xor bl, al
    rbx = t74;

    // 0x142377c4d: and bl, r13b
    rbx = t75;

    // 0x142377c50: xor bl, al
    rbx = t76;

    // 0x142377c52: movzx r12d, bl
    r12 = t77;

    // 0x142377c5a: imul r12, qword ptr [rbp - 0x18]
    r12 = t78;

    // 0x142377c5f: mov rcx, qword ptr [rbp - 8]
    rcx = v2892;

    // 0x142377c63: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x142377c67: imul rcx, qword ptr [rax + 0x150]
    rcx = t79;

    // 0x142377c6f: add r14, rcx
    r14 = t80;

    // 0x142377c7c: and r14, r9
    r14 = t81;

    // 0x142377c7f: shr rcx, 0x2a
    rcx = t82;

    // 0x142377c86: adc ecx, r8d
    rcx = t83;

    // 0x142377c89: shl rcx, 0x2a
    rcx = t84;

    // 0x142377c8d: or rcx, r14
    rcx = t85;

    // 0x142377c9a: mov rsi, rcx
    rsi = v3888;

    // 0x142377c9d: mov r15, rcx
    r15 = v3888;

    // 0x142377ca0: xor rsi, rdx
    rsi = t86;

    // 0x142377ca3: imul rsi, rdx
    rsi = t87;

    // 0x142377ca7: mov rcx, rsi
    rcx = v3908;

    // 0x142377caa: shr rcx, 0x3c
    rcx = t88;

    // 0x142377cae: mov rax, rsi
    rax = v3908;

    // 0x142377cb1: shr rax, 0x20
    rax = t89;

    // 0x142377cb5: shr rax, cl
    rax = t90;

    // 0x142377cc2: mov r8, r15
    r8 = v3899;

    // 0x142377cc5: xor r8, rdi
    r8 = t91;

    // 0x142377cc8: imul r8, rdi
    r8 = t92;

    // 0x142377ccc: mov rcx, r8
    rcx = v3948;

    // 0x142377ccf: shr rcx, 0x3c
    rcx = t93;

    // 0x142377cd3: mov r10, r8
    r10 = v3948;

    // 0x142377cd6: shr r10, 0x20
    r10 = t94;

    // 0x142377cda: shr r10, cl
    r10 = t95;

    // 0x142377cdd: xor rax, rsi
    rax = t96;

    // 0x142377ce0: imul rax, rdx
    rax = t97;

    // 0x142377ce4: xor r10, r8
    r10 = t98;

    // 0x142377ce7: imul r10, rdi
    r10 = t99;

    // 0x142377ceb: xor rax, r10
    rax = t100;

    // 0x142377cf8: xor rcx, rax
    rcx = t101;

    // 0x142377cfb: mov rdi, rcx
    rdi = v4008;

    // 0x142377d0f: mov rdx, r15
    rdx = v3899;

    // 0x142377d12: xor rdx, rax
    rdx = t102;

    // 0x142377d15: imul rdx, rax
    rdx = t103;

    // 0x142377d19: mov rcx, rdx
    rcx = v4039;

    // 0x142377d1c: shr rcx, 0x3c
    rcx = t104;

    // 0x142377d20: mov rsi, rdx
    rsi = v4039;

    // 0x142377d23: shr rsi, 0x20
    rsi = t105;

    // 0x142377d27: shr rsi, cl
    rsi = t106;

    // 0x142377d2a: xor rsi, rdx
    rsi = t107;

    // 0x142377d2d: imul rsi, rax
    rsi = t108;

    // 0x142377d31: xor rsi, r10
    rsi = t109;

    // 0x142377d42: xor rcx, rsi
    rcx = t110;

    // 0x142377d4b: or rcx, rdi
    rcx = t111;

    // 0x142377d4e: sete al
    rax = t112;

    // 0x142377d5b: mov rsi, r15
    rsi = v3899;

    // 0x142377d5e: xor rsi, rdx
    rsi = t113;

    // 0x142377d61: imul rsi, rdx
    rsi = t114;

    // 0x142377d65: mov rcx, rsi
    rcx = v4144;

    // 0x142377d68: shr rcx, 0x3c
    rcx = t115;

    // 0x142377d6c: mov rdi, rsi
    rdi = v4144;

    // 0x142377d6f: shr rdi, 0x20
    rdi = t116;

    // 0x142377d73: shr rdi, cl
    rdi = t117;

    // 0x142377d76: xor rdi, rsi
    rdi = t118;

    // 0x142377d79: imul rdi, rdx
    rdi = t119;

    // 0x142377d7d: xor rdi, r10
    rdi = t120;

    // 0x142377d8a: xor rcx, rdi
    rcx = t121;

    // 0x142377d9a: sete r13b
    r13 = t122;

    // 0x142377d9e: and r13d, eax
    r13 = t123;

    // 0x142377db2: mov rsi, r15
    rsi = v3899;

    // 0x142377db5: xor rsi, rax
    rsi = t124;

    // 0x142377db8: imul rsi, rax
    rsi = t125;

    // 0x142377dbc: mov rcx, rsi
    rcx = v4245;

    // 0x142377dbf: shr rcx, 0x3c
    rcx = t126;

    // 0x142377dc3: mov rdx, rsi
    rdx = v4245;

    // 0x142377dc6: shr rdx, 0x20
    rdx = t127;

    // 0x142377dca: shr rdx, cl
    rdx = t128;

    // 0x142377dd7: mov r8, r15
    r8 = v3899;

    // 0x142377dda: xor r8, rdi
    r8 = t129;

    // 0x142377ddd: imul r8, rdi
    r8 = t130;

    // 0x142377de1: mov rcx, r8
    rcx = v4285;

    // 0x142377de4: shr rcx, 0x3c
    rcx = t131;

    // 0x142377de8: mov r10, r8
    r10 = v4285;

    // 0x142377deb: shr r10, 0x20
    r10 = t132;

    // 0x142377def: shr r10, cl
    r10 = t133;

    // 0x142377df2: xor rdx, rsi
    rdx = t134;

    // 0x142377df5: imul rdx, rax
    rdx = t135;

    // 0x142377df9: xor r10, r8
    r10 = t136;

    // 0x142377dfc: imul r10, rdi
    r10 = t137;

    // 0x142377e00: xor r10, rdx
    r10 = t138;

    // 0x142377e14: xor rax, r10
    rax = t139;

    // 0x142377e28: add rdx, rax
    rdx = t140;

    // 0x142377e2b: mov r8, rdx
    r8 = v4376;

    // 0x142377e2e: shr r8, 0x2a
    r8 = t141;

    // 0x142377e32: mov rax, qword ptr [rbp - 0x28]
    rax = v3010;

    // 0x142377e36: add rax, rdx
    rax = t142;

    // 0x142377e39: and rax, r9
    rax = t143;

    // 0x142377e40: mov rsi, rax
    rsi = v4403;

    // 0x142377e43: adc r8d, dword ptr [rbp - 0x10]
    r8 = t144;

    // 0x142377e47: mov ecx, r8d
    rcx = t144;

    // 0x142377e4a: shr ecx, 0x15
    rcx = t145;

    // 0x142377e4d: and ecx, 1
    rcx = t146;

    // 0x142377e50: shr rdx, 0x3f
    rdx = t147;

    // 0x142377e54: mov rbx, r11
    rbx = v3384;

    // 0x142377e57: xor bl, dl
    rbx = t148;

    // 0x142377e59: mov eax, edx
    rax = t149;

    // 0x142377e5b: xor al, cl
    rax = t150;

    // 0x142377e5d: and al, bl
    rax = t151;

    // 0x142377e5f: xor al, cl
    rax = t152;

    // 0x142377e61: shl r8, 0x2a
    r8 = t153;

    // 0x142377e65: or r8, rsi
    r8 = t154;

    // 0x142377e72: mov rdi, r8
    rdi = v4494;

    // 0x142377e75: xor rdi, rsi
    rdi = t155;

    // 0x142377e78: imul rdi, rsi
    rdi = t156;

    // 0x142377e7c: mov rcx, rdi
    rcx = v4512;

    // 0x142377e7f: shr rcx, 0x3c
    rcx = t157;

    // 0x142377e83: mov r9, rdi
    r9 = v4512;

    // 0x142377e86: shr r9, 0x20
    r9 = t158;

    // 0x142377e8a: shr r9, cl
    r9 = t159;

    // 0x142377e97: mov r11, r8
    r11 = v4494;

    // 0x142377e9a: xor r11, r10
    r11 = t160;

    // 0x142377e9d: imul r11, r10
    r11 = t161;

    // 0x142377ea1: mov rcx, r11
    rcx = v4552;

    // 0x142377ea4: shr rcx, 0x3c
    rcx = t162;

    // 0x142377ea8: mov r14, r11
    r14 = v4552;

    // 0x142377eab: shr r14, 0x20
    r14 = t163;

    // 0x142377eaf: shr r14, cl
    r14 = t164;

    // 0x142377eb2: xor r9, rdi
    r9 = t165;

    // 0x142377eb5: imul r9, rsi
    r9 = t166;

    // 0x142377eb9: xor r14, r11
    r14 = t167;

    // 0x142377ebc: imul r14, r10
    r14 = t168;

    // 0x142377ec0: xor r14, r9
    r14 = t169;

    // 0x142377ecd: xor rsi, r14
    rsi = t170;

    // 0x142377eda: mov r10, r8
    r10 = v4494;

    // 0x142377edd: xor r10, rdi
    r10 = t171;

    // 0x142377ee0: imul r10, rdi
    r10 = t172;

    // 0x142377ee4: mov rcx, r10
    rcx = v4630;

    // 0x142377ee7: shr rcx, 0x3c
    rcx = t173;

    // 0x142377eeb: mov r11, r10
    r11 = v4630;

    // 0x142377eee: shr r11, 0x20
    r11 = t174;

    // 0x142377ef2: shr r11, cl
    r11 = t175;

    // 0x142377ef5: xor r11, r10
    r11 = t176;

    // 0x142377ef8: imul r11, rdi
    r11 = t177;

    // 0x142377efc: xor r11, r9
    r11 = t178;

    // 0x142377f09: xor rdi, r11
    rdi = t179;

    // 0x142377f0c: or rdi, rsi
    rdi = t180;

    // 0x142377f19: xor r8, rsi
    r8 = t181;

    // 0x142377f1c: imul r8, rsi
    r8 = t182;

    // 0x142377f20: mov rcx, r8
    rcx = v4702;

    // 0x142377f23: shr rcx, 0x3c
    rcx = t183;

    // 0x142377f27: mov r10, r8
    r10 = v4702;

    // 0x142377f2a: shr r10, 0x20
    r10 = t184;

    // 0x142377f2e: shr r10, cl
    r10 = t185;

    // 0x142377f31: xor r10, r8
    r10 = t186;

    // 0x142377f34: imul r10, rsi
    r10 = t187;

    // 0x142377f38: xor r10, r9
    r10 = t188;

    // 0x142377f45: xor rcx, r10
    rcx = t189;

    // 0x142377f48: or rcx, rdi
    rcx = t190;

    // 0x142377f4b: not al
    rax = t191;

    // 0x142377f4d: setne cl
    rcx = t192;

    // 0x142377f50: and cl, al
    rcx = t193;

    // 0x142377f52: xor dl, cl
    rdx = t194;

    // 0x142377f54: and dl, bl
    rdx = t195;

    // 0x142377f56: xor dl, cl
    rdx = t196;

    // 0x142377f58: movzx ecx, dl
    rcx = t197;

    // 0x142377f5f: mov rax, qword ptr [rbp - 0x18]
    rax = v2862;

    // 0x142377f63: imul rax, rcx
    rax = t198;

    // 0x142377f67: sub rax, r12
    rax = t199;

    // 0x142377f6a: imul rax, r13
    rax = t200;

    // 0x142377f75: lea rdx, [r12 + rcx]
    rdx = t201;

    // 0x142377f79: add rdx, rax
    rdx = t202;

    // 0x142377f80: mov rdx, rax
    rdx = v4826;

    // 0x142377f8f: mov r10, qword ptr [rbp - 0x40]
    r10 = v2809;

    // 0x142377fa5: mov rsi, rax
    rsi = v4887;

    // 0x142377fa8: mov r8, rax
    r8 = v4887;

    // 0x142377fae: mov rax, rcx
    rax = v4830;

    // 0x142377fb1: sub rsi, r12
    rsi = t203;

    // 0x142377fb4: sub rsi, rdx
    rsi = t204;

    // 0x142377fc4: mov rdx, rax
    rdx = v4901;

    // 0x142377fc7: mov rbx, rax
    rbx = v4901;

    // 0x142377fca: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x142377fe8: mov r11, r8
    r11 = v4891;

    // 0x142377ffb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2805;

    // 0x14237800b: mov r9, rax
    r9 = v5003;

    // 0x142378012: add rcx, rdi
    rcx = v4991;

    // 0x142378026: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x14237802a: mov r10, qword ptr [rax + 0xc0]
    r10 = v2390;

    // 0x14237803b: mov rdi, rbx
    rdi = v5070;

    // 0x142378065: add rax, r8
    rax = v5116;

    // 0x142378068: mov r9, rax
    r9 = v5128;

    // 0x142378075: mov r13, rdx
    r13 = v4999;

    // 0x142378078: xor r13, r14
    r13 = v5138;

    // 0x14237807f: mov rcx, r13
    rcx = v5149;

    // 0x142378086: mov r8, r13
    r8 = v5149;

    // 0x14237809a: mov r12, rdx
    r12 = v4999;

    // 0x14237809d: mov rdi, rdx
    rdi = v4999;

    // 0x1423780a0: xor r12, rax
    r12 = v5178;

    // 0x1423780a7: mov rcx, r12
    rcx = v5191;

    // 0x1423780ae: mov r11, r12
    r11 = v5191;

    // 0x1423780d6: mov rdx, rax
    rdx = v5251;

    // 0x1423780ea: mov r12, rdi
    r12 = v5182;

    // 0x1423780ed: mov r8, rdi
    r8 = v5182;

    // 0x1423780f0: xor r8, rax
    r8 = v5271;

    // 0x1423780f7: mov rcx, r8
    rcx = v5284;

    // 0x1423780fe: mov r14, r8
    r14 = v5284;

    // 0x142378126: mov rax, qword ptr [rbp - 0x20]
    rax = v4874;

    // 0x14237812a: imul rsi, rax
    rsi = v4911;

    // 0x14237812e: mov rdi, qword ptr [rbp - 8]
    rdi = v5027;

    // 0x142378132: imul rdi, rax
    rdi = v5357;

    // 0x14237813a: imul r9, rax
    r9 = v5136;

    // 0x142378156: mov rax, r12
    rax = v5273;

    // 0x142378159: xor rax, rdi
    rax = v5405;

    // 0x142378160: mov rcx, rax
    rcx = v5416;

    // 0x142378167: mov r12, rax
    r12 = v5416;

    // 0x142378171: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x142378175: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x14237817f: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x142378187: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x14237819d: mov rdx, qword ptr [r14 + 0x50]
    rdx = v2054;

    // 0x1423781a8: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x1423781b6: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x1423781bd: mov r13, qword ptr [r14 + 0x158]
    r13 = v2059;

    // 0x1423781c8: mov r13, qword ptr [r14 + 0x170]
    r13 = v2049;

    // 0x1423781d6: mov r9, qword ptr [rbp - 0x18]
    r9 = v4834;

    // 0x142378207: mov rsi, rax
    rsi = v5608;

    // 0x142378214: add rax, rdx
    rax = t205;

    // 0x142378217: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3815;

    // 0x14237821b: imul rax, rdi
    rax = t206;

    // 0x142378229: mov r14, qword ptr [rbp - 0x40]
    r14 = v2809;

    // 0x142378230: sub rcx, rax
    rcx = t207;

    // 0x14237823d: add rdx, rcx
    rdx = t208;

    // 0x142378244: mov r8, rsi
    r8 = v5615;

    // 0x14237824b: add rdx, rax
    rdx = v5629;

    // 0x142378282: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5003;

    // 0x14237828a: add rsi, rcx
    rsi = v5735;

    // 0x14237829e: mov r9, qword ptr [rbp - 0x50]
    r9 = v2833;

    // 0x1423782bf: mov r10, qword ptr [rbp - 0x10]
    r10 = v4934;

    // 0x1423782da: add rcx, rsi
    rcx = v5826;

    // 0x1423782dd: mov rsi, rdi
    rsi = v5627;

    // 0x1423782e0: mov r9, rdi
    r9 = v5627;

    // 0x1423782e3: imul rsi, rax
    rsi = t209;

    // 0x1423782ee: add rdx, rsi
    rdx = t210;

    // 0x1423782f1: mov r12, qword ptr [rbp - 0x78]
    r12 = v4799;

    // 0x1423782f5: imul rax, r12
    rax = t211;

    // 0x1423782f9: sub rax, rsi
    rax = t212;

    // 0x1423782fc: sub rcx, rsi
    rcx = t213;

    // 0x1423782ff: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4216;

    // 0x142378306: imul rax, rbx
    rax = t214;

    // 0x14237830a: add rdx, rax
    rdx = t215;

    // 0x142378314: sub rcx, rax
    rcx = t216;

    // 0x142378321: add rax, rcx
    rax = t217;

    // 0x142378366: imul rax, qword ptr [rbp - 0x20]
    rax = v5968;

    // 0x142378375: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2805;

    // 0x14237837c: xor rdi, rsi
    rdi = v5998;

    // 0x142378383: mov rcx, rdi
    rcx = v6009;

    // 0x14237838a: mov r10, rdi
    r10 = v6009;

    // 0x1423783b9: xor r15, rax
    r15 = t218;

    // 0x1423783bc: imul r15, rax
    r15 = t219;

    // 0x1423783c0: mov rcx, r15
    rcx = v6095;

    // 0x1423783c3: shr rcx, 0x3c
    rcx = t220;

    // 0x1423783c7: mov rdx, r15
    rdx = v6095;

    // 0x1423783ca: shr rdx, 0x20
    rdx = t221;

    // 0x1423783ce: shr rdx, cl
    rdx = t222;

    // 0x1423783d1: xor rdx, r15
    rdx = t223;

    // 0x1423783d4: imul rdx, rax
    rdx = t224;

    // 0x1423783d8: xor rdx, qword ptr [rbp - 0x48]
    rdx = t225;

    // 0x1423783f4: imul rdi, r9
    rdi = t226;

    // 0x142378405: add r9, rdi
    r9 = t227;

    // 0x14237840c: sub rdi, r9
    rdi = v6157;

    // 0x14237840f: lea rax, [rdi + rdx]
    rax = t228;

    // 0x14237841d: lea r13, [rax + rcx]
    r13 = t229;

    // 0x142378421: mov r8, rbx
    r8 = v5886;

    // 0x142378424: imul r13, rbx
    r13 = t230;

    // 0x142378428: sub rax, r13
    rax = t231;

    // 0x142378435: add r11, rax
    r11 = t232;

    // 0x14237843f: mov rcx, qword ptr [rbp - 8]
    rcx = v5359;

    // 0x142378447: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5374;

    // 0x142378459: mov r10, rbx
    r10 = v6229;

    // 0x14237845c: xor r10, rsi
    r10 = v6231;

    // 0x142378463: mov rcx, r10
    rcx = v6242;

    // 0x14237846a: mov rdx, r10
    rdx = v6242;

    // 0x142378474: mov eax, r8d
    rax = t123;

    // 0x142378477: and eax, r12d
    rax = t233;

    // 0x14237847a: mov r12, rax
    r12 = v6274;

    // 0x142378488: mov r8, rbx
    r8 = v6229;

    // 0x14237848b: mov rsi, rbx
    rsi = v6229;

    // 0x142378498: xor rsi, r10
    rsi = v6309;

    // 0x14237849f: mov rcx, rsi
    rcx = v6318;

    // 0x1423784a6: mov rbx, rsi
    rbx = v6318;

    // 0x1423784c7: mov rsi, r8
    rsi = v6305;

    // 0x1423784d4: xor rsi, rbx
    rsi = v6376;

    // 0x1423784db: mov rcx, rsi
    rcx = v6385;

    // 0x1423784e2: mov r15, rsi
    r15 = v6385;

    // 0x14237850d: sub rax, qword ptr [rbp - 0xa8]
    rax = t234;

    // 0x14237851b: add r14, rax
    r14 = v6443;

    // 0x142378522: mov rax, qword ptr [rbp - 0x28]
    rax = v5749;

    // 0x142378526: mov r14, qword ptr [rbp - 0x20]
    r14 = v4874;

    // 0x14237852a: imul rax, r14
    rax = v6481;

    // 0x142378532: mov rax, qword ptr [rbp - 0x10]
    rax = v5921;

    // 0x142378536: imul rax, r14
    rax = v6500;

    // 0x14237854f: imul r15, qword ptr [rbp - 0x60]
    r15 = t235;

    // 0x142378554: imul r11, r12
    r11 = t236;

    // 0x142378558: mov rax, qword ptr [rbp - 0x40]
    rax = v2809;

    // 0x142378563: sub rdi, r13
    rdi = t237;

    // 0x142378566: sub rdi, r11
    rdi = t238;

    // 0x142378573: add rsi, rdi
    rsi = t239;

    // 0x142378576: imul rsi, rax
    rsi = v6567;

    // 0x142378581: mov rax, r8
    rax = v6305;

    // 0x142378595: xor rax, r12
    rax = v6601;

    // 0x14237859c: mov rcx, rax
    rcx = v6610;

    // 0x1423785a3: mov rbx, rax
    rbx = v6610;

    // 0x1423785cc: mov r12, rcx
    r12 = v6681;

    // 0x1423785cf: mov rax, r8
    rax = v6305;

    // 0x1423785dc: xor rax, r8
    rax = v6687;

    // 0x1423785e3: mov rcx, rax
    rcx = v6696;

    // 0x1423785ea: mov rbx, rax
    rbx = v6696;

    // 0x142378609: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5003;

    // 0x142378610: sub rdi, rsi
    rdi = t240;

    // 0x142378620: add rax, rdi
    rax = t241;

    // 0x142378627: sub rdi, rax
    rdi = v6772;

    // 0x142378634: add rcx, rdi
    rcx = t242;

    // 0x142378637: add r15, qword ptr [rbp - 0xb0]
    r15 = t243;

    // 0x14237863e: add r15, r9
    r15 = v6820;

    // 0x142378641: add r15, r13
    r15 = t244;

    // 0x142378644: add r15, r11
    r15 = t245;

    // 0x142378647: add r15, rsi
    r15 = t246;

    // 0x14237864a: add r15, rax
    r15 = v6852;

    // 0x142378662: add r15, rax
    r15 = t247;

    // 0x142378665: add r15, rcx
    r15 = v6887;

    // 0x14237866c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3422;

    // 0x142378673: shl rax, 0x2a
    rax = t248;

    // 0x142378677: add rax, qword ptr [rbp - 0x88]
    rax = t249;

    // 0x142378688: mov r10, rax
    r10 = v6923;

    // 0x14237868b: mov rcx, rax
    rcx = v6923;

    // 0x14237868e: imul r10, rsi
    r10 = t250;

    // 0x142378692: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5499;

    // 0x142378699: lea r8, [r10 + r14]
    r8 = t251;

    // 0x14237869d: mov r11, qword ptr [rbp - 0x60]
    r11 = v3815;

    // 0x1423786a1: mov rax, r11
    rax = v6945;

    // 0x1423786a4: imul rax, r8
    rax = t252;

    // 0x1423786ab: imul rsi, rcx
    rsi = t253;

    // 0x1423786af: mov rdi, rcx
    rdi = v6935;

    // 0x1423786b9: sub rsi, rax
    rsi = t254;

    // 0x1423786c1: add rsi, rax
    rsi = v6949;

    // 0x1423786ce: mov rax, qword ptr [rbp - 0x138]
    rax = v4356;

    // 0x1423786d5: imul rax, rdx
    rax = t255;

    // 0x1423786e3: add r9, rax
    r9 = t256;

    // 0x1423786e6: imul rdi, rdx
    rdi = t257;

    // 0x1423786ea: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2809;

    // 0x1423786f6: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6305;

    // 0x1423786fd: mov rax, r13
    rax = v7038;

    // 0x142378703: sub rax, rsi
    rax = t258;

    // 0x142378706: add rax, r10
    rax = t259;

    // 0x142378709: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5460;

    // 0x14237870d: imul rdx, rcx
    rdx = t260;

    // 0x142378711: sub rdx, rsi
    rdx = t261;

    // 0x142378714: add rdx, r10
    rdx = t262;

    // 0x142378717: sub rcx, rsi
    rcx = t263;

    // 0x14237871a: add rcx, r10
    rcx = t264;

    // 0x14237871d: sub r10, rsi
    r10 = t265;

    // 0x142378720: add r9, r10
    r9 = t266;

    // 0x142378723: add rdi, rsi
    rdi = t267;

    // 0x142378726: sub r8, rsi
    r8 = t268;

    // 0x142378729: mov r10, qword ptr [rbp - 0x90]
    r10 = v4216;

    // 0x142378730: imul r9, r10
    r9 = t269;

    // 0x142378734: add rdi, r9
    rdi = t270;

    // 0x142378737: sub r8, r9
    r8 = t271;

    // 0x14237873a: sub rax, r9
    rax = t272;

    // 0x14237873d: sub rdx, r9
    rdx = t273;

    // 0x142378740: sub rcx, r9
    rcx = t274;

    // 0x142378743: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6274;

    // 0x142378747: imul r8, rsi
    r8 = t275;

    // 0x14237874b: add rdi, r8
    rdi = t276;

    // 0x14237874e: sub rax, r8
    rax = t277;

    // 0x142378751: sub rdx, r8
    rdx = t278;

    // 0x142378754: sub rcx, r8
    rcx = t279;

    // 0x142378757: mov r8, qword ptr [rbp - 0x48]
    r8 = v6531;

    // 0x14237875b: imul rax, r8
    rax = v7195;

    // 0x14237875f: add rdi, rax
    rdi = t280;

    // 0x142378762: sub rdx, rax
    rdx = t281;

    // 0x142378765: sub rcx, rax
    rcx = t282;

    // 0x14237876c: add rdi, rdx
    rdi = v7225;

    // 0x14237876f: sub rcx, rdx
    rcx = v7241;

    // 0x142378772: mov r9, qword ptr [rbp - 0x20]
    r9 = v6868;

    // 0x14237877a: add rcx, rdi
    rcx = v7253;

    // 0x14237878e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5473;

    // 0x142378795: sub rcx, rdi
    rcx = t283;

    // 0x1423787a2: add rax, rcx
    rax = t284;

    // 0x1423787a5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5586;

    // 0x1423787c3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4193;

    // 0x1423787ca: or rcx, qword ptr [rbp - 0x160]
    rcx = t285;

    // 0x1423787d1: or rcx, qword ptr [rbp - 0x80]
    rcx = t286;

    // 0x1423787d5: setne cl
    rcx = t287;

    // 0x1423787d8: and dl, cl
    rdx = t288;

    // 0x1423787da: movzx ecx, dl
    rcx = t289;

    // 0x1423787dd: and ecx, r11d
    rcx = t290;

    // 0x1423787e0: or ecx, esi
    rcx = t291;

    // 0x1423787e2: mov r11, rsi
    r11 = v7181;

    // 0x1423787e5: imul rax, rcx
    rax = t292;

    // 0x1423787e9: mov r15, rcx
    r15 = v7397;

    // 0x1423787f3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5527;

    // 0x1423787f7: mov rdx, rdi
    rdx = v7303;

    // 0x1423787fa: sub rcx, rdi
    rcx = t293;

    // 0x1423787fd: sub rcx, rax
    rcx = t294;

    // 0x142378800: imul rcx, r8
    rcx = v7435;

    // 0x142378804: add rcx, rax
    rcx = t295;

    // 0x142378807: add rdx, rcx
    rdx = t296;

    // 0x14237880a: mov rax, r12
    rax = v6727;

    // 0x142378814: or rax, r9
    rax = v7269;

    // 0x14237881b: neg rcx
    rcx = t297;

    // 0x142378822: add rcx, rdx
    rcx = v7455;

    // 0x142378829: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5679;

    // 0x142378830: mov rax, rcx
    rax = v7525;

    // 0x142378833: neg rax
    rax = t298;

    // 0x142378836: imul rax, r10
    rax = t299;

    // 0x142378844: mov rdi, r14
    rdi = v6941;

    // 0x142378847: imul rdx, r14
    rdx = t300;

    // 0x14237884b: sub rdi, rcx
    rdi = t301;

    // 0x14237884e: sub rdi, rax
    rdi = t302;

    // 0x14237885b: add rdi, rsi
    rdi = t303;

    // 0x14237885e: add rdx, qword ptr [rbp - 0xe8]
    rdx = t304;

    // 0x142378865: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6462;

    // 0x142378869: sub rsi, rax
    rsi = t305;

    // 0x14237886c: sub rdx, rax
    rdx = t306;

    // 0x14237886f: add rax, rcx
    rax = t307;

    // 0x142378872: mov rcx, r11
    rcx = v7404;

    // 0x142378875: imul rcx, rdi
    rcx = t308;

    // 0x142378879: sub rsi, rcx
    rsi = t309;

    // 0x14237887c: sub rdx, rcx
    rdx = t310;

    // 0x14237887f: sub rdi, rcx
    rdi = t311;

    // 0x142378882: add rax, rcx
    rax = t312;

    // 0x142378885: mov rcx, rsi
    rcx = v7615;

    // 0x142378888: imul rcx, r8
    rcx = v7647;

    // 0x14237888c: sub rdx, rcx
    rdx = t313;

    // 0x14237888f: sub rdi, rcx
    rdi = t314;

    // 0x142378892: add rax, rcx
    rax = t315;

    // 0x142378899: sub rdi, rdx
    rdi = v7661;

    // 0x14237889c: add rax, rdx
    rax = v7669;

    // 0x1423788a9: add rdx, rax
    rdx = t316;

    // 0x1423788b0: add rdx, rdi
    rdx = v7699;

    // 0x1423788b3: mov rcx, r13
    rcx = v7038;

    // 0x1423788b6: mov r9, r13
    r9 = v7038;

    // 0x1423788dd: or rdi, rax
    rdi = v7759;

    // 0x1423788e0: mov rax, r13
    rax = v7038;

    // 0x1423788ea: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5486;

    // 0x1423788f1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v5512;

    // 0x1423788f8: sub rsi, rbx
    rsi = t317;

    // 0x1423788fb: imul rsi, r15
    rsi = t318;

    // 0x142378920: mov r14, qword ptr [rbp - 0x28]
    r14 = v6485;

    // 0x14237892b: mov r14, qword ptr [rbp - 0x120]
    r14 = v5892;

    // 0x142378932: mov r12, qword ptr [rbp - 0x10]
    r12 = v6502;

    // 0x142378936: mov r15, qword ptr [rbp - 0x108]
    r15 = v6038;

    // 0x14237894e: mov r14, qword ptr [rbp - 0x40]
    r14 = v2809;

    // 0x14237897b: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x14237897f: mov rcx, qword ptr [rbp - 8]
    rcx = v6895;

    // 0x142378987: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7275;

    // 0x14237898f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7506;

    // 0x1423789b1: sub rcx, rbx
    rcx = t319;

    // 0x1423789b4: add rcx, rax
    rcx = v8047;

    // 0x1423789b7: sub rcx, rsi
    rcx = t320;

    // 0x1423789ba: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6531;

    // 0x1423789be: imul rcx, rdi
    rcx = v8063;

    // 0x1423789c2: add rcx, rsi
    rcx = t321;

    // 0x1423789c5: add rbx, rcx
    rbx = t322;

    // 0x1423789c8: neg rcx
    rcx = t323;

    // 0x1423789cb: mov r12, qword ptr [rbp - 0x80]
    r12 = v7476;

    // 0x1423789d3: add rcx, rbx
    rcx = v8085;

    // 0x1423789e7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6935;

    // 0x1423789ee: mov rax, rsi
    rax = v8128;

    // 0x1423789f1: imul rax, r15
    rax = t324;

    // 0x1423789f5: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3815;

    // 0x1423789f9: mov rcx, rbx
    rcx = v8136;

    // 0x1423789fc: or rcx, qword ptr [rbp - 0x18]
    rcx = v8138;

    // 0x142378a00: imul rcx, rsi
    rcx = t325;

    // 0x142378a12: imul r9, rcx
    r9 = t326;

    // 0x142378a16: add r9, rax
    r9 = t327;

    // 0x142378a19: imul rsi, rdx
    rsi = t328;

    // 0x142378a21: imul r14, rcx
    r14 = t329;

    // 0x142378a25: add r14, rsi
    r14 = t330;

    // 0x142378a32: xor rax, qword ptr [rbp - 0x168]
    rax = t331;

    // 0x142378a45: add rdx, rax
    rdx = t332;

    // 0x142378a48: adc rcx, -1
    rcx = t333;

    // 0x142378a4c: movzx r8d, cx
    r8 = t334;

    // 0x142378a5a: and rax, rdx
    rax = t335;

    // 0x142378a5d: mov rcx, qword ptr [rbp - 0x198]
    rcx = v2928;

    // 0x142378a6d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2805;

    // 0x142378a78: add r8, rcx
    r8 = v8234;

    // 0x142378a82: mov rcx, r8
    rcx = v8251;

    // 0x142378a8d: add r8, rax
    r8 = v8259;

    // 0x142378a92: mov rax, qword ptr [rbp - 0x170]
    rax = v2807;

    // 0x142378a99: lea rcx, [r8 + rax]
    rcx = v8296;

    // 0x142378aa0: add rax, rax
    rax = v8300;

    // 0x142378aa3: mov r10, rcx
    r10 = v8298;

    // 0x142378aa6: sub rcx, rax
    rcx = v8298;

    // 0x142378aac: mov rax, r8
    rax = v8280;

    // 0x142378aca: and r10, rdx
    r10 = t336;

    // 0x142378ad4: adc eax, dword ptr [rbp - 0x180]
    rax = t337;

    // 0x142378ada: and rcx, rdx
    rcx = t338;

    // 0x142378ae0: sbb eax, r8d
    rax = t337;

    // 0x142378ae3: shl rax, 0x2a
    rax = t339;

    // 0x142378ae7: or rax, rcx
    rax = t340;

    // 0x142378aea: mov rcx, rax
    rcx = v8418;

    // 0x142378aed: imul rcx, r15
    rcx = t341;

    // 0x142378af1: mov r8, rsi
    r8 = v8245;

    // 0x142378af4: lea rdx, [r14 + rsi]
    rdx = v8177;

    // 0x142378afc: add rcx, r14
    rcx = t342;

    // 0x142378aff: add rax, r14
    rax = t343;

    // 0x142378b02: add r8, r14
    r8 = v8177;

    // 0x142378b05: mov r15, qword ptr [rbp - 0x90]
    r15 = v4216;

    // 0x142378b0c: imul rcx, r15
    rcx = t344;

    // 0x142378b10: add r9, rcx
    r9 = t345;

    // 0x142378b13: sub rax, rcx
    rax = t346;

    // 0x142378b16: sub rdx, rcx
    rdx = t347;

    // 0x142378b19: sub r8, rcx
    r8 = t348;

    // 0x142378b1c: mov r14, qword ptr [rbp - 0x50]
    r14 = v6274;

    // 0x142378b20: imul rax, r14
    rax = t349;

    // 0x142378b24: add r9, rax
    r9 = t350;

    // 0x142378b27: sub rdx, rax
    rdx = t351;

    // 0x142378b2a: sub r8, rax
    r8 = t352;

    // 0x142378b2d: mov rax, rdx
    rax = v8515;

    // 0x142378b30: imul rax, rdi
    rax = v8531;

    // 0x142378b34: add r9, rax
    r9 = t353;

    // 0x142378b37: sub r8, rax
    r8 = t354;

    // 0x142378b3a: sub rdx, rax
    rdx = t355;

    // 0x142378b3d: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6727;

    // 0x142378b48: add r9, r8
    r9 = v8537;

    // 0x142378b4b: sub rdx, r8
    rdx = v8553;

    // 0x142378b4e: mov r8, qword ptr [rbp - 0x20]
    r8 = v6868;

    // 0x142378b56: add rdx, r9
    rdx = v8567;

    // 0x142378b60: mov rax, qword ptr [rbp - 0xc0]
    rax = v2989;

    // 0x142378b67: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5540;

    // 0x142378b6e: sub rax, rcx
    rax = t356;

    // 0x142378b71: imul rax, qword ptr [rbp - 0x88]
    rax = t357;

    // 0x142378b79: sub r11, rcx
    r11 = t358;

    // 0x142378b7c: sub r11, rax
    r11 = t359;

    // 0x142378b7f: imul r11, rdi
    r11 = v8632;

    // 0x142378b83: mov r9, rdi
    r9 = v8071;

    // 0x142378b86: add r11, rax
    r11 = t360;

    // 0x142378b89: add rcx, r11
    rcx = t361;

    // 0x142378b8c: neg r11
    r11 = t362;

    // 0x142378b93: add r11, rcx
    r11 = v8654;

    // 0x142378b9d: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5447;

    // 0x142378ba4: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6068;

    // 0x142378bbc: mov r11, qword ptr [rbp - 0x58]
    r11 = v7346;

    // 0x142378bc0: or r11, r10
    r11 = v8709;

    // 0x142378bc3: or r11, r15
    r11 = t363;

    // 0x142378bc6: imul r11, rcx
    r11 = t364;

    // 0x142378bca: add rsi, r11
    rsi = t365;

    // 0x142378bd7: sub rcx, rsi
    rcx = t366;

    // 0x142378bda: add r11, rax
    r11 = t367;

    // 0x142378be7: add rax, r11
    rax = t368;

    // 0x142378bee: mov r11, r8
    r11 = v8583;

    // 0x142378bf1: add rax, rcx
    rax = v8757;

    // 0x142378c05: add rax, qword ptr [rbp - 0x148]
    rax = t369;

    // 0x142378c0c: imul rax, r15
    rax = t370;

    // 0x142378c10: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6745;

    // 0x142378c14: sub rdx, rax
    rdx = t371;

    // 0x142378c21: add rdx, rcx
    rdx = t372;

    // 0x142378c24: add rax, rdi
    rax = t373;

    // 0x142378c27: mov rcx, rax
    rcx = v8824;

    // 0x142378c34: add rax, rcx
    rax = t374;

    // 0x142378c3b: add rax, rdx
    rax = v8836;

    // 0x142378c45: mov rax, rbx
    rax = v8136;

    // 0x142378c52: imul rdi, rbx
    rdi = t375;

    // 0x142378c60: add rcx, rdi
    rcx = t376;

    // 0x142378c63: add rcx, 0x89b32
    rcx = t377;

    // 0x142378c6f: sub rdi, rcx
    rdi = v8871;

    // 0x142378c72: mov rdx, rdi
    rdx = v8897;

    // 0x142378c75: imul rdx, r15
    rdx = t378;

    // 0x142378c83: imul rax, rsi
    rax = t379;

    // 0x142378c87: sub rdi, rdx
    rdi = t380;

    // 0x142378c8a: add rsi, rdi
    rsi = t381;

    // 0x142378c8d: imul rsi, r14
    rsi = t382;

    // 0x142378c91: sub rdi, rsi
    rdi = t383;

    // 0x142378c94: mov r8, rsi
    r8 = v8933;

    // 0x142378ca1: add rsi, rdi
    rsi = t384;

    // 0x142378ca4: imul rsi, r9
    rsi = v8949;

    // 0x142378ca8: sub rdi, rsi
    rdi = t385;

    // 0x142378caf: sub rdi, r10
    rdi = v8961;

    // 0x142378cb2: mov r9, rdi
    r9 = v8973;

    // 0x142378cbf: add rdi, r9
    rdi = t386;

    // 0x142378cc6: add rax, qword ptr [rbp - 0xb8]
    rax = t387;

    // 0x142378ccd: add rax, rcx
    rax = v8997;

    // 0x142378cd0: add rax, rdx
    rax = t388;

    // 0x142378cd3: add rax, r8
    rax = t389;

    // 0x142378cd6: add rax, rsi
    rax = t390;

    // 0x142378cd9: add rax, r10
    rax = v9029;

    // 0x142378cdc: add rax, rdi
    rax = v9037;

    // 0x142378ce9: add rcx, rax
    rcx = t391;

    // 0x142378cec: add rcx, qword ptr [rbp - 8]
    rcx = t392;

    // 0x142378cf0: mov r12, r13
    r12 = v7969;

    // 0x142378cfa: pop rbp
    rbp = v2057;

    // 0x1403e99df: mov rsp, r12
    rsp = v9071;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7984;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7997;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7711;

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
    r9 = v8107;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8589;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8674;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9105;

    // 0x14014ff7b: mov rax, rcx
    rax = v9099;

    // 0x14014ff88: mov r10, rsi
    r10 = v9233;

    // 0x14014ff8b: imul r10, r8
    r10 = t393;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9241;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t394;

    // 0x14014ff96: mov rcx, r10
    rcx = v9241;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t395;

    // 0x14014ff9d: shr rbx, cl
    rbx = t396;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9155;

    // 0x14014ffa3: xor rbx, r10
    rbx = t397;

    // 0x14014ffa6: imul rbx, r8
    rbx = t398;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t399;

    // 0x14014ffad: shl rax, 0x30
    rax = t400;

    // 0x14014ffb1: or rax, r9
    rax = t401;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t402;

    // 0x14014ffc9: neg rcx
    rcx = t403;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t404;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t405;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t406;

    // 0x14014fff8: imul rdx, rbx
    rdx = t407;

    // 0x140150003: sub r9, rdx
    r9 = t408;

    // 0x140150006: mov rdx, rax
    rdx = v9297;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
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
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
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
    *(uint8_t*)0x7fff001fee97 = t423;
    *(uint8_t*)0x7fff001fee96 = t424;
    *(uint8_t*)0x7fff001fee95 = t425;
    *(uint8_t*)0x7fff001fee94 = t426;
    *(uint8_t*)0x7fff001fee93 = t427;
    *(uint8_t*)0x7fff001fee92 = t428;
    *(uint8_t*)0x7fff001fee91 = t429;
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
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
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
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t451;
    *(uint8_t*)0x7fff001fef3e = t452;
    *(uint8_t*)0x7fff001fef3d = t453;
    *(uint8_t*)0x7fff001fef3c = t454;
    *(uint8_t*)0x7fff001fef3b = t455;
    *(uint8_t*)0x7fff001fef3a = t456;
    *(uint8_t*)0x7fff001fef39 = t457;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t458;
    *(uint8_t*)0x7fff001fef46 = t459;
    *(uint8_t*)0x7fff001fef45 = t460;
    *(uint8_t*)0x7fff001fef44 = t461;
    *(uint8_t*)0x7fff001fef43 = t462;
    *(uint8_t*)0x7fff001fef42 = t463;
    *(uint8_t*)0x7fff001fef41 = t464;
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
    *(uint8_t*)0x7fff001fef67 = t465;
    *(uint8_t*)0x7fff001fef66 = t466;
    *(uint8_t*)0x7fff001fef65 = t467;
    *(uint8_t*)0x7fff001fef64 = t468;
    *(uint8_t*)0x7fff001fef63 = t469;
    *(uint8_t*)0x7fff001fef62 = t470;
    *(uint8_t*)0x7fff001fef61 = t471;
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
    *(uint8_t*)0x7fff001fef97 = t472;
    *(uint8_t*)0x7fff001fef96 = t473;
    *(uint8_t*)0x7fff001fef95 = t474;
    *(uint8_t*)0x7fff001fef94 = t475;
    *(uint8_t*)0x7fff001fef93 = t476;
    *(uint8_t*)0x7fff001fef92 = t477;
    *(uint8_t*)0x7fff001fef91 = t478;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t479;
    *(uint8_t*)0x7fff001fef9e = t480;
    *(uint8_t*)0x7fff001fef9d = t481;
    *(uint8_t*)0x7fff001fef9c = t482;
    *(uint8_t*)0x7fff001fef9b = t483;
    *(uint8_t*)0x7fff001fef9a = t484;
    *(uint8_t*)0x7fff001fef99 = t485;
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
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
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

    // 0x1404963af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b66311: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b66322: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142377944: push rbp
    *(uint8_t*)0x7fff001fee37 = t465;
    *(uint8_t*)0x7fff001fee36 = t466;
    *(uint8_t*)0x7fff001fee35 = t467;
    *(uint8_t*)0x7fff001fee34 = t468;
    *(uint8_t*)0x7fff001fee33 = t469;
    *(uint8_t*)0x7fff001fee32 = t470;
    *(uint8_t*)0x7fff001fee31 = t471;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142377957: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x142377980: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xec;
    *(uint8_t*)0x7fff001fedf6 = 0xcf;
    *(uint8_t*)0x7fff001fedf5 = 0xa8;
    *(uint8_t*)0x7fff001fedf4 = 0x33;
    *(uint8_t*)0x7fff001fedf3 = 0x65;
    *(uint8_t*)0x7fff001fedf2 = 0x17;
    *(uint8_t*)0x7fff001fedf1 = 0x83;
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x14237798e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x1423779a2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2862;

    // 0x1423779c3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2892;

    // 0x1423779cd: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1423779e5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2928;

    // 0x142377a01: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = t493;
    *(uint8_t*)0x7fff001fecb6 = t494;
    *(uint8_t*)0x7fff001fecb5 = t495;
    *(uint8_t*)0x7fff001fecb4 = t496;
    *(uint8_t*)0x7fff001fecb3 = t497;
    *(uint8_t*)0x7fff001fecb2 = t498;
    *(uint8_t*)0x7fff001fecb1 = t499;
    *(uint64_t*)0x7fff001fecb0 = v2971;

    // 0x142377a10: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t500;
    *(uint8_t*)0x7fff001fed76 = t501;
    *(uint8_t*)0x7fff001fed75 = t502;
    *(uint8_t*)0x7fff001fed74 = t503;
    *(uint8_t*)0x7fff001fed73 = t504;
    *(uint8_t*)0x7fff001fed72 = t505;
    *(uint8_t*)0x7fff001fed71 = t506;
    *(uint64_t*)0x7fff001fed70 = v2989;

    // 0x142377a28: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t507;
    *(uint8_t*)0x7fff001fee26 = t508;
    *(uint8_t*)0x7fff001fee25 = t509;
    *(uint8_t*)0x7fff001fee24 = t510;
    *(uint8_t*)0x7fff001fee23 = t511;
    *(uint8_t*)0x7fff001fee22 = t512;
    *(uint8_t*)0x7fff001fee21 = t513;
    *(uint64_t*)0x7fff001fee20 = v3012;

    // 0x142377a3c: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3034;

    // 0x142377a6a: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t514;
    *(uint8_t*)0x7fff001fecc6 = t515;
    *(uint8_t*)0x7fff001fecc5 = t516;
    *(uint8_t*)0x7fff001fecc4 = t517;
    *(uint8_t*)0x7fff001fecc3 = t518;
    *(uint8_t*)0x7fff001fecc2 = t519;
    *(uint8_t*)0x7fff001fecc1 = t520;
    *(uint64_t*)0x7fff001fecc0 = v2807;

    // 0x142377a88: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t521;
    *(uint8_t*)0x7fff001fecae = t522;
    *(uint8_t*)0x7fff001fecad = t523;
    *(uint8_t*)0x7fff001fecac = t524;
    *(uint8_t*)0x7fff001fecab = t525;
    *(uint8_t*)0x7fff001fecaa = t526;
    *(uint8_t*)0x7fff001feca9 = t527;
    *(uint64_t*)0x7fff001feca8 = v3142;

    // 0x142377aa8: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t528;
    *(uint8_t*)0x7fff001fecbe = t529;
    *(uint8_t*)0x7fff001fecbd = t530;
    *(uint8_t*)0x7fff001fecbc = t531;
    *(uint8_t*)0x7fff001fecbb = t532;
    *(uint8_t*)0x7fff001fecba = t533;
    *(uint8_t*)0x7fff001fecb9 = t534;
    *(uint64_t*)0x7fff001fecb8 = v3178;

    // 0x142377ab8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t535;
    *(uint8_t*)0x7fff001fee06 = t536;
    *(uint8_t*)0x7fff001fee05 = t537;
    *(uint8_t*)0x7fff001fee04 = t538;
    *(uint8_t*)0x7fff001fee03 = t539;
    *(uint8_t*)0x7fff001fee02 = t540;
    *(uint8_t*)0x7fff001fee01 = t541;
    *(uint64_t*)0x7fff001fee00 = v3207;

    // 0x142377ac6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t542;
    *(uint8_t*)0x7fff001fee0e = t543;
    *(uint8_t*)0x7fff001fee0d = t544;
    *(uint8_t*)0x7fff001fee0c = t545;
    *(uint8_t*)0x7fff001fee0b = t546;
    *(uint8_t*)0x7fff001fee0a = t547;
    *(uint8_t*)0x7fff001fee09 = t548;
    *(uint64_t*)0x7fff001fee08 = v3010;

    // 0x142377ad0: cmp rcx, r10
    *(bytes<0>*)<sym> = t549;

    // 0x142377ad7: add r8d, r15d
    *(bytes<0>*)<sym> = t550;

    // 0x142377add: cmp rsi, rbx
    *(bytes<0>*)<sym> = t551;

    // 0x142377ae0: adc r8d, 0
    *(bytes<0>*)<sym> = t552;

    // 0x142377ae7: cmp rsi, r11
    *(bytes<0>*)<sym> = t553;

    // 0x142377aea: sbb r8d, 0
    *(bytes<0>*)<sym> = t554;

    // 0x142377af9: cmp rax, 0x20
    *(bytes<0>*)<sym> = t555;

    // 0x142377b01: lea eax, [r8 + rax]
    *(bytes<0>*)<sym> = t556;

    // 0x142377b05: lea esi, [rax + r9]
    *(bytes<0>*)<sym> = t557;

    // 0x142377b09: adc eax, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x142377b0c: shr eax, 0x15
    *(bytes<0>*)<sym> = t559;

    // 0x142377b0f: and eax, 1
    *(bytes<0>*)<sym> = t560;

    // 0x142377b24: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t561;
    *(uint8_t*)0x7fff001fedae = t562;
    *(uint8_t*)0x7fff001fedad = t563;
    *(uint8_t*)0x7fff001fedac = t564;
    *(uint8_t*)0x7fff001fedab = t565;
    *(uint8_t*)0x7fff001fedaa = t566;
    *(uint8_t*)0x7fff001feda9 = t567;
    *(uint64_t*)0x7fff001feda8 = v3393;

    // 0x142377b2b: cmp rdx, r15
    *(bytes<0>*)<sym> = t568;

    // 0x142377b31: adc edx, 0
    *(bytes<0>*)<sym> = t569;

    // 0x142377b34: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t570;
    *(uint8_t*)0x7fff001fed96 = t571;
    *(uint8_t*)0x7fff001fed95 = t572;
    *(uint8_t*)0x7fff001fed94 = t573;
    *(uint8_t*)0x7fff001fed93 = t574;
    *(uint8_t*)0x7fff001fed92 = t575;
    *(uint8_t*)0x7fff001fed91 = t576;
    *(uint64_t*)0x7fff001fed90 = v3422;

    // 0x142377b3d: shr ebx, 0x15
    *(bytes<0>*)<sym> = t577;

    // 0x142377b40: and ebx, 1
    *(bytes<0>*)<sym> = t578;

    // 0x142377b43: mov r13d, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x142377b8d: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x142377c52: movzx r12d, bl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x142377c56: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t582;
    *(uint8_t*)0x7fff001fedd6 = t583;
    *(uint8_t*)0x7fff001fedd5 = t584;
    *(uint8_t*)0x7fff001fedd4 = t585;
    *(uint8_t*)0x7fff001fedd3 = t586;
    *(uint8_t*)0x7fff001fedd2 = t587;
    *(uint8_t*)0x7fff001fedd1 = t588;
    *(uint64_t*)0x7fff001fedd0 = v3815;

    // 0x142377c83: cmp r14, r15
    *(bytes<0>*)<sym> = t589;

    // 0x142377c86: adc ecx, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x142377cfe: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t591;
    *(uint8_t*)0x7fff001fecd6 = t592;
    *(uint8_t*)0x7fff001fecd5 = t593;
    *(uint8_t*)0x7fff001fecd4 = t594;
    *(uint8_t*)0x7fff001fecd3 = t595;
    *(uint8_t*)0x7fff001fecd2 = t596;
    *(uint8_t*)0x7fff001fecd1 = t597;
    *(uint64_t*)0x7fff001fecd0 = v4008;

    // 0x142377d34: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t598;
    *(uint8_t*)0x7fff001fedee = t599;
    *(uint8_t*)0x7fff001feded = t600;
    *(uint8_t*)0x7fff001fedec = t601;
    *(uint8_t*)0x7fff001fedeb = t602;
    *(uint8_t*)0x7fff001fedea = t603;
    *(uint8_t*)0x7fff001fede9 = t604;
    *(uint64_t*)0x7fff001fede8 = v3995;

    // 0x142377d45: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t605;
    *(uint8_t*)0x7fff001fedb6 = t606;
    *(uint8_t*)0x7fff001fedb5 = t607;
    *(uint8_t*)0x7fff001fedb4 = t608;
    *(uint8_t*)0x7fff001fedb3 = t609;
    *(uint8_t*)0x7fff001fedb2 = t610;
    *(uint8_t*)0x7fff001fedb1 = t611;
    *(uint64_t*)0x7fff001fedb0 = v4099;

    // 0x142377d8d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t612;
    *(uint8_t*)0x7fff001fece6 = t613;
    *(uint8_t*)0x7fff001fece5 = t614;
    *(uint8_t*)0x7fff001fece4 = t615;
    *(uint8_t*)0x7fff001fece3 = t616;
    *(uint8_t*)0x7fff001fece2 = t617;
    *(uint8_t*)0x7fff001fece1 = t618;
    *(uint64_t*)0x7fff001fece0 = v4193;

    // 0x142377d9e: and r13d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x142377da1: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t620;
    *(uint8_t*)0x7fff001feda6 = t621;
    *(uint8_t*)0x7fff001feda5 = t622;
    *(uint8_t*)0x7fff001feda4 = t623;
    *(uint8_t*)0x7fff001feda3 = t624;
    *(uint8_t*)0x7fff001feda2 = t625;
    *(uint8_t*)0x7fff001feda1 = t626;
    *(uint64_t*)0x7fff001feda0 = v4216;

    // 0x142377e03: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t627;
    *(uint8_t*)0x7fff001fecce = t628;
    *(uint8_t*)0x7fff001feccd = t629;
    *(uint8_t*)0x7fff001feccc = t630;
    *(uint8_t*)0x7fff001feccb = t631;
    *(uint8_t*)0x7fff001fecca = t632;
    *(uint8_t*)0x7fff001fecc9 = t633;
    *(uint64_t*)0x7fff001fecc8 = v4336;

    // 0x142377e17: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t634;
    *(uint8_t*)0x7fff001fecfe = t635;
    *(uint8_t*)0x7fff001fecfd = t636;
    *(uint8_t*)0x7fff001fecfc = t637;
    *(uint8_t*)0x7fff001fecfb = t638;
    *(uint8_t*)0x7fff001fecfa = t639;
    *(uint8_t*)0x7fff001fecf9 = t640;
    *(uint64_t*)0x7fff001fecf8 = v4356;

    // 0x142377e3c: cmp rax, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t641;

    // 0x142377e43: adc r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t642;

    // 0x142377e4a: shr ecx, 0x15
    *(bytes<0>*)<sym> = t643;

    // 0x142377e4d: and ecx, 1
    *(bytes<0>*)<sym> = t644;

    // 0x142377e59: mov eax, edx
    *(bytes<0>*)<sym> = t645;

    // 0x142377f58: movzx ecx, dl
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x142377f5b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t648;
    *(uint8_t*)0x7fff001fedbe = t649;
    *(uint8_t*)0x7fff001fedbd = t650;
    *(uint8_t*)0x7fff001fedbc = t651;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v4799;

    // 0x142377f7c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t655;
    *(uint8_t*)0x7fff001fee1e = t656;
    *(uint8_t*)0x7fff001fee1d = t657;
    *(uint8_t*)0x7fff001fee1c = t658;
    *(uint8_t*)0x7fff001fee1b = t659;
    *(uint8_t*)0x7fff001fee1a = t660;
    *(uint8_t*)0x7fff001fee19 = t661;
    *(uint64_t*)0x7fff001fee18 = v4834;

    // 0x142377f93: cmp r10, rax
    *(bytes<0>*)<sym> = 0x43039a8e01cf5668;

    // 0x142377f9a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4874;

    // 0x142377fd1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4934;

    // 0x14237800e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5003;

    // 0x142378015: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5027;

    // 0x142378031: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v5057;

    // 0x1423780d9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x12;
    *(uint8_t*)0x7fff001fed26 = 0xa1;
    *(uint8_t*)0x7fff001fed25 = 0x35;
    *(uint8_t*)0x7fff001fed24 = 0xbc;
    *(uint8_t*)0x7fff001fed23 = 0x8a;
    *(uint8_t*)0x7fff001fed22 = 0x8f;
    *(uint8_t*)0x7fff001fed21 = 0x2a;
    *(uint64_t*)0x7fff001fed20 = v5251;

    // 0x14237811f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xd3;
    *(uint8_t*)0x7fff001fed1e = 0x32;
    *(uint8_t*)0x7fff001fed1d = 0xfd;
    *(uint8_t*)0x7fff001fed1c = 0x4;
    *(uint8_t*)0x7fff001fed1b = 0xe6;
    *(uint8_t*)0x7fff001fed1a = 0xe0;
    *(uint8_t*)0x7fff001fed19 = 0xe5;
    *(uint64_t*)0x7fff001fed18 = v5333;

    // 0x142378136: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5359;

    // 0x14237813e: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5374;

    // 0x142378178: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe5;
    *(uint8_t*)0x7fff001fed86 = 0x9c;
    *(uint8_t*)0x7fff001fed85 = 0x7b;
    *(uint8_t*)0x7fff001fed84 = 0xf0;
    *(uint8_t*)0x7fff001fed83 = 0xcc;
    *(uint8_t*)0x7fff001fed82 = 0x9b;
    *(uint8_t*)0x7fff001fed81 = 0xfd;
    *(uint64_t*)0x7fff001fed80 = v5447;

    // 0x142378183: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t662;
    *(uint8_t*)0x7fff001fee06 = t663;
    *(uint8_t*)0x7fff001fee05 = t664;
    *(uint8_t*)0x7fff001fee04 = t665;
    *(uint8_t*)0x7fff001fee03 = t666;
    *(uint8_t*)0x7fff001fee02 = t667;
    *(uint8_t*)0x7fff001fee01 = t668;
    *(uint64_t*)0x7fff001fee00 = v5460;

    // 0x14237818b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t669;
    *(uint8_t*)0x7fff001fed36 = t670;
    *(uint8_t*)0x7fff001fed35 = t671;
    *(uint8_t*)0x7fff001fed34 = t672;
    *(uint8_t*)0x7fff001fed33 = t673;
    *(uint8_t*)0x7fff001fed32 = t674;
    *(uint8_t*)0x7fff001fed31 = t675;
    *(uint64_t*)0x7fff001fed30 = v5473;

    // 0x142378196: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v5486;

    // 0x1423781a1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t676;
    *(uint8_t*)0x7fff001fed46 = t677;
    *(uint8_t*)0x7fff001fed45 = t678;
    *(uint8_t*)0x7fff001fed44 = t679;
    *(uint8_t*)0x7fff001fed43 = t680;
    *(uint8_t*)0x7fff001fed42 = t681;
    *(uint8_t*)0x7fff001fed41 = t682;
    *(uint64_t*)0x7fff001fed40 = v5499;

    // 0x1423781af: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t683;
    *(uint8_t*)0x7fff001fed0e = t684;
    *(uint8_t*)0x7fff001fed0d = t685;
    *(uint8_t*)0x7fff001fed0c = t686;
    *(uint8_t*)0x7fff001fed0b = t687;
    *(uint8_t*)0x7fff001fed0a = t688;
    *(uint8_t*)0x7fff001fed09 = t689;
    *(uint64_t*)0x7fff001fed08 = v5512;

    // 0x1423781c4: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t690;
    *(uint8_t*)0x7fff001fedfe = t691;
    *(uint8_t*)0x7fff001fedfd = t692;
    *(uint8_t*)0x7fff001fedfc = t693;
    *(uint8_t*)0x7fff001fedfb = t694;
    *(uint8_t*)0x7fff001fedfa = t695;
    *(uint8_t*)0x7fff001fedf9 = t696;
    *(uint64_t*)0x7fff001fedf8 = v5527;

    // 0x1423781cf: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = t697;
    *(uint8_t*)0x7fff001fecde = t698;
    *(uint8_t*)0x7fff001fecdd = t699;
    *(uint8_t*)0x7fff001fecdc = t700;
    *(uint8_t*)0x7fff001fecdb = t701;
    *(uint8_t*)0x7fff001fecda = t702;
    *(uint8_t*)0x7fff001fecd9 = t703;
    *(uint64_t*)0x7fff001fecd8 = v5540;

    // 0x1423781da: mov qword ptr [rsi + r9], rcx
    *(uint8_t*)0x7fff001fed67 = t704;
    *(uint8_t*)0x7fff001fed66 = t705;
    *(uint8_t*)0x7fff001fed65 = t706;
    *(uint8_t*)0x7fff001fed64 = t707;
    *(uint8_t*)0x7fff001fed63 = t708;
    *(uint8_t*)0x7fff001fed62 = t709;
    *(uint8_t*)0x7fff001fed61 = t710;
    *(uint64_t*)0x7fff001fed60 = v5525;

    // 0x1423781f5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x52;
    *(uint8_t*)0x7fff001fed3e = 0x2b;
    *(uint8_t*)0x7fff001fed3d = 0x74;
    *(uint8_t*)0x7fff001fed3c = 0xef;
    *(uint8_t*)0x7fff001fed3b = 0x73;
    *(uint8_t*)0x7fff001fed3a = 0xe3;
    *(uint8_t*)0x7fff001fed39 = 0x8d;
    *(uint64_t*)0x7fff001fed38 = v5586;

    // 0x142378247: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5615;

    // 0x14237824e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t711;
    *(uint8_t*)0x7fff001fed8e = t712;
    *(uint8_t*)0x7fff001fed8d = t713;
    *(uint8_t*)0x7fff001fed8c = t714;
    *(uint8_t*)0x7fff001fed8b = t715;
    *(uint8_t*)0x7fff001fed8a = t716;
    *(uint8_t*)0x7fff001fed89 = t717;
    *(uint64_t*)0x7fff001fed88 = v5679;

    // 0x14237828d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5749;

    // 0x14237830d: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t718;
    *(uint8_t*)0x7fff001fed16 = t719;
    *(uint8_t*)0x7fff001fed15 = t720;
    *(uint8_t*)0x7fff001fed14 = t721;
    *(uint8_t*)0x7fff001fed13 = t722;
    *(uint8_t*)0x7fff001fed12 = t723;
    *(uint8_t*)0x7fff001fed11 = t724;
    *(uint64_t*)0x7fff001fed10 = v5892;

    // 0x142378324: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t725;
    *(uint8_t*)0x7fff001fee26 = t726;
    *(uint8_t*)0x7fff001fee25 = t727;
    *(uint8_t*)0x7fff001fee24 = t728;
    *(uint8_t*)0x7fff001fee23 = t729;
    *(uint8_t*)0x7fff001fee22 = t730;
    *(uint8_t*)0x7fff001fee21 = t731;
    *(uint64_t*)0x7fff001fee20 = v5921;

    // 0x142378397: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v6038;

    // 0x1423783a8: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x81;
    *(uint8_t*)0x7fff001fecf6 = 0xb9;
    *(uint8_t*)0x7fff001fecf5 = 0x21;
    *(uint8_t*)0x7fff001fecf4 = 0x93;
    *(uint8_t*)0x7fff001fecf3 = 0xcb;
    *(uint8_t*)0x7fff001fecf2 = 0xb0;
    *(uint8_t*)0x7fff001fecf1 = 0xe6;
    *(uint64_t*)0x7fff001fecf0 = v6068;

    // 0x1423783dc: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t732;
    *(uint8_t*)0x7fff001fecee = t733;
    *(uint8_t*)0x7fff001feced = t734;
    *(uint8_t*)0x7fff001fecec = t735;
    *(uint8_t*)0x7fff001feceb = t736;
    *(uint8_t*)0x7fff001fecea = t737;
    *(uint8_t*)0x7fff001fece9 = t738;
    *(uint64_t*)0x7fff001fece8 = v6135;

    // 0x142378477: and eax, r12d
    *(bytes<0>*)<sym> = t739;

    // 0x14237847d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t740;
    *(uint8_t*)0x7fff001fede6 = t741;
    *(uint8_t*)0x7fff001fede5 = t742;
    *(uint8_t*)0x7fff001fede4 = t743;
    *(uint8_t*)0x7fff001fede3 = t744;
    *(uint8_t*)0x7fff001fede2 = t745;
    *(uint8_t*)0x7fff001fede1 = t746;
    *(uint64_t*)0x7fff001fede0 = v6274;

    // 0x142378514: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t747;
    *(uint8_t*)0x7fff001fed4e = t748;
    *(uint8_t*)0x7fff001fed4d = t749;
    *(uint8_t*)0x7fff001fed4c = t750;
    *(uint8_t*)0x7fff001fed4b = t751;
    *(uint8_t*)0x7fff001fed4a = t752;
    *(uint8_t*)0x7fff001fed49 = t753;
    *(uint64_t*)0x7fff001fed48 = v6443;

    // 0x14237851e: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t754;
    *(uint8_t*)0x7fff001fedc6 = t755;
    *(uint8_t*)0x7fff001fedc5 = t756;
    *(uint8_t*)0x7fff001fedc4 = t757;
    *(uint8_t*)0x7fff001fedc3 = t758;
    *(uint8_t*)0x7fff001fedc2 = t759;
    *(uint8_t*)0x7fff001fedc1 = t760;
    *(uint64_t*)0x7fff001fedc0 = v6462;

    // 0x14237852e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0x80;
    *(uint8_t*)0x7fff001fee0c = 0x2;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x13;
    *(uint8_t*)0x7fff001fee09 = 0x8b;
    *(uint64_t*)0x7fff001fee08 = v6485;

    // 0x14237853a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t761;
    *(uint8_t*)0x7fff001fee26 = t762;
    *(uint8_t*)0x7fff001fee25 = t763;
    *(uint8_t*)0x7fff001fee24 = t764;
    *(uint8_t*)0x7fff001fee23 = t765;
    *(uint8_t*)0x7fff001fee22 = t766;
    *(uint8_t*)0x7fff001fee21 = t767;
    *(uint64_t*)0x7fff001fee20 = v6502;

    // 0x14237855f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6531;

    // 0x142378584: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6305;

    // 0x1423785c6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa6bc28ef50955c12;

    // 0x142378605: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x3a;
    *(uint8_t*)0x7fff001fedbe = 0x73;
    *(uint8_t*)0x7fff001fedbd = 0x7d;
    *(uint8_t*)0x7fff001fedbc = 0x57;
    *(uint8_t*)0x7fff001fedbb = 0x89;
    *(uint8_t*)0x7fff001fedba = 0x67;
    *(uint8_t*)0x7fff001fedb9 = 0x46;
    *(uint64_t*)0x7fff001fedb8 = v6745;

    // 0x142378650: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6868;

    // 0x142378668: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t768;
    *(uint8_t*)0x7fff001fee2e = t769;
    *(uint8_t*)0x7fff001fee2d = t770;
    *(uint8_t*)0x7fff001fee2c = t771;
    *(uint8_t*)0x7fff001fee2b = t772;
    *(uint8_t*)0x7fff001fee2a = t773;
    *(uint8_t*)0x7fff001fee29 = t774;
    *(uint64_t*)0x7fff001fee28 = v6895;

    // 0x1423786b2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t775;
    *(uint8_t*)0x7fff001fed96 = t776;
    *(uint8_t*)0x7fff001fed95 = t777;
    *(uint8_t*)0x7fff001fed94 = t778;
    *(uint8_t*)0x7fff001fed93 = t779;
    *(uint8_t*)0x7fff001fed92 = t780;
    *(uint8_t*)0x7fff001fed91 = t781;
    *(uint64_t*)0x7fff001fed90 = v6935;

    // 0x14237877d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t782;
    *(uint8_t*)0x7fff001fee06 = t783;
    *(uint8_t*)0x7fff001fee05 = t784;
    *(uint8_t*)0x7fff001fee04 = t785;
    *(uint8_t*)0x7fff001fee03 = t786;
    *(uint8_t*)0x7fff001fee02 = t787;
    *(uint8_t*)0x7fff001fee01 = t788;
    *(uint64_t*)0x7fff001fee00 = v7275;

    // 0x1423787bf: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7346;

    // 0x1423787da: movzx ecx, dl
    *(bytes<0>*)<sym> = t789;
    *(bytes<0>*)<sym> = t790;

    // 0x1423787dd: and ecx, r11d
    *(bytes<0>*)<sym> = t791;

    // 0x1423787e0: or ecx, esi
    *(bytes<0>*)<sym> = t792;

    // 0x1423787ec: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t793;
    *(uint8_t*)0x7fff001fedae = t794;
    *(uint8_t*)0x7fff001fedad = t795;
    *(uint8_t*)0x7fff001fedac = t796;
    *(uint8_t*)0x7fff001fedab = t797;
    *(uint8_t*)0x7fff001fedaa = t798;
    *(uint8_t*)0x7fff001feda9 = t799;
    *(uint64_t*)0x7fff001feda8 = v7397;

    // 0x14237880d: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6727;

    // 0x142378817: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7476;

    // 0x142378825: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t800;
    *(uint8_t*)0x7fff001fedfe = t801;
    *(uint8_t*)0x7fff001fedfd = t802;
    *(uint8_t*)0x7fff001fedfc = t803;
    *(uint8_t*)0x7fff001fedfb = t804;
    *(uint8_t*)0x7fff001fedfa = t805;
    *(uint8_t*)0x7fff001fedf9 = t806;
    *(uint64_t*)0x7fff001fedf8 = v7506;

    // 0x142378916: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x14237893d: mov qword ptr [r12 + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7863;

    // 0x14237895a: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x142378964: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x142378978: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x142378983: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t807;
    *(uint8_t*)0x7fff001fee46 = t808;
    *(uint8_t*)0x7fff001fee45 = t809;
    *(uint8_t*)0x7fff001fee44 = t810;
    *(uint8_t*)0x7fff001fee43 = t811;
    *(uint8_t*)0x7fff001fee42 = t812;
    *(uint8_t*)0x7fff001fee41 = t813;
    *(uint64_t*)0x7fff001fee40 = v7971;

    // 0x14237898b: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t814;
    *(uint8_t*)0x7fff001fee4e = t815;
    *(uint8_t*)0x7fff001fee4d = t816;
    *(uint8_t*)0x7fff001fee4c = t817;
    *(uint8_t*)0x7fff001fee4b = t818;
    *(uint8_t*)0x7fff001fee4a = t819;
    *(uint8_t*)0x7fff001fee49 = t820;
    *(uint64_t*)0x7fff001fee48 = v7984;

    // 0x142378993: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t821;
    *(uint8_t*)0x7fff001fee76 = t822;
    *(uint8_t*)0x7fff001fee75 = t823;
    *(uint8_t*)0x7fff001fee74 = t824;
    *(uint8_t*)0x7fff001fee73 = t825;
    *(uint8_t*)0x7fff001fee72 = t826;
    *(uint8_t*)0x7fff001fee71 = t827;
    *(uint64_t*)0x7fff001fee70 = v7997;

    // 0x142378997: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t828;
    *(uint8_t*)0x7fff001fee96 = t829;
    *(uint8_t*)0x7fff001fee95 = t830;
    *(uint8_t*)0x7fff001fee94 = t831;
    *(uint8_t*)0x7fff001fee93 = t832;
    *(uint8_t*)0x7fff001fee92 = t833;
    *(uint8_t*)0x7fff001fee91 = t834;
    *(uint64_t*)0x7fff001fee90 = v7711;

    // 0x1423789d6: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t835;
    *(uint8_t*)0x7fff001fef2e = t836;
    *(uint8_t*)0x7fff001fef2d = t837;
    *(uint8_t*)0x7fff001fef2c = t838;
    *(uint8_t*)0x7fff001fef2b = t839;
    *(uint8_t*)0x7fff001fef2a = t840;
    *(uint8_t*)0x7fff001fef29 = t841;
    *(uint64_t*)0x7fff001fef28 = v8107;

    // 0x142378a4c: movzx r8d, cx
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x142378acd: cmp r10, qword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = t844;

    // 0x142378ad4: adc eax, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t845;

    // 0x142378add: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142378b59: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t846;
    *(uint8_t*)0x7fff001fef36 = t847;
    *(uint8_t*)0x7fff001fef35 = t848;
    *(uint8_t*)0x7fff001fef34 = t849;
    *(uint8_t*)0x7fff001fef33 = t850;
    *(uint8_t*)0x7fff001fef32 = t851;
    *(uint8_t*)0x7fff001fef31 = t852;
    *(uint64_t*)0x7fff001fef30 = v8589;

    // 0x142378b96: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t853;
    *(uint8_t*)0x7fff001fefb6 = t854;
    *(uint8_t*)0x7fff001fefb5 = t855;
    *(uint8_t*)0x7fff001fefb4 = t856;
    *(uint8_t*)0x7fff001fefb3 = t857;
    *(uint8_t*)0x7fff001fefb2 = t858;
    *(uint8_t*)0x7fff001fefb1 = t859;
    *(uint64_t*)0x7fff001fefb0 = v8674;

    // 0x142378bf4: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t860;
    *(uint8_t*)0x7fff001fefde = t861;
    *(uint8_t*)0x7fff001fefdd = t862;
    *(uint8_t*)0x7fff001fefdc = t863;
    *(uint8_t*)0x7fff001fefdb = t864;
    *(uint8_t*)0x7fff001fefda = t865;
    *(uint8_t*)0x7fff001fefd9 = t866;
    *(uint64_t*)0x7fff001fefd8 = v8771;

    // 0x142378c3e: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t867;
    *(uint8_t*)0x7fff001fefe6 = t868;
    *(uint8_t*)0x7fff001fefe5 = t869;
    *(uint8_t*)0x7fff001fefe4 = t870;
    *(uint8_t*)0x7fff001fefe3 = t871;
    *(uint8_t*)0x7fff001fefe2 = t872;
    *(uint8_t*)0x7fff001fefe1 = t873;
    *(uint64_t*)0x7fff001fefe0 = v8848;

    // 0x1403e99e2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x1403e99e7;

    // 0x1403e99ef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x99;
    *(uint64_t*)0x7fff001feff8 = 0x1403e99f3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t874;
    *(uint8_t*)0x7fff001feff6 = t875;
    *(uint8_t*)0x7fff001feff5 = t876;
    *(uint8_t*)0x7fff001feff4 = t877;
    *(uint8_t*)0x7fff001feff3 = t878;
    *(uint8_t*)0x7fff001feff2 = t879;
    *(uint8_t*)0x7fff001feff1 = t880;
    *(uint64_t*)0x7fff001feff0 = v9111;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t881;
    *(uint8_t*)0x7fff001fefee = t882;
    *(uint8_t*)0x7fff001fefed = t883;
    *(uint8_t*)0x7fff001fefec = t884;
    *(uint8_t*)0x7fff001fefeb = t885;
    *(uint8_t*)0x7fff001fefea = t886;
    *(uint8_t*)0x7fff001fefe9 = t887;
    *(uint64_t*)0x7fff001fefe8 = v9119;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t888;
    *(uint8_t*)0x7fff001fefe6 = t889;
    *(uint8_t*)0x7fff001fefe5 = t890;
    *(uint8_t*)0x7fff001fefe4 = t891;
    *(uint8_t*)0x7fff001fefe3 = t892;
    *(uint8_t*)0x7fff001fefe2 = t893;
    *(uint8_t*)0x7fff001fefe1 = t894;
    *(uint64_t*)0x7fff001fefe0 = v9151;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t895;
    *(uint8_t*)0x7fff001fefde = t896;
    *(uint8_t*)0x7fff001fefdd = t897;
    *(uint8_t*)0x7fff001fefdc = t898;
    *(uint8_t*)0x7fff001fefdb = t899;
    *(uint8_t*)0x7fff001fefda = t900;
    *(uint8_t*)0x7fff001fefd9 = t901;
    *(uint64_t*)0x7fff001fefd8 = v9149;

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
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;
```
