# Devirtualized pseudocode — chain driver_140486d95

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140486d95` |
| seed | `0xc2e259f8bd546b9` |
| insns_emulated | `4000` |
| expected_insns | `1551` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2586e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1469 |
| raw mem_writes | 6398 |
| stmts after lifting | 3247 |
| constant-only writes before fold | 1777 |
| constant-only writes after fold  | 1777 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1060 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x140110404
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25870
```

## CSE common sub-expressions

```
    t1 = (v2859 * v2857)
    t2 = (v2906 * v2857)
    t3 = (v2908 + v2795)
    t4 = (v2912 + 0xfffffffffffffe40)
    t5 = (v2914 - v2880)
    t6 = (v2930 + v2922)
    t7 = (v2880 + v2861)
    t8 = (v2957 + v2953)
    t9 = (v3668 * v3676)
   t10 = (v3678 + v2861)
   t11 = zext<?>(v3987)
   t12 = zext<?>(v3990)
   t13 = zext<?>(v4005)
   t14 = zext<?>(v4010)
   t15 = zext<?>(v4025)
   t16 = zext<?>(v4034)
   t17 = (v2908 + v3676)
   t18 = (v4062 >> 0x30)
   t19 = (v4181 >> 0x18)
   t20 = zext<?>(v4190)
   t21 = zext<?>(v4195)
   t22 = zext<?>(v4203)
   t23 = zext<?>(v4206)
   t24 = zext<?>(v4214)
   t25 = zext<?>(v4225)
   t26 = concat(0x0, (((~(v4244) & ~(v4248)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v4252)
   t28 = zext<?>(v4255)
   t29 = zext<?>(v4264)
   t30 = zext<?>(v4275)
   t31 = concat(0x0, (((~(v4292) & ~(v4296)) == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((v4325 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4329)
   t34 = zext<?>(v4337)
   t35 = zext<?>(v4345)
   t36 = zext<?>(v4362)
   t37 = zext<?>(v4373)
   t38 = zext<?>(v4384)
   t39 = concat(0x0, ((v4401 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4409)
   t41 = concat(0x0, ((v4424 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4428)
   t43 = (v4438 >> 0x30)
   t44 = zext<?>(v4447)
   t45 = zext<?>(v4456)
   t46 = zext<?>(v4467)
   t47 = zext<?>(v4475)
   t48 = (v4483 >> 0x18)
   t49 = zext<?>(v4494)
   t50 = zext<?>(v4497)
   t51 = concat(0x0, (((~(v4518) & ~(v4522)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4526)
   t53 = zext<?>(v4535)
   t54 = zext<?>(v4544)
   t55 = concat(0x0, (((~(v4561) & ~(v4565)) == 1) ? 0x1 : 0x0))
   t56 = concat(0x0, ((v4581 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4585)
   t58 = zext<?>(v4593)
   t59 = zext<?>(v4601)
   t60 = zext<?>(v4610)
   t61 = zext<?>(v4618)
   t62 = concat(extract<63:8>(v4626), (extract<7:0>(v4618) & extract<7:0>(v4475)))
   t63 = concat(extract<63:8>(v4626), ((extract<7:0>(v4618) & extract<7:0>(v4475)) ^ extract<7:0>(v4475)))
   t64 = (v4265 << 0x18)
   t65 = (v4226 | v4642)
   t66 = (v4363 << 0x30)
   t67 = (v4649 & v4663)
   t68 = (v4665 | v4656)
   t69 = (v4681 ^ v4679)
   t70 = (v4683 * v4679)
   t71 = (v4694 >> 0x3c)
   t72 = (v4703 >> 0x20)
   t73 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
   t74 = (v4712 ^ v4690)
   t75 = (v4728 ^ v4726)
   t76 = (v4730 * v4726)
   t77 = (v4741 >> 0x3c)
   t78 = (v4750 >> 0x20)
   t79 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
   t80 = (v4719 * v4679)
   t81 = (v4759 ^ v4737)
   t82 = (v4770 * v4726)
   t83 = (v4766 ^ v4777)
   t84 = (v4790 ^ v4788)
   t85 = (v4792 * v4788)
   t86 = (v4803 >> 0x3c)
   t87 = (v4812 >> 0x20)
   t88 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t89 = (v4828 ^ v4781)
   t90 = (v4821 ^ v4799)
   t91 = (v4837 * v4788)
   t92 = (v4844 ^ v4777)
   t93 = (v4855 ^ v4848)
   t94 = (v4857 | v4830)
   t95 = (v4672 ^ v4871)
   t96 = (v4873 * v4871)
   t97 = (v4884 >> 0x3c)
   t98 = (v4893 >> 0x20)
   t99 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
  t100 = (v4902 ^ v4880)
  t101 = (v4909 * v4871)
  t102 = (v4916 ^ v4777)
  t103 = (v4927 ^ v4920)
  t104 = (v4929 | v4864)
  t105 = zext<?>(v4945)
  t106 = concat(0x0, ((v4941 == 0) ? 0x1 : 0x0))
  t107 = concat(extract<63:8>(v4626), ~(((extract<7:0>(v4618) & extract<7:0>(v4475)) ^ extract<7:0>(v4475))))
  t108 = concat(0x0, (((v4941 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4618) & extract<7:0>(v4475)) ^ extract<7:0>(v4475)))))
  t109 = concat(extract<63:8>(v4619), (extract<7:0>(v4618) & (((v4941 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4618) & extract<7:0>(v4475)) ^ extract<7:0>(v4475))))))
  t110 = concat(extract<63:8>(v4619), ((extract<7:0>(v4618) & (((v4941 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4618) & extract<7:0>(v4475)) ^ extract<7:0>(v4475))))) ^ (((v4941 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4618) & extract<7:0>(v4475)) ^ extract<7:0>(v4475))))))
  t111 = zext<?>(v5005)
  t112 = zext<?>(v5010)
  t113 = zext<?>(v5026)
  t114 = zext<?>(v5033)
  t115 = zext<?>(v5041)
  t116 = zext<?>(v5050)
  t117 = zext<?>(v5113)
  t118 = zext<?>(v5122)
  t119 = concat(0x0, ((v5139 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5147)
  t121 = zext<?>(v5185)
  t122 = zext<?>(v5582)
  t123 = (v5718 - v5720)
  t124 = (v5730 - v5700)
  t125 = zext<?>(v6006)
  t126 = (v6120 + v5720)
  t127 = (v7920 ^ v7916)
  t128 = (v7922 * v7916)
  t129 = (v7933 >> 0x3c)
  t130 = (v7942 >> 0x20)
  t131 = (v7944 >> (zext<64>(extract<7:0>(v7935)) & 0x3f))
  t132 = (v7951 ^ v7929)
  t133 = (v7967 ^ v7965)
  t134 = (v7971 * v7965)
  t135 = (v7982 >> 0x3c)
  t136 = (v7991 >> 0x20)
  t137 = (v7993 >> (zext<64>(extract<7:0>(v7984)) & 0x3f))
  t138 = (v7958 * v7916)
  t139 = (v8000 ^ v7978)
  t140 = (v8011 * v7965)
  t141 = (v8018 ^ v8007)
  t142 = concat(0x0, ((v8116 == 1) ? 0x1 : 0x0))
  t143 = (v8126 ^ v8124)
  t144 = (v8128 * v8124)
  t145 = (v8139 >> 0x3c)
  t146 = (v8148 >> 0x20)
  t147 = (v8150 >> (zext<64>(extract<7:0>(v8141)) & 0x3f))
  t148 = (v8157 ^ v8135)
  t149 = (v8164 * v8124)
  t150 = (v8171 ^ v8007)
  t151 = concat(0x0, ((v8197 == 1) ? 0x1 : 0x0))
  t152 = (v8216 ^ v8214)
  t153 = (v8220 * v8214)
  t154 = (v8231 >> 0x3c)
  t155 = (v8240 >> 0x20)
  t156 = (v8242 >> (zext<64>(extract<7:0>(v8233)) & 0x3f))
  t157 = (v8249 ^ v8227)
  t158 = (v8256 * v8214)
  t159 = zext<?>(v8267)
  t160 = concat(extract<63:8>(v8268), (((v8116 == 1) ? 0x1 : 0x0) & ((v8197 == 1) ? 0x1 : 0x0)))
  t161 = concat(extract<63:8>(v8268), ((((v8116 == 1) ? 0x1 : 0x0) & ((v8197 == 1) ? 0x1 : 0x0)) & 0x1))
  t162 = (v8263 ^ v8007)
  t163 = concat(0x0, ((v8306 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v8310)
  t165 = (v8322 ^ v8320)
  t166 = (v8324 * v8320)
  t167 = (v8335 >> 0x3c)
  t168 = (v8344 >> 0x20)
  t169 = (v8346 >> (zext<64>(extract<7:0>(v8337)) & 0x3f))
  t170 = (v8353 ^ v8331)
  t171 = (v8360 * v8320)
  t172 = (v8367 ^ v8007)
  t173 = (v8371 - v8069)
  t174 = (v8378 - v8099)
  t175 = (v8405 + v8397)
  t176 = zext<?>(v8416)
  t177 = zext<?>(v8419)
  t178 = (v8407 * v8420)
  t179 = (v8099 + v8438)
  t180 = (v8077 + v8442)
  t181 = (v8442 + v8069)
  t182 = (v8460 - v8452)
  t183 = (v8444 + v8683)
  t184 = (v8894 - v8438)
  t185 = (v8902 - v8683)
  t186 = (v8918 + v8910)
  t187 = (v8962 | v8051)
  t188 = (v9072 * v8998)
  t189 = -(v9080)
  t190 = (v9126 + v9092)
  t191 = zext<?>(v9142)
  t192 = zext<?>(v9145)
  t193 = zext<?>(v9153)
  t194 = zext<?>(v9162)
  t195 = zext<?>(v9167)
  t196 = zext<?>(v9175)
  t197 = zext<?>(v9184)
  t198 = zext<?>(v9187)
  t199 = zext<?>(v9196)
  t200 = (v9204 >> 0x18)
  t201 = (v9213 >> 0x17)
  t202 = zext<?>(v9222)
  t203 = concat(0x0, ((v9239 == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, (((~(v9256) & ~(v9260)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v9264)
  t206 = zext<?>(v9275)
  t207 = zext<?>(v9280)
  t208 = zext<?>(v9289)
  t209 = (v9290 << 0x18)
  t210 = (v9197 | v9300)
  t211 = zext<?>(v9316)
  t212 = zext<?>(v9324)
  t213 = (v9332 >> 0x30)
  t214 = (v9341 >> 0x2f)
  t215 = zext<?>(v9350)
  t216 = concat(0x0, ((v9367 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, ((v9387 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v9391)
  t219 = zext<?>(v9399)
  t220 = concat(0x0, (((~(v9416) & ~(v9420)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v9424)
  t222 = zext<?>(v9432)
  t223 = concat(0x0, ((v9453 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v9457)
  t225 = zext<?>(v9465)
  t226 = zext<?>(v9473)
  t227 = zext<?>(v9481)
  t228 = zext<?>(v9490)
  t229 = zext<?>(v9499)
  t230 = (v9500 << 0x30)
  t231 = (v9307 & v9515)
  t232 = (v9517 | v9508)
  t233 = (v9531 - v9524)
  t234 = (v9533 * v8998)
  t235 = (v9140 - v9524)
  t236 = (v9564 - v9552)
  t237 = (v9552 + v9524)
  t238 = (v9584 + v9574)
  t239 = (v9639 - v6328)
  t240 = (v9649 + v9641)
  t241 = (v8998 | v8670)
  t242 = (v9651 * v9666)
  t243 = (v9673 + v6408)
  t244 = (v9556 * v9666)
  t245 = (v9685 + v9524)
  t246 = (v10020 * v10028)
  t247 = (v10036 & v10038)
  t248 = (v10008 & v10038)
  t249 = (v10054 >> 0x22)
  t250 = zext<?>(v10072)
  t251 = zext<?>(v10088)
  t252 = zext<?>(v10112)
  t253 = (v10113 << 0x22)
  t254 = (v10135 - v10034)
  t255 = (v10153 + v10034)
  t256 = (v10207 * v10028)
  t257 = (v10219 - v10215)
  t258 = (v10215 + v10188)
  t259 = (v10251 + v10243)
  t260 = (v10253 + v10261)
  t261 = (v10286 - v10284)
  t262 = (v10288 * v10296)
  t263 = (v10302 - v10284)
  t264 = (v10284 + v10298)
  t265 = (v10304 - v10298)
  t266 = (v10328 + v10320)
  t267 = (v10338 + v10312)
  t268 = (v10363 - v10370)
  t269 = (v10380 + v10372)
  t270 = (v10390 + v10370)
  t271 = (v9997 - v10415)
  t272 = (v10430 + v10422)
  t273 = (v10432 * v9666)
  t274 = (v10442 + v10450)
  t275 = (v10473 - v3239)
  t276 = (v10483 + v10475)
  t277 = (v10485 * v9666)
  t278 = (v10493 + v3271)
  t279 = zext<?>(v10576)
  t280 = concat(extract<63:8>(v10577), (((v8306 == 1) ? 0x1 : 0x0) & ((v8116 == 1) ? 0x1 : 0x0)))
  t281 = concat(extract<63:8>(v10577), ((((v8306 == 1) ? 0x1 : 0x0) & ((v8116 == 1) ? 0x1 : 0x0)) & 0x1))
  t282 = zext<?>(v10594)
  t283 = zext<?>(v10599)
  t284 = zext<?>(v10607)
  t285 = (v10548 * v10640)
  t286 = (v10640 * v10540)
  t287 = extract<127:64>((zext<?>(v10640) * 0x4981469bb93b8f1c))
  t288 = (v10652 + v10647)
  t289 = (v10651 + v6720)
  t290 = (v10656 + zext<?>(v10666))
  t291 = -(v10702)
  t292 = (v10706 + v10714)
  t293 = (v10714 - v10728)
  t294 = (v10732 * v10296)
  t295 = (v10716 - v10728)
  t296 = (v10744 - v10740)
  t297 = (v10728 + v10702)
  t298 = (v10764 + v10740)
  t299 = (v10780 + v10772)
  t300 = (v10782 + v10760)
  t301 = (v10857 * v10296)
  t302 = (v10851 - v10865)
  t303 = (v10877 + v10869)
  t304 = (v10869 - v10887)
  t305 = (v10899 + v10891)
  t306 = (v10913 + v10865)
  t307 = (v10921 + v10887)
  t308 = (v10945 + v10937)
  t309 = (v10947 + v9883)
  t310 = zext<?>(v11043)
  t311 = (v11130 * v11128)
  t312 = (v11136 >> 0x20)
  t313 = (v11145 >> 0x3c)
  t314 = (v11138 >> (zext<64>(extract<7:0>(v11147)) & 0x3f))
  t315 = (v11154 ^ v11132)
  t316 = (v11163 * v11128)
  t317 = (v11170 ^ v11124)
  t318 = (v11126 << 0x30)
  t319 = (v11181 | v11019)
  t320 = (v11195 * v11174)
  t321 = -(v11197)
  t322 = (v11213 * v11174)
  t323 = (v11219 ^ v11124)
  t324 = (v11221 ^ v11215)
  t325 = (v11235 * v11174)
  t326 = (v11241 - v11237)
  t327 = extract<63:56>(v2048)
  t328 = extract<55:48>(v2048)
  t329 = extract<47:40>(v2048)
  t330 = extract<39:32>(v2048)
  t331 = extract<31:24>(v2048)
  t332 = extract<23:16>(v2048)
  t333 = extract<15:8>(v2048)
  t334 = extract<63:56>(v2050)
  t335 = extract<55:48>(v2050)
  t336 = extract<47:40>(v2050)
  t337 = extract<39:32>(v2050)
  t338 = extract<31:24>(v2050)
  t339 = extract<23:16>(v2050)
  t340 = extract<15:8>(v2050)
  t341 = extract<63:56>(v2054)
  t342 = extract<55:48>(v2054)
  t343 = extract<47:40>(v2054)
  t344 = extract<39:32>(v2054)
  t345 = extract<31:24>(v2054)
  t346 = extract<23:16>(v2054)
  t347 = extract<15:8>(v2054)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2056)
  t356 = extract<55:48>(v2056)
  t357 = extract<47:40>(v2056)
  t358 = extract<39:32>(v2056)
  t359 = extract<31:24>(v2056)
  t360 = extract<23:16>(v2056)
  t361 = extract<15:8>(v2056)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2055)
  t377 = extract<55:48>(v2055)
  t378 = extract<47:40>(v2055)
  t379 = extract<39:32>(v2055)
  t380 = extract<31:24>(v2055)
  t381 = extract<23:16>(v2055)
  t382 = extract<15:8>(v2055)
  t383 = extract<63:56>(v2057)
  t384 = extract<55:48>(v2057)
  t385 = extract<47:40>(v2057)
  t386 = extract<39:32>(v2057)
  t387 = extract<31:24>(v2057)
  t388 = extract<23:16>(v2057)
  t389 = extract<15:8>(v2057)
  t390 = extract<63:56>(v2403)
  t391 = extract<55:48>(v2403)
  t392 = extract<47:40>(v2403)
  t393 = extract<39:32>(v2403)
  t394 = extract<31:24>(v2403)
  t395 = extract<23:16>(v2403)
  t396 = extract<15:8>(v2403)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v2818)
  t412 = extract<55:48>(v2818)
  t413 = extract<47:40>(v2818)
  t414 = extract<39:32>(v2818)
  t415 = extract<31:24>(v2818)
  t416 = extract<23:16>(v2818)
  t417 = extract<15:8>(v2818)
  t418 = extract<63:56>(v2831)
  t419 = extract<55:48>(v2831)
  t420 = extract<47:40>(v2831)
  t421 = extract<39:32>(v2831)
  t422 = extract<31:24>(v2831)
  t423 = extract<23:16>(v2831)
  t424 = extract<15:8>(v2831)
  t425 = extract<63:56>(v2857)
  t426 = extract<55:48>(v2857)
  t427 = extract<47:40>(v2857)
  t428 = extract<39:32>(v2857)
  t429 = extract<31:24>(v2857)
  t430 = extract<23:16>(v2857)
  t431 = extract<15:8>(v2857)
  t432 = extract<63:56>(v2940)
  t433 = extract<55:48>(v2940)
  t434 = extract<47:40>(v2940)
  t435 = extract<39:32>(v2940)
  t436 = extract<31:24>(v2940)
  t437 = extract<23:16>(v2940)
  t438 = extract<15:8>(v2940)
  t439 = extract<63:56>(v2973)
  t440 = extract<55:48>(v2973)
  t441 = extract<47:40>(v2973)
  t442 = extract<39:32>(v2973)
  t443 = extract<31:24>(v2973)
  t444 = extract<23:16>(v2973)
  t445 = extract<15:8>(v2973)
  t446 = extract<63:56>(v3001)
  t447 = extract<55:48>(v3001)
  t448 = extract<47:40>(v3001)
  t449 = extract<39:32>(v3001)
  t450 = extract<31:24>(v3001)
  t451 = extract<23:16>(v3001)
  t452 = extract<15:8>(v3001)
  t453 = extract<63:56>(v3027)
  t454 = extract<55:48>(v3027)
  t455 = extract<47:40>(v3027)
  t456 = extract<39:32>(v3027)
  t457 = extract<31:24>(v3027)
  t458 = extract<23:16>(v3027)
  t459 = extract<15:8>(v3027)
  t460 = extract<63:56>(v3040)
  t461 = extract<55:48>(v3040)
  t462 = extract<47:40>(v3040)
  t463 = extract<39:32>(v3040)
  t464 = extract<31:24>(v3040)
  t465 = extract<23:16>(v3040)
  t466 = extract<15:8>(v3040)
  t467 = extract<63:56>(v3053)
  t468 = extract<55:48>(v3053)
  t469 = extract<47:40>(v3053)
  t470 = extract<39:32>(v3053)
  t471 = extract<31:24>(v3053)
  t472 = extract<23:16>(v3053)
  t473 = extract<15:8>(v3053)
  t474 = extract<63:56>(v3066)
  t475 = extract<55:48>(v3066)
  t476 = extract<47:40>(v3066)
  t477 = extract<39:32>(v3066)
  t478 = extract<31:24>(v3066)
  t479 = extract<23:16>(v3066)
  t480 = extract<15:8>(v3066)
  t481 = extract<63:56>(v3690)
  t482 = extract<55:48>(v3690)
  t483 = extract<47:40>(v3690)
  t484 = extract<39:32>(v3690)
  t485 = extract<31:24>(v3690)
  t486 = extract<23:16>(v3690)
  t487 = extract<15:8>(v3690)
  t488 = extract<31:0>(v3974)
  t489 = (v3987 & 0xffffff)
  t490 = extract<31:24>(v3990)
  t491 = extract<23:16>(v3990)
  t492 = extract<15:8>(v3990)
  t493 = extract<31:0>((v3823 + v3690))
  t494 = (v4005 & 0xffffff)
  t495 = extract<31:24>(v4010)
  t496 = extract<23:16>(v4010)
  t497 = extract<15:8>(v4010)
  t498 = (v4005 - 0xcf69e451)
  t499 = (v4025 + 0x7579)
  t500 = extract<63:56>(v4035)
  t501 = extract<55:48>(v4035)
  t502 = extract<47:40>(v4035)
  t503 = extract<39:32>(v4035)
  t504 = extract<31:24>(v4034)
  t505 = extract<23:16>(v4034)
  t506 = extract<15:8>(v4034)
  t507 = extract<31:0>(v4183)
  t508 = (v4190 & 0xffffff)
  t509 = extract<31:0>(v4054)
  t510 = (v4203 & 0xffffff)
  t511 = (extract<31:0>(v4054) - 0x2)
  t512 = (v4214 & 0xffffff)
  t513 = (v4206 - v4225)
  t514 = extract<31:0>(v4250)
  t515 = (v4252 - 0x1)
  t516 = (extract<31:0>(v4183) + v4255)
  t517 = (v4264 & 0xffffff)
  t518 = (v4195 - v4275)
  t519 = (v4255 & 0xffffff)
  t520 = (extract<31:0>(v4327) & extract<31:0>(v4250))
  t521 = (v4329 | extract<31:0>(v4298))
  t522 = (v4337 + extract<31:0>(v4064))
  t523 = (v4345 - 0x1)
  t524 = (v4214 + 0xfffc)
  t525 = (v4373 & 0xffffff)
  t526 = (v4384 - 0xfffc)
  t527 = extract<31:0>((v4265 + v4407))
  t528 = (v4409 & 0xffffff)
  t529 = (extract<31:0>(v4426) & extract<31:0>(v4407))
  t530 = extract<31:0>(v4440)
  t531 = (v4428 + v4362)
  t532 = (v4456 & 0xffff)
  t533 = (v4467 >> 0xf)
  t534 = extract<31:0>(v4487)
  t535 = (v4494 & 0xffffff)
  t536 = (v3990 - v4010)
  t537 = extract<31:0>(v4524)
  t538 = (extract<31:0>(v4487) + v4526)
  t539 = (v4535 & 0xffffff)
  t540 = (v4497 - v4544)
  t541 = (v4526 & 0xffffff)
  t542 = (extract<31:0>(v4583) & extract<31:0>(v4524))
  t543 = (v4585 | extract<31:0>(v4567))
  t544 = (v4593 + v4447)
  t545 = (v4601 & 0xffff)
  t546 = (v4610 >> 0xf)
  t547 = extract<31:0>((0x4 + (v4943 + v4485)))
  t548 = ((extract<7:0>(v4618) & (((v4941 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4618) & extract<7:0>(v4475)) ^ extract<7:0>(v4475))))) ^ (((v4941 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4618) & extract<7:0>(v4475)) ^ extract<7:0>(v4475)))))
  t549 = zext<?>(v5004)
  t550 = (v4034 * v5005)
  t551 = extract<63:56>(v5011)
  t552 = extract<55:48>(v5011)
  t553 = extract<47:40>(v5011)
  t554 = extract<39:32>(v5011)
  t555 = extract<31:24>(v5010)
  t556 = extract<23:16>(v5010)
  t557 = extract<15:8>(v5010)
  t558 = (v4945 * v5005)
  t559 = (v4010 >> 0xa)
  t560 = (v5033 + 0x3c1)
  t561 = (v5041 * v5005)
  t562 = (v5026 + 0x3fe)
  t563 = (v5113 & 0x3ff)
  t564 = (extract<15:0>(v5122) - 0x2)
  t565 = (extract<31:0>(v5145) + v5050)
  t566 = (v5147 << 0xa)
  t567 = extract<63:56>(v5186)
  t568 = extract<55:48>(v5186)
  t569 = extract<47:40>(v5186)
  t570 = extract<39:32>(v5186)
  t571 = extract<31:24>(v5185)
  t572 = extract<23:16>(v5185)
  t573 = extract<15:8>(v5185)
  t574 = extract<31:0>((0xffffffffffff8a87 + (v5578 + v5580)))
  t575 = extract<15:8>((0xffffffffffff8a87 + (v5578 + v5580)))
  t576 = extract<15:0>((0xffffffffffff8a87 + (v5578 + v5580)))
  t577 = extract<31:0>((0xfffffffffffffc00 + (v6004 + v5123)))
  t578 = extract<15:8>((0xfffffffffffffc00 + (v6004 + v5123)))
  t579 = extract<15:0>((0xfffffffffffffc00 + (v6004 + v5123)))
  t580 = extract<63:56>(v6124)
  t581 = extract<55:48>(v6124)
  t582 = extract<47:40>(v6124)
  t583 = extract<39:32>(v6124)
  t584 = extract<31:24>(v6124)
  t585 = extract<23:16>(v6124)
  t586 = extract<15:8>(v6124)
  t587 = (v8101 - v8108)
  t588 = ((v8116 == 1) ? 0x1 : 0x0)
  t589 = (v8175 - v8182)
  t590 = extract<31:0>(v8118)
  t591 = (v8284 - v8291)
  t592 = extract<31:0>(v8308)
  t593 = ((v8306 == 1) ? 0x1 : 0x0)
  t594 = ((((v8116 == 1) ? 0x1 : 0x0) & ((v8197 == 1) ? 0x1 : 0x0)) & 0x1)
  t595 = zext<?>(v8415)
  t596 = (v8416 & v8310)
  t597 = extract<63:56>(v8420)
  t598 = extract<55:48>(v8420)
  t599 = extract<47:40>(v8420)
  t600 = extract<39:32>(v8420)
  t601 = extract<31:24>(v8419)
  t602 = extract<23:16>(v8419)
  t603 = extract<15:8>(v8419)
  t604 = extract<63:56>(v8943)
  t605 = extract<55:48>(v8943)
  t606 = extract<47:40>(v8943)
  t607 = extract<39:32>(v8943)
  t608 = extract<31:24>(v8943)
  t609 = extract<23:16>(v8943)
  t610 = extract<15:8>(v8943)
  t611 = extract<63:56>(v8964)
  t612 = extract<55:48>(v8964)
  t613 = extract<47:40>(v8964)
  t614 = extract<39:32>(v8964)
  t615 = extract<31:24>(v8964)
  t616 = extract<23:16>(v8964)
  t617 = extract<15:8>(v8964)
  t618 = extract<31:0>(v9140)
  t619 = (v9142 & 0x235dc)
  t620 = (v9145 + v9145)
  t621 = extract<31:0>((v9140 + v9138))
  t622 = (v9162 & 0xffffff)
  t623 = -(v9153)
  t624 = extract<31:0>((v9140 + v9176))
  t625 = (v9184 + 0x235dc)
  t626 = (v9187 & 0xffffff)
  t627 = (extract<31:0>(v9215) & 0xfff601ea)
  t628 = (v9167 - 0x235dc)
  t629 = (v9196 - v9167)
  t630 = (extract<31:0>(v9206) + extract<31:0>(v9245))
  t631 = extract<31:0>((v9265 + v9273))
  t632 = (v9275 - v9222)
  t633 = (v9280 - extract<31:0>(v9262))
  t634 = (v9275 & 0xffffff)
  t635 = (v9289 & 0xffffff)
  t636 = (extract<31:0>(v9343) & 0x1e834)
  t637 = (v9316 - 0x7b00f5)
  t638 = (v9264 & 0xffffff)
  t639 = (extract<31:0>(v9389) & extract<31:0>(v9245))
  t640 = (v9391 | extract<31:0>(v9373))
  t641 = (v9324 - v9316)
  t642 = (v9222 | extract<31:0>(v9262))
  t643 = -(v9424)
  t644 = (v9432 & 0xffffff)
  t645 = (extract<31:0>(v9455) & extract<31:0>(v9262))
  t646 = (v9457 | extract<31:0>(v9422))
  t647 = (v9465 | v9350)
  t648 = (v9399 + extract<31:0>(v9334))
  t649 = (v9481 - v9473)
  t650 = (v9490 + 0xfffff41a)
  t651 = extract<63:56>(v8998)
  t652 = extract<55:48>(v8998)
  t653 = extract<47:40>(v8998)
  t654 = extract<39:32>(v8998)
  t655 = extract<31:24>(v8998)
  t656 = extract<23:16>(v8998)
  t657 = extract<15:8>(v8998)
  t658 = extract<63:56>(v9883)
  t659 = extract<55:48>(v9883)
  t660 = extract<47:40>(v9883)
  t661 = extract<39:32>(v9883)
  t662 = extract<31:24>(v9883)
  t663 = extract<23:16>(v9883)
  t664 = extract<15:8>(v9883)
  t665 = extract<63:56>(v9130)
  t666 = extract<55:48>(v9130)
  t667 = extract<47:40>(v9130)
  t668 = extract<39:32>(v9130)
  t669 = extract<31:24>(v9130)
  t670 = extract<23:16>(v9130)
  t671 = extract<15:8>(v9130)
  t672 = extract<63:56>(v9588)
  t673 = extract<55:48>(v9588)
  t674 = extract<47:40>(v9588)
  t675 = extract<39:32>(v9588)
  t676 = extract<31:24>(v9588)
  t677 = extract<23:16>(v9588)
  t678 = extract<15:8>(v9588)
  t679 = extract<63:56>(v9677)
  t680 = extract<55:48>(v9677)
  t681 = extract<47:40>(v9677)
  t682 = extract<39:32>(v9677)
  t683 = extract<31:24>(v9677)
  t684 = extract<23:16>(v9677)
  t685 = extract<15:8>(v9677)
  t686 = extract<63:56>(v9689)
  t687 = extract<55:48>(v9689)
  t688 = extract<47:40>(v9689)
  t689 = extract<39:32>(v9689)
  t690 = extract<31:24>(v9689)
  t691 = extract<23:16>(v9689)
  t692 = extract<15:8>(v9689)
  t693 = extract<31:0>(v10056)
  t694 = (v10047 - v10040)
  t695 = (extract<31:0>(v10056) + zext<?>(v10082))
  t696 = (v10088 - (v10072 + zext<?>(v10106)))
  t697 = extract<63:56>(v10165)
  t698 = extract<55:48>(v10165)
  t699 = extract<47:40>(v10165)
  t700 = extract<39:32>(v10165)
  t701 = extract<31:24>(v10165)
  t702 = extract<23:16>(v10165)
  t703 = extract<15:8>(v10165)
  t704 = extract<63:56>(v10265)
  t705 = extract<55:48>(v10265)
  t706 = extract<47:40>(v10265)
  t707 = extract<39:32>(v10265)
  t708 = extract<31:24>(v10265)
  t709 = extract<23:16>(v10265)
  t710 = extract<15:8>(v10265)
  t711 = extract<63:56>(v10342)
  t712 = extract<55:48>(v10342)
  t713 = extract<47:40>(v10342)
  t714 = extract<39:32>(v10342)
  t715 = extract<31:24>(v10342)
  t716 = extract<23:16>(v10342)
  t717 = extract<15:8>(v10342)
  t718 = extract<63:56>(v10394)
  t719 = extract<55:48>(v10394)
  t720 = extract<47:40>(v10394)
  t721 = extract<39:32>(v10394)
  t722 = extract<31:24>(v10394)
  t723 = extract<23:16>(v10394)
  t724 = extract<15:8>(v10394)
  t725 = extract<63:56>(v10454)
  t726 = extract<55:48>(v10454)
  t727 = extract<47:40>(v10454)
  t728 = extract<39:32>(v10454)
  t729 = extract<31:24>(v10454)
  t730 = extract<23:16>(v10454)
  t731 = extract<15:8>(v10454)
  t732 = extract<63:56>(v10497)
  t733 = extract<55:48>(v10497)
  t734 = extract<47:40>(v10497)
  t735 = extract<39:32>(v10497)
  t736 = extract<31:24>(v10497)
  t737 = extract<23:16>(v10497)
  t738 = extract<15:8>(v10497)
  t739 = ((((v8306 == 1) ? 0x1 : 0x0) & ((v8116 == 1) ? 0x1 : 0x0)) & 0x1)
  t740 = zext<?>(v10593)
  t741 = (extract<31:0>(v10597) & v10594)
  t742 = (v10599 | 0x1)
  t743 = extract<63:56>(v10664)
  t744 = extract<55:48>(v10664)
  t745 = extract<47:40>(v10664)
  t746 = extract<39:32>(v10664)
  t747 = extract<31:24>(v10664)
  t748 = extract<23:16>(v10664)
  t749 = extract<15:8>(v10664)
  t750 = extract<63:56>(v10672)
  t751 = extract<55:48>(v10672)
  t752 = extract<47:40>(v10672)
  t753 = extract<39:32>(v10672)
  t754 = extract<31:24>(v10672)
  t755 = extract<23:16>(v10672)
  t756 = extract<15:8>(v10672)
  t757 = extract<63:56>(v10790)
  t758 = extract<55:48>(v10790)
  t759 = extract<47:40>(v10790)
  t760 = extract<39:32>(v10790)
  t761 = extract<31:24>(v10790)
  t762 = extract<23:16>(v10790)
  t763 = extract<15:8>(v10790)
  t764 = concat(v10692, v10693, v10694, v10695, v10696, v10697, v10698, v10699, v10681, v10682, v10683, v10684, v10685, v10686, v10687, v10688)
  t765 = extract<63:56>(v11001)
  t766 = extract<55:48>(v11001)
  t767 = extract<47:40>(v11001)
  t768 = extract<39:32>(v11001)
  t769 = extract<31:24>(v11001)
  t770 = extract<23:16>(v11001)
  t771 = extract<15:8>(v11001)
  t772 = extract<63:56>(v11009)
  t773 = extract<55:48>(v11009)
  t774 = extract<47:40>(v11009)
  t775 = extract<39:32>(v11009)
  t776 = extract<31:24>(v11009)
  t777 = extract<23:16>(v11009)
  t778 = extract<15:8>(v11009)
  t779 = extract<63:56>(v11041)
  t780 = extract<55:48>(v11041)
  t781 = extract<47:40>(v11041)
  t782 = extract<39:32>(v11041)
  t783 = extract<31:24>(v11041)
  t784 = extract<23:16>(v11041)
  t785 = extract<15:8>(v11041)
  t786 = extract<63:56>(v11039)
  t787 = extract<55:48>(v11039)
  t788 = extract<47:40>(v11039)
  t789 = extract<39:32>(v11039)
  t790 = extract<31:24>(v11039)
  t791 = extract<23:16>(v11039)
  t792 = extract<15:8>(v11039)
  t793 = extract<7:0>(v11188)
  t794 = (0x2 * extract<7:0>(v11188))
  t795 = (0x3 * extract<7:0>(v11188))
  t796 = (0x4 * extract<7:0>(v11188))
  t797 = (0x5 * extract<7:0>(v11188))
  t798 = (0x6 * extract<7:0>(v11188))
  t799 = (0x7 * extract<7:0>(v11188))
  t800 = (0x8 * extract<7:0>(v11188))
  t801 = (0x9 * extract<7:0>(v11188))
  t802 = (0xa * extract<7:0>(v11188))
  t803 = (0xb * extract<7:0>(v11188))
  t804 = (0xc * extract<7:0>(v11188))
  t805 = (0xd * extract<7:0>(v11188))
  t806 = (0xe * extract<7:0>(v11188))
  t807 = (0xf * extract<7:0>(v11188))
  t808 = (0x10 * extract<7:0>(v11188))
  t809 = (0x11 * extract<7:0>(v11188))
  t810 = (0x12 * extract<7:0>(v11188))
  t811 = (0x13 * extract<7:0>(v11188))
  t812 = (0x14 * extract<7:0>(v11188))
  t813 = (0x15 * extract<7:0>(v11188))
  t814 = (0x16 * extract<7:0>(v11188))
  t815 = (0x17 * extract<7:0>(v11188))
  t816 = (0x18 * extract<7:0>(v11188))
  t817 = (0x19 * extract<7:0>(v11188))
  t818 = (0x1a * extract<7:0>(v11188))
  t819 = (0x1b * extract<7:0>(v11188))
  t820 = (0x1c * extract<7:0>(v11188))
  t821 = (0x1d * extract<7:0>(v11188))
  t822 = (0x1e * extract<7:0>(v11188))
  t823 = (0x1f * extract<7:0>(v11188))
  t824 = (0x20 * extract<7:0>(v11188))
  t825 = (0x21 * extract<7:0>(v11188))
  t826 = (0x22 * extract<7:0>(v11188))
  t827 = (0x23 * extract<7:0>(v11188))
  t828 = (0x24 * extract<7:0>(v11188))
  t829 = (0x25 * extract<7:0>(v11188))
  t830 = (0x26 * extract<7:0>(v11188))
  t831 = (0x27 * extract<7:0>(v11188))
  t832 = (0x28 * extract<7:0>(v11188))
  t833 = (0x29 * extract<7:0>(v11188))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140094ee2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c39fa2: mov rbp, rsp
    rbp = v2783;

    // 0x141c39fac: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c39fb7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c39fc0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141c39fd8: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141c39fea: imul rax, rsi
    rax = t1;

    // 0x141c39ff5: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x141c3a028: imul r14, rsi
    r14 = t2;

    // 0x141c3a02c: lea rdx, [r14 + rbp]
    rdx = t3;

    // 0x141c3a030: add rdx, -0x1c0
    rdx = t4;

    // 0x141c3a037: sub rdx, rcx
    rdx = t5;

    // 0x141c3a044: add rsi, rdx
    rsi = t6;

    // 0x141c3a047: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141c3a053: imul rsi, r8
    rsi = v2932;

    // 0x141c3a057: add rcx, rax
    rcx = t7;

    // 0x141c3a05a: add rcx, rsi
    rcx = t8;

    // 0x141c3a05d: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141c3a06c: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141c3a074: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141c3a083: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141c3a092: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c3a0a1: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141c3a0b0: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141c3a0bf: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141c3a0ce: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141c3a0fb: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141c3a122: mov rsi, rcx
    rsi = v3120;

    // 0x141c3a125: mov r9, rcx
    r9 = v3120;

    // 0x141c3a128: xor rsi, rdx
    rsi = v3122;

    // 0x141c3a12f: mov rcx, rsi
    rcx = v3135;

    // 0x141c3a136: mov rdi, rsi
    rdi = v3135;

    // 0x141c3a143: mov r10, rdi
    r10 = v3164;

    // 0x141c3a150: mov rdi, r9
    rdi = v3126;

    // 0x141c3a153: mov r11, r9
    r11 = v3126;

    // 0x141c3a156: xor rdi, rsi
    rdi = v3173;

    // 0x141c3a15d: mov rcx, rdi
    rcx = v3186;

    // 0x141c3a164: mov r9, rdi
    r9 = v3186;

    // 0x141c3a1b9: mov r12, rcx
    r12 = v3271;

    // 0x141c3a1c2: mov rsi, r10
    rsi = v3215;

    // 0x141c3a1e8: mov r9, r11
    r9 = v3177;

    // 0x141c3a1eb: xor r9, rdi
    r9 = v3351;

    // 0x141c3a1f2: mov rcx, r9
    rcx = v3362;

    // 0x141c3a1f9: mov r10, r9
    r10 = v3362;

    // 0x141c3a20d: mov r15, rsi
    r15 = v3320;

    // 0x141c3a230: or rcx, rdx
    rcx = v3331;

    // 0x141c3a241: mov r9, r11
    r9 = v3177;

    // 0x141c3a244: xor r9, rdx
    r9 = v3467;

    // 0x141c3a24b: mov rcx, r9
    rcx = v3478;

    // 0x141c3a252: mov r10, r9
    r10 = v3478;

    // 0x141c3a289: mov rsi, rcx
    rsi = v3559;

    // 0x141c3a2f3: mov r13, qword ptr [rbp - 0x30]
    r13 = v2818;

    // 0x141c3a2f7: imul rdx, r13
    rdx = t9;

    // 0x141c3a2fb: add rdx, rax
    rdx = t10;

    // 0x141c3a2fe: mov rbx, rdx
    rbx = v3682;

    // 0x141c3a30b: mov r10, r11
    r10 = v3177;

    // 0x141c3a315: mov rdi, r11
    rdi = v3177;

    // 0x141c3a318: xor rdi, rax
    rdi = v3692;

    // 0x141c3a31f: mov rcx, rdi
    rcx = v3716;

    // 0x141c3a326: mov rdx, rdi
    rdx = v3716;

    // 0x141c3a33a: xor r10, r9
    r10 = v3745;

    // 0x141c3a341: mov rcx, r10
    rcx = v3754;

    // 0x141c3a348: mov r11, r10
    r11 = v3754;

    // 0x141c3a381: imul r12, rsi
    r12 = v3305;

    // 0x141c3a39a: mov r10, rax
    r10 = v3850;

    // 0x141c3a3a7: imul r10, r8
    r10 = v3871;

    // 0x141c3a3ab: imul r15, rsi
    r15 = v3649;

    // 0x141c3a3af: mov rcx, rax
    rcx = v3850;

    // 0x141c3a3bf: imul rcx, r8
    rcx = v3908;

    // 0x141c3a3ca: mov rax, qword ptr [rbp - 0x18]
    rax = v2876;

    // 0x141c3a3d3: mov rcx, rax
    rcx = v3952;

    // 0x141c3a3e2: mov rsi, rbx
    rsi = v3690;

    // 0x141c3a3e9: mov edx, esi
    rdx = t11;

    // 0x141c3a3eb: and edx, eax
    rdx = t12;

    // 0x141c3a3f0: lea edx, [rdi + rbx]
    rdx = t13;

    // 0x141c3a3f3: mov esi, edx
    rsi = t13;

    // 0x141c3a3f5: and esi, eax
    rsi = t14;

    // 0x141c3a3fa: sub edx, ecx
    rdx = t15;

    // 0x141c3a3fc: add edx, 0x7579
    rdx = t16;

    // 0x141c3a406: add r14, r13
    r14 = t17;

    // 0x141c3a409: mov r9, r14
    r9 = v4054;

    // 0x141c3a40c: shr r9, 0x30
    r9 = t18;

    // 0x141c3a410: mov rcx, rdi
    rcx = v3823;

    // 0x141c3a413: mov r15, rdi
    r15 = v3823;

    // 0x141c3a41a: mov r11, rdi
    r11 = v3823;

    // 0x141c3a423: mov rbx, rdi
    rbx = v3823;

    // 0x141c3a458: mov r8, r14
    r8 = v4054;

    // 0x141c3a45b: shr r8, 0x18
    r8 = t19;

    // 0x141c3a45f: mov esi, r8d
    rsi = t20;

    // 0x141c3a467: and esi, edx
    rsi = t21;

    // 0x141c3a469: mov eax, r14d
    rax = t22;

    // 0x141c3a46c: and eax, edx
    rax = t23;

    // 0x141c3a46e: sub r14d, ebx
    r14 = t24;

    // 0x141c3a471: mov r13d, r14d
    r13 = t24;

    // 0x141c3a474: and r13d, edx
    r13 = t25;

    // 0x141c3a481: seta dl
    rdx = t26;

    // 0x141c3a484: mov eax, edx
    rax = t27;

    // 0x141c3a486: sub eax, edi
    rax = t28;

    // 0x141c3a488: add r8d, eax
    r8 = t29;

    // 0x141c3a48b: mov edi, r8d
    rdi = t29;

    // 0x141c3a48e: and edi, ebx
    rdi = t30;

    // 0x141c3a494: seta bl
    rbx = t31;

    // 0x141c3a497: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3579;

    // 0x141c3a4a6: sete sil
    rsi = t32;

    // 0x141c3a4aa: and esi, edx
    rsi = t33;

    // 0x141c3a4ac: or esi, ebx
    rsi = t34;

    // 0x141c3a4ae: add esi, r9d
    rsi = t35;

    // 0x141c3a4b4: sub esi, ecx
    rsi = t36;

    // 0x141c3a4bb: add r14d, eax
    r14 = t37;

    // 0x141c3a4c3: and r14d, ebx
    r14 = t38;

    // 0x141c3a4cb: setb cl
    rcx = t39;

    // 0x141c3a4ce: lea eax, [r8 + rcx]
    rax = t40;

    // 0x141c3a4d9: sete dl
    rdx = t41;

    // 0x141c3a4dc: and edx, ecx
    rdx = t42;

    // 0x141c3a4de: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3690;

    // 0x141c3a4e2: mov rdi, rcx
    rdi = v4436;

    // 0x141c3a4e5: shr rdi, 0x30
    rdi = t43;

    // 0x141c3a4e9: add edi, r15d
    rdi = t44;

    // 0x141c3a4ec: add edx, esi
    rdx = t45;

    // 0x141c3a4f4: and edx, r10d
    rdx = t46;

    // 0x141c3a4f7: shr edx, 0xf
    rdx = t47;

    // 0x141c3a4fa: mov rax, rcx
    rax = v4436;

    // 0x141c3a4fd: mov r14, rcx
    r14 = v4436;

    // 0x141c3a500: shr rax, 0x18
    rax = t48;

    // 0x141c3a504: mov ecx, eax
    rcx = t49;

    // 0x141c3a506: and ecx, ebx
    rcx = t50;

    // 0x141c3a510: mov r12d, dword ptr [rbp - 0x40]
    r12 = t14;

    // 0x141c3a518: seta bl
    rbx = t51;

    // 0x141c3a51b: add r11d, ebx
    r11 = t52;

    // 0x141c3a51e: add eax, r11d
    rax = t53;

    // 0x141c3a521: and eax, r9d
    rax = t54;

    // 0x141c3a529: seta r9b
    r9 = t55;

    // 0x141c3a536: sete al
    rax = t56;

    // 0x141c3a539: and eax, ebx
    rax = t57;

    // 0x141c3a53b: or eax, r9d
    rax = t58;

    // 0x141c3a53e: add eax, edi
    rax = t59;

    // 0x141c3a540: and eax, r10d
    rax = t60;

    // 0x141c3a543: shr eax, 0xf
    rax = t61;

    // 0x141c3a546: mov edi, eax
    rdi = t61;

    // 0x141c3a548: and dil, dl
    rdi = t62;

    // 0x141c3a54b: xor dil, dl
    rdi = t63;

    // 0x141c3a54e: shl r8, 0x18
    r8 = t64;

    // 0x141c3a552: or r13, r8
    r13 = t65;

    // 0x141c3a555: shl rsi, 0x30
    rsi = t66;

    // 0x141c3a563: and r13, rcx
    r13 = t67;

    // 0x141c3a566: or r13, rsi
    r13 = t68;

    // 0x141c3a573: mov rdx, r13
    rdx = v4672;

    // 0x141c3a576: xor rdx, r8
    rdx = t69;

    // 0x141c3a579: imul rdx, r8
    rdx = t70;

    // 0x141c3a57d: mov rcx, rdx
    rcx = v4690;

    // 0x141c3a580: shr rcx, 0x3c
    rcx = t71;

    // 0x141c3a584: mov rsi, rdx
    rsi = v4690;

    // 0x141c3a587: shr rsi, 0x20
    rsi = t72;

    // 0x141c3a58b: shr rsi, cl
    rsi = t73;

    // 0x141c3a58e: xor rsi, rdx
    rsi = t74;

    // 0x141c3a59b: mov r10, r13
    r10 = v4672;

    // 0x141c3a59e: xor r10, r9
    r10 = t75;

    // 0x141c3a5a1: imul r10, r9
    r10 = t76;

    // 0x141c3a5a5: mov rcx, r10
    rcx = v4737;

    // 0x141c3a5a8: shr rcx, 0x3c
    rcx = t77;

    // 0x141c3a5ac: mov rdx, r10
    rdx = v4737;

    // 0x141c3a5af: shr rdx, 0x20
    rdx = t78;

    // 0x141c3a5b3: shr rdx, cl
    rdx = t79;

    // 0x141c3a5b6: imul rsi, r8
    rsi = t80;

    // 0x141c3a5ba: xor rdx, r10
    rdx = t81;

    // 0x141c3a5bd: imul rdx, r9
    rdx = t82;

    // 0x141c3a5c1: xor rsi, rdx
    rsi = t83;

    // 0x141c3a5ce: mov r9, r13
    r9 = v4672;

    // 0x141c3a5d1: xor r9, r8
    r9 = t84;

    // 0x141c3a5d4: imul r9, r8
    r9 = t85;

    // 0x141c3a5d8: mov rcx, r9
    rcx = v4799;

    // 0x141c3a5db: shr rcx, 0x3c
    rcx = t86;

    // 0x141c3a5df: mov r10, r9
    r10 = v4799;

    // 0x141c3a5e2: shr r10, 0x20
    r10 = t87;

    // 0x141c3a5e6: shr r10, cl
    r10 = t88;

    // 0x141c3a5f3: xor rcx, rsi
    rcx = t89;

    // 0x141c3a5f6: xor r10, r9
    r10 = t90;

    // 0x141c3a5f9: imul r10, r8
    r10 = t91;

    // 0x141c3a5fd: xor r10, rdx
    r10 = t92;

    // 0x141c3a60a: xor rsi, r10
    rsi = t93;

    // 0x141c3a60d: or rsi, rcx
    rsi = t94;

    // 0x141c3a61a: xor r13, r8
    r13 = t95;

    // 0x141c3a61d: imul r13, r8
    r13 = t96;

    // 0x141c3a621: mov rcx, r13
    rcx = v4880;

    // 0x141c3a624: shr rcx, 0x3c
    rcx = t97;

    // 0x141c3a628: mov r9, r13
    r9 = v4880;

    // 0x141c3a62b: shr r9, 0x20
    r9 = t98;

    // 0x141c3a62f: shr r9, cl
    r9 = t99;

    // 0x141c3a632: xor r9, r13
    r9 = t100;

    // 0x141c3a635: imul r9, r8
    r9 = t101;

    // 0x141c3a639: xor r9, rdx
    r9 = t102;

    // 0x141c3a646: xor rcx, r9
    rcx = t103;

    // 0x141c3a649: or rcx, rsi
    rcx = t104;

    // 0x141c3a64c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3823;

    // 0x141c3a650: lea r13d, [rcx + r14 + 4]
    r13 = t105;

    // 0x141c3a655: setne cl
    rcx = t106;

    // 0x141c3a662: mov r11, qword ptr [rbp - 0x18]
    r11 = v2876;

    // 0x141c3a669: mov r10, qword ptr [rbp - 0x28]
    r10 = v3620;

    // 0x141c3a67d: not dil
    rdi = t107;

    // 0x141c3a680: and cl, dil
    rcx = t108;

    // 0x141c3a683: and al, cl
    rax = t109;

    // 0x141c3a685: xor al, cl
    rax = t110;

    // 0x141c3a687: movzx eax, al
    rax = t111;

    // 0x141c3a68a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4035;

    // 0x141c3a68e: imul ecx, eax
    rcx = t112;

    // 0x141c3a695: imul r13d, eax
    r13 = t113;

    // 0x141c3a699: mov ecx, r12d
    rcx = t14;

    // 0x141c3a69c: shr ecx, 0xa
    rcx = t114;

    // 0x141c3a69f: add ecx, 0x3c1
    rcx = t115;

    // 0x141c3a6a5: imul ecx, eax
    rcx = t116;

    // 0x141c3a6a8: mov r9, qword ptr [rbp - 0x70]
    r9 = v3566;

    // 0x141c3a6ac: mov rdx, rsi
    rdx = v4973;

    // 0x141c3a6af: imul rdx, r9
    rdx = v5057;

    // 0x141c3a6b3: mov r8, qword ptr [rbp - 0x20]
    r8 = v3850;

    // 0x141c3a6b7: mov rax, r8
    rax = v5063;

    // 0x141c3a6cb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2904;

    // 0x141c3a6cf: imul rax, rdx
    rax = v5067;

    // 0x141c3a6d7: add r13d, 0x3fe
    r13 = t117;

    // 0x141c3a6de: and r13d, 0x3ff
    r13 = t118;

    // 0x141c3a6ec: setb al
    rax = t119;

    // 0x141c3a6ef: add eax, ecx
    rax = t120;

    // 0x141c3a6f1: mov rdi, rax
    rdi = v5148;

    // 0x141c3a711: shl edi, 0xa
    rdi = t121;

    // 0x141c3a718: imul rcx, r9
    rcx = v5177;

    // 0x141c3a71c: mov rax, r8
    rax = v5063;

    // 0x141c3a722: imul rax, rdx
    rax = v5210;

    // 0x141c3a76d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3014;

    // 0x141c3a774: mov rdx, rsi
    rdx = v5307;

    // 0x141c3a77a: mov rax, rsi
    rax = v5307;

    // 0x141c3a78b: mov r11, rbx
    r11 = v5334;

    // 0x141c3a799: add r11, r14
    r11 = v5347;

    // 0x141c3a7a3: mov rdi, r10
    rdi = v5359;

    // 0x141c3a7aa: add rdi, r11
    rdi = v5351;

    // 0x141c3a7b7: mov r12, rdi
    r12 = v5372;

    // 0x141c3a7bd: add r12, r12
    r12 = v5384;

    // 0x141c3a7c0: add rcx, rdi
    rcx = v5380;

    // 0x141c3a7c3: mov r8, rcx
    r8 = v5399;

    // 0x141c3a7c6: sub rcx, r12
    rcx = v5399;

    // 0x141c3a7ee: imul r9, r15
    r9 = v5297;

    // 0x141c3a7f9: mov rdx, r11
    rdx = v5351;

    // 0x141c3a816: mov rax, rdi
    rax = v5372;

    // 0x141c3a81f: mov r11, rbx
    r11 = v5504;

    // 0x141c3a839: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3952;

    // 0x141c3a840: mov r10, qword ptr [rbp - 0x10]
    r10 = v5011;

    // 0x141c3a844: lea r10d, [rdx + r10 - 0x7579]
    r10 = t122;

    // 0x141c3a86b: mov rax, rcx
    rax = v5409;

    // 0x141c3a899: mov rdx, r11
    rdx = v5683;

    // 0x141c3a8aa: mov rdi, rdx
    rdi = v5700;

    // 0x141c3a8ad: mov r12, qword ptr [rbp - 0x30]
    r12 = v2818;

    // 0x141c3a8b1: sub rdi, r12
    rdi = t123;

    // 0x141c3a8b4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2940;

    // 0x141c3a8bb: sub r8, rdx
    r8 = t124;

    // 0x141c3a8e7: mov r11, r9
    r11 = v5789;

    // 0x141c3a8f1: mov rcx, r11
    rcx = v5807;

    // 0x141c3a8f8: mov rax, r11
    rax = v5807;

    // 0x141c3a902: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3916;

    // 0x141c3a909: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3935;

    // 0x141c3a926: mov r11, r9
    r11 = v5789;

    // 0x141c3a930: mov rcx, r11
    rcx = v5867;

    // 0x141c3a937: mov r10, r11
    r10 = v5867;

    // 0x141c3a962: mov r11, r9
    r11 = v5789;

    // 0x141c3a96c: mov rcx, r11
    rcx = v5934;

    // 0x141c3a973: mov rbx, r11
    rbx = v5934;

    // 0x141c3a999: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5186;

    // 0x141c3a99d: lea edx, [rcx + r13 - 0x400]
    rdx = t125;

    // 0x141c3a9b9: mov rcx, r9
    rcx = v6020;

    // 0x141c3a9c0: mov r11, r9
    r11 = v6020;

    // 0x141c3a9ca: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5098;

    // 0x141c3a9ce: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5077;

    // 0x141c3aa02: add rdi, rcx
    rdi = v5722;

    // 0x141c3aa05: imul rdi, r15
    rdi = v6112;

    // 0x141c3aa09: add rdi, r12
    rdi = t126;

    // 0x141c3aa0c: mov rax, qword ptr [rbp - 0x48]
    rax = v5224;

    // 0x141c3aa10: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5478;

    // 0x141c3aa25: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2876;

    // 0x141c3aa2c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2986;

    // 0x141c3aa4d: imul rax, r15
    rax = v6180;

    // 0x141c3aa51: mov r13, r15
    r13 = v5260;

    // 0x141c3aa72: mov r11, qword ptr [rbp - 0x28]
    r11 = v3620;

    // 0x141c3aa86: mov r10, qword ptr [rbp - 0x70]
    r10 = v3566;

    // 0x141c3aa8a: imul rcx, r10
    rcx = v6239;

    // 0x141c3aa8e: mov r14, qword ptr [rbp - 0x20]
    r14 = v3850;

    // 0x141c3aa92: mov rdx, r14
    rdx = v6253;

    // 0x141c3aab6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2904;

    // 0x141c3aaba: imul rdx, rbx
    rdx = v6257;

    // 0x141c3aaef: mov r8, rdi
    r8 = v6149;

    // 0x141c3aaf2: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2988;

    // 0x141c3ab00: mov rdx, rsi
    rdx = v6359;

    // 0x141c3ab13: imul rcx, r13
    rcx = v6318;

    // 0x141c3ab17: imul rsi, r13
    rsi = v6390;

    // 0x141c3ab50: imul rcx, r10
    rcx = v6465;

    // 0x141c3ab54: mov rax, r14
    rax = v6253;

    // 0x141c3ab70: imul rax, rbx
    rax = v6479;

    // 0x141c3ab87: imul rax, r13
    rax = v6542;

    // 0x141c3abb0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3014;

    // 0x141c3abb7: sub rdx, rsi
    rdx = v6576;

    // 0x141c3abbd: imul rdx, r13
    rdx = v6605;

    // 0x141c3abc1: add rdx, rsi
    rdx = v6613;

    // 0x141c3abe5: mov rdx, r10
    rdx = v6247;

    // 0x141c3abe8: imul rcx, r10
    rcx = v6655;

    // 0x141c3abec: mov rax, r14
    rax = v6253;

    // 0x141c3abf5: imul rax, rbx
    rax = v6671;

    // 0x141c3ac5b: imul rcx, rdx
    rcx = v6802;

    // 0x141c3ac5f: mov rsi, rdx
    rsi = v6663;

    // 0x141c3ac62: mov rax, r14
    rax = v6253;

    // 0x141c3ac6b: imul rax, rbx
    rax = v6818;

    // 0x141c3ac91: imul rcx, rdx
    rcx = v6876;

    // 0x141c3ac95: mov rax, r14
    rax = v6253;

    // 0x141c3ac9e: imul rax, rbx
    rax = v6890;

    // 0x141c3acc4: imul rcx, rdx
    rcx = v6948;

    // 0x141c3acc8: mov rax, r14
    rax = v6253;

    // 0x141c3acd1: imul rax, rbx
    rax = v6962;

    // 0x141c3acd5: mov r10, rbx
    r10 = v6294;

    // 0x141c3acea: mov rax, rdi
    rax = v6357;

    // 0x141c3ad00: imul rdx, rsi
    rdx = v7032;

    // 0x141c3ad04: mov r9, rsi
    r9 = v6814;

    // 0x141c3ad07: mov rcx, r14
    rcx = v6253;

    // 0x141c3ad23: imul rcx, rbx
    rcx = v7048;

    // 0x141c3ad3a: imul rcx, r13
    rcx = v7111;

    // 0x141c3ad6f: imul rdx, r9
    rdx = v7144;

    // 0x141c3ad73: mov rax, r14
    rax = v6253;

    // 0x141c3ad7f: imul rax, rbx
    rax = v7175;

    // 0x141c3adca: imul rcx, r9
    rcx = v7259;

    // 0x141c3adce: mov rdx, r15
    rdx = v6290;

    // 0x141c3add4: mov rsi, r14
    rsi = v6253;

    // 0x141c3addd: imul rsi, r10
    rsi = v7300;

    // 0x141c3adf8: mov r11, rcx
    r11 = v7349;

    // 0x141c3ae05: mov r14, r8
    r14 = v6355;

    // 0x141c3ae38: mov r9, rcx
    r9 = v7407;

    // 0x141c3ae45: mov r8, r12
    r8 = v7123;

    // 0x141c3ae48: xor r8, rax
    r8 = v7417;

    // 0x141c3ae4f: mov rcx, r8
    rcx = v7428;

    // 0x141c3ae56: mov rdi, r8
    rdi = v7428;

    // 0x141c3ae60: imul rsi, r13
    rsi = v7389;

    // 0x141c3ae7c: mov r8, r12
    r8 = v7123;

    // 0x141c3ae7f: mov rdx, r12
    rdx = v7123;

    // 0x141c3ae82: xor r8, rax
    r8 = v7491;

    // 0x141c3ae89: mov rcx, r8
    rcx = v7504;

    // 0x141c3ae90: mov rsi, r8
    rsi = v7504;

    // 0x141c3aeae: mov r10, r12
    r10 = v7123;

    // 0x141c3aeb1: xor r10, r9
    r10 = v7551;

    // 0x141c3aeb8: mov rcx, r10
    rcx = v7562;

    // 0x141c3aebf: mov r8, r10
    r8 = v7562;

    // 0x141c3aeea: mov r9, r12
    r9 = v7123;

    // 0x141c3aeed: xor r9, rdi
    r9 = v7619;

    // 0x141c3aef4: mov rcx, r9
    rcx = v7630;

    // 0x141c3aefb: mov r10, r9
    r10 = v7630;

    // 0x141c3af2d: imul rbx, r13
    rbx = v7232;

    // 0x141c3af38: imul r11, r13
    r11 = v7357;

    // 0x141c3af56: mov r9, r12
    r9 = v7123;

    // 0x141c3af59: xor r9, r8
    r9 = v7752;

    // 0x141c3af60: mov rcx, r9
    rcx = v7763;

    // 0x141c3af67: mov r10, r9
    r10 = v7763;

    // 0x141c3af9a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3177;

    // 0x141c3afa1: xor r8, rdi
    r8 = v7836;

    // 0x141c3afa8: mov rcx, r8
    rcx = v7847;

    // 0x141c3afaf: mov r9, r8
    r9 = v7847;

    // 0x141c3afc8: sub r9, rsi
    r9 = v7891;

    // 0x141c3afe2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3066;

    // 0x141c3afe9: mov r9, r11
    r9 = v7918;

    // 0x141c3afec: xor r9, rdi
    r9 = t127;

    // 0x141c3afef: imul r9, rdi
    r9 = t128;

    // 0x141c3aff3: mov rcx, r9
    rcx = v7929;

    // 0x141c3aff6: shr rcx, 0x3c
    rcx = t129;

    // 0x141c3affa: mov rax, r9
    rax = v7929;

    // 0x141c3affd: shr rax, 0x20
    rax = t130;

    // 0x141c3b001: shr rax, cl
    rax = t131;

    // 0x141c3b004: xor rax, r9
    rax = t132;

    // 0x141c3b011: mov r10, r11
    r10 = v7918;

    // 0x141c3b014: mov r15, r11
    r15 = v7918;

    // 0x141c3b017: xor r10, r9
    r10 = t133;

    // 0x141c3b01a: imul r10, r9
    r10 = t134;

    // 0x141c3b01e: mov rcx, r10
    rcx = v7978;

    // 0x141c3b021: shr rcx, 0x3c
    rcx = t135;

    // 0x141c3b025: mov r11, r10
    r11 = v7978;

    // 0x141c3b028: shr r11, 0x20
    r11 = t136;

    // 0x141c3b02c: shr r11, cl
    r11 = t137;

    // 0x141c3b02f: imul rax, rdi
    rax = t138;

    // 0x141c3b033: xor r11, r10
    r11 = t139;

    // 0x141c3b036: imul r11, r9
    r11 = t140;

    // 0x141c3b03a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2805;

    // 0x141c3b041: add rcx, rsi
    rcx = v8022;

    // 0x141c3b04b: imul r8, qword ptr [rbp - 0x70]
    r8 = v7908;

    // 0x141c3b053: mov r14, qword ptr [rbp - 0x68]
    r14 = v2904;

    // 0x141c3b061: add rsi, r8
    rsi = v8043;

    // 0x141c3b074: imul rcx, rdi
    rcx = v8087;

    // 0x141c3b078: mov r9, rcx
    r9 = v8095;

    // 0x141c3b07b: xor r11, rax
    r11 = t141;

    // 0x141c3b08b: sete r12b
    r12 = t142;

    // 0x141c3b09d: mov r11, r15
    r11 = v7969;

    // 0x141c3b0a0: xor r11, rdi
    r11 = t143;

    // 0x141c3b0a3: imul r11, rdi
    r11 = t144;

    // 0x141c3b0a7: mov rcx, r11
    rcx = v8135;

    // 0x141c3b0aa: shr rcx, 0x3c
    rcx = t145;

    // 0x141c3b0ae: mov rbx, r11
    rbx = v8135;

    // 0x141c3b0b1: shr rbx, 0x20
    rbx = t146;

    // 0x141c3b0b5: shr rbx, cl
    rbx = t147;

    // 0x141c3b0b8: xor rbx, r11
    rbx = t148;

    // 0x141c3b0bb: imul rbx, rdi
    rbx = t149;

    // 0x141c3b0bf: xor rbx, rax
    rbx = t150;

    // 0x141c3b0d1: sete dil
    rdi = t151;

    // 0x141c3b0d5: mov r10, rdi
    r10 = v8199;

    // 0x141c3b0e9: mov r11, r15
    r11 = v7969;

    // 0x141c3b0ec: mov r13, r15
    r13 = v7969;

    // 0x141c3b0ef: xor r11, rdi
    r11 = t152;

    // 0x141c3b0f2: imul r11, rdi
    r11 = t153;

    // 0x141c3b0f6: mov rcx, r11
    rcx = v8227;

    // 0x141c3b0f9: shr rcx, 0x3c
    rcx = t154;

    // 0x141c3b0fd: mov r15, r11
    r15 = v8227;

    // 0x141c3b100: shr r15, 0x20
    r15 = t155;

    // 0x141c3b104: shr r15, cl
    r15 = t156;

    // 0x141c3b107: xor r15, r11
    r15 = t157;

    // 0x141c3b10a: imul r15, rdi
    r15 = t158;

    // 0x141c3b10e: mov ebx, r12d
    rbx = t159;

    // 0x141c3b111: and bl, r10b
    rbx = t160;

    // 0x141c3b114: and bl, r14b
    rbx = t161;

    // 0x141c3b117: xor r15, rax
    r15 = t162;

    // 0x141c3b129: sete dil
    rdi = t163;

    // 0x141c3b12d: mov r14d, edi
    r14 = t164;

    // 0x141c3b140: mov r11, r13
    r11 = v8218;

    // 0x141c3b143: xor r11, rdi
    r11 = t165;

    // 0x141c3b146: imul r11, rdi
    r11 = t166;

    // 0x141c3b14a: mov rcx, r11
    rcx = v8331;

    // 0x141c3b14d: shr rcx, 0x3c
    rcx = t167;

    // 0x141c3b151: mov r15, r11
    r15 = v8331;

    // 0x141c3b154: shr r15, 0x20
    r15 = t168;

    // 0x141c3b158: shr r15, cl
    r15 = t169;

    // 0x141c3b15b: xor r15, r11
    r15 = t170;

    // 0x141c3b15e: imul r15, rdi
    r15 = t171;

    // 0x141c3b162: xor r15, rax
    r15 = t172;

    // 0x141c3b165: sub r15, rsi
    r15 = t173;

    // 0x141c3b16f: sub r15, r9
    r15 = t174;

    // 0x141c3b17c: add rdi, r15
    rdi = t175;

    // 0x141c3b17f: movzx eax, bl
    rax = t176;

    // 0x141c3b182: and eax, r14d
    rax = t177;

    // 0x141c3b189: imul rdi, rax
    rdi = t178;

    // 0x141c3b18d: lea rcx, [r9 + rdi]
    rcx = t179;

    // 0x141c3b191: add r8, rcx
    r8 = t180;

    // 0x141c3b194: add rcx, rsi
    rcx = t181;

    // 0x141c3b1a1: sub rax, rcx
    rax = t182;

    // 0x141c3b1ae: mov r9, rdx
    r9 = v7495;

    // 0x141c3b1b1: mov rbx, rdx
    rbx = v7495;

    // 0x141c3b1b4: xor rbx, r11
    rbx = v8470;

    // 0x141c3b1bb: mov rcx, rbx
    rcx = v8483;

    // 0x141c3b1c2: mov r13, rbx
    r13 = v8483;

    // 0x141c3b1d6: mov r14, rdx
    r14 = v7495;

    // 0x141c3b1d9: xor r14, r15
    r14 = v8512;

    // 0x141c3b1e0: mov rcx, r14
    rcx = v8523;

    // 0x141c3b1e7: mov r12, r14
    r12 = v8523;

    // 0x141c3b219: mov r14, rdx
    r14 = v7495;

    // 0x141c3b21c: xor r14, rbx
    r14 = v8590;

    // 0x141c3b223: mov rcx, r14
    rcx = v8601;

    // 0x141c3b22a: mov r15, r14
    r15 = v8601;

    // 0x141c3b24b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2876;

    // 0x141c3b251: mov r12, qword ptr [rbp - 0x60]
    r12 = v6192;

    // 0x141c3b25f: imul rax, rbx
    rax = v8462;

    // 0x141c3b263: add r8, rax
    r8 = t183;

    // 0x141c3b269: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7203;

    // 0x141c3b270: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7706;

    // 0x141c3b28f: mov r14, r9
    r14 = v8472;

    // 0x141c3b292: xor r14, r11
    r14 = v8721;

    // 0x141c3b299: mov rcx, r14
    rcx = v8732;

    // 0x141c3b2a0: mov r15, r14
    r15 = v8732;

    // 0x141c3b2a7: shr r15, cl
    r15 = v8747;

    // 0x141c3b2aa: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7320;

    // 0x141c3b2ae: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7461;

    // 0x141c3b2b2: mov r10, qword ptr [rbp - 0x138]
    r10 = v7721;

    // 0x141c3b2e4: mov r14, rdx
    r14 = v8819;

    // 0x141c3b2f1: mov r11, r9
    r11 = v8472;

    // 0x141c3b2f4: xor r11, rdx
    r11 = v8828;

    // 0x141c3b2fb: mov rcx, r11
    rcx = v8839;

    // 0x141c3b302: mov rbx, r11
    rbx = v8839;

    // 0x141c3b320: sub rbx, rdi
    rbx = t184;

    // 0x141c3b323: sub rbx, rax
    rbx = t185;

    // 0x141c3b330: add rax, rbx
    rax = t186;

    // 0x141c3b33b: add rax, r8
    rax = v8687;

    // 0x141c3b342: mov rax, qword ptr [rbp - 0x20]
    rax = v8420;

    // 0x141c3b346: or rax, qword ptr [rbp - 0x128]
    rax = t187;

    // 0x141c3b351: or rax, qword ptr [rbp - 0xf8]
    rax = v8964;

    // 0x141c3b358: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3542;

    // 0x141c3b35f: or r13, qword ptr [rbp - 0x100]
    r13 = v3338;

    // 0x141c3b366: or r13, rax
    r13 = v8982;

    // 0x141c3b369: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2876;

    // 0x141c3b37c: mov rax, r9
    rax = v8472;

    // 0x141c3b38a: mov r15, r9
    r15 = v8472;

    // 0x141c3b390: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2818;

    // 0x141c3b394: sub rcx, rax
    rcx = v9070;

    // 0x141c3b397: imul rcx, r13
    rcx = t188;

    // 0x141c3b39b: sub r15, rax
    r15 = v9063;

    // 0x141c3b39e: add rax, rcx
    rax = v9080;

    // 0x141c3b3a1: sub r15, rcx
    r15 = t189;

    // 0x141c3b3a4: or r14, qword ptr [rbp - 0x28]
    r14 = v8670;

    // 0x141c3b3ac: imul r15, r14
    r15 = v9100;

    // 0x141c3b3b0: add r15, rax
    r15 = t190;

    // 0x141c3b3b8: mov r11, qword ptr [rbp - 0x140]
    r11 = v2973;

    // 0x141c3b3bf: mov ecx, r11d
    rcx = t191;

    // 0x141c3b3c2: and ecx, eax
    rcx = t192;

    // 0x141c3b3c4: add ecx, ecx
    rcx = t193;

    // 0x141c3b3c6: lea edx, [r11 + rax]
    rdx = t194;

    // 0x141c3b3cf: and edx, esi
    rdx = t195;

    // 0x141c3b3d1: neg ecx
    rcx = t196;

    // 0x141c3b3d3: lea r10d, [r11 + rcx]
    r10 = t197;

    // 0x141c3b3d7: add r10d, 0x235dc
    r10 = t198;

    // 0x141c3b3de: and r10d, esi
    r10 = t199;

    // 0x141c3b3e1: mov r8, r11
    r8 = v9140;

    // 0x141c3b3e4: shr r8, 0x18
    r8 = t200;

    // 0x141c3b3e8: mov rdi, r11
    rdi = v9140;

    // 0x141c3b3eb: shr rdi, 0x17
    rdi = t201;

    // 0x141c3b3ef: and edi, 0xfff601ea
    rdi = t202;

    // 0x141c3b3fa: setb r9b
    r9 = t203;

    // 0x141c3b403: seta bl
    rbx = t204;

    // 0x141c3b406: add r8d, r9d
    r8 = t205;

    // 0x141c3b40e: lea ecx, [r8 + rax]
    rcx = t206;

    // 0x141c3b412: mov edx, ecx
    rdx = t206;

    // 0x141c3b414: sub ecx, edi
    rcx = t207;

    // 0x141c3b416: sub ecx, ebx
    rcx = t208;

    // 0x141c3b418: mov esi, ecx
    rsi = t208;

    // 0x141c3b41a: shl rcx, 0x18
    rcx = t209;

    // 0x141c3b41e: or r10, rcx
    r10 = t210;

    // 0x141c3b426: and edx, ecx
    rdx = t211;

    // 0x141c3b428: and esi, ecx
    rsi = t212;

    // 0x141c3b42a: mov r12, r11
    r12 = v9140;

    // 0x141c3b42d: shr r12, 0x30
    r12 = t213;

    // 0x141c3b431: mov rcx, r11
    rcx = v9140;

    // 0x141c3b434: shr rcx, 0x2f
    rcx = t214;

    // 0x141c3b438: and ecx, 0x1e834
    rcx = t215;

    // 0x141c3b443: setb r14b
    r14 = t216;

    // 0x141c3b450: sete al
    rax = t217;

    // 0x141c3b453: and eax, r9d
    rax = t218;

    // 0x141c3b456: or eax, r14d
    rax = t219;

    // 0x141c3b45e: seta r8b
    r8 = t220;

    // 0x141c3b462: or edi, ebx
    rdi = t221;

    // 0x141c3b464: neg edi
    rdi = t222;

    // 0x141c3b46e: sete dl
    rdx = t223;

    // 0x141c3b471: and edx, ebx
    rdx = t224;

    // 0x141c3b473: or edx, r8d
    rdx = t225;

    // 0x141c3b476: or edx, ecx
    rdx = t226;

    // 0x141c3b478: add eax, r12d
    rax = t227;

    // 0x141c3b47b: sub eax, edx
    rax = t228;

    // 0x141c3b47d: add eax, 0xfffff41a
    rax = t229;

    // 0x141c3b482: shl rax, 0x30
    rax = t230;

    // 0x141c3b490: and r10, rcx
    r10 = t231;

    // 0x141c3b493: or r10, rax
    r10 = t232;

    // 0x141c3b496: mov rax, qword ptr [rbp - 0x150]
    rax = v2831;

    // 0x141c3b49d: sub rax, r10
    rax = t233;

    // 0x141c3b4a4: imul rax, r13
    rax = t234;

    // 0x141c3b4a8: sub r11, r10
    r11 = t235;

    // 0x141c3b4ab: mov r8, r11
    r8 = v9556;

    // 0x141c3b4ae: sub r8, rax
    r8 = t236;

    // 0x141c3b4b1: add rax, r10
    rax = t237;

    // 0x141c3b4b4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9108;

    // 0x141c3b4b8: imul r8, rsi
    r8 = v9566;

    // 0x141c3b4bc: add r8, rax
    r8 = t238;

    // 0x141c3b4bf: mov rax, qword ptr [rbp - 0x158]
    rax = v2844;

    // 0x141c3b4c6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6576;

    // 0x141c3b4d4: imul rcx, rsi
    rcx = v9608;

    // 0x141c3b4df: mov rax, qword ptr [rbp - 0xe8]
    rax = v2940;

    // 0x141c3b4e6: sub rax, qword ptr [rbp - 0x38]
    rax = t239;

    // 0x141c3b4f4: add rbx, rax
    rbx = t240;

    // 0x141c3b4f7: or r13, qword ptr [rbp - 0x28]
    r13 = t241;

    // 0x141c3b4fb: or r13, qword ptr [rbp - 0x58]
    r13 = v9659;

    // 0x141c3b4ff: imul rbx, r13
    rbx = t242;

    // 0x141c3b503: add rbx, qword ptr [rbp - 0x40]
    rbx = t243;

    // 0x141c3b507: imul r11, r13
    r11 = t244;

    // 0x141c3b50b: add r11, r10
    r11 = t245;

    // 0x141c3b50e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8472;

    // 0x141c3b51e: mov rax, rdi
    rax = v9697;

    // 0x141c3b55b: or r9, rsi
    r9 = v9778;

    // 0x141c3b58b: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x141c3b592: mov r14, qword ptr [rbp - 0x80]
    r14 = v8943;

    // 0x141c3b5a4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9620;

    // 0x141c3b5d7: or r9, rax
    r9 = v9981;

    // 0x141c3b5da: mov rcx, rdi
    rcx = v9697;

    // 0x141c3b5dd: mov r8, qword ptr [rbp - 0x160]
    r8 = v3053;

    // 0x141c3b5e4: or rcx, r8
    rcx = v9997;

    // 0x141c3b5e7: lea rax, [rdi + r8]
    rax = v9997;

    // 0x141c3b5eb: mov rdx, rax
    rdx = v10006;

    // 0x141c3b5f1: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3001;

    // 0x141c3b5f8: sub rcx, r9
    rcx = v10018;

    // 0x141c3b5fb: mov r15, qword ptr [rbp - 0x78]
    r15 = v8998;

    // 0x141c3b5ff: imul rcx, r15
    rcx = t246;

    // 0x141c3b603: mov r10, rcx
    r10 = v10030;

    // 0x141c3b606: mov rcx, r8
    rcx = v9997;

    // 0x141c3b613: and rcx, r11
    rcx = t247;

    // 0x141c3b616: and rdx, r11
    rdx = t248;

    // 0x141c3b619: mov rsi, r8
    rsi = v9997;

    // 0x141c3b61c: shr rsi, 0x22
    rsi = t249;

    // 0x141c3b626: or ebx, esi
    rbx = t250;

    // 0x141c3b62b: adc edi, esi
    rdi = t251;

    // 0x141c3b633: sbb edi, ebx
    rdi = t252;

    // 0x141c3b635: shl rdi, 0x22
    rdi = t253;

    // 0x141c3b639: or rdi, rax
    rdi = v10121;

    // 0x141c3b63c: sub rdi, r9
    rdi = v10128;

    // 0x141c3b63f: sub rdi, r10
    rdi = t254;

    // 0x141c3b642: mov r11, qword ptr [rbp - 0x30]
    r11 = v9108;

    // 0x141c3b646: imul rdi, r11
    rdi = v10143;

    // 0x141c3b64a: add rdi, r10
    rdi = t255;

    // 0x141c3b64d: add rdi, r9
    rdi = v10157;

    // 0x141c3b662: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2876;

    // 0x141c3b676: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3014;

    // 0x141c3b67d: add rdx, rcx
    rdx = v10197;

    // 0x141c3b680: imul rdx, r15
    rdx = t256;

    // 0x141c3b68b: sub rcx, rdx
    rcx = t257;

    // 0x141c3b68e: add rcx, qword ptr [rbp - 0xb0]
    rcx = v10227;

    // 0x141c3b695: add rdx, rax
    rdx = t258;

    // 0x141c3b6a2: add rax, rdx
    rax = t259;

    // 0x141c3b6a5: imul rcx, r11
    rcx = v10235;

    // 0x141c3b6a9: add rax, rcx
    rax = t260;

    // 0x141c3b6b4: mov rax, qword ptr [rbp - 0x188]
    rax = v3027;

    // 0x141c3b6bb: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3105;

    // 0x141c3b6c2: sub rcx, rax
    rcx = t261;

    // 0x141c3b6c5: mov r10, qword ptr [rbp - 0x20]
    r10 = v8964;

    // 0x141c3b6c9: imul rcx, r10
    rcx = t262;

    // 0x141c3b6cd: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6359;

    // 0x141c3b6d1: sub rdx, rax
    rdx = t263;

    // 0x141c3b6d4: add rax, rcx
    rax = t264;

    // 0x141c3b6d7: sub rdx, rcx
    rdx = t265;

    // 0x141c3b6e4: add rcx, rdx
    rcx = t266;

    // 0x141c3b6e7: imul rcx, r11
    rcx = v10330;

    // 0x141c3b6eb: add rcx, rax
    rcx = t267;

    // 0x141c3b703: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3040;

    // 0x141c3b70a: sub rax, rdx
    rax = t268;

    // 0x141c3b717: add rcx, rax
    rcx = t269;

    // 0x141c3b71a: imul rcx, r11
    rcx = v10382;

    // 0x141c3b71e: add rcx, rdx
    rcx = t270;

    // 0x141c3b736: sub r8, rax
    r8 = t271;

    // 0x141c3b743: add rcx, r8
    rcx = t272;

    // 0x141c3b753: imul rcx, r13
    rcx = t273;

    // 0x141c3b757: add rdx, rcx
    rdx = t274;

    // 0x141c3b762: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3066;

    // 0x141c3b769: sub rcx, qword ptr [rbp - 0x170]
    rcx = t275;

    // 0x141c3b77a: add rax, rcx
    rax = t276;

    // 0x141c3b77d: imul rax, r13
    rax = t277;

    // 0x141c3b781: add rax, qword ptr [rbp - 0x178]
    rax = t278;

    // 0x141c3b790: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3092;

    // 0x141c3b7a5: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3079;

    // 0x141c3b7bf: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2904;

    // 0x141c3b7c3: mov rax, qword ptr [rbp - 0x60]
    rax = v6192;

    // 0x141c3b7ce: mov edi, dword ptr [rbp - 0xd4]
    rdi = t279;

    // 0x141c3b7d4: and dil, byte ptr [rbp - 1]
    rdi = t280;

    // 0x141c3b7d8: and dil, dl
    rdi = t281;

    // 0x141c3b7db: movzx edx, dil
    rdx = t282;

    // 0x141c3b7df: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8199;

    // 0x141c3b7e6: and edi, edx
    rdi = t283;

    // 0x141c3b7e8: or edi, eax
    rdi = t284;

    // 0x141c3b7ea: or rdi, qword ptr [rbp - 0xf0]
    rdi = v10608;

    // 0x141c3b7f1: mov rax, qword ptr [rbp - 0xf8]
    rax = v3438;

    // 0x141c3b7f8: or rax, qword ptr [rbp - 0x100]
    rax = v3338;

    // 0x141c3b7ff: or rax, rdi
    rax = v10615;

    // 0x141c3b802: mov r9, qword ptr [rbp - 0x58]
    r9 = v8826;

    // 0x141c3b806: or rax, r9
    rax = v10631;

    // 0x141c3b809: imul rsi, rax
    rsi = t285;

    // 0x141c3b80d: mul rcx
    rax = t286;
    rdx = t287;

    // 0x141c3b810: add rdx, rsi
    rdx = t288;

    // 0x141c3b813: add rax, qword ptr [rbp - 0x98]
    rax = t289;

    // 0x141c3b81a: adc rdx, qword ptr [rbp - 0xa0]
    rdx = t290;

    // 0x141c3b831: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v2857;

    // 0x141c3b838: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8706;

    // 0x141c3b83f: sub rdi, rdx
    rdi = t291;

    // 0x141c3b84c: add rdi, rax
    rdi = t292;

    // 0x141c3b84f: mov rcx, rdi
    rcx = v10716;

    // 0x141c3b852: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3566;

    // 0x141c3b856: imul rcx, rsi
    rcx = v10724;

    // 0x141c3b85a: sub rax, rcx
    rax = t293;

    // 0x141c3b85d: imul rax, r10
    rax = t294;

    // 0x141c3b861: sub rdi, rcx
    rdi = t295;

    // 0x141c3b864: sub rdi, rax
    rdi = t296;

    // 0x141c3b867: imul rdi, r11
    rdi = v10752;

    // 0x141c3b86b: add rcx, rdx
    rcx = t297;

    // 0x141c3b86e: add rcx, rax
    rcx = t298;

    // 0x141c3b87b: add rax, rcx
    rax = t299;

    // 0x141c3b87e: add rax, rdi
    rax = t300;

    // 0x141c3b8be: imul rax, rsi
    rax = v10843;

    // 0x141c3b8cc: imul rcx, rsi
    rcx = v10849;

    // 0x141c3b8dd: imul rdx, r10
    rdx = t301;

    // 0x141c3b8e1: sub rcx, rdx
    rcx = t302;

    // 0x141c3b8ee: add rsi, rcx
    rsi = t303;

    // 0x141c3b8f1: imul rsi, qword ptr [rbp - 0x28]
    rsi = v10879;

    // 0x141c3b8f6: sub rcx, rsi
    rcx = t304;

    // 0x141c3b903: add rdi, rcx
    rdi = t305;

    // 0x141c3b911: add rax, rdx
    rax = t306;

    // 0x141c3b914: add rax, rsi
    rax = t307;

    // 0x141c3b917: add rax, rdi
    rax = v10929;

    // 0x141c3b924: add rcx, rax
    rcx = t308;

    // 0x141c3b927: add rcx, r14
    rcx = t309;

    // 0x141c3b931: pop rbp
    rbp = v2057;

    // 0x1403b9ace: mov rsp, r12
    rsp = v9881;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9130;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9588;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9918;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9677;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9689;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10165;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10265;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10342;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10394;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10454;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10497;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t310;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10790;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10995;

    // 0x14014ff7b: mov rax, rcx
    rax = v10989;

    // 0x14014ff88: mov r10, rsi
    r10 = v11124;

    // 0x14014ff8b: imul r10, r8
    r10 = t311;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11132;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t312;

    // 0x14014ff96: mov rcx, r10
    rcx = v11132;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t313;

    // 0x14014ff9d: shr rbx, cl
    rbx = t314;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11046;

    // 0x14014ffa3: xor rbx, r10
    rbx = t315;

    // 0x14014ffa6: imul rbx, r8
    rbx = t316;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t317;

    // 0x14014ffad: shl rax, 0x30
    rax = t318;

    // 0x14014ffb1: or rax, r9
    rax = t319;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t320;

    // 0x14014ffc9: neg rcx
    rcx = t321;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t322;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t323;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t324;

    // 0x14014fff8: imul rdx, rbx
    rdx = t325;

    // 0x140150003: sub r9, rdx
    r9 = t326;

    // 0x140150006: mov rdx, rax
    rdx = v11188;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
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
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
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
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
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
    *(uint8_t*)0x7fff001feecf = t348;
    *(uint8_t*)0x7fff001feece = t349;
    *(uint8_t*)0x7fff001feecd = t350;
    *(uint8_t*)0x7fff001feecc = t351;
    *(uint8_t*)0x7fff001feecb = t352;
    *(uint8_t*)0x7fff001feeca = t353;
    *(uint8_t*)0x7fff001feec9 = t354;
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
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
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
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t369;
    *(uint8_t*)0x7fff001fef3e = t370;
    *(uint8_t*)0x7fff001fef3d = t371;
    *(uint8_t*)0x7fff001fef3c = t372;
    *(uint8_t*)0x7fff001fef3b = t373;
    *(uint8_t*)0x7fff001fef3a = t374;
    *(uint8_t*)0x7fff001fef39 = t375;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t376;
    *(uint8_t*)0x7fff001fef46 = t377;
    *(uint8_t*)0x7fff001fef45 = t378;
    *(uint8_t*)0x7fff001fef44 = t379;
    *(uint8_t*)0x7fff001fef43 = t380;
    *(uint8_t*)0x7fff001fef42 = t381;
    *(uint8_t*)0x7fff001fef41 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef97 = t390;
    *(uint8_t*)0x7fff001fef96 = t391;
    *(uint8_t*)0x7fff001fef95 = t392;
    *(uint8_t*)0x7fff001fef94 = t393;
    *(uint8_t*)0x7fff001fef93 = t394;
    *(uint8_t*)0x7fff001fef92 = t395;
    *(uint8_t*)0x7fff001fef91 = t396;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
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

    // 0x140486dac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140094ef3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140094f01: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140094f16: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141c39fa1: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c39fb0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x141c39fbc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t411;
    *(uint8_t*)0x7fff001fee06 = t412;
    *(uint8_t*)0x7fff001fee05 = t413;
    *(uint8_t*)0x7fff001fee04 = t414;
    *(uint8_t*)0x7fff001fee03 = t415;
    *(uint8_t*)0x7fff001fee02 = t416;
    *(uint8_t*)0x7fff001fee01 = t417;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x141c39fc5: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t418;
    *(uint8_t*)0x7fff001fece6 = t419;
    *(uint8_t*)0x7fff001fece5 = t420;
    *(uint8_t*)0x7fff001fece4 = t421;
    *(uint8_t*)0x7fff001fece3 = t422;
    *(uint8_t*)0x7fff001fece2 = t423;
    *(uint8_t*)0x7fff001fece1 = t424;
    *(uint64_t*)0x7fff001fece0 = v2831;

    // 0x141c39fd1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v2844;

    // 0x141c39fee: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t425;
    *(uint8_t*)0x7fff001fec8e = t426;
    *(uint8_t*)0x7fff001fec8d = t427;
    *(uint8_t*)0x7fff001fec8c = t428;
    *(uint8_t*)0x7fff001fec8b = t429;
    *(uint8_t*)0x7fff001fec8a = t430;
    *(uint8_t*)0x7fff001fec89 = t431;
    *(uint64_t*)0x7fff001fec88 = v2857;

    // 0x141c3a017: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x6fc6e04834a6d91a;

    // 0x141c3a04c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t432;
    *(uint8_t*)0x7fff001fed4e = t433;
    *(uint8_t*)0x7fff001fed4d = t434;
    *(uint8_t*)0x7fff001fed4c = t435;
    *(uint8_t*)0x7fff001fed4b = t436;
    *(uint8_t*)0x7fff001fed4a = t437;
    *(uint8_t*)0x7fff001fed49 = t438;
    *(uint64_t*)0x7fff001fed48 = v2940;

    // 0x141c3a065: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t439;
    *(uint8_t*)0x7fff001fecf6 = t440;
    *(uint8_t*)0x7fff001fecf5 = t441;
    *(uint8_t*)0x7fff001fecf4 = t442;
    *(uint8_t*)0x7fff001fecf3 = t443;
    *(uint8_t*)0x7fff001fecf2 = t444;
    *(uint8_t*)0x7fff001fecf1 = t445;
    *(uint64_t*)0x7fff001fecf0 = v2973;

    // 0x141c3a07c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2988;

    // 0x141c3a08b: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t446;
    *(uint8_t*)0x7fff001fecce = t447;
    *(uint8_t*)0x7fff001feccd = t448;
    *(uint8_t*)0x7fff001feccc = t449;
    *(uint8_t*)0x7fff001feccb = t450;
    *(uint8_t*)0x7fff001fecca = t451;
    *(uint8_t*)0x7fff001fecc9 = t452;
    *(uint64_t*)0x7fff001fecc8 = v3001;

    // 0x141c3a09a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3014;

    // 0x141c3a0a9: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t453;
    *(uint8_t*)0x7fff001fecae = t454;
    *(uint8_t*)0x7fff001fecad = t455;
    *(uint8_t*)0x7fff001fecac = t456;
    *(uint8_t*)0x7fff001fecab = t457;
    *(uint8_t*)0x7fff001fecaa = t458;
    *(uint8_t*)0x7fff001feca9 = t459;
    *(uint64_t*)0x7fff001feca8 = v3027;

    // 0x141c3a0b8: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t460;
    *(uint8_t*)0x7fff001feca6 = t461;
    *(uint8_t*)0x7fff001feca5 = t462;
    *(uint8_t*)0x7fff001feca4 = t463;
    *(uint8_t*)0x7fff001feca3 = t464;
    *(uint8_t*)0x7fff001feca2 = t465;
    *(uint8_t*)0x7fff001feca1 = t466;
    *(uint64_t*)0x7fff001feca0 = v3040;

    // 0x141c3a0c7: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t467;
    *(uint8_t*)0x7fff001fecd6 = t468;
    *(uint8_t*)0x7fff001fecd5 = t469;
    *(uint8_t*)0x7fff001fecd4 = t470;
    *(uint8_t*)0x7fff001fecd3 = t471;
    *(uint8_t*)0x7fff001fecd2 = t472;
    *(uint8_t*)0x7fff001fecd1 = t473;
    *(uint64_t*)0x7fff001fecd0 = v3053;

    // 0x141c3a0d6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t474;
    *(uint8_t*)0x7fff001fed56 = t475;
    *(uint8_t*)0x7fff001fed55 = t476;
    *(uint8_t*)0x7fff001fed54 = t477;
    *(uint8_t*)0x7fff001fed53 = t478;
    *(uint8_t*)0x7fff001fed52 = t479;
    *(uint8_t*)0x7fff001fed51 = t480;
    *(uint64_t*)0x7fff001fed50 = v3066;

    // 0x141c3a0e5: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3079;

    // 0x141c3a0f4: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3092;

    // 0x141c3a103: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x4c;
    *(uint8_t*)0x7fff001fecb6 = 0x1f;
    *(uint8_t*)0x7fff001fecb5 = 0x70;
    *(uint8_t*)0x7fff001fecb4 = 0xca;
    *(uint8_t*)0x7fff001fecb3 = 0x31;
    *(uint8_t*)0x7fff001fecb2 = 0xf5;
    *(uint8_t*)0x7fff001fecb1 = 0x61;
    *(uint64_t*)0x7fff001fecb0 = v3105;

    // 0x141c3a189: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v2986;

    // 0x141c3a190: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xc5;
    *(uint8_t*)0x7fff001fecc6 = 0x9d;
    *(uint8_t*)0x7fff001fecc5 = 0x1f;
    *(uint8_t*)0x7fff001fecc4 = 0xb;
    *(uint8_t*)0x7fff001fecc3 = 0x71;
    *(uint8_t*)0x7fff001fecc2 = 0xc8;
    *(uint8_t*)0x7fff001fecc1 = 0x31;
    *(uint64_t*)0x7fff001fecc0 = v3239;

    // 0x141c3a1a4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x53;
    *(uint8_t*)0x7fff001fecbe = 0x8a;
    *(uint8_t*)0x7fff001fecbd = 0xfd;
    *(uint8_t*)0x7fff001fecbc = 0x1b;
    *(uint8_t*)0x7fff001fecbb = 0x39;
    *(uint8_t*)0x7fff001fecba = 0x30;
    *(uint8_t*)0x7fff001fecb9 = 0x61;
    *(uint64_t*)0x7fff001fecb8 = v3271;

    // 0x141c3a1b2: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x141c3a1d7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3338;

    // 0x141c3a210: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3320;

    // 0x141c3a227: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3438;

    // 0x141c3a272: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3a278: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3542;

    // 0x141c3a2a6: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3579;

    // 0x141c3a2b7: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0xe6;
    *(uint8_t*)0x7fff001fee1e = 0xd9;
    *(uint8_t*)0x7fff001fee1d = 0x51;
    *(uint8_t*)0x7fff001fee1c = 0x2f;
    *(uint8_t*)0x7fff001fee1b = 0x30;
    *(uint8_t*)0x7fff001fee1a = 0x96;
    *(uint8_t*)0x7fff001fee19 = 0x1e;
    *(uint64_t*)0x7fff001fee18 = v2876;

    // 0x141c3a2c5: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3620;

    // 0x141c3a30e: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3177;

    // 0x141c3a37d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3566;

    // 0x141c3a396: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3850;

    // 0x141c3a3a3: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2904;

    // 0x141c3a3b8: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3916;

    // 0x141c3a3c3: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3935;

    // 0x141c3a3d6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3952;

    // 0x141c3a3e5: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t481;
    *(uint8_t*)0x7fff001fedfe = t482;
    *(uint8_t*)0x7fff001fedfd = t483;
    *(uint8_t*)0x7fff001fedfc = t484;
    *(uint8_t*)0x7fff001fedfb = t485;
    *(uint8_t*)0x7fff001fedfa = t486;
    *(uint8_t*)0x7fff001fedf9 = t487;
    *(uint64_t*)0x7fff001fedf8 = v3690;

    // 0x141c3a3e9: mov edx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x141c3a3eb: and edx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x141c3a3ed: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t490;
    *(uint8_t*)0x7fff001fedea = t491;
    *(uint8_t*)0x7fff001fede9 = t492;
    *(uint32_t*)0x7fff001fede8 = v3990;

    // 0x141c3a3f0: lea edx, [rdi + rbx]
    *(bytes<0>*)<sym> = t493;

    // 0x141c3a3f5: and esi, eax
    *(bytes<0>*)<sym> = t494;

    // 0x141c3a3f7: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = t495;
    *(uint8_t*)0x7fff001fedf2 = t496;
    *(uint8_t*)0x7fff001fedf1 = t497;
    *(uint32_t*)0x7fff001fedf0 = v4010;

    // 0x141c3a3fa: sub edx, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x141c3a3fc: add edx, 0x7579
    *(bytes<0>*)<sym> = t499;

    // 0x141c3a402: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v4035;

    // 0x141c3a426: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3823;

    // 0x141c3a42f: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0xfffffe;

    // 0x141c3a446: test r13d, 0xffffff
    *(bytes<0>*)<sym> = 0xffffff;

    // 0x141c3a45f: mov esi, r8d
    *(bytes<0>*)<sym> = t507;

    // 0x141c3a467: and esi, edx
    *(bytes<0>*)<sym> = t508;

    // 0x141c3a469: mov eax, r14d
    *(bytes<0>*)<sym> = t509;

    // 0x141c3a46c: and eax, edx
    *(bytes<0>*)<sym> = t510;

    // 0x141c3a46e: sub r14d, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x141c3a474: and r13d, edx
    *(bytes<0>*)<sym> = t512;

    // 0x141c3a47e: cmp eax, r13d
    *(bytes<0>*)<sym> = t513;

    // 0x141c3a484: mov eax, edx
    *(bytes<0>*)<sym> = t514;

    // 0x141c3a486: sub eax, edi
    *(bytes<0>*)<sym> = t515;

    // 0x141c3a488: add r8d, eax
    *(bytes<0>*)<sym> = t516;

    // 0x141c3a48e: and edi, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x141c3a492: cmp esi, edi
    *(bytes<0>*)<sym> = t518;

    // 0x141c3a49b: mov qword ptr [r10 + r12], rsi
    *(uint64_t*)0x7fff001fec70 = v4300;

    // 0x141c3a4a1: test eax, 0xffffff
    *(bytes<0>*)<sym> = t519;

    // 0x141c3a4aa: and esi, edx
    *(bytes<0>*)<sym> = t520;

    // 0x141c3a4ac: or esi, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x141c3a4ae: add esi, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x141c3a4b4: sub esi, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x141c3a4bb: add r14d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x141c3a4c3: and r14d, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x141c3a4c8: cmp r14d, eax
    *(bytes<0>*)<sym> = t526;

    // 0x141c3a4ce: lea eax, [r8 + rcx]
    *(bytes<0>*)<sym> = t527;

    // 0x141c3a4d4: test eax, 0xffffff
    *(bytes<0>*)<sym> = t528;

    // 0x141c3a4dc: and edx, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x141c3a4e9: add edi, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x141c3a4ec: add edx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x141c3a4f4: and edx, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x141c3a4f7: shr edx, 0xf
    *(bytes<0>*)<sym> = t533;

    // 0x141c3a504: mov ecx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x141c3a506: and ecx, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x141c3a514: cmp dword ptr [rbp - 0x48], r12d
    *(bytes<0>*)<sym> = t536;

    // 0x141c3a51b: add r11d, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x141c3a51e: add eax, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x141c3a521: and eax, r9d
    *(bytes<0>*)<sym> = t539;

    // 0x141c3a527: cmp ecx, eax
    *(bytes<0>*)<sym> = t540;

    // 0x141c3a52f: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t541;

    // 0x141c3a539: and eax, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x141c3a53b: or eax, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x141c3a53e: add eax, edi
    *(bytes<0>*)<sym> = t544;

    // 0x141c3a540: and eax, r10d
    *(bytes<0>*)<sym> = t545;

    // 0x141c3a543: shr eax, 0xf
    *(bytes<0>*)<sym> = t546;

    // 0x141c3a650: lea r13d, [rcx + r14 + 4]
    *(bytes<0>*)<sym> = t547;

    // 0x141c3a687: movzx eax, al
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x141c3a68e: imul ecx, eax
    *(bytes<0>*)<sym> = t550;

    // 0x141c3a691: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t551;
    *(uint8_t*)0x7fff001fee26 = t552;
    *(uint8_t*)0x7fff001fee25 = t553;
    *(uint8_t*)0x7fff001fee24 = t554;
    *(uint8_t*)0x7fff001fee23 = t555;
    *(uint8_t*)0x7fff001fee22 = t556;
    *(uint8_t*)0x7fff001fee21 = t557;
    *(uint64_t*)0x7fff001fee20 = v5011;

    // 0x141c3a695: imul r13d, eax
    *(bytes<0>*)<sym> = t558;

    // 0x141c3a69c: shr ecx, 0xa
    *(bytes<0>*)<sym> = t559;

    // 0x141c3a69f: add ecx, 0x3c1
    *(bytes<0>*)<sym> = t560;

    // 0x141c3a6a5: imul ecx, eax
    *(bytes<0>*)<sym> = t561;

    // 0x141c3a6c7: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5077;

    // 0x141c3a6d3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5098;

    // 0x141c3a6d7: add r13d, 0x3fe
    *(bytes<0>*)<sym> = t562;

    // 0x141c3a6de: and r13d, 0x3ff
    *(bytes<0>*)<sym> = t563;

    // 0x141c3a6e7: cmp r13w, 2
    *(bytes<0>*)<sym> = t564;

    // 0x141c3a6ef: add eax, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x141c3a711: shl edi, 0xa
    *(bytes<0>*)<sym> = t566;

    // 0x141c3a714: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t567;
    *(uint8_t*)0x7fff001fedfe = t568;
    *(uint8_t*)0x7fff001fedfd = t569;
    *(uint8_t*)0x7fff001fedfc = t570;
    *(uint8_t*)0x7fff001fedfb = t571;
    *(uint8_t*)0x7fff001fedfa = t572;
    *(uint8_t*)0x7fff001fedf9 = t573;
    *(uint64_t*)0x7fff001fedf8 = v5186;

    // 0x141c3a72d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5224;

    // 0x141c3a73e: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x4b6bce75dac343e2;

    // 0x141c3a7f2: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5478;

    // 0x141c3a829: cmp r14, rdx
    *(bytes<0>*)<sym> = v5347;

    // 0x141c3a836: cmp rdx, rbx
    *(bytes<0>*)<sym> = v5497;

    // 0x141c3a844: lea r10d, [rdx + r10 - 0x7579]
    *(bytes<0>*)<sym> = t574;

    // 0x141c3a864: cmp r8, rax
    *(bytes<0>*)<sym> = v5522;

    // 0x141c3a871: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3a8a3: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xad;
    *(uint8_t*)0x7fff001fed7e = 0xb2;
    *(uint8_t*)0x7fff001fed7d = 0x35;
    *(uint8_t*)0x7fff001fed7c = 0xed;
    *(uint8_t*)0x7fff001fed7b = 0x1a;
    *(uint8_t*)0x7fff001fed7a = 0x76;
    *(uint8_t*)0x7fff001fed79 = 0x57;
    *(uint64_t*)0x7fff001fed78 = v5700;

    // 0x141c3a8d0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x2bfffc23d;

    // 0x141c3a910: mov word ptr [rbx + rcx], r10w
    *(uint8_t*)0x7fff001fec71 = t575;
    *(uint16_t*)0x7fff001fec70 = t576;

    // 0x141c3a99d: lea edx, [rcx + r13 - 0x400]
    *(bytes<0>*)<sym> = t577;

    // 0x141c3a9d2: mov word ptr [rcx + rbx], dx
    *(uint8_t*)0x7fff001fec71 = t578;
    *(uint16_t*)0x7fff001fec70 = t579;

    // 0x141c3a9ea: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe531c94135d79f8e;

    // 0x141c3a9fb: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6097;

    // 0x141c3aa17: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff047 = t580;
    *(uint8_t*)0x7fff001ff046 = t581;
    *(uint8_t*)0x7fff001ff045 = t582;
    *(uint8_t*)0x7fff001ff044 = t583;
    *(uint8_t*)0x7fff001ff043 = t584;
    *(uint8_t*)0x7fff001ff042 = t585;
    *(uint8_t*)0x7fff001ff041 = t586;
    *(uint64_t*)0x7fff001ff040 = v6124;

    // 0x141c3aa62: mov dword ptr [rax + rdx], ecx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x3;
    *(uint32_t*)0x7fff001ff048 = 0x3;

    // 0x141c3aade: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x88;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x62;
    *(uint8_t*)0x7fff001fedfc = 0x82;
    *(uint8_t*)0x7fff001fedfb = 0x4e;
    *(uint8_t*)0x7fff001fedfa = 0x8a;
    *(uint8_t*)0x7fff001fedf9 = 0x7b;
    *(uint64_t*)0x7fff001fedf8 = v6328;

    // 0x141c3aafc: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0x29;
    *(uint8_t*)0x7fff001fede5 = 0x7c;
    *(uint8_t*)0x7fff001fede4 = 0x9d;
    *(uint8_t*)0x7fff001fede3 = 0xf;
    *(uint8_t*)0x7fff001fede2 = 0xd7;
    *(uint8_t*)0x7fff001fede1 = 0x88;
    *(uint64_t*)0x7fff001fede0 = v6359;

    // 0x141c3ab28: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x48;
    *(uint8_t*)0x7fff001fedf6 = 0x71;
    *(uint8_t*)0x7fff001fedf5 = 0x86;
    *(uint8_t*)0x7fff001fedf4 = 0x4;
    *(uint8_t*)0x7fff001fedf3 = 0x46;
    *(uint8_t*)0x7fff001fedf2 = 0xd4;
    *(uint8_t*)0x7fff001fedf1 = 0x91;
    *(uint64_t*)0x7fff001fedf0 = v6408;

    // 0x141c3ab2f: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x1;
    *(uint8_t*)0x7fff001ff053 = 0x40;
    *(uint8_t*)0x7fff001ff052 = 0x10;
    *(uint8_t*)0x7fff001ff051 = 0xee;
    *(uint64_t*)0x7fff001ff050 = v6427;

    // 0x141c3ab98: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xbc;
    *(uint8_t*)0x7fff001feda6 = 0x42;
    *(uint8_t*)0x7fff001feda5 = 0xb5;
    *(uint8_t*)0x7fff001feda4 = 0xf7;
    *(uint8_t*)0x7fff001feda3 = 0x68;
    *(uint8_t*)0x7fff001feda2 = 0xd9;
    *(uint8_t*)0x7fff001feda1 = 0x12;
    *(uint64_t*)0x7fff001feda0 = v6556;

    // 0x141c3abac: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6576;

    // 0x141c3abc4: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x1;
    *(uint8_t*)0x7fff001ff05b = 0x40;
    *(uint8_t*)0x7fff001ff05a = 0x11;
    *(uint8_t*)0x7fff001ff059 = 0x4;
    *(uint64_t*)0x7fff001ff058 = v6617;

    // 0x141c3ac06: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xf7;
    *(uint8_t*)0x7fff001fedee = 0x37;
    *(uint8_t*)0x7fff001feded = 0xfd;
    *(uint8_t*)0x7fff001fedec = 0x30;
    *(uint8_t*)0x7fff001fedeb = 0xec;
    *(uint8_t*)0x7fff001fedea = 0xc2;
    *(uint8_t*)0x7fff001fede9 = 0x1;
    *(uint64_t*)0x7fff001fede8 = v6693;

    // 0x141c3ac19: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xb6;
    *(uint8_t*)0x7fff001fed9e = 0x7e;
    *(uint8_t*)0x7fff001fed9d = 0xb9;
    *(uint8_t*)0x7fff001fed9c = 0x64;
    *(uint8_t*)0x7fff001fed9b = 0x46;
    *(uint8_t*)0x7fff001fed9a = 0xc4;
    *(uint8_t*)0x7fff001fed99 = 0x70;
    *(uint64_t*)0x7fff001fed98 = v6720;

    // 0x141c3ac24: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6739;

    // 0x141c3acd8: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0xb6;
    *(uint8_t*)0x7fff001fec76 = 0x7e;
    *(uint8_t*)0x7fff001fec75 = 0xb9;
    *(uint8_t*)0x7fff001fec74 = 0x64;
    *(uint8_t*)0x7fff001fec73 = 0x46;
    *(uint8_t*)0x7fff001fec72 = 0xc4;
    *(uint8_t*)0x7fff001fec71 = 0x70;
    *(uint128_t*)0x7fff001fec70 = 0xb67eb96446c470e4;

    // 0x141c3ad86: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7203;

    // 0x141c3ade4: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v7320;

    // 0x141c3ae67: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v7461;

    // 0x141c3af29: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6192;

    // 0x141c3af31: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0x80;
    *(uint8_t*)0x7fff001fed04 = 0x2;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x13;
    *(uint8_t*)0x7fff001fed01 = 0x6a;
    *(uint64_t*)0x7fff001fed00 = v7706;

    // 0x141c3af3c: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3;
    *(uint64_t*)0x7fff001fecf8 = v7721;

    // 0x141c3af87: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc311df55540d767a;

    // 0x141c3b044: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0xc5;
    *(uint8_t*)0x7fff001fed65 = 0xbd;
    *(uint8_t*)0x7fff001fed64 = 0x14;
    *(uint8_t*)0x7fff001fed63 = 0xbc;
    *(uint8_t*)0x7fff001fed62 = 0x98;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v8024;

    // 0x141c3b05a: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8051;

    // 0x141c3b088: cmp r11, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x141c3b08f: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t588;
    *(uint8_t*)0x7fff001fee2f = t588;

    // 0x141c3b0ce: cmp rbx, rcx
    *(bytes<0>*)<sym> = t589;

    // 0x141c3b0d8: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8199;

    // 0x141c3b10e: mov ebx, r12d
    *(bytes<0>*)<sym> = t590;

    // 0x141c3b126: cmp r15, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x141c3b12d: mov r14d, edi
    *(bytes<0>*)<sym> = t592;

    // 0x141c3b130: mov dword ptr [rbp - 0xd4], edi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t593;
    *(uint32_t*)0x7fff001fed5c = t592;

    // 0x141c3b168: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0xd5;
    *(uint8_t*)0x7fff001fed1e = 0x8e;
    *(uint8_t*)0x7fff001fed1d = 0x3f;
    *(uint8_t*)0x7fff001fed1c = 0xc5;
    *(uint8_t*)0x7fff001fed1b = 0xea;
    *(uint8_t*)0x7fff001fed1a = 0xbf;
    *(uint8_t*)0x7fff001fed19 = 0x1c;
    *(uint64_t*)0x7fff001fed18 = v8099;

    // 0x141c3b17f: movzx eax, bl
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x141c3b182: and eax, r14d
    *(bytes<0>*)<sym> = t596;

    // 0x141c3b185: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t597;
    *(uint8_t*)0x7fff001fee16 = t598;
    *(uint8_t*)0x7fff001fee15 = t599;
    *(uint8_t*)0x7fff001fee14 = t600;
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint64_t*)0x7fff001fee10 = v8420;

    // 0x141c3b25b: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8670;

    // 0x141c3b27b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8706;

    // 0x141c3b2b9: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8763;

    // 0x141c3b2d4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaedff1c0c1e961b;

    // 0x141c3b337: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8826;

    // 0x141c3b33e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t604;
    *(uint8_t*)0x7fff001fedb6 = t605;
    *(uint8_t*)0x7fff001fedb5 = t606;
    *(uint8_t*)0x7fff001fedb4 = t607;
    *(uint8_t*)0x7fff001fedb3 = t608;
    *(uint8_t*)0x7fff001fedb2 = t609;
    *(uint8_t*)0x7fff001fedb1 = t610;
    *(uint64_t*)0x7fff001fedb0 = v8943;

    // 0x141c3b34d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t611;
    *(uint8_t*)0x7fff001fee16 = t612;
    *(uint8_t*)0x7fff001fee15 = t613;
    *(uint8_t*)0x7fff001fee14 = t614;
    *(uint8_t*)0x7fff001fee13 = t615;
    *(uint8_t*)0x7fff001fee12 = t616;
    *(uint8_t*)0x7fff001fee11 = t617;
    *(uint64_t*)0x7fff001fee10 = v8964;

    // 0x141c3b375: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8472;

    // 0x141c3b3a8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9108;

    // 0x141c3b3bf: mov ecx, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x141c3b3c2: and ecx, eax
    *(bytes<0>*)<sym> = t619;

    // 0x141c3b3c4: add ecx, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x141c3b3c6: lea edx, [r11 + rax]
    *(bytes<0>*)<sym> = t621;

    // 0x141c3b3cf: and edx, esi
    *(bytes<0>*)<sym> = t622;

    // 0x141c3b3d1: neg ecx
    *(bytes<0>*)<sym> = t623;

    // 0x141c3b3d3: lea r10d, [r11 + rcx]
    *(bytes<0>*)<sym> = t624;

    // 0x141c3b3d7: add r10d, 0x235dc
    *(bytes<0>*)<sym> = t625;

    // 0x141c3b3de: and r10d, esi
    *(bytes<0>*)<sym> = t626;

    // 0x141c3b3ef: and edi, 0xfff601ea
    *(bytes<0>*)<sym> = t627;

    // 0x141c3b3f8: cmp edx, eax
    *(bytes<0>*)<sym> = t628;

    // 0x141c3b400: cmp r10d, edx
    *(bytes<0>*)<sym> = t629;

    // 0x141c3b406: add r8d, r9d
    *(bytes<0>*)<sym> = t630;

    // 0x141c3b40e: lea ecx, [r8 + rax]
    *(bytes<0>*)<sym> = t631;

    // 0x141c3b414: sub ecx, edi
    *(bytes<0>*)<sym> = t632;

    // 0x141c3b416: sub ecx, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x141c3b426: and edx, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x141c3b428: and esi, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x141c3b438: and ecx, 0x1e834
    *(bytes<0>*)<sym> = t636;

    // 0x141c3b441: cmp edx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x141c3b449: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t638;

    // 0x141c3b453: and eax, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x141c3b456: or eax, r14d
    *(bytes<0>*)<sym> = t640;

    // 0x141c3b45c: cmp esi, edx
    *(bytes<0>*)<sym> = t641;

    // 0x141c3b462: or edi, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x141c3b464: neg edi
    *(bytes<0>*)<sym> = t643;

    // 0x141c3b468: test edi, 0xffffff
    *(bytes<0>*)<sym> = t644;

    // 0x141c3b471: and edx, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x141c3b473: or edx, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x141c3b476: or edx, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x141c3b478: add eax, r12d
    *(bytes<0>*)<sym> = t648;

    // 0x141c3b47b: sub eax, edx
    *(bytes<0>*)<sym> = t649;

    // 0x141c3b47d: add eax, 0xfffff41a
    *(bytes<0>*)<sym> = t650;

    // 0x141c3b4a0: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t651;
    *(uint8_t*)0x7fff001fedbe = t652;
    *(uint8_t*)0x7fff001fedbd = t653;
    *(uint8_t*)0x7fff001fedbc = t654;
    *(uint8_t*)0x7fff001fedbb = t655;
    *(uint8_t*)0x7fff001fedba = t656;
    *(uint8_t*)0x7fff001fedb9 = t657;
    *(uint64_t*)0x7fff001fedb8 = v8998;

    // 0x141c3b4db: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x11;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v9620;

    // 0x141c3b52d: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3b53c: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x141c3b572: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3b57a: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3b589: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x141c3b596: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v9883;

    // 0x141c3b59a: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t665;
    *(uint8_t*)0x7fff001fee4e = t666;
    *(uint8_t*)0x7fff001fee4d = t667;
    *(uint8_t*)0x7fff001fee4c = t668;
    *(uint8_t*)0x7fff001fee4b = t669;
    *(uint8_t*)0x7fff001fee4a = t670;
    *(uint8_t*)0x7fff001fee49 = t671;
    *(uint64_t*)0x7fff001fee48 = v9130;

    // 0x141c3b59f: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t672;
    *(uint8_t*)0x7fff001fee76 = t673;
    *(uint8_t*)0x7fff001fee75 = t674;
    *(uint8_t*)0x7fff001fee74 = t675;
    *(uint8_t*)0x7fff001fee73 = t676;
    *(uint8_t*)0x7fff001fee72 = t677;
    *(uint8_t*)0x7fff001fee71 = t678;
    *(uint64_t*)0x7fff001fee70 = v9588;

    // 0x141c3b5a8: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x11;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9918;

    // 0x141c3b5ad: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t679;
    *(uint8_t*)0x7fff001fee96 = t680;
    *(uint8_t*)0x7fff001fee95 = t681;
    *(uint8_t*)0x7fff001fee94 = t682;
    *(uint8_t*)0x7fff001fee93 = t683;
    *(uint8_t*)0x7fff001fee92 = t684;
    *(uint8_t*)0x7fff001fee91 = t685;
    *(uint64_t*)0x7fff001fee90 = v9677;

    // 0x141c3b5b2: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t686;
    *(uint8_t*)0x7fff001feece = t687;
    *(uint8_t*)0x7fff001feecd = t688;
    *(uint8_t*)0x7fff001feecc = t689;
    *(uint8_t*)0x7fff001feecb = t690;
    *(uint8_t*)0x7fff001feeca = t691;
    *(uint8_t*)0x7fff001feec9 = t692;
    *(uint64_t*)0x7fff001feec8 = v9689;

    // 0x141c3b626: or ebx, esi
    *(bytes<0>*)<sym> = t693;

    // 0x141c3b628: cmp rdx, rcx
    *(bytes<0>*)<sym> = t694;

    // 0x141c3b62b: adc edi, esi
    *(bytes<0>*)<sym> = t695;

    // 0x141c3b630: cmp rdx, rax
    *(bytes<0>*)<sym> = v10047;

    // 0x141c3b633: sbb edi, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x141c3b650: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t697;
    *(uint8_t*)0x7fff001fef2e = t698;
    *(uint8_t*)0x7fff001fef2d = t699;
    *(uint8_t*)0x7fff001fef2c = t700;
    *(uint8_t*)0x7fff001fef2b = t701;
    *(uint8_t*)0x7fff001fef2a = t702;
    *(uint8_t*)0x7fff001fef29 = t703;
    *(uint64_t*)0x7fff001fef28 = v10165;

    // 0x141c3b6ac: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t704;
    *(uint8_t*)0x7fff001fef36 = t705;
    *(uint8_t*)0x7fff001fef35 = t706;
    *(uint8_t*)0x7fff001fef34 = t707;
    *(uint8_t*)0x7fff001fef33 = t708;
    *(uint8_t*)0x7fff001fef32 = t709;
    *(uint8_t*)0x7fff001fef31 = t710;
    *(uint64_t*)0x7fff001fef30 = v10265;

    // 0x141c3b6ee: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t711;
    *(uint8_t*)0x7fff001fef46 = t712;
    *(uint8_t*)0x7fff001fef45 = t713;
    *(uint8_t*)0x7fff001fef44 = t714;
    *(uint8_t*)0x7fff001fef43 = t715;
    *(uint8_t*)0x7fff001fef42 = t716;
    *(uint8_t*)0x7fff001fef41 = t717;
    *(uint64_t*)0x7fff001fef40 = v10342;

    // 0x141c3b721: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t718;
    *(uint8_t*)0x7fff001fef66 = t719;
    *(uint8_t*)0x7fff001fef65 = t720;
    *(uint8_t*)0x7fff001fef64 = t721;
    *(uint8_t*)0x7fff001fef63 = t722;
    *(uint8_t*)0x7fff001fef62 = t723;
    *(uint8_t*)0x7fff001fef61 = t724;
    *(uint64_t*)0x7fff001fef60 = v10394;

    // 0x141c3b75a: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t725;
    *(uint8_t*)0x7fff001fef96 = t726;
    *(uint8_t*)0x7fff001fef95 = t727;
    *(uint8_t*)0x7fff001fef94 = t728;
    *(uint8_t*)0x7fff001fef93 = t729;
    *(uint8_t*)0x7fff001fef92 = t730;
    *(uint8_t*)0x7fff001fef91 = t731;
    *(uint64_t*)0x7fff001fef90 = v10454;

    // 0x141c3b788: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t732;
    *(uint8_t*)0x7fff001fef9e = t733;
    *(uint8_t*)0x7fff001fef9d = t734;
    *(uint8_t*)0x7fff001fef9c = t735;
    *(uint8_t*)0x7fff001fef9b = t736;
    *(uint8_t*)0x7fff001fef9a = t737;
    *(uint8_t*)0x7fff001fef99 = t738;
    *(uint64_t*)0x7fff001fef98 = v10497;

    // 0x141c3b7ce: mov edi, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t592;

    // 0x141c3b7db: movzx edx, dil
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x141c3b7e6: and edi, edx
    *(bytes<0>*)<sym> = t741;

    // 0x141c3b7e8: or edi, eax
    *(bytes<0>*)<sym> = t742;

    // 0x141c3b821: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t743;
    *(uint8_t*)0x7fff001fefa6 = t744;
    *(uint8_t*)0x7fff001fefa5 = t745;
    *(uint8_t*)0x7fff001fefa4 = t746;
    *(uint8_t*)0x7fff001fefa3 = t747;
    *(uint8_t*)0x7fff001fefa2 = t748;
    *(uint8_t*)0x7fff001fefa1 = t749;
    *(uint64_t*)0x7fff001fefa0 = v10664;

    // 0x141c3b829: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t750;
    *(uint8_t*)0x7fff001fefae = t751;
    *(uint8_t*)0x7fff001fefad = t752;
    *(uint8_t*)0x7fff001fefac = t753;
    *(uint8_t*)0x7fff001fefab = t754;
    *(uint8_t*)0x7fff001fefaa = t755;
    *(uint8_t*)0x7fff001fefa9 = t756;
    *(uint64_t*)0x7fff001fefa8 = v10672;

    // 0x141c3b881: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t757;
    *(uint8_t*)0x7fff001fefb6 = t758;
    *(uint8_t*)0x7fff001fefb5 = t759;
    *(uint8_t*)0x7fff001fefb4 = t760;
    *(uint8_t*)0x7fff001fefb3 = t761;
    *(uint8_t*)0x7fff001fefb2 = t762;
    *(uint8_t*)0x7fff001fefb1 = t763;
    *(uint64_t*)0x7fff001fefb0 = v10790;

    // 0x141c3b893: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10809;

    // 0x141c3b8ac: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10824;

    // 0x1403b9ad1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1403b9ad6;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t764;

    // 0x1403b9ade: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1403b9ae2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t765;
    *(uint8_t*)0x7fff001feff6 = t766;
    *(uint8_t*)0x7fff001feff5 = t767;
    *(uint8_t*)0x7fff001feff4 = t768;
    *(uint8_t*)0x7fff001feff3 = t769;
    *(uint8_t*)0x7fff001feff2 = t770;
    *(uint8_t*)0x7fff001feff1 = t771;
    *(uint64_t*)0x7fff001feff0 = v11001;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t772;
    *(uint8_t*)0x7fff001fefee = t773;
    *(uint8_t*)0x7fff001fefed = t774;
    *(uint8_t*)0x7fff001fefec = t775;
    *(uint8_t*)0x7fff001fefeb = t776;
    *(uint8_t*)0x7fff001fefea = t777;
    *(uint8_t*)0x7fff001fefe9 = t778;
    *(uint64_t*)0x7fff001fefe8 = v11009;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t779;
    *(uint8_t*)0x7fff001fefe6 = t780;
    *(uint8_t*)0x7fff001fefe5 = t781;
    *(uint8_t*)0x7fff001fefe4 = t782;
    *(uint8_t*)0x7fff001fefe3 = t783;
    *(uint8_t*)0x7fff001fefe2 = t784;
    *(uint8_t*)0x7fff001fefe1 = t785;
    *(uint64_t*)0x7fff001fefe0 = v11041;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t786;
    *(uint8_t*)0x7fff001fefde = t787;
    *(uint8_t*)0x7fff001fefdd = t788;
    *(uint8_t*)0x7fff001fefdc = t789;
    *(uint8_t*)0x7fff001fefdb = t790;
    *(uint8_t*)0x7fff001fefda = t791;
    *(uint8_t*)0x7fff001fefd9 = t792;
    *(uint64_t*)0x7fff001fefd8 = v11039;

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
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;
```
