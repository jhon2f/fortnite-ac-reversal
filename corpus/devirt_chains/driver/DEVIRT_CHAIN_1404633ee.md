# Devirtualized pseudocode — chain driver_1404633ee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404633ee` |
| seed | `0xb57a18ef4aba8327` |
| insns_emulated | `3918` |
| expected_insns | `1212` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a70` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1176 |
| raw mem_writes | 6426 |
| stmts after lifting | 2472 |
| constant-only writes before fold | 1454 |
| constant-only writes after fold  | 1454 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 797 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a72
```

## CSE common sub-expressions

```
    t1 = (v2904 & v2798)
    t2 = (v2798 >> 0x26)
    t3 = (v3981 & v3979)
    t4 = (v4012 >> 0x22)
    t5 = (v3967 ^ v4052)
    t6 = (v4083 * v3940)
    t7 = (v4100 & v4089)
    t8 = (v4085 >> 0x29)
    t9 = zext<?>(v4146)
   t10 = (v4147 << 0x29)
   t11 = (v4155 | v4104)
   t12 = (v4171 ^ v4169)
   t13 = (v4173 * v4169)
   t14 = (v4184 >> 0x3c)
   t15 = (v4193 >> 0x20)
   t16 = (v4195 >> (zext<64>(extract<7:0>(v4186)) & 0x3f))
   t17 = (v4211 ^ v4209)
   t18 = (v4213 * v4209)
   t19 = (v4224 >> 0x3c)
   t20 = (v4233 >> 0x20)
   t21 = (v4235 >> (zext<64>(extract<7:0>(v4226)) & 0x3f))
   t22 = (v4202 ^ v4180)
   t23 = (v4249 * v4169)
   t24 = (v4242 ^ v4220)
   t25 = (v4260 * v4209)
   t26 = (v4267 ^ v4256)
   t27 = concat(extract<63:8>(v4220), ((v4286 == 1) ? 0x1 : 0x0))
   t28 = (v4303 ^ v4301)
   t29 = (v4305 * v4301)
   t30 = (v4316 >> 0x3c)
   t31 = (v4325 >> 0x20)
   t32 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
   t33 = (v4334 ^ v4312)
   t34 = (v4341 * v4301)
   t35 = (v4348 ^ v4256)
   t36 = concat(extract<63:8>(v4352), ((v4367 == 1) ? 0x1 : 0x0))
   t37 = (v4162 ^ v4375)
   t38 = (v4377 * v4375)
   t39 = (v4388 >> 0x3c)
   t40 = (v4397 >> 0x20)
   t41 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t42 = (v4406 ^ v4384)
   t43 = (v4413 * v4375)
   t44 = (v4420 ^ v4256)
   t45 = zext<?>(v4431)
   t46 = concat(extract<63:8>(v4432), (((v4367 == 1) ? 0x1 : 0x0) & ((v4286 == 1) ? 0x1 : 0x0)))
   t47 = concat(0x0, ((v4449 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4463)
   t49 = zext<?>(v4473)
   t50 = (v3940 * v4052)
   t51 = (v4485 & v4487)
   t52 = (v4496 & v4487)
   t53 = (v4481 >> 0x29)
   t54 = zext<?>(v4520)
   t55 = (v4521 << 0x29)
   t56 = (v4529 | v4498)
   t57 = (v4545 ^ v4543)
   t58 = (v4547 * v4543)
   t59 = (v4558 >> 0x3c)
   t60 = (v4567 >> 0x20)
   t61 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
   t62 = (v4576 ^ v4554)
   t63 = (v4592 ^ v4590)
   t64 = (v4594 * v4590)
   t65 = (v4605 >> 0x3c)
   t66 = (v4614 >> 0x20)
   t67 = (v4616 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t68 = (v4583 * v4543)
   t69 = (v4623 ^ v4601)
   t70 = (v4634 * v4590)
   t71 = (v4630 ^ v4641)
   t72 = concat(extract<63:8>(v4645), ((v4660 == 1) ? 0x1 : 0x0))
   t73 = (v4666 ^ v4664)
   t74 = (v4668 * v4664)
   t75 = (v4679 >> 0x3c)
   t76 = (v4688 >> 0x20)
   t77 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
   t78 = (v4697 ^ v4675)
   t79 = (v4704 * v4664)
   t80 = (v4711 ^ v4641)
   t81 = concat(0x43fefdf9605223, ((v4730 == 1) ? 0x1 : 0x0))
   t82 = (v4536 ^ v4734)
   t83 = (v4736 * v4734)
   t84 = (v4747 >> 0x3c)
   t85 = (v4756 >> 0x20)
   t86 = (v4758 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
   t87 = (v4765 ^ v4743)
   t88 = (v4772 * v4734)
   t89 = (v4779 ^ v4641)
   t90 = concat(0x43fefdf9605223, (((v4730 == 1) ? 0x1 : 0x0) & ((v4660 == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, ((v4805 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4823)
   t93 = zext<?>(v4835)
   t94 = zext<?>(v4843)
   t95 = (v3921 * v4844)
   t96 = (v4855 + v4851)
   t97 = (v4857 + v4877)
   t98 = (v5108 * v4844)
   t99 = (v5131 + v5127)
  t100 = (v5133 + v5155)
  t101 = (v5270 * v4844)
  t102 = (v5282 + v5278)
  t103 = (v5284 + v5308)
  t104 = concat(extract<63:8>(v7152), (v4462 & v4459))
  t105 = (v7161 & v7132)
  t106 = zext<?>(v7171)
  t107 = (v7172 | v7163)
  t108 = (v7187 * v7181)
  t109 = (v7088 * v7181)
  t110 = (v7480 + v7488)
  t111 = (v7544 - v7546)
  t112 = (v7676 * v7488)
  t113 = (v7678 + v7480)
  t114 = (v7777 - v7768)
  t115 = (v7798 & v7789)
  t116 = (v7807 >> 0x23)
  t117 = zext<?>(v7827)
  t118 = zext<?>(v7843)
  t119 = (v7789 & v7779)
  t120 = zext<?>(v7867)
  t121 = (v7868 << 0x23)
  t122 = (v7876 | v7852)
  t123 = (v7890 - v7883)
  t124 = (v7906 & v7908)
  t125 = (v7775 & v7908)
  t126 = (v7766 >> 0x29)
  t127 = zext<?>(v7940)
  t128 = zext<?>(v7956)
  t129 = (v7779 & v7908)
  t130 = zext<?>(v7980)
  t131 = (v7981 << 0x29)
  t132 = (v7989 | v7965)
  t133 = (v7996 - v7883)
  t134 = concat(extract<63:8>(v7883), 0x0)
  t135 = concat(extract<63:8>(v4220), (((v4286 == 1) ? 0x1 : 0x0) & v4459))
  t136 = concat(0x0, (((v4805 == 1) ? 0x1 : 0x0) & v4830))
  t137 = concat(extract<63:8>(v4220), ((((v4286 == 1) ? 0x1 : 0x0) & v4459) & ((v4367 == 1) ? 0x1 : 0x0)))
  t138 = zext<?>(v8205)
  t139 = concat(0x0, ((((v4805 == 1) ? 0x1 : 0x0) & v4830) & ((((v4286 == 1) ? 0x1 : 0x0) & v4459) & ((v4367 == 1) ? 0x1 : 0x0))))
  t140 = concat(extract<63:8>(v8215), (extract<7:0>((v8198 + v8191)) - ((((v4805 == 1) ? 0x1 : 0x0) & v4830) & ((((v4286 == 1) ? 0x1 : 0x0) & v4459) & ((v4367 == 1) ? 0x1 : 0x0)))))
  t141 = concat(0x0, (((~(v8241) & ~(v8245)) == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((((~(v8241) & ~(v8245)) == 1) ? 0x1 : 0x0) - zext<?>(v8264)))
  t143 = concat(0x0, (((((~(v8241) & ~(v8245)) == 1) ? 0x1 : 0x0) - zext<?>(v8264)) << 0x5))
  t144 = concat(extract<63:8>(v8215), ((extract<7:0>((v8198 + v8191)) - ((((v4805 == 1) ? 0x1 : 0x0) & v4830) & ((((v4286 == 1) ? 0x1 : 0x0) & v4459) & ((v4367 == 1) ? 0x1 : 0x0)))) & 0x1f))
  t145 = concat(extract<63:8>(v8215), (((extract<7:0>((v8198 + v8191)) - ((((v4805 == 1) ? 0x1 : 0x0) & v4830) & ((((v4286 == 1) ? 0x1 : 0x0) & v4459) & ((v4367 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v8241) & ~(v8245)) == 1) ? 0x1 : 0x0) - zext<?>(v8264)) << 0x5)))
  t146 = zext<?>(v8320)
  t147 = (v8418 - v8411)
  t148 = (v8428 + v8420)
  t149 = (v9000 * v8998)
  t150 = (v9006 >> 0x20)
  t151 = (v9015 >> 0x3c)
  t152 = (v9008 >> (zext<64>(extract<7:0>(v9017)) & 0x3f))
  t153 = (v9024 ^ v9002)
  t154 = (v9033 * v8998)
  t155 = (v9040 ^ v8994)
  t156 = (v9065 * v9044)
  t157 = -(v9067)
  t158 = (v9083 * v9044)
  t159 = (v9089 ^ v8994)
  t160 = (v9091 ^ v9085)
  t161 = (v9105 * v9044)
  t162 = (v9111 - v9107)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v4054)
  t248 = extract<55:48>(v4054)
  t249 = extract<47:40>(v4054)
  t250 = extract<39:32>(v4054)
  t251 = extract<31:24>(v4054)
  t252 = extract<23:16>(v4054)
  t253 = extract<15:8>(v4054)
  t254 = extract<63:56>(v4052)
  t255 = extract<55:48>(v4052)
  t256 = extract<47:40>(v4052)
  t257 = extract<39:32>(v4052)
  t258 = extract<31:24>(v4052)
  t259 = extract<23:16>(v4052)
  t260 = extract<15:8>(v4052)
  t261 = (extract<31:0>(v4111) + zext<?>(v4140))
  t262 = (v4271 - v4278)
  t263 = extract<63:56>(v4220)
  t264 = extract<55:48>(v4220)
  t265 = extract<47:40>(v4220)
  t266 = extract<39:32>(v4220)
  t267 = extract<31:24>(v4220)
  t268 = extract<23:16>(v4220)
  t269 = extract<15:8>(v4220)
  t270 = (v4352 - v4359)
  t271 = ((v4367 == 1) ? 0x1 : 0x0)
  t272 = extract<31:0>(v4369)
  t273 = (v4424 - v4441)
  t274 = ((v4449 == 1) ? 0x1 : 0x0)
  t275 = extract<31:0>(v4453)
  t276 = (((v4367 == 1) ? 0x1 : 0x0) & ((v4286 == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v4462)
  t278 = extract<31:24>(v4463)
  t279 = extract<23:16>(v4463)
  t280 = extract<15:8>(v4463)
  t281 = (v4463 & extract<31:0>(v4453))
  t282 = extract<31:0>(v4505)
  t283 = (v4645 - v4652)
  t284 = (v4715 - v4722)
  t285 = (v4783 - v4797)
  t286 = (((v4730 == 1) ? 0x1 : 0x0) & ((v4660 == 1) ? 0x1 : 0x0))
  t287 = zext<?>(v4822)
  t288 = extract<31:24>(v4823)
  t289 = extract<23:16>(v4823)
  t290 = extract<15:8>(v4823)
  t291 = (v4823 & extract<31:0>(v4809))
  t292 = (v4835 | v4473)
  t293 = extract<63:56>(v4844)
  t294 = extract<55:48>(v4844)
  t295 = extract<47:40>(v4844)
  t296 = extract<39:32>(v4844)
  t297 = extract<31:24>(v4843)
  t298 = extract<23:16>(v4843)
  t299 = extract<15:8>(v4843)
  t300 = extract<63:56>(v5841)
  t301 = extract<55:48>(v5841)
  t302 = extract<47:40>(v5841)
  t303 = extract<39:32>(v5841)
  t304 = extract<31:24>(v5841)
  t305 = extract<23:16>(v5841)
  t306 = extract<15:8>(v5841)
  t307 = extract<63:56>(v5854)
  t308 = extract<55:48>(v5854)
  t309 = extract<47:40>(v5854)
  t310 = extract<39:32>(v5854)
  t311 = extract<31:24>(v5854)
  t312 = extract<23:16>(v5854)
  t313 = extract<15:8>(v5854)
  t314 = extract<63:56>(v5867)
  t315 = extract<55:48>(v5867)
  t316 = extract<47:40>(v5867)
  t317 = extract<39:32>(v5867)
  t318 = extract<31:24>(v5867)
  t319 = extract<23:16>(v5867)
  t320 = extract<15:8>(v5867)
  t321 = extract<63:56>(v5880)
  t322 = extract<55:48>(v5880)
  t323 = extract<47:40>(v5880)
  t324 = extract<39:32>(v5880)
  t325 = extract<31:24>(v5880)
  t326 = extract<23:16>(v5880)
  t327 = extract<15:8>(v5880)
  t328 = extract<63:56>(v5893)
  t329 = extract<55:48>(v5893)
  t330 = extract<47:40>(v5893)
  t331 = extract<39:32>(v5893)
  t332 = extract<31:24>(v5893)
  t333 = extract<23:16>(v5893)
  t334 = extract<15:8>(v5893)
  t335 = extract<63:56>(v5906)
  t336 = extract<55:48>(v5906)
  t337 = extract<47:40>(v5906)
  t338 = extract<39:32>(v5906)
  t339 = extract<31:24>(v5906)
  t340 = extract<23:16>(v5906)
  t341 = extract<15:8>(v5906)
  t342 = extract<63:56>(v5919)
  t343 = extract<55:48>(v5919)
  t344 = extract<47:40>(v5919)
  t345 = extract<39:32>(v5919)
  t346 = extract<31:24>(v5919)
  t347 = extract<23:16>(v5919)
  t348 = extract<15:8>(v5919)
  t349 = (v4462 & v4459)
  t350 = zext<?>(v7170)
  t351 = extract<63:56>(v7612)
  t352 = extract<55:48>(v7612)
  t353 = extract<47:40>(v7612)
  t354 = extract<39:32>(v7612)
  t355 = extract<31:24>(v7612)
  t356 = extract<23:16>(v7612)
  t357 = extract<15:8>(v7612)
  t358 = extract<31:0>(v7809)
  t359 = (extract<31:0>(v7809) + zext<?>(v7837))
  t360 = (v7800 - v7852)
  t361 = (v7843 - (v7827 + zext<?>(v7861)))
  t362 = extract<31:0>(v7931)
  t363 = (v7917 - v7965)
  t364 = (v7956 - (v7940 + zext<?>(v7974)))
  t365 = extract<31:0>((v8198 + v8191))
  t366 = (((((v4286 == 1) ? 0x1 : 0x0) & v4459) & ((v4367 == 1) ? 0x1 : 0x0)) - extract<7:0>((v8198 + v8191)))
  t367 = (extract<7:0>((v8198 + v8191)) - (extract<7:0>((v8198 + v8191)) - ((((v4805 == 1) ? 0x1 : 0x0) & v4830) & ((((v4286 == 1) ? 0x1 : 0x0) & v4459) & ((v4367 == 1) ? 0x1 : 0x0)))))
  t368 = extract<63:56>(v8057)
  t369 = extract<55:48>(v8057)
  t370 = extract<47:40>(v8057)
  t371 = extract<39:32>(v8057)
  t372 = extract<31:24>(v8057)
  t373 = extract<23:16>(v8057)
  t374 = extract<15:8>(v8057)
  t375 = (((extract<7:0>((v8198 + v8191)) - ((((v4805 == 1) ? 0x1 : 0x0) & v4830) & ((((v4286 == 1) ? 0x1 : 0x0) & v4459) & ((v4367 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v8241) & ~(v8245)) == 1) ? 0x1 : 0x0) - zext<?>(v8264)) << 0x5))
  t376 = zext<?>(v8319)
  t377 = extract<63:56>(v8880)
  t378 = extract<55:48>(v8880)
  t379 = extract<47:40>(v8880)
  t380 = extract<39:32>(v8880)
  t381 = extract<31:24>(v8880)
  t382 = extract<23:16>(v8880)
  t383 = extract<15:8>(v8880)
  t384 = extract<63:56>(v8912)
  t385 = extract<55:48>(v8912)
  t386 = extract<47:40>(v8912)
  t387 = extract<39:32>(v8912)
  t388 = extract<31:24>(v8912)
  t389 = extract<23:16>(v8912)
  t390 = extract<15:8>(v8912)
  t391 = extract<63:56>(v8910)
  t392 = extract<55:48>(v8910)
  t393 = extract<47:40>(v8910)
  t394 = extract<39:32>(v8910)
  t395 = extract<31:24>(v8910)
  t396 = extract<23:16>(v8910)
  t397 = extract<15:8>(v8910)
  t398 = extract<7:0>(v9058)
  t399 = (0x2 * extract<7:0>(v9058))
  t400 = (0x3 * extract<7:0>(v9058))
  t401 = (0x4 * extract<7:0>(v9058))
  t402 = (0x5 * extract<7:0>(v9058))
  t403 = (0x6 * extract<7:0>(v9058))
  t404 = (0x7 * extract<7:0>(v9058))
  t405 = (0x8 * extract<7:0>(v9058))
  t406 = (0x9 * extract<7:0>(v9058))
  t407 = (0xa * extract<7:0>(v9058))
  t408 = (0xb * extract<7:0>(v9058))
  t409 = (0xc * extract<7:0>(v9058))
  t410 = (0xd * extract<7:0>(v9058))
  t411 = (0xe * extract<7:0>(v9058))
  t412 = (0xf * extract<7:0>(v9058))
  t413 = (0x10 * extract<7:0>(v9058))
  t414 = (0x11 * extract<7:0>(v9058))
  t415 = (0x12 * extract<7:0>(v9058))
  t416 = (0x13 * extract<7:0>(v9058))
  t417 = (0x14 * extract<7:0>(v9058))
  t418 = (0x15 * extract<7:0>(v9058))
  t419 = (0x16 * extract<7:0>(v9058))
  t420 = (0x17 * extract<7:0>(v9058))
  t421 = (0x18 * extract<7:0>(v9058))
  t422 = (0x19 * extract<7:0>(v9058))
  t423 = (0x1a * extract<7:0>(v9058))
  t424 = (0x1b * extract<7:0>(v9058))
  t425 = (0x1c * extract<7:0>(v9058))
  t426 = (0x1d * extract<7:0>(v9058))
  t427 = (0x1e * extract<7:0>(v9058))
  t428 = (0x1f * extract<7:0>(v9058))
  t429 = (0x20 * extract<7:0>(v9058))
  t430 = (0x21 * extract<7:0>(v9058))
  t431 = (0x22 * extract<7:0>(v9058))
  t432 = (0x23 * extract<7:0>(v9058))
  t433 = (0x24 * extract<7:0>(v9058))
  t434 = (0x25 * extract<7:0>(v9058))
  t435 = (0x26 * extract<7:0>(v9058))
  t436 = (0x27 * extract<7:0>(v9058))
  t437 = (0x28 * extract<7:0>(v9058))
  t438 = (0x29 * extract<7:0>(v9058))
  t439 = (0x2a * extract<7:0>(v9058))
  t440 = (0x2b * extract<7:0>(v9058))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab6558: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a71ea2: mov rbp, rsp
    rbp = v2770;

    // 0x140a71eb1: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140a71eb9: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140a71ec1: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x140a71ec9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140a71ede: mov r10, rcx
    r10 = v2804;

    // 0x140a71f31: mov rdx, rcx
    rdx = v2894;

    // 0x140a71f3e: mov rcx, r11
    rcx = v2796;

    // 0x140a71f44: and rax, r9
    rax = t1;

    // 0x140a71f4b: mov rcx, r11
    rcx = v2796;

    // 0x140a71f5d: shr r9, 0x26
    r9 = t2;

    // 0x140a71f79: mov rbx, rdx
    rbx = v2902;

    // 0x140a71f83: mov rcx, r9
    rcx = v2961;

    // 0x140a71f8a: add rcx, rax
    rcx = v2922;

    // 0x140a71f9b: mov rax, rbx
    rax = v3027;

    // 0x140a71fa1: mov r9, rcx
    r9 = v3019;

    // 0x140a71fa4: mov r14, rcx
    r14 = v3019;

    // 0x140a71faa: add rcx, rbx
    rcx = v3027;

    // 0x140a71fb4: mov r10, r14
    r10 = v3044;

    // 0x140a71fb7: mov rdx, r14
    rdx = v3044;

    // 0x140a71fe0: mov rax, rbx
    rax = v3120;

    // 0x140a71fea: mov rcx, rax
    rcx = v3149;

    // 0x140a71ff1: mov r15, rax
    r15 = v3149;

    // 0x140a72008: mov r13, rbx
    r13 = v3120;

    // 0x140a72012: mov rcx, r13
    rcx = v3196;

    // 0x140a72019: mov r14, r13
    r14 = v3196;

    // 0x140a72050: mov r15, rbx
    r15 = v3120;

    // 0x140a7205a: mov rcx, r15
    rcx = v3274;

    // 0x140a72061: mov r12, r15
    r12 = v3274;

    // 0x140a7209b: mov rcx, rbx
    rcx = v3346;

    // 0x140a720a2: mov r15, rbx
    r15 = v3346;

    // 0x140a720a9: shr r15, cl
    r15 = v3361;

    // 0x140a720e7: lea rax, [rsi + rdx]
    rax = v3428;

    // 0x140a72113: mov rax, rsi
    rax = v3495;

    // 0x140a7211d: mov rcx, rax
    rcx = v3513;

    // 0x140a72124: mov r9, rax
    r9 = v3513;

    // 0x140a7212b: shr r9, cl
    r9 = v3528;

    // 0x140a7213b: mov r14, rsi
    r14 = v3495;

    // 0x140a72145: mov rcx, r14
    rcx = v3560;

    // 0x140a7214c: mov r8, r14
    r8 = v3560;

    // 0x140a72181: mov r9, rsi
    r9 = v3495;

    // 0x140a7218b: mov rcx, r9
    rcx = v3638;

    // 0x140a72192: mov r10, r9
    r10 = v3638;

    // 0x140a721cc: mov rcx, rsi
    rcx = v3710;

    // 0x140a721d3: mov r9, rsi
    r9 = v3710;

    // 0x140a72216: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2826;

    // 0x140a7221a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2971;

    // 0x140a72261: mov rax, rsi
    rax = v3818;

    // 0x140a722af: mov r11, qword ptr [rbp - 0x38]
    r11 = v2673;

    // 0x140a722b3: mov rdx, qword ptr [r11 + 0x100]
    rdx = v2055;

    // 0x140a722c4: mov rcx, rdx
    rcx = v3977;

    // 0x140a722c7: and rcx, rax
    rcx = t3;

    // 0x140a722ca: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2796;

    // 0x140a722d8: mov rcx, rdi
    rcx = v3990;

    // 0x140a722df: mov rsi, rdx
    rsi = v3977;

    // 0x140a722e5: shr rsi, 0x22
    rsi = t4;

    // 0x140a722f2: add rsi, rax
    rsi = v3999;

    // 0x140a722f5: mov r11, qword ptr [r11 + 0x50]
    r11 = v2054;

    // 0x140a722f9: xor r8, r11
    r8 = t5;

    // 0x140a7230a: mov rax, r8
    rax = v4054;

    // 0x140a7230d: imul rax, r10
    rax = t6;

    // 0x140a7231b: mov rdx, rsi
    rdx = v4044;

    // 0x140a72321: lea rcx, [rax + rsi]
    rcx = v4085;

    // 0x140a72325: mov r8, rsi
    r8 = v4044;

    // 0x140a72328: and rcx, rdi
    rcx = t7;

    // 0x140a7232b: shr rax, 0x29
    rax = t8;

    // 0x140a7232f: mov rbx, rsi
    rbx = v4044;

    // 0x140a72340: adc eax, ebx
    rax = t9;

    // 0x140a72342: shl rax, 0x29
    rax = t10;

    // 0x140a72346: or rax, rcx
    rax = t11;

    // 0x140a72353: mov rdx, rax
    rdx = v4162;

    // 0x140a72356: xor rdx, r13
    rdx = t12;

    // 0x140a72359: imul rdx, r13
    rdx = t13;

    // 0x140a7235d: mov rcx, rdx
    rcx = v4180;

    // 0x140a72360: shr rcx, 0x3c
    rcx = t14;

    // 0x140a72364: mov rsi, rdx
    rsi = v4180;

    // 0x140a72367: shr rsi, 0x20
    rsi = t15;

    // 0x140a7236b: shr rsi, cl
    rsi = t16;

    // 0x140a72378: mov r12, rax
    r12 = v4162;

    // 0x140a7237b: xor r12, rdi
    r12 = t17;

    // 0x140a7237e: imul r12, rdi
    r12 = t18;

    // 0x140a72382: mov rcx, r12
    rcx = v4220;

    // 0x140a72385: shr rcx, 0x3c
    rcx = t19;

    // 0x140a72389: mov r14, r12
    r14 = v4220;

    // 0x140a7238c: shr r14, 0x20
    r14 = t20;

    // 0x140a72390: shr r14, cl
    r14 = t21;

    // 0x140a72393: xor rsi, rdx
    rsi = t22;

    // 0x140a72396: imul rsi, r13
    rsi = t23;

    // 0x140a7239a: xor r14, r12
    r14 = t24;

    // 0x140a7239d: imul r14, rdi
    r14 = t25;

    // 0x140a723a1: xor r14, rsi
    r14 = t26;

    // 0x140a723b1: sete r12b
    r12 = t27;

    // 0x140a723c6: mov rdi, rax
    rdi = v4162;

    // 0x140a723c9: xor rdi, rdx
    rdi = t28;

    // 0x140a723cc: imul rdi, rdx
    rdi = t29;

    // 0x140a723d0: mov rcx, rdi
    rcx = v4312;

    // 0x140a723d3: shr rcx, 0x3c
    rcx = t30;

    // 0x140a723d7: mov r14, rdi
    r14 = v4312;

    // 0x140a723da: shr r14, 0x20
    r14 = t31;

    // 0x140a723de: shr r14, cl
    r14 = t32;

    // 0x140a723e1: xor r14, rdi
    r14 = t33;

    // 0x140a723e4: imul r14, rdx
    r14 = t34;

    // 0x140a723e8: xor r14, rsi
    r14 = t35;

    // 0x140a723f8: sete r14b
    r14 = t36;

    // 0x140a7240a: xor rax, rdx
    rax = t37;

    // 0x140a7240d: imul rax, rdx
    rax = t38;

    // 0x140a72411: mov rcx, rax
    rcx = v4384;

    // 0x140a72414: shr rcx, 0x3c
    rcx = t39;

    // 0x140a72418: mov rdi, rax
    rdi = v4384;

    // 0x140a7241b: shr rdi, 0x20
    rdi = t40;

    // 0x140a7241f: shr rdi, cl
    rdi = t41;

    // 0x140a72422: xor rdi, rax
    rdi = t42;

    // 0x140a72425: imul rdi, rdx
    rdi = t43;

    // 0x140a72429: xor rdi, rsi
    rdi = t44;

    // 0x140a7242c: mov eax, r14d
    rax = t45;

    // 0x140a7242f: and al, r12b
    rax = t46;

    // 0x140a72444: sete cl
    rcx = t47;

    // 0x140a7244a: movzx r14d, al
    r14 = t48;

    // 0x140a72455: and r14d, ecx
    r14 = t49;

    // 0x140a72458: imul r10, r11
    r10 = t50;

    // 0x140a7245c: mov rax, r10
    rax = v4481;

    // 0x140a72469: and rax, rdx
    rax = t51;

    // 0x140a7246c: lea rcx, [r10 + r8]
    rcx = v4481;

    // 0x140a72470: and rcx, rdx
    rcx = t52;

    // 0x140a72473: shr r10, 0x29
    r10 = t53;

    // 0x140a7247a: adc r10d, ebx
    r10 = t54;

    // 0x140a7247d: shl r10, 0x29
    r10 = t55;

    // 0x140a72481: or r10, rcx
    r10 = t56;

    // 0x140a7248e: mov rax, r10
    rax = v4536;

    // 0x140a72491: xor rax, r13
    rax = t57;

    // 0x140a72494: imul rax, r13
    rax = t58;

    // 0x140a72498: mov rcx, rax
    rcx = v4554;

    // 0x140a7249b: shr rcx, 0x3c
    rcx = t59;

    // 0x140a7249f: mov r12, rax
    r12 = v4554;

    // 0x140a724a2: shr r12, 0x20
    r12 = t60;

    // 0x140a724a6: shr r12, cl
    r12 = t61;

    // 0x140a724a9: xor r12, rax
    r12 = t62;

    // 0x140a724b6: mov rdx, r10
    rdx = v4536;

    // 0x140a724b9: xor rdx, rax
    rdx = t63;

    // 0x140a724bc: imul rdx, rax
    rdx = t64;

    // 0x140a724c0: mov rcx, rdx
    rcx = v4601;

    // 0x140a724c3: shr rcx, 0x3c
    rcx = t65;

    // 0x140a724c7: mov rbx, rdx
    rbx = v4601;

    // 0x140a724ca: shr rbx, 0x20
    rbx = t66;

    // 0x140a724ce: shr rbx, cl
    rbx = t67;

    // 0x140a724d1: imul r12, r13
    r12 = t68;

    // 0x140a724d5: xor rbx, rdx
    rbx = t69;

    // 0x140a724d8: imul rbx, rax
    rbx = t70;

    // 0x140a724dc: xor r12, rbx
    r12 = t71;

    // 0x140a724ec: sete r12b
    r12 = t72;

    // 0x140a724fa: mov rdx, r10
    rdx = v4536;

    // 0x140a724fd: xor rdx, rax
    rdx = t73;

    // 0x140a72500: imul rdx, rax
    rdx = t74;

    // 0x140a72504: mov rcx, rdx
    rcx = v4675;

    // 0x140a72507: shr rcx, 0x3c
    rcx = t75;

    // 0x140a7250b: mov rsi, rdx
    rsi = v4675;

    // 0x140a7250e: shr rsi, 0x20
    rsi = t76;

    // 0x140a72512: shr rsi, cl
    rsi = t77;

    // 0x140a72515: xor rsi, rdx
    rsi = t78;

    // 0x140a72518: imul rsi, rax
    rsi = t79;

    // 0x140a7251c: xor rsi, rbx
    rsi = t80;

    // 0x140a7252c: sete al
    rax = t81;

    // 0x140a72539: xor r10, rdx
    r10 = t82;

    // 0x140a7253c: imul r10, rdx
    r10 = t83;

    // 0x140a72540: mov rcx, r10
    rcx = v4743;

    // 0x140a72543: shr rcx, 0x3c
    rcx = t84;

    // 0x140a72547: mov rsi, r10
    rsi = v4743;

    // 0x140a7254a: shr rsi, 0x20
    rsi = t85;

    // 0x140a7254e: shr rsi, cl
    rsi = t86;

    // 0x140a72551: xor rsi, r10
    rsi = t87;

    // 0x140a72554: imul rsi, rdx
    rsi = t88;

    // 0x140a72558: xor rsi, rbx
    rsi = t89;

    // 0x140a7255b: and al, r12b
    rax = t90;

    // 0x140a72570: sete cl
    rcx = t91;

    // 0x140a7257a: movzx eax, al
    rax = t92;

    // 0x140a72583: mov r11d, eax
    r11 = t92;

    // 0x140a72586: and r11d, ecx
    r11 = t93;

    // 0x140a72589: or r11d, r14d
    r11 = t94;

    // 0x140a7258c: imul r15, r11
    r15 = t95;

    // 0x140a7259a: add rcx, r15
    rcx = t96;

    // 0x140a7259d: mov r15, qword ptr [rbp - 0x18]
    r15 = v2804;

    // 0x140a725a1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3830;

    // 0x140a725a5: add r15, rdi
    r15 = v4865;

    // 0x140a725ab: mov r8, r15
    r8 = v4869;

    // 0x140a725ae: add rcx, r9
    rcx = t97;

    // 0x140a725c2: mov r15, qword ptr [rbp - 0x80]
    r15 = v2800;

    // 0x140a725cc: mov r13, rdx
    r13 = v4918;

    // 0x140a725e0: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x140a725e4: mov rax, qword ptr [rax + 0xa8]
    rax = v2315;

    // 0x140a72614: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2794;

    // 0x140a7261e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2971;

    // 0x140a72625: sub rsi, rdi
    rsi = v5001;

    // 0x140a72628: sub rsi, rcx
    rsi = v5009;

    // 0x140a7262e: add r8, rcx
    r8 = v5025;

    // 0x140a72635: add r8, rsi
    r8 = v5033;

    // 0x140a72663: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2826;

    // 0x140a7266e: mov r8, rdi
    r8 = v5096;

    // 0x140a72682: imul rdi, r11
    rdi = t98;

    // 0x140a72690: add r8, rdi
    r8 = t99;

    // 0x140a72693: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3800;

    // 0x140a7269e: add rax, rsi
    rax = v5066;

    // 0x140a726a4: add r8, rdx
    r8 = t100;

    // 0x140a726aa: sub rcx, rsi
    rcx = v5171;

    // 0x140a726ad: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3887;

    // 0x140a726b5: sub rcx, r8
    rcx = v5179;

    // 0x140a726bb: add rax, r8
    rax = v5201;

    // 0x140a726c6: add rax, rcx
    rax = v5209;

    // 0x140a726ea: imul rcx, r11
    rcx = t101;

    // 0x140a726f8: add rdx, rcx
    rdx = t102;

    // 0x140a726ff: mov r12, rdi
    r12 = v5141;

    // 0x140a72702: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4924;

    // 0x140a72706: add rcx, r14
    rcx = v5298;

    // 0x140a7270c: add rdx, rax
    rdx = t103;

    // 0x140a7270f: mov rax, qword ptr [rbp - 0x48]
    rax = v4944;

    // 0x140a72716: sub r9, r14
    r9 = v5326;

    // 0x140a72720: sub r9, rdx
    r9 = v5334;

    // 0x140a72723: add rcx, rdx
    rcx = v5342;

    // 0x140a7272a: add rcx, r9
    rcx = v5362;

    // 0x140a7274b: mov r14, r15
    r14 = v4908;

    // 0x140a72772: mov r11, rsi
    r11 = v5187;

    // 0x140a72775: add rcx, rdx
    rcx = v5441;

    // 0x140a72786: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2796;

    // 0x140a7278d: mov rax, rdx
    rax = v5476;

    // 0x140a72790: xor rax, rsi
    rax = v5474;

    // 0x140a72797: mov rcx, rax
    rcx = v5487;

    // 0x140a7279e: mov r9, rax
    r9 = v5487;

    // 0x140a727b2: mov r8, rdx
    r8 = v5476;

    // 0x140a727b5: mov r15, rdx
    r15 = v5476;

    // 0x140a727b8: xor r8, rdi
    r8 = v5516;

    // 0x140a727bf: mov rcx, r8
    rcx = v5529;

    // 0x140a727c6: mov rdx, r8
    rdx = v5529;

    // 0x140a727e8: mov rdi, r15
    rdi = v5520;

    // 0x140a727eb: xor rdi, rsi
    rdi = v5580;

    // 0x140a727f2: mov rcx, rdi
    rcx = v5591;

    // 0x140a727f9: mov rax, rdi
    rax = v5591;

    // 0x140a72817: mov rdi, r15
    rdi = v5520;

    // 0x140a7281a: xor rdi, rsi
    rdi = v5638;

    // 0x140a72821: mov rcx, rdi
    rcx = v5649;

    // 0x140a72828: mov r8, rdi
    r8 = v5649;

    // 0x140a7287f: mov rdi, r15
    rdi = v5520;

    // 0x140a72882: xor rdi, rax
    rdi = v5758;

    // 0x140a72889: mov rcx, rdi
    rcx = v5769;

    // 0x140a72890: mov r8, rdi
    r8 = v5769;

    // 0x140a728b1: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x140a728b5: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140a728bc: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140a728c7: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140a728d2: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140a728e0: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x140a728ee: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x140a728fc: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x140a7290a: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x140a72922: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5045;

    // 0x140a72946: mov r9, r10
    r9 = v5964;

    // 0x140a72949: sub r9, rsi
    r9 = v5966;

    // 0x140a72950: add r9, rsi
    r9 = v5960;

    // 0x140a72967: sub rcx, r9
    rcx = v6008;

    // 0x140a7296e: mov r14, rcx
    r14 = v6018;

    // 0x140a72978: sub r10, r9
    r10 = v5964;

    // 0x140a7297b: sub r10, rcx
    r10 = v6035;

    // 0x140a72988: mov rdx, r13
    rdx = v5936;

    // 0x140a7298b: xor rdx, rax
    rdx = v6051;

    // 0x140a72992: mov rcx, rdx
    rcx = v6062;

    // 0x140a72999: mov rsi, rdx
    rsi = v6062;

    // 0x140a729b0: mov r12, r13
    r12 = v5936;

    // 0x140a729b3: xor r12, rbx
    r12 = v6098;

    // 0x140a729ba: mov rcx, r12
    rcx = v6109;

    // 0x140a729c1: mov rdx, r12
    rdx = v6109;

    // 0x140a729e3: mov rbx, r13
    rbx = v5936;

    // 0x140a729e6: xor rbx, rax
    rbx = v6160;

    // 0x140a729ed: mov rcx, rbx
    rcx = v6171;

    // 0x140a729f4: mov r12, rbx
    r12 = v6171;

    // 0x140a72a22: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4844;

    // 0x140a72a2d: mov rdi, r10
    rdi = v6043;

    // 0x140a72a44: mov r8, r13
    r8 = v5936;

    // 0x140a72a47: xor r8, rdx
    r8 = v6271;

    // 0x140a72a4e: mov rcx, r8
    rcx = v6282;

    // 0x140a72a55: mov r12, r8
    r12 = v6282;

    // 0x140a72a66: mov rcx, r11
    rcx = v5453;

    // 0x140a72a88: mov rbx, rdx
    rbx = v6354;

    // 0x140a72a99: mov rdx, r13
    rdx = v5936;

    // 0x140a72a9c: xor rdx, rax
    rdx = v6374;

    // 0x140a72aa3: mov rcx, rdx
    rcx = v6385;

    // 0x140a72aaa: mov r8, rdx
    r8 = v6385;

    // 0x140a72abe: sub r8, r9
    r8 = v6425;

    // 0x140a72ac1: sub r8, r14
    r8 = v6432;

    // 0x140a72ac4: sub r8, rdi
    r8 = v6440;

    // 0x140a72ae5: mov rdx, r15
    rdx = v5520;

    // 0x140a72ae8: mov r12, r15
    r12 = v5520;

    // 0x140a72aeb: xor r12, r11
    r12 = v6477;

    // 0x140a72af2: mov rcx, r12
    rcx = v6490;

    // 0x140a72af9: mov r15, r12
    r15 = v6490;

    // 0x140a72b0d: mov rax, rdx
    rax = v6479;

    // 0x140a72b10: mov r14, rdx
    r14 = v6479;

    // 0x140a72b13: xor rax, r8
    rax = v6519;

    // 0x140a72b1a: mov rcx, rax
    rcx = v6532;

    // 0x140a72b21: mov rdx, rax
    rdx = v6532;

    // 0x140a72b53: mov r11, r14
    r11 = v6523;

    // 0x140a72b56: xor r11, r8
    r11 = v6599;

    // 0x140a72b5d: mov rcx, r11
    rcx = v6610;

    // 0x140a72b64: mov r15, r11
    r15 = v6610;

    // 0x140a72b6b: shr r15, cl
    r15 = v6625;

    // 0x140a72b89: mov r15, qword ptr [rbp - 0x60]
    r15 = v4920;

    // 0x140a72b94: sub r10, rdi
    r10 = v6043;

    // 0x140a72b97: sub r10, rsi
    r10 = v6681;

    // 0x140a72bb3: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5232;

    // 0x140a72bcc: mov rdi, r14
    rdi = v6523;

    // 0x140a72bcf: mov r11, r14
    r11 = v6523;

    // 0x140a72bd2: xor r11, r8
    r11 = v6740;

    // 0x140a72bd9: mov rcx, r11
    rcx = v6753;

    // 0x140a72be0: mov r14, r11
    r14 = v6753;

    // 0x140a72bf4: mov r12, qword ptr [rbp - 0x10]
    r12 = v5374;

    // 0x140a72bf8: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5455;

    // 0x140a72c27: mov r11, rcx
    r11 = v6840;

    // 0x140a72c38: mov r8, rdi
    r8 = v6742;

    // 0x140a72c3b: xor r8, rax
    r8 = v6860;

    // 0x140a72c42: mov rcx, r8
    rcx = v6871;

    // 0x140a72c49: mov rdi, r8
    rdi = v6871;

    // 0x140a72c61: mov rax, rdi
    rax = v6911;

    // 0x140a72c64: sub rax, r9
    rax = v6929;

    // 0x140a72c67: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6018;

    // 0x140a72c6e: sub rax, rdx
    rax = v6931;

    // 0x140a72c71: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6258;

    // 0x140a72c78: sub rax, rdi
    rax = v6941;

    // 0x140a72c7b: sub rax, rsi
    rax = v6951;

    // 0x140a72c7e: sub rax, r10
    rax = v6959;

    // 0x140a72c8e: add r9, qword ptr [rbp - 0x30]
    r9 = v5828;

    // 0x140a72c92: add r9, rdx
    r9 = v6985;

    // 0x140a72c95: add r9, rdi
    r9 = v6993;

    // 0x140a72c98: add r9, rsi
    r9 = v7001;

    // 0x140a72c9b: add r9, r10
    r9 = v7009;

    // 0x140a72caf: add rax, rcx
    rax = v7027;

    // 0x140a72cb2: mov r15, rax
    r15 = v7039;

    // 0x140a72cb9: mov r14, qword ptr [rbp - 0x80]
    r14 = v2800;

    // 0x140a72cc6: mov rax, r13
    rax = v5936;

    // 0x140a72ccc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5841;

    // 0x140a72cd3: mov rsi, rdx
    rsi = v7088;

    // 0x140a72cd6: sub rsi, rax
    rsi = v7090;

    // 0x140a72cd9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5942;

    // 0x140a72ce1: add rsi, rax
    rsi = v7081;

    // 0x140a72cf6: mov rax, qword ptr [rbp - 0x78]
    rax = v2992;

    // 0x140a72d01: or r9, rax
    r9 = v7136;

    // 0x140a72d04: mov ecx, dword ptr [rbp - 0x9c]
    rcx = t48;

    // 0x140a72d0a: and cl, byte ptr [rbp - 0x3c]
    rcx = t104;

    // 0x140a72d0d: mov rax, qword ptr [rbp - 0x100]
    rax = v4054;

    // 0x140a72d14: and rax, rdi
    rax = t105;

    // 0x140a72d17: movzx r10d, cl
    r10 = t106;

    // 0x140a72d1b: or r10, rax
    r10 = t107;

    // 0x140a72d2c: mov r11, r10
    r11 = v7174;

    // 0x140a72d2f: imul r11, rax
    r11 = t108;

    // 0x140a72d33: imul rdx, rax
    rdx = t109;

    // 0x140a72d37: sub r9, rsi
    r9 = v7183;

    // 0x140a72d3a: mov r8, qword ptr [rbp - 0x88]
    r8 = v3800;

    // 0x140a72d4e: mov rax, r13
    rax = v5936;

    // 0x140a72d54: sub rax, rsi
    rax = v7230;

    // 0x140a72d57: sub rax, r9
    rax = v7237;

    // 0x140a72d5a: mov rcx, rdx
    rcx = v7193;

    // 0x140a72d5d: sub rcx, rsi
    rcx = v7253;

    // 0x140a72d64: sub rcx, r9
    rcx = v7255;

    // 0x140a72d67: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5990;

    // 0x140a72d6f: add rdx, rax
    rdx = v7275;

    // 0x140a72d72: sub rcx, rax
    rcx = v7265;

    // 0x140a72d75: sub r11, rdx
    r11 = v7189;

    // 0x140a72d78: mov r9, qword ptr [rbp - 0x58]
    r9 = v6238;

    // 0x140a72d80: sub r10, rdx
    r10 = v7174;

    // 0x140a72d83: add rdx, r11
    rdx = v7305;

    // 0x140a72d86: sub r10, r11
    r10 = v7309;

    // 0x140a72d89: sub rcx, r11
    rcx = v7287;

    // 0x140a72d8c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6354;

    // 0x140a72d94: add rdx, r10
    rdx = v7343;

    // 0x140a72d97: sub rcx, r10
    rcx = v7333;

    // 0x140a72d9a: mov rax, qword ptr [rbp - 0x10]
    rax = v6840;

    // 0x140a72d9e: or rax, qword ptr [rbp - 0x18]
    rax = v6697;

    // 0x140a72daa: add rcx, rdx
    rcx = v7347;

    // 0x140a72dad: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x140a72dc4: mov rcx, r14
    rcx = v7060;

    // 0x140a72de7: mov r15, r8
    r15 = v7205;

    // 0x140a72dea: or r15, rbx
    r15 = v7100;

    // 0x140a72df1: add r10, rdx
    r10 = v7423;

    // 0x140a72e01: mov rax, qword ptr [rbp - 0xf8]
    rax = v4052;

    // 0x140a72e08: lea r11, [rbx + rax]
    r11 = t110;

    // 0x140a72e20: sub rdx, r11
    rdx = v7505;

    // 0x140a72e32: mov r8, rcx
    r8 = v7421;

    // 0x140a72e3a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5854;

    // 0x140a72e41: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5893;

    // 0x140a72e48: sub rcx, rsi
    rcx = t111;

    // 0x140a72e4b: or r9, rdi
    r9 = v7341;

    // 0x140a72e52: or r9, qword ptr [rbp - 0x28]
    r9 = v7365;

    // 0x140a72e5f: or rdx, r9
    rdx = v7567;

    // 0x140a72e6a: add rcx, rsi
    rcx = v7546;

    // 0x140a72e7f: mov r12, r8
    r12 = v7533;

    // 0x140a72e85: sub rdx, r11
    rdx = v7642;

    // 0x140a72e88: sub rdx, r14
    rdx = v7650;

    // 0x140a72ea2: imul rdx, rax
    rdx = t112;

    // 0x140a72ea6: add rdx, rbx
    rdx = t113;

    // 0x140a72ea9: sub rdx, r11
    rdx = v7682;

    // 0x140a72eac: add r11, r10
    r11 = v7470;

    // 0x140a72eaf: sub rdx, r14
    rdx = v7690;

    // 0x140a72eb2: add r11, r14
    r11 = v7698;

    // 0x140a72eba: sub rdx, rdi
    rdx = v7706;

    // 0x140a72ebd: add r11, rdi
    r11 = v7714;

    // 0x140a72ed2: add r10, rdx
    r10 = v7744;

    // 0x140a72ed5: mov rdx, r13
    rdx = v5936;

    // 0x140a72ed8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5906;

    // 0x140a72edf: or rdx, rcx
    rdx = v7766;

    // 0x140a72ee2: lea r14, [rcx + r13]
    r14 = v7766;

    // 0x140a72ee6: mov r11, r14
    r11 = v7775;

    // 0x140a72ee9: sub r11, rdx
    r11 = t114;

    // 0x140a72eec: mov rdx, r13
    rdx = v5936;

    // 0x140a72efc: mov rdi, r14
    rdi = v7775;

    // 0x140a72eff: and rdi, rsi
    rdi = t115;

    // 0x140a72f02: mov r8, rcx
    r8 = v7766;

    // 0x140a72f05: shr r8, 0x23
    r8 = t116;

    // 0x140a72f09: mov rbx, r13
    rbx = v5936;

    // 0x140a72f12: or eax, r8d
    rax = t117;

    // 0x140a72f18: adc ebx, r8d
    rbx = t118;

    // 0x140a72f1b: and rsi, r11
    rsi = t119;

    // 0x140a72f21: sbb ebx, eax
    rbx = t120;

    // 0x140a72f23: shl rbx, 0x23
    rbx = t121;

    // 0x140a72f27: or rbx, rsi
    rbx = t122;

    // 0x140a72f2a: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5867;

    // 0x140a72f31: sub r8, rbx
    r8 = t123;

    // 0x140a72f34: mov rdi, r15
    rdi = v7459;

    // 0x140a72f3b: mov rax, rcx
    rax = v7766;

    // 0x140a72f48: and rax, rsi
    rax = t124;

    // 0x140a72f4b: and r14, rsi
    r14 = t125;

    // 0x140a72f52: shr rcx, 0x29
    rcx = t126;

    // 0x140a72f59: or edx, ecx
    rdx = t127;

    // 0x140a72f5e: adc r13d, ecx
    r13 = t128;

    // 0x140a72f61: and r11, rsi
    r11 = t129;

    // 0x140a72f67: sbb r13d, edx
    r13 = t130;

    // 0x140a72f6a: shl r13, 0x29
    r13 = t131;

    // 0x140a72f6e: or r13, r11
    r13 = t132;

    // 0x140a72f71: sub r13, rbx
    r13 = t133;

    // 0x140a72f74: lea rax, [rdi + rbx]
    rax = v7883;

    // 0x140a72f78: sub r13, rdi
    r13 = v8003;

    // 0x140a72f7b: mov r11, r8
    r11 = v7892;

    // 0x140a72f7e: sub r11, rdi
    r11 = v8021;

    // 0x140a72f81: mov r14, qword ptr [rbp - 0x20]
    r14 = v5990;

    // 0x140a72f89: add rax, r13
    rax = v8011;

    // 0x140a72f8c: sub r11, r13
    r11 = v8023;

    // 0x140a72f93: add r11, rax
    r11 = v8037;

    // 0x140a72f96: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3432;

    // 0x140a72fa0: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3778;

    // 0x140a72fb5: mov rdi, rsi
    rdi = v8092;

    // 0x140a72fb8: mov rsi, rdx
    rsi = v8067;

    // 0x140a72fc3: seta bl
    rbx = t134;

    // 0x140a72fc8: sbb bl, 0
    rbx = t134;

    // 0x140a72fcb: shl bl, 5
    rbx = t134;

    // 0x140a72fd3: mov rax, qword ptr [rbp - 0x130]
    rax = v3044;

    // 0x140a72fe7: or rdx, rax
    rdx = v8164;

    // 0x140a72fea: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4288;

    // 0x140a72ff1: and sil, byte ptr [rbp - 0x3c]
    rsi = t135;

    // 0x140a72ff5: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4809;

    // 0x140a72ffc: and dil, byte ptr [rbp - 0xa0]
    rdi = t136;

    // 0x140a73003: and sil, byte ptr [rbp - 4]
    rsi = t137;

    // 0x140a73007: lea eax, [rsi + rdi]
    rax = t138;

    // 0x140a7300a: and dil, sil
    rdi = t139;

    // 0x140a7300d: mov ebx, eax
    rbx = t138;

    // 0x140a7300f: sub bl, dil
    rbx = t140;

    // 0x140a73012: mov r8, qword ptr [rbp - 0x90]
    r8 = v2796;

    // 0x140a73019: sub r8, rdx
    r8 = v8225;

    // 0x140a73023: seta dil
    rdi = t141;

    // 0x140a73027: mov r13, qword ptr [rbp - 0x38]
    r13 = v2673;

    // 0x140a73031: sbb dil, 0
    rdi = t142;

    // 0x140a7303c: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4044;

    // 0x140a73046: shl dil, 5
    rdi = t143;

    // 0x140a7304a: and bl, 0x1f
    rbx = t144;

    // 0x140a7304d: or bl, dil
    rbx = t145;

    // 0x140a73050: movzx eax, bl
    rax = t146;

    // 0x140a73053: or rax, rsi
    rax = v8321;

    // 0x140a73056: sub rax, rdx
    rax = v8323;

    // 0x140a73059: add rdx, r15
    rdx = v8235;

    // 0x140a7305c: sub rax, r15
    rax = v8330;

    // 0x140a7305f: mov rdi, r8
    rdi = v8227;

    // 0x140a73062: sub rdi, r15
    rdi = v8354;

    // 0x140a73069: mov r8, r14
    r8 = v8031;

    // 0x140a7306c: add rdx, rax
    rdx = v8364;

    // 0x140a7306f: sub rdi, rax
    rdi = v8356;

    // 0x140a73076: add rdi, rdx
    rdi = v8370;

    // 0x140a7308d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5880;

    // 0x140a73094: sub rcx, rax
    rcx = t147;

    // 0x140a730a1: add rdx, rcx
    rdx = t148;

    // 0x140a730a4: mov r14, qword ptr [rbp - 0x18]
    r14 = v6697;

    // 0x140a730a8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3800;

    // 0x140a730af: or r14, rcx
    r14 = v8440;

    // 0x140a730bc: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5942;

    // 0x140a730ce: lea r9, [rdi + r11]
    r9 = v8457;

    // 0x140a730d6: sub rdi, r9
    rdi = v8453;

    // 0x140a730e3: add r10, rdi
    r10 = v8473;

    // 0x140a730e6: mov rcx, r8
    rcx = v8368;

    // 0x140a730ed: or rcx, rsi
    rcx = v8451;

    // 0x140a730f0: mov r15, qword ptr [rbp - 0x10]
    r15 = v6840;

    // 0x140a730f4: or rcx, r15
    rcx = v8496;

    // 0x140a730f7: or rcx, r14
    rcx = v8442;

    // 0x140a730fa: mov r8, qword ptr [rbp - 0x58]
    r8 = v6238;

    // 0x140a730fe: or rcx, r8
    rcx = v8512;

    // 0x140a73101: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6354;

    // 0x140a73105: or rcx, rbx
    rcx = v8521;

    // 0x140a73119: add rdx, rcx
    rdx = v8536;

    // 0x140a73123: mov rax, qword ptr [rbp - 0xe8]
    rax = v5919;

    // 0x140a7312a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6725;

    // 0x140a7312e: sub rax, rcx
    rax = v8563;

    // 0x140a73136: add rax, rcx
    rax = v8565;

    // 0x140a7314a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5714;

    // 0x140a73154: mov rdx, r14
    rdx = v8442;

    // 0x140a73157: or rdx, r8
    rdx = v8512;

    // 0x140a7315e: mov rax, qword ptr [rbp - 0x68]
    rax = v6911;

    // 0x140a73165: sub rax, rdx
    rax = v8625;

    // 0x140a73168: mov r14, rax
    r14 = v8633;

    // 0x140a73180: add rcx, rdx
    rcx = v8657;

    // 0x140a73183: mov rdx, rcx
    rdx = v8665;

    // 0x140a73193: add rcx, rax
    rcx = v8677;

    // 0x140a731ab: sub rdi, r10
    rdi = v8465;

    // 0x140a731ae: lea rcx, [rdi + r11]
    rcx = v8457;

    // 0x140a731b6: sub rdi, rcx
    rdi = v8710;

    // 0x140a731c3: add rdx, rdi
    rdx = v8732;

    // 0x140a731ca: sub rdi, rdx
    rdi = v8724;

    // 0x140a731cd: add rdi, r11
    rdi = v8457;

    // 0x140a731d5: add rax, qword ptr [rbp - 0x98]
    rax = v2794;

    // 0x140a731dc: add rax, r9
    rax = v8766;

    // 0x140a731df: add rax, r10
    rax = v8774;

    // 0x140a731e2: add rax, rcx
    rax = v8782;

    // 0x140a731e5: add rax, rdx
    rax = v8790;

    // 0x140a731e8: add rax, rdi
    rax = v8798;

    // 0x140a731fc: mov r12, r13
    r12 = v8249;

    // 0x140a73206: pop rbp
    rbp = v2057;

    // 0x14041d069: mov rsp, r12
    rsp = v8832;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7387;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7612;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7756;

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
    r9 = v8057;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8390;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8544;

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
    rdx = v8579;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8866;

    // 0x14014ff7b: mov rax, rcx
    rax = v8860;

    // 0x14014ff88: mov r10, rsi
    r10 = v8994;

    // 0x14014ff8b: imul r10, r8
    r10 = t149;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9002;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t150;

    // 0x14014ff96: mov rcx, r10
    rcx = v9002;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t151;

    // 0x14014ff9d: shr rbx, cl
    rbx = t152;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8916;

    // 0x14014ffa3: xor rbx, r10
    rbx = t153;

    // 0x14014ffa6: imul rbx, r8
    rbx = t154;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t155;

    // 0x14014ffb1: or rax, r9
    rax = v8890;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t156;

    // 0x14014ffc9: neg rcx
    rcx = t157;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t158;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t159;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t160;

    // 0x14014fff8: imul rdx, rbx
    rdx = t161;

    // 0x140150003: sub r9, rdx
    r9 = t162;

    // 0x140150006: mov rdx, rax
    rdx = v9058;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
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
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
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
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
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
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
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

    // 0x140463405: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab6569: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab657a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a71ea1: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a71ee1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2804;

    // 0x140a71eef: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2826;

    // 0x140a71ef3: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x140a71f4e: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2796;

    // 0x140a71f75: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2971;

    // 0x140a71f7f: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v2992;

    // 0x140a71fba: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3044;

    // 0x140a71fc5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a71fd2: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x140a7203b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc9c87015e68f35bb;

    // 0x140a72042: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140a7207f: cmp r12, rax
    *(bytes<0>*)<sym> = 0xad7cf632e16e03a1;

    // 0x140a72086: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140a720c9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe623216a5fb63504;

    // 0x140a720d0: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140a720db: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3432;

    // 0x140a720fc: cmp rax, r9
    *(bytes<0>*)<sym> = v3458;

    // 0x140a7216e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5e0e8cb1c3b18813;

    // 0x140a72174: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140a721b0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbe3ef3adbb53bb3b;

    // 0x140a721b7: mov byte ptr [rbp - 6], r10b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140a721f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2cd5a4e21b8c581;

    // 0x140a72201: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3778;

    // 0x140a7220f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3800;

    // 0x140a72225: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3830;

    // 0x140a72233: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xa8;
    *(uint8_t*)0x7fff001fedb6 = 0x9e;
    *(uint8_t*)0x7fff001fedb5 = 0xc4;
    *(uint8_t*)0x7fff001fedb4 = 0x32;
    *(uint8_t*)0x7fff001fedb3 = 0x99;
    *(uint8_t*)0x7fff001fedb2 = 0x7a;
    *(uint8_t*)0x7fff001fedb1 = 0x7a;
    *(uint64_t*)0x7fff001fedb0 = v2800;

    // 0x140a72237: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe1bb375952b8728d;

    // 0x140a7223a: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140a7224a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe1bb375952b8728e;

    // 0x140a72250: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3887;

    // 0x140a722fc: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t247;
    *(uint8_t*)0x7fff001fed36 = t248;
    *(uint8_t*)0x7fff001fed35 = t249;
    *(uint8_t*)0x7fff001fed34 = t250;
    *(uint8_t*)0x7fff001fed33 = t251;
    *(uint8_t*)0x7fff001fed32 = t252;
    *(uint8_t*)0x7fff001fed31 = t253;
    *(uint64_t*)0x7fff001fed30 = v4054;

    // 0x140a72303: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t254;
    *(uint8_t*)0x7fff001fed3e = t255;
    *(uint8_t*)0x7fff001fed3d = t256;
    *(uint8_t*)0x7fff001fed3c = t257;
    *(uint8_t*)0x7fff001fed3b = t258;
    *(uint8_t*)0x7fff001fed3a = t259;
    *(uint8_t*)0x7fff001fed39 = t260;
    *(uint64_t*)0x7fff001fed38 = v4052;

    // 0x140a72332: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4044;

    // 0x140a7233d: cmp rcx, rdx
    *(bytes<0>*)<sym> = v4104;

    // 0x140a72340: adc eax, ebx
    *(bytes<0>*)<sym> = t261;

    // 0x140a723ae: cmp r14, rcx
    *(bytes<0>*)<sym> = t262;

    // 0x140a723b5: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t263;
    *(uint8_t*)0x7fff001fed26 = t264;
    *(uint8_t*)0x7fff001fed25 = t265;
    *(uint8_t*)0x7fff001fed24 = t266;
    *(uint8_t*)0x7fff001fed23 = t267;
    *(uint8_t*)0x7fff001fed22 = t268;
    *(uint8_t*)0x7fff001fed21 = t269;
    *(uint64_t*)0x7fff001fed20 = v4288;

    // 0x140a723f5: cmp r14, rcx
    *(bytes<0>*)<sym> = t270;

    // 0x140a723fc: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t271;
    *(uint8_t*)0x7fff001fee2c = t271;

    // 0x140a7242c: mov eax, r14d
    *(bytes<0>*)<sym> = t272;

    // 0x140a7243c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t273;

    // 0x140a72447: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t274;
    *(uint32_t*)0x7fff001fedf4 = t275;

    // 0x140a7244a: movzx r14d, al
    *(bytes<0>*)<sym> = t276;
    *(bytes<0>*)<sym> = t277;

    // 0x140a7244e: mov dword ptr [rbp - 0x9c], r14d
    *(uint8_t*)0x7fff001fed97 = t278;
    *(uint8_t*)0x7fff001fed96 = t279;
    *(uint8_t*)0x7fff001fed95 = t280;
    *(uint8_t*)0x7fff001fed94 = v4462;
    *(uint32_t*)0x7fff001fed94 = v4463;

    // 0x140a72455: and r14d, ecx
    *(bytes<0>*)<sym> = t281;

    // 0x140a72477: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7247a: adc r10d, ebx
    *(bytes<0>*)<sym> = t282;

    // 0x140a724e9: cmp r12, rax
    *(bytes<0>*)<sym> = t283;

    // 0x140a72529: cmp rsi, rax
    *(bytes<0>*)<sym> = t284;

    // 0x140a72568: cmp rsi, rcx
    *(bytes<0>*)<sym> = t285;

    // 0x140a72573: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4809;

    // 0x140a7257a: movzx eax, al
    *(bytes<0>*)<sym> = t286;
    *(bytes<0>*)<sym> = t287;

    // 0x140a7257d: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t288;
    *(uint8_t*)0x7fff001fed92 = t289;
    *(uint8_t*)0x7fff001fed91 = t290;
    *(uint8_t*)0x7fff001fed90 = v4822;
    *(uint32_t*)0x7fff001fed90 = v4823;

    // 0x140a72586: and r11d, ecx
    *(bytes<0>*)<sym> = t291;

    // 0x140a72589: or r11d, r14d
    *(bytes<0>*)<sym> = t292;

    // 0x140a725c6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbc8e62f5fb586354;

    // 0x140a725dc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4924;

    // 0x140a725eb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4944;

    // 0x140a72638: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5045;

    // 0x140a7267e: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t293;
    *(uint8_t*)0x7fff001fedde = t294;
    *(uint8_t*)0x7fff001feddd = t295;
    *(uint8_t*)0x7fff001feddc = t296;
    *(uint8_t*)0x7fff001feddb = t297;
    *(uint8_t*)0x7fff001fedda = t298;
    *(uint8_t*)0x7fff001fedd9 = t299;
    *(uint64_t*)0x7fff001fedd8 = v4844;

    // 0x140a726be: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v4920;

    // 0x140a726c9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5232;

    // 0x140a7272d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5374;

    // 0x140a72778: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5455;

    // 0x140a72859: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0x21;
    *(uint8_t*)0x7fff001fed45 = 0xaf;
    *(uint8_t*)0x7fff001fed44 = 0x25;
    *(uint8_t*)0x7fff001fed43 = 0xe;
    *(uint8_t*)0x7fff001fed42 = 0xcf;
    *(uint8_t*)0x7fff001fed41 = 0xc1;
    *(uint64_t*)0x7fff001fed40 = v5714;

    // 0x140a728ae: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4acffabef8fd42d9;

    // 0x140a728b8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x13;
    *(uint8_t*)0x7fff001fee06 = 0x8b;
    *(uint8_t*)0x7fff001fee05 = 0x98;
    *(uint8_t*)0x7fff001fee04 = 0x20;
    *(uint8_t*)0x7fff001fee03 = 0xf;
    *(uint8_t*)0x7fff001fee02 = 0x5e;
    *(uint8_t*)0x7fff001fee01 = 0xe2;
    *(uint64_t*)0x7fff001fee00 = v5828;

    // 0x140a728c0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t300;
    *(uint8_t*)0x7fff001fed7e = t301;
    *(uint8_t*)0x7fff001fed7d = t302;
    *(uint8_t*)0x7fff001fed7c = t303;
    *(uint8_t*)0x7fff001fed7b = t304;
    *(uint8_t*)0x7fff001fed7a = t305;
    *(uint8_t*)0x7fff001fed79 = t306;
    *(uint64_t*)0x7fff001fed78 = v5841;

    // 0x140a728cb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t307;
    *(uint8_t*)0x7fff001fed6e = t308;
    *(uint8_t*)0x7fff001fed6d = t309;
    *(uint8_t*)0x7fff001fed6c = t310;
    *(uint8_t*)0x7fff001fed6b = t311;
    *(uint8_t*)0x7fff001fed6a = t312;
    *(uint8_t*)0x7fff001fed69 = t313;
    *(uint64_t*)0x7fff001fed68 = v5854;

    // 0x140a728d9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t314;
    *(uint8_t*)0x7fff001fed5e = t315;
    *(uint8_t*)0x7fff001fed5d = t316;
    *(uint8_t*)0x7fff001fed5c = t317;
    *(uint8_t*)0x7fff001fed5b = t318;
    *(uint8_t*)0x7fff001fed5a = t319;
    *(uint8_t*)0x7fff001fed59 = t320;
    *(uint64_t*)0x7fff001fed58 = v5867;

    // 0x140a728e7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t321;
    *(uint8_t*)0x7fff001fed56 = t322;
    *(uint8_t*)0x7fff001fed55 = t323;
    *(uint8_t*)0x7fff001fed54 = t324;
    *(uint8_t*)0x7fff001fed53 = t325;
    *(uint8_t*)0x7fff001fed52 = t326;
    *(uint8_t*)0x7fff001fed51 = t327;
    *(uint64_t*)0x7fff001fed50 = v5880;

    // 0x140a728f5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t328;
    *(uint8_t*)0x7fff001fed76 = t329;
    *(uint8_t*)0x7fff001fed75 = t330;
    *(uint8_t*)0x7fff001fed74 = t331;
    *(uint8_t*)0x7fff001fed73 = t332;
    *(uint8_t*)0x7fff001fed72 = t333;
    *(uint8_t*)0x7fff001fed71 = t334;
    *(uint64_t*)0x7fff001fed70 = v5893;

    // 0x140a72903: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t335;
    *(uint8_t*)0x7fff001fed66 = t336;
    *(uint8_t*)0x7fff001fed65 = t337;
    *(uint8_t*)0x7fff001fed64 = t338;
    *(uint8_t*)0x7fff001fed63 = t339;
    *(uint8_t*)0x7fff001fed62 = t340;
    *(uint8_t*)0x7fff001fed61 = t341;
    *(uint64_t*)0x7fff001fed60 = v5906;

    // 0x140a72911: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t342;
    *(uint8_t*)0x7fff001fed4e = t343;
    *(uint8_t*)0x7fff001fed4d = t344;
    *(uint8_t*)0x7fff001fed4c = t345;
    *(uint8_t*)0x7fff001fed4b = t346;
    *(uint8_t*)0x7fff001fed4a = t347;
    *(uint8_t*)0x7fff001fed49 = t348;
    *(uint64_t*)0x7fff001fed48 = v5919;

    // 0x140a72934: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5942;

    // 0x140a72959: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5990;

    // 0x140a72971: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6018;

    // 0x140a72a29: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6238;

    // 0x140a72a78: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc94f1fb7b3e3be5a;

    // 0x140a72a8b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6354;

    // 0x140a72ac7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6258;

    // 0x140a72b9e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6697;

    // 0x140a72bbb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6725;

    // 0x140a72bfc: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6786;

    // 0x140a72c17: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd7629dd46e24cb75;

    // 0x140a72c2a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6840;

    // 0x140a72c5d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xee;
    *(uint8_t*)0x7fff001fedce = 0xb3;
    *(uint8_t*)0x7fff001fedcd = 0x77;
    *(uint8_t*)0x7fff001fedcc = 0x94;
    *(uint8_t*)0x7fff001fedcb = 0x12;
    *(uint8_t*)0x7fff001fedca = 0x7e;
    *(uint8_t*)0x7fff001fedc9 = 0x20;
    *(uint64_t*)0x7fff001fedc8 = v6911;

    // 0x140a72cb5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa3;
    *(uint8_t*)0x7fff001fedd6 = 0x44;
    *(uint8_t*)0x7fff001fedd5 = 0x61;
    *(uint8_t*)0x7fff001fedd4 = 0x45;
    *(uint8_t*)0x7fff001fedd3 = 0x95;
    *(uint8_t*)0x7fff001fedd2 = 0x36;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v7039;

    // 0x140a72d17: movzx r10d, cl
    *(bytes<0>*)<sym> = t349;
    *(bytes<0>*)<sym> = t350;

    // 0x140a72da2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7365;

    // 0x140a72db1: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0xa3;
    *(uint8_t*)0x7fff001fee46 = 0x44;
    *(uint8_t*)0x7fff001fee45 = 0x61;
    *(uint8_t*)0x7fff001fee44 = 0x45;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x36;
    *(uint8_t*)0x7fff001fee41 = 0xf0;
    *(uint64_t*)0x7fff001fee40 = v7047;

    // 0x140a72db5: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7387;

    // 0x140a72e62: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7590;

    // 0x140a72e6d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
    *(uint64_t*)0x7fff001fee70 = v7612;

    // 0x140a72f12: or eax, r8d
    *(bytes<0>*)<sym> = t358;

    // 0x140a72f15: cmp rdi, rdx
    *(bytes<0>*)<sym> = v7800;

    // 0x140a72f18: adc ebx, r8d
    *(bytes<0>*)<sym> = t359;

    // 0x140a72f1e: cmp rdi, rsi
    *(bytes<0>*)<sym> = t360;

    // 0x140a72f21: sbb ebx, eax
    *(bytes<0>*)<sym> = t361;

    // 0x140a72f59: or edx, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x140a72f5b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a72f5e: adc r13d, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x140a72f64: cmp r14, r11
    *(bytes<0>*)<sym> = t363;

    // 0x140a72f67: sbb r13d, edx
    *(bytes<0>*)<sym> = t364;

    // 0x140a72fc0: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a72fc6: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a73007: lea eax, [rsi + rdi]
    *(bytes<0>*)<sym> = t365;

    // 0x140a73020: cmp sil, al
    *(bytes<0>*)<sym> = t366;

    // 0x140a7302b: mov qword ptr [r13 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = 0x67;
    *(uint8_t*)0x7fff001fee96 = 0x2c;
    *(uint8_t*)0x7fff001fee95 = 0x54;
    *(uint8_t*)0x7fff001fee94 = 0x6d;
    *(uint8_t*)0x7fff001fee93 = 0x33;
    *(uint8_t*)0x7fff001fee92 = 0xe2;
    *(uint8_t*)0x7fff001fee91 = 0xa1;
    *(uint64_t*)0x7fff001fee90 = v7756;

    // 0x140a7302f: cmp al, bl
    *(bytes<0>*)<sym> = t367;

    // 0x140a73035: mov qword ptr [r13 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v8057;

    // 0x140a73050: movzx eax, bl
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x140a73079: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8390;

    // 0x140a7311c: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x37;
    *(uint8_t*)0x7fff001fef66 = 0xe9;
    *(uint8_t*)0x7fff001fef65 = 0x68;
    *(uint8_t*)0x7fff001fef64 = 0x1f;
    *(uint8_t*)0x7fff001fef63 = 0x36;
    *(uint8_t*)0x7fff001fef62 = 0xeb;
    *(uint8_t*)0x7fff001fef61 = 0xc7;
    *(uint64_t*)0x7fff001fef60 = v8544;

    // 0x140a73139: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8579;

    // 0x140a73196: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8685;

    // 0x14041d06c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x14041d071;

    // 0x14041d079: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x14041d07d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x67;
    *(uint8_t*)0x7fff001feff6 = 0x2c;
    *(uint8_t*)0x7fff001feff5 = 0x54;
    *(uint8_t*)0x7fff001feff4 = 0x6d;
    *(uint8_t*)0x7fff001feff3 = 0x33;
    *(uint8_t*)0x7fff001feff2 = 0xe2;
    *(uint8_t*)0x7fff001feff1 = 0xa1;
    *(uint64_t*)0x7fff001feff0 = v8872;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t377;
    *(uint8_t*)0x7fff001fefee = t378;
    *(uint8_t*)0x7fff001fefed = t379;
    *(uint8_t*)0x7fff001fefec = t380;
    *(uint8_t*)0x7fff001fefeb = t381;
    *(uint8_t*)0x7fff001fefea = t382;
    *(uint8_t*)0x7fff001fefe9 = t383;
    *(uint64_t*)0x7fff001fefe8 = v8880;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t384;
    *(uint8_t*)0x7fff001fefe6 = t385;
    *(uint8_t*)0x7fff001fefe5 = t386;
    *(uint8_t*)0x7fff001fefe4 = t387;
    *(uint8_t*)0x7fff001fefe3 = t388;
    *(uint8_t*)0x7fff001fefe2 = t389;
    *(uint8_t*)0x7fff001fefe1 = t390;
    *(uint64_t*)0x7fff001fefe0 = v8912;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t391;
    *(uint8_t*)0x7fff001fefde = t392;
    *(uint8_t*)0x7fff001fefdd = t393;
    *(uint8_t*)0x7fff001fefdc = t394;
    *(uint8_t*)0x7fff001fefdb = t395;
    *(uint8_t*)0x7fff001fefda = t396;
    *(uint8_t*)0x7fff001fefd9 = t397;
    *(uint64_t*)0x7fff001fefd8 = v8910;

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
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;
```
