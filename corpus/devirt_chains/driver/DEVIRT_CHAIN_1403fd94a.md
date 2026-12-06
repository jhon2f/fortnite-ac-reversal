# Devirtualized pseudocode — chain driver_1403fd94a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fd94a` |
| seed | `0x9312fc68c957cd37` |
| insns_emulated | `4000` |
| expected_insns | `1789` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x273a66e62b2fb344` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1666 |
| raw mem_writes | 5711 |
| stmts after lifting | 3158 |
| constant-only writes before fold | 1742 |
| constant-only writes after fold  | 1742 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 1123 |
| CSE duplicate RHS avoided | 84 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.10 |

## Final register state (meta.final_regs)

```
   rax = 0x273a66e62b2fa27a
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x273a66e62b2fb346
```

## CSE common sub-expressions

```
    t1 = (v3515 ^ v3513)
    t2 = (v3517 * v3513)
    t3 = (v3528 >> 0x3c)
    t4 = (v3537 >> 0x20)
    t5 = (v3539 >> (zext<64>(extract<7:0>(v3530)) & 0x3f))
    t6 = (v3546 ^ v3524)
    t7 = (v3571 * v3513)
    t8 = (v3588 ^ v3584)
    t9 = (v3590 * v3584)
   t10 = (v3601 >> 0x3c)
   t11 = (v3610 >> 0x20)
   t12 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t13 = (v3619 ^ v3597)
   t14 = (v3626 * v3584)
   t15 = (v3633 ^ v3582)
   t16 = (v3646 ^ v3637)
   t17 = (v3657 ^ v3655)
   t18 = (v3672 * v3655)
   t19 = (v3683 >> 0x3c)
   t20 = (v3692 >> 0x20)
   t21 = (v3694 >> (zext<64>(extract<7:0>(v3685)) & 0x3f))
   t22 = (v3701 ^ v3679)
   t23 = (v3708 * v3655)
   t24 = (v3715 ^ v3644)
   t25 = (v3737 ^ v3719)
   t26 = (v3739 | v3648)
   t27 = concat(0x0, ((v3758 == 1) ? 0x1 : 0x0))
   t28 = (v3764 ^ v3762)
   t29 = (v3766 * v3762)
   t30 = (v3777 >> 0x3c)
   t31 = (v3786 >> 0x20)
   t32 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
   t33 = (v3795 ^ v3773)
   t34 = (v3802 * v3762)
   t35 = (v3809 ^ v3644)
   t36 = concat(0x0, ((v3828 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3834)
   t38 = (v3853 * v3835)
   t39 = (v3855 + v2390)
   t40 = (v4125 * v3969)
   t41 = zext<?>(v4131)
   t42 = (v4136 ^ v4134)
   t43 = (v4140 * v4134)
   t44 = (v4151 >> 0x3c)
   t45 = (v4160 >> 0x20)
   t46 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t47 = (v4169 ^ v4147)
   t48 = (v4185 ^ v4183)
   t49 = (v4187 * v4183)
   t50 = (v4198 >> 0x3c)
   t51 = (v4207 >> 0x20)
   t52 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t53 = (v4176 * v4134)
   t54 = (v4216 ^ v4194)
   t55 = (v4227 * v4183)
   t56 = (v4223 ^ v4234)
   t57 = (v4247 ^ v4245)
   t58 = (v4260 * v4245)
   t59 = (v4271 >> 0x3c)
   t60 = (v4280 >> 0x20)
   t61 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
   t62 = (v4296 ^ v4238)
   t63 = (v4289 ^ v4267)
   t64 = (v4305 * v4245)
   t65 = (v4312 ^ v4234)
   t66 = (v4323 ^ v4316)
   t67 = (v4325 | v4298)
   t68 = (v4341 ^ v4339)
   t69 = (v4343 * v4339)
   t70 = (v4354 >> 0x3c)
   t71 = (v4363 >> 0x20)
   t72 = (v4365 >> (zext<64>(extract<7:0>(v4356)) & 0x3f))
   t73 = (v4372 ^ v4350)
   t74 = (v4379 * v4339)
   t75 = (v4386 ^ v4234)
   t76 = (v4397 ^ v4390)
   t77 = (v4399 | v4332)
   t78 = concat(extract<63:8>(v4138), ((v4419 == 0) ? 0x1 : 0x0))
   t79 = zext<?>(v4425)
   t80 = zext<?>(v4428)
   t81 = zext<?>(v4436)
   t82 = zext<?>(v4439)
   t83 = concat(0x0, ((v4454 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4458)
   t85 = zext<?>(v4472)
   t86 = zext<?>(v4480)
   t87 = concat(0x0, ((v4501 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4505)
   t89 = zext<?>(v4515)
   t90 = zext<?>(v4526)
   t91 = concat(0x0, ((v4543 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4551)
   t93 = zext<?>(v4559)
   t94 = zext<?>(v4568)
   t95 = zext<?>(v4576)
   t96 = zext<?>(v4584)
   t97 = zext<?>(v4592)
   t98 = zext<?>(v4595)
   t99 = concat(extract<63:8>(v4603), (extract<7:0>(v4595) ^ extract<7:0>(v4584)))
  t100 = concat(extract<63:8>(v4603), ((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)))
  t101 = concat(extract<63:8>(v4603), (((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)) ^ extract<7:0>(v4584)))
  t102 = concat(extract<63:8>(v4603), ((((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)) ^ extract<7:0>(v4584)) ^ 0x1))
  t103 = concat(extract<63:8>(v4603), (((((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)) ^ extract<7:0>(v4584)) ^ 0x1) & ((v4419 == 0) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v4640), (extract<7:0>(v4595) ^ (((((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)) ^ extract<7:0>(v4584)) ^ 0x1) & ((v4419 == 0) ? 0x1 : 0x0))))
  t105 = concat(extract<63:8>(v4640), ((extract<7:0>(v4595) ^ (((((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)) ^ extract<7:0>(v4584)) ^ 0x1) & ((v4419 == 0) ? 0x1 : 0x0))) & extract<7:0>(v4595)))
  t106 = concat(extract<63:8>(v4640), (((extract<7:0>(v4595) ^ (((((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)) ^ extract<7:0>(v4584)) ^ 0x1) & ((v4419 == 0) ? 0x1 : 0x0))) & extract<7:0>(v4595)) ^ (((((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)) ^ extract<7:0>(v4584)) ^ 0x1) & ((v4419 == 0) ? 0x1 : 0x0))))
  t107 = zext<?>(v4682)
  t108 = (v4117 * v4683)
  t109 = (v4666 + v4696)
  t110 = (v6502 * v6527)
  t111 = (v6547 + v6529)
  t112 = (v6573 & v6575)
  t113 = zext<?>(v6601)
  t114 = (v6602 << 0x2a)
  t115 = (v6610 | v6577)
  t116 = (v6624 - v6617)
  t117 = (v6617 - v6634)
  t118 = (v6626 * v6527)
  t119 = (v6644 + v6636)
  t120 = zext<?>(v6682)
  t121 = zext<?>(v6690)
  t122 = concat(extract<63:8>(v6691), (extract<7:0>((0xffffffffffffffff + v6683)) & 0x1f))
  t123 = concat(0x0, ((v6706 == 0) ? 0x1 : 0x0))
  t124 = concat(extract<63:8>(v6683), (extract<7:0>(v6682) & 0x18))
  t125 = concat(0x0, (((v6706 == 0) ? 0x1 : 0x0) - zext<?>(v6719)))
  t126 = concat(0x0, ((((v6706 == 0) ? 0x1 : 0x0) - zext<?>(v6719)) << 0x5))
  t127 = concat(0x0, (((((v6706 == 0) ? 0x1 : 0x0) - zext<?>(v6719)) << 0x5) | (extract<7:0>(v6682) & 0x18)))
  t128 = zext<?>(v6747)
  t129 = concat(extract<63:8>(v6755), (extract<7:0>(v6747) & 0x2a))
  t130 = zext<?>(v6764)
  t131 = zext<?>(v6769)
  t132 = concat(extract<63:8>(v6765), (extract<7:0>((v6748 + v6665)) - extract<7:0>((v6757 + v6757))))
  t133 = concat(extract<63:8>(v6767), (extract<7:0>((v6748 + v6665)) & 0x1f))
  t134 = concat(extract<63:8>(v6748), (extract<7:0>(v6747) >> 0x5))
  t135 = concat(extract<63:8>(v6755), ((extract<7:0>(v6747) & 0x2a) >> 0x4))
  t136 = concat(extract<63:8>(v6748), (((extract<7:0>(v6747) >> 0x5) + 0x1) + zext<?>(v6812)))
  t137 = concat(extract<63:8>(v6765), ((extract<7:0>((v6748 + v6665)) - extract<7:0>((v6757 + v6757))) & 0x1f))
  t138 = concat(extract<63:8>(v6748), ((((extract<7:0>(v6747) >> 0x5) + 0x1) + zext<?>(v6812)) - (((extract<7:0>(v6747) & 0x2a) >> 0x4) + zext<?>(v6835))))
  t139 = concat(extract<63:8>(v6748), (((((extract<7:0>(v6747) >> 0x5) + 0x1) + zext<?>(v6812)) - (((extract<7:0>(v6747) & 0x2a) >> 0x4) + zext<?>(v6835))) << 0x5))
  t140 = concat(extract<63:8>(v6748), ((((((extract<7:0>(v6747) >> 0x5) + 0x1) + zext<?>(v6812)) - (((extract<7:0>(v6747) & 0x2a) >> 0x4) + zext<?>(v6835))) << 0x5) | ((extract<7:0>((v6748 + v6665)) - extract<7:0>((v6757 + v6757))) & 0x1f)))
  t141 = zext<?>(v6867)
  t142 = zext<?>(v6872)
  t143 = zext<?>(v6875)
  t144 = zext<?>(v6883)
  t145 = zext<?>(v6894)
  t146 = zext<?>(v6907)
  t147 = zext<?>(v6915)
  t148 = zext<?>(v6923)
  t149 = zext<?>(v6933)
  t150 = zext<?>(v6943)
  t151 = concat(extract<63:16>(v6934), (extract<15:0>(v6933) + zext<?>(v6953)))
  t152 = zext<?>(v6967)
  t153 = zext<?>(v6970)
  t154 = concat(extract<63:16>(v6934), ((extract<15:0>(v6933) + zext<?>(v6953)) - zext<?>(v6980)))
  t155 = zext<?>(v6994)
  t156 = zext<?>(v6997)
  t157 = zext<?>(v7005)
  t158 = zext<?>(v7013)
  t159 = zext<?>(v7021)
  t160 = concat(extract<63:16>(v7022), (extract<15:0>(v7021) + zext<?>(v7031)))
  t161 = concat(extract<63:16>(v7022), ((extract<15:0>(v7021) + zext<?>(v7031)) - zext<?>(v7047)))
  t162 = zext<?>(v7061)
  t163 = zext<?>(v7071)
  t164 = zext<?>(v7079)
  t165 = (v7119 * v7145)
  t166 = (v7137 + v7147)
  t167 = zext<?>(v7171)
  t168 = zext<?>(v7179)
  t169 = zext<?>(v7182)
  t170 = zext<?>(v7205)
  t171 = zext<?>(v7222)
  t172 = concat(extract<63:16>(v7206), (extract<15:0>(v7205) + zext<?>(v7232)))
  t173 = zext<?>(v7246)
  t174 = zext<?>(v7249)
  t175 = zext<?>(v7257)
  t176 = zext<?>(v7265)
  t177 = zext<?>(v7275)
  t178 = concat(extract<63:16>(v7298), (extract<15:0>(v7275) + zext<?>(v7292)))
  t179 = zext<?>(v7308)
  t180 = zext<?>(v7316)
  t181 = zext<?>(v7324)
  t182 = concat(0xfffbff77df7ff0, (0x1 | v4681))
  t183 = zext<?>(v7663)
  t184 = (v7664 * v7364)
  t185 = (v7666 + v4056)
  t186 = (v7783 * v7776)
  t187 = (v7766 * v7776)
  t188 = (v7797 ^ v7795)
  t189 = (v7799 * v7795)
  t190 = (v7810 >> 0x3c)
  t191 = (v7819 >> 0x20)
  t192 = (v7821 >> (zext<64>(extract<7:0>(v7812)) & 0x3f))
  t193 = (v7785 + v7725)
  t194 = (v7793 + v7725)
  t195 = (v7828 ^ v7806)
  t196 = (v7864 * v7795)
  t197 = (v7875 ^ v3644)
  t198 = (v7953 + v7917)
  t199 = (v7955 * v3835)
  t200 = (v7978 - v7963)
  t201 = (v8013 - v8005)
  t202 = (v8036 + v8028)
  t203 = concat(0x0, 0x0, 0x0, 0x0, v7344, v7345, v7346, v7347)
  t204 = (v8050 ^ v8048)
  t205 = (v8054 * v8048)
  t206 = (v8065 >> 0x3c)
  t207 = (v8074 >> 0x20)
  t208 = (v8076 >> (zext<64>(extract<7:0>(v8067)) & 0x3f))
  t209 = (v8083 ^ v8061)
  t210 = (v8099 ^ v8097)
  t211 = (v8101 * v8097)
  t212 = (v8112 >> 0x3c)
  t213 = (v8121 >> 0x20)
  t214 = (v8123 >> (zext<64>(extract<7:0>(v8114)) & 0x3f))
  t215 = (v8090 * v8048)
  t216 = (v8130 ^ v8108)
  t217 = (v8141 * v8097)
  t218 = (v8137 ^ v8148)
  t219 = concat(0x0, ((v8221 == 1) ? 0x1 : 0x0))
  t220 = (v8227 ^ v8225)
  t221 = (v8229 * v8225)
  t222 = (v8240 >> 0x3c)
  t223 = (v8249 >> 0x20)
  t224 = (v8251 >> (zext<64>(extract<7:0>(v8242)) & 0x3f))
  t225 = (v8258 ^ v8236)
  t226 = (v8265 * v8225)
  t227 = (v8272 ^ v8148)
  t228 = concat(0x0, ((v8298 == 1) ? 0x1 : 0x0))
  t229 = (v8304 ^ v8302)
  t230 = (v8317 * v8302)
  t231 = (v8328 >> 0x3c)
  t232 = (v8337 >> 0x20)
  t233 = (v8339 >> (zext<64>(extract<7:0>(v8330)) & 0x3f))
  t234 = (v8346 ^ v8324)
  t235 = (v8353 * v8302)
  t236 = (v8360 ^ v8148)
  t237 = concat(0x0, ((v8386 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v8390)
  t239 = (v8402 ^ v8400)
  t240 = (v8404 * v8400)
  t241 = (v8415 >> 0x3c)
  t242 = (v8424 >> 0x20)
  t243 = (v8426 >> (zext<64>(extract<7:0>(v8417)) & 0x3f))
  t244 = (v8433 ^ v8411)
  t245 = (v8467 * v8400)
  t246 = (v8474 ^ v8148)
  t247 = (v8015 - v8519)
  t248 = (v8590 + v8527)
  t249 = (v8592 + v8506)
  t250 = (v8980 - v8978)
  t251 = (v8990 + v8982)
  t252 = concat(extract<63:8>(v9062), 0x0)
  t253 = (v9147 - v9139)
  t254 = (v9447 - v8519)
  t255 = (v9481 + v9473)
  t256 = (v9139 + v3878)
  t257 = (v9543 - v9541)
  t258 = -(v9623)
  t259 = (v9647 - v9643)
  t260 = (v9672 * v9645)
  t261 = (v9755 * v3835)
  t262 = (v9761 * v9757)
  t263 = (v9767 * v9757)
  t264 = (v9763 + v9753)
  t265 = (v9769 - v9753)
  t266 = (v9793 + v9781)
  t267 = (v9817 + v9781)
  t268 = (v9840 + v9832)
  t269 = (v9850 * v9180)
  t270 = (v9852 + v9781)
  t271 = (v10959 & 0xffffffffffffff00)
  t272 = (v10968 | v10961)
  t273 = (v10977 * v7325)
  t274 = (v10983 * v3835)
  t275 = (v10989 * v10985)
  t276 = (v10995 * v10985)
  t277 = (v10991 + v10970)
  t278 = (v10997 - v10970)
  t279 = (v10979 + v11009)
  t280 = zext<?>(v11054)
  t281 = zext<?>(v11057)
  t282 = zext<?>(v11079)
  t283 = concat(0x0, (((~(v11116) & ~(v11120)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v11126)
  t285 = zext<?>(v11135)
  t286 = zext<?>(v11144)
  t287 = zext<?>(v11152)
  t288 = zext<?>(v11160)
  t289 = zext<?>(v11175)
  t290 = (0x43c95 + (v11199 + v11201))
  t291 = concat(0x0, (((~(v11193) & ~(v11197)) == 1) ? 0x1 : 0x0))
  t292 = concat(0x0, ((v11317 == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v11321)
  t294 = zext<?>(v11329)
  t295 = zext<?>(v11337)
  t296 = zext<?>(v11348)
  t297 = zext<?>(v11356)
  t298 = zext<?>(v11364)
  t299 = (v11372 * v11365)
  t300 = (v11378 * v11365)
  t301 = (v11384 * v11386)
  t302 = (v11392 * v11386)
  t303 = (v11398 * v11386)
  t304 = (v11374 + v11037)
  t305 = (v11380 + v11037)
  t306 = (v11388 + v11037)
  t307 = (v11394 + v11037)
  t308 = (v11400 + v11037)
  t309 = (v11599 - v11601)
  t310 = (v11625 * v3835)
  t311 = (v11199 + v11627)
  t312 = (v11617 + v11643)
  t313 = (v11647 - v11645)
  t314 = (v11657 + v11665)
  t315 = (v11679 - v11617)
  t316 = (v11697 + v11689)
  t317 = (v11699 + v8502)
  t318 = (v11719 - v11617)
  t319 = (v11745 + v11737)
  t320 = (v11755 - v11617)
  t321 = (v11827 + v11819)
  t322 = (v11861 + v11853)
  t323 = (v11975 + v11983)
  t324 = (v11999 + v11991)
  t325 = (v11665 + v12013)
  t326 = (v12033 + v11983)
  t327 = (v12101 + v12093)
  t328 = (v12103 + v11203)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2050)
  t337 = extract<55:48>(v2050)
  t338 = extract<47:40>(v2050)
  t339 = extract<39:32>(v2050)
  t340 = extract<31:24>(v2050)
  t341 = extract<23:16>(v2050)
  t342 = extract<15:8>(v2050)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2058)
  t351 = extract<55:48>(v2058)
  t352 = extract<47:40>(v2058)
  t353 = extract<39:32>(v2058)
  t354 = extract<31:24>(v2058)
  t355 = extract<23:16>(v2058)
  t356 = extract<15:8>(v2058)
  t357 = extract<63:56>(v2056)
  t358 = extract<55:48>(v2056)
  t359 = extract<47:40>(v2056)
  t360 = extract<39:32>(v2056)
  t361 = extract<31:24>(v2056)
  t362 = extract<23:16>(v2056)
  t363 = extract<15:8>(v2056)
  t364 = extract<63:56>(v2051)
  t365 = extract<55:48>(v2051)
  t366 = extract<47:40>(v2051)
  t367 = extract<39:32>(v2051)
  t368 = extract<31:24>(v2051)
  t369 = extract<23:16>(v2051)
  t370 = extract<15:8>(v2051)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2055)
  t379 = extract<55:48>(v2055)
  t380 = extract<47:40>(v2055)
  t381 = extract<39:32>(v2055)
  t382 = extract<31:24>(v2055)
  t383 = extract<23:16>(v2055)
  t384 = extract<15:8>(v2055)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v2403)
  t393 = extract<55:48>(v2403)
  t394 = extract<47:40>(v2403)
  t395 = extract<39:32>(v2403)
  t396 = extract<31:24>(v2403)
  t397 = extract<23:16>(v2403)
  t398 = extract<15:8>(v2403)
  t399 = extract<63:56>(v2059)
  t400 = extract<55:48>(v2059)
  t401 = extract<47:40>(v2059)
  t402 = extract<39:32>(v2059)
  t403 = extract<31:24>(v2059)
  t404 = extract<23:16>(v2059)
  t405 = extract<15:8>(v2059)
  t406 = extract<63:56>(v2049)
  t407 = extract<55:48>(v2049)
  t408 = extract<47:40>(v2049)
  t409 = extract<39:32>(v2049)
  t410 = extract<31:24>(v2049)
  t411 = extract<23:16>(v2049)
  t412 = extract<15:8>(v2049)
  t413 = extract<63:56>(v3586)
  t414 = extract<55:48>(v3586)
  t415 = extract<47:40>(v3586)
  t416 = extract<39:32>(v3586)
  t417 = extract<31:24>(v3586)
  t418 = extract<23:16>(v3586)
  t419 = extract<15:8>(v3586)
  t420 = extract<63:56>(v3644)
  t421 = extract<55:48>(v3644)
  t422 = extract<47:40>(v3644)
  t423 = extract<39:32>(v3644)
  t424 = extract<31:24>(v3644)
  t425 = extract<23:16>(v3644)
  t426 = extract<15:8>(v3644)
  t427 = (v3813 - v3820)
  t428 = (extract<31:0>(v3832) & extract<31:0>(v3760))
  t429 = extract<63:56>(v3835)
  t430 = extract<55:48>(v3835)
  t431 = extract<47:40>(v3835)
  t432 = extract<39:32>(v3835)
  t433 = extract<31:24>(v3834)
  t434 = extract<23:16>(v3834)
  t435 = extract<15:8>(v3834)
  t436 = extract<63:56>(v3859)
  t437 = extract<55:48>(v3859)
  t438 = extract<47:40>(v3859)
  t439 = extract<39:32>(v3859)
  t440 = extract<31:24>(v3859)
  t441 = extract<23:16>(v3859)
  t442 = extract<15:8>(v3859)
  t443 = extract<63:56>(v3891)
  t444 = extract<55:48>(v3891)
  t445 = extract<47:40>(v3891)
  t446 = extract<39:32>(v3891)
  t447 = extract<31:24>(v3891)
  t448 = extract<23:16>(v3891)
  t449 = extract<15:8>(v3891)
  t450 = extract<63:56>(v3904)
  t451 = extract<55:48>(v3904)
  t452 = extract<47:40>(v3904)
  t453 = extract<39:32>(v3904)
  t454 = extract<31:24>(v3904)
  t455 = extract<23:16>(v3904)
  t456 = extract<15:8>(v3904)
  t457 = extract<63:56>(v3930)
  t458 = extract<55:48>(v3930)
  t459 = extract<47:40>(v3930)
  t460 = extract<39:32>(v3930)
  t461 = extract<31:24>(v3930)
  t462 = extract<23:16>(v3930)
  t463 = extract<15:8>(v3930)
  t464 = extract<63:56>(v3969)
  t465 = extract<55:48>(v3969)
  t466 = extract<47:40>(v3969)
  t467 = extract<39:32>(v3969)
  t468 = extract<31:24>(v3969)
  t469 = extract<23:16>(v3969)
  t470 = extract<15:8>(v3969)
  t471 = extract<31:0>(v4127)
  t472 = extract<63:56>(v4138)
  t473 = extract<55:48>(v4138)
  t474 = extract<47:40>(v4138)
  t475 = extract<39:32>(v4138)
  t476 = extract<31:24>(v4127)
  t477 = extract<23:16>(v4127)
  t478 = extract<15:8>(v4127)
  t479 = extract<31:0>(v4423)
  t480 = (v4425 >> 0x16)
  t481 = ~(v4436)
  t482 = (v4439 & 0x7ff)
  t483 = extract<63:56>(v4127)
  t484 = extract<55:48>(v4127)
  t485 = extract<47:40>(v4127)
  t486 = extract<39:32>(v4127)
  t487 = (v4458 >> 0xb)
  t488 = (v4472 + extract<31:0>(v4456))
  t489 = (v4480 & 0x7ff)
  t490 = (extract<31:0>(v4503) & extract<31:0>(v4456))
  t491 = (v4480 + 0x7f0)
  t492 = (v4515 & 0x7ff)
  t493 = (v4526 - 0x7f0)
  t494 = (extract<31:0>(v4549) | v4505)
  t495 = (v4428 + v4551)
  t496 = (v4559 - 0x1)
  t497 = (v4568 >> 0x9)
  t498 = (v4576 & 0x1)
  t499 = (v4592 >> 0x1f)
  t500 = (((extract<7:0>(v4595) ^ (((((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)) ^ extract<7:0>(v4584)) ^ 0x1) & ((v4419 == 0) ? 0x1 : 0x0))) & extract<7:0>(v4595)) ^ (((((extract<7:0>(v4595) ^ extract<7:0>(v4584)) & extract<7:0>(v4595)) ^ extract<7:0>(v4584)) ^ 0x1) & ((v4419 == 0) ? 0x1 : 0x0)))
  t501 = zext<?>(v4681)
  t502 = extract<63:56>(v4683)
  t503 = extract<55:48>(v4683)
  t504 = extract<47:40>(v4683)
  t505 = extract<39:32>(v4683)
  t506 = extract<31:24>(v4682)
  t507 = extract<23:16>(v4682)
  t508 = extract<15:8>(v4682)
  t509 = (v6577 - v6571)
  t510 = zext<?>(v6595)
  t511 = (extract<31:0>(v6680) << 0x3)
  t512 = extract<31:0>((0xffffffffffffffff + v6683))
  t513 = ((extract<7:0>((0xffffffffffffffff + v6683)) & 0x1f) - 0x1f)
  t514 = ((extract<7:0>((0xffffffffffffffff + v6683)) & 0x1f) - (extract<7:0>(v6682) & 0x18))
  t515 = (0xe1c73d2a >> (zext<32>((((((v6706 == 0) ? 0x1 : 0x0) - zext<?>(v6719)) << 0x5) | (extract<7:0>(v6682) & 0x18))) & 0x1f))
  t516 = extract<31:0>((v6748 + v6665))
  t517 = extract<31:0>((v6757 + v6757))
  t518 = ((extract<7:0>((v6748 + v6665)) & 0x1f) - 0xa)
  t519 = ((extract<7:0>((v6748 + v6665)) & 0x1f) - ((extract<7:0>((v6748 + v6665)) - extract<7:0>((v6757 + v6757))) & 0x1f))
  t520 = ((((((extract<7:0>(v6747) >> 0x5) + 0x1) + zext<?>(v6812)) - (((extract<7:0>(v6747) & 0x2a) >> 0x4) + zext<?>(v6835))) << 0x5) | ((extract<7:0>((v6748 + v6665)) - extract<7:0>((v6757 + v6757))) & 0x1f))
  t521 = concat(v6659, v6660, v6661, v6864)
  t522 = extract<31:0>((v6868 + v6665))
  t523 = (0x2a & v6867)
  t524 = (v6875 + v6875)
  t525 = (v6872 - v6883)
  t526 = (v6867 & 0x7ff)
  t527 = (v6872 & 0x7ff)
  t528 = (v6894 & 0x7ff)
  t529 = (v6867 >> 0xb)
  t530 = (v6933 & 0x7ff)
  t531 = (extract<15:0>(v6915) - extract<15:0>(v6907))
  t532 = extract<31:0>(v6959)
  t533 = (v6967 & 0x7ff)
  t534 = (extract<15:0>(v6915) - extract<15:0>(v6923))
  t535 = extract<31:0>(v6986)
  t536 = (extract<31:0>(v6986) << 0xb)
  t537 = (v6997 | v6923)
  t538 = (v6994 & 0x7ff)
  t539 = (v6867 >> 0x16)
  t540 = (extract<15:0>(v6970) - extract<15:0>(v6943))
  t541 = (extract<15:0>(v6970) - extract<15:0>(v7013))
  t542 = (extract<31:0>(v7053) << 0x16)
  t543 = (v7005 & 0x3fffff)
  t544 = (v7071 | v7061)
  t545 = extract<31:24>(v7079)
  t546 = extract<23:16>(v7079)
  t547 = extract<15:8>(v7079)
  t548 = extract<7:0>(v7079)
  t549 = (v7079 & 0x7ff)
  t550 = extract<31:0>((0x1 + v7165))
  t551 = (v7179 & 0x7ff)
  t552 = extract<63:56>(v7165)
  t553 = extract<55:48>(v7165)
  t554 = extract<47:40>(v7165)
  t555 = extract<39:32>(v7165)
  t556 = (v7079 >> 0xb)
  t557 = extract<31:24>(v7205)
  t558 = extract<23:16>(v7205)
  t559 = extract<15:8>(v7205)
  t560 = (v7205 & 0x7ff)
  t561 = (extract<15:0>(v7182) - extract<15:0>(v7171))
  t562 = extract<31:0>(v7238)
  t563 = (extract<31:0>(v7238) << 0xb)
  t564 = (v7249 | v7182)
  t565 = (v7246 & 0x7ff)
  t566 = (v7079 >> 0x16)
  t567 = extract<31:24>(v7275)
  t568 = extract<23:16>(v7275)
  t569 = extract<15:8>(v7275)
  t570 = (extract<15:0>(v7265) - extract<15:0>(v7222))
  t571 = (extract<31:0>(v7300) << 0x16)
  t572 = (v7257 & 0x3fffff)
  t573 = (v7316 | v7308)
  t574 = extract<63:56>(v7325)
  t575 = extract<55:48>(v7325)
  t576 = extract<47:40>(v7325)
  t577 = extract<39:32>(v7325)
  t578 = extract<31:24>(v7324)
  t579 = extract<23:16>(v7324)
  t580 = extract<15:8>(v7324)
  t581 = extract<7:0>(v7324)
  t582 = (0x1 | v4681)
  t583 = zext<?>(v7662)
  t584 = extract<63:56>(v7835)
  t585 = extract<55:48>(v7835)
  t586 = extract<47:40>(v7835)
  t587 = extract<39:32>(v7835)
  t588 = extract<31:24>(v7835)
  t589 = extract<23:16>(v7835)
  t590 = extract<15:8>(v7835)
  t591 = extract<63:56>(v7917)
  t592 = extract<55:48>(v7917)
  t593 = extract<47:40>(v7917)
  t594 = extract<39:32>(v7917)
  t595 = extract<31:24>(v7917)
  t596 = extract<23:16>(v7917)
  t597 = extract<15:8>(v7917)
  t598 = (v8199 - v8206)
  t599 = (v8276 - v8283)
  t600 = (v8364 - v8371)
  t601 = (extract<31:0>(v8388) & extract<31:0>(v8300))
  t602 = extract<63:56>(v8502)
  t603 = extract<55:48>(v8502)
  t604 = extract<47:40>(v8502)
  t605 = extract<39:32>(v8502)
  t606 = extract<31:24>(v8502)
  t607 = extract<23:16>(v8502)
  t608 = extract<15:8>(v8502)
  t609 = extract<63:56>(v8519)
  t610 = extract<55:48>(v8519)
  t611 = extract<47:40>(v8519)
  t612 = extract<39:32>(v8519)
  t613 = extract<31:24>(v8519)
  t614 = extract<23:16>(v8519)
  t615 = extract<15:8>(v8519)
  t616 = extract<31:0>(v9180)
  t617 = extract<63:56>(v9522)
  t618 = extract<55:48>(v9522)
  t619 = extract<47:40>(v9522)
  t620 = extract<39:32>(v9522)
  t621 = extract<31:24>(v9522)
  t622 = extract<23:16>(v9522)
  t623 = extract<15:8>(v9522)
  t624 = extract<63:56>(v9604)
  t625 = extract<55:48>(v9604)
  t626 = extract<47:40>(v9604)
  t627 = extract<39:32>(v9604)
  t628 = extract<31:24>(v9604)
  t629 = extract<23:16>(v9604)
  t630 = extract<15:8>(v9604)
  t631 = extract<63:56>(v9734)
  t632 = extract<55:48>(v9734)
  t633 = extract<47:40>(v9734)
  t634 = extract<39:32>(v9734)
  t635 = extract<31:24>(v9734)
  t636 = extract<23:16>(v9734)
  t637 = extract<15:8>(v9734)
  t638 = extract<63:56>(v10093)
  t639 = extract<55:48>(v10093)
  t640 = extract<47:40>(v10093)
  t641 = extract<39:32>(v10093)
  t642 = extract<31:24>(v10093)
  t643 = extract<23:16>(v10093)
  t644 = extract<15:8>(v10093)
  t645 = extract<31:0>((v11052 + v11045))
  t646 = (v11054 + 0x330dab04)
  t647 = (v11057 & 0x7ff)
  t648 = (0x37c - extract<15:0>(v11079))
  t649 = (v7205 + extract<31:0>(v11122))
  t650 = (0x8f0cd + v11126)
  t651 = (0x7ff & v11135)
  t652 = (v11135 << 0xb)
  t653 = (v11152 | v11079)
  t654 = (0x11e + v7275)
  t655 = (0xcd - extract<15:0>(v11144))
  t656 = extract<63:56>(v11203)
  t657 = extract<55:48>(v11203)
  t658 = extract<47:40>(v11203)
  t659 = extract<39:32>(v11203)
  t660 = extract<31:24>(v11203)
  t661 = extract<23:16>(v11203)
  t662 = extract<15:8>(v11203)
  t663 = extract<63:56>(v11229)
  t664 = extract<55:48>(v11229)
  t665 = extract<47:40>(v11229)
  t666 = extract<39:32>(v11229)
  t667 = extract<31:24>(v11229)
  t668 = extract<23:16>(v11229)
  t669 = extract<15:8>(v11229)
  t670 = extract<63:56>(v11242)
  t671 = extract<55:48>(v11242)
  t672 = extract<47:40>(v11242)
  t673 = extract<39:32>(v11242)
  t674 = extract<31:24>(v11242)
  t675 = extract<23:16>(v11242)
  t676 = extract<15:8>(v11242)
  t677 = extract<63:56>(v10035)
  t678 = extract<55:48>(v10035)
  t679 = extract<47:40>(v10035)
  t680 = extract<39:32>(v10035)
  t681 = extract<31:24>(v10035)
  t682 = extract<23:16>(v10035)
  t683 = extract<15:8>(v10035)
  t684 = extract<63:56>(v11266)
  t685 = extract<55:48>(v11266)
  t686 = extract<47:40>(v11266)
  t687 = extract<39:32>(v11266)
  t688 = extract<31:24>(v11266)
  t689 = extract<23:16>(v11266)
  t690 = extract<15:8>(v11266)
  t691 = (v11126 & 0x7ff)
  t692 = (extract<31:0>(v11319) & extract<31:0>(v11122))
  t693 = (v11321 | extract<31:0>(v11303))
  t694 = (v11329 + v11175)
  t695 = (v11160 & 0x3fffff)
  t696 = (v11337 << 0x16)
  t697 = (v11348 | v11356)
  t698 = extract<63:56>(v11580)
  t699 = extract<55:48>(v11580)
  t700 = extract<47:40>(v11580)
  t701 = extract<39:32>(v11580)
  t702 = extract<31:24>(v11580)
  t703 = extract<23:16>(v11580)
  t704 = extract<15:8>(v11580)
  t705 = extract<63:56>(v11877)
  t706 = extract<55:48>(v11877)
  t707 = extract<47:40>(v11877)
  t708 = extract<39:32>(v11877)
  t709 = extract<31:24>(v11877)
  t710 = extract<23:16>(v11877)
  t711 = extract<15:8>(v11877)
  t712 = extract<7:0>(v12179)
  t713 = (0x2 * extract<7:0>(v12179))
  t714 = (0x3 * extract<7:0>(v12179))
  t715 = (0x4 * extract<7:0>(v12179))
  t716 = (0x5 * extract<7:0>(v12179))
  t717 = (0x6 * extract<7:0>(v12179))
  t718 = (0x7 * extract<7:0>(v12179))
  t719 = (0x8 * extract<7:0>(v12179))
  t720 = (0x9 * extract<7:0>(v12179))
  t721 = (0xa * extract<7:0>(v12179))
  t722 = (0xb * extract<7:0>(v12179))
  t723 = (0xc * extract<7:0>(v12179))
  t724 = (0xd * extract<7:0>(v12179))
  t725 = (0xe * extract<7:0>(v12179))
  t726 = (0xf * extract<7:0>(v12179))
  t727 = (0x10 * extract<7:0>(v12179))
  t728 = (0x11 * extract<7:0>(v12179))
  t729 = (0x12 * extract<7:0>(v12179))
  t730 = (0x13 * extract<7:0>(v12179))
  t731 = (0x14 * extract<7:0>(v12179))
  t732 = (0x15 * extract<7:0>(v12179))
  t733 = (0x16 * extract<7:0>(v12179))
  t734 = (0x17 * extract<7:0>(v12179))
  t735 = (0x18 * extract<7:0>(v12179))
  t736 = (0x19 * extract<7:0>(v12179))
  t737 = (0x1a * extract<7:0>(v12179))
  t738 = (0x1b * extract<7:0>(v12179))
  t739 = (0x1c * extract<7:0>(v12179))
  t740 = (0x1d * extract<7:0>(v12179))
  t741 = (0x1e * extract<7:0>(v12179))
  t742 = (0x1f * extract<7:0>(v12179))
  t743 = (0x20 * extract<7:0>(v12179))
  t744 = (0x21 * extract<7:0>(v12179))
  t745 = (0x22 * extract<7:0>(v12179))
  t746 = (0x23 * extract<7:0>(v12179))
  t747 = (0x24 * extract<7:0>(v12179))
  t748 = (0x25 * extract<7:0>(v12179))
  t749 = (0x26 * extract<7:0>(v12179))
  t750 = (0x27 * extract<7:0>(v12179))
  t751 = (0x28 * extract<7:0>(v12179))
  t752 = (0x29 * extract<7:0>(v12179))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411a7335: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14120c335: mov rbp, rsp
    rbp = v2770;

    // 0x14120c33f: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14120c34b: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14120c393: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14120c3bc: add r8, rcx
    r8 = v2921;

    // 0x14120c3cc: mov r15, rbx
    r15 = v2887;

    // 0x14120c3d9: mov rsi, r9
    rsi = v2970;

    // 0x14120c3ee: mov rcx, r8
    rcx = v2997;

    // 0x14120c400: add rcx, rax
    rcx = v3010;

    // 0x14120c403: mov r11, rcx
    r11 = v3025;

    // 0x14120c406: add rcx, rsi
    rcx = v2976;

    // 0x14120c416: mov rdi, rcx
    rdi = v3035;

    // 0x14120c44e: mov r13, rdi
    r13 = v3054;

    // 0x14120c497: mov r15, qword ptr [rbp - 0x50]
    r15 = v2887;

    // 0x14120c51a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x14120c521: mov rsi, qword ptr [r11 + 0x88]
    rsi = v2058;

    // 0x14120c54d: mov rdx, rsi
    rdx = v3479;

    // 0x14120c550: xor rdx, rax
    rdx = t1;

    // 0x14120c553: imul rdx, rax
    rdx = t2;

    // 0x14120c557: mov rcx, rdx
    rcx = v3524;

    // 0x14120c55a: shr rcx, 0x3c
    rcx = t3;

    // 0x14120c55e: mov rdi, rdx
    rdi = v3524;

    // 0x14120c561: shr rdi, 0x20
    rdi = t4;

    // 0x14120c565: shr rdi, cl
    rdi = t5;

    // 0x14120c572: xor rdi, rdx
    rdi = t6;

    // 0x14120c575: imul rdi, rax
    rdi = t7;

    // 0x14120c579: mov r8, rdi
    r8 = v3578;

    // 0x14120c586: mov rdi, rsi
    rdi = v3479;

    // 0x14120c589: mov rdx, rsi
    rdx = v3479;

    // 0x14120c58c: xor rdx, rax
    rdx = t8;

    // 0x14120c58f: imul rdx, rax
    rdx = t9;

    // 0x14120c593: mov rcx, rdx
    rcx = v3597;

    // 0x14120c596: shr rcx, 0x3c
    rcx = t10;

    // 0x14120c59a: mov rsi, rdx
    rsi = v3597;

    // 0x14120c59d: shr rsi, 0x20
    rsi = t11;

    // 0x14120c5a1: shr rsi, cl
    rsi = t12;

    // 0x14120c5a4: xor rsi, rdx
    rsi = t13;

    // 0x14120c5a7: imul rsi, rax
    rsi = t14;

    // 0x14120c5ab: xor rsi, r8
    rsi = t15;

    // 0x14120c5ae: mov r9, r8
    r9 = v3582;

    // 0x14120c5bb: xor rdx, rsi
    rdx = t16;

    // 0x14120c5c8: mov rsi, rdi
    rsi = v3586;

    // 0x14120c5cb: mov r8, rdi
    r8 = v3586;

    // 0x14120c5d2: xor rsi, rax
    rsi = t17;

    // 0x14120c5d5: imul rsi, rax
    rsi = t18;

    // 0x14120c5d9: mov rcx, rsi
    rcx = v3679;

    // 0x14120c5dc: shr rcx, 0x3c
    rcx = t19;

    // 0x14120c5e0: mov rdi, rsi
    rdi = v3679;

    // 0x14120c5e3: shr rdi, 0x20
    rdi = t20;

    // 0x14120c5e7: shr rdi, cl
    rdi = t21;

    // 0x14120c5ea: xor rdi, rsi
    rdi = t22;

    // 0x14120c5ed: imul rdi, rax
    rdi = t23;

    // 0x14120c5f1: xor rdi, r9
    rdi = t24;

    // 0x14120c602: xor rcx, rdi
    rcx = t25;

    // 0x14120c607: or rcx, rdx
    rcx = t26;

    // 0x14120c60a: sete al
    rax = t27;

    // 0x14120c617: mov rsi, r8
    rsi = v3659;

    // 0x14120c61a: xor rsi, rdx
    rsi = t28;

    // 0x14120c61d: imul rsi, rdx
    rsi = t29;

    // 0x14120c621: mov rcx, rsi
    rcx = v3773;

    // 0x14120c624: shr rcx, 0x3c
    rcx = t30;

    // 0x14120c628: mov rdi, rsi
    rdi = v3773;

    // 0x14120c62b: shr rdi, 0x20
    rdi = t31;

    // 0x14120c62f: shr rdi, cl
    rdi = t32;

    // 0x14120c632: xor rdi, rsi
    rdi = t33;

    // 0x14120c635: imul rdi, rdx
    rdi = t34;

    // 0x14120c639: xor rdi, r9
    rdi = t35;

    // 0x14120c64e: sete dl
    rdx = t36;

    // 0x14120c651: and edx, eax
    rdx = t37;

    // 0x14120c661: imul rcx, rdx
    rcx = t38;

    // 0x14120c665: add rcx, qword ptr [r11 + 0xc0]
    rcx = t39;

    // 0x14120c673: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x14120c67d: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x14120c688: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x14120c69b: mov rcx, qword ptr [r11 + 0x100]
    rcx = v2055;

    // 0x14120c6c5: mov rsi, qword ptr [r11 + 0x170]
    rsi = v2049;

    // 0x14120c6dd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2929;

    // 0x14120c6e5: mov rdx, qword ptr [rbp - 8]
    rdx = v2792;

    // 0x14120c6e9: mov rdi, rdx
    rdi = v3997;

    // 0x14120c700: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x14120c70e: mov r14, rdi
    r14 = v4003;

    // 0x14120c725: mov r11, rdi
    r11 = v4056;

    // 0x14120c761: imul r15, rsi
    r15 = t40;

    // 0x14120c765: mov ecx, r15d
    rcx = t41;

    // 0x14120c772: mov rsi, rcx
    rsi = v4132;

    // 0x14120c775: mov rbx, rcx
    rbx = v4132;

    // 0x14120c778: xor rsi, r8
    rsi = t42;

    // 0x14120c77b: imul rsi, r8
    rsi = t43;

    // 0x14120c77f: mov rcx, rsi
    rcx = v4147;

    // 0x14120c782: shr rcx, 0x3c
    rcx = t44;

    // 0x14120c786: mov rdi, rsi
    rdi = v4147;

    // 0x14120c789: shr rdi, 0x20
    rdi = t45;

    // 0x14120c78d: shr rdi, cl
    rdi = t46;

    // 0x14120c790: xor rdi, rsi
    rdi = t47;

    // 0x14120c79d: mov r10, rbx
    r10 = v4138;

    // 0x14120c7a0: xor r10, r9
    r10 = t48;

    // 0x14120c7a3: imul r10, r9
    r10 = t49;

    // 0x14120c7a7: mov rcx, r10
    rcx = v4194;

    // 0x14120c7aa: shr rcx, 0x3c
    rcx = t50;

    // 0x14120c7ae: mov rsi, r10
    rsi = v4194;

    // 0x14120c7b1: shr rsi, 0x20
    rsi = t51;

    // 0x14120c7b5: shr rsi, cl
    rsi = t52;

    // 0x14120c7b8: imul rdi, r8
    rdi = t53;

    // 0x14120c7bc: xor rsi, r10
    rsi = t54;

    // 0x14120c7bf: imul rsi, r9
    rsi = t55;

    // 0x14120c7c3: xor rdi, rsi
    rdi = t56;

    // 0x14120c7d0: mov r9, rbx
    r9 = v4138;

    // 0x14120c7da: xor r9, r8
    r9 = t57;

    // 0x14120c7dd: imul r9, r8
    r9 = t58;

    // 0x14120c7e1: mov rcx, r9
    rcx = v4267;

    // 0x14120c7e4: shr rcx, 0x3c
    rcx = t59;

    // 0x14120c7e8: mov r10, r9
    r10 = v4267;

    // 0x14120c7eb: shr r10, 0x20
    r10 = t60;

    // 0x14120c7ef: shr r10, cl
    r10 = t61;

    // 0x14120c7fc: xor rcx, rdi
    rcx = t62;

    // 0x14120c7ff: xor r10, r9
    r10 = t63;

    // 0x14120c802: imul r10, r8
    r10 = t64;

    // 0x14120c806: xor r10, rsi
    r10 = t65;

    // 0x14120c813: xor rdi, r10
    rdi = t66;

    // 0x14120c816: or rdi, rcx
    rdi = t67;

    // 0x14120c823: mov r9, rbx
    r9 = v4138;

    // 0x14120c826: xor r9, r8
    r9 = t68;

    // 0x14120c829: imul r9, r8
    r9 = t69;

    // 0x14120c82d: mov rcx, r9
    rcx = v4350;

    // 0x14120c830: shr rcx, 0x3c
    rcx = t70;

    // 0x14120c834: mov r10, r9
    r10 = v4350;

    // 0x14120c837: shr r10, 0x20
    r10 = t71;

    // 0x14120c83b: shr r10, cl
    r10 = t72;

    // 0x14120c83e: xor r10, r9
    r10 = t73;

    // 0x14120c841: imul r10, r8
    r10 = t74;

    // 0x14120c845: xor r10, rsi
    r10 = t75;

    // 0x14120c852: xor rsi, r10
    rsi = t76;

    // 0x14120c855: mov rcx, r11
    rcx = v4064;

    // 0x14120c858: mov r11, qword ptr [rbp - 0x18]
    r11 = v2874;

    // 0x14120c860: or rsi, rdi
    rsi = t77;

    // 0x14120c863: setne bl
    rbx = t78;

    // 0x14120c866: mov r9, r15
    r9 = v4127;

    // 0x14120c869: mov esi, r9d
    rsi = t79;

    // 0x14120c86c: shr esi, 0x16
    rsi = t80;

    // 0x14120c86f: mov edi, r9d
    rdi = t81;

    // 0x14120c872: not edi
    rdi = t82;

    // 0x14120c87d: sete r8b
    r8 = t83;

    // 0x14120c881: mov edi, r9d
    rdi = t84;

    // 0x14120c88b: shr edi, 0xb
    rdi = t85;

    // 0x14120c88e: add edi, r8d
    rdi = t86;

    // 0x14120c89a: sete r9b
    r9 = t87;

    // 0x14120c89e: and r9d, r8d
    r9 = t88;

    // 0x14120c8a7: add edi, r8d
    rdi = t89;

    // 0x14120c8b0: and edi, r10d
    rdi = t90;

    // 0x14120c8b9: setb r10b
    r10 = t91;

    // 0x14120c8bd: or r10d, r9d
    r10 = t92;

    // 0x14120c8c0: add esi, r10d
    rsi = t93;

    // 0x14120c8c3: dec esi
    rsi = t94;

    // 0x14120c8c5: shr esi, 9
    rsi = t95;

    // 0x14120c8c8: and esi, 1
    rsi = t96;

    // 0x14120c8cb: mov edi, r15d
    rdi = t97;

    // 0x14120c8ce: shr edi, 0x1f
    rdi = t98;

    // 0x14120c8d1: mov r8d, edi
    r8 = t98;

    // 0x14120c8d4: xor r8b, sil
    r8 = t99;

    // 0x14120c8d7: and r8b, dil
    r8 = t100;

    // 0x14120c8da: xor r8b, sil
    r8 = t101;

    // 0x14120c8dd: xor r8b, 1
    r8 = t102;

    // 0x14120c8e1: and r8b, bl
    r8 = t103;

    // 0x14120c8e4: mov ebx, edi
    rbx = t98;

    // 0x14120c8e6: xor bl, r8b
    rbx = t104;

    // 0x14120c8e9: and bl, dil
    rbx = t105;

    // 0x14120c8fc: xor bl, r8b
    rbx = t106;

    // 0x14120c8ff: movzx eax, bl
    rax = t107;

    // 0x14120c906: imul rdx, rax
    rdx = t108;

    // 0x14120c90a: add rsi, rdx
    rsi = t109;

    // 0x14120c949: mov rcx, rax
    rcx = v4810;

    // 0x14120c954: mov r9, rcx
    r9 = v4817;

    // 0x14120c957: mov rdx, rsi
    rdx = v4736;

    // 0x14120c978: mov r14, rdx
    r14 = v4838;

    // 0x14120c988: mov r15, r9
    r15 = v4836;

    // 0x14120c9a6: mov r13, r8
    r13 = v4821;

    // 0x14120ca71: add r14, rdx
    r14 = v5269;

    // 0x14120cabf: mov r9, r14
    r9 = v5288;

    // 0x14120cb5e: mov r8, qword ptr [rbp - 0x58]
    r8 = v5461;

    // 0x14120cd42: mov r14, qword ptr [rbp - 0x20]
    r14 = v2805;

    // 0x14120cd57: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2887;

    // 0x14120cd5f: mov r12, qword ptr [rbp - 0x80]
    r12 = v4088;

    // 0x14120cd63: add rcx, r12
    rcx = v6482;

    // 0x14120cd88: mov r9, qword ptr [rbp - 0x10]
    r9 = v4683;

    // 0x14120cd8c: imul rdx, r9
    rdx = t110;

    // 0x14120cd90: mov r15, qword ptr [rbp - 0x88]
    r15 = v4003;

    // 0x14120cd9b: add rcx, rdi
    rcx = v6535;

    // 0x14120cdab: add rcx, rdx
    rcx = t111;

    // 0x14120cdae: mov r13, qword ptr [rbp - 0x18]
    r13 = v2874;

    // 0x14120cdb6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4708;

    // 0x14120cdba: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4138;

    // 0x14120cdc1: lea rdx, [rsi + r8]
    rdx = v6571;

    // 0x14120cdcf: and rdx, rdi
    rdx = t112;

    // 0x14120cdd2: mov rdi, rsi
    rdi = v6569;

    // 0x14120cddc: adc edi, 0
    rdi = t113;

    // 0x14120cddf: shl rdi, 0x2a
    rdi = t114;

    // 0x14120cde3: or rdi, rdx
    rdi = t115;

    // 0x14120cded: sub rsi, rdi
    rsi = t116;

    // 0x14120cdf7: sub rdi, rbx
    rdi = t117;

    // 0x14120cdfa: imul rsi, r9
    rsi = t118;

    // 0x14120cdfe: add rsi, rdi
    rsi = t119;

    // 0x14120ce01: mov r11, qword ptr [rbp - 0x90]
    r11 = v4721;

    // 0x14120ce1a: mov r9, qword ptr [rbp - 0x98]
    r9 = v4127;

    // 0x14120ce21: shl r9d, 3
    r9 = t120;

    // 0x14120ce25: lea r8d, [r9 - 1]
    r8 = t121;

    // 0x14120ce29: and r8b, 0x1f
    r8 = t122;

    // 0x14120ce31: setne cl
    rcx = t123;

    // 0x14120ce34: and r9b, 0x18
    r9 = t124;

    // 0x14120ce3b: sbb cl, 0
    rcx = t125;

    // 0x14120ce3e: shl cl, 5
    rcx = t126;

    // 0x14120ce41: or cl, r9b
    rcx = t127;

    // 0x14120ce44: shr eax, cl
    rax = t128;

    // 0x14120ce46: mov ecx, eax
    rcx = t128;

    // 0x14120ce48: and cl, dl
    rcx = t129;

    // 0x14120ce4a: lea r8d, [rax + rdx]
    r8 = t130;

    // 0x14120ce4e: mov r9d, r8d
    r9 = t130;

    // 0x14120ce51: lea r10d, [rcx + rcx]
    r10 = t131;

    // 0x14120ce55: sub r8b, r10b
    r8 = t132;

    // 0x14120ce58: and r9b, 0x1f
    r9 = t133;

    // 0x14120ce63: shr al, 5
    rax = t134;

    // 0x14120ce66: shr cl, 4
    rcx = t135;

    // 0x14120ce6c: adc al, r10b
    rax = t136;

    // 0x14120ce6f: and r8b, 0x1f
    r8 = t137;

    // 0x14120ce76: sbb al, cl
    rax = t138;

    // 0x14120ce78: shl al, 5
    rax = t139;

    // 0x14120ce7b: or al, r8b
    rax = t140;

    // 0x14120ce81: mov eax, dword ptr [r11 + rbx]
    rax = t141;

    // 0x14120ce85: mov r10, rbx
    r10 = v6634;

    // 0x14120ce88: lea esi, [rax + rdx]
    rsi = t142;

    // 0x14120ce8b: and edx, eax
    rdx = t143;

    // 0x14120ce8d: add edx, edx
    rdx = t144;

    // 0x14120ce8f: mov edi, esi
    rdi = t142;

    // 0x14120ce91: sub esi, edx
    rsi = t145;

    // 0x14120ce93: mov edx, eax
    rdx = t141;

    // 0x14120ce9a: and edx, ebx
    rdx = t146;

    // 0x14120ce9c: and edi, ebx
    rdi = t147;

    // 0x14120ce9e: and esi, ebx
    rsi = t148;

    // 0x14120cea0: mov ecx, eax
    rcx = t141;

    // 0x14120cea2: shr ecx, 0xb
    rcx = t149;

    // 0x14120cea5: mov r8d, ecx
    r8 = t149;

    // 0x14120cea8: and r8d, ebx
    r8 = t150;

    // 0x14120ceae: adc cx, 0
    rcx = t151;

    // 0x14120ceb2: mov edx, ecx
    rdx = t152;

    // 0x14120ceb4: and edx, ebx
    rdx = t153;

    // 0x14120ceb9: sbb cx, 0
    rcx = t154;

    // 0x14120cebd: mov edi, ecx
    rdi = t155;

    // 0x14120cebf: shl ecx, 0xb
    rcx = t156;

    // 0x14120cec2: or ecx, esi
    rcx = t157;

    // 0x14120cec4: and edi, ebx
    rdi = t158;

    // 0x14120cec6: shr eax, 0x16
    rax = t159;

    // 0x14120cecd: adc ax, 0
    rax = t160;

    // 0x14120ced4: sbb ax, 0
    rax = t161;

    // 0x14120ced8: shl eax, 0x16
    rax = t162;

    // 0x14120cee0: and ecx, edi
    rcx = t163;

    // 0x14120cee2: or ecx, eax
    rcx = t164;

    // 0x14120cee4: mov r8, r10
    r8 = v6870;

    // 0x14120cef8: mov r10, r12
    r10 = v6482;

    // 0x14120cefb: mov rax, r12
    rax = v6482;

    // 0x14120cf1e: mov r11, qword ptr [rbp - 0x10]
    r11 = v4683;

    // 0x14120cf22: imul rdx, r11
    rdx = t165;

    // 0x14120cf26: add rax, rdx
    rax = t166;

    // 0x14120cf29: mov r12, r13
    r12 = v6563;

    // 0x14120cf30: mov esi, dword ptr [rax + r8]
    rsi = t164;

    // 0x14120cf34: mov r14, r8
    r14 = v7087;

    // 0x14120cf37: mov ecx, esi
    rcx = t164;

    // 0x14120cf39: and ecx, ebx
    rcx = t167;

    // 0x14120cf3b: lea edx, [rsi + 1]
    rdx = t168;

    // 0x14120cf3e: and edx, ebx
    rdx = t169;

    // 0x14120cf40: mov r8d, esi
    r8 = t164;

    // 0x14120cf43: mov r9, rsi
    r9 = v7165;

    // 0x14120cf4d: shr r8d, 0xb
    r8 = t170;

    // 0x14120cf58: mov esi, r8d
    rsi = t170;

    // 0x14120cf5b: and esi, ebx
    rsi = t171;

    // 0x14120cf60: adc r8w, 0
    r8 = t172;

    // 0x14120cf65: mov ecx, r8d
    rcx = t173;

    // 0x14120cf68: shl r8d, 0xb
    r8 = t174;

    // 0x14120cf6c: or r8d, edx
    r8 = t175;

    // 0x14120cf6f: and ecx, ebx
    rcx = t176;

    // 0x14120cf71: mov edx, r9d
    rdx = t164;

    // 0x14120cf74: shr edx, 0x16
    rdx = t177;

    // 0x14120cf80: mov ecx, edx
    rcx = t177;

    // 0x14120cf82: adc cx, 0
    rcx = t178;

    // 0x14120cf86: shl ecx, 0x16
    rcx = t179;

    // 0x14120cf89: and r8d, edi
    r8 = t180;

    // 0x14120cf8c: or r8d, ecx
    r8 = t181;

    // 0x14120cf9a: mov r15, r14
    r15 = v7167;

    // 0x14120cf9d: mov rax, r10
    rax = v7105;

    // 0x14120cfbb: mov r14, qword ptr [rbp - 0x58]
    r14 = v6512;

    // 0x14120cfbf: mov r8, r14
    r8 = v7374;

    // 0x14120cfc2: xor r8, rdx
    r8 = v7372;

    // 0x14120cfc9: mov rcx, r8
    rcx = v7385;

    // 0x14120cfd0: mov rdi, r8
    rdi = v7385;

    // 0x14120cfe4: mov r10, r14
    r10 = v7374;

    // 0x14120cfe7: xor r10, r9
    r10 = v7414;

    // 0x14120cfee: mov rcx, r10
    rcx = v7425;

    // 0x14120cff5: mov rax, r10
    rax = v7425;

    // 0x14120d027: mov r8, r14
    r8 = v7374;

    // 0x14120d02a: xor r8, rdi
    r8 = v7492;

    // 0x14120d031: mov rcx, r8
    rcx = v7503;

    // 0x14120d038: mov r9, r8
    r9 = v7503;

    // 0x14120d063: mov r9, r14
    r9 = v7374;

    // 0x14120d066: mov rbx, r14
    rbx = v7374;

    // 0x14120d069: xor r9, r8
    r9 = v7559;

    // 0x14120d070: mov rcx, r9
    rcx = v7572;

    // 0x14120d077: mov r10, r9
    r10 = v7572;

    // 0x14120d0a8: mov r8, r11
    r8 = v7145;

    // 0x14120d0ab: or cl, r8b
    rcx = t182;

    // 0x14120d0ae: movzx edx, cl
    rdx = t183;

    // 0x14120d0b1: imul rdx, rsi
    rdx = t184;

    // 0x14120d0b5: add rdx, qword ptr [rbp - 0x40]
    rdx = t185;

    // 0x14120d0b9: mov rsi, qword ptr [rbp - 8]
    rsi = v2792;

    // 0x14120d0d1: mov r13, qword ptr [rbp - 0x20]
    r13 = v2805;

    // 0x14120d0ec: mov r11, r12
    r11 = v7159;

    // 0x14120d10e: mov rcx, r14
    rcx = v7749;

    // 0x14120d111: or rcx, r8
    rcx = v7653;

    // 0x14120d114: mov r8, r9
    r8 = v7711;

    // 0x14120d117: imul r8, rcx
    r8 = t186;

    // 0x14120d11b: imul rsi, rcx
    rsi = t187;

    // 0x14120d11f: mov r12, rsi
    r12 = v7789;

    // 0x14120d12c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3586;

    // 0x14120d130: xor rdi, rsi
    rdi = t188;

    // 0x14120d133: imul rdi, rsi
    rdi = t189;

    // 0x14120d137: mov rcx, rdi
    rcx = v7806;

    // 0x14120d13a: shr rcx, 0x3c
    rcx = t190;

    // 0x14120d13e: mov r9, rdi
    r9 = v7806;

    // 0x14120d141: shr r9, 0x20
    r9 = t191;

    // 0x14120d145: shr r9, cl
    r9 = t192;

    // 0x14120d148: add r8, r10
    r8 = t193;

    // 0x14120d14f: add r12, r10
    r12 = t194;

    // 0x14120d152: mov r8, r12
    r8 = v7854;

    // 0x14120d155: xor r9, rdi
    r9 = t195;

    // 0x14120d158: imul r9, rsi
    r9 = t196;

    // 0x14120d15c: mov r10, r9
    r10 = v7871;

    // 0x14120d169: mov rdi, rbx
    rdi = v7563;

    // 0x14120d16c: xor rdi, rsi
    rdi = v7877;

    // 0x14120d173: mov rcx, rdi
    rcx = v7888;

    // 0x14120d17a: mov r9, rdi
    r9 = v7888;

    // 0x14120d184: xor r10, qword ptr [rbp - 0x28]
    r10 = t197;

    // 0x14120d1a0: add rcx, r10
    rcx = t198;

    // 0x14120d1a3: imul rcx, qword ptr [rbp - 0x38]
    rcx = t199;

    // 0x14120d1ae: mov rbx, r13
    rbx = v7692;

    // 0x14120d1bb: sub rax, rcx
    rax = t200;

    // 0x14120d1ca: add rax, rcx
    rax = v7963;

    // 0x14120d1cd: mov rcx, r9
    rcx = v7946;

    // 0x14120d1d0: mov r13, r9
    r13 = v7946;

    // 0x14120d1d7: sub rcx, rax
    rcx = t201;

    // 0x14120d1e4: add r12, rcx
    r12 = t202;

    // 0x14120d1e7: mov rcx, qword ptr [rdx + r15]
    rcx = t203;

    // 0x14120d1f5: mov rdi, rcx
    rdi = v8046;

    // 0x14120d1f8: mov r15, rcx
    r15 = v8046;

    // 0x14120d1fb: xor rdi, rdx
    rdi = t204;

    // 0x14120d1fe: imul rdi, rdx
    rdi = t205;

    // 0x14120d202: mov rcx, rdi
    rcx = v8061;

    // 0x14120d205: shr rcx, 0x3c
    rcx = t206;

    // 0x14120d209: mov rsi, rdi
    rsi = v8061;

    // 0x14120d20c: shr rsi, 0x20
    rsi = t207;

    // 0x14120d210: shr rsi, cl
    rsi = t208;

    // 0x14120d213: xor rsi, rdi
    rsi = t209;

    // 0x14120d220: mov r10, r15
    r10 = v8052;

    // 0x14120d223: xor r10, r9
    r10 = t210;

    // 0x14120d226: imul r10, r9
    r10 = t211;

    // 0x14120d22a: mov rcx, r10
    rcx = v8108;

    // 0x14120d22d: shr rcx, 0x3c
    rcx = t212;

    // 0x14120d231: mov rdi, r10
    rdi = v8108;

    // 0x14120d234: shr rdi, 0x20
    rdi = t213;

    // 0x14120d238: shr rdi, cl
    rdi = t214;

    // 0x14120d23b: imul rsi, rdx
    rsi = t215;

    // 0x14120d23f: xor rdi, r10
    rdi = t216;

    // 0x14120d242: imul rdi, r9
    rdi = t217;

    // 0x14120d246: mov rcx, r11
    rcx = v7723;

    // 0x14120d249: mov r11, qword ptr [rbp - 8]
    r11 = v7835;

    // 0x14120d260: mov r8, r14
    r8 = v8175;

    // 0x14120d267: xor rsi, rdi
    rsi = t218;

    // 0x14120d279: sete dl
    rdx = t219;

    // 0x14120d286: mov r9, r15
    r9 = v8052;

    // 0x14120d289: xor r9, rsi
    r9 = t220;

    // 0x14120d28c: imul r9, rsi
    r9 = t221;

    // 0x14120d290: mov rcx, r9
    rcx = v8236;

    // 0x14120d293: shr rcx, 0x3c
    rcx = t222;

    // 0x14120d297: mov r10, r9
    r10 = v8236;

    // 0x14120d29a: shr r10, 0x20
    r10 = t223;

    // 0x14120d29e: shr r10, cl
    r10 = t224;

    // 0x14120d2a1: xor r10, r9
    r10 = t225;

    // 0x14120d2a4: imul r10, rsi
    r10 = t226;

    // 0x14120d2a8: xor r10, rdi
    r10 = t227;

    // 0x14120d2ba: sete sil
    rsi = t228;

    // 0x14120d2c8: mov r10, r15
    r10 = v8052;

    // 0x14120d2d2: xor r10, r9
    r10 = t229;

    // 0x14120d2d5: imul r10, r9
    r10 = t230;

    // 0x14120d2d9: mov rcx, r10
    rcx = v8324;

    // 0x14120d2dc: shr rcx, 0x3c
    rcx = t231;

    // 0x14120d2e0: mov r14, r10
    r14 = v8324;

    // 0x14120d2e3: shr r14, 0x20
    r14 = t232;

    // 0x14120d2e7: shr r14, cl
    r14 = t233;

    // 0x14120d2ea: xor r14, r10
    r14 = t234;

    // 0x14120d2ed: imul r14, r9
    r14 = t235;

    // 0x14120d2f1: xor r14, rdi
    r14 = t236;

    // 0x14120d304: sete r9b
    r9 = t237;

    // 0x14120d308: and r9d, esi
    r9 = t238;

    // 0x14120d30b: mov r14, r9
    r14 = v8391;

    // 0x14120d318: mov r9, r15
    r9 = v8052;

    // 0x14120d31b: xor r9, rsi
    r9 = t239;

    // 0x14120d31e: imul r9, rsi
    r9 = t240;

    // 0x14120d322: mov rcx, r9
    rcx = v8411;

    // 0x14120d325: shr rcx, 0x3c
    rcx = t241;

    // 0x14120d329: mov r10, r9
    r10 = v8411;

    // 0x14120d32c: shr r10, 0x20
    r10 = t242;

    // 0x14120d330: shr r10, cl
    r10 = t243;

    // 0x14120d339: mov r8, r14
    r8 = v8447;

    // 0x14120d340: xor r10, r9
    r10 = t244;

    // 0x14120d343: imul r10, rsi
    r10 = t245;

    // 0x14120d347: xor r10, rdi
    r10 = t246;

    // 0x14120d358: mov r14, r10
    r14 = v8502;

    // 0x14120d362: add r12, rax
    r12 = v8005;

    // 0x14120d365: sub r13, r12
    r13 = t247;

    // 0x14120d368: mov rbx, r12
    rbx = v8519;

    // 0x14120d379: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3917;

    // 0x14120d37d: mov r9, rsi
    r9 = v8550;

    // 0x14120d387: mov rcx, r9
    rcx = v8561;

    // 0x14120d38e: mov rdi, r9
    rdi = v8561;

    // 0x14120d3a2: add r12, r13
    r12 = t248;

    // 0x14120d3b6: mov rdx, rsi
    rdx = v8550;

    // 0x14120d3c0: mov rcx, rdx
    rcx = v8622;

    // 0x14120d3c7: mov r10, rdx
    r10 = v8622;

    // 0x14120d3d8: add r12, r14
    r12 = t249;

    // 0x14120d405: mov r10, rsi
    r10 = v8550;

    // 0x14120d40f: mov rcx, r10
    rcx = v8721;

    // 0x14120d416: mov r14, r10
    r14 = v8721;

    // 0x14120d44d: mov r14, rsi
    r14 = v8550;

    // 0x14120d457: mov rcx, r14
    rcx = v8808;

    // 0x14120d45e: mov r13, r14
    r13 = v8808;

    // 0x14120d498: mov r8, rax
    r8 = v8905;

    // 0x14120d4a5: mov rdx, rsi
    rdx = v8550;

    // 0x14120d4af: mov rcx, rdx
    rcx = v8920;

    // 0x14120d4b6: mov rsi, rdx
    rsi = v8920;

    // 0x14120d4d1: lea r15, [rbx + r12]
    r15 = v8535;

    // 0x14120d4d5: mov rax, rsi
    rax = v8960;

    // 0x14120d4d8: sub rax, r15
    rax = t250;

    // 0x14120d4e5: add rdi, rax
    rdi = t251;

    // 0x14120d4e8: mov r9, qword ptr [rbp - 0x18]
    r9 = v2874;

    // 0x14120d4fd: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4708;

    // 0x14120d501: mov rdx, rbx
    rdx = v9022;

    // 0x14120d504: xor rdx, rax
    rdx = v9020;

    // 0x14120d50b: mov rcx, rdx
    rcx = v9033;

    // 0x14120d512: mov r14, rdx
    r14 = v9033;

    // 0x14120d51c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4683;

    // 0x14120d520: and sil, r9b
    rsi = t252;

    // 0x14120d534: mov r10, rbx
    r10 = v9022;

    // 0x14120d537: xor r10, rax
    r10 = v9082;

    // 0x14120d53e: mov rcx, r10
    rcx = v9093;

    // 0x14120d545: mov rdx, r10
    rdx = v9093;

    // 0x14120d54c: shr rdx, cl
    rdx = v9108;

    // 0x14120d55e: add r15, rdi
    r15 = v8978;

    // 0x14120d56b: sub rsi, r15
    rsi = t253;

    // 0x14120d589: mov rax, qword ptr [r11 + r8]
    rax = t203;

    // 0x14120d5a2: mov r14, rbx
    r14 = v9022;

    // 0x14120d5a5: xor r14, r10
    r14 = v9195;

    // 0x14120d5ac: mov rcx, r14
    rcx = v9206;

    // 0x14120d5b3: mov r13, r14
    r13 = v9206;

    // 0x14120d5bd: mov rcx, qword ptr [rbp - 8]
    rcx = v8160;

    // 0x14120d5ea: mov rax, rbx
    rax = v9022;

    // 0x14120d5ed: xor rax, r14
    rax = v9274;

    // 0x14120d5f4: mov rcx, rax
    rcx = v9285;

    // 0x14120d5fb: mov r13, rax
    r13 = v9285;

    // 0x14120d623: mov r13, r9
    r13 = v9137;

    // 0x14120d63f: mov r11, rbx
    r11 = v9022;

    // 0x14120d642: xor r11, rax
    r11 = v9378;

    // 0x14120d649: mov rcx, r11
    rcx = v9389;

    // 0x14120d650: mov r9, r11
    r9 = v9389;

    // 0x14120d668: mov rax, r9
    rax = v9429;

    // 0x14120d66b: sub rax, qword ptr [rbp - 0x70]
    rax = t254;

    // 0x14120d66f: sub rax, r12
    rax = v9449;

    // 0x14120d672: sub rax, rdi
    rax = v9457;

    // 0x14120d675: sub rax, rsi
    rax = v9465;

    // 0x14120d682: add rcx, rax
    rcx = t255;

    // 0x14120d685: add r15, qword ptr [rbp - 0xc0]
    r15 = t256;

    // 0x14120d68c: add r15, rsi
    r15 = v9491;

    // 0x14120d697: add r15, rcx
    r15 = v9499;

    // 0x14120d69e: mov rax, qword ptr [rbp - 0x68]
    rax = v3586;

    // 0x14120d6a2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3891;

    // 0x14120d6a9: sub rcx, rax
    rcx = t257;

    // 0x14120d6ac: mov r8, r13
    r8 = v9351;

    // 0x14120d6af: or r8, r14
    r8 = v9371;

    // 0x14120d6b2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7988;

    // 0x14120d6b6: mov rdx, rsi
    rdx = v9562;

    // 0x14120d6b9: mov r9, qword ptr [rbp - 0x30]
    r9 = v9002;

    // 0x14120d6bd: or rdx, r9
    rdx = v9566;

    // 0x14120d6c0: mov r15, qword ptr [rbp - 0x48]
    r15 = v8175;

    // 0x14120d6c4: or rdx, r15
    rdx = v9575;

    // 0x14120d6c7: or rdx, r8
    rdx = v9555;

    // 0x14120d6ca: mov r11, qword ptr [rbp - 0x28]
    r11 = v8447;

    // 0x14120d6ce: or rdx, r11
    rdx = v9591;

    // 0x14120d6d5: add rdx, rax
    rdx = v9541;

    // 0x14120d6dc: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3904;

    // 0x14120d6e3: sub rbx, rdx
    rbx = t258;

    // 0x14120d6e6: mov rax, rsi
    rax = v9562;

    // 0x14120d6e9: mov r14, rsi
    r14 = v9562;

    // 0x14120d6f0: mov rdi, rbx
    rdi = v9625;

    // 0x14120d6f3: lea rcx, [rax + rdx]
    rcx = v9623;

    // 0x14120d6f7: mov rsi, rdx
    rsi = v9623;

    // 0x14120d6fa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8052;

    // 0x14120d701: sub rdx, rcx
    rdx = t259;

    // 0x14120d704: mov r12, r11
    r12 = v9591;

    // 0x14120d707: mov rbx, r11
    rbx = v9591;

    // 0x14120d70a: or r12, r15
    r12 = v9575;

    // 0x14120d71b: imul rdx, rsi
    rdx = t260;

    // 0x14120d71f: add rax, r12
    rax = v9668;

    // 0x14120d722: sub rdx, rax
    rdx = v9674;

    // 0x14120d725: sub rdi, rax
    rdi = v9641;

    // 0x14120d728: add r12, rcx
    r12 = v9643;

    // 0x14120d72f: sub rdi, rdx
    rdi = v9694;

    // 0x14120d732: add r12, rdx
    r12 = v9702;

    // 0x14120d739: add r12, rdi
    r12 = v9722;

    // 0x14120d740: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3553;

    // 0x14120d747: mov rax, rsi
    rax = v9753;

    // 0x14120d74a: imul rax, qword ptr [rbp - 0x38]
    rax = t261;

    // 0x14120d759: imul rcx, rax
    rcx = t262;

    // 0x14120d767: imul rdx, rax
    rdx = t263;

    // 0x14120d76b: add rcx, rsi
    rcx = t264;

    // 0x14120d76e: sub rdx, rsi
    rdx = t265;

    // 0x14120d77b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2887;

    // 0x14120d77f: add r11, rdi
    r11 = v9789;

    // 0x14120d782: add r11, rdx
    r11 = t266;

    // 0x14120d793: mov r10, qword ptr [rbp - 0x20]
    r10 = v2805;

    // 0x14120d79a: add rax, rdx
    rax = t267;

    // 0x14120d79d: sub rax, r11
    rax = v9824;

    // 0x14120d7aa: add rsi, rax
    rsi = t268;

    // 0x14120d7b7: imul r14, qword ptr [rbp - 0xd0]
    r14 = t269;

    // 0x14120d7cd: add r14, rdx
    r14 = t270;

    // 0x14120d7d0: add rax, rdx
    rax = v9781;

    // 0x14120d7d3: add rcx, r11
    rcx = v9773;

    // 0x14120d7d6: sub r14, r11
    r14 = v9862;

    // 0x14120d7d9: sub rax, r11
    rax = v9870;

    // 0x14120d7dc: mov rdx, rsi
    rdx = v9842;

    // 0x14120d7e3: add rcx, rdx
    rcx = v9878;

    // 0x14120d7e6: sub r14, rdx
    r14 = v9886;

    // 0x14120d7e9: sub rax, rdx
    rax = v9894;

    // 0x14120d7ec: sub rsi, rdx
    rsi = v9842;

    // 0x14120d7ef: mov rdx, r14
    rdx = v9916;

    // 0x14120d7f6: sub rax, rdx
    rax = v9924;

    // 0x14120d7fd: sub rsi, rdx
    rsi = v9932;

    // 0x14120d800: add rdx, rax
    rdx = v9954;

    // 0x14120d803: sub rsi, rax
    rsi = v9958;

    // 0x14120d806: add rcx, rdx
    rcx = v9908;

    // 0x14120d809: sub r14, rdx
    r14 = v9916;

    // 0x14120d814: add rcx, rsi
    rcx = v9982;

    // 0x14120d817: sub r14, rsi
    r14 = v9990;

    // 0x14120d81a: mov r12, qword ptr [rbp - 8]
    r12 = v9371;

    // 0x14120d822: add r14, rcx
    r14 = v10013;

    // 0x14120d825: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8784;

    // 0x14120d833: mov rax, qword ptr [rbp - 0xf0]
    rax = v8697;

    // 0x14120d83d: or rax, qword ptr [rbp - 0x158]
    rax = v10054;

    // 0x14120d844: or rax, r8
    rax = v10061;

    // 0x14120d847: mov rcx, rax
    rcx = v10068;

    // 0x14120d854: imul rax, rcx
    rax = v10077;

    // 0x14120d865: imul rcx, qword ptr [rbp - 0x140]
    rcx = v3930;

    // 0x14120d871: mov rax, r15
    rax = v9575;

    // 0x14120d874: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3943;

    // 0x14120d89b: add rax, rsi
    rax = v10110;

    // 0x14120d8b0: add r11, rcx
    r11 = v10118;

    // 0x14120d8b3: add rsi, rcx
    rsi = v10118;

    // 0x14120d8b6: mov rcx, rbx
    rcx = v9659;

    // 0x14120d8bd: sub rsi, rcx
    rsi = v10154;

    // 0x14120d8c0: or r13, r9
    r13 = v9566;

    // 0x14120d8c7: add rax, rcx
    rax = v10164;

    // 0x14120d8ca: sub r11, rcx
    r11 = v10146;

    // 0x14120d8cd: add rax, r13
    rax = v10183;

    // 0x14120d8d0: sub r11, r13
    r11 = v10195;

    // 0x14120d8d7: add r11, rax
    r11 = v10203;

    // 0x14120d8da: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4821;

    // 0x14120d8e1: add rdx, rdx
    rdx = v10231;

    // 0x14120d8e4: mov r12, qword ptr [rbp - 0x118]
    r12 = v4838;

    // 0x14120d8eb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4836;

    // 0x14120d8f6: mov rcx, rax
    rcx = v10245;

    // 0x14120d8f9: sub rcx, rdx
    rcx = v10247;

    // 0x14120d91b: or rcx, rdx
    rcx = v10290;

    // 0x14120d936: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6512;

    // 0x14120d93a: mov rsi, rdi
    rsi = v10321;

    // 0x14120d93d: xor rsi, rax
    rsi = v10319;

    // 0x14120d944: mov rcx, rsi
    rcx = v10332;

    // 0x14120d94b: mov r8, rsi
    r8 = v10332;

    // 0x14120d965: xor rdi, r9
    rdi = v10372;

    // 0x14120d96c: mov rcx, rdi
    rcx = v10381;

    // 0x14120d973: mov rsi, rdi
    rsi = v10381;

    // 0x14120d99d: mov r8, qword ptr [rbp - 0x138]
    r8 = v4740;

    // 0x14120d9b1: mov r10, r8
    r10 = v10493;

    // 0x14120d9ba: mov r10, qword ptr [rbp - 0x150]
    r10 = v3956;

    // 0x14120d9c1: sub rdx, r10
    rdx = v10315;

    // 0x14120d9c4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7988;

    // 0x14120da11: add rax, rax
    rax = v10663;

    // 0x14120da14: mov rsi, rcx
    rsi = v10661;

    // 0x14120da17: sub rsi, rax
    rsi = v10678;

    // 0x14120da39: or rsi, rax
    rsi = v10730;

    // 0x14120da5c: sub r15, rbx
    r15 = v10746;

    // 0x14120da64: sub rax, rbx
    rax = v10752;

    // 0x14120da67: add rbx, r15
    rbx = v10766;

    // 0x14120da6a: sub rax, r15
    rax = v10770;

    // 0x14120da6d: add r15, rdx
    r15 = v10524;

    // 0x14120da9a: sub rdx, r15
    rdx = v10804;

    // 0x14120da9d: sub rsi, r15
    rsi = v10810;

    // 0x14120daa0: sub rcx, r15
    rcx = v10816;

    // 0x14120daa8: add rbx, rax
    rbx = v10844;

    // 0x14120daab: sub rdx, rax
    rdx = v10820;

    // 0x14120daae: sub rsi, rax
    rsi = v10828;

    // 0x14120dab1: sub rcx, rax
    rcx = v10836;

    // 0x14120dab9: add rbx, rdx
    rbx = v10880;

    // 0x14120dabc: sub rsi, rdx
    rsi = v10864;

    // 0x14120dabf: sub rcx, rdx
    rcx = v10872;

    // 0x14120dac7: add rbx, rsi
    rbx = v10908;

    // 0x14120daca: sub rcx, rsi
    rcx = v10900;

    // 0x14120dad2: add rcx, rbx
    rcx = v10912;

    // 0x14120dad5: mov rax, qword ptr [rbp - 0x20]
    rax = v2805;

    // 0x14120dadd: mov rdx, rax
    rdx = v10949;

    // 0x14120dae0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3969;

    // 0x14120dae7: and rax, 0xffffffffffffff00
    rax = t271;

    // 0x14120daf0: or rdx, rax
    rdx = t272;

    // 0x14120dafd: imul rsi, qword ptr [rbp - 0x88]
    rsi = t273;

    // 0x14120db05: mov r8, rdx
    r8 = v10970;

    // 0x14120db08: imul r8, qword ptr [rbp - 0x38]
    r8 = t274;

    // 0x14120db17: imul rax, r8
    rax = t275;

    // 0x14120db25: imul r15, r8
    r15 = t276;

    // 0x14120db29: add rax, rdx
    rax = t277;

    // 0x14120db2c: sub r15, rdx
    r15 = t278;

    // 0x14120db2f: add rsi, r15
    rsi = t279;

    // 0x14120db36: add rax, rsi
    rax = v11001;

    // 0x14120db39: sub r15, rsi
    r15 = v11009;

    // 0x14120db43: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7165;

    // 0x14120db4a: lea ebx, [rdx + r9]
    rbx = t280;

    // 0x14120db4e: add ebx, 0x330dab04
    rbx = t281;

    // 0x14120db66: and ebx, esi
    rbx = t282;

    // 0x14120db81: seta sil
    rsi = t283;

    // 0x14120db85: mov edi, dword ptr [rbp - 0xa0]
    rdi = t170;

    // 0x14120db8b: add edi, esi
    rdi = t284;

    // 0x14120db8d: add r9d, edi
    r9 = t285;

    // 0x14120db90: and r10d, r9d
    r10 = t286;

    // 0x14120db93: shl r9d, 0xb
    r9 = t287;

    // 0x14120db97: or r9d, ebx
    r9 = t288;

    // 0x14120db9d: add edx, dword ptr [rbp - 0x98]
    rdx = t289;

    // 0x14120dbb4: mov r10, qword ptr [rbp - 0x70]
    r10 = v9522;

    // 0x14120dbb8: lea r10, [rbx + r10 + 0x43c95]
    r10 = t290;

    // 0x14120dbc4: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14120dbcf: mov r10, qword ptr [rbp - 0x68]
    r10 = v9604;

    // 0x14120dbd8: mov r10, qword ptr [rbp - 0x60]
    r10 = v9734;

    // 0x14120dbe9: mov r10, qword ptr [rbp - 0x50]
    r10 = v10093;

    // 0x14120dc05: mov r10, r12
    r10 = v11216;

    // 0x14120dc08: seta r8b
    r8 = t291;

    // 0x14120dc14: sete cl
    rcx = t292;

    // 0x14120dc17: and ecx, esi
    rcx = t293;

    // 0x14120dc19: or ecx, r8d
    rcx = t294;

    // 0x14120dc1c: add ecx, edx
    rcx = t295;

    // 0x14120dc23: and r9d, edx
    r9 = t296;

    // 0x14120dc26: shl ecx, 0x16
    rcx = t297;

    // 0x14120dc29: or r9d, ecx
    r9 = t298;

    // 0x14120dc36: imul rcx, r9
    rcx = t299;

    // 0x14120dc44: imul rdx, r9
    rdx = t300;

    // 0x14120dc52: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3969;

    // 0x14120dc59: imul rsi, r8
    rsi = t301;

    // 0x14120dc67: imul rdi, r8
    rdi = t302;

    // 0x14120dc75: imul r9, r8
    r9 = t303;

    // 0x14120dc79: add rcx, r15
    rcx = t304;

    // 0x14120dc7c: add rdx, r15
    rdx = t305;

    // 0x14120dc7f: add rsi, r15
    rsi = t306;

    // 0x14120dc82: add rdi, r15
    rdi = t307;

    // 0x14120dc85: add r9, r15
    r9 = t308;

    // 0x14120dc88: mov r8, qword ptr [rbp - 0x48]
    r8 = v8175;

    // 0x14120dc90: add rax, rcx
    rax = v11029;

    // 0x14120dc93: sub rdx, rcx
    rdx = v11412;

    // 0x14120dc96: sub rsi, rcx
    rsi = v11420;

    // 0x14120dc99: sub rdi, rcx
    rdi = v11428;

    // 0x14120dc9c: sub r9, rcx
    r9 = v11436;

    // 0x14120dc9f: mov r12, qword ptr [rbp - 0x28]
    r12 = v8447;

    // 0x14120dca7: add rax, rdx
    rax = v11450;

    // 0x14120dcaa: sub rsi, rdx
    rsi = v11466;

    // 0x14120dcad: sub rdi, rdx
    rdi = v11474;

    // 0x14120dcb0: sub r9, rdx
    r9 = v11482;

    // 0x14120dcb8: add rax, rsi
    rax = v11496;

    // 0x14120dcbb: sub rdi, rsi
    rdi = v11512;

    // 0x14120dcbe: sub r9, rsi
    r9 = v11520;

    // 0x14120dcc6: add rax, rdi
    rax = v11532;

    // 0x14120dcc9: sub r9, rdi
    r9 = v11548;

    // 0x14120dcd1: add r9, rax
    r9 = v11560;

    // 0x14120dce5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7917;

    // 0x14120dce9: sub rax, rcx
    rax = t309;

    // 0x14120dcec: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7988;

    // 0x14120dcf4: add rax, rcx
    rax = v11601;

    // 0x14120dd01: imul rcx, qword ptr [rbp - 0x38]
    rcx = t310;

    // 0x14120dd06: add rbx, rcx
    rbx = t311;

    // 0x14120dd0d: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3878;

    // 0x14120dd14: lea r9, [rax + r13]
    r9 = t312;

    // 0x14120dd22: sub rdi, r9
    rdi = t313;

    // 0x14120dd25: sub rcx, rbx
    rcx = v11627;

    // 0x14120dd32: lea r10, [rcx + rsi]
    r10 = t314;

    // 0x14120dd3e: mov r15, qword ptr [rbp - 0x78]
    r15 = v7946;

    // 0x14120dd42: mov r11, r15
    r11 = v11677;

    // 0x14120dd45: sub r11, rax
    r11 = t315;

    // 0x14120dd48: sub r11, r8
    r11 = v11681;

    // 0x14120dd55: add r14, r11
    r14 = t316;

    // 0x14120dd58: add r14, qword ptr [rbp - 0x100]
    r14 = t317;

    // 0x14120dd63: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8960;

    // 0x14120dd6a: sub rdx, rax
    rdx = t318;

    // 0x14120dd6d: sub rdx, r8
    rdx = v11721;

    // 0x14120dd70: sub rdx, r14
    rdx = v11729;

    // 0x14120dd7d: add r11, rdx
    r11 = t319;

    // 0x14120dd80: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9429;

    // 0x14120dd84: sub rdx, rax
    rdx = t320;

    // 0x14120dd87: sub rdx, r8
    rdx = v11757;

    // 0x14120dd8e: sub rdx, r14
    rdx = v11765;

    // 0x14120dd91: mov r12, qword ptr [rbp - 0x30]
    r12 = v9002;

    // 0x14120dd99: sub rdi, rax
    rdi = v11649;

    // 0x14120dd9c: sub rdi, r11
    rdi = v11789;

    // 0x14120dd9f: mov r14, qword ptr [rbp - 0x18]
    r14 = v9351;

    // 0x14120dda7: sub rdx, r11
    rdx = v11775;

    // 0x14120ddaa: sub rdx, rdi
    rdx = v11811;

    // 0x14120ddb7: add r8, rdx
    r8 = t321;

    // 0x14120ddba: add rax, r9
    rax = v11645;

    // 0x14120ddbd: add rax, r11
    rax = v11837;

    // 0x14120ddc0: add rax, rdi
    rax = v11845;

    // 0x14120ddcd: add rdi, rax
    rdi = t322;

    // 0x14120ddd0: mov r9, qword ptr [rbp - 8]
    r9 = v9371;

    // 0x14120ddd8: add rdi, r8
    rdi = v11863;

    // 0x14120dddb: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x14120de2c: add rdi, rax
    rdi = v11944;

    // 0x14120de36: sub rcx, r10
    rcx = v11657;

    // 0x14120de43: lea rdi, [rcx + rax]
    rdi = t323;

    // 0x14120de4c: sub rcx, rdi
    rcx = v11975;

    // 0x14120de59: add r8, rcx
    r8 = t324;

    // 0x14120de60: sub rcx, r8
    rcx = v11991;

    // 0x14120de63: add rsi, rcx
    rsi = t325;

    // 0x14120de6a: sub rcx, rsi
    rcx = v12013;

    // 0x14120de6d: add rcx, rax
    rcx = t326;

    // 0x14120de74: add rbx, qword ptr [rbp - 0x160]
    rbx = v3859;

    // 0x14120de7b: add rbx, r10
    rbx = v12053;

    // 0x14120de7e: add rbx, rdi
    rbx = v12061;

    // 0x14120de81: add rbx, r8
    rbx = v12069;

    // 0x14120de84: add rbx, rsi
    rbx = v12077;

    // 0x14120de87: add rbx, rcx
    rbx = v12085;

    // 0x14120de94: add rax, rbx
    rax = t327;

    // 0x14120de97: add rax, qword ptr [rbp - 0x20]
    rax = t328;

    // 0x14120de9b: mov r12, r11
    r12 = v11885;

    // 0x14120dea5: pop rbp
    rbp = v2057;

    // 0x140436d19: mov rsp, r12
    rsp = v12119;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11229;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11242;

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
    rax = v10035;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11266;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10223;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10932;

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
    rdx = v11580;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140436d29: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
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
    *(uint8_t*)0x7fff001fee77 = t336;
    *(uint8_t*)0x7fff001fee76 = t337;
    *(uint8_t*)0x7fff001fee75 = t338;
    *(uint8_t*)0x7fff001fee74 = t339;
    *(uint8_t*)0x7fff001fee73 = t340;
    *(uint8_t*)0x7fff001fee72 = t341;
    *(uint8_t*)0x7fff001fee71 = t342;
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
    *(uint8_t*)0x7fff001fee97 = t343;
    *(uint8_t*)0x7fff001fee96 = t344;
    *(uint8_t*)0x7fff001fee95 = t345;
    *(uint8_t*)0x7fff001fee94 = t346;
    *(uint8_t*)0x7fff001fee93 = t347;
    *(uint8_t*)0x7fff001fee92 = t348;
    *(uint8_t*)0x7fff001fee91 = t349;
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
    *(uint8_t*)0x7fff001feecf = t350;
    *(uint8_t*)0x7fff001feece = t351;
    *(uint8_t*)0x7fff001feecd = t352;
    *(uint8_t*)0x7fff001feecc = t353;
    *(uint8_t*)0x7fff001feecb = t354;
    *(uint8_t*)0x7fff001feeca = t355;
    *(uint8_t*)0x7fff001feec9 = t356;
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
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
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
    *(uint8_t*)0x7fff001fef2f = t364;
    *(uint8_t*)0x7fff001fef2e = t365;
    *(uint8_t*)0x7fff001fef2d = t366;
    *(uint8_t*)0x7fff001fef2c = t367;
    *(uint8_t*)0x7fff001fef2b = t368;
    *(uint8_t*)0x7fff001fef2a = t369;
    *(uint8_t*)0x7fff001fef29 = t370;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t371;
    *(uint8_t*)0x7fff001fef3e = t372;
    *(uint8_t*)0x7fff001fef3d = t373;
    *(uint8_t*)0x7fff001fef3c = t374;
    *(uint8_t*)0x7fff001fef3b = t375;
    *(uint8_t*)0x7fff001fef3a = t376;
    *(uint8_t*)0x7fff001fef39 = t377;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t378;
    *(uint8_t*)0x7fff001fef46 = t379;
    *(uint8_t*)0x7fff001fef45 = t380;
    *(uint8_t*)0x7fff001fef44 = t381;
    *(uint8_t*)0x7fff001fef43 = t382;
    *(uint8_t*)0x7fff001fef42 = t383;
    *(uint8_t*)0x7fff001fef41 = t384;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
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
    *(uint8_t*)0x7fff001fef97 = t392;
    *(uint8_t*)0x7fff001fef96 = t393;
    *(uint8_t*)0x7fff001fef95 = t394;
    *(uint8_t*)0x7fff001fef94 = t395;
    *(uint8_t*)0x7fff001fef93 = t396;
    *(uint8_t*)0x7fff001fef92 = t397;
    *(uint8_t*)0x7fff001fef91 = t398;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t399;
    *(uint8_t*)0x7fff001fef9e = t400;
    *(uint8_t*)0x7fff001fef9d = t401;
    *(uint8_t*)0x7fff001fef9c = t402;
    *(uint8_t*)0x7fff001fef9b = t403;
    *(uint8_t*)0x7fff001fef9a = t404;
    *(uint8_t*)0x7fff001fef99 = t405;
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
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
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

    // 0x1403fd961: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411a7346: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411a7357: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14120c334: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14120c347: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x14120c353: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14120c370: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdb4f40770e9767f7;

    // 0x14120c376: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2844;

    // 0x14120c389: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdb4f40770e9767f8;

    // 0x14120c38f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2874;

    // 0x14120c3bf: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2929;

    // 0x14120c3c8: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2887;

    // 0x14120c3fc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3010;

    // 0x14120c42b: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14120c461: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120c46a: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120c4c3: cmp qword ptr [rbp - 0x38], r11
    *(bytes<0>*)<sym> = v3010;

    // 0x14120c4cb: cmp rdi, r11
    *(bytes<0>*)<sym> = v3054;

    // 0x14120c4d9: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120c4e2: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120c50d: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120c56b: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x27;
    *(uint8_t*)0x7fff001fed06 = 0x3a;
    *(uint8_t*)0x7fff001fed05 = 0x66;
    *(uint8_t*)0x7fff001fed04 = 0xe6;
    *(uint8_t*)0x7fff001fed03 = 0x2b;
    *(uint8_t*)0x7fff001fed02 = 0x2f;
    *(uint8_t*)0x7fff001fed01 = 0xa2;
    *(uint64_t*)0x7fff001fed00 = v3553;

    // 0x14120c5ce: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t413;
    *(uint8_t*)0x7fff001fedce = t414;
    *(uint8_t*)0x7fff001fedcd = t415;
    *(uint8_t*)0x7fff001fedcc = t416;
    *(uint8_t*)0x7fff001fedcb = t417;
    *(uint8_t*)0x7fff001fedca = t418;
    *(uint8_t*)0x7fff001fedc9 = t419;
    *(uint64_t*)0x7fff001fedc8 = v3586;

    // 0x14120c5f4: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t420;
    *(uint8_t*)0x7fff001fee0e = t421;
    *(uint8_t*)0x7fff001fee0d = t422;
    *(uint8_t*)0x7fff001fee0c = t423;
    *(uint8_t*)0x7fff001fee0b = t424;
    *(uint8_t*)0x7fff001fee0a = t425;
    *(uint8_t*)0x7fff001fee09 = t426;
    *(uint64_t*)0x7fff001fee08 = v3644;

    // 0x14120c646: cmp rdi, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x14120c651: and edx, eax
    *(bytes<0>*)<sym> = t428;

    // 0x14120c653: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t429;
    *(uint8_t*)0x7fff001fedfe = t430;
    *(uint8_t*)0x7fff001fedfd = t431;
    *(uint8_t*)0x7fff001fedfc = t432;
    *(uint8_t*)0x7fff001fedfb = t433;
    *(uint8_t*)0x7fff001fedfa = t434;
    *(uint8_t*)0x7fff001fedf9 = t435;
    *(uint64_t*)0x7fff001fedf8 = v3835;

    // 0x14120c66c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t436;
    *(uint8_t*)0x7fff001fecd6 = t437;
    *(uint8_t*)0x7fff001fecd5 = t438;
    *(uint8_t*)0x7fff001fecd4 = t439;
    *(uint8_t*)0x7fff001fecd3 = t440;
    *(uint8_t*)0x7fff001fecd2 = t441;
    *(uint8_t*)0x7fff001fecd1 = t442;
    *(uint64_t*)0x7fff001fecd0 = v3859;

    // 0x14120c676: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x1c;
    *(uint8_t*)0x7fff001fed76 = 0x32;
    *(uint8_t*)0x7fff001fed75 = 0xed;
    *(uint8_t*)0x7fff001fed74 = 0xfb;
    *(uint8_t*)0x7fff001fed73 = 0x5;
    *(uint8_t*)0x7fff001fed72 = 0xfb;
    *(uint8_t*)0x7fff001fed71 = 0x81;
    *(uint64_t*)0x7fff001fed70 = v3878;

    // 0x14120c681: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t443;
    *(uint8_t*)0x7fff001fed16 = t444;
    *(uint8_t*)0x7fff001fed15 = t445;
    *(uint8_t*)0x7fff001fed14 = t446;
    *(uint8_t*)0x7fff001fed13 = t447;
    *(uint8_t*)0x7fff001fed12 = t448;
    *(uint8_t*)0x7fff001fed11 = t449;
    *(uint64_t*)0x7fff001fed10 = v3891;

    // 0x14120c68c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t450;
    *(uint8_t*)0x7fff001fed0e = t451;
    *(uint8_t*)0x7fff001fed0d = t452;
    *(uint8_t*)0x7fff001fed0c = t453;
    *(uint8_t*)0x7fff001fed0b = t454;
    *(uint8_t*)0x7fff001fed0a = t455;
    *(uint8_t*)0x7fff001fed09 = t456;
    *(uint64_t*)0x7fff001fed08 = v3904;

    // 0x14120c697: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3917;

    // 0x14120c6a2: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t457;
    *(uint8_t*)0x7fff001fecf6 = t458;
    *(uint8_t*)0x7fff001fecf5 = t459;
    *(uint8_t*)0x7fff001fecf4 = t460;
    *(uint8_t*)0x7fff001fecf3 = t461;
    *(uint8_t*)0x7fff001fecf2 = t462;
    *(uint8_t*)0x7fff001fecf1 = t463;
    *(uint64_t*)0x7fff001fecf0 = v3930;

    // 0x14120c6b0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3943;

    // 0x14120c6be: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3956;

    // 0x14120c6cc: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t464;
    *(uint8_t*)0x7fff001fed7e = t465;
    *(uint8_t*)0x7fff001fed7d = t466;
    *(uint8_t*)0x7fff001fed7c = t467;
    *(uint8_t*)0x7fff001fed7b = t468;
    *(uint8_t*)0x7fff001fed7a = t469;
    *(uint8_t*)0x7fff001fed79 = t470;
    *(uint64_t*)0x7fff001fed78 = v3969;

    // 0x14120c6e1: mov qword ptr [rax + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x27;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0xe6;
    *(uint8_t*)0x7fff001ff00b = 0x2b;
    *(uint8_t*)0x7fff001ff00a = 0x2f;
    *(uint8_t*)0x7fff001ff009 = 0xa2;
    *(uint64_t*)0x7fff001ff008 = v3553;

    // 0x14120c707: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4015;

    // 0x14120c711: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4003;

    // 0x14120c728: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4056;

    // 0x14120c743: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4088;

    // 0x14120c765: mov ecx, r15d
    *(bytes<0>*)<sym> = t471;

    // 0x14120c7d3: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t472;
    *(uint8_t*)0x7fff001fed96 = t473;
    *(uint8_t*)0x7fff001fed95 = t474;
    *(uint8_t*)0x7fff001fed94 = t475;
    *(uint8_t*)0x7fff001fed93 = t476;
    *(uint8_t*)0x7fff001fed92 = t477;
    *(uint8_t*)0x7fff001fed91 = t478;
    *(uint64_t*)0x7fff001fed90 = v4138;

    // 0x14120c869: mov esi, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x14120c86c: shr esi, 0x16
    *(bytes<0>*)<sym> = t480;

    // 0x14120c86f: mov edi, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x14120c872: not edi
    *(bytes<0>*)<sym> = t481;

    // 0x14120c877: test edi, 0x7ff
    *(bytes<0>*)<sym> = t482;

    // 0x14120c881: mov edi, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x14120c884: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t483;
    *(uint8_t*)0x7fff001fed9e = t484;
    *(uint8_t*)0x7fff001fed9d = t485;
    *(uint8_t*)0x7fff001fed9c = t486;
    *(uint8_t*)0x7fff001fed9b = t476;
    *(uint8_t*)0x7fff001fed9a = t477;
    *(uint8_t*)0x7fff001fed99 = t478;
    *(uint64_t*)0x7fff001fed98 = v4127;

    // 0x14120c88b: shr edi, 0xb
    *(bytes<0>*)<sym> = t487;

    // 0x14120c88e: add edi, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x14120c894: test edi, 0x7ff
    *(bytes<0>*)<sym> = t489;

    // 0x14120c89e: and r9d, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x14120c8a7: add edi, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x14120c8b0: and edi, r10d
    *(bytes<0>*)<sym> = t492;

    // 0x14120c8b6: cmp edi, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x14120c8bd: or r10d, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x14120c8c0: add esi, r10d
    *(bytes<0>*)<sym> = t495;

    // 0x14120c8c3: dec esi
    *(bytes<0>*)<sym> = t496;

    // 0x14120c8c5: shr esi, 9
    *(bytes<0>*)<sym> = t497;

    // 0x14120c8c8: and esi, 1
    *(bytes<0>*)<sym> = t498;

    // 0x14120c8cb: mov edi, r15d
    *(bytes<0>*)<sym> = t471;

    // 0x14120c8ce: shr edi, 0x1f
    *(bytes<0>*)<sym> = t499;

    // 0x14120c8ff: movzx eax, bl
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x14120c902: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t502;
    *(uint8_t*)0x7fff001fee26 = t503;
    *(uint8_t*)0x7fff001fee25 = t504;
    *(uint8_t*)0x7fff001fee24 = t505;
    *(uint8_t*)0x7fff001fee23 = t506;
    *(uint8_t*)0x7fff001fee22 = t507;
    *(uint8_t*)0x7fff001fee21 = t508;
    *(uint64_t*)0x7fff001fee20 = v4683;

    // 0x14120c911: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4708;

    // 0x14120c919: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4721;

    // 0x14120c929: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4740;

    // 0x14120c933: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe3;

    // 0x14120c93b: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x14120c97b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4838;

    // 0x14120c98b: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4836;

    // 0x14120c9a9: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4821;

    // 0x14120c9b6: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120c9bf: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120c9f5: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120ca03: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120ca15: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120ca23: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120ca9a: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x195;

    // 0x14120cac6: cmp ax, di
    *(bytes<0>*)<sym> = 0x1f1;

    // 0x14120caea: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5461;

    // 0x14120cb17: cmp di, bx
    *(bytes<0>*)<sym> = 0xfe6b;

    // 0x14120cb27: cmp r14w, di
    *(bytes<0>*)<sym> = 0xfe0f;

    // 0x14120cb3f: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xfffff9f1;

    // 0x14120cb73: cmp si, bx
    *(bytes<0>*)<sym> = 0xfee0;

    // 0x14120cb8c: cmp si, di
    *(bytes<0>*)<sym> = 0xfe9e;

    // 0x14120cb98: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x69e;

    // 0x14120cc09: cmp r11w, di
    *(bytes<0>*)<sym> = 0xfa93;

    // 0x14120cc21: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120cc3b: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x146;

    // 0x14120cc45: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120cc8d: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x23d;

    // 0x14120ccc1: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xbc;

    // 0x14120cccb: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0xbc;

    // 0x14120cd0f: cmp dx, si
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x14120cd22: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120cd49: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v6456;

    // 0x14120cd84: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6512;

    // 0x14120cdd9: cmp rdx, r8
    *(bytes<0>*)<sym> = t509;

    // 0x14120cddc: adc edi, 0
    *(bytes<0>*)<sym> = t510;

    // 0x14120ce21: shl r9d, 3
    *(bytes<0>*)<sym> = t511;

    // 0x14120ce25: lea r8d, [r9 - 1]
    *(bytes<0>*)<sym> = t512;

    // 0x14120ce2d: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = t513;

    // 0x14120ce38: cmp r8b, r9b
    *(bytes<0>*)<sym> = t514;

    // 0x14120ce44: shr eax, cl
    *(bytes<0>*)<sym> = t515;

    // 0x14120ce4a: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t516;

    // 0x14120ce51: lea r10d, [rcx + rcx]
    *(bytes<0>*)<sym> = t517;

    // 0x14120ce69: cmp r9b, dil
    *(bytes<0>*)<sym> = t518;

    // 0x14120ce73: cmp r9b, r8b
    *(bytes<0>*)<sym> = t519;

    // 0x14120ce7e: mov byte ptr [rsi + rbx], al
    *(uint8_t*)0x7fff001fed80 = t520;
    *(uint8_t*)0x7fff001fed80 = t520;

    // 0x14120ce81: mov eax, dword ptr [r11 + rbx]
    *(bytes<0>*)<sym> = t521;

    // 0x14120ce88: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t522;

    // 0x14120ce8b: and edx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x14120ce8d: add edx, edx
    *(bytes<0>*)<sym> = t524;

    // 0x14120ce91: sub esi, edx
    *(bytes<0>*)<sym> = t525;

    // 0x14120ce9a: and edx, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x14120ce9c: and edi, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x14120ce9e: and esi, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x14120cea2: shr ecx, 0xb
    *(bytes<0>*)<sym> = t529;

    // 0x14120cea8: and r8d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x14120ceab: cmp di, dx
    *(bytes<0>*)<sym> = t531;

    // 0x14120ceb2: mov edx, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x14120ceb4: and edx, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x14120ceb6: cmp di, si
    *(bytes<0>*)<sym> = t534;

    // 0x14120cebd: mov edi, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x14120cebf: shl ecx, 0xb
    *(bytes<0>*)<sym> = t536;

    // 0x14120cec2: or ecx, esi
    *(bytes<0>*)<sym> = t537;

    // 0x14120cec4: and edi, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x14120cec6: shr eax, 0x16
    *(bytes<0>*)<sym> = t539;

    // 0x14120cec9: cmp dx, r8w
    *(bytes<0>*)<sym> = t540;

    // 0x14120ced1: cmp dx, di
    *(bytes<0>*)<sym> = t541;

    // 0x14120ced8: shl eax, 0x16
    *(bytes<0>*)<sym> = t542;

    // 0x14120cee0: and ecx, edi
    *(bytes<0>*)<sym> = t543;

    // 0x14120cee2: or ecx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x14120cee7: mov dword ptr [r11 + r10], ecx
    *(uint8_t*)0x7fff001fed83 = t545;
    *(uint8_t*)0x7fff001fed82 = t546;
    *(uint8_t*)0x7fff001fed81 = t547;
    *(uint8_t*)0x7fff001fed80 = t548;
    *(uint32_t*)0x7fff001fed80 = v7079;

    // 0x14120cf39: and ecx, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x14120cf3b: lea edx, [rsi + 1]
    *(bytes<0>*)<sym> = t550;

    // 0x14120cf3e: and edx, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x14120cf46: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t552;
    *(uint8_t*)0x7fff001feda6 = t553;
    *(uint8_t*)0x7fff001feda5 = t554;
    *(uint8_t*)0x7fff001feda4 = t555;
    *(uint8_t*)0x7fff001feda3 = t545;
    *(uint8_t*)0x7fff001feda2 = t546;
    *(uint8_t*)0x7fff001feda1 = t547;
    *(uint64_t*)0x7fff001feda0 = v7165;

    // 0x14120cf4d: shr r8d, 0xb
    *(bytes<0>*)<sym> = t556;

    // 0x14120cf51: mov dword ptr [rbp - 0xa0], r8d
    *(uint8_t*)0x7fff001fed93 = t557;
    *(uint8_t*)0x7fff001fed92 = t558;
    *(uint8_t*)0x7fff001fed91 = t559;
    *(uint32_t*)0x7fff001fed90 = v7205;

    // 0x14120cf5b: and esi, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x14120cf5d: cmp dx, cx
    *(bytes<0>*)<sym> = t561;

    // 0x14120cf65: mov ecx, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x14120cf68: shl r8d, 0xb
    *(bytes<0>*)<sym> = t563;

    // 0x14120cf6c: or r8d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x14120cf6f: and ecx, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x14120cf74: shr edx, 0x16
    *(bytes<0>*)<sym> = t566;

    // 0x14120cf77: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = t567;
    *(uint8_t*)0x7fff001fed9a = t568;
    *(uint8_t*)0x7fff001fed99 = t569;
    *(uint32_t*)0x7fff001fed98 = v7275;

    // 0x14120cf7d: cmp cx, si
    *(bytes<0>*)<sym> = t570;

    // 0x14120cf86: shl ecx, 0x16
    *(bytes<0>*)<sym> = t571;

    // 0x14120cf89: and r8d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x14120cf8c: or r8d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x14120cf8f: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t574;
    *(uint8_t*)0x7fff001fedae = t575;
    *(uint8_t*)0x7fff001fedad = t576;
    *(uint8_t*)0x7fff001fedac = t577;
    *(uint8_t*)0x7fff001fedab = t578;
    *(uint8_t*)0x7fff001fedaa = t579;
    *(uint8_t*)0x7fff001feda9 = t580;
    *(uint64_t*)0x7fff001feda8 = v7325;

    // 0x14120cf96: mov dword ptr [rax + r14], r8d
    *(uint8_t*)0x7fff001fed83 = t578;
    *(uint8_t*)0x7fff001fed82 = t579;
    *(uint8_t*)0x7fff001fed81 = t580;
    *(uint8_t*)0x7fff001fed80 = t581;
    *(uint32_t*)0x7fff001fed80 = v7324;

    // 0x14120d0ae: movzx edx, cl
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x14120d0f4: test rdi, rdi
    *(bytes<0>*)<sym> = v7601;

    // 0x14120d14b: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t584;
    *(uint8_t*)0x7fff001fee2e = t585;
    *(uint8_t*)0x7fff001fee2d = t586;
    *(uint8_t*)0x7fff001fee2c = t587;
    *(uint8_t*)0x7fff001fee2b = t588;
    *(uint8_t*)0x7fff001fee2a = t589;
    *(uint8_t*)0x7fff001fee29 = t590;
    *(uint64_t*)0x7fff001fee28 = v7835;

    // 0x14120d188: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t591;
    *(uint8_t*)0x7fff001fedb6 = t592;
    *(uint8_t*)0x7fff001fedb5 = t593;
    *(uint8_t*)0x7fff001fedb4 = t594;
    *(uint8_t*)0x7fff001fedb3 = t595;
    *(uint8_t*)0x7fff001fedb2 = t596;
    *(uint8_t*)0x7fff001fedb1 = t597;
    *(uint64_t*)0x7fff001fedb0 = v7917;

    // 0x14120d1c2: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7988;

    // 0x14120d1d3: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xcd;
    *(uint8_t*)0x7fff001fedbe = 0xd7;
    *(uint8_t*)0x7fff001fedbd = 0xcb;
    *(uint8_t*)0x7fff001fedbc = 0x30;
    *(uint8_t*)0x7fff001fedbb = 0x8a;
    *(uint8_t*)0x7fff001fedba = 0xfd;
    *(uint8_t*)0x7fff001fedb9 = 0x20;
    *(uint64_t*)0x7fff001fedb8 = v7946;

    // 0x14120d255: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v8160;

    // 0x14120d263: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8175;

    // 0x14120d276: cmp rsi, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x14120d2b7: cmp r10, rcx
    *(bytes<0>*)<sym> = t599;

    // 0x14120d2cb: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = v7344;
    *(uint8_t*)0x7fff001fed5a = v7345;
    *(uint8_t*)0x7fff001fed59 = v7346;
    *(uint64_t*)0x7fff001fed58 = v8052;

    // 0x14120d301: cmp r14, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x14120d308: and r9d, esi
    *(bytes<0>*)<sym> = t601;

    // 0x14120d33c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8447;

    // 0x14120d35b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t602;
    *(uint8_t*)0x7fff001fed36 = t603;
    *(uint8_t*)0x7fff001fed35 = t604;
    *(uint8_t*)0x7fff001fed34 = t605;
    *(uint8_t*)0x7fff001fed33 = t606;
    *(uint8_t*)0x7fff001fed32 = t607;
    *(uint8_t*)0x7fff001fed31 = t608;
    *(uint64_t*)0x7fff001fed30 = v8502;

    // 0x14120d36b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t609;
    *(uint8_t*)0x7fff001fedc6 = t610;
    *(uint8_t*)0x7fff001fedc5 = t611;
    *(uint8_t*)0x7fff001fedc4 = t612;
    *(uint8_t*)0x7fff001fedc3 = t613;
    *(uint8_t*)0x7fff001fedc2 = t614;
    *(uint8_t*)0x7fff001fedc1 = t615;
    *(uint64_t*)0x7fff001fedc0 = v8519;

    // 0x14120d3f4: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8697;

    // 0x14120d43c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8784;

    // 0x14120d486: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8871;

    // 0x14120d4ca: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x28;
    *(uint8_t*)0x7fff001fed3e = 0x9;
    *(uint8_t*)0x7fff001fed3d = 0x80;
    *(uint8_t*)0x7fff001fed3c = 0xb2;
    *(uint8_t*)0x7fff001fed3b = 0x36;
    *(uint8_t*)0x7fff001fed3a = 0x1e;
    *(uint8_t*)0x7fff001fed39 = 0x28;
    *(uint64_t*)0x7fff001fed38 = v8960;

    // 0x14120d4ef: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9002;

    // 0x14120d57f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120d58d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = v7344;
    *(uint8_t*)0x7fff001fed62 = v7345;
    *(uint8_t*)0x7fff001fed61 = v7346;
    *(uint64_t*)0x7fff001fed60 = v9180;

    // 0x14120d5c1: mov dword ptr [rcx + r8], eax
    *(uint8_t*)0x7fff001fed83 = v7344;
    *(uint8_t*)0x7fff001fed82 = v7345;
    *(uint8_t*)0x7fff001fed81 = v7346;
    *(uint8_t*)0x7fff001fed80 = v7347;
    *(uint32_t*)0x7fff001fed80 = t616;

    // 0x14120d5d9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120d61c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120d664: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0xbd;
    *(uint8_t*)0x7fff001fee26 = 0x50;
    *(uint8_t*)0x7fff001fee25 = 0x5a;
    *(uint8_t*)0x7fff001fee24 = 0x25;
    *(uint8_t*)0x7fff001fee23 = 0x94;
    *(uint8_t*)0x7fff001fee22 = 0x8;
    *(uint8_t*)0x7fff001fee21 = 0x95;
    *(uint64_t*)0x7fff001fee20 = v9429;

    // 0x14120d68f: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9371;

    // 0x14120d69a: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t617;
    *(uint8_t*)0x7fff001fedc6 = t618;
    *(uint8_t*)0x7fff001fedc5 = t619;
    *(uint8_t*)0x7fff001fedc4 = t620;
    *(uint8_t*)0x7fff001fedc3 = t621;
    *(uint8_t*)0x7fff001fedc2 = t622;
    *(uint8_t*)0x7fff001fedc1 = t623;
    *(uint64_t*)0x7fff001fedc0 = v9522;

    // 0x14120d6d8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t624;
    *(uint8_t*)0x7fff001fedce = t625;
    *(uint8_t*)0x7fff001fedcd = t626;
    *(uint8_t*)0x7fff001fedcc = t627;
    *(uint8_t*)0x7fff001fedcb = t628;
    *(uint8_t*)0x7fff001fedca = t629;
    *(uint8_t*)0x7fff001fedc9 = t630;
    *(uint64_t*)0x7fff001fedc8 = v9604;

    // 0x14120d73c: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t631;
    *(uint8_t*)0x7fff001fedd6 = t632;
    *(uint8_t*)0x7fff001fedd5 = t633;
    *(uint8_t*)0x7fff001fedd4 = t634;
    *(uint8_t*)0x7fff001fedd3 = t635;
    *(uint8_t*)0x7fff001fedd2 = t636;
    *(uint8_t*)0x7fff001fedd1 = t637;
    *(uint64_t*)0x7fff001fedd0 = v9734;

    // 0x14120d80c: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9351;

    // 0x14120d86d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t638;
    *(uint8_t*)0x7fff001fede6 = t639;
    *(uint8_t*)0x7fff001fede5 = t640;
    *(uint8_t*)0x7fff001fede4 = t641;
    *(uint8_t*)0x7fff001fede3 = t642;
    *(uint8_t*)0x7fff001fede2 = t643;
    *(uint8_t*)0x7fff001fede1 = t644;
    *(uint64_t*)0x7fff001fede0 = v10093;

    // 0x14120d8fe: cmp rsi, rax
    *(bytes<0>*)<sym> = v10243;

    // 0x14120d904: cmp rax, rcx
    *(bytes<0>*)<sym> = v10245;

    // 0x14120d9e7: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120d9f1: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x14120d9fa: cmp r8b, sil
    *(bytes<0>*)<sym> = 0xfe;

    // 0x14120da1c: cmp r12, rcx
    *(bytes<0>*)<sym> = v10241;

    // 0x14120da22: cmp rcx, rsi
    *(bytes<0>*)<sym> = v10661;

    // 0x14120db4a: lea ebx, [rdx + r9]
    *(bytes<0>*)<sym> = t645;

    // 0x14120db4e: add ebx, 0x330dab04
    *(bytes<0>*)<sym> = t646;

    // 0x14120db66: and ebx, esi
    *(bytes<0>*)<sym> = t647;

    // 0x14120db7d: cmp r8w, bx
    *(bytes<0>*)<sym> = t648;

    // 0x14120db8b: add edi, esi
    *(bytes<0>*)<sym> = t649;

    // 0x14120db8d: add r9d, edi
    *(bytes<0>*)<sym> = t650;

    // 0x14120db90: and r10d, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x14120db93: shl r9d, 0xb
    *(bytes<0>*)<sym> = t652;

    // 0x14120db97: or r9d, ebx
    *(bytes<0>*)<sym> = t653;

    // 0x14120db9d: add edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t654;

    // 0x14120dba6: cmp r13w, r10w
    *(bytes<0>*)<sym> = t655;

    // 0x14120dbc0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t656;
    *(uint8_t*)0x7fff001fee16 = t657;
    *(uint8_t*)0x7fff001fee15 = t658;
    *(uint8_t*)0x7fff001fee14 = t659;
    *(uint8_t*)0x7fff001fee13 = t660;
    *(uint8_t*)0x7fff001fee12 = t661;
    *(uint8_t*)0x7fff001fee11 = t662;
    *(uint64_t*)0x7fff001fee10 = v11203;

    // 0x14120dbcb: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t656;
    *(uint8_t*)0x7fff001fee46 = t657;
    *(uint8_t*)0x7fff001fee45 = t658;
    *(uint8_t*)0x7fff001fee44 = t659;
    *(uint8_t*)0x7fff001fee43 = t660;
    *(uint8_t*)0x7fff001fee42 = t661;
    *(uint8_t*)0x7fff001fee41 = t662;
    *(uint64_t*)0x7fff001fee40 = v11203;

    // 0x14120dbd3: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t663;
    *(uint8_t*)0x7fff001fee4e = t664;
    *(uint8_t*)0x7fff001fee4d = t665;
    *(uint8_t*)0x7fff001fee4c = t666;
    *(uint8_t*)0x7fff001fee4b = t667;
    *(uint8_t*)0x7fff001fee4a = t668;
    *(uint8_t*)0x7fff001fee49 = t669;
    *(uint64_t*)0x7fff001fee48 = v11229;

    // 0x14120dbdc: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t670;
    *(uint8_t*)0x7fff001fee76 = t671;
    *(uint8_t*)0x7fff001fee75 = t672;
    *(uint8_t*)0x7fff001fee74 = t673;
    *(uint8_t*)0x7fff001fee73 = t674;
    *(uint8_t*)0x7fff001fee72 = t675;
    *(uint8_t*)0x7fff001fee71 = t676;
    *(uint64_t*)0x7fff001fee70 = v11242;

    // 0x14120dbe1: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t677;
    *(uint8_t*)0x7fff001fef36 = t678;
    *(uint8_t*)0x7fff001fef35 = t679;
    *(uint8_t*)0x7fff001fef34 = t680;
    *(uint8_t*)0x7fff001fef33 = t681;
    *(uint8_t*)0x7fff001fef32 = t682;
    *(uint8_t*)0x7fff001fef31 = t683;
    *(uint64_t*)0x7fff001fef30 = v10035;

    // 0x14120dbed: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t684;
    *(uint8_t*)0x7fff001fef46 = t685;
    *(uint8_t*)0x7fff001fef45 = t686;
    *(uint8_t*)0x7fff001fef44 = t687;
    *(uint8_t*)0x7fff001fef43 = t688;
    *(uint8_t*)0x7fff001fef42 = t689;
    *(uint8_t*)0x7fff001fef41 = t690;
    *(uint64_t*)0x7fff001fef40 = v11266;

    // 0x14120dbf5: mov qword ptr [r12 + 0x108], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10223;

    // 0x14120dbfd: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10932;

    // 0x14120dc0e: test edi, 0x7ff
    *(bytes<0>*)<sym> = t691;

    // 0x14120dc17: and ecx, esi
    *(bytes<0>*)<sym> = t692;

    // 0x14120dc19: or ecx, r8d
    *(bytes<0>*)<sym> = t693;

    // 0x14120dc1c: add ecx, edx
    *(bytes<0>*)<sym> = t694;

    // 0x14120dc23: and r9d, edx
    *(bytes<0>*)<sym> = t695;

    // 0x14120dc26: shl ecx, 0x16
    *(bytes<0>*)<sym> = t696;

    // 0x14120dc29: or r9d, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x14120dcd4: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t698;
    *(uint8_t*)0x7fff001fefb6 = t699;
    *(uint8_t*)0x7fff001fefb5 = t700;
    *(uint8_t*)0x7fff001fefb4 = t701;
    *(uint8_t*)0x7fff001fefb3 = t702;
    *(uint8_t*)0x7fff001fefb2 = t703;
    *(uint8_t*)0x7fff001fefb1 = t704;
    *(uint64_t*)0x7fff001fefb0 = v11580;

    // 0x14120dde2: mov qword ptr [r11 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t705;
    *(uint8_t*)0x7fff001fefde = t706;
    *(uint8_t*)0x7fff001fefdd = t707;
    *(uint8_t*)0x7fff001fefdc = t708;
    *(uint8_t*)0x7fff001fefdb = t709;
    *(uint8_t*)0x7fff001fefda = t710;
    *(uint8_t*)0x7fff001fefd9 = t711;
    *(uint64_t*)0x7fff001fefd8 = v11877;

    // 0x14120ddf3: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8b;
    *(uint8_t*)0x7fff001fefe6 = 0x90;
    *(uint8_t*)0x7fff001fefe5 = 0x41;
    *(uint8_t*)0x7fff001fefe4 = 0x52;
    *(uint8_t*)0x7fff001fefe3 = 0x3;
    *(uint8_t*)0x7fff001fefe2 = 0xd1;
    *(uint8_t*)0x7fff001fefe1 = 0x52;
    *(uint64_t*)0x7fff001fefe0 = v11898;

    // 0x14120de04: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x7b;
    *(uint8_t*)0x7fff001fefee = 0x2c;
    *(uint8_t*)0x7fff001fefed = 0xfc;
    *(uint8_t*)0x7fff001fefec = 0xd2;
    *(uint8_t*)0x7fff001fefeb = 0x1e;
    *(uint8_t*)0x7fff001fefea = 0x5f;
    *(uint8_t*)0x7fff001fefe9 = 0x4a;
    *(uint64_t*)0x7fff001fefe8 = v11911;

    // 0x14120de2f: mov qword ptr [r11 + 0x1b0], rdi
    *(uint8_t*)0x7fff001feff7 = 0xb3;
    *(uint8_t*)0x7fff001feff6 = 0x38;
    *(uint8_t*)0x7fff001feff5 = 0xcc;
    *(uint8_t*)0x7fff001feff4 = 0xcb;
    *(uint8_t*)0x7fff001feff3 = 0x33;
    *(uint8_t*)0x7fff001feff2 = 0x63;
    *(uint8_t*)0x7fff001feff1 = 0x47;
    *(uint64_t*)0x7fff001feff0 = v11956;

    // 0x140436d1c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x6d;
    *(uint64_t*)0x7fff001fee38 = 0x140436d21;

    // 0x140436d29: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x6d;
    *(uint64_t*)0x7fff001feff8 = 0x140436d2d;

    // 0x273a66e62b2fa27a: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t712;
    *(uint8_t*)0x273a66e62b2fa27a = t712;

    // 0x273a66e62b2fa27c: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t713;
    *(uint8_t*)0x273a66e62b2fa27a = t713;

    // 0x273a66e62b2fa27e: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t714;
    *(uint8_t*)0x273a66e62b2fa27a = t714;

    // 0x273a66e62b2fa280: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t715;
    *(uint8_t*)0x273a66e62b2fa27a = t715;

    // 0x273a66e62b2fa282: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t716;
    *(uint8_t*)0x273a66e62b2fa27a = t716;

    // 0x273a66e62b2fa284: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t717;
    *(uint8_t*)0x273a66e62b2fa27a = t717;

    // 0x273a66e62b2fa286: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t718;
    *(uint8_t*)0x273a66e62b2fa27a = t718;

    // 0x273a66e62b2fa288: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t719;
    *(uint8_t*)0x273a66e62b2fa27a = t719;

    // 0x273a66e62b2fa28a: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t720;
    *(uint8_t*)0x273a66e62b2fa27a = t720;

    // 0x273a66e62b2fa28c: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t721;
    *(uint8_t*)0x273a66e62b2fa27a = t721;

    // 0x273a66e62b2fa28e: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t722;
    *(uint8_t*)0x273a66e62b2fa27a = t722;

    // 0x273a66e62b2fa290: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t723;
    *(uint8_t*)0x273a66e62b2fa27a = t723;

    // 0x273a66e62b2fa292: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t724;
    *(uint8_t*)0x273a66e62b2fa27a = t724;

    // 0x273a66e62b2fa294: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t725;
    *(uint8_t*)0x273a66e62b2fa27a = t725;

    // 0x273a66e62b2fa296: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t726;
    *(uint8_t*)0x273a66e62b2fa27a = t726;

    // 0x273a66e62b2fa298: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t727;
    *(uint8_t*)0x273a66e62b2fa27a = t727;

    // 0x273a66e62b2fa29a: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t728;
    *(uint8_t*)0x273a66e62b2fa27a = t728;

    // 0x273a66e62b2fa29c: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t729;
    *(uint8_t*)0x273a66e62b2fa27a = t729;

    // 0x273a66e62b2fa29e: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t730;
    *(uint8_t*)0x273a66e62b2fa27a = t730;

    // 0x273a66e62b2fa2a0: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t731;
    *(uint8_t*)0x273a66e62b2fa27a = t731;

    // 0x273a66e62b2fa2a2: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t732;
    *(uint8_t*)0x273a66e62b2fa27a = t732;

    // 0x273a66e62b2fa2a4: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t733;
    *(uint8_t*)0x273a66e62b2fa27a = t733;

    // 0x273a66e62b2fa2a6: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t734;
    *(uint8_t*)0x273a66e62b2fa27a = t734;

    // 0x273a66e62b2fa2a8: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t735;
    *(uint8_t*)0x273a66e62b2fa27a = t735;

    // 0x273a66e62b2fa2aa: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t736;
    *(uint8_t*)0x273a66e62b2fa27a = t736;

    // 0x273a66e62b2fa2ac: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t737;
    *(uint8_t*)0x273a66e62b2fa27a = t737;

    // 0x273a66e62b2fa2ae: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t738;
    *(uint8_t*)0x273a66e62b2fa27a = t738;

    // 0x273a66e62b2fa2b0: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t739;
    *(uint8_t*)0x273a66e62b2fa27a = t739;

    // 0x273a66e62b2fa2b2: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t740;
    *(uint8_t*)0x273a66e62b2fa27a = t740;

    // 0x273a66e62b2fa2b4: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t741;
    *(uint8_t*)0x273a66e62b2fa27a = t741;

    // 0x273a66e62b2fa2b6: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t742;
    *(uint8_t*)0x273a66e62b2fa27a = t742;

    // 0x273a66e62b2fa2b8: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t743;
    *(uint8_t*)0x273a66e62b2fa27a = t743;

    // 0x273a66e62b2fa2ba: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t744;
    *(uint8_t*)0x273a66e62b2fa27a = t744;

    // 0x273a66e62b2fa2bc: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t745;
    *(uint8_t*)0x273a66e62b2fa27a = t745;

    // 0x273a66e62b2fa2be: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t746;
    *(uint8_t*)0x273a66e62b2fa27a = t746;

    // 0x273a66e62b2fa2c0: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t747;
    *(uint8_t*)0x273a66e62b2fa27a = t747;

    // 0x273a66e62b2fa2c2: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t748;
    *(uint8_t*)0x273a66e62b2fa27a = t748;

    // 0x273a66e62b2fa2c4: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t749;
    *(uint8_t*)0x273a66e62b2fa27a = t749;

    // 0x273a66e62b2fa2c6: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t750;
    *(uint8_t*)0x273a66e62b2fa27a = t750;

    // 0x273a66e62b2fa2c8: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t751;
    *(uint8_t*)0x273a66e62b2fa27a = t751;

    // 0x273a66e62b2fa2ca: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = t752;
    *(uint8_t*)0x273a66e62b2fa27a = t752;
```
