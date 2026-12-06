# Devirtualized pseudocode — chain driver_1403bf8b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bf8b6` |
| seed | `0xea1b3fffcd6eb473` |
| insns_emulated | `3479` |
| expected_insns | `1066` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3bf1e0a51d6d3a21` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 989 |
| raw mem_writes | 6048 |
| stmts after lifting | 2419 |
| constant-only writes before fold | 1342 |
| constant-only writes after fold  | 1342 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 677 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.91 |

## Final register state (meta.final_regs)

```
   rax = 0x3bf1e0a51d6d27c3
   rcx = 0x1400c72b9
   rdx = 0x1
   r12 = 0x2c2f8fea117c2f95
   r13 = 0x3bf1e0a51d6d27c3
   rsp = 0x7fff001feff8
   rip = 0x3bf1e0a51d6d3a23
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3327 + v3308)
    t3 = (v3348 + v3308)
    t4 = (v4282 ^ v4280)
    t5 = (v4286 * v4280)
    t6 = (v4297 >> 0x3c)
    t7 = (v4306 >> 0x20)
    t8 = (v4308 >> (zext<64>(extract<7:0>(v4299)) & 0x3f))
    t9 = (v4315 ^ v4293)
   t10 = (v4332 * v4280)
   t11 = (v4345 ^ v4343)
   t12 = (v4349 * v4343)
   t13 = (v4360 >> 0x3c)
   t14 = (v4369 >> 0x20)
   t15 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t16 = (v4378 ^ v4356)
   t17 = (v4385 * v4343)
   t18 = (v4339 ^ v4392)
   t19 = (v4405 ^ v4403)
   t20 = (v4407 * v4403)
   t21 = (v4418 >> 0x3c)
   t22 = (v4427 >> 0x20)
   t23 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t24 = (v4443 + v4396)
   t25 = (v4436 ^ v4414)
   t26 = (v4453 * v4403)
   t27 = (v4460 ^ v4392)
   t28 = (v4473 ^ v4471)
   t29 = (v4486 * v4471)
   t30 = (v4497 >> 0x3c)
   t31 = (v4506 >> 0x20)
   t32 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t33 = (v4522 ^ v4464)
   t34 = (v4515 ^ v4493)
   t35 = (v4531 * v4471)
   t36 = (v4538 ^ v4392)
   t37 = (v4549 ^ v4542)
   t38 = (v4551 | v4524)
   t39 = concat(0x0, ((v4593 == 1) ? 0x1 : 0x0))
   t40 = (v4599 ^ v4597)
   t41 = (v4601 * v4597)
   t42 = (v4612 >> 0x3c)
   t43 = (v4621 >> 0x20)
   t44 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
   t45 = (v4630 ^ v4608)
   t46 = (v4771 * v4597)
   t47 = (v4778 ^ v4392)
   t48 = concat(0x0, ((v4804 == 1) ? 0x1 : 0x0))
   t49 = (v4814 ^ v4810)
   t50 = (v4816 * v4810)
   t51 = (v4827 >> 0x3c)
   t52 = (v4836 >> 0x20)
   t53 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t54 = zext<?>(v4852)
   t55 = (v4845 ^ v4823)
   t56 = (v4873 * v4810)
   t57 = (v4886 ^ v4884)
   t58 = (v4890 * v4884)
   t59 = (v4901 >> 0x3c)
   t60 = (v4910 >> 0x20)
   t61 = (v4912 >> (zext<64>(extract<7:0>(v4903)) & 0x3f))
   t62 = (v4919 ^ v4897)
   t63 = (v4926 * v4884)
   t64 = (v4933 ^ v4880)
   t65 = (v4944 ^ v4937)
   t66 = (v4812 ^ v4953)
   t67 = (v4955 * v4953)
   t68 = (v4966 >> 0x3c)
   t69 = (v4975 >> 0x20)
   t70 = (v4977 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t71 = (v4984 ^ v4962)
   t72 = (v4991 * v4953)
   t73 = (v4998 ^ v4880)
   t74 = (v5011 ^ v5009)
   t75 = (v5026 * v5009)
   t76 = (v5037 >> 0x3c)
   t77 = (v5046 >> 0x20)
   t78 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t79 = (v5062 ^ v5002)
   t80 = (v5064 | v4946)
   t81 = (v5055 ^ v5033)
   t82 = (v5078 * v5009)
   t83 = (v5085 ^ v4880)
   t84 = (v5096 ^ v5089)
   t85 = (v4445 * v4860)
   t86 = (v5144 - v5105)
   t87 = (v5098 | v5071)
   t88 = concat(0x0, ((v5170 == 1) ? 0x1 : 0x0))
   t89 = (v5182 ^ v5180)
   t90 = (v5184 * v5180)
   t91 = (v5195 >> 0x3c)
   t92 = (v5204 >> 0x20)
   t93 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
   t94 = (v5213 ^ v5191)
   t95 = (v5244 * v5180)
   t96 = (v5251 ^ v4880)
   t97 = (v5255 - v5262)
   t98 = (v5278 + v5270)
   t99 = (v5535 - v5300)
  t100 = (v5775 - v5537)
  t101 = (v5859 + v5798)
  t102 = (v6054 - v6046)
  t103 = (v6346 - v5537)
  t104 = (v6380 + v6372)
  t105 = (v6046 + v4648)
  t106 = (v6503 * v6505)
  t107 = (v6470 - v6507)
  t108 = (v6505 - v6507)
  t109 = (v6507 + v6488)
  t110 = (v6691 * v6663)
  t111 = (v6644 + v6693)
  t112 = (v6126 - v6697)
  t113 = (v6705 + v6661)
  t114 = (v6663 - v6693)
  t115 = (v6767 + v6759)
  t116 = zext<?>(v6804)
  t117 = zext<?>(v6812)
  t118 = zext<?>(v6817)
  t119 = concat(extract<63:8>(v6805), 0x74)
  t120 = concat(extract<63:8>(v6805), 0x75)
  t121 = concat(extract<63:8>(v6693), ((v5170 == 0) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v6693), (((v5170 == 0) ? 0x1 : 0x0) | 0x1))
  t123 = concat(extract<63:8>(v6693), ((((v5170 == 0) ? 0x1 : 0x0) | 0x1) & 0x75))
  t124 = (v6855 - v6853)
  t125 = zext<?>(v6866)
  t126 = (v6857 * v6869)
  t127 = (v6887 + v6853)
  t128 = zext<?>(v6921)
  t129 = zext<?>(v6929)
  t130 = (v6955 >> 0x1f)
  t131 = zext<?>(v6964)
  t132 = zext<?>(v6967)
  t133 = concat(0x0, (((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((~(v7001) & ~(v7005)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7009)
  t136 = zext<?>(v7020)
  t137 = zext<?>(v7028)
  t138 = zext<?>(v7037)
  t139 = zext<?>(v7046)
  t140 = (v7038 << 0x1f)
  t141 = (v6930 | v7054)
  t142 = (v7068 >> 0x3e)
  t143 = concat(0x0, (0x2 | extract<7:0>(v7070)))
  t144 = concat(0x2ba822, (((~(v7097) & ~(v7101)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7105)
  t146 = concat(extract<63:8>(v7106), ((v7119 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0) & ((v7119 == 1) ? 0x1 : 0x0)))
  t148 = concat(0x0, (((((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0) & ((v7119 == 1) ? 0x1 : 0x0)) | (((~(v7097) & ~(v7101)) == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v7106), (((~(v7139) & ~(v7143)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7147)
  t151 = zext<?>(v7156)
  t152 = concat(extract<63:8>(v7021), ((v7170 == 1) ? 0x1 : 0x0))
  t153 = concat(0x0, (0x2 + extract<7:0>(v7070)))
  t154 = concat(0x0, ((0x2 + extract<7:0>(v7070)) + (((((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0) & ((v7119 == 1) ? 0x1 : 0x0)) | (((~(v7097) & ~(v7101)) == 1) ? 0x1 : 0x0))))
  t155 = concat(0x0, ((((~(v7001) & ~(v7005)) == 1) ? 0x1 : 0x0) & ((v7170 == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, (((((~(v7001) & ~(v7005)) == 1) ? 0x1 : 0x0) & ((v7170 == 1) ? 0x1 : 0x0)) | (((~(v7139) & ~(v7143)) == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, ((((((~(v7001) & ~(v7005)) == 1) ? 0x1 : 0x0) & ((v7170 == 1) ? 0x1 : 0x0)) | (((~(v7139) & ~(v7143)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v7070))))
  t158 = concat(0x0, (((0x2 + extract<7:0>(v7070)) + (((((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0) & ((v7119 == 1) ? 0x1 : 0x0)) | (((~(v7097) & ~(v7101)) == 1) ? 0x1 : 0x0))) - ((((((~(v7001) & ~(v7005)) == 1) ? 0x1 : 0x0) & ((v7170 == 1) ? 0x1 : 0x0)) | (((~(v7139) & ~(v7143)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v7070)))))
  t159 = (v7220 & v7061)
  t160 = zext<?>(v7230)
  t161 = (v7231 << 0x3e)
  t162 = (v7222 | v7233)
  t163 = (v7247 - v6802)
  t164 = (v6149 - v6802)
  t165 = (v7332 - v7334)
  t166 = concat(extract<63:8>(v7021), 0x1)
  t167 = (0x1f36b + (v7362 + v7364))
  t168 = (v7465 + v7334)
  t169 = (v7488 - v7240)
  t170 = (v7490 * v6869)
  t171 = (v7498 + v7240)
  t172 = (v7568 * v7557)
  t173 = (v7576 + v7566)
  t174 = (v7610 - v7603)
  t175 = (v7612 + v7620)
  t176 = (v7630 * v7622)
  t177 = (v7603 + v7632)
  t178 = (v7644 - v7636)
  t179 = (v7646 + v7620)
  t180 = (v7622 - v7632)
  t181 = (v7690 + v7682)
  t182 = (v7557 * v3350)
  t183 = (v7723 + v6480)
  t184 = (v7746 - v7748)
  t185 = (v7758 + v7748)
  t186 = (v7781 - v7783)
  t187 = (v7793 + v7783)
  t188 = (v7844 & 0xffffffffffffff00)
  t189 = (v7853 | v7846)
  t190 = (v7842 - v7855)
  t191 = (v7870 * v7548)
  t192 = (v7878 * v7548)
  t193 = (v7872 * v7862)
  t194 = (v7890 - v7855)
  t195 = (v7892 - v7884)
  t196 = (v7855 + v7884)
  t197 = (v7862 - v7884)
  t198 = (v8130 + v7880)
  t199 = (v8152 + v8144)
  t200 = (v8174 + v8166)
  t201 = (v8188 + v8196)
  t202 = (v7874 + v8089)
  t203 = (v8250 + v8242)
  t204 = (v8252 + v7366)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v3329)
  t290 = extract<55:48>(v3329)
  t291 = extract<47:40>(v3329)
  t292 = extract<39:32>(v3329)
  t293 = extract<31:24>(v3329)
  t294 = extract<23:16>(v3329)
  t295 = extract<15:8>(v3329)
  t296 = extract<63:56>(v3350)
  t297 = extract<55:48>(v3350)
  t298 = extract<47:40>(v3350)
  t299 = extract<39:32>(v3350)
  t300 = extract<31:24>(v3350)
  t301 = extract<23:16>(v3350)
  t302 = extract<15:8>(v3350)
  t303 = extract<63:56>(v4347)
  t304 = extract<55:48>(v4347)
  t305 = extract<47:40>(v4347)
  t306 = extract<39:32>(v4347)
  t307 = extract<31:24>(v4347)
  t308 = extract<23:16>(v4347)
  t309 = extract<15:8>(v4347)
  t310 = extract<63:56>(v4661)
  t311 = extract<55:48>(v4661)
  t312 = extract<47:40>(v4661)
  t313 = extract<39:32>(v4661)
  t314 = extract<31:24>(v4661)
  t315 = extract<23:16>(v4661)
  t316 = extract<15:8>(v4661)
  t317 = extract<63:56>(v4687)
  t318 = extract<55:48>(v4687)
  t319 = extract<47:40>(v4687)
  t320 = extract<39:32>(v4687)
  t321 = extract<31:24>(v4687)
  t322 = extract<23:16>(v4687)
  t323 = extract<15:8>(v4687)
  t324 = extract<63:56>(v4702)
  t325 = extract<55:48>(v4702)
  t326 = extract<47:40>(v4702)
  t327 = extract<39:32>(v4702)
  t328 = extract<31:24>(v4702)
  t329 = extract<23:16>(v4702)
  t330 = extract<15:8>(v4702)
  t331 = extract<63:56>(v4715)
  t332 = extract<55:48>(v4715)
  t333 = extract<47:40>(v4715)
  t334 = extract<39:32>(v4715)
  t335 = extract<31:24>(v4715)
  t336 = extract<23:16>(v4715)
  t337 = extract<15:8>(v4715)
  t338 = extract<63:56>(v4728)
  t339 = extract<55:48>(v4728)
  t340 = extract<47:40>(v4728)
  t341 = extract<39:32>(v4728)
  t342 = extract<31:24>(v4728)
  t343 = extract<23:16>(v4728)
  t344 = extract<15:8>(v4728)
  t345 = extract<63:56>(v4741)
  t346 = extract<55:48>(v4741)
  t347 = extract<47:40>(v4741)
  t348 = extract<39:32>(v4741)
  t349 = extract<31:24>(v4741)
  t350 = extract<23:16>(v4741)
  t351 = extract<15:8>(v4741)
  t352 = (v4782 - v4789)
  t353 = (extract<31:0>(v4808) & extract<31:0>(v4595))
  t354 = extract<63:56>(v4853)
  t355 = extract<55:48>(v4853)
  t356 = extract<47:40>(v4853)
  t357 = extract<39:32>(v4853)
  t358 = extract<31:24>(v4852)
  t359 = extract<23:16>(v4852)
  t360 = extract<15:8>(v4852)
  t361 = extract<63:56>(v4888)
  t362 = extract<55:48>(v4888)
  t363 = extract<47:40>(v4888)
  t364 = extract<39:32>(v4888)
  t365 = extract<31:24>(v4888)
  t366 = extract<23:16>(v4888)
  t367 = extract<15:8>(v4888)
  t368 = ((v5170 == 0) ? 0x1 : 0x0)
  t369 = extract<63:56>(v5537)
  t370 = extract<55:48>(v5537)
  t371 = extract<47:40>(v5537)
  t372 = extract<39:32>(v5537)
  t373 = extract<31:24>(v5537)
  t374 = extract<23:16>(v5537)
  t375 = extract<15:8>(v5537)
  t376 = extract<63:56>(v6451)
  t377 = extract<55:48>(v6451)
  t378 = extract<47:40>(v6451)
  t379 = extract<39:32>(v6451)
  t380 = extract<31:24>(v6451)
  t381 = extract<23:16>(v6451)
  t382 = extract<15:8>(v6451)
  t383 = extract<63:56>(v6673)
  t384 = extract<55:48>(v6673)
  t385 = extract<47:40>(v6673)
  t386 = extract<39:32>(v6673)
  t387 = extract<63:56>(v6781)
  t388 = extract<55:48>(v6781)
  t389 = extract<47:40>(v6781)
  t390 = extract<39:32>(v6781)
  t391 = extract<31:24>(v6781)
  t392 = extract<23:16>(v6781)
  t393 = extract<15:8>(v6781)
  t394 = (0xfbe4aa24 | extract<31:0>(v6802))
  t395 = extract<31:0>((v6149 + v6802))
  t396 = (v6812 - v6804)
  t397 = ((((v5170 == 0) ? 0x1 : 0x0) | 0x1) & 0x75)
  t398 = zext<?>(v6865)
  t399 = extract<63:56>(v6869)
  t400 = extract<55:48>(v6869)
  t401 = extract<47:40>(v6869)
  t402 = extract<39:32>(v6869)
  t403 = extract<31:24>(v6866)
  t404 = extract<23:16>(v6866)
  t405 = extract<15:8>(v6866)
  t406 = extract<63:56>(v6891)
  t407 = extract<55:48>(v6891)
  t408 = extract<47:40>(v6891)
  t409 = extract<39:32>(v6891)
  t410 = extract<31:24>(v6891)
  t411 = extract<23:16>(v6891)
  t412 = extract<15:8>(v6891)
  t413 = (v6812 & 0x7fffffff)
  t414 = (v6817 & 0x7fffffff)
  t415 = extract<31:0>((v6939 + v6957))
  t416 = (0x2ba822cf | extract<31:0>(v6957))
  t417 = (0x7be4aa24 - v6921)
  t418 = (v6929 - v6921)
  t419 = (v6964 + extract<31:0>(v6990))
  t420 = (v7009 & 0x7fffffff)
  t421 = (v7009 - v6967)
  t422 = (v7028 - extract<31:0>(v7007))
  t423 = (0x7fffffff & v7037)
  t424 = (0x2ba822cf - v7020)
  t425 = (extract<31:0>(v6957) + extract<31:0>(v6990))
  t426 = (v7105 & 0x7fffffff)
  t427 = (v7046 - v7020)
  t428 = (v6967 + extract<31:0>(v7007))
  t429 = -(v7147)
  t430 = (v7156 & 0x7fffffff)
  t431 = (((0x2 + extract<7:0>(v7070)) + (((((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0) & ((v7119 == 1) ? 0x1 : 0x0)) | (((~(v7097) & ~(v7101)) == 1) ? 0x1 : 0x0))) - ((((((~(v7001) & ~(v7005)) == 1) ? 0x1 : 0x0) & ((v7170 == 1) ? 0x1 : 0x0)) | (((~(v7139) & ~(v7143)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v7070))))
  t432 = zext<?>(v7229)
  t433 = extract<63:56>(v7366)
  t434 = extract<55:48>(v7366)
  t435 = extract<47:40>(v7366)
  t436 = extract<39:32>(v7366)
  t437 = extract<31:24>(v7366)
  t438 = extract<23:16>(v7366)
  t439 = extract<15:8>(v7366)
  t440 = extract<63:56>(v6634)
  t441 = extract<55:48>(v6634)
  t442 = extract<47:40>(v6634)
  t443 = extract<39:32>(v6634)
  t444 = extract<31:24>(v6634)
  t445 = extract<23:16>(v6634)
  t446 = extract<15:8>(v6634)
  t447 = extract<63:56>(v7403)
  t448 = extract<55:48>(v7403)
  t449 = extract<47:40>(v7403)
  t450 = extract<39:32>(v7403)
  t451 = extract<31:24>(v7403)
  t452 = extract<23:16>(v7403)
  t453 = extract<15:8>(v7403)
  t454 = extract<63:56>(v7416)
  t455 = extract<55:48>(v7416)
  t456 = extract<47:40>(v7416)
  t457 = extract<39:32>(v7416)
  t458 = extract<31:24>(v7416)
  t459 = extract<23:16>(v7416)
  t460 = extract<15:8>(v7416)
  t461 = extract<63:56>(v7315)
  t462 = extract<55:48>(v7315)
  t463 = extract<47:40>(v7315)
  t464 = extract<39:32>(v7315)
  t465 = extract<31:24>(v7315)
  t466 = extract<23:16>(v7315)
  t467 = extract<15:8>(v7315)
  t468 = extract<63:56>(v7469)
  t469 = extract<55:48>(v7469)
  t470 = extract<47:40>(v7469)
  t471 = extract<39:32>(v7469)
  t472 = extract<31:24>(v7469)
  t473 = extract<23:16>(v7469)
  t474 = extract<15:8>(v7469)
  t475 = extract<63:56>(v7502)
  t476 = extract<55:48>(v7502)
  t477 = extract<47:40>(v7502)
  t478 = extract<39:32>(v7502)
  t479 = extract<31:24>(v7502)
  t480 = extract<23:16>(v7502)
  t481 = extract<15:8>(v7502)
  t482 = extract<63:56>(v7580)
  t483 = extract<55:48>(v7580)
  t484 = extract<47:40>(v7580)
  t485 = extract<39:32>(v7580)
  t486 = extract<31:24>(v7580)
  t487 = extract<23:16>(v7580)
  t488 = extract<15:8>(v7580)
  t489 = extract<63:56>(v7704)
  t490 = extract<55:48>(v7704)
  t491 = extract<47:40>(v7704)
  t492 = extract<39:32>(v7704)
  t493 = extract<31:24>(v7704)
  t494 = extract<23:16>(v7704)
  t495 = extract<15:8>(v7704)
  t496 = extract<63:56>(v7727)
  t497 = extract<55:48>(v7727)
  t498 = extract<47:40>(v7727)
  t499 = extract<39:32>(v7727)
  t500 = extract<31:24>(v7727)
  t501 = extract<23:16>(v7727)
  t502 = extract<15:8>(v7727)
  t503 = extract<63:56>(v7762)
  t504 = extract<55:48>(v7762)
  t505 = extract<47:40>(v7762)
  t506 = extract<39:32>(v7762)
  t507 = extract<31:24>(v7762)
  t508 = extract<23:16>(v7762)
  t509 = extract<15:8>(v7762)
  t510 = extract<63:56>(v7797)
  t511 = extract<55:48>(v7797)
  t512 = extract<47:40>(v7797)
  t513 = extract<39:32>(v7797)
  t514 = extract<31:24>(v7797)
  t515 = extract<23:16>(v7797)
  t516 = extract<15:8>(v7797)
  t517 = extract<63:56>(v7950)
  t518 = extract<55:48>(v7950)
  t519 = extract<47:40>(v7950)
  t520 = extract<39:32>(v7950)
  t521 = extract<31:24>(v7950)
  t522 = extract<23:16>(v7950)
  t523 = extract<15:8>(v7950)
  t524 = extract<7:0>(v8326)
  t525 = (0x2 * extract<7:0>(v8326))
  t526 = (0x3 * extract<7:0>(v8326))
  t527 = (0x4 * extract<7:0>(v8326))
  t528 = (0x5 * extract<7:0>(v8326))
  t529 = (0x6 * extract<7:0>(v8326))
  t530 = (0x7 * extract<7:0>(v8326))
  t531 = (0x8 * extract<7:0>(v8326))
  t532 = (0x9 * extract<7:0>(v8326))
  t533 = (0xa * extract<7:0>(v8326))
  t534 = (0xb * extract<7:0>(v8326))
  t535 = (0xc * extract<7:0>(v8326))
  t536 = (0xd * extract<7:0>(v8326))
  t537 = (0xe * extract<7:0>(v8326))
  t538 = (0xf * extract<7:0>(v8326))
  t539 = (0x10 * extract<7:0>(v8326))
  t540 = (0x11 * extract<7:0>(v8326))
  t541 = (0x12 * extract<7:0>(v8326))
  t542 = (0x13 * extract<7:0>(v8326))
  t543 = (0x14 * extract<7:0>(v8326))
  t544 = (0x15 * extract<7:0>(v8326))
  t545 = (0x16 * extract<7:0>(v8326))
  t546 = (0x17 * extract<7:0>(v8326))
  t547 = (0x18 * extract<7:0>(v8326))
  t548 = (0x19 * extract<7:0>(v8326))
  t549 = (0x1a * extract<7:0>(v8326))
  t550 = (0x1b * extract<7:0>(v8326))
  t551 = (0x1c * extract<7:0>(v8326))
  t552 = (0x1d * extract<7:0>(v8326))
  t553 = (0x1e * extract<7:0>(v8326))
  t554 = (0x1f * extract<7:0>(v8326))
  t555 = (0x20 * extract<7:0>(v8326))
  t556 = (0x21 * extract<7:0>(v8326))
  t557 = (0x22 * extract<7:0>(v8326))
  t558 = (0x23 * extract<7:0>(v8326))
  t559 = (0x24 * extract<7:0>(v8326))
  t560 = (0x25 * extract<7:0>(v8326))
  t561 = (0x26 * extract<7:0>(v8326))
  t562 = (0x27 * extract<7:0>(v8326))
  t563 = (0x28 * extract<7:0>(v8326))
  t564 = (0x29 * extract<7:0>(v8326))
  t565 = (0x2a * extract<7:0>(v8326))
  t566 = (0x2b * extract<7:0>(v8326))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a2dca7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141757900: mov rbp, rsp
    rbp = v2770;

    // 0x14175790a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141757912: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14175792e: mov rax, rdx
    rax = v2805;

    // 0x141757934: mov rsi, rax
    rsi = v2809;

    // 0x14175795b: mov r10, r9
    r10 = v2854;

    // 0x141757972: mov r14, r9
    r14 = v2875;

    // 0x141757982: setb bl
    rbx = t1;

    // 0x141757988: or bl, r10b
    rbx = t1;

    // 0x14175798e: imul r8, rsi
    r8 = v2829;

    // 0x1417579c7: mov r8, rax
    r8 = v2809;

    // 0x1417579da: imul r9, rsi
    r9 = v2986;

    // 0x1417579f5: mov r8, rax
    r8 = v2809;

    // 0x141757a08: imul r9, rsi
    r9 = v3046;

    // 0x141757a23: mov r8, rax
    r8 = v2809;

    // 0x141757a36: imul r9, rsi
    r9 = v3106;

    // 0x141757a51: mov r8, rax
    r8 = v2809;

    // 0x141757a64: imul r9, rsi
    r9 = v3166;

    // 0x141757a7f: mov r8, rax
    r8 = v2809;

    // 0x141757a92: imul r9, rsi
    r9 = v3226;

    // 0x141757aad: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141757ad7: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141757adc: add rsi, r11
    rsi = t2;

    // 0x141757ae6: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141757aee: add rsi, r11
    rsi = t3;

    // 0x141757b2d: mov rsi, r8
    rsi = v3274;

    // 0x141757b7d: sub rdx, r8
    rdx = v3502;

    // 0x141757b91: add r15, r8
    r15 = v3489;

    // 0x141757bc5: sub rdx, rsi
    rdx = v3576;

    // 0x141757bdd: add rdi, rsi
    rdi = v3584;

    // 0x141757bf1: sub rax, rcx
    rax = v3465;

    // 0x141757c01: add rbx, rcx
    rbx = v3473;

    // 0x141757c08: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141757c10: mov rsi, rax
    rsi = v3673;

    // 0x141757c13: mov r9, rax
    r9 = v3673;

    // 0x141757c2b: mov rax, rsi
    rax = v3690;

    // 0x141757c31: mov rcx, rax
    rcx = v3701;

    // 0x141757c34: add rbx, r8
    rbx = v3661;

    // 0x141757c40: lea rax, [r15 + rbp]
    rax = v2782;

    // 0x141757c60: lea rax, [rdi + rbp]
    rax = v2782;

    // 0x141757c93: add rax, rcx
    rax = v3706;

    // 0x141757cbf: mov r10, rax
    r10 = v3854;

    // 0x141757cc6: mov r8, rax
    r8 = v3854;

    // 0x141757cea: mov rdi, r12
    rdi = v2673;

    // 0x141757d0f: mov r15, rax
    r15 = v3854;

    // 0x141757d95: mov r14, rdx
    r14 = v4231;

    // 0x141757d9f: mov rcx, qword ptr [rdi + 0x158]
    rcx = v2059;

    // 0x141757da6: mov r15, rdi
    r15 = v3998;

    // 0x141757db3: mov r8, rcx
    r8 = v4276;

    // 0x141757db6: mov r9, rcx
    r9 = v4276;

    // 0x141757db9: xor r8, rdx
    r8 = t4;

    // 0x141757dbc: imul r8, rdx
    r8 = t5;

    // 0x141757dc0: mov rcx, r8
    rcx = v4293;

    // 0x141757dc3: shr rcx, 0x3c
    rcx = t6;

    // 0x141757dc7: mov rsi, r8
    rsi = v4293;

    // 0x141757dca: shr rsi, 0x20
    rsi = t7;

    // 0x141757dce: shr rsi, cl
    rsi = t8;

    // 0x141757dde: xor rsi, r8
    rsi = t9;

    // 0x141757de1: imul rsi, rdx
    rsi = t10;

    // 0x141757def: mov r8, r9
    r8 = v4284;

    // 0x141757df2: mov rbx, r9
    rbx = v4284;

    // 0x141757df5: xor r8, rax
    r8 = t11;

    // 0x141757df8: imul r8, rax
    r8 = t12;

    // 0x141757dfc: mov rcx, r8
    rcx = v4356;

    // 0x141757dff: shr rcx, 0x3c
    rcx = t13;

    // 0x141757e03: mov rdx, r8
    rdx = v4356;

    // 0x141757e06: shr rdx, 0x20
    rdx = t14;

    // 0x141757e0a: shr rdx, cl
    rdx = t15;

    // 0x141757e0d: xor rdx, r8
    rdx = t16;

    // 0x141757e10: imul rdx, rax
    rdx = t17;

    // 0x141757e14: xor rsi, rdx
    rsi = t18;

    // 0x141757e21: mov r10, rbx
    r10 = v4347;

    // 0x141757e24: xor r10, r9
    r10 = t19;

    // 0x141757e27: imul r10, r9
    r10 = t20;

    // 0x141757e2b: mov rcx, r10
    rcx = v4414;

    // 0x141757e2e: shr rcx, 0x3c
    rcx = t21;

    // 0x141757e32: mov r8, r10
    r8 = v4414;

    // 0x141757e35: shr r8, 0x20
    r8 = t22;

    // 0x141757e39: shr r8, cl
    r8 = t23;

    // 0x141757e46: add rax, rsi
    rax = t24;

    // 0x141757e49: xor r8, r10
    r8 = t25;

    // 0x141757e4c: imul r8, r9
    r8 = t26;

    // 0x141757e50: xor r8, rdx
    r8 = t27;

    // 0x141757e5d: mov r9, rbx
    r9 = v4347;

    // 0x141757e67: xor r9, rsi
    r9 = t28;

    // 0x141757e6a: imul r9, rsi
    r9 = t29;

    // 0x141757e6e: mov rcx, r9
    rcx = v4493;

    // 0x141757e71: shr rcx, 0x3c
    rcx = t30;

    // 0x141757e75: mov r10, r9
    r10 = v4493;

    // 0x141757e78: shr r10, 0x20
    r10 = t31;

    // 0x141757e7c: shr r10, cl
    r10 = t32;

    // 0x141757e89: xor rcx, r8
    rcx = t33;

    // 0x141757e8c: xor r10, r9
    r10 = t34;

    // 0x141757e8f: imul r10, rsi
    r10 = t35;

    // 0x141757e93: xor r10, rdx
    r10 = t36;

    // 0x141757ea0: xor r8, r10
    r8 = t37;

    // 0x141757ea7: add rdi, r14
    rdi = v4263;

    // 0x141757eb3: or r8, rcx
    r8 = t38;

    // 0x141757eb6: sete sil
    rsi = t39;

    // 0x141757ec4: mov r9, rbx
    r9 = v4347;

    // 0x141757ec7: xor r9, r8
    r9 = t40;

    // 0x141757eca: imul r9, r8
    r9 = t41;

    // 0x141757ece: mov rcx, r9
    rcx = v4608;

    // 0x141757ed1: shr rcx, 0x3c
    rcx = t42;

    // 0x141757ed5: mov r10, r9
    r10 = v4608;

    // 0x141757ed8: shr r10, 0x20
    r10 = t43;

    // 0x141757edc: shr r10, cl
    r10 = t44;

    // 0x141757ee6: mov rbx, qword ptr [r15]
    rbx = v2710;

    // 0x141757ef0: mov rdi, qword ptr [r15 + 0x30]
    rdi = v2050;

    // 0x141757f06: mov rdi, qword ptr [r15 + 0x50]
    rdi = v2054;

    // 0x141757f11: mov r14, qword ptr [r15 + 0x88]
    r14 = v2058;

    // 0x141757f18: mov rbx, qword ptr [r15 + 0xe8]
    rbx = v2051;

    // 0x141757f26: mov rbx, qword ptr [r15 + 0xf8]
    rbx = v2053;

    // 0x141757f34: mov rdi, qword ptr [r15 + 0x150]
    rdi = v2403;

    // 0x141757f42: mov rbx, qword ptr [r15 + 0x170]
    rbx = v2049;

    // 0x141757f5a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2916;

    // 0x141757f5e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2946;

    // 0x141757f66: xor r10, r9
    r10 = t45;

    // 0x141757f69: imul r10, r8
    r10 = t46;

    // 0x141757f6d: xor r10, rdx
    r10 = t47;

    // 0x141757f7f: sete dl
    rdx = t48;

    // 0x141757f82: mov r10, rdx
    r10 = v4806;

    // 0x141757f8f: mov r9, r14
    r9 = v4700;

    // 0x141757f92: mov r8, r14
    r8 = v4700;

    // 0x141757f95: xor r8, rdi
    r8 = t49;

    // 0x141757f98: imul r8, rdi
    r8 = t50;

    // 0x141757f9c: mov rcx, r8
    rcx = v4823;

    // 0x141757f9f: shr rcx, 0x3c
    rcx = t51;

    // 0x141757fa3: mov rdx, r8
    rdx = v4823;

    // 0x141757fa6: shr rdx, 0x20
    rdx = t52;

    // 0x141757faa: shr rdx, cl
    rdx = t53;

    // 0x141757fad: and r10d, esi
    r10 = t54;

    // 0x141757fb0: mov r14, r10
    r14 = v4853;

    // 0x141757fba: xor rdx, r8
    rdx = t55;

    // 0x141757fbd: imul rdx, rdi
    rdx = t56;

    // 0x141757fcb: mov rdi, r9
    rdi = v4812;

    // 0x141757fce: mov r10, r9
    r10 = v4812;

    // 0x141757fd1: xor rdi, rsi
    rdi = t57;

    // 0x141757fd4: imul rdi, rsi
    rdi = t58;

    // 0x141757fd8: mov rcx, rdi
    rcx = v4897;

    // 0x141757fdb: shr rcx, 0x3c
    rcx = t59;

    // 0x141757fdf: mov r8, rdi
    r8 = v4897;

    // 0x141757fe2: shr r8, 0x20
    r8 = t60;

    // 0x141757fe6: shr r8, cl
    r8 = t61;

    // 0x141757fe9: xor r8, rdi
    r8 = t62;

    // 0x141757fec: imul r8, rsi
    r8 = t63;

    // 0x141757ff0: xor r8, rdx
    r8 = t64;

    // 0x141757ffd: xor rsi, r8
    rsi = t65;

    // 0x14175800a: xor r9, r8
    r9 = t66;

    // 0x14175800d: imul r9, r8
    r9 = t67;

    // 0x141758011: mov rcx, r9
    rcx = v4962;

    // 0x141758014: shr rcx, 0x3c
    rcx = t68;

    // 0x141758018: mov rdi, r9
    rdi = v4962;

    // 0x14175801b: shr rdi, 0x20
    rdi = t69;

    // 0x14175801f: shr rdi, cl
    rdi = t70;

    // 0x141758022: xor rdi, r9
    rdi = t71;

    // 0x141758025: imul rdi, r8
    rdi = t72;

    // 0x141758029: xor rdi, rdx
    rdi = t73;

    // 0x141758036: mov r9, r10
    r9 = v4888;

    // 0x141758039: mov rbx, r10
    rbx = v4888;

    // 0x141758043: xor r9, r8
    r9 = t74;

    // 0x141758046: imul r9, r8
    r9 = t75;

    // 0x14175804a: mov rcx, r9
    rcx = v5033;

    // 0x14175804d: shr rcx, 0x3c
    rcx = t76;

    // 0x141758051: mov r10, r9
    r10 = v5033;

    // 0x141758054: shr r10, 0x20
    r10 = t77;

    // 0x141758058: shr r10, cl
    r10 = t78;

    // 0x141758065: xor rcx, rdi
    rcx = t79;

    // 0x141758068: or rcx, rsi
    rcx = t80;

    // 0x14175806b: xor r10, r9
    r10 = t81;

    // 0x14175806e: imul r10, r8
    r10 = t82;

    // 0x141758072: xor r10, rdx
    r10 = t83;

    // 0x14175807f: xor rdi, r10
    rdi = t84;

    // 0x141758082: imul rax, r14
    rax = t85;

    // 0x141758094: mov r8, rsi
    r8 = v5122;

    // 0x1417580a8: sub rsi, rax
    rsi = t86;

    // 0x1417580b2: or rdi, rcx
    rdi = t87;

    // 0x1417580b5: sete r8b
    r8 = t88;

    // 0x1417580b9: mov r10, r8
    r10 = v5172;

    // 0x1417580ca: mov r8, rbx
    r8 = v5013;

    // 0x1417580cd: xor r8, rdi
    r8 = t89;

    // 0x1417580d0: imul r8, rdi
    r8 = t90;

    // 0x1417580d4: mov rcx, r8
    rcx = v5191;

    // 0x1417580d7: shr rcx, 0x3c
    rcx = t91;

    // 0x1417580db: mov r9, r8
    r9 = v5191;

    // 0x1417580de: shr r9, 0x20
    r9 = t92;

    // 0x1417580e2: shr r9, cl
    r9 = t93;

    // 0x1417580ef: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3006;

    // 0x1417580f3: mov rcx, qword ptr [rcx + rbx]
    rcx = v4758;

    // 0x1417580fe: xor r9, r8
    r9 = t94;

    // 0x141758101: imul r9, rdi
    r9 = t95;

    // 0x141758105: xor r9, rdx
    r9 = t96;

    // 0x141758108: add rsi, rax
    rsi = v5105;

    // 0x14175810b: sub r9, rsi
    r9 = t97;

    // 0x141758118: add rax, r9
    rax = t98;

    // 0x14175811f: add rax, rsi
    rax = v5262;

    // 0x141758122: mov r10, rax
    r10 = v5292;

    // 0x14175812f: mov r8, rcx
    r8 = v5224;

    // 0x141758132: mov rsi, rcx
    rsi = v5224;

    // 0x14175813c: mov rcx, rsi
    rcx = v5315;

    // 0x141758143: mov rax, rsi
    rax = v5315;

    // 0x14175815a: mov r9, r8
    r9 = v5304;

    // 0x141758164: mov rcx, r9
    rcx = v5362;

    // 0x14175816b: mov rsi, r9
    rsi = v5362;

    // 0x14175818d: mov rdi, r8
    rdi = v5304;

    // 0x141758197: mov rcx, rdi
    rcx = v5424;

    // 0x14175819e: mov r9, rdi
    r9 = v5424;

    // 0x1417581a5: shr r9, cl
    r9 = v5439;

    // 0x1417581b5: mov rsi, rcx
    rsi = v5455;

    // 0x1417581e7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2877;

    // 0x1417581f7: mov r9, r10
    r9 = v5300;

    // 0x1417581fa: sub rdi, r10
    rdi = t99;

    // 0x14175820b: mov r14, rdi
    r14 = v5560;

    // 0x14175820e: mov rcx, rsi
    rcx = v5462;

    // 0x141758221: mov rdi, r8
    rdi = v5304;

    // 0x141758224: mov r11, r8
    r11 = v5304;

    // 0x141758235: mov rcx, rdi
    rcx = v5601;

    // 0x14175823c: mov r10, rdi
    r10 = v5601;

    // 0x14175826b: mov r8, rcx
    r8 = v5682;

    // 0x141758278: mov rdi, r11
    rdi = v5581;

    // 0x141758282: mov rcx, rdi
    rcx = v5697;

    // 0x141758289: mov r10, rdi
    r10 = v5697;

    // 0x141758290: shr r10, cl
    r10 = v5712;

    // 0x1417582ae: mov rax, r10
    rax = v5757;

    // 0x1417582b1: sub rax, r9
    rax = t100;

    // 0x1417582b4: mov r15, r9
    r15 = v5537;

    // 0x1417582be: sub rax, r14
    rax = v5777;

    // 0x1417582d2: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3673;

    // 0x1417582d9: mov r10, r11
    r10 = v5819;

    // 0x1417582dc: xor r10, rdi
    r10 = v5817;

    // 0x1417582e3: mov rcx, r10
    rcx = v5830;

    // 0x1417582ea: mov rdx, r10
    rdx = v5830;

    // 0x1417582fe: add rsi, rax
    rsi = t101;

    // 0x141758312: mov r10, r11
    r10 = v5819;

    // 0x141758315: xor r10, rdi
    r10 = v5880;

    // 0x14175831c: mov rcx, r10
    rcx = v5891;

    // 0x141758323: mov rax, r10
    rax = v5891;

    // 0x141758341: mov r10, r11
    r10 = v5819;

    // 0x141758344: mov r9, r11
    r9 = v5819;

    // 0x141758347: xor r10, rdi
    r10 = v5938;

    // 0x14175834e: mov rcx, r10
    rcx = v5951;

    // 0x141758355: mov r11, r10
    r11 = v5951;

    // 0x141758383: mov rdx, rsi
    rdx = v5861;

    // 0x141758394: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2856;

    // 0x1417583a2: add r8, r15
    r8 = v5785;

    // 0x1417583af: sub rdx, r8
    rdx = t102;

    // 0x1417583cb: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3066;

    // 0x1417583cf: mov rcx, qword ptr [rcx + rdi]
    rcx = v4758;

    // 0x1417583e4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3126;

    // 0x1417583e8: mov rcx, qword ptr [rcx + rdi]
    rcx = v4758;

    // 0x1417583fd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3186;

    // 0x141758401: mov r12, qword ptr [rcx + rdi]
    r12 = v4758;

    // 0x14175840f: mov r10, qword ptr [rbp - 0x68]
    r10 = v3246;

    // 0x141758413: mov rcx, qword ptr [rcx + r10]
    rcx = v4758;

    // 0x14175841b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3741;

    // 0x14175841f: mov r10, qword ptr [rbp - 0x48]
    r10 = v3779;

    // 0x141758423: mov r14, qword ptr [r10 + rcx]
    r14 = v4758;

    // 0x141758427: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3796;

    // 0x14175842b: mov r10, qword ptr [rbp - 0x40]
    r10 = v3839;

    // 0x14175842f: mov rcx, qword ptr [r10 + rcx]
    rcx = v4758;

    // 0x141758444: mov r11, r9
    r11 = v5942;

    // 0x141758447: mov rdi, r9
    rdi = v5942;

    // 0x14175844a: xor r11, r10
    r11 = v6170;

    // 0x141758451: mov rcx, r11
    rcx = v6183;

    // 0x141758458: mov r15, r11
    r15 = v6183;

    // 0x14175846c: mov r13, qword ptr [rbp - 0x60]
    r13 = v3708;

    // 0x141758470: mov r9, qword ptr [rbp - 0x110]
    r9 = v4562;

    // 0x1417584a3: mov rbx, rsi
    rbx = v6270;

    // 0x1417584b0: xor rdi, r10
    rdi = v6279;

    // 0x1417584b7: mov rcx, rdi
    rcx = v6288;

    // 0x1417584be: mov rsi, rdi
    rsi = v6288;

    // 0x1417584d6: mov rax, rsi
    rax = v6328;

    // 0x1417584d9: sub rax, qword ptr [rbp - 0xe8]
    rax = t103;

    // 0x1417584e0: sub rax, qword ptr [rbp - 0xf0]
    rax = v6348;

    // 0x1417584e7: sub rax, qword ptr [rbp - 0xf8]
    rax = v6356;

    // 0x1417584ee: sub rax, rdx
    rax = v6364;

    // 0x1417584fb: add rsi, rax
    rsi = t104;

    // 0x1417584fe: add r8, qword ptr [rbp - 0xd0]
    r8 = t105;

    // 0x141758505: add r8, rdx
    r8 = v6390;

    // 0x141758508: mov rdx, r8
    rdx = v6398;

    // 0x141758513: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2794;

    // 0x141758523: mov rax, r14
    rax = v6149;

    // 0x141758529: add rdx, rsi
    rdx = v6406;

    // 0x141758545: mov rdi, rcx
    rdi = v6480;

    // 0x14175854f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4853;

    // 0x141758556: mov r13, rdx
    r13 = v6501;

    // 0x141758559: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3329;

    // 0x141758560: imul r13, rcx
    r13 = t106;

    // 0x141758564: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5226;

    // 0x141758568: or rsi, qword ptr [rbp - 0x38]
    rsi = v5126;

    // 0x14175856c: sub rax, r13
    rax = t107;

    // 0x141758573: mov r10, rsi
    r10 = v6513;

    // 0x14175857a: sub rcx, r13
    rcx = t108;

    // 0x14175857d: sub rcx, rax
    rcx = v6545;

    // 0x141758580: add r13, rdi
    r13 = t109;

    // 0x141758583: add r13, rax
    r13 = v6561;

    // 0x141758586: mov rax, rbx
    rax = v6277;

    // 0x141758589: or rax, qword ptr [rbp - 0x20]
    rax = v6064;

    // 0x14175858d: mov r11, rax
    r11 = v6579;

    // 0x141758590: mov rbx, rax
    rbx = v6579;

    // 0x141758597: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5547;

    // 0x14175859e: or r11, r9
    r11 = v6601;

    // 0x1417585a1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5728;

    // 0x1417585a5: or r11, rsi
    r11 = v6610;

    // 0x1417585b3: add r13, rcx
    r13 = v6569;

    // 0x1417585c3: mov r8, qword ptr [rbp - 0x138]
    r8 = v4674;

    // 0x1417585da: mov rdi, r10
    rdi = v6532;

    // 0x1417585dd: or rdi, rdx
    rdi = v6501;

    // 0x1417585e4: mov rdx, rdi
    rdx = v6673;

    // 0x1417585e7: imul rdx, r8
    rdx = t110;

    // 0x1417585eb: add rax, rdx
    rax = t111;

    // 0x1417585ee: sub r12, rax
    r12 = t112;

    // 0x1417585f1: add r12, rcx
    r12 = t113;

    // 0x1417585f4: sub r8, rdx
    r8 = t114;

    // 0x1417585f7: or rsi, r9
    rsi = v6601;

    // 0x141758602: sub r8, r12
    r8 = v6721;

    // 0x141758605: add r12, rax
    r12 = v6697;

    // 0x141758612: add rax, r12
    rax = t115;

    // 0x141758619: add rax, r8
    rax = v6769;

    // 0x141758623: mov r12, qword ptr [rbp - 0x148]
    r12 = v4687;

    // 0x14175862a: or eax, r12d
    rax = t116;

    // 0x14175862d: lea r10d, [r14 + r12]
    r10 = t117;

    // 0x141758631: mov r8d, r10d
    r8 = t117;

    // 0x141758634: sub r10d, eax
    r10 = t118;

    // 0x141758637: mov al, byte ptr [rbp - 0x28]
    rax = t119;

    // 0x141758640: or al, cl
    rax = t120;

    // 0x141758642: mov dl, byte ptr [rbp - 1]
    rdx = t121;

    // 0x141758645: or dl, cl
    rdx = t122;

    // 0x141758647: and dl, al
    rdx = t123;

    // 0x141758649: mov rax, qword ptr [rbp - 0xc8]
    rax = v4728;

    // 0x141758650: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4661;

    // 0x141758657: sub rcx, rax
    rcx = t124;

    // 0x14175865a: movzx edx, dl
    rdx = t125;

    // 0x14175865d: or rdx, r11
    rdx = v6867;

    // 0x141758667: imul rcx, rdx
    rcx = t126;

    // 0x14175866b: add rcx, rax
    rcx = t127;

    // 0x14175867f: and r8d, esi
    r8 = t128;

    // 0x141758682: and r10d, esi
    r10 = t129;

    // 0x141758685: mov rdi, r14
    rdi = v6149;

    // 0x141758692: mov rcx, r12
    rcx = v6802;

    // 0x141758695: shr rcx, 0x1f
    rcx = t130;

    // 0x141758699: lea r9d, [rdi + rcx]
    r9 = t131;

    // 0x14175869d: or edi, ecx
    rdi = t132;

    // 0x1417586a4: seta dl
    rdx = t133;

    // 0x1417586ac: seta al
    rax = t134;

    // 0x1417586af: add r9d, edx
    r9 = t135;

    // 0x1417586b2: mov ebx, r9d
    rbx = t135;

    // 0x1417586b5: and ebx, esi
    rbx = t136;

    // 0x1417586b7: sub r9d, edi
    r9 = t137;

    // 0x1417586ba: sub r9d, eax
    r9 = t138;

    // 0x1417586bd: and esi, r9d
    rsi = t139;

    // 0x1417586c0: shl r9, 0x1f
    r9 = t140;

    // 0x1417586c4: or r10, r9
    r10 = t141;

    // 0x1417586c7: mov r9, r12
    r9 = v6802;

    // 0x1417586ca: shr r9, 0x3e
    r9 = t142;

    // 0x1417586ce: mov r8, r14
    r8 = v6149;

    // 0x1417586d8: or r11b, r9b
    r11 = t143;

    // 0x1417586de: seta r15b
    r15 = t144;

    // 0x1417586e2: add ecx, edx
    rcx = t145;

    // 0x1417586ea: sete cl
    rcx = t146;

    // 0x1417586ed: and dl, cl
    rdx = t147;

    // 0x1417586ef: or dl, r15b
    rdx = t148;

    // 0x1417586f4: seta cl
    rcx = t149;

    // 0x1417586f7: add edi, eax
    rdi = t150;

    // 0x1417586f9: neg edi
    rdi = t151;

    // 0x141758701: sete bl
    rbx = t152;

    // 0x141758704: add r8b, r9b
    r8 = t153;

    // 0x141758707: add r8b, dl
    r8 = t154;

    // 0x14175870a: and al, bl
    rax = t155;

    // 0x14175870c: or al, cl
    rax = t156;

    // 0x14175870e: add al, r11b
    rax = t157;

    // 0x141758711: sub r8b, al
    r8 = t158;

    // 0x14175871e: and rdi, r10
    rdi = t159;

    // 0x141758721: movzx eax, r8b
    rax = t160;

    // 0x141758725: shl rax, 0x3e
    rax = t161;

    // 0x141758729: or rdi, rax
    rdi = t162;

    // 0x14175872c: mov rax, rdi
    rax = v7240;

    // 0x14175872f: sub rax, r12
    rax = t163;

    // 0x141758732: mov r10, qword ptr [rbp - 0x18]
    r10 = v6513;

    // 0x14175873a: sub r14, r12
    r14 = t164;

    // 0x14175873d: sub r14, rax
    r14 = v7263;

    // 0x141758740: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6729;

    // 0x141758748: add r14, rax
    r14 = v7259;

    // 0x14175874b: add r12, r14
    r12 = v6802;

    // 0x141758751: mov r15, qword ptr [rbp - 0x40]
    r15 = v6579;

    // 0x141758759: add r14, r12
    r14 = v7293;

    // 0x14175875c: mov rax, qword ptr [rbp - 0x118]
    rax = v5664;

    // 0x14175876a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4888;

    // 0x141758771: mov r9, qword ptr [rbp - 0x100]
    r9 = v6109;

    // 0x141758778: sub rsi, r9
    rsi = t165;

    // 0x14175877b: mov bl, byte ptr [rbp - 2]
    rbx = t166;

    // 0x141758796: mov rax, qword ptr [rbp - 0x68]
    rax = v6451;

    // 0x14175879a: lea rax, [rcx + rax + 0x1f36b]
    rax = t167;

    // 0x1417587a6: mov r12, qword ptr [rbp - 0x160]
    r12 = v4278;

    // 0x1417587b6: mov rax, qword ptr [rbp - 0xa0]
    rax = v6891;

    // 0x1417587c2: mov rax, qword ptr [rbp - 0x50]
    rax = v6781;

    // 0x1417587db: or rcx, r15
    rcx = v7456;

    // 0x1417587de: imul rsi, rcx
    rsi = v7336;

    // 0x1417587e2: add rsi, r9
    rsi = t168;

    // 0x1417587ed: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4702;

    // 0x1417587f4: sub rsi, rdi
    rsi = t169;

    // 0x1417587f7: imul rsi, qword ptr [rbp - 0x98]
    rsi = t170;

    // 0x1417587ff: add rsi, rdi
    rsi = t171;

    // 0x14175880a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5547;

    // 0x141758811: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6064;

    // 0x141758815: or r9, rbx
    r9 = v7523;

    // 0x141758818: mov r13, qword ptr [rbp - 0x60]
    r13 = v6277;

    // 0x14175881c: or r9, r13
    r9 = v7532;

    // 0x14175881f: or r9, r10
    r9 = v7257;

    // 0x141758822: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4853;

    // 0x141758829: or r9, r14
    r9 = v7548;

    // 0x14175882c: or r9, qword ptr [rbp - 0x10]
    r9 = v7550;

    // 0x141758830: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3673;

    // 0x141758837: mov rdi, qword ptr [rbp - 0x178]
    rdi = v4231;

    // 0x141758841: imul rsi, r9
    rsi = t172;

    // 0x141758845: add rsi, rdi
    rsi = t173;

    // 0x14175885a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2794;

    // 0x141758864: mov r8, qword ptr [rbp - 0x170]
    r8 = v4715;

    // 0x14175886b: sub r8, rsi
    r8 = t174;

    // 0x141758878: add r8, rdi
    r8 = t175;

    // 0x14175887b: mov rax, qword ptr [rbp - 0x58]
    rax = v6673;

    // 0x14175887f: imul rax, r8
    rax = t176;

    // 0x141758883: add rsi, rax
    rsi = t177;

    // 0x141758886: mov r10, qword ptr [rbp - 0x70]
    r10 = v6132;

    // 0x14175888a: sub r10, rsi
    r10 = t178;

    // 0x14175888d: add r10, rdi
    r10 = t179;

    // 0x141758890: sub r8, rax
    r8 = t180;

    // 0x141758897: sub r8, r10
    r8 = v7662;

    // 0x14175889a: add r10, rsi
    r10 = v7636;

    // 0x1417588a7: add rsi, r10
    rsi = t181;

    // 0x1417588ae: add rsi, r8
    rsi = v7692;

    // 0x1417588b9: imul r9, qword ptr [rbp - 0x190]
    r9 = t182;

    // 0x1417588c1: add r9, qword ptr [rbp - 0x88]
    r9 = t183;

    // 0x1417588d0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4728;

    // 0x1417588d7: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5304;

    // 0x1417588de: sub rsi, rdi
    rsi = t184;

    // 0x1417588e1: imul rsi, rcx
    rsi = v7750;

    // 0x1417588e5: add rsi, rdi
    rsi = t185;

    // 0x1417588f0: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4347;

    // 0x1417588f7: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6092;

    // 0x1417588fe: sub rsi, rdi
    rsi = t186;

    // 0x141758901: imul rsi, rcx
    rsi = v7785;

    // 0x141758905: add rsi, rdi
    rsi = t187;

    // 0x14175891a: mov rcx, r11
    rcx = v7601;

    // 0x141758926: mov r11, qword ptr [rbp - 0x188]
    r11 = v4741;

    // 0x14175892d: mov rsi, r11
    rsi = v7842;

    // 0x141758930: and rsi, 0xffffffffffffff00
    rsi = t188;

    // 0x14175893b: or r8, rsi
    r8 = t189;

    // 0x14175893e: sub r11, r8
    r11 = t190;

    // 0x14175894b: mov r9, r14
    r9 = v7548;

    // 0x14175894e: imul rcx, r14
    rcx = t191;

    // 0x14175895c: imul rsi, r14
    rsi = t192;

    // 0x141758960: imul r9, r11
    r9 = t193;

    // 0x141758964: mov r14, qword ptr [rbp - 0x80]
    r14 = v6155;

    // 0x141758968: mov r10, r14
    r10 = v7888;

    // 0x14175896b: sub r10, r8
    r10 = t194;

    // 0x14175896e: sub r10, r9
    r10 = t195;

    // 0x141758976: add r8, r9
    r8 = t196;

    // 0x141758979: sub r11, r9
    r11 = t197;

    // 0x14175897c: add r8, r10
    r8 = v7912;

    // 0x14175897f: mov r9, r11
    r9 = v7920;

    // 0x141758982: sub r9, r10
    r9 = v7936;

    // 0x14175898d: add r9, r8
    r9 = v7928;

    // 0x141758998: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4648;

    // 0x14175899f: mov r8, r11
    r8 = v7969;

    // 0x1417589a2: mov r10, r14
    r10 = v7888;

    // 0x1417589bd: add r10, r9
    r10 = v7973;

    // 0x1417589c0: sub r8, r9
    r8 = v7997;

    // 0x1417589d4: add r9, r10
    r9 = v8005;

    // 0x141758a0a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3274;

    // 0x141758a11: mov r9, r11
    r9 = v7969;

    // 0x141758a24: add r8, rdi
    r8 = v8103;

    // 0x141758a39: add rdi, rsi
    rdi = t198;

    // 0x141758a41: sub rsi, rdi
    rsi = v7880;

    // 0x141758a4e: add r8, rsi
    r8 = t199;

    // 0x141758a56: sub rsi, r8
    rsi = v8144;

    // 0x141758a63: add r9, rsi
    r9 = t200;

    // 0x141758a6a: sub rsi, r9
    rsi = v8166;

    // 0x141758a77: add rsi, rax
    rsi = t201;

    // 0x141758a7e: add rcx, r10
    rcx = t202;

    // 0x141758a81: add rcx, rdi
    rcx = v8210;

    // 0x141758a84: add rcx, r8
    rcx = v8218;

    // 0x141758a87: add rcx, r9
    rcx = v8226;

    // 0x141758a8a: add rcx, rsi
    rcx = v8234;

    // 0x141758a97: add rdx, rcx
    rdx = t203;

    // 0x141758a9a: add rdx, qword ptr [rbp - 0x28]
    rdx = t204;

    // 0x141758aa5: pop rbp
    rbp = v2057;

    // 0x140437449: mov rsp, r12
    rsp = v7379;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6634;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7403;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7416;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7315;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7469;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7502;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7580;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7704;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7727;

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
    rbx = v7762;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7797;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7950;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140437459: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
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
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x1403bf8cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a2dcb8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a2dcc9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417578ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141757954: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x81acff4b7b0a8312;

    // 0x14175796b: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc30cb1c4e60028ba;

    // 0x14175797f: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc30cb1c4e60028b9;

    // 0x141757985: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141757998: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2916;

    // 0x1417579b6: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2946;

    // 0x1417579e4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3006;

    // 0x141757a12: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3066;

    // 0x141757a40: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3126;

    // 0x141757a6e: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3186;

    // 0x141757a9c: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3246;

    // 0x141757ab8: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3276;

    // 0x141757abc: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3274;

    // 0x141757ad0: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3308;

    // 0x141757adf: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t289;
    *(uint8_t*)0x7fff001feda6 = t290;
    *(uint8_t*)0x7fff001feda5 = t291;
    *(uint8_t*)0x7fff001feda4 = t292;
    *(uint8_t*)0x7fff001feda3 = t293;
    *(uint8_t*)0x7fff001feda2 = t294;
    *(uint8_t*)0x7fff001feda1 = t295;
    *(uint64_t*)0x7fff001feda0 = v3329;

    // 0x141757af1: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t296;
    *(uint8_t*)0x7fff001feca6 = t297;
    *(uint8_t*)0x7fff001feca5 = t298;
    *(uint8_t*)0x7fff001feca4 = t299;
    *(uint8_t*)0x7fff001feca3 = t300;
    *(uint8_t*)0x7fff001feca2 = t301;
    *(uint8_t*)0x7fff001feca1 = t302;
    *(uint64_t*)0x7fff001feca0 = v3350;

    // 0x141757b02: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xdd943dc9bb85554d;

    // 0x141757b19: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xdd943dc9bb85554e;

    // 0x141757bd5: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x141757c16: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3673;

    // 0x141757c37: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3708;

    // 0x141757c4a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3741;

    // 0x141757c51: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2856;

    // 0x141757c5c: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3779;

    // 0x141757c6a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3796;

    // 0x141757c8f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3839;

    // 0x141757cd7: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757ce1: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757d28: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757d39: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757d46: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757d98: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x3b;
    *(uint8_t*)0x7fff001fecbe = 0xf1;
    *(uint8_t*)0x7fff001fecbd = 0xe0;
    *(uint8_t*)0x7fff001fecbc = 0xa5;
    *(uint8_t*)0x7fff001fecbb = 0x1d;
    *(uint8_t*)0x7fff001fecba = 0x6d;
    *(uint8_t*)0x7fff001fecb9 = 0x27;
    *(uint64_t*)0x7fff001fecb8 = v4231;

    // 0x141757e60: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t303;
    *(uint8_t*)0x7fff001fecb6 = t304;
    *(uint8_t*)0x7fff001fecb5 = t305;
    *(uint8_t*)0x7fff001fecb4 = t306;
    *(uint8_t*)0x7fff001fecb3 = t307;
    *(uint8_t*)0x7fff001fecb2 = t308;
    *(uint8_t*)0x7fff001fecb1 = t309;
    *(uint64_t*)0x7fff001fecb0 = v4347;

    // 0x141757eaa: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x3b;
    *(uint8_t*)0x7fff001fed26 = 0xf1;
    *(uint8_t*)0x7fff001fed25 = 0xe0;
    *(uint8_t*)0x7fff001fed24 = 0xa5;
    *(uint8_t*)0x7fff001fed23 = 0x1d;
    *(uint8_t*)0x7fff001fed22 = 0x6d;
    *(uint8_t*)0x7fff001fed21 = 0x27;
    *(uint64_t*)0x7fff001fed20 = v4562;

    // 0x141757edf: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v4278;

    // 0x141757ee9: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xc1;
    *(uint8_t*)0x7fff001fed66 = 0xf5;
    *(uint8_t*)0x7fff001fed65 = 0x18;
    *(uint8_t*)0x7fff001fed64 = 0x3f;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0x94;
    *(uint8_t*)0x7fff001fed61 = 0x92;
    *(uint64_t*)0x7fff001fed60 = v4648;

    // 0x141757ef4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t310;
    *(uint8_t*)0x7fff001fed96 = t311;
    *(uint8_t*)0x7fff001fed95 = t312;
    *(uint8_t*)0x7fff001fed94 = t313;
    *(uint8_t*)0x7fff001fed93 = t314;
    *(uint8_t*)0x7fff001fed92 = t315;
    *(uint8_t*)0x7fff001fed91 = t316;
    *(uint64_t*)0x7fff001fed90 = v4661;

    // 0x141757eff: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v4674;

    // 0x141757f0a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t317;
    *(uint8_t*)0x7fff001fecee = t318;
    *(uint8_t*)0x7fff001feced = t319;
    *(uint8_t*)0x7fff001fecec = t320;
    *(uint8_t*)0x7fff001feceb = t321;
    *(uint8_t*)0x7fff001fecea = t322;
    *(uint8_t*)0x7fff001fece9 = t323;
    *(uint64_t*)0x7fff001fece8 = v4687;

    // 0x141757f1f: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t324;
    *(uint8_t*)0x7fff001fecce = t325;
    *(uint8_t*)0x7fff001feccd = t326;
    *(uint8_t*)0x7fff001feccc = t327;
    *(uint8_t*)0x7fff001feccb = t328;
    *(uint8_t*)0x7fff001fecca = t329;
    *(uint8_t*)0x7fff001fecc9 = t330;
    *(uint64_t*)0x7fff001fecc8 = v4702;

    // 0x141757f2d: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t331;
    *(uint8_t*)0x7fff001fecc6 = t332;
    *(uint8_t*)0x7fff001fecc5 = t333;
    *(uint8_t*)0x7fff001fecc4 = t334;
    *(uint8_t*)0x7fff001fecc3 = t335;
    *(uint8_t*)0x7fff001fecc2 = t336;
    *(uint8_t*)0x7fff001fecc1 = t337;
    *(uint64_t*)0x7fff001fecc0 = v4715;

    // 0x141757f3b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t338;
    *(uint8_t*)0x7fff001fed6e = t339;
    *(uint8_t*)0x7fff001fed6d = t340;
    *(uint8_t*)0x7fff001fed6c = t341;
    *(uint8_t*)0x7fff001fed6b = t342;
    *(uint8_t*)0x7fff001fed6a = t343;
    *(uint8_t*)0x7fff001fed69 = t344;
    *(uint64_t*)0x7fff001fed68 = v4728;

    // 0x141757f49: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = t345;
    *(uint8_t*)0x7fff001fecae = t346;
    *(uint8_t*)0x7fff001fecad = t347;
    *(uint8_t*)0x7fff001fecac = t348;
    *(uint8_t*)0x7fff001fecab = t349;
    *(uint8_t*)0x7fff001fecaa = t350;
    *(uint8_t*)0x7fff001feca9 = t351;
    *(uint64_t*)0x7fff001feca8 = v4741;

    // 0x141757f62: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001fed57 = 0x95;
    *(uint8_t*)0x7fff001fed56 = 0xd4;
    *(uint8_t*)0x7fff001fed55 = 0x11;
    *(uint8_t*)0x7fff001fed54 = 0x67;
    *(uint8_t*)0x7fff001fed53 = 0xfb;
    *(uint8_t*)0x7fff001fed52 = 0xe4;
    *(uint8_t*)0x7fff001fed51 = 0xaa;
    *(uint64_t*)0x7fff001fed50 = v4758;

    // 0x141757f7c: cmp r10, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x141757fad: and r10d, esi
    *(bytes<0>*)<sym> = t353;

    // 0x141757fb3: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t354;
    *(uint8_t*)0x7fff001fed7e = t355;
    *(uint8_t*)0x7fff001fed7d = t356;
    *(uint8_t*)0x7fff001fed7c = t357;
    *(uint8_t*)0x7fff001fed7b = t358;
    *(uint8_t*)0x7fff001fed7a = t359;
    *(uint8_t*)0x7fff001fed79 = t360;
    *(uint64_t*)0x7fff001fed78 = v4853;

    // 0x14175803c: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t361;
    *(uint8_t*)0x7fff001fecf6 = t362;
    *(uint8_t*)0x7fff001fecf5 = t363;
    *(uint8_t*)0x7fff001fecf4 = t364;
    *(uint8_t*)0x7fff001fecf3 = t365;
    *(uint8_t*)0x7fff001fecf2 = t366;
    *(uint8_t*)0x7fff001fecf1 = t367;
    *(uint64_t*)0x7fff001fecf0 = v4888;

    // 0x14175809a: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5126;

    // 0x1417580bc: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t368;
    *(uint8_t*)0x7fff001fee2f = t368;

    // 0x1417580fa: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5226;

    // 0x1417581b8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x3;
    *(uint8_t*)0x7fff001fed0e = 0x79;
    *(uint8_t*)0x7fff001fed0d = 0xf1;
    *(uint8_t*)0x7fff001fed0c = 0x7e;
    *(uint8_t*)0x7fff001fed0b = 0x4c;
    *(uint8_t*)0x7fff001fed0a = 0x8a;
    *(uint8_t*)0x7fff001fed09 = 0x10;
    *(uint64_t*)0x7fff001fed08 = v5455;

    // 0x1417581d6: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x8a;
    *(uint8_t*)0x7fff001fed16 = 0x6a;
    *(uint8_t*)0x7fff001fed15 = 0xd3;
    *(uint8_t*)0x7fff001fed14 = 0x50;
    *(uint8_t*)0x7fff001fed13 = 0x98;
    *(uint8_t*)0x7fff001fed12 = 0xee;
    *(uint8_t*)0x7fff001fed11 = 0xd;
    *(uint64_t*)0x7fff001fed10 = v5495;

    // 0x1417581e0: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x19;
    *(uint8_t*)0x7fff001fed8e = 0x88;
    *(uint8_t*)0x7fff001fed8d = 0x25;
    *(uint8_t*)0x7fff001fed8c = 0x97;
    *(uint8_t*)0x7fff001fed8b = 0xc7;
    *(uint8_t*)0x7fff001fed8a = 0xfe;
    *(uint8_t*)0x7fff001fed89 = 0x8e;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x141758200: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5547;

    // 0x141758227: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x95;
    *(uint8_t*)0x7fff001fed06 = 0xd4;
    *(uint8_t*)0x7fff001fed05 = 0x11;
    *(uint8_t*)0x7fff001fed04 = 0x67;
    *(uint8_t*)0x7fff001fed03 = 0xfb;
    *(uint8_t*)0x7fff001fed02 = 0xe4;
    *(uint8_t*)0x7fff001fed01 = 0xaa;
    *(uint64_t*)0x7fff001fed00 = v5304;

    // 0x141758261: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0x3f;
    *(uint8_t*)0x7fff001fed1d = 0x71;
    *(uint8_t*)0x7fff001fed1c = 0x99;
    *(uint8_t*)0x7fff001fed1b = 0x82;
    *(uint8_t*)0x7fff001fed1a = 0xa9;
    *(uint8_t*)0x7fff001fed19 = 0x4e;
    *(uint64_t*)0x7fff001fed18 = v5664;

    // 0x141758299: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5728;

    // 0x1417582a7: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x87;
    *(uint8_t*)0x7fff001fecde = 0x24;
    *(uint8_t*)0x7fff001fecdd = 0x54;
    *(uint8_t*)0x7fff001fecdc = 0x62;
    *(uint8_t*)0x7fff001fecdb = 0x6d;
    *(uint8_t*)0x7fff001fecda = 0xc7;
    *(uint8_t*)0x7fff001fecd9 = 0xdc;
    *(uint64_t*)0x7fff001fecd8 = v5757;

    // 0x1417582b7: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t369;
    *(uint8_t*)0x7fff001fed4e = t370;
    *(uint8_t*)0x7fff001fed4d = t371;
    *(uint8_t*)0x7fff001fed4c = t372;
    *(uint8_t*)0x7fff001fed4b = t373;
    *(uint8_t*)0x7fff001fed4a = t374;
    *(uint8_t*)0x7fff001fed49 = t375;
    *(uint64_t*)0x7fff001fed48 = v5537;

    // 0x1417582c1: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5564;

    // 0x14175838a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6018;

    // 0x1417583b6: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6064;

    // 0x1417583d3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x95;
    *(uint8_t*)0x7fff001fed2e = 0xd4;
    *(uint8_t*)0x7fff001fed2d = 0x11;
    *(uint8_t*)0x7fff001fed2c = 0x67;
    *(uint8_t*)0x7fff001fed2b = 0xfb;
    *(uint8_t*)0x7fff001fed2a = 0xe4;
    *(uint8_t*)0x7fff001fed29 = 0xaa;
    *(uint64_t*)0x7fff001fed28 = v6092;

    // 0x1417583ec: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x95;
    *(uint8_t*)0x7fff001fed36 = 0xd4;
    *(uint8_t*)0x7fff001fed35 = 0x11;
    *(uint8_t*)0x7fff001fed34 = 0x67;
    *(uint8_t*)0x7fff001fed33 = 0xfb;
    *(uint8_t*)0x7fff001fed32 = 0xe4;
    *(uint8_t*)0x7fff001fed31 = 0xaa;
    *(uint64_t*)0x7fff001fed30 = v6109;

    // 0x141758417: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x95;
    *(uint8_t*)0x7fff001fedc6 = 0xd4;
    *(uint8_t*)0x7fff001fedc5 = 0x11;
    *(uint8_t*)0x7fff001fedc4 = 0x67;
    *(uint8_t*)0x7fff001fedc3 = 0xfb;
    *(uint8_t*)0x7fff001fedc2 = 0xe4;
    *(uint8_t*)0x7fff001fedc1 = 0xaa;
    *(uint64_t*)0x7fff001fedc0 = v6132;

    // 0x141758433: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x95;
    *(uint8_t*)0x7fff001fedb6 = 0xd4;
    *(uint8_t*)0x7fff001fedb5 = 0x11;
    *(uint8_t*)0x7fff001fedb4 = 0x67;
    *(uint8_t*)0x7fff001fedb3 = 0xfb;
    *(uint8_t*)0x7fff001fedb2 = 0xe4;
    *(uint8_t*)0x7fff001fedb1 = 0xaa;
    *(uint64_t*)0x7fff001fedb0 = v6155;

    // 0x141758477: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001ff00f = 0x3b;
    *(uint8_t*)0x7fff001ff00e = 0xf1;
    *(uint8_t*)0x7fff001ff00d = 0xe0;
    *(uint8_t*)0x7fff001ff00c = 0xa5;
    *(uint8_t*)0x7fff001ff00b = 0x1d;
    *(uint8_t*)0x7fff001ff00a = 0x6d;
    *(uint8_t*)0x7fff001ff009 = 0x27;
    *(uint64_t*)0x7fff001ff008 = v6216;

    // 0x141758492: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x883fe23873c6a2d;

    // 0x1417584d2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x9f;
    *(uint8_t*)0x7fff001fedbe = 0x38;
    *(uint8_t*)0x7fff001fedbd = 0xa;
    *(uint8_t*)0x7fff001fedbc = 0x9f;
    *(uint8_t*)0x7fff001fedbb = 0xa4;
    *(uint8_t*)0x7fff001fedba = 0xa5;
    *(uint8_t*)0x7fff001fedb9 = 0x4e;
    *(uint64_t*)0x7fff001fedb8 = v6328;

    // 0x14175850b: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6277;

    // 0x14175852c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t376;
    *(uint8_t*)0x7fff001fedce = t377;
    *(uint8_t*)0x7fff001fedcd = t378;
    *(uint8_t*)0x7fff001fedcc = t379;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v6451;

    // 0x141758548: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0xc;
    *(uint8_t*)0x7fff001feda9 = 0x72;
    *(uint64_t*)0x7fff001feda8 = v6480;

    // 0x141758576: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6513;

    // 0x141758593: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6579;

    // 0x1417585ac: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6612;

    // 0x1417585e0: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t383;
    *(uint8_t*)0x7fff001fedde = t384;
    *(uint8_t*)0x7fff001feddd = t385;
    *(uint8_t*)0x7fff001feddc = t386;
    *(uint8_t*)0x7fff001feddb = t358;
    *(uint8_t*)0x7fff001fedda = t359;
    *(uint8_t*)0x7fff001fedd9 = t360;
    *(uint64_t*)0x7fff001fedd8 = v6673;

    // 0x1417585fa: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6729;

    // 0x14175861c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t387;
    *(uint8_t*)0x7fff001fede6 = t388;
    *(uint8_t*)0x7fff001fede5 = t389;
    *(uint8_t*)0x7fff001fede4 = t390;
    *(uint8_t*)0x7fff001fede3 = t391;
    *(uint8_t*)0x7fff001fede2 = t392;
    *(uint8_t*)0x7fff001fede1 = t393;
    *(uint64_t*)0x7fff001fede0 = v6781;

    // 0x14175862a: or eax, r12d
    *(bytes<0>*)<sym> = t394;

    // 0x14175862d: lea r10d, [r14 + r12]
    *(bytes<0>*)<sym> = t395;

    // 0x141758634: sub r10d, eax
    *(bytes<0>*)<sym> = t396;

    // 0x14175865a: movzx edx, dl
    *(bytes<0>*)<sym> = t397;
    *(bytes<0>*)<sym> = t398;

    // 0x141758660: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v6869;

    // 0x14175866e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t406;
    *(uint8_t*)0x7fff001fed96 = t407;
    *(uint8_t*)0x7fff001fed95 = t408;
    *(uint8_t*)0x7fff001fed94 = t409;
    *(uint8_t*)0x7fff001fed93 = t410;
    *(uint8_t*)0x7fff001fed92 = t411;
    *(uint8_t*)0x7fff001fed91 = t412;
    *(uint64_t*)0x7fff001fed90 = v6891;

    // 0x14175867f: and r8d, esi
    *(bytes<0>*)<sym> = t413;

    // 0x141758682: and r10d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x141758699: lea r9d, [rdi + rcx]
    *(bytes<0>*)<sym> = t415;

    // 0x14175869d: or edi, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x1417586a1: cmp eax, r8d
    *(bytes<0>*)<sym> = t417;

    // 0x1417586a9: cmp r10d, r8d
    *(bytes<0>*)<sym> = t418;

    // 0x1417586af: add r9d, edx
    *(bytes<0>*)<sym> = t419;

    // 0x1417586b5: and ebx, esi
    *(bytes<0>*)<sym> = t420;

    // 0x1417586b7: sub r9d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x1417586ba: sub r9d, eax
    *(bytes<0>*)<sym> = t422;

    // 0x1417586bd: and esi, r9d
    *(bytes<0>*)<sym> = t423;

    // 0x1417586db: cmp r15d, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x1417586e2: add ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x1417586e4: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t426;

    // 0x1417586f2: cmp esi, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x1417586f7: add edi, eax
    *(bytes<0>*)<sym> = t428;

    // 0x1417586f9: neg edi
    *(bytes<0>*)<sym> = t429;

    // 0x1417586fb: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t430;

    // 0x141758721: movzx eax, r8b
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x1417587a2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t433;
    *(uint8_t*)0x7fff001fee0e = t434;
    *(uint8_t*)0x7fff001fee0d = t435;
    *(uint8_t*)0x7fff001fee0c = t436;
    *(uint8_t*)0x7fff001fee0b = t437;
    *(uint8_t*)0x7fff001fee0a = t438;
    *(uint8_t*)0x7fff001fee09 = t439;
    *(uint64_t*)0x7fff001fee08 = v7366;

    // 0x1417587ad: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v7366;

    // 0x1417587b1: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v6634;

    // 0x1417587bd: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v7403;

    // 0x1417587c6: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t454;
    *(uint8_t*)0x7fff001fee8e = t455;
    *(uint8_t*)0x7fff001fee8d = t456;
    *(uint8_t*)0x7fff001fee8c = t457;
    *(uint8_t*)0x7fff001fee8b = t458;
    *(uint8_t*)0x7fff001fee8a = t459;
    *(uint8_t*)0x7fff001fee89 = t460;
    *(uint64_t*)0x7fff001fee88 = v7416;

    // 0x1417587cb: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
    *(uint64_t*)0x7fff001fee90 = v7315;

    // 0x1417587e5: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t468;
    *(uint8_t*)0x7fff001feece = t469;
    *(uint8_t*)0x7fff001feecd = t470;
    *(uint8_t*)0x7fff001feecc = t471;
    *(uint8_t*)0x7fff001feecb = t472;
    *(uint8_t*)0x7fff001feeca = t473;
    *(uint8_t*)0x7fff001feec9 = t474;
    *(uint64_t*)0x7fff001feec8 = v7469;

    // 0x141758802: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t475;
    *(uint8_t*)0x7fff001fef2e = t476;
    *(uint8_t*)0x7fff001fef2d = t477;
    *(uint8_t*)0x7fff001fef2c = t478;
    *(uint8_t*)0x7fff001fef2b = t479;
    *(uint8_t*)0x7fff001fef2a = t480;
    *(uint8_t*)0x7fff001fef29 = t481;
    *(uint64_t*)0x7fff001fef28 = v7502;

    // 0x141758848: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t482;
    *(uint8_t*)0x7fff001fef36 = t483;
    *(uint8_t*)0x7fff001fef35 = t484;
    *(uint8_t*)0x7fff001fef34 = t485;
    *(uint8_t*)0x7fff001fef33 = t486;
    *(uint8_t*)0x7fff001fef32 = t487;
    *(uint8_t*)0x7fff001fef31 = t488;
    *(uint64_t*)0x7fff001fef30 = v7580;

    // 0x1417588b1: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t489;
    *(uint8_t*)0x7fff001fef3e = t490;
    *(uint8_t*)0x7fff001fef3d = t491;
    *(uint8_t*)0x7fff001fef3c = t492;
    *(uint8_t*)0x7fff001fef3b = t493;
    *(uint8_t*)0x7fff001fef3a = t494;
    *(uint8_t*)0x7fff001fef39 = t495;
    *(uint64_t*)0x7fff001fef38 = v7704;

    // 0x1417588c8: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t496;
    *(uint8_t*)0x7fff001fef46 = t497;
    *(uint8_t*)0x7fff001fef45 = t498;
    *(uint8_t*)0x7fff001fef44 = t499;
    *(uint8_t*)0x7fff001fef43 = t500;
    *(uint8_t*)0x7fff001fef42 = t501;
    *(uint8_t*)0x7fff001fef41 = t502;
    *(uint64_t*)0x7fff001fef40 = v7727;

    // 0x1417588e8: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t503;
    *(uint8_t*)0x7fff001fef96 = t504;
    *(uint8_t*)0x7fff001fef95 = t505;
    *(uint8_t*)0x7fff001fef94 = t506;
    *(uint8_t*)0x7fff001fef93 = t507;
    *(uint8_t*)0x7fff001fef92 = t508;
    *(uint8_t*)0x7fff001fef91 = t509;
    *(uint64_t*)0x7fff001fef90 = v7762;

    // 0x141758908: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t510;
    *(uint8_t*)0x7fff001fef9e = t511;
    *(uint8_t*)0x7fff001fef9d = t512;
    *(uint8_t*)0x7fff001fef9c = t513;
    *(uint8_t*)0x7fff001fef9b = t514;
    *(uint8_t*)0x7fff001fef9a = t515;
    *(uint8_t*)0x7fff001fef99 = t516;
    *(uint64_t*)0x7fff001fef98 = v7797;

    // 0x141758990: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t517;
    *(uint8_t*)0x7fff001fefb6 = t518;
    *(uint8_t*)0x7fff001fefb5 = t519;
    *(uint8_t*)0x7fff001fefb4 = t520;
    *(uint8_t*)0x7fff001fefb3 = t521;
    *(uint8_t*)0x7fff001fefb2 = t522;
    *(uint8_t*)0x7fff001fefb1 = t523;
    *(uint64_t*)0x7fff001fefb0 = v7950;

    // 0x1417589d7: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x95;
    *(uint8_t*)0x7fff001fefde = 0xd4;
    *(uint8_t*)0x7fff001fefdd = 0x11;
    *(uint8_t*)0x7fff001fefdc = 0x67;
    *(uint8_t*)0x7fff001fefdb = 0xfb;
    *(uint8_t*)0x7fff001fefda = 0xe4;
    *(uint8_t*)0x7fff001fefd9 = 0xaa;
    *(uint64_t*)0x7fff001fefd8 = v8035;

    // 0x1417589ec: mov qword ptr [r12 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = 0x89;
    *(uint8_t*)0x7fff001fefe6 = 0xb4;
    *(uint8_t*)0x7fff001fefe5 = 0x2d;
    *(uint8_t*)0x7fff001fefe4 = 0x78;
    *(uint8_t*)0x7fff001fefe3 = 0x2b;
    *(uint8_t*)0x7fff001fefe2 = 0xe5;
    *(uint8_t*)0x7fff001fefe1 = 0x66;
    *(uint64_t*)0x7fff001fefe0 = v8056;

    // 0x141758a27: mov qword ptr [r12 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x43;
    *(uint8_t*)0x7fff001fefe9 = 0x49;
    *(uint64_t*)0x7fff001fefe8 = v8111;

    // 0x14043744c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x140437451;

    // 0x140437459: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x14043745d;

    // 0x3bf1e0a51d6d27c3: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t524;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t524;

    // 0x3bf1e0a51d6d27c5: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t525;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t525;

    // 0x3bf1e0a51d6d27c7: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t526;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t526;

    // 0x3bf1e0a51d6d27c9: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t527;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t527;

    // 0x3bf1e0a51d6d27cb: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t528;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t528;

    // 0x3bf1e0a51d6d27cd: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t529;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t529;

    // 0x3bf1e0a51d6d27cf: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t530;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t530;

    // 0x3bf1e0a51d6d27d1: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t531;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t531;

    // 0x3bf1e0a51d6d27d3: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t532;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t532;

    // 0x3bf1e0a51d6d27d5: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t533;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t533;

    // 0x3bf1e0a51d6d27d7: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t534;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t534;

    // 0x3bf1e0a51d6d27d9: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t535;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t535;

    // 0x3bf1e0a51d6d27db: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t536;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t536;

    // 0x3bf1e0a51d6d27dd: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t537;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t537;

    // 0x3bf1e0a51d6d27df: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t538;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t538;

    // 0x3bf1e0a51d6d27e1: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t539;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t539;

    // 0x3bf1e0a51d6d27e3: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t540;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t540;

    // 0x3bf1e0a51d6d27e5: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t541;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t541;

    // 0x3bf1e0a51d6d27e7: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t542;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t542;

    // 0x3bf1e0a51d6d27e9: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t543;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t543;

    // 0x3bf1e0a51d6d27eb: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t544;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t544;

    // 0x3bf1e0a51d6d27ed: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t545;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t545;

    // 0x3bf1e0a51d6d27ef: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t546;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t546;

    // 0x3bf1e0a51d6d27f1: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t547;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t547;

    // 0x3bf1e0a51d6d27f3: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t548;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t548;

    // 0x3bf1e0a51d6d27f5: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t549;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t549;

    // 0x3bf1e0a51d6d27f7: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t550;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t550;

    // 0x3bf1e0a51d6d27f9: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t551;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t551;

    // 0x3bf1e0a51d6d27fb: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t552;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t552;

    // 0x3bf1e0a51d6d27fd: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t553;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t553;

    // 0x3bf1e0a51d6d27ff: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t554;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t554;

    // 0x3bf1e0a51d6d2801: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t555;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t555;

    // 0x3bf1e0a51d6d2803: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t556;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t556;

    // 0x3bf1e0a51d6d2805: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t557;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t557;

    // 0x3bf1e0a51d6d2807: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t558;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t558;

    // 0x3bf1e0a51d6d2809: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t559;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t559;

    // 0x3bf1e0a51d6d280b: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t560;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t560;

    // 0x3bf1e0a51d6d280d: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t561;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t561;

    // 0x3bf1e0a51d6d280f: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t562;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t562;

    // 0x3bf1e0a51d6d2811: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t563;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t563;

    // 0x3bf1e0a51d6d2813: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t564;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t564;

    // 0x3bf1e0a51d6d2815: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t565;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t565;

    // 0x3bf1e0a51d6d2817: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t566;
    *(uint8_t*)0x3bf1e0a51d6d27c3 = t566;
```
