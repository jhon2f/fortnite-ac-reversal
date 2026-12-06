# Devirtualized pseudocode — chain driver_1403feff2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403feff2` |
| seed | `0x3fa58554d0498d21` |
| insns_emulated | `3533` |
| expected_insns | `985` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x99b36212c1b47a6e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 966 |
| raw mem_writes | 5996 |
| stmts after lifting | 2128 |
| constant-only writes before fold | 1110 |
| constant-only writes after fold  | 1110 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 537 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0xa1125e4065e5768a
   rcx = 0x59ae58d7fd7be0fb
   rdx = 0x99b36212c1b46738
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x99b36212c1b47a70
```

## CSE common sub-expressions

```
    t1 = (v3632 ^ v3630)
    t2 = (v3634 * v3630)
    t3 = (v3645 >> 0x3c)
    t4 = (v3654 >> 0x20)
    t5 = (v3656 >> (zext<64>(extract<7:0>(v3647)) & 0x3f))
    t6 = (v3663 ^ v3641)
    t7 = (v3679 ^ v3677)
    t8 = (v3681 * v3677)
    t9 = (v3692 >> 0x3c)
   t10 = (v3701 >> 0x20)
   t11 = (v3703 >> (zext<64>(extract<7:0>(v3694)) & 0x3f))
   t12 = (v3670 * v3630)
   t13 = (v3710 ^ v3688)
   t14 = (v3721 * v3677)
   t15 = (v3717 ^ v3728)
   t16 = (v3741 ^ v3739)
   t17 = (v3745 * v3739)
   t18 = (v3756 >> 0x3c)
   t19 = (v3765 >> 0x20)
   t20 = (v3767 >> (zext<64>(extract<7:0>(v3758)) & 0x3f))
   t21 = (v3781 ^ v3732)
   t22 = (v3774 ^ v3752)
   t23 = (v3801 * v3739)
   t24 = (v3808 ^ v3728)
   t25 = (v3819 ^ v3812)
   t26 = (v3843 ^ v3841)
   t27 = (v3856 * v3841)
   t28 = (v3867 >> 0x3c)
   t29 = (v3876 >> 0x20)
   t30 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t31 = (v3885 ^ v3863)
   t32 = (v3892 * v3841)
   t33 = (v3899 ^ v3728)
   t34 = (v3910 ^ v3903)
   t35 = (v3972 | v3783)
   t36 = (v3974 | v3919)
   t37 = concat(0x0, ((v3993 == 1) ? 0x1 : 0x0))
   t38 = (v4001 ^ v3999)
   t39 = (v4003 * v3999)
   t40 = (v4014 >> 0x3c)
   t41 = (v4023 >> 0x20)
   t42 = (v4025 >> (zext<64>(extract<7:0>(v4016)) & 0x3f))
   t43 = (v4032 ^ v4010)
   t44 = (v4057 * v3999)
   t45 = (v4064 ^ v3728)
   t46 = (v4091 + v4083)
   t47 = (v4119 ^ v4117)
   t48 = (v4123 * v4117)
   t49 = (v4134 >> 0x3c)
   t50 = (v4143 >> 0x20)
   t51 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t52 = (v4161 ^ v4159)
   t53 = (v4165 * v4159)
   t54 = (v4176 >> 0x3c)
   t55 = (v4185 >> 0x20)
   t56 = (v4187 >> (zext<64>(extract<7:0>(v4178)) & 0x3f))
   t57 = (v4152 ^ v4130)
   t58 = (v4201 * v4117)
   t59 = (v4194 ^ v4172)
   t60 = (v4212 * v4159)
   t61 = (v4219 ^ v4208)
   t62 = (v4230 ^ v4223)
   t63 = (v4243 ^ v4239)
   t64 = (v4245 * v4239)
   t65 = (v4256 >> 0x3c)
   t66 = (v4265 >> 0x20)
   t67 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
   t68 = (v4274 ^ v4252)
   t69 = (v4281 * v4239)
   t70 = (v4288 ^ v4208)
   t71 = (v4299 ^ v4292)
   t72 = (v4301 | v4232)
   t73 = concat(extract<63:8>(v4232), ((v4349 == 1) ? 0x1 : 0x0))
   t74 = (v4355 ^ v4353)
   t75 = (v4368 * v4353)
   t76 = (v4379 >> 0x3c)
   t77 = (v4388 >> 0x20)
   t78 = (v4390 >> (zext<64>(extract<7:0>(v4381)) & 0x3f))
   t79 = concat(extract<63:8>(v4232), 0x0)
   t80 = (v4397 ^ v4375)
   t81 = (v4515 * v4353)
   t82 = (v4522 ^ v4208)
   t83 = concat(0x0, ((v4541 == 1) ? 0x1 : 0x0))
   t84 = (v4241 ^ v4569)
   t85 = (v4571 * v4569)
   t86 = (v4582 >> 0x3c)
   t87 = (v4591 >> 0x20)
   t88 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
   t89 = (v4600 ^ v4578)
   t90 = (v4607 * v4569)
   t91 = (v4614 ^ v4208)
   t92 = (v4654 + v4646)
   t93 = zext<?>(v5196)
   t94 = zext<?>(v5199)
   t95 = zext<?>(v5207)
   t96 = zext<?>(v5218)
   t97 = zext<?>(v5223)
   t98 = zext<?>(v5231)
   t99 = zext<?>(v5240)
  t100 = zext<?>(v5243)
  t101 = zext<?>(v5252)
  t102 = (v5260 >> 0x1d)
  t103 = (v5269 >> 0x1c)
  t104 = zext<?>(v5278)
  t105 = concat(0x0, ((v5295 == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, (((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5320)
  t108 = zext<?>(v5325)
  t109 = zext<?>(v5330)
  t110 = zext<?>(v5338)
  t111 = zext<?>(v5347)
  t112 = zext<?>(v5356)
  t113 = (v5348 << 0x1d)
  t114 = (v5253 | v5364)
  t115 = (v5378 >> 0x3a)
  t116 = (v5387 >> 0x39)
  t117 = concat(extract<63:8>(v5389), (extract<7:0>(v5389) & 0x1f))
  t118 = concat(0x144cd5, ((v5405 == 1) ? 0x1 : 0x0))
  t119 = concat(extract<63:8>(v5321), ((v5418 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, (((v5295 == 1) ? 0x1 : 0x0) & ((v5418 == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, ((((v5295 == 1) ? 0x1 : 0x0) & ((v5418 == 1) ? 0x1 : 0x0)) | ((v5405 == 1) ? 0x1 : 0x0)))
  t122 = zext<?>(v5436)
  t123 = zext<?>(v5445)
  t124 = concat(extract<63:8>(v5446), ((v5459 == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, ((((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0) & ((v5459 == 1) ? 0x1 : 0x0)))
  t126 = concat(extract<63:8>(v5446), (((~(v5472) & ~(v5476)) == 1) ? 0x1 : 0x0))
  t127 = concat(extract<63:8>(v5446), ((((~(v5472) & ~(v5476)) == 1) ? 0x1 : 0x0) | ((((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0) & ((v5459 == 1) ? 0x1 : 0x0))))
  t128 = concat(extract<63:8>(v5446), (((((~(v5472) & ~(v5476)) == 1) ? 0x1 : 0x0) | ((((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0) & ((v5459 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5389) & 0x1f)))
  t129 = concat(0x0, (((((v5295 == 1) ? 0x1 : 0x0) & ((v5418 == 1) ? 0x1 : 0x0)) | ((v5405 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5380)))
  t130 = (v5503 & v5371)
  t131 = concat(0x0, ((((((v5295 == 1) ? 0x1 : 0x0) & ((v5418 == 1) ? 0x1 : 0x0)) | ((v5405 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5380)) - (((((~(v5472) & ~(v5476)) == 1) ? 0x1 : 0x0) | ((((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0) & ((v5459 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5389) & 0x1f))))
  t132 = concat(0x0, (((((((v5295 == 1) ? 0x1 : 0x0) & ((v5418 == 1) ? 0x1 : 0x0)) | ((v5405 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5380)) - (((((~(v5472) & ~(v5476)) == 1) ? 0x1 : 0x0) | ((((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0) & ((v5459 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5389) & 0x1f))) + 0xf))
  t133 = zext<?>(v5529)
  t134 = (v5530 << 0x3a)
  t135 = (v5505 | v5532)
  t136 = (v5566 & v5194)
  t137 = (v5568 + v5568)
  t138 = (v5194 + v5583)
  t139 = (v5585 - v5575)
  t140 = (v5597 - v5539)
  t141 = (v5587 & v5623)
  t142 = (v5632 >> 0x25)
  t143 = (v5641 >> 0x24)
  t144 = zext<?>(v5650)
  t145 = zext<?>(v5653)
  t146 = zext<?>(v5669)
  t147 = (v5589 & v5623)
  t148 = zext<?>(v5693)
  t149 = zext<?>(v5702)
  t150 = (v5703 << 0x25)
  t151 = (v5678 - v5615)
  t152 = (v5718 + v5711)
  t153 = (v5776 - v5615)
  t154 = (v5797 + v5805)
  t155 = zext<?>(v5862)
  t156 = zext<?>(v5865)
  t157 = zext<?>(v5873)
  t158 = zext<?>(v5884)
  t159 = zext<?>(v5889)
  t160 = zext<?>(v5897)
  t161 = zext<?>(v5906)
  t162 = zext<?>(v5909)
  t163 = zext<?>(v5918)
  t164 = (v5926 >> 0x1e)
  t165 = zext<?>(v5935)
  t166 = concat(0x0, ((v5952 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, (((~(v5969) & ~(v5973)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v5977)
  t169 = zext<?>(v5988)
  t170 = zext<?>(v5993)
  t171 = zext<?>(v6001)
  t172 = zext<?>(v6010)
  t173 = zext<?>(v6019)
  t174 = (v6011 << 0x1e)
  t175 = (v5919 | v6027)
  t176 = (v6041 >> 0x3c)
  t177 = concat(extract<63:8>(v5978), ((v6055 == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((v5952 == 1) ? 0x1 : 0x0) & ((v6055 == 1) ? 0x1 : 0x0)))
  t179 = concat(0xc8796, ((v6070 == 1) ? 0x1 : 0x0))
  t180 = concat(0xc8796, (((v6070 == 1) ? 0x1 : 0x0) | (((v5952 == 1) ? 0x1 : 0x0) & ((v6055 == 1) ? 0x1 : 0x0))))
  t181 = concat(0xc8796, ((((v6070 == 1) ? 0x1 : 0x0) | (((v5952 == 1) ? 0x1 : 0x0) & ((v6055 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6043)))
  t182 = concat(extract<63:8>(v5994), (((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6103)
  t184 = zext<?>(v6112)
  t185 = concat(0x0, ((v6126 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, ((((~(v5969) & ~(v5973)) == 1) ? 0x1 : 0x0) & ((v6126 == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, (((((~(v5969) & ~(v5973)) == 1) ? 0x1 : 0x0) & ((v6126 == 1) ? 0x1 : 0x0)) | (((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0)))
  t188 = concat(0xc8796, (((((v6070 == 1) ? 0x1 : 0x0) | (((v5952 == 1) ? 0x1 : 0x0) & ((v6055 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6043)) - (((((~(v5969) & ~(v5973)) == 1) ? 0x1 : 0x0) & ((v6126 == 1) ? 0x1 : 0x0)) | (((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0))))
  t189 = (v6152 & v6034)
  t190 = (v6154 - v5615)
  t191 = zext<?>(v6170)
  t192 = (v6171 << 0x3c)
  t193 = (v6161 + v6173)
  t194 = (v6468 - v6506)
  t195 = (v6508 + v6499)
  t196 = (v6526 & v6524)
  t197 = (v6528 + v6528)
  t198 = (v5194 + v6524)
  t199 = (v6543 - v6535)
  t200 = (v6545 & v6561)
  t201 = (v5194 >> 0x23)
  t202 = zext<?>(v6577)
  t203 = (v6547 & v6561)
  t204 = concat(0x0, (((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6609)
  t206 = zext<?>(v6625)
  t207 = zext<?>(v6634)
  t208 = zext<?>(v6643)
  t209 = (v6644 << 0x24)
  t210 = (v6585 - v6506)
  t211 = (v6661 + v6652)
  t212 = (v6902 - v6749)
  t213 = (v6904 - v6895)
  t214 = (v6920 + v6912)
  t215 = (v6930 | v3821)
  t216 = (v6932 | v3783)
  t217 = concat(extract<63:8>(v6741), ((v6953 == 0) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v6741), (((v6953 == 0) ? 0x1 : 0x0) | 0x1))
  t219 = concat(extract<63:8>(v6741), ((((v6953 == 0) ? 0x1 : 0x0) | 0x1) & 0x25))
  t220 = zext<?>(v7048)
  t221 = (v7058 * v6922)
  t222 = (v7065 + v7079)
  t223 = (v7168 - v7170)
  t224 = (v7079 - v7186)
  t225 = (v7283 - v7186)
  t226 = (v7395 + v7380)
  t227 = (v7427 - v7186)
  t228 = (v7560 - v7558)
  t229 = (v7570 + v7562)
  t230 = (v7996 * v7994)
  t231 = (v8002 >> 0x20)
  t232 = (v8011 >> 0x3c)
  t233 = (v8004 >> (zext<64>(extract<7:0>(v8013)) & 0x3f))
  t234 = (v8020 ^ v7998)
  t235 = (v8027 * v7994)
  t236 = (v8034 ^ v7992)
  t237 = concat(extract<63:8>(v7932), 0x0)
  t238 = (v8049 * v8038)
  t239 = (v8055 ^ v7992)
  t240 = (v8057 ^ v8051)
  t241 = (v8071 * v8038)
  t242 = (v8077 - v8073)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2403)
  t307 = extract<55:48>(v2403)
  t308 = extract<47:40>(v2403)
  t309 = extract<39:32>(v2403)
  t310 = extract<31:24>(v2403)
  t311 = extract<23:16>(v2403)
  t312 = extract<15:8>(v2403)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = extract<63:56>(v3783)
  t328 = extract<55:48>(v3783)
  t329 = extract<47:40>(v3783)
  t330 = extract<39:32>(v3783)
  t331 = extract<31:24>(v3783)
  t332 = extract<23:16>(v3783)
  t333 = extract<15:8>(v3783)
  t334 = extract<63:56>(v3821)
  t335 = extract<55:48>(v3821)
  t336 = extract<47:40>(v3821)
  t337 = extract<39:32>(v3821)
  t338 = extract<31:24>(v3821)
  t339 = extract<23:16>(v3821)
  t340 = extract<15:8>(v3821)
  t341 = extract<63:56>(v3743)
  t342 = extract<55:48>(v3743)
  t343 = extract<47:40>(v3743)
  t344 = extract<39:32>(v3743)
  t345 = extract<31:24>(v3743)
  t346 = extract<23:16>(v3743)
  t347 = extract<15:8>(v3743)
  t348 = extract<63:56>(v3912)
  t349 = extract<55:48>(v3912)
  t350 = extract<47:40>(v3912)
  t351 = extract<39:32>(v3912)
  t352 = extract<31:24>(v3912)
  t353 = extract<23:16>(v3912)
  t354 = extract<15:8>(v3912)
  t355 = extract<63:56>(v4241)
  t356 = extract<55:48>(v4241)
  t357 = extract<47:40>(v4241)
  t358 = extract<39:32>(v4241)
  t359 = extract<31:24>(v4241)
  t360 = extract<23:16>(v4241)
  t361 = extract<15:8>(v4241)
  t362 = extract<63:56>(v4417)
  t363 = extract<55:48>(v4417)
  t364 = extract<47:40>(v4417)
  t365 = extract<39:32>(v4417)
  t366 = extract<31:24>(v4417)
  t367 = extract<23:16>(v4417)
  t368 = extract<15:8>(v4417)
  t369 = extract<63:56>(v4430)
  t370 = extract<55:48>(v4430)
  t371 = extract<47:40>(v4430)
  t372 = extract<39:32>(v4430)
  t373 = extract<31:24>(v4430)
  t374 = extract<23:16>(v4430)
  t375 = extract<15:8>(v4430)
  t376 = extract<63:56>(v4456)
  t377 = extract<55:48>(v4456)
  t378 = extract<47:40>(v4456)
  t379 = extract<39:32>(v4456)
  t380 = extract<31:24>(v4456)
  t381 = extract<23:16>(v4456)
  t382 = extract<15:8>(v4456)
  t383 = extract<63:56>(v4469)
  t384 = extract<55:48>(v4469)
  t385 = extract<47:40>(v4469)
  t386 = extract<39:32>(v4469)
  t387 = extract<31:24>(v4469)
  t388 = extract<23:16>(v4469)
  t389 = extract<15:8>(v4469)
  t390 = extract<63:56>(v4482)
  t391 = extract<55:48>(v4482)
  t392 = extract<47:40>(v4482)
  t393 = extract<39:32>(v4482)
  t394 = extract<31:24>(v4482)
  t395 = extract<23:16>(v4482)
  t396 = extract<15:8>(v4482)
  t397 = (v4526 - v4533)
  t398 = extract<63:56>(v4618)
  t399 = extract<55:48>(v4618)
  t400 = extract<47:40>(v4618)
  t401 = extract<39:32>(v4618)
  t402 = extract<31:24>(v4618)
  t403 = extract<23:16>(v4618)
  t404 = extract<15:8>(v4618)
  t405 = extract<31:0>(v5194)
  t406 = (v5196 & 0x420d797)
  t407 = (v5199 + v5199)
  t408 = extract<31:0>((v5194 + v5216))
  t409 = (v5218 & 0x1fffffff)
  t410 = -(v5207)
  t411 = extract<31:0>((v5194 + v5232))
  t412 = (v5240 + 0x1420d797)
  t413 = (v5243 & 0x1fffffff)
  t414 = (extract<31:0>(v5271) & 0x899ab0f)
  t415 = (v5223 - 0x1420d797)
  t416 = (v5252 - v5223)
  t417 = extract<31:0>((v5301 + v5262))
  t418 = extract<31:0>((v5321 + v5323))
  t419 = (v5325 & 0x1fffffff)
  t420 = (v5325 - v5278)
  t421 = (v5338 - extract<31:0>(v5318))
  t422 = (0x1fffffff & v5347)
  t423 = (v5330 - 0x144cd587)
  t424 = (v5320 & 0x1fffffff)
  t425 = (v5278 + extract<31:0>(v5318))
  t426 = -(v5436)
  t427 = (v5445 & 0x1fffffff)
  t428 = (v5356 - v5330)
  t429 = (((((((v5295 == 1) ? 0x1 : 0x0) & ((v5418 == 1) ? 0x1 : 0x0)) | ((v5405 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5380)) - (((((~(v5472) & ~(v5476)) == 1) ? 0x1 : 0x0) | ((((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0) & ((v5459 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5389) & 0x1f))) + 0xf)
  t430 = zext<?>(v5528)
  t431 = extract<31:0>(v5643)
  t432 = (v5650 & 0x3325ee3)
  t433 = (v5625 - v5583)
  t434 = (extract<31:0>(v5634) + zext<?>(v5663))
  t435 = (v5625 - v5678)
  t436 = (v5669 - (v5653 + zext<?>(v5687)))
  t437 = (v5693 + 0x5992f71)
  t438 = extract<63:56>(v5831)
  t439 = extract<55:48>(v5831)
  t440 = extract<47:40>(v5831)
  t441 = extract<39:32>(v5831)
  t442 = extract<31:24>(v5831)
  t443 = extract<23:16>(v5831)
  t444 = extract<15:8>(v5831)
  t445 = (v5862 & 0xce1d6ae)
  t446 = (v5865 + v5865)
  t447 = extract<31:0>((v5194 + v5882))
  t448 = (v5884 & 0x3fffffff)
  t449 = -(v5873)
  t450 = extract<31:0>((v5194 + v5898))
  t451 = (v5906 + 0x2ce1d6ae)
  t452 = (v5909 & 0x3fffffff)
  t453 = (extract<31:0>(v5262) & 0x190f2d3f)
  t454 = (v5889 - 0x2ce1d6ae)
  t455 = (v5918 - v5889)
  t456 = (extract<31:0>(v5928) + extract<31:0>(v5958))
  t457 = extract<31:0>((v5978 + v5986))
  t458 = (v5988 & 0x3fffffff)
  t459 = (v5988 - v5935)
  t460 = (v6001 - extract<31:0>(v5975))
  t461 = (0x3fffffff & v6010)
  t462 = (v5977 & 0x3fffffff)
  t463 = (v5993 - 0xc87969f)
  t464 = (v6019 - v5993)
  t465 = (v5935 + extract<31:0>(v5975))
  t466 = -(v6103)
  t467 = (v6112 & 0x3fffffff)
  t468 = (((((v6070 == 1) ? 0x1 : 0x0) | (((v5952 == 1) ? 0x1 : 0x0) & ((v6055 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6043)) - (((((~(v5969) & ~(v5973)) == 1) ? 0x1 : 0x0) & ((v6126 == 1) ? 0x1 : 0x0)) | (((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0)))
  t469 = zext<?>(v6169)
  t470 = extract<63:56>(v6250)
  t471 = extract<55:48>(v6250)
  t472 = extract<47:40>(v6250)
  t473 = extract<39:32>(v6250)
  t474 = extract<31:24>(v6250)
  t475 = extract<23:16>(v6250)
  t476 = extract<15:8>(v6250)
  t477 = (extract<31:0>(v6570) & 0x539dff2)
  t478 = (v6585 - v6563)
  t479 = (extract<31:0>(v6607) | v6577)
  t480 = (v6563 - v6524)
  t481 = (extract<31:0>(v5643) + zext<?>(v6619))
  t482 = (v6625 - v6609)
  t483 = (v6634 + 0x29ceff9)
  t484 = extract<63:56>(v6985)
  t485 = extract<55:48>(v6985)
  t486 = extract<47:40>(v6985)
  t487 = extract<39:32>(v6985)
  t488 = extract<31:24>(v6985)
  t489 = extract<23:16>(v6985)
  t490 = extract<15:8>(v6985)
  t491 = extract<63:56>(v6741)
  t492 = extract<55:48>(v6741)
  t493 = extract<47:40>(v6741)
  t494 = extract<39:32>(v6741)
  t495 = extract<31:24>(v6741)
  t496 = extract<23:16>(v6741)
  t497 = extract<15:8>(v6741)
  t498 = ((((v6953 == 0) ? 0x1 : 0x0) | 0x1) & 0x25)
  t499 = zext<?>(v7047)
  t500 = extract<63:56>(v7160)
  t501 = extract<55:48>(v7160)
  t502 = extract<47:40>(v7160)
  t503 = extract<39:32>(v7160)
  t504 = extract<31:24>(v7160)
  t505 = extract<23:16>(v7160)
  t506 = extract<15:8>(v7160)
  t507 = extract<63:56>(v7539)
  t508 = extract<55:48>(v7539)
  t509 = extract<47:40>(v7539)
  t510 = extract<39:32>(v7539)
  t511 = extract<31:24>(v7539)
  t512 = extract<23:16>(v7539)
  t513 = extract<15:8>(v7539)
  t514 = extract<63:56>(v7902)
  t515 = extract<55:48>(v7902)
  t516 = extract<47:40>(v7902)
  t517 = extract<39:32>(v7902)
  t518 = extract<31:24>(v7902)
  t519 = extract<23:16>(v7902)
  t520 = extract<15:8>(v7902)
  t521 = extract<63:56>(v7932)
  t522 = extract<55:48>(v7932)
  t523 = extract<47:40>(v7932)
  t524 = extract<39:32>(v7932)
  t525 = extract<31:24>(v7932)
  t526 = extract<23:16>(v7932)
  t527 = extract<15:8>(v7932)
  t528 = extract<7:0>(v8073)
  t529 = (0x2 * extract<7:0>(v8073))
  t530 = (0x3 * extract<7:0>(v8073))
  t531 = (0x4 * extract<7:0>(v8073))
  t532 = (0x5 * extract<7:0>(v8073))
  t533 = (0x6 * extract<7:0>(v8073))
  t534 = (0x7 * extract<7:0>(v8073))
  t535 = (0x8 * extract<7:0>(v8073))
  t536 = (0x9 * extract<7:0>(v8073))
  t537 = (0xa * extract<7:0>(v8073))
  t538 = (0xb * extract<7:0>(v8073))
  t539 = (0xc * extract<7:0>(v8073))
  t540 = (0xd * extract<7:0>(v8073))
  t541 = (0xe * extract<7:0>(v8073))
  t542 = (0xf * extract<7:0>(v8073))
  t543 = (0x10 * extract<7:0>(v8073))
  t544 = (0x11 * extract<7:0>(v8073))
  t545 = (0x12 * extract<7:0>(v8073))
  t546 = (0x13 * extract<7:0>(v8073))
  t547 = (0x14 * extract<7:0>(v8073))
  t548 = (0x15 * extract<7:0>(v8073))
  t549 = (0x16 * extract<7:0>(v8073))
  t550 = (0x17 * extract<7:0>(v8073))
  t551 = (0x18 * extract<7:0>(v8073))
  t552 = (0x19 * extract<7:0>(v8073))
  t553 = (0x1a * extract<7:0>(v8073))
  t554 = (0x1b * extract<7:0>(v8073))
  t555 = (0x1c * extract<7:0>(v8073))
  t556 = (0x1d * extract<7:0>(v8073))
  t557 = (0x1e * extract<7:0>(v8073))
  t558 = (0x1f * extract<7:0>(v8073))
  t559 = (0x20 * extract<7:0>(v8073))
  t560 = (0x21 * extract<7:0>(v8073))
  t561 = (0x22 * extract<7:0>(v8073))
  t562 = (0x23 * extract<7:0>(v8073))
  t563 = (0x24 * extract<7:0>(v8073))
  t564 = (0x25 * extract<7:0>(v8073))
  t565 = (0x26 * extract<7:0>(v8073))
  t566 = (0x27 * extract<7:0>(v8073))
  t567 = (0x28 * extract<7:0>(v8073))
  t568 = (0x29 * extract<7:0>(v8073))
  t569 = (0x2a * extract<7:0>(v8073))
  t570 = (0x2b * extract<7:0>(v8073))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423e939c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c266b1: mov rax, r12
    rax = v2673;

    // 0x141c266b4: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141c266c1: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141c266d1: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141c266d9: mov rdx, qword ptr [rax + 0x198]
    rdx = v2731;

    // 0x141c266e0: mov rbp, rax
    rbp = v2790;

    // 0x141c26774: add rsi, rax
    rsi = v2837;

    // 0x141c2679f: mov rbx, r8
    rbx = v3013;

    // 0x141c267b2: sub rcx, rax
    rcx = v3026;

    // 0x141c267ce: add rsi, rax
    rsi = v3067;

    // 0x141c267d1: add rsi, r8
    rsi = v3075;

    // 0x141c2680f: add rax, rcx
    rax = v3093;

    // 0x141c26836: sub r8, rcx
    r8 = v3179;

    // 0x141c2684d: add rax, rcx
    rax = v3209;

    // 0x141c2685d: add r11, r10
    r11 = v3227;

    // 0x141c2686a: mov r10, r12
    r10 = v2818;

    // 0x141c2686d: xor r10, rax
    r10 = v3243;

    // 0x141c26874: mov rcx, r10
    rcx = v3254;

    // 0x141c2687b: mov r8, r10
    r8 = v3254;

    // 0x141c2688f: mov r14, r12
    r14 = v2818;

    // 0x141c26892: xor r14, rbx
    r14 = v3283;

    // 0x141c26899: mov rcx, r14
    rcx = v3294;

    // 0x141c268a0: mov r15, r14
    r15 = v3294;

    // 0x141c268c2: mov r10, r12
    r10 = v2818;

    // 0x141c268c5: xor r10, rax
    r10 = v3345;

    // 0x141c268cc: mov rcx, r10
    rcx = v3356;

    // 0x141c268d3: mov rbx, r10
    rbx = v3356;

    // 0x141c268da: shr rbx, cl
    rbx = v3371;

    // 0x141c268f1: mov r10, r12
    r10 = v2818;

    // 0x141c268f4: mov r13, r12
    r13 = v2818;

    // 0x141c268fc: xor r10, rax
    r10 = v3403;

    // 0x141c26903: mov rcx, r10
    rcx = v3427;

    // 0x141c2690a: mov r14, r10
    r14 = v3427;

    // 0x141c26962: mov r14, r13
    r14 = v3407;

    // 0x141c26965: xor r14, r10
    r14 = v3536;

    // 0x141c2696c: mov rcx, r14
    rcx = v3547;

    // 0x141c26973: mov r15, r14
    r15 = v3547;

    // 0x141c2699e: mov r13, rcx
    r13 = v3608;

    // 0x141c269a6: mov rax, qword ptr [rbp + 0x88]
    rax = v2058;

    // 0x141c269b7: mov r10, rax
    r10 = v3628;

    // 0x141c269ba: xor r10, rbx
    r10 = t1;

    // 0x141c269bd: imul r10, rbx
    r10 = t2;

    // 0x141c269c1: mov rcx, r10
    rcx = v3641;

    // 0x141c269c4: shr rcx, 0x3c
    rcx = t3;

    // 0x141c269c8: mov r8, r10
    r8 = v3641;

    // 0x141c269cb: shr r8, 0x20
    r8 = t4;

    // 0x141c269cf: shr r8, cl
    r8 = t5;

    // 0x141c269d2: xor r8, r10
    r8 = t6;

    // 0x141c269df: mov r15, rax
    r15 = v3628;

    // 0x141c269e2: xor r15, r14
    r15 = t7;

    // 0x141c269e5: imul r15, r14
    r15 = t8;

    // 0x141c269e9: mov rcx, r15
    rcx = v3688;

    // 0x141c269ec: shr rcx, 0x3c
    rcx = t9;

    // 0x141c269f0: mov r10, r15
    r10 = v3688;

    // 0x141c269f3: shr r10, 0x20
    r10 = t10;

    // 0x141c269f7: shr r10, cl
    r10 = t11;

    // 0x141c269fa: imul r8, rbx
    r8 = t12;

    // 0x141c269fe: xor r10, r15
    r10 = t13;

    // 0x141c26a01: imul r10, r14
    r10 = t14;

    // 0x141c26a05: xor r8, r10
    r8 = t15;

    // 0x141c26a12: mov r14, rax
    r14 = v3628;

    // 0x141c26a15: mov rbp, rax
    rbp = v3628;

    // 0x141c26a18: xor r14, rbx
    r14 = t16;

    // 0x141c26a1b: imul r14, rbx
    r14 = t17;

    // 0x141c26a1f: mov rcx, r14
    rcx = v3752;

    // 0x141c26a22: shr rcx, 0x3c
    rcx = t18;

    // 0x141c26a26: mov r15, r14
    r15 = v3752;

    // 0x141c26a29: shr r15, 0x20
    r15 = t19;

    // 0x141c26a2d: shr r15, cl
    r15 = t20;

    // 0x141c26a3a: xor rax, r8
    rax = t21;

    // 0x141c26a45: xor r15, r14
    r15 = t22;

    // 0x141c26a48: imul r15, rbx
    r15 = t23;

    // 0x141c26a4c: xor r15, r10
    r15 = t24;

    // 0x141c26a59: xor rcx, r15
    rcx = t25;

    // 0x141c26a5c: mov r15, rcx
    r15 = v3821;

    // 0x141c26a71: mov rbx, rbp
    rbx = v3743;

    // 0x141c26a7c: xor rbx, r8
    rbx = t26;

    // 0x141c26a7f: imul rbx, r8
    rbx = t27;

    // 0x141c26a83: mov rcx, rbx
    rcx = v3863;

    // 0x141c26a86: shr rcx, 0x3c
    rcx = t28;

    // 0x141c26a8a: mov r14, rbx
    r14 = v3863;

    // 0x141c26a8d: shr r14, 0x20
    r14 = t29;

    // 0x141c26a91: shr r14, cl
    r14 = t30;

    // 0x141c26a94: xor r14, rbx
    r14 = t31;

    // 0x141c26a97: imul r14, r8
    r14 = t32;

    // 0x141c26a9b: xor r14, r10
    r14 = t33;

    // 0x141c26aa8: xor rcx, r14
    rcx = t34;

    // 0x141c26aab: mov r14, rcx
    r14 = v3912;

    // 0x141c26ac9: sub r8, r12
    r8 = v3945;

    // 0x141c26ad8: mov rcx, r15
    rcx = v3828;

    // 0x141c26adb: or rcx, rax
    rcx = t35;

    // 0x141c26ae0: or rcx, r14
    rcx = t36;

    // 0x141c26ae3: sete bl
    rbx = t37;

    // 0x141c26ae6: mov r13, rbx
    r13 = v3995;

    // 0x141c26af3: mov r14, rbp
    r14 = v3743;

    // 0x141c26af6: xor r14, rbx
    r14 = t38;

    // 0x141c26af9: imul r14, rbx
    r14 = t39;

    // 0x141c26afd: mov rcx, r14
    rcx = v4010;

    // 0x141c26b00: shr rcx, 0x3c
    rcx = t40;

    // 0x141c26b04: mov r15, r14
    r15 = v4010;

    // 0x141c26b07: shr r15, 0x20
    r15 = t41;

    // 0x141c26b0b: shr r15, cl
    r15 = t42;

    // 0x141c26b16: xor r15, r14
    r15 = t43;

    // 0x141c26b19: imul r15, rbx
    r15 = t44;

    // 0x141c26b1d: xor r15, r10
    r15 = t45;

    // 0x141c26b20: add r8, r12
    r8 = v3932;

    // 0x141c26b23: sub r15, r8
    r15 = v4068;

    // 0x141c26b30: add rbp, r15
    rbp = t46;

    // 0x141c26b37: add rbp, r8
    rbp = v4075;

    // 0x141c26b3a: mov r12, qword ptr [rsp + 0x50]
    r12 = v2790;

    // 0x141c26b3f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141c26b51: mov r9, rcx
    r9 = v4115;

    // 0x141c26b54: mov r15, rcx
    r15 = v4115;

    // 0x141c26b57: xor r9, r8
    r9 = t47;

    // 0x141c26b5a: imul r9, r8
    r9 = t48;

    // 0x141c26b5e: mov rcx, r9
    rcx = v4130;

    // 0x141c26b61: shr rcx, 0x3c
    rcx = t49;

    // 0x141c26b65: mov rbx, r9
    rbx = v4130;

    // 0x141c26b68: shr rbx, 0x20
    rbx = t50;

    // 0x141c26b6c: shr rbx, cl
    rbx = t51;

    // 0x141c26b79: mov r14, r15
    r14 = v4121;

    // 0x141c26b7c: mov r13, r15
    r13 = v4121;

    // 0x141c26b7f: xor r14, r10
    r14 = t52;

    // 0x141c26b82: imul r14, r10
    r14 = t53;

    // 0x141c26b86: mov rcx, r14
    rcx = v4172;

    // 0x141c26b89: shr rcx, 0x3c
    rcx = t54;

    // 0x141c26b8d: mov r15, r14
    r15 = v4172;

    // 0x141c26b90: shr r15, 0x20
    r15 = t55;

    // 0x141c26b94: shr r15, cl
    r15 = t56;

    // 0x141c26b97: xor rbx, r9
    rbx = t57;

    // 0x141c26b9a: imul rbx, r8
    rbx = t58;

    // 0x141c26b9e: xor r15, r14
    r15 = t59;

    // 0x141c26ba1: imul r15, r10
    r15 = t60;

    // 0x141c26ba5: xor r15, rbx
    r15 = t61;

    // 0x141c26bb2: xor r8, r15
    r8 = t62;

    // 0x141c26bbf: mov r15, r13
    r15 = v4163;

    // 0x141c26bc2: mov r10, r13
    r10 = v4163;

    // 0x141c26bc5: xor r10, r9
    r10 = t63;

    // 0x141c26bc8: imul r10, r9
    r10 = t64;

    // 0x141c26bcc: mov rcx, r10
    rcx = v4252;

    // 0x141c26bcf: shr rcx, 0x3c
    rcx = t65;

    // 0x141c26bd3: mov r14, r10
    r14 = v4252;

    // 0x141c26bd6: shr r14, 0x20
    r14 = t66;

    // 0x141c26bda: shr r14, cl
    r14 = t67;

    // 0x141c26bdd: xor r14, r10
    r14 = t68;

    // 0x141c26be0: imul r14, r9
    r14 = t69;

    // 0x141c26be4: xor r14, rbx
    r14 = t70;

    // 0x141c26bf1: xor rcx, r14
    rcx = t71;

    // 0x141c26c04: sub r13, rbp
    r13 = v4317;

    // 0x141c26c14: or rcx, r8
    rcx = t72;

    // 0x141c26c17: sete r8b
    r8 = t73;

    // 0x141c26c25: mov r10, r15
    r10 = v4241;

    // 0x141c26c2d: xor r10, r9
    r10 = t74;

    // 0x141c26c30: imul r10, r9
    r10 = t75;

    // 0x141c26c34: mov rcx, r10
    rcx = v4375;

    // 0x141c26c37: shr rcx, 0x3c
    rcx = t76;

    // 0x141c26c3b: mov r14, r10
    r14 = v4375;

    // 0x141c26c3e: shr r14, 0x20
    r14 = t77;

    // 0x141c26c42: shr r14, cl
    r14 = t78;

    // 0x141c26c45: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141c26c4e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c26c58: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141c26c72: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c26c82: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c26c92: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c26cb0: and r8b, dil
    r8 = t79;

    // 0x141c26cb3: xor r14, r10
    r14 = t80;

    // 0x141c26cb6: imul r14, r9
    r14 = t81;

    // 0x141c26cba: xor r14, rbx
    r14 = t82;

    // 0x141c26ccf: sete sil
    rsi = t83;

    // 0x141c26cd9: mov r14, rsi
    r14 = v4549;

    // 0x141c26ceb: xor r15, rsi
    r15 = t84;

    // 0x141c26cee: imul r15, rsi
    r15 = t85;

    // 0x141c26cf2: mov rcx, r15
    rcx = v4578;

    // 0x141c26cf5: shr rcx, 0x3c
    rcx = t86;

    // 0x141c26cf9: mov r8, r15
    r8 = v4578;

    // 0x141c26cfc: shr r8, 0x20
    r8 = t87;

    // 0x141c26d00: shr r8, cl
    r8 = t88;

    // 0x141c26d03: xor r8, r15
    r8 = t89;

    // 0x141c26d06: imul r8, rsi
    r8 = t90;

    // 0x141c26d0a: xor r8, rbx
    r8 = t91;

    // 0x141c26d15: mov rcx, r8
    rcx = v4618;

    // 0x141c26d18: sub rcx, rbp
    rcx = v4636;

    // 0x141c26d1b: sub rcx, r13
    rcx = v4638;

    // 0x141c26d28: add rsi, rcx
    rsi = t92;

    // 0x141c26d35: mov rax, qword ptr [rsp + 0x40]
    rax = v2818;

    // 0x141c26d3a: mov rdi, rax
    rdi = v4666;

    // 0x141c26d3d: xor rdi, r9
    rdi = v4664;

    // 0x141c26d44: mov rcx, rdi
    rcx = v4677;

    // 0x141c26d4b: mov r8, rdi
    r8 = v4677;

    // 0x141c26d62: mov r11, rax
    r11 = v4666;

    // 0x141c26d65: xor r11, r10
    r11 = v4713;

    // 0x141c26d6c: mov rcx, r11
    rcx = v4724;

    // 0x141c26d73: mov rdi, r11
    rdi = v4724;

    // 0x141c26d95: mov r10, rax
    r10 = v4666;

    // 0x141c26d98: xor r10, r9
    r10 = v4775;

    // 0x141c26d9f: mov rcx, r10
    rcx = v4786;

    // 0x141c26da6: mov r11, r10
    r11 = v4786;

    // 0x141c26dd8: mov r12, rdx
    r12 = v2820;

    // 0x141c26df0: mov r15, qword ptr [rsp + 0x18]
    r15 = v3015;

    // 0x141c26dfc: add r14, rbp
    r14 = v4105;

    // 0x141c26e09: sub r9, r14
    r9 = v4902;

    // 0x141c26e28: mov r10, rax
    r10 = v4666;

    // 0x141c26e2b: xor r10, r8
    r10 = v4938;

    // 0x141c26e32: mov rcx, r10
    rcx = v4949;

    // 0x141c26e39: mov r11, r10
    r11 = v4949;

    // 0x141c26e62: mov r11, rdx
    r11 = v5020;

    // 0x141c26e6f: xor rax, rdx
    rax = v5024;

    // 0x141c26e76: mov rcx, rax
    rcx = v5033;

    // 0x141c26e7d: mov r10, rax
    r10 = v5033;

    // 0x141c26ea4: mov rcx, r10
    rcx = v5093;

    // 0x141c26ea7: sub rcx, rbp
    rcx = v5111;

    // 0x141c26eaa: sub rcx, r13
    rcx = v5113;

    // 0x141c26ead: sub rcx, rsi
    rcx = v5121;

    // 0x141c26eb0: sub rcx, r9
    rcx = v5129;

    // 0x141c26ec0: add r14, qword ptr [rsp + 0x68]
    r14 = v4404;

    // 0x141c26ec5: add r14, r9
    r14 = v5155;

    // 0x141c26ecc: add r14, rax
    r14 = v5163;

    // 0x141c26ed7: mov r14, qword ptr [rsp + 0x88]
    r14 = v3743;

    // 0x141c26edf: mov eax, r14d
    rax = t93;

    // 0x141c26ee2: and eax, 0x420d797
    rax = t94;

    // 0x141c26ee7: add eax, eax
    rax = t95;

    // 0x141c26eee: lea ebx, [r14 + rdi]
    rbx = t96;

    // 0x141c26ef7: and ebx, ecx
    rbx = t97;

    // 0x141c26ef9: neg eax
    rax = t98;

    // 0x141c26efb: lea edx, [r14 + rax]
    rdx = t99;

    // 0x141c26eff: add edx, 0x1420d797
    rdx = t100;

    // 0x141c26f05: and edx, ecx
    rdx = t101;

    // 0x141c26f07: mov r15, r14
    r15 = v5194;

    // 0x141c26f0a: shr r15, 0x1d
    r15 = t102;

    // 0x141c26f0e: mov rax, r14
    rax = v5194;

    // 0x141c26f11: shr rax, 0x1c
    rax = t103;

    // 0x141c26f15: and eax, 0x899ab0f
    rax = t104;

    // 0x141c26f1e: setb sil
    rsi = t105;

    // 0x141c26f26: seta dil
    rdi = t106;

    // 0x141c26f2a: lea r9d, [rsi + r15]
    r9 = t107;

    // 0x141c26f34: lea r8d, [r9 + r10]
    r8 = t108;

    // 0x141c26f38: mov ebx, r8d
    rbx = t108;

    // 0x141c26f3b: and ebx, ecx
    rbx = t109;

    // 0x141c26f3d: sub r8d, eax
    r8 = t110;

    // 0x141c26f40: sub r8d, edi
    r8 = t111;

    // 0x141c26f43: and ecx, r8d
    rcx = t112;

    // 0x141c26f46: shl r8, 0x1d
    r8 = t113;

    // 0x141c26f4a: or rdx, r8
    rdx = t114;

    // 0x141c26f4d: mov r8, r14
    r8 = v5194;

    // 0x141c26f50: shr r8, 0x3a
    r8 = t115;

    // 0x141c26f54: mov r11, r14
    r11 = v5194;

    // 0x141c26f57: shr r11, 0x39
    r11 = t116;

    // 0x141c26f5b: and r11b, 0x1f
    r11 = t117;

    // 0x141c26f62: setb r10b
    r10 = t118;

    // 0x141c26f6d: sete r9b
    r9 = t119;

    // 0x141c26f71: and sil, r9b
    rsi = t120;

    // 0x141c26f74: or sil, r10b
    rsi = t121;

    // 0x141c26f77: add eax, edi
    rax = t122;

    // 0x141c26f79: neg eax
    rax = t123;

    // 0x141c26f80: sete al
    rax = t124;

    // 0x141c26f83: and dil, al
    rdi = t125;

    // 0x141c26f88: seta al
    rax = t126;

    // 0x141c26f8b: or al, dil
    rax = t127;

    // 0x141c26f8e: add al, r11b
    rax = t128;

    // 0x141c26f91: add sil, r8b
    rsi = t129;

    // 0x141c26f9e: and r9, rdx
    r9 = t130;

    // 0x141c26fa1: sub sil, al
    rsi = t131;

    // 0x141c26fa4: add sil, 0xf
    rsi = t132;

    // 0x141c26fa8: movzx eax, sil
    rax = t133;

    // 0x141c26fac: shl rax, 0x3a
    rax = t134;

    // 0x141c26fb0: or r9, rax
    r9 = t135;

    // 0x141c26fb3: mov rdx, qword ptr [rsp + 0x10]
    rdx = v4039;

    // 0x141c26fb8: or rdx, qword ptr [rsp + 0x20]
    rdx = v3955;

    // 0x141c26fcc: and rax, r14
    rax = t136;

    // 0x141c26fcf: add rax, rax
    rax = t137;

    // 0x141c26fdc: lea r8, [r14 + rcx]
    r8 = t138;

    // 0x141c26fe0: mov rsi, r8
    rsi = v5585;

    // 0x141c26fe3: sub r8, rax
    r8 = t139;

    // 0x141c26fe6: mov rbp, qword ptr [rsp + 8]
    rbp = v4417;

    // 0x141c26feb: sub rbp, r9
    rbp = t140;

    // 0x141c26fee: mov rax, rbp
    rax = v5599;

    // 0x141c26ff1: mov r13, rbp
    r13 = v5599;

    // 0x141c26ffa: add r9, rax
    r9 = v5539;

    // 0x141c27007: and rsi, r10
    rsi = t141;

    // 0x141c2700a: mov rdi, r14
    rdi = v5194;

    // 0x141c2700d: shr rdi, 0x25
    rdi = t142;

    // 0x141c27011: mov rbp, r14
    rbp = v5194;

    // 0x141c27014: shr rbp, 0x24
    rbp = t143;

    // 0x141c27018: mov ebx, ebp
    rbx = t144;

    // 0x141c2701a: and ebx, 0x3325ee3
    rbx = t145;

    // 0x141c27023: adc edi, 0
    rdi = t146;

    // 0x141c27026: and r8, r10
    r8 = t147;

    // 0x141c2702c: sbb edi, ebx
    rdi = t148;

    // 0x141c2702e: add edi, 0x5992f71
    rdi = t149;

    // 0x141c27034: shl rdi, 0x25
    rdi = t150;

    // 0x141c27038: sub r8, r9
    r8 = t151;

    // 0x141c2703b: add r8, rdi
    r8 = t152;

    // 0x141c27042: add rax, r8
    rax = v5734;

    // 0x141c27045: sub r13, rax
    r13 = v5609;

    // 0x141c2705a: mov rax, qword ptr [rsp + 0x70]
    rax = v2792;

    // 0x141c27068: sub r11, r9
    r11 = t153;

    // 0x141c2706b: sub r11, r8
    r11 = v5789;

    // 0x141c27078: add r11, rax
    r11 = t154;

    // 0x141c27081: lea r10, [r9 + r8]
    r10 = v5615;

    // 0x141c27085: add r10, r11
    r10 = v5819;

    // 0x141c27088: mov rbx, r13
    rbx = v5746;

    // 0x141c2708b: sub rbx, r11
    rbx = v5829;

    // 0x141c27099: add r10, rbx
    r10 = v5821;

    // 0x141c2709c: mov eax, r14d
    rax = t155;

    // 0x141c2709f: and eax, 0xce1d6ae
    rax = t156;

    // 0x141c270a4: add eax, eax
    rax = t157;

    // 0x141c270ac: lea ecx, [r14 + r13]
    rcx = t158;

    // 0x141c270b5: and ecx, esi
    rcx = t159;

    // 0x141c270b7: neg eax
    rax = t160;

    // 0x141c270b9: lea edi, [r14 + rax]
    rdi = t161;

    // 0x141c270bd: add edi, 0x2ce1d6ae
    rdi = t162;

    // 0x141c270c3: and edi, esi
    rdi = t163;

    // 0x141c270c5: mov r12, r14
    r12 = v5194;

    // 0x141c270c8: shr r12, 0x1e
    r12 = t164;

    // 0x141c270cc: and r15d, 0x190f2d3f
    r15 = t165;

    // 0x141c270d8: setb dl
    rdx = t166;

    // 0x141c270df: seta al
    rax = t167;

    // 0x141c270e2: add r12d, edx
    r12 = t168;

    // 0x141c270ea: lea r13d, [r12 + rcx]
    r13 = t169;

    // 0x141c270ee: mov ecx, r13d
    rcx = t169;

    // 0x141c270f1: and ecx, esi
    rcx = t170;

    // 0x141c270f3: sub r13d, r15d
    r13 = t171;

    // 0x141c270f6: sub r13d, eax
    r13 = t172;

    // 0x141c270f9: and esi, r13d
    rsi = t173;

    // 0x141c270fc: shl r13, 0x1e
    r13 = t174;

    // 0x141c27100: or rdi, r13
    rdi = t175;

    // 0x141c27103: mov r13, r14
    r13 = v5194;

    // 0x141c27106: shr r13, 0x3c
    r13 = t176;

    // 0x141c27111: sete r12b
    r12 = t177;

    // 0x141c27115: and dl, r12b
    rdx = t178;

    // 0x141c27121: setb r12b
    r12 = t179;

    // 0x141c27125: or r12b, dl
    r12 = t180;

    // 0x141c27128: add r12b, r13b
    r12 = t181;

    // 0x141c2712d: seta cl
    rcx = t182;

    // 0x141c27130: add r15d, eax
    r15 = t183;

    // 0x141c27133: neg r15d
    r15 = t184;

    // 0x141c2713d: sete dl
    rdx = t185;

    // 0x141c27140: and al, dl
    rax = t186;

    // 0x141c27142: or al, cl
    rax = t187;

    // 0x141c27144: sub r12b, al
    r12 = t188;

    // 0x141c27151: and rax, rdi
    rax = t189;

    // 0x141c27154: sub rax, r9
    rax = t190;

    // 0x141c27157: movzx ecx, r12b
    rcx = t191;

    // 0x141c2715b: shl rcx, 0x3c
    rcx = t192;

    // 0x141c2715f: add rax, rcx
    rax = t193;

    // 0x141c27162: sub rax, r8
    rax = v6180;

    // 0x141c27165: sub rax, r11
    rax = v6188;

    // 0x141c27168: sub rax, rbx
    rax = v6196;

    // 0x141c2716b: mov rcx, qword ptr [rsp + 8]
    rcx = v5831;

    // 0x141c27170: sub rcx, rbx
    rcx = v6212;

    // 0x141c27173: mov r8, qword ptr [rsp + 0x48]
    r8 = v4912;

    // 0x141c2717c: add r10, rax
    r10 = v5854;

    // 0x141c2717f: sub rcx, rax
    rcx = v6214;

    // 0x141c27182: mov r9, qword ptr [rsp + 0x18]
    r9 = v5064;

    // 0x141c2718b: add rcx, r10
    rcx = v6228;

    // 0x141c27193: mov r13, qword ptr [rsp + 0x40]
    r13 = v2818;

    // 0x141c27198: mov rsi, r13
    rsi = v6269;

    // 0x141c271a9: mov rax, rsi
    rax = v6273;

    // 0x141c271af: mov rcx, rax
    rcx = v6284;

    // 0x141c271df: add rax, rcx
    rax = v6289;

    // 0x141c271ee: add rcx, rax
    rcx = v6360;

    // 0x141c271fe: add rsi, rsi
    rsi = v6372;

    // 0x141c27201: mov rdi, rcx
    rdi = v6362;

    // 0x141c27204: sub rcx, rsi
    rcx = v6362;

    // 0x141c2720a: mov rsi, rax
    rsi = v6344;

    // 0x141c27213: mov rdx, rax
    rdx = v6344;

    // 0x141c27247: mov r11, qword ptr [rsp + 0x98]
    r11 = v4430;

    // 0x141c2724f: sub rcx, r11
    rcx = t194;

    // 0x141c27252: add rcx, rsi
    rcx = t195;

    // 0x141c2725f: mov rsi, r14
    rsi = v5194;

    // 0x141c27262: and rsi, rdx
    rsi = t196;

    // 0x141c27265: add rsi, rsi
    rsi = t197;

    // 0x141c27268: lea rax, [r14 + rdx]
    rax = t198;

    // 0x141c2726c: mov rdi, rax
    rdi = v6543;

    // 0x141c2726f: sub rax, rsi
    rax = t199;

    // 0x141c27272: mov rbx, qword ptr [rsp + 0x10]
    rbx = v5548;

    // 0x141c27285: and rdi, rsi
    rdi = t200;

    // 0x141c27288: shr r14, 0x23
    r14 = t201;

    // 0x141c2728c: and r14d, 0x539dff2
    r14 = t202;

    // 0x141c27293: and rax, rsi
    rax = t203;

    // 0x141c2729b: seta sil
    rsi = t204;

    // 0x141c2729f: or esi, r14d
    rsi = t205;

    // 0x141c272a5: adc ebp, 0
    rbp = t206;

    // 0x141c272a8: sub ebp, esi
    rbp = t207;

    // 0x141c272aa: add ebp, 0x29ceff9
    rbp = t208;

    // 0x141c272b0: shl rbp, 0x24
    rbp = t209;

    // 0x141c272b4: mov rdx, r11
    rdx = v6506;

    // 0x141c272b7: sub rax, r11
    rax = t210;

    // 0x141c272ba: add rax, rbp
    rax = t211;

    // 0x141c272bd: sub rax, rcx
    rax = v6669;

    // 0x141c272c0: mov r11, qword ptr [rsp + 0x38]
    r11 = v4327;

    // 0x141c272c9: add rax, rcx
    rax = v6557;

    // 0x141c272cc: add rdx, rax
    rdx = v6659;

    // 0x141c272cf: mov rsi, rdx
    rsi = v6699;

    // 0x141c272d2: mov r10, r9
    r10 = v6244;

    // 0x141c272d5: or r10, r8
    r10 = v6222;

    // 0x141c272d8: mov rdx, r10
    rdx = v6711;

    // 0x141c272db: mov rcx, qword ptr [rsp + 0x30]
    rcx = v4549;

    // 0x141c272e0: or rdx, rcx
    rdx = v6720;

    // 0x141c272ea: add rax, rsi
    rax = v6707;

    // 0x141c272ed: mov r14, qword ptr [rsp + 0x70]
    r14 = v2792;

    // 0x141c272f2: mov rdx, qword ptr [rsp + 0xa0]
    rdx = v4443;

    // 0x141c27319: or rdi, qword ptr [rsp + 0x28]
    rdi = v2925;

    // 0x141c2731e: or rdi, rcx
    rdi = v6790;

    // 0x141c27321: or rdi, r10
    rdi = v6797;

    // 0x141c27324: imul rdi, rsi
    rdi = v6771;

    // 0x141c27328: mov rbp, qword ptr [rsp + 0x20]
    rbp = v5776;

    // 0x141c27340: mov r8, qword ptr [rsp + 0xa8]
    r8 = v4456;

    // 0x141c27348: sub r8, rsi
    r8 = v6837;

    // 0x141c2734b: or r10, r11
    r10 = v6685;

    // 0x141c2734e: mov rdi, rbx
    rdi = v6555;

    // 0x141c27351: mov r15, qword ptr [rsp + 0x60]
    r15 = v3608;

    // 0x141c27356: or rdi, r15
    rdi = v6856;

    // 0x141c27359: or rdi, r10
    rdi = v6847;

    // 0x141c2735c: or rdi, rcx
    rdi = v6720;

    // 0x141c2735f: mov rbx, rcx
    rbx = v6720;

    // 0x141c27366: add rdi, rsi
    rdi = v6835;

    // 0x141c2737b: mov r8, qword ptr [rsp + 0x58]
    r8 = v4241;

    // 0x141c27380: sub r8, r14
    r8 = t212;

    // 0x141c27383: sub r8, rsi
    r8 = t213;

    // 0x141c27390: add r9, r8
    r9 = t214;

    // 0x141c27393: mov r8, qword ptr [rsp + 0xc8]
    r8 = v3912;

    // 0x141c2739b: or r8, qword ptr [rsp + 0xd0]
    r8 = t215;

    // 0x141c273ab: or r8, qword ptr [rsp + 0xd8]
    r8 = t216;

    // 0x141c273bd: mov r8, qword ptr [rsp + 0x90]
    r8 = v5175;

    // 0x141c273d2: mov r8, qword ptr [rsp + 0x50]
    r8 = v2790;

    // 0x141c273da: mov rcx, qword ptr [rsp + 8]
    rcx = v6250;

    // 0x141c273f2: setne al
    rax = t217;

    // 0x141c273f5: or al, r11b
    rax = t218;

    // 0x141c273f8: and al, dl
    rax = t219;

    // 0x141c273fa: movzx r11d, al
    r11 = t220;

    // 0x141c273fe: or r11, rbx
    r11 = v7049;

    // 0x141c27401: or r11, r10
    r11 = v7051;

    // 0x141c27404: imul r11, r9
    r11 = t221;

    // 0x141c2743c: mov rax, r13
    rax = v7113;

    // 0x141c27442: mov rdi, rax
    rdi = v7124;

    // 0x141c27459: mov rax, rcx
    rax = v7089;

    // 0x141c27461: add r11, r9
    r11 = t222;

    // 0x141c27464: mov r13, qword ptr [rsp + 0xb8]
    r13 = v4482;

    // 0x141c2746c: mov rbp, qword ptr [rsp + 0xc0]
    rbp = v4469;

    // 0x141c27474: sub r13, rbp
    r13 = t223;

    // 0x141c27477: mov rsi, r15
    rsi = v6856;

    // 0x141c2747e: add rbp, rsi
    rbp = v7170;

    // 0x141c27481: sub r9, rbp
    r9 = t224;

    // 0x141c2748a: add rax, rdi
    rax = v7129;

    // 0x141c2749a: lea rcx, [rax + rdi]
    rcx = v7222;

    // 0x141c274a1: add rdi, rdi
    rdi = v7226;

    // 0x141c274a4: mov r10, rcx
    r10 = v7224;

    // 0x141c274a7: sub rcx, rdi
    rcx = v7224;

    // 0x141c274ad: mov rdi, rax
    rdi = v7206;

    // 0x141c274cf: mov rdx, r10
    rdx = v7276;

    // 0x141c274fd: sub rcx, rbp
    rcx = t225;

    // 0x141c27500: sub rcx, r9
    rcx = v7387;

    // 0x141c27503: add rcx, rdi
    rcx = t226;

    // 0x141c27506: add rsi, r9
    rsi = v7202;

    // 0x141c27509: sub r13, rsi
    r13 = v7172;

    // 0x141c2750c: mov rdx, qword ptr [rsp + 0x58]
    rdx = v4241;

    // 0x141c27511: sub rdx, rbp
    rdx = t227;

    // 0x141c27514: lea rax, [r9 + rbp]
    rax = v7186;

    // 0x141c27518: sub rdx, r9
    rdx = v7429;

    // 0x141c2751b: mov r11, qword ptr [rsp + 0x38]
    r11 = v4327;

    // 0x141c27524: add rax, rcx
    rax = v7437;

    // 0x141c27527: sub r13, rcx
    r13 = v7419;

    // 0x141c2752a: sub rdx, rcx
    rdx = v7439;

    // 0x141c2752d: mov rcx, r13
    rcx = v7461;

    // 0x141c27530: mov rdi, qword ptr [rsp + 0x30]
    rdi = v4549;

    // 0x141c27539: add rax, rcx
    rax = v7453;

    // 0x141c2753c: sub rdx, rcx
    rdx = v7469;

    // 0x141c2753f: sub r13, rcx
    r13 = v7461;

    // 0x141c27542: mov r9, qword ptr [rsp + 0x48]
    r9 = v4912;

    // 0x141c2754b: add rax, rdx
    rax = v7485;

    // 0x141c2754e: mov rcx, r13
    rcx = v7501;

    // 0x141c27551: sub rcx, rdx
    rcx = v7523;

    // 0x141c27554: mov r10, qword ptr [rsp + 0x18]
    r10 = v5064;

    // 0x141c2755d: add rcx, rax
    rcx = v7515;

    // 0x141c27567: mov rcx, qword ptr [rsp + 0xe8]
    rcx = v3492;

    // 0x141c2756f: mov rdx, qword ptr [rsp + 0xe0]
    rdx = v4618;

    // 0x141c27577: sub rdx, rcx
    rdx = t228;

    // 0x141c27584: add rax, rdx
    rax = t229;

    // 0x141c2758b: mov rsi, qword ptr [rsp + 0x68]
    rsi = v4404;

    // 0x141c27593: add rcx, rax
    rcx = v7586;

    // 0x141c275a3: mov rdx, rcx
    rdx = v7594;

    // 0x141c275b7: add rcx, rax
    rcx = v7616;

    // 0x141c27603: add rcx, rdx
    rcx = v7688;

    // 0x141c2760c: sub rdx, rcx
    rdx = v7684;

    // 0x141c27619: add rsi, rdx
    rsi = v7710;

    // 0x141c27620: sub rdx, rsi
    rdx = v7702;

    // 0x141c27623: add r12, rdx
    r12 = v6955;

    // 0x141c2762a: sub rdx, r12
    rdx = v7724;

    // 0x141c27637: add rdi, rdx
    rdi = v7752;

    // 0x141c2763e: sub rdx, rdi
    rdx = v7744;

    // 0x141c2764b: add r9, rdx
    r9 = v7774;

    // 0x141c27652: add rax, qword ptr [rsp + 0xf0]
    rax = v2805;

    // 0x141c2765a: add rax, rcx
    rax = v7788;

    // 0x141c2765d: add rax, rsi
    rax = v7796;

    // 0x141c27660: add rax, r12
    rax = v7804;

    // 0x141c27663: add rax, rdi
    rax = v7812;

    // 0x141c27666: add rax, r9
    rax = v7820;

    // 0x141c2767b: mov r12, r8
    r12 = v6972;

    // 0x141c27685: pop rbp
    rbp = v2057;

    // 0x140481419: mov rsp, r12
    rsp = v7854;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6985;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6741;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6827;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6885;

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
    rdi = v7160;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7539;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fb5e: mov rax, rcx
    rax = v7882;

    // 0x14008fb61: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fb6b: mov r9, rcx
    r9 = v7882;

    // 0x14008fb6e: imul r9, r8
    r9 = t230;

    // 0x14008fb72: mov r10, r9
    r10 = v7998;

    // 0x14008fb75: shr r10, 0x20
    r10 = t231;

    // 0x14008fb79: mov rcx, r9
    rcx = v7998;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t232;

    // 0x14008fb80: shr r10, cl
    r10 = t233;

    // 0x14008fb83: xor r10, r9
    r10 = t234;

    // 0x14008fb86: imul r10, r8
    r10 = t235;

    // 0x14008fb8a: xor r10, rax
    r10 = t236;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t237;

    // 0x14008fb90: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fba3: imul rdx, r10
    rdx = t238;

    // 0x14008fbb1: xor rcx, rax
    rcx = t239;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t240;

    // 0x14008fbc1: imul rax, r10
    rax = t241;

    // 0x14008fbcc: sub rdx, rax
    rdx = t242;

    // 0x14008fbcf: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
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
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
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
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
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
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001fef2f = t278;
    *(uint8_t*)0x7fff001fef2e = t279;
    *(uint8_t*)0x7fff001fef2d = t280;
    *(uint8_t*)0x7fff001fef2c = t281;
    *(uint8_t*)0x7fff001fef2b = t282;
    *(uint8_t*)0x7fff001fef2a = t283;
    *(uint8_t*)0x7fff001fef29 = t284;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t285;
    *(uint8_t*)0x7fff001fef3e = t286;
    *(uint8_t*)0x7fff001fef3d = t287;
    *(uint8_t*)0x7fff001fef3c = t288;
    *(uint8_t*)0x7fff001fef3b = t289;
    *(uint8_t*)0x7fff001fef3a = t290;
    *(uint8_t*)0x7fff001fef39 = t291;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t292;
    *(uint8_t*)0x7fff001fef46 = t293;
    *(uint8_t*)0x7fff001fef45 = t294;
    *(uint8_t*)0x7fff001fef44 = t295;
    *(uint8_t*)0x7fff001fef43 = t296;
    *(uint8_t*)0x7fff001fef42 = t297;
    *(uint8_t*)0x7fff001fef41 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t313;
    *(uint8_t*)0x7fff001fef9e = t314;
    *(uint8_t*)0x7fff001fef9d = t315;
    *(uint8_t*)0x7fff001fef9c = t316;
    *(uint8_t*)0x7fff001fef9b = t317;
    *(uint8_t*)0x7fff001fef9a = t318;
    *(uint8_t*)0x7fff001fef99 = t319;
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
    *(uint8_t*)0x7fff001fefb7 = t320;
    *(uint8_t*)0x7fff001fefb6 = t321;
    *(uint8_t*)0x7fff001fefb5 = t322;
    *(uint8_t*)0x7fff001fefb4 = t323;
    *(uint8_t*)0x7fff001fefb3 = t324;
    *(uint8_t*)0x7fff001fefb2 = t325;
    *(uint8_t*)0x7fff001fefb1 = t326;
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

    // 0x1403ff009: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423e93ad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423e93be: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c266a9: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c266bc: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141c266c9: mov qword ptr [rsp + 0xf0], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x141c266e3: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2790;

    // 0x141c266ff: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfae64cf7b36e4151;

    // 0x141c26702: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed3f = 0x1;

    // 0x141c26714: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfae64cf7b36e4152;

    // 0x141c26748: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x767392525f127c0b;

    // 0x141c2674f: mov qword ptr [rsp + 0x28], rdi
    *(uint64_t*)0x7fff001fed60 = v2925;

    // 0x141c26760: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x767392525f127c0c;

    // 0x141c26798: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7377ef2356649d36;

    // 0x141c267c6: mov qword ptr [rsp + 0x18], rbx
    *(uint64_t*)0x7fff001fed50 = v3015;

    // 0x141c268f7: mov qword ptr [rsp + 0x40], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x141c2693b: mov qword ptr [rsp + 0xe8], r15
    *(uint8_t*)0x7fff001fee27 = 0x8b;
    *(uint8_t*)0x7fff001fee26 = 0x1c;
    *(uint8_t*)0x7fff001fee25 = 0xa0;
    *(uint8_t*)0x7fff001fee24 = 0x9d;
    *(uint8_t*)0x7fff001fee23 = 0x38;
    *(uint8_t*)0x7fff001fee22 = 0xde;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v3492;

    // 0x141c26991: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2714da083f555cf8;

    // 0x141c269a1: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3608;

    // 0x141c26a3d: mov qword ptr [rsp + 0xd8], rax
    *(uint8_t*)0x7fff001fee17 = t327;
    *(uint8_t*)0x7fff001fee16 = t328;
    *(uint8_t*)0x7fff001fee15 = t329;
    *(uint8_t*)0x7fff001fee14 = t330;
    *(uint8_t*)0x7fff001fee13 = t331;
    *(uint8_t*)0x7fff001fee12 = t332;
    *(uint8_t*)0x7fff001fee11 = t333;
    *(uint64_t*)0x7fff001fee10 = v3783;

    // 0x141c26a5f: mov qword ptr [rsp + 0xd0], rcx
    *(uint8_t*)0x7fff001fee0f = t334;
    *(uint8_t*)0x7fff001fee0e = t335;
    *(uint8_t*)0x7fff001fee0d = t336;
    *(uint8_t*)0x7fff001fee0c = t337;
    *(uint8_t*)0x7fff001fee0b = t338;
    *(uint8_t*)0x7fff001fee0a = t339;
    *(uint8_t*)0x7fff001fee09 = t340;
    *(uint64_t*)0x7fff001fee08 = v3821;

    // 0x141c26a74: mov qword ptr [rsp + 0x88], rbp
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v3743;

    // 0x141c26aae: mov qword ptr [rsp + 0xc8], rcx
    *(uint8_t*)0x7fff001fee07 = t348;
    *(uint8_t*)0x7fff001fee06 = t349;
    *(uint8_t*)0x7fff001fee05 = t350;
    *(uint8_t*)0x7fff001fee04 = t351;
    *(uint8_t*)0x7fff001fee03 = t352;
    *(uint8_t*)0x7fff001fee02 = t353;
    *(uint8_t*)0x7fff001fee01 = t354;
    *(uint64_t*)0x7fff001fee00 = v3912;

    // 0x141c26acf: mov qword ptr [rsp + 0x20], rcx
    *(uint64_t*)0x7fff001fed58 = v3955;

    // 0x141c26b11: mov qword ptr [rsp + 0x10], r13
    *(uint64_t*)0x7fff001fed48 = v4039;

    // 0x141c26c0b: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4327;

    // 0x141c26c28: mov qword ptr [rsp + 0x58], r15
    *(uint8_t*)0x7fff001fed97 = t355;
    *(uint8_t*)0x7fff001fed96 = t356;
    *(uint8_t*)0x7fff001fed95 = t357;
    *(uint8_t*)0x7fff001fed94 = t358;
    *(uint8_t*)0x7fff001fed93 = t359;
    *(uint8_t*)0x7fff001fed92 = t360;
    *(uint8_t*)0x7fff001fed91 = t361;
    *(uint64_t*)0x7fff001fed90 = v4241;

    // 0x141c26c49: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001feda7 = 0x7f;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0xa6;
    *(uint8_t*)0x7fff001feda4 = 0xb6;
    *(uint8_t*)0x7fff001feda3 = 0xe4;
    *(uint8_t*)0x7fff001feda2 = 0x27;
    *(uint8_t*)0x7fff001feda1 = 0x2f;
    *(uint64_t*)0x7fff001feda0 = v4404;

    // 0x141c26c53: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed47 = t362;
    *(uint8_t*)0x7fff001fed46 = t363;
    *(uint8_t*)0x7fff001fed45 = t364;
    *(uint8_t*)0x7fff001fed44 = t365;
    *(uint8_t*)0x7fff001fed43 = t366;
    *(uint8_t*)0x7fff001fed42 = t367;
    *(uint8_t*)0x7fff001fed41 = t368;
    *(uint64_t*)0x7fff001fed40 = v4417;

    // 0x141c26c5d: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fedd7 = t369;
    *(uint8_t*)0x7fff001fedd6 = t370;
    *(uint8_t*)0x7fff001fedd5 = t371;
    *(uint8_t*)0x7fff001fedd4 = t372;
    *(uint8_t*)0x7fff001fedd3 = t373;
    *(uint8_t*)0x7fff001fedd2 = t374;
    *(uint8_t*)0x7fff001fedd1 = t375;
    *(uint64_t*)0x7fff001fedd0 = v4430;

    // 0x141c26c6a: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v4443;

    // 0x141c26c7a: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fede7 = t376;
    *(uint8_t*)0x7fff001fede6 = t377;
    *(uint8_t*)0x7fff001fede5 = t378;
    *(uint8_t*)0x7fff001fede4 = t379;
    *(uint8_t*)0x7fff001fede3 = t380;
    *(uint8_t*)0x7fff001fede2 = t381;
    *(uint8_t*)0x7fff001fede1 = t382;
    *(uint64_t*)0x7fff001fede0 = v4456;

    // 0x141c26c8a: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fedff = t383;
    *(uint8_t*)0x7fff001fedfe = t384;
    *(uint8_t*)0x7fff001fedfd = t385;
    *(uint8_t*)0x7fff001fedfc = t386;
    *(uint8_t*)0x7fff001fedfb = t387;
    *(uint8_t*)0x7fff001fedfa = t388;
    *(uint8_t*)0x7fff001fedf9 = t389;
    *(uint64_t*)0x7fff001fedf8 = v4469;

    // 0x141c26c9a: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fedf7 = t390;
    *(uint8_t*)0x7fff001fedf6 = t391;
    *(uint8_t*)0x7fff001fedf5 = t392;
    *(uint8_t*)0x7fff001fedf4 = t393;
    *(uint8_t*)0x7fff001fedf3 = t394;
    *(uint8_t*)0x7fff001fedf2 = t395;
    *(uint8_t*)0x7fff001fedf1 = t396;
    *(uint64_t*)0x7fff001fedf0 = v4482;

    // 0x141c26cac: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v3235;

    // 0x141c26cc7: cmp r14, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x141c26cdc: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4549;

    // 0x141c26d0d: mov qword ptr [rsp + 0xe0], r8
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v4618;

    // 0x141c26de1: mov byte ptr [rsp + 6], bl
    *(uint8_t*)0x7fff001fed3e = 0x24;

    // 0x141c26de8: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001fedbf = 0x3f;
    *(uint8_t*)0x7fff001fedbe = 0x2;
    *(uint8_t*)0x7fff001fedbd = 0xf5;
    *(uint8_t*)0x7fff001fedbc = 0x36;
    *(uint8_t*)0x7fff001fedbb = 0x85;
    *(uint8_t*)0x7fff001fedba = 0x42;
    *(uint8_t*)0x7fff001fedb9 = 0x2b;
    *(uint64_t*)0x7fff001fedb8 = v2820;

    // 0x141c26e0f: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4912;

    // 0x141c26e5c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd90e86308f6939b3;

    // 0x141c26e8d: mov qword ptr [rsp + 0x18], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5064;

    // 0x141c26e9c: mov qword ptr [rsp + 0xb0], r10
    *(uint8_t*)0x7fff001fedef = 0xad;
    *(uint8_t*)0x7fff001fedee = 0x19;
    *(uint8_t*)0x7fff001feded = 0xaa;
    *(uint8_t*)0x7fff001fedec = 0xc6;
    *(uint8_t*)0x7fff001fedeb = 0x65;
    *(uint8_t*)0x7fff001fedea = 0x6f;
    *(uint8_t*)0x7fff001fede9 = 0xf;
    *(uint64_t*)0x7fff001fede8 = v5093;

    // 0x141c26ecf: mov qword ptr [rsp + 0x90], r14
    *(uint8_t*)0x7fff001fedcf = 0x7f;
    *(uint8_t*)0x7fff001fedce = 0x10;
    *(uint8_t*)0x7fff001fedcd = 0xa6;
    *(uint8_t*)0x7fff001fedcc = 0xb6;
    *(uint8_t*)0x7fff001fedcb = 0xe4;
    *(uint8_t*)0x7fff001fedca = 0x27;
    *(uint8_t*)0x7fff001fedc9 = 0x2f;
    *(uint64_t*)0x7fff001fedc8 = v5175;

    // 0x141c26edf: mov eax, r14d
    *(bytes<0>*)<sym> = t405;

    // 0x141c26ee2: and eax, 0x420d797
    *(bytes<0>*)<sym> = t406;

    // 0x141c26ee7: add eax, eax
    *(bytes<0>*)<sym> = t407;

    // 0x141c26eee: lea ebx, [r14 + rdi]
    *(bytes<0>*)<sym> = t408;

    // 0x141c26ef7: and ebx, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x141c26ef9: neg eax
    *(bytes<0>*)<sym> = t410;

    // 0x141c26efb: lea edx, [r14 + rax]
    *(bytes<0>*)<sym> = t411;

    // 0x141c26eff: add edx, 0x1420d797
    *(bytes<0>*)<sym> = t412;

    // 0x141c26f05: and edx, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x141c26f15: and eax, 0x899ab0f
    *(bytes<0>*)<sym> = t414;

    // 0x141c26f1c: cmp ebx, edi
    *(bytes<0>*)<sym> = t415;

    // 0x141c26f24: cmp edx, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x141c26f2a: lea r9d, [rsi + r15]
    *(bytes<0>*)<sym> = t417;

    // 0x141c26f34: lea r8d, [r9 + r10]
    *(bytes<0>*)<sym> = t418;

    // 0x141c26f3b: and ebx, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x141c26f3d: sub r8d, eax
    *(bytes<0>*)<sym> = t420;

    // 0x141c26f40: sub r8d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x141c26f43: and ecx, r8d
    *(bytes<0>*)<sym> = t422;

    // 0x141c26f5f: cmp ebx, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x141c26f66: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t424;

    // 0x141c26f77: add eax, edi
    *(bytes<0>*)<sym> = t425;

    // 0x141c26f79: neg eax
    *(bytes<0>*)<sym> = t426;

    // 0x141c26f7b: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t427;

    // 0x141c26f86: cmp ecx, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x141c26fa8: movzx eax, sil
    *(bytes<0>*)<sym> = t429;
    *(bytes<0>*)<sym> = t430;

    // 0x141c26fbd: mov qword ptr [rsp + 0x10], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5548;

    // 0x141c27018: mov ebx, ebp
    *(bytes<0>*)<sym> = t431;

    // 0x141c2701a: and ebx, 0x3325ee3
    *(bytes<0>*)<sym> = t432;

    // 0x141c27020: cmp rsi, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x141c27023: adc edi, 0
    *(bytes<0>*)<sym> = t434;

    // 0x141c27029: cmp rsi, r8
    *(bytes<0>*)<sym> = t435;

    // 0x141c2702c: sbb edi, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x141c2702e: add edi, 0x5992f71
    *(bytes<0>*)<sym> = t437;

    // 0x141c27055: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x64;
    *(uint8_t*)0x7fff001fedb6 = 0xb1;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0x1f;
    *(uint8_t*)0x7fff001fedb3 = 0x1e;
    *(uint8_t*)0x7fff001fedb2 = 0x34;
    *(uint8_t*)0x7fff001fedb1 = 0x1;
    *(uint64_t*)0x7fff001fedb0 = v5756;

    // 0x141c27063: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0xb2;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0x1e;
    *(uint8_t*)0x7fff001fed5b = 0x1e;
    *(uint8_t*)0x7fff001fed5a = 0x53;
    *(uint8_t*)0x7fff001fed59 = 0xf1;
    *(uint64_t*)0x7fff001fed58 = v5776;

    // 0x141c2708e: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fed47 = t438;
    *(uint8_t*)0x7fff001fed46 = t439;
    *(uint8_t*)0x7fff001fed45 = t440;
    *(uint8_t*)0x7fff001fed44 = t441;
    *(uint8_t*)0x7fff001fed43 = t442;
    *(uint8_t*)0x7fff001fed42 = t443;
    *(uint8_t*)0x7fff001fed41 = t444;
    *(uint64_t*)0x7fff001fed40 = v5831;

    // 0x141c2709c: mov eax, r14d
    *(bytes<0>*)<sym> = t405;

    // 0x141c2709f: and eax, 0xce1d6ae
    *(bytes<0>*)<sym> = t445;

    // 0x141c270a4: add eax, eax
    *(bytes<0>*)<sym> = t446;

    // 0x141c270ac: lea ecx, [r14 + r13]
    *(bytes<0>*)<sym> = t447;

    // 0x141c270b5: and ecx, esi
    *(bytes<0>*)<sym> = t448;

    // 0x141c270b7: neg eax
    *(bytes<0>*)<sym> = t449;

    // 0x141c270b9: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t450;

    // 0x141c270bd: add edi, 0x2ce1d6ae
    *(bytes<0>*)<sym> = t451;

    // 0x141c270c3: and edi, esi
    *(bytes<0>*)<sym> = t452;

    // 0x141c270cc: and r15d, 0x190f2d3f
    *(bytes<0>*)<sym> = t453;

    // 0x141c270d5: cmp ecx, r13d
    *(bytes<0>*)<sym> = t454;

    // 0x141c270dd: cmp edi, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x141c270e2: add r12d, edx
    *(bytes<0>*)<sym> = t456;

    // 0x141c270ea: lea r13d, [r12 + rcx]
    *(bytes<0>*)<sym> = t457;

    // 0x141c270f1: and ecx, esi
    *(bytes<0>*)<sym> = t458;

    // 0x141c270f3: sub r13d, r15d
    *(bytes<0>*)<sym> = t459;

    // 0x141c270f6: sub r13d, eax
    *(bytes<0>*)<sym> = t460;

    // 0x141c270f9: and esi, r13d
    *(bytes<0>*)<sym> = t461;

    // 0x141c2710a: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t462;

    // 0x141c2711e: cmp ecx, r12d
    *(bytes<0>*)<sym> = t463;

    // 0x141c2712b: cmp esi, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x141c27130: add r15d, eax
    *(bytes<0>*)<sym> = t465;

    // 0x141c27133: neg r15d
    *(bytes<0>*)<sym> = t466;

    // 0x141c27136: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t467;

    // 0x141c27157: movzx ecx, r12b
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x141c2718e: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed47 = t470;
    *(uint8_t*)0x7fff001fed46 = t471;
    *(uint8_t*)0x7fff001fed45 = t472;
    *(uint8_t*)0x7fff001fed44 = t473;
    *(uint8_t*)0x7fff001fed43 = t474;
    *(uint8_t*)0x7fff001fed42 = t475;
    *(uint8_t*)0x7fff001fed41 = t476;
    *(uint64_t*)0x7fff001fed40 = v6250;

    // 0x141c2722f: cmp rdi, rdx
    *(bytes<0>*)<sym> = v6431;

    // 0x141c27238: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c2728c: and r14d, 0x539dff2
    *(bytes<0>*)<sym> = t477;

    // 0x141c27298: cmp rax, rdi
    *(bytes<0>*)<sym> = t478;

    // 0x141c2729f: or esi, r14d
    *(bytes<0>*)<sym> = t479;

    // 0x141c272a2: cmp rdi, rdx
    *(bytes<0>*)<sym> = t480;

    // 0x141c272a5: adc ebp, 0
    *(bytes<0>*)<sym> = t481;

    // 0x141c272a8: sub ebp, esi
    *(bytes<0>*)<sym> = t482;

    // 0x141c272aa: add ebp, 0x29ceff9
    *(bytes<0>*)<sym> = t483;

    // 0x141c273cd: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed67 = 0x5b;
    *(uint8_t*)0x7fff001fed66 = 0x30;
    *(uint8_t*)0x7fff001fed65 = 0x11;
    *(uint8_t*)0x7fff001fed64 = 0x91;
    *(uint8_t*)0x7fff001fed63 = 0xd0;
    *(uint8_t*)0x7fff001fed62 = 0x47;
    *(uint8_t*)0x7fff001fed61 = 0xa8;
    *(uint64_t*)0x7fff001fed60 = v6959;

    // 0x141c273d7: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = 0x5b;
    *(uint8_t*)0x7fff001fee46 = 0x30;
    *(uint8_t*)0x7fff001fee45 = 0x11;
    *(uint8_t*)0x7fff001fee44 = 0x91;
    *(uint8_t*)0x7fff001fee43 = 0xd0;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0xa8;
    *(uint64_t*)0x7fff001fee40 = v6959;

    // 0x141c273df: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t484;
    *(uint8_t*)0x7fff001fee4e = t485;
    *(uint8_t*)0x7fff001fee4d = t486;
    *(uint8_t*)0x7fff001fee4c = t487;
    *(uint8_t*)0x7fff001fee4b = t488;
    *(uint8_t*)0x7fff001fee4a = t489;
    *(uint8_t*)0x7fff001fee49 = t490;
    *(uint64_t*)0x7fff001fee48 = v6985;

    // 0x141c273e3: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t491;
    *(uint8_t*)0x7fff001fee76 = t492;
    *(uint8_t*)0x7fff001fee75 = t493;
    *(uint8_t*)0x7fff001fee74 = t494;
    *(uint8_t*)0x7fff001fee73 = t495;
    *(uint8_t*)0x7fff001fee72 = t496;
    *(uint8_t*)0x7fff001fee71 = t497;
    *(uint64_t*)0x7fff001fee70 = v6741;

    // 0x141c273e7: mov qword ptr [r8 + 0x48], rbp
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6827;

    // 0x141c273eb: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6885;

    // 0x141c273fa: movzx r11d, al
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x141c274d8: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c274e0: cmp rdx, 0x3d1234d3
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c274ea: mov qword ptr [r8 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t500;
    *(uint8_t*)0x7fff001fef9e = t501;
    *(uint8_t*)0x7fff001fef9d = t502;
    *(uint8_t*)0x7fff001fef9c = t503;
    *(uint8_t*)0x7fff001fef9b = t504;
    *(uint8_t*)0x7fff001fef9a = t505;
    *(uint8_t*)0x7fff001fef99 = t506;
    *(uint64_t*)0x7fff001fef98 = v7160;

    // 0x141c27560: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t507;
    *(uint8_t*)0x7fff001fefb6 = t508;
    *(uint8_t*)0x7fff001fefb5 = t509;
    *(uint8_t*)0x7fff001fefb4 = t510;
    *(uint8_t*)0x7fff001fefb3 = t511;
    *(uint8_t*)0x7fff001fefb2 = t512;
    *(uint8_t*)0x7fff001fefb1 = t513;
    *(uint64_t*)0x7fff001fefb0 = v7539;

    // 0x141c275ba: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf8;
    *(uint8_t*)0x7fff001fefde = 0xb3;
    *(uint8_t*)0x7fff001fefdd = 0x9c;
    *(uint8_t*)0x7fff001fefdc = 0x86;
    *(uint8_t*)0x7fff001fefdb = 0xa7;
    *(uint8_t*)0x7fff001fefda = 0x6b;
    *(uint8_t*)0x7fff001fefd9 = 0xe8;
    *(uint64_t*)0x7fff001fefd8 = v7628;

    // 0x141c275d6: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x82;
    *(uint8_t*)0x7fff001fefe6 = 0xde;
    *(uint8_t*)0x7fff001fefe5 = 0xdf;
    *(uint8_t*)0x7fff001fefe4 = 0xe8;
    *(uint8_t*)0x7fff001fefe3 = 0x6f;
    *(uint8_t*)0x7fff001fefe2 = 0x60;
    *(uint8_t*)0x7fff001fefe1 = 0xa6;
    *(uint64_t*)0x7fff001fefe0 = v7657;

    // 0x14048141c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x140481421;

    // 0x140481429: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x14048142d;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = t514;
    *(uint8_t*)0x7fff001feff6 = t515;
    *(uint8_t*)0x7fff001feff5 = t516;
    *(uint8_t*)0x7fff001feff4 = t517;
    *(uint8_t*)0x7fff001feff3 = t518;
    *(uint8_t*)0x7fff001feff2 = t519;
    *(uint8_t*)0x7fff001feff1 = t520;
    *(uint64_t*)0x7fff001feff0 = v7902;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t521;
    *(uint8_t*)0x7fff001fefee = t522;
    *(uint8_t*)0x7fff001fefed = t523;
    *(uint8_t*)0x7fff001fefec = t524;
    *(uint8_t*)0x7fff001fefeb = t525;
    *(uint8_t*)0x7fff001fefea = t526;
    *(uint8_t*)0x7fff001fefe9 = t527;
    *(uint64_t*)0x7fff001fefe8 = v7932;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0x99b36212c1b46738: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t528;
    *(uint8_t*)0xa1125e4065e5768a = t528;

    // 0x99b36212c1b4673a: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t529;
    *(uint8_t*)0xa1125e4065e5768a = t529;

    // 0x99b36212c1b4673c: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t530;
    *(uint8_t*)0xa1125e4065e5768a = t530;

    // 0x99b36212c1b4673e: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t531;
    *(uint8_t*)0xa1125e4065e5768a = t531;

    // 0x99b36212c1b46740: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t532;
    *(uint8_t*)0xa1125e4065e5768a = t532;

    // 0x99b36212c1b46742: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t533;
    *(uint8_t*)0xa1125e4065e5768a = t533;

    // 0x99b36212c1b46744: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t534;
    *(uint8_t*)0xa1125e4065e5768a = t534;

    // 0x99b36212c1b46746: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t535;
    *(uint8_t*)0xa1125e4065e5768a = t535;

    // 0x99b36212c1b46748: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t536;
    *(uint8_t*)0xa1125e4065e5768a = t536;

    // 0x99b36212c1b4674a: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t537;
    *(uint8_t*)0xa1125e4065e5768a = t537;

    // 0x99b36212c1b4674c: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t538;
    *(uint8_t*)0xa1125e4065e5768a = t538;

    // 0x99b36212c1b4674e: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t539;
    *(uint8_t*)0xa1125e4065e5768a = t539;

    // 0x99b36212c1b46750: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t540;
    *(uint8_t*)0xa1125e4065e5768a = t540;

    // 0x99b36212c1b46752: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t541;
    *(uint8_t*)0xa1125e4065e5768a = t541;

    // 0x99b36212c1b46754: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t542;
    *(uint8_t*)0xa1125e4065e5768a = t542;

    // 0x99b36212c1b46756: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t543;
    *(uint8_t*)0xa1125e4065e5768a = t543;

    // 0x99b36212c1b46758: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t544;
    *(uint8_t*)0xa1125e4065e5768a = t544;

    // 0x99b36212c1b4675a: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t545;
    *(uint8_t*)0xa1125e4065e5768a = t545;

    // 0x99b36212c1b4675c: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t546;
    *(uint8_t*)0xa1125e4065e5768a = t546;

    // 0x99b36212c1b4675e: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t547;
    *(uint8_t*)0xa1125e4065e5768a = t547;

    // 0x99b36212c1b46760: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t548;
    *(uint8_t*)0xa1125e4065e5768a = t548;

    // 0x99b36212c1b46762: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t549;
    *(uint8_t*)0xa1125e4065e5768a = t549;

    // 0x99b36212c1b46764: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t550;
    *(uint8_t*)0xa1125e4065e5768a = t550;

    // 0x99b36212c1b46766: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t551;
    *(uint8_t*)0xa1125e4065e5768a = t551;

    // 0x99b36212c1b46768: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t552;
    *(uint8_t*)0xa1125e4065e5768a = t552;

    // 0x99b36212c1b4676a: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t553;
    *(uint8_t*)0xa1125e4065e5768a = t553;

    // 0x99b36212c1b4676c: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t554;
    *(uint8_t*)0xa1125e4065e5768a = t554;

    // 0x99b36212c1b4676e: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t555;
    *(uint8_t*)0xa1125e4065e5768a = t555;

    // 0x99b36212c1b46770: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t556;
    *(uint8_t*)0xa1125e4065e5768a = t556;

    // 0x99b36212c1b46772: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t557;
    *(uint8_t*)0xa1125e4065e5768a = t557;

    // 0x99b36212c1b46774: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t558;
    *(uint8_t*)0xa1125e4065e5768a = t558;

    // 0x99b36212c1b46776: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t559;
    *(uint8_t*)0xa1125e4065e5768a = t559;

    // 0x99b36212c1b46778: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t560;
    *(uint8_t*)0xa1125e4065e5768a = t560;

    // 0x99b36212c1b4677a: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t561;
    *(uint8_t*)0xa1125e4065e5768a = t561;

    // 0x99b36212c1b4677c: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t562;
    *(uint8_t*)0xa1125e4065e5768a = t562;

    // 0x99b36212c1b4677e: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t563;
    *(uint8_t*)0xa1125e4065e5768a = t563;

    // 0x99b36212c1b46780: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t564;
    *(uint8_t*)0xa1125e4065e5768a = t564;

    // 0x99b36212c1b46782: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t565;
    *(uint8_t*)0xa1125e4065e5768a = t565;

    // 0x99b36212c1b46784: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t566;
    *(uint8_t*)0xa1125e4065e5768a = t566;

    // 0x99b36212c1b46786: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t567;
    *(uint8_t*)0xa1125e4065e5768a = t567;

    // 0x99b36212c1b46788: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t568;
    *(uint8_t*)0xa1125e4065e5768a = t568;

    // 0x99b36212c1b4678a: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t569;
    *(uint8_t*)0xa1125e4065e5768a = t569;

    // 0x99b36212c1b4678c: add byte ptr [rax], al
    *(uint8_t*)0xa1125e4065e5768a = t570;
    *(uint8_t*)0xa1125e4065e5768a = t570;
```
