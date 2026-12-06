# Devirtualized pseudocode — chain driver_1404794f6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404794f6` |
| seed | `0x6ca6d670826bb4de` |
| insns_emulated | `4000` |
| expected_insns | `1164` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141a5d761` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3441 |
| raw mem_writes | 3717 |
| stmts after lifting | 7158 |
| constant-only writes before fold | 5079 |
| constant-only writes after fold  | 5079 |
| byte-stores coalesced | 396 |
| stmts killed by DCE | 3969 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xea9d1a786dafe952
   rcx = 0xf
   rdx = 0xe7947cdd947274a0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fec38
   rip = 0x141a5d76b
```

## CSE common sub-expressions

```
    t1 = (v3128 * v3115)
    t2 = (v3174 + v3130)
    t3 = (v3582 ^ v3578)
    t4 = (v3584 * v3578)
    t5 = (v3595 >> 0x3c)
    t6 = (v3604 >> 0x20)
    t7 = (v3606 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
    t8 = (v3613 ^ v3591)
    t9 = (v3630 * v3578)
   t10 = (v3643 ^ v3641)
   t11 = (v3645 * v3641)
   t12 = (v3656 >> 0x3c)
   t13 = (v3665 >> 0x20)
   t14 = (v3667 >> (zext<64>(extract<7:0>(v3658)) & 0x3f))
   t15 = (v3674 ^ v3652)
   t16 = (v3681 * v3641)
   t17 = (v3637 ^ v3688)
   t18 = (v3703 ^ v3701)
   t19 = (v3705 * v3701)
   t20 = (v3716 >> 0x3c)
   t21 = (v3725 >> 0x20)
   t22 = (v3727 >> (zext<64>(extract<7:0>(v3718)) & 0x3f))
   t23 = (v3741 ^ v3692)
   t24 = (v3734 ^ v3712)
   t25 = (v3763 * v3701)
   t26 = (v3770 ^ v3699)
   t27 = (v3792 ^ v3774)
   t28 = (v3794 | v3750)
   t29 = concat(0x0, ((v3847 == 1) ? 0x1 : 0x0))
   t30 = (v3853 ^ v3851)
   t31 = (v3855 * v3851)
   t32 = (v3866 >> 0x3c)
   t33 = (v3875 >> 0x20)
   t34 = (v3877 >> (zext<64>(extract<7:0>(v3868)) & 0x3f))
   t35 = (v3884 ^ v3862)
   t36 = (v3891 * v3851)
   t37 = (v3898 ^ v3699)
   t38 = (v3909 ^ v3902)
   t39 = concat(0x0, ((v3916 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3933)
   t41 = (v3958 ^ v3954)
   t42 = (v3960 * v3954)
   t43 = (v3971 >> 0x3c)
   t44 = (v3980 >> 0x20)
   t45 = (v3982 >> (zext<64>(extract<7:0>(v3973)) & 0x3f))
   t46 = (v3956 ^ v3996)
   t47 = (v3998 * v3996)
   t48 = (v4009 >> 0x3c)
   t49 = (v4018 >> 0x20)
   t50 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
   t51 = (v3989 ^ v3967)
   t52 = (v4034 * v3954)
   t53 = (v4027 ^ v4005)
   t54 = (v4045 * v3996)
   t55 = zext<?>(v4056)
   t56 = zext<?>(v4059)
   t57 = (v4052 ^ v4041)
   t58 = (v4074 ^ v4067)
   t59 = (v4083 + v4076)
   t60 = (v4093 & v4095)
   t61 = (v4085 >> 0x13)
   t62 = (v4114 & v4095)
   t63 = (v3622 * v3941)
   t64 = (v4157 + v3822)
   t65 = zext<?>(v4184)
   t66 = zext<?>(v4196)
   t67 = zext<?>(v4207)
   t68 = zext<?>(v4210)
   t69 = zext<?>(v4218)
   t70 = zext<?>(v4229)
   t71 = zext<?>(v4238)
   t72 = zext<?>(v4261)
   t73 = zext<?>(v4269)
   t74 = zext<?>(v4277)
   t75 = zext<?>(v4296)
   t76 = concat(0x0, (((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4376)
   t79 = zext<?>(v4404)
   t80 = zext<?>(v4412)
   t81 = zext<?>(v4437)
   t82 = zext<?>(v4448)
   t83 = zext<?>(v4456)
   t84 = concat(0x0, (((~(v4473) & ~(v4477)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4481)
   t86 = zext<?>(v4490)
   t87 = zext<?>(v4499)
   t88 = zext<?>(v4507)
   t89 = zext<?>(v4515)
   t90 = zext<?>(v4534)
   t91 = zext<?>(v4549)
   t92 = concat(extract<63:8>(v4550), ((v4563 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0) & ((v4563 == 1) ? 0x1 : 0x0)))
   t94 = concat(extract<63:8>(v4550), (((~(v4576) & ~(v4580)) == 1) ? 0x1 : 0x0))
   t95 = concat(extract<63:8>(v4550), ((((~(v4576) & ~(v4580)) == 1) ? 0x1 : 0x0) | ((((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0) & ((v4563 == 1) ? 0x1 : 0x0))))
   t96 = concat(0x0, (((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0))
   t97 = concat(extract<63:8>(v4377), ((v4606 == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, extract<7:0>(v4534))
   t99 = concat(0x0, ((((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0) & ((v4606 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, (((((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0) & ((v4606 == 1) ? 0x1 : 0x0)) | (((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0)))
  t101 = zext<?>(v4632)
  t102 = zext<?>(v4640)
  t103 = zext<?>(v4654)
  t104 = concat(extract<63:8>(v4633), (extract<7:0>(v4632) | extract<7:0>(v4654)))
  t105 = concat(extract<63:8>(v4633), 0x0)
  t106 = concat(extract<63:8>(v4655), (((~(v4686) & ~(v4690)) == 1) ? 0x1 : 0x0))
  t107 = concat(extract<63:8>(v4482), ((v4699 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, ((((~(v4473) & ~(v4477)) == 1) ? 0x1 : 0x0) & ((v4699 == 1) ? 0x1 : 0x0)))
  t109 = concat(0x0, (((((~(v4473) & ~(v4477)) == 1) ? 0x1 : 0x0) & ((v4699 == 1) ? 0x1 : 0x0)) | (((~(v4686) & ~(v4690)) == 1) ? 0x1 : 0x0)))
  t110 = concat(0x0, (extract<7:0>(v4534) + (((((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0) & ((v4606 == 1) ? 0x1 : 0x0)) | (((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0))))
  t111 = concat(0x0, ((extract<7:0>(v4534) + (((((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0) & ((v4606 == 1) ? 0x1 : 0x0)) | (((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0))) + ((((~(v4576) & ~(v4580)) == 1) ? 0x1 : 0x0) | ((((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0) & ((v4563 == 1) ? 0x1 : 0x0)))))
  t112 = concat(0x0, (((extract<7:0>(v4534) + (((((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0) & ((v4606 == 1) ? 0x1 : 0x0)) | (((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0))) + ((((~(v4576) & ~(v4580)) == 1) ? 0x1 : 0x0) | ((((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0) & ((v4563 == 1) ? 0x1 : 0x0)))) - (((((~(v4473) & ~(v4477)) == 1) ? 0x1 : 0x0) & ((v4699 == 1) ? 0x1 : 0x0)) | (((~(v4686) & ~(v4690)) == 1) ? 0x1 : 0x0))))
  t113 = zext<?>(v4758)
  t114 = zext<?>(v4761)
  t115 = zext<?>(v4771)
  t116 = zext<?>(v4779)
  t117 = concat(extract<63:8>(v4482), 0x1)
  t118 = zext<?>(v5151)
  t119 = zext<?>(v5154)
  t120 = zext<?>(v5162)
  t121 = zext<?>(v5165)
  t122 = zext<?>(v5174)
  t123 = (v5182 >> 0x1e)
  t124 = concat(0x0, (((~(v5222) & ~(v5226)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5230)
  t126 = zext<?>(v5239)
  t127 = zext<?>(v5250)
  t128 = concat(0x0, ((v5267 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5275)
  t130 = (v5284 << 0x1e)
  t131 = (v5175 | v5286)
  t132 = (v5309 >> 0x3c)
  t133 = concat(0x180, (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v5231), ((v5341 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, ((((~(v5222) & ~(v5226)) == 1) ? 0x1 : 0x0) & ((v5341 == 1) ? 0x1 : 0x0)))
  t136 = concat(0x0, (((((~(v5222) & ~(v5226)) == 1) ? 0x1 : 0x0) & ((v5341 == 1) ? 0x1 : 0x0)) | (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0)))
  t137 = concat(0x180, ((v5364 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((v5267 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, ((((v5267 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5318)))
  t140 = concat(0x0, (((((v5267 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5318)) + (((((~(v5222) & ~(v5226)) == 1) ? 0x1 : 0x0) & ((v5341 == 1) ? 0x1 : 0x0)) | (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0))))
  t141 = (v5391 & v5293)
  t142 = (v5393 - v5400)
  t143 = zext<?>(v5411)
  t144 = (v5412 << 0x3c)
  t145 = (v5402 + v5414)
  t146 = (v5487 + v5491)
  t147 = (v5452 * v5501)
  t148 = (v5503 + v5491)
  t149 = (v5479 * v5501)
  t150 = (v5515 + v5491)
  t151 = (v5569 ^ v5567)
  t152 = (v5571 * v5567)
  t153 = (v5582 >> 0x3c)
  t154 = (v5591 >> 0x20)
  t155 = (v5593 >> (zext<64>(extract<7:0>(v5584)) & 0x3f))
  t156 = (v5609 ^ v5607)
  t157 = (v5611 * v5607)
  t158 = (v5622 >> 0x3c)
  t159 = (v5631 >> 0x20)
  t160 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
  t161 = (v5600 ^ v5578)
  t162 = (v5647 * v5567)
  t163 = (v5640 ^ v5618)
  t164 = (v5658 * v5607)
  t165 = (v5673 ^ v5671)
  t166 = (v5675 * v5671)
  t167 = (v5686 >> 0x3c)
  t168 = (v5695 >> 0x20)
  t169 = (v5697 >> (zext<64>(extract<7:0>(v5688)) & 0x3f))
  t170 = (v5704 ^ v5682)
  t171 = (v5711 * v5671)
  t172 = (v5718 ^ v5654)
  t173 = (v5731 ^ v5729)
  t174 = (v5733 * v5729)
  t175 = (v5744 >> 0x3c)
  t176 = (v5753 >> 0x20)
  t177 = (v5755 >> (zext<64>(extract<7:0>(v5746)) & 0x3f))
  t178 = (v5769 ^ v5722)
  t179 = (v5762 ^ v5740)
  t180 = (v5778 * v5729)
  t181 = (v5785 ^ v5654)
  t182 = (v5796 ^ v5789)
  t183 = (v5669 ^ v5654)
  t184 = (v5879 + v5861)
  t185 = (v5798 | v5771)
  t186 = concat(0x0, ((v5901 == 1) ? 0x1 : 0x0))
  t187 = (v5907 ^ v5905)
  t188 = (v5909 * v5905)
  t189 = (v5920 >> 0x3c)
  t190 = (v5929 >> 0x20)
  t191 = (v5931 >> (zext<64>(extract<7:0>(v5922)) & 0x3f))
  t192 = (v5938 ^ v5916)
  t193 = (v5945 * v5905)
  t194 = (v5952 ^ v5654)
  t195 = concat(0x0, ((v5971 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v5977)
  t197 = (v5881 * v5985)
  t198 = (v6128 - v6104)
  t199 = (v6470 - v6462)
  t200 = (v6480 + v6472)
  t201 = (v6571 - v6563)
  t202 = (v6581 + v6573)
  t203 = (v6593 ^ v6591)
  t204 = (v6595 * v6591)
  t205 = (v6606 >> 0x3c)
  t206 = (v6615 >> 0x20)
  t207 = (v6617 >> (zext<64>(extract<7:0>(v6608)) & 0x3f))
  t208 = (v6624 ^ v6602)
  t209 = (v6631 * v6591)
  t210 = (v6638 ^ v3699)
  t211 = (v6697 - v6684)
  t212 = (v6642 - v6563)
  t213 = (v6790 + v6740)
  t214 = concat(0x0, 0x0, 0x0, 0x0, v6321, v6322, v6323, v6324)
  t215 = (v7172 - v6563)
  t216 = (v7211 + v7203)
  t217 = (v7221 + v3415)
  t218 = (v7239 + v7251)
  t219 = (v7282 - v7284)
  t220 = (v7414 | v3794)
  t221 = (v7423 - v7425)
  t222 = (v7416 | v3743)
  t223 = concat(0x7fff001fee, ((v7440 == 0) ? 0x1 : 0x0))
  t224 = concat(0x7fff001fee, (((v7440 == 0) ? 0x1 : 0x0) | 0x1))
  t225 = zext<?>(v7478)
  t226 = (v7427 * v7481)
  t227 = (v7488 + v7425)
  t228 = (v7524 - v7517)
  t229 = (v7534 + v7526)
  t230 = (v7536 * v7481)
  t231 = (v7550 + v7544)
  t232 = zext<?>(v7587)
  t233 = zext<?>(v7595)
  t234 = zext<?>(v7606)
  t235 = zext<?>(v7614)
  t236 = zext<?>(v7617)
  t237 = zext<?>(v7625)
  t238 = (v7718 - v7716)
  t239 = (v7740 + v7732)
  t240 = (v7750 * v5978)
  t241 = (v7756 + v7752)
  t242 = (v7789 + v7781)
  t243 = (v7822 + v7814)
  t244 = (v7861 + v7853)
  t245 = (v7863 + 0x889ad)
  t246 = (v7928 - v7500)
  t247 = (v7965 + v7500)
  t248 = (v7988 - v7716)
  t249 = (v7990 + v3084)
  t250 = (v8016 - v8006)
  t251 = (v8097 + v5861)
  t252 = zext<?>(v8231)
  t253 = zext<?>(v8244)
  t254 = zext<?>(v8255)
  t255 = zext<?>(v8275)
  t256 = zext<?>(v8296)
  t257 = zext<?>(v8329)
  t258 = (v8105 >> 0x20)
  t259 = zext<?>(v8393)
  t260 = zext<?>(v8406)
  t261 = zext<?>(v8422)
  t262 = zext<?>(v8457)
  t263 = zext<?>(v8485)
  t264 = (v8598 * v5978)
  t265 = (v8614 + v8606)
  t266 = (v8636 + v8628)
  t267 = (v8600 + v8437)
  t268 = (v8706 + v8698)
  t269 = (v8708 + v7261)
  t270 = (v16832 ^ v16828)
  t271 = (v16834 * v16828)
  t272 = (v16845 >> 0x3c)
  t273 = (v16854 >> 0x20)
  t274 = (v16856 >> (zext<64>(extract<7:0>(v16847)) & 0x3f))
  t275 = (v16872 ^ v16870)
  t276 = (v16876 * v16870)
  t277 = (v16887 >> 0x3c)
  t278 = (v16896 >> 0x20)
  t279 = (v16898 >> (zext<64>(extract<7:0>(v16889)) & 0x3f))
  t280 = (v16863 ^ v16841)
  t281 = (v16912 * v16828)
  t282 = (v16905 ^ v16883)
  t283 = (v16923 * v16870)
  t284 = (v16930 ^ v16919)
  t285 = (v16941 ^ v16934)
  t286 = (v16952 ^ v16950)
  t287 = (v16954 * v16950)
  t288 = (v16965 >> 0x3c)
  t289 = (v16974 >> 0x20)
  t290 = (v16976 >> (zext<64>(extract<7:0>(v16967)) & 0x3f))
  t291 = (v16983 ^ v16961)
  t292 = (v16990 * v16950)
  t293 = (v16997 ^ v16919)
  t294 = (v17008 ^ v17001)
  t295 = (v17010 | v16943)
  t296 = concat(extract<63:8>(v16943), ((v17062 == 1) ? 0x1 : 0x0))
  t297 = (v17079 ^ v17077)
  t298 = (v17081 * v17077)
  t299 = (v17092 >> 0x3c)
  t300 = (v17101 >> 0x20)
  t301 = (v17103 >> (zext<64>(extract<7:0>(v17094)) & 0x3f))
  t302 = (v17110 ^ v17088)
  t303 = (v17117 * v17077)
  t304 = concat(0x0, (0x1 & ((v17062 == 1) ? 0x1 : 0x0)))
  t305 = (v17124 ^ v16919)
  t306 = (v17142 ^ v17135)
  t307 = concat(0x0, ((v17156 == 1) ? 0x1 : 0x0))
  t308 = (v17175 ^ v17173)
  t309 = (v17177 * v17173)
  t310 = (v17188 >> 0x3c)
  t311 = (v17197 >> 0x20)
  t312 = (v17199 >> (zext<64>(extract<7:0>(v17190)) & 0x3f))
  t313 = zext<?>(v17214)
  t314 = zext<?>(v17217)
  t315 = (v17206 ^ v17184)
  t316 = (v17236 * v17173)
  t317 = (v17243 ^ v16919)
  t318 = (v17247 - v17254)
  t319 = (v17270 + v17262)
  t320 = (v17272 * v17218)
  t321 = (v17280 + v17254)
  t322 = (v17317 ^ v17313)
  t323 = (v17319 * v17313)
  t324 = (v17330 >> 0x3c)
  t325 = (v17339 >> 0x20)
  t326 = (v17341 >> (zext<64>(extract<7:0>(v17332)) & 0x3f))
  t327 = (v17357 ^ v17355)
  t328 = (v17359 * v17355)
  t329 = (v17370 >> 0x3c)
  t330 = (v17379 >> 0x20)
  t331 = (v17381 >> (zext<64>(extract<7:0>(v17372)) & 0x3f))
  t332 = (v17348 ^ v17326)
  t333 = (v17395 * v17313)
  t334 = (v17388 ^ v17366)
  t335 = (v17406 * v17355)
  t336 = (v17413 ^ v17402)
  t337 = (v17424 ^ v17417)
  t338 = (v17435 ^ v17433)
  t339 = (v17437 * v17433)
  t340 = (v17448 >> 0x3c)
  t341 = (v17457 >> 0x20)
  t342 = (v17459 >> (zext<64>(extract<7:0>(v17450)) & 0x3f))
  t343 = (v17466 ^ v17444)
  t344 = (v17473 * v17433)
  t345 = (v17480 ^ v17402)
  t346 = (v17491 ^ v17484)
  t347 = (v17502 ^ v17500)
  t348 = (v17504 * v17500)
  t349 = (v17515 >> 0x3c)
  t350 = (v17524 >> 0x20)
  t351 = (v17526 >> (zext<64>(extract<7:0>(v17517)) & 0x3f))
  t352 = (v17493 | v17426)
  t353 = (v17533 ^ v17511)
  t354 = (v17547 * v17500)
  t355 = (v17554 ^ v17402)
  t356 = (v17565 ^ v17558)
  t357 = (v17598 - v17305)
  t358 = (v17567 | v17540)
  t359 = concat(0x0, ((v17617 == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v17623)
  t361 = (v17646 ^ v17644)
  t362 = (v17648 * v17644)
  t363 = (v17659 >> 0x3c)
  t364 = (v17668 >> 0x20)
  t365 = (v17670 >> (zext<64>(extract<7:0>(v17661)) & 0x3f))
  t366 = (v17677 ^ v17655)
  t367 = (v17684 * v17644)
  t368 = (v17691 ^ v17402)
  t369 = (v17695 - v17305)
  t370 = (v17702 - v17608)
  t371 = (v17760 + v17710)
  t372 = (v17762 * v17631)
  t373 = (v17608 + v17832)
  t374 = (v17845 + v17305)
  t375 = (v17855 - v17847)
  t376 = (v18142 - v17305)
  t377 = (v18149 - v17608)
  t378 = (v18157 - v17832)
  t379 = (v18181 + v18173)
  t380 = (v17847 + v9712)
  t381 = (v18207 + v18199)
  t382 = (v20706 | v17025)
  t383 = (v20708 | v17585)
  t384 = (v20726 | v17218)
  t385 = (v20753 * v20733)
  t386 = (v23418 - v23420)
  t387 = (v23422 + v23414)
  t388 = (v23438 - v23420)
  t389 = (v20279 + v20772)
  t390 = (v23499 | v23492)
  t391 = (v23501 | v23508)
  t392 = (v23524 * v23517)
  t393 = (v23530 + v23526)
  t394 = (v23532 * v9927)
  t395 = (v23548 - v23550)
  t396 = (v23492 | v17624)
  t397 = (v23576 | v17057)
  t398 = concat(extract<63:8>(v23540), ((v23583 == 0) ? 0x1 : 0x0))
  t399 = concat(extract<63:8>(v23540), (((v23583 == 0) ? 0x1 : 0x0) & 0x88))
  t400 = zext<?>(v23639)
  t401 = (v23640 | v23560)
  t402 = (v23649 * v23552)
  t403 = (v23656 + v23550)
  t404 = (v23710 * v23691)
  t405 = (v23716 - v23712)
  t406 = (v23691 - v23712)
  t407 = (v23712 + v10796)
  t408 = (v23785 * v23517)
  t409 = (v23791 + v23787)
  t410 = (v23793 * v9966)
  t411 = (v23816 + v9979)
  t412 = (v23826 * v23818)
  t413 = (v23832 - v23828)
  t414 = (v23818 - v23828)
  t415 = (v23870 + v23862)
  t416 = (v23508 | v17025)
  t417 = (v23995 * v23980)
  t418 = -(v24003)
  t419 = (v24015 + v24007)
  t420 = (v24007 - v24025)
  t421 = (v24037 + v24029)
  t422 = (v24039 * v17624)
  t423 = (v24029 - v24047)
  t424 = (v24059 + v24051)
  t425 = (v24081 + v24073)
  t426 = (v24003 + v23972)
  t427 = (v24095 + v24025)
  t428 = (v24103 + v24047)
  t429 = (v24135 + v24127)
  t430 = (v24137 + v23587)
  t431 = (v24272 ^ v24270)
  t432 = (v24274 * v24270)
  t433 = (v24285 >> 0x3c)
  t434 = (v24294 >> 0x20)
  t435 = (v24296 >> (zext<64>(extract<7:0>(v24287)) & 0x3f))
  t436 = (v24303 ^ v24281)
  t437 = (v24318 * v24270)
  t438 = (v24331 ^ v24329)
  t439 = (v24335 * v24329)
  t440 = (v24346 >> 0x3c)
  t441 = (v24355 >> 0x20)
  t442 = (v24357 >> (zext<64>(extract<7:0>(v24348)) & 0x3f))
  t443 = (v24364 ^ v24342)
  t444 = (v24371 * v24329)
  t445 = (v24325 ^ v24378)
  t446 = (v24391 ^ v24382)
  t447 = extract<63:56>(v2048)
  t448 = extract<55:48>(v2048)
  t449 = extract<47:40>(v2048)
  t450 = extract<39:32>(v2048)
  t451 = extract<31:24>(v2048)
  t452 = extract<23:16>(v2048)
  t453 = extract<15:8>(v2048)
  t454 = extract<63:56>(v2050)
  t455 = extract<55:48>(v2050)
  t456 = extract<47:40>(v2050)
  t457 = extract<39:32>(v2050)
  t458 = extract<31:24>(v2050)
  t459 = extract<23:16>(v2050)
  t460 = extract<15:8>(v2050)
  t461 = extract<63:56>(v2054)
  t462 = extract<55:48>(v2054)
  t463 = extract<47:40>(v2054)
  t464 = extract<39:32>(v2054)
  t465 = extract<31:24>(v2054)
  t466 = extract<23:16>(v2054)
  t467 = extract<15:8>(v2054)
  t468 = extract<63:56>(v2058)
  t469 = extract<55:48>(v2058)
  t470 = extract<47:40>(v2058)
  t471 = extract<39:32>(v2058)
  t472 = extract<31:24>(v2058)
  t473 = extract<23:16>(v2058)
  t474 = extract<15:8>(v2058)
  t475 = extract<63:56>(v2056)
  t476 = extract<55:48>(v2056)
  t477 = extract<47:40>(v2056)
  t478 = extract<39:32>(v2056)
  t479 = extract<31:24>(v2056)
  t480 = extract<23:16>(v2056)
  t481 = extract<15:8>(v2056)
  t482 = extract<63:56>(v2051)
  t483 = extract<55:48>(v2051)
  t484 = extract<47:40>(v2051)
  t485 = extract<39:32>(v2051)
  t486 = extract<31:24>(v2051)
  t487 = extract<23:16>(v2051)
  t488 = extract<15:8>(v2051)
  t489 = extract<63:56>(v2053)
  t490 = extract<55:48>(v2053)
  t491 = extract<47:40>(v2053)
  t492 = extract<39:32>(v2053)
  t493 = extract<31:24>(v2053)
  t494 = extract<23:16>(v2053)
  t495 = extract<15:8>(v2053)
  t496 = extract<63:56>(v2055)
  t497 = extract<55:48>(v2055)
  t498 = extract<47:40>(v2055)
  t499 = extract<39:32>(v2055)
  t500 = extract<31:24>(v2055)
  t501 = extract<23:16>(v2055)
  t502 = extract<15:8>(v2055)
  t503 = extract<63:56>(v2057)
  t504 = extract<55:48>(v2057)
  t505 = extract<47:40>(v2057)
  t506 = extract<39:32>(v2057)
  t507 = extract<31:24>(v2057)
  t508 = extract<23:16>(v2057)
  t509 = extract<15:8>(v2057)
  t510 = extract<63:56>(v2403)
  t511 = extract<55:48>(v2403)
  t512 = extract<47:40>(v2403)
  t513 = extract<39:32>(v2403)
  t514 = extract<31:24>(v2403)
  t515 = extract<23:16>(v2403)
  t516 = extract<15:8>(v2403)
  t517 = extract<63:56>(v2059)
  t518 = extract<55:48>(v2059)
  t519 = extract<47:40>(v2059)
  t520 = extract<39:32>(v2059)
  t521 = extract<31:24>(v2059)
  t522 = extract<23:16>(v2059)
  t523 = extract<15:8>(v2059)
  t524 = extract<63:56>(v2049)
  t525 = extract<55:48>(v2049)
  t526 = extract<47:40>(v2049)
  t527 = extract<39:32>(v2049)
  t528 = extract<31:24>(v2049)
  t529 = extract<23:16>(v2049)
  t530 = extract<15:8>(v2049)
  t531 = extract<63:56>(v3115)
  t532 = extract<55:48>(v3115)
  t533 = extract<47:40>(v3115)
  t534 = extract<39:32>(v3115)
  t535 = extract<31:24>(v3115)
  t536 = extract<23:16>(v3115)
  t537 = extract<15:8>(v3115)
  t538 = extract<63:56>(v3130)
  t539 = extract<55:48>(v3130)
  t540 = extract<47:40>(v3130)
  t541 = extract<39:32>(v3130)
  t542 = extract<31:24>(v3130)
  t543 = extract<23:16>(v3130)
  t544 = extract<15:8>(v3130)
  t545 = extract<63:56>(v3428)
  t546 = extract<55:48>(v3428)
  t547 = extract<47:40>(v3428)
  t548 = extract<39:32>(v3428)
  t549 = extract<31:24>(v3428)
  t550 = extract<23:16>(v3428)
  t551 = extract<15:8>(v3428)
  t552 = extract<63:56>(v3441)
  t553 = extract<55:48>(v3441)
  t554 = extract<47:40>(v3441)
  t555 = extract<39:32>(v3441)
  t556 = extract<31:24>(v3441)
  t557 = extract<23:16>(v3441)
  t558 = extract<15:8>(v3441)
  t559 = extract<63:56>(v3467)
  t560 = extract<55:48>(v3467)
  t561 = extract<47:40>(v3467)
  t562 = extract<39:32>(v3467)
  t563 = extract<31:24>(v3467)
  t564 = extract<23:16>(v3467)
  t565 = extract<15:8>(v3467)
  t566 = extract<63:56>(v3480)
  t567 = extract<55:48>(v3480)
  t568 = extract<47:40>(v3480)
  t569 = extract<39:32>(v3480)
  t570 = extract<31:24>(v3480)
  t571 = extract<23:16>(v3480)
  t572 = extract<15:8>(v3480)
  t573 = extract<63:56>(v3493)
  t574 = extract<55:48>(v3493)
  t575 = extract<47:40>(v3493)
  t576 = extract<39:32>(v3493)
  t577 = extract<31:24>(v3493)
  t578 = extract<23:16>(v3493)
  t579 = extract<15:8>(v3493)
  t580 = extract<63:56>(v3506)
  t581 = extract<55:48>(v3506)
  t582 = extract<47:40>(v3506)
  t583 = extract<39:32>(v3506)
  t584 = extract<31:24>(v3506)
  t585 = extract<23:16>(v3506)
  t586 = extract<15:8>(v3506)
  t587 = extract<63:56>(v3743)
  t588 = extract<55:48>(v3743)
  t589 = extract<47:40>(v3743)
  t590 = extract<39:32>(v3743)
  t591 = extract<31:24>(v3743)
  t592 = extract<23:16>(v3743)
  t593 = extract<15:8>(v3743)
  t594 = extract<63:56>(v3699)
  t595 = extract<55:48>(v3699)
  t596 = extract<47:40>(v3699)
  t597 = extract<39:32>(v3699)
  t598 = extract<31:24>(v3699)
  t599 = extract<23:16>(v3699)
  t600 = extract<15:8>(v3699)
  t601 = extract<63:56>(v3794)
  t602 = extract<55:48>(v3794)
  t603 = extract<47:40>(v3794)
  t604 = extract<39:32>(v3794)
  t605 = extract<31:24>(v3794)
  t606 = extract<23:16>(v3794)
  t607 = extract<15:8>(v3794)
  t608 = extract<63:56>(v3911)
  t609 = extract<55:48>(v3911)
  t610 = extract<47:40>(v3911)
  t611 = extract<39:32>(v3911)
  t612 = extract<31:24>(v3911)
  t613 = extract<23:16>(v3911)
  t614 = extract<15:8>(v3911)
  t615 = (extract<31:0>(v3931) & extract<31:0>(v3849))
  t616 = extract<63:56>(v3934)
  t617 = extract<55:48>(v3934)
  t618 = extract<47:40>(v3934)
  t619 = extract<39:32>(v3934)
  t620 = extract<31:24>(v3933)
  t621 = extract<23:16>(v3933)
  t622 = extract<15:8>(v3933)
  t623 = extract<31:0>(v4052)
  t624 = (v4056 ^ extract<31:0>(v4041))
  t625 = (v4059 ^ 0x99a4f166)
  t626 = (v4184 + 0xc1a93dbe)
  t627 = extract<31:0>((v4197 + v4192))
  t628 = (v4196 & 0x6f)
  t629 = (v4210 + v4210)
  t630 = (v4207 - v4218)
  t631 = extract<31:0>((0xffffffffc1a93dbe + v4185))
  t632 = extract<31:24>((0xffffffffc1a93dbe + v4185))
  t633 = extract<23:16>((0xffffffffc1a93dbe + v4185))
  t634 = extract<15:8>((0xffffffffc1a93dbe + v4185))
  t635 = (v4196 & 0x7fff)
  t636 = (v4207 & 0x7fff)
  t637 = (v4229 & 0x7fff)
  t638 = (v4238 >> 0xf)
  t639 = -(extract<15:0>(v4261))
  t640 = (extract<15:0>(v4261) - extract<15:0>(v4269))
  t641 = extract<31:24>(v4261)
  t642 = extract<23:16>(v4261)
  t643 = extract<15:8>(v4261)
  t644 = (v4296 + extract<31:0>(v4348))
  t645 = (v4261 >> 0xe)
  t646 = extract<31:0>((v4405 + (v4385 * 0x2)))
  t647 = extract<63:56>(v4385)
  t648 = extract<55:48>(v4385)
  t649 = extract<47:40>(v4385)
  t650 = extract<39:32>(v4385)
  t651 = extract<31:24>(v4376)
  t652 = extract<23:16>(v4376)
  t653 = extract<15:8>(v4376)
  t654 = (v4376 + extract<31:0>(v4374))
  t655 = (v4437 & 0x7fff)
  t656 = (v4376 & 0x7fff)
  t657 = (extract<15:0>(v4277) - extract<15:0>(v4269))
  t658 = extract<31:0>(v4479)
  t659 = (v4437 - v4481)
  t660 = (0x7fff & v4490)
  t661 = (v4490 << 0xf)
  t662 = (v4507 | v4277)
  t663 = (v4238 >> 0x1e)
  t664 = extract<31:0>(v4374)
  t665 = (v4549 & 0x7fff)
  t666 = (extract<15:0>(v4456) - extract<15:0>(v4448))
  t667 = -(extract<15:0>(v4456))
  t668 = (v4456 >> 0xe)
  t669 = extract<31:0>((v4610 + v4625))
  t670 = extract<63:56>(v4641)
  t671 = extract<55:48>(v4641)
  t672 = extract<47:40>(v4641)
  t673 = extract<39:32>(v4641)
  t674 = extract<31:24>((v4610 + v4625))
  t675 = extract<23:16>((v4610 + v4625))
  t676 = extract<15:8>((v4610 + v4625))
  t677 = (v4640 + v4640)
  t678 = (extract<15:0>(v4499) - extract<15:0>(v4448))
  t679 = (v4481 & 0x7fff)
  t680 = (((extract<7:0>(v4534) + (((((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0) & ((v4606 == 1) ? 0x1 : 0x0)) | (((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0))) + ((((~(v4576) & ~(v4580)) == 1) ? 0x1 : 0x0) | ((((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0) & ((v4563 == 1) ? 0x1 : 0x0)))) - (((((~(v4473) & ~(v4477)) == 1) ? 0x1 : 0x0) & ((v4699 == 1) ? 0x1 : 0x0)) | (((~(v4686) & ~(v4690)) == 1) ? 0x1 : 0x0)))
  t681 = zext<?>(v4757)
  t682 = (v4758 << 0x1e)
  t683 = (v4515 & 0x3fffffff)
  t684 = (v4771 | v4761)
  t685 = extract<31:24>(v4779)
  t686 = extract<23:16>(v4779)
  t687 = extract<15:8>(v4779)
  t688 = extract<7:0>(v4779)
  t689 = extract<31:0>((v5136 + v5149))
  t690 = (v5151 & 0x3fffffff)
  t691 = (v5162 + 0x10)
  t692 = (v5165 & 0x3fffffff)
  t693 = (0x400 - v5154)
  t694 = (extract<31:0>(v5184) + extract<31:0>(v5228))
  t695 = (0x18000 + v5230)
  t696 = (v5239 & 0x3fffffff)
  t697 = (v5174 - 0x10)
  t698 = (v5239 + extract<31:0>(v5273))
  t699 = (0x18000 - v5250)
  t700 = (v5230 & 0x3fffffff)
  t701 = (v5275 & 0x3fffffff)
  t702 = (((((v5267 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5318)) + (((((~(v5222) & ~(v5226)) == 1) ? 0x1 : 0x0) & ((v5341 == 1) ? 0x1 : 0x0)) | (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0)))
  t703 = zext<?>(v5410)
  t704 = extract<63:56>(v5861)
  t705 = extract<55:48>(v5861)
  t706 = extract<47:40>(v5861)
  t707 = extract<39:32>(v5861)
  t708 = extract<31:24>(v5861)
  t709 = extract<23:16>(v5861)
  t710 = extract<15:8>(v5861)
  t711 = (v5956 - v5963)
  t712 = (extract<31:0>(v5975) & extract<31:0>(v5903))
  t713 = extract<63:56>(v5978)
  t714 = extract<55:48>(v5978)
  t715 = extract<47:40>(v5978)
  t716 = extract<39:32>(v5978)
  t717 = extract<31:24>(v5977)
  t718 = extract<23:16>(v5977)
  t719 = extract<15:8>(v5977)
  t720 = extract<63:56>(v6684)
  t721 = extract<55:48>(v6684)
  t722 = extract<47:40>(v6684)
  t723 = extract<39:32>(v6684)
  t724 = extract<31:24>(v6684)
  t725 = extract<23:16>(v6684)
  t726 = extract<15:8>(v6684)
  t727 = extract<63:56>(v7261)
  t728 = extract<55:48>(v7261)
  t729 = extract<47:40>(v7261)
  t730 = extract<39:32>(v7261)
  t731 = extract<31:24>(v7261)
  t732 = extract<23:16>(v7261)
  t733 = extract<15:8>(v7261)
  t734 = extract<63:56>(v7269)
  t735 = extract<55:48>(v7269)
  t736 = extract<47:40>(v7269)
  t737 = extract<39:32>(v7269)
  t738 = extract<31:24>(v7269)
  t739 = extract<23:16>(v7269)
  t740 = extract<15:8>(v7269)
  t741 = (((v7440 == 0) ? 0x1 : 0x0) | 0x1)
  t742 = zext<?>(v7477)
  t743 = extract<63:56>(v7492)
  t744 = extract<55:48>(v7492)
  t745 = extract<47:40>(v7492)
  t746 = extract<39:32>(v7492)
  t747 = extract<31:24>(v7492)
  t748 = extract<23:16>(v7492)
  t749 = extract<15:8>(v7492)
  t750 = extract<63:56>(v7558)
  t751 = extract<55:48>(v7558)
  t752 = extract<47:40>(v7558)
  t753 = extract<39:32>(v7558)
  t754 = extract<31:24>(v7558)
  t755 = extract<23:16>(v7558)
  t756 = extract<15:8>(v7558)
  t757 = (v4376 << 0xf)
  t758 = (v7587 + v4261)
  t759 = (v7595 & 0x3fffffff)
  t760 = zext<?>(v4651)
  t761 = (v7614 << 0x1e)
  t762 = (v7606 | v7617)
  t763 = extract<63:56>(v7969)
  t764 = extract<55:48>(v7969)
  t765 = extract<47:40>(v7969)
  t766 = extract<39:32>(v7969)
  t767 = extract<31:24>(v7969)
  t768 = extract<23:16>(v7969)
  t769 = extract<15:8>(v7969)
  t770 = extract<63:56>(v8074)
  t771 = extract<55:48>(v8074)
  t772 = extract<47:40>(v8074)
  t773 = extract<39:32>(v8074)
  t774 = extract<31:24>(v8074)
  t775 = extract<23:16>(v8074)
  t776 = extract<15:8>(v8074)
  t777 = (0xa57b1f25 - extract<31:0>(v8105))
  t778 = extract<31:0>(v8105)
  t779 = (0x143580e1 - v8244)
  t780 = (0xf57c1c3b - v8244)
  t781 = (0x53e9175d - v8244)
  t782 = (v8275 + 0x9464315)
  t783 = extract<31:24>(v8105)
  t784 = extract<23:16>(v8105)
  t785 = extract<15:8>(v8105)
  t786 = (0x62dd6c35 - extract<31:0>(v8379))
  t787 = extract<31:0>(v8379)
  t788 = (0xa31964f7 - v8406)
  t789 = (0x43772f10 - v8406)
  t790 = (0xd8cb3af4 - v8406)
  t791 = extract<31:24>(v8379)
  t792 = extract<23:16>(v8379)
  t793 = extract<15:8>(v8379)
  t794 = extract<7:0>(v8379)
  t795 = extract<63:56>(v8786)
  t796 = extract<55:48>(v8786)
  t797 = extract<47:40>(v8786)
  t798 = extract<39:32>(v8786)
  t799 = extract<31:24>(v8786)
  t800 = extract<23:16>(v8786)
  t801 = extract<15:8>(v8786)
  t802 = extract<63:56>(v8762)
  t803 = extract<55:48>(v8762)
  t804 = extract<47:40>(v8762)
  t805 = extract<39:32>(v8762)
  t806 = extract<31:24>(v8762)
  t807 = extract<23:16>(v8762)
  t808 = extract<15:8>(v8762)
  t809 = extract<63:56>(v8770)
  t810 = extract<55:48>(v8770)
  t811 = extract<47:40>(v8770)
  t812 = extract<31:24>(v8770)
  t813 = extract<23:16>(v8770)
  t814 = extract<15:8>(v8770)
  t815 = extract<63:56>(v8802)
  t816 = extract<55:48>(v8802)
  t817 = extract<47:40>(v8802)
  t818 = extract<39:32>(v8802)
  t819 = extract<31:24>(v8802)
  t820 = extract<23:16>(v8802)
  t821 = extract<15:8>(v8802)
  t822 = extract<63:56>(v8800)
  t823 = extract<55:48>(v8800)
  t824 = extract<47:40>(v8800)
  t825 = extract<39:32>(v8800)
  t826 = extract<31:24>(v8800)
  t827 = extract<23:16>(v8800)
  t828 = extract<15:8>(v8800)
  t829 = extract<63:56>(v8959)
  t830 = extract<55:48>(v8959)
  t831 = extract<47:40>(v8959)
  t832 = extract<39:32>(v8959)
  t833 = extract<31:24>(v8959)
  t834 = extract<23:16>(v8959)
  t835 = extract<15:8>(v8959)
  t836 = extract<63:56>(v8956)
  t837 = extract<55:48>(v8956)
  t838 = extract<47:40>(v8956)
  t839 = extract<39:32>(v8956)
  t840 = extract<31:24>(v8956)
  t841 = extract<23:16>(v8956)
  t842 = extract<15:8>(v8956)
  t843 = extract<63:56>(v8950)
  t844 = extract<55:48>(v8950)
  t845 = extract<47:40>(v8950)
  t846 = extract<39:32>(v8950)
  t847 = extract<31:24>(v8950)
  t848 = extract<23:16>(v8950)
  t849 = extract<15:8>(v8950)
  t850 = extract<63:56>(v8780)
  t851 = extract<55:48>(v8780)
  t852 = extract<47:40>(v8780)
  t853 = extract<39:32>(v8780)
  t854 = extract<31:24>(v8780)
  t855 = extract<23:16>(v8780)
  t856 = extract<15:8>(v8780)
  t857 = extract<63:56>(v8784)
  t858 = extract<55:48>(v8784)
  t859 = extract<47:40>(v8784)
  t860 = extract<39:32>(v8784)
  t861 = extract<31:24>(v8784)
  t862 = extract<23:16>(v8784)
  t863 = extract<15:8>(v8784)
  t864 = extract<63:56>(v8962)
  t865 = extract<55:48>(v8962)
  t866 = extract<47:40>(v8962)
  t867 = extract<39:32>(v8962)
  t868 = extract<31:24>(v8962)
  t869 = extract<23:16>(v8962)
  t870 = extract<15:8>(v8962)
  t871 = extract<63:56>(v8792)
  t872 = extract<55:48>(v8792)
  t873 = extract<47:40>(v8792)
  t874 = extract<39:32>(v8792)
  t875 = extract<31:24>(v8792)
  t876 = extract<23:16>(v8792)
  t877 = extract<15:8>(v8792)
  t878 = extract<63:56>(v9310)
  t879 = extract<55:48>(v9310)
  t880 = extract<47:40>(v9310)
  t881 = extract<39:32>(v9310)
  t882 = extract<31:24>(v9310)
  t883 = extract<23:16>(v9310)
  t884 = extract<15:8>(v9310)
  t885 = extract<63:56>(v8953)
  t886 = extract<55:48>(v8953)
  t887 = extract<47:40>(v8953)
  t888 = extract<39:32>(v8953)
  t889 = extract<31:24>(v8953)
  t890 = extract<23:16>(v8953)
  t891 = extract<15:8>(v8953)
  t892 = extract<63:56>(v8806)
  t893 = extract<55:48>(v8806)
  t894 = extract<47:40>(v8806)
  t895 = extract<39:32>(v8806)
  t896 = extract<31:24>(v8806)
  t897 = extract<23:16>(v8806)
  t898 = extract<15:8>(v8806)
  t899 = extract<63:56>(v9725)
  t900 = extract<55:48>(v9725)
  t901 = extract<47:40>(v9725)
  t902 = extract<39:32>(v9725)
  t903 = extract<31:24>(v9725)
  t904 = extract<23:16>(v9725)
  t905 = extract<15:8>(v9725)
  t906 = extract<63:56>(v9927)
  t907 = extract<55:48>(v9927)
  t908 = extract<47:40>(v9927)
  t909 = extract<39:32>(v9927)
  t910 = extract<31:24>(v9927)
  t911 = extract<23:16>(v9927)
  t912 = extract<15:8>(v9927)
  t913 = extract<63:56>(v9940)
  t914 = extract<55:48>(v9940)
  t915 = extract<47:40>(v9940)
  t916 = extract<39:32>(v9940)
  t917 = extract<31:24>(v9940)
  t918 = extract<23:16>(v9940)
  t919 = extract<15:8>(v9940)
  t920 = extract<63:56>(v9966)
  t921 = extract<55:48>(v9966)
  t922 = extract<47:40>(v9966)
  t923 = extract<39:32>(v9966)
  t924 = extract<31:24>(v9966)
  t925 = extract<23:16>(v9966)
  t926 = extract<15:8>(v9966)
  t927 = extract<63:56>(v9979)
  t928 = extract<55:48>(v9979)
  t929 = extract<47:40>(v9979)
  t930 = extract<39:32>(v9979)
  t931 = extract<31:24>(v9979)
  t932 = extract<23:16>(v9979)
  t933 = extract<15:8>(v9979)
  t934 = extract<63:56>(v17057)
  t935 = extract<55:48>(v17057)
  t936 = extract<47:40>(v17057)
  t937 = extract<39:32>(v17057)
  t938 = extract<31:24>(v17057)
  t939 = extract<23:16>(v17057)
  t940 = extract<15:8>(v17057)
  t941 = extract<63:56>(v17151)
  t942 = extract<55:48>(v17151)
  t943 = extract<47:40>(v17151)
  t944 = extract<39:32>(v17151)
  t945 = extract<31:24>(v17151)
  t946 = extract<23:16>(v17151)
  t947 = extract<15:8>(v17151)
  t948 = (0x1 & ((v17062 == 1) ? 0x1 : 0x0))
  t949 = zext<?>(v17213)
  t950 = (extract<31:0>(v17171) & v17214)
  t951 = extract<63:56>(v17218)
  t952 = extract<55:48>(v17218)
  t953 = extract<47:40>(v17218)
  t954 = extract<39:32>(v17218)
  t955 = extract<31:24>(v17217)
  t956 = extract<23:16>(v17217)
  t957 = extract<15:8>(v17217)
  t958 = (extract<31:0>(v17621) & 0x1)
  t959 = extract<63:56>(v17624)
  t960 = extract<55:48>(v17624)
  t961 = extract<47:40>(v17624)
  t962 = extract<39:32>(v17624)
  t963 = extract<31:24>(v17623)
  t964 = extract<23:16>(v17623)
  t965 = extract<15:8>(v17623)
  t966 = extract<63:56>(v18221)
  t967 = extract<55:48>(v18221)
  t968 = extract<47:40>(v18221)
  t969 = extract<39:32>(v18221)
  t970 = extract<31:24>(v18221)
  t971 = extract<23:16>(v18221)
  t972 = extract<15:8>(v18221)
  t973 = extract<63:56>(v20708)
  t974 = extract<55:48>(v20708)
  t975 = extract<47:40>(v20708)
  t976 = extract<39:32>(v20708)
  t977 = extract<31:24>(v20708)
  t978 = extract<23:16>(v20708)
  t979 = extract<15:8>(v20708)
  t980 = extract<63:56>(v20733)
  t981 = extract<55:48>(v20733)
  t982 = extract<47:40>(v20733)
  t983 = extract<39:32>(v20733)
  t984 = extract<31:24>(v20733)
  t985 = extract<23:16>(v20733)
  t986 = extract<15:8>(v20733)
  t987 = extract<63:56>(v20772)
  t988 = extract<55:48>(v20772)
  t989 = extract<47:40>(v20772)
  t990 = extract<39:32>(v20772)
  t991 = extract<31:24>(v20772)
  t992 = extract<23:16>(v20772)
  t993 = extract<15:8>(v20772)
  t994 = extract<63:56>((v20279 + v20772))
  t995 = extract<55:48>((v20279 + v20772))
  t996 = extract<47:40>((v20279 + v20772))
  t997 = extract<39:32>((v20279 + v20772))
  t998 = extract<31:24>((v20279 + v20772))
  t999 = extract<23:16>((v20279 + v20772))
  t1000 = extract<15:8>((v20279 + v20772))
  t1001 = extract<63:56>(v23587)
  t1002 = extract<55:48>(v23587)
  t1003 = extract<47:40>(v23587)
  t1004 = extract<39:32>(v23587)
  t1005 = extract<31:24>(v23587)
  t1006 = extract<23:16>(v23587)
  t1007 = extract<15:8>(v23587)
  t1008 = extract<63:56>(v23478)
  t1009 = extract<55:48>(v23478)
  t1010 = extract<47:40>(v23478)
  t1011 = extract<39:32>(v23478)
  t1012 = extract<31:24>(v23478)
  t1013 = extract<23:16>(v23478)
  t1014 = extract<15:8>(v23478)
  t1015 = extract<63:56>(v23540)
  t1016 = extract<55:48>(v23540)
  t1017 = extract<47:40>(v23540)
  t1018 = extract<39:32>(v23540)
  t1019 = extract<31:24>(v23540)
  t1020 = extract<23:16>(v23540)
  t1021 = extract<15:8>(v23540)
  t1022 = (((v23583 == 0) ? 0x1 : 0x0) & 0x88)
  t1023 = zext<?>(v23638)
  t1024 = extract<63:56>(v23660)
  t1025 = extract<55:48>(v23660)
  t1026 = extract<47:40>(v23660)
  t1027 = extract<39:32>(v23660)
  t1028 = extract<31:24>(v23660)
  t1029 = extract<23:16>(v23660)
  t1030 = extract<15:8>(v23660)
  t1031 = extract<63:56>(v23766)
  t1032 = extract<55:48>(v23766)
  t1033 = extract<47:40>(v23766)
  t1034 = extract<39:32>(v23766)
  t1035 = extract<31:24>(v23766)
  t1036 = extract<23:16>(v23766)
  t1037 = extract<15:8>(v23766)
  t1038 = extract<63:56>(v23801)
  t1039 = extract<55:48>(v23801)
  t1040 = extract<47:40>(v23801)
  t1041 = extract<39:32>(v23801)
  t1042 = extract<31:24>(v23801)
  t1043 = extract<23:16>(v23801)
  t1044 = extract<15:8>(v23801)
  t1045 = extract<63:56>(v23884)
  t1046 = extract<55:48>(v23884)
  t1047 = extract<47:40>(v23884)
  t1048 = extract<39:32>(v23884)
  t1049 = extract<31:24>(v23884)
  t1050 = extract<23:16>(v23884)
  t1051 = extract<15:8>(v23884)
  t1052 = extract<63:56>(v24161)
  t1053 = extract<55:48>(v24161)
  t1054 = extract<47:40>(v24161)
  t1055 = extract<39:32>(v24161)
  t1056 = extract<31:24>(v24161)
  t1057 = extract<23:16>(v24161)
  t1058 = extract<15:8>(v24161)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14130aeff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424dad7e: mov rbp, rsp
    rbp = v2770;

    // 0x1424dad88: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1424dad90: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1424dad9f: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1424daddf: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1424dadf6: mov rcx, r8
    rcx = v2894;

    // 0x1424dadf9: mov r14, r8
    r14 = v2894;

    // 0x1424dae10: add r8, rax
    r8 = v2875;

    // 0x1424dae53: mov rdx, rcx
    rdx = v2988;

    // 0x1424dae75: mov r10, rdi
    r10 = v3007;

    // 0x1424daea2: add rax, rcx
    rax = v3064;

    // 0x1424daeb2: mov rdi, rsi
    rdi = v2807;

    // 0x1424daec0: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1424daed9: imul r11, rsi
    r11 = t1;

    // 0x1424daefe: add r10, r11
    r10 = t2;

    // 0x1424daf31: mov r13, r12
    r13 = v2673;

    // 0x1424daf9a: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1424dafa5: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x1424dafb0: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x1424dafc3: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x1424dafcb: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x1424dafd9: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x1424dafe7: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x1424db01f: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x1424db037: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3130;

    // 0x1424db03e: mov r10, rsi
    r10 = v3580;

    // 0x1424db041: xor r10, r9
    r10 = t3;

    // 0x1424db044: imul r10, r9
    r10 = t4;

    // 0x1424db048: mov rcx, r10
    rcx = v3591;

    // 0x1424db04b: shr rcx, 0x3c
    rcx = t5;

    // 0x1424db04f: mov rax, r10
    rax = v3591;

    // 0x1424db052: shr rax, 0x20
    rax = t6;

    // 0x1424db056: shr rax, cl
    rax = t7;

    // 0x1424db066: xor rax, r10
    rax = t8;

    // 0x1424db069: imul rax, r9
    rax = t9;

    // 0x1424db077: mov r9, rsi
    r9 = v3580;

    // 0x1424db07a: xor r9, r8
    r9 = t10;

    // 0x1424db07d: imul r9, r8
    r9 = t11;

    // 0x1424db081: mov rcx, r9
    rcx = v3652;

    // 0x1424db084: shr rcx, 0x3c
    rcx = t12;

    // 0x1424db088: mov r10, r9
    r10 = v3652;

    // 0x1424db08b: shr r10, 0x20
    r10 = t13;

    // 0x1424db08f: shr r10, cl
    r10 = t14;

    // 0x1424db092: xor r10, r9
    r10 = t15;

    // 0x1424db095: imul r10, r8
    r10 = t16;

    // 0x1424db099: xor rax, r10
    rax = t17;

    // 0x1424db09c: mov rbx, r10
    rbx = v3688;

    // 0x1424db0a9: mov r9, rsi
    r9 = v3580;

    // 0x1424db0ac: xor r9, r8
    r9 = t18;

    // 0x1424db0af: imul r9, r8
    r9 = t19;

    // 0x1424db0b3: mov rcx, r9
    rcx = v3712;

    // 0x1424db0b6: shr rcx, 0x3c
    rcx = t20;

    // 0x1424db0ba: mov r10, r9
    r10 = v3712;

    // 0x1424db0bd: shr r10, 0x20
    r10 = t21;

    // 0x1424db0c1: shr r10, cl
    r10 = t22;

    // 0x1424db0ce: xor rcx, rax
    rcx = t23;

    // 0x1424db0d1: mov r11, rcx
    r11 = v3743;

    // 0x1424db0db: xor r10, r9
    r10 = t24;

    // 0x1424db0de: imul r10, r8
    r10 = t25;

    // 0x1424db0e2: xor r10, rbx
    r10 = t26;

    // 0x1424db0f3: xor rcx, r10
    rcx = t27;

    // 0x1424db0fd: mov rax, rdi
    rax = v3547;

    // 0x1424db103: mov rdi, rax
    rdi = v3814;

    // 0x1424db10f: or rcx, r11
    rcx = t28;

    // 0x1424db112: sete al
    rax = t29;

    // 0x1424db11f: mov r9, rsi
    r9 = v3580;

    // 0x1424db122: xor r9, r8
    r9 = t30;

    // 0x1424db125: imul r9, r8
    r9 = t31;

    // 0x1424db129: mov rcx, r9
    rcx = v3862;

    // 0x1424db12c: shr rcx, 0x3c
    rcx = t32;

    // 0x1424db130: mov r10, r9
    r10 = v3862;

    // 0x1424db133: shr r10, 0x20
    r10 = t33;

    // 0x1424db137: shr r10, cl
    r10 = t34;

    // 0x1424db13a: xor r10, r9
    r10 = t35;

    // 0x1424db13d: imul r10, r8
    r10 = t36;

    // 0x1424db141: xor r10, rbx
    r10 = t37;

    // 0x1424db14e: xor rcx, r10
    rcx = t38;

    // 0x1424db15d: sete cl
    rcx = t39;

    // 0x1424db160: and ecx, eax
    rcx = t40;

    // 0x1424db162: mov r15, rcx
    r15 = v3934;

    // 0x1424db173: mov r11, rsi
    r11 = v3580;

    // 0x1424db176: mov r9, rsi
    r9 = v3580;

    // 0x1424db179: xor r9, rax
    r9 = t41;

    // 0x1424db17c: imul r9, rax
    r9 = t42;

    // 0x1424db180: mov rcx, r9
    rcx = v3967;

    // 0x1424db183: shr rcx, 0x3c
    rcx = t43;

    // 0x1424db187: mov r8, r9
    r8 = v3967;

    // 0x1424db18a: shr r8, 0x20
    r8 = t44;

    // 0x1424db18e: shr r8, cl
    r8 = t45;

    // 0x1424db19b: xor r11, r10
    r11 = t46;

    // 0x1424db19e: imul r11, r10
    r11 = t47;

    // 0x1424db1a2: mov rcx, r11
    rcx = v4005;

    // 0x1424db1a5: shr rcx, 0x3c
    rcx = t48;

    // 0x1424db1a9: mov rbx, r11
    rbx = v4005;

    // 0x1424db1ac: shr rbx, 0x20
    rbx = t49;

    // 0x1424db1b0: shr rbx, cl
    rbx = t50;

    // 0x1424db1b3: xor r8, r9
    r8 = t51;

    // 0x1424db1b6: imul r8, rax
    r8 = t52;

    // 0x1424db1ba: xor rbx, r11
    rbx = t53;

    // 0x1424db1bd: imul rbx, r10
    rbx = t54;

    // 0x1424db1c1: mov eax, ebx
    rax = t55;

    // 0x1424db1c3: xor eax, r8d
    rax = t56;

    // 0x1424db1c6: xor rbx, r8
    rbx = t57;

    // 0x1424db1d3: xor r8, rbx
    r8 = t58;

    // 0x1424db1e0: add rcx, r8
    rcx = t59;

    // 0x1424db1e3: mov r8, rcx
    r8 = v4085;

    // 0x1424db1eb: and r8, rsi
    r8 = t60;

    // 0x1424db1f3: mov r9, qword ptr [rbp - 0x10]
    r9 = v3044;

    // 0x1424db1fb: shr rcx, 0x13
    rcx = t61;

    // 0x1424db1ff: and rcx, rsi
    rcx = t62;

    // 0x1424db209: add rcx, r9
    rcx = v4110;

    // 0x1424db210: add rcx, r8
    rcx = v4104;

    // 0x1424db213: imul r14, r15
    r14 = t63;

    // 0x1424db217: add r14, rdi
    r14 = t64;

    // 0x1424db226: xor eax, 0x99a4f166
    rax = t65;

    // 0x1424db22f: lea edx, [rcx + rax]
    rdx = t65;

    // 0x1424db232: add edx, 0xc1a93dbe
    rdx = t66;

    // 0x1424db238: mov esi, edx
    rsi = t66;

    // 0x1424db23a: lea r15d, [rdx + r11]
    r15 = t67;

    // 0x1424db23e: and edx, r11d
    rdx = t68;

    // 0x1424db241: add edx, edx
    rdx = t69;

    // 0x1424db243: mov r10d, r15d
    r10 = t67;

    // 0x1424db246: sub r15d, edx
    r15 = t70;

    // 0x1424db249: lea r13d, [rax - 0x3e56c242]
    r13 = t71;

    // 0x1424db25d: mov edx, esi
    rdx = t66;

    // 0x1424db25f: and edx, edi
    rdx = t72;

    // 0x1424db261: and r10d, edi
    r10 = t73;

    // 0x1424db264: and r15d, edi
    r15 = t74;

    // 0x1424db273: shr r13d, 0xf
    r13 = t75;

    // 0x1424db27e: mov r12, rsi
    r12 = v4306;

    // 0x1424db28d: mov eax, edx
    rax = t72;

    // 0x1424db28f: seta r9b
    r9 = t76;

    // 0x1424db299: mov ebx, eax
    rbx = t72;

    // 0x1424db2a1: seta dl
    rdx = t77;

    // 0x1424db2a4: add r13d, r9d
    r13 = t78;

    // 0x1424db2a7: add r12d, r13d
    r12 = t78;

    // 0x1424db2b0: mov r8d, ebx
    r8 = t72;

    // 0x1424db2b3: shr r8d, 0xe
    r8 = t79;

    // 0x1424db2b7: lea ebx, [r8 + r12*2]
    rbx = t80;

    // 0x1424db2bd: mov rax, r12
    rax = v4385;

    // 0x1424db2c7: lea esi, [r12 + rdi]
    rsi = t78;

    // 0x1424db2cb: add esi, edx
    rsi = t81;

    // 0x1424db2cd: mov r12d, esi
    r12 = t81;

    // 0x1424db2d0: and r12d, r14d
    r12 = t82;

    // 0x1424db2d3: and eax, r14d
    rax = t83;

    // 0x1424db2dd: seta r8b
    r8 = t84;

    // 0x1424db2e1: add ebx, r8d
    rbx = t85;

    // 0x1424db2e4: sub esi, ebx
    rsi = t86;

    // 0x1424db2e6: and r14d, esi
    r14 = t87;

    // 0x1424db2e9: shl esi, 0xf
    rsi = t88;

    // 0x1424db2ec: or esi, r15d
    rsi = t89;

    // 0x1424db2f6: mov r10d, dword ptr [rbp - 0x28]
    r10 = t71;

    // 0x1424db2fa: shr r10d, 0x1e
    r10 = t90;

    // 0x1424db302: add edi, edx
    rdi = t91;

    // 0x1424db30a: sete dil
    rdi = t92;

    // 0x1424db30e: and dl, dil
    rdx = t93;

    // 0x1424db315: seta dil
    rdi = t94;

    // 0x1424db319: or dil, dl
    rdi = t95;

    // 0x1424db320: seta dl
    rdx = t96;

    // 0x1424db32a: sete r13b
    r13 = t97;

    // 0x1424db32e: add cl, r10b
    rcx = t98;

    // 0x1424db331: and r9b, r13b
    r9 = t99;

    // 0x1424db334: or r9b, dl
    r9 = t100;

    // 0x1424db337: shr eax, 0xe
    rax = t101;

    // 0x1424db33a: lea edx, [rcx + r9]
    rdx = t102;

    // 0x1424db345: add edx, edx
    rdx = t103;

    // 0x1424db347: or al, dl
    rax = t104;

    // 0x1424db34d: and al, r11b
    rax = t105;

    // 0x1424db354: seta dl
    rdx = t106;

    // 0x1424db35d: sete bl
    rbx = t107;

    // 0x1424db360: and r8b, bl
    r8 = t108;

    // 0x1424db363: or r8b, dl
    r8 = t109;

    // 0x1424db366: add r8b, al
    r8 = t109;

    // 0x1424db369: add cl, r15b
    rcx = t98;

    // 0x1424db36c: add cl, r9b
    rcx = t110;

    // 0x1424db36f: add cl, dil
    rcx = t111;

    // 0x1424db372: sub cl, r8b
    rcx = t112;

    // 0x1424db375: movzx eax, cl
    rax = t113;

    // 0x1424db378: shl eax, 0x1e
    rax = t114;

    // 0x1424db380: and esi, ecx
    rsi = t115;

    // 0x1424db382: or esi, eax
    rsi = t116;

    // 0x1424db395: mov rsi, rax
    rsi = v4794;

    // 0x1424db398: xor rsi, rdx
    rsi = v4796;

    // 0x1424db39f: mov rcx, rsi
    rcx = v4807;

    // 0x1424db3a6: mov rdi, rsi
    rdi = v4807;

    // 0x1424db3bd: mov r8, rax
    r8 = v4794;

    // 0x1424db3c0: xor r8, rsi
    r8 = v4843;

    // 0x1424db3c7: mov rcx, r8
    rcx = v4854;

    // 0x1424db3ce: mov r9, r8
    r9 = v4854;

    // 0x1424db404: mov r8, rax
    r8 = v4794;

    // 0x1424db40b: xor r8, rsi
    r8 = v4921;

    // 0x1424db412: mov rcx, r8
    rcx = v4943;

    // 0x1424db419: mov r9, r8
    r9 = v4943;

    // 0x1424db445: sete bl
    rbx = t117;

    // 0x1424db452: mov r8, rax
    r8 = v4794;

    // 0x1424db455: xor r8, rsi
    r8 = v5017;

    // 0x1424db45c: mov rcx, r8
    rcx = v5028;

    // 0x1424db463: mov r9, r8
    r9 = v5028;

    // 0x1424db474: and bl, dl
    rbx = t117;

    // 0x1424db4ab: mov r11, qword ptr [rbp - 0x48]
    r11 = v3454;

    // 0x1424db4b9: mov r13, qword ptr [rbp - 0x50]
    r13 = v3467;

    // 0x1424db4bd: lea r10d, [r11 + r13]
    r10 = t118;

    // 0x1424db4c1: and r10d, edx
    r10 = t119;

    // 0x1424db4c4: lea ecx, [r11 + r13]
    rcx = t120;

    // 0x1424db4c8: add ecx, 0x10
    rcx = t121;

    // 0x1424db4cb: and ecx, edx
    rcx = t122;

    // 0x1424db4cd: mov r9, r13
    r9 = v5149;

    // 0x1424db4d0: shr r9, 0x1e
    r9 = t123;

    // 0x1424db4d4: mov r8, r11
    r8 = v5136;

    // 0x1424db4d7: mov r14, r11
    r14 = v5136;

    // 0x1424db4ef: seta dl
    rdx = t124;

    // 0x1424db4f2: add r9d, edx
    r9 = t125;

    // 0x1424db4f5: add r8d, r9d
    r8 = t126;

    // 0x1424db4f8: mov r10d, r8d
    r10 = t126;

    // 0x1424db4fb: and r10d, r11d
    r10 = t127;

    // 0x1424db503: setb sil
    rsi = t128;

    // 0x1424db507: add r8d, esi
    r8 = t129;

    // 0x1424db50a: mov r11, r8
    r11 = v5276;

    // 0x1424db50d: shl r11, 0x1e
    r11 = t130;

    // 0x1424db511: or rcx, r11
    rcx = t131;

    // 0x1424db514: mov r11, r14
    r11 = v5193;

    // 0x1424db51b: mov r14, r13
    r14 = v5149;

    // 0x1424db51e: shr r14, 0x3c
    r14 = t132;

    // 0x1424db522: add r14b, r11b
    r14 = v5311;

    // 0x1424db528: seta bl
    rbx = t133;

    // 0x1424db532: sete r9b
    r9 = t134;

    // 0x1424db536: and dl, r9b
    rdx = t135;

    // 0x1424db539: or dl, bl
    rdx = t136;

    // 0x1424db542: sete bl
    rbx = t137;

    // 0x1424db545: and sil, bl
    rsi = t138;

    // 0x1424db548: add sil, r14b
    rsi = t139;

    // 0x1424db54b: add sil, dl
    rsi = t140;

    // 0x1424db558: and r15, rcx
    r15 = t141;

    // 0x1424db562: sub r15, rax
    r15 = t142;

    // 0x1424db565: movzx ecx, sil
    rcx = t143;

    // 0x1424db569: shl rcx, 0x3c
    rcx = t144;

    // 0x1424db56d: add r15, rcx
    r15 = t145;

    // 0x1424db57a: mov r9, qword ptr [rbp - 0x60]
    r9 = v2807;

    // 0x1424db581: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3551;

    // 0x1424db5b2: imul r15, r12
    r15 = v5421;

    // 0x1424db5b6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3814;

    // 0x1424db5bd: add r15, rsi
    r15 = t146;

    // 0x1424db5c0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3934;

    // 0x1424db5c4: imul rax, rcx
    rax = t147;

    // 0x1424db5c8: add rax, rsi
    rax = t148;

    // 0x1424db5cb: imul r8, rcx
    r8 = t149;

    // 0x1424db5cf: add r8, rsi
    r8 = t150;

    // 0x1424db5d2: mov r12, r8
    r12 = v5519;

    // 0x1424db607: mov r10, r13
    r10 = v5149;

    // 0x1424db60a: xor r10, rsi
    r10 = t151;

    // 0x1424db60d: imul r10, rsi
    r10 = t152;

    // 0x1424db611: mov rcx, r10
    rcx = v5578;

    // 0x1424db614: shr rcx, 0x3c
    rcx = t153;

    // 0x1424db618: mov rdx, r10
    rdx = v5578;

    // 0x1424db61b: shr rdx, 0x20
    rdx = t154;

    // 0x1424db61f: shr rdx, cl
    rdx = t155;

    // 0x1424db62c: mov rbx, r13
    rbx = v5149;

    // 0x1424db62f: xor rbx, r11
    rbx = t156;

    // 0x1424db632: imul rbx, r11
    rbx = t157;

    // 0x1424db636: mov rcx, rbx
    rcx = v5618;

    // 0x1424db639: shr rcx, 0x3c
    rcx = t158;

    // 0x1424db63d: mov r8, rbx
    r8 = v5618;

    // 0x1424db640: shr r8, 0x20
    r8 = t159;

    // 0x1424db644: shr r8, cl
    r8 = t160;

    // 0x1424db647: xor rdx, r10
    rdx = t161;

    // 0x1424db64a: imul rdx, rsi
    rdx = t162;

    // 0x1424db64e: xor r8, rbx
    r8 = t163;

    // 0x1424db651: imul r8, r11
    r8 = t164;

    // 0x1424db655: mov r14, r8
    r14 = v5665;

    // 0x1424db662: mov r11, r13
    r11 = v5149;

    // 0x1424db665: xor r11, r10
    r11 = t165;

    // 0x1424db668: imul r11, r10
    r11 = t166;

    // 0x1424db66c: mov rcx, r11
    rcx = v5682;

    // 0x1424db66f: shr rcx, 0x3c
    rcx = t167;

    // 0x1424db673: mov rsi, r11
    rsi = v5682;

    // 0x1424db676: shr rsi, 0x20
    rsi = t168;

    // 0x1424db67a: shr rsi, cl
    rsi = t169;

    // 0x1424db67d: xor rsi, r11
    rsi = t170;

    // 0x1424db680: imul rsi, r10
    rsi = t171;

    // 0x1424db684: xor rsi, rdx
    rsi = t172;

    // 0x1424db691: mov r11, r13
    r11 = v5149;

    // 0x1424db694: xor r11, r10
    r11 = t173;

    // 0x1424db697: imul r11, r10
    r11 = t174;

    // 0x1424db69b: mov rcx, r11
    rcx = v5740;

    // 0x1424db69e: shr rcx, 0x3c
    rcx = t175;

    // 0x1424db6a2: mov rbx, r11
    rbx = v5740;

    // 0x1424db6a5: shr rbx, 0x20
    rbx = t176;

    // 0x1424db6a9: shr rbx, cl
    rbx = t177;

    // 0x1424db6b6: xor rcx, rsi
    rcx = t178;

    // 0x1424db6b9: xor rbx, r11
    rbx = t179;

    // 0x1424db6bc: imul rbx, r10
    rbx = t180;

    // 0x1424db6c0: xor rbx, rdx
    rbx = t181;

    // 0x1424db6cd: xor r10, rbx
    r10 = t182;

    // 0x1424db6d0: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2849;

    // 0x1424db6db: sub rax, r15
    rax = v5507;

    // 0x1424db6e2: add r15, rsi
    r15 = v5819;

    // 0x1424db6e5: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2988;

    // 0x1424db6fc: xor r14, rdx
    r14 = t183;

    // 0x1424db710: add r11, r14
    r11 = t184;

    // 0x1424db715: or r10, rcx
    r10 = t185;

    // 0x1424db718: sete sil
    rsi = t186;

    // 0x1424db726: mov r14, r13
    r14 = v5149;

    // 0x1424db729: xor r14, r10
    r14 = t187;

    // 0x1424db72c: imul r14, r10
    r14 = t188;

    // 0x1424db730: mov rcx, r14
    rcx = v5916;

    // 0x1424db733: shr rcx, 0x3c
    rcx = t189;

    // 0x1424db737: mov rbx, r14
    rbx = v5916;

    // 0x1424db73a: shr rbx, 0x20
    rbx = t190;

    // 0x1424db73e: shr rbx, cl
    rbx = t191;

    // 0x1424db741: xor rbx, r14
    rbx = t192;

    // 0x1424db744: imul rbx, r10
    rbx = t193;

    // 0x1424db748: xor rbx, rdx
    rbx = t194;

    // 0x1424db75d: sete cl
    rcx = t195;

    // 0x1424db760: and ecx, esi
    rcx = t196;

    // 0x1424db762: mov r13, rcx
    r13 = v5978;

    // 0x1424db773: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2862;

    // 0x1424db777: mov rbx, rsi
    rbx = v6000;

    // 0x1424db77a: xor rbx, rdx
    rbx = v5998;

    // 0x1424db781: mov rcx, rbx
    rcx = v6011;

    // 0x1424db788: mov r10, rbx
    r10 = v6011;

    // 0x1424db79c: mov r12, rsi
    r12 = v6000;

    // 0x1424db79f: mov rax, rsi
    rax = v6000;

    // 0x1424db7a2: xor r12, r14
    r12 = v6040;

    // 0x1424db7a9: mov rcx, r12
    rcx = v6053;

    // 0x1424db7b0: mov rsi, r12
    rsi = v6053;

    // 0x1424db7c8: imul r11, r13
    r11 = t197;

    // 0x1424db7e3: sub rdx, r11
    rdx = t198;

    // 0x1424db80f: mov rbx, rax
    rbx = v6044;

    // 0x1424db812: xor rbx, r10
    rbx = v6177;

    // 0x1424db819: mov rcx, rbx
    rcx = v6188;

    // 0x1424db820: mov r14, rbx
    r14 = v6188;

    // 0x1424db862: mov r10, rax
    r10 = v6044;

    // 0x1424db865: mov r14, rax
    r14 = v6044;

    // 0x1424db868: xor r14, r9
    r14 = v6272;

    // 0x1424db86f: mov rcx, r14
    rcx = v6285;

    // 0x1424db876: mov r12, r14
    r12 = v6285;

    // 0x1424db880: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4169;

    // 0x1424db887: mov eax, dword ptr [rbp - 0x1c]
    rax = t116;

    // 0x1424db8bc: mov rbx, r9
    rbx = v6375;

    // 0x1424db8d0: xor r10, r9
    r10 = v6395;

    // 0x1424db8d7: mov rcx, r10
    rcx = v6404;

    // 0x1424db8de: mov rax, r10
    rax = v6404;

    // 0x1424db8f9: add rdx, r11
    rdx = v6104;

    // 0x1424db8fc: mov rcx, rax
    rcx = v6444;

    // 0x1424db8ff: sub rcx, rdx
    rcx = t199;

    // 0x1424db90c: add r13, rcx
    r13 = t200;

    // 0x1424db919: mov rax, qword ptr [rbp - 0x80]
    rax = v4794;

    // 0x1424db91d: xor rax, rsi
    rax = v6490;

    // 0x1424db924: mov rcx, rax
    rcx = v6501;

    // 0x1424db92b: mov r9, rax
    r9 = v6501;

    // 0x1424db94e: add r13, rdx
    r13 = v6462;

    // 0x1424db951: mov rax, r9
    rax = v6541;

    // 0x1424db954: sub rax, r13
    rax = t201;

    // 0x1424db961: add r9, rax
    r9 = t202;

    // 0x1424db96e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3130;

    // 0x1424db975: xor rsi, rdx
    rsi = t203;

    // 0x1424db978: imul rsi, rdx
    rsi = t204;

    // 0x1424db97c: mov rcx, rsi
    rcx = v6602;

    // 0x1424db97f: shr rcx, 0x3c
    rcx = t205;

    // 0x1424db983: mov rax, rsi
    rax = v6602;

    // 0x1424db986: shr rax, 0x20
    rax = t206;

    // 0x1424db98a: shr rax, cl
    rax = t207;

    // 0x1424db98d: xor rax, rsi
    rax = t208;

    // 0x1424db990: imul rax, rdx
    rax = t209;

    // 0x1424db994: xor rax, qword ptr [rbp - 0x30]
    rax = t210;

    // 0x1424db998: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5118;

    // 0x1424db9a7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2988;

    // 0x1424db9b0: lea rdx, [r9 + r13]
    rdx = v6563;

    // 0x1424db9c2: sub r8, rdx
    r8 = t211;

    // 0x1424db9d0: sub rax, r13
    rax = t212;

    // 0x1424db9d3: sub rax, r9
    rax = v6724;

    // 0x1424db9d6: sub rax, r8
    rax = v6732;

    // 0x1424db9e3: mov r14, qword ptr [rbp - 0x58]
    r14 = v3007;

    // 0x1424db9e7: mov r12, r14
    r12 = v6750;

    // 0x1424db9ea: xor r12, r10
    r12 = v6748;

    // 0x1424db9f1: mov rcx, r12
    rcx = v6761;

    // 0x1424db9f8: mov r11, r12
    r11 = v6761;

    // 0x1424dba0c: add rdi, rax
    rdi = t213;

    // 0x1424dba20: mov r12, r14
    r12 = v6750;

    // 0x1424dba23: xor r12, r10
    r12 = v6811;

    // 0x1424dba2a: mov rcx, r12
    rcx = v6822;

    // 0x1424dba31: mov rdx, r12
    rdx = v6822;

    // 0x1424dba42: mov rax, qword ptr [rbp - 0x40]
    rax = v3934;

    // 0x1424dba71: mov rax, r14
    rax = v6750;

    // 0x1424dba74: xor rax, r11
    rax = v6912;

    // 0x1424dba7b: mov rcx, rax
    rcx = v6923;

    // 0x1424dba82: mov r12, rax
    r12 = v6923;

    // 0x1424dbab6: mov rax, r14
    rax = v6750;

    // 0x1424dbab9: xor rax, r11
    rax = v6996;

    // 0x1424dbac0: mov rcx, rax
    rcx = v7007;

    // 0x1424dbac7: mov r12, rax
    r12 = v7007;

    // 0x1424dbad1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5831;

    // 0x1424dbad5: mov rcx, qword ptr [rcx + r15]
    rcx = t214;

    // 0x1424dbadd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5548;

    // 0x1424dbae4: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5846;

    // 0x1424dbb19: mov r11, r14
    r11 = v6750;

    // 0x1424dbb1c: xor r11, r12
    r11 = v7105;

    // 0x1424dbb23: mov rcx, r11
    rcx = v7116;

    // 0x1424dbb2a: mov r15, r11
    r15 = v7116;

    // 0x1424dbb34: mov r14, rax
    r14 = v7103;

    // 0x1424dbb47: sub r15, r13
    r15 = t215;

    // 0x1424dbb4a: sub r15, r9
    r15 = v7179;

    // 0x1424dbb4d: sub r15, r8
    r15 = v7187;

    // 0x1424dbb50: sub r15, rdi
    r15 = v7195;

    // 0x1424dbb5d: add rcx, r15
    rcx = t216;

    // 0x1424dbb60: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6684;

    // 0x1424dbb64: add rdx, qword ptr [rbp - 0xc0]
    rdx = t217;

    // 0x1424dbb6b: add rdx, r8
    rdx = v7223;

    // 0x1424dbb6e: add rdx, rdi
    rdx = v7231;

    // 0x1424dbb7f: add rdx, rsi
    rdx = t218;

    // 0x1424dbb82: add rdx, rcx
    rdx = v7253;

    // 0x1424dbb85: mov rcx, rdx
    rcx = v7261;

    // 0x1424dbb8c: mov r8, qword ptr [rbp - 0x128]
    r8 = v3428;

    // 0x1424dbb93: mov r9, qword ptr [rbp - 0x48]
    r9 = v3454;

    // 0x1424dbb97: sub r8, r9
    r8 = t219;

    // 0x1424dbb9a: mov r12, qword ptr [rbp - 0xe0]
    r12 = v6375;

    // 0x1424dbba1: mov rbx, r12
    rbx = v7294;

    // 0x1424dbba4: mov r15, qword ptr [rbp - 0xe8]
    r15 = v6110;

    // 0x1424dbbab: or rbx, r15
    rbx = v7298;

    // 0x1424dbbae: or rbx, qword ptr [rbp - 0x10]
    rbx = v6651;

    // 0x1424dbbb2: mov rdx, rbx
    rdx = v7307;

    // 0x1424dbbb5: mov r13, qword ptr [rbp - 0x80]
    r13 = v6707;

    // 0x1424dbbb9: or rdx, r13
    rdx = v7316;

    // 0x1424dbbca: mov r10, qword ptr [rbp - 0x60]
    r10 = v2807;

    // 0x1424dbbd4: sub rsi, rdx
    rsi = v7340;

    // 0x1424dbbe4: lea rsi, [rdx + r9]
    rsi = v7284;

    // 0x1424dbbe8: sub r8, rdx
    r8 = v7286;

    // 0x1424dbbeb: mov r11, qword ptr [rbp - 0x40]
    r11 = v6864;

    // 0x1424dbbf3: add rsi, rdi
    rsi = v7366;

    // 0x1424dbbf6: mov rdx, r8
    rdx = v7368;

    // 0x1424dbbf9: sub rdx, rdi
    rdx = v7390;

    // 0x1424dbc00: add rdx, rsi
    rdx = v7382;

    // 0x1424dbc03: mov rdi, rdx
    rdi = v7404;

    // 0x1424dbc06: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3911;

    // 0x1424dbc0d: or rdx, qword ptr [rbp - 0x118]
    rdx = t220;

    // 0x1424dbc14: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3441;

    // 0x1424dbc1b: mov r8, qword ptr [rbp - 0x78]
    r8 = v7038;

    // 0x1424dbc1f: sub rsi, r8
    rsi = t221;

    // 0x1424dbc22: or rdx, qword ptr [rbp - 0x120]
    rdx = t222;

    // 0x1424dbc29: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3245;

    // 0x1424dbc37: mov rdi, rdx
    rdi = v7442;

    // 0x1424dbc3a: setne dl
    rdx = t223;

    // 0x1424dbc3d: or dl, byte ptr [rbp - 3]
    rdx = t224;

    // 0x1424dbc40: movzx edx, dl
    rdx = t225;

    // 0x1424dbc43: or rdx, r14
    rdx = v7479;

    // 0x1424dbc46: imul rsi, rdx
    rsi = t226;

    // 0x1424dbc4a: add rsi, r8
    rsi = t227;

    // 0x1424dbc4d: mov rcx, r8
    rcx = v7425;

    // 0x1424dbc50: mov rax, rdi
    rax = v7466;

    // 0x1424dbc64: mov r8, qword ptr [rbp - 0x138]
    r8 = v3480;

    // 0x1424dbc6b: sub r8, rsi
    r8 = t228;

    // 0x1424dbc78: add rdi, r8
    rdi = t229;

    // 0x1424dbc7b: imul rdi, rdx
    rdi = t230;

    // 0x1424dbc8c: add rdx, rdi
    rdx = t231;

    // 0x1424dbc96: mov r10, rax
    r10 = v7502;

    // 0x1424dbcab: mov r9, qword ptr [rbp - 0x108]
    r9 = v4385;

    // 0x1424dbcb2: shl r9d, 0xf
    r9 = t232;

    // 0x1424dbcb6: add r9d, dword ptr [rbp - 0xa8]
    r9 = t233;

    // 0x1424dbcc2: and r9d, esi
    r9 = t234;

    // 0x1424dbcc5: movzx esi, byte ptr [rbp - 0x100]
    rsi = t235;

    // 0x1424dbccc: shl esi, 0x1e
    rsi = t236;

    // 0x1424dbccf: or r9d, esi
    r9 = t237;

    // 0x1424dbcd2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2862;

    // 0x1424dbcd6: sub rdx, rdi
    rdx = v7581;

    // 0x1424dbcef: sub rdi, rdx
    rdi = v7651;

    // 0x1424dbcf2: mov rdx, r9
    rdx = v7626;

    // 0x1424dbcf5: sub rdx, rsi
    rdx = v7663;

    // 0x1424dbcfc: add rsi, rdx
    rsi = v7673;

    // 0x1424dbcff: sub rdi, rdx
    rdi = v7655;

    // 0x1424dbd06: add rdi, rsi
    rdi = v7677;

    // 0x1424dbd10: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3506;

    // 0x1424dbd17: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3115;

    // 0x1424dbd1e: sub rdx, rsi
    rdx = t238;

    // 0x1424dbd25: sub rdx, rbx
    rdx = v7720;

    // 0x1424dbd32: add rdi, rdx
    rdi = t239;

    // 0x1424dbd3f: imul r9, qword ptr [rbp - 0x50]
    r9 = t240;

    // 0x1424dbd4e: add rax, r9
    rax = t241;

    // 0x1424dbd59: sub r9, rax
    r9 = v7752;

    // 0x1424dbd66: add rax, r9
    rax = t242;

    // 0x1424dbd71: sub r9, rax
    r9 = v7781;

    // 0x1424dbd7e: add rax, r9
    rax = t243;

    // 0x1424dbd8a: mov rdx, r13
    rdx = v7316;

    // 0x1424dbd91: sub r9, rax
    r9 = v7814;

    // 0x1424dbd9e: add rax, r9
    rax = t244;

    // 0x1424dbda1: add rax, 0x889ad
    rax = t245;

    // 0x1424dbdc1: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3493;

    // 0x1424dbdc8: sub rdx, rcx
    rdx = t246;

    // 0x1424dbdd5: or rax, r14
    rax = v7938;

    // 0x1424dbdd8: or rax, r11
    rax = v7951;

    // 0x1424dbddb: imul rax, rdx
    rax = v7930;

    // 0x1424dbddf: add rax, rcx
    rax = t247;

    // 0x1424dbde9: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3147;

    // 0x1424dbdf0: sub rdx, rsi
    rdx = t248;

    // 0x1424dbdf3: add rdx, qword ptr [rbp - 0x160]
    rdx = t249;

    // 0x1424dbdfa: lea rax, [rbx + rsi]
    rax = v7716;

    // 0x1424dbdfe: sub rdx, rbx
    rdx = v7998;

    // 0x1424dbe01: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3130;

    // 0x1424dbe08: sub rcx, rax
    rcx = t250;

    // 0x1424dbe0b: add rax, rdi
    rax = v8006;

    // 0x1424dbe0e: sub rdx, rdi
    rdx = v8008;

    // 0x1424dbe11: sub rcx, rdi
    rcx = v8018;

    // 0x1424dbe18: add rax, rdx
    rax = v8026;

    // 0x1424dbe1b: sub rcx, rdx
    rcx = v8042;

    // 0x1424dbe22: add rcx, rax
    rcx = v8054;

    // 0x1424dbe36: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3415;

    // 0x1424dbe40: add r8, qword ptr [rbp - 0x98]
    r8 = t251;

    // 0x1424dbe4d: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2849;

    // 0x1424dbe79: mov rax, qword ptr [rbp - 0x60]
    rax = v2807;

    // 0x1424dbeb8: sub r10d, r8d
    r10 = t252;

    // 0x1424dbebf: add r10d, r8d
    r10 = t253;

    // 0x1424dbec4: sub esi, r10d
    rsi = t254;

    // 0x1424dbed1: sub ecx, r10d
    rcx = t255;

    // 0x1424dbee4: sub eax, r10d
    rax = t256;

    // 0x1424dbee7: add r10d, esi
    r10 = t253;

    // 0x1424dbeea: sub ecx, esi
    rcx = t255;

    // 0x1424dbeec: sub eax, esi
    rax = t256;

    // 0x1424dbeee: add ecx, 0x9464315
    rcx = t257;

    // 0x1424dbef8: add r10d, ecx
    r10 = t253;

    // 0x1424dbefb: sub eax, ecx
    rax = t256;

    // 0x1424dbf00: add eax, r10d
    rax = t253;

    // 0x1424dbf03: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3245;

    // 0x1424dbf11: shr r8, 0x20
    r8 = t258;

    // 0x1424dbf19: sub edx, r8d
    rdx = t259;

    // 0x1424dbf20: add edx, r8d
    rdx = t260;

    // 0x1424dbf27: sub edi, edx
    rdi = t261;

    // 0x1424dbf37: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2794;

    // 0x1424dbf46: sub ecx, edx
    rcx = t262;

    // 0x1424dbf48: sub ecx, edi
    rcx = t262;

    // 0x1424dbf52: sub r15d, edx
    r15 = t263;

    // 0x1424dbf55: add edx, edi
    rdx = t260;

    // 0x1424dbf57: sub r15d, edi
    r15 = t263;

    // 0x1424dbf5a: add edx, ecx
    rdx = t260;

    // 0x1424dbf5c: sub r15d, ecx
    r15 = t263;

    // 0x1424dbf63: add r15d, edx
    r15 = t260;

    // 0x1424dbf66: mov r12, r10
    r12 = v8370;

    // 0x1424dbfa3: imul rax, qword ptr [rbp - 0x50]
    rax = t264;

    // 0x1424dbfa8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7879;

    // 0x1424dbfac: sub r9, rdi
    r9 = v7853;

    // 0x1424dbfb9: add rcx, r9
    rcx = t265;

    // 0x1424dbfc1: sub r9, rcx
    r9 = v8606;

    // 0x1424dbfce: add rdx, r9
    rdx = t266;

    // 0x1424dbfd9: add rax, rsi
    rax = t267;

    // 0x1424dbfdc: add rax, qword ptr [rbp - 0x38]
    rax = v8650;

    // 0x1424dbfe0: add rax, qword ptr [rbp - 0x58]
    rax = v8658;

    // 0x1424dbfe4: add rax, qword ptr [rbp - 0x10]
    rax = v8666;

    // 0x1424dbfe8: add rax, rdi
    rax = v8674;

    // 0x1424dbfeb: add rax, rcx
    rax = v8682;

    // 0x1424dbfee: add rax, rdx
    rax = v8690;

    // 0x1424dbffb: add rcx, rax
    rcx = t268;

    // 0x1424dbffe: add rcx, qword ptr [rbp - 0x30]
    rcx = t269;

    // 0x1424dc009: pop rbp
    rbp = v2057;

    // 0x1403e4d56: mov rsp, r12
    rsp = v8538;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7412;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7492;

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
    r9 = v7558;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7697;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7969;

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
    rdx = v8074;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v8750;

    // 0x1401b0df3: mov r8, rcx
    r8 = v8750;

    // 0x1401b0dfa: mov r14, r8
    r14 = v8902;

    // 0x1401b0e01: mov rcx, r8
    rcx = v8902;

    // 0x1401b0e08: mov r15, r14
    r15 = v8908;

    // 0x1401b0fb1: pop rbx
    rbx = v8800;

    // 0x1401b0fb2: pop rdi
    rdi = v8802;

    // 0x1401b0fb3: pop rsi
    rsi = v8770;

    // 0x1401b0fb4: pop r14
    r14 = v8762;

    // 0x1401b0fb6: pop r15
    r15 = v8786;

    // 0x14038d0ae: pop rax
    rax = v8898;

    // 0x14038d0c9: pop rax
    rax = v9188;

    // 0x14038d18b: pop rbx
    rbx = v8950;

    // 0x14038d18c: pop rax
    rax = v9235;

    // 0x141089634: mov rax, qword ptr [r12]
    rax = v9584;

    // 0x140c09059: mov rbp, rsp
    rbp = v9690;

    // 0x140c09063: mov rax, qword ptr [r12]
    rax = v9617;

    // 0x140c0906e: mov rax, qword ptr [r12 + 0x50]
    rax = v8959;

    // 0x140c0907a: mov r14, qword ptr [r12 + 0xa8]
    r14 = v9222;

    // 0x140c09082: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v9651;

    // 0x140c090bb: mov rdi, rsi
    rdi = v9782;

    // 0x140c090c5: mov rsi, rcx
    rsi = v9786;

    // 0x140c090d8: imul rdx, rdi
    rdx = v9800;

    // 0x140c090dc: mov r11, rdi
    r11 = v9784;

    // 0x140c090f2: mov rbx, rdi
    rbx = v9831;

    // 0x140c09115: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v9297;

    // 0x140c09127: mov rax, qword ptr [r12 + 0xf0]
    rax = v9313;

    // 0x140c0913a: add rdx, rdi
    rdx = v9883;

    // 0x140c09144: mov rax, qword ptr [r12 + 0xf8]
    rax = v8784;

    // 0x140c09153: mov rax, qword ptr [r12 + 0x100]
    rax = v8962;

    // 0x140c09162: mov rax, qword ptr [r12 + 0x128]
    rax = v8794;

    // 0x140c09171: mov rax, qword ptr [r12 + 0x150]
    rax = v9310;

    // 0x140c09180: mov rax, qword ptr [r12 + 0x170]
    rax = v8806;

    // 0x140c0918f: mov rax, qword ptr [r12 + 0x198]
    rax = v9636;

    // 0x140c091bc: mov rdx, rcx
    rdx = v9786;

    // 0x140c091cf: imul rsi, r11
    rsi = v10041;

    // 0x140c091fa: add rsi, rdi
    rsi = v10088;

    // 0x140c09218: mov rdx, rcx
    rdx = v9786;

    // 0x140c0922b: imul rsi, r11
    rsi = v10133;

    // 0x140c09256: add rsi, rdi
    rsi = v10180;

    // 0x140c09274: mov rdx, rcx
    rdx = v9786;

    // 0x140c09287: imul rsi, r11
    rsi = v10225;

    // 0x140c092b2: add rsi, rdi
    rsi = v10272;

    // 0x140c092d6: mov rdx, rcx
    rdx = v9786;

    // 0x140c092e9: imul rsi, r11
    rsi = v10328;

    // 0x140c09314: add rsi, rdi
    rsi = v10375;

    // 0x140c09335: mov rsi, rcx
    rsi = v9786;

    // 0x140c0933b: mov rdx, rsi
    rdx = v10421;

    // 0x140c0933e: mov r15, rsi
    r15 = v10421;

    // 0x140c09351: imul rsi, r11
    rsi = v10443;

    // 0x140c0937f: add rax, rdi
    rax = v10498;

    // 0x140c093b3: imul rdx, r11
    rdx = v10552;

    // 0x140c093de: add rdx, rsi
    rdx = v10599;

    // 0x140c09402: mov rcx, r15
    rcx = v10431;

    // 0x140c09415: imul rdx, r11
    rdx = v10655;

    // 0x140c09443: add rax, rsi
    rax = v10710;

    // 0x140c0947e: mov rcx, rdx
    rcx = v10769;

    // 0x140c09499: add rcx, rdx
    rcx = v10796;

    // 0x140c094be: mov rcx, r15
    rcx = v10431;

    // 0x140c094d5: imul rdx, r11
    rdx = v10868;

    // 0x140c09507: add rax, rsi
    rax = v10945;

    // 0x140c0954d: mov rcx, r15
    rcx = v10431;

    // 0x140c09560: imul rsi, r11
    rsi = v11069;

    // 0x140c0958e: add r13, rdi
    r13 = v11124;

    // 0x140c09598: mov r15, r10
    r15 = v10202;

    // 0x140c095a5: mov r8, r9
    r8 = v10110;

    // 0x140c096b3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10110;

    // 0x140c096c5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10202;

    // 0x140c096e4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11159;

    // 0x140c097f4: mov rax, qword ptr [rbp - 0x48]
    rax = v10202;

    // 0x140c097fd: mov rax, qword ptr [rbp - 0x50]
    rax = v10110;

    // 0x140c09806: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11159;

    // 0x140c09901: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10202;

    // 0x140c0990a: mov rax, qword ptr [rbp - 0x50]
    rax = v10110;

    // 0x140c09913: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11159;

    // 0x140c0992f: mov r8, qword ptr [rbp - 0x20]
    r8 = v11209;

    // 0x140c0999c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9833;

    // 0x140c099b4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v11136;

    // 0x140c099c8: mov r11, qword ptr [rbp - 0x160]
    r11 = v9740;

    // 0x140c099d2: mov r9, qword ptr [rbp - 0xc0]
    r9 = v10431;

    // 0x140c099d9: mov rcx, r9
    rcx = v12791;

    // 0x140c099ec: mov r8, qword ptr [rbp - 0x78]
    r8 = v9812;

    // 0x140c099f0: imul rdx, r8
    rdx = v12805;

    // 0x140c09a14: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9738;

    // 0x140c09a22: add rax, rsi
    rax = v12864;

    // 0x140c09a3f: mov rax, r9
    rax = v12791;

    // 0x140c09a52: imul rcx, r8
    rcx = v12909;

    // 0x140c09a80: add rsi, rdx
    rsi = v12964;

    // 0x140c09a8a: mov rax, rbx
    rax = v12886;

    // 0x140c09a90: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10294;

    // 0x140c09aa0: mov r10, rbx
    r10 = v12886;

    // 0x140c09ac7: mov r14, rdi
    r14 = v12999;

    // 0x140c09bb7: mov rax, qword ptr [rbp - 0x88]
    rax = v10294;

    // 0x140c09bc5: mov rax, qword ptr [rbp - 0xb8]
    rax = v13017;

    // 0x140c09c3e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10294;

    // 0x140c09c5b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13017;

    // 0x140c09c85: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v9833;

    // 0x140c09ca3: mov rdx, qword ptr [rbp - 0x160]
    rdx = v9740;

    // 0x140c09cad: mov rax, qword ptr [rbp - 0xc0]
    rax = v10431;

    // 0x140c09cc4: imul rcx, qword ptr [rbp - 0x78]
    rcx = v13841;

    // 0x140c09cf4: add rsi, rdx
    rsi = v13896;

    // 0x140c09cfe: mov r13, qword ptr [rbp - 0x80]
    r13 = v10397;

    // 0x140c09d05: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10007;

    // 0x140c09d12: mov r10, rdi
    r10 = v13933;

    // 0x140c09d2c: mov r11, rcx
    r11 = v13931;

    // 0x140c09e27: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10007;

    // 0x140c09e39: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13933;

    // 0x140c09f45: mov rax, qword ptr [rbp - 0x30]
    rax = v10007;

    // 0x140c09f4e: mov rax, qword ptr [rbp - 0x80]
    rax = v10397;

    // 0x140c09f57: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13933;

    // 0x140c0a04d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10007;

    // 0x140c0a056: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10397;

    // 0x140c0a064: mov rax, qword ptr [rbp - 0x40]
    rax = v13933;

    // 0x140c0a07e: mov r9, qword ptr [rbp - 0xe8]
    r9 = v13972;

    // 0x140c0a0ef: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v9833;

    // 0x140c0a10e: mov r12, qword ptr [rbp - 0x160]
    r12 = v9740;

    // 0x140c0a118: mov rax, qword ptr [rbp - 0xc0]
    rax = v10431;

    // 0x140c0a12f: imul rcx, qword ptr [rbp - 0x78]
    rcx = v15515;

    // 0x140c0a15f: add rsi, rdx
    rsi = v15570;

    // 0x140c0a169: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10621;

    // 0x140c0a1a4: mov r13, rdi
    r13 = v15601;

    // 0x140c0a2f8: mov r15, qword ptr [rbp - 0xf0]
    r15 = v9833;

    // 0x140c0a318: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10431;

    // 0x140c0a32f: mov r13, qword ptr [rbp - 0x78]
    r13 = v9812;

    // 0x140c0a333: imul rax, r13
    rax = v16306;

    // 0x140c0a362: add rsi, rdx
    rsi = v16363;

    // 0x140c0a386: mov r11, r12
    r11 = v15494;

    // 0x140c0a3aa: add rcx, rdx
    rcx = v16434;

    // 0x140c0a3be: mov r12, qword ptr [rbp - 0x48]
    r12 = v10202;

    // 0x140c0a3c2: mov rsi, r12
    rsi = v16467;

    // 0x140c0a3c5: xor rsi, rdx
    rsi = v16465;

    // 0x140c0a3cc: mov rcx, rsi
    rcx = v16478;

    // 0x140c0a3d3: mov rax, rsi
    rax = v16478;

    // 0x140c0a3e7: mov r8, r12
    r8 = v16467;

    // 0x140c0a3ea: xor r8, rdi
    r8 = v16507;

    // 0x140c0a3f1: mov rcx, r8
    rcx = v16518;

    // 0x140c0a3f8: mov r9, r8
    r9 = v16518;

    // 0x140c0a42a: mov rdi, r12
    rdi = v16467;

    // 0x140c0a42d: xor rdi, rdx
    rdi = v16586;

    // 0x140c0a434: mov rcx, rdi
    rcx = v16597;

    // 0x140c0a43b: mov r8, rdi
    r8 = v16597;

    // 0x140c0a466: mov r8, r12
    r8 = v16467;

    // 0x140c0a469: xor r8, rdx
    r8 = v16653;

    // 0x140c0a470: mov rcx, r8
    rcx = v16664;

    // 0x140c0a477: mov r9, r8
    r9 = v16664;

    // 0x140c0a4aa: mov r8, r12
    r8 = v16467;

    // 0x140c0a4ad: xor r8, rdi
    r8 = v16736;

    // 0x140c0a4b4: mov rcx, r8
    rcx = v16747;

    // 0x140c0a4bb: mov r9, r8
    r9 = v16747;

    // 0x140c0a4e6: mov rbx, rax
    rbx = v16808;

    // 0x140c0a4fa: mov r10, qword ptr [rbp - 0x198]
    r10 = v9979;

    // 0x140c0a501: mov rdi, r10
    rdi = v16830;

    // 0x140c0a504: xor rdi, rdx
    rdi = t270;

    // 0x140c0a507: imul rdi, rdx
    rdi = t271;

    // 0x140c0a50b: mov rcx, rdi
    rcx = v16841;

    // 0x140c0a50e: shr rcx, 0x3c
    rcx = t272;

    // 0x140c0a512: mov rax, rdi
    rax = v16841;

    // 0x140c0a515: shr rax, 0x20
    rax = t273;

    // 0x140c0a519: shr rax, cl
    rax = t274;

    // 0x140c0a526: mov r9, r10
    r9 = v16830;

    // 0x140c0a529: mov r14, r10
    r14 = v16830;

    // 0x140c0a52c: xor r9, r8
    r9 = t275;

    // 0x140c0a52f: imul r9, r8
    r9 = t276;

    // 0x140c0a533: mov rcx, r9
    rcx = v16883;

    // 0x140c0a536: shr rcx, 0x3c
    rcx = t277;

    // 0x140c0a53a: mov r10, r9
    r10 = v16883;

    // 0x140c0a53d: shr r10, 0x20
    r10 = t278;

    // 0x140c0a541: shr r10, cl
    r10 = t279;

    // 0x140c0a544: xor rax, rdi
    rax = t280;

    // 0x140c0a547: imul rax, rdx
    rax = t281;

    // 0x140c0a54b: xor r10, r9
    r10 = t282;

    // 0x140c0a54e: imul r10, r8
    r10 = t283;

    // 0x140c0a552: xor r10, rax
    r10 = t284;

    // 0x140c0a55f: xor rdx, r10
    rdx = t285;

    // 0x140c0a56c: mov r8, r14
    r8 = v16874;

    // 0x140c0a56f: xor r8, rdi
    r8 = t286;

    // 0x140c0a572: imul r8, rdi
    r8 = t287;

    // 0x140c0a576: mov rcx, r8
    rcx = v16961;

    // 0x140c0a579: shr rcx, 0x3c
    rcx = t288;

    // 0x140c0a57d: mov r9, r8
    r9 = v16961;

    // 0x140c0a580: shr r9, 0x20
    r9 = t289;

    // 0x140c0a584: shr r9, cl
    r9 = t290;

    // 0x140c0a587: xor r9, r8
    r9 = t291;

    // 0x140c0a58a: imul r9, rdi
    r9 = t292;

    // 0x140c0a58e: xor r9, rax
    r9 = t293;

    // 0x140c0a59b: xor r8, r9
    r8 = t294;

    // 0x140c0a5a5: mov rbx, r13
    rbx = v16314;

    // 0x140c0a5bb: sub rdi, rsi
    rdi = v17043;

    // 0x140c0a5be: imul rdi, rcx
    rdi = v17045;

    // 0x140c0a5c2: or r8, rdx
    r8 = t295;

    // 0x140c0a5cc: sete dl
    rdx = t296;

    // 0x140c0a5d9: mov r9, r14
    r9 = v16874;

    // 0x140c0a5dc: xor r9, r8
    r9 = t297;

    // 0x140c0a5df: imul r9, r8
    r9 = t298;

    // 0x140c0a5e3: mov rcx, r9
    rcx = v17088;

    // 0x140c0a5e6: shr rcx, 0x3c
    rcx = t299;

    // 0x140c0a5ea: mov r10, r9
    r10 = v17088;

    // 0x140c0a5ed: shr r10, 0x20
    r10 = t300;

    // 0x140c0a5f1: shr r10, cl
    r10 = t301;

    // 0x140c0a5f4: xor r10, r9
    r10 = t302;

    // 0x140c0a5f7: imul r10, r8
    r10 = t303;

    // 0x140c0a5fb: and bl, dl
    rbx = t304;

    // 0x140c0a5fd: xor r10, rax
    r10 = t305;

    // 0x140c0a60c: xor rdx, r10
    rdx = t306;

    // 0x140c0a616: sete cl
    rcx = t307;

    // 0x140c0a619: mov r10, rcx
    r10 = v17169;

    // 0x140c0a626: mov r8, r14
    r8 = v16874;

    // 0x140c0a629: xor r8, rdx
    r8 = t308;

    // 0x140c0a62c: imul r8, rdx
    r8 = t309;

    // 0x140c0a630: mov rcx, r8
    rcx = v17184;

    // 0x140c0a633: shr rcx, 0x3c
    rcx = t310;

    // 0x140c0a637: mov r9, r8
    r9 = v17184;

    // 0x140c0a63a: shr r9, 0x20
    r9 = t311;

    // 0x140c0a63e: shr r9, cl
    r9 = t312;

    // 0x140c0a641: movzx ecx, bl
    rcx = t313;

    // 0x140c0a644: and r10d, ecx
    r10 = t314;

    // 0x140c0a64e: xor r9, r8
    r9 = t315;

    // 0x140c0a651: imul r9, rdx
    r9 = t316;

    // 0x140c0a655: xor r9, rax
    r9 = t317;

    // 0x140c0a658: add rdi, rsi
    rdi = v17053;

    // 0x140c0a65b: sub r9, rdi
    r9 = t318;

    // 0x140c0a668: add rdx, r9
    rdx = t319;

    // 0x140c0a66b: imul rdx, r10
    rdx = t320;

    // 0x140c0a67e: mov r14, r11
    r14 = v16412;

    // 0x140c0a685: add rdx, rdi
    rdx = t321;

    // 0x140c0a692: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9725;

    // 0x140c0a699: mov r8, rbx
    r8 = v17315;

    // 0x140c0a69c: xor r8, rax
    r8 = t322;

    // 0x140c0a69f: imul r8, rax
    r8 = t323;

    // 0x140c0a6a3: mov rcx, r8
    rcx = v17326;

    // 0x140c0a6a6: shr rcx, 0x3c
    rcx = t324;

    // 0x140c0a6aa: mov rdi, r8
    rdi = v17326;

    // 0x140c0a6ad: shr rdi, 0x20
    rdi = t325;

    // 0x140c0a6b1: shr rdi, cl
    rdi = t326;

    // 0x140c0a6be: mov r10, rbx
    r10 = v17315;

    // 0x140c0a6c1: xor r10, r9
    r10 = t327;

    // 0x140c0a6c4: imul r10, r9
    r10 = t328;

    // 0x140c0a6c8: mov rcx, r10
    rcx = v17366;

    // 0x140c0a6cb: shr rcx, 0x3c
    rcx = t329;

    // 0x140c0a6cf: mov r11, r10
    r11 = v17366;

    // 0x140c0a6d2: shr r11, 0x20
    r11 = t330;

    // 0x140c0a6d6: shr r11, cl
    r11 = t331;

    // 0x140c0a6d9: xor rdi, r8
    rdi = t332;

    // 0x140c0a6dc: imul rdi, rax
    rdi = t333;

    // 0x140c0a6e0: xor r11, r10
    r11 = t334;

    // 0x140c0a6e3: imul r11, r9
    r11 = t335;

    // 0x140c0a6e7: xor r11, rdi
    r11 = t336;

    // 0x140c0a6f4: xor rax, r11
    rax = t337;

    // 0x140c0a701: mov r9, rbx
    r9 = v17315;

    // 0x140c0a704: xor r9, r8
    r9 = t338;

    // 0x140c0a707: imul r9, r8
    r9 = t339;

    // 0x140c0a70b: mov rcx, r9
    rcx = v17444;

    // 0x140c0a70e: shr rcx, 0x3c
    rcx = t340;

    // 0x140c0a712: mov r10, r9
    r10 = v17444;

    // 0x140c0a715: shr r10, 0x20
    r10 = t341;

    // 0x140c0a719: shr r10, cl
    r10 = t342;

    // 0x140c0a71c: xor r10, r9
    r10 = t343;

    // 0x140c0a71f: imul r10, r8
    r10 = t344;

    // 0x140c0a723: xor r10, rdi
    r10 = t345;

    // 0x140c0a730: xor r8, r10
    r8 = t346;

    // 0x140c0a73d: mov r10, rbx
    r10 = v17315;

    // 0x140c0a740: xor r10, r9
    r10 = t347;

    // 0x140c0a743: imul r10, r9
    r10 = t348;

    // 0x140c0a747: mov rcx, r10
    rcx = v17511;

    // 0x140c0a74a: shr rcx, 0x3c
    rcx = t349;

    // 0x140c0a74e: mov r11, r10
    r11 = v17511;

    // 0x140c0a751: shr r11, 0x20
    r11 = t350;

    // 0x140c0a755: shr r11, cl
    r11 = t351;

    // 0x140c0a758: or r8, rax
    r8 = t352;

    // 0x140c0a75b: xor r11, r10
    r11 = t353;

    // 0x140c0a75e: imul r11, r9
    r11 = t354;

    // 0x140c0a762: xor r11, rdi
    r11 = t355;

    // 0x140c0a76f: xor rcx, r11
    rcx = t356;

    // 0x140c0a775: mov r13, r14
    r13 = v17301;

    // 0x140c0a78f: sub rax, rdx
    rax = t357;

    // 0x140c0a792: imul rax, r9
    rax = v17600;

    // 0x140c0a796: or rcx, r8
    rcx = t358;

    // 0x140c0a79e: sete cl
    rcx = t359;

    // 0x140c0a7a1: and ecx, esi
    rcx = t360;

    // 0x140c0a7a3: mov r14, rcx
    r14 = v17624;

    // 0x140c0a7b4: mov r9, rbx
    r9 = v17315;

    // 0x140c0a7b7: xor r9, rsi
    r9 = t361;

    // 0x140c0a7ba: imul r9, rsi
    r9 = t362;

    // 0x140c0a7be: mov rcx, r9
    rcx = v17655;

    // 0x140c0a7c1: shr rcx, 0x3c
    rcx = t363;

    // 0x140c0a7c5: mov r8, r9
    r8 = v17655;

    // 0x140c0a7c8: shr r8, 0x20
    r8 = t364;

    // 0x140c0a7cc: shr r8, cl
    r8 = t365;

    // 0x140c0a7cf: xor r8, r9
    r8 = t366;

    // 0x140c0a7d2: imul r8, rsi
    r8 = t367;

    // 0x140c0a7d6: xor r8, rdi
    r8 = t368;

    // 0x140c0a7d9: sub r8, rdx
    r8 = t369;

    // 0x140c0a7dc: sub r8, rax
    r8 = t370;

    // 0x140c0a7e9: mov r12, qword ptr [rbp - 0x50]
    r12 = v10110;

    // 0x140c0a7ed: mov r9, r12
    r9 = v17720;

    // 0x140c0a7f0: xor r9, rdi
    r9 = v17718;

    // 0x140c0a7f7: mov rcx, r9
    rcx = v17731;

    // 0x140c0a7fe: mov r10, r9
    r10 = v17731;

    // 0x140c0a812: add rsi, r8
    rsi = t371;

    // 0x140c0a826: mov r8, r12
    r8 = v17720;

    // 0x140c0a829: xor r8, rdi
    r8 = v17781;

    // 0x140c0a830: mov rcx, r8
    rcx = v17792;

    // 0x140c0a837: mov r9, r8
    r9 = v17792;

    // 0x140c0a848: imul rsi, r14
    rsi = t372;

    // 0x140c0a852: lea rdi, [rax + rsi]
    rdi = t373;

    // 0x140c0a856: add rdi, rdx
    rdi = t374;

    // 0x140c0a863: sub r8, rdi
    r8 = t375;

    // 0x140c0a893: mov r11, r12
    r11 = v17720;

    // 0x140c0a896: xor r11, r10
    r11 = v17908;

    // 0x140c0a89d: mov rcx, r11
    rcx = v17919;

    // 0x140c0a8a4: mov r14, r11
    r14 = v17919;

    // 0x140c0a8ab: shr r14, cl
    r14 = v17934;

    // 0x140c0a8d9: mov r14, r12
    r14 = v17720;

    // 0x140c0a8dc: xor r14, r11
    r14 = v17992;

    // 0x140c0a8e3: mov rcx, r14
    rcx = v18003;

    // 0x140c0a8ea: mov r15, r14
    r15 = v18003;

    // 0x140c0a916: mov r15, rcx
    r15 = v18064;

    // 0x140c0a923: mov r11, r12
    r11 = v17720;

    // 0x140c0a926: xor r11, r10
    r11 = v18073;

    // 0x140c0a92d: mov rcx, r11
    rcx = v18084;

    // 0x140c0a934: mov r14, r11
    r14 = v18084;

    // 0x140c0a952: sub r14, rdx
    r14 = t376;

    // 0x140c0a955: sub r14, rax
    r14 = t377;

    // 0x140c0a958: sub r14, rsi
    r14 = t378;

    // 0x140c0a95b: sub r14, r8
    r14 = v18165;

    // 0x140c0a968: add rax, r14
    rax = t379;

    // 0x140c0a96b: add rdi, qword ptr [rbp - 0x1a0]
    rdi = t380;

    // 0x140c0a972: add rdi, r8
    rdi = v18191;

    // 0x140c0a97f: add rcx, rdi
    rcx = t381;

    // 0x140c0a986: add rcx, rax
    rcx = v18209;

    // 0x140c0a990: mov r9, qword ptr [rbp - 0xb0]
    r9 = v10520;

    // 0x140c0a997: mov r13, qword ptr [rbp - 0x30]
    r13 = v10007;

    // 0x140c0a99b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10202;

    // 0x140c0a99f: mov r15, qword ptr [rbp - 0x80]
    r15 = v10397;

    // 0x140c0a9ec: mov r10, qword ptr [rbp - 0x88]
    r10 = v10294;

    // 0x140c0a9f7: mov r14, qword ptr [rbp - 0xa8]
    r14 = v10621;

    // 0x140c0aa37: mov rcx, r10
    rcx = v18383;

    // 0x140c0aa54: mov rbx, r14
    rbx = v18387;

    // 0x140c0aaa2: mov rax, r9
    rax = v18240;

    // 0x140c0aabe: mov r9, rcx
    r9 = v18508;

    // 0x140c0aaca: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10202;

    // 0x140c0aad9: mov rcx, rbx
    rcx = v18576;

    // 0x140c0aaf0: mov rdi, qword ptr [rbp - 0x68]
    rdi = v18277;

    // 0x140c0aaf9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v18317;

    // 0x140c0ab08: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18428;

    // 0x140c0ab1a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v18495;

    // 0x140c0ab32: mov rdi, qword ptr [rbp - 0x18]
    rdi = v18556;

    // 0x140c0ab6b: mov r10, rdi
    r10 = v19010;

    // 0x140c0ab7a: mov r9, rdi
    r9 = v19032;

    // 0x140c0ab97: mov r15, rdi
    r15 = v19074;

    // 0x140c0abb8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10007;

    // 0x140c0ac30: mov rdx, qword ptr [rbp - 0x28]
    rdx = v18817;

    // 0x140c0ac5a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18849;

    // 0x140c0ac75: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10520;

    // 0x140c0aca0: mov rbx, qword ptr [rbp - 0x98]
    rbx = v18881;

    // 0x140c0acb0: mov rsi, rdi
    rsi = v19364;

    // 0x140c0acb6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v19032;

    // 0x140c0ace6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10397;

    // 0x140c0ad0d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v18913;

    // 0x140c0ad1d: mov r13, rbx
    r13 = v19627;

    // 0x140c0ad20: mov rdx, qword ptr [rbp - 0x150]
    rdx = v19156;

    // 0x140c0ad4c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10294;

    // 0x140c0ada9: mov r13, qword ptr [rbp - 0x18]
    r13 = v19765;

    // 0x140c0add4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10621;

    // 0x140c0ae10: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18955;

    // 0x140c0ae1e: mov r13, qword ptr [rbp - 0x50]
    r13 = v10110;

    // 0x140c0aebc: add rcx, rax
    rcx = v20257;

    // 0x140c0aec3: sub rdx, rax
    rdx = v20263;

    // 0x140c0aecd: mov rax, r9
    rax = v19957;

    // 0x140c0aed2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10007;

    // 0x140c0aeeb: mov r8, rsi
    r8 = v20368;

    // 0x140c0aef8: mov rcx, qword ptr [rbp - 0x178]
    rcx = v18258;

    // 0x140c0af35: mov r8, r13
    r8 = v20097;

    // 0x140c0af58: mov rax, qword ptr [rbp - 0xc0]
    rax = v18399;

    // 0x140c0af69: mov rsi, rax
    rsi = v20578;

    // 0x140c0afa6: mov rax, rsi
    rax = v20696;

    // 0x140c0afa9: mov r8, qword ptr [rbp - 0x40]
    r8 = v17624;

    // 0x140c0afad: or r8, qword ptr [rbp - 0xe8]
    r8 = t382;

    // 0x140c0afbb: or r8, qword ptr [rbp - 0x130]
    r8 = t383;

    // 0x140c0afc2: or r8, qword ptr [rbp - 0x138]
    r8 = t384;

    // 0x140c0afd0: mov rsi, qword ptr [rbp - 0x168]
    rsi = v9891;

    // 0x140c0afe5: imul rsi, r8
    rsi = t385;

    // 0x140c0b000: mov rdx, qword ptr [rbp - 0x20]
    rdx = v20355;

    // 0x140c0b026: mov r15, qword ptr [rbp - 0x48]
    r15 = v20540;

    // 0x140c0b074: mov r12, qword ptr [rbp - 0x18]
    r12 = v19961;

    // 0x140c0b0aa: mov r13, rax
    r13 = v21093;

    // 0x140c0b0b0: mov rax, qword ptr [rbp - 0x70]
    rax = v19138;

    // 0x140c0b0b4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v19096;

    // 0x140c0b0cd: mov rax, r12
    rax = v21011;

    // 0x140c0b0d4: mov rsi, r9
    rsi = v21050;

    // 0x140c0b0eb: mov r8, r11
    r8 = v21169;

    // 0x140c0b102: mov rdx, rcx
    rdx = v21194;

    // 0x140c0b125: mov r9, qword ptr [rbp - 0x80]
    r9 = v20849;

    // 0x140c0b12f: mov r15, rcx
    r15 = v21262;

    // 0x140c0b13c: mov r8, qword ptr [rbp - 0xf0]
    r8 = v19192;

    // 0x140c0b152: mov rcx, rdx
    rcx = v21201;

    // 0x140c0b173: mov r12, rdx
    r12 = v21360;

    // 0x140c0b197: mov r10, qword ptr [rbp - 0x48]
    r10 = v20878;

    // 0x140c0b1af: mov r14, r10
    r14 = v21419;

    // 0x140c0b1bd: mov rax, qword ptr [rbp - 0xa0]
    rax = v19032;

    // 0x140c0b1d0: mov r10, rcx
    r10 = v21320;

    // 0x140c0b218: mov rdi, qword ptr [rbp - 0x60]
    rdi = v20924;

    // 0x140c0b232: mov r9, r14
    r9 = v21455;

    // 0x140c0b239: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v19074;

    // 0x140c0b240: mov rcx, qword ptr [rbp - 0x70]
    rcx = v19138;

    // 0x140c0b253: mov rcx, qword ptr [rbp - 0x78]
    rcx = v19096;

    // 0x140c0b261: mov rax, qword ptr [rbp - 0x18]
    rax = v21011;

    // 0x140c0b271: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v21050;

    // 0x140c0b280: mov r14, r10
    r14 = v21505;

    // 0x140c0b28d: mov r12, r13
    r12 = v21095;

    // 0x140c0b29e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v21262;

    // 0x140c0b2b1: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v21547;

    // 0x140c0b2b8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v21457;

    // 0x140c0b311: mov r14, qword ptr [rbp - 0xd0]
    r14 = v21360;

    // 0x140c0b321: mov rax, rbx
    rax = v21818;

    // 0x140c0b346: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v20942;

    // 0x140c0b36e: mov r8, qword ptr [rbp - 0x78]
    r8 = v19096;

    // 0x140c0b372: mov rbx, qword ptr [rbp - 0x150]
    rbx = v19156;

    // 0x140c0b38e: mov r12, r11
    r12 = v21726;

    // 0x140c0b39a: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v21095;

    // 0x140c0b3b7: mov rax, qword ptr [rbp - 0x60]
    rax = v20924;

    // 0x140c0b3ef: mov rax, qword ptr [rbp - 0xb0]
    rax = v20942;

    // 0x140c0b425: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v20974;

    // 0x140c0b48e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v19116;

    // 0x140c0b4bd: mov rdx, qword ptr [rbp - 0x220]
    rdx = v12976;

    // 0x140c0b4c4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13799;

    // 0x140c0b517: mov rdx, qword ptr [rbp - 0x218]
    rdx = v13908;

    // 0x140c0b53a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v21339;

    // 0x140c0b56d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v21526;

    // 0x140c0b5ae: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v19054;

    // 0x140c0b5dd: mov rdx, qword ptr [rbp - 0x210]
    rdx = v15582;

    // 0x140c0b613: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v19010;

    // 0x140c0b643: mov rdx, qword ptr [rbp - 0x208]
    rdx = v16375;

    // 0x140c0b64a: mov rsi, qword ptr [rbp - 0x200]
    rsi = v16446;

    // 0x140c0b706: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v22451;

    // 0x140c0b714: or rcx, rdi
    rcx = v23391;

    // 0x140c0b725: mov rdx, qword ptr [rbp - 0x98]
    rdx = v20298;

    // 0x140c0b72c: mov rcx, qword ptr [rbp - 0x178]
    rcx = v20772;

    // 0x140c0b733: sub rdx, rcx
    rdx = t386;

    // 0x140c0b736: add rdx, rax
    rdx = t387;

    // 0x140c0b739: mov r8, qword ptr [rbp - 0x168]
    r8 = v20753;

    // 0x140c0b740: sub r8, rcx
    r8 = t388;

    // 0x140c0b743: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v17865;

    // 0x140c0b74e: mov rax, qword ptr [rbp - 0x28]
    rax = t389;

    // 0x140c0b752: add rax, rdx
    rax = v23454;

    // 0x140c0b755: sub r8, rdx
    r8 = v23440;

    // 0x140c0b758: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v18113;

    // 0x140c0b763: add r8, rax
    r8 = v23456;

    // 0x140c0b766: mov rax, rcx
    rax = v23448;

    // 0x140c0b769: mov r14, rcx
    r14 = v23448;

    // 0x140c0b76c: mov r11, qword ptr [rbp - 0x130]
    r11 = v17585;

    // 0x140c0b773: or rax, r11
    rax = v23490;

    // 0x140c0b776: mov r9, qword ptr [rbp - 0x120]
    r9 = v20708;

    // 0x140c0b77d: or r9, rax
    r9 = t390;

    // 0x140c0b780: mov r15, qword ptr [rbp - 0x138]
    r15 = v17218;

    // 0x140c0b787: or r9, r15
    r9 = t391;

    // 0x140c0b78a: or r9, r13
    r9 = v23510;

    // 0x140c0b797: imul rcx, r9
    rcx = t392;

    // 0x140c0b7a5: add rdx, rcx
    rdx = t393;

    // 0x140c0b7a8: imul rdx, qword ptr [rbp - 0x250]
    rdx = t394;

    // 0x140c0b7b0: mov rcx, qword ptr [rbp - 0x160]
    rcx = v9740;

    // 0x140c0b7b9: mov rsi, qword ptr [rbp - 0x258]
    rsi = v9940;

    // 0x140c0b7c0: mov rdi, qword ptr [rbp - 0x248]
    rdi = v9992;

    // 0x140c0b7c7: sub rsi, rdi
    rsi = t395;

    // 0x140c0b7ca: or rax, qword ptr [rbp - 0x40]
    rax = t396;

    // 0x140c0b7ce: mov bl, byte ptr [rbp - 0x31]
    rbx = 0x0;

    // 0x140c0b7d3: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v17151;

    // 0x140c0b7da: or r10, qword ptr [rbp - 0x1f8]
    r10 = t397;

    // 0x140c0b7e1: mov r12, qword ptr [rbp - 0x228]
    r12 = v9580;

    // 0x140c0b7e8: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v18221;

    // 0x140c0b803: setne dl
    rdx = t398;

    // 0x140c0b806: or dl, bl
    rdx = t398;

    // 0x140c0b808: and dl, cl
    rdx = t399;

    // 0x140c0b80a: movzx ecx, dl
    rcx = t400;

    // 0x140c0b80d: or rcx, rax
    rcx = t401;

    // 0x140c0b810: or rcx, r13
    rcx = v23642;

    // 0x140c0b813: imul rcx, rsi
    rcx = t402;

    // 0x140c0b817: add rcx, rdi
    rcx = t403;

    // 0x140c0b822: mov rcx, qword ptr [rbp - 0x260]
    rcx = v9953;

    // 0x140c0b83d: mov rsi, qword ptr [rbp - 0x140]
    rsi = v16808;

    // 0x140c0b844: mov rdi, qword ptr [rbp - 0x158]
    rdi = v20733;

    // 0x140c0b84b: or rdi, rsi
    rdi = v23701;

    // 0x140c0b84e: mov rcx, rdi
    rcx = v23703;

    // 0x140c0b851: imul rcx, rax
    rcx = t404;

    // 0x140c0b855: mov rdx, qword ptr [rbp - 0x238]
    rdx = v10769;

    // 0x140c0b85c: sub rdx, rcx
    rdx = t405;

    // 0x140c0b85f: sub rax, rcx
    rax = t406;

    // 0x140c0b862: add rcx, qword ptr [rbp - 0x240]
    rcx = t407;

    // 0x140c0b86d: sub rax, rdx
    rax = v23726;

    // 0x140c0b870: add rcx, rdx
    rcx = v23734;

    // 0x140c0b877: add rcx, rax
    rcx = v23754;

    // 0x140c0b88c: imul rax, r9
    rax = t408;

    // 0x140c0b89a: add rcx, rax
    rcx = t409;

    // 0x140c0b89d: imul rcx, qword ptr [rbp - 0x268]
    rcx = t410;

    // 0x140c0b8b7: add rax, qword ptr [rbp - 0x198]
    rax = t411;

    // 0x140c0b8be: mov rdx, rdi
    rdx = v23703;

    // 0x140c0b8c1: imul rdx, rax
    rdx = t412;

    // 0x140c0b8cf: sub rcx, rdx
    rcx = t413;

    // 0x140c0b8d6: sub rax, rdx
    rax = t414;

    // 0x140c0b8d9: sub rax, rcx
    rax = v23846;

    // 0x140c0b8dc: add rcx, rdx
    rcx = v23828;

    // 0x140c0b8e9: add rdx, rcx
    rdx = t415;

    // 0x140c0b8f0: add rdx, rax
    rdx = v23872;

    // 0x140c0b905: imul rax, r11
    rax = v23903;

    // 0x140c0b920: imul rax, r11
    rax = v23919;

    // 0x140c0b93c: add rdx, rcx
    rdx = v23935;

    // 0x140c0b955: add rcx, qword ptr [rbp - 0x270]
    rcx = v9870;

    // 0x140c0b95c: or r15, qword ptr [rbp - 0xe8]
    r15 = t416;

    // 0x140c0b97b: add rax, rdx
    rax = v23993;

    // 0x140c0b97e: imul rax, r15
    rax = t417;

    // 0x140c0b982: sub rdx, rax
    rdx = t418;

    // 0x140c0b98f: add rsi, rdx
    rsi = t419;

    // 0x140c0b992: imul rsi, r11
    rsi = v24017;

    // 0x140c0b996: sub rdx, rsi
    rdx = t420;

    // 0x140c0b9a3: add rdi, rdx
    rdi = t421;

    // 0x140c0b9a6: imul rdi, qword ptr [rbp - 0x40]
    rdi = t422;

    // 0x140c0b9ab: sub rdx, rdi
    rdx = t423;

    // 0x140c0b9b8: add r8, rdx
    r8 = t424;

    // 0x140c0b9bf: sub rdx, r8
    rdx = v24051;

    // 0x140c0b9cc: add r9, rdx
    r9 = t425;

    // 0x140c0b9d3: add rax, rcx
    rax = t426;

    // 0x140c0b9d6: add rax, rsi
    rax = t427;

    // 0x140c0b9d9: add rax, rdi
    rax = t428;

    // 0x140c0b9dc: add rax, r8
    rax = v24111;

    // 0x140c0b9df: add rax, r9
    rax = v24119;

    // 0x140c0b9ec: add rcx, rax
    rcx = t429;

    // 0x140c0b9ef: add rcx, r10
    rcx = t430;

    // 0x140c0b9f9: pop rbp
    rbp = v8792;

    // 0x141a5d681: mov rbp, rsp
    rbp = v24166;

    // 0x141a5d684: sub rsp, 0x1f8
    rsp = 0x7fff001fec38;

    // 0x141a5d68b: mov r10, qword ptr [r12 + 0xf0]
    r10 = v23478;

    // 0x141a5d693: mov rcx, qword ptr [r12 + 0x198]
    rcx = v23947;

    // 0x141a5d6c5: mov r15, rdx
    r15 = v24234;

    // 0x141a5d6d9: xor rax, rcx
    rax = 0xea9d1a786dafe952;

    // 0x141a5d6fa: mov r9, r10
    r9 = v24188;

    // 0x141a5d6fd: xor r9, r8
    r9 = t431;

    // 0x141a5d700: imul r9, r8
    r9 = t432;

    // 0x141a5d704: mov rcx, r9
    rcx = v24281;

    // 0x141a5d707: shr rcx, 0x3c
    rcx = t433;

    // 0x141a5d70b: mov rsi, r9
    rsi = v24281;

    // 0x141a5d70e: shr rsi, 0x20
    rsi = t434;

    // 0x141a5d712: shr rsi, cl
    rsi = t435;

    // 0x141a5d715: add rdx, rdi
    rdx = 0xe7947cdd947274a0;

    // 0x141a5d718: xor rsi, r9
    rsi = t436;

    // 0x141a5d71b: imul rsi, r8
    rsi = t437;

    // 0x141a5d729: mov r8, r10
    r8 = v24188;

    // 0x141a5d72c: mov r11, r10
    r11 = v24188;

    // 0x141a5d72f: xor r8, rdi
    r8 = t438;

    // 0x141a5d732: imul r8, rdi
    r8 = t439;

    // 0x141a5d736: mov rcx, r8
    rcx = v24342;

    // 0x141a5d739: shr rcx, 0x3c
    rcx = t440;

    // 0x141a5d73d: mov r9, r8
    r9 = v24342;

    // 0x141a5d740: shr r9, 0x20
    r9 = t441;

    // 0x141a5d744: shr r9, cl
    r9 = t442;

    // 0x141a5d747: xor r9, r8
    r9 = t443;

    // 0x141a5d74a: imul r9, rdi
    r9 = t444;

    // 0x141a5d74e: xor rsi, r9
    rsi = t445;

    // 0x141a5d751: mov r10, r9
    r10 = v24378;

    // 0x141a5d75e: xor rdi, rsi
    rdi = t446;

    // 0x141a5d761: movabs rsi, 0x118d259136514e4f
    rsi = 0x118d259136514e4f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t468;
    *(uint8_t*)0x7fff001feece = t469;
    *(uint8_t*)0x7fff001feecd = t470;
    *(uint8_t*)0x7fff001feecc = t471;
    *(uint8_t*)0x7fff001feecb = t472;
    *(uint8_t*)0x7fff001feeca = t473;
    *(uint8_t*)0x7fff001feec9 = t474;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t489;
    *(uint8_t*)0x7fff001fef3e = t490;
    *(uint8_t*)0x7fff001fef3d = t491;
    *(uint8_t*)0x7fff001fef3c = t492;
    *(uint8_t*)0x7fff001fef3b = t493;
    *(uint8_t*)0x7fff001fef3a = t494;
    *(uint8_t*)0x7fff001fef39 = t495;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t496;
    *(uint8_t*)0x7fff001fef46 = t497;
    *(uint8_t*)0x7fff001fef45 = t498;
    *(uint8_t*)0x7fff001fef44 = t499;
    *(uint8_t*)0x7fff001fef43 = t500;
    *(uint8_t*)0x7fff001fef42 = t501;
    *(uint8_t*)0x7fff001fef41 = t502;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t510;
    *(uint8_t*)0x7fff001fef96 = t511;
    *(uint8_t*)0x7fff001fef95 = t512;
    *(uint8_t*)0x7fff001fef94 = t513;
    *(uint8_t*)0x7fff001fef93 = t514;
    *(uint8_t*)0x7fff001fef92 = t515;
    *(uint8_t*)0x7fff001fef91 = t516;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14047950d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14130af10: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14130af21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424dad7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t503;
    *(uint8_t*)0x7fff001fee36 = t504;
    *(uint8_t*)0x7fff001fee35 = t505;
    *(uint8_t*)0x7fff001fee34 = t506;
    *(uint8_t*)0x7fff001fee33 = t507;
    *(uint8_t*)0x7fff001fee32 = t508;
    *(uint8_t*)0x7fff001fee31 = t509;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424dad98: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x1424dadbe: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfb686e39dbc730c3;

    // 0x1424dadd1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfb686e39dbc730c4;

    // 0x1424dadd8: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v2849;

    // 0x1424dade7: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2862;

    // 0x1424dadee: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1424dae3a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa891073f1db03b3b;

    // 0x1424dae4d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa891073f1db03b3c;

    // 0x1424dae56: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2988;

    // 0x1424dae6c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3007;

    // 0x1424dae7b: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3026;

    // 0x1424dae82: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3044;

    // 0x1424daeb5: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x1424daeb9: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3084;

    // 0x1424daec8: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t531;
    *(uint8_t*)0x7fff001fece6 = t532;
    *(uint8_t*)0x7fff001fece5 = t533;
    *(uint8_t*)0x7fff001fece4 = t534;
    *(uint8_t*)0x7fff001fece3 = t535;
    *(uint8_t*)0x7fff001fece2 = t536;
    *(uint8_t*)0x7fff001fece1 = t537;
    *(uint64_t*)0x7fff001fece0 = v3115;

    // 0x1424daedd: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t538;
    *(uint8_t*)0x7fff001fed96 = t539;
    *(uint8_t*)0x7fff001fed95 = t540;
    *(uint8_t*)0x7fff001fed94 = t541;
    *(uint8_t*)0x7fff001fed93 = t542;
    *(uint8_t*)0x7fff001fed92 = t543;
    *(uint8_t*)0x7fff001fed91 = t544;
    *(uint64_t*)0x7fff001fed90 = v3130;

    // 0x1424daef1: mov qword ptr [rbp - 0x168], r10
    *(uint64_t*)0x7fff001fecc8 = v3147;

    // 0x1424daf1e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424daf44: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424daf52: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424daf82: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v3362;

    // 0x1424daf93: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v3245;

    // 0x1424daf9e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3415;

    // 0x1424dafa9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t545;
    *(uint8_t*)0x7fff001fed0e = t546;
    *(uint8_t*)0x7fff001fed0d = t547;
    *(uint8_t*)0x7fff001fed0c = t548;
    *(uint8_t*)0x7fff001fed0b = t549;
    *(uint8_t*)0x7fff001fed0a = t550;
    *(uint8_t*)0x7fff001fed09 = t551;
    *(uint64_t*)0x7fff001fed08 = v3428;

    // 0x1424dafb4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t552;
    *(uint8_t*)0x7fff001fed06 = t553;
    *(uint8_t*)0x7fff001fed05 = t554;
    *(uint8_t*)0x7fff001fed04 = t555;
    *(uint8_t*)0x7fff001fed03 = t556;
    *(uint8_t*)0x7fff001fed02 = t557;
    *(uint8_t*)0x7fff001fed01 = t558;
    *(uint64_t*)0x7fff001fed00 = v3441;

    // 0x1424dafbf: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3454;

    // 0x1424dafc7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t559;
    *(uint8_t*)0x7fff001fede6 = t560;
    *(uint8_t*)0x7fff001fede5 = t561;
    *(uint8_t*)0x7fff001fede4 = t562;
    *(uint8_t*)0x7fff001fede3 = t563;
    *(uint8_t*)0x7fff001fede2 = t564;
    *(uint8_t*)0x7fff001fede1 = t565;
    *(uint64_t*)0x7fff001fede0 = v3467;

    // 0x1424dafd2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t566;
    *(uint8_t*)0x7fff001fecfe = t567;
    *(uint8_t*)0x7fff001fecfd = t568;
    *(uint8_t*)0x7fff001fecfc = t569;
    *(uint8_t*)0x7fff001fecfb = t570;
    *(uint8_t*)0x7fff001fecfa = t571;
    *(uint8_t*)0x7fff001fecf9 = t572;
    *(uint64_t*)0x7fff001fecf8 = v3480;

    // 0x1424dafe0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t573;
    *(uint8_t*)0x7fff001fecde = t574;
    *(uint8_t*)0x7fff001fecdd = t575;
    *(uint8_t*)0x7fff001fecdc = t576;
    *(uint8_t*)0x7fff001fecdb = t577;
    *(uint8_t*)0x7fff001fecda = t578;
    *(uint8_t*)0x7fff001fecd9 = t579;
    *(uint64_t*)0x7fff001fecd8 = v3493;

    // 0x1424dafee: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t580;
    *(uint8_t*)0x7fff001fecee = t581;
    *(uint8_t*)0x7fff001feced = t582;
    *(uint8_t*)0x7fff001fecec = t583;
    *(uint8_t*)0x7fff001feceb = t584;
    *(uint8_t*)0x7fff001fecea = t585;
    *(uint8_t*)0x7fff001fece9 = t586;
    *(uint64_t*)0x7fff001fece8 = v3506;

    // 0x1424dafff: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v2949;

    // 0x1424db026: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3551;

    // 0x1424db0d4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t587;
    *(uint8_t*)0x7fff001fed16 = t588;
    *(uint8_t*)0x7fff001fed15 = t589;
    *(uint8_t*)0x7fff001fed14 = t590;
    *(uint8_t*)0x7fff001fed13 = t591;
    *(uint8_t*)0x7fff001fed12 = t592;
    *(uint8_t*)0x7fff001fed11 = t593;
    *(uint64_t*)0x7fff001fed10 = v3743;

    // 0x1424db0e5: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t594;
    *(uint8_t*)0x7fff001fee06 = t595;
    *(uint8_t*)0x7fff001fee05 = t596;
    *(uint8_t*)0x7fff001fee04 = t597;
    *(uint8_t*)0x7fff001fee03 = t598;
    *(uint8_t*)0x7fff001fee02 = t599;
    *(uint8_t*)0x7fff001fee01 = t600;
    *(uint64_t*)0x7fff001fee00 = v3699;

    // 0x1424db0f6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t601;
    *(uint8_t*)0x7fff001fed1e = t602;
    *(uint8_t*)0x7fff001fed1d = t603;
    *(uint8_t*)0x7fff001fed1c = t604;
    *(uint8_t*)0x7fff001fed1b = t605;
    *(uint8_t*)0x7fff001fed1a = t606;
    *(uint8_t*)0x7fff001fed19 = t607;
    *(uint64_t*)0x7fff001fed18 = v3794;

    // 0x1424db106: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3814;

    // 0x1424db151: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t608;
    *(uint8_t*)0x7fff001fed26 = t609;
    *(uint8_t*)0x7fff001fed25 = t610;
    *(uint8_t*)0x7fff001fed24 = t611;
    *(uint8_t*)0x7fff001fed23 = t612;
    *(uint8_t*)0x7fff001fed22 = t613;
    *(uint8_t*)0x7fff001fed21 = t614;
    *(uint64_t*)0x7fff001fed20 = v3911;

    // 0x1424db160: and ecx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x1424db165: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t616;
    *(uint8_t*)0x7fff001fedf6 = t617;
    *(uint8_t*)0x7fff001fedf5 = t618;
    *(uint8_t*)0x7fff001fedf4 = t619;
    *(uint8_t*)0x7fff001fedf3 = t620;
    *(uint8_t*)0x7fff001fedf2 = t621;
    *(uint8_t*)0x7fff001fedf1 = t622;
    *(uint64_t*)0x7fff001fedf0 = v3934;

    // 0x1424db1c1: mov eax, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x1424db1c3: xor eax, r8d
    *(bytes<0>*)<sym> = t624;

    // 0x1424db21f: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4169;

    // 0x1424db226: xor eax, 0x99a4f166
    *(bytes<0>*)<sym> = t625;

    // 0x1424db232: add edx, 0xc1a93dbe
    *(bytes<0>*)<sym> = t626;

    // 0x1424db23a: lea r15d, [rdx + r11]
    *(bytes<0>*)<sym> = t627;

    // 0x1424db23e: and edx, r11d
    *(bytes<0>*)<sym> = t628;

    // 0x1424db241: add edx, edx
    *(bytes<0>*)<sym> = t629;

    // 0x1424db246: sub r15d, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1424db249: lea r13d, [rax - 0x3e56c242]
    *(bytes<0>*)<sym> = t631;

    // 0x1424db250: mov dword ptr [rbp - 0x28], r13d
    *(uint8_t*)0x7fff001fee0b = t632;
    *(uint8_t*)0x7fff001fee0a = t633;
    *(uint8_t*)0x7fff001fee09 = t634;
    *(uint32_t*)0x7fff001fee08 = v4238;

    // 0x1424db25f: and edx, edi
    *(bytes<0>*)<sym> = t635;

    // 0x1424db261: and r10d, edi
    *(bytes<0>*)<sym> = t636;

    // 0x1424db264: and r15d, edi
    *(bytes<0>*)<sym> = t637;

    // 0x1424db273: shr r13d, 0xf
    *(bytes<0>*)<sym> = t638;

    // 0x1424db284: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1424db28a: cmp ax, dx
    *(bytes<0>*)<sym> = t639;

    // 0x1424db295: cmp ax, r10w
    *(bytes<0>*)<sym> = t640;

    // 0x1424db29b: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = t641;
    *(uint8_t*)0x7fff001fed8a = t642;
    *(uint8_t*)0x7fff001fed89 = t643;
    *(uint32_t*)0x7fff001fed88 = v4261;

    // 0x1424db2a4: add r13d, r9d
    *(bytes<0>*)<sym> = t644;

    // 0x1424db2b3: shr r8d, 0xe
    *(bytes<0>*)<sym> = t645;

    // 0x1424db2b7: lea ebx, [r8 + r12*2]
    *(bytes<0>*)<sym> = t646;

    // 0x1424db2c0: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t647;
    *(uint8_t*)0x7fff001fed2e = t648;
    *(uint8_t*)0x7fff001fed2d = t649;
    *(uint8_t*)0x7fff001fed2c = t650;
    *(uint8_t*)0x7fff001fed2b = t651;
    *(uint8_t*)0x7fff001fed2a = t652;
    *(uint8_t*)0x7fff001fed29 = t653;
    *(uint64_t*)0x7fff001fed28 = v4385;

    // 0x1424db2cb: add esi, edx
    *(bytes<0>*)<sym> = t654;

    // 0x1424db2d0: and r12d, r14d
    *(bytes<0>*)<sym> = t655;

    // 0x1424db2d3: and eax, r14d
    *(bytes<0>*)<sym> = t656;

    // 0x1424db2d9: cmp r15w, r10w
    *(bytes<0>*)<sym> = t657;

    // 0x1424db2e1: add ebx, r8d
    *(bytes<0>*)<sym> = t658;

    // 0x1424db2e4: sub esi, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x1424db2e6: and r14d, esi
    *(bytes<0>*)<sym> = t660;

    // 0x1424db2e9: shl esi, 0xf
    *(bytes<0>*)<sym> = t661;

    // 0x1424db2ec: or esi, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x1424db2fa: shr r10d, 0x1e
    *(bytes<0>*)<sym> = t663;

    // 0x1424db302: add edi, edx
    *(bytes<0>*)<sym> = t664;

    // 0x1424db304: test edi, 0x7fff
    *(bytes<0>*)<sym> = t665;

    // 0x1424db311: cmp ax, r12w
    *(bytes<0>*)<sym> = t666;

    // 0x1424db31c: cmp word ptr [rbp - 0x10], ax
    *(bytes<0>*)<sym> = t667;

    // 0x1424db323: test r13d, 0x7fff
    *(bytes<0>*)<sym> = t656;

    // 0x1424db337: shr eax, 0xe
    *(bytes<0>*)<sym> = t668;

    // 0x1424db33a: lea edx, [rcx + r9]
    *(bytes<0>*)<sym> = t669;

    // 0x1424db33e: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t670;
    *(uint8_t*)0x7fff001fed36 = t671;
    *(uint8_t*)0x7fff001fed35 = t672;
    *(uint8_t*)0x7fff001fed34 = t673;
    *(uint8_t*)0x7fff001fed33 = t674;
    *(uint8_t*)0x7fff001fed32 = t675;
    *(uint8_t*)0x7fff001fed31 = t676;
    *(uint64_t*)0x7fff001fed30 = v4641;

    // 0x1424db345: add edx, edx
    *(bytes<0>*)<sym> = t677;

    // 0x1424db350: cmp r14w, r12w
    *(bytes<0>*)<sym> = t678;

    // 0x1424db357: test ebx, 0x7fff
    *(bytes<0>*)<sym> = t679;

    // 0x1424db375: movzx eax, cl
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x1424db378: shl eax, 0x1e
    *(bytes<0>*)<sym> = t682;

    // 0x1424db380: and esi, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x1424db382: or esi, eax
    *(bytes<0>*)<sym> = t684;

    // 0x1424db384: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = t685;
    *(uint8_t*)0x7fff001fee16 = t686;
    *(uint8_t*)0x7fff001fee15 = t687;
    *(uint8_t*)0x7fff001fee14 = t688;
    *(uint32_t*)0x7fff001fee14 = v4779;

    // 0x1424db3f0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424db407: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4794;

    // 0x1424db42d: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4883;

    // 0x1424db43e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424db483: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424db48e: mov dword ptr [rbp - 0xac], ecx
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x1424db4a7: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5118;

    // 0x1424db4bd: lea r10d, [r11 + r13]
    *(bytes<0>*)<sym> = t689;

    // 0x1424db4c1: and r10d, edx
    *(bytes<0>*)<sym> = t690;

    // 0x1424db4c4: lea ecx, [r11 + r13]
    *(bytes<0>*)<sym> = t689;

    // 0x1424db4c8: add ecx, 0x10
    *(bytes<0>*)<sym> = t691;

    // 0x1424db4cb: and ecx, edx
    *(bytes<0>*)<sym> = t692;

    // 0x1424db4ec: cmp esi, r10d
    *(bytes<0>*)<sym> = t693;

    // 0x1424db4f2: add r9d, edx
    *(bytes<0>*)<sym> = t694;

    // 0x1424db4f5: add r8d, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x1424db4fb: and r10d, r11d
    *(bytes<0>*)<sym> = t696;

    // 0x1424db500: cmp ecx, 0x10
    *(bytes<0>*)<sym> = t697;

    // 0x1424db507: add r8d, esi
    *(bytes<0>*)<sym> = t698;

    // 0x1424db525: cmp ebx, r10d
    *(bytes<0>*)<sym> = t699;

    // 0x1424db52b: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t700;

    // 0x1424db53b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t701;

    // 0x1424db565: movzx ecx, sil
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x1424db5f6: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5548;

    // 0x1424db6ed: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5831;

    // 0x1424db6f5: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v5846;

    // 0x1424db6ff: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t704;
    *(uint8_t*)0x7fff001fed9e = t705;
    *(uint8_t*)0x7fff001fed9d = t706;
    *(uint8_t*)0x7fff001fed9c = t707;
    *(uint8_t*)0x7fff001fed9b = t708;
    *(uint8_t*)0x7fff001fed9a = t709;
    *(uint8_t*)0x7fff001fed99 = t710;
    *(uint64_t*)0x7fff001fed98 = v5861;

    // 0x1424db755: cmp rbx, rcx
    *(bytes<0>*)<sym> = t711;

    // 0x1424db760: and ecx, esi
    *(bytes<0>*)<sym> = t712;

    // 0x1424db765: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t713;
    *(uint8_t*)0x7fff001fede6 = t714;
    *(uint8_t*)0x7fff001fede5 = t715;
    *(uint8_t*)0x7fff001fede4 = t716;
    *(uint8_t*)0x7fff001fede3 = t717;
    *(uint8_t*)0x7fff001fede2 = t718;
    *(uint8_t*)0x7fff001fede1 = t719;
    *(uint64_t*)0x7fff001fede0 = v5978;

    // 0x1424db7d2: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v6110;

    // 0x1424db7f9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe7c6b6eafa265baa;

    // 0x1424db847: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1172f864adb6ff7e;

    // 0x1424db851: mov dword ptr [rbp - 0xa4], r10d
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1424db88e: mov dword ptr [rcx + rdi], eax
    *(uint8_t*)0x7fff001fedc3 = t685;
    *(uint8_t*)0x7fff001fedc2 = t686;
    *(uint8_t*)0x7fff001fedc1 = t687;
    *(uint32_t*)0x7fff001fedc0 = v4779;

    // 0x1424db8a5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7939b6595139c5aa;

    // 0x1424db8b0: mov dword ptr [rbp - 0x1c], ecx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1424db8bf: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v6375;

    // 0x1424db8f2: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v6444;

    // 0x1424db943: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v6541;

    // 0x1424db99f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6651;

    // 0x1424db9b4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t720;
    *(uint8_t*)0x7fff001fee06 = t721;
    *(uint8_t*)0x7fff001fee05 = t722;
    *(uint8_t*)0x7fff001fee04 = t723;
    *(uint8_t*)0x7fff001fee03 = t724;
    *(uint8_t*)0x7fff001fee02 = t725;
    *(uint8_t*)0x7fff001fee01 = t726;
    *(uint64_t*)0x7fff001fee00 = v6684;

    // 0x1424db9c8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6707;

    // 0x1424dba48: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6864;

    // 0x1424dba60: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5c95d36ce92f1be5;

    // 0x1424dbaa5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd8a7f9c3d3dd9598;

    // 0x1424dbad9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbb = v6321;
    *(uint8_t*)0x7fff001fedba = v6322;
    *(uint8_t*)0x7fff001fedb9 = v6323;
    *(uint64_t*)0x7fff001fedb8 = v7038;

    // 0x1424dbaef: mov qword ptr [rbx + r15], rcx
    *(uint64_t*)0x7fff001fedc0 = v7051;

    // 0x1424dbb09: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x35da529fc675522e;

    // 0x1424dbb88: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t727;
    *(uint8_t*)0x7fff001fee06 = t728;
    *(uint8_t*)0x7fff001fee05 = t729;
    *(uint8_t*)0x7fff001fee04 = t730;
    *(uint8_t*)0x7fff001fee03 = t731;
    *(uint8_t*)0x7fff001fee02 = t732;
    *(uint8_t*)0x7fff001fee01 = t733;
    *(uint64_t*)0x7fff001fee00 = v7261;

    // 0x1424dbc30: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t734;
    *(uint8_t*)0x7fff001fee46 = t735;
    *(uint8_t*)0x7fff001fee45 = t736;
    *(uint8_t*)0x7fff001fee44 = t737;
    *(uint8_t*)0x7fff001fee43 = t738;
    *(uint8_t*)0x7fff001fee42 = t739;
    *(uint8_t*)0x7fff001fee41 = t740;
    *(uint64_t*)0x7fff001fee40 = v7269;

    // 0x1424dbc33: mov qword ptr [rdx + 8], rdi
    *(uint64_t*)0x7fff001fee48 = v7412;

    // 0x1424dbc40: movzx edx, dl
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x1424dbc53: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t743;
    *(uint8_t*)0x7fff001fee76 = t744;
    *(uint8_t*)0x7fff001fee75 = t745;
    *(uint8_t*)0x7fff001fee74 = t746;
    *(uint8_t*)0x7fff001fee73 = t747;
    *(uint8_t*)0x7fff001fee72 = t748;
    *(uint8_t*)0x7fff001fee71 = t749;
    *(uint64_t*)0x7fff001fee70 = v7492;

    // 0x1424dbc8f: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t750;
    *(uint8_t*)0x7fff001fef2e = t751;
    *(uint8_t*)0x7fff001fef2d = t752;
    *(uint8_t*)0x7fff001fef2c = t753;
    *(uint8_t*)0x7fff001fef2b = t754;
    *(uint8_t*)0x7fff001fef2a = t755;
    *(uint8_t*)0x7fff001fef29 = t756;
    *(uint64_t*)0x7fff001fef28 = v7558;

    // 0x1424dbcb2: shl r9d, 0xf
    *(bytes<0>*)<sym> = t757;

    // 0x1424dbcb6: add r9d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t758;

    // 0x1424dbcc2: and r9d, esi
    *(bytes<0>*)<sym> = t759;

    // 0x1424dbcc5: movzx esi, byte ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t760;

    // 0x1424dbccc: shl esi, 0x1e
    *(bytes<0>*)<sym> = t761;

    // 0x1424dbccf: or r9d, esi
    *(bytes<0>*)<sym> = t762;

    // 0x1424dbd09: mov qword ptr [rax + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v7697;

    // 0x1424dbd55: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7766;

    // 0x1424dbd6d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7799;

    // 0x1424dbd86: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7832;

    // 0x1424dbdab: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7879;

    // 0x1424dbdce: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v7154;

    // 0x1424dbde2: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t763;
    *(uint8_t*)0x7fff001fef66 = t764;
    *(uint8_t*)0x7fff001fef65 = t765;
    *(uint8_t*)0x7fff001fef64 = t766;
    *(uint8_t*)0x7fff001fef63 = t767;
    *(uint8_t*)0x7fff001fef62 = t768;
    *(uint8_t*)0x7fff001fef61 = t769;
    *(uint64_t*)0x7fff001fef60 = v7969;

    // 0x1424dbe25: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t770;
    *(uint8_t*)0x7fff001fefb6 = t771;
    *(uint8_t*)0x7fff001fefb5 = t772;
    *(uint8_t*)0x7fff001fefb4 = t773;
    *(uint8_t*)0x7fff001fefb3 = t774;
    *(uint8_t*)0x7fff001fefb2 = t775;
    *(uint8_t*)0x7fff001fefb1 = t776;
    *(uint64_t*)0x7fff001fefb0 = v8074;

    // 0x1424dbeb8: sub r10d, r8d
    *(bytes<0>*)<sym> = t777;

    // 0x1424dbebf: add r10d, r8d
    *(bytes<0>*)<sym> = t778;

    // 0x1424dbec4: sub esi, r10d
    *(bytes<0>*)<sym> = t779;

    // 0x1424dbed1: sub ecx, r10d
    *(bytes<0>*)<sym> = t780;

    // 0x1424dbee4: sub eax, r10d
    *(bytes<0>*)<sym> = t781;

    // 0x1424dbeee: add ecx, 0x9464315
    *(bytes<0>*)<sym> = t782;

    // 0x1424dbf0a: mov dword ptr [r10 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t783;
    *(uint8_t*)0x7fff001fefda = t784;
    *(uint8_t*)0x7fff001fefd9 = t785;
    *(uint32_t*)0x7fff001fefd8 = v8244;

    // 0x1424dbf19: sub edx, r8d
    *(bytes<0>*)<sym> = t786;

    // 0x1424dbf20: add edx, r8d
    *(bytes<0>*)<sym> = t787;

    // 0x1424dbf27: sub edi, edx
    *(bytes<0>*)<sym> = t788;

    // 0x1424dbf46: sub ecx, edx
    *(bytes<0>*)<sym> = t789;

    // 0x1424dbf52: sub r15d, edx
    *(bytes<0>*)<sym> = t790;

    // 0x1424dbf69: mov dword ptr [r10 + 0x19c], r15d
    *(uint8_t*)0x7fff001fefdf = t791;
    *(uint8_t*)0x7fff001fefde = t792;
    *(uint8_t*)0x7fff001fefdd = t793;
    *(uint8_t*)0x7fff001fefdc = t794;
    *(uint32_t*)0x7fff001fefdc = v8406;

    // 0x1424dbf74: mov dword ptr [r10 + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0x271f2113;

    // 0x1424dbf92: mov qword ptr [r10 + 0x1a4], rax
    *(uint64_t*)0x7fff001fefe4 = v8579;

    // 0x1403e4d66: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1403e4d6a;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t795;
    *(uint8_t*)0x7fff001feff6 = t796;
    *(uint8_t*)0x7fff001feff5 = t797;
    *(uint8_t*)0x7fff001feff4 = t798;
    *(uint8_t*)0x7fff001feff3 = t799;
    *(uint8_t*)0x7fff001feff2 = t800;
    *(uint8_t*)0x7fff001feff1 = t801;
    *(uint64_t*)0x7fff001feff0 = v8786;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t802;
    *(uint8_t*)0x7fff001fefee = t803;
    *(uint8_t*)0x7fff001fefed = t804;
    *(uint8_t*)0x7fff001fefec = t805;
    *(uint8_t*)0x7fff001fefeb = t806;
    *(uint8_t*)0x7fff001fefea = t807;
    *(uint8_t*)0x7fff001fefe9 = t808;
    *(uint64_t*)0x7fff001fefe8 = v8762;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t809;
    *(uint8_t*)0x7fff001fefe6 = t810;
    *(uint8_t*)0x7fff001fefe5 = t811;
    *(uint8_t*)0x7fff001fefe3 = t812;
    *(uint8_t*)0x7fff001fefe2 = t813;
    *(uint8_t*)0x7fff001fefe1 = t814;
    *(uint64_t*)0x7fff001fefe0 = v8770;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t815;
    *(uint8_t*)0x7fff001fefde = t816;
    *(uint8_t*)0x7fff001fefdd = t817;
    *(uint8_t*)0x7fff001fefdc = t818;
    *(uint8_t*)0x7fff001fefdb = t819;
    *(uint8_t*)0x7fff001fefda = t820;
    *(uint8_t*)0x7fff001fefd9 = t821;
    *(uint64_t*)0x7fff001fefd8 = v8802;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t822;
    *(uint8_t*)0x7fff001fefd6 = t823;
    *(uint8_t*)0x7fff001fefd5 = t824;
    *(uint8_t*)0x7fff001fefd4 = t825;
    *(uint8_t*)0x7fff001fefd3 = t826;
    *(uint8_t*)0x7fff001fefd2 = t827;
    *(uint8_t*)0x7fff001fefd1 = t828;
    *(uint64_t*)0x7fff001fefd0 = v8800;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v8806;

    // 0x1403e4d72: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1403e4d77;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8917;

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
    *(uint8_t*)0x7fff001fee77 = 0x5b;
    *(uint8_t*)0x7fff001fee76 = 0x8c;
    *(uint8_t*)0x7fff001fee75 = 0x3f;
    *(uint8_t*)0x7fff001fee74 = 0xb5;
    *(uint8_t*)0x7fff001fee73 = 0x56;
    *(uint8_t*)0x7fff001fee72 = 0x33;
    *(uint8_t*)0x7fff001fee71 = 0x34;
    *(uint64_t*)0x7fff001fee70 = v8902;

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
    *(uint64_t*)0x7fff001fee88 = v8760;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t829;
    *(uint8_t*)0x7fff001fee96 = t830;
    *(uint8_t*)0x7fff001fee95 = t831;
    *(uint8_t*)0x7fff001fee94 = t832;
    *(uint8_t*)0x7fff001fee93 = t833;
    *(uint8_t*)0x7fff001fee92 = t834;
    *(uint8_t*)0x7fff001fee91 = t835;
    *(uint64_t*)0x7fff001fee90 = v8959;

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
    *(uint8_t*)0x7fff001feecf = t836;
    *(uint8_t*)0x7fff001feece = t837;
    *(uint8_t*)0x7fff001feecd = t838;
    *(uint8_t*)0x7fff001feecc = t839;
    *(uint8_t*)0x7fff001feecb = t840;
    *(uint8_t*)0x7fff001feeca = t841;
    *(uint8_t*)0x7fff001feec9 = t842;
    *(uint64_t*)0x7fff001feec8 = v8956;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8898;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9174;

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
    *(uint64_t*)0x7fff001fee30 = v9188;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9222;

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
    *(uint64_t*)0x7fff001fee28 = v9235;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t843;
    *(uint8_t*)0x7fff001fee26 = t844;
    *(uint8_t*)0x7fff001fee25 = t845;
    *(uint8_t*)0x7fff001fee24 = t846;
    *(uint8_t*)0x7fff001fee23 = t847;
    *(uint8_t*)0x7fff001fee22 = t848;
    *(uint8_t*)0x7fff001fee21 = t849;
    *(uint64_t*)0x7fff001fee20 = v8950;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v9297;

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
    *(uint8_t*)0x7fff001fef2f = t850;
    *(uint8_t*)0x7fff001fef2e = t851;
    *(uint8_t*)0x7fff001fef2d = t852;
    *(uint8_t*)0x7fff001fef2c = t853;
    *(uint8_t*)0x7fff001fef2b = t854;
    *(uint8_t*)0x7fff001fef2a = t855;
    *(uint8_t*)0x7fff001fef29 = t856;
    *(uint64_t*)0x7fff001fef28 = v8780;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v9313;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t857;
    *(uint8_t*)0x7fff001fef3e = t858;
    *(uint8_t*)0x7fff001fef3d = t859;
    *(uint8_t*)0x7fff001fef3c = t860;
    *(uint8_t*)0x7fff001fef3b = t861;
    *(uint8_t*)0x7fff001fef3a = t862;
    *(uint8_t*)0x7fff001fef39 = t863;
    *(uint64_t*)0x7fff001fef38 = v8784;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t864;
    *(uint8_t*)0x7fff001fef46 = t865;
    *(uint8_t*)0x7fff001fef45 = t866;
    *(uint8_t*)0x7fff001fef44 = t867;
    *(uint8_t*)0x7fff001fef43 = t868;
    *(uint8_t*)0x7fff001fef42 = t869;
    *(uint8_t*)0x7fff001fef41 = t870;
    *(uint64_t*)0x7fff001fef40 = v8962;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8788;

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
    *(uint8_t*)0x7fff001fef67 = t871;
    *(uint8_t*)0x7fff001fef66 = t872;
    *(uint8_t*)0x7fff001fef65 = t873;
    *(uint8_t*)0x7fff001fef64 = t874;
    *(uint8_t*)0x7fff001fef63 = t875;
    *(uint8_t*)0x7fff001fef62 = t876;
    *(uint8_t*)0x7fff001fef61 = t877;
    *(uint64_t*)0x7fff001fef60 = v8792;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v8794;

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
    *(uint8_t*)0x7fff001fef97 = t878;
    *(uint8_t*)0x7fff001fef96 = t879;
    *(uint8_t*)0x7fff001fef95 = t880;
    *(uint8_t*)0x7fff001fef94 = t881;
    *(uint8_t*)0x7fff001fef93 = t882;
    *(uint8_t*)0x7fff001fef92 = t883;
    *(uint8_t*)0x7fff001fef91 = t884;
    *(uint64_t*)0x7fff001fef90 = v9310;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t885;
    *(uint8_t*)0x7fff001fef9e = t886;
    *(uint8_t*)0x7fff001fef9d = t887;
    *(uint8_t*)0x7fff001fef9c = t888;
    *(uint8_t*)0x7fff001fef9b = t889;
    *(uint8_t*)0x7fff001fef9a = t890;
    *(uint8_t*)0x7fff001fef99 = t891;
    *(uint64_t*)0x7fff001fef98 = v8953;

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
    *(uint8_t*)0x7fff001fefb7 = t892;
    *(uint8_t*)0x7fff001fefb6 = t893;
    *(uint8_t*)0x7fff001fefb5 = t894;
    *(uint8_t*)0x7fff001fefb4 = t895;
    *(uint8_t*)0x7fff001fefb3 = t896;
    *(uint8_t*)0x7fff001fefb2 = t897;
    *(uint8_t*)0x7fff001fefb1 = t898;
    *(uint64_t*)0x7fff001fefb0 = v8806;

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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e4d81: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9584;

    // 0x141089645: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9617;

    // 0x141089653: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9636;

    // 0x141089668: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc0;
    *(uint8_t*)0x7fff001fefe6 = 0x17;
    *(uint8_t*)0x7fff001fefe5 = 0x56;
    *(uint8_t*)0x7fff001fefe3 = 0x65;
    *(uint8_t*)0x7fff001fefe2 = 0x4c;
    *(uint8_t*)0x7fff001fefe1 = 0xc2;
    *(uint64_t*)0x7fff001fefe0 = v9651;

    // 0x140c09058: push rbp
    *(uint8_t*)0x7fff001fee37 = t871;
    *(uint8_t*)0x7fff001fee36 = t872;
    *(uint8_t*)0x7fff001fee35 = t873;
    *(uint8_t*)0x7fff001fee34 = t874;
    *(uint8_t*)0x7fff001fee33 = t875;
    *(uint8_t*)0x7fff001fee32 = t876;
    *(uint8_t*)0x7fff001fee31 = t877;
    *(uint64_t*)0x7fff001fee30 = v8792;

    // 0x140c09067: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x37;
    *(uint8_t*)0x7fff001fec96 = 0x1a;
    *(uint8_t*)0x7fff001fec95 = 0x3f;
    *(uint8_t*)0x7fff001fec94 = 0x2;
    *(uint8_t*)0x7fff001fec93 = 0x25;
    *(uint8_t*)0x7fff001fec92 = 0xfd;
    *(uint8_t*)0x7fff001fec91 = 0x7;
    *(uint64_t*)0x7fff001fec90 = v9712;

    // 0x140c09073: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t899;
    *(uint8_t*)0x7fff001fed9e = t900;
    *(uint8_t*)0x7fff001fed9d = t901;
    *(uint8_t*)0x7fff001fed9c = t902;
    *(uint8_t*)0x7fff001fed9b = t903;
    *(uint8_t*)0x7fff001fed9a = t904;
    *(uint8_t*)0x7fff001fed99 = t905;
    *(uint64_t*)0x7fff001fed98 = v9725;

    // 0x140c090a1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4b1b0c91ab017039;

    // 0x140c090a4: setb byte ptr [rbp - 0x31]
    *(uint8_t*)0x7fff001fedff = 0x0;

    // 0x140c090b4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4b1b0c91ab01703a;

    // 0x140c090eb: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe64057b830a30c98;

    // 0x140c0911d: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x1;
    *(uint8_t*)0x7fff001febc3 = 0x40;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x3d;
    *(uint64_t*)0x7fff001febc0 = v9870;

    // 0x140c0912f: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v9891;

    // 0x140c0913d: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xee;
    *(uint64_t*)0x7fff001fec08 = v9580;

    // 0x140c0914c: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = t906;
    *(uint8_t*)0x7fff001febe6 = t907;
    *(uint8_t*)0x7fff001febe5 = t908;
    *(uint8_t*)0x7fff001febe4 = t909;
    *(uint8_t*)0x7fff001febe3 = t910;
    *(uint8_t*)0x7fff001febe2 = t911;
    *(uint8_t*)0x7fff001febe1 = t912;
    *(uint64_t*)0x7fff001febe0 = v9927;

    // 0x140c0915b: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = t913;
    *(uint8_t*)0x7fff001febde = t914;
    *(uint8_t*)0x7fff001febdd = t915;
    *(uint8_t*)0x7fff001febdc = t916;
    *(uint8_t*)0x7fff001febdb = t917;
    *(uint8_t*)0x7fff001febda = t918;
    *(uint8_t*)0x7fff001febd9 = t919;
    *(uint64_t*)0x7fff001febd8 = v9940;

    // 0x140c0916a: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v9953;

    // 0x140c09179: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = t920;
    *(uint8_t*)0x7fff001febce = t921;
    *(uint8_t*)0x7fff001febcd = t922;
    *(uint8_t*)0x7fff001febcc = t923;
    *(uint8_t*)0x7fff001febcb = t924;
    *(uint8_t*)0x7fff001febca = t925;
    *(uint8_t*)0x7fff001febc9 = t926;
    *(uint64_t*)0x7fff001febc8 = v9966;

    // 0x140c09188: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t927;
    *(uint8_t*)0x7fff001fec9e = t928;
    *(uint8_t*)0x7fff001fec9d = t929;
    *(uint8_t*)0x7fff001fec9c = t930;
    *(uint8_t*)0x7fff001fec9b = t931;
    *(uint8_t*)0x7fff001fec9a = t932;
    *(uint8_t*)0x7fff001fec99 = t933;
    *(uint64_t*)0x7fff001fec98 = v9979;

    // 0x140c09197: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x45;
    *(uint8_t*)0x7fff001febee = 0x85;
    *(uint8_t*)0x7fff001febed = 0xe7;
    *(uint8_t*)0x7fff001febec = 0xa5;
    *(uint8_t*)0x7fff001febeb = 0x95;
    *(uint8_t*)0x7fff001febea = 0x94;
    *(uint8_t*)0x7fff001febe9 = 0x9e;
    *(uint64_t*)0x7fff001febe8 = v9992;

    // 0x140c091ab: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10007;

    // 0x140c092c2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10294;

    // 0x140c09324: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10397;

    // 0x140c0938f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v10520;

    // 0x140c093ee: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10621;

    // 0x140c09453: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x90;
    *(uint8_t*)0x7fff001fec06 = 0x84;
    *(uint8_t*)0x7fff001fec05 = 0xd3;
    *(uint8_t*)0x7fff001fec04 = 0x5a;
    *(uint8_t*)0x7fff001fec03 = 0xbc;
    *(uint8_t*)0x7fff001fec02 = 0x87;
    *(uint8_t*)0x7fff001fec01 = 0x24;
    *(uint64_t*)0x7fff001fec00 = v10732;

    // 0x140c09477: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x87;
    *(uint8_t*)0x7fff001febfe = 0xa1;
    *(uint8_t*)0x7fff001febfd = 0x16;
    *(uint8_t*)0x7fff001febfc = 0xc2;
    *(uint8_t*)0x7fff001febfb = 0x54;
    *(uint8_t*)0x7fff001febfa = 0x59;
    *(uint8_t*)0x7fff001febf9 = 0xa0;
    *(uint64_t*)0x7fff001febf8 = v10769;

    // 0x140c09492: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x42;
    *(uint8_t*)0x7fff001febf6 = 0x6d;
    *(uint8_t*)0x7fff001febf5 = 0xc6;
    *(uint8_t*)0x7fff001febf4 = 0xe6;
    *(uint8_t*)0x7fff001febf3 = 0x72;
    *(uint8_t*)0x7fff001febf2 = 0xfd;
    *(uint8_t*)0x7fff001febf1 = 0x40;
    *(uint64_t*)0x7fff001febf0 = v10796;

    // 0x140c094a6: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001febb8 = v10815;

    // 0x140c094b7: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v10431;

    // 0x140c094d1: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v9812;

    // 0x140c094f9: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v9738;

    // 0x140c09524: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v9833;

    // 0x140c09543: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xc0;
    *(uint8_t*)0x7fff001fecd6 = 0x17;
    *(uint8_t*)0x7fff001fecd5 = 0x56;
    *(uint8_t*)0x7fff001fecd4 = 0x8f;
    *(uint8_t*)0x7fff001fecd3 = 0x65;
    *(uint8_t*)0x7fff001fecd2 = 0x4c;
    *(uint8_t*)0x7fff001fecd1 = 0xc2;
    *(uint64_t*)0x7fff001fecd0 = v9740;

    // 0x140c09591: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v11136;

    // 0x140c095a8: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10110;

    // 0x140c095ac: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v11159;

    // 0x140c095be: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v11209;

    // 0x140c095ca: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v10202;

    // 0x140c0961d: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09626: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0965b: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0967c: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c096d5: mov dword ptr [rbp - 0x138], esi
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140c096f8: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09714: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09734: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0973d: mov dword ptr [rbp - 0x130], esi
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x140c09755: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09760: cmp word ptr [rbp - 0xe0], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09778: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c097af: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c097c6: cmp word ptr [rbp - 4], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09823: cmp word ptr [rbp - 0x138], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09847: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09864: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0987a: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09882: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0989c: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c098b7: cmp word ptr [rbp - 0x58], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c098d5: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09958: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09964: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09981: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09987: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09a83: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x9f;
    *(uint8_t*)0x7fff001fec16 = 0x7b;
    *(uint8_t*)0x7fff001fec15 = 0x3a;
    *(uint8_t*)0x7fff001fec14 = 0x27;
    *(uint8_t*)0x7fff001fec13 = 0xb5;
    *(uint8_t*)0x7fff001fec12 = 0x5d;
    *(uint8_t*)0x7fff001fec11 = 0x85;
    *(uint64_t*)0x7fff001fec10 = v12976;

    // 0x140c09aac: mov dword ptr [rbp - 0x40], r8d
    *(uint32_t*)0x7fff001fedf0 = 0x71c5ce21;

    // 0x140c09ad0: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v13017;

    // 0x140c09aea: cmp dx, si
    *(bytes<0>*)<sym> = 0xfddf;

    // 0x140c09af3: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09b26: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v13223;

    // 0x140c09b3b: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140c09b45: cmp cx, dx
    *(bytes<0>*)<sym> = 0xfe8d;

    // 0x140c09b58: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x173;

    // 0x140c09b6c: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09b7f: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09bd5: cmp r14w, dx
    *(bytes<0>*)<sym> = 0xfce4;

    // 0x140c09bea: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x31c;

    // 0x140c09bfa: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09c11: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09c6e: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09c75: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x1ce21;

    // 0x140c09c92: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13799;

    // 0x140c09cf7: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x83;
    *(uint8_t*)0x7fff001fec1e = 0xd1;
    *(uint8_t*)0x7fff001fec1d = 0xc4;
    *(uint8_t*)0x7fff001fec1c = 0xcf;
    *(uint8_t*)0x7fff001fec1b = 0xbe;
    *(uint8_t*)0x7fff001fec1a = 0xf6;
    *(uint8_t*)0x7fff001fec19 = 0xd4;
    *(uint64_t*)0x7fff001fec18 = v13908;

    // 0x140c09d15: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v13933;

    // 0x140c09d22: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v13972;

    // 0x140c09d8a: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09d94: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09d9b: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140c09dbc: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09dc3: mov dword ptr [rbp - 0x70], r8d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140c09dda: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09e20: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v14344;

    // 0x140c09e32: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v14379;

    // 0x140c09e43: mov dword ptr [rbp - 0x140], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140c09e4b: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09e55: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140c09e68: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09e73: mov dword ptr [rbp - 0x128], r10d
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x140c09e8f: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09ea1: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09eb8: cmp word ptr [rbp - 4], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09ed1: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09efd: cmp word ptr [rbp - 0x68], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09f13: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09f75: cmp word ptr [rbp - 0x130], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09f98: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09fb9: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09fd0: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09fd7: cmp word ptr [rbp - 0x58], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c09ff4: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a007: cmp word ptr [rbp - 8], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a01e: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a0a6: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a0ae: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a0cc: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a0d1: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a0fd: mov dword ptr [rbp - 0x18c], r8d
    *(uint8_t*)0x7fff001feca7 = 0xcd;
    *(uint8_t*)0x7fff001feca6 = 0x22;
    *(uint8_t*)0x7fff001feca5 = 0x5f;
    *(uint8_t*)0x7fff001feca4 = 0x46;
    *(uint32_t*)0x7fff001feca4 = 0xcd225f46;

    // 0x140c0a162: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x7f;
    *(uint8_t*)0x7fff001fec26 = 0x86;
    *(uint8_t*)0x7fff001fec25 = 0xab;
    *(uint8_t*)0x7fff001fec24 = 0xb4;
    *(uint8_t*)0x7fff001fec23 = 0x72;
    *(uint8_t*)0x7fff001fec22 = 0x99;
    *(uint8_t*)0x7fff001fec21 = 0x67;
    *(uint64_t*)0x7fff001fec20 = v15582;

    // 0x140c0a1b4: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a1ba: cmp si, ax
    *(bytes<0>*)<sym> = 0x35;

    // 0x140c0a202: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a220: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x26b;

    // 0x140c0a262: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a276: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a288: cmp dx, si
    *(bytes<0>*)<sym> = 0x1b8;

    // 0x140c0a2dd: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a2e3: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0a305: mov dword ptr [rbp - 0x188], ebx
    *(uint8_t*)0x7fff001fecab = 0xdb;
    *(uint8_t*)0x7fff001fecaa = 0x89;
    *(uint8_t*)0x7fff001feca9 = 0xac;
    *(uint8_t*)0x7fff001feca8 = 0x35;
    *(uint32_t*)0x7fff001feca8 = 0xdb89ac35;

    // 0x140c0a365: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0xff;
    *(uint8_t*)0x7fff001fec2e = 0xb7;
    *(uint8_t*)0x7fff001fec2d = 0xc3;
    *(uint8_t*)0x7fff001fec2c = 0xbf;
    *(uint8_t*)0x7fff001fec2b = 0x11;
    *(uint8_t*)0x7fff001fec2a = 0x60;
    *(uint8_t*)0x7fff001fec29 = 0xf0;
    *(uint64_t*)0x7fff001fec28 = v16375;

    // 0x140c0a3ad: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0xdc;
    *(uint8_t*)0x7fff001fec36 = 0x52;
    *(uint8_t*)0x7fff001fec35 = 0xec;
    *(uint8_t*)0x7fff001fec34 = 0xc8;
    *(uint8_t*)0x7fff001fec33 = 0x85;
    *(uint8_t*)0x7fff001fec32 = 0xa2;
    *(uint8_t*)0x7fff001fec31 = 0xb3;
    *(uint64_t*)0x7fff001fec30 = v16446;

    // 0x140c0a4d9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xaabc23f9987cca63;

    // 0x140c0a4e9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v16808;

    // 0x140c0a5aa: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17025;

    // 0x140c0a5c5: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = t934;
    *(uint8_t*)0x7fff001fec3e = t935;
    *(uint8_t*)0x7fff001fec3d = t936;
    *(uint8_t*)0x7fff001fec3c = t937;
    *(uint8_t*)0x7fff001fec3b = t938;
    *(uint8_t*)0x7fff001fec3a = t939;
    *(uint8_t*)0x7fff001fec39 = t940;
    *(uint64_t*)0x7fff001fec38 = v17057;

    // 0x140c0a60f: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t941;
    *(uint8_t*)0x7fff001fec46 = t942;
    *(uint8_t*)0x7fff001fec45 = t943;
    *(uint8_t*)0x7fff001fec44 = t944;
    *(uint8_t*)0x7fff001fec43 = t945;
    *(uint8_t*)0x7fff001fec42 = t946;
    *(uint8_t*)0x7fff001fec41 = t947;
    *(uint64_t*)0x7fff001fec40 = v17151;

    // 0x140c0a641: movzx ecx, bl
    *(bytes<0>*)<sym> = t948;
    *(bytes<0>*)<sym> = t949;

    // 0x140c0a644: and r10d, ecx
    *(bytes<0>*)<sym> = t950;

    // 0x140c0a647: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t951;
    *(uint8_t*)0x7fff001fecfe = t952;
    *(uint8_t*)0x7fff001fecfd = t953;
    *(uint8_t*)0x7fff001fecfc = t954;
    *(uint8_t*)0x7fff001fecfb = t955;
    *(uint8_t*)0x7fff001fecfa = t956;
    *(uint8_t*)0x7fff001fecf9 = t957;
    *(uint64_t*)0x7fff001fecf8 = v17218;

    // 0x140c0a67b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2bc9dc594dc81eee;

    // 0x140c0a77e: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17585;

    // 0x140c0a7a1: and ecx, esi
    *(bytes<0>*)<sym> = t958;

    // 0x140c0a7a6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t959;
    *(uint8_t*)0x7fff001fedf6 = t960;
    *(uint8_t*)0x7fff001fedf5 = t961;
    *(uint8_t*)0x7fff001fedf4 = t962;
    *(uint8_t*)0x7fff001fedf3 = t963;
    *(uint8_t*)0x7fff001fedf2 = t964;
    *(uint8_t*)0x7fff001fedf1 = t965;
    *(uint64_t*)0x7fff001fedf0 = v17624;

    // 0x140c0a869: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v17865;

    // 0x140c0a883: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8e3b2aefc47ffc30;

    // 0x140c0a8c8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x60b22bb5de0b08b0;

    // 0x140c0a908: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xadc886fb7a8960e6;

    // 0x140c0a941: mov qword ptr [rbp - 0x1d8], r15
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v18113;

    // 0x140c0a989: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t966;
    *(uint8_t*)0x7fff001fec56 = t967;
    *(uint8_t*)0x7fff001fec55 = t968;
    *(uint8_t*)0x7fff001fec54 = t969;
    *(uint8_t*)0x7fff001fec53 = t970;
    *(uint8_t*)0x7fff001fec52 = t971;
    *(uint8_t*)0x7fff001fec51 = t972;
    *(uint64_t*)0x7fff001fec50 = v18221;

    // 0x140c0a9b9: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18277;

    // 0x140c0a9cf: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v18317;

    // 0x140c0a9e0: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v18258;

    // 0x140c0aa08: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v18399;

    // 0x140c0aa16: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v18428;

    // 0x140c0aa30: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v18495;

    // 0x140c0aa4d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v18556;

    // 0x140c0aaaa: mov dword ptr [rbp - 0xd8], edx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140c0ab00: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v18817;

    // 0x140c0ab0f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v18849;

    // 0x140c0ab13: and dword ptr [rbp - 0x158], r14d
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x140c0ab24: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v18881;

    // 0x140c0ab39: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v18913;

    // 0x140c0ab4b: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18955;

    // 0x140c0ab6e: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v19010;

    // 0x140c0ab7d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19032;

    // 0x140c0ab8a: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v19054;

    // 0x140c0ab9a: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19074;

    // 0x140c0aba6: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19096;

    // 0x140c0abb1: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19116;

    // 0x140c0abc1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19138;

    // 0x140c0abc8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v19156;

    // 0x140c0abe0: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v19192;

    // 0x140c0abf2: cmp dword ptr [rbp - 0x148], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0abfe: mov dword ptr [rbp - 0x148], edx
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x140c0ac0b: mov dword ptr [rbp - 0x170], r9d
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x140c0ac24: cmp dword ptr [rbp - 0xd8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ac34: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ac46: cmp dword ptr [rbp - 0x120], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ac51: mov dword ptr [rbp - 0x120], edi
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140c0ac5e: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ac91: cmp dword ptr [rbp - 0x8c], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0aca7: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0acad: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140c0ad00: cmp dword ptr [rbp - 0x90], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ad11: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ad17: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140c0ad61: cmp dword ptr [rbp - 0x58], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ad68: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140c0ad77: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v19765;

    // 0x140c0ade1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v19961;

    // 0x140c0adf2: cmp edi, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ae3b: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ae52: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0ae57: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0aebf: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v20279;

    // 0x140c0aec6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x1a;
    *(uint8_t*)0x7fff001fed9e = 0x5;
    *(uint8_t*)0x7fff001fed9d = 0xd4;
    *(uint8_t*)0x7fff001fed9c = 0x92;
    *(uint8_t*)0x7fff001fed9b = 0x75;
    *(uint8_t*)0x7fff001fed9a = 0x81;
    *(uint8_t*)0x7fff001fed99 = 0xd4;
    *(uint64_t*)0x7fff001fed98 = v20298;

    // 0x140c0aee4: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v20355;

    // 0x140c0af50: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v20540;

    // 0x140c0afb4: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t973;
    *(uint8_t*)0x7fff001fed16 = t974;
    *(uint8_t*)0x7fff001fed15 = t975;
    *(uint8_t*)0x7fff001fed14 = t976;
    *(uint8_t*)0x7fff001fed13 = t977;
    *(uint8_t*)0x7fff001fed12 = t978;
    *(uint8_t*)0x7fff001fed11 = t979;
    *(uint64_t*)0x7fff001fed10 = v20708;

    // 0x140c0afc9: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t980;
    *(uint8_t*)0x7fff001fecde = t981;
    *(uint8_t*)0x7fff001fecdd = t982;
    *(uint8_t*)0x7fff001fecdc = t983;
    *(uint8_t*)0x7fff001fecdb = t984;
    *(uint8_t*)0x7fff001fecda = t985;
    *(uint8_t*)0x7fff001fecd9 = t986;
    *(uint64_t*)0x7fff001fecd8 = v20733;

    // 0x140c0afde: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x19;
    *(uint8_t*)0x7fff001fecce = 0x57;
    *(uint8_t*)0x7fff001feccd = 0x84;
    *(uint8_t*)0x7fff001feccc = 0x6a;
    *(uint8_t*)0x7fff001feccb = 0x62;
    *(uint8_t*)0x7fff001fecca = 0xd7;
    *(uint8_t*)0x7fff001fecc9 = 0x60;
    *(uint64_t*)0x7fff001fecc8 = v20753;

    // 0x140c0afe9: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t987;
    *(uint8_t*)0x7fff001fecbe = t988;
    *(uint8_t*)0x7fff001fecbd = t989;
    *(uint8_t*)0x7fff001fecbc = t990;
    *(uint8_t*)0x7fff001fecbb = t991;
    *(uint8_t*)0x7fff001fecba = t992;
    *(uint8_t*)0x7fff001fecb9 = t993;
    *(uint64_t*)0x7fff001fecb8 = v20772;

    // 0x140c0aff0: add qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t994;
    *(uint8_t*)0x7fff001fee0e = t995;
    *(uint8_t*)0x7fff001fee0d = t996;
    *(uint8_t*)0x7fff001fee0c = t997;
    *(uint8_t*)0x7fff001fee0b = t998;
    *(uint8_t*)0x7fff001fee0a = t999;
    *(uint8_t*)0x7fff001fee09 = t1000;
    *(uint64_t*)0x7fff001fee08 = t389;

    // 0x140c0b01b: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20849;

    // 0x140c0b02d: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20878;

    // 0x140c0b045: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20924;

    // 0x140c0b04c: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20942;

    // 0x140c0b05f: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v20974;

    // 0x140c0b069: cmp dword ptr [rbp - 0x114], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b082: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b08b: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b094: cmp dword ptr [rbp - 0xd8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b0a0: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140c0b0a5: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b0c6: mov dword ptr [rbp - 0xfc], r8d
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x140c0b0d0: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21011;

    // 0x140c0b0d7: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v21050;

    // 0x140c0b0e2: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x140c0b0f1: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21173;

    // 0x140c0b111: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x140c0b119: cmp dword ptr [rbp - 0xc], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b120: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140c0b129: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b132: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21262;

    // 0x140c0b158: mov dword ptr [rbp - 0x104], edx
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x140c0b163: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21339;

    // 0x140c0b176: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21360;

    // 0x140c0b187: mov dword ptr [rbp - 0x184], edx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x140c0b18f: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140c0b1a1: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b1a7: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x140c0b1ac: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b1b5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21457;

    // 0x140c0b1dd: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140c0b1e6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v21526;

    // 0x140c0b1f7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21547;

    // 0x140c0b205: mov dword ptr [rbp - 0xf4], edi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x140c0b210: mov dword ptr [rbp - 0x10c], edx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x140c0b21c: cmp edi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b222: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140c0b227: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b22c: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140c0b24d: mov dword ptr [rbp - 0x17c], edi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x140c0b26d: mov dword ptr [rbp - 0x58], r11d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140c0b283: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v21505;

    // 0x140c0b290: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v21095;

    // 0x140c0b2bf: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140c0b2e3: mov dword ptr [rbp - 0x180], r8d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140c0b2ec: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x140c0b340: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x140c0b34d: cmp edi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b354: mov dword ptr [rbp - 0x48], r8d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140c0b363: cmp dword ptr [rbp - 0x88], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b3c0: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140c0b3e1: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140c0b402: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140c0b40b: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v22085;

    // 0x140c0b414: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140c0b42c: cmp edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b440: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140c0b44c: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x14;

    // 0x140c0b458: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x14;

    // 0x140c0b465: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x29;
    *(uint8_t*)0x7fff001fed72 = 0xb7;
    *(uint8_t*)0x7fff001fed71 = 0xa1;
    *(uint64_t*)0x7fff001fed70 = v22451;

    // 0x140c0b474: cmp dword ptr [rbp - 0x70], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b489: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140c0b4a8: cmp dword ptr [rbp - 0x108], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b4d2: cmp dword ptr [rbp - 0x170], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b4dd: cmp dword ptr [rbp - 0x114], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b4ec: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140c0b4f4: cmp dword ptr [rbp - 0x104], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b503: cmp dword ptr [rbp - 0x100], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b531: cmp dword ptr [rbp - 0xa0], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b547: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b560: cmp dword ptr [rbp - 0xe0], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b579: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b58b: cmp dword ptr [rbp - 0x10c], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b597: cmp dword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b5cc: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b5ea: mov dword ptr [rcx + rdx], esi
    *(uint32_t*)0x7fff001febb8 = 0xdb89ac35;

    // 0x140c0b5f0: mov dword ptr [rbp - 0x78], r11d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140c0b5f6: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b5ff: cmp dword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b632: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b651: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001febbf = 0xdc;
    *(uint8_t*)0x7fff001febbe = 0x52;
    *(uint8_t*)0x7fff001febbd = 0xec;
    *(uint8_t*)0x7fff001febbc = 0xc8;
    *(uint8_t*)0x7fff001febbb = 0x85;
    *(uint8_t*)0x7fff001febba = 0xa2;
    *(uint8_t*)0x7fff001febb9 = 0xb3;
    *(uint64_t*)0x7fff001febb8 = v23056;

    // 0x140c0b65a: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b662: cmp dword ptr [rbp - 0x18], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b67b: cmp r14d, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b685: test dword ptr [rbp - 0xc8], 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b69f: cmp dword ptr [rbp - 0xb0], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b6ae: add dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140c0b6bd: add dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140c0b6ca: cmp dword ptr [rbp - 0x88], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0b7ef: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t1001;
    *(uint8_t*)0x7fff001fee46 = t1002;
    *(uint8_t*)0x7fff001fee45 = t1003;
    *(uint8_t*)0x7fff001fee44 = t1004;
    *(uint8_t*)0x7fff001fee43 = t1005;
    *(uint8_t*)0x7fff001fee42 = t1006;
    *(uint8_t*)0x7fff001fee41 = t1007;
    *(uint64_t*)0x7fff001fee40 = v23587;

    // 0x140c0b7f3: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1008;
    *(uint8_t*)0x7fff001fef36 = t1009;
    *(uint8_t*)0x7fff001fef35 = t1010;
    *(uint8_t*)0x7fff001fef34 = t1011;
    *(uint8_t*)0x7fff001fef33 = t1012;
    *(uint8_t*)0x7fff001fef32 = t1013;
    *(uint8_t*)0x7fff001fef31 = t1014;
    *(uint64_t*)0x7fff001fef30 = v23478;

    // 0x140c0b7fb: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t1015;
    *(uint8_t*)0x7fff001fef3e = t1016;
    *(uint8_t*)0x7fff001fef3d = t1017;
    *(uint8_t*)0x7fff001fef3c = t1018;
    *(uint8_t*)0x7fff001fef3b = t1019;
    *(uint8_t*)0x7fff001fef3a = t1020;
    *(uint8_t*)0x7fff001fef39 = t1021;
    *(uint64_t*)0x7fff001fef38 = v23540;

    // 0x140c0b80a: movzx ecx, dl
    *(bytes<0>*)<sym> = t1022;
    *(bytes<0>*)<sym> = t1023;

    // 0x140c0b81a: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t1024;
    *(uint8_t*)0x7fff001fef46 = t1025;
    *(uint8_t*)0x7fff001fef45 = t1026;
    *(uint8_t*)0x7fff001fef44 = t1027;
    *(uint8_t*)0x7fff001fef43 = t1028;
    *(uint8_t*)0x7fff001fef42 = t1029;
    *(uint8_t*)0x7fff001fef41 = t1030;
    *(uint64_t*)0x7fff001fef40 = v23660;

    // 0x140c0b87a: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t1031;
    *(uint8_t*)0x7fff001fef6e = t1032;
    *(uint8_t*)0x7fff001fef6d = t1033;
    *(uint8_t*)0x7fff001fef6c = t1034;
    *(uint8_t*)0x7fff001fef6b = t1035;
    *(uint8_t*)0x7fff001fef6a = t1036;
    *(uint8_t*)0x7fff001fef69 = t1037;
    *(uint64_t*)0x7fff001fef68 = v23766;

    // 0x140c0b8a5: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1038;
    *(uint8_t*)0x7fff001fef96 = t1039;
    *(uint8_t*)0x7fff001fef95 = t1040;
    *(uint8_t*)0x7fff001fef94 = t1041;
    *(uint8_t*)0x7fff001fef93 = t1042;
    *(uint8_t*)0x7fff001fef92 = t1043;
    *(uint8_t*)0x7fff001fef91 = t1044;
    *(uint64_t*)0x7fff001fef90 = v23801;

    // 0x140c0b8f3: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1045;
    *(uint8_t*)0x7fff001fefb6 = t1046;
    *(uint8_t*)0x7fff001fefb5 = t1047;
    *(uint8_t*)0x7fff001fefb4 = t1048;
    *(uint8_t*)0x7fff001fefb3 = t1049;
    *(uint8_t*)0x7fff001fefb2 = t1050;
    *(uint8_t*)0x7fff001fefb1 = t1051;
    *(uint64_t*)0x7fff001fefb0 = v23884;

    // 0x140c0b93f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x40;
    *(uint8_t*)0x7fff001fefde = 0xc;
    *(uint8_t*)0x7fff001fefdd = 0x8a;
    *(uint8_t*)0x7fff001fefdc = 0xa4;
    *(uint8_t*)0x7fff001fefdb = 0xb1;
    *(uint8_t*)0x7fff001fefda = 0x7d;
    *(uint8_t*)0x7fff001fefd9 = 0x6a;
    *(uint64_t*)0x7fff001fefd8 = v23947;

    // 0x141a5d680: push rbp
    *(uint8_t*)0x7fff001fee37 = t1052;
    *(uint8_t*)0x7fff001fee36 = t1053;
    *(uint8_t*)0x7fff001fee35 = t1054;
    *(uint8_t*)0x7fff001fee34 = t1055;
    *(uint8_t*)0x7fff001fee33 = t1056;
    *(uint8_t*)0x7fff001fee32 = t1057;
    *(uint8_t*)0x7fff001fee31 = t1058;
    *(uint64_t*)0x7fff001fee30 = v24161;

    // 0x141a5d69b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x40;
    *(uint8_t*)0x7fff001fed2e = 0xc;
    *(uint8_t*)0x7fff001fed2d = 0x8a;
    *(uint8_t*)0x7fff001fed2c = 0xa4;
    *(uint8_t*)0x7fff001fed2b = 0xb1;
    *(uint8_t*)0x7fff001fed2a = 0x7d;
    *(uint8_t*)0x7fff001fed29 = 0x6a;
    *(uint64_t*)0x7fff001fed28 = v24190;

    // 0x141a5d6ac: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd2a77a5f8e12fc2d;

    // 0x141a5d6af: setb byte ptr [rbp - 0x29]
    *(uint8_t*)0x7fff001fee07 = 0x1;

    // 0x141a5d6bf: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd2a77a5f8e12fc2e;

    // 0x141a5d6c8: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v24234;
```
