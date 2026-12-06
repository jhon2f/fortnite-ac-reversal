# Devirtualized pseudocode — chain driver_1404147dc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404147dc` |
| seed | `0x9607c9387c7b2af8` |
| insns_emulated | `3711` |
| expected_insns | `1052` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf23748395b4bc476` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1025 |
| raw mem_writes | 6309 |
| stmts after lifting | 2284 |
| constant-only writes before fold | 1259 |
| constant-only writes after fold  | 1259 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 658 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xf23748395b4bb068
   rcx = 0x1a2a206c7db4c43f
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf23748395b4bc478
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3612)
    t2 = (v3613 * v3604)
    t3 = zext<?>(v3655)
    t4 = zext<?>(v3658)
    t5 = zext<?>(v3666)
    t6 = zext<?>(v3669)
    t7 = (v3697 >> 0x1c)
    t8 = zext<?>(v3706)
    t9 = zext<?>(v3709)
   t10 = zext<?>(v3742)
   t11 = zext<?>(v3751)
   t12 = (v3743 << 0x1c)
   t13 = (v3670 | v3759)
   t14 = (v3615 >> 0x38)
   t15 = concat(extract<63:8>(v3710), 0x0)
   t16 = concat(extract<63:8>(v3759), 0x1)
   t17 = concat(0x0, extract<7:0>(v3787))
   t18 = (v3836 & v3766)
   t19 = zext<?>(v3846)
   t20 = (v3847 << 0x38)
   t21 = (v3838 | v3849)
   t22 = (v2989 - v3856)
   t23 = (v3889 + v3856)
   t24 = (v3897 + v3905)
   t25 = (v4079 ^ v4075)
   t26 = (v4081 * v4075)
   t27 = (v4092 >> 0x3c)
   t28 = (v4101 >> 0x20)
   t29 = (v4103 >> (zext<64>(extract<7:0>(v4094)) & 0x3f))
   t30 = (v4110 ^ v4088)
   t31 = (v4126 ^ v4124)
   t32 = (v4128 * v4124)
   t33 = (v4139 >> 0x3c)
   t34 = (v4148 >> 0x20)
   t35 = (v4150 >> (zext<64>(extract<7:0>(v4141)) & 0x3f))
   t36 = (v4117 * v4075)
   t37 = (v4157 ^ v4135)
   t38 = (v4168 * v4124)
   t39 = (v4175 ^ v4164)
   t40 = (v4188 ^ v4186)
   t41 = (v4190 * v4186)
   t42 = (v4201 >> 0x3c)
   t43 = (v4210 >> 0x20)
   t44 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t45 = (v4226 + v4179)
   t46 = (v4219 ^ v4197)
   t47 = (v4236 * v4186)
   t48 = (v4243 ^ v4164)
   t49 = (v4254 ^ v4247)
   t50 = (v4265 ^ v4263)
   t51 = (v4267 * v4263)
   t52 = (v4278 >> 0x3c)
   t53 = (v4287 >> 0x20)
   t54 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t55 = (v4296 ^ v4274)
   t56 = (v4303 * v4263)
   t57 = (v4310 ^ v4164)
   t58 = (v4321 ^ v4314)
   t59 = (v4323 | v4256)
   t60 = concat(0x0, ((v4342 == 1) ? 0x1 : 0x0))
   t61 = (v4348 ^ v4346)
   t62 = (v4350 * v4346)
   t63 = (v4361 >> 0x3c)
   t64 = (v4370 >> 0x20)
   t65 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
   t66 = (v4379 ^ v4357)
   t67 = (v4399 * v4346)
   t68 = (v4406 ^ v4164)
   t69 = concat(0x0, ((v4432 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4480)
   t71 = (v4228 * v4481)
   t72 = (v4789 - v4750)
   t73 = (v4799 + v4750)
   t74 = (v4918 - v4910)
   t75 = (v4928 + v4920)
   t76 = (v4946 ^ v4942)
   t77 = (v4948 * v4942)
   t78 = (v4959 >> 0x3c)
   t79 = (v4968 >> 0x20)
   t80 = (v4970 >> (zext<64>(extract<7:0>(v4961)) & 0x3f))
   t81 = (v4977 ^ v4955)
   t82 = (v4992 * v4942)
   t83 = (v5005 ^ v5003)
   t84 = (v5009 * v5003)
   t85 = (v5020 >> 0x3c)
   t86 = (v5029 >> 0x20)
   t87 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
   t88 = (v5038 ^ v5016)
   t89 = (v5045 * v5003)
   t90 = (v4999 ^ v5052)
   t91 = (v5063 ^ v5056)
   t92 = (v4944 ^ v5072)
   t93 = (v5074 * v5072)
   t94 = (v5085 >> 0x3c)
   t95 = (v5094 >> 0x20)
   t96 = (v5096 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
   t97 = (v5103 ^ v5081)
   t98 = (v5110 * v5072)
   t99 = (v5117 ^ v5052)
  t100 = (v5130 ^ v5128)
  t101 = (v5134 * v5128)
  t102 = (v5145 >> 0x3c)
  t103 = (v5154 >> 0x20)
  t104 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
  t105 = (v5170 ^ v5121)
  t106 = (v5172 | v5065)
  t107 = (v5163 ^ v5141)
  t108 = (v5186 * v5128)
  t109 = (v5193 ^ v5052)
  t110 = (v5204 ^ v5197)
  t111 = (v5224 - v4984)
  t112 = (v5206 | v5179)
  t113 = concat(0x0, ((v5263 == 1) ? 0x1 : 0x0))
  t114 = (v5271 ^ v5269)
  t115 = (v5273 * v5269)
  t116 = (v5284 >> 0x3c)
  t117 = (v5293 >> 0x20)
  t118 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
  t119 = (v5302 ^ v5280)
  t120 = (v5329 * v5269)
  t121 = (v5336 ^ v5052)
  t122 = (v5358 - v4984)
  t123 = (v5418 + v5368)
  t124 = (v5785 - v4984)
  t125 = (v5811 - v5777)
  t126 = (v5833 + v5825)
  t127 = (v5777 + v3421)
  t128 = zext<?>(v5884)
  t129 = zext<?>(v5887)
  t130 = zext<?>(v5895)
  t131 = zext<?>(v5906)
  t132 = zext<?>(v5911)
  t133 = zext<?>(v5919)
  t134 = zext<?>(v5928)
  t135 = zext<?>(v5931)
  t136 = zext<?>(v5940)
  t137 = (v5948 >> 0x15)
  t138 = (v5957 >> 0x14)
  t139 = zext<?>(v5966)
  t140 = concat(0x0, ((v5983 == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6008)
  t143 = zext<?>(v6017)
  t144 = zext<?>(v6029)
  t145 = zext<?>(v6034)
  t146 = zext<?>(v6043)
  t147 = (v6044 << 0x15)
  t148 = (v5941 | v6054)
  t149 = zext<?>(v6068)
  t150 = zext<?>(v6076)
  t151 = (v6084 >> 0x2a)
  t152 = (v5882 >> 0x29)
  t153 = zext<?>(v6100)
  t154 = concat(0x0, ((v6120 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6124)
  t156 = zext<?>(v6127)
  t157 = concat(0x0, ((v6144 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6152)
  t159 = zext<?>(v6160)
  t160 = zext<?>(v6170)
  t161 = zext<?>(v6179)
  t162 = concat(0x0, ((v6200 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6204)
  t164 = zext<?>(v6207)
  t165 = concat(0x0, (((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6232)
  t167 = (v6241 & v6061)
  t168 = zext<?>(v6250)
  t169 = zext<?>(v6260)
  t170 = zext<?>(v6265)
  t171 = zext<?>(v6273)
  t172 = zext<?>(v6282)
  t173 = zext<?>(v6291)
  t174 = (v6283 << 0x2a)
  t175 = (v6243 | v6299)
  t176 = (v6315 >> 0x3e)
  t177 = (v6313 >> 0x3f)
  t178 = zext<?>(v6331)
  t179 = concat(0x0, (((v6120 == 1) ? 0x1 : 0x0) & v6024))
  t180 = concat(0x0, (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))
  t181 = concat(extract<63:8>(v6332), (extract<7:0>(v6331) ^ 0x2d))
  t182 = concat(extract<63:8>(v6317), ((v6367 == 1) ? 0x1 : 0x0))
  t183 = concat(extract<63:8>(v6317), (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024))))
  t184 = concat(extract<63:8>(v6233), ((v6380 == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v6233), (((v6380 == 1) ? 0x1 : 0x0) | (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))))
  t186 = concat(extract<63:8>(v6233), ((((v6380 == 1) ? 0x1 : 0x0) | (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))) ^ (extract<7:0>(v6331) ^ 0x2d)))
  t187 = concat(0x0, (((v6200 == 1) ? 0x1 : 0x0) & v6167))
  t188 = concat(0x0, ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167)))
  t189 = zext<?>(v6416)
  t190 = zext<?>(v6424)
  t191 = concat(extract<63:8>(v6332), ((v6438 == 1) ? 0x1 : 0x0))
  t192 = concat(extract<63:8>(v6332), (((v6438 == 1) ? 0x1 : 0x0) & ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167))))
  t193 = concat(extract<63:8>(v6317), (((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v6317), ((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | (((v6438 == 1) ? 0x1 : 0x0) & ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167)))))
  t195 = concat(extract<63:8>(v6317), (((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | (((v6438 == 1) ? 0x1 : 0x0) & ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167)))) ^ ((((v6380 == 1) ? 0x1 : 0x0) | (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))) ^ (extract<7:0>(v6331) ^ 0x2d))))
  t196 = zext<?>(v6474)
  t197 = (v6475 << 0x3f)
  t198 = ((extract<0:0>((v6306 >> 0x3f)) == 0) ? v6306 : (v6306 & (v6306 - 0x8000000000000000)))
  t199 = (v6485 | v6477)
  t200 = (v6524 - v6487)
  t201 = (v6555 - v6487)
  t202 = (v6551 + v6487)
  t203 = (v6557 - v6551)
  t204 = (v7106 * v7108)
  t205 = (v7108 - v7065)
  t206 = (v7110 - v7065)
  t207 = (v7164 - v7171)
  t208 = (v7181 + v7173)
  t209 = (v7313 - v7171)
  t210 = (v7339 + v7331)
  t211 = (0x85f + (v7401 + v7403))
  t212 = (v7569 - v7374)
  t213 = (v7571 - v6496)
  t214 = (v7589 + v7587)
  t215 = zext<?>(v7649)
  t216 = zext<?>(v7658)
  t217 = (v7669 * v7659)
  t218 = (v7671 - v7647)
  t219 = (v7647 * v7667)
  t220 = -(v7726)
  t221 = (v7744 - v7726)
  t222 = (v7726 + v7740)
  t223 = (v7746 - v7740)
  t224 = (v7920 + v5340)
  t225 = (v7975 * v7977)
  t226 = (v7983 * v7977)
  t227 = (v7989 + v7985)
  t228 = (v7985 - v7999)
  t229 = (v7401 + v8003)
  t230 = (v8031 + v8023)
  t231 = (v8053 + v8045)
  t232 = (v7979 + v7936)
  t233 = (v8067 + v7999)
  t234 = (v8107 + v8099)
  t235 = (v8109 + v7405)
  t236 = (v8291 * v8289)
  t237 = (v8297 >> 0x20)
  t238 = (v8306 >> 0x3c)
  t239 = (v8299 >> (zext<64>(extract<7:0>(v8308)) & 0x3f))
  t240 = (v8315 ^ v8293)
  t241 = (v8322 * v8289)
  t242 = (v8329 ^ v8207)
  t243 = (v8353 * v8333)
  t244 = (v8359 ^ v8207)
  t245 = (v8361 ^ v8355)
  t246 = (v8333 * v8287)
  t247 = (v8379 - v8375)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2050)
  t256 = extract<55:48>(v2050)
  t257 = extract<47:40>(v2050)
  t258 = extract<39:32>(v2050)
  t259 = extract<31:24>(v2050)
  t260 = extract<23:16>(v2050)
  t261 = extract<15:8>(v2050)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2403)
  t312 = extract<55:48>(v2403)
  t313 = extract<47:40>(v2403)
  t314 = extract<39:32>(v2403)
  t315 = extract<31:24>(v2403)
  t316 = extract<23:16>(v2403)
  t317 = extract<15:8>(v2403)
  t318 = extract<63:56>(v2059)
  t319 = extract<55:48>(v2059)
  t320 = extract<47:40>(v2059)
  t321 = extract<39:32>(v2059)
  t322 = extract<31:24>(v2059)
  t323 = extract<23:16>(v2059)
  t324 = extract<15:8>(v2059)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v3434)
  t333 = extract<55:48>(v3434)
  t334 = extract<47:40>(v3434)
  t335 = extract<39:32>(v3434)
  t336 = extract<31:24>(v3434)
  t337 = extract<23:16>(v3434)
  t338 = extract<15:8>(v3434)
  t339 = extract<63:56>(v3447)
  t340 = extract<55:48>(v3447)
  t341 = extract<47:40>(v3447)
  t342 = extract<39:32>(v3447)
  t343 = extract<31:24>(v3447)
  t344 = extract<23:16>(v3447)
  t345 = extract<15:8>(v3447)
  t346 = extract<63:56>(v3473)
  t347 = extract<55:48>(v3473)
  t348 = extract<47:40>(v3473)
  t349 = extract<39:32>(v3473)
  t350 = extract<31:24>(v3473)
  t351 = extract<23:16>(v3473)
  t352 = extract<15:8>(v3473)
  t353 = extract<63:56>(v3486)
  t354 = extract<55:48>(v3486)
  t355 = extract<47:40>(v3486)
  t356 = extract<39:32>(v3486)
  t357 = extract<31:24>(v3486)
  t358 = extract<23:16>(v3486)
  t359 = extract<15:8>(v3486)
  t360 = extract<63:56>(v3512)
  t361 = extract<55:48>(v3512)
  t362 = extract<47:40>(v3512)
  t363 = extract<39:32>(v3512)
  t364 = extract<31:24>(v3512)
  t365 = extract<23:16>(v3512)
  t366 = extract<15:8>(v3512)
  t367 = extract<63:56>(v3525)
  t368 = extract<55:48>(v3525)
  t369 = extract<47:40>(v3525)
  t370 = extract<39:32>(v3525)
  t371 = extract<31:24>(v3525)
  t372 = extract<23:16>(v3525)
  t373 = extract<15:8>(v3525)
  t374 = extract<63:56>(v3538)
  t375 = extract<55:48>(v3538)
  t376 = extract<47:40>(v3538)
  t377 = extract<39:32>(v3538)
  t378 = extract<31:24>(v3538)
  t379 = extract<23:16>(v3538)
  t380 = extract<15:8>(v3538)
  t381 = extract<31:0>(v3525)
  t382 = extract<31:0>(v3615)
  t383 = (v3655 & 0xfffffff)
  t384 = (v3666 & 0xfffffff)
  t385 = extract<31:0>(v3699)
  t386 = (v3706 & 0xfffffff)
  t387 = (0xfffffff & v3742)
  t388 = extract<7:0>(v3787)
  t389 = zext<?>(v3845)
  t390 = (v4410 - v4417)
  t391 = (extract<31:0>(v4436) & extract<31:0>(v4344))
  t392 = extract<63:56>(v4481)
  t393 = extract<55:48>(v4481)
  t394 = extract<47:40>(v4481)
  t395 = extract<39:32>(v4481)
  t396 = extract<31:24>(v4480)
  t397 = extract<23:16>(v4480)
  t398 = extract<15:8>(v4480)
  t399 = extract<63:56>(v5340)
  t400 = extract<55:48>(v5340)
  t401 = extract<47:40>(v5340)
  t402 = extract<39:32>(v5340)
  t403 = extract<31:24>(v5340)
  t404 = extract<23:16>(v5340)
  t405 = extract<15:8>(v5340)
  t406 = extract<63:56>(v5863)
  t407 = extract<55:48>(v5863)
  t408 = extract<47:40>(v5863)
  t409 = extract<39:32>(v5863)
  t410 = extract<31:24>(v5863)
  t411 = extract<23:16>(v5863)
  t412 = extract<15:8>(v5863)
  t413 = extract<31:0>(v5882)
  t414 = (v5884 & 0x6606)
  t415 = (v5887 + v5887)
  t416 = extract<31:0>((v4077 + v5904))
  t417 = (v5906 & 0x1fffff)
  t418 = -(v5895)
  t419 = extract<31:0>((v5882 + v5920))
  t420 = (v5928 + 0x106606)
  t421 = (v5931 & 0x1fffff)
  t422 = (extract<31:0>(v5959) & 0x18c06d)
  t423 = (v5911 - 0x106606)
  t424 = (v5940 - v5911)
  t425 = (extract<31:0>(v5950) + extract<31:0>(v5989))
  t426 = extract<31:0>(v5989)
  t427 = extract<31:0>((v6009 + v6027))
  t428 = (v6029 - v5966)
  t429 = (v6034 - extract<31:0>(v6006))
  t430 = (v6029 & 0x1fffff)
  t431 = (v6043 & 0x1fffff)
  t432 = (extract<31:0>(v6093) & 0x15141a)
  t433 = (v6008 & 0x1fffff)
  t434 = extract<31:0>(v6122)
  t435 = (v6124 & v6017)
  t436 = (v6068 - 0xc6036)
  t437 = (v6127 | extract<31:0>(v6150))
  t438 = extract<31:0>(v6006)
  t439 = (v5966 + extract<31:0>(v6006))
  t440 = -(v6170)
  t441 = (v6179 & 0x1fffff)
  t442 = extract<31:0>(v6202)
  t443 = (v6204 & v6160)
  t444 = (v6076 - v6068)
  t445 = (v6152 + extract<31:0>(v6086))
  t446 = (v6207 | extract<31:0>(v6230))
  t447 = extract<31:0>((v6233 + v6258))
  t448 = (v6260 & 0x1fffff)
  t449 = (v6260 - v6100)
  t450 = (v6273 - v6250)
  t451 = (0x1fffff & v6282)
  t452 = (extract<31:0>(v6324) ^ extract<31:0>(v6317))
  t453 = (v6232 & 0x1fffff)
  t454 = (v6265 - 0x1a8a0d)
  t455 = (v6250 | v6100)
  t456 = -(v6416)
  t457 = (v6424 & 0x1fffff)
  t458 = (v6291 - v6265)
  t459 = (((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | (((v6438 == 1) ? 0x1 : 0x0) & ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167)))) ^ ((((v6380 == 1) ? 0x1 : 0x0) | (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))) ^ (extract<7:0>(v6331) ^ 0x2d)))
  t460 = zext<?>(v6473)
  t461 = extract<63:56>(v6650)
  t462 = extract<55:48>(v6650)
  t463 = extract<47:40>(v6650)
  t464 = extract<39:32>(v6650)
  t465 = extract<31:24>(v6650)
  t466 = extract<23:16>(v6650)
  t467 = extract<15:8>(v6650)
  t468 = extract<63:56>(v7405)
  t469 = extract<55:48>(v7405)
  t470 = extract<47:40>(v7405)
  t471 = extract<39:32>(v7405)
  t472 = extract<31:24>(v7405)
  t473 = extract<23:16>(v7405)
  t474 = extract<15:8>(v7405)
  t475 = extract<63:56>(v7431)
  t476 = extract<55:48>(v7431)
  t477 = extract<47:40>(v7431)
  t478 = extract<39:32>(v7431)
  t479 = extract<31:24>(v7431)
  t480 = extract<23:16>(v7431)
  t481 = extract<15:8>(v7431)
  t482 = extract<63:56>(v7355)
  t483 = extract<55:48>(v7355)
  t484 = extract<47:40>(v7355)
  t485 = extract<39:32>(v7355)
  t486 = extract<31:24>(v7355)
  t487 = extract<23:16>(v7355)
  t488 = extract<15:8>(v7355)
  t489 = (0x465bb010 + extract<31:0>(v7647))
  t490 = (v7649 + 0x697c8dd)
  t491 = extract<63:56>(v7707)
  t492 = extract<55:48>(v7707)
  t493 = extract<47:40>(v7707)
  t494 = extract<39:32>(v7707)
  t495 = extract<31:24>(v7707)
  t496 = extract<23:16>(v7707)
  t497 = extract<15:8>(v7707)
  t498 = extract<63:56>(v7774)
  t499 = extract<55:48>(v7774)
  t500 = extract<47:40>(v7774)
  t501 = extract<39:32>(v7774)
  t502 = extract<31:24>(v7774)
  t503 = extract<23:16>(v7774)
  t504 = extract<15:8>(v7774)
  t505 = extract<63:56>(v8163)
  t506 = extract<55:48>(v8163)
  t507 = extract<47:40>(v8163)
  t508 = extract<39:32>(v8163)
  t509 = extract<31:24>(v8163)
  t510 = extract<23:16>(v8163)
  t511 = extract<15:8>(v8163)
  t512 = extract<63:56>(v8171)
  t513 = extract<55:48>(v8171)
  t514 = extract<47:40>(v8171)
  t515 = extract<39:32>(v8171)
  t516 = extract<31:24>(v8171)
  t517 = extract<23:16>(v8171)
  t518 = extract<15:8>(v8171)
  t519 = extract<63:56>(v8203)
  t520 = extract<55:48>(v8203)
  t521 = extract<47:40>(v8203)
  t522 = extract<39:32>(v8203)
  t523 = extract<31:24>(v8203)
  t524 = extract<23:16>(v8203)
  t525 = extract<15:8>(v8203)
  t526 = extract<63:56>(v8201)
  t527 = extract<55:48>(v8201)
  t528 = extract<47:40>(v8201)
  t529 = extract<39:32>(v8201)
  t530 = extract<31:24>(v8201)
  t531 = extract<23:16>(v8201)
  t532 = extract<15:8>(v8201)
  t533 = extract<7:0>(v8381)
  t534 = (0x2 * extract<7:0>(v8381))
  t535 = (0x3 * extract<7:0>(v8381))
  t536 = (0x4 * extract<7:0>(v8381))
  t537 = (0x5 * extract<7:0>(v8381))
  t538 = (0x6 * extract<7:0>(v8381))
  t539 = (0x7 * extract<7:0>(v8381))
  t540 = (0x8 * extract<7:0>(v8381))
  t541 = (0x9 * extract<7:0>(v8381))
  t542 = (0xa * extract<7:0>(v8381))
  t543 = (0xb * extract<7:0>(v8381))
  t544 = (0xc * extract<7:0>(v8381))
  t545 = (0xd * extract<7:0>(v8381))
  t546 = (0xe * extract<7:0>(v8381))
  t547 = (0xf * extract<7:0>(v8381))
  t548 = (0x10 * extract<7:0>(v8381))
  t549 = (0x11 * extract<7:0>(v8381))
  t550 = (0x12 * extract<7:0>(v8381))
  t551 = (0x13 * extract<7:0>(v8381))
  t552 = (0x14 * extract<7:0>(v8381))
  t553 = (0x15 * extract<7:0>(v8381))
  t554 = (0x16 * extract<7:0>(v8381))
  t555 = (0x17 * extract<7:0>(v8381))
  t556 = (0x18 * extract<7:0>(v8381))
  t557 = (0x19 * extract<7:0>(v8381))
  t558 = (0x1a * extract<7:0>(v8381))
  t559 = (0x1b * extract<7:0>(v8381))
  t560 = (0x1c * extract<7:0>(v8381))
  t561 = (0x1d * extract<7:0>(v8381))
  t562 = (0x1e * extract<7:0>(v8381))
  t563 = (0x1f * extract<7:0>(v8381))
  t564 = (0x20 * extract<7:0>(v8381))
  t565 = (0x21 * extract<7:0>(v8381))
  t566 = (0x22 * extract<7:0>(v8381))
  t567 = (0x23 * extract<7:0>(v8381))
  t568 = (0x24 * extract<7:0>(v8381))
  t569 = (0x25 * extract<7:0>(v8381))
  t570 = (0x26 * extract<7:0>(v8381))
  t571 = (0x27 * extract<7:0>(v8381))
  t572 = (0x28 * extract<7:0>(v8381))
  t573 = (0x29 * extract<7:0>(v8381))
  t574 = (0x2a * extract<7:0>(v8381))
  t575 = (0x2b * extract<7:0>(v8381))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14122c0ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c50b4a: mov rbp, rsp
    rbp = v2770;

    // 0x141c50b54: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141c50b7b: mov rax, rcx
    rax = v2820;

    // 0x141c50b82: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141c50bc0: mov rdx, rdi
    rdx = v2835;

    // 0x141c50bca: mov rdi, r9
    rdi = v2907;

    // 0x141c50c0f: mov r11, rbx
    r11 = v2989;

    // 0x141c50c18: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141c50c2a: mov r15, rax
    r15 = v3009;

    // 0x141c50c2d: mov rdx, rax
    rdx = v3009;

    // 0x141c50c30: xor r15, r14
    r15 = v3011;

    // 0x141c50c37: mov rcx, r15
    rcx = v3024;

    // 0x141c50c3e: mov rax, r15
    rax = v3024;

    // 0x141c50c66: mov r14, rdx
    r14 = v3015;

    // 0x141c50c69: mov r13, rdx
    r13 = v3015;

    // 0x141c50c6c: xor r14, r11
    r14 = v3074;

    // 0x141c50c73: mov rcx, r14
    rcx = v3087;

    // 0x141c50c7a: mov r15, r14
    r15 = v3087;

    // 0x141c50c8e: mov rdx, rax
    rdx = v3070;

    // 0x141c50ca8: mov rax, r13
    rax = v3078;

    // 0x141c50caf: mov r15, r13
    r15 = v3078;

    // 0x141c50cb2: xor r15, r11
    r15 = v3145;

    // 0x141c50cb9: mov rcx, r15
    rcx = v3169;

    // 0x141c50cc0: mov r13, r12
    r13 = v2673;

    // 0x141c50cc3: mov r12, r15
    r12 = v3169;

    // 0x141c50ceb: or rcx, r14
    rcx = v3138;

    // 0x141c50cfc: xor rax, r14
    rax = v3254;

    // 0x141c50d03: mov rcx, rax
    rcx = v3263;

    // 0x141c50d0a: mov r12, rax
    r12 = v3263;

    // 0x141c50d36: mov rax, rcx
    rax = v3324;

    // 0x141c50d40: sub rdi, rsi
    rdi = v3344;

    // 0x141c50d50: imul r10, rax
    r10 = v3055;

    // 0x141c50d5b: add r8, rsi
    r8 = v3382;

    // 0x141c50d63: add r8, rcx
    r8 = v3390;

    // 0x141c50d6d: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141c50d78: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141c50d80: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x141c50d93: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x141c50d9e: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x141c50da9: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x141c50db7: mov rcx, qword ptr [r13 + 0x100]
    rcx = v2055;

    // 0x141c50dc5: mov r10, qword ptr [r13 + 0x158]
    r10 = v2059;

    // 0x141c50dd3: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x141c50df9: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x141c50e37: mov eax, r10d
    rax = t1;

    // 0x141c50e3a: imul rax, r11
    rax = t2;

    // 0x141c50e3e: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3585;

    // 0x141c50e61: mov r13d, eax
    r13 = t3;

    // 0x141c50e64: and r13d, r15d
    r13 = t4;

    // 0x141c50e67: lea r11d, [rdx + rax]
    r11 = t5;

    // 0x141c50e6b: and r11d, r15d
    r11 = t6;

    // 0x141c50e6e: mov r12, rdx
    r12 = v3553;

    // 0x141c50e7c: mov r10, rax
    r10 = v3615;

    // 0x141c50e7f: shr r10, 0x1c
    r10 = t7;

    // 0x141c50e83: mov ecx, r10d
    rcx = t8;

    // 0x141c50e86: and ecx, r15d
    rcx = t9;

    // 0x141c50e96: add r10d, r12d
    r10 = t10;

    // 0x141c50e99: and r15d, r10d
    r15 = t11;

    // 0x141c50e9c: shl r10, 0x1c
    r10 = t12;

    // 0x141c50ea0: or r11, r10
    r11 = t13;

    // 0x141c50ea7: shr rax, 0x38
    rax = t14;

    // 0x141c50eab: add al, dl
    rax = v3780;

    // 0x141c50eb0: seta cl
    rcx = t15;

    // 0x141c50eba: sete r10b
    r10 = t16;

    // 0x141c50ec4: add r14b, al
    r14 = t17;

    // 0x141c50ed1: and rax, r11
    rax = t18;

    // 0x141c50ed4: movzx ecx, r14b
    rcx = t19;

    // 0x141c50ed8: shl rcx, 0x38
    rcx = t20;

    // 0x141c50edc: or rax, rcx
    rax = t21;

    // 0x141c50edf: sub rbx, rax
    rbx = t22;

    // 0x141c50ee2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2835;

    // 0x141c50eec: sub rdi, r9
    rdi = v3881;

    // 0x141c50eef: add rdi, rax
    rdi = t23;

    // 0x141c50ef2: imul rbx, qword ptr [rbp - 0x38]
    rbx = v3863;

    // 0x141c50ef7: add rdi, rbx
    rdi = t24;

    // 0x141c50f00: add r8, r9
    r8 = v3925;

    // 0x141c50f03: mov r10, qword ptr [rbp - 0x28]
    r10 = v2967;

    // 0x141c50f0b: add r8, rdi
    r8 = v3933;

    // 0x141c50f18: mov r13, qword ptr [rbp - 0x30]
    r13 = v2792;

    // 0x141c50f3c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2854;

    // 0x141c50f40: imul rdx, r15
    rdx = v3985;

    // 0x141c50f44: mov rax, qword ptr [rbp - 0x50]
    rax = v3078;

    // 0x141c50f4b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3499;

    // 0x141c50f7c: add rdi, r9
    rdi = v4055;

    // 0x141c50f89: mov r12, qword ptr [rbp - 0x20]
    r12 = v3486;

    // 0x141c50f8d: mov rax, r12
    rax = v4077;

    // 0x141c50f90: xor rax, rdx
    rax = t25;

    // 0x141c50f93: imul rax, rdx
    rax = t26;

    // 0x141c50f97: mov rcx, rax
    rcx = v4088;

    // 0x141c50f9a: shr rcx, 0x3c
    rcx = t27;

    // 0x141c50f9e: mov r9, rax
    r9 = v4088;

    // 0x141c50fa1: shr r9, 0x20
    r9 = t28;

    // 0x141c50fa5: shr r9, cl
    r9 = t29;

    // 0x141c50fa8: xor r9, rax
    r9 = t30;

    // 0x141c50fb5: mov r11, r12
    r11 = v4077;

    // 0x141c50fb8: xor r11, rax
    r11 = t31;

    // 0x141c50fbb: imul r11, rax
    r11 = t32;

    // 0x141c50fbf: mov rcx, r11
    rcx = v4135;

    // 0x141c50fc2: shr rcx, 0x3c
    rcx = t33;

    // 0x141c50fc6: mov r10, r11
    r10 = v4135;

    // 0x141c50fc9: shr r10, 0x20
    r10 = t34;

    // 0x141c50fcd: shr r10, cl
    r10 = t35;

    // 0x141c50fd0: imul r9, rdx
    r9 = t36;

    // 0x141c50fd4: xor r10, r11
    r10 = t37;

    // 0x141c50fd7: imul r10, rax
    r10 = t38;

    // 0x141c50fdb: xor r10, r9
    r10 = t39;

    // 0x141c50fe8: mov r11, r12
    r11 = v4077;

    // 0x141c50feb: xor r11, rax
    r11 = t40;

    // 0x141c50fee: imul r11, rax
    r11 = t41;

    // 0x141c50ff2: mov rcx, r11
    rcx = v4197;

    // 0x141c50ff5: shr rcx, 0x3c
    rcx = t42;

    // 0x141c50ff9: mov rbx, r11
    rbx = v4197;

    // 0x141c50ffc: shr rbx, 0x20
    rbx = t43;

    // 0x141c51000: shr rbx, cl
    rbx = t44;

    // 0x141c5100d: add r14, r10
    r14 = t45;

    // 0x141c51010: xor rbx, r11
    rbx = t46;

    // 0x141c51013: imul rbx, rax
    rbx = t47;

    // 0x141c51017: xor rbx, r9
    rbx = t48;

    // 0x141c51024: xor rax, rbx
    rax = t49;

    // 0x141c51031: mov r11, r12
    r11 = v4077;

    // 0x141c51034: xor r11, r10
    r11 = t50;

    // 0x141c51037: imul r11, r10
    r11 = t51;

    // 0x141c5103b: mov rcx, r11
    rcx = v4274;

    // 0x141c5103e: shr rcx, 0x3c
    rcx = t52;

    // 0x141c51042: mov rbx, r11
    rbx = v4274;

    // 0x141c51045: shr rbx, 0x20
    rbx = t53;

    // 0x141c51049: shr rbx, cl
    rbx = t54;

    // 0x141c5104c: xor rbx, r11
    rbx = t55;

    // 0x141c5104f: imul rbx, r10
    rbx = t56;

    // 0x141c51053: xor rbx, r9
    rbx = t57;

    // 0x141c51060: xor rcx, rbx
    rcx = t58;

    // 0x141c51066: or rcx, rax
    rcx = t59;

    // 0x141c51069: sete r10b
    r10 = t60;

    // 0x141c51077: mov r11, r12
    r11 = v4077;

    // 0x141c5107a: xor r11, rax
    r11 = t61;

    // 0x141c5107d: imul r11, rax
    r11 = t62;

    // 0x141c51081: mov rcx, r11
    rcx = v4357;

    // 0x141c51084: shr rcx, 0x3c
    rcx = t63;

    // 0x141c51088: mov rbx, r11
    rbx = v4357;

    // 0x141c5108b: shr rbx, 0x20
    rbx = t64;

    // 0x141c5108f: shr rbx, cl
    rbx = t65;

    // 0x141c510a0: xor rbx, r11
    rbx = t66;

    // 0x141c510a3: imul rbx, rax
    rbx = t67;

    // 0x141c510a7: xor rbx, r9
    rbx = t68;

    // 0x141c510b9: sete cl
    rcx = t69;

    // 0x141c510bc: mov rsi, rcx
    rsi = v4434;

    // 0x141c510c9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3460;

    // 0x141c510cd: mov rdi, rdx
    rdi = v4440;

    // 0x141c510d7: mov rcx, rdi
    rcx = v4451;

    // 0x141c510de: mov r8, rdi
    r8 = v4451;

    // 0x141c510e8: and esi, r10d
    rsi = t70;

    // 0x141c51103: mov r9, rdx
    r9 = v4440;

    // 0x141c5110d: mov rcx, r9
    rcx = v4521;

    // 0x141c51114: mov rdi, r9
    rdi = v4521;

    // 0x141c51135: mov r11, rax
    r11 = v4570;

    // 0x141c51149: mov r9, rdx
    r9 = v4440;

    // 0x141c51153: mov rcx, r9
    rcx = v4601;

    // 0x141c5115a: mov r8, r9
    r8 = v4601;

    // 0x141c51178: mov r9, rdx
    r9 = v4440;

    // 0x141c51182: mov rcx, r9
    rcx = v4659;

    // 0x141c51189: mov r10, r9
    r10 = v4659;

    // 0x141c511a0: mov rbx, rcx
    rbx = v4690;

    // 0x141c511c1: mov r9, rax
    r9 = v4730;

    // 0x141c511cb: imul r14, rsi
    r14 = t71;

    // 0x141c511db: mov rsi, r15
    rsi = v3993;

    // 0x141c511ee: sub r8, r14
    r8 = t72;

    // 0x141c511f1: imul r8, rcx
    r8 = v4791;

    // 0x141c511f5: mov rax, rbx
    rax = v4697;

    // 0x141c51208: mov rsi, rax
    rsi = v4823;

    // 0x141c51220: mov rcx, rdx
    rcx = v4852;

    // 0x141c51227: mov r9, rdx
    r9 = v4852;

    // 0x141c51242: add r8, r14
    r8 = t73;

    // 0x141c51245: mov rax, r9
    rax = v4892;

    // 0x141c51248: sub rax, r8
    rax = t74;

    // 0x141c51255: add rdx, rax
    rdx = t75;

    // 0x141c51266: mov r9, qword ptr [rbp - 0x48]
    r9 = v3434;

    // 0x141c5126a: mov rsi, r9
    rsi = v4944;

    // 0x141c5126d: xor rsi, rax
    rsi = t76;

    // 0x141c51270: imul rsi, rax
    rsi = t77;

    // 0x141c51274: mov rcx, rsi
    rcx = v4955;

    // 0x141c51277: shr rcx, 0x3c
    rcx = t78;

    // 0x141c5127b: mov rdi, rsi
    rdi = v4955;

    // 0x141c5127e: shr rdi, 0x20
    rdi = t79;

    // 0x141c51282: shr rdi, cl
    rdi = t80;

    // 0x141c51285: add rdx, r8
    rdx = v4910;

    // 0x141c51288: xor rdi, rsi
    rdi = t81;

    // 0x141c5128b: imul rdi, rax
    rdi = t82;

    // 0x141c51299: mov r8, r9
    r8 = v4944;

    // 0x141c5129c: mov r10, r9
    r10 = v4944;

    // 0x141c5129f: xor r8, rsi
    r8 = t83;

    // 0x141c512a2: imul r8, rsi
    r8 = t84;

    // 0x141c512a6: mov rcx, r8
    rcx = v5016;

    // 0x141c512a9: shr rcx, 0x3c
    rcx = t85;

    // 0x141c512ad: mov rax, r8
    rax = v5016;

    // 0x141c512b0: shr rax, 0x20
    rax = t86;

    // 0x141c512b4: shr rax, cl
    rax = t87;

    // 0x141c512b7: xor rax, r8
    rax = t88;

    // 0x141c512ba: imul rax, rsi
    rax = t89;

    // 0x141c512be: xor rdi, rax
    rdi = t90;

    // 0x141c512cb: xor rsi, rdi
    rsi = t91;

    // 0x141c512d8: xor r9, r8
    r9 = t92;

    // 0x141c512db: imul r9, r8
    r9 = t93;

    // 0x141c512df: mov rcx, r9
    rcx = v5081;

    // 0x141c512e2: shr rcx, 0x3c
    rcx = t94;

    // 0x141c512e6: mov rdi, r9
    rdi = v5081;

    // 0x141c512e9: shr rdi, 0x20
    rdi = t95;

    // 0x141c512ed: shr rdi, cl
    rdi = t96;

    // 0x141c512f0: xor rdi, r9
    rdi = t97;

    // 0x141c512f3: imul rdi, r8
    rdi = t98;

    // 0x141c512f7: xor rdi, rax
    rdi = t99;

    // 0x141c51304: mov r9, r10
    r9 = v5007;

    // 0x141c51307: mov r14, r10
    r14 = v5007;

    // 0x141c5130a: xor r9, r8
    r9 = t100;

    // 0x141c5130d: imul r9, r8
    r9 = t101;

    // 0x141c51311: mov rcx, r9
    rcx = v5141;

    // 0x141c51314: shr rcx, 0x3c
    rcx = t102;

    // 0x141c51318: mov r10, r9
    r10 = v5141;

    // 0x141c5131b: shr r10, 0x20
    r10 = t103;

    // 0x141c5131f: shr r10, cl
    r10 = t104;

    // 0x141c5132c: xor rcx, rdi
    rcx = t105;

    // 0x141c5132f: or rcx, rsi
    rcx = t106;

    // 0x141c51332: xor r10, r9
    r10 = t107;

    // 0x141c51335: imul r10, r8
    r10 = t108;

    // 0x141c51339: xor r10, rax
    r10 = t109;

    // 0x141c51346: xor rsi, r10
    rsi = t110;

    // 0x141c5134c: mov r11, qword ptr [rbp - 0x18]
    r11 = v2820;

    // 0x141c5135d: sub r9, rdx
    r9 = t111;

    // 0x141c5136d: or rsi, rcx
    rsi = t112;

    // 0x141c51370: sete dil
    rdi = t113;

    // 0x141c51374: mov r8, rdi
    r8 = v5265;

    // 0x141c51381: mov rdi, r14
    rdi = v5132;

    // 0x141c51384: xor rdi, rsi
    rdi = t114;

    // 0x141c51387: imul rdi, rsi
    rdi = t115;

    // 0x141c5138b: mov rcx, rdi
    rcx = v5280;

    // 0x141c5138e: shr rcx, 0x3c
    rcx = t116;

    // 0x141c51392: mov r10, rdi
    r10 = v5280;

    // 0x141c51395: shr r10, 0x20
    r10 = t117;

    // 0x141c51399: shr r10, cl
    r10 = t118;

    // 0x141c5139f: mov r15, r8
    r15 = v5309;

    // 0x141c513a6: xor r10, rdi
    r10 = t119;

    // 0x141c513a9: imul r10, rsi
    r10 = t120;

    // 0x141c513ad: xor r10, rax
    r10 = t121;

    // 0x141c513b7: mov rdi, r10
    rdi = v5340;

    // 0x141c513ba: sub rdi, rdx
    rdi = t122;

    // 0x141c513bd: sub rdi, r9
    rdi = v5360;

    // 0x141c513ca: mov r11, qword ptr [rbp - 0x50]
    r11 = v3078;

    // 0x141c513ce: mov r10, r11
    r10 = v5378;

    // 0x141c513d1: xor r10, r8
    r10 = v5376;

    // 0x141c513d8: mov rcx, r10
    rcx = v5389;

    // 0x141c513df: mov rsi, r10
    rsi = v5389;

    // 0x141c513f3: add rax, rdi
    rax = t123;

    // 0x141c51407: mov r8, r11
    r8 = v5378;

    // 0x141c5140a: mov rbx, r11
    rbx = v5378;

    // 0x141c5140d: xor r8, rdi
    r8 = v5439;

    // 0x141c51414: mov rcx, r8
    rcx = v5452;

    // 0x141c5141b: mov r10, r8
    r10 = v5452;

    // 0x141c51446: xor r11, r10
    r11 = v5508;

    // 0x141c5144d: mov rcx, r11
    rcx = v5517;

    // 0x141c51454: mov r8, r11
    r8 = v5517;

    // 0x141c51472: mov r11, rbx
    r11 = v5443;

    // 0x141c51475: mov r14, rbx
    r14 = v5443;

    // 0x141c51478: xor r11, r10
    r11 = v5564;

    // 0x141c5147f: mov rcx, r11
    rcx = v5577;

    // 0x141c51486: mov rbx, r11
    rbx = v5577;

    // 0x141c514c6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2967;

    // 0x141c514cc: mov r11, rcx
    r11 = v5666;

    // 0x141c514dd: mov rdi, r14
    rdi = v5568;

    // 0x141c514e0: xor rdi, rsi
    rdi = v5686;

    // 0x141c514e7: mov rcx, rdi
    rcx = v5697;

    // 0x141c514ee: mov r10, rdi
    r10 = v5697;

    // 0x141c514f8: mov r8, qword ptr [rbp - 0x38]
    r8 = v3324;

    // 0x141c51516: add rsi, rdx
    rsi = v4984;

    // 0x141c51519: mov rcx, r10
    rcx = v5757;

    // 0x141c5151c: sub rcx, rdx
    rcx = t124;

    // 0x141c5151f: sub rcx, r9
    rcx = v5787;

    // 0x141c51522: sub rcx, rax
    rcx = v5795;

    // 0x141c5152f: sub rax, rsi
    rax = t125;

    // 0x141c51536: sub rcx, rax
    rcx = v5803;

    // 0x141c51543: add rdx, rcx
    rdx = t126;

    // 0x141c51546: add rsi, qword ptr [rbp - 0x90]
    rsi = t127;

    // 0x141c5154d: add rsi, rax
    rsi = v5843;

    // 0x141c51554: add rsi, rdx
    rsi = v5851;

    // 0x141c5155b: mov r15, r12
    r15 = v4077;

    // 0x141c5155e: mov eax, r15d
    rax = t128;

    // 0x141c51561: and eax, 0x6606
    rax = t129;

    // 0x141c51566: add eax, eax
    rax = t130;

    // 0x141c5156d: lea esi, [r12 + rdx]
    rsi = t131;

    // 0x141c51577: and esi, r12d
    rsi = t132;

    // 0x141c5157a: neg eax
    rax = t133;

    // 0x141c5157c: lea r11d, [r15 + rax]
    r11 = t134;

    // 0x141c51580: add r11d, 0x106606
    r11 = t135;

    // 0x141c51587: and r11d, r12d
    r11 = t136;

    // 0x141c5158a: mov rcx, r15
    rcx = v5882;

    // 0x141c5158d: shr rcx, 0x15
    rcx = t137;

    // 0x141c51591: mov rax, r15
    rax = v5882;

    // 0x141c51594: shr rax, 0x14
    rax = t138;

    // 0x141c51598: and eax, 0x18c06d
    rax = t139;

    // 0x141c515a1: setb bl
    rbx = t140;

    // 0x141c515aa: seta r8b
    r8 = t141;

    // 0x141c515ae: add ecx, ebx
    rcx = t142;

    // 0x141c515b0: mov r9d, ebx
    r9 = t143;

    // 0x141c515bb: lea edx, [rcx + rsi]
    rdx = t144;

    // 0x141c515be: mov r14d, edx
    r14 = t144;

    // 0x141c515c1: sub edx, eax
    rdx = t145;

    // 0x141c515c3: sub edx, r8d
    rdx = t146;

    // 0x141c515c6: mov ebx, edx
    rbx = t146;

    // 0x141c515c8: shl rdx, 0x15
    rdx = t147;

    // 0x141c515cc: or r11, rdx
    r11 = t148;

    // 0x141c515cf: and r14d, r12d
    r14 = t149;

    // 0x141c515d2: and ebx, r12d
    rbx = t150;

    // 0x141c515d5: mov r10, r15
    r10 = v5882;

    // 0x141c515d8: shr r10, 0x2a
    r10 = t151;

    // 0x141c515dc: shr r15, 0x29
    r15 = t152;

    // 0x141c515e0: and r15d, 0x15141a
    r15 = t153;

    // 0x141c515f0: sete r13b
    r13 = t154;

    // 0x141c515f4: mov edx, r13d
    rdx = t155;

    // 0x141c515f7: and edx, r9d
    rdx = t156;

    // 0x141c515ff: setb dil
    rdi = t157;

    // 0x141c51603: or edx, edi
    rdx = t158;

    // 0x141c51605: mov ecx, r8d
    rcx = t159;

    // 0x141c5160c: add eax, r8d
    rax = t160;

    // 0x141c5160f: neg eax
    rax = t161;

    // 0x141c51619: sete r8b
    r8 = t162;

    // 0x141c5161d: mov esi, r8d
    rsi = t163;

    // 0x141c51620: and esi, ecx
    rsi = t164;

    // 0x141c51628: seta r9b
    r9 = t165;

    // 0x141c5162c: add edx, r10d
    rdx = t166;

    // 0x141c51639: and r14, r11
    r14 = t167;

    // 0x141c5163c: or esi, r9d
    rsi = t168;

    // 0x141c51645: lea ebx, [rdx + r11]
    rbx = t169;

    // 0x141c51649: mov r10d, ebx
    r10 = t169;

    // 0x141c5164c: and r10d, r12d
    r10 = t170;

    // 0x141c5164f: sub ebx, r15d
    rbx = t171;

    // 0x141c51652: sub ebx, esi
    rbx = t172;

    // 0x141c51654: and r12d, ebx
    r12 = t173;

    // 0x141c51657: shl rbx, 0x2a
    rbx = t174;

    // 0x141c5165b: or r14, rbx
    r14 = t175;

    // 0x141c5165e: mov rax, qword ptr [rbp - 0x20]
    rax = v3486;

    // 0x141c51662: mov rcx, rax
    rcx = v6313;

    // 0x141c51665: shr rcx, 0x3e
    rcx = t176;

    // 0x141c51669: shr rax, 0x3f
    rax = t177;

    // 0x141c5166d: xor eax, ecx
    rax = t178;

    // 0x141c5166f: and r13b, byte ptr [rbp - 0x60]
    r13 = t179;

    // 0x141c51673: or dil, r13b
    rdi = t180;

    // 0x141c51676: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2792;

    // 0x141c5167a: xor al, bl
    rax = t181;

    // 0x141c51682: sete cl
    rcx = t182;

    // 0x141c51685: and cl, dil
    rcx = t183;

    // 0x141c5168b: setb dl
    rdx = t184;

    // 0x141c5168e: or dl, cl
    rdx = t185;

    // 0x141c51690: xor dl, al
    rdx = t186;

    // 0x141c51692: and r8b, byte ptr [rbp - 0x68]
    r8 = t187;

    // 0x141c51696: or r9b, r8b
    r9 = t188;

    // 0x141c51699: or esi, r15d
    rsi = t189;

    // 0x141c5169c: neg esi
    rsi = t190;

    // 0x141c516a4: sete al
    rax = t191;

    // 0x141c516a7: and al, r9b
    rax = t192;

    // 0x141c516ad: seta cl
    rcx = t193;

    // 0x141c516b0: or cl, al
    rcx = t194;

    // 0x141c516b2: xor cl, dl
    rcx = t195;

    // 0x141c516b4: movzx eax, cl
    rax = t196;

    // 0x141c516b7: shl rax, 0x3f
    rax = t197;

    // 0x141c516bb: btr r14, 0x3f
    r14 = t198;

    // 0x141c516c0: or r14, rax
    r14 = t199;

    // 0x141c516ec: sub rax, r14
    rax = t200;

    // 0x141c516ef: imul rax, qword ptr [rbp - 0x80]
    rax = v6543;

    // 0x141c516f4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3434;

    // 0x141c516f8: sub rdx, r14
    rdx = t201;

    // 0x141c516fb: lea rcx, [rax + r14]
    rcx = t202;

    // 0x141c516ff: sub rdx, rax
    rdx = t203;

    // 0x141c51702: mov rax, qword ptr [rbp - 0x10]
    rax = v5234;

    // 0x141c51706: or rax, qword ptr [rbp - 0x40]
    rax = v5309;

    // 0x141c5170e: mov r13, qword ptr [rbp - 0x18]
    r13 = v5666;

    // 0x141c51712: or r13, qword ptr [rbp - 0x38]
    r13 = v5728;

    // 0x141c51716: mov rdi, r13
    rdi = v6597;

    // 0x141c51719: mov r9, qword ptr [rbp - 0x78]
    r9 = v4823;

    // 0x141c5171d: or rdi, r9
    rdi = v6606;

    // 0x141c51727: mov rsi, rdi
    rsi = v6608;

    // 0x141c5172a: or rsi, rax
    rsi = v6577;

    // 0x141c51735: add rdx, rcx
    rdx = v6565;

    // 0x141c5173c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3078;

    // 0x141c51740: mov rax, rsi
    rax = v6669;

    // 0x141c51770: add rax, rcx
    rax = v6682;

    // 0x141c51798: mov r8, rax
    r8 = v6701;

    // 0x141c5179f: mov rsi, rax
    rsi = v6701;

    // 0x141c517e4: mov r11, rax
    r11 = v6701;

    // 0x141c5185e: or rsi, qword ptr [rbp - 0x10]
    rsi = v6577;

    // 0x141c51862: or r9, rsi
    r9 = v7092;

    // 0x141c5186f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3447;

    // 0x141c51876: imul rax, r8
    rax = t204;

    // 0x141c5187a: sub r8, rdx
    r8 = t205;

    // 0x141c51881: sub rax, rdx
    rax = t206;

    // 0x141c51884: sub rax, r8
    rax = v7126;

    // 0x141c51887: add r8, rdx
    r8 = v7065;

    // 0x141c5188e: add rax, r8
    rax = v7142;

    // 0x141c5189f: mov r14, qword ptr [rbp - 0x20]
    r14 = v3486;

    // 0x141c518a3: sub rcx, r14
    rcx = t207;

    // 0x141c518b0: add r8, rcx
    r8 = t208;

    // 0x141c518bd: mov r9, qword ptr [rbp - 0x50]
    r9 = v3078;

    // 0x141c518c1: mov rbx, r9
    rbx = v7193;

    // 0x141c518c4: xor rbx, r10
    rbx = v7191;

    // 0x141c518cb: mov rcx, rbx
    rcx = v7204;

    // 0x141c518d2: mov r11, rbx
    r11 = v7204;

    // 0x141c518e9: mov r15, r9
    r15 = v7193;

    // 0x141c518ec: xor r15, rbx
    r15 = v7240;

    // 0x141c518f3: mov rcx, r15
    rcx = v7251;

    // 0x141c518fa: mov r12, r15
    r12 = v7251;

    // 0x141c51901: shr r12, cl
    r12 = v7266;

    // 0x141c51932: sub r10, r14
    r10 = t209;

    // 0x141c51935: lea rcx, [r8 + r14]
    rcx = v7171;

    // 0x141c51939: sub r10, r8
    r10 = v7321;

    // 0x141c51946: add r8, r10
    r8 = t210;

    // 0x141c51949: mov r15, qword ptr [rbp - 0x38]
    r15 = v5728;

    // 0x141c51951: add r8, rcx
    r8 = v7329;

    // 0x141c51954: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4730;

    // 0x141c5196c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2835;

    // 0x141c51974: mov r14, r13
    r14 = v6597;

    // 0x141c5197b: add r11, rbx
    r11 = v7374;

    // 0x141c5198f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5863;

    // 0x141c51993: lea rcx, [r10 + rcx + 0x85f]
    rcx = t211;

    // 0x141c5199f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3182;

    // 0x141c519aa: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6650;

    // 0x141c519d5: mov r13, qword ptr [rbp - 0x10]
    r13 = v6577;

    // 0x141c519d9: or rax, r13
    rax = v7495;

    // 0x141c519f4: sub rdi, r9
    rdi = v7522;

    // 0x141c519fb: add rdi, r9
    rdi = v7518;

    // 0x141c519fe: add rdi, rdx
    rdi = v7065;

    // 0x141c51a09: mov rax, qword ptr [rbp - 0xf0]
    rax = v3512;

    // 0x141c51a10: sub rax, rbx
    rax = t212;

    // 0x141c51a13: sub rax, qword ptr [rbp - 0xa0]
    rax = t213;

    // 0x141c51a1a: mov rdx, rax
    rdx = v7579;

    // 0x141c51a27: add rax, rdx
    rax = t214;

    // 0x141c51a2a: or rsi, qword ptr [rbp - 0x98]
    rsi = v6608;

    // 0x141c51a35: add rsi, qword ptr [rbp - 0x60]
    rsi = v6524;

    // 0x141c51a4b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x141c51a58: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3525;

    // 0x141c51a5f: add edx, r8d
    rdx = t215;

    // 0x141c51a62: add edx, 0x697c8dd
    rdx = t216;

    // 0x141c51a76: imul rdi, rdx
    rdi = t217;

    // 0x141c51a7a: sub rdi, r8
    rdi = t218;

    // 0x141c51a7d: mov r9, qword ptr [rbp - 0x18]
    r9 = v5666;

    // 0x141c51a85: lea rdx, [rdi + r8]
    rdx = v7647;

    // 0x141c51a89: imul r8, rsi
    r8 = t219;

    // 0x141c51a8d: sub r8, rdi
    r8 = v7691;

    // 0x141c51a94: add r8, rdx
    r8 = v7689;

    // 0x141c51a9f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3473;

    // 0x141c51aa6: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3553;

    // 0x141c51aad: sub rdi, rdx
    rdi = t220;

    // 0x141c51ab0: mov r11, qword ptr [rbp - 0x80]
    r11 = v4771;

    // 0x141c51ab4: imul rdi, r11
    rdi = v7730;

    // 0x141c51ab8: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3538;

    // 0x141c51abf: sub rsi, rdx
    rsi = t221;

    // 0x141c51ac2: add rdx, rdi
    rdx = t222;

    // 0x141c51ac5: sub rsi, rdi
    rsi = t223;

    // 0x141c51acd: add rsi, rdx
    rsi = v7754;

    // 0x141c51ad8: mov r8, qword ptr [rbp - 0x90]
    r8 = v3421;

    // 0x141c51adf: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4892;

    // 0x141c51afe: add rdi, rsi
    rdi = v7795;

    // 0x141c51b12: mov r9, qword ptr [rbp - 0x28]
    r9 = v5757;

    // 0x141c51b19: sub r9, rax
    r9 = v7845;

    // 0x141c51b2d: add rsi, rdx
    rsi = v7797;

    // 0x141c51b30: add rsi, rax
    rsi = v7875;

    // 0x141c51b40: add rax, rdi
    rax = v7893;

    // 0x141c51b55: add rax, qword ptr [rbp - 0xa8]
    rax = t224;

    // 0x141c51b61: mov rsi, r8
    rsi = v7793;

    // 0x141c51b64: mov r9, qword ptr [rbp - 0x88]
    r9 = v3499;

    // 0x141c51b7b: add rdx, rax
    rdx = v7948;

    // 0x141c51b90: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4481;

    // 0x141c51b97: imul rax, rsi
    rax = t225;

    // 0x141c51ba5: imul rdx, rsi
    rdx = t226;

    // 0x141c51bb3: add rsi, rdx
    rsi = t227;

    // 0x141c51bb6: imul rsi, r11
    rsi = v7991;

    // 0x141c51bba: sub rdx, rsi
    rdx = t228;

    // 0x141c51bbd: add r10, rdx
    r10 = t229;

    // 0x141c51bc5: sub rdx, r10
    rdx = v8003;

    // 0x141c51bd2: add rdi, rdx
    rdi = t230;

    // 0x141c51bd9: sub rdx, rdi
    rdx = v8023;

    // 0x141c51be6: add r8, rdx
    r8 = t231;

    // 0x141c51bed: add rax, r9
    rax = t232;

    // 0x141c51bf0: add rax, rsi
    rax = t233;

    // 0x141c51bf3: add rax, r10
    rax = v8075;

    // 0x141c51bf6: add rax, rdi
    rax = v8083;

    // 0x141c51bf9: add rax, r8
    rax = v8091;

    // 0x141c51c06: add rdx, rax
    rdx = t234;

    // 0x141c51c09: add rdx, qword ptr [rbp - 0x20]
    rdx = t235;

    // 0x141c51c14: pop rbp
    rbp = v2057;

    // 0x1403dbda3: mov rsp, r12
    rsp = v7418;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7431;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7154;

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
    rsi = v7355;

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
    rax = v7550;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7610;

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
    rdi = v7707;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7774;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003ee57: mov rsi, rcx
    rsi = v8151;

    // 0x14003ee64: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14003ee6e: mov r10, rdx
    r10 = v8207;

    // 0x14003ee71: imul r10, r9
    r10 = t236;

    // 0x14003ee75: mov rbx, r10
    rbx = v8293;

    // 0x14003ee78: shr rbx, 0x20
    rbx = t237;

    // 0x14003ee7c: mov rcx, r10
    rcx = v8293;

    // 0x14003ee7f: shr rcx, 0x3c
    rcx = t238;

    // 0x14003ee83: shr rbx, cl
    rbx = t239;

    // 0x14003ee86: xor rbx, r10
    rbx = t240;

    // 0x14003ee89: imul rbx, r9
    rbx = t241;

    // 0x14003ee8d: xor rbx, rdx
    rbx = t242;

    // 0x14003ee93: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14003eea6: imul rcx, rbx
    rcx = t243;

    // 0x14003eeb4: xor rdi, rdx
    rdi = t244;

    // 0x14003eeb7: xor rdi, rcx
    rdi = t245;

    // 0x14003eeba: imul rbx, rax
    rbx = t246;

    // 0x14003eec5: sub rax, rbx
    rax = t247;

    // 0x14003eec8: mov rcx, rdi
    rcx = v8368;

    // 0x14003eecb: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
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
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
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
    *(uint8_t*)0x7fff001fee97 = t262;
    *(uint8_t*)0x7fff001fee96 = t263;
    *(uint8_t*)0x7fff001fee95 = t264;
    *(uint8_t*)0x7fff001fee94 = t265;
    *(uint8_t*)0x7fff001fee93 = t266;
    *(uint8_t*)0x7fff001fee92 = t267;
    *(uint8_t*)0x7fff001fee91 = t268;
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
    *(uint8_t*)0x7fff001feecf = t269;
    *(uint8_t*)0x7fff001feece = t270;
    *(uint8_t*)0x7fff001feecd = t271;
    *(uint8_t*)0x7fff001feecc = t272;
    *(uint8_t*)0x7fff001feecb = t273;
    *(uint8_t*)0x7fff001feeca = t274;
    *(uint8_t*)0x7fff001feec9 = t275;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t318;
    *(uint8_t*)0x7fff001fef9e = t319;
    *(uint8_t*)0x7fff001fef9d = t320;
    *(uint8_t*)0x7fff001fef9c = t321;
    *(uint8_t*)0x7fff001fef9b = t322;
    *(uint8_t*)0x7fff001fef9a = t323;
    *(uint8_t*)0x7fff001fef99 = t324;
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
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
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

    // 0x1404147f3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14122c0fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14122c10f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c50b49: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c50b75: cmp r10, rax
    *(bytes<0>*)<sym> = 0xff348fad94c9cb1c;

    // 0x141c50b7e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x141c50b96: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x780aee930acadfa;

    // 0x141c50b9d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x141c50bab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x780aee930acadf9;

    // 0x141c50bb1: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141c50bc3: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2835;

    // 0x141c50bed: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x6a;
    *(uint8_t*)0x7fff001fee06 = 0x5f;
    *(uint8_t*)0x7fff001fee05 = 0x6b;
    *(uint8_t*)0x7fff001fee04 = 0x5;
    *(uint8_t*)0x7fff001fee03 = 0xda;
    *(uint8_t*)0x7fff001fee02 = 0x4c;
    *(uint8_t*)0x7fff001fee01 = 0xf6;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141c50bf1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe28494603d781b88;

    // 0x141c50bf7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2967;

    // 0x141c50cab: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3078;

    // 0x141c50cd7: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3134;

    // 0x141c50d28: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c50d39: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3324;

    // 0x141c50d66: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v3182;

    // 0x141c50d71: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x45;
    *(uint8_t*)0x7fff001feda6 = 0xe1;
    *(uint8_t*)0x7fff001feda5 = 0x22;
    *(uint8_t*)0x7fff001feda4 = 0xa5;
    *(uint8_t*)0x7fff001feda3 = 0xf6;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xd4;
    *(uint64_t*)0x7fff001feda0 = v3421;

    // 0x141c50d7c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t332;
    *(uint8_t*)0x7fff001fedee = t333;
    *(uint8_t*)0x7fff001feded = t334;
    *(uint8_t*)0x7fff001fedec = t335;
    *(uint8_t*)0x7fff001fedeb = t336;
    *(uint8_t*)0x7fff001fedea = t337;
    *(uint8_t*)0x7fff001fede9 = t338;
    *(uint64_t*)0x7fff001fede8 = v3434;

    // 0x141c50d84: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t339;
    *(uint8_t*)0x7fff001fed5e = t340;
    *(uint8_t*)0x7fff001fed5d = t341;
    *(uint8_t*)0x7fff001fed5c = t342;
    *(uint8_t*)0x7fff001fed5b = t343;
    *(uint8_t*)0x7fff001fed5a = t344;
    *(uint8_t*)0x7fff001fed59 = t345;
    *(uint64_t*)0x7fff001fed58 = v3447;

    // 0x141c50d8f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3460;

    // 0x141c50d97: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t346;
    *(uint8_t*)0x7fff001fed2e = t347;
    *(uint8_t*)0x7fff001fed2d = t348;
    *(uint8_t*)0x7fff001fed2c = t349;
    *(uint8_t*)0x7fff001fed2b = t350;
    *(uint8_t*)0x7fff001fed2a = t351;
    *(uint8_t*)0x7fff001fed29 = t352;
    *(uint64_t*)0x7fff001fed28 = v3473;

    // 0x141c50da5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t353;
    *(uint8_t*)0x7fff001fee16 = t354;
    *(uint8_t*)0x7fff001fee15 = t355;
    *(uint8_t*)0x7fff001fee14 = t356;
    *(uint8_t*)0x7fff001fee13 = t357;
    *(uint8_t*)0x7fff001fee12 = t358;
    *(uint8_t*)0x7fff001fee11 = t359;
    *(uint64_t*)0x7fff001fee10 = v3486;

    // 0x141c50db0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3499;

    // 0x141c50dbe: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t360;
    *(uint8_t*)0x7fff001fed46 = t361;
    *(uint8_t*)0x7fff001fed45 = t362;
    *(uint8_t*)0x7fff001fed44 = t363;
    *(uint8_t*)0x7fff001fed43 = t364;
    *(uint8_t*)0x7fff001fed42 = t365;
    *(uint8_t*)0x7fff001fed41 = t366;
    *(uint64_t*)0x7fff001fed40 = v3512;

    // 0x141c50dcc: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t367;
    *(uint8_t*)0x7fff001fed3e = t368;
    *(uint8_t*)0x7fff001fed3d = t369;
    *(uint8_t*)0x7fff001fed3c = t370;
    *(uint8_t*)0x7fff001fed3b = t371;
    *(uint8_t*)0x7fff001fed3a = t372;
    *(uint8_t*)0x7fff001fed39 = t373;
    *(uint64_t*)0x7fff001fed38 = v3525;

    // 0x141c50dda: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t374;
    *(uint8_t*)0x7fff001fed36 = t375;
    *(uint8_t*)0x7fff001fed35 = t376;
    *(uint8_t*)0x7fff001fed34 = t377;
    *(uint8_t*)0x7fff001fed33 = t378;
    *(uint8_t*)0x7fff001fed32 = t379;
    *(uint8_t*)0x7fff001fed31 = t380;
    *(uint64_t*)0x7fff001fed30 = v3538;

    // 0x141c50e37: mov eax, r10d
    *(bytes<0>*)<sym> = t381;

    // 0x141c50e61: mov r13d, eax
    *(bytes<0>*)<sym> = t382;

    // 0x141c50e64: and r13d, r15d
    *(bytes<0>*)<sym> = t383;

    // 0x141c50e67: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t382;

    // 0x141c50e6b: and r11d, r15d
    *(bytes<0>*)<sym> = t384;

    // 0x141c50e71: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3553;

    // 0x141c50e83: mov ecx, r10d
    *(bytes<0>*)<sym> = t385;

    // 0x141c50e86: and ecx, r15d
    *(bytes<0>*)<sym> = t386;

    // 0x141c50e8c: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c50e96: add r10d, r12d
    *(bytes<0>*)<sym> = t385;

    // 0x141c50e99: and r15d, r10d
    *(bytes<0>*)<sym> = t387;

    // 0x141c50ead: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c50eb3: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c50ed4: movzx ecx, r14b
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x141c5109c: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xee;
    *(uint64_t*)0x7fff001ff008 = v4067;

    // 0x141c510b6: cmp rbx, rax
    *(bytes<0>*)<sym> = t390;

    // 0x141c510e8: and esi, r10d
    *(bytes<0>*)<sym> = t391;

    // 0x141c510eb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t392;
    *(uint8_t*)0x7fff001fed66 = t393;
    *(uint8_t*)0x7fff001fed65 = t394;
    *(uint8_t*)0x7fff001fed64 = t395;
    *(uint8_t*)0x7fff001fed63 = t396;
    *(uint8_t*)0x7fff001fed62 = t397;
    *(uint8_t*)0x7fff001fed61 = t398;
    *(uint64_t*)0x7fff001fed60 = v4481;

    // 0x141c51138: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x8e;
    *(uint8_t*)0x7fff001fed7e = 0x9a;
    *(uint8_t*)0x7fff001fed7d = 0x5f;
    *(uint8_t*)0x7fff001fed7c = 0xe4;
    *(uint8_t*)0x7fff001fed7b = 0xd1;
    *(uint8_t*)0x7fff001fed7a = 0x83;
    *(uint8_t*)0x7fff001fed79 = 0x42;
    *(uint64_t*)0x7fff001fed78 = v4570;

    // 0x141c511a3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x6f;
    *(uint8_t*)0x7fff001fed76 = 0x4d;
    *(uint8_t*)0x7fff001fed75 = 0x21;
    *(uint8_t*)0x7fff001fed74 = 0x60;
    *(uint8_t*)0x7fff001fed73 = 0x3e;
    *(uint8_t*)0x7fff001fed72 = 0x20;
    *(uint8_t*)0x7fff001fed71 = 0x2;
    *(uint64_t*)0x7fff001fed70 = v4690;

    // 0x141c511c4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x38;
    *(uint8_t*)0x7fff001fed86 = 0xa9;
    *(uint8_t*)0x7fff001fed85 = 0x1e;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0xdb;
    *(uint8_t*)0x7fff001fed82 = 0x77;
    *(uint8_t*)0x7fff001fed81 = 0xb7;
    *(uint64_t*)0x7fff001fed80 = v4730;

    // 0x141c511d5: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x2c;

    // 0x141c511e0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4771;

    // 0x141c5120b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4823;

    // 0x141c5123b: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xbb;
    *(uint8_t*)0x7fff001fed6e = 0x6a;
    *(uint8_t*)0x7fff001fed6d = 0xe7;
    *(uint8_t*)0x7fff001fed6c = 0x13;
    *(uint8_t*)0x7fff001fed6b = 0x91;
    *(uint8_t*)0x7fff001fed6a = 0x8f;
    *(uint8_t*)0x7fff001fed69 = 0x2d;
    *(uint64_t*)0x7fff001fed68 = v4892;

    // 0x141c51363: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5234;

    // 0x141c513a2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5309;

    // 0x141c513b0: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t399;
    *(uint8_t*)0x7fff001fed8e = t400;
    *(uint8_t*)0x7fff001fed8d = t401;
    *(uint8_t*)0x7fff001fed8c = t402;
    *(uint8_t*)0x7fff001fed8b = t403;
    *(uint8_t*)0x7fff001fed8a = t404;
    *(uint8_t*)0x7fff001fed89 = t405;
    *(uint64_t*)0x7fff001fed88 = v5340;

    // 0x141c514cf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5666;

    // 0x141c514ff: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5728;

    // 0x141c5150e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x2d;
    *(uint8_t*)0x7fff001fee0e = 0xbb;
    *(uint8_t*)0x7fff001fee0d = 0x35;
    *(uint8_t*)0x7fff001fee0c = 0x93;
    *(uint8_t*)0x7fff001fee0b = 0xb2;
    *(uint8_t*)0x7fff001fee0a = 0xbe;
    *(uint8_t*)0x7fff001fee09 = 0xe5;
    *(uint64_t*)0x7fff001fee08 = v5757;

    // 0x141c51557: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t406;
    *(uint8_t*)0x7fff001fedc6 = t407;
    *(uint8_t*)0x7fff001fedc5 = t408;
    *(uint8_t*)0x7fff001fedc4 = t409;
    *(uint8_t*)0x7fff001fedc3 = t410;
    *(uint8_t*)0x7fff001fedc2 = t411;
    *(uint8_t*)0x7fff001fedc1 = t412;
    *(uint64_t*)0x7fff001fedc0 = v5863;

    // 0x141c5155e: mov eax, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x141c51561: and eax, 0x6606
    *(bytes<0>*)<sym> = t414;

    // 0x141c51566: add eax, eax
    *(bytes<0>*)<sym> = t415;

    // 0x141c5156d: lea esi, [r12 + rdx]
    *(bytes<0>*)<sym> = t416;

    // 0x141c51577: and esi, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x141c5157a: neg eax
    *(bytes<0>*)<sym> = t418;

    // 0x141c5157c: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t419;

    // 0x141c51580: add r11d, 0x106606
    *(bytes<0>*)<sym> = t420;

    // 0x141c51587: and r11d, r12d
    *(bytes<0>*)<sym> = t421;

    // 0x141c51598: and eax, 0x18c06d
    *(bytes<0>*)<sym> = t422;

    // 0x141c5159f: cmp esi, edx
    *(bytes<0>*)<sym> = t423;

    // 0x141c515a7: cmp r11d, esi
    *(bytes<0>*)<sym> = t424;

    // 0x141c515ae: add ecx, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x141c515b0: mov r9d, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x141c515b3: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = t426;

    // 0x141c515bb: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t427;

    // 0x141c515c1: sub edx, eax
    *(bytes<0>*)<sym> = t428;

    // 0x141c515c3: sub edx, r8d
    *(bytes<0>*)<sym> = t429;

    // 0x141c515cf: and r14d, r12d
    *(bytes<0>*)<sym> = t430;

    // 0x141c515d2: and ebx, r12d
    *(bytes<0>*)<sym> = t431;

    // 0x141c515e0: and r15d, 0x15141a
    *(bytes<0>*)<sym> = t432;

    // 0x141c515ea: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t433;

    // 0x141c515f4: mov edx, r13d
    *(bytes<0>*)<sym> = t434;

    // 0x141c515f7: and edx, r9d
    *(bytes<0>*)<sym> = t435;

    // 0x141c515fc: cmp r14d, esi
    *(bytes<0>*)<sym> = t436;

    // 0x141c51603: or edx, edi
    *(bytes<0>*)<sym> = t437;

    // 0x141c51605: mov ecx, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x141c51608: mov dword ptr [rbp - 0x68], r8d
    *(uint32_t*)0x7fff001fedc8 = t438;

    // 0x141c5160c: add eax, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x141c5160f: neg eax
    *(bytes<0>*)<sym> = t440;

    // 0x141c51614: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t441;

    // 0x141c5161d: mov esi, r8d
    *(bytes<0>*)<sym> = t442;

    // 0x141c51620: and esi, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x141c51625: cmp ebx, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x141c5162c: add edx, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x141c5163c: or esi, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x141c51645: lea ebx, [rdx + r11]
    *(bytes<0>*)<sym> = t447;

    // 0x141c5164c: and r10d, r12d
    *(bytes<0>*)<sym> = t448;

    // 0x141c5164f: sub ebx, r15d
    *(bytes<0>*)<sym> = t449;

    // 0x141c51652: sub ebx, esi
    *(bytes<0>*)<sym> = t450;

    // 0x141c51654: and r12d, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x141c5166d: xor eax, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x141c5167c: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t453;

    // 0x141c51688: cmp r10d, r11d
    *(bytes<0>*)<sym> = t454;

    // 0x141c51699: or esi, r15d
    *(bytes<0>*)<sym> = t455;

    // 0x141c5169c: neg esi
    *(bytes<0>*)<sym> = t456;

    // 0x141c5169e: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t457;

    // 0x141c516aa: cmp r12d, r10d
    *(bytes<0>*)<sym> = t458;

    // 0x141c516b4: movzx eax, cl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x141c516d0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x87;
    *(uint8_t*)0x7fff001fed96 = 0xee;
    *(uint8_t*)0x7fff001fed95 = 0x7b;
    *(uint8_t*)0x7fff001fed94 = 0xad;
    *(uint8_t*)0x7fff001fed93 = 0xcb;
    *(uint8_t*)0x7fff001fed92 = 0xa;
    *(uint8_t*)0x7fff001fed91 = 0x5e;
    *(uint64_t*)0x7fff001fed90 = v6496;

    // 0x141c516e8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v6524;

    // 0x141c5170a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6577;

    // 0x141c51720: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6608;

    // 0x141c5172d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6628;

    // 0x141c51738: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t461;
    *(uint8_t*)0x7fff001fedee = t462;
    *(uint8_t*)0x7fff001feded = t463;
    *(uint8_t*)0x7fff001fedec = t464;
    *(uint8_t*)0x7fff001fedeb = t465;
    *(uint8_t*)0x7fff001fedea = t466;
    *(uint8_t*)0x7fff001fede9 = t467;
    *(uint64_t*)0x7fff001fede8 = v6650;

    // 0x141c517ae: cmp r10d, 0xd48dd8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c517ba: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c517f7: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c51801: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c51814: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c51820: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5199b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t468;
    *(uint8_t*)0x7fff001fee16 = t469;
    *(uint8_t*)0x7fff001fee15 = t470;
    *(uint8_t*)0x7fff001fee14 = t471;
    *(uint8_t*)0x7fff001fee13 = t472;
    *(uint8_t*)0x7fff001fee12 = t473;
    *(uint8_t*)0x7fff001fee11 = t474;
    *(uint64_t*)0x7fff001fee10 = v7405;

    // 0x141c519a6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v7405;

    // 0x141c519ae: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v7431;

    // 0x141c519b3: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x61;
    *(uint8_t*)0x7fff001fee76 = 0x5;
    *(uint8_t*)0x7fff001fee75 = 0x31;
    *(uint8_t*)0x7fff001fee74 = 0x81;
    *(uint8_t*)0x7fff001fee73 = 0x55;
    *(uint8_t*)0x7fff001fee72 = 0xd4;
    *(uint8_t*)0x7fff001fee71 = 0x8d;
    *(uint64_t*)0x7fff001fee70 = v7154;

    // 0x141c519b8: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t482;
    *(uint8_t*)0x7fff001feece = t483;
    *(uint8_t*)0x7fff001feecd = t484;
    *(uint8_t*)0x7fff001feecc = t485;
    *(uint8_t*)0x7fff001feecb = t486;
    *(uint8_t*)0x7fff001feeca = t487;
    *(uint8_t*)0x7fff001feec9 = t488;
    *(uint64_t*)0x7fff001feec8 = v7355;

    // 0x141c519c0: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7386;

    // 0x141c51a01: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x61;
    *(uint8_t*)0x7fff001fef36 = 0x5;
    *(uint8_t*)0x7fff001fef35 = 0x31;
    *(uint8_t*)0x7fff001fef34 = 0x81;
    *(uint8_t*)0x7fff001fef33 = 0x55;
    *(uint8_t*)0x7fff001fef32 = 0xd4;
    *(uint8_t*)0x7fff001fef31 = 0x8d;
    *(uint64_t*)0x7fff001fef30 = v7550;

    // 0x141c51a39: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v7610;

    // 0x141c51a5f: add edx, r8d
    *(bytes<0>*)<sym> = t489;

    // 0x141c51a62: add edx, 0x697c8dd
    *(bytes<0>*)<sym> = t490;

    // 0x141c51a97: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t491;
    *(uint8_t*)0x7fff001fef9e = t492;
    *(uint8_t*)0x7fff001fef9d = t493;
    *(uint8_t*)0x7fff001fef9c = t494;
    *(uint8_t*)0x7fff001fef9b = t495;
    *(uint8_t*)0x7fff001fef9a = t496;
    *(uint8_t*)0x7fff001fef99 = t497;
    *(uint64_t*)0x7fff001fef98 = v7707;

    // 0x141c51ad0: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
    *(uint64_t*)0x7fff001fefb0 = v7774;

    // 0x141c51b43: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7901;

    // 0x141c51b7e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7956;

    // 0x1403dbda6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x1403dbdab;

    // 0x1403dbdb3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x1403dbdb7;

    // 0x14003ee4e: push r14
    *(uint8_t*)0x7fff001feff7 = t505;
    *(uint8_t*)0x7fff001feff6 = t506;
    *(uint8_t*)0x7fff001feff5 = t507;
    *(uint8_t*)0x7fff001feff4 = t508;
    *(uint8_t*)0x7fff001feff3 = t509;
    *(uint8_t*)0x7fff001feff2 = t510;
    *(uint8_t*)0x7fff001feff1 = t511;
    *(uint64_t*)0x7fff001feff0 = v8163;

    // 0x14003ee50: push rsi
    *(uint8_t*)0x7fff001fefef = t512;
    *(uint8_t*)0x7fff001fefee = t513;
    *(uint8_t*)0x7fff001fefed = t514;
    *(uint8_t*)0x7fff001fefec = t515;
    *(uint8_t*)0x7fff001fefeb = t516;
    *(uint8_t*)0x7fff001fefea = t517;
    *(uint8_t*)0x7fff001fefe9 = t518;
    *(uint64_t*)0x7fff001fefe8 = v8171;

    // 0x14003ee51: push rdi
    *(uint8_t*)0x7fff001fefe7 = t519;
    *(uint8_t*)0x7fff001fefe6 = t520;
    *(uint8_t*)0x7fff001fefe5 = t521;
    *(uint8_t*)0x7fff001fefe4 = t522;
    *(uint8_t*)0x7fff001fefe3 = t523;
    *(uint8_t*)0x7fff001fefe2 = t524;
    *(uint8_t*)0x7fff001fefe1 = t525;
    *(uint64_t*)0x7fff001fefe0 = v8203;

    // 0x14003ee52: push rbx
    *(uint8_t*)0x7fff001fefdf = t526;
    *(uint8_t*)0x7fff001fefde = t527;
    *(uint8_t*)0x7fff001fefdd = t528;
    *(uint8_t*)0x7fff001fefdc = t529;
    *(uint8_t*)0x7fff001fefdb = t530;
    *(uint8_t*)0x7fff001fefda = t531;
    *(uint8_t*)0x7fff001fefd9 = t532;
    *(uint64_t*)0x7fff001fefd8 = v8201;

    // 0x14003ee90: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff057 = 0x61;
    *(uint8_t*)0x7fff001ff056 = 0x5;
    *(uint8_t*)0x7fff001ff055 = 0x31;
    *(uint8_t*)0x7fff001ff054 = 0x81;
    *(uint8_t*)0x7fff001ff053 = 0x55;
    *(uint8_t*)0x7fff001ff052 = 0xd4;
    *(uint8_t*)0x7fff001ff051 = 0x8d;
    *(uint64_t*)0x7fff001ff050 = v8157;

    // 0x14003eecb: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x3;
    *(uint8_t*)0x7fff001fefa9 = 0xee;
    *(uint64_t*)0x7fff001fefa8 = 0x14003eecd;

    // 0xf23748395b4bb068: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t533;
    *(uint8_t*)0xf23748395b4bb068 = t533;

    // 0xf23748395b4bb06a: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t534;
    *(uint8_t*)0xf23748395b4bb068 = t534;

    // 0xf23748395b4bb06c: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t535;
    *(uint8_t*)0xf23748395b4bb068 = t535;

    // 0xf23748395b4bb06e: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t536;
    *(uint8_t*)0xf23748395b4bb068 = t536;

    // 0xf23748395b4bb070: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t537;
    *(uint8_t*)0xf23748395b4bb068 = t537;

    // 0xf23748395b4bb072: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t538;
    *(uint8_t*)0xf23748395b4bb068 = t538;

    // 0xf23748395b4bb074: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t539;
    *(uint8_t*)0xf23748395b4bb068 = t539;

    // 0xf23748395b4bb076: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t540;
    *(uint8_t*)0xf23748395b4bb068 = t540;

    // 0xf23748395b4bb078: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t541;
    *(uint8_t*)0xf23748395b4bb068 = t541;

    // 0xf23748395b4bb07a: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t542;
    *(uint8_t*)0xf23748395b4bb068 = t542;

    // 0xf23748395b4bb07c: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t543;
    *(uint8_t*)0xf23748395b4bb068 = t543;

    // 0xf23748395b4bb07e: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t544;
    *(uint8_t*)0xf23748395b4bb068 = t544;

    // 0xf23748395b4bb080: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t545;
    *(uint8_t*)0xf23748395b4bb068 = t545;

    // 0xf23748395b4bb082: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t546;
    *(uint8_t*)0xf23748395b4bb068 = t546;

    // 0xf23748395b4bb084: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t547;
    *(uint8_t*)0xf23748395b4bb068 = t547;

    // 0xf23748395b4bb086: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t548;
    *(uint8_t*)0xf23748395b4bb068 = t548;

    // 0xf23748395b4bb088: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t549;
    *(uint8_t*)0xf23748395b4bb068 = t549;

    // 0xf23748395b4bb08a: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t550;
    *(uint8_t*)0xf23748395b4bb068 = t550;

    // 0xf23748395b4bb08c: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t551;
    *(uint8_t*)0xf23748395b4bb068 = t551;

    // 0xf23748395b4bb08e: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t552;
    *(uint8_t*)0xf23748395b4bb068 = t552;

    // 0xf23748395b4bb090: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t553;
    *(uint8_t*)0xf23748395b4bb068 = t553;

    // 0xf23748395b4bb092: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t554;
    *(uint8_t*)0xf23748395b4bb068 = t554;

    // 0xf23748395b4bb094: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t555;
    *(uint8_t*)0xf23748395b4bb068 = t555;

    // 0xf23748395b4bb096: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t556;
    *(uint8_t*)0xf23748395b4bb068 = t556;

    // 0xf23748395b4bb098: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t557;
    *(uint8_t*)0xf23748395b4bb068 = t557;

    // 0xf23748395b4bb09a: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t558;
    *(uint8_t*)0xf23748395b4bb068 = t558;

    // 0xf23748395b4bb09c: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t559;
    *(uint8_t*)0xf23748395b4bb068 = t559;

    // 0xf23748395b4bb09e: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t560;
    *(uint8_t*)0xf23748395b4bb068 = t560;

    // 0xf23748395b4bb0a0: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t561;
    *(uint8_t*)0xf23748395b4bb068 = t561;

    // 0xf23748395b4bb0a2: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t562;
    *(uint8_t*)0xf23748395b4bb068 = t562;

    // 0xf23748395b4bb0a4: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t563;
    *(uint8_t*)0xf23748395b4bb068 = t563;

    // 0xf23748395b4bb0a6: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t564;
    *(uint8_t*)0xf23748395b4bb068 = t564;

    // 0xf23748395b4bb0a8: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t565;
    *(uint8_t*)0xf23748395b4bb068 = t565;

    // 0xf23748395b4bb0aa: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t566;
    *(uint8_t*)0xf23748395b4bb068 = t566;

    // 0xf23748395b4bb0ac: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t567;
    *(uint8_t*)0xf23748395b4bb068 = t567;

    // 0xf23748395b4bb0ae: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t568;
    *(uint8_t*)0xf23748395b4bb068 = t568;

    // 0xf23748395b4bb0b0: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t569;
    *(uint8_t*)0xf23748395b4bb068 = t569;

    // 0xf23748395b4bb0b2: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t570;
    *(uint8_t*)0xf23748395b4bb068 = t570;

    // 0xf23748395b4bb0b4: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t571;
    *(uint8_t*)0xf23748395b4bb068 = t571;

    // 0xf23748395b4bb0b6: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t572;
    *(uint8_t*)0xf23748395b4bb068 = t572;

    // 0xf23748395b4bb0b8: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t573;
    *(uint8_t*)0xf23748395b4bb068 = t573;

    // 0xf23748395b4bb0ba: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t574;
    *(uint8_t*)0xf23748395b4bb068 = t574;

    // 0xf23748395b4bb0bc: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t575;
    *(uint8_t*)0xf23748395b4bb068 = t575;
```
