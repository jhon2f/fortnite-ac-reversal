# Devirtualized pseudocode — chain driver_14039df3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039df3d` |
| seed | `0x6007065e8a4d7ed5` |
| insns_emulated | `3336` |
| expected_insns | `976` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x11f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 913 |
| raw mem_writes | 5809 |
| stmts after lifting | 2210 |
| constant-only writes before fold | 910 |
| constant-only writes after fold  | 910 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 415 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x11f6
```

## CSE common sub-expressions

```
    t1 = (v3067 >> 0x27)
    t2 = (v3022 * v2057)
    t3 = (v3122 & v2970)
    t4 = (v3177 >> 0x28)
    t5 = (v3198 & v3256)
    t6 = (v3231 >> 0x29)
    t7 = zext<?>(v3287)
    t8 = (v3200 & v3256)
    t9 = (v3311 << 0x29)
   t10 = (v3479 | v3296)
   t11 = (v3515 & v3504)
   t12 = (v3103 >> 0x2a)
   t13 = zext<?>(v3548)
   t14 = (v3549 << 0x2a)
   t15 = (v3557 | v3517)
   t16 = (v3573 ^ v3571)
   t17 = (v3575 * v3571)
   t18 = (v3586 >> 0x3c)
   t19 = (v3595 >> 0x20)
   t20 = (v3597 >> (zext<64>(extract<7:0>(v3588)) & 0x3f))
   t21 = (v3604 ^ v3582)
   t22 = (v3611 * v3571)
   t23 = (v3626 ^ v3624)
   t24 = (v3628 * v3624)
   t25 = (v3639 >> 0x3c)
   t26 = (v3648 >> 0x20)
   t27 = (v3650 >> (zext<64>(extract<7:0>(v3641)) & 0x3f))
   t28 = (v3657 ^ v3635)
   t29 = (v3673 ^ v3671)
   t30 = (v3675 * v3671)
   t31 = (v3686 >> 0x3c)
   t32 = (v3695 >> 0x20)
   t33 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t34 = (v3664 * v3624)
   t35 = (v3704 ^ v3682)
   t36 = (v3715 * v3671)
   t37 = (v3722 ^ v3711)
   t38 = (v3735 ^ v3733)
   t39 = (v3737 * v3733)
   t40 = (v3748 >> 0x3c)
   t41 = (v3757 >> 0x20)
   t42 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t43 = (v3773 ^ v3726)
   t44 = (v3766 ^ v3744)
   t45 = (v3782 * v3733)
   t46 = (v3789 ^ v3711)
   t47 = (v3800 ^ v3793)
   t48 = (v3622 ^ v3711)
   t49 = (v3827 + v3809)
   t50 = (v3802 | v3775)
   t51 = concat(0x0, ((v3849 == 1) ? 0x1 : 0x0))
   t52 = (v3564 ^ v3853)
   t53 = (v3855 * v3853)
   t54 = (v3866 >> 0x3c)
   t55 = (v3875 >> 0x20)
   t56 = (v3877 >> (zext<64>(extract<7:0>(v3868)) & 0x3f))
   t57 = (v3884 ^ v3862)
   t58 = (v3891 * v3853)
   t59 = (v3898 ^ v3711)
   t60 = concat(0x0, ((v3924 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v3970)
   t62 = (v3829 * v3978)
   t63 = concat(extract<63:8>(v3978), 0x0)
   t64 = (v4321 - v4053)
   t65 = (v4347 + v4328)
   t66 = (v4413 * v2970)
   t67 = (v4436 - v4389)
   t68 = zext<?>(v4476)
   t69 = zext<?>(v4479)
   t70 = (v4516 >> 0x1d)
   t71 = concat(0x0, (((~(v4534) & ~(v4538)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4542)
   t73 = zext<?>(v4559)
   t74 = (v4551 << 0x1d)
   t75 = (v4480 | v4567)
   t76 = (v4421 >> 0x3a)
   t77 = concat(0x0, (((~(v4607) & ~(v4611)) == 1) ? 0x1 : 0x0))
   t78 = concat(extract<63:8>(v4560), ((v4620 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, ((((~(v4534) & ~(v4538)) == 1) ? 0x1 : 0x0) & ((v4620 == 1) ? 0x1 : 0x0)))
   t80 = concat(0x0, (((((~(v4534) & ~(v4538)) == 1) ? 0x1 : 0x0) & ((v4620 == 1) ? 0x1 : 0x0)) | (((~(v4607) & ~(v4611)) == 1) ? 0x1 : 0x0)))
   t81 = concat(0x0, ((((((~(v4534) & ~(v4538)) == 1) ? 0x1 : 0x0) & ((v4620 == 1) ? 0x1 : 0x0)) | (((~(v4607) & ~(v4611)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4597)))
   t82 = (v4646 & v4574)
   t83 = zext<?>(v4656)
   t84 = (v4657 << 0x3a)
   t85 = (v4648 | v4659)
   t86 = (v4675 ^ v4673)
   t87 = (v4677 * v4673)
   t88 = (v4688 >> 0x3c)
   t89 = (v4697 >> 0x20)
   t90 = (v4699 >> (zext<64>(extract<7:0>(v4690)) & 0x3f))
   t91 = (v4706 ^ v4684)
   t92 = (v4722 ^ v4720)
   t93 = (v4724 * v4720)
   t94 = (v4735 >> 0x3c)
   t95 = (v4744 >> 0x20)
   t96 = (v4746 >> (zext<64>(extract<7:0>(v4737)) & 0x3f))
   t97 = (v4713 * v4673)
   t98 = (v4753 ^ v4731)
   t99 = (v4764 * v4720)
  t100 = (v4760 ^ v4771)
  t101 = (v4782 ^ v4775)
  t102 = concat(0x0, ((v4796 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4811)
  t104 = (v4823 ^ v4821)
  t105 = (v4825 * v4821)
  t106 = (v4836 >> 0x3c)
  t107 = (v4845 >> 0x20)
  t108 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
  t109 = (v4854 ^ v4832)
  t110 = (v4861 * v4821)
  t111 = (v4868 ^ v4771)
  t112 = (v4879 ^ v4872)
  t113 = concat(0x27b081c82561b8, ((v4886 == 1) ? 0x1 : 0x0))
  t114 = (v4907 ^ v4905)
  t115 = (v4909 * v4905)
  t116 = (v4920 >> 0x3c)
  t117 = (v4929 >> 0x20)
  t118 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
  t119 = (v4938 ^ v4916)
  t120 = (v4945 * v4905)
  t121 = concat(extract<63:8>(v4812), (((v4796 == 1) ? 0x1 : 0x0) & ((v4886 == 1) ? 0x1 : 0x0)))
  t122 = concat(extract<63:8>(v4812), ((((v4796 == 1) ? 0x1 : 0x0) & ((v4886 == 1) ? 0x1 : 0x0)) & 0x1))
  t123 = (v4952 ^ v4771)
  t124 = (v4977 ^ v4970)
  t125 = concat(0x0, ((v4991 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5006)
  t127 = (v4666 ^ v5016)
  t128 = (v5018 * v5016)
  t129 = (v5029 >> 0x3c)
  t130 = (v5038 >> 0x20)
  t131 = (v5040 >> (zext<64>(extract<7:0>(v5031)) & 0x3f))
  t132 = (v5047 ^ v5025)
  t133 = (v5054 * v5016)
  t134 = (v5061 ^ v4771)
  t135 = (v5083 - v4389)
  t136 = (v5085 - v4463)
  t137 = (v5101 + v5093)
  t138 = (v5115 ^ v5111)
  t139 = (v5117 * v5111)
  t140 = (v5128 >> 0x3c)
  t141 = (v5137 >> 0x20)
  t142 = (v5139 >> (zext<64>(extract<7:0>(v5130)) & 0x3f))
  t143 = (v5155 ^ v5153)
  t144 = (v5157 * v5153)
  t145 = (v5168 >> 0x3c)
  t146 = (v5177 >> 0x20)
  t147 = (v5179 >> (zext<64>(extract<7:0>(v5170)) & 0x3f))
  t148 = (v5146 ^ v5124)
  t149 = (v5193 * v5111)
  t150 = (v5186 ^ v5164)
  t151 = (v5204 * v5153)
  t152 = zext<?>(v5216)
  t153 = zext<?>(v5219)
  t154 = (v5103 * v5220)
  t155 = (v5211 ^ v5200)
  t156 = concat(0x0, ((v5264 == 1) ? 0x1 : 0x0))
  t157 = (v5283 ^ v5281)
  t158 = (v5285 * v5281)
  t159 = (v5296 >> 0x3c)
  t160 = (v5305 >> 0x20)
  t161 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
  t162 = (v5314 ^ v5292)
  t163 = (v5321 * v5281)
  t164 = (v5328 ^ v5200)
  t165 = concat(0x0, ((v5347 == 1) ? 0x1 : 0x0))
  t166 = (v5357 ^ v5355)
  t167 = (v5359 * v5355)
  t168 = (v5370 >> 0x3c)
  t169 = (v5379 >> 0x20)
  t170 = (v5381 >> (zext<64>(extract<7:0>(v5372)) & 0x3f))
  t171 = (v5388 ^ v5366)
  t172 = (v5395 * v5355)
  t173 = zext<?>(v5406)
  t174 = concat(extract<63:8>(v5407), (((v5264 == 1) ? 0x1 : 0x0) & ((v5347 == 1) ? 0x1 : 0x0)))
  t175 = concat(extract<63:8>(v5407), ((((v5264 == 1) ? 0x1 : 0x0) & ((v5347 == 1) ? 0x1 : 0x0)) & 0x1))
  t176 = (v5402 ^ v5200)
  t177 = concat(0x0, ((v5445 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5449)
  t179 = (v5461 ^ v5459)
  t180 = (v5463 * v5459)
  t181 = (v5474 >> 0x3c)
  t182 = (v5483 >> 0x20)
  t183 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
  t184 = (v5492 ^ v5470)
  t185 = (v5499 * v5459)
  t186 = (v5506 ^ v5200)
  t187 = (v5510 - v4389)
  t188 = (v5528 - v4463)
  t189 = (v5547 - v5238)
  t190 = (v5563 + v5555)
  t191 = zext<?>(v5574)
  t192 = zext<?>(v5577)
  t193 = (v5565 * v5578)
  t194 = (v4463 + v5238)
  t195 = (v5600 + v4389)
  t196 = (v5613 + v5596)
  t197 = (v5623 - v5615)
  t198 = (v5637 ^ v5633)
  t199 = (v5639 * v5633)
  t200 = (v5650 >> 0x3c)
  t201 = (v5659 >> 0x20)
  t202 = (v5661 >> (zext<64>(extract<7:0>(v5652)) & 0x3f))
  t203 = (v5668 ^ v5646)
  t204 = (v5684 ^ v5682)
  t205 = (v5688 * v5682)
  t206 = (v5699 >> 0x3c)
  t207 = (v5708 >> 0x20)
  t208 = (v5710 >> (zext<64>(extract<7:0>(v5701)) & 0x3f))
  t209 = (v5675 * v5633)
  t210 = (v5717 ^ v5695)
  t211 = (v5728 * v5682)
  t212 = (v5735 ^ v5724)
  t213 = concat(0x0, ((v5791 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v5795)
  t215 = (v5807 ^ v5805)
  t216 = (v5809 * v5805)
  t217 = (v5820 >> 0x3c)
  t218 = (v5829 >> 0x20)
  t219 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
  t220 = (v5838 ^ v5816)
  t221 = (v5845 * v5805)
  t222 = (v5852 ^ v5724)
  t223 = concat(extract<63:8>(v4389), ((v5871 == 1) ? 0x1 : 0x0))
  t224 = (v5881 ^ v5879)
  t225 = (v5883 * v5879)
  t226 = (v5894 >> 0x3c)
  t227 = (v5903 >> 0x20)
  t228 = (v5905 >> (zext<64>(extract<7:0>(v5896)) & 0x3f))
  t229 = (v5912 ^ v5890)
  t230 = (v5919 * v5879)
  t231 = concat(extract<63:8>(v5930), (((v5791 == 1) ? 0x1 : 0x0) & ((v5871 == 1) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v5930), ((((v5791 == 1) ? 0x1 : 0x0) & ((v5871 == 1) ? 0x1 : 0x0)) & 0x1))
  t233 = (v5926 ^ v5724)
  t234 = concat(0x0, ((v5968 == 1) ? 0x1 : 0x0))
  t235 = (v5974 ^ v5972)
  t236 = (v5976 * v5972)
  t237 = (v5987 >> 0x3c)
  t238 = (v5996 >> 0x20)
  t239 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
  t240 = (v6005 ^ v5983)
  t241 = (v6012 * v5972)
  t242 = (v6019 ^ v5724)
  t243 = (v6030 - v6032)
  t244 = (v6034 - v4463)
  t245 = (v6042 - v5238)
  t246 = (v6050 - v5596)
  t247 = (v6058 - v5765)
  t248 = (v6074 + v6066)
  t249 = (v6084 + v3319)
  t250 = (v6086 + v5600)
  t251 = (v6094 + v5596)
  t252 = (v6102 + v5765)
  t253 = (v6120 + v6118)
  t254 = zext<?>(v6131)
  t255 = zext<?>(v6134)
  t256 = (v6076 * v6135)
  t257 = (v6122 + v6142)
  t258 = -(v6199)
  t259 = (v6209 | v6224)
  t260 = (v6201 * v6226)
  t261 = (v6233 + v6199)
  t262 = (v6269 * v6271)
  t263 = (v6277 | v5578)
  t264 = (v6286 | v6299)
  t265 = (v6301 * v6271)
  t266 = (v6314 * v6308)
  t267 = (v6316 + v6273)
  t268 = (v6271 * v6312)
  t269 = (v6308 * v6267)
  t270 = (v6328 + v6336)
  t271 = (v6332 + v6338)
  t272 = (v6346 * v6226)
  t273 = (v6354 + v6320)
  t274 = (v6407 | v6211)
  t275 = (v6414 | v6279)
  t276 = (v6432 | v6421)
  t277 = (v6387 * v6439)
  t278 = (v6397 + v6446)
  t279 = (v6473 * v6421)
  t280 = concat(0x0, (((v5968 == 1) ? 0x1 : 0x0) & ((v5871 == 1) ? 0x1 : 0x0)))
  t281 = concat(0x0, ((((v5968 == 1) ? 0x1 : 0x0) & ((v5871 == 1) ? 0x1 : 0x0)) & 0x1))
  t282 = zext<?>(v6631)
  t283 = zext<?>(v6634)
  t284 = zext<?>(v6637)
  t285 = zext<?>(v6645)
  t286 = concat(extract<63:8>(v6646), (((v5445 == 1) ? 0x1 : 0x0) & ((v5347 == 1) ? 0x1 : 0x0)))
  t287 = concat(extract<63:8>(v6646), ((((v5445 == 1) ? 0x1 : 0x0) & ((v5347 == 1) ? 0x1 : 0x0)) & 0x1))
  t288 = zext<?>(v6663)
  t289 = zext<?>(v6668)
  t290 = zext<?>(v6676)
  t291 = zext<?>(v6684)
  t292 = zext<?>(v6692)
  t293 = concat(extract<63:8>(v6693), (((v4991 == 1) ? 0x1 : 0x0) & ((v4886 == 1) ? 0x1 : 0x0)))
  t294 = concat(extract<63:8>(v6693), ((((v4991 == 1) ? 0x1 : 0x0) & ((v4886 == 1) ? 0x1 : 0x0)) & 0x1))
  t295 = zext<?>(v6710)
  t296 = zext<?>(v6713)
  t297 = zext<?>(v6716)
  t298 = zext<?>(v6724)
  t299 = zext<?>(v6732)
  t300 = (v6733 * v6539)
  t301 = extract<127:64>((zext<?>(v6733) * 0x78a1da5c8583b6fa))
  t302 = (v6744 + v6508)
  t303 = ((v6749 + v6765) + zext<?>(v6759))
  t304 = (v6792 + v6757)
  t305 = ((v6813 + v6767) + zext<?>(v6796))
  t306 = (v6823 * v6421)
  t307 = (v6829 + v6825)
  t308 = (v6831 * v3410)
  t309 = (v6847 * v6855)
  t310 = (v6943 + v3423)
  t311 = (v6947 * v6439)
  t312 = (v6955 + v6937)
  t313 = (v6967 - v6911)
  t314 = (v6977 + v6969)
  t315 = (v6979 * v6439)
  t316 = (v6987 + v6920)
  t317 = (v7019 | v7026)
  t318 = (v7028 | v6279)
  t319 = (v7042 * v7035)
  t320 = (v7048 + v7044)
  t321 = (v7050 * v3449)
  t322 = (v7062 | v4791)
  t323 = -(v7071)
  t324 = (v7064 | v4881)
  t325 = concat(0x7fff001fee, ((v7088 == 0) ? 0x1 : 0x0))
  t326 = concat(0x0, ((v7088 == 0) ? 0x1 : 0x0))
  t327 = zext<?>(v7250)
  t328 = zext<?>(v7255)
  t329 = zext<?>(v7265)
  t330 = (v7266 * v7075)
  t331 = (v7279 - v7273)
  t332 = (v7287 * v6855)
  t333 = (v7295 + v7273)
  t334 = (v7299 + v7071)
  t335 = (v7326 + v3809)
  t336 = (v7328 * v7336)
  t337 = (v7342 - v7338)
  t338 = (v7352 + v7338)
  t339 = (v7364 - v7356)
  t340 = (v7374 + v7366)
  t341 = (v7376 * v7384)
  t342 = (v6023 - v7356)
  t343 = (v7390 - v7386)
  t344 = (v7406 + v7398)
  t345 = (v7356 + v3319)
  t346 = (v7408 * v7026)
  t347 = (v7416 + v7386)
  t348 = (v7436 + v7428)
  t349 = (v7438 + v7424)
  t350 = (v7465 * v7336)
  t351 = (v7471 * v7336)
  t352 = (v7473 + v7477)
  t353 = (v7493 + v7485)
  t354 = (v7485 - v7503)
  t355 = (v7515 + v7507)
  t356 = (v7517 * v7384)
  t357 = (v7507 - v7525)
  t358 = (v7477 + v7529)
  t359 = (v7537 * v7263)
  t360 = (v7529 - v7545)
  t361 = (v7557 + v7549)
  t362 = (v7549 - v7567)
  t363 = (v7571 * v7026)
  t364 = (v7467 + v2865)
  t365 = (v7591 + v7503)
  t366 = (v7599 + v7525)
  t367 = (v7607 + v7545)
  t368 = (v7615 + v7567)
  t369 = (v7623 + v7579)
  t370 = (v7639 + v7631)
  t371 = (v7641 + v6148)
  t372 = zext<?>(v7713)
  t373 = extract<63:56>(v2048)
  t374 = extract<55:48>(v2048)
  t375 = extract<47:40>(v2048)
  t376 = extract<39:32>(v2048)
  t377 = extract<31:24>(v2048)
  t378 = extract<23:16>(v2048)
  t379 = extract<15:8>(v2048)
  t380 = extract<63:56>(v2050)
  t381 = extract<55:48>(v2050)
  t382 = extract<47:40>(v2050)
  t383 = extract<39:32>(v2050)
  t384 = extract<31:24>(v2050)
  t385 = extract<23:16>(v2050)
  t386 = extract<15:8>(v2050)
  t387 = extract<63:56>(v2054)
  t388 = extract<55:48>(v2054)
  t389 = extract<47:40>(v2054)
  t390 = extract<39:32>(v2054)
  t391 = extract<31:24>(v2054)
  t392 = extract<23:16>(v2054)
  t393 = extract<15:8>(v2054)
  t394 = extract<63:56>(v2058)
  t395 = extract<55:48>(v2058)
  t396 = extract<47:40>(v2058)
  t397 = extract<39:32>(v2058)
  t398 = extract<31:24>(v2058)
  t399 = extract<23:16>(v2058)
  t400 = extract<15:8>(v2058)
  t401 = extract<63:56>(v2056)
  t402 = extract<55:48>(v2056)
  t403 = extract<47:40>(v2056)
  t404 = extract<39:32>(v2056)
  t405 = extract<31:24>(v2056)
  t406 = extract<23:16>(v2056)
  t407 = extract<15:8>(v2056)
  t408 = extract<63:56>(v2051)
  t409 = extract<55:48>(v2051)
  t410 = extract<47:40>(v2051)
  t411 = extract<39:32>(v2051)
  t412 = extract<31:24>(v2051)
  t413 = extract<23:16>(v2051)
  t414 = extract<15:8>(v2051)
  t415 = extract<63:56>(v2053)
  t416 = extract<55:48>(v2053)
  t417 = extract<47:40>(v2053)
  t418 = extract<39:32>(v2053)
  t419 = extract<31:24>(v2053)
  t420 = extract<23:16>(v2053)
  t421 = extract<15:8>(v2053)
  t422 = extract<63:56>(v2055)
  t423 = extract<55:48>(v2055)
  t424 = extract<47:40>(v2055)
  t425 = extract<39:32>(v2055)
  t426 = extract<31:24>(v2055)
  t427 = extract<23:16>(v2055)
  t428 = extract<15:8>(v2055)
  t429 = extract<63:56>(v2057)
  t430 = extract<55:48>(v2057)
  t431 = extract<47:40>(v2057)
  t432 = extract<39:32>(v2057)
  t433 = extract<31:24>(v2057)
  t434 = extract<23:16>(v2057)
  t435 = extract<15:8>(v2057)
  t436 = extract<63:56>(v2403)
  t437 = extract<55:48>(v2403)
  t438 = extract<47:40>(v2403)
  t439 = extract<39:32>(v2403)
  t440 = extract<31:24>(v2403)
  t441 = extract<23:16>(v2403)
  t442 = extract<15:8>(v2403)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2049)
  t451 = extract<55:48>(v2049)
  t452 = extract<47:40>(v2049)
  t453 = extract<39:32>(v2049)
  t454 = extract<31:24>(v2049)
  t455 = extract<23:16>(v2049)
  t456 = extract<15:8>(v2049)
  t457 = (extract<31:0>(v3272) + zext<?>(v3281))
  t458 = extract<63:56>(v3332)
  t459 = extract<55:48>(v3332)
  t460 = extract<47:40>(v3332)
  t461 = extract<39:32>(v3332)
  t462 = extract<31:24>(v3332)
  t463 = extract<23:16>(v3332)
  t464 = extract<15:8>(v3332)
  t465 = extract<63:56>(v3345)
  t466 = extract<55:48>(v3345)
  t467 = extract<47:40>(v3345)
  t468 = extract<39:32>(v3345)
  t469 = extract<31:24>(v3345)
  t470 = extract<23:16>(v3345)
  t471 = extract<15:8>(v3345)
  t472 = extract<63:56>(v3371)
  t473 = extract<55:48>(v3371)
  t474 = extract<47:40>(v3371)
  t475 = extract<39:32>(v3371)
  t476 = extract<31:24>(v3371)
  t477 = extract<23:16>(v3371)
  t478 = extract<15:8>(v3371)
  t479 = extract<63:56>(v3410)
  t480 = extract<55:48>(v3410)
  t481 = extract<47:40>(v3410)
  t482 = extract<39:32>(v3410)
  t483 = extract<31:24>(v3410)
  t484 = extract<23:16>(v3410)
  t485 = extract<15:8>(v3410)
  t486 = extract<63:56>(v3423)
  t487 = extract<55:48>(v3423)
  t488 = extract<47:40>(v3423)
  t489 = extract<39:32>(v3423)
  t490 = extract<31:24>(v3423)
  t491 = extract<23:16>(v3423)
  t492 = extract<15:8>(v3423)
  t493 = extract<63:56>(v3436)
  t494 = extract<55:48>(v3436)
  t495 = extract<47:40>(v3436)
  t496 = extract<39:32>(v3436)
  t497 = extract<31:24>(v3436)
  t498 = extract<23:16>(v3436)
  t499 = extract<15:8>(v3436)
  t500 = extract<63:56>(v3449)
  t501 = extract<55:48>(v3449)
  t502 = extract<47:40>(v3449)
  t503 = extract<39:32>(v3449)
  t504 = extract<31:24>(v3449)
  t505 = extract<23:16>(v3449)
  t506 = extract<15:8>(v3449)
  t507 = extract<63:56>(v3462)
  t508 = extract<55:48>(v3462)
  t509 = extract<47:40>(v3462)
  t510 = extract<39:32>(v3462)
  t511 = extract<31:24>(v3462)
  t512 = extract<23:16>(v3462)
  t513 = extract<15:8>(v3462)
  t514 = extract<63:56>(v3486)
  t515 = extract<55:48>(v3486)
  t516 = extract<47:40>(v3486)
  t517 = extract<39:32>(v3486)
  t518 = extract<31:24>(v3486)
  t519 = extract<23:16>(v3486)
  t520 = extract<15:8>(v3486)
  t521 = (extract<31:0>(v3533) + zext<?>(v3542))
  t522 = extract<63:56>(v3809)
  t523 = extract<55:48>(v3809)
  t524 = extract<47:40>(v3809)
  t525 = extract<39:32>(v3809)
  t526 = extract<31:24>(v3809)
  t527 = extract<23:16>(v3809)
  t528 = extract<15:8>(v3809)
  t529 = (v3902 - v3909)
  t530 = (extract<31:0>(v3928) & extract<31:0>(v3851))
  t531 = extract<63:56>(v3971)
  t532 = extract<55:48>(v3971)
  t533 = extract<47:40>(v3971)
  t534 = extract<39:32>(v3971)
  t535 = extract<31:24>(v3970)
  t536 = extract<23:16>(v3970)
  t537 = extract<15:8>(v3970)
  t538 = extract<31:0>(v4421)
  t539 = (v4476 & 0x1fffffff)
  t540 = -(v4479)
  t541 = (extract<31:0>(v4518) + extract<31:0>(v4540))
  t542 = (0x1fffffff & v4542)
  t543 = -(v4559)
  t544 = (v4542 & 0x1fffffff)
  t545 = ((((((~(v4534) & ~(v4538)) == 1) ? 0x1 : 0x0) & ((v4620 == 1) ? 0x1 : 0x0)) | (((~(v4607) & ~(v4611)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4597))
  t546 = zext<?>(v4655)
  t547 = extract<63:56>(v4791)
  t548 = extract<55:48>(v4791)
  t549 = extract<47:40>(v4791)
  t550 = extract<39:32>(v4791)
  t551 = extract<31:24>(v4791)
  t552 = extract<23:16>(v4791)
  t553 = extract<15:8>(v4791)
  t554 = extract<31:0>(v4809)
  t555 = ((v4796 == 1) ? 0x1 : 0x0)
  t556 = extract<63:56>(v4881)
  t557 = extract<55:48>(v4881)
  t558 = extract<47:40>(v4881)
  t559 = extract<39:32>(v4881)
  t560 = extract<31:24>(v4881)
  t561 = extract<23:16>(v4881)
  t562 = extract<15:8>(v4881)
  t563 = ((v4886 == 1) ? 0x1 : 0x0)
  t564 = extract<63:56>(v4986)
  t565 = extract<55:48>(v4986)
  t566 = extract<47:40>(v4986)
  t567 = extract<39:32>(v4986)
  t568 = extract<31:24>(v4986)
  t569 = extract<23:16>(v4986)
  t570 = extract<15:8>(v4986)
  t571 = extract<31:0>(v5004)
  t572 = ((v4991 == 1) ? 0x1 : 0x0)
  t573 = extract<63:56>(v5065)
  t574 = extract<55:48>(v5065)
  t575 = extract<47:40>(v5065)
  t576 = extract<39:32>(v5065)
  t577 = extract<31:24>(v5065)
  t578 = extract<23:16>(v5065)
  t579 = extract<15:8>(v5065)
  t580 = ((((v4796 == 1) ? 0x1 : 0x0) & ((v4886 == 1) ? 0x1 : 0x0)) & 0x1)
  t581 = zext<?>(v5215)
  t582 = (v5216 & v5006)
  t583 = extract<63:56>(v5220)
  t584 = extract<55:48>(v5220)
  t585 = extract<47:40>(v5220)
  t586 = extract<39:32>(v5220)
  t587 = extract<31:24>(v5219)
  t588 = extract<23:16>(v5219)
  t589 = extract<15:8>(v5219)
  t590 = (v5242 - v5249)
  t591 = (v5332 - v5339)
  t592 = ((v5347 == 1) ? 0x1 : 0x0)
  t593 = extract<31:0>(v5268)
  t594 = (v5423 - v5430)
  t595 = extract<31:0>(v5447)
  t596 = ((v5445 == 1) ? 0x1 : 0x0)
  t597 = extract<63:56>(v4389)
  t598 = extract<55:48>(v4389)
  t599 = extract<47:40>(v4389)
  t600 = extract<39:32>(v4389)
  t601 = extract<31:24>(v4389)
  t602 = extract<23:16>(v4389)
  t603 = extract<15:8>(v4389)
  t604 = extract<63:56>(v4463)
  t605 = extract<55:48>(v4463)
  t606 = extract<47:40>(v4463)
  t607 = extract<39:32>(v4463)
  t608 = extract<31:24>(v4463)
  t609 = extract<23:16>(v4463)
  t610 = extract<15:8>(v4463)
  t611 = ((((v5264 == 1) ? 0x1 : 0x0) & ((v5347 == 1) ? 0x1 : 0x0)) & 0x1)
  t612 = zext<?>(v5573)
  t613 = (v5574 & v5449)
  t614 = extract<63:56>(v5578)
  t615 = extract<55:48>(v5578)
  t616 = extract<47:40>(v5578)
  t617 = extract<39:32>(v5578)
  t618 = extract<31:24>(v5577)
  t619 = extract<23:16>(v5577)
  t620 = extract<15:8>(v5577)
  t621 = extract<63:56>(v5600)
  t622 = extract<55:48>(v5600)
  t623 = extract<47:40>(v5600)
  t624 = extract<39:32>(v5600)
  t625 = extract<31:24>(v5600)
  t626 = extract<23:16>(v5600)
  t627 = extract<15:8>(v5600)
  t628 = (v5769 - v5776)
  t629 = extract<31:0>(v5793)
  t630 = ((v5791 == 1) ? 0x1 : 0x0)
  t631 = (v5856 - v5863)
  t632 = ((v5871 == 1) ? 0x1 : 0x0)
  t633 = (v5946 - v5953)
  t634 = ((((v5791 == 1) ? 0x1 : 0x0) & ((v5871 == 1) ? 0x1 : 0x0)) & 0x1)
  t635 = zext<?>(v6130)
  t636 = (v6131 & extract<31:0>(v5970))
  t637 = extract<63:56>(v6148)
  t638 = extract<55:48>(v6148)
  t639 = extract<47:40>(v6148)
  t640 = extract<39:32>(v6148)
  t641 = extract<31:24>(v6148)
  t642 = extract<23:16>(v6148)
  t643 = extract<15:8>(v6148)
  t644 = extract<63:56>(v6146)
  t645 = extract<55:48>(v6146)
  t646 = extract<47:40>(v6146)
  t647 = extract<39:32>(v6146)
  t648 = extract<31:24>(v6134)
  t649 = extract<23:16>(v6134)
  t650 = extract<15:8>(v6134)
  t651 = extract<63:56>(v6226)
  t652 = extract<55:48>(v6226)
  t653 = extract<47:40>(v6226)
  t654 = extract<39:32>(v6226)
  t655 = extract<31:24>(v6226)
  t656 = extract<23:16>(v6226)
  t657 = extract<15:8>(v6226)
  t658 = extract<63:56>(v6248)
  t659 = extract<55:48>(v6248)
  t660 = extract<47:40>(v6248)
  t661 = extract<39:32>(v6248)
  t662 = extract<31:24>(v6248)
  t663 = extract<23:16>(v6248)
  t664 = extract<15:8>(v6248)
  t665 = extract<63:56>(v6279)
  t666 = extract<55:48>(v6279)
  t667 = extract<47:40>(v6279)
  t668 = extract<39:32>(v6279)
  t669 = extract<31:24>(v6279)
  t670 = extract<23:16>(v6279)
  t671 = extract<15:8>(v6279)
  t672 = extract<63:56>(v6450)
  t673 = extract<55:48>(v6450)
  t674 = extract<47:40>(v6450)
  t675 = extract<39:32>(v6450)
  t676 = extract<31:24>(v6450)
  t677 = extract<23:16>(v6450)
  t678 = extract<15:8>(v6450)
  t679 = extract<63:56>(v6485)
  t680 = extract<55:48>(v6485)
  t681 = extract<47:40>(v6485)
  t682 = extract<39:32>(v6485)
  t683 = extract<31:24>(v6485)
  t684 = extract<23:16>(v6485)
  t685 = extract<15:8>(v6485)
  t686 = ((((v5968 == 1) ? 0x1 : 0x0) & ((v5871 == 1) ? 0x1 : 0x0)) & 0x1)
  t687 = zext<?>(v6630)
  t688 = (v6634 & v6631)
  t689 = ((((v5445 == 1) ? 0x1 : 0x0) & ((v5347 == 1) ? 0x1 : 0x0)) & 0x1)
  t690 = zext<?>(v6662)
  t691 = (extract<31:0>(v6666) & v6663)
  t692 = (v6668 | 0x1)
  t693 = (v6676 | v6637)
  t694 = ((((v4991 == 1) ? 0x1 : 0x0) & ((v4886 == 1) ? 0x1 : 0x0)) & 0x1)
  t695 = zext<?>(v6709)
  t696 = (v6713 & v6710)
  t697 = (v6684 | v3970)
  t698 = (v6724 | v6716)
  t699 = extract<63:56>(v6779)
  t700 = extract<55:48>(v6779)
  t701 = extract<47:40>(v6779)
  t702 = extract<39:32>(v6779)
  t703 = extract<31:24>(v6779)
  t704 = extract<23:16>(v6779)
  t705 = extract<15:8>(v6779)
  t706 = extract<63:56>(v6794)
  t707 = extract<55:48>(v6794)
  t708 = extract<47:40>(v6794)
  t709 = extract<39:32>(v6794)
  t710 = extract<31:24>(v6794)
  t711 = extract<23:16>(v6794)
  t712 = extract<15:8>(v6794)
  t713 = extract<63:56>(v6861)
  t714 = extract<55:48>(v6861)
  t715 = extract<47:40>(v6861)
  t716 = extract<39:32>(v6861)
  t717 = extract<31:24>(v6861)
  t718 = extract<23:16>(v6861)
  t719 = extract<15:8>(v6861)
  t720 = extract<63:56>(v7092)
  t721 = extract<55:48>(v7092)
  t722 = extract<47:40>(v7092)
  t723 = extract<39:32>(v7092)
  t724 = extract<31:24>(v7092)
  t725 = extract<23:16>(v7092)
  t726 = extract<15:8>(v7092)
  t727 = extract<63:56>(v7105)
  t728 = extract<55:48>(v7105)
  t729 = extract<47:40>(v7105)
  t730 = extract<39:32>(v7105)
  t731 = extract<31:24>(v7105)
  t732 = extract<23:16>(v7105)
  t733 = extract<15:8>(v7105)
  t734 = extract<63:56>(v6358)
  t735 = extract<55:48>(v6358)
  t736 = extract<47:40>(v6358)
  t737 = extract<39:32>(v6358)
  t738 = extract<31:24>(v6358)
  t739 = extract<23:16>(v6358)
  t740 = extract<15:8>(v6358)
  t741 = extract<63:56>(v7129)
  t742 = extract<55:48>(v7129)
  t743 = extract<47:40>(v7129)
  t744 = extract<39:32>(v7129)
  t745 = extract<31:24>(v7129)
  t746 = extract<23:16>(v7129)
  t747 = extract<15:8>(v7129)
  t748 = extract<63:56>(v7142)
  t749 = extract<55:48>(v7142)
  t750 = extract<47:40>(v7142)
  t751 = extract<39:32>(v7142)
  t752 = extract<31:24>(v7142)
  t753 = extract<23:16>(v7142)
  t754 = extract<15:8>(v7142)
  t755 = extract<63:56>(v7155)
  t756 = extract<55:48>(v7155)
  t757 = extract<47:40>(v7155)
  t758 = extract<39:32>(v7155)
  t759 = extract<31:24>(v7155)
  t760 = extract<23:16>(v7155)
  t761 = extract<15:8>(v7155)
  t762 = extract<63:56>(v6815)
  t763 = extract<55:48>(v6815)
  t764 = extract<47:40>(v6815)
  t765 = extract<39:32>(v6815)
  t766 = extract<31:24>(v6815)
  t767 = extract<23:16>(v6815)
  t768 = extract<15:8>(v6815)
  t769 = extract<63:56>(v6839)
  t770 = extract<55:48>(v6839)
  t771 = extract<47:40>(v6839)
  t772 = extract<39:32>(v6839)
  t773 = extract<31:24>(v6839)
  t774 = extract<23:16>(v6839)
  t775 = extract<15:8>(v6839)
  t776 = extract<63:56>(v7190)
  t777 = extract<55:48>(v7190)
  t778 = extract<47:40>(v7190)
  t779 = extract<39:32>(v7190)
  t780 = extract<31:24>(v7190)
  t781 = extract<23:16>(v7190)
  t782 = extract<15:8>(v7190)
  t783 = extract<63:56>(v6959)
  t784 = extract<55:48>(v6959)
  t785 = extract<47:40>(v6959)
  t786 = extract<39:32>(v6959)
  t787 = extract<31:24>(v6959)
  t788 = extract<23:16>(v6959)
  t789 = extract<15:8>(v6959)
  t790 = extract<63:56>(v6991)
  t791 = extract<55:48>(v6991)
  t792 = extract<47:40>(v6991)
  t793 = extract<39:32>(v6991)
  t794 = extract<31:24>(v6991)
  t795 = extract<23:16>(v6991)
  t796 = extract<15:8>(v6991)
  t797 = extract<63:56>(v7058)
  t798 = extract<55:48>(v7058)
  t799 = extract<47:40>(v7058)
  t800 = extract<39:32>(v7058)
  t801 = extract<31:24>(v7058)
  t802 = extract<23:16>(v7058)
  t803 = extract<15:8>(v7058)
  t804 = ((v7088 == 0) ? 0x1 : 0x0)
  t805 = zext<?>(v7249)
  t806 = (v7250 & 0x1)
  t807 = (v7255 | v5577)
  t808 = extract<63:56>(v7307)
  t809 = extract<55:48>(v7307)
  t810 = extract<47:40>(v7307)
  t811 = extract<39:32>(v7307)
  t812 = extract<31:24>(v7307)
  t813 = extract<23:16>(v7307)
  t814 = extract<15:8>(v7307)
  t815 = extract<63:56>(v7446)
  t816 = extract<55:48>(v7446)
  t817 = extract<47:40>(v7446)
  t818 = extract<39:32>(v7446)
  t819 = extract<31:24>(v7446)
  t820 = extract<23:16>(v7446)
  t821 = extract<15:8>(v7446)
  t822 = concat(v7169, v7170, v7171, v7172, v7173, v7174, v7175, v7176, v7158, v7159, v7160, v7161, v7162, v7163, v7164, v7165)
  t823 = extract<7:0>(v7718)
  t824 = (0x2 * extract<7:0>(v7718))
  t825 = (0x3 * extract<7:0>(v7718))
  t826 = (0x4 * extract<7:0>(v7718))
  t827 = (0x5 * extract<7:0>(v7718))
  t828 = (0x6 * extract<7:0>(v7718))
  t829 = (0x7 * extract<7:0>(v7718))
  t830 = (0x8 * extract<7:0>(v7718))
  t831 = (0x9 * extract<7:0>(v7718))
  t832 = (0xa * extract<7:0>(v7718))
  t833 = (0xb * extract<7:0>(v7718))
  t834 = (0xc * extract<7:0>(v7718))
  t835 = (0xd * extract<7:0>(v7718))
  t836 = (0xe * extract<7:0>(v7718))
  t837 = (0xf * extract<7:0>(v7718))
  t838 = (0x10 * extract<7:0>(v7718))
  t839 = (0x11 * extract<7:0>(v7718))
  t840 = (0x12 * extract<7:0>(v7718))
  t841 = (0x13 * extract<7:0>(v7718))
  t842 = (0x14 * extract<7:0>(v7718))
  t843 = (0x15 * extract<7:0>(v7718))
  t844 = (0x16 * extract<7:0>(v7718))
  t845 = (0x17 * extract<7:0>(v7718))
  t846 = (0x18 * extract<7:0>(v7718))
  t847 = (0x19 * extract<7:0>(v7718))
  t848 = (0x1a * extract<7:0>(v7718))
  t849 = (0x1b * extract<7:0>(v7718))
  t850 = (0x1c * extract<7:0>(v7718))
  t851 = (0x1d * extract<7:0>(v7718))
  t852 = (0x1e * extract<7:0>(v7718))
  t853 = (0x1f * extract<7:0>(v7718))
  t854 = (0x20 * extract<7:0>(v7718))
  t855 = (0x21 * extract<7:0>(v7718))
  t856 = (0x22 * extract<7:0>(v7718))
  t857 = (0x23 * extract<7:0>(v7718))
  t858 = (0x24 * extract<7:0>(v7718))
  t859 = (0x25 * extract<7:0>(v7718))
  t860 = (0x26 * extract<7:0>(v7718))
  t861 = (0x27 * extract<7:0>(v7718))
  t862 = (0x28 * extract<7:0>(v7718))
  t863 = (0x29 * extract<7:0>(v7718))
  t864 = (0x2a * extract<7:0>(v7718))
  t865 = (0x2b * extract<7:0>(v7718))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14243d98c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14297750e: mov rbp, rsp
    rbp = v2770;

    // 0x142977518: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142977520: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142977566: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142977592: imul rdi, rsi
    rdi = v2897;

    // 0x1429775a9: mov r11, rsi
    r11 = v2926;

    // 0x1429775ac: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1429775bb: mov rsi, r10
    rsi = v2932;

    // 0x1429775d4: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x1429775dc: imul rdx, r11
    rdx = v2962;

    // 0x142977627: mov r10, rdx
    r10 = v3057;

    // 0x14297762a: mov rax, r13
    rax = v2970;

    // 0x14297762d: shr rax, 0x27
    rax = t1;

    // 0x142977635: mov r8, r9
    r8 = v2930;

    // 0x142977638: mov r15, r9
    r15 = v2930;

    // 0x142977643: add r8, rax
    r8 = v3076;

    // 0x142977646: imul rdi, qword ptr [r12 + 0x120]
    rdi = t2;

    // 0x14297764f: imul r10, r11
    r10 = v3065;

    // 0x142977664: mov rdx, r9
    rdx = v2930;

    // 0x14297766a: and rax, r13
    rax = t3;

    // 0x142977670: mov r9, r8
    r9 = v3095;

    // 0x14297767b: add r8, rax
    r8 = v3140;

    // 0x142977681: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142977686: mov r11, r8
    r11 = v3161;

    // 0x14297768c: add r11, r11
    r11 = v3181;

    // 0x14297768f: lea rax, [r8 + rdx]
    rax = v3177;

    // 0x142977693: mov r10, rax
    r10 = v3196;

    // 0x142977696: sub rax, r11
    rax = v3196;

    // 0x14297769d: mov rbx, r8
    rbx = v3161;

    // 0x1429776a7: mov r9, rdx
    r9 = v3177;

    // 0x1429776aa: shr rdx, 0x28
    rdx = t4;

    // 0x1429776ae: mov r11, r8
    r11 = v3161;

    // 0x1429776c5: and r10, rdx
    r10 = t5;

    // 0x1429776c8: shr r9, 0x29
    r9 = t6;

    // 0x1429776cf: adc ebx, r9d
    rbx = t7;

    // 0x1429776d2: and rax, rdx
    rax = t8;

    // 0x1429776d8: sbb ebx, r8d
    rbx = t7;

    // 0x1429776db: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1429776e6: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1429776ef: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142977704: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14297772e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14297773d: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14297774c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14297775b: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14297776a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142977787: shl rbx, 0x29
    rbx = t9;

    // 0x14297778b: or rbx, rax
    rbx = t10;

    // 0x14297779c: mov rcx, r11
    rcx = v3477;

    // 0x1429777a2: lea rdx, [rdi + r11]
    rdx = v3103;

    // 0x1429777a6: and rdx, rax
    rdx = t11;

    // 0x1429777a9: mov rax, r11
    rax = v3477;

    // 0x1429777b0: shr rdi, 0x2a
    rdi = t12;

    // 0x1429777b7: adc edi, eax
    rdi = t13;

    // 0x1429777b9: shl rdi, 0x2a
    rdi = t14;

    // 0x1429777bd: or rdi, rdx
    rdi = t15;

    // 0x1429777ca: mov rdx, rdi
    rdx = v3564;

    // 0x1429777cd: xor rdx, rax
    rdx = t16;

    // 0x1429777d0: imul rdx, rax
    rdx = t17;

    // 0x1429777d4: mov rcx, rdx
    rcx = v3582;

    // 0x1429777d7: shr rcx, 0x3c
    rcx = t18;

    // 0x1429777db: mov r8, rdx
    r8 = v3582;

    // 0x1429777de: shr r8, 0x20
    r8 = t19;

    // 0x1429777e2: shr r8, cl
    r8 = t20;

    // 0x1429777e5: xor r8, rdx
    r8 = t21;

    // 0x1429777e8: imul r8, rax
    r8 = t22;

    // 0x1429777ec: mov rbx, r8
    rbx = v3618;

    // 0x1429777f9: mov r8, rdi
    r8 = v3564;

    // 0x1429777fc: xor r8, rax
    r8 = t23;

    // 0x1429777ff: imul r8, rax
    r8 = t24;

    // 0x142977803: mov rcx, r8
    rcx = v3635;

    // 0x142977806: shr rcx, 0x3c
    rcx = t25;

    // 0x14297780a: mov rdx, r8
    rdx = v3635;

    // 0x14297780d: shr rdx, 0x20
    rdx = t26;

    // 0x142977811: shr rdx, cl
    rdx = t27;

    // 0x142977814: xor rdx, r8
    rdx = t28;

    // 0x142977821: mov r10, rdi
    r10 = v3564;

    // 0x142977824: xor r10, r9
    r10 = t29;

    // 0x142977827: imul r10, r9
    r10 = t30;

    // 0x14297782b: mov rcx, r10
    rcx = v3682;

    // 0x14297782e: shr rcx, 0x3c
    rcx = t31;

    // 0x142977832: mov r8, r10
    r8 = v3682;

    // 0x142977835: shr r8, 0x20
    r8 = t32;

    // 0x142977839: shr r8, cl
    r8 = t33;

    // 0x14297783c: imul rdx, rax
    rdx = t34;

    // 0x142977840: xor r8, r10
    r8 = t35;

    // 0x142977843: imul r8, r9
    r8 = t36;

    // 0x142977847: xor r8, rdx
    r8 = t37;

    // 0x142977854: mov r9, rdi
    r9 = v3564;

    // 0x142977857: xor r9, rax
    r9 = t38;

    // 0x14297785a: imul r9, rax
    r9 = t39;

    // 0x14297785e: mov rcx, r9
    rcx = v3744;

    // 0x142977861: shr rcx, 0x3c
    rcx = t40;

    // 0x142977865: mov r10, r9
    r10 = v3744;

    // 0x142977868: shr r10, 0x20
    r10 = t41;

    // 0x14297786c: shr r10, cl
    r10 = t42;

    // 0x142977879: xor rcx, r8
    rcx = t43;

    // 0x14297787c: xor r10, r9
    r10 = t44;

    // 0x14297787f: imul r10, rax
    r10 = t45;

    // 0x142977883: xor r10, rdx
    r10 = t46;

    // 0x142977890: xor r8, r10
    r8 = t47;

    // 0x142977893: xor rbx, rdx
    rbx = t48;

    // 0x1429778a7: add rsi, rbx
    rsi = t49;

    // 0x1429778ac: or r8, rcx
    r8 = t50;

    // 0x1429778af: sete bl
    rbx = t51;

    // 0x1429778bc: xor rdi, r8
    rdi = t52;

    // 0x1429778bf: imul rdi, r8
    rdi = t53;

    // 0x1429778c3: mov rcx, rdi
    rcx = v3862;

    // 0x1429778c6: shr rcx, 0x3c
    rcx = t54;

    // 0x1429778ca: mov r9, rdi
    r9 = v3862;

    // 0x1429778cd: shr r9, 0x20
    r9 = t55;

    // 0x1429778d1: shr r9, cl
    r9 = t56;

    // 0x1429778d4: xor r9, rdi
    r9 = t57;

    // 0x1429778d7: imul r9, r8
    r9 = t58;

    // 0x1429778db: xor r9, rdx
    r9 = t59;

    // 0x1429778ed: sete dl
    rdx = t60;

    // 0x1429778f0: mov r9, rdx
    r9 = v3926;

    // 0x1429778fd: mov r8, r15
    r8 = v3082;

    // 0x142977900: xor r8, rdi
    r8 = v3930;

    // 0x142977907: mov rcx, r8
    rcx = v3941;

    // 0x14297790e: mov rdx, r8
    rdx = v3941;

    // 0x142977918: and r9d, ebx
    r9 = t61;

    // 0x14297791b: mov rax, r9
    rax = v3971;

    // 0x142977936: mov r8, r15
    r8 = v3082;

    // 0x142977939: xor r8, rdi
    r8 = v4002;

    // 0x142977940: mov rcx, r8
    rcx = v4013;

    // 0x142977947: mov r9, r8
    r9 = v4013;

    // 0x142977958: imul rsi, rax
    rsi = t62;

    // 0x142977982: mov r8, r15
    r8 = v3082;

    // 0x142977985: xor r8, rdi
    r8 = v4092;

    // 0x14297798c: mov rcx, r8
    rcx = v4103;

    // 0x142977993: mov r9, r8
    r9 = v4103;

    // 0x1429779b4: sete al
    rax = t63;

    // 0x1429779c4: mov r8, r15
    r8 = v3082;

    // 0x1429779ce: xor r8, rdi
    r8 = v4166;

    // 0x1429779d5: mov rcx, r8
    rcx = v4188;

    // 0x1429779dc: mov r9, r8
    r9 = v4188;

    // 0x1429779ed: and al, r10b
    rax = t63;

    // 0x142977a15: mov r8, r15
    r8 = v3082;

    // 0x142977a18: xor r8, rdi
    r8 = v4270;

    // 0x142977a1f: mov rcx, r8
    rcx = v4281;

    // 0x142977a26: mov r9, r8
    r9 = v4281;

    // 0x142977a3a: sub r9, rsi
    r9 = t64;

    // 0x142977a4e: add rdx, r9
    rdx = t65;

    // 0x142977a61: add rdx, rsi
    rdx = v4053;

    // 0x142977a64: mov r12, rdx
    r12 = v4381;

    // 0x142977a85: imul rax, r13
    rax = t66;

    // 0x142977a89: mov r13, qword ptr [rbp - 0x78]
    r13 = v2852;

    // 0x142977a9d: sub rdx, r12
    rdx = t67;

    // 0x142977aaa: imul rdx, rcx
    rdx = v4438;

    // 0x142977aae: mov r15, rdx
    r15 = v4459;

    // 0x142977abb: lea ecx, [rax + r11]
    rcx = t68;

    // 0x142977abf: and ecx, esi
    rcx = t69;

    // 0x142977ac1: mov r10, r11
    r10 = v3477;

    // 0x142977ad4: mov r9, rax
    r9 = v4421;

    // 0x142977ad7: shr r9, 0x1d
    r9 = t70;

    // 0x142977adf: seta dl
    rdx = t71;

    // 0x142977ae2: add r9d, edx
    r9 = t72;

    // 0x142977ae5: add r10d, r9d
    r10 = t72;

    // 0x142977ae8: and esi, r10d
    rsi = t73;

    // 0x142977aeb: shl r10, 0x1d
    r10 = t74;

    // 0x142977aef: or rcx, r10
    rcx = t75;

    // 0x142977af2: mov r10, r11
    r10 = v3477;

    // 0x142977af9: shr rax, 0x3a
    rax = t76;

    // 0x142977afd: add al, r10b
    rax = v4590;

    // 0x142977b02: seta bl
    rbx = t77;

    // 0x142977b0c: sete sil
    rsi = t78;

    // 0x142977b10: and dl, sil
    rdx = t79;

    // 0x142977b13: or dl, bl
    rdx = t80;

    // 0x142977b15: add dl, al
    rdx = t81;

    // 0x142977b21: and rax, rcx
    rax = t82;

    // 0x142977b24: movzx ecx, dl
    rcx = t83;

    // 0x142977b27: shl rcx, 0x3a
    rcx = t84;

    // 0x142977b2b: or rax, rcx
    rax = t85;

    // 0x142977b38: mov rdx, rax
    rdx = v4666;

    // 0x142977b3b: xor rdx, rdi
    rdx = t86;

    // 0x142977b3e: imul rdx, rdi
    rdx = t87;

    // 0x142977b42: mov rcx, rdx
    rcx = v4684;

    // 0x142977b45: shr rcx, 0x3c
    rcx = t88;

    // 0x142977b49: mov rsi, rdx
    rsi = v4684;

    // 0x142977b4c: shr rsi, 0x20
    rsi = t89;

    // 0x142977b50: shr rsi, cl
    rsi = t90;

    // 0x142977b53: xor rsi, rdx
    rsi = t91;

    // 0x142977b60: mov r10, rax
    r10 = v4666;

    // 0x142977b63: xor r10, r9
    r10 = t92;

    // 0x142977b66: imul r10, r9
    r10 = t93;

    // 0x142977b6a: mov rcx, r10
    rcx = v4731;

    // 0x142977b6d: shr rcx, 0x3c
    rcx = t94;

    // 0x142977b71: mov rdx, r10
    rdx = v4731;

    // 0x142977b74: shr rdx, 0x20
    rdx = t95;

    // 0x142977b78: shr rdx, cl
    rdx = t96;

    // 0x142977b7b: imul rsi, rdi
    rsi = t97;

    // 0x142977b7f: xor rdx, r10
    rdx = t98;

    // 0x142977b82: imul rdx, r9
    rdx = t99;

    // 0x142977b86: xor rsi, rdx
    rsi = t100;

    // 0x142977b95: xor rcx, rsi
    rcx = t101;

    // 0x142977b9f: sete dil
    rdi = t102;

    // 0x142977ba3: mov ebx, edi
    rbx = t103;

    // 0x142977bb2: mov rdi, rax
    rdi = v4666;

    // 0x142977bb5: xor rdi, rsi
    rdi = t104;

    // 0x142977bb8: imul rdi, rsi
    rdi = t105;

    // 0x142977bbc: mov rcx, rdi
    rcx = v4832;

    // 0x142977bbf: shr rcx, 0x3c
    rcx = t106;

    // 0x142977bc3: mov r9, rdi
    r9 = v4832;

    // 0x142977bc6: shr r9, 0x20
    r9 = t107;

    // 0x142977bca: shr r9, cl
    r9 = t108;

    // 0x142977bcd: xor r9, rdi
    r9 = t109;

    // 0x142977bd0: imul r9, rsi
    r9 = t110;

    // 0x142977bd4: xor r9, rdx
    r9 = t111;

    // 0x142977be1: xor rcx, r9
    rcx = t112;

    // 0x142977beb: sete r8b
    r8 = t113;

    // 0x142977bfd: mov rdi, rax
    rdi = v4666;

    // 0x142977c00: xor rdi, rsi
    rdi = t114;

    // 0x142977c03: imul rdi, rsi
    rdi = t115;

    // 0x142977c07: mov rcx, rdi
    rcx = v4916;

    // 0x142977c0a: shr rcx, 0x3c
    rcx = t116;

    // 0x142977c0e: mov r9, rdi
    r9 = v4916;

    // 0x142977c11: shr r9, 0x20
    r9 = t117;

    // 0x142977c15: shr r9, cl
    r9 = t118;

    // 0x142977c18: xor r9, rdi
    r9 = t119;

    // 0x142977c1b: imul r9, rsi
    r9 = t120;

    // 0x142977c1f: and bl, r8b
    rbx = t121;

    // 0x142977c22: and bl, r13b
    rbx = t122;

    // 0x142977c25: xor r9, rdx
    r9 = t123;

    // 0x142977c34: xor rcx, r9
    rcx = t124;

    // 0x142977c3e: sete sil
    rsi = t125;

    // 0x142977c42: mov r10d, esi
    r10 = t126;

    // 0x142977c52: xor rax, rsi
    rax = t127;

    // 0x142977c55: imul rax, rsi
    rax = t128;

    // 0x142977c59: mov rcx, rax
    rcx = v5025;

    // 0x142977c5c: shr rcx, 0x3c
    rcx = t129;

    // 0x142977c60: mov rdi, rax
    rdi = v5025;

    // 0x142977c63: shr rdi, 0x20
    rdi = t130;

    // 0x142977c67: shr rdi, cl
    rdi = t131;

    // 0x142977c6a: xor rdi, rax
    rdi = t132;

    // 0x142977c6d: imul rdi, rsi
    rdi = t133;

    // 0x142977c71: xor rdi, rdx
    rdi = t134;

    // 0x142977c7b: mov rax, rdi
    rax = v5065;

    // 0x142977c7e: sub rax, r12
    rax = t135;

    // 0x142977c81: sub rax, r15
    rax = t136;

    // 0x142977c8e: add r14, rax
    r14 = t137;

    // 0x142977c9b: mov r8, qword ptr [rbp - 0x88]
    r8 = v3423;

    // 0x142977ca2: mov rsi, r8
    rsi = v5113;

    // 0x142977ca5: xor rsi, rax
    rsi = t138;

    // 0x142977ca8: imul rsi, rax
    rsi = t139;

    // 0x142977cac: mov rcx, rsi
    rcx = v5124;

    // 0x142977caf: shr rcx, 0x3c
    rcx = t140;

    // 0x142977cb3: mov rdx, rsi
    rdx = v5124;

    // 0x142977cb6: shr rdx, 0x20
    rdx = t141;

    // 0x142977cba: shr rdx, cl
    rdx = t142;

    // 0x142977cc7: mov r9, r8
    r9 = v5113;

    // 0x142977cca: xor r9, rdi
    r9 = t143;

    // 0x142977ccd: imul r9, rdi
    r9 = t144;

    // 0x142977cd1: mov rcx, r9
    rcx = v5164;

    // 0x142977cd4: shr rcx, 0x3c
    rcx = t145;

    // 0x142977cd8: mov r11, r9
    r11 = v5164;

    // 0x142977cdb: shr r11, 0x20
    r11 = t146;

    // 0x142977cdf: shr r11, cl
    r11 = t147;

    // 0x142977ce2: xor rdx, rsi
    rdx = t148;

    // 0x142977ce5: imul rdx, rax
    rdx = t149;

    // 0x142977ce9: xor r11, r9
    r11 = t150;

    // 0x142977cec: imul r11, rdi
    r11 = t151;

    // 0x142977cf0: movzx eax, bl
    rax = t152;

    // 0x142977cf3: and eax, r10d
    rax = t153;

    // 0x142977cfd: imul r14, rax
    r14 = t154;

    // 0x142977d01: xor r11, rdx
    r11 = t155;

    // 0x142977d13: sete al
    rax = t156;

    // 0x142977d16: mov r10, rax
    r10 = v5266;

    // 0x142977d2a: mov rdi, r8
    rdi = v5113;

    // 0x142977d2d: xor rdi, rsi
    rdi = t157;

    // 0x142977d30: imul rdi, rsi
    rdi = t158;

    // 0x142977d34: mov rcx, rdi
    rcx = v5292;

    // 0x142977d37: shr rcx, 0x3c
    rcx = t159;

    // 0x142977d3b: mov r9, rdi
    r9 = v5292;

    // 0x142977d3e: shr r9, 0x20
    r9 = t160;

    // 0x142977d42: shr r9, cl
    r9 = t161;

    // 0x142977d45: xor r9, rdi
    r9 = t162;

    // 0x142977d48: imul r9, rsi
    r9 = t163;

    // 0x142977d4c: xor r9, rdx
    r9 = t164;

    // 0x142977d5c: sete al
    rax = t165;

    // 0x142977d6c: mov rdi, r8
    rdi = v5113;

    // 0x142977d6f: xor rdi, rsi
    rdi = t166;

    // 0x142977d72: imul rdi, rsi
    rdi = t167;

    // 0x142977d76: mov rcx, rdi
    rcx = v5366;

    // 0x142977d79: shr rcx, 0x3c
    rcx = t168;

    // 0x142977d7d: mov r9, rdi
    r9 = v5366;

    // 0x142977d80: shr r9, 0x20
    r9 = t169;

    // 0x142977d84: shr r9, cl
    r9 = t170;

    // 0x142977d87: xor r9, rdi
    r9 = t171;

    // 0x142977d8a: imul r9, rsi
    r9 = t172;

    // 0x142977d8e: mov esi, r10d
    rsi = t173;

    // 0x142977d91: and sil, al
    rsi = t174;

    // 0x142977d94: and sil, r13b
    rsi = t175;

    // 0x142977d97: xor r9, rdx
    r9 = t176;

    // 0x142977da9: sete al
    rax = t177;

    // 0x142977dac: mov ebx, eax
    rbx = t178;

    // 0x142977dbb: mov r9, r8
    r9 = v5113;

    // 0x142977dbe: xor r9, rdi
    r9 = t179;

    // 0x142977dc1: imul r9, rdi
    r9 = t180;

    // 0x142977dc5: mov rcx, r9
    rcx = v5470;

    // 0x142977dc8: shr rcx, 0x3c
    rcx = t181;

    // 0x142977dcc: mov r11, r9
    r11 = v5470;

    // 0x142977dcf: shr r11, 0x20
    r11 = t182;

    // 0x142977dd3: shr r11, cl
    r11 = t183;

    // 0x142977dd6: xor r11, r9
    r11 = t184;

    // 0x142977dd9: imul r11, rdi
    r11 = t185;

    // 0x142977ddd: xor r11, rdx
    r11 = t186;

    // 0x142977de4: sub r11, r12
    r11 = t187;

    // 0x142977deb: sub r11, r15
    r11 = t188;

    // 0x142977dee: sub r11, r14
    r11 = t189;

    // 0x142977dfb: add rdi, r11
    rdi = t190;

    // 0x142977dfe: movzx eax, sil
    rax = t191;

    // 0x142977e02: and eax, ebx
    rax = t192;

    // 0x142977e08: imul rdi, rax
    rdi = t193;

    // 0x142977e0c: lea rax, [r15 + r14]
    rax = t194;

    // 0x142977e14: lea rcx, [rax + r12]
    rcx = t195;

    // 0x142977e18: add rcx, rdi
    rcx = t196;

    // 0x142977e25: sub r15, rcx
    r15 = t197;

    // 0x142977e32: mov rax, qword ptr [rbp - 0xa8]
    rax = v3449;

    // 0x142977e39: mov rsi, rax
    rsi = v5635;

    // 0x142977e3c: xor rsi, rdx
    rsi = t198;

    // 0x142977e3f: imul rsi, rdx
    rsi = t199;

    // 0x142977e43: mov rcx, rsi
    rcx = v5646;

    // 0x142977e46: shr rcx, 0x3c
    rcx = t200;

    // 0x142977e4a: mov r11, rsi
    r11 = v5646;

    // 0x142977e4d: shr r11, 0x20
    r11 = t201;

    // 0x142977e51: shr r11, cl
    r11 = t202;

    // 0x142977e54: xor r11, rsi
    r11 = t203;

    // 0x142977e61: mov r9, rax
    r9 = v5635;

    // 0x142977e64: mov r8, rax
    r8 = v5635;

    // 0x142977e67: xor r9, rsi
    r9 = t204;

    // 0x142977e6a: imul r9, rsi
    r9 = t205;

    // 0x142977e6e: mov rcx, r9
    rcx = v5695;

    // 0x142977e71: shr rcx, 0x3c
    rcx = t206;

    // 0x142977e75: mov r13, r9
    r13 = v5695;

    // 0x142977e78: shr r13, 0x20
    r13 = t207;

    // 0x142977e7c: shr r13, cl
    r13 = t208;

    // 0x142977e7f: imul r11, rdx
    r11 = t209;

    // 0x142977e83: xor r13, r9
    r13 = t210;

    // 0x142977e86: imul r13, rsi
    r13 = t211;

    // 0x142977e8a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2794;

    // 0x142977e90: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2928;

    // 0x142977e9d: imul r15, rax
    r15 = v5625;

    // 0x142977ea1: xor r13, r11
    r13 = t212;

    // 0x142977eb3: sete al
    rax = t213;

    // 0x142977eb6: mov r10d, eax
    r10 = t214;

    // 0x142977ec6: mov r9, r8
    r9 = v5686;

    // 0x142977ec9: xor r9, rsi
    r9 = t215;

    // 0x142977ecc: imul r9, rsi
    r9 = t216;

    // 0x142977ed0: mov rcx, r9
    rcx = v5816;

    // 0x142977ed3: shr rcx, 0x3c
    rcx = t217;

    // 0x142977ed7: mov r13, r9
    r13 = v5816;

    // 0x142977eda: shr r13, 0x20
    r13 = t218;

    // 0x142977ede: shr r13, cl
    r13 = t219;

    // 0x142977ee1: xor r13, r9
    r13 = t220;

    // 0x142977ee4: imul r13, rsi
    r13 = t221;

    // 0x142977ee8: xor r13, r11
    r13 = t222;

    // 0x142977ef8: sete r12b
    r12 = t223;

    // 0x142977f0a: mov rax, r8
    rax = v5686;

    // 0x142977f0d: xor rax, rsi
    rax = t224;

    // 0x142977f10: imul rax, rsi
    rax = t225;

    // 0x142977f14: mov rcx, rax
    rcx = v5890;

    // 0x142977f17: shr rcx, 0x3c
    rcx = t226;

    // 0x142977f1b: mov r9, rax
    r9 = v5890;

    // 0x142977f1e: shr r9, 0x20
    r9 = t227;

    // 0x142977f22: shr r9, cl
    r9 = t228;

    // 0x142977f25: xor r9, rax
    r9 = t229;

    // 0x142977f28: imul r9, rsi
    r9 = t230;

    // 0x142977f2c: mov eax, r10d
    rax = t214;

    // 0x142977f2f: and al, r12b
    rax = t231;

    // 0x142977f32: and al, dl
    rax = t232;

    // 0x142977f34: xor r9, r11
    r9 = t233;

    // 0x142977f47: sete r13b
    r13 = t234;

    // 0x142977f55: mov rsi, r8
    rsi = v5686;

    // 0x142977f58: xor rsi, r9
    rsi = t235;

    // 0x142977f5b: imul rsi, r9
    rsi = t236;

    // 0x142977f5f: mov rcx, rsi
    rcx = v5983;

    // 0x142977f62: shr rcx, 0x3c
    rcx = t237;

    // 0x142977f66: mov r12, rsi
    r12 = v5983;

    // 0x142977f69: shr r12, 0x20
    r12 = t238;

    // 0x142977f6d: shr r12, cl
    r12 = t239;

    // 0x142977f70: xor r12, rsi
    r12 = t240;

    // 0x142977f73: imul r12, r9
    r12 = t241;

    // 0x142977f77: xor r12, r11
    r12 = t242;

    // 0x142977f7a: mov rcx, r12
    rcx = v6023;

    // 0x142977f7d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4389;

    // 0x142977f81: sub rcx, rdx
    rcx = t243;

    // 0x142977f84: sub rcx, qword ptr [rbp - 0x28]
    rcx = t244;

    // 0x142977f88: sub rcx, r14
    rcx = t245;

    // 0x142977f8b: sub rcx, rdi
    rcx = t246;

    // 0x142977f8e: sub rcx, r15
    rcx = t247;

    // 0x142977f9b: add rsi, rcx
    rsi = t248;

    // 0x142977f9e: mov rcx, rdx
    rcx = v6032;

    // 0x142977fa1: add rcx, qword ptr [rbp - 0xc0]
    rcx = t249;

    // 0x142977fa8: add rcx, qword ptr [rbp - 0x10]
    rcx = t250;

    // 0x142977fac: add rcx, rdi
    rcx = t251;

    // 0x142977faf: add rcx, r15
    rcx = t252;

    // 0x142977fb2: mov rdx, rcx
    rdx = v6110;

    // 0x142977fbf: add rcx, rdx
    rcx = t253;

    // 0x142977fc2: movzx eax, al
    rax = t254;

    // 0x142977fc5: and eax, r13d
    rax = t255;

    // 0x142977fc8: imul rsi, rax
    rsi = t256;

    // 0x142977fcc: mov rdx, rax
    rdx = v6135;

    // 0x142977fcf: add rcx, rsi
    rcx = t257;

    // 0x142977fe0: mov rdi, rbx
    rdi = v5739;

    // 0x142977ffa: mov rax, qword ptr [rbp - 0x30]
    rax = v3332;

    // 0x142977ffe: sub rsi, rax
    rsi = t258;

    // 0x142978001: mov r8, rdx
    r8 = v6146;

    // 0x142978004: mov r14, rdx
    r14 = v6146;

    // 0x14297800b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5752;

    // 0x14297800f: or r8, rbx
    r8 = t259;

    // 0x142978012: imul rsi, r8
    rsi = t260;

    // 0x14297801d: add rsi, rax
    rsi = t261;

    // 0x142978032: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3345;

    // 0x142978039: imul rcx, rdx
    rcx = t262;

    // 0x14297803d: mov r10, qword ptr [rbp - 0x90]
    r10 = v5220;

    // 0x142978044: or r10, qword ptr [rbp - 0x80]
    r10 = t263;

    // 0x142978048: mov r15, r10
    r15 = v6279;

    // 0x14297804f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4446;

    // 0x142978056: or r15, rsi
    r15 = t264;

    // 0x142978059: imul r15, rdx
    r15 = t265;

    // 0x14297806b: imul r11, r15
    r11 = t266;

    // 0x14297806f: add r11, rcx
    r11 = t267;

    // 0x142978072: imul rdx, r9
    rdx = t268;

    // 0x142978076: imul r15, rax
    r15 = t269;

    // 0x14297807a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3358;

    // 0x14297807e: add rdx, rcx
    rdx = t270;

    // 0x142978081: add r15, rdx
    r15 = t271;

    // 0x142978084: imul r15, r8
    r15 = t272;

    // 0x142978088: add r15, r11
    r15 = t273;

    // 0x14297809b: mov rdx, rcx
    rdx = v6375;

    // 0x1429780b8: mov r11, rsi
    r11 = v6299;

    // 0x1429780be: or r11, r14
    r11 = t274;

    // 0x1429780c1: or r11, r10
    r11 = t275;

    // 0x1429780c4: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4359;

    // 0x1429780cb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3971;

    // 0x1429780d2: or r14, r8
    r14 = v6430;

    // 0x1429780d5: or r14, r11
    r14 = t276;

    // 0x1429780d8: imul rcx, r14
    rcx = t277;

    // 0x1429780dc: add rdx, rcx
    rdx = t278;

    // 0x1429780e3: mov rax, qword ptr [rbp - 0x48]
    rax = v3371;

    // 0x1429780e7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3477;

    // 0x1429780ee: sub rax, rcx
    rax = v6469;

    // 0x1429780f1: imul rax, r11
    rax = t279;

    // 0x1429780f5: add rax, rcx
    rax = v6481;

    // 0x142978106: mov rcx, rdi
    rcx = v6169;

    // 0x14297810c: mov rax, qword ptr [rbp - 0x120]
    rax = v3397;

    // 0x142978120: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3384;

    // 0x14297813a: and r13b, byte ptr [rbp - 1]
    r13 = t280;

    // 0x142978143: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2928;

    // 0x142978147: and r13b, cl
    r13 = t281;

    // 0x14297814c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2852;

    // 0x142978164: movzx eax, r13b
    rax = t282;

    // 0x142978168: mov ecx, dword ptr [rbp - 0x54]
    rcx = t283;

    // 0x14297816b: and ecx, eax
    rcx = t284;

    // 0x14297816d: mov eax, dword ptr [rbp - 0x58]
    rax = t285;

    // 0x142978170: and al, byte ptr [rbp - 2]
    rax = t286;

    // 0x142978173: and al, dil
    rax = t287;

    // 0x142978176: movzx r10d, al
    r10 = t288;

    // 0x14297817a: mov rax, qword ptr [rbp - 0xe0]
    rax = v5266;

    // 0x142978181: and eax, r10d
    rax = t289;

    // 0x142978184: or eax, ebx
    rax = t290;

    // 0x142978186: or eax, ecx
    rax = t291;

    // 0x142978188: mov ecx, dword ptr [rbp - 0x5c]
    rcx = t292;

    // 0x14297818b: and cl, byte ptr [rbp - 3]
    rcx = t293;

    // 0x14297818e: and cl, dil
    rcx = t294;

    // 0x142978191: movzx edi, cl
    rdi = t295;

    // 0x142978194: mov ecx, dword ptr [rbp - 0x60]
    rcx = t296;

    // 0x142978197: and ecx, edi
    rcx = t297;

    // 0x142978199: or eax, r8d
    rax = t298;

    // 0x14297819c: or eax, ecx
    rax = t299;

    // 0x1429781a2: mul rdx
    rax = t300;
    rdx = t301;

    // 0x1429781a5: add rdx, rsi
    rdx = v6745;

    // 0x1429781a8: add rax, r9
    rax = t302;

    // 0x1429781b5: adc rdx, rcx
    rdx = t303;

    // 0x1429781bf: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3107;

    // 0x1429781c6: mov r9, qword ptr [rbp - 0x50]
    r9 = v3486;

    // 0x1429781d8: add rcx, rax
    rcx = t304;

    // 0x1429781e9: adc rbx, rdx
    rbx = t305;

    // 0x1429781f6: imul rcx, r11
    rcx = t306;

    // 0x142978204: add rdi, rcx
    rdi = t307;

    // 0x142978207: imul rdi, qword ptr [rbp - 0x130]
    rdi = t308;

    // 0x14297820f: mov rax, r9
    rax = v6779;

    // 0x142978212: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3082;

    // 0x142978219: sub rax, rcx
    rax = v6843;

    // 0x14297821c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6226;

    // 0x142978223: imul rax, r8
    rax = t309;

    // 0x142978227: add rax, rcx
    rax = v6857;

    // 0x142978238: mov rax, qword ptr [rbp - 0x70]
    rax = v2794;

    // 0x14297828c: add rcx, qword ptr [rbp - 0x88]
    rcx = t310;

    // 0x142978293: imul rcx, r14
    rcx = t311;

    // 0x142978297: add rcx, r13
    rcx = t312;

    // 0x14297829a: mov r13, qword ptr [rbp - 0x140]
    r13 = v3436;

    // 0x1429782a1: sub r13, r10
    r13 = t313;

    // 0x1429782ae: add r9, r13
    r9 = t314;

    // 0x1429782b1: imul r9, r14
    r9 = t315;

    // 0x1429782b5: add r9, r11
    r9 = t316;

    // 0x1429782c2: mov r14, qword ptr [rbp - 0x158]
    r14 = v2822;

    // 0x1429782c9: or r10, r14
    r10 = v7010;

    // 0x1429782cc: or r10, qword ptr [rbp - 0x40]
    r10 = v5752;

    // 0x1429782d0: mov r13, qword ptr [rbp - 0x20]
    r13 = v6146;

    // 0x1429782d4: or r10, r13
    r10 = t317;

    // 0x1429782d7: or r10, qword ptr [rbp - 0x28]
    r10 = t318;

    // 0x1429782e5: imul r11, r10
    r11 = t319;

    // 0x1429782f3: add r10, r11
    r10 = t320;

    // 0x1429782f6: imul r10, qword ptr [rbp - 0xa8]
    r10 = t321;

    // 0x1429782fe: mov rax, qword ptr [rbp - 0xe8]
    rax = v4986;

    // 0x142978305: or rax, qword ptr [rbp - 0x100]
    rax = t322;

    // 0x14297830c: mov r11, qword ptr [rbp - 0x150]
    r11 = v3462;

    // 0x142978313: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3477;

    // 0x14297831a: sub rdx, r11
    rdx = t323;

    // 0x14297831d: or rax, qword ptr [rbp - 0xf8]
    rax = t324;

    // 0x142978324: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x14297832b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6148;

    // 0x142978332: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6248;

    // 0x14297833e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6450;

    // 0x142978346: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6485;

    // 0x142978351: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6794;

    // 0x14297836a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6861;

    // 0x14297838a: mov r10, rax
    r10 = v7090;

    // 0x14297838d: setne al
    rax = t325;

    // 0x142978390: mov rcx, r14
    rcx = v7010;

    // 0x142978393: or cl, al
    rcx = t326;

    // 0x142978395: movzx eax, cl
    rax = t327;

    // 0x142978398: mov r9, qword ptr [rbp - 0x98]
    r9 = v4446;

    // 0x14297839f: and eax, r9d
    rax = t328;

    // 0x1429783a2: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5578;

    // 0x1429783a6: or eax, ebx
    rax = t329;

    // 0x1429783a8: imul rax, rdx
    rax = t330;

    // 0x1429783ac: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6180;

    // 0x1429783b3: sub rdx, r11
    rdx = t323;

    // 0x1429783b6: sub rdx, rax
    rdx = t331;

    // 0x1429783b9: imul rdx, r8
    rdx = t332;

    // 0x1429783bd: add rdx, rax
    rdx = t333;

    // 0x1429783c0: add rdx, r11
    rdx = t334;

    // 0x1429783d4: add rcx, qword ptr [rbp - 0x138]
    rcx = t335;

    // 0x1429783db: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3971;

    // 0x1429783e2: imul rcx, rsi
    rcx = t336;

    // 0x1429783f0: sub rax, rcx
    rax = t337;

    // 0x1429783f3: imul rax, r9
    rax = v7344;

    // 0x1429783f7: add rax, rcx
    rax = t338;

    // 0x1429783fa: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5065;

    // 0x142978401: sub rdx, rax
    rdx = t339;

    // 0x14297840e: add rcx, rdx
    rcx = t340;

    // 0x142978411: mov r11, qword ptr [rbp - 0x90]
    r11 = v5220;

    // 0x142978418: imul rcx, r11
    rcx = t341;

    // 0x14297841c: sub r12, rax
    r12 = t342;

    // 0x14297841f: sub r12, rcx
    r12 = t343;

    // 0x14297842c: add rdx, r12
    rdx = t344;

    // 0x14297842f: add rax, qword ptr [rbp - 0xc0]
    rax = t345;

    // 0x142978436: imul rdx, r13
    rdx = t346;

    // 0x14297843a: add rax, rcx
    rax = t347;

    // 0x142978447: add rcx, rax
    rcx = t348;

    // 0x14297844a: add rcx, rdx
    rcx = t349;

    // 0x14297845e: imul rax, rsi
    rax = t350;

    // 0x14297846c: imul rcx, rsi
    rcx = t351;

    // 0x14297847a: lea rsi, [rcx + rdx]
    rsi = t352;

    // 0x142978486: sub rcx, rsi
    rcx = v7473;

    // 0x142978493: add rdi, rcx
    rdi = t353;

    // 0x142978496: imul rdi, r9
    rdi = v7495;

    // 0x14297849a: sub rcx, rdi
    rcx = t354;

    // 0x1429784a7: add r8, rcx
    r8 = t355;

    // 0x1429784aa: imul r8, r11
    r8 = t356;

    // 0x1429784ae: sub rcx, r8
    rcx = t357;

    // 0x1429784b1: add rdx, rcx
    rdx = t358;

    // 0x1429784b4: imul rdx, rbx
    rdx = t359;

    // 0x1429784b8: sub rcx, rdx
    rcx = t360;

    // 0x1429784c5: add r9, rcx
    r9 = t361;

    // 0x1429784c8: imul r9, qword ptr [rbp - 0x40]
    r9 = v7559;

    // 0x1429784cd: sub rcx, r9
    rcx = t362;

    // 0x1429784d0: imul rcx, r13
    rcx = t363;

    // 0x1429784d4: add rax, qword ptr [rbp - 0xc8]
    rax = t364;

    // 0x1429784db: add rax, rsi
    rax = v7583;

    // 0x1429784de: add rax, rdi
    rax = t365;

    // 0x1429784e1: add rax, r8
    rax = t366;

    // 0x1429784e4: add rax, rdx
    rax = t367;

    // 0x1429784e7: add rax, r9
    rax = t368;

    // 0x1429784ea: add rax, rcx
    rax = t369;

    // 0x1429784f7: add rcx, rax
    rcx = t370;

    // 0x1429784fa: add rcx, qword ptr [rbp - 0x10]
    rcx = t371;

    // 0x1429784fe: mov r12, r10
    r12 = v7236;

    // 0x142978508: pop rbp
    rbp = v2057;

    // 0x1404882b3: mov rsp, r12
    rsp = v7657;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7105;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6358;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7129;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7142;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t372;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6839;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7190;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6959;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6991;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7058;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7307;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404882c3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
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
    *(uint8_t*)0x7fff001fee77 = t380;
    *(uint8_t*)0x7fff001fee76 = t381;
    *(uint8_t*)0x7fff001fee75 = t382;
    *(uint8_t*)0x7fff001fee74 = t383;
    *(uint8_t*)0x7fff001fee73 = t384;
    *(uint8_t*)0x7fff001fee72 = t385;
    *(uint8_t*)0x7fff001fee71 = t386;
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
    *(uint8_t*)0x7fff001fee97 = t387;
    *(uint8_t*)0x7fff001fee96 = t388;
    *(uint8_t*)0x7fff001fee95 = t389;
    *(uint8_t*)0x7fff001fee94 = t390;
    *(uint8_t*)0x7fff001fee93 = t391;
    *(uint8_t*)0x7fff001fee92 = t392;
    *(uint8_t*)0x7fff001fee91 = t393;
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
    *(uint8_t*)0x7fff001feecf = t394;
    *(uint8_t*)0x7fff001feece = t395;
    *(uint8_t*)0x7fff001feecd = t396;
    *(uint8_t*)0x7fff001feecc = t397;
    *(uint8_t*)0x7fff001feecb = t398;
    *(uint8_t*)0x7fff001feeca = t399;
    *(uint8_t*)0x7fff001feec9 = t400;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t408;
    *(uint8_t*)0x7fff001fef2e = t409;
    *(uint8_t*)0x7fff001fef2d = t410;
    *(uint8_t*)0x7fff001fef2c = t411;
    *(uint8_t*)0x7fff001fef2b = t412;
    *(uint8_t*)0x7fff001fef2a = t413;
    *(uint8_t*)0x7fff001fef29 = t414;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t415;
    *(uint8_t*)0x7fff001fef3e = t416;
    *(uint8_t*)0x7fff001fef3d = t417;
    *(uint8_t*)0x7fff001fef3c = t418;
    *(uint8_t*)0x7fff001fef3b = t419;
    *(uint8_t*)0x7fff001fef3a = t420;
    *(uint8_t*)0x7fff001fef39 = t421;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t422;
    *(uint8_t*)0x7fff001fef46 = t423;
    *(uint8_t*)0x7fff001fef45 = t424;
    *(uint8_t*)0x7fff001fef44 = t425;
    *(uint8_t*)0x7fff001fef43 = t426;
    *(uint8_t*)0x7fff001fef42 = t427;
    *(uint8_t*)0x7fff001fef41 = t428;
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
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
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
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t443;
    *(uint8_t*)0x7fff001fef9e = t444;
    *(uint8_t*)0x7fff001fef9d = t445;
    *(uint8_t*)0x7fff001fef9c = t446;
    *(uint8_t*)0x7fff001fef9b = t447;
    *(uint8_t*)0x7fff001fef9a = t448;
    *(uint8_t*)0x7fff001fef99 = t449;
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
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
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

    // 0x14039df54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14243d99d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14243d9ae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14297750d: push rbp
    *(uint8_t*)0x7fff001fee37 = t429;
    *(uint8_t*)0x7fff001fee36 = t430;
    *(uint8_t*)0x7fff001fee35 = t431;
    *(uint8_t*)0x7fff001fee34 = t432;
    *(uint8_t*)0x7fff001fee33 = t433;
    *(uint8_t*)0x7fff001fee32 = t434;
    *(uint8_t*)0x7fff001fee31 = t435;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142977541: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x75342ae803555509;

    // 0x142977548: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2822;

    // 0x14297755b: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x75342ae80355550a;

    // 0x142977562: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2852;

    // 0x14297756e: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2865;

    // 0x1429775a2: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x18341d8e7c6130e;

    // 0x1429775e0: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2928;

    // 0x142977653: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3;
    *(uint64_t*)0x7fff001fece8 = v3107;

    // 0x1429776cc: cmp r10, r11
    *(bytes<0>*)<sym> = v3265;

    // 0x1429776cf: adc ebx, r9d
    *(bytes<0>*)<sym> = t457;

    // 0x1429776d5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429776df: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xb6;
    *(uint8_t*)0x7fff001fed76 = 0x36;
    *(uint8_t*)0x7fff001fed75 = 0x75;
    *(uint8_t*)0x7fff001fed74 = 0x55;
    *(uint8_t*)0x7fff001fed73 = 0xb4;
    *(uint8_t*)0x7fff001fed72 = 0x60;
    *(uint8_t*)0x7fff001fed71 = 0x1;
    *(uint64_t*)0x7fff001fed70 = v3319;

    // 0x1429776eb: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t458;
    *(uint8_t*)0x7fff001fee06 = t459;
    *(uint8_t*)0x7fff001fee05 = t460;
    *(uint8_t*)0x7fff001fee04 = t461;
    *(uint8_t*)0x7fff001fee03 = t462;
    *(uint8_t*)0x7fff001fee02 = t463;
    *(uint8_t*)0x7fff001fee01 = t464;
    *(uint64_t*)0x7fff001fee00 = v3332;

    // 0x1429776f4: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t465;
    *(uint8_t*)0x7fff001fed1e = t466;
    *(uint8_t*)0x7fff001fed1d = t467;
    *(uint8_t*)0x7fff001fed1c = t468;
    *(uint8_t*)0x7fff001fed1b = t469;
    *(uint8_t*)0x7fff001fed1a = t470;
    *(uint8_t*)0x7fff001fed19 = t471;
    *(uint64_t*)0x7fff001fed18 = v3345;

    // 0x142977700: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3358;

    // 0x14297770c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t472;
    *(uint8_t*)0x7fff001fedee = t473;
    *(uint8_t*)0x7fff001feded = t474;
    *(uint8_t*)0x7fff001fedec = t475;
    *(uint8_t*)0x7fff001fedeb = t476;
    *(uint8_t*)0x7fff001fedea = t477;
    *(uint8_t*)0x7fff001fede9 = t478;
    *(uint64_t*)0x7fff001fede8 = v3371;

    // 0x142977718: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3384;

    // 0x142977727: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3397;

    // 0x142977736: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t479;
    *(uint8_t*)0x7fff001fed06 = t480;
    *(uint8_t*)0x7fff001fed05 = t481;
    *(uint8_t*)0x7fff001fed04 = t482;
    *(uint8_t*)0x7fff001fed03 = t483;
    *(uint8_t*)0x7fff001fed02 = t484;
    *(uint8_t*)0x7fff001fed01 = t485;
    *(uint64_t*)0x7fff001fed00 = v3410;

    // 0x142977745: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t486;
    *(uint8_t*)0x7fff001fedae = t487;
    *(uint8_t*)0x7fff001fedad = t488;
    *(uint8_t*)0x7fff001fedac = t489;
    *(uint8_t*)0x7fff001fedab = t490;
    *(uint8_t*)0x7fff001fedaa = t491;
    *(uint8_t*)0x7fff001feda9 = t492;
    *(uint64_t*)0x7fff001feda8 = v3423;

    // 0x142977754: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t493;
    *(uint8_t*)0x7fff001fecf6 = t494;
    *(uint8_t*)0x7fff001fecf5 = t495;
    *(uint8_t*)0x7fff001fecf4 = t496;
    *(uint8_t*)0x7fff001fecf3 = t497;
    *(uint8_t*)0x7fff001fecf2 = t498;
    *(uint8_t*)0x7fff001fecf1 = t499;
    *(uint64_t*)0x7fff001fecf0 = v3436;

    // 0x142977763: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t500;
    *(uint8_t*)0x7fff001fed8e = t501;
    *(uint8_t*)0x7fff001fed8d = t502;
    *(uint8_t*)0x7fff001fed8c = t503;
    *(uint8_t*)0x7fff001fed8b = t504;
    *(uint8_t*)0x7fff001fed8a = t505;
    *(uint8_t*)0x7fff001fed89 = t506;
    *(uint64_t*)0x7fff001fed88 = v3449;

    // 0x142977772: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t507;
    *(uint8_t*)0x7fff001fece6 = t508;
    *(uint8_t*)0x7fff001fece5 = t509;
    *(uint8_t*)0x7fff001fece4 = t510;
    *(uint8_t*)0x7fff001fece3 = t511;
    *(uint8_t*)0x7fff001fece2 = t512;
    *(uint8_t*)0x7fff001fece1 = t513;
    *(uint64_t*)0x7fff001fece0 = v3462;

    // 0x14297778e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t514;
    *(uint8_t*)0x7fff001fede6 = t515;
    *(uint8_t*)0x7fff001fede5 = t516;
    *(uint8_t*)0x7fff001fede4 = t517;
    *(uint8_t*)0x7fff001fede3 = t518;
    *(uint8_t*)0x7fff001fede2 = t519;
    *(uint8_t*)0x7fff001fede1 = t520;
    *(uint64_t*)0x7fff001fede0 = v3486;

    // 0x1429777b4: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3517;

    // 0x1429777b7: adc edi, eax
    *(bytes<0>*)<sym> = t521;

    // 0x142977896: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t522;
    *(uint8_t*)0x7fff001fecfe = t523;
    *(uint8_t*)0x7fff001fecfd = t524;
    *(uint8_t*)0x7fff001fecfc = t525;
    *(uint8_t*)0x7fff001fecfb = t526;
    *(uint8_t*)0x7fff001fecfa = t527;
    *(uint8_t*)0x7fff001fecf9 = t528;
    *(uint64_t*)0x7fff001fecf8 = v3809;

    // 0x1429778ea: cmp r9, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x142977918: and r9d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x14297791e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t531;
    *(uint8_t*)0x7fff001fed86 = t532;
    *(uint8_t*)0x7fff001fed85 = t533;
    *(uint8_t*)0x7fff001fed84 = t534;
    *(uint8_t*)0x7fff001fed83 = t535;
    *(uint8_t*)0x7fff001fed82 = t536;
    *(uint8_t*)0x7fff001fed81 = t537;
    *(uint64_t*)0x7fff001fed80 = v3971;

    // 0x14297796b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x12ce1e32b39ea2b;

    // 0x142977975: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1429779b1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc0645f2a24fb7a33;

    // 0x1429779b7: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1429779c7: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3082;

    // 0x1429779ff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd0011ddc77d9b3e2;

    // 0x142977a08: mov dword ptr [rbp - 0x64], edi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x142977a3d: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x142977a56: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4359;

    // 0x142977a71: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0xd0;
    *(uint8_t*)0x7fff001fedc6 = 0xb5;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xe8;
    *(uint8_t*)0x7fff001fedc3 = 0x60;
    *(uint8_t*)0x7fff001fedc2 = 0xb3;
    *(uint8_t*)0x7fff001fedc1 = 0x9f;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x142977aa3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4446;

    // 0x142977abb: lea ecx, [rax + r11]
    *(bytes<0>*)<sym> = t538;

    // 0x142977abf: and ecx, esi
    *(bytes<0>*)<sym> = t539;

    // 0x142977ac4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3477;

    // 0x142977add: cmp ebx, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x142977ae2: add r9d, edx
    *(bytes<0>*)<sym> = t541;

    // 0x142977ae8: and esi, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x142977b00: cmp edi, esi
    *(bytes<0>*)<sym> = t543;

    // 0x142977b05: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t544;

    // 0x142977b24: movzx ecx, dl
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x142977b98: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t547;
    *(uint8_t*)0x7fff001fed36 = t548;
    *(uint8_t*)0x7fff001fed35 = t549;
    *(uint8_t*)0x7fff001fed34 = t550;
    *(uint8_t*)0x7fff001fed33 = t551;
    *(uint8_t*)0x7fff001fed32 = t552;
    *(uint8_t*)0x7fff001fed31 = t553;
    *(uint64_t*)0x7fff001fed30 = v4791;

    // 0x142977ba3: mov ebx, edi
    *(bytes<0>*)<sym> = t554;

    // 0x142977ba5: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = t555;
    *(uint32_t*)0x7fff001fedd0 = t554;

    // 0x142977be4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t556;
    *(uint8_t*)0x7fff001fed3e = t557;
    *(uint8_t*)0x7fff001fed3d = t558;
    *(uint8_t*)0x7fff001fed3c = t559;
    *(uint8_t*)0x7fff001fed3b = t560;
    *(uint8_t*)0x7fff001fed3a = t561;
    *(uint8_t*)0x7fff001fed39 = t562;
    *(uint64_t*)0x7fff001fed38 = v4881;

    // 0x142977bef: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t563;
    *(uint8_t*)0x7fff001fee2d = t563;

    // 0x142977c37: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t564;
    *(uint8_t*)0x7fff001fed4e = t565;
    *(uint8_t*)0x7fff001fed4d = t566;
    *(uint8_t*)0x7fff001fed4c = t567;
    *(uint8_t*)0x7fff001fed4b = t568;
    *(uint8_t*)0x7fff001fed4a = t569;
    *(uint8_t*)0x7fff001fed49 = t570;
    *(uint64_t*)0x7fff001fed48 = v4986;

    // 0x142977c42: mov r10d, esi
    *(bytes<0>*)<sym> = t571;

    // 0x142977c45: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t572;
    *(uint32_t*)0x7fff001fedd4 = t571;

    // 0x142977c74: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t573;
    *(uint8_t*)0x7fff001fed46 = t574;
    *(uint8_t*)0x7fff001fed45 = t575;
    *(uint8_t*)0x7fff001fed44 = t576;
    *(uint8_t*)0x7fff001fed43 = t577;
    *(uint8_t*)0x7fff001fed42 = t578;
    *(uint8_t*)0x7fff001fed41 = t579;
    *(uint64_t*)0x7fff001fed40 = v5065;

    // 0x142977cf0: movzx eax, bl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x142977cf3: and eax, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x142977cf6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t583;
    *(uint8_t*)0x7fff001feda6 = t584;
    *(uint8_t*)0x7fff001feda5 = t585;
    *(uint8_t*)0x7fff001feda4 = t586;
    *(uint8_t*)0x7fff001feda3 = t587;
    *(uint8_t*)0x7fff001feda2 = t588;
    *(uint8_t*)0x7fff001feda1 = t589;
    *(uint64_t*)0x7fff001feda0 = v5220;

    // 0x142977d10: cmp r11, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x142977d19: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5266;

    // 0x142977d59: cmp r9, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x142977d5f: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t592;
    *(uint8_t*)0x7fff001fee2e = t592;

    // 0x142977d8e: mov esi, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x142977da6: cmp r9, rcx
    *(bytes<0>*)<sym> = t594;

    // 0x142977dac: mov ebx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x142977dae: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t596;
    *(uint32_t*)0x7fff001fedd8 = t595;

    // 0x142977de0: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t597;
    *(uint8_t*)0x7fff001fee16 = t598;
    *(uint8_t*)0x7fff001fee15 = t599;
    *(uint8_t*)0x7fff001fee14 = t600;
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint64_t*)0x7fff001fee10 = v4389;

    // 0x142977de7: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t604;
    *(uint8_t*)0x7fff001fee0e = t605;
    *(uint8_t*)0x7fff001fee0d = t606;
    *(uint8_t*)0x7fff001fee0c = t607;
    *(uint8_t*)0x7fff001fee0b = t608;
    *(uint8_t*)0x7fff001fee0a = t609;
    *(uint8_t*)0x7fff001fee09 = t610;
    *(uint64_t*)0x7fff001fee08 = v4463;

    // 0x142977dfe: movzx eax, sil
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x142977e02: and eax, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x142977e04: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t614;
    *(uint8_t*)0x7fff001fedb6 = t615;
    *(uint8_t*)0x7fff001fedb5 = t616;
    *(uint8_t*)0x7fff001fedb4 = t617;
    *(uint8_t*)0x7fff001fedb3 = t618;
    *(uint8_t*)0x7fff001fedb2 = t619;
    *(uint8_t*)0x7fff001fedb1 = t620;
    *(uint64_t*)0x7fff001fedb0 = v5578;

    // 0x142977e10: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v5600;

    // 0x142977e99: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5752;

    // 0x142977eb0: cmp r13, rcx
    *(bytes<0>*)<sym> = t628;

    // 0x142977eb6: mov r10d, eax
    *(bytes<0>*)<sym> = t629;

    // 0x142977eb9: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t630;
    *(uint32_t*)0x7fff001feddc = t629;

    // 0x142977ef5: cmp r13, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x142977efc: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t632;
    *(uint8_t*)0x7fff001fee2f = t632;

    // 0x142977f44: cmp r9, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x142977fc2: movzx eax, al
    *(bytes<0>*)<sym> = t634;
    *(bytes<0>*)<sym> = t635;

    // 0x142977fc5: and eax, r13d
    *(bytes<0>*)<sym> = t636;

    // 0x142977fd2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v6148;

    // 0x142977ff3: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6180;

    // 0x142978007: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t644;
    *(uint8_t*)0x7fff001fee16 = t645;
    *(uint8_t*)0x7fff001fee15 = t646;
    *(uint8_t*)0x7fff001fee14 = t647;
    *(uint8_t*)0x7fff001fee13 = t648;
    *(uint8_t*)0x7fff001fee12 = t649;
    *(uint8_t*)0x7fff001fee11 = t650;
    *(uint64_t*)0x7fff001fee10 = v6146;

    // 0x142978016: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t651;
    *(uint8_t*)0x7fff001fed66 = t652;
    *(uint8_t*)0x7fff001fed65 = t653;
    *(uint8_t*)0x7fff001fed64 = t654;
    *(uint8_t*)0x7fff001fed63 = t655;
    *(uint8_t*)0x7fff001fed62 = t656;
    *(uint8_t*)0x7fff001fed61 = t657;
    *(uint64_t*)0x7fff001fed60 = v6226;

    // 0x142978020: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t658;
    *(uint8_t*)0x7fff001fee06 = t659;
    *(uint8_t*)0x7fff001fee05 = t660;
    *(uint8_t*)0x7fff001fee04 = t661;
    *(uint8_t*)0x7fff001fee03 = t662;
    *(uint8_t*)0x7fff001fee02 = t663;
    *(uint8_t*)0x7fff001fee01 = t664;
    *(uint64_t*)0x7fff001fee00 = v6248;

    // 0x14297804b: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t665;
    *(uint8_t*)0x7fff001fee0e = t666;
    *(uint8_t*)0x7fff001fee0d = t667;
    *(uint8_t*)0x7fff001fee0c = t668;
    *(uint8_t*)0x7fff001fee0b = t669;
    *(uint8_t*)0x7fff001fee0a = t670;
    *(uint8_t*)0x7fff001fee09 = t671;
    *(uint64_t*)0x7fff001fee08 = v6279;

    // 0x1429780df: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t672;
    *(uint8_t*)0x7fff001fedfe = t673;
    *(uint8_t*)0x7fff001fedfd = t674;
    *(uint8_t*)0x7fff001fedfc = t675;
    *(uint8_t*)0x7fff001fedfb = t676;
    *(uint8_t*)0x7fff001fedfa = t677;
    *(uint8_t*)0x7fff001fedf9 = t678;
    *(uint64_t*)0x7fff001fedf8 = v6450;

    // 0x1429780f8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t679;
    *(uint8_t*)0x7fff001fedee = t680;
    *(uint8_t*)0x7fff001feded = t681;
    *(uint8_t*)0x7fff001fedec = t682;
    *(uint8_t*)0x7fff001fedeb = t683;
    *(uint8_t*)0x7fff001fedea = t684;
    *(uint8_t*)0x7fff001fede9 = t685;
    *(uint64_t*)0x7fff001fede8 = v6485;

    // 0x142978164: movzx eax, r13b
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x142978168: mov ecx, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t629;

    // 0x14297816b: and ecx, eax
    *(bytes<0>*)<sym> = t688;

    // 0x14297816d: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t595;

    // 0x142978176: movzx r10d, al
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x142978181: and eax, r10d
    *(bytes<0>*)<sym> = t691;

    // 0x142978184: or eax, ebx
    *(bytes<0>*)<sym> = t692;

    // 0x142978186: or eax, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x142978188: mov ecx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t571;

    // 0x142978191: movzx edi, cl
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x142978194: mov ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t554;

    // 0x142978197: and ecx, edi
    *(bytes<0>*)<sym> = t696;

    // 0x142978199: or eax, r8d
    *(bytes<0>*)<sym> = t697;

    // 0x14297819c: or eax, ecx
    *(bytes<0>*)<sym> = t698;

    // 0x1429781ca: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001ff00f = t699;
    *(uint8_t*)0x7fff001ff00e = t700;
    *(uint8_t*)0x7fff001ff00d = t701;
    *(uint8_t*)0x7fff001ff00c = t702;
    *(uint8_t*)0x7fff001ff00b = t703;
    *(uint8_t*)0x7fff001ff00a = t704;
    *(uint8_t*)0x7fff001ff009 = t705;
    *(uint64_t*)0x7fff001ff008 = v6779;

    // 0x1429781db: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t706;
    *(uint8_t*)0x7fff001fee1e = t707;
    *(uint8_t*)0x7fff001fee1d = t708;
    *(uint8_t*)0x7fff001fee1c = t709;
    *(uint8_t*)0x7fff001fee1b = t710;
    *(uint8_t*)0x7fff001fee1a = t711;
    *(uint8_t*)0x7fff001fee19 = t712;
    *(uint64_t*)0x7fff001fee18 = v6794;

    // 0x14297822a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t713;
    *(uint8_t*)0x7fff001fede6 = t714;
    *(uint8_t*)0x7fff001fede5 = t715;
    *(uint8_t*)0x7fff001fede4 = t716;
    *(uint8_t*)0x7fff001fede3 = t717;
    *(uint8_t*)0x7fff001fede2 = t718;
    *(uint8_t*)0x7fff001fede1 = t719;
    *(uint64_t*)0x7fff001fede0 = v6861;

    // 0x14297832f: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t720;
    *(uint8_t*)0x7fff001fee46 = t721;
    *(uint8_t*)0x7fff001fee45 = t722;
    *(uint8_t*)0x7fff001fee44 = t723;
    *(uint8_t*)0x7fff001fee43 = t724;
    *(uint8_t*)0x7fff001fee42 = t725;
    *(uint8_t*)0x7fff001fee41 = t726;
    *(uint64_t*)0x7fff001fee40 = v7092;

    // 0x142978336: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t727;
    *(uint8_t*)0x7fff001fee4e = t728;
    *(uint8_t*)0x7fff001fee4d = t729;
    *(uint8_t*)0x7fff001fee4c = t730;
    *(uint8_t*)0x7fff001fee4b = t731;
    *(uint8_t*)0x7fff001fee4a = t732;
    *(uint8_t*)0x7fff001fee49 = t733;
    *(uint64_t*)0x7fff001fee48 = v7105;

    // 0x14297833a: mov qword ptr [rax + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t734;
    *(uint8_t*)0x7fff001fee76 = t735;
    *(uint8_t*)0x7fff001fee75 = t736;
    *(uint8_t*)0x7fff001fee74 = t737;
    *(uint8_t*)0x7fff001fee73 = t738;
    *(uint8_t*)0x7fff001fee72 = t739;
    *(uint8_t*)0x7fff001fee71 = t740;
    *(uint64_t*)0x7fff001fee70 = v6358;

    // 0x142978342: mov qword ptr [rax + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t741;
    *(uint8_t*)0x7fff001fee8e = t742;
    *(uint8_t*)0x7fff001fee8d = t743;
    *(uint8_t*)0x7fff001fee8c = t744;
    *(uint8_t*)0x7fff001fee8b = t745;
    *(uint8_t*)0x7fff001fee8a = t746;
    *(uint8_t*)0x7fff001fee89 = t747;
    *(uint64_t*)0x7fff001fee88 = v7129;

    // 0x14297834a: mov qword ptr [rax + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t748;
    *(uint8_t*)0x7fff001feece = t749;
    *(uint8_t*)0x7fff001feecd = t750;
    *(uint8_t*)0x7fff001feecc = t751;
    *(uint8_t*)0x7fff001feecb = t752;
    *(uint8_t*)0x7fff001feeca = t753;
    *(uint8_t*)0x7fff001feec9 = t754;
    *(uint64_t*)0x7fff001feec8 = v7142;

    // 0x142978355: mov qword ptr [rax + 0xd8], rsi
    *(uint8_t*)0x7fff001fef1f = t755;
    *(uint8_t*)0x7fff001fef1e = t756;
    *(uint8_t*)0x7fff001fef1d = t757;
    *(uint8_t*)0x7fff001fef1c = t758;
    *(uint8_t*)0x7fff001fef1b = t759;
    *(uint8_t*)0x7fff001fef1a = t760;
    *(uint8_t*)0x7fff001fef19 = t761;
    *(uint64_t*)0x7fff001fef18 = v7155;

    // 0x14297835c: mov qword ptr [rax + 0xe0], rbx
    *(uint8_t*)0x7fff001fef27 = t762;
    *(uint8_t*)0x7fff001fef26 = t763;
    *(uint8_t*)0x7fff001fef25 = t764;
    *(uint8_t*)0x7fff001fef24 = t765;
    *(uint8_t*)0x7fff001fef23 = t766;
    *(uint8_t*)0x7fff001fef22 = t767;
    *(uint8_t*)0x7fff001fef21 = t768;
    *(uint64_t*)0x7fff001fef20 = v6815;

    // 0x142978363: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t769;
    *(uint8_t*)0x7fff001fef2e = t770;
    *(uint8_t*)0x7fff001fef2d = t771;
    *(uint8_t*)0x7fff001fef2c = t772;
    *(uint8_t*)0x7fff001fef2b = t773;
    *(uint8_t*)0x7fff001fef2a = t774;
    *(uint8_t*)0x7fff001fef29 = t775;
    *(uint64_t*)0x7fff001fef28 = v6839;

    // 0x14297836e: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t776;
    *(uint8_t*)0x7fff001fef36 = t777;
    *(uint8_t*)0x7fff001fef35 = t778;
    *(uint8_t*)0x7fff001fef34 = t779;
    *(uint8_t*)0x7fff001fef33 = t780;
    *(uint8_t*)0x7fff001fef32 = t781;
    *(uint8_t*)0x7fff001fef31 = t782;
    *(uint64_t*)0x7fff001fef30 = v7190;

    // 0x142978375: mov qword ptr [rax + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t783;
    *(uint8_t*)0x7fff001fef3e = t784;
    *(uint8_t*)0x7fff001fef3d = t785;
    *(uint8_t*)0x7fff001fef3c = t786;
    *(uint8_t*)0x7fff001fef3b = t787;
    *(uint8_t*)0x7fff001fef3a = t788;
    *(uint8_t*)0x7fff001fef39 = t789;
    *(uint64_t*)0x7fff001fef38 = v6959;

    // 0x14297837c: mov qword ptr [rax + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t790;
    *(uint8_t*)0x7fff001fef46 = t791;
    *(uint8_t*)0x7fff001fef45 = t792;
    *(uint8_t*)0x7fff001fef44 = t793;
    *(uint8_t*)0x7fff001fef43 = t794;
    *(uint8_t*)0x7fff001fef42 = t795;
    *(uint8_t*)0x7fff001fef41 = t796;
    *(uint64_t*)0x7fff001fef40 = v6991;

    // 0x142978383: mov qword ptr [rax + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t797;
    *(uint8_t*)0x7fff001fef9e = t798;
    *(uint8_t*)0x7fff001fef9d = t799;
    *(uint8_t*)0x7fff001fef9c = t800;
    *(uint8_t*)0x7fff001fef9b = t801;
    *(uint8_t*)0x7fff001fef9a = t802;
    *(uint8_t*)0x7fff001fef99 = t803;
    *(uint64_t*)0x7fff001fef98 = v7058;

    // 0x142978395: movzx eax, cl
    *(bytes<0>*)<sym> = t804;
    *(bytes<0>*)<sym> = t805;

    // 0x14297839f: and eax, r9d
    *(bytes<0>*)<sym> = t806;

    // 0x1429783a6: or eax, ebx
    *(bytes<0>*)<sym> = t807;

    // 0x1429783c3: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t808;
    *(uint8_t*)0x7fff001fefb6 = t809;
    *(uint8_t*)0x7fff001fefb5 = t810;
    *(uint8_t*)0x7fff001fefb4 = t811;
    *(uint8_t*)0x7fff001fefb3 = t812;
    *(uint8_t*)0x7fff001fefb2 = t813;
    *(uint8_t*)0x7fff001fefb1 = t814;
    *(uint64_t*)0x7fff001fefb0 = v7307;

    // 0x14297844d: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t815;
    *(uint8_t*)0x7fff001fefde = t816;
    *(uint8_t*)0x7fff001fefdd = t817;
    *(uint8_t*)0x7fff001fefdc = t818;
    *(uint8_t*)0x7fff001fefdb = t819;
    *(uint8_t*)0x7fff001fefda = t820;
    *(uint8_t*)0x7fff001fefd9 = t821;
    *(uint64_t*)0x7fff001fefd8 = v7446;

    // 0x1404882b6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x1404882bb;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t822;

    // 0x1404882c3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x1404882c7;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;
```
