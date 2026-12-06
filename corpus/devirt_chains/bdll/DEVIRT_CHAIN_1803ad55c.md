# Devirtualized pseudocode — chain bdll_1803ad55c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ad55c` |
| seed | `0x28a31456bdd24bca` |
| insns_emulated | `3927` |
| expected_insns | `1480` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1372 |
| raw mem_writes | 6248 |
| stmts after lifting | 2930 |
| constant-only writes before fold | 1377 |
| constant-only writes after fold  | 1377 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 763 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12a4
```

## CSE common sub-expressions

```
    t1 = (v2818 * v2792)
    t2 = (v2942 * v2835)
    t3 = (v2944 + v2971)
    t4 = (v2979 - v2811)
    t5 = (v3139 + v3708)
    t6 = (v3768 ^ v3766)
    t7 = (v3770 * v3766)
    t8 = (v3781 >> 0x3c)
    t9 = (v3809 >> 0x14)
   t10 = zext<?>(v3820)
   t11 = (v3813 >> (zext<64>(extract<7:0>(v3783)) & 0x3f))
   t12 = (v3823 ^ v3777)
   t13 = (v3839 ^ v3837)
   t14 = (v3841 * v3837)
   t15 = (v3852 >> 0x3c)
   t16 = (v3861 >> 0x14)
   t17 = zext<?>(v3872)
   t18 = (v3865 >> (zext<64>(extract<7:0>(v3854)) & 0x3f))
   t19 = (v3830 * v3766)
   t20 = (v3875 ^ v3848)
   t21 = (v3886 * v3837)
   t22 = (v3893 ^ v3882)
   t23 = concat(0x0, ((v3951 == 0) ? 0x1 : 0x0))
   t24 = concat(0x0, ((v3951 == 1) ? 0x1 : 0x0))
   t25 = (v3970 ^ v3968)
   t26 = (v3972 * v3968)
   t27 = (v3983 >> 0x3c)
   t28 = (v3992 >> 0x14)
   t29 = zext<?>(v4007)
   t30 = (v4000 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
   t31 = (v4010 ^ v3979)
   t32 = (v4017 * v3968)
   t33 = (v4024 ^ v3882)
   t34 = concat(0x0, ((v4061 == 0) ? 0x1 : 0x0))
   t35 = concat(0x0, ((v4061 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4080)
   t37 = (v4099 ^ v4097)
   t38 = (v4101 * v4097)
   t39 = (v4112 >> 0x3c)
   t40 = (v4121 >> 0x14)
   t41 = zext<?>(v4132)
   t42 = (v4125 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
   t43 = (v4135 ^ v4108)
   t44 = (v4142 * v4097)
   t45 = (v4149 ^ v3882)
   t46 = concat(0x0, ((v4182 == 0) ? 0x1 : 0x0))
   t47 = concat(0x0, ((v4182 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4227)
   t49 = (v3758 * v4228)
   t50 = (v4246 + v3909)
   t51 = (v3641 - v4264)
   t52 = (v4217 + v4272)
   t53 = zext<?>(v4300)
   t54 = zext<?>(v4303)
   t55 = zext<?>(v4311)
   t56 = zext<?>(v4314)
   t57 = (v4322 >> 0x1e)
   t58 = zext<?>(v4331)
   t59 = zext<?>(v4334)
   t60 = zext<?>(v4350)
   t61 = zext<?>(v4359)
   t62 = (v4351 << 0x1e)
   t63 = (v4315 | v4367)
   t64 = (v4381 >> 0x3c)
   t65 = concat(extract<63:8>(v4383), (extract<7:0>(v4383) + zext<?>(v4392)))
   t66 = (v4406 & v4374)
   t67 = zext<?>(v4416)
   t68 = (v4417 << 0x3c)
   t69 = (v4408 - v4280)
   t70 = (v4426 + v4419)
   t71 = (v4468 ^ v4466)
   t72 = (v4470 * v4466)
   t73 = (v4481 >> 0x3c)
   t74 = (v4490 >> 0x14)
   t75 = zext<?>(v4503)
   t76 = (v4496 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t77 = (v4506 ^ v4477)
   t78 = (v4513 * v4466)
   t79 = (v3708 ^ v4524)
   t80 = (v4526 * v4524)
   t81 = (v4537 >> 0x3c)
   t82 = (v4546 >> 0x14)
   t83 = zext<?>(v4557)
   t84 = (v4550 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t85 = (v4560 ^ v4533)
   t86 = (v4567 * v4524)
   t87 = zext<?>(v4578)
   t88 = zext<?>(v4581)
   t89 = (v4574 ^ v4520)
   t90 = (v4596 ^ v4589)
   t91 = (v4605 + v4598)
   t92 = (v4615 & v4617)
   t93 = (v4607 >> 0x13)
   t94 = (v4636 & v4617)
   t95 = zext<?>(v4679)
   t96 = zext<?>(v4695)
   t97 = zext<?>(v4706)
   t98 = zext<?>(v4709)
   t99 = zext<?>(v4726)
  t100 = zext<?>(v4731)
  t101 = zext<?>(v4757)
  t102 = zext<?>(v4779)
  t103 = zext<?>(v4787)
  t104 = zext<?>(v4795)
  t105 = zext<?>(v4803)
  t106 = zext<?>(v4824)
  t107 = zext<?>(v4834)
  t108 = concat(0x0, (((~(v4884) & ~(v4888)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v4917)
  t110 = zext<?>(v4925)
  t111 = zext<?>(v4937)
  t112 = zext<?>(v4959)
  t113 = zext<?>(v4967)
  t114 = concat(0x0, (((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4992)
  t116 = zext<?>(v5001)
  t117 = zext<?>(v5010)
  t118 = zext<?>(v5018)
  t119 = zext<?>(v5026)
  t120 = zext<?>(v5052)
  t121 = concat(extract<63:8>(v4796), 0x0)
  t122 = concat(0x0, (((~(v5102) & ~(v5106)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5110)
  t124 = concat(extract<63:8>(v5111), ((v5124 == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, extract<7:0>(v5052))
  t126 = zext<?>(v5144)
  t127 = zext<?>(v5152)
  t128 = concat(extract<63:8>(v5145), (extract<7:0>(v5144) | extract<7:0>((v5136 + v5136))))
  t129 = concat(extract<63:8>(v5145), 0x0)
  t130 = concat(0x0, ((((~(v4884) & ~(v4888)) == 1) ? 0x1 : 0x0) & ((v5124 == 1) ? 0x1 : 0x0)))
  t131 = concat(0x0, (((((~(v4884) & ~(v4888)) == 1) ? 0x1 : 0x0) & ((v5124 == 1) ? 0x1 : 0x0)) | (((~(v5102) & ~(v5106)) == 1) ? 0x1 : 0x0)))
  t132 = concat(0x0, (((~(v5194) & ~(v5198)) == 1) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v4993), ((v5207 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, ((((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0) & ((v5207 == 1) ? 0x1 : 0x0)))
  t135 = concat(0x0, (((((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0) & ((v5207 == 1) ? 0x1 : 0x0)) | (((~(v5194) & ~(v5198)) == 1) ? 0x1 : 0x0)))
  t136 = concat(0x0, (extract<7:0>(v5052) + (((((~(v4884) & ~(v4888)) == 1) ? 0x1 : 0x0) & ((v5124 == 1) ? 0x1 : 0x0)) | (((~(v5102) & ~(v5106)) == 1) ? 0x1 : 0x0))))
  t137 = concat(0x0, ((extract<7:0>(v5052) + (((((~(v4884) & ~(v4888)) == 1) ? 0x1 : 0x0) & ((v5124 == 1) ? 0x1 : 0x0)) | (((~(v5102) & ~(v5106)) == 1) ? 0x1 : 0x0))) - (((((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0) & ((v5207 == 1) ? 0x1 : 0x0)) | (((~(v5194) & ~(v5198)) == 1) ? 0x1 : 0x0))))
  t138 = zext<?>(v5259)
  t139 = zext<?>(v5268)
  t140 = zext<?>(v5271)
  t141 = zext<?>(v5279)
  t142 = zext<?>(v5287)
  t143 = (v5344 * v5352)
  t144 = (v5364 - v5354)
  t145 = (v5354 + v5362)
  t146 = concat(0x0, v5318)
  t147 = zext<?>(v5394)
  t148 = concat(extract<63:8>(v5395), (v5318 >> 0x3))
  t149 = zext<?>(v5404)
  t150 = concat(extract<63:8>(v5405), (v5318 >> 0x2))
  t151 = concat(extract<63:8>(v5405), ((v5318 >> 0x2) & 0x4))
  t152 = concat(extract<63:8>(v5395), ((v5318 >> 0x3) + 0x2))
  t153 = zext<?>(v5429)
  t154 = concat(extract<63:8>(v5395), (((v5318 >> 0x3) + 0x2) + ((v5318 >> 0x2) & 0x4)))
  t155 = zext<?>(v5440)
  t156 = concat(extract<63:8>(v5395), ((((v5318 >> 0x3) + 0x2) + ((v5318 >> 0x2) & 0x4)) << 0x3))
  t157 = zext<?>(v5450)
  t158 = concat(extract<63:8>(v5451), (v5318 & 0x7))
  t159 = concat(extract<63:8>(v5451), ((v5318 & 0x7) | ((((v5318 >> 0x3) + 0x2) + ((v5318 >> 0x2) & 0x4)) << 0x3)))
  t160 = concat(extract<63:8>(v5430), (((v5318 >> 0x3) + 0x2) & 0x7))
  t161 = concat(extract<63:8>(v5441), ((((v5318 >> 0x3) + 0x2) + ((v5318 >> 0x2) & 0x4)) & 0x7))
  t162 = concat(0x0, (v5318 >> 0x6))
  t163 = concat(0x0, ((v5318 >> 0x6) + zext<?>(v5490)))
  t164 = concat(0x0, (((v5318 >> 0x6) + zext<?>(v5490)) - zext<?>(v5506)))
  t165 = concat(0x0, ((((v5318 >> 0x6) + zext<?>(v5490)) - zext<?>(v5506)) << 0x6))
  t166 = concat(extract<63:8>(v5451), (((v5318 & 0x7) | ((((v5318 >> 0x3) + 0x2) + ((v5318 >> 0x2) & 0x4)) << 0x3)) & 0x3f))
  t167 = concat(extract<63:8>(v5451), ((((v5318 & 0x7) | ((((v5318 >> 0x3) + 0x2) + ((v5318 >> 0x2) & 0x4)) << 0x3)) & 0x3f) | ((((v5318 >> 0x6) + zext<?>(v5490)) - zext<?>(v5506)) << 0x6)))
  t168 = (v5636 * v5352)
  t169 = (v5663 * v5352)
  t170 = (v5675 + v5683)
  t171 = (v5671 + v5693)
  t172 = (v5812 ^ v5808)
  t173 = (v5814 * v5808)
  t174 = (v5825 >> 0x3c)
  t175 = (v5843 >> 0x22)
  t176 = zext<?>(v5854)
  t177 = (v5847 >> (zext<64>(extract<7:0>(v5827)) & 0x3f))
  t178 = (v5876 ^ v5874)
  t179 = (v5878 * v5874)
  t180 = (v5889 >> 0x3c)
  t181 = (v5898 >> 0x22)
  t182 = zext<?>(v5909)
  t183 = (v5902 >> (zext<64>(extract<7:0>(v5891)) & 0x3f))
  t184 = (v5857 ^ v5821)
  t185 = (v5919 * v5808)
  t186 = (v5912 ^ v5885)
  t187 = (v5930 * v5874)
  t188 = (v5937 ^ v5926)
  t189 = (v5950 ^ v5948)
  t190 = (v5952 * v5948)
  t191 = (v5963 >> 0x3c)
  t192 = (v5972 >> 0x22)
  t193 = zext<?>(v5983)
  t194 = (v5976 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
  t195 = (v5993 ^ v5941)
  t196 = (v5986 ^ v5959)
  t197 = (v6015 * v5948)
  t198 = (v6022 ^ v5926)
  t199 = (v6033 ^ v6026)
  t200 = concat(extract<63:8>(v6107), ~(extract<7:0>(v6107)))
  t201 = zext<?>(v6112)
  t202 = (v6149 | v6002)
  t203 = concat(0x0, ((v6156 == 1) ? 0x1 : 0x0))
  t204 = (v6162 ^ v6160)
  t205 = (v6164 * v6160)
  t206 = (v6175 >> 0x3c)
  t207 = (v6184 >> 0x22)
  t208 = zext<?>(v6195)
  t209 = (v6188 >> (zext<64>(extract<7:0>(v6177)) & 0x3f))
  t210 = (v6198 ^ v6171)
  t211 = (v6205 * v6160)
  t212 = (v6212 ^ v5926)
  t213 = (v6223 ^ v6216)
  t214 = concat(0x0, ((v6230 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v6247)
  t216 = (v6506 * v6484)
  t217 = (v6484 * v6543)
  t218 = (v6549 + v6545)
  t219 = concat(extract<63:8>(v6255), 0x0)
  t220 = (v6545 - v6563)
  t221 = (v6758 + v6750)
  t222 = (v6772 ^ v6768)
  t223 = (v6774 * v6768)
  t224 = (v6785 >> 0x3c)
  t225 = (v6794 >> 0x14)
  t226 = zext<?>(v6807)
  t227 = (v6800 >> (zext<64>(extract<7:0>(v6787)) & 0x3f))
  t228 = (v6760 + v6743)
  t229 = (v6827 ^ v6825)
  t230 = (v6831 * v6825)
  t231 = (v6842 >> 0x3c)
  t232 = (v6851 >> 0x14)
  t233 = zext<?>(v6864)
  t234 = (v6857 >> (zext<64>(extract<7:0>(v6844)) & 0x3f))
  t235 = (v6810 ^ v6781)
  t236 = (v6874 * v6768)
  t237 = (v6867 ^ v6838)
  t238 = (v6885 * v6825)
  t239 = (v6932 + v6924)
  t240 = (v6892 ^ v6881)
  t241 = (v6968 ^ v6961)
  t242 = concat(0x0, ((v6982 == 1) ? 0x1 : 0x0))
  t243 = (v7001 ^ v6997)
  t244 = (v7003 * v6997)
  t245 = (v7014 >> 0x3c)
  t246 = (v7023 >> 0x14)
  t247 = zext<?>(v7034)
  t248 = (v7027 >> (zext<64>(extract<7:0>(v7016)) & 0x3f))
  t249 = (v7037 ^ v7010)
  t250 = (v7044 * v6997)
  t251 = (v7051 ^ v6881)
  t252 = (v7062 ^ v7055)
  t253 = (v7086 ^ v7084)
  t254 = (v7088 * v7084)
  t255 = (v7099 >> 0x3c)
  t256 = (v7108 >> 0x14)
  t257 = zext<?>(v7119)
  t258 = (v7112 >> (zext<64>(extract<7:0>(v7101)) & 0x3f))
  t259 = (v7122 ^ v7095)
  t260 = (v7129 * v7084)
  t261 = (v7136 ^ v6881)
  t262 = (v7147 ^ v7140)
  t263 = (v6977 | v7071)
  t264 = (v7167 | v7149)
  t265 = concat(0x0, ((v7186 == 0) ? 0x1 : 0x0))
  t266 = (v7203 ^ v7201)
  t267 = (v7205 * v7201)
  t268 = (v7216 >> 0x3c)
  t269 = (v7225 >> 0x14)
  t270 = zext<?>(v7238)
  t271 = (v7231 >> (zext<64>(extract<7:0>(v7218)) & 0x3f))
  t272 = (v7241 ^ v7227)
  t273 = (v7275 * v7201)
  t274 = (v7282 ^ v3882)
  t275 = (v7286 + v6924)
  t276 = (v7320 + v7312)
  t277 = (v7359 ^ v7357)
  t278 = (v7361 * v7357)
  t279 = (v7372 >> 0x3c)
  t280 = (v7400 >> 0x26)
  t281 = zext<?>(v7411)
  t282 = (v7404 >> (zext<64>(extract<7:0>(v7374)) & 0x3f))
  t283 = (v7421 + v7349)
  t284 = (v7433 ^ v7431)
  t285 = (v7435 * v7431)
  t286 = (v7446 >> 0x3c)
  t287 = (v7455 >> 0x26)
  t288 = zext<?>(v7466)
  t289 = (v7459 >> (zext<64>(extract<7:0>(v7448)) & 0x3f))
  t290 = (v7414 ^ v7368)
  t291 = (v7476 * v7357)
  t292 = (v7469 ^ v7442)
  t293 = (v7487 * v7431)
  t294 = (v7483 ^ v7494)
  t295 = concat(0x0, ((v7548 == 1) ? 0x1 : 0x0))
  t296 = (v7554 ^ v7552)
  t297 = (v7556 * v7552)
  t298 = (v7567 >> 0x3c)
  t299 = (v7576 >> 0x26)
  t300 = zext<?>(v7587)
  t301 = (v7580 >> (zext<64>(extract<7:0>(v7569)) & 0x3f))
  t302 = (v7590 ^ v7563)
  t303 = (v7604 * v7552)
  t304 = (v7611 ^ v7494)
  t305 = concat(0x0, ((v7637 == 1) ? 0x1 : 0x0))
  t306 = (v7643 ^ v7641)
  t307 = (v7645 * v7641)
  t308 = (v7656 >> 0x3c)
  t309 = (v7665 >> 0x26)
  t310 = zext<?>(v7676)
  t311 = (v7669 >> (zext<64>(extract<7:0>(v7658)) & 0x3f))
  t312 = (v7679 ^ v7652)
  t313 = (v7703 * v7641)
  t314 = (v7710 ^ v7494)
  t315 = concat(0x0, ((v7736 == 1) ? 0x1 : 0x0))
  t316 = (v7742 ^ v7740)
  t317 = (v7744 * v7740)
  t318 = (v7755 >> 0x3c)
  t319 = (v7764 >> 0x26)
  t320 = zext<?>(v7775)
  t321 = (v7768 >> (zext<64>(extract<7:0>(v7757)) & 0x3f))
  t322 = zext<?>(v7785)
  t323 = (v7778 ^ v7751)
  t324 = (v7800 * v7740)
  t325 = (v7807 ^ v7494)
  t326 = (v6924 + v7811)
  t327 = (v7861 + v7853)
  t328 = (v7871 + v3550)
  t329 = (v7873 + v6559)
  t330 = (v7905 + v7919)
  t331 = (v7959 | v7952)
  t332 = (v7968 | v3953)
  t333 = (v7970 | v7961)
  t334 = (v7984 + v6999)
  t335 = (v7986 - v7988)
  t336 = (v8005 | v7064)
  t337 = concat(0x0, ((v8012 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v8018)
  t339 = (v8019 | v7977)
  t340 = (v8044 * v6999)
  t341 = (v7990 * v8026)
  t342 = (v8046 + v7984)
  t343 = (v8054 - v7988)
  t344 = (v8062 - v8050)
  t345 = (v8050 + v8084)
  t346 = (v8117 - v8124)
  t347 = (v8134 + v8126)
  t348 = (v8179 - v8150)
  t349 = (v8169 + v8185)
  t350 = (v8181 - v8150)
  t351 = (v8221 + v8213)
  t352 = (v8275 | v6248)
  t353 = (v8308 - v8310)
  t354 = (v8322 * v8312)
  t355 = (v8300 ^ v3682)
  t356 = (v8333 - v8310)
  t357 = (v8329 + v8310)
  t358 = (v8340 - v8329)
  t359 = (v8312 - v8329)
  t360 = (v8435 - v8442)
  t361 = (v8452 + v8444)
  t362 = (v8510 * v8442)
  t363 = (v8625 * v8633)
  t364 = (v8672 * v8674)
  t365 = (v8674 - v8639)
  t366 = (v8676 - v8639)
  t367 = (v8639 + v8688)
  t368 = (v8692 - v8688)
  t369 = (v8739 + v8741)
  t370 = (v8743 - v8070)
  t371 = (v8745 * v8026)
  t372 = (v8757 * v8741)
  t373 = (v8759 + v8739)
  t374 = (v8763 - v8070)
  t375 = (v8771 - v8753)
  t376 = (v8753 + v8084)
  t377 = (v8824 & v8820)
  t378 = (v8826 | v8608)
  t379 = (v8633 * v8833)
  t380 = (v8844 * v8840)
  t381 = (v8850 * v8840)
  t382 = (v8846 + v8833)
  t383 = (v8852 - v8833)
  t384 = (v8872 + v8864)
  t385 = (v8573 + v8864)
  t386 = (v8882 - v8890)
  t387 = (v8902 + v8894)
  t388 = (v8856 + v8890)
  t389 = (v8874 - v8890)
  t390 = (v8962 | v5995)
  t391 = (v8973 - v8975)
  t392 = (v8964 | v6035)
  t393 = concat(extract<63:8>(v8890), ((v9003 == 0) ? 0x1 : 0x0))
  t394 = zext<?>(v9015)
  t395 = (v9016 | v8665)
  t396 = (v9018 * v8977)
  t397 = (v9029 * v8971)
  t398 = (v9031 - v8975)
  t399 = (v9035 - v9025)
  t400 = (v9055 + v8975)
  t401 = concat(0x0, (0x1f & extract<7:0>(v8971)))
  t402 = concat(0x0, (0x1f + extract<7:0>(v8971)))
  t403 = zext<?>(v9101)
  t404 = concat(0x0, ((0x1f + extract<7:0>(v8971)) - (0x1f & extract<7:0>(v8971))))
  t405 = zext<?>(v9112)
  t406 = concat(extract<63:8>(v9113), (extract<7:0>(v8971) & 0x1f))
  t407 = concat(extract<63:8>(v9102), ((0x1f + extract<7:0>(v8971)) & 0x1f))
  t408 = zext<?>(v9145)
  t409 = concat(0x0, extract<7:0>(v9145))
  t410 = concat(extract<63:8>(v9146), (extract<7:0>(v9145) - 0x1))
  t411 = concat(extract<63:8>(v9146), ((extract<7:0>(v9145) - 0x1) + zext<?>(v9230)))
  t412 = concat(0x0, (((0x1f + extract<7:0>(v8971)) - (0x1f & extract<7:0>(v8971))) & 0x1f))
  t413 = concat(extract<63:8>(v9146), (((extract<7:0>(v9145) - 0x1) + zext<?>(v9230)) - (extract<7:0>(v9145) + zext<?>(v9253))))
  t414 = concat(extract<63:8>(v9146), ((((extract<7:0>(v9145) - 0x1) + zext<?>(v9230)) - (extract<7:0>(v9145) + zext<?>(v9253))) << 0x5))
  t415 = concat(extract<63:8>(v9146), (((((extract<7:0>(v9145) - 0x1) + zext<?>(v9230)) - (extract<7:0>(v9145) + zext<?>(v9253))) << 0x5) | (((0x1f + extract<7:0>(v8971)) - (0x1f & extract<7:0>(v8971))) & 0x1f)))
  t416 = zext<?>(v9291)
  t417 = -(v9294)
  t418 = (v9362 * v6484)
  t419 = (v9294 + v9364)
  t420 = -(v9368)
  t421 = (v9364 + v9671)
  t422 = (v9354 - v9675)
  t423 = (v9693 - v9368)
  t424 = (v9713 - v9671)
  t425 = (v9767 - v9671)
  t426 = (v9791 - v9671)
  t427 = (v9671 + v9368)
  t428 = (v9995 + v7811)
  t429 = (v10070 * v10087)
  t430 = (v10087 * v10093)
  t431 = (v10099 + v10095)
  t432 = (v10095 - v10109)
  t433 = (v10121 + v10113)
  t434 = (v10123 + 0x2018b)
  t435 = (v10151 + v10143)
  t436 = (v10173 + v10165)
  t437 = (v10197 + v10195)
  t438 = (v10089 + v9963)
  t439 = (v10211 + v10109)
  t440 = (v10253 + v7929)
  t441 = (v10271 + v10269)
  t442 = extract<63:56>(v2059)
  t443 = extract<55:48>(v2059)
  t444 = extract<47:40>(v2059)
  t445 = extract<39:32>(v2059)
  t446 = extract<31:24>(v2059)
  t447 = extract<23:16>(v2059)
  t448 = extract<15:8>(v2059)
  t449 = extract<63:56>(v2050)
  t450 = extract<55:48>(v2050)
  t451 = extract<47:40>(v2050)
  t452 = extract<39:32>(v2050)
  t453 = extract<31:24>(v2050)
  t454 = extract<23:16>(v2050)
  t455 = extract<15:8>(v2050)
  t456 = extract<63:56>(v2056)
  t457 = extract<55:48>(v2056)
  t458 = extract<47:40>(v2056)
  t459 = extract<39:32>(v2056)
  t460 = extract<31:24>(v2056)
  t461 = extract<23:16>(v2056)
  t462 = extract<15:8>(v2056)
  t463 = extract<63:56>(v2048)
  t464 = extract<55:48>(v2048)
  t465 = extract<47:40>(v2048)
  t466 = extract<39:32>(v2048)
  t467 = extract<31:24>(v2048)
  t468 = extract<23:16>(v2048)
  t469 = extract<15:8>(v2048)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = extract<63:56>(v2055)
  t478 = extract<55:48>(v2055)
  t479 = extract<47:40>(v2055)
  t480 = extract<39:32>(v2055)
  t481 = extract<31:24>(v2055)
  t482 = extract<23:16>(v2055)
  t483 = extract<15:8>(v2055)
  t484 = extract<63:56>(v2054)
  t485 = extract<55:48>(v2054)
  t486 = extract<47:40>(v2054)
  t487 = extract<39:32>(v2054)
  t488 = extract<31:24>(v2054)
  t489 = extract<23:16>(v2054)
  t490 = extract<15:8>(v2054)
  t491 = extract<63:56>(v2051)
  t492 = extract<55:48>(v2051)
  t493 = extract<47:40>(v2051)
  t494 = extract<39:32>(v2051)
  t495 = extract<31:24>(v2051)
  t496 = extract<23:16>(v2051)
  t497 = extract<15:8>(v2051)
  t498 = extract<63:56>(v2247)
  t499 = extract<55:48>(v2247)
  t500 = extract<47:40>(v2247)
  t501 = extract<39:32>(v2247)
  t502 = extract<31:24>(v2247)
  t503 = extract<23:16>(v2247)
  t504 = extract<15:8>(v2247)
  t505 = extract<63:56>(v2058)
  t506 = extract<55:48>(v2058)
  t507 = extract<47:40>(v2058)
  t508 = extract<39:32>(v2058)
  t509 = extract<31:24>(v2058)
  t510 = extract<23:16>(v2058)
  t511 = extract<15:8>(v2058)
  t512 = extract<63:56>(v2053)
  t513 = extract<55:48>(v2053)
  t514 = extract<47:40>(v2053)
  t515 = extract<39:32>(v2053)
  t516 = extract<31:24>(v2053)
  t517 = extract<23:16>(v2053)
  t518 = extract<15:8>(v2053)
  t519 = extract<63:56>(v2057)
  t520 = extract<55:48>(v2057)
  t521 = extract<47:40>(v2057)
  t522 = extract<39:32>(v2057)
  t523 = extract<31:24>(v2057)
  t524 = extract<23:16>(v2057)
  t525 = extract<15:8>(v2057)
  t526 = extract<63:56>(v2820)
  t527 = extract<55:48>(v2820)
  t528 = extract<47:40>(v2820)
  t529 = extract<39:32>(v2820)
  t530 = extract<31:24>(v2820)
  t531 = extract<23:16>(v2820)
  t532 = extract<15:8>(v2820)
  t533 = extract<63:56>(v2792)
  t534 = extract<55:48>(v2792)
  t535 = extract<47:40>(v2792)
  t536 = extract<39:32>(v2792)
  t537 = extract<31:24>(v2792)
  t538 = extract<23:16>(v2792)
  t539 = extract<15:8>(v2792)
  t540 = extract<63:56>(v3563)
  t541 = extract<55:48>(v3563)
  t542 = extract<47:40>(v3563)
  t543 = extract<39:32>(v3563)
  t544 = extract<31:24>(v3563)
  t545 = extract<23:16>(v3563)
  t546 = extract<15:8>(v3563)
  t547 = extract<63:56>(v3576)
  t548 = extract<55:48>(v3576)
  t549 = extract<47:40>(v3576)
  t550 = extract<39:32>(v3576)
  t551 = extract<31:24>(v3576)
  t552 = extract<23:16>(v3576)
  t553 = extract<15:8>(v3576)
  t554 = extract<63:56>(v3602)
  t555 = extract<55:48>(v3602)
  t556 = extract<47:40>(v3602)
  t557 = extract<39:32>(v3602)
  t558 = extract<31:24>(v3602)
  t559 = extract<23:16>(v3602)
  t560 = extract<15:8>(v3602)
  t561 = extract<63:56>(v3615)
  t562 = extract<55:48>(v3615)
  t563 = extract<47:40>(v3615)
  t564 = extract<39:32>(v3615)
  t565 = extract<31:24>(v3615)
  t566 = extract<23:16>(v3615)
  t567 = extract<15:8>(v3615)
  t568 = extract<63:56>(v3628)
  t569 = extract<55:48>(v3628)
  t570 = extract<47:40>(v3628)
  t571 = extract<39:32>(v3628)
  t572 = extract<31:24>(v3628)
  t573 = extract<23:16>(v3628)
  t574 = extract<15:8>(v3628)
  t575 = extract<63:56>(v3656)
  t576 = extract<55:48>(v3656)
  t577 = extract<47:40>(v3656)
  t578 = extract<39:32>(v3656)
  t579 = extract<31:24>(v3656)
  t580 = extract<23:16>(v3656)
  t581 = extract<15:8>(v3656)
  t582 = extract<63:56>(v3669)
  t583 = extract<55:48>(v3669)
  t584 = extract<47:40>(v3669)
  t585 = extract<39:32>(v3669)
  t586 = extract<31:24>(v3669)
  t587 = extract<23:16>(v3669)
  t588 = extract<15:8>(v3669)
  t589 = extract<63:56>(v3682)
  t590 = extract<55:48>(v3682)
  t591 = extract<47:40>(v3682)
  t592 = extract<39:32>(v3682)
  t593 = extract<31:24>(v3682)
  t594 = extract<23:16>(v3682)
  t595 = extract<15:8>(v3682)
  t596 = extract<31:0>(v3783)
  t597 = extract<31:0>(v3854)
  t598 = (v3922 - v3929)
  t599 = extract<31:0>(v3985)
  t600 = extract<63:56>(v3882)
  t601 = extract<55:48>(v3882)
  t602 = extract<47:40>(v3882)
  t603 = extract<39:32>(v3882)
  t604 = extract<31:24>(v3882)
  t605 = extract<23:16>(v3882)
  t606 = extract<15:8>(v3882)
  t607 = (v4028 - v4046)
  t608 = (extract<31:0>(v4078) & extract<31:0>(v3966))
  t609 = extract<31:24>(v4080)
  t610 = extract<23:16>(v4080)
  t611 = extract<15:8>(v4080)
  t612 = extract<7:0>(v4080)
  t613 = extract<31:0>(v4114)
  t614 = (v4153 - v4160)
  t615 = ((v4182 == 1) ? 0x1 : 0x0)
  t616 = extract<31:0>(v4197)
  t617 = (v4080 & extract<31:0>(v4197))
  t618 = extract<63:56>(v4228)
  t619 = extract<55:48>(v4228)
  t620 = extract<47:40>(v4228)
  t621 = extract<39:32>(v4228)
  t622 = extract<31:24>(v4227)
  t623 = extract<23:16>(v4227)
  t624 = extract<15:8>(v4227)
  t625 = extract<31:0>(v4298)
  t626 = (v4300 & 0x3fffffff)
  t627 = extract<31:0>((0x25ec + v4298))
  t628 = (v4311 & 0x3fffffff)
  t629 = extract<31:0>(v4324)
  t630 = (v4331 & 0x3fffffff)
  t631 = (v4314 - v4303)
  t632 = (extract<31:0>(v4324) + zext<?>(v4344))
  t633 = (0x3fffffff & v4350)
  t634 = (v4359 - v4334)
  t635 = (extract<7:0>(v4383) + zext<?>(v4392))
  t636 = zext<?>(v4415)
  t637 = extract<63:56>(v4447)
  t638 = extract<55:48>(v4447)
  t639 = extract<47:40>(v4447)
  t640 = extract<39:32>(v4447)
  t641 = extract<31:24>(v4447)
  t642 = extract<23:16>(v4447)
  t643 = extract<15:8>(v4447)
  t644 = extract<31:0>(v4483)
  t645 = extract<31:0>(v4539)
  t646 = extract<31:0>(v4574)
  t647 = (v4578 ^ extract<31:0>(v4520))
  t648 = (v4581 ^ 0x88f88ef9)
  t649 = (v4679 + 0x9dc497ab)
  t650 = extract<31:0>((v4696 + v4677))
  t651 = (v4695 & 0x56)
  t652 = extract<31:0>((v4710 * 0x2))
  t653 = (v4706 - v4726)
  t654 = extract<31:24>(v4757)
  t655 = extract<23:16>(v4757)
  t656 = extract<15:8>(v4757)
  t657 = (v4757 & 0x1fff)
  t658 = (v4695 & 0x1fff)
  t659 = (v4706 & 0x1fff)
  t660 = (v4731 & 0x1fff)
  t661 = (v4757 >> 0xd)
  t662 = (v4824 & 0x1fff)
  t663 = extract<31:24>(v4834)
  t664 = extract<23:16>(v4834)
  t665 = extract<15:8>(v4834)
  t666 = (extract<15:0>(v4787) - extract<15:0>(v4795))
  t667 = (v4787 >> 0xc)
  t668 = extract<31:0>((v4918 + (v4900 * 0x2)))
  t669 = (v4824 + extract<31:0>(v4890))
  t670 = (v4937 & 0x1fff)
  t671 = (extract<15:0>(v4803) - extract<15:0>(v4795))
  t672 = extract<31:0>(v4990)
  t673 = (v4937 - v4992)
  t674 = (0x1fff & v5001)
  t675 = (v5001 << 0xd)
  t676 = (v5018 | v4803)
  t677 = (v4757 >> 0x1a)
  t678 = (extract<15:0>(v4967) - extract<15:0>(v4959))
  t679 = extract<31:0>(v4890)
  t680 = (v5110 & 0x1fff)
  t681 = (v4967 >> 0xc)
  t682 = extract<31:0>((v5136 + v5136))
  t683 = (extract<15:0>(v5010) - extract<15:0>(v4959))
  t684 = (v4992 & 0x1fff)
  t685 = (v5026 & 0x3ffffff)
  t686 = ((extract<7:0>(v5052) + (((((~(v4884) & ~(v4888)) == 1) ? 0x1 : 0x0) & ((v5124 == 1) ? 0x1 : 0x0)) | (((~(v5102) & ~(v5106)) == 1) ? 0x1 : 0x0))) - (((((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0) & ((v5207 == 1) ? 0x1 : 0x0)) | (((~(v5194) & ~(v5198)) == 1) ? 0x1 : 0x0)))
  t687 = zext<?>(v5267)
  t688 = (v5268 << 0x1a)
  t689 = (v5259 | v5271)
  t690 = (0x56 - v5279)
  t691 = extract<31:24>(v5279)
  t692 = extract<23:16>(v5279)
  t693 = extract<15:8>(v5279)
  t694 = extract<31:0>(v5392)
  t695 = extract<31:0>(v5421)
  t696 = extract<31:0>(v5432)
  t697 = ((((v5318 >> 0x3) + 0x2) & 0x7) - 0x2)
  t698 = ((((v5318 >> 0x3) + 0x2) & 0x7) - ((((v5318 >> 0x3) + 0x2) + ((v5318 >> 0x2) & 0x4)) & 0x7))
  t699 = extract<31:0>(v5827)
  t700 = extract<31:0>(v5891)
  t701 = extract<31:0>(v5965)
  t702 = extract<63:56>(v5995)
  t703 = extract<55:48>(v5995)
  t704 = extract<47:40>(v5995)
  t705 = extract<39:32>(v5995)
  t706 = extract<31:24>(v5995)
  t707 = extract<23:16>(v5995)
  t708 = extract<15:8>(v5995)
  t709 = extract<63:56>(v6035)
  t710 = extract<55:48>(v6035)
  t711 = extract<47:40>(v6035)
  t712 = extract<39:32>(v6035)
  t713 = extract<31:24>(v6035)
  t714 = extract<23:16>(v6035)
  t715 = extract<15:8>(v6035)
  t716 = ~(extract<7:0>(v6107))
  t717 = zext<?>(v6111)
  t718 = extract<31:0>(v6177)
  t719 = extract<63:56>(v6225)
  t720 = extract<55:48>(v6225)
  t721 = extract<47:40>(v6225)
  t722 = extract<39:32>(v6225)
  t723 = extract<31:24>(v6225)
  t724 = extract<23:16>(v6225)
  t725 = extract<15:8>(v6225)
  t726 = (extract<31:0>(v6245) & extract<31:0>(v6158))
  t727 = extract<63:56>(v6248)
  t728 = extract<55:48>(v6248)
  t729 = extract<47:40>(v6248)
  t730 = extract<39:32>(v6248)
  t731 = extract<31:24>(v6247)
  t732 = extract<23:16>(v6247)
  t733 = extract<15:8>(v6247)
  t734 = extract<63:56>(v6484)
  t735 = extract<55:48>(v6484)
  t736 = extract<47:40>(v6484)
  t737 = extract<39:32>(v6484)
  t738 = extract<63:56>(v6508)
  t739 = extract<55:48>(v6508)
  t740 = extract<47:40>(v6508)
  t741 = extract<39:32>(v6508)
  t742 = extract<31:24>(v6508)
  t743 = extract<23:16>(v6508)
  t744 = extract<15:8>(v6508)
  t745 = extract<63:56>(v6559)
  t746 = extract<55:48>(v6559)
  t747 = extract<47:40>(v6559)
  t748 = extract<39:32>(v6559)
  t749 = extract<31:24>(v6559)
  t750 = extract<23:16>(v6559)
  t751 = extract<15:8>(v6559)
  t752 = extract<31:0>(v6787)
  t753 = extract<31:0>(v6844)
  t754 = extract<31:0>(v7016)
  t755 = extract<63:56>(v7064)
  t756 = extract<55:48>(v7064)
  t757 = extract<47:40>(v7064)
  t758 = extract<39:32>(v7064)
  t759 = extract<31:24>(v7064)
  t760 = extract<23:16>(v7064)
  t761 = extract<15:8>(v7064)
  t762 = extract<31:0>(v7101)
  t763 = extract<63:56>(v7149)
  t764 = extract<55:48>(v7149)
  t765 = extract<47:40>(v7149)
  t766 = extract<39:32>(v7149)
  t767 = extract<31:24>(v7149)
  t768 = extract<23:16>(v7149)
  t769 = extract<15:8>(v7149)
  t770 = extract<31:0>(v7218)
  t771 = extract<31:0>(v7374)
  t772 = extract<31:0>(v7448)
  t773 = (v7526 - v7533)
  t774 = extract<31:0>(v7569)
  t775 = (v7615 - v7622)
  t776 = extract<31:0>(v7658)
  t777 = (v7714 - v7721)
  t778 = extract<31:0>(v7757)
  t779 = (extract<31:0>(v7738) & extract<31:0>(v7639))
  t780 = extract<63:56>(v7811)
  t781 = extract<55:48>(v7811)
  t782 = extract<47:40>(v7811)
  t783 = extract<39:32>(v7811)
  t784 = extract<31:24>(v7811)
  t785 = extract<23:16>(v7811)
  t786 = extract<15:8>(v7811)
  t787 = extract<63:56>(v7929)
  t788 = extract<55:48>(v7929)
  t789 = extract<47:40>(v7929)
  t790 = extract<39:32>(v7929)
  t791 = extract<31:24>(v7929)
  t792 = extract<23:16>(v7929)
  t793 = extract<15:8>(v7929)
  t794 = (extract<31:0>(v8016) & extract<31:0>(v8014))
  t795 = extract<63:56>(v8026)
  t796 = extract<55:48>(v8026)
  t797 = extract<47:40>(v8026)
  t798 = extract<39:32>(v8026)
  t799 = extract<31:24>(v8026)
  t800 = extract<23:16>(v8026)
  t801 = extract<15:8>(v8026)
  t802 = extract<63:56>(v8094)
  t803 = extract<55:48>(v8094)
  t804 = extract<47:40>(v8094)
  t805 = extract<39:32>(v8094)
  t806 = extract<31:24>(v8094)
  t807 = extract<23:16>(v8094)
  t808 = extract<15:8>(v8094)
  t809 = extract<63:56>(v8243)
  t810 = extract<55:48>(v8243)
  t811 = extract<47:40>(v8243)
  t812 = extract<39:32>(v8243)
  t813 = extract<31:24>(v8243)
  t814 = extract<23:16>(v8243)
  t815 = extract<15:8>(v8243)
  t816 = extract<63:56>(v8414)
  t817 = extract<55:48>(v8414)
  t818 = extract<47:40>(v8414)
  t819 = extract<39:32>(v8414)
  t820 = extract<31:24>(v8414)
  t821 = extract<23:16>(v8414)
  t822 = extract<15:8>(v8414)
  t823 = extract<63:56>(v8550)
  t824 = extract<55:48>(v8550)
  t825 = extract<47:40>(v8550)
  t826 = extract<39:32>(v8550)
  t827 = extract<31:24>(v8550)
  t828 = extract<23:16>(v8550)
  t829 = extract<15:8>(v8550)
  t830 = extract<63:56>(v8720)
  t831 = extract<55:48>(v8720)
  t832 = extract<47:40>(v8720)
  t833 = extract<39:32>(v8720)
  t834 = extract<31:24>(v8720)
  t835 = extract<23:16>(v8720)
  t836 = extract<15:8>(v8720)
  t837 = ((v9003 == 0) ? 0x1 : 0x0)
  t838 = zext<?>(v9014)
  t839 = extract<31:0>(v9093)
  t840 = extract<31:0>(v8971)
  t841 = (extract<31:0>(v8971) >> 0x5)
  t842 = (((0x1f + extract<7:0>(v8971)) & 0x1f) - (extract<7:0>(v8971) & 0x1f))
  t843 = (((0x1f + extract<7:0>(v8971)) & 0x1f) - (((0x1f + extract<7:0>(v8971)) - (0x1f & extract<7:0>(v8971))) & 0x1f))
  t844 = (((((extract<7:0>(v9145) - 0x1) + zext<?>(v9230)) - (extract<7:0>(v9145) + zext<?>(v9253))) << 0x5) | (((0x1f + extract<7:0>(v8971)) - (0x1f & extract<7:0>(v8971))) & 0x1f))
  t845 = zext<?>(v9290)
  t846 = extract<63:56>(v9481)
  t847 = extract<55:48>(v9481)
  t848 = extract<47:40>(v9481)
  t849 = extract<39:32>(v9481)
  t850 = extract<31:24>(v9481)
  t851 = extract<23:16>(v9481)
  t852 = extract<15:8>(v9481)
  t853 = extract<63:56>(v9494)
  t854 = extract<55:48>(v9494)
  t855 = extract<47:40>(v9494)
  t856 = extract<39:32>(v9494)
  t857 = extract<31:24>(v9494)
  t858 = extract<23:16>(v9494)
  t859 = extract<15:8>(v9494)
  t860 = extract<63:56>(v9507)
  t861 = extract<55:48>(v9507)
  t862 = extract<47:40>(v9507)
  t863 = extract<39:32>(v9507)
  t864 = extract<31:24>(v9507)
  t865 = extract<23:16>(v9507)
  t866 = extract<15:8>(v9507)
  t867 = extract<63:56>(v9520)
  t868 = extract<55:48>(v9520)
  t869 = extract<47:40>(v9520)
  t870 = extract<39:32>(v9520)
  t871 = extract<31:24>(v9520)
  t872 = extract<23:16>(v9520)
  t873 = extract<15:8>(v9520)
  t874 = extract<63:56>(v9533)
  t875 = extract<55:48>(v9533)
  t876 = extract<47:40>(v9533)
  t877 = extract<39:32>(v9533)
  t878 = extract<31:24>(v9533)
  t879 = extract<23:16>(v9533)
  t880 = extract<15:8>(v9533)
  t881 = extract<63:56>(v9546)
  t882 = extract<55:48>(v9546)
  t883 = extract<47:40>(v9546)
  t884 = extract<39:32>(v9546)
  t885 = extract<31:24>(v9546)
  t886 = extract<23:16>(v9546)
  t887 = extract<15:8>(v9546)
  t888 = extract<63:56>(v8812)
  t889 = extract<55:48>(v8812)
  t890 = extract<47:40>(v8812)
  t891 = extract<39:32>(v8812)
  t892 = extract<31:24>(v8812)
  t893 = extract<23:16>(v8812)
  t894 = extract<15:8>(v8812)
  t895 = extract<63:56>(v8960)
  t896 = extract<55:48>(v8960)
  t897 = extract<47:40>(v8960)
  t898 = extract<39:32>(v8960)
  t899 = extract<31:24>(v8960)
  t900 = extract<23:16>(v8960)
  t901 = extract<15:8>(v8960)
  t902 = extract<63:56>(v9063)
  t903 = extract<55:48>(v9063)
  t904 = extract<47:40>(v9063)
  t905 = extract<39:32>(v9063)
  t906 = extract<31:24>(v9063)
  t907 = extract<23:16>(v9063)
  t908 = extract<15:8>(v9063)
  t909 = extract<63:56>(v9905)
  t910 = extract<55:48>(v9905)
  t911 = extract<47:40>(v9905)
  t912 = extract<39:32>(v9905)
  t913 = extract<31:24>(v9905)
  t914 = extract<23:16>(v9905)
  t915 = extract<15:8>(v9905)
  t916 = extract<7:0>(v10363)
  t917 = (0x2 * extract<7:0>(v10363))
  t918 = (0x3 * extract<7:0>(v10363))
  t919 = (0x4 * extract<7:0>(v10363))
  t920 = (0x5 * extract<7:0>(v10363))
  t921 = (0x6 * extract<7:0>(v10363))
  t922 = (0x7 * extract<7:0>(v10363))
  t923 = (0x8 * extract<7:0>(v10363))
  t924 = (0x9 * extract<7:0>(v10363))
  t925 = (0xa * extract<7:0>(v10363))
  t926 = (0xb * extract<7:0>(v10363))
  t927 = (0xc * extract<7:0>(v10363))
  t928 = (0xd * extract<7:0>(v10363))
  t929 = (0xe * extract<7:0>(v10363))
  t930 = (0xf * extract<7:0>(v10363))
  t931 = (0x10 * extract<7:0>(v10363))
  t932 = (0x11 * extract<7:0>(v10363))
  t933 = (0x12 * extract<7:0>(v10363))
  t934 = (0x13 * extract<7:0>(v10363))
  t935 = (0x14 * extract<7:0>(v10363))
  t936 = (0x15 * extract<7:0>(v10363))
  t937 = (0x16 * extract<7:0>(v10363))
  t938 = (0x17 * extract<7:0>(v10363))
  t939 = (0x18 * extract<7:0>(v10363))
  t940 = (0x19 * extract<7:0>(v10363))
  t941 = (0x1a * extract<7:0>(v10363))
  t942 = (0x1b * extract<7:0>(v10363))
  t943 = (0x1c * extract<7:0>(v10363))
  t944 = (0x1d * extract<7:0>(v10363))
  t945 = (0x1e * extract<7:0>(v10363))
  t946 = (0x1f * extract<7:0>(v10363))
  t947 = (0x20 * extract<7:0>(v10363))
  t948 = (0x21 * extract<7:0>(v10363))
  t949 = (0x22 * extract<7:0>(v10363))
  t950 = (0x23 * extract<7:0>(v10363))
  t951 = (0x24 * extract<7:0>(v10363))
  t952 = (0x25 * extract<7:0>(v10363))
  t953 = (0x26 * extract<7:0>(v10363))
  t954 = (0x27 * extract<7:0>(v10363))
  t955 = (0x28 * extract<7:0>(v10363))
  t956 = (0x29 * extract<7:0>(v10363))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180868285: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c3742e: mov rbp, rsp
    rbp = v2770;

    // 0x180c37438: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180c37440: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180c37448: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x180c3746b: imul rdx, rax
    rdx = t1;

    // 0x180c37473: mov rdx, rax
    rdx = v2792;

    // 0x180c37491: mov r10, r8
    r10 = v2865;

    // 0x180c374c4: mov r9, r8
    r9 = v2927;

    // 0x180c374d8: imul rax, rdx
    rax = t2;

    // 0x180c374f7: add rax, rcx
    rax = t3;

    // 0x180c374fa: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c37515: mov rsi, rcx
    rsi = v3000;

    // 0x180c37544: add rdx, rcx
    rdx = v3059;

    // 0x180c37547: or r9, r10
    r9 = v2929;

    // 0x180c37555: sub rax, rdi
    rax = t4;

    // 0x180c37558: imul rax, r9
    rax = v3106;

    // 0x180c37577: mov rdi, rdx
    rdi = v3069;

    // 0x180c37665: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180c37670: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180c37679: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c37685: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c37691: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180c3769d: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180c376ac: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180c376bb: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2247;

    // 0x180c376d2: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180c376e1: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c376f0: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c3770e: mov r11, qword ptr [rbp - 0x40]
    r11 = v2820;

    // 0x180c37712: lea rcx, [rsi + r11]
    rcx = t5;

    // 0x180c37723: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2796;

    // 0x180c37752: mov rdi, r11
    rdi = v3708;

    // 0x180c37755: xor rdi, rax
    rdi = t6;

    // 0x180c37758: imul rdi, rax
    rdi = t7;

    // 0x180c3775c: mov rdx, rdi
    rdx = v3777;

    // 0x180c3775f: shr rdx, 0x3c
    rdx = t8;

    // 0x180c37765: mov r14, rsi
    r14 = v3718;

    // 0x180c3776e: mov rsi, rdi
    rsi = v3777;

    // 0x180c37773: shr rsi, cl
    rsi = t9;

    // 0x180c37776: mov ecx, edx
    rcx = t10;

    // 0x180c37778: shr rsi, cl
    rsi = t11;

    // 0x180c3777b: xor rsi, rdi
    rsi = t12;

    // 0x180c37788: mov r8, r11
    r8 = v3708;

    // 0x180c3778b: xor r8, rdi
    r8 = t13;

    // 0x180c3778e: imul r8, rdi
    r8 = t14;

    // 0x180c37792: mov rdx, r8
    rdx = v3848;

    // 0x180c37795: shr rdx, 0x3c
    rdx = t15;

    // 0x180c37799: mov r9, r8
    r9 = v3848;

    // 0x180c3779e: shr r9, cl
    r9 = t16;

    // 0x180c377a1: mov ecx, edx
    rcx = t17;

    // 0x180c377a3: shr r9, cl
    r9 = t18;

    // 0x180c377a6: imul rsi, rax
    rsi = t19;

    // 0x180c377aa: xor r9, r8
    r9 = t20;

    // 0x180c377ad: imul r9, rdi
    r9 = t21;

    // 0x180c377b1: mov rax, r13
    rax = v3727;

    // 0x180c377bb: mov r13, rax
    r13 = v3901;

    // 0x180c377c2: xor r9, rsi
    r9 = t22;

    // 0x180c377d6: setne dl
    rdx = t23;

    // 0x180c377e0: sete al
    rax = t24;

    // 0x180c377ed: mov r8, r11
    r8 = v3708;

    // 0x180c377f0: xor r8, rdi
    r8 = t25;

    // 0x180c377f3: imul r8, rdi
    r8 = t26;

    // 0x180c377f7: mov rdx, r8
    rdx = v3979;

    // 0x180c377fa: shr rdx, 0x3c
    rdx = t27;

    // 0x180c377fe: mov r9, r8
    r9 = v3979;

    // 0x180c37806: shr r9, cl
    r9 = t28;

    // 0x180c37809: mov ecx, edx
    rcx = t29;

    // 0x180c3780b: shr r9, cl
    r9 = t30;

    // 0x180c3780e: xor r9, r8
    r9 = t31;

    // 0x180c37811: imul r9, rdi
    r9 = t32;

    // 0x180c37815: xor r9, rsi
    r9 = t33;

    // 0x180c3782e: setne dl
    rdx = t34;

    // 0x180c3783d: sete cl
    rcx = t35;

    // 0x180c37840: and ecx, eax
    rcx = t36;

    // 0x180c37842: mov r9d, ecx
    r9 = t36;

    // 0x180c37855: mov rdi, r11
    rdi = v3708;

    // 0x180c37858: xor rdi, rax
    rdi = t37;

    // 0x180c3785b: imul rdi, rax
    rdi = t38;

    // 0x180c3785f: mov rdx, rdi
    rdx = v4108;

    // 0x180c37862: shr rdx, 0x3c
    rdx = t39;

    // 0x180c37866: mov r8, rdi
    r8 = v4108;

    // 0x180c3786b: shr r8, cl
    r8 = t40;

    // 0x180c3786e: mov ecx, edx
    rcx = t41;

    // 0x180c37870: shr r8, cl
    r8 = t42;

    // 0x180c37873: xor r8, rdi
    r8 = t43;

    // 0x180c37876: imul r8, rax
    r8 = t44;

    // 0x180c3787a: xor r8, rsi
    r8 = t45;

    // 0x180c3788e: setne cl
    rcx = t46;

    // 0x180c37898: sete dl
    rdx = t47;

    // 0x180c378bb: mov eax, r9d
    rax = t36;

    // 0x180c378be: and eax, edx
    rax = t48;

    // 0x180c378c7: imul r10, rax
    r10 = t49;

    // 0x180c378cb: add r10, r13
    r10 = t50;

    // 0x180c378d7: add r10, rax
    r10 = v4262;

    // 0x180c378da: sub r15, r10
    r15 = t51;

    // 0x180c378dd: mov r9, r10
    r9 = v4264;

    // 0x180c378e0: add rbx, r15
    rbx = t52;

    // 0x180c378e3: mov r10, qword ptr [rbp - 0x50]
    r10 = v2865;

    // 0x180c378f0: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3563;

    // 0x180c378f4: mov edx, esi
    rdx = t53;

    // 0x180c378f6: and edx, ecx
    rdx = t54;

    // 0x180c378f8: lea eax, [rsi + 0x25ec]
    rax = t55;

    // 0x180c378fe: and eax, ecx
    rax = t56;

    // 0x180c37900: mov rdi, rsi
    rdi = v4298;

    // 0x180c37903: shr rdi, 0x1e
    rdi = t57;

    // 0x180c37907: mov r8d, edi
    r8 = t58;

    // 0x180c3790a: and r8d, ecx
    r8 = t59;

    // 0x180c3790f: adc edi, 0
    rdi = t60;

    // 0x180c37912: and ecx, edi
    rcx = t61;

    // 0x180c37914: shl rdi, 0x1e
    rdi = t62;

    // 0x180c37918: or rax, rdi
    rax = t63;

    // 0x180c3791b: mov rdx, rsi
    rdx = v4298;

    // 0x180c3791e: shr rdx, 0x3c
    rdx = t64;

    // 0x180c37925: adc dl, 0
    rdx = t65;

    // 0x180c37932: and rcx, rax
    rcx = t66;

    // 0x180c37935: movzx eax, dl
    rax = t67;

    // 0x180c37938: shl rax, 0x3c
    rax = t68;

    // 0x180c3793c: sub rcx, r9
    rcx = t69;

    // 0x180c3793f: mov r15, r9
    r15 = v4280;

    // 0x180c37949: add rcx, rax
    rcx = t70;

    // 0x180c3795a: mov r8, r11
    r8 = v3708;

    // 0x180c3795d: xor r8, rax
    r8 = t71;

    // 0x180c37960: imul r8, rax
    r8 = t72;

    // 0x180c37964: mov rdx, r8
    rdx = v4477;

    // 0x180c37967: shr rdx, 0x3c
    rdx = t73;

    // 0x180c3796b: mov rdi, r8
    rdi = v4477;

    // 0x180c37975: shr rdi, cl
    rdi = t74;

    // 0x180c37978: mov ecx, edx
    rcx = t75;

    // 0x180c3797a: shr rdi, cl
    rdi = t76;

    // 0x180c3797d: xor rdi, r8
    rdi = t77;

    // 0x180c37980: imul rdi, rax
    rdi = t78;

    // 0x180c3798e: xor r11, rax
    r11 = t79;

    // 0x180c37991: imul r11, rax
    r11 = t80;

    // 0x180c37995: mov rdx, r11
    rdx = v4533;

    // 0x180c37998: shr rdx, 0x3c
    rdx = t81;

    // 0x180c3799c: mov r9, r11
    r9 = v4533;

    // 0x180c379a2: shr r9, cl
    r9 = t82;

    // 0x180c379a5: mov ecx, edx
    rcx = t83;

    // 0x180c379a7: shr r9, cl
    r9 = t84;

    // 0x180c379aa: xor r9, r11
    r9 = t85;

    // 0x180c379ad: imul r9, rax
    r9 = t86;

    // 0x180c379b1: mov eax, r9d
    rax = t87;

    // 0x180c379b4: xor eax, edi
    rax = t88;

    // 0x180c379b6: xor r9, rdi
    r9 = t89;

    // 0x180c379c3: xor rdx, r9
    rdx = t90;

    // 0x180c379d0: add rcx, rdx
    rcx = t91;

    // 0x180c379d3: mov rdx, rcx
    rdx = v4607;

    // 0x180c379db: and rdx, rsi
    rdx = t92;

    // 0x180c379e3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3039;

    // 0x180c379eb: shr rcx, 0x13
    rcx = t93;

    // 0x180c379ef: and rcx, rsi
    rcx = t94;

    // 0x180c379f7: add rcx, rdi
    rcx = v4632;

    // 0x180c379fe: add rcx, rdx
    rcx = v4626;

    // 0x180c37a05: xor eax, 0x88f88ef9
    rax = t95;

    // 0x180c37a0a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2796;

    // 0x180c37a12: lea esi, [rcx + rax]
    rsi = t95;

    // 0x180c37a15: add esi, 0x9dc497ab
    rsi = t96;

    // 0x180c37a1b: mov edx, esi
    rdx = t96;

    // 0x180c37a1d: lea edi, [rsi + r15]
    rdi = t97;

    // 0x180c37a21: and esi, r15d
    rsi = t98;

    // 0x180c37a2c: lea esi, [r8 + rsi*2]
    rsi = t99;

    // 0x180c37a30: mov r11d, edi
    r11 = t97;

    // 0x180c37a33: sub edi, esi
    rdi = t100;

    // 0x180c37a35: mov rsi, qword ptr [rbp - 8]
    rsi = v4447;

    // 0x180c37a41: add eax, 0x9dc497ab
    rax = t101;

    // 0x180c37a46: mov ebx, eax
    rbx = t101;

    // 0x180c37a48: mov esi, eax
    rsi = t101;

    // 0x180c37a52: and ebx, eax
    rbx = t102;

    // 0x180c37a54: and edx, eax
    rdx = t103;

    // 0x180c37a56: and r11d, eax
    r11 = t104;

    // 0x180c37a59: and edi, eax
    rdi = t105;

    // 0x180c37a68: mov eax, esi
    rax = t101;

    // 0x180c37a6a: shr eax, 0xd
    rax = t106;

    // 0x180c37a6d: mov esi, eax
    rsi = t106;

    // 0x180c37a6f: and esi, r13d
    rsi = t107;

    // 0x180c37a8a: seta bl
    rbx = t108;

    // 0x180c37a90: add eax, esi
    rax = t106;

    // 0x180c37a99: shr edx, 0xc
    rdx = t109;

    // 0x180c37a9c: lea r8d, [rdx + rax*2]
    r8 = t110;

    // 0x180c37aa3: lea r10d, [rax + r9]
    r10 = t106;

    // 0x180c37aa7: add r10d, ebx
    r10 = t111;

    // 0x180c37ab1: mov r12d, r10d
    r12 = t111;

    // 0x180c37ab4: and r12d, r13d
    r12 = t112;

    // 0x180c37ab7: and eax, r13d
    rax = t113;

    // 0x180c37ac0: seta dl
    rdx = t114;

    // 0x180c37ac3: add r8d, edx
    r8 = t115;

    // 0x180c37ac6: sub r10d, r8d
    r10 = t116;

    // 0x180c37ac9: and r13d, r10d
    r13 = t117;

    // 0x180c37acc: shl r10d, 0xd
    r10 = t118;

    // 0x180c37ad0: or r10d, edi
    r10 = t119;

    // 0x180c37adc: mov edi, dword ptr [rbp - 0x20]
    rdi = t101;

    // 0x180c37adf: shr edi, 0x1a
    rdi = t120;

    // 0x180c37aea: seta r11b
    r11 = t121;

    // 0x180c37b02: seta sil
    rsi = t122;

    // 0x180c37b06: add r9d, ebx
    r9 = t123;

    // 0x180c37b10: sete r9b
    r9 = t124;

    // 0x180c37b14: add cl, dil
    rcx = t125;

    // 0x180c37b17: add cl, r14b
    rcx = t125;

    // 0x180c37b1a: shr eax, 0xc
    rax = t126;

    // 0x180c37b1d: lea r11d, [rcx + rcx]
    r11 = t127;

    // 0x180c37b21: or al, r11b
    rax = t128;

    // 0x180c37b2b: and al, r11b
    rax = t129;

    // 0x180c37b2e: and bl, r9b
    rbx = t130;

    // 0x180c37b31: or bl, sil
    rbx = t131;

    // 0x180c37b38: seta sil
    rsi = t132;

    // 0x180c37b43: sete r8b
    r8 = t133;

    // 0x180c37b47: and dl, r8b
    rdx = t134;

    // 0x180c37b4a: or dl, sil
    rdx = t135;

    // 0x180c37b4d: add dl, al
    rdx = t135;

    // 0x180c37b4f: add cl, byte ptr [rbp - 0x18]
    rcx = t125;

    // 0x180c37b52: add cl, bl
    rcx = t136;

    // 0x180c37b54: sub cl, dl
    rcx = t137;

    // 0x180c37b5b: and r10d, eax
    r10 = t138;

    // 0x180c37b5e: movzx eax, cl
    rax = t139;

    // 0x180c37b61: shl eax, 0x1a
    rax = t140;

    // 0x180c37b64: or r10d, eax
    r10 = t141;

    // 0x180c37b67: sub r15d, r10d
    r15 = t142;

    // 0x180c37b6a: mov r11, qword ptr [rbp - 0x50]
    r11 = v2865;

    // 0x180c37b72: add r15d, r10d
    r15 = t141;

    // 0x180c37b75: mov rax, qword ptr [rbp - 8]
    rax = v4742;

    // 0x180c37b79: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4280;

    // 0x180c37b8e: mov r10, qword ptr [rbp - 0x10]
    r10 = v2796;

    // 0x180c37b95: mov r14, qword ptr [rbp - 0x60]
    r14 = v3729;

    // 0x180c37ba9: mov r13, qword ptr [rbp - 0x90]
    r13 = v4228;

    // 0x180c37bb0: imul rax, r13
    rax = t143;

    // 0x180c37bb8: mov rcx, r9
    rcx = v5358;

    // 0x180c37bc5: sub rcx, rax
    rcx = t144;

    // 0x180c37bc8: imul rcx, qword ptr [rbp - 0x68]
    rcx = v5372;

    // 0x180c37bcd: add rax, r12
    rax = t145;

    // 0x180c37bd0: mov dl, byte ptr [rcx + rax]
    rdx = t146;

    // 0x180c37bd3: mov ebx, edx
    rbx = t147;

    // 0x180c37bd5: shr bl, 3
    rbx = t148;

    // 0x180c37bd8: mov esi, edx
    rsi = t149;

    // 0x180c37bda: shr sil, 2
    rsi = t150;

    // 0x180c37bde: and sil, 4
    rsi = t151;

    // 0x180c37be2: add bl, 2
    rbx = t152;

    // 0x180c37be5: mov edi, ebx
    rdi = t153;

    // 0x180c37be7: add bl, sil
    rbx = t154;

    // 0x180c37bea: mov esi, ebx
    rsi = t155;

    // 0x180c37bec: shl bl, 3
    rbx = t156;

    // 0x180c37bef: mov r8d, edx
    r8 = t157;

    // 0x180c37bf2: and r8b, 7
    r8 = t158;

    // 0x180c37bf6: or r8b, bl
    r8 = t159;

    // 0x180c37bf9: and dil, 7
    rdi = t160;

    // 0x180c37bfd: and sil, 7
    rsi = t161;

    // 0x180c37c01: shr dl, 6
    rdx = t162;

    // 0x180c37c08: adc dl, 0
    rdx = t163;

    // 0x180c37c0e: sbb dl, 0
    rdx = t164;

    // 0x180c37c11: shl dl, 6
    rdx = t165;

    // 0x180c37c14: and r8b, 0x3f
    r8 = t166;

    // 0x180c37c18: or r8b, dl
    r8 = t167;

    // 0x180c37c40: mov r8, r10
    r8 = v5323;

    // 0x180c37c43: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x180c37c4a: mov r10, r9
    r10 = v5358;

    // 0x180c37c5d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3589;

    // 0x180c37c74: mov r12, r8
    r12 = v5573;

    // 0x180c37ca4: imul rsi, r13
    rsi = t168;

    // 0x180c37ca8: imul rdi, r13
    rdi = t169;

    // 0x180c37cac: imul rdx, r15
    rdx = v5597;

    // 0x180c37cb0: mov r8, qword ptr [rbp - 0x48]
    r8 = v3901;

    // 0x180c37cb4: add rdi, r8
    rdi = t170;

    // 0x180c37cba: add rsi, r8
    rsi = t171;

    // 0x180c37cbd: mov rax, qword ptr [rbp - 0x38]
    rax = v2897;

    // 0x180c37cc5: add rsi, rdx
    rsi = v5679;

    // 0x180c37cd7: mov r14, r11
    r14 = v5296;

    // 0x180c37cf6: add r10, rdi
    r10 = v5585;

    // 0x180c37d00: sub r8, rdi
    r8 = v5769;

    // 0x180c37d0d: mov r13, qword ptr [rbp - 0x58]
    r13 = v3563;

    // 0x180c37d11: mov r10, r13
    r10 = v5810;

    // 0x180c37d14: xor r10, r9
    r10 = t172;

    // 0x180c37d17: imul r10, r9
    r10 = t173;

    // 0x180c37d1b: mov rsi, r10
    rsi = v5821;

    // 0x180c37d1e: shr rsi, 0x3c
    rsi = t174;

    // 0x180c37d28: mov rdi, r10
    rdi = v5821;

    // 0x180c37d2d: shr rdi, cl
    rdi = t175;

    // 0x180c37d30: mov ecx, esi
    rcx = t176;

    // 0x180c37d32: shr rdi, cl
    rdi = t177;

    // 0x180c37d4c: mov rbx, r13
    rbx = v5810;

    // 0x180c37d4f: xor rbx, r11
    rbx = t178;

    // 0x180c37d52: imul rbx, r11
    rbx = t179;

    // 0x180c37d56: mov rsi, rbx
    rsi = v5885;

    // 0x180c37d59: shr rsi, 0x3c
    rsi = t180;

    // 0x180c37d5d: mov r8, rbx
    r8 = v5885;

    // 0x180c37d62: shr r8, cl
    r8 = t181;

    // 0x180c37d65: mov ecx, esi
    rcx = t182;

    // 0x180c37d67: shr r8, cl
    r8 = t183;

    // 0x180c37d6a: xor rdi, r10
    rdi = t184;

    // 0x180c37d6d: imul rdi, r9
    rdi = t185;

    // 0x180c37d71: xor r8, rbx
    r8 = t186;

    // 0x180c37d74: imul r8, r11
    r8 = t187;

    // 0x180c37d78: xor r8, rdi
    r8 = t188;

    // 0x180c37d85: mov r10, r13
    r10 = v5810;

    // 0x180c37d88: xor r10, r9
    r10 = t189;

    // 0x180c37d8b: imul r10, r9
    r10 = t190;

    // 0x180c37d8f: mov rsi, r10
    rsi = v5959;

    // 0x180c37d92: shr rsi, 0x3c
    rsi = t191;

    // 0x180c37d96: mov r11, r10
    r11 = v5959;

    // 0x180c37d9b: shr r11, cl
    r11 = t192;

    // 0x180c37d9e: mov ecx, esi
    rcx = t193;

    // 0x180c37da0: shr r11, cl
    r11 = t194;

    // 0x180c37dad: xor rcx, r8
    rcx = t195;

    // 0x180c37db0: mov rsi, rcx
    rsi = v5995;

    // 0x180c37dba: xor r11, r10
    r11 = t196;

    // 0x180c37dbd: imul r11, r9
    r11 = t197;

    // 0x180c37dc1: xor r11, rdi
    r11 = t198;

    // 0x180c37dce: xor rcx, r11
    rcx = t199;

    // 0x180c37dd1: mov r8, rcx
    r8 = v6035;

    // 0x180c37ddb: mov rcx, r14
    rcx = v5745;

    // 0x180c37de9: mov rax, qword ptr [rbp - 0xc8]
    rax = v3656;

    // 0x180c37df0: mov r14, qword ptr [rbp - 0x68]
    r14 = v5747;

    // 0x180c37df4: sub rax, r14
    rax = v6072;

    // 0x180c37dfb: add rax, r14
    rax = v6074;

    // 0x180c37e05: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3669;

    // 0x180c37e0c: not cl
    rcx = t200;

    // 0x180c37e0e: movzx ecx, cl
    rcx = t201;

    // 0x180c37e17: mov rax, rcx
    rax = v6122;

    // 0x180c37e23: mov rcx, r8
    rcx = v6042;

    // 0x180c37e26: or rcx, rsi
    rcx = t202;

    // 0x180c37e29: sete bl
    rbx = t203;

    // 0x180c37e36: mov r9, r13
    r9 = v5810;

    // 0x180c37e39: xor r9, r8
    r9 = t204;

    // 0x180c37e3c: imul r9, r8
    r9 = t205;

    // 0x180c37e40: mov rsi, r9
    rsi = v6171;

    // 0x180c37e43: shr rsi, 0x3c
    rsi = t206;

    // 0x180c37e47: mov r10, r9
    r10 = v6171;

    // 0x180c37e4c: shr r10, cl
    r10 = t207;

    // 0x180c37e4f: mov ecx, esi
    rcx = t208;

    // 0x180c37e51: shr r10, cl
    r10 = t209;

    // 0x180c37e54: xor r10, r9
    r10 = t210;

    // 0x180c37e57: imul r10, r8
    r10 = t211;

    // 0x180c37e5b: xor r10, rdi
    r10 = t212;

    // 0x180c37e68: xor rcx, r10
    rcx = t213;

    // 0x180c37e77: sete cl
    rcx = t214;

    // 0x180c37e7a: and ecx, ebx
    rcx = t215;

    // 0x180c37e7c: mov rbx, rcx
    rbx = v6248;

    // 0x180c37e90: mov r8, r14
    r8 = v6074;

    // 0x180c37e93: xor r8, rdi
    r8 = v6268;

    // 0x180c37e9a: mov rsi, r8
    rsi = v6279;

    // 0x180c37eaa: mov r9, r8
    r9 = v6279;

    // 0x180c37ec8: mov r10, r14
    r10 = v6074;

    // 0x180c37ecb: xor r10, r8
    r10 = v6340;

    // 0x180c37ed2: mov rsi, r10
    rsi = v6351;

    // 0x180c37ed9: mov rdi, r10
    rdi = v6351;

    // 0x180c37f07: mov r10, r14
    r10 = v6074;

    // 0x180c37f0a: xor r10, r9
    r10 = v6411;

    // 0x180c37f11: mov rsi, r10
    rsi = v6422;

    // 0x180c37f18: mov r11, r10
    r11 = v6422;

    // 0x180c37f3c: mov r11, rbx
    r11 = v6255;

    // 0x180c37f3f: or r11, rax
    r11 = v6482;

    // 0x180c37f5a: imul rax, r11
    rax = t216;

    // 0x180c37f76: imul r11, r10
    r11 = t217;

    // 0x180c37f84: add rax, r11
    rax = t218;

    // 0x180c37f87: imul rax, r9
    rax = v6551;

    // 0x180c37f8b: mov r12, rax
    r12 = v6559;

    // 0x180c37f98: sete bl
    rbx = t219;

    // 0x180c37fa5: mov r9, r14
    r9 = v6074;

    // 0x180c37fa8: xor r9, r8
    r9 = v6585;

    // 0x180c37faf: mov rsi, r9
    rsi = v6596;

    // 0x180c37fb6: mov r10, r9
    r10 = v6596;

    // 0x180c37ffc: mov r9, r14
    r9 = v6074;

    // 0x180c37fff: xor r9, rax
    r9 = v6688;

    // 0x180c38006: mov rsi, r9
    rsi = v6699;

    // 0x180c3800d: mov r8, r9
    r8 = v6699;

    // 0x180c38024: sub r11, r12
    r11 = t220;

    // 0x180c38031: add rbx, r11
    rbx = t221;

    // 0x180c3803e: mov r10, qword ptr [rbp - 0x58]
    r10 = v3563;

    // 0x180c38042: mov rdi, r10
    rdi = v6770;

    // 0x180c38045: xor rdi, rsi
    rdi = t222;

    // 0x180c38048: imul rdi, rsi
    rdi = t223;

    // 0x180c3804c: mov rdx, rdi
    rdx = v6781;

    // 0x180c3804f: shr rdx, 0x3c
    rdx = t224;

    // 0x180c38053: mov rax, rdi
    rax = v6781;

    // 0x180c3805d: shr rax, cl
    rax = t225;

    // 0x180c38060: mov ecx, edx
    rcx = t226;

    // 0x180c38062: shr rax, cl
    rax = t227;

    // 0x180c38065: add rbx, r8
    rbx = t228;

    // 0x180c38072: mov r9, r10
    r9 = v6770;

    // 0x180c38075: mov r12, r10
    r12 = v6770;

    // 0x180c38078: xor r9, r8
    r9 = t229;

    // 0x180c3807b: imul r9, r8
    r9 = t230;

    // 0x180c3807f: mov rdx, r9
    rdx = v6838;

    // 0x180c38082: shr rdx, 0x3c
    rdx = t231;

    // 0x180c38086: mov r15, r9
    r15 = v6838;

    // 0x180c3808f: shr r15, cl
    r15 = t232;

    // 0x180c38092: mov ecx, edx
    rcx = t233;

    // 0x180c38094: shr r15, cl
    r15 = t234;

    // 0x180c38097: xor rax, rdi
    rax = t235;

    // 0x180c3809a: imul rax, rsi
    rax = t236;

    // 0x180c3809e: xor r15, r9
    r15 = t237;

    // 0x180c380a1: imul r15, r8
    r15 = t238;

    // 0x180c380a5: mov rdx, rbx
    rdx = v6817;

    // 0x180c380b3: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2897;

    // 0x180c380bc: sub r11, rdx
    r11 = v6750;

    // 0x180c380c9: add rdx, r11
    rdx = t239;

    // 0x180c380d7: mov r13, rdx
    r13 = v6955;

    // 0x180c380da: xor r15, rax
    r15 = t240;

    // 0x180c380e9: xor rsi, r15
    rsi = t241;

    // 0x180c380ec: sete cl
    rcx = t242;

    // 0x180c380fd: mov r15, r12
    r15 = v6829;

    // 0x180c38100: mov r8, r12
    r8 = v6829;

    // 0x180c38103: xor r8, rdi
    r8 = t243;

    // 0x180c38106: imul r8, rdi
    r8 = t244;

    // 0x180c3810a: mov rdx, r8
    rdx = v7010;

    // 0x180c3810d: shr rdx, 0x3c
    rdx = t245;

    // 0x180c38111: mov r9, r8
    r9 = v7010;

    // 0x180c38117: shr r9, cl
    r9 = t246;

    // 0x180c3811a: mov ecx, edx
    rcx = t247;

    // 0x180c3811c: shr r9, cl
    r9 = t248;

    // 0x180c3811f: xor r9, r8
    r9 = t249;

    // 0x180c38122: imul r9, rdi
    r9 = t250;

    // 0x180c38126: xor r9, rax
    r9 = t251;

    // 0x180c38133: xor rcx, r9
    rcx = t252;

    // 0x180c38136: mov r14, rcx
    r14 = v7064;

    // 0x180c3814a: mov r8, r12
    r8 = v6829;

    // 0x180c3814d: xor r8, rdi
    r8 = t253;

    // 0x180c38150: imul r8, rdi
    r8 = t254;

    // 0x180c38154: mov rdx, r8
    rdx = v7095;

    // 0x180c38157: shr rdx, 0x3c
    rdx = t255;

    // 0x180c3815b: mov r9, r8
    r9 = v7095;

    // 0x180c38161: shr r9, cl
    r9 = t256;

    // 0x180c38164: mov ecx, edx
    rcx = t257;

    // 0x180c38166: shr r9, cl
    r9 = t258;

    // 0x180c38169: xor r9, r8
    r9 = t259;

    // 0x180c3816c: imul r9, rdi
    r9 = t260;

    // 0x180c38170: xor r9, rax
    r9 = t261;

    // 0x180c3817d: xor rcx, r9
    rcx = t262;

    // 0x180c38187: or rsi, r14
    rsi = t263;

    // 0x180c3818c: or rsi, rcx
    rsi = t264;

    // 0x180c3818f: setne al
    rax = t265;

    // 0x180c38192: mov r8, rax
    r8 = v7188;

    // 0x180c38195: mov r9, rbx
    r9 = v6913;

    // 0x180c381a9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2820;

    // 0x180c381ad: xor rcx, rax
    rcx = t266;

    // 0x180c381b0: imul rcx, rax
    rcx = t267;

    // 0x180c381b4: mov rdx, rcx
    rdx = v7212;

    // 0x180c381b7: shr rdx, 0x3c
    rdx = t268;

    // 0x180c381bb: mov rsi, rcx
    rsi = v7212;

    // 0x180c381be: mov rdi, rcx
    rdi = v7212;

    // 0x180c381c4: shr rsi, cl
    rsi = t269;

    // 0x180c381c7: mov ecx, edx
    rcx = t270;

    // 0x180c381c9: shr rsi, cl
    rsi = t271;

    // 0x180c381cc: mov rcx, r9
    rcx = v7194;

    // 0x180c381dc: xor rsi, rdi
    rsi = t272;

    // 0x180c381df: imul rsi, rax
    rsi = t273;

    // 0x180c381e3: xor rsi, qword ptr [rbp - 0x98]
    rsi = t274;

    // 0x180c381ea: add rsi, r11
    rsi = t275;

    // 0x180c381f4: sub rsi, r13
    rsi = v7293;

    // 0x180c38201: add r12, rsi
    r12 = t276;

    // 0x180c38210: mov rdi, r11
    rdi = v6924;

    // 0x180c38213: sub rdi, rax
    rdi = v7347;

    // 0x180c38220: mov r13, r15
    r13 = v6999;

    // 0x180c38223: xor r13, rbx
    r13 = t277;

    // 0x180c38226: imul r13, rbx
    r13 = t278;

    // 0x180c3822a: mov rdx, r13
    rdx = v7368;

    // 0x180c3822d: shr rdx, 0x3c
    rdx = t279;

    // 0x180c38231: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2796;

    // 0x180c3823b: mov r9, r13
    r9 = v7368;

    // 0x180c38240: shr r9, cl
    r9 = t280;

    // 0x180c38243: mov ecx, edx
    rcx = t281;

    // 0x180c38245: shr r9, cl
    r9 = t282;

    // 0x180c38252: add r14, rdi
    r14 = t283;

    // 0x180c3825f: mov rdx, r15
    rdx = v6999;

    // 0x180c38262: xor rdx, r8
    rdx = t284;

    // 0x180c38265: imul rdx, r8
    rdx = t285;

    // 0x180c38269: mov r10, rdx
    r10 = v7442;

    // 0x180c3826c: shr r10, 0x3c
    r10 = t286;

    // 0x180c38270: mov rdi, rdx
    rdi = v7442;

    // 0x180c38275: shr rdi, cl
    rdi = t287;

    // 0x180c38278: mov ecx, r10d
    rcx = t288;

    // 0x180c3827b: shr rdi, cl
    rdi = t289;

    // 0x180c3827e: xor r9, r13
    r9 = t290;

    // 0x180c38281: imul r9, rbx
    r9 = t291;

    // 0x180c38285: xor rdi, rdx
    rdi = t292;

    // 0x180c38288: imul rdi, r8
    rdi = t293;

    // 0x180c3828c: mov r13, qword ptr [rbp - 0x50]
    r13 = v2865;

    // 0x180c382a1: xor r9, rdi
    r9 = t294;

    // 0x180c382b4: sete r8b
    r8 = t295;

    // 0x180c382c2: mov r10, r15
    r10 = v6999;

    // 0x180c382c5: xor r10, r9
    r10 = t296;

    // 0x180c382c8: imul r10, r9
    r10 = t297;

    // 0x180c382cc: mov rdx, r10
    rdx = v7563;

    // 0x180c382cf: shr rdx, 0x3c
    rdx = t298;

    // 0x180c382d3: mov rbx, r10
    rbx = v7563;

    // 0x180c382d8: shr rbx, cl
    rbx = t299;

    // 0x180c382db: mov ecx, edx
    rcx = t300;

    // 0x180c382dd: shr rbx, cl
    rbx = t301;

    // 0x180c382e3: xor rbx, r10
    rbx = t302;

    // 0x180c382e6: imul rbx, r9
    rbx = t303;

    // 0x180c382ea: xor rbx, rdi
    rbx = t304;

    // 0x180c382fd: sete r9b
    r9 = t305;

    // 0x180c3830b: mov r13, r15
    r13 = v6999;

    // 0x180c3830e: xor r13, r10
    r13 = t306;

    // 0x180c38311: imul r13, r10
    r13 = t307;

    // 0x180c38315: mov rdx, r13
    rdx = v7652;

    // 0x180c38318: shr rdx, 0x3c
    rdx = t308;

    // 0x180c3831c: mov rbx, r13
    rbx = v7652;

    // 0x180c38321: shr rbx, cl
    rbx = t309;

    // 0x180c38324: mov ecx, edx
    rcx = t310;

    // 0x180c38326: shr rbx, cl
    rbx = t311;

    // 0x180c38329: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5781;

    // 0x180c38330: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6057;

    // 0x180c38337: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6088;

    // 0x180c38342: xor rbx, r13
    rbx = t312;

    // 0x180c38345: imul rbx, r10
    rbx = t313;

    // 0x180c38349: xor rbx, rdi
    rbx = t314;

    // 0x180c3835c: sete r13b
    r13 = t315;

    // 0x180c3836a: mov rbx, r15
    rbx = v6999;

    // 0x180c3836d: xor rbx, rsi
    rbx = t316;

    // 0x180c38370: imul rbx, rsi
    rbx = t317;

    // 0x180c38374: mov rdx, rbx
    rdx = v7751;

    // 0x180c38377: shr rdx, 0x3c
    rdx = t318;

    // 0x180c3837b: mov r10, rbx
    r10 = v7751;

    // 0x180c38380: shr r10, cl
    r10 = t319;

    // 0x180c38383: mov ecx, edx
    rcx = t320;

    // 0x180c38385: shr r10, cl
    r10 = t321;

    // 0x180c38388: and r13d, r9d
    r13 = t322;

    // 0x180c3838e: xor r10, rbx
    r10 = t323;

    // 0x180c38391: imul r10, rsi
    r10 = t324;

    // 0x180c38395: xor r10, rdi
    r10 = t325;

    // 0x180c3839c: add r11, r10
    r11 = t326;

    // 0x180c3839f: sub r11, qword ptr [rbp - 0xe8]
    r11 = v7829;

    // 0x180c383a6: sub r11, r12
    r11 = v7837;

    // 0x180c383a9: sub r11, r14
    r11 = v7845;

    // 0x180c383b6: add rcx, r11
    rcx = t327;

    // 0x180c383b9: mov rax, qword ptr [rbp - 8]
    rax = v6508;

    // 0x180c383bd: add rax, qword ptr [rbp - 0xe0]
    rax = t328;

    // 0x180c383c4: add rax, qword ptr [rbp - 0x108]
    rax = t329;

    // 0x180c383cb: add rax, qword ptr [rbp - 0x100]
    rax = v7881;

    // 0x180c383d2: add rax, qword ptr [rbp - 0x28]
    rax = v7889;

    // 0x180c383d6: add rax, r14
    rax = v7897;

    // 0x180c383dd: mov r12, r13
    r12 = v7793;

    // 0x180c383ea: add rax, rdx
    rax = t330;

    // 0x180c383ed: add rax, rcx
    rax = v7921;

    // 0x180c383f4: mov rax, qword ptr [rbp - 0xa0]
    rax = v2927;

    // 0x180c383fb: mov r10, qword ptr [rbp - 0x38]
    r10 = v7509;

    // 0x180c383ff: or rax, r10
    rax = v7948;

    // 0x180c38402: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4063;

    // 0x180c38409: or rcx, rax
    rcx = t331;

    // 0x180c3840c: mov rax, qword ptr [rbp - 0x140]
    rax = v4184;

    // 0x180c38413: or rax, qword ptr [rbp - 0x150]
    rax = t332;

    // 0x180c3841a: or rax, rcx
    rax = t333;

    // 0x180c3841d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2950;

    // 0x180c38424: lea rdi, [rcx + r15]
    rdi = t334;

    // 0x180c38428: mov r13, qword ptr [rbp - 0x170]
    r13 = v2811;

    // 0x180c3842f: sub rdi, r13
    rdi = t335;

    // 0x180c38434: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7149;

    // 0x180c3843b: or rsi, qword ptr [rbp - 0xf8]
    rsi = t336;

    // 0x180c38442: sete dl
    rdx = t337;

    // 0x180c38445: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6984;

    // 0x180c38449: and esi, edx
    rsi = t338;

    // 0x180c3844b: or rsi, rax
    rsi = t339;

    // 0x180c3845c: imul rdx, r15
    rdx = t340;

    // 0x180c38460: imul rdi, rsi
    rdi = t341;

    // 0x180c38464: add rdx, rcx
    rdx = t342;

    // 0x180c38467: sub rdx, r13
    rdx = t343;

    // 0x180c3846a: mov rcx, r13
    rcx = v7988;

    // 0x180c3846d: sub rdx, rdi
    rdx = t344;

    // 0x180c38474: mov r13, qword ptr [rbp - 0x158]
    r13 = v3139;

    // 0x180c3847b: add rdi, r13
    rdi = t345;

    // 0x180c3847e: add rdi, rdx
    rdi = v8086;

    // 0x180c3848f: mov r11, qword ptr [rbp - 0x10]
    r11 = v2796;

    // 0x180c38496: mov rax, qword ptr [rbp - 0x160]
    rax = v3576;

    // 0x180c3849d: sub rdx, rax
    rdx = t346;

    // 0x180c384aa: add rsi, rdx
    rsi = t347;

    // 0x180c384ad: mov r9, qword ptr [rbp - 0x40]
    r9 = v7257;

    // 0x180c384b5: add rsi, rax
    rsi = v8124;

    // 0x180c384dc: mov r8, qword ptr [rbp - 0x70]
    r8 = v2794;

    // 0x180c384e4: sub r8, rsi
    r8 = t348;

    // 0x180c384e7: add rax, r8
    rax = t349;

    // 0x180c384ee: sub rdi, rsi
    rdi = t350;

    // 0x180c384f1: sub rdi, rax
    rdi = v8205;

    // 0x180c384fe: add r8, rdi
    r8 = t351;

    // 0x180c38501: add rax, rsi
    rax = v8150;

    // 0x180c38508: add rax, r8
    rax = v8231;

    // 0x180c3850f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6525;

    // 0x180c38513: mov r15, qword ptr [rbp - 0x18]
    r15 = v6942;

    // 0x180c38517: or rbx, r15
    rbx = v8262;

    // 0x180c3851a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6122;

    // 0x180c38521: or rsi, rbx
    rsi = v8266;

    // 0x180c38524: or rsi, qword ptr [rbp - 0x128]
    rsi = t352;

    // 0x180c38545: mov rax, qword ptr [rbp - 0xa8]
    rax = v3602;

    // 0x180c3854c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3643;

    // 0x180c38553: sub rax, rdx
    rax = t353;

    // 0x180c38556: mov r14, qword ptr [rbp - 0x20]
    r14 = v6670;

    // 0x180c3855a: or rsi, r14
    rsi = v8282;

    // 0x180c3855d: imul rsi, rax
    rsi = t354;

    // 0x180c38561: xor r8, qword ptr [rbp - 0xb8]
    r8 = t355;

    // 0x180c38568: sub r8, rdx
    r8 = t356;

    // 0x180c3856b: lea rdi, [rsi + rdx]
    rdi = t357;

    // 0x180c3856f: sub r8, rsi
    r8 = t358;

    // 0x180c38572: sub rax, rsi
    rax = t359;

    // 0x180c38575: mov rsi, r9
    rsi = v8144;

    // 0x180c3857c: add rdi, r8
    rdi = v8348;

    // 0x180c3857f: sub rax, r8
    rax = v8358;

    // 0x180c38582: mov rdx, r12
    rdx = v7917;

    // 0x180c38585: or rdx, r10
    rdx = v7950;

    // 0x180c3858f: mov r9, r10
    r9 = v7950;

    // 0x180c38596: add rax, rdi
    rax = v8372;

    // 0x180c385ad: mov rax, qword ptr [rbp - 0x190]
    rax = v2792;

    // 0x180c385b4: sub rdi, rax
    rdi = t360;

    // 0x180c385c1: add r8, rdi
    r8 = t361;

    // 0x180c385d2: add rdi, rax
    rdi = v8442;

    // 0x180c385e3: add r8, r10
    r8 = v8454;

    // 0x180c385ea: add rdi, r8
    rdi = v8468;

    // 0x180c385ed: sub r10, r8
    r10 = v8478;

    // 0x180c385fa: imul r8, rax
    r8 = t362;

    // 0x180c385fe: add r8, r10
    r8 = v8512;

    // 0x180c38605: mov rdx, r9
    rdx = v8408;

    // 0x180c38608: add rdi, r10
    rdi = v8494;

    // 0x180c3860b: sub r8, r10
    r8 = v8516;

    // 0x180c38612: add r8, rdi
    r8 = v8530;

    // 0x180c38623: mov rax, r11
    rax = v8115;

    // 0x180c38633: mov rax, qword ptr [rbp - 0x78]
    rax = v2987;

    // 0x180c38645: or r8, r15
    r8 = v8608;

    // 0x180c38659: sub rdi, r8
    rdi = v8619;

    // 0x180c3865c: mov r9, qword ptr [rbp - 0x60]
    r9 = v6484;

    // 0x180c38660: imul rdi, r9
    rdi = t363;

    // 0x180c38664: add rdi, r8
    rdi = v8635;

    // 0x180c38667: or rbx, r14
    rbx = v8266;

    // 0x180c3866a: mov r8, rdx
    r8 = v8528;

    // 0x180c3866d: mov r11, rsi
    r11 = v8366;

    // 0x180c38670: or r8, rsi
    r8 = v8366;

    // 0x180c38673: or r8, rbx
    r8 = v8647;

    // 0x180c38680: mov r14, qword ptr [rbp - 0x180]
    r14 = v3615;

    // 0x180c38687: imul rdx, r14
    rdx = t364;

    // 0x180c3868b: sub r14, rdi
    r14 = t365;

    // 0x180c3868e: imul r14, r8
    r14 = v8680;

    // 0x180c38692: sub rdx, rdi
    rdx = t366;

    // 0x180c38695: add rdi, r14
    rdi = t367;

    // 0x180c38698: sub rdx, r14
    rdx = t368;

    // 0x180c3869f: add rdx, rdi
    rdx = v8700;

    // 0x180c386a6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2950;

    // 0x180c386ad: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3628;

    // 0x180c386b4: lea r14, [rsi + rdx]
    r14 = t369;

    // 0x180c386b8: sub r14, rcx
    r14 = t370;

    // 0x180c386bb: imul r14, qword ptr [rbp - 0x48]
    r14 = t371;

    // 0x180c386ca: imul rdi, rdx
    rdi = t372;

    // 0x180c386ce: add rdi, rsi
    rdi = t373;

    // 0x180c386d1: sub rdi, rcx
    rdi = t374;

    // 0x180c386d4: sub rdi, r14
    rdi = t375;

    // 0x180c386d7: add r14, r13
    r14 = t376;

    // 0x180c386de: mov r13, r12
    r13 = v7917;

    // 0x180c386e8: add r14, rdi
    r14 = v8787;

    // 0x180c386f2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3656;

    // 0x180c386f9: mov r12, rdx
    r12 = v8822;

    // 0x180c386fc: and r12, rdi
    r12 = t377;

    // 0x180c386ff: or r12, r15
    r12 = t378;

    // 0x180c38702: imul r9, r12
    r9 = t379;

    // 0x180c38710: imul r15, r9
    r15 = t380;

    // 0x180c3871e: imul rax, r9
    rax = t381;

    // 0x180c38722: add r15, r12
    r15 = t382;

    // 0x180c38725: sub rax, r12
    rax = t383;

    // 0x180c38728: mov rcx, rdx
    rcx = v8822;

    // 0x180c3872b: add rcx, rax
    rcx = t384;

    // 0x180c3872e: add r10, rax
    r10 = t385;

    // 0x180c38731: imul rbx, rcx
    rbx = v8874;

    // 0x180c38735: sub r10, rbx
    r10 = t386;

    // 0x180c38742: add rax, r10
    rax = t387;

    // 0x180c38745: add r15, rbx
    r15 = t388;

    // 0x180c38748: sub rcx, rbx
    rcx = t389;

    // 0x180c3874f: add r15, rax
    r15 = v8912;

    // 0x180c38752: sub rcx, rax
    rcx = v8920;

    // 0x180c3875d: add rcx, r15
    rcx = v8932;

    // 0x180c38760: mov r11, rcx
    r11 = v8952;

    // 0x180c38763: mov r9, qword ptr [rbp - 0x138]
    r9 = v6225;

    // 0x180c3876a: or r9, qword ptr [rbp - 0x88]
    r9 = t390;

    // 0x180c38771: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3669;

    // 0x180c38778: mov rax, rdx
    rax = v8971;

    // 0x180c3877b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3682;

    // 0x180c38782: sub rax, rsi
    rax = t391;

    // 0x180c38785: mov r10, qword ptr [rbp - 0x78]
    r10 = v2987;

    // 0x180c38790: or r9, qword ptr [rbp - 0x90]
    r9 = t392;

    // 0x180c38797: setne bl
    rbx = t393;

    // 0x180c3879a: and bl, cl
    rbx = t393;

    // 0x180c3879c: movzx ecx, bl
    rcx = t394;

    // 0x180c3879f: or rcx, r8
    rcx = t395;

    // 0x180c387a2: imul rcx, rax
    rcx = t396;

    // 0x180c387b0: imul rbx, rdx
    rbx = t397;

    // 0x180c387b4: sub rbx, rsi
    rbx = t398;

    // 0x180c387b7: sub rbx, rcx
    rbx = t399;

    // 0x180c387be: add rbx, rcx
    rbx = v9025;

    // 0x180c387c1: add rbx, rsi
    rbx = t400;

    // 0x180c387c4: mov r9, r10
    r9 = v8985;

    // 0x180c387d0: and al, dl
    rax = t401;

    // 0x180c387d5: add sil, dl
    rsi = t402;

    // 0x180c387d8: mov r8d, esi
    r8 = t403;

    // 0x180c387db: sub sil, al
    rsi = t404;

    // 0x180c387de: mov r10d, edx
    r10 = t405;

    // 0x180c387e1: and r10b, 0x1f
    r10 = t406;

    // 0x180c387ee: and r8b, 0x1f
    r8 = t407;

    // 0x180c387f2: shr edx, 5
    rdx = t408;

    // 0x180c38814: and al, dl
    rax = t409;

    // 0x180c38816: sub dl, cl
    rdx = t410;

    // 0x180c3881b: adc dl, 0
    rdx = t411;

    // 0x180c3881e: and sil, 0x1f
    rsi = t412;

    // 0x180c38825: sbb dl, al
    rdx = t413;

    // 0x180c38827: shl dl, 5
    rdx = t414;

    // 0x180c3882a: or dl, sil
    rdx = t415;

    // 0x180c3882d: mov r8, r9
    r8 = v9071;

    // 0x180c38833: movzx esi, dl
    rsi = t416;

    // 0x180c38836: or rsi, rdi
    rsi = v9292;

    // 0x180c3883f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5747;

    // 0x180c38860: mov r9, rdx
    r9 = v9303;

    // 0x180c38866: mov rdi, r8
    rdi = v9281;

    // 0x180c38869: sub rdi, rsi
    rdi = t417;

    // 0x180c3886c: mov r8, rdi
    r8 = v9354;

    // 0x180c3886f: imul r8, qword ptr [rbp - 0x60]
    r8 = t418;

    // 0x180c38874: add rsi, r8
    rsi = t419;

    // 0x180c3888e: mov rcx, rax
    rcx = v9412;

    // 0x180c38895: or r10, rcx
    r10 = v9422;

    // 0x180c388b1: mov rax, qword ptr [rbp - 0x178]
    rax = v2673;

    // 0x180c388b8: mov r9, qword ptr [rbp - 8]
    r9 = v7929;

    // 0x180c388bf: mov r9, qword ptr [rbp - 0x58]
    r9 = v8094;

    // 0x180c388c7: mov r9, qword ptr [rbp - 0x70]
    r9 = v8243;

    // 0x180c388cf: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8414;

    // 0x180c388da: mov r9, qword ptr [rbp - 0x28]
    r9 = v8550;

    // 0x180c388e5: mov r9, qword ptr [rbp - 0x10]
    r9 = v8720;

    // 0x180c38905: mov r11, rax
    r11 = v9479;

    // 0x180c38930: sub rcx, rsi
    rcx = t420;

    // 0x180c38933: add rcx, rdx
    rcx = v9653;

    // 0x180c38936: mov r10, qword ptr [rbp - 0x30]
    r10 = v6525;

    // 0x180c3893a: imul rcx, r10
    rcx = v9661;

    // 0x180c3893e: add r8, rcx
    r8 = t421;

    // 0x180c38941: sub rdi, r8
    rdi = t422;

    // 0x180c38956: mov r8, rdi
    r8 = v9683;

    // 0x180c38959: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6670;

    // 0x180c38961: sub rdx, rsi
    rdx = t423;

    // 0x180c38964: sub rdx, r8
    rdx = v9705;

    // 0x180c38967: sub rdx, rcx
    rdx = t424;

    // 0x180c3896a: mov r12, qword ptr [rbp - 0x18]
    r12 = v6942;

    // 0x180c38972: sub rdi, r8
    rdi = v9683;

    // 0x180c38975: sub rdi, rdx
    rdi = v9735;

    // 0x180c38987: mov rax, qword ptr [rbp - 0x68]
    rax = v5747;

    // 0x180c3898b: sub rax, rsi
    rax = t420;

    // 0x180c3898e: sub rax, r8
    rax = v9759;

    // 0x180c38991: sub rax, rcx
    rax = t425;

    // 0x180c38994: sub r9, rsi
    r9 = t420;

    // 0x180c38997: sub r9, r8
    r9 = v9783;

    // 0x180c3899a: sub r9, rcx
    r9 = t426;

    // 0x180c3899d: add rcx, rsi
    rcx = t427;

    // 0x180c389a0: add rcx, r8
    rcx = v9807;

    // 0x180c389a3: sub rax, rdx
    rax = v9775;

    // 0x180c389a6: sub r9, rdx
    r9 = v9799;

    // 0x180c389a9: add rcx, rdx
    rcx = v9815;

    // 0x180c389ac: mov r13, qword ptr [rbp - 0x40]
    r13 = v7257;

    // 0x180c389b4: sub rdi, rax
    rdi = v9743;

    // 0x180c389b7: sub r9, rax
    r9 = v9831;

    // 0x180c389ba: add rcx, rax
    rcx = v9839;

    // 0x180c389bd: mov r14, qword ptr [rbp - 0x38]
    r14 = v7509;

    // 0x180c389c5: sub r9, rdi
    r9 = v9861;

    // 0x180c389c8: add rcx, rdi
    rcx = v9869;

    // 0x180c389cb: mov r15, qword ptr [rbp - 0x98]
    r15 = v7917;

    // 0x180c389d6: add rcx, r9
    rcx = v9891;

    // 0x180c389ea: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3695;

    // 0x180c389f9: add rax, rcx
    rax = v9926;

    // 0x180c38a1b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3589;

    // 0x180c38a25: add rcx, rax
    rcx = v9965;

    // 0x180c38a2c: sub rax, rcx
    rax = v9957;

    // 0x180c38a39: add rdx, rax
    rdx = v9993;

    // 0x180c38a3c: add rdx, qword ptr [rbp - 0x50]
    rdx = t428;

    // 0x180c38a4e: add rax, qword ptr [rbp - 0xe0]
    rax = v3550;

    // 0x180c38a55: add rax, rcx
    rax = v10017;

    // 0x180c38a69: add rcx, rdx
    rcx = v10035;

    // 0x180c38a85: mov rdx, rbx
    rdx = v9699;

    // 0x180c38a88: or rdx, r10
    rdx = v9669;

    // 0x180c38a8b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6484;

    // 0x180c38a8f: imul r9, rdi
    r9 = t429;

    // 0x180c38a9d: imul rdi, rax
    rdi = t430;

    // 0x180c38aab: add rcx, rdi
    rcx = t431;

    // 0x180c38aae: imul rcx, rdx
    rcx = v10101;

    // 0x180c38ab2: sub rdi, rcx
    rdi = t432;

    // 0x180c38abf: add rax, rdi
    rax = t433;

    // 0x180c38ac2: add rax, 0x2018b
    rax = t434;

    // 0x180c38acc: sub rdi, rax
    rdi = v10113;

    // 0x180c38ad9: add rdx, rdi
    rdx = t435;

    // 0x180c38ae0: sub rdi, rdx
    rdi = v10143;

    // 0x180c38aed: add rsi, rdi
    rsi = t436;

    // 0x180c38af4: sub rdi, rsi
    rdi = v10165;

    // 0x180c38af7: mov r10, rdi
    r10 = v10187;

    // 0x180c38b04: add rdi, r10
    rdi = t437;

    // 0x180c38b0b: add r9, r8
    r9 = t438;

    // 0x180c38b0e: add r9, rcx
    r9 = t439;

    // 0x180c38b11: add r9, rax
    r9 = v10219;

    // 0x180c38b14: add r9, rdx
    r9 = v10227;

    // 0x180c38b17: mov rax, r9
    rax = v10235;

    // 0x180c38b1a: add rax, rsi
    rax = v10243;

    // 0x180c38b1d: add rax, rdi
    rax = v10245;

    // 0x180c38b20: add rax, qword ptr [rbp - 8]
    rax = t440;

    // 0x180c38b24: mov rcx, rax
    rcx = v10261;

    // 0x180c38b31: add rax, rcx
    rax = t441;

    // 0x180c38b34: mov r12, r11
    r12 = v9592;

    // 0x180c38b3e: pop rbp
    rbp = v2057;

    // 0x1803cc76c: mov rsp, r12
    rsp = v10281;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9494;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9507;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9520;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9533;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9546;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8812;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8960;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9063;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9905;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9936;

    // 0x1803cc77c: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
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
    *(uint8_t*)0x7fff001fee7f = t449;
    *(uint8_t*)0x7fff001fee7e = t450;
    *(uint8_t*)0x7fff001fee7d = t451;
    *(uint8_t*)0x7fff001fee7c = t452;
    *(uint8_t*)0x7fff001fee7b = t453;
    *(uint8_t*)0x7fff001fee7a = t454;
    *(uint8_t*)0x7fff001fee79 = t455;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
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
    *(uint8_t*)0x7fff001feebf = t463;
    *(uint8_t*)0x7fff001feebe = t464;
    *(uint8_t*)0x7fff001feebd = t465;
    *(uint8_t*)0x7fff001feebc = t466;
    *(uint8_t*)0x7fff001feebb = t467;
    *(uint8_t*)0x7fff001feeba = t468;
    *(uint8_t*)0x7fff001feeb9 = t469;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t470;
    *(uint8_t*)0x7fff001feec6 = t471;
    *(uint8_t*)0x7fff001feec5 = t472;
    *(uint8_t*)0x7fff001feec4 = t473;
    *(uint8_t*)0x7fff001feec3 = t474;
    *(uint8_t*)0x7fff001feec2 = t475;
    *(uint8_t*)0x7fff001feec1 = t476;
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
    *(uint8_t*)0x7fff001feee7 = t477;
    *(uint8_t*)0x7fff001feee6 = t478;
    *(uint8_t*)0x7fff001feee5 = t479;
    *(uint8_t*)0x7fff001feee4 = t480;
    *(uint8_t*)0x7fff001feee3 = t481;
    *(uint8_t*)0x7fff001feee2 = t482;
    *(uint8_t*)0x7fff001feee1 = t483;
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
    *(uint8_t*)0x7fff001feeff = t484;
    *(uint8_t*)0x7fff001feefe = t485;
    *(uint8_t*)0x7fff001feefd = t486;
    *(uint8_t*)0x7fff001feefc = t487;
    *(uint8_t*)0x7fff001feefb = t488;
    *(uint8_t*)0x7fff001feefa = t489;
    *(uint8_t*)0x7fff001feef9 = t490;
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
    *(uint8_t*)0x7fff001fef0f = t491;
    *(uint8_t*)0x7fff001fef0e = t492;
    *(uint8_t*)0x7fff001fef0d = t493;
    *(uint8_t*)0x7fff001fef0c = t494;
    *(uint8_t*)0x7fff001fef0b = t495;
    *(uint8_t*)0x7fff001fef0a = t496;
    *(uint8_t*)0x7fff001fef09 = t497;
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
    *(uint8_t*)0x7fff001fef37 = t498;
    *(uint8_t*)0x7fff001fef36 = t499;
    *(uint8_t*)0x7fff001fef35 = t500;
    *(uint8_t*)0x7fff001fef34 = t501;
    *(uint8_t*)0x7fff001fef33 = t502;
    *(uint8_t*)0x7fff001fef32 = t503;
    *(uint8_t*)0x7fff001fef31 = t504;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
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
    *(uint8_t*)0x7fff001fef7f = t512;
    *(uint8_t*)0x7fff001fef7e = t513;
    *(uint8_t*)0x7fff001fef7d = t514;
    *(uint8_t*)0x7fff001fef7c = t515;
    *(uint8_t*)0x7fff001fef7b = t516;
    *(uint8_t*)0x7fff001fef7a = t517;
    *(uint8_t*)0x7fff001fef79 = t518;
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
    *(uint8_t*)0x7fff001fefbf = t519;
    *(uint8_t*)0x7fff001fefbe = t520;
    *(uint8_t*)0x7fff001fefbd = t521;
    *(uint8_t*)0x7fff001fefbc = t522;
    *(uint8_t*)0x7fff001fefbb = t523;
    *(uint8_t*)0x7fff001fefba = t524;
    *(uint8_t*)0x7fff001fefb9 = t525;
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

    // 0x1803ad573: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180868296: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808682a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c3742d: push rbp
    *(uint8_t*)0x7fff001fee37 = t519;
    *(uint8_t*)0x7fff001fee36 = t520;
    *(uint8_t*)0x7fff001fee35 = t521;
    *(uint8_t*)0x7fff001fee34 = t522;
    *(uint8_t*)0x7fff001fee33 = t523;
    *(uint8_t*)0x7fff001fee32 = t524;
    *(uint8_t*)0x7fff001fee31 = t525;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c37450: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x180c3746f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint8_t*)0x7fff001fedf3 = t530;
    *(uint8_t*)0x7fff001fedf2 = t531;
    *(uint8_t*)0x7fff001fedf1 = t532;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x180c37476: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t533;
    *(uint8_t*)0x7fff001feca6 = t534;
    *(uint8_t*)0x7fff001feca5 = t535;
    *(uint8_t*)0x7fff001feca4 = t536;
    *(uint8_t*)0x7fff001feca3 = t537;
    *(uint8_t*)0x7fff001feca2 = t538;
    *(uint8_t*)0x7fff001feca1 = t539;
    *(uint64_t*)0x7fff001feca0 = v2792;

    // 0x180c3748a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7e3e16ec46383ab6;

    // 0x180c37494: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2865;

    // 0x180c374a5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xed8a448b734848ce;

    // 0x180c374ac: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2897;

    // 0x180c374bd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xed8a448b734848cd;

    // 0x180c374c7: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v2927;

    // 0x180c374e9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x17;
    *(uint8_t*)0x7fff001fed76 = 0xfe;
    *(uint8_t*)0x7fff001fed75 = 0x9a;
    *(uint8_t*)0x7fff001fed74 = 0x9;
    *(uint8_t*)0x7fff001fed73 = 0x73;
    *(uint8_t*)0x7fff001fed72 = 0x9d;
    *(uint8_t*)0x7fff001fed71 = 0x7;
    *(uint64_t*)0x7fff001fed70 = v2950;

    // 0x180c37502: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2987;

    // 0x180c3750c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3000;

    // 0x180c3751b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3019;

    // 0x180c37524: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3039;

    // 0x180c3754a: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3077;

    // 0x180c3754e: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x76;
    *(uint8_t*)0x7fff001fecc6 = 0x43;
    *(uint8_t*)0x7fff001fecc5 = 0x16;
    *(uint8_t*)0x7fff001fecc4 = 0x8;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x16;
    *(uint8_t*)0x7fff001fecc1 = 0x6;
    *(uint64_t*)0x7fff001fecc0 = v2811;

    // 0x180c37569: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x180c37570: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x5e;
    *(uint8_t*)0x7fff001fecde = 0x44;
    *(uint8_t*)0x7fff001fecdd = 0x7b;
    *(uint8_t*)0x7fff001fecdc = 0xfe;
    *(uint8_t*)0x7fff001fecdb = 0xcc;
    *(uint8_t*)0x7fff001fecda = 0x78;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v3139;

    // 0x180c3759f: cmp dx, bx
    *(bytes<0>*)<sym> = 0x1605;

    // 0x180c375b4: cmp bx, cx
    *(bytes<0>*)<sym> = 0x1f95;

    // 0x180c375d6: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfb;

    // 0x180c375e0: cmp r10b, 5
    *(bytes<0>*)<sym> = 0xfe;

    // 0x180c375e7: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180c3760c: test r8b, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x180c37616: cmp r11b, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x180c37620: cmp r9b, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x180c3762b: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x180c3764b: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x63;
    *(uint8_t*)0x7fff001fec9a = 0xf2;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v3487;

    // 0x180c37669: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xe6;
    *(uint8_t*)0x7fff001fed56 = 0x89;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0x3d;
    *(uint8_t*)0x7fff001fed53 = 0xa9;
    *(uint8_t*)0x7fff001fed52 = 0x49;
    *(uint8_t*)0x7fff001fed51 = 0xad;
    *(uint64_t*)0x7fff001fed50 = v3550;

    // 0x180c37675: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t540;
    *(uint8_t*)0x7fff001fedde = t541;
    *(uint8_t*)0x7fff001feddd = t542;
    *(uint8_t*)0x7fff001feddc = t543;
    *(uint8_t*)0x7fff001feddb = t544;
    *(uint8_t*)0x7fff001fedda = t545;
    *(uint8_t*)0x7fff001fedd9 = t546;
    *(uint64_t*)0x7fff001fedd8 = v3563;

    // 0x180c3767e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t547;
    *(uint8_t*)0x7fff001fecd6 = t548;
    *(uint8_t*)0x7fff001fecd5 = t549;
    *(uint8_t*)0x7fff001fecd4 = t550;
    *(uint8_t*)0x7fff001fecd3 = t551;
    *(uint8_t*)0x7fff001fecd2 = t552;
    *(uint8_t*)0x7fff001fecd1 = t553;
    *(uint64_t*)0x7fff001fecd0 = v3576;

    // 0x180c3768a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3589;

    // 0x180c37696: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t554;
    *(uint8_t*)0x7fff001fed8e = t555;
    *(uint8_t*)0x7fff001fed8d = t556;
    *(uint8_t*)0x7fff001fed8c = t557;
    *(uint8_t*)0x7fff001fed8b = t558;
    *(uint8_t*)0x7fff001fed8a = t559;
    *(uint8_t*)0x7fff001fed89 = t560;
    *(uint64_t*)0x7fff001fed88 = v3602;

    // 0x180c376a5: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t561;
    *(uint8_t*)0x7fff001fecb6 = t562;
    *(uint8_t*)0x7fff001fecb5 = t563;
    *(uint8_t*)0x7fff001fecb4 = t564;
    *(uint8_t*)0x7fff001fecb3 = t565;
    *(uint8_t*)0x7fff001fecb2 = t566;
    *(uint8_t*)0x7fff001fecb1 = t567;
    *(uint64_t*)0x7fff001fecb0 = v3615;

    // 0x180c376b4: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t568;
    *(uint8_t*)0x7fff001fecae = t569;
    *(uint8_t*)0x7fff001fecad = t570;
    *(uint8_t*)0x7fff001fecac = t571;
    *(uint8_t*)0x7fff001fecab = t572;
    *(uint8_t*)0x7fff001fecaa = t573;
    *(uint8_t*)0x7fff001feca9 = t574;
    *(uint64_t*)0x7fff001feca8 = v3628;

    // 0x180c376cb: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v3643;

    // 0x180c376da: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t575;
    *(uint8_t*)0x7fff001fed6e = t576;
    *(uint8_t*)0x7fff001fed6d = t577;
    *(uint8_t*)0x7fff001fed6c = t578;
    *(uint8_t*)0x7fff001fed6b = t579;
    *(uint8_t*)0x7fff001fed6a = t580;
    *(uint8_t*)0x7fff001fed69 = t581;
    *(uint64_t*)0x7fff001fed68 = v3656;

    // 0x180c376e9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t582;
    *(uint8_t*)0x7fff001fed66 = t583;
    *(uint8_t*)0x7fff001fed65 = t584;
    *(uint8_t*)0x7fff001fed64 = t585;
    *(uint8_t*)0x7fff001fed63 = t586;
    *(uint8_t*)0x7fff001fed62 = t587;
    *(uint8_t*)0x7fff001fed61 = t588;
    *(uint64_t*)0x7fff001fed60 = v3669;

    // 0x180c376f8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t589;
    *(uint8_t*)0x7fff001fed7e = t590;
    *(uint8_t*)0x7fff001fed7d = t591;
    *(uint8_t*)0x7fff001fed7c = t592;
    *(uint8_t*)0x7fff001fed7b = t593;
    *(uint8_t*)0x7fff001fed7a = t594;
    *(uint8_t*)0x7fff001fed79 = t595;
    *(uint64_t*)0x7fff001fed78 = v3682;

    // 0x180c37707: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3695;

    // 0x180c37734: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3729;

    // 0x180c37776: mov ecx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x180c377a1: mov ecx, edx
    *(bytes<0>*)<sym> = t597;

    // 0x180c377be: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3901;

    // 0x180c377d3: cmp r9, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x180c377d9: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3953;

    // 0x180c37809: mov ecx, edx
    *(bytes<0>*)<sym> = t599;

    // 0x180c37818: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t600;
    *(uint8_t*)0x7fff001fed9e = t601;
    *(uint8_t*)0x7fff001fed9d = t602;
    *(uint8_t*)0x7fff001fed9c = t603;
    *(uint8_t*)0x7fff001fed9b = t604;
    *(uint8_t*)0x7fff001fed9a = t605;
    *(uint8_t*)0x7fff001fed99 = t606;
    *(uint64_t*)0x7fff001fed98 = v3882;

    // 0x180c3782b: cmp r9, rcx
    *(bytes<0>*)<sym> = t607;

    // 0x180c37831: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4063;

    // 0x180c37840: and ecx, eax
    *(bytes<0>*)<sym> = t608;

    // 0x180c37845: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = t609;
    *(uint8_t*)0x7fff001fed82 = t610;
    *(uint8_t*)0x7fff001fed81 = t611;
    *(uint8_t*)0x7fff001fed80 = t612;
    *(uint32_t*)0x7fff001fed80 = v4080;

    // 0x180c3786e: mov ecx, edx
    *(bytes<0>*)<sym> = t613;

    // 0x180c3788b: cmp r8, rax
    *(bytes<0>*)<sym> = t614;

    // 0x180c37891: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4184;

    // 0x180c3789b: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t615;
    *(uint32_t*)0x7fff001fed84 = t616;

    // 0x180c378be: and eax, edx
    *(bytes<0>*)<sym> = t617;

    // 0x180c378c0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t618;
    *(uint8_t*)0x7fff001feda6 = t619;
    *(uint8_t*)0x7fff001feda5 = t620;
    *(uint8_t*)0x7fff001feda4 = t621;
    *(uint8_t*)0x7fff001feda3 = t622;
    *(uint8_t*)0x7fff001feda2 = t623;
    *(uint8_t*)0x7fff001feda1 = t624;
    *(uint64_t*)0x7fff001feda0 = v4228;

    // 0x180c378f4: mov edx, esi
    *(bytes<0>*)<sym> = t625;

    // 0x180c378f6: and edx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x180c378f8: lea eax, [rsi + 0x25ec]
    *(bytes<0>*)<sym> = t627;

    // 0x180c378fe: and eax, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x180c37907: mov r8d, edi
    *(bytes<0>*)<sym> = t629;

    // 0x180c3790a: and r8d, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x180c3790d: cmp eax, edx
    *(bytes<0>*)<sym> = t631;

    // 0x180c3790f: adc edi, 0
    *(bytes<0>*)<sym> = t632;

    // 0x180c37912: and ecx, edi
    *(bytes<0>*)<sym> = t633;

    // 0x180c37922: cmp ecx, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x180c37935: movzx eax, dl
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x180c37942: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4280;

    // 0x180c3794c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t637;
    *(uint8_t*)0x7fff001fee2e = t638;
    *(uint8_t*)0x7fff001fee2d = t639;
    *(uint8_t*)0x7fff001fee2c = t640;
    *(uint8_t*)0x7fff001fee2b = t641;
    *(uint8_t*)0x7fff001fee2a = t642;
    *(uint8_t*)0x7fff001fee29 = t643;
    *(uint64_t*)0x7fff001fee28 = v4447;

    // 0x180c37978: mov ecx, edx
    *(bytes<0>*)<sym> = t644;

    // 0x180c379a5: mov ecx, edx
    *(bytes<0>*)<sym> = t645;

    // 0x180c379b1: mov eax, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x180c379b4: xor eax, edi
    *(bytes<0>*)<sym> = t647;

    // 0x180c37a05: xor eax, 0x88f88ef9
    *(bytes<0>*)<sym> = t648;

    // 0x180c37a15: add esi, 0x9dc497ab
    *(bytes<0>*)<sym> = t649;

    // 0x180c37a1d: lea edi, [rsi + r15]
    *(bytes<0>*)<sym> = t650;

    // 0x180c37a21: and esi, r15d
    *(bytes<0>*)<sym> = t651;

    // 0x180c37a2c: lea esi, [r8 + rsi*2]
    *(bytes<0>*)<sym> = t652;

    // 0x180c37a33: sub edi, esi
    *(bytes<0>*)<sym> = t653;

    // 0x180c37a3d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4742;

    // 0x180c37a41: add eax, 0x9dc497ab
    *(bytes<0>*)<sym> = t649;

    // 0x180c37a4a: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t654;
    *(uint8_t*)0x7fff001fee12 = t655;
    *(uint8_t*)0x7fff001fee11 = t656;
    *(uint32_t*)0x7fff001fee10 = v4757;

    // 0x180c37a52: and ebx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x180c37a54: and edx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x180c37a56: and r11d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x180c37a59: and edi, eax
    *(bytes<0>*)<sym> = t660;

    // 0x180c37a6a: shr eax, 0xd
    *(bytes<0>*)<sym> = t661;

    // 0x180c37a6f: and esi, r13d
    *(bytes<0>*)<sym> = t662;

    // 0x180c37a72: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t663;
    *(uint8_t*)0x7fff001fee02 = t664;
    *(uint8_t*)0x7fff001fee01 = t665;
    *(uint32_t*)0x7fff001fee00 = v4834;

    // 0x180c37a7d: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c37a86: cmp dx, r11w
    *(bytes<0>*)<sym> = t666;

    // 0x180c37a99: shr edx, 0xc
    *(bytes<0>*)<sym> = t667;

    // 0x180c37a9c: lea r8d, [rdx + rax*2]
    *(bytes<0>*)<sym> = t668;

    // 0x180c37aa7: add r10d, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x180c37aaa: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x180c37ab4: and r12d, r13d
    *(bytes<0>*)<sym> = t670;

    // 0x180c37ab7: and eax, r13d
    *(bytes<0>*)<sym> = t662;

    // 0x180c37abc: cmp di, r11w
    *(bytes<0>*)<sym> = t671;

    // 0x180c37ac3: add r8d, edx
    *(bytes<0>*)<sym> = t672;

    // 0x180c37ac6: sub r10d, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x180c37ac9: and r13d, r10d
    *(bytes<0>*)<sym> = t674;

    // 0x180c37acc: shl r10d, 0xd
    *(bytes<0>*)<sym> = t675;

    // 0x180c37ad0: or r10d, edi
    *(bytes<0>*)<sym> = t676;

    // 0x180c37ad9: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180c37adf: shr edi, 0x1a
    *(bytes<0>*)<sym> = t677;

    // 0x180c37ae6: cmp word ptr [rbp - 0x30], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c37aee: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c37afe: cmp ax, r12w
    *(bytes<0>*)<sym> = t678;

    // 0x180c37b06: add r9d, ebx
    *(bytes<0>*)<sym> = t679;

    // 0x180c37b09: test r9d, 0x1fff
    *(bytes<0>*)<sym> = t680;

    // 0x180c37b1a: shr eax, 0xc
    *(bytes<0>*)<sym> = t681;

    // 0x180c37b1d: lea r11d, [rcx + rcx]
    *(bytes<0>*)<sym> = t682;

    // 0x180c37b34: cmp r13w, r12w
    *(bytes<0>*)<sym> = t683;

    // 0x180c37b3c: test r8d, 0x1fff
    *(bytes<0>*)<sym> = t684;

    // 0x180c37b5b: and r10d, eax
    *(bytes<0>*)<sym> = t685;

    // 0x180c37b5e: movzx eax, cl
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x180c37b61: shl eax, 0x1a
    *(bytes<0>*)<sym> = t688;

    // 0x180c37b64: or r10d, eax
    *(bytes<0>*)<sym> = t689;

    // 0x180c37b67: sub r15d, r10d
    *(bytes<0>*)<sym> = t690;

    // 0x180c37b80: mov dword ptr [rax + rcx], r15d
    *(uint8_t*)0x7fff001fedb3 = t691;
    *(uint8_t*)0x7fff001fedb2 = t692;
    *(uint8_t*)0x7fff001fedb1 = t693;
    *(uint32_t*)0x7fff001fedb0 = v5279;

    // 0x180c37bd3: mov ebx, edx
    *(bytes<0>*)<sym> = t694;

    // 0x180c37bd8: mov esi, edx
    *(bytes<0>*)<sym> = t694;

    // 0x180c37be5: mov edi, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x180c37bea: mov esi, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x180c37bef: mov r8d, edx
    *(bytes<0>*)<sym> = t694;

    // 0x180c37c04: cmp dil, 2
    *(bytes<0>*)<sym> = t697;

    // 0x180c37c0b: cmp dil, sil
    *(bytes<0>*)<sym> = t698;

    // 0x180c37c2c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x328c4d97d94423e;

    // 0x180c37cde: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5747;

    // 0x180c37cf9: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xed;
    *(uint64_t*)0x7fff001fed00 = v5781;

    // 0x180c37d30: mov ecx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x180c37d65: mov ecx, esi
    *(bytes<0>*)<sym> = t700;

    // 0x180c37d9e: mov ecx, esi
    *(bytes<0>*)<sym> = t701;

    // 0x180c37db3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t702;
    *(uint8_t*)0x7fff001fedae = t703;
    *(uint8_t*)0x7fff001fedad = t704;
    *(uint8_t*)0x7fff001fedac = t705;
    *(uint8_t*)0x7fff001fedab = t706;
    *(uint8_t*)0x7fff001fedaa = t707;
    *(uint8_t*)0x7fff001feda9 = t708;
    *(uint64_t*)0x7fff001feda8 = v5995;

    // 0x180c37dd4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t709;
    *(uint8_t*)0x7fff001feda6 = t710;
    *(uint8_t*)0x7fff001feda5 = t711;
    *(uint8_t*)0x7fff001feda4 = t712;
    *(uint8_t*)0x7fff001feda3 = t713;
    *(uint8_t*)0x7fff001feda2 = t714;
    *(uint8_t*)0x7fff001feda1 = t715;
    *(uint64_t*)0x7fff001feda0 = v6035;

    // 0x180c37de2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6057;

    // 0x180c37dfe: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6088;

    // 0x180c37e0e: movzx ecx, cl
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x180c37e1a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6122;

    // 0x180c37e4f: mov ecx, esi
    *(bytes<0>*)<sym> = t718;

    // 0x180c37e6b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t719;
    *(uint8_t*)0x7fff001fecfe = t720;
    *(uint8_t*)0x7fff001fecfd = t721;
    *(uint8_t*)0x7fff001fecfc = t722;
    *(uint8_t*)0x7fff001fecfb = t723;
    *(uint8_t*)0x7fff001fecfa = t724;
    *(uint8_t*)0x7fff001fecf9 = t725;
    *(uint64_t*)0x7fff001fecf8 = v6225;

    // 0x180c37e7a: and ecx, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x180c37e7f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t727;
    *(uint8_t*)0x7fff001fed0e = t728;
    *(uint8_t*)0x7fff001fed0d = t729;
    *(uint8_t*)0x7fff001fed0c = t730;
    *(uint8_t*)0x7fff001fed0b = t731;
    *(uint8_t*)0x7fff001fed0a = t732;
    *(uint8_t*)0x7fff001fed09 = t733;
    *(uint64_t*)0x7fff001fed08 = v6248;

    // 0x180c37f42: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t734;
    *(uint8_t*)0x7fff001fedd6 = t735;
    *(uint8_t*)0x7fff001fedd5 = t736;
    *(uint8_t*)0x7fff001fedd4 = t737;
    *(uint8_t*)0x7fff001fedd3 = t731;
    *(uint8_t*)0x7fff001fedd2 = t732;
    *(uint8_t*)0x7fff001fedd1 = t733;
    *(uint64_t*)0x7fff001fedd0 = v6484;

    // 0x180c37f5e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t738;
    *(uint8_t*)0x7fff001fee2e = t739;
    *(uint8_t*)0x7fff001fee2d = t740;
    *(uint8_t*)0x7fff001fee2c = t741;
    *(uint8_t*)0x7fff001fee2b = t742;
    *(uint8_t*)0x7fff001fee2a = t743;
    *(uint8_t*)0x7fff001fee29 = t744;
    *(uint64_t*)0x7fff001fee28 = v6508;

    // 0x180c37f68: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6525;

    // 0x180c37f8e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t745;
    *(uint8_t*)0x7fff001fed2e = t746;
    *(uint8_t*)0x7fff001fed2d = t747;
    *(uint8_t*)0x7fff001fed2c = t748;
    *(uint8_t*)0x7fff001fed2b = t749;
    *(uint8_t*)0x7fff001fed2a = t750;
    *(uint8_t*)0x7fff001fed29 = t751;
    *(uint64_t*)0x7fff001fed28 = v6559;

    // 0x180c37fda: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7e47b0720f742d69;

    // 0x180c37fee: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6670;

    // 0x180c38060: mov ecx, edx
    *(bytes<0>*)<sym> = t752;

    // 0x180c38092: mov ecx, edx
    *(bytes<0>*)<sym> = t753;

    // 0x180c380ac: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6898;

    // 0x180c380cf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6942;

    // 0x180c380ef: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6984;

    // 0x180c3811a: mov ecx, edx
    *(bytes<0>*)<sym> = t754;

    // 0x180c38139: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t755;
    *(uint8_t*)0x7fff001fed3e = t756;
    *(uint8_t*)0x7fff001fed3d = t757;
    *(uint8_t*)0x7fff001fed3c = t758;
    *(uint8_t*)0x7fff001fed3b = t759;
    *(uint8_t*)0x7fff001fed3a = t760;
    *(uint8_t*)0x7fff001fed39 = t761;
    *(uint64_t*)0x7fff001fed38 = v7064;

    // 0x180c38164: mov ecx, edx
    *(bytes<0>*)<sym> = t762;

    // 0x180c38180: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t763;
    *(uint8_t*)0x7fff001fed46 = t764;
    *(uint8_t*)0x7fff001fed45 = t765;
    *(uint8_t*)0x7fff001fed44 = t766;
    *(uint8_t*)0x7fff001fed43 = t767;
    *(uint8_t*)0x7fff001fed42 = t768;
    *(uint8_t*)0x7fff001fed41 = t769;
    *(uint64_t*)0x7fff001fed40 = v7149;

    // 0x180c381c7: mov ecx, edx
    *(bytes<0>*)<sym> = t770;

    // 0x180c381d8: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7257;

    // 0x180c381ed: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6959;

    // 0x180c3820c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7334;

    // 0x180c38243: mov ecx, edx
    *(bytes<0>*)<sym> = t771;

    // 0x180c38278: mov ecx, r10d
    *(bytes<0>*)<sym> = t772;

    // 0x180c38299: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7509;

    // 0x180c382b1: cmp r9, rcx
    *(bytes<0>*)<sym> = t773;

    // 0x180c382db: mov ecx, edx
    *(bytes<0>*)<sym> = t774;

    // 0x180c382fa: cmp rbx, rcx
    *(bytes<0>*)<sym> = t775;

    // 0x180c38324: mov ecx, edx
    *(bytes<0>*)<sym> = t776;

    // 0x180c3833e: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7690;

    // 0x180c38359: cmp rbx, rcx
    *(bytes<0>*)<sym> = t777;

    // 0x180c38383: mov ecx, edx
    *(bytes<0>*)<sym> = t778;

    // 0x180c38388: and r13d, r9d
    *(bytes<0>*)<sym> = t779;

    // 0x180c38398: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t780;
    *(uint8_t*)0x7fff001fede6 = t781;
    *(uint8_t*)0x7fff001fede5 = t782;
    *(uint8_t*)0x7fff001fede4 = t783;
    *(uint8_t*)0x7fff001fede3 = t784;
    *(uint8_t*)0x7fff001fede2 = t785;
    *(uint8_t*)0x7fff001fede1 = t786;
    *(uint64_t*)0x7fff001fede0 = v7811;

    // 0x180c383f0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t787;
    *(uint8_t*)0x7fff001fee2e = t788;
    *(uint8_t*)0x7fff001fee2d = t789;
    *(uint8_t*)0x7fff001fee2c = t790;
    *(uint8_t*)0x7fff001fee2b = t791;
    *(uint8_t*)0x7fff001fee2a = t792;
    *(uint8_t*)0x7fff001fee29 = t793;
    *(uint64_t*)0x7fff001fee28 = v7929;

    // 0x180c38449: and esi, edx
    *(bytes<0>*)<sym> = t794;

    // 0x180c3844e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t795;
    *(uint8_t*)0x7fff001fedee = t796;
    *(uint8_t*)0x7fff001feded = t797;
    *(uint8_t*)0x7fff001fedec = t798;
    *(uint8_t*)0x7fff001fedeb = t799;
    *(uint8_t*)0x7fff001fedea = t800;
    *(uint8_t*)0x7fff001fede9 = t801;
    *(uint64_t*)0x7fff001fede8 = v8026;

    // 0x180c38481: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t802;
    *(uint8_t*)0x7fff001fedde = t803;
    *(uint8_t*)0x7fff001feddd = t804;
    *(uint8_t*)0x7fff001feddc = t805;
    *(uint8_t*)0x7fff001feddb = t806;
    *(uint8_t*)0x7fff001fedda = t807;
    *(uint8_t*)0x7fff001fedd9 = t808;
    *(uint64_t*)0x7fff001fedd8 = v8094;

    // 0x180c3850b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t809;
    *(uint8_t*)0x7fff001fedc6 = t810;
    *(uint8_t*)0x7fff001fedc5 = t811;
    *(uint8_t*)0x7fff001fedc4 = t812;
    *(uint8_t*)0x7fff001fedc3 = t813;
    *(uint8_t*)0x7fff001fedc2 = t814;
    *(uint8_t*)0x7fff001fedc1 = t815;
    *(uint64_t*)0x7fff001fedc0 = v8243;

    // 0x180c38588: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8390;

    // 0x180c38599: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t816;
    *(uint8_t*)0x7fff001fed8e = t817;
    *(uint8_t*)0x7fff001fed8d = t818;
    *(uint8_t*)0x7fff001fed8c = t819;
    *(uint8_t*)0x7fff001fed8b = t820;
    *(uint8_t*)0x7fff001fed8a = t821;
    *(uint8_t*)0x7fff001fed89 = t822;
    *(uint64_t*)0x7fff001fed88 = v8414;

    // 0x180c38615: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t823;
    *(uint8_t*)0x7fff001fee0e = t824;
    *(uint8_t*)0x7fff001fee0d = t825;
    *(uint8_t*)0x7fff001fee0c = t826;
    *(uint8_t*)0x7fff001fee0b = t827;
    *(uint8_t*)0x7fff001fee0a = t828;
    *(uint8_t*)0x7fff001fee09 = t829;
    *(uint64_t*)0x7fff001fee08 = v8550;

    // 0x180c386a2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t830;
    *(uint8_t*)0x7fff001fee26 = t831;
    *(uint8_t*)0x7fff001fee25 = t832;
    *(uint8_t*)0x7fff001fee24 = t833;
    *(uint8_t*)0x7fff001fee23 = t834;
    *(uint8_t*)0x7fff001fee22 = t835;
    *(uint8_t*)0x7fff001fee21 = t836;
    *(uint64_t*)0x7fff001fee20 = v8720;

    // 0x180c386e1: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7917;

    // 0x180c3879c: movzx ecx, bl
    *(bytes<0>*)<sym> = t837;
    *(bytes<0>*)<sym> = t838;

    // 0x180c387d8: mov r8d, esi
    *(bytes<0>*)<sym> = t839;

    // 0x180c387de: mov r10d, edx
    *(bytes<0>*)<sym> = t840;

    // 0x180c387f2: shr edx, 5
    *(bytes<0>*)<sym> = t841;

    // 0x180c38803: cmp r12b, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x180c38809: cmp r15b, 1
    *(bytes<0>*)<sym> = 0x1e;

    // 0x180c38818: cmp r8b, r10b
    *(bytes<0>*)<sym> = t842;

    // 0x180c38822: cmp r8b, sil
    *(bytes<0>*)<sym> = t843;

    // 0x180c38833: movzx esi, dl
    *(bytes<0>*)<sym> = t844;
    *(bytes<0>*)<sym> = t845;

    // 0x180c38879: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c38882: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x180c388ae: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c388bc: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t846;
    *(uint8_t*)0x7fff001fee46 = t847;
    *(uint8_t*)0x7fff001fee45 = t848;
    *(uint8_t*)0x7fff001fee44 = t849;
    *(uint8_t*)0x7fff001fee43 = t850;
    *(uint8_t*)0x7fff001fee42 = t851;
    *(uint8_t*)0x7fff001fee41 = t852;
    *(uint64_t*)0x7fff001fee40 = v9481;

    // 0x180c388c3: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t853;
    *(uint8_t*)0x7fff001fee4e = t854;
    *(uint8_t*)0x7fff001fee4d = t855;
    *(uint8_t*)0x7fff001fee4c = t856;
    *(uint8_t*)0x7fff001fee4b = t857;
    *(uint8_t*)0x7fff001fee4a = t858;
    *(uint8_t*)0x7fff001fee49 = t859;
    *(uint64_t*)0x7fff001fee48 = v9494;

    // 0x180c388cb: mov qword ptr [rax + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t860;
    *(uint8_t*)0x7fff001fee7e = t861;
    *(uint8_t*)0x7fff001fee7d = t862;
    *(uint8_t*)0x7fff001fee7c = t863;
    *(uint8_t*)0x7fff001fee7b = t864;
    *(uint8_t*)0x7fff001fee7a = t865;
    *(uint8_t*)0x7fff001fee79 = t866;
    *(uint64_t*)0x7fff001fee78 = v9507;

    // 0x180c388d6: mov qword ptr [rax + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t867;
    *(uint8_t*)0x7fff001feebe = t868;
    *(uint8_t*)0x7fff001feebd = t869;
    *(uint8_t*)0x7fff001feebc = t870;
    *(uint8_t*)0x7fff001feebb = t871;
    *(uint8_t*)0x7fff001feeba = t872;
    *(uint8_t*)0x7fff001feeb9 = t873;
    *(uint64_t*)0x7fff001feeb8 = v9520;

    // 0x180c388de: mov qword ptr [rax + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t874;
    *(uint8_t*)0x7fff001feec6 = t875;
    *(uint8_t*)0x7fff001feec5 = t876;
    *(uint8_t*)0x7fff001feec4 = t877;
    *(uint8_t*)0x7fff001feec3 = t878;
    *(uint8_t*)0x7fff001feec2 = t879;
    *(uint8_t*)0x7fff001feec1 = t880;
    *(uint64_t*)0x7fff001feec0 = v9533;

    // 0x180c388e9: mov qword ptr [rax + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t881;
    *(uint8_t*)0x7fff001feefe = t882;
    *(uint8_t*)0x7fff001feefd = t883;
    *(uint8_t*)0x7fff001feefc = t884;
    *(uint8_t*)0x7fff001feefb = t885;
    *(uint8_t*)0x7fff001feefa = t886;
    *(uint8_t*)0x7fff001feef9 = t887;
    *(uint64_t*)0x7fff001feef8 = v9546;

    // 0x180c388f0: mov qword ptr [rax + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t888;
    *(uint8_t*)0x7fff001fef0e = t889;
    *(uint8_t*)0x7fff001fef0d = t890;
    *(uint8_t*)0x7fff001fef0c = t891;
    *(uint8_t*)0x7fff001fef0b = t892;
    *(uint8_t*)0x7fff001fef0a = t893;
    *(uint8_t*)0x7fff001fef09 = t894;
    *(uint64_t*)0x7fff001fef08 = v8812;

    // 0x180c388f7: mov qword ptr [rax + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t895;
    *(uint8_t*)0x7fff001fef66 = t896;
    *(uint8_t*)0x7fff001fef65 = t897;
    *(uint8_t*)0x7fff001fef64 = t898;
    *(uint8_t*)0x7fff001fef63 = t899;
    *(uint8_t*)0x7fff001fef62 = t900;
    *(uint8_t*)0x7fff001fef61 = t901;
    *(uint64_t*)0x7fff001fef60 = v8960;

    // 0x180c388fe: mov qword ptr [rax + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t902;
    *(uint8_t*)0x7fff001fef7e = t903;
    *(uint8_t*)0x7fff001fef7d = t904;
    *(uint8_t*)0x7fff001fef7c = t905;
    *(uint8_t*)0x7fff001fef7b = t906;
    *(uint8_t*)0x7fff001fef7a = t907;
    *(uint8_t*)0x7fff001fef79 = t908;
    *(uint64_t*)0x7fff001fef78 = v9063;

    // 0x180c389d9: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t909;
    *(uint8_t*)0x7fff001fefb6 = t910;
    *(uint8_t*)0x7fff001fefb5 = t911;
    *(uint8_t*)0x7fff001fefb4 = t912;
    *(uint8_t*)0x7fff001fefb3 = t913;
    *(uint8_t*)0x7fff001fefb2 = t914;
    *(uint8_t*)0x7fff001fefb1 = t915;
    *(uint64_t*)0x7fff001fefb0 = v9905;

    // 0x180c389fc: mov qword ptr [r11 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9936;

    // 0x180c38a6c: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x4b;
    *(uint8_t*)0x7fff001fefde = 0xba;
    *(uint8_t*)0x7fff001fefdd = 0xb4;
    *(uint8_t*)0x7fff001fefdc = 0xca;
    *(uint8_t*)0x7fff001fefdb = 0x34;
    *(uint8_t*)0x7fff001fefda = 0xbc;
    *(uint8_t*)0x7fff001fefd9 = 0xcd;
    *(uint64_t*)0x7fff001fefd8 = v10047;

    // 0x1803cc76f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x1803cc774;

    // 0x1803cc77c: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xc7;
    *(uint64_t*)0x7fff001feff8 = 0x1803cc77e;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;
```
