# Devirtualized pseudocode — chain driver_1403c8639

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c8639` |
| seed | `0x8274dba0aff96aa6` |
| insns_emulated | `4000` |
| expected_insns | `1660` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd24fc6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2559 |
| raw mem_writes | 4163 |
| stmts after lifting | 6722 |
| constant-only writes before fold | 5071 |
| constant-only writes after fold  | 5071 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 4381 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd24fc8
```

## CSE common sub-expressions

```
    t1 = (v2850 - v2837)
    t2 = (v2871 - v2798)
    t3 = (v2881 + v2873)
    t4 = (v2798 + v2837)
    t5 = concat(extract<63:8>(v3216), 0x1)
    t6 = zext<?>(v3242)
    t7 = concat(extract<63:8>(v3243), 0x1)
    t8 = zext<?>(v3438)
    t9 = zext<?>(v3441)
   t10 = zext<?>(v3458)
   t11 = zext<?>(v3467)
   t12 = zext<?>(v3489)
   t13 = concat(extract<63:8>(v3508), (extract<7:0>(v3441) ^ extract<7:0>(v3489)))
   t14 = concat(extract<63:8>(v3508), ((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)))
   t15 = concat(extract<63:8>(v3508), (((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)) ^ extract<7:0>(v3441)))
   t16 = zext<?>(v3531)
   t17 = (v3549 ^ v3547)
   t18 = (v3551 * v3547)
   t19 = (v3562 >> 0x3c)
   t20 = (v3571 >> 0x20)
   t21 = (v3573 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t22 = (v3589 ^ v3587)
   t23 = (v3591 * v3587)
   t24 = (v3602 >> 0x3c)
   t25 = (v3611 >> 0x20)
   t26 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t27 = (v3580 ^ v3558)
   t28 = (v3627 * v3547)
   t29 = (v3620 ^ v3598)
   t30 = (v3638 * v3587)
   t31 = (v3645 ^ v3634)
   t32 = (v3656 ^ v3649)
   t33 = (v3667 ^ v3665)
   t34 = (v3669 * v3665)
   t35 = (v3680 >> 0x3c)
   t36 = (v3689 >> 0x20)
   t37 = (v3691 >> (zext<64>(extract<7:0>(v3682)) & 0x3f))
   t38 = (v3698 ^ v3676)
   t39 = (v3705 * v3665)
   t40 = (v3712 ^ v3634)
   t41 = (v3723 ^ v3716)
   t42 = (v3725 | v3658)
   t43 = (v3532 ^ v3739)
   t44 = (v3741 * v3739)
   t45 = (v3752 >> 0x3c)
   t46 = (v3761 >> 0x20)
   t47 = (v3763 >> (zext<64>(extract<7:0>(v3754)) & 0x3f))
   t48 = (v3770 ^ v3748)
   t49 = (v3777 * v3739)
   t50 = (v3784 ^ v3634)
   t51 = (v3795 ^ v3788)
   t52 = (v3797 | v3732)
   t53 = concat(extract<63:8>(v3508), ~((((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)) ^ extract<7:0>(v3441))))
   t54 = concat(extract<63:8>(v2055), ((v3819 == 0) ? 0x1 : 0x0))
   t55 = concat(extract<63:8>(v2055), (((v3819 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)) ^ extract<7:0>(v3441)))))
   t56 = concat(extract<63:8>(v3832), (extract<7:0>(v3489) ^ (((v3819 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)) ^ extract<7:0>(v3441))))))
   t57 = concat(extract<63:8>(v3832), ((extract<7:0>(v3489) ^ (((v3819 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)) ^ extract<7:0>(v3441))))) & extract<7:0>(v3489)))
   t58 = zext<?>(v3877)
   t59 = zext<?>(v3880)
   t60 = zext<?>(v3889)
   t61 = zext<?>(v3898)
   t62 = zext<?>(v3907)
   t63 = zext<?>(v3917)
   t64 = concat(extract<63:8>(v3925), (extract<7:0>(v3917) & extract<7:0>(v3907)))
   t65 = concat(extract<63:8>(v3925), ((extract<7:0>(v3917) & extract<7:0>(v3907)) ^ extract<7:0>(v3907)))
   t66 = (v3943 ^ v3941)
   t67 = (v3945 * v3941)
   t68 = (v3956 >> 0x3c)
   t69 = (v3965 >> 0x20)
   t70 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t71 = (v3983 ^ v3981)
   t72 = (v3985 * v3981)
   t73 = (v3996 >> 0x3c)
   t74 = (v4005 >> 0x20)
   t75 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
   t76 = (v3974 ^ v3952)
   t77 = (v4021 * v3941)
   t78 = (v4014 ^ v3992)
   t79 = (v4032 * v3981)
   t80 = (v4028 ^ v4039)
   t81 = (v4050 ^ v4043)
   t82 = (v4061 ^ v4059)
   t83 = (v4063 * v4059)
   t84 = (v4074 >> 0x3c)
   t85 = (v4083 >> 0x20)
   t86 = (v4085 >> (zext<64>(extract<7:0>(v4076)) & 0x3f))
   t87 = (v4092 ^ v4070)
   t88 = (v4099 * v4059)
   t89 = (v4106 ^ v4039)
   t90 = (v4117 ^ v4110)
   t91 = (v4119 | v4052)
   t92 = (v3881 ^ v4133)
   t93 = (v4135 * v4133)
   t94 = (v4146 >> 0x3c)
   t95 = (v4155 >> 0x20)
   t96 = (v4157 >> (zext<64>(extract<7:0>(v4148)) & 0x3f))
   t97 = (v4164 ^ v4142)
   t98 = (v4171 * v4133)
   t99 = (v4178 ^ v4039)
  t100 = (v4189 ^ v4182)
  t101 = concat(extract<63:8>(v3832), (((extract<7:0>(v3489) ^ (((v3819 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)) ^ extract<7:0>(v3441))))) & extract<7:0>(v3489)) ^ (((v3819 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)) ^ extract<7:0>(v3441))))))
  t102 = zext<?>(v4206)
  t103 = (v4209 * v3806)
  t104 = (v3431 + v4211)
  t105 = (v4191 | v4126)
  t106 = concat(extract<63:8>(v3925), ~(((extract<7:0>(v3917) & extract<7:0>(v3907)) ^ extract<7:0>(v3907))))
  t107 = concat(extract<63:8>(v4126), ((v4228 == 0) ? 0x1 : 0x0))
  t108 = concat(extract<63:8>(v4126), (((v4228 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3917) & extract<7:0>(v3907)) ^ extract<7:0>(v3907)))))
  t109 = concat(extract<63:8>(v3918), (extract<7:0>(v3917) & (((v4228 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3917) & extract<7:0>(v3907)) ^ extract<7:0>(v3907))))))
  t110 = concat(extract<63:8>(v3918), ((extract<7:0>(v3917) & (((v4228 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3917) & extract<7:0>(v3907)) ^ extract<7:0>(v3907))))) ^ (((v4228 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3917) & extract<7:0>(v3907)) ^ extract<7:0>(v3907))))))
  t111 = (v4269 - v4215)
  t112 = zext<?>(v4329)
  t113 = (v4309 * v4330)
  t114 = (v4211 + v4332)
  t115 = (v3806 - v4349)
  t116 = (v4365 - v4215)
  t117 = (v4215 + v4332)
  t118 = (v4367 - v4332)
  t119 = (v4375 + v4385)
  t120 = (v4377 - v4385)
  t121 = concat(extract<63:8>(v4415), ~(v4328))
  t122 = zext<?>(v4420)
  t123 = zext<?>(v4423)
  t124 = (v4454 - v4456)
  t125 = zext<?>(v4466)
  t126 = (v4467 * v4458)
  t127 = (v4444 + v2852)
  t128 = (v4478 - v4474)
  t129 = (v4435 + v4456)
  t130 = (v4494 + v4474)
  t131 = (v4998 * v3330)
  t132 = zext<?>(v5008)
  t133 = zext<?>(v5011)
  t134 = zext<?>(v5019)
  t135 = zext<?>(v5024)
  t136 = zext<?>(v5034)
  t137 = zext<?>(v5043)
  t138 = (v5051 >> 0x1c)
  t139 = zext<?>(v5060)
  t140 = zext<?>(v5063)
  t141 = (v5071 >> 0x1c)
  t142 = concat(0x0, (((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v5097)
  t144 = zext<?>(v5106)
  t145 = zext<?>(v5117)
  t146 = concat(0x0, ((v5136 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5144)
  t148 = (v5153 << 0x1c)
  t149 = (v5044 | v5155)
  t150 = (v5006 >> 0x38)
  t151 = (v5000 >> 0x38)
  t152 = concat(extract<63:8>(v5176), (extract<7:0>(v5176) + extract<7:0>(v5169)))
  t153 = concat(0x0, (((~(v5193) & ~(v5197)) == 1) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v5155), ((v5221 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, ((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, (((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5193) & ~(v5197)) == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, ((v5244 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v5136 == 1) ? 0x1 : 0x0) & ((v5244 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, ((((v5136 == 1) ? 0x1 : 0x0) & ((v5244 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5176) + extract<7:0>(v5169))))
  t160 = concat(0x0, (((((v5136 == 1) ? 0x1 : 0x0) & ((v5244 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5176) + extract<7:0>(v5169))) + (((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5193) & ~(v5197)) == 1) ? 0x1 : 0x0))))
  t161 = (v5162 & v5271)
  t162 = (v5282 + v5273)
  t163 = zext<?>(v5299)
  t164 = (v5300 << 0x38)
  t165 = (v5290 - v5309)
  t166 = (v5311 + v5302)
  t167 = zext<?>(v9539)
  t168 = zext<?>(v9542)
  t169 = zext<?>(v9550)
  t170 = zext<?>(v9559)
  t171 = zext<?>(v9564)
  t172 = zext<?>(v9572)
  t173 = zext<?>(v9581)
  t174 = zext<?>(v9584)
  t175 = zext<?>(v9593)
  t176 = (v9601 >> 0x18)
  t177 = (v9610 >> 0x17)
  t178 = zext<?>(v9619)
  t179 = concat(0x0, ((v9636 == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, (((~(v9653) & ~(v9657)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v9661)
  t182 = zext<?>(v9664)
  t183 = zext<?>(v9675)
  t184 = zext<?>(v9683)
  t185 = zext<?>(v9692)
  t186 = zext<?>(v9701)
  t187 = (v9693 << 0x18)
  t188 = (v9594 | v9709)
  t189 = zext<?>(v9723)
  t190 = (v9726 >> 0x30)
  t191 = (v9537 >> 0x2f)
  t192 = zext<?>(v9742)
  t193 = concat(0x0, ((v9759 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, ((v9779 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v9783)
  t196 = zext<?>(v9791)
  t197 = zext<?>(v9799)
  t198 = zext<?>(v9808)
  t199 = concat(0x0, ((v9829 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v9833)
  t201 = concat(0x0, (((~(v9850) & ~(v9854)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v9858)
  t203 = zext<?>(v9866)
  t204 = zext<?>(v9875)
  t205 = zext<?>(v9884)
  t206 = (v9893 & v9716)
  t207 = zext<?>(v9902)
  t208 = (v9903 << 0x30)
  t209 = (v9895 - v9529)
  t210 = (v9918 + v9911)
  t211 = (v9934 * v3216)
  t212 = (v9936 - v9529)
  t213 = (v9515 - v9970)
  t214 = (v10062 - v10064)
  t215 = (v10103 + v10064)
  t216 = (v10117 - v10119)
  t217 = (v10284 - v10277)
  t218 = (v10294 + v10277)
  t219 = (v10497 * v10499)
  t220 = (v10517 - v10513)
  t221 = (v10087 | v4330)
  t222 = (v10573 - v10575)
  t223 = (v10566 * v10577)
  t224 = (v10589 - v10575)
  t225 = (v10575 + v10585)
  t226 = (v10591 - v10585)
  t227 = (v10577 - v10585)
  t228 = (v10685 * v10687)
  t229 = (v10687 - v10693)
  t230 = (v10693 + v10717)
  t231 = (v10729 - v10721)
  t232 = (v10677 + v10731)
  t233 = (v10689 - v10721)
  t234 = (v10695 - v10779)
  t235 = (v11205 & v11203)
  t236 = (0x1240 + v11188)
  t237 = (v11214 & v11203)
  t238 = (v11223 >> 0x26)
  t239 = zext<?>(v11240)
  t240 = (v11241 << 0x26)
  t241 = (v11249 | v11216)
  t242 = (v11300 - v11256)
  t243 = (v14030 ^ v14026)
  t244 = (v14032 * v14026)
  t245 = (v14043 >> 0x3c)
  t246 = (v14052 >> 0x20)
  t247 = (v14054 >> (zext<64>(extract<7:0>(v14045)) & 0x3f))
  t248 = (v14070 ^ v14068)
  t249 = (v14074 * v14068)
  t250 = (v14085 >> 0x3c)
  t251 = (v14094 >> 0x20)
  t252 = (v14096 >> (zext<64>(extract<7:0>(v14087)) & 0x3f))
  t253 = (v14061 ^ v14039)
  t254 = (v14110 * v14026)
  t255 = (v14103 ^ v14081)
  t256 = (v14121 * v14068)
  t257 = (v14117 ^ v14128)
  t258 = concat(0x0, ((v14180 == 1) ? 0x1 : 0x0))
  t259 = (v14193 ^ v14191)
  t260 = (v14195 * v14191)
  t261 = (v14206 >> 0x3c)
  t262 = (v14215 >> 0x20)
  t263 = (v14217 >> (zext<64>(extract<7:0>(v14208)) & 0x3f))
  t264 = (v14224 ^ v14202)
  t265 = (v14231 * v14191)
  t266 = (v14238 ^ v14128)
  t267 = concat(0x0, ((v14264 == 1) ? 0x1 : 0x0))
  t268 = (v14270 ^ v14268)
  t269 = (v14272 * v14268)
  t270 = (v14283 >> 0x3c)
  t271 = (v14292 >> 0x20)
  t272 = (v14294 >> (zext<64>(extract<7:0>(v14285)) & 0x3f))
  t273 = (v14301 ^ v14279)
  t274 = (v14308 * v14268)
  t275 = (v14315 ^ v14128)
  t276 = concat(0x0, ((v14334 == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v14340)
  t278 = (v14359 ^ v14357)
  t279 = (v14361 * v14357)
  t280 = (v14372 >> 0x3c)
  t281 = (v14381 >> 0x20)
  t282 = (v14383 >> (zext<64>(extract<7:0>(v14374)) & 0x3f))
  t283 = (v14390 ^ v14368)
  t284 = (v14397 * v14357)
  t285 = (v14404 ^ v14128)
  t286 = (v14460 + v14452)
  t287 = (v15215 & v15213)
  t288 = (v15217 - v15224)
  t289 = (v15398 - v15224)
  t290 = (v15427 + v15419)
  t291 = (v14895 - v15439)
  t292 = (v15927 & v15929)
  t293 = (v15957 + v15955)
  t294 = (v16128 - v16094)
  t295 = (v16148 + v16146)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2050)
  t304 = extract<55:48>(v2050)
  t305 = extract<47:40>(v2050)
  t306 = extract<39:32>(v2050)
  t307 = extract<31:24>(v2050)
  t308 = extract<23:16>(v2050)
  t309 = extract<15:8>(v2050)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2403)
  t360 = extract<55:48>(v2403)
  t361 = extract<47:40>(v2403)
  t362 = extract<39:32>(v2403)
  t363 = extract<31:24>(v2403)
  t364 = extract<23:16>(v2403)
  t365 = extract<15:8>(v2403)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<63:56>(v2837)
  t381 = extract<55:48>(v2837)
  t382 = extract<47:40>(v2837)
  t383 = extract<39:32>(v2837)
  t384 = extract<31:24>(v2837)
  t385 = extract<23:16>(v2837)
  t386 = extract<15:8>(v2837)
  t387 = extract<63:56>(v2852)
  t388 = extract<55:48>(v2852)
  t389 = extract<47:40>(v2852)
  t390 = extract<39:32>(v2852)
  t391 = extract<31:24>(v2852)
  t392 = extract<23:16>(v2852)
  t393 = extract<15:8>(v2852)
  t394 = extract<63:56>(v3216)
  t395 = extract<55:48>(v3216)
  t396 = extract<47:40>(v3216)
  t397 = extract<39:32>(v3216)
  t398 = extract<31:24>(v3216)
  t399 = extract<23:16>(v3216)
  t400 = extract<15:8>(v3216)
  t401 = extract<31:0>(v3231)
  t402 = extract<63:56>(v3252)
  t403 = extract<55:48>(v3252)
  t404 = extract<47:40>(v3252)
  t405 = extract<39:32>(v3252)
  t406 = extract<31:24>(v3252)
  t407 = extract<23:16>(v3252)
  t408 = extract<15:8>(v3252)
  t409 = extract<63:56>(v3278)
  t410 = extract<55:48>(v3278)
  t411 = extract<47:40>(v3278)
  t412 = extract<39:32>(v3278)
  t413 = extract<31:24>(v3278)
  t414 = extract<23:16>(v3278)
  t415 = extract<15:8>(v3278)
  t416 = extract<63:56>(v3317)
  t417 = extract<55:48>(v3317)
  t418 = extract<47:40>(v3317)
  t419 = extract<39:32>(v3317)
  t420 = extract<31:24>(v3317)
  t421 = extract<23:16>(v3317)
  t422 = extract<15:8>(v3317)
  t423 = extract<63:56>(v3330)
  t424 = extract<55:48>(v3330)
  t425 = extract<47:40>(v3330)
  t426 = extract<39:32>(v3330)
  t427 = extract<31:24>(v3330)
  t428 = extract<23:16>(v3330)
  t429 = extract<15:8>(v3330)
  t430 = extract<63:56>(v3345)
  t431 = extract<55:48>(v3345)
  t432 = extract<47:40>(v3345)
  t433 = extract<39:32>(v3345)
  t434 = extract<31:24>(v3345)
  t435 = extract<23:16>(v3345)
  t436 = extract<15:8>(v3345)
  t437 = extract<31:0>((0xffffffffffff8c61 + v3343))
  t438 = (v3438 >> 0x1f)
  t439 = (0x6c0d4836 + extract<31:0>(v3343))
  t440 = (v3458 + 0x93f25f6d)
  t441 = extract<63:56>(v3468)
  t442 = extract<55:48>(v3468)
  t443 = extract<47:40>(v3468)
  t444 = extract<39:32>(v3468)
  t445 = extract<31:24>(v3467)
  t446 = extract<23:16>(v3467)
  t447 = extract<15:8>(v3467)
  t448 = (v3467 >> 0x1f)
  t449 = extract<31:0>(v3343)
  t450 = extract<63:56>(v3343)
  t451 = extract<55:48>(v3343)
  t452 = extract<47:40>(v3343)
  t453 = extract<39:32>(v3343)
  t454 = extract<31:24>(v3343)
  t455 = extract<23:16>(v3343)
  t456 = extract<15:8>(v3343)
  t457 = extract<31:0>((v3870 + v3534))
  t458 = (v3877 + 0xf9eaf2eb)
  t459 = (0x3afc2c97 - v3880)
  t460 = (v3889 + 0xc503e161)
  t461 = (v3898 >> 0x1f)
  t462 = (v3880 >> 0x1f)
  t463 = (((extract<7:0>(v3489) ^ (((v3819 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)) ^ extract<7:0>(v3441))))) & extract<7:0>(v3489)) ^ (((v3819 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3441) ^ extract<7:0>(v3489)) & extract<7:0>(v3489)) ^ extract<7:0>(v3441)))))
  t464 = zext<?>(v4205)
  t465 = ((extract<7:0>(v3917) & (((v4228 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3917) & extract<7:0>(v3907)) ^ extract<7:0>(v3907))))) ^ (((v4228 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3917) & extract<7:0>(v3907)) ^ extract<7:0>(v3907)))))
  t466 = zext<?>(v4328)
  t467 = extract<63:56>(v4330)
  t468 = extract<55:48>(v4330)
  t469 = extract<47:40>(v4330)
  t470 = extract<39:32>(v4330)
  t471 = extract<31:24>(v4329)
  t472 = extract<23:16>(v4329)
  t473 = extract<15:8>(v4329)
  t474 = ~(v4328)
  t475 = zext<?>(v4419)
  t476 = (v4420 & v4206)
  t477 = (v4423 | 0x1)
  t478 = extract<31:0>(v5006)
  t479 = (v5008 & 0xfffffff)
  t480 = extract<31:0>((v5000 + v4456))
  t481 = (v5019 & 0xfffffff)
  t482 = (v5019 + 0x1020)
  t483 = (v5034 & 0xfffffff)
  t484 = extract<31:0>(v5053)
  t485 = (v5060 & 0xfffffff)
  t486 = (v5011 - v5024)
  t487 = (extract<31:0>(v5073) + extract<31:0>(v5095))
  t488 = (extract<31:0>(v5053) + v5097)
  t489 = (v5106 & 0xfffffff)
  t490 = (v5043 - 0x1020)
  t491 = (v5106 + extract<31:0>(v5142))
  t492 = (v5063 - v5117)
  t493 = (v5097 & 0xfffffff)
  t494 = (v5144 & 0xfffffff)
  t495 = (((((v5136 == 1) ? 0x1 : 0x0) & ((v5244 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5176) + extract<7:0>(v5169))) + (((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5221 == 1) ? 0x1 : 0x0)) | (((~(v5193) & ~(v5197)) == 1) ? 0x1 : 0x0)))
  t496 = zext<?>(v5298)
  t497 = extract<31:0>(v9537)
  t498 = (v9539 & 0x2b00ac)
  t499 = (v9542 + v9542)
  t500 = extract<31:0>((0xffffffffffab00ac + v9537))
  t501 = (v9559 & 0xffffff)
  t502 = -(v9550)
  t503 = extract<31:0>((v9537 + v9573))
  t504 = (v9581 + 0xffab00ac)
  t505 = (v9584 & 0xffffff)
  t506 = (extract<31:0>(v9612) & 0xffd6da8f)
  t507 = (v9564 - 0xab00ac)
  t508 = (v9593 - v9564)
  t509 = extract<31:0>((v9642 + v9603))
  t510 = (v9661 + 0xffeb6d47)
  t511 = (v9664 & 0xffffff)
  t512 = (v9664 - v9619)
  t513 = (v9683 - extract<31:0>(v9659))
  t514 = (0xffffff & v9692)
  t515 = (extract<31:0>(v9735) & 0x6229)
  t516 = (v9675 - 0xeb6d47)
  t517 = (v9723 & 0xffffff)
  t518 = (extract<31:0>(v9781) & extract<31:0>(v9642))
  t519 = (v9783 | extract<31:0>(v9765))
  t520 = (v9619 + extract<31:0>(v9659))
  t521 = -(v9799)
  t522 = (v9808 & 0xffffff)
  t523 = (extract<31:0>(v9831) & extract<31:0>(v9659))
  t524 = (v9701 - v9675)
  t525 = (extract<31:0>(v9856) | v9833)
  t526 = (v9858 + v9742)
  t527 = (v9791 + extract<31:0>(v9728))
  t528 = (v9875 - v9866)
  t529 = (v9884 + 0xffffb114)
  t530 = extract<63:56>(v10045)
  t531 = extract<55:48>(v10045)
  t532 = extract<47:40>(v10045)
  t533 = extract<39:32>(v10045)
  t534 = extract<31:24>(v10045)
  t535 = extract<23:16>(v10045)
  t536 = extract<15:8>(v10045)
  t537 = extract<63:56>(v10115)
  t538 = extract<55:48>(v10115)
  t539 = extract<47:40>(v10115)
  t540 = extract<39:32>(v10115)
  t541 = extract<31:24>(v10115)
  t542 = extract<23:16>(v10115)
  t543 = extract<15:8>(v10115)
  t544 = extract<63:56>(v10202)
  t545 = extract<55:48>(v10202)
  t546 = extract<47:40>(v10202)
  t547 = extract<39:32>(v10202)
  t548 = extract<31:24>(v10202)
  t549 = extract<23:16>(v10202)
  t550 = extract<15:8>(v10202)
  t551 = extract<63:56>(v10298)
  t552 = extract<55:48>(v10298)
  t553 = extract<47:40>(v10298)
  t554 = extract<39:32>(v10298)
  t555 = extract<31:24>(v10298)
  t556 = extract<23:16>(v10298)
  t557 = extract<15:8>(v10298)
  t558 = extract<63:56>(v10547)
  t559 = extract<55:48>(v10547)
  t560 = extract<47:40>(v10547)
  t561 = extract<39:32>(v10547)
  t562 = extract<31:24>(v10547)
  t563 = extract<23:16>(v10547)
  t564 = extract<15:8>(v10547)
  t565 = extract<63:56>(v10647)
  t566 = extract<55:48>(v10647)
  t567 = extract<47:40>(v10647)
  t568 = extract<39:32>(v10647)
  t569 = extract<31:24>(v10647)
  t570 = extract<23:16>(v10647)
  t571 = extract<15:8>(v10647)
  t572 = extract<63:56>(v10821)
  t573 = extract<55:48>(v10821)
  t574 = extract<47:40>(v10821)
  t575 = extract<39:32>(v10821)
  t576 = extract<31:24>(v10821)
  t577 = extract<23:16>(v10821)
  t578 = extract<15:8>(v10821)
  t579 = extract<63:56>(v11161)
  t580 = extract<55:48>(v11161)
  t581 = extract<47:40>(v11161)
  t582 = extract<39:32>(v11161)
  t583 = extract<31:24>(v11161)
  t584 = extract<23:16>(v11161)
  t585 = extract<15:8>(v11161)
  t586 = extract<63:56>(v11188)
  t587 = extract<55:48>(v11188)
  t588 = extract<47:40>(v11188)
  t589 = extract<39:32>(v11188)
  t590 = extract<31:24>(v11188)
  t591 = extract<23:16>(v11188)
  t592 = extract<15:8>(v11188)
  t593 = (v11216 - v11207)
  t594 = (extract<31:0>(v11225) + zext<?>(v11234))
  t595 = extract<63:56>(v12068)
  t596 = extract<55:48>(v12068)
  t597 = extract<47:40>(v12068)
  t598 = extract<39:32>(v12068)
  t599 = extract<31:24>(v12068)
  t600 = extract<23:16>(v12068)
  t601 = extract<15:8>(v12068)
  t602 = extract<63:56>(v12081)
  t603 = extract<55:48>(v12081)
  t604 = extract<47:40>(v12081)
  t605 = extract<39:32>(v12081)
  t606 = extract<31:24>(v12081)
  t607 = extract<23:16>(v12081)
  t608 = extract<15:8>(v12081)
  t609 = extract<63:56>(v12094)
  t610 = extract<55:48>(v12094)
  t611 = extract<47:40>(v12094)
  t612 = extract<39:32>(v12094)
  t613 = extract<31:24>(v12094)
  t614 = extract<23:16>(v12094)
  t615 = extract<15:8>(v12094)
  t616 = extract<63:56>(v12107)
  t617 = extract<55:48>(v12107)
  t618 = extract<47:40>(v12107)
  t619 = extract<39:32>(v12107)
  t620 = extract<31:24>(v12107)
  t621 = extract<23:16>(v12107)
  t622 = extract<15:8>(v12107)
  t623 = extract<63:56>(v12120)
  t624 = extract<55:48>(v12120)
  t625 = extract<47:40>(v12120)
  t626 = extract<39:32>(v12120)
  t627 = extract<31:24>(v12120)
  t628 = extract<23:16>(v12120)
  t629 = extract<15:8>(v12120)
  t630 = (v14158 - v14165)
  t631 = (v14242 - v14249)
  t632 = (v14319 - v14326)
  t633 = (extract<31:0>(v14338) & extract<31:0>(v14266))
  t634 = extract<63:56>(v14408)
  t635 = extract<55:48>(v14408)
  t636 = extract<47:40>(v14408)
  t637 = extract<39:32>(v14408)
  t638 = extract<31:24>(v14408)
  t639 = extract<23:16>(v14408)
  t640 = extract<15:8>(v14408)
  t641 = extract<63:56>(v15483)
  t642 = extract<55:48>(v15483)
  t643 = extract<47:40>(v15483)
  t644 = extract<39:32>(v15483)
  t645 = extract<31:24>(v15483)
  t646 = extract<23:16>(v15483)
  t647 = extract<15:8>(v15483)
  t648 = extract<63:56>(v16425)
  t649 = extract<55:48>(v16425)
  t650 = extract<47:40>(v16425)
  t651 = extract<39:32>(v16425)
  t652 = extract<31:24>(v16425)
  t653 = extract<23:16>(v16425)
  t654 = extract<15:8>(v16425)
  t655 = extract<63:56>(v16433)
  t656 = extract<55:48>(v16433)
  t657 = extract<47:40>(v16433)
  t658 = extract<39:32>(v16433)
  t659 = extract<31:24>(v16433)
  t660 = extract<23:16>(v16433)
  t661 = extract<15:8>(v16433)
  t662 = extract<63:56>(v16465)
  t663 = extract<55:48>(v16465)
  t664 = extract<47:40>(v16465)
  t665 = extract<39:32>(v16465)
  t666 = extract<31:24>(v16465)
  t667 = extract<23:16>(v16465)
  t668 = extract<15:8>(v16465)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401aca5d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c4651c: mov rbp, rsp
    rbp = v2770;

    // 0x141c46526: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141c4652e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141c46555: mov rdx, rcx
    rdx = v2822;

    // 0x141c4655c: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141c4656c: sub rcx, rdi
    rcx = t1;

    // 0x141c46573: mov rax, rcx
    rax = v2852;

    // 0x141c46576: sub rax, rsi
    rax = t2;

    // 0x141c46583: add rcx, rax
    rcx = t3;

    // 0x141c4658a: add rsi, rdi
    rsi = t4;

    // 0x141c4658d: add rsi, rcx
    rsi = v2895;

    // 0x141c4659a: mov rdx, r10
    rdx = v2792;

    // 0x141c4659d: xor rdx, rax
    rdx = v2911;

    // 0x141c465a4: mov rcx, rdx
    rcx = v2922;

    // 0x141c465ab: mov rdi, rdx
    rdi = v2922;

    // 0x141c465b8: mov r11, rdi
    r11 = v2951;

    // 0x141c465c5: mov rdi, r10
    rdi = v2792;

    // 0x141c465c8: xor rdi, rdx
    rdi = v2960;

    // 0x141c465cf: mov rcx, rdi
    rcx = v2971;

    // 0x141c465d6: mov r8, rdi
    r8 = v2971;

    // 0x141c46600: mov rbx, rcx
    rbx = v3039;

    // 0x141c46611: mov rdx, r10
    rdx = v2792;

    // 0x141c46614: xor rdx, rax
    rdx = v3054;

    // 0x141c4661b: mov rcx, rdx
    rcx = v3065;

    // 0x141c46622: mov rdi, rdx
    rdi = v3065;

    // 0x141c46654: mov rdi, r10
    rdi = v2792;

    // 0x141c46657: xor rdi, rdx
    rdi = v3135;

    // 0x141c4665e: mov rcx, rdi
    rcx = v3146;

    // 0x141c46665: mov r8, rdi
    r8 = v3146;

    // 0x141c46686: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141c46691: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141c4669a: sete cl
    rcx = t5;

    // 0x141c4669d: and cl, al
    rcx = t5;

    // 0x141c466a2: mov eax, ecx
    rax = t6;

    // 0x141c466a4: and al, bl
    rax = t7;

    // 0x141c466a6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141c466bb: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141c466c7: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141c466d6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141c466e2: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141c466f1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c46700: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141c46708: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c46728: mov rbx, r10
    rbx = v2792;

    // 0x141c46738: lea rcx, [r10 + rax]
    rcx = v3395;

    // 0x141c46753: or rbx, rcx
    rbx = v3401;

    // 0x141c46756: lea eax, [rdx - 0x739f]
    rax = t8;

    // 0x141c4675c: shr eax, 0x1f
    rax = t9;

    // 0x141c46768: add ecx, edx
    rcx = t10;

    // 0x141c4676a: add ecx, 0x93f25f6d
    rcx = t11;

    // 0x141c46777: mov r14d, ecx
    r14 = t11;

    // 0x141c4677a: shr r14d, 0x1f
    r14 = t12;

    // 0x141c46785: mov r12d, eax
    r12 = t9;

    // 0x141c46788: xor r12b, r14b
    r12 = t13;

    // 0x141c4678b: and r12b, r14b
    r12 = t14;

    // 0x141c4678e: xor r12b, al
    r12 = t15;

    // 0x141c46791: mov eax, edx
    rax = t16;

    // 0x141c46793: mov r13, rdx
    r13 = v3343;

    // 0x141c467a7: mov rsi, rax
    rsi = v3532;

    // 0x141c467aa: xor rsi, rdx
    rsi = t17;

    // 0x141c467ad: imul rsi, rdx
    rsi = t18;

    // 0x141c467b1: mov rcx, rsi
    rcx = v3558;

    // 0x141c467b4: shr rcx, 0x3c
    rcx = t19;

    // 0x141c467b8: mov r10, rsi
    r10 = v3558;

    // 0x141c467bb: shr r10, 0x20
    r10 = t20;

    // 0x141c467bf: shr r10, cl
    r10 = t21;

    // 0x141c467cc: mov r8, rax
    r8 = v3532;

    // 0x141c467cf: xor r8, rdi
    r8 = t22;

    // 0x141c467d2: imul r8, rdi
    r8 = t23;

    // 0x141c467d6: mov rcx, r8
    rcx = v3598;

    // 0x141c467d9: shr rcx, 0x3c
    rcx = t24;

    // 0x141c467dd: mov r11, r8
    r11 = v3598;

    // 0x141c467e0: shr r11, 0x20
    r11 = t25;

    // 0x141c467e4: shr r11, cl
    r11 = t26;

    // 0x141c467e7: xor r10, rsi
    r10 = t27;

    // 0x141c467ea: imul r10, rdx
    r10 = t28;

    // 0x141c467ee: xor r11, r8
    r11 = t29;

    // 0x141c467f1: imul r11, rdi
    r11 = t30;

    // 0x141c467f5: xor r11, r10
    r11 = t31;

    // 0x141c46802: xor rsi, r11
    rsi = t32;

    // 0x141c4680f: mov rdi, rax
    rdi = v3532;

    // 0x141c46812: xor rdi, rdx
    rdi = t33;

    // 0x141c46815: imul rdi, rdx
    rdi = t34;

    // 0x141c46819: mov rcx, rdi
    rcx = v3676;

    // 0x141c4681c: shr rcx, 0x3c
    rcx = t35;

    // 0x141c46820: mov r8, rdi
    r8 = v3676;

    // 0x141c46823: shr r8, 0x20
    r8 = t36;

    // 0x141c46827: shr r8, cl
    r8 = t37;

    // 0x141c4682a: xor r8, rdi
    r8 = t38;

    // 0x141c4682d: imul r8, rdx
    r8 = t39;

    // 0x141c46831: xor r8, r10
    r8 = t40;

    // 0x141c4683e: xor rdx, r8
    rdx = t41;

    // 0x141c46841: or rdx, rsi
    rdx = t42;

    // 0x141c4684e: xor rax, rsi
    rax = t43;

    // 0x141c46851: imul rax, rsi
    rax = t44;

    // 0x141c46855: mov rcx, rax
    rcx = v3748;

    // 0x141c46858: shr rcx, 0x3c
    rcx = t45;

    // 0x141c4685c: mov rdi, rax
    rdi = v3748;

    // 0x141c4685f: shr rdi, 0x20
    rdi = t46;

    // 0x141c46863: shr rdi, cl
    rdi = t47;

    // 0x141c46866: xor rdi, rax
    rdi = t48;

    // 0x141c46869: imul rdi, rsi
    rdi = t49;

    // 0x141c4686d: xor rdi, r10
    rdi = t50;

    // 0x141c4687a: xor rax, rdi
    rax = t51;

    // 0x141c46884: or rax, rdx
    rax = t52;

    // 0x141c46887: not r12b
    r12 = t53;

    // 0x141c4688a: setne r15b
    r15 = t54;

    // 0x141c4688e: and r15b, r12b
    r15 = t55;

    // 0x141c46891: mov r12d, r14d
    r12 = t12;

    // 0x141c46894: xor r12b, r15b
    r12 = t56;

    // 0x141c46897: and r12b, r14b
    r12 = t57;

    // 0x141c4689a: mov rcx, r9
    rcx = v2794;

    // 0x141c468ae: lea r8d, [rcx + r13]
    r8 = t58;

    // 0x141c468b2: add r8d, 0xf9eaf2eb
    r8 = t59;

    // 0x141c468b9: sub eax, r8d
    rax = t60;

    // 0x141c468bc: add eax, 0xc503e161
    rax = t61;

    // 0x141c468c1: shr eax, 0x1f
    rax = t62;

    // 0x141c468c4: mov r14d, r8d
    r14 = t59;

    // 0x141c468c7: shr r14d, 0x1f
    r14 = t63;

    // 0x141c468cb: mov r13d, r14d
    r13 = t63;

    // 0x141c468ce: and r13b, al
    r13 = t64;

    // 0x141c468d1: xor r13b, al
    r13 = t65;

    // 0x141c468de: mov rsi, r8
    rsi = v3881;

    // 0x141c468e1: xor rsi, r10
    rsi = t66;

    // 0x141c468e4: imul rsi, r10
    rsi = t67;

    // 0x141c468e8: mov rcx, rsi
    rcx = v3952;

    // 0x141c468eb: shr rcx, 0x3c
    rcx = t68;

    // 0x141c468ef: mov rax, rsi
    rax = v3952;

    // 0x141c468f2: shr rax, 0x20
    rax = t69;

    // 0x141c468f6: shr rax, cl
    rax = t70;

    // 0x141c46903: mov rdx, r8
    rdx = v3881;

    // 0x141c46906: xor rdx, r9
    rdx = t71;

    // 0x141c46909: imul rdx, r9
    rdx = t72;

    // 0x141c4690d: mov rcx, rdx
    rcx = v3992;

    // 0x141c46910: shr rcx, 0x3c
    rcx = t73;

    // 0x141c46914: mov rdi, rdx
    rdi = v3992;

    // 0x141c46917: shr rdi, 0x20
    rdi = t74;

    // 0x141c4691b: shr rdi, cl
    rdi = t75;

    // 0x141c4691e: xor rax, rsi
    rax = t76;

    // 0x141c46921: imul rax, r10
    rax = t77;

    // 0x141c46925: xor rdi, rdx
    rdi = t78;

    // 0x141c46928: imul rdi, r9
    rdi = t79;

    // 0x141c4692c: xor rax, rdi
    rax = t80;

    // 0x141c46939: xor rdx, rax
    rdx = t81;

    // 0x141c46946: mov rsi, r8
    rsi = v3881;

    // 0x141c46949: xor rsi, rax
    rsi = t82;

    // 0x141c4694c: imul rsi, rax
    rsi = t83;

    // 0x141c46950: mov rcx, rsi
    rcx = v4070;

    // 0x141c46953: shr rcx, 0x3c
    rcx = t84;

    // 0x141c46957: mov r9, rsi
    r9 = v4070;

    // 0x141c4695a: shr r9, 0x20
    r9 = t85;

    // 0x141c4695e: shr r9, cl
    r9 = t86;

    // 0x141c46961: xor r9, rsi
    r9 = t87;

    // 0x141c46964: imul r9, rax
    r9 = t88;

    // 0x141c46968: xor r9, rdi
    r9 = t89;

    // 0x141c46975: xor rax, r9
    rax = t90;

    // 0x141c46978: or rax, rdx
    rax = t91;

    // 0x141c46985: xor r8, rdx
    r8 = t92;

    // 0x141c46988: imul r8, rdx
    r8 = t93;

    // 0x141c4698c: mov rcx, r8
    rcx = v4142;

    // 0x141c4698f: shr rcx, 0x3c
    rcx = t94;

    // 0x141c46993: mov rsi, r8
    rsi = v4142;

    // 0x141c46996: shr rsi, 0x20
    rsi = t95;

    // 0x141c4699a: shr rsi, cl
    rsi = t96;

    // 0x141c4699d: xor rsi, r8
    rsi = t97;

    // 0x141c469a0: imul rsi, rdx
    rsi = t98;

    // 0x141c469a4: xor rsi, rdi
    rsi = t99;

    // 0x141c469b1: xor rdx, rsi
    rdx = t100;

    // 0x141c469b4: xor r12b, r15b
    r12 = t101;

    // 0x141c469b7: movzx r15d, r12b
    r15 = t102;

    // 0x141c469bb: mov rcx, r15
    rcx = v4207;

    // 0x141c469be: imul rcx, r11
    rcx = t103;

    // 0x141c469c2: add rbx, rcx
    rbx = t104;

    // 0x141c469c5: or rdx, rax
    rdx = t105;

    // 0x141c469c8: not r13b
    r13 = t106;

    // 0x141c469cb: setne al
    rax = t107;

    // 0x141c469ce: and al, r13b
    rax = t108;

    // 0x141c469d1: and r14b, al
    r14 = t109;

    // 0x141c469d4: xor r14b, al
    r14 = t110;

    // 0x141c469dc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2792;

    // 0x141c469e0: add rdx, rax
    rdx = v4255;

    // 0x141c469f3: mov rax, qword ptr [rbp - 0x48]
    rax = v3377;

    // 0x141c469fe: sub rdx, rbx
    rdx = t111;

    // 0x141c46a01: add rdx, rax
    rdx = v4301;

    // 0x141c46a08: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3039;

    // 0x141c46a0e: movzx eax, r14b
    rax = t112;

    // 0x141c46a12: imul rdx, rax
    rdx = t113;

    // 0x141c46a16: mov rdi, rax
    rdi = v4330;

    // 0x141c46a20: add rcx, rdx
    rcx = t114;

    // 0x141c46a23: sub r11, rcx
    r11 = t115;

    // 0x141c46a2a: sub rax, rbx
    rax = t116;

    // 0x141c46a2d: lea rcx, [rbx + rdx]
    rcx = t117;

    // 0x141c46a31: sub rax, rdx
    rax = t118;

    // 0x141c46a34: imul r11, rsi
    r11 = v4357;

    // 0x141c46a38: mov r14, rsi
    r14 = v4321;

    // 0x141c46a3b: add rcx, r11
    rcx = t119;

    // 0x141c46a3e: sub rax, r11
    rax = t120;

    // 0x141c46a41: mov r12, qword ptr [rbp - 0x28]
    r12 = v2822;

    // 0x141c46a4d: mov eax, edi
    rax = t112;

    // 0x141c46a4f: not al
    rax = t121;

    // 0x141c46a51: movzx eax, al
    rax = t122;

    // 0x141c46a54: and eax, r15d
    rax = t123;

    // 0x141c46a61: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x141c46a7d: mov r15, qword ptr [rbp - 0x58]
    r15 = v2837;

    // 0x141c46a81: sub rcx, r15
    rcx = t124;

    // 0x141c46a84: or eax, r14d
    rax = t125;

    // 0x141c46a87: imul rax, rcx
    rax = t126;

    // 0x141c46a8b: add rdx, qword ptr [rbp - 0x10]
    rdx = t127;

    // 0x141c46a8f: sub rdx, rax
    rdx = t128;

    // 0x141c46a92: add r9, r15
    r9 = t129;

    // 0x141c46a95: add r9, rax
    r9 = t130;

    // 0x141c46aa2: mov r8, rsi
    r8 = v4413;

    // 0x141c46aa5: xor r8, rdi
    r8 = v4510;

    // 0x141c46aac: mov rcx, r8
    rcx = v4521;

    // 0x141c46ab3: mov rax, r8
    rax = v4521;

    // 0x141c46ac1: add r9, rdx
    r9 = v4502;

    // 0x141c46ad5: mov r8, rsi
    r8 = v4413;

    // 0x141c46ad8: xor r8, rdx
    r8 = v4573;

    // 0x141c46adf: mov rcx, r8
    rcx = v4584;

    // 0x141c46ae6: mov rdi, r8
    rdi = v4584;

    // 0x141c46b04: mov r10, rsi
    r10 = v4413;

    // 0x141c46b07: xor r10, r8
    r10 = v4631;

    // 0x141c46b0e: mov rcx, r10
    rcx = v4642;

    // 0x141c46b15: mov rdx, r10
    rdx = v4642;

    // 0x141c46b40: xor rsi, rdi
    rsi = v4698;

    // 0x141c46b47: mov rcx, rsi
    rcx = v4707;

    // 0x141c46b4e: mov r8, rsi
    r8 = v4707;

    // 0x141c46b65: or rcx, r11
    rcx = v4673;

    // 0x141c46b7f: or rax, rcx
    rax = v4745;

    // 0x141c46b9e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3304;

    // 0x141c46bba: imul rsi, r14
    rsi = v4821;

    // 0x141c46bd5: add r11, rax
    r11 = v4872;

    // 0x141c46bf5: imul r13, r14
    r13 = v4911;

    // 0x141c46c38: imul r14, qword ptr [rbp - 0xa0]
    r14 = t131;

    // 0x141c46c46: mov rcx, r15
    rcx = v4456;

    // 0x141c46c49: mov edi, ecx
    rdi = t132;

    // 0x141c46c4b: and edi, r10d
    rdi = t133;

    // 0x141c46c4e: lea eax, [r14 + r15]
    rax = t134;

    // 0x141c46c52: mov r8d, eax
    r8 = t134;

    // 0x141c46c55: and r8d, r10d
    r8 = t135;

    // 0x141c46c5d: add eax, ebx
    rax = t136;

    // 0x141c46c5f: and eax, r10d
    rax = t137;

    // 0x141c46c62: mov r12, r15
    r12 = v4456;

    // 0x141c46c65: shr r12, 0x1c
    r12 = t138;

    // 0x141c46c69: mov r13d, r12d
    r13 = t139;

    // 0x141c46c6c: and r13d, r10d
    r13 = t140;

    // 0x141c46c6f: mov r15, r14
    r15 = v5000;

    // 0x141c46c72: shr r15, 0x1c
    r15 = t141;

    // 0x141c46c7b: seta bl
    rbx = t142;

    // 0x141c46c7e: add r15d, ebx
    r15 = t143;

    // 0x141c46c81: add r12d, r15d
    r12 = t144;

    // 0x141c46c84: mov r8d, r12d
    r8 = t144;

    // 0x141c46c87: and r8d, r10d
    r8 = t145;

    // 0x141c46c95: setb dil
    rdi = t146;

    // 0x141c46c99: add r12d, edi
    r12 = t147;

    // 0x141c46c9c: mov r10, r12
    r10 = v5145;

    // 0x141c46c9f: shl r10, 0x1c
    r10 = t148;

    // 0x141c46ca3: or rax, r10
    rax = t149;

    // 0x141c46ca6: shr rcx, 0x38
    rcx = t150;

    // 0x141c46caa: shr r14, 0x38
    r14 = t151;

    // 0x141c46cae: add r14b, cl
    r14 = t152;

    // 0x141c46cc6: seta r8b
    r8 = t153;

    // 0x141c46cd1: sete r10b
    r10 = t154;

    // 0x141c46cd5: and bl, r10b
    rbx = t155;

    // 0x141c46cd8: or bl, r8b
    rbx = t156;

    // 0x141c46ce2: sete r8b
    r8 = t157;

    // 0x141c46ce6: and dil, r8b
    rdi = t158;

    // 0x141c46ce9: add dil, r14b
    rdi = t159;

    // 0x141c46cec: add dil, bl
    rdi = t160;

    // 0x141c46cf9: and rax, r11
    rax = t161;

    // 0x141c46cfc: mov r8, qword ptr [rbp - 0x68]
    r8 = v3304;

    // 0x141c46d03: add r9, rax
    r9 = t162;

    // 0x141c46d06: movzx eax, dil
    rax = t163;

    // 0x141c46d0a: shl rax, 0x38
    rax = t164;

    // 0x141c46d0e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4919;

    // 0x141c46d12: sub r9, rcx
    r9 = t165;

    // 0x141c46d15: add r9, rax
    r9 = t166;

    // 0x141c46d1e: sub r9, rdx
    r9 = v5319;

    // 0x141c46d21: add rsi, rdx
    rsi = v5335;

    // 0x141c46d24: mov r15, qword ptr [rbp - 0x10]
    r15 = v4985;

    // 0x141c46d2c: add rsi, r9
    rsi = v5351;

    // 0x141c46d4b: mov rdx, rcx
    rdx = v5375;

    // 0x141c46d4e: mov r10, rcx
    r10 = v5375;

    // 0x141c46d67: mov rsi, r9
    rsi = v5434;

    // 0x141c46d6e: or rax, rsi
    rax = v5390;

    // 0x141c46d71: mov rsi, r10
    rsi = v5399;

    // 0x141c46d90: mov r14, r11
    r14 = v5271;

    // 0x141c46d9d: add rax, r8
    rax = v5505;

    // 0x141c46da8: mov r15, r9
    r15 = v5525;

    // 0x141c46db2: mov r13, r10
    r13 = v5399;

    // 0x141c46dcc: or r11, rdi
    r11 = v5543;

    // 0x141c46df4: mov rbx, r8
    rbx = v5599;

    // 0x141c46df7: xor rbx, r10
    rbx = v5635;

    // 0x141c46dfe: mov rcx, rbx
    rcx = v5646;

    // 0x141c46e05: mov rdi, rbx
    rdi = v5646;

    // 0x141c46e0f: add r11, rax
    r11 = v5627;

    // 0x141c46e23: mov rbx, r8
    rbx = v5599;

    // 0x141c46e26: xor rbx, r10
    rbx = v5694;

    // 0x141c46e2d: mov rcx, rbx
    rcx = v5705;

    // 0x141c46e34: mov rax, rbx
    rax = v5705;

    // 0x141c46e5f: mov rbx, r8
    rbx = v5599;

    // 0x141c46e62: xor rbx, rdi
    rbx = v5761;

    // 0x141c46e69: mov rcx, rbx
    rcx = v5772;

    // 0x141c46e70: mov r14, rbx
    r14 = v5772;

    // 0x141c46ea4: mov rbx, r8
    rbx = v5599;

    // 0x141c46ea7: xor rbx, r10
    rbx = v5844;

    // 0x141c46eae: mov rcx, rbx
    rcx = v5855;

    // 0x141c46eb5: mov r14, rbx
    r14 = v5855;

    // 0x141c46ee1: add rax, r15
    rax = v5529;

    // 0x141c46f05: mov r9, rdi
    r9 = v5983;

    // 0x141c46f0c: or r11, r9
    r11 = v5959;

    // 0x141c46f3c: mov rbx, rax
    rbx = v6045;

    // 0x141c46f3f: xor rbx, r10
    rbx = v6052;

    // 0x141c46f46: mov rcx, rbx
    rcx = v6063;

    // 0x141c46f4d: mov r14, rbx
    r14 = v6063;

    // 0x141c46f64: or r11, rdi
    r11 = v6094;

    // 0x141c46f78: mov r10, rax
    r10 = v6045;

    // 0x141c46f7b: xor r10, rdi
    r10 = v6119;

    // 0x141c46f82: mov rcx, r10
    rcx = v6130;

    // 0x141c46f89: mov rbx, r10
    rbx = v6130;

    // 0x141c46fa7: mov r15, rax
    r15 = v6045;

    // 0x141c46faa: xor r15, r10
    r15 = v6177;

    // 0x141c46fb1: mov rcx, r15
    rcx = v6188;

    // 0x141c46fb8: mov rdi, r15
    rdi = v6188;

    // 0x141c46fe3: xor rax, r10
    rax = v6244;

    // 0x141c46fea: mov rcx, rax
    rcx = v6253;

    // 0x141c46ff1: mov rbx, rax
    rbx = v6253;

    // 0x141c47026: mov r10, r14
    r10 = v6325;

    // 0x141c4703b: imul rax, r10
    rax = v6329;

    // 0x141c47042: mov r12, qword ptr [rbp - 0x10]
    r12 = v4985;

    // 0x141c47061: mov rdi, rdx
    rdi = v6409;

    // 0x141c47068: or r11, rdi
    r11 = v6385;

    // 0x141c4708d: or r11, rcx
    r11 = v6468;

    // 0x141c470b0: mov rsi, rax
    rsi = v6512;

    // 0x141c470b3: xor rsi, rdi
    rsi = v6519;

    // 0x141c470ba: mov rcx, rsi
    rcx = v6530;

    // 0x141c470c1: mov rdx, rsi
    rdx = v6530;

    // 0x141c470d8: mov r9, rax
    r9 = v6512;

    // 0x141c470db: xor r9, r8
    r9 = v6566;

    // 0x141c470e2: mov rcx, r9
    rcx = v6577;

    // 0x141c470e9: mov rsi, r9
    rsi = v6577;

    // 0x141c4710b: mov r8, rax
    r8 = v6512;

    // 0x141c4710e: xor r8, rdi
    r8 = v6628;

    // 0x141c47115: mov rcx, r8
    rcx = v6639;

    // 0x141c4711c: mov r9, r8
    r9 = v6639;

    // 0x141c4714a: mov rdx, r14
    rdx = v6325;

    // 0x141c4714d: mov r13, r14
    r13 = v6325;

    // 0x141c47156: mov r14, rbx
    r14 = v6337;

    // 0x141c4716c: xor rax, r8
    rax = v6742;

    // 0x141c47173: mov rcx, rax
    rcx = v6751;

    // 0x141c4717a: mov r9, rax
    r9 = v6751;

    // 0x141c471a9: mov r15, rax
    r15 = v6812;

    // 0x141c471b3: add rdx, r11
    rdx = v6716;

    // 0x141c471b6: mov r10, qword ptr [rbp - 0x90]
    r10 = v3291;

    // 0x141c471bd: mov r11, r13
    r11 = v6706;

    // 0x141c471cd: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x141c471d4: mov rax, r11
    rax = v6848;

    // 0x141c47205: mov r13, qword ptr [rbp - 0x18]
    r13 = v4389;

    // 0x141c47209: imul r8, r13
    r8 = v6906;

    // 0x141c4720d: mov rax, r14
    rax = v6724;

    // 0x141c4721c: mov r14, qword ptr [rbp - 0x28]
    r14 = v2822;

    // 0x141c47227: sub rcx, r9
    rcx = v6954;

    // 0x141c4723b: add rdi, rsi
    rdi = v6972;

    // 0x141c47241: add r8, r9
    r8 = v6992;

    // 0x141c47248: add r8, rdi
    r8 = v7000;

    // 0x141c47265: mov rsi, r11
    rsi = v6848;

    // 0x141c4726b: imul rsi, r13
    rsi = v7041;

    // 0x141c4726f: mov r11, rsi
    r11 = v7049;

    // 0x141c47299: mov r13, r14
    r13 = v6948;

    // 0x141c4729c: sub rcx, rdi
    rcx = v7090;

    // 0x141c472a8: add r9, rdi
    r9 = v7128;

    // 0x141c472af: add r9, rcx
    r9 = v7136;

    // 0x141c472f4: mov r9, rcx
    r9 = v7213;

    // 0x141c47305: mov r11, qword ptr [rbp - 0x70]
    r11 = v2792;

    // 0x141c47309: mov rdi, r11
    rdi = v7229;

    // 0x141c4730c: xor rdi, rax
    rdi = v7227;

    // 0x141c47313: mov rcx, rdi
    rcx = v7240;

    // 0x141c4731a: mov r10, rdi
    r10 = v7240;

    // 0x141c47324: add r9, rsi
    r9 = v7221;

    // 0x141c47339: mov r14, r10
    r14 = v7299;

    // 0x141c4734d: mov r10, r11
    r10 = v7229;

    // 0x141c47350: mov r15, r11
    r15 = v7229;

    // 0x141c47353: xor r10, rsi
    r10 = v7319;

    // 0x141c4735a: mov rcx, r10
    rcx = v7332;

    // 0x141c47361: mov rdi, r10
    rdi = v7332;

    // 0x141c47375: mov rbx, r15
    rbx = v7323;

    // 0x141c47378: xor rbx, r11
    rbx = v7361;

    // 0x141c4737f: mov rcx, rbx
    rcx = v7372;

    // 0x141c47386: mov rax, rbx
    rax = v7372;

    // 0x141c4738d: shr rax, cl
    rax = v7387;

    // 0x141c473b8: mov r10, r15
    r10 = v7323;

    // 0x141c473bb: xor r10, rdi
    r10 = v7439;

    // 0x141c473c2: mov rcx, r10
    rcx = v7450;

    // 0x141c473c9: mov r11, r10
    r11 = v7450;

    // 0x141c473f4: mov r11, r15
    r11 = v7323;

    // 0x141c473f7: xor r11, r10
    r11 = v7506;

    // 0x141c473fe: mov rcx, r11
    rcx = v7517;

    // 0x141c47405: mov rbx, r11
    rbx = v7517;

    // 0x141c47443: mov r11, rsi
    r11 = v7608;

    // 0x141c47450: mov r15, qword ptr [rbp - 0x40]
    r15 = v3265;

    // 0x141c47454: mov rdi, r15
    rdi = v7614;

    // 0x141c4745e: mov rcx, rdi
    rcx = v7625;

    // 0x141c47465: mov r10, rdi
    r10 = v7625;

    // 0x141c47473: mov r9, r11
    r9 = v7654;

    // 0x141c4748b: mov r11, r15
    r11 = v7614;

    // 0x141c47495: mov rcx, r11
    rcx = v7696;

    // 0x141c4749c: mov rsi, r11
    rsi = v7696;

    // 0x141c474a3: shr rsi, cl
    rsi = v7711;

    // 0x141c474ba: mov r11, r15
    r11 = v7614;

    // 0x141c474c4: mov rcx, r11
    rcx = v7754;

    // 0x141c474cb: mov rbx, r11
    rbx = v7754;

    // 0x141c47506: mov r11, r15
    r11 = v7614;

    // 0x141c47510: mov rcx, r11
    rcx = v7837;

    // 0x141c47517: mov rbx, r11
    rbx = v7837;

    // 0x141c47538: imul rax, r9
    rax = v7586;

    // 0x141c4753c: mov r11, qword ptr [rbp - 0x30]
    r11 = v2794;

    // 0x141c47543: mov r14, r13
    r14 = v7102;

    // 0x141c47587: mov rdi, r15
    rdi = v7614;

    // 0x141c47591: mov rcx, rdi
    rcx = v7970;

    // 0x141c47598: mov r8, rdi
    r8 = v7970;

    // 0x141c475ba: add rsi, rax
    rsi = v7893;

    // 0x141c475bd: mov rax, r8
    rax = v8028;

    // 0x141c475d4: add rdx, rsi
    rdx = v8046;

    // 0x141c475e1: mov rax, r9
    rax = v7955;

    // 0x141c475eb: mov rcx, rax
    rcx = v8097;

    // 0x141c475f2: mov rsi, rax
    rsi = v8097;

    // 0x141c47609: mov r10, r9
    r10 = v7955;

    // 0x141c47613: mov rcx, r10
    rcx = v8144;

    // 0x141c4761a: mov rax, r10
    rax = v8144;

    // 0x141c4763c: mov r8, r9
    r8 = v7955;

    // 0x141c47646: mov rcx, r8
    rcx = v8206;

    // 0x141c4764d: mov r10, r8
    r10 = v8206;

    // 0x141c47664: mov rsi, rcx
    rsi = v8237;

    // 0x141c4768f: mov r10, r12
    r10 = v6375;

    // 0x141c476b0: mov r14, r8
    r14 = v8329;

    // 0x141c476ba: mov rcx, rsi
    rcx = v8244;

    // 0x141c476cd: mov rdi, r9
    rdi = v7955;

    // 0x141c476d7: mov rcx, rdi
    rcx = v8368;

    // 0x141c476de: mov r8, rdi
    r8 = v8368;

    // 0x141c47727: mov rdi, r9
    rdi = v7955;

    // 0x141c47731: mov rcx, rdi
    rcx = v8477;

    // 0x141c47738: mov r11, rdi
    r11 = v8477;

    // 0x141c47753: lea r8, [rdx + r14]
    r8 = v8078;

    // 0x141c47757: mov rax, r11
    rax = v8517;

    // 0x141c4776b: mov rbx, r13
    rbx = v8547;

    // 0x141c4776e: xor rbx, rsi
    rbx = v8554;

    // 0x141c47775: mov rcx, rbx
    rcx = v8565;

    // 0x141c4777c: mov r11, rbx
    r11 = v8565;

    // 0x141c477a4: mov rbx, r13
    rbx = v8547;

    // 0x141c477a7: xor rbx, rsi
    rbx = v8615;

    // 0x141c477ae: mov rcx, rbx
    rcx = v8626;

    // 0x141c477b5: mov rax, rbx
    rax = v8626;

    // 0x141c477e0: mov rbx, r13
    rbx = v8547;

    // 0x141c477e3: xor rbx, r11
    rbx = v8682;

    // 0x141c477ea: mov rcx, rbx
    rcx = v8693;

    // 0x141c477f1: mov r14, rbx
    r14 = v8693;

    // 0x141c4781c: xor r13, rbx
    r13 = v8749;

    // 0x141c47823: mov rcx, r13
    rcx = v8758;

    // 0x141c4782a: mov r14, r13
    r14 = v8758;

    // 0x141c4784b: or rax, r11
    rax = v8742;

    // 0x141c47854: or rax, rsi
    rax = v8675;

    // 0x141c4785a: mov rsi, rcx
    rsi = v8839;

    // 0x141c4786e: mov r12, qword ptr [rbp - 0x30]
    r12 = v2794;

    // 0x141c47886: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6812;

    // 0x141c478a1: mov r15, r9
    r15 = v7955;

    // 0x141c478b7: mov r11, rcx
    r11 = v8875;

    // 0x141c4791e: mov rbx, rax
    rbx = v9083;

    // 0x141c47928: mov rcx, rbx
    rcx = v9101;

    // 0x141c4792f: mov r11, rbx
    r11 = v9101;

    // 0x141c47943: mov r9, qword ptr [rbp - 0xe8]
    r9 = v7148;

    // 0x141c4794a: mov r14, qword ptr [rbp - 0xd8]
    r14 = v7269;

    // 0x141c47966: mov rbx, rax
    rbx = v9083;

    // 0x141c47970: mov rcx, rbx
    rcx = v9169;

    // 0x141c47977: mov r9, rbx
    r9 = v9169;

    // 0x141c479a2: mov rbx, rax
    rbx = v9083;

    // 0x141c479ac: mov rcx, rbx
    rcx = v9236;

    // 0x141c479b3: mov r14, rbx
    r14 = v9236;

    // 0x141c479e5: mov rcx, rax
    rcx = v9301;

    // 0x141c479ec: mov r14, rax
    r14 = v9301;

    // 0x141c47a21: mov rsi, rax
    rsi = v9382;

    // 0x141c47a2b: sub r8, rdi
    r8 = v9402;

    // 0x141c47a42: add rdx, qword ptr [rbp - 0xb0]
    rdx = v9428;

    // 0x141c47a49: add rdx, rdi
    rdx = v9436;

    // 0x141c47a59: mov rdx, rcx
    rdx = v9454;

    // 0x141c47a65: mov r10, qword ptr [rbp - 0x58]
    r10 = v5201;

    // 0x141c47a70: add rdx, rax
    rdx = v9462;

    // 0x141c47a77: mov r11, qword ptr [rbp - 0x60]
    r11 = v3216;

    // 0x141c47a7b: sub r11, r10
    r11 = v9513;

    // 0x141c47a7e: mov r13, qword ptr [rbp - 0x18]
    r13 = v7654;

    // 0x141c47a82: imul r13, r11
    r13 = v9515;

    // 0x141c47a86: add r10, r13
    r10 = v9525;

    // 0x141c47a89: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3278;

    // 0x141c47a90: mov eax, edx
    rax = t167;

    // 0x141c47a92: and eax, 0x2b00ac
    rax = t168;

    // 0x141c47a97: add eax, eax
    rax = t169;

    // 0x141c47a99: lea ecx, [rdx - 0x54ff54]
    rcx = t170;

    // 0x141c47aa5: and ecx, r9d
    rcx = t171;

    // 0x141c47aa8: neg eax
    rax = t172;

    // 0x141c47aaa: lea r15d, [rdx + rax]
    r15 = t173;

    // 0x141c47aae: add r15d, 0xffab00ac
    r15 = t174;

    // 0x141c47ab5: and r15d, r9d
    r15 = t175;

    // 0x141c47ab8: mov rax, rdx
    rax = v9537;

    // 0x141c47abb: shr rax, 0x18
    rax = t176;

    // 0x141c47abf: mov r8, rdx
    r8 = v9537;

    // 0x141c47ac2: shr r8, 0x17
    r8 = t177;

    // 0x141c47ac6: and r8d, 0xffd6da8f
    r8 = t178;

    // 0x141c47ad5: setb sil
    rsi = t179;

    // 0x141c47ade: seta dil
    rdi = t180;

    // 0x141c47ae2: lea ecx, [rsi + rax]
    rcx = t181;

    // 0x141c47ae5: add ecx, 0xffeb6d47
    rcx = t182;

    // 0x141c47aeb: mov ebx, ecx
    rbx = t182;

    // 0x141c47aed: and ebx, r9d
    rbx = t183;

    // 0x141c47af0: sub ecx, r8d
    rcx = t184;

    // 0x141c47af3: sub ecx, edi
    rcx = t185;

    // 0x141c47af5: and r9d, ecx
    r9 = t186;

    // 0x141c47af8: shl rcx, 0x18
    rcx = t187;

    // 0x141c47afc: or r15, rcx
    r15 = t188;

    // 0x141c47aff: lea r12d, [rsi + rax]
    r12 = t189;

    // 0x141c47b03: mov r14, rdx
    r14 = v9537;

    // 0x141c47b06: shr r14, 0x30
    r14 = t190;

    // 0x141c47b0a: shr rdx, 0x2f
    rdx = t191;

    // 0x141c47b0e: and edx, 0x6229
    rdx = t192;

    // 0x141c47b1c: setb cl
    rcx = t193;

    // 0x141c47b28: sete al
    rax = t194;

    // 0x141c47b2b: and eax, esi
    rax = t195;

    // 0x141c47b2d: or eax, ecx
    rax = t196;

    // 0x141c47b2f: add r8d, edi
    r8 = t197;

    // 0x141c47b32: neg r8d
    r8 = t198;

    // 0x141c47b3e: sete cl
    rcx = t199;

    // 0x141c47b41: and ecx, edi
    rcx = t200;

    // 0x141c47b48: seta sil
    rsi = t201;

    // 0x141c47b4c: or esi, ecx
    rsi = t202;

    // 0x141c47b4e: add esi, edx
    rsi = t203;

    // 0x141c47b50: add eax, r14d
    rax = t204;

    // 0x141c47b53: sub eax, esi
    rax = t205;

    // 0x141c47b5f: and rcx, r15
    rcx = t206;

    // 0x141c47b62: add eax, 0xffffb114
    rax = t207;

    // 0x141c47b67: shl rax, 0x30
    rax = t208;

    // 0x141c47b6b: sub rcx, r10
    rcx = t209;

    // 0x141c47b6e: add rcx, rax
    rcx = t210;

    // 0x141c47b7b: imul rax, qword ptr [rbp - 0x60]
    rax = t211;

    // 0x141c47b80: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7903;

    // 0x141c47b88: sub rax, r10
    rax = t212;

    // 0x141c47b8b: add r10, rcx
    r10 = v9529;

    // 0x141c47b8e: sub rax, rcx
    rax = v9946;

    // 0x141c47b91: add rcx, r13
    rcx = v9525;

    // 0x141c47b94: sub r11, rcx
    r11 = t213;

    // 0x141c47b97: mov r8, qword ptr [rbp - 0x48]
    r8 = v7999;

    // 0x141c47b9f: add r10, rax
    r10 = v9954;

    // 0x141c47ba2: sub r11, rax
    r11 = v9978;

    // 0x141c47ba5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9382;

    // 0x141c47ba9: mov r13, rdi
    r13 = v10008;

    // 0x141c47bac: or r13, qword ptr [rbp - 0x28]
    r13 = v8448;

    // 0x141c47bb0: mov rax, r13
    rax = v10012;

    // 0x141c47bb3: mov r14, qword ptr [rbp - 0x88]
    r14 = v8316;

    // 0x141c47bba: or rax, r14
    rax = v10021;

    // 0x141c47bc5: add r11, r10
    r11 = v9992;

    // 0x141c47bc8: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8424;

    // 0x141c47bd6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3252;

    // 0x141c47bdd: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7955;

    // 0x141c47be1: sub rsi, rbx
    rsi = t214;

    // 0x141c47be4: mov rcx, rdx
    rcx = v9940;

    // 0x141c47be7: or rcx, r8
    rcx = v9986;

    // 0x141c47bea: mov r10, rcx
    r10 = v10076;

    // 0x141c47bed: mov r15, qword ptr [rbp - 0x18]
    r15 = v7654;

    // 0x141c47bf1: or r10, r15
    r10 = v10085;

    // 0x141c47bf4: mov rdx, rax
    rdx = v10023;

    // 0x141c47bf7: or rdx, r10
    rdx = v10087;

    // 0x141c47bfa: imul rsi, rdx
    rsi = v10066;

    // 0x141c47bfe: add rsi, rbx
    rsi = t215;

    // 0x141c47c01: mov r8, rsi
    r8 = v10107;

    // 0x141c47c04: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5539;

    // 0x141c47c08: mov rax, qword ptr [rbp - 0x98]
    rax = v3278;

    // 0x141c47c0f: sub rsi, rax
    rsi = t216;

    // 0x141c47c19: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x141c47c20: mov r9, qword ptr [rbp - 0x10]
    r9 = v9494;

    // 0x141c47c46: add r8, rax
    r8 = v10119;

    // 0x141c47c4e: mov r9, qword ptr [rbp - 0x58]
    r9 = v5201;

    // 0x141c47c52: mov rsi, r9
    rsi = v10221;

    // 0x141c47c76: mov r8, r9
    r8 = v10261;

    // 0x141c47c7d: or r8, rsi
    r8 = v10268;

    // 0x141c47c80: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3317;

    // 0x141c47c87: sub rsi, r8
    rsi = t217;

    // 0x141c47c8a: imul rsi, rdx
    rsi = v10286;

    // 0x141c47c8e: add rsi, r8
    rsi = t218;

    // 0x141c47ca3: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x141c47cb4: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2792;

    // 0x141c47cc9: add rdx, rsi
    rdx = v10338;

    // 0x141c47ccc: imul rdx, r15
    rdx = v10346;

    // 0x141c47ce9: mov r11, rcx
    r11 = v10374;

    // 0x141c47cf3: mov rax, qword ptr [rbp - 0xb8]
    rax = v8839;

    // 0x141c47cfa: or rax, r11
    rax = v10387;

    // 0x141c47d07: imul r11, rax
    r11 = v10396;

    // 0x141c47d0b: sub rsi, r9
    rsi = v10358;

    // 0x141c47d0e: add r11, rsi
    r11 = v10398;

    // 0x141c47d11: add rsi, rcx
    rsi = v10374;

    // 0x141c47d17: add rdx, r9
    rdx = v10426;

    // 0x141c47d1a: mov r15, qword ptr [rbp - 0x88]
    r15 = v8316;

    // 0x141c47d25: sub rsi, r11
    rsi = v10418;

    // 0x141c47d28: add rdx, r11
    rdx = v10434;

    // 0x141c47d3c: add rcx, rsi
    rcx = v10474;

    // 0x141c47d51: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3330;

    // 0x141c47d58: imul rcx, rdx
    rcx = t219;

    // 0x141c47d5c: sub rdx, rbx
    rdx = v10499;

    // 0x141c47d5f: imul rdx, r10
    rdx = v10505;

    // 0x141c47d63: sub rcx, rbx
    rcx = v10501;

    // 0x141c47d66: sub rcx, rdx
    rcx = t220;

    // 0x141c47d69: mov rax, qword ptr [rbp - 0x60]
    rax = v10023;

    // 0x141c47d71: add rcx, rdx
    rcx = v10513;

    // 0x141c47d74: add rcx, rbx
    rcx = v10539;

    // 0x141c47d7f: or r10, qword ptr [rbp - 0x108]
    r10 = t221;

    // 0x141c47d86: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3343;

    // 0x141c47d8d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3468;

    // 0x141c47d94: sub rdx, rcx
    rdx = t222;

    // 0x141c47d97: imul r10, rdx
    r10 = t223;

    // 0x141c47d9b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7955;

    // 0x141c47d9f: sub rsi, rcx
    rsi = t224;

    // 0x141c47da2: add rcx, r10
    rcx = t225;

    // 0x141c47da5: sub rsi, r10
    rsi = t226;

    // 0x141c47da8: sub rdx, r10
    rdx = t227;

    // 0x141c47daf: add rcx, rsi
    rcx = v10599;

    // 0x141c47db2: sub rdx, rsi
    rdx = v10615;

    // 0x141c47db9: add rdx, rcx
    rdx = v10627;

    // 0x141c47de8: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3345;

    // 0x141c47def: imul rsi, rdi
    rsi = t228;

    // 0x141c47df3: mov r11, qword ptr [rbp - 0x20]
    r11 = v5539;

    // 0x141c47df7: sub rdi, r11
    rdi = t229;

    // 0x141c47e04: mov r9, qword ptr [rbp - 0x18]
    r9 = v7654;

    // 0x141c47e08: imul rcx, r9
    rcx = v10703;

    // 0x141c47e16: imul r8, r9
    r8 = v10711;

    // 0x141c47e1a: imul r9, rdi
    r9 = v10695;

    // 0x141c47e1e: add r11, r9
    r11 = t230;

    // 0x141c47e21: mov r10, qword ptr [rbp - 0x90]
    r10 = v3291;

    // 0x141c47e28: sub r10, r11
    r10 = t231;

    // 0x141c47e2b: add rdx, r10
    rdx = t232;

    // 0x141c47e2e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7903;

    // 0x141c47e36: mov r10, r11
    r10 = v10721;

    // 0x141c47e39: sub rsi, r11
    rsi = t233;

    // 0x141c47e3c: add r10, rdx
    r10 = v10753;

    // 0x141c47e3f: sub rsi, rdx
    rsi = v10755;

    // 0x141c47e42: add rdx, r9
    rdx = v10717;

    // 0x141c47e45: sub rdi, rdx
    rdi = t234;

    // 0x141c47e48: mov r9, qword ptr [rbp - 0x48]
    r9 = v7999;

    // 0x141c47e50: add r10, rsi
    r10 = v10763;

    // 0x141c47e53: sub rdi, rsi
    rdi = v10787;

    // 0x141c47e5a: add rdi, r10
    rdi = v10801;

    // 0x141c47e65: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7299;

    // 0x141c47e6c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8028;

    // 0x141c47e87: mov rdi, r9
    rdi = v10795;

    // 0x141c47e8a: add rax, rdx
    rax = v10840;

    // 0x141c47e9e: add rdx, rax
    rdx = v10868;

    // 0x141c47ea1: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8517;

    // 0x141c47eb8: mov r9, qword ptr [rbp - 0x28]
    r9 = v8448;

    // 0x141c47ec0: add rax, rdx
    rax = v10890;

    // 0x141c47ee4: mov r10, qword ptr [rbp - 0x40]
    r10 = v9382;

    // 0x141c47eec: add rsi, rdx
    rsi = v10952;

    // 0x141c47f08: sub r8, rax
    r8 = v10713;

    // 0x141c47f1c: sub r8, rdx
    r8 = v10999;

    // 0x141c47f30: sub r8, rsi
    r8 = v11021;

    // 0x141c47f44: sub r8, rdi
    r8 = v11043;

    // 0x141c47f5c: add rcx, rax
    rcx = v11087;

    // 0x141c47f5f: add rcx, rdx
    rcx = v11095;

    // 0x141c47f62: add rcx, rsi
    rcx = v11103;

    // 0x141c47f65: add rcx, rdi
    rcx = v11111;

    // 0x141c47f68: add rcx, r9
    rcx = v11119;

    // 0x141c47f83: pop rbp
    rbp = v2057;

    // 0x1428f56e3: mov rbp, rsp
    rbp = v11166;

    // 0x1428f56ed: mov rsi, qword ptr [r12 + 0x50]
    rsi = v10202;

    // 0x1428f56f6: mov rdi, qword ptr [r12 + 0x198]
    rdi = v10966;

    // 0x1428f5708: mov rcx, rsi
    rcx = v11188;

    // 0x1428f570b: and rcx, rax
    rcx = t235;

    // 0x1428f570e: lea rdx, [rsi + 0x1240]
    rdx = t236;

    // 0x1428f5715: and rdx, rax
    rdx = t237;

    // 0x1428f5718: mov rax, rsi
    rax = v11188;

    // 0x1428f571b: shr rax, 0x26
    rax = t238;

    // 0x1428f5722: adc eax, 0
    rax = t239;

    // 0x1428f5725: shl rax, 0x26
    rax = t240;

    // 0x1428f5729: or rax, rdx
    rax = t241;

    // 0x1428f574d: mov rcx, rdi
    rcx = v11201;

    // 0x1428f5754: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1428f5770: mov r11, rcx
    r11 = v11294;

    // 0x1428f5773: mov rcx, rdi
    rcx = v11300;

    // 0x1428f5779: mov rsi, rcx
    rsi = v11315;

    // 0x1428f579a: add rdx, r8
    rdx = v11347;

    // 0x1428f57aa: mov rbx, r11
    rbx = v11311;

    // 0x1428f57bd: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1428f57d0: add rsi, r8
    rsi = v11420;

    // 0x1428f57e4: mov r9, r11
    r9 = v11403;

    // 0x1428f5802: add r8, rdi
    r8 = v11300;

    // 0x1428f5805: sub rdi, rax
    rdi = t242;

    // 0x1428f5824: mov r10, qword ptr [r12 + 0xf0]
    r10 = v10478;

    // 0x1428f583d: mov r9, r10
    r9 = v11549;

    // 0x1428f5840: mov r13, r10
    r13 = v11549;

    // 0x1428f585b: or r11, r9
    r11 = v11564;

    // 0x1428f5860: mov r15, r10
    r15 = v11549;

    // 0x1428f5867: mov r10, r12
    r10 = v10136;

    // 0x1428f588b: or r9, r15
    r9 = v11668;

    // 0x1428f588e: mov r11, r13
    r11 = v11573;

    // 0x1428f58a5: btr r9, 0x3f
    r9 = v11689;

    // 0x1428f58aa: or r9, rcx
    r9 = v11732;

    // 0x1428f58b7: mov rbx, r13
    rbx = v11573;

    // 0x1428f58ba: xor rbx, r11
    rbx = v11741;

    // 0x1428f58c1: mov rcx, rbx
    rcx = v11752;

    // 0x1428f58c8: mov r14, rbx
    r14 = v11752;

    // 0x1428f58d5: mov r15, r14
    r15 = v11781;

    // 0x1428f58e2: mov r12, r13
    r12 = v11573;

    // 0x1428f58e5: xor r12, r14
    r12 = v11790;

    // 0x1428f58ec: mov rcx, r12
    rcx = v11801;

    // 0x1428f58f3: mov rbx, r12
    rbx = v11801;

    // 0x1428f5915: mov r14, r13
    r14 = v11573;

    // 0x1428f591f: xor r14, r11
    r14 = v11852;

    // 0x1428f5926: mov rcx, r14
    rcx = v11874;

    // 0x1428f592d: mov r12, r14
    r12 = v11874;

    // 0x1428f595f: mov r11, r9
    r11 = v11734;

    // 0x1428f5967: or r14, rcx
    r14 = v11905;

    // 0x1428f5977: mov r12, r13
    r12 = v11573;

    // 0x1428f597a: xor r12, r14
    r12 = v11976;

    // 0x1428f5981: mov rcx, r12
    rcx = v11987;

    // 0x1428f5988: mov r13, r12
    r13 = v11987;

    // 0x1428f59ad: mov rcx, qword ptr [r10]
    rcx = v10138;

    // 0x1428f59b7: mov rcx, qword ptr [r10 + 8]
    rcx = v10045;

    // 0x1428f59c2: mov rcx, qword ptr [r10 + 0x30]
    rcx = v10115;

    // 0x1428f59cd: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v10298;

    // 0x1428f59db: mov rcx, qword ptr [r10 + 0x150]
    rcx = v10647;

    // 0x1428f59e9: mov rcx, qword ptr [r10 + 0x170]
    rcx = v10821;

    // 0x1428f5a41: imul rax, rcx
    rax = v12200;

    // 0x1428f5a48: mov r9, qword ptr [rbp - 0x10]
    r9 = v11536;

    // 0x1428f5a5f: mov r10, qword ptr [rbp - 0x20]
    r10 = v11383;

    // 0x1428f5a98: sub rax, rcx
    rax = v12279;

    // 0x1428f5aa8: mov r14, qword ptr [rbp - 0x30]
    r14 = v11403;

    // 0x1428f5aaf: add rdx, rcx
    rdx = v12307;

    // 0x1428f5ab6: add rdx, rsi
    rdx = v12315;

    // 0x1428f5aee: mov r9, rbx
    r9 = v12226;

    // 0x1428f5af8: mov rcx, r9
    rcx = v12391;

    // 0x1428f5aff: mov rdi, r9
    rdi = v12391;

    // 0x1428f5b16: mov r11, rbx
    r11 = v12226;

    // 0x1428f5b20: mov rcx, r11
    rcx = v12438;

    // 0x1428f5b27: mov r13, r11
    r13 = v12438;

    // 0x1428f5b49: mov r9, rbx
    r9 = v12226;

    // 0x1428f5b53: mov rcx, r9
    rcx = v12500;

    // 0x1428f5b5a: mov r11, r9
    r11 = v12500;

    // 0x1428f5baf: mov r11, rbx
    r11 = v12226;

    // 0x1428f5bb2: mov r12, rbx
    r12 = v12226;

    // 0x1428f5bc3: mov rcx, r11
    rcx = v12625;

    // 0x1428f5bca: mov rbx, r11
    rbx = v12625;

    // 0x1428f5bd1: shr rbx, cl
    rbx = v12640;

    // 0x1428f5c10: add rcx, rsi
    rcx = v12718;

    // 0x1428f5c13: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11296;

    // 0x1428f5c2b: sub rax, rcx
    rax = v12753;

    // 0x1428f5c3e: add r8, rcx
    r8 = v12779;

    // 0x1428f5c41: mov r9, qword ptr [rbp - 0x10]
    r9 = v11536;

    // 0x1428f5c49: add r8, rsi
    r8 = v12787;

    // 0x1428f5c8a: sub rax, rsi
    rax = v12858;

    // 0x1428f5ca1: add rcx, rsi
    rcx = v12884;

    // 0x1428f5cb5: add r10, rdi
    r10 = v12902;

    // 0x1428f5cc2: mov rax, qword ptr [rbp - 0x40]
    rax = v12148;

    // 0x1428f5cc6: mov r9, rax
    r9 = v12924;

    // 0x1428f5cc9: xor r9, rdi
    r9 = v12922;

    // 0x1428f5cd0: mov rcx, r9
    rcx = v12935;

    // 0x1428f5cd7: mov rsi, r9
    rsi = v12935;

    // 0x1428f5ceb: mov rbx, rax
    rbx = v12924;

    // 0x1428f5cee: mov r14, rax
    r14 = v12924;

    // 0x1428f5cf1: xor rbx, r11
    rbx = v12964;

    // 0x1428f5cf8: mov rcx, rbx
    rcx = v12977;

    // 0x1428f5cff: mov rax, rbx
    rax = v12977;

    // 0x1428f5d21: mov r11, r14
    r11 = v12968;

    // 0x1428f5d24: xor r11, r9
    r11 = v13028;

    // 0x1428f5d2b: mov rcx, r11
    rcx = v13039;

    // 0x1428f5d32: mov rdi, r11
    rdi = v13039;

    // 0x1428f5d50: mov r11, r14
    r11 = v12968;

    // 0x1428f5d53: xor r11, r9
    r11 = v13086;

    // 0x1428f5d5a: mov rcx, r11
    rcx = v13097;

    // 0x1428f5d61: mov rbx, r11
    rbx = v13097;

    // 0x1428f5db8: mov r11, r14
    r11 = v12968;

    // 0x1428f5dbb: xor r11, r9
    r11 = v13206;

    // 0x1428f5dc2: mov rcx, r11
    rcx = v13217;

    // 0x1428f5dc9: mov r14, r11
    r14 = v13217;

    // 0x1428f5def: mov r11, rax
    r11 = v13281;

    // 0x1428f5dfc: mov r9, r12
    r9 = v12605;

    // 0x1428f5e06: mov rcx, r9
    rcx = v13296;

    // 0x1428f5e0d: mov rax, r9
    rax = v13296;

    // 0x1428f5e36: mov rcx, rax
    rcx = v13358;

    // 0x1428f5e44: mov rax, qword ptr [rbp - 0x20]
    rax = v11383;

    // 0x1428f5e48: mov r12, qword ptr [rbp - 0x18]
    r12 = v11296;

    // 0x1428f5e5d: sub rdx, rdi
    rdx = v13404;

    // 0x1428f5e64: add rdx, rdi
    rdx = v13378;

    // 0x1428f5e67: sub rcx, rdx
    rcx = v13365;

    // 0x1428f5e81: mov rax, r14
    rax = v13327;

    // 0x1428f5e84: mov rbx, r14
    rbx = v13327;

    // 0x1428f5e87: xor rbx, r9
    rbx = v13444;

    // 0x1428f5e8e: mov rcx, rbx
    rcx = v13457;

    // 0x1428f5e95: mov rdi, rbx
    rdi = v13457;

    // 0x1428f5ea9: mov rsi, rax
    rsi = v13446;

    // 0x1428f5eac: mov r11, rax
    r11 = v13446;

    // 0x1428f5eaf: xor rsi, r14
    rsi = v13486;

    // 0x1428f5eb6: mov rcx, rsi
    rcx = v13499;

    // 0x1428f5ebd: mov rax, rsi
    rax = v13499;

    // 0x1428f5eef: mov r9, r11
    r9 = v13490;

    // 0x1428f5ef2: xor r9, rdi
    r9 = v13566;

    // 0x1428f5ef9: mov rcx, r9
    rcx = v13577;

    // 0x1428f5f00: mov rbx, r9
    rbx = v13577;

    // 0x1428f5f21: mov r14, r12
    r14 = v13384;

    // 0x1428f5f43: mov rdi, r11
    rdi = v13490;

    // 0x1428f5f46: xor rdi, rsi
    rdi = v13666;

    // 0x1428f5f4d: mov rcx, rdi
    rcx = v13688;

    // 0x1428f5f54: mov r9, rdi
    r9 = v13688;

    // 0x1428f5f73: mov rdi, r12
    rdi = v13384;

    // 0x1428f5f98: mov r9, rsi
    r9 = v13773;

    // 0x1428f5fa9: mov rdi, r11
    rdi = v13490;

    // 0x1428f5fac: xor rdi, rsi
    rdi = v13793;

    // 0x1428f5fb3: mov rcx, rdi
    rcx = v13804;

    // 0x1428f5fba: mov r8, rdi
    r8 = v13804;

    // 0x1428f5fd5: add r13, rdx
    r13 = v13418;

    // 0x1428f5fd8: mov rax, r8
    rax = v13844;

    // 0x1428f5fdb: sub rax, r13
    rax = v13870;

    // 0x1428f5ff5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11573;

    // 0x1428f5ffc: xor rdx, rax
    rdx = v13890;

    // 0x1428f6003: mov rcx, rdx
    rcx = v13901;

    // 0x1428f600a: mov r8, rdx
    r8 = v13901;

    // 0x1428f6023: mov r14, qword ptr [rbp - 0x10]
    r14 = v11536;

    // 0x1428f603b: sub rdi, r10
    rdi = v13965;

    // 0x1428f6049: sub r8, r13
    r8 = v13941;

    // 0x1428f604c: sub r8, r11
    r8 = v13992;

    // 0x1428f604f: sub r8, rdi
    r8 = v14000;

    // 0x1428f6069: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11188;

    // 0x1428f606d: mov r15, rdx
    r15 = v14028;

    // 0x1428f6070: xor r15, r8
    r15 = t243;

    // 0x1428f6073: imul r15, r8
    r15 = t244;

    // 0x1428f6077: mov rcx, r15
    rcx = v14039;

    // 0x1428f607a: shr rcx, 0x3c
    rcx = t245;

    // 0x1428f607e: mov rbx, r15
    rbx = v14039;

    // 0x1428f6081: shr rbx, 0x20
    rbx = t246;

    // 0x1428f6085: shr rbx, cl
    rbx = t247;

    // 0x1428f6092: mov rax, rdx
    rax = v14028;

    // 0x1428f6095: mov r12, rdx
    r12 = v14028;

    // 0x1428f6098: xor rax, rsi
    rax = t248;

    // 0x1428f609b: imul rax, rsi
    rax = t249;

    // 0x1428f609f: mov rcx, rax
    rcx = v14081;

    // 0x1428f60a2: shr rcx, 0x3c
    rcx = t250;

    // 0x1428f60a6: mov rdx, rax
    rdx = v14081;

    // 0x1428f60a9: shr rdx, 0x20
    rdx = t251;

    // 0x1428f60ad: shr rdx, cl
    rdx = t252;

    // 0x1428f60b0: xor rbx, r15
    rbx = t253;

    // 0x1428f60b3: imul rbx, r8
    rbx = t254;

    // 0x1428f60b7: xor rdx, rax
    rdx = t255;

    // 0x1428f60ba: imul rdx, rsi
    rdx = t256;

    // 0x1428f60be: mov rax, qword ptr [rbp - 0x38]
    rax = v12180;

    // 0x1428f60c2: mov rcx, r14
    rcx = v13952;

    // 0x1428f60cf: xor rbx, rdx
    rbx = t257;

    // 0x1428f60e2: sete r8b
    r8 = t258;

    // 0x1428f60f3: mov rsi, r12
    rsi = v14072;

    // 0x1428f60f6: xor rsi, rax
    rsi = t259;

    // 0x1428f60f9: imul rsi, rax
    rsi = t260;

    // 0x1428f60fd: mov rcx, rsi
    rcx = v14202;

    // 0x1428f6100: shr rcx, 0x3c
    rcx = t261;

    // 0x1428f6104: mov rbx, rsi
    rbx = v14202;

    // 0x1428f6107: shr rbx, 0x20
    rbx = t262;

    // 0x1428f610b: shr rbx, cl
    rbx = t263;

    // 0x1428f610e: xor rbx, rsi
    rbx = t264;

    // 0x1428f6111: imul rbx, rax
    rbx = t265;

    // 0x1428f6115: xor rbx, rdx
    rbx = t266;

    // 0x1428f6128: sete r15b
    r15 = t267;

    // 0x1428f6136: mov rbx, r12
    rbx = v14072;

    // 0x1428f6139: xor rbx, rax
    rbx = t268;

    // 0x1428f613c: imul rbx, rax
    rbx = t269;

    // 0x1428f6140: mov rcx, rbx
    rcx = v14279;

    // 0x1428f6143: shr rcx, 0x3c
    rcx = t270;

    // 0x1428f6147: mov rsi, rbx
    rsi = v14279;

    // 0x1428f614a: shr rsi, 0x20
    rsi = t271;

    // 0x1428f614e: shr rsi, cl
    rsi = t272;

    // 0x1428f6151: xor rsi, rbx
    rsi = t273;

    // 0x1428f6154: imul rsi, rax
    rsi = t274;

    // 0x1428f6158: xor rsi, rdx
    rsi = t275;

    // 0x1428f616d: sete al
    rax = t276;

    // 0x1428f6170: and eax, r15d
    rax = t277;

    // 0x1428f6176: mov rbx, rax
    rbx = v14348;

    // 0x1428f6183: mov rsi, r12
    rsi = v14072;

    // 0x1428f6186: xor rsi, rax
    rsi = t278;

    // 0x1428f6189: imul rsi, rax
    rsi = t279;

    // 0x1428f618d: mov rcx, rsi
    rcx = v14368;

    // 0x1428f6190: shr rcx, 0x3c
    rcx = t280;

    // 0x1428f6194: mov r8, rsi
    r8 = v14368;

    // 0x1428f6197: shr r8, 0x20
    r8 = t281;

    // 0x1428f619b: shr r8, cl
    r8 = t282;

    // 0x1428f619e: xor r8, rsi
    r8 = t283;

    // 0x1428f61a1: imul r8, rax
    r8 = t284;

    // 0x1428f61a5: xor r8, rdx
    r8 = t285;

    // 0x1428f61af: mov rax, r8
    rax = v14408;

    // 0x1428f61b2: sub rax, r13
    rax = v14426;

    // 0x1428f61b5: sub rax, r11
    rax = v14428;

    // 0x1428f61b8: sub rax, rdi
    rax = v14436;

    // 0x1428f61bb: sub rax, r9
    rax = v14444;

    // 0x1428f61c8: add rsi, rax
    rsi = t286;

    // 0x1428f61cb: add r10, qword ptr [rbp - 0x98]
    r10 = v12055;

    // 0x1428f61d2: add r10, rdi
    r10 = v14470;

    // 0x1428f61d5: add r10, r9
    r10 = v14478;

    // 0x1428f61e5: mov rdi, rax
    rdi = v14496;

    // 0x1428f61ec: mov r12, rbx
    r12 = v14355;

    // 0x1428f61ef: mov r15, qword ptr [rbp - 0x20]
    r15 = v11383;

    // 0x1428f61fc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12148;

    // 0x1428f6203: add rdi, rsi
    rdi = v14504;

    // 0x1428f6224: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v12068;

    // 0x1428f622b: sub rdi, rdx
    rdi = v14578;

    // 0x1428f622e: mov r10, qword ptr [rbp - 0x60]
    r10 = v13329;

    // 0x1428f6232: mov rcx, r10
    rcx = v14588;

    // 0x1428f6239: add rdx, rcx
    rdx = v14592;

    // 0x1428f623c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11403;

    // 0x1428f6240: sub rsi, rdx
    rsi = v14604;

    // 0x1428f6246: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13386;

    // 0x1428f624e: add rcx, rax
    rcx = v14624;

    // 0x1428f6251: sub rdi, rcx
    rdi = v14580;

    // 0x1428f6254: mov r11, qword ptr [rbp - 0x50]
    r11 = v13490;

    // 0x1428f6258: mov rcx, r11
    rcx = v14644;

    // 0x1428f625b: sub rcx, rdx
    rcx = v14646;

    // 0x1428f625e: sub rcx, rax
    rcx = v14648;

    // 0x1428f6261: add rax, rdx
    rax = v14596;

    // 0x1428f6264: mov rbx, qword ptr [rbp - 0x70]
    rbx = v13635;

    // 0x1428f6268: mov r9, qword ptr [rbp - 0x58]
    r9 = v13773;

    // 0x1428f626c: or rbx, r9
    rbx = v14674;

    // 0x1428f626f: mov rdx, rbx
    rdx = v14676;

    // 0x1428f6272: mov r13, rbx
    r13 = v14676;

    // 0x1428f627d: sub rcx, rdx
    rcx = v14656;

    // 0x1428f6280: sub rdi, rdx
    rdi = v14636;

    // 0x1428f6283: add rax, rdx
    rax = v14698;

    // 0x1428f6286: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14136;

    // 0x1428f628a: or rdx, qword ptr [rbp - 0x28]
    rdx = v13975;

    // 0x1428f6292: mov rbx, rdx
    rbx = v14728;

    // 0x1428f6299: sub rdi, rcx
    rdi = v14710;

    // 0x1428f629c: add rax, rcx
    rax = v14735;

    // 0x1428f62a7: add rax, rdi
    rax = v14779;

    // 0x1428f62aa: mov r14, qword ptr [rbp - 0xe0]
    r14 = v12081;

    // 0x1428f62b1: sub r14, r11
    r14 = v14791;

    // 0x1428f62b4: mov rcx, rsi
    rcx = v14622;

    // 0x1428f62b7: or rcx, r10
    rcx = v14588;

    // 0x1428f62ba: or rcx, r13
    rcx = v14685;

    // 0x1428f62c1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12107;

    // 0x1428f62c8: sub rdx, r11
    rdx = v14821;

    // 0x1428f62cb: sub rdx, rcx
    rdx = v14823;

    // 0x1428f62ce: sub r14, rcx
    r14 = v14793;

    // 0x1428f62d1: add rcx, r11
    rcx = v14644;

    // 0x1428f62d8: add rcx, rdx
    rcx = v14855;

    // 0x1428f62db: sub r14, rdx
    r14 = v14839;

    // 0x1428f62e2: add r14, rcx
    r14 = v14859;

    // 0x1428f62ea: mov r13, qword ptr [rbp - 0x78]
    r13 = v11188;

    // 0x1428f62ee: mov r10, r13
    r10 = v14891;

    // 0x1428f62f1: sub r10, r11
    r10 = v14893;

    // 0x1428f62f4: mov r8, r11
    r8 = v14644;

    // 0x1428f62fc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v12681;

    // 0x1428f630a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11639;

    // 0x1428f630e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14540;

    // 0x1428f6320: mov r11, qword ptr [rbp - 0xb0]
    r11 = v12226;

    // 0x1428f633c: imul r15, r10
    r15 = v14895;

    // 0x1428f63b3: mov rbx, r13
    rbx = v14891;

    // 0x1428f63b6: and rbx, rax
    rbx = t287;

    // 0x1428f63b9: lea r13, [r15 + r8]
    r13 = v14997;

    // 0x1428f63bd: sub rbx, r13
    rbx = t288;

    // 0x1428f63ca: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11573;

    // 0x1428f63d1: mov r9, rdx
    r9 = v15236;

    // 0x1428f63d4: xor r9, rax
    r9 = v15234;

    // 0x1428f63db: mov rcx, r9
    rcx = v15247;

    // 0x1428f63e2: mov rsi, r9
    rsi = v15247;

    // 0x1428f63f0: add rbx, rcx
    rbx = v15226;

    // 0x1428f6404: mov rax, rdx
    rax = v15236;

    // 0x1428f6426: add rdi, r12
    rdi = v15316;

    // 0x1428f6429: add r12, rdx
    r12 = v15316;

    // 0x1428f6436: xor rax, r11
    rax = v15340;

    // 0x1428f643d: mov rcx, rax
    rcx = v15349;

    // 0x1428f6444: mov r9, rax
    r9 = v15349;

    // 0x1428f6465: mov r14, qword ptr [rbp - 0x28]
    r14 = v13975;

    // 0x1428f646d: sub rax, r13
    rax = t289;

    // 0x1428f6470: sub rax, rbx
    rax = v15411;

    // 0x1428f647d: add rcx, rax
    rcx = t290;

    // 0x1428f6480: lea rax, [rbx + r13]
    rax = v15224;

    // 0x1428f6484: add rbx, r15
    rbx = v14997;

    // 0x1428f6487: sub r10, rbx
    r10 = t291;

    // 0x1428f648a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v14136;

    // 0x1428f6492: add rax, rcx
    rax = v15437;

    // 0x1428f6495: sub r10, rcx
    r10 = v15447;

    // 0x1428f6498: mov r11, qword ptr [rbp - 0x48]
    r11 = v14510;

    // 0x1428f64a0: add r10, rax
    r10 = v15461;

    // 0x1428f64a3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v11639;

    // 0x1428f64ab: mov r9, qword ptr [rbp - 0x40]
    r9 = v12148;

    // 0x1428f64af: mov rax, r9
    rax = v15504;

    // 0x1428f64d4: or r9, rax
    r9 = v15551;

    // 0x1428f64d7: mov r13, qword ptr [rbp - 0x68]
    r13 = v13386;

    // 0x1428f64db: or r14, r13
    r14 = v15565;

    // 0x1428f64de: or r14, r11
    r14 = v15477;

    // 0x1428f64e1: or r14, rbx
    r14 = v15455;

    // 0x1428f64e4: mov rax, qword ptr [rbp - 0xf0]
    rax = v12094;

    // 0x1428f64eb: sub rax, r9
    rax = v15588;

    // 0x1428f64ee: or r14, qword ptr [rbp - 0x10]
    r14 = v14676;

    // 0x1428f64f2: mov r15, qword ptr [rbp - 0x60]
    r15 = v13329;

    // 0x1428f64fa: sub r12, rdi
    r12 = v15332;

    // 0x1428f6501: or r14, r15
    r14 = v15605;

    // 0x1428f6508: add rax, r9
    rax = v15558;

    // 0x1428f6512: add rdi, r8
    rdi = v15307;

    // 0x1428f6522: add rax, r12
    rax = v15663;

    // 0x1428f652c: mov rax, qword ptr [rbp - 0x90]
    rax = v12107;

    // 0x1428f6533: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12133;

    // 0x1428f653a: sub rax, rcx
    rax = v15690;

    // 0x1428f6541: add rax, rcx
    rax = v15692;

    // 0x1428f654b: mov r12, rdx
    r12 = v15491;

    // 0x1428f6558: mov r10, qword ptr [rbp - 0x50]
    r10 = v13490;

    // 0x1428f655f: add rax, rax
    rax = v15731;

    // 0x1428f656c: add rcx, r10
    rcx = v15746;

    // 0x1428f656f: mov rsi, rcx
    rsi = v15748;

    // 0x1428f6572: sub rcx, rax
    rcx = v15748;

    // 0x1428f6575: mov rbx, qword ptr [rbp - 0x108]
    rbx = v12120;

    // 0x1428f657c: mov rdx, rbx
    rdx = v15766;

    // 0x1428f657f: mov r11, qword ptr [rbp - 0x100]
    r11 = v12163;

    // 0x1428f6586: sub rdx, r11
    rdx = v15768;

    // 0x1428f6589: mov rax, r15
    rax = v15605;

    // 0x1428f6590: add r11, rax
    r11 = v15782;

    // 0x1428f65a0: mov r9, r10
    r9 = v15729;

    // 0x1428f65b2: mov r14, r10
    r14 = v15819;

    // 0x1428f65b5: mov r10, rsi
    r10 = v15796;

    // 0x1428f65db: sub rcx, r11
    rcx = v15853;

    // 0x1428f65e5: add rax, rcx
    rax = v15907;

    // 0x1428f65e8: sub rdx, rax
    rdx = v15772;

    // 0x1428f65eb: mov rsi, rbx
    rsi = v15766;

    // 0x1428f65f5: and rsi, rax
    rsi = t292;

    // 0x1428f65f8: mov rax, qword ptr [rbp - 0x20]
    rax = v11383;

    // 0x1428f6603: sub rsi, r11
    rsi = v15931;

    // 0x1428f6606: add rsi, rax
    rsi = t293;

    // 0x1428f6609: mov rax, qword ptr [rbp - 0x10]
    rax = v14676;

    // 0x1428f6611: sub rsi, rax
    rsi = v15965;

    // 0x1428f6614: sub rsi, rcx
    rsi = v15979;

    // 0x1428f6617: add rcx, r11
    rcx = v15786;

    // 0x1428f661a: sub rdx, rax
    rdx = v15919;

    // 0x1428f661d: add rcx, rax
    rcx = v15975;

    // 0x1428f6620: mov r10, qword ptr [rbp - 0x30]
    r10 = v14728;

    // 0x1428f6628: sub rdx, rsi
    rdx = v16003;

    // 0x1428f662b: add rcx, rsi
    rcx = v16021;

    // 0x1428f662e: mov r11, qword ptr [rbp - 0x48]
    r11 = v14510;

    // 0x1428f6636: add rcx, rdx
    rcx = v16043;

    // 0x1428f6641: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v13162;

    // 0x1428f6648: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v13358;

    // 0x1428f665f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13635;

    // 0x1428f6667: add rax, rcx
    rax = v16066;

    // 0x1428f666a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v13844;

    // 0x1428f6681: mov r9, qword ptr [rbp - 0x58]
    r9 = v13773;

    // 0x1428f6689: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v14408;

    // 0x1428f6690: sub rdx, rax
    rdx = t294;

    // 0x1428f6693: sub rdx, rcx
    rdx = v16130;

    // 0x1428f6696: mov rsi, rdx
    rsi = v16138;

    // 0x1428f66a3: add rdx, rsi
    rdx = t295;

    // 0x1428f66ad: add rax, rcx
    rax = v16158;

    // 0x1428f66c1: add rcx, rdx
    rcx = v16176;

    // 0x1428f66e4: add rax, rdx
    rax = v16213;

    // 0x1428f66eb: sub rdx, rax
    rdx = v16209;

    // 0x1428f66f8: add rsi, rdx
    rsi = v16235;

    // 0x1428f6709: mov rcx, r15
    rcx = v15605;

    // 0x1428f6710: sub rdx, rsi
    rdx = v16227;

    // 0x1428f6713: add rdi, rdx
    rdi = v16249;

    // 0x1428f671a: sub rdx, rdi
    rdx = v16257;

    // 0x1428f6727: add r8, rdx
    r8 = v16285;

    // 0x1428f672e: sub rdx, r8
    rdx = v16277;

    // 0x1428f673b: add r9, rdx
    r9 = v16307;

    // 0x1428f6742: add rcx, qword ptr [rbp - 0xa0]
    rcx = v11298;

    // 0x1428f6749: add rcx, rax
    rcx = v16321;

    // 0x1428f674c: add rcx, rsi
    rcx = v16329;

    // 0x1428f674f: add rcx, rdi
    rcx = v16337;

    // 0x1428f6752: add rcx, r8
    rcx = v16345;

    // 0x1428f6755: add rcx, r9
    rcx = v16353;

    // 0x1428f6770: pop rbp
    rbp = v11161;

    // 0x1403d3ecf: mov rsp, r12
    rsp = v15725;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14783;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14879;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15483;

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
    r9 = v15634;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15671;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10547;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15706;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16047;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16419;

    // 0x14014ff7b: mov rax, rcx
    rax = v16413;

    // 0x14014ff88: mov r10, rsi
    r10 = v16547;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16555;

    // 0x14014ff96: mov rcx, r10
    rcx = v16555;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16469;

    // 0x14014ffa3: xor rbx, r10
    rbx = v16577;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v16593;

    // 0x14014ffb1: or rax, r9
    rax = v16443;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v16642;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v16644;

    // 0x140150003: sub r9, rdx
    r9 = v16664;

    // 0x140150006: mov rdx, rax
    rdx = v16611;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t296;
    *(uint8_t*)0x7fff001fee4e = t297;
    *(uint8_t*)0x7fff001fee4d = t298;
    *(uint8_t*)0x7fff001fee4c = t299;
    *(uint8_t*)0x7fff001fee4b = t300;
    *(uint8_t*)0x7fff001fee4a = t301;
    *(uint8_t*)0x7fff001fee49 = t302;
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
    *(uint8_t*)0x7fff001fee77 = t303;
    *(uint8_t*)0x7fff001fee76 = t304;
    *(uint8_t*)0x7fff001fee75 = t305;
    *(uint8_t*)0x7fff001fee74 = t306;
    *(uint8_t*)0x7fff001fee73 = t307;
    *(uint8_t*)0x7fff001fee72 = t308;
    *(uint8_t*)0x7fff001fee71 = t309;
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
    *(uint8_t*)0x7fff001fee97 = t310;
    *(uint8_t*)0x7fff001fee96 = t311;
    *(uint8_t*)0x7fff001fee95 = t312;
    *(uint8_t*)0x7fff001fee94 = t313;
    *(uint8_t*)0x7fff001fee93 = t314;
    *(uint8_t*)0x7fff001fee92 = t315;
    *(uint8_t*)0x7fff001fee91 = t316;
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
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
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
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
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
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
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
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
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
    *(uint8_t*)0x7fff001fef97 = t359;
    *(uint8_t*)0x7fff001fef96 = t360;
    *(uint8_t*)0x7fff001fef95 = t361;
    *(uint8_t*)0x7fff001fef94 = t362;
    *(uint8_t*)0x7fff001fef93 = t363;
    *(uint8_t*)0x7fff001fef92 = t364;
    *(uint8_t*)0x7fff001fef91 = t365;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t366;
    *(uint8_t*)0x7fff001fef9e = t367;
    *(uint8_t*)0x7fff001fef9d = t368;
    *(uint8_t*)0x7fff001fef9c = t369;
    *(uint8_t*)0x7fff001fef9b = t370;
    *(uint8_t*)0x7fff001fef9a = t371;
    *(uint8_t*)0x7fff001fef99 = t372;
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
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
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

    // 0x1403c8650: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401aca6e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401aca7f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c4651b: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c4654f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc77d2eb31720ae16;

    // 0x141c46558: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2822;

    // 0x141c46564: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t380;
    *(uint8_t*)0x7fff001fedde = t381;
    *(uint8_t*)0x7fff001feddd = t382;
    *(uint8_t*)0x7fff001feddc = t383;
    *(uint8_t*)0x7fff001feddb = t384;
    *(uint8_t*)0x7fff001fedda = t385;
    *(uint8_t*)0x7fff001fedd9 = t386;
    *(uint64_t*)0x7fff001fedd8 = v2837;

    // 0x141c4656f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x141c465fa: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c46603: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3039;

    // 0x141c46636: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3000;

    // 0x141c46644: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c46683: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c4668a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3203;

    // 0x141c46696: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t394;
    *(uint8_t*)0x7fff001fedd6 = t395;
    *(uint8_t*)0x7fff001fedd5 = t396;
    *(uint8_t*)0x7fff001fedd4 = t397;
    *(uint8_t*)0x7fff001fedd3 = t398;
    *(uint8_t*)0x7fff001fedd2 = t399;
    *(uint8_t*)0x7fff001fedd1 = t400;
    *(uint64_t*)0x7fff001fedd0 = v3216;

    // 0x141c466a2: mov eax, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x141c466ab: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t402;
    *(uint8_t*)0x7fff001fed16 = t403;
    *(uint8_t*)0x7fff001fed15 = t404;
    *(uint8_t*)0x7fff001fed14 = t405;
    *(uint8_t*)0x7fff001fed13 = t406;
    *(uint8_t*)0x7fff001fed12 = t407;
    *(uint8_t*)0x7fff001fed11 = t408;
    *(uint64_t*)0x7fff001fed10 = v3252;

    // 0x141c466b7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3265;

    // 0x141c466c0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t409;
    *(uint8_t*)0x7fff001fed9e = t410;
    *(uint8_t*)0x7fff001fed9d = t411;
    *(uint8_t*)0x7fff001fed9c = t412;
    *(uint8_t*)0x7fff001fed9b = t413;
    *(uint8_t*)0x7fff001fed9a = t414;
    *(uint8_t*)0x7fff001fed99 = t415;
    *(uint64_t*)0x7fff001fed98 = v3278;

    // 0x141c466cf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3291;

    // 0x141c466de: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3304;

    // 0x141c466ea: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t416;
    *(uint8_t*)0x7fff001fed0e = t417;
    *(uint8_t*)0x7fff001fed0d = t418;
    *(uint8_t*)0x7fff001fed0c = t419;
    *(uint8_t*)0x7fff001fed0b = t420;
    *(uint8_t*)0x7fff001fed0a = t421;
    *(uint8_t*)0x7fff001fed09 = t422;
    *(uint64_t*)0x7fff001fed08 = v3317;

    // 0x141c466f9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t423;
    *(uint8_t*)0x7fff001fed96 = t424;
    *(uint8_t*)0x7fff001fed95 = t425;
    *(uint8_t*)0x7fff001fed94 = t426;
    *(uint8_t*)0x7fff001fed93 = t427;
    *(uint8_t*)0x7fff001fed92 = t428;
    *(uint8_t*)0x7fff001fed91 = t429;
    *(uint64_t*)0x7fff001fed90 = v3330;

    // 0x141c46710: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t430;
    *(uint8_t*)0x7fff001fecfe = t431;
    *(uint8_t*)0x7fff001fecfd = t432;
    *(uint8_t*)0x7fff001fecfc = t433;
    *(uint8_t*)0x7fff001fecfb = t434;
    *(uint8_t*)0x7fff001fecfa = t435;
    *(uint8_t*)0x7fff001fecf9 = t436;
    *(uint64_t*)0x7fff001fecf8 = v3345;

    // 0x141c46721: mov byte ptr [rcx + rsi], al
    *(uint8_t*)0x1178 = 0x1;

    // 0x141c46724: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x141c4672f: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3377;

    // 0x141c46749: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c46756: lea eax, [rdx - 0x739f]
    *(bytes<0>*)<sym> = t437;

    // 0x141c4675c: shr eax, 0x1f
    *(bytes<0>*)<sym> = t438;

    // 0x141c46768: add ecx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x141c4676a: add ecx, 0x93f25f6d
    *(bytes<0>*)<sym> = t440;

    // 0x141c46770: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t441;
    *(uint8_t*)0x7fff001fed06 = t442;
    *(uint8_t*)0x7fff001fed05 = t443;
    *(uint8_t*)0x7fff001fed04 = t444;
    *(uint8_t*)0x7fff001fed03 = t445;
    *(uint8_t*)0x7fff001fed02 = t446;
    *(uint8_t*)0x7fff001fed01 = t447;
    *(uint64_t*)0x7fff001fed00 = v3468;

    // 0x141c4677a: shr r14d, 0x1f
    *(bytes<0>*)<sym> = t448;

    // 0x141c4677e: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x141c46791: mov eax, edx
    *(bytes<0>*)<sym> = t449;

    // 0x141c46796: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t450;
    *(uint8_t*)0x7fff001fed26 = t451;
    *(uint8_t*)0x7fff001fed25 = t452;
    *(uint8_t*)0x7fff001fed24 = t453;
    *(uint8_t*)0x7fff001fed23 = t454;
    *(uint8_t*)0x7fff001fed22 = t455;
    *(uint8_t*)0x7fff001fed21 = t456;
    *(uint64_t*)0x7fff001fed20 = v3343;

    // 0x141c4689d: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x141c468ae: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t457;

    // 0x141c468b2: add r8d, 0xf9eaf2eb
    *(bytes<0>*)<sym> = t458;

    // 0x141c468b9: sub eax, r8d
    *(bytes<0>*)<sym> = t459;

    // 0x141c468bc: add eax, 0xc503e161
    *(bytes<0>*)<sym> = t460;

    // 0x141c468c1: shr eax, 0x1f
    *(bytes<0>*)<sym> = t461;

    // 0x141c468c7: shr r14d, 0x1f
    *(bytes<0>*)<sym> = t462;

    // 0x141c469b7: movzx r15d, r12b
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x141c469f0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c46a0e: movzx eax, r14b
    *(bytes<0>*)<sym> = t465;
    *(bytes<0>*)<sym> = t466;

    // 0x141c46a19: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t467;
    *(uint8_t*)0x7fff001fed2e = t468;
    *(uint8_t*)0x7fff001fed2d = t469;
    *(uint8_t*)0x7fff001fed2c = t470;
    *(uint8_t*)0x7fff001fed2b = t471;
    *(uint8_t*)0x7fff001fed2a = t472;
    *(uint8_t*)0x7fff001fed29 = t473;
    *(uint64_t*)0x7fff001fed28 = v4330;

    // 0x141c46a51: movzx eax, al
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x141c46a54: and eax, r15d
    *(bytes<0>*)<sym> = t476;

    // 0x141c46a84: or eax, r14d
    *(bytes<0>*)<sym> = t477;

    // 0x141c46bb6: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4389;

    // 0x141c46bf9: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4919;

    // 0x141c46c11: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8eac2be1dd45aa7b;

    // 0x141c46c24: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8eac2be1dd45aa7c;

    // 0x141c46c2a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4985;

    // 0x141c46c49: mov edi, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x141c46c4b: and edi, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x141c46c4e: lea eax, [r14 + r15]
    *(bytes<0>*)<sym> = t480;

    // 0x141c46c55: and r8d, r10d
    *(bytes<0>*)<sym> = t481;

    // 0x141c46c5d: add eax, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x141c46c5f: and eax, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x141c46c69: mov r13d, r12d
    *(bytes<0>*)<sym> = t484;

    // 0x141c46c6c: and r13d, r10d
    *(bytes<0>*)<sym> = t485;

    // 0x141c46c78: cmp edi, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x141c46c7e: add r15d, ebx
    *(bytes<0>*)<sym> = t487;

    // 0x141c46c81: add r12d, r15d
    *(bytes<0>*)<sym> = t488;

    // 0x141c46c87: and r8d, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x141c46c92: cmp eax, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x141c46c99: add r12d, edi
    *(bytes<0>*)<sym> = t491;

    // 0x141c46cb1: cmp r13d, r8d
    *(bytes<0>*)<sym> = t492;

    // 0x141c46cc2: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5201;

    // 0x141c46cca: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = t493;

    // 0x141c46cdb: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = t494;

    // 0x141c46d06: movzx eax, dil
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x141c46d5c: cmp eax, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c46d78: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c46dbe: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x1e;

    // 0x141c46dd2: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c46ed5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c0000056a882b45;

    // 0x141c46eed: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v5539;

    // 0x141c46efb: cmp r11d, 0x22
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c46f0f: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c47058: cmp r11d, 0x10
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c4706b: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c47198: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe2387b8688c4e7df;

    // 0x141c471ac: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v6812;

    // 0x141c472b2: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v7148;

    // 0x141c47327: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v7269;

    // 0x141c4733c: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v7299;

    // 0x141c47476: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7654;

    // 0x141c47549: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v7903;

    // 0x141c475a5: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v7999;

    // 0x141c475b3: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v8028;

    // 0x141c47667: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8237;

    // 0x141c47685: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v8277;

    // 0x141c476a5: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8316;

    // 0x141c476b3: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v8329;

    // 0x141c47702: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8424;

    // 0x141c47719: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v8448;

    // 0x141c4774c: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v8517;

    // 0x141c4785d: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v8839;

    // 0x141c478a4: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v7955;

    // 0x141c478c0: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xfd2f7c00;

    // 0x141c478e2: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0xf4567a5d;

    // 0x141c478e8: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0xba985a3;

    // 0x141c47951: mov qword ptr [rcx + r9], r14
    *(uint64_t*)0x7fff001fedb8 = v9134;

    // 0x141c47a24: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9382;

    // 0x141c47a73: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9494;

    // 0x141c47a90: mov eax, edx
    *(bytes<0>*)<sym> = t497;

    // 0x141c47a92: and eax, 0x2b00ac
    *(bytes<0>*)<sym> = t498;

    // 0x141c47a97: add eax, eax
    *(bytes<0>*)<sym> = t499;

    // 0x141c47a99: lea ecx, [rdx - 0x54ff54]
    *(bytes<0>*)<sym> = t500;

    // 0x141c47aa5: and ecx, r9d
    *(bytes<0>*)<sym> = t501;

    // 0x141c47aa8: neg eax
    *(bytes<0>*)<sym> = t502;

    // 0x141c47aaa: lea r15d, [rdx + rax]
    *(bytes<0>*)<sym> = t503;

    // 0x141c47aae: add r15d, 0xffab00ac
    *(bytes<0>*)<sym> = t504;

    // 0x141c47ab5: and r15d, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x141c47ac6: and r8d, 0xffd6da8f
    *(bytes<0>*)<sym> = t506;

    // 0x141c47acf: cmp ecx, 0xab00ac
    *(bytes<0>*)<sym> = t507;

    // 0x141c47adb: cmp r15d, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x141c47ae2: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t509;

    // 0x141c47ae5: add ecx, 0xffeb6d47
    *(bytes<0>*)<sym> = t510;

    // 0x141c47aed: and ebx, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x141c47af0: sub ecx, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x141c47af3: sub ecx, edi
    *(bytes<0>*)<sym> = t513;

    // 0x141c47af5: and r9d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x141c47aff: lea r12d, [rsi + rax]
    *(bytes<0>*)<sym> = t509;

    // 0x141c47b0e: and edx, 0x6229
    *(bytes<0>*)<sym> = t515;

    // 0x141c47b16: cmp ebx, 0xeb6d47
    *(bytes<0>*)<sym> = t516;

    // 0x141c47b21: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t517;

    // 0x141c47b2b: and eax, esi
    *(bytes<0>*)<sym> = t518;

    // 0x141c47b2d: or eax, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x141c47b2f: add r8d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x141c47b32: neg r8d
    *(bytes<0>*)<sym> = t521;

    // 0x141c47b37: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t522;

    // 0x141c47b41: and ecx, edi
    *(bytes<0>*)<sym> = t523;

    // 0x141c47b45: cmp r9d, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x141c47b4c: or esi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x141c47b4e: add esi, edx
    *(bytes<0>*)<sym> = t526;

    // 0x141c47b50: add eax, r14d
    *(bytes<0>*)<sym> = t527;

    // 0x141c47b53: sub eax, esi
    *(bytes<0>*)<sym> = t528;

    // 0x141c47b62: add eax, 0xffffb114
    *(bytes<0>*)<sym> = t529;

    // 0x141c47bc1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10023;

    // 0x141c47c24: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v10138;

    // 0x141c47c28: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t530;
    *(uint8_t*)0x7fff001fee4e = t531;
    *(uint8_t*)0x7fff001fee4d = t532;
    *(uint8_t*)0x7fff001fee4c = t533;
    *(uint8_t*)0x7fff001fee4b = t534;
    *(uint8_t*)0x7fff001fee4a = t535;
    *(uint8_t*)0x7fff001fee49 = t536;
    *(uint64_t*)0x7fff001fee48 = v10045;

    // 0x141c47c2d: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t537;
    *(uint8_t*)0x7fff001fee76 = t538;
    *(uint8_t*)0x7fff001fee75 = t539;
    *(uint8_t*)0x7fff001fee74 = t540;
    *(uint8_t*)0x7fff001fee73 = t541;
    *(uint8_t*)0x7fff001fee72 = t542;
    *(uint8_t*)0x7fff001fee71 = t543;
    *(uint64_t*)0x7fff001fee70 = v10115;

    // 0x141c47c49: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t544;
    *(uint8_t*)0x7fff001fee96 = t545;
    *(uint8_t*)0x7fff001fee95 = t546;
    *(uint8_t*)0x7fff001fee94 = t547;
    *(uint8_t*)0x7fff001fee93 = t548;
    *(uint8_t*)0x7fff001fee92 = t549;
    *(uint8_t*)0x7fff001fee91 = t550;
    *(uint64_t*)0x7fff001fee90 = v10202;

    // 0x141c47c91: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t551;
    *(uint8_t*)0x7fff001fef2e = t552;
    *(uint8_t*)0x7fff001fef2d = t553;
    *(uint8_t*)0x7fff001fef2c = t554;
    *(uint8_t*)0x7fff001fef2b = t555;
    *(uint8_t*)0x7fff001fef2a = t556;
    *(uint8_t*)0x7fff001fef29 = t557;
    *(uint64_t*)0x7fff001fef28 = v10298;

    // 0x141c47d3f: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v10478;

    // 0x141c47d77: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t558;
    *(uint8_t*)0x7fff001fef66 = t559;
    *(uint8_t*)0x7fff001fef65 = t560;
    *(uint8_t*)0x7fff001fef64 = t561;
    *(uint8_t*)0x7fff001fef63 = t562;
    *(uint8_t*)0x7fff001fef62 = t563;
    *(uint8_t*)0x7fff001fef61 = t564;
    *(uint64_t*)0x7fff001fef60 = v10547;

    // 0x141c47dbc: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t565;
    *(uint8_t*)0x7fff001fef96 = t566;
    *(uint8_t*)0x7fff001fef95 = t567;
    *(uint8_t*)0x7fff001fef94 = t568;
    *(uint8_t*)0x7fff001fef93 = t569;
    *(uint8_t*)0x7fff001fef92 = t570;
    *(uint8_t*)0x7fff001fef91 = t571;
    *(uint64_t*)0x7fff001fef90 = v10647;

    // 0x141c47e5d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t572;
    *(uint8_t*)0x7fff001fefb6 = t573;
    *(uint8_t*)0x7fff001fefb5 = t574;
    *(uint8_t*)0x7fff001fefb4 = t575;
    *(uint8_t*)0x7fff001fefb3 = t576;
    *(uint8_t*)0x7fff001fefb2 = t577;
    *(uint8_t*)0x7fff001fefb1 = t578;
    *(uint64_t*)0x7fff001fefb0 = v10821;

    // 0x141c47eef: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v10966;

    // 0x1428f56e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t579;
    *(uint8_t*)0x7fff001fee36 = t580;
    *(uint8_t*)0x7fff001fee35 = t581;
    *(uint8_t*)0x7fff001fee34 = t582;
    *(uint8_t*)0x7fff001fee33 = t583;
    *(uint8_t*)0x7fff001fee32 = t584;
    *(uint8_t*)0x7fff001fee31 = t585;
    *(uint64_t*)0x7fff001fee30 = v11161;

    // 0x1428f56f2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t586;
    *(uint8_t*)0x7fff001fedbe = t587;
    *(uint8_t*)0x7fff001fedbd = t588;
    *(uint8_t*)0x7fff001fedbc = t589;
    *(uint8_t*)0x7fff001fedbb = t590;
    *(uint8_t*)0x7fff001fedba = t591;
    *(uint8_t*)0x7fff001fedb9 = t592;
    *(uint64_t*)0x7fff001fedb8 = v11188;

    // 0x1428f571f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x1428f5722: adc eax, 0
    *(bytes<0>*)<sym> = t594;

    // 0x1428f5736: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe2e59b93a5a6bef5;

    // 0x1428f5739: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1428f574a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe2e59b93a5a6bef6;

    // 0x1428f5793: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v11298;

    // 0x1428f57c5: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v11403;

    // 0x1428f57e0: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x6d;
    *(uint8_t*)0x7fff001fee16 = 0xc3;
    *(uint8_t*)0x7fff001fee15 = 0x3a;
    *(uint8_t*)0x7fff001fee14 = 0xf4;
    *(uint8_t*)0x7fff001fee13 = 0x2;
    *(uint8_t*)0x7fff001fee12 = 0x9c;
    *(uint8_t*)0x7fff001fee11 = 0x1f;
    *(uint64_t*)0x7fff001fee10 = v11383;

    // 0x1428f57fa: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v11296;

    // 0x1428f5819: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x992a8c67bf60ce2a;

    // 0x1428f5820: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v11536;

    // 0x1428f584d: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1428f5870: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f5895: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f5918: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11573;

    // 0x1428f594e: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v11830;

    // 0x1428f59a6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f59a9: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v11639;

    // 0x1428f59b0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xf9;
    *(uint8_t*)0x7fff001fed9e = 0xf4;
    *(uint8_t*)0x7fff001fed9d = 0x9f;
    *(uint8_t*)0x7fff001fed9c = 0xfe;
    *(uint8_t*)0x7fff001fed9b = 0x96;
    *(uint8_t*)0x7fff001fed9a = 0x70;
    *(uint8_t*)0x7fff001fed99 = 0x39;
    *(uint64_t*)0x7fff001fed98 = v12055;

    // 0x1428f59bb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t595;
    *(uint8_t*)0x7fff001fed66 = t596;
    *(uint8_t*)0x7fff001fed65 = t597;
    *(uint8_t*)0x7fff001fed64 = t598;
    *(uint8_t*)0x7fff001fed63 = t599;
    *(uint8_t*)0x7fff001fed62 = t600;
    *(uint8_t*)0x7fff001fed61 = t601;
    *(uint64_t*)0x7fff001fed60 = v12068;

    // 0x1428f59c6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t602;
    *(uint8_t*)0x7fff001fed56 = t603;
    *(uint8_t*)0x7fff001fed55 = t604;
    *(uint8_t*)0x7fff001fed54 = t605;
    *(uint8_t*)0x7fff001fed53 = t606;
    *(uint8_t*)0x7fff001fed52 = t607;
    *(uint8_t*)0x7fff001fed51 = t608;
    *(uint64_t*)0x7fff001fed50 = v12081;

    // 0x1428f59d4: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t609;
    *(uint8_t*)0x7fff001fed46 = t610;
    *(uint8_t*)0x7fff001fed45 = t611;
    *(uint8_t*)0x7fff001fed44 = t612;
    *(uint8_t*)0x7fff001fed43 = t613;
    *(uint8_t*)0x7fff001fed42 = t614;
    *(uint8_t*)0x7fff001fed41 = t615;
    *(uint64_t*)0x7fff001fed40 = v12094;

    // 0x1428f59e2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t616;
    *(uint8_t*)0x7fff001feda6 = t617;
    *(uint8_t*)0x7fff001feda5 = t618;
    *(uint8_t*)0x7fff001feda4 = t619;
    *(uint8_t*)0x7fff001feda3 = t620;
    *(uint8_t*)0x7fff001feda2 = t621;
    *(uint8_t*)0x7fff001feda1 = t622;
    *(uint64_t*)0x7fff001feda0 = v12107;

    // 0x1428f59f0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t623;
    *(uint8_t*)0x7fff001fed2e = t624;
    *(uint8_t*)0x7fff001fed2d = t625;
    *(uint8_t*)0x7fff001fed2c = t626;
    *(uint8_t*)0x7fff001fed2b = t627;
    *(uint8_t*)0x7fff001fed2a = t628;
    *(uint8_t*)0x7fff001fed29 = t629;
    *(uint64_t*)0x7fff001fed28 = v12120;

    // 0x1428f59fb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12133;

    // 0x1428f5a10: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12148;

    // 0x1428f5a22: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12163;

    // 0x1428f5a33: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12180;

    // 0x1428f5b9a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xaf;
    *(uint8_t*)0x7fff001fed6e = 0xfb;
    *(uint8_t*)0x7fff001fed6d = 0x59;
    *(uint8_t*)0x7fff001fed6c = 0xd7;
    *(uint8_t*)0x7fff001fed6b = 0xbb;
    *(uint8_t*)0x7fff001fed6a = 0xde;
    *(uint8_t*)0x7fff001fed69 = 0xaf;
    *(uint64_t*)0x7fff001fed68 = v12581;

    // 0x1428f5bb5: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12226;

    // 0x1428f5bee: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x8;
    *(uint8_t*)0x7fff001fed7e = 0x34;
    *(uint8_t*)0x7fff001fed7d = 0x1d;
    *(uint8_t*)0x7fff001fed7c = 0x49;
    *(uint8_t*)0x7fff001fed7b = 0xf9;
    *(uint8_t*)0x7fff001fed7a = 0xf3;
    *(uint8_t*)0x7fff001fed79 = 0x1e;
    *(uint64_t*)0x7fff001fed78 = v12681;

    // 0x1428f5d92: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x25;
    *(uint8_t*)0x7fff001fed4e = 0x91;
    *(uint8_t*)0x7fff001fed4d = 0x91;
    *(uint8_t*)0x7fff001fed4c = 0xbf;
    *(uint8_t*)0x7fff001fed4b = 0xdc;
    *(uint8_t*)0x7fff001fed4a = 0x9f;
    *(uint8_t*)0x7fff001fed49 = 0x27;
    *(uint64_t*)0x7fff001fed48 = v13162;

    // 0x1428f5de9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe45fb7540241cef4;

    // 0x1428f5e28: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13329;

    // 0x1428f5e39: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xcd;
    *(uint8_t*)0x7fff001fed5e = 0x12;
    *(uint8_t*)0x7fff001fed5d = 0x67;
    *(uint8_t*)0x7fff001fed5c = 0x1c;
    *(uint8_t*)0x7fff001fed5b = 0xfa;
    *(uint8_t*)0x7fff001fed5a = 0xc;
    *(uint8_t*)0x7fff001fed59 = 0x7b;
    *(uint64_t*)0x7fff001fed58 = v13358;

    // 0x1428f5e4f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13386;

    // 0x1428f5f27: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13635;

    // 0x1428f5f3f: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13490;

    // 0x1428f5f68: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12914;

    // 0x1428f5f86: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb54f11080633dcc1;

    // 0x1428f5f9b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13773;

    // 0x1428f5fce: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x3c;
    *(uint8_t*)0x7fff001fed76 = 0xcc;
    *(uint8_t*)0x7fff001fed75 = 0x1a;
    *(uint8_t*)0x7fff001fed74 = 0xc0;
    *(uint8_t*)0x7fff001fed73 = 0x83;
    *(uint8_t*)0x7fff001fed72 = 0x35;
    *(uint8_t*)0x7fff001fed71 = 0xf7;
    *(uint64_t*)0x7fff001fed70 = v13844;

    // 0x1428f6041: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13975;

    // 0x1428f60c7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14136;

    // 0x1428f60df: cmp rbx, rax
    *(bytes<0>*)<sym> = t630;

    // 0x1428f6125: cmp rbx, rax
    *(bytes<0>*)<sym> = t631;

    // 0x1428f6165: cmp rsi, rax
    *(bytes<0>*)<sym> = t632;

    // 0x1428f6170: and eax, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x1428f61a8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t634;
    *(uint8_t*)0x7fff001fed8e = t635;
    *(uint8_t*)0x7fff001fed8d = t636;
    *(uint8_t*)0x7fff001fed8c = t637;
    *(uint8_t*)0x7fff001fed8b = t638;
    *(uint8_t*)0x7fff001fed8a = t639;
    *(uint8_t*)0x7fff001fed89 = t640;
    *(uint64_t*)0x7fff001fed88 = v14408;

    // 0x1428f6206: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xcd;
    *(uint8_t*)0x7fff001fee1e = 0xd3;
    *(uint8_t*)0x7fff001fee1d = 0x70;
    *(uint8_t*)0x7fff001fee1c = 0xe7;
    *(uint8_t*)0x7fff001fee1b = 0x65;
    *(uint8_t*)0x7fff001fee1a = 0xde;
    *(uint8_t*)0x7fff001fee19 = 0x71;
    *(uint64_t*)0x7fff001fee18 = v14540;

    // 0x1428f6275: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14676;

    // 0x1428f6295: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14728;

    // 0x1428f629f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14510;

    // 0x1428f6312: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = 0xcd;
    *(uint8_t*)0x7fff001fee46 = 0xd3;
    *(uint8_t*)0x7fff001fee45 = 0x70;
    *(uint8_t*)0x7fff001fee44 = 0xe7;
    *(uint8_t*)0x7fff001fee43 = 0x65;
    *(uint8_t*)0x7fff001fee42 = 0xde;
    *(uint8_t*)0x7fff001fee41 = 0x71;
    *(uint64_t*)0x7fff001fee40 = v14925;

    // 0x1428f6315: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v14783;

    // 0x1428f6349: cmp al, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1428f6352: cmp dl, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1428f6358: mov qword ptr [rdi + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v14879;

    // 0x1428f637d: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f638a: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f6398: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f64a7: mov qword ptr [rdx + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t641;
    *(uint8_t*)0x7fff001fee96 = t642;
    *(uint8_t*)0x7fff001fee95 = t643;
    *(uint8_t*)0x7fff001fee94 = t644;
    *(uint8_t*)0x7fff001fee93 = t645;
    *(uint8_t*)0x7fff001fee92 = t646;
    *(uint8_t*)0x7fff001fee91 = t647;
    *(uint64_t*)0x7fff001fee90 = v15483;

    // 0x1428f650b: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v15634;

    // 0x1428f6525: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v15671;

    // 0x1428f6544: mov qword ptr [rdx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v15706;

    // 0x1428f65bc: cmp r10d, 0x6cb7acc5
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f65ca: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f6639: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16047;

    // 0x1428f66c4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v16188;

    // 0x1403d3ed2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x1403d3ed7;

    // 0x1403d3edf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x1403d3ee3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t648;
    *(uint8_t*)0x7fff001feff6 = t649;
    *(uint8_t*)0x7fff001feff5 = t650;
    *(uint8_t*)0x7fff001feff4 = t651;
    *(uint8_t*)0x7fff001feff3 = t652;
    *(uint8_t*)0x7fff001feff2 = t653;
    *(uint8_t*)0x7fff001feff1 = t654;
    *(uint64_t*)0x7fff001feff0 = v16425;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t655;
    *(uint8_t*)0x7fff001fefee = t656;
    *(uint8_t*)0x7fff001fefed = t657;
    *(uint8_t*)0x7fff001fefec = t658;
    *(uint8_t*)0x7fff001fefeb = t659;
    *(uint8_t*)0x7fff001fefea = t660;
    *(uint8_t*)0x7fff001fefe9 = t661;
    *(uint64_t*)0x7fff001fefe8 = v16433;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t662;
    *(uint8_t*)0x7fff001fefe6 = t663;
    *(uint8_t*)0x7fff001fefe5 = t664;
    *(uint8_t*)0x7fff001fefe4 = t665;
    *(uint8_t*)0x7fff001fefe3 = t666;
    *(uint8_t*)0x7fff001fefe2 = t667;
    *(uint8_t*)0x7fff001fefe1 = t668;
    *(uint64_t*)0x7fff001fefe0 = v16465;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v16463;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24fc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
