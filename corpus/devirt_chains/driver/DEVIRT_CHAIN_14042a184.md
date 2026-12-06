# Devirtualized pseudocode — chain driver_14042a184

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042a184` |
| seed | `0xbb4169857bf0479b` |
| insns_emulated | `4000` |
| expected_insns | `2225` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2532a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2082 |
| raw mem_writes | 5350 |
| stmts after lifting | 4160 |
| constant-only writes before fold | 2251 |
| constant-only writes after fold  | 2251 |
| byte-stores coalesced | 193 |
| stmts killed by DCE | 1502 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2532c
```

## CSE common sub-expressions

```
    t1 = (v2958 * v2792)
    t2 = zext<?>(v2966)
    t3 = zext<?>(v2969)
    t4 = zext<?>(v2979)
    t5 = zext<?>(v2982)
    t6 = zext<?>(v2991)
    t7 = zext<?>(v3005)
    t8 = zext<?>(v3014)
    t9 = (v3022 >> 0x18)
   t10 = zext<?>(v3031)
   t11 = zext<?>(v3034)
   t12 = (v2977 >> 0x18)
   t13 = concat(0x0, ((v3068 == 0) ? 0x1 : 0x0))
   t14 = concat(0x0, (((~(v3088) & ~(v3092)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3103)
   t16 = zext<?>(v3112)
   t17 = zext<?>(v3121)
   t18 = (v3122 << 0x18)
   t19 = (v3015 | v3143)
   t20 = (v3159 & v3157)
   t21 = (v3150 >> 0x16)
   t22 = (v3168 & v3157)
   t23 = zext<?>(v3184)
   t24 = zext<?>(v3193)
   t25 = (v3161 * 0x1758e2)
   t26 = (v3212 >> 0x16)
   t27 = (v3175 * 0x346dc)
   t28 = (v3225 << 0x16)
   t29 = (v3175 * 0x1758e2)
   t30 = (v3175 * 0x6594b)
   t31 = (v3253 >> 0x16)
   t32 = (v3161 * 0x346dc)
   t33 = (v3161 * 0x6594b)
   t34 = (v3249 << 0x16)
   t35 = (v3281 + v3277)
   t36 = (v3298 & v3296)
   t37 = concat(0x0, (((~(v3316) & ~(v3320)) == 1) ? 0x1 : 0x0))
   t38 = (v3208 << 0x16)
   t39 = (v3324 + v3288)
   t40 = (v3214 + v3234)
   t41 = (v3339 + v3255)
   t42 = (v3227 + v3262)
   t43 = (v3363 & v3355)
   t44 = (v3347 + v3355)
   t45 = (v3331 & v3296)
   t46 = ((v3372 + v3322) + zext<?>(v3389))
   t47 = (v3403 & v3296)
   t48 = zext<?>(v3416)
   t49 = (v2960 >> 0x30)
   t50 = (v3431 >> 0x30)
   t51 = concat(0x0, ((v3485 == 0) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v3485 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3491)
   t54 = zext<?>(v3499)
   t55 = concat(0x0, (((~(v3516) & ~(v3520)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3524)
   t57 = zext<?>(v3529)
   t58 = concat(0x0, ((v3550 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3554)
   t60 = zext<?>(v3562)
   t61 = zext<?>(v3570)
   t62 = zext<?>(v3579)
   t63 = zext<?>(v3584)
   t64 = zext<?>(v3593)
   t65 = zext<?>(v3602)
   t66 = zext<?>(v3610)
   t67 = zext<?>(v3618)
   t68 = (v3619 * 0x1758e2)
   t69 = (v3630 << 0x16)
   t70 = (v3619 * 0x6594b)
   t71 = (v3632 + v3639)
   t72 = (v3395 + v3643)
   t73 = (v3651 & v3659)
   t74 = (v3668 >> 0x1f)
   t75 = (v3221 >> 0x16)
   t76 = concat(0x0, (((~(v3693) & ~(v3697)) == 1) ? 0x1 : 0x0))
   t77 = (v3643 & v3659)
   t78 = zext<?>(v3708)
   t79 = (v3626 >> 0x16)
   t80 = concat(0x0, (((~(v3729) & ~(v3733)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v3745)
   t82 = zext<?>(v3754)
   t83 = zext<?>(v3763)
   t84 = zext<?>(v3780)
   t85 = zext<?>(v3789)
   t86 = zext<?>(v3797)
   t87 = zext<?>(v3805)
   t88 = (v3813 << 0x16)
   t89 = (v3815 - v3806)
   t90 = (v3806 * 0x3fd8f0)
   t91 = (v3834 << 0x16)
   t92 = zext<?>(v3845)
   t93 = (v3846 * 0x3fd8f0)
   t94 = (v3857 << 0x16)
   t95 = (v3859 + v3830)
   t96 = (v3876 & v3874)
   t97 = (v3866 + v3836)
   t98 = (v3885 & v3874)
   t99 = zext<?>(v3900)
  t100 = zext<?>(v3908)
  t101 = zext<?>(v3917)
  t102 = zext<?>(v3926)
  t103 = zext<?>(v3935)
  t104 = (v3822 >> 0x16)
  t105 = zext<?>(v3950)
  t106 = zext<?>(v3959)
  t107 = concat(0x0, (((~(v3977) & ~(v3981)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v3993)
  t109 = (v3994 << 0x2c)
  t110 = (v4002 | v3893)
  t111 = concat(extract<63:8>(v4948), 0x0)
  t112 = (v6603 ^ v6601)
  t113 = (v6605 * v6601)
  t114 = (v6616 >> 0x3c)
  t115 = (v6625 >> 0x20)
  t116 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
  t117 = (v6634 ^ v6612)
  t118 = (v6650 ^ v6648)
  t119 = (v6652 * v6648)
  t120 = (v6663 >> 0x3c)
  t121 = (v6672 >> 0x20)
  t122 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
  t123 = (v6641 * v6601)
  t124 = (v6681 ^ v6659)
  t125 = (v6692 * v6648)
  t126 = (v6688 ^ v6699)
  t127 = (v6712 ^ v6710)
  t128 = (v6714 * v6710)
  t129 = (v6725 >> 0x3c)
  t130 = (v6734 >> 0x20)
  t131 = (v6736 >> (zext<64>(extract<7:0>(v6727)) & 0x3f))
  t132 = (v6750 ^ v6703)
  t133 = (v6743 ^ v6721)
  t134 = (v6759 * v6710)
  t135 = (v6766 ^ v6699)
  t136 = (v6777 ^ v6770)
  t137 = (v6779 | v6752)
  t138 = concat(extract<63:8>(v6849), ((v6854 == 1) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v6849), 0x0)
  t140 = (v6867 ^ v6865)
  t141 = (v6869 * v6865)
  t142 = (v6880 >> 0x3c)
  t143 = (v6889 >> 0x20)
  t144 = (v6891 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
  t145 = (v6898 ^ v6876)
  t146 = (v6905 * v6865)
  t147 = (v6912 ^ v6699)
  t148 = concat(0x0, ((v6931 == 1) ? 0x1 : 0x0))
  t149 = (v6950 ^ v6948)
  t150 = (v6952 * v6948)
  t151 = (v6963 >> 0x3c)
  t152 = (v6972 >> 0x20)
  t153 = (v6974 >> (zext<64>(extract<7:0>(v6965)) & 0x3f))
  t154 = (v6981 ^ v6959)
  t155 = (v6988 * v6948)
  t156 = (v6995 ^ v6699)
  t157 = (v7006 - v6233)
  t158 = (v7008 - v6492)
  t159 = (v7040 + v7032)
  t160 = (v7099 - v7101)
  t161 = (v7172 >> 0x8)
  t162 = (v7174 - v7101)
  t163 = (v7145 + v7101)
  t164 = (v7181 - v7145)
  t165 = (v7103 - v7145)
  t166 = (v5121 - v7265)
  t167 = (v7265 * v7281)
  t168 = zext<?>(v7318)
  t169 = zext<?>(v7323)
  t170 = zext<?>(v7331)
  t171 = zext<?>(v7336)
  t172 = zext<?>(v7345)
  t173 = zext<?>(v7350)
  t174 = zext<?>(v7358)
  t175 = zext<?>(v7366)
  t176 = (v7374 >> 0x18)
  t177 = zext<?>(v7383)
  t178 = zext<?>(v7386)
  t179 = (v7396 >> 0x18)
  t180 = zext<?>(v7405)
  t181 = zext<?>(v7408)
  t182 = concat(0x0, (((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, (((~(v7442) & ~(v7446)) == 1) ? 0x1 : 0x0))
  t184 = concat(extract<63:8>(v6916), 0xaa)
  t185 = zext<?>(v7460)
  t186 = zext<?>(v7471)
  t187 = zext<?>(v7479)
  t188 = zext<?>(v7488)
  t189 = zext<?>(v7497)
  t190 = (v7489 << 0x18)
  t191 = (v7367 | v7505)
  t192 = (v7519 >> 0x30)
  t193 = (v7170 >> 0x30)
  t194 = zext<?>(v7535)
  t195 = zext<?>(v7538)
  t196 = concat(0x0, (((~(v7555) & ~(v7559)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7563)
  t198 = concat(0x0, ((v7584 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v7588)
  t200 = zext<?>(v7596)
  t201 = concat(0x0, (((~(v7613) & ~(v7617)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v7662)
  t203 = zext<?>(v7671)
  t204 = concat(0x0, ((v7692 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7696)
  t206 = zext<?>(v7704)
  t207 = zext<?>(v7712)
  t208 = zext<?>(v7721)
  t209 = zext<?>(v7726)
  t210 = zext<?>(v7735)
  t211 = zext<?>(v7744)
  t212 = (v7753 & v7512)
  t213 = (v7745 << 0x30)
  t214 = (v7755 | v7762)
  t215 = concat(extract<63:8>(v7672), 0xbd)
  t216 = concat(extract<63:8>(v7672), 0x42)
  t217 = (v7807 - v7769)
  t218 = (v7817 + v7769)
  t219 = (v7933 - v7321)
  t220 = (v7943 + v7321)
  t221 = (v8073 * v4922)
  t222 = (v8098 - v8096)
  t223 = (v8112 * v8096)
  t224 = (v6999 - v8207)
  t225 = (v8229 - v8225)
  t226 = (v8245 + v8237)
  t227 = (v9239 - v9000)
  t228 = (v9404 ^ v9402)
  t229 = (v9406 * v9402)
  t230 = (v9417 >> 0x3c)
  t231 = (v9426 >> 0x20)
  t232 = (v9428 >> (zext<64>(extract<7:0>(v9419)) & 0x3f))
  t233 = (v9444 ^ v9442)
  t234 = (v9446 * v9442)
  t235 = (v9457 >> 0x3c)
  t236 = (v9466 >> 0x20)
  t237 = (v9468 >> (zext<64>(extract<7:0>(v9459)) & 0x3f))
  t238 = (v9435 ^ v9413)
  t239 = (v9482 * v9402)
  t240 = (v9475 ^ v9453)
  t241 = (v9493 * v9442)
  t242 = (v9500 ^ v9489)
  t243 = (v9511 ^ v9504)
  t244 = (v9535 ^ v9533)
  t245 = (v9537 * v9533)
  t246 = (v9548 >> 0x3c)
  t247 = (v9557 >> 0x20)
  t248 = (v9559 >> (zext<64>(extract<7:0>(v9550)) & 0x3f))
  t249 = (v9566 ^ v9544)
  t250 = (v9573 * v9533)
  t251 = (v9580 ^ v9489)
  t252 = (v9591 ^ v9584)
  t253 = (v9613 ^ v9611)
  t254 = (v9628 * v9611)
  t255 = (v9639 >> 0x3c)
  t256 = (v9648 >> 0x20)
  t257 = (v9650 >> (zext<64>(extract<7:0>(v9641)) & 0x3f))
  t258 = (v9657 ^ v9635)
  t259 = (v9664 * v9611)
  t260 = (v9671 ^ v9489)
  t261 = (v9682 ^ v9675)
  t262 = (v9593 | v9520)
  t263 = (v9744 | v9691)
  t264 = concat(0x0, ((v9763 == 1) ? 0x1 : 0x0))
  t265 = (v9769 ^ v9767)
  t266 = (v9771 * v9767)
  t267 = (v9782 >> 0x3c)
  t268 = (v9791 >> 0x20)
  t269 = (v9793 >> (zext<64>(extract<7:0>(v9784)) & 0x3f))
  t270 = (v9800 ^ v9778)
  t271 = (v9807 * v9767)
  t272 = (v9814 ^ v9489)
  t273 = (v9841 + v9833)
  t274 = (v12027 ^ v12023)
  t275 = (v12029 * v12023)
  t276 = (v12040 >> 0x3c)
  t277 = (v12049 >> 0x20)
  t278 = (v12051 >> (zext<64>(extract<7:0>(v12042)) & 0x3f))
  t279 = (v12058 ^ v12036)
  t280 = (v12075 * v12023)
  t281 = (v12088 ^ v12086)
  t282 = (v12090 * v12086)
  t283 = (v12101 >> 0x3c)
  t284 = (v12110 >> 0x20)
  t285 = (v12112 >> (zext<64>(extract<7:0>(v12103)) & 0x3f))
  t286 = (v12119 ^ v12097)
  t287 = (v12126 * v12086)
  t288 = (v12133 ^ v12082)
  t289 = (v12146 ^ v12144)
  t290 = (v12150 * v12144)
  t291 = (v12161 >> 0x3c)
  t292 = (v12170 >> 0x20)
  t293 = (v12172 >> (zext<64>(extract<7:0>(v12163)) & 0x3f))
  t294 = (v12186 ^ v12137)
  t295 = (v12179 ^ v12157)
  t296 = (v12195 * v12144)
  t297 = (v12202 ^ v12082)
  t298 = (v12213 ^ v12206)
  t299 = (v12215 | v12188)
  t300 = concat(extract<63:8>(v12261), ((v12266 == 1) ? 0x1 : 0x0))
  t301 = concat(extract<63:8>(v12261), 0x0)
  t302 = (v12279 ^ v12277)
  t303 = (v12281 * v12277)
  t304 = (v12292 >> 0x3c)
  t305 = (v12301 >> 0x20)
  t306 = (v12303 >> (zext<64>(extract<7:0>(v12294)) & 0x3f))
  t307 = (v12310 ^ v12288)
  t308 = (v12317 * v12277)
  t309 = (v12324 ^ v12082)
  t310 = concat(0x0, ((v12343 == 1) ? 0x1 : 0x0))
  t311 = (v12360 ^ v12358)
  t312 = (v12362 * v12358)
  t313 = (v12373 >> 0x3c)
  t314 = (v12382 >> 0x20)
  t315 = (v12384 >> (zext<64>(extract<7:0>(v12375)) & 0x3f))
  t316 = (v12391 ^ v12369)
  t317 = (v12398 * v12358)
  t318 = (v12405 ^ v12082)
  t319 = (v12448 + v12440)
  t320 = (v12912 | v9593)
  t321 = -(v12950)
  t322 = (v12914 | v9513)
  t323 = concat(extract<63:8>(v12960), ((v12965 == 0) ? 0x1 : 0x0))
  t324 = concat(extract<63:8>(v12960), (((v12965 == 0) ? 0x1 : 0x0) | 0x1))
  t325 = concat(extract<63:8>(v12960), ((((v12965 == 0) ? 0x1 : 0x0) | 0x1) & 0xb))
  t326 = zext<?>(v13011)
  t327 = zext<?>(v13014)
  t328 = (v13022 * v12952)
  t329 = (v13029 + v12950)
  t330 = (v13065 & v13077)
  t331 = (v13093 >> 0x28)
  t332 = zext<?>(v13111)
  t333 = zext<?>(v13127)
  t334 = zext<?>(v13151)
  t335 = (v13152 << 0x28)
  t336 = zext<?>(v13189)
  t337 = zext<?>(v13197)
  t338 = zext<?>(v13221)
  t339 = (v13254 >> 0x15)
  t340 = zext<?>(v13263)
  t341 = zext<?>(v13266)
  t342 = concat(0x0, (((~(v13283) & ~(v13287)) == 1) ? 0x1 : 0x0))
  t343 = concat(0x0, (((~(v13300) & ~(v13304)) == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v13315)
  t345 = zext<?>(v13326)
  t346 = zext<?>(v13335)
  t347 = (v13336 << 0x15)
  t348 = zext<?>(v13360)
  t349 = zext<?>(v13368)
  t350 = (v13378 >> 0x2a)
  t351 = zext<?>(v13410)
  t352 = zext<?>(v13413)
  t353 = concat(0x0, (((~(v13430) & ~(v13434)) == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v13445)
  t355 = concat(0x0, ((v13466 == 1) ? 0x1 : 0x0))
  t356 = zext<?>(v13470)
  t357 = zext<?>(v13473)
  t358 = zext<?>(v13481)
  t359 = concat(0x0, (((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v13506)
  t361 = zext<?>(v13509)
  t362 = zext<?>(v13518)
  t363 = concat(0x0, ((v13539 == 1) ? 0x1 : 0x0))
  t364 = (v13543 & v13353)
  t365 = zext<?>(v13552)
  t366 = zext<?>(v13555)
  t367 = zext<?>(v13563)
  t368 = zext<?>(v13571)
  t369 = zext<?>(v13582)
  t370 = zext<?>(v13590)
  t371 = zext<?>(v13599)
  t372 = zext<?>(v13608)
  t373 = (v13600 << 0x2a)
  t374 = (v13545 | v13616)
  t375 = (v13054 >> 0x3f)
  t376 = zext<?>(v13646)
  t377 = concat(extract<63:8>(v13647), extract<7:0>(v13639))
  t378 = concat(extract<63:8>(v13656), (extract<7:0>(v13656) ^ extract<7:0>(v13639)))
  t379 = concat(extract<63:8>(v13647), (((~(v13672) & ~(v13676)) == 1) ? 0x1 : 0x0))
  t380 = concat(0x0, (((v13466 == 1) ? 0x1 : 0x0) & v13442))
  t381 = concat(0x0, ((((~(v13430) & ~(v13434)) == 1) ? 0x1 : 0x0) | (((v13466 == 1) ? 0x1 : 0x0) & v13442)))
  t382 = zext<?>(v13694)
  t383 = concat(0x0, ((v13708 == 1) ? 0x1 : 0x0))
  t384 = concat(0x0, (((v13708 == 1) ? 0x1 : 0x0) & ((((~(v13430) & ~(v13434)) == 1) ? 0x1 : 0x0) | (((v13466 == 1) ? 0x1 : 0x0) & v13442))))
  t385 = concat(0x0, ((((v13708 == 1) ? 0x1 : 0x0) & ((((~(v13430) & ~(v13434)) == 1) ? 0x1 : 0x0) | (((v13466 == 1) ? 0x1 : 0x0) & v13442))) | (((~(v13672) & ~(v13676)) == 1) ? 0x1 : 0x0)))
  t386 = concat(0x0, (((((v13708 == 1) ? 0x1 : 0x0) & ((((~(v13430) & ~(v13434)) == 1) ? 0x1 : 0x0) | (((v13466 == 1) ? 0x1 : 0x0) & v13442))) | (((~(v13672) & ~(v13676)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v13656) ^ extract<7:0>(v13639))))
  t387 = concat(0x0, (((~(v13735) & ~(v13739)) == 1) ? 0x1 : 0x0))
  t388 = concat(0x0, (((v13539 == 1) ? 0x1 : 0x0) & v13312))
  t389 = concat(0x0, ((((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0) | (((v13539 == 1) ? 0x1 : 0x0) & v13312)))
  t390 = zext<?>(v13811)
  t391 = zext<?>(v13820)
  t392 = concat(0x0, ((v13834 == 1) ? 0x1 : 0x0))
  t393 = concat(0x0, (((v13834 == 1) ? 0x1 : 0x0) & ((((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0) | (((v13539 == 1) ? 0x1 : 0x0) & v13312))))
  t394 = concat(0x0, ((((v13834 == 1) ? 0x1 : 0x0) & ((((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0) | (((v13539 == 1) ? 0x1 : 0x0) & v13312))) | (((~(v13735) & ~(v13739)) == 1) ? 0x1 : 0x0)))
  t395 = concat(0x0, (((((v13834 == 1) ? 0x1 : 0x0) & ((((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0) | (((v13539 == 1) ? 0x1 : 0x0) & v13312))) | (((~(v13735) & ~(v13739)) == 1) ? 0x1 : 0x0)) ^ (((((v13708 == 1) ? 0x1 : 0x0) & ((((~(v13430) & ~(v13434)) == 1) ? 0x1 : 0x0) | (((v13466 == 1) ? 0x1 : 0x0) & v13442))) | (((~(v13672) & ~(v13676)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v13656) ^ extract<7:0>(v13639)))))
  t396 = zext<?>(v13860)
  t397 = (v13861 << 0x3f)
  t398 = ((extract<0:0>((v13623 >> 0x3f)) == 0) ? v13623 : (v13623 & (v13623 - 0x8000000000000000)))
  t399 = (v13871 - v13873)
  t400 = (v13875 + v13863)
  t401 = (v13897 - v13873)
  t402 = (v13915 - v13907)
  t403 = (v14340 - v14186)
  t404 = (v14392 * v11367)
  t405 = extract<63:56>(v2048)
  t406 = extract<55:48>(v2048)
  t407 = extract<47:40>(v2048)
  t408 = extract<39:32>(v2048)
  t409 = extract<31:24>(v2048)
  t410 = extract<23:16>(v2048)
  t411 = extract<15:8>(v2048)
  t412 = extract<63:56>(v2050)
  t413 = extract<55:48>(v2050)
  t414 = extract<47:40>(v2050)
  t415 = extract<39:32>(v2050)
  t416 = extract<31:24>(v2050)
  t417 = extract<23:16>(v2050)
  t418 = extract<15:8>(v2050)
  t419 = extract<63:56>(v2054)
  t420 = extract<55:48>(v2054)
  t421 = extract<47:40>(v2054)
  t422 = extract<39:32>(v2054)
  t423 = extract<31:24>(v2054)
  t424 = extract<23:16>(v2054)
  t425 = extract<15:8>(v2054)
  t426 = extract<63:56>(v2058)
  t427 = extract<55:48>(v2058)
  t428 = extract<47:40>(v2058)
  t429 = extract<39:32>(v2058)
  t430 = extract<31:24>(v2058)
  t431 = extract<23:16>(v2058)
  t432 = extract<15:8>(v2058)
  t433 = extract<63:56>(v2056)
  t434 = extract<55:48>(v2056)
  t435 = extract<47:40>(v2056)
  t436 = extract<39:32>(v2056)
  t437 = extract<31:24>(v2056)
  t438 = extract<23:16>(v2056)
  t439 = extract<15:8>(v2056)
  t440 = extract<63:56>(v2051)
  t441 = extract<55:48>(v2051)
  t442 = extract<47:40>(v2051)
  t443 = extract<39:32>(v2051)
  t444 = extract<31:24>(v2051)
  t445 = extract<23:16>(v2051)
  t446 = extract<15:8>(v2051)
  t447 = extract<63:56>(v2053)
  t448 = extract<55:48>(v2053)
  t449 = extract<47:40>(v2053)
  t450 = extract<39:32>(v2053)
  t451 = extract<31:24>(v2053)
  t452 = extract<23:16>(v2053)
  t453 = extract<15:8>(v2053)
  t454 = extract<63:56>(v2055)
  t455 = extract<55:48>(v2055)
  t456 = extract<47:40>(v2055)
  t457 = extract<39:32>(v2055)
  t458 = extract<31:24>(v2055)
  t459 = extract<23:16>(v2055)
  t460 = extract<15:8>(v2055)
  t461 = extract<63:56>(v2057)
  t462 = extract<55:48>(v2057)
  t463 = extract<47:40>(v2057)
  t464 = extract<39:32>(v2057)
  t465 = extract<31:24>(v2057)
  t466 = extract<23:16>(v2057)
  t467 = extract<15:8>(v2057)
  t468 = extract<63:56>(v2403)
  t469 = extract<55:48>(v2403)
  t470 = extract<47:40>(v2403)
  t471 = extract<39:32>(v2403)
  t472 = extract<31:24>(v2403)
  t473 = extract<23:16>(v2403)
  t474 = extract<15:8>(v2403)
  t475 = extract<63:56>(v2059)
  t476 = extract<55:48>(v2059)
  t477 = extract<47:40>(v2059)
  t478 = extract<39:32>(v2059)
  t479 = extract<31:24>(v2059)
  t480 = extract<23:16>(v2059)
  t481 = extract<15:8>(v2059)
  t482 = extract<63:56>(v2049)
  t483 = extract<55:48>(v2049)
  t484 = extract<47:40>(v2049)
  t485 = extract<39:32>(v2049)
  t486 = extract<31:24>(v2049)
  t487 = extract<23:16>(v2049)
  t488 = extract<15:8>(v2049)
  t489 = extract<63:56>(v2792)
  t490 = extract<55:48>(v2792)
  t491 = extract<47:40>(v2792)
  t492 = extract<39:32>(v2792)
  t493 = extract<31:24>(v2792)
  t494 = extract<23:16>(v2792)
  t495 = extract<15:8>(v2792)
  t496 = extract<31:0>(v2960)
  t497 = (v2966 & 0xffffff)
  t498 = (v2979 - extract<31:0>(v2977))
  t499 = extract<31:0>(v2977)
  t500 = extract<63:56>(v2977)
  t501 = extract<55:48>(v2977)
  t502 = extract<47:40>(v2977)
  t503 = extract<39:32>(v2977)
  t504 = extract<31:24>(v2977)
  t505 = extract<23:16>(v2977)
  t506 = extract<15:8>(v2977)
  t507 = -(v2991)
  t508 = (v2982 & 0xffffff)
  t509 = extract<31:0>(v3024)
  t510 = (v3031 & 0xffffff)
  t511 = extract<31:24>(v3034)
  t512 = extract<23:16>(v3034)
  t513 = extract<15:8>(v3034)
  t514 = (v3005 & 0xffffff)
  t515 = extract<31:0>(v3070)
  t516 = (v2969 - v3014)
  t517 = extract<31:0>(v3094)
  t518 = (extract<31:0>(v3049) + extract<31:0>(v3070))
  t519 = (extract<31:0>(v3024) - v3103)
  t520 = (v3112 + extract<31:0>(v3094))
  t521 = -(v3103)
  t522 = (v3121 & 0xffffff)
  t523 = extract<31:24>(v3193)
  t524 = extract<23:16>(v3193)
  t525 = extract<15:8>(v3193)
  t526 = extract<63:56>(v3234)
  t527 = extract<55:48>(v3234)
  t528 = extract<47:40>(v3234)
  t529 = extract<39:32>(v3234)
  t530 = extract<31:24>(v3234)
  t531 = extract<23:16>(v3234)
  t532 = extract<15:8>(v3234)
  t533 = extract<63:56>(v3262)
  t534 = extract<55:48>(v3262)
  t535 = extract<47:40>(v3262)
  t536 = extract<39:32>(v3262)
  t537 = extract<31:24>(v3262)
  t538 = extract<23:16>(v3262)
  t539 = extract<15:8>(v3262)
  t540 = (v3277 - v3300)
  t541 = (v3380 - v3300)
  t542 = (v3193 >> 0x14)
  t543 = (v3184 & 0xffffff)
  t544 = (extract<31:0>(v3489) & extract<31:0>(v3070))
  t545 = (v3491 | extract<31:0>(v3487))
  t546 = (v3034 - v3193)
  t547 = (v3524 - v3103)
  t548 = (v3529 & 0xffffff)
  t549 = (extract<31:0>(v3552) & v3524)
  t550 = (v3554 | extract<31:0>(v3522))
  t551 = (v3499 + extract<31:0>(v3433))
  t552 = (v3570 * 0x2993ac97)
  t553 = (v3579 + extract<31:0>(v3424))
  t554 = (v3584 + v3562)
  t555 = (v3593 << 0x4)
  t556 = (v3602 | v3416)
  t557 = (v3610 & 0xfffff)
  t558 = (v3262 - v3365)
  t559 = (v3618 * 0x346dc)
  t560 = (v3639 - v3701)
  t561 = (v3405 - v3365)
  t562 = ((extract<31:0>(v3677) + extract<31:0>(v3699)) + zext<?>(v3739))
  t563 = (extract<31:0>(v3713) + v3708)
  t564 = (v3754 + v3745)
  t565 = (v3661 - v3701)
  t566 = ((extract<31:0>(v3735) + v3763) + zext<?>(v3774))
  t567 = (v3780 << 0xd)
  t568 = (extract<31:0>(v3670) | v3789)
  t569 = (v3797 & 0x3fffff)
  t570 = (v3789 >> 0x16)
  t571 = (v3789 & 0xffc00000)
  t572 = (v3900 - v3845)
  t573 = (v3908 + extract<31:0>(v3822))
  t574 = (extract<31:0>(v3836) + v3917)
  t575 = (extract<31:0>(v3853) >> 0x16)
  t576 = (extract<31:0>(v3943) + v3935)
  t577 = (v3950 + v3926)
  t578 = (v3830 - v3878)
  t579 = (v3893 - v3878)
  t580 = ((extract<31:0>(v3983) + v3959) + zext<?>(v3987))
  t581 = extract<63:56>(v4009)
  t582 = extract<55:48>(v4009)
  t583 = extract<47:40>(v4009)
  t584 = extract<39:32>(v4009)
  t585 = extract<31:24>(v4009)
  t586 = extract<23:16>(v4009)
  t587 = extract<15:8>(v4009)
  t588 = extract<63:56>(v4870)
  t589 = extract<55:48>(v4870)
  t590 = extract<47:40>(v4870)
  t591 = extract<39:32>(v4870)
  t592 = extract<31:24>(v4870)
  t593 = extract<23:16>(v4870)
  t594 = extract<15:8>(v4870)
  t595 = extract<63:56>(v4883)
  t596 = extract<55:48>(v4883)
  t597 = extract<47:40>(v4883)
  t598 = extract<39:32>(v4883)
  t599 = extract<31:24>(v4883)
  t600 = extract<23:16>(v4883)
  t601 = extract<15:8>(v4883)
  t602 = extract<63:56>(v4896)
  t603 = extract<55:48>(v4896)
  t604 = extract<47:40>(v4896)
  t605 = extract<39:32>(v4896)
  t606 = extract<31:24>(v4896)
  t607 = extract<23:16>(v4896)
  t608 = extract<15:8>(v4896)
  t609 = extract<63:56>(v4909)
  t610 = extract<55:48>(v4909)
  t611 = extract<47:40>(v4909)
  t612 = extract<39:32>(v4909)
  t613 = extract<31:24>(v4909)
  t614 = extract<23:16>(v4909)
  t615 = extract<15:8>(v4909)
  t616 = extract<63:56>(v4922)
  t617 = extract<55:48>(v4922)
  t618 = extract<47:40>(v4922)
  t619 = extract<39:32>(v4922)
  t620 = extract<31:24>(v4922)
  t621 = extract<23:16>(v4922)
  t622 = extract<15:8>(v4922)
  t623 = extract<63:56>(v4935)
  t624 = extract<55:48>(v4935)
  t625 = extract<47:40>(v4935)
  t626 = extract<39:32>(v4935)
  t627 = extract<31:24>(v4935)
  t628 = extract<23:16>(v4935)
  t629 = extract<15:8>(v4935)
  t630 = extract<63:56>(v4948)
  t631 = extract<55:48>(v4948)
  t632 = extract<47:40>(v4948)
  t633 = extract<39:32>(v4948)
  t634 = extract<31:24>(v4948)
  t635 = extract<23:16>(v4948)
  t636 = extract<15:8>(v4948)
  t637 = extract<63:56>(v5091)
  t638 = extract<55:48>(v5091)
  t639 = extract<47:40>(v5091)
  t640 = extract<39:32>(v5091)
  t641 = extract<31:24>(v5091)
  t642 = extract<23:16>(v5091)
  t643 = extract<15:8>(v5091)
  t644 = extract<63:56>(v5106)
  t645 = extract<55:48>(v5106)
  t646 = extract<47:40>(v5106)
  t647 = extract<39:32>(v5106)
  t648 = extract<31:24>(v5106)
  t649 = extract<23:16>(v5106)
  t650 = extract<15:8>(v5106)
  t651 = (v6916 - v6923)
  t652 = extract<63:56>(v7246)
  t653 = extract<55:48>(v7246)
  t654 = extract<47:40>(v7246)
  t655 = extract<39:32>(v7246)
  t656 = extract<31:24>(v7246)
  t657 = extract<23:16>(v7246)
  t658 = extract<15:8>(v7246)
  t659 = extract<63:56>(v7299)
  t660 = extract<55:48>(v7299)
  t661 = extract<47:40>(v7299)
  t662 = extract<39:32>(v7299)
  t663 = extract<31:24>(v7299)
  t664 = extract<23:16>(v7299)
  t665 = extract<15:8>(v7299)
  t666 = extract<31:0>(v7170)
  t667 = (v7318 | extract<31:0>(v7321))
  t668 = extract<31:0>((v7170 + v7321))
  t669 = (v7331 - v7323)
  t670 = extract<31:0>(v7321)
  t671 = (v7345 & 0xffffff)
  t672 = (v7331 & 0xffffff)
  t673 = (v7336 & 0xffffff)
  t674 = extract<31:0>(v7376)
  t675 = (v7383 & 0xffffff)
  t676 = extract<31:0>((v7398 + v7376))
  t677 = (extract<31:0>(v7376) | extract<31:0>(v7398))
  t678 = (v7350 - v7358)
  t679 = (v7366 - v7358)
  t680 = (v7405 + extract<31:0>(v7431))
  t681 = (v7460 & 0xffffff)
  t682 = (v7460 - v7408)
  t683 = (v7479 - extract<31:0>(v7448))
  t684 = (0xffffff & v7488)
  t685 = extract<31:0>(v7528)
  t686 = (v7535 | extract<31:0>(v7521))
  t687 = (v7386 - v7471)
  t688 = (extract<31:0>(v7398) + extract<31:0>(v7431))
  t689 = (v7563 & 0xffffff)
  t690 = (extract<31:0>(v7586) & extract<31:0>(v7431))
  t691 = (v7588 | extract<31:0>(v7561))
  t692 = (v7497 - v7471)
  t693 = extract<63:56>(v7634)
  t694 = extract<55:48>(v7634)
  t695 = extract<47:40>(v7634)
  t696 = extract<39:32>(v7634)
  t697 = extract<31:24>(v7634)
  t698 = extract<23:16>(v7634)
  t699 = extract<15:8>(v7634)
  t700 = extract<63:56>(v7647)
  t701 = extract<55:48>(v7647)
  t702 = extract<47:40>(v7647)
  t703 = extract<39:32>(v7647)
  t704 = extract<31:24>(v7647)
  t705 = extract<23:16>(v7647)
  t706 = extract<15:8>(v7647)
  t707 = (v7408 + extract<31:0>(v7448))
  t708 = -(v7662)
  t709 = (v7671 & 0xffffff)
  t710 = (extract<31:0>(v7694) & extract<31:0>(v7448))
  t711 = (v7696 | extract<31:0>(v7660))
  t712 = (v7704 + v7538)
  t713 = (v7712 * 0x2993ac97)
  t714 = (extract<31:0>(v7528) + extract<31:0>(v7521))
  t715 = (v7726 + v7596)
  t716 = (v7735 + v7721)
  t717 = extract<63:56>(v7821)
  t718 = extract<55:48>(v7821)
  t719 = extract<47:40>(v7821)
  t720 = extract<39:32>(v7821)
  t721 = extract<31:24>(v7821)
  t722 = extract<23:16>(v7821)
  t723 = extract<15:8>(v7821)
  t724 = extract<63:56>(v7947)
  t725 = extract<55:48>(v7947)
  t726 = extract<47:40>(v7947)
  t727 = extract<39:32>(v7947)
  t728 = extract<31:24>(v7947)
  t729 = extract<23:16>(v7947)
  t730 = extract<15:8>(v7947)
  t731 = extract<63:56>(v8027)
  t732 = extract<55:48>(v8027)
  t733 = extract<47:40>(v8027)
  t734 = extract<39:32>(v8027)
  t735 = extract<31:24>(v8027)
  t736 = extract<23:16>(v8027)
  t737 = extract<15:8>(v8027)
  t738 = extract<63:56>(v8081)
  t739 = extract<55:48>(v8081)
  t740 = extract<47:40>(v8081)
  t741 = extract<39:32>(v8081)
  t742 = extract<31:24>(v8081)
  t743 = extract<23:16>(v8081)
  t744 = extract<15:8>(v8081)
  t745 = extract<63:56>(v8138)
  t746 = extract<55:48>(v8138)
  t747 = extract<47:40>(v8138)
  t748 = extract<39:32>(v8138)
  t749 = extract<31:24>(v8138)
  t750 = extract<23:16>(v8138)
  t751 = extract<15:8>(v8138)
  t752 = extract<63:56>(v8526)
  t753 = extract<55:48>(v8526)
  t754 = extract<47:40>(v8526)
  t755 = extract<39:32>(v8526)
  t756 = extract<31:24>(v8526)
  t757 = extract<23:16>(v8526)
  t758 = extract<15:8>(v8526)
  t759 = extract<63:56>(v9239)
  t760 = extract<55:48>(v9239)
  t761 = extract<47:40>(v9239)
  t762 = extract<39:32>(v9239)
  t763 = extract<31:24>(v9239)
  t764 = extract<23:16>(v9239)
  t765 = extract<15:8>(v9239)
  t766 = extract<63:56>(v9513)
  t767 = extract<55:48>(v9513)
  t768 = extract<47:40>(v9513)
  t769 = extract<39:32>(v9513)
  t770 = extract<31:24>(v9513)
  t771 = extract<23:16>(v9513)
  t772 = extract<15:8>(v9513)
  t773 = extract<63:56>(v9593)
  t774 = extract<55:48>(v9593)
  t775 = extract<47:40>(v9593)
  t776 = extract<39:32>(v9593)
  t777 = extract<31:24>(v9593)
  t778 = extract<23:16>(v9593)
  t779 = extract<15:8>(v9593)
  t780 = extract<63:56>(v9400)
  t781 = extract<55:48>(v9400)
  t782 = extract<47:40>(v9400)
  t783 = extract<39:32>(v9400)
  t784 = extract<31:24>(v9400)
  t785 = extract<23:16>(v9400)
  t786 = extract<15:8>(v9400)
  t787 = extract<63:56>(v9684)
  t788 = extract<55:48>(v9684)
  t789 = extract<47:40>(v9684)
  t790 = extract<39:32>(v9684)
  t791 = extract<31:24>(v9684)
  t792 = extract<23:16>(v9684)
  t793 = extract<15:8>(v9684)
  t794 = extract<63:56>(v11302)
  t795 = extract<55:48>(v11302)
  t796 = extract<47:40>(v11302)
  t797 = extract<39:32>(v11302)
  t798 = extract<31:24>(v11302)
  t799 = extract<23:16>(v11302)
  t800 = extract<15:8>(v11302)
  t801 = extract<63:56>(v11315)
  t802 = extract<55:48>(v11315)
  t803 = extract<47:40>(v11315)
  t804 = extract<39:32>(v11315)
  t805 = extract<31:24>(v11315)
  t806 = extract<23:16>(v11315)
  t807 = extract<15:8>(v11315)
  t808 = extract<63:56>(v11328)
  t809 = extract<55:48>(v11328)
  t810 = extract<47:40>(v11328)
  t811 = extract<39:32>(v11328)
  t812 = extract<31:24>(v11328)
  t813 = extract<23:16>(v11328)
  t814 = extract<15:8>(v11328)
  t815 = extract<63:56>(v11341)
  t816 = extract<55:48>(v11341)
  t817 = extract<47:40>(v11341)
  t818 = extract<39:32>(v11341)
  t819 = extract<31:24>(v11341)
  t820 = extract<23:16>(v11341)
  t821 = extract<15:8>(v11341)
  t822 = extract<63:56>(v11354)
  t823 = extract<55:48>(v11354)
  t824 = extract<47:40>(v11354)
  t825 = extract<39:32>(v11354)
  t826 = extract<31:24>(v11354)
  t827 = extract<23:16>(v11354)
  t828 = extract<15:8>(v11354)
  t829 = extract<63:56>(v11367)
  t830 = extract<55:48>(v11367)
  t831 = extract<47:40>(v11367)
  t832 = extract<39:32>(v11367)
  t833 = extract<31:24>(v11367)
  t834 = extract<23:16>(v11367)
  t835 = extract<15:8>(v11367)
  t836 = extract<63:56>(v11380)
  t837 = extract<55:48>(v11380)
  t838 = extract<47:40>(v11380)
  t839 = extract<39:32>(v11380)
  t840 = extract<31:24>(v11380)
  t841 = extract<23:16>(v11380)
  t842 = extract<15:8>(v11380)
  t843 = (v12328 - v12335)
  t844 = ((((v12965 == 0) ? 0x1 : 0x0) | 0x1) & 0xb)
  t845 = zext<?>(v13010)
  t846 = (v13011 & 0x1)
  t847 = extract<63:56>(v13033)
  t848 = extract<55:48>(v13033)
  t849 = extract<47:40>(v13033)
  t850 = extract<39:32>(v13033)
  t851 = extract<31:24>(v13033)
  t852 = extract<23:16>(v13033)
  t853 = extract<15:8>(v13033)
  t854 = extract<31:0>(v13095)
  t855 = (extract<31:0>(v13095) + zext<?>(v13121))
  t856 = (v13127 - (v13111 + zext<?>(v13145)))
  t857 = extract<63:56>(v13167)
  t858 = extract<55:48>(v13167)
  t859 = extract<47:40>(v13167)
  t860 = extract<39:32>(v13167)
  t861 = extract<31:24>(v13167)
  t862 = extract<23:16>(v13167)
  t863 = extract<15:8>(v13167)
  t864 = extract<31:0>(v13054)
  t865 = (v13197 & 0x1fffff)
  t866 = extract<31:0>(v13256)
  t867 = -(v13221)
  t868 = (((~(v13300) & ~(v13304)) == 1) ? 0x1 : 0x0)
  t869 = extract<31:0>(v13306)
  t870 = (v13263 + extract<31:0>(v13289))
  t871 = (v13315 - v13266)
  t872 = (v13326 - extract<31:0>(v13306))
  t873 = (v13315 & 0x1fffff)
  t874 = (v13335 & 0x1fffff)
  t875 = extract<31:0>(v13380)
  t876 = -(v13360)
  t877 = extract<31:0>(v13289)
  t878 = (extract<31:0>(v13256) + extract<31:0>(v13289))
  t879 = (v13445 & 0x1fffff)
  t880 = extract<31:0>(v13468)
  t881 = (v13470 & extract<31:0>(v13289))
  t882 = (v13473 | extract<31:0>(v13436))
  t883 = (v13368 - v13360)
  t884 = (v13266 + v13506)
  t885 = -(v13509)
  t886 = (v13518 & 0x1fffff)
  t887 = extract<31:0>(v13541)
  t888 = (v13552 & v13506)
  t889 = (v13555 | extract<31:0>(v13504))
  t890 = (v13410 + v13481)
  t891 = (v13571 & 0x1fffff)
  t892 = (v13571 - v13413)
  t893 = (v13590 - v13563)
  t894 = (0x1fffff & v13599)
  t895 = extract<31:0>(v13639)
  t896 = -(v13582)
  t897 = (v13481 + extract<31:0>(v13380))
  t898 = (v13694 & 0x1fffff)
  t899 = (v13608 - v13582)
  t900 = extract<63:56>(v13784)
  t901 = extract<55:48>(v13784)
  t902 = extract<47:40>(v13784)
  t903 = extract<39:32>(v13784)
  t904 = extract<31:24>(v13784)
  t905 = extract<23:16>(v13784)
  t906 = extract<15:8>(v13784)
  t907 = (v13563 + v13413)
  t908 = -(v13811)
  t909 = (v13820 & 0x1fffff)
  t910 = (((((v13834 == 1) ? 0x1 : 0x0) & ((((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0) | (((v13539 == 1) ? 0x1 : 0x0) & v13312))) | (((~(v13735) & ~(v13739)) == 1) ? 0x1 : 0x0)) ^ (((((v13708 == 1) ? 0x1 : 0x0) & ((((~(v13430) & ~(v13434)) == 1) ? 0x1 : 0x0) | (((v13466 == 1) ? 0x1 : 0x0) & v13442))) | (((~(v13672) & ~(v13676)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v13656) ^ extract<7:0>(v13639))))
  t911 = zext<?>(v13859)
  t912 = extract<63:56>(v13991)
  t913 = extract<55:48>(v13991)
  t914 = extract<47:40>(v13991)
  t915 = extract<39:32>(v13991)
  t916 = extract<31:24>(v13991)
  t917 = extract<23:16>(v13991)
  t918 = extract<15:8>(v13991)
  t919 = extract<63:56>(v14400)
  t920 = extract<55:48>(v14400)
  t921 = extract<47:40>(v14400)
  t922 = extract<39:32>(v14400)
  t923 = extract<31:24>(v14400)
  t924 = extract<23:16>(v14400)
  t925 = extract<15:8>(v14400)
  t926 = extract<63:56>(v14674)
  t927 = extract<55:48>(v14674)
  t928 = extract<47:40>(v14674)
  t929 = extract<39:32>(v14674)
  t930 = extract<31:24>(v14674)
  t931 = extract<23:16>(v14674)
  t932 = extract<15:8>(v14674)
  t933 = extract<63:56>(v14682)
  t934 = extract<55:48>(v14682)
  t935 = extract<47:40>(v14682)
  t936 = extract<39:32>(v14682)
  t937 = extract<31:24>(v14682)
  t938 = extract<23:16>(v14682)
  t939 = extract<15:8>(v14682)
  t940 = extract<63:56>(v14714)
  t941 = extract<55:48>(v14714)
  t942 = extract<47:40>(v14714)
  t943 = extract<39:32>(v14714)
  t944 = extract<31:24>(v14714)
  t945 = extract<23:16>(v14714)
  t946 = extract<15:8>(v14714)
  t947 = extract<63:56>(v14712)
  t948 = extract<55:48>(v14712)
  t949 = extract<47:40>(v14712)
  t950 = extract<39:32>(v14712)
  t951 = extract<31:24>(v14712)
  t952 = extract<23:16>(v14712)
  t953 = extract<15:8>(v14712)
  t954 = extract<7:0>(v14860)
  t955 = (0x2 * extract<7:0>(v14860))
  t956 = (0x3 * extract<7:0>(v14860))
  t957 = (0x4 * extract<7:0>(v14860))
  t958 = (0x5 * extract<7:0>(v14860))
  t959 = (0x6 * extract<7:0>(v14860))
  t960 = (0x7 * extract<7:0>(v14860))
  t961 = (0x8 * extract<7:0>(v14860))
  t962 = (0x9 * extract<7:0>(v14860))
  t963 = (0xa * extract<7:0>(v14860))
  t964 = (0xb * extract<7:0>(v14860))
  t965 = (0xc * extract<7:0>(v14860))
  t966 = (0xd * extract<7:0>(v14860))
  t967 = (0xe * extract<7:0>(v14860))
  t968 = (0xf * extract<7:0>(v14860))
  t969 = (0x10 * extract<7:0>(v14860))
  t970 = (0x11 * extract<7:0>(v14860))
  t971 = (0x12 * extract<7:0>(v14860))
  t972 = (0x13 * extract<7:0>(v14860))
  t973 = (0x14 * extract<7:0>(v14860))
  t974 = (0x15 * extract<7:0>(v14860))
  t975 = (0x16 * extract<7:0>(v14860))
  t976 = (0x17 * extract<7:0>(v14860))
  t977 = (0x18 * extract<7:0>(v14860))
  t978 = (0x19 * extract<7:0>(v14860))
  t979 = (0x1a * extract<7:0>(v14860))
  t980 = (0x1b * extract<7:0>(v14860))
  t981 = (0x1c * extract<7:0>(v14860))
  t982 = (0x1d * extract<7:0>(v14860))
  t983 = (0x1e * extract<7:0>(v14860))
  t984 = (0x1f * extract<7:0>(v14860))
  t985 = (0x20 * extract<7:0>(v14860))
  t986 = (0x21 * extract<7:0>(v14860))
  t987 = (0x22 * extract<7:0>(v14860))
  t988 = (0x23 * extract<7:0>(v14860))
  t989 = (0x24 * extract<7:0>(v14860))
  t990 = (0x25 * extract<7:0>(v14860))
  t991 = (0x26 * extract<7:0>(v14860))
  t992 = (0x27 * extract<7:0>(v14860))
  t993 = (0x28 * extract<7:0>(v14860))
  t994 = (0x29 * extract<7:0>(v14860))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14111e338: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14143ed86: mov rbp, rsp
    rbp = v2770;

    // 0x14143ed90: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14143ed99: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14143eda5: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14143eddc: mov r8, rcx
    r8 = v2878;

    // 0x14143ee24: imul r14, rdx
    r14 = t1;

    // 0x14143ee2d: mov edx, r14d
    rdx = t2;

    // 0x14143ee30: and edx, edi
    rdx = t3;

    // 0x14143ee32: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x14143ee37: mov eax, r14d
    rax = t4;

    // 0x14143ee3a: sub eax, ebx
    rax = t5;

    // 0x14143ee3c: mov esi, ebx
    rsi = t6;

    // 0x14143ee42: neg esi
    rsi = t7;

    // 0x14143ee44: and eax, edi
    rax = t8;

    // 0x14143ee46: mov rcx, r14
    rcx = v2960;

    // 0x14143ee49: shr rcx, 0x18
    rcx = t9;

    // 0x14143ee4d: mov r8d, ecx
    r8 = t10;

    // 0x14143ee50: and r8d, edi
    r8 = t11;

    // 0x14143ee57: shr rbx, 0x18
    rbx = t12;

    // 0x14143ee64: setne r8b
    r8 = t13;

    // 0x14143ee70: seta sil
    rsi = t14;

    // 0x14143ee77: add ebx, r8d
    rbx = t15;

    // 0x14143ee7a: sub ecx, ebx
    rcx = t16;

    // 0x14143ee7c: add ecx, esi
    rcx = t17;

    // 0x14143ee82: mov esi, ecx
    rsi = t17;

    // 0x14143ee84: shl rcx, 0x18
    rcx = t18;

    // 0x14143ee88: or rax, rcx
    rax = t19;

    // 0x14143ee90: mov rcx, rax
    rcx = v3150;

    // 0x14143ee93: and rcx, rdx
    rcx = t20;

    // 0x14143ee96: shr rax, 0x16
    rax = t21;

    // 0x14143ee9a: and rax, rdx
    rax = t22;

    // 0x14143ee9d: mov r15d, ebx
    r15 = t15;

    // 0x14143eea0: neg r15d
    r15 = t23;

    // 0x14143eea3: and esi, edi
    rsi = t24;

    // 0x14143eea8: imul rdx, rcx, 0x1758e2
    rdx = t25;

    // 0x14143eeaf: mov rdi, rdx
    rdi = v3208;

    // 0x14143eeb2: shr rdi, 0x16
    rdi = t26;

    // 0x14143eeb6: imul r13, rax, 0x346dc
    r13 = t27;

    // 0x14143eebd: mov r11, r13
    r11 = v3221;

    // 0x14143eec0: shl r11, 0x16
    r11 = t28;

    // 0x14143eec4: imul rsi, rax, 0x1758e2
    rsi = t29;

    // 0x14143eecf: imul rsi, rax, 0x6594b
    rsi = t30;

    // 0x14143eed6: mov r9, rsi
    r9 = v3249;

    // 0x14143eed9: shr r9, 0x16
    r9 = t31;

    // 0x14143eedd: imul r10, rcx, 0x346dc
    r10 = t32;

    // 0x14143eee8: imul rax, rcx, 0x6594b
    rax = t33;

    // 0x14143eeef: shl rsi, 0x16
    rsi = t34;

    // 0x14143eef3: add rsi, rax
    rsi = t35;

    // 0x14143ef00: mov rcx, rsi
    rcx = v3288;

    // 0x14143ef03: and rcx, r12
    rcx = t36;

    // 0x14143ef0c: seta r8b
    r8 = t37;

    // 0x14143ef10: shl rdx, 0x16
    rdx = t38;

    // 0x14143ef14: add rdx, rsi
    rdx = t39;

    // 0x14143ef17: add rdi, qword ptr [rbp - 0x10]
    rdi = t40;

    // 0x14143ef1b: add rdi, r9
    rdi = t41;

    // 0x14143ef1e: add r11, r10
    r11 = t42;

    // 0x14143ef2b: and r9, r11
    r9 = t43;

    // 0x14143ef2e: add rdi, r11
    rdi = t44;

    // 0x14143ef31: and rdx, r12
    rdx = t45;

    // 0x14143ef37: adc rdi, r8
    rdi = t46;

    // 0x14143ef3a: mov r11, rdi
    r11 = v3395;

    // 0x14143ef3d: and r11, r12
    r11 = t47;

    // 0x14143ef40: mov r8d, dword ptr [rbp - 0x18]
    r8 = t24;

    // 0x14143ef44: mov r12d, r8d
    r12 = t24;

    // 0x14143ef47: shr r12d, 0x14
    r12 = t48;

    // 0x14143ef4b: shr r14, 0x30
    r14 = t49;

    // 0x14143ef4f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2977;

    // 0x14143ef53: shr rcx, 0x30
    rcx = t50;

    // 0x14143ef57: mov rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x14143ef7a: setne sil
    rsi = t51;

    // 0x14143ef7e: sete al
    rax = t52;

    // 0x14143ef81: and eax, dword ptr [rbp - 0x38]
    rax = t53;

    // 0x14143ef84: or eax, esi
    rax = t54;

    // 0x14143ef8c: seta sil
    rsi = t55;

    // 0x14143ef90: mov r15d, dword ptr [rbp - 0x50]
    r15 = t56;

    // 0x14143ef94: mov r8d, r15d
    r8 = t56;

    // 0x14143ef97: sub r8d, ebx
    r8 = t57;

    // 0x14143efa4: sete r10b
    r10 = t58;

    // 0x14143efa8: and r10d, r15d
    r10 = t59;

    // 0x14143efab: or r10d, esi
    r10 = t60;

    // 0x14143efae: add eax, ecx
    rax = t61;

    // 0x14143efb0: imul eax, edx
    rax = t62;

    // 0x14143efb3: add eax, r14d
    rax = t63;

    // 0x14143efb6: add eax, r10d
    rax = t64;

    // 0x14143efb9: shl eax, 4
    rax = t65;

    // 0x14143efbc: or eax, r12d
    rax = t66;

    // 0x14143efbf: and eax, 0xfffff
    rax = t67;

    // 0x14143efc4: imul rcx, rax, 0x1758e2
    rcx = t68;

    // 0x14143efcb: mov rsi, rcx
    rsi = v3626;

    // 0x14143efce: shl rsi, 0x16
    rsi = t69;

    // 0x14143efd2: imul r8, rax, 0x6594b
    r8 = t70;

    // 0x14143efd9: add rsi, r8
    rsi = t71;

    // 0x14143efdc: add rdi, rsi
    rdi = t72;

    // 0x14143efe9: and rdi, r10
    rdi = t73;

    // 0x14143efec: mov rdx, rdi
    rdx = v3661;

    // 0x14143efef: shr rdx, 0x1f
    rdx = t74;

    // 0x14143eff3: shr r13, 0x16
    r13 = t75;

    // 0x14143effd: seta bl
    rbx = t76;

    // 0x14143f000: and rsi, r10
    rsi = t77;

    // 0x14143f003: imul r10d, eax, 0x346dc
    r10 = t78;

    // 0x14143f00a: shr rcx, 0x16
    rcx = t79;

    // 0x14143f013: seta al
    rax = t80;

    // 0x14143f019: adc r13d, ebx
    r13 = t81;

    // 0x14143f01c: add ecx, r10d
    rcx = t82;

    // 0x14143f01f: add ecx, r13d
    rcx = t83;

    // 0x14143f025: adc eax, ecx
    rax = t84;

    // 0x14143f027: shl eax, 0xd
    rax = t85;

    // 0x14143f02a: or edx, eax
    rdx = t86;

    // 0x14143f02c: and edx, 0x3fffff
    rdx = t87;

    // 0x14143f032: mov rcx, rdx
    rcx = v3806;

    // 0x14143f035: shl rcx, 0x16
    rcx = t88;

    // 0x14143f039: sub rcx, rdx
    rcx = t89;

    // 0x14143f03c: imul rsi, rdx, 0x3fd8f0
    rsi = t90;

    // 0x14143f043: mov rdi, rcx
    rdi = v3822;

    // 0x14143f046: shl rdi, 0x16
    rdi = t91;

    // 0x14143f04a: mov r10d, eax
    r10 = t85;

    // 0x14143f04d: shr r10d, 0x16
    r10 = t92;

    // 0x14143f051: imul r9, r10, 0x3fd8f0
    r9 = t93;

    // 0x14143f058: mov rdx, r9
    rdx = v3853;

    // 0x14143f05b: shl rdx, 0x16
    rdx = t94;

    // 0x14143f05f: add rdx, rsi
    rdx = t95;

    // 0x14143f06c: mov r8, rdx
    r8 = v3866;

    // 0x14143f06f: and r8, r11
    r8 = t96;

    // 0x14143f072: add rdx, rdi
    rdx = t97;

    // 0x14143f075: and rdx, r11
    rdx = t98;

    // 0x14143f078: and eax, 0xffc00000
    rax = t99;

    // 0x14143f07d: sub eax, r10d
    rax = t100;

    // 0x14143f080: add eax, ecx
    rax = t101;

    // 0x14143f082: add edi, eax
    rdi = t102;

    // 0x14143f084: shr r9d, 0x16
    r9 = t103;

    // 0x14143f088: shr rcx, 0x16
    rcx = t104;

    // 0x14143f08c: add ecx, r9d
    rcx = t105;

    // 0x14143f08f: add ecx, edi
    rcx = t106;

    // 0x14143f096: seta al
    rax = t107;

    // 0x14143f09c: adc eax, ecx
    rax = t108;

    // 0x14143f09e: shl rax, 0x2c
    rax = t109;

    // 0x14143f0a2: or rax, rdx
    rax = t110;

    // 0x14143f0a9: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x14143f0ad: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x14143f0cc: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2818;

    // 0x14143f100: mov rcx, rax
    rcx = v4100;

    // 0x14143f121: mov rax, qword ptr [rbp - 0x28]
    rax = v2878;

    // 0x14143f13d: mov rsi, rax
    rsi = v4137;

    // 0x14143f172: mov r8, rdx
    r8 = v4054;

    // 0x14143f178: mov rdx, rcx
    rdx = v4244;

    // 0x14143f17f: mov rax, rdi
    rax = v4042;

    // 0x14143f182: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2805;

    // 0x14143f199: imul rcx, rdx
    rcx = v4281;

    // 0x14143f1c7: add r9, rdx
    r9 = v4336;

    // 0x14143f1ca: mov r8, qword ptr [r10 + 0xf0]
    r8 = v2406;

    // 0x14143f1d6: mov r12, r8
    r12 = v4356;

    // 0x14143f1dc: mov rcx, r8
    rcx = v4356;

    // 0x14143f1f1: mov rdx, r15
    rdx = v4396;

    // 0x14143f1ff: add rdx, r13
    rdx = v4409;

    // 0x14143f209: mov rsi, rdi
    rsi = v4421;

    // 0x14143f210: add rsi, rdx
    rsi = v4413;

    // 0x14143f271: add r12, rax
    r12 = v4553;

    // 0x14143f27b: add r12, rax
    r12 = v4576;

    // 0x14143f282: add r15, r12
    r15 = v4580;

    // 0x14143f289: add rdi, r15
    rdi = v4595;

    // 0x14143f28c: mov r15, r11
    r15 = v4451;

    // 0x14143f30c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x14143f310: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x14143f31b: mov rsi, qword ptr [rdx + 0x88]
    rsi = v2058;

    // 0x14143f329: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x14143f337: mov rsi, qword ptr [rdx + 0xf8]
    rsi = v2053;

    // 0x14143f345: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2057;

    // 0x14143f353: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x14143f361: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x14143f36f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4009;

    // 0x14143f373: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2941;

    // 0x14143f382: seta dl
    rdx = t111;

    // 0x14143f3b3: or rdx, rcx
    rdx = v5016;

    // 0x14143f3c0: mov r15, qword ptr [rbp - 0x60]
    r15 = v2818;

    // 0x14143f3ce: mov rdi, rdx
    rdi = v5032;

    // 0x14143f3e5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4139;

    // 0x14143f3e9: mov rsi, qword ptr [rsi + r8]
    rsi = v4948;

    // 0x14143f3f4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4154;

    // 0x14143f3f8: mov rsi, qword ptr [rsi + r8]
    rsi = v4948;

    // 0x14143f403: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4169;

    // 0x14143f407: mov r13, qword ptr [rsi + r8]
    r13 = v4948;

    // 0x14143f40b: mov r10, r8
    r10 = v4952;

    // 0x14143f413: add rdx, rdi
    rdx = v5066;

    // 0x14143f42d: mov rdx, rax
    rdx = v4868;

    // 0x14143f43f: mov rdi, rdx
    rdi = v5185;

    // 0x14143f449: mov rdi, rax
    rdi = v4868;

    // 0x14143f474: or rdx, r8
    rdx = v5251;

    // 0x14143f477: mov rdi, rdx
    rdi = v5265;

    // 0x14143f4ad: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4212;

    // 0x14143f4b3: mov rbx, rdx
    rbx = v5327;

    // 0x14143f4bc: imul r10, rcx
    r10 = v5340;

    // 0x14143f4d1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4356;

    // 0x14143f4d5: mov rdi, rsi
    rdi = v5367;

    // 0x14143f4d8: xor rdi, rdx
    rdi = v5365;

    // 0x14143f4df: mov rcx, rdi
    rcx = v5378;

    // 0x14143f4e6: mov r10, rdi
    r10 = v5378;

    // 0x14143f4fa: mov r9, rsi
    r9 = v5367;

    // 0x14143f4fd: mov r11, rsi
    r11 = v5367;

    // 0x14143f500: xor r9, r8
    r9 = v5407;

    // 0x14143f507: mov rcx, r9
    rcx = v5420;

    // 0x14143f50e: mov rsi, r9
    rsi = v5420;

    // 0x14143f530: mov r8, r11
    r8 = v5411;

    // 0x14143f533: xor r8, rdi
    r8 = v5471;

    // 0x14143f53a: mov rcx, r8
    rcx = v5482;

    // 0x14143f541: mov rdx, r8
    rdx = v5482;

    // 0x14143f55f: mov r8, r11
    r8 = v5411;

    // 0x14143f562: xor r8, rdi
    r8 = v5529;

    // 0x14143f569: mov rcx, r8
    rcx = v5540;

    // 0x14143f570: mov r9, r8
    r9 = v5540;

    // 0x14143f5d3: mov r9, r11
    r9 = v5411;

    // 0x14143f5d6: xor r9, r8
    r9 = v5670;

    // 0x14143f5dd: mov rcx, r9
    rcx = v5681;

    // 0x14143f5e4: mov r10, r9
    r10 = v5681;

    // 0x14143f60f: mov r11, rcx
    r11 = v5742;

    // 0x14143f623: mov r8, rax
    r8 = v4868;

    // 0x14143f62d: mov rcx, r8
    rcx = v5773;

    // 0x14143f634: mov rdx, r8
    rdx = v5773;

    // 0x14143f64b: mov r10, rax
    r10 = v4868;

    // 0x14143f655: mov rcx, r10
    rcx = v5820;

    // 0x14143f65c: mov r9, r10
    r9 = v5820;

    // 0x14143f67e: mov r8, rax
    r8 = v4868;

    // 0x14143f688: mov rcx, r8
    rcx = v5882;

    // 0x14143f68f: mov r10, r8
    r10 = v5882;

    // 0x14143f6ca: mov r8, rax
    r8 = v4868;

    // 0x14143f6d4: mov rcx, r8
    rcx = v5965;

    // 0x14143f6db: mov r10, r8
    r10 = v5965;

    // 0x14143f703: mov r10, qword ptr [rbp - 0x20]
    r10 = v4244;

    // 0x14143f718: sub rdx, rdi
    rdx = v6047;

    // 0x14143f71b: imul rdx, r8
    rdx = v6049;

    // 0x14143f72d: mov r10, rcx
    r10 = v6072;

    // 0x14143f73e: mov r8, rax
    r8 = v4868;

    // 0x14143f748: mov rcx, r8
    rcx = v6103;

    // 0x14143f74f: mov r11, r8
    r11 = v6103;

    // 0x14143f76a: add rdx, rdi
    rdx = v6057;

    // 0x14143f76d: mov rcx, r11
    rcx = v6143;

    // 0x14143f78e: mov r8, rax
    r8 = v4868;

    // 0x14143f798: mov rcx, r8
    rcx = v6204;

    // 0x14143f79f: mov rdi, r8
    rdi = v6204;

    // 0x14143f7a9: add r12, rdx
    r12 = v6161;

    // 0x14143f7bd: mov rsi, rax
    rsi = v4868;

    // 0x14143f7c7: mov rcx, rsi
    rcx = v6263;

    // 0x14143f7ce: mov r8, rsi
    r8 = v6263;

    // 0x14143f7f9: mov r9, rax
    r9 = v4868;

    // 0x14143f803: mov rcx, r9
    rcx = v6330;

    // 0x14143f80a: mov rsi, r9
    rsi = v6330;

    // 0x14143f828: mov r9, rax
    r9 = v4868;

    // 0x14143f832: mov rcx, r9
    rcx = v6388;

    // 0x14143f839: mov r11, r9
    r11 = v6388;

    // 0x14143f86a: mov r11, rbx
    r11 = v5338;

    // 0x14143f884: imul r10, rsi
    r10 = v6471;

    // 0x14143f8a5: mov rcx, rax
    rcx = v6528;

    // 0x14143f8ac: mov rsi, rax
    rsi = v6528;

    // 0x14143f8dd: mov rax, r13
    rax = v5121;

    // 0x14143f8e0: xor rax, rsi
    rax = t112;

    // 0x14143f8e3: imul rax, rsi
    rax = t113;

    // 0x14143f8e7: mov rcx, rax
    rcx = v6612;

    // 0x14143f8ea: shr rcx, 0x3c
    rcx = t114;

    // 0x14143f8ee: mov rdx, rax
    rdx = v6612;

    // 0x14143f8f1: shr rdx, 0x20
    rdx = t115;

    // 0x14143f8f5: shr rdx, cl
    rdx = t116;

    // 0x14143f8f8: xor rdx, rax
    rdx = t117;

    // 0x14143f905: mov r8, r13
    r8 = v5121;

    // 0x14143f908: xor r8, rdi
    r8 = t118;

    // 0x14143f90b: imul r8, rdi
    r8 = t119;

    // 0x14143f90f: mov rcx, r8
    rcx = v6659;

    // 0x14143f912: shr rcx, 0x3c
    rcx = t120;

    // 0x14143f916: mov rax, r8
    rax = v6659;

    // 0x14143f919: shr rax, 0x20
    rax = t121;

    // 0x14143f91d: shr rax, cl
    rax = t122;

    // 0x14143f920: imul rdx, rsi
    rdx = t123;

    // 0x14143f924: xor rax, r8
    rax = t124;

    // 0x14143f927: imul rax, rdi
    rax = t125;

    // 0x14143f92b: xor rdx, rax
    rdx = t126;

    // 0x14143f938: mov rdi, r13
    rdi = v5121;

    // 0x14143f93b: xor rdi, rsi
    rdi = t127;

    // 0x14143f93e: imul rdi, rsi
    rdi = t128;

    // 0x14143f942: mov rcx, rdi
    rcx = v6721;

    // 0x14143f945: shr rcx, 0x3c
    rcx = t129;

    // 0x14143f949: mov r8, rdi
    r8 = v6721;

    // 0x14143f94c: shr r8, 0x20
    r8 = t130;

    // 0x14143f950: shr r8, cl
    r8 = t131;

    // 0x14143f95d: xor rcx, rdx
    rcx = t132;

    // 0x14143f960: xor r8, rdi
    r8 = t133;

    // 0x14143f963: imul r8, rsi
    r8 = t134;

    // 0x14143f967: xor r8, rax
    r8 = t135;

    // 0x14143f974: xor rdi, r8
    rdi = t136;

    // 0x14143f985: mov r9, qword ptr [rbp - 0x28]
    r9 = v2878;

    // 0x14143f98c: lea rdx, [r10 + rbx]
    rdx = v6492;

    // 0x14143f9ac: or rdi, rcx
    rdi = t137;

    // 0x14143f9af: sete dil
    rdi = t138;

    // 0x14143f9b3: and dil, r9b
    rdi = t139;

    // 0x14143f9c0: mov r9, r13
    r9 = v5121;

    // 0x14143f9c3: xor r9, r8
    r9 = t140;

    // 0x14143f9c6: imul r9, r8
    r9 = t141;

    // 0x14143f9ca: mov rcx, r9
    rcx = v6876;

    // 0x14143f9cd: shr rcx, 0x3c
    rcx = t142;

    // 0x14143f9d1: mov r15, r9
    r15 = v6876;

    // 0x14143f9d4: shr r15, 0x20
    r15 = t143;

    // 0x14143f9d8: shr r15, cl
    r15 = t144;

    // 0x14143f9db: xor r15, r9
    r15 = t145;

    // 0x14143f9de: imul r15, r8
    r15 = t146;

    // 0x14143f9e2: xor r15, rax
    r15 = t147;

    // 0x14143f9f8: sete r8b
    r8 = t148;

    // 0x14143fa03: mov r9, r8
    r9 = v6939;

    // 0x14143fa10: mov r8, r13
    r8 = v5121;

    // 0x14143fa13: xor r8, rdi
    r8 = t149;

    // 0x14143fa16: imul r8, rdi
    r8 = t150;

    // 0x14143fa1a: mov rcx, r8
    rcx = v6959;

    // 0x14143fa1d: shr rcx, 0x3c
    rcx = t151;

    // 0x14143fa21: mov r14, r8
    r14 = v6959;

    // 0x14143fa24: shr r14, 0x20
    r14 = t152;

    // 0x14143fa28: shr r14, cl
    r14 = t153;

    // 0x14143fa2b: xor r14, r8
    r14 = t154;

    // 0x14143fa2e: imul r14, rdi
    r14 = t155;

    // 0x14143fa32: xor r14, rax
    r14 = t156;

    // 0x14143fa35: mov rax, r14
    rax = v6999;

    // 0x14143fa38: sub rax, r12
    rax = t157;

    // 0x14143fa3b: sub rax, r10
    rax = t158;

    // 0x14143fa3e: sub rax, rbx
    rax = v7016;

    // 0x14143fa41: sub rax, rsi
    rax = v7024;

    // 0x14143fa4e: add rcx, rax
    rcx = t159;

    // 0x14143fa55: add rdx, rsi
    rdx = v7050;

    // 0x14143fa69: add rax, rcx
    rax = v7068;

    // 0x14143fa70: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2977;

    // 0x14143fa74: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4870;

    // 0x14143fa7b: sub rsi, rdi
    rsi = t160;

    // 0x14143fa7e: mov rax, qword ptr [rbp - 0x18]
    rax = v6479;

    // 0x14143fa86: or rax, qword ptr [rbp - 0x20]
    rax = v7113;

    // 0x14143fa8a: or rax, r11
    rax = v7120;

    // 0x14143fa94: imul rax, rsi
    rax = v7103;

    // 0x14143fa98: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2818;

    // 0x14143faa5: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5091;

    // 0x14143faac: mov rdx, r12
    rdx = v7170;

    // 0x14143faaf: shr rdx, cl
    rdx = t161;

    // 0x14143fab2: sub rdx, rdi
    rdx = t162;

    // 0x14143fab5: lea rcx, [rax + rdi]
    rcx = t163;

    // 0x14143fab9: sub rdx, rax
    rdx = t164;

    // 0x14143fabc: sub rsi, rax
    rsi = t165;

    // 0x14143fabf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6832;

    // 0x14143fac7: add rcx, rdx
    rcx = v7189;

    // 0x14143faca: mov rax, rsi
    rax = v7199;

    // 0x14143facd: sub rax, rdx
    rax = v7221;

    // 0x14143fadb: add rax, rcx
    rax = v7213;

    // 0x14143fae2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x14143fae6: sub r13, rcx
    r13 = t166;

    // 0x14143faed: lea rax, [rcx + r13]
    rax = v7265;

    // 0x14143fafb: imul rcx, rdx
    rcx = t167;

    // 0x14143faff: sub rcx, r13
    rcx = v7283;

    // 0x14143fb06: add rcx, rax
    rcx = v7279;

    // 0x14143fb0d: mov eax, r12d
    rax = t168;

    // 0x14143fb10: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4909;

    // 0x14143fb17: or eax, r11d
    rax = t169;

    // 0x14143fb1a: lea r9d, [r12 + r11]
    r9 = t170;

    // 0x14143fb1e: mov ecx, r9d
    rcx = t170;

    // 0x14143fb21: sub r9d, eax
    r9 = t171;

    // 0x14143fb24: mov edi, r11d
    rdi = t172;

    // 0x14143fb2c: and edi, edx
    rdi = t173;

    // 0x14143fb2e: and ecx, edx
    rcx = t174;

    // 0x14143fb30: and r9d, edx
    r9 = t175;

    // 0x14143fb33: mov rax, r11
    rax = v7321;

    // 0x14143fb36: shr rax, 0x18
    rax = t176;

    // 0x14143fb3a: mov r8d, eax
    r8 = t177;

    // 0x14143fb3d: and r8d, edx
    r8 = t178;

    // 0x14143fb46: mov rsi, r12
    rsi = v7170;

    // 0x14143fb49: shr rsi, 0x18
    rsi = t179;

    // 0x14143fb4d: lea ebx, [rsi + rax]
    rbx = t180;

    // 0x14143fb50: or eax, esi
    rax = t181;

    // 0x14143fb57: seta r13b
    r13 = t182;

    // 0x14143fb60: seta dil
    rdi = t183;

    // 0x14143fb64: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5265;

    // 0x14143fb6b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5350;

    // 0x14143fb72: mov r15b, byte ptr [rbp - 2]
    r15 = t184;

    // 0x14143fb7a: add ebx, r13d
    rbx = t185;

    // 0x14143fb7d: mov edx, ebx
    rdx = t185;

    // 0x14143fb7f: and edx, r10d
    rdx = t186;

    // 0x14143fb82: sub ebx, eax
    rbx = t187;

    // 0x14143fb84: sub ebx, edi
    rbx = t188;

    // 0x14143fb86: and r10d, ebx
    r10 = t189;

    // 0x14143fb89: shl rbx, 0x18
    rbx = t190;

    // 0x14143fb8d: or r9, rbx
    r9 = t191;

    // 0x14143fb90: mov r15, r11
    r15 = v7321;

    // 0x14143fb93: shr r15, 0x30
    r15 = t192;

    // 0x14143fb97: shr r12, 0x30
    r12 = t193;

    // 0x14143fb9b: mov ebx, r12d
    rbx = t194;

    // 0x14143fb9e: or ebx, r15d
    rbx = t195;

    // 0x14143fba6: seta cl
    rcx = t196;

    // 0x14143fba9: add esi, r13d
    rsi = t197;

    // 0x14143fbb5: sete r8b
    r8 = t198;

    // 0x14143fbb9: and r8d, r13d
    r8 = t199;

    // 0x14143fbbc: or r8d, ecx
    r8 = t200;

    // 0x14143fbc4: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x14143fbc8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7080;

    // 0x14143fbd0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7246;

    // 0x14143fbd8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7299;

    // 0x14143fbe0: seta cl
    rcx = t201;

    // 0x14143fbe3: add eax, edi
    rax = t202;

    // 0x14143fbe5: neg eax
    rax = t203;

    // 0x14143fbee: sete dl
    rdx = t204;

    // 0x14143fbf1: and edx, edi
    rdx = t205;

    // 0x14143fbf3: or edx, ecx
    rdx = t206;

    // 0x14143fbf5: add edx, ebx
    rdx = t207;

    // 0x14143fbf7: imul edx, dword ptr [rbp - 0x84]
    rdx = t208;

    // 0x14143fbfe: add r12d, r15d
    r12 = t209;

    // 0x14143fc01: add r12d, r8d
    r12 = t210;

    // 0x14143fc04: add r12d, edx
    r12 = t211;

    // 0x14143fc11: and rcx, r9
    rcx = t212;

    // 0x14143fc14: shl r12, 0x30
    r12 = t213;

    // 0x14143fc18: or rcx, r12
    rcx = t214;

    // 0x14143fc1b: mov al, byte ptr [rbp - 1]
    rax = t215;

    // 0x14143fc1e: not al
    rax = t216;

    // 0x14143fc26: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6946;

    // 0x14143fc2d: or rax, rbx
    rax = v7789;

    // 0x14143fc30: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2848;

    // 0x14143fc37: or rsi, rax
    rsi = v7798;

    // 0x14143fc3a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4883;

    // 0x14143fc41: sub rdx, rcx
    rdx = t217;

    // 0x14143fc44: imul rdx, rsi
    rdx = v7809;

    // 0x14143fc48: add rdx, rcx
    rdx = t218;

    // 0x14143fc5c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4356;

    // 0x14143fc64: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5032;

    // 0x14143fc6e: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v7850;

    // 0x14143fc79: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4009;

    // 0x14143fc7d: sub rdi, rdx
    rdi = v7870;

    // 0x14143fc80: mov r10, qword ptr [rbp - 0x10]
    r10 = v6832;

    // 0x14143fc88: sub rcx, rdx
    rcx = v7844;

    // 0x14143fc8b: add rdx, rdi
    rdx = v7882;

    // 0x14143fc8e: sub rcx, rdi
    rcx = v7886;

    // 0x14143fc95: add rcx, rdx
    rcx = v7894;

    // 0x14143fc9f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4896;

    // 0x14143fca6: sub rcx, r11
    rcx = t219;

    // 0x14143fca9: imul rcx, rsi
    rcx = v7935;

    // 0x14143fcad: add rcx, r11
    rcx = t220;

    // 0x14143fcb7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4212;

    // 0x14143fcbb: mov r8, qword ptr [rbp - 0x18]
    r8 = v6479;

    // 0x14143fcbf: or rcx, r8
    rcx = v7968;

    // 0x14143fcc2: or rcx, r10
    rcx = v7970;

    // 0x14143fcc5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6072;

    // 0x14143fcc9: or rcx, rdi
    rcx = v7977;

    // 0x14143fccc: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6512;

    // 0x14143fcd3: or rcx, r9
    rcx = v7986;

    // 0x14143fcd6: or rcx, rax
    rcx = v7995;

    // 0x14143fcd9: mov rdx, rcx
    rdx = v8002;

    // 0x14143fce6: imul rcx, rdx
    rcx = v8011;

    // 0x14143fcf7: imul rdx, r11
    rdx = v7321;

    // 0x14143fd02: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5302;

    // 0x14143fd06: or rcx, r10
    rcx = v7880;

    // 0x14143fd09: or rcx, r9
    rcx = v7993;

    // 0x14143fd0c: or rcx, rax
    rcx = v7791;

    // 0x14143fd27: add rcx, rax
    rcx = v8071;

    // 0x14143fd2a: imul rcx, qword ptr [rbp - 0x110]
    rcx = t221;

    // 0x14143fd39: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4935;

    // 0x14143fd40: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5106;

    // 0x14143fd47: sub rdx, rcx
    rdx = t222;

    // 0x14143fd58: imul rax, rcx
    rax = t223;

    // 0x14143fd5c: add rcx, rdx
    rcx = v8096;

    // 0x14143fd5f: sub rax, rdx
    rax = v8114;

    // 0x14143fd66: add rax, rcx
    rax = v8118;

    // 0x14143fd7a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5626;

    // 0x14143fd84: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6029;

    // 0x14143fd88: imul rax, rsi
    rax = v8161;

    // 0x14143fd8f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6143;

    // 0x14143fdaa: add rcx, rax
    rcx = v8175;

    // 0x14143fdba: imul rax, r8
    rax = v8217;

    // 0x14143fdbe: sub r14, rcx
    r14 = t224;

    // 0x14143fdc1: sub r14, rax
    r14 = t225;

    // 0x14143fdce: add rdx, r14
    rdx = t226;

    // 0x14143fde9: add rax, rdx
    rax = v8273;

    // 0x14143fdfd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5742;

    // 0x14143fe20: add rcx, rdx
    rcx = v8318;

    // 0x14143fe23: imul rcx, rsi
    rcx = v8320;

    // 0x14143fe3b: sub rdx, rsi
    rdx = v8332;

    // 0x14143fe4b: imul rdi, r8
    rdi = v8364;

    // 0x14143fe63: sub rdx, r8
    rdx = v8376;

    // 0x14143fe77: sub rdx, r9
    rdx = v8398;

    // 0x14143fe8b: add rax, qword ptr [rbp - 0x58]
    rax = v4029;

    // 0x14143fe92: add rax, rsi
    rax = v8450;

    // 0x14143fe98: add rax, r8
    rax = v8466;

    // 0x14143fe9b: add rax, r9
    rax = v8474;

    // 0x14143fe9e: add rax, r10
    rax = v8482;

    // 0x14143feb2: mov r12, r13
    r12 = v7619;

    // 0x14143febc: pop rbp
    rbp = v2057;

    // 0x1404eca58: mov rbp, rsp
    rbp = v8531;

    // 0x1404eca62: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1404eca6a: mov r13, qword ptr [r12 + 0x198]
    r13 = v8285;

    // 0x1404eca72: mov r11, r12
    r11 = v8516;

    // 0x1404ecaa5: mov rdi, rax
    rdi = v8599;

    // 0x1404ecab3: mov rax, r12
    rax = v8614;

    // 0x1404ecac1: mov r8, rax
    r8 = v8618;

    // 0x1404ecad4: mov r8, rcx
    r8 = v8660;

    // 0x1404ecb11: sub r9, r8
    r9 = v8716;

    // 0x1404ecb25: mov rdi, rax
    rdi = v8705;

    // 0x1404ecb42: sub rcx, r8
    rcx = v8660;

    // 0x1404ecb48: add rdx, r8
    rdx = v8797;

    // 0x1404ecb4b: mov rsi, r11
    rsi = v8557;

    // 0x1404ecb52: sub rcx, r10
    rcx = v8789;

    // 0x1404ecb59: add rdx, r10
    rdx = v8805;

    // 0x1404ecb5c: add rdx, rcx
    rdx = v8829;

    // 0x1404ecb74: mov rcx, r8
    rcx = v8815;

    // 0x1404ecb81: mov r10, r8
    r10 = v8815;

    // 0x1404ecba3: mov rax, qword ptr [r11 + 0xf0]
    rax = v7914;

    // 0x1404ecbb4: mov r11, rax
    r11 = v8944;

    // 0x1404ecbb7: xor r11, r10
    r11 = v8946;

    // 0x1404ecbbe: mov rcx, r11
    rcx = v8957;

    // 0x1404ecbc5: mov r9, r11
    r9 = v8957;

    // 0x1404ecbd6: mov r15, rbx
    r15 = v8993;

    // 0x1404ecbea: mov r10, rax
    r10 = v8944;

    // 0x1404ecbed: xor r10, r8
    r10 = v9013;

    // 0x1404ecbf4: mov rcx, r10
    rcx = v9024;

    // 0x1404ecbfb: mov r11, r10
    r11 = v9024;

    // 0x1404ecc02: shr r11, cl
    r11 = v9039;

    // 0x1404ecc19: mov r14, rax
    r14 = v8944;

    // 0x1404ecc1c: xor r14, rbx
    r14 = v9071;

    // 0x1404ecc23: mov rcx, r14
    rcx = v9082;

    // 0x1404ecc2a: mov r10, r14
    r10 = v9082;

    // 0x1404ecc55: mov rbx, rax
    rbx = v8944;

    // 0x1404ecc58: mov rdx, rax
    rdx = v8944;

    // 0x1404ecc62: xor rbx, r11
    rbx = v9139;

    // 0x1404ecc69: mov rcx, rbx
    rcx = v9163;

    // 0x1404ecc70: mov r14, rbx
    r14 = v9163;

    // 0x1404ecca2: mov rax, qword ptr [rsi + 0x158]
    rax = v2059;

    // 0x1404eccb4: sub rax, r15
    rax = t227;

    // 0x1404eccbb: add rax, r15
    rax = v9000;

    // 0x1404eccd4: mov r11, rdx
    r11 = v9143;

    // 0x1404eccd7: xor r11, r10
    r11 = v9310;

    // 0x1404eccde: mov rcx, r11
    rcx = v9321;

    // 0x1404ecce5: mov r14, r11
    r14 = v9321;

    // 0x1404ecd18: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x1404ecd29: mov r11, rax
    r11 = v9400;

    // 0x1404ecd2c: xor r11, r10
    r11 = t228;

    // 0x1404ecd2f: imul r11, r10
    r11 = t229;

    // 0x1404ecd33: mov rcx, r11
    rcx = v9413;

    // 0x1404ecd36: shr rcx, 0x3c
    rcx = t230;

    // 0x1404ecd3a: mov r9, r11
    r9 = v9413;

    // 0x1404ecd3d: shr r9, 0x20
    r9 = t231;

    // 0x1404ecd41: shr r9, cl
    r9 = t232;

    // 0x1404ecd4e: mov r14, rax
    r14 = v9400;

    // 0x1404ecd51: xor r14, rbx
    r14 = t233;

    // 0x1404ecd54: imul r14, rbx
    r14 = t234;

    // 0x1404ecd58: mov rcx, r14
    rcx = v9453;

    // 0x1404ecd5b: shr rcx, 0x3c
    rcx = t235;

    // 0x1404ecd5f: mov r15, r14
    r15 = v9453;

    // 0x1404ecd62: shr r15, 0x20
    r15 = t236;

    // 0x1404ecd66: shr r15, cl
    r15 = t237;

    // 0x1404ecd69: xor r9, r11
    r9 = t238;

    // 0x1404ecd6c: imul r9, r10
    r9 = t239;

    // 0x1404ecd70: xor r15, r14
    r15 = t240;

    // 0x1404ecd73: imul r15, rbx
    r15 = t241;

    // 0x1404ecd77: xor r15, r9
    r15 = t242;

    // 0x1404ecd84: xor rcx, r15
    rcx = t243;

    // 0x1404ecd87: mov r14, rcx
    r14 = v9513;

    // 0x1404ecd9b: mov r11, rax
    r11 = v9400;

    // 0x1404ecd9e: xor r11, r10
    r11 = t244;

    // 0x1404ecda1: imul r11, r10
    r11 = t245;

    // 0x1404ecda5: mov rcx, r11
    rcx = v9544;

    // 0x1404ecda8: shr rcx, 0x3c
    rcx = t246;

    // 0x1404ecdac: mov rbx, r11
    rbx = v9544;

    // 0x1404ecdaf: shr rbx, 0x20
    rbx = t247;

    // 0x1404ecdb3: shr rbx, cl
    rbx = t248;

    // 0x1404ecdb6: xor rbx, r11
    rbx = t249;

    // 0x1404ecdb9: imul rbx, r10
    rbx = t250;

    // 0x1404ecdbd: xor rbx, r9
    rbx = t251;

    // 0x1404ecdca: xor rdx, rbx
    rdx = t252;

    // 0x1404ecdde: mov r11, rax
    r11 = v9400;

    // 0x1404ecde1: mov r15, rax
    r15 = v9400;

    // 0x1404ecdeb: xor r11, r10
    r11 = t253;

    // 0x1404ecdee: imul r11, r10
    r11 = t254;

    // 0x1404ecdf2: mov rcx, r11
    rcx = v9635;

    // 0x1404ecdf5: shr rcx, 0x3c
    rcx = t255;

    // 0x1404ecdf9: mov rbx, r11
    rbx = v9635;

    // 0x1404ecdfc: shr rbx, 0x20
    rbx = t256;

    // 0x1404ece00: shr rbx, cl
    rbx = t257;

    // 0x1404ece03: xor rbx, r11
    rbx = t258;

    // 0x1404ece06: imul rbx, r10
    rbx = t259;

    // 0x1404ece0a: xor rbx, r9
    rbx = t260;

    // 0x1404ece17: xor rax, rbx
    rax = t261;

    // 0x1404ece1a: mov r11, rax
    r11 = v9684;

    // 0x1404ece28: mov rsi, qword ptr [rbp - 8]
    rsi = v8599;

    // 0x1404ece3f: sub r10, r8
    r10 = v9730;

    // 0x1404ece46: or rdx, r14
    rdx = t262;

    // 0x1404ece4b: or rdx, r11
    rdx = t263;

    // 0x1404ece4e: sete al
    rax = t264;

    // 0x1404ece5b: mov rbx, r15
    rbx = v9615;

    // 0x1404ece5e: xor rbx, r11
    rbx = t265;

    // 0x1404ece61: imul rbx, r11
    rbx = t266;

    // 0x1404ece65: mov rcx, rbx
    rcx = v9778;

    // 0x1404ece68: shr rcx, 0x3c
    rcx = t267;

    // 0x1404ece6c: mov r14, rbx
    r14 = v9778;

    // 0x1404ece6f: shr r14, 0x20
    r14 = t268;

    // 0x1404ece73: shr r14, cl
    r14 = t269;

    // 0x1404ece76: xor r14, rbx
    r14 = t270;

    // 0x1404ece79: imul r14, r11
    r14 = t271;

    // 0x1404ece7d: xor r14, r9
    r14 = t272;

    // 0x1404ece80: add r10, r8
    r10 = v9704;

    // 0x1404ece83: sub r14, r10
    r14 = v9818;

    // 0x1404ece90: add rdx, r14
    rdx = t273;

    // 0x1404ecea6: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v8815;

    // 0x1404ecead: mov r11, rbx
    r11 = v9871;

    // 0x1404eceb7: mov rcx, r11
    rcx = v9882;

    // 0x1404ecebe: mov r9, r11
    r9 = v9882;

    // 0x1404ececc: add rdx, r10
    rdx = v9825;

    // 0x1404ececf: mov r15, rdx
    r15 = v9915;

    // 0x1404ecee3: mov r11, rbx
    r11 = v9871;

    // 0x1404eceed: mov rcx, r11
    rcx = v9947;

    // 0x1404ecef4: mov r8, r11
    r8 = v9947;

    // 0x1404ecf12: mov r14, rbx
    r14 = v9871;

    // 0x1404ecf1c: mov rcx, rbx
    rcx = v10005;

    // 0x1404ecf23: mov r10, rbx
    r10 = v10005;

    // 0x1404ecf55: mov r11, r14
    r11 = v9996;

    // 0x1404ecf5f: mov rcx, r11
    rcx = v10083;

    // 0x1404ecf66: mov rbx, r11
    rbx = v10083;

    // 0x1404ecf7d: mov rsi, rax
    rsi = v10114;

    // 0x1404ecf9e: mov r9, rax
    r9 = v10154;

    // 0x1404ecfa8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8705;

    // 0x1404ecfbb: sub r10, r15
    r10 = v10185;

    // 0x1404ecfcc: mov rbx, r10
    rbx = v10208;

    // 0x1404ecfcf: mov rcx, rsi
    rcx = v10121;

    // 0x1404ecfe7: mov r10, r14
    r10 = v9996;

    // 0x1404ecff1: mov rcx, r10
    rcx = v10250;

    // 0x1404ecff8: mov r11, r10
    r11 = v10250;

    // 0x1404ecfff: shr r11, cl
    r11 = v10265;

    // 0x1404ed013: sub r11, r15
    r11 = v10290;

    // 0x1404ed01d: sub r11, rbx
    r11 = v10308;

    // 0x1404ed03e: add rcx, rbx
    rcx = v10212;

    // 0x1404ed041: add rcx, r15
    rcx = v9923;

    // 0x1404ed048: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8813;

    // 0x1404ed04c: mov rax, qword ptr [rdi]
    rax = v7621;

    // 0x1404ed04f: add rax, rcx
    rax = v10407;

    // 0x1404ed06e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8891;

    // 0x1404ed080: mov r15, r8
    r15 = v10464;

    // 0x1404ed097: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x1404ed09e: mov r9, r12
    r9 = v8614;

    // 0x1404ed0a4: mov rcx, r12
    rcx = v10497;

    // 0x1404ed0b7: mov r10, qword ptr [rbp - 8]
    r10 = v8599;

    // 0x1404ed0c9: add rsi, r8
    rsi = v10531;

    // 0x1404ed0ea: mov rbx, r13
    rbx = v8555;

    // 0x1404ed104: sub r12, r8
    r12 = v10611;

    // 0x1404ed117: add rdi, r8
    rdi = v10637;

    // 0x1404ed11a: mov r13, rdx
    r13 = v10174;

    // 0x1404ed121: add rdi, rcx
    rdi = v10645;

    // 0x1404ed135: mov rdi, rax
    rdi = v10493;

    // 0x1404ed138: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8553;

    // 0x1404ed163: add r11, rcx
    r11 = v10709;

    // 0x1404ed166: mov rax, qword ptr [rbp - 0x28]
    rax = v8618;

    // 0x1404ed18e: sub rsi, rcx
    rsi = v10779;

    // 0x1404ed1a1: add r11, rcx
    r11 = v10805;

    // 0x1404ed1a4: mov rax, qword ptr [rbp - 0x20]
    rax = v8776;

    // 0x1404ed1ac: add r11, rdi
    r11 = v10813;

    // 0x1404ed1dd: add r14, rcx
    r14 = v10837;

    // 0x1404ed211: sub rcx, rsi
    rcx = v10923;

    // 0x1404ed224: add r14, rsi
    r14 = v10949;

    // 0x1404ed22b: add r14, rdi
    r14 = v10957;

    // 0x1404ed27f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8944;

    // 0x1404ed286: mov rsi, r8
    rsi = v11073;

    // 0x1404ed297: mov rax, rsi
    rax = v11077;

    // 0x1404ed29d: mov rdi, rax
    rdi = v11088;

    // 0x1404ed2a0: mov rcx, rdx
    rcx = v11089;

    // 0x1404ed2c9: mov rax, r8
    rax = v11073;

    // 0x1404ed2dc: mov r10, rdx
    r10 = v11148;

    // 0x1404ed2df: mov rsi, rax
    rsi = v11147;

    // 0x1404ed2e2: add rsi, rdi
    rsi = v11093;

    // 0x1404ed310: mov rdi, rsi
    rdi = v11156;

    // 0x1404ed317: mov r9, qword ptr [rbp - 0x30]
    r9 = v8813;

    // 0x1404ed322: mov rdx, rsi
    rdx = v11156;

    // 0x1404ed337: mov r12, qword ptr [r9 + 8]
    r12 = v7634;

    // 0x1404ed342: mov r12, qword ptr [r9 + 0x30]
    r12 = v7647;

    // 0x1404ed34a: mov r12, qword ptr [r9 + 0x50]
    r12 = v2054;

    // 0x1404ed355: mov r13, qword ptr [r9 + 0xe8]
    r13 = v7821;

    // 0x1404ed363: mov r13, qword ptr [r9 + 0x100]
    r13 = v2055;

    // 0x1404ed371: mov r12, qword ptr [r9 + 0x150]
    r12 = v8081;

    // 0x1404ed37c: mov r13, qword ptr [r9 + 0x170]
    r13 = v8138;

    // 0x1404ed394: mov r13, qword ptr [rbp - 0x48]
    r13 = v8837;

    // 0x1404ed398: mov r12, qword ptr [rbp - 0x38]
    r12 = v9275;

    // 0x1404ed3bc: mov rax, rsi
    rax = v11156;

    // 0x1404ed3f8: mov r9, qword ptr [rbp - 0xf8]
    r9 = v10464;

    // 0x1404ed3ff: mov r10, qword ptr [rbp - 0xf0]
    r10 = v11043;

    // 0x1404ed41d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10550;

    // 0x1404ed42f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10659;

    // 0x1404ed45e: mov r8, qword ptr [rbp - 0x108]
    r8 = v10979;

    // 0x1404ed46c: add r8, qword ptr [rbp - 0x100]
    r8 = v11683;

    // 0x1404ed489: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8944;

    // 0x1404ed490: mov rcx, rdi
    rcx = v11715;

    // 0x1404ed4a1: mov rax, rcx
    rax = v11719;

    // 0x1404ed4a7: mov rsi, rax
    rsi = v11730;

    // 0x1404ed4b2: mov rax, rdi
    rax = v11715;

    // 0x1404ed4cf: add rax, rsi
    rax = v11735;

    // 0x1404ed4f0: add rcx, rax
    rcx = v11798;

    // 0x1404ed500: add rdi, rdi
    rdi = v11810;

    // 0x1404ed503: mov rsi, rcx
    rsi = v11800;

    // 0x1404ed506: sub rcx, rdi
    rcx = v11800;

    // 0x1404ed509: mov rdi, rax
    rdi = v11767;

    // 0x1404ed515: mov rdi, rax
    rdi = v11767;

    // 0x1404ed553: sub rbx, r10
    rbx = v11962;

    // 0x1404ed556: add r10, r8
    r10 = v11691;

    // 0x1404ed566: mov r11, qword ptr [rbp - 0x20]
    r11 = v8776;

    // 0x1404ed56e: add rax, rbx
    rax = v11988;

    // 0x1404ed589: mov r9, qword ptr [rbp - 0x50]
    r9 = v11367;

    // 0x1404ed58d: mov rsi, r9
    rsi = v12025;

    // 0x1404ed590: xor rsi, rdx
    rsi = t274;

    // 0x1404ed593: imul rsi, rdx
    rsi = t275;

    // 0x1404ed597: mov rcx, rsi
    rcx = v12036;

    // 0x1404ed59a: shr rcx, 0x3c
    rcx = t276;

    // 0x1404ed59e: mov rax, rsi
    rax = v12036;

    // 0x1404ed5a1: shr rax, 0x20
    rax = t277;

    // 0x1404ed5a5: shr rax, cl
    rax = t278;

    // 0x1404ed5b2: sub rdi, qword ptr [rbp - 0x58]
    rdi = v12065;

    // 0x1404ed5b6: xor rax, rsi
    rax = t279;

    // 0x1404ed5b9: imul rax, rdx
    rax = t280;

    // 0x1404ed5c7: mov r8, r9
    r8 = v12025;

    // 0x1404ed5ca: xor r8, rsi
    r8 = t281;

    // 0x1404ed5cd: imul r8, rsi
    r8 = t282;

    // 0x1404ed5d1: mov rcx, r8
    rcx = v12097;

    // 0x1404ed5d4: shr rcx, 0x3c
    rcx = t283;

    // 0x1404ed5d8: mov rdx, r8
    rdx = v12097;

    // 0x1404ed5db: shr rdx, 0x20
    rdx = t284;

    // 0x1404ed5df: shr rdx, cl
    rdx = t285;

    // 0x1404ed5e2: xor rdx, r8
    rdx = t286;

    // 0x1404ed5e5: imul rdx, rsi
    rdx = t287;

    // 0x1404ed5e9: xor rdx, rax
    rdx = t288;

    // 0x1404ed5f6: mov r8, r9
    r8 = v12025;

    // 0x1404ed5f9: mov r14, r9
    r14 = v12025;

    // 0x1404ed5fc: xor r8, rsi
    r8 = t289;

    // 0x1404ed5ff: imul r8, rsi
    r8 = t290;

    // 0x1404ed603: mov rcx, r8
    rcx = v12157;

    // 0x1404ed606: shr rcx, 0x3c
    rcx = t291;

    // 0x1404ed60a: mov r9, r8
    r9 = v12157;

    // 0x1404ed60d: shr r9, 0x20
    r9 = t292;

    // 0x1404ed611: shr r9, cl
    r9 = t293;

    // 0x1404ed61e: xor rcx, rdx
    rcx = t294;

    // 0x1404ed621: xor r9, r8
    r9 = t295;

    // 0x1404ed624: imul r9, rsi
    r9 = t296;

    // 0x1404ed628: xor r9, rax
    r9 = t297;

    // 0x1404ed635: xor rdx, r9
    rdx = t298;

    // 0x1404ed638: mov r10, qword ptr [rbp - 0x110]
    r10 = v10587;

    // 0x1404ed646: mov r8, r11
    r8 = v11996;

    // 0x1404ed65b: or rdx, rcx
    rdx = t299;

    // 0x1404ed65e: sete dl
    rdx = t300;

    // 0x1404ed661: and dl, r8b
    rdx = t301;

    // 0x1404ed66e: mov r8, r14
    r8 = v12148;

    // 0x1404ed671: xor r8, rsi
    r8 = t302;

    // 0x1404ed674: imul r8, rsi
    r8 = t303;

    // 0x1404ed678: mov rcx, r8
    rcx = v12288;

    // 0x1404ed67b: shr rcx, 0x3c
    rcx = t304;

    // 0x1404ed67f: mov r9, r8
    r9 = v12288;

    // 0x1404ed682: shr r9, 0x20
    r9 = t305;

    // 0x1404ed686: shr r9, cl
    r9 = t306;

    // 0x1404ed689: xor r9, r8
    r9 = t307;

    // 0x1404ed68c: imul r9, rsi
    r9 = t308;

    // 0x1404ed690: xor r9, rax
    r9 = t309;

    // 0x1404ed6a6: sete r15b
    r15 = t310;

    // 0x1404ed6ba: mov rsi, r14
    rsi = v12148;

    // 0x1404ed6bd: xor rsi, rdx
    rsi = t311;

    // 0x1404ed6c0: imul rsi, rdx
    rsi = t312;

    // 0x1404ed6c4: mov rcx, rsi
    rcx = v12369;

    // 0x1404ed6c7: shr rcx, 0x3c
    rcx = t313;

    // 0x1404ed6cb: mov r8, rsi
    r8 = v12369;

    // 0x1404ed6ce: shr r8, 0x20
    r8 = t314;

    // 0x1404ed6d2: shr r8, cl
    r8 = t315;

    // 0x1404ed6d5: xor r8, rsi
    r8 = t316;

    // 0x1404ed6d8: imul r8, rdx
    r8 = t317;

    // 0x1404ed6dc: xor r8, rax
    r8 = t318;

    // 0x1404ed6df: sub r8, qword ptr [rbp - 0x120]
    r8 = v12409;

    // 0x1404ed6e6: sub r8, qword ptr [rbp - 0x128]
    r8 = v12416;

    // 0x1404ed6ed: sub r8, qword ptr [rbp - 0x60]
    r8 = v12424;

    // 0x1404ed6f1: sub r8, rdi
    r8 = v12432;

    // 0x1404ed6fe: add rax, r8
    rax = t319;

    // 0x1404ed701: add rdi, qword ptr [rbp - 0x68]
    rdi = v10409;

    // 0x1404ed71a: add rcx, rax
    rcx = v12468;

    // 0x1404ed72b: mov rdx, r10
    rdx = v12222;

    // 0x1404ed733: mov rsi, r10
    rsi = v12222;

    // 0x1404ed73c: mov rdx, r13
    rdx = v11604;

    // 0x1404ed74a: mov rsi, qword ptr [rbp - 8]
    rsi = v11610;

    // 0x1404ed751: sub rsi, rdx
    rsi = v12568;

    // 0x1404ed754: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9712;

    // 0x1404ed75f: add rsi, rdx
    rsi = v12542;

    // 0x1404ed762: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11302;

    // 0x1404ed769: sub rcx, rsi
    rcx = v12597;

    // 0x1404ed76c: mov rax, rcx
    rax = v12599;

    // 0x1404ed76f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v9851;

    // 0x1404ed77a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11328;

    // 0x1404ed781: sub rdx, rsi
    rdx = v12615;

    // 0x1404ed784: sub rdx, rax
    rdx = v12617;

    // 0x1404ed787: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v10195;

    // 0x1404ed796: sub rcx, rdi
    rcx = v12599;

    // 0x1404ed799: add rdi, rsi
    rdi = v12589;

    // 0x1404ed79c: mov r8, qword ptr [rbp - 0x38]
    r8 = v11785;

    // 0x1404ed7a0: mov r11, r8
    r11 = v12657;

    // 0x1404ed7a3: sub r11, rsi
    r11 = v12659;

    // 0x1404ed7a6: sub r11, rax
    r11 = v12661;

    // 0x1404ed7a9: sub r11, rdx
    r11 = v12669;

    // 0x1404ed7ac: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10345;

    // 0x1404ed7b7: add rdi, rcx
    rdi = v12687;

    // 0x1404ed7ba: sub r11, rcx
    r11 = v12677;

    // 0x1404ed7bd: or r15, qword ptr [rbp - 0x48]
    r15 = v12244;

    // 0x1404ed7c5: add r11, rdi
    r11 = v12691;

    // 0x1404ed7dd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9239;

    // 0x1404ed7e1: sub rcx, r8
    rcx = v12758;

    // 0x1404ed7e8: mov rax, rdx
    rax = v12739;

    // 0x1404ed7eb: sub rax, r8
    rax = v12772;

    // 0x1404ed7ee: sub rax, rcx
    rax = v12774;

    // 0x1404ed7f1: add rcx, r8
    rcx = v12657;

    // 0x1404ed7f4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11315;

    // 0x1404ed7f8: sub rdi, rcx
    rdi = v12798;

    // 0x1404ed7fb: mov rdx, rdi
    rdx = v12800;

    // 0x1404ed802: add rcx, rdx
    rcx = v12810;

    // 0x1404ed805: sub rax, rdx
    rax = v12782;

    // 0x1404ed808: sub rdi, rdx
    rdi = v12800;

    // 0x1404ed80f: add rcx, rax
    rcx = v12838;

    // 0x1404ed812: sub rdi, rax
    rdi = v12830;

    // 0x1404ed819: mov rax, r15
    rax = v12707;

    // 0x1404ed81c: or rax, rsi
    rax = v12685;

    // 0x1404ed827: add rdi, rcx
    rdi = v12842;

    // 0x1404ed82e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9684;

    // 0x1404ed832: or rcx, qword ptr [rbp - 0x88]
    rcx = t320;

    // 0x1404ed84e: mov rax, r8
    rax = v12657;

    // 0x1404ed851: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9400;

    // 0x1404ed858: sub rax, rdi
    rax = t321;

    // 0x1404ed85b: or rcx, qword ptr [rbp - 0x90]
    rcx = t322;

    // 0x1404ed862: setne cl
    rcx = t323;

    // 0x1404ed865: mov r8, qword ptr [rbp - 0x138]
    r8 = v10154;

    // 0x1404ed873: or cl, dl
    rcx = t324;

    // 0x1404ed875: and cl, r12b
    rcx = t325;

    // 0x1404ed888: movzx ecx, cl
    rcx = t326;

    // 0x1404ed88b: and ecx, edx
    rcx = t327;

    // 0x1404ed88d: or rcx, r15
    rcx = v13015;

    // 0x1404ed890: imul rcx, rax
    rcx = t328;

    // 0x1404ed894: add rcx, rdi
    rcx = t329;

    // 0x1404ed89e: mov rax, r13
    rax = v11604;

    // 0x1404ed8a1: mov r14, qword ptr [rbp - 0xb8]
    r14 = v11328;

    // 0x1404ed8a8: or rax, r14
    rax = v13054;

    // 0x1404ed8ab: lea rcx, [r14 + r13]
    rcx = v13054;

    // 0x1404ed8af: mov rdx, rcx
    rdx = v13063;

    // 0x1404ed8b5: mov rax, r13
    rax = v11604;

    // 0x1404ed8c5: and rdx, r8
    rdx = t330;

    // 0x1404ed8c8: mov rsi, r14
    rsi = v13054;

    // 0x1404ed8cb: shr rsi, 0x28
    rsi = t331;

    // 0x1404ed8d6: or edi, esi
    rdi = t332;

    // 0x1404ed8db: adc r13d, esi
    r13 = t333;

    // 0x1404ed8e4: sbb r13d, edi
    r13 = t334;

    // 0x1404ed8e7: shl r13, 0x28
    r13 = t335;

    // 0x1404ed8eb: or r13, rcx
    r13 = v13160;

    // 0x1404ed8f5: mov r10, qword ptr [rbp - 8]
    r10 = v11610;

    // 0x1404ed8fc: or eax, r14d
    rax = t336;

    // 0x1404ed8ff: lea esi, [r10 + r14]
    rsi = t337;

    // 0x1404ed903: mov ebx, esi
    rbx = t337;

    // 0x1404ed913: and ebx, r15d
    rbx = t338;

    // 0x1404ed919: mov rcx, r10
    rcx = v13185;

    // 0x1404ed925: mov rdx, r14
    rdx = v13054;

    // 0x1404ed928: shr rdx, 0x15
    rdx = t339;

    // 0x1404ed92c: lea r8d, [rcx + rdx]
    r8 = t340;

    // 0x1404ed930: or ecx, edx
    rcx = t341;

    // 0x1404ed937: seta r13b
    r13 = t342;

    // 0x1404ed93f: seta al
    rax = t343;

    // 0x1404ed945: add r8d, r13d
    r8 = t344;

    // 0x1404ed948: mov r9d, r8d
    r9 = t344;

    // 0x1404ed94b: sub r8d, ecx
    r8 = t345;

    // 0x1404ed94e: sub r8d, eax
    r8 = t346;

    // 0x1404ed951: mov eax, r8d
    rax = t346;

    // 0x1404ed954: shl r8, 0x15
    r8 = t347;

    // 0x1404ed958: or rsi, r8
    rsi = v13346;

    // 0x1404ed95b: and r9d, r15d
    r9 = t348;

    // 0x1404ed95e: and eax, r15d
    rax = t349;

    // 0x1404ed961: mov r8d, eax
    r8 = t349;

    // 0x1404ed964: mov r12, r14
    r12 = v13054;

    // 0x1404ed967: shr r12, 0x2a
    r12 = t350;

    // 0x1404ed97b: lea eax, [r10 + r12]
    rax = t351;

    // 0x1404ed97f: or r10d, r12d
    r10 = t352;

    // 0x1404ed988: seta r11b
    r11 = t353;

    // 0x1404ed990: add edx, r13d
    rdx = t354;

    // 0x1404ed99b: sete bl
    rbx = t355;

    // 0x1404ed99e: mov edi, ebx
    rdi = t356;

    // 0x1404ed9a0: and edi, r13d
    rdi = t357;

    // 0x1404ed9a3: or edi, r11d
    rdi = t358;

    // 0x1404ed9ac: seta r13b
    r13 = t359;

    // 0x1404ed9b0: mov r9d, dword ptr [rbp - 0xc]
    r9 = t360;

    // 0x1404ed9b4: add ecx, r9d
    rcx = t361;

    // 0x1404ed9b7: neg ecx
    rcx = t362;

    // 0x1404ed9c2: sete r8b
    r8 = t363;

    // 0x1404ed9d0: and rdx, rsi
    rdx = t364;

    // 0x1404ed9d3: mov esi, r8d
    rsi = t365;

    // 0x1404ed9d6: and esi, r9d
    rsi = t366;

    // 0x1404ed9d9: or esi, r13d
    rsi = t367;

    // 0x1404ed9dc: add eax, edi
    rax = t368;

    // 0x1404ed9de: mov r9d, eax
    r9 = t368;

    // 0x1404ed9e1: and r9d, r15d
    r9 = t369;

    // 0x1404ed9e4: sub eax, r10d
    rax = t370;

    // 0x1404ed9e7: sub eax, esi
    rax = t371;

    // 0x1404ed9e9: and r15d, eax
    r15 = t372;

    // 0x1404ed9ec: shl rax, 0x2a
    rax = t373;

    // 0x1404ed9f0: or rdx, rax
    rdx = t374;

    // 0x1404ed9f3: mov rax, qword ptr [rbp - 8]
    rax = v11610;

    // 0x1404ed9fb: shr r14, 0x3f
    r14 = t375;

    // 0x1404ed9ff: mov ecx, r14d
    rcx = t376;

    // 0x1404eda02: xor cl, al
    rcx = t377;

    // 0x1404eda04: or r14b, al
    r14 = v13639;

    // 0x1404eda07: xor r14b, cl
    r14 = t378;

    // 0x1404eda11: seta cl
    rcx = t379;

    // 0x1404eda14: and bl, byte ptr [rbp - 0x80]
    rbx = t380;

    // 0x1404eda17: or r11b, bl
    r11 = t381;

    // 0x1404eda1a: add edi, r12d
    rdi = t382;

    // 0x1404eda23: sete al
    rax = t383;

    // 0x1404eda26: and al, r11b
    rax = t384;

    // 0x1404eda29: or al, cl
    rax = t385;

    // 0x1404eda2b: xor al, r14b
    rax = t386;

    // 0x1404eda31: mov r12, qword ptr [rbp - 0x30]
    r12 = v8813;

    // 0x1404eda35: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12491;

    // 0x1404eda3d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12718;

    // 0x1404eda46: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12893;

    // 0x1404eda4f: seta cl
    rcx = t387;

    // 0x1404eda52: mov rdi, qword ptr [rbp - 0x98]
    rdi = v13033;

    // 0x1404eda61: and r8b, byte ptr [rbp - 0xc]
    r8 = t388;

    // 0x1404eda65: or r13b, r8b
    r13 = t389;

    // 0x1404eda68: add esi, r10d
    rsi = t390;

    // 0x1404eda6b: neg esi
    rsi = t391;

    // 0x1404eda73: sete bl
    rbx = t392;

    // 0x1404eda76: and bl, r13b
    rbx = t393;

    // 0x1404eda79: or bl, cl
    rbx = t394;

    // 0x1404eda7b: xor bl, al
    rbx = t395;

    // 0x1404eda7d: movzx eax, bl
    rax = t396;

    // 0x1404eda80: shl rax, 0x3f
    rax = t397;

    // 0x1404eda84: btr rdx, 0x3f
    rdx = t398;

    // 0x1404eda89: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13167;

    // 0x1404eda90: sub rdx, rcx
    rdx = t399;

    // 0x1404eda93: add rdx, rax
    rdx = t400;

    // 0x1404eda96: mov r13, qword ptr [rbp - 0xc8]
    r13 = v9712;

    // 0x1404edaa1: mov rax, qword ptr [rbp - 0x18]
    rax = v12739;

    // 0x1404edaa5: sub rax, rcx
    rax = t401;

    // 0x1404edaa8: add rcx, rdx
    rcx = v13873;

    // 0x1404edaab: mov r8, qword ptr [rbp - 0x130]
    r8 = v11341;

    // 0x1404edab2: sub r8, rcx
    r8 = t402;

    // 0x1404edab5: mov rsi, r8
    rsi = v13917;

    // 0x1404edab8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9851;

    // 0x1404edac3: sub rax, rsi
    rax = v13899;

    // 0x1404edac6: sub rax, rdx
    rax = v13933;

    // 0x1404edac9: sub r8, rsi
    r8 = v13917;

    // 0x1404edacc: add rsi, rcx
    rsi = v13907;

    // 0x1404edacf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v10195;

    // 0x1404edada: sub r8, rax
    r8 = v13949;

    // 0x1404edadd: add rsi, rax
    rsi = v13957;

    // 0x1404edae5: add rsi, r8
    rsi = v13979;

    // 0x1404edaf0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8944;

    // 0x1404edaf7: mov rdx, qword ptr [rbp - 0x170]
    rdx = v9000;

    // 0x1404edb01: mov r10, rdi
    r10 = v13927;

    // 0x1404edb04: mov r9, rdi
    r9 = v13927;

    // 0x1404edb07: or r10, r13
    r10 = v13891;

    // 0x1404edb0a: mov rax, r10
    rax = v14026;

    // 0x1404edb11: add rdx, rax
    rdx = v14012;

    // 0x1404edb14: sub rcx, rax
    rcx = v14014;

    // 0x1404edb17: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11663;

    // 0x1404edb22: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11944;

    // 0x1404edb29: lea rax, [rdx + rsi]
    rax = v14039;

    // 0x1404edb2d: sub rcx, rsi
    rcx = v14047;

    // 0x1404edb30: sub rdi, rsi
    rdi = v14071;

    // 0x1404edb33: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10345;

    // 0x1404edb3e: add rax, rcx
    rax = v14079;

    // 0x1404edb41: sub rdi, rcx
    rdi = v14089;

    // 0x1404edb49: add rdi, rax
    rdi = v14103;

    // 0x1404edb54: mov rax, qword ptr [rbp - 0xd0]
    rax = v8815;

    // 0x1404edb75: mov r11, qword ptr [rbp - 0xe8]
    r11 = v8891;

    // 0x1404edb98: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9382;

    // 0x1404edbbb: add r15, r14
    r15 = v14215;

    // 0x1404edbc2: sub r14, r15
    r14 = v14205;

    // 0x1404edbcf: add rsi, r14
    rsi = v14237;

    // 0x1404edbd6: sub r14, rsi
    r14 = v14229;

    // 0x1404edbd9: add rcx, r14
    rcx = v14209;

    // 0x1404edbe0: sub r14, rcx
    r14 = v14251;

    // 0x1404edbed: add rdi, r14
    rdi = v14279;

    // 0x1404edbf0: mov rax, r8
    rax = v14097;

    // 0x1404edbf7: sub r14, rdi
    r14 = v14271;

    // 0x1404edc04: add r8, r14
    r8 = v14303;

    // 0x1404edc07: mov r9, qword ptr [rbp - 0x48]
    r9 = v12244;

    // 0x1404edc0f: or r9, rbx
    r9 = v13965;

    // 0x1404edc12: or r9, rax
    r9 = v14289;

    // 0x1404edc15: or r9, r10
    r9 = v14026;

    // 0x1404edc18: mov r10, qword ptr [rbp - 0x158]
    r10 = v11354;

    // 0x1404edc1f: sub r10, r11
    r10 = t403;

    // 0x1404edc22: mov r12, qword ptr [rbp - 0x58]
    r12 = v12351;

    // 0x1404edc26: or r9, r12
    r9 = v14350;

    // 0x1404edc2d: add r10, r11
    r10 = v14186;

    // 0x1404edc30: mov rax, qword ptr [rbp - 0x30]
    rax = v8813;

    // 0x1404edc53: add r9, r10
    r9 = v14390;

    // 0x1404edc56: imul r9, qword ptr [rbp - 0x50]
    r9 = t404;

    // 0x1404edc62: mov r10, qword ptr [rbp - 0x38]
    r10 = v11785;

    // 0x1404edc66: mov rbx, qword ptr [rbp - 8]
    rbx = v11610;

    // 0x1404edc6a: sub r10, rbx
    r10 = v14415;

    // 0x1404edc75: mov r13, r10
    r13 = v14427;

    // 0x1404edc78: mov r11, qword ptr [rbp - 0x160]
    r11 = v11380;

    // 0x1404edc7f: sub r11, r9
    r11 = v14435;

    // 0x1404edc82: mov r10, r11
    r10 = v14437;

    // 0x1404edc8d: mov rax, qword ptr [rbp - 0x18]
    rax = v12739;

    // 0x1404edc91: sub rax, rbx
    rax = v14451;

    // 0x1404edc94: sub rax, r13
    rax = v14453;

    // 0x1404edc97: sub rax, r10
    rax = v14461;

    // 0x1404edca2: add r9, r10
    r9 = v14447;

    // 0x1404edca5: sub r11, r10
    r11 = v14437;

    // 0x1404edca8: add r9, rax
    r9 = v14477;

    // 0x1404edcab: sub r11, rax
    r11 = v14489;

    // 0x1404edcb3: add r11, r9
    r11 = v14497;

    // 0x1404edcb6: mov rax, qword ptr [rbp - 0x30]
    rax = v8813;

    // 0x1404edcc1: sub r14, r8
    r14 = v14295;

    // 0x1404edcce: add r9, r14
    r9 = v14546;

    // 0x1404edcd5: add rdx, qword ptr [rbp - 0xe0]
    rdx = v10493;

    // 0x1404edcdc: add rdx, r15
    rdx = v14560;

    // 0x1404edcdf: add rdx, rsi
    rdx = v14568;

    // 0x1404edce2: add rdx, rcx
    rdx = v14576;

    // 0x1404edce5: add rdx, rdi
    rdx = v14584;

    // 0x1404edce8: add rdx, r8
    rdx = v14592;

    // 0x1404edceb: add rdx, r9
    rdx = v14600;

    // 0x1404edcff: mov r12, rax
    r12 = v14525;

    // 0x1404edd09: pop rbp
    rbp = v8526;

    // 0x14048248c: mov rsp, r12
    rsp = v14634;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13756;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13769;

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
    rsi = v13784;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13991;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14123;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7947;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14363;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8027;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14400;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14517;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14668;

    // 0x14014ff7b: mov rax, rcx
    rax = v14662;

    // 0x14014ff88: mov r10, rsi
    r10 = v14796;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14804;

    // 0x14014ff96: mov rcx, r10
    rcx = v14804;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14718;

    // 0x14014ffa3: xor rbx, r10
    rbx = v14826;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v14842;

    // 0x14014ffb1: or rax, r9
    rax = v14692;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v14891;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v14893;

    // 0x140150003: sub r9, rdx
    r9 = v14913;

    // 0x140150006: mov rdx, rax
    rdx = v14860;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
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
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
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
    *(uint8_t*)0x7fff001fee97 = t419;
    *(uint8_t*)0x7fff001fee96 = t420;
    *(uint8_t*)0x7fff001fee95 = t421;
    *(uint8_t*)0x7fff001fee94 = t422;
    *(uint8_t*)0x7fff001fee93 = t423;
    *(uint8_t*)0x7fff001fee92 = t424;
    *(uint8_t*)0x7fff001fee91 = t425;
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
    *(uint8_t*)0x7fff001feecf = t426;
    *(uint8_t*)0x7fff001feece = t427;
    *(uint8_t*)0x7fff001feecd = t428;
    *(uint8_t*)0x7fff001feecc = t429;
    *(uint8_t*)0x7fff001feecb = t430;
    *(uint8_t*)0x7fff001feeca = t431;
    *(uint8_t*)0x7fff001feec9 = t432;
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
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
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
    *(uint8_t*)0x7fff001fef2f = t440;
    *(uint8_t*)0x7fff001fef2e = t441;
    *(uint8_t*)0x7fff001fef2d = t442;
    *(uint8_t*)0x7fff001fef2c = t443;
    *(uint8_t*)0x7fff001fef2b = t444;
    *(uint8_t*)0x7fff001fef2a = t445;
    *(uint8_t*)0x7fff001fef29 = t446;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t447;
    *(uint8_t*)0x7fff001fef3e = t448;
    *(uint8_t*)0x7fff001fef3d = t449;
    *(uint8_t*)0x7fff001fef3c = t450;
    *(uint8_t*)0x7fff001fef3b = t451;
    *(uint8_t*)0x7fff001fef3a = t452;
    *(uint8_t*)0x7fff001fef39 = t453;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t454;
    *(uint8_t*)0x7fff001fef46 = t455;
    *(uint8_t*)0x7fff001fef45 = t456;
    *(uint8_t*)0x7fff001fef44 = t457;
    *(uint8_t*)0x7fff001fef43 = t458;
    *(uint8_t*)0x7fff001fef42 = t459;
    *(uint8_t*)0x7fff001fef41 = t460;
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
    *(uint8_t*)0x7fff001fef67 = t461;
    *(uint8_t*)0x7fff001fef66 = t462;
    *(uint8_t*)0x7fff001fef65 = t463;
    *(uint8_t*)0x7fff001fef64 = t464;
    *(uint8_t*)0x7fff001fef63 = t465;
    *(uint8_t*)0x7fff001fef62 = t466;
    *(uint8_t*)0x7fff001fef61 = t467;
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
    *(uint8_t*)0x7fff001fef97 = t468;
    *(uint8_t*)0x7fff001fef96 = t469;
    *(uint8_t*)0x7fff001fef95 = t470;
    *(uint8_t*)0x7fff001fef94 = t471;
    *(uint8_t*)0x7fff001fef93 = t472;
    *(uint8_t*)0x7fff001fef92 = t473;
    *(uint8_t*)0x7fff001fef91 = t474;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t475;
    *(uint8_t*)0x7fff001fef9e = t476;
    *(uint8_t*)0x7fff001fef9d = t477;
    *(uint8_t*)0x7fff001fef9c = t478;
    *(uint8_t*)0x7fff001fef9b = t479;
    *(uint8_t*)0x7fff001fef9a = t480;
    *(uint8_t*)0x7fff001fef99 = t481;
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
    *(uint8_t*)0x7fff001fefb7 = t482;
    *(uint8_t*)0x7fff001fefb6 = t483;
    *(uint8_t*)0x7fff001fefb5 = t484;
    *(uint8_t*)0x7fff001fefb4 = t485;
    *(uint8_t*)0x7fff001fefb3 = t486;
    *(uint8_t*)0x7fff001fefb2 = t487;
    *(uint8_t*)0x7fff001fefb1 = t488;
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

    // 0x14042a19b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14111e349: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14111e35a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14143ed85: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14143ed95: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t489;
    *(uint8_t*)0x7fff001fedb6 = t490;
    *(uint8_t*)0x7fff001fedb5 = t491;
    *(uint8_t*)0x7fff001fedb4 = t492;
    *(uint8_t*)0x7fff001fedb3 = t493;
    *(uint8_t*)0x7fff001fedb2 = t494;
    *(uint8_t*)0x7fff001fedb1 = t495;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14143eda1: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x14143edad: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x14143edbd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf197ae6ee9b7fd65;

    // 0x14143edc3: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v2848;

    // 0x14143edd6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf197ae6ee9b7fd66;

    // 0x14143eddf: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2878;

    // 0x14143edfa: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2904;

    // 0x14143ee12: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2941;

    // 0x14143ee2d: mov edx, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x14143ee30: and edx, edi
    *(bytes<0>*)<sym> = t497;

    // 0x14143ee37: mov eax, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x14143ee3a: sub eax, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x14143ee3c: mov esi, ebx
    *(bytes<0>*)<sym> = t499;

    // 0x14143ee3e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t500;
    *(uint8_t*)0x7fff001fedce = t501;
    *(uint8_t*)0x7fff001fedcd = t502;
    *(uint8_t*)0x7fff001fedcc = t503;
    *(uint8_t*)0x7fff001fedcb = t504;
    *(uint8_t*)0x7fff001fedca = t505;
    *(uint8_t*)0x7fff001fedc9 = t506;
    *(uint64_t*)0x7fff001fedc8 = v2977;

    // 0x14143ee42: neg esi
    *(bytes<0>*)<sym> = t507;

    // 0x14143ee44: and eax, edi
    *(bytes<0>*)<sym> = t508;

    // 0x14143ee4d: mov r8d, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x14143ee50: and r8d, edi
    *(bytes<0>*)<sym> = t510;

    // 0x14143ee53: mov dword ptr [rbp - 0x58], r8d
    *(uint8_t*)0x7fff001feddb = t511;
    *(uint8_t*)0x7fff001fedda = t512;
    *(uint8_t*)0x7fff001fedd9 = t513;
    *(uint32_t*)0x7fff001fedd8 = v3034;

    // 0x14143ee5e: test esi, 0xffffff
    *(bytes<0>*)<sym> = t514;

    // 0x14143ee68: mov dword ptr [rbp - 0x38], r8d
    *(uint32_t*)0x7fff001fedf8 = t515;

    // 0x14143ee6e: cmp edx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x14143ee74: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = t517;

    // 0x14143ee77: add ebx, r8d
    *(bytes<0>*)<sym> = t518;

    // 0x14143ee7a: sub ecx, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x14143ee7c: add ecx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x14143ee7e: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14143eea0: neg r15d
    *(bytes<0>*)<sym> = t521;

    // 0x14143eea3: and esi, edi
    *(bytes<0>*)<sym> = t522;

    // 0x14143eea5: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = t523;
    *(uint8_t*)0x7fff001fee1a = t524;
    *(uint8_t*)0x7fff001fee19 = t525;
    *(uint32_t*)0x7fff001fee18 = v3193;

    // 0x14143eecb: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v3234;

    // 0x14143eee4: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t533;
    *(uint8_t*)0x7fff001fee16 = t534;
    *(uint8_t*)0x7fff001fee15 = t535;
    *(uint8_t*)0x7fff001fee14 = t536;
    *(uint8_t*)0x7fff001fee13 = t537;
    *(uint8_t*)0x7fff001fee12 = t538;
    *(uint8_t*)0x7fff001fee11 = t539;
    *(uint64_t*)0x7fff001fee10 = v3262;

    // 0x14143ef09: cmp rax, rcx
    *(bytes<0>*)<sym> = t540;

    // 0x14143ef34: cmp rdx, rcx
    *(bytes<0>*)<sym> = t541;

    // 0x14143ef47: shr r12d, 0x14
    *(bytes<0>*)<sym> = t542;

    // 0x14143ef69: mov dword ptr [rbp - 0x84], edx
    *(uint32_t*)0x7fff001fedac = 0x2993ac97;

    // 0x14143ef73: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t543;

    // 0x14143ef81: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t544;

    // 0x14143ef84: or eax, esi
    *(bytes<0>*)<sym> = t545;

    // 0x14143ef88: cmp dword ptr [rbp - 0x58], r8d
    *(bytes<0>*)<sym> = t546;

    // 0x14143ef90: mov r15d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t517;

    // 0x14143ef97: sub r8d, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x14143ef9d: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t548;

    // 0x14143efa8: and r10d, r15d
    *(bytes<0>*)<sym> = t549;

    // 0x14143efab: or r10d, esi
    *(bytes<0>*)<sym> = t550;

    // 0x14143efae: add eax, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x14143efb0: imul eax, edx
    *(bytes<0>*)<sym> = t552;

    // 0x14143efb3: add eax, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x14143efb6: add eax, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x14143efb9: shl eax, 4
    *(bytes<0>*)<sym> = t555;

    // 0x14143efbc: or eax, r12d
    *(bytes<0>*)<sym> = t556;

    // 0x14143efbf: and eax, 0xfffff
    *(bytes<0>*)<sym> = t557;

    // 0x14143eff9: cmp qword ptr [rbp - 0x20], r9
    *(bytes<0>*)<sym> = t558;

    // 0x14143f003: imul r10d, eax, 0x346dc
    *(bytes<0>*)<sym> = t559;

    // 0x14143f010: cmp r8, rsi
    *(bytes<0>*)<sym> = t560;

    // 0x14143f016: cmp r11, r9
    *(bytes<0>*)<sym> = t561;

    // 0x14143f019: adc r13d, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x14143f01c: add ecx, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x14143f01f: add ecx, r13d
    *(bytes<0>*)<sym> = t564;

    // 0x14143f022: cmp rdi, rsi
    *(bytes<0>*)<sym> = t565;

    // 0x14143f025: adc eax, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x14143f027: shl eax, 0xd
    *(bytes<0>*)<sym> = t567;

    // 0x14143f02a: or edx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x14143f02c: and edx, 0x3fffff
    *(bytes<0>*)<sym> = t569;

    // 0x14143f04d: shr r10d, 0x16
    *(bytes<0>*)<sym> = t570;

    // 0x14143f078: and eax, 0xffc00000
    *(bytes<0>*)<sym> = t571;

    // 0x14143f07d: sub eax, r10d
    *(bytes<0>*)<sym> = t572;

    // 0x14143f080: add eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x14143f082: add edi, eax
    *(bytes<0>*)<sym> = t574;

    // 0x14143f084: shr r9d, 0x16
    *(bytes<0>*)<sym> = t575;

    // 0x14143f08c: add ecx, r9d
    *(bytes<0>*)<sym> = t576;

    // 0x14143f08f: add ecx, edi
    *(bytes<0>*)<sym> = t577;

    // 0x14143f093: cmp rsi, r8
    *(bytes<0>*)<sym> = t578;

    // 0x14143f099: cmp rdx, r8
    *(bytes<0>*)<sym> = t579;

    // 0x14143f09c: adc eax, ecx
    *(bytes<0>*)<sym> = t580;

    // 0x14143f0a5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t581;
    *(uint8_t*)0x7fff001fede6 = t582;
    *(uint8_t*)0x7fff001fede5 = t583;
    *(uint8_t*)0x7fff001fede4 = t584;
    *(uint8_t*)0x7fff001fede3 = t585;
    *(uint8_t*)0x7fff001fede2 = t586;
    *(uint8_t*)0x7fff001fede1 = t587;
    *(uint64_t*)0x7fff001fede0 = v4009;

    // 0x14143f0b4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4029;

    // 0x14143f129: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4139;

    // 0x14143f131: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4154;

    // 0x14143f139: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4169;

    // 0x14143f159: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x69fbeb20b2c9c585;

    // 0x14143f15f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4212;

    // 0x14143f16f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x69fbeb20b2c9c586;

    // 0x14143f17b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4244;

    // 0x14143f1df: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4356;

    // 0x14143f24f: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f258: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f296: cmp r13, rdx
    *(bytes<0>*)<sym> = v4409;

    // 0x14143f29d: cmp r11, rdx
    *(bytes<0>*)<sym> = v4451;

    // 0x14143f2f5: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f2fa: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f30a: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f313: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4855;

    // 0x14143f322: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t588;
    *(uint8_t*)0x7fff001fed5e = t589;
    *(uint8_t*)0x7fff001fed5d = t590;
    *(uint8_t*)0x7fff001fed5c = t591;
    *(uint8_t*)0x7fff001fed5b = t592;
    *(uint8_t*)0x7fff001fed5a = t593;
    *(uint8_t*)0x7fff001fed59 = t594;
    *(uint64_t*)0x7fff001fed58 = v4870;

    // 0x14143f330: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t595;
    *(uint8_t*)0x7fff001fed3e = t596;
    *(uint8_t*)0x7fff001fed3d = t597;
    *(uint8_t*)0x7fff001fed3c = t598;
    *(uint8_t*)0x7fff001fed3b = t599;
    *(uint8_t*)0x7fff001fed3a = t600;
    *(uint8_t*)0x7fff001fed39 = t601;
    *(uint64_t*)0x7fff001fed38 = v4883;

    // 0x14143f33e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t602;
    *(uint8_t*)0x7fff001fed36 = t603;
    *(uint8_t*)0x7fff001fed35 = t604;
    *(uint8_t*)0x7fff001fed34 = t605;
    *(uint8_t*)0x7fff001fed33 = t606;
    *(uint8_t*)0x7fff001fed32 = t607;
    *(uint8_t*)0x7fff001fed31 = t608;
    *(uint64_t*)0x7fff001fed30 = v4896;

    // 0x14143f34c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t609;
    *(uint8_t*)0x7fff001fed56 = t610;
    *(uint8_t*)0x7fff001fed55 = t611;
    *(uint8_t*)0x7fff001fed54 = t612;
    *(uint8_t*)0x7fff001fed53 = t613;
    *(uint8_t*)0x7fff001fed52 = t614;
    *(uint8_t*)0x7fff001fed51 = t615;
    *(uint64_t*)0x7fff001fed50 = v4909;

    // 0x14143f35a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t616;
    *(uint8_t*)0x7fff001fed26 = t617;
    *(uint8_t*)0x7fff001fed25 = t618;
    *(uint8_t*)0x7fff001fed24 = t619;
    *(uint8_t*)0x7fff001fed23 = t620;
    *(uint8_t*)0x7fff001fed22 = t621;
    *(uint8_t*)0x7fff001fed21 = t622;
    *(uint64_t*)0x7fff001fed20 = v4922;

    // 0x14143f368: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t623;
    *(uint8_t*)0x7fff001fed1e = t624;
    *(uint8_t*)0x7fff001fed1d = t625;
    *(uint8_t*)0x7fff001fed1c = t626;
    *(uint8_t*)0x7fff001fed1b = t627;
    *(uint8_t*)0x7fff001fed1a = t628;
    *(uint8_t*)0x7fff001fed19 = t629;
    *(uint64_t*)0x7fff001fed18 = v4935;

    // 0x14143f37e: mov qword ptr [rsi + r8], rdx
    *(uint8_t*)0x7fff001feda7 = t630;
    *(uint8_t*)0x7fff001feda6 = t631;
    *(uint8_t*)0x7fff001feda5 = t632;
    *(uint8_t*)0x7fff001feda4 = t633;
    *(uint8_t*)0x7fff001feda3 = t634;
    *(uint8_t*)0x7fff001feda2 = t635;
    *(uint8_t*)0x7fff001feda1 = t636;
    *(uint64_t*)0x7fff001feda0 = v4948;

    // 0x14143f385: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f3d1: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5032;

    // 0x14143f3ed: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t637;
    *(uint8_t*)0x7fff001fed7e = t638;
    *(uint8_t*)0x7fff001fed7d = t639;
    *(uint8_t*)0x7fff001fed7c = t640;
    *(uint8_t*)0x7fff001fed7b = t641;
    *(uint8_t*)0x7fff001fed7a = t642;
    *(uint8_t*)0x7fff001fed79 = t643;
    *(uint64_t*)0x7fff001fed78 = v5091;

    // 0x14143f3fc: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t644;
    *(uint8_t*)0x7fff001fed2e = t645;
    *(uint8_t*)0x7fff001fed2d = t646;
    *(uint8_t*)0x7fff001fed2c = t647;
    *(uint8_t*)0x7fff001fed2b = t648;
    *(uint8_t*)0x7fff001fed2a = t649;
    *(uint8_t*)0x7fff001fed29 = t650;
    *(uint64_t*)0x7fff001fed28 = v5106;

    // 0x14143f420: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001feda0 = v5129;

    // 0x14143f436: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x14143f453: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x14143f47a: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v5265;

    // 0x14143f48d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6631a5ecb346efb;

    // 0x14143f494: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5302;

    // 0x14143f4a2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6631a5ecb346efc;

    // 0x14143f4c0: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v5350;

    // 0x14143f5ad: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v5626;

    // 0x14143f602: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3289bf6562c871c2;

    // 0x14143f612: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5742;

    // 0x14143f70a: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6029;

    // 0x14143f730: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6072;

    // 0x14143f763: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v6143;

    // 0x14143f880: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6479;

    // 0x14143f97b: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v6512;

    // 0x14143f9a4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6832;

    // 0x14143f9ef: cmp r15, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x14143fa6c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7080;

    // 0x14143fa8d: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7127;

    // 0x14143fad0: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v6946;

    // 0x14143fade: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t652;
    *(uint8_t*)0x7fff001fedce = t653;
    *(uint8_t*)0x7fff001fedcd = t654;
    *(uint8_t*)0x7fff001fedcc = t655;
    *(uint8_t*)0x7fff001fedcb = t656;
    *(uint8_t*)0x7fff001fedca = t657;
    *(uint8_t*)0x7fff001fedc9 = t658;
    *(uint64_t*)0x7fff001fedc8 = v7246;

    // 0x14143fb09: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t659;
    *(uint8_t*)0x7fff001fedb6 = t660;
    *(uint8_t*)0x7fff001fedb5 = t661;
    *(uint8_t*)0x7fff001fedb4 = t662;
    *(uint8_t*)0x7fff001fedb3 = t663;
    *(uint8_t*)0x7fff001fedb2 = t664;
    *(uint8_t*)0x7fff001fedb1 = t665;
    *(uint64_t*)0x7fff001fedb0 = v7299;

    // 0x14143fb0d: mov eax, r12d
    *(bytes<0>*)<sym> = t666;

    // 0x14143fb17: or eax, r11d
    *(bytes<0>*)<sym> = t667;

    // 0x14143fb1a: lea r9d, [r12 + r11]
    *(bytes<0>*)<sym> = t668;

    // 0x14143fb21: sub r9d, eax
    *(bytes<0>*)<sym> = t669;

    // 0x14143fb24: mov edi, r11d
    *(bytes<0>*)<sym> = t670;

    // 0x14143fb2c: and edi, edx
    *(bytes<0>*)<sym> = t671;

    // 0x14143fb2e: and ecx, edx
    *(bytes<0>*)<sym> = t672;

    // 0x14143fb30: and r9d, edx
    *(bytes<0>*)<sym> = t673;

    // 0x14143fb3a: mov r8d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x14143fb3d: and r8d, edx
    *(bytes<0>*)<sym> = t675;

    // 0x14143fb4d: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t676;

    // 0x14143fb50: or eax, esi
    *(bytes<0>*)<sym> = t677;

    // 0x14143fb55: cmp edi, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x14143fb5d: cmp r9d, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x14143fb7a: add ebx, r13d
    *(bytes<0>*)<sym> = t680;

    // 0x14143fb7f: and edx, r10d
    *(bytes<0>*)<sym> = t681;

    // 0x14143fb82: sub ebx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x14143fb84: sub ebx, edi
    *(bytes<0>*)<sym> = t683;

    // 0x14143fb86: and r10d, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x14143fb9b: mov ebx, r12d
    *(bytes<0>*)<sym> = t685;

    // 0x14143fb9e: or ebx, r15d
    *(bytes<0>*)<sym> = t686;

    // 0x14143fba3: cmp r8d, edx
    *(bytes<0>*)<sym> = t687;

    // 0x14143fba9: add esi, r13d
    *(bytes<0>*)<sym> = t688;

    // 0x14143fbaf: test esi, 0xffffff
    *(bytes<0>*)<sym> = t689;

    // 0x14143fbb9: and r8d, r13d
    *(bytes<0>*)<sym> = t690;

    // 0x14143fbbc: or r8d, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x14143fbc1: cmp r10d, edx
    *(bytes<0>*)<sym> = t692;

    // 0x14143fbcc: mov qword ptr [r13], rdx
    *(uint64_t*)0x7fff001fee40 = v7621;

    // 0x14143fbd4: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t693;
    *(uint8_t*)0x7fff001fee4e = t694;
    *(uint8_t*)0x7fff001fee4d = t695;
    *(uint8_t*)0x7fff001fee4c = t696;
    *(uint8_t*)0x7fff001fee4b = t697;
    *(uint8_t*)0x7fff001fee4a = t698;
    *(uint8_t*)0x7fff001fee49 = t699;
    *(uint64_t*)0x7fff001fee48 = v7634;

    // 0x14143fbdc: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t700;
    *(uint8_t*)0x7fff001fee76 = t701;
    *(uint8_t*)0x7fff001fee75 = t702;
    *(uint8_t*)0x7fff001fee74 = t703;
    *(uint8_t*)0x7fff001fee73 = t704;
    *(uint8_t*)0x7fff001fee72 = t705;
    *(uint8_t*)0x7fff001fee71 = t706;
    *(uint64_t*)0x7fff001fee70 = v7647;

    // 0x14143fbe3: add eax, edi
    *(bytes<0>*)<sym> = t707;

    // 0x14143fbe5: neg eax
    *(bytes<0>*)<sym> = t708;

    // 0x14143fbe9: test eax, 0xffffff
    *(bytes<0>*)<sym> = t709;

    // 0x14143fbf1: and edx, edi
    *(bytes<0>*)<sym> = t710;

    // 0x14143fbf3: or edx, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x14143fbf5: add edx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x14143fbf7: imul edx, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t713;

    // 0x14143fbfe: add r12d, r15d
    *(bytes<0>*)<sym> = t714;

    // 0x14143fc01: add r12d, r8d
    *(bytes<0>*)<sym> = t715;

    // 0x14143fc04: add r12d, edx
    *(bytes<0>*)<sym> = t716;

    // 0x14143fc4b: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t717;
    *(uint8_t*)0x7fff001fef2e = t718;
    *(uint8_t*)0x7fff001fef2d = t719;
    *(uint8_t*)0x7fff001fef2c = t720;
    *(uint8_t*)0x7fff001fef2b = t721;
    *(uint8_t*)0x7fff001fef2a = t722;
    *(uint8_t*)0x7fff001fef29 = t723;
    *(uint64_t*)0x7fff001fef28 = v7821;

    // 0x14143fc98: mov qword ptr [r13 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7914;

    // 0x14143fcb0: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t724;
    *(uint8_t*)0x7fff001fef3e = t725;
    *(uint8_t*)0x7fff001fef3d = t726;
    *(uint8_t*)0x7fff001fef3c = t727;
    *(uint8_t*)0x7fff001fef3b = t728;
    *(uint8_t*)0x7fff001fef3a = t729;
    *(uint8_t*)0x7fff001fef39 = t730;
    *(uint64_t*)0x7fff001fef38 = v7947;

    // 0x14143fcfb: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t731;
    *(uint8_t*)0x7fff001fef66 = t732;
    *(uint8_t*)0x7fff001fef65 = t733;
    *(uint8_t*)0x7fff001fef64 = t734;
    *(uint8_t*)0x7fff001fef63 = t735;
    *(uint8_t*)0x7fff001fef62 = t736;
    *(uint8_t*)0x7fff001fef61 = t737;
    *(uint64_t*)0x7fff001fef60 = v8027;

    // 0x14143fd32: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t738;
    *(uint8_t*)0x7fff001fef96 = t739;
    *(uint8_t*)0x7fff001fef95 = t740;
    *(uint8_t*)0x7fff001fef94 = t741;
    *(uint8_t*)0x7fff001fef93 = t742;
    *(uint8_t*)0x7fff001fef92 = t743;
    *(uint8_t*)0x7fff001fef91 = t744;
    *(uint64_t*)0x7fff001fef90 = v8081;

    // 0x14143fd69: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t745;
    *(uint8_t*)0x7fff001fefb6 = t746;
    *(uint8_t*)0x7fff001fefb5 = t747;
    *(uint8_t*)0x7fff001fefb4 = t748;
    *(uint8_t*)0x7fff001fefb3 = t749;
    *(uint8_t*)0x7fff001fefb2 = t750;
    *(uint8_t*)0x7fff001fefb1 = t751;
    *(uint64_t*)0x7fff001fefb0 = v8138;

    // 0x14143fdec: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8285;

    // 0x1404eca57: push rbp
    *(uint8_t*)0x7fff001fee37 = t752;
    *(uint8_t*)0x7fff001fee36 = t753;
    *(uint8_t*)0x7fff001fee35 = t754;
    *(uint8_t*)0x7fff001fee34 = t755;
    *(uint8_t*)0x7fff001fee33 = t756;
    *(uint8_t*)0x7fff001fee32 = t757;
    *(uint8_t*)0x7fff001fee31 = t758;
    *(uint64_t*)0x7fff001fee30 = v8526;

    // 0x1404eca8c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfc712e47c9c1705b;

    // 0x1404eca9f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfc712e47c9c1705c;

    // 0x1404ecaa8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8599;

    // 0x1404ecab9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8618;

    // 0x1404ecabd: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8553;

    // 0x1404ecae5: cmp r13, r9
    *(bytes<0>*)<sym> = 0xbe2b3607700fbefd;

    // 0x1404ecafb: cmp r13, r9
    *(bytes<0>*)<sym> = 0xbe2b3607700fbefe;

    // 0x1404ecb28: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8705;

    // 0x1404ecb38: cmp r13, r9
    *(bytes<0>*)<sym> = 0x48fe654b9e1425e6;

    // 0x1404ecb3e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8776;

    // 0x1404ecb5f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8837;

    // 0x1404ecb6d: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v8815;

    // 0x1404ecb7a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v8871;

    // 0x1404ecb88: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8891;

    // 0x1404ecb9a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x400;

    // 0x1404ecc5b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8944;

    // 0x1404ecc9e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v8813;

    // 0x1404ecca9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t759;
    *(uint8_t*)0x7fff001fedf6 = t760;
    *(uint8_t*)0x7fff001fedf5 = t761;
    *(uint8_t*)0x7fff001fedf4 = t762;
    *(uint8_t*)0x7fff001fedf3 = t763;
    *(uint8_t*)0x7fff001fedf2 = t764;
    *(uint8_t*)0x7fff001fedf1 = t765;
    *(uint64_t*)0x7fff001fedf0 = v9239;

    // 0x1404eccad: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v9000;

    // 0x1404eccbe: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9275;

    // 0x1404ecd03: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb311fa9834190def;

    // 0x1404ecd11: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9382;

    // 0x1404ecd8a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t766;
    *(uint8_t*)0x7fff001feda6 = t767;
    *(uint8_t*)0x7fff001feda5 = t768;
    *(uint8_t*)0x7fff001feda4 = t769;
    *(uint8_t*)0x7fff001feda3 = t770;
    *(uint8_t*)0x7fff001feda2 = t771;
    *(uint8_t*)0x7fff001feda1 = t772;
    *(uint64_t*)0x7fff001feda0 = v9513;

    // 0x1404ecdcd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t773;
    *(uint8_t*)0x7fff001fedae = t774;
    *(uint8_t*)0x7fff001fedad = t775;
    *(uint8_t*)0x7fff001fedac = t776;
    *(uint8_t*)0x7fff001fedab = t777;
    *(uint8_t*)0x7fff001fedaa = t778;
    *(uint8_t*)0x7fff001feda9 = t779;
    *(uint64_t*)0x7fff001feda8 = v9593;

    // 0x1404ecde4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t780;
    *(uint8_t*)0x7fff001fece6 = t781;
    *(uint8_t*)0x7fff001fece5 = t782;
    *(uint8_t*)0x7fff001fece4 = t783;
    *(uint8_t*)0x7fff001fece3 = t784;
    *(uint8_t*)0x7fff001fece2 = t785;
    *(uint8_t*)0x7fff001fece1 = t786;
    *(uint64_t*)0x7fff001fece0 = v9400;

    // 0x1404ece1d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t787;
    *(uint8_t*)0x7fff001fedb6 = t788;
    *(uint8_t*)0x7fff001fedb5 = t789;
    *(uint8_t*)0x7fff001fedb4 = t790;
    *(uint8_t*)0x7fff001fedb3 = t791;
    *(uint8_t*)0x7fff001fedb2 = t792;
    *(uint8_t*)0x7fff001fedb1 = t793;
    *(uint64_t*)0x7fff001fedb0 = v9684;

    // 0x1404ece2e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9712;

    // 0x1404ece95: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9851;

    // 0x1404ecf3a: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xba;
    *(uint8_t*)0x7fff001fecf6 = 0x2f;
    *(uint8_t*)0x7fff001fecf5 = 0x55;
    *(uint8_t*)0x7fff001fecf4 = 0xb4;
    *(uint8_t*)0x7fff001fecf3 = 0xd0;
    *(uint8_t*)0x7fff001fecf2 = 0xad;
    *(uint8_t*)0x7fff001fecf1 = 0x73;
    *(uint64_t*)0x7fff001fecf0 = v10036;

    // 0x1404ecf80: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x52;
    *(uint8_t*)0x7fff001fecee = 0xd5;
    *(uint8_t*)0x7fff001feced = 0xae;
    *(uint8_t*)0x7fff001fecec = 0x83;
    *(uint8_t*)0x7fff001feceb = 0x5a;
    *(uint8_t*)0x7fff001fecea = 0xbd;
    *(uint8_t*)0x7fff001fece9 = 0xc2;
    *(uint64_t*)0x7fff001fece8 = v10114;

    // 0x1404ecfa1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x2c;
    *(uint8_t*)0x7fff001fecfe = 0xa8;
    *(uint8_t*)0x7fff001fecfd = 0x2d;
    *(uint8_t*)0x7fff001fecfc = 0x61;
    *(uint8_t*)0x7fff001fecfb = 0x9b;
    *(uint8_t*)0x7fff001fecfa = 0x4f;
    *(uint8_t*)0x7fff001fecf9 = 0x92;
    *(uint64_t*)0x7fff001fecf8 = v10154;

    // 0x1404ecfc1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10195;

    // 0x1404ed00c: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9923;

    // 0x1404ed016: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10212;

    // 0x1404ed02f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10345;

    // 0x1404ed03a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10363;

    // 0x1404ed044: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10386;

    // 0x1404ed052: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10409;

    // 0x1404ed067: cmp rcx, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x58;

    // 0x1404ed083: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v10464;

    // 0x1404ed0c2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v10493;

    // 0x1404ed0cc: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v10550;

    // 0x1404ed124: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v10659;

    // 0x1404ed23b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xdc;
    *(uint8_t*)0x7fff001fed2e = 0xdb;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0xf8;
    *(uint8_t*)0x7fff001fed2b = 0xf;
    *(uint8_t*)0x7fff001fed2a = 0xbc;
    *(uint8_t*)0x7fff001fed29 = 0x47;
    *(uint64_t*)0x7fff001fed28 = v10979;

    // 0x1404ed24f: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x3f;
    *(uint8_t*)0x7fff001fed26 = 0x9f;
    *(uint8_t*)0x7fff001fed25 = 0xae;
    *(uint8_t*)0x7fff001fed24 = 0x36;
    *(uint8_t*)0x7fff001fed23 = 0xad;
    *(uint8_t*)0x7fff001fed22 = 0xeb;
    *(uint8_t*)0x7fff001fed21 = 0x12;
    *(uint64_t*)0x7fff001fed20 = v10587;

    // 0x1404ed26d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11043;

    // 0x1404ed278: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11058;

    // 0x1404ed31f: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1404ed331: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed33b: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t794;
    *(uint8_t*)0x7fff001fed1e = t795;
    *(uint8_t*)0x7fff001fed1d = t796;
    *(uint8_t*)0x7fff001fed1c = t797;
    *(uint8_t*)0x7fff001fed1b = t798;
    *(uint8_t*)0x7fff001fed1a = t799;
    *(uint8_t*)0x7fff001fed19 = t800;
    *(uint64_t*)0x7fff001fed18 = v11302;

    // 0x1404ed346: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t801;
    *(uint8_t*)0x7fff001fee0e = t802;
    *(uint8_t*)0x7fff001fee0d = t803;
    *(uint8_t*)0x7fff001fee0c = t804;
    *(uint8_t*)0x7fff001fee0b = t805;
    *(uint8_t*)0x7fff001fee0a = t806;
    *(uint8_t*)0x7fff001fee09 = t807;
    *(uint64_t*)0x7fff001fee08 = v11315;

    // 0x1404ed34e: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t808;
    *(uint8_t*)0x7fff001fed7e = t809;
    *(uint8_t*)0x7fff001fed7d = t810;
    *(uint8_t*)0x7fff001fed7c = t811;
    *(uint8_t*)0x7fff001fed7b = t812;
    *(uint8_t*)0x7fff001fed7a = t813;
    *(uint8_t*)0x7fff001fed79 = t814;
    *(uint64_t*)0x7fff001fed78 = v11328;

    // 0x1404ed35c: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t815;
    *(uint8_t*)0x7fff001fed06 = t816;
    *(uint8_t*)0x7fff001fed05 = t817;
    *(uint8_t*)0x7fff001fed04 = t818;
    *(uint8_t*)0x7fff001fed03 = t819;
    *(uint8_t*)0x7fff001fed02 = t820;
    *(uint8_t*)0x7fff001fed01 = t821;
    *(uint64_t*)0x7fff001fed00 = v11341;

    // 0x1404ed36a: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = t822;
    *(uint8_t*)0x7fff001fecde = t823;
    *(uint8_t*)0x7fff001fecdd = t824;
    *(uint8_t*)0x7fff001fecdc = t825;
    *(uint8_t*)0x7fff001fecdb = t826;
    *(uint8_t*)0x7fff001fecda = t827;
    *(uint8_t*)0x7fff001fecd9 = t828;
    *(uint64_t*)0x7fff001fecd8 = v11354;

    // 0x1404ed378: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t829;
    *(uint8_t*)0x7fff001fede6 = t830;
    *(uint8_t*)0x7fff001fede5 = t831;
    *(uint8_t*)0x7fff001fede4 = t832;
    *(uint8_t*)0x7fff001fede3 = t833;
    *(uint8_t*)0x7fff001fede2 = t834;
    *(uint8_t*)0x7fff001fede1 = t835;
    *(uint64_t*)0x7fff001fede0 = v11367;

    // 0x1404ed383: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t836;
    *(uint8_t*)0x7fff001fecd6 = t837;
    *(uint8_t*)0x7fff001fecd5 = t838;
    *(uint8_t*)0x7fff001fecd4 = t839;
    *(uint8_t*)0x7fff001fecd3 = t840;
    *(uint8_t*)0x7fff001fecd2 = t841;
    *(uint8_t*)0x7fff001fecd1 = t842;
    *(uint64_t*)0x7fff001fecd0 = v11380;

    // 0x1404ed39c: mov qword ptr [r9 + r13], r12
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x60;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x4;
    *(uint64_t*)0x7fff001ff0d8 = v11397;

    // 0x1404ed3a0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xd2424a;

    // 0x1404ed3e3: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed3f2: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed406: mov word ptr [r10 + r9], r15w
    *(uint8_t*)0x600000000459 = 0x1;
    *(uint8_t*)0x600000000458 = 0x1;
    *(uint16_t*)0x600000000458 = 0x101;

    // 0x1404ed410: cmp edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x1aa8f1c;

    // 0x1404ed437: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11610;

    // 0x1404ed45a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x13;
    *(uint8_t*)0x7fff001fedbe = 0xd7;
    *(uint8_t*)0x7fff001fedbd = 0x55;
    *(uint8_t*)0x7fff001fedbc = 0x1e;
    *(uint8_t*)0x7fff001fedbb = 0x38;
    *(uint8_t*)0x7fff001fedba = 0xd2;
    *(uint8_t*)0x7fff001fedb9 = 0x42;
    *(uint64_t*)0x7fff001fedb8 = v11663;

    // 0x1404ed4e2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11785;

    // 0x1404ed531: cmp rsi, rdi
    *(bytes<0>*)<sym> = v11869;

    // 0x1404ed53a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed54c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xbb;
    *(uint8_t*)0x7fff001fedc6 = 0x7b;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0xad;
    *(uint8_t*)0x7fff001fedc3 = 0xc3;
    *(uint8_t*)0x7fff001fedc2 = 0x7b;
    *(uint8_t*)0x7fff001fedc1 = 0xaa;
    *(uint64_t*)0x7fff001fedc0 = v11944;

    // 0x1404ed57b: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12002;

    // 0x1404ed653: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12244;

    // 0x1404ed69d: cmp r9, rcx
    *(bytes<0>*)<sym> = t843;

    // 0x1404ed716: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12351;

    // 0x1404ed71d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xe0;
    *(uint8_t*)0x7fff001fee16 = 0x48;
    *(uint8_t*)0x7fff001fee15 = 0x85;
    *(uint8_t*)0x7fff001fee14 = 0x4b;
    *(uint8_t*)0x7fff001fee13 = 0xae;
    *(uint8_t*)0x7fff001fee12 = 0x35;
    *(uint8_t*)0x7fff001fee11 = 0x7e;
    *(uint64_t*)0x7fff001fee10 = v12491;

    // 0x1404ed7c8: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12718;

    // 0x1404ed7d9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x4c;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xbc;
    *(uint8_t*)0x7fff001fee1c = 0xcd;
    *(uint8_t*)0x7fff001fee1b = 0x3c;
    *(uint8_t*)0x7fff001fee1a = 0xf0;
    *(uint8_t*)0x7fff001fee19 = 0xbd;
    *(uint64_t*)0x7fff001fee18 = v12739;

    // 0x1404ed815: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12707;

    // 0x1404ed81f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12871;

    // 0x1404ed82a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12893;

    // 0x1404ed888: movzx ecx, cl
    *(bytes<0>*)<sym> = t844;
    *(bytes<0>*)<sym> = t845;

    // 0x1404ed88b: and ecx, edx
    *(bytes<0>*)<sym> = t846;

    // 0x1404ed897: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t847;
    *(uint8_t*)0x7fff001fed9e = t848;
    *(uint8_t*)0x7fff001fed9d = t849;
    *(uint8_t*)0x7fff001fed9c = t850;
    *(uint8_t*)0x7fff001fed9b = t851;
    *(uint8_t*)0x7fff001fed9a = t852;
    *(uint8_t*)0x7fff001fed99 = t853;
    *(uint64_t*)0x7fff001fed98 = v13033;

    // 0x1404ed8d6: or edi, esi
    *(bytes<0>*)<sym> = t854;

    // 0x1404ed8d8: cmp rdx, rax
    *(bytes<0>*)<sym> = v13086;

    // 0x1404ed8db: adc r13d, esi
    *(bytes<0>*)<sym> = t855;

    // 0x1404ed8e1: cmp rdx, rcx
    *(bytes<0>*)<sym> = v13086;

    // 0x1404ed8e4: sbb r13d, edi
    *(bytes<0>*)<sym> = t856;

    // 0x1404ed8ee: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t857;
    *(uint8_t*)0x7fff001feda6 = t858;
    *(uint8_t*)0x7fff001feda5 = t859;
    *(uint8_t*)0x7fff001feda4 = t860;
    *(uint8_t*)0x7fff001feda3 = t861;
    *(uint8_t*)0x7fff001feda2 = t862;
    *(uint8_t*)0x7fff001feda1 = t863;
    *(uint64_t*)0x7fff001feda0 = v13167;

    // 0x1404ed8fc: or eax, r14d
    *(bytes<0>*)<sym> = t864;

    // 0x1404ed8ff: lea esi, [r10 + r14]
    *(bytes<0>*)<sym> = t864;

    // 0x1404ed913: and ebx, r15d
    *(bytes<0>*)<sym> = t865;

    // 0x1404ed92c: lea r8d, [rcx + rdx]
    *(bytes<0>*)<sym> = t866;

    // 0x1404ed930: or ecx, edx
    *(bytes<0>*)<sym> = t866;

    // 0x1404ed935: cmp eax, ebx
    *(bytes<0>*)<sym> = t867;

    // 0x1404ed93d: cmp esi, ebx
    *(bytes<0>*)<sym> = t867;

    // 0x1404ed942: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t868;
    *(uint32_t*)0x7fff001fee24 = t869;

    // 0x1404ed945: add r8d, r13d
    *(bytes<0>*)<sym> = t870;

    // 0x1404ed94b: sub r8d, ecx
    *(bytes<0>*)<sym> = t871;

    // 0x1404ed94e: sub r8d, eax
    *(bytes<0>*)<sym> = t872;

    // 0x1404ed95b: and r9d, r15d
    *(bytes<0>*)<sym> = t873;

    // 0x1404ed95e: and eax, r15d
    *(bytes<0>*)<sym> = t874;

    // 0x1404ed975: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1404ed97b: lea eax, [r10 + r12]
    *(bytes<0>*)<sym> = t875;

    // 0x1404ed97f: or r10d, r12d
    *(bytes<0>*)<sym> = t875;

    // 0x1404ed985: cmp edi, r9d
    *(bytes<0>*)<sym> = t876;

    // 0x1404ed98c: mov dword ptr [rbp - 0x80], r13d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t877;

    // 0x1404ed990: add edx, r13d
    *(bytes<0>*)<sym> = t878;

    // 0x1404ed995: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t879;

    // 0x1404ed99e: mov edi, ebx
    *(bytes<0>*)<sym> = t880;

    // 0x1404ed9a0: and edi, r13d
    *(bytes<0>*)<sym> = t881;

    // 0x1404ed9a3: or edi, r11d
    *(bytes<0>*)<sym> = t882;

    // 0x1404ed9a9: cmp r8d, r9d
    *(bytes<0>*)<sym> = t883;

    // 0x1404ed9b0: mov r9d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t869;

    // 0x1404ed9b4: add ecx, r9d
    *(bytes<0>*)<sym> = t884;

    // 0x1404ed9b7: neg ecx
    *(bytes<0>*)<sym> = t885;

    // 0x1404ed9bc: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t886;

    // 0x1404ed9d3: mov esi, r8d
    *(bytes<0>*)<sym> = t887;

    // 0x1404ed9d6: and esi, r9d
    *(bytes<0>*)<sym> = t888;

    // 0x1404ed9d9: or esi, r13d
    *(bytes<0>*)<sym> = t889;

    // 0x1404ed9dc: add eax, edi
    *(bytes<0>*)<sym> = t890;

    // 0x1404ed9e1: and r9d, r15d
    *(bytes<0>*)<sym> = t891;

    // 0x1404ed9e4: sub eax, r10d
    *(bytes<0>*)<sym> = t892;

    // 0x1404ed9e7: sub eax, esi
    *(bytes<0>*)<sym> = t893;

    // 0x1404ed9e9: and r15d, eax
    *(bytes<0>*)<sym> = t894;

    // 0x1404ed9ff: mov ecx, r14d
    *(bytes<0>*)<sym> = t895;

    // 0x1404eda0a: cmp dword ptr [rbp - 0x88], r9d
    *(bytes<0>*)<sym> = t896;

    // 0x1404eda1a: add edi, r12d
    *(bytes<0>*)<sym> = t897;

    // 0x1404eda1d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t898;

    // 0x1404eda2e: cmp r15d, r9d
    *(bytes<0>*)<sym> = t899;

    // 0x1404eda39: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe0;
    *(uint8_t*)0x7fff001fee46 = 0x48;
    *(uint8_t*)0x7fff001fee45 = 0x85;
    *(uint8_t*)0x7fff001fee44 = 0x4b;
    *(uint8_t*)0x7fff001fee43 = 0xae;
    *(uint8_t*)0x7fff001fee42 = 0x35;
    *(uint8_t*)0x7fff001fee41 = 0x7e;
    *(uint64_t*)0x7fff001fee40 = v13743;

    // 0x1404eda41: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13756;

    // 0x1404eda4a: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v13769;

    // 0x1404eda59: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t900;
    *(uint8_t*)0x7fff001feece = t901;
    *(uint8_t*)0x7fff001feecd = t902;
    *(uint8_t*)0x7fff001feecc = t903;
    *(uint8_t*)0x7fff001feecb = t904;
    *(uint8_t*)0x7fff001feeca = t905;
    *(uint8_t*)0x7fff001feec9 = t906;
    *(uint64_t*)0x7fff001feec8 = v13784;

    // 0x1404eda68: add esi, r10d
    *(bytes<0>*)<sym> = t907;

    // 0x1404eda6b: neg esi
    *(bytes<0>*)<sym> = t908;

    // 0x1404eda6d: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t909;

    // 0x1404eda7d: movzx eax, bl
    *(bytes<0>*)<sym> = t910;
    *(bytes<0>*)<sym> = t911;

    // 0x1404edae8: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t912;
    *(uint8_t*)0x7fff001fef2e = t913;
    *(uint8_t*)0x7fff001fef2d = t914;
    *(uint8_t*)0x7fff001fef2c = t915;
    *(uint8_t*)0x7fff001fef2b = t916;
    *(uint8_t*)0x7fff001fef2a = t917;
    *(uint8_t*)0x7fff001fef29 = t918;
    *(uint64_t*)0x7fff001fef28 = v13991;

    // 0x1404edb4c: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x60;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x4;
    *(uint64_t*)0x7fff001fef30 = v14123;

    // 0x1404edb6e: cmp rax, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0xa0;

    // 0x1404edc34: mov qword ptr [rax + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x60;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x4;
    *(uint64_t*)0x7fff001fef40 = v14363;

    // 0x1404edc5b: mov qword ptr [rax + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t919;
    *(uint8_t*)0x7fff001fef96 = t920;
    *(uint8_t*)0x7fff001fef95 = t921;
    *(uint8_t*)0x7fff001fef94 = t922;
    *(uint8_t*)0x7fff001fef93 = t923;
    *(uint8_t*)0x7fff001fef92 = t924;
    *(uint8_t*)0x7fff001fef91 = t925;
    *(uint64_t*)0x7fff001fef90 = v14400;

    // 0x1404edcba: mov qword ptr [rax + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14517;

    // 0x14048248f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x140482494;

    // 0x14048249c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1404824a0;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t926;
    *(uint8_t*)0x7fff001feff6 = t927;
    *(uint8_t*)0x7fff001feff5 = t928;
    *(uint8_t*)0x7fff001feff4 = t929;
    *(uint8_t*)0x7fff001feff3 = t930;
    *(uint8_t*)0x7fff001feff2 = t931;
    *(uint8_t*)0x7fff001feff1 = t932;
    *(uint64_t*)0x7fff001feff0 = v14674;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t933;
    *(uint8_t*)0x7fff001fefee = t934;
    *(uint8_t*)0x7fff001fefed = t935;
    *(uint8_t*)0x7fff001fefec = t936;
    *(uint8_t*)0x7fff001fefeb = t937;
    *(uint8_t*)0x7fff001fefea = t938;
    *(uint8_t*)0x7fff001fefe9 = t939;
    *(uint64_t*)0x7fff001fefe8 = v14682;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t940;
    *(uint8_t*)0x7fff001fefe6 = t941;
    *(uint8_t*)0x7fff001fefe5 = t942;
    *(uint8_t*)0x7fff001fefe4 = t943;
    *(uint8_t*)0x7fff001fefe3 = t944;
    *(uint8_t*)0x7fff001fefe2 = t945;
    *(uint8_t*)0x7fff001fefe1 = t946;
    *(uint64_t*)0x7fff001fefe0 = v14714;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t947;
    *(uint8_t*)0x7fff001fefde = t948;
    *(uint8_t*)0x7fff001fefdd = t949;
    *(uint8_t*)0x7fff001fefdc = t950;
    *(uint8_t*)0x7fff001fefdb = t951;
    *(uint8_t*)0x7fff001fefda = t952;
    *(uint8_t*)0x7fff001fefd9 = t953;
    *(uint64_t*)0x7fff001fefd8 = v14712;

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
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;
```
