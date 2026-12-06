# Devirtualized pseudocode — chain driver_1404347a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404347a8` |
| seed | `0x36e92b6d70673c92` |
| insns_emulated | `3679` |
| expected_insns | `1134` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b6d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1066 |
| raw mem_writes | 6183 |
| stmts after lifting | 2367 |
| constant-only writes before fold | 1266 |
| constant-only writes after fold  | 1266 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 662 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x14032bfa8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b6d4
```

## CSE common sub-expressions

```
    t1 = (v4040 ^ v4038)
    t2 = (v4042 * v4038)
    t3 = (v4053 >> 0x3c)
    t4 = (v4062 >> 0x20)
    t5 = (v4064 >> (zext<64>(extract<7:0>(v4055)) & 0x3f))
    t6 = (v4071 ^ v4049)
    t7 = (v4087 ^ v4085)
    t8 = (v4089 * v4085)
    t9 = (v4100 >> 0x3c)
   t10 = (v4109 >> 0x20)
   t11 = (v4111 >> (zext<64>(extract<7:0>(v4102)) & 0x3f))
   t12 = (v4078 * v4038)
   t13 = (v4118 ^ v4096)
   t14 = (v4129 * v4085)
   t15 = (v4153 ^ v4151)
   t16 = (v4155 * v4151)
   t17 = (v4166 >> 0x3c)
   t18 = (v4175 >> 0x20)
   t19 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t20 = (v4184 ^ v4162)
   t21 = (v4191 * v4151)
   t22 = (v4198 ^ v4125)
   t23 = (v4209 ^ v4202)
   t24 = (v4220 ^ v4218)
   t25 = (v4222 * v4218)
   t26 = (v4233 >> 0x3c)
   t27 = (v4242 >> 0x20)
   t28 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t29 = (v4251 ^ v4229)
   t30 = (v4258 * v4218)
   t31 = (v4265 ^ v4125)
   t32 = (v4276 ^ v4269)
   t33 = (v4435 ^ v4125)
   t34 = (v4455 + v4437)
   t35 = (v4278 | v4211)
   t36 = concat(0x0, ((v4477 == 1) ? 0x1 : 0x0))
   t37 = (v4483 ^ v4481)
   t38 = (v4485 * v4481)
   t39 = (v4496 >> 0x3c)
   t40 = (v4505 >> 0x20)
   t41 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t42 = (v4514 ^ v4492)
   t43 = (v4521 * v4481)
   t44 = (v4528 ^ v4125)
   t45 = concat(0x0, ((v4547 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4553)
   t47 = (v4576 ^ v4574)
   t48 = (v4578 * v4574)
   t49 = (v4589 >> 0x3c)
   t50 = (v4598 >> 0x20)
   t51 = (v4600 >> (zext<64>(extract<7:0>(v4591)) & 0x3f))
   t52 = (v4607 ^ v4585)
   t53 = (v4623 ^ v4621)
   t54 = (v4625 * v4621)
   t55 = (v4636 >> 0x3c)
   t56 = (v4645 >> 0x20)
   t57 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t58 = (v4614 * v4574)
   t59 = (v4654 ^ v4632)
   t60 = (v4665 * v4621)
   t61 = (v4661 ^ v4672)
   t62 = (v4685 ^ v4683)
   t63 = (v4687 * v4683)
   t64 = (v4698 >> 0x3c)
   t65 = (v4707 >> 0x20)
   t66 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t67 = (v4723 ^ v4676)
   t68 = (v4716 ^ v4694)
   t69 = (v4732 * v4683)
   t70 = (v4739 ^ v4672)
   t71 = (v4750 ^ v4743)
   t72 = (v4752 | v4725)
   t73 = (v4768 ^ v4766)
   t74 = (v4770 * v4766)
   t75 = (v4781 >> 0x3c)
   t76 = (v4790 >> 0x20)
   t77 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
   t78 = (v4799 ^ v4777)
   t79 = (v4806 * v4766)
   t80 = (v4813 ^ v4672)
   t81 = (v4824 ^ v4817)
   t82 = (v4457 * v4561)
   t83 = (v4883 - v4833)
   t84 = (v4826 | v4759)
   t85 = concat(0x0, ((v4909 == 1) ? 0x1 : 0x0))
   t86 = (v4917 ^ v4915)
   t87 = (v4919 * v4915)
   t88 = (v4930 >> 0x3c)
   t89 = (v4939 >> 0x20)
   t90 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
   t91 = zext<?>(v4955)
   t92 = (v4948 ^ v4926)
   t93 = (v4974 * v4915)
   t94 = (v4981 ^ v4672)
   t95 = (v4893 + v4833)
   t96 = (v5011 - v5003)
   t97 = (v5021 + v5013)
   t98 = (v5023 * v4956)
   t99 = (v5031 + v5003)
  t100 = (v5047 ^ v5045)
  t101 = (v5049 * v5045)
  t102 = (v5060 >> 0x3c)
  t103 = (v5069 >> 0x20)
  t104 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
  t105 = (v5087 ^ v5085)
  t106 = (v5089 * v5085)
  t107 = (v5100 >> 0x3c)
  t108 = (v5109 >> 0x20)
  t109 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
  t110 = (v5078 ^ v5056)
  t111 = (v5125 * v5045)
  t112 = (v5118 ^ v5096)
  t113 = (v5136 * v5085)
  t114 = (v5143 ^ v5132)
  t115 = (v5154 ^ v5147)
  t116 = (v5165 ^ v5163)
  t117 = (v5167 * v5163)
  t118 = (v5178 >> 0x3c)
  t119 = (v5187 >> 0x20)
  t120 = (v5189 >> (zext<64>(extract<7:0>(v5180)) & 0x3f))
  t121 = (v5196 ^ v5174)
  t122 = (v5203 * v5163)
  t123 = (v5210 ^ v5132)
  t124 = (v5221 ^ v5214)
  t125 = (v5232 ^ v5230)
  t126 = (v5245 * v5230)
  t127 = (v5256 >> 0x3c)
  t128 = (v5265 >> 0x20)
  t129 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
  t130 = (v5223 | v5156)
  t131 = (v5274 ^ v5252)
  t132 = (v5288 * v5230)
  t133 = (v5295 ^ v5132)
  t134 = (v5306 ^ v5299)
  t135 = (v5326 - v5043)
  t136 = (v5308 | v5281)
  t137 = concat(0x0, ((v5360 == 1) ? 0x1 : 0x0))
  t138 = (v3625 ^ v5386)
  t139 = (v5388 * v5386)
  t140 = (v5399 >> 0x3c)
  t141 = (v5408 >> 0x20)
  t142 = (v5410 >> (zext<64>(extract<7:0>(v5401)) & 0x3f))
  t143 = (v5417 ^ v5395)
  t144 = (v5424 * v5386)
  t145 = (v5431 ^ v5132)
  t146 = (v5442 - v5043)
  t147 = (v5482 + v5463)
  t148 = (v5704 - v5696)
  t149 = (v5841 - v5860)
  t150 = (v5870 + v5862)
  t151 = (v5872 * v5880)
  t152 = (v5860 + v5882)
  t153 = (v5435 - v5886)
  t154 = (v5913 + v5905)
  t155 = (v5862 - v5882)
  t156 = (v6061 - v5043)
  t157 = (v6111 + v6103)
  t158 = (v5696 + v5837)
  t159 = (v6129 + v6141)
  t160 = (v6189 - v6191)
  t161 = (v6201 * v6193)
  t162 = (v6191 + v6203)
  t163 = (v6215 - v6207)
  t164 = (v6181 + v6217)
  t165 = (v6207 + v6233)
  t166 = (v6233 + v6203)
  t167 = (v6193 - v6245)
  t168 = (v6253 * v5880)
  t169 = (v6261 + v6237)
  t170 = zext<?>(v6277)
  t171 = zext<?>(v6280)
  t172 = zext<?>(v6288)
  t173 = zext<?>(v6297)
  t174 = zext<?>(v6302)
  t175 = zext<?>(v6310)
  t176 = zext<?>(v6319)
  t177 = zext<?>(v6322)
  t178 = zext<?>(v6331)
  t179 = (v6339 >> 0x15)
  t180 = (v6348 >> 0x14)
  t181 = zext<?>(v6357)
  t182 = concat(0x0, ((v6374 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, (((~(v6391) & ~(v6395)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v6399)
  t185 = zext<?>(v6410)
  t186 = zext<?>(v6415)
  t187 = zext<?>(v6424)
  t188 = (v6425 << 0x15)
  t189 = (v6332 | v6435)
  t190 = zext<?>(v6449)
  t191 = zext<?>(v6457)
  t192 = (v6465 >> 0x2a)
  t193 = (v6275 >> 0x29)
  t194 = zext<?>(v6481)
  t195 = concat(0x0, ((v6501 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6505)
  t197 = zext<?>(v6508)
  t198 = zext<?>(v6511)
  t199 = concat(0x0, ((v6528 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6536)
  t201 = concat(0x0, (((~(v6553) & ~(v6557)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v6568)
  t203 = zext<?>(v6576)
  t204 = concat(0x0, ((v6597 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6601)
  t206 = zext<?>(v6610)
  t207 = zext<?>(v6613)
  t208 = zext<?>(v6621)
  t209 = zext<?>(v6631)
  t210 = zext<?>(v6642)
  t211 = zext<?>(v6651)
  t212 = (v6652 << 0x2a)
  t213 = (v6442 & v6669)
  t214 = (v6671 | v6662)
  t215 = (v6687 >> 0x3f)
  t216 = zext<?>(v6696)
  t217 = (v6685 >> 0x3e)
  t218 = concat(extract<63:8>(v6704), (extract<7:0>(v6704) ^ extract<7:0>(v6696)))
  t219 = concat(0x0, (((v6501 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0)))
  t220 = concat(0x0, (((v6528 == 1) ? 0x1 : 0x0) | (((v6501 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0))))
  t221 = zext<?>(v6734)
  t222 = zext<?>(v6742)
  t223 = concat(0x1fff, ((v6755 == 1) ? 0x1 : 0x0))
  t224 = concat(0x1fff, (((v6755 == 1) ? 0x1 : 0x0) & (((v6528 == 1) ? 0x1 : 0x0) | (((v6501 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0)))))
  t225 = concat(0x1a70, ((v6770 == 1) ? 0x1 : 0x0))
  t226 = concat(0x1a70, (((v6770 == 1) ? 0x1 : 0x0) | (((v6755 == 1) ? 0x1 : 0x0) & (((v6528 == 1) ? 0x1 : 0x0) | (((v6501 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0))))))
  t227 = concat(0x1a70, ((((v6770 == 1) ? 0x1 : 0x0) | (((v6755 == 1) ? 0x1 : 0x0) & (((v6528 == 1) ? 0x1 : 0x0) | (((v6501 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0))))) ^ (extract<7:0>(v6704) ^ extract<7:0>(v6696))))
  t228 = concat(0x1fff, (((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0))
  t229 = concat(0x0, (((v6597 == 1) ? 0x1 : 0x0) & v6565))
  t230 = concat(0x0, ((((~(v6553) & ~(v6557)) == 1) ? 0x1 : 0x0) | (((v6597 == 1) ? 0x1 : 0x0) & v6565)))
  t231 = zext<?>(v6816)
  t232 = zext<?>(v6824)
  t233 = concat(extract<63:8>(v6704), ((v6838 == 1) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v6704), (((v6838 == 1) ? 0x1 : 0x0) & ((((~(v6553) & ~(v6557)) == 1) ? 0x1 : 0x0) | (((v6597 == 1) ? 0x1 : 0x0) & v6565))))
  t235 = concat(extract<63:8>(v6704), ((((v6838 == 1) ? 0x1 : 0x0) & ((((~(v6553) & ~(v6557)) == 1) ? 0x1 : 0x0) | (((v6597 == 1) ? 0x1 : 0x0) & v6565))) | (((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0)))
  t236 = concat(extract<63:8>(v6704), (((((v6838 == 1) ? 0x1 : 0x0) & ((((~(v6553) & ~(v6557)) == 1) ? 0x1 : 0x0) | (((v6597 == 1) ? 0x1 : 0x0) & v6565))) | (((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0)) ^ ((((v6770 == 1) ? 0x1 : 0x0) | (((v6755 == 1) ? 0x1 : 0x0) & (((v6528 == 1) ? 0x1 : 0x0) | (((v6501 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0))))) ^ (extract<7:0>(v6704) ^ extract<7:0>(v6696)))))
  t237 = zext<?>(v6864)
  t238 = (v6865 << 0x3f)
  t239 = ((extract<0:0>((v6678 >> 0x3f)) == 0) ? v6678 : (v6678 & (v6678 - 0x8000000000000000)))
  t240 = (v6875 | v6867)
  t241 = (v6884 * v3599)
  t242 = (v6890 * v6877)
  t243 = (v6877 - v6265)
  t244 = (v6892 - v6265)
  t245 = (v6886 - v6265)
  t246 = (v7612 - v7625)
  t247 = (v7621 - v7625)
  t248 = (v7649 * v7625)
  t249 = concat(extract<63:8>(v7558), 0x8a)
  t250 = -(v7818)
  t251 = -(v7853)
  t252 = (v7888 * v4554)
  t253 = (v7894 + v7890)
  t254 = (v7769 - v7915)
  t255 = (v7890 - v7904)
  t256 = (v7948 + v7940)
  t257 = (v7950 * v7958)
  t258 = (v7940 - v7960)
  t259 = (v7972 + v7964)
  t260 = (v8027 * v8004)
  t261 = (v8035 + v8025)
  t262 = (v8051 - v7915)
  t263 = (v8071 + v8063)
  t264 = -(v8039)
  t265 = (v8105 + v8097)
  t266 = (v8107 + 0x11bc1)
  t267 = -(v8233)
  t268 = -(v8270)
  t269 = (v8307 * v7915)
  t270 = (v8364 + v5973)
  t271 = (v8376 + v8374)
  t272 = (v8396 + v8394)
  t273 = (v8450 - v8448)
  t274 = (v8440 + v8452)
  t275 = (v8448 + v8374)
  t276 = (v8478 + v8476)
  t277 = (v8564 * v4554)
  t278 = (v8578 + v8570)
  t279 = (v8566 + v8525)
  t280 = (v8592 + v7904)
  t281 = (v8600 + v7960)
  t282 = (v8640 + v8632)
  t283 = (v8642 + v6151)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2050)
  t292 = extract<55:48>(v2050)
  t293 = extract<47:40>(v2050)
  t294 = extract<39:32>(v2050)
  t295 = extract<31:24>(v2050)
  t296 = extract<23:16>(v2050)
  t297 = extract<15:8>(v2050)
  t298 = extract<63:56>(v2054)
  t299 = extract<55:48>(v2054)
  t300 = extract<47:40>(v2054)
  t301 = extract<39:32>(v2054)
  t302 = extract<31:24>(v2054)
  t303 = extract<23:16>(v2054)
  t304 = extract<15:8>(v2054)
  t305 = extract<63:56>(v2058)
  t306 = extract<55:48>(v2058)
  t307 = extract<47:40>(v2058)
  t308 = extract<39:32>(v2058)
  t309 = extract<31:24>(v2058)
  t310 = extract<23:16>(v2058)
  t311 = extract<15:8>(v2058)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2051)
  t320 = extract<55:48>(v2051)
  t321 = extract<47:40>(v2051)
  t322 = extract<39:32>(v2051)
  t323 = extract<31:24>(v2051)
  t324 = extract<23:16>(v2051)
  t325 = extract<15:8>(v2051)
  t326 = extract<63:56>(v2053)
  t327 = extract<55:48>(v2053)
  t328 = extract<47:40>(v2053)
  t329 = extract<39:32>(v2053)
  t330 = extract<31:24>(v2053)
  t331 = extract<23:16>(v2053)
  t332 = extract<15:8>(v2053)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2057)
  t341 = extract<55:48>(v2057)
  t342 = extract<47:40>(v2057)
  t343 = extract<39:32>(v2057)
  t344 = extract<31:24>(v2057)
  t345 = extract<23:16>(v2057)
  t346 = extract<15:8>(v2057)
  t347 = extract<63:56>(v2403)
  t348 = extract<55:48>(v2403)
  t349 = extract<47:40>(v2403)
  t350 = extract<39:32>(v2403)
  t351 = extract<31:24>(v2403)
  t352 = extract<23:16>(v2403)
  t353 = extract<15:8>(v2403)
  t354 = extract<63:56>(v2059)
  t355 = extract<55:48>(v2059)
  t356 = extract<47:40>(v2059)
  t357 = extract<39:32>(v2059)
  t358 = extract<31:24>(v2059)
  t359 = extract<23:16>(v2059)
  t360 = extract<15:8>(v2059)
  t361 = extract<63:56>(v2049)
  t362 = extract<55:48>(v2049)
  t363 = extract<47:40>(v2049)
  t364 = extract<39:32>(v2049)
  t365 = extract<31:24>(v2049)
  t366 = extract<23:16>(v2049)
  t367 = extract<15:8>(v2049)
  t368 = extract<63:56>(v3599)
  t369 = extract<55:48>(v3599)
  t370 = extract<47:40>(v3599)
  t371 = extract<39:32>(v3599)
  t372 = extract<31:24>(v3599)
  t373 = extract<23:16>(v3599)
  t374 = extract<15:8>(v3599)
  t375 = extract<63:56>(v3612)
  t376 = extract<55:48>(v3612)
  t377 = extract<47:40>(v3612)
  t378 = extract<39:32>(v3612)
  t379 = extract<31:24>(v3612)
  t380 = extract<23:16>(v3612)
  t381 = extract<15:8>(v3612)
  t382 = extract<63:56>(v3627)
  t383 = extract<55:48>(v3627)
  t384 = extract<47:40>(v3627)
  t385 = extract<39:32>(v3627)
  t386 = extract<31:24>(v3627)
  t387 = extract<23:16>(v3627)
  t388 = extract<15:8>(v3627)
  t389 = extract<63:56>(v3653)
  t390 = extract<55:48>(v3653)
  t391 = extract<47:40>(v3653)
  t392 = extract<39:32>(v3653)
  t393 = extract<31:24>(v3653)
  t394 = extract<23:16>(v3653)
  t395 = extract<15:8>(v3653)
  t396 = extract<63:56>(v3666)
  t397 = extract<55:48>(v3666)
  t398 = extract<47:40>(v3666)
  t399 = extract<39:32>(v3666)
  t400 = extract<31:24>(v3666)
  t401 = extract<23:16>(v3666)
  t402 = extract<15:8>(v3666)
  t403 = extract<63:56>(v3679)
  t404 = extract<55:48>(v3679)
  t405 = extract<47:40>(v3679)
  t406 = extract<39:32>(v3679)
  t407 = extract<31:24>(v3679)
  t408 = extract<23:16>(v3679)
  t409 = extract<15:8>(v3679)
  t410 = extract<63:56>(v3692)
  t411 = extract<55:48>(v3692)
  t412 = extract<47:40>(v3692)
  t413 = extract<39:32>(v3692)
  t414 = extract<31:24>(v3692)
  t415 = extract<23:16>(v3692)
  t416 = extract<15:8>(v3692)
  t417 = extract<63:56>(v4136)
  t418 = extract<55:48>(v4136)
  t419 = extract<47:40>(v4136)
  t420 = extract<39:32>(v4136)
  t421 = extract<31:24>(v4136)
  t422 = extract<23:16>(v4136)
  t423 = extract<15:8>(v4136)
  t424 = extract<63:56>(v4437)
  t425 = extract<55:48>(v4437)
  t426 = extract<47:40>(v4437)
  t427 = extract<39:32>(v4437)
  t428 = extract<31:24>(v4437)
  t429 = extract<23:16>(v4437)
  t430 = extract<15:8>(v4437)
  t431 = (v4532 - v4539)
  t432 = (extract<31:0>(v4551) & extract<31:0>(v4479))
  t433 = extract<63:56>(v4554)
  t434 = extract<55:48>(v4554)
  t435 = extract<47:40>(v4554)
  t436 = extract<39:32>(v4554)
  t437 = extract<31:24>(v4553)
  t438 = extract<23:16>(v4553)
  t439 = extract<15:8>(v4553)
  t440 = (extract<31:0>(v4913) & 0x1)
  t441 = extract<63:56>(v4956)
  t442 = extract<55:48>(v4956)
  t443 = extract<47:40>(v4956)
  t444 = extract<39:32>(v4956)
  t445 = extract<31:24>(v4955)
  t446 = extract<23:16>(v4955)
  t447 = extract<15:8>(v4955)
  t448 = extract<63:56>(v4985)
  t449 = extract<55:48>(v4985)
  t450 = extract<47:40>(v4985)
  t451 = extract<39:32>(v4985)
  t452 = extract<31:24>(v4985)
  t453 = extract<23:16>(v4985)
  t454 = extract<15:8>(v4985)
  t455 = extract<63:56>(v3625)
  t456 = extract<55:48>(v3625)
  t457 = extract<47:40>(v3625)
  t458 = extract<39:32>(v3625)
  t459 = extract<31:24>(v3625)
  t460 = extract<23:16>(v3625)
  t461 = extract<15:8>(v3625)
  t462 = extract<63:56>(v5043)
  t463 = extract<55:48>(v5043)
  t464 = extract<47:40>(v5043)
  t465 = extract<39:32>(v5043)
  t466 = extract<31:24>(v5043)
  t467 = extract<23:16>(v5043)
  t468 = extract<15:8>(v5043)
  t469 = extract<63:56>(v5886)
  t470 = extract<55:48>(v5886)
  t471 = extract<47:40>(v5886)
  t472 = extract<39:32>(v5886)
  t473 = extract<31:24>(v5886)
  t474 = extract<23:16>(v5886)
  t475 = extract<15:8>(v5886)
  t476 = extract<63:56>(v5973)
  t477 = extract<55:48>(v5973)
  t478 = extract<47:40>(v5973)
  t479 = extract<39:32>(v5973)
  t480 = extract<31:24>(v5973)
  t481 = extract<23:16>(v5973)
  t482 = extract<15:8>(v5973)
  t483 = extract<63:56>(v6151)
  t484 = extract<55:48>(v6151)
  t485 = extract<47:40>(v6151)
  t486 = extract<39:32>(v6151)
  t487 = extract<31:24>(v6151)
  t488 = extract<23:16>(v6151)
  t489 = extract<15:8>(v6151)
  t490 = extract<31:0>(v6275)
  t491 = (v6277 & 0x9c4be)
  t492 = (v6280 + v6280)
  t493 = extract<31:0>((v6275 + v6273))
  t494 = (v6297 & 0x1fffff)
  t495 = -(v6288)
  t496 = extract<31:0>((v6275 + v6311))
  t497 = (v6319 + 0x9c4be)
  t498 = (v6322 & 0x1fffff)
  t499 = (extract<31:0>(v6350) & 0x184e58)
  t500 = (v6302 - 0x9c4be)
  t501 = (v6331 - v6302)
  t502 = (extract<31:0>(v6341) + extract<31:0>(v6380))
  t503 = extract<31:0>((v6400 + v6408))
  t504 = (v6410 - v6357)
  t505 = (v6415 - extract<31:0>(v6397))
  t506 = (v6410 & 0x1fffff)
  t507 = (v6424 & 0x1fffff)
  t508 = (extract<31:0>(v6474) & 0x14e190)
  t509 = (v6399 & 0x1fffff)
  t510 = extract<31:0>(v6503)
  t511 = extract<31:0>(v6380)
  t512 = (v6505 & extract<31:0>(v6380))
  t513 = (v6449 - 0xc272c)
  t514 = (v6511 | extract<31:0>(v6534))
  t515 = (v6457 - v6449)
  t516 = extract<31:0>(v6397)
  t517 = (v6357 | extract<31:0>(v6397))
  t518 = -(v6568)
  t519 = (v6576 & 0x1fffff)
  t520 = (v6536 + extract<31:0>(v6467))
  t521 = extract<31:0>(v6599)
  t522 = (v6610 & extract<31:0>(v6397))
  t523 = (v6613 | extract<31:0>(v6559))
  t524 = (0x1a70c8 + v6601)
  t525 = (v6631 - v6481)
  t526 = (v6642 - v6621)
  t527 = (extract<31:0>(v6689) ^ 0xa4832b8b)
  t528 = (v6631 & 0x1fffff)
  t529 = (v6651 & 0x1fffff)
  t530 = (v6601 & 0x1fffff)
  t531 = (v6734 - 0x1a70c8)
  t532 = (v6742 - v6734)
  t533 = (v6621 | v6481)
  t534 = -(v6816)
  t535 = (v6824 & 0x1fffff)
  t536 = (((((v6838 == 1) ? 0x1 : 0x0) & ((((~(v6553) & ~(v6557)) == 1) ? 0x1 : 0x0) | (((v6597 == 1) ? 0x1 : 0x0) & v6565))) | (((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0)) ^ ((((v6770 == 1) ? 0x1 : 0x0) | (((v6755 == 1) ? 0x1 : 0x0) & (((v6528 == 1) ? 0x1 : 0x0) | (((v6501 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0))))) ^ (extract<7:0>(v6704) ^ extract<7:0>(v6696))))
  t537 = zext<?>(v6863)
  t538 = extract<63:56>(v7558)
  t539 = extract<55:48>(v7558)
  t540 = extract<47:40>(v7558)
  t541 = extract<39:32>(v7558)
  t542 = extract<31:24>(v7558)
  t543 = extract<23:16>(v7558)
  t544 = extract<15:8>(v7558)
  t545 = extract<63:56>(v6986)
  t546 = extract<55:48>(v6986)
  t547 = extract<47:40>(v6986)
  t548 = extract<39:32>(v6986)
  t549 = extract<31:24>(v6986)
  t550 = extract<23:16>(v6986)
  t551 = extract<15:8>(v6986)
  t552 = extract<63:56>(v7707)
  t553 = extract<55:48>(v7707)
  t554 = extract<47:40>(v7707)
  t555 = extract<39:32>(v7707)
  t556 = extract<31:24>(v7707)
  t557 = extract<23:16>(v7707)
  t558 = extract<15:8>(v7707)
  t559 = extract<63:56>(v7834)
  t560 = extract<55:48>(v7834)
  t561 = extract<47:40>(v7834)
  t562 = extract<39:32>(v7834)
  t563 = extract<31:24>(v7834)
  t564 = extract<23:16>(v7834)
  t565 = extract<15:8>(v7834)
  t566 = extract<63:56>(v7869)
  t567 = extract<55:48>(v7869)
  t568 = extract<47:40>(v7869)
  t569 = extract<39:32>(v7869)
  t570 = extract<31:24>(v7869)
  t571 = extract<23:16>(v7869)
  t572 = extract<15:8>(v7869)
  t573 = extract<63:56>(v8214)
  t574 = extract<55:48>(v8214)
  t575 = extract<47:40>(v8214)
  t576 = extract<39:32>(v8214)
  t577 = extract<31:24>(v8214)
  t578 = extract<23:16>(v8214)
  t579 = extract<15:8>(v8214)
  t580 = extract<63:56>(v8249)
  t581 = extract<55:48>(v8249)
  t582 = extract<47:40>(v8249)
  t583 = extract<39:32>(v8249)
  t584 = extract<31:24>(v8249)
  t585 = extract<23:16>(v8249)
  t586 = extract<15:8>(v8249)
  t587 = extract<63:56>(v8286)
  t588 = extract<55:48>(v8286)
  t589 = extract<47:40>(v8286)
  t590 = extract<39:32>(v8286)
  t591 = extract<31:24>(v8286)
  t592 = extract<23:16>(v8286)
  t593 = extract<15:8>(v8286)
  t594 = extract<63:56>(v8345)
  t595 = extract<55:48>(v8345)
  t596 = extract<47:40>(v8345)
  t597 = extract<39:32>(v8345)
  t598 = extract<31:24>(v8345)
  t599 = extract<23:16>(v8345)
  t600 = extract<15:8>(v8345)
  t601 = extract<63:56>(v8410)
  t602 = extract<55:48>(v8410)
  t603 = extract<47:40>(v8410)
  t604 = extract<39:32>(v8410)
  t605 = extract<31:24>(v8410)
  t606 = extract<23:16>(v8410)
  t607 = extract<15:8>(v8410)
  t608 = extract<63:56>(v8492)
  t609 = extract<55:48>(v8492)
  t610 = extract<47:40>(v8492)
  t611 = extract<39:32>(v8492)
  t612 = extract<31:24>(v8492)
  t613 = extract<23:16>(v8492)
  t614 = extract<15:8>(v8492)
  t615 = extract<7:0>(v8716)
  t616 = (0x2 * extract<7:0>(v8716))
  t617 = (0x3 * extract<7:0>(v8716))
  t618 = (0x4 * extract<7:0>(v8716))
  t619 = (0x5 * extract<7:0>(v8716))
  t620 = (0x6 * extract<7:0>(v8716))
  t621 = (0x7 * extract<7:0>(v8716))
  t622 = (0x8 * extract<7:0>(v8716))
  t623 = (0x9 * extract<7:0>(v8716))
  t624 = (0xa * extract<7:0>(v8716))
  t625 = (0xb * extract<7:0>(v8716))
  t626 = (0xc * extract<7:0>(v8716))
  t627 = (0xd * extract<7:0>(v8716))
  t628 = (0xe * extract<7:0>(v8716))
  t629 = (0xf * extract<7:0>(v8716))
  t630 = (0x10 * extract<7:0>(v8716))
  t631 = (0x11 * extract<7:0>(v8716))
  t632 = (0x12 * extract<7:0>(v8716))
  t633 = (0x13 * extract<7:0>(v8716))
  t634 = (0x14 * extract<7:0>(v8716))
  t635 = (0x15 * extract<7:0>(v8716))
  t636 = (0x16 * extract<7:0>(v8716))
  t637 = (0x17 * extract<7:0>(v8716))
  t638 = (0x18 * extract<7:0>(v8716))
  t639 = (0x19 * extract<7:0>(v8716))
  t640 = (0x1a * extract<7:0>(v8716))
  t641 = (0x1b * extract<7:0>(v8716))
  t642 = (0x1c * extract<7:0>(v8716))
  t643 = (0x1d * extract<7:0>(v8716))
  t644 = (0x1e * extract<7:0>(v8716))
  t645 = (0x1f * extract<7:0>(v8716))
  t646 = (0x20 * extract<7:0>(v8716))
  t647 = (0x21 * extract<7:0>(v8716))
  t648 = (0x22 * extract<7:0>(v8716))
  t649 = (0x23 * extract<7:0>(v8716))
  t650 = (0x24 * extract<7:0>(v8716))
  t651 = (0x25 * extract<7:0>(v8716))
  t652 = (0x26 * extract<7:0>(v8716))
  t653 = (0x27 * extract<7:0>(v8716))
  t654 = (0x28 * extract<7:0>(v8716))
  t655 = (0x29 * extract<7:0>(v8716))
  t656 = (0x2a * extract<7:0>(v8716))
  t657 = (0x2b * extract<7:0>(v8716))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14187dffd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14127f724: mov rbp, rsp
    rbp = v2770;

    // 0x14127f737: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14127f73f: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14127f772: imul r9, rsi
    r9 = v2844;

    // 0x14127f7a4: imul r10, rsi
    r10 = v2895;

    // 0x14127f807: mov rdi, rsi
    rdi = v3007;

    // 0x14127f818: mov rsi, rdx
    rsi = v2805;

    // 0x14127f840: sub rdx, rax
    rdx = v3069;

    // 0x14127f853: add r10, rax
    r10 = v3095;

    // 0x14127f85a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14127f862: mov rsi, rdi
    rsi = v3115;

    // 0x14127f873: mov rax, rsi
    rax = v3119;

    // 0x14127f879: mov r14, rax
    r14 = v3130;

    // 0x14127f87c: add r10, rcx
    r10 = v3103;

    // 0x14127f8b2: mov rcx, rax
    rcx = v3196;

    // 0x14127f8b5: mov rdi, rdx
    rdi = v3197;

    // 0x14127f8bb: add rcx, r14
    rcx = v3135;

    // 0x14127f8e7: mov rdx, rcx
    rdx = v3213;

    // 0x14127f8f8: mov r12, rcx
    r12 = v3213;

    // 0x14127f92e: mov rax, rcx
    rax = v3213;

    // 0x14127f97e: mov rdx, rcx
    rdx = v3564;

    // 0x14127f988: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x14127f98c: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14127f996: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14127f9a1: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14127f9ac: mov r13, qword ptr [rax + 0x50]
    r13 = v2054;

    // 0x14127f9b0: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14127f9be: mov rsi, qword ptr [rax + 0xc0]
    rsi = v2390;

    // 0x14127f9cc: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14127f9d7: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14127f9e5: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14127f9f0: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14127f9fe: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x14127fa06: mov rax, rdx
    rax = v3571;

    // 0x14127fa09: sub rax, rcx
    rax = v3709;

    // 0x14127fa0c: imul rax, qword ptr [rbp - 0x20]
    rax = v3711;

    // 0x14127fa11: add rax, rcx
    rax = v3719;

    // 0x14127fa2e: mov rcx, rsi
    rcx = v3640;

    // 0x14127fa4c: sub rcx, rdx
    rcx = v3781;

    // 0x14127fa5c: add rdx, rax
    rdx = v3723;

    // 0x14127fa64: add rdx, rsi
    rdx = v3807;

    // 0x14127fb14: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2805;

    // 0x14127fb3c: mov r10, r9
    r10 = v4028;

    // 0x14127fb49: mov r8, r13
    r8 = v3625;

    // 0x14127fb4c: xor r8, r9
    r8 = t1;

    // 0x14127fb4f: imul r8, r9
    r8 = t2;

    // 0x14127fb53: mov rcx, r8
    rcx = v4049;

    // 0x14127fb56: shr rcx, 0x3c
    rcx = t3;

    // 0x14127fb5a: mov rdi, r8
    rdi = v4049;

    // 0x14127fb5d: shr rdi, 0x20
    rdi = t4;

    // 0x14127fb61: shr rdi, cl
    rdi = t5;

    // 0x14127fb64: xor rdi, r8
    rdi = t6;

    // 0x14127fb71: mov rbx, r13
    rbx = v3625;

    // 0x14127fb74: xor rbx, r8
    rbx = t7;

    // 0x14127fb77: imul rbx, r8
    rbx = t8;

    // 0x14127fb7b: mov rcx, rbx
    rcx = v4096;

    // 0x14127fb7e: shr rcx, 0x3c
    rcx = t9;

    // 0x14127fb82: mov r14, rbx
    r14 = v4096;

    // 0x14127fb85: shr r14, 0x20
    r14 = t10;

    // 0x14127fb89: shr r14, cl
    r14 = t11;

    // 0x14127fb8c: imul rdi, r9
    rdi = t12;

    // 0x14127fb90: xor r14, rbx
    r14 = t13;

    // 0x14127fb93: imul r14, r8
    r14 = t14;

    // 0x14127fba5: mov r9, r13
    r9 = v3625;

    // 0x14127fba8: xor r9, r8
    r9 = t15;

    // 0x14127fbab: imul r9, r8
    r9 = t16;

    // 0x14127fbaf: mov rcx, r9
    rcx = v4162;

    // 0x14127fbb2: shr rcx, 0x3c
    rcx = t17;

    // 0x14127fbb6: mov rbx, r9
    rbx = v4162;

    // 0x14127fbb9: shr rbx, 0x20
    rbx = t18;

    // 0x14127fbbd: shr rbx, cl
    rbx = t19;

    // 0x14127fbc0: xor rbx, r9
    rbx = t20;

    // 0x14127fbc3: imul rbx, r8
    rbx = t21;

    // 0x14127fbc7: xor rbx, rdi
    rbx = t22;

    // 0x14127fbd4: xor r9, rbx
    r9 = t23;

    // 0x14127fbe1: mov rbx, r13
    rbx = v3625;

    // 0x14127fbe4: xor rbx, r8
    rbx = t24;

    // 0x14127fbe7: imul rbx, r8
    rbx = t25;

    // 0x14127fbeb: mov rcx, rbx
    rcx = v4229;

    // 0x14127fbee: shr rcx, 0x3c
    rcx = t26;

    // 0x14127fbf2: mov r14, rbx
    r14 = v4229;

    // 0x14127fbf5: shr r14, 0x20
    r14 = t27;

    // 0x14127fbf9: shr r14, cl
    r14 = t28;

    // 0x14127fbfc: xor r14, rbx
    r14 = t29;

    // 0x14127fbff: imul r14, r8
    r14 = t30;

    // 0x14127fc03: xor r14, rdi
    r14 = t31;

    // 0x14127fc10: xor rcx, r14
    rcx = t32;

    // 0x14127fc13: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3007;

    // 0x14127fc45: mov rax, qword ptr [rbp - 0x28]
    rax = v4009;

    // 0x14127fc80: add rax, rdx
    rax = v4380;

    // 0x14127fc92: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4136;

    // 0x14127fc96: xor rdx, rdi
    rdx = t33;

    // 0x14127fca7: add rax, rdx
    rax = t34;

    // 0x14127fcac: or rcx, r9
    rcx = t35;

    // 0x14127fcaf: sete dl
    rdx = t36;

    // 0x14127fcbc: mov r8, r13
    r8 = v3625;

    // 0x14127fcbf: xor r8, rsi
    r8 = t37;

    // 0x14127fcc2: imul r8, rsi
    r8 = t38;

    // 0x14127fcc6: mov rcx, r8
    rcx = v4492;

    // 0x14127fcc9: shr rcx, 0x3c
    rcx = t39;

    // 0x14127fccd: mov r9, r8
    r9 = v4492;

    // 0x14127fcd0: shr r9, 0x20
    r9 = t40;

    // 0x14127fcd4: shr r9, cl
    r9 = t41;

    // 0x14127fcd7: xor r9, r8
    r9 = t42;

    // 0x14127fcda: imul r9, rsi
    r9 = t43;

    // 0x14127fcde: xor r9, rdi
    r9 = t44;

    // 0x14127fcf3: sete cl
    rcx = t45;

    // 0x14127fcf6: and ecx, edx
    rcx = t46;

    // 0x14127fcf8: mov rbx, rcx
    rbx = v4554;

    // 0x14127fd09: mov rdx, r13
    rdx = v3625;

    // 0x14127fd0c: xor rdx, rdi
    rdx = t47;

    // 0x14127fd0f: imul rdx, rdi
    rdx = t48;

    // 0x14127fd13: mov rcx, rdx
    rcx = v4585;

    // 0x14127fd16: shr rcx, 0x3c
    rcx = t49;

    // 0x14127fd1a: mov rsi, rdx
    rsi = v4585;

    // 0x14127fd1d: shr rsi, 0x20
    rsi = t50;

    // 0x14127fd21: shr rsi, cl
    rsi = t51;

    // 0x14127fd24: xor rsi, rdx
    rsi = t52;

    // 0x14127fd31: mov r9, r13
    r9 = v3625;

    // 0x14127fd34: xor r9, r8
    r9 = t53;

    // 0x14127fd37: imul r9, r8
    r9 = t54;

    // 0x14127fd3b: mov rcx, r9
    rcx = v4632;

    // 0x14127fd3e: shr rcx, 0x3c
    rcx = t55;

    // 0x14127fd42: mov rdx, r9
    rdx = v4632;

    // 0x14127fd45: shr rdx, 0x20
    rdx = t56;

    // 0x14127fd49: shr rdx, cl
    rdx = t57;

    // 0x14127fd4c: imul rsi, rdi
    rsi = t58;

    // 0x14127fd50: xor rdx, r9
    rdx = t59;

    // 0x14127fd53: imul rdx, r8
    rdx = t60;

    // 0x14127fd57: xor rsi, rdx
    rsi = t61;

    // 0x14127fd64: mov r8, r13
    r8 = v3625;

    // 0x14127fd67: xor r8, rdi
    r8 = t62;

    // 0x14127fd6a: imul r8, rdi
    r8 = t63;

    // 0x14127fd6e: mov rcx, r8
    rcx = v4694;

    // 0x14127fd71: shr rcx, 0x3c
    rcx = t64;

    // 0x14127fd75: mov r9, r8
    r9 = v4694;

    // 0x14127fd78: shr r9, 0x20
    r9 = t65;

    // 0x14127fd7c: shr r9, cl
    r9 = t66;

    // 0x14127fd89: xor rcx, rsi
    rcx = t67;

    // 0x14127fd8c: xor r9, r8
    r9 = t68;

    // 0x14127fd8f: imul r9, rdi
    r9 = t69;

    // 0x14127fd93: xor r9, rdx
    r9 = t70;

    // 0x14127fda0: xor rdi, r9
    rdi = t71;

    // 0x14127fda3: or rdi, rcx
    rdi = t72;

    // 0x14127fdb0: mov r8, r13
    r8 = v3625;

    // 0x14127fdb3: xor r8, rsi
    r8 = t73;

    // 0x14127fdb6: imul r8, rsi
    r8 = t74;

    // 0x14127fdba: mov rcx, r8
    rcx = v4777;

    // 0x14127fdbd: shr rcx, 0x3c
    rcx = t75;

    // 0x14127fdc1: mov r9, r8
    r9 = v4777;

    // 0x14127fdc4: shr r9, 0x20
    r9 = t76;

    // 0x14127fdc8: shr r9, cl
    r9 = t77;

    // 0x14127fdcb: xor r9, r8
    r9 = t78;

    // 0x14127fdce: imul r9, rsi
    r9 = t79;

    // 0x14127fdd2: xor r9, rdx
    r9 = t80;

    // 0x14127fddf: xor rcx, r9
    rcx = t81;

    // 0x14127fde2: imul rax, rbx
    rax = t82;

    // 0x14127fdf6: mov r10, qword ptr [rbp - 0x20]
    r10 = v2840;

    // 0x14127fe0e: sub rsi, rax
    rsi = t83;

    // 0x14127fe11: imul rsi, r8
    rsi = v4885;

    // 0x14127fe18: or rcx, rdi
    rcx = t84;

    // 0x14127fe1b: sete r8b
    r8 = t85;

    // 0x14127fe1f: mov rbx, r8
    rbx = v4911;

    // 0x14127fe2c: mov r8, r13
    r8 = v3625;

    // 0x14127fe2f: xor r8, rdi
    r8 = t86;

    // 0x14127fe32: imul r8, rdi
    r8 = t87;

    // 0x14127fe36: mov rcx, r8
    rcx = v4926;

    // 0x14127fe39: shr rcx, 0x3c
    rcx = t88;

    // 0x14127fe3d: mov r9, r8
    r9 = v4926;

    // 0x14127fe40: shr r9, 0x20
    r9 = t89;

    // 0x14127fe44: shr r9, cl
    r9 = t90;

    // 0x14127fe47: and ebx, r10d
    rbx = t91;

    // 0x14127fe4e: xor r9, r8
    r9 = t92;

    // 0x14127fe51: imul r9, rdi
    r9 = t93;

    // 0x14127fe55: xor r9, rdx
    r9 = t94;

    // 0x14127fe5f: add rsi, rax
    rsi = t95;

    // 0x14127fe62: mov rax, r9
    rax = v4985;

    // 0x14127fe65: sub rax, rsi
    rax = t96;

    // 0x14127fe72: add rcx, rax
    rcx = t97;

    // 0x14127fe75: imul rcx, rbx
    rcx = t98;

    // 0x14127fe79: add rcx, rsi
    rcx = t99;

    // 0x14127fe7c: mov r9, rcx
    r9 = v5035;

    // 0x14127fe89: mov rsi, r13
    rsi = v3625;

    // 0x14127fe8c: xor rsi, rdx
    rsi = t100;

    // 0x14127fe8f: imul rsi, rdx
    rsi = t101;

    // 0x14127fe93: mov rcx, rsi
    rcx = v5056;

    // 0x14127fe96: shr rcx, 0x3c
    rcx = t102;

    // 0x14127fe9a: mov rax, rsi
    rax = v5056;

    // 0x14127fe9d: shr rax, 0x20
    rax = t103;

    // 0x14127fea1: shr rax, cl
    rax = t104;

    // 0x14127feae: mov r8, r13
    r8 = v3625;

    // 0x14127feb1: xor r8, rdi
    r8 = t105;

    // 0x14127feb4: imul r8, rdi
    r8 = t106;

    // 0x14127feb8: mov rcx, r8
    rcx = v5096;

    // 0x14127febb: shr rcx, 0x3c
    rcx = t107;

    // 0x14127febf: mov rbx, r8
    rbx = v5096;

    // 0x14127fec2: shr rbx, 0x20
    rbx = t108;

    // 0x14127fec6: shr rbx, cl
    rbx = t109;

    // 0x14127fec9: xor rax, rsi
    rax = t110;

    // 0x14127fecc: imul rax, rdx
    rax = t111;

    // 0x14127fed0: xor rbx, r8
    rbx = t112;

    // 0x14127fed3: imul rbx, rdi
    rbx = t113;

    // 0x14127fed7: xor rbx, rax
    rbx = t114;

    // 0x14127fee4: xor rdx, rbx
    rdx = t115;

    // 0x14127fef1: mov rdi, r13
    rdi = v3625;

    // 0x14127fef4: xor rdi, rsi
    rdi = t116;

    // 0x14127fef7: imul rdi, rsi
    rdi = t117;

    // 0x14127fefb: mov rcx, rdi
    rcx = v5174;

    // 0x14127fefe: shr rcx, 0x3c
    rcx = t118;

    // 0x14127ff02: mov r8, rdi
    r8 = v5174;

    // 0x14127ff05: shr r8, 0x20
    r8 = t119;

    // 0x14127ff09: shr r8, cl
    r8 = t120;

    // 0x14127ff0c: xor r8, rdi
    r8 = t121;

    // 0x14127ff0f: imul r8, rsi
    r8 = t122;

    // 0x14127ff13: xor r8, rax
    r8 = t123;

    // 0x14127ff20: xor rsi, r8
    rsi = t124;

    // 0x14127ff2d: mov r8, r13
    r8 = v3625;

    // 0x14127ff37: xor r8, rdi
    r8 = t125;

    // 0x14127ff3a: imul r8, rdi
    r8 = t126;

    // 0x14127ff3e: mov rcx, r8
    rcx = v5252;

    // 0x14127ff41: shr rcx, 0x3c
    rcx = t127;

    // 0x14127ff45: mov rbx, r8
    rbx = v5252;

    // 0x14127ff48: shr rbx, 0x20
    rbx = t128;

    // 0x14127ff4c: shr rbx, cl
    rbx = t129;

    // 0x14127ff4f: or rsi, rdx
    rsi = t130;

    // 0x14127ff52: xor rbx, r8
    rbx = t131;

    // 0x14127ff55: imul rbx, rdi
    rbx = t132;

    // 0x14127ff59: xor rbx, rax
    rbx = t133;

    // 0x14127ff66: xor rcx, rbx
    rcx = t134;

    // 0x14127ff69: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2938;

    // 0x14127ff7c: mov r11, r9
    r11 = v5043;

    // 0x14127ff7f: sub r10, r9
    r10 = t135;

    // 0x14127ff8d: or rcx, rsi
    rcx = t136;

    // 0x14127ff95: sete cl
    rcx = t137;

    // 0x14127ff9a: mov r8, rcx
    r8 = v5366;

    // 0x14127ffab: xor r13, rdx
    r13 = t138;

    // 0x14127ffae: imul r13, rdx
    r13 = t139;

    // 0x14127ffb2: mov rcx, r13
    rcx = v5395;

    // 0x14127ffb5: shr rcx, 0x3c
    rcx = t140;

    // 0x14127ffb9: mov rbx, r13
    rbx = v5395;

    // 0x14127ffbc: shr rbx, 0x20
    rbx = t141;

    // 0x14127ffc0: shr rbx, cl
    rbx = t142;

    // 0x14127ffc3: xor rbx, r13
    rbx = t143;

    // 0x14127ffc6: imul rbx, rdx
    rbx = t144;

    // 0x14127ffca: xor rbx, rax
    rbx = t145;

    // 0x14127ffcd: mov rax, rbx
    rax = v5435;

    // 0x14127ffd0: sub rax, r9
    rax = t146;

    // 0x14127ffda: sub rax, r10
    rax = v5444;

    // 0x14127ffee: add r9, rax
    r9 = t147;

    // 0x14127fffb: mov rax, r14
    rax = v4293;

    // 0x14127fffe: xor r14, rdi
    r14 = v5492;

    // 0x141280005: mov rcx, r14
    rcx = v5503;

    // 0x14128000c: mov rdx, r14
    rdx = v5503;

    // 0x141280020: mov r12, rax
    r12 = v5494;

    // 0x141280023: xor r12, r15
    r12 = v5532;

    // 0x14128002a: mov rcx, r12
    rcx = v5543;

    // 0x141280031: mov rsi, r12
    rsi = v5543;

    // 0x141280063: mov r14, rax
    r14 = v5494;

    // 0x141280066: mov r12, rax
    r12 = v5494;

    // 0x141280069: xor r14, rdx
    r14 = v5610;

    // 0x141280070: mov rcx, r14
    rcx = v5623;

    // 0x141280077: mov r15, r14
    r15 = v5623;

    // 0x14128009c: mov rax, qword ptr [rbp - 0x18]
    rax = v3007;

    // 0x1412800ab: add r8, r11
    r8 = v5328;

    // 0x1412800b8: sub rdx, r8
    rdx = t148;

    // 0x1412800db: mov r14, r12
    r14 = v5614;

    // 0x1412800e5: xor r14, r11
    r14 = v5747;

    // 0x1412800ec: mov rcx, r14
    rcx = v5769;

    // 0x1412800f3: mov r15, r14
    r15 = v5769;

    // 0x14128011b: mov r15, r11
    r15 = v5833;

    // 0x14128011e: mov r13, qword ptr [rbp - 0x88]
    r13 = v3586;

    // 0x141280125: mov rax, r13
    rax = v5837;

    // 0x141280132: mov r11, qword ptr [rbp - 0x30]
    r11 = v4437;

    // 0x141280136: sub rax, r11
    rax = t149;

    // 0x141280143: add rcx, rax
    rcx = t150;

    // 0x141280146: mov r14, qword ptr [rbp - 0x78]
    r14 = v4956;

    // 0x14128014a: imul rcx, r14
    rcx = t151;

    // 0x14128014e: add r11, rcx
    r11 = t152;

    // 0x141280155: sub rbx, r11
    rbx = t153;

    // 0x141280162: add r11, rbx
    r11 = t154;

    // 0x141280165: sub rax, rcx
    rax = t155;

    // 0x141280168: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4335;

    // 0x141280187: sub rax, r11
    rax = v5923;

    // 0x14128018a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4420;

    // 0x14128018e: add rax, qword ptr [rcx + rbx]
    rax = v5963;

    // 0x1412801a3: xor r12, r10
    r12 = v5992;

    // 0x1412801aa: mov rcx, r12
    rcx = v6001;

    // 0x1412801b1: mov rax, r12
    rax = v6001;

    // 0x1412801d4: sub rax, qword ptr [rbp - 0xb8]
    rax = t156;

    // 0x1412801db: sub rax, qword ptr [rbp - 0xc0]
    rax = v6079;

    // 0x1412801e2: sub rax, r9
    rax = v6087;

    // 0x1412801e5: sub rax, rdx
    rax = v6095;

    // 0x1412801f2: add rcx, rax
    rcx = t157;

    // 0x1412801f5: add r8, r13
    r8 = t158;

    // 0x1412801f8: add r8, rdx
    r8 = v6121;

    // 0x141280209: add r8, rax
    r8 = t159;

    // 0x14128020c: add r8, rcx
    r8 = v6143;

    // 0x14128022e: mov r13, qword ptr [rbp - 0x90]
    r13 = v3599;

    // 0x141280235: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3653;

    // 0x141280239: sub r13, rsi
    r13 = t160;

    // 0x14128023c: mov rax, qword ptr [rbp - 0x60]
    rax = v4554;

    // 0x141280240: imul rax, r13
    rax = t161;

    // 0x141280244: add rsi, rax
    rsi = t162;

    // 0x141280247: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3640;

    // 0x14128024e: sub rdx, rsi
    rdx = t163;

    // 0x141280251: add rcx, rdx
    rcx = t164;

    // 0x141280254: imul rcx, qword ptr [rbp - 0x98]
    rcx = v6225;

    // 0x14128025c: add rsi, rcx
    rsi = t165;

    // 0x14128025f: add rcx, rax
    rcx = t166;

    // 0x141280262: sub r13, rcx
    r13 = t167;

    // 0x141280265: imul r13, r14
    r13 = t168;

    // 0x141280269: add r13, rsi
    r13 = t169;

    // 0x141280271: mov r12, qword ptr [rbp - 0x58]
    r12 = v3679;

    // 0x141280275: mov eax, r12d
    rax = t170;

    // 0x141280278: and eax, esi
    rax = t171;

    // 0x14128027a: add eax, eax
    rax = t172;

    // 0x14128027c: lea edi, [r12 + rsi]
    rdi = t173;

    // 0x141280286: and edi, r10d
    rdi = t174;

    // 0x141280289: neg eax
    rax = t175;

    // 0x14128028b: lea r8d, [r12 + rax]
    r8 = t176;

    // 0x14128028f: add r8d, 0x9c4be
    r8 = t177;

    // 0x141280296: and r8d, r10d
    r8 = t178;

    // 0x141280299: mov rcx, r12
    rcx = v6275;

    // 0x14128029c: shr rcx, 0x15
    rcx = t179;

    // 0x1412802a0: mov rax, r12
    rax = v6275;

    // 0x1412802a3: shr rax, 0x14
    rax = t180;

    // 0x1412802a7: and eax, 0x184e58
    rax = t181;

    // 0x1412802b1: setb r9b
    r9 = t182;

    // 0x1412802bb: seta r11b
    r11 = t183;

    // 0x1412802bf: add ecx, r9d
    rcx = t184;

    // 0x1412802c8: lea edi, [rcx + r14]
    rdi = t185;

    // 0x1412802cc: mov esi, edi
    rsi = t185;

    // 0x1412802ce: sub edi, eax
    rdi = t186;

    // 0x1412802d0: sub edi, r11d
    rdi = t187;

    // 0x1412802d3: mov ebx, edi
    rbx = t187;

    // 0x1412802d5: shl rdi, 0x15
    rdi = t188;

    // 0x1412802d9: or r8, rdi
    r8 = t189;

    // 0x1412802dc: and esi, r10d
    rsi = t190;

    // 0x1412802df: and ebx, r10d
    rbx = t191;

    // 0x1412802e2: mov r15, r12
    r15 = v6275;

    // 0x1412802e5: shr r15, 0x2a
    r15 = t192;

    // 0x1412802e9: shr r12, 0x29
    r12 = t193;

    // 0x1412802ed: and r12d, 0x14e190
    r12 = t194;

    // 0x1412802fd: sete r10b
    r10 = t195;

    // 0x141280301: mov edi, r10d
    rdi = t196;

    // 0x141280304: mov edx, r9d
    rdx = t197;

    // 0x141280307: and edi, r9d
    rdi = t198;

    // 0x141280310: setb r9b
    r9 = t199;

    // 0x141280314: or edi, r9d
    rdi = t200;

    // 0x14128031c: seta r14b
    r14 = t201;

    // 0x141280324: or eax, r11d
    rax = t202;

    // 0x141280327: neg eax
    rax = t203;

    // 0x141280330: sete bl
    rbx = t204;

    // 0x141280333: add edi, r15d
    rdi = t205;

    // 0x141280336: mov esi, ebx
    rsi = t206;

    // 0x141280338: and esi, r11d
    rsi = t207;

    // 0x14128033b: or esi, r14d
    rsi = t208;

    // 0x141280343: add eax, edi
    rax = t209;

    // 0x141280345: mov r15d, eax
    r15 = t209;

    // 0x141280348: sub eax, r12d
    rax = t210;

    // 0x14128034b: sub eax, esi
    rax = t211;

    // 0x14128034d: mov r11d, eax
    r11 = t211;

    // 0x141280350: shl rax, 0x2a
    rax = t212;

    // 0x14128035e: and r8, rcx
    r8 = t213;

    // 0x141280361: or r8, rax
    r8 = t214;

    // 0x141280364: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3679;

    // 0x141280368: mov rax, rcx
    rax = v6685;

    // 0x14128036b: shr rax, 0x3f
    rax = t215;

    // 0x14128036f: xor eax, dword ptr [rbp - 0x40]
    rax = t216;

    // 0x141280372: shr rcx, 0x3e
    rcx = t217;

    // 0x141280376: xor cl, al
    rcx = t218;

    // 0x141280378: and r10b, dl
    r10 = t219;

    // 0x14128037b: or r9b, r10b
    r9 = t220;

    // 0x141280383: and r15d, eax
    r15 = t221;

    // 0x141280386: and r11d, eax
    r11 = t222;

    // 0x14128038f: sete al
    rax = t223;

    // 0x141280392: and al, r9b
    rax = t224;

    // 0x14128039d: setb dl
    rdx = t225;

    // 0x1412803a0: or dl, al
    rdx = t226;

    // 0x1412803a2: xor dl, cl
    rdx = t227;

    // 0x1412803a7: seta al
    rax = t228;

    // 0x1412803aa: and bl, byte ptr [rbp - 0x48]
    rbx = t229;

    // 0x1412803ad: or r14b, bl
    r14 = t230;

    // 0x1412803b0: or esi, r12d
    rsi = t231;

    // 0x1412803b3: neg esi
    rsi = t232;

    // 0x1412803bb: sete cl
    rcx = t233;

    // 0x1412803be: and cl, r14b
    rcx = t234;

    // 0x1412803c1: or cl, al
    rcx = t235;

    // 0x1412803c3: xor cl, dl
    rcx = t236;

    // 0x1412803c5: movzx eax, cl
    rax = t237;

    // 0x1412803c8: shl rax, 0x3f
    rax = t238;

    // 0x1412803cc: btr r8, 0x3f
    r8 = t239;

    // 0x1412803d1: or r8, rax
    r8 = t240;

    // 0x1412803de: imul rdi, qword ptr [rbp - 0x90]
    rdi = t241;

    // 0x1412803f0: imul rax, r8
    rax = t242;

    // 0x1412803f4: sub r8, r13
    r8 = t243;

    // 0x1412803fc: sub rax, r13
    rax = t244;

    // 0x1412803ff: sub rdi, r13
    rdi = t245;

    // 0x141280402: lea rcx, [r8 + r13]
    rcx = v6265;

    // 0x141280406: sub rax, r8
    rax = v6908;

    // 0x141280409: sub rdi, r8
    rdi = v6916;

    // 0x141280411: add rcx, rax
    rcx = v6924;

    // 0x141280414: sub rdi, rax
    rdi = v6934;

    // 0x141280417: mov rax, qword ptr [rbp - 0x10]
    rax = v5714;

    // 0x14128041b: or rax, qword ptr [rbp - 0x18]
    rax = v6032;

    // 0x141280427: add rdi, rcx
    rdi = v6946;

    // 0x14128042a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3115;

    // 0x141280431: mov rcx, rsi
    rcx = v6994;

    // 0x141280442: mov rax, rcx
    rax = v6998;

    // 0x141280448: mov r8, rax
    r8 = v7009;

    // 0x14128046f: mov rsi, rdx
    rsi = v7040;

    // 0x141280475: add rax, r8
    rax = v7014;

    // 0x1412804a5: mov r10, rax
    r10 = v7054;

    // 0x1412804b2: mov r14, rax
    r14 = v7054;

    // 0x1412804e9: mov r8, rax
    r8 = v7054;

    // 0x141280501: mov r9, rax
    r9 = v7054;

    // 0x141280561: mov r11, rax
    r11 = v7054;

    // 0x1412805a6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x1412805aa: mov r8, qword ptr [rbp - 0x28]
    r8 = v6151;

    // 0x1412805b5: mov rdi, rdx
    rdi = v7556;

    // 0x1412805c7: btr rcx, 0x3f
    rcx = v7436;

    // 0x1412805cc: or rcx, rax
    rcx = v7610;

    // 0x1412805dd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3612;

    // 0x1412805e4: sub rcx, rsi
    rcx = t246;

    // 0x1412805e7: mov r10, qword ptr [rbp - 0x80]
    r10 = v5338;

    // 0x1412805ef: sub rax, rsi
    rax = t247;

    // 0x1412805fc: imul rdx, rsi
    rdx = t248;

    // 0x141280600: add rsi, rcx
    rsi = v7625;

    // 0x141280603: sub rax, rcx
    rax = v7641;

    // 0x141280606: sub rdx, rcx
    rdx = v7651;

    // 0x141280609: mov r14, qword ptr [rbp - 0x20]
    r14 = v5366;

    // 0x141280611: add rsi, rax
    rsi = v7655;

    // 0x141280614: sub rdx, rax
    rdx = v7671;

    // 0x141280617: mov r9, qword ptr [rbp - 0x10]
    r9 = v6964;

    // 0x14128061f: add rdx, rsi
    rdx = v7685;

    // 0x141280626: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4380;

    // 0x141280634: mov r8b, byte ptr [rbp - 1]
    r8 = t249;

    // 0x141280641: or rcx, r14
    rcx = v7749;

    // 0x141280644: imul rcx, rdx
    rcx = v7728;

    // 0x141280659: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4401;

    // 0x14128066a: add rcx, rdx
    rcx = v7791;

    // 0x141280671: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3625;

    // 0x141280678: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5935;

    // 0x14128067f: sub rdx, rcx
    rdx = t250;

    // 0x141280686: add rdx, rcx
    rdx = v7818;

    // 0x14128068d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3627;

    // 0x141280694: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4316;

    // 0x14128069b: sub rdx, rcx
    rdx = t251;

    // 0x1412806a2: add rdx, rcx
    rdx = v7853;

    // 0x1412806b6: imul rdx, qword ptr [rbp - 0x60]
    rdx = t252;

    // 0x1412806c5: add rcx, rdx
    rcx = t253;

    // 0x1412806c8: imul rcx, qword ptr [rbp - 0x98]
    rcx = v7896;

    // 0x1412806d0: or r8b, byte ptr [rbp - 3]
    r8 = t249;

    // 0x1412806d4: mov r13, qword ptr [rbp - 0x138]
    r13 = v3692;

    // 0x1412806db: sub rax, r13
    rax = t254;

    // 0x1412806e6: sub rdx, rcx
    rdx = t255;

    // 0x1412806f3: add rsi, rdx
    rsi = t256;

    // 0x1412806f6: mov r9, qword ptr [rbp - 0x78]
    r9 = v4956;

    // 0x1412806fa: imul rsi, r9
    rsi = t257;

    // 0x1412806fe: sub rdx, rsi
    rdx = t258;

    // 0x14128070b: add rdi, rdx
    rdi = t259;

    // 0x141280720: or r8, r9
    r8 = v7958;

    // 0x14128072d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3115;

    // 0x141280746: mov r9, qword ptr [rbp - 0x140]
    r9 = v3564;

    // 0x141280750: imul rbx, r8
    rbx = t260;

    // 0x141280754: add rbx, r9
    rbx = t261;

    // 0x141280761: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2805;

    // 0x14128076c: sub r8, r13
    r8 = t262;

    // 0x14128076f: sub r8, rax
    r8 = v8055;

    // 0x14128077c: add r9, r8
    r9 = t263;

    // 0x14128077f: sub r11, rbx
    r11 = t264;

    // 0x14128078a: sub rdx, rdi
    rdx = v7964;

    // 0x141280797: add r8, rdx
    r8 = t265;

    // 0x14128079a: add r8, 0x11bc1
    r8 = t266;

    // 0x1412807b7: add r15, r12
    r15 = v8049;

    // 0x1412807c8: add r12, qword ptr [rbp - 0x150]
    r12 = v3037;

    // 0x1412807cf: mov rax, qword ptr [rbp - 0x10]
    rax = v6964;

    // 0x1412807d7: add r12, r15
    r12 = v8137;

    // 0x1412807da: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x1412807e5: sub r10, rbx
    r10 = t264;

    // 0x1412807e8: add rbx, r11
    rbx = v8039;

    // 0x1412807eb: sub r10, r11
    r10 = v8186;

    // 0x1412807f2: add r10, rbx
    r10 = v8194;

    // 0x1412807fc: mov r10, qword ptr [rbp - 0x148]
    r10 = v3666;

    // 0x141280803: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5614;

    // 0x14128080a: sub r11, r10
    r11 = t267;

    // 0x141280811: add r11, r10
    r11 = v8233;

    // 0x14128081b: mov r10, qword ptr [rbp - 0x130]
    r10 = v4299;

    // 0x141280822: mov r11, qword ptr [rbp - 0x58]
    r11 = v3679;

    // 0x141280826: sub r10, r11
    r10 = t268;

    // 0x14128082d: mov rbx, rax
    rbx = v8159;

    // 0x141280830: add r10, r11
    r10 = v8270;

    // 0x14128083a: mov r12, r14
    r12 = v8173;

    // 0x141280847: imul r10, r13
    r10 = t269;

    // 0x14128084b: mov rax, qword ptr [rbp - 0x38]
    rax = v7925;

    // 0x14128084f: lea r11, [rax + r13]
    r11 = v7915;

    // 0x141280853: sub r10, rax
    r10 = v8309;

    // 0x141280856: add r11, r9
    r11 = v8315;

    // 0x141280859: sub r10, r9
    r10 = v8317;

    // 0x141280860: add r10, r11
    r10 = v8325;

    // 0x141280874: add rax, qword ptr [rbp - 0xe0]
    rax = t270;

    // 0x14128087b: mov r11, qword ptr [rbp - 0x88]
    r11 = v3586;

    // 0x141280882: mov r9, qword ptr [rbp - 0x30]
    r9 = v5886;

    // 0x141280886: add r9, r11
    r9 = t271;

    // 0x141280889: add r9, qword ptr [rbp - 0xe8]
    r9 = v8378;

    // 0x141280890: mov r10, r9
    r10 = v8386;

    // 0x14128089d: add r9, r10
    r9 = t272;

    // 0x1412808a4: add r9, rax
    r9 = v8398;

    // 0x1412808c9: mov rax, qword ptr [rbp - 0x118]
    rax = v4985;

    // 0x1412808d0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5841;

    // 0x1412808d7: sub r10, rax
    r10 = t273;

    // 0x1412808da: add r9, r10
    r9 = t274;

    // 0x1412808dd: add rax, r11
    rax = t275;

    // 0x1412808e0: mov r10, rax
    r10 = v8468;

    // 0x1412808ed: add rax, r10
    rax = t276;

    // 0x1412808f4: add rax, r9
    rax = v8480;

    // 0x141280911: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3640;

    // 0x141280928: add r9, rax
    r9 = v8537;

    // 0x14128093c: imul rax, qword ptr [rbp - 0x60]
    rax = t277;

    // 0x141280941: sub rdx, r8
    rdx = v8097;

    // 0x14128094e: add r9, rdx
    r9 = t278;

    // 0x141280955: add rax, r10
    rax = t279;

    // 0x141280958: add rax, rcx
    rax = t280;

    // 0x14128095b: add rax, rsi
    rax = t281;

    // 0x14128095e: add rax, rdi
    rax = v8608;

    // 0x141280961: add rax, r8
    rax = v8616;

    // 0x141280964: add rax, r9
    rax = v8624;

    // 0x141280971: add rcx, rax
    rcx = t282;

    // 0x141280974: add rcx, qword ptr [rbp - 0x28]
    rcx = t283;

    // 0x14128097f: pop rbp
    rbp = v2057;

    // 0x1403cb0e6: mov rsp, r12
    rsp = v8305;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6986;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7707;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7799;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7834;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7869;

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
    rax = v8214;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8249;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8286;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8345;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cb0f6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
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
    *(uint8_t*)0x7fff001fee77 = t291;
    *(uint8_t*)0x7fff001fee76 = t292;
    *(uint8_t*)0x7fff001fee75 = t293;
    *(uint8_t*)0x7fff001fee74 = t294;
    *(uint8_t*)0x7fff001fee73 = t295;
    *(uint8_t*)0x7fff001fee72 = t296;
    *(uint8_t*)0x7fff001fee71 = t297;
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
    *(uint8_t*)0x7fff001fee97 = t298;
    *(uint8_t*)0x7fff001fee96 = t299;
    *(uint8_t*)0x7fff001fee95 = t300;
    *(uint8_t*)0x7fff001fee94 = t301;
    *(uint8_t*)0x7fff001fee93 = t302;
    *(uint8_t*)0x7fff001fee92 = t303;
    *(uint8_t*)0x7fff001fee91 = t304;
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
    *(uint8_t*)0x7fff001feecf = t305;
    *(uint8_t*)0x7fff001feece = t306;
    *(uint8_t*)0x7fff001feecd = t307;
    *(uint8_t*)0x7fff001feecc = t308;
    *(uint8_t*)0x7fff001feecb = t309;
    *(uint8_t*)0x7fff001feeca = t310;
    *(uint8_t*)0x7fff001feec9 = t311;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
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
    *(uint8_t*)0x7fff001fef2f = t319;
    *(uint8_t*)0x7fff001fef2e = t320;
    *(uint8_t*)0x7fff001fef2d = t321;
    *(uint8_t*)0x7fff001fef2c = t322;
    *(uint8_t*)0x7fff001fef2b = t323;
    *(uint8_t*)0x7fff001fef2a = t324;
    *(uint8_t*)0x7fff001fef29 = t325;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t326;
    *(uint8_t*)0x7fff001fef3e = t327;
    *(uint8_t*)0x7fff001fef3d = t328;
    *(uint8_t*)0x7fff001fef3c = t329;
    *(uint8_t*)0x7fff001fef3b = t330;
    *(uint8_t*)0x7fff001fef3a = t331;
    *(uint8_t*)0x7fff001fef39 = t332;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t333;
    *(uint8_t*)0x7fff001fef46 = t334;
    *(uint8_t*)0x7fff001fef45 = t335;
    *(uint8_t*)0x7fff001fef44 = t336;
    *(uint8_t*)0x7fff001fef43 = t337;
    *(uint8_t*)0x7fff001fef42 = t338;
    *(uint8_t*)0x7fff001fef41 = t339;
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
    *(uint8_t*)0x7fff001fef67 = t340;
    *(uint8_t*)0x7fff001fef66 = t341;
    *(uint8_t*)0x7fff001fef65 = t342;
    *(uint8_t*)0x7fff001fef64 = t343;
    *(uint8_t*)0x7fff001fef63 = t344;
    *(uint8_t*)0x7fff001fef62 = t345;
    *(uint8_t*)0x7fff001fef61 = t346;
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
    *(uint8_t*)0x7fff001fef97 = t347;
    *(uint8_t*)0x7fff001fef96 = t348;
    *(uint8_t*)0x7fff001fef95 = t349;
    *(uint8_t*)0x7fff001fef94 = t350;
    *(uint8_t*)0x7fff001fef93 = t351;
    *(uint8_t*)0x7fff001fef92 = t352;
    *(uint8_t*)0x7fff001fef91 = t353;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t354;
    *(uint8_t*)0x7fff001fef9e = t355;
    *(uint8_t*)0x7fff001fef9d = t356;
    *(uint8_t*)0x7fff001fef9c = t357;
    *(uint8_t*)0x7fff001fef9b = t358;
    *(uint8_t*)0x7fff001fef9a = t359;
    *(uint8_t*)0x7fff001fef99 = t360;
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
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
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

    // 0x1404347bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14187e00e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14187e01f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14127f723: push rbp
    *(uint8_t*)0x7fff001fee37 = t340;
    *(uint8_t*)0x7fff001fee36 = t341;
    *(uint8_t*)0x7fff001fee35 = t342;
    *(uint8_t*)0x7fff001fee34 = t343;
    *(uint8_t*)0x7fff001fee33 = t344;
    *(uint8_t*)0x7fff001fee32 = t345;
    *(uint8_t*)0x7fff001fee31 = t346;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14127f733: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x14127f751: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26a650b2f4db387b;

    // 0x14127f754: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14127f764: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26a650b2f4db387c;

    // 0x14127f776: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x14127f7b2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe3de1712cc29d6e3;

    // 0x14127f7b5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14127f7c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe3de1712cc29d6e4;

    // 0x14127f7cc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2938;

    // 0x14127f800: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xab6ac073c8183902;

    // 0x14127f80a: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3007;

    // 0x14127f81b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x14127f826: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x7f;
    *(uint8_t*)0x7fff001fece6 = 0x69;
    *(uint8_t*)0x7fff001fece5 = 0xf8;
    *(uint8_t*)0x7fff001fece4 = 0x97;
    *(uint8_t*)0x7fff001fece3 = 0x68;
    *(uint8_t*)0x7fff001fece2 = 0xe7;
    *(uint8_t*)0x7fff001fece1 = 0xa0;
    *(uint64_t*)0x7fff001fece0 = v3037;

    // 0x14127f891: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3115;

    // 0x14127f8f4: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x14127f909: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127f90f: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x14127f947: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127f95d: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x234258;

    // 0x14127f981: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x51;
    *(uint8_t*)0x7fff001fecf6 = 0x5a;
    *(uint8_t*)0x7fff001fecf5 = 0x8;
    *(uint8_t*)0x7fff001fecf4 = 0xd0;
    *(uint8_t*)0x7fff001fecf3 = 0x96;
    *(uint8_t*)0x7fff001fecf2 = 0x27;
    *(uint8_t*)0x7fff001fecf1 = 0xa3;
    *(uint64_t*)0x7fff001fecf0 = v3564;

    // 0x14127f98f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xce;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x52;
    *(uint8_t*)0x7fff001fedac = 0xa7;
    *(uint8_t*)0x7fff001fedab = 0x89;
    *(uint8_t*)0x7fff001fedaa = 0x6b;
    *(uint8_t*)0x7fff001feda9 = 0x5a;
    *(uint64_t*)0x7fff001feda8 = v3586;

    // 0x14127f99a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t368;
    *(uint8_t*)0x7fff001feda6 = t369;
    *(uint8_t*)0x7fff001feda5 = t370;
    *(uint8_t*)0x7fff001feda4 = t371;
    *(uint8_t*)0x7fff001feda3 = t372;
    *(uint8_t*)0x7fff001feda2 = t373;
    *(uint8_t*)0x7fff001feda1 = t374;
    *(uint64_t*)0x7fff001feda0 = v3599;

    // 0x14127f9a5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t375;
    *(uint8_t*)0x7fff001fed16 = t376;
    *(uint8_t*)0x7fff001fed15 = t377;
    *(uint8_t*)0x7fff001fed14 = t378;
    *(uint8_t*)0x7fff001fed13 = t379;
    *(uint8_t*)0x7fff001fed12 = t380;
    *(uint8_t*)0x7fff001fed11 = t381;
    *(uint64_t*)0x7fff001fed10 = v3612;

    // 0x14127f9b7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t382;
    *(uint8_t*)0x7fff001fed0e = t383;
    *(uint8_t*)0x7fff001fed0d = t384;
    *(uint8_t*)0x7fff001fed0c = t385;
    *(uint8_t*)0x7fff001fed0b = t386;
    *(uint8_t*)0x7fff001fed0a = t387;
    *(uint8_t*)0x7fff001fed09 = t388;
    *(uint64_t*)0x7fff001fed08 = v3627;

    // 0x14127f9c5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3640;

    // 0x14127f9d3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t389;
    *(uint8_t*)0x7fff001fedee = t390;
    *(uint8_t*)0x7fff001feded = t391;
    *(uint8_t*)0x7fff001fedec = t392;
    *(uint8_t*)0x7fff001fedeb = t393;
    *(uint8_t*)0x7fff001fedea = t394;
    *(uint8_t*)0x7fff001fede9 = t395;
    *(uint64_t*)0x7fff001fede8 = v3653;

    // 0x14127f9de: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t396;
    *(uint8_t*)0x7fff001fecee = t397;
    *(uint8_t*)0x7fff001feced = t398;
    *(uint8_t*)0x7fff001fecec = t399;
    *(uint8_t*)0x7fff001feceb = t400;
    *(uint8_t*)0x7fff001fecea = t401;
    *(uint8_t*)0x7fff001fece9 = t402;
    *(uint64_t*)0x7fff001fece8 = v3666;

    // 0x14127f9ec: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t403;
    *(uint8_t*)0x7fff001fedde = t404;
    *(uint8_t*)0x7fff001feddd = t405;
    *(uint8_t*)0x7fff001feddc = t406;
    *(uint8_t*)0x7fff001feddb = t407;
    *(uint8_t*)0x7fff001fedda = t408;
    *(uint8_t*)0x7fff001fedd9 = t409;
    *(uint64_t*)0x7fff001fedd8 = v3679;

    // 0x14127f9f7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t410;
    *(uint8_t*)0x7fff001fecfe = t411;
    *(uint8_t*)0x7fff001fecfd = t412;
    *(uint8_t*)0x7fff001fecfc = t413;
    *(uint8_t*)0x7fff001fecfb = t414;
    *(uint8_t*)0x7fff001fecfa = t415;
    *(uint8_t*)0x7fff001fecf9 = t416;
    *(uint64_t*)0x7fff001fecf8 = v3692;

    // 0x14127fa71: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v3819;

    // 0x14127fb35: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4009;

    // 0x14127fb97: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t417;
    *(uint8_t*)0x7fff001fee06 = t418;
    *(uint8_t*)0x7fff001fee05 = t419;
    *(uint8_t*)0x7fff001fee04 = t420;
    *(uint8_t*)0x7fff001fee03 = t421;
    *(uint8_t*)0x7fff001fee02 = t422;
    *(uint8_t*)0x7fff001fee01 = t423;
    *(uint64_t*)0x7fff001fee00 = v4136;

    // 0x14127fc2b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4299;

    // 0x14127fc3a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4316;

    // 0x14127fc4d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4335;

    // 0x14127fc61: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x61;
    *(uint8_t*)0x7fff001fed2e = 0xa6;
    *(uint8_t*)0x7fff001fed2d = 0x72;
    *(uint8_t*)0x7fff001fed2c = 0x86;
    *(uint8_t*)0x7fff001fed2b = 0xd7;
    *(uint8_t*)0x7fff001fed2a = 0x24;
    *(uint8_t*)0x7fff001fed29 = 0xdb;
    *(uint64_t*)0x7fff001fed28 = v4359;

    // 0x14127fc75: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xfa;
    *(uint8_t*)0x7fff001fed3e = 0x1e;
    *(uint8_t*)0x7fff001fed3d = 0x94;
    *(uint8_t*)0x7fff001fed3c = 0x71;
    *(uint8_t*)0x7fff001fed3b = 0xf3;
    *(uint8_t*)0x7fff001fed3a = 0xfa;
    *(uint8_t*)0x7fff001fed39 = 0x5b;
    *(uint64_t*)0x7fff001fed38 = v4380;

    // 0x14127fc83: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xfa;
    *(uint8_t*)0x7fff001fed36 = 0x1e;
    *(uint8_t*)0x7fff001fed35 = 0x94;
    *(uint8_t*)0x7fff001fed34 = 0x71;
    *(uint8_t*)0x7fff001fed33 = 0xf3;
    *(uint8_t*)0x7fff001fed32 = 0xfa;
    *(uint8_t*)0x7fff001fed31 = 0x5b;
    *(uint64_t*)0x7fff001fed30 = v4401;

    // 0x14127fc8e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4420;

    // 0x14127fc99: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t424;
    *(uint8_t*)0x7fff001fee06 = t425;
    *(uint8_t*)0x7fff001fee05 = t426;
    *(uint8_t*)0x7fff001fee04 = t427;
    *(uint8_t*)0x7fff001fee03 = t428;
    *(uint8_t*)0x7fff001fee02 = t429;
    *(uint8_t*)0x7fff001fee01 = t430;
    *(uint64_t*)0x7fff001fee00 = v4437;

    // 0x14127fceb: cmp r9, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x14127fcf6: and ecx, edx
    *(bytes<0>*)<sym> = t432;

    // 0x14127fcfb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t433;
    *(uint8_t*)0x7fff001fedd6 = t434;
    *(uint8_t*)0x7fff001fedd5 = t435;
    *(uint8_t*)0x7fff001fedd4 = t436;
    *(uint8_t*)0x7fff001fedd3 = t437;
    *(uint8_t*)0x7fff001fedd2 = t438;
    *(uint8_t*)0x7fff001fedd1 = t439;
    *(uint64_t*)0x7fff001fedd0 = v4554;

    // 0x14127fdec: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x8a;

    // 0x14127fdf2: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x80;
    *(uint8_t*)0x7fff001fedf6 = 0xcd;
    *(uint8_t*)0x7fff001fedf5 = 0xfc;
    *(uint8_t*)0x7fff001fedf4 = 0x50;
    *(uint8_t*)0x7fff001fedf3 = 0xa4;
    *(uint8_t*)0x7fff001fedf2 = 0x83;
    *(uint8_t*)0x7fff001fedf1 = 0x2b;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x14127fdfd: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4865;

    // 0x14127fe47: and ebx, r10d
    *(bytes<0>*)<sym> = t440;

    // 0x14127fe4a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t441;
    *(uint8_t*)0x7fff001fedbe = t442;
    *(uint8_t*)0x7fff001fedbd = t443;
    *(uint8_t*)0x7fff001fedbc = t444;
    *(uint8_t*)0x7fff001fedbb = t445;
    *(uint8_t*)0x7fff001fedba = t446;
    *(uint8_t*)0x7fff001fedb9 = t447;
    *(uint64_t*)0x7fff001fedb8 = v4956;

    // 0x14127fe58: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t448;
    *(uint8_t*)0x7fff001fed1e = t449;
    *(uint8_t*)0x7fff001fed1d = t450;
    *(uint8_t*)0x7fff001fed1c = t451;
    *(uint8_t*)0x7fff001fed1b = t452;
    *(uint8_t*)0x7fff001fed1a = t453;
    *(uint8_t*)0x7fff001fed19 = t454;
    *(uint64_t*)0x7fff001fed18 = v4985;

    // 0x14127ff30: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t455;
    *(uint8_t*)0x7fff001fed66 = t456;
    *(uint8_t*)0x7fff001fed65 = t457;
    *(uint8_t*)0x7fff001fed64 = t458;
    *(uint8_t*)0x7fff001fed63 = t459;
    *(uint8_t*)0x7fff001fed62 = t460;
    *(uint8_t*)0x7fff001fed61 = t461;
    *(uint64_t*)0x7fff001fed60 = v3625;

    // 0x14127ff85: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5338;

    // 0x14127ff9d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5366;

    // 0x14127ffd3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t462;
    *(uint8_t*)0x7fff001fed7e = t463;
    *(uint8_t*)0x7fff001fed7d = t464;
    *(uint8_t*)0x7fff001fed7c = t465;
    *(uint8_t*)0x7fff001fed7b = t466;
    *(uint8_t*)0x7fff001fed7a = t467;
    *(uint8_t*)0x7fff001fed79 = t468;
    *(uint64_t*)0x7fff001fed78 = v5043;

    // 0x14127ffdd: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5351;

    // 0x1412800bf: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5714;

    // 0x1412800de: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5614;

    // 0x141280114: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3e4c3d846ed4600b;

    // 0x14128012b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x31;
    *(uint8_t*)0x7fff001fed46 = 0xb4;
    *(uint8_t*)0x7fff001fed45 = 0xad;
    *(uint8_t*)0x7fff001fed44 = 0x58;
    *(uint8_t*)0x7fff001fed43 = 0x76;
    *(uint8_t*)0x7fff001fed42 = 0x94;
    *(uint8_t*)0x7fff001fed41 = 0xa5;
    *(uint64_t*)0x7fff001fed40 = v5841;

    // 0x141280151: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t469;
    *(uint8_t*)0x7fff001fee06 = t470;
    *(uint8_t*)0x7fff001fee05 = t471;
    *(uint8_t*)0x7fff001fee04 = t472;
    *(uint8_t*)0x7fff001fee03 = t473;
    *(uint8_t*)0x7fff001fee02 = t474;
    *(uint8_t*)0x7fff001fee01 = t475;
    *(uint64_t*)0x7fff001fee00 = v5886;

    // 0x141280174: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5935;

    // 0x141280180: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5948;

    // 0x141280192: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t476;
    *(uint8_t*)0x7fff001fed56 = t477;
    *(uint8_t*)0x7fff001fed55 = t478;
    *(uint8_t*)0x7fff001fed54 = t479;
    *(uint8_t*)0x7fff001fed53 = t480;
    *(uint8_t*)0x7fff001fed52 = t481;
    *(uint8_t*)0x7fff001fed51 = t482;
    *(uint64_t*)0x7fff001fed50 = v5973;

    // 0x1412801c2: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6032;

    // 0x1412801d0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xea;
    *(uint8_t*)0x7fff001fede6 = 0xc5;
    *(uint8_t*)0x7fff001fede5 = 0x87;
    *(uint8_t*)0x7fff001fede4 = 0xb5;
    *(uint8_t*)0x7fff001fede3 = 0x18;
    *(uint8_t*)0x7fff001fede2 = 0x11;
    *(uint8_t*)0x7fff001fede1 = 0xa6;
    *(uint64_t*)0x7fff001fede0 = v6061;

    // 0x14128020f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t483;
    *(uint8_t*)0x7fff001fee0e = t484;
    *(uint8_t*)0x7fff001fee0d = t485;
    *(uint8_t*)0x7fff001fee0c = t486;
    *(uint8_t*)0x7fff001fee0b = t487;
    *(uint8_t*)0x7fff001fee0a = t488;
    *(uint8_t*)0x7fff001fee09 = t489;
    *(uint64_t*)0x7fff001fee08 = v6151;

    // 0x141280275: mov eax, r12d
    *(bytes<0>*)<sym> = t490;

    // 0x141280278: and eax, esi
    *(bytes<0>*)<sym> = t491;

    // 0x14128027a: add eax, eax
    *(bytes<0>*)<sym> = t492;

    // 0x14128027c: lea edi, [r12 + rsi]
    *(bytes<0>*)<sym> = t493;

    // 0x141280286: and edi, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x141280289: neg eax
    *(bytes<0>*)<sym> = t495;

    // 0x14128028b: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t496;

    // 0x14128028f: add r8d, 0x9c4be
    *(bytes<0>*)<sym> = t497;

    // 0x141280296: and r8d, r10d
    *(bytes<0>*)<sym> = t498;

    // 0x1412802a7: and eax, 0x184e58
    *(bytes<0>*)<sym> = t499;

    // 0x1412802af: cmp edi, esi
    *(bytes<0>*)<sym> = t500;

    // 0x1412802b8: cmp r8d, edi
    *(bytes<0>*)<sym> = t501;

    // 0x1412802bf: add ecx, r9d
    *(bytes<0>*)<sym> = t502;

    // 0x1412802c8: lea edi, [rcx + r14]
    *(bytes<0>*)<sym> = t503;

    // 0x1412802ce: sub edi, eax
    *(bytes<0>*)<sym> = t504;

    // 0x1412802d0: sub edi, r11d
    *(bytes<0>*)<sym> = t505;

    // 0x1412802dc: and esi, r10d
    *(bytes<0>*)<sym> = t506;

    // 0x1412802df: and ebx, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x1412802ed: and r12d, 0x14e190
    *(bytes<0>*)<sym> = t508;

    // 0x1412802f7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t509;

    // 0x141280301: mov edi, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x141280304: mov edx, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x141280307: and edi, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x14128030d: cmp esi, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x141280314: or edi, r9d
    *(bytes<0>*)<sym> = t514;

    // 0x14128031a: cmp ebx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x141280320: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t516;

    // 0x141280324: or eax, r11d
    *(bytes<0>*)<sym> = t517;

    // 0x141280327: neg eax
    *(bytes<0>*)<sym> = t518;

    // 0x14128032b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t519;

    // 0x141280333: add edi, r15d
    *(bytes<0>*)<sym> = t520;

    // 0x141280336: mov esi, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x141280338: and esi, r11d
    *(bytes<0>*)<sym> = t522;

    // 0x14128033b: or esi, r14d
    *(bytes<0>*)<sym> = t523;

    // 0x141280343: add eax, edi
    *(bytes<0>*)<sym> = t524;

    // 0x141280348: sub eax, r12d
    *(bytes<0>*)<sym> = t525;

    // 0x14128034b: sub eax, esi
    *(bytes<0>*)<sym> = t526;

    // 0x14128036f: xor eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t527;

    // 0x141280383: and r15d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x141280386: and r11d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x141280389: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t530;

    // 0x14128039a: cmp r15d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1412803a4: cmp r11d, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x1412803b0: or esi, r12d
    *(bytes<0>*)<sym> = t533;

    // 0x1412803b3: neg esi
    *(bytes<0>*)<sym> = t534;

    // 0x1412803b5: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t535;

    // 0x1412803c5: movzx eax, cl
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x14128041f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6964;

    // 0x1412804c2: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412804c8: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfe44c;

    // 0x14128051a: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128052d: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141280537: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x5af97;

    // 0x141280581: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xffe3a7af;

    // 0x141280596: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412805a3: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412805ae: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t538;
    *(uint8_t*)0x7fff001fee46 = t539;
    *(uint8_t*)0x7fff001fee45 = t540;
    *(uint8_t*)0x7fff001fee44 = t541;
    *(uint8_t*)0x7fff001fee43 = t542;
    *(uint8_t*)0x7fff001fee42 = t543;
    *(uint8_t*)0x7fff001fee41 = t544;
    *(uint64_t*)0x7fff001fee40 = v7558;

    // 0x1412805b1: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t545;
    *(uint8_t*)0x7fff001fee4e = t546;
    *(uint8_t*)0x7fff001fee4d = t547;
    *(uint8_t*)0x7fff001fee4c = t548;
    *(uint8_t*)0x7fff001fee4b = t549;
    *(uint8_t*)0x7fff001fee4a = t550;
    *(uint8_t*)0x7fff001fee49 = t551;
    *(uint64_t*)0x7fff001fee48 = v6986;

    // 0x141280622: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t552;
    *(uint8_t*)0x7fff001fee76 = t553;
    *(uint8_t*)0x7fff001fee75 = t554;
    *(uint8_t*)0x7fff001fee74 = t555;
    *(uint8_t*)0x7fff001fee73 = t556;
    *(uint8_t*)0x7fff001fee72 = t557;
    *(uint8_t*)0x7fff001fee71 = t558;
    *(uint64_t*)0x7fff001fee70 = v7707;

    // 0x14128066d: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7799;

    // 0x141280689: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t559;
    *(uint8_t*)0x7fff001fee96 = t560;
    *(uint8_t*)0x7fff001fee95 = t561;
    *(uint8_t*)0x7fff001fee94 = t562;
    *(uint8_t*)0x7fff001fee93 = t563;
    *(uint8_t*)0x7fff001fee92 = t564;
    *(uint8_t*)0x7fff001fee91 = t565;
    *(uint64_t*)0x7fff001fee90 = v7834;

    // 0x1412806a5: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t566;
    *(uint8_t*)0x7fff001feece = t567;
    *(uint8_t*)0x7fff001feecd = t568;
    *(uint8_t*)0x7fff001feecc = t569;
    *(uint8_t*)0x7fff001feecb = t570;
    *(uint8_t*)0x7fff001feeca = t571;
    *(uint8_t*)0x7fff001feec9 = t572;
    *(uint64_t*)0x7fff001feec8 = v7869;

    // 0x1412806e2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7925;

    // 0x1412807de: mov qword ptr [r14 + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8165;

    // 0x1412807f5: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t573;
    *(uint8_t*)0x7fff001fef36 = t574;
    *(uint8_t*)0x7fff001fef35 = t575;
    *(uint8_t*)0x7fff001fef34 = t576;
    *(uint8_t*)0x7fff001fef33 = t577;
    *(uint8_t*)0x7fff001fef32 = t578;
    *(uint8_t*)0x7fff001fef31 = t579;
    *(uint64_t*)0x7fff001fef30 = v8214;

    // 0x141280814: mov qword ptr [r14 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t580;
    *(uint8_t*)0x7fff001fef96 = t581;
    *(uint8_t*)0x7fff001fef95 = t582;
    *(uint8_t*)0x7fff001fef94 = t583;
    *(uint8_t*)0x7fff001fef93 = t584;
    *(uint8_t*)0x7fff001fef92 = t585;
    *(uint8_t*)0x7fff001fef91 = t586;
    *(uint64_t*)0x7fff001fef90 = v8249;

    // 0x141280833: mov qword ptr [r14 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t587;
    *(uint8_t*)0x7fff001fef9e = t588;
    *(uint8_t*)0x7fff001fef9d = t589;
    *(uint8_t*)0x7fff001fef9c = t590;
    *(uint8_t*)0x7fff001fef9b = t591;
    *(uint8_t*)0x7fff001fef9a = t592;
    *(uint8_t*)0x7fff001fef99 = t593;
    *(uint64_t*)0x7fff001fef98 = v8286;

    // 0x141280863: mov qword ptr [r14 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t594;
    *(uint8_t*)0x7fff001fefb6 = t595;
    *(uint8_t*)0x7fff001fefb5 = t596;
    *(uint8_t*)0x7fff001fefb4 = t597;
    *(uint8_t*)0x7fff001fefb3 = t598;
    *(uint8_t*)0x7fff001fefb2 = t599;
    *(uint8_t*)0x7fff001fefb1 = t600;
    *(uint64_t*)0x7fff001fefb0 = v8345;

    // 0x1412808a7: mov qword ptr [r14 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t601;
    *(uint8_t*)0x7fff001fefde = t602;
    *(uint8_t*)0x7fff001fefdd = t603;
    *(uint8_t*)0x7fff001fefdc = t604;
    *(uint8_t*)0x7fff001fefdb = t605;
    *(uint8_t*)0x7fff001fefda = t606;
    *(uint8_t*)0x7fff001fefd9 = t607;
    *(uint64_t*)0x7fff001fefd8 = v8410;

    // 0x1412808f7: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t608;
    *(uint8_t*)0x7fff001fefe6 = t609;
    *(uint8_t*)0x7fff001fefe5 = t610;
    *(uint8_t*)0x7fff001fefe4 = t611;
    *(uint8_t*)0x7fff001fefe3 = t612;
    *(uint8_t*)0x7fff001fefe2 = t613;
    *(uint8_t*)0x7fff001fefe1 = t614;
    *(uint64_t*)0x7fff001fefe0 = v8492;

    // 0x14128092b: mov qword ptr [r14 + 0x1a8], r9
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x41;
    *(uint8_t*)0x7fff001fefe9 = 0x67;
    *(uint64_t*)0x7fff001fefe8 = v8545;

    // 0x1403cb0e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x1403cb0ee;

    // 0x1403cb0f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x1403cb0fa;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t615;
    *(uint8_t*)0x515a08d09627a36c = t615;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t616;
    *(uint8_t*)0x515a08d09627a36c = t616;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t617;
    *(uint8_t*)0x515a08d09627a36c = t617;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t618;
    *(uint8_t*)0x515a08d09627a36c = t618;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t619;
    *(uint8_t*)0x515a08d09627a36c = t619;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t620;
    *(uint8_t*)0x515a08d09627a36c = t620;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t621;
    *(uint8_t*)0x515a08d09627a36c = t621;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t622;
    *(uint8_t*)0x515a08d09627a36c = t622;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t623;
    *(uint8_t*)0x515a08d09627a36c = t623;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t624;
    *(uint8_t*)0x515a08d09627a36c = t624;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t625;
    *(uint8_t*)0x515a08d09627a36c = t625;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t626;
    *(uint8_t*)0x515a08d09627a36c = t626;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t627;
    *(uint8_t*)0x515a08d09627a36c = t627;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t628;
    *(uint8_t*)0x515a08d09627a36c = t628;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t629;
    *(uint8_t*)0x515a08d09627a36c = t629;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t630;
    *(uint8_t*)0x515a08d09627a36c = t630;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t631;
    *(uint8_t*)0x515a08d09627a36c = t631;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t632;
    *(uint8_t*)0x515a08d09627a36c = t632;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t633;
    *(uint8_t*)0x515a08d09627a36c = t633;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t634;
    *(uint8_t*)0x515a08d09627a36c = t634;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t635;
    *(uint8_t*)0x515a08d09627a36c = t635;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t636;
    *(uint8_t*)0x515a08d09627a36c = t636;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t637;
    *(uint8_t*)0x515a08d09627a36c = t637;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t638;
    *(uint8_t*)0x515a08d09627a36c = t638;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t639;
    *(uint8_t*)0x515a08d09627a36c = t639;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t640;
    *(uint8_t*)0x515a08d09627a36c = t640;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t641;
    *(uint8_t*)0x515a08d09627a36c = t641;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t642;
    *(uint8_t*)0x515a08d09627a36c = t642;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t643;
    *(uint8_t*)0x515a08d09627a36c = t643;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t644;
    *(uint8_t*)0x515a08d09627a36c = t644;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t645;
    *(uint8_t*)0x515a08d09627a36c = t645;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t646;
    *(uint8_t*)0x515a08d09627a36c = t646;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t647;
    *(uint8_t*)0x515a08d09627a36c = t647;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t648;
    *(uint8_t*)0x515a08d09627a36c = t648;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t649;
    *(uint8_t*)0x515a08d09627a36c = t649;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t650;
    *(uint8_t*)0x515a08d09627a36c = t650;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t651;
    *(uint8_t*)0x515a08d09627a36c = t651;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t652;
    *(uint8_t*)0x515a08d09627a36c = t652;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t653;
    *(uint8_t*)0x515a08d09627a36c = t653;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t654;
    *(uint8_t*)0x515a08d09627a36c = t654;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t655;
    *(uint8_t*)0x515a08d09627a36c = t655;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t656;
    *(uint8_t*)0x515a08d09627a36c = t656;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t657;
    *(uint8_t*)0x515a08d09627a36c = t657;
```
